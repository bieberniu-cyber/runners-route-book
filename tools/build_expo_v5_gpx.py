#!/usr/bin/env python3
"""build_expo_v5_gpx.py — 世博水环 v5 GPX 组装（官方六河链重建）

用户 2026-10-17 反馈：v4 内陆链走橙河 w42967254 + 三林北港 w42967272（非官方六河），
完全缺失北界河、人民江、陈春港。v5 按官方六河链重建内陆半环：

  白莲泾（4.89+2.37+1.17）→ 大寨河（3.02）→ 北界河（~1.5，OSM未采待勘校）
  → 人民江（0.71）→ 陈春港（0.61）→ 三林塘港（4.85）→ 小黄浦江南段（3.75）

官方依据（2026-10-18 全部核实）：
  ① 浦环〔2025〕108号（二期批复）：六河顺序「白莲泾、大寨河、北界河、人民江、
     三林塘港、小黄浦」，22.3km；大寨河段(高青路-锦绣路)约3.6km
     → 反推北界河 = 3.6 − 大寨河(高青路→南端)2.024 = 1.576km（直线S→锦绣路顶点1274m，
     曲折率124%合理；若接人民江东端则836m直线/189%曲折率不合常理）
  ② 浦环〔2025〕13号（一期批复）p3：区段三「林塘港及人民江段（云台路——锦绣路）」
     → 人民江段东界=锦绣路（人民江在锦绣路的穿越点即其北顶点 31.15626,121.54194）
  ③ 康桥镇地块文：人民江(陈春港-锦绣路)、陈春港(三林塘港-人民江)
     → 人民江官方范围=陈春港→锦绣路（即 OSM w399460636 西臂，东臂 w399460637 非官方段）
  ④ 浦生态基建〔2026〕19号（北界河河道建设工程）：西起康意路、东至现状北界河，
     开挖疏拓231m；北界河水中桥2处位于康安路两侧；水生态区「北界河(康意路以东)」
     → 北界河穿康安路、经康意路（2026 工程西端），Z 字形
  ⑤ 二期批复水中桥表：北界河 2 处（康安路两侧）

北界河几何：OSM 未采（规划支级河道，卫星图无现状连续水道），按官方锚点重建 Z 形
通道（待勘校）：大寨河S → 康安路(水中桥) → 康意路 → Z 两折 → 人民江·锦绣路口。

人民江遍历方向：锦绣路顶点 → 陈春港口（西臂 w399460636 反），东臂不走。
陈春港：O S M 无名水面 w1118380541 东条中心线（= OSM 陈村港 w219367323 北段，
颈部→锦绣路口），官方名陈春港。

几何源：data/raw/expo_ways.json（大寨河/人民江/三林塘港/小黄浦/白莲泾链）
       + data/raw/pudong_waterways_all.json / sanlin_ways.json / qiantan_ways.json（白莲泾链/小黄浦）
       + data/raw/chunchungang_centerline.json（陈春港水面东条中心线）
       + miniprogram/data/route-dongan_greenway.js（滨江段，WGS-84 原始坐标）
"""
import json
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def pt(p):
    return (p["lat"], p["lon"]) if isinstance(p, dict) else (p[0], p[1])


def hav(a, b):
    R = 6371000.0
    la1, lo1, la2, lo2 = map(math.radians, [a[0], a[1], b[0], b[1]])
    h = (math.sin((la2 - la1) / 2) ** 2
         + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2)
    return 2 * R * math.asin(math.sqrt(h))


ways = {}
for rel in ["data/raw/pudong_waterways_all.json", "data/raw/expo_ways.json",
            "data/raw/sanlin_ways.json", "data/raw/qiantan_ways.json"]:
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p):
        continue
    d = json.load(open(p, encoding="utf-8"))
    for e in d.get("elements", []):
        g = [pt(x) for x in e.get("geometry", [])]
        if len(g) >= 2:
            ways.setdefault(e["id"], g)

# 东岸绿道滨江段
_dg = open(os.path.join(ROOT, "miniprogram/data/route-dongan_greenway.js"), encoding="utf-8").read()
DG = json.loads(_dg[_dg.index("=") + 1:].strip().rstrip(";"))
dg_seg = {s["_id"]: [(c[1], c[0]) for c in s["geometry"]["coordinates"]] for s in DG["segments"]}

# 陈春港水面东条中心线（w1118380541 多边形经度切片均值提取）
cl = json.load(open(os.path.join(ROOT, "data/raw/chunchungang_centerline.json"), encoding="utf-8"))
cl = [tuple(p) for p in cl]


def sub(wid, i0, i1, reverse=False):
    g = ways[wid][i0:i1 + 1]
    return list(reversed(g)) if reverse else g


