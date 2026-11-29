"""Проверка переводов: у каждой русской фразы на странице есть перевод EN и KA.

Запуск: python3 -I tools/check_i18n.py [dist/chain-of-consequences.html]
Печатает I18N_OK или список проблем (и выходит с кодом 1).

Повторяет логику перевода в src/app.js:
- текстовые узлы вне script/style/noscript и вне [data-notr], ключ — фраза с нормализованными пробелами;
- атрибуты aria-label, title, data-title;
- строки T('…') в src/app.js (их app.js переводит при показе).
Фраза без кириллицы (числа, названия вроде «Global Carbon Budget») перевода не требует.
Дополнительно: ключи en.json и ka.json совпадают, в переводах нет кириллицы,
студии «Смартфона» (studies-*.json) переведены полностью.
"""
import html.parser
import json
import os
import re
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
CYR = re.compile('[А-Яа-яЁё]')
# намеренно трёхъязычные подписи (их понимают читатели любого языка)
EXEMPT = {'Язык · Language · ენა'}


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def load(name):
    return json.load(open(os.path.join(ROOT, 'src', 'i18n', name), encoding='utf-8'))


class Walker(html.parser.HTMLParser):
    SKIP = {'script', 'style', 'noscript'}
    VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr',
            'use', 'path', 'rect', 'circle', 'stop', 'line', 'polyline', 'polygon', 'ellipse'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.texts, self.attrs = [], [], []

    def skipping(self):
        return any(tag in self.SKIP or notr for tag, notr in self.stack)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for k in ('aria-label', 'title', 'data-title'):
            if a.get(k):
                self.attrs.append(a[k])
        if tag not in self.VOID:
            self.stack.append((tag, 'data-notr' in a))

    def handle_startendtag(self, tag, attrs):
        a = dict(attrs)
        for k in ('aria-label', 'title', 'data-title'):
            if a.get(k):
                self.attrs.append(a[k])

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        if not self.skipping():
            k = norm(data)
            if k:
                self.texts.append(k)


def main():
    page = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'dist', 'chain-of-consequences.html')
    en, ka = load('en.json'), load('ka.json')
    nums = load('nums-en.json')
    problems = []

    # 1. словари: одинаковые ключи, переводы без кириллицы
    for k in sorted(set(en) ^ set(ka)):
        problems.append('ключ только в %s: %s' % ('en' if k in en else 'ka', k[:80]))
    for lang, d in (('en', en), ('ka', ka)):
        for k, v in d.items():
            if not isinstance(v, str) or not v.strip():
                problems.append('пустой перевод %s: %s' % (lang, k[:80]))
            elif CYR.search(v):
                problems.append('кириллица в переводе %s: %s → %s' % (lang, k[:50], v[:50]))

    # 2. текст и атрибуты собранной страницы
    w = Walker()
    w.feed(open(page, encoding='utf-8').read())
    for k in set(w.texts):
        if CYR.search(k) and k not in EXEMPT:
            for lang, d in (('en', en), ('ka', ka)):
                if k not in d:
                    problems.append('нет перевода %s (текст): %s' % (lang, k[:90]))
        elif re.fullmatch(r'[−+\-]?[\d\s ]*\d,\d+\s*[%а-яА-Я]*', k) and k not in nums and not CYR.search(k):
            problems.append('число с запятой без записи в nums-en.json: %s' % k)
    for v in set(w.attrs):
        k = norm(v)
        if CYR.search(k) and k not in EXEMPT:
            for lang, d in (('en', en), ('ka', ka)):
                if k not in d:
                    problems.append('нет перевода %s (атрибут): %s' % (lang, k[:90]))

    # 3. строки, которые app.js переводит при показе: T('…')
    js = open(os.path.join(ROOT, 'src', 'app.js'), encoding='utf-8').read()
    for m in re.finditer(r"\bT\('((?:[^'\\]|\\.)*)'\)", js):
        raw = m.group(1)  # T() ищет ключ как есть, вместе с пробелами по краям
        if CYR.search(raw):
            for lang, d in (('en', en), ('ka', ka)):
                if raw not in d and norm(raw) not in d:
                    k = raw
                    problems.append('нет перевода %s (T в app.js): %s' % (lang, k[:90]))
    # подписи шкал карты: T(sc[2]) берёт их из таблицы SC в app.js
    sc = re.search(r'var SC = \{(.*?)\n    \};', js, re.S)
    if sc:
        for k in re.findall(r"'([^']*[А-Яа-яЁё][^']*)'\]", sc.group(1)):
            for lang, d in (('en', en), ('ka', ka)):
                if norm(k) not in d:
                    problems.append('нет перевода %s (шкала карты): %s' % (lang, k[:90]))

    # 4. исследования «Смартфона»: та же структура, без кириллицы
    sen, ska = load('studies-en.json'), load('studies-ka.json')
    if json.dumps(sen, sort_keys=True).count('"') != json.dumps(ska, sort_keys=True).count('"') or len(sen) != len(ska):
        problems.append('studies-en.json и studies-ka.json различаются по структуре')
    for lang, d in (('en', sen), ('ka', ska)):
        if CYR.search(json.dumps(d, ensure_ascii=False)):
            problems.append('кириллица в studies-%s.json' % lang)

    if problems:
        for p in sorted(set(problems)):
            print('I18N:', p)
        print('I18N_FAIL: %d проблем' % len(set(problems)))
        sys.exit(1)
    print('I18N_OK: %d фраз на странице, %d в словарях' % (len({k for k in w.texts if CYR.search(k)}), len(en)))


if __name__ == '__main__':
    main()
