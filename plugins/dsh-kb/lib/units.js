// lib/units.js
// 知识库加载与知识坐标查询：纯 ESM、零依赖、同步接口。
//
// 对外契约（C 只依赖这四个，不得改名）：
//   loadKb(dir) -> kb
//   getUnit(kb, {uid} | {work, number} | {work, section}) -> unit | null
//   outline(kb, work, {depth = 2, numbersOnly = false}) -> { work, title, tree }
//   neighbors(kb, uid, dir = 'all') -> { uses, usedBy, proof, prev, next }
//
// 目录布局兼容三种（A 的产物落地后自动切换，无需改调用方）：
//   1) dir/units.jsonl(.gz)            —— out/kb/ 或随包数据（.gz 为 v1.1 起的压缩发布形态）
//   2) dir/kb/units.jsonl(.gz)         —— out/
//   3) dir/*.units.jsonl               —— 当前 out/ 的单作品试跑产物
// 也接受直接传一个 .units.jsonl 或 .units.jsonl.gz 文件路径。
// works.json / sections.json / terms.json 在同目录、上级、上级/kb 里自动探测；
// 找不到就从 units 反推，不报错。

import { readFileSync, readdirSync, existsSync, statSync } from 'node:fs';
import { gunzipSync } from 'node:zlib';
import { resolve, dirname, join, basename } from 'node:path';
import { normalizeText } from './intent.js';

const CACHE = new Map();

const META_NAMES = ['works.json', 'sections.json', 'terms.json', 'build_report.json'];

// ---------------------------------------------------------------------------
// 文件探测
// ---------------------------------------------------------------------------
function isFile(p) {
  try { return statSync(p).isFile(); } catch { return false; }
}
function isDir(p) {
  try { return statSync(p).isDirectory(); } catch { return false; }
}

function resolveLayout(p) {
  const abs = resolve(p);
  if (isFile(abs)) return { unitsFiles: [abs], base: dirname(abs), kind: 'file' };
  if (!isDir(abs)) {
    throw new Error(`loadKb: 路径不存在：${abs}`);
  }
  for (const cand of [
    join(abs, 'units.jsonl'), join(abs, 'units.jsonl.gz'),
    join(abs, 'kb', 'units.jsonl'), join(abs, 'kb', 'units.jsonl.gz'),
  ]) {
    if (isFile(cand)) return { unitsFiles: [cand], base: dirname(cand), kind: 'units.jsonl' };
  }
  const files = readdirSync(abs)
    .filter((f) => f.endsWith('.units.jsonl') || f.endsWith('.units.jsonl.gz'))
    .sort()
    .map((f) => join(abs, f));
  if (files.length) return { unitsFiles: files, base: abs, kind: 'per-work' };
  throw new Error(
    `loadKb: ${abs} 下既没有 units.jsonl(.gz) / kb/units.jsonl(.gz)，也没有 *.units.jsonl；` +
    `（A 的全库产物尚未落地时请传 out/）`
  );
}

function findMeta(base) {
  const dirs = [];
  const push = (d) => { if (d && !dirs.includes(d) && isDir(d)) dirs.push(d); };
  push(base);
  push(join(base, 'kb'));
  push(dirname(base));
  push(join(dirname(base), 'kb'));
  const found = {};
  for (const name of META_NAMES) {
    for (const d of dirs) {
      const f = join(d, name);
      if (isFile(f)) { found[name] = f; break; }
    }
  }
  return found;
}

function readJsonSafe(file) {
  try { return JSON.parse(readFileSync(file, 'utf8')); } catch { return undefined; }
}

// ---------------------------------------------------------------------------
// 索引构建
// ---------------------------------------------------------------------------
const STMT_CAP = 1600;

function emptyWork(work) {
  return { work, title: '', aliases: [], units: 0, numbered: 0, paged: 0, structure_source: '' };
}

function sectionKey(work, num) {
  return `${work}|${num == null ? '' : num}`;
}

function makeSection(work, u) {
  const num = (u.section && u.section.num) || '';
  return {
    work,
    num,
    title: (u.section && u.section.title) || '',
    level: typeof u.level === 'number' ? u.level : num ? num.split('.').length - 1 : 0,
    page: { start: u.page ? u.page.start : null, end: u.page ? u.page.end : null },
    units: 0,
    firstSeq: Infinity,
    path: (u.section && u.section.path) || [],
  };
}

