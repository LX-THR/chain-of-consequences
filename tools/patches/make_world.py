"""Одноразово: цифры по всем странам мира → assets/world-data.json.

Источники (официальные базы, выгрузки Our World in Data):
  Global Carbon Budget 2026 — выбросы на человека (2025, 2024), след потребления (2024), накопленные с 1750 года;
  Ember 2026 — доли чистого и угольного электричества (2025, иначе последний год ≥ 2022);
  Всемирный банк — доступ к электричеству (2024);
  ФАО ООН — площадь лесов (2000 и 2025);
  ООН, Global E-waste Monitor 2024, таблица A2.4 — электроотходы (2022), регион, закон.

Запуск: python3 -I tools/patches/make_world.py <папка с csv> <папка со старыми csv> <gem.txt> assets/world-data.json
"""
import csv
import json
import re
import sys
import unicodedata

new, old, gemtxt, out = sys.argv[1:5]
elec = sys.argv[5] if len(sys.argv) > 5 else None
ISO = json.load(open('/usr/share/iso-codes/json/iso_3166-1.json'))['3166-1']
A3 = {c['alpha_3']: c for c in ISO}


def series(path):
    d = {}
    for r in csv.DictReader(open(path, encoding='utf-8')):
        r = {k.capitalize() if k in ('entity', 'code', 'year') else k: v for k, v in r.items()}
        code = r['Code']
        if not code or (len(code) != 3 and code not in ('OWID_WRL', 'OWID_EU27')):
            continue
        val = [v for k, v in r.items() if k not in ('Entity', 'Code', 'Year')][0]
        if val == '':
            continue
        d.setdefault(code, {})[int(r['Year'])] = float(val)
    return d


def at(d, code, year):
    return d.get(code, {}).get(year)


def latest(d, code, minyear):
    ys = d.get(code, {})
    if not ys:
        return None, None
    y = max(ys)
    return (ys[y], y) if y >= minyear else (None, None)


terr = series(old + '/co-emissions-per-capita.csv')
cons = series(old + '/consumption-co2-per-capita.csv')
lowc = series(old + '/share-electricity-low-carbon.csv')
cum = series(new + '/cumulative-co-emissions.csv')
coal = series(new + '/share-electricity-coal.csv')
acc = series(new + '/share-of-the-population-with-access-to-electricity.csv')
forest = series(new + '/forest-area-km.csv')
WCUM = at(cum, 'OWID_WRL', 2025)


# ── ООН, GEM 2024, таблица A2.4 ──
def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z]', '', s.replace('&', 'and'))


NAMEIX = {}
for c in ISO:
    for k in ('name', 'official_name', 'common_name'):
        if k in c:
            NAMEIX[norm(c[k])] = c['alpha_3']
