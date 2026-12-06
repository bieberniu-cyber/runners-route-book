#!/usr/bin/env python3
"""build_nanpu_gpx.py — 南浦水环 v1 GPX 组装（OSM 河网）

官方口径（浦环〔2025〕239号，2025-12-31）：
  南浦水环包含咸塘浜和王家浜两条河道，北接花木路、西接白莲泾，全长约 2.6km；
  沪浦发改城〔2026〕342号：南浦水环北起花木路、西至白莲泾，两岸实施长度约 5km。
  东方网：南浦水环是水系"换乘站"，连接西侧黄浦江滨江、北侧陆家嘴水环张家浜段、
  南侧世博水环白莲泾段三大滨水区段。

本路线为跑者版主线（线性，自北向南）：
  咸塘浜·花木路口（起点，近2号线世纪公园站）→ 咸塘浜（w11940402，官方镇管 PD20919）
  → 王家浜（w12969422，官方镇管 PD20917）→ 白莲泾支河（w995446938，官方"西接白莲泾"）
  → 白莲泾（w42967047 干流）→ 黄浦江·白莲泾口（终点，衔接黄浦江滨江/东岸绿道）

几何源：OSM pudong_waterways_all.json way 中心线（WGS-84）。
所有接缝 <10m（OSM way 端点天然重合），零硬缝。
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
ways = {e["id"]: [pt(p) for p in (e.get("geometry") or [])]
        for e in W["elements"] if e.get("type") == "way"}


def sub(way_id, i0, i1, reverse=False):
    g = ways[way_id][i0:i1 + 1]
    return list(reversed(g)) if reverse else g


# ── 装配（自北向南，从咸塘浜·花木路口起）─────────────────────────────────
parts = []

# ① 咸塘浜（w11940402 反向）：(31.2140,121.5419) -> (31.1986,121.5498)
parts.append(("咸塘浜", sub(11940402, 0, 28, reverse=True)))
# ② 王家浜（w12969422 反向子段）：(31.1986,121.5498) -> (31.1964,121.5424)
parts.append(("王家浜", sub(12969422, 0, 31, reverse=True)))
# ③ 白莲泾支河（w995446938 正向子段）：(31.1964,121.5424) -> (31.1991,121.5303)
#    几何从 [0](31.1887,121.5450) 向西北到 [43](31.1991,121.5303)，[19]=王家浜西口
parts.append(("白莲泾支河", sub(995446938, 19, 43)))
# ④ 白莲泾干流（w42967047 正向）：(31.1991,121.5303) -> (31.1997,121.4953)
parts.append(("白莲泾", sub(42967047, 0, 72)))

# ── 拼接 + 去重 ─────────────────────────────────────────────────────────
line = []
for name, g in parts:
    if not g:
        continue
    if line and hav(line[-1], g[0]) < 1.0:
        g = g[1:]
    if not g:
        continue
    line.extend(g)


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


line = despur(line)

# ── 里程与报告 ──────────────────────────────────────────────────────────
total = sum(hav(line[i], line[i + 1]) for i in range(len(line) - 1))
print(f"线点 {len(line)}，总里程 {total/1000:.2f} km")
for name, g in parts:
    L = sum(hav(g[i], g[i + 1]) for i in range(len(g) - 1))
    print(f"  {name:12s} {len(g):3d} pts {L/1000:6.2f} km")
for i in range(1, len(parts)):
    a = parts[i - 1][1][-1]
    b = parts[i][1][0]
    d = hav(a, b)
    flag = "  <- 接缝>150m" if d > 150 else ""
    print(f"  接缝 {parts[i-1][0]} -> {parts[i][0]}: {d:.0f}m{flag}")

# ── 写 GPX ──────────────────────────────────────────────────────────────
out_path = os.path.join(ROOT, "data/raw/nanpu_ring_v1.gpx")
with open(out_path, "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
    f.write('<gpx version="1.1" creator="roadbook-nanpu-v1">\n')
    f.write("  <trk><name>南浦水环 v1（咸塘浜-王家浜-白莲泾）</name><trkseg>\n")
    for la, lo in line:
        f.write(f'    <trkpt lat="{la:.6f}" lon="{lo:.6f}"></trkpt>\n')
    f.write("  </trkseg></trk>\n</gpx>\n")
print(f"\n输出: {out_path}")
