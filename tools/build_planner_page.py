#!/usr/bin/env python3
"""build_planner_page.py — 规划引擎原型可视化页

输入目标距离 → 运行 route_planner 的枚举逻辑 → 生成 HTML：
  · 底图：水环全线（浅色细线）+ 28 节点
  · 高亮：Top 候选弧段（彩色粗线，起点/终点标注）
  · 候选表：距离/偏差/预计用时/起终点/亮点/便利性
用法： python tools/build_planner_page.py --target 8 [--pace 330] [--top 5]
      [--out prototypes/route-planner.html]
"""
import argparse
import html
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from route_planner import (DEFAULT_ACCESS, HIGHLIGHT_TYPES,  # noqa: E402
                           node_access,
                           THEMES, arc_len, build_ring, fmt_time, load,
                           load_pois, poi_ranges, theme_coverage, theme_hits)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

COLORS = ["#E5484D", "#D6400F", "#12A594", "#0091FF", "#8E4EC6", "#AB7C00"]


def make_projector(coords, box):
    """coords: [[lon,lat],...] WGS-84 → 返回投影函数（等比缩放居中，基于全轨迹定标）"""
    lats = [c[1] for c in coords]
    lat0 = sum(lats) / len(lats)
    kx = 111320.0 * math.cos(math.radians(lat0))
    ky = 110540.0
    xs = [c[0] * kx for c in coords]
    ys = [c[1] * ky for c in coords]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    bx, by, bw, bh = box
    pad = 10
    scale = min((bw - 2 * pad) / (x1 - x0), (bh - 2 * pad) / (y1 - y0))
    ox = bx + (bw - (x1 - x0) * scale) / 2
    oy = by + (bh - (y1 - y0) * scale) / 2

    def project(cs):
        return [(round(ox + (c[0] * kx - x0) * scale, 1),
                 round(oy + (y1 - c[1] * ky) * scale, 1)) for c in cs]
    return project