FIX = {  # названия из таблицы GEM, которых нет в ISO дословно
    'bolivia': 'BOL', 'bosniaandherzegovina': 'BIH', 'capeverde': 'CPV', 'caboverde': 'CPV', 'congo': 'COG',
    'democraticrepublicofthecongo': 'COD', 'congodemrep': 'COD', 'cotedivoire': 'CIV', 'czechia': 'CZE',
    'iranislamicrepublicof': 'IRN', 'iran': 'IRN', 'laopeoplesdemocraticrepublic': 'LAO', 'laopdr': 'LAO',
    'republicofkorea': 'KOR', 'korearep': 'KOR', 'republicofmoldova': 'MDA', 'moldova': 'MDA', 'russianfederation': 'RUS',
    'syrianarabrepublic': 'SYR', 'unitedrepublicoftanzania': 'TZA', 'tanzania': 'TZA', 'turkiye': 'TUR',
    'unitedkingdomofgreatbritainandnorthernireland': 'GBR', 'unitedkingdom': 'GBR', 'unitedstatesofamerica': 'USA',
    'venezuela': 'VEN', 'venezuelabolivarianrepublicof': 'VEN', 'vietnam': 'VNM', 'saudi': 'SAU', 'saudiarabia': 'SAU',
    'stateofpalestine': 'PSE', 'eswatini': 'SWZ', 'northmacedonia': 'MKD', 'micronesiafedstates': 'FSM',
    'micronesia': 'FSM', 'gambia': 'GMB', 'bahamas': 'BHS', 'kyrgyzstan': 'KGZ', 'slovakia': 'SVK', 'egypt': 'EGY',
    'yemen': 'YEM', 'hongkongchina': 'HKG', 'chinahongkongsar': 'HKG', 'macaochina': 'MAC', 'chinamacaosar': 'MAC',
    'curacao': 'CUW', 'kosovo': 'XKX', 'stkittsandnevis': 'KNA', 'saintkittsandnevis': 'KNA', 'stlucia': 'LCA',
    'saintlucia': 'LCA', 'stvincentandthegrenadines': 'VCT', 'saintvincentandthegrenadines': 'VCT',
    'dempeoplesrepofkorea': 'PRK', 'democraticpeoplesrepublicofkorea': 'PRK', 'timorleste': 'TLS', 'brunei': 'BRN',
    'bruneidarussalam': 'BRN', 'netherlands': 'NLD', 'netherlandskingdomofthe': 'NLD', 'taiwan': 'TWN', 'reunion': 'REU',
}
REG = {'Asia', 'Africa', 'Europe', 'Americas', 'Oceania'}
row = re.compile(r'^(\S.*?)\s{2,}(Asia|Africa|Europe|Americas|Oceania)\s+([\d,.]+|N/A\*?)\s+([\d,.]+|N/A\*?)\s+([\d,.]+|N/A\*?)(.*)$')
GEM, unmatched = {}, []
lines = open(gemtxt, encoding='utf-8').read().split('\n')
start = next(i for i, l in enumerate(lines) if 'Table A2.4' in l)
pending = None
for l in lines[start:]:
    if l.startswith('Table A2.5'):
        break
    m = row.match(l)
    if m:
        name, reg, gen, kg, doc, rest = m.groups()
        yn = re.findall(r'\b(Yes|No)\b', rest)
        pending = [name.strip(), reg, gen, kg, doc, yn]
        GEM[len(GEM)] = pending
    elif pending and re.match(r'^[A-Z][a-z]', l) and not re.search(r'\s{2,}\S', l.strip()) and len(l.strip()) < 30:
        pending[0] += ' ' + l.strip()  # перенос названия на вторую строку
    elif pending and len(pending[5]) < 4:
        pending[5] += re.findall(r'\b(Yes|No)\b', l[140:] if len(l) > 140 else '')


def f(s):
    return None if s.startswith('N/A') else float(s.replace(',', '.'))


# название в таблице перенесено на 2–3 строки: первая строка + регион
PREFIX = {('bosniaand', 'Europe'): 'BIH', ('chinahong', 'Asia'): 'HKG', ('czech', 'Europe'): 'CZE',
          ('democraticrepublicof', 'Africa'): 'COD', ('micronesiastatesof', 'Oceania'): 'FSM',
          ('republicof', 'Asia'): 'KOR', ('republicof', 'Europe'): 'MDA', ('russian', 'Europe'): 'RUS',
          ('saintkitts', 'Americas'): 'KNA', ('saintvincentand', 'Americas'): 'VCT', ('saotome', 'Africa'): 'STP',
          ('swaziland', 'Africa'): 'SWZ', ('theformer', 'Europe'): 'MKD', ('turkey', 'Asia'): 'TUR',
          ('turkey', 'Europe'): 'TUR', ('turkme', 'Asia'): 'TKM', ('unitedarab', 'Asia'): 'ARE',
          ('unitedireland', 'Europe'): 'GBR', ('united', 'Europe'): 'GBR', ('united', 'Africa'): 'TZA',
          ('united', 'Americas'): 'USA'}
gem = {}
for name, reg, gen, kg, doc, yn in GEM.values():
    nn = norm(name)
    code = NAMEIX.get(nn) or FIX.get(nn) or PREFIX.get((nn, reg))
    if not code and nn.startswith('chinamacao'):
        code = 'MAC'
    if not code and nn.startswith('zimbabwe'):
        code = 'ZWE'
    if not code:
        unmatched.append(name)
        continue
    g, d = f(gen.replace(',', '')) if gen[0].isdigit() else None, f(doc)
    gem[code] = {'reg': reg, 'ew': f(kg), 'coll': round(d / g * 100, 2) if (g and d is not None) else None,
                 'law': (yn[0] == 'Yes') if yn else None, 'ewt': g, 'ewd': d}

# страны без строки в таблице GEM (регион по схеме ООН)
EXTRA_REG = {'AND': 'Europe', 'LIE': 'Europe', 'CUB': 'Americas', 'GRL': 'Americas', 'PRK': 'Asia', 'PSE': 'Asia',
             'COK': 'Oceania', 'NIU': 'Oceania', 'NCL': 'Oceania'}

