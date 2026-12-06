#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""花木水环 v7 沿线 POI 坐标采集（腾讯地图 WebService）"""
import json, os, time, urllib.request, urllib.parse

KEY = os.environ.get("QQMAP_KEY", "")  # 不要硬编码密钥，运行时从环境变量读取
URL = "https://apis.map.qq.com/ws/place/v1/search"

if not KEY:
    raise SystemExit("请先设置环境变量 QQMAP_KEY（腾讯位置服务 WebService key）")

KW = [
    "世纪公园2号门",
    "上海科技馆",
    "世纪公园地铁站",
    "花木路地铁站",
    "龙阳路地铁站",
    "上海图书馆东馆",
    "磁浮列车龙阳路站",
    "樱花路咸塘浜桥",
    "牡丹路咸塘浜桥",
    "杜鹃路咸塘浜桥",
    "花木路咸塘浜桥",
    "锦绣路地铁站",
]

def search(kw):
    params = [
        ("keyword", kw),
        ("boundary", "region(上海,0)"),
        ("page_size", 3),
        ("page_index", 1),
        ("key", KEY),
        ("output", "jsonp"),
    ]
    url = URL + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "huamu-poi/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        d = json.loads(r.read().decode("utf-8"))
    if d.get("status") != 0:
        print(f"  !! {kw}: status={d.get('status')} msg={d.get('message')}")
        return []
    return d.get("data", [])

out = {}
for kw in KW:
    print(f"== {kw}")
    try:
        items = search(kw)
    except Exception as e:
        print(f"  !! {kw}: {e}")
        items = []
    rows = []
    for it in items:
        loc = it.get("location", {})
        rows.append({
            "name": it.get("title"),
            "addr": it.get("address"),
            "lat": loc.get("lat"), "lng": loc.get("lng"),
        })
        print(f"   {it.get('title')}  ({loc.get('lat')},{loc.get('lng')})  {it.get('address','')}")
    out[kw] = rows
    time.sleep(0.4)

with open("data/raw/huamu_pois_tencent.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print("saved -> data/raw/huamu_pois_tencent.json")
