#!/usr/bin/env python3
"""fix_dongan_order.py — 按轨迹里程重排 config 节点顺序（修复插入位置 bug）"""
import json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cfg = json.load(open(os.path.join(ROOT, 'config/dongan_greenway.json'), encoding='utf-8'))
nd = json.load(open(os.path.join(ROOT, 'data/processed/dongan-greenway/nodes.json'), encoding='utf-8'))
pts = json.load(open(os.path.join(ROOT, 'data/raw/dongan_stitched.json'), encoding='utf-8'))

def hav(a, b, c, d):
    R = 6371000; r = math.pi/180
    x = math.sin((c-a)*r/2)**2 + math.cos(a*r)*math.cos(c*r)*math.sin((d-b)*r/2)**2
    return 2*R*math.atan2(math.sqrt(x), math.sqrt(1-x))

def km_of(lat, lon):
    idx = min(range(len(pts)), key=lambda i: hav(pts[i][0], pts[i][1], lat, lon))
    return sum(hav(pts[i][0], pts[i][1], pts[i+1][0], pts[i+1][1]) for i in range(idx)) / 1000

snap_km = {n['_id']: n['snapKm'] for n in nd['nodes']}
NEW_IDS = {'n_dg_yuanshenlu', 'n_dg_lujiazuixilu', 'n_dg_huayuanshiqiao', 'n_dg_puminglu',
           'n_dg_pudianlu', 'n_dg_gaokexilu', 'n_dg_yaolonglu', 'n_dg_qiantandadao'}

def key(n):
    if n['id'] in snap_km: return snap_km[n['id']]
    if n['id'] in NEW_IDS: return km_of(n['location'][0], n['location'][1])
    return 999.0

before = [n['name'] for n in cfg['nodes']]
cfg['nodes'] = sorted(cfg['nodes'], key=key)
after = [(n['name'], round(key(n), 2)) for n in cfg['nodes']]
print('排序前:', ' | '.join(before[:12]), '...')
print('排序后:')
for name, km in after: print('  %6.2f %s' % (km, name))
json.dump(cfg, open(os.path.join(ROOT, 'config/dongan_greenway.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('节点数:', len(cfg['nodes']))
