// 本文件由 tools/export_miniprogram_data.py 自动生成，请勿手改
// 数据源：data/processed/huamu-ring/nodes.json + data/processed/huamu-ring/segments.json + data/pois/huamu_ring.json
// 与云数据库导入数据保持同构：coordinates 为 [[lon, lat], ...]（GeoJSON 顺序）

module.exports = {
 "route": {
  "_id": "r_huamu_ring",
  "routeId": "huamu_ring",
  "name": "花木水环（官方口径闭环 · 三八河-川杨河-咸塘浜-王家浜）",
  "routeType": "water_greenway",
  "totalKm": 17.09,
  "segCount": 11,
  "isLoop": true,
  "officialLengthKm": 7.6,
  "officialLengthNote": "官方批复（浦环〔2025〕239号 / 浦绿容〔2026〕64号 / 沪浦发改城〔2026〕330号，三方一致）：花木水环=三八河，北起张家浜、南至川杨河，长约5.0km；南浦水环=咸塘浜+王家浜，北接花木路、西接白莲泾，长约2.6km；两环合计7.6km。本路线为跑者版官方口径闭环（用户2026-10-16多次反馈迭代至v10）：张家浜·三八河口起，三八河全程（自测5.04km≈官方5.0km）+川杨河真河3.0km+白莲泾支河2.0km+王家浜0.76km+咸塘浜1.89km+北边界（上海绿道→锦绣路→芳甸路→张家浜东段）4.0km闭环，自测17.14km。不走张家浜西段（v7曾借西段闭环至浦电路站旁并穿公园，用户反馈后去除）；北边界末端按用户指定'先从锦绣路转进芳甸路，然后走张家浜'（v9的锦绣路北段+柳衫路V形绕路已废弃）",
  "officialRingKm": null,
  "ringKm": 17.09,
  "binjiangKm": 0,
  "detourCorrectionKm": 0.0,
  "startNodeName": "张家浜·三八河口",
  "source": {
   "gpx": "huamu_ring_v10.gpx",
   "trackTotalKm": 17.14,
   "method": "anchor-snap + interpolated-placeholder",
   "authoring": "三八河=w34748158+w14611091+w14611083+w422771398+w334684158（自测5.04km≈官方5.0km验证）；川杨河=w869135480[12:16]反（真河）；无名河=w42967124；白莲泾支河=w995446938[0:18]；王家浜=w12969422[0:31]（官方镇管PD20917）；咸塘浜=w11940402[0:28]（官方镇管PD20919，腾讯POI四桥锚定）；北边界（用户钦定'锦绣路转芳甸路再走张家浜'）=上海绿道w769608417+w621922948+w769608411（官方footway）→锦绣路secondary链w1066735042/w1066735041/w1336867581/w1336867588/w160163169/w160163187/w1322066945/w1103350238（到锦绣路×芳甸路31.2247,121.5553）→芳甸路w1267906902（324m，经水环'芳甸路·张家浜'点，接缝73m）→张家浜东段w11308858[2:6]。全部接缝≤128m，闭环0m，零硬缝；所有节点均在路边/河边，无公园内节点"
  },
  "generatedAt": "2026-10-16T18:11:34",
  "status": "open",
  "version": 1
 },
 "nodes": [
  {
   "_id": "n_hm_zjb_sbh",
   "name": "张家浜·三八河口",
   "type": "bridge",
   "location": {
    "lat": 31.2268,
    "lon": 121.5679
   },
   "snapKm": 0.0,
   "snapOffsetM": 4.2,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "起点/闭环点；张家浜东端/三八河起点/洋泾港分界；位置=OSM way端点",
   "access": {
    "score": 1,
    "note": "9号线芳甸路站 1.6km / 2号线花木路站 1.7km（OSM）"
   }
  },
  {
   "_id": "n_hm_sbh_wjb",
   "name": "三八河·王家浜口",
   "type": "entrance",
   "location": {
    "lat": 31.2033,
    "lon": 121.5738
   },
   "snapKm": 2.798,
   "snapOffsetM": 2.2,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "三八河中段接入口；OSM 有名「王家浜」在此接三八河（该段不在本环，疑似错标）；位置=OSM way端点",
   "access": {
    "score": 1,
    "note": "2号线花木路站 1.8km / 龙阳路站 1.9km（OSM）"
   }
  },
  {
   "_id": "n_hm_sbh_cyx",
   "name": "三八河·川杨河口",
   "type": "bridge",
   "location": {
    "lat": 31.1845,
    "lon": 121.5791
   },
   "snapKm": 5.033,
   "snapOffsetM": 3.5,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "三八河最南端入川杨河；官方口径「南至川杨河」；位置=OSM way端点",
   "access": {
    "score": 1,
    "note": "13号线北中路站 2.1km（OSM）"
   }
  },
  {
   "_id": "n_hm_cyx_w",
   "name": "川杨河·西口",
   "type": "bridge",
   "location": {
    "lat": 31.1784,
    "lon": 121.547
   },
   "snapKm": 8.169,
   "snapOffsetM": 6.1,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "川杨河折向西南的连接口（接无名支河）；位置=OSM way端点",
   "access": {
    "score": 2,
    "note": "13号线陈春路站 640m（OSM）"
   }
  },
  {
   "_id": "n_hm_wm_e",
   "name": "西南河网·东口",
   "type": "bridge",
   "location": {
    "lat": 31.1887,
    "lon": 121.545
   },
   "snapKm": 9.339,
   "snapOffsetM": 0.7,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "w42967124/w995446938 两河交汇；位置=OSM way端点",
   "access": {
    "score": 2,
    "note": "7号线芳华路站 740m（OSM）"
   }
  },
  {
   "_id": "n_hm_wjb_w",
   "name": "王家浜·西口",
   "type": "bridge",
   "location": {
    "lat": 31.1964,
    "lon": 121.5424
   },
   "snapKm": 10.254,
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
   "_id": "n_hm_xtb_s",
   "name": "咸塘浜·南口",
   "type": "bridge",
   "location": {
    "lat": 31.1986,
    "lon": 121.5498
   },
   "snapKm": 11.017,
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
   "_id": "n_hm_xtb_m",
   "name": "咸塘浜·花木路口",
   "type": "bridge",
   "location": {
    "lat": 31.214,
    "lon": 121.5419
   },
   "snapKm": 12.911,
   "snapOffsetM": 6.2,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "咸塘浜北段顶（近花木路咸塘浜桥 POI 31.2108,121.5464，差约350m待勘校）；近2号线世纪公园站530m/世纪公园2号门方向约800m；位置=OSM way端点",
   "access": {
    "score": 3,
    "note": "2号线世纪公园站 530m / 上海科技馆站 930m（OSM）"
   }
  },
  {
   "_id": "n_hm_jxl_s",
   "name": "锦绣路·南段",
   "type": "waypoint",
   "location": {
    "lat": 31.2177,
    "lon": 121.5397
   },
   "snapKm": 13.781,
   "snapOffsetM": 3.5,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "上海绿道终点/锦绣路起点（近2号线上海科技馆站470m）；位置=锦绣路 way点（路边，非公园内）",
   "access": {
    "score": 3,
    "note": "2号线上海科技馆站 470m（OSM）"
   }
  },
  {
   "_id": "n_hm_jxl_fd",
   "name": "锦绣路·芳甸路口",
   "type": "bridge",
   "location": {
    "lat": 31.2247,
    "lon": 121.5553
   },
   "snapKm": 15.532,
   "snapOffsetM": 3.4,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "锦绣路北端转芳甸路处；位置=OSM way端点",
   "access": {
    "score": 2,
    "note": "9号线芳甸路站 1.1km（OSM）"
   }
  },
  {
   "_id": "n_hm_fd_zjb",
   "name": "芳甸路·张家浜口",
   "type": "bridge",
   "location": {
    "lat": 31.2219,
    "lon": 121.556
   },
   "snapKm": 15.856,
   "snapOffsetM": 5.7,
   "locMethod": "anchor",
   "confidence": "verified",
   "note": "芳甸路终点接张家浜东段（接缝73m）；近陆家嘴水环'芳甸路·张家浜'节点；位置=OSM way端点",
   "access": {
    "score": 1,
    "note": "9号线芳甸路站 1.4km（OSM）"
   }
  }
 ],
 "segments": [
  {
   "_id": "n_hm_s01",
   "routeId": "huamu_ring",
   "seq": 1,
   "fromNode": "n_hm_zjb_sbh",
   "toNode": "n_hm_sbh_wjb",
   "lengthKm": 2.783,
   "lengthDesign": 2.783,
   "lengthSource": "design_v10_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 29,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.567941,
      31.226785
     ],
     [
      121.568731,
      31.226709
     ],
     [
      121.56928,
      31.226408
     ],
     [
      121.569805,
      31.225444
     ],
     [
      121.57033,
      31.22448
     ],
     [
      121.570855,
      31.223516
     ],
     [
      121.571014,
      31.222753
     ],
     [
      121.571021,
      31.22204
     ],
     [
      121.571027,
      31.221328
     ],
     [
      121.571349,
      31.220646
     ],
     [
      121.571672,
      31.219964
     ],
     [
      121.571967,
      31.218808
     ],
     [
      121.572263,
      31.217651
     ],
     [
      121.572909,
      31.216703
     ],
     [
      121.573021,
      31.215769
     ],
     [
      121.573134,
      31.214835
     ],
     [
      121.573418,
      31.214109
     ],
     [
      121.57343,
      31.213575
     ],
     [
      121.573265,
      31.212557
     ],
     [
      121.5731,
      31.21154
     ],
     [
      121.572935,
      31.210522
     ],
     [
      121.573074,
      31.209583
     ],
     [
      121.573214,
      31.208644
     ],
     [
      121.573075,
      31.207777
     ],
     [
      121.573213,
      31.207139
     ],
     [
      121.573406,
      31.206911
     ],
     [
      121.57353,
      31.205709
     ],
     [
      121.573653,
      31.204506
     ],
     [
      121.573777,
      31.203304
     ]
    ]
   },
   "attributes": {
    "waterway": "三八河（官方花木水环 · 北段）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "张家浜·三八河口→三八河·王家浜口；OSM w34748158+w14611091+w14611083；官方口径北起张家浜"
   }
  },
  {
   "_id": "n_hm_s02",
   "routeId": "huamu_ring",
   "seq": 2,
   "fromNode": "n_hm_sbh_wjb",
   "toNode": "n_hm_sbh_cyx",
   "lengthKm": 2.224,
   "lengthDesign": 2.224,
   "lengthSource": "design_v10_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 19,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.573777,
      31.203304
     ],
     [
      121.573882,
      31.202561
     ],
     [
      121.574416,
      31.202251
     ],
     [
      121.574661,
      31.201026
     ],
     [
      121.574524,
      31.199965
     ],
     [
      121.574711,
      31.199472
     ],
     [
      121.575173,
      31.198459
     ],
     [
      121.575635,
      31.197446
     ],
     [
      121.576323,
      31.196291
     ],
     [
      121.57701,
      31.195136
     ],
     [
      121.576534,
      31.194226
     ],
     [
      121.576058,
      31.193317
     ],
     [
      121.576497,
      31.192059
     ],
     [
      121.576937,
      31.190802
     ],
     [
      121.577376,
      31.189544
     ],
     [
      121.577815,
      31.188286
     ],
     [
      121.578254,
      31.187028
     ],
     [
      121.578694,
      31.185771
     ],
     [
      121.579133,
      31.184513
     ]
    ]
   },
   "attributes": {
    "waterway": "三八河（官方花木水环 · 南段）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "王家浜口→川杨河口；OSM w422771398+w334684158；官方口径南至川杨河；三八河全程自测5.04km≈官方5.0km"
   }
  },
  {
   "_id": "n_hm_s03",
   "routeId": "huamu_ring",
   "seq": 3,
   "fromNode": "n_hm_sbh_cyx",
   "toNode": "n_hm_cyx_w",
   "lengthKm": 3.138,
   "lengthDesign": 3.138,
   "lengthSource": "design_v10_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 22,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.579133,
      31.184513
     ],
     [
      121.577601,
      31.18422
     ],
     [
      121.576069,
      31.183927
     ],
     [
      121.574537,
      31.183634
     ],
     [
      121.573005,
      31.18334
     ],
     [
      121.571473,
      31.183047
     ],
     [
      121.569941,
      31.182754
     ],
     [
      121.568409,
      31.182461
     ],
     [
      121.566877,
      31.182168
     ],
     [
      121.565345,
      31.181875
     ],
     [
      121.563813,
      31.181582
     ],
     [
      121.56228,
      31.181288
     ],
     [
      121.560748,
      31.180995
     ],
     [
      121.559216,
      31.180702
     ],
     [
      121.557684,
      31.180409
     ],
     [
      121.556152,
      31.180116
     ],
     [
      121.55462,
      31.179823
     ],
     [
      121.553088,
      31.17953
     ],
     [
      121.551556,
      31.179236
     ],
     [
      121.550024,
      31.178943
     ],
     [
      121.548492,
      31.17865
     ],
     [
      121.54696,
      31.178357
     ]
    ]
   },
   "attributes": {
    "waterway": "川杨河（真河 · OSM w869135480）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "三八河口→川杨河西口；v6 曾用无名北支冒充川杨河（已废弃）"
   }
  },
  {
   "_id": "n_hm_s04",
   "routeId": "huamu_ring",
   "seq": 4,
   "fromNode": "n_hm_cyx_w",
   "toNode": "n_hm_wm_e",
   "lengthKm": 1.164,
   "lengthDesign": 1.164,
   "lengthSource": "design_v10_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 10,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.54696,
      31.178357
     ],
     [
      121.546677,
      31.179561
     ],
     [
      121.546393,
      31.180766
     ],
     [
      121.54611,
      31.18197
     ],
     [
      121.545827,
      31.183174
     ],
     [
      121.545544,
      31.184378
     ],
     [
      121.54526,
      31.185583
     ],
     [
      121.544977,
      31.186787
     ],
     [
      121.544903,
      31.187834
     ],
     [
      121.544994,
      31.188703
     ]
    ]
   },
   "attributes": {
    "waterway": "无名河（OSM w42967124）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "川杨河西口→西南河网东口；南浦水环西南连接段"
   }
  },
  {
   "_id": "n_hm_s05",
   "routeId": "huamu_ring",
   "seq": 5,
   "fromNode": "n_hm_wm_e",
   "toNode": "n_hm_wjb_w",
   "lengthKm": 0.91,
   "lengthDesign": 0.91,
   "lengthSource": "design_v10_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 11,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.544994,
      31.188703
     ],
     [
      121.544466,
      31.189171
     ],
     [
      121.544196,
      31.189756
     ],
     [
      121.544071,
      31.190321
     ],
     [
      121.544205,
      31.191199
     ],
     [
      121.544119,
      31.191794
     ],
     [
      121.543548,
      31.192921
     ],
     [
      121.542977,
      31.194048
     ],
     [
      121.542724,
      31.194918
     ],
     [
      121.542471,
      31.195788
     ],
     [
      121.542423,
      31.196417
     ]
    ]
   },
   "attributes": {
    "waterway": "白莲泾支河（OSM 无名 w995446938 北段）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "西南河网东口→王家浜西口；官方南浦水环'西接白莲泾'衔接水道"
   }
  },
  {
   "_id": "n_hm_s06",
   "routeId": "huamu_ring",
   "seq": 6,
   "fromNode": "n_hm_wjb_w",
   "toNode": "n_hm_xtb_s",
   "lengthKm": 0.762,
   "lengthDesign": 0.762,
   "lengthSource": "design_v10_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 8,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.542423,
      31.196417
     ],
     [
      121.543861,
      31.19641
     ],
     [
      121.544415,
      31.196778
     ],
     [
      121.545796,
      31.197047
     ],
     [
      121.546837,
      31.197453
     ],
     [
      121.547439,
      31.197829
     ],
     [
      121.548634,
      31.19819
     ],
     [
      121.54983,
      31.198552
     ]
    ]
   },
   "attributes": {
    "waterway": "王家浜（官方镇管 PD20917 · OSM w12969422）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "西口→咸塘浜南口；v6 误称「北支西支」；官方南浦水环组成河道"
   }
  },
  {
   "_id": "n_hm_s07",
   "routeId": "huamu_ring",
   "seq": 7,
   "fromNode": "n_hm_xtb_s",
   "toNode": "n_hm_xtb_m",
   "lengthKm": 1.885,
   "lengthDesign": 1.885,
   "lengthSource": "design_v10_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 17,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.54983,
      31.198552
     ],
     [
      121.549503,
      31.199019
     ],
     [
      121.548884,
      31.199666
     ],
     [
      121.548265,
      31.200312
     ],
     [
      121.548045,
      31.201294
     ],
     [
      121.547501,
      31.202301
     ],
     [
      121.547316,
      31.203058
     ],
     [
      121.547132,
      31.203816
     ],
     [
      121.546427,
      31.204896
     ],
     [
      121.545722,
      31.205976
     ],
     [
      121.545017,
      31.207057
     ],
     [
      121.544312,
      31.208137
     ],
     [
      121.543821,
      31.209302
     ],
     [
      121.543329,
      31.210466
     ],
     [
      121.542838,
      31.211631
     ],
     [
      121.542346,
      31.212795
     ],
     [
      121.541855,
      31.21396
     ]
    ]
   },
   "attributes": {
    "waterway": "咸塘浜（官方镇管 PD20919 · OSM w11940402）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "南口→花木路口；v6 误称「花木沟」；腾讯 POI「花木路/牡丹路/樱花路/杜鹃路咸塘浜桥」四点锚定走向"
   }
  },
  {
   "_id": "n_hm_s08",
   "routeId": "huamu_ring",
   "seq": 8,
   "fromNode": "n_hm_xtb_m",
   "toNode": "n_hm_jxl_s",
   "lengthKm": 0.869,
   "lengthDesign": 0.869,
   "lengthSource": "design_v10_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 11,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.541855,
      31.21396
     ],
     [
      121.541938,
      31.213328
     ],
     [
      121.540642,
      31.213728
     ],
     [
      121.539345,
      31.214128
     ],
     [
      121.538049,
      31.214528
     ],
     [
      121.538098,
      31.214739
     ],
     [
      121.537876,
      31.214904
     ],
     [
      121.538349,
      31.215715
     ],
     [
      121.538823,
      31.216525
     ],
     [
      121.539255,
      31.217098
     ],
     [
      121.539688,
      31.21767
     ]
    ]
   },
   "attributes": {
    "waterway": "上海绿道（官方 footway · OSM w769608417+w621922948+w769608411）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "咸塘浜花木路口→锦绣路南段；官方绿道（非河道，陆上衔接）"
   }
  },
  {
   "_id": "n_hm_s09",
   "routeId": "huamu_ring",
   "seq": 9,
   "fromNode": "n_hm_jxl_s",
   "toNode": "n_hm_jxl_fd",
   "lengthKm": 1.75,
   "lengthDesign": 1.75,
   "lengthSource": "design_v10_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 16,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.539688,
      31.21767
     ],
     [
      121.539427,
      31.217805
     ],
     [
      121.540267,
      31.218649
     ],
     [
      121.541347,
      31.219548
     ],
     [
      121.542339,
      31.220031
     ],
     [
      121.54333,
      31.220515
     ],
     [
      121.544322,
      31.220998
     ],
     [
      121.545612,
      31.221358
     ],
     [
      121.546902,
      31.221719
     ],
     [
      121.548192,
      31.222079
     ],
     [
      121.549482,
      31.222439
     ],
     [
      121.550652,
      31.222894
     ],
     [
      121.551822,
      31.223349
     ],
     [
      121.552991,
      31.223805
     ],
     [
      121.554161,
      31.22426
     ],
     [
      121.555331,
      31.224715
     ]
    ]
   },
   "attributes": {
    "waterway": "锦绣路（OSM secondary · 北向）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "锦绣路南段→锦绣路×芳甸路口；用户指定北边界走向（经上海科技馆站/世纪公园东侧）"
   }
  },
  {
   "_id": "n_hm_s10",
   "routeId": "huamu_ring",
   "seq": 10,
   "fromNode": "n_hm_jxl_fd",
   "toNode": "n_hm_fd_zjb",
   "lengthKm": 0.323,
   "lengthDesign": 0.323,
   "lengthSource": "design_v10_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 4,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.555331,
      31.224715
     ],
     [
      121.555548,
      31.22376
     ],
     [
      121.555765,
      31.222806
     ],
     [
      121.555982,
      31.221851
     ]
    ]
   },
   "attributes": {
    "waterway": "芳甸路（OSM secondary w1267906902）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "锦绣路×芳甸路口→芳甸路·张家浜口；用户指定'先从锦绣路转进芳甸路'（324m，接缝73m）"
   }
  },
  {
   "_id": "n_hm_s11",
   "routeId": "huamu_ring",
   "seq": 11,
   "fromNode": "n_hm_fd_zjb",
   "toNode": "n_hm_zjb_sbh",
   "lengthKm": 1.281,
   "lengthDesign": 1.281,
   "lengthSource": "design_v10_osm",
   "durationSec": null,
   "movingSec": null,
   "avgPaceSecPerKm": null,
   "pauseSec": null,
   "pointCount": 11,
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [
      121.555982,
      31.221851
     ],
     [
      121.55674,
      31.221779
     ],
     [
      121.55802,
      31.222203
     ],
     [
      121.5593,
      31.222627
     ],
     [
      121.560579,
      31.223051
     ],
     [
      121.561859,
      31.223475
     ],
     [
      121.563134,
      31.224116
     ],
     [
      121.564408,
      31.224757
     ],
     [
      121.565683,
      31.225398
     ],
     [
      121.566812,
      31.226091
     ],
     [
      121.567941,
      31.226785
     ]
    ]
   },
   "attributes": {
    "waterway": "张家浜东段（OSM w11308858）",
    "inOfficialRing": true,
    "waypoints": [],
    "note": "芳甸路·张家浜口→张家浜·三八河口闭环；用户指定'然后走张家浜'（闭环接缝0m）"
   }
  }
 ],
 "pois": [
  {
   "id": "poi_centurypark",
   "name": "世纪公园（2号门方向）",
   "nodeFrom": "n_hm_xtb_m",
   "padKm": 0.8,
   "themes": [
    "亲子",
    "地标",
    "补给"
   ],
   "confidence": "verified",
   "note": "咸塘浜花木路口近世纪公园，2号门方向约800m（v9北边界走锦绣路+张家浜东段，不贴张家浜故不经2号门本体）；2号线世纪公园站530m",
   "source": "OSM + 公开游园信息 2026-10-16"
  },
  {
   "id": "poi_kejiguan",
   "name": "上海科技馆",
   "nodeFrom": "n_hm_jxl_s",
   "padKm": 0.5,
   "themes": [
    "地标",
    "亲子"
   ],
   "confidence": "verified",
   "note": "世纪大道2000号，2号线上海科技馆站470m；位于锦绣路南段西侧、张家浜南岸",
   "source": "OSM Overpass 2026-10-15 + 公开信息"
  },
  {
   "id": "poi_library_east",
   "name": "上海图书馆东馆",
   "nodeFrom": "n_hm_xtb_m",
   "padKm": 1.2,
   "themes": [
    "地标",
    "亲子"
   ],
   "confidence": "verified",
   "note": "合欢路 300 号，2022 年开馆，建筑面积约 11.5 万㎡；近 18 号线迎春路站",
   "source": "OSM Overpass 2026-10-15 + 公开信息"
  },
  {
   "id": "poi_maglev",
   "name": "龙阳路站（磁浮+地铁枢纽）",
   "nodeFrom": "n_hm_xtb_s",
   "padKm": 0.8,
   "themes": [
    "地标",
    "补给"
   ],
   "confidence": "verified",
   "note": "7/18 号线与磁浮列车始发换乘枢纽；周边商圈可作补给点，跑后磁浮直达浦东机场",
   "source": "OSM Overpass 2026-10-15"
  },
  {
   "id": "poi_yinghua_qiao",
   "name": "樱花路咸塘浜桥",
   "nodeFrom": "n_hm_xtb_m",
   "padKm": 0.2,
   "themes": [
    "花季"
   ],
   "confidence": "approx",
   "note": "樱花路跨咸塘浜桥位；花木街道樱花种植段，每年 3-4 月花期；POI 与 OSM 轨迹漂移约 300m，位置待勘校",
   "source": "腾讯 POI（v6 采集）"
  },
  {
   "id": "poi_mudan_qiao",
   "name": "牡丹路咸塘浜桥",
   "nodeFrom": "n_hm_xtb_m",
   "padKm": 0.3,
   "themes": [
    "花季"
   ],
   "confidence": "approx",
   "note": "牡丹路跨咸塘浜桥位；花木街道牡丹种植段，春季花期；POI 与 OSM 轨迹漂移约 300m，位置待勘校",
   "source": "腾讯 POI（v6 采集）"
  },
  {
   "id": "poi_dujuan_qiao",
   "name": "杜鹃路咸塘浜桥",
   "nodeFrom": "n_hm_xtb_s",
   "padKm": 0.1,
   "themes": [
    "花季"
   ],
   "confidence": "approx",
   "note": "杜鹃路跨咸塘浜桥位；花木街道杜鹃种植段，春季花期；POI 与 OSM 轨迹漂移约 300m，位置待勘校",
   "source": "腾讯 POI（v6 采集）"
  }
 ]
}
