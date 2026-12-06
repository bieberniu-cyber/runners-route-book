import json
a = json.load(open('data/access/expo_ring.json', encoding='utf-8'))
a['_comment'] = '世博水环 v3（官方 O 字环闭环 32.23km）；地铁站坐标来自 OSM Overpass，直线距离 haversine；滨江段与东岸绿道共用（南码头渡口/塘桥渡口轮渡2元）'
new_nodes = {
    'n_ex_slt_n': {'score': 2, 'note': '13号线陈春路站 900m（OSM）；三林塘港北口，可作上岸点'},
    'n_ex_slt_m': {'score': 1, 'note': '三林塘港中段；近13号线下南路站1.6km（OSM）'},
    'n_ex_slt_s': {'score': 1, 'note': '三林塘港南口；建议经小黄浦/滨江段进出（OSM）'},
    'n_ex_xhp_sl': {'score': 1, 'note': '小黄浦三林起点；内陆节点，建议经滨江段进出（OSM）'},
    'n_ex_xhp_riv': {'score': 2, 'note': '小黄浦黄浦江口；近8号线东方体育中心站1.4km（OSM）；接滨江步道'},
    'n_ex_bj_s22': {'score': 1, 'note': '滨江·三林北港；近11号线三林站2.2km（OSM），建议与滨江连跑'},
    'n_ex_bj_park': {'score': 1, 'note': '滨江·白莲泾公园；近4号线塘桥站1.7km/南码头渡口（轮渡）（OSM）'},
}
a['nodes'].update(new_nodes)
json.dump(a, open('data/access/expo_ring.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('access nodes:', len(a['nodes']))

p = json.load(open('data/pois/expo_ring.json', encoding='utf-8'))
# 三林塘港 POI 改为真实入线
for poi in p:
    if poi['id'] == 'poi_ex_sanlin':
        poi['name'] = '三林塘港（云台路-涵林路）'
        poi['nodeFrom'] = 'n_ex_slt_m'
        poi['padKm'] = 0.0
        poi['note'] = '官方世博水环6河之一，实施段云台路-涵林路4.1km；v3已入线（w141889594+w42967346，北口经无名河w42967261接川杨河）'
        poi['confidence'] = 'verified'
        poi['source'] = '浦环〔2025〕108号 + OSM 2026-10-17'
# 前滩滨江 POI
p.append({
    'id': 'poi_ex_qiantan_bj',
    'name': '前滩滨江（小黄浦口）',
    'nodeFrom': 'n_ex_xhp_riv',
    'padKm': 0.5,
    'themes': ['江景', '日落'],
    'confidence': 'verified',
    'note': '小黄浦入黄浦江口（前滩滨江，官方小黄浦段黄浦江-前滩大道北端）；v3环线南半闭合点，接东岸绿道滨江步道',
    'source': 'OSM 2026-10-17 + 浦环〔2025〕108号'
})
# 阳光三林 POI（官方八景，三林塘港段）
p.append({
    'id': 'poi_ex_yangguang',
    'name': '阳光三林（三林塘港段）',
    'nodeFrom': 'n_ex_slt_m',
    'padKm': 0.5,
    'themes': ['地标', '亲子'],
    'confidence': 'approx',
    'note': '官方世博水环八景之一，位于三林地区中心/三林塘港段；具体景点范围待勘校',
    'source': '腾讯新闻 2025-07（位置待勘校）'
})
json.dump(p, open('data/pois/expo_ring.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('pois:', len(p))
