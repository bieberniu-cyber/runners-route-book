#!/usr/bin/env python3
"""expo_chain.py — 世博 O 字环连接链分析（官方一期分段驱动）"""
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
print(f"way 库: {len(ways)}")

TOL = 130
# 邻接
ids = list(ways.keys())
adj = {}
for i, w1 in enumerate(ids):
    for w2 in ids[i + 1:]:
        found = False
        for p1 in ways[w1]["g"]:
            for p2 in ways[w2]["g"]:
                if abs(p1[0] - p2[0]) > 0.0025 or abs(p1[1] - p2[1]) > 0.0025:
                    continue
                if hav(p1, p2) < TOL:
                    adj.setdefault(w1, set()).add(w2)
                    adj.setdefault(w2, set()).add(w1)
                    found = True
                    break
            if found:
                break


def find_chain(seed_pt, target_pt, tol_seed=350):
    start = [wid for wid in ways if any(hav(seed_pt, q) < tol_seed for q in ways[wid]["g"])]
    best = None
    for sw in start:
        parent = {sw: None}
        q = collections.deque([sw])
        while q:
            x = q.popleft()
            if any(hav(target_pt, p) < 350 for p in ways[x]["g"]):
                path = []
                cur = x
                while cur is not None:
                    path.append(cur)
                    cur = parent[cur]
                path.reverse()
                tot = sum(ways[w]["len"] for w in path)
                if best is None or tot < best[0]:
                    best = (tot, path)
                break
            for y in adj.get(x, ()):
                if y not in parent:
                    parent[y] = x
                    q.append(y)
    return best, start


TASKS = [
    ("小黄浦江南段：前滩滨江→前滩大道", (31.1598, 121.4638), (31.1520, 121.5544)),
    ("小黄浦南段：华夏西路→三林塘港", (31.1655, 121.5503), (31.1611, 121.5293)),
    ("三林塘港→川杨河（北端连接）", (31.1611, 121.5293), (31.1784, 121.5470)),
]
for name, a, b in TASKS:
    best, start = find_chain(a, b)
    print(f"\n=== {name} ===")
    print("  起点 way:", [f"w{w}({ways[w]['name'] or '无名'})" for w in start])
    if best:
        tot, path = best
        print(f"  ★ 链 {len(path)} ways {tot/1000:.2f}km:")
        for w in path:
            v = ways[w]
            print(f"    w{w} {v['name'] or '(无名)':8s} {v['len']/1000:5.2f}km "
                  f"({v['g'][0][0]:.4f},{v['g'][0][1]:.4f})->({v['g'][-1][0]:.4f},{v['g'][-1][1]:.4f})")
    else:
        print("  ✗ 无连续链")
