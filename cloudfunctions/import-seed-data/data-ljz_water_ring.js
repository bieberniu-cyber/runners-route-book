// 本文件由 tools/export_miniprogram_data.py 自动生成，请勿手改
// 数据源：data/processed/nodes.json + data/processed/segments.json + data/pois/ljz_water_ring.json
// 与云数据库导入数据保持同构：coordinates 为 [[lon, lat], ...]（GeoJSON 顺序）

module.exports = {
 "route": {
  "_id": "r_ljz_water_ring",
  "routeId": "ljz_water_ring",
  "name": "陆家嘴水环（环线 20.9km · 含东岸滨江衔接段）",
  "routeType": "greenway",
  "totalKm": 20.94,
  "segCount": 28,
  "isLoop": true,
  "officialLengthKm": null,
  "officialLengthNote": "",
  "officialRingKm": 12.5,
  "ringKm": 12.39,
  "binjiangKm": 8.55,
  "detourCorrectionKm": 0.463,
  "startNodeName": "世纪公园2号门（张家浜北畔）",
  "source": {
   "gpx": "20261007_ljz_ride_21km.gpx",
   "trackTotalKm": 21.4,
   "method": "anchor-snap + interpolated-placeholder",
   "authoring": null
  },
  "generatedAt": "2026-10-14T15:08:52",
  "status": "open",
  "version": 1
 },
 "nodes": [
  {
   "_id": "n_ljz_centurypark2",
   "name": "世纪公园2号门（张家浜北畔）",
   "type": "park_gate",
   "location": {
    "lat": 31.2228,
    "lon": 121.5479
   },
   "snapKm": 0.0,
   "snapOffsetM": 5.0,
   "confidence": "anchor",
   "note": "轨迹起终点（闭环）。用户 2026-10-13 确认：起点为世纪公园二号门；2026-10-16 用户要求节点勿设公园内，标注点北移至张家浜北岸（公园外），snapKm 不变",
   "access": {
    "score": 2,
    "note": "世纪公园二号门（花木路）"
   }
  },
  {
   "_id": "n_ljz_fangdianlu",
   "name": "芳甸路·张家浜",
   "type": "crossing",
   "location": {
    "lat": 31.223778,
    "lon": 121.555541
   },
   "snapKm": 0.957,
   "snapOffsetM": 1.6,
   "confidence": "anchor",
   "note": "芳甸路（secondary）×张家浜，路线平面相交（距轨迹1.6m）。过街入世纪公园东门",
   "access": {
    "score": 3,
    "note": "9号线芳甸路站"
   }
  },
  {
   "_id": "n_ljz_liushanlu",
   "name": "柳衫路",
   "type": "crossing",
   "location": {
    "lat": 31.223942,
    "lon": 121.563026
   },
   "snapKm": 2.018,
   "snapOffsetM": 1.6,
   "confidence": "anchor",
   "note": "柳衫路（residential）×路线平面相交（距轨迹2m）。居民区小路口"
  },
  {
   "_id": "n_ljz_luoshanlu_zjb",
   "name": "罗山路·张家浜",
   "type": "crossing",
   "location": {
    "lat": 31.225842,
    "lon": 121.566726
   },
   "snapKm": 2.436,
   "snapOffsetM": 0.4,
   "confidence": "anchor",
   "note": "罗山路（primary）×张家浜平面相交（距轨迹0.4m，含内环高架路共点）。罗山路全程两次跨越路线：此处张家浜段 + 4.01km三八河段"
  },
  {
   "_id": "n_ljz_shuiwuqiao",
   "name": "水舞桥（洋泾港×张家浜）",
   "type": "bridge",
   "location": {
    "lat": 31.226907,
    "lon": 121.568968
   },
   "snapKm": 2.695,
   "snapOffsetM": 3.1,
   "confidence": "anchor",
   "note": "2026-10-14 勘校：水舞桥位于洋泾港与张家浜两河交汇处（浦东政府网/静安政府网/腾讯/中国经济网多方证实），双塔单索面斜拉桥、C形平面、全长227m，桥南头浦开世纪珑墅北侧、北头上海瑞东医院南侧；本节点=桥东北头（轨迹东端折返点）。2024-06 建成，标志水环闭环。原1.20km插值节点位置有误已删除。官方：'沿张家浜向西，途经水舞桥、世纪公园、上海科技馆'"
  },
  {
   "_id": "n_ljz_jinxiudonglu",
   "name": "锦绣东路·三八河",
   "type": "bridge",
   "location": {
    "lat": 31.229768,
    "lon": 121.568588
   },
   "snapKm": 3.049,
   "snapOffsetM": 26.5,
   "confidence": "anchor",
   "note": "锦绣东路（secondary）跨三八河桥梁，路线从桥下经过（距轨迹26.5m）"
  },
  {
   "_id": "n_ljz_luoshanlu_sba",
   "name": "罗山路·三八河",
   "type": "crossing",
   "location": {
    "lat": 31.234729,
    "lon": 121.564042
   },
   "snapKm": 4.015,
   "snapOffsetM": 1.5,
   "confidence": "anchor",
   "note": "罗山路（primary，含内环高架路/trunk_link共点）×三八河平面相交（距轨迹1.5m）。罗山路至水舞桥段为官方布置的约2km月季花墙（腾讯2024，待勘校）"
  },
  {
   "_id": "n_ljz_sanbahe_mid",
   "name": "三八河中段",
   "type": "junction",
   "location": {
    "lat": 31.233633,
    "lon": 121.561527
   },
   "snapKm": 4.301,
   "snapOffsetM": null,
   "confidence": "interpolated",
   "note": "三八河两岸步道；官方报道无命名节点，占位待勘校。位于罗山路(4.01)—杨高中路(4.93)之间"
  },
  {
   "_id": "n_ljz_yanggaozhonglu",
   "name": "杨高中路（洋泾港起点）",
   "type": "bridge",
   "location": {
    "lat": 31.234383,
    "lon": 121.55563
   },
   "snapKm": 4.926,
   "snapOffsetM": 25.4,
   "confidence": "anchor",
   "note": "杨高中路（primary）×河道桥梁交点（距轨迹25m）。**三八河/洋泾港分界**：2005《浦东新区水务规划》'黄浦江-杨高路河段明确标注为洋泾港'；此处起为洋泾港"
  },
  {
   "_id": "n_ljz_lingshanlu",
   "name": "灵山路·洋泾港",
   "type": "bridge",
   "location": {
    "lat": 31.237588,
    "lon": 121.554549
   },
   "snapKm": 5.334,
   "snapOffsetM": 20.5,
   "confidence": "anchor",
   "note": "灵山路（residential）跨洋泾港桥梁，路线从桥下经过（距轨迹21m）"
  },
  {
   "_id": "n_ljz_yushanlu",
   "name": "羽山路·洋泾港",
   "type": "bridge",
   "location": {
    "lat": 31.240583,
    "lon": 121.553961
   },
   "snapKm": 5.789,
   "snapOffsetM": 0.3,
   "confidence": "anchor",
   "note": "羽山路（tertiary）×洋泾港河边交点（原泾羽园处，距河心约10m）。**本节点为原内陆'三八河·洋泾港交口'(31.2411,121.5549, 距河心121m)的河边替代**——用户2026-10-13查明：羽山路右岸断头路致轨迹绕行，河边直连按OSM河心线投影法预估扣减463m"
  },
  {
   "_id": "n_ljz_zhangyanglu",
   "name": "张杨路·洋泾港桥",
   "type": "bridge",
   "location": {
    "lat": 31.242315,
    "lon": 121.54999
   },
   "snapKm": 6.717,
   "snapOffsetM": 23.1,
   "confidence": "anchor",
   "note": "洋泾港上的过河桥（近 6 号线北洋泾路站）。OSM 张杨路×洋泾港河道交点；京电号绿地在桥附近（待勘校）",
   "access": {
    "score": 3,
    "note": "6号线北洋泾路站"
   }
  },
  {
   "_id": "n_ljz_boshanlu",
   "name": "博山路·洋泾港",
   "type": "bridge",
   "location": {
    "lat": 31.244669,
    "lon": 121.547515
   },
   "snapKm": 7.084,
   "snapOffsetM": 27.3,
   "confidence": "anchor",
   "note": "洋泾港上的过河桥。OSM 博山路×洋泾港河道交点；轨迹过桥点，过桥需注意机动车（待勘校）。洋泾镇路在此共点（相距<10m，不单设节点）"
  },
  {
   "_id": "n_ljz_pudongdadao",
   "name": "浦东大道·洋泾港",
   "type": "crossing",
   "location": {
    "lat": 31.249504,
    "lon": 121.54326
   },
   "snapKm": 7.839,
   "snapOffsetM": 2.0,
   "confidence": "anchor",
   "note": "浦东大道（primary）×路线平面相交（距轨迹2m，含浦东大道地道/北洋泾路共点）。浦东大道地道为过江隧道，路线从地道上方道路经过"
  },
  {
   "_id": "n_ljz_changyilu",
   "name": "昌邑路·洋泾港",
   "type": "bridge",
   "location": {
    "lat": 31.251331,
    "lon": 121.541455
   },
   "snapKm": 8.108,
   "snapOffsetM": 23.3,
   "confidence": "anchor",
   "note": "昌邑路（secondary）跨洋泾港桥梁，路线从桥下经过（距轨迹23m）"
  },
  {
   "_id": "n_ljz_minsheng_ferry",
   "name": "民生路渡口",
   "type": "ferry",
   "location": {
    "lat": 31.249704,
    "lon": 121.533711
   },
   "snapKm": 9.124,
   "snapOffsetM": 75.2,
   "confidence": "anchor",
   "note": "黄浦江民生路渡口（Photon 确认 ferry_terminal）。位于东岸滨江绿道，**非官方水环范围**；渡口在江边、绿道退界约 75m，节点按轨迹落点标注",
   "access": {
    "score": 1,
    "note": "民生路渡口（轮渡）"
   }
  },
  {
   "_id": "n_ljz_yangjing_port",
   "name": "黄浦江·洋泾港口",
   "type": "entrance",
   "location": {
    "lat": 31.247115,
    "lon": 121.525281
   },
   "snapKm": 10.005,
   "snapOffsetM": 2.5,
   "confidence": "anchor",
   "note": "**官方水环起点**（新华社：'以黄浦江洋泾港为起点'）。位置由①轨迹离开洋泾港河道贴东岸的过渡点 ②官方'水环+滨江≈20.6km'交叉验证推定（滨江段≈7.7km vs 官方隐含≈8.1km），待实地确认"
  },
  {
   "_id": "n_ljz_binjiang_north",
   "name": "陆家嘴滨江北段",
   "type": "landmark",
   "location": {
    "lat": 31.246852,
    "lon": 121.505286
   },
   "snapKm": 12.0,
   "snapOffsetM": null,
   "confidence": "interpolated",
   "note": "东岸绿道；**非官方水环范围**；占位待勘校"
  },
  {
   "_id": "n_ljz_lujiazui_bend",
   "name": "东方明珠·陆家嘴弯顶",
   "type": "landmark",
   "location": {
    "lat": 31.240286,
    "lon": 121.491083
   },
   "snapKm": 13.679,
   "snapOffsetM": 2.2,
   "confidence": "anchor",
   "note": "轨迹西端极值点；浦江东岸最西处（陆家嘴弯）；东方明珠方向"
  },
  {
   "_id": "n_ljz_dongchang_binjiang",
   "name": "东昌滨江中段",
   "type": "landmark",
   "location": {
    "lat": 31.227939,
    "lon": 121.503183
   },
   "snapKm": 15.703,
   "snapOffsetM": null,
   "confidence": "interpolated",
   "note": "东岸绿道；**非官方水环范围**；占位待勘校"
  },
  {
   "_id": "n_ljz_puminglu",
   "name": "浦明路（黄浦滨江）",
   "type": "crossing",
   "location": {
    "lat": 31.217081,
    "lon": 121.510354
   },
   "snapKm": 17.266,
   "snapOffsetM": 0.4,
   "confidence": "anchor",
   "note": "浦明路（secondary）×东岸滨江绿道平面相交（距轨迹0m）。此处尚在黄浦江滨江（张家浜口在其东侧约400m），非张家浜段；浦东南路/张家浜路在其北侧共点，由张家浜口节点覆盖"
  },
  {
   "_id": "n_ljz_zhangjiabang_port",
   "name": "黄浦江·张家浜口",
   "type": "entrance",
   "location": {
    "lat": 31.216686,
    "lon": 121.514408
   },
   "snapKm": 17.677,
   "snapOffsetM": 1.7,
   "confidence": "anchor",
   "note": "轨迹南端贴江点；官方水环终点（'至黄浦江张家浜'）。覆盖浦东南路/南北通道/张家浜路共点"
  },
  {
   "_id": "n_ljz_nanquanlu",
   "name": "南泉路·张家浜",
   "type": "crossing",
   "location": {
    "lat": 31.217979,
    "lon": 121.518647
   },
   "snapKm": 18.204,
   "snapOffsetM": 0.3,
   "confidence": "anchor",
   "note": "南泉路（tertiary）×路线平面相交（距轨迹1m）。官方彩叶段西端（待勘校）"
  },
  {
   "_id": "n_ljz_dongfanglu",
   "name": "东方路·张家浜",
   "type": "crossing",
   "location": {
    "lat": 31.221102,
    "lon": 121.524737
   },
   "snapKm": 18.988,
   "snapOffsetM": 0.4,
   "confidence": "anchor",
   "note": "东方路（secondary）×路线平面相交（距轨迹0m）。东方路浮岛栈桥在水环官方建设成效点位之列（腾讯2024；OSM该处tagged cycleway，浮岛栈桥位置待勘校）"
  },
  {
   "_id": "n_ljz_zhulinlu",
   "name": "竹林路",
   "type": "crossing",
   "location": {
    "lat": 31.221428,
    "lon": 121.529199
   },
   "snapKm": 19.437,
   "snapOffsetM": 1.4,
   "confidence": "anchor",
   "note": "竹林路（residential）×路线平面相交（距轨迹1m）"
  },
  {
   "_id": "n_ljz_jinxiufang",
   "name": "锦绣坊（锦延路）",
   "type": "landmark",
   "location": {
    "lat": 31.220087,
    "lon": 121.533054
   },
   "snapKm": 19.842,
   "snapOffsetM": 59.3,
   "confidence": "anchor",
   "note": "沿张家浜的 700m 商业街区（锦延路329号，近锦绣路，前身逸飞创意街），与上海科技馆隔河相望、世纪公园东南侧；跑者补给/咖啡点。坐标来源：OSM 锦延路数据吸附（用户 2026-10-13 两次要求补充此点）。覆盖杨高南路/杨高路地道/锦康路共点"
  },
  {
   "_id": "n_ljz_kejiguan",
   "name": "上海科技馆·秘境花园",
   "type": "landmark",
   "location": {
    "lat": 31.218879,
    "lon": 121.537306
   },
   "snapKm": 20.281,
   "snapOffsetM": 197.0,
   "confidence": "anchor",
   "note": "亲子/科普口袋公园（秘境花园在科技馆南侧）。用户 2026-10-13 确认：科技馆与轨迹步道**同在张家浜北岸**——吸附偏差≈197m 为科技馆园区到滨河步道的退界距离（世纪大道一侧），非过河。坐标来源：OSM 上海科技馆（世纪大道2000号）；与锦绣坊地理距离<1km（隔河相望），由插值升级为锚点"
  },
  {
   "_id": "n_ljz_jinxiulu",
   "name": "锦绣路·张家浜",
   "type": "crossing",
   "location": {
    "lat": 31.218164,
    "lon": 121.53978
   },
   "snapKm": 20.532,
   "snapOffsetM": 0.4,
   "confidence": "anchor",
   "note": "锦绣路（secondary）×路线平面相交（距轨迹0m）。世纪公园东南侧过街口"
  }
 ],
 "segments": [
  {
   "_id": "s_ljz_01",
   "routeId": "ljz_water_ring",
   "seq": 1,
   "fromNode": "n_ljz_centurypark2",
   "toNode": "n_ljz_fangdianlu",
   "lengthKm": 0.957,
   "lengthDesign": 0.957,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 0.957,
   "durationSec": 210,
   "movingSec": 210,
   "avgPaceSecPerKm": 219,
   "pauseSec": 0,
   "pointCount": 210,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.547473,
      31.222239
     ],
     [
      121.547319,
      31.221737
     ],
     [
      121.548589,
      31.22213766666667
     ],
     [
      121.549859,
      31.222538333333333
     ],
     [
      121.551129,
      31.222939
     ],
     [
      121.55240366666666,
      31.223456666666667
     ],
     [
      121.55367833333334,
      31.223974333333334
     ],
     [
      121.554953,
      31.224492
     ],
     [
      121.555138,
      31.224483
     ],
     [
      121.555345,
      31.224342
     ],
     [
      121.555541,
      31.223778
     ]
    ]
   },
   "attributes": {
    "waterway": "张家浜",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "张家浜东段步道；世纪公园二号门→芳甸路"
   }
  },
  {
   "_id": "s_ljz_02",
   "routeId": "ljz_water_ring",
   "seq": 2,
   "fromNode": "n_ljz_fangdianlu",
   "toNode": "n_ljz_liushanlu",
   "lengthKm": 1.061,
   "lengthDesign": 1.061,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 1.061,
   "durationSec": 281,
   "movingSec": 281,
   "avgPaceSecPerKm": 265,
   "pauseSec": 0,
   "pointCount": 282,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.555541,
      31.223778
     ],
     [
      121.555803,
      31.22252
     ],
     [
      121.555697,
      31.222363
     ],
     [
      121.555908,
      31.221187
     ],
     [
      121.555945,
      31.221366
     ],
     [
      121.556637,
      31.221492
     ],
     [
      121.557392,
      31.221801
     ],
     [
      121.55834899999999,
      31.222065999999998
     ],
     [
      121.559306,
      31.222331
     ],
     [
      121.560436,
      31.222771
     ],
     [
      121.561404,
      31.223005
     ],
     [
      121.562012,
      31.223289
     ],
     [
      121.563026,
      31.223942
     ]
    ]
   },
   "attributes": {
    "waterway": "张家浜",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "张家浜东段；芳甸路→柳衫路（居民区段）"
   }
  },
  {
   "_id": "s_ljz_03",
   "routeId": "ljz_water_ring",
   "seq": 3,
   "fromNode": "n_ljz_liushanlu",
   "toNode": "n_ljz_luoshanlu_zjb",
   "lengthKm": 0.418,
   "lengthDesign": 0.418,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 0.418,
   "durationSec": 102,
   "movingSec": 102,
   "avgPaceSecPerKm": 244,
   "pauseSec": 0,
   "pointCount": 103,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.563026,
      31.223942
     ],
     [
      121.563768,
      31.224145
     ],
     [
      121.564803,
      31.22476
     ],
     [
      121.5654705,
      31.225054
     ],
     [
      121.566138,
      31.225348
     ],
     [
      121.566726,
      31.225842
     ]
    ]
   },
   "attributes": {
    "waterway": "张家浜",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "张家浜东段；柳衫路→罗山路"
   }
  },
  {
   "_id": "s_ljz_04",
   "routeId": "ljz_water_ring",
   "seq": 4,
   "fromNode": "n_ljz_luoshanlu_zjb",
   "toNode": "n_ljz_shuiwuqiao",
   "lengthKm": 0.259,
   "lengthDesign": 0.259,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 0.259,
   "durationSec": 83,
   "movingSec": 83,
   "avgPaceSecPerKm": 320,
   "pauseSec": 0,
   "pointCount": 84,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.566726,
      31.225842
     ],
     [
      121.567444,
      31.22622
     ],
     [
      121.567736,
      31.226234
     ],
     [
      121.56868,
      31.226546
     ],
     [
      121.568924,
      31.226718
     ],
     [
      121.568968,
      31.226907
     ]
    ]
   },
   "attributes": {
    "waterway": "张家浜",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "张家浜东段；罗山路→水舞桥（洋泾港×张家浜交汇处，官方途经点）"
   }
  },
  {
   "_id": "s_ljz_05",
   "routeId": "ljz_water_ring",
   "seq": 5,
   "fromNode": "n_ljz_shuiwuqiao",
   "toNode": "n_ljz_jinxiudonglu",
   "lengthKm": 0.354,
   "lengthDesign": 0.354,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 0.354,
   "durationSec": 81,
   "movingSec": 81,
   "avgPaceSecPerKm": 229,
   "pauseSec": 0,
   "pointCount": 82,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.568968,
      31.226907
     ],
     [
      121.568863,
      31.22713
     ],
     [
      121.568349,
      31.22741
     ],
     [
      121.56824,
      31.227609
     ],
     [
      121.568588,
      31.229768
     ]
    ]
   },
   "attributes": {
    "waterway": "三八河",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "三八河（官方口径：三八河连接张家浜花段与洋泾港）；水舞桥→锦绣东路。注：OSM 将该段错标为洋泾港，按官方文件及2005水务规划归三八河"
   }
  },
  {
   "_id": "s_ljz_06",
   "routeId": "ljz_water_ring",
   "seq": 6,
   "fromNode": "n_ljz_jinxiudonglu",
   "toNode": "n_ljz_luoshanlu_sba",
   "lengthKm": 0.965,
   "lengthDesign": 0.965,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 0.965,
   "durationSec": 220,
   "movingSec": 220,
   "avgPaceSecPerKm": 228,
   "pauseSec": 0,
   "pointCount": 220,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.568588,
      31.229768
     ],
     [
      121.568645,
      31.230345
     ],
     [
      121.568386,
      31.230947
     ],
     [
      121.568217,
      31.23193
     ],
     [
      121.5675695,
      31.233701
     ],
     [
      121.566922,
      31.235472
     ],
     [
      121.566695,
      31.235607
     ],
     [
      121.566401,
      31.235635
     ],
     [
      121.565378,
      31.235315
     ],
     [
      121.56470999999999,
      31.235022
     ],
     [
      121.564042,
      31.234729
     ]
    ]
   },
   "attributes": {
    "waterway": "三八河",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "三八河；锦绣东路→罗山路（罗山路至水舞桥为官方约2km月季花墙段，待勘校）"
   }
  },
  {
   "_id": "s_ljz_07",
   "routeId": "ljz_water_ring",
   "seq": 7,
   "fromNode": "n_ljz_luoshanlu_sba",
   "toNode": "n_ljz_sanbahe_mid",
   "lengthKm": 0.287,
   "lengthDesign": 0.287,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 0.287,
   "durationSec": 67,
   "movingSec": 67,
   "avgPaceSecPerKm": 234,
   "pauseSec": 0,
   "pointCount": 67,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.564042,
      31.234729
     ],
     [
      121.563232,
      31.234502
     ],
     [
      121.562352,
      31.234427
     ],
     [
      121.56191,
      31.234122
     ],
     [
      121.561527,
      31.233633
     ]
    ]
   },
   "attributes": {
    "waterway": "三八河",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "三八河；罗山路→三八河中段"
   }
  },
  {
   "_id": "s_ljz_08",
   "routeId": "ljz_water_ring",
   "seq": 8,
   "fromNode": "n_ljz_sanbahe_mid",
   "toNode": "n_ljz_yanggaozhonglu",
   "lengthKm": 0.625,
   "lengthDesign": 0.625,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 0.625,
   "durationSec": 151,
   "movingSec": 151,
   "avgPaceSecPerKm": 242,
   "pauseSec": 0,
   "pointCount": 152,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.561527,
      31.233633
     ],
     [
      121.560996,
      31.233497
     ],
     [
      121.559705,
      31.233384
     ],
     [
      121.558867,
      31.233535
     ],
     [
      121.5578745,
      31.2334505
     ],
     [
      121.556882,
      31.233366
     ],
     [
      121.556344,
      31.233555
     ],
     [
      121.555984,
      31.233996
     ],
     [
      121.555807,
      31.234063
     ],
     [
      121.55563,
      31.234383
     ]
    ]
   },
   "attributes": {
    "waterway": "三八河",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "三八河；中段→杨高中路（三八河/洋泾港分界，2005水务规划口径）"
   }
  },
  {
   "_id": "s_ljz_09",
   "routeId": "ljz_water_ring",
   "seq": 9,
   "fromNode": "n_ljz_yanggaozhonglu",
   "toNode": "n_ljz_lingshanlu",
   "lengthKm": 0.408,
   "lengthDesign": 0.408,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 0.408,
   "durationSec": 103,
   "movingSec": 103,
   "avgPaceSecPerKm": 253,
   "pauseSec": 0,
   "pointCount": 102,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.55563,
      31.234383
     ],
     [
      121.555621,
      31.234557
     ],
     [
      121.55528,
      31.234921
     ],
     [
      121.555286,
      31.235457
     ],
     [
      121.555176,
      31.23581
     ],
     [
      121.554808,
      31.236402
     ],
     [
      121.554237,
      31.237021
     ],
     [
      121.554549,
      31.237588
     ]
    ]
   },
   "attributes": {
    "waterway": "洋泾港",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "洋泾港（2005水务规划：黄浦江-杨高路河段）；杨高中路→灵山路"
   }
  },
  {
   "_id": "s_ljz_10",
   "routeId": "ljz_water_ring",
   "seq": 10,
   "fromNode": "n_ljz_lingshanlu",
   "toNode": "n_ljz_yushanlu",
   "lengthKm": 0.455,
   "lengthDesign": 0.455,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 0.455,
   "durationSec": 157,
   "movingSec": 157,
   "avgPaceSecPerKm": 345,
   "pauseSec": 0,
   "pointCount": 158,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.554549,
      31.237588
     ],
     [
      121.554589,
      31.237792
     ],
     [
      121.554376,
      31.238475
     ],
     [
      121.554538,
      31.238614
     ],
     [
      121.555278,
      31.238901
     ],
     [
      121.55541,
      31.23906
     ],
     [
      121.555425,
      31.239365
     ],
     [
      121.554693,
      31.239974
     ],
     [
      121.553961,
      31.240583
     ]
    ]
   },
   "attributes": {
    "waterway": "洋泾港",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "洋泾港；灵山路→羽山路（沿河东岸）"
   }
  },
  {
   "_id": "s_ljz_11",
   "routeId": "ljz_water_ring",
   "seq": 11,
   "fromNode": "n_ljz_yushanlu",
   "toNode": "n_ljz_zhangyanglu",
   "lengthKm": 0.465,
   "lengthDesign": 0.465,
   "lengthSource": "gps_measured_20261007_detour_adj-463m",
   "gpsRawKm": 0.928,
   "durationSec": 404,
   "movingSec": 338,
   "avgPaceSecPerKm": 726,
   "pauseSec": 66,
   "pointCount": 337,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.553961,
      31.240583
     ],
     [
      121.553821,
      31.240436
     ],
     [
      121.553612,
      31.240585
     ],
     [
      121.553392,
      31.240707
     ],
     [
      121.553206,
      31.240759
     ],
     [
      121.553043,
      31.240777
     ],
     [
      121.552847,
      31.240776
     ],
     [
      121.552633,
      31.240788
     ],
     [
      121.552424,
      31.240841
     ],
     [
      121.552236,
      31.240931
     ],
     [
      121.552111,
      31.241023
     ],
     [
      121.551985,
      31.241154
     ],
     [
      121.551823,
      31.241372
     ],
     [
      121.551587,
      31.241628
     ],
     [
      121.551346,
      31.241859
     ],
     [
      121.551037,
      31.241994
     ],
     [
      121.5499,
      31.242509
     ],
     [
      121.550061,
      31.242436
     ],
     [
      121.550087,
      31.242278
     ]
    ]
   },
   "attributes": {
    "waterway": "洋泾港",
    "inOfficialRing": true,
    "waypoints": [
     "京电号绿地（近张杨路，待勘校）"
    ],
    "note": "洋泾港；羽山路河边节点→张杨路桥沿河直连（原内陆交口节点已删）。原 GPX 轨迹在羽山路右岸断头处绕行（用户 2026-10-13 查明）：河边点→内陆羽山路 spur→锯齿返回，按沿河直连预估扣减 463m（GPS 实测 928.3m → 直连 465.4m：河边 Spur 20.7m + OSM 河心线弧长 436.7m + 桥 Spur 8.0m，方法：OSM 洋泾港中心线投影法，见 tools/detour_analysis_v2.py）；段几何中段为 OSM 河心线采样直连，两端保留 GPS 实测点",
    "lengthCorrectionM": -463
   }
  },
  {
   "_id": "s_ljz_12",
   "routeId": "ljz_water_ring",
   "seq": 12,
   "fromNode": "n_ljz_zhangyanglu",
   "toNode": "n_ljz_boshanlu",
   "lengthKm": 0.367,
   "lengthDesign": 0.367,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 0.367,
   "durationSec": 111,
   "movingSec": 111,
   "avgPaceSecPerKm": 303,
   "pauseSec": 0,
   "pointCount": 112,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.54999,
      31.242315
     ],
     [
      121.5489405,
      31.2430345
     ],
     [
      121.547891,
      31.243754
     ],
     [
      121.547515,
      31.244669
     ]
    ]
   },
   "attributes": {
    "waterway": "洋泾港",
    "inOfficialRing": true,
    "waypoints": [
     "京电号绿地（近张杨路，待勘校）"
    ],
    "note": "洋泾港；张杨路桥→博山路"
   }
  },
  {
   "_id": "s_ljz_13",
   "routeId": "ljz_water_ring",
   "seq": 13,
   "fromNode": "n_ljz_boshanlu",
   "toNode": "n_ljz_pudongdadao",
   "lengthKm": 0.755,
   "lengthDesign": 0.755,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 0.755,
   "durationSec": 272,
   "movingSec": 272,
   "avgPaceSecPerKm": 360,
   "pauseSec": 0,
   "pointCount": 273,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.547515,
      31.244669
     ],
     [
      121.547398,
      31.245066
     ],
     [
      121.547163,
      31.24539
     ],
     [
      121.546913,
      31.245574
     ],
     [
      121.546278,
      31.245736
     ],
     [
      121.546108,
      31.245965
     ],
     [
      121.546393,
      31.245943
     ],
     [
      121.546436,
      31.246025
     ],
     [
      121.545547,
      31.24694
     ],
     [
      121.544651,
      31.247571
     ],
     [
      121.54395550000001,
      31.2485375
     ],
     [
      121.54326,
      31.249504
     ]
    ]
   },
   "attributes": {
    "waterway": "洋泾港",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "洋泾港；博山路→浦东大道"
   }
  },
  {
   "_id": "s_ljz_14",
   "routeId": "ljz_water_ring",
   "seq": 14,
   "fromNode": "n_ljz_pudongdadao",
   "toNode": "n_ljz_changyilu",
   "lengthKm": 0.269,
   "lengthDesign": 0.269,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 0.269,
   "durationSec": 57,
   "movingSec": 57,
   "avgPaceSecPerKm": 212,
   "pauseSec": 0,
   "pointCount": 58,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.54326,
      31.249504
     ],
     [
      121.542901,
      31.250044
     ],
     [
      121.542044,
      31.250893
     ],
     [
      121.541455,
      31.251331
     ]
    ]
   },
   "attributes": {
    "waterway": "洋泾港",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "洋泾港北段；浦东大道→昌邑路"
   }
  },
  {
   "_id": "s_ljz_15",
   "routeId": "ljz_water_ring",
   "seq": 15,
   "fromNode": "n_ljz_changyilu",
   "toNode": "n_ljz_minsheng_ferry",
   "lengthKm": 1.016,
   "lengthDesign": 1.016,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 1.016,
   "durationSec": 347,
   "movingSec": 347,
   "avgPaceSecPerKm": 342,
   "pauseSec": 0,
   "pointCount": 347,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.541455,
      31.251331
     ],
     [
      121.540991,
      31.251837
     ],
     [
      121.540233,
      31.253367
     ],
     [
      121.539351,
      31.253009
     ],
     [
      121.538982,
      31.252636
     ],
     [
      121.538223,
      31.2521405
     ],
     [
      121.537464,
      31.251645
     ],
     [
      121.536213,
      31.250998
     ],
     [
      121.534962,
      31.250351000000002
     ],
     [
      121.533711,
      31.249704
     ]
    ]
   },
   "attributes": {
    "waterway": "洋泾港→东岸滨江",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "洋泾港西北段；约 8.4km 处滨河绿道断头，轨迹绕行切入昌邑路/东岸绿道——尾段（→民生路渡口）实为黄浦滨江，官方河段归属待勘校"
   }
  },
  {
   "_id": "s_ljz_16",
   "routeId": "ljz_water_ring",
   "seq": 16,
   "fromNode": "n_ljz_minsheng_ferry",
   "toNode": "n_ljz_yangjing_port",
   "lengthKm": 0.881,
   "lengthDesign": 0.881,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 0.881,
   "durationSec": 307,
   "movingSec": 307,
   "avgPaceSecPerKm": 349,
   "pauseSec": 0,
   "pointCount": 308,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.533711,
      31.249704
     ],
     [
      121.533425,
      31.249372
     ],
     [
      121.532546,
      31.249038
     ],
     [
      121.531527,
      31.248783
     ],
     [
      121.530712,
      31.24828
     ],
     [
      121.52990750000001,
      31.2480395
     ],
     [
      121.529103,
      31.247799
     ],
     [
      121.52891,
      31.247868
     ],
     [
      121.528089,
      31.247735
     ],
     [
      121.527153,
      31.24752833333333
     ],
     [
      121.526217,
      31.247321666666668
     ],
     [
      121.525281,
      31.247115
     ]
    ]
   },
   "attributes": {
    "waterway": "东岸滨江",
    "inOfficialRing": false,
    "waypoints": [],
    "note": "东岸绿道；民生路渡口→洋泾港口（官方水环起点，位置待实地确认）"
   }
  },
  {
   "_id": "s_ljz_17",
   "routeId": "ljz_water_ring",
   "seq": 17,
   "fromNode": "n_ljz_yangjing_port",
   "toNode": "n_ljz_binjiang_north",
   "lengthKm": 1.996,
   "lengthDesign": 1.996,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 1.996,
   "durationSec": 494,
   "movingSec": 494,
   "avgPaceSecPerKm": 248,
   "pauseSec": 0,
   "pointCount": 495,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.525281,
      31.247115
     ],
     [
      121.524326,
      31.246965
     ],
     [
      121.52363,
      31.246479
     ],
     [
      121.522887,
      31.246313
     ],
     [
      121.522283,
      31.246325
     ],
     [
      121.521686,
      31.246574
     ],
     [
      121.521185,
      31.246627
     ],
     [
      121.520368,
      31.246513
     ],
     [
      121.519551,
      31.246399
     ],
     [
      121.519293,
      31.246262
     ],
     [
      121.51883,
      31.246189
     ],
     [
      121.518345,
      31.246447
     ],
     [
      121.517994,
      31.246497
     ],
     [
      121.517053,
      31.2464805
     ],
     [
      121.516112,
      31.246464
     ],
     [
      121.515563,
      31.246634
     ],
     [
      121.514772,
      31.2466595
     ],
     [
      121.513981,
      31.246685
     ],
     [
      121.512967,
      31.246229
     ],
     [
      121.5119505,
      31.24621975
     ],
     [
      121.51093399999999,
      31.2462105
     ],
     [
      121.5099175,
      31.24620125
     ],
     [
      121.508901,
      31.246192
     ],
     [
      121.508303,
      31.246516
     ],
     [
      121.507837,
      31.246548
     ],
     [
      121.507266,
      31.246859
     ],
     [
      121.506276,
      31.246855500000002
     ],
     [
      121.505286,
      31.246852
     ]
    ]
   },
   "attributes": {
    "waterway": "东岸滨江",
    "inOfficialRing": false,
    "waypoints": [],
    "note": "东岸绿道；官方水环范围外，滨江衔接段北端"
   }
  },
  {
   "_id": "s_ljz_18",
   "routeId": "ljz_water_ring",
   "seq": 18,
   "fromNode": "n_ljz_binjiang_north",
   "toNode": "n_ljz_lujiazui_bend",
   "lengthKm": 1.678,
   "lengthDesign": 1.678,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 1.678,
   "durationSec": 421,
   "movingSec": 421,
   "avgPaceSecPerKm": 251,
   "pauseSec": 0,
   "pointCount": 421,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.505286,
      31.246852
     ],
     [
      121.504829,
      31.24685
     ],
     [
      121.5039445,
      31.246667
     ],
     [
      121.50306,
      31.246484
     ],
     [
      121.502743,
      31.24621
     ],
     [
      121.502462,
      31.246129
     ],
     [
      121.501993,
      31.246185
     ],
     [
      121.501355,
      31.246086
     ],
     [
      121.501189,
      31.246015
     ],
     [
      121.50109,
      31.24579
     ],
     [
      121.500796,
      31.245989
     ],
     [
      121.500173,
      31.245801
     ],
     [
      121.499899,
      31.245555
     ],
     [
      121.499221,
      31.2453485
     ],
     [
      121.498543,
      31.245142
     ],
     [
      121.497442,
      31.245023
     ],
     [
      121.496747,
      31.244603
     ],
     [
      121.4956715,
      31.2442105
     ],
     [
      121.494596,
      31.243818
     ],
     [
      121.494197,
      31.24348
     ],
     [
      121.493775,
      31.243342
     ],
     [
      121.49307,
      31.242906
     ],
     [
      121.4922555,
      31.2422475
     ],
     [
      121.491441,
      31.241589
     ],
     [
      121.491297,
      31.24138
     ],
     [
      121.491083,
      31.240286
     ]
    ]
   },
   "attributes": {
    "waterway": "东岸滨江",
    "inOfficialRing": false,
    "waypoints": [],
    "note": "东岸绿道；向陆家嘴弯顶"
   }
  },
  {
   "_id": "s_ljz_19",
   "routeId": "ljz_water_ring",
   "seq": 19,
   "fromNode": "n_ljz_lujiazui_bend",
   "toNode": "n_ljz_dongchang_binjiang",
   "lengthKm": 2.024,
   "lengthDesign": 2.024,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 2.024,
   "durationSec": 599,
   "movingSec": 599,
   "avgPaceSecPerKm": 296,
   "pauseSec": 0,
   "pointCount": 600,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.491083,
      31.240286
     ],
     [
      121.491171,
      31.239796
     ],
     [
      121.491557,
      31.23895
     ],
     [
      121.491637,
      31.238406
     ],
     [
      121.491865,
      31.238025
     ],
     [
      121.492326,
      31.23779
     ],
     [
      121.492592,
      31.237798
     ],
     [
      121.493606,
      31.236818
     ],
     [
      121.494756,
      31.235939
     ],
     [
      121.494848,
      31.23582
     ],
     [
      121.494703,
      31.235619
     ],
     [
      121.494973,
      31.235806
     ],
     [
      121.495177,
      31.23578
     ],
     [
      121.4960125,
      31.235066
     ],
     [
      121.496848,
      31.234352
     ],
     [
      121.49738,
      31.234028
     ],
     [
      121.497658,
      31.233483
     ],
     [
      121.497545,
      31.23338
     ],
     [
      121.497385,
      31.233395
     ],
     [
      121.49735,
      31.233575
     ],
     [
      121.497499,
      31.233686
     ],
     [
      121.498171,
      31.233267
     ],
     [
      121.498893,
      31.232444
     ],
     [
      121.499265,
      31.232227
     ],
     [
      121.499378,
      31.231835
     ],
     [
      121.499743,
      31.231584
     ],
     [
      121.500565,
      31.230744
     ],
     [
      121.501387,
      31.229904
     ],
     [
      121.501763,
      31.229622
     ],
     [
      121.50242,
      31.22885
     ],
     [
      121.502721,
      31.228682
     ],
     [
      121.502844,
      31.228327
     ],
     [
      121.503183,
      31.227939
     ]
    ]
   },
   "attributes": {
    "waterway": "东岸滨江",
    "inOfficialRing": false,
    "waypoints": [],
    "note": "东岸绿道；陆家嘴弯顶→东昌滨江"
   }
  },
  {
   "_id": "s_ljz_20",
   "routeId": "ljz_water_ring",
   "seq": 20,
   "fromNode": "n_ljz_dongchang_binjiang",
   "toNode": "n_ljz_puminglu",
   "lengthKm": 1.563,
   "lengthDesign": 1.563,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 1.563,
   "durationSec": 902,
   "movingSec": 547,
   "avgPaceSecPerKm": 350,
   "pauseSec": 355,
   "pointCount": 540,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.503183,
      31.227939
     ],
     [
      121.503478,
      31.227235
     ],
     [
      121.503385,
      31.227132
     ],
     [
      121.50406,
      31.226777
     ],
     [
      121.504587,
      31.226138
     ],
     [
      121.504917,
      31.225954
     ],
     [
      121.5056275,
      31.2247555
     ],
     [
      121.506338,
      31.223557
     ],
     [
      121.506371,
      31.223069
     ],
     [
      121.50693050000001,
      31.22202
     ],
     [
      121.50749,
      31.220971
     ],
     [
      121.50800050000001,
      31.219581499999997
     ],
     [
      121.508511,
      31.218192
     ],
     [
      121.508333,
      31.217656
     ],
     [
      121.508422,
      31.217249
     ],
     [
      121.508538,
      31.217119
     ],
     [
      121.508849,
      31.217162
     ],
     [
      121.509548,
      31.2170745
     ],
     [
      121.510247,
      31.216987
     ],
     [
      121.510248,
      31.217095
     ],
     [
      121.510354,
      31.217081
     ]
    ]
   },
   "attributes": {
    "waterway": "东岸滨江",
    "inOfficialRing": false,
    "waypoints": [],
    "note": "东岸绿道；东昌滨江→浦明路（尚在黄浦江滨江，未到张家浜口）"
   }
  },
  {
   "_id": "s_ljz_21",
   "routeId": "ljz_water_ring",
   "seq": 21,
   "fromNode": "n_ljz_puminglu",
   "toNode": "n_ljz_zhangjiabang_port",
   "lengthKm": 0.411,
   "lengthDesign": 0.411,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 0.411,
   "durationSec": 126,
   "movingSec": 126,
   "avgPaceSecPerKm": 306,
   "pauseSec": 0,
   "pointCount": 127,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.510354,
      31.217081
     ],
     [
      121.510579,
      31.217066
     ],
     [
      121.510694,
      31.216851
     ],
     [
      121.51162550000001,
      31.2168495
     ],
     [
      121.512557,
      31.216848
     ],
     [
      121.513087,
      31.216924
     ],
     [
      121.513672,
      31.216699
     ],
     [
      121.514408,
      31.216686
     ]
    ]
   },
   "attributes": {
    "waterway": "东岸滨江",
    "inOfficialRing": false,
    "waypoints": [],
    "note": "东岸绿道；浦明路→黄浦江·张家浜口（官方水环终点）"
   }
  },
  {
   "_id": "s_ljz_22",
   "routeId": "ljz_water_ring",
   "seq": 22,
   "fromNode": "n_ljz_zhangjiabang_port",
   "toNode": "n_ljz_nanquanlu",
   "lengthKm": 0.527,
   "lengthDesign": 0.527,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 0.527,
   "durationSec": 198,
   "movingSec": 198,
   "avgPaceSecPerKm": 376,
   "pauseSec": 0,
   "pointCount": 199,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.514408,
      31.216686
     ],
     [
      121.514802,
      31.216823
     ],
     [
      121.515611,
      31.217527
     ],
     [
      121.516253,
      31.217534
     ],
     [
      121.516789,
      31.2174
     ],
     [
      121.517397,
      31.217463
     ],
     [
      121.517844,
      31.217164
     ],
     [
      121.518136,
      31.217154
     ],
     [
      121.518494,
      31.217422
     ],
     [
      121.51855,
      31.217961
     ],
     [
      121.518647,
      31.217979
     ]
    ]
   },
   "attributes": {
    "waterway": "张家浜",
    "inOfficialRing": true,
    "waypoints": [
     "东方路浮岛栈桥",
     "锦绣路—南泉路（官方彩叶段，待勘校）"
    ],
    "note": "张家浜西段；入江口→南泉路"
   }
  },
  {
   "_id": "s_ljz_23",
   "routeId": "ljz_water_ring",
   "seq": 23,
   "fromNode": "n_ljz_nanquanlu",
   "toNode": "n_ljz_dongfanglu",
   "lengthKm": 0.784,
   "lengthDesign": 0.784,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 0.784,
   "durationSec": 285,
   "movingSec": 285,
   "avgPaceSecPerKm": 364,
   "pauseSec": 0,
   "pointCount": 286,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.518647,
      31.217979
     ],
     [
      121.519111,
      31.21803
     ],
     [
      121.519743,
      31.217905
     ],
     [
      121.520527,
      31.21807
     ],
     [
      121.521405,
      31.217854
     ],
     [
      121.521814,
      31.217927
     ],
     [
      121.522722,
      31.2188
     ],
     [
      121.522969,
      31.219435
     ],
     [
      121.523213,
      31.219719
     ],
     [
      121.524071,
      31.220229
     ],
     [
      121.52441,
      31.220883
     ],
     [
      121.524737,
      31.221102
     ]
    ]
   },
   "attributes": {
    "waterway": "张家浜",
    "inOfficialRing": true,
    "waypoints": [
     "东方路浮岛栈桥"
    ],
    "note": "张家浜西段；南泉路→东方路（东方路浮岛栈桥为官方建设成效点位，位置待勘校）"
   }
  },
  {
   "_id": "s_ljz_24",
   "routeId": "ljz_water_ring",
   "seq": 24,
   "fromNode": "n_ljz_dongfanglu",
   "toNode": "n_ljz_zhulinlu",
   "lengthKm": 0.449,
   "lengthDesign": 0.449,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 0.449,
   "durationSec": 193,
   "movingSec": 193,
   "avgPaceSecPerKm": 430,
   "pauseSec": 0,
   "pointCount": 179,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.524737,
      31.221102
     ],
     [
      121.525446,
      31.221141
     ],
     [
      121.525478,
      31.221228
     ],
     [
      121.52614550000001,
      31.2214185
     ],
     [
      121.526813,
      31.221609
     ],
     [
      121.527672,
      31.221723
     ],
     [
      121.528073,
      31.22174
     ],
     [
      121.529199,
      31.221428
     ]
    ]
   },
   "attributes": {
    "waterway": "张家浜",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "张家浜西段；东方路→竹林路"
   }
  },
  {
   "_id": "s_ljz_25",
   "routeId": "ljz_water_ring",
   "seq": 25,
   "fromNode": "n_ljz_zhulinlu",
   "toNode": "n_ljz_jinxiufang",
   "lengthKm": 0.406,
   "lengthDesign": 0.406,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 0.406,
   "durationSec": 126,
   "movingSec": 126,
   "avgPaceSecPerKm": 310,
   "pauseSec": 0,
   "pointCount": 114,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.529199,
      31.221428
     ],
     [
      121.53023200000001,
      31.221042
     ],
     [
      121.531265,
      31.220656
     ],
     [
      121.531643,
      31.220418
     ],
     [
      121.53228,
      31.220426
     ],
     [
      121.533054,
      31.220087
     ]
    ]
   },
   "attributes": {
    "waterway": "张家浜",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "张家浜西段；竹林路→锦绣坊（与科技馆隔河相望）"
   }
  },
  {
   "_id": "s_ljz_26",
   "routeId": "ljz_water_ring",
   "seq": 26,
   "fromNode": "n_ljz_jinxiufang",
   "toNode": "n_ljz_kejiguan",
   "lengthKm": 0.438,
   "lengthDesign": 0.438,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 0.438,
   "durationSec": 135,
   "movingSec": 135,
   "avgPaceSecPerKm": 308,
   "pauseSec": 0,
   "pointCount": 126,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.533054,
      31.220087
     ],
     [
      121.534167,
      31.219584
     ],
     [
      121.534497,
      31.219603
     ],
     [
      121.535475,
      31.219328
     ],
     [
      121.535778,
      31.219333
     ],
     [
      121.536439,
      31.21918
     ],
     [
      121.536755,
      31.218975
     ],
     [
      121.537306,
      31.218879
     ]
    ]
   },
   "attributes": {
    "waterway": "张家浜",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "锦绣坊（南岸）↔科技馆（北岸）隔河相望<1km；本段轨迹沿北岸"
   }
  },
  {
   "_id": "s_ljz_27",
   "routeId": "ljz_water_ring",
   "seq": 27,
   "fromNode": "n_ljz_kejiguan",
   "toNode": "n_ljz_jinxiulu",
   "lengthKm": 0.251,
   "lengthDesign": 0.251,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 0.251,
   "durationSec": 66,
   "movingSec": 66,
   "avgPaceSecPerKm": 263,
   "pauseSec": 0,
   "pointCount": 67,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.537306,
      31.218879
     ],
     [
      121.537973,
      31.218667
     ],
     [
      121.53868,
      31.218577
     ],
     [
      121.53978,
      31.218164
     ]
    ]
   },
   "attributes": {
    "waterway": "张家浜",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "张家浜西段；科技馆→锦绣路"
   }
  },
  {
   "_id": "s_ljz_28",
   "routeId": "ljz_water_ring",
   "seq": 28,
   "fromNode": "n_ljz_jinxiulu",
   "toNode": "n_ljz_centurypark2",
   "lengthKm": 0.87,
   "lengthDesign": 0.87,
   "lengthSource": "gps_measured_20261007",
   "gpsRawKm": 0.87,
   "durationSec": 239,
   "movingSec": 239,
   "avgPaceSecPerKm": 275,
   "pauseSec": 0,
   "pointCount": 233,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.53978,
      31.218164
     ],
     [
      121.540274,
      31.218095
     ],
     [
      121.5406,
      31.218446
     ],
     [
      121.54179,
      31.219356
     ],
     [
      121.541958,
      31.219656
     ],
     [
      121.542807,
      31.220187
     ],
     [
      121.54366999999999,
      31.220573
     ],
     [
      121.544533,
      31.220959
     ],
     [
      121.54550866666666,
      31.221232
     ],
     [
      121.54648433333334,
      31.221505
     ],
     [
      121.54746,
      31.221778
     ]
    ]
   },
   "attributes": {
    "waterway": "张家浜",
    "inOfficialRing": true,
    "waypoints": [
     "芳甸路站（9号线，近世纪公园，待勘校）"
    ],
    "note": "张家浜西段；锦绣路→世纪公园二号门回到起点（闭环）"
   }
  }
 ],
 "pois": [
  {
   "id": "poi_shuiwuqiao",
   "name": "水舞桥",
   "nodeFrom": "n_ljz_shuiwuqiao",
   "themes": [
    "夜景",
    "地标"
   ],
   "confidence": "verified",
   "note": "双塔单索面斜拉桥、C 形平面、全长 227m；夜景照明四季变幻（桃夭/月白/赤金/松石），水环'点睛之笔'，2024-06 建成",
   "source": "浦东政府网 2024-05；静安政府网 2024-05"
  },
  {
   "id": "poi_pintu",
   "name": "拼图花园",
   "nodeFrom": "n_ljz_shuiwuqiao",
   "nodeTo": "n_ljz_shuiwuqiao",
   "padKm": 0.12,
   "themes": [
    "亲子",
    "花季"
   ],
   "confidence": "approx",
   "note": "张家浜开元曼居酒店南侧口袋公园，与水舞桥互为对景；樱花为主景树种",
   "source": "腾讯新闻 2024-10（位置约在水舞桥对岸，待勘校）"
  },
  {
   "id": "poi_yueji",
   "name": "月季花墙",
   "nodeFrom": "n_ljz_shuiwuqiao",
   "nodeTo": "n_ljz_luoshanlu_sba",
   "themes": [
    "花季"
   ],
   "confidence": "verified",
   "note": "罗山路至水舞桥段官方布置，全长约 2km（龙沙宝石、大游行等品种），浦东新区最长月季墙，4-5 月盛花期",
   "source": "腾讯新闻 2024-10"
  },
  {
   "id": "poi_jingdian",
   "name": "京电号绿地",
   "nodeFrom": "n_ljz_zhangyanglu",
   "nodeTo": "n_ljz_zhangyanglu",
   "padKm": 0.15,
   "themes": [
    "亲子"
   ],
   "confidence": "approx",
   "note": "口袋公园，近张杨路桥；京电号蒸汽机车纪念",
   "source": "节点备注（位置待勘校）"
  },
  {
   "id": "poi_jingyu",
   "name": "泾羽园",
   "nodeFrom": "n_ljz_yushanlu",
   "nodeTo": "n_ljz_yushanlu",
   "padKm": 0.1,
   "themes": [
    "亲子"
   ],
   "confidence": "approx",
   "note": "口袋公园，近羽山路过河点（2026-10-14 起不再单设路线节点）",
   "source": "节点备注（位置待勘校）"
  },
  {
   "id": "poi_lujiazui",
   "name": "陆家嘴天际线（隔江）",
   "nodeFrom": "n_ljz_binjiang_north",
   "nodeTo": "n_ljz_lujiazui_bend",
   "themes": [
    "夜景",
    "地标"
   ],
   "confidence": "verified",
   "note": "滨江北段隔江观陆家嘴楼群；夜间灯光与日间天际线",
   "source": "轨迹形态（滨江北段→弯顶区间）"
  },
  {
   "id": "poi_1862",
   "name": "1862 船厂望江驿",
   "nodeFrom": "n_ljz_dongchang_binjiang",
   "nodeTo": "n_ljz_dongchang_binjiang",
   "padKm": 0.3,
   "themes": [
    "日落",
    "江景"
   ],
   "confidence": "approx",
   "note": "老白渡滨江段西向观江点，项目记忆标注为最佳日落点",
   "source": "项目记忆（位置待勘校）"
  },
  {
   "id": "poi_binjiang_sunset",
   "name": "东岸滨江日落段",
   "nodeFrom": "n_ljz_lujiazui_bend",
   "nodeTo": "n_ljz_zhangjiabang_port",
   "themes": [
    "日落",
    "江景"
   ],
   "confidence": "verified",
   "note": "陆家嘴弯→张家浜口，浦江东岸朝西无遮挡，日落方向",
   "source": "轨迹形态（朝向西侧黄浦江）"
  },
  {
   "id": "poi_dongfang_fudao",
   "name": "东方路浮岛栈桥",
   "nodeFrom": "n_ljz_dongfanglu",
   "nodeTo": "n_ljz_dongfanglu",
   "padKm": 0.1,
   "themes": [
    "地标"
   ],
   "confidence": "approx",
   "note": "水环官方新建 1 座浮岛栈桥；OSM 该处 tagged cycleway，精确位置待勘校",
   "source": "腾讯新闻 2024-10"
  },
  {
   "id": "poi_jinxiufang",
   "name": "锦绣坊（锦延路）",
   "nodeFrom": "n_ljz_jinxiufang",
   "themes": [
    "补给"
   ],
   "confidence": "verified",
   "note": "沿张家浜 700m 商业街区（锦延路 329 号），咖啡/补给点",
   "source": "OSM 锦延路；用户 2026-10-13 补充"
  },
  {
   "id": "poi_kejiguan",
   "name": "上海科技馆",
   "nodeFrom": "n_ljz_kejiguan",
   "themes": [
    "亲子",
    "地标"
   ],
   "confidence": "verified",
   "note": "世纪大道 2000 号；与步道同岸（北岸），园区退界约 197m",
   "source": "OSM"
  },
  {
   "id": "poi_mijing",
   "name": "秘境花园",
   "nodeFrom": "n_ljz_kejiguan",
   "nodeTo": "n_ljz_kejiguan",
   "padKm": 0.12,
   "themes": [
    "亲子"
   ],
   "confidence": "verified",
   "note": "科技馆南侧亲子/科普口袋花园，水环官方建设成效点位",
   "source": "腾讯新闻 2024-10"
  },
  {
   "id": "poi_centurypark",
   "name": "世纪公园",
   "nodeFrom": "n_ljz_centurypark2",
   "themes": [
    "亲子",
    "地标"
   ],
   "confidence": "verified",
   "note": "城市公园；二号门（花木路）为实测起点；热门出发点",
   "source": "OSM；用户 2026-10-13 确认"
  },
  {
   "id": "poi_zhangjiabang_port",
   "name": "黄浦江·张家浜口",
   "nodeFrom": "n_ljz_zhangjiabang_port",
   "themes": [
    "江景"
   ],
   "confidence": "verified",
   "note": "官方水环终点，两江交汇视野",
   "source": "新华社走向描述"
  },
  {
   "id": "poi_yangjing_port",
   "name": "黄浦江·洋泾港口",
   "nodeFrom": "n_ljz_yangjing_port",
   "themes": [
    "江景"
   ],
   "confidence": "verified",
   "note": "官方水环起点",
   "source": "新华社走向描述"
  },
  {
   "id": "poi_minsheng",
   "name": "民生路渡口",
   "nodeFrom": "n_ljz_minsheng_ferry",
   "themes": [
    "轮渡",
    "江景"
   ],
   "confidence": "verified",
   "note": "黄浦江民生路渡口（Photon 确认 ferry_terminal）",
   "source": "OSM ferry_terminal"
  }
 ]
}
