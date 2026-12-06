#!/usr/bin/env python3
"""build_dongan_config.py — 生成东岸绿道路线配置（config/dongan_greenway.json）

节点坐标来源：
  OSM ferry_terminal / leisure=park（北段采集 + Photon 补南段）
  官方望江驿位置表（上观新闻 2024-02，24 座：绿地名 = 节点名）
  桥梁浦东侧落点（Photon；南浦/卢浦按步道穿越点微调，注记待勘校）
插值节点：官方绿地名在 OSM/Photon 无坐标的，按里程插值（approx，待勘校）
"""
import json
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHAIN = os.path.join(ROOT, "data", "raw", "dongan_stitched.json")
OUT_CFG = os.path.join(ROOT, "config", "dongan_greenway.json")
OUT_GPX = os.path.join(ROOT, "data", "raw", "dongan_greenway_design.gpx")

KX, KY = 95163.0, 110540.0


def dm(a, b):
    return math.hypot((b[0] - a[0]) * KY, (b[1] - a[1]) * KX)


chain = [tuple(p) for p in json.load(open(CHAIN, encoding="utf-8"))]
cum = [0.0]
for i in range(1, len(chain)):
    cum.append(cum[-1] + dm(chain[i - 1], chain[i]))


def path_km(lat, lon):
    i = min(range(len(chain)), key=lambda k: dm(chain[k], (lat, lon)))
    return cum[i] / 1000


# (id, 名称, 类型, 定位, 定位方式, 备注)
NODES = [
    ("n_dg_yangpubridge", "杨浦大桥（起点）", "bridge", (31.2557, 121.5446), "anchor",
     "官方路线北起点（2017 年底贯通的 22km 核心段自杨浦大桥起）。步道起点=歇浦路渡口畔，"
     "OSM 东岸绿道 way 链北端"),
    ("n_dg_minsheng", "民生路渡口", "ferry", (31.2498, 121.5331), "anchor",
     "黄浦江民生路渡口（OSM ferry_terminal）；民丹线轮渡。与陆家嘴水环路线的"
     "「民生路渡口」节点同址（两路线交汇点）"),
    ("n_dg_qichangzhan", "其昌栈渡口", "ferry", (31.2469, 121.5150), "anchor",
     "其昌栈轮渡站 + 其昌栈桥（2017 年底建成，主桥 340m，三道抬升跨越渡口与东方路隧道）；"
     "二层「浦江之镜」城市客厅"),
    ("n_dg_taitongzhan", "泰同栈渡口", "ferry", (31.2463, 121.5012), "anchor",
     "泰同栈轮渡站（OSM ferry_terminal）"),
    ("n_dg_lujiazui_bend", "东方明珠·陆家嘴弯顶", "landmark", (31.2403, 121.4911), "anchor",
     "浦江东岸最西处（陆家嘴弯），东方明珠方向；与陆家嘴水环路线「弯顶」节点同址"),
    ("n_dg_dongchanglu", "东昌路渡口", "ferry", (31.2319, 121.4986), "anchor",
     "东昌路轮渡站（OSM）；望江驿 7 号=东昌滨江绿地"),
    ("n_dg_yangjiadu", "杨家渡渡口", "ferry", (31.2259, 121.5040), "anchor",
     "杨家渡轮渡站（OSM）；近望江驿 8 号=老白渡滨江绿地（1862 船厂方向，"
     "项目记忆标注的最佳日落点）"),
    ("n_dg_tangqiao", "塘桥渡口", "ferry", (31.2149, 121.5071), "anchor",
     "塘桥轮渡站（OSM）；近望江驿 9 号=中栈滨江绿地"),
    ("n_dg_nanpubridge", "南浦大桥", "bridge", (31.2075, 121.5009), "anchor",
     "步道自浦东侧桥下穿过；Photon 定位 (31.2075,121.5009) 距步道 284m，"
     "锚点按步道穿越点微调，待勘校"),
    ("n_dg_nanmatou", "南码头渡口", "ferry", (31.2047, 121.5011), "anchor",
     "南码头轮渡站（OSM ferry_terminal）"),
    ("n_dg_bailianjing", "白莲泾公园", "park", 12.80, "interpolated",
     "望江驿 10/11 号所在绿地；OSM/Photon 无坐标，按里程插值（approx，待勘校）"),
    ("n_dg_lupubridge", "卢浦大桥", "bridge", (31.1895, 121.4830), "anchor",
     "步道自浦东侧桥下穿过；Photon 仅索引浦西桥头 (31.1907,121.4766)，"
     "浦东落点按世博公园北端河口推定，待勘校"),
    ("n_dg_expo_park", "上海世博公园", "park", (31.1876, 121.4750), "anchor",
     "OSM leisure=park（lat 31.1873-31.1913，滨江岸边长约 1.2km）；望江驿 12 号所在绿地；"
     "锚点取公园南段滨江"),
    ("n_dg_houtan", "后滩滨江绿地", "park", (31.1828, 121.4649), "anchor",
     "后滩公园滨江段（Photon）；望江驿 13/14 号所在绿地"),
    ("n_dg_yaohua", "耀华滨江绿地", "park", 18.00, "interpolated",
     "望江驿 15/16 号所在绿地；OSM/Photon 无坐标，按里程插值（approx，待勘校）"),
    ("n_dg_qiantan_friend", "前滩友城公园", "park", 19.30, "interpolated",
     "望江驿 17 号所在绿地；OSM/Photon 无坐标，按里程插值（approx，待勘校）"),
    ("n_dg_qiantan_leisure", "前滩休闲公园", "park", (31.1521, 121.4608), "anchor",
     "Photon 定位；望江驿 18 号所在绿地"),
    ("n_dg_manliyi", "鳗鲡嘴滨江绿地", "park", 21.80, "interpolated",
     "望江驿 19/20 号所在绿地（鳗鲡嘴=黄浦江大拐角）；按里程插值（approx，待勘校）"),
    ("n_dg_sanlin", "三林滨江绿地", "park", 22.90, "interpolated",
     "望江驿 21/22 号所在绿地；按里程插值（approx，待勘校）"),
    ("n_dg_xupubridge", "徐浦大桥（经典段终点）", "bridge", (31.1294, 121.4645), "anchor",
     "官方 22km 核心段南端（Photon 定位）；以南为 2023 年 6 月贯通的南延伸段"
     "（徐浦大桥→闵行区界，约 2km，望江驿 23/24 号）"),
    ("n_dg_junxi", "筠溪滨江绿地", "park", 25.00, "interpolated",
     "望江驿 23/24 号所在绿地（南延伸段）；按里程插值（approx，待勘校）"),
    ("n_dg_minhang_boundary", "闵行区界（延伸段终点）", "entrance",
     (31.1135, 121.4636), "anchor",
     "OSM 东岸绿道 way 链南端=官方南延伸段终点（闵行区界）"),
]

