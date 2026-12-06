#!/usr/bin/env python3
"""segment_track.py — 勘路 GPX → 节点吸附 → 自动分段 → 结构化数据

跑者路书 · 数据生产线第③步（方案 §7.1 SOP 的「③导入」自动化部分）

用法：
    python tools/segment_track.py <track.gpx> [--out-dir data/processed]

节点定位策略（无在线地图服务环境的降级方案，全部标注置信度）：
  - anchor      ：由轨迹几何特征直接定位（起终点 / 折返极值点 / 贴江点），
                  输出吸附偏差，>150m 告警；
  - interpolated：按方案 §8.2 示意里程在轨迹上插值，名称沿用官方报道地物，
                  **位置待现场勘校**，confidence=interpolated。

路线口径（2026-10-12 用户确认）：
  官方《浦东新区陆家嘴水环管理若干规定》水环范围 = 张家浜(江—花段) +
  三八河 + 洋泾港(三八河—江)，河道 12.5km，不含黄浦江边滨江段；
  本数据集按用户指示把 21.4km 整圈当一条水环保管路线处理，
  滨江段在 attributes.inOfficialRing 中标记 false。
"""

import argparse
import bisect
import json
import math
import os
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gpx_inspect import load_points, haversine  # noqa: E402

ROUTE_ID = "ljz_water_ring"
ROUTE_NAME_BASE = "陆家嘴水环（环线"  # 完整名称在 main() 按修正后总里程动态生成
OFFICIAL_RING_KM = 12.5  # 官方河道长度（不含滨江）

