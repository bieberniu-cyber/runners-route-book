// 花木 v8 Node 对账 + 几何质检
var planner = require('../miniprogram/utils/planner.js');
var seed = require('../miniprogram/data/route-huamu_ring.js');

// 几何质检：种子 geometry 长跳与尖刺
function hav(a, b) {
  var rad = Math.PI / 180;
  var dLat = (b.lat - a.lat) * rad, dLng = (b.lng - b.lng) * rad;
  var s = Math.sin(dLat / 2) ** 2 + Math.cos(a.lat * rad) * Math.cos(b.lat * rad) * Math.sin(dLng / 2) ** 2;
  return 6371000 * 2 * Math.atan2(Math.sqrt(s), Math.sqrt(1 - s));
}
var pts = [];
(seed.segments || []).forEach(function (s) {
  var g = s.geometry && s.geometry.coordinates || [];
  g.forEach(function (c) { pts.push({ lat: c[1], lng: c[0] }); });
});
console.log('种子几何点:', pts.length);
var maxJump = 0, nJump = 0;
for (var i = 1; i < pts.length; i++) {
  var d = hav(pts[i - 1], pts[i]);
  if (d > maxJump) maxJump = d;
  if (d > 300) { nJump++; if (nJump <= 5) console.log('  长跳 ' + d.toFixed(0) + 'm @', i); }
}
console.log('最大点间距:', maxJump.toFixed(0) + 'm，>300m 跳点数:', nJump);

// 规划器对账
function show(title, opts) {
  var res = planner.plan({
    routeId: seed.route.routeId, nodes: seed.nodes, segments: seed.segments,
    isLoop: seed.route.isLoop, pois: seed.pois || [], top: 3,
    target: opts.target, themes: opts.themes || []
  });
  console.log('== ' + title);
  (res.candidates || []).slice(0, 3).forEach(function (c) {
    console.log('  ' + c.arcKm.toFixed(2) + 'km  ' + c.fromName + ' -> ' + c.toName +
      '  [' + c.kind + '] score=' + c.score.toFixed(1) + (c.accessNote ? ' | ' + c.accessNote : ''));
    if (c.themeHits && c.themeHits.length) {
      console.log('    主题: ' + c.themeHits.map(function (h) { return h.name; }).join(' / '));
    }
  });
}
show('目标 8km', { target: 8 });
show('目标 14km', { target: 14 });
show('目标 16.6km（整圈）', { target: 16.6 });
show('目标 10km 花季', { target: 10, themes: ['花季'] });
