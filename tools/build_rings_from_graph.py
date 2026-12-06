#!/usr/bin/env python3
"""build_rings_from_graph.py — 第二阶段：河道图搜环 → 设计轨迹/节点/配置/GPX
环定义来自官方口径（新华/上海市政府发布），周长自行量算并与官方数比对"""
import json, math, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = json.load(open(os.path.join(ROOT, 'data/raw/pudong_rings/river_graph.json'), encoding='utf-8'))
rivers = G['rivers']
ROADS = [w for w in json.load(open(os.path.join(ROOT, 'data/raw/pudong_rings_osm.json'), encoding='utf-8'))['elements']
         if w.get('tags', {}).get('highway') and w.get('geometry')]

def hav(a, b, c, d):
    R = 6371000; r = math.pi/180
    x = math.sin((c-a)*r/2)**2 + math.cos(a*r)*math.cos(c*r)*math.sin((d-b)*r/2)**2
    return 2*R*math.atan2(math.sqrt(x), math.sqrt(1-x))

def poly_len(p):
    return sum(hav(p[i][0], p[i][1], p[i+1][0], p[i+1][1]) for i in range(len(p)-1))

# ── 河道切边：交点把每条河切成边 ──────────────────────────────
def along(p, pt):
    """pt 在折线上的近似弧长位置(m)"""
    best, bk = 1e18, 0
    d = 0.0
    for i in range(len(p)-1):
        dd = hav(p[i][0], p[i][1], pt[0], pt[1])
        if dd < best: best, bk = dd, d
        d += hav(p[i][0], p[i][1], p[i+1][0], p[i+1][1])
    return bk

junc_pts = {}
for a, b, lat, lon in G['junctions']:
    key = tuple(sorted([a, b]))
    junc_pts[key] = (lat, lon)

# 每条河：收集其上的交点，按弧长排序 → 边列表
edges = []  # (river, poly_slice, len_m)
for river, p in rivers.items():
    js = []
    for (a, b), pt in junc_pts.items():
        if a == river or b == river:
            js.append((along(p, pt), pt))
    js.sort()
    if not js: continue
    # 端点也切
    cuts = [0.0] + [x[0] for x in js] + [poly_len(p)]
    cuts = sorted(set(round(c) for c in cuts))
    for i in range(len(cuts)-1):
        lo, hi = cuts[i], cuts[i+1]
        if hi - lo < 80: continue  # 忽略 <80m 碎边
        # 截取弧长 [lo, hi] 的点列
        seg = [p[0]]; d = 0.0
        for k in range(len(p)-1):
            d2 = d + hav(p[k][0], p[k][1], p[k+1][0], p[k+1][1])
            if d2 >= lo and d <= hi:
                seg.append(p[k+1])
            d = d2
        seg.append(p[-1])
        # 清理
        out = [seg[0]]
        for q in seg[1:]:
            if hav(out[-1][0], out[-1][1], q[0], q[1]) > 2: out.append(q)
        edges.append({'river': river, 'poly': out, 'len': poly_len(out)})

print('切边后边数:', len(edges))
for e in edges: print('  %-5s %6.0fm %3d 点' % (e['river'], e['len'], len(e['poly'])))

# ── 环搜索：限河道集合的最大简单环 ────────────────────────────
def edge_key(e): return (e['river'], round(e['poly'][0][0], 5), round(e['poly'][0][1], 5), round(e['poly'][-1][0], 5), round(e['poly'][-1][1], 5))

def find_cycle(river_set, max_per_river=None):
    sub = [e for e in edges if e['river'] in river_set]
    # 端点匹配建邻接
    def node_of(pt): return (round(pt[0], 4), round(pt[1], 4))
    adj = defaultdict(list)
    for i, e in enumerate(sub):
        a, b = node_of(e['poly'][0]), node_of(e['poly'][-1])
        adj[a].append((i, b)); adj[b].append((i, a))
    # DFS 找最长简单环
    best = {'edges': None, 'len': 0}
    start_nodes = [n for n, lst in adj.items() if lst]
    for sn in list(adj.keys()):
        stack = [(sn, frozenset(), [sn], 0.0, [])]
        while stack:
            node, used_e, path, length, eids = stack.pop()
            if length > best['len'] and node == sn and used_e:
                best = {'edges': list(eids), 'len': length}
            for ei, nxt in adj[node]:
                if ei in used_e: continue
                if nxt == sn and len(eids) >= 2:
                    nl = length + sub[ei]['len']
                    if nl > best['len']:
                        best = {'edges': eids + [ei], 'len': nl}
                if nxt in path: continue
                if length + sub[ei]['len'] > 60000: continue  # 60km 上限防爆
                stack.append((nxt, used_e | {ei}, path + [nxt], length + sub[ei]['len'], eids + [ei]))
    if not best['edges']: return None
    # 拼接环折线
    cyc = []
    for ei in best['edges']:
        e = sub[ei]
        poly = e['poly']
        if cyc and hav(cyc[-1][0], cyc[-1][1], poly[0][0], poly[0][1]) > hav(cyc[-1][0], cyc[-1][1], poly[-1][0], poly[-1][1]):
            poly = poly[::-1]
        cyc.extend(poly if not cyc else poly[1:])
    return {'poly': cyc, 'len_m': best['len'], 'rivers_used': [sub[i]['river'] for i in best['edges']]}

sys.setrecursionlimit(10000)
from collections import defaultdict

RINGS = [
    {'id': 'huamu_ring', 'name': '花木水环', 'rivers': {'张家浜', '花木沟', '川杨河', '三八河'},
     'official_new_km': 6.6, 'target_km': 8.5, 'tol': 0.45,
     'status': '建设中（2026 官方口径：新建 6.6km）'},
    {'id': 'nanpu_ring', 'name': '南浦水环', 'rivers': {'白莲泾', '张家浜'},
     'official_new_km': 2.6, 'target_km': 4.5, 'tol': 0.5,
     'status': '枢纽连接环（官方口径：新建 2.6km，北起花木路西至白莲泾）'},
    {'id': 'shibo_ring', 'name': '世博水环', 'rivers': {'白莲泾', '大寨河', '北界河', '人民江', '三林塘港', '小黄浦'},
     'official_new_km': 22.3, 'target_km': 22.3, 'tol': 0.35,
     'status': '一期 2026 底竣工，二期 70%（2026-04 口径）'},
    {'id': 'zhangjiang_ring', 'name': '张江水环（一期）', 'rivers': {'川杨河', '横沔港', '吕家浜', '申江港', '沈家港', '中环运河'},
     'official_new_km': 18.5, 'target_km': 18.5, 'tol': 0.35,
     'status': '一期全面施工中，AI小镇示范段 2026-05 亮相，整体 2027-06 竣工'},
]

results = {}
for spec in RINGS:
    print('\n=== 搜环:', spec['name'], '===')
    c = find_cycle(spec['rivers'])
    if not c:
        print('  !! 未找到环'); continue
    km = c['len_m'] / 1000
    print('  周长（自测）: %.2f km | 使用河道: %s' % (km, '/'.join(sorted(set(c['rivers_used'])))))
    results[spec['id']] = {'spec': spec, 'cycle': c, 'km': km}

json.dump({k: {'poly': v['cycle']['poly'], 'km': v['km']} for k, v in results.items()},
          open(os.path.join(ROOT, 'data/raw/pudong_rings/cycles.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print('\n→ data/raw/pudong_rings/cycles.json')
