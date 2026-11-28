"""Одноразово: контуры стран (world-atlas 2.0.2 / Natural Earth 110m) → SVG-карта
в проекции Equal Earth. Выбранные страны получают data-c (код) и класс группы.

Запуск: python3 -I tools/patches/make_map.py <countries-110m.json> src/parts/map-strany.svg
"""
import json
import math
import sys

src, out = sys.argv[1:3]
topo = json.load(open(src))
sc, tr = topo['transform']['scale'], topo['transform']['translate']

# декодирование дуг TopoJSON (квантованные дельты)
arcs = []
for arc in topo['arcs']:
    x = y = 0
    pts = []
    for dx, dy in arc:
        x += dx
        y += dy
        pts.append((x * sc[0] + tr[0], y * sc[1] + tr[1]))
    arcs.append(pts)

A1, A2, A3, A4 = 1.340264, -0.081106, 0.000893, 0.003796
M = math.sqrt(3) / 2


def proj(lon, lat):
    lam, phi = math.radians(lon), math.radians(lat)
    th = math.asin(M * math.sin(phi))
    t2 = th * th
    t6 = t2 ** 3
    x = lam * math.cos(th) / (M * (A1 + 3 * A2 * t2 + t6 * (7 * A3 + 9 * A4 * t2)))
    y = th * (A1 + A2 * t2 + t6 * (A3 + A4 * t2))
    return x, y


W = 1000.0
XMAX = proj(180, 0)[0]
K = W / (2 * XMAX)
YTOP = proj(0, 84)[1]
YBOT = proj(0, -57)[1]


def xy(lon, lat):
    x, y = proj(lon, lat)
    return (x + XMAX) * K, (YTOP - y) * K


H = (YTOP - YBOT) * K


def ring(idx):
    pts = []
    for i in idx:
        a = arcs[i] if i >= 0 else arcs[~i][::-1]
        pts.extend(a if not pts else a[1:])
    return pts


def path(rings):
    d = []
    for r in rings:
        un, prev = [], None  # развёртка долгот: контур через 180° не тянется через всю карту
        for lo, la in r:
            if prev is not None:
                while lo - prev > 180:
                    lo -= 360
                while lo - prev < -180:
                    lo += 360
            un.append((lo, la))
            prev = lo
        pr = [xy(lo, la) for lo, la in un]
        simp = [pr[0]]
        for p in pr[1:]:
            if abs(p[0] - simp[-1][0]) + abs(p[1] - simp[-1][1]) >= 1.6:  # прореживание
                simp.append(p)
        if len(simp) < 3:
            continue
        s = 'M%.1f %.1f' % simp[0] + ''.join('l%.1f %.1f' % (b[0] - a[0], b[1] - a[1]) for a, b in zip(simp, simp[1:])) + 'z'
        d.append(s)
    return ''.join(d).replace('.0 ', ' ').replace('.0l', 'l').replace('.0z', 'z')


EU = {'040', '056', '100', '191', '196', '203', '208', '233', '246', '250', '276', '300', '348', '372', '380', '428',
      '440', '442', '470', '528', '616', '620', '642', '703', '705', '724', '752'}
SEL = {  # код ISO numeric → (код карточки, группа)
    '578': ('nor', 'g1'), '752': ('swe', 'g1'), '188': ('cri', 'g1'), '208': ('dnk', 'g1'),
    '156': ('chn', 'g2'), '840': ('usa', 'g2'), '356': ('ind', 'g2'),
    '180': ('cod', 'g3'), '152': ('chl', 'g3'), '360': ('idn', 'g3'), '288': ('gha', 'g3'),
    '268': ('geo', 'g4'), '051': ('arm', 'g4'), '031': ('aze', 'g4'), '792': ('tur', 'g4'), '643': ('rus', 'g4'),
}
NAMES = {'nor': 'Норвегия', 'swe': 'Швеция', 'cri': 'Коста-Рика', 'dnk': 'Дания', 'chn': 'Китай', 'usa': 'США',
         'ind': 'Индия', 'cod': 'ДР Конго', 'chl': 'Чили', 'idn': 'Индонезия', 'gha': 'Гана', 'geo': 'Грузия',
         'arm': 'Армения', 'aze': 'Азербайджан', 'tur': 'Турция', 'rus': 'Россия', 'eu': 'Евросоюз'}

base, eu, sel = [], [], []
for g in topo['objects']['countries']['geometries']:
    gid = g.get('id')
    if gid == '010' or g['type'] not in ('Polygon', 'MultiPolygon'):
        continue  # без Антарктиды
    polys = [g['arcs']] if g['type'] == 'Polygon' else g['arcs']
    d = path([ring(r) for p in polys for r in p])
    if not d:
        continue
    if gid in SEL:
        code, grp = SEL[gid]
        sel.append((code, grp, d))
    elif gid in EU:
        eu.append(d)
    else:
        base.append(d)

parts = ['<svg class="wmap" viewBox="0 0 %d %d" role="group" aria-label="Карта: 17 стран раздела">' % (W, math.ceil(H))]
parts.append('<path class="land" d="%s"></path>' % ''.join(base))
parts.append('<a href="#c-eu" class="mc g2" data-c="eu"><title>Евросоюз</title><path d="%s"></path></a>' % ''.join(eu))
for code, grp, d in sorted(sel, key=lambda s: s[0]):
    parts.append('<a href="#c-%s" class="mc %s" data-c="%s"><title>%s</title><path d="%s"></path></a>' % (code, grp, code, NAMES[code], d))
parts.append('</svg>')
svg = '\n'.join(parts) + '\n'
open(out, 'w', encoding='utf-8').write(svg)
print('стран выделено:', len(sel), '+ ЕС из', len(eu), '| размер:', len(svg) // 1024, 'КБ | высота', round(H))
