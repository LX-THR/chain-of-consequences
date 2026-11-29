"""Генератор: картинка-превью для мессенджеров и соцсетей (1200×630) → src/site/static/og-preview.png.

Шрифты — те же, что на сайте (встроены из assets/fonts), знак Pure Radical — из src/body.html,
силуэт мира — из карты раздела «Страны». Ничего не скачивает. Нужен chromium (или google-chrome).

Запуск: python3 -I tools/gen/make_og.py
"""
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import build  # noqa: E402  (fonts_css: шрифты сайта, base64)


def rd(*p):
    return open(os.path.join(ROOT, *p), encoding='utf-8').read()


body = rd('src', 'body.html')
mark = re.search(r'<symbol id="pr-mark".*?</symbol>', body, re.S).group(0)
world = re.search(r'<g class="wm-g">(.*?)</g>', rd('src', 'parts', 'map-strany.svg'), re.S).group(1)
world = re.sub(r'<title>[^<]*</title>', '', world)
world = re.sub(r'<a [^>]*>|</a>', '', world)
world = re.sub(r' (class|data-\w+|style)="[^"]*"', '', world)

page = '''<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>
%s
html, body { margin: 0; width: 1200px; height: 630px; overflow: hidden; }
body { position: relative; background: #fbf7f0; color: #1d1a15; font-family: "Onest", sans-serif; }
.map { position: absolute; right: -150px; top: 70px; width: 980px; opacity: .9; }
.map path { fill: #ead9bd; stroke: #fbf7f0; stroke-width: .6; }
.map path.hl { fill: #c24a18; }
.fade { position: absolute; inset: 0; background: linear-gradient(90deg, #fbf7f0 0%%, #fbf7f0 42%%, rgba(251,247,240,.55) 70%%, rgba(251,247,240,0) 100%%); }
.wrap { position: absolute; left: 72px; top: 64px; right: 72px; bottom: 56px; display: flex; flex-direction: column; }
/* брендбук Pure Radical: знак ≈ 1,7 высоты заглавных (Space Grotesk 24px → заглавные ≈ 17px → знак 29px), отступ 0,5 высоты знака */
.maker { display: flex; align-items: center; gap: 15px; color: #0b0b0c; }
.maker svg { width: 25px; height: 29px; fill: #0b0b0c; }
.maker span { font-family: "Space Grotesk", sans-serif; font-weight: 500; letter-spacing: .22em; font-size: 24px; }
h1 { font-family: "Unbounded", sans-serif; font-weight: 500; font-size: 78px; line-height: 1.02; margin: 54px 0 0; letter-spacing: -.01em; }
h1 b { color: #c24a18; font-weight: 500; }
p { font-size: 30px; line-height: 1.35; margin: 26px 0 0; max-width: 690px; color: #3b352c; }
.foot { margin-top: auto; display: flex; gap: 26px; font-family: "JetBrains Mono", monospace; font-size: 18px; letter-spacing: .08em; text-transform: uppercase; color: #6a6256; }
.foot i { width: 6px; height: 6px; border-radius: 50%%; background: #c24a18; align-self: center; }
.bar { position: absolute; left: 0; right: 0; bottom: 0; height: 10px; background: linear-gradient(90deg, #2f7a4c, #94690b 50%%, #c24a18); }
</style></head><body>
<svg class="map" viewBox="0 0 1000 435">%s</svg>
<div class="fade"></div>
<svg width="0" height="0" style="position:absolute">%s</svg>
<div class="wrap">
  <div class="maker"><svg viewBox="40 112 320 372"><use href="#pr-mark"></use></svg><span>PURE RADICAL</span></div>
  <h1>Chain of<br><b>Consequences</b></h1>
  <p>Что стоит за привычными вещами: смартфон и «чистые» страны</p>
  <div class="foot"><span>Только официальные данные</span><i></i><span>RU · EN · KA</span></div>
</div>
<div class="bar"></div>
</body></html>''' % (build.fonts_css(), world, mark)

chrome = next((c for c in ('/usr/bin/chromium', '/usr/bin/google-chrome', '/usr/bin/google-chrome-stable') if os.path.exists(c)), None)
if not chrome:
    sys.exit('нужен chromium')
tmp = tempfile.mkdtemp()
src = os.path.join(tmp, 'og.html')
open(src, 'w', encoding='utf-8').write(page)
png = os.path.join(tmp, 'og.png')
subprocess.run([chrome, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--no-first-run', '--user-data-dir=' + os.path.join(tmp, 'p'),
                '--force-device-scale-factor=1', '--window-size=1200,630', '--virtual-time-budget=3000', '--screenshot=' + png, 'file://' + src],
               capture_output=True, timeout=120, check=True)
out = os.path.join(ROOT, 'src', 'site', 'static', 'og-preview.png')
subprocess.run(['magick', png, '-strip', '-define', 'png:compression-level=9', out], check=True)
print('og-preview.png:', os.path.getsize(out) // 1024, 'КБ')
