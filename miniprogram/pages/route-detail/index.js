// pages/route-detail/index.js — M2 路线详情页（多路线：陆家嘴水环 / 东岸绿道）
// 数据：utils/data-source.js 双轨（云优先 / 本地种子回退）
// 地图：原生 map 组件，12 段 polyline 分色 + 节点 marker + 视野自适应
// 交互：段卡片 ↔ 地图双向联动；点击地图反查最近段（方案 §6.1）；官方水环/滨江筛选
const { loadRouteDetail, loadPois } = require('../../utils/data-source.js');
const coord = require('../../utils/coord-transform.js');

// routeId 支持 URL 参数（首页列表进入）；缺省回退陆家嘴水环
let ROUTE_ID = 'ljz_water_ring';
const C_RING = '#378ADD';
const C_RING_ACTIVE = '#185FA5';
const C_BJ = '#1D9E75';
const C_BJ_ACTIVE = '#0F6E56';
const HIT_METER = 80; // 点击地图命中段的距离阈值（米）

// 局部等距投影（区域中心附近），用于点到线段距离计算
const LAT0 = 31.235;
const LON0 = 121.530;
const M_LAT = 110540;
const M_LON = 111320 * Math.cos((LAT0 * Math.PI) / 180);

function toXY(lon, lat) {
  return [(lon - LON0) * M_LON, (lat - LAT0) * M_LAT];
}

function segDistMeter(px, py, ax, ay, bx, by) {
  const dx = bx - ax;
  const dy = by - ay;
  if (dx === 0 && dy === 0) return Math.hypot(px - ax, py - ay);
  let t = ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy);
  t = Math.max(0, Math.min(1, t));
  return Math.hypot(px - (ax + t * dx), py - (ay + t * dy));
}

function fmtDur(sec) {
  if (!sec) return '—';
  return `${Math.floor(sec / 60)}m${String(sec % 60).padStart(2, '0')}s`;
}

