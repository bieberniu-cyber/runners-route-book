#!/usr/bin/env python3
"""build_nanpu_v4_gpx.py — 南浦水环 v4 GPX 组装（官方全要素大环）

用户命令（2026-10-16 19:25）："滨江段划进去啊，还有张家浜呢？"
——按官方"枢纽连接部分"把所有共用段全部圈入南浦环：
  - 咸塘浜（官方 PD20919）
  - 王家浜（官方 PD20917）
  - 白莲泾支河+干流（西，与世博水环共用）
  - 黄浦江滨江（西，与东岸绿道共用，白莲泾公园→浦电路渡口段）
  - 张家浜（北，与陆家嘴水环共用，浦电路→三八河口 verified 段）
  - 北边界陆上（芳甸路→锦绣路→上海绿道回起点）

v4 = 全要素闭环（约 25km）：
  咸塘浜·花木路口【起点】→ 咸塘浜（南）→ 王家浜（西）
  → 白莲泾支河 → 白莲泾干流（南）→ 黄浦江·白莲泾口
  → 黄浦江滨江（北）→ 浦电路渡口
  → 陆上 → 张家浜·西口
  → 张家浜（东，verified 段）→ 张家浜·三八河口
  → 张家浜东段 → 芳甸路 → 锦绣路 → 上海绿道
  → 回咸塘浜·花木路口闭环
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
        "data/raw/jinxiu_ways.json",
        "data/raw/xtb_jinxiu.json",
        "data/raw/huamu_connect.json",
        "data/raw/fangdian_ways.json"]
ways = {}
for rel in SRCS:
    d = json.load(open(os.path.join(ROOT, rel), encoding="utf-8"))
    for e in d.get("elements", []):
        if e.get("type") == "way" and e.get("geometry"):
            ways[e["id"]] = [pt(p) for p in e["geometry"]]

# 东岸绿道滨江段（WGS-84 原始坐标；route-*.js 是 module.exports 包裹，剥掉再解析）
_dg_src = open(os.path.join(ROOT, "miniprogram/data/route-dongan_greenway.js"),
               encoding="utf-8").read()
DG = json.loads(_dg_src[_dg_src.index("=") + 1:].strip().rstrip(";"))
dg_seg = {s["_id"]: [(c[1], c[0]) for c in s["geometry"]["coordinates"]]
          for s in DG["segments"]}

# 陆家嘴水环张家浜 verified 段
SH = json.load(open(os.path.join(ROOT, "data/processed/segments.json"), encoding="utf-8"))
seg_by_id = {s["_id"]: s for s in SH["segments"]}


def zjb_verified():
    ids = ["s_ljz_24", "s_ljz_25", "s_ljz_26", "s_ljz_27", "s_ljz_28",
           "s_ljz_01", "s_ljz_02", "s_ljz_03", "s_ljz_04"]
    out = []
    for sid in ids:
        g = [(c[1], c[0]) for c in seg_by_id[sid]["geometry"]["coordinates"]]
        out.extend(g if not out else g[1:])
    return out


def sub(way_id, i0, i1, reverse=False):
    g = ways[way_id][i0:i1 + 1]
    return list(reversed(g)) if reverse else g


def dg_rev(seg_id):
    return list(reversed(dg_seg[seg_id]))


def cat(*segs):
    out = []
    for g in segs:
        out.extend(g if not out else g[1:])
    return out


# ── 环段装配（顺时针，从咸塘浜·花木路口起）─────────────────────────────
parts = []

# ① 咸塘浜 w11940402 反向
parts.append(("咸塘浜", sub(11940402, 0, 28, reverse=True)))
# ② 王家浜 w12969422 反向
parts.append(("王家浜", sub(12969422, 0, 31, reverse=True)))
# ③ 白莲泾支河 w995446938[19:43]（西边界，与世博水环共用）
parts.append(("白莲泾支河(共用)", sub(995446938, 19, 43)))
# ④ 白莲泾干流 w42967047[0:72]：东北端 -> 黄浦江口
parts.append(("白莲泾干流(共用)", sub(42967047, 0, 72)))
# ⑤ 黄浦江滨江（北向，与东岸绿道共用）：白莲泾口 -> 浦电路渡口
#    白莲泾口 (31.1997,121.4953) 距东岸 s15 末点（白莲泾公园 31.1963,121.4951）约 400m
#    s15 反（白莲泾公园→南码头渡口）+ s14 反 + s13 反 + s12 反（浦电路渡口）
parts.append(("黄浦江滨江(共用)", cat(dg_rev("n_dg_s15"), dg_rev("n_dg_s14"),
                                        dg_rev("n_dg_s13"), dg_rev("n_dg_s12"))))
# ⑥ 陆上过渡段：浦电路渡口 (31.2194,121.5080) -> 张家浜·西口 (31.2200,121.5241)
#    滨江-内陆连接（城市街区，约1.5km，OSM 无连续慢行道，标待勘校）
parts.append(("陆上·滨江转张家浜", [(31.2194, 121.5080), (31.2200, 121.5241)]))
# ⑦ 张家浜（与陆家嘴水环共用）：引段 w14929096[0:2] + verified 段 -> 三八河口
parts.append(("张家浜(共用)", cat(sub(14929096, 0, 2), zjb_verified())))
# ⑧ 张家浜东段 w11308858[6:2] 反：三八河口 -> 芳甸路·张家浜口 (31.2219,121.5560)
parts.append(("张家浜东段", sub(11308858, 2, 6, reverse=True)))
# ⑨ 芳甸路 w1267906902 反：(31.2219,121.5560) -> 锦绣路×芳甸路 (31.2247,121.5553)
parts.append(("芳甸路", sub(1267906902, 0, len(ways[1267906902]) - 1, reverse=True)))
# ⑩ 锦绣路（南向）：(31.2247,121.5553) -> (31.2149,121.5377)
#    w1103350238 反 + w1322066945 反 + w160163187 反 + w160163169 反 + w1336867588 反
#    + w1336867581 反 + w1066735041 反 + w1066735042 反 + w1234594827 反
parts.append(("锦绣路·南向", cat(
    sub(1103350238, 0, 6, reverse=True),
    sub(1322066945, 0, 4, reverse=True),
    sub(160163187, 0, 4, reverse=True),
    sub(160163169, 0, 1, reverse=True),
    sub(1336867588, 0, 1, reverse=True),
    sub(1336867581, 0, 2, reverse=True),
    sub(1066735041, 0, 3, reverse=True),
    sub(1066735042, 0, 1, reverse=True),
    sub(1234594827, 0, 5, reverse=True),
)))
# ⑪ 锦绣路 w12654288（中段）+ 花木路 w1234594819：(31.2114,121.5363) -> (31.2132,121.5415)
#    锦绣路终点 (31.2149,121.5377) -> w12654288 首点 400m 缺口；花木路终点距起点 88m
parts.append(("锦绣路·花木路", cat(
    sub(12654288, 0, len(ways[12654288]) - 1),
    sub(1234594819, 0, len(ways[1234594819]) - 1),
)))
# ⑫ 闭环：花木路终点 (31.2132,121.5415) -> 轨迹首点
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
print(f"  闭环接缝 {real[-1][0]} -> 首点: {hav(real[-1][1][-1], ring[-1]):.0f}m")

# ── 写 GPX ──────────────────────────────────────────────────────────────
out_path = os.path.join(ROOT, "data/raw/nanpu_ring_v4.gpx")
with open(out_path, "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
    f.write('<gpx version="1.1" creator="roadbook-nanpu-v4">\n')
    f.write("  <trk><name>南浦水环 v4（官方全要素大环）</name><trkseg>\n")
    for la, lo in ring:
        f.write(f'    <trkpt lat="{la:.6f}" lon="{lo:.6f}"></trkpt>\n')
    f.write("  </trkseg></trk>\n</gpx>\n")
print(f"\n输出: {out_path}")
