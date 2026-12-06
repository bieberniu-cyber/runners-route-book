#!/usr/bin/env python3
"""zj_topology.py — 张江水环拓扑分析：锁定官方 6-7 河的 OSM 身份与环结构"""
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


d = json.load(open(os.path.join(ROOT, "data/raw/zhangjiang_ways.json"), encoding="utf-8"))
ways = {}
for e in d.get("elements", []):
    g = [pt(p) for p in e.get("geometry", [])]
    if len(g) >= 2:
        ways[e["id"]] = {"name": e.get("tags", {}).get("name") or "",
                         "g": g, "len": sum(hav(g[i], g[i + 1]) for i in range(len(g) - 1))}

# 关键地标位置
print("=== 关键地标 ===")
cy = ways.get(869135480)  # 川杨河
if cy:
    pts = [p for p in cy["g"] if 121.58 < p[1] < 121.66]
    print(f"川杨河（张江段 lon121.58-66）: n={len(pts)} lat {min(p[0] for p in pts):.4f}-{max(p[0] for p in pts):.4f}")
    # 川杨河与罗山路/横沔港交点
    for nm, target in [("罗山路(估 lon121.60)", (None, 121.60)), ("横沔港北端", (31.1933, 121.6255))]:
        if target[0] is None:
            best = min(pts, key=lambda p: abs(p[1] - target[1]))
        else:
            best = min(pts, key=lambda p: hav(p, target))
        print(f"  {nm} 近川杨河点: ({best[0]:.4f},{best[1]:.4f})")

# 一期 bbox 内水道（川杨河以南、横沔港以西、罗山路以东、华夏中路以北）
# 川杨河 lat≈31.205-31.21(张江中区)；华夏中路 lat≈31.19
BB = (31.188, 31.213, 121.590, 121.645)
print(f"\n=== 一期候选 bbox {BB} 内水道 ===")
inbb = []
for wid, v in ways.items():
    g = v["g"]
    la = [p[0] for p in g]; lo = [p[1] for p in g]
    if max(la) < BB[0] or min(la) > BB[1] or max(lo) < BB[2] or min(lo) > BB[3]:
        continue
    inbb.append((wid, v))
inbb.sort(key=lambda x: -x[1]["len"])
for wid, v in inbb[:25]:
    g = v["g"]
    print(f"w{wid} {v['name'] or '(无名)':8s} {v['len']/1000:5.2f}km "
          f"({g[0][0]:.4f},{g[0][1]:.4f})->({g[-1][0]:.4f},{g[-1][1]:.4f})")

# 端点邻接（一期 bbox 内裁剪后的端点）
print("\n=== 端点邻接（40m 内相连）===")
ends = []
for wid, v in inbb:
    # 裁剪到 bbox 的点序列端点
    inside = [p for p in v["g"] if BB[0] <= p[0] <= BB[1] and BB[2] <= p[1] <= BB[3]]
    if len(inside) < 2:
        continue
    ends.append((wid, inside[0])); ends.append((wid, inside[-1]))
adj = {}
for i in range(len(ends)):
    for j in range(i + 1, len(ends)):
        if ends[i][0] == ends[j][0]:
            continue
        if hav(ends[i][1], ends[j][1]) < 40:
            adj.setdefault(ends[i][0], set()).add(ends[j][0])
            adj.setdefault(ends[j][0], set()).add(ends[i][0])
info = {wid: v for wid, v in inbb}
# 找从横沔港出发的链
seen = set()
stack = [154649570]
while stack:
    x = stack.pop()
    if x in seen:
        continue
    seen.add(x)
    stack.extend(adj.get(x, set()) - seen)
print(f"横沔港连通分量: {len(seen)} 条 way")
tot = sum(info[w]["len"] for w in seen if w in info)
print(f"  分量总长 {tot/1000:.2f}km")
for w in sorted(seen):
    v = info.get(w)
    if v:
        print(f"    w{w} {v['name'] or '(无名)':8s} {v['len']/1000:5.2f}km")
