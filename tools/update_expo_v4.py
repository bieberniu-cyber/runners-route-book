import json
a = json.load(open('data/access/expo_ring.json', encoding='utf-8'))
a['_comment'] = '世博水环 v4（官方 O 字环闭环 29.69km）；地铁站坐标来自 OSM Overpass，直线距离 haversine；滨江段与东岸绿道共用（轮渡2元）'
a['nodes'].pop('n_ex_xhp_s', None)
a['nodes']['n_ex_xhp_sw'] = {'score': 1, 'note': '小黄浦三林北港岔口；内陆节点，建议经滨江段/三林塘港进出（OSM）'}
a['nodes']['n_ex_bj_qt'] = {'score': 2, 'note': '滨江·前滩（小黄浦口）；近8号线东方体育中心站1.4km/6号线高科西路站1.8km（OSM）'}
json.dump(a, open('data/access/expo_ring.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('access nodes:', len(a['nodes']))

p = json.load(open('data/pois/expo_ring.json', encoding='utf-8'))
for poi in p:
    if poi['id'] == 'poi_ex_qiantan':
        poi['nodeFrom'] = 'n_ex_xhp_riv'
        poi['note'] = '终点区域近前滩太古里商圈与 6/8/11 号线东方体育中心站；跑后补给主选'
    if poi['id'] == 'poi_ex_binjiang':
        poi['name'] = '黄浦江滨江·前滩'
        poi['nodeFrom'] = 'n_ex_bj_qt'
        poi['note'] = '前滩滨江（东岸绿道共线段），西向观江，5-9月日落方向；v4环线南半闭合点'
json.dump(p, open('data/pois/expo_ring.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('pois:', len(p))
