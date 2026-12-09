# Проверка метрик BCREQ из issue #517

Имена A, B и C соответствуют вложениям в [разборе трёх прогонов](../../docs/analysis/2026-12-09-bcreq-a-in-opencode-run-review.md#1-вход-и-способ-разбора).
Скачайте их в закрытый каталог вне Git. Скрипт выводит хеши, агрегаты и
индексы ходов, без содержимого сообщений и идентификаторов пользователей.

Из корня репозитория укажите каталог с выгрузками и пересчитайте репорт:

```bash
export_dir=/path/to/private/exports
metrics_dir=$(mktemp -d)
python3 experiments/issue_517/export_metrics.py "$export_dir/chat-export-1796717547777.json" --window 0 95 > "$metrics_dir/A.json"
python3 experiments/issue_517/export_metrics.py "$export_dir/chat-export-1796717554256.json" --window 8 20 > "$metrics_dir/B.json"
python3 experiments/issue_517/export_metrics.py "$export_dir/chat-export-1796717559539.json" > "$metrics_dir/C.json"
jq -s '{A:.[0],B:.[1],C:.[2]}' "$metrics_dir/A.json" "$metrics_dir/B.json" "$metrics_dir/C.json" > "$metrics_dir/combined.json"
diff -u experiments/issue_517/export-metrics.json "$metrics_dir/combined.json"
python3 scripts/test_issue_517_export_metrics.py
```

Возвраты к retrieval и гейты проверяются вручную по индексам в анализе.
Они учитываются отдельно от инструментальных фаз и маркеров завершения.
