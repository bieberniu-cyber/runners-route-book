// miniprogram/utils/qqmap.js — 腾讯位置服务 WebService API 封装
// 能力：步行路径规划（城市道路导航段）+ POI 搜索（起点关键字定位）
// 坐标系：入参/出参均为 GCJ-02（与展示层数据、wx.getLocation(gcj02) 一致）
// 依赖 config.js 的 QQMAP_KEY；未配置 key 时 walkRoute/poiSearch 直接 reject，
// 调用方（crossplanner/跨路线页）捕获后降级为直线估算。
var config = require('../config.js');

var BASE = 'https://apis.map.qq.com';

function hasKey() {
  var k = config.QQMAP_KEY;
  return !!(k && k.indexOf('YOUR') < 0 && k.length >= 20);
}

function request(path, params) {
  var qs = Object.keys(params).map(function (k) {
    return k + '=' + encodeURIComponent(params[k]);
  }).join('&');
  return new Promise(function (resolve, reject) {
    if (!hasKey()) { reject(new Error('NOT_KEYED')); return; }
    wx.request({
      url: BASE + path + '?' + qs + '&key=' + config.QQMAP_KEY,
      success(res) {
        var d = res.data;
        if (d && d.status === 0) resolve(d);
        else reject(new Error('qqmap[' + (d && d.status) + '] ' + (d && d.message)));
      },
      fail: reject
    });
  });
}

// 腾讯 polyline 压缩解码：数组 [lat1,lng1,dLat2*1e6,dLng2*1e6,...] → [[lat,lng],...]
// 官方算法：coors[i] = coors[i-2] + coors[i]/1000000（i>=2），首两位为绝对坐标
function decodePolyline(coors) {
  if (!coors || !coors.length) return [];
  var c = (typeof coors === 'string') ? coors.split(',').map(Number) : coors.slice();
  for (var i = 2; i < c.length; i++) {
    c[i] = Number(c[i - 2]) + Number(c[i]) / 1000000;
  }
  var out = [];
  for (var j = 0; j + 1 < c.length; j += 2) {
    out.push([c[j], c[j + 1]]);
  }
  return out;
}

// 步行路径规划：from/to = {lat,lng}（GCJ-02）
// 端点：/ws/direction/v1/walking/（实测 2026-10-15：4.13km/63min/18 steps 正常返回）
// 返回 {km, min, points:[[lat,lng],...], real:true}
function walkRoute(from, to) {
  return request('/ws/direction/v1/walking/', {
    from: from.lat + ',' + from.lng,
    to: to.lat + ',' + to.lng
  }).then(function (d) {
    var result = d.result || {};
    var r = result.routes && result.routes[0];
    if (!r) throw new Error('无步行路线');
    // 轨迹点：优先路线级 polyline；部分版本在 steps[].polyline，做兼容
    var pts = [];
    if (r.polyline && r.polyline.length > 3) {
      pts = decodePolyline(r.polyline);
    } else {
      (r.steps || []).forEach(function (s) {
        if (s.polyline && s.polyline.length > 3) {
          decodePolyline(s.polyline).forEach(function (p) { pts.push(p); });
        }
      });
    }
    return {
      km: Math.round(r.distance / 100) / 10,   // 米 → km（1 位小数）
      min: Math.round(r.duration),              // 分钟
      points: pts,
      real: true
    };
  });
}

// POI 关键字搜索（起点定位用）：返回 [{title, lat, lng, addr}]
// 注意实测响应结构：{status, count, data:[...]}，data 在顶层而非 result 下
function poiSearch(keyword, region) {
  return request('/ws/place/v1/search', {
    keyword: keyword,
    boundary: 'region(' + (region || '上海') + ',0)'
  }).then(function (d) {
    return (d.data || []).slice(0, 5).map(function (x) {
      return { title: x.title, lat: x.location.lat, lng: x.location.lng, addr: x.address || '' };
    });
  });
}

// 公交/地铁接驳规划（2026-10-15 实测响应结构）：
// route: {distance(m), duration(min), price(分), tags, steps[]}
// step:  {mode: 'WALKING'|'TRANSIT', distance, duration, polyline}
//        TRANSIT 的线详情在 lines[0]: {vehicle:'SUBWAY'|'BUS', title:'地铁18号线',
//        station_count, geton:{title,exit}, getoff:{title}, duration, polyline}
// 返回 {km, min, price, points, segTexts:[{text,min}], real:true, transit:true}
function transitRoute(from, to) {
  return request('/ws/direction/v1/transit/', {
    from: from.lat + ',' + from.lng,
    to: to.lat + ',' + to.lng
  }).then(function (d) {
    var result = d.result || {};
    var r = (result.routes || [])[0];
    if (!r) throw new Error('无公交/地铁方案');
    var pts = [];
    var segTexts = [];
    (r.steps || []).forEach(function (s) {
      if (s.mode === 'TRANSIT') {
        var line = (s.lines || [])[0] || {};
        decodePolyline(line.polyline || s.polyline || []).forEach(function (p) { pts.push(p); });
        segTexts.push({
          text: (line.vehicle === 'SUBWAY' ? '🚇 ' : '🚌 ') + (line.title || '公交') +
            (line.geton ? ' ' + line.geton.title : '') +
            (line.getoff ? '→' + line.getoff.title : '') +
            (line.station_count ? '（' + line.station_count + ' 站）' : ''),
          min: (line.duration || 0)
        });
      } else if (s.distance > 0) {
        decodePolyline(s.polyline || []).forEach(function (p) { pts.push(p); });
        segTexts.push({ text: '🚶 步行 ' + Math.round(s.distance / 100) / 10 + 'km', min: s.duration || 0 });
      }
    });
    return {
      km: Math.round(r.distance / 100) / 10,
      min: Math.round(r.duration),
      price: (r.price && r.price > 0) ? ' · ' + (r.price / 100).toFixed(1) + ' 元' : '',
      points: pts,
      segTexts: segTexts,
      real: true,
      transit: true
    };
  });
}

module.exports = { hasKey, walkRoute, transitRoute, poiSearch, decodePolyline };
