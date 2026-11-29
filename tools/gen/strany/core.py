"""Общее для генератора раздела «Страны»: перевод t(), числа, данные, флаги, разметка фактов и глав.

Все модули глав делают `from .core import *` и добавляют свою главу в общий список `out`.
"""
import decimal
import html
import json
import os
import re

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
EN, KA = {}, {}


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def t(ru, en, ka):
    k = norm(ru)
    for d, v in ((EN, en), (KA, ka)):
        if k in d and d[k] != v:
            raise SystemExit('разные переводы для: ' + k)
        d[k] = v
    return html.escape(ru, quote=False)


def a(url, label_ru, label_en, label_ka):
    assert url.startswith('https://')
    return '<a href="%s" target="_blank" rel="noopener noreferrer">%s</a>' % (html.escape(url), t(label_ru, label_en, label_ka))


# ── данные по всем странам (Global Carbon Budget 2026, Ember 2026, Всемирный банк, ФАО, Global E-waste Monitor 2024) ──
DATA = json.load(open(os.path.join(ROOT, 'assets', 'world-data.json'), encoding='utf-8'))
NAMES = json.load(open(os.path.join(ROOT, 'assets', 'world-names.json'), encoding='utf-8'))
PRESETS = json.load(open(os.path.join(ROOT, 'assets', 'map-presets.json'), encoding='utf-8'))
CENT = json.load(open(os.path.join(ROOT, 'assets', 'map-centroids.json'), encoding='utf-8'))
RACE = json.load(open(os.path.join(ROOT, 'assets', 'race.json'), encoding='utf-8'))
PLAST = json.load(open(os.path.join(ROOT, 'assets', 'eu-plastic.json'), encoding='utf-8'))


def F(code, lg=False):
    """Флаг страны (спрайт из src/parts/flags.css)."""
    return '<i class="fl f-%s%s" aria-hidden="true"></i>' % (code.lower(), ' fl-lg' if lg else '')


def jattr(o):
    """JSON в атрибут data-*: компактно и с экранированием."""
    return html.escape(json.dumps(o, ensure_ascii=False, separators=(',', ':')), quote=True)


def num(v, d=1):
    if v is None:
        return None
    # округление «половина вверх» от короткой десятичной записи числа — так же, как rnd() в src/app.js
    q = decimal.Decimal(repr(float(v))).quantize(decimal.Decimal(1).scaleb(-d), rounding=decimal.ROUND_HALF_UP)
    s = '%.*f' % (d, q) if d else str(int(q))
    if s.startswith('-') and float(q) == 0:
        s = s[1:]
    return s.replace('.', ',')


NUMS_EN = {}


def pct(v):
    if v == 0:
        return '0%'
    if 0 < v < 0.005:
        return '<0,01%'  # иначе округлилось бы до «0,00%»
    return n(v, 2 if v < 0.1 else 1 if v < 10 else 0, '%')


def sgn(v, suffix='%'):
    """Изменение со знаком: +4,4% / −13,3% / 0%."""
    if round(v, 1) == 0:
        return '0' + suffix
    out = ('+' if v > 0 else '−') + num(abs(v), 1) + suffix
    if ',' in out:
        NUMS_EN[out] = out.replace(',', '.')
    return out


def n(v, d=1, suffix=''):
    s = num(v, d) + suffix
    if ',' in s:
        NUMS_EN[s] = s.replace(',', '.')
    return s

from .sources import S  # noqa: E402 — справочник источников


def src(*keys):
    return ''.join(a(*S[k]) for k in keys)


def cite(keys, how, why):
    return ('<dl class="cite"><div><dt>Откуда</dt><dd>%s</dd></div>\n<div><dt>Как получено</dt><dd>%s</dd></div>\n'
            '<div><dt>Почему верим</dt><dd>%s</dd></div></dl>') % (src(*keys), t(*how), t(*why))


def fact(h3, chain, p, keys, how, why, ctx=None, tag='fact'):
    tg = {'fact': 'Факт', 'show': 'Наглядно'}[tag]
    ch = ''.join('<li%s>%s</li>' % (' class="end"' if i == len(chain) - 1 else '', t(*c)) for i, c in enumerate(chain))
    return ('<article class="card fact"><div class="top"><span class="tag t-%s">%s</span></div>\n<h3>%s</h3>\n'
            '<ul class="chain">%s</ul>\n<p>%s</p>\n%s%s\n</article>\n') % (
        tag, tg, t(*h3), ch, t(*p), ('<p class="ctx">%s</p>\n' % t(*ctx)) if ctx else '', cite(keys, how, why))


def chead(label, h2, p):
    return '<div class="chead"><div class="label">%s</div><h2>%s</h2><p>%s</p></div>\n' % (t(*label), t(*h2), t(*p))


def section(vid, title, body, hidden=True):
    return ('<!-- ═════════ СТРАНЫ: %s ═════════ -->\n<section class="view" id="%s" data-view="%s" data-section="countries" data-title="%s"%s>\n'
            '<div class="wrap">\n%s</div>\n</section>\n\n') % (vid, vid, vid, t(*title), ' hidden' if hidden else '', body)


# названия стран (карточки) и регионы
C = {k.lower(): tuple(v) for k, v in NAMES.items()}
C['eu'] = ('Евросоюз', 'European Union', 'ევროკავშირი')
REG = {'Europe': ('Европа', 'Europe', 'ევროპა'), 'Asia': ('Азия', 'Asia', 'აზია'), 'Americas': ('Америка', 'Americas', 'ამერიკა'),
       'Africa': ('Африка', 'Africa', 'აფრიკა'), 'Oceania': ('Океания', 'Oceania', 'ოკეანეთი')}
ORDER = ['nor', 'swe', 'dnk', 'deu', 'fra', 'gbr', 'pol', 'eu', 'rus',
         'chn', 'ind', 'jpn', 'kor', 'idn', 'vnm', 'kaz', 'tur', 'geo', 'arm', 'aze', 'irn', 'sau', 'are', 'qat',
         'usa', 'can', 'mex', 'cri', 'bra', 'chl', 'cod', 'gha', 'nga', 'zaf', 'aus']
NC = len(ORDER)  # 35 карточек: 34 страны и Евросоюз
WORLD = sorted([k for k, v in DATA.items() if k not in ('_meta', 'EU') and v.get('reg') and k in NAMES and k.lower() not in ORDER],
               key=lambda k: NAMES[k][0])

out = []
