// 本文件由 tools/export_miniprogram_data.py 自动生成，请勿手改
// 数据源：data/processed/nanpu-ring/nodes.json + data/processed/nanpu-ring/segments.json + data/pois/nanpu_ring.json
// 与云数据库导入数据保持同构：coordinates 为 [[lon, lat], ...]（GeoJSON 顺序）

module.exports = {
 "route": {
  "_id": "r_nanpu_ring",
  "routeId": "nanpu_ring",
  "name": "南浦水环（官方全要素 · 咸塘浜-王家浜-白莲泾-滨江-张家浜）",
  "routeType": "water_greenway",
  "totalKm": 15.66,
  "segCount": 13,
  "isLoop": true,
  "officialLengthKm": 2.6,
  "officialLengthNote": "官方批复（浦环〔2025〕239号，2025-12-31）：南浦水环包含咸塘浜和王家浜两条河道，北接花木路、西接白莲泾，新建岸线长约2.6km；沪浦发改城〔2026〕342号可研批复：南浦水环北起花木路、西至白莲泾，两岸实施长度约5km。东方网（2025-08-22）：南浦水环是'浦东五环'水脉的枢纽连接部分/水系'换乘站'，连接西侧黄浦江滨江、北侧陆家嘴水环张家浜段、南侧世博水环白莲泾段三大滨水区段，2027-06建成。本路线为跑者版官方全要素闭环（用户2026-10-16多次反馈迭代：v1线性/v2两条小河/v3无滨江张家浜/v4张家浜全程/v5汇合处直线+白莲泾打结均废弃）：按'枢纽连接部分'把所有共用段圈入——咸塘浜（1.89km，官方PD20919）+王家浜（0.76km，官方PD20917）+白莲泾支河与干流（6.10km，与世博水环共用的西边界）+黄浦江滨江（2.81km，与东岸绿道共用，白莲泾公园→浦电路渡口）+张家浜（3.59km，与陆家嘴水环共用的北边界，黄浦江口→锦绣路口，全程沿河）+北边界陆上（锦绣路南段/花木路），自测15.69km。用户2026-10-16 20:00指示：'张家浜与黄浦江汇合处的线没有沿着张家浜走，白莲泾公园附近有一个打结点'——v5的1.53km直线改为w12607007+w12081579沿张家浜河道，白莲泾干流接入点从入江口[72]改为滨江接入点[71]接s15步道拐点；用户2026-10-16 20:25指示：'张家浜与黄浦江交汇处又又打结点'——v6到浦电路渡口后折返289m与滨江步道平行靠近，v7改为滨江到s12[1]垂直离场切向张家浜河口；用户2026-10-16 20:36指示：'把黄浦江里那个点删掉，重新连接'——v8白莲泾干流退到岸上[70]（距江心406m）；用户2026-10-16 21:01指示：'还是有啊'——用黄浦江水面多边形（OSM w71118319/w71118583）射线法精判，w12607007[0] (31.21752,121.50590) 在江面内，v9改从岸上点[1] (31.21715,121.50969) 起，全环零江面点",
  "officialRingKm": null,
  "ringKm": 15.66,
  "binjiangKm": 0,
  "detourCorrectionKm": 0.0,
  "startNodeName": "咸塘浜·花木路口",
  "source": {
   "gpx": "nanpu_ring_v9.gpx",
   "trackTotalKm": 15.69,
   "method": "anchor-snap + interpolated-placeholder",
   "authoring": "咸塘浜=w11940402[0:28]反（官方镇管PD20919，腾讯POI花木路/牡丹路/樱花路/杜鹃路咸塘浜桥锚定）；王家浜=w12969422[0:31]反（官方镇管PD20917，v6误称'北支西支'）；白莲泾支河=w995446938[19:43]+干流=w42967047[0:71]（与世博水环共用的西边界，世博6河之一；[72]入江口距滨江步道228m且折返打结，取[71]滨江接入点）；黄浦江滨江=东岸绿道n_dg_s15[0:10]反+n_dg_s14/s13反+n_dg_s12[1:4]反（滨江接入点→南码头渡口→南浦大桥→塘桥→滨江·张家浜口南岸s12[1]，与东岸绿道共用；从s15[10]步道拐点起而非s15[12]白莲泾公园节点，消灭384m斜插打结；v7终点为s12[1]垂直离场，不到浦电路渡口，消灭折返打结）；陆上过渡=滨江·张家浜口南岸→张家浜河口219m（垂直过渡，OSM无连续步道，标待勘校）；张家浜河口段=w12607007（1675m，OSM无名canal）+w12081579（267m）沿张家浜河道（v5在此走1.53km直线横穿未沿河）；张家浜西段=w14929096[0:2]引段+陆家嘴水环verified段s_ljz_24~01[0:22]（浦电路→锦绣路×张家浜1.53km）；锦绣路南段=锦绣路南向链idx24→末（412m）；花木路=w1234594819（官方'北接花木路'边界）"
  },
  "generatedAt": "2026-12-04T12:19:01",
  "status": "open",
  "version": 1
 },
 "nodes": [
  {
   "_id": "n_np_xtb_m",
   "name": "咸塘浜·花木路口",
   "type": "bridge",
   "location": {
    "lat": 31.214,
    "lon": 121.5419
   },
   "snapKm": 0.0,
   "snapOffsetM": 6.2,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "起点/闭环点；咸塘浜北端（官方'北接花木路'）；近2号线世纪公园站530m；位置=OSM way端点",
   "access": {
    "score": 3,
    "note": "2号线世纪公园站 530m / 上海科技馆站 930m（OSM）"
   }
  },
  {
   "_id": "n_np_xtb_s",
   "name": "咸塘浜·南口",
   "type": "bridge",
   "location": {
    "lat": 31.1986,
    "lon": 121.5498
   },
   "snapKm": 1.894,
   "snapOffsetM": 6.1,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "咸塘浜南端接王家浜；位置=OSM way端点",
   "access": {
    "score": 3,
    "note": "7号线芳华路站 530m / 龙阳路站（7/18/磁浮）560m（OSM）"
   }
  },
  {
   "_id": "n_np_wjb_w",
   "name": "王家浜·西口",
   "type": "bridge",
   "location": {
    "lat": 31.1964,
    "lon": 121.5424
   },
   "snapKm": 2.656,
   "snapOffsetM": 2.9,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "王家浜西端（官方镇管 PD20917）接白莲泾支河；位置=OSM way端点",
   "access": {
    "score": 3,
    "note": "7号线芳华路站 340m（OSM）"
   }
  },
  {
   "_id": "n_np_bld_e",
   "name": "白莲泾·东北口",
   "type": "bridge",
   "location": {
    "lat": 31.1991,
    "lon": 121.5303
   },
   "snapKm": 4.114,
   "snapOffsetM": 6.8,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "白莲泾支河终点/干流起点（与世博水环共用）；位置=OSM way端点",
   "access": {
    "score": 1,
    "note": "7号线锦绣路站 1.3km（OSM）"
   }
  },
  {
   "_id": "n_np_bld_hp",
   "name": "白莲泾·滨江接入点",
   "type": "bridge",
   "location": {
    "lat": 31.19653,
    "lon": 121.49738
   },
   "snapKm": 8.596,
   "snapOffsetM": 0.5,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "白莲泾干流终点/滨江步道接入点（岸上，距黄浦江中心线406m）；用户2026-10-16指示'把黄浦江里那个点删掉'——v7位置[71]距江心249m落在江面，v8退到w42967047[70]岸上接入点，加204m过渡至滨江步道s15[10]拐点；位置=OSM way点",
   "access": {
    "score": 1,
    "note": "白莲泾滨江接入点；7号线杨高南路站2.5km，建议经滨江步道进出（OSM）"
   }
  },
  {
   "_id": "n_np_bj_nm",
   "name": "滨江·南码头渡口",
   "type": "ferry",
   "location": {
    "lat": 31.2047,
    "lon": 121.5019
   },
   "snapKm": 9.681,
   "snapOffsetM": 6.0,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "黄浦江滨江南段（与东岸绿道共用）；南码头轮渡站；位置=东岸绿道节点",
   "access": {
    "score": 2,
    "note": "南码头渡口（轮渡2元）+ 4号线南浦大桥站1.3km（OSM）"
   }
  },
  {
   "_id": "n_np_bj_npq",
   "name": "滨江·南浦大桥",
   "type": "bridge",
   "location": {
    "lat": 31.2065,
    "lon": 121.5037
   },
   "snapKm": 9.987,
   "snapOffsetM": 5.2,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "黄浦江滨江（与东岸绿道共用）；南浦大桥下；位置=东岸绿道节点",
   "access": {
    "score": 2,
    "note": "4号线南浦大桥站 1.0km（OSM）"
   }
  },
  {
   "_id": "n_np_bj_end",
   "name": "滨江·张家浜口南岸",
   "type": "waypoint",
   "location": {
    "lat": 31.21717,
    "lon": 121.50843
   },
   "snapKm": 11.362,
   "snapOffsetM": 0.6,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "滨江段终点/陆上过渡起点（东岸绿道s12[1]）；用户2026-10-16 20:25指示'张家浜与黄浦江交汇处又又打结点'——v7从s12[1]垂直离开切向张家浜河口，不再折返到浦电路渡口；位置=东岸绿道节点",
   "access": {
    "score": 1,
    "note": "滨江·张家浜口南岸；近4号线浦东大道站1.9km（OSM），建议与张家浜河口段连跑"
   }
  },
  {
   "_id": "n_np_zjb_hk",
   "name": "张家浜·黄浦江口",
   "type": "bridge",
   "location": {
    "lat": 31.21715,
    "lon": 121.50969
   },
   "snapKm": 11.482,
   "snapOffsetM": 0.0,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "张家浜入黄浦江口岸上起点（OSM w12607007[1]）；用户2026-10-16 21:01'还是有啊'——v7/v8位置w12607007[0] (31.21752,121.50590) 经黄浦江水面多边形射线法判定在江面内（运河中心线延伸入江），v9退到第一个岸上点[1] (31.21715,121.50969)；位置=OSM way点",
   "access": {
    "score": 1,
    "note": "张家浜入黄浦江口；近4号线浦东大道站1.9km/浦电路站2.0km（OSM），建议与滨江段连跑"
   }
  },
  {
   "_id": "n_np_zjb_w",
   "name": "张家浜·西口",
   "type": "bridge",
   "location": {
    "lat": 31.22003,
    "lon": 121.52412
   },
   "snapKm": 13.061,
   "snapOffsetM": 0.4,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "张家浜浦电路（与陆家嘴水环共用的北边界，近6号线浦电路站250m）；v5为(31.22,121.5241)近似值，v6改用w12081579末点=w14929096首点精确坐标；位置=OSM way端点",
   "access": {
    "score": 3,
    "note": "6号线浦电路站 250m（OSM，该站即因浦电路得名）"
   }
  },
  {
   "_id": "n_np_zjb_jxl",
   "name": "张家浜·锦绣路口",
   "type": "bridge",
   "location": {
    "lat": 31.21816,
    "lon": 121.53978
   },
   "snapKm": 14.714,
   "snapOffsetM": 0.4,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "张家浜西段终点/锦绣路×张家浜（v4曾继续向东到三八河口，用户指示只要西段）；位置=verified GPX idx22",
   "access": {
    "score": 2,
    "note": "2号线上海科技馆站 420m（OSM）；张家浜西段终点/锦绣路×张家浜"
   }
  },
  {
   "_id": "n_np_jxl_s",
   "name": "锦绣路·南段",
   "type": "waypoint",
   "location": {
    "lat": 31.21488,
    "lon": 121.53772
   },
   "snapKm": 15.129,
   "snapOffsetM": 0.6,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "锦绣路南段终点（近上海科技馆站780m/世纪公园东侧）；v4的'锦绣路中段'绕路已砍；位置=锦绣路 way点",
   "access": {
    "score": 2,
    "note": "2号线上海科技馆站 780m（OSM）；锦绣路南段终点（v4锦绣路中段绕路已砍）"
   }
  },
  {
   "_id": "n_np_hm_e",
   "name": "花木路·闭环点",
   "type": "bridge",
   "location": {
    "lat": 31.2132,
    "lon": 121.5415
   },
   "snapKm": 15.605,
   "snapOffsetM": 4.6,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "花木路东端（近起点，闭环88m）；位置=花木路 way端点",
   "access": {
    "score": 2,
    "note": "2号线世纪公园站 650m（OSM）"
   }
  }
 ],
 "segments": [
  {
   "_id": "n_np_s01",
   "routeId": "nanpu_ring",
   "seq": 1,
   "fromNode": "n_np_xtb_m",
   "toNode": "n_np_xtb_s",
   "lengthKm": 1.885,
   "lengthDesign": 1.885,
   "lengthSource": "design_v6_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 17,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.541855,
      31.21396
     ],
     [
      121.542346,
      31.212795
     ],
     [
      121.542838,
      31.211631
     ],
     [
      121.543329,
      31.210466
     ],
     [
      121.543821,
      31.209302
     ],
     [
      121.544312,
      31.208137
     ],
     [
      121.545017,
      31.207057
     ],
     [
      121.545722,
      31.205976
     ],
     [
      121.546427,
      31.204896
     ],
     [
      121.547132,
      31.203816
     ],
     [
      121.547316,
      31.203058
     ],
     [
      121.547501,
      31.202301
     ],
     [
      121.548045,
      31.201294
     ],
     [
      121.548265,
      31.200312
     ],
     [
      121.548884,
      31.199666
     ],
     [
      121.549503,
      31.199019
     ],
     [
      121.54983,
      31.198552
     ]
    ]
   },
   "attributes": {
    "waterway": "咸塘浜（官方镇管 PD20919 · OSM w11940402）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "花木路口→咸塘浜南口；v6 误称「花木沟」；腾讯 POI「花木路/牡丹路/樱花路/杜鹃路咸塘浜桥」四点锚定走向"
   }
  },
  {
   "_id": "n_np_s02",
   "routeId": "nanpu_ring",
   "seq": 2,
   "fromNode": "n_np_xtb_s",
   "toNode": "n_np_wjb_w",
   "lengthKm": 0.762,
   "lengthDesign": 0.762,
   "lengthSource": "design_v6_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 8,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.54983,
      31.198552
     ],
     [
      121.548634,
      31.19819
     ],
     [
      121.547439,
      31.197829
     ],
     [
      121.546837,
      31.197453
     ],
     [
      121.545796,
      31.197047
     ],
     [
      121.544415,
      31.196778
     ],
     [
      121.543861,
      31.19641
     ],
     [
      121.542423,
      31.196417
     ]
    ]
   },
   "attributes": {
    "waterway": "王家浜（官方镇管 PD20917 · OSM w12969422）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "咸塘浜南口→王家浜西口；官方南浦水环核心组成"
   }
  },
  {
   "_id": "n_np_s03",
   "routeId": "nanpu_ring",
   "seq": 3,
   "fromNode": "n_np_wjb_w",
   "toNode": "n_np_bld_e",
   "lengthKm": 1.457,
   "lengthDesign": 1.457,
   "lengthSource": "design_v6_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 15,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.542423,
      31.196417
     ],
     [
      121.542342,
      31.197044
     ],
     [
      121.541655,
      31.198034
     ],
     [
      121.54151,
      31.199231
     ],
     [
      121.541128,
      31.199837
     ],
     [
      121.540808,
      31.199966
     ],
     [
      121.540048,
      31.199985
     ],
     [
      121.538688,
      31.199616
     ],
     [
      121.537328,
      31.199246
     ],
     [
      121.536124,
      31.19909
     ],
     [
      121.534921,
      31.198934
     ],
     [
      121.533795,
      31.198895
     ],
     [
      121.532669,
      31.198857
     ],
     [
      121.531508,
      31.199002
     ],
     [
      121.530346,
      31.199147
     ]
    ]
   },
   "attributes": {
    "waterway": "白莲泾支河（与世博水环共用 · OSM 无名 w995446938）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "王家浜西口→白莲泾东北口；官方'西接白莲泾'，白莲泾为世博水环6河之一"
   }
  },
  {
   "_id": "n_np_s04",
   "routeId": "nanpu_ring",
   "seq": 4,
   "fromNode": "n_np_bld_e",
   "toNode": "n_np_bld_hp",
   "lengthKm": 4.474,
   "lengthDesign": 4.474,
   "lengthSource": "design_v6_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 48,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.530346,
      31.199147
     ],
     [
      121.529032,
      31.199019
     ],
     [
      121.527717,
      31.19889
     ],
     [
      121.526403,
      31.198762
     ],
     [
      121.526077,
      31.198982
     ],
     [
      121.525285,
      31.200049
     ],
     [
      121.524998,
      31.200093
     ],
     [
      121.52472,
      31.199931
     ],
     [
      121.524167,
      31.199155
     ],
     [
      121.523614,
      31.19838
     ],
     [
      121.522386,
      31.198284
     ],
     [
      121.521236,
      31.19802
     ],
     [
      121.520086,
      31.197756
     ],
     [
      121.519252,
      31.196778
     ],
     [
      121.518417,
      31.195799
     ],
     [
      121.517583,
      31.194821
     ],
     [
      121.516748,
      31.193843
     ],
     [
      121.516426,
      31.193507
     ],
     [
      121.515792,
      31.19314
     ],
     [
      121.514891,
      31.192799
     ],
     [
      121.51399,
      31.192457
     ],
     [
      121.513027,
      31.192202
     ],
     [
      121.512064,
      31.191947
     ],
     [
      121.510911,
      31.191368
     ],
     [
      121.510048,
      31.191111
     ],
     [
      121.509186,
      31.190854
     ],
     [
      121.508344,
      31.190366
     ],
     [
      121.507503,
      31.189878
     ],
     [
      121.506164,
      31.189437
     ],
     [
      121.505095,
      31.189235
     ],
     [
      121.504027,
      31.189033
     ],
     [
      121.50322,
      31.188688
     ],
     [
      121.50207,
      31.18791
     ],
     [
      121.501821,
      31.187932
     ],
     [
      121.501272,
      31.188211
     ],
     [
      121.500268,
      31.188865
     ],
     [
      121.499264,
      31.189518
     ],
     [
      121.498522,
      31.189822
     ],
     [
      121.49778,
      31.190126
     ],
     [
      121.497707,
      31.190545
     ],
     [
      121.497878,
      31.191452
     ],
     [
      121.498049,
      31.192359
     ],
     [
      121.497942,
      31.19344
     ],
     [
      121.497834,
      31.19452
     ],
     [
      121.497727,
      31.195601
     ],
     [
      121.497809,
      31.195861
     ],
     [
      121.497621,
      31.196356
     ],
     [
      121.497375,
      31.196529
     ]
    ]
   },
   "attributes": {
    "waterway": "白莲泾干流（与世博水环共用 · OSM w42967047）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "白莲泾东北口→滨江接入点（岸上）；用户2026-10-16 20:36指示'把黄浦江里那个点删掉，重新连接'——v7末点[71]距黄浦江中心线249m（地图上落在江面），v8退到[70]（距江心406m，明确在岸上），段末含204m上岸过渡接滨江步道s15[10]"
   }
  },
  {
   "_id": "n_np_s05",
   "routeId": "nanpu_ring",
   "seq": 5,
   "fromNode": "n_np_bld_hp",
   "toNode": "n_np_bj_nm",
   "lengthKm": 1.081,
   "lengthDesign": 1.081,
   "lengthSource": "design_v6_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 13,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.497375,
      31.196529
     ],
     [
      121.497253,
      31.19745
     ],
     [
      121.49713,
      31.19837
     ],
     [
      121.497624,
      31.199016
     ],
     [
      121.49849,
      31.199659
     ],
     [
      121.498757,
      31.200074
     ],
     [
      121.499006,
      31.200841
     ],
     [
      121.499817,
      31.201748
     ],
     [
      121.50035,
      31.202927
     ],
     [
      121.500822,
      31.203436
     ],
     [
      121.502022,
      31.204245
     ],
     [
      121.502074,
      31.204422
     ],
     [
      121.501943,
      31.204739
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江滨江·南段（与东岸绿道共用 · n_dg_s15[0:10] 反）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "滨江接入点→滨江·南码头渡口；官方'连接西侧黄浦江滨江'；从步道拐点起，白莲泾公园节点改作POI"
   }
  },
  {
   "_id": "n_np_s06",
   "routeId": "nanpu_ring",
   "seq": 6,
   "fromNode": "n_np_bj_nm",
   "toNode": "n_np_bj_npq",
   "lengthKm": 0.305,
   "lengthDesign": 0.305,
   "lengthSource": "design_v6_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 6,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.501943,
      31.204739
     ],
     [
      121.502079,
      31.205006
     ],
     [
      121.502907,
      31.20535
     ],
     [
      121.503736,
      31.205693
     ],
     [
      121.503847,
      31.206
     ],
     [
      121.503671,
      31.20654
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江滨江·中段（与东岸绿道共用 · n_dg_s14 反）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "南码头渡口→滨江·南浦大桥；东岸绿道共线段"
   }
  },
  {
   "_id": "n_np_s07",
   "routeId": "nanpu_ring",
   "seq": 7,
   "fromNode": "n_np_bj_npq",
   "toNode": "n_np_bj_end",
   "lengthKm": 1.37,
   "lengthDesign": 1.37,
   "lengthSource": "design_v6_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 20,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.503671,
      31.20654
     ],
     [
      121.504013,
      31.207173
     ],
     [
      121.504355,
      31.207807
     ],
     [
      121.503889,
      31.2086
     ],
     [
      121.504387,
      31.20946
     ],
     [
      121.504885,
      31.210321
     ],
     [
      121.505253,
      31.210627
     ],
     [
      121.505147,
      31.210965
     ],
     [
      121.505464,
      31.211637
     ],
     [
      121.505782,
      31.212309
     ],
     [
      121.506,
      31.212267
     ],
     [
      121.506447,
      31.213145
     ],
     [
      121.507154,
      31.21421
     ],
     [
      121.507557,
      31.214253
     ],
     [
      121.507751,
      31.214574
     ],
     [
      121.507898,
      31.214886
     ],
     [
      121.507871,
      31.215082
     ],
     [
      121.507645,
      31.215295
     ],
     [
      121.507939,
      31.216562
     ],
     [
      121.50843,
      31.217165
     ]
    ]
   },
   "attributes": {
    "waterway": "黄浦江滨江·北段（与东岸绿道共用 · n_dg_s13/s12 反）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "滨江·南浦大桥→塘桥渡口→滨江·张家浜口南岸；东岸绿道共线段；v6终点为浦电路渡口，v7改为s12[1]垂直离场（不到渡口，消灭折返打结）"
   }
  },
  {
   "_id": "n_np_s08",
   "routeId": "nanpu_ring",
   "seq": 8,
   "fromNode": "n_np_bj_end",
   "toNode": "n_np_zjb_hk",
   "lengthKm": 0.12,
   "lengthDesign": 0.12,
   "lengthSource": "design_v6_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 2,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.50843,
      31.217165
     ],
     [
      121.50969,
      31.21715
     ]
    ]
   },
   "attributes": {
    "waterway": "陆上·滨江转张家浜",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "滨江·张家浜口南岸→张家浜·黄浦江口岸上起点（120m垂直过渡，OSM无连续步道，标待勘校；v7/v8为219m到江面内的w12607007[0]，v9退到岸上点[1]）"
   }
  },
  {
   "_id": "n_np_s09",
   "routeId": "nanpu_ring",
   "seq": 9,
   "fromNode": "n_np_zjb_hk",
   "toNode": "n_np_zjb_w",
   "lengthKm": 1.579,
   "lengthDesign": 1.579,
   "lengthSource": "design_v6_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 22,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.50969,
      31.21715
     ],
     [
      121.510953,
      31.217064
     ],
     [
      121.512215,
      31.216977
     ],
     [
      121.513159,
      31.217087
     ],
     [
      121.513963,
      31.216831
     ],
     [
      121.514586,
      31.216785
     ],
     [
      121.514918,
      31.216959
     ],
     [
      121.515472,
      31.217446
     ],
     [
      121.51612,
      31.217601
     ],
     [
      121.517493,
      31.217546
     ],
     [
      121.517821,
      31.217319
     ],
     [
      121.518062,
      31.217298
     ],
     [
      121.518487,
      31.217693
     ],
     [
      121.51893,
      31.21785
     ],
     [
      121.519853,
      31.217702
     ],
     [
      121.520453,
      31.217895
     ],
     [
      121.520793,
      31.21787
     ],
     [
      121.521559,
      31.21762
     ],
     [
      121.52197,
      31.217768
     ],
     [
      121.522686,
      31.218523
     ],
     [
      121.523402,
      31.219278
     ],
     [
      121.524118,
      31.220033
     ]
    ]
   },
   "attributes": {
    "waterway": "张家浜河口段（OSM 无名 canal · w12607007+w12081579）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "张家浜岸上起点→浦电路（1.58km沿张家浜河道）；用户2026-10-16指示'汇合处线要沿张家浜走'，v6新增；用户2026-10-16 21:01'还是有啊'——w12607007[0] (31.21752,121.50590) 经黄浦江水面多边形射线法判定在江面内（运河中心线延伸入江），v9改从岸上点[1] (31.21715,121.50969) 起"
   }
  },
  {
   "_id": "n_np_s10",
   "routeId": "nanpu_ring",
   "seq": 10,
   "fromNode": "n_np_zjb_w",
   "toNode": "n_np_zjb_jxl",
   "lengthKm": 1.653,
   "lengthDesign": 1.653,
   "lengthSource": "design_v6_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 20,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.524118,
      31.220033
     ],
     [
      121.524544,
      31.220824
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
      121.526813,
      31.221609
     ],
     [
      121.528073,
      31.22174
     ],
     [
      121.529199,
      31.221428
     ],
     [
      121.530232,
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
      121.533223,
      31.220005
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
      121.536439,
      31.21918
     ],
     [
      121.536755,
      31.218975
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
    "waterway": "张家浜西段（与陆家嘴水环共用 · 引段+verified GPX）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "张家浜浦电路→锦绣路×张家浜；用户2026-10-16指示'张家浜只要西段'（v4全程5.15km砍为1.53km）；陆家嘴水环verified实测段（北边界，官方'连接北侧陆家嘴水环张家浜段'）"
   }
  },
  {
   "_id": "n_np_s11",
   "routeId": "nanpu_ring",
   "seq": 11,
   "fromNode": "n_np_zjb_jxl",
   "toNode": "n_np_jxl_s",
   "lengthKm": 0.413,
   "lengthDesign": 0.413,
   "lengthSource": "design_v6_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 5,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.53978,
      31.218164
     ],
     [
      121.539216,
      31.217368
     ],
     [
      121.538653,
      31.216573
     ],
     [
      121.538184,
      31.215729
     ],
     [
      121.537716,
      31.214884
     ]
    ]
   },
   "attributes": {
    "waterway": "锦绣路南段（OSM secondary 多 way）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "锦绣路×张家浜→锦绣路南段终点（412m）；用户指示'锦绣路右侧也不要'——中段w12654288绕路已砍"
   }
  },
  {
   "_id": "n_np_s12",
   "routeId": "nanpu_ring",
   "seq": 12,
   "fromNode": "n_np_jxl_s",
   "toNode": "n_np_hm_e",
   "lengthKm": 0.476,
   "lengthDesign": 0.476,
   "lengthSource": "design_v6_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 5,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.537716,
      31.214884
     ],
     [
      121.537445,
      31.214334
     ],
     [
      121.538812,
      31.213961
     ],
     [
      121.540178,
      31.213587
     ],
     [
      121.541545,
      31.213214
     ]
    ]
   },
   "attributes": {
    "waterway": "花木路（OSM secondary w1234594819）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "锦绣路南段→花木路闭环点；官方'北接花木路'边界"
   }
  },
  {
   "_id": "n_np_s13",
   "routeId": "nanpu_ring",
   "seq": 13,
   "fromNode": "n_np_hm_e",
   "toNode": "n_np_xtb_m",
   "lengthKm": 0.088,
   "lengthDesign": 0.088,
   "lengthSource": "design_v6_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 2,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.541545,
      31.213214
     ],
     [
      121.541855,
      31.21396
     ]
    ]
   },
   "attributes": {
    "waterway": "闭环段",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "花木路闭环点→回咸塘浜花木路口（88m）"
   }
  }
 ],
 "pois": [
  {
   "id": "poi_np_yinghua",
   "name": "樱花路咸塘浜桥",
   "nodeFrom": "n_np_xtb_m",
   "padKm": 0.3,
   "themes": [
    "花季"
   ],
   "confidence": "approx",
   "note": "樱花路跨咸塘浜桥位；花木街道樱花种植段，每年 3-4 月花期；POI 与 OSM 轨迹漂移约 300m，位置待勘校",
   "source": "腾讯 POI（v6 采集）"
  },
  {
   "id": "poi_np_mudan",
   "name": "牡丹路咸塘浜桥",
   "nodeFrom": "n_np_xtb_m",
   "padKm": 0.4,
   "themes": [
    "花季"
   ],
   "confidence": "approx",
   "note": "牡丹路跨咸塘浜桥位；花木街道牡丹种植段，春季花期；POI 与 OSM 轨迹漂移约 300m，位置待勘校",
   "source": "腾讯 POI（v6 采集）"
  },
  {
   "id": "poi_np_dujuan",
   "name": "杜鹃路咸塘浜桥",
   "nodeFrom": "n_np_xtb_s",
   "padKm": 0.1,
   "themes": [
    "花季"
   ],
   "confidence": "approx",
   "note": "杜鹃路跨咸塘浜桥位；花木街道杜鹃种植段，春季花期；POI 与 OSM 轨迹漂移约 300m，位置待勘校",
   "source": "腾讯 POI（v6 采集）"
  },
  {
   "id": "poi_np_centurypark",
   "name": "世纪公园（2号门方向）",
   "nodeFrom": "n_np_xtb_m",
   "padKm": 0.5,
   "themes": [
    "亲子",
    "地标",
    "补给"
   ],
   "confidence": "verified",
   "note": "起点近世纪公园，2号门方向约800m；2号线世纪公园站530m",
   "source": "OSM + 公开游园信息 2026-10-16"
  },
  {
   "id": "poi_np_maglev",
   "name": "龙阳路站（磁浮+地铁枢纽）",
   "nodeFrom": "n_np_xtb_s",
   "padKm": 0.5,
   "themes": [
    "地标",
    "补给"
   ],
   "confidence": "verified",
   "note": "7/18 号线与磁浮列车始发换乘枢纽，距咸塘浜南口约560m；跑后磁浮直达浦东机场",
   "source": "OSM Overpass 2026-10-15"
  },
  {
   "id": "poi_np_nanmatou",
   "name": "南码头渡口（轮渡）",
   "nodeFrom": "n_np_bj_nm",
   "padKm": 0.0,
   "themes": [
    "轮渡",
    "江景"
   ],
   "confidence": "verified",
   "note": "黄浦江滨江南段（与东岸绿道共用）；南码头-塘桥轮渡2元，可体验过江",
   "source": "OSM + 公开轮渡信息 2026-10-16"
  },
  {
   "id": "poi_np_nanpubridge",
   "name": "滨江·南浦大桥",
   "nodeFrom": "n_np_bj_npq",
   "padKm": 0.0,
   "themes": [
    "地标",
    "江景"
   ],
   "confidence": "verified",
   "note": "黄浦江滨江（与东岸绿道共用）；南浦大桥桥下，西向观江",
   "source": "OSM 2026-10-16"
  },
  {
   "id": "poi_np_binjiang",
   "name": "黄浦江滨江（白莲泾接入点→张家浜口南岸）",
   "nodeFrom": "n_np_bj_end",
   "padKm": 0.0,
   "themes": [
    "江景",
    "日落"
   ],
   "confidence": "verified",
   "note": "官方'连接西侧黄浦江滨江'换乘段，与东岸绿道共用；西向观江，5-9月日落方向；浦电路渡口（轮渡）在段北端约240m，v7不再环行至渡口",
   "source": "东方网 2025-08-22 + OSM 2026-10-16"
  },
  {
   "id": "poi_np_zjb_pud",
   "name": "张家浜·浦电路口",
   "nodeFrom": "n_np_zjb_w",
   "padKm": 0.0,
   "themes": [
    "补给",
    "地标"
   ],
   "confidence": "verified",
   "note": "张家浜西口（与陆家嘴水环共用的北边界起点）；近6号线浦电路站250m，可作补给点",
   "source": "OSM Overpass 2026-10-15"
  }
 ]
}