function isTermlist(text) {
  return text.includes('\\termitem') || text.includes('\\begin{termlist}');
}


// ---------------------------------------------------------------------------
// 别名与「名字 → 编号定理」索引
// 两个都只在 loadKb 时线性扫一遍，产物挂在 kb 上（下划线开头，属内部实现）。
// ---------------------------------------------------------------------------

/** 英文归一：小写、各种连字符统一成 '-'、压空白。 */
function normEn(s) {
  return String(s || '').toLowerCase().replace(/[\u2010-\u2015\u2212]/g, '-').replace(/\s+/g, ' ').trim();
}

// 「中山函子」→「中山」：括号里的英文多半指整个词条，但问句里常只说名字（Nakayama 函子）。
const ZH_SUFFIX = /(?:函子|定理|范畴|理论|空间|概形|代数|构造|对偶|变换|对象|序列|谱序列|层|群|簇|环|模|簇)$/;
// 括号对的左半常常把动词/连词一起吃进来（「称…为中山函子（Nakayama functor）」→「为中山」）
const ZH_HEAD_JUNK = /^(?:所谓|叫做|称作|称之?为|则为|即为|记为|称为|记|就是|是|为|的|和|与|及|或|使|让|把|将|对|在|由)+/;
const ZH_GENERIC = new Set(['定理', '定义', '命题', '引理', '推论', '注', '注记', '例', '例子', '证明', '函子', '范畴', '空间', '概形', '群', '环', '模', '层', '序列', '对象', '构造', '方法', '理论', '公式', '等式', '同构', '映射']);
function cleanZh(zh) {
  let z = String(zh || '').replace(ZH_HEAD_JUNK, '');
  if (z.length > 10) z = z.slice(-10);
  return z;
}
function zhStem(zh) {
  const stem = String(zh).replace(ZH_SUFFIX, '');
  return stem.length >= 2 ? stem : String(zh);
}

/**
 * 从「中文（English）」/「English（中文）」括号对里挖别名。
 * 正文里定义术语时几乎都会带这个括号（如「称…为中山函子（Nakayama functor）」），
 * 这是零成本、不依赖 terms.json 的跨语言桥。
 */