# ── 节点定义（沿轨迹行进方向）──────────────────────────────────────────
# (id, 名称, 类型, 定位, 定位方式, 备注)
# 2026-10-14 重构（用户指令：删内陆交口点 + 补全全线道路交叉点）：
#   ① 删除「三八河·洋泾港交口」(31.2411,121.5549)——位于内陆羽山路上、距河心121m；
#      新增河边节点「羽山路·洋泾港」(31.24058,121.55396)，绕路扣减按新结构重算 -463m
#   ② 全线道路交叉点补全（数据源：OSM Overpass 2080条道路way × GPX轨迹求交，
#      脚本 tools/crossing_analysis.py，输出 data/processed/crossings.json）：
#      纳入规则=命名道路与路线平面相交(A类)或跨河且距轨迹<70m(B类)；
#      排除=绿道内部路径(东岸绿道/上海绿道)、隧道(大连路/新建路/人民路/延安东路/复兴东路/江浦路)、
#            规划未建(南北通道)、既有节点250m内已覆盖(洋泾镇路/北洋泾路/内环高架共点)
#   ③ 河道归属勘校（2026-10-14）：水舞桥位于洋泾港×张家浜交汇处（浦东政府网/静安政府网/
#      腾讯/中国经济网多方证实，双塔单索面斜拉桥227m，西南角浦开世纪珑墅→东北角上海瑞东医院），
#      即轨迹2.69km折返点；原1.20km插值节点有误，删除并将水舞桥节点移至交汇处。
#      三八河/洋泾港分界=杨高中路(4.93km)：2005《浦东新区水务规划》"黄浦江-杨高路河段明确
#      标注为洋泾港"；腾讯2021"三八河(杨高路-罗山路)"最美河道段；三八河=杨高中路→张家浜交汇处
NODES = [
    ("n_ljz_centurypark2", "世纪公园·二号门（起点）", "park_gate",
     (31.2222, 121.5475), "anchor",
     "轨迹起终点（闭环）。用户 2026-10-13 确认：起点为世纪公园二号门（花木路），"
     "非芳甸路站；芳甸路站（9号线）降为 S28 途经点"),
    ("n_ljz_fangdianlu", "芳甸路·张家浜", "crossing",
     (31.223764, 121.555545), "anchor",
     "芳甸路（secondary）×张家浜，路线平面相交（距轨迹1.6m）。过街入世纪公园东门"),
    ("n_ljz_liushanlu", "柳衫路", "crossing",
     (31.22395, 121.56304), "anchor",
     "柳衫路（residential）×路线平面相交（距轨迹2m）。居民区小路口"),
    ("n_ljz_luoshanlu_zjb", "罗山路·张家浜", "crossing",
     (31.225844, 121.566730), "anchor",
     "罗山路（primary）×张家浜平面相交（距轨迹0.4m，含内环高架路共点）。"
     "罗山路全程两次跨越路线：此处张家浜段 + 4.01km三八河段"),
    ("n_ljz_shuiwuqiao", "水舞桥（洋泾港×张家浜）", "bridge",
     (31.2269, 121.5690), "anchor",
     "2026-10-14 勘校：水舞桥位于洋泾港与张家浜两河交汇处（浦东政府网/静安政府网/腾讯/"
     "中国经济网多方证实），双塔单索面斜拉桥、C形平面、全长227m，桥南头浦开世纪珑墅北侧、"
     "北头上海瑞东医院南侧；本节点=桥东北头（轨迹东端折返点）。2024-06 建成，标志水环闭环。"
     "原1.20km插值节点位置有误已删除。官方：'沿张家浜向西，途经水舞桥、世纪公园、上海科技馆'"),
    ("n_ljz_jinxiudonglu", "锦绣东路·三八河", "bridge",
     (31.229765, 121.568309), "anchor",
     "锦绣东路（secondary）跨三八河桥梁，路线从桥下经过（距轨迹26.5m）"),
    ("n_ljz_luoshanlu_sba", "罗山路·三八河", "crossing",
     (31.234725, 121.564027), "anchor",
     "罗山路（primary，含内环高架路/trunk_link共点）×三八河平面相交（距轨迹1.5m）。"
     "罗山路至水舞桥段为官方布置的约2km月季花墙（腾讯2024，待勘校）"),
    ("n_ljz_sanbahe_mid", "三八河中段", "junction",
     4.30, "interpolated",
     "三八河两岸步道；官方报道无命名节点，占位待勘校。位于罗山路(4.01)—杨高中路(4.93)之间"),
    ("n_ljz_yanggaozhonglu", "杨高中路（洋泾港起点）", "bridge",
     (31.23433, 121.55537), "anchor",
     "杨高中路（primary）×河道桥梁交点（距轨迹25m）。**三八河/洋泾港分界**："
     "2005《浦东新区水务规划》'黄浦江-杨高路河段明确标注为洋泾港'；此处起为洋泾港"),
    ("n_ljz_lingshanlu", "灵山路·洋泾港", "bridge",
     (31.23766, 121.55435), "anchor",
     "灵山路（residential）跨洋泾港桥梁，路线从桥下经过（距轨迹21m）"),
    ("n_ljz_yushanlu", "羽山路·洋泾港", "bridge",
     (31.24058, 121.55396), "anchor",
     "羽山路（tertiary）×洋泾港河边交点（原泾羽园处，距河心约10m）。"
     "**本节点为原内陆'三八河·洋泾港交口'(31.2411,121.5549, 距河心121m)的河边替代**——"
     "用户2026-10-13查明：羽山路右岸断头路致轨迹绕行，河边直连按OSM河心线投影法预估扣减463m"),
    ("n_ljz_zhangyanglu", "张杨路·洋泾港桥", "bridge",
     (31.2425, 121.5501), "anchor",
     "洋泾港上的过河桥（近 6 号线北洋泾路站）。OSM 张杨路×洋泾港河道交点；"
     "京电号绿地在桥附近（待勘校）"),
    ("n_ljz_boshanlu", "博山路·洋泾港", "bridge",
     (31.2447, 121.5478), "anchor",
     "洋泾港上的过河桥。OSM 博山路×洋泾港河道交点；轨迹过桥点，"
     "过桥需注意机动车（待勘校）。洋泾镇路在此共点（相距<10m，不单设节点）"),
    ("n_ljz_pudongdadao", "浦东大道·洋泾港", "crossing",
     (31.24952, 121.54325), "anchor",
     "浦东大道（primary）×路线平面相交（距轨迹2m，含浦东大道地道/北洋泾路共点）。"
     "浦东大道地道为过江隧道，路线从地道上方道路经过"),
    ("n_ljz_changyilu", "昌邑路·洋泾港", "bridge",
     (31.25150, 121.54160), "anchor",
     "昌邑路（secondary）跨洋泾港桥梁，路线从桥下经过（距轨迹23m）"),
    ("n_ljz_minsheng_ferry", "民生路渡口", "ferry",
     (31.2500, 121.5330), "anchor",
     "黄浦江民生路渡口（Photon 确认 ferry_terminal）。位于东岸滨江绿道，"
     "**非官方水环范围**；渡口在江边、绿道退界约 75m，节点按轨迹落点标注"),
    ("n_ljz_yangjing_port", "黄浦江·洋泾港口", "entrance",
     (31.2471, 121.5253), "anchor",
     "**官方水环起点**（新华社：'以黄浦江洋泾港为起点'）。位置由①轨迹离开"
     "洋泾港河道贴东岸的过渡点 ②官方'水环+滨江≈20.6km'交叉验证推定"
     "（滨江段≈7.7km vs 官方隐含≈8.1km），待实地确认"),
    ("n_ljz_binjiang_north", "陆家嘴滨江北段", "landmark",
     12.00, "interpolated",
     "东岸绿道；**非官方水环范围**；占位待勘校"),
    ("n_ljz_lujiazui_bend", "东方明珠·陆家嘴弯顶", "landmark",
     (31.2403, 121.4911), "anchor",
     "轨迹西端极值点；浦江东岸最西处（陆家嘴弯）；东方明珠方向"),
    ("n_ljz_dongchang_binjiang", "东昌滨江中段", "landmark",
     15.70, "interpolated",
     "东岸绿道；**非官方水环范围**；占位待勘校"),
    ("n_ljz_puminglu", "浦明路（黄浦滨江）", "crossing",
     (31.21708, 121.51035), "anchor",
     "浦明路（secondary）×东岸滨江绿道平面相交（距轨迹0m）。此处尚在黄浦江滨江"
     "（张家浜口在其东侧约400m），非张家浜段；浦东南路/张家浜路在其北侧共点，"
     "由张家浜口节点覆盖"),
    ("n_ljz_zhangjiabang_port", "黄浦江·张家浜口", "entrance",
     (31.2167, 121.5144), "anchor",
     "轨迹南端贴江点；官方水环终点（'至黄浦江张家浜'）。覆盖浦东南路/南北通道/张家浜路共点"),
    ("n_ljz_nanquanlu", "南泉路·张家浜", "crossing",
     (31.21798, 121.51865), "anchor",
     "南泉路（tertiary）×路线平面相交（距轨迹1m）。官方彩叶段西端（待勘校）"),
    ("n_ljz_dongfanglu", "东方路·张家浜", "crossing",
     (31.22110, 121.52474), "anchor",
     "东方路（secondary）×路线平面相交（距轨迹0m）。东方路浮岛栈桥在水环官方"
     "建设成效点位之列（腾讯2024；OSM该处tagged cycleway，浮岛栈桥位置待勘校）"),
    ("n_ljz_zhulinlu", "竹林路", "crossing",
     (31.22142, 121.52921), "anchor",
     "竹林路（residential）×路线平面相交（距轨迹1m）"),
    ("n_ljz_jinxiufang", "锦绣坊（锦延路）", "landmark",
     (31.2196, 121.5328), "anchor",
     "沿张家浜的 700m 商业街区（锦延路329号，近锦绣路，前身逸飞创意街），"
     "与上海科技馆隔河相望、世纪公园东南侧；跑者补给/咖啡点。"
     "坐标来源：OSM 锦延路数据吸附（用户 2026-10-13 两次要求补充此点）。"
     "覆盖杨高南路/杨高路地道/锦康路共点"),
    ("n_ljz_kejiguan", "上海科技馆·秘境花园", "landmark",
     (31.2206, 121.5378), "anchor",
     "亲子/科普口袋公园（秘境花园在科技馆南侧）。用户 2026-10-13 确认："
     "科技馆与轨迹步道**同在张家浜北岸**——吸附偏差≈197m 为科技馆园区到滨河"
     "步道的退界距离（世纪大道一侧），非过河。坐标来源：OSM 上海科技馆"
     "（世纪大道2000号）；与锦绣坊地理距离<1km（隔河相望），由插值升级为锚点"),
    ("n_ljz_jinxiulu", "锦绣路·张家浜", "crossing",
     (31.21816, 121.53978), "anchor",
     "锦绣路（secondary）×路线平面相交（距轨迹0m）。世纪公园东南侧过街口"),
]

