#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""densify_seeds.py — 对无 config 的既有路线（水环/东岸）做几何加密后处理

author_route.py 的 densify_pts 保护只惠及有 config 走标准管线的路线；
陆家嘴水环（data/processed/segments.json）与东岸绿道（dongan-greenway/）
是早期管线产物，本脚本直接对 segments.json 的每段 geometry 做
「相邻点 >150m 沿线等距补点」，消除渲染长跳直线（用户反馈'乱连线'）。

用法：python tools/densify_seeds.py [--write]
"""
import json
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAX_STEP = 150.0
TARGETS = [
    ("data/processed/segments.json", "ljz_water_ring"),
    ("data/processed/dongan-greenway/segments.json", "dongan_greenway"),
]


def hav(a, b):
    R = 6371000.0
    la1, lo1, la2, lo2 = map(math.radians, [a[1], a[0], b[1], b[0]])
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))


def densify(coords):
    """coords: [[lon,lat],...]"""
    if len(coords) < 2:
        return coords
    out = [coords[0]]
    for b in coords[1:]:
        a = out[-1]
        pa = (a[1], a[0])
        pb = (b[1], b[0])
        d = hav(pa, pb)
        n_extra = int(d // MAX_STEP)
        for k in range(1, n_extra + 1):
            t = k / (n_extra + 1)
            out.append([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t])
        out.append(b)
    return out


def main():
    write = "--write" in sys.argv
    for path, rid in TARGETS:
        full = os.path.join(ROOT, path)
        doc = json.load(open(full, encoding="utf-8"))
        segs = doc["segments"] if isinstance(doc, dict) else doc
        n_before = n_after = 0
        max_before = 0.0
        for s in segs:
            g = s.get("geometry", {}).get("coordinates", [])
            if not g:
                continue
            n_before += len(g)
            for i in range(1, len(g)):
                d = hav((g[i - 1][1], g[i - 1][0]), (g[i][1], g[i][0]))
                max_before = max(max_before, d)
            g2 = densify(g)
            n_after += len(g2)
            s["geometry"]["coordinates"] = g2
        print(f"{rid}: {n_before} -> {n_after} pts，原最大跳 {max_before:.0f}m")
        if write:
            with open(full, "w", encoding="utf-8") as f:
                json.dump(doc, f, ensure_ascii=False, indent=1)
            print(f"  已写回 {path}")


if __name__ == "__main__":
    main()
