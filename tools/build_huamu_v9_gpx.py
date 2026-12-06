#!/usr/bin/env python3
"""build_huamu_v9_gpx.py — 花木水环 v9 GPX 组装（北边界：锦绣路 + 张家浜东段）

用户反馈（2026-10-16 14:14）："乱搞，走锦绣路，然后走张家浜东段"
—— v8 北边界走花木路慢行道不对，改走：
  咸塘浜·花木路口 → 上海绿道（官方 footway，w769608417/w621922948/w769608411）
  → 锦绣路（secondary，北向）→ 柳衫路 → 张家浜东段（w11308858）
  → 张家浜·三八河口闭环

几何源：
  - 河网：pudong_waterways_all.json（三八河/川杨河/白莲泾支河/王家浜/咸塘浜）
  - 张家浜东段：jinxiu_ways.json（w11308858）
  - 锦绣路：jinxiu_ways.json（secondary 多 way 拼接）
  - 上海绿道/柳衫路：xtb_jinxiu.json + huamu_connect.json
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
        "data/raw/huamu_connect.json"]
ways = {}
for rel in SRCS:
    d = json.load(open(os.path.join(ROOT, rel), encoding="utf-8"))
    for e in d.get("elements", []):
        if e.get("type") == "way" and e.get("geometry"):
            ways[e["id"]] = [pt(p) for p in e["geometry"]]


def sub(way_id, i0, i1, reverse=False):
    g = ways[way_id][i0:i1 + 1]
    return list(reversed(g)) if reverse else g


def cat(*segs):
    out = []
    for g in segs:
        out.extend(g if not out else g[1:])
    return out


# ── 环段装配（顺时针，从张家浜·三八河口起）─────────────────────────────
parts = []

# ① 三八河·北段
s1 = sub(34748158, 0, len(ways[34748158]) - 1)
s2 = sub(14611091, 0, len(ways[14611091]) - 1)
s3 = sub(14611083, 0, len(ways[14611083]) - 1)
parts.append(("三八河·北段", cat(s1, s2, s3)))
# ② 三八河·南段
s4 = sub(422771398, 0, len(ways[422771398]) - 1)
s5 = sub(334684158, 0, len(ways[334684158]) - 1)
parts.append(("三八河·南段", cat(s4, s5)))
# ③ 川杨河
parts.append(("川杨河", sub(869135480, 12, 16, reverse=True)))
# ④ 无名河 w42967124
parts.append(("无名河·西南", sub(42967124, 0, len(ways[42967124]) - 1)))
# ⑤ 白莲泾支河 w995446938[0:18]
parts.append(("白莲泾支河", sub(995446938, 0, 18)))
# ⑥ 王家浜 w12969422[0:31]
parts.append(("王家浜", sub(12969422, 0, 31)))
# ⑦ 咸塘浜 w11940402[0:28]
parts.append(("咸塘浜", sub(11940402, 0, 28)))
# ⑧ 上海绿道（花木路口→锦绣路南段）：w769608417 + w621922948 + w769608411
g1 = sub(769608417, 0, len(ways[769608417]) - 1)   # (31.2133,121.5419)->(31.2141,121.5394)
g2 = sub(621922948, 0, len(ways[621922948]) - 1)   # (31.2141,121.5394)->(31.2165,121.5388)
g3 = sub(769608411, 0, len(ways[769608411]) - 1)   # (31.2165,121.5388)->(31.2177,121.5397)
parts.append(("上海绿道·入锦绣路", cat(g1, g2, g3)))
# ⑨ 锦绣路（北向，多 way 拼接）：(31.2177,121.5397) -> (31.2275,121.5622)
jx = cat(
    sub(1066735042, 0, 1, reverse=True),   # (31.2178,121.5394)->(31.2181,121.5398)
    sub(1066735041, 0, 3, reverse=True),   # ->(31.2190,121.5407)
    sub(1336867581, 0, 2, reverse=True),   # ->(31.2195,121.5413)
    sub(1336867588, 0, 1, reverse=True),   # ->(31.2198,121.5418)
    sub(160163169, 0, 1),                  # ->(31.2199,121.5423)
    sub(160163187, 0, 4),                  # ->(31.2210,121.5443)
    sub(1322066945, 0, 4),                 # ->(31.2219,121.5473)
    sub(1103350238, 0, 6),                 # ->(31.2247,121.5553)
    sub(967960913, 0, 2),                  # ->(31.2249,121.5560)
    sub(967960909, 0, 3),                  # ->(31.2275,121.5622)
)
parts.append(("锦绣路·北向", jx))
# ⑩ 柳衫路 w13035038（主段 351m）：(31.2275,121.5622) -> (31.2244,121.5629)
#    注：huamu_connect.json 中柳杉路为三段——w13035038(351m 主段)+w178936213/w178936215(各60m 微段)，
#    必须用主段，误用 60m 微段会产生 351m 假接缝（2026-10-16 教训）
parts.append(("柳衫路", sub(13035038, 0, len(ways[13035038]) - 1)))
# ⑪ 张家浜东段 w11308858[3:6]：(31.2235,121.5619) -> (31.2268,121.5679) 三八河口
parts.append(("张家浜东段", sub(11308858, 3, 6)))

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

# 闭环
if hav(ring[-1], ring[0]) > 1.0:
    ring.append(ring[0])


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


def densify(pts, max_step=120.0):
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
    print(f"  {name:18s} {len(g):3d} pts {L/1000:6.2f} km")
for i in range(1, len(parts)):
    a = parts[i - 1][1][-1]
    b = parts[i][1][0]
    d = hav(a, b)
    flag = "  <- 接缝>150m" if d > 150 else ""
    print(f"  接缝 {parts[i-1][0]} -> {parts[i][0]}: {d:.0f}m{flag}")
d_close = hav(parts[-1][1][-1], parts[0][1][0])
print(f"  闭环接缝 {parts[-1][0]} -> 起点: {d_close:.0f}m")

# ── 写 GPX ──────────────────────────────────────────────────────────────
out_path = os.path.join(ROOT, "data/raw/huamu_ring_v9.gpx")
with open(out_path, "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
    f.write('<gpx version="1.1" creator="roadbook-huamu-v9">\n')
    f.write("  <trk><name>花木水环 v9（北边界：锦绣路+张家浜东段）</name><trkseg>\n")
    for la, lo in ring:
        f.write(f'    <trkpt lat="{la:.6f}" lon="{lo:.6f}"></trkpt>\n')
    f.write("  </trkseg></trk>\n</gpx>\n")
print(f"\n输出: {out_path}")