# ── 分段属性表（与 NODES 顺序对应，S_i = node[i-1] → node[i]）────────────
# 2026-10-14 重构：15段→28段（补全12个道路交叉点节点、删内陆交口、水舞桥移位）
# 河道归属口径：三八河=杨高中路(4.93km)→张家浜交汇处；洋泾港=杨高中路→黄浦江
# （2005《浦东新区水务规划》"黄浦江-杨高路河段明确标注为洋泾港"）
SEG_ATTRS = [
    {"waterway": "张家浜", "inOfficialRing": True, "waypoints": [],
     "note": "张家浜东段步道；世纪公园二号门→芳甸路"},
    {"waterway": "张家浜", "inOfficialRing": True, "waypoints": [],
     "note": "张家浜东段；芳甸路→柳衫路（居民区段）"},
    {"waterway": "张家浜", "inOfficialRing": True, "waypoints": [],
     "note": "张家浜东段；柳衫路→罗山路"},
    {"waterway": "张家浜", "inOfficialRing": True, "waypoints": [],
     "note": "张家浜东段；罗山路→水舞桥（洋泾港×张家浜交汇处，官方途经点）"},
    {"waterway": "三八河", "inOfficialRing": True, "waypoints": [],
     "note": "三八河（官方口径：三八河连接张家浜花段与洋泾港）；水舞桥→锦绣东路。"
             "注：OSM 将该段错标为洋泾港，按官方文件及2005水务规划归三八河"},
    {"waterway": "三八河", "inOfficialRing": True, "waypoints": [],
     "note": "三八河；锦绣东路→罗山路（罗山路至水舞桥为官方约2km月季花墙段，待勘校）"},
    {"waterway": "三八河", "inOfficialRing": True, "waypoints": [],
     "note": "三八河；罗山路→三八河中段"},
    {"waterway": "三八河", "inOfficialRing": True, "waypoints": [],
     "note": "三八河；中段→杨高中路（三八河/洋泾港分界，2005水务规划口径）"},
    {"waterway": "洋泾港", "inOfficialRing": True, "waypoints": [],
     "note": "洋泾港（2005水务规划：黄浦江-杨高路河段）；杨高中路→灵山路"},
    {"waterway": "洋泾港", "inOfficialRing": True, "waypoints": [],
     "note": "洋泾港；灵山路→羽山路（沿河东岸）"},
    {"waterway": "洋泾港", "inOfficialRing": True,
     "waypoints": ["京电号绿地（近张杨路，待勘校）"],
     "note": "洋泾港；羽山路河边节点→张杨路桥沿河直连（原内陆交口节点已删）。原 GPX 轨迹在"
             "羽山路右岸断头处绕行（用户 2026-10-13 查明）：河边点→内陆羽山路 spur→锯齿返回，"
             "按沿河直连预估扣减 463m（GPS 实测 928.3m → 直连 465.4m：河边 Spur 20.7m + "
             "OSM 河心线弧长 436.7m + 桥 Spur 8.0m，方法：OSM 洋泾港中心线投影法，"
             "见 tools/detour_analysis_v2.py）；段几何中段为 OSM 河心线采样直连，两端保留 GPS 实测点",
     "lengthCorrectionM": -463,
     "geometryOverride": [
         [121.553961, 31.240583], [121.553821, 31.240436],
         [121.553612, 31.240585], [121.553392, 31.240707], [121.553206, 31.240759],
         [121.553043, 31.240777], [121.552847, 31.240776], [121.552633, 31.240788],
         [121.552424, 31.240841], [121.552236, 31.240931], [121.552111, 31.241023],
         [121.551985, 31.241154], [121.551823, 31.241372], [121.551587, 31.241628],
         [121.551346, 31.241859], [121.551037, 31.241994], [121.549900, 31.242509],
         [121.550061, 31.242436], [121.550087, 31.242278],
     ]},
    {"waterway": "洋泾港", "inOfficialRing": True,
     "waypoints": ["京电号绿地（近张杨路，待勘校）"],
     "note": "洋泾港；张杨路桥→博山路"},
    {"waterway": "洋泾港", "inOfficialRing": True, "waypoints": [],
     "note": "洋泾港；博山路→浦东大道"},
    {"waterway": "洋泾港", "inOfficialRing": True, "waypoints": [],
     "note": "洋泾港北段；浦东大道→昌邑路"},
    {"waterway": "洋泾港→东岸滨江", "inOfficialRing": True, "waypoints": [],
     "note": "洋泾港西北段；约 8.4km 处滨河绿道断头，轨迹绕行切入昌邑路/"
     "东岸绿道——尾段（→民生路渡口）实为黄浦滨江，官方河段归属待勘校"},
    {"waterway": "东岸滨江", "inOfficialRing": False, "waypoints": [],
     "note": "东岸绿道；民生路渡口→洋泾港口（官方水环起点，位置待实地确认）"},
    {"waterway": "东岸滨江", "inOfficialRing": False, "waypoints": [],
     "note": "东岸绿道；官方水环范围外，滨江衔接段北端"},
    {"waterway": "东岸滨江", "inOfficialRing": False, "waypoints": [],
     "note": "东岸绿道；向陆家嘴弯顶"},
    {"waterway": "东岸滨江", "inOfficialRing": False, "waypoints": [],
     "note": "东岸绿道；陆家嘴弯顶→东昌滨江"},
    {"waterway": "东岸滨江", "inOfficialRing": False, "waypoints": [],
     "note": "东岸绿道；东昌滨江→浦明路（尚在黄浦江滨江，未到张家浜口）"},
    {"waterway": "东岸滨江", "inOfficialRing": False, "waypoints": [],
     "note": "东岸绿道；浦明路→黄浦江·张家浜口（官方水环终点）"},
    {"waterway": "张家浜", "inOfficialRing": True,
     "waypoints": ["东方路浮岛栈桥", "锦绣路—南泉路（官方彩叶段，待勘校）"],
     "note": "张家浜西段；入江口→南泉路"},
    {"waterway": "张家浜", "inOfficialRing": True,
     "waypoints": ["东方路浮岛栈桥"],
     "note": "张家浜西段；南泉路→东方路（东方路浮岛栈桥为官方建设成效点位，位置待勘校）"},
    {"waterway": "张家浜", "inOfficialRing": True, "waypoints": [],
     "note": "张家浜西段；东方路→竹林路"},
    {"waterway": "张家浜", "inOfficialRing": True, "waypoints": [],
     "note": "张家浜西段；竹林路→锦绣坊（与科技馆隔河相望）"},
    {"waterway": "张家浜", "inOfficialRing": True, "waypoints": [],
     "note": "锦绣坊（南岸）↔科技馆（北岸）隔河相望<1km；本段轨迹沿北岸"},
    {"waterway": "张家浜", "inOfficialRing": True, "waypoints": [],
     "note": "张家浜西段；科技馆→锦绣路"},
    {"waterway": "张家浜", "inOfficialRing": True,
     "waypoints": ["芳甸路站（9号线，近世纪公园，待勘校）"],
     "note": "张家浜西段；锦绣路→世纪公园二号门回到起点（闭环）"},
]

