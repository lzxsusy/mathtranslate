/**
 * 英文查询 → 中文术语的**术语级**桥（不是全文翻译）。
 *
 * 为什么需要：卡片/单元正文是中文，术语表 terms.json 同时收 en 与 zh。
 * 英文问句里 "the / of / does" 会被切成未知概念，"geometric Satake equivalence"
 * 又因为整段是英文而匹配不上中文术语，于是 kb_locate 明明库里有却报「没定位到」。
 *
 * 做法（刻意很窄）：
 *   1. 先保护公式（$...$、\command{...}）——数学 token 一个字符都不改；
 *   2. 用 terms.json 的 en + aliases 做**最长匹配**，替换成对应中文术语；
 *   3. 再删英文停用词（the/of/what/why/...）；definition/theorem/proof 这类
 *      **不是**停用词，保留下来给意图分类用；
 *   4. 没命中的英文原样保留（保留大小写，提示它不是术语）。
 *
 * 明确不做：全文翻译、模型调用、希腊文/繁体/单字兼容、新增依赖、扩大随包数据。
 */

const STOP_EN = [
  "what", "which", "who", "whom", "whose", "how", "why", "when", "where",
  "does", "do", "did", "is", "are", "was", "were",
  "the", "a", "an", "of", "to", "in", "on", "for", "and", "or", "with",
  "by", "from", "that", "this", "it", "its",
  "can", "could", "should", "would",
  "please", "explain", "tell", "me",
];

const STOP_RE = new RegExp(
  `(?<![A-Za-z0-9])(?:${STOP_EN.map((w) => w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")).join("|")})(?![A-Za-z0-9])`,
  "gi",
);

const DASH_RE = /[\u2010\u2011\u2012\u2013\u2014\u2212]/g;

function normEn(s) {
  return String(s ?? "")
    .normalize("NFKC")
    .toLowerCase()
    .replace(DASH_RE, "-")
    .replace(/[\u2018\u2019]/g, "'")
    .replace(/\s+/g, " ")
    .trim();
}

function escRe(s) {
  return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

/** 把归一化后的 key 变成能匹配原文（大小写/短横线/空格变体）的正则片段 */
function keyPattern(k) {
  return escRe(k)
    .replace(/ /g, "\\s+")
    .replace(/-/g, "[-\\u2010\\u2011\\u2012\\u2013\\u2014\\u2212]")
    .replace(/'/g, "['\\u2018\\u2019]");
}

const CACHE = new WeakMap();

function indexOfTerms(terms) {
  if (!Array.isArray(terms) || !terms.length) return null;
  const hit = CACHE.get(terms);
  if (hit) return hit;

  const map = new Map(); // normEn(en) -> zh
  for (const t of terms) {
    const zh = String(t?.zh ?? "").trim();
    if (!zh) continue;
    const forms = [];
    if (typeof t.en === "string") forms.push(t.en);
    if (Array.isArray(t.aliases)) for (const a of t.aliases) if (typeof a === "string") forms.push(a);
    for (const raw of forms) {
      const k = normEn(raw);
      if (!k || k.length < 3) continue;
      // 公式不参与桥接：含 $ 或反斜杠的 key 保护段里也匹配不到，跳过更省。
      if (/[$\\]/.test(k)) continue;
      if (!map.has(k)) map.set(k, zh);
    }
  }
  const keys = [...map.keys()].sort((a, b) => b.length - a.length || (a < b ? -1 : 1));
  const re = keys.length
    ? new RegExp(`(?<![A-Za-z0-9])(?:${keys.map(keyPattern).join("|")})(?![A-Za-z0-9])`, "giu")
    : null;
  const out = { map, re, keys };
  CACHE.set(terms, out);
  return out;
}

/** 保护公式与 \command：换成占位符，返回 [文本, 还原函数] */
function protectMath(text) {
  const stash = [];
  const put = (s) => {
    stash.push(s);
    return `\u0000${stash.length - 1}\u0000`;
  };
  let t = text.replace(/\$[^$]*\$/g, put);
  t = t.replace(/\\[A-Za-z]+(?:\s*\{[^{}]*\})?/g, put);
  return [t, (s) => s.replace(/\u0000(\d+)\u0000/g, (_, i) => stash[Number(i)] ?? "")];
}

/**
 * @param {string} query
 * @param {Array<{zh:string,en?:string,aliases?:string[]}>} terms
 * @returns {{text:string, matched:Array<{en:string,zh:string}>, changed:boolean}}
 */
/** 判断一个词是不是英文停用词（供意图层剔除 What/Why 这类噪声）。 */
export function isEnglishStop(word) {
  return STOP_EN.includes(String(word ?? "").toLowerCase());
}

export function bridgeQuery(query, terms) {
  const q = String(query ?? "");
  const idx = indexOfTerms(terms);
  if (!q.trim() || !idx) return { text: q, matched: [], changed: false };

  const [protectedText, restore] = protectMath(q);
  const matched = [];
  const seen = new Set();
  let t = protectedText;

  if (idx.re) {
    t = t.replace(idx.re, (m) => {
      const zh = idx.map.get(normEn(m));
      if (!zh) return m;
      if (!seen.has(m)) {
        seen.add(m);
        matched.push({ en: m, zh });
      }
      return zh;
    });
  }

  t = t
    .replace(STOP_RE, " ")
    .replace(/[ \t]+/g, " ")
    .replace(/\s+([,.;:!?\u3001\u3002\uff0c\uff1b\uff1a\uff01\uff1f])/g, "$1")
    .trim();
  t = restore(t);
  return { text: t, matched, changed: t !== q.trim() };
}
