"""Одноразово: вывоз пластиковых отходов ЕС за пределы ЕС по странам (Евростат, Comext DS-045409,
товар 3915 «отходы, обрезки и лом пластмасс», экспорт, 2024 и 2025 годы).

Скачать: https://ec.europa.eu/eurostat/api/comext/dissemination/statistics/1.0/data/DS-045409?format=JSON&freq=A&reporter=EU&product=3915&flow=2&indicators=QUANTITY_IN_100KG&time=2025&time=2024
Запуск: python3 -I tools/patches/make_plastic.py <comext.json> assets/eu-plastic.json
"""
import json
import sys

src, out = sys.argv[1:3]
d = json.load(open(src))
dims, sizes = d['id'], d['size']
cat = {k: d['dimension'][k]['category'] for k in dims}
inv = {k: {v: c for c, v in cat[k]['index'].items()} for k in dims}
EU = set('AT BE BG HR CY CZ DK EE FI FR DE GR HU IE IT LV LT LU MT NL PL PT RO SK SI ES SE'.split())
iso = json.load(open('/usr/share/iso-codes/json/iso_3166-1.json'))['3166-1']
A3 = {c['alpha_2']: c['alpha_3'] for c in iso}
res = {}
for k, v in d['value'].items():
    k, pos = int(k), {}
    for dim, sz in reversed(list(zip(dims, sizes))):
        pos[dim] = k % sz
        k //= sz
    p, y = inv['partner'][pos['partner']], inv['time'][pos['time']]
    res.setdefault(p, {})[y] = round(v / 10)  # 100 кг → т
total = {y: res['EXT_EU'][y] for y in ('2024', '2025')}
dest = sorted(((v.get('2025', 0), p) for p, v in res.items() if p not in EU and p in A3), reverse=True)
top = [{'i': A3[p], 't25': t, 't24': res[p].get('2024', 0)} for t, p in dest[:12]]
json.dump({'total': total, 'top': top}, open(out, 'w'), indent=0)
print('всего вне ЕС:', total, '| топ:', [(x['i'], x['t25'], round(x['t25'] / total['2025'] * 100, 1)) for x in top])
