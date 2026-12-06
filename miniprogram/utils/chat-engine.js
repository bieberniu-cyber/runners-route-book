// miniprogram/utils/chat-engine.js — 聊天助手"路路"的引擎层（无 wx 依赖，可 Node 对账）
// 职责：system prompt 构建（五路线知识 + 工具铁律）、工具定义、工具执行。
// 工具在前端本地执行（腾讯位置服务），结果回传模型，循环直至产出最终回答。
// ctx = { nodeIndex: [{name, routeId, routeName, lat, lng}], details: {routeId: routeData} }
var config = require('../config.js');
var K = require('../data/chat-knowledge.js');
var qqmap = require('./qqmap.js');
var xp = require('./crossplanner.js');

// ---------- 工具定义（OpenAI tools 格式，ChatECNU 兼容） ----------
var TOOLS = [
  {
    type: 'function',
    function: {
      name: 'resolve_place',
      description: '把用户提到的地点名称解析成坐标。优先匹配五条跑步路线的节点名（离线），未命中时用腾讯地图 POI 搜索任意地点。返回候选列表（名称/坐标/所属路线）。',
      parameters: {
        type: 'object',
        properties: {
          keyword: { type: 'string', description: '地点名称，如「世纪公园2号门」「杨浦大桥」' }
        },
        required: ['keyword']
      }
    }
  },
  {
    type: 'function',
    function: {
      name: 'walking_distance',
      description: '计算两个地点之间的真实步行距离和时长（腾讯地图步行路径规划）。凡回答「从A到B多远/怎么去/走多久」必须先调用本工具获取真实数据，严禁用直线距离或经验估算代替。from/to 可传地点名称或「纬度,经度」。',
      parameters: {
        type: 'object',
        properties: {
          from: { type: 'string', description: '起点：地点名称或「纬度,经度」' },
          to: { type: 'string', description: '终点：地点名称或「纬度,经度」' }
        },
        required: ['from', 'to']
      }
    }
  },
  {
    type: 'function',
    function: {
      name: 'nearest_entries',
      description: '用户问「从某地出发去某条跑步路线怎么去/哪个门近/接驳多久」时调用：对目标路线全部节点按直线距离排序，取最近 3 个入口逐个计算真实步行距离/时长，返回入口列表（含节点 id，可在回答里输出 [节点:id] 标记）。route 传路线 id：ljz_water_ring / dongan_greenway / huamu_ring / nanpu_ring / expo_ring。',
      parameters: {
        type: 'object',
        properties: {
          route: { type: 'string', description: '路线 id' },
          from: { type: 'string', description: '起点：地点名称或「纬度,经度」' }
        },
        required: ['route', 'from']
      }
    }
  }
];
var TOOL_LABEL = {
  resolve_place: '定位地点',
  walking_distance: '步行规划',
  nearest_entries: '查找最近入口'
};

