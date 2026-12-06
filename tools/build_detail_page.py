#!/usr/bin/env python3
"""build_detail_page.py — 由 nodes/segments JSON 生成「路线详情页」HTML 原型

跑者路书 · M2 路线详情页（P0）的高保真原型生成器。
零外部依赖：SVG 地图自绘（局部等距投影 + 等比缩放），不需要地图 SDK/key；
数据直接注入，改 JSON 后重跑本脚本即可再生成。

用法：
    python tools/build_detail_page.py \
        --nodes data/processed/nodes.json \
        --segments data/processed/segments.json \
        --out prototypes/route-detail.html
"""

import argparse
import html
import json
import math
import os
from datetime import datetime

# 配色（浅色主题；水环段=蓝，滨江段=青，与轨迹图一致）
C_RING = "#378ADD"      # 官方水环段
C_RING_ACTIVE = "#185FA5"
C_BJ = "#1D9E75"        # 东岸滨江衔接段
C_BJ_ACTIVE = "#0F6E56"
C_NODE = "#7C5BFA"
C_START = "#0F6E56"

LAT0, LON0 = 31.235, 121.530
M_LAT = 110540.0
M_LON = 111320.0 * math.cos(math.radians(LAT0))


def esc(s):
    return html.escape(str(s), quote=True)


def fmt_dur(sec):
    if not sec:
        return "—"
    return f"{sec // 60}m{sec % 60:02d}s"


def fmt_kmh(length_km, sec):
    if not sec or not length_km:
        return "—"
    return f"{length_km / (sec / 3600):.1f} km/h"


