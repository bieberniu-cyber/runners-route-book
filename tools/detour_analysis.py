#!/usr/bin/env python3
"""detour_analysis.py — 量化交口→张杨路桥段的绕路差额（泾羽园删除决策依据）

方法：
1. 拼接 OSM 洋泾港中心线（way B 尾段 + way D 全段，首尾相接于 (31.240585,121.553612)）
2. 交口节点 (31.2411,121.5549) 与张杨路桥节点 (31.2425,121.5501) 投影到河心线
3. 沿河直连距离 = 交口节点→其投影点的垂距(spur) + 投影点间河心线弧长
4. 绕路差额 = GPS 实测段长 − 沿河直连距离
5. 生成几何 spliced 点列（GPS 端点 + spur + 河心线采样），供段几何沿河直连
"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gpx_inspect import load_points, haversine

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GPX = os.path.join(ROOT, "data", "raw", "20261007_ljz_ride_21km.gpx")
WATER = os.path.join(ROOT, "data", "raw", "overpass_waterways.json")
NODES = os.path.join(ROOT, "data", "processed", "nodes.json")

ndoc = json.load(open(NODES, encoding="utf-8"))
n_jk = next(n for n in ndoc["nodes"] if n["_id"] == "n_ljz_sanba_yangjing")
n_zyl = next(n for n in ndoc["nodes"] if n["_id"] == "n_ljz_zhangyanglu")
print(f"交口节点:     snapKm={n_jk['snapKm']}  loc=({n_jk['location']['lat']}, {n_jk['location']['lon']})")
print(f"张杨路桥节点: snapKm={n_zyl['snapKm']}  loc=({n_zyl['location']['lat']}, {n_zyl['location']['lon']})")
gps_len = (n_zyl["snapKm"] - n_jk["snapKm"]) * 1000
print(f"GPS 实测段长: {gps_len:.1f} m")

# ── 河心线：way B 尾段 + way D（从 (31.240057,121.554353) 到 (31.242509,121.549900)）──
wdoc = json.load(open(WATER, encoding="utf-8"))
chain = []  # [(lat,lon), ...] 沿线心行进方向
for w in wdoc["elements"]:
    g = [(p["lat"], p["lon"]) for p in w.get("geometry", [])]
    # way B: 3 点 (31.239257,121.555248)→(31.240585,121.553612)
    if len(g) == 3 and abs(g[0][0] - 31.239257) < 1e-4:
        chain.extend(g)
    # way D: 15 点 (31.240585,121.553612)→(31.242509,121.549900)
    if len(g) == 15 and abs(g[0][0] - 31.240585) < 1e-4 and abs(g[0][1] - 121.553612) < 1e-4:
        chain.extend(g[1:])  # 去掉与 way B 重复的首点
print(f"\n河心线拼接: {len(chain)} 点  ({chain[0]} → {chain[-1]})")

KX, KY = 95163.0, 110540.0


def project_to_chain(lat, lon):
    """返回 (沿链累计弧长m, 垂距m, 投影点(lat,lon))"""
    best = None
    arc = 0.0
    for i in range(len(chain) - 1):
        a, b = chain[i], chain[i + 1]
        ax, ay = a[1] * KX, a[0] * KY
        bx, by = b[1] * KX, b[0] * KY
        px, py = lon * KX, lat * KY
        dx, dy = bx - ax, by - ay
        seg = math.hypot(dx, dy)
        t = 0.0 if seg == 0 else max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / (seg * seg)))
        qx, qy = ax + t * dx, ay + t * dy
        d = math.hypot(px - qx, py - qy)
        cand = (arc + t * seg, d, (qy / KY, qx / KX))
        if best is None or d < best[1]:
            best = cand
        arc += seg
    return best


arc_jk, perp_jk, p_jk = project_to_chain(n_jk["location"]["lat"], n_jk["location"]["lon"])
arc_zyl, perp_zyl, p_zyl = project_to_chain(n_zyl["location"]["lat"], n_zyl["location"]["lon"])
river_arc = arc_zyl - arc_jk
print(f"\n交口投影:     弧长位 {arc_jk:.1f}m  垂距 {perp_jk:.1f}m  → ({p_jk[0]:.6f}, {p_jk[1]:.6f})")
print(f"张杨路桥投影: 弧长位 {arc_zyl:.1f}m  垂距 {perp_zyl:.1f}m  → ({p_zyl[0]:.6f}, {p_zyl[1]:.6f})")
print(f"河心线弧长（投影点间）: {river_arc:.1f} m")

direct = perp_jk + river_arc + perp_zyl
print(f"\n沿河直连距离 = 交口 Spur {perp_jk:.1f} + 河心弧长 {river_arc:.1f} + 桥 Spur {perp_zyl:.1f} = {direct:.1f} m")
extra = gps_len - direct
print(f"GPS 实测 {gps_len:.1f} m → 预估绕路差额 {extra:.1f} m（{extra/gps_len*100:.1f}%），建议扣减 {extra:.0f} m")
print(f"修正后段长: {direct:.0f} m；路线总计 21.402 − {extra/1000:.3f} = {21.402 - extra/1000:.3f} km")
print(f"修正后水环段: 12.85 − {extra/1000:.3f} = {12.85 - extra/1000:.3f} km（官方 12.5km，{(12.85 - extra/1000 - 12.5) / 12.5 * 100:+.1f}%）")

# ── 生成 spliced 几何点列 ──────────────────────────────────────────
start_pt = (n_jk["location"]["lat"], n_jk["location"]["lon"])
end_pt = (n_zyl["location"]["lat"], n_zyl["location"]["lon"])
sel = []
arc_acc = 0.0
for i in range(len(chain) - 1):
    a, b = chain[i], chain[i + 1]
    if arc_jk - 1 <= arc_acc <= arc_zyl + 1:
        if not sel or sel[-1] != a:
            sel.append(a)
    arc_acc += haversine(a[0], a[1], b[0], b[1])
if not sel or sel[-1] != chain[-1]:
    sel.append(chain[-1])

override = [start_pt, p_jk] + sel + [p_zyl, end_pt]
print(f"\n几何 spliced 点列（{len(override)} 点，[lon,lat] GeoJSON 序）:")
for la, lo in override:
    print(f"  [{lo:.6f}, {la:.6f}],")

glen = sum(haversine(override[i][0], override[i][1], override[i + 1][0], override[i + 1][1])
           for i in range(len(override) - 1))
print(f"\nspliced 几何长度: {glen:.1f} m（应 ≈ 沿河直连 {direct:.1f} m）")
