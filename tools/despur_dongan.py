#!/usr/bin/env python3
"""despur_dongan.py — 清除东岸缝合轨迹中的假往返支路（<200m 折返且回归距离 <60m）
输出 dongan_stitched_clean.json + 重新生成 dongan_greenway_design.gpx"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'data/raw/dongan_stitched.json')
DST = os.path.join(ROOT, 'data/raw/dongan_stitched_clean.json')
GPX = os.path.join(ROOT, 'data/raw/dongan_greenway_design.gpx')

def hav(a, b, c, d):
    R = 6371000; r = math.pi/180
    x = math.sin((c-a)*r/2)**2 + math.cos(a*r)*math.cos(c*r)*math.sin((d-b)*r/2)**2
    return 2*R*math.atan2(math.sqrt(x), math.sqrt(1-x))

pts = json.load(open(SRC, encoding='utf-8'))
n = len(pts)
cum = [0.0]
for i in range(1, n):
    cum.append(cum[-1] + hav(pts[i-1][0], pts[i-1][1], pts[i][0], pts[i][1]))

WINDOW, REJOIN, MIN_SPUR = 600, 60, 120
keep = [True] * n
spurs = []
i = 0
while i < n:
    j = i + 1
    hit = None
    while j < n and cum[j] - cum[i] < WINDOW:
        d = hav(pts[i][0], pts[i][1], pts[j][0], pts[j][1])
        if d < REJOIN and cum[j] - cum[i] > MIN_SPUR:
            hit = (i, j); break
        j += 1
    if hit:
        for k in range(hit[0]+1, hit[1]):   # 保留起点 i 与回归点 j，去掉中间
            keep[k] = False
        spurs.append((cum[hit[0]]/1000, cum[hit[1]]/1000, cum[hit[1]]-cum[hit[0]]))
        i = hit[1]
    else:
        i += 1

clean = [p for k, p in zip(keep, pts) if k]
json.dump(clean, open(DST, 'w', encoding='utf-8'))
total0, total1 = cum[-1]/1000, sum(hav(clean[i][0], clean[i][1], clean[i+1][0], clean[i+1][1]) for i in range(len(clean)-1))/1000
print('清除 %d 处绕路，%d → %d 点，%.2f → %.2f km（省 %.0fm）'
      % (len(spurs), n, len(clean), total0, total1, (total0-total1)*1000))
for a, b, m in spurs: print('  %.2f→%.2fkm（%.0fm）' % (a, b, m))

# 重新生成设计 GPX（与 build_dongan_config.py 同格式）
lines = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<gpx version="1.1" creator="paozhelushu-authoring">',
         '<trk><name>dongan_greenway_design_clean</name><trkseg>']
for p in clean:
    lines.append('<trkpt lat="%.7f" lon="%.7f"/>' % (p[0], p[1]))
lines.append('</trkseg></trk></gpx>')
open(GPX, 'w', encoding='utf-8').write('\n'.join(lines))
print('GPX 已重写:', os.path.relpath(GPX, ROOT))
