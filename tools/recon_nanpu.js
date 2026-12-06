// 南浦 Node 对账
var planner = require('../miniprogram/utils/planner.js');
var seed = require('../miniprogram/data/route-nanpu_ring.js');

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
  var cands = res.candidates || [];
  cands.slice(0, 3).forEach(function (c) {
    console.log('  ' + c.arcKm.toFixed(2) + 'km  ' + c.fromName + ' -> ' + c.toName +
      '  [' + c.kind + '] score=' + c.score.toFixed(1) +
      (c.accessNote ? ' | ' + c.accessNote : ''));
    if (c.themeHits && c.themeHits.length) {
      console.log('    主题: ' + c.themeHits.map(function (h) { return h.name; }).join(' / '));
    }
  });
}

show('目标 5km', { target: 5 });
show('目标 8km 花季', { target: 8, themes: ['花季'] });
show('目标 9km（全线）', { target: 9 });
show('目标 12km（超全线）', { target: 12 });
