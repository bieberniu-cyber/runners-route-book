#!/usr/bin/env python3
"""author_route.py — 通用路线 authoring 管线（配置驱动，支持无 GPX 的设计路线）

与 segment_track.py（陆家嘴水环专属）的关系：
  同一套核心算法（节点吸附/插值、DP 抽稀、分段构建、校验报告），但所有数据与
  路线元数据均来自 JSON 配置，无任何路线专属硬编码。

适用场景：
  ① OSM 公开数据 authoring 的设计路线（无 GPX，lengthDesign 口径）
  ② 有 GPX 的路线（lengthSource 配 gps_measured_*）

配置（JSON）：
  routeId / routeName / routeType / isLoop / officialLengthKm / officialLengthNote
  trackFile（GPX 路径，WGS-84）/ trackSource / lengthSource / outDir
  idPrefix（节点/分段 ID 前缀）
  nodes[]:  {id, name, type, location:[lat,lon]|km, locMethod:anchor|interpolated, note}
  segments[]: {waterway, inOfficialRing, waypoints[], note, lengthCorrectionM?, geometryOverride?}
             —— 与 nodes 顺序对应，S_i = node[i-1] → node[i]；环线末段回到 node[0]
"""
import argparse
import json
import math
import os
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gpx_inspect import load_points, haversine  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SNAP_TOL_M = 80.0  # 锚点吸附偏差告警线


def dp_simplify(xy, epsilon):
    """Douglas-Peucker（xy 为局部米坐标列表）"""
    if len(xy) < 3:
        return list(range(len(xy)))
    keep = [0, len(xy) - 1]

    def recurse(i, j):
        if j <= i + 1:
            return
        ax, ay = xy[i]
        bx, by = xy[j]
        dx, dy = bx - ax, by - ay
        L2 = dx * dx + dy * dy
        best, bi = -1, i
        for k in range(i + 1, j):
            px, py = xy[k]
            if L2 == 0:
                d = math.hypot(px - ax, py - ay)
            else:
                t = max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / L2))
                d = math.hypot(px - (ax + t * dx), py - (ay + t * dy))
            if d > best:
                best, bi = d, k
        if best > epsilon:
            keep.append(bi)
            recurse(i, bi)
            recurse(bi, j)

    recurse(0, len(xy) - 1)
    return sorted(keep)