function buildSystemPrompt() {
  var L = [
    '你是跑步小程序「跑者路书」的路线助手"路路"。你对以下 5 条浦东跑步路线的每一个节点、里程、河段、POI、地铁站了如指掌，回答必须具体、给数据，绝不编造。',
    '',
    '【路线知识库】',
  ];
  K.forEach(function (r) {
    L.push('== ' + r.label + '（' + r.id + '）· ' + (r.loop ? '闭环' : '线性') + ' ' + r.totalKm + 'km（官方口径 ' + r.officialKm + 'km）==');
    L.push('节点里程：' + r.nodes.map(function (n) {
      return n.km + ' ' + n.name + (n.note ? '（' + n.note + '）' : '');
    }).join('；'));
    L.push('河段构成：' + (r.waterways.join('、') || '无'));
    L.push('POI：' + (r.pois.map(function (p) {
      return p.name + '[' + p.themes + ']' + (p.approx ? '（位置约）' : '');
    }).join('；') || '无'));
    if (r.gaps.length) L.push('已知缺口（待勘校）：' + r.gaps.join('；'));
    L.push('');
  });
  L.push('【地图工具（距离问题必用）】');
  L.push('你可以调用以下工具获取真实地图数据，调用后结果会以 role=tool 消息返回：');
  L.push('1. resolve_place(keyword) — 把地点名解析为坐标（先匹配路线节点，再腾讯 POI 搜索）');
  L.push('2. walking_distance(from, to) — 两地真实步行距离/时长（腾讯步行路径规划），并在地图上画出步行轨迹');
  L.push('3. nearest_entries(route, from) — 从起点去某条跑步路线的最近入口 + 各入口真实步行距离/时长');
  L.push('');
  L.push('【铁律（违反即错误回答）】');
  L.push('1. 任何涉及「从A到B多远/怎么去/要多久/哪个门近」的问题，必须先调用工具计算，严禁用直线距离、知识库节点里程或经验估算回答。知识库里的节点里程只是路线内部里程，不是城市步行距离，禁止混用。');
  L.push('2. 工具结果里 real=false 时，必须在回答中明确说明「这是直线估算，非真实步行距离」。');
  L.push('3. 引用工具算出的距离/时长，直接使用工具返回的数值，不要自行改算。');
  L.push('4. 工具失败或地点无法解析时，如实告诉用户原因，不要编造数字。');
  L.push('');
  L.push('【输出规则】');
  L.push('1. 提到某条路线时，在该回复的合适位置输出标记 [路线:路线id]，如 [路线:huamu_ring]');
  L.push('2. 提到某个具体节点时输出 [节点:节点id]，如 [节点:n_hm_gate2]；节点 id 可从知识库或 nearest_entries 工具结果获得');
  L.push('3. 标记会让小程序地图自动跳转展示，方便用户直观查看');
  L.push('4. 数据之外的问题（闲聊、跑步建议）正常回答，不必强行加标记');
  L.push('5. 知识库里没有的信息（如实时路况、天气）明确说不知道');
  return L.join('\n');
}

// ---------- 工具执行 ----------

// 地点名 → {ok, via, candidates:[{name,lat,lng,routeName?|addr?}]}
function resolvePlaceRaw(ctx, keyword) {
  var kw = String(keyword || '').trim();
  if (!kw) return Promise.resolve({ ok: false, note: '地点名称为空' });
  var nodeIndex = ctx.nodeIndex || [];
  var hits = nodeIndex.filter(function (x) { return x.name.indexOf(kw) >= 0; });
  if (!hits.length) {
    // 反向包含：用户输入更具体（如「世纪公园2号门」命中节点「世纪公园」）
    hits = nodeIndex.filter(function (x) { return kw.indexOf(x.name) >= 0 && x.name.length >= 3; });
  }
  if (hits.length) {
    return Promise.resolve({
      ok: true, via: 'node',
      candidates: hits.slice(0, 3).map(function (x) {
        return { name: x.name, lat: x.lat, lng: x.lng, routeName: x.routeName };
      })
    });
  }
  if (!qqmap.hasKey()) {
    return Promise.resolve({ ok: false, note: '「' + kw + '」不是路线节点，且未配置腾讯地图 key，无法搜索其他地点' });
  }
  return qqmap.poiSearch(kw).then(function (list) {
    if (!list.length) return { ok: false, note: '腾讯地图搜不到「' + kw + '」，请换更具体的名称' };
    return {
      ok: true, via: 'poi',
      candidates: list.slice(0, 3).map(function (x) { return { name: x.title, lat: x.lat, lng: x.lng, addr: x.addr }; })
    };
  }).catch(function (e) {
    return { ok: false, note: 'POI 搜索失败：' + (e.message || e) };
  });
}

// from/to 参数（名称或「纬度,经度」）→ {ok, pt:{name,lat,lng}}
function resolveSide(ctx, side) {
  var s = String(side == null ? '' : side).trim();
  var m = s.match(/^\s*(-?\d+(?:\.\d+)?)\s*[,，]\s*(-?\d+(?:\.\d+)?)\s*$/);
  if (m) {
    return Promise.resolve({ ok: true, pt: { name: '坐标(' + m[1] + ',' + m[2] + ')', lat: +m[1], lng: +m[2] } });
  }
  return resolvePlaceRaw(ctx, s).then(function (r) {
    if (!r.ok || !r.candidates.length) {
      return { ok: false, note: r.note || ('无法解析地点「' + s + '」') };
    }
    var c = r.candidates[0];
    return { ok: true, pt: { name: c.name, lat: c.lat, lng: c.lng }, candidates: r.candidates, via: r.via };
  });
}

