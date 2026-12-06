#!/usr/bin/env python3
"""build_nanpu_v2_gpx.py — 南浦水环 v2 GPX 组装（官方口径完整闭环）

用户反馈（2026-10-16 18:18）："继续做南浦水环，效果太差了，都不是一个完整的环"

官方口径（浦环〔2025〕239号）：南浦水环包含咸塘浜和王家浜两条河道，
北接花木路、西接白莲泾，全长约 2.6km。v1 是线性（咸塘浜→王家浜→白莲泾
干流→黄浦江口 9km），不是环。

v2 = 官方口径完整闭环（约 4.9km）：
  咸塘浜·花木路口【起点】→ 咸塘浜（w11940402 反向，官方 PD20919）
  → 咸塘浜·南口 → 王家浜（w12969422 反向，官方 PD20917）
  → 王家浜·西口 → 白莲泾支河（w995446938 北段，官方'西接白莲泾'边界）
  → 支河上岸（内环高架西侧）→ 既有慢行道（w12970972/w1359091673）
  → 海桐路 → 陆上缺口段（470m，内环高架阻隔，待官方 2027-06 贯通工程）
  → 回咸塘浜·花木路口闭环

白莲泾干流（4.89km 至黄浦江口）由世博水环覆盖，两环在芳甸路/白莲泾区域衔接。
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
        "data/raw/nanpu_gap.json",
        "data/raw/zhiche_ways.json",
        "data/raw/nanpu_z.json",
        "data/raw/nanpu_last.json",
        "data/raw/nanpu_final.json",
        "data/raw/nanpu_close.json"]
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
# ③ 白莲泾支河 w995446938[19:~24]：(31.1964,121.5424) -> 上岸点 (31.1970,121.5423)
#    上岸点取最靠近慢行道 w12970972 起点 (31.1970,121.5449) 的支河点
g_zc = ways[995446938]
tgt = (31.1970, 121.5449)
best_i = min(range(19, 30), key=lambda i: hav(g_zc[i], tgt))
print(f"支河上岸索引: w995446938[{best_i}] ({g_zc[best_i][0]:.4f},{g_zc[best_i][1]:.4f}) "
      f"距慢行道起点 {hav(g_zc[best_i], tgt):.0f}m")
parts.append(("白莲泾支河", sub(995446938, 19, best_i)))
# ④ 慢行道 w12970972 反向：(31.1970,121.5449) -> (31.2015,121.5428)
parts.append(("慢行道·支河北岸", sub(12970972, 0, len(ways[12970972]) - 1, reverse=True)))
# ⑤ 慢行道 w1359091673 反向：(31.2002,121.5440) -> (31.2037,121.5470)
parts.append(("慢行道·沿龙阳路", sub(1359091673, 0, len(ways[1359091673]) - 1, reverse=True)))
# ⑥ 海桐路 w34416221：(31.2066,121.5477) -> (31.2103,121.5469)
parts.append(("海桐路", sub(34416221, 0, len(ways[34416221]) - 1)))
# ⑦ 陆上缺口段（直线过渡 + 标注）：海桐路东口 -> 轨迹首点（闭环）
#    内环高架阻隔区，OSM 无连续慢行道；官方 2027-06 贯通工程待建
#    注意：终点必须用轨迹首点（而非 config 坐标），否则起点节点会吸附到
#    轨迹末端（config 坐标比首点更近时 search_from 单调吸附错位，2026-10-16 教训）
parts.append(("陆上缺口(待勘校)", "GAP_TO_HEAD"))

# ── 拼接 + 去重 ─────────────────────────────────────────────────────────
ring = []
for name, g in parts:
    if g == "GAP_TO_HEAD":
        # 缺口段：从海桐路东口直线到轨迹首点（闭环）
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
for name, g in parts:
    if g == "GAP_TO_HEAD":
        d = hav(ring[-2], ring[-1])
        print(f"  {name:18s}  2 pts {d/1000:6.2f} km")
        continue
    L = sum(hav(g[i], g[i + 1]) for i in range(len(g) - 1))
    print(f"  {name:18s} {len(g):3d} pts {L/1000:6.2f} km")
real = [(n, g) for n, g in parts if g != "GAP_TO_HEAD"]
for i in range(1, len(real)):
    a = real[i - 1][1][-1]
    b = real[i][1][0]
    d = hav(a, b)
    flag = "  <- 接缝>150m" if d > 150 else ""
    print(f"  接缝 {real[i-1][0]} -> {real[i][0]}: {d:.0f}m{flag}")
d_gap = hav(real[-1][1][-1], ring[-1])
print(f"  陆上缺口段 {real[-1][0]} -> 闭环: {d_gap:.0f}m")
print(f"  闭环接缝 末点 -> 首点: 0m（同点）")

# ── 写 GPX ──────────────────────────────────────────────────────────────
out_path = os.path.join(ROOT, "data/raw/nanpu_ring_v2.gpx")
with open(out_path, "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
    f.write('<gpx version="1.1" creator="roadbook-nanpu-v2">\n')
    f.write("  <trk><name>南浦水环 v2（官方口径闭环）</name><trkseg>\n")
    for la, lo in ring:
        f.write(f'    <trkpt lat="{la:.6f}" lon="{lo:.6f}"></trkpt>\n')
    f.write("  </trkseg></trk>\n</gpx>\n")
print(f"\n输出: {out_path}")
