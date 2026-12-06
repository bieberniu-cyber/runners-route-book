import json
a = json.load(open('data/access/expo_ring.json', encoding='utf-8'))
a['_comment'] = '世博水环 v2（白莲泾-小黄浦主线·起点上岸）；地铁站坐标来自 OSM Overpass 2026-10-15，直线距离 haversine；起点滨江·白莲泾口步道建议与南浦水环滨江段接力'
a['nodes']['n_ex_bj_pud'] = {'score': 1, 'note': '滨江步道节点；近4号线塘桥站1.6km/南码头渡口（轮渡2元）（OSM），建议与滨江连跑'}
json.dump(a, open('data/access/expo_ring.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('access nodes:', len(a['nodes']))

p = json.load(open('data/pois/expo_ring.json', encoding='utf-8'))
for poi in p:
    if poi['id'] == 'poi_ex_lianxi':
        poi['nodeFrom'] = 'n_ex_bj_pud'
        poi['name'] = '莲溪公园（白莲泾口方向）'
        poi['note'] = '官方世博水环八景之一，位于白莲泾与黄浦江交汇处；v2起点改为岸上步道节点，公园在步道西侧（OSM），位置待勘校'
p.append({
    'id': 'poi_ex_sanlin',
    'name': '三林塘港（官方6河之一·未入线）',
    'nodeFrom': 'n_ex_xhp_mid',
    'padKm': 1.5,
    'themes': ['地标'],
    'confidence': 'approx',
    'note': '官方世博水环6河之一，实施段云台路-涵林路4.1km；OSM有实名（w141889594+w42967346）但与主线之间隔着无名的人民江，无法连续入线；如沿三林塘港单独跑，可自川杨河×三林塘港处上岸（近13号线陈春路站）',
    'source': '浦环〔2025〕108号 + OSM 2026-10-17'
})
json.dump(p, open('data/pois/expo_ring.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('pois:', len(p))
