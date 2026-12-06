#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""列出多个 OSM json 中的 cycleway，输出端点与长度，辅助慢行道连通分析"""
import json, math, sys

def pt(p):
    return (p['lat'], p['lon']) if isinstance(p, dict) else (p[0], p[1])

def hav(a, b):
    R = 6371000.0
    la1, lo1, la2, lo2 = map(math.radians, [a[0], a[1], b[0], b[1]])
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))

for path in sys.argv[1:]:
    d = json.load(open(path, encoding='utf-8'))
    print(f"### {path}")
    for e in d.get('elements', []):
        t = e.get('tags', {})
        if t.get('highway') != 'cycleway':
            continue
        g = [pt(p) for p in e.get('geometry', [])]
        if len(g) < 2:
            continue
        L = sum(hav(g[i], g[i + 1]) for i in range(len(g) - 1)) / 1000
        print(f"cw w{e['id']} {L:5.2f}km n={len(g):3d} ({g[0][0]:.4f},{g[0][1]:.4f})->({g[-1][0]:.4f},{g[-1][1]:.4f})")
