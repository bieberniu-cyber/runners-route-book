#!/usr/bin/env python3
"""fetch_rings_osm.py — 抓取浦东五环水系河道几何 + 主干道路（分块+重试）"""
import json, urllib.request, urllib.parse, os, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RIVERS = ['张家浜','洋泾港','三八河','川杨河','白莲泾','大寨河','北界河','人民江','三林塘港','小黄浦','花木沟','横沔港','吕家浜','申江港','沈家港','中环运河','马家浜']
BB = (31.10, 121.42, 31.27, 121.60)
EPS = ['https://overpass-api.de/api/interpreter',
       'https://overpass.kumi.systems/api/interpreter',
       'https://overpass.private.coffee/api/interpreter']

def ov(query, tries=3):
    for t in range(tries):
        ep = EPS[t % len(EPS)]
        try:
            req = urllib.request.Request(ep, data=urllib.parse.urlencode({'data': query}).encode(),
                headers={'User-Agent': 'runner-book/1.0'})
            return json.loads(urllib.request.urlopen(req, timeout=150).read())
        except Exception as e:
            print('  重试%d %s -> %s' % (t+1, ep.split('/')[2], e))
            time.sleep(5 * (t + 1))
    return None

def q_rivers(names):
    seg = ''.join('way["waterway"~"^%s$"]["name"="%s"];' % (k, n) for n in names for k in ('river', 'canal', 'riverbank', 'stream'))
    return '[out:json][timeout:90];(' + seg + ');out geom;'

merged = []
groups = [RIVERS[i:i+6] for i in range(0, len(RIVERS), 6)]
for g in groups:
    print('查询河道组:', '/'.join(g))
    d = ov(q_rivers(g))
    if d is None: print('  !! 该组失败'); continue
    got = [w for w in d.get('elements', []) if w.get('type') == 'way' and w.get('geometry')]
    print('  →', len(got), 'way')
    merged.extend(got)

Q_ROADS = '[out:json][timeout:120];(way["highway"~"^(primary|secondary|tertiary)$"]["name"](%f,%f,%f,%f););out geom;' % BB
print('查询主干道路...')
d = ov(Q_ROADS, tries=4)
roads = [w for w in (d or {}).get('elements', []) if w.get('type') == 'way' and w.get('geometry')]
print('  →', len(roads), 'way')
merged.extend(roads)

out = os.path.join(ROOT, 'data/raw/pudong_rings_osm.json')
json.dump({'elements': merged}, open(out, 'w', encoding='utf-8'))
from collections import Counter
c = Counter()
for w in merged:
    t = w.get('tags', {})
    if t.get('waterway'): c['水系:' + t.get('name', '?')] += 1
    else: c['道路'] += 1
for k, v in sorted(c.items()): print('%4d  %s' % (v, k))
print('→', os.path.relpath(out, ROOT), '| 合计:', len(merged))
