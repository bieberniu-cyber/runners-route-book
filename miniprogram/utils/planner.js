// miniprogram/utils/planner.js — 规划引擎逻辑（移植自 tools/route_planner.py）
// 单环线枚举全部连续弧段，三类形态：点对点 / 往返 / 整圈
// 主题寻踪：POI 注册表 + 主题覆盖评分 + 主题动线输出
// 数据口径：POI 里程按「修正后累计里程」（分段长度之和）换算，与弧段评分同口径

var THEMES = {
  '夜景': '灯光秀/夜间照明（水舞桥四季灯光、陆家嘴天际线）',
  '日落': '西向观江（浦东东岸朝西，5-9 月日落方向）',
  '花季': '花卉观赏段（月季 4-5 月、樱花 3-4 月）',
  '亲子': '儿童友好/科普（公园、口袋花园、科技馆）',
  '补给': '咖啡/商业/便利店',
  '地标': '城市地标观景',
  '轮渡': '轮渡体验',
  '江景': '黄浦江开阔视野'
};


// 起终点便利性（依据节点备注中的轨道交通信息，不臆造）

// POI 注册表随路线种子内置（miniprogram/data/route-<routeId>.js 的 pois 字段，
// 由 tools/export_miniprogram_data.py 从 data/pois/<routeId>.json 导出，单一数据源）
function loadPois(routeId) {
  try {
    var seed = require('../data/route-' + routeId + '.js');
    return (seed && seed.pois) || [];
  } catch (e) {
    return [];
  }
}

// 起终点便利性（已入库：节点 access 字段，来源 data/access/<routeId>.json）
function nodeAccess(node) {
  return (node && node.access) || { score: 1, note: '沿线站点' };
}

var HIGHLIGHT_TYPES = { landmark: 1, bridge: 1, ferry: 1, entrance: 1, park_gate: 1 };

// 判断路线是否环线：分段链从首节点出发能否回到首节点
function detectLoop(nodes, segments) {
  var byFrom = {};
  segments.forEach(function (s) { byFrom[s.fromNode] = s; });
  var cur = nodes[0]._id;
  for (var k = 0; k < segments.length; k++) {
    var s = byFrom[cur];
    if (!s) return false;
    cur = s.toNode;
  }
  return cur === nodes[0]._id;
}

function buildRing(nodes, segments) {
  var byFrom = {};
  segments.forEach(function (s) { byFrom[s.fromNode] = s; });
  var cum = [0];
  var cur = nodes[0]._id;
  for (var k = 0; k < segments.length; k++) {
    var s = byFrom[cur];
    if (!s) break;
    cum.push(cum[cum.length - 1] + s.lengthKm);
    cur = s.toNode;
  }
  return { cum: cum, total: cum[cum.length - 1] || 0 };
}

function arcLen(cum, total, i, j) {
  if (i === j) return total;
  return j > i ? cum[j] - cum[i] : total + cum[j] - cum[i];
}

function poiRanges(nodes, cum, pois) {
  var idx = {};
  nodes.forEach(function (n, i) { idx[n._id] = i; });
  return (pois || []).map(function (p) {
    var i = idx[p.nodeFrom];
    var j = idx[p.nodeTo || p.nodeFrom];
    if (i === undefined || j === undefined) return null;
    var lo = Math.min(cum[i], cum[j]);
    var hi = Math.max(cum[i], cum[j]);
    var pad = p.padKm || 0;
    return { poi: p, lo: lo - pad, hi: hi + pad };
  }).filter(Boolean);
}

function themeHits(ranges, fromKm, toKm, themes, poiFilter, total) {
  var hits = [];
  ranges.forEach(function (r) {
    var p = r.poi;
    if (poiFilter && poiFilter.length && !poiFilter.some(function (f) { return p.name.indexOf(f) >= 0; })) return;
    if (!(poiFilter && poiFilter.length) && themes.length && !(p.themes.some(function (t) { return themes.indexOf(t) >= 0; }))) return;
    var covered = fromKm < r.hi && toKm > r.lo;
    if (!covered && total && toKm > total) covered = fromKm < r.hi + total && toKm - total > r.lo;
    if (covered) hits.push(p);
  });
  return hits;
}

function themeCoverage(hits, themes) {
  if (!themes.length) return 1;
  var covered = {};
  hits.forEach(function (p) { p.themes.forEach(function (t) { if (themes.indexOf(t) >= 0) covered[t] = 1; }); });
  return Object.keys(covered).length / themes.length;
}

function fmtTime(km, paceSec) {
  var sec = Math.round(km * paceSec);
  var m = Math.floor(sec / 60);
  var s = sec % 60;
  return m + ':' + (s < 10 ? '0' : '') + s;
}

