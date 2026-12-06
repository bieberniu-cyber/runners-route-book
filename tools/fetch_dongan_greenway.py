#!/usr/bin/env python3
"""fetch_dongan_greenway.py — 查询东岸绿道全线几何（多镜像轮换，后台运行）

路线范围：杨浦大桥(北) → 徐浦大桥(南)，约 22km（2023 年南延伸 2km 至闵行区界，
本次按用户指定的 22km 经典段设计，延伸段备注待勘校）
查询：东岸绿道 way + 望江驿 node + 渡口 node + 滨江公园边界
输出: data/raw/dongan_greenway.json
"""
import json
import os
import sys
import time
import urllib.request
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "raw", "dongan_greenway.json")

QUERY = """[out:json][timeout:90];
(
  way["highway"]["name"~"东岸绿道"](31.160,121.470,31.270,121.545);
  way["highway"]["name"~"滨江"](31.160,121.470,31.270,121.545);
  node["name"~"望江驿"](31.160,121.470,31.270,121.545);
  node["amenity"="ferry_terminal"](31.160,121.470,31.270,121.545);
  way["leisure"="park"]["name"](31.160,121.470,31.270,121.545);
);
out geom;"""

MIRRORS = [
    "https://overpass.private.coffee/api/interpreter",
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
    "https://overpass.osm.ch/api/interpreter",
]

for attempt in range(12):
    url = MIRRORS[attempt % len(MIRRORS)]
    try:
        print(f"[{attempt + 1}/12] POST {url} ...", flush=True)
        req = urllib.request.Request(
            url, data=("data=" + urllib.parse.quote(QUERY)).encode(),
            headers={"Content-Type": "application/x-www-form-urlencoded",
                     "User-Agent": "paozhelushu-collector/1.0"})
        with urllib.request.urlopen(req, timeout=180) as r:
            doc = json.load(r)
        els = doc.get("elements", [])
        gw = [e for e in els
              if e.get("tags", {}).get("highway") and "东岸绿道" in e.get("tags", {}).get("name", "")]
        print(f"  返回 {len(els)} 条（东岸绿道 way {len(gw)} 条）", flush=True)
        if len(gw) < 3:
            print("  疑似不完整，重试", flush=True)
            time.sleep(10)
            continue
        with open(OUT, "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False)
        total = 0.0
        for w in gw:
            g = w.get("geometry", [])
            total += sum(math_hypot(g) for _ in [0]) if False else 0
        print(f"✓ 已写出 {OUT}", flush=True)
        # 概要
        names = {}
        for e in els:
            t = e.get("tags", {})
            key = t.get("name") or t.get("amenity") or t.get("highway") or "?"
            names[key] = names.get(key, 0) + 1
        for n, c in sorted(names.items(), key=lambda x: -x[1])[:25]:
            print(f"   {n}: {c}", flush=True)
        sys.exit(0)
    except Exception as e:
        print(f"  失败: {type(e).__name__}: {e}", flush=True)
        time.sleep(12)

print("全部镜像失败", file=sys.stderr)
sys.exit(1)
