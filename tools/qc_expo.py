#!/usr/bin/env python3
"""qc_expo.py — 世博水环种子全面质检"""
import json
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def hav(a, b):
    R = 6371000.0
    la1, lo1, la2, lo2 = map(math.radians, [a[0], a[1], b[0], b[1]])
    h = (math.sin((la2 - la1) / 2) ** 2
         + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2)
    return 2 * R * math.asin(math.sqrt(h))


def in_poly(pt, poly):
    x, y = pt[1], pt[0]
    n = len(poly); inside = False; j = n - 1
    for i in range(n):
        xi, yi = poly[i][1], poly[i][0]
        xj, yj = poly[j][1], poly[j][0]
        if ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside


# 黄浦江水面多边形
hp = []
try:
    d = json.load(open(os.path.join(ROOT, "data/raw/hp_water.json"), encoding="utf-8"))
    for e in d.get("elements", []):
        if e["type"] == "way" and e.get("geometry"):
            g = [(p["lat"], p["lon"]) for p in e["geometry"]]
            if len(g) > 50:  # 只要黄浦江大水面（排除小池塘）
                hp.append(g)
except FileNotFoundError:
    print("(无 hp_water.json，跳过江面判定)")

src = open(os.path.join(ROOT, "miniprogram/data/route-expo_ring.js"), encoding="utf-8").read()
seed = json.loads(src[src.index("=") + 1:].strip().rstrip(";"))

print("=== 基本信息 ===")
print("路线:", seed["route"]["name"])
print("总长:", seed["route"].get("totalKm"), "km | isLoop:", seed["route"].get("isLoop"))
print("节点:", len(seed["nodes"]), "段:", len(seed["segments"]), "POI:", len(seed.get("pois", [])))

print("\n=== 段清单 ===")
for s in seed["segments"]:
    g = s["geometry"]["coordinates"]
    a, b = g[0], g[-1]
    print(f"  seq{s['seq']:2d} {s['_id']:14s} {s.get('waterway','')[:34]:36s} "
          f"{s['lengthKm']:6.2f}km ({a[1]:.4f},{a[0]:.4f})->({b[1]:.4f},{b[0]:.4f})")

print("\n=== 节点清单 ===")
for n in seed["nodes"]:
    loc = n["location"]
    print(f"  {n['_id']:22s} {n['name'][:20]:22s} snapKm={n.get('snapKm',0):6.2f} "
          f"({loc['lat']:.4f},{loc['lon']:.4f})")

# 几何质检
pts = []
for s in seed["segments"]:
    for c in s["geometry"]["coordinates"]:
        pts.append((c[1], c[0]))
print(f"\n=== 几何质检（{len(pts)} 点）===")
maxJ = 0; n3 = 0; worst = None
for i in range(1, len(pts)):
    d = hav(pts[i - 1], pts[i])
    if d > maxJ:
        maxJ = d; worst = (pts[i - 1], pts[i])
    if d > 300:
        n3 += 1
print(f"最大点间距: {maxJ:.0f}m  >300m 跳点: {n3}")
if worst and maxJ > 200:
    print(f"  最严重: ({worst[0][0]:.4f},{worst[0][1]:.4f}) -> ({worst[1][0]:.4f},{worst[1][1]:.4f})")

# 尖刺
spurs = []
for i in range(1, len(pts) - 1):
    if hav(pts[i - 1], pts[i + 1]) < 80 and hav(pts[i - 1], pts[i]) + hav(pts[i], pts[i + 1]) > 150:
        spurs.append(i)
print(f"往返尖刺: {len(spurs)} 处")

# 江面
if hp:
    bad = [(s["_id"], (c[1], c[0])) for s in seed["segments"]
           for c in s["geometry"]["coordinates"]
           if any(in_poly((c[1], c[0]), p) for p in hp)]
    print(f"\n=== 黄浦江江面内点: {len(bad)} ===")
    for sid, p in bad[:8]:
        print(f"  {sid} ({p[0]:.5f},{p[1]:.5f})")
    nb = [(n["name"], n["location"]) for n in seed["nodes"]
          if any(in_poly((n["location"]["lat"], n["location"]["lon"]), p) for p in hp)]
    print(f"江面内节点: {len(nb)}")
    for nm, l in nb:
        print(f"  {nm} ({l['lat']:.5f},{l['lon']:.5f})")

# POI 引用
nids = {n["_id"] for n in seed["nodes"]}
badpoi = [p["id"] for p in seed.get("pois", []) if p.get("nodeFrom") not in nids]
print(f"\n=== POI 引用无效: {len(badpoi)} {badpoi if badpoi else ''} ===")
for p in seed.get("pois", []):
    print(f"  {p['id']:24s} nodeFrom={p.get('nodeFrom'):20s} themes={p.get('themes')}")
