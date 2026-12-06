// 世博 Node 对账
var planner = require('../miniprogram/utils/planner.js');
var seed = require('../miniprogram/data/route-expo_ring.js');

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
  (res.candidates || []).slice(0, 3).forEach(function (c) {
    console.log('  ' + c.arcKm.toFixed(2) + 'km  ' + c.fromName + ' -> ' + c.toName +
      '  [' + c.kind + '] score=' + c.score.toFixed(1) +
      (c.accessNote ? ' | ' + c.accessNote : ''));
    if (c.themeHits && c.themeHits.length) {
      console.log('    主题: ' + c.themeHits.map(function (h) { return h.name; }).join(' / '));
    }
  });
}

show('目标 6km', { target: 6 });
show('目标 11km（全线）', { target: 11 });
show('目标 12km 江景日落', { target: 12, themes: ['江景', '日落'] });
