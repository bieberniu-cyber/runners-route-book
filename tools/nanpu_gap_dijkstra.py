#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""在南浦/世博 road+cycleway 网络上跑 Dijkstra，验证陆上缺口可连续连通"""
import json, math, heapq

def pt(p):
    return (p['lat'], p['lon']) if isinstance(p, dict) else (p[0], p[1])

def hav(a, b):
    R = 6371000.0
    la1, lo1, la2, lo2 = map(math.radians, [a[0], a[1], b[0], b[1]])
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))

# 道路权重：步行友好度
W = {'cycleway': 1.0, 'footway': 1.0, 'pedestrian': 1.0, 'service': 1.4,
     'residential': 1.2, 'unclassified': 1.2, 'tertiary': 1.6, 'secondary': 1.8,
     'primary': 2.2, 'trunk': 3.0, 'steps': 1.5, 'secondary_link': 1.8, 'primary_link': 2.2}

paths = ['data/raw/nanpu_gap.json', 'data/raw/expo_ways.json']
edges = []  # (hw, ga, gb)
for path in paths:
    d = json.load(open(path, encoding='utf-8'))
    for e in d.get('elements', []):
        t = e.get('tags', {})
        hw = t.get('highway')
        if hw not in W:
            continue
        g = [pt(p) for p in e.get('geometry', [])]
        if len(g) < 2:
            continue
        edges.append((hw, g))

def dijkstra(src, dst, max_hops=60):
    # src/dst: (lat,lon)；吸附到最近的道路节点
    def nearest(p):
        best, bd = None, 1e9
        for i, (hw, g) in enumerate(edges):
            for q in g:
                dd = hav(p, q)
                if dd < bd:
                    bd, best = dd, (i, q)
        return best, bd
    (si, sq), sd = nearest(src)
    (di, dq), dd = nearest(dst)
    if sd > 300 or dd > 300:
        print(f"  吸附失败 src {sd:.0f}m dst {dd:.0f}m")
        return None
    dist = {(si, id(sq)): 0.0}
    prev = {}
    pq = [(0.0, si, id(sq), sq)]
    goal = (di, id(dq))
    while pq:
        du, i, nid, u = heapq.heappop(pq)
        if (i, nid) == goal:
            path = []
            cur = (i, nid)
            while cur in prev:
                pi, pnid, pnode = prev[cur]
                path.append((pi, pnode))
                cur = (pi, pnid)
            return du, list(reversed(path))
        if du > dist.get((i, nid), 1e9):
            continue
        hw, g = edges[i]
        # 相邻段（共享端点附近 20m）
        for j, (hw2, g2) in enumerate(edges):
            if j == i:
                continue
            for q in g2:
                if hav(u, q) < 20:
                    nd = du + hav(u, q) * W.get(hw2, 1.5)
                    if nd < dist.get((j, id(q)), 1e9):
                        dist[(j, id(q))] = nd
                        prev[(j, id(q))] = (i, nid, u)
                        heapq.heappush(pq, (nd, j, id(q), q))
    return None

tests = [
    ("白莲泾东北端→cycleway西南端", (31.1991, 121.5303), (31.2021, 121.5251)),
    ("cycleway东北端→咸塘浜南口", (31.2042, 121.5467), (31.1986, 121.5498)),
    ("白莲泾东北端→cycleway北网", (31.1991, 121.5303), (31.2025, 121.5238)),
    ("咸塘浜南口→cw东北端", (31.1986, 121.5498), (31.2042, 121.5467)),
]
for name, a, b in tests:
    print(f"== {name}")
    r = dijkstra(a, b)
    if r:
        d, path = r
        print(f"  可达 {d/1000:.2f}km（加权），{len(path)} 段")
    else:
        print("  不可达")