def build(nodes_doc, segs_doc):
    nodes = {n["_id"]: n for n in nodes_doc["nodes"]}
    segs = segs_doc["segments"]

    # ── 投影：收集全部坐标算 bbox，等比缩放进 viewBox ─────────────────
    all_xy = []
    for s in segs:
        for lon, lat in s["geometry"]["coordinates"]:
            all_xy.append(((lon - LON0) * M_LON, (lat - LAT0) * M_LAT))
    xs = [p[0] for p in all_xy]
    ys = [p[1] for p in all_xy]
    W, H = 360.0, 205.0
    pad = 12.0
    scale = min((W - 2 * pad) / (max(xs) - min(xs)), (H - 2 * pad) / (max(ys) - min(ys)))
    ox = (W - (max(xs) - min(xs)) * scale) / 2
    oy = (H - (max(ys) - min(ys)) * scale) / 2

    def proj(lon, lat):
        return (round(ox + ((lon - LON0) * M_LON - min(xs)) * scale, 1),
                round(oy + (max(ys) - (lat - LAT0) * M_LAT) * scale, 1))

    # ── 地图 SVG：每段两条 path（透明 hit + 可见）──────────────────────
    seg_paths = []
    for s in segs:
        pts = " ".join(f"{proj(lon, lat)[0]},{proj(lon, lat)[1]}"
                       for lon, lat in s["geometry"]["coordinates"])
        cls = "bj" if not s["attributes"]["inOfficialRing"] else "ring"
        seg_paths.append(
            f'<g class="seg-g" data-seq="{s["seq"]}">'
            f'<path class="seg-hit" d="M{pts}"/>'
            f'<path class="seg-path {cls}" d="M{pts}"/></g>'
        )

    # 节点 marker：起终点 + 12 节点
    node_marks = []
    from_seq = {}
    for s in segs:
        from_seq.setdefault(s["fromNode"], s["seq"])
    for i, n in enumerate(nodes_doc["nodes"], 1):
        x, y = proj(n["location"]["lon"], n["location"]["lat"])
        is_start = (n["_id"] == nodes_doc["nodes"][0]["_id"])
        fill = C_START if is_start else C_NODE
        seq = from_seq.get(n["_id"], "")
        node_marks.append(
            f'<g class="node-g" data-seq="{seq}">'
            f'<circle class="node-hit" cx="{x}" cy="{y}" r="11"/>'
            f'<circle cx="{x}" cy="{y}" r="5.5" fill="{fill}" stroke="#FFFFFF" stroke-width="1.5"/>'
            f'<text x="{x}" y="{y}" font-size="9" fill="#FFFFFF" text-anchor="middle" '
            f'dominant-baseline="central">{i}</text></g>'
        )

    map_svg = (
        f'<svg viewBox="0 0 {W:.0f} {H:.0f}" width="100%" role="img">'
        f'<title>路线轨迹图</title>'
        + "".join(seg_paths) + "".join(node_marks) +
        "</svg>"
    )

    # ── 汇总 ──────────────────────────────────────────────────────────
    ring_km = sum(s["lengthKm"] for s in segs if s["attributes"]["inOfficialRing"])
    bj_km = sum(s["lengthKm"] for s in segs if not s["attributes"]["inOfficialRing"])
    total_km = sum(s["lengthKm"] for s in segs)
    src = nodes_doc.get("source", {})

    # ── 分段卡片 ──────────────────────────────────────────────────────
    cards = []
    for s in segs:
        a, b = nodes[s["fromNode"]], nodes[s["toNode"]]
        conf = ""
        if a["confidence"] == "interpolated":
            conf = '<span class="todo">位置待勘校</span>'
        wps = "".join(f'<span class="wp">{esc(w)}</span>' for w in s["attributes"]["waypoints"])
        ring = "ring" if s["attributes"]["inOfficialRing"] else "bj"
        ring_tag = ('<span class="chip ring-chip">官方水环</span>' if s["attributes"]["inOfficialRing"]
                    else '<span class="chip bj-chip">滨江衔接</span>')
        water = f'<span class="chip">{esc(s["attributes"]["waterway"])}</span>'
        pause = f'<span class="meta-i">含暂停 {fmt_dur(s["pauseSec"])}</span>' if s["pauseSec"] else ""
        cards.append(f"""
<div class="seg-card" data-seq="{s['seq']}" data-ring="{ring}">
  <div class="card-main" role="button" tabindex="0">
    <div class="seq">{s['seq']}</div>
    <div class="card-body">
      <div class="card-title">{esc(a['name'])} → {esc(b['name'])} {conf}</div>
      <div class="meta">
        <span class="meta-i">用时 {fmt_dur(s['durationSec'])}</span>
        <span class="meta-i">均速 {fmt_kmh(s['lengthKm'], s['movingSec'])}</span>
        {pause}
      </div>
      <div class="chips">{water}{ring_tag}{wps}</div>
    </div>
    <div class="km"><b>{s['lengthKm']:.2f}</b><span>km</span></div>
  </div>
</div>""")

    interp_n = sum(1 for n in nodes_doc["nodes"] if n["confidence"] == "interpolated")
    anchor_n = len(nodes_doc["nodes"]) - interp_n
    corr_m = sum((s["attributes"].get("lengthCorrectionM") or 0) for s in segs)
    detour_note = (f"（已扣预估绕路 {-corr_m / 1000:.2f}km：洋泾港断头处沿河直连）"
                   if corr_m else "")

    page = TEMPLATE
    for key, val in {
        "__MAP_SVG__": map_svg,
        "__CARDS__": "".join(cards),
        "__TOTAL__": f"{total_km:.1f}",
        "__SEGCOUNT__": str(len(segs)),
        "__NODECOUNT__": str(len(nodes_doc["nodes"])),
        "__RING_KM__": f"{ring_km:.1f}",
        "__BJ_KM__": f"{bj_km:.1f}",
        "__ANCHOR_N__": str(anchor_n),
        "__INTERP_N__": str(interp_n),
        "__DETOUR_NOTE__": detour_note,
        "__GEN_AT__": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "__SRC_GPX__": esc(src.get("gpx", "—")),
        "__TRACK_KM__": f"{src.get('trackTotalKm', total_km):.2f}",
        "__OFFICIAL_KM__": str(src.get("officialRingKm", "12.5")),
    }.items():
        page = page.replace(key, val)
    return page


