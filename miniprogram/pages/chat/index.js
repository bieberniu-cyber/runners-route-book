// pages/chat/index.js — 聊天助手"路路"（ChatECNU ecnu-plus/max + 工具调用）
// 五条路线知识注入 system prompt；模型输出 [路线:xxx] [节点:xxx] 标记 → 地图联动
// 工具调用循环：模型发起 tool_calls → 前端执行（引擎层 chat-engine.js，腾讯步行规划）
//   → 结果回传 → 模型产出最终回答。距离类问题必须走工具，严禁直线/经验估算。
// 引擎层（TOOLS/system prompt/execTool）与 Node 对账测试共用，见 utils/chat-engine.js
var config = require('../../config.js');
var K = require('../../data/chat-knowledge.js');
var ds = require('../../utils/data-source.js');
var engine = require('../../utils/chat-engine.js');
var TR = require('../../utils/text-render.js');

var HISTORY_KEY = 'chat_history_v2';   // v2：parts 结构升级，旧 v1 记录自动丢弃
var MAX_TURNS = 10;        // 每次请求携带的最近对话轮数（省 token）
var MAX_TOOL_ROUNDS = 5;   // 工具调用循环上限（防模型打转）

var TOOLS = engine.TOOLS;
var TOOL_LABEL = engine.TOOL_LABEL;

// 索引
var byRoute = {}, byNode = {};
var COLORS = {
  ljz_water_ring: '#378ADD', dongan_greenway: '#0E9F6E', huamu_ring: '#D97706',
  nanpu_ring: '#7C3AED', expo_ring: '#DC2626',
};
K.forEach(function (r) {
  r.colorHex = COLORS[r.id] || '#378ADD';
  byRoute[r.id] = r;
  r.nodes.forEach(function (n) { byNode[n.id] = { node: n, route: r }; });
});

// 标记字典：{ route:{id:label}, node:{id:name} }
var MARK_DICT = { route: {}, node: {} };
Object.keys(byRoute).forEach(function (id) { MARK_DICT.route[id] = byRoute[id].label; });
Object.keys(byNode).forEach(function (id) { MARK_DICT.node[id] = byNode[id].node.name; });

// 模型原始输出 → 清洗（乱码修复 + LaTeX 剥离 + Markdown）→ parts
function parseParts(text) {
  return TR.parseParts(text, MARK_DICT).parts;
}

// ChatECNU 请求（Promise 封装，供工具循环使用）
function chatRequest(body) {
  return new Promise(function (resolve, reject) {
    wx.request({
      url: 'https://chat.ecnu.edu.cn/open/api/v1/chat/completions',
      method: 'POST',
      timeout: 90000,
      header: {
        'Content-Type': 'application/json',
        'Authorization': 'Bearer ' + config.ECNU_API_KEY,
      },
      data: body,
      success(res) {
        if (res.statusCode === 200 && res.data) resolve(res.data);
        else {
          var detail = (res.data && res.data.error && res.data.error.message) || ('HTTP ' + res.statusCode);
          reject(new Error(detail));
        }
      },
      fail(err) { reject(err); }
    });
  });
}

