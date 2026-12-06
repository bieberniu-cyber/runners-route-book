#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""确认南浦 4 河的首末点、方向与中途关键点索引"""
import json, math

W = json.load(open('data/raw/pudong_waterways_all.json', encoding='utf-8'))

def pt(p):
    return (p['lat'], p['lon']) if isinstance(p, dict) else (p[0], p[1])

def hav(a, b):
    R = 6371000.0
    la1, lo1, la2, lo2 = map(math.radians, [a[0], a[1], b[0], b[1]])
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))

ways = {e['id']: [pt(p) for p in (e.get('geometry') or [])] for e in W['elements'] if e.get('type') == 'way'}
for wid in [11940402, 12969422, 995446938, 42967047]:
    g = ways[wid]
    L = sum(hav(g[i], g[i + 1]) for i in range(len(g) - 1))
    print(f"w{wid} n={len(g)} {L/1000:.2f}km  first=({g[0][0]:.4f},{g[0][1]:.4f})  last=({g[-1][0]:.4f},{g[-1][1]:.4f})")

# 关键 POI 吸附：找每条约 30m 内最近的点索引
POIS = {
    '咸塘浜·花木路口': (31.2140, 121.5419),
    '樱花路咸塘浜桥': (31.2058, 121.5485),
    '牡丹路咸塘浜桥': (31.2074, 121.5478),
    '杜鹃路咸塘浜桥': (31.2031, 121.5507),
    '咸塘浜·南口': (31.1986, 121.5498),
    '王家浜·西口': (31.1964, 121.5424),
    '白莲泾·东北端': (31.1991, 121.5303),
    '浦三路·白莲泾': (31.1949, 121.5343),
    '浪水浜口': (31.1930, 121.5300),
    '白莲泾·黄浦江口': (31.1997, 121.4953),
}
for name, p in POIS.items():
    best = []
    for wid in [11940402, 12969422, 995446938, 42967047]:
        g = ways[wid]
        for i, q in enumerate(g):
            d = hav(p, q)
            if d < 120:
                best.append((round(d), wid, i))
    best.sort()
    print(f"{name}: " + ', '.join(f"w{w}[{i}] {d}m" for d, w, i in best[:3]))
