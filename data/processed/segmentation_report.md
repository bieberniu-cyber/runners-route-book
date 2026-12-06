# 陆家嘴水环 GPX 分段报告

- 数据源：`20261007_ljz_ride_21km.gpx`（华为运动健康导出，2026-10-07 骑行，1h52m）
- 轨迹总里程：**21.40 km**（6255 点，1s 采样）
- 路线：陆家嘴水环（环线 20.9km · 含东岸滨江衔接段）
- 口径：官方水环=张家浜+三八河+洋泾港（河道 12.5km，不含滨江）；本数据集按用户指示将整圈作为一条路线，滨江段标记 inOfficialRing=false
- 绕路扣减：GPS 实测 21.40km − 预估绕路 0.463km = **20.94 km**（洋泾港羽山路断头处沿河直连，方法见 S11 注记）
- 生成时间：2026-10-14T15:08:52

## 节点表（28）

| # | 节点 | 类型 | 里程 | 吸附偏差 | 置信度 |
|---|---|---|---|---|---|
| 1 | 世纪公园·二号门（起点） | park_gate | 0.00km | 5.0m | anchor |
| 2 | 芳甸路·张家浜 | crossing | 0.96km | 1.6m | anchor |
| 3 | 柳衫路 | crossing | 2.02km | 1.6m | anchor |
| 4 | 罗山路·张家浜 | crossing | 2.44km | 0.4m | anchor |
| 5 | 水舞桥（洋泾港×张家浜） | bridge | 2.69km | 3.1m | anchor |
| 6 | 锦绣东路·三八河 | bridge | 3.05km | 26.5m | anchor |
| 7 | 罗山路·三八河 | crossing | 4.01km | 1.5m | anchor |
| 8 | 三八河中段 | junction | 4.30km | — | interpolated |
| 9 | 杨高中路（洋泾港起点） | bridge | 4.93km | 25.4m | anchor |
| 10 | 灵山路·洋泾港 | bridge | 5.33km | 20.5m | anchor |
| 11 | 羽山路·洋泾港 | bridge | 5.79km | 0.3m | anchor |
| 12 | 张杨路·洋泾港桥 | bridge | 6.72km | 23.1m | anchor |
| 13 | 博山路·洋泾港 | bridge | 7.08km | 27.3m | anchor |
| 14 | 浦东大道·洋泾港 | crossing | 7.84km | 2.0m | anchor |
| 15 | 昌邑路·洋泾港 | bridge | 8.11km | 23.3m | anchor |
| 16 | 民生路渡口 | ferry | 9.12km | 75.2m | anchor |
| 17 | 黄浦江·洋泾港口 | entrance | 10.01km | 2.5m | anchor |
| 18 | 陆家嘴滨江北段 | landmark | 12.00km | — | interpolated |
| 19 | 东方明珠·陆家嘴弯顶 | landmark | 13.68km | 2.2m | anchor |
| 20 | 东昌滨江中段 | landmark | 15.70km | — | interpolated |
| 21 | 浦明路（黄浦滨江） | crossing | 17.27km | 0.4m | anchor |
| 22 | 黄浦江·张家浜口 | entrance | 17.68km | 1.7m | anchor |
| 23 | 南泉路·张家浜 | crossing | 18.20km | 0.3m | anchor |
| 24 | 东方路·张家浜 | crossing | 18.99km | 0.4m | anchor |
| 25 | 竹林路 | crossing | 19.44km | 1.4m | anchor |
| 26 | 锦绣坊（锦延路） | landmark | 19.84km | 59.3m | anchor |
| 27 | 上海科技馆·秘境花园 | landmark | 20.28km | 197.0m | anchor |
| 28 | 锦绣路·张家浜 | crossing | 20.53km | 0.4m | anchor |

## 分段表（28 段；公里数=GPS 实测，S5 已扣预估绕路）

