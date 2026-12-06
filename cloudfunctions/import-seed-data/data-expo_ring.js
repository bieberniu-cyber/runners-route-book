// 本文件由 tools/export_miniprogram_data.py 自动生成，请勿手改
// 数据源：data/processed/expo-ring/nodes.json + data/processed/expo-ring/segments.json + data/pois/expo_ring.json
// 与云数据库导入数据保持同构：coordinates 为 [[lon, lat], ...]（GeoJSON 顺序）

module.exports = {
 "route": {
  "_id": "r_expo_ring",
  "routeId": "expo_ring",
  "name": "世博水环（官方六河链 · 白莲泾-大寨河-北界河-人民江-陈春港-三林塘港-小黄浦）",
  "routeType": "water_greenway",
  "totalKm": 31.45,
  "segCount": 22,
  "isLoop": true,
  "officialLengthKm": 22.3,
  "officialLengthNote": "官方批复（浦环〔2025〕108号二期 + 浦环〔2025〕13号一期）：世博水环全线自西向东顺时针经过白莲泾、大寨河、北界河、人民江、三林塘港、小黄浦6条河道，共计22.3公里，与黄浦江衔接成'O'字环形；涉及周家渡、南码头路、花木、东明路、北蔡、三林、康桥7个街镇，辐射约160万人口。一期（浦环〔2025〕13号，2025-06开工/2026-12建成，水线约10.3km）：白莲泾段(白莲泾园桥-锦绣路)、大寨河段(陈春路-高青路)、三林塘港及人民江段(云台路-锦绣路)、小黄浦段；区段四'前滩大道-黄浦江(友城公园)'。二期（浦环〔2025〕108号，2025-09开工/2027-06建成，水线约12.0km）：白莲泾段(东明路-南码头路、浦三路-东方丰甸苑、锦绣路-陈春路)3.1km、大寨河段(高青路-锦绣路)3.6km、三林塘港段(云台路-涵林路)4.1km、小黄浦段(华夏西路-前滩大道)1.2km；新建水中桥28处（白莲泾5/大寨河10/北界河2-康安路两侧/三林塘港8/小黄浦3）。北界河专题（浦生态基建〔2026〕19号）：北界河为规划支级河道，建设范围西起康意路、东至现状北界河，开挖疏拓231m，位于康桥镇与北蔡镇交界处。本路线为跑者版官方O字环闭环31.53km。v1→v5演进：v1(线性11.45km)→v2(线性11.25km)→v3(32.23km闭环)→v4(29.69km闭环，内陆链误用橙河w42967254+三林北港w42967272，用户2026-10-17反馈'走的是北界河和人民江')→v5(官方六河链重建；用户2026-10-19再反馈'这一段没有沿河'：北界河初版臆造Z形折向北(陆地)、人民江只走西臂，v5.1改沿康花路走廊至人民江东端、人民江完整走行——官方路线图结点处橙色之字形即人民江'<'字全貌)。六河链22.96km vs 官方22.3km（+2.9%）：白莲泾8.02+大寨河3.02+北界河1.52+人民江1.20+陈春港0.61+三林塘港4.85+小黄浦江南段3.75",
  "officialRingKm": null,
  "ringKm": 31.45,
  "binjiangKm": 0,
  "detourCorrectionKm": 0.0,
  "startNodeName": "滨江·白莲泾口步道",
  "source": {
   "gpx": "expo_ring_v5.gpx",
   "trackTotalKm": 31.53,
   "method": "anchor-snap + interpolated-placeholder",
   "authoring": "上岸过渡=滨江步道s15[10]→白莲泾入江口岸上点204m；白莲泾干流=w42967047[0:70]反两段（有名）；白莲泾支河=w995446938反两段（无名，官方白莲泾段锦绣路-陈春路方向）；白莲泾东北段=w42967124反（无名，官方白莲泾段上游）；大寨河=w42967153[0:19]反两段（v4误标'小黄浦干流'；华夏西路穿越点处OSM way稀疏已插入轨迹）；北界河=沿康花路走廊（OSM w101071126+w101071132，大寨河正南端向西南穿康安路、康意路直达康花河/人民江东端，全长1524m vs 官方反推1576m，-3%）三段，全程待勘校（规划支级河道，OSM未采、卫星图无现状水道，2026年浦生态基建〔2026〕19号开挖疏拓231m）；人民江东臂=w399460637反（无名drain，东端→三岔口486m）；人民江西臂=w399460636反（有名，三岔口→锦绣路顶点→陈春港口712m）——人民江完整走行1.198km，官方路线图结点处橙色之字形即此'<'字全貌；陈春港=w1118380541水面东条中心线cl[34:59]反（=OSM陈村港w219367323北段，官方名'陈春港(三林塘港-人民江)'）；三林塘港=w141889594[8:17]正(颈部→中段)+w42967346正(中段→南口)；陆上缺口2=三林塘港南口→小黄浦三林起点1.12km（待勘校）；小黄浦江南段=w831205508正（3.75km）；陆上缺口3=小黄浦口→滨江S22[12]0.38km（待勘校）；滨江=东岸n_dg_s22[0:12]反+s21~s16反+s15[10:12]反（共用）。闭环0m，接缝除人民江→陈春港22m、陈春港→三林塘港20m外均0m"
  },
  "generatedAt": "2026-12-04T12:19:02",
  "status": "open",
  "version": 1
 },
 "nodes": [
  {
   "_id": "n_ex_bj_pud",
   "name": "滨江·白莲泾口步道",
   "type": "waypoint",
   "location": {
    "lat": 31.19837,
    "lon": 121.49713
   },
   "snapKm": 0.0,
   "snapOffsetM": 0.0,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "起点/闭环点；黄浦江滨江步道拐点（东岸绿道s15[10]，与南浦水环滨江段同点位）；官方'黄浦江与白莲泾交汇处将建架空人行景观桥连接滨江步道和世博水环步道'，信号塔改造为地标；位置=东岸绿道节点",
   "access": {
    "score": 1,
    "note": "滨江步道节点；近6号线华丰路站(在建)729m/南码头渡口（轮渡2元）（OSM），建议与滨江连跑"
   }
  },
  {
   "_id": "n_ex_bld_hp",
   "name": "白莲泾·入江口（岸上）",
   "type": "bridge",
   "location": {
    "lat": 31.19653,
    "lon": 121.49738
   },
   "snapKm": 0.206,
   "snapOffsetM": 0.0,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "白莲泾入黄浦江口岸上点（OSM w42967047[70]）；白莲泾泵闸在此；v1位置[72]距江心0m在江面内，v2起退到岸上；位置=OSM way点",
   "access": {
    "score": 1,
    "note": "白莲泾入江口；近6号线华丰路站(在建)557m/7号线杨高南路站2.6km（OSM）；建议经黄浦江滨江/东岸绿道进出"
   }
  },
  {
   "_id": "n_ex_bld_mid",
   "name": "白莲泾·中段",
   "type": "waypoint",
   "location": {
    "lat": 31.1912,
    "lon": 121.5103
   },
   "snapKm": 2.299,
   "snapOffsetM": 3.4,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "白莲泾中段插值节点（OSM w42967047[35]）；官方八景'莲溪公园'方向；位置=OSM way 点",
   "access": {
    "score": 2,
    "note": "7号线高科西路站572m/临沂新村站579m（OSM）"
   }
  },
  {
   "_id": "n_ex_bld_e",
   "name": "白莲泾·东北口",
   "type": "bridge",
   "location": {
    "lat": 31.1991,
    "lon": 121.5303
   },
   "snapKm": 4.688,
   "snapOffsetM": 6.8,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "白莲泾干流东北端（接支河，接缝0m）；位置=OSM way端点",
   "access": {
    "score": 2,
    "note": "7号线锦绣路站1.16km（OSM）"
   }
  },
  {
   "_id": "n_ex_bld_de",
   "name": "白莲泾支河·中段",
   "type": "waypoint",
   "location": {
    "lat": 31.199985,
    "lon": 121.540048
   },
   "snapKm": 5.629,
   "snapOffsetM": 0.0,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "白莲泾支河中段插值节点（OSM w995446938[31]）；官方白莲泾段(锦绣路-陈春路)方向；位置=OSM way 点",
   "access": {
    "score": 2,
    "note": "7号线芳华路站752m（OSM）"
   }
  },
  {
   "_id": "n_ex_bld_sw",
   "name": "白莲泾·西南河网口",
   "type": "bridge",
   "location": {
    "lat": 31.1887,
    "lon": 121.545
   },
   "snapKm": 7.061,
   "snapOffsetM": 0.7,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "白莲泾支河/东北段(w42967124)/川杨河支河交汇（接缝0m）；官方白莲泾段上游终点方向；位置=OSM way端点",
   "access": {
    "score": 2,
    "note": "7号线芳华路站741m/北蔡站774m/锦绣路站897m（OSM）"
   }
  },
  {
   "_id": "n_ex_dzh_n",
   "name": "大寨河·北口（近陈春路）",
   "type": "bridge",
   "location": {
    "lat": 31.1784,
    "lon": 121.547
   },
   "snapKm": 8.231,
   "snapOffsetM": 6.1,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "白莲泾东北段南端/大寨河北端（接缝0m）；近陈春路（官方大寨河段陈春路-高青路北界）；v4误标'无名河·川杨河×小黄浦'已正名；位置=OSM way端点",
   "access": {
    "score": 2,
    "note": "13号线北蔡站425m/陈春路站672m（OSM）；白莲泾-川杨河-大寨河三河交汇（川杨杉影）"
   }
  },
  {
   "_id": "n_ex_dzh_gql",
   "name": "大寨河·高青路口",
   "type": "bridge",
   "location": {
    "lat": 31.16954,
    "lon": 121.54905
   },
   "snapKm": 9.226,
   "snapOffsetM": 6.6,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "大寨河×高青路（官方一期/二期大寨河段分界：陈春路-高青路 | 高青路-锦绣路）；位置=OSM way点(idx9)",
   "access": {
    "score": 2,
    "note": "13号线陈春路站946m（OSM）；大寨河一期/二期实施段分界"
   }
  },
  {
   "_id": "n_ex_dzh_hxr",
   "name": "大寨河·华夏西路口",
   "type": "bridge",
   "location": {
    "lat": 31.16465,
    "lon": 121.5506
   },
   "snapKm": 9.797,
   "snapOffsetM": 0.0,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "大寨河×华夏西路（穿越点已插入轨迹）；v4此节点误属'小黄浦·华夏西路-三林塘港'段；位置=道路穿越点",
   "access": {
    "score": 1,
    "note": "13号线康恒路站921m/陈春路站1.4km（OSM）"
   }
  },
  {
   "_id": "n_ex_dzh_s",
   "name": "大寨河·南端",
   "type": "bridge",
   "location": {
    "lat": 31.151984,
    "lon": 121.554357
   },
   "snapKm": 11.25,
   "snapOffsetM": 0.0,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "大寨河OSM南端（接北界河）；官方大寨河段(高青路-锦绣路)南界；v4此节点误标'小黄浦·华夏西路口'已正名；位置=OSM way端点",
   "access": {
    "score": 1,
    "note": "大寨河OSM南端（接北界河）；13号线康恒路站691m（OSM）；内陆节点，建议经大寨河段进出"
   }
  },
  {
   "_id": "n_ex_bjh_ka",
   "name": "北界河·康安路口",
   "type": "bridge",
   "location": {
    "lat": 31.15109,
    "lon": 121.5521
   },
   "snapKm": 11.623,
   "snapOffsetM": 0.0,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "北界河×康安路（水中桥，位于康花路走廊）；二期批复'北界河2处水中桥位于康安路两侧'；北界河为规划支级河道（规划河口宽15~37m），OSM未采、卫星图无现状连续水道，全段待勘校",
   "access": {
    "score": 1,
    "note": "北界河×康安路（水中桥）；13号线康恒路站702m（OSM）；北界河为规划河道待勘校，内陆节点"
   }
  },
  {
   "_id": "n_ex_bjh_ky",
   "name": "北界河·康意路口",
   "type": "bridge",
   "location": {
    "lat": 31.15057,
    "lon": 121.54935
   },
   "snapKm": 11.891,
   "snapOffsetM": 0.0,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "北界河×康意路（康花路走廊穿越点）；官方'水生态-北界河(康意路以东)'西界、2026年浦生态基建〔2026〕19号河道建设工程西端（西起康意路、东至现状北界河，开挖疏拓231m）",
   "access": {
    "score": 1,
    "note": "北界河×康意路；13号线康恒路站653m/11号线浦三路站1.39km（OSM）；内陆节点"
   }
  },
  {
   "_id": "n_ex_rmj_e",
   "name": "人民江·东端（近康花河）",
   "type": "bridge",
   "location": {
    "lat": 31.150284,
    "lon": 121.5458
   },
   "snapKm": 12.774,
   "snapOffsetM": 0.0,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "人民江OSM东端（w399460637[2]，北界河沿康花路走廊的接入点）；距康花河东端60m（康花河=陈村港西南延伸，官方未列入六河）；v5.1新增节点",
   "access": {
    "score": 1,
    "note": "人民江东端（北界河康花路走廊接入点）；近11号线浦三路站1.39km/13号线康恒路站1.4km（OSM）；内陆节点，建议经浦三路进出"
   }
  },
  {
   "_id": "n_ex_rmj_jx",
   "name": "人民江·锦绣路口",
   "type": "bridge",
   "location": {
    "lat": 31.156264,
    "lon": 121.541939
   },
   "snapKm": 13.536,
   "snapOffsetM": 0.0,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "人民江·锦绣路顶点（OSM w399460636[1]，锦绣路穿越点）；官方人民江段(三林塘港-锦绣路)东界、康桥镇'人民江(陈春港-锦绣路)'东端；人民江'<'字顶锋，北界河不经此点（v5.1改从东端进入）",
   "access": {
    "score": 1,
    "note": "人民江·锦绣路顶点（北界河接入点）；13号线康恒路站700m/11号线浦三路站739m（OSM）"
   }
  },
  {
   "_id": "n_ex_ccg_jx",
   "name": "陈春港·锦绣路口（人民江·陈春港口）",
   "type": "bridge",
   "location": {
    "lat": 31.15507,
    "lon": 121.53758
   },
   "snapKm": 13.972,
   "snapOffsetM": 0.1,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "人民江西端/陈春港东端（OSM w399460636[0]，接水面中心线22m）；官方'陈春港(三林塘港-人民江)'东端",
   "access": {
    "score": 2,
    "note": "11号线浦三路站319m（OSM）；人民江-陈春港-三林塘港三交接"
   }
  },
  {
   "_id": "n_ex_slt_n",
   "name": "三林塘港·颈部",
   "type": "bridge",
   "location": {
    "lat": 31.15562,
    "lon": 121.53186
   },
   "snapKm": 14.62,
   "snapOffsetM": 0.3,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "三林塘港颈部（w141889594[8]，三向水系：三林塘港自北来折西南、陈春港水面东条向东、陈村港向东南穿浦三路/御桥路）；官方三林塘港段(云台路-人民江)东界；v4路线从北口进入完全未经颈部，v5起改从颈部进入；位置=OSM way点",
   "access": {
    "score": 2,
    "note": "11号线浦三路站407m（OSM）；三林塘港颈部（三向水系），可作上岸点"
   }
  },
  {
   "_id": "n_ex_slt_m",
   "name": "三林塘港·中段",
   "type": "waypoint",
   "location": {
    "lat": 31.149,
    "lon": 121.5141
   },
   "snapKm": 16.469,
   "snapOffsetM": 2.8,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "三林塘港中段（近涵林路/云台路方向；w141889594[17]=w42967346[0]接缝0m）；位置=OSM way端点",
   "access": {
    "score": 2,
    "note": "11号线三林东站456m/华夏西路站490m/三林站711m（OSM）"
   }
  },
  {
   "_id": "n_ex_slt_s",
   "name": "三林塘港·南口",
   "type": "bridge",
   "location": {
    "lat": 31.1357,
    "lon": 121.4895
   },
   "snapKm": 19.466,
   "snapOffsetM": 3.3,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "三林塘港南端；官方小黄浦-涵林路段南界；位置=OSM way端点",
   "access": {
    "score": 1,
    "note": "三林塘港南口；近11号线凌兆新村站925m/三林南站974m（OSM）；建议经小黄浦/滨江段进出"
   }
  },
  {
   "_id": "n_ex_xhp_sl",
   "name": "小黄浦·三林起点",
   "type": "bridge",
   "location": {
    "lat": 31.1339,
    "lon": 121.4779
   },
   "snapKm": 20.588,
   "snapOffsetM": 3.1,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "小黄浦江南段（w831205508）起点；与三林塘港南口直线过渡1.12km（待勘校）；位置=OSM way端点",
   "access": {
    "score": 1,
    "note": "小黄浦三林起点；近11号线三林南站763m（OSM）；内陆节点，建议经滨江段进出"
   }
  },
  {
   "_id": "n_ex_xhp_riv",
   "name": "小黄浦·黄浦江口",
   "type": "bridge",
   "location": {
    "lat": 31.15976,
    "lon": 121.46384
   },
   "snapKm": 24.333,
   "snapOffsetM": 0.4,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "小黄浦入黄浦江口（前滩滨江）；官方'黄浦江-前滩大道'段北端；位置=OSM way端点",
   "access": {
    "score": 2,
    "note": "小黄浦黄浦江口；近7号线龙耀路站847m/8号线东方体育中心站1.4km(在建)（OSM）；接滨江步道"
   }
  },
  {
   "_id": "n_ex_bj_qt",
   "name": "滨江·前滩（小黄浦口）",
   "type": "waypoint",
   "location": {
    "lat": 31.15916,
    "lon": 121.46779
   },
   "snapKm": 24.714,
   "snapOffsetM": 0.0,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "滨江段南端（东岸绿道S22[12]）；与小黄浦口同纬度正东380m过渡；v3曾接S22[21]致折返打结，v4起修正；位置=东岸绿道节点",
   "access": {
    "score": 2,
    "note": "滨江·前滩（小黄浦口）；近8号线东方体育中心站869m(在建)/6号线高科西路站1.8km（OSM）"
   }
  },
  {
   "_id": "n_ex_bj_park",
   "name": "滨江·白莲泾公园",
   "type": "waypoint",
   "location": {
    "lat": 31.1963,
    "lon": 121.4951
   },
   "snapKm": 31.227,
   "snapOffsetM": 4.1,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "滨江段北端（东岸绿道白莲泾公园节点，官方八景莲溪公园方向）；位置=东岸绿道节点",
   "access": {
    "score": 1,
    "note": "滨江·白莲泾公园；近6号线华丰路站(在建)714m/4号线塘桥站1.7km/南码头渡口（轮渡）（OSM）"
   }
  }
 ],
 "segments": [
  {
   "_id": "n_ex_s01",
   "routeId": "expo_ring",
   "seq": 1,
   "fromNode": "n_ex_bj_pud",
   "toNode": "n_ex_bld_hp",
   "lengthKm": 0.205,
   "lengthDesign": 0.205,
   "lengthSource": "design_v5_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 3,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.49713,
      31.19837
     ],
     [
      121.497255,
      31.19745
     ],
     [
      121.49738,
      31.19653
     ]
    ]
   },
   "attributes": {
    "waterway": "上岸过渡（滨江步道→白莲泾岸上点）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "滨江·白莲泾口步道→白莲泾入江口岸上点（204m）；官方'黄浦江与白莲泾交汇处将建架空人行景观桥连接滨江步道和世博水环步道'"
   }
  },
  {
   "_id": "n_ex_s02",
   "routeId": "expo_ring",
   "seq": 2,
   "fromNode": "n_ex_bld_hp",
   "toNode": "n_ex_bld_mid",
   "lengthKm": 2.088,
   "lengthDesign": 2.088,
   "lengthSource": "design_v5_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 25,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.49738,
      31.19653
     ],
     [
      121.497621,
      31.196356
     ],
     [
      121.497809,
      31.195861
     ],
     [
      121.497727,
      31.195601
     ],
     [
      121.497834,
      31.19452
     ],
     [
      121.497942,
      31.19344
     ],
     [
      121.498049,
      31.192359
     ],
     [
      121.497878,
      31.191452
     ],
     [
      121.497707,
      31.190545
     ],
     [
      121.49778,
      31.190126
     ],
     [
      121.498522,
      31.189822
     ],
     [
      121.499264,
      31.189518
     ],
     [
      121.500116,
      31.188989
     ],
     [
      121.500969,
      31.188461
     ],
     [
      121.501821,
      31.187932
     ],
     [
      121.50207,
      31.18791
     ],
     [
      121.50322,
      31.188688
     ],
     [
      121.504027,
      31.189033
     ],
     [
      121.505095,
      31.189235
     ],
     [
      121.506164,
      31.189437
     ],
     [
      121.5068,
      31.189635
     ],
     [
      121.507503,
      31.189878
     ],
     [
      121.508344,
      31.190366
     ],
     [
      121.509186,
      31.190854
     ],
     [
      121.510336,
      31.191199
     ]
    ]
   },
   "attributes": {
    "waterway": "白莲泾（OSM w42967047 干流·下段）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "白莲泾入江口→白莲泾中段；官方白莲泾段（白莲泾园桥-锦绣路方向）；白莲泾泵闸/发射塔地标在此段"
   }
  },
  {
   "_id": "n_ex_s03",
   "routeId": "expo_ring",
   "seq": 3,
   "fromNode": "n_ex_bld_mid",
   "toNode": "n_ex_bld_e",
   "lengthKm": 2.387,
   "lengthDesign": 2.387,
   "lengthSource": "design_v5_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 23,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.510336,
      31.191199
     ],
     [
      121.510911,
      31.191368
     ],
     [
      121.512064,
      31.191947
     ],
     [
      121.513506,
      31.192356
     ],
     [
      121.514948,
      31.192766
     ],
     [
      121.515687,
      31.193137
     ],
     [
      121.516426,
      31.193507
     ],
     [
      121.517341,
      31.194569
     ],
     [
      121.518256,
      31.195631
     ],
     [
      121.519171,
      31.196694
     ],
     [
      121.520086,
      31.197756
     ],
     [
      121.521236,
      31.19802
     ],
     [
      121.522386,
      31.198284
     ],
     [
      121.523614,
      31.19838
     ],
     [
      121.524167,
      31.199155
     ],
     [
      121.52472,
      31.199931
     ],
     [
      121.524998,
      31.200093
     ],
     [
      121.525285,
      31.200049
     ],
     [
      121.526077,
      31.198982
     ],
     [
      121.526403,
      31.198762
     ],
     [
      121.527717,
      31.19889
     ],
     [
      121.529032,
      31.199019
     ],
     [
      121.530346,
      31.199147
     ]
    ]
   },
   "attributes": {
    "waterway": "白莲泾（OSM w42967047 干流·上段）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "白莲泾中段→东北口（接支河）"
   }
  },
  {
   "_id": "n_ex_s04",
   "routeId": "expo_ring",
   "seq": 4,
   "fromNode": "n_ex_bld_e",
   "toNode": "n_ex_bld_de",
   "lengthKm": 0.942,
   "lengthDesign": 0.942,
   "lengthSource": "design_v5_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 9,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.530346,
      31.199147
     ],
     [
      121.531508,
      31.199002
     ],
     [
      121.532669,
      31.198857
     ],
     [
      121.533795,
      31.198895
     ],
     [
      121.534921,
      31.198934
     ],
     [
      121.536124,
      31.19909
     ],
     [
      121.537328,
      31.199246
     ],
     [
      121.538688,
      31.199616
     ],
     [
      121.540048,
      31.199985
     ]
    ]
   },
   "attributes": {
    "waterway": "白莲泾支河（OSM 无名 w995446938 下段）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "白莲泾东北口→支河中段"
   }
  },
  {
   "_id": "n_ex_s05",
   "routeId": "expo_ring",
   "seq": 5,
   "fromNode": "n_ex_bld_de",
   "toNode": "n_ex_bld_sw",
   "lengthKm": 1.425,
   "lengthDesign": 1.425,
   "lengthSource": "design_v5_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 16,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.540048,
      31.199985
     ],
     [
      121.540808,
      31.199966
     ],
     [
      121.541128,
      31.199837
     ],
     [
      121.54151,
      31.199231
     ],
     [
      121.541655,
      31.198034
     ],
     [
      121.542342,
      31.197044
     ],
     [
      121.542471,
      31.195788
     ],
     [
      121.542724,
      31.194918
     ],
     [
      121.542977,
      31.194048
     ],
     [
      121.543548,
      31.192921
     ],
     [
      121.544119,
      31.191794
     ],
     [
      121.544205,
      31.191199
     ],
     [
      121.544071,
      31.190321
     ],
     [
      121.544196,
      31.189756
     ],
     [
      121.544466,
      31.189171
     ],
     [
      121.544994,
      31.188703
     ]
    ]
   },
   "attributes": {
    "waterway": "白莲泾支河（OSM 无名 w995446938 上段）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "支河中段→西南河网口；官方白莲泾段（锦绣路-陈春路方向）"
   }
  },
  {
   "_id": "n_ex_s06",
   "routeId": "expo_ring",
   "seq": 6,
   "fromNode": "n_ex_bld_sw",
   "toNode": "n_ex_dzh_n",
   "lengthKm": 1.164,
   "lengthDesign": 1.164,
   "lengthSource": "design_v5_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 10,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.544994,
      31.188703
     ],
     [
      121.544903,
      31.187834
     ],
     [
      121.544977,
      31.186787
     ],
     [
      121.54526,
      31.185583
     ],
     [
      121.545544,
      31.184378
     ],
     [
      121.545827,
      31.183174
     ],
     [
      121.54611,
      31.18197
     ],
     [
      121.546393,
      31.180766
     ],
     [
      121.546677,
      31.179561
     ],
     [
      121.54696,
      31.178357
     ]
    ]
   },
   "attributes": {
    "waterway": "白莲泾·东北段（OSM 无名 w42967124）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "西南河网口→大寨河北口；官方白莲泾段上游（锦绣路-陈春路）"
   }
  },
  {
   "_id": "n_ex_s07",
   "routeId": "expo_ring",
   "seq": 7,
   "fromNode": "n_ex_dzh_n",
   "toNode": "n_ex_dzh_gql",
   "lengthKm": 0.99,
   "lengthDesign": 0.99,
   "lengthSource": "design_v5_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 9,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.54696,
      31.178357
     ],
     [
      121.547188,
      31.177192
     ],
     [
      121.547416,
      31.176027
     ],
     [
      121.547645,
      31.174863
     ],
     [
      121.547873,
      31.173698
     ],
     [
      121.548101,
      31.172533
     ],
     [
      121.54841,
      31.171554
     ],
     [
      121.548719,
      31.170575
     ],
     [
      121.549028,
      31.169596
     ]
    ]
   },
   "attributes": {
    "waterway": "大寨河·上段（OSM 无名 w42967153）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "大寨河北口→高青路口；官方大寨河段(陈春路-高青路)（一期）；v4曾整段误标'小黄浦干流'"
   }
  },
  {
   "_id": "n_ex_s08",
   "routeId": "expo_ring",
   "seq": 8,
   "fromNode": "n_ex_dzh_gql",
   "toNode": "n_ex_dzh_hxr",
   "lengthKm": 0.567,
   "lengthDesign": 0.567,
   "lengthSource": "design_v5_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 5,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.549028,
      31.169596
     ],
     [
      121.549421,
      31.16836
     ],
     [
      121.549814,
      31.167123
     ],
     [
      121.550207,
      31.165886
     ],
     [
      121.5506,
      31.16465
     ]
    ]
   },
   "attributes": {
    "waterway": "大寨河·上段（续，高青路-华夏西路）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "大寨河高青路口→华夏西路口；官方大寨河段(高青路-锦绣路)北段（二期）"
   }
  },
  {
   "_id": "n_ex_s09",
   "routeId": "expo_ring",
   "seq": 9,
   "fromNode": "n_ex_dzh_hxr",
   "toNode": "n_ex_dzh_s",
   "lengthKm": 1.445,
   "lengthDesign": 1.445,
   "lengthSource": "design_v5_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 11,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.5506,
      31.16465
     ],
     [
      121.550976,
      31.163383
     ],
     [
      121.551351,
      31.162117
     ],
     [
      121.551727,
      31.16085
     ],
     [
      121.552103,
      31.159584
     ],
     [
      121.552479,
      31.158317
     ],
     [
      121.552854,
      31.15705
     ],
     [
      121.55323,
      31.155784
     ],
     [
      121.553606,
      31.154517
     ],
     [
      121.553981,
      31.153251
     ],
     [
      121.554357,
      31.151984
     ]
    ]
   },
   "attributes": {
    "waterway": "大寨河·下段（华夏西路-南端）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "大寨河华夏西路口→南端；官方大寨河段(高青路-锦绣路)南段（二期），南端接北界河（康花路走廊）"
   }
  },
  {
   "_id": "n_ex_s10",
   "routeId": "expo_ring",
   "seq": 10,
   "fromNode": "n_ex_dzh_s",
   "toNode": "n_ex_bjh_ka",
   "lengthKm": 0.373,
   "lengthDesign": 0.373,
   "lengthSource": "design_v5_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 5,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.554357,
      31.151984
     ],
     [
      121.555114,
      31.151829
     ],
     [
      121.554186,
      31.151571
     ],
     [
      121.553258,
      31.151314
     ],
     [
      121.5521,
      31.15109
     ]
    ]
   },
   "attributes": {
    "waterway": "北界河·大寨河-康安路（待勘校）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "大寨河S→康安路（373m，沿康花路走廊）；OSM未采（规划支级河道），按康花路走廊重建；水中桥康安路两侧"
   }
  },
  {
   "_id": "n_ex_s11",
   "routeId": "expo_ring",
   "seq": 11,
   "fromNode": "n_ex_bjh_ka",
   "toNode": "n_ex_bjh_ky",
   "lengthKm": 0.268,
   "lengthDesign": 0.268,
   "lengthSource": "design_v5_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 3,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.5521,
      31.15109
     ],
     [
      121.550725,
      31.15083
     ],
     [
      121.54935,
      31.15057
     ]
    ]
   },
   "attributes": {
    "waterway": "北界河·康安路-康意路（待勘校）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "康安路→康意路（268m）；官方'水生态-北界河(康意路以东)'；2026年河道建设工程西端"
   }
  },
  {
   "_id": "n_ex_s12",
   "routeId": "expo_ring",
   "seq": 12,
   "fromNode": "n_ex_bjh_ky",
   "toNode": "n_ex_rmj_e",
   "lengthKm": 0.883,
   "lengthDesign": 0.883,
   "lengthSource": "design_v5_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 8,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.54935,
      31.15057
     ],
     [
      121.548104,
      31.150329
     ],
     [
      121.546857,
      31.150087
     ],
     [
      121.545611,
      31.149846
     ],
     [
      121.544364,
      31.149604
     ],
     [
      121.543118,
      31.149363
     ],
     [
      121.544459,
      31.149824
     ],
     [
      121.5458,
      31.150284
     ]
    ]
   },
   "attributes": {
    "waterway": "北界河·康意路-人民江（待勘校）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "康意路→人民江东端（883m，沿康花路走廊西南段，经康花河东端）；北界河全长1524m vs 官方反推1576m（-3%）"
   }
  },
  {
   "_id": "n_ex_s13",
   "routeId": "expo_ring",
   "seq": 13,
   "fromNode": "n_ex_rmj_e",
   "toNode": "n_ex_rmj_jx",
   "lengthKm": 0.759,
   "lengthDesign": 0.759,
   "lengthSource": "design_v5_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 7,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.5458,
      31.150284
     ],
     [
      121.545386,
      31.151187
     ],
     [
      121.544972,
      31.15209
     ],
     [
      121.544214,
      31.153134
     ],
     [
      121.543455,
      31.154177
     ],
     [
      121.542697,
      31.15522
     ],
     [
      121.541939,
      31.156264
     ]
    ]
   },
   "attributes": {
    "waterway": "人民江·东臂（OSM 无名 w399460637）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "人民江东端→三岔口→锦绣路顶点（486m）；v5.1起完整走行（用户2026-10-19反馈'这一段没有沿河'——官方路线图结点处橙色之字形即人民江'<'字全貌）"
   }
  },
  {
   "_id": "n_ex_s14",
   "routeId": "expo_ring",
   "seq": 14,
   "fromNode": "n_ex_rmj_jx",
   "toNode": "n_ex_ccg_jx",
   "lengthKm": 0.436,
   "lengthDesign": 0.436,
   "lengthSource": "design_v5_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 4,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.541939,
      31.156264
     ],
     [
      121.540486,
      31.155866
     ],
     [
      121.539034,
      31.155468
     ],
     [
      121.537581,
      31.15507
     ]
    ]
   },
   "attributes": {
    "waterway": "人民江·西臂（OSM 有名 w399460636）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "锦绣路顶点→陈春港口（712m）；官方'人民江段(三林塘港-锦绣路)'、康桥镇'人民江(陈春港-锦绣路)'"
   }
  },
  {
   "_id": "n_ex_s15",
   "routeId": "expo_ring",
   "seq": 15,
   "fromNode": "n_ex_ccg_jx",
   "toNode": "n_ex_slt_n",
   "lengthKm": 0.649,
   "lengthDesign": 0.649,
   "lengthSource": "design_v5_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 9,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.537581,
      31.15507
     ],
     [
      121.53765,
      31.155257
     ],
     [
      121.53715,
      31.155835
     ],
     [
      121.5369,
      31.155905
     ],
     [
      121.535588,
      31.155842
     ],
     [
      121.534275,
      31.155778
     ],
     [
      121.532962,
      31.155714
     ],
     [
      121.53165,
      31.155651
     ],
     [
      121.53186,
      31.155617
     ]
    ]
   },
   "attributes": {
    "waterway": "陈春港（OSM 无名水面 w1118380541 东条中心线）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "人民江锦绣路口→三林塘港颈部（606m）；官方'陈春港(三林塘港-人民江)'，即OSM陈村港w219367323北段；康桥镇'北侧步道连接浦三路、南侧步道通向御桥路'"
   }
  },
  {
   "_id": "n_ex_s16",
   "routeId": "expo_ring",
   "seq": 16,
   "fromNode": "n_ex_slt_n",
   "toNode": "n_ex_slt_m",
   "lengthKm": 1.848,
   "lengthDesign": 1.848,
   "lengthSource": "design_v5_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 17,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.53186,
      31.155617
     ],
     [
      121.530671,
      31.155216
     ],
     [
      121.529483,
      31.154815
     ],
     [
      121.528294,
      31.154414
     ],
     [
      121.527105,
      31.154013
     ],
     [
      121.525825,
      31.153556
     ],
     [
      121.524546,
      31.153098
     ],
     [
      121.523266,
      31.152641
     ],
     [
      121.521986,
      31.152183
     ],
     [
      121.520706,
      31.151726
     ],
     [
      121.519427,
      31.151268
     ],
     [
      121.518147,
      31.150811
     ],
     [
      121.51721,
      31.150292
     ],
     [
      121.516272,
      31.149773
     ],
     [
      121.515335,
      31.149254
     ],
     [
      121.514708,
      31.14903
     ],
     [
      121.514129,
      31.149006
     ]
    ]
   },
   "attributes": {
    "waterway": "三林塘港·颈-中段（OSM 有名 w141889594）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "三林塘港颈部(idx8)→中段(idx17)；官方三林塘港段(云台路-人民江)方向"
   }
  },
  {
   "_id": "n_ex_s17",
   "routeId": "expo_ring",
   "seq": 17,
   "fromNode": "n_ex_slt_m",
   "toNode": "n_ex_slt_s",
   "lengthKm": 2.992,
   "lengthDesign": 2.992,
   "lengthSource": "design_v5_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 31,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.514129,
      31.149006
     ],
     [
      121.513282,
      31.148039
     ],
     [
      121.512227,
      31.147493
     ],
     [
      121.511173,
      31.146948
     ],
     [
      121.510188,
      31.145934
     ],
     [
      121.509526,
      31.145627
     ],
     [
      121.509123,
      31.144867
     ],
     [
      121.50897,
      31.144767
     ],
     [
      121.508222,
      31.144624
     ],
     [
      121.507755,
      31.144069
     ],
     [
      121.506648,
      31.14335
     ],
     [
      121.505519,
      31.142437
     ],
     [
      121.50439,
      31.141524
     ],
     [
      121.503768,
      31.141266
     ],
     [
      121.502474,
      31.140941
     ],
     [
      121.501478,
      31.140983
     ],
     [
      121.50055,
      31.140724
     ],
     [
      121.499622,
      31.140466
     ],
     [
      121.4987,
      31.140392
     ],
     [
      121.497433,
      31.139909
     ],
     [
      121.496165,
      31.139426
     ],
     [
      121.49564,
      31.139036
     ],
     [
      121.495115,
      31.138235
     ],
     [
      121.49459,
      31.137433
     ],
     [
      121.49416,
      31.136984
     ],
     [
      121.493019,
      31.13624
     ],
     [
      121.492051,
      31.135366
     ],
     [
      121.491332,
      31.135005
     ],
     [
      121.490786,
      31.134984
     ],
     [
      121.489843,
      31.135419
     ],
     [
      121.489467,
      31.13571
     ]
    ]
   },
   "attributes": {
    "waterway": "三林塘港·南段（OSM 有名 w42967346）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "三林塘港中段→南口；官方三林塘港段(小黄浦-涵林路)方向"
   }
  },
  {
   "_id": "n_ex_s18",
   "routeId": "expo_ring",
   "seq": 18,
   "fromNode": "n_ex_slt_s",
   "toNode": "n_ex_xhp_sl",
   "lengthKm": 1.122,
   "lengthDesign": 1.122,
   "lengthSource": "design_v5_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 9,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.489467,
      31.13571
     ],
     [
      121.488017,
      31.135485
     ],
     [
      121.486568,
      31.135261
     ],
     [
      121.485118,
      31.135036
     ],
     [
      121.483669,
      31.134811
     ],
     [
      121.482219,
      31.134587
     ],
     [
      121.48077,
      31.134362
     ],
     [
      121.479321,
      31.134138
     ],
     [
      121.477871,
      31.133913
     ]
    ]
   },
   "attributes": {
    "waterway": "陆上缺口2（三林塘港→小黄浦，待勘校）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "三林塘港南口→小黄浦三林起点1.12km直线过渡；官方三林塘港-小黄浦连接段，OSM未采"
   }
  },
  {
   "_id": "n_ex_s19",
   "routeId": "expo_ring",
   "seq": 19,
   "fromNode": "n_ex_xhp_sl",
   "toNode": "n_ex_xhp_riv",
   "lengthKm": 3.73,
   "lengthDesign": 3.73,
   "lengthSource": "design_v5_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 45,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.477871,
      31.133913
     ],
     [
      121.477069,
      31.134067
     ],
     [
      121.47585,
      31.134107
     ],
     [
      121.475552,
      31.13418
     ],
     [
      121.475315,
      31.134421
     ],
     [
      121.4751,
      31.135535
     ],
     [
      121.474886,
      31.136649
     ],
     [
      121.474671,
      31.137763
     ],
     [
      121.474302,
      31.138556
     ],
     [
      121.473933,
      31.13935
     ],
     [
      121.473778,
      31.140183
     ],
     [
      121.473622,
      31.141016
     ],
     [
      121.473728,
      31.141813
     ],
     [
      121.473834,
      31.14261
     ],
     [
      121.473776,
      31.143723
     ],
     [
      121.473857,
      31.144875
     ],
     [
      121.47373,
      31.145724
     ],
     [
      121.473439,
      31.146368
     ],
     [
      121.472911,
      31.147136
     ],
     [
      121.472383,
      31.147904
     ],
     [
      121.472229,
      31.148524
     ],
     [
      121.471936,
      31.149024
     ],
     [
      121.471734,
      31.150149
     ],
     [
      121.471532,
      31.151275
     ],
     [
      121.471355,
      31.15136
     ],
     [
      121.469987,
      31.151308
     ],
     [
      121.469884,
      31.150972
     ],
     [
      121.469697,
      31.150748
     ],
     [
      121.469118,
      31.150653
     ],
     [
      121.468558,
      31.150621
     ],
     [
      121.467988,
      31.150804
     ],
     [
      121.467166,
      31.151931
     ],
     [
      121.466344,
      31.153059
     ],
     [
      121.46627,
      31.153266
     ],
     [
      121.466335,
      31.153482
     ],
     [
      121.465877,
      31.154632
     ],
     [
      121.465905,
      31.154992
     ],
     [
      121.46626,
      31.155717
     ],
     [
      121.466615,
      31.156442
     ],
     [
      121.466587,
      31.156754
     ],
     [
      121.46641,
      31.157009
     ],
     [
      121.465971,
      31.157297
     ],
     [
      121.465262,
      31.158119
     ],
     [
      121.464552,
      31.15894
     ],
     [
      121.463843,
      31.159762
     ]
    ]
   },
   "attributes": {
    "waterway": "小黄浦江南段（OSM 有名 w831205508）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "小黄浦三林起点→黄浦江口3.75km；官方小黄浦段'黄浦江-前滩大道'主体"
   }
  },
  {
   "_id": "n_ex_s20",
   "routeId": "expo_ring",
   "seq": 20,
   "fromNode": "n_ex_xhp_riv",
   "toNode": "n_ex_bj_qt",
   "lengthKm": 0.382,
   "lengthDesign": 0.382,
   "lengthSource": "design_v5_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 4,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.463843,
      31.159762
     ],
     [
      121.465159,
      31.159561
     ],
     [
      121.466474,
      31.159361
     ],
     [
      121.46779,
      31.15916
     ]
    ]
   },
   "attributes": {
    "waterway": "陆上缺口3（小黄浦口→滨江步道，待勘校）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "小黄浦黄浦江口→滨江·前滩0.38km正东过渡"
   }
  },
  {
   "_id": "n_ex_s21",
   "routeId": "expo_ring",
   "seq": 21,
   "fromNode": "n_ex_bj_qt",
   "toNode": "n_ex_bj_park",
   "lengthKm": 6.496,
   "lengthDesign": 6.496,
   "lengthSource": "design_v5_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 78,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.46779,
      31.15916
     ],
     [
      121.46824,
      31.159895
     ],
     [
      121.467994,
      31.160609
     ],
     [
      121.467747,
      31.161324
     ],
     [
      121.467881,
      31.161453
     ],
     [
      121.468789,
      31.162077
     ],
     [
      121.468831,
      31.163298
     ],
     [
      121.468873,
      31.164519
     ],
     [
      121.468164,
      31.165371
     ],
     [
      121.46803,
      31.165625
     ],
     [
      121.467982,
      31.166376
     ],
     [
      121.467933,
      31.167127
     ],
     [
      121.467702,
      31.167541
     ],
     [
      121.467213,
      31.168095
     ],
     [
      121.466725,
      31.168648
     ],
     [
      121.466752,
      31.168967
     ],
     [
      121.466975,
      31.169629
     ],
     [
      121.467198,
      31.17029
     ],
     [
      121.467064,
      31.17086
     ],
     [
      121.466552,
      31.171793
     ],
     [
      121.46604,
      31.172725
     ],
     [
      121.465631,
      31.173316
     ],
     [
      121.465222,
      31.173907
     ],
     [
      121.464435,
      31.174945
     ],
     [
      121.463648,
      31.175982
     ],
     [
      121.46345,
      31.176883
     ],
     [
      121.463253,
      31.177784
     ],
     [
      121.463917,
      31.178787
     ],
     [
      121.463862,
      31.179291
     ],
     [
      121.463862,
      31.180028
     ],
     [
      121.463861,
      31.180765
     ],
     [
      121.464237,
      31.181444
     ],
     [
      121.465108,
      31.181696
     ],
     [
      121.465467,
      31.18243
     ],
     [
      121.466287,
      31.183362
     ],
     [
      121.467108,
      31.184294
     ],
     [
      121.467275,
      31.184581
     ],
     [
      121.468108,
      31.185097
     ],
     [
      121.468941,
      31.185612
     ],
     [
      121.470021,
      31.186221
     ],
     [
      121.470077,
      31.186641
     ],
     [
      121.470745,
      31.186847
     ],
     [
      121.471604,
      31.187245
     ],
     [
      121.471871,
      31.187349
     ],
     [
      121.472849,
      31.187424
     ],
     [
      121.473828,
      31.187498
     ],
     [
      121.473855,
      31.187722
     ],
     [
      121.4748,
      31.187935
     ],
     [
      121.47508,
      31.187821
     ],
     [
      121.4764,
      31.187971
     ],
     [
      121.477138,
      31.188122
     ],
     [
      121.477868,
      31.188518
     ],
     [
      121.478597,
      31.188914
     ],
     [
      121.4788,
      31.188997
     ],
     [
      121.480292,
      31.189264
     ],
     [
      121.480616,
      31.18923
     ],
     [
      121.481857,
      31.189138
     ],
     [
      121.48314,
      31.189489
     ],
     [
      121.484281,
      31.189695
     ],
     [
      121.485421,
      31.1899
     ],
     [
      121.485418,
      31.190199
     ],
     [
      121.485412,
      31.190796
     ],
     [
      121.486098,
      31.191057
     ],
     [
      121.486398,
      31.191472
     ],
     [
      121.487119,
      31.191703
     ],
     [
      121.487393,
      31.191582
     ],
     [
      121.488346,
      31.191913
     ],
     [
      121.489142,
      31.192234
     ],
     [
      121.489937,
      31.192556
     ],
     [
      121.490245,
      31.192537
     ],
     [
      121.490835,
      31.192276
     ],
     [
      121.491436,
      31.192915
     ],
     [
      121.492151,
      31.193332
     ],
     [
      121.492866,
      31.193749
     ],
     [
      121.493724,
      31.194364
     ],
     [
      121.49431,
      31.194926
     ],
     [
      121.494897,
      31.195487
     ],
     [
      121.495142,
      31.196292
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江滨江（与东岸绿道共用 · S22[0:12]~S16 反）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "滨江·前滩→白莲泾公园6.81km；官方'与黄浦江滨江步道形成滨水+滨江空间闭环'"
   }
  },
  {
   "_id": "n_ex_s22",
   "routeId": "expo_ring",
   "seq": 22,
   "fromNode": "n_ex_bj_park",
   "toNode": "n_ex_bj_pud",
   "lengthKm": 0.298,
   "lengthDesign": 0.298,
   "lengthSource": "design_v5_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 3,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.495142,
      31.196292
     ],
     [
      121.496136,
      31.197331
     ],
     [
      121.49713,
      31.19837
     ]
    ]
   },
   "attributes": {
    "waterway": "闭环段",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "滨江·白莲泾公园→回起点滨江·白莲泾口步道（s15[10:12]反）"
   }
  }
 ],
 "pois": [
  {
   "id": "poi_ex_lianxi",
   "name": "莲溪公园（白莲泾口）",
   "nodeFrom": "n_ex_bj_pud",
   "padKm": 0.2,
   "themes": [
    "亲子",
    "地标"
   ],
   "confidence": "approx",
   "note": "官方世博水环八景之一，位于白莲泾与黄浦江的交汇处，将白莲泾文化融入景观（莲花/莲叶/莲藕符号）；v2起点改为岸上步道节点，公园在步道西侧（OSM），位置待勘校",
   "source": "上观新闻/腾讯新闻 2025-07（世博水环八景）+ OSM"
  },
  {
   "id": "poi_ex_library",
   "name": "上海图书馆东馆",
   "nodeFrom": "n_ex_bld_e",
   "padKm": 1.0,
   "themes": [
    "地标",
    "亲子"
   ],
   "confidence": "verified",
   "note": "合欢路 300 号，2022 年开馆，建筑面积约 11.5 万㎡；位于白莲泾东侧",
   "source": "OSM Overpass 2026-10-15 + 公开信息"
  },
  {
   "id": "poi_ex_chuansha",
   "name": "川杨杉影（三河交汇）",
   "nodeFrom": "n_ex_dzh_n",
   "padKm": 0.0,
   "themes": [
    "地标",
    "亲子"
   ],
   "confidence": "verified",
   "note": "官方世博水环八景之一，位于白莲泾、川杨河、大寨河三河交汇处（OSM实测川杨河穿大寨河北端0m，即本节点）；设计融入林间体育与儿童活动设施，全龄友好；v4此节点误名'无名河·川杨河×小黄浦'，v5正名为大寨河·北口",
   "source": "上观新闻/腾讯新闻 2025-07 + OSM 川杨河 way869135480 2026-10-19 实测0m"
  },
  {
   "id": "poi_ex_qiantan",
   "name": "前滩太古里/东方体育中心",
   "nodeFrom": "n_ex_xhp_riv",
   "padKm": 0.5,
   "themes": [
    "补给",
    "地标"
   ],
   "confidence": "approx",
   "note": "终点区域近前滩太古里商圈与 6/8/11 号线东方体育中心站；跑后补给主选",
   "source": "公开信息（坐标待核）"
  },
  {
   "id": "poi_ex_binjiang",
   "name": "黄浦江滨江·前滩",
   "nodeFrom": "n_ex_bj_qt",
   "padKm": 1.2,
   "themes": [
    "江景",
    "日落"
   ],
   "confidence": "verified",
   "note": "前滩滨江（东岸绿道共线段），西向观江，5-9月日落方向；v5环线南半闭合点",
   "source": "OSM + 公开滨江信息 2026-10-15"
  },
  {
   "id": "poi_ex_jinqiao",
   "name": "锦绣前程（锦绣路·白莲泾）",
   "nodeFrom": "n_ex_bld_mid",
   "padKm": 0.5,
   "themes": [
    "地标"
   ],
   "confidence": "approx",
   "note": "官方世博水环八景之一，位于锦绣路白莲泾段；具体景点范围待勘校",
   "source": "腾讯新闻 2025-07（位置待勘校）"
  },
  {
   "id": "poi_ex_yuqi",
   "name": "御桥云湾（御桥·大寨河）",
   "nodeFrom": "n_ex_dzh_n",
   "padKm": 1.0,
   "themes": [
    "地标"
   ],
   "confidence": "approx",
   "note": "官方世博水环八景之一，位于北蔡御桥大寨河区域（近大寨河×御北路穿越点，v5节点序位8.7km处）；OSM未采大寨河具名段，位置待勘校",
   "source": "腾讯新闻 2025-07（位置待勘校）"
  },
  {
   "id": "poi_ex_sanlin",
   "name": "三林塘港（云台路-涵林路）",
   "nodeFrom": "n_ex_slt_m",
   "padKm": 0.0,
   "themes": [
    "地标"
   ],
   "confidence": "verified",
   "note": "官方世博水环6河之一，二期实施段云台路-涵林路4.1km；v5经陈春港从颈部(idx8)进入三林塘港（v4误从北口经橙河+三林北港进入，已修正）",
   "source": "浦环〔2025〕108号 + OSM 2026-10-19"
  },
  {
   "id": "poi_ex_qiantan_bj",
   "name": "前滩滨江（小黄浦口）",
   "nodeFrom": "n_ex_xhp_riv",
   "padKm": 0.5,
   "themes": [
    "江景",
    "日落"
   ],
   "confidence": "verified",
   "note": "小黄浦入黄浦江口（前滩滨江，官方小黄浦段黄浦江-前滩大道北端）；v5环线南半闭合点，接东岸绿道滨江步道",
   "source": "OSM 2026-10-19 + 浦环〔2025〕108号"
  },
  {
   "id": "poi_ex_yangguang",
   "name": "阳光三林（三林塘港段）",
   "nodeFrom": "n_ex_slt_m",
   "padKm": 0.5,
   "themes": [
    "地标",
    "亲子"
   ],
   "confidence": "approx",
   "note": "官方世博水环八景之一，位于三林地区中心/三林塘港段；具体景点范围待勘校",
   "source": "腾讯新闻 2025-07（位置待勘校）"
  },
  {
   "id": "poi_ex_luyin",
   "name": "绿茵逐浪（前滩第一湾）",
   "nodeFrom": "n_ex_xhp_riv",
   "padKm": 0.8,
   "themes": [
    "地标",
    "亲子",
    "江景"
   ],
   "confidence": "approx",
   "note": "官方世博水环八景之一，前滩核心区域绿地、黄浦江进入腹地的第一个滨水突岸，以水上运动为特色打造'逐浪前滩、水陆运动主题世博水环第一湾'；v5新增POI",
   "source": "上观新闻/腾讯新闻 2025-07（位置待勘校）"
  },
  {
   "id": "poi_ex_linpu",
   "name": "林浦莺飞（三林-浦江方向）",
   "nodeFrom": "n_ex_slt_s",
   "padKm": 1.0,
   "themes": [
    "地标",
    "江景"
   ],
   "confidence": "approx",
   "note": "官方世博水环八景之一，三林塘港南口→小黄浦→黄浦江方向（林浦莺飞取名三林+浦江）；v5新增POI，具体景点范围待勘校",
   "source": "腾讯新闻 2025-07（位置待勘校）"
  },
  {
   "id": "poi_ex_guyun",
   "name": "古韵新章（三林塘港段）",
   "nodeFrom": "n_ex_slt_m",
   "padKm": 1.2,
   "themes": [
    "地标",
    "亲子"
   ],
   "confidence": "approx",
   "note": "官方世博水环八景之一，三林塘港段（三林老街/云台路方向）；v5新增POI，具体景点范围待勘校",
   "source": "腾讯新闻 2025-07（位置待勘校）"
  }
 ]
}
