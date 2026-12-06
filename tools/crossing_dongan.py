#!/usr/bin/env python3
"""crossing_dongan.py — 东岸绿道滨江路接入口分析
参照 data/raw/dongan_stitched.json 缝合轨迹，找命名主干道路贴近轨迹的接入口（候选节点）"""
import json, math, os, urllib.request, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pts = json.load(open(os.path.join(ROOT, 'data/raw/dongan_stitched.json'), encoding='utf-8'))
nd = json.load(open(os.path.join(ROOT, 'data/processed/dongan-greenway/nodes.json'), encoding='utf-8'))

# 累计里程
def hav(lat1, lon1, lat2, lon2):
    R = 6371000
    r = math.pi / 180
    a = math.sin((lat2-lat1)*r/2)**2 + math.cos(lat1*r)*math.cos(lat2*r)*math.sin((lon2-lon1)*r/2)**2
    return 2*R*math.atan2(math.sqrt(a), math.sqrt(1-a))
cum = [0.0]
for i in range(1, len(pts)):
    cum.append(cum[-1] + hav(pts[i-1][0], pts[i-1][1], pts[i][0], pts[i][1]))

lats = [p[0] for p in pts]; lons = [p[1] for p in pts]
BB = (min(lats)-0.004, min(lons)-0.004, max(lats)+0.004, max(lons)+0.004)

Q = '[out:json][timeout:90];(way["highway"~"^(primary|secondary|tertiary|trunk)$"]["name"](%f,%f,%f,%f););out geom;' % BB
print('Overpass 查询主干道路 bbox=', [round(x, 3) for x in BB])
data = None
for ep in ('https://overpass-api.de/api/interpreter',
           'https://overpass.kumi.systems/api/interpreter',
           'https://overpass.private.coffee/api/interpreter'):
    try:
        req = urllib.request.Request(
            ep,
            data=urllib.parse.urlencode({'data': Q}).encode('utf-8'),
            headers={'User-Agent': 'runner-book/1.0 (route authoring)'})
        data = json.loads(urllib.request.urlopen(req, timeout=120).read())
        print('成功:', ep)
        break
    except Exception as e:
        print('失败:', ep, '->', e)
if data is None:
    raise SystemExit('所有 Overpass 镜像均失败')
ways = [w for w in data.get('elements', []) if w.get('geometry')]
print('道路 way:', len(ways))

def nearest_track_km(lat, lon):
    best = (1e18, 0.0, 0.0)
    for i, p in enumerate(pts):
        d = hav(lat, lon, p[0], p[1])
        if d < best[0]: best = (d, cum[i]/1000, i)
    return best  # (distM, km, idx)

cands = []
for w in ways:
    name = w.get('tags', {}).get('name')
    if not name: continue
    g = [(p['lat'], p['lon']) for p in w['geometry']]
    # 道路上最贴近轨迹的点
    bd, bkm, blat, blon = 1e18, 0, 0, 0
    for lat, lon in g:
        d, km, _ = nearest_track_km(lat, lon)
        if d < bd: bd, bkm, blat, blon = d, km, lat, lon
    if bd < 200:
        cands.append({'road': name, 'km': round(bkm, 3), 'distM': round(bd),
                      'lat': round(blat, 6), 'lon': round(blon, 6)})

# 同名道路去重（保留距轨迹最近者），再按 km 去重 300m
cands.sort(key=lambda c: (c['road'], c['distM']))
byname = {}
for c in cands:
    if c['road'] not in byname or c['distM'] < byname[c['road']]['distM']:
        byname[c['road']] = c
uniq = sorted(byname.values(), key=lambda c: c['km'])

node_kms = [(n['snapKm'], n['name']) for n in nd['nodes']]
print('\n%-16s %7s %6s  %-s' % ('道路', 'km', '距轨迹', '现有覆盖'))
print('-' * 66)
rows = []
for c in uniq:
    cover = ''
    for nkm, nname in node_kms:
        if abs(nkm - c['km']) < 0.35:
            cover = '✓ ' + nname; break
    print('%-16s %7.2f %5dm  %s%s' % (c['road'], c['km'], c['distM'], cover, '' if cover else '  ← 缺口'))
    c['covered'] = bool(cover)
    rows.append(c)

out = os.path.join(ROOT, 'data/processed/dongan-greenway/crossings.json')
json.dump(rows, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('\n写出', os.path.relpath(out, ROOT), len(rows), '条')
