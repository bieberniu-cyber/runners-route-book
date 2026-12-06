#!/usr/bin/env python3
"""route_planner.py — 目标跑量路线规划引擎原型（跑者路书核心功能验证）

输入目标距离（如 8km）→ 从陆家嘴水环 28 段组合输出候选路线：
  ① 点对点弧段 A→B：|A→B| ≈ 目标，起点/终点选便利站点（地铁/公园门），返程靠公共交通
  ② 往返弧段 A→B→A：2×|A→B| ≈ 目标，原地折返，起点=终点
  ③ 整圈（target ≈ 环线全长）
  ④ 超额目标（target > 环线）：整圈 × n + 剩余里程往返段

评分 = 长度匹配度（主）＋ 起终点便利性 ＋ 沿途亮点密度
数据：data/processed/{nodes,segments}.json（2026-10-14 版，28 节点/28 段）
"""
import argparse
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NODES_F = os.path.join(ROOT, "data", "processed", "nodes.json")
SEGS_F = os.path.join(ROOT, "data", "processed", "segments.json")
POIS_DIR = os.path.join(ROOT, "data", "pois")

# ── 主题定义（POI 注册表按路线外置到 data/pois/<routeId>.json）────────────
THEMES = {
    "夜景": "夜间照明/灯光秀（水舞桥四季灯光、陆家嘴天际线、东岸夜景灯光带）",
    "日落": "西向观江（浦东东岸朝西，5-9 月日落方向）",
    "花季": "花卉观赏段（月季 4-5 月、樱花 3-4 月）",
    "亲子": "儿童友好/科普（公园、口袋花园、科技馆）",
    "补给": "咖啡/商业/便利店/驿站服务",
    "地标": "城市地标观景",
    "轮渡": "轮渡体验",
    "江景": "黄浦江开阔视野",
}

# ── 起终点便利性评分（数据已入库：data/access/<routeId>.json → nodes.json 的
#    access 字段，由 tools/merge_access.py 合并；本模块不再硬编码）──────────
DEFAULT_ACCESS = {"score": 1, "note": "沿线站点"}


def node_access(node):
    """取节点便利性；无则用路线 default（nodes_doc.accessDefault）或全局默认"""
    return node.get("access") or DEFAULT_ACCESS


# 亮点节点类型（计入沿途亮点密度）
HIGHLIGHT_TYPES = {"landmark", "bridge", "ferry", "entrance", "park_gate"}


def load_pois(route_id):
    """按路线加载 POI 注册表 data/pois/<routeId>.json；无则返回空列表"""
    path = os.path.join(POIS_DIR, f"{route_id}.json")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def poi_ranges(nodes, cum, pois):
    """POI 节点引用 → 修正后里程区间 [(poi, fromKm, toKm)]（与弧段评分同口径）

    跳过 nodeFrom 不在本路线节点表中的 POI（跨路线注册表防御）。
    """
    idx = {n["_id"]: i for i, n in enumerate(nodes)}
    out = []
    for p in pois:
        if p["nodeFrom"] not in idx:
            continue
        j = idx.get(p.get("nodeTo", p["nodeFrom"]), idx[p["nodeFrom"]])
        i = idx[p["nodeFrom"]]
        lo, hi = min(cum[i], cum[j]), max(cum[i], cum[j])
        pad = p.get("padKm", 0.0)
        out.append((p, lo - pad, hi + pad))
    return out


def theme_hits(ranges, from_km, to_km, themes, poi_filter=None, total=None):
    """弧段覆盖的主题 POI（按里程排序）

    from_km–to_km 为沿环线行进方向的区间（to_km 可能 > total，表示跨越 0km 断点）；
    断点两侧分别匹配，避免漏计。
    """
    hits = []
    for p, lo, hi in ranges:
        if poi_filter and not any(f in p["name"] for f in poi_filter):
            continue
        if not poi_filter and themes and not (set(p["themes"]) & set(themes)):
            continue
        covered = (from_km < hi and to_km > lo)
        if not covered and total and to_km > total:
            covered = (from_km < hi + total and to_km - total > lo)
        if covered:
            hits.append(p)
    return sorted(hits, key=lambda p: p["nodeFrom"])


