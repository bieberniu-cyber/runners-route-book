#!/usr/bin/env python3
"""fetch_south_parks.py — 逐个查询东岸绿道南段 6 座官方绿地坐标（校准插值节点）

联合 bbox 查询在公共镜像上 504 超载；改单个名称+紧凑 bbox 逐个查，失败轮换镜像重试。
"""
import json, os, sys, time, urllib.request, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "raw", "dongan_south_parks.json")
TARGETS = [
    ("白莲泾公园", (31.188, 121.470, 31.205, 121.505)),
    ("耀华滨江绿地", (31.168, 121.455, 31.186, 121.480)),
    ("前滩友城公园", (31.155, 121.450, 31.172, 121.475)),
    ("鳗鲡嘴滨江绿地", (31.130, 121.450, 31.150, 121.475)),
    ("三林滨江绿地", (31.115, 121.450, 31.135, 121.475)),
    ("筠溪滨江绿地", (31.100, 121.445, 31.122, 121.470)),
]
MIRRORS = ["https://overpass-api.de/api/interpreter",
           "https://overpass.private.coffee/api/interpreter",
           "https://overpass.kumi.systems/api/interpreter"]
found = {}
for name, (s, w, n, e) in TARGETS:
    q = (f'[out:json][timeout:40];(way["name"="{name}"]({s},{w},{n},{e});'
         f'node["name"="{name}"]({s},{w},{n},{e}););out geom;')
    for attempt in range(9):
        url = MIRRORS[attempt % len(MIRRORS)]
        try:
            req = urllib.request.Request(
                url, data=("data=" + urllib.parse.quote(q)).encode(),
                headers={"Content-Type": "application/x-www-form-urlencoded",
                         "User-Agent": "paozhelushu-collector/1.0"})
            with urllib.request.urlopen(req, timeout=90) as r:
                doc = json.load(r)
            els = doc.get("elements", [])
            if els:
                found[name] = els
                print(f"✓ {name}: {len(els)} 条", flush=True)
            else:
                print(f"- {name}: 无结果（OSM 未收录）", flush=True)
            break
        except Exception as ex:
            print(f"  {name} 尝试{attempt+1} 失败: {type(ex).__name__}", flush=True)
            time.sleep(6)
    time.sleep(2)
json.dump(found, open(OUT, "w", encoding="utf-8"), ensure_ascii=False)
print(f"完成，{len(found)}/{len(TARGETS)} 有坐标 → {OUT}", flush=True)
