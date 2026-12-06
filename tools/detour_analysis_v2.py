#!/usr/bin/env python3
"""detour_analysis_v2.py — 量化「羽山路·洋泾港(河边) → 张杨路桥」段的绕路差额

背景（2026-10-14 重构）：
- 删除内陆交口节点（羽山路上、距河心 121m），新增河边节点「羽山路·洋泾港」(31.2406,121.5537)
- 新段结构：羽山路·洋泾港(≈5.79km) → 张杨路·洋泾港桥(≈6.72km)
- GPS 轨迹在该段先向内陆羽山路 spur 121m，再锯齿绕行回河边，需按沿河直连预估扣减

方法（同 v1，OSM 河心线投影法）：
1. 拼接 OSM 洋泾港中心线（way B 3点 + way D 15点，首尾相接于 (31.240585,121.553612)）
2. 两端节点投影到河心线：垂距=spur，投影点间弧长=沿河距离
3. 直连 = spur(羽山) + 弧长 + spur(桥)；差额 = GPS段长 − 直连
4. 输出几何 spliced 点列供段几何沿河直连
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

# ── 新结构端点 ────────────────────────────────────────────────
# 羽山路锚点取 (31.24058,121.55396)：轨迹外出腿在过河点的停留点（idx≈1452-1466, km5.790），
# 与返回腿(km6.07, 距此约16m)拉开距离，确保管线吸附落到外出腿，
# 使「羽山路→张杨路桥」一段完整包含内陆绕路（5.79→6.33 锯齿）
N_START = ("羽山路·洋泾港（河边）", 31.24058, 121.55396)
N_END = ("张杨路·洋泾港桥", 31.2425, 121.5501)

pts, _, _ = load_points(GPX)
cum = [0.0]
for i in range(1, len(pts)):
    cum.append(cum[-1] + haversine(pts[i - 1]["lat"], pts[i - 1]["lon"],
                                   pts[i]["lat"], pts[i]["lon"]))


def snap(lat, lon):
    best_i, best_d = None, 1e18
    for i, p in enumerate(pts):
        d = haversine(lat, lon, p["lat"], p["lon"])
        if d < best_d:
            best_d, best_i = d, i
    return best_i, cum[best_i] / 1000, best_d


i_s, km_s, d_s = snap(*N_START[1:])
i_e, km_e, d_e = snap(*N_END[1:])
gps_len = (cum[i_e] - cum[i_s])
print(f"{N_START[0]}: snapKm={km_s:.3f}  吸附偏差 {d_s:.1f}m  轨迹序号 {i_s}")
print(f"{N_END[0]}:   snapKm={km_e:.3f}  吸附偏差 {d_e:.1f}m  轨迹序号 {i_e}")
print(f"GPS 实测段长: {gps_len:.1f} m")

# ── 河心线：way B 3点 + way D 15点 ────────────────────────────
wdoc = json.load(open(WATER, encoding="utf-8"))
chain = []
for w in wdoc["elements"]:
    g = [(p["lat"], p["lon"]) for p in w.get("geometry", [])]
    if len(g) == 3 and abs(g[0][0] - 31.239257) < 1e-4:
        chain.extend(g)
    if len(g) == 15 and abs(g[0][0] - 31.240585) < 1e-4 and abs(g[0][1] - 121.553612) < 1e-4:
        chain.extend(g[1:])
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


arc_s, perp_s, p_s = project_to_chain(N_START[1], N_START[2])
arc_e, perp_e, p_e = project_to_chain(N_END[1], N_END[2])
river_arc = arc_e - arc_s
print(f"\n羽山路投影:   弧长位 {arc_s:.1f}m  垂距 {perp_s:.1f}m  → ({p_s[0]:.6f}, {p_s[1]:.6f})")
print(f"张杨路桥投影: 弧长位 {arc_e:.1f}m  垂距 {perp_e:.1f}m  → ({p_e[0]:.6f}, {p_e[1]:.6f})")
print(f"河心线弧长（投影点间）: {river_arc:.1f} m")

direct = perp_s + river_arc + perp_e
print(f"\n沿河直连 = 羽山 Spur {perp_s:.1f} + 河心弧长 {river_arc:.1f} + 桥 Spur {perp_e:.1f} = {direct:.1f} m")
extra = gps_len - direct
print(f"GPS 实测 {gps_len:.1f} m → 预估绕路差额 {extra:.1f} m（{extra/gps_len*100:.1f}%），建议扣减 {extra:.0f} m")
print(f"修正后段长: {direct:.0f} m")

# ── 生成 spliced 几何点列 ──────────────────────────────────────
start_pt = (N_START[1], N_START[2])
end_pt = (N_END[1], N_END[2])
sel = []
arc_acc = 0.0
for i in range(len(chain) - 1):
    a, b = chain[i], chain[i + 1]
    if arc_s - 1 <= arc_acc <= arc_e + 1:
        if not sel or sel[-1] != a:
            sel.append(a)
    arc_acc += haversine(a[0], a[1], b[0], b[1])
if not sel or sel[-1] != chain[-1]:
    sel.append(chain[-1])

override = [start_pt, p_s] + sel + [p_e, end_pt]
print(f"\n几何 spliced 点列（{len(override)} 点，[lon,lat] GeoJSON 序）:")
for la, lo in override:
    print(f"        [{lo:.6f}, {la:.6f}],")

glen = sum(haversine(override[i][0], override[i][1], override[i + 1][0], override[i + 1][1])
           for i in range(len(override) - 1))
print(f"\nspliced 几何长度: {glen:.1f} m（应 ≈ 沿河直连 {direct:.1f} m）")
