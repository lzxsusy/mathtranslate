// lib/locate.js
// 知识坐标检索：意图切分 -> 线性扫描打分 -> 成形（cite / why / needs）-> 拒答或歧义处理。
//
// 设计要点（01_DESIGN.md §3）：
// - 纯确定性，同 query 两次输出逐字节一致（排序 tie-break 用 uid）；
// - 线性扫描，不建倒排索引（6 万 unit 量级，这是有意的取舍）；
// - 打分权重 concept .45 / property .30 / type .10 / struct .10 / proximity .05，
//   同 section 多 unit 命中 ×1.1，点名单部作品 ×1.5；
// - 拒答：best < 0.45，或问题带性质词但库里完全没有该性质的讨论；
// - 候选跨 ≥3 部作品且分差 < 0.1 时按作品分组，各给 top1，不硬选。

import { readFileSync } from 'node:fs';
import { analyze, lexiconFor, normalizeText } from './intent.js';
import { citeUnit, excerpt, composeWhy, needRef, kindZh, sectionRef } from './cite.js';
import { neighbors, sectionKey, compareNum } from './units.js';
import { bridgeQuery, isEnglishStop } from './bridge.js';
import { aliasOf } from './work_alias.js';

// ---------------------------------------------------------------------------
// 配置（lib/config.json 缺失时用这里的默认值，方便单独拷走模块）
// ---------------------------------------------------------------------------
const DEFAULTS = {
  weights: { concept: 0.45, property: 0.3, type: 0.1, struct: 0.1, prox: 0.05 },
  threshold: 0.45,
  workBoost: 1.5,
  workMassBonus: 0.06,
  sectionBoost: 1.1,
  sectionCap: 1,
  backMatterPenalty: 0.7,
  ambiguity: { minWorks: 3, scoreWindow: 0.1, maxGroups: 3 },
  limit: 5,
  maxLimit: 20,
  stmtCap: 1600,
  confidence: { high: 0.75, medium: 0.55 },
};

function mergeConfig(base, extra) {
  if (!extra || typeof extra !== 'object') return base;
  const out = { ...base };
  for (const k of Object.keys(extra)) {
    const v = extra[k];
    if (v && typeof v === 'object' && !Array.isArray(v) && base[k] && typeof base[k] === 'object') {
      out[k] = { ...base[k], ...v };
    } else if (v !== undefined) {
      out[k] = v;
    }
  }
  return out;
}

const CFG = (() => {
  try {
    const raw = readFileSync(new URL('./config.json', import.meta.url), 'utf8');
    return mergeConfig(DEFAULTS, JSON.parse(raw));
  } catch {
    return DEFAULTS;
  }
})();

let DEBUG_RANK = null;
/** 调试用：最近一次 locate({debug:true}) 的完整排名（含各分项） */
export function debugRank() {
  return DEBUG_RANK;
}

// 字段权重（design §3.3）
// keywords: A 的 keywords 是自动抽取的（src TERMS.tsv），常有「只打标签、statement 里不出现」
// 的情况；设计稿的 1.2 是按人工关键词估的，这里降到 0.8，让 statement 证据优先于标签。
const FIELD_W = {
  keywords: 0.8, statement: 1.0, name: 1.0, work_title: 0.5, chapter: 0.45,
  section: 0.9, sectionBody: 0.35, proof: 0.35, refEquation: 1.0,
  // 本节正文紧跟在编号陈述之后、且在下一编号陈述之前提到该概念：
  // 这是「本条定理/命题的说明段」，比泛泛的本节正文可信（层化的构造 → 命题 5）。
  contextLift: 0.55,
};
const REF_EQ_RE = /(?:由|按|用|依)\s*[（(]\s*\d{1,3}\s*[)）]\s*(?:定义|给出|确定|所定)|式\s*[（(]\s*\d{1,3}\s*[)）]|形如\s*[（(]\s*\d{1,3}\s*[)）]/;
const FIELD_ORDER = ['keywords', 'name', 'statement', 'refEquation', 'contextLift', 'section', 'work_title', 'chapter', 'sectionBody', 'proof'];

const TYPE_MATCH = {
  definition: { definition: 1, notation: 0.8, example: 0.4, theorem: 0.2, proposition: 0.2, lemma: 0.2, corollary: 0.2, text: 0.3, section: 0.3, remark: 0.3, proof: 0.2 },
  theorem: { theorem: 1, proposition: 1, lemma: 0.85, corollary: 0.85, definition: 0.2, text: 0.35, section: 0.3, example: 0.5, remark: 0.4, proof: 0.5 },
  example: { example: 1, remark: 0.5, theorem: 0.4, proposition: 0.4, text: 0.4, section: 0.3, definition: 0.3 },
  proof: { proof: 1, theorem: 0.4, proposition: 0.4, lemma: 0.4, text: 0.2, section: 0.2 },
  general: { theorem: 0.6, proposition: 0.6, definition: 0.6, lemma: 0.55, corollary: 0.55, example: 0.5, remark: 0.45, text: 0.5, section: 0.45, notation: 0.4, conjecture: 0.5, problem: 0.5, proof: 0.2 },
};

// ---------------------------------------------------------------------------
// 小工具
// ---------------------------------------------------------------------------
function nowMs() {
  return Number(process.hrtime.bigint()) / 1e6;
}

