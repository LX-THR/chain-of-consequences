"""Перевстраивает шрифты из assets/fonts в страницу (base64, @font-face).

Запуск: python3 -I tools/embed_fonts.py cena-ekrana.html
Заменяет блок <style> от строки-маркера до </style>. Один файл = одно
@font-face с диапазоном весов (шрифты переменные), поэтому без дублей.
"""
import base64
import json
import os
import sys

MARK = '/* Шрифты (OFL) встроены в страницу: сторонние серверы не видят посетителя */'
page = sys.argv[1]
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'fonts')
faces = json.load(open(os.path.join(root, 'fonts.json'), encoding='utf-8'))

css = []
for f in faces:
    data = base64.b64encode(open(os.path.join(root, f['file']), 'rb').read()).decode()
    w = f['weights']
    weight = '%d %d' % (min(w), max(w)) if len(set(w)) > 1 else str(w[0])
    css.append("@font-face { font-family: '%s'; font-style: normal; font-weight: %s; font-display: swap; "
               "src: url(data:font/woff2;base64,%s) format('woff2'); unicode-range: %s; }"
               % (f['family'], weight, data, f['unicode_range']))

h = open(page, encoding='utf-8').read()
start = h.index(MARK)
end = h.index('</style>', start)
h = h[:start] + MARK + '\n' + '\n'.join(css) + '\n' + h[end:]
open(page, 'w', encoding='utf-8').write(h)
print('встроено шрифтов:', len(css), '| размер страницы:', len(h.encode('utf-8')) // 1024, 'КБ')
