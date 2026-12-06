#!/usr/bin/env python3
"""stitch_dongan.py — 合并南北两段 OSM way，缝合为东岸绿道连续路径

数据源：
  data/raw/dongan_greenway.json     北段采集（bbox 南界 31.160，杨浦大桥→后滩）
  data/raw/dongan_south_ways.json   南段补采（bbox 31.115-31.195，后滩→闵行区界）
两集在 31.16-31.196 有重叠 way，按 way id 去重后缝合。

缝合策略：从最北端点起贪心续接——端点就近连接（400m 内容许小缺口补直线），
优先向南、优先方向连续；并行重复道（三道）自然被"方向连续+就近"规则择优。
输出：data/raw/dongan_stitched.json（[[lat,lon],...]）
"""
import json
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_NORTH = os.path.join(ROOT, "data", "raw", "dongan_greenway.json")
SRC_SOUTH = os.path.join(ROOT, "data", "raw", "dongan_south_ways.json")
OUT = os.path.join(ROOT, "data", "raw", "dongan_stitched.json")

KX, KY = 95163.0, 110540.0
NAMES = ("东岸绿道", "滨江大道")
HW_OK = ("footway", "path", "cycleway", "pedestrian")


def dm(a, b):
    return math.hypot((b[0] - a[0]) * KY, (b[1] - a[1]) * KX)


def load_merged():
    """合并两源 way，按 id 去重；只保留步行/骑行道类且命名匹配的"""
    seen = {}
    for path in (SRC_NORTH, SRC_SOUTH):
        if not os.path.exists(path):
            print(f"⚠️ 缺少 {path}")
            continue
        d = json.load(open(path, encoding="utf-8"))
        for w in d.get("elements", []):
            t = w.get("tags", {})
            if t.get("highway") not in HW_OK or t.get("name") not in NAMES:
                continue
            g = [(p["lat"], p["lon"]) for p in w.get("geometry", [])]
            if len(g) < 2:
                continue
            seen[w["id"]] = {"name": t["name"], "pts": g,
                             "len": sum(dm(g[i], g[i + 1]) for i in range(len(g) - 1))}
    return list(seen.values())


def stitch(ways, link_tol=400.0):
    used = [False] * len(ways)
    ends = []
    for i, w in enumerate(ways):
        ends.append((w["pts"][0][0], i, False))
        ends.append((w["pts"][-1][0], i, True))
    ends.sort(reverse=True)
    _, i0, rev0 = ends[0]
    used[i0] = True
    w0 = ways[i0]
    chain = list(reversed(w0["pts"])) if rev0 else list(w0["pts"])
    total = w0["len"]
    heading = None

    while True:
        cur = chain[-1]
        best = None
        for i, w in enumerate(ways):
            if used[i]:
                continue
            for rev in (False, True):
                p = w["pts"][-1] if rev else w["pts"][0]
                dd = dm(cur, p)
                if dd > link_tol:
                    continue
                far = w["pts"][0] if rev else w["pts"][-1]
                south = (cur[0] - far[0]) * KY
                if south < -300:  # 明显向北的续接（并行回头道）跳过
                    continue
                cont = 0.0
                if heading:
                    hn = math.hypot(*heading)
                    if hn > 0:
                        hx, hy = heading[0] / hn, heading[1] / hn
                        vx, vy = (far[1] - cur[1]) * KX, (far[0] - cur[0]) * KY
                        nv = math.hypot(vx, vy) or 1.0
                        cont = (hx * vx + hy * vy) / nv
                score = dd - max(0.0, south) * 0.3 + cont * 40.0 - w["len"] * 0.02
                if best is None or score < best[0]:
                    best = (score, i, rev, far, dd)
        if best is None:
            break
        _, i, rev, far, dd = best
        used[i] = True
        w = ways[i]
        g = list(reversed(w["pts"])) if rev else list(w["pts"])
        if dd > 1.0:
            chain.append(g[0])
            total += dd
        chain.extend(g[1:])
        total += sum(dm(g[k], g[k + 1]) for k in range(len(g) - 1))
        heading = ((far[1] - cur[1]) * KX, (far[0] - cur[0]) * KY)

    return chain, total, used


def remove_loops(pts, tol=60.0, window_m=900.0):
    """去除"出去又回来"的尖刺（线性绿道无合法折返）

    从起点顺序保留点；若新点与已保留的某个"近期"点距离 < tol，
    说明中间那段是无效往返，截断到匹配点后继续。
    """
    out = [pts[0]]
    out_cum = [0.0]
    for p in pts[1:]:
        # 从尾部向前找匹配（只在 window_m 范围内）
        i = len(out) - 1
        acc = 0.0
        match = None
        while i >= 0 and acc < window_m:
            if dm(p, out[i]) < tol:
                match = i
                break
            if i > 0:
                acc += dm(out[i], out[i - 1])
            i -= 1
        if match is not None and match < len(out) - 1:
            # 截断到匹配点（消掉中间往返），再并入当前点
            out = out[:match + 1]
            out_cum = out_cum[:match + 1]
        out.append(p)
        out_cum.append(out_cum[-1] + dm(out[-2], p))
    removed = len(pts) - len(out)
    return out, removed


def main():
    ways = load_merged()
    print(f"合并去重后 {len(ways)} 条 way，几何总长 "
          f"{sum(w['len'] for w in ways) / 1000:.2f} km")
    chain, total, used = stitch(ways)
    n_used = sum(1 for u in used if u)
    print(f"缝合 {n_used} 条 → {len(chain)} 点，路径长 {total / 1000:.2f} km")
    print(f"起点 ({chain[0][0]:.5f},{chain[0][1]:.5f}) → "
          f"终点 ({chain[-1][0]:.5f},{chain[-1][1]:.5f})")
    chain, n_removed = remove_loops(chain)
    total2 = sum(dm(chain[i], chain[i + 1]) for i in range(len(chain) - 1))
    print(f"去尖刺后 {len(chain)} 点（移除 {n_removed} 点），路径长 {total2 / 1000:.2f} km"
          f"（缩短 {(total - total2) / 1000:.2f} km）")
    unused = [ways[i] for i in range(len(ways)) if not used[i]]
    print(f"未入链 {len(unused)} 条（并行重复道/支线，合计 "
          f"{sum(w['len'] for w in unused) / 1000:.2f} km）:")
    for w in sorted(unused, key=lambda x: -x["len"])[:10]:
        print(f"  {w['name']} ({w['pts'][0][0]:.4f},{w['pts'][0][1]:.4f})→"
              f"({w['pts'][-1][0]:.4f},{w['pts'][-1][1]:.4f}) {w['len']:.0f}m")
    json.dump(chain, open(OUT, "w", encoding="utf-8"))
    print(f"✓ 已写出 {OUT}")


if __name__ == "__main__":
    main()
