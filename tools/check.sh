#!/bin/sh
# Перед публикацией: сборка, синтаксис JS, аудит безопасности обеих версий.
# Печатает только итог и проблемы, чтобы вывод был коротким.
set -e
cd "$(dirname "$0")/.."
python3 -I tools/build.py
sh tools/build.sh dist/cena-ekrana.html build/test
for f in dist/cena-ekrana.html dist/site/index.html; do
  [ -f "$f" ] || continue
  if python3 -I tools/sec_audit.py "$f" | grep -E '^(ВЫСОКИЙ|СРЕДНИЙ)'; then echo "ЗАМЕЧАНИЯ: $f"; else echo "AUDIT_OK: $f"; fi
done
