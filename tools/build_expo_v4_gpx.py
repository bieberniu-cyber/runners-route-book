#!/usr/bin/env python3
"""build_expo_v3_gpx.py — 世博水环 v3 GPX 组装（官方 O 字闭环）

官方口径（浦环〔2025〕108号 + 沪浦发改城〔2025〕379号一期分段）：
  白莲泾段(白莲泾园桥-锦绣路) → 大寨河段(陈春路-高青路) →
  人民江段(三林塘港-锦绣路) → 三林塘港段(云台路-人民江、小黄浦-涵林路) →
  小黄浦段(黄浦江-前滩大道、华夏西路-三林塘港)，与黄浦江滨江成"O"字环形。

v3 = 官方 O 字环闭环（内陆半环 + 滨江半环）：
  滨江·白莲泾口步道【起点/闭环】
   → 白莲泾(园桥-东北口 4.48km) → 白莲泾支河(2.37km) → 无名河 w42967124(1.17km)
   → 小黄浦北段 w42967153(川杨河-前滩大道 3.02km)
   → 【陆上缺口1】前滩大道 → 三林塘港北口（官方"小黄浦-涵林路"段疑域，OSM 缺采）
   → 三林塘港 w141889594 + w42967346（5.51km）
   → 【陆上缺口2】三林塘港南口 → 小黄浦江南段起点（官方三林塘港-小黄浦连接，OSM 缺采）
   → 小黄浦江南段 w831205508（3.75km，向西北入黄浦江）
   → 【陆上缺口3】接前滩滨江步道
   → 黄浦江滨江（东岸绿道 S22→S16→s15[10]，约 8.4km）
   → 回起点闭环

缺口说明：3 处陆上过渡均为官方 2027-06 建成后才贯通的河段（前滩地区新规划水系），
OSM 未采连续河道，按"标待勘校不用假数据"原则以直线过渡并显式标注。

几何源：pudong_waterways_all.json + sanlin_ways.json + qiantan_ways.json
       + miniprogram/data/route-dongan_greenway.js（滨江段，WGS-84 原始坐标）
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


ways = {}
for rel in ["data/raw/pudong_waterways_all.json", "data/raw/sanlin_ways.json",
            "data/raw/qiantan_ways.json"]:
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p):
        continue
    d = json.load(open(p, encoding="utf-8"))
    for e in d.get("elements", []):
        g = [pt(x) for x in e.get("geometry", [])]
        if len(g) >= 2:
            ways.setdefault(e["id"], g)

# 东岸绿道滨江段
_dg = open(os.path.join(ROOT, "miniprogram/data/route-dongan_greenway.js"), encoding="utf-8").read()
DG = json.loads(_dg[_dg.index("=") + 1:].strip().rstrip(";"))
dg_seg = {s["_id"]: [(c[1], c[0]) for c in s["geometry"]["coordinates"]] for s in DG["segments"]}


def sub(way_id, i0, i1, reverse=False):
    g = ways[way_id][i0:i1 + 1]
    return list(reversed(g)) if reverse else g


def dg_rev(seg_id):
    return list(reversed(dg_seg[seg_id]))


def dg_sub_rev(seg_id, i0, i1):
    return list(reversed(dg_seg[seg_id][i0:i1 + 1]))


def cat(*segs):
    out = []
    for g in segs:
        out.extend(g if not out else g[1:])
    return out


parts = []
# ① 上岸过渡：滨江步道 s15[10] -> 白莲泾岸上点
parts.append(("上岸过渡", [(31.19837, 121.49713), (31.19653, 121.49738)]))
# ②③ 白莲泾干流（w42967047[0:70] 反两段）
parts.append(("白莲泾·下段", sub(42967047, 35, 70, reverse=True)))
parts.append(("白莲泾·上段", sub(42967047, 0, 35, reverse=True)))
# ④⑤ 白莲泾支河（w995446938 反两段）
parts.append(("白莲泾支河·下", sub(995446938, 31, 43, reverse=True)))
parts.append(("白莲泾支河·上", sub(995446938, 0, 31, reverse=True)))
# ⑥ 无名河 w42967124 反（官方大寨河疑域）
parts.append(("无名河·大寨河疑域", sub(42967124, 0, 12, reverse=True)))
# ⑦ 小黄浦干流（w42967153[19:3] 反）：川杨河 -> 华夏西路三岔口
#    （v3 曾继续向南到前滩大道，v4 在三岔口改向西南走"华夏西路-三林塘港"段）
parts.append(("小黄浦干流", sub(42967153, 3, 19, reverse=True)))
# ⑧⑨ 小黄浦·华夏西路-三林塘港段（用户2026-10-17反馈"这一段没有沿河"，v4用真实河链替换v3的2.59km直线）：
#     w42967254[0:24] 反（三岔口→(31.16533,121.53823)，1.03km）
#     + w42967272[0:2]（→三林塘港北口(31.16113,121.52932)，0.95km）
#     拓扑确认：w42967254[24]与w42967272[0]重合0m；w42967272[2]与三林塘港w141889594[0]重合0m
parts.append(("小黄浦·华夏西路-三林塘港", sub(42967254, 0, 24)))
parts.append(("小黄浦·三林北港", sub(42967272, 0, 2)))
# ⑪ 三林塘港北段（w141889594 反）：北口 -> 中段
parts.append(("三林塘港·北段", sub(141889594, 0, len(ways[141889594]) - 1)))
# ⑫ 三林塘港南段（w42967346 反）：中段 -> 南口
parts.append(("三林塘港·南段", sub(42967346, 0, len(ways[42967346]) - 1)))
# ⑬ 陆上缺口2：三林塘港南口 -> 小黄浦江南段起点（官方三林塘港-小黄浦连接，OSM 缺采）
parts.append(("陆上缺口2(待勘校)", [(31.1357, 121.4895), (31.1339, 121.4779)]))
# ⑭ 小黄浦江南段（w831205508 反）：向西北入黄浦江
parts.append(("小黄浦·黄浦江段", sub(831205508, 0, len(ways[831205508]) - 1)))
# ⑮ 陆上缺口3：小黄浦口 -> 前滩滨江步道（东岸 S22 南端）
parts.append(("陆上缺口3(待勘校)", [(31.15976, 121.46384), (31.15916, 121.46779)]))
# ⑯ 滨江步道（东岸 S22→S21→…→S16 + s15[10:12] 反）：三林北港 -> 白莲泾公园 -> s15[10]
parts.append(("黄浦江滨江(共用)", cat(
    dg_sub_rev("n_dg_s22", 0, 12), dg_rev("n_dg_s21"), dg_rev("n_dg_s20"), dg_rev("n_dg_s19"),
    dg_rev("n_dg_s18"), dg_rev("n_dg_s17"), dg_rev("n_dg_s16"),
    dg_sub_rev("n_dg_s15", 10, 12),
)))
# ⑰ 闭环：s15[10] 即轨迹首点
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

total = sum(hav(ring[i], ring[i + 1]) for i in range(len(ring) - 1))
print(f"环点 {len(ring)}，总里程 {total/1000:.2f} km")
real = [(n, g) for n, g in parts if g != "CLOSE"]
for name, g in parts:
    if g == "CLOSE":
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

out_path = os.path.join(ROOT, "data/raw/expo_ring_v4.gpx")
with open(out_path, "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
    f.write('<gpx version="1.1" creator="roadbook-expo-v4">\n')
    f.write("  <trk><name>世博水环 v4（官方 O 字环 · 缺口1沿河+缺口3修结）</name><trkseg>\n")
    for la, lo in ring:
        f.write(f'    <trkpt lat="{la:.6f}" lon="{lo:.6f}"></trkpt>\n')
    f.write("  </trkseg></trk>\n</gpx>\n")
print(f"\n输出: {out_path}")