TEMPLATE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>陆家嘴水环 · 路线详情</title>
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; -webkit-tap-highlight-color: transparent; }
  body { font-family: -apple-system, "PingFang SC", "Microsoft YaHei", sans-serif;
         background: #F1EFE8; color: #2C2C2A; font-size: 14px; line-height: 1.6; }
  .page { max-width: 520px; margin: 0 auto; background: #FFFFFF; min-height: 100vh;
          box-shadow: 0 0 0 1px #E5E2D9; }
  header { padding: 18px 16px 14px; border-bottom: 1px solid #F1EFE8; }
  h1 { font-size: 18px; font-weight: 600; }
  .sub { font-size: 12px; color: #5F5E5A; margin-top: 2px; }
  .sumrow { display: flex; gap: 8px; margin-top: 12px; flex-wrap: wrap; }
  .stat { flex: 1; min-width: 80px; background: #F7F6F2; border-radius: 10px; padding: 8px 10px; }
  .stat b { font-size: 17px; font-weight: 600; display: block; }
  .stat span { font-size: 11px; color: #5F5E5A; }
  .stat.accent { background: #EEEDFE; }
  .stat.accent b { color: #3C3489; }
  .filters { display: flex; gap: 8px; padding: 12px 16px 4px; }
  .filter-chip { font-size: 12px; padding: 5px 12px; border-radius: 999px; border: 1px solid #D3D1C7;
                 background: #FFFFFF; color: #5F5E5A; cursor: pointer; }
  .filter-chip.on { background: #2C2C2A; color: #FFFFFF; border-color: #2C2C2A; }
  .mapbox { padding: 8px 12px 4px; }
  .mapbox svg { display: block; background: #F7F6F2; border-radius: 12px; }
  .seg-hit { fill: none; stroke: transparent; stroke-width: 12; cursor: pointer; }
  .seg-path { fill: none; stroke-width: 3.5; stroke-linecap: round; stroke-linejoin: round;
              pointer-events: none; transition: opacity .15s; }
  .seg-path.ring { stroke: __C_RING__; }
  .seg-path.bj { stroke: __C_BJ__; }
  .seg-g.active .seg-path { stroke-width: 5.5; }
  .seg-g.active .seg-path.ring { stroke: __C_RING_ACTIVE__; }
  .seg-g.active .seg-path.bj { stroke: __C_BJ_ACTIVE__; }
  .mapbox.has-active .seg-g:not(.active) .seg-path { opacity: .25; }
  .node-hit { fill: transparent; cursor: pointer; }
  .maplegend { display: flex; gap: 14px; padding: 8px 16px 0; font-size: 11px; color: #5F5E5A; }
  .maplegend i { display: inline-block; width: 14px; height: 3.5px; border-radius: 2px;
                 vertical-align: middle; margin-right: 5px; }
  .seclist { padding: 10px 12px 20px; display: flex; flex-direction: column; gap: 8px; }
  .seg-card { border: 1px solid #EAE7DE; border-radius: 12px; background: #FFFFFF;
              transition: border-color .15s, background .15s; }
  .seg-card.active { border-color: #7F77DD; background: #F8F7FE; }
  .card-main { display: flex; align-items: center; gap: 10px; padding: 11px 12px; cursor: pointer; }
  .seq { width: 26px; height: 26px; border-radius: 8px; background: #EEEDFE; color: #3C3489;
         font-size: 13px; font-weight: 600; display: flex; align-items: center;
         justify-content: center; flex-shrink: 0; }
  .seg-card[data-ring="bj"] .seq { background: #E1F5EE; color: #085041; }
  .card-body { flex: 1; min-width: 0; }
  .card-title { font-size: 13.5px; font-weight: 500; }
  .todo { font-size: 10.5px; color: #854F0B; background: #FAEEDA; border-radius: 4px;
          padding: 1px 5px; margin-left: 4px; white-space: nowrap; }
  .meta { font-size: 11.5px; color: #5F5E5A; margin-top: 1px; }
  .meta-i { margin-right: 10px; }
  .chips { margin-top: 5px; display: flex; flex-wrap: wrap; gap: 4px; }
  .chip { font-size: 10.5px; padding: 1px 7px; border-radius: 999px; background: #F1EFE8;
          color: #5F5E5A; }
  .ring-chip { background: #E6F1FB; color: #0C447C; }
  .bj-chip { background: #E1F5EE; color: #085041; }
  .wp { font-size: 10.5px; padding: 1px 7px; border-radius: 999px; background: #FFFFFF;
        color: #888780; border: 1px dashed #D3D1C7; }
  .km { text-align: right; flex-shrink: 0; }
  .km b { font-size: 19px; font-weight: 600; }
  .km span { font-size: 11px; color: #5F5E5A; margin-left: 1px; }
  footer { padding: 14px 16px 24px; font-size: 11px; color: #888780; border-top: 1px solid #F1EFE8; }
  footer p { margin-bottom: 4px; }
</style>
</head>
<body>
<div class="page">
  <header>
    <h1>陆家嘴水环 · 实测环线</h1>
    <div class="sub">闭环路线 · __NODECOUNT__ 节点 __SEGCOUNT__ 段 · 2026-10-07 勘路 GPS 实测</div>
    <div class="sumrow">
      <div class="stat"><b>__TOTAL__ km</b><span>总里程（分段之和）</span></div>
      <div class="stat accent"><b>__RING_KM__ km</b><span>官方水环段</span></div>
      <div class="stat"><b>__BJ_KM__ km</b><span>滨江衔接段</span></div>
    </div>
  </header>
  <div class="filters">
    <button class="filter-chip on" data-f="all">全部 __SEGCOUNT__ 段</button>
    <button class="filter-chip" data-f="ring">官方水环</button>
    <button class="filter-chip" data-f="bj">滨江衔接</button>
  </div>
  <div class="mapbox" id="mapbox">
    __MAP_SVG__
    <div class="maplegend">
      <span><i style="background:#378ADD"></i>官方水环段（张家浜/三八河/洋泾港）</span>
      <span><i style="background:#1D9E75"></i>滨江衔接（东岸绿道）</span>
    </div>
  </div>
  <div class="seclist">
    __CARDS__
  </div>
  <footer>
    <p>数据来源：__SRC_GPX__（华为运动健康导出，轨迹实测总里程 __TRACK_KM__ km；分段之和 __TOTAL__ km 为沿路可跑距离__DETOUR_NOTE__）。</p>
    <p>口径说明：官方《浦东新区陆家嘴水环管理若干规定》水环范围＝张家浜＋三八河＋洋泾港（河道 __OFFICIAL_KM__ km，不含滨江）；滨江段为衔接部分。</p>
    <p>可信度：__ANCHOR_N__ 个锚点节点由轨迹特征定位（吸附偏差 &lt;5m）；__INTERP_N__ 个插值节点位置待现场勘校。勘路数据来自骑行，路段属性（路面/灯光/设施）待补充。</p>
    <p>跑者路书 · M2 路线详情页原型 · 生成于 __GEN_AT__</p>
  </footer>
</div>
<script>
(function () {
  var cards = document.querySelectorAll('.seg-card');
  var groups = document.querySelectorAll('.seg-g');
  var mapbox = document.getElementById('mapbox');
  function setActive(seq) {
    mapbox.classList.add('has-active');
    groups.forEach(function (g) { g.classList.toggle('active', +g.dataset.seq === seq); });
    cards.forEach(function (c) { c.classList.toggle('active', +c.dataset.seq === seq); });
  }
  cards.forEach(function (c) {
    c.querySelector('.card-main').addEventListener('click', function () {
      setActive(+c.dataset.seq);
    });
  });
  groups.forEach(function (g) {
    g.addEventListener('click', function () {
      var seq = +g.dataset.seq;
      setActive(seq);
      var card = document.querySelector('.seg-card[data-seq="' + seq + '"]');
      if (card) card.scrollIntoView({ behavior: 'smooth', block: 'center' });
    });
  });
  document.querySelectorAll('.node-g').forEach(function (n) {
    n.addEventListener('click', function () {
      var seq = +n.dataset.seq;
      if (!seq) return;
      setActive(seq);
      var card = document.querySelector('.seg-card[data-seq="' + seq + '"]');
      if (card) card.scrollIntoView({ behavior: 'smooth', block: 'center' });
    });
  });
  document.querySelectorAll('.filter-chip').forEach(function (ch) {
    ch.addEventListener('click', function () {
      document.querySelectorAll('.filter-chip').forEach(function (x) { x.classList.remove('on'); });
      ch.classList.add('on');
      var f = ch.dataset.f;
      cards.forEach(function (c) {
        c.style.display = (f === 'all' || c.dataset.ring === f) ? '' : 'none';
      });
      groups.forEach(function (g) {
        var card = document.querySelector('.seg-card[data-seq="' + g.dataset.seq + '"]');
        g.style.display = (card && card.style.display === 'none') ? 'none' : '';
      });
    });
  });
})();
</script>
</body>
</html>
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nodes", required=True)
    ap.add_argument("--segments", required=True)
    ap.add_argument("--out", default="prototypes/route-detail.html")
    args = ap.parse_args()

    with open(args.nodes, encoding="utf-8") as f:
        nodes_doc = json.load(f)
    with open(args.segments, encoding="utf-8") as f:
        segs_doc = json.load(f)

    page = build(nodes_doc, segs_doc)
    # 颜色常量替换（模板里用占位符，避免与 CSS 花括号冲突）
    for key, val in {
        "__C_RING__": C_RING, "__C_RING_ACTIVE__": C_RING_ACTIVE,
        "__C_BJ__": C_BJ, "__C_BJ_ACTIVE__": C_BJ_ACTIVE,
    }.items():
        page = page.replace(key, val)

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"已生成: {args.out}  ({len(page) / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