Page({
  data: {
    loading: true,
    ready: false,
    messages: [],
    input: '',
    sending: false,
    sendingStatus: '',
    polylines: [],
    markers: [],
    includePoints: [],
    focusLabel: '全部路线',
    previewLabel: '',
    scrollInto: '',
  },

  onLoad() {
    var self = this;
    ds.loadRouteList().then(function () { return self.loadAll(); });
  },

  loadAll() {
    var self = this;
    return Promise.all(K.map(function (r) { return ds.loadRouteDetail(r.id); }))
      .then(function (details) {
        self.details = {};
        self.nodeIndex = [];
        details.forEach(function (d) {
          self.details[d.route.routeId] = d;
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
        self.setData({ loading: false, ready: true });
        self.drawAll();
        // 恢复历史（v2 格式；v1 旧记录因 parts 结构不同直接丢弃，避免渲染异常）
        var hist = wx.getStorageSync(HISTORY_KEY) || [];
        hist = hist.filter(function (m) {
          return m && Array.isArray(m.parts) && m.parts.length &&
            m.parts.every(function (p) { return p && typeof p.t === 'string'; });
        });
        if (hist.length) {
          self.setData({ messages: hist, scrollInto: 'msg' + (hist.length - 1) });
        } else {
          self.setData({
            messages: [{
              role: 'assistant',
              parts: parseParts('你好，我是路线助手路路 🏃\n五条路线的节点、里程、POI 都在我脑子里，去路线的步行距离我会调地图实时算。试试问我：\n1. 从世纪公园2号门去东岸绿道怎么走？\n2. 8公里的话走哪条环线合适？\n3. 世博水环缺口在哪？'),
            }],
          });
          self.saveHist();
        }
      })
      .catch(function (e) {
        console.error('[chat] 加载失败', e);
        self.setData({ loading: false });
      });
  },

  // 全部路线画上地图（聚焦路线加粗，其余半透明）；同时缓存基线供步行预览叠加
  drawAll() {
    var focus = this.data.focusLabel;
    var polylines = [];
    var include = [];
    var mid = 0;
    K.forEach(function (r, idx) {
      var d = this.details[r.id];
      if (!d) return;
      var isFocus = (focus === '全部路线' || focus === r.label);
      var segs = [];
      d.segments.forEach(function (s, k) {
        if (!s.geometry || !s.geometry.coordinates || s.geometry.coordinates.length < 2) return; // 防御：无效段（<2 点）不进 polyline
        segs.push({
          id: r.id + '_' + k,
          points: s.geometry.coordinates.map(function (c) { return { longitude: c[0], latitude: c[1] }; }),
        });
        if (isFocus) s.geometry.coordinates.forEach(function (c) { include.push({ longitude: c[0], latitude: c[1] }); });
      });
      segs.forEach(function (g, k) {
        polylines.push({
          id: mid++,
          points: g.points,
          color: r.id === focus || focus === '全部路线' ? r.colorHex : r.colorHex,
          width: isFocus ? 5 : 3,
          borderColor: '#FFFFFF', borderWidth: 1,
        });
      });
    }, this);
    this.basePolylines = polylines;
    this.setData({ polylines: polylines, markers: [], includePoints: include, previewLabel: '' });
  },

  // 聚焦某路线
  focusRoute(routeId) {
    var r = byRoute[routeId];
    if (!r) return;
    this.setData({ focusLabel: r.label });
    this.drawAll();
  },

  // 地图定位到某节点
  focusNode(nodeId) {
    var hit = byNode[nodeId];
    if (!hit) return;
    var r = hit.route;
    var d = this.details[r.id];
    var node = d.nodes.filter(function (n) { return n._id === nodeId; })[0];
    if (!node) return;
    this.focusRoute(r.id);
    var markers = [{
      id: 999,
      latitude: node.location.lat,
      longitude: node.location.lon,
      width: 22, height: 22,
      label: { content: node.name, fontSize: 11, anchorX: -20, anchorY: -30, bgColor: '#ffffff', borderRadius: 5, padding: 4 },
    }];
    this.setData({
      markers: markers,
      includePoints: [{ latitude: node.location.lat, longitude: node.location.lon }],
    });
  },

  // 工具算出的步行段画上地图（蓝色实线=真实路径；虚线=降级直连）
  showWalkPreview(preview) {
    var self = this;
    var pts = (preview.points || []).map(function (p) { return { longitude: p[1], latitude: p[0] }; });
    var real = pts.length >= 2;
    var walkPts = real
      ? pts
      : [{ longitude: preview.from.lng, latitude: preview.from.lat },
         { longitude: preview.to.lng, latitude: preview.to.lat }];
    var walkPoly = {
      id: 90000,
      points: walkPts,
      color: '#5F7ED9',
      width: 4,
      dottedLine: !real,
      borderColor: '#FFFFFF', borderWidth: 1,
    };
    var sampled = walkPts.filter(function (_, i) { return i % 3 === 0; });
    this.setData({
      polylines: (this.basePolylines || []).concat([walkPoly]),
      markers: [
        { id: 90001, longitude: preview.from.lng, latitude: preview.from.lat, width: 16, height: 16,
          label: { content: '起', color: '#FFF', fontSize: 10, anchorX: 8, anchorY: 8, bgColor: '#0E9F6E', borderRadius: 8, padding: 2 } },
        { id: 90002, longitude: preview.to.lng, latitude: preview.to.lat, width: 16, height: 16,
          label: { content: '入', color: '#FFF', fontSize: 10, anchorX: 8, anchorY: 8, bgColor: '#185FA5', borderRadius: 8, padding: 2 } }
      ],
      includePoints: sampled,
      previewLabel: '步行路线：' + (preview.from.name || '起点') + ' → ' + (preview.to.name || '终点') + (real ? '' : '（估算）'),
    }, function () {
      setTimeout(function () {
        var ctx = wx.createMapContext('chatmap', self);
        ctx.includePoints({ points: sampled, padding: [40] });
      }, 300);
    });
  },

  onResetMap() {
    this.drawAll();
  },

  onChipTap(e) {
    var t = e.currentTarget.dataset;
    if (t.kind === 'route') this.focusRoute(t.id);
    else if (t.kind === 'node') this.focusNode(t.id);
  },

  onInput(e) { this.setData({ input: e.detail.value }); },

  saveHist() {
    var slim = this.data.messages.slice(-50).map(function (m) {
      return { role: m.role, parts: m.parts };
    });
    wx.setStorageSync(HISTORY_KEY, slim);
  },

  onSend() {
    var text = (this.data.input || '').trim();
    if (!text || this.data.sending) return;
    if (!config.ECNU_API_KEY) {
      wx.showModal({
        title: '需要配置 ChatECNU 令牌',
        content: '登录 chat.ecnu.edu.cn → 左下角头像 → 我的令牌 → 创建 API Key，粘贴到 miniprogram/config.js 的 ECNU_API_KEY 后重新上传。',
        showCancel: false
      });
      return;
    }
    var msgs = this.data.messages.concat([{ role: 'user', parts: [{ t: 'p', text: text }] }]);
    this.setData({ messages: msgs, input: '', sending: true, sendingStatus: '路路正在翻路线数据…', scrollInto: 'msg' + (msgs.length - 1) });
    this.saveHist();
    this.callEcnu(msgs);
  },

  // ---------- 模型调用（含工具循环） ----------
  callEcnu(allMsgs) {
    var self = this;
    // parts → 纯文本回传（保留标记供模型延续上下文）
    var recent = allMsgs.slice(-MAX_TURNS * 2).map(function (m) {
      return { role: m.role, content: TR.toPlainText(m.parts) };
    }).filter(function (m) { return m.content; });
    var work = [{ role: 'system', content: engine.buildSystemPrompt() }].concat(recent);
    var round = 0;

    function finish(text) {
      var msgs = self.data.messages.concat([{ role: 'assistant', parts: parseParts(text) }]);
      self.setData({ sending: false, sendingStatus: '', messages: msgs, scrollInto: 'msg' + (msgs.length - 1) });
      self.saveHist();
    }

    function step() {
      round++;
      if (round > MAX_TOOL_ROUNDS) {
        finish('⚠ 地图工具调用轮数过多，已停止。请换个问法，或去「跨路线导航」页直接查。');
        return;
      }
      var body = {
        model: config.ECNU_MODEL || 'ecnu-plus',
        messages: work,
        stream: false,
        temperature: 0.7,
        tools: TOOLS,
      };
      chatRequest(body).then(function (data) {
        var msg = data && data.choices && data.choices[0] && data.choices[0].message;
        if (!msg) { finish('⚠ 模型返回异常，请重试'); return; }
        if (msg.tool_calls && msg.tool_calls.length) {
          work.push(msg); // 回传 assistant 的 tool_calls（OpenAI 协议）
          var labels = msg.tool_calls.map(function (tc) {
            return TOOL_LABEL[tc.function.name] || tc.function.name;
          }).join('、');
          self.setData({ sendingStatus: '路路正在' + labels + '…' });
          var tasks = msg.tool_calls.map(function (tc) {
            var args = {};
            try { args = typeof tc.function.arguments === 'string' ? JSON.parse(tc.function.arguments || '{}') : (tc.function.arguments || {}); } catch (e) { /* 参数损坏按空对象 */ }
            // ctx = 页面上下文（nodeIndex + 路线详情），引擎层纯函数执行
            var ctx = { nodeIndex: self.nodeIndex, details: self.details };
            return engine.execTool(ctx, tc.function.name, args).then(function (r) {
              work.push({ role: 'tool', tool_call_id: tc.id, content: r.content });
              if (r.preview) self.showWalkPreview(r.preview);
            }).catch(function (e) {
              work.push({
                role: 'tool', tool_call_id: tc.id,
                content: JSON.stringify({ ok: false, note: '工具执行失败：' + (e.message || e) })
              });
            });
          });
          Promise.all(tasks).then(step);
          return;
        }
        finish(msg.content || '（空回复）');
      }).catch(function (err) {
        var d = (err && (err.message || err.errMsg)) || '网络错误';
        finish('⚠ 模型调用失败：' + d + '\n请检查：后台 request 合法域名是否已加 https://chat.ecnu.edu.cn');
      });
    }

    step();
  },

  onClear() {
    var self = this;
    wx.showModal({
      title: '清空对话？',
      content: '聊天记录将被删除（不影响路线数据）',
      success(r) {
        if (r.confirm) {
          self.setData({ messages: [{ role: 'assistant', parts: parseParts('已清空。继续问我吧 🏃') }], focusLabel: '全部路线' });
          self.saveHist();
          self.drawAll();
        }
      }
    });
  },
});
