#!/usr/bin/env python3
"""crossing_analysis.py — 枚举路线全线「道路交叉点」，对照现有节点找缺口

两类交叉点：
  A 道路×轨迹（平面相交）：路线与道路同高程交汇（滨江段街道口、过街等）
  B 道路×河道（且距轨迹<70m）：道路跨河桥梁，路线沿岸经过桥下/桥头
输出：按 snapKm 排序的交叉点清单 + 未被现有节点覆盖的候选新节点
"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gpx_inspect import load_points, haversine

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GPX = os.path.join(ROOT, "data", "raw", "20261007_ljz_ride_21km.gpx")
ROADS = os.path.join(ROOT, "data", "raw", "overpass_corridor_roads.json")
WATER = os.path.join(ROOT, "data", "raw", "overpass_waterways.json")
NODES = os.path.join(ROOT, "data", "processed", "nodes.json")

pts, _, _ = load_points(GPX)
cum = [0.0]
for i in range(1, len(pts)):
    cum.append(cum[-1] + haversine(pts[i - 1]["lat"], pts[i - 1]["lon"],
                                   pts[i]["lat"], pts[i]["lon"]))

KX, KY = 95163.0, 110540.0


def m(lat, lon):
    return (lon * KX, lat * KY)


def seg_intersect(p1, p2, p3, p4):
    """线段相交返回交点(米坐标)或 None"""
    x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4
    d = (x2 - x1) * (y4 - y3) - (y2 - y1) * (x4 - x3)
    if abs(d) < 1e-9:
        return None
    t = ((x3 - x1) * (y4 - y3) - (y3 - y1) * (x4 - x3)) / d
    u = ((x3 - x1) * (y2 - y1) - (y3 - y1) * (x2 - x1)) / d
    if -0.001 <= t <= 1.001 and -0.001 <= u <= 1.001:
        return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))
    return None


def snap_to_track(lat, lon):
    best_i, best_d = None, 1e18
    for i, p in enumerate(pts):
        d = haversine(lat, lon, p["lat"], p["lon"])
        if d < best_d:
            best_d, best_i = d, i
    return best_i, cum[best_i] / 1000, best_d


# ── 道路与河道几何 ────────────────────────────────────────────────
roads = json.load(open(ROADS, encoding="utf-8"))["elements"]
water = json.load(open(WATER, encoding="utf-8"))["elements"]
print(f"道路 {len(roads)} 条 / 水体 {len(water)} 条")

# 轨迹折线（米坐标）
track_xy = [m(p["lat"], p["lon"]) for p in pts]
# 水体折线集合
water_xy = []
for w in water:
    g = [m(p["lat"], p["lon"]) for p in w.get("geometry", [])]
    if len(g) >= 2:
        water_xy.append(g)

# ── A: 道路×轨迹 ─────────────────────────────────────────────────
crossings = []  # (kind, road_name, lat, lon, snap_km, dist_to_track)
for w in roads:
    name = w.get("tags", {}).get("name", "?")
    hwy = w.get("tags", {}).get("highway", "?")
    g = w.get("geometry", [])
    if len(g) < 2:
        continue
    rxy = [m(p["lat"], p["lon"]) for p in g]
    for i in range(len(rxy) - 1):
        for j in range(len(track_xy) - 1):
            x = seg_intersect(rxy[i], rxy[i + 1], track_xy[j], track_xy[j + 1])
            if x:
                lat, lon = x[1] / KY, x[0] / KX
                _, km, d = snap_to_track(lat, lon)
                crossings.append(("A", name, hwy, lat, lon, km, d))
                break  # 每条道路段只记一次

# ── B: 道路×水体（距轨迹 <70m）────────────────────────────────────
for w in roads:
    name = w.get("tags", {}).get("name", "?")
    hwy = w.get("tags", {}).get("highway", "?")
    g = w.get("geometry", [])
    if len(g) < 2:
        continue
    rxy = [m(p["lat"], p["lon"]) for p in g]
    for i in range(len(rxy) - 1):
        found = None
        for wy in water_xy:
            for j in range(len(wy) - 1):
                x = seg_intersect(rxy[i], rxy[i + 1], wy[j], wy[j + 1])
                if x:
                    found = x
                    break
            if found:
                break
        if found:
            lat, lon = found[1] / KY, found[0] / KX
            _, km, d = snap_to_track(lat, lon)
            if d < 70:
                crossings.append(("B", name, hwy, lat, lon, km, d))

# ── 去重（同一道路 150m 内只留一个）───────────────────────────────
crossings.sort(key=lambda c: (c[5], c[1]))
merged = []
for c in crossings:
    if merged and merged[-1][1] == c[1] and abs(merged[-1][5] - c[5]) < 0.15:
        continue
    merged.append(c)

ndoc = json.load(open(NODES, encoding="utf-8"))
node_kms = [(n["snapKm"], n["name"]) for n in ndoc["nodes"]]

print(f"\n原始交叉点 {len(crossings)} 个 → 去重后 {len(merged)} 个")
print(f"\n{'km':>7}  {'类型':<4}{'道路':<14}{'路级':<10}{'距轨迹':>6}  现有节点覆盖")
print("-" * 72)
rows = []
for kind, name, hwy, lat, lon, km, d in merged:
    cover = ""
    for nkm, nname in node_kms:
        if abs(nkm - km) < 0.25:
            cover = f"✓ {nname}"
            break
    flag = "" if cover else "  ← 缺口"
    print(f"{km:7.2f}  {kind:<4}{name:<14}{hwy:<10}{d:5.0f}m  {cover}{flag}")
    rows.append({"km": round(km, 3), "kind": kind, "road": name, "highway": hwy,
                 "lat": round(lat, 6), "lon": round(lon, 6), "distM": round(d, 1),
                 "covered": bool(cover), "coverBy": cover.replace("✓ ", "") if cover else ""})

with open(os.path.join(ROOT, "data", "processed", "crossings.json"), "w", encoding="utf-8") as f:
    json.dump(rows, f, ensure_ascii=False, indent=1)
print(f"\n已写出 data/processed/crossings.json（{len(rows)} 条，含坐标/标签/覆盖状态）")
