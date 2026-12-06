#!/usr/bin/env python3
"""fetch_corridor_footways.py — 查询黄浦江东岸走廊内全部步行/骑行道（不限命名）

目的：验证 OSM 中「东岸绿道」命名 way（16km）是否完整——若走廊内还有大量
未命名步道，说明绿道被映射为无名 way，此前链条不完整。
查询：around 黄浦江 way 500m 内所有 footway/path/cycleway/pedestrian
"""
import json, os, sys, time, urllib.request, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "raw", "corridor_footways.json")

wd = json.load(open(os.path.join(ROOT, "data", "raw", "overpass_waterways.json")))
RIVER_ID = None
for w in wd["elements"]:
    if w.get("tags", {}).get("name") == "黄浦江" and len(w.get("geometry", [])) > 50:
        RIVER_ID = w["id"]
        break
assert RIVER_ID, "未找到黄浦江 way"
print(f"黄浦江 way id = {RIVER_ID}", flush=True)

QUERY = f"""[out:json][timeout:120];
way["highway"~"^(footway|path|cycleway|pedestrian)$"](around:500,{RIVER_ID});
out geom;"""

MIRRORS = [
    "https://overpass.private.coffee/api/interpreter",
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
    "https://overpass.osm.ch/api/interpreter",
]
for attempt in range(10):
    url = MIRRORS[attempt % len(MIRRORS)]
    try:
        print(f"[{attempt+1}/10] POST {url} ...", flush=True)
        req = urllib.request.Request(
            url, data=("data=" + urllib.parse.quote(QUERY)).encode(),
            headers={"Content-Type": "application/x-www-form-urlencoded",
                     "User-Agent": "paozhelushu-collector/1.0"})
        with urllib.request.urlopen(req, timeout=200) as r:
            doc = json.load(r)
        els = doc.get("elements", [])
        print(f"  返回 {len(els)} 条 way", flush=True)
        if len(els) < 200:
            print("  疑似不完整，重试", flush=True)
            time.sleep(8)
            continue
        json.dump(doc, open(OUT, "w", encoding="utf-8"), ensure_ascii=False)
        print(f"OK: {OUT} ({len(els)} ways)", flush=True)
        sys.exit(0)
    except Exception as e:
        print(f"  失败: {type(e).__name__}: {e}", flush=True)
        time.sleep(10)
print("全部镜像失败", file=sys.stderr)
sys.exit(1)
