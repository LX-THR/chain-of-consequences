"""Данные и шаблоны интерактивов (#wdata, список стран, значки) и полосы-графики."""
from .core import *  # noqa: F401,F403 — общие помощники, данные, out


# ═════════ данные и шаблоны для интерактивов ═════════
def wrow(k):
    d = DATA[k]
    return [d.get('terr24'), d.get('mix'), d.get('mix_y', 0), d.get('fs'), d.get('ewt'), d.get('ewd')]


WDATA = {k: wrow(k) for k in DATA if k != '_meta' and DATA[k].get('reg') and k in NAMES}
Wm = DATA['_meta']['world']
WDATA['WORLD'] = [None, Wm['mix'], 0, None, Wm['ewt'], Wm['ewd']]
OPTS = ''.join('<option value="%s">%s</option>' % (k, t(*C[k.lower()])) for k in sorted(WDATA, key=lambda k: NAMES[k][0] if k in NAMES else '') if k in NAMES)
ICONS = (
    '<svg class="icons" aria-hidden="true" focusable="false" width="0" height="0"><defs>'
    '<symbol id="ic0" viewBox="0 0 24 24"><rect x="7" y="2" width="10" height="20" rx="2"/><rect x="9" y="4.5" width="6" height="13" rx=".5" class="s"/></symbol>'
    '<symbol id="ic1" viewBox="0 0 24 24"><rect x="4" y="5" width="16" height="10" rx="1.2"/><rect x="5.6" y="6.5" width="12.8" height="7" class="s"/><path d="M2 17h20l-1.5 2.5h-17z"/></symbol>'
    '<symbol id="ic2" viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="12" rx="1.2"/><rect x="4.6" y="5.6" width="14.8" height="8.8" class="s"/><path d="M10 16h4v3h3v1.5H7V19h3z"/></symbol>'
    '<symbol id="ic3" viewBox="0 0 24 24"><path d="M7 7h9l1.5 12a1.5 1.5 0 0 1-1.5 1.5H7A1.5 1.5 0 0 1 5.5 19z"/><path d="M8 4h7v3H8z"/><path d="M17 9.5c3 0 3 6 0 6" fill="none" stroke-width="1.8" class="k"/></symbol>'
    '<symbol id="ic4" viewBox="0 0 24 24"><rect x="6" y="2" width="12" height="20" rx="1.5"/><path d="M6.5 9.5h11" class="k" stroke-width="1.2"/><path d="M8.5 5v2.5M8.5 12v4" class="k" stroke-width="1.4"/></symbol>'
    '<symbol id="ic5" viewBox="0 0 24 24"><path d="M4 13a8 8 0 0 1 16 0v5a2 2 0 0 1-2 2h-1v-7h3M4 13v5a2 2 0 0 0 2 2h1v-7H4" /></symbol>'
    '</defs></svg>')
t('Выберите страну', 'Choose a country', 'აირჩიეთ ქვეყანა')
SEL_LABEL = t('Страна', 'Country', 'ქვეყანა')


def csel(sid, default):
    """Выбор страны: список подставляет app.js из шаблона #csel-tpl (без JS блок скрыт)."""
    return ('<label class="csel"><span>%s</span><i class="fl f-%s" aria-hidden="true"></i><select id="%s" data-def="%s">'
            '<option value="%s">%s</option></select></label>') % (SEL_LABEL, default.lower(), sid, default, default, t(*C[default.lower()]) if default != 'WORLD' else t('Весь мир', 'The whole world', 'მთელი მსოფლიო'))


def ival(ru, en, ka):
    """Строка для app.js: регистрируем перевод (T() в браузере) и ничего не выводим."""
    t(ru, en, ka)


MIXN = [('Уголь', 'Coal', 'ნახშირი'), ('Газ', 'Gas', 'გაზი'), ('Нефть', 'Oil', 'ნავთობი'), ('Атом', 'Nuclear', 'ატომი'),
        ('ГЭС', 'Hydro', 'ჰესი'), ('Солнце', 'Solar', 'მზე'), ('Ветер', 'Wind', 'ქარი'), ('Биоэнергия', 'Bioenergy', 'ბიოენერგია'), ('Прочие ВИЭ', 'Other renewables', 'სხვა განახლებადი')]
for x in MIXN:
    t(*x)

# ═════════ полосы ═════════
def bars(items, unit, maxv, cls=''):
    rows = ''
    for code, v in items:
        if v is None:
            rows += '<div class="hb"><span class="hb-n">%s%s</span><span class="hb-t"></span><b class="hb-na">%s</b></div>\n' % (F(code), t(*C[code]), t('нет данных', 'no data', 'მონაცემები არ არის'))
        else:
            w = max(0.6, min(100, v / maxv * 100))
            rows += '<div class="hb"><span class="hb-n">%s%s</span><span class="hb-t"><i style="--w:%.1f%%"></i></span><b>%s</b></div>\n' % (F(code), t(*C[code]), w, pct(v) if unit == '%' else n(v, 1, unit))
    return '<div class="hbars %s">\n%s</div>\n' % (cls, rows)


def key(code):
    return 'EU' if code == 'eu' else code.upper()


def fbars(items):
    """Изменение (−/+) от центра: потери влево, рост вправо."""
    mx = max(abs(v) for c, v in items if v is not None)
    rows = ''
    for code, v in items:
        w = max(0.6, abs(v) / mx * 50)
        rows += ('<div class="hb fb"><span class="hb-n">%s%s</span><span class="hb-t"><i class="%s" style="--w:%.1f%%"></i></span><b class="%s">%s</b></div>\n') % (
            F(code), t(*C[code]), 'neg' if v < 0 else 'pos', w, 'down' if v < 0 else 'up', sgn(v))
    return '<div class="hbars fbars">\n%s</div>\n' % rows


def years(field, base):
    """Подпись «для X, Y — 2024», если у части карточек данные за другой год."""
    other = {}
    for c in ORDER:
        y = DATA[key(c)].get(field + '_y')
        if y and y != base:
            other.setdefault(y, []).append(c)
    return other
