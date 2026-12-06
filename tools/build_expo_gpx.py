#!/usr/bin/env python3
"""build_expo_gpx.py — 世博水环 v1 GPX 组装（OSM 河网）

官方口径（浦环〔2025〕108号，2025-06-20 批复）：
  世博水环全线自西向东顺时针经过白莲泾、大寨河、北界河、人民江、三林塘港、
  小黄浦 6 条河道，共计 22.3 公里，与黄浦江衔接成"O"字环形；涉及周家渡、
  南码头路、花木、东明路、北蔡、三林、康桥 7 个街镇；一期 2025-06 开工、
  2026-12 建成（10.3km），二期 2025-09 开工、2027-06 建成（12.0km）。
  官方实施段：白莲泾段(东明路-南码头路、浦三路-东方丰甸苑、锦绣路-陈春路)3.1km、
  大寨河段(高青路-锦绣路)3.6km、三林塘港段(云台路-涵林路)4.1km、
  小黄浦段(华夏西路-前滩大道)1.2km。八景：莲溪公园/古韵新章/锦绣前程/
  川杨杉影/御桥云湾/阳光三林/林浦莺飞/绿茵逐浪。

本路线为跑者版主线（线性，自西南向东北再折向南）：
  白莲泾·黄浦江口（起点，衔接南浦水环终点/黄浦江滨江）→ 白莲泾（w42967047）
  → 白莲泾支河（w995446938）→ 西南河网·东口 → 无名河（w42967124）
  → 川杨河·西口（川杨杉影，白莲泾×川杨河×大寨河三河交汇）
  → 小黄浦（w42967153，官方华夏西路-前滩大道段）→ 小黄浦·南口（终点，前滩）

口径说明：官方 6 河中白莲泾/小黄浦/川杨河交汇段有高置信 OSM 身份；
大寨河、北界河、人民江在 OSM 中无名或缺采（疑为官方工程尚未贯通/OSM 未更新），
暂不入线，待补勘校——遵循"宁留 gap 标待勘校不用直线硬缝"原则。

几何源：OSM pudong_waterways_all.json way 中心线（WGS-84）。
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


# ── 装配（从白莲泾·黄浦江口起）────────────────────────────────────────
parts = []

# ① 白莲泾干流下半段（反向）：(31.1997,121.4953) -> (31.1912,121.5103)
parts.append(("白莲泾·下段", sub(42967047, 35, 72, reverse=True)))
# ② 白莲泾干流上半段（反向）：(31.1912,121.5103) -> (31.1991,121.5303)
parts.append(("白莲泾·上段", sub(42967047, 0, 35, reverse=True)))
# ③ 白莲泾支河下半段（反向）：(31.1991,121.5303) -> (31.2000,121.5400)
parts.append(("白莲泾支河·下", sub(995446938, 31, 43, reverse=True)))
# ④ 白莲泾支河上半段（反向）：(31.2000,121.5400) -> (31.1887,121.5450)
parts.append(("白莲泾支河·上", sub(995446938, 0, 31, reverse=True)))
# ⑤ 无名河（w42967124 反向）：(31.1887,121.5450) -> (31.1784,121.5470)
parts.append(("无名河·西南", sub(42967124, 0, 12, reverse=True)))
# ⑥ 小黄浦上半段（反向）：(31.1784,121.5470) -> (31.1696,121.5490)
parts.append(("小黄浦·上段", sub(42967153, 9, 19, reverse=True)))
# ⑦ 小黄浦中段（反向）：(31.1696,121.5490) -> (31.1655,121.5503)
parts.append(("小黄浦·中段", sub(42967153, 3, 9, reverse=True)))
# ⑧ 小黄浦下半段（反向）：(31.1655,121.5503) -> (31.1520,121.5544)
parts.append(("小黄浦·下段", sub(42967153, 0, 3, reverse=True)))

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
    print(f"  {name:14s} {len(g):3d} pts {L/1000:6.2f} km")
for i in range(1, len(parts)):
    a = parts[i - 1][1][-1]
    b = parts[i][1][0]
    d = hav(a, b)
    flag = "  <- 接缝>150m" if d > 150 else ""
    print(f"  接缝 {parts[i-1][0]} -> {parts[i][0]}: {d:.0f}m{flag}")

# ── 写 GPX ──────────────────────────────────────────────────────────────
out_path = os.path.join(ROOT, "data/raw/expo_ring_v1.gpx")
with open(out_path, "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
    f.write('<gpx version="1.1" creator="roadbook-expo-v1">\n')
    f.write("  <trk><name>世博水环 v1（白莲泾-川杨河-小黄浦）</name><trkseg>\n")
    for la, lo in line:
        f.write(f'    <trkpt lat="{la:.6f}" lon="{lo:.6f}"></trkpt>\n')
    f.write("  </trkseg></trk>\n</gpx>\n")
print(f"\n输出: {out_path}")
