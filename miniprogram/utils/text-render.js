// miniprogram/utils/text-render.js — AI 回复文本清洗 + 富文本分段（无 wx 依赖，可 Node 对账）
//
// 解决三类问题：
//   1. 模型输出 Markdown 符号裸露（**加粗**、### 标题、| 表格、``` 代码块）
//   2. 模型输出 LaTeX 公式（$23.34 - 1.42 = 21.92 \text{ km}$、\mathbf{35.78 \text{ km}}）
//   3. 编码异常导致的乱码（U+FFFD、UTF-8 被误当 latin1、零宽/控制字符、「锟斤拷」）
//
// 输出 parts 数组，供 wxml 渲染：
//   { t:'text'|'b'|'code'|'h'|'li'|'pre'|'route'|'node', text?, id?, label?, ordered?, level? }

var MARK_RE = /\[(路线|节点):([a-zA-Z0-9_]+)\]/g;

// ───────────────────────── 1. 乱码修复 ─────────────────────────

// 常见乱码特征：UTF-8 字节被按 latin1 解码（"Ã¤Â¸Â­" 之类）
// 命中条件：存在高位 latin1 字符（U+0080–U+00FF），且不含正常中日韩字符
var HIGH_LATIN1 = /[\u0080-\u00ff]/;
var CJK_OK = /[\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af]/;
// 明确的损坏标记
var BROKEN = /\ufffd|锟斤拷|烫烫烫|屯屯屯/;

/**
 * 修复编码异常。返回 { text, fixed: string[] }
 * 小程序无 Buffer/TextDecoder，用 encodeURIComponent/escape 技巧还原 UTF-8。
 */
function repairMojibake(input) {
  var s = String(input == null ? '' : input);
  var fixed = [];

  // (a) UTF-8 → latin1 误解码还原
  // 判定：有高位 latin1 字符但完全没有正常 CJK → 整串都是坏编码，尝试还原
  if (HIGH_LATIN1.test(s) && !CJK_OK.test(s)) {
    try {
      var restored = decodeURIComponent(escape(s));
      if (restored && restored !== s) { s = restored; fixed.push('utf8-latin1'); }
    } catch (e) { /* 还原失败保留原文 */ }
  }

  // (b) 剔除不可见/控制字符（保留 \n \t）
  var before = s;
  s = s.replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f]/g, '');
  s = s.replace(/[\u200b-\u200f\u202a-\u202e\u2060\ufeff]/g, '');
  if (s !== before) fixed.push('invisible-chars');

  // (c) U+FFFD 替换符：无法还原，替换为空格避免显示成方块
  if (s.indexOf('\ufffd') >= 0) { s = s.replace(/\ufffd+/g, ' '); fixed.push('replacement-char'); }

  // (d) 明显损坏的 GBK 二次编码痕迹
  if (BROKEN.test(s)) {
    s = s.replace(/锟斤拷|烫烫烫|屯屯屯/g, '');
    fixed.push('broken-gbk');
  }

  // (e) 统一换行与全角空格
  s = s.replace(/\r\n?/g, '\n').replace(/\u3000/g, ' ');

  return { text: s, fixed: fixed };
}

// ───────────────────────── 2. LaTeX 清洗 ─────────────────────────

var LATEX_CMD = {
  times: '×', div: '÷', cdot: '·', pm: '±', mp: '∓',
  to: '→', rightarrow: '→', leftarrow: '←', Rightarrow: '⇒', Leftrightarrow: '⇔',
  approx: '≈', sim: '~', neq: '≠', ne: '≠', leq: '≤', le: '≤', geq: '≥', ge: '≥',
  ll: '≪', gg: '≫', infty: '∞', deg: '°', percent: '%', quad: ' ', qquad: '  ',
  ldots: '…', dots: '…', cdots: '…', bullet: '•', circ: '°', star: '★'
};