# структура электричества по источникам (Ember): уголь, газ, нефть, атом, ГЭС, солнце, ветер, биоэнергия, прочие ВИЭ
MIX = {}
if elec:
    cols = ['Coal', 'Gas', 'Oil', 'Nuclear', 'Hydropower', 'Solar', 'Wind', 'Bioenergy', 'Other renewables']
    rows = {}
    for r in csv.DictReader(open(elec, encoding='utf-8')):
        c = r['Code'] if r['Code'] in ('OWID_WRL', 'OWID_EU27') or len(r['Code']) == 3 else None
        if not c or any(r[k] == '' for k in cols):
            continue
        y = int(r['Year'])
        if y >= 2022 and (c not in rows or y > rows[c][1]):
            rows[c] = ([round(float(r[k]), 1) for k in cols], y)
    MIX = rows

# ── сборка ──
res = {}
for code in sorted(set(A3) | {'XKX', 'OWID_EU27'}):
    d = {}
    if at(terr, code, 2025) is not None:
        d['terr'] = round(at(terr, code, 2025), 2)
    if at(terr, code, 2024) is not None:
        d['terr24'] = round(at(terr, code, 2024), 2)
    if at(cons, code, 2024) is not None:
        d['cons'] = round(at(cons, code, 2024), 2)
    if at(cum, code, 2025) is not None:
        d['cum'] = round(at(cum, code, 2025) / 1e9, 2)  # млрд т
        d['cumsh'] = round(at(cum, code, 2025) / WCUM * 100, 3)
    for k, s in (('lowc', lowc), ('coal', coal)):
        v, y = latest(s, code, 2022)
        if v is not None:
            d[k] = round(v, 1)
            if y != 2025:
                d[k + '_y'] = y
    v, y = latest(acc, code, 2022)
    if v is not None:
        d['acc'] = round(v, 1)
        if y != 2024:
            d['acc_y'] = y
    f0, f1 = at(forest, code, 2000), at(forest, code, 2025)
    if f0 and f1 is not None and f0 > 0:
        d['for'] = round((f1 - f0) / f0 * 100, 1)
        d['forha'] = round(f1 / 1e6, 3)  # млн га
    fs = [at(forest, code, y) for y in (2000, 2010, 2015, 2020, 2025)]
    if all(v is not None for v in fs) and fs[0] > 0:
        d['fs'] = [round(v / 1e6, 3) for v in fs]  # млн га
    if code in MIX:
        d['mix'], y = MIX[code]
        if y != 2025:
            d['mix_y'] = y
    if code in gem:
        d.update({k: v for k, v in gem[code].items() if v is not None})
    if code in EXTRA_REG and d:
        d['reg'] = EXTRA_REG[code]
    if code == 'OWID_EU27':  # Евросоюз целиком; электроотходы — по Европе (в GEM нет строки ЕС)
        code = 'EU'
        d.update({'reg': 'Europe', 'ew': 17.6, 'coll': 42.8, 'law': True})
        d.pop('ewt', None)
    if d:
        res[code] = d
res['_meta'] = {
    'terr': 'GCB 2026, т CO2 на человека, 2025', 'terr24': 'то же, 2024', 'cons': 'GCB 2026, след потребления, 2024',
    'cum': 'GCB 2026, накопленные выбросы 1750–2025, млрд т', 'cumsh': 'доля мира, %',
    'lowc': 'Ember 2026, % чистого электричества, 2025 (иначе lowc_y)', 'coal': 'Ember 2026, % угля, 2025 (иначе coal_y)',
    'acc': 'Всемирный банк, % населения с электричеством, 2024', 'for': 'ФАО, изменение площади лесов 2000→2025, %',
    'forha': 'ФАО, лес 2025, млн га', 'ew': 'GEM 2024, кг на человека, 2022', 'coll': 'GEM 2024, % собрано официально',
    'law': 'GEM 2024: есть закон об электроотходах', 'reg': 'регион по GEM 2024 (схема ООН)',
    'world': {'terr': round(at(terr, 'OWID_WRL', 2025), 2), 'cum': round(WCUM / 1e9, 1),
              'coal': round(latest(coal, 'OWID_WRL', 2022)[0], 1), 'lowc': round(latest(lowc, 'OWID_WRL', 2022)[0], 1),
              'acc': round(latest(acc, 'OWID_WRL', 2022)[0], 1),
              'for': round((at(forest, 'OWID_WRL', 2025) - at(forest, 'OWID_WRL', 2000)) / at(forest, 'OWID_WRL', 2000) * 100, 1),
              'mix': MIX.get('OWID_WRL', (None,))[0], 'ewt': 62000, 'ewd': 13800},
}
json.dump(res, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)
print('стран:', len(res) - 1, '| GEM строк:', len(GEM), 'сопоставлено:', len(gem), '| не сопоставлено:', unmatched)
print('мир:', res['_meta']['world'])