def dg_rev(seg_id):
    return list(reversed(dg_seg[seg_id]))


def dg_sub_rev(seg_id, i0, i1):
    return list(reversed(dg_seg[seg_id][i0:i1 + 1]))


def cat(*segs):
    out = []
    for g in segs:
        out.extend(g if not out else g[1:])
    return out


def insert_pt(pts, p):
    """把点 p 插入轨迹最近段（用于道路穿越点等 OSM way 稀疏处）"""
    best_i, best_d = None, 1e18
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L2 = dx * dx + dy * dy
        if L2 == 0:
            t = 0.0
        else:
            t = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / L2))
        q = (a[0] + t * dx, a[1] + t * dy)
        d = hav(p, q)
        if d < best_d:
            best_d, best_i = d, i
    if best_i is None or best_d < 1.0:
        return list(pts)
    return pts[:best_i + 1] + [p] + pts[best_i + 1:]


parts = []
# ① 上岸过渡：滨江步道 s15[10] -> 白莲泾入江口岸上点（w42967047[70]）
parts.append(("上岸过渡", [(31.19837, 121.49713), (31.19653, 121.49738)]))
# ②③ 白莲泾干流（w42967047[0:70] 反两段）：入江口 -> 东北口（接支河）
parts.append(("白莲泾·下段", sub(42967047, 35, 70, reverse=True)))
parts.append(("白莲泾·上段", sub(42967047, 0, 35, reverse=True)))
# ④⑤ 白莲泾支河（w995446938 反两段，OSM 无名）：东北口 -> 西南河网口
parts.append(("白莲泾支河·下", sub(995446938, 31, 43, reverse=True)))
parts.append(("白莲泾支河·上", sub(995446938, 0, 31, reverse=True)))
# ⑥ 白莲泾东北段（w42967124 反，OSM 无名）：西南河网口 -> 大寨河北端
#    官方白莲泾段(锦绣路-陈春路)主体（v4 误标"无名河·大寨河疑域"，实为白莲泾上游）
parts.append(("白莲泾·东北段(w42967124)", sub(42967124, 0, 12, reverse=True)))
# ⑦⑧ 大寨河（w42967153 反两段）：北端 -> 华夏西路 -> 南端
#    v4 误标"小黄浦干流"，实为大寨河（官方大寨河段 陈春路-高青路/高青路-锦绣路）
#    华夏西路穿越点 (31.16465,121.55060) 处 OSM way 稀疏（idx2→idx3 段长 200m），插入轨迹
HXR = (31.16465, 121.55060)
parts.append(("大寨河·上段", insert_pt(sub(42967153, 2, 19, reverse=True), HXR)))
parts.append(("大寨河·下段", sub(42967153, 0, 2, reverse=True)))
# ⑨⑩⑪ 北界河（待勘校，OSM 未采的规划支级河道）：大寨河S -> 康安路(水中桥)
#     -> 康意路(2026河道建设工程西端) -> Z 两折 -> 人民江·锦绣路口
#     官方锚点：水中桥康安路两侧 / 水生态康意路以东 / 长度约1.58km（二期大寨河段反推）
_corr = json.load(open(os.path.join(ROOT, "data/raw/beijie_kanghua_corridor.json"), encoding="utf-8"))
_corr = [tuple(p) for p in _corr]
KANG_AN = (31.15109, 121.55210)      # 康花路×康安路（水中桥）
KANG_YI = (31.15057, 121.54935)      # 康花路×康意路（2026 工程西端）
def _replace_nearest(pts, p):
    i = min(range(len(pts)), key=lambda k: hav(pts[k], p))
    pts[i] = p
    return i
