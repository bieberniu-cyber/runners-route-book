#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""recalc_huamu.py — 花木 v10 里程独立复算（不依赖 build 脚本的中间量）"""
import json
import math
import xml.etree.ElementTree as ET

def hav(a, b):
    R = 6371000.0
    la1, lo1, la2, lo2 = map(math.radians, [a[0], a[1], b[0], b[1]])
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))

t = ET.parse('data/raw/huamu_ring_v10.gpx')
pts = [(float(p.get('lat')), float(p.get('lon'))) for p in t.iter('trkpt')]
total = sum(hav(pts[i], pts[i + 1]) for i in range(len(pts) - 1))
print(f"GPX {len(pts)} 点，逐点 haversine 总长 = {total/1000:.3f} km")

# 按 config 段的节点边界切分复算
cfg = json.load(open('config/huamu_ring.json', encoding='utf-8'))
nodes = cfg['nodes']
# 每段终点节点坐标
segs_info = cfg['segments']
print(f"\n{'段':<4}{'水系/道路':<44}{'km':>7}")
acc = 0.0
# 用节点坐标在 GPX 上找最近点索引作分段边界
node_idx = []
for n in nodes:
    loc = (n['location'][0], n['location'][1])
    best = min(range(len(pts)), key=lambda i: hav(pts[i], loc))
    node_idx.append(best)
# 闭环：最后一段回到起点
bounds = node_idx + [len(pts) - 1]
# 修正：节点顺序即轨迹顺序（环）
order = node_idx + [0]
seg_total = 0.0
for i in range(len(nodes)):
    a = node_idx[i]
    b = node_idx[i + 1] if i + 1 < len(nodes) else node_idx[0]
    if b <= a:
        b = b + len(pts)
    seg_pts = []
    for k in range(a, b + 1):
        seg_pts.append(pts[k % len(pts)])
    L = sum(hav(seg_pts[j], seg_pts[j + 1]) for j in range(len(seg_pts) - 1))
    seg_total += L
    w = segs_info[i]['waterway'][:42]
    print(f"S{i+1:<3}{w:<44}{L/1000:7.2f}")
print(f"{'合计':<48}{seg_total/1000:7.2f}")
print(f"\n河道段小计（S1-S7）与陆上段小计（S8-S11）:")
river = sum(1 for _ in ())
river_km = 0.0
land_km = 0.0
for i in range(len(nodes)):
    a = node_idx[i]
    b = node_idx[i + 1] if i + 1 < len(nodes) else node_idx[0]
    if b <= a:
        b = b + len(pts)
    L = 0.0
    for k in range(a, b):
        L += hav(pts[k % len(pts)], pts[(k + 1) % len(pts)])
    if i < 7:
        river_km += L
    else:
        land_km += L
print(f"  河道（S1-S7）: {river_km/1000:.2f}km   陆上（S8-S11）: {land_km/1000:.2f}km")
