"""Самостоятельная версия сайта для обычного хостинга (dist/site/).

Отличия от артефакта:
- полный документ (doctype, head, body) и сброс стилей, который на claude.ai
  добавлял хостинг;
- Content-Security-Policy: скрипт разрешён только по SHA-256 хэшу, внешних
  запросов нет вообще (шрифты встроены);
- _headers (Cloudflare Pages / Netlify): CSP, HSTS, nosniff, запрет фреймов;
- favicon, robots.txt, 404.html, .nojekyll (GitHub Pages).
"""
import base64
import hashlib
import json
import os
import re
import shutil

RESET = (':root{color-scheme:light;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}'
         'body{margin:0;font:14px system-ui}img{max-width:100%}[hidden]{display:none!important}')


def esc(s):
    return s.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;').replace('>', '&gt;')


def sha(text):
    return "'sha256-%s'" % base64.b64encode(hashlib.sha256(text.encode('utf-8')).digest()).decode()


def csp(script_hash, for_header):
    parts = ["default-src 'none'", "script-src " + script_hash, "style-src 'unsafe-inline'",
             "font-src data:", "img-src 'self' data:", "manifest-src 'self'",
             "base-uri 'none'", "form-action 'none'"]
    if for_header:  # эти директивы работают только в заголовке, не в <meta>
        parts += ["frame-ancestors 'none'", "upgrade-insecure-requests"]
    return '; '.join(parts)


def build(root, rd, write, fonts, css, body, js):
    cfg = json.loads(rd('src', 'site', 'site.json'))
    head_src = rd('src', 'head.html')
    noscript = re.search(r'<noscript>.*?</noscript>', head_src, re.S).group(0)
    script = '\n' + js
    h = sha(script)
    url = cfg['url'].rstrip('/')
    meta = [
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">',
        '<meta http-equiv="Content-Security-Policy" content="%s">' % csp(h, False),
        '<title>%s</title>' % esc(cfg['title']),
        '<meta name="description" content="%s">' % esc(cfg['description']),
        '<meta name="referrer" content="no-referrer">',
        '<meta name="color-scheme" content="light dark">',
        '<meta name="theme-color" content="%s" media="(prefers-color-scheme: light)">' % cfg['theme_light'],
        '<meta name="theme-color" content="%s" media="(prefers-color-scheme: dark)">' % cfg['theme_dark'],
        '<link rel="icon" href="favicon.svg" type="image/svg+xml">',
        '<link rel="icon" href="icon-32.png" sizes="32x32" type="image/png">',
        '<link rel="apple-touch-icon" href="apple-touch-icon.png">',
        '<link rel="manifest" href="site.webmanifest">',
        '<meta property="og:type" content="website">',
        '<meta property="og:title" content="%s">' % esc(cfg['title']),
        '<meta property="og:description" content="%s">' % esc(cfg['description']),
        '<meta property="og:locale" content="ru_RU">',
        '<meta property="og:locale:alternate" content="en_US">',
        '<meta property="og:locale:alternate" content="ka_GE">',
        '<meta name="twitter:card" content="summary_large_image">',
    ]
    if url:  # абсолютные адреса нужны соцсетям; заполняются, когда известен домен
        meta += ['<link rel="canonical" href="%s/">' % esc(url),
                 '<meta property="og:url" content="%s/">' % esc(url)]
        if os.path.exists(os.path.join(root, 'src', 'site', 'static', 'og-preview.png')):  # tools/gen/make_og.py
            meta += ['<meta property="og:image" content="%s/og-preview.png">' % esc(url),
                     '<meta property="og:image:width" content="1200">',
                     '<meta property="og:image:height" content="630">',
                     '<meta property="og:image:alt" content="%s">' % esc(cfg['title']),
                     '<meta name="twitter:image" content="%s/og-preview.png">' % esc(url)]
    page = ('<!doctype html>\n<html lang="%s">\n<head>\n' % cfg['lang'] + '\n'.join(meta) + '\n' + noscript + '\n'
            + '<style>' + RESET + '</style>\n<style>\n' + fonts + '\n</style>\n<style>\n' + css + '</style>\n'
            + '</head>\n<body>\n' + body + '<script>' + script + '</script>\n</body>\n</html>\n')

    out = os.path.join(root, 'dist', 'site')
    if os.path.isdir(out):
        shutil.rmtree(out)
    n = write('dist/site/index.html', page)
    static = os.path.join(root, 'src', 'site', 'static')
    for name in sorted(os.listdir(static)):
        shutil.copy(os.path.join(static, name), os.path.join(out, name))

    headers = ['/*',
               '  Content-Security-Policy: ' + csp(h, True),
               '  Strict-Transport-Security: max-age=31536000',
               '  X-Content-Type-Options: nosniff',
               '  X-Frame-Options: DENY',
               '  Referrer-Policy: no-referrer',
               '  Cross-Origin-Opener-Policy: same-origin',
               '  Cross-Origin-Resource-Policy: same-origin',
               '  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=(), browsing-topics=()',
               '', '/index.html', '  Cache-Control: public, max-age=0, must-revalidate', '']
    write('dist/site/_headers', '\n'.join(headers))
    write('dist/site/robots.txt', 'User-agent: *\nAllow: /\n' + ('Sitemap: %s/sitemap.xml\n' % url if url else ''))
    if url:
        write('dist/site/sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
              '<url><loc>%s/</loc></url></urlset>\n' % esc(url))
    write('dist/site/.nojekyll', '')
    write('dist/site/site.webmanifest', json.dumps({'name': cfg['title'], 'short_name': 'Chain', 'start_url': '.', 'display': 'standalone',
        'background_color': cfg['theme_dark'], 'theme_color': cfg['theme_dark'],
        'icons': [{'src': 'icon-512.png', 'sizes': '512x512', 'type': 'image/png'}, {'src': 'favicon.svg', 'sizes': 'any', 'type': 'image/svg+xml'}]}, ensure_ascii=False, indent=1) + '\n')
    write('dist/site/.assetsignore', '.nojekyll\n')  # Cloudflare Workers: не раздавать служебные файлы
    write('dist/site/404.html', NOT_FOUND.replace('@@CSP@@', "default-src 'none'; style-src 'unsafe-inline'; img-src 'self'; base-uri 'none'; form-action 'none'"))
    print('сайт: dist/site/index.html', n // 1024, 'КБ | script', h)


NOT_FOUND = '''<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="@@CSP@@">
<meta name="robots" content="noindex">
<title>Страница не найдена · Chain of Consequences</title>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>
:root{--bg:#fbf7f0;--fg:#1d1a15;--muted:#6a6256;--accent:#9e3a0f;color-scheme:light}
@media (prefers-color-scheme:dark){:root{--bg:#14120f;--fg:#f3ece0;--muted:#b3a893;--accent:#e2814f;color-scheme:dark}}
body{margin:0;min-height:100vh;display:grid;place-items:center;background:var(--bg);color:var(--fg);font:16px/1.6 system-ui,sans-serif;padding:0 16px}
main{max-width:34rem}h1{font-size:1.5rem;margin:0 0 .5rem}p{margin:0 0 1rem;color:var(--muted)}a{color:var(--accent);font-weight:600}
</style>
</head>
<body>
<main>
<h1>Страница не найдена · Page not found</h1>
<p>Такой страницы нет. Весь сайт находится на главной. · This page does not exist; the whole site is on the main page.</p>
<a href="/">Chain of Consequences →</a>
</main>
</body>
</html>
'''