# 校验顺序与间距
rows = []
for nid, name, ntype, loc, how, note in NODES:
    km = path_km(*loc) if how == "anchor" else loc
    rows.append((km, name, how))
for i in range(len(rows) - 1):
    gap = rows[i + 1][0] - rows[i][0]
    assert gap > 0.05, f"节点过近/乱序: {rows[i][1]}({rows[i][0]:.2f}) → {rows[i+1][1]}({rows[i+1][0]:.2f})"
print(f"节点 {len(NODES)} 个，顺序校验通过；跨度 {rows[0][0]:.2f}~{rows[-1][0]:.2f}km")

# 徐浦大桥之后的段标记为南延伸段（inOfficialRing=False）
xuPu_km = path_km(31.1294, 121.4645)
segs = []
for i in range(len(NODES) - 1):
    a, b = rows[i], rows[i + 1]
    ext = a[0] >= xuPu_km - 0.01  # 起点已在徐浦大桥以南 = 延伸段
    segs.append({
        "waterway": "黄浦江",
        "inOfficialRing": not ext,
        "waypoints": [],
        "note": ("南延伸段（徐浦大桥→闵行区界，2023-06 贯通，望江驿 23/24 号）"
                 if ext else "东岸滨江绿道（漫步/跑步/骑行三道贯通）"),
    })

cfg = {
    "routeId": "dongan_greenway",
    "routeName": "东岸绿道（浦东滨江 · 杨浦大桥→闵行区界）",
    "routeType": "riverside",
    "isLoop": False,
    "idPrefix": "n_dg",
    "officialLengthKm": 22.0,
    "officialLengthNote": "官方口径：2017 年底杨浦大桥→徐浦大桥 22km 贯通；"
                           "2023-06 南延伸 2km（徐浦大桥→闵行区界）后总贯通约 24km。"
                           "本路线 OSM 步道口径 25.85km（含渡口绕行），经典段（→徐浦大桥）"
                           "OSM 口径 23.80km，与官方 22km 差 1.8km，疑为 9 处轮渡站绕行"
                           "（官方另建 12 座园桥跨越轮渡口），待实地步校",
    "trackFile": "data/raw/dongan_greenway_design.gpx",
    "trackSource": "OSM 东岸绿道 way 缝合（北段 54 way + 南段补采 28 way，"
                   "按 id 去重 76 条，贪心缝合+尖刺去除）",
    "lengthSource": "osm_design_20261014",
    "authoring": "OSM 公开数据 authoring（无 GPX 实测）；lengthDesign=步道几何量算值，"
                 "lengthMeasured 待用户实跑校准",
    "outDir": "data/processed/dongan-greenway",
    "nodes": [
        {"id": nid, "name": name, "type": ntype,
         "location": list(loc) if isinstance(loc, tuple) else loc,
         "locMethod": how, "note": note}
        for nid, name, ntype, loc, how, note in NODES
    ],
    "segments": segs,
}

os.makedirs(os.path.dirname(OUT_CFG), exist_ok=True)
with open(OUT_CFG, "w", encoding="utf-8") as f:
    json.dump(cfg, f, ensure_ascii=False, indent=1)
print(f"✓ 配置已写出 {OUT_CFG}")

# 设计轨迹 GPX（供管线消费）
lines = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<gpx version="1.1" creator="paozhelushu-authoring" '
         'xmlns="http://www.topografix.com/GPX/1/1">',
         '<trk><name>东岸绿道（OSM 设计轨迹）</name><trkseg>']
for la, lo in chain:
    lines.append(f'<trkpt lat="{la:.6f}" lon="{lo:.6f}"/>')
lines.append('</trkseg></trk></gpx>')
with open(OUT_GPX, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print(f"✓ 设计轨迹 GPX 已写出 {OUT_GPX}（{len(chain)} 点）")
