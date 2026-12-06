#!/usr/bin/env python3
"""fetch_corridor_roads.py — 查询全线走廊内命名道路（Overpass 多镜像轮换）

bbox: lat 31.21-31.26, lon 121.49-121.57（覆盖张家浜/三八河/洋泾港/东岸滨江全线）
输出: data/raw/overpass_corridor_roads.json
"""
import json
import os
import sys
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "raw", "overpass_corridor_roads.json")

QUERY = """[out:json][timeout:90];
way["highway"]["name"](31.21,121.49,31.26,121.57);
out geom;"""

MIRRORS = [
    "https://overpass.osm.ch/api/interpreter",
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
    "https://overpass.private.coffee/api/interpreter",
]

for attempt in range(6):
    url = MIRRORS[attempt % len(MIRRORS)]
    try:
        print(f"[{attempt + 1}/6] POST {url} ...")
        req = urllib.request.Request(
            url, data=("data=" + urllib.parse.quote(QUERY)).encode(),
            headers={"Content-Type": "application/x-www-form-urlencoded"})
        with urllib.request.urlopen(req, timeout=120) as r:
            doc = json.load(r)
        els = doc.get("elements", [])
        if len(els) < 50:
            print(f"  仅 {len(els)} 条，疑似不完整，重试")
            time.sleep(3)
            continue
        with open(OUT, "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False)
        names = {}
        for w in els:
            n = w.get("tags", {}).get("name", "?")
            names[n] = names.get(n, 0) + 1
        print(f"✓ {len(els)} 条道路 way，{len(names)} 个路名")
        for n, c in sorted(names.items(), key=lambda x: -x[1])[:40]:
            print(f"   {n}: {c}")
        sys.exit(0)
    except Exception as e:
        print(f"  失败: {type(e).__name__}: {e}")
        time.sleep(4)

print("全部镜像失败", file=sys.stderr)
sys.exit(1)
