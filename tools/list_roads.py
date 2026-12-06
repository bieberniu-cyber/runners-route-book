#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""列出 nanpu_gap.json 指定 bbox 内的 highway way"""
import json, math, sys

def pt(p):
    return (p['lat'], p['lon']) if isinstance(p, dict) else (p[0], p[1])

def hav(a, b):
    R = 6371000.0
    la1, lo1, la2, lo2 = map(math.radians, [a[0], a[1], b[0], b[1]])
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))

d = json.load(open('data/raw/nanpu_gap.json', encoding='utf-8'))
la0, lo0, la1, lo1 = (float(x) for x in sys.argv[1:5])
for e in d.get('elements', []):
    t = e.get('tags', {})
    hw = t.get('highway')
    if not hw:
        continue
    g = [pt(p) for p in e.get('geometry', [])]
    if len(g) < 2:
        continue
    las = [p[0] for p in g]; los = [p[1] for p in g]
    if max(las) < la0 or min(las) > la1 or max(los) < lo0 or min(los) > lo1:
        continue
    L = sum(hav(g[i], g[i + 1]) for i in range(len(g) - 1))
    print(f"{t.get('name') or '(无名)':10s} {hw:12s} w{e['id']} {L:6.0f}m ({g[0][0]:.4f},{g[0][1]:.4f})->({g[-1][0]:.4f},{g[-1][1]:.4f})")
