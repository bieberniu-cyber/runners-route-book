#!/usr/bin/env python3
"""assemble_huamu_ring.py — 花木水环（用户改线终版）：世纪公园外圈
北·锦绣路(经2号门) + 东·连接段 + 南·张家浜(实测) + 西·芳甸路，闭环 ~5.5km"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
roads = json.load(open(os.path.join(ROOT, 'data/raw/huamu_roads.json'), encoding='utf-8'))['elements']
seg = json.load(open(os.path.join(ROOT, 'data/processed/segments.json'), encoding='utf-8'))['segments']

def hav(a, b, c, d):
    R = 6371000; r = math.pi/180
    x = math.sin((c-a)*r/2)**2 + math.cos(a*r)*math.cos(c*r)*math.sin((d-b)*r/2)**2
    return 2*R*math.atan2(math.sqrt(x), math.sqrt(1-x))

def poly_len(p):
    return sum(hav(p[i][0], p[i][1], p[i+1][0], p[i+1][1]) for i in range(len(p)-1))

def by_name(n, pool):
    return [[(p['lat'], p['lon']) for p in w['geometry']] for w in pool if w.get('tags', {}).get('name') == n]

def merge_all(polys):
    pts = [p for poly in polys for p in poly]
    out = [pts[0]]
    for p in pts[1:]:
        if hav(out[-1][0], out[-1][1], p[0], p[1]) > 5: out.append(p)
    return out

def orient(p, near):
    return p if hav(p[0][0], p[0][1], near[0], near[1]) <= hav(p[-1][0], p[-1][1], near[0], near[1]) else p[::-1]

def connect(p1, p2, tag=''):
    gap = hav(p1[-1][0], p1[-1][1], p2[0][0], p2[0][1])
    out = list(p1)
    if gap > 5:
        n = max(2, int(gap / 50))
        for k in range(1, n):
            out.append((p1[-1][0] + (p2[0][0]-p1[-1][0])*k/n, p1[-1][1] + (p2[0][1]-p1[-1][1])*k/n))
        out.append(p2[0])
        print('  [连接段 %.0fm] %s' % (gap, tag))
    out.extend(p2[1:])
    return out

# ── 北·锦绣路（公园北侧） ────────────────────────────────
jinxiu = merge_all(by_name('锦绣路', roads))
jinxiu = [p for p in jinxiu if 31.2185 <= p[0] <= 31.226 and 121.540 <= p[1] <= 121.560]
jinxiu.sort(key=lambda p: p[1])
# ── 南·张家浜（水环实测段，取公园南侧 31.210~31.217） ────
zjb_pts = []
for s in seg:
    if s['attributes'].get('waterway') == '张家浜':
        for c in s['geometry']['coordinates']:
            if 31.208 <= c[1] <= 31.218 and 121.540 <= c[0] <= 121.572:
                zjb_pts.append((c[1], c[0]))   # GeoJSON [lon,lat] → (lat,lon)
zjb_pts.sort(key=lambda p: p[1])
def dedup(p):
    out = [p[0]]
    for q in p[1:]:
        if hav(out[-1][0], out[-1][1], q[0], q[1]) > 5: out.append(q)
    return out
jinxiu, zjb = dedup(jinxiu), dedup(zjb_pts)
print('北·锦绣路 %5.2fkm (%.4f,%.4f)→(%.4f,%.4f)' % (poly_len(jinxiu)/1000, jinxiu[0][0], jinxiu[0][1], jinxiu[-1][0], jinxiu[-1][1]))
print('南·张家浜 %5.2fkm (%.4f,%.4f)→(%.4f,%.4f)  [实测 verified]' % (poly_len(zjb)/1000, zjb[0][0], zjb[0][1], zjb[-1][0], zjb[-1][1]))

# ── 西·芳甸路（公园西侧） ────────────────────────────────
fangdian = merge_all(by_name('芳甸路', roads))
fangdian = [p for p in fangdian if 31.211 <= p[0] <= 31.222 and 121.553 <= p[1] <= 121.560]
fangdian = dedup(fangdian)
print('西·芳甸路 %5.2fkm (%.4f,%.4f)→(%.4f,%.4f)' % (poly_len(fangdian)/1000, fangdian[0][0], fangdian[0][1], fangdian[-1][0], fangdian[-1][1]))

# ── 拼环：锦绣路(西→东) → 连接 → 张家浜(东→西) → 连接 → 芳甸路(南→北) → 闭合 ──
ring = jinxiu
ring = connect(ring, orient(zjb, ring[-1]), '锦绣路东端→张家浜东')
ring = connect(ring, orient(fangdian, ring[-1]), '张家浜西→芳甸路南')
ring = connect(ring, [ring[0]], '芳甸路北→锦绣路西')
total = poly_len(ring) / 1000
print('\n花木水环（世纪公园外圈）周长: %.2f km | %d 点' % (total, len(ring)))

out = [ring[0]]
for p in ring[1:]:
    if hav(out[-1][0], out[-1][1], p[0], p[1]) > 8: out.append(p)

gpx = ['<?xml version="1.0" encoding="UTF-8"?>', '<gpx version="1.1" creator="paozhelushu-authoring">',
       '<trk><name>huamu_ring_design</name><trkseg>']
for p in out:
    gpx.append('<trkpt lat="%.7f" lon="%.7f"/>' % (p[0], p[1]))
gpx += ['</trkseg></trk></gpx>']
os.makedirs(os.path.join(ROOT, 'data/raw/pudong_rings'), exist_ok=True)
open(os.path.join(ROOT, 'data/raw/huamu_ring_design.gpx'), 'w', encoding='utf-8').write('\n'.join(gpx))
json.dump({'track': out, 'km': total}, open(os.path.join(ROOT, 'data/raw/pudong_rings/huamu_ring_track.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print('→ data/raw/huamu_ring_design.gpx（%d 点）' % len(out))
