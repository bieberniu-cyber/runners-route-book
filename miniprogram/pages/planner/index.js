// pages/planner/index.js — 规划器：目标距离 + 主题寻踪 → 候选路线
// 逻辑：utils/planner.js（移植自 tools/route_planner.py）
// 增强功能：📍定位起点 / ★候选收藏（本地 storage）/ 导出 GPX（剪贴板）/ 转发分享
var { loadRouteDetail, loadPois } = require('../../utils/data-source.js');
var planner = require('../../utils/planner.js');

var DEFAULT_ROUTE_ID = 'ljz_water_ring';
var ROUTE_ID = DEFAULT_ROUTE_ID;
var C_RING = '#378ADD';
var C_ARC = '#E5484D';
var LAT0 = 31.235;
var LON0 = 121.530;
var FAV_KEY = 'run_favorites';

var QUICK_KM = [5, 8, 10, 15, 21];
var PACES = [
  { label: '5:00', sec: 300 },
  { label: '5:30', sec: 330 },
  { label: '6:00', sec: 360 },
  { label: '6:30', sec: 390 }
];

function kindLabel(k) {
  return { p2p: '点对点', outback: '往返', loop: '整圈' }[k] || k;
}

// GCJ-02 平面近似距离（米），用于定位匹配最近节点
function distMeter(lon1, lat1, lon2, lat2) {
  var mx = (lon2 - lon1) * 111320 * Math.cos((LAT0 * Math.PI) / 180);
  var my = (lat2 - lat1) * 110540;
  return Math.sqrt(mx * mx + my * my);
}

