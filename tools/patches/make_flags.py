"""Одноразово: флаги стран (flag-icons 7.2.3, MIT) → один спрайт WebP 48×36 в CSS.

Запуск: python3 -I tools/patches/make_flags.py <папка flag-icons/package> src/parts/flags.css
Класс .fl.f-xxx (xxx — ISO alpha-3 строчными, eu — Евросоюз). Нужны rsvg-convert и magick.
"""
import base64
import json
import os
import subprocess
import sys
import tempfile

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
pkg, out = sys.argv[1:3]
names = json.load(open(os.path.join(ROOT, 'assets', 'world-names.json'), encoding='utf-8'))
iso = json.load(open('/usr/share/iso-codes/json/iso_3166-1.json'))['3166-1']
A2 = {c['alpha_3']: c['alpha_2'].lower() for c in iso}
codes = sorted(names)  # включает EU
W, H, COLS = 48, 36, 16
tmp = tempfile.mkdtemp()
pngs = []
for k in codes:
    a2 = 'eu' if k == 'EU' else A2[k]
    src = os.path.join(pkg, 'flags', '4x3', a2 + '.svg')
    png = os.path.join(tmp, '%04d.png' % len(pngs))
    subprocess.run(['rsvg-convert', '-w', str(W), '-h', str(H), '-o', png, src], check=True)
    pngs.append(png)
sprite = os.path.join(tmp, 'sprite.webp')
subprocess.run(['magick', 'montage', *pngs, '-tile', '%dx' % COLS, '-geometry', '%dx%d+0+0' % (W, H), '-background', 'none',
                '-define', 'webp:lossless=false', '-quality', '92', sprite], check=True)
data = base64.b64encode(open(sprite, 'rb').read()).decode()
rows = (len(codes) + COLS - 1) // COLS
css = ['/* флаги: flag-icons 7.2.3 (MIT, © Panayiotis Lipiridis), спрайт генерирует tools/patches/make_flags.py */',
       '.fl { display: inline-block; flex: none; width: 20px; height: 15px; border-radius: 2px; vertical-align: -2px; '
       'background-image: url(data:image/webp;base64,%s); background-size: %d%% %d%%; box-shadow: 0 0 0 1px rgba(0,0,0,.08); }' % (data, COLS * 100, rows * 100),
       '.fl.fl-lg { width: 32px; height: 24px; border-radius: 3px; vertical-align: -5px; }']
for i, k in enumerate(codes):
    css.append('.f-%s { background-position: %s%% %s%%; }' % (k.lower(), round((i % COLS) / (COLS - 1) * 100, 3), round((i // COLS) / (rows - 1) * 100, 3)))
open(out, 'w', encoding='utf-8').write('\n'.join(css) + '\n')
print('флагов:', len(codes), '| спрайт', os.path.getsize(sprite) // 1024, 'КБ | css', os.path.getsize(out) // 1024, 'КБ')
