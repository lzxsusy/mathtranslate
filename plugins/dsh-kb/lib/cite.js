// lib/cite.js
// 引用成形：固定格式的知识坐标 + 可读摘录 + 可解释的 why。
// 不依赖任何外部库；不读文件。

const KIND_ZH = {
  theorem: '定理', definition: '定义', proposition: '命题', lemma: '引理', corollary: '推论',
  proof: '证明', remark: '注', example: '例', section: '', text: '正文', equation: '式',
  notation: '记号', conjecture: '猜想', problem: '问题', review: '综述',
};

export function kindZh(kind) {
  return KIND_ZH[kind] == null ? String(kind || '') : KIND_ZH[kind];
}

/**
 * 去掉排版命令，留下可读文本。检索时用原文，展示时用这个。
 */
export function cleanTex(input) {
  let s = String(input == null ? '' : input);
  // 来源标注 / 校勘标记
  s = s.replace(/【来源：[^】]*】/g, ' ');
  s = s.replace(/［来源：[^］]*］/g, ' ');
  // 逐层拆掉纯排版包裹命令（保留内容）
  for (const cmd of ['yizhu', 'emph', 'textbf', 'textit', 'textrm', 'textsf', 'text', 'mbox', 'footnote', 'fkstmt']) {
    s = unwrapCommand(s, cmd);
  }
  // 数学环境外壳
  s = s.replace(/\\begin\{(?:equation\*?|align\*?|gather\*?|eqnarray\*?|enumerate|itemize|description|quote|center)\}(?:\[[^\]]*\])?/g, ' ');
  s = s.replace(/\\end\{(?:equation\*?|align\*?|gather\*?|eqnarray\*?|enumerate|itemize|description|quote|center)\}/g, ' ');
  s = s.replace(/\\tag\*?\{([^}]*)\}/g, ' ($1) ');
  s = s.replace(/\\(?:medskip|bigskip|smallskip|noindent|par|small|footnotesize|normalsize|centering|hspace\*?\{[^}]*\}|vspace\*?\{[^}]*\})\b/g, ' ');
  s = s.replace(/\\item\b(?:\[[^\]]*\])?/g, ' ');
  s = s.replace(/\\label\{[^}]*\}/g, ' ');
  s = s.replace(/\\index\{[^}]*\}/g, ' ');
  s = s.replace(/\\(?:quad|qquad|,|;|!| )/g, ' ');
  s = s.replace(/[ \t]+/g, ' ').replace(/ ?\n ?/g, '\n').replace(/\n{2,}/g, '\n').trim();
  return s;
}

function unwrapCommand(s, cmd) {
  const needle = `\\${cmd}{`;
  let out = '';
  let i = 0;
  for (;;) {
    const p = s.indexOf(needle, i);
    if (p < 0) { out += s.slice(i); break; }
    out += s.slice(i, p);
    let depth = 0;
    let j = p + needle.length - 1; // 指向 '{'
    for (; j < s.length; j++) {
      const c = s[j];
      if (c === '{') depth++;
      else if (c === '}') { depth--; if (depth === 0) break; }
    }
    if (j >= s.length) { out += s.slice(p); break; }
    out += s.slice(p + needle.length, j);
    i = j + 1;
  }
  return out;
}

/**
 * `§3.2`；没有节号时按「节标题 → 第 N 章 标题 → 空」逐级回退。
 * 全库有 2256 个单元 section 为 null（zh-only / 前置单元），
 * 这里绝不能输出 `§undefined` 或 `front`。
 */
export function sectionRef(unit) {
  if (!unit) return '';
  const sec = unit.section || {};
  if (sec.num) return `§${sec.num}`;
  if (sec.title) return `§${sec.title}`;
  const ch = unit.chapter || {};
  if (ch.num && ch.title) return `第 ${ch.num} 章 ${ch.title}`;
  if (ch.num) return `第 ${ch.num} 章`;
  if (ch.title) return `${ch.title}`;
  return '';
}

export function pageRef(unit) {
  if (!unit || !unit.page || unit.page.start == null) return '';
  const { start, end } = unit.page;
  const span = end != null && end !== start ? `${start}–${end}` : `${start}`;
  return `（原书 p.${span}）`;
}

function ordinalRef(unit) {
  const zh = kindZh(unit.kind);
  if (unit.number) return zh ? `${zh} ${unit.number}` : String(unit.number);
  if (unit.ordinal != null && zh) return `第 ${unit.ordinal} 个${zh}`;
  return zh;
}

