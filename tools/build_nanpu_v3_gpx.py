#!/usr/bin/env python3
"""build_nanpu_v3_gpx.py — 南浦水环 v3 GPX 组装（官方口径完整环 · 含共用的白莲泾）

用户反馈（2026-10-16 19:13）："南浦水环还包含别的河，是跟别的水环共用的"
——官方批复（浦环〔2025〕239号）原文："南浦水环包含咸塘浜、王家浜两条河道，
北起花木路、西接白莲泾，全长约2.6千米"。"西接白莲泾"= 白莲泾（世博水环6河之一）
与南浦环共用，是南浦水环的西边界！v2 缩成两条小河是错的。

v3 = 官方口径完整闭环（约 6.3km）：
  咸塘浜·花木路口【起点】→ 咸塘浜（w11940402 反，官方 PD20919，1.89km）
  → 咸塘浜·南口 → 王家浜（w12969422 反，官方 PD20917，0.76km）
  → 王家浜·西口 → 白莲泾支河（w995446938[19:43] 全程 1.46km，官方"西接白莲泾"，
    与世博水环共用的西边界）→ 白莲泾东北端
  → 陆上北边界（锦绣路南段+锦绣路+花木路，城市道路，3 处过渡缺口标待勘校）
  → 回咸塘浜·花木路口闭环

与 v2 的差别：v2 支河只走 0.07km 就在内环高架西侧上岸绕行（视觉打结）；
v3 把共用的白莲泾支河全程走完，从白莲泾东北端沿锦绣路/花木路（连续城市道路）回起点。
"""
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


SRCS = ["data/raw/pudong_waterways_all.json",
        "data/raw/nanpu_close.json",
        "data/raw/jinxiu_ways.json",
        "data/raw/xtb_jinxiu.json"]
ways = {}
for rel in SRCS:
    d = json.load(open(os.path.join(ROOT, rel), encoding="utf-8"))
    for e in d.get("elements", []):
        if e.get("type") == "way" and e.get("geometry"):
            ways[e["id"]] = [pt(p) for p in e["geometry"]]


def sub(way_id, i0, i1, reverse=False):
    g = ways[way_id][i0:i1 + 1]
    return list(reversed(g)) if reverse else g


# ── 环段装配（顺时针，从咸塘浜·花木路口起）─────────────────────────────
parts = []

# ① 咸塘浜 w11940402 反向：(31.2140,121.5419) -> (31.1986,121.5498)
parts.append(("咸塘浜", sub(11940402, 0, 28, reverse=True)))
# ② 王家浜 w12969422 反向：(31.1986,121.5498) -> (31.1964,121.5424)
parts.append(("王家浜", sub(12969422, 0, 31, reverse=True)))
# ③ 白莲泾支河 w995446938[19:43] 全程：(31.1964,121.5424) -> 白莲泾东北端 (31.1991,121.5303)
#    官方"西接白莲泾"——与世博水环共用的西边界
parts.append(("白莲泾支河(共用)", sub(995446938, 19, 43)))
# ④ 陆上北边界：白莲泾东北端 -> [380m] -> 锦绣路南段 w160163156 反向
#    (31.2023,121.5337)->(31.2090,121.5352)
parts.append(("锦绣路·南段", sub(160163156, 0, len(ways[160163156]) - 1, reverse=True)))
# ⑤ 锦绣路 w12654288：(31.2114,121.5363) -> (31.2140,121.5373)（接缝 270m）
parts.append(("锦绣路", sub(12654288, 0, len(ways[12654288]) - 1)))
# ⑥ 花木路 w1234594819：(31.2143,121.5374) -> (31.2132,121.5415)
parts.append(("花木路", sub(1234594819, 0, len(ways[1234594819]) - 1)))
# ⑦ 闭环：花木路终点 (31.2132,121.5415) -> 轨迹首点（咸塘浜·花木路口，40m）
parts.append(("闭环", "CLOSE"))

# ── 拼接 + 去重 ─────────────────────────────────────────────────────────
ring = []
for name, g in parts:
    if g == "CLOSE":
        if ring:
            ring.append(ring[0])
        continue
    if not g:
        continue
    if ring and hav(ring[-1], g[0]) < 1.0:
        g = g[1:]
    if not g:
        continue
    ring.extend(g)


def despur(pts):
    out = list(pts)
    changed = True
    while changed and len(out) > 3:
        changed = False
        for i in range(1, len(out) - 1):
            if hav(out[i - 1], out[i + 1]) < 80.0 and \
               hav(out[i - 1], out[i]) + hav(out[i], out[i + 1]) > 150.0:
                del out[i]
                changed = True
                break
    return out


ring = despur(ring)

# ── 里程与报告 ──────────────────────────────────────────────────────────
total = sum(hav(ring[i], ring[i + 1]) for i in range(len(ring) - 1))
print(f"环点 {len(ring)}，总里程 {total/1000:.2f} km")
real = [(n, g) for n, g in parts if g != "CLOSE"]
for name, g in parts:
    if g == "CLOSE":
        print(f"  {'闭环':18s}  2 pts {hav(ring[-2], ring[-1])/1000:6.2f} km")
        continue
    L = sum(hav(g[i], g[i + 1]) for i in range(len(g) - 1))
    print(f"  {name:18s} {len(g):3d} pts {L/1000:6.2f} km")
for i in range(1, len(real)):
    a = real[i - 1][1][-1]
    b = real[i][1][0]
    d = hav(a, b)
    flag = "  <- 过渡缺口" if d > 150 else ""
    print(f"  接缝 {real[i-1][0]} -> {real[i][0]}: {d:.0f}m{flag}")
d_close = hav(real[-1][1][-1], ring[-1])
print(f"  闭环接缝 花木路 -> 首点: {d_close:.0f}m")

# ── 写 GPX ──────────────────────────────────────────────────────────────
out_path = os.path.join(ROOT, "data/raw/nanpu_ring_v3.gpx")
with open(out_path, "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
    f.write('<gpx version="1.1" creator="roadbook-nanpu-v3">\n')
    f.write("  <trk><name>南浦水环 v3（官方口径完整环 · 含共用白莲泾）</name><trkseg>\n")
    for la, lo in ring:
        f.write(f'    <trkpt lat="{la:.6f}" lon="{lo:.6f}"></trkpt>\n')
    f.write("  </trkseg></trk>\n</gpx>\n")
print(f"\n输出: {out_path}")
