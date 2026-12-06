#!/usr/bin/env python3
"""fetch_dongan_south.py — 补采东岸绿道南段（后滩→徐浦大桥→闵行区界）

首次采集 bbox 南界 31.160 截断了前滩(31.152)/鳗鲡嘴(31.139)/徐浦大桥(31.129)，
导致 OSM way 只覆盖 15.4km（缺约 6-7km）。本脚本按扩展 bbox 重采。
教训：正则名匹配（name~）在公共镜像上频繁超时；主查询用精确名匹配走索引。
"""
import json
import os
import sys
import time
import urllib.request
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "raw", "dongan_greenway_south.json")
BBOX = "(31.115,121.445,31.195,121.545)"

QUERY = f"""[out:json][timeout:90];
(
  way["name"="东岸绿道"]{BBOX};
  way["name"="滨江大道"]{BBOX};
  node["name"~"望江驿"]{BBOX};
  node["amenity"="ferry_terminal"]{BBOX};
  way["leisure"="park"]["name"]{BBOX};
);
out geom;"""

MIRRORS = [
    "https://overpass-api.de/api/interpreter",
    "https://overpass.private.coffee/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
]

for attempt in range(15):
    url = MIRRORS[attempt % len(MIRRORS)]
    try:
        print(f"[{attempt + 1}/15] POST {url} ...", flush=True)
        req = urllib.request.Request(
            url, data=("data=" + urllib.parse.quote(QUERY)).encode(),
            headers={"Content-Type": "application/x-www-form-urlencoded",
                     "User-Agent": "paozhelushu-collector/1.0"})
        with urllib.request.urlopen(req, timeout=180) as r:
            doc = json.load(r)
        els = doc.get("elements", [])
        gw = [e for e in els if e.get("tags", {}).get("highway")
              and "东岸绿道" in e.get("tags", {}).get("name", "")]
        print(f"  返回 {len(els)} 条（东岸绿道 way {len(gw)} 条）", flush=True)
        if len(gw) < 3:
            print("  疑似不完整，重试", flush=True)
            time.sleep(6)
            continue
        json.dump(doc, open(OUT, "w", encoding="utf-8"), ensure_ascii=False)
        print(f"OK: {OUT}", flush=True)
        sys.exit(0)
    except Exception as e:
        print(f"  失败: {type(e).__name__}: {e}", flush=True)
        time.sleep(8)

print("全部镜像失败", file=sys.stderr)
sys.exit(1)
