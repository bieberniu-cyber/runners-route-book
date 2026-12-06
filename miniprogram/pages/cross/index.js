// pages/cross/index.js — 跨路线导航：任意起点 → 目标路线，多入口推荐 + 距离预测
// 步行段：腾讯步行规划（config.js 有 key 时为真实城市路径；无 key 降级直线估算）
// 跑段：委托 utils/planner.js（start=入口节点，目标跑量）
var { loadRouteDetail, ROUTE_IDS } = require('../../utils/data-source.js');
var xp = require('../../utils/crossplanner.js');
var qqmap = require('../../utils/qqmap.js');

var LAT0 = 31.235;
var LON0 = 121.530;
var C_ARC = '#E5484D';
var C_WALK = '#5F7ED9';
var TOP_N = 5;

var PACES = [
  { label: '5:00', sec: 300 },
  { label: '5:30', sec: 330 },
  { label: '6:00', sec: 360 },
  { label: '6:30', sec: 390 }
];
var QUICK_KM = [0, 5, 8, 10, 15];

function kindLabel(k) {
  return { p2p: '点对点', outback: '往返', loop: '整圈' }[k] || k;
}

Page({
  data: {
    loading: true,
    ready: false,
    hasKey: false,
    // 起点
    originText: '',
    origin: null,          // {name, lat, lng}
    locating: false,
    // 目标路线
    routes: [],
    routeIdx: 0,
    // 跑段参数
    target: 10,
    quickKm: QUICK_KM,
    paces: PACES,
    paceIdx: 1,
    // 接驳方式：walk=步行 / transit=公交地铁
    accMode: 'walk',
    // 结果
    searching: false,
    entries: [],
    expandSeq: -1,
    previewPolylines: [],
    previewMarkers: [],
    pvPoints: []
  },

  onLoad() {
    this.routeCache = {};
    this.nodeIndex = [];
    this.loadAll();
  },

  loadAll() {
    var self = this;
    Promise.all(ROUTE_IDS.map(function (id) { return loadRouteDetail(id); }))
      .then(function (datas) {
        datas.forEach(function (d) {
          self.routeCache[d.route.routeId] = d;
          d.nodes.forEach(function (n) {
            self.nodeIndex.push({
              name: n.name,
              routeId: d.route.routeId,
              routeName: d.route.name,
              lat: n.location.lat,
              lng: n.location.lon
            });
          });
        });
        // 默认目标 = 东岸绿道（线性滨江），不存在则第一条
        var di = 0;
        datas.forEach(function (d, i) { if (d.route.routeId === 'dongan_greenway') di = i; });
        self.setData({
          loading: false, ready: true,
          hasKey: qqmap.hasKey(),
          routes: datas.map(function (d) { return { routeId: d.route.routeId, name: d.route.name }; }),
          routeIdx: di
        });
      })
      .catch(function (e) {
        console.error('[cross] 路线加载失败', e);
        self.setData({ loading: false });
      });
  },

  targetRoute() {
    var r = this.data.routes[this.data.routeIdx];
    return r ? this.routeCache[r.routeId] : null;
  },

  // ---------- 起点 ----------
  onOriginInput(e) { this.setData({ originText: e.detail.value }); },

  // 📍 地图选点（wx.chooseLocation）：当前类目未开通"精确位置"(wx.getLocation)，
  // 改用地图选点——用户在微信地图上搜索/拖动选起点，语义与原"当前位置"一致
  onLocate() {
    var self = this;
    this.setData({ locating: true });
    wx.chooseLocation({
      success(res) {
        self.setData({
          locating: false,
          origin: { name: res.name || '所选位置', lat: res.latitude, lng: res.longitude },
          originText: res.name || res.address || '所选位置'
        });
      },
      fail(e) {
        self.setData({ locating: false });
        var msg = (e && e.errMsg) || '';
        if (msg.indexOf('cancel') >= 0) return; // 用户取消，静默返回
        wx.showModal({
          title: '需要位置权限',
          content: '用于在地图上选择起点位置。可去 设置 中开启。',
          confirmText: '去设置',
          success(r) { if (r.confirm) wx.openSetting(); }
        });
      }
    });
  },

  // 关键字起点：先匹配路线节点（离线），未命中且有 key 再走 POI 搜索
  onOriginSearch() {
    var kw = this.data.originText;
    if (!kw.trim()) { wx.showToast({ title: '先输入起点或点「定位」', icon: 'none' }); return; }
    var hit = xp.matchOrigin(kw, this.nodeIndex);
    if (hit) {
      this.setData({ origin: hit });
      wx.showToast({ title: '起点：' + hit.name, icon: 'none' });
      return;
    }
    if (!qqmap.hasKey()) {
      wx.showModal({
        title: '未匹配到路线节点',
        content: '未配置腾讯位置服务 key，只能按路线节点名匹配起点（如：世纪公园、芳甸路、民生路渡口）。在 config.js 填入 key 后可搜索任意地点。',
        showCancel: false
      });
      return;
    }
    var self = this;
    qqmap.poiSearch(kw).then(function (list) {
      if (!list.length) { wx.showToast({ title: '没找到该地点', icon: 'none' }); return; }
      wx.showActionSheet({
        itemList: list.map(function (x) { return x.title + (x.addr ? '（' + x.addr.slice(0, 10) + '）' : ''); }),
        success(r) {
          var p = list[r.tapIndex];
          self.setData({ origin: { name: p.title, lat: p.lat, lng: p.lng, via: 'poi' } });
        }
      });
    }).catch(function (e) {
      console.error('[cross] POI 搜索失败', e);
      wx.showToast({ title: '搜索失败，请稍后再试', icon: 'none' });
    });
  },

  // ---------- 目标路线与跑段参数 ----------
  onRoutePick(e) { this.setData({ routeIdx: +e.detail.value, entries: [], expandSeq: -1 }); },
  onAccMode(e) { this.setData({ accMode: e.currentTarget.dataset.m, entries: [], expandSeq: -1 }); },
  onTargetInput(e) { this.setData({ target: Math.max(0, +e.detail.value || 0) }); },
  onQuickKm(e) { this.setData({ target: +e.currentTarget.dataset.km }); },
  onPacePick(e) { this.setData({ paceIdx: +e.detail.value }); },

  // ---------- 主查询 ----------
  onSearch() {
    if (!this.data.origin) { wx.showToast({ title: '先设置起点', icon: 'none' }); return; }
    var d = this.targetRoute();
    if (!d) return;
    var self = this;
    var origin = this.data.origin;
    var paceSec = PACES[this.data.paceIdx].sec;
    var target = this.data.target;
    this.setData({ searching: true, entries: [], expandSeq: -1, previewPolylines: [] });

    var ranked = xp.rankEntries(origin, d.nodes).slice(0, TOP_N);
    // 防呆：起点距目标路线 >50km 多为模拟器默认定位（深圳）或定位漂移
    if (ranked.length && ranked[0].directKm > 50) {
      wx.showModal({
        title: '起点距目标路线 ' + ranked[0].directKm + 'km',
        content: '这个距离不正常。开发者工具的模拟定位默认在深圳——请打开工具的「传感器」面板，把位置改成上海（如 31.222239, 121.547473），或用真机预览（真机 GPS 是准的）。',
        showCancel: false
      });
    }
    // 接驳段：按所选方式调步行或公交地铁规划（单个失败降级该条为估算，全部失败给原因提示）
    var accApi = this.data.accMode === 'transit' ? qqmap.transitRoute : qqmap.walkRoute;
    var walkErrs = [];
    var walkReq = qqmap.hasKey()
      ? Promise.all(ranked.map(function (e) {
          return accApi(origin, { lat: e.node.location.lat, lng: e.node.location.lon })
            .catch(function (err) {
              walkErrs.push(err.message || String(err));
              console.warn('[cross] 接驳规划降级', e.node.name, err.message);
              return null;
            });
        }))
      : Promise.resolve(ranked.map(function () { return null; }));

    walkReq.then(function (walks) {
      var entries = ranked.map(function (e, i) {
        var runRes = xp.runFromEntry(d, e, target, paceSec);
        var s = xp.summarize(e, walks[i], runRes, paceSec);
        if (walks[i] && walks[i].real) s.walkPoints = walks[i].points; // [[lat,lng],...] 供地图预览
        var isTransit = self.data.accMode === 'transit';
        s.accMode = self.data.accMode;
        if (isTransit) {
          s.entryTitle = '进 ' + e.node.name;
          s.walkText = s.walkReal
            ? '🚇 地铁接驳 ' + s.walkKm + 'km · ' + s.walkMin + ' 分钟' + ((walks[i] && walks[i].price) || '')
            : '🚇 地铁约 ' + s.walkKm + 'km（直线估算）';
        }
        // 地铁模式附加分段动线（🚶 0.5km → 🚇 18号线 迎春路→昌邑路（3 站）…）
        s.accDesc = (walks[i] && walks[i].segTexts)
          ? walks[i].segTexts.map(function (x) { return x.text; }).join(' → ')
          : '';
        s.seq = i;
        s.entryTitle = '进 ' + e.node.name;
        s.walkText = s.walkReal
          ? '🚶 真实步行 ' + s.walkKm + 'km · 约 ' + s.walkMin + ' 分钟'
          : '🚶 步行约 ' + s.walkKm + 'km · ' + s.walkMin + ' 分钟（直线估算）';
        s.runText = runRes && runRes.candidates[0]
          ? '🏃 上道 ' + kindLabel(s.runKind) + ' ' + s.runKm + 'km（' +
            s.runFromName + (s.runKind === 'outback' ? '↔' : '→') + s.runToName + '）'
          : '🏁 只送到入口，不上道跑';
        s.totalText = '合计 ' + s.totalKm + 'km ≈ ' + s.totalMin + ' 分钟';
        return s;
      });
      // 全部步行调用失败时，把真实原因亮出来（域名校验/配额/接口异常）
      var walkWarn = '';
      if (qqmap.hasKey() && walkErrs.length === ranked.length) {
        var m = walkErrs[0] || '';
        if (m.indexOf('not in domain') >= 0) {
          walkWarn = '请求被微信拦截（域名白名单）：开发者工具点「详情→本地设置」勾选「不校验合法域名」；正式版需在 mp 后台 request 合法域名加 https://apis.map.qq.com';
        } else if (m.indexOf('121') >= 0) {
          walkWarn = '腾讯位置服务 key 今日配额已用完，明天 0 点恢复（入口排序不受影响）';
        } else {
          walkWarn = '步行规划接口异常：' + m;
        }
      }
      self.setData({ searching: false, entries: entries, walkWarn: walkWarn });
    }).catch(function (e) {
      console.error('[cross] 查询失败', e);
      self.setData({ searching: false });
      wx.showToast({ title: '查询失败，请稍后再试', icon: 'none' });
    });
  },

  // ---------- 展开地图预览 ----------
  onExpand(e) {
    var self = this;
    var seq = +e.currentTarget.dataset.seq;
    var s = this.data.entries[seq];
    if (!s) return;
    if (this.data.expandSeq === seq) { this.setData({ expandSeq: -1, previewPolylines: [], previewMarkers: [], pvPoints: [] }); return; }

    var origin = this.data.origin;
    var enode = s.entry.node;
    // 步行段：真实路径（qqmap 返回 [lat,lng]）或直连虚线
    var walkPts = s.walkReal && s.walkPoints
      ? s.walkPoints.map(function (p) { return { longitude: p[1], latitude: p[0] }; })
      : [{ longitude: origin.lng, latitude: origin.lat },
         { longitude: enode.location.lon, latitude: enode.location.lat }];
    var polylines = [
      { points: walkPts, color: C_WALK, width: 4, dottedLine: !s.walkReal, id: 0 }
    ];
    // 跑段：候选弧段（复用规划器预览逻辑）
    var c = s.runCandidate;
    if (c) {
      var d = this.routeCache[this.data.routes[this.data.routeIdx].routeId];
      var segByIdx = {};
      d.segments.forEach(function (x) { segByIdx[x.seq] = x; });
      var arcPts = [];
      c.nodeIdxs.forEach(function (ni, k) {
        var seg = segByIdx[ni + 1] || d.segments[ni];
        if (!seg) return;
        seg.geometry.coordinates.forEach(function (p) { arcPts.push({ longitude: p[0], latitude: p[1] }); });
        if (c.kind === 'outback' && k === c.nodeIdxs.length - 1) {
          seg.geometry.coordinates.slice().reverse().forEach(function (p) { arcPts.push({ longitude: p[0], latitude: p[1] }); });
        }
      });
      polylines.push({ points: arcPts, color: C_ARC, width: 5, id: 1 });
    }
    var allPts = [];
    polylines.forEach(function (pl) { allPts = allPts.concat(pl.points); });
    var pvPts = allPts.filter(function (_, i) { return i % 3 === 0; });
    this.setData({
      expandSeq: seq,
      previewPolylines: polylines,
      previewMarkers: [
        { id: 1, longitude: origin.lng, latitude: origin.lat, width: 14, height: 14,
          iconPath: '/images/marker-start.png',
          label: { content: '起', color: '#FFF', fontSize: 10, anchorX: 6, anchorY: 6 } },
        { id: 2, longitude: enode.location.lon, latitude: enode.location.lat, width: 14, height: 14,
          iconPath: '/images/marker-node.png',
          label: { content: '入', color: '#FFF', fontSize: 10, anchorX: 6, anchorY: 6 } }
      ],
    }, function () {
      // 视野只在此刻设置一次：不能用 include-points 属性绑定，
      // 否则地图每次重渲染都拉回预设区域，用户拖动会被弹回（表现为无法移动地图）
      setTimeout(function () {
        var ctx = wx.createMapContext('pvmap', self);
        ctx.includePoints({ points: pvPts, padding: [30] });
      }, 300);
    });
  },

  onShareAppMessage() {
    var o = this.data.origin;
    var r = this.data.routes[this.data.routeIdx] || {};
    var path = '/pages/cross/index';
    if (o) path += '?olat=' + o.lat + '&olng=' + o.lng + '&oname=' + encodeURIComponent(o.name);
    if (r.routeId) path += '&routeId=' + r.routeId + '&target=' + this.data.target;
    return { title: '从' + (o ? o.name : '我的位置') + '跑向' + (r.name || '目标路线'), path: path };
  }
});