def arc_geometry(segs, nodes, i, j):
    """node[i]→node[j] 顺时针弧段的几何坐标串（WGS-84 [lon,lat]）"""
    n = len(segs)
    coords = []
    k = i
    while True:
        s = segs[k % n]
        g = s["geometry"]["coordinates"]
        if coords and math.hypot((g[0][0] - coords[-1][0]) * 95163,
                                 (g[0][1] - coords[-1][1]) * 110540) < 1:
            g = g[1:]
        coords.extend(g)
        if k % n == (j - 1) % n:
            break
        k += 1
        if k > i + n:
            break
    return coords


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", type=float, default=None)
    ap.add_argument("--pace", type=int, default=330)
    ap.add_argument("--top", type=int, default=4)
    ap.add_argument("--theme", default=None, help="主题（逗号分隔）")
    ap.add_argument("--poi", default=None, help="指定 POI 名（逗号分隔，模糊匹配）")
    ap.add_argument("--nodes", default=None, help="路线 nodes.json（缺省=陆家嘴水环）")
    ap.add_argument("--segments", default=None, help="路线 segments.json（缺省=陆家嘴水环）")
    ap.add_argument("--out", default=os.path.join(ROOT, "prototypes", "route-planner.html"))
    args = ap.parse_args()

    themes = [t.strip() for t in args.theme.split(",")] if args.theme else []
    poi_filter = [t.strip() for t in args.poi.split(",")] if args.poi else None
    theme_mode = bool(themes or poi_filter)
    if args.target is None:
        args.target = 8.0 if theme_mode else None
    if args.target is None:
        raise SystemExit("错误：未指定 --target（主题模式下缺省 8km）")

    nodes, segs, route_name, is_loop, route_id = load(args.nodes, args.segments)
    cum, total = build_ring(nodes, segs)
    pois = load_pois(route_id)
    ranges = poi_ranges(nodes, cum, pois)
    shape = "环线" if is_loop else "线性路线"
    tol = max(0.3, 0.06 * args.target)

    # 全轨迹坐标（用于底图与投影基准）
    all_coords = [c for s in segs for c in s["geometry"]["coordinates"]]
    box = (30, 80, 620, 330)

    # 枚举候选（与 route_planner 一致的评分）
    cands = []
    n = len(nodes)
    kinds = ["p2p", "outback"]
    if is_loop and abs(total - args.target) <= tol:
        kinds.append("loop")
    for kind in kinds:
        for i in range(n):
            for j in range(n):
                if kind == "loop" and (i != j or not is_loop):
                    continue
                if kind != "loop" and i == j:
                    continue
                L = arc_len(cum, total, i, j, is_loop)
                if L is None:
                    continue
                eff = 2 * L if kind == "outback" else L
                diff = abs(eff - args.target)
                if diff > tol:
                    continue
                if j > i:
                    k_from, k_to = cum[i], cum[j]
                elif kind == "loop":
                    k_from, k_to = 0.0, total
                else:
                    k_from, k_to = cum[i], total + cum[j]
                hits = theme_hits(ranges, k_from, k_to, themes, poi_filter, total)
                ai = node_access(nodes[i])
                aj = node_access(nodes[j])
                if kind == "outback":
                    access = ai["score"]
                    access_note = f"{ai['note']}（折返点：{nodes[j]['name']}）"
                else:
                    access = (ai["score"] + aj["score"]) / 2
                    access_note = ai["note"] if ai["score"] >= aj["score"] else aj["note"]
                idxs = list(range(i, j)) if j > i else list(range(i, n)) + list(range(0, j))
                hl = [nodes[k]["name"] for k in idxs if nodes[k]["type"] in HIGHLIGHT_TYPES]
                match = max(0.0, 1 - diff / tol)
                if theme_mode:
                    cov = theme_coverage(hits, themes)
                    score = cov * 150 + len(hits) * 12 + match * 100 + access * 10 + len(hl) * 2
                else:
                    score = match * 100 + access * 10 + len(hl) * 2
                cands.append({"kind": kind, "from": i, "to": j, "arcKm": L,
                              "effKm": eff, "diffKm": diff, "access": access,
                              "accessNote": access_note, "highlights": hl,
                              "score": round(score, 1),
                              "themeHits": [{"name": p["name"], "themes": p["themes"],
                                             "confidence": p["confidence"]} for p in hits],
                              "themeCoverage": round(theme_coverage(hits, themes), 2) if themes else None})
    cands.sort(key=lambda c: -c["score"])
    cands = cands[:args.top]

    # 投影（全轨迹定标，POI 单点复用同一变换）
    project = make_projector(all_coords, box)
    base_xy = project(all_coords)
    node_xy = project([[nd["location"]["lon"], nd["location"]["lat"]] for nd in nodes])

    # 主题 POI 位置（用引用节点的 location 投影，段级取 nodeFrom）
    node_by_id = {nd["_id"]: nd for nd in nodes}
    theme_poi_xy = []
    if theme_mode:
        for p, lo, hi in ranges:
            if poi_filter and not any(f in p["name"] for f in poi_filter):
                continue
            if not poi_filter and themes and not (set(p["themes"]) & set(themes)):
                continue
            nd = node_by_id[p["nodeFrom"]]
            theme_poi_xy.append((p, project([[nd["location"]["lon"], nd["location"]["lat"]]])[0]))

    theme_desc = ""
    if poi_filter:
        theme_desc = f"POI={args.poi}"
    if themes:
        theme_desc = (theme_desc + " ｜ " if theme_desc else "") + \
            f"主题={args.theme}（{'；'.join(THEMES[t] for t in themes)}）"

    svg = [f'<svg viewBox="0 0 680 490" width="100%" role="img" '
           f'font-family="var(--font-sans)" style="background:#FFFFFF">']
    svg.append(f'<text x="340" y="34" font-size="15" font-weight="600" fill="#2C2C2A" '
               f'text-anchor="middle">目标 {args.target:g} km · 候选路线（{route_name}）</text>')
    sub = f'配速 {args.pace // 60}:{args.pace % 60:02d}/km ｜ {shape} {total:.2f}km ｜ 长度容忍 ±{tol:.2f}km ｜ 底图=全线，彩色=候选弧段'
    if theme_desc:
        sub += f' ｜ {theme_desc}'
    svg.append(f'<text x="340" y="54" font-size="12" fill="#5F5E5A" text-anchor="middle">{sub}</text>')
    # 底图
    d = "M" + " L".join(f"{x},{y}" for x, y in base_xy)
    svg.append(f'<path d="{d}" fill="none" stroke="#C8CDD3" stroke-width="3" '
               f'stroke-linejoin="round"/>')
    # 主题 POI 标记（金色菱形，先画线后画点）
    # 候选弧段
    for ci, c in enumerate(cands):
        col = COLORS[ci % len(COLORS)]
        ac = arc_geometry(segs, nodes, c["from"], c["to"])
        if c["kind"] == "outback":
            ac = ac + list(reversed(ac[1:-1])) + [ac[0]]
        axy = project(ac)
        ad = "M" + " L".join(f"{x},{y}" for x, y in axy)
        svg.append(f'<path d="{ad}" fill="none" stroke="{col}" stroke-width="5" '
                   f'stroke-linejoin="round" stroke-linecap="round" opacity="0.92"/>')
        for k, lbl in ((c["from"], "起"), (c["to"], "终")):
            if c["kind"] != "outback" or lbl == "起":
                x, y = node_xy[k]
                svg.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{col}" '
                           f'stroke="#FFFFFF" stroke-width="1.5"/>')
                svg.append(f'<text x="{x}" y="{y}" font-size="10" font-weight="600" '
                           f'fill="#FFFFFF" text-anchor="middle" dominant-baseline="central">'
                           f'{ci + 1}</text>')
    # 节点（小点）
    for k, (x, y) in enumerate(node_xy):
        svg.append(f'<circle cx="{x}" cy="{y}" r="2.6" fill="#7C5BFA" opacity="0.55"/>')
    # 主题 POI（金色菱形+标签）
    for p, (x, y) in theme_poi_xy:
        svg.append(f'<path d="M {x} {y - 8} L {x + 8} {y} L {x} {y + 8} L {x - 8} {y} Z" '
                   f'fill="#EFB100" stroke="#FFFFFF" stroke-width="1.5"/>')
        anchor = "start" if x < 500 else "end"
        svg.append(f'<text x="{x + (12 if anchor == "start" else -12)}" y="{y + 4}" '
                   f'font-size="10.5" font-weight="600" fill="#8A6100" '
                   f'text-anchor="{anchor}">{html.escape(p["name"])}'
                   f'{"（位置约）" if p["confidence"] == "approx" else ""}</text>')
    # 候选表
    svg.append('<text x="30" y="440" font-size="12" font-weight="600" fill="#2C2C2A">候选明细</text>')
    for ci, c in enumerate(cands):
        col = COLORS[ci % len(COLORS)]
        kind_lbl = {"p2p": "点对点", "outback": "往返", "loop": "整圈"}[c["kind"]]
        cov = f" 覆盖{c['themeCoverage'] * 100:.0f}%" if c["themeCoverage"] is not None else ""
        seq = ""
        if c["themeHits"]:
            seq = "｜动线：" + " → ".join(
                f"{p['name']}{'' if p['confidence'] == 'verified' else '（约）'}"
                for p in c["themeHits"][:4]) + ("…" if len(c["themeHits"]) > 4 else "")
        svg.append(
            f'<circle cx="36" cy="{456 + ci * 18}" r="4" fill="{col}"/>'
            f'<text x="46" y="{460 + ci * 18}" font-size="11.5" fill="#2C2C2A">'
            f'{ci + 1}. {kind_lbl} {c["effKm"]:.2f}km（偏差{c["diffKm"]:+.2f}，'
            f'用时{fmt_time(c["effKm"], args.pace)}{cov}）{html.escape(nodes[c["from"]]["name"])}'
            f' → {html.escape(nodes[c["to"]]["name"])}</text>')
        svg.append(f'<text x="46" y="{472 + ci * 18}" font-size="10.5" fill="#5F5E5A">'
                   f'动线：{html.escape(seq.lstrip("｜")) if seq else "—"} ｜ '
                   f'{html.escape(c["accessNote"])}</text>')
    svg.append("</svg>")

    page = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>规划引擎原型 · 目标 {args.target:g}km</title>