| # | 分段 | 公里 | GPS实测 | 用时 | 移动配速 | 水系 | 官方水环 |
|---|---|---|---|---|---|---|---|
| S1 | centurypark2 → fangdianlu | **0.96** | — | 3m30s | 3'39"/km | 张家浜 | ✓ |
| S2 | fangdianlu → liushanlu | **1.06** | — | 4m41s | 4'25"/km | 张家浜 | ✓ |
| S3 | liushanlu → luoshanlu_zjb | **0.42** | — | 1m42s | 4'04"/km | 张家浜 | ✓ |
| S4 | luoshanlu_zjb → shuiwuqiao | **0.26** | — | 1m23s | 5'20"/km | 张家浜 | ✓ |
| S5 | shuiwuqiao → jinxiudonglu | **0.35** | — | 1m21s | 3'49"/km | 三八河 | ✓ |
| S6 | jinxiudonglu → luoshanlu_sba | **0.96** | — | 3m40s | 3'48"/km | 三八河 | ✓ |
| S7 | luoshanlu_sba → sanbahe_mid | **0.29** | — | 1m07s | 3'54"/km | 三八河 | ✓ |
| S8 | sanbahe_mid → yanggaozhonglu | **0.62** | — | 2m31s | 4'02"/km | 三八河 | ✓ |
| S9 | yanggaozhonglu → lingshanlu | **0.41** | — | 1m43s | 4'13"/km | 洋泾港 | ✓ |
| S10 | lingshanlu → yushanlu | **0.46** | — | 2m37s | 5'45"/km | 洋泾港 | ✓ |
| S11 | yushanlu → zhangyanglu | **0.47** | 0.93 | 6m44s | 12'06"/km | 洋泾港 | ✓ |
| S12 | zhangyanglu → boshanlu | **0.37** | — | 1m51s | 5'03"/km | 洋泾港 | ✓ |
| S13 | boshanlu → pudongdadao | **0.76** | — | 4m32s | 6'00"/km | 洋泾港 | ✓ |
| S14 | pudongdadao → changyilu | **0.27** | — | 0m57s | 3'32"/km | 洋泾港 | ✓ |
| S15 | changyilu → minsheng_ferry | **1.02** | — | 5m47s | 5'42"/km | 洋泾港→东岸滨江 | ✓ |
| S16 | minsheng_ferry → yangjing_port | **0.88** | — | 5m07s | 5'49"/km | 东岸滨江 | ✗（滨江） |
| S17 | yangjing_port → binjiang_north | **2.00** | — | 8m14s | 4'08"/km | 东岸滨江 | ✗（滨江） |
| S18 | binjiang_north → lujiazui_bend | **1.68** | — | 7m01s | 4'11"/km | 东岸滨江 | ✗（滨江） |
| S19 | lujiazui_bend → dongchang_binjiang | **2.02** | — | 9m59s | 4'56"/km | 东岸滨江 | ✗（滨江） |
| S20 | dongchang_binjiang → puminglu | **1.56** | — | 15m02s | 5'50"/km | 东岸滨江 | ✗（滨江） |
| S21 | puminglu → zhangjiabang_port | **0.41** | — | 2m06s | 5'06"/km | 东岸滨江 | ✗（滨江） |
| S22 | zhangjiabang_port → nanquanlu | **0.53** | — | 3m18s | 6'16"/km | 张家浜 | ✓ |
| S23 | nanquanlu → dongfanglu | **0.78** | — | 4m45s | 6'04"/km | 张家浜 | ✓ |
| S24 | dongfanglu → zhulinlu | **0.45** | — | 3m13s | 7'10"/km | 张家浜 | ✓ |
| S25 | zhulinlu → jinxiufang | **0.41** | — | 2m06s | 5'10"/km | 张家浜 | ✓ |
| S26 | jinxiufang → kejiguan | **0.44** | — | 2m15s | 5'08"/km | 张家浜 | ✓ |
| S27 | kejiguan → jinxiulu | **0.25** | — | 1m06s | 4'23"/km | 张家浜 | ✓ |
| S28 | jinxiulu → centurypark2 | **0.87** | — | 3m59s | 4'35"/km | 张家浜 | ✓ |

- 分段之和：**20.94 km**（轨迹实测 21.40 km，扣预估绕路 0.463 km）
- 官方水环段合计：12.39 km；东岸滨江段合计：8.55 km
- 疑似飞点：1 处 [{'idx': 2, 'km': 0.04, 'meters': 22}]
- 暂停 >30s：3 处 [{'idx': 1459, 'km': 5.8, 'seconds': 66}, {'idx': 4431, 'km': 15.8, 'seconds': 313}, {'idx': 4921, 'km': 17.26, 'seconds': 42}]

## 校验结论

- ⚠️ 节点 上海科技馆·秘境花园 吸附偏差 197.0m > 150m

## 待现场勘校清单

1. 3 个 interpolated 节点的精确位置（三八河中段/陆家嘴滨江北段/东昌滨江中段）
2. **滨江段北端起点（黄浦江·洋泾港口，10.0km 处）的实地确认**——当前由轨迹形态过渡点+官方总长交叉验证推定
3. 水环段实测 12.39km vs 官方河道 12.5km 的差异归因（沿岸步道绕行/桥下贯通/轨迹绕路）

4. S11 羽山路·洋泾港→张杨路·洋泾港桥 的 463m 绕路扣减为预估（OSM 河心线投影法），待实地步校验证
5. 段属性补充：路面/树荫/灯光/厕所/补给/过街点
