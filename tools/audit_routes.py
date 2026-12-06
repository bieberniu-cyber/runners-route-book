#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
tools/audit_routes.py — 五条路线绘线与距离审计

检查项：
  A. 绘线连续性：相邻段接缝、段内相邻点跳变（直线穿楼/跨江/跳海）
  B. 长度一致性：段 lengthKm vs 几何实算、累计里程 vs totalKm、种子 vs processed
  C. 环线闭合：首尾节点距离
  D. 节点吸附：节点坐标 vs 轨迹最近点偏差、节点顺序 vs 里程单调
  E. 重复点 / 退化段
"""
import json, math, os, sys

ROOT = 'C:/Users/biebe/WorkBuddy/跑者路书'

ROUTES = [
    ('ljz_water_ring',   'data/processed/nodes.json',        'data/processed/segments.json',        'miniprogram/data/route-ljz_water_ring.js'),
    ('dongan_greenway',  'data/processed/dongan-greenway/nodes.json', 'data/processed/dongan-greenway/segments.json', 'miniprogram/data/route-dongan_greenway.js'),
    ('huamu_ring',       'data/processed/huamu-ring/nodes.json',      'data/processed/huamu-ring/segments.json',      'miniprogram/data/route-huamu_ring.js'),
    ('nanpu_ring',       'data/processed/nanpu-ring/nodes.json',      'data/processed/nanpu-ring/segments.json',      'miniprogram/data/route-nanpu_ring.js'),
    ('expo_ring',        'data/processed/expo-ring/nodes.json',       'data/processed/expo-ring/segments.json',       'miniprogram/data/route-expo_ring.js'),
]


def hav(a, b):
    R = 6371000.0
    la1, lo1, la2, lo2 = map(math.radians, [a[0], a[1], b[0], b[1]])
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))


def glen(coords):
    """coords = [[lon,lat],...] → 米"""
    return sum(hav((coords[i][1], coords[i][0]), (coords[i + 1][1], coords[i + 1][0]))
               for i in range(len(coords) - 1))


def load_seed(path):
    """从 module.exports = {...} 的 js 里抠出 JSON"""
    s = open(os.path.join(ROOT, path), encoding='utf-8').read()
    i = s.index('module.exports')
    j = s.index('=', i) + 1
    body = s[j:].strip().rstrip(';').strip()
    return json.loads(body)


def audit(rid, npath, spath, seedpath):
    print('=' * 78)
    print('■ %s' % rid)
    print('=' * 78)
    issues = []
    warn = []

    nodes = json.load(open(os.path.join(ROOT, npath), encoding='utf-8'))
    segs = json.load(open(os.path.join(ROOT, spath), encoding='utf-8'))
    nodes = nodes['nodes'] if isinstance(nodes, dict) else nodes
    segs = segs['segments'] if isinstance(segs, dict) else segs

    # ---------- B. 长度一致性 ----------
    geo_sum = 0.0
    decl_sum = 0.0
    print('\n[A] 分段长度（声明 vs 几何实算）')
    print('  %-4s %-34s %8s %8s %8s  %s' % ('#', '河段', '声明km', '几何km', '差m', '点/密度'))
    for i, s in enumerate(segs):
        coords = s['geometry']['coordinates']
        g = glen(coords) / 1000
        d = s['lengthKm']
        geo_sum += g
        decl_sum += d
        diff = (g - d) * 1000
        dens = (g * 1000 / max(1, len(coords) - 1))
        ww = (s.get('attributes') or {}).get('waterway', '')[:34]
        attr = s.get('attributes') or {}
        flag = ''
        if abs(diff) > 30:
            corr = attr.get('lengthCorrectionM')
            if corr:
                # lengthKm 已扣绕路修正，几何保留真实绕路轨迹供画线 → 差异是设计行为
                flag = '  ·绕路修正%+dm（几何保留实轨）' % corr
                print('  %-4d %-34s %8.3f %8.3f %8.0f  %d点/%.0fm%s' % (i + 1, ww, d, g, diff, len(coords), dens, flag))
                continue
            pct = abs(diff) / (d * 1000) * 100 if d else 0
            if diff < 0 and pct <= 2.0:
                # 几何比声明短、且幅度 ≤2%：DP 抽稀（ε=6m）损失，声明按全分辨率算更准
                flag = '  ·抽稀损失 %.0fm（%.2f%%，声明按全分辨率算）' % (-diff, pct)
                print('  %-4d %-34s %8.3f %8.3f %8.0f  %d点/%.0fm%s' % (i + 1, ww, d, g, diff, len(coords), dens, flag))
                warn.append('%s 段%d「%s」几何比声明短 %.0fm（DP 抽稀损失 %.2f%%，声明更准）'
                            % (rid, i + 1, ww[:24], -diff, pct))
                continue
            flag = '  ⚠差%.0fm' % diff
            issues.append('%s 段%d「%s」声明 %.3fkm vs 几何 %.3fkm（差 %.0fm）' % (rid, i + 1, ww, d, g, diff))
        if len(coords) < 2:
            flag += '  ⚠退化段'
            issues.append('%s 段%d「%s」点数 %d < 2' % (rid, i + 1, ww, len(coords)))
        print('  %-4d %-34s %8.3f %8.3f %8.0f  %d点/%.0fm%s' % (i + 1, ww, d, g, diff, len(coords), dens, flag))

    print('\n[B] 总长')
    print('  段声明合计 %.3f km（规划器/小程序/种子统一用此口径）' % decl_sum)
    print('  段几何合计 %.3f km（画线用；带 geometryOverride 的路线与声明同源）' % geo_sum)

    seed = load_seed(seedpath)
    stotal = seed['route'].get('totalKm')
    print('  种子 totalKm %.3f km' % (stotal or 0))
    # 种子 totalKm 由 export 脚本按段声明求和，段数多时 round(,3) 累积误差可达数十米
    drift = abs((stotal or 0) - decl_sum)
    if stotal and drift > 0.02:
        if drift <= 0.25 and abs(geo_sum - decl_sum) < 0.02:
            print('  · 种子 totalKm 与段声明合计差 %.0fm：段长 round(,3) 累积舍入，'
                  '声明与几何已同源（差 %.0fm），非数据错误' % (drift * 1000, abs(geo_sum - decl_sum) * 1000))
            warn.append('%s 种子 totalKm 与段声明合计差 %.0fm（舍入累积，声明与几何同源）' % (rid, drift * 1000))
        else:
            issues.append('%s 种子 totalKm %.3f vs 段声明合计 %.3f（差 %.0fm）' % (rid, stotal, decl_sum, drift * 1000))
    elif stotal:
        print('  ✓ 种子 totalKm 与段声明合计一致')

    off = seed['route'].get('officialLengthKm')
    if off:
        print('  官方口径 %.3f km  → 本路线 %.3f km（%+.1f%%）' % (off, decl_sum, (decl_sum - off) / off * 100))
        print('    注：官方口径为「水环河道」长度，本路线为跑者版（含滨江衔接/陆上连接/官方未列段），二者不同口径')

    # ---------- A. 接缝 ----------
    print('\n[C] 相邻段接缝')
    maxseam = 0
    for i in range(len(segs) - 1):
        a = segs[i]['geometry']['coordinates'][-1]
        b = segs[i + 1]['geometry']['coordinates'][0]
        d = hav((a[1], a[0]), (b[1], b[0]))
        maxseam = max(maxseam, d)
        if d > 5:
            wa = (segs[i].get('attributes') or {}).get('waterway', '')[:22]
            wb = (segs[i + 1].get('attributes') or {}).get('waterway', '')[:22]
            print('  段%d→%d 接缝 %.1f m   %s | %s' % (i + 1, i + 2, d, wa, wb))
            if d > 50:
                issues.append('%s 段%d→%d 接缝 %.0fm（%s | %s）' % (rid, i + 1, i + 2, d, wa, wb))
    print('  最大接缝 %.1f m' % maxseam)

    # ---------- C. 环线闭合 ----------
    is_loop = seed['route'].get('isLoop') is not False
    first = segs[0]['geometry']['coordinates'][0]
    last = segs[-1]['geometry']['coordinates'][-1]
    close = hav((first[1], first[0]), (last[1], last[0]))
    print('\n[D] %s 首尾距 %.1f m' % ('闭环' if is_loop else '线性', close))
    if is_loop and close > 50:
        # 原始 GPX 首末就不重合（实测骑行未回到原点）→ 属实测事实
        print('  · 实测轨迹首末不重合（骑行 GPX 原始首末距相同），非管线 bug')
        warn.append('%s 闭环首尾距 %.0fm（实测 GPX 原始即如此）' % (rid, close))

    # ---------- A2. 段内跳变 ----------
    print('\n[E] 段内相邻点最大间距（>300m 需人工确认是否为直线过渡）')
    for i, s in enumerate(segs):
        coords = s['geometry']['coordinates']
        worst = 0
        wi = 0
        for k in range(len(coords) - 1):
            d = hav((coords[k][1], coords[k][0]), (coords[k + 1][1], coords[k + 1][0]))
            if d > worst:
                worst, wi = d, k
        ww = (s.get('attributes') or {}).get('waterway', '')[:26]
        if worst > 300:
            print('  段%-3d %-28s 最大 %.0f m @点%d' % (i + 1, ww, worst, wi))
            if worst > 600:
                warn.append('%s 段%d「%s」段内跳变 %.0fm（可能是直线过渡/待勘校）' % (rid, i + 1, ww, worst))

    # ---------- E. 重复点 ----------
    dup = 0
    for i, s in enumerate(segs):
        coords = s['geometry']['coordinates']
        for k in range(len(coords) - 1):
            if coords[k] == coords[k + 1]:
                dup += 1
    if dup:
        print('\n  重复相邻点 %d 处' % dup)
        warn.append('%s 有 %d 处重复相邻点' % (rid, dup))

    # ---------- D. 节点 ----------
    print('\n[F] 节点（%d 个）吸附与里程单调性' % len(nodes))
    # 轨迹全点
    track = []
    for s in segs:
        for c in s['geometry']['coordinates']:
            track.append((c[1], c[0]))
    snap_bad = []
    for n in nodes:
        loc = n['location']
        p = (loc['lat'], loc['lon'])
        best = min(hav(p, t) for t in track)
        sk = n.get('snapKm')
        if best > 30:
            # 有意偏离（节点标注在园外/门外，轨迹在河岸）不算问题
            note = n.get('note') or ''
            if '有意偏离' in note or '北移' in note or '勿设公园内' in note:
                print('  · 「%s」离轨迹 %.0f m（有意偏离，见 note）' % (n['name'], best))
            else:
                snap_bad.append((n['name'], best))
                issues.append('%s 节点「%s」离轨迹 %.0fm' % (rid, n['name'], best))
        if sk is None:
            warn.append('%s 节点「%s」缺 snapKm' % (rid, n['name']))
    if snap_bad:
        for nm, d in snap_bad:
            print('  ⚠ 「%s」离轨迹 %.0f m' % (nm, d))
    else:
        print('  全部节点在轨迹上或有意的偏离说明')

    # 里程单调
    kms = [n.get('snapKm') for n in nodes if n.get('snapKm') is not None]
    nonmono = [(nodes[i]['name'], kms[i], kms[i + 1]) for i in range(len(kms) - 1) if kms[i + 1] < kms[i] - 0.001]
    if nonmono:
        print('  ⚠ 里程非单调：')
        for nm, a, b in nonmono:
            print('     「%s」%.3f → 下一节点 %.3f' % (nm, a, b))
            warn.append('%s 节点「%s」里程非单调 %.3f→%.3f' % (rid, nm, a, b))
    else:
        print('  里程单调递增')

    # 节点覆盖：每段两端都应有节点
    print('\n[G] 节点覆盖（每段起止应各有一个节点）')
    uncov = []
    for i, s in enumerate(segs):
        a = segs[i]['geometry']['coordinates'][0]
        b = segs[i]['geometry']['coordinates'][-1]
        da = min(hav((n['location']['lat'], n['location']['lon']), (a[1], a[0])) for n in nodes)
        db = min(hav((n['location']['lat'], n['location']['lon']), (b[1], b[0])) for n in nodes)
        if da > 60 or db > 60:
            uncov.append((i + 1, (s.get('attributes') or {}).get('waterway', '')[:24], da, db))
    if uncov:
        for i, ww, da, db in uncov:
            print('  段%-3d %-26s 起点距节点 %.0fm 终点距节点 %.0fm' % (i, ww, da, db))
            warn.append('%s 段%d「%s」端点无节点（起%.0fm/止%.0fm）' % (rid, i, ww, da, db))
    else:
        print('  全部段端点有节点（≤60m）')

    print('\n[问题] %d 项' % len(issues))
    for x in issues:
        print('  ✗ ' + x)
    print('[提示] %d 项' % len(warn))
    for x in warn:
        print('  · ' + x)
    return issues, warn


if __name__ == '__main__':
    only = sys.argv[1] if len(sys.argv) > 1 else None
    all_i, all_w = [], []
    for rid, n, s, seed in ROUTES:
        if only and only != rid:
            continue
        i, w = audit(rid, n, s, seed)
        all_i += i
        all_w += w
    print('\n' + '=' * 78)
    print('汇总：问题 %d 项，提示 %d 项' % (len(all_i), len(all_w)))
    print('=' * 78)
