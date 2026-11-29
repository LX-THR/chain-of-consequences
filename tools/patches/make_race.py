"""Одноразово: накопленные выбросы CO₂ по годам (Global Carbon Budget 2026) для «гонки» 1850→2025.

Запуск: python3 -I tools/patches/make_race.py <cumulative-co-emissions.csv> assets/race.json
Берёт страны, которые хоть раз входили в первую десятку в 1850, 1875, … 2025.
"""
import csv
import json
import sys

src, out = sys.argv[1:3]
S = {}
for r in csv.DictReader(open(src, encoding='utf-8')):
    c, y = r['Code'], int(r['Year'])
    if (len(c) == 3 or c == 'OWID_WRL') and 1850 <= y <= 2025 and r['Cumulative CO₂ emissions']:
        S.setdefault(c, {})[y] = float(r['Cumulative CO₂ emissions'])
pool = set()
for y in range(1850, 2026, 25):
    top = sorted((v.get(y, 0), c) for c, v in S.items() if c != 'OWID_WRL')[-10:]
    pool |= {c for _, c in top}
years = list(range(1850, 2026))
res = {'years': [years[0], years[-1]], 'world': [round(S['OWID_WRL'].get(y, 0) / 1e9, 2) for y in years],
       's': {c: [round(S[c].get(y, 0) / 1e9, 2) for y in years] for c in sorted(pool)}}
json.dump(res, open(out, 'w'), separators=(',', ':'))
print('стран в гонке:', len(pool), sorted(pool), '| размер', len(json.dumps(res, separators=(',', ':'))) // 1024, 'КБ')
