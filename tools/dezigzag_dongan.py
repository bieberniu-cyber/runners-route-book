#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
dezigzag_dongan.py — 清除东岸绿道轨迹中的 A→B→A 型锯齿（stitch 重复 way 造成的假往返）

despur_dongan.py 用 MIN_SPUR=120m 门槛清除大绕路，漏掉了 5-25m 的微小锯齿。
本脚本专门处理「p[i]≈p[i+2] 且 p[i+1]≈p[i+3]」型往返：

  A → B → A' → B'   （A≈A'，B≈B'）
  ↓
  A → B             （删除 A' 与 B'，保留一次单向通过）

同时顺带清理完全重复的相邻点。

输出：
  data/raw/dongan_greenway_design.gpx  （原地重写，备份 .pre-dezigzag.bak）
"""
import json, math, os, re, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GPX = os.path.join(ROOT, 'data/raw/dongan_greenway_design.gpx')
BAK = GPX.replace('.gpx', '.pre-dezigzag.bak')

DUP_TOL = 1.0     # 两点距离 < 1m 视为同一点
MIN_SPAN = 2.0    # 往返跨度 > 2m 才算锯齿（否则是正常密集采样）
MAX_SPAN = 60.0   # 往返跨度上限（超过则是真实绕路，交给 despur 处理）


def hav(a, b):
    R = 6371000.0
    la1, lo1, la2, lo2 = map(math.radians, [a[0], a[1], b[0], b[1]])
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))


def read_gpx(path):
    s = open(path, encoding='utf-8').read()
    pts = re.findall(r'<trkpt[^>]*lat="([-\d.]+)"[^>]*lon="([-\d.]+)"', s)
    return [(float(a), float(b)) for a, b in pts]


def write_gpx(path, pts, name='dongan_greenway_design'):
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<gpx version="1.1" creator="paozhelushu-authoring">',
             '<trk><name>%s</name><trkseg>' % name]
    for p in pts:
        lines.append('<trkpt lat="%.7f" lon="%.7f"/>' % (p[0], p[1]))
    lines.append('</trkseg></trk></gpx>')
    open(path, 'w', encoding='utf-8').write('\n'.join(lines))


def dezigzag(pts):
    """返回 (清理后点列, 清除记录)"""
    out = []
    removed = []
    i = 0
    n = len(pts)
    while i < n:
        # 检测 A→B→A'→B' 型
        if i + 3 < n:
            dAA = hav(pts[i], pts[i + 2])
            dBB = hav(pts[i + 1], pts[i + 3])
            span = hav(pts[i], pts[i + 1])
            if dAA < DUP_TOL and dBB < DUP_TOL and MIN_SPAN < span < MAX_SPAN:
                removed.append({
                    'idx': i,
                    'at': pts[i],
                    'span_m': round(span, 1),
                    'saved_m': round(hav(pts[i], pts[i + 3]), 1),
                })
                out.append(pts[i])
                out.append(pts[i + 1])
                i += 4          # 跳过 A' 与 B'
                continue
        # 清理完全重复的相邻点
        if out and hav(out[-1], pts[i]) < DUP_TOL:
            removed.append({'idx': i, 'at': pts[i], 'span_m': 0, 'saved_m': 0, 'dup': True})
            i += 1
            continue
        out.append(pts[i])
        i += 1
    return out, removed


def main():
    pts = read_gpx(GPX)
    L0 = sum(hav(pts[i], pts[i + 1]) for i in range(len(pts) - 1))
    print('原始: %d 点 %.3f km' % (len(pts), L0 / 1000))

    clean, removed = dezigzag(pts)
    L1 = sum(hav(clean[i], clean[i + 1]) for i in range(len(clean) - 1))

    zz = [r for r in removed if not r.get('dup')]
    dup = [r for r in removed if r.get('dup')]
    print('清除锯齿 %d 处、重复点 %d 个' % (len(zz), len(dup)))
    for r in zz:
        print('  索引%-5d (%.6f,%.6f) 往返 %.1fm 省 %.1fm'
              % (r['idx'], r['at'][0], r['at'][1], r['span_m'], r['saved_m']))
    print('结果: %d 点 %.3f km（省 %.1f m）' % (len(clean), L1 / 1000, L0 - L1))

    if not zz and not dup:
        print('无需修改')
        return

    if not os.path.exists(BAK):
        shutil.copy(GPX, BAK)
        print('备份:', os.path.relpath(BAK, ROOT))
    write_gpx(GPX, clean)
    print('已重写:', os.path.relpath(GPX, ROOT))

    # 复核：确认无残留锯齿
    _, again = dezigzag(clean)
    again_zz = [r for r in again if not r.get('dup')]
    print('复核残留锯齿: %d 处' % len(again_zz))


if __name__ == '__main__':
    main()
