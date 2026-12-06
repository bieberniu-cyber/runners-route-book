// miniprogram/utils/data-source.js — 双轨数据源（多路线）
// 轨道一：云数据库（routes/segments/nodes 集合，见 cloudfunctions/import-seed-data）
// 轨道二：本地种子数据（miniprogram/data/route-<routeId>.js，可多条）
// 未开通云开发 / 云里没数据 / 查询失败 → 自动回退本地，页面显示数据来源徽标。
//
// 坐标系：数据库与种子数据存 WGS-84（GPS/OSM 原始坐标）；
// 本模块出口统一转 GCJ-02（小程序 map 底图坐标系），否则轨迹整体漂移。
// 转换非幂等，只执行一次（深拷贝后再转，避免污染 require 缓存）。
var seeds = {
  ljz_water_ring: require('../data/route-ljz_water_ring.js'),
  dongan_greenway: require('../data/route-dongan_greenway.js'),
  huamu_ring: require('../data/route-huamu_ring.js'),
  nanpu_ring: require('../data/route-nanpu_ring.js'),
  expo_ring: require('../data/route-expo_ring.js'),
};
var ROUTE_IDS = Object.keys(seeds);
var coord = require('./coord-transform.js');

// 云查询超时保护：云环境未授权/网络挂起时 wx.cloud.database().get() 可能既不
// resolve 也不 reject，导致页面 loading 永远卡住（用户表现为"点生成没反应"）。
// 这里统一加 4s 超时，超时即回退本地种子，保证规划功能永远可用。
var CLOUD_TIMEOUT_MS = 4000;
function withTimeout(promise, fallback, tag) {
  return new Promise(function (resolve) {
    var done = false;
    var timer = setTimeout(function () {
      if (done) return;
      done = true;
      console.warn('[data-source] ' + tag + ' 超时 ' + CLOUD_TIMEOUT_MS + 'ms，回退本地种子');
      resolve(fallback);
    }, CLOUD_TIMEOUT_MS);
    promise.then(function (v) {
      if (done) return;
      done = true; clearTimeout(timer); resolve(v);
    }, function (e) {
      if (done) return;
      done = true; clearTimeout(timer);
      console.warn('[data-source] ' + tag + ' 失败，回退本地种子', e);
      resolve(fallback);
    });
  });
}

function seedOf(routeId) {
  return seeds[routeId] || seeds[ROUTE_IDS[0]];
}

function fromLocal(routeId) {
  var s = seedOf(routeId);
  return Promise.resolve(toGcj02({
    route: s.route,
    nodes: s.nodes,
    segments: s.segments,
    // raw = WGS-84 原始引用（toGcj02 生成新对象不回写），供 GPX 导出等 GPS 场景
    raw: { nodes: s.nodes, segments: s.segments },
    dataSource: 'local',
  }));
}

function toGcj02(d) {
  return {
    route: d.route,
    dataSource: d.dataSource,
    // raw = WGS-84 原始引用透传（GPX 导出用），无则回退 GCJ-02 数据
    raw: d.raw || null,
    nodes: d.nodes.map(function (n) {
      var c = coord.wgs84ToGcj02(n.location.lon, n.location.lat);
      return Object.assign({}, n, { location: { lon: c[0], lat: c[1] } });
    }),
    segments: d.segments.map(function (s) {
      return Object.assign({}, s, {
        geometry: {
          type: s.geometry.type,
          coordinates: s.geometry.coordinates.map(function (p) {
            return coord.wgs84ToGcj02(p[0], p[1]);
          }),
        },
      });
    }),
  };
}

function loadRouteDetail(routeId) {
  if (typeof wx === 'undefined' || !wx.cloud || !getApp().globalData.cloudEnv) {
    return fromLocal(routeId);
  }
  let db;
  try {
    db = wx.cloud.database();
  } catch (e) {
    console.warn('[data-source] 云数据库不可用，回退本地', e);
    return fromLocal(routeId);
  }
  return withTimeout(
    Promise.all([
      db.collection('routes').where({ routeId }).limit(1).get(),
      db.collection('segments').where({ routeId }).get(),
      db.collection('nodes').where({ routeId }).get(),
    ]).then(([r, s, n]) => {
      if (!r.data || !r.data.length) return fromLocal(routeId);
      const segments = s.data.slice().sort((a, b) => a.seq - b.seq);
      const nodes = n.data.slice().sort((a, b) => a.snapKm - b.snapKm);
      if (!segments.length || !nodes.length) return fromLocal(routeId);
      return toGcj02({
        route: r.data[0], nodes, segments,
        // 云数据层存 WGS-84，raw 同样保留原始引用
        raw: { nodes: nodes, segments: segments },
        dataSource: 'cloud',
      });
    }), fromLocal(routeId), 'loadRouteDetail');
}

// 路线列表：云 routes 集合优先，失败回退本地种子的 route 摘要
function loadRouteList() {
  var local = ROUTE_IDS.map(function (id) { return seeds[id].route; });
  if (typeof wx === 'undefined' || !wx.cloud || !getApp().globalData.cloudEnv) {
    return Promise.resolve(local);
  }
  let db;
  try {
    db = wx.cloud.database();
  } catch (e) {
    return Promise.resolve(local);
  }
  return withTimeout(
    db.collection('routes').where({ status: 'open' }).limit(20).get()
      .then((r) => {
        const list = (r.data || []).slice().sort((a, b) => (b.totalKm || 0) - (a.totalKm || 0));
        return list.length ? list : local;
      }), local, 'loadRouteList');
}

// 主题寻踪 POI：云 pois 集合优先，失败回退本地种子（route-<routeId>.js 的 pois 字段）
function loadPois(routeId) {
  var s = seedOf(routeId);
  var local = (s && s.pois) || [];
  if (typeof wx === 'undefined' || !wx.cloud || !getApp().globalData.cloudEnv) {
    return Promise.resolve(local);
  }
  let db;
  try {
    db = wx.cloud.database();
  } catch (e) {
    return Promise.resolve(local);
  }
  return withTimeout(
    db.collection('pois').where({ routeId }).limit(100).get()
      .then((r) => (r.data && r.data.length) ? r.data : local),
    local, 'loadPois');
}

module.exports = { loadRouteDetail, loadRouteList, loadPois, ROUTE_IDS };
