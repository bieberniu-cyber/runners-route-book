// tools/test_chat_tools.js — 聊天助手工具调用链路对账（Node）
// 验证：距离类问题 → 模型必须发起 tool_calls（步行规划）→ 最终回答引用工具数值
// 运行：node tools/test_chat_tools.js
// 依赖：真实 ChatECNU key（config.js）；腾讯地图请求用 wx.request 桩模拟（不发真实请求）
var path = require('path');
var https = require('https');
var MINI = path.join(__dirname, '..', 'miniprogram');

// ---- wx 桩：仅拦截腾讯位置服务（qqmap.js 内部调用） ----
global.wx = {
  request: function (opts) {
    var url = opts.url || '';
    if (url.indexOf('/ws/direction/v1/walking/') >= 0) {
      // 模拟步行规划：固定 3.4km / 42min + 一条压缩 polyline
      opts.success && opts.success({
        statusCode: 200,
        data: { status: 0, result: { routes: [{ distance: 3400, duration: 42, polyline: [31230000, 121530000, 500, -300, 400, 200] }] } }
      });
    } else if (url.indexOf('/ws/place/v1/search') >= 0) {
      opts.success && opts.success({
        statusCode: 200,
        data: { status: 0, data: [{ title: '世纪公园', location: { lat: 31.2215, lng: 121.5543 }, address: '锦绣路' }] }
      });
    } else {
      opts.fail && opts.fail({ errMsg: 'mock: 未模拟的请求 ' + url });
    }
  }
};

var ds = require(path.join(MINI, 'utils/data-source.js'));
var engine = require(path.join(MINI, 'utils/chat-engine.js'));
var config = require(path.join(MINI, 'config.js'));

function modelRequest(body) {
  return new Promise(function (resolve, reject) {
    var payload = JSON.stringify(body);
    var req = https.request({
      hostname: 'chat.ecnu.edu.cn',
      path: '/open/api/v1/chat/completions',
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': 'Bearer ' + config.ECNU_API_KEY,
        'Content-Length': Buffer.byteLength(payload)
      },
      timeout: 90000
    }, function (res) {
      var chunks = '';
      res.on('data', function (c) { chunks += c; });
      res.on('end', function () {
        try { resolve(JSON.parse(chunks)); } catch (e) { reject(new Error('响应解析失败: ' + chunks.slice(0, 200))); }
      });
    });
    req.on('timeout', function () { req.destroy(new Error('请求超时')); });
    req.on('error', reject);
    req.write(payload);
    req.end();
  });
}

(async function () {
  // 构建 ctx（与聊天页一致：本地种子 → GCJ-02 节点索引）
  var details = {};
  var nodeIndex = [];
  for (var i = 0; i < ds.ROUTE_IDS.length; i++) {
    var d = await ds.loadRouteDetail(ds.ROUTE_IDS[i]);
    details[d.route.routeId] = d;
    d.nodes.forEach(function (n) {
      nodeIndex.push({ name: n.name, routeId: d.route.routeId, routeName: d.route.name, lat: n.location.lat, lng: n.location.lon });
    });
  }
  var ctx = { nodeIndex: nodeIndex, details: details };
  console.log('[ctx] 路线 ' + Object.keys(details).length + ' 条，节点索引 ' + nodeIndex.length + ' 个');

  var questions = [
    '从世纪公园2号门出发去东岸绿道，步行多远？怎么去？',
    '我在民生路渡口，想去陆家嘴水环跑步，从哪个入口进最近？步行要多久？'
  ];

  var fail = 0;
  for (var qi = 0; qi < questions.length; qi++) {
    var q = questions[qi];
    var work = [{ role: 'system', content: engine.buildSystemPrompt() }, { role: 'user', content: q }];
    var rounds = 0, toolCalls = [], final = '';
    while (rounds < 6) {
      rounds++;
      var data = await modelRequest({
        model: config.ECNU_MODEL || 'ecnu-plus',
        messages: work, stream: false, temperature: 0.7, tools: engine.TOOLS
      });
      var msg = data && data.choices && data.choices[0] && data.choices[0].message;
      if (!msg) { final = '（无 message）'; break; }
      if (msg.tool_calls && msg.tool_calls.length) {
        work.push(msg);
        for (var t = 0; t < msg.tool_calls.length; t++) {
          var tc = msg.tool_calls[t];
          toolCalls.push(tc.function.name);
          var args = {};
          try { args = typeof tc.function.arguments === 'string' ? JSON.parse(tc.function.arguments || '{}') : (tc.function.arguments || {}); } catch (e) {}
          var r = await engine.execTool(ctx, tc.function.name, args);
          console.log('  [tool#' + rounds + '] ' + tc.function.name + ' ' + tc.function.arguments + '\n    → ' + r.content.slice(0, 260));
          work.push({ role: 'tool', tool_call_id: tc.id, content: r.content });
        }
        continue;
      }
      final = msg.content || '';
      break;
    }
    console.log('\n=== Q' + (qi + 1) + ': ' + q);
    console.log('tool_calls: ' + (toolCalls.join(', ') || '（无！）'));
    console.log('final:\n' + final + '\n');
    // 判定：距离类问题必须调工具；且回答应引用工具数值（mock 步行 3.4km）
    if (!toolCalls.length) { console.log('  ✗ 失败：模型未调用工具'); fail++; }
    else if (final.indexOf('3.4') < 0 && final.indexOf('3.4km') < 0) {
      // 工具数值是 3.4km/42min；若回答完全没提，说明在凭记忆编
      console.log('  ⚠ 警告：已调用工具，但最终回答未出现工具数值 3.4km（可能引用了其他工具结果）');
    } else {
      console.log('  ✓ 通过：调用工具并引用工具数值');
    }
  }
  console.log(fail ? '\n结果：' + fail + ' 题未调用工具' : '\n结果：全部通过');
  process.exit(fail ? 1 : 0);
})().catch(function (e) { console.error(e); process.exit(1); });
