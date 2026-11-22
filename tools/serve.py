"""Локальный сервер dist/site с заголовками из _headers (как на Cloudflare Pages / Netlify).

Запуск: python3 -I tools/serve.py [порт]   → http://127.0.0.1:8766
Только 127.0.0.1; правила _headers: блоки «/путь» и строки «  Имя: значение».
HSTS и upgrade-insecure-requests на http://127.0.0.1 браузер игнорирует.
"""
import functools
import http.server
import os
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dist', 'site'))


def load_rules():
    rules, cur = [], None
    for line in open(os.path.join(ROOT, '_headers'), encoding='utf-8'):
        if not line.strip():
            continue
        if not line[0].isspace():
            cur = (line.strip(), [])
            rules.append(cur)
        elif cur:
            k, _, v = line.strip().partition(':')
            cur[1].append((k.strip(), v.strip()))
    return rules


def match(pattern, path):
    return path == pattern or (pattern.endswith('*') and path.startswith(pattern[:-1]))


class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        path = self.path.split('?')[0].split('#')[0]
        if path == '/':
            path = '/index.html'
        for pat, hs in load_rules():
            if match(pat, path):
                for k, v in hs:
                    self.send_header(k, v)
        super().end_headers()

    def send_error(self, code, message=None, explain=None):
        if code == 404 and os.path.exists(os.path.join(ROOT, '404.html')):
            body = open(os.path.join(ROOT, '404.html'), 'rb').read()
            self.send_response(404)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().send_error(code, message, explain)


port = int(sys.argv[1]) if len(sys.argv) > 1 else 8766
http.server.ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=ROOT)).serve_forever()