// 主入口：返回按评分排序的候选列表
function plan(opts) {
  var nodes = opts.nodes;
  var segments = opts.segments;
  var target = opts.target;
  var pace = opts.pace || 330;
  var themes = opts.themes || [];
  var poiFilter = opts.poiFilter || null;
  var startName = opts.start || null;
  var top = opts.top || 10;
  var themeMode = themes.length > 0 || (poiFilter && poiFilter.length > 0);

  var ring = buildRing(nodes, segments);
  var cum = ring.cum;
  var total = ring.total;
  var pois = opts.pois || loadPois(opts.routeId || '');
  var ranges = poiRanges(nodes, cum, pois);
  var tol = Math.max(0.3, target * 0.06);
  var n = nodes.length;
  var isLoop = opts.isLoop !== undefined ? opts.isLoop : detectLoop(nodes, segments);
  var kinds = ['p2p', 'outback'];
  if (isLoop && Math.abs(total - target) <= tol) kinds.push('loop');

  var cands = [];
  kinds.forEach(function (kind) {
    for (var i = 0; i < n; i++) {
      for (var j = 0; j < n; j++) {
        if (kind === 'loop' && (i !== j || !isLoop)) continue;
        if (kind !== 'loop' && i === j) continue;
        // 线性路线不支持跨端点环绕（j<i 无意义）
        if (!isLoop && j < i) continue;
        var L = arcLen(cum, total, i, j);
        var eff = kind === 'outback' ? 2 * L : L;
        var diff = Math.abs(eff - target);
        if (diff > tol) continue;
        var kFrom, kTo;
        if (j > i) { kFrom = cum[i]; kTo = cum[j]; }
        else if (kind === 'loop') { kFrom = 0; kTo = total; }
        else { kFrom = cum[i]; kTo = total + cum[j]; }
        var hits = themeHits(ranges, kFrom, kTo, themes, poiFilter, total);
        var ai = nodeAccess(nodes[i]);
        var aj = nodeAccess(nodes[j]);
        var access, accessNote;
        if (kind === 'outback') {
          access = ai.score;
          accessNote = ai.note + '（折返点：' + nodes[j].name + '）';
        } else {
          access = (ai.score + aj.score) / 2;
          accessNote = ai.score >= aj.score ? ai.note : aj.note;
        }
        var idxs = j > i ? range(i, j) : range(i, n).concat(range(0, j));
        var hl = [];
        idxs.forEach(function (k) { if (HIGHLIGHT_TYPES[nodes[k].type]) hl.push(nodes[k].name); });
        var match = Math.max(0, 1 - diff / tol);
        var score;
        if (themeMode) {
          score = themeCoverage(hits, themes) * 150 + hits.length * 12 + match * 100 + access * 10 + hl.length * 2;
        } else {
          score = match * 100 + access * 10 + hl.length * 2;
        }
        if (startName && nodes[i].name.indexOf(startName) < 0 && nodes[j].name.indexOf(startName) < 0) continue;
        cands.push({
          kind: kind,
          from: i, to: j,
          fromName: nodes[i].name, toName: nodes[j].name,
          arcKm: Math.round(L * 1000) / 1000,
          effKm: Math.round(eff * 1000) / 1000,
          diffKm: Math.round(diff * 1000) / 1000,
          estTime: fmtTime(eff, pace),
          accessNote: accessNote,
          highlights: hl,
          themeHits: hits.map(function (p) {
            return { name: p.name, themes: p.themes, confidence: p.confidence };
          }),
          themeCoverage: themes.length ? Math.round(themeCoverage(hits, themes) * 100) / 100 : null,
          score: Math.round(score * 10) / 10,
          // 弧段节点序列（用于地图预览取几何）
          nodeIdxs: idxs
        });
      }
    }
  });
  cands.sort(function (a, b) { return b.score - a.score; });
  // 整圈候选去重：同一环线从不同起点出发是同一路线，只保留便利性最高的一个
  var seenLoop = false;
  cands = cands.filter(function (c) {
    if (c.kind !== 'loop') return true;
    if (seenLoop) return false;
    seenLoop = true;
    return true;
  });
  return { total: Math.round(total * 1000) / 1000, tol: tol, candidates: cands.slice(0, top) };
}

function range(a, b) {
  var r = [];
  for (var i = a; i < b; i++) r.push(i);
  return r;
}

module.exports = {
  THEMES: THEMES,
  loadPois: loadPois,
  plan: plan,
  buildRing: buildRing,
  arcLen: arcLen,
  fmtTime: fmtTime
};
