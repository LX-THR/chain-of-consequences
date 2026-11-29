"""Удаляет из словарей en/ka фразы, которых больше нет в исходниках (после правок разметки).

Запуск: python3 -I tools/patches/clean_dicts.py [--dry]
"""
import glob
import html
import json
import os
import re
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
src = ''
for f in ['src/body.html', 'src/head.html', 'src/app.js'] + glob.glob(os.path.join(ROOT, 'src/sections/*.html')) + glob.glob(os.path.join(ROOT, 'src/parts/*')):
    src += open(os.path.join(ROOT, f), encoding='utf-8').read() + '\n'
raw = html.unescape(src.replace('\\n', ' '))
src = re.sub(r'\s+', ' ', raw) + ' ' + re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '\n', raw))
for lang in ('en', 'ka'):
    p = os.path.join(ROOT, 'src', 'i18n', lang + '.json')
    d = json.load(open(p, encoding='utf-8'))
    keep = {'Нашли ошибку или устаревшую цифру? Напишите:'}  # строка контакта, её добавляет tools/build.py
    gone = [k for k in d if k not in src and k not in keep]
    print(lang, 'всего', len(d), 'лишних', len(gone), [g[:60] for g in gone])
    if '--dry' not in sys.argv:
        for k in gone:
            del d[k]
        open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