Page({
  data: {
    loading: true,
    error: '',
    route: null,
    nodes: [],
    segments: [],
    cards: [],
    polylines: [],
    markers: [],
    poiCount: 0,
    activeSeq: 0,
    filter: 'all',
    scrollInto: '',
    dataSource: '',
    mapLat: LAT0,
    mapLon: LON0,
    mapScale: 11,
  },

  onLoad(options) {
    this.mapCtx = null;
    // 每次进入都重置：不传参回退默认路线（模块级变量会跨页面实例残留）
    ROUTE_ID = (options && options.routeId) || 'ljz_water_ring';
    loadRouteDetail(ROUTE_ID)
      .then((d) => this.applyData(d))
      .catch((e) => {
        console.error('[route-detail] 加载失败', e);
        this.setData({ loading: false, error: '数据加载失败，请重启小程序重试' });
      });
  },

  onReady() {
    this.mapCtx = wx.createMapContext('rmap', this);
  },

  applyData(d) {
    const { route, nodes, segments } = d;
    const nodeById = {};
    nodes.forEach((n) => { nodeById[n._id] = n; });

    // 主体段/延伸段标签按路线类型泛化（水环=官方水环/滨江衔接；东岸=经典段/南延伸段）
    const isRiverside = route && route.routeType === 'riverside';
    const mainLabel = isRiverside ? '经典段' : '官方水环';
    const extLabel = isRiverside ? '南延伸段' : '滨江衔接';
    const mainStatLabel = isRiverside ? '经典段（→徐浦大桥）' : '官方水环段';
    const extStatLabel = isRiverside ? '南延伸段' : '滨江衔接段';

    // 段卡片
    const cards = segments.map((s) => ({
      seq: s.seq,
      fromName: nodeById[s.fromNode] ? nodeById[s.fromNode].name : s.fromNode,
      toName: nodeById[s.toNode] ? nodeById[s.toNode].name : s.toNode,
      lengthKm: s.lengthKm,
      durationText: s.durationSec ? fmtDur(s.durationSec) : '—',
      speed: s.movingSec ? (s.lengthKm / (s.movingSec / 3600)).toFixed(1) : '—',
      waterway: s.attributes.waterway,
      ring: s.attributes.inOfficialRing ? 'ring' : 'bj',
      ringText: s.attributes.inOfficialRing ? mainLabel : extLabel,
      waypoints: s.attributes.waypoints || [],
      fromInterp: nodeById[s.fromNode] && nodeById[s.fromNode].confidence === 'interpolated',
    }));

    // polyline：每段一条，水环蓝 / 滨江青
    const polylines = segments
      .filter((s) => s.geometry && s.geometry.coordinates && s.geometry.coordinates.length >= 2) // 防御：无效段
      .map((s) => ({
      points: s.geometry.coordinates.map((c) => ({ longitude: c[0], latitude: c[1] })),
      color: s.attributes.inOfficialRing ? C_RING : C_BJ,
      width: 4,
      id: s.seq,
    }));

    // marker：节点圆点 + 序号 label（图标由 tools/make_marker_icons.py 生成）
    const markers = nodes.map((n, i) => ({
      id: i,
      longitude: n.location.lon,
      latitude: n.location.lat,
      iconPath: i === 0 ? '/images/marker-start.png' : '/images/marker-node.png',
      width: 24,
      height: 24,
      label: {
        content: String(i + 1),
        color: '#FFFFFF',
        fontSize: 10,
        textAlign: 'center',
        anchorX: 12,
        anchorY: 12,
      },
    }));

    this.setData({
      loading: false,
      route, nodes, segments, cards, polylines, markers,
      dataSource: d.dataSource,
      mainLabel, extLabel, mainStatLabel, extStatLabel,
      accessNodes: nodes.filter((n) => n.access && n.access.score > 1)
        .sort((a, b) => (b.access.score - a.access.score) || (a.snapKm - b.snapKm)),
      activeSeq: 0,
    }, () => this.fitAll());

    // 望江驿等 POI marker（异步补充，小圆点 + 点击气泡；坐标 WGS-84 → GCJ-02）
    this.nodeMarkers = markers;
    if (route && route.routeId) {
      loadPois(route.routeId).then((pois) => {
        const pm = (pois || [])
          .filter((p) => p.location && p.location.lon)
          .map((p, i) => {
            const c = coord.wgs84ToGcj02(p.location.lon, p.location.lat);
            return {
              id: 1000 + i,
              longitude: c[0],
              latitude: c[1],
              iconPath: '/images/marker-node.png',
              width: 10,
              height: 10,
              alpha: 0.9,
              callout: {
                content: p.name + (p.confidence === 'approx' ? '（待勘校）' : ''),
                display: 'BYCLICK',
                bgColor: '#FFFFFF',
                color: '#2C2C2A',
                fontSize: 10,
                borderRadius: 6,
                borderWidth: 1,
                borderColor: '#E0DED6',
                padding: 5,
              },
            };
          });
        if (pm.length) this.setData({ markers: this.nodeMarkers.concat(pm), poiCount: pm.length });
      }).catch((e) => console.warn('[route-detail] POI marker 加载失败', e));
    }
  },

  // 视野：全部折线纳入（抽稀到 ~120 点，避免 includePoints 超限）
  fitAll() {
    if (!this.mapCtx) return;
    const points = [];
    this.data.segments.forEach((s) => {
      const c = s.geometry.coordinates;
      const step = Math.max(1, Math.floor(c.length / 10));
      for (let i = 0; i < c.length; i += step) points.push({ longitude: c[i][0], latitude: c[i][1] });
      points.push({ longitude: c[c.length - 1][0], latitude: c[c.length - 1][1] });
    });
    this.mapCtx.includePoints({ points, padding: [48] });
  },

  setActive(seq, fit) {
    const polylines = this.data.polylines.map((p) => {
      const on = +p.id === seq;
      const ring = this.data.segments.find((s) => s.seq === seq).attributes.inOfficialRing;
      return {
        ...p,
        color: on ? (ring ? C_RING_ACTIVE : C_BJ_ACTIVE) : (ring ? C_RING : C_BJ),
        width: on ? 7 : 4,
      };
    });
    this.setData({ activeSeq: seq, polylines, scrollInto: `seg-${seq}` });
    if (fit !== false) {
      const s = this.data.segments.find((x) => x.seq === seq);
      if (s && this.mapCtx) {
        const pts = s.geometry.coordinates.map((c) => ({ longitude: c[0], latitude: c[1] }));
        this.mapCtx.includePoints({ points: pts, padding: [80] });
      }
    }
  },

  onSegTap(e) {
    this.setActive(+e.currentTarget.dataset.seq);
  },

  // 点击节点 marker → 高亮该节点出发的段
  onMarkerTap(e) {
    const idx = e.markerId;
    const node = this.data.nodes[idx];
    if (!node) return;
    const seg = this.data.segments.find((s) => s.fromNode === node._id);
    if (seg) this.setActive(seg.seq, true);
  },

  // 点击地图空白处 → 反查最近段（方案 §6.1：点到线段距离）
  onMapTap(e) {
    if (!e.detail || e.detail.longitude === undefined) return;
    const [px, py] = toXY(e.detail.longitude, e.detail.latitude);
    let best = null;
    let bestD = Infinity;
    this.data.segments.forEach((s) => {
      const c = s.geometry.coordinates;
      for (let i = 0; i < c.length - 1; i++) {
        const [ax, ay] = toXY(c[i][0], c[i][1]);
        const [bx, by] = toXY(c[i + 1][0], c[i + 1][1]);
        const d = segDistMeter(px, py, ax, ay, bx, by);
        if (d < bestD) { bestD = d; best = s; }
      }
    });
    if (best && bestD <= HIT_METER) this.setActive(best.seq, false);
  },

  // 转发分享：带 routeId，打开即为此路线详情
  onShareAppMessage() {
    return {
      title: (this.data.route && this.data.route.name) || '跑者路书',
      path: '/pages/route-detail/index?routeId=' + ROUTE_ID,
    };
  },

  onFilterTap(e) {
    const f = e.currentTarget.dataset.f;
    if (f === this.data.filter) return;
    const show = (ring) => f === 'all' || (f === 'ring' ? ring : !ring);
    // polyline 无显隐字段：隐藏的分段直接不传（rgba() 真机不生效，不能用透明色 hack）
    const next = this.data.polylines.filter((p) => {
      const s = this.data.segments.find((x) => x.seq === +p.id);
      return show(s.attributes.inOfficialRing);
    }).map((p) => {
      const s = this.data.segments.find((x) => x.seq === +p.id);
      const active = +p.id === this.data.activeSeq;
      return {
        ...p,
        color: active
          ? (s.attributes.inOfficialRing ? C_RING_ACTIVE : C_BJ_ACTIVE)
          : (s.attributes.inOfficialRing ? C_RING : C_BJ),
        width: active ? 7 : 4,
      };
    });
    this.setData({ filter: f, polylines: next, activeSeq: 0 });
  },
});
