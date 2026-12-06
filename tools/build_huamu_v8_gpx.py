#!/usr/bin/env python3
"""build_huamu_v8_gpx.py — 花木水环 v8 官方口径闭环 GPX 组装

用户反馈（2026-10-16）：
  1. "花木水环还是有乱连线"——v7 西臂（w14929096 U形南汭）与张家浜 verified 段
     存在 400-570m 稀疏跳点+起点尖刺
  2. "为什么要去浦电路地铁站附近？"——v7 西南角借张家浜西段闭环到
     (31.2200,121.5241)，正踩 6 号线浦电路站旁（该站就在张家浜岸边）；
     用户口径花木水环不应走张家浜西段

v8 = 官方口径闭环（"已知花木水环约14公里"量级）：
  张家浜·三八河口【起点】→ 三八河全程（官方花木水环，北起张家浜南至川杨河 5.0km）
  → 川杨河（真河，3.0km）→ 白莲泾支河（w42967124+w995446938，官方"西接白莲泾"）
  → 王家浜（官方南浦水环 PD20917）→ 咸塘浜（官方南浦水环 PD20919）
  → 花木路既有慢行道（官方"北接花木路"边界，cycleway w12078796+w10211894）
  → 回张家浜·三八河口闭环

不再走：张家浜西段/verified 段（v7 的 20.34km 大环内容）、U形南汭西臂。
几何源：OSM pudong_waterways_all.json（河）+ huamu_connect.json（慢行道）。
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


W = json.load(open(os.path.join(ROOT, "data/raw/pudong_waterways_all.json"),
                   encoding="utf-8"))
C = json.load(open(os.path.join(ROOT, "data/raw/huamu_connect.json"),
                   encoding="utf-8"))
ways = {}
for src in (W["elements"], C.get("elements", [])):
    for e in src:
        if e.get("type") == "way" and e.get("geometry"):
            ways[e["id"]] = [pt(p) for p in e["geometry"]]


def sub(way_id, i0, i1, reverse=False):
    g = ways[way_id][i0:i1 + 1]
    return list(reversed(g)) if reverse else g


# ── 环段装配（顺时针，从张家浜·三八河口起）─────────────────────────────
parts = []

# ① 三八河·北段：张家浜 -> 王家浜口（w34748158 + w14611091 + w14611083）
s1 = sub(34748158, 0, len(ways[34748158]) - 1)     # (31.2268,121.5679)->(31.2200,121.5717)
s2 = sub(14611091, 0, len(ways[14611091]) - 1)     # (31.2184,121.5718)->(31.2131,121.5734)
s3 = sub(14611083, 0, len(ways[14611083]) - 1)     # (31.2131,121.5734)->(31.2033,121.5738)
parts.append(("三八河·北段", s1 + s2[1:] + s3[1:]))
# ② 三八河·南段：王家浜口 -> 川杨河（w422771398 + w334684158）
s4 = sub(422771398, 0, len(ways[422771398]) - 1)   # (31.2033,121.5738)->(31.1951,121.5770)
s5 = sub(334684158, 0, len(ways[334684158]) - 1)   # (31.1947,121.5755)->(31.1845,121.5791)
parts.append(("三八河·南段", s4 + s5[1:]))
# ③ 川杨河（反向子段）：(31.1845,121.5791) -> (31.1784,121.5470)
parts.append(("川杨河", sub(869135480, 12, 16, reverse=True)))
# ④ 无名河 w42967124：(31.1784,121.5470) -> (31.1887,121.5450)
parts.append(("无名河·西南", sub(42967124, 0, len(ways[42967124]) - 1)))
# ⑤ 白莲泾支河 w995446938[0:18]：(31.1887,121.5450) -> (31.1964,121.5424)
parts.append(("白莲泾支河", sub(995446938, 0, 18)))
# ⑥ 王家浜 w12969422[0:31]：(31.1964,121.5424) -> (31.1986,121.5498)
parts.append(("王家浜", sub(12969422, 0, 31)))
# ⑦ 咸塘浜 w11940402 正向：(31.1986,121.5498) -> (31.2140,121.5419)
parts.append(("咸塘浜", sub(11940402, 0, 28)))
# ⑧⑨ 花木路慢行道 w12078796（北边界）：(31.2129,121.5424) -> (31.2177,121.5691)
parts.append(("花木路慢道·西", sub(12078796, 0, 21)))
parts.append(("花木路慢道·东", sub(12078796, 21, 36)))
# ⑩ 慢行道 w10211894：(31.2177,121.5691) -> (31.2259,121.5671)（接回起点 110m）
parts.append(("慢道·入河口", sub(10211894, 0, 4)))

# ── 拼接 + 去重 ─────────────────────────────────────────────────────────
ring = []
for name, g in parts:
    if not g:
        continue
    if ring and hav(ring[-1], g[0]) < 1.0:
        g = g[1:]
    if not g:
        continue
    ring.extend(g)

# 闭环：末点 (31.2259,121.5671) 回首点 (31.2268,121.5679)，110m
if hav(ring[-1], ring[0]) > 1.0:
    ring.append(ring[0])


def despur(pts):
    """删除 A->B->A 型往返尖刺"""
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


def densify(pts, max_step=120.0):
    """对相邻点间距 > max_step 的段做沿线等距插值。

    用于川杨河等 OSM way 固有稀疏段（如花木段仅 5 点、相邻 600-1100m）：
    插值点落在原直线上（这些段河道本身近似直线），避免渲染出现
    横跨城区的长直线（用户反馈的'乱连线'）。
    """
    out = [pts[0]]
    for i in range(1, len(pts)):
        a, b = out[-1], pts[i]
        d = hav(a, b)
        if d > max_step:
            n = int(math.ceil(d / max_step))
            for k in range(1, n):
                t = k / n
                out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
        out.append(b)
    return out


ring = despur(densify(ring))

# ── 里程与报告 ──────────────────────────────────────────────────────────
total = sum(hav(ring[i], ring[i + 1]) for i in range(len(ring) - 1))
print(f"环点 {len(ring)}，总里程 {total/1000:.2f} km")
for name, g in parts:
    L = sum(hav(g[i], g[i + 1]) for i in range(len(g) - 1))
    print(f"  {name:16s} {len(g):3d} pts {L/1000:6.2f} km")
for i in range(1, len(parts)):
    a = parts[i - 1][1][-1]
    b = parts[i][1][0]
    d = hav(a, b)
    flag = "  <- 接缝>150m" if d > 150 else ""
    print(f"  接缝 {parts[i-1][0]} -> {parts[i][0]}: {d:.0f}m{flag}")
d_close = hav(parts[-1][1][-1], parts[0][1][0])
print(f"  闭环接缝 {parts[-1][0]} -> 起点: {d_close:.0f}m")

# ── 写 GPX ──────────────────────────────────────────────────────────────
out_path = os.path.join(ROOT, "data/raw/huamu_ring_v8.gpx")
with open(out_path, "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
    f.write('<gpx version="1.1" creator="roadbook-huamu-v8">\n')
    f.write("  <trk><name>花木水环 v8 官方口径闭环</name><trkseg>\n")
    for la, lo in ring:
        f.write(f'    <trkpt lat="{la:.6f}" lon="{lo:.6f}"></trkpt>\n')
    f.write("  </trkseg></trk>\n</gpx>\n")
print(f"\n输出: {out_path}")
