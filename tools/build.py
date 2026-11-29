"""Собирает сайт из src/ в dist/.

  dist/cena-ekrana.html   — артефакт claude.ai (хостинг сам добавляет скелет)
  dist/site/              — самостоятельная версия для любого хостинга

Запуск: python3 -I tools/build.py
"""
import base64
import hashlib
import json
import os
import re
import shutil

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))


def rd(*p):
    return open(os.path.join(ROOT, *p), encoding='utf-8').read()


def js_json(name):
    return json.dumps(json.loads(rd('src', 'i18n', name)), ensure_ascii=False)


def fonts_css():
    faces = json.loads(rd('assets', 'fonts', 'fonts.json'))
    out = []
    for f in faces:
        data = base64.b64encode(open(os.path.join(ROOT, 'assets', 'fonts', f['file']), 'rb').read()).decode()
        w = f['weights']
        weight = '%d %d' % (min(w), max(w)) if len(set(w)) > 1 else str(w[0])
        out.append("@font-face { font-family: '%s'; font-style: normal; font-weight: %s; font-display: swap; "
                   "src: url(data:font/woff2;base64,%s) format('woff2'); unicode-range: %s; }"
                   % (f['family'], weight, data, f['unicode_range']))
    return '/* Шрифты (OFL) встроены в страницу: сторонние серверы не видят посетителя */\n' + '\n'.join(out)


def app_js():
    js = rd('src', 'app.js')
    for token, name in [('@@I18N_EN@@', 'en.json'), ('@@I18N_KA@@', 'ka.json'),
                        ('@@NUMS_EN@@', 'nums-en.json'), ('@@NUMS_KA@@', 'nums-ka.json'),
                        ('@@STUDIES_EN@@', 'studies-en.json'), ('@@STUDIES_KA@@', 'studies-ka.json')]:
        assert js.count(token) == 1, token
        js = js.replace(token, js_json(name))
    assert '</script' not in js.lower() and '<!--' not in js
    return js


def esc(s):
    return s.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;').replace('>', '&gt;')


def body_html():
    """body.html + строка «куда писать», если контакт задан в src/project.json."""
    body = rd('src', 'body.html')
    for m in re.findall(r'<!--@include ([\w/.-]+)-->', body):  # подключаемые части (src/sections/…)
        assert '..' not in m
        body = body.replace('<!--@include %s-->' % m, rd('src', *m.split('/')).rstrip('\n'))
    c = json.loads(rd('src', 'project.json')).get('contact', {})
    line = ''
    if c.get('text') and c.get('href'):
        assert c['href'].startswith(('mailto:', 'https://')), 'contact.href: только mailto: или https://'
        line = ('<p>Нашли ошибку или устаревшую цифру? Напишите:</p><p><a href="%s" data-notr>%s</a></p>'
                % (esc(c['href']), esc(c['text'])))
    assert body.count('@@CONTACT@@') == 1
    return body.replace('@@CONTACT@@', line)


def artifact(fonts, css, body, js):
    return (rd('src', 'head.html') + '<style>\n' + fonts + '\n</style>\n<style>\n' + css + '</style>\n'
            + body + '<script>\n' + js + '</script>\n')


def write(rel, text):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(text)
    return len(text.encode('utf-8'))


def main():
    fonts, css, body, js = fonts_css(), rd('src', 'style.css'), body_html(), app_js()
    if os.path.exists(os.path.join(ROOT, 'src', 'parts', 'flags.css')):  # спрайт флагов (tools/patches/make_flags.py)
        css += '\n' + rd('src', 'parts', 'flags.css')
    n = write('dist/cena-ekrana.html', artifact(fonts, css, body, js))
    print('артефакт: dist/cena-ekrana.html', n // 1024, 'КБ')
    site = os.path.join(ROOT, 'src', 'site')
    if os.path.isdir(site):
        import site_build
        site_build.build(ROOT, rd, write, fonts, css, body, js)


if __name__ == '__main__':
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    main()
