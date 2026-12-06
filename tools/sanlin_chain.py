#!/usr/bin/env python3
"""zj_sanlin_chain.py — 世博环闭合分析：小黄浦南口 → 江边 连续河链"""
import json
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def pt(p):
    return (p["lat"], p["lon"]) if isinstance(p, dict) else (p[0], p[1])


def hav(a, b):
    R = 6371000.0
    la1, lo1, la2, lo2 = map(math.radians, [a[0], a[1], b[0], b[1]])
    h = (math.sin((la2 - la1) / 2) ** 2
         + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2)
    return 2 * R * math.asin(math.sqrt(h))


d = json.load(open(os.path.join(ROOT, "data/raw/sanlin_ways.json"), encoding="utf-8"))
ways = {}
for e in d.get("elements", []):
    g = [pt(p) for p in e.get("geometry", [])]
    if len(g) >= 2:
        ways[e["id"]] = {"name": e.get("tags", {}).get("name") or "",
                         "g": g, "len": sum(hav(g[i], g[i + 1]) for i in range(len(g) - 1))}

# 滨江参考线（东岸 S22 终点 (31.1554,121.4636) 到 S28 (31.1135,121.4636) 一带）
RIVER_X = 121.4660  # 江边经度参考

SEED = (31.1520, 121.5544)  # 小黄浦南口
TOL = 200  # 连接阈值（米）

# 找含 seed 附近点的 way
def way_has_near(wid, p, tol):
    return any(hav(p, q) < tol for q in ways[wid]["g"])

# BFS：从 seed 出发，找能走到江边（lon < RIVER_X + 0.002）的链
start_ways = [wid for wid in ways if way_has_near(wid, SEED, 400)]
print("小黄浦南口 400m 内的 way:", start_ways)
for wid in start_ways:
    v = ways[wid]
    print(f"  w{wid} {v['name'] or '(无名)':8s} {v['len']/1000:5.2f}km "
          f"({v['g'][0][0]:.4f},{v['g'][0][1]:.4f})->({v['g'][-1][0]:.4f},{v['g'][-1][1]:.4f})")

# 全图邻接（任意点 200m 内）
ids = list(ways.keys())
adj = {}
for i, w1 in enumerate(ids):
    for w2 in ids[i + 1:]:
        found = False
        for p1 in ways[w1]["g"]:
            for p2 in ways[w2]["g"]:
                if abs(p1[0] - p2[0]) > 0.003 or abs(p1[1] - p2[1]) > 0.003:
                    continue
                if hav(p1, p2) < TOL:
                    adj.setdefault(w1, set()).add(w2)
                    adj.setdefault(w2, set()).add(w1)
                    found = True
                    break
            if found:
                break

# 从起点 way BFS，记录能到江边的路径
import collections
for sw in start_ways:
    # BFS with parent
    parent = {sw: None}
    q = collections.deque([sw])
    reached = None
    while q:
        x = q.popleft()
        g = ways[x]["g"]
        if min(p[1] for p in g) < RIVER_X:
            reached = x
            break
        for y in adj.get(x, ()):
            if y not in parent:
                parent[y] = x
                q.append(y)
    if reached:
        path = []
        cur = reached
        while cur is not None:
            path.append(cur)
            cur = parent[cur]
        path.reverse()
        tot = sum(ways[w]["len"] for w in path)
        print(f"\n★ 从 w{sw} 到江边的链（{len(path)} ways, {tot/1000:.2f}km）:")
        for w in path:
            v = ways[w]
            print(f"  w{w} {v['name'] or '(无名)':8s} {v['len']/1000:5.2f}km "
                  f"({v['g'][0][0]:.4f},{v['g'][0][1]:.4f})->({v['g'][-1][0]:.4f},{v['g'][-1][1]:.4f})")
    else:
        print(f"\n✗ 从 w{sw} 无法走到江边（{TOL}m 阈值）")
