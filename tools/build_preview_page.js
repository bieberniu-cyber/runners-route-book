#!/usr/bin/env node
/**
 * build_preview_page.js — 生成五条路线 PC Web 预览页（腾讯地图 GL JS 代理模式）
 *
 * 输入：miniprogram/data/route-*.js（WGS-84 种子）
 * 输出：prototypes/all-routes-preview.html（GCJ-02，浏览器直接打开）
 *
 * 合规：腾讯地图 GL JS + _TMapSecurityConfig 代理（无前端 key），GCJ-02 坐标。
 */
var fs = require('fs');
var path = require('path');
var ROOT = 'C:/Users/biebe/WorkBuddy/跑者路书/';
var coord = require(ROOT + 'miniprogram/utils/coord-transform.js');

var ROUTES = [
  { id: 'ljz_water_ring', color: '#378ADD', label: '陆家嘴水环' },
  { id: 'dongan_greenway', color: '#0E9F6E', label: '东岸绿道' },
  { id: 'huamu_ring', color: '#D97706', label: '花木水环' },
  { id: 'nanpu_ring', color: '#7C3AED', label: '南浦水环' },
  { id: 'expo_ring', color: '#DC2626', label: '世博水环' },
];

function gcj(lon, lat) { return coord.wgs84ToGcj02(lon, lat); }

var routesData = ROUTES.map(function (r) {
  var seed = require(ROOT + 'miniprogram/data/route-' + r.id + '.js');
  var nodes = seed.nodes.map(function (n) {
    var c = gcj(n.location.lon, n.location.lat);
    return {
      id: n._id, name: n.name, type: n.type,
      lat: c[1], lng: c[0], snapKm: n.snapKm,
      access: n.access ? n.access.score + '★ ' + n.access.note : '',
    };
  });
  var segments = seed.segments.map(function (s) {
    return {
      id: s._id, seq: s.seq,
      waterway: (s.attributes && s.attributes.waterway) || '',
      note: (s.attributes && s.attributes.note) || '',
      lengthKm: s.lengthKm,
      gap: /缺口/.test((s.attributes && s.attributes.waterway) || ''),
      path: s.geometry.coordinates.map(function (p) {
        var c = gcj(p[0], p[1]);
        return [c[1], c[0]];
      }),
    };
  });
  var pois = (seed.pois || []).map(function (p) {
    var from = nodes.filter(function (n) { return n.id === p.nodeFrom; })[0];
    if (!from) return null;
    return { id: p.id, name: p.name, themes: p.themes, confidence: p.confidence, node: from };
  }).filter(Boolean);
  return {
    id: r.id, color: r.color, label: r.label,
    name: seed.route.name,
    totalKm: seed.route.totalKm,
    isLoop: seed.route.isLoop !== false,
    officialKm: seed.route.officialLengthKm,
    nodes: nodes, segments: segments, pois: pois,
    gaps: segments.filter(function (s) { return s.gap; }),
  };
});

