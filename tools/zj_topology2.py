#!/usr/bin/env python3
"""zj_topology2.py — 张江一期河网大阈值拓扑：判断环闭合性与无名河身份"""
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

# 一期范围：川杨河(北 lat~31.19-31.20)以南、华夏中路(南 lat~31.173)以北、
# 罗山路(西 lon~121.57)以东、横沔港(东 lon~121.63-64)
BB = (31.170, 31.205, 121.560, 121.660)
TOL = 120  # 端点邻接阈值

# bbox 内 way（按与 bbox 的交集长度过滤）
inbb = {}
for wid, v in ways.items():
    g = v["g"]
    la = [p[0] for p in g]; lo = [p[1] for p in g]
    if max(la) < BB[0] or min(la) > BB[1] or max(lo) < BB[2] or min(lo) > BB[3]:
        continue
    # 至少 30% 在 bbox 内
    inside = [p for p in g if BB[0] <= p[0] <= BB[1] and BB[2] <= p[1] <= BB[3]]
    if len(inside) < 2:
        continue
    inbb[wid] = v

print(f"bbox 内 way: {len(inbb)}")

# 端点邻接（用全部点，不限端点，120m 内任意点相连 = 桥下/数据缝）
def near(a, b, tol):
    return hav(a, b) < tol

pts_of = {wid: v["g"] for wid, v in inbb.items()}
adj = {}
for w1 in inbb:
    for w2 in inbb:
        if w1 >= w2:
            continue
        # 粗筛：bbox 距离
        found = False
        for p1 in pts_of[w1]:
            for p2 in pts_of[w2]:
                if abs(p1[0] - p2[0]) > 0.002 or abs(p1[1] - p2[1]) > 0.002:
                    continue
                if near(p1, p2, TOL):
                    adj.setdefault(w1, set()).add(w2)
                    adj.setdefault(w2, set()).add(w1)
                    found = True
                    break
            if found:
                break

# 从横沔港北端出发 BFS
stack = [154649570]
seen = set()
while stack:
    x = stack.pop()
    if x in seen:
        continue
    seen.add(x)
    stack.extend(adj.get(x, set()) - seen)
tot = sum(inbb[w]["len"] for w in seen if w in inbb)
print(f"横沔港连通分量（TOL={TOL}m）: {len(seen)} ways, 总长 {tot/1000:.2f}km")
for w in sorted(seen, key=lambda x: -inbb[x]["len"]):
    v = inbb[w]
    g = v["g"]
    print(f"  w{w} {v['name'] or '(无名)':8s} {v['len']/1000:5.2f}km ({g[0][0]:.4f},{g[0][1]:.4f})->({g[-1][0]:.4f},{g[-1][1]:.4f})")

# 未入分量的主要 way
print("\n未入分量的较大 way:")
rest = [(inbb[w]["len"], w) for w in inbb if w not in seen]
rest.sort(reverse=True)
for L, w in rest[:12]:
    v = inbb[w]
    g = v["g"]
    print(f"  w{w} {v['name'] or '(无名)':8s} {L/1000:5.2f}km ({g[0][0]:.4f},{g[0][1]:.4f})->({g[-1][0]:.4f},{g[-1][1]:.4f})")
