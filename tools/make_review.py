"""Собирает пакет для внешнего ревью (другой ИИ или человек) в папку review/.

Запуск (после sh tools/check.sh):  python3 -I tools/make_review.py [--no-shots]

Что создаётся в review/:
  chain-of-consequences-source.zip — исходники из git (без .env, без node_modules, без истории git),
                                      плюс готовая страница site-built.html (открывается в браузере);
  code-bundle.md                    — главный код одним текстовым файлом (для ИИ, которые не открывают zip);
  content-ru.md                     — весь текст сайта по-русски, по главам (для проверки фактов и стиля);
  screenshots/*.png                 — снимки ключевых глав (нужен chromium и локальный сервер tools/serve.py).
PROMPT.md и PROJECT.md пишутся руками и лежат там же.
"""
import html
import io
import os
import re
import subprocess
import sys
import time
import zipfile

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OUT = os.path.join(ROOT, 'review')
os.makedirs(OUT, exist_ok=True)


def rd(*p):
    return open(os.path.join(ROOT, *p), encoding='utf-8').read()


def private(text):
    """Убираем то, что внешнему читателю не нужно: идентификатор аккаунта Cloudflare."""
    return re.sub(r'"account_id":\s*"[0-9a-f]+"', '"account_id": "<скрыто>"', text)