var payload = JSON.stringify(routesData)
  .replace(/<\//g, '<\\/');  // 防 </script> 注入

var html = `<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>跑者路书 · 五条路线预览</title>
<style>
  html, body { margin:0; padding:0; height:100%; font-family:-apple-system,"PingFang SC","Microsoft YaHei",sans-serif; background:#F5F4F0; }
  #app { display:flex; height:100vh; }
  #side { width:320px; min-width:320px; background:#FFFFFF; border-right:1px solid #E3E0D8; overflow-y:auto; padding:14px; box-sizing:border-box; }
  #map { flex:1; height:100vh; }
  h1 { font-size:16px; margin:0 0 4px; color:#1F1E1B; }
  .sub { font-size:12px; color:#6B6960; margin-bottom:12px; }
  .route-card { border:1px solid #E3E0D8; border-radius:10px; padding:10px 11px; margin-bottom:9px; cursor:pointer; background:#FCFBF8; }
  .route-card:hover { border-color:#B9B5A8; }
  .route-card.off { opacity:.45; }
  .rc-head { display:flex; align-items:center; gap:7px; }
  .dot { width:11px; height:11px; border-radius:50%; flex:none; }
  .rc-name { font-size:13.5px; font-weight:600; color:#1F1E1B; flex:1; }
  .rc-km { font-size:12px; color:#6B6960; }
  .rc-meta { font-size:11.5px; color:#6B6960; margin-top:5px; line-height:1.55; }
  .rc-meta b { color:#3D3B35; }
  .gap-tag { display:inline-block; background:#FDE8E8; color:#B42318; font-size:10.5px; border-radius:4px; padding:1px 5px; margin-top:4px; }
  .legend { font-size:11.5px; color:#6B6960; margin-top:10px; line-height:1.9; }
  .legend .sw { display:inline-block; width:22px; height:0; border-top:3px solid; vertical-align:middle; margin-right:6px; }
  .legend .gapsw { border-top:3px dashed #DC2626; }
  .tip { position:absolute; z-index:99; background:#1F1E1B; color:#fff; font-size:12px; padding:7px 10px; border-radius:7px; max-width:260px; display:none; pointer-events:none; line-height:1.5; }
  .tip b { color:#FFD166; }
  .tip .approx { color:#9BB8D3; }
  #fitBtn { font-size:12px; border:1px solid #D8D4C8; background:#fff; border-radius:7px; padding:5px 11px; cursor:pointer; margin-bottom:10px; }
  #fitBtn:hover { background:#F0EEE7; }
</style>
<script type="text/javascript">
  window._TMapSecurityConfig = {
    serviceHost: 'http://127.0.0.1:__WB_HTTP_PORT__/_TMapService/_wbt/__WB_TMAP_SECRET__',
  };
</script>
<script src="https://map.qq.com/api/gljs?v=1.exp"></script>
</head>
<body>
<div id="app">
  <div id="side">
    <h1>跑者路书 · 五条路线预览</h1>
    <div class="sub">PC Web 质检视图 · 点击路线卡片可全览/隐藏 · 点击节点或 POI 看详情</div>
    <button id="fitBtn">⤢ 全览五条路线</button>
    <div id="cards"></div>
    <div class="legend">
      <div><span class="sw" style="border-color:#378ADD"></span>路线轨迹（实线）</div>
      <div><span class="sw gapsw"></span>陆上过渡缺口（待勘校）</div>
      <div>● 节点（起终点为双环） ◆ POI（虚边=位置约）</div>
      <div style="margin-top:6px;color:#9C998F">坐标系 GCJ-02 · 底图腾讯地图</div>
    </div>
  </div>
  <div id="map"></div>
</div>
<div class="tip" id="tip"></div>
<script>
var ROUTES = ${payload};
var map = new TMap.Map('map', { zoom: 11.5, center: new TMap.LatLng(31.215, 121.545), viewMode: '2D' });

function svgIcon(kind, color) {
  var svg = kind === 'poi'
    ? '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18"><path d="M9 1 L17 9 L9 17 L1 9 Z" fill="' + color + '" fill-opacity="' + (kind === 'poiA' ? '.55' : '.95') + '" stroke="#fff" stroke-width="1.4" stroke-dasharray="' + (kind === 'poiA' ? '2 1.5' : '0') + '"/></svg>'
    : '<svg xmlns="http://www.w3.org/2000/svg" width="13" height="13"><circle cx="6.5" cy="6.5" r="5" fill="' + color + '" stroke="#fff" stroke-width="2"/></svg>';
  return 'data:image/svg+xml,' + encodeURIComponent(svg);
}

var layers = {};
var tip = document.getElementById('tip');

function showTip(html, evt) {
  tip.innerHTML = html;
  tip.style.display = 'block';
  var x = evt.point ? evt.point.x : (evt.clientX || 0);
  var y = evt.point ? evt.point.y : (evt.clientY || 0);
  tip.style.left = (x + 14) + 'px';
  tip.style.top = (y + 14) + 'px';
}
function hideTip() { tip.style.display = 'none'; }

function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c]; }); }

function buildRoute(r) {
  // 轨迹：普通段实线 + 缺口段红色虚线（独立 layer）
  var normalGeoms = [], gapGeoms = [];
  r.segments.forEach(function (s) {
    var g = { id: r.id + '_s' + s.seq, styleId: s.gap ? 'gap' : 'main', paths: s.path.map(function (p) { return new TMap.LatLng(p[0], p[1]); }) };
    (s.gap ? gapGeoms : normalGeoms).push(g);
  });
  var poly = new TMap.MultiPolyline({
    map: map,
    styles: {
      main: new TMap.PolylineStyle({ color: r.color, width: 4, borderWidth: 1, borderColor: '#FFFFFF' }),
      gap: new TMap.PolylineStyle({ color: '#DC2626', width: 2.5, borderWidth: 0, borderColor: '#DC2626', lineCap: 'round' }),
    },
    geometries: normalGeoms.concat(gapGeoms),
  });

  // 节点
  var nodeGeoms = r.nodes.map(function (n, i) {
    var isEnd = (i === 0 || i === r.nodes.length - 1);
    return {
      id: r.id + '_n_' + n.id, styleId: isEnd ? 'end' : 'node',
      position: new TMap.LatLng(n.lat, n.lng),
      properties: { title: n.name, access: n.access, route: r.label, km: n.snapKm },
    };
  });
  var markers = new TMap.MultiMarker({
    map: map,
    styles: {
      node: new TMap.MarkerStyle({ width: 13, height: 13, src: svgIcon('node', r.color), anchor: { x: 6.5, y: 6.5 } }),
      end: new TMap.MarkerStyle({ width: 17, height: 17, src: svgIcon('node', r.color), anchor: { x: 8.5, y: 8.5 } }),
    },
    geometries: nodeGeoms,
  });

  // POI
  var poiGeoms = r.pois.map(function (p, i) {
    return {
      id: r.id + '_p_' + p.id, styleId: p.confidence === 'approx' ? 'poiA' : 'poi',
      position: new TMap.LatLng(p.node.lat, p.node.lng),
      properties: { title: p.name, themes: (p.themes || []).join('/'), conf: p.confidence, route: r.label },
    };
  });
  var poiMarkers = new TMap.MultiMarker({
    map: map,
    styles: {
      poi: new TMap.MarkerStyle({ width: 16, height: 16, src: svgIcon('poi', r.color), anchor: { x: 8, y: 8 } }),
      poiA: new TMap.MarkerStyle({ width: 16, height: 16, src: svgIcon('poiA', r.color), anchor: { x: 8, y: 8 } }),
    },
    geometries: poiGeoms,
  });

  function onMarkerClick(evt) {
    var p = evt.geometry.properties || {};
    var html = '<b>' + esc(p.route) + '</b><br>' + esc(p.title);
    if (p.km !== undefined) html += '<br>里程 ' + Number(p.km).toFixed(2) + 'km';
    if (p.access) html += '<br>' + esc(p.access);
    if (p.themes) html += '<br>主题：' + esc(p.themes) + (p.conf === 'approx' ? ' <span class="approx">（位置约）</span>' : '');
    showTip(html, evt);
  }
  markers.on('click', onMarkerClick);
  poiMarkers.on('click', onMarkerClick);
  poly.on('click', function (evt) {
    var g = evt.geometry;
    var s = r.segments.filter(function (x) { return (r.id + '_s' + x.seq) === g.id; })[0];
    if (!s) return;
    showTip('<b>' + esc(r.label) + '</b><br>' + esc(s.waterway || ('段 ' + s.seq)) + '<br>' + s.lengthKm.toFixed(2) + 'km' + (s.note ? '<br><span style="color:#B9B5A8">' + esc(s.note) + '</span>' : '') + (s.gap ? '<br><span style="color:#FCA5A5">陆上过渡 · 待勘校</span>' : ''), evt);
  });

  return { poly: poly, markers: markers, poiMarkers: poiMarkers };
}

var cardsEl = document.getElementById('cards');
var visible = {};
ROUTES.forEach(function (r, idx) {
  layers[r.id] = buildRoute(r);
  visible[r.id] = true;
  var card = document.createElement('div');
  card.className = 'route-card';
  card.id = 'card_' + r.id;
  var gapHtml = r.gaps.length ? '<div class="gap-tag">⚠ ' + r.gaps.length + ' 处陆上缺口待勘校</div>' : '';
  card.innerHTML =
    '<div class="rc-head"><span class="dot" style="background:' + r.color + '"></span>' +
    '<span class="rc-name">' + esc(r.label) + '</span>' +
    '<span class="rc-km">' + r.totalKm.toFixed(2) + 'km</span></div>' +
    '<div class="rc-meta">' + (r.isLoop ? '闭环' : '线性') + ' · ' + r.nodes.length + '节点 · ' + r.segments.length + '段 · 官方口径 ' + r.officialKm + 'km · POI ' + r.pois.length + ' 个</div>' + gapHtml;
  card.onclick = function () {
    visible[r.id] = !visible[r.id];
    var lay = layers[r.id];
    [lay.poly, lay.markers, lay.poiMarkers].forEach(function (l) { visible[r.id] ? l.setMap(map) : l.setMap(null); });
    card.classList.toggle('off', !visible[r.id]);
    if (visible[r.id]) fitRoute(r);
  };
  cardsEl.appendChild(card);
});

function fitRoute(r) {
  var lats = [], lngs = [];
  r.segments.forEach(function (s) { s.path.forEach(function (p) { lats.push(p[0]); lngs.push(p[1]); }); });
  if (!lats.length) return;
  var sw = new TMap.LatLng(Math.min.apply(null, lats), Math.min.apply(null, lngs));
  var ne = new TMap.LatLng(Math.max.apply(null, lats), Math.max.apply(null, lngs));
  map.fitBounds(new TMap.LatLngBounds(sw, ne), { padding: 60 });
}

document.getElementById('fitBtn').onclick = function () {
  var lats = [], lngs = [];
  ROUTES.forEach(function (r) { if (!visible[r.id]) return; r.segments.forEach(function (s) { s.path.forEach(function (p) { lats.push(p[0]); lngs.push(p[1]); }); }); });
  if (!lats.length) return;
  var sw = new TMap.LatLng(Math.min.apply(null, lats), Math.min.apply(null, lngs));
  var ne = new TMap.LatLng(Math.max.apply(null, lats), Math.max.apply(null, lngs));
  map.fitBounds(new TMap.LatLngBounds(sw, ne), { padding: 60 });
};
map.on('click', hideTip);
</script>
</body>
</html>
`;

var out = path.join(ROOT, 'prototypes/all-routes-preview.html');
fs.writeFileSync(out, html, 'utf-8');
console.log('已写出:', out);
ROUTES.forEach(function (r) {
  var d = routesData.filter(function (x) { return x.id === r.id; })[0];
  console.log(' ', r.label, d.totalKm.toFixed(2) + 'km', d.nodes.length + '节点', d.segments.length + '段', 'POI', d.pois.length, '缺口', d.gaps.length);
});
