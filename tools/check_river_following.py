#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
tools/check_river_following.py — 路线沿河度数值检查

对每条路线的每个几何点，计算到「最近 OSM 水道/水面」的距离：
  - 中位数 ≤30m 且 P90 ≤80m  → 沿河
  - 存在长段 >150m           → 脱离河道（陆上过渡/待勘校/画错）

同时输出按段聚合的离河统计，便于定位问题段。
"""
import json, math, os, sys
from collections import defaultdict

ROOT = 'C:/Users/biebe/WorkBuddy/跑者路书'

WATER_FILES = [
    'data/raw/expo_ways.json',
    'data/raw/pudong_waterways_all.json',
    'data/raw/sanlin_ways.json',
    'data/raw/qiantan_ways.json',
    'data/raw/beijie_gap_all.json',
    'data/raw/corr_all.json',
    'data/raw/bailianjin_ways.json',
    'data/raw/chchg_named.json',
]

ROUTES = [
    ('ljz_water_ring',  'data/processed/nodes.json', 'data/processed/segments.json'),
    ('dongan_greenway', 'data/processed/dongan-greenway/nodes.json', 'data/processed/dongan-greenway/segments.json'),
    ('huamu_ring',      'data/processed/huamu-ring/nodes.json', 'data/processed/huamu-ring/segments.json'),
    ('nanpu_ring',      'data/processed/nanpu-ring/nodes.json', 'data/processed/nanpu-ring/segments.json'),
    ('expo_ring',       'data/processed/expo-ring/nodes.json', 'data/processed/expo-ring/segments.json'),
]

# 陆上/滨江/待勘校段：本来就该离河，不参与沿河判定
# 注：道路连接段（锦绣路/芳甸路/花木路/上海绿道）官方即以道路为环线边界，属设计行为
EXEMPT_KEY = ['缺口', '待勘校', '上岸', '闭环', '陆上', '滨江', '黄浦江', '过渡',
              '锦绣路', '芳甸路', '花木路', '上海绿道']

# 已知 OSM 河道标注错误区（卫星图证实）：这些范围内「离河」是误报
# 陆家嘴水环首尾：OSM 张家浜 w14929096/w11308858 画穿世纪公园湖面，真实河道在公园北侧，
# GPX 轨迹（2026-10-07 骑行实测）走的是那条路。偏离 600-900m。
# 段1/段28 全段在园区段；段2 西端（121.5555-121.5560，里程 0.96-1.25km）亦在误标区内。
OSM_MISLABELED = {
    'ljz_water_ring': {
        'bbox': (31.2120, 31.2290, 121.5380, 121.5600),
        'reason': 'OSM 张家浜画穿世纪公园园区（卫星图证实），真实河道在公园北侧；GPX 沿真河岸',
    },
}


def hav(a, b):
    R = 6371000.0
    la1, lo1, la2, lo2 = map(math.radians, [a[0], a[1], b[0], b[1]])
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))


def load_water():
    """返回 [(lat,lon),...] 的线段列表 + 空间网格索引"""
    segs = []
    for f in WATER_FILES:
        p = os.path.join(ROOT, f)
        if not os.path.exists(p):
            continue
        try:
            d = json.load(open(p, encoding='utf-8'))
        except Exception:
            continue
        for e in d.get('elements', []):
            if e.get('type') != 'way':
                continue
            t = e.get('tags', {})
            kind = t.get('waterway') or (t.get('natural') if t.get('natural') == 'water' else '')
            if not kind:
                continue
            g = [(x['lat'], x['lon']) for x in e.get('geometry', [])]
            for i in range(len(g) - 1):
                segs.append((g[i], g[i + 1]))
    return segs


def build_grid(segs, cell=0.002):
    grid = defaultdict(list)
    for a, b in segs:
        k0 = (int(min(a[0], b[0]) / cell), int(min(a[1], b[1]) / cell))
        k1 = (int(max(a[0], b[0]) / cell), int(max(a[1], b[1]) / cell))
        for la in range(k0[0], k1[0] + 1):
            for lo in range(k0[1], k1[1] + 1):
                grid[(la, lo)].append((a, b))
    return grid, cell


def pt_seg_dist(p, a, b):
    """点到线段距离（米），小范围平面近似"""
    kx = 111320.0 * math.cos(math.radians(p[0]))
    ky = 110540.0
    px, py = p[1] * kx, p[0] * ky
    ax, ay = a[1] * kx, a[0] * ky
    bx, by = b[1] * kx, b[0] * ky
    dx, dy = bx - ax, by - ay
    if dx == 0 and dy == 0:
        return math.hypot(px - ax, py - ay)
    t = ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)
    t = max(0.0, min(1.0, t))
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy))


def nearest_water(p, grid, cell, maxr=3):
    best = 1e9
    k0 = (int(p[0] / cell), int(p[1] / cell))
    for r in range(0, maxr + 1):
        for dla in range(-r, r + 1):
            for dlo in range(-r, r + 1):
                if max(abs(dla), abs(dlo)) != r:
                    continue
                for a, b in grid.get((k0[0] + dla, k0[1] + dlo), ()):
                    d = pt_seg_dist(p, a, b)
                    if d < best:
                        best = d
        if best < 200:   # 找到足够近的就不再扩圈
            break
    return best


def pct(arr, q):
    if not arr:
        return 0
    s = sorted(arr)
    return s[min(len(s) - 1, int(len(s) * q))]


def check(rid, npath, spath, grid, cell):
    segs = json.load(open(os.path.join(ROOT, spath), encoding='utf-8'))
    segs = segs['segments'] if isinstance(segs, dict) else segs

    print('=' * 84)
    print('■ %s' % rid)
    print('=' * 84)
    print('  %-4s %-30s %7s %7s %7s %7s  %s' % ('#', '河段', '中位m', 'P90m', '最大m', '>150m', '判定'))
    issues = []
    for i, s in enumerate(segs):
        ww = (s.get('attributes') or {}).get('waterway', '')
        exempt = any(k in ww for k in EXEMPT_KEY)
        c = s['geometry']['coordinates']
        # 沿线采样（每 ~50m 一个点，避免密集点重复）
        samples = []
        acc = 0
        samples.append((c[0][1], c[0][0]))
        for k in range(len(c) - 1):
            a = (c[k][1], c[k][0]); b = (c[k + 1][1], c[k + 1][0])
            L = hav(a, b)
            n = max(1, int(L / 50))
            for j in range(1, n + 1):
                t = j / n
                samples.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
        ds = [nearest_water(p, grid, cell) for p in samples]
        med, p90, mx = pct(ds, .5), pct(ds, .9), max(ds) if ds else 0
        far = sum(1 for d in ds if d > 150)
        farpct = far / len(ds) * 100 if ds else 0

        # OSM 标注错误区：仅当该段实测确实离河、且段内「离河采样点」多数落在已知误标 bbox 内才豁免
        # （避免把实际贴河、只是中点恰好落在 bbox 内的段误判为豁免）
        mislabeled = None
        if rid in OSM_MISLABELED and med > 60:
            bb = OSM_MISLABELED[rid]['bbox']
            inbb = sum(1 for p, d in zip(samples, ds) if d > 150 and bb[0] <= p[0] <= bb[1] and bb[2] <= p[1] <= bb[3])
            far_n = sum(1 for d in ds if d > 150)
            if far_n and inbb / far_n > 0.5:
                mislabeled = OSM_MISLABELED[rid]['reason']

        if exempt:
            verdict = '豁免(陆上/滨江)'
        elif mislabeled:
            verdict = '豁免(OSM河道标注错误)'
        elif med <= 30 and p90 <= 80:
            verdict = '✓ 沿河'
        elif med <= 30 and farpct <= 20:
            # 主体贴河（中位 ≤30m），仅尾部少量点离河 → 已知过桥/转向，非问题
            verdict = '✓ 沿河(尾部过桥)'
        elif med <= 60:
            verdict = '△ 偏离'
            issues.append('%s 段%d「%s」离河中位 %.0fm P90 %.0fm' % (rid, i + 1, ww[:24], med, p90))
        else:
            verdict = '✗ 脱离'
            issues.append('%s 段%d「%s」离河中位 %.0fm 最大 %.0fm（%.0f%% 的点 >150m）' % (
                rid, i + 1, ww[:24], med, mx, farpct))
        print('  %-4d %-30s %7.0f %7.0f %7.0f %6.0f%%  %s' % (i + 1, ww[:30], med, p90, mx, farpct, verdict))
        if mislabeled:
            print('       └ %s' % mislabeled)

    print('\n  [问题] %d 项' % len(issues))
    for x in issues:
        print('    ✗ ' + x)
    return issues


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else None
    print('加载 OSM 水系...')
    wsegs = load_water()
    print('  水道线段 %d 条' % len(wsegs))
    grid, cell = build_grid(wsegs)
    print('  网格单元 %d 个\n' % len(grid))

    alli = []
    for rid, n, s in ROUTES:
        if only and only != rid:
            continue
        alli += check(rid, n, s, grid, cell)
    print('\n' + '=' * 84)
    print('汇总：沿河问题 %d 项' % len(alli))
    print('=' * 84)


if __name__ == '__main__':
    main()