Page({
  data: {
    loading: true,
    ready: false,        // 路线数据已就绪
    error: '',           // 加载失败提示（ready 恒 false 时展示）
    target: 8,
    quickKm: QUICK_KM,
    themes: Object.keys(planner.THEMES),
    themeDesc: planner.THEMES,
    selThemes: [],
    paces: PACES,
    paceIdx: 1,
    startName: '',
    tol: 0.5,
    ringTotal: 0,
    results: null,       // { total, tol, candidates }
    // 地图预览（展开的候选）
    previewSeq: -1,
    previewPolylines: [],
    previewMarkers: [],
    // 定位
    locating: false,
    // 收藏
    favOpen: false,
    favCount: 0,
    favorites: []
  },

  onLoad(opts) {
    opts = opts || {};
    if (opts.routeId) ROUTE_ID = opts.routeId;
    // 分享/收藏重跑进入：回填参数
    if (opts.target) this.setData({ target: Math.min(parseFloat(opts.target) || 8, 60) });
    if (opts.start) this.setData({ startName: decodeURIComponent(opts.start) });
    if (opts.themes) {
      var sel = decodeURIComponent(opts.themes).split(',').filter(function (t) { return !!planner.THEMES[t]; });
      this.setData({ selThemes: sel });
    }
    this._autoRun = !!opts.run; // 带 run=1 分享链接进入时自动生成
    this.refreshFavs();
    this.loadRoute();
  },

  loadRoute(cb) {
    var self = this;
    this.setData({ loading: true, ready: false, error: '', results: null, previewSeq: -1 });
    loadRouteDetail(ROUTE_ID)
      .then((d) => {
        self.routeData = d;
        self.setData({
          loading: false, ready: true, error: '',
          ringTotal: planner.buildRing(d.nodes, d.segments).total
        });
        if (self._autoRun) { self._autoRun = false; self.onGenerate(); }
        if (cb) cb();
      })
      .catch((e) => {
        console.error('[planner] 路线数据加载失败', e);
        this.setData({ loading: false, error: '路线数据加载失败，请重启小程序重试' });
      });
  },

  onTargetInput(e) {
    var v = parseFloat(e.detail.value);
    if (!isNaN(v) && v > 0) this.setData({ target: Math.min(v, 60) });
  },

  onQuickTap(e) {
    this.setData({ target: +e.currentTarget.dataset.km });
  },

  onTargetMinus() {
    this.setData({ target: Math.max(1, +(this.data.target - 1).toFixed(1)) });
  },

  onTargetPlus() {
    this.setData({ target: Math.min(60, +(this.data.target + 1).toFixed(1)) });
  },

  onThemeTap(e) {
    var t = e.currentTarget.dataset.t;
    var sel = this.data.selThemes.slice();
    var i = sel.indexOf(t);
    if (i >= 0) sel.splice(i, 1); else sel.push(t);
    this.setData({ selThemes: sel });
  },

  onPaceTap(e) {
    this.setData({ paceIdx: +e.currentTarget.dataset.i });
  },

  onStartInput(e) {
    this.setData({ startName: e.detail.value.trim() });
  },

  // 📍 地图选点 → 匹配最近节点填入起点
  // 注：wx.getLocation（自动定位）需"精确位置"类目权限，当前类目未开通（上传被拦截），
  // 改用 wx.chooseLocation（地图选点，当前类目可开通）：用户在微信地图上搜索/拖动
  // 选一个位置，回填距离最近的路线节点作为起点。以后类目开通可换回 getLocation。
  onLocate() {
    if (this.data.locating || !this.routeData) return;
    var self = this;
    this.setData({ locating: true });
    wx.chooseLocation({
      success(res) {
        var nodes = self.routeData.nodes;
        var best = null, bestD = Infinity;
        nodes.forEach(function (n) {
          var d = distMeter(res.longitude, res.latitude, n.location.lon, n.location.lat);
          if (d < bestD) { bestD = d; best = n; }
        });
        self.setData({ locating: false });
        if (!best) return;
        self.setData({ startName: best.name });
        var src = res.name ? '「' + res.name + '」' : '所选位置';
        if (bestD > 3000) {
          wx.showModal({
            title: '已匹配最近节点',
            content: src + '距路线较远（约 ' + Math.round(bestD / 1000) + 'km），已匹配：' + best.name,
            showCancel: false
          });
        } else {
          wx.showToast({ title: '起点：' + best.name, icon: 'none' });
        }
      },
      fail(e) {
        self.setData({ locating: false });
        var msg = (e && e.errMsg) || '';
        if (msg.indexOf('cancel') >= 0) return; // 用户取消选点，静默返回
        if (msg.indexOf('auth') >= 0) {
          wx.showModal({
            title: '需要位置权限',
            content: '请在设置中允许使用位置信息，用于地图选点匹配起点',
            confirmText: '去设置',
            success(r) { if (r.confirm) wx.openSetting(); }
          });
        } else {
          wx.showToast({ title: '选点失败：' + msg, icon: 'none' });
        }
      }
    });
  },

  onGenerate() {
    var self = this;
    // 数据未就绪时不再静默 return（旧版表现为"点了没反应"），改为提示并重试加载
    if (!this.routeData) {
      wx.showToast({ title: '路线数据加载中，请稍候…', icon: 'none' });
      this.loadRoute(function () { self.onGenerate(); });
      return;
    }
    var d = this.routeData;
    var startName = this.data.startName || '';
    // 起点名称预先校验：匹配不到任何节点时直接告知（否则会被 plan 过滤成空候选，用户不明所以）
    if (startName && !d.nodes.some(function (n) { return n.name.indexOf(startName) >= 0; })) {
      wx.showModal({
        title: '起点未匹配',
        content: '本路线没有名称包含「' + startName + '」的节点。可点「📍 定位」自动匹配最近节点，或留空不限起点。',
        showCancel: false
      });
      return;
    }
    this.setData({ loading: true });
    loadPois(ROUTE_ID).then(function (pois) {
      var res;
      try {
        res = planner.plan({
          routeId: ROUTE_ID,
          isLoop: d.route ? d.route.isLoop !== false : true,
          pois: pois,
          nodes: d.nodes,
          segments: d.segments,
          target: self.data.target,
          pace: PACES[self.data.paceIdx].sec,
          themes: self.data.selThemes,
          poiFilter: null,
          start: startName || null,
          top: 8
        });
      } catch (err) {
        self.setData({ loading: false });
        console.error('[planner] 规划异常', err);
        wx.showModal({ title: '规划失败', content: String((err && err.message) || err), showCancel: false });
        return;
      }
      self.setData({ loading: false, results: res, previewSeq: -1 });
      if (!res.candidates.length) {
        wx.showModal({
          title: '没有匹配的候选',
          content: '目标 ' + self.data.target + 'km（容忍 ±' + res.tol.toFixed(1) + 'km）',
          showCancel: false
        });
      }
    }).catch(function (e) {
      self.setData({ loading: false });
      console.error('[planner] POI 加载失败', e);
      wx.showToast({ title: 'POI 数据加载失败：' + ((e && e.message) || e), icon: 'none' });
    });
  },

  // 展开/收起候选的地图预览
  onCandidateTap(e) {
    var seq = +e.currentTarget.dataset.seq;
    if (seq === this.data.previewSeq) {
      this.setData({ previewSeq: -1 });
      return;
    }
    var c = this.data.results.candidates[seq];
    if (!c || !this.routeData) return;
    this.setData({
      previewSeq: seq,
      previewPolylines: this.buildPreview(c),
      previewMarkers: this.buildPreviewMarkers(c)
    });
  },

  // ---------- 收藏 ----------
  refreshFavs() {
    var list = wx.getStorageSync(FAV_KEY) || [];
    list.forEach(function (f) {
      f.kindText = kindLabel(f.kind);
      f.pathText = f.fromName + (f.kind === 'outback' ? ' ↔ ' : ' → ') + f.toName;
    });
    this.setData({ favorites: list, favCount: list.length });
  },

  isFav(c) {
    var list = wx.getStorageSync(FAV_KEY) || [];
    return list.some(function (f) {
      return f.routeId === ROUTE_ID && f.kind === c.kind && f.from === c.from && f.to === c.to;
    });
  },

  onFavToggle(e) {
    var seq = +e.currentTarget.dataset.seq;
    var c = this.data.results && this.data.results.candidates[seq];
    if (!c) return;
    var list = wx.getStorageSync(FAV_KEY) || [];
    var hit = list.filter(function (f) {
      return f.routeId === ROUTE_ID && f.kind === c.kind && f.from === c.from && f.to === c.to;
    })[0];
    if (hit) {
      list = list.filter(function (f) { return f !== hit; });
      wx.showToast({ title: '已取消收藏', icon: 'none' });
    } else {
      list.unshift({
        routeId: ROUTE_ID,
        routeName: this.routeData.route.name,
        kind: c.kind,
        from: c.from, to: c.to,
        fromName: c.fromName, toName: c.toName,
        effKm: c.effKm,
        target: this.data.target,
        paceIdx: this.data.paceIdx,
        themes: this.data.selThemes.slice(),
        startName: this.data.startName || '',
        savedAt: Date.now()
      });
      wx.showToast({ title: '★ 已收藏', icon: 'none' });
    }
    wx.setStorageSync(FAV_KEY, list.slice(0, 50));
    this.refreshFavs();
  },

  onFavOpen() {
    this.setData({ favOpen: !this.data.favOpen });
  },

  // 收藏重跑：跨路线时先切换路线数据，再回填参数生成
  onFavRun(e) {
    var seq = +e.currentTarget.dataset.seq;
    var f = this.data.favorites[seq];
    if (!f) return;
    var self = this;
    var go = function () {
      self.setData({
        target: f.target, paceIdx: f.paceIdx || 1,
        selThemes: (f.themes || []).slice(),
        startName: f.startName || '',
        favOpen: false
      });
      self.onGenerate();
    };
    if (f.routeId !== ROUTE_ID || !this.routeData) {
      ROUTE_ID = f.routeId;
      this.loadRoute(go);
    } else {
      go();
    }
  },

  onFavDel(e) {
    var seq = +e.currentTarget.dataset.seq;
    var f = this.data.favorites[seq];
    if (!f) return;
    var list = (wx.getStorageSync(FAV_KEY) || []).filter(function (x) { return x !== f; });
    wx.setStorageSync(FAV_KEY, list);
    this.refreshFavs();
  },

  // ---------- GPX 导出（剪贴板） ----------
  onExportGpx(e) {
    var seq = +e.currentTarget.dataset.seq;
    var c = this.data.results && this.data.results.candidates[seq];
    var d = this.routeData;
    if (!c || !d) return;
    var raw = (d.raw && d.raw.segments) ? d.raw.segments : d.segments; // 优先 WGS-84
    var segByIdx = {};
    raw.forEach(function (s) { segByIdx[s.seq] = s; });
    var pts = [];
    c.nodeIdxs.forEach(function (ni, k) {
      var seg = segByIdx[ni + 1] || raw[ni];
      if (!seg) return;
      seg.geometry.coordinates.forEach(function (p) { pts.push(p); });
      if (c.kind === 'outback' && k === c.nodeIdxs.length - 1) {
        seg.geometry.coordinates.slice().reverse().forEach(function (p) { pts.push(p); });
      }
    });
    if (!pts.length) { wx.showToast({ title: '无轨迹点可导出', icon: 'none' }); return; }
    var name = this.routeData.route.name + ' ' + c.effKm + 'km ' +
      (c.kind === 'outback' ? c.fromName + '↔' + c.toName : c.fromName + '→' + c.toName);
    var gpx = this.buildGpx(name, pts);
    wx.setClipboardData({
      data: gpx,
      success() {
        wx.showModal({
          title: 'GPX 已复制到剪贴板',
          content: '粘贴到备忘录另存为 .gpx 文件，即可导入 Keep / 悦跑圈 / Garmin 等运动 App 导航。',
          showCancel: false
        });
      }
    });
  },

  buildGpx(name, pts) {
    var out = [
      '<?xml version="1.0" encoding="UTF-8"?>',
      '<gpx version="1.1" creator="跑者路书" xmlns="http://www.topografix.com/GPX/1/1">',
      '  <metadata><name>' + name + '</name></metadata>',
      '  <trk><name>' + name + '</name><trkseg>'
    ];
    pts.forEach(function (p) {
      out.push('    <trkpt lat="' + p[1].toFixed(6) + '" lon="' + p[0].toFixed(6) + '"/>');
    });
    out.push('  </trkseg></trk>');
    out.push('</gpx>');
    return out.join('\n');
  },

  // ---------- 转发分享 ----------
  onShareAppMessage() {
    var themes = this.data.selThemes.join(',');
    var path = '/pages/planner/index?routeId=' + ROUTE_ID +
      '&target=' + this.data.target +
      '&start=' + encodeURIComponent(this.data.startName || '') +
      '&themes=' + encodeURIComponent(themes) + '&run=1';
    var title = this.routeData ? this.routeData.route.name + ' · ' + this.data.target + 'km 跑步路线' : '跑者路书';
    return { title: title, path: path };
  },

  buildPreview(c) {
    var d = this.routeData;
    var segByIdx = {};
    d.segments.forEach(function (s) { segByIdx[s.seq] = s; });
    // 候选弧段经过的段序号（nodeIdxs[i] → nodeIdxs[i+1] 即 seg i+1）
    var arcPts = [];
    c.nodeIdxs.forEach(function (ni, k) {
      var seg = segByIdx[ni + 1] || d.segments[ni];
      if (!seg) return;
      seg.geometry.coordinates.forEach(function (p) {
        arcPts.push({ longitude: p[0], latitude: p[1] });
      });
      if (c.kind === 'outback' && k === c.nodeIdxs.length - 1) {
        // 折返腿：反向再走一遍
        var pts = seg.geometry.coordinates.slice().reverse();
        pts.forEach(function (p) { arcPts.push({ longitude: p[0], latitude: p[1] }); });
      }
    });
    // 底图（全线，浅色）
    var basePts = [];
    d.segments.forEach(function (s) {
      var cc = (s.geometry && s.geometry.coordinates) || [];
      if (cc.length < 2) return; // 防御：无效段
      cc.forEach(function (p) {
        basePts.push({ longitude: p[0], latitude: p[1] });
      });
    });
    return [
      { points: basePts, color: '#D8DCE1', width: 3, id: 0 },
      { points: arcPts, color: C_ARC, width: 5, id: 1 }
    ];
  },

  buildPreviewMarkers(c) {
    var d = this.routeData;
    var a = d.nodes[c.from];
    var b = d.nodes[c.to];
    var ms = [];
    if (a) ms.push({ id: 1, longitude: a.location.lon, latitude: a.location.lat,
      width: 14, height: 14, iconPath: '/images/marker-start.png',
      label: { content: '起', color: '#FFF', fontSize: 9, anchorX: 5, anchorY: 5 } });
    if (b && c.kind !== 'outback') ms.push({ id: 2, longitude: b.location.lon, latitude: b.location.lat,
      width: 14, height: 14, iconPath: '/images/marker-node.png',
      label: { content: '终', color: '#FFF', fontSize: 9, anchorX: 5, anchorY: 5 } });
    return ms;
  }
});
