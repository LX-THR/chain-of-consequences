"""Статический аудит безопасности страницы."""
import re
import sys
from html.parser import HTMLParser
from urllib.parse import urlparse

p = sys.argv[1]
h = open(p, encoding='utf-8').read()
scripts = re.findall(r'<script\b[^>]*>(.*?)</script>', h, re.S)
js = '\n'.join(scripts)
R = []


def rep(sev, what, detail=''):
    R.append((sev, what, detail))


# 1. опасные API
for pat, name in [(r'\beval\s*\(', 'eval'), (r'new\s+Function\s*\(', 'new Function'), (r'document\.write', 'document.write'),
                  (r'setTimeout\s*\(\s*[\'"]', 'setTimeout со строкой'), (r'\.outerHTML\s*=', 'outerHTML='), (r'insertAdjacentHTML', 'insertAdjacentHTML')]:
    for m in re.finditer(pat, js):
        rep('ВЫСОКИЙ', name, js[max(0, m.start() - 40):m.end() + 40].replace('\n', ' '))
# innerHTML — перечислить все места, чтобы проверить вручную источник данных
for m in re.finditer(r'(\w+)\.innerHTML\s*=\s*([^;]{0,140})', js):
    rep('ПРОВЕРИТЬ', 'innerHTML', m.group(0)[:170])
# 2. обработчики-атрибуты и javascript: ссылки
for m in re.finditer(r'\son[a-z]+\s*=\s*["\']', h):
    rep('СРЕДНИЙ', 'inline-обработчик', h[m.start():m.start() + 60])
for m in re.finditer(r'href\s*=\s*["\']\s*javascript:', h, re.I):
    rep('ВЫСОКИЙ', 'javascript: ссылка', h[m.start():m.start() + 60])


# 3. ссылки
class P(HTMLParser):
    def __init__(s):
        super().__init__()
        s.links = []
        s.res = []

    def handle_starttag(s, t, a):
        a = dict(a)
        if t == 'a' and 'href' in a:
            s.links.append(a)
        if t in ('link', 'script', 'img', 'iframe') and (a.get('href') or a.get('src')):
            s.res.append((t, a.get('href') or a.get('src')))


pp = P()
pp.feed(h)
hosts = {}
for a in pp.links:
    u = a['href']
    if u.startswith('#'):
        continue
    pu = urlparse(u)
    if pu.scheme != 'https':
        rep('СРЕДНИЙ', 'ссылка не https', u)
    hosts[pu.netloc] = hosts.get(pu.netloc, 0) + 1
for t, u in pp.res:
    rep('ИНФО', 'внешний ресурс ' + t, u)
# ссылки, создаваемые скриптом
for m in re.finditer(r'href="\'\s*\+\s*esc\(s\.url\)\s*\+\s*\'"[^>]*', js):
    rep('ИНФО', 'ссылка из скрипта', m.group(0)[:120])
for m in re.finditer(r"rel\s*=\s*'([^']*)'|\.rel\s*=\s*'([^']*)'|rel=\\?\"([^\"\\]*)", js):
    rep('ИНФО', 'rel в скрипте', m.group(0))
for m in re.finditer(r'https?://[^\s\'"]+', js):
    pu = urlparse(m.group(0))
    if pu.netloc not in hosts:
        hosts.setdefault('[js] ' + pu.netloc, 0)
        hosts['[js] ' + pu.netloc] += 1

# 4. «</script» и «<!--» внутри встроенного JSON ломают разбор страницы
for i, s in enumerate(scripts):
    if re.search(r'</script|<!--', s, re.I):
        rep('ВЫСОКИЙ', 'опасная последовательность в скрипте', str(i))

# 5. личные данные и пути
import subprocess
try:  # почта автора берётся из git в момент запуска, а не хранится в репозитории
    _me = subprocess.run(['git', 'config', 'user.email'], capture_output=True, text=True).stdout.strip()
except Exception:
    _me = ''
if _me:
    for m in re.finditer(re.escape(_me.split('@')[0]), h, re.I):
        rep('ВЫСОКИЙ', 'почта/имя автора', h[max(0, m.start() - 30):m.end() + 30])
for pat, name in [(r'[\w.+-]+@[\w-]+\.[\w.]+', 'e-mail'), (r'/home/\w+', 'локальный путь'), (r'/tmp/claude', 'путь scratchpad'),
                  (r'localhost', 'localhost'), (r'(?i)api[_-]?key|token|secret|password', 'секреты')]:
    for m in re.finditer(pat, h):
        rep('ВЫСОКИЙ' if name != 'localhost' else 'СРЕДНИЙ', name, h[max(0, m.start() - 30):m.end() + 30].replace('\n', ' '))

# 6. хранилище: читаем ли значения без проверки
for m in re.finditer(r"load\('([\w-]+)',\s*'([\w-]+)'\)", js):
    rep('ПРОВЕРИТЬ', 'значение из localStorage', m.group(0))

for r in R:
    print(*r, sep=' | ')
print('\nДомены ссылок:')
for k, v in sorted(hosts.items(), key=lambda x: -x[1]):
    print(f'  {v:3} {k}')
print('\nВсего ссылок:', len([a for a in pp.links if not a["href"].startswith("#")]), '| скриптов:', len(scripts))
