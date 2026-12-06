#!/usr/bin/env python3
"""verify_new_nodes.py — 验证新增/修正节点锚点与实际轨迹的贴合度

候选锚点（来自 OSM 河道/道路交点 + Photon 反向编码，见会话总结）：
  泾羽园        (31.2406, 121.5537)  羽山路 x 洋泾港（Photon 精确确认）
  张杨路·洋泾港桥 (31.2425, 121.5501)
  博山路·洋泾港  (31.2447, 121.5478)
  民生路渡口     (31.2500, 121.5330)  Photon ferry_terminal
另：崮山路候选 (31.2396, 121.5548) 一并评估

输出每个锚点：最近轨迹点索引、里程、偏差；并检查单调性。
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gpx_inspect import load_points, haversine

GPX = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "..", "data", "raw", "20261007_ljz_ride_21km.gpx")

pts, _, _ = load_points(GPX)
cum = [0.0]
for i in range(1, len(pts)):
    cum.append(cum[-1] + haversine(pts[i - 1]["lat"], pts[i - 1]["lon"],
                                   pts[i]["lat"], pts[i]["lon"]))

CANDIDATES = [
    ("泾羽园（羽山路）",        (31.2406, 121.5537)),
    ("张杨路·洋泾港桥",          (31.2425, 121.5501)),
    ("博山路·洋泾港",            (31.2447, 121.5478)),
    ("民生路渡口",               (31.2500, 121.5330)),
    ("崮山路·洋泾港（备选）",     (31.2396, 121.5548)),
]

print(f"轨迹 {len(pts)} 点，总里程 {cum[-1]/1000:.3f} km\n")
print(f"{'锚点':<22}{'最近点里程':>10}{'偏差m':>8}   轨迹点坐标")
results = []
search_from = 0
for name, (la, lo) in CANDIDATES:
    best_i, best_d = None, 1e18
    for i in range(search_from, len(pts)):
        d = haversine(la, lo, pts[i]["lat"], pts[i]["lon"])
        if d < best_d:
            best_d, best_i = d, i
    km = cum[best_i] / 1000
    p = pts[best_i]
    print(f"{name:<22}{km:>9.3f}km{best_d:>7.1f}m   ({p['lat']:.6f}, {p['lon']:.6f})")
    results.append((name, best_i, km, best_d))
    search_from = best_i  # 单调推进，模拟管线 search_from 逻辑

# 检查相邻锚点的轨迹距离（防止两节点落在同一小段上间距过近）
print("\n相邻锚点轨迹间距：")
for i in range(1, len(results)):
    gap = results[i][2] - results[i - 1][2]
    flag = "  <-- 偏近（<300m），考虑取舍" if gap < 0.3 else ""
    print(f"  {results[i-1][0]} → {results[i][0]}: {gap*1000:.0f} m{flag}")

# 泾羽园锚点附近轨迹抖动明细（5.6-6.4km，验证绕路修正）
print("\n泾羽园附近轨迹-河岸关系（5.60-6.60km）：")
for i in range(len(pts)):
    km = cum[i] / 1000
    if 5.60 <= km <= 6.60:
        p = pts[i]
        print(f"  {km:6.3f}km  ({p['lat']:.6f}, {p['lon']:.6f})")