def theme_coverage(hits, themes):
    """请求主题中被覆盖的数量 / 请求主题数"""
    if not themes:
        return 1.0
    covered = set()
    for p in hits:
        covered |= (set(p["themes"]) & set(themes))
    return len(covered) / len(set(themes))


def load(nodes_f=None, segs_f=None):
    ndoc = json.load(open(nodes_f or NODES_F, encoding="utf-8"))
    sdoc = json.load(open(segs_f or SEGS_F, encoding="utf-8"))
    return (ndoc["nodes"], sdoc["segments"], ndoc.get("routeName", ""),
            ndoc.get("isLoop", True), ndoc.get("routeId", ""))


def build_ring(nodes, segs):
    """返回 (cum, total)：cum[i]=node[i] 到 node[0] 的累计里程；total=路线全长

    环线：分段链回到起点，cum 有 n+1 项（cum[n]=total，含闭合段）；
    线性路线：链到末节点终止，cum 有 n 项（不闭环）。
    """
    by_from = {s["fromNode"]: s for s in segs}
    start = nodes[0]["_id"]
    cum = [0.0]
    cur = start
    seen = {start}
    for _ in range(len(segs)):
        s = by_from.get(cur)
        if s is None:
            break
        # 环线允许最后一段回到起点（start 已在 seen 中属正常闭环）；
        # 其余重复到访视为数据异常，终止
        if s["toNode"] in seen and s["toNode"] != start:
            break
        cum.append(cum[-1] + s["lengthKm"])
        seen.add(s["toNode"])
        cur = s["toNode"]
    return cum, cum[-1]


def arc_len(cum, total, i, j, is_loop=True):
    """node[i] → node[j] 沿路线行进方向的弧长（i≠j）；i==j 时为整圈/全线

    线性路线不支持跨越端点的环绕弧（j<=i 时返回 None，由调用方跳过）。
    """
    if i == j:
        return total
    if not is_loop and j < i:
        return None
    return cum[j] - cum[i] if j > i else total + cum[j] - cum[i]


def enumerate_arcs(nodes, cum, total, target, kind, themes=None, poi_filter=None,
                   ranges=None, is_loop=True, pois=None):
    """枚举所有弧段，返回按评分排序的候选（含主题覆盖）

    is_loop=False（线性路线）时：不支持 loop 类；i→j 仅允许 j>i（不跨端点环绕）。
    pois：路线 POI 注册表（缺省时按 nodes 的 routeId 推断，推断不到则为空）。
    """
    themes = themes or []
    if ranges is None:
        if pois is None:
            route_id = nodes[0].get("routeId") if nodes else None
            pois = load_pois(route_id) if route_id else []
        ranges = poi_ranges(nodes, cum, pois)
    n = len(nodes)
    tol = max(0.3, 0.06 * target)  # 容忍带宽
    cands = []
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
            diff = abs(eff - target)
            if diff > tol:
                continue
            # 弧段里程区间（环线可能跨 0km 断点，to_km > total；线性路线不会）
            if j > i:
                k_from, k_to = cum[i], cum[j]
            elif kind == "loop":
                k_from, k_to = 0.0, total
            else:
                k_from, k_to = cum[i], total + cum[j]
            hits = theme_hits(ranges, k_from, k_to, themes, poi_filter, total)
            # 起终点便利性：点对点取两端均值；往返的起点=终点，按起点计（折返点单列）
            ai = node_access(nodes[i])
            aj = node_access(nodes[j])
            if kind == "outback":
                access = ai["score"]
                access_note = f"{ai['note']}（折返点：{nodes[j]['name']}）"
            else:
                access = (ai["score"] + aj["score"]) / 2
                access_note = ai["note"] if ai["score"] >= aj["score"] else aj["note"]
            # 沿途亮点（弧段经过的节点，不含起点；往返折返腿亮点相同不重复计）
            idxs = list(range(i, j)) if j > i else list(range(i, n)) + list(range(0, j))
            hl = [nodes[k]["name"] for k in idxs
                  if nodes[k]["type"] in HIGHLIGHT_TYPES]
            match = max(0.0, 1 - diff / tol)
            if themes or poi_filter:
                cov = theme_coverage(hits, themes)
                score = cov * 150 + len(hits) * 12 + match * 100 + access * 10 + len(hl) * 2
            else:
                score = match * 100 + access * 10 + len(hl) * 2
            cands.append({
                "kind": kind, "from": i, "to": j,
                "arcKm": round(L, 3), "effKm": round(eff, 3),
                "diffKm": round(diff, 3),
                "access": access, "accessNote": access_note,
                "highlights": hl, "score": round(score, 1),
                "themeHits": [{"name": p["name"], "themes": p["themes"],
                               "confidence": p["confidence"]} for p in hits],
                "themeCoverage": round(theme_coverage(hits, themes), 2) if themes else None,
            })
    cands.sort(key=lambda c: -c["score"])
    # 整圈候选去重：同一环线从不同起点出发是同一路线，只保留便利性最高的一个
    seen_loop = False
    deduped = []
    for c in cands:
        if c["kind"] == "loop":
            if seen_loop:
                continue
            seen_loop = True
        deduped.append(c)
    cands = deduped
    return cands, tol


