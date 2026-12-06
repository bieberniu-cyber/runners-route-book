#!/usr/bin/env python3
"""GPX → SVG 轨迹图数据生成器（跑者路书 · 采集流水线）

将 GPX 轨迹转换为可直接嵌入 SVG 的路径数据与标记点，
用于人工核对路线形状、起点终点、暂停位置。

用法：
    python tools/gpx_to_svg.py <file.gpx> [--box 60,60,560,300]

输出 JSON：path（M/L 路径）、markers（起点/终点/暂停/飞点，
含累计里程）、stats（概要）。
"""
import argparse
import bisect
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gpx_inspect import load_points, haversine  # noqa: E402


def to_svg_data(path, box=(60, 60, 560, 300), max_points=700, nodes_path=None):
    points, ns, root = load_points(path)
    if len(points) < 2:
        return {"error": "轨迹点不足"}

    lat0 = sum(p["lat"] for p in points) / len(points)
    kx = 111320.0 * math.cos(math.radians(lat0))
    ky = 110540.0

    xs = [(p["lon"]) * kx for p in points]
    ys = [(p["lat"]) * ky for p in points]
    x0, x1 = min(xs), max(xs)
    y0, y1 = min(ys), max(ys)
    bx, by, bw, bh = box
    pad = 8
    # 等比缩放：取两轴较小的缩放系数，双轴居中，保证轨迹不变形
    scale = min((bw - 2 * pad) / (x1 - x0), (bh - 2 * pad) / (y1 - y0))
    ox = bx + (bw - (x1 - x0) * scale) / 2
    oy = by + (bh - (y1 - y0) * scale) / 2

    def project(p):
        px = ox + (p["lon"] * kx - x0) * scale
        py = oy + (y1 - p["lat"] * ky) * scale
        return round(px, 1), round(py, 1)

    # 累计里程 + 降采样
    step = max(1, len(points) // max_points)
    d = "M"
    cum = 0.0
    cum_at = [0.0]
    for i in range(1, len(points)):
        a, b = points[i - 1], points[i]
        cum += haversine(a["lat"], a["lon"], b["lat"], b["lon"])
        cum_at.append(cum)
    for i in range(0, len(points), step):
        px, py = project(points[i])
        d += f"{px},{py} " + ("L" if i else "")
    px, py = project(points[-1])
    d += f"{px},{py}"

    # 标记点
    markers = []
    markers.append({"type": "start", "svg": project(points[0]),
                    "km": 0.0, "t": str(points[0]["t"])})
    markers.append({"type": "end", "svg": project(points[-1]),
                    "km": round(cum_at[-1] / 1000, 2), "t": str(points[-1]["t"])})
    for i in range(1, len(points)):
        a, b = points[i - 1], points[i]
        if a["t"] and b["t"]:
            dt = (b["t"] - a["t"]).total_seconds()
            if dt > 30:
                mid = {"lat": (a["lat"] + b["lat"]) / 2, "lon": (a["lon"] + b["lon"]) / 2}
                markers.append({"type": "pause", "svg": project(mid),
                                "km": round(cum_at[i] / 1000, 2),
                                "seconds": round(dt), "t": str(b["t"])})
            elif dt > 0.5 and haversine(a["lat"], a["lon"], b["lat"], b["lon"]) / dt > 20:
                markers.append({"type": "jump", "svg": project(b),
                                "km": round(cum_at[i] / 1000, 2),
                                "seconds": round(dt, 1), "t": str(b["t"])})

    # 节点标注（nodes.json：锚点/插值双轨置信度）
    if nodes_path:
        with open(nodes_path, encoding="utf-8") as f:
            ndoc = json.load(f)
        for i, n in enumerate(ndoc["nodes"], 1):
            idx = min(bisect.bisect_left(cum_at, n["snapKm"] * 1000), len(points) - 1)
            markers.append({"type": "node", "svg": project(points[idx]),
                            "km": n["snapKm"], "n": i, "conf": n["confidence"],
                            "name": n["name"]})

    return {"path": d.strip(), "markers": markers,
            "stats": {"points": len(points), "distance_km": round(cum_at[-1] / 1000, 2)}}


def build_svg(data, title, subtitle, legends, width=680, height=490):
    parts = [
        f'<svg viewBox="0 0 {width} {height}" width="100%" role="img" font-family="var(--font-sans)">',
        f"<title>{title}</title>",
        f"<desc>{subtitle}</desc>",
        f'<text x="340" y="40" font-size="14" font-weight="500" fill="#2C2C2A" text-anchor="middle">{title}</text>',
        f'<text x="340" y="60" font-size="12" fill="#5F5E5A" text-anchor="middle">{subtitle}</text>',
        f'<path d="{data["path"]}" fill="none" stroke="#378ADD" stroke-width="2.5" '
        f'stroke-linejoin="round" stroke-linecap="round"/>',
    ]
    n = 0
    for m in data["markers"]:
        x, y = m["svg"]
        if m["type"] == "start":
            parts.append(f'<circle cx="{x}" cy="{y}" r="7" fill="#0F6E56" stroke="#FFFFFF" stroke-width="1.5"/>')
        elif m["type"] == "end":
            pass
        elif m["type"] == "jump":
            parts.append(f'<circle cx="{x}" cy="{y}" r="3.5" fill="#888780"/>')
        elif m["type"] == "pause":
            n += 1
            parts.append(f'<circle cx="{x}" cy="{y}" r="8" fill="#EF9F27" stroke="#854F0B" stroke-width="0.5"/>')
            parts.append(
                f'<text x="{x}" y="{y}" font-size="11" fill="#FFFFFF" text-anchor="middle" '
                f'dominant-baseline="central">{n}</text>'
            )
        elif m["type"] == "node":
            if m["conf"] == "anchor":
                parts.append(f'<circle cx="{x}" cy="{y}" r="6" fill="#7C5BFA" stroke="#FFFFFF" stroke-width="1.2"/>')
                fill = "#FFFFFF"
            else:
                parts.append(f'<circle cx="{x}" cy="{y}" r="6" fill="#FFFFFF" stroke="#7C5BFA" stroke-width="1.6"/>')
                fill = "#7C5BFA"
            parts.append(
                f'<text x="{x}" y="{y}" font-size="11" font-weight="500" fill="{fill}" '
                f'text-anchor="middle" dominant-baseline="central">{m["n"]}</text>'
            )
    for i, line in enumerate(legends):
        parts.append(f'<text x="340" y="{432 + i * 20}" font-size="12" fill="#5F5E5A" text-anchor="middle">{line}</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("gpx")
    ap.add_argument("--box", default="45,80,590,320")
    ap.add_argument("--max-points", type=int, default=400)
    ap.add_argument("--out", help="输出 SVG 文件路径（缺省打印 JSON）")
    ap.add_argument("--title", default="GPX 轨迹")
    ap.add_argument("--subtitle", default="")
    ap.add_argument("--legend", action="append", default=[])
    ap.add_argument("--nodes", help="nodes.json 路径：在轨迹上标注节点（紫实=锚点/紫空=插值）")
    args = ap.parse_args()
    box = tuple(float(v) for v in args.box.split(","))
    data = to_svg_data(args.gpx, box, args.max_points, args.nodes)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(build_svg(data, args.title, args.subtitle, args.legend))
        print(f"已写出: {args.out}  ({data['stats']})")
    else:
        print(json.dumps(data, ensure_ascii=False))


if __name__ == "__main__":
    main()
