#!/usr/bin/env python3
"""add_dongan_road_nodes.py — 向 config/dongan_greenway.json 插入 8 个滨江道路接入口节点
位置=crossings.json 候选点吸附到缝合轨迹最近点；插入序按 snapKm 对应节点序"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cfg = json.load(open(os.path.join(ROOT, 'config/dongan_greenway.json'), encoding='utf-8'))
nd = json.load(open(os.path.join(ROOT, 'data/processed/dongan-greenway/nodes.json'), encoding='utf-8'))
cr = json.load(open(os.path.join(ROOT, 'data/processed/dongan-greenway/crossings.json'), encoding='utf-8'))
pts = json.load(open(os.path.join(ROOT, 'data/raw/dongan_stitched.json'), encoding='utf-8'))

def hav(a, b, c, d):
    R = 6371000; r = math.pi/180
    x = math.sin((c-a)*r/2)**2 + math.cos(a*r)*math.cos(c*r)*math.sin((d-b)*r/2)**2
    return 2*R*math.atan2(math.sqrt(x), math.sqrt(1-x))

def snap(lat, lon):
    bi, bd = 0, 1e18
    for i, p in enumerate(pts):
        d = hav(lat, lon, p[0], p[1])
        if d < bd: bd, bi = d, i
    return pts[bi], bd

def cum_km(idx):
    return sum(hav(pts[i][0], pts[i][1], pts[i+1][0], pts[i+1][1]) for i in range(idx)) / 1000

METRO_YUANSHEN = (31.241189, 121.530481)  # 14号线源深路站（腾讯 POI 2026-10-15）

CHOSEN = ['源深路', '陆家嘴西路', '花园石桥路', '浦明路', '浦电路', '高科西路', '耀龙路', '前滩大道']
NOTES = {
    '源深路': '源深路滨江端接入口（民生艺术码头南侧）；沿源深路向西北约 {metro}m 即 14 号线源深路站，为北段主要地铁接入口',
    '陆家嘴西路': '陆家嘴西路滨江端接入口（陆家嘴 CBD 滨江岸线）',
    '花园石桥路': '花园石桥路东端接入口（近震旦博物馆一带滨江）',
    '浦明路': '浦明路沿江段接入口（陆家嘴软件园西侧滨江）',
    '浦电路': '浦电路东端接入口',
    '高科西路': '高科西路东端接入口（南浦大桥南侧主干道）',
    '耀龙路': '耀龙路接入口（后滩滨江/前滩分界）',
    '前滩大道': '前滩大道滨江接入口（前滩滨江主入口道路）',
}
IDS = {'源深路': 'n_dg_yuanshenlu', '陆家嘴西路': 'n_dg_lujiazuixilu', '花园石桥路': 'n_dg_huayuanshiqiao',
       '浦明路': 'n_dg_puminglu', '浦电路': 'n_dg_pudianlu', '高科西路': 'n_dg_gaokexilu',
       '耀龙路': 'n_dg_yaolonglu', '前滩大道': 'n_dg_qiantandadao'}

snap_km = {n['_id']: n['snapKm'] for n in nd['nodes']}
new_nodes = []
for road in CHOSEN:
    c = next(x for x in cr if x['road'] == road)
    tp, d = snap(c['lat'], c['lon'])
    km = cum_km(next(i for i, p in enumerate(pts) if p == tp))
    note = NOTES[road]
    if road == '源深路':
        dm = hav(tp[0], tp[1], *METRO_YUANSHEN)
        note = note.format(metro=int(dm))
    new_nodes.append({
        'id': IDS[road], 'name': road, 'type': 'entrance',
        'location': [round(tp[0], 6), round(tp[1], 6)],
        'locMethod': 'anchor',
        'note': note + f'；位置=轨迹最近点（距{road}道路 {d:.0f}m，OSM 2026-10-15）'
    })
    print('%-8s km=%.2f (轨迹点距道路 %dm)' % (road, km, d))

# 插入：放在第一个 snapKm 大于新节点 km 的节点前
merged = list(cfg['nodes'])
for node in new_nodes:
    km = cum_km(next(i for i, p in enumerate(pts) if p == snap(node['location'][0], node['location'][1])[0] and p == [node['location'][0], node['location'][1]] or True))
    # 直接用 location 找轨迹 idx
    idx = min(range(len(pts)), key=lambda i: hav(pts[i][0], pts[i][1], node['location'][0], node['location'][1]))
    km = cum_km(idx)
    pos = len(merged)
    for j, ex in enumerate(merged):
        if snap_km.get(ex['id'], 99) > km:
            pos = j; break
    merged.insert(pos, node)
    print('插入 %-12s @%.2fkm（位置 %d）' % (node['name'], km, pos))

cfg['nodes'] = merged
json.dump(cfg, open(os.path.join(ROOT, 'config/dongan_greenway.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('\n配置更新：', len(cfg['nodes']), '节点')