SNAP_TOL_M = 150.0  # 锚点吸附偏差告警阈值


def dp_simplify(xy, epsilon):
    """Douglas-Peucker 简化（xy 为 [(x,y)] 米坐标）。"""
    if len(xy) < 3:
        return list(range(len(xy)))
    keep = [0, len(xy) - 1]

    def recurse(i, j):
        if j <= i + 1:
            return
        ax, ay = xy[i]
        bx, by = xy[j]
        dx, dy = bx - ax, by - ay
        seg = math.hypot(dx, dy)
        best, best_d = -1, -1.0
        for k in range(i + 1, j):
            px, py = xy[k]
            if seg == 0:
                d = math.hypot(px - ax, py - ay)
            else:
                t = ((px - ax) * dx + (py - ay) * dy) / (seg * seg)
                t = max(0.0, min(1.0, t))
                d = math.hypot(px - (ax + t * dx), py - (ay + t * dy))
            if d > best_d:
                best, best_d = k, d
        if best_d > epsilon:
            keep.append(best)
            recurse(i, best)
            recurse(best, j)

    recurse(0, len(xy) - 1)
    return sorted(keep)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("gpx")
    ap.add_argument("--out-dir", default="data/processed")
    ap.add_argument("--epsilon", type=float, default=6.0, help="几何抽稀阈值（米）")
    ap.add_argument("--max-pts", type=int, default=60, help="每段几何最大点数")
    args = ap.parse_args()

    pts, _, _ = load_points(args.gpx)
    if len(pts) < 10:
        print("轨迹点不足", file=sys.stderr)
        sys.exit(1)

    # 累计里程
    cum = [0.0]
    for i in range(1, len(pts)):
        cum.append(cum[-1] + haversine(pts[i - 1]["lat"], pts[i - 1]["lon"],
                                       pts[i]["lat"], pts[i]["lon"]))
    total_km = cum[-1] / 1000
    print(f"轨迹 {len(pts)} 点，总里程 {total_km:.2f} km")

    # 局部投影（用于 DP 简化与吸附距离）
    lat0 = sum(p["lat"] for p in pts) / len(pts)
    kx = 111320.0 * math.cos(math.radians(lat0))
    ky = 110540.0
    xy_all = [((p["lon"]) * kx, p["lat"] * ky) for p in pts]

    # 飞点清单（仅报告，不做剔除——保持实测原真）
    flyers = []
    for i in range(1, len(pts)):
        a, b = pts[i - 1], pts[i]
        if a["t"] and b["t"]:
            dt = (b["t"] - a["t"]).total_seconds()
            d = haversine(a["lat"], a["lon"], b["lat"], b["lon"])
            if 0 < dt < 5 and d / dt > 20:
                flyers.append({"idx": i, "km": round(cum[i] / 1000, 2), "meters": round(d)})

    # 暂停点（>30s）
    pauses = []
    for i in range(1, len(pts)):
        a, b = pts[i - 1], pts[i]
        if a["t"] and b["t"]:
            dt = (b["t"] - a["t"]).total_seconds()
            if dt > 30:
                pauses.append({"idx": i, "km": round(cum[i] / 1000, 2), "seconds": round(dt)})

    # ── 节点定位 ──────────────────────────────────────────────────────
    node_recs = []
    search_from = 0
    for nid, name, ntype, loc, how, note in NODES:
        if how == "anchor":
            la, lo = loc
            best_i, best_d = None, 1e18
            for i in range(search_from, len(pts)):
                d = haversine(la, lo, pts[i]["lat"], pts[i]["lon"])
                if d < best_d:
                    best_d, best_i = d, i
            idx, km, offset = best_i, cum[best_i] / 1000, best_d
        else:
            target_m = loc * 1000
            idx = min(bisect.bisect_left(cum, target_m), len(pts) - 1)
            km, offset = cum[idx] / 1000, None
        if idx <= search_from and how == "interpolated":
            idx = search_from + 1
            km = cum[idx] / 1000
        search_from = idx
        node_recs.append({
            "_id": nid, "name": name, "type": ntype,
            "location": {"lat": round(pts[idx]["lat"], 6), "lon": round(pts[idx]["lon"], 6)},
            "snapKm": round(km, 3), "snapOffsetM": round(offset, 1) if offset is not None else None,
            "confidence": how, "note": note,
        })

    # ── 切分 ──────────────────────────────────────────────────────────
    idxs = []
    search_from = 0
    for nid, name, ntype, loc, how, note in NODES:
        if how == "anchor":
            la, lo = loc
            best_i, best_d = None, 1e18
            for i in range(search_from, len(pts)):
                d = haversine(la, lo, pts[i]["lat"], pts[i]["lon"])
                if d < best_d:
                    best_d, best_i = d, i
            idxs.append((best_i, best_d))
        else:
            target_m = loc * 1000
            idx = min(bisect.bisect_left(cum, target_m), len(pts) - 1)
            idxs.append((idx, None))
        search_from = idxs[-1][0]
    idxs.append((len(pts) - 1, None))  # 闭环终点

    segments = []
    for i in range(len(NODES)):
        a = idxs[i][0]
        b = idxs[i + 1][0]
        seg_pts = pts[a:b + 1]
        length_m = cum[b] - cum[a]
        t0, t1 = pts[a]["t"], pts[b]["t"]
        dur = (t1 - t0).total_seconds() if (t0 and t1) else None
        seg_pauses = [p for p in pauses if a <= p["idx"] <= b]
        pause_sec = sum(p["seconds"] for p in seg_pauses)
        moving = (dur - pause_sec) if dur else None
        attr = dict(SEG_ATTRS[i])
        # 几何抽稀（geometryOverride 段直接用沿河直连点列，不抽稀）
        if attr.get("geometryOverride"):
            geom = [list(p) for p in attr["geometryOverride"]]
        else:
            seg_xy = xy_all[a:b + 1]
            keep = dp_simplify(seg_xy, args.epsilon)
            if len(keep) > args.max_pts:  # 等距再抽样
                step = (len(keep) - 1) / (args.max_pts - 1)
                keep = sorted({int(round(k * step)) for k in range(args.max_pts)} |
                              {len(seg_xy) - 1})
            geom = [[round(pts[a + k]["lon"], 6), round(pts[a + k]["lat"], 6)] for k in keep]
        corr_m = attr.get("lengthCorrectionM") or 0
        attr.pop("geometryOverride", None)  # 管线内部字段，不进 attributes
        length_corr_m = length_m + corr_m
        len_src = "gps_measured_20261007" if not corr_m else f"gps_measured_20261007_detour_adj{corr_m:+d}m"
        pace = (moving / (length_corr_m / 1000) / 60) if (moving and length_corr_m) else None
        segments.append({
            "_id": f"s_ljz_{i + 1:02d}",
            "routeId": ROUTE_ID,
            "seq": i + 1,
            "fromNode": NODES[i][0],
            "toNode": NODES[i + 1][0] if i + 1 < len(NODES) else NODES[0][0],
            "lengthKm": round(length_corr_m / 1000, 3),
            "lengthDesign": round(length_corr_m / 1000, 3),
            "lengthSource": len_src,
            "gpsRawKm": round(length_m / 1000, 3),
            "durationSec": round(dur) if dur else None,
            "movingSec": round(moving) if moving else None,
            "avgPaceSecPerKm": round(pace * 60) if pace else None,
            "pauseSec": pause_sec,
            "pointCount": len(seg_pts),
            "geometry": {"type": "LineString", "coordinates": geom},
            "attributes": attr,
        })

    # ── 输出 ──────────────────────────────────────────────────────────
    total_corr_m = sum((s["attributes"].get("lengthCorrectionM") or 0) for s in segments)
    corrected_total_km = total_km + total_corr_m / 1000
    route_name = f"陆家嘴水环（环线 {corrected_total_km:.1f}km · 含东岸滨江衔接段）"
    os.makedirs(args.out_dir, exist_ok=True)
    nodes_doc = {
        "routeId": ROUTE_ID,
        "routeName": route_name,
        "generatedAt": datetime.now().isoformat(timespec="seconds"),
        "source": {
            "gpx": os.path.basename(args.gpx),
            "method": "anchor-snap + interpolated-placeholder",
            "officialRingKm": OFFICIAL_RING_KM,
            "trackTotalKm": round(total_km, 2),
            "detourCorrectionM": round(total_corr_m, 1),
            "correctedTotalKm": round(corrected_total_km, 2),
        },
        "nodes": node_recs,
    }
    segs_doc = {
        "routeId": ROUTE_ID,
        "routeName": route_name,
        "generatedAt": nodes_doc["generatedAt"],
        "segments": segments,
    }
    nodes_path = os.path.join(args.out_dir, "nodes.json")
    segs_path = os.path.join(args.out_dir, "segments.json")
    with open(nodes_path, "w", encoding="utf-8") as f:
        json.dump(nodes_doc, f, ensure_ascii=False, indent=1)
    with open(segs_path, "w", encoding="utf-8") as f:
        json.dump(segs_doc, f, ensure_ascii=False, indent=1)

    # ── 校验与报告 ────────────────────────────────────────────────────
    seg_sum = sum(s["lengthKm"] for s in segments)
    ring_sum = sum(s["lengthKm"] for s in segments if s["attributes"]["inOfficialRing"])
    bj_sum = sum(s["lengthKm"] for s in segments if not s["attributes"]["inOfficialRing"])
    warnings = []
    if abs(seg_sum - corrected_total_km) / corrected_total_km > 0.005:
        warnings.append(f"分段之和 {seg_sum:.2f} 与修正后总里程 {corrected_total_km:.2f} 偏差 >0.5%")
    for n in node_recs:
        if n["snapOffsetM"] is not None and n["snapOffsetM"] > SNAP_TOL_M:
            warnings.append(f"节点 {n['name']} 吸附偏差 {n['snapOffsetM']}m > {SNAP_TOL_M:.0f}m")
    if abs(ring_sum - OFFICIAL_RING_KM) / OFFICIAL_RING_KM > 0.10:
        warnings.append(
            f"实测水环段 {ring_sum:.2f}km vs 官方河道 {OFFICIAL_RING_KM}km "
            f"偏差 {(ring_sum - OFFICIAL_RING_KM) / OFFICIAL_RING_KM * 100:+.0f}%，超 10% 告警线，需人工复核")

    rep = []
    rep.append("# 陆家嘴水环 GPX 分段报告\n")
    rep.append(f"- 数据源：`{os.path.basename(args.gpx)}`（华为运动健康导出，2026-10-07 骑行，1h52m）")
    rep.append(f"- 轨迹总里程：**{total_km:.2f} km**（{len(pts)} 点，1s 采样）")
    rep.append(f"- 路线：{route_name}")
    rep.append(f"- 口径：官方水环=张家浜+三八河+洋泾港（河道 12.5km，不含滨江）；本数据集按用户指示将整圈作为一条路线，滨江段标记 inOfficialRing=false")
    if total_corr_m:
        corr_seqs = [s["seq"] for s in segments if s["attributes"].get("lengthCorrectionM")]
        corr_ref = "/".join(f"S{q:02d}" for q in corr_seqs)
        rep.append(f"- 绕路扣减：GPS 实测 {total_km:.2f}km − 预估绕路 {-total_corr_m / 1000:.3f}km = **{corrected_total_km:.2f} km**"
                   f"（洋泾港羽山路断头处沿河直连，方法见 {corr_ref} 注记）")
    rep.append(f"- 生成时间：{nodes_doc['generatedAt']}\n")
    rep.append(f"## 节点表（{len(node_recs)}）\n")
    rep.append("| # | 节点 | 类型 | 里程 | 吸附偏差 | 置信度 |")
    rep.append("|---|---|---|---|---|---|")
    for i, n in enumerate(node_recs, 1):
        off = f"{n['snapOffsetM']}m" if n["snapOffsetM"] is not None else "—"
        rep.append(f"| {i} | {n['name']} | {n['type']} | {n['snapKm']:.2f}km | {off} | {n['confidence']} |")
    rep.append(f"\n## 分段表（{len(segments)} 段；公里数=GPS 实测，S5 已扣预估绕路）\n")
    rep.append("| # | 分段 | 公里 | GPS实测 | 用时 | 移动配速 | 水系 | 官方水环 |")
    rep.append("|---|---|---|---|---|---|---|---|")
    for s in segments:
        dur = f"{s['durationSec'] // 60}m{s['durationSec'] % 60:02d}s" if s["durationSec"] else "—"
        pace = f"{s['avgPaceSecPerKm'] // 60}'{s['avgPaceSecPerKm'] % 60:02d}\"/km" if s["avgPaceSecPerKm"] else "—"
        ring = "✓" if s["attributes"]["inOfficialRing"] else "✗（滨江）"
        raw = f"{s['gpsRawKm']:.2f}" if abs(s["gpsRawKm"] - s["lengthKm"]) > 0.0005 else "—"
        rep.append(f"| S{s['seq']} | {s['fromNode'].replace('n_ljz_', '')} → {s['toNode'].replace('n_ljz_', '')} "
                   f"| **{s['lengthKm']:.2f}** | {raw} | {dur} | {pace} | {s['attributes']['waterway']} | {ring} |")
    rep.append(f"\n- 分段之和：**{seg_sum:.2f} km**"
               + (f"（轨迹实测 {total_km:.2f} km，扣预估绕路 {-total_corr_m / 1000:.3f} km）" if total_corr_m
                  else f"（轨迹总计 {total_km:.2f} km，偏差 {abs(seg_sum - total_km):.3f} km）"))
    rep.append(f"- 官方水环段合计：{ring_sum:.2f} km；东岸滨江段合计：{bj_sum:.2f} km")
    if flyers:
        rep.append(f"- 疑似飞点：{len(flyers)} 处 {flyers}")
    if pauses:
        rep.append(f"- 暂停 >30s：{len(pauses)} 处 {pauses}")
    rep.append("\n## 校验结论\n")
    if warnings:
        for w in warnings:
            rep.append(f"- ⚠️ {w}")
    else:
        rep.append("- ✓ 全部校验通过")
    rep.append("\n## 待现场勘校清单\n")
    interp = [n["name"] for n in node_recs if n["confidence"] == "interpolated"]
    rep.append(f"1. {len(interp)} 个 interpolated 节点的精确位置（{'/'.join(interp)}）")
    rep.append("2. **滨江段北端起点（黄浦江·洋泾港口，10.0km 处）的实地确认**——当前由轨迹形态过渡点+官方总长交叉验证推定")
    rep.append(f"3. 水环段实测 {ring_sum:.2f}km vs 官方河道 {OFFICIAL_RING_KM}km 的差异归因（沿岸步道绕行/桥下贯通/轨迹绕路）")
    rep.append("")
    # 绕路扣减项动态列出（不硬编码段号）
    node_name = {n[0]: n[1] for n in NODES}
    corr_items = [f"S{s['seq']:02d} {node_name[s['fromNode']]}→{node_name[s['toNode']]} 的 "
                  f"{-s['attributes']['lengthCorrectionM']}m 绕路扣减为预估"
                  "（OSM 河心线投影法），待实地步校验证"
                  for s in segments if s["attributes"].get("lengthCorrectionM")]
    for i, item in enumerate(corr_items, 4):
        rep.append(f"{i}. {item}")
    rep.append(f"{4 + len(corr_items)}. 段属性补充：路面/树荫/灯光/厕所/补给/过街点")
    rep.append("")
    rep_path = os.path.join(args.out_dir, "segmentation_report.md")
    with open(rep_path, "w", encoding="utf-8") as f:
        f.write("\n".join(rep))

    print(f"\n节点吸附：")
    for i, n in enumerate(node_recs, 1):
        off = f"{n['snapOffsetM']}m" if n["snapOffsetM"] is not None else "插值"
        print(f"  {i:2d}. {n['snapKm']:6.2f}km  {n['name']:16s} [{n['confidence']}] {off}")
    corr_hdr = "，".join(f"S{s['seq']:02d} 含绕路扣减" for s in segments
                        if s["attributes"].get("lengthCorrectionM"))
    print(f"\n分段（实测公里{('，' + corr_hdr) if corr_hdr else ''}）：")
    for s in segments:
        corr = f"（GPS {s['gpsRawKm']:.2f}，扣{-s['attributes']['lengthCorrectionM']}m）" \
            if s["attributes"].get("lengthCorrectionM") else ""
        print(f"  S{s['seq']:02d} {s['lengthKm']:5.2f}km  {s['attributes']['waterway']}"
              f"{'' if s['attributes']['inOfficialRing'] else '（滨江）'}{corr}")
    print(f"\n分段之和 {seg_sum:.2f}km / 轨迹实测 {total_km:.2f}km"
          + (f"（扣预估绕路 {-total_corr_m / 1000:.3f}km）" if total_corr_m else ""))
    print(f"水环段 {ring_sum:.2f}km（官方 12.5km）+ 滨江段 {bj_sum:.2f}km")
    if warnings:
        print("\n校验告警：")
        for w in warnings:
            print(f"  ⚠️ {w}")
    else:
        print("\n✓ 校验全部通过")
    print(f"\n已写出: {nodes_path}\n        {segs_path}\n        {rep_path}")


if __name__ == "__main__":
    main()
