#!/usr/bin/env python3
"""fetch_century_park.py — 查询世纪公园几何（多镜像轮换，后台运行）

bbox: lat 31.214-31.233, lon 121.544-121.561（世纪公园及周边）
查询园区内 highway way + leisure=park 边界
输出: data/raw/century_park_ways.json
"""
import json
import os
import sys
import time
import urllib.request
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "raw", "century_park_ways.json")

QUERY = """[out:json][timeout:60];
(way["highway"](31.214,121.544,31.233,121.561);
 way["leisure"="park"](31.214,121.544,31.233,121.561);
 way["barrier"="gate"](31.214,121.544,31.233,121.561);
 node["barrier"="gate"](31.214,121.544,31.233,121.561);
);out geom;"""

MIRRORS = [
    "https://overpass.private.coffee/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
    "https://overpass.osm.ch/api/interpreter",
    "https://overpass-api.de/api/interpreter",
]

for attempt in range(10):
    url = MIRRORS[attempt % len(MIRRORS)]
    try:
        print(f"[{attempt + 1}/10] POST {url} ...", flush=True)
        req = urllib.request.Request(
            url, data=("data=" + urllib.parse.quote(QUERY)).encode(),
            headers={"Content-Type": "application/x-www-form-urlencoded",
                     "User-Agent": "paozhelushu-collector/1.0"})
        with urllib.request.urlopen(req, timeout=150) as r:
            doc = json.load(r)
        els = doc.get("elements", [])
        hw = [e for e in els if e.get("tags", {}).get("highway")]
        print(f"  返回 {len(els)} 条（highway {len(hw)} 条）", flush=True)
        if len(hw) < 5:
            print("  疑似不完整，重试", flush=True)
            time.sleep(8)
            continue
        with open(OUT, "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False)
        names = {}
        for w in hw:
            n = w.get("tags", {}).get("name", "(未命名)")
            names[n] = names.get(n, 0) + 1
        print(f"✓ 已写出 {OUT}", flush=True)
        for n, c in sorted(names.items(), key=lambda x: -x[1])[:20]:
            print(f"   {n}: {c}", flush=True)
        sys.exit(0)
    except Exception as e:
        print(f"  失败: {type(e).__name__}: {e}", flush=True)
        time.sleep(10)

print("全部镜像失败", file=sys.stderr)
sys.exit(1)
