#!/usr/bin/env python3
"""make_marker_icons.py — 生成小程序 map marker 圆点图标（纯本地，无第三方依赖）

输出：
  miniprogram/images/marker-node.png   紫色圆点（节点）
  miniprogram/images/marker-start.png  绿色圆点（起点）

用法：python tools/make_marker_icons.py
"""
import os
import struct
import zlib

SIZE = 88  # 2x 图，小程序里 24px 显示，保证高清


def make_png(path, rgb, ring_rgb=(255, 255, 255)):
    """画一个白边圆点 PNG：白环 + 彩色实心圆。"""
    cx = cy = SIZE / 2
    r_out, r_in = SIZE * 0.48, SIZE * 0.38
    rows = []
    for y in range(SIZE):
        row = bytearray([0])  # filter type 0
        for x in range(SIZE):
            d = ((x + 0.5 - cx) ** 2 + (y + 0.5 - cy) ** 2) ** 0.5
            if d <= r_in:
                row += bytes(rgb) + b"\xff"
            elif d <= r_out:
                row += bytes(ring_rgb) + b"\xff"
            else:
                row += b"\x00\x00\x00\x00"
        rows.append(bytes(row))
    raw = b"".join(rows)

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", SIZE, SIZE, 8, 6, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(raw, 9))
        + chunk(b"IEND", b"")
    )
    with open(path, "wb") as f:
        f.write(png)


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out_dir = os.path.join(root, "miniprogram", "images")
    os.makedirs(out_dir, exist_ok=True)
    make_png(os.path.join(out_dir, "marker-node.png"), (0x7C, 0x5B, 0xFA))
    make_png(os.path.join(out_dir, "marker-start.png"), (0x0F, 0x6E, 0x56))
    print(f"已生成: miniprogram/images/marker-node.png, marker-start.png ({SIZE}x{SIZE})")


if __name__ == "__main__":
    main()
