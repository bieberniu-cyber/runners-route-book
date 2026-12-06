#!/usr/bin/env python3
"""spike_scan.py — 扫描轨迹中的假往返（绕路）段：沿轨迹前进中折返再回到原地附近"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def hav(a, b, c, d):
    R = 6371000; r = math.pi/180
    x = math.sin((c-a)*r/2)**2 + math.cos(a*r)*math.cos(c*r)*math.sin((d-b)*r/2)**2
    return 2*R*math.atan2(math.sqrt(x), math.sqrt(1-x))

def scan(name, pts, window_m=600, rejoin_m=60):
    n = len(pts)
    cum = [0.0]
    for i in range(1, n):
        cum.append(cum[-1] + hav(pts[i-1][0], pts[i-1][1], pts[i][0], pts[i][1]))
    total = cum[-1]/1000
    print(f'\n=== {name} | {n} 点 | {total:.2f} km ===')
    found = []
    i = 0
    while i < n:
        j = i + 1
        # 在窗口内找回到 i 附近的点
        while j < n and cum[j] - cum[i] < window_m:
            d = hav(pts[i][0], pts[i][1], pts[j][0], pts[j][1])
            if d < rejoin_m and cum[j] - cum[i] > 120:  # 走了 >120m 又回到 60m 内
                found.append((i, j, (cum[j]-cum[i]), d))
                break
            j += 1
        if found and found[-1][0] == i:
            i = found[-1][1]  # 跳过该绕路段
        else:
            i += 1
    spur_km = sum(f[2] for f in found)/1000
    for i, j, along, d in found:
        # 找绕行段中点坐标作位置参考
        mid = (i+j)//2
        print('  绕路: %.2fkm → %.2fkm 处，沿轨迹 %.0fm，折返距 %.0fm | 附近点 (%.5f, %.5f)'
              % (cum[i]/1000, cum[j]/1000, along, d, pts[mid][0], pts[mid][1]))
    print('  共 %d 处绕路，合计 %.0fm（扣除后 %.2f km）' % (len(found), spur_km, total - spur_km))

# 东岸缝合轨迹
pts = json.load(open(os.path.join(ROOT, 'data/raw/dongan_stitched.json'), encoding='utf-8'))
scan('东岸绿道（缝合轨迹）', [(p[0], p[1]) for p in pts])

# 水环设计轨迹 GPX
sys_ok = True
try:
    import gpxpy
except ImportError:
    sys_ok = False
import xml.etree.ElementTree as ET
gpx = os.path.join(ROOT, 'data/raw/20261007_ljz_ride_21km.gpx')
tree = ET.parse(gpx)
ns = {'g': 'http://www.topografix.com/GPX/1/1'}
wpts = [(float(t.get('lat')), float(t.get('lon'))) for t in tree.findall('.//g:trkpt', ns)]
scan('陆家嘴水环（GPX 实测）', wpts, window_m=1500, rejoin_m=80)
