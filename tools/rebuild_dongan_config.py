#!/usr/bin/env python3
"""rebuild_dongan_config.py — 从 processed 数据重建东岸 config（事故恢复）

事故：2026-10-17 删 S29 时过滤条件误伤，config 29 段定义全毁。
恢复源：data/processed/dongan-greenway/（nodes/segments 完好）
      + data/raw/dongan_stitched_clean.json（1166 点全链，重建 design GPX）
      + seed route.officialLengthNote（顶层字段恢复）

产物：config/dongan_greenway.json（28 段+S29 定义删除，geometryOverride 自包含）
      data/raw/dongan_greenway_design.gpx（重建）
"""
import json
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def hav(a, b):
    R = 6371000.0
    la1, lo1, la2, lo2 = map(math.radians, [a[0], a[1], b[0], b[1]])
    h = (math.sin((la2 - la1) / 2) ** 2
         + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2)
    return 2 * R * math.asin(math.sqrt(h))


# ── 1) 重建 design GPX（从 stitched_clean 全链）────────────────────────
chain = json.load(open(os.path.join(ROOT, "data/raw/dongan_stitched_clean.json"), encoding="utf-8"))
total = sum(hav(chain[i], chain[i + 1]) for i in range(len(chain) - 1))
gpx_path = os.path.join(ROOT, "data/raw/dongan_greenway_design.gpx")
with open(gpx_path, "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
    f.write('<gpx version="1.1" creator="paozhelushu-authoring">\n')
    f.write("  <trk><name>东岸绿道设计轨迹（杨浦大桥→闵行区界）</name><trkseg>\n")
    for la, lo in chain:
        f.write(f'    <trkpt lat="{la:.7f}" lon="{lo:.7f}"></trkpt>\n')
    f.write("  </trkseg></trk>\n</gpx>\n")
print(f"GPX 重建: {len(chain)} 点 {total/1000:.2f}km -> {gpx_path}")

# ── 2) 从 processed 反推 config ────────────────────────────────────────
pn = json.load(open(os.path.join(ROOT, "data/processed/dongan-greenway/nodes.json"), encoding="utf-8"))
ps = json.load(open(os.path.join(ROOT, "data/processed/dongan-greenway/segments.json"), encoding="utf-8"))
seed = None
_seed_src = open(os.path.join(ROOT, "miniprogram/data/route-dongan_greenway.js"), encoding="utf-8").read()
seed = json.loads(_seed_src[_seed_src.index("=") + 1:].strip().rstrip(";"))

cfg_nodes = []
for n in pn["nodes"]:
    if n["_id"] == "n_dg_minhang_boundary":
        continue  # S29 占位段终点（距筠溪滨江绿地仅 2m），随段一并移除
    how = n.get("locMethod", "anchor")
    if how == "interpolated":
        # interpolated 节点的 config location 是设计里程（km 数字），非坐标
        loc = n.get("snapKm", 0)
    else:
        loc = [round(n["location"]["lat"], 7), round(n["location"]["lon"], 7)]
    cfg_nodes.append({
        "id": n["_id"],
        "name": n["name"],
        "type": n.get("type", "waypoint"),
        "location": loc,
        "locMethod": how,
        "confidence": n.get("confidence", "verified"),
        "note": n.get("note", ""),
    })

cfg_segments = []
for s in ps["segments"]:
    a = s.get("attributes", {})
    seg = {
        "waterway": a.get("waterway", ""),
        "inOfficialRing": a.get("inOfficialRing", True),
        "waypoints": a.get("waypoints", []),
        "note": a.get("note", ""),
        # geometryOverride：author_route 优先使用，保证段几何与 processed 完全一致
        "geometryOverride": s["geometry"]["coordinates"],
    }
    cfg_segments.append(seg)

cfg = {
    "routeId": "dongan_greenway",
    "routeName": seed["route"]["name"],
    "routeType": seed["route"]["routeType"],
    "isLoop": False,
    "idPrefix": "n_dg",
    "officialLengthKm": seed["route"]["officialLengthKm"],
    "officialLengthNote": seed["route"]["officialLengthNote"],
    "trackFile": "data/raw/dongan_greenway_design.gpx",
    "trackSource": "OSM 东岸绿道 way 缝合（dongan_stitched_clean.json，北段 54 way + 南段 28 way）",
    "lengthSource": "design_v2_osm",
    "authoring": ("东岸绿道 authoring v2（2026-10-17 事故恢复重建）：config 从 processed 数据反推"
                  "（节点 anchor=吸附后坐标，二次吸附幂等；段含 geometryOverride 与 processed 几何一致）。"
                  "原 v1 authoring：OSM way 缝合（北段 54 way + 南段 28 way，按 id 去重 76 条，"
                  "stitch_dongan.py 贪心缝合+尖刺去除，data/raw/dongan_stitched_clean.json 1166 点 25.41km）。"
                  "本次恢复同时删除 seq29 占位段（筠溪滨江绿地→闵行区界，长度 0km 仅 1 坐标点，"
                  "导致小程序 map polyline 渲染报错）。"),
    "outDir": "data/processed/dongan-greenway",
    "segments": cfg_segments,
    "nodes": cfg_nodes,
}

out = os.path.join(ROOT, "config/dongan_greenway.json")
json.dump(cfg, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"config 重建: {len(cfg_nodes)} 节点 / {len(cfg_segments)} 段 -> {out}")