/**
 * 固定引用格式：`SY08-02《凝聚层的导出范畴》§3.2 定理 3.2.1（原书 p.548）`
 * - 无页码则省略括号；
 * - 无编号用「§3.2 第 2 个定理」；
 * - section 单元只到节号。
 */
export function citeUnit(unit) {
  if (!unit) return '';
  const head = `${unit.work || ''}《${unit.work_title || ''}》`;
  const sec = sectionRef(unit);
  const page = pageRef(unit);
  let mid;
  if (unit.kind === 'section') {
    // 章节单元光有「§4」读者无法判断是不是自己要的那一节，补上节标题
    const title = (unit.section && unit.section.title) || unit.title || '';
    mid = title && sec ? `${sec} ${title}` : (sec || title);
  } else if (unit.kind === 'text') {
    mid = [sec, '正文'].filter(Boolean).join(' ');
  } else {
    mid = [sec, ordinalRef(unit)].filter(Boolean).join(' ');
  }
  if (!mid) mid = ordinalRef(unit);
  return `${head}${mid}${page}`;
}

/** 缺预备的短坐标：`§1.1 定义 1.3（全忠实）` */
export function needRef(unit, term) {
  if (!unit) return '';
  const sec = sectionRef(unit);
  const tail = term ? `（${term}）` : '';
  if (unit.kind === 'equation' || unit.number == null && unit.kind === 'text') {
    return [sec, unit.number ? `式 (${unit.number})` : '正文'].filter(Boolean).join(' ') + tail;
  }
  const label = ordinalRef(unit);
  return [sec, label].filter(Boolean).join(' ') + tail;
}

/** 展示用摘录：先清洗，再按句号截断 */
export function excerpt(unit, max = 220) {
  if (!unit) return '';
  const src = unit.statement || unit.text || '';
  let s = cleanTex(src);
  if (!s) return '';
  if (s.length > max) {
    const window = s.slice(0, max + 40);
    let cut = -1;
    for (const p of ['。', '；', '！', '？', '. ']) {
      const idx = window.lastIndexOf(p, max);
      if (idx > cut) cut = idx;
    }
    if (cut >= Math.floor(max * 0.4)) s = s.slice(0, cut + 1);
    else s = s.slice(0, max);
    s = s.trim();
    if (!/[。；！？.]$/.test(s)) s += '…';
  }
  return s;
}

export function quoteList(items) {
  const arr = (items || []).filter(Boolean);
  if (!arr.length) return '';
  return arr.map((x) => `「${x}」`).join('');
}

const FIELD_ZH = {
  statement: 'statement',
  name: 'title',
  section: '节标题',
  chapter: '章标题',
  work: '书名',
  keywords: 'keywords',
  sectionBody: '本节正文',
  proof: 'proof',
};

export function fieldZh(field, unit) {
  const base = FIELD_ZH[field] || field;
  if (field === 'section' && unit) {
    const sec = sectionRef(unit);
    return sec ? `${sec} 节标题` : base;
  }
  return base;
}

/**
 * 可解释的 why：
 *   命中概念「凝聚层」「导出范畴」（§3.2 节标题）、「正合函子」（statement）
 *   + 困惑点「正合」「同构」（statement）；§3.2 本节主定理
 * hits: [{ zh, field }]；groups 由 field 聚在一起。
 */
export function composeWhy({ concepts = [], properties = [], structural = '', aliases = [], unit = null } = {}) {
  const parts = [];
  const fmt = (hits) => {
    const byField = new Map();
    for (const h of hits) {
      if (!byField.has(h.field)) byField.set(h.field, []);
      const arr = byField.get(h.field);
      if (!arr.includes(h.zh)) arr.push(h.zh);
    }
    return [...byField.entries()]
      .map(([field, arr]) => `${quoteList(arr)}（${fieldZh(field, unit)}）`)
      .join('、');
  };
  if (concepts.length) parts.push(`命中概念${fmt(concepts)}`);
  if (properties.length) parts.push(`${concepts.length ? '+ ' : ''}困惑点${fmt(properties)}`);
  let body = parts.join('');
  if (aliases.length) body += `；同义词 ${aliases.map((a) => `『${a.from}』→${a.to}`).join('，')}`;
  if (structural) body += `；${structural}`;
  return body || structural || '';
}

export function needsLine(needs) {
  const arr = (needs || []).map((n) => n.cite).filter(Boolean);
  if (!arr.length) return '';
  return `缺预备：${arr.join('；')}`;
}