_iA = _replace_nearest(_corr, KANG_AN)
_iY = _replace_nearest(_corr, KANG_YI)
parts.append(("北界河·大寨河-康安路(待勘校)", _corr[:_iA + 1]))
parts.append(("北界河·康安路-康意路(待勘校)", _corr[_iA:_iY + 1]))
parts.append(("北界河·康意路-人民江(待勘校)", _corr[_iY:]))
# 人民江东臂（w399460637 反，OSM 无名 drain）：东端 -> 三岔口(shared)
parts.append(("人民江·东臂(东端-锦绣路)", sub(399460637, 0, 2, reverse=True)))
# 人民江西臂（w399460636 反，OSM 有名）：三岔口 -> 锦绣路顶点 -> 陈春港口
parts.append(("人民江·西臂(锦绣路-陈春港)", sub(399460636, 0, 2, reverse=True)))
# ⑬ 陈春港（水面东条中心线 cl[34:59] 反）：锦绣路口 -> 三林塘港颈部
#    = OSM 陈村港 w219367323 北段（颈→锦绣路口），官方名陈春港(三林塘港-人民江)
parts.append(("陈春港(水面东条)", list(reversed(cl[34:]))))
# ⑭ 三林塘港·颈-中段（w141889594[8:17]）：颈部(idx8) -> 中段(idx17)
parts.append(("三林塘港·颈-中段", sub(141889594, 8, 17)))
# ⑮ 三林塘港南段（w42967346 正）：中段 -> 南口
parts.append(("三林塘港·南段", sub(42967346, 0, 68)))
# ⑯ 陆上缺口2：三林塘港南口 -> 小黄浦江南段起点（待勘校）
parts.append(("陆上缺口2(待勘校)", [(31.1357096, 121.4894672), (31.1339133, 121.477871)]))
# ⑰ 小黄浦江南段（w831205508 正，OSM 有名）：三林起点 -> 黄浦江口（前滩滨江）
parts.append(("小黄浦·黄浦江段", sub(831205508, 0, 56)))
# ⑱ 陆上缺口3：小黄浦口 -> 前滩滨江步道（东岸 S22[12]）（待勘校）
parts.append(("陆上缺口3(待勘校)", [(31.1597616, 121.4638426), (31.15916, 121.46779)]))
# ⑲ 黄浦江滨江（与东岸绿道共用）：前滩 -> 白莲泾公园
parts.append(("黄浦江滨江(共用)", cat(
    dg_sub_rev("n_dg_s22", 0, 12), dg_rev("n_dg_s21"), dg_rev("n_dg_s20"), dg_rev("n_dg_s19"),
    dg_rev("n_dg_s18"), dg_rev("n_dg_s17"), dg_rev("n_dg_s16"),
    dg_sub_rev("n_dg_s15", 10, 12),
)))
# ⑳ 闭环：s15[10] 即轨迹首点
parts.append(("闭环", "CLOSE"))


# ── 拼接 + 去重 ─────────────────────────────────────────────────────────
ring = []
for name, g in parts:
    if g == "CLOSE":
        if ring:
            ring.append(ring[0])
        continue
    if not g:
        continue
    if ring and hav(ring[-1], g[0]) < 1.0:
        g = g[1:]
    if not g:
        continue
    ring.extend(g)


def despur(pts):
    out = list(pts)
    changed = True
    while changed and len(out) > 3:
        changed = False
        for i in range(1, len(out) - 1):
            if hav(out[i - 1], out[i + 1]) < 80.0 and \
               hav(out[i - 1], out[i]) + hav(out[i], out[i + 1]) > 150.0:
                del out[i]
                changed = True
                break
    return out


ring = despur(ring)

total = sum(hav(ring[i], ring[i + 1]) for i in range(len(ring) - 1))
print(f"环点 {len(ring)}，总里程 {total/1000:.2f} km")
real = [(n, g) for n, g in parts if g != "CLOSE"]
cum = 0.0
for name, g in parts:
    if g == "CLOSE":
        continue
    L = sum(hav(g[i], g[i + 1]) for i in range(len(g) - 1))
    cum += L
    print(f"  {name:26s} {len(g):3d} pts {L/1000:6.3f} km   cum {cum/1000:6.3f} km")
print()
for i in range(1, len(real)):
    a = real[i - 1][1][-1]
    b = real[i][1][0]
    d = hav(a, b)
    flag = "  <- 过渡缺口" if d > 150 else ""
    print(f"  接缝 {real[i-1][0]} -> {real[i][0]}: {d:.0f}m{flag}")
print(f"  闭环接缝 {real[-1][0]} -> 首点: {hav(real[-1][1][-1], ring[-1]):.0f}m")

# 六河链长度核对（官方 22.3km）
inland = sum(hav(g[i], g[i + 1]) for name, g in real
             if not name.startswith(("上岸", "陆上缺口", "黄浦江滨江"))
             for i in range(len(g) - 1))
print(f"\n六河链合计（白莲泾+大寨河+北界河+人民江+陈春港+三林塘港+小黄浦）: {inland/1000:.2f} km"
      f"（官方 22.3km）")

out_path = os.path.join(ROOT, "data/raw/expo_ring_v5.gpx")
with open(out_path, "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
    f.write('<gpx version="1.1" creator="roadbook-expo-v5">\n')
    f.write("  <trk><name>世博水环 v5（官方六河链 · 白莲泾-大寨河-北界河-人民江-陈春港-三林塘港-小黄浦）</name><trkseg>\n")
    for la, lo in ring:
        f.write(f'    <trkpt lat="{la:.6f}" lon="{lo:.6f}"></trkpt>\n')
    f.write("  </trkseg></trk>\n</gpx>\n")
print(f"\n输出: {out_path}")
