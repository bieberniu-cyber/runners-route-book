// 本文件由 tools/export_miniprogram_data.py 自动生成，请勿手改
// 数据源：data/processed/dongan-greenway/nodes.json + data/processed/dongan-greenway/segments.json + data/pois/dongan_greenway.json
// 与云数据库导入数据保持同构：coordinates 为 [[lon, lat], ...]（GeoJSON 顺序）

module.exports = {
 "route": {
  "_id": "r_dongan_greenway",
  "routeId": "dongan_greenway",
  "name": "东岸绿道（浦东滨江 · 杨浦大桥→闵行区界）",
  "routeType": "riverside",
  "totalKm": 25.14,
  "segCount": 28,
  "isLoop": false,
  "officialLengthKm": 24.0,
  "officialLengthNote": "官方口径：2017 年底杨浦大桥→徐浦大桥 22km 贯通（经典段）；2023-06 南延伸 2km（徐浦大桥→闵行区界）后总贯通约 24km。本路线 OSM 步道口径 25.41km（2026-10-15 清除 6 处 <200m 假往返支路，原 25.93km）；经典段（→徐浦大桥）OSM 口径约 23.3km。2026-10-14 校准：北段（民生路渡口→杨家渡渡口 7.06km）与路线1 GPS 实测对比 +3.9%（差异正负混杂、不集中于轮渡站，'渡口绕行致差'假说不成立，系步道曲折度差异）；与官方 22km 的 1.8km 差待南段实跑校准",
  "officialRingKm": null,
  "ringKm": 25.14,
  "binjiangKm": 0,
  "detourCorrectionKm": 0.0,
  "startNodeName": "杨浦大桥（起点）",
  "source": {
   "gpx": "dongan_greenway_design.gpx",
   "trackTotalKm": 25.41,
   "method": "anchor-snap + interpolated-placeholder",
   "authoring": "东岸绿道 authoring v2（2026-10-17 事故恢复重建）：config 从 processed 数据反推（节点 anchor=吸附后坐标，二次吸附幂等；段含 geometryOverride 与 processed 几何一致）。原 v1 authoring：OSM way 缝合（北段 54 way + 南段 28 way，按 id 去重 76 条，stitch_dongan.py 贪心缝合+尖刺去除，data/raw/dongan_stitched_clean.json 1166 点 25.41km）。本次恢复同时删除 seq29 占位段（筠溪滨江绿地→闵行区界，长度 0km 仅 1 坐标点，导致小程序 map polyline 渲染报错）。"
  },
  "generatedAt": "2026-12-04T12:18:25",
  "status": "open",
  "version": 1
 },
 "nodes": [
  {
   "_id": "n_dg_yangpubridge",
   "name": "杨浦大桥（起点）",
   "type": "bridge",
   "location": {
    "lat": 31.2557,
    "lon": 121.5446
   },
   "snapKm": 0.0,
   "snapOffsetM": 4.9,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "官方路线北起点（2017 年底贯通的 22km 核心段自杨浦大桥起）。步道起点=歇浦路渡口畔，OSM 东岸绿道 way 链北端",
   "access": {
    "score": 2,
    "note": "杨浦大桥（起点；桥西 12 号线爱国路站方向，待勘校）"
   }
  },
  {
   "_id": "n_dg_minsheng",
   "name": "民生路渡口",
   "type": "ferry",
   "location": {
    "lat": 31.249369,
    "lon": 121.533318
   },
   "snapKm": 1.417,
   "snapOffsetM": 0.0,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "黄浦江民生路渡口（OSM ferry_terminal）；民丹线轮渡。与陆家嘴水环路线的「民生路渡口」节点同址（两路线交汇点）；锚点已改抬至步道穿越点（原 OSM POI 坐标 (31.24980,121.53310) 在内陆侧、距步道 52m，为真实退界，2026-10-14 校准）",
   "access": {
    "score": 1,
    "note": "民生路渡口（轮渡）"
   }
  },
  {
   "_id": "n_dg_yuanshenlu",
   "name": "源深路",
   "type": "entrance",
   "location": {
    "lat": 31.246448,
    "lon": 121.523524
   },
   "snapKm": 2.435,
   "snapOffsetM": 0.0,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "源深路滨江端接入口（民生艺术码头南侧）；沿源深路向西北约 882m 即 14 号线源深路站，为北段主要地铁接入口；位置=轨迹最近点（距源深路道路 190m，OSM 2026-10-15）",
   "access": {
    "score": 3,
    "note": "14 号线源深路站（沿源深路约 880m，腾讯 POI 2026-10-15）"
   }
  },
  {
   "_id": "n_dg_qichangzhan",
   "name": "其昌栈渡口",
   "type": "ferry",
   "location": {
    "lat": 31.246627,
    "lon": 121.514988
   },
   "snapKm": 3.279,
   "snapOffsetM": 0.1,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "其昌栈轮渡站 + 其昌栈桥（2017 年底建成，主桥 340m，三道抬升跨越渡口与东方路隧道）；二层「浦江之镜」城市客厅；锚点已改抬至步道穿越点（原 OSM POI 坐标 (31.24690,121.51500) 在内陆侧、距步道 30m，为真实退界，2026-10-14 校准）",
   "access": {
    "score": 1,
    "note": "其昌栈渡口（轮渡）"
   }
  },
  {
   "_id": "n_dg_taitongzhan",
   "name": "泰同栈渡口",
   "type": "ferry",
   "location": {
    "lat": 31.246078,
    "lon": 121.501234
   },
   "snapKm": 4.764,
   "snapOffsetM": 8.6,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "泰同栈轮渡站（OSM ferry_terminal）；锚点已改抬至步道穿越点（原 OSM POI 坐标 (31.24630,121.50120) 在内陆侧、距步道 25m，为真实退界，2026-10-14 校准）"
  },
  {
   "_id": "n_dg_lujiazui_bend",
   "name": "东方明珠·陆家嘴弯顶",
   "type": "landmark",
   "location": {
    "lat": 31.2403,
    "lon": 121.4911
   },
   "snapKm": 6.034,
   "snapOffsetM": 9.3,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "浦江东岸最西处（陆家嘴弯），东方明珠方向；与陆家嘴水环路线「弯顶」节点同址"
  },
  {
   "_id": "n_dg_lujiazuixilu",
   "name": "陆家嘴西路",
   "type": "entrance",
   "location": {
    "lat": 31.237843,
    "lon": 121.492512
   },
   "snapKm": 6.388,
   "snapOffsetM": 0.0,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "陆家嘴西路滨江端接入口（陆家嘴 CBD 滨江岸线）；位置=轨迹最近点（距陆家嘴西路道路 126m，OSM 2026-10-15）"
  },
  {
   "_id": "n_dg_huayuanshiqiao",
   "name": "花园石桥路",
   "type": "entrance",
   "location": {
    "lat": 31.234889,
    "lon": 121.4962
   },
   "snapKm": 6.877,
   "snapOffsetM": 0.0,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "花园石桥路东端接入口（近震旦博物馆一带滨江）；位置=轨迹最近点（距花园石桥路道路 159m，OSM 2026-10-15）"
  },
  {
   "_id": "n_dg_dongchanglu",
   "name": "东昌路渡口",
   "type": "ferry",
   "location": {
    "lat": 31.232355,
    "lon": 121.499007
   },
   "snapKm": 7.267,
   "snapOffsetM": 0.0,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "东昌路轮渡站（OSM）；望江驿 7 号=东昌滨江绿地；锚点已改抬至步道穿越点（原 OSM POI 坐标 (31.23190,121.49860) 在内陆侧、距步道 64m，为真实退界，2026-10-14 校准）",
   "access": {
    "score": 1,
    "note": "东昌路渡口（轮渡）"
   }
  },
  {
   "_id": "n_dg_puminglu",
   "name": "浦明路",
   "type": "entrance",
   "location": {
    "lat": 31.229312,
    "lon": 121.501959
   },
   "snapKm": 7.719,
   "snapOffsetM": 0.0,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "浦明路沿江段接入口（陆家嘴软件园西侧滨江）；位置=轨迹最近点（距浦明路道路 76m，OSM 2026-10-15）",
   "access": {
    "score": 2,
    "note": "浦明路沿江公交走廊（待核线路）"
   }
  },
  {
   "_id": "n_dg_yangjiadu",
   "name": "杨家渡渡口",
   "type": "ferry",
   "location": {
    "lat": 31.226282,
    "lon": 121.504459
   },
   "snapKm": 8.148,
   "snapOffsetM": 0.1,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "杨家渡轮渡站（OSM）；近望江驿 8 号=老白渡滨江绿地（1862 船厂方向，项目记忆标注的最佳日落点）；锚点已改抬至步道穿越点（原 OSM POI 坐标 (31.22590,121.50400) 在内陆侧、距步道 61m，为真实退界，2026-10-14 校准）",
   "access": {
    "score": 1,
    "note": "杨家渡渡口（轮渡）"
   }
  },
  {
   "_id": "n_dg_pudianlu",
   "name": "浦电路",
   "type": "entrance",
   "location": {
    "lat": 31.219412,
    "lon": 121.507999
   },
   "snapKm": 8.999,
   "snapOffsetM": 0.0,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "浦电路东端接入口；位置=轨迹最近点（距浦电路道路 177m，OSM 2026-10-15）"
  },
  {
   "_id": "n_dg_tangqiao",
   "name": "塘桥渡口",
   "type": "ferry",
   "location": {
    "lat": 31.215295,
    "lon": 121.507645
   },
   "snapKm": 9.48,
   "snapOffsetM": 0.0,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "塘桥轮渡站（OSM）；近望江驿 9 号=中栈滨江绿地；锚点已改抬至步道穿越点（原 OSM POI 坐标 (31.21490,121.50710) 在内陆侧、距步道 68m，为真实退界，2026-10-14 校准）",
   "access": {
    "score": 1,
    "note": "塘桥渡口（轮渡）"
   }
  },
  {
   "_id": "n_dg_nanpubridge",
   "name": "南浦大桥",
   "type": "bridge",
   "location": {
    "lat": 31.20654,
    "lon": 121.50367
   },
   "snapKm": 10.637,
   "snapOffsetM": 0.1,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "步道自浦东侧桥下穿过；Photon 桥位 (31.2075,121.5009) 距步道 284m，锚点按步道穿越点 (31.2065,121.5037) 取，待勘校"
  },
  {
   "_id": "n_dg_nanmatou",
   "name": "南码头渡口",
   "type": "ferry",
   "location": {
    "lat": 31.204739,
    "lon": 121.501943
   },
   "snapKm": 10.948,
   "snapOffsetM": 0.0,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "南码头轮渡站（OSM ferry_terminal）；锚点已改抬至步道穿越点（原 OSM POI 坐标 (31.20470,121.50110) 在内陆侧、距步道 80m，为真实退界，2026-10-14 校准）",
   "access": {
    "score": 1,
    "note": "南码头渡口（轮渡）"
   }
  },
  {
   "_id": "n_dg_bailianjing",
   "name": "白莲泾公园",
   "type": "park",
   "location": {
    "lat": 31.196292,
    "lon": 121.495142
   },
   "snapKm": 12.13,
   "snapOffsetM": null,
   "locMethod": "interpolated",
   "confidence": "approx",
   "note": "望江驿 10/11 号所在绿地；OSM/Photon 无坐标，按里程插值（approx，待勘校）；位置按官方望江驿编号间距内插校准（11 号≈12.77/10 号≈11.24，取中点，2026-10-14，approx 待勘校）"
  },
  {
   "_id": "n_dg_gaokexilu",
   "name": "高科西路",
   "type": "entrance",
   "location": {
    "lat": 31.192276,
    "lon": 121.490835
   },
   "snapKm": 12.759,
   "snapOffsetM": 0.0,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "高科西路东端接入口（南浦大桥南侧主干道）；位置=轨迹最近点（距高科西路道路 103m，OSM 2026-10-15）"
  },
  {
   "_id": "n_dg_lupubridge",
   "name": "卢浦大桥",
   "type": "bridge",
   "location": {
    "lat": 31.1895,
    "lon": 121.483
   },
   "snapKm": 13.705,
   "snapOffsetM": 13.3,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "步道自浦东侧桥下穿过；Photon 仅索引浦西桥头 (31.1907,121.4766)，浦东落点按世博公园北端河口推定，待勘校"
  },
  {
   "_id": "n_dg_expo_park",
   "name": "上海世博公园",
   "type": "park",
   "location": {
    "lat": 31.187821,
    "lon": 121.47508
   },
   "snapKm": 14.525,
   "snapOffsetM": 0.1,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "OSM leisure=park（lat 31.1873-31.1913，滨江岸边长约 1.2km）；望江驿 12 号所在绿地；锚点取公园南段滨江；锚点已改抬至步道穿越点（原 OSM POI 坐标 (31.18760,121.47500) 在内陆侧、距步道 26m，为真实退界，2026-10-14 校准）"
  },
  {
   "_id": "n_dg_houtan",
   "name": "后滩滨江绿地",
   "type": "park",
   "location": {
    "lat": 31.18243,
    "lon": 121.465467
   },
   "snapKm": 15.736,
   "snapOffsetM": 0.1,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "后滩公园滨江段（Photon）；望江驿 13/14 号所在绿地；锚点已改抬至步道穿越点（原 OSM POI 坐标 (31.18280,121.46490) 在内陆侧、距步道 68m，为真实退界，2026-10-14 校准）"
  },
  {
   "_id": "n_dg_yaolonglu",
   "name": "耀龙路",
   "type": "entrance",
   "location": {
    "lat": 31.175088,
    "lon": 121.464403
   },
   "snapKm": 16.693,
   "snapOffsetM": 0.0,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "耀龙路接入口（后滩滨江/前滩分界）；位置=轨迹最近点（距耀龙路道路 147m，OSM 2026-10-15）"
  },
  {
   "_id": "n_dg_yaohua",
   "name": "耀华滨江绿地",
   "type": "park",
   "location": {
    "lat": 31.167127,
    "lon": 121.467933
   },
   "snapKm": 17.692,
   "snapOffsetM": null,
   "locMethod": "interpolated",
   "confidence": "approx",
   "note": "望江驿 15/16 号所在绿地；OSM/Photon 无坐标，按里程插值（approx，待勘校）；位置按官方望江驿编号间距内插校准（16 号≈18.24/15 号≈17.20，取中点，2026-10-14，approx 待勘校）"
  },
  {
   "_id": "n_dg_qiantan_friend",
   "name": "前滩友城公园",
   "type": "park",
   "location": {
    "lat": 31.155355,
    "lon": 121.463578
   },
   "snapKm": 19.385,
   "snapOffsetM": null,
   "locMethod": "interpolated",
   "confidence": "approx",
   "note": "望江驿 17 号所在绿地；OSM/Photon 无坐标，按里程插值（approx，待勘校）；位置按官方望江驿编号间距内插校准（与重估值 19.28 一致，不变，2026-10-14，approx 待勘校）"
  },
  {
   "_id": "n_dg_qiantan_leisure",
   "name": "前滩休闲公园",
   "type": "park",
   "location": {
    "lat": 31.1521,
    "lon": 121.4608
   },
   "snapKm": 19.888,
   "snapOffsetM": 10.8,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "Photon 定位；望江驿 18 号所在绿地"
  },
  {
   "_id": "n_dg_qiantandadao",
   "name": "前滩大道",
   "type": "entrance",
   "location": {
    "lat": 31.147542,
    "lon": 121.456293
   },
   "snapKm": 20.615,
   "snapOffsetM": 0.1,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "前滩大道滨江接入口（前滩滨江主入口道路）；位置=轨迹最近点（距前滩大道道路 18m，OSM 2026-10-15）",
   "access": {
    "score": 2,
    "note": "前滩大道滨江主入口（公交/打车可达）"
   }
  },
  {
   "_id": "n_dg_manliyi",
   "name": "鳗鲡嘴滨江绿地",
   "type": "park",
   "location": {
    "lat": 31.140092,
    "lon": 121.458587
   },
   "snapKm": 21.707,
   "snapOffsetM": null,
   "locMethod": "interpolated",
   "confidence": "approx",
   "note": "望江驿 19/20 号所在绿地（鳗鲡嘴=黄浦江大拐角）；位置按官方望江驿编号间距内插校准（20 号≈22.18/19 号≈21.25，取中点，2026-10-14，approx 待勘校）"
  },
  {
   "_id": "n_dg_sanlin",
   "name": "三林滨江绿地",
   "type": "park",
   "location": {
    "lat": 31.132394,
    "lon": 121.467548
   },
   "snapKm": 23.102,
   "snapOffsetM": null,
   "locMethod": "interpolated",
   "confidence": "approx",
   "note": "望江驿 21/22 号所在绿地；位置按官方望江驿编号间距内插校准（21/22 号内插重估 23.13，2026-10-14，approx 待勘校）"
  },
  {
   "_id": "n_dg_xupubridge",
   "name": "徐浦大桥（经典段终点）",
   "type": "bridge",
   "location": {
    "lat": 31.13083,
    "lon": 121.46662
   },
   "snapKm": 23.34,
   "snapOffsetM": 0.0,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "官方 22km 核心段南端；Photon 桥位 (31.1294,121.4645) 距步道 257m，锚点按步道穿越点 (31.1308,121.4666) 取。以南为 2023-06 贯通的南延伸段（徐浦大桥→闵行区界约 2km，望江驿 23/24 号）"
  },
  {
   "_id": "n_dg_junxi",
   "name": "筠溪滨江绿地",
   "type": "park",
   "location": {
    "lat": 31.113484,
    "lon": 121.463583
   },
   "snapKm": 25.407,
   "snapOffsetM": null,
   "locMethod": "interpolated",
   "confidence": "approx",
   "note": "望江驿 23/24 号所在绿地（南延伸段）；位置按官方望江驿编号间距内插校准（23/24 号内插重估 25.41，2026-10-14，approx 待勘校）"
  }
 ],
 "segments": [
  {
   "_id": "n_dg_s01",
   "routeId": "dongan_greenway",
   "seq": 1,
   "fromNode": "n_dg_yangpubridge",
   "toNode": "n_dg_minsheng",
   "lengthKm": 1.413,
   "lengthDesign": 1.413,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 23,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.544567,
      31.255733
     ],
     [
      121.544505,
      31.255703
     ],
     [
      121.544376,
      31.255864
     ],
     [
      121.544135,
      31.255533
     ],
     [
      121.544352,
      31.255339
     ],
     [
      121.544325,
      31.255203
     ],
     [
      121.543858,
      31.254738
     ],
     [
      121.543244,
      31.254539
     ],
     [
      121.543149,
      31.254055
     ],
     [
      121.542989,
      31.25396
     ],
     [
      121.542573,
      31.253971
     ],
     [
      121.54213,
      31.253513
     ],
     [
      121.541335,
      31.253202
     ],
     [
      121.541014,
      31.253377
     ],
     [
      121.54079,
      31.25337
     ],
     [
      121.53999,
      31.253096
     ],
     [
      121.538887,
      31.252354
     ],
     [
      121.5386,
      31.252286
     ],
     [
      121.53740333333333,
      31.251641666666668
     ],
     [
      121.53620666666667,
      31.250997333333334
     ],
     [
      121.53501,
      31.250353
     ],
     [
      121.533736,
      31.249869
     ],
     [
      121.533318,
      31.249369
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s02",
   "routeId": "dongan_greenway",
   "seq": 2,
   "fromNode": "n_dg_minsheng",
   "toNode": "n_dg_yuanshenlu",
   "lengthKm": 1.013,
   "lengthDesign": 1.013,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 15,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.533318,
      31.249369
     ],
     [
      121.5323935,
      31.24908
     ],
     [
      121.531469,
      31.248791
     ],
     [
      121.530685,
      31.248254
     ],
     [
      121.5295635,
      31.2479255
     ],
     [
      121.528442,
      31.247597
     ],
     [
      121.527656,
      31.247552
     ],
     [
      121.526855,
      31.247135
     ],
     [
      121.52634,
      31.246977
     ],
     [
      121.52605,
      31.246917
     ],
     [
      121.525617,
      31.246968
     ],
     [
      121.525332,
      31.246684
     ],
     [
      121.524798,
      31.246493
     ],
     [
      121.52442,
      31.246422
     ],
     [
      121.523524,
      31.246448
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s03",
   "routeId": "dongan_greenway",
   "seq": 3,
   "fromNode": "n_dg_yuanshenlu",
   "toNode": "n_dg_qichangzhan",
   "lengthKm": 0.84,
   "lengthDesign": 0.84,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 12,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.523524,
      31.246448
     ],
     [
      121.522371,
      31.246306
     ],
     [
      121.521265,
      31.246624
     ],
     [
      121.520508,
      31.246565
     ],
     [
      121.5196195,
      31.2463635
     ],
     [
      121.518731,
      31.246162
     ],
     [
      121.518258,
      31.246437
     ],
     [
      121.517833,
      31.246505
     ],
     [
      121.516775,
      31.246507
     ],
     [
      121.515717,
      31.246509
     ],
     [
      121.515527,
      31.246628
     ],
     [
      121.514988,
      31.246627
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s04",
   "routeId": "dongan_greenway",
   "seq": 4,
   "fromNode": "n_dg_qichangzhan",
   "toNode": "n_dg_taitongzhan",
   "lengthKm": 1.436,
   "lengthDesign": 1.436,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 21,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.514988,
      31.246627
     ],
     [
      121.513814,
      31.246689
     ],
     [
      121.512945,
      31.246224
     ],
     [
      121.511959,
      31.246219500000002
     ],
     [
      121.510973,
      31.246215
     ],
     [
      121.510937,
      31.246685
     ],
     [
      121.509826,
      31.246677
     ],
     [
      121.508715,
      31.246669
     ],
     [
      121.507604,
      31.246661
     ],
     [
      121.507247,
      31.24683
     ],
     [
      121.50646850000001,
      31.246833
     ],
     [
      121.50569,
      31.246836
     ],
     [
      121.505757,
      31.246836
     ],
     [
      121.504796,
      31.246779
     ],
     [
      121.503889,
      31.2466105
     ],
     [
      121.502982,
      31.246442
     ],
     [
      121.502801,
      31.246204
     ],
     [
      121.502589,
      31.24616
     ],
     [
      121.501973,
      31.246187
     ],
     [
      121.501153,
      31.245923
     ],
     [
      121.501156,
      31.246039
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s05",
   "routeId": "dongan_greenway",
   "seq": 5,
   "fromNode": "n_dg_taitongzhan",
   "toNode": "n_dg_lujiazui_bend",
   "lengthKm": 1.263,
   "lengthDesign": 1.263,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 15,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.501156,
      31.246039
     ],
     [
      121.501172,
      31.245615
     ],
     [
      121.50048,
      31.245714
     ],
     [
      121.499402,
      31.2453795
     ],
     [
      121.498324,
      31.245045
     ],
     [
      121.497557,
      31.245022
     ],
     [
      121.496377,
      31.24443
     ],
     [
      121.4954995,
      31.244124
     ],
     [
      121.494622,
      31.243818
     ],
     [
      121.494219,
      31.243501
     ],
     [
      121.493572,
      31.243242
     ],
     [
      121.492457,
      31.242398
     ],
     [
      121.491342,
      31.241554
     ],
     [
      121.491218,
      31.241344
     ],
     [
      121.491005,
      31.240281
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s06",
   "routeId": "dongan_greenway",
   "seq": 6,
   "fromNode": "n_dg_lujiazui_bend",
   "toNode": "n_dg_lujiazuixilu",
   "lengthKm": 0.348,
   "lengthDesign": 0.348,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 8,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.491005,
      31.240281
     ],
     [
      121.491068,
      31.239908
     ],
     [
      121.491536,
      31.238881
     ],
     [
      121.491546,
      31.238415
     ],
     [
      121.491751,
      31.238054
     ],
     [
      121.492214,
      31.23789
     ],
     [
      121.492336,
      31.237737
     ],
     [
      121.492512,
      31.237843
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s07",
   "routeId": "dongan_greenway",
   "seq": 7,
   "fromNode": "n_dg_lujiazuixilu",
   "toNode": "n_dg_huayuanshiqiao",
   "lengthKm": 0.488,
   "lengthDesign": 0.488,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 7,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.492512,
      31.237843
     ],
     [
      121.493486,
      31.236956
     ],
     [
      121.49446,
      31.236069
     ],
     [
      121.494829,
      31.235774
     ],
     [
      121.495025,
      31.235807
     ],
     [
      121.495353,
      31.235588
     ],
     [
      121.4962,
      31.234889
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s08",
   "routeId": "dongan_greenway",
   "seq": 8,
   "fromNode": "n_dg_huayuanshiqiao",
   "toNode": "n_dg_dongchanglu",
   "lengthKm": 0.387,
   "lengthDesign": 0.387,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 4,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.4962,
      31.234889
     ],
     [
      121.497397,
      31.233902
     ],
     [
      121.498202,
      31.2331285
     ],
     [
      121.499007,
      31.232355
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s09",
   "routeId": "dongan_greenway",
   "seq": 9,
   "fromNode": "n_dg_dongchanglu",
   "toNode": "n_dg_puminglu",
   "lengthKm": 0.448,
   "lengthDesign": 0.448,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 8,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.499007,
      31.232355
     ],
     [
      121.499249,
      31.232246
     ],
     [
      121.499307,
      31.231928
     ],
     [
      121.499801,
      31.23149
     ],
     [
      121.500093,
      31.231085
     ],
     [
      121.500975,
      31.230382
     ],
     [
      121.501294,
      31.229915
     ],
     [
      121.501959,
      31.229312
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s10",
   "routeId": "dongan_greenway",
   "seq": 10,
   "fromNode": "n_dg_puminglu",
   "toNode": "n_dg_yangjiadu",
   "lengthKm": 0.421,
   "lengthDesign": 0.421,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 7,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.501959,
      31.229312
     ],
     [
      121.502637,
      31.228654
     ],
     [
      121.502701,
      31.228387
     ],
     [
      121.503125,
      31.227896
     ],
     [
      121.503287,
      31.227351
     ],
     [
      121.503941,
      31.226872
     ],
     [
      121.504459,
      31.226282
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s11",
   "routeId": "dongan_greenway",
   "seq": 11,
   "fromNode": "n_dg_yangjiadu",
   "toNode": "n_dg_pudianlu",
   "lengthKm": 0.846,
   "lengthDesign": 0.846,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 8,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.504459,
      31.226282
     ],
     [
      121.504723,
      31.226219
     ],
     [
      121.505521,
      31.224857999999998
     ],
     [
      121.506319,
      31.223497
     ],
     [
      121.506329,
      31.223032
     ],
     [
      121.506866,
      31.22203
     ],
     [
      121.507403,
      31.221028
     ],
     [
      121.507999,
      31.219412
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s12",
   "routeId": "dongan_greenway",
   "seq": 12,
   "fromNode": "n_dg_pudianlu",
   "toNode": "n_dg_tangqiao",
   "lengthKm": 0.476,
   "lengthDesign": 0.476,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 4,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.507999,
      31.219412
     ],
     [
      121.50843,
      31.217165
     ],
     [
      121.507939,
      31.216562
     ],
     [
      121.507645,
      31.215295
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s13",
   "routeId": "dongan_greenway",
   "seq": 13,
   "fromNode": "n_dg_tangqiao",
   "toNode": "n_dg_nanpubridge",
   "lengthKm": 1.146,
   "lengthDesign": 1.146,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 15,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.507645,
      31.215295
     ],
     [
      121.507871,
      31.215082
     ],
     [
      121.507898,
      31.214886
     ],
     [
      121.507751,
      31.214574
     ],
     [
      121.507557,
      31.214253
     ],
     [
      121.507154,
      31.21421
     ],
     [
      121.506447,
      31.213145
     ],
     [
      121.506,
      31.212267
     ],
     [
      121.505782,
      31.212309
     ],
     [
      121.505147,
      31.210965
     ],
     [
      121.505253,
      31.210627
     ],
     [
      121.504885,
      31.210321
     ],
     [
      121.503889,
      31.2086
     ],
     [
      121.504355,
      31.207807
     ],
     [
      121.503671,
      31.20654
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s14",
   "routeId": "dongan_greenway",
   "seq": 14,
   "fromNode": "n_dg_nanpubridge",
   "toNode": "n_dg_nanmatou",
   "lengthKm": 0.305,
   "lengthDesign": 0.305,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 6,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.503671,
      31.20654
     ],
     [
      121.503847,
      31.206
     ],
     [
      121.503736,
      31.205693
     ],
     [
      121.50290749999999,
      31.2053495
     ],
     [
      121.502079,
      31.205006
     ],
     [
      121.501943,
      31.204739
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s15",
   "routeId": "dongan_greenway",
   "seq": 15,
   "fromNode": "n_dg_nanmatou",
   "toNode": "n_dg_bailianjing",
   "lengthKm": 1.173,
   "lengthDesign": 1.173,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 13,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.501943,
      31.204739
     ],
     [
      121.502074,
      31.204422
     ],
     [
      121.502022,
      31.204245
     ],
     [
      121.500822,
      31.203436
     ],
     [
      121.50035,
      31.202927
     ],
     [
      121.499817,
      31.201748
     ],
     [
      121.499006,
      31.200841
     ],
     [
      121.498757,
      31.200074
     ],
     [
      121.49849,
      31.199659
     ],
     [
      121.497624,
      31.199016
     ],
     [
      121.497127,
      31.198371
     ],
     [
      121.49613450000001,
      31.1973315
     ],
     [
      121.495142,
      31.196292
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s16",
   "routeId": "dongan_greenway",
   "seq": 16,
   "fromNode": "n_dg_bailianjing",
   "toNode": "n_dg_gaokexilu",
   "lengthKm": 0.624,
   "lengthDesign": 0.624,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 8,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.495142,
      31.196292
     ],
     [
      121.494897,
      31.195487
     ],
     [
      121.493987,
      31.194762
     ],
     [
      121.493724,
      31.194364
     ],
     [
      121.49286599999999,
      31.193749
     ],
     [
      121.492008,
      31.193134
     ],
     [
      121.491436,
      31.192915
     ],
     [
      121.490835,
      31.192276
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s17",
   "routeId": "dongan_greenway",
   "seq": 17,
   "fromNode": "n_dg_gaokexilu",
   "toNode": "n_dg_lupubridge",
   "lengthKm": 0.924,
   "lengthDesign": 0.924,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 18,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.490835,
      31.192276
     ],
     [
      121.490607,
      31.19231
     ],
     [
      121.490245,
      31.192537
     ],
     [
      121.489937,
      31.192556
     ],
     [
      121.489298,
      31.192244
     ],
     [
      121.48834550000001,
      31.191913
     ],
     [
      121.487393,
      31.191582
     ],
     [
      121.487223,
      31.191578
     ],
     [
      121.487119,
      31.191703
     ],
     [
      121.486398,
      31.191472
     ],
     [
      121.486343,
      31.191227
     ],
     [
      121.486098,
      31.191057
     ],
     [
      121.485412,
      31.190796
     ],
     [
      121.485545,
      31.190401
     ],
     [
      121.485418,
      31.190199
     ],
     [
      121.485421,
      31.1899
     ],
     [
      121.484149,
      31.189852
     ],
     [
      121.48314,
      31.189489
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s18",
   "routeId": "dongan_greenway",
   "seq": 18,
   "fromNode": "n_dg_lupubridge",
   "toNode": "n_dg_expo_park",
   "lengthKm": 0.817,
   "lengthDesign": 0.817,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 13,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.48314,
      31.189489
     ],
     [
      121.481857,
      31.189138
     ],
     [
      121.480905,
      31.189081
     ],
     [
      121.480616,
      31.18923
     ],
     [
      121.480292,
      31.189264
     ],
     [
      121.479546,
      31.1891305
     ],
     [
      121.4788,
      31.188997
     ],
     [
      121.478597,
      31.188914
     ],
     [
      121.478354,
      31.188602
     ],
     [
      121.477138,
      31.188122
     ],
     [
      121.4764,
      31.187970999999997
     ],
     [
      121.475662,
      31.18782
     ],
     [
      121.47508,
      31.187821
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s19",
   "routeId": "dongan_greenway",
   "seq": 19,
   "fromNode": "n_dg_expo_park",
   "toNode": "n_dg_houtan",
   "lengthKm": 1.198,
   "lengthDesign": 1.198,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 19,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.47508,
      31.187821
     ],
     [
      121.4748,
      31.187935
     ],
     [
      121.474327,
      31.187953
     ],
     [
      121.473855,
      31.187722
     ],
     [
      121.473828,
      31.187498
     ],
     [
      121.472563,
      31.187176
     ],
     [
      121.471871,
      31.187349
     ],
     [
      121.471604,
      31.187245
     ],
     [
      121.471414,
      31.187054
     ],
     [
      121.47074549999999,
      31.1868475
     ],
     [
      121.470077,
      31.186641
     ],
     [
      121.470105,
      31.186355
     ],
     [
      121.470021,
      31.186221
     ],
     [
      121.4689405,
      31.185612
     ],
     [
      121.46786,
      31.185003
     ],
     [
      121.467275,
      31.184581
     ],
     [
      121.467108,
      31.184294
     ],
     [
      121.466046,
      31.183213
     ],
     [
      121.465467,
      31.18243
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s20",
   "routeId": "dongan_greenway",
   "seq": 20,
   "fromNode": "n_dg_houtan",
   "toNode": "n_dg_yaolonglu",
   "lengthKm": 0.944,
   "lengthDesign": 0.944,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 12,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.465467,
      31.18243
     ],
     [
      121.465108,
      31.181696
     ],
     [
      121.464611,
      31.18162
     ],
     [
      121.464237,
      31.181444
     ],
     [
      121.463861,
      31.180765
     ],
     [
      121.463616,
      31.179557
     ],
     [
      121.463862,
      31.179291
     ],
     [
      121.463917,
      31.178787
     ],
     [
      121.463795,
      31.178391
     ],
     [
      121.463253,
      31.177784
     ],
     [
      121.463648,
      31.175982
     ],
     [
      121.464403,
      31.175088
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s21",
   "routeId": "dongan_greenway",
   "seq": 21,
   "fromNode": "n_dg_yaolonglu",
   "toNode": "n_dg_yaohua",
   "lengthKm": 0.993,
   "lengthDesign": 0.993,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 12,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.464403,
      31.175088
     ],
     [
      121.46522150000001,
      31.1739065
     ],
     [
      121.46604,
      31.172725
     ],
     [
      121.46655200000001,
      31.171792500000002
     ],
     [
      121.467064,
      31.17086
     ],
     [
      121.467198,
      31.17029
     ],
     [
      121.467169,
      31.169839
     ],
     [
      121.466752,
      31.168967
     ],
     [
      121.466725,
      31.168648
     ],
     [
      121.466942,
      31.168218
     ],
     [
      121.467702,
      31.167541
     ],
     [
      121.467933,
      31.167127
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s22",
   "routeId": "dongan_greenway",
   "seq": 22,
   "fromNode": "n_dg_yaohua",
   "toNode": "n_dg_qiantan_friend",
   "lengthKm": 1.675,
   "lengthDesign": 1.675,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 22,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.467933,
      31.167127
     ],
     [
      121.468093,
      31.1662
     ],
     [
      121.46803,
      31.165625
     ],
     [
      121.468164,
      31.165371
     ],
     [
      121.468773,
      31.164802
     ],
     [
      121.468873,
      31.164519
     ],
     [
      121.468789,
      31.162077
     ],
     [
      121.468474,
      31.161629
     ],
     [
      121.467881,
      31.161453
     ],
     [
      121.467747,
      31.161324
     ],
     [
      121.468318,
      31.160812
     ],
     [
      121.46824,
      31.159895
     ],
     [
      121.467787,
      31.159161
     ],
     [
      121.467678,
      31.15853
     ],
     [
      121.466711,
      31.157923
     ],
     [
      121.466442,
      31.157235
     ],
     [
      121.465805,
      31.156594
     ],
     [
      121.465666,
      31.156598
     ],
     [
      121.465494,
      31.156989
     ],
     [
      121.465177,
      31.156938
     ],
     [
      121.4643775,
      31.1561465
     ],
     [
      121.463578,
      31.155355
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s23",
   "routeId": "dongan_greenway",
   "seq": 23,
   "fromNode": "n_dg_qiantan_friend",
   "toNode": "n_dg_qiantan_leisure",
   "lengthKm": 0.502,
   "lengthDesign": 0.502,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 6,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.463578,
      31.155355
     ],
     [
      121.462454,
      31.154451
     ],
     [
      121.462952,
      31.153997
     ],
     [
      121.4621235,
      31.153306999999998
     ],
     [
      121.461295,
      31.152617
     ],
     [
      121.460913,
      31.152106
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s24",
   "routeId": "dongan_greenway",
   "seq": 24,
   "fromNode": "n_dg_qiantan_leisure",
   "toNode": "n_dg_qiantandadao",
   "lengthKm": 0.72,
   "lengthDesign": 0.72,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 12,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.460913,
      31.152106
     ],
     [
      121.460134,
      31.15176
     ],
     [
      121.460167,
      31.151386
     ],
     [
      121.459425,
      31.150662
     ],
     [
      121.458178,
      31.150232
     ],
     [
      121.457984,
      31.150088
     ],
     [
      121.457819,
      31.149911
     ],
     [
      121.457757,
      31.149581
     ],
     [
      121.457079,
      31.149035
     ],
     [
      121.456376,
      31.148062
     ],
     [
      121.456278,
      31.147863
     ],
     [
      121.456293,
      31.147542
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s25",
   "routeId": "dongan_greenway",
   "seq": 25,
   "fromNode": "n_dg_qiantandadao",
   "toNode": "n_dg_manliyi",
   "lengthKm": 1.073,
   "lengthDesign": 1.073,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 20,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.456293,
      31.147542
     ],
     [
      121.456188,
      31.147202
     ],
     [
      121.456053,
      31.147394
     ],
     [
      121.455959,
      31.147352
     ],
     [
      121.456053,
      31.146778
     ],
     [
      121.455787,
      31.146614
     ],
     [
      121.455685,
      31.146414
     ],
     [
      121.455669,
      31.145683
     ],
     [
      121.456016,
      31.145225
     ],
     [
      121.456572,
      31.144955
     ],
     [
      121.456621,
      31.144494
     ],
     [
      121.457103,
      31.143776
     ],
     [
      121.456777,
      31.143381
     ],
     [
      121.45611,
      31.142996
     ],
     [
      121.457241,
      31.14171
     ],
     [
      121.457435,
      31.141317
     ],
     [
      121.457741,
      31.141103
     ],
     [
      121.457909,
      31.14082
     ],
     [
      121.458203,
      31.140683
     ],
     [
      121.458587,
      31.140092
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s26",
   "routeId": "dongan_greenway",
   "seq": 26,
   "fromNode": "n_dg_manliyi",
   "toNode": "n_dg_sanlin",
   "lengthKm": 1.382,
   "lengthDesign": 1.382,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 24,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.458587,
      31.140092
     ],
     [
      121.459033,
      31.139833
     ],
     [
      121.459229,
      31.139518
     ],
     [
      121.460084,
      31.139354
     ],
     [
      121.460284,
      31.139025
     ],
     [
      121.460268,
      31.138899
     ],
     [
      121.460002,
      31.138759
     ],
     [
      121.459981,
      31.138629
     ],
     [
      121.460762,
      31.137895
     ],
     [
      121.461339,
      31.137821
     ],
     [
      121.461224,
      31.137741
     ],
     [
      121.461224,
      31.13758
     ],
     [
      121.461572,
      31.137261
     ],
     [
      121.461756,
      31.137153
     ],
     [
      121.462344,
      31.137051
     ],
     [
      121.462475,
      31.136715
     ],
     [
      121.462373,
      31.136362
     ],
     [
      121.463121,
      31.135519
     ],
     [
      121.463487,
      31.13537
     ],
     [
      121.464326,
      31.135518
     ],
     [
      121.46533733333334,
      31.134644666666667
     ],
     [
      121.46634866666666,
      31.133771333333335
     ],
     [
      121.46736,
      31.132898
     ],
     [
      121.467548,
      31.132394
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s27",
   "routeId": "dongan_greenway",
   "seq": 27,
   "fromNode": "n_dg_sanlin",
   "toNode": "n_dg_xupubridge",
   "lengthKm": 0.236,
   "lengthDesign": 0.236,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 4,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.467548,
      31.132394
     ],
     [
      121.466923,
      31.132089
     ],
     [
      121.466302,
      31.131476
     ],
     [
      121.46662,
      31.13083
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  },
  {
   "_id": "n_dg_s28",
   "routeId": "dongan_greenway",
   "seq": 28,
   "fromNode": "n_dg_xupubridge",
   "toNode": "n_dg_junxi",
   "lengthKm": 2.052,
   "lengthDesign": 2.052,
   "lengthSource": "design_v2_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 19,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.46662,
      31.13083
     ],
     [
      121.466871,
      31.130629
     ],
     [
      121.467273,
      31.129937
     ],
     [
      121.4673,
      31.129489
     ],
     [
      121.4677165,
      31.128017999999997
     ],
     [
      121.468133,
      31.126547
     ],
     [
      121.468259,
      31.124779
     ],
     [
      121.468105,
      31.123359
     ],
     [
      121.467824,
      31.121888
     ],
     [
      121.467495,
      31.120947
     ],
     [
      121.467524,
      31.120741
     ],
     [
      121.467306,
      31.120019
     ],
     [
      121.467372,
      31.119821
     ],
     [
      121.4668365,
      31.1185415
     ],
     [
      121.466301,
      31.117262
     ],
     [
      121.465697,
      31.11676
     ],
     [
      121.46499233333334,
      31.115668
     ],
     [
      121.46428766666666,
      31.114576
     ],
     [
      121.463583,
      31.113484
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "东岸滨江绿道（漫步/跑步/骑行三道贯通）"
   }
  }
 ],
 "pois": [
  {
   "id": "poi_dg_wjy01",
   "name": "望江驿 1 号",
   "nodeFrom": "n_dg_yangpubridge",
   "nodeTo": "n_dg_yangpubridge",
   "padKm": 0.3,
   "themes": [
    "补给"
   ],
   "confidence": "verified",
   "location": {
    "lon": 121.542241,
    "lat": 31.254236
   },
   "note": "东岸滨江标准驿站（厕所/休息室/直饮水/售卖机/AED）；距步道 43m，沿线 0.36km 处",
   "source": "腾讯位置服务 POI（2026-10-15 实测坐标，GCJ→WGS 逆变换）"
  },
  {
   "id": "poi_dg_wjy02",
   "name": "望江驿 2 号",
   "nodeFrom": "n_dg_minsheng",
   "nodeTo": "n_dg_minsheng",
   "padKm": 0.3,
   "themes": [
    "补给"
   ],
   "confidence": "verified",
   "location": {
    "lon": 121.533224,
    "lat": 31.249148
   },
   "note": "东岸滨江标准驿站（厕所/休息室/直饮水/售卖机/AED）；距步道 18m，沿线 1.43km 处",
   "source": "腾讯位置服务 POI（2026-10-15 实测坐标，GCJ→WGS 逆变换）"
  },
  {
   "id": "poi_dg_wjy03",
   "name": "望江驿 3 号",
   "nodeFrom": "n_dg_qichangzhan",
   "nodeTo": "n_dg_qichangzhan",
   "padKm": 0.3,
   "themes": [
    "补给"
   ],
   "confidence": "verified",
   "location": {
    "lon": 121.51772,
    "lat": 31.246361
   },
   "note": "东岸滨江标准驿站（厕所/休息室/直饮水/售卖机/AED）；距步道 19m，沿线 3.00km 处",
   "source": "腾讯位置服务 POI（2026-10-15 实测坐标，GCJ→WGS 逆变换）"
  },
  {
   "id": "poi_dg_wjy04",
   "name": "望江驿 4 号",
   "nodeFrom": "n_dg_qichangzhan",
   "nodeTo": "n_dg_qichangzhan",
   "padKm": 0.3,
   "themes": [
    "补给"
   ],
   "confidence": "verified",
   "location": {
    "lon": 121.508113,
    "lat": 31.24659
   },
   "note": "东岸滨江标准驿站（厕所/休息室/直饮水/售卖机/AED）；距步道 35m，沿线 4.01km 处",
   "source": "腾讯位置服务 POI（2026-10-15 实测坐标，GCJ→WGS 逆变换）"
  },
  {
   "id": "poi_dg_wjy05",
   "name": "望江驿 5 号",
   "nodeFrom": "n_dg_taitongzhan",
   "nodeTo": "n_dg_taitongzhan",
   "padKm": 0.3,
   "themes": [
    "补给"
   ],
   "confidence": "verified",
   "location": {
    "lon": 121.500035,
    "lat": 31.245618
   },
   "note": "东岸滨江标准驿站（厕所/休息室/直饮水/售卖机/AED）；距步道 9m，沿线 4.93km 处",
   "source": "腾讯位置服务 POI（2026-10-15 实测坐标，GCJ→WGS 逆变换）"
  },
  {
   "id": "poi_dg_wjy06",
   "name": "望江驿 6 号",
   "nodeFrom": "n_dg_lujiazui_bend",
   "nodeTo": "n_dg_lujiazui_bend",
   "padKm": 0.3,
   "themes": [
    "补给"
   ],
   "confidence": "verified",
   "location": {
    "lon": 121.493927,
    "lat": 31.243482
   },
   "note": "东岸滨江标准驿站（厕所/休息室/直饮水/售卖机/AED）；距步道 9m，沿线 5.57km 处",
   "source": "腾讯位置服务 POI（2026-10-15 实测坐标，GCJ→WGS 逆变换）"
  },
  {
   "id": "poi_dg_wjy07",
   "name": "望江驿 7 号",
   "nodeFrom": "n_dg_puminglu",
   "nodeTo": "n_dg_puminglu",
   "padKm": 0.3,
   "themes": [
    "补给"
   ],
   "confidence": "verified",
   "location": {
    "lon": 121.502027,
    "lat": 31.229139
   },
   "note": "东岸滨江标准驿站（厕所/休息室/直饮水/售卖机/AED）；距步道 7m，沿线 7.74km 处",
   "source": "腾讯位置服务 POI（2026-10-15 实测坐标，GCJ→WGS 逆变换）"
  },
  {
   "id": "poi_dg_wjy08",
   "name": "望江驿 8 号",
   "nodeFrom": "n_dg_pudianlu",
   "nodeTo": "n_dg_pudianlu",
   "padKm": 0.3,
   "themes": [
    "补给"
   ],
   "confidence": "verified",
   "location": {
    "lon": 121.506425,
    "lat": 31.22273
   },
   "note": "东岸滨江标准驿站（厕所/休息室/直饮水/售卖机/AED）；距步道 9m，沿线 8.60km 处",
   "source": "腾讯位置服务 POI（2026-10-15 实测坐标，GCJ→WGS 逆变换）"
  },
  {
   "id": "poi_dg_wjy09",
   "name": "望江驿 9 号",
   "nodeFrom": "n_dg_tangqiao",
   "nodeTo": "n_dg_tangqiao",
   "padKm": 0.3,
   "themes": [
    "补给"
   ],
   "confidence": "verified",
   "location": {
    "lon": 121.507117,
    "lat": 31.213982
   },
   "note": "东岸滨江标准驿站（厕所/休息室/直饮水/售卖机/AED）；距步道 17m，沿线 9.66km 处",
   "source": "腾讯位置服务 POI（2026-10-15 实测坐标，GCJ→WGS 逆变换）"
  },
  {
   "id": "poi_dg_wjy10",
   "name": "望江驿 10 号",
   "nodeFrom": "n_dg_bailianjing",
   "nodeTo": "n_dg_bailianjing",
   "padKm": 0.3,
   "themes": [
    "补给"
   ],
   "confidence": "verified",
   "location": {
    "lon": 121.49873,
    "lat": 31.200267
   },
   "note": "东岸滨江标准驿站（厕所/休息室/直饮水/售卖机/AED）；距步道 10m，沿线 11.57km 处",
   "source": "腾讯位置服务 POI（2026-10-15 实测坐标，GCJ→WGS 逆变换）"
  },
  {
   "id": "poi_dg_wjy11",
   "name": "望江驿 11 号",
   "nodeFrom": "n_dg_bailianjing",
   "nodeTo": "n_dg_bailianjing",
   "padKm": 0.3,
   "themes": [
    "补给"
   ],
   "confidence": "verified",
   "location": {
    "lon": 121.495115,
    "lat": 31.195667
   },
   "note": "东岸滨江标准驿站（厕所/休息室/直饮水/售卖机/AED）；距步道 17m，沿线 12.20km 处",
   "source": "腾讯位置服务 POI（2026-10-15 实测坐标，GCJ→WGS 逆变换）"
  },
  {
   "id": "poi_dg_wjy12",
   "name": "望江驿 12 号",
   "nodeFrom": "n_dg_gaokexilu",
   "nodeTo": "n_dg_gaokexilu",
   "padKm": 0.3,
   "themes": [
    "补给"
   ],
   "confidence": "approx",
   "location": {
    "lon": 121.488673,
    "lat": 31.192029
   },
   "note": "东岸滨江标准驿站（厕所/休息室/直饮水/售卖机/AED）；距步道 0m，沿线 13.00km 处",
   "source": "邻站（11/13 号）沿线内插，待实勘"
  },
  {
   "id": "poi_dg_wjy13",
   "name": "望江驿 13 号",
   "nodeFrom": "n_dg_expo_park",
   "nodeTo": "n_dg_expo_park",
   "padKm": 0.3,
   "themes": [
    "补给"
   ],
   "confidence": "verified",
   "location": {
    "lon": 121.476703,
    "lat": 31.188087
   },
   "note": "东岸滨江标准驿站（厕所/休息室/直饮水/售卖机/AED）；距步道 41m，沿线 14.32km 处",
   "source": "腾讯位置服务 POI（2026-10-15 实测坐标，GCJ→WGS 逆变换）"
  },
  {
   "id": "poi_dg_wjy14",
   "name": "望江驿 14 号",
   "nodeFrom": "n_dg_expo_park",
   "nodeTo": "n_dg_expo_park",
   "padKm": 0.3,
   "themes": [
    "补给"
   ],
   "confidence": "verified",
   "location": {
    "lon": 121.472075,
    "lat": 31.187161
   },
   "note": "东岸滨江标准驿站（厕所/休息室/直饮水/售卖机/AED）；距步道 15m，沿线 14.85km 处",
   "source": "腾讯位置服务 POI（2026-10-15 实测坐标，GCJ→WGS 逆变换）"
  },
  {
   "id": "poi_dg_wjy15",
   "name": "望江驿 15 号",
   "nodeFrom": "n_dg_yaolonglu",
   "nodeTo": "n_dg_yaolonglu",
   "padKm": 0.3,
   "themes": [
    "补给"
   ],
   "confidence": "verified",
   "location": {
    "lon": 121.463814,
    "lat": 31.17587
   },
   "note": "东岸滨江标准驿站（厕所/休息室/直饮水/售卖机/AED）；距步道 5m，沿线 16.59km 处",
   "source": "腾讯位置服务 POI（2026-10-15 实测坐标，GCJ→WGS 逆变换）"
  },
  {
   "id": "poi_dg_wjy16",
   "name": "望江驿 16 号",
   "nodeFrom": "n_dg_yaohua",
   "nodeTo": "n_dg_yaohua",
   "padKm": 0.3,
   "themes": [
    "补给"
   ],
   "confidence": "verified",
   "location": {
    "lon": 121.467849,
    "lat": 31.165835
   },
   "note": "东岸滨江标准驿站（厕所/休息室/直饮水/售卖机/AED）；距步道 15m，沿线 17.84km 处",
   "source": "腾讯位置服务 POI（2026-10-15 实测坐标，GCJ→WGS 逆变换）"
  },
  {
   "id": "poi_dg_wjy17",
   "name": "望江驿 17 号",
   "nodeFrom": "n_dg_qiantan_friend",
   "nodeTo": "n_dg_qiantan_friend",
   "padKm": 0.3,
   "themes": [
    "补给"
   ],
   "confidence": "approx",
   "location": {
    "lon": 121.465965,
    "lat": 31.156768
   },
   "note": "东岸滨江标准驿站（厕所/休息室/直饮水/售卖机/AED）；距步道 0m，沿线 19.04km 处",
   "source": "邻站（16/18 号）沿线内插，待实勘"
  },
  {
   "id": "poi_dg_wjy18",
   "name": "望江驿 18 号",
   "nodeFrom": "n_dg_qiantan_leisure",
   "nodeTo": "n_dg_qiantan_leisure",
   "padKm": 0.3,
   "themes": [
    "补给"
   ],
   "confidence": "verified",
   "location": {
    "lon": 121.459682,
    "lat": 31.150793
   },
   "note": "东岸滨江标准驿站（厕所/休息室/直饮水/售卖机/AED）；距步道 9m，沿线 20.09km 处",
   "source": "腾讯位置服务 POI（2026-10-15 实测坐标，GCJ→WGS 逆变换）"
  },
  {
   "id": "poi_dg_wjy19",
   "name": "望江驿 19 号",
   "nodeFrom": "n_dg_qiantandadao",
   "nodeTo": "n_dg_qiantandadao",
   "padKm": 0.3,
   "themes": [
    "补给"
   ],
   "confidence": "verified",
   "location": {
    "lon": 121.455685,
    "lat": 31.147045
   },
   "note": "东岸滨江标准驿站（厕所/休息室/直饮水/售卖机/AED）；距步道 26m，沿线 20.73km 处",
   "source": "腾讯位置服务 POI（2026-10-15 实测坐标，GCJ→WGS 逆变换）"
  },
  {
   "id": "poi_dg_wjy20",
   "name": "望江驿 20 号",
   "nodeFrom": "n_dg_qiantandadao",
   "nodeTo": "n_dg_qiantandadao",
   "padKm": 0.3,
   "themes": [
    "补给"
   ],
   "confidence": "verified",
   "location": {
    "lon": 121.456485,
    "lat": 31.144698
   },
   "note": "东岸滨江标准驿站（厕所/休息室/直饮水/售卖机/AED）；距步道 13m，沿线 21.06km 处",
   "source": "腾讯位置服务 POI（2026-10-15 实测坐标，GCJ→WGS 逆变换）"
  },
  {
   "id": "poi_dg_wjy21",
   "name": "望江驿 21 号",
   "nodeFrom": "n_dg_manliyi",
   "nodeTo": "n_dg_manliyi",
   "padKm": 0.3,
   "themes": [
    "补给"
   ],
   "confidence": "verified",
   "location": {
    "lon": 121.459982,
    "lat": 31.139253
   },
   "note": "东岸滨江标准驿站（厕所/休息室/直饮水/售卖机/AED）；距步道 14m，沿线 21.88km 处",
   "source": "腾讯位置服务 POI（2026-10-15 实测坐标，GCJ→WGS 逆变换）"
  },
  {
   "id": "poi_dg_wjy22",
   "name": "望江驿 22 号",
   "nodeFrom": "n_dg_xupubridge",
   "nodeTo": "n_dg_xupubridge",
   "padKm": 0.3,
   "themes": [
    "补给"
   ],
   "confidence": "approx",
   "location": {
    "lon": 121.46662,
    "lat": 31.13083
   },
   "note": "东岸滨江标准驿站（厕所/休息室/直饮水/售卖机/AED）；距步道 0m，沿线 23.34km 处",
   "source": "邻站（21/23 号）沿线内插，待实勘"
  },
  {
   "id": "poi_dg_wjy23",
   "name": "望江驿 23 号",
   "nodeFrom": "n_dg_xupubridge",
   "nodeTo": "n_dg_xupubridge",
   "padKm": 0.3,
   "themes": [
    "补给"
   ],
   "confidence": "verified",
   "location": {
    "lon": 121.468329,
    "lat": 31.126224
   },
   "note": "东岸滨江标准驿站（厕所/休息室/直饮水/售卖机/AED）；距步道 16m，沿线 23.88km 处",
   "source": "腾讯位置服务 POI（2026-10-15 实测坐标，GCJ→WGS 逆变换）"
  },
  {
   "id": "poi_dg_lujiazui_skyline",
   "name": "陆家嘴天际线（隔江）",
   "nodeFrom": "n_dg_lujiazui_bend",
   "nodeTo": "n_dg_dongchanglu",
   "themes": [
    "夜景",
    "地标"
   ],
   "confidence": "verified",
   "note": "陆家嘴弯顶隔江观对岸楼群（东方明珠/上海中心方向）；夜间灯光与日间天际线",
   "source": "轨迹形态（浦西岸朝东视野）"
  },
  {
   "id": "poi_dg_1862",
   "name": "1862 船厂望江驿",
   "nodeFrom": "n_dg_yangjiadu",
   "nodeTo": "n_dg_yangjiadu",
   "padKm": 0.3,
   "themes": [
    "日落",
    "江景"
   ],
   "confidence": "approx",
   "note": "老白渡滨江段西向观江点（船厂1862艺术中心方向），项目记忆标注为最佳日落点",
   "source": "项目记忆（位置待勘校）"
  },
  {
   "id": "poi_dg_binjiang_sunset",
   "name": "东岸滨江日落段",
   "nodeFrom": "n_dg_lujiazui_bend",
   "nodeTo": "n_dg_xupubridge",
   "themes": [
    "日落",
    "江景"
   ],
   "confidence": "verified",
   "note": "浦江东岸朝西无遮挡，日落方向；弯顶以南全线均适宜",
   "source": "轨迹形态（朝向西侧黄浦江）"
  },
  {
   "id": "poi_dg_night",
   "name": "东岸夜景灯光带",
   "nodeFrom": "n_dg_yangpubridge",
   "nodeTo": "n_dg_nanpubridge",
   "themes": [
    "夜景"
   ],
   "confidence": "verified",
   "note": "2018 年东岸滨江大规模夜景改造；陆家嘴/其昌栈/东昌路段灯光集中",
   "source": "上海市政协新闻传播中心（2018 东岸夜景改造）"
  },
  {
   "id": "poi_dg_expo",
   "name": "世博公园·亩中山水园",
   "nodeFrom": "n_dg_expo_park",
   "nodeTo": "n_dg_expo_park",
   "padKm": 0.15,
   "themes": [
    "亲子",
    "地标"
   ],
   "confidence": "verified",
   "note": "世博公园滨江段 + 亩中山水园（OSM 31.1921,121.4908）；工业遗存更新样板",
   "source": "OSM leisure=park"
  },
  {
   "id": "poi_dg_houtan",
   "name": "后滩公园",
   "nodeFrom": "n_dg_houtan",
   "nodeTo": "n_dg_houtan",
   "padKm": 0.2,
   "themes": [
    "亲子",
    "地标"
   ],
   "confidence": "verified",
   "note": "后滩公园（世博后滩湿地，Photon 定位）；望江驿 13/14 号所在绿地",
   "source": "Photon；上观新闻 2024-02 望江驿点位表"
  },
  {
   "id": "poi_dg_qiantan",
   "name": "前滩休闲公园",
   "nodeFrom": "n_dg_qiantan_leisure",
   "nodeTo": "n_dg_qiantan_leisure",
   "padKm": 0.2,
   "themes": [
    "亲子",
    "地标"
   ],
   "confidence": "verified",
   "note": "前滩休闲公园（Photon 定位）；望江驿 18 号所在绿地",
   "source": "Photon；上观新闻 2024-02"
  },
  {
   "id": "poi_dg_qichangzhan_bridge",
   "name": "其昌栈桥",
   "nodeFrom": "n_dg_qichangzhan",
   "nodeTo": "n_dg_qichangzhan",
   "padKm": 0.1,
   "themes": [
    "地标"
   ],
   "confidence": "verified",
   "note": "2017 年底建成，主桥全长 340m、宽 5m；三道抬升跨越轮渡口与东方路隧道",
   "source": "上海市绿化市容局（黄浦江滨水空间宝藏路线）"
  },
  {
   "id": "poi_dg_ferry",
   "name": "轮渡体验（9 站）",
   "nodeFrom": "n_dg_minsheng",
   "nodeTo": "n_dg_nanmatou",
   "themes": [
    "轮渡",
    "江景"
   ],
   "confidence": "verified",
   "note": "东岸贯通穿越 9 个轮渡站（民生路/其昌栈/泰同栈/东昌路/杨家渡/塘桥/南码头等），官方建 12 座园桥跨越轮渡口打通断点；2 元轮渡可随时下岸",
   "source": "百度百科·浦东滨江（贯通工程）"
  },
  {
   "id": "poi_dg_bridges",
   "name": "四桥连珠（杨浦/南浦/卢浦/徐浦）",
   "nodeFrom": "n_dg_yangpubridge",
   "nodeTo": "n_dg_xupubridge",
   "themes": [
    "地标"
   ],
   "confidence": "verified",
   "note": "路线北起杨浦大桥、穿南浦大桥、过卢浦大桥、止徐浦大桥；步道自浦东侧桥下穿过",
   "source": "官方贯通口径 + 本路线节点"
  }
 ]
}
