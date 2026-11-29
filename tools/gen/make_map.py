"""Генератор: карта мира для раздела «Страны» (Natural Earth 1:50 млн, world-atlas 2.0.2).

Проекция Equal Earth — равновеликая: площади стран на карте в верном соотношении.
Каждая страна — отдельный контур с data-i (ISO alpha-3); страны с карточкой обёрнуты в ссылку #c-xxx.
Раскраску по цифрам делает app.js (данные берёт из таблицы #ctable).

Запуск: python3 -I tools/gen/make_map.py <countries-50m.json> src/parts/map-strany.svg assets/map-presets.json
"""
import json
import math
import os
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
src, out, presets_out = sys.argv[1:4]
topo = json.load(open(src))
NAMES = json.load(open(os.path.join(ROOT, 'assets', 'world-names.json'), encoding='utf-8'))
ISO = json.load(open('/usr/share/iso-codes/json/iso_3166-1.json'))['3166-1']
NUM = {c['numeric']: c['alpha_3'] for c in ISO}
CARDS = set('nor swe dnk deu fra gbr pol rus chn ind jpn kor idn vnm kaz tur geo arm aze sau are qat usa can mex cri bra chl cod gha nga zaf aus irn'.split())
EU = {'AUT', 'BEL', 'BGR', 'HRV', 'CYP', 'CZE', 'DNK', 'EST', 'FIN', 'FRA', 'DEU', 'GRC', 'HUN', 'IRL', 'ITA', 'LVA', 'LTU',
      'LUX', 'MLT', 'NLD', 'POL', 'PRT', 'ROU', 'SVK', 'SVN', 'ESP', 'SWE'}

sc, tr = topo['transform']['scale'], topo['transform']['translate']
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
    return lam * math.cos(th) / (M * (A1 + 3 * A2 * t2 + t6 * (7 * A3 + 9 * A4 * t2))), th * (A1 + A2 * t2 + t6 * (A3 + A4 * t2))


W = 1000.0
XMAX = proj(180, 0)[0]
K = W / (2 * XMAX)
LAT_TOP, LAT_BOT = 84, -57
YTOP, YBOT = proj(0, LAT_TOP)[1], proj(0, LAT_BOT)[1]
H = (YTOP - YBOT) * K


def xy(lon, lat):
    x, y = proj(lon, lat)
    return (x + XMAX) * K, (YTOP - y) * K


def unwrap(pts):
    """Развёртка долгот: линия через 180° не тянется через всю карту."""
    out, prev = [], None
    for lo, la in pts:
        if prev is not None:
            while lo - prev > 180:
                lo -= 360
            while lo - prev < -180:
                lo += 360
        out.append((lo, la))
        prev = lo
    return out


