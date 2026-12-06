#!/usr/bin/env node
/**
 * build_chat_knowledge.js — 从五条路线种子生成 ECNU 聊天助手的路线知识库
 *
 * 输出：miniprogram/data/chat-knowledge.js（module.exports，精简文本知识）
 * 用途：注入 ChatECNU 模型的 system prompt，使模型对路线节点/河段/POI 了如指掌
 */
var fs = require('fs');
var path = require('path');
var ROOT = 'C:/Users/biebe/WorkBuddy/跑者路书/';

var ROUTES = [
  { id: 'ljz_water_ring', label: '陆家嘴水环' },
  { id: 'dongan_greenway', label: '东岸绿道' },
  { id: 'huamu_ring', label: '花木水环' },
  { id: 'nanpu_ring', label: '南浦水环' },
  { id: 'expo_ring', label: '世博水环' },
];

var out = ROUTES.map(function (r) {
  var seed = require(ROOT + 'miniprogram/data/route-' + r.id + '.js');
  var nodes = seed.nodes.map(function (n) {
    return {
      id: n._id,
      name: n.name,
      km: Math.round((n.snapKm || 0) * 100) / 100,
      note: (n.access && n.access.note) || n.note || '',
    };
  });
  var waterways = [];
  seed.segments.forEach(function (s) {
    var ww = (s.attributes && s.attributes.waterway) || '';
    if (ww && waterways.indexOf(ww) < 0) waterways.push(ww);
  });
  var pois = (seed.pois || []).map(function (p) {
    return {
      name: p.name,
      themes: (p.themes || []).join('/'),
      approx: p.confidence === 'approx',
      node: p.nodeFrom,
      note: (p.note || '').slice(0, 80),
    };
  });
  var gaps = seed.segments
    .filter(function (s) { return /缺口/.test((s.attributes && s.attributes.waterway) || ''); })
    .map(function (s) { return (s.attributes && s.attributes.note) || ''; });
  return {
    id: r.id,
    label: r.label,
    name: seed.route.name,
    loop: seed.route.isLoop !== false,
    totalKm: seed.route.totalKm,
    officialKm: seed.route.officialLengthKm,
    officialNote: (seed.route.officialLengthNote || '').slice(0, 600),
    nodes: nodes,
    waterways: waterways,
    pois: pois,
    gaps: gaps,
  };
});

var js = '// miniprogram/data/chat-knowledge.js — ECNU 聊天助手路线知识库\n'
  + '// 由 tools/build_chat_knowledge.js 从五条路线种子自动生成，勿手改\n'
  + '// 更新路线后重跑：node tools/build_chat_knowledge.js\n'
  + 'module.exports = ' + JSON.stringify(out, null, 1).replace(/<\//g, '<\\/') + ';\n';

var outPath = path.join(ROOT, 'miniprogram/data/chat-knowledge.js');
fs.writeFileSync(outPath, js, 'utf-8');
console.log('已写出:', outPath, (js.length / 1024).toFixed(1) + 'KB');
out.forEach(function (r) {
  console.log(' ', r.label, r.totalKm.toFixed(2) + 'km', r.nodes.length + '节点', r.pois.length + 'POI', '缺口', r.gaps.length);
});
