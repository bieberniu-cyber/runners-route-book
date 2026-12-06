#!/usr/bin/env python3
"""make_app_icon.py — 用陆家嘴水环实测轨迹生成小程序头像

设计：深蓝底（水/跑者）+ 白色轨迹环（GPX 实测 21.4km 闭环）+ 亮绿起点圆点
尺寸：微信建议 144x144 PNG；同时输出 288x1080 高清版备用。
纯本地生成（手写 PNG 编码），无第三方依赖、无网络请求。

用法：python tools/make_app_icon.py
"""
import math
import os
import struct
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gpx_inspect import load_points  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GPX = os.path.join(ROOT, "data", "raw", "20261007_ljz_ride_21km.gpx")

BG = (24, 95, 165)      # #185FA5 深蓝底
LINE = (255, 255, 255)  # 白色轨迹
START = (52, 211, 153)  # #34D399 亮绿起点


def write_png(path, size, pixels):
    """pixels: [(r,g,b)] 长度 size*size，行优先。手写 PNG（RGBA）。"""
    raw = b"".join(
        b"\x00" + b"".join(struct.pack("BBBB", *pixels[y * size + x], 255)
                           for x in range(size))
        for y in range(size)
    )

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)


def build_points(super_size):
    """GPX 轨迹 → 超采样画布上的等比居中坐标 + 起点坐标。"""
    pts, _, _ = load_points(GPX)
    step = max(1, len(pts) // 400)
    pts = pts[::step]
    lat0 = sum(p["lat"] for p in pts) / len(pts)
    kx = 111320.0 * math.cos(math.radians(lat0))
    ky = 110540.0
    xy = [((p["lon"]) * kx, p["lat"] * ky) for p in pts]
    xs = [p[0] for p in xy]
    ys = [p[1] for p in xy]
    w, h = max(xs) - min(xs), max(ys) - min(ys)
    margin = super_size * 0.16
    scale = min((super_size - 2 * margin) / w, (super_size - 2 * margin) / h)
    ox = (super_size - w * scale) / 2 - min(xs) * scale
    oy = (super_size - h * scale) / 2 - min(ys) * scale
    canvas = [((x * scale + ox), super_size - (y * scale + oy)) for x, y in xy]
    return canvas, canvas[0]


def render(out_size, super_factor=2):
    S = out_size * super_factor
    line_pts, start_pt = build_points(S)

    # 光栅化：白色轨迹（圆刷 r）+ 绿色起点（圆刷 r2）
    painted = {}  # (x,y) -> 1=line 2=start
    r_line = S * 0.028
    r_start = S * 0.075
    for i in range(1, len(line_pts)):
        ax, ay = line_pts[i - 1]
        bx, by = line_pts[i]
        seg = math.hypot(bx - ax, by - ay)
        n = max(1, int(seg / (r_line * 0.5)))
        for k in range(n + 1):
            t = k / n
            cx, cy = ax + (bx - ax) * t, ay + (by - ay) * t
            for dy in range(-int(r_line) - 1, int(r_line) + 2):
                for dx in range(-int(r_line) - 1, int(r_line) + 2):
                    if dx * dx + dy * dy <= r_line * r_line:
                        painted[(int(cx) + dx, int(cy) + dy)] = 1
    sx, sy = start_pt
    for dy in range(-int(r_start) - 1, int(r_start) + 2):
        for dx in range(-int(r_start) - 1, int(r_start) + 2):
            if dx * dx + dy * dy <= r_start * r_start:
                painted[(int(sx) + dx, int(sy) + dy)] = 2

    # 超采样降采样（2x2 平均 → 自然抗锯齿）
    pixels = []
    for y in range(out_size):
        for x in range(out_size):
            r = g = b = 0
            for sy2 in range(super_factor):
                for sx2 in range(super_factor):
                    v = painted.get((x * super_factor + sx2, y * super_factor + sy2), 0)
                    c = START if v == 2 else (LINE if v == 1 else BG)
                    r += c[0]; g += c[1]; b += c[2]
            n = super_factor * super_factor
            pixels.append((round(r / n), round(g / n), round(b / n)))
    return pixels


def main():
    out_dir = os.path.join(ROOT, "assets")
    os.makedirs(out_dir, exist_ok=True)
    for size in (144, 288):
        path = os.path.join(out_dir, f"app-icon-{size}.png")
        write_png(path, size, render(size))
        print(f"已生成: assets/app-icon-{size}.png ({size}x{size})")


if __name__ == "__main__":
    main()
