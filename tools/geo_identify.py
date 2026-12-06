"""geo_identify.py — 用 Nominatim 识别轨迹关键点的地理身份，并正向搜索地标坐标。

用法：
  python geo_identify.py            # 内置陆家嘴水环轨迹的关键点与地标清单

输出：每个轨迹点的地址/要素类型；每个地标的候选坐标（供节点吸附用）。
注意 Nominatim 速率限制 1 次/秒，脚本已内置 sleep。
"""

import json
import time
import urllib.error
import urllib.parse
import urllib.request

UA = {"User-Agent": "RunnerBookDataPipeline/1.0 (personal project, local use)"}
BASE = "https://nominatim.openstreetmap.org"

# 2026-10-07 骑行轨迹（21.4km 闭环）关键点，由 tools/gpx_inspect 分析得出
TRACK_POINTS = [
    ("起点=终点 0km", 31.2222, 121.5475),
    ("东端 2.69km", 31.2269, 121.5690),
    ("北转角 3.57km", 31.2342, 121.5674),
    ("转向群 5.90km", 31.2411, 121.5549),
    ("北端 8.37km", 31.2534, 121.5402),
    ("11km", 31.2466, 121.5154),
    ("西端 13.68km", 31.2403, 121.4911),
    ("17km", 31.2177, 121.5083),
    ("南端 17.68km", 31.2167, 121.5144),
    ("19km", 31.2211, 121.5249),
    ("21km", 31.2205, 121.5435),
]

LANDMARKS = [
    "水舞桥 浦东新区",
    "东方路浮岛栈桥",
    "京电号绿地",
    "泾羽园",
    "老白渡滨江绿地",
    "民生码头",
    "1862船厂艺术中心",
    "世纪公园 浦东新区",
    "芳甸路地铁站",
    "上海科技馆",
    "竹园绿地",
    "塘桥公园",
]


def _get(url, retries=2):
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except (urllib.error.URLError, TimeoutError) as e:
            if attempt == retries:
                raise
            time.sleep(3)


def reverse(lat, lon):
    q = urllib.parse.urlencode(
        {"lat": lat, "lon": lon, "format": "jsonv2", "zoom": 18, "accept-language": "zh"}
    )
    return _get(f"{BASE}/reverse?{q}")


def search(q):
    p = urllib.parse.urlencode(
        {"q": q, "format": "jsonv2", "limit": 3, "accept-language": "zh", "countrycodes": "cn"}
    )
    return _get(f"{BASE}/search?{p}")


def main():
    print("=== 轨迹关键点反向地理编码 ===")
    for name, lat, lon in TRACK_POINTS:
        try:
            r = reverse(lat, lon)
            addr = r.get("address", {})
            interesting = {k: addr[k] for k in ("road", "suburb", "city_district", "quarter", "neighbourhood", "park", "waterway", "attraction") if k in addr}
            print(f"{name:14s} ({lat},{lon})")
            print(f"   类型: {r.get('category')}/{r.get('type')}  名称: {r.get('name')}")
            print(f"   地址: {r.get('display_name', '')[:110]}")
            if interesting:
                print(f"   关键字段: {json.dumps(interesting, ensure_ascii=False)}")
        except Exception as e:
            print(f"{name}: ERROR {e}")
        time.sleep(1.3)

    print("\n=== 地标正向搜索（候选坐标）===")
    for q in LANDMARKS:
        try:
            rs = search(q)
            if not rs:
                print(f"{q}: 无结果")
            for x in rs[:2]:
                print(f"{q} -> {x.get('lat')},{x.get('lon')}  {x.get('type')}  {x.get('display_name', '')[:70]}")
        except Exception as e:
            print(f"{q}: ERROR {e}")
        time.sleep(1.3)


if __name__ == "__main__":
    main()