# ── 1. архив исходников ──
# файлы под git и новые, ещё не добавленные (кроме игнорируемых: .env, node_modules, dist…)
files = subprocess.run(['git', 'ls-files', '--cached', '--others', '--exclude-standard'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split('\n')
files = [f for f in files if f and not f.startswith(('.claude/', 'review/')) and os.path.isfile(os.path.join(ROOT, f))]  # удалённые, но ещё не закоммиченные — пропускаем
zpath = os.path.join(OUT, 'chain-of-consequences-source.zip')
with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for f in files:
        data = open(os.path.join(ROOT, f), 'rb').read()
        if f == 'wrangler.jsonc':
            data = private(data.decode('utf-8')).encode('utf-8')
        z.writestr('chain-of-consequences/' + f, data)
    built = os.path.join(ROOT, 'dist', 'site', 'index.html')
    if os.path.exists(built):
        z.write(built, 'chain-of-consequences/site-built.html')
    for name in ('PROMPT.md', 'PROJECT.md'):
        if os.path.exists(os.path.join(OUT, name)):
            z.write(os.path.join(OUT, name), 'chain-of-consequences/review/' + name)
print('архив:', os.path.getsize(zpath) // 1024, 'КБ,', len(files), 'файлов')

# ── 2. код одним файлом ──
tree = '\n'.join(sorted(files))
parts = ['# Chain of Consequences — главный код одним файлом\n',
         'Полный проект — в chain-of-consequences-source.zip. Здесь: дерево файлов, правила проекта, '
         'клиентский JS, CSS (без встроенного спрайта флагов), заголовок страницы, сборка и проверки. '
         'Тексты глав (src/body.html, src/sections/strany.html) и словари переводов не включены — они большие; '
         'сам текст сайта есть в content-ru.md.\n',
         '## Дерево файлов\n\n```\n' + tree + '\n```\n']
for f in ['ARCHITECTURE.md', 'README.md', 'tools/gen/README.md', 'src/head.html', 'src/app.js', 'src/style.css', 'tools/build.py', 'tools/site_build.py',
          'tools/sec_audit.py', 'tools/check_i18n.py', 'tools/check.sh', 'tools/serve.py', 'tools/check_links.py', 'package.json', 'wrangler.jsonc']:
    lang = {'py': 'python', 'js': 'javascript', 'css': 'css', 'html': 'html', 'md': 'markdown', 'sh': 'sh', 'json': 'json', 'jsonc': 'json'}[f.rsplit('.', 1)[1]]
    text = private(rd(*f.split('/')))
    fence = '````' if '```' in text else '```'
    parts.append('## %s\n\n%s%s\n%s\n%s\n' % (f, fence, lang, text.rstrip('\n'), fence))
open(os.path.join(OUT, 'code-bundle.md'), 'w', encoding='utf-8').write('\n'.join(parts))
print('code-bundle.md:', os.path.getsize(os.path.join(OUT, 'code-bundle.md')) // 1024, 'КБ')

# ── 3. текст сайта по главам ──
page = rd('dist', 'chain-of-consequences.html')
page = re.sub(r'<(script|style|svg|select|noscript)\b.*?</\1>', ' ', page, flags=re.S)
page = re.sub(r'<table class="ctbl".*?</table>', '\n[таблица всех стран: ~200 строк цифр, см. сайт]\n', page, flags=re.S)
out = ['# Chain of Consequences — текст сайта (RU)\n',
       'Извлечено из собранной страницы. Картинки, карта и интерактивы опущены; ссылки показаны как [текст](адрес).\n']
for m in re.finditer(r'<section class="view" id="([\w-]+)"[^>]*data-title="([^"]*)"[^>]*>(.*?)</section>', page, flags=re.S):
    vid, title, body = m.groups()
    body = re.sub(r'<a [^>]*href="(https://[^"]+)"[^>]*>(.*?)</a>', lambda a: '[%s](%s)' % (re.sub(r'<[^>]+>', '', a.group(2)), a.group(1)), body, flags=re.S)
    body = re.sub(r'<(h1|h2)[^>]*>', '\n\n### ', body)
    body = re.sub(r'<h3[^>]*>', '\n\n**', body).replace('</h3>', '**\n')
    body = re.sub(r'<(p|li|dt|dd|div|tr|summary)[^>]*>', '\n', body)
    body = html.unescape(re.sub(r'<[^>]+>', ' ', body))
    body = '\n'.join(re.sub(r'[ \t]+', ' ', ln).strip() for ln in body.split('\n'))
    body = re.sub(r'\n{3,}', '\n\n', body).strip()
    out.append('\n---\n\n## %s  `#%s`\n\n%s\n' % (html.unescape(title), vid, body))
open(os.path.join(OUT, 'content-ru.md'), 'w', encoding='utf-8').write('\n'.join(out))
print('content-ru.md:', os.path.getsize(os.path.join(OUT, 'content-ru.md')) // 1024, 'КБ')

# ── 4. снимки экрана (по желанию) ──
SHOTS = [('01-glavnaya', 'glavnaya', 1280, 2000), ('02-smartfon-dobycha', 'dobycha', 1280, 2600), ('03-strany-obzor-karta', 'strany', 1280, 2200),
         ('04-strany-klimat', 'strany-klimat', 1280, 2400), ('05-strany-othody', 'strany-othody', 1280, 3600),
         ('06-strany-perenos-gonka', 'strany-perenos', 1280, 3000), ('07-strany-lesa', 'strany-lesa', 1280, 2400),
         ('08-strany-tablica-kartochki', 'strany-karty', 1280, 2600), ('09-strany-vyvod', 'strany-vyvod', 1280, 2600),
         ('10-telefon-375px', 'strany', 375, 2200)]
if '--no-shots' not in sys.argv:
    chrome = next((c for c in ('/usr/bin/chromium', '/usr/bin/google-chrome') if os.path.exists(c)), None)
    try:
        import urllib.request
        urllib.request.urlopen('http://127.0.0.1:8766/', timeout=3)
        up = True
    except Exception:
        up = False
    if chrome and up:
        sd = os.path.join(OUT, 'screenshots')
        os.makedirs(sd, exist_ok=True)
        prof = os.path.join(OUT, '.chrome-profile')
        for name, vid, w, h in SHOTS:
            subprocess.run([chrome, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--no-first-run', '--user-data-dir=' + prof,
                            '--force-prefers-reduced-motion', '--virtual-time-budget=6000', '--window-size=%d,%d' % (w, h),
                            '--screenshot=' + os.path.join(sd, name + '.png'), 'http://127.0.0.1:8766/#' + vid],
                           capture_output=True, timeout=90)
            time.sleep(0.2)
        import shutil
        shutil.rmtree(prof, ignore_errors=True)  # временный профиль браузера
        print('снимков:', len([f for f in os.listdir(sd) if f.endswith('.png')]))
    else:
        print('снимки пропущены: нужен chromium и запущенный python3 -I tools/serve.py')
