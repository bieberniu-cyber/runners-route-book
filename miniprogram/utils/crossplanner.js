// miniprogram/utils/crossplanner.js — 跨路线规划引擎（纯函数，无 wx 依赖，可 Node 对账）
// 场景：任意起点（路线节点或城市内任意点）→ 目标路线，推荐多个进入节点，
//       输出「步行段（城市道路）+ 上道后跑段」的合计距离/时间预测。
// 步行段：有腾讯 key 用真实步行规划（qqmap.walkRoute），无 key 降级直线 × 绕行系数。
// 跑段：委托 planner.plan（start=入口节点，目标跑量），复用现有规划/主题评分。
var planner = require('./planner.js');

var DETOUR = 1.35;          // 城市绕行系数（直线→实际步行距离的经验值）
var WALK_MIN_PER_KM = 12;   // 步行配速 ≈ 5km/h

function r2(x) { return Math.round(x * 100) / 100; }

// 两点球面距离（km）。入参 {lat,lng}，GCJ-02 下作平面近似使用（城市尺度误差可忽略）
function haversineKm(a, b) {
  var rad = Math.PI / 180;
  var dLat = (b.lat - a.lat) * rad;
  var dLng = (b.lng - a.lng) * rad;
  var s = Math.sin(dLat / 2) * Math.sin(dLat / 2) +
    Math.cos(a.lat * rad) * Math.cos(b.lat * rad) *
    Math.sin(dLng / 2) * Math.sin(dLng / 2);
  return 6371 * 2 * Math.atan2(Math.sqrt(s), Math.sqrt(1 - s));
}

function estWalkKm(directKm) {
  return Math.max(0.2, directKm * DETOUR);
}

// 入口候选排序（同步）：对目标路线全部节点按直线距离升序
// 返回 [{idx, node, directKm, estKm, estMin}]
function rankEntries(origin, nodes) {
  return nodes.map(function (n, idx) {
    var d = haversineKm(origin, { lat: n.location.lat, lng: n.location.lon });
    var w = estWalkKm(d);
    return {
      idx: idx,
      node: n,
      directKm: r2(d),
      estKm: r2(w),
      estMin: Math.round(w * WALK_MIN_PER_KM)
    };
  }).sort(function (a, b) { return a.directKm - b.directKm; });
}

// 上道后跑段：从入口节点出发（或以入口为端点）的绿道候选
// 返回 planner.plan 结果；targetKm=0 时返回 null（只送到入口）
function runFromEntry(routeData, entry, targetKm, pace) {
  if (!targetKm) return null;
  var res = planner.plan({
    routeId: routeData.route.routeId,
    nodes: routeData.nodes,
    segments: routeData.segments,
    target: targetKm,
    pace: pace || 330,
    start: entry.node.name,
    top: 3,
    isLoop: routeData.route.isLoop !== false
  });
  // 只保留「从入口出发」的候选（from=入口）；一个都没有时退回 plan 原始结果
  var fromEntry = res.candidates.filter(function (c) { return c.from === entry.idx; });
  if (fromEntry.length) res = { total: res.total, tol: res.tol, candidates: fromEntry };
  return res;
}

// 组装单个入口的完整预测（步行信息由调用方注入 walk 字段，真实或估算）
// walk = {km, min, real, points?}
function summarize(entry, walk, runRes, pace) {
  var run = runRes && runRes.candidates[0];
  var runKm = run ? run.effKm : 0;
  var runMin = runKm ? Math.round(runKm * (pace || 330) / 60) : 0;
  var walkKm = walk ? walk.km : entry.estKm;
  var walkMin = walk ? walk.min : entry.estMin;
  return {
    entry: entry,
    walkKm: walkKm,
    walkMin: walkMin,
    walkReal: !!(walk && walk.real),
    runKind: run ? run.kind : null,
    runFromName: run ? run.fromName : null,
    runToName: run ? run.toName : null,
    runKm: r2(runKm),
    runMin: runMin,
    runCandidate: run || null,
    totalKm: r2(walkKm + runKm),
    totalMin: walkMin + runMin
  };
}

// 起点关键字 → 坐标：先全量节点模糊匹配（离线、零依赖），无命中再走 POI 搜索
// nodeIndex = [{name, routeId, routeName, lat, lng}]（跨路线页启动时构建）
function matchOrigin(keyword, nodeIndex) {
  var kw = (keyword || '').trim();
  if (!kw) return null;
  var hits = nodeIndex.filter(function (x) { return x.name.indexOf(kw) >= 0; });
  if (hits.length) {
    return { name: hits[0].name, lat: hits[0].lat, lng: hits[0].lng, via: 'node', routeName: hits[0].routeName };
  }
  return null; // 交由调用方决定是否走 qqmap.poiSearch
}

module.exports = {
  DETOUR: DETOUR,
  WALK_MIN_PER_KM: WALK_MIN_PER_KM,
  haversineKm: haversineKm,
  estWalkKm: estWalkKm,
  rankEntries: rankEntries,
  runFromEntry: runFromEntry,
  summarize: summarize,
  matchOrigin: matchOrigin
};
