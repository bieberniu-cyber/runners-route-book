#!/usr/bin/env python3
"""build_huamu_v7_gpx.py — 花木水环 v7 大环 GPX 组装（OSM 河网 + 水环 verified 段）

用户口径大环（五次反馈收敛）：
  张家浜（北岸，经世纪公园2号门）→ 三八河（全程，北起张家浜南至川杨河）
  → 川杨河（南界，真河不用北支冒充）→ 无名西南河（w42967124+w995446938）
  → 王家浜（w12969422，官方镇管 PD20917）→ 咸塘浜（w11940402+w14929096 西臂，
  官方镇管 PD20919，腾讯 POI「花木路/牡丹路/樱花路/杜鹃路咸塘浜桥」锚定）
  → 回张家浜西口闭环

几何源：
  - 张家浜段：陆家嘴水环 GPX 实测 verified 段（data/processed/segments.json
    s_ljz_24~04，已 despur）+(31.2200,121.5241)->(31.2211,121.5252) OSM 前段
  - 其余：OSM pudong_waterways_all.json way 中心线（WGS-84）

与 v6 的差异：三八河走全程到川杨河（v6 在北支口截断）；南界用真川杨河
（v6 用无名北支冒充）；西南新增王家浜/咸塘浜（官方南浦段）；西臂闭环（v6 花木沟
实为咸塘浜北段，且不到张家浜有 gap）。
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


# ── 数据加载 ────────────────────────────────────────────────────────────
W = json.load(open(os.path.join(ROOT, "data/raw/pudong_waterways_all.json"),
                   encoding="utf-8"))
ways = {e["id"]: [pt(p) for p in (e.get("geometry") or [])]
        for e in W["elements"] if e.get("type") == "way"}

SH = json.load(open(os.path.join(ROOT, "data/processed/segments.json"),
                    encoding="utf-8"))
seg_by_id = {s["_id"]: s for s in SH["segments"]}


def zjb_verified():
    """陆家嘴水环张家浜 verified 段 (31.2211,121.5247) -> (31.2269,121.5690)"""
    ids = ["s_ljz_24", "s_ljz_25", "s_ljz_26", "s_ljz_27", "s_ljz_28",
           "s_ljz_01", "s_ljz_02", "s_ljz_03", "s_ljz_04"]
    out = []
    for sid in ids:
        g = [(c[1], c[0]) for c in seg_by_id[sid]["geometry"]["coordinates"]]
        out.extend(g if not out else g[1:])
    return out


def sub(way_id, i0, i1, reverse=False):
    """取 way 的点子段 [i0, i1]（含端点），可反向"""
    g = ways[way_id][i0:i1 + 1]
    return list(reversed(g)) if reverse else g


def cy_sub(i0, i1, reverse=False):
    """川杨河 w869135480 子段"""
    return sub(869135480, i0, i1, reverse)


# 川杨河点索引（从打印序列定位，0-based）：
#   12:(31.1784,121.5470) 13:(31.1796,121.5538) 14:(31.1821,121.5666)
#   15:(31.1840,121.5765) 16:(31.1845,121.5791) 17:(31.1869,121.5920)
CY_S = 12   # (31.1784,121.5470) 川杨河·西口（接 w42967124）
CY_E = 16   # (31.1845,121.5791) 三八河·川杨河口

# ── 环段装配（顺时针，从张家浜西口起）────────────────────────────────────
parts = []

# ① 张家浜引段：(31.2200,121.5241) -> (31.2211,121.5252)（w14929096 前 3 点，主干段）
parts.append(("张家浜·引段", sub(14929096, 0, 2)))
# ② 张家浜 verified：(31.2211,121.5247) -> (31.2269,121.5690)
parts.append(("张家浜·verified(水环)", zjb_verified()))
# ③ 三八河北段：张家浜 -> 王家浜口（w34748158 + w14611091 + w14611083 截断）
s1 = sub(34748158, 0, len(ways[34748158]) - 1)            # (31.2268,121.5679)->(31.2200,121.5717)
s2 = sub(14611091, 0, len(ways[14611091]) - 1)            # (31.2184,121.5718)->(31.2131,121.5734)
s3 = sub(14611083, 0, len(ways[14611083]) - 1)            # (31.2131,121.5734)->(31.2033,121.5738)
parts.append(("三八河·北段", s1 + s2[1:] + s3[1:]))
# ④ 三八河南段：王家浜口 -> 川杨河（w422771398 + w334684158）
s4 = sub(422771398, 0, len(ways[422771398]) - 1)          # (31.2033,121.5738)->(31.1951,121.5770)
s5 = sub(334684158, 0, len(ways[334684158]) - 1)          # (31.1947,121.5755)->(31.1845,121.5791)
parts.append(("三八河·南段", s4 + s5[1:]))
# ⑤ 川杨河：(31.1845,121.5791) -> (31.1784,121.5470)（反向子段）
parts.append(("川杨河", cy_sub(CY_S, CY_E, reverse=True)))
# ⑥ 无名河（w42967124）：川杨河西口 -> (31.1887,121.5450)
parts.append(("无名河·西南", sub(42967124, 0, len(ways[42967124]) - 1)))
# ⑦ w995446938 子段：(31.1887,121.5450) -> (31.1964,121.5424)
parts.append(("无名河·西", sub(995446938, 0, 18)))
# ⑧ 王家浜（w12969422 子段）：(31.1964,121.5424) -> (31.1986,121.5498)
parts.append(("王家浜", sub(12969422, 0, 30)))
# ⑨ 咸塘浜北段（w11940402 正向）：(31.1986,121.5498) -> (31.2140,121.5419)
parts.append(("咸塘浜·北段", sub(11940402, 0, len(ways[11940402]) - 1)))
# ⑩ 咸塘浜西臂（w14929096 [0:28] 反向）：(31.2140,121.5419) -> (31.2200,121.5241)
parts.append(("咸塘浜·西臂", sub(14929096, 0, 27, reverse=True)))

# ── 拼接 + 去重 + 尖刺清除 ──────────────────────────────────────────────
ring = []
for name, g in parts:
    if not g:
        continue
    if ring and hav(ring[-1], g[0]) < 1.0:
        g = g[1:]
    if not g:
        continue
    ring.extend(g)

# 闭环：末点回到首点
if hav(ring[-1], ring[0]) > 1.0:
    ring.append(ring[0])


def despur(pts):
    """删除 A->B->A 型往返尖刺：i-1 与 i+1 相近(<80m)且绕出 >150m"""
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
    L = sum(hav(g[i], g[i + 1]) for i in range(len(g) - 1))
    print(f"  {name:18s} {len(g):3d} pts {L/1000:6.2f} km")
# 接缝检查
for i in range(1, len(parts)):
    a = parts[i - 1][1][-1]
    b = parts[i][1][0]
    d = hav(a, b)
    flag = "  <- 接缝>150m" if d > 150 else ""
    print(f"  接缝 {parts[i-1][0]} -> {parts[i][0]}: {d:.0f}m{flag}")

# ── 写 GPX ──────────────────────────────────────────────────────────────
out_path = os.path.join(ROOT, "data/raw/huamu_ring_v7.gpx")
with open(out_path, "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
    f.write('<gpx version="1.1" creator="roadbook-huamu-v7">\n')
    f.write("  <trk><name>花木水环 v7 大环</name><trkseg>\n")
    for la, lo in ring:
        f.write(f'    <trkpt lat="{la:.6f}" lon="{lo:.6f}"></trkpt>\n')
    f.write("  </trkseg></trk>\n</gpx>\n")
print(f"\n输出: {out_path}")