def vw_keep(pts, amin):
    """Упрощение Висвалингама — Уайатта: убирает точки, чей треугольник с соседями меньше amin.
    Концы дуги сохраняются, поэтому общая граница двух стран упрощается одинаково для обеих."""
    n = len(pts)
    if n < 3:
        return list(range(n))
    import heapq
    prv, nxt, alive = list(range(-1, n - 1)), list(range(1, n + 1)), [True] * n

    def area(i):
        a, b, c = pts[prv[i]], pts[i], pts[nxt[i]]
        return abs((b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])) / 2

    heap = [(area(i), i) for i in range(1, n - 1)]
    heapq.heapify(heap)
    cur = {i: a for a, i in heap}
    while heap:
        a, i = heapq.heappop(heap)
        if not alive[i] or cur.get(i) != a:
            continue
        if a >= amin:
            break
        alive[i] = False
        p_, n_ = prv[i], nxt[i]
        nxt[p_], prv[n_] = n_, p_
        for j in (p_, n_):
            if 0 < j < n - 1 and alive[j]:
                cur[j] = area(j)
                heapq.heappush(heap, (cur[j], j))
    keep = [i for i in range(n) if alive[i]]
    if len(keep) < 4 and n >= 4 and pts[0] == pts[-1]:
        keep = sorted({0, n // 3, 2 * n // 3, n - 1})  # маленький остров не исчезает целиком
    return keep


AMIN = float(os.environ.get('MAP_AMIN', '0.05'))  # порог площади, кв. единиц карты (1 ед. ≈ 40 км)
arcs = [[arc[i] for i in vw_keep([xy(lo, max(min(la, 89.9), -89.9)) for lo, la in unwrap(arc)], AMIN)] for arc in arcs]


def ring(idx):
    pts = []
    for i in idx:
        a = arcs[i] if i >= 0 else arcs[~i][::-1]
        pts.extend(a if not pts else a[1:])
    return pts


def fmt(v):
    """Короткая запись числа: 0.5 → .5, -0.5 → -.5, 2.0 → 2."""
    s = '%.1f' % v
    if s.endswith('.0'):
        s = s[:-2]
    if s in ('-0', ''):
        return '0'
    return s.replace('0.', '.', 1) if s.startswith(('0.', '-0.')) else s


def joinnums(nums):
    """Числа пути без лишних пробелов: перед «-» и перед «.» после дробного числа пробел не нужен."""
    out = nums[0]
    for prev, cur in zip(nums, nums[1:]):
        if not (cur.startswith('-') or (cur.startswith('.') and '.' in prev)):
            out += ' '
        out += cur
    return out


def path(rings):
    d, pts_all, best = [], [], (0, None)
    for r in rings:
        simp = [xy(lo, max(min(la, 89.9), -89.9)) for lo, la in unwrap(r)]
        if len(simp) < 4:
            continue
        xs, ys = [p[0] for p in simp], [p[1] for p in simp]
        if (max(xs) - min(xs)) < 0.35 and (max(ys) - min(ys)) < 0.35:
            continue  # остров меньше точки
        pts_all += simp
        area = (max(xs) - min(xs)) * (max(ys) - min(ys))
        if area > best[0]:
            best = (area, ((max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2))
        px, py = round(simp[0][0], 1), round(simp[0][1], 1)
        nums = []
        for x, y in simp[1:-1]:
            x, y = round(x, 1), round(y, 1)
            if x == px and y == py:
                continue  # нулевой отрезок после округления
            nums += [fmt(x - px), fmt(y - py)]
            px, py = x, y
        if len(nums) < 4:
            continue
        d.append('M' + joinnums([fmt(round(simp[0][0], 1)), fmt(round(simp[0][1], 1))]) + 'l' + joinnums(nums) + 'z')
    return ''.join(d), pts_all, best[1]


feats, CENT = [], {}
for g in topo['objects']['countries']['geometries']:
    gid = g.get('id')
    if gid == '010' or g['type'] not in ('Polygon', 'MultiPolygon'):
        continue  # без Антарктиды
    polys = [g['arcs']] if g['type'] == 'Polygon' else g['arcs']
    d, pts, ctr = path([ring(r) for p in polys for r in p])
    if not d:
        continue
    a3 = NUM.get(gid)
    if gid == '-99' or a3 is None:
        nm = (g.get('properties') or {}).get('name', '')
        a3 = {'Kosovo': 'XKX', 'N. Cyprus': None, 'Somaliland': None}.get(nm)
    cx = sum(p[0] for p in pts) / len(pts)
    feats.append((a3, d, cx))
    if a3:
        CENT[a3] = [round(ctr[0], 1), round(ctr[1], 1)]

parts = ['<svg class="wmap" viewBox="0 0 %d %d" role="group" aria-label="Карта мира: страны раздела" data-w="%d" data-h="%d">' % (W, math.ceil(H), W, math.ceil(H))]
# контур «глобуса» и сетка через 30°
edge = [xy(-180, la) for la in range(LAT_TOP, LAT_BOT - 1, -1)] + [xy(180, la) for la in range(LAT_BOT, LAT_TOP + 1)]
parts.append('<path class="wm-sea" d="M%s z"></path>' % ' L'.join('%.1f %.1f' % p for p in edge))
grat = []
for lo in range(-150, 181, 30):
    grat.append('M' + ' L'.join('%.1f %.1f' % xy(lo, la) for la in range(LAT_BOT, LAT_TOP + 1, 3)))
for la in (-30, 0, 30, 60):
    grat.append('M' + ' L'.join('%.1f %.1f' % xy(lo, la) for lo in range(-180, 181, 6)))
parts.append('<path class="wm-grat" d="%s"></path>' % ''.join(grat))
parts.append('<g class="wm-g">')
n_card = 0
for a3, d, cx in sorted(feats, key=lambda f: f[2]):
    delay = int(cx / W * 700)
    eu = ' data-eu="1"' if a3 in EU else ''
    if a3 and a3.lower() in CARDS:
        n_card += 1
        parts.append('<a href="#c-%s" class="mc" data-i="%s"%s style="--d:%d"><title>%s</title><path d="%s"></path></a>' % (a3.lower(), a3, eu, delay, NAMES[a3][0], d))
    elif a3 and a3 in NAMES:
        parts.append('<path class="mc" data-i="%s"%s style="--d:%d" d="%s"><title>%s</title></path>' % (a3, eu, delay, d, NAMES[a3][0]))
    else:
        parts.append('<path class="mc nd" style="--d:%d" d="%s"></path>' % (delay, d))
parts.append('</g>\n</svg>')
svg = '\n'.join(parts) + '\n'
open(out, 'w', encoding='utf-8').write(svg)


def box(lo0, lo1, la0, la1, pad=0.04):
    ps = [xy(lo, la) for lo in range(lo0, lo1 + 1, 2) for la in range(la0, la1 + 1, 2)]
    x0, x1 = min(p[0] for p in ps), max(p[0] for p in ps)
    y0, y1 = min(p[1] for p in ps), max(p[1] for p in ps)
    w, h = x1 - x0, y1 - y0
    return [round(x0 - w * pad, 1), round(y0 - h * pad, 1), round(w * (1 + 2 * pad), 1), round(h * (1 + 2 * pad), 1)]


presets = {
    'world': [0, 0, W, round(H, 1)],
    'europe': box(-25, 45, 34, 71), 'caucasus': box(35, 51, 37, 45, 0.08), 'asia': box(25, 150, -11, 60),
    'africa': box(-20, 55, -36, 38), 'americas': box(-170, -30, -56, 72), 'oceania': box(110, 180, -48, 0),
}
json.dump(presets, open(presets_out, 'w'), indent=1)
json.dump(CENT, open(os.path.join(ROOT, 'assets', 'map-centroids.json'), 'w'), separators=(',', ':'))
print('стран на карте:', len(feats), '| с карточкой:', n_card, '| размер:', len(svg) // 1024, 'КБ | высота', round(H))
