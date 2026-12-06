#!/usr/bin/env python3
"""build_expo_v2_gpx.py — 世博水环 v2 GPX 组装（起点上岸 + 命名准确）

v1 的问题（用户 2026-10-17 反馈"交付的什么玩意，仔细读图"）：
  ① 起点"白莲泾·黄浦江口"用 w42967047[72] 入江口端点——经黄浦江水面多边形
     射线法判定在江面内（同南浦 v8/v9 修过的问题）；
  ② 段名误导：s05 的 w42967124 被标为"川杨河"实际是无名河；川杨河并非
     世博水环官方 6 河之一（川杨河属花木/张江水环）；
  ③ 官方 6 河中三林塘港 OSM 虽有名（w141889594+w42967346），但与主线之间
     隔着"人民江"（OSM 无名缺采）无法连续入线。

v2 修正：
  - 起点退到岸上 w42967047[70] (31.19653,121.49738)，加 204m 上岸过渡接
    东岸滨江步道 s15[10] (31.19837,121.49713)（与南浦 v8 同点位，两环在滨江衔接）
  - 段名按实际 OSM way 身份重标，无名河段显式标"（官方大寨河疑在此域，待勘校）"
  - 小黄浦维持 w42967153 全程（官方实施段华夏西路-前滩大道=其中南段）
  - 三林塘港/大寨河/北界河/人民江的缺口在 config officialLengthNote 中显式说明

几何源：OSM pudong_waterways_all.json + sanlin_ways.json way 中心线（WGS-84）。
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
for rel in ["data/raw/pudong_waterways_all.json", "data/raw/sanlin_ways.json"]:
    d = json.load(open(os.path.join(ROOT, rel), encoding="utf-8"))
    for e in d.get("elements", []):
        if e.get("type") == "way" and e.get("geometry"):
            ways[e["id"]] = [pt(p) for p in e["geometry"]]


def sub(way_id, i0, i1, reverse=False):
    g = ways[way_id][i0:i1 + 1]
    return list(reversed(g)) if reverse else g


# ── 装配（线性，从滨江·白莲泾口步道起）────────────────────────────────
parts = []

# ① 上岸过渡（204m）：滨江步道 s15[10] -> 白莲泾岸上点 w42967047[70]
#    同南浦 v8 口径：消灭江面内的入江口端点
parts.append(("上岸过渡", [(31.19837, 121.49713), (31.19653, 121.49738)]))
# ② 白莲泾干流（w42967047[0:70] 反）：岸上点 -> 白莲泾中段
parts.append(("白莲泾·下段", sub(42967047, 35, 70, reverse=True)))
# ③ 白莲泾干流续（w42967047[0:35] 反）：中段 -> 东北口
parts.append(("白莲泾·上段", sub(42967047, 0, 35, reverse=True)))
# ④ 白莲泾支河（w995446938 反两段）：东北口 -> 西南河网·东口
parts.append(("白莲泾支河·下", sub(995446938, 31, 43, reverse=True)))
parts.append(("白莲泾支河·上", sub(995446938, 0, 31, reverse=True)))
# ⑤ 无名河 w42967124 反：西南河网·东口 -> 川杨河×小黄浦
#    （官方大寨河/白莲泾实施段疑在此域，OSM 未采实名，标待勘校）
parts.append(("无名河·大寨河疑域", sub(42967124, 0, 12, reverse=True)))
# ⑥ 小黄浦（w42967153 反三段）：川杨河×小黄浦 -> 小黄浦南口（前滩）
parts.append(("小黄浦·上段", sub(42967153, 9, 19, reverse=True)))
parts.append(("小黄浦·中段", sub(42967153, 3, 9, reverse=True)))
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
    print(f"  {name:16s} {len(g):3d} pts {L/1000:6.2f} km")
for i in range(1, len(parts)):
    a = parts[i - 1][1][-1]
    b = parts[i][1][0]
    d = hav(a, b)
    flag = "  <- 接缝>150m" if d > 150 else ""
    print(f"  接缝 {parts[i-1][0]} -> {parts[i][0]}: {d:.0f}m{flag}")

# ── 写 GPX ──────────────────────────────────────────────────────────────
out_path = os.path.join(ROOT, "data/raw/expo_ring_v2.gpx")
with open(out_path, "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
    f.write('<gpx version="1.1" creator="roadbook-expo-v2">\n')
    f.write("  <trk><name>世博水环 v2（白莲泾-小黄浦主线·起点上岸）</name><trkseg>\n")
    for la, lo in line:
        f.write(f'    <trkpt lat="{la:.6f}" lon="{lo:.6f}"></trkpt>\n')
    f.write("  </trkseg></trk>\n</gpx>\n")
print(f"\n输出: {out_path}")
