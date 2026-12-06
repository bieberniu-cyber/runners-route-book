#!/usr/bin/env python3
"""add_wangjiangyi_pois.py — 东岸绿道望江驿逐座 POI 化（腾讯 POI 实测坐标 + 内插补缺）
替换原粗粒度「望江驿补给点（24 座）」区间条目；location 统一 WGS-84 {lon,lat}"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POIS_F = os.path.join(ROOT, 'data/pois/dongan_greenway.json')
TRACK_F = os.path.join(ROOT, 'data/raw/dongan_stitched_clean.json')
NODES_F = os.path.join(ROOT, 'data/processed/dongan-greenway/nodes.json')

# —— 腾讯 POI 坐标（GCJ-02，2026-10-15 抓取）→ WGS-84 逆变换 ——
# 逐行移植 miniprogram/utils/coord-transform.js（国测局标准算法）
PI = 3.1415926535897932384626
AXIS = 6378245.0
OFFSET = 0.00669342162296594323

def _tlat(x, y):
    ret = -100.0 + 2.0*x + 3.0*y + 0.2*y*y + 0.1*x*y + 0.2*math.sqrt(abs(x))
    ret += (20.0*math.sin(6.0*x*PI) + 20.0*math.sin(2.0*x*PI)) * 2.0/3.0
    ret += (20.0*math.sin(y*PI) + 40.0*math.sin(y/3.0*PI)) * 2.0/3.0
    ret += (160.0*math.sin(y/12.0*PI) + 320.0*math.sin(y*PI/30.0)) * 2.0/3.0
    return ret

def _tlon(x, y):
    ret = 300.0 + x + 2.0*y + 0.1*x*x + 0.1*x*y + 0.1*math.sqrt(abs(x))
    ret += (20.0*math.sin(6.0*x*PI) + 20.0*math.sin(2.0*x*PI)) * 2.0/3.0
    ret += (20.0*math.sin(x*PI) + 40.0*math.sin(x/3.0*PI)) * 2.0/3.0
    ret += (150.0*math.sin(x/12.0*PI) + 300.0*math.sin(x/30.0*PI)) * 2.0/3.0
    return ret

def _delta(lon, lat):
    dlat = _tlat(lon - 105.0, lat - 35.0)
    dlon = _tlon(lon - 105.0, lat - 35.0)
    radlat = lat / 180.0 * PI
    magic = math.sin(radlat)
    magic = 1 - OFFSET * magic * magic
    sq = math.sqrt(magic)
    dlat = (dlat * 180.0) / ((AXIS * (1 - OFFSET)) / (magic * sq) * PI)
    dlon = (dlon * 180.0) / (AXIS / sq * math.cos(radlat) * PI)
    return dlon, dlat

def gcj2wgs(lon, lat):
    dlon, dlat = _delta(lon, lat)
    return lon - dlon, lat - dlat

STATIONS = {  # num: (lat, lon) GCJ-02
    1: (31.252101, 121.546520), 2: (31.247031, 121.537529), 3: (31.244284, 121.522074),
    4: (31.244540, 121.512500), 5: (31.243592, 121.504451), 6: (31.241473, 121.498365),
    7: (31.227099, 121.506435), 8: (31.220674, 121.510816), 9: (31.211920, 121.511505),
    10: (31.198223, 121.503147), 11: (31.193632, 121.499545), 13: (31.186102, 121.481197),
    14: (31.185189, 121.476585), 15: (31.173915, 121.468349), 16: (31.163864, 121.472371),
    18: (31.148835, 121.464228), 19: (31.145095, 121.460242), 20: (31.142745, 121.461039),
    21: (31.137288, 121.464526), 23: (31.124230, 121.472846),
}
GUESSED = [12, 17, 22]  # 邻站沿线内插，待实勘

def hav(a, b, c, d):
    R = 6371000; r = math.pi/180
    x = math.sin((c-a)*r/2)**2 + math.cos(a*r)*math.cos(c*r)*math.sin((d-b)*r/2)**2
    return 2*R*math.atan2(math.sqrt(x), math.sqrt(1-x))

pts = json.load(open(TRACK_F, encoding='utf-8'))
cum = [0.0]
for i in range(1, len(pts)):
    cum.append(cum[-1] + hav(pts[i-1][0], pts[i-1][1], pts[i][0], pts[i][1]))
def snap_km(lat, lon):
    bi, bd = 0, 1e18
    for i, p in enumerate(pts):
        d = hav(lat, lon, p[0], p[1])
        if d < bd: bd, bi = d, i
    return cum[bi]/1000, bd

nd = json.load(open(NODES_F, encoding='utf-8'))['nodes']
def nearest_node(lat, lon):
    return min(nd, key=lambda n: hav(lat, lon, n['location']['lat'], n['location']['lon']))

# 内插缺失站：取两邻站 snap km 中点处的轨迹点
def interpolate(num, lo, hi):
    k1, _ = snap_km(STATIONS[lo][0], STATIONS[lo][1])
    k2, _ = snap_km(STATIONS[hi][0], STATIONS[hi][1])
    mid = (k1 + k2) / 2
    bi = min(range(len(pts)), key=lambda i: abs(cum[i]/1000 - mid))
    return pts[bi]

pois = json.load(open(POIS_F, encoding='utf-8'))
pois = [p for p in pois if not (p['id'] == 'poi_dg_supply' or p['id'].startswith('poi_dg_wjy'))]  # 幂等：移除旧望江驿条目

rows = []
for num in sorted(set(list(STATIONS.keys()) + GUESSED)):
    if num in STATIONS:
        lat, lon = STATIONS[num]
        wlon, wlat = gcj2wgs(lon, lat)
        km, d = snap_km(wlat, wlon)
        conf, src = 'verified', '腾讯位置服务 POI（2026-10-15 实测坐标，GCJ→WGS 逆变换）'
    else:
        lo = max(x for x in STATIONS if x < num); hi = min(x for x in STATIONS if x > num)
        p = interpolate(num, lo, hi)
        wlon, wlat = p[1], p[0]
        km, d = snap_km(wlat, wlon)
        conf, src = 'approx', '邻站（%d/%d 号）沿线内插，待实勘' % (lo, hi)
    nn = nearest_node(wlat, wlon)
    rows.append({
        'id': 'poi_dg_wjy%02d' % num,
        'name': '望江驿 %d 号' % num,
        'nodeFrom': nn['_id'], 'nodeTo': nn['_id'], 'padKm': 0.3,
        'themes': ['补给'],
        'confidence': conf,
        'location': {'lon': round(wlon, 6), 'lat': round(wlat, 6)},
        'note': '东岸滨江标准驿站（厕所/休息室/直饮水/售卖机/AED）；距步道 %dm，沿线 %.2fkm 处' % (d, km),
        'source': src,
    })
    print('望江驿 %2d 号 @%5.2fkm（距步道 %3dm）→ 节点 %s [%s]' % (num, km, d, nn['name'], conf))

json.dump(rows + pois, open(POIS_F, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('\nPOI 文件更新：望江驿 %d 座 + 原有 %d 条 = %d 条' % (len(rows), len(pois), len(rows)+len(pois)))
