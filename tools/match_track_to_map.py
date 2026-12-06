"""match_track_to_map.py — 把 GPX 轨迹与 OSM 地理要素（水路/地标）匹配。

用途（项目「跑者路书」数据生产线第③步的离线预演）：
  1. 逐点计算轨迹到各命名水路（张家浜/洋泾港/三八河/黄浦江…）的距离；
  2. 按 100m 栅格统计轨迹每段贴哪条水系，输出「轨迹-水系」剖面；
  3. 计算每个地标 POI 到轨迹的最近距离与对应里程，为节点定义/吸附提供依据。

用法：
  python match_track_to_map.py <track.gpx> <overpass.json> [--water-tol 80] [--stride 4]

依赖 tools/gpx_inspect.py 的 load_points。
"""

import argparse
import json
import math
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0].rsplit("\\", 1)[0])
from tools.gpx_inspect import load_points  # noqa: E402

LAT0 = 31.235  # 局部等距投影参考点（区域中心附近）
LON0 = 121.530
M_PER_DEG_LAT = 111320.0
M_PER_DEG_LON = 111320.0 * math.cos(math.radians(LAT0))


def to_xy(lat, lon):
    return ((lon - LON0) * M_PER_DEG_LON, (lat - LAT0) * M_PER_DEG_LAT)


def dist_point_seg(px, py, ax, ay, bx, by):
    """点 (px,py) 到线段 (ax,ay)-(bx,by) 的距离（米）。"""
    dx, dy = bx - ax, by - ay
    if dx == 0 and dy == 0:
        return math.hypot(px - ax, py - ay)
    t = ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)
    t = max(0.0, min(1.0, t))
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy))


def load_overpass(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    waterways = []  # (name, [(lat, lon), ...])
    pois = []       # (name, lat, lon)
    for el in data.get("elements", []):
        tags = el.get("tags", {})
        name = tags.get("name", "")
        if el["type"] == "way" and "geometry" in el:
            geom = [(p["lat"], p["lon"]) for p in el["geometry"]]
            if len(geom) >= 2:
                wtype = tags.get("waterway", "?")
                label = f"{name}({wtype})" if wtype in ("river", "canal", "stream") else name
                waterways.append((label, geom))
        else:
            lat = el.get("lat") or el.get("center", {}).get("lat")
            lon = el.get("lon") or el.get("center", {}).get("lon")
            if lat and lon and name:
                pois.append((name, lat, lon))
    return waterways, pois


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("gpx")
    ap.add_argument("overpass")
    ap.add_argument("--water-tol", type=float, default=80.0, help="轨迹点判定贴水系的距离阈值（米）")
    ap.add_argument("--stride", type=int, default=4, help="轨迹点抽样步长")
    args = ap.parse_args()

    pts, _, _ = load_points(args.gpx)
    waterways, pois = load_overpass(args.overpass)
    print(f"轨迹点 {len(pts)} 个；OSM 命名水路 {len(waterways)} 条；地标 POI {len(pois)} 个")

    # 水路预投影
    wy = []
    for name, geom in waterways:
        pts_xy = [to_xy(la, lo) for la, lo in geom]
        xs = [p[0] for p in pts_xy]
        ys = [p[1] for p in pts_xy]
        wy.append((name, pts_xy, min(xs), max(xs), min(ys), max(ys)))

    # 累计里程
    from tools.gpx_inspect import haversine
    cum = [0.0]
    for i in range(1, len(pts)):
        cum.append(cum[-1] + haversine(pts[i - 1]["lat"], pts[i - 1]["lon"], pts[i]["lat"], pts[i]["lon"]))

    # 逐点匹配水系
    samples = list(range(0, len(pts), args.stride))
    if samples[-1] != len(pts) - 1:
        samples.append(len(pts) - 1)
    assign = {}  # idx -> (name, dist)
    for i in samples:
        px, py = to_xy(pts[i]["lat"], pts[i]["lon"])
        best = (None, 1e18)
        for name, pts_xy, x0, x1, y0, y1 in wy:
            if px < x0 - 200 or px > x1 + 200 or py < y0 - 200 or py > y1 + 200:
                continue
            for j in range(len(pts_xy) - 1):
                d = dist_point_seg(px, py, *pts_xy[j], *pts_xy[j + 1])
                if d < best[1]:
                    best = (name, d)
                    if d < 25:
                        break
            if best[1] < 25:
                break
        if best[0] is not None and best[1] <= args.water_tol:
            assign[i] = best

    # 按 100m 栅格聚合主导水系
    bins = {}
    for i, (name, d) in assign.items():
        b = int(cum[i] // 100)
        cur = bins.setdefault(b, {})
        cur[name] = cur.get(name, 0) + 1
    print("\n=== 轨迹-水系剖面（每格 100m，仅列占比≥40% 的水系）===")
    runs = []
    cur_name, cur_start = None, None
    for b in sorted(bins):
        counts = bins[b]
        total = sum(counts.values())
        dom = max(counts, key=counts.get)
        if counts[dom] / total < 0.4:
            dom = "(混杂/无)"
        if dom != cur_name:
            if cur_name is not None:
                runs.append((cur_name, cur_start, b))
            cur_name, cur_start = dom, b
    if cur_name is not None:
        runs.append((cur_name, cur_start, max(bins) + 1))
    for name, b0, b1 in runs:
        print(f"  {cum[b0 * args.stride] / 1000:6.2f}km ~ {cum[min(b1 * args.stride, len(pts) - 1)] / 1000:6.2f}km  {name}")

    # 未贴水的里程占比
    wet = sum(1 for i in samples if i in assign)
    print(f"\n贴水系（<{args.water_tol:.0f}m）采样点占比: {wet}/{len(samples)} = {wet / len(samples) * 100:.0f}%")

    # POI 到轨迹
    print("\n=== 地标 POI → 轨迹最近点 ===")
    poi_xy = [(n, *to_xy(la, lo)) for n, la, lo in pois]
    results = []
    for name, px, py in poi_xy:
        best = (1e18, 0)
        for i in samples:
            tx, ty = to_xy(pts[i]["lat"], pts[i]["lon"])
            d = math.hypot(px - tx, py - ty)
            if d < best[0]:
                best = (d, cum[i] / 1000)
        results.append((best[0], name, best[1]))
    results.sort()
    for d, name, km in results:
        flag = " ★可作节点" if d <= 150 else ""
        print(f"  {name:20s} 距轨迹 {d:6.0f}m  最近里程 {km:6.2f}km{flag}")


if __name__ == "__main__":
    main()
