#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""列出 expo_ways.json 中指定区域的 waterway，辅助大寨河/北界河/人民江身份推断"""
import json, math, sys

d = json.load(open('data/raw/expo_ways.json', encoding='utf-8'))

def pt(p):
    return (p['lat'], p['lon']) if isinstance(p, dict) else (p[0], p[1])

def hav(a, b):
    R = 6371000.0
    la1, lo1, la2, lo2 = map(math.radians, [a[0], a[1], b[0], b[1]])
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))

BB = tuple(float(x) for x in sys.argv[1:5]) if len(sys.argv) >= 5 else (31.17, 121.53, 31.20, 121.56)
la0, lo0, la1, lo1 = BB
for e in d.get('elements', []):
    t = e.get('tags', {})
    if not t.get('waterway'):
        continue
    g = [pt(p) for p in e.get('geometry', [])]
    if len(g) < 2:
        continue
    las = [p[0] for p in g]; los = [p[1] for p in g]
    if max(las) < la0 or min(las) > la1 or max(los) < lo0 or min(los) > lo1:
        continue
    L = sum(hav(g[i], g[i + 1]) for i in range(len(g) - 1)) / 1000
    print(f"{t.get('name') or '(无名)':10s} {t.get('waterway',''):8s} w{e['id']} {L:5.2f}km "
          f"({g[0][0]:.4f},{g[0][1]:.4f})->({g[-1][0]:.4f},{g[-1][1]:.4f})")