function mineAliases(units) {
  const en2zh = new Map(); // 英文（含名字头词）→ 中文
  const zh2en = new Map(); // 中文 → 英文
  const add = (en, rawZh) => {
    const e = normEn(en);
    const zh = cleanZh(rawZh);
    if (!e || e.length < 3 || e.length > 48) return;
    if (!zh || zh.length < 2 || ZH_GENERIC.has(zh)) return;
    // 首字母大写的是专名（Nakayama / Serre），小写的是普通术语（derived category）。
    // 只有专名才允许在查询里当成「音译名」保护起来，否则「导出」「积分」这类
    // 词干会污染未知概念。
    const proper = /^[A-Z]/.test(String(en).trim());
    if (!en2zh.has(e)) en2zh.set(e, { zh, proper });
    const head = e.split(/[\s-]+/)[0];
    if (head.length >= 3 && !en2zh.has(head)) en2zh.set(head, { zh: zhStem(zh), proper });
    if (!zh2en.has(zh)) zh2en.set(zh, e);
  };
  const PAIR = /([\u4e00-\u9fff]{2,10})\s*[（(]\s*([A-Za-z][A-Za-z0-9'’\-\u2013 ]{1,40}?)\s*[)）]/g;
  const PAIR_REV = /([A-Za-z][A-Za-z0-9'’\-\u2013 ]{2,40}?)\s*[（(]\s*([\u4e00-\u9fff]{2,10})\s*[)）]/g;
  for (const u of units) {
    const t = u.text || '';
    if (t.length > 6000) continue;
    if (t.indexOf('（') < 0 && t.indexOf('(') < 0) continue;
    const s2 = t.length > 1500 ? t.slice(0, 1500) : t;
    let m;
    PAIR.lastIndex = 0;
    while ((m = PAIR.exec(s2))) add(m[2], m[1]);
    PAIR_REV.lastIndex = 0;
    while ((m = PAIR_REV.exec(s2))) add(m[1], m[2]);
  }
  return { en2zh, zh2en };
}

// 不该当成「人名/定理名」的拉丁词（数学记号与常见缩写）
const NAME_STOP = new Set([
  'ext', 'tor', 'hom', 'spec', 'proj', 'coh', 'mod', 'db', 'sh', 'op', 'id', 'deg', 'dim',
  'the', 'and', 'of', 'for', 'with', 'when', 'is', 'are', 'if', 'then', 'let', 'proof',
  'serre', // 单独处理：Serre 既是人名也是词缀，保留在索引里但不在别名里乱扩
]);

/**
 * 扫正文里的「定理 2.2.8 就是通常所说的 Orlov 爆破定理」「原文定理 2.1.3」
 * 「Bondal-Orlov reconstruction theorem」这类句子，建「作品|名字 → uid」表。
 * 只扫含「定理」且长度可控的单元，全库线性一遍 ~150ms。
 */
function buildNameIndex(units, numUid) {
  const idx = new Map(); // 'work|name' -> Set(uid)
  const NUM = /(?:原文)?定理\s*([0-9]+(?:\.[0-9]+)+)/g;
  const NAME = /([A-Z][A-Za-z'’]{2,}(?:\s*[–\-]\s*[A-Z][A-Za-z'’]{2,})?)/g;
  const add = (work, name, uid, dist, snip) => {
    const n = normEn(name);
    if (!n || n.length < 3) return;
    const key = `${work}|${n}`;
    let rec = idx.get(key);
    if (!rec) idx.set(key, (rec = []));
    if (!rec.some((x) => x.uid === uid)) rec.push({ uid, dist, snip });
  };
  for (const u of units) {
    const t = u.text || '';
    if (t.length > 4000 || t.indexOf('定理') < 0) continue;
    const s2 = t.length > 1600 ? t.slice(0, 1600) : t;
    const nums = [];
    NUM.lastIndex = 0;
    let m;
    while ((m = NUM.exec(s2))) nums.push({ num: m[1], at: m.index });
    if (!nums.length) continue;
    const names = [];
    NAME.lastIndex = 0;
    while ((m = NAME.exec(s2))) {
      const nm = m[1];
      if (NAME_STOP.has(nm.toLowerCase())) continue;
      if (/\$|\\/.test(s2.slice(Math.max(0, m.index - 1), m.index))) continue; // 数学模式里的字母
      names.push({ name: nm, at: m.index });
    }
    if (!names.length) continue;
    // 精确配对：编号与名字在 ±80 字内，或整段只有一个编号和一个名字
    const pairs = [];
    for (const n of nums) {
      const near = names.filter((x) => Math.abs(x.at - n.at) <= 80);
      if (near.length) { for (const x of near) pairs.push([n.num, x.name, Math.abs(x.at - n.at), n.at]); continue; }
      if (nums.length === 1 && names.length === 1) pairs.push([n.num, names[0].name, 999, n.at]);
    }
    for (const [num, nm, dist, at] of pairs) {
      const uid = numUid.get(`${u.work}|${num}`);
      if (!uid) continue;
      const snip = s2.slice(Math.max(0, at - 60), Math.min(s2.length, at + 80));
      add(u.work, nm, uid, dist, snip);
    }
  }
  const out = new Map();
  for (const [k, rec] of idx) {
    rec.sort((a, b) => a.dist - b.dist || (a.uid < b.uid ? -1 : 1));
    out.set(k, rec);
  }
  return out;
}

function buildKb(absInput) {
  const t0 = Date.now();
  const layout = resolveLayout(absInput);
  const metaFiles = findMeta(layout.base);

  const raw = [];
  const parseErrors = [];
  let dupUid = 0;
  let seq = 0;
  for (const file of layout.unitsFiles) {
    const buf = readFileSync(file);
    const txt = (file.endsWith('.gz') ? gunzipSync(buf) : buf).toString('utf8');
    for (const line of txt.split('\n')) {
      if (!line.trim()) continue;
      let u;
      try { u = JSON.parse(line); } catch {
        if (parseErrors.length < 5) parseErrors.push(`${basename(file)}:${seq}`);
        seq++;
        continue;
      }
      raw.push({ u, seq: seq++ });
    }
  }

  // work 分组稳定排序：同一部作品保持文件内文档序
  raw.sort((a, b) => (a.u.work < b.u.work ? -1 : a.u.work > b.u.work ? 1 : a.seq - b.seq));

  const units = [];
  const byUid = new Map();
  const byWork = new Map();
  const bySection = new Map();
  const idx = [];
  const kinds = Object.create(null);
  const refByTarget = new Map();
  const posOf = new Map();

  for (const { u } of raw) {
    if (!u || typeof u.uid !== 'string' || !u.uid) continue;
    if (byUid.has(u.uid)) { dupUid++; continue; }
    const pos = units.length;
    units.push(u);
    byUid.set(u.uid, u);
    posOf.set(u.uid, pos);

    const work = String(u.work || '');
    let w = byWork.get(work);
    if (!w) { w = emptyWork(work); byWork.set(work, w); }
    if (!w.title && u.work_title) w.title = u.work_title;
    if (!w.structure_source && u.structure_source) w.structure_source = u.structure_source;
    w.units++;
    if (u.number) w.numbered++;
    if (u.page && u.page.start != null) w.paged++;

    const kind = String(u.kind || 'text');
    kinds[kind] = (kinds[kind] || 0) + 1;

    const sk = sectionKey(work, (u.section && u.section.num) || '');
    let sec = bySection.get(sk);
    if (!sec) { sec = makeSection(work, u); bySection.set(sk, sec); }
    sec.units++;
    if (!sec.title && u.section && u.section.title) sec.title = u.section.title;
    if (u.page && u.page.start != null) {
      if (sec.page.start == null || u.page.start < sec.page.start) sec.page.start = u.page.start;
      const end = u.page.end == null ? u.page.start : u.page.end;
      if (sec.page.end == null || end > sec.page.end) sec.page.end = end;
    }
    if (pos < sec.firstSeq) sec.firstSeq = pos;

    for (const r of u.refs || []) {
      if (!r || !r.target) continue;
      let arr = refByTarget.get(r.target);
      if (!arr) { arr = []; refByTarget.set(r.target, arr); }
      if (!arr.includes(u.uid)) arr.push(u.uid);
    }

    const text = String(u.text || '');
    const stmtSrc = String(u.statement || u.text || '');
    idx.push({
      stmt: normalizeText(stmtSrc).slice(0, STMT_CAP),
      name: normalizeText(u.name || ''),
      sec: normalizeText((u.section && u.section.title) || ''),
      chap: normalizeText((u.chapter && u.chapter.title) || ''),
      work: normalizeText(u.work_title || ''),
      kw: normalizeText((u.keywords || []).map((k) => `${k.zh || ''} ${k.en || ''}`).join(' ')),
      term: isTermlist(text),
      noReturn: kind === 'proof' || isTermlist(text) || !stmtSrc.trim(),
    });
  }

  // 作品表：优先 works.json，缺失则由 units 反推
  const worksFile = metaFiles['works.json'] ? readJsonSafe(metaFiles['works.json']) : undefined;
  const works = [];
  const seenWork = new Set();
  if (Array.isArray(worksFile)) {
    for (const w of worksFile) {
      if (!w || !w.work || seenWork.has(w.work)) continue;
      const seeded = byWork.get(w.work) || emptyWork(w.work);
      const item = {
        work: w.work,
        title: w.title || seeded.title || '',
        aliases: Array.isArray(w.aliases) ? w.aliases.slice() : [],
        units: seeded.units,
        numbered: seeded.numbered,
        paged: seeded.paged,
        structure_source: w.structure_source || seeded.structure_source || '',
      };
      works.push(item);
      seenWork.add(w.work);
    }
  }
  for (const w of byWork.values()) {
    if (!seenWork.has(w.work)) works.push(w);
  }
  works.sort((a, b) => (a.work < b.work ? -1 : 1));

  // 章节目录：由 section unit 反推（A 的 sections.json 若在，作为标题/页的补丁）
  const sectionsByWork = new Map();
  for (const sec of bySection.values()) {
    if (!sectionsByWork.has(sec.work)) sectionsByWork.set(sec.work, []);
    sectionsByWork.get(sec.work).push(sec);
  }
  for (const arr of sectionsByWork.values()) {
    arr.sort((a, b) => compareNum(a.num, b.num) || (a.title < b.title ? -1 : 1));
  }

  // terms.json -> 术语表（A 的产物，可能还没有）
  const termsFile = metaFiles['terms.json'] ? readJsonSafe(metaFiles['terms.json']) : undefined;
  const terms = [];
  if (Array.isArray(termsFile)) {
    const seen = new Set();
    for (const t of termsFile) {
      if (!t || !t.zh || seen.has(t.zh)) continue;
      seen.add(t.zh);
      terms.push({
        zh: String(t.zh),
        en: Array.isArray(t.en) ? t.en.map(String) : t.en ? [String(t.en)] : [],
        aliases: Array.isArray(t.aliases) ? t.aliases.map(String) : [],
        pkg: t.pkg || undefined,
      });
    }
    terms.sort((a, b) => (a.zh < b.zh ? -1 : 1));
  }

  // 「名字 → 编号定理」/ 括号别名 / 节内编号陈述位置：冷加载时各扫一遍
  const numUid = new Map(); // 'work|number' -> uid
  for (const u of units) {
    if (!u.number) continue;
    const k = `${u.work}|${u.number}`;
    if (!numUid.has(k)) numUid.set(k, u.uid);
  }
  const alias = mineAliases(units); // { en2zh, zh2en }
  const nameIndex = buildNameIndex(units, numUid); // 'work|name' -> [uid]
  const secStmtPos = new Map(); // 'work|section.num' -> 编号陈述的位置（升序）
  for (const u of units) {
    if (!u.number || !NUMERIC_KINDS.includes(u.kind)) continue;
    const k = sectionKey(u.work, (u.section && u.section.num) || '');
    let arr = secStmtPos.get(k);
    if (!arr) secStmtPos.set(k, (arr = []));
    arr.push(posOf.get(u.uid));
  }

  const kb = {
    dir: layout.base,
    files: layout.unitsFiles,
    units,
    works,
    sections: Object.fromEntries([...sectionsByWork.entries()].sort((a, b) => (a[0] < b[0] ? -1 : 1))),
    terms,
    stats: {
      units: units.length,
      works: works.length,
      numbered: units.filter((u) => !!u.number).length,
      paged: units.filter((u) => u.page && u.page.start != null).length,
      kinds,
      loadMs: 0,
      parseErrors,
      dupUid,
      terms: terms.length,
      aliases: alias.en2zh.size,
      names: nameIndex.size,
      source: layout.kind,
      files: layout.unitsFiles.map((f) => basename(f)),
      query: { count: 0, lastMs: 0, p50Ms: 0, maxMs: 0 },
    },
    // 内部索引（下划线开头，C 不要依赖）
    _byUid: byUid,
    _byWork: byWork,
    _bySection: bySection,
    _idx: idx,
    _pos: posOf,
    _refByTarget: refByTarget,
    _sectionsByWork: sectionsByWork,
    _numUid: numUid,
    _alias: alias,
    _nameIndex: nameIndex,
    _secStmtPos: secStmtPos,
    _metaFiles: metaFiles,
    _qtimes: [],
  };
  kb.stats.loadMs = Date.now() - t0;
  return kb;
}

function compareNum(a, b) {
  const pa = String(a || '').split('.').filter((x) => x !== '').map((x) => Number(x));
  const pb = String(b || '').split('.').filter((x) => x !== '').map((x) => Number(x));
  if (!pa.length && pb.length) return -1;
  if (pa.length && !pb.length) return 1;
  for (let i = 0; i < Math.max(pa.length, pb.length); i++) {
    const x = pa[i], y = pb[i];
    if (x == null && y != null) return -1;
    if (y == null && x != null) return 1;
    if (Number.isNaN(x) && Number.isNaN(y)) continue;
    if (x !== y) return (x || 0) - (y || 0);
  }
  return 0;
}

// ---------------------------------------------------------------------------
// 对外：loadKb
// ---------------------------------------------------------------------------
export function loadKb(dir = 'out') {
  const abs = resolve(dir);
  if (CACHE.has(abs)) return CACHE.get(abs);
  const kb = buildKb(abs);
  CACHE.set(abs, kb);
  return kb;
}

export function clearCache() {
  CACHE.clear();
}

// ---------------------------------------------------------------------------
// 对外：getUnit
// ---------------------------------------------------------------------------
function normalizeNumber(n) {
  return String(n == null ? '' : n)
    .trim()
    .replace(/^(?:定理|定义|命题|引理|推论|例|注|式)\s*/, '')
    .replace(/^§\s*/, '');
}

function withNeighbors(kb, unit) {
  if (!unit) return null;
  return Object.assign({}, unit, { neighbors: neighbors(kb, unit.uid) });
}

export function getUnit(kb, q) {
  if (!kb || !q) return null;
  if (typeof q === 'string') return withNeighbors(kb, kb._byUid.get(q) || null);
  if (q.uid) return withNeighbors(kb, kb._byUid.get(String(q.uid)) || null);
  const work = q.work ? String(q.work) : null;
  if (!work) return null;

  if (q.number != null) {
    const num = normalizeNumber(q.number);
    const want = NUMERIC_KINDS;
    let hit = null;
    for (const u of kb.units) {
      if (u.work !== work || normalizeNumber(u.number) !== num) continue;
      if (!hit) hit = u;
      if (want.includes(u.kind)) { hit = u; break; }
    }
    return withNeighbors(kb, hit);
  }
  if (q.section != null) {
    const num = normalizeNumber(q.section);
    const sec = kb._bySection.get(sectionKey(work, num));
    if (sec) {
      // 优先返回 kind=section 的单元本身
      for (const u of kb.units) {
        if (u.work === work && u.kind === 'section' && normalizeNumber((u.section && u.section.num) || '') === num) {
          return withNeighbors(kb, u);
        }
      }
    }
    // 退而求其次：该节第一个有编号的陈述单元
    for (const u of kb.units) {
      if (u.work === work && normalizeNumber((u.section && u.section.num) || '') === num) {
        return withNeighbors(kb, u);
      }
    }
  }
  return null;
}

const NUMERIC_KINDS = ['theorem', 'definition', 'proposition', 'lemma', 'corollary', 'example', 'remark', 'notation', 'conjecture', 'problem'];

// ---------------------------------------------------------------------------
// 对外：outline
// ---------------------------------------------------------------------------
function nodeOf(sec) {
  return {
    num: sec.num,
    title: sec.title,
    level: sec.level,
    page: { start: sec.page.start, end: sec.page.end },
    units: sec.units,
    numbers: [],
    items: [],
    children: [],
  };
}

export function outline(kb, work, opts = {}) {
  const options = typeof opts === 'number' ? { depth: opts } : (opts || {});
  const depth = Math.max(1, Number(options.depth) || 2);
  const numbersOnly = !!options.numbersOnly;
  const w = kb && kb._byWork.get(String(work));
  if (!w) return { work: String(work), title: '', tree: [] };

  const secs = (kb._sectionsByWork.get(String(work)) || []).filter((s) => s.num);
  const byNum = new Map();
  for (const s of secs) {
    if (!byNum.has(s.num)) byNum.set(s.num, nodeOf(s));
  }
  // 编号语句挂到节点
  for (const u of kb.units) {
    if (u.work !== String(work) || !u.number) continue;
    const num = (u.section && u.section.num) || '';
    const node = byNum.get(num);
    if (!node) continue;
    node.numbers.push(u.number);
    node.items.push({
      number: u.number,
      kind: u.kind,
      uid: u.uid,
      label: `${KIND_LABEL[u.kind] || u.kind} ${u.number}`,
    });
  }

  const nodes = [...byNum.values()];
  const roots = [];
  for (const n of nodes) {
    const parentNum = n.num.includes('.') ? n.num.slice(0, n.num.lastIndexOf('.')) : '';
    const parent = parentNum ? byNum.get(parentNum) : null;
    if (parent) parent.children.push(n);
    else roots.push(n);
  }
  const sortTree = (arr) => {
    arr.sort((a, b) => compareNum(a.num, b.num));
    for (const n of arr) sortTree(n.children);
  };
  sortTree(roots);

  const prune = (arr) => arr
    .map((n) => ({
      ...n,
      children: prune(n.children),
      items: n.items.sort((a, b) => compareNum(a.number, b.number)),
      numbers: n.numbers.slice().sort((a, b) => compareNum(a, b)),
    }))
    .filter((n) => n.num.split('.').length <= depth)
    .filter((n) => !numbersOnly || n.items.length > 0 || n.children.length > 0);

  return { work: w.work, title: w.title, tree: prune(roots) };
}

const KIND_LABEL = {
  theorem: '定理', definition: '定义', proposition: '命题', lemma: '引理', corollary: '推论',
  proof: '证明', remark: '注', example: '例', section: '', text: '正文', equation: '式',
  notation: '记号', conjecture: '猜想', problem: '问题', review: '综述',
};

// ---------------------------------------------------------------------------
// 对外：neighbors
// ---------------------------------------------------------------------------
/**
 * 单元的邻居视图（kb_neighbors 的引擎）。
 *
 * dir 语义（设计 §4 + lead 2026-11-24 补充）：
 *   - prev / next：**相邻的编号陈述**，不是文档里的下一个 chunk。读者读完定理 3.2.1，
 *     想知道「下一条定理是什么」，所以跳过 text / proof / equation / section，
 *     只在 NUMERIC_KINDS（定理/定义/命题/引理/推论/注/例/猜想…）里找最近的，
 *     且必须带编号（同一作品的文档序）。
 *   - proof：该陈述的证明单元（refs 的 proved_by；缺失时在同节向后找第一个 proof）。
 *   - uses / usedBy：refs 里的引用关系（uses 取 uses/depends/requires；usedBy 是反向引用，
 *     即「谁用到了这一条」）。dir 枚举只接受 all / uses / usedBy / proof / prev / next。
 *   - all（默认）：以上全部；其它 dir 只返回对应桶，其余桶省略。
 */
export function neighbors(kb, uid, dir = 'all') {
  const empty = { uses: [], usedBy: [], proof: null, prev: null, next: null };
  if (!kb || !uid) return empty;
  const u = kb._byUid.get(String(uid));
  if (!u) return empty;
  const want = String(dir || 'all');

  const uses = [];
  let proof = null;
  for (const r of u.refs || []) {
    if (!r || !r.target) continue;
    const t = kb._byUid.get(r.target);
    if (!t) continue;
    if (r.rel === 'proved_by') { if (!proof) proof = t; continue; }
    if (r.rel === 'uses' || r.rel === 'depends' || r.rel === 'requires') {
      if (!uses.some((x) => x.uid === t.uid)) uses.push(t);
    }
  }

  const usedBy = [];
  for (const src of kb._refByTarget.get(u.uid) || []) {
    const s = kb._byUid.get(src);
    if (s && !usedBy.some((x) => x.uid === s.uid)) usedBy.push(s);
  }

  const isStmt = (v) => !!v.number && NUMERIC_KINDS.includes(v.kind) && v.kind !== 'section';
  const pos = kb._pos.get(u.uid);
  let prev = null;
  let next = null;
  if (isStmt(u)) {
    for (let i = pos - 1; i >= 0; i--) {
      const v = kb.units[i];
      if (v.work !== u.work) break;
      if (isStmt(v)) { prev = v; break; }
    }
    for (let i = pos + 1; i < kb.units.length; i++) {
      const v = kb.units[i];
      if (v.work !== u.work) break;
      if (isStmt(v)) { next = v; break; }
    }
  } else {
    // 非编号单元（正文/证明）不给 prev/next：它们没有「下一条定理」的概念
    prev = null;
    next = null;
  }

  // refs 缺失时的证明单元启发式：同节内、中间没有别的编号陈述
  if (!proof) {
    const secNum = (u.section && u.section.num) || '';
    for (let i = pos + 1; i < kb.units.length; i++) {
      const v = kb.units[i];
      if (v.work !== u.work) break;
      if (((v.section && v.section.num) || '') !== secNum) break;
      if (v.kind === 'proof') { proof = v; break; }
      if (v.number && NUMERIC_KINDS.includes(v.kind)) break;
    }
  }

  const all = { uses, usedBy, proof, prev, next };
  if (want === 'all' || !want) return all;
  // 兼容旧写法 used_by / usedById，但回传的键统一叫 usedBy
  const w = want === 'used_by' || want === 'usedById' ? 'usedBy' : want;
  const out = {};
  if (w === 'uses' || w === 'usedBy') out[w] = all[w];
  else if (w === 'proof') out.proof = proof;
  else if (w === 'prev' || w === 'next') out[w] = all[w];
  else return all;
  return out;
}

// ---------------------------------------------------------------------------
// 内部工具（locate.js 用）
// ---------------------------------------------------------------------------
export function sectionOf(kb, unit) {
  return kb._bySection.get(sectionKey(unit.work, (unit.section && unit.section.num) || '')) || null;
}

export function kindLabel(kind) {
  return KIND_LABEL[kind] || String(kind || '');
}

export { compareNum, sectionKey };
