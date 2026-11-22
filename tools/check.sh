#!/bin/sh
# Быстрая проверка перед публикацией: сборка тестовой копии, синтаксис JS,
# аудит безопасности. Печатает только проблемы, чтобы вывод был коротким.
set -e
cd "$(dirname "$0")/.."
sh tools/build.sh cena-ekrana.html build/test
python3 -I tools/sec_audit.py cena-ekrana.html | grep -E '^(ВЫСОКИЙ|СРЕДНИЙ)' && echo 'ЕСТЬ ЗАМЕЧАНИЯ' || echo AUDIT_OK
printf 'размер: %s КБ\n' "$(( $(wc -c < cena-ekrana.html) / 1024 ))"
