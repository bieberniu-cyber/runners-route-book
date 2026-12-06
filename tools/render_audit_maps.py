#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
tools/render_audit_maps.py — 五条路线绘线审计图

每条路线输出：
  <route>_audit.png        全图：OSM 水系(灰蓝) + 路线(红) + 节点(编号) + 段长标注
  <route>_audit_zoom.png   按 2x2 象限放大的细查图（仅长路线）

用于目视确认：线是否沿河、节点是否在河边、有无横跨/跳变。
"""
import json, math, os
from PIL import Image, ImageDraw, ImageFont

ROOT = 'C:/Users/biebe/WorkBuddy/跑者路书'
OUT = os.path.join(ROOT, 'data/processed/audit')

ROUTES = [
    ('ljz_water_ring',  'data/processed/nodes.json', 'data/processed/segments.json',
     ['data/raw/pudong_waterways_all.json', 'data/raw/expo_ways.json']),
    ('dongan_greenway', 'data/processed/dongan-greenway/nodes.json', 'data/processed/dongan-greenway/segments.json',
     ['data/raw/pudong_waterways_all.json']),
    ('huamu_ring',      'data/processed/huamu-ring/nodes.json', 'data/processed/huamu-ring/segments.json',
     ['data/raw/pudong_waterways_all.json', 'data/raw/expo_ways.json']),
    ('nanpu_ring',      'data/processed/nanpu-ring/nodes.json', 'data/processed/nanpu-ring/segments.json',
     ['data/raw/pudong_waterways_all.json', 'data/raw/expo_ways.json']),
    ('expo_ring',       'data/processed/expo-ring/nodes.json', 'data/processed/expo-ring/segments.json',
     ['data/raw/expo_ways.json', 'data/raw/pudong_waterways_all.json', 'data/raw/sanlin_ways.json',
      'data/raw/qiantan_ways.json', 'data/raw/beijie_gap_all.json']),
]


def hav(a, b):
    R = 6371000.0
    la1, lo1, la2, lo2 = map(math.radians, [a[0], a[1], b[0], b[1]])
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))


def load_ways(files):
    ways = []
    for f in files:
        p = os.path.join(ROOT, f)
        if not os.path.exists(p):
            continue
        d = json.load(open(p, encoding='utf-8'))
        for e in d.get('elements', []):
            g = [(x['lat'], x['lon']) for x in e.get('geometry', [])]
            if len(g) >= 2:
                t = e.get('tags', {})
                ways.append((g, t.get('waterway') or t.get('natural') or '', t.get('name', '')))
    return ways


def font(sz):
    for p in ['C:/Windows/Fonts/msyh.ttc', 'C:/Windows/Fonts/simhei.ttf']:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, sz)
            except Exception:
                pass
    return ImageFont.load_default()


def render(rid, npath, spath, wfiles, bbox=None, tag='', W=1500, H=1500):
    nodes = json.load(open(os.path.join(ROOT, npath), encoding='utf-8'))
    segs = json.load(open(os.path.join(ROOT, spath), encoding='utf-8'))
    nodes = nodes['nodes'] if isinstance(nodes, dict) else nodes
    segs = segs['segments'] if isinstance(segs, dict) else segs

    pts = [(c[1], c[0]) for s in segs for c in s['geometry']['coordinates']]
    if bbox:
        LAT0, LAT1, LON0, LON1 = bbox
    else:
        lats = [p[0] for p in pts]; lons = [p[1] for p in pts]
        LAT0, LAT1 = min(lats) - 0.006, max(lats) + 0.006
        LON0, LON1 = min(lons) - 0.006, max(lons) + 0.006

    kx = W / (LON1 - LON0); ky = H / (LAT1 - LAT0)

    def px(lat, lon):
        return ((lon - LON0) * kx, (LAT1 - lat) * ky)

    im = Image.new('RGB', (W, H), (248, 247, 243))
    d = ImageDraw.Draw(im)

    # 水系底图
    for g, kind, name in load_ways(wfiles):
        if not kind:
            continue
        col = (176, 200, 222) if kind in ('river', 'canal', 'stream', 'drain', 'ditch') else (205, 222, 236)
        d.line([px(*p) for p in g], fill=col, width=2)

    # 路线
    for s in segs:
        c = s['geometry']['coordinates']
        ww = (s.get('attributes') or {}).get('waterway', '')
        col = (220, 38, 38)
        if '待勘校' in ww or '缺口' in ww:
            col = (234, 138, 28)   # 橙=待勘校/陆上缺口
        elif '滨江' in ww or '黄浦江' in ww:
            col = (22, 156, 116)   # 绿=滨江
        d.line([px(c[i][1], c[i][0]) for i in range(len(c))], fill=col, width=5)

    # 段长标注（段中点）
    f1 = font(17)
    for s in segs:
        c = s['geometry']['coordinates']
        m = c[len(c) // 2]
        x, y = px(m[1], m[0])
        d.text((x + 5, y - 20), '%.2f' % s['lengthKm'], fill=(90, 88, 80), font=f1)

    # 节点
    f2 = font(19)
    for i, n in enumerate(nodes):
        x, y = px(n['location']['lat'], n['location']['lon'])
        r = 7
        d.ellipse([x - r, y - r, x + r, y + r], fill=(24, 24, 22), outline=(255, 255, 255), width=2)
        d.text((x + 9, y - 10), '%d.%s' % (i + 1, n['name'][:12]), fill=(24, 24, 22), font=f2)

    # 段首尾接缝标记
    for i in range(len(segs) - 1):
        a = segs[i]['geometry']['coordinates'][-1]
        b = segs[i + 1]['geometry']['coordinates'][0]
        gap = hav((a[1], a[0]), (b[1], b[0]))
        if gap > 5:
            x, y = px(a[1], a[0])
            d.ellipse([x - 12, y - 12, x + 12, y + 12], outline=(255, 0, 255), width=3)

    d.text((12, 8), '%s %s  节点%d 段%d  声明合计%.2fkm' % (
        rid, tag, len(nodes), len(segs), sum(s['lengthKm'] for s in segs)),
        fill=(20, 20, 20), font=font(24))

    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, '%s_audit%s.png' % (rid, tag))
    im.save(p)
    return p


def main():
    for rid, n, s, w in ROUTES:
        p = render(rid, n, s, w)
        print('saved', p)
        # 长路线再出 4 象限放大图
        segs = json.load(open(os.path.join(ROOT, s), encoding='utf-8'))['segments']
        pts = [(c[1], c[0]) for sg in segs for c in sg['geometry']['coordinates']]
        lats = [x[0] for x in pts]; lons = [x[1] for x in pts]
        la0, la1, lo0, lo1 = min(lats), max(lats), min(lons), max(lons)
        if (la1 - la0) > 0.03 or (lo1 - lo0) > 0.03:
            mla, mlo = (la0 + la1) / 2, (lo0 + lo1) / 2
            for name, bb in [
                ('_NW', (mla, la1 + 0.003, lo0 - 0.003, mlo)),
                ('_NE', (mla, la1 + 0.003, mlo, lo1 + 0.003)),
                ('_SW', (la0 - 0.003, mla, lo0 - 0.003, mlo)),
                ('_SE', (la0 - 0.003, mla, mlo, lo1 + 0.003)),
            ]:
                pp = render(rid, n, s, w, bbox=bb, tag=name, W=1400, H=1400)
                print('saved', pp)


if __name__ == '__main__':
    main()
