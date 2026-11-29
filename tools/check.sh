#!/bin/sh
# Перед публикацией: сборка, синтаксис JS, переводы, аудит безопасности обеих версий.
# Печатает только итог и проблемы, чтобы вывод был коротким.
set -e
cd "$(dirname "$0")/.."
python3 -I tools/build.py
sh tools/build.sh dist/chain-of-consequences.html build/test
python3 -I tools/check_i18n.py dist/chain-of-consequences.html  # переводы EN/KA: ничего не пропущено, без кириллицы
for f in dist/chain-of-consequences.html dist/site/index.html; do
  [ -f "$f" ] || continue
  if python3 -I tools/sec_audit.py "$f" | grep -E '^(ВЫСОКИЙ|СРЕДНИЙ)'; then echo "ЗАМЕЧАНИЯ: $f"; else echo "AUDIT_OK: $f"; fi
done
