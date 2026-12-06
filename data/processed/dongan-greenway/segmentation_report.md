# 东岸绿道（浦东滨江 · 杨浦大桥→闵行区界） 分段报告

- 数据源：`dongan_greenway_design.gpx`（OSM 东岸绿道 way 缝合（dongan_stitched_clean.json，北段 54 way + 南段 28 way））
- 轨迹总里程：**25.41 km**（1166 点）
- 路线：东岸绿道（浦东滨江 · 杨浦大桥→闵行区界）（线性）
- 官方口径：24.0km——官方口径：2017 年底杨浦大桥→徐浦大桥 22km 贯通（经典段）；2023-06 南延伸 2km（徐浦大桥→闵行区界）后总贯通约 24km。本路线 OSM 步道口径 25.41km（2026-10-15 清除 6 处 <200m 假往返支路，原 25.93km）；经典段（→徐浦大桥）OSM 口径约 23.3km。2026-10-14 校准：北段（民生路渡口→杨家渡渡口 7.06km）与路线1 GPS 实测对比 +3.9%（差异正负混杂、不集中于轮渡站，'渡口绕行致差'假说不成立，系步道曲折度差异）；与官方 22km 的 1.8km 差待南段实跑校准
- authoring：东岸绿道 authoring v2（2026-10-17 事故恢复重建）：config 从 processed 数据反推（节点 anchor=吸附后坐标，二次吸附幂等；段含 geometryOverride 与 processed 几何一致）。原 v1 authoring：OSM way 缝合（北段 54 way + 南段 28 way，按 id 去重 76 条，stitch_dongan.py 贪心缝合+尖刺去除，data/raw/dongan_stitched_clean.json 1166 点 25.41km）。本次恢复同时删除 seq29 占位段（筠溪滨江绿地→闵行区界，长度 0km 仅 1 坐标点，导致小程序 map polyline 渲染报错）。
- 生成时间：2026-12-04T12:18:25

## 节点表（29）

| # | 节点 | 类型 | 里程 | 吸附偏差 | 置信度 |
|---|---|---|---|---|---|
| 1 | 杨浦大桥（起点） | bridge | 0.00km | 4.9m | verified |
| 2 | 民生路渡口 | ferry | 1.42km | 0.0m | verified |
| 3 | 源深路 | entrance | 2.44km | 0.0m | verified |
| 4 | 其昌栈渡口 | ferry | 3.28km | 0.1m | verified |
| 5 | 泰同栈渡口 | ferry | 4.76km | 8.6m | verified |
| 6 | 东方明珠·陆家嘴弯顶 | landmark | 6.03km | 9.3m | verified |
| 7 | 陆家嘴西路 | entrance | 6.39km | 0.0m | verified |
| 8 | 花园石桥路 | entrance | 6.88km | 0.0m | verified |
| 9 | 东昌路渡口 | ferry | 7.27km | 0.0m | verified |
| 10 | 浦明路 | entrance | 7.72km | 0.0m | verified |
| 11 | 杨家渡渡口 | ferry | 8.15km | 0.1m | verified |
| 12 | 浦电路 | entrance | 9.00km | 0.0m | verified |
| 13 | 塘桥渡口 | ferry | 9.48km | 0.0m | verified |
| 14 | 南浦大桥 | bridge | 10.64km | 0.1m | verified |
| 15 | 南码头渡口 | ferry | 10.95km | 0.0m | verified |
| 16 | 白莲泾公园 | park | 12.13km | — | approx |
| 17 | 高科西路 | entrance | 12.76km | 0.0m | verified |
| 18 | 卢浦大桥 | bridge | 13.71km | 13.3m | verified |
| 19 | 上海世博公园 | park | 14.53km | 0.1m | verified |
| 20 | 后滩滨江绿地 | park | 15.74km | 0.1m | verified |
| 21 | 耀龙路 | entrance | 16.69km | 0.0m | verified |
| 22 | 耀华滨江绿地 | park | 17.69km | — | approx |
| 23 | 前滩友城公园 | park | 19.39km | — | approx |
| 24 | 前滩休闲公园 | park | 19.89km | 10.8m | verified |
| 25 | 前滩大道 | entrance | 20.61km | 0.1m | verified |
| 26 | 鳗鲡嘴滨江绿地 | park | 21.71km | — | approx |
| 27 | 三林滨江绿地 | park | 23.10km | — | approx |
| 28 | 徐浦大桥（经典段终点） | bridge | 23.34km | 0.0m | verified |
| 29 | 筠溪滨江绿地 | park | 25.41km | — | approx |