def fmt_time(km, pace_sec):
    sec = km * pace_sec
    return f"{int(sec // 60)}:{int(sec % 60):02d}"


def describe(nodes, c, pace):
    a, b = nodes[c["from"]], nodes[c["to"]]
    idxs = list(range(c["from"], c["to"])) if c["to"] > c["from"] else \
        list(range(c["from"], len(nodes))) + list(range(0, c["to"]))
    path = [nodes[k]["name"] for k in idxs] + [b["name"]]
    if c["kind"] == "outback":
        path = path + list(reversed(path[:-1]))
        path = path[:1] + path[1:]  # 保持 A→B→A
    return {
        "kind": {"p2p": "点对点", "outback": "往返", "loop": "整圈"}[c["kind"]],
        "from": a["name"], "to": b["name"],
        "distanceKm": c["effKm"], "diffKm": c["diffKm"],
        "estTime": fmt_time(c["effKm"], pace),
        "accessNote": c["accessNote"],
        "highlights": c["highlights"],
        "themeHits": c.get("themeHits", []),
        "themeCoverage": c.get("themeCoverage"),
        "path": path,
        "score": c["score"],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", type=float, default=None, help="目标距离 km（主题模式下缺省 8）")
    ap.add_argument("--pace", type=int, default=330, help="配速 秒/km（默认 330=5:30）")
    ap.add_argument("--top", type=int, default=5, help="每类输出候选数")
    ap.add_argument("--start", default=None, help="限定起点节点名（模糊匹配）")
    ap.add_argument("--theme", default=None,
                    help="主题（逗号分隔）：" + "、".join(THEMES.keys()))
    ap.add_argument("--poi", default=None, help="指定 POI 名（逗号分隔，模糊匹配，优先于 --theme）")
    ap.add_argument("--nodes", default=None, help="路线 nodes.json 路径（缺省=陆家嘴水环）")
    ap.add_argument("--segments", default=None, help="路线 segments.json 路径（缺省=陆家嘴水环）")
    ap.add_argument("--out", default=None, help="结果 JSON 输出路径")
    args = ap.parse_args()

    themes = [t.strip() for t in args.theme.split(",")] if args.theme else []
    unknown = [t for t in themes if t not in THEMES]
    if unknown:
        print(f"未知主题：{unknown}；可用主题：{'、'.join(THEMES.keys())}")
        sys.exit(1)
    poi_filter = [t.strip() for t in args.poi.split(",")] if args.poi else None
    theme_mode = bool(themes or poi_filter)
    if args.target is None:
        args.target = 8.0 if theme_mode else None
    if args.target is None:
        print("错误：未指定 --target（主题模式下缺省 8km）")
        sys.exit(1)

    nodes, segs, route_name, is_loop, route_id = load(args.nodes, args.segments)
    cum, total = build_ring(nodes, segs)
    tol = max(0.3, 0.06 * args.target)
    pois = load_pois(route_id) if route_id else []
    print(f"POI 注册表：data/pois/{route_id}.json（{len(pois)} 个）")
    desc = []
    if poi_filter:
        desc.append(f"POI={args.poi}")
    if themes:
        desc.append(f"主题={args.theme}（{'；'.join(THEMES[t] for t in themes)}）")
    print(f"路线：{route_name}")
    shape = "环线" if is_loop else "线性路线"
    print(f"{shape}全长 {total:.2f}km ｜ {len(nodes)} 节点 {len(segs)} 段 ｜ 目标 {args.target}km"
          f"（容忍 ±{tol:.2f}km）｜ 配速 {args.pace // 60}:{args.pace % 60:02d}/km"
          + (f"\n{' ｜ '.join(desc)}" if desc else "") + "\n")

    # 主题模式下若无 POI 命中，提前提示
    ranges = None
    if theme_mode:
        ranges = poi_ranges(nodes, cum, pois)
        n_avail = len(theme_hits(ranges, 0, total, themes, poi_filter))
        if n_avail == 0:
            avail = "、".join(p["name"] for p in pois) or "（本路线无 POI 注册表）"
            print(f"⚠️ 全线未找到匹配 POI；本路线可用 POI：{avail}")
            sys.exit(1)
        print(f"匹配到 {n_avail} 个相关 POI："
              f"{'、'.join(p['name'] for p in theme_hits(ranges, 0, total, themes, poi_filter))}\n")

    if is_loop:
        kinds = ["p2p", "outback"] + (["loop"] if abs(total - args.target) <= tol else [])
        if args.target > total * 1.05:
            kinds = ["loop"]
    else:
        # 线性路线：只有点对点与往返；目标超过全线时给出提示
        kinds = ["p2p", "outback"]
        if args.target > total * 1.05:
            print(f"⚠️ 目标 {args.target}km 超过全线 {total:.2f}km，"
                  f"仅能给出 ≤{total:.2f}km 的点对点/往返候选\n")

    all_results = []
    for kind in kinds:
        cands, _ = enumerate_arcs(nodes, cum, total, args.target, kind, themes,
                                  poi_filter, ranges, is_loop, pois)
        if args.start:
            cands = [c for c in cands
                     if args.start in nodes[c["from"]]["name"] or args.start in nodes[c["to"]]["name"]]
        cands = cands[:args.top]
        if not cands:
            continue
        label = {"p2p": "点对点（返程靠公共交通）", "outback": "往返（原地折返）", "loop": "整圈"}[kind]
        print(f"── {label} " + "─" * 40)
        for c in cands:
            d = describe(nodes, c, args.pace)
            cov = f" 覆盖{c['themeCoverage'] * 100:.0f}%" if c["themeCoverage"] is not None else ""
            print(f"  [{d['distanceKm']:5.2f}km 偏差{d['diffKm']:+.2f} 预计{d['estTime']}{cov}] "
                  f"{d['from']} → {d['to']}")
            if c["themeHits"]:
                seq = " → ".join(f"{p['name']}({'✓' if p['confidence'] == 'verified' else '约'})"
                                 for p in c["themeHits"])
                print(f"        主题动线：{seq}")
            hl = "、".join(d["highlights"][:6]) + ("…" if len(d["highlights"]) > 6 else "")
            print(f"        亮点：{hl or '—'}｜{d['accessNote']}")
            all_results.append(d)
        print()

    # 超额目标提示
    if args.target > total * 1.05:
        n_full = int(args.target // total)
        rem = args.target - n_full * total
        print(f"── 超额目标 " + "─" * 40)
        print(f"  建议：整圈 ×{n_full}（{n_full * total:.1f}km）+ 往返段 {rem:.1f}km"
              f"（任选起点出发 {rem / 2:.1f}km 处折返）")

    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump({"targetKm": args.target, "paceSecPerKm": args.pace,
                       "ringTotalKm": round(total, 3), "candidates": all_results},
                      f, ensure_ascii=False, indent=1)
        print(f"已写出: {args.out}")


if __name__ == "__main__":
    main()
