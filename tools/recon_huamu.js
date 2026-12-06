// 花木 v7 Node 对账：planner.plan(花木种子) vs Python route_planner 结果
var planner = require('../miniprogram/utils/planner.js');
var seed = require('../miniprogram/data/route-huamu_ring.js');

function show(title, opts) {
  var res = planner.plan({
    routeId: seed.route.routeId,
    nodes: seed.nodes,
    segments: seed.segments,
    isLoop: seed.route.isLoop,
    pois: seed.pois || [],
    top: 3,
    target: opts.target,
    themes: opts.themes || []
  });
  console.log('== ' + title);
  var cands = res.candidates || res.list || res;
  if (!Array.isArray(cands)) { console.log(JSON.stringify(res).slice(0, 300)); return; }
  cands.slice(0, 3).forEach(function (c) {
    console.log('  ' + (c.km != null ? c.km : c.len) + 'km  ' +
      (c.fromName || (c.from && c.from.name) || '') + ' → ' +
      (c.toName || (c.to && c.to.name) || '') +
      '  [' + (c.kind || c.type || '') + ']' +
      (c.score != null ? '  score=' + c.score : ''));
  });
}

show('目标 8km（无主题）', { target: 8 });
show('目标 12km 花季主题', { target: 12, themes: ['花季'] });
show('目标 20km（整圈）', { target: 20 });
show('目标 25km（超全线）', { target: 25 });
