"""Одноразово: разрезает собранный cena-ekrana.html на исходники в src/."""
import json
import os
import sys

page = sys.argv[1]
L = open(page, encoding='utf-8').read().split('\n')
os.makedirs('src/i18n', exist_ok=True)


def line(n):
    return L[n - 1]


def write(path, text):
    open(path, 'w', encoding='utf-8').write(text)


def compact(obj):
    return json.dumps(obj, ensure_ascii=False)


def pretty(obj):
    return json.dumps(obj, ensure_ascii=False, indent=1) + '\n'


def grab_pair(n, prefix, mid, suffix):
    s = line(n)
    assert s.startswith(prefix) and s.endswith(suffix), n
    body = s[len(prefix):-len(suffix)]
    a, b = body.split(mid, 1) if body.count(mid) == 1 else (None, None)
    if a is None:  # разделитель встречается в тексте — ищем по разбору JSON
        dec = json.JSONDecoder()
        oa, end = dec.raw_decode(body)
        assert body[end:end + len(mid)] == mid
        a, b = body[:end], body[end + len(mid):]
    oa, ob = json.loads(a), json.loads(b)
    assert compact(oa) == a and compact(ob) == b, 'формат JSON не совпадает: %d' % n
    return oa, ob


assert line(10) == '<style>' and line(21) == '</style>' and line(22) == '<style>' and line(567) == '</style>'
assert line(1259) == '<script>' and line(1553) == '</script>'

en, ka = grab_pair(1272, '  var DICTS = { en: ', ', ka: ', ' };')
nen, nka = grab_pair(1273, '  var NUMS = { en: ', ', ka: ', ' };')
sen = json.loads(line(1391)[len('  var STUDIES_EN = '):-1]); assert compact(sen) == line(1391)[len('  var STUDIES_EN = '):-1]
ska = json.loads(line(1392)[len('  var STUDIES_KA = '):-1]); assert compact(ska) == line(1392)[len('  var STUDIES_KA = '):-1]
write('src/i18n/en.json', pretty(en)); write('src/i18n/ka.json', pretty(ka))
write('src/i18n/nums-en.json', pretty(nen)); write('src/i18n/nums-ka.json', pretty(nka))
write('src/i18n/studies-en.json', pretty(sen)); write('src/i18n/studies-ka.json', pretty(ska))

write('src/head.html', '\n'.join(L[0:9]) + '\n')
write('src/style.css', '\n'.join(L[22:566]) + '\n')
write('src/body.html', '\n'.join(L[567:1258]) + '\n')
js = L[1259:1552]
js[1272 - 1260] = '  var DICTS = { en: @@I18N_EN@@, ka: @@I18N_KA@@ };'
js[1273 - 1260] = '  var NUMS = { en: @@NUMS_EN@@, ka: @@NUMS_KA@@ };'
js[1391 - 1260] = '  var STUDIES_EN = @@STUDIES_EN@@;'
js[1392 - 1260] = '  var STUDIES_KA = @@STUDIES_KA@@;'
write('src/app.js', '\n'.join(js) + '\n')
print('ok', len(en), len(ka), len(nen), len(sen))
