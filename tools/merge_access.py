#!/usr/bin/env python3
"""merge_access.py — 把 per-route 便利性评分合并进 nodes.json（入库一等实体）

背景：ACCESS 便利性评分原硬编码在 tools/route_planner.py 与 miniprogram/utils/planner.js
两个字典里，每条路线新增都要改两处代码。本脚本把它外置为 data/access/<routeId>.json，
并作为 authoring 后处理步骤合并进 nodes.json 的节点记录（access 字段）。

用法：
  python tools/merge_access.py                      # 两条路线都合并
  python tools/merge_access.py --route dongan_greenway
  python tools/merge_access.py --nodes <path> --access <path> --out <path>

合并后每个节点带 access 字段：
  {"score": 1..3, "note": "..."}    # 无配置的节点不写该字段，消费方用 default
"""
import argparse
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROUTES = {
    "ljz_water_ring": os.path.join(ROOT, "data", "processed"),
    "dongan_greenway": os.path.join(ROOT, "data", "processed", "dongan-greenway"),
    "huamu_ring": os.path.join(ROOT, "data", "processed", "huamu-ring"),
    "nanpu_ring": os.path.join(ROOT, "data", "processed", "nanpu-ring"),
    "expo_ring": os.path.join(ROOT, "data", "processed", "expo-ring"),
}


def merge(nodes_path, access_path, out_path=None):
    ndoc = json.load(open(nodes_path, encoding="utf-8"))
    route_id = ndoc.get("routeId")
    if access_path is None:
        access_path = os.path.join(ROOT, "data", "access", f"{route_id}.json")
    if not os.path.exists(access_path):
        print(f"⚠️ 无 access 配置 {access_path}，跳过（节点不带 access 字段）")
        return 0
    acfg = json.load(open(access_path, encoding="utf-8"))
    table = acfg.get("nodes", {})
    n_hit = 0
    for nd in ndoc["nodes"]:
        if nd["_id"] in table:
            nd["access"] = dict(table[nd["_id"]])
            n_hit += 1
        else:
            nd.pop("access", None)
    ndoc["accessDefault"] = acfg.get("default", {"score": 1, "note": "沿线站点"})
    out = out_path or nodes_path
    with open(out, "w", encoding="utf-8") as f:
        json.dump(ndoc, f, ensure_ascii=False, indent=1)
    print(f"✓ {os.path.relpath(out, ROOT)}：{n_hit}/{len(ndoc['nodes'])} 节点带 access 评分"
          f"（配置 {os.path.relpath(access_path, ROOT)}）")
    return n_hit


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--route", default=None, help="只合并指定 routeId")
    ap.add_argument("--nodes", default=None, help="直接指定 nodes.json 路径")
    ap.add_argument("--access", default=None, help="直接指定 access 配置路径")
    ap.add_argument("--out", default=None, help="输出路径（缺省原地覆盖）")
    args = ap.parse_args()

    if args.nodes:
        merge(args.nodes, args.access, args.out)
        return
    for rid, dirn in ROUTES.items():
        if args.route and rid != args.route:
            continue
        np = os.path.join(dirn, "nodes.json")
        if os.path.exists(np):
            merge(np, None, args.out)
        else:
            print(f"⚠️ 缺 {np}")


if __name__ == "__main__":
    main()
