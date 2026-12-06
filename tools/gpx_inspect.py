#!/usr/bin/env python3
"""GPX 轨迹检查工具（跑者路书 · 数据生产线第一步）

用途：校验跑者导出的 GPX 文件质量，输出概要统计，供后续
「勘路 GPX → 自动分段 → 结构化数据」流水线使用。

用法：
    python tools/gpx_inspect.py <file.gpx> [--json]

输出：轨迹点数、起止时间、时长、总距离、平均/最高速度、
海拔概览、坐标范围、记录中断段、疑似飞点（GPS 漂移）。
"""
import argparse
import json
import math
import sys
import xml.etree.ElementTree as ET
from datetime import datetime


def haversine(lat1, lon1, lat2, lon2):
    R = 6371000.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R * math.asin(math.sqrt(a))


def parse_time(s):
    if not s:
        return None
    s = s.strip().replace("Z", "+00:00")
    try:
        return datetime.fromisoformat(s)
    except ValueError:
        return None


def load_points(path):
    """返回 [{lat, lon, ele, t}]，兼容带/不带命名空间的 GPX。"""
    tree = ET.parse(path)
    root = tree.getroot()
    ns = ""
    if root.tag.startswith("{"):
        ns = root.tag.split("}")[0] + "}"
    points = []
    for pt in root.iter(ns + "trkpt"):
        try:
            lat = float(pt.get("lat"))
            lon = float(pt.get("lon"))
        except (TypeError, ValueError):
            continue
        ele = pt.findtext(ns + "ele")
        t = parse_time(pt.findtext(ns + "time"))
        points.append({
            "lat": lat,
            "lon": lon,
            "ele": float(ele) if ele else None,
            "t": t,
        })
    return points, ns, root


def inspect(path):
    points, ns, root = load_points(path)
    if len(points) < 2:
        return {"error": "轨迹点不足（<2），文件可能不含 trkpt 数据"}

    # 元信息
    creator = root.findtext(".//" + ns + "creator") or root.get("creator") or "未知"
    name = root.findtext(".//" + ns + "name") or "未命名"

    # 距离与速度
    dist = 0.0
    speeds = []
    gaps = []          # 记录中断（相邻点时间差 > 30s）
    jumps = []         # 疑似飞点（<5s 内位移 > 100m）
    for i in range(1, len(points)):
        a, b = points[i - 1], points[i]
        d = haversine(a["lat"], a["lon"], b["lat"], b["lon"])
        dist += d
        if a["t"] and b["t"]:
            dt = (b["t"] - a["t"]).total_seconds()
            if dt > 30:
                gaps.append({"at": i, "seconds": round(dt)})
            elif dt > 0.5 and d / dt > 100 / 5:
                jumps.append({"at": i, "meters": round(d), "seconds": round(dt, 1)})
            if dt >= 1:
                speeds.append(d / dt)

    t0, t1 = points[0]["t"], points[-1]["t"]
    duration = (t1 - t0).total_seconds() if (t0 and t1) else None
    eles = [p["ele"] for p in points if p["ele"] is not None]
    lats = [p["lat"] for p in points]
    lons = [p["lon"] for p in points]

    avg_speed = (dist / duration) if duration else None
    max_speed = max(speeds) if speeds else None

    return {
        "file": path,
        "name": name,
        "creator": creator,
        "points": len(points),
        "start": t0.isoformat() if t0 else None,
        "end": t1.isoformat() if t1 else None,
        "duration_sec": round(duration) if duration else None,
        "distance_m": round(dist, 1),
        "distance_km": round(dist / 1000, 2),
        "avg_speed_ms": round(avg_speed, 2) if avg_speed else None,
        "max_speed_ms": round(max_speed, 2) if max_speed else None,
        "ele_min": round(min(eles), 1) if eles else None,
        "ele_max": round(max(eles), 1) if eles else None,
        "bbox": {
            "lat_min": round(min(lats), 6), "lat_max": round(max(lats), 6),
            "lon_min": round(min(lons), 6), "lon_max": round(max(lons), 6),
            "center_lat": round((min(lats) + max(lats)) / 2, 6),
            "center_lon": round((min(lons) + max(lons)) / 2, 6),
        },
        "gaps_over_30s": gaps,
        "suspected_jumps": jumps,
        "has_time": all(p["t"] for p in points),
        "has_ele": bool(eles),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("gpx")
    ap.add_argument("--json", action="store_true", help="以 JSON 输出")
    args = ap.parse_args()
    try:
        result = inspect(args.gpx)
    except Exception as e:
        print(f"解析失败: {e}", file=sys.stderr)
        sys.exit(1)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return
    if "error" in result:
        print(f"[失败] {result['error']}")
        sys.exit(1)
    dur = result["duration_sec"]
    dur_str = f"{dur // 3600}h{dur % 3600 // 60}m{dur % 60}s" if dur else "未知"
    print(f"文件      : {result['file']}")
    print(f"名称      : {result['name']}  (creator: {result['creator']})")
    print(f"轨迹点    : {result['points']} 个")
    print(f"起止时间  : {result['start']} → {result['end']}")
    print(f"时长      : {dur_str}")
    print(f"总距离    : {result['distance_km']} km")
    if result["avg_speed_ms"]:
        kmh = result["avg_speed_ms"] * 3.6
        pace = 1000 / result["avg_speed_ms"] / 60 if result["avg_speed_ms"] else 0
        print(f"平均速度  : {kmh:.1f} km/h (配速约 {int(pace)}'{int(pace % 1 * 60):02d}\"/km)")
    if result["max_speed_ms"]:
        print(f"最高速度  : {result['max_speed_ms'] * 3.6:.1f} km/h")
    if result["has_ele"]:
        print(f"海拔范围  : {result['ele_min']} ~ {result['ele_max']} m")
    bb = result["bbox"]
    print(f"坐标范围  : lat {bb['lat_min']}~{bb['lat_max']}  lon {bb['lon_min']}~{bb['lon_max']}")
    print(f"中心点    : {bb['center_lat']}, {bb['center_lon']}")
    print(f"时间戳    : {'完整' if result['has_time'] else '缺失（部分点无 time）'}")
    print(f"中断>30s  : {len(result['gaps_over_30s'])} 处 {result['gaps_over_30s'][:5]}")
    print(f"疑似飞点  : {len(result['suspected_jumps'])} 处 {result['suspected_jumps'][:5]}")


if __name__ == "__main__":
    main()
