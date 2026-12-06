#!/usr/bin/env python3
"""export_miniprogram_data.py — 把 processed 数据导出为小程序种子数据模块

读 {nodes,segments}.json，生成两份同源 JS：
  miniprogram/data/<module>.js            （小程序端回退数据）
  cloudfunctions/import-seed-data/data.js （云函数导入用）

两份内容完全一致——保证「云数据库」与「本地回退」数据结构统一，
data-source.js 双轨切换时页面无感。

多路线支持（2026-10-14，第二条路线 case）：输入/输出均可参数化；
inOfficialRing 等水环专属属性用 .get() 容错，公园/体育场等路线类型可直接导出。

用法：
    python tools/export_miniprogram_data.py                      # 默认导出陆家嘴水环
    python tools/export_miniprogram_data.py \
        --nodes data/processed/century_park/nodes.json \
        --segments data/processed/century_park/segments.json \
        --out-mini miniprogram/data/route-century-park.js \
        --out-cloud cloudfunctions/import-seed-data/data-century-park.js
"""

import argparse
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

HEADER = """// 本文件由 tools/export_miniprogram_data.py 自动生成，请勿手改
// 数据源：{nodes_src} + {segs_src} + {pois_src}
// 与云数据库导入数据保持同构：coordinates 为 [[lon, lat], ...]（GeoJSON 顺序）
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nodes", default=None, help="路线 nodes.json（缺省=水环 data/processed/nodes.json）")
    ap.add_argument("--segments", default=None, help="路线 segments.json（缺省=水环 data/processed/segments.json）")
    ap.add_argument("--out-mini", default=None,
                    help="小程序种子输出（缺省按 routeId 派生 miniprogram/data/route-<id>.js）")
    ap.add_argument("--out-cloud", default=None,
                    help="云函数数据输出（缺省按 routeId 派生 cloudfunctions/import-seed-data/data-<id>.js）")
    args = ap.parse_args()

    if args.nodes is None:
        args.nodes = os.path.join(ROOT, "data", "processed", "nodes.json")
    if args.segments is None:
        args.segments = os.path.join(ROOT, "data", "processed", "segments.json")

    with open(args.nodes, encoding="utf-8") as f:
        ndoc = json.load(f)
    with open(args.segments, encoding="utf-8") as f:
        sdoc = json.load(f)

    # 未显式指定输出时，按 routeId 自动派生（支持多路线）
    if args.out_mini is None:
        args.out_mini = os.path.join(ROOT, "miniprogram", "data",
                                     f"route-{sdoc['routeId']}.js")
    if args.out_cloud is None:
        args.out_cloud = os.path.join(ROOT, "cloudfunctions", "import-seed-data",
                                      f"data-{sdoc['routeId']}.js")

    # 水环专属统计用 .get() 容错（公园/体育场路线无 inOfficialRing 字段时为 0）
    ring_km = round(sum(s["lengthKm"] for s in sdoc["segments"]
                        if s["attributes"].get("inOfficialRing")), 2)
    other_km = round(sum(s["lengthKm"] for s in sdoc["segments"]
                         if not s["attributes"].get("inOfficialRing")), 2)
    total_km = round(sum(s["lengthKm"] for s in sdoc["segments"]), 2)

    route = {
        "_id": "r_" + sdoc["routeId"],
        "routeId": sdoc["routeId"],
        "name": sdoc["routeName"],
        "routeType": sdoc.get("routeType", "greenway"),
        "totalKm": total_km,
        "segCount": len(sdoc["segments"]),
        "isLoop": sdoc.get("isLoop", True),
        "officialLengthKm": ndoc["source"].get("officialLengthKm"),
        "officialLengthNote": ndoc["source"].get("officialLengthNote", ""),
        "officialRingKm": ndoc["source"].get("officialRingKm"),
        "ringKm": ring_km,
        "binjiangKm": other_km,
        "detourCorrectionKm": round(-(ndoc["source"].get("detourCorrectionM", 0) or 0) / 1000, 3),
        "startNodeName": ndoc["nodes"][0]["name"],
        "source": {
            "gpx": ndoc["source"].get("gpx"),
            "trackTotalKm": ndoc["source"].get("trackTotalKm"),
            "method": ndoc["source"].get("method"),
            "authoring": ndoc["source"].get("authoring"),
        },
        "generatedAt": ndoc["generatedAt"],
        "status": "open",
        "version": 1,
    }

    # POI 注册表按路线外置（data/pois/<routeId>.json）——随种子一起导出
    pois_f = os.path.join(ROOT, "data", "pois", f"{sdoc['routeId']}.json")
    pois = []
    if os.path.exists(pois_f):
        with open(pois_f, encoding="utf-8") as f:
            pois = json.load(f)
    else:
        print(f"⚠️ 无 POI 注册表 {os.path.relpath(pois_f, ROOT)}，种子不含 pois")

    payload = {"route": route, "nodes": ndoc["nodes"], "segments": sdoc["segments"],
               "pois": pois}

    header = HEADER.format(
        nodes_src=os.path.relpath(args.nodes, ROOT).replace("\\", "/"),
        segs_src=os.path.relpath(args.segments, ROOT).replace("\\", "/"),
        pois_src=os.path.relpath(pois_f, ROOT).replace("\\", "/"))
    js = header + "\nmodule.exports = " + json.dumps(
        payload, ensure_ascii=False, indent=1) + "\n"

    for path in (args.out_mini, args.out_cloud):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(js)
        print(f"已写出: {os.path.relpath(path, ROOT)} ({len(js) / 1024:.1f} KB)")

    print(f"route: {route['name']} | 总 {total_km}km | 类型 {route['routeType']} | "
          f"{len(ndoc['nodes'])} 节点 {len(sdoc['segments'])} 段")


if __name__ == "__main__":
    main()
