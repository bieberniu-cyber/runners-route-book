#!/usr/bin/env python3
"""expo_gap1.py — 精细拓扑：小黄浦华夏西路三岔口 → 三林塘港北口 连续河链"""
import json
import math
import os
import collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def pt(p):
    return (p["lat"], p["lon"]) if isinstance(p, dict) else (p[0], p[1])


def hav(a, b):
    R = 6371000.0
    la1, lo1, la2, lo2 = map(math.radians, [a[0], a[1], b[0], b[1]])
    h = (math.sin((la2 - la1) / 2) ** 2
         + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2)
    return 2 * R * math.asin(math.sqrt(h))


ways = {}
for rel in ["data/raw/sanlin_ways.json", "data/raw/qiantan_ways.json"]:
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p):
        continue
    d = json.load(open(p, encoding="utf-8"))
    for e in d.get("elements", []):
        g = [pt(x) for x in e.get("geometry", [])]
        if len(g) >= 2 and e["id"] not in ways:
            ways[e["id"]] = {"name": e.get("tags", {}).get("name") or "",
                             "g": g, "len": sum(hav(g[i], g[i + 1]) for i in range(len(g) - 1))}

TOL = 90
ids = list(ways.keys())
adj = {}
for i, w1 in enumerate(ids):
    for w2 in ids[i + 1:]:
        found = False
        for p1 in ways[w1]["g"]:
            for p2 in ways[w2]["g"]:
                if abs(p1[0] - p2[0]) > 0.002 or abs(p1[1] - p2[1]) > 0.002:
                    continue
                if hav(p1, p2) < TOL:
                    adj.setdefault(w1, set()).add(w2)
                    adj.setdefault(w2, set()).add(w1)
                    found = True
                    break
            if found:
                break

A = (31.1655, 121.5503)   # 小黄浦华夏西路三岔口
B = (31.1611, 121.5293)   # 三林塘港北口


def chain(a, b):
    start = [w for w in ways if any(hav(a, q) < 300 for q in ways[w]["g"])]
    results = []
    for sw in start:
        parent = {sw: None}
        q = collections.deque([sw])
        while q:
            x = q.popleft()
            if any(hav(b, p) < 300 for p in ways[x]["g"]):
                path = []
                cur = x
                while cur is not None:
                    path.append(cur)
                    cur = parent[cur]
                path.reverse()
                results.append((sum(ways[w]["len"] for w in path), path))
                break
            for y in adj.get(x, ()):
                if y not in parent:
                    parent[y] = x
                    q.append(y)
    results.sort()
    return results, start


res, start = chain(A, B)
print("起点 way:", [f"w{w}({ways[w]['name'] or '无名'} {ways[w]['len']/1000:.2f}km)" for w in start])
if res:
    tot, path = res[0]
    print(f"★ 最短链 {len(path)} ways {tot/1000:.2f}km:")
    for w in path:
        v = ways[w]
        print(f"  w{w} {v['name'] or '(无名)':8s} {v['len']/1000:5.2f}km "
              f"({v['g'][0][0]:.4f},{v['g'][0][1]:.4f})->({v['g'][-1][0]:.4f},{v['g'][-1][1]:.4f})")
else:
    print("✗ 无连续链")

# 三岔口附近 300m 的 way 与三林塘港北口附近 300m 的 way 分别列出
print("\n三岔口 300m 内 way:")
for w in start:
    v = ways[w]
    print(f"  w{w} {v['name'] or '(无名)':8s} {v['len']/1000:5.2f}km")
print("三林塘港北口 300m 内 way:")
for w in ways:
    if any(hav(B, q) < 300 for q in ways[w]["g"]):
        v = ways[w]
        print(f"  w{w} {v['name'] or '(无名)':8s} {v['len']/1000:5.2f}km "
              f"({v['g'][0][0]:.4f},{v['g'][0][1]:.4f})->({v['g'][-1][0]:.4f},{v['g'][-1][1]:.4f})")