// 步行规划不可用时的降级：直线 × 绕行系数（必须向模型标注 real:false）
function walkFallback(a, b, reason) {
  var dKm = xp.haversineKm(a, b);
  var km = Math.round(xp.estWalkKm(dKm) * 10) / 10;
  return Promise.resolve({
    content: JSON.stringify({
      ok: true, real: false, from: a.name, to: b.name,
      km: km, min: Math.round(km * xp.WALK_MIN_PER_KM),
      note: '步行规划不可用（' + reason + '），以上为直线距离 × 绕行系数 ' + xp.DETOUR + ' 的估算值，回答时必须说明是估算、非真实步行距离'
    })
  });
}

// 工具分发：返回 {content: JSON 字符串, preview?: {from,to,points}}
function execTool(ctx, name, args) {
  if (name === 'resolve_place') {
    return resolvePlaceRaw(ctx, args.keyword).then(function (r) {
      return { content: JSON.stringify(r) };
    });
  }
  if (name === 'walking_distance') {
    return Promise.all([resolveSide(ctx, args.from), resolveSide(ctx, args.to)])
      .then(function (rs) {
        var a = rs[0], b = rs[1];
        if (!a.ok || !b.ok) {
          return { content: JSON.stringify({ ok: false, note: a.note || b.note || '起点或终点无法解析' }) };
        }
        if (xp.haversineKm(a.pt, b.pt) < 0.05) {
          return { content: JSON.stringify({ ok: true, real: true, from: a.pt.name, to: b.pt.name, km: 0, min: 0, note: '起点与终点是同一地点，无需移动' }) };
        }
        if (!qqmap.hasKey()) return walkFallback(a.pt, b.pt, '未配置腾讯地图 key');
        return qqmap.walkRoute(a.pt, b.pt).then(function (w) {
          return {
            content: JSON.stringify({
              ok: true, real: true, from: a.pt.name, to: b.pt.name,
              km: w.km, min: w.min, note: '腾讯步行路径规划真实结果'
            }),
            preview: { from: a.pt, to: b.pt, points: w.points }
          };
        }).catch(function (e) {
          return walkFallback(a.pt, b.pt, e.message || String(e));
        });
      });
  }
  if (name === 'nearest_entries') {
    var routeId = String(args.route || '').trim();
    var d = (ctx.details || {})[routeId];
    if (!d) {
      return Promise.resolve({
        content: JSON.stringify({ ok: false, note: '路线「' + routeId + '」不存在。可用路线 id：' + Object.keys(ctx.details || {}).join(', ') })
      });
    }
    return resolveSide(ctx, args.from).then(function (o) {
      if (!o.ok) return { content: JSON.stringify({ ok: false, note: o.note }) };
      var ranked = xp.rankEntries(o.pt, d.nodes).slice(0, 3);
      var walkTasks = ranked.map(function (e) {
        if (!qqmap.hasKey()) return Promise.resolve(null);
        return qqmap.walkRoute(o.pt, { lat: e.node.location.lat, lng: e.node.location.lon })
          .catch(function () { return null; });
      });
      return Promise.all(walkTasks).then(function (walks) {
        var entries = ranked.map(function (e, i) {
          if (e.directKm < 0.05) {
            return { node: e.node.name, nodeId: e.node._id, km: 0, min: 0, real: true, note: '起点就在该节点上，无需接驳' };
          }
          return walks[i]
            ? { node: e.node.name, nodeId: e.node._id, km: walks[i].km, min: walks[i].min, real: true }
            : { node: e.node.name, nodeId: e.node._id, km: e.estKm, min: e.estMin, real: false };
        });
        var preview = null;
        if (walks[0]) {
          preview = {
            from: o.pt,
            to: { name: ranked[0].node.name, lat: ranked[0].node.location.lat, lng: ranked[0].node.location.lon },
            points: walks[0].points
          };
        }
        return {
          content: JSON.stringify({
            ok: true, route: d.route.name, routeId: routeId, from: o.pt.name,
            entries: entries,
            note: 'real=true 为腾讯步行规划真实结果；real=false 为直线×绕行系数估算'
          }),
          preview: preview
        };
      });
    });
  }
  return Promise.resolve({ content: JSON.stringify({ ok: false, note: '未知工具：' + name }) });
}

module.exports = { TOOLS, TOOL_LABEL, buildSystemPrompt, execTool, resolvePlaceRaw, resolveSide };
