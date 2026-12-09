#!/usr/bin/env python3
"""Check that the #517 evidence counts only the active conversation and final usage."""

import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

EXTRACTOR = Path(__file__).resolve().parents[1] / "experiments/issue_517/export_metrics.py"


class ExportMetricsTest(unittest.TestCase):
    def run_export(self, export, *args):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "export.json"
            raw = json.dumps([export]).encode()
            source.write_bytes(raw)
            result = subprocess.run(
                [sys.executable, str(EXTRACTOR), str(source), *args],
                check=True,
                capture_output=True,
                text=True,
            )
        report = json.loads(result.stdout)
        self.assertEqual(report["source_sha256"], hashlib.sha256(raw).hexdigest())
        self.assertNotIn("sensitive-example", result.stdout)
        return report

    def test_active_branch_final_usage_and_marker_roles(self):
        messages = {
            "initial": {
                "role": "user",
                "timestamp": 10,
                "content": "sensitive-example\nКОНЕЦ AIN-02 0.3",
            },
            "first": {
                "role": "assistant",
                "parentId": "initial",
                "timestamp": 20,
                "content_list": [
                    {"phase": "thinking_summary", "content": "КОНЕЦ AIN-21 0.3", "usage": {"input_tokens": 700}},
                    {"phase": "web_search"},
                    {
                        "phase": "answer",
                        "content": "КОНЕЦ AIN-04 0.3\nКОНЕЦ AIN-08/09 0.3",
                        "usage": {"input_tokens": 7, "output_tokens": 0},
                    },
                ],
            },
            "sibling": {
                "role": "assistant",
                "parentId": "initial",
                "timestamp": 21,
                "content_list": [{"phase": "answer", "content": "КОНЕЦ AIN-22 0.3"}],
            },
            "last": {
                "role": "assistant",
                "parentId": "first",
                "timestamp": 2000,
                "content_list": [{"phase": "answer", "content": "КОНЕЦ AIN-04 0.5"}],
            },
        }
        export = {"currentId": "last", "chat": {"history": {"messages": messages}}}
        report = self.run_export(export, "--window", "2", "2")
        branch = report["conversation"]
        self.assertEqual(report["history_turns"], 4)
        self.assertEqual(branch["assistant_turns"], 2)
        self.assertEqual(branch["elapsed_seconds"], 1990)
        self.assertEqual(branch["active_window_seconds"], 10)
        self.assertEqual((branch["input_tokens"], branch["output_tokens"]), (7, 0))
        self.assertEqual(branch["assistant_turns_with_output_usage"], 1)
        self.assertEqual(branch["standalone_end_markers"], {"AIN-04": [1, 2]})
        self.assertEqual(branch["repeat_end_markers"], 1)
        self.assertEqual(branch["compound_end_markers"], {"AIN-08/09": [1]})
        self.assertEqual(branch["web_phase_turns"], [1])
        window = report["a_in_window"]
        self.assertEqual(window["standalone_end_markers"], {"AIN-04": [2]})
        self.assertEqual(window["repeat_end_markers"], 0)
        self.assertIsNone(window["input_tokens"])
        self.assertIsNone(window["output_tokens"])


if __name__ == "__main__":
    unittest.main()