## 分段表（28 段；公里数=design_v2_osm）

| # | 分段 | 公里 | 用水系 | 官方段 |
|---|---|---|---|---|
| S1 | n_dg_yangpubridge → n_dg_minsheng | **1.41** | 黄浦江 | ✓ |
| S2 | n_dg_minsheng → n_dg_yuanshenlu | **1.01** | 黄浦江 | ✓ |
| S3 | n_dg_yuanshenlu → n_dg_qichangzhan | **0.84** | 黄浦江 | ✓ |
| S4 | n_dg_qichangzhan → n_dg_taitongzhan | **1.44** | 黄浦江 | ✓ |
| S5 | n_dg_taitongzhan → n_dg_lujiazui_bend | **1.26** | 黄浦江 | ✓ |
| S6 | n_dg_lujiazui_bend → n_dg_lujiazuixilu | **0.35** | 黄浦江 | ✓ |
| S7 | n_dg_lujiazuixilu → n_dg_huayuanshiqiao | **0.49** | 黄浦江 | ✓ |
| S8 | n_dg_huayuanshiqiao → n_dg_dongchanglu | **0.39** | 黄浦江 | ✓ |
| S9 | n_dg_dongchanglu → n_dg_puminglu | **0.45** | 黄浦江 | ✓ |
| S10 | n_dg_puminglu → n_dg_yangjiadu | **0.42** | 黄浦江 | ✓ |
| S11 | n_dg_yangjiadu → n_dg_pudianlu | **0.85** | 黄浦江 | ✓ |
| S12 | n_dg_pudianlu → n_dg_tangqiao | **0.48** | 黄浦江 | ✓ |
| S13 | n_dg_tangqiao → n_dg_nanpubridge | **1.15** | 黄浦江 | ✓ |
| S14 | n_dg_nanpubridge → n_dg_nanmatou | **0.30** | 黄浦江 | ✓ |
| S15 | n_dg_nanmatou → n_dg_bailianjing | **1.17** | 黄浦江 | ✓ |
| S16 | n_dg_bailianjing → n_dg_gaokexilu | **0.62** | 黄浦江 | ✓ |
| S17 | n_dg_gaokexilu → n_dg_lupubridge | **0.92** | 黄浦江 | ✓ |
| S18 | n_dg_lupubridge → n_dg_expo_park | **0.82** | 黄浦江 | ✓ |
| S19 | n_dg_expo_park → n_dg_houtan | **1.20** | 黄浦江 | ✓ |
| S20 | n_dg_houtan → n_dg_yaolonglu | **0.94** | 黄浦江 | ✓ |
| S21 | n_dg_yaolonglu → n_dg_yaohua | **0.99** | 黄浦江 | ✓ |
| S22 | n_dg_yaohua → n_dg_qiantan_friend | **1.68** | 黄浦江 | ✓ |
| S23 | n_dg_qiantan_friend → n_dg_qiantan_leisure | **0.50** | 黄浦江 | ✓ |
| S24 | n_dg_qiantan_leisure → n_dg_qiantandadao | **0.72** | 黄浦江 | ✓ |
| S25 | n_dg_qiantandadao → n_dg_manliyi | **1.07** | 黄浦江 | ✓ |
| S26 | n_dg_manliyi → n_dg_sanlin | **1.38** | 黄浦江 | ✓ |
| S27 | n_dg_sanlin → n_dg_xupubridge | **0.24** | 黄浦江 | ✓ |
| S28 | n_dg_xupubridge → n_dg_junxi | **2.05** | 黄浦江 | ✓ |

- 分段之和：**25.14 km**（轨迹总计 25.41 km）

## 校验结论

- ⚠️ 分段之和 25.14 与总里程 25.41 偏差 >0.5%