// 反复展开 \cmd{...} 与 \cmd，直到稳定
function stripLatexOnce(s) {
  var prev;
  var guard = 0;
  do {
    prev = s;
    // \text{...} \mathbf{...} \textbf{...} \mathrm{...} \operatorname{...} \frac{a}{b}→a/b
    s = s.replace(/\\(?:text|textbf|textit|textrm|mathbf|mathit|mathrm|mathsf|mathtt|operatorname|bm|boldsymbol)\s*\{([^{}]*)\}/g, '$1');
    s = s.replace(/\\frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}/g, '($1/$2)');
    s = s.replace(/\\sqrt\s*\{([^{}]*)\}/g, '√($1)');
    // \cmd{...} 未知命令：保留内容
    s = s.replace(/\\([a-zA-Z]+)\s*\{([^{}]*)\}/g, function (m, cmd, body) {
      var low = cmd.toLowerCase();
      if (LATEX_CMD[cmd] !== undefined) return LATEX_CMD[cmd] + body;
      if (LATEX_CMD[low] !== undefined) return LATEX_CMD[low] + body;
      return body;
    });
    // 上下标 ^{} _{} → 保留内容；裸 _ ^ 保留为可见字符（下标语义）
    s = s.replace(/[\^_]\s*\{([^{}]*)\}/g, '_$1');
    // 间距命令 \, \; \: \! \  → 空格或删除
    s = s.replace(/\\[,;:! ]/g, ' ');
    s = s.replace(/\\left|\\right|\\bigl|\\bigr|\\Bigl|\\Bigr/g, '');
    // 无参命令
    s = s.replace(/\\([a-zA-Z]+)/g, function (m, cmd) {
      if (LATEX_CMD[cmd] !== undefined) return LATEX_CMD[cmd];
      var low = cmd.toLowerCase();
      if (LATEX_CMD[low] !== undefined) return LATEX_CMD[low];
      return '';
    });
    // 转义符号
    s = s.replace(/\\([%&$_#{}])/g, '$1');
    guard++;
  } while (s !== prev && guard < 12);

  // 数学模式定界符
  s = s.replace(/\$\$([\s\S]*?)\$\$/g, '$1');
  s = s.replace(/\$([^$\n]*)\$/g, '$1');
  s = s.replace(/\\\[([\s\S]*?)\\\]/g, '$1');
  s = s.replace(/\\\(([\s\S]*?)\\\)/g, '$1');
  // 残留孤立 $ 与花括号
  s = s.replace(/\$/g, '');
  s = s.replace(/[{}]/g, '');
  // 清理多余空格
  s = s.replace(/[ \t]{2,}/g, ' ');
  s = s.replace(/ +([，。、；：！？,.;:!?])/g, '$1');
  s = s.replace(/(\d) +(\d)/g, '$1$2'); // "21. 92" → "21.92"（\text 展开后常见）
  return s;
}

function stripLatex(input) {
  if (!/\\|\$|\^|_/.test(input)) return input;
  return stripLatexOnce(String(input));
}

// ───────────────────────── 3. Markdown → parts ─────────────────────────

/**
 * 把模型输出切成 parts。
 * @param {string} raw 模型原始输出
 * @param {{route?:object,node?:object}} dict 标记解析字典 { route:{id:label}, node:{id:label} }
 */
function parseParts(raw, dict) {
  dict = dict || {};
  var routeDict = dict.route || {};
  var nodeDict = dict.node || {};

  var rep = repairMojibake(raw);
  var text = stripLatex(rep.text);

  // 块级计数器：给每个块一个唯一 seq，供 toPlainText 判断"是否同块续接"
  var seq = 0;
  var parts = [];
  var lines = text.split('\n');
  var inCode = false;
  var codeBuf = [];

  function pushBlock(type, content, extra) {
    var p = { t: type, text: content, seq: ++seq };
    if (extra) for (var k in extra) p[k] = extra[k];
    parts.push(p);
  }

  for (var i = 0; i < lines.length; i++) {
    var line = lines[i];
    var trimmed = line.trim();

    // 代码块围栏
    if (/^```/.test(trimmed)) {
      if (inCode) {
        pushBlock('pre', codeBuf.join('\n'));
        codeBuf = [];
        inCode = false;
      } else {
        inCode = true;
      }
      continue;
    }
    if (inCode) { codeBuf.push(line); continue; }

    // 空行 → 段落分隔（合并连续空行）
    if (!trimmed) {
      if (parts.length && parts[parts.length - 1].t !== 'gap') parts.push({ t: 'gap', text: '' });
      continue;
    }

    // 水平线
    if (/^(-{3,}|\*{3,}|_{3,})$/.test(trimmed)) continue;

    // 标题 # ~ ####
    var hm = /^(#{1,6})\s+(.*)$/.exec(trimmed);
    if (hm) {
      pushBlock('h', cleanInline(hm[2]), { level: Math.min(hm[1].length, 3) });
      continue;
    }

    // 表格行：| a | b | → 转成「a · b」文本行；分隔行 |---| 丢弃
    if (/^\|.*\|$/.test(trimmed)) {
      if (/^\|[\s\-:|]+\|$/.test(trimmed)) continue;
      var cells = trimmed.replace(/^\||\|$/g, '').split('|').map(function (c) { return c.trim(); });
      pushBlock('li', cleanInline(cells.filter(Boolean).join(' · ')), { ordered: false });
      continue;
    }

    // 引用 > x
    var qm = /^>\s?(.*)$/.exec(trimmed);
    if (qm) { pushBlock('quote', cleanInline(qm[1])); continue; }

    // 无序列表 - * •
    var um = /^[-*•+]\s+(.*)$/.exec(trimmed);
    if (um) { pushBlock('li', cleanInline(um[1]), { ordered: false }); continue; }

    // 有序列表 1. 2)
    var om = /^(\d{1,2})[.)]\s+(.*)$/.exec(trimmed);
    if (om) { pushBlock('li', cleanInline(om[2]), { ordered: true, num: om[1] }); continue; }

    // 普通段落（去掉行首缩进与残留的 * 强调）
    pushBlock('p', cleanInline(trimmed));
  }
  if (inCode && codeBuf.length) pushBlock('pre', codeBuf.join('\n'));

  // 行内标记（**bold** / `code` / [路线:] / [节点:]）二次处理
  parts = expandInline(parts, routeDict, nodeDict);

  // 去掉首尾 gap、相邻 gap 合并
  var out = [];
  for (var j = 0; j < parts.length; j++) {
    var p = parts[j];
    if (p.t === 'gap') {
      if (!out.length) continue;
      if (out[out.length - 1].t === 'gap') continue;
    }
    if (p.t !== 'gap' && p.text === '' && !p.id) continue;
    out.push(p);
  }
  while (out.length && out[out.length - 1].t === 'gap') out.pop();
  if (!out.length) out.push({ t: 'p', text: '（空回复）' });

  return { parts: out, fixed: rep.fixed };
}

// 清理块内残留的 Markdown 符号。
// 注意：**bold** 与 `code` 必须留给 expandInline 处理，这里只清其余噪音。
function cleanInline(s) {
  var out = String(s);
  out = out.replace(/__([^_]+)__/g, '$1');
  out = out.replace(/~~([^~]+)~~/g, '$1');
  return out.trim();
}

// 展开后清理：清掉配对失败的孤立 ** 与 `
// 注意不能 trim——行内片段首尾空格是拼接的一部分
function cleanLeftover(s) {
  return String(s)
    .replace(/\*\*/g, '')
    .replace(/`/g, '')
    .replace(/^[*_]+|[*_]+$/g, '');
}

// 把块内的 **bold** / `code` / [路线:id] / [节点:id] 拆成子段，块类型记在 baseType
function expandInline(parts, routeDict, nodeDict) {
  var out = [];
  var tokenRe = /(\*\*[^*\n]+\*\*|`[^`\n]+`|\[路线:[a-zA-Z0-9_]+\]|\[节点:[a-zA-Z0-9_]+\])/g;

  parts.forEach(function (p) {
    if (p.t === 'gap' || p.t === 'route' || p.t === 'node' || p.t === 'pre') {
      out.push(p);
      return;
    }
    var str = p.text || '';
    if (!tokenRe.test(str)) { tokenRe.lastIndex = 0; out.push(p); return; }
    tokenRe.lastIndex = 0;

    var segs = [];
    var last = 0, m;
    while ((m = tokenRe.exec(str)) !== null) {
      if (m.index > last) segs.push({ kind: 'plain', text: str.slice(last, m.index) });
      var tok = m[0];
      if (tok.slice(0, 2) === '**') segs.push({ kind: 'b', text: tok.slice(2, -2) });
      else if (tok.charAt(0) === '`') segs.push({ kind: 'code', text: tok.slice(1, -1) });
      else {
        var mm = /^\[(路线|节点):([a-zA-Z0-9_]+)\]$/.exec(tok);
        if (mm && mm[1] === '路线' && routeDict[mm[2]]) segs.push({ kind: 'route', id: mm[2], label: routeDict[mm[2]] });
        else if (mm && mm[1] === '节点' && nodeDict[mm[2]]) segs.push({ kind: 'node', id: mm[2], label: nodeDict[mm[2]] });
        // 字典未命中 → 丢弃该标记，不裸露
      }
      last = tokenRe.lastIndex;
    }
    if (last < str.length) segs.push({ kind: 'plain', text: str.slice(last) });

    segs.forEach(function (sg) {
      if (sg.kind === 'route') { out.push({ t: 'route', id: sg.id, label: sg.label }); return; }
      if (sg.kind === 'node') { out.push({ t: 'node', id: sg.id, label: sg.label }); return; }
      var txt = cleanLeftover(sg.text);
      if (!txt) return;
      out.push({
        t: p.t,                 // 继承块类型（p/li/h/quote）
        seq: p.seq,             // 继承块 seq：同 seq = 同块，行内片段需拼回
        text: txt,
        bold: sg.kind === 'b',
        code: sg.kind === 'code',
        ordered: p.ordered,
        num: p.num,
        level: p.level
      });
    });
  });
  return out;
}

// 兼容旧调用：只返回 parts 数组
function parsePartsArray(raw, dict) {
  return parseParts(raw, dict).parts;
}

// 纯文本导出。
// parts 里同一块被 expandInline 拆成多条（bold/code/行内片段），用 seq 判断同块并拼回；
// 不同块（seq 不同）之间才换行。
function toPlainText(parts, mode) {
  var groups = [];   // [{type, num, ordered, text}]
  (parts || []).forEach(function (p) {
    if (p.t === 'gap') { groups.push({ type: 'gap', text: '' }); return; }
    if (p.t === 'route' || p.t === 'node') {
      groups.push({ type: 'inline', text: '「' + p.label + '」' });
      return;
    }
    var last = groups[groups.length - 1];
    var sameBlock = last && last.seq !== undefined && p.seq !== undefined && last.seq === p.seq;
    if (sameBlock) {
      last.text += p.text || '';
      return;
    }
    groups.push({ type: p.t, seq: p.seq, num: p.num, ordered: !!p.ordered, text: p.text || '' });
  });

  var out = [];
  groups.forEach(function (g) {
    if (g.type === 'gap') { out.push('\n'); return; }
    if (g.type === 'li' && g.ordered) out.push('\n' + (g.num || '') + '. ' + g.text);
    else if (g.type === 'li') out.push('\n· ' + g.text);
    else if (g.type === 'inline') out.push(g.text);
    else if (g.type === 'pre') out.push('\n' + g.text + '\n');
    else out.push('\n' + g.text);
  });
  return out.join('').replace(/[ \t]+\n/g, '\n').replace(/\n{3,}/g, '\n\n').trim();
}

module.exports = {
  repairMojibake: repairMojibake,
  stripLatex: stripLatex,
  parseParts: parseParts,
  parsePartsArray: parsePartsArray,
  toPlainText: toPlainText,
  MARK_RE: MARK_RE
};