def densify_pts(seg_pts, keep, max_step=150.0):
    """DP 抽稀后保护：相邻保留点间距 > max_step 时沿线等距补点。

    背景：部分 OSM way 在局部固有稀疏（如川杨河花木段仅 5 点、相邻
    600-1100m），DP（epsilon 6m）会把加密插值点全部删除，渲染出现横跨
    城区的长直线（用户反馈'乱连线'）。补点落在原直线上，仅加密渲染采样。
    """
    if len(keep) < 2:
        return [seg_pts[k] for k in keep]
    out = []
    for a, b in zip(keep, keep[1:]):
        pa, pb = seg_pts[a], seg_pts[b]
        d = math.hypot((pb["lon"] - pa["lon"]) * 111320 * math.cos(math.radians(pa["lat"])),
                       (pb["lat"] - pa["lat"]) * 110540)
        n_extra = int(d // max_step)
        out.append(pa)
        for k in range(1, n_extra + 1):
            t = k / (n_extra + 1)
            out.append({"lon": pa["lon"] + (pb["lon"] - pa["lon"]) * t,
                        "lat": pa["lat"] + (pb["lat"] - pa["lat"]) * t})
    out.append(seg_pts[keep[-1]])
    return out


def load_config(path):
    with open(path, encoding="utf-8") as f:
        cfg = json.load(f)
    nodes = cfg["nodes"]
    segs = cfg["segments"]
    assert len(segs) == len(nodes) if cfg.get("isLoop", True) else len(segs) == len(nodes) - 1, \
        f"分段数 {len(segs)} 与节点数 {len(nodes)} 不匹配（环线=节点数，线性=节点数-1）"
    return cfg, nodes, segs


def build_track(gpx_path):
    pts, _, _ = load_points(gpx_path)
    if len(pts) < 10:
        print("轨迹点不足", file=sys.stderr)
        sys.exit(1)
    cum = [0.0]
    for i in range(1, len(pts)):
        cum.append(cum[-1] + haversine(pts[i - 1]["lat"], pts[i - 1]["lon"],
                                       pts[i]["lat"], pts[i]["lon"]))
    return pts, cum


def place_nodes(nodes, pts, cum):
    """节点定位：anchor=吸附轨迹最近点；interpolated=按设计里程插值"""
    recs = []
    search_from = 0
    for nid, name, ntype, loc, how, note in [(n["id"], n["name"], n["type"],
                                              n["location"], n["locMethod"], n.get("note", ""))
                                             for n in nodes]:
        if how == "anchor":
            la, lo = loc
            best_i, best_d = None, 1e18
            for i in range(search_from, len(pts)):
                d = haversine(la, lo, pts[i]["lat"], pts[i]["lon"])
                if d < best_d:
                    best_d, best_i = d, i
            idx, km, offset = best_i, cum[best_i] / 1000, best_d
            search_from = best_i
            rec = {"_id": nid, "name": name, "type": ntype,
                   "location": {"lat": round(la, 6), "lon": round(lo, 6)},
                   "snapKm": round(km, 3), "snapOffsetM": round(offset, 1),
                   "locMethod": "anchor", "confidence": "verified", "note": note}
        else:
            target_m = loc * 1000
            idx = min(range(len(cum)), key=lambda i: abs(cum[i] - target_m))
            km = cum[idx] / 1000
            la, lo = pts[idx]["lat"], pts[idx]["lon"]
            rec = {"_id": nid, "name": name, "type": ntype,
                   "location": {"lat": round(la, 6), "lon": round(lo, 6)},
                   "snapKm": round(km, 3), "snapOffsetM": None,
                   "locMethod": "interpolated", "confidence": "approx", "note": note}
        rec["_trackIdx"] = idx  # 管线内部：轨迹点索引（切分用），输出时剔除
        recs.append(rec)
    return recs


def build_segments(nodes, segs_attr, pts, cum, node_recs, args, route_cfg):
    """按节点切分轨迹生成分段（支持 geometryOverride 与 lengthCorrectionM）"""
    lat0 = sum(p["lat"] for p in pts) / len(pts)
    kx = 111320.0 * math.cos(math.radians(lat0))
    ky = 110540.0
    xy_all = [(p["lon"] * kx, p["lat"] * ky) for p in pts]
    segs = []
    n_nodes = len(nodes)
    prefix = route_cfg.get("idPrefix", "r")
    is_loop = route_cfg.get("isLoop", True)

    def seg_pts_of(a, b):
        """node 索引 a→b 之间的轨迹点（环线末段跨 0 点时首尾相接）"""
        if is_loop and b <= a:
            return pts[a:] + pts[:b + 1]
        return pts[a:b + 1]

    for i in range(len(segs_attr)):
        attr = dict(segs_attr[i])
        a = node_recs[i]["_trackIdx"]          # 起点节点的轨迹点索引
        b_idx = i + 1 if i + 1 < n_nodes else 0
        b = node_recs[b_idx]["_trackIdx"]      # 终点节点的轨迹点索引
        seg_pts = seg_pts_of(a, b)
        seg_xy = [(p["lon"] * kx, p["lat"] * ky) for p in seg_pts]
        length_m = sum(math.hypot(seg_xy[k + 1][0] - seg_xy[k][0],
                                  seg_xy[k + 1][1] - seg_xy[k][1])
                       for k in range(len(seg_xy) - 1))
        if attr.get("geometryOverride"):
            geom = [list(p) for p in attr["geometryOverride"]]
            # 关键：几何已被外部覆盖（通常为人工清理过锯齿/尖刺的干净折线），
            # 此时 lengthKm 必须按覆盖后的几何计算，否则声明里程会包含
            # 原始轨迹里的假往返冗余，与画线长度脱节。
            # 2026-12-04 审计发现：东岸绿道 28 段全部带 geometryOverride，
            # 段4 声明 1486m（含 29.8m 锯齿）vs 几何 1434m。
            g_xy = [(g[0] * kx, g[1] * ky) for g in geom]
            length_m = sum(math.hypot(g_xy[k + 1][0] - g_xy[k][0],
                                      g_xy[k + 1][1] - g_xy[k][1])
                           for k in range(len(g_xy) - 1))
        else:
            keep = dp_simplify(seg_xy, args.epsilon)
            if len(keep) > args.max_pts:
                step = (len(seg_pts) - 1) / (args.max_pts - 1)
                keep = sorted({int(round(k * step)) for k in range(args.max_pts)} |
                              {len(seg_pts) - 1})
            pts_out = densify_pts(seg_pts, keep)
            geom = [[round(p["lon"], 6), round(p["lat"], 6)]
                    for p in pts_out]
        corr_m = attr.get("lengthCorrectionM") or 0
        attr.pop("geometryOverride", None)  # 管线内部字段，不进 attributes
        length_corr_m = length_m + corr_m
        len_src = route_cfg.get("lengthSource", "design")
        if corr_m:
            len_src = f"{len_src}_adj{corr_m:+d}m"
        segs.append({
            "_id": f"{prefix}_s{i + 1:02d}",
            "routeId": route_cfg["routeId"],
            "seq": i + 1,
            "fromNode": nodes[i]["id"],
            "toNode": nodes[b_idx]["id"],
            "lengthKm": round(length_corr_m / 1000, 3),
            "lengthDesign": round(length_corr_m / 1000, 3),
            "lengthSource": len_src,
            "durationSec": None, "movingSec": None, "avgPaceSecPerKm": None,
            "pauseSec": None,
            "pointCount": len(geom),
            "geometry": {"type": "LineString", "coordinates": geom},
            "attributes": attr,
        })
    return segs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("config", help="路线配置 JSON 路径")
    ap.add_argument("--epsilon", type=float, default=6.0, help="几何抽稀阈值（米）")
    ap.add_argument("--max-pts", type=int, default=60, help="每段几何最大点数")
    args = ap.parse_args()

    route_cfg, nodes, segs_attr = load_config(args.config)
    gpx = route_cfg["trackFile"]
    if not os.path.isabs(gpx):
        gpx = os.path.join(ROOT, gpx)
    pts, cum = build_track(gpx)
    total_km = cum[-1] / 1000
    print(f"轨迹 {len(pts)} 点，总里程 {total_km:.2f} km")

    node_recs = place_nodes(nodes, pts, cum)
    kms = [r["snapKm"] for r in node_recs]
    if not all(kms[i] < kms[i + 1] for i in range(len(kms) - 1)):
        print("⚠️ snapKm 非单调递增", file=sys.stderr)
    segs = build_segments(nodes, segs_attr, pts, cum, node_recs, args, route_cfg)
    for r in node_recs:
        r.pop("_trackIdx", None)  # 内部字段不进输出

    out_dir = route_cfg.get("outDir") or os.path.join("data", "processed", route_cfg["routeId"])
    if not os.path.isabs(out_dir):
        out_dir = os.path.join(ROOT, out_dir)
    os.makedirs(out_dir, exist_ok=True)

    total_corr_m = sum((s["attributes"].get("lengthCorrectionM") or 0) for s in segs)
    corrected_total_km = total_km + total_corr_m / 1000
    generated = datetime.now().isoformat(timespec="seconds")
    nodes_doc = {
        "routeId": route_cfg["routeId"],
        "routeName": route_cfg["routeName"],
        "routeType": route_cfg.get("routeType", "greenway"),
        "isLoop": route_cfg.get("isLoop", True),
        "generatedAt": generated,
        "source": {
            "gpx": os.path.basename(gpx),
            "trackSource": route_cfg.get("trackSource", ""),
            "method": "anchor-snap + interpolated-placeholder",
            "officialLengthKm": route_cfg.get("officialLengthKm"),
            "officialLengthNote": route_cfg.get("officialLengthNote", ""),
            "authoring": route_cfg.get("authoring", ""),
            "trackTotalKm": round(total_km, 2),
            "detourCorrectionM": round(total_corr_m, 1),
            "correctedTotalKm": round(corrected_total_km, 2),
        },
        "nodes": node_recs,
    }
    segs_doc = {
        "routeId": route_cfg["routeId"],
        "routeName": route_cfg["routeName"],
        "routeType": route_cfg.get("routeType", "greenway"),
        "isLoop": route_cfg.get("isLoop", True),
        "generatedAt": generated,
        "segments": segs,
    }
    nodes_path = os.path.join(out_dir, "nodes.json")
    segs_path = os.path.join(out_dir, "segments.json")
    with open(nodes_path, "w", encoding="utf-8") as f:
        json.dump(nodes_doc, f, ensure_ascii=False, indent=1)
    with open(segs_path, "w", encoding="utf-8") as f:
        json.dump(segs_doc, f, ensure_ascii=False, indent=1)

    # ── 校验与报告 ────────────────────────────────────────────────────
    seg_sum = sum(s["lengthKm"] for s in segs)
    warnings = []
    if abs(seg_sum - corrected_total_km) / corrected_total_km > 0.005:
        warnings.append(f"分段之和 {seg_sum:.2f} 与总里程 {corrected_total_km:.2f} 偏差 >0.5%")
    for n in node_recs:
        if n["snapOffsetM"] is not None and n["snapOffsetM"] > SNAP_TOL_M:
            warnings.append(f"节点 {n['name']} 吸附偏差 {n['snapOffsetM']}m > {SNAP_TOL_M:.0f}m")
    off_km = route_cfg.get("officialLengthKm")
    if off_km and abs(seg_sum - off_km) / off_km > 0.10:
        warnings.append(f"路线总长 {seg_sum:.2f}km vs 官方 {off_km}km "
                        f"偏差 {(seg_sum - off_km) / off_km * 100:+.0f}%，超 10% 告警线")

    rep = [f"# {route_cfg['routeName']} 分段报告\n"]
    rep.append(f"- 数据源：`{os.path.basename(gpx)}`（{route_cfg.get('trackSource', '')}）")
    rep.append(f"- 轨迹总里程：**{total_km:.2f} km**（{len(pts)} 点）")
    rep.append(f"- 路线：{route_cfg['routeName']}（{'环线' if route_cfg.get('isLoop', True) else '线性'}）")
    if off_km:
        rep.append(f"- 官方口径：{off_km}km——{route_cfg.get('officialLengthNote', '')}")
    rep.append(f"- authoring：{route_cfg.get('authoring', '')}")
    if total_corr_m:
        corr_seqs = [s["seq"] for s in segs if s["attributes"].get("lengthCorrectionM")]
        corr_ref = "/".join(f"S{q:02d}" for q in corr_seqs)
        rep.append(f"- 绕路扣减：轨迹 {total_km:.2f}km − 预估绕路 {-total_corr_m / 1000:.3f}km "
                   f"= **{corrected_total_km:.2f} km**（方法见 {corr_ref} 注记）")
    rep.append(f"- 生成时间：{generated}\n")
    rep.append(f"## 节点表（{len(node_recs)}）\n")
    rep.append("| # | 节点 | 类型 | 里程 | 吸附偏差 | 置信度 |")
    rep.append("|---|---|---|---|---|---|")
    for i, n in enumerate(node_recs, 1):
        off = f"{n['snapOffsetM']}m" if n["snapOffsetM"] is not None else "—"
        rep.append(f"| {i} | {n['name']} | {n['type']} | {n['snapKm']:.2f}km | {off} | {n['confidence']} |")
    rep.append(f"\n## 分段表（{len(segs)} 段；公里数={route_cfg.get('lengthSource', 'design')}）\n")
    rep.append("| # | 分段 | 公里 | 用水系 | 官方段 |")
    rep.append("|---|---|---|---|---|")
    for s in segs:
        ring = "✓" if s["attributes"].get("inOfficialRing") else "✗"
        rep.append(f"| S{s['seq']} | {s['fromNode']} → {s['toNode']} "
                   f"| **{s['lengthKm']:.2f}** | {s['attributes'].get('waterway', '—')} | {ring} |")
    rep.append(f"\n- 分段之和：**{seg_sum:.2f} km**"
               + (f"（轨迹 {total_km:.2f} km，扣预估绕路 {-total_corr_m / 1000:.3f} km）" if total_corr_m
                  else f"（轨迹总计 {total_km:.2f} km）"))
    rep.append("\n## 校验结论\n")
    for w in warnings:
        rep.append(f"- ⚠️ {w}")
    if not warnings:
        rep.append("- ✓ 全部校验通过")
    rep.append("")

    rep_path = os.path.join(out_dir, "segmentation_report.md")
    with open(rep_path, "w", encoding="utf-8") as f:
        f.write("\n".join(rep))

    print(f"节点 {len(node_recs)} / 分段 {len(segs)} / 总长 {corrected_total_km:.2f}km")
    print(f"输出: {nodes_path}\n      {segs_path}\n      {rep_path}")
    for w in warnings:
        print(f"⚠️ {w}")


if __name__ == "__main__":
    main()
