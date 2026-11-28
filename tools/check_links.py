"""Проверяет, живы ли внешние ссылки сайта (src/body.html и src/app.js).

Запуск: python3 -I tools/check_links.py
Печатает только проблемные ссылки. 401/403/429 часто означают защиту от ботов
(сайт жив, но не пускает скрипты) — такие ссылки стоит открыть руками.
"""
import concurrent.futures as cf
import os
import re
import ssl
import urllib.error
import urllib.request

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'


def urls():
    found = []
    sec = os.path.join(ROOT, 'src', 'sections')
    names = ['body.html', 'app.js'] + ['sections/' + f for f in sorted(os.listdir(sec)) if f.endswith('.html')]
    for name in names:
        text = open(os.path.join(ROOT, 'src', *name.split('/')), encoding='utf-8').read()
        found += re.findall(r'https?://[^\s"\'<>)]+', text)
    seen, out = set(), []
    for u in found:
        u = u.replace('&amp;', '&').rstrip('.,;')
        if u not in seen:
            seen.add(u)
            out.append(u)
    return out


def check(u):
    ctx = ssl.create_default_context()
    last = None
    for method in ('HEAD', 'GET'):
        req = urllib.request.Request(u, method=method, headers={'User-Agent': UA, 'Accept': 'text/html,*/*', 'Accept-Language': 'en'})
        try:
            with urllib.request.urlopen(req, timeout=20, context=ctx) as r:
                return u, r.status, r.geturl()
        except urllib.error.HTTPError as e:
            last = (u, e.code, '')
            if e.code in (404, 410) and method == 'GET':  # некоторые сайты отвечают 404 только на HEAD
                break
        except Exception as e:  # DNS, TLS, таймаут
            last = (u, 0, type(e).__name__ + ': ' + str(e)[:80])
    return last


def main():
    us = urls()
    with cf.ThreadPoolExecutor(8) as ex:
        res = list(ex.map(check, us))
    bad = [r for r in res if not (200 <= r[1] < 400)]
    for u, code, info in sorted(bad, key=lambda r: r[1]):
        kind = 'НЕТ СТРАНИЦЫ' if code in (404, 410) else 'НЕДОСТУПНА' if code == 0 else 'ЗАЩИТА ОТ БОТОВ?' if code in (401, 403, 429) else 'ОШИБКА'
        print('%-16s %3s  %s  %s' % (kind, code or '-', u, info))
    moved = [r for r in res if 200 <= r[1] < 400 and r[2].split('#')[0].rstrip('/') != r[0].split('#')[0].rstrip('/')]
    print('\nвсего %d, ok %d, проблемных %d, с переадресацией %d' % (len(us), len(res) - len(bad), len(bad), len(moved)))


if __name__ == '__main__':
    main()
