#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""世博片区水网拓扑分析：BFS 连通分量 + 官方 6 河 OSM 身份推断"""
import json, math
from collections import deque

d = json.load(open('data/raw/expo_ways.json', encoding='utf-8'))
els = [e for e in d.get('elements', []) if e.get('tags', {}).get('waterway')]
cw = [e for e in d.get('elements', []) if e.get('tags', {}).get('highway') == 'cycleway']

def pt(p):
    return (p['lat'], p['lon']) if isinstance(p, dict) else (p[0], p[1])

def hav(a, b):
    R = 6371000.0
    la1, lo1, la2, lo2 = map(math.radians, [a[0], a[1], b[0], b[1]])
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))

info = {}
for e in els:
    g = [pt(p) for p in e.get('geometry', [])]
    if len(g) < 2:
        continue
    info[e['id']] = {
        'name': e['tags'].get('name') or '',
        'g': g,
        'len': sum(hav(g[i], g[i + 1]) for i in range(len(g) - 1)),
        'kind': 'river',
    }
for e in cw:
    g = [pt(p) for p in e.get('geometry', [])]
    if len(g) < 2:
        continue
    info['cw%d' % e['id']] = {
        'name': '(慢行道)',
        'g': g,
        'len': sum(hav(g[i], g[i + 1]) for i in range(len(g) - 1)),
        'kind': 'cycleway',
    }

ends = []
for wid, v in info.items():
    ends.append((wid, v['g'][0]))
    ends.append((wid, v['g'][-1]))
adj = {wid: set() for wid in info}
for i in range(len(ends)):
    for j in range(i + 1, len(ends)):
        if ends[i][0] == ends[j][0]:
            continue
        if hav(ends[i][1], ends[j][1]) < 100:
            adj[ends[i][0]].add(ends[j][0])
            adj[ends[j][0]].add(ends[i][0])

def bfs(seed):
    seen = set()
    q = deque([seed])
    while q:
        x = q.popleft()
        if x in seen:
            continue
        seen.add(x)
        q.extend(adj.get(x, ()) - seen)
    return seen

for seed, label in [(42967047, '白莲泾'), (141889594, '三林塘港东'), (42967346, '三林塘港西')]:
    comp = bfs(seed)
    tot = sum(info[w]['len'] for w in comp) / 1000
    print(f"=== {label} w{seed} 连通分量: {len(comp)} ways, {tot:.2f}km")
    for w in sorted(comp, key=lambda x: (info[x]['kind'], x)):
        v = info[w]
        print(f"  {v['kind'][:4]} w{w} {v['name'] or '(无名)':10s} {v['len']/1000:5.2f}km n={len(v['g']):3d} "
              f"({v['g'][0][0]:.4f},{v['g'][0][1]:.4f})→({v['g'][-1][0]:.4f},{v['g'][-1][1]:.4f})")
