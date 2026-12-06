#!/usr/bin/env python3
"""build_huamu_ring.py — 花木水环（用户改线版）：北界花木路经2号门 + 东界罗山路 + 南界川杨河 + 西界花木沟
轨迹=道路/河道中心线推算，全部 approx，待实跑校准"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
roads = json.load(open(os.path.join(ROOT, 'data/raw/huamu_roads.json'), encoding='utf-8'))['elements']
rivers = json.load(open(os.path.join(ROOT, 'data/raw/pudong_waterways_all.json'), encoding='utf-8'))['elements']

def hav(a, b, c, d):
    R = 6371000; r = math.pi/180
    x = math.sin((c-a)*r/2)**2 + math.cos(a*r)*math.cos(c*r)*math.sin((d-b)*r/2)**2
    return 2*R*math.atan2(math.sqrt(x), math.sqrt(1-x))

def poly_len(p):
    return sum(hav(p[i][0], p[i][1], p[i+1][0], p[i+1][1]) for i in range(len(p)-1))

def stitch_same_name(polys):
    if len(polys) == 1: return polys[0]
    chain = list(polys[0])
    rest = polys[1:]
    changed = True
    while rest and changed:
        changed = False
        h, t = chain[0], chain[-1]
        for i, p in enumerate(rest):
            if hav(h[0], h[1], p[0][0], p[0][1]) < 20: chain = p[::-1] + chain; rest.pop(i); changed = True; break
            if hav(h[0], h[1], p[-1][0], p[-1][1]) < 20: chain = p + chain; rest.pop(i); changed = True; break
            if hav(t[0], t[1], p[0][0], p[0][1]) < 20: chain = chain + p; rest.pop(i); changed = True; break
            if hav(t[0], t[1], p[-1][0], p[-1][1]) < 20: chain = chain + p[::-1]; rest.pop(i); changed = True; break
    out = [chain[0]]
    for p in chain[1:]:
        if hav(out[-1][0], out[-1][1], p[0], p[1]) > 2: out.append(p)
    return out

def named(name, pool):
    return [ [ (p['lat'], p['lon']) for p in w['geometry'] ] for w in pool if w.get('tags', {}).get('name') == name ]

def cut_by_box(p, lat_min, lat_max, lon_min, lon_max):
    """截取折线在 box 内的段（近似：保留 box 内点及进入/离开过渡点）"""
    inside = [ (lat_min <= a <= lat_max and lon_min <= b <= lon_max) for a, b in p ]
    best, cur = [], []
    for i, ok in enumerate(inside):
        if ok: cur.append(p[i])
        else:
            if len(cur) > poly_len(best or []): best = cur
            cur = []
    if len(cur) > len(best): best = cur
    return best if len(best) >= 2 else []

# ── 提取四界 ──────────────────────────────────────────────
huamu_rd = stitch_same_name(named('花木路', roads))
fangdian = stitch_same_name(named('芳甸路', roads))
luoshan  = stitch_same_name(named('罗山路', roads))
chuanyang = stitch_same_name([ [(p['lat'],p['lon']) for p in w['geometry']] for w in rivers if w.get('tags',{}).get('name')=='川杨河' ])
huamugou = stitch_same_name([ [(p['lat'],p['lon']) for p in w['geometry']] for w in rivers
                             if not w['tags'].get('name') and w['tags'].get('waterway')=='canal'
                             and len(w['geometry'])>1
                             and 31.19 < min(p['lat'] for p in w['geometry']) and max(p['lat'] for p in w['geometry']) < 31.215
                             and 121.53 < (sum(p['lon'] for p in w['geometry'])/len(w['geometry'])) < 121.56
                             and (max(p['lat'] for p in w['geometry'])-min(p['lat'] for p in w['geometry'])) > (max(p['lon'] for p in w['geometry'])-min(p['lon'] for p in w['geometry'])) ])

def show(n, p):
    if not p or len(p) < 2: print('%-6s 缺失' % n); return
    lats = [x[0] for x in p]; lons = [x[1] for x in p]
    print('%-6s %5.2fkm %3d点  lat %.4f~%.4f lon %.4f~%.4f' % (n, poly_len(p)/1000, len(p), min(lats), max(lats), min(lons), max(lons)))

show('花木路', huamu_rd); show('芳甸路', fangdian); show('罗山路', luoshan); show('川杨河', chuanyang); show('花木沟', huamugou)

# ── 截段 ─────────────────────────────────────────────────
# 北界：花木路 芳甸路口→东（lon 上限取罗山路）
north = cut_by_box(huamu_rd, 31.218, 31.228, 121.540, 121.580)
# 西界：花木沟 全段（川杨河→张家浜）
west = huamugou
# 南界：川杨河 花木沟口→罗山路口（lon 121.545→121.575，lat 31.195~31.205）
south = cut_by_box(chuanyang, 31.193, 31.207, 121.543, 121.580)
show('北界', north); show('西界', west); show('南界', south)

# 东界：罗山路（花木路→川杨河）
east = cut_by_box(luoshan, 31.19, 31.23, 121.560, 121.585)
show('东界', east)

json.dump({'north': north, 'east': east, 'south': south, 'west': west},
          open(os.path.join(ROOT, 'data/raw/pudong_rings/huamu_legs.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print('→ data/raw/pudong_rings/huamu_legs.json')
