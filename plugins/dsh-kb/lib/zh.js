/**
 * 译文层检索（dsh-kb 0.3.1）
 *
 * 三层数据的分工：
 *   卡片层（data/cards）  —— 我们读出来的结构化结论（1,250 张，覆盖不全）
 *   原文层（data/src）    —— 底本自己说的话（7,644 段，只有公开了原文的 33 个工程）
 *   译文层（data/zh）     —— 我们自己的中文译文（49,035 段，覆盖 81 个工程，最全）
 *
 * 为什么必须有这一层：直接搜「几何内窥与镜像对称」时，卡片层 0 张、原文层也没收这个工程，
 * 但译文层里 SY01-07 就有 166 段在讲它。只查卡片会让人以为「库里没有」。
 *
 * 检索方式与原文层一致：线性扫描。49k 段 × 平均 150 字，单查询十几到几十毫秒，
 * 比建 bigram 倒排省几百 MB 内存。
 */
import { existsSync, readdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";
import { gunzipSync } from "node:zlib";

import { lowerText, normText } from "./norm.js";
import { queryTokens } from "./query.js";

// 与卡片层/原文层共用同一套归一化（NFKC + 破折号统一），否则 Gromov-Witten 在译文层 0 命中
const norm = lowerText;

/** 数据戳：目录里最新 mtime + 文件数，用来判断缓存是否失效 */
export function zhStamp(dir) {
  try {
    const files = readdirSync(dir).filter((f) => /\.jsonl(\.gz)?$/.test(f));
    let mtime = 0;
    let bytes = 0;
    for (const f of files) {
      const st = statSync(join(dir, f));
      mtime = Math.max(mtime, st.mtimeMs);
      bytes += st.size;
    }
    return { files: files.length, mtime, bytes };
  } catch {
    return null;
  }
}

export function existsDir(dir) {
  try {
    return !!dir && existsSync(dir) && statSync(dir).isDirectory();
  } catch {
    return false;
  }
}

/** 读行：支持 .jsonl 与 .jsonl.gz */
export function loadZhRows(dir) {
  const rows = [];
  const seen = new Set();
  const files = readdirSync(dir).filter((f) => /\.jsonl(\.gz)?$/.test(f));
  for (const f of files) {
    const p = join(dir, f);
    const buf = readFileSync(p);
    const text = f.endsWith(".gz") ? gunzipSync(buf).toString("utf8") : buf.toString("utf8");
    for (const line of text.split("\n")) {
      const s = line.trim();
      if (!s) continue;
      let r;
      try {
        r = JSON.parse(s);
      } catch {
        continue;
      }
      if (!r || typeof r.text !== "string" || !r.text) continue;
      // 语料里有重复行（同一段被两个文件各收一次）：按 pkg + para + 文本去重，
      // 否则同一个段落会在结果里占两三个位置。
      // 长段按文本去重（同一段常被两个文件各收一次），短段仍按 para 区分
      const t0 = r.text.trim();
      const key =
        t0.length >= 40
          ? `${r.pkg ?? "?"}#t#${t0}`
          : `${r.pkg ?? "?"}#p#${r.para ?? "?"}#${t0}`;
      if (seen.has(key)) continue;
      seen.add(key);
      rows.push({
        pkg: String(r.pkg ?? "?"),
        file: String(r.file ?? ""),
        para: r.para != null && Number.isFinite(Number(r.para)) ? Number(r.para) : null,
        paraId: String(r.para_id ?? ""),
        page: r.page_orig != null && Number.isFinite(Number(r.page_orig)) ? Number(r.page_orig) : null,
        env: String(r.env ?? "text"),
        tier: String(r.tier ?? "?"),
        text: r.text,
        chars: Number(r.zh_chars) || r.text.length,
        flags: Array.isArray(r.flags) ? r.flags : [],
      });
    }
  }
  return rows;
}

/** 建索引：预存小写文本、按工程/段号/para_id/文件的四张反查表。
 *
 * 为什么不能只按 `${pkg}#${para}`：para 是每讲（每个 .tex 文件）里的局部编号，
 * 同一本书跨讲会重复（SY02-09 的 para=16 有 16 段，para=1 有 25 段）。
 * 旧索引后写覆盖前写，于是 kb_zh(para=16) 永远拿到最后一讲 p.197 那段。
 * 唯一键是 para_id；para 只作为「人读的段号」和同文件内的前后文锚点。
 */
export function buildZhIndex(rows) {
  const low = rows.map((r) => norm(r.text));
  const byPkg = new Map();
  const byKey = new Map(); // pkg#para_id -> i
  const byPara = new Map(); // pkg#para -> [i, ...]（可能跨讲重复）
  const byFile = new Map(); // pkg#file -> [i, ...]（文件内顺序）
  rows.forEach((r, i) => {
    let arr = byPkg.get(r.pkg);
    if (!arr) byPkg.set(r.pkg, (arr = []));
    arr.push(i);
    if (r.paraId) byKey.set(`${r.pkg}#${r.paraId}`, i);
    if (r.para != null) {
      const k = `${r.pkg}#${r.para}`;
      let ps = byPara.get(k);
      if (!ps) byPara.set(k, (ps = []));
      ps.push(i);
    }
    if (r.file) {
      const k = `${r.pkg}#${r.file}`;
      let fs = byFile.get(k);
      if (!fs) byFile.set(k, (fs = []));
      fs.push(i);
    }
  });
  // 同一 para 的行数要等全部行扫完才知道；逐行 +=1 会把「第一段」记成 1。
  for (const ps of byPara.values()) {
    for (const i of ps) rows[i].paraDup = ps.length;
  }
  return { rows, low, byPkg, byKey, byPara, byFile };
}

/** 段落里命中的词数（上限 6 次/词），用于排序 */
function hitsOf(lowText, tokens) {
  let n = 0;
  for (const t of tokens) {
    if (!t) continue;
    let c = 1;
    let at = lowText.indexOf(t);
    while (at !== -1 && c < 6) {
      c++;
      at = lowText.indexOf(t, at + t.length);
    }
    n += c;
  }
  return n;
}

const ENV_BONUS = { theorem: 1.15, definition: 1.15, proof: 1.05, example: 1.05, remark: 1.0, text: 1.0 };

/** 检索译文层：所有词都要命中（AND），按命中密度与段落性质排序 */
export function searchZh(idx, query, opts = {}) {
  const q = String(query ?? "").trim();
  if (!q) return [];
  const limit = Math.min(Math.max(Number(opts.limit) || 6, 1), 20);
  const tokens = queryTokens(q);
  if (!tokens.length) return [];

  let pool = null;
  if (opts.pkg && idx.byPkg.has(String(opts.pkg))) pool = idx.byPkg.get(String(opts.pkg));
  const scan = pool ?? idx.rows.map((_, i) => i);

  const out = [];
  for (const i of scan) {
    const r = idx.rows[i];
    if (opts.env && r.env !== String(opts.env)) continue;
    if (opts.tier && r.tier !== String(opts.tier)) continue;
    const lowText = idx.low[i];
    let matched = 0;
    for (const t of tokens) if (lowText.includes(t)) matched++;
    if (!matched) continue;
    // 全词命中优先；只覆盖部分词时打折，避免「多写一个词就整条查不到」
    if (matched < tokens.length && matched < Math.ceil(tokens.length / 2)) continue;
    const h = hitsOf(lowText, tokens);
    const bonus = ENV_BONUS[r.env] ?? 1.0;
    const cover = matched === tokens.length ? 1 : 0.55 * (matched / tokens.length);
    const score = (h * bonus * cover) / Math.sqrt(Math.max(r.chars, 40) / 200);
    out.push({ row: r, score });
  }
  out.sort((a, b) => {
    if (b.score !== a.score) return b.score - a.score;
    const pk = a.row.pkg.localeCompare(b.row.pkg);
    if (pk !== 0) return pk;
    return (a.row.para ?? 0) - (b.row.para ?? 0);
  });
  return out.slice(0, limit);
}

/** 抽命中片段 */
export function snippet(text, query, width = 190) {
  const t = String(query ?? "")
    .toLowerCase()
    .split(/\s+/)
    .filter(Boolean);
  const low = norm(text);
  let at = -1;
  for (const tok of t) {
    at = low.indexOf(tok);
    if (at !== -1) break;
  }
  if (at === -1) return text.length > width ? text.slice(0, width) + "…" : text;
  const start = Math.max(0, at - Math.floor(width / 3));
  const end = Math.min(text.length, start + width);
  return (start > 0 ? "…" : "") + text.slice(start, end) + (end < text.length ? "…" : "");
}

export function zhStats(idx) {
  const rows = idx.rows;
  const chars = rows.reduce((a, r) => a + r.chars, 0);
  const byPkg = new Map();
  const envs = new Map();
  const tiers = new Map();
  const pages = new Set();
  for (const r of rows) {
    byPkg.set(r.pkg, (byPkg.get(r.pkg) ?? 0) + 1);
    envs.set(r.env, (envs.get(r.env) ?? 0) + 1);
    tiers.set(r.tier, (tiers.get(r.tier) ?? 0) + 1);
    if (r.page != null) pages.add(`${r.pkg}#${r.page}`);
  }
  const top = [...byPkg.entries()].sort((a, b) => b[1] - a[1]);
  return { paragraphs: rows.length, projects: byPkg.size, chars, pages: pages.size, envs, tiers, top };
}

/** 取某段的中文译文 + 前后文。
 *
 * 传 paraId 时按唯一键精确取；只传 para 且本书同号多段时**不猜**，
 * 返回 { ambiguous:true, candidates:[...] } 让调用方列出候选、提示改用 para_id。
 * 前后文限定在同一 file（同一讲）内，避免跨讲串段。
 */
export function paraContext(idx, pkg, para, around = 2, paraId = null) {
  const pid = paraId == null ? "" : String(paraId).trim();
  let center = null;

  if (pid) {
    center = idx.byKey.get(`${pkg}#${pid}`);
    if (center == null) return null;
    para = idx.rows[center].para;
  }

  const candidates = [];
  if (center == null && para != null) {
    const list = idx.byPara.get(`${pkg}#${para}`) ?? [];
    for (const i of list) candidates.push(i);
    if (list.length === 1) center = list[0];
    else if (list.length > 1) {
      return { ambiguous: true, pkg, para, candidates, span: [], lo: 0, hi: 0, center: null };
    }
  }

  if (center == null) {
    // 该工程所有段里挑最接近的段号（保留旧行为：para 不存在时给最近段）
    const pool = idx.byPkg.get(String(pkg)) ?? [];
    let best = -1;
    for (const j of pool) {
      const p = idx.rows[j].para;
      if (p == null) continue;
      if (best === -1 || Math.abs(p - para) < Math.abs(idx.rows[best].para - para)) best = j;
    }
    if (best === -1) return null;
    center = best;
  }

  const r = idx.rows[center];
  if (r.file) {
    const arr = idx.byFile.get(`${pkg}#${r.file}`);
    if (arr && arr.length) {
      const pos = arr.indexOf(center);
      const a = Math.max(0, pos - around);
      const b = Math.min(arr.length, pos + around + 1);
      const ids = arr.slice(a, b);
      return {
        ambiguous: false,
        candidates: [],
        center,
        centerOffset: ids.indexOf(center),
        span: ids.map((i) => idx.rows[i]),
        lo: ids[0],
        hi: ids[ids.length - 1] + 1,
        file: r.file,
      };
    }
  }

  const lo = Math.max(0, center - around);
  const hi = Math.min(idx.rows.length, center + around + 1);
  return {
    ambiguous: false,
    candidates: [],
    center,
    centerOffset: center - lo,
    span: idx.rows.slice(lo, hi),
    lo,
    hi,
    file: r.file || "",
  };
}

/** 只给 pkg + query：在这一部里找最相关的一段 */
export function bestPara(idx, pkg, query) {
  const hits = searchZh(idx, query, { pkg, limit: 1 });
  return hits.length ? hits[0].row : null;
}

export function pkgList(idx) {
  return [...idx.byPkg.keys()].sort();
}
