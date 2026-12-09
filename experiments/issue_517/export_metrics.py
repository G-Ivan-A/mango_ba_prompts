#!/usr/bin/env python3
"""Extract aggregate evidence from a BCREQ chat export without emitting chat text."""

import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.chat_export_to_transcript import (  # noqa: E402
    SESSION_GAP_SECONDS,
    load_chat,
    ordered_messages,
    usage,
)

STEP = r"(?:AIN-(?:0[1-9]|1\d|2[0-4])|Ш-[0-9АВ])"
END_MARKER = re.compile(rf"КОНЕЦ ({STEP}(?:/(?:{STEP}|\d\d))?) \d+(?:\.\d+)+")
WEB_PHASES = {"web_search", "web_extractor"}


def metrics(messages, first_index=0):
    timestamps = [message["timestamp"] for message in messages]
    gaps = [right - left for left, right in zip(timestamps, timestamps[1:])]
    if not timestamps or any(gap < 0 for gap in gaps):
        raise ValueError("the selection must contain messages in chronological order")

    input_tokens = []
    output_tokens = []
    markers = {}
    web_turns = []
    assistant_turns = 0
    for index, message in enumerate(messages, first_index):
        if message["role"] != "assistant":
            continue
        assistant_turns += 1
        reported = usage(message)
        if type(reported.get("input_tokens")) is int:
            input_tokens.append(reported["input_tokens"])
        if type(reported.get("output_tokens")) is int:
            output_tokens.append(reported["output_tokens"])
        parts = message.get("content_list") or []
        if any(part.get("phase") in WEB_PHASES for part in parts):
            web_turns.append(index)
        # A reasoning block or a user's pasted prompt is not a step outcome.
        for part in parts:
            if part.get("phase") != "answer":
                continue
            for line in (part.get("content") or "").splitlines():
                match = END_MARKER.fullmatch(line.strip())
                if match:
                    markers.setdefault(match[1], []).append(index)

    standalone = {code: turns for code, turns in markers.items() if "/" not in code}
    roles = Counter(message["role"] for message in messages)
    return {
        "first_turn": first_index,
        "last_turn": first_index + len(messages) - 1,
        "start_utc": datetime.fromtimestamp(timestamps[0], timezone.utc).isoformat(),
        "end_utc": datetime.fromtimestamp(timestamps[-1], timezone.utc).isoformat(),
        "elapsed_seconds": timestamps[-1] - timestamps[0],
        "active_window_seconds": sum(gap for gap in gaps if gap <= SESSION_GAP_SECONDS),
        "user_turns": roles["user"],
        "assistant_turns": assistant_turns,
        "input_tokens": sum(input_tokens) if input_tokens else None,
        "output_tokens": sum(output_tokens) if output_tokens else None,
        "assistant_turns_with_input_usage": len(input_tokens),
        "assistant_turns_with_output_usage": len(output_tokens),
        "standalone_end_markers": standalone,
        "repeat_end_markers": sum(len(turns) - 1 for turns in standalone.values()),
        "compound_end_markers": {code: turns for code, turns in markers.items() if "/" in code},
        "web_phase_turns": web_turns,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("export", type=Path)
    parser.add_argument("--window", nargs=2, type=int, metavar=("FIRST_TURN", "LAST_TURN"))
    args = parser.parse_args()
    chat = load_chat(args.export)
    messages = ordered_messages(chat)
    report = {
        "source_sha256": hashlib.sha256(args.export.read_bytes()).hexdigest(),
        "history_turns": len(chat["chat"]["history"]["messages"]),
        "conversation": metrics(messages),
    }
    if args.window:
        first, last = args.window
        if not 0 <= first <= last < len(messages):
            parser.error("--window must be an inclusive range in the active branch")
        report["a_in_window"] = metrics(messages[first : last + 1], first)
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
