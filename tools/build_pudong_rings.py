#!/usr/bin/env python3
"""build_pudong_rings.py — 浦东五环水脉：从 OSM 河道中心线自动构建环线设计轨迹
方法（严格自测）：河道 way 缝合 → 交点建图 → 按官方河道集合搜环 → 量算周长对官方口径
轨迹为河道中心线推算（步道贴岸，横向偏差估 10~20m），全部标 approx 待实跑"""
import json, math, os, sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'data/raw/pudong_rings_osm.json')
OUT_DIR = os.path.join(ROOT, 'data/raw/pudong_rings')
os.makedirs(OUT_DIR, exist_ok=True)

def hav(a, b, c, d):
    R = 6371000; r = math.pi/180
    x = math.sin((c-a)*r/2)**2 + math.cos(a*r)*math.cos(c*r)*math.sin((d-b)*r/2)**2
    return 2*R*math.atan2(math.sqrt(x), math.sqrt(1-x))

def poly_len(p):
    return sum(hav(p[i][0], p[i][1], p[i+1][0], p[i+1][1]) for i in range(len(p)-1))

def seg_int(p1, p2, p3, p4):
    """线段相交（米坐标近似，区域小）"""
    K = 111000.0
    ax, ay = (p1[1]-121.45)*K*math.cos(31.2*math.pi/180), (p1[0]-31.1)*K
    bx, by = (p2[1]-121.45)*K*math.cos(31.2*math.pi/180), (p2[0]-31.1)*K
    cx, cy = (p3[1]-121.45)*K*math.cos(31.2*math.pi/180), (p3[0]-31.1)*K
    dx, dy = (p4[1]-121.45)*K*math.cos(31.2*math.pi/180), (p4[0]-31.1)*K
    d = (bx-ax)*(dy-cy) - (by-ay)*(dx-cx)
    if abs(d) < 1e-9: return None
    t = ((cx-ax)*(dy-cy) - (cy-ay)*(dx-cx)) / d
    u = ((cx-ax)*(by-ay) - (cy-ay)*(bx-ax)) / d
    if -0.02 <= t <= 1.02 and -0.02 <= u <= 1.02:
        x, y = ax + t*(bx-ax), ay + t*(by-ay)
        return (y/K + 31.1, x/(K*math.cos(31.2*math.pi/180)) + 121.45)
    return None

# ── 1. 按河名聚合 + 缝合 ─────────────────────────────────────
data = json.load(open(SRC, encoding='utf-8'))
by_river = defaultdict(list)
for w in data['elements']:
    t = w.get('tags', {})
    if t.get('waterway') and t.get('name') and w.get('geometry'):
        by_river[t['name']].append([(p['lat'], p['lon']) for p in w['geometry']])

def stitch(polys):
    """贪心按端点拼接为最长链"""
    if not polys: return []
    used = [False]*len(polys)
    chain = list(polys[0]); used[0] = True
    def ends(c): return c[0], c[-1]
    for _ in range(len(polys)):
        h, t = ends(chain)
        best = None
        for i, p in enumerate(polys):
            if used[i]: continue
            ph, pt = p[0], p[-1]
            for cand, rev in ((ph, False), (pt, True)):
                for anchor, at_end in ((h, False), (t, True)):
                    if hav(anchor[0], anchor[1], cand[0], cand[1]) < 15:
                        best = (i, rev, at_end); break
                if best: break
            if best: break
        if not best: break
        i, rev, at_end = best
        seg = polys[i][::-1] if rev else polys[i]
        chain = (seg + chain) if at_end else (chain + seg) if not rev else (chain + seg)
        if rev and not at_end: chain = seg + chain
        used[i] = True
    # 简化：去掉重复近点
    out = [chain[0]]
    for p in chain[1:]:
        if hav(out[-1][0], out[-1][1], p[0], p[1]) > 1: out.append(p)
    return out

rivers = {}
for name, polys in by_river.items():
    chain = stitch(polys)
    if len(chain) >= 2:
        rivers[name] = chain
print('河道缝合：')
for n, c in sorted(rivers.items()):
    print('  %-6s %5d 点 %6.2f km' % (n, len(c), poly_len(c)/1000))

# ── 2. 河道两两交点 ──────────────────────────────────────────
names = list(rivers)
junctions = []  # (riverA, riverB, lat, lon)
for i in range(len(names)):
    for j in range(i+1, len(names)):
        A, B = rivers[names[i]], rivers[names[j]]
        if poly_len(A) == 0 or poly_len(B) == 0: continue
        # 粗筛：端点/中点接近
        dmin = min(hav(p[0], p[1], q[0], q[1]) for p in (A[0], A[-1]) for q in (B[0], B[-1]))
        step = max(1, len(A)//40)
        As = A[::step]; Bs = B[::max(1, len(B)//40)]
        found = None
        for a in range(len(As)-1):
            for b in range(len(Bs)-1):
                x = seg_int(As[a], As[a+1], Bs[b], Bs[b+1])
                if x:
                    d = min(hav(x[0], x[1], p[0], p[1]) for p in A) 
                    found = x; break
            if found: break
        if found:
            junctions.append((names[i], names[j], found[0], found[1]))
            print('交点: %s × %s @ (%.5f, %.5f)' % (names[i], names[j], found[0], found[1]))

json.dump({'rivers': {k: v for k, v in rivers.items()}, 'junctions': junctions},
          open(os.path.join(OUT_DIR, 'river_graph.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print('\n→ data/raw/pudong_rings/river_graph.json（河道图，供环搜索）')