function escRe(s) {
  return s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

function confidenceOf(score) {
  if (score >= CFG.confidence.high) return 'high';
  if (score >= CFG.confidence.medium) return 'medium';
  return 'low';
}

function clampLimit(v) {
  const n = Number(v);
  if (!Number.isFinite(n) || n <= 0) return CFG.limit;
  return Math.max(1, Math.min(CFG.maxLimit, Math.floor(n)));
}

function sectionNumOf(u) {
  return (u.section && u.section.num) || '';
}

/** 同节里位于位置 p 之后的下一个编号陈述的位置（没有则 Infinity）。 */
function nextStmtPos(kb, sk, p) {
  const arr = kb._secStmtPos && kb._secStmtPos.get(sk);
  if (!arr || !arr.length) return Infinity;
  let lo = 0;
  let hi = arr.length;
  while (lo < hi) {
    const mid = (lo + hi) >> 1;
    if (arr[mid] <= p) lo = mid + 1; else hi = mid;
  }
  return lo < arr.length ? arr[lo] : Infinity;
}

function textPos(kb, uid) {
  const p = kb._pos.get(uid);
  return p == null ? Number.MAX_SAFE_INTEGER : p;
}

// ---------------------------------------------------------------------------
// 一次性构造查询用的正则：所有 concept / property / unknown 字面形
// ---------------------------------------------------------------------------
function buildFormIndex(cGroups, pGroups) {
  const map = new Map(); // form -> { c: [gi], p: [pi], ascii }
  const put = (form, slot, idx) => {
    const f = String(form || '');
    if (!f) return;
    let e = map.get(f);
    if (!e) {
      e = { c: [], p: [], ascii: /^[\x20-\x7e]+$/.test(f) };
      map.set(f, e);
    }
    if (!e[slot].includes(idx)) e[slot].push(idx);
  };
  cGroups.forEach((g, i) => g.forms.forEach((f) => put(f, 'c', i)));
  pGroups.forEach((g, i) => g.forms.forEach((f) => put(f, 'p', i)));

  const forms = [...map.keys()].sort((a, b) => b.length - a.length || (a < b ? -1 : 1));
  let re = null;
  if (forms.length) {
    const parts = forms.map((f) => (map.get(f).ascii
      ? `(?<![a-z])${escRe(f)}(?![a-z])`
      : escRe(f)));
    try {
      re = new RegExp(parts.join('|'), 'g');
    } catch {
      re = null;
    }
  }
  return { re, map };
}

// ---------------------------------------------------------------------------
// 打分
// ---------------------------------------------------------------------------
function typeScore(questionType, kind) {
  const table = TYPE_MATCH[questionType] || TYPE_MATCH.general;
  const v = table[kind];
  return v == null ? 0.2 : v;
}

function structScore(u) {
  let s = 0;
  if (u.number) s += 0.45;
  if (u.page && u.page.start != null) s += 0.35;
  if (u.confidence === 'exact') s += 0.1;
  else if (u.confidence === 'simulated') s += 0.05;
  if (u.label) s += 0.05;
  if ((u.keywords || []).length) s += 0.05;
  return Math.min(1, s);
}

// 证明单元（真 refs 或同节启发式）
function proofUnitOf(kb, u) {
  for (const r of u.refs || []) {
    if (r && r.rel === 'proved_by' && r.target) {
      const t = kb._byUid.get(r.target);
      if (t && t.kind === 'proof') return t;
    }
  }
  return null;
}

// ---------------------------------------------------------------------------
// 缺预备（needs）
// ---------------------------------------------------------------------------
const NEED_MAX = 3;

function defsOfWork(kb, work) {
  if (!kb._defsByWork) kb._defsByWork = new Map();
  let arr = kb._defsByWork.get(work);
  if (!arr) {
    arr = kb.units.filter((u) => u.work === work && u.kind === 'definition' && (u.statement || u.text));
    kb._defsByWork.set(work, arr);
  }
  return arr;
}

function unitsOfWork(kb, work) {
  if (!kb._unitsByWork) kb._unitsByWork = new Map();
  let arr = kb._unitsByWork.get(work);
  if (!arr) {
    arr = kb.units.filter((u) => u.work === work);
    kb._unitsByWork.set(work, arr);
  }
  return arr;
}

/** 定义单元的「被定义项」：优先「称…为X」句式里的术语 */
function definiendum(defUnit, lex) {
  const text = defUnit.statement || defUnit.text || '';
  let best = null;
  for (const t of lex.terms) {
    if (t.basic) continue;
    const forms = t.forms.filter((f) => !/^[\x20-\x7e]+$/.test(f));
    for (const f of forms) {
      const p = text.indexOf(f);
      if (p < 0) continue;
      const before = text.slice(Math.max(0, p - 60), p);
      const named = /称[^。；]{0,60}$/.test(before) || before.includes('所谓') || before.includes('定义为');
      const score = (named ? 10 : 0) + Math.min(f.length, 8) + (p / Math.max(1, text.length));
      if (!best || score > best.score) best = { term: t, form: f, score };
    }
  }
  return best ? best.term : null;
}

function findEquationUnit(kb, work, secNum, num) {
  const list = unitsOfWork(kb, work);
  const same = [];
  const rest = [];
  for (const u of list) {
    const text = u.text || '';
    if (!(text.includes(`\\tag{${num}}`) || text.includes(`式 (${num})`) || text.includes(`式（${num}）`) || text.includes(`(${num})`))) continue;
    if (sectionNumOf(u) === secNum) same.push(u); else rest.push(u);
  }
  const pick = same.find((u) => (u.text || '').includes(`\\tag{${num}}`))
    || same[0] || rest.find((u) => (u.text || '').includes(`\\tag{${num}}`)) || rest[0];
  return pick || null;
}

function equationTerm(kb, unit, num, lex) {
  // 只认公式号**附近**的术语：「(30) 定义的函子 Φ_E」挨着的是积分变换，
  // 而「有左伴随函子」里的伴随只是顺带提到，不该当成这条公式的名字。
  const text = unit.text || '';
  let pos = text.indexOf(`\\tag{${num}}`);
  if (pos < 0) pos = text.indexOf(`(${num})`);
  if (pos < 0) pos = 0;
  const win = text.slice(Math.max(0, pos - 40), pos + 120);
  let best = '';
  let bestD = Infinity;
  for (const t of lex.terms) {
    if (t.basic) continue;
    for (const f of t.forms) {
      if (/^[\x20-\x7e]+$/.test(f)) continue;
      const i = win.indexOf(f);
      if (i < 0) continue;
      const d = Math.abs(Math.max(0, pos - 40) + i - pos);
      if (d < bestD) { bestD = d; best = t.zh; }
    }
  }
  return best;
}

function buildNeeds(kb, unit, intentRaw) {
  const lex = lexiconFor(intentRaw.terms);
  const covered = new Set();
  for (const g of [...intentRaw.groups.concepts, ...intentRaw.groups.properties]) {
    covered.add(g.zh);
    for (const s of g.surfaces) covered.add(s);
    for (const f of g.forms) covered.add(f);
  }
  const out = [];
  const seen = new Set();
  const push = (u, term, cite) => {
    if (!u || seen.has(u.uid)) return;
    seen.add(u.uid);
    out.push({ unit: u, term: term || '', cite: cite || '' });
  };

  // 1) 真 refs 里的 definition / equation
  for (const r of unit.refs || []) {
    if (!r || !r.target) continue;
    const t = kb._byUid.get(r.target);
    if (!t) continue;
    if (r.rel !== 'uses' && r.rel !== 'depends' && r.rel !== 'requires') continue;
    if (t.kind !== 'definition' && t.kind !== 'equation') continue;
    const term = definiendum(t, lex);
    if (term && covered.has(term.zh)) continue;
    push(t, term ? term.zh : '');
  }

  // 2) statement 里显式引用的公式号（如「由 (30) 定义的函子」）
  const stmt = unit.statement || unit.text || '';
  const eqNums = [];
  for (const m of stmt.matchAll(/(?:式\s*)?[(（]\s*(\d{1,3})\s*[)）]/g)) {
    if (!eqNums.includes(m[1])) eqNums.push(m[1]);
  }
  for (const num of eqNums) {
    const eq = findEquationUnit(kb, unit.work, sectionNumOf(unit), num);
    if (!eq) continue;
    const term = equationTerm(kb, eq, num, lex);
    if (term && covered.has(term)) continue;
    // 公式本体（带 \tag 或「式 (N)」）比「正文」好引用
    const isEq = (eq.text || '').includes(`\\tag{${num}}`) || (eq.text || '').includes(`式 (${num})`) || (eq.text || '').includes(`式（${num}）`);
    const cite = isEq ? [sectionRef(eq), `式 (${num})`].filter(Boolean).join(' ') : '';
    push(eq, term || '', cite);
  }

  // 3) 派生：statement 里出现、查询没覆盖、同作品更早有定义的技术术语
  const defs = defsOfWork(kb, unit.work).filter((d) => textPos(kb, d.uid) < textPos(kb, unit.uid));
  if (defs.length) {
    const wanted = [];
    for (const t of lex.terms) {
      if (t.basic) continue;
      if (covered.has(t.zh)) continue;
      const zhForms = t.forms.filter((f) => !/^[\x20-\x7e]+$/.test(f));
      const hitForm = zhForms.find((f) => stmt.includes(f));
      if (!hitForm) continue;
      let best = null;
      for (const d of defs) {
        const dt = d.statement || d.text || '';
        if (!dt.includes(hitForm)) continue;
        const p = dt.indexOf(hitForm);
        const before = dt.slice(Math.max(0, p - 60), p);
        const named = /称[^。；]{0,60}$/.test(before) || before.includes('所谓');
        const score = (named ? 10 : 0) + Math.min(hitForm.length, 8);
        if (!best || score > best.score) best = { unit: d, score };
      }
      if (best) wanted.push({ term: t.zh, unit: best.unit, score: best.score });
    }
    wanted.sort((a, b) => b.score - a.score || textPos(kb, a.unit.uid) - textPos(kb, b.unit.uid) || (a.term < b.term ? -1 : 1));
    for (const w of wanted.slice(0, 2)) push(w.unit, w.term);
  }

  out.sort((a, b) => textPos(kb, a.unit.uid) - textPos(kb, b.unit.uid) || (a.unit.uid < b.unit.uid ? -1 : 1));
  return out.slice(0, NEED_MAX).map((x) => ({
    cite: x.cite ? (x.term ? `${x.cite}（${x.term}）` : x.cite) : needRef(x.unit, x.term),
    uid: x.unit.uid,
    kind: x.unit.kind,
    term: x.term || undefined,
  }));
}

// ---------------------------------------------------------------------------
// 为什么要看这条（可解释）
// ---------------------------------------------------------------------------
function sectionReason(kb, unit) {
  const sec = sectionRef(unit) || '';
  if (unit.kind === 'section') return `${sec} 本节`;
  if (unit.kind === 'text') return `${sec} 本节正文`;
  const num = sectionNumOf(unit);
  const siblings = kb.units.filter((u) => u.work === unit.work && sectionNumOf(u) === num
    && (u.kind === 'theorem' || u.kind === 'proposition') && u.number);
  siblings.sort((a, b) => compareNum(a.number, b.number));
  if (siblings.length && siblings[0].uid === unit.uid) return `${sec} 本节主定理`;
  if (unit.kind === 'definition') return `${sec} 本节定义`;
  return `${sec} 本节${kindZh(unit.kind)}`;
}

// ---------------------------------------------------------------------------
// 主入口
// ---------------------------------------------------------------------------
export function locate(kb, opts = {}) {
  const t0 = nowMs();
  const question = opts.question == null ? '' : String(opts.question);
  const limit = clampLimit(opts.limit);
  const requestedWork = opts.work ? String(opts.work) : null;
  const workAlias = requestedWork ? aliasOf(requestedWork) : null;
  const workFilter = workAlias || requestedWork;
  const kindFilter = opts.kind ? String(opts.kind) : null;

  // 英文提问：先把术语桥成中文再切意图。公式原样保留；question_type 仍按原句判
  // （否则 what/why 被当停用词删掉，定理/定义意图会丢）。
  // 但英文术语本来就能被 lexicon 识别；只有原句把 What/Why 这类疑问词当成「未知概念」
  // 时才改用桥接文本，否则「Fourier–Mukai transform」等词的中文形会改变候选打分，
  // 把原本稳定的英文落点挤掉（engine_locate A5 回归）。
  const bridged = bridgeQuery(question, kb.terms);
  const original = analyze(question, { works: kb.works, terms: kb.terms, aliases: kb._alias });
  const stopUnknown = original.groups.unknown.some((g) => isEnglishStop(g.zh));
  const intentRaw = bridged.changed && stopUnknown
    ? analyze(bridged.text || question, { works: kb.works, terms: kb.terms, aliases: kb._alias })
    : original;
  intentRaw.terms = kb.terms;
  const intent = {
    concepts: intentRaw.concepts,
    properties: intentRaw.properties,
    question_type: intentRaw.question_type,
    work: intentRaw.work || workFilter,
    markers: intentRaw.markers,
    unknown: intentRaw.unknown,
  };

  const finish = (located, locators, note) => {
    const ms = nowMs() - t0;
    const q = kb.stats.query;
    q.count += 1;
    q.lastMs = Math.round(ms * 100) / 100;
    q.maxMs = Math.max(q.maxMs || 0, q.lastMs);
    kb._qtimes.push(ms);
    if (kb._qtimes.length > 50) kb._qtimes.shift();
    const sorted = kb._qtimes.slice().sort((a, b) => a - b);
    q.p50Ms = Math.round(sorted[Math.floor(sorted.length / 2)] * 100) / 100;
    return {
      located,
      intent,
      locators,
      note,
      ...(workAlias ? { alias: { requested: requestedWork, resolved: workFilter } } : {}),
      ...(bridged.matched.length ? { bridge: { matched: bridged.matched, text: bridged.text } } : {}),
    };
  };

  if (!question.trim()) {
    return finish(false, [], '问题为空：请给出要查的数学问题（中文或英文均可）。');
  }

  // 未知词（如「谱序列」）并入概念组一起打分：它们是用户真正在问的东西，
  // 只当「噪声」会让 3.2.1 这类靠 section 聚合的单元分数虚高。
  // 拉丁专名（Orlov / Bondal–Orlov / Nakayama）不按字面打分，而是先解析成「名字 → 编号定理」：
  // 库里常常只写「原文定理 2.1.3」，名字本身在定理正文里根本不出现（Bondal–Orlov），
  // 靠字面匹配永远排不上来。
  const conceptGroups = [];
  const isUnkArr = [];
  const nameTargets = new Map(); // uid -> { label, primary }
  const wantsTheorem = /定理|theorem|命题|proposition/i.test(question);
  for (const g of intentRaw.groups.concepts) { conceptGroups.push(g); isUnkArr.push(false); }
  for (const g of intentRaw.groups.unknown) {
    if (!g.must) { conceptGroups.push(g); isUnkArr.push(true); continue; }
    const flat = [];
    for (const e of g.en) {
      const en = normalizeText(e);
      for (const [k, rec] of kb._nameIndex || []) {
        if (!k.endsWith('|' + en)) continue;
        if (workFilter && !k.startsWith(workFilter + '|')) continue;
        for (const t of rec) flat.push(t);
      }
    }
    if (!flat.length || !wantsTheorem) { conceptGroups.push(g); isUnkArr.push(true); continue; }
    // 消歧：命中的片段里还出现了问题的其它概念（「Orlov」+「爆破」）→ 才是用户问的那条定理
    const otherForms = conceptGroups.flatMap((x) => x.forms).filter((f) => f && f.length >= 2);
    let best = null;
    let bestS = -Infinity;
    for (const t of flat) {
      const snip = String(t.snip || '').toLowerCase();
      let sc = 0;
      for (const f of otherForms) if (snip.includes(f)) sc += 10;
      sc -= Math.min(5, (t.dist || 0) / 20);
      if (sc > bestS || (sc === bestS && best && t.uid < best.uid)) { bestS = sc; best = t; }
    }
    if (best) nameTargets.set(best.uid, { label: g.zh, primary: true });
    for (const t of flat) if (!nameTargets.has(t.uid)) nameTargets.set(t.uid, { label: g.zh, primary: false });
  }
  const cGroups = conceptGroups;
  const pGroups = intentRaw.groups.properties;
  const nC = cGroups.length;
  const nP = pGroups.length;
  const isUnk = (gi) => !!isUnkArr[gi];

  if (!nC && !nP) {
    return finish(false, [], '没有从问题里识别出可检索的数学术语（概念/性质均为空）。请给出具体术语，例如「全忠实函子」「凝聚层的导出范畴」。');
  }

  if (workFilter && !kb._byWork.has(workFilter)) {
    return finish(false, [], `库里没有作品 ${workFilter}；可用作品：${kb.works.map((w) => w.work).slice(0, 8).join('、')}${kb.works.length > 8 ? ' 等' : ''}。`);
  }

  // ---- 扫描 ----
  const { re, map } = buildFormIndex(cGroups, pGroups);
  const units = kb.units;
  const meta = kb._idx;
  const matchedUnits = [];
  const secHas = new Map(); // sectionKey -> Set<conceptGroupIndex>
  const anyC = new Uint8Array(nC);
  const numCov = new Uint8Array(nC); // 有编号陈述里真正讲了（权重≥0.5）的概念
  const anyP = new Uint8Array(nP);
  const dfC = new Uint32Array(nC); // 每个概念在多少个 unit 里出现（用于 IDF，稀有概念更有信息量）
  const dfP = new Uint32Array(nP);

  if (re && nC + nP > 0) {
    for (let i = 0; i < units.length; i++) {
      const m0 = meta[i];
      if (!m0.stmt) continue;
      re.lastIndex = 0;
      let hit = null;
      let cMap = null;
      let pMap = null;
      let m;
      while ((m = re.exec(m0.stmt)) !== null) {
        if (m[0] === '') { re.lastIndex++; continue; }
        const info = map.get(m[0]);
        if (!info) continue;
        const w = info.ascii ? 0.9 : 1.0;
        for (const gi of info.c) {
          cMap = cMap || new Map();
          const prev = cMap.get(gi);
          if (!prev || prev.w < w) cMap.set(gi, { w, field: 'statement', pos: m.index });
          anyC[gi] = 1;
        }
        for (const pi of info.p) {
          pMap = pMap || new Map();
          const prev = pMap.get(pi);
          if (!prev || prev.w < w) pMap.set(pi, { w, field: 'statement', pos: m.index });
          anyP[pi] = 1;
        }
        hit = true;
      }
      if (!hit) continue;

      // 短词被长词吃掉的补救：只在已经有命中的 unit 上补，代价可忽略
      if (cMap && cMap.size < nC) {
        for (let gi = 0; gi < nC; gi++) {
          if (cMap.has(gi)) continue;
          for (const f of cGroups[gi].forms) {
            const p = m0.stmt.indexOf(f);
            if (p >= 0) { cMap.set(gi, { w: /^[\x20-\x7e]+$/.test(f) ? 0.9 : 1.0, field: 'statement', pos: p }); anyC[gi] = 1; break; }
          }
        }
      }
      if (pMap && pMap.size < nP) {
        for (let pi = 0; pi < nP; pi++) {
          if (pMap.has(pi)) continue;
          for (const f of pGroups[pi].forms) {
            const p = m0.stmt.indexOf(f);
            if (p >= 0) { pMap.set(pi, { w: /^[\x20-\x7e]+$/.test(f) ? 0.9 : 1.0, field: 'statement', pos: p }); anyP[pi] = 1; break; }
          }
        }
      }
      void cMap; void pMap;

      // 标题 / keywords 补查（只在 statement 没命中时）
      const fill = (groups, gMap, any) => {
        for (let gi = 0; gi < groups.length; gi++) {
          if (gMap && gMap.has(gi)) continue;
          const g = groups[gi];
          let best = null;
          for (const f of g.forms) {
            const ascii = /^[\x20-\x7e]+$/.test(f);
            const cands = [
              ['keywords', FIELD_W.keywords, m0.kw],
              ['name', FIELD_W.name, m0.name],
              ['section', FIELD_W.section, m0.sec],
              ['work_title', FIELD_W.work_title, m0.work],
              ['chapter', FIELD_W.chapter, m0.chap],
            ];
            for (const [field, w0, hay] of cands) {
              if (!hay || !hay.includes(f)) continue;
              const w = w0 * (ascii ? 0.9 : 1.0);
              if (!best || w > best.w) best = { w, field, pos: -1 };
            }
            if (best && best.field === 'keywords') break;
          }
          if (best) {
            gMap = gMap || new Map();
            gMap.set(gi, best);
            if (any) any[gi] = 1;
          }
        }
        return gMap;
      };
      const cMap2 = fill(cGroups, cMap, anyC);
      const pMap2 = fill(pGroups, pMap, anyP);

      // 本节概念覆盖（给同 section 其它 unit 用 0.35 的权重）
      if (cMap2 && cMap2.size) {
        const sk = sectionKey(units[i].work, sectionNumOf(units[i]));
        let set = secHas.get(sk);
        if (!set) { set = new Set(); secHas.set(sk, set); }
        for (const gi of cMap2.keys()) if (!isUnk(gi)) set.add(gi);
      }
      for (const gi of cMap2 ? cMap2.keys() : []) dfC[gi]++;
      for (const pi of pMap2 ? pMap2.keys() : []) dfP[pi]++;
      matchedUnits.push({ i, c: cMap2 || new Map(), p: pMap2 || new Map() });
    }
  }

  // 本节「顺带提到」表：sectionKey -> gi -> 位置列表。用于把「正文里提了一句」
  // 提升到它前面的那条编号陈述（层化的构造 → 命题 5）。
  const secMentions = new Map();
  for (const hit of matchedUnits) {
    if (!hit.c.size) continue;
    const u = units[hit.i];
    const sk = sectionKey(u.work, sectionNumOf(u));
    let m = secMentions.get(sk);
    if (!m) secMentions.set(sk, (m = new Map()));
    const p = kb._pos.get(u.uid);
    for (const gi of hit.c.keys()) {
      if (isUnk(gi)) continue;
      let arr = m.get(gi);
      if (!arr) m.set(gi, (arr = []));
      arr.push(p);
    }
  }

  // ---- IDF：全库到处都有的词（凝聚层/导出范畴）不该压过稀有词（积分变换/Orlov）----
  const N = Math.max(1, units.length);
  const iwC = new Float64Array(nC);
  const iwP = new Float64Array(nP);
  let sumIwC = 0;
  let sumIwP = 0;
  for (let gi = 0; gi < nC; gi++) { iwC[gi] = Math.log(1 + N / (1 + dfC[gi])); sumIwC += iwC[gi]; }
  for (let pi = 0; pi < nP; pi++) { iwP[pi] = Math.log(1 + N / (1 + dfP[pi])); sumIwP += iwP[pi]; }

  // ---- 作品级主题质量：同一问题在某部作品里被讨论得越多，越可能是用户想读的那本 ----
  const massByWork = new Map();
  for (const hit of matchedUnits) {
    let strong = 0;
    for (const h of hit.c.values()) if (h.w >= 0.6) strong++;
    if (strong) massByWork.set(units[hit.i].work, (massByWork.get(units[hit.i].work) || 0) + strong);
  }
  let maxMass = 1;
  for (const v of massByWork.values()) if (v > maxMass) maxMass = v;

  // ---- 拒答前置：库里完全没有的术语 ----
  const missingC = [];
  for (let gi = 0; gi < nC; gi++) if (!anyC[gi]) missingC.push(cGroups[gi].zh);
  const missingP = [];
  for (let pi = 0; pi < nP; pi++) if (!anyP[pi]) missingP.push(pGroups[pi].zh);

  if (missingC.length) {
    const list = missingC.map((x) => `『${x}』`).join('、');
    return finish(false, [], `库里没有${list}的讨论（全库 ${units.length} 个 unit 均未出现${missingC.length > 1 ? '这些词' : '该词'}），未定位。建议换用库里已有的术语，或让数据工程师补相关 unit。`);
  }
  if (missingP.length) {
    const list = missingP.map((x) => `『${x}』`).join('、');
    return finish(false, [], `库里没有关于${list}的讨论（性质词在全库 ${units.length} 个 unit 中均未出现），无法回答这个判断性问题，未定位。`);
  }


  // ---- 打分 ----
  const W = CFG.weights;
  // 用「原问题去掉标点」而不是 mask 后的残句：mask 会把术语本身也挖掉，
  // 残句只剩「怎 分类？」，节标题重合信号就失效了。
  const qClean = normalizeText(intentRaw.question || '').replace(/[\s，。？！、；：,.?!;:'"“”‘’（）()]/g, '');
  const lcsCache = new Map();
  const titleOverlap = (title) => {
    if (!title) return 0;
    if (lcsCache.has(title)) return lcsCache.get(title);
    const n = Math.min(qClean.length, title.length);
    let best = 0;
    for (let i = 0; i < qClean.length; i++) {
      for (let j = 0; j < title.length; j++) {
        let k = 0;
        while (i + k < qClean.length && j + k < title.length && qClean[i + k] === title[j + k]) k++;
        if (k > best) best = k;
      }
    }
    const v = Math.max(0, Math.min(4, best - 5));
    lcsCache.set(title, v);
    return v;
  };
  const asksWhen = /何时|什么时候|什么条件|在什么情况|\bwhen\b/i.test(intentRaw.question || '');
  const HYP_RE = /(?:^|[。；\n])\s*(?:设|假设|假定|若|如果|假如)/;
  const classify = (intentRaw.markers || []).some((m) => /分类|归类/.test(m)) ||
    /(?:怎么|如何|怎样)分类|分类/.test(intentRaw.question || '');
  const cands = [];
  for (const hit of matchedUnits) {
    const u = units[hit.i];
    const metaI = meta[hit.i];
    if (metaI.noReturn) continue;
    if (kindFilter && u.kind !== kindFilter) continue;
    if (workFilter && u.work !== workFilter) continue;

    const secSet = secHas.get(sectionKey(u.work, sectionNumOf(u))) || null;
    // 陈述里引用了编号公式（如「由 (30) 定义的函子」）时，本节正文里出现的概念
    // 是「本定理直接引用的定义」，比普通同节正文强一档。
    // 只认「由 (30) 定义的函子 / 式 (30) / 形如 (30)」这类**明确的公式引用**；
    // 一条长定义里出现任意括号数字（「(见 [173])」之类）不算。
    // 只有**有编号的陈述**才谈得上「引用式 (30)」；正文段落里出现括号数字是排版噪声，
    // 不能让它把整个小节的概念都升成满权（否则「谱序列」会被抬成主题）。
    const eqRef = !!u.number && REF_EQ_RE.test(u.statement || '');
    const proof = proofUnitOf(kb, u);
    const proofStmt = proof ? meta[kb._pos.get(proof.uid)].stmt : '';

    let sumC = 0;
    const cHits = [];
    for (let gi = 0; gi < nC; gi++) {
      let w = hit.c.has(gi) ? hit.c.get(gi).w : 0;
      let field = hit.c.has(gi) ? hit.c.get(gi).field : null;
      if (!w && secSet && secSet.has(gi) && !isUnk(gi)) {
        // 先看「本节正文紧跟在编号陈述之后」的提及：那是这条陈述的说明段
        let liftW = 0;
        if (u.number) {
          const sk0 = sectionKey(u.work, sectionNumOf(u));
          const mm = secMentions.get(sk0);
          const arr = mm && mm.get(gi);
          if (arr) {
            const p0 = kb._pos.get(u.uid);
            const nx = nextStmtPos(kb, sk0, p0);
            // 只有当提及出现在那一段的开头（主题位置）时，才算「这一条的说明」；
            // 段中顺带一提（比如霍奇分解的注记里提到谱序列）不提升。
            const topic = (q) => String((kb._idx[q] && kb._idx[q].stmt) || '').slice(0, 30);
            for (const f of cGroups[gi].forms) {
              if (f.length < 2) continue;
              let done = false;
              for (const q of arr) {
                if (q <= p0 || q >= nx || q - p0 > 4) continue;
                if (topic(q).includes(f)) { liftW = FIELD_W.contextLift; done = true; break; }
              }
              if (done) break;
            }
            if (!liftW) {
              for (const q of arr) {
                if (q <= p0 || q - p0 > 2 || q >= nx) continue;
                if (topic(q).includes(cGroups[gi].zh)) { liftW = FIELD_W.contextLift - 0.05; break; }
              }
            }
          }
        }
        w = liftW || (eqRef ? FIELD_W.refEquation : FIELD_W.sectionBody);
        field = liftW ? 'contextLift' : (eqRef ? 'refEquation' : 'sectionBody');
      }
      if (!w && proofStmt) {
        for (const f of cGroups[gi].forms) {
          if (proofStmt.includes(f)) { w = FIELD_W.proof; field = 'proof'; break; }
        }
      }
      sumC += w * iwC[gi];
      if (field && w > 0) cHits.push({ gi, zh: cGroups[gi].zh, field, w });
    }
    const conceptCov = sumIwC > 0 ? Math.min(1, sumC / sumIwC) : 0;

    let sumP = 0;
    const pHits = [];
    for (let pi = 0; pi < nP; pi++) {
      let w = hit.p.has(pi) ? hit.p.get(pi).w : 0;
      let field = hit.p.has(pi) ? hit.p.get(pi).field : null;
      if (!w && proofStmt) {
        for (const f of pGroups[pi].forms) {
          if (proofStmt.includes(f)) { w = FIELD_W.proof; field = 'proof'; break; }
        }
      }
      sumP += w * iwP[pi];
      if (field && w > 0) pHits.push({ zh: pGroups[pi].zh, field, w });
    }
    const propCov = sumIwP > 0 ? Math.min(1, sumP / sumIwP) : 0;

    const type = typeScore(intentRaw.question_type, u.kind);
    const struct = structScore(u);

    let prox = 0.5;
    if (nP) {
      const cPos = [...hit.c.values()].map((x) => x.pos).filter((p) => p >= 0);
      const pPos = [...hit.p.values()].map((x) => x.pos).filter((p) => p >= 0);
      if (!cPos.length || !pPos.length) prox = 0;
      else {
        let d = Infinity;
        for (const a of cPos) for (const b of pPos) d = Math.min(d, Math.abs(a - b));
        prox = 1 / (1 + d / 40);
      }
    } else {
      prox = 0.5;
    }

    let score = W.concept * conceptCov + W.property * propCov + W.type * type + W.struct * struct + W.prox * prox;
    if (intentRaw.work && u.work === intentRaw.work) score *= CFG.workBoost;
    if (secSet && secSet.size >= Math.max(2, Math.ceil(nC * 0.5))) score *= CFG.sectionBoost;
    score *= 1 + CFG.workMassBonus * ((massByWork.get(u.work) || 0) / maxMass);
    if (classify && /存在[\s\S]{0,160}?唯一/.test(u.statement || '')) score *= 1.06;
    // 问「什么时候 / when」时，带显式前提（设/假设/若…）的定理才是「条件」的答案；
    // 无条件的 ∀ 式陈述（「每个…都…」）答的是「是不是」，不是「什么时候」。
    if (asksWhen && HYP_RE.test((u.statement || '').slice(0, 80))) score *= 1.07;
    // 陈述正文引用了定义该概念的编号公式（如定理 3.2.1 的「由 (30) 定义的函子」）：
    // 这是「定义级」使用，比只在节标题/关键词里出现更强一档。
    if (eqRef && cHits.some((h) => h.field === 'refEquation')) score *= 1.04;
    // 问题里的名词短语与节标题逐字重合（≥6 字）→ 本节就是答案所在
    const ov = titleOverlap(u.section && u.section.title);
    if (ov) score *= 1 + 0.025 * ov;
    if (isBackMatter(u)) score *= CFG.backMatterPenalty; // 附录/译注/校勘：可检索但不该压过正文

    const dedupeKey = u.number
      ? `${u.work}|${sectionNumOf(u)}|${u.number}`
      : u.uid;

    // 前置/附录里的编号陈述（如 SY08-01 译注前的定理 0.1）不算「正文讲过」
    if (u.number && u.kind !== 'proof' && !isBackMatter(u)) {
      for (const h of cHits) if (h.w >= 0.5) numCov[h.gi] = 1;
    }
    cands.push({ u, score, conceptCov, propCov, cHits, pHits, dedupeKey, covC: cHits.length });
  }


  if (!cands.length) {
    return finish(false, [], '库里没有匹配这条问题的知识单元（可能被 kind/作品过滤掉了），未定位。');
  }

  // ---- 去重 + 稳定排序 ----
  // 有编号陈述命中时，正文段落（text）不作为落点：读者要的是「定理/定义在哪一节」，
  // 不是「这句话在哪段」。段落仍然参与本节聚合与 needs。
  let bestNum = 0;
  let bestText = 0;
  for (const c of cands) {
    if (c.u.kind === 'text') bestText = Math.max(bestText, c.score);
    else if (c.u.number) bestNum = Math.max(bestNum, c.score);
  }
  const dropText = bestNum > 0 && bestNum >= bestText * 0.9;
  const droppedTexts = dropText ? cands.filter((c) => c.u.kind === 'text').sort((a, b) => b.score - a.score || (a.u.uid < b.u.uid ? -1 : 1)) : [];
  const pool = dropText ? cands.filter((c) => c.u.kind !== 'text') : cands;
  const byKey = new Map();
  for (const c of pool) {
    const prev = byKey.get(c.dedupeKey);
    if (!prev || c.score > prev.score || (c.score === prev.score && c.u.uid < prev.u.uid)) byKey.set(c.dedupeKey, c);
  }
  const ranked = [...byKey.values()].sort((a, b) => b.score - a.score || (a.u.uid < b.u.uid ? -1 : 1));

  // ---- 名字 → 编号定理：直接给出用户点名的那条定理 ----
  // 「Orlov 爆破定理」的定理正文里没有「Orlov」二字（名字只出现在译注/旁注里），
  // 词面打分永远排不上来；既然已经解析出「名字=定理 2.2.8」，就把它作为首选落点。
  if (nameTargets.size && wantsTheorem) {
    const tops = [];
    for (const [uid, info] of nameTargets) {
      const u = kb._byUid.get(uid);
      if (!u) continue;
      if (workFilter && u.work !== workFilter) continue;
      if (kindFilter && u.kind !== kindFilter) continue;
      const exist = ranked.find((c) => c.u.uid === uid);
      if (exist) {
        if (info.primary) { exist.score = Math.max(exist.score, 0.9); exist.nameHit = info.label; }
        continue;
      }
      if (!info.primary || !u.number) continue;
      const cand = {
        u, score: 0.9, conceptCov: 0, propCov: 0, cHits: [], pHits: [],
        dedupeKey: u.number ? `${u.work}|${sectionNumOf(u)}|${u.number}` : u.uid,
        nameHit: info.label,
      };
      cands.push(cand);
      tops.push(cand);
    }
    if (tops.length) {
      ranked.push(...tops);
      ranked.sort((a, b) => b.score - a.score || (a.u.uid < b.u.uid ? -1 : 1));
    }
  }

  // ---- 「顺带提到」不算讲过：----
  // 读者问「凝聚层的导出范畴的谱序列怎么构造」，库里只有别处的谱序列定理、
  // 或本节正文里顺带一句「一个谱序列控制住…」，这时给一条定理就是硬凑。
  // 判据：**会真正成为落点的那个编号陈述**（正文段落不算）必须在 ≥0.5 的字段上
  // 覆盖到每一个概念（陈述句/标题/关键词/式引用），只在「本节正文 0.35」或
  // 「证明正文 0.35」里出现过的不算。
  const citeCand = ranked.find((c) => c.u.number) || ranked[0];
  if (citeCand && !citeCand.nameHit) {
    const weakBest = [];
    const stemOf = (zh) => String(zh).replace(/(?:函子|定理|范畴|模|层|群|环|簇|序列|空间|概形|代数|变换|对象)$/, '');
    const stmtLow = String(citeCand.u.statement || '').toLowerCase();
    for (let gi = 0; gi < nC; gi++) {
      const h = citeCand.cHits.find((x) => x.gi === gi);
      if (h && h.w >= 0.5) continue;
      // 复合术语允许「词干」命中：可逆模 → 陈述里的「可逆 $\cO_X$-模」
      const stem = stemOf(cGroups[gi].zh);
      if (stem.length >= 2 && stem !== cGroups[gi].zh && stmtLow.includes(stem.toLowerCase())) continue;
      weakBest.push(cGroups[gi].zh);
    }
    if (weakBest.length) {
      const list = weakBest.map((x) => `『${x}』`).join('、');
      return finish(false, [], `未定位：库里没有把${list}和问题其余概念放在一起讲的编号陈述（只在证明、旁注或本节正文里顺带提到），` +
        `不构成可引用的落点。需要补的是与${list}相关的定理/定义/构造。`);
    }
  }

  if (opts.debug) {
    DEBUG_RANK = ranked.slice(0, 20).map((c, i) => ({
      rank: i + 1,
      uid: c.u.uid,
      score: Math.round(c.score * 10000) / 10000,
      conceptCov: Math.round(c.conceptCov * 1000) / 1000,
      propCov: Math.round(c.propCov * 1000) / 1000,
      cHits: c.cHits,
      pHits: c.pHits,
      type: intentRaw.question_type,
    }));
  }

  const best = ranked[0];
  if (best.score < CFG.threshold) {
    const note = `未定位：最高相关度 ${best.score.toFixed(2)}，低于阈值 ${CFG.threshold}。` +
      `库里没有把${summarizeTerms(intentRaw)}放在一起讲的单元。` +
      `最接近的是 ${citeUnit(best.u)}（低置信，仅供参考）。` +
      (intentRaw.unknown.length ? `需要补的词：${intentRaw.unknown.map((x) => `『${x}』`).join('、')}。` : '');
    const low = best.score >= 0.3 ? [makeLocator(kb, best, intentRaw, lex(kb), 'low')] : [];
    return finish(false, low, note);
  }

  // ---- 成形：同节最多 sectionCap 条（避免同一节的推论刷屏，保证 3–5 个不同落点）----
  let picked = pickDiverse(ranked, limit, CFG.sectionCap);
  let ambiguous = null;
  const window = ranked.filter((c) => best.score - c.score < CFG.ambiguity.scoreWindow).slice(0, 10);
  const worksSet = new Set(window.map((c) => c.u.work));
  if (worksSet.size >= CFG.ambiguity.minWorks) {
    const byWork = new Map();
    for (const c of byWorkSorted(ranked)) {
      if (!byWork.has(c.u.work)) byWork.set(c.u.work, c);
    }
    const groups = [...byWork.values()].sort((a, b) => b.score - a.score || (a.u.work < b.u.work ? -1 : 1));
    picked = groups.slice(0, Math.min(CFG.ambiguity.maxGroups, Math.max(1, limit)));
    ambiguous = {
      works: worksSet.size,
      others: Math.max(0, byWork.size - picked.length),
      lo: picked[picked.length - 1].score,
      hi: picked[0].score,
    };
  }

  // 定理旁边补一条同节的正文解释（最多 1 条/节）：作者常把「所以每个等价由积上对象表示」
  // 这类点睛的话放在定理后的段落里，只给定理会丢掉它。
  if (!ambiguous && droppedTexts.length) {
    const enriched = [];
    for (const host of picked) {
      enriched.push(host);
      if (enriched.length >= limit) break;
      const secNum = host.u.section && host.u.section.num;
      if (!host.u.number || !secNum) continue;
      // 选「点睛段落」：同节、分数够、且反复点出问题里的性质词（「每个等价…每个等价…」），
      // 同分取分数高者。只按分数会选到铺垫段，把真正的结论句漏掉。
      let note = null;
      let noteScore = -1;
      let noteDensity = -1;
      for (const t of droppedTexts) {
        if (t.u.work !== host.u.work || !t.u.section || t.u.section.num !== secNum) continue;
        if (t.score < host.score * 0.55 || enriched.includes(t)) continue;
        // 章末/节末回顾（\chapterreview{...}）不是对这条定理的解释，别插进来。
        if (/^\\(chapter|section|part)review/.test(String((t.u.statement || t.u.text || '').trim()))) continue;
        const hay = meta[kb._pos.get(t.u.uid)] ? meta[kb._pos.get(t.u.uid)].stmt : '';
        let density = 0;
        for (let pi = 0; pi < nP; pi++) {
          for (const f of pGroups[pi].forms) {
            let idx = hay.indexOf(f);
            while (idx !== -1) { density++; idx = hay.indexOf(f, idx + f.length); }
          }
        }
        // 按长度归一：点睛句短而密（「每个等价…每个等价…」），
        // 铺垫段和章末回顾虽然也提这些词，但长度一长密度就掉下去了。
        const dens = density / Math.max(20, hay.length);
        if (dens > noteDensity || (dens === noteDensity && t.score > noteScore)) {
          note = t; noteScore = t.score; noteDensity = dens;
        }
      }
      if (note) {
        enriched.push(note);
        note._asNote = true;
      }
    }
    picked = enriched.slice(0, limit);
  }

  const lexc = lex(kb);
  const locators = picked.map((c) => makeLocator(kb, c, intentRaw, lexc, confidenceOf(c.score)));
  const top = picked[0];
  const parts = [`已定位：${citeUnit(top.u)}`];
  parts.push(`概念覆盖 ${top.cHits.length}/${nC}${nP ? `、困惑点 ${top.pHits.length}/${nP}` : ''}`);
  const needCount = locators.reduce((n, l) => n + l.needs.length, 0);
  if (needCount) parts.push(`缺预备 ${needCount} 条（见 needs）`);
  if (ambiguous) {
    parts.push(`候选跨 ${ambiguous.works} 部作品且分数接近（${ambiguous.lo.toFixed(2)}–${ambiguous.hi.toFixed(2)}），已按作品各给最接近的一条；其余 ${ambiguous.others} 部未展开`);
  }
  return finish(true, locators, parts.join('；') + '。');
}

/** 附录/译注/校勘（section 号以字母开头或为空）——可检索，但定位时降权 */
function isBackMatter(u) {
  const num = (u.section && u.section.num) || '';
  if (!num) return true;
  return /^[A-Za-z]/.test(num);
}

function lex(kb) {
  return lexiconFor(kb.terms);
}

/** 每个 section 最多 cap 条，其余按分数顺延到下一条不同 section */
function pickDiverse(ranked, limit, cap = 1) {
  const out = [];
  const used = new Map();
  const c = Math.max(1, cap | 0);
  for (const cand of ranked) {
    if (out.length >= limit) break;
    const sk = sectionKey(cand.u.work, sectionNumOf(cand.u));
    const n = used.get(sk) || 0;
    if (n >= c) continue;
    used.set(sk, n + 1);
    out.push(cand);
  }
  return out;
}

/** 跨作品分组时按 (score, work) 排序，保证同一批候选每次分组顺序一致 */
function byWorkSorted(list) {
  return list.slice().sort((a, b) => b.score - a.score || (a.u.work < b.u.work ? -1 : 1));
}

function summarizeTerms(intentRaw) {
  const all = [...intentRaw.concepts, ...intentRaw.properties, ...intentRaw.unknown];
  return all.length ? all.map((x) => `『${x}』`).join('') : '这个问题';
}

function makeLocator(kb, cand, intentRaw, lexc, confidence) {
  const u = cand.u;
  const aliases = [];
  for (const g of [...intentRaw.groups.concepts, ...intentRaw.groups.properties]) {
    const diff = g.surfaces.find((s) => s !== g.zh);
    if (diff) aliases.push({ from: diff, to: g.zh });
  }
  let why = composeWhy({
    concepts: cand.cHits.slice().sort((a, b) => b.w - a.w || (a.zh < b.zh ? -1 : 1)).slice(0, 5).map((h) => ({ zh: h.zh, field: h.field })),
    properties: cand.pHits.slice().sort((a, b) => b.w - a.w || (a.zh < b.zh ? -1 : 1)).slice(0, 4).map((h) => ({ zh: h.zh, field: h.field })),
    structural: sectionReason(kb, u),
    aliases,
    unit: u,
  });
  if (cand.nameHit) why = `名字命中：问题里的『${cand.nameHit}』在库中对应本条${why ? '；' + why : ''}`;
  const needs = buildNeeds(kb, u, intentRaw);
  return {
    cite: citeUnit(u),
    uid: u.uid,
    work: u.work,
    work_title: u.work_title,
    section: sectionNumOf(u),
    section_title: (u.section && u.section.title) || '',
    kind: u.kind,
    number: u.number || null,
    page: u.page || { start: null, end: null },
    excerpt: excerpt(u),
    why,
    needs,
    confidence,
  };
}

// ---------------------------------------------------------------------------
// 调试：把意图与打分摊开（测试用）
// ---------------------------------------------------------------------------
export function explain(kb, opts = {}) {
  const intentRaw = analyze(String(opts.question || ''), { works: kb.works, terms: kb.terms });
  return { intent: intentRaw, lex: lex(kb) };
}

export { CFG as CONFIG };
