"""Генератор: раздел «Страны» (RU-разметка) + переводы EN/KA в словари.

Запуск: python3 -I tools/gen/make_strany.py
Пишет src/sections/strany.html и дополняет src/i18n/{en,ka,nums-en}.json.
Код глав — в пакете tools/gen/strany/ (по модулю на главу); порядок импорта = порядок глав.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from strany import core  # noqa: E402
from strany import overview, klimat, zakony, othody, perenos, lesa, karty, proverka, vyvod, istochniki  # noqa: E402,F401  (порядок = порядок глав)
from strany.core import ROOT, EN, KA, NUMS_EN, out  # noqa: E402

open(os.path.join(ROOT, 'src', 'sections', 'strany.html'), 'w', encoding='utf-8').write(''.join(out))

# ── словари ──
for lang, d in (('en', EN), ('ka', KA)):
    p = os.path.join(ROOT, 'src', 'i18n', lang + '.json')
    cur = json.load(open(p, encoding='utf-8'))
    conflicts = [k for k in d if k in cur and cur[k] != d[k]]
    for k in conflicts:
        print('уже есть с другим переводом (%s): %s' % (lang, k[:60]))
        del d[k]
    cur.update(d)
    open(p, 'w', encoding='utf-8').write(json.dumps(cur, ensure_ascii=False, indent=1) + '\n')
p = os.path.join(ROOT, 'src', 'i18n', 'nums-en.json')
cur = json.load(open(p, encoding='utf-8'))
cur.update(NUMS_EN)
open(p, 'w', encoding='utf-8').write(json.dumps(cur, ensure_ascii=False, indent=1) + '\n')
print('фраз:', len(EN), '| чисел EN:', len(NUMS_EN), '| размер раздела:', sum(len(x) for x in out) // 1024, 'КБ')