<style>
 body{{font-family:-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;
  background:#F7F8FA;color:#2C2C2A;margin:0;padding:24px;}}
 .card{{max-width:760px;margin:0 auto;background:#FFF;border:1px solid #E5E7EB;
  border-radius:12px;padding:20px 24px;}}
 h1{{font-size:17px;margin:0 0 4px;}}
 p.sub{{font-size:12.5px;color:#5F5E5A;margin:0 0 12px;}}
 svg{{display:block;}}
 table{{width:100%;border-collapse:collapse;margin-top:14px;font-size:12.5px;}}
 th,td{{border-bottom:1px solid #EEF0F3;padding:7px 8px;text-align:left;vertical-align:top;}}
 th{{color:#5F5E5A;font-weight:500;background:#FAFBFC;}}
 .kind{{font-weight:600;}}
 .note{{font-size:12px;color:#5F5E5A;margin-top:12px;line-height:1.7;}}
 code{{background:#F0F1F3;padding:1px 5px;border-radius:4px;font-size:11.5px;}}
</style></head><body><div class="card">
<h1>跑者路书 · 规划引擎原型{(' · 主题寻踪' if theme_mode else '')}</h1>
<p class="sub">输入目标 {args.target:g} km{(' + ' + theme_desc) if theme_desc else ''} → 基于「{html.escape(route_name)}」{shape} {total:.2f}km、{len(nodes)} 节点/{len(segs)} 段的组合枚举</p>
{"".join(svg)}
<table><tr><th>#</th><th>类型</th><th>距离</th><th>偏差</th><th>预计用时</th><th>路线</th><th>{'主题动线' if theme_mode else '亮点'}</th><th>便利性</th></tr>
""" + "".join(
        f"<tr><td>{ci + 1}</td><td class='kind'>{ {'p2p': '点对点', 'outback': '往返', 'loop': '整圈'}[c['kind']] }</td>"
        f"<td>{c['effKm']:.2f}km</td><td>{c['diffKm']:+.2f}</td><td>{fmt_time(c['effKm'], args.pace)}"
        f"{('（主题覆盖' + format(c['themeCoverage'] * 100, '.0f') + '%）') if c['themeCoverage'] is not None else ''}</td>"
        f"<td>{html.escape(nodes[c['from']]['name'])} → {html.escape(nodes[c['to']]['name'])}</td>"
        + (f"<td>{html.escape(' → '.join(p['name'] + ('' if p['confidence'] == 'verified' else '（位置约）') for p in c['themeHits'])) or '—'}</td>"
           if theme_mode else
           f"<td>{html.escape('、'.join(c['highlights'][:5]) + ('…' if len(c['highlights']) > 5 else '')) or '—'}</td>")
        + f"<td>{html.escape(c['accessNote'])}</td></tr>"
        for ci, c in enumerate(cands)) + f"""
</table>
<p class="note">评分 = 主题覆盖×150 + 主题 POI 命中×12 + 长度匹配×100 + 起终点便利性×10 + 沿途亮点×2（主题模式）；便利性依据节点备注中的轨道交通信息（9号线芳甸路站 / 6号线北洋泾路站 / 世纪公园二号门），未臆造。<br>
已知限制：① 以整段为最小组合单位，未做段内微调补段；② 单环线数据下仅支持连续弧段（点对点/往返/整圈），跨段传送组合需等多路线数据；③ 便利性评分已入库为节点 <code>access</code> 字段（<code>data/access/&lt;routeId&gt;.json</code> 经 <code>tools/merge_access.py</code> 合并）、POI 注册表外置为 <code>data/pois/&lt;routeId&gt;.json</code>；④ POI 位置分 verified（官方信源明确）与 approx（位置待勘校）两档，图中以"（位置约）"标注。</p>
</div></body></html>"""
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"已生成: {args.out}  (候选 {len(cands)} 个)")


if __name__ == "__main__":
    main()
