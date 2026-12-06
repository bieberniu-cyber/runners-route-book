#!/usr/bin/env python3
"""build_nanpu_v5_gpx.py — 南浦水环 v5 GPX 组装（官方全要素 · 精简北边界）

用户命令（2026-10-16 20:00）："张家浜与黄浦江汇合处的线没有沿着张家浜走，白莲泾公园附近有一个打结点"
—— v4 北边界过长（张家浜全程 5.15km + 东段 + 芳甸路 + 锦绣路南向 +
  锦绣路中段绕路），砍为：
  ① 张家浜只走西段：浦电路西口 -> 锦绣路×张家浜（verified idx22，1.53km）
  ② 锦绣路"右侧"（中段 w12654288 绕路）砍掉；
     锦绣路南向只保留锦绣路口以南 412m，直接接花木路闭环

v5 = 官方全要素闭环（约 16km）：
  咸塘浜·花木路口【起点】→ 咸塘浜（南）→ 王家浜（西）
  → 白莲泾支河 → 白莲泾干流（南）→ 黄浦江·白莲泾口
  → 黄浦江滨江（北，与东岸绿道共用）→ 浦电路渡口
  → 陆上 → 张家浜·西口
  → 张家浜西段（与陆家嘴水环共用，1.53km）→ 锦绣路口
  → 锦绣路南段（412m）→ 花木路 → 闭环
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
        "data/raw/fangdian_ways.json",
        "data/raw/zjb_mouth.json"]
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


def dg_sub_rev(seg_id, i0, i1):
    """东岸种子段子段反向：取 [i0:i1+1] 再反转（用于从 s15[10] 而非 s15[12] 起接）"""
    return list(reversed(dg_seg[seg_id][i0:i1 + 1]))


def cat(*segs):
    out = []
    for g in segs:
        out.extend(g if not out else g[1:])
    return out


# ── 环段装配（顺时针，从咸塘浜·花木路口起）─────────────────────────────
parts = []

# ① 咸塘浜 w11940402 反向（官方镇管 PD20919）
parts.append(("咸塘浜", sub(11940402, 0, 28, reverse=True)))
# ② 王家浜 w12969422 反向（官方镇管 PD20917）
parts.append(("王家浜", sub(12969422, 0, 31, reverse=True)))
# ③ 白莲泾支河 w995446938[19:43]（西边界，与世博水环共用）
parts.append(("白莲泾支河(共用)", sub(995446938, 19, 43)))
# ④ 白莲泾干流 w42967047[0:70]：东北端 -> 岸上接入点 (31.19653,121.49738)
#    用户2026-10-16 20:36指示："把黄浦江里那个点删掉，重新连接"——
#    [71] (31.19782,121.49670) 距黄浦江中心线仅249m（岸线位置，地图上落在江面里），
#    [72] 更是0m（江心）；退到 [70] 距江心406m（明确在岸上），
#    然后 204m 过渡接滨江步道 s15[10]
parts.append(("白莲泾干流(共用)", sub(42967047, 0, 70)))
# ⑤ 白莲泾口上岸过渡（204m）：岸上接入点 -> 滨江步道 s15[10] 拐点
parts.append(("白莲泾·上岸过渡", [(31.19653, 121.49738),
                                     (31.19837, 121.49713)]))
# ⑤ 黄浦江滨江（北向，与东岸绿道共用）：滨江接入点 -> 滨江·张家浜口南岸
#    从 s15[10] (31.19837,121.49713) 步道拐点起（非 s15[12] 白莲泾公园节点，
#    消灭 v5 的 384m 斜插打结）+ s14 反 + s13 反 + s12 反前三段（到 s12[1]）。
#    v6 到 s12[0] 浦电路渡口后折返 289m，与滨江步道平行靠近=用户反馈"又又打结"；
#    v7 在 s12[1] (31.21717,121.50843) 垂直离开切向张家浜河口（90° 转弯不折返），
#    浦电路渡口本体改作 POI（渡口功能保留在信息层）
parts.append(("黄浦江滨江(共用)", cat(dg_sub_rev("n_dg_s15", 0, 10),
                                        dg_rev("n_dg_s14"),
                                        dg_rev("n_dg_s13"),
                                        dg_sub_rev("n_dg_s12", 1, 3))))
# ⑥ 陆上过渡段：滨江·张家浜口南岸 (31.21717,121.50843) -> 张家浜岸上起点 (31.21715,121.50969)
#    用户2026-10-16 21:01指"还是有啊"——w12607007[0] 河口点 (31.21752,121.50590)
#    经黄浦江水面多边形射线法判定在江面内（运河中心线延伸入江）；
#    [1] (31.21715,121.50969) 是第一个岸上点，距 s12[1] 仅 120m
parts.append(("陆上·滨江转张家浜", [(31.21717, 121.50843),
                                     (31.21715, 121.50969)]))
# ⑦ 张家浜河口段（OSM 无名 canal）：w12607007[1:]（岸上起）+ w12081579（267m）
#    从岸上点开始（跳过江面内的 [0]），沿张家浜河道向东到浦电路
parts.append(("张家浜河口段", cat(sub(12607007, 1, len(ways[12607007]) - 1),
                                      sub(12081579, 0, len(ways[12081579]) - 1))))
# ⑧ 张家浜西段（与陆家嘴水环共用）：引段 w14929096[0:2] + verified[0:22] -> 锦绣路口
#    verified idx22 = (31.21816,121.53978) = 锦绣路×张家浜，距浦电路 1.53km
zv = zjb_verified()
_zjb_w = cat(sub(14929096, 0, 2), zv[0:23])
parts.append(("张家浜西段(共用)", _zjb_w))
# ⑧ 锦绣路南段（412m）：锦绣路×张家浜 -> 锦绣路南段终点
#    南向链 idx24 = 锦绣路口；"右侧"中段 w12654288 绕路已砍掉
_jx_ids = [1103350238, 1322066945, 160163187, 160163169, 1336867588,
           1336867581, 1066735041, 1066735042, 1234594827]
jx = []
for wid in _jx_ids:
    g = list(reversed(ways[wid]))
    jx.extend(g if not jx else g[1:])
parts.append(("锦绣路南段", jx[24:]))
# ⑨ 花木路 w1234594819：锦绣路南段终点 -> 花木路闭环点
parts.append(("花木路", sub(1234594819, 0, len(ways[1234594819]) - 1)))
# ⑩ 闭环：花木路终点 -> 轨迹首点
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
out_path = os.path.join(ROOT, "data/raw/nanpu_ring_v9.gpx")
with open(out_path, "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
    f.write('<gpx version="1.1" creator="roadbook-nanpu-v9">\n')
    f.write("  <trk><name>南浦水环 v9（官方全要素 · 双河口均上岸）</name><trkseg>\n")
    for la, lo in ring:
        f.write(f'    <trkpt lat="{la:.6f}" lon="{lo:.6f}"></trkpt>\n')
    f.write("  </trkseg></trk>\n</gpx>\n")
print(f"\n输出: {out_path}")
