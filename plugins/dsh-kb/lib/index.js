/**
 * dsh-kb —— 数译知识库插件 v1.0（知识定位器）
 *
 * 两层能力并存：
 *   定位器（v2，新）：在「语义单元 unit」上工作——每单元有 书/章/节/类型/编号/原书页/TeX 行号。
 *     kb_locate     从一句困惑定位到「某书某节某定理某页」，给 cite / excerpt / why / needs
 *     kb_get_unit   取单元全文（陈述、引用关系、前后单元、对应译文段）
 *     kb_outline    看目录骨架（先看骨架再定位）
 *     kb_neighbors  先修/被引用/证明
 *   高亮器（v1，保留）：在卡片/译文/原文三层文本上检索，行为与 0.4.0 完全一致。
 *     kb_search / kb_card / kb_brief / kb_source / kb_zh / kb_stats
 *
 * 自包含：数据随包发布（data/cards、data/zh、data/src，知识单元层 data/kb），
 * 运行时纯 Node、零外部依赖、不联网、不调模型。
 * 想挂到自己的仓库（数据更大/更新）时，配置 repo 指向含 kb/cards 的仓库根即可；
 * 知识单元层按 repo/data/kb → repo/kb → 包内 data/kb → out/kb → out 顺序探测。
 */
import { existsSync, readFileSync, readdirSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

import { buildIndex, cardById, crossBook, dataStamp, loadCards, search, worksOf, STATUS_W } from "./engine.js";
import {
  bestPageFor,
  buildSourceIndex,
  existsDir,
  loadSourceRows,
  pageContext,
  pkgList,
  searchSource,
  sourceStamp,
  sourceStats,
} from "./source.js";
import { isVagueQuery, queryTokens } from "./query.js";
import { bridgeQuery } from "./bridge.js";
import { aliasOf } from "./work_alias.js";
import {
  bestPara,
  buildZhIndex,
  loadZhRows,
  paraContext,
  searchZh,
  snippet as zhSnippet,
  zhStats,
  zhStamp,
} from "./zh.js";

const HERE = dirname(fileURLToPath(import.meta.url));
const PKG_ROOT = resolve(HERE, "..");
const BUNDLED_DATA = join(PKG_ROOT, "data", "cards");
const BUNDLED_SRC = join(PKG_ROOT, "data", "src");

export const name = "dsh-kb";
export const inject = ["tools"];

const DEFAULT_CONFIG = {
  /** 含 kb/cards/*.jsonl 的仓库根；留空则用包内自带数据 */
  repo: "",
  /** 可选：work → 原文页图目录，用于回源核对 */
  pageRoots: {},
};

const CONTRACT =
  "知识库只给带证据的线索，不给没有出处的结论。" +
  "每条结果都带：可信度（已核/未复核）、原文页码、来源、以及 caveat。" +
  "默认只查已核卡片（checked/verified）；要未复核的必须显式 include_draft。" +
  "命中即“某部作品可能讲过”，引用前请用页码回原文核对。";

function normalizeConfig(raw) {
  const c = { ...DEFAULT_CONFIG, ...(raw && typeof raw === "object" ? raw : {}) };
  if (typeof c.repo !== "string") c.repo = "";
  c.repo = c.repo.trim();
  if (!c.pageRoots || typeof c.pageRoots !== "object") c.pageRoots = {};
  return c;
}

function dataDirOf(config) {
  if (config.repo) {
    const p = join(config.repo, "kb", "cards");
    if (existsSync(p)) return { dir: p, source: "repo", repo: config.repo };
  }
  if (existsSync(BUNDLED_DATA)) return { dir: BUNDLED_DATA, source: "bundled", repo: null };
  return { dir: null, source: "missing", repo: config.repo || null };
}

/** 索引缓存：按数据目录 mtime 失效（换库/更新数据后自动重建） */
let cache = { key: "", idx: null };

/** 原文层数据目录：外部仓库优先 01_corpus_src，否则用包内 data/src */
function srcDirOf(config) {
  if (config.repo) {
    const p = join(config.repo, "01_corpus_src");
    if (existsDir(p)) return { dir: p, source: "repo" };
  }
  if (existsDir(BUNDLED_SRC)) return { dir: BUNDLED_SRC, source: "bundled" };
  return { dir: null, source: "missing" };
}

let srcCache = { key: "", idx: null };

function getSourceIndex(config) {
  const { dir, source } = srcDirOf(config);
  if (!dir) return { idx: null, dir: null, source: "missing", stamp: null };
  const stamp = sourceStamp(dir);
  const key = `${dir}|${stamp?.mtime ?? 0}|${stamp?.files ?? 0}`;
  if (srcCache.key !== key) {
    srcCache = { key, idx: buildSourceIndex(loadSourceRows(dir)) };
  }
  return { idx: srcCache.idx, dir, source, stamp };
}

const BUNDLED_ZH = join(PKG_ROOT, "data", "zh");

/** 译文层数据目录：外部仓库优先 01_corpus_zh，否则用包内 data/zh */
function zhDirOf(config) {
  if (config.repo) {
    const p = join(config.repo, "01_corpus_zh");
    if (existsDir(p)) return { dir: p, source: "repo" };
  }
  if (existsDir(BUNDLED_ZH)) return { dir: BUNDLED_ZH, source: "bundled" };
  return { dir: null, source: "missing" };
}

let zhCache = { key: "", idx: null };

function getZhIndex(config) {
  const { dir, source } = zhDirOf(config);
  if (!dir) return { idx: null, dir: null, source: "missing", stamp: null };
  const stamp = zhStamp(dir);
  const key = `${dir}|${stamp?.mtime ?? 0}|${stamp?.files ?? 0}`;
  if (zhCache.key !== key) zhCache = { key, idx: buildZhIndex(loadZhRows(dir)) };
  return { idx: zhCache.idx, dir, source, stamp };
}
function getIndex(config) {
  const { dir, source, repo } = dataDirOf(config);
  if (!dir) {
    const err = new Error(
      "找不到卡片数据：包内 data/cards 缺失，且配置里的 repo 下没有 kb/cards。" +
        "请重新安装插件，或把 repo 指向含 kb/cards/*.jsonl 的仓库根。",
    );
    err.code = "NO_DATA";
    throw err;
  }
  const stamp = dataStamp(dir);
  const key = `${dir}|${stamp?.mtime ?? 0}|${stamp?.files ?? 0}`;
  if (cache.key !== key) {
    const cards = loadCards(dir);
    cache = { key, idx: buildIndex(cards) };
  }
  return { idx: cache.idx, dir, source, repo, stamp };
}

// ---------- 知识单元层（v2：定位器） ----------

const BUNDLED_KB = join(PKG_ROOT, "data", "kb");
const OUT_ROOT = join(PKG_ROOT, "out");

/**
 * 知识单元数据目录。顺序与设计 §6 一致：
 *   外部仓库 repo/data/kb → repo/kb → 包内 data/kb → out/kb → out
 * 只认含 units.jsonl(.gz) 的目录（B 的 loadKb 也接受多个 *.units.jsonl 的分片目录）。
 * 没有就返回 dir:null：4 个新工具报“引擎未就绪”，6 个旧工具完全不受影响。
 */
function kbDirOf(config) {
  const cands = [];
  if (config.repo) cands.push(join(config.repo, "data", "kb"), join(config.repo, "kb"));
  cands.push(BUNDLED_KB, join(OUT_ROOT, "kb"), OUT_ROOT);
  const hasUnits = (dir) => {
    if (!existsSync(dir)) return false;
    if (existsSync(join(dir, "units.jsonl")) || existsSync(join(dir, "units.jsonl.gz"))) return true;
    try {
      return readdirSync(dir).some((f) => f.endsWith(".units.jsonl") || f.endsWith(".units.jsonl.gz"));
    } catch {
      return false;
    }
  };
  for (const dir of cands) {
    if (hasUnits(dir)) {
      const source =
        dir === BUNDLED_KB ? "bundled" : dir === OUT_ROOT || dir.startsWith(OUT_ROOT) ? "out" : "repo";
      return { dir, source, repo: config.repo || null };
    }
  }
  return { dir: null, source: "missing", repo: config.repo || null };
}

/** terms.json 只读一次；桥接器自己按数组做缓存。 */
const BRIDGE_TERMS_CACHE = new Map();
function getBridgeTerms(config) {
  const { dir } = kbDirOf(config);
  if (!dir) return [];
  if (BRIDGE_TERMS_CACHE.has(dir)) return BRIDGE_TERMS_CACHE.get(dir);
  let terms = [];
  try {
    const raw = JSON.parse(readFileSync(join(dir, "terms.json"), "utf8"));
    terms = Array.isArray(raw) ? raw : Array.isArray(raw?.terms) ? raw.terms : [];
  } catch {
    terms = [];
  }
  BRIDGE_TERMS_CACHE.set(dir, terms);
  return terms;
}

const ENGINE_HINT =
    "知识定位引擎未就绪：没有找到 units.jsonl(.gz)（按 repo/data/kb → 包内 data/kb → out/kb → out 探测）。" +
  "旧工具 kb_search / kb_card / kb_brief / kb_source / kb_zh / kb_stats 不受影响。";

let engCache = { ok: false, dir: "", source: null, mod: null, error: null, code: null, loadMs: 0 };
let engLoading = null;

/** 惰性加载 B 的 lib/units.js + lib/locate.js；缺失/损坏都不影响旧工具 */
async function getEngine(config) {
  const { dir, source } = kbDirOf(config);
  if (!dir) {
    return {
      ok: false,
      dir: null,
      source,
      mod: null,
      code: "ENGINE_UNAVAILABLE",
      error: null,
      loadMs: 0,
      text: ENGINE_HINT,
    };
  }
  if (engCache.dir === dir && (engCache.mod || engCache.error)) return engCache;
  if (engLoading && engLoading.dir === dir) return await engLoading.promise;
  const promise = (async () => {
    const t0 = performance.now();
    let res;
    try {
      const [unitsMod, locateMod] = await Promise.all([
        import(pathToFileURL(join(HERE, "units.js")).href),
        import(pathToFileURL(join(HERE, "locate.js")).href),
      ]);
      if (typeof unitsMod.loadKb !== "function") throw new Error("lib/units.js 未导出 loadKb()");
      if (typeof locateMod.locate !== "function") throw new Error("lib/locate.js 未导出 locate()");
      const kb = await unitsMod.loadKb(dir);
      res = {
        ok: true,
        dir,
        source,
        mod: { units: unitsMod, locate: locateMod, kb },
        error: null,
        code: null,
        loadMs: Math.round(performance.now() - t0),
      };
    } catch (err) {
      const msg = String(err?.message ?? err);
      const missing =
        err?.code === "ERR_MODULE_NOT_FOUND" || /Cannot find (module|package)/i.test(msg);
      res = {
        ok: false,
        dir,
        source,
        mod: null,
        error: msg,
        code: missing ? "ENGINE_UNAVAILABLE" : "ENGINE_LOAD_FAILED",
        loadMs: Math.round(performance.now() - t0),
        text: missing
          ? "知识定位引擎未就绪：lib/units.js 或 lib/locate.js 还没交付（B 负责）。旧工具不受影响。"
          : `知识定位引擎加载失败：${msg}`,
      };
    }
    engCache = res;
    return res;
  })();
  engLoading = { dir, promise };
  try {
    return await promise;
  } finally {
    if (engLoading && engLoading.promise === promise) engLoading = null;
  }
}

function engineUnavailable(eng) {
  return {
    ok: false,
    text: eng.text ?? ENGINE_HINT,
    value: { ok: false, error_code: eng.code ?? "ENGINE_UNAVAILABLE", error: eng.error ?? null },
  };
}

// ---------- 新工具的渲染（给人/Agent 读的 markdown） ----------

const oneLine = (s, max = 400) => {
  const t = String(s ?? "").replace(/\s+/g, " ").trim();
  return t.length > max ? `${t.slice(0, max - 1)}…` : t;
};

const refCite = (kb, x) => {
  if (x == null) return "?";
  if (typeof x === "string") {
    const u = kb?.byUid instanceof Map ? kb.byUid.get(x) : kb?.byUid?.[x];
    return u ? String(u.cite ?? u.uid ?? x) : x;
  }
  return String(x.cite ?? x.uid ?? "?");
};

function intentLine(intent) {
  const bits = [];
  if (Array.isArray(intent?.concepts) && intent.concepts.length)
    bits.push(`概念 ${intent.concepts.join(" / ")}`);
  if (Array.isArray(intent?.properties) && intent.properties.length)
    bits.push(`性质 ${intent.properties.join(" / ")}`);
  if (intent?.question_type) bits.push(`问法 ${intent.question_type}`);
  if (intent?.work) bits.push(`作品 ${intent.work}`);
  return bits.join(" · ") || "（未切出明确概念）";
}

function renderLocators(loc, limit) {
  const list = (Array.isArray(loc?.locators) ? loc.locators : []).slice(0, limit);
  if (!list.length) return "_没有可引用的单元。_";
  return list
    .map((it, i) => {
      const lines = [`[${i + 1}] **${it.cite ?? it.uid ?? "?"}**`];
      if (it.excerpt) lines.push(`  它说：${oneLine(it.excerpt, 360)}`);
      if (it.why) lines.push(`  为什么是它：${oneLine(it.why, 300)}`);
      const needs = Array.isArray(it.needs) ? it.needs.filter(Boolean) : [];
      if (needs.length) lines.push(`  缺预备：${needs.map((n) => refCite(loc?.kb, n)).join("；")}`);
      lines.push(`  去读：kb_get_unit(uid="${it.uid ?? ""}")`);
      if (it.confidence) lines.push(`  置信度：${it.confidence}`);
      return lines.join("\n");
    })
    .join("\n\n");
}

function renderLocate(question, loc, limit) {
  const head = [`# 定位：${question}`, ""];
  if (loc?.alias) head.push(`> 作品别名：${loc.alias.requested} → ${loc.alias.resolved}`);
  if (loc?.bridge?.matched?.length) {
    head.push(`> 英文术语桥：${loc.bridge.matched.map((m) => `${m.en} → ${m.zh}`).join("；")}`);
  }
  head.push(`意图：${intentLine(loc?.intent)}`, "");
  if (!loc?.located) {
    const lines = [...head, "**没定位到。**"];
    if (loc?.note) lines.push("", String(loc.note));
    const body = renderLocators(loc, Math.min(limit, 1));
    if (body !== "_没有可引用的单元。_") lines.push("", "最接近的（低置信，仅供参考）：", "", body);
    return lines.join("\n");
  }
  const lines = [...head, "## 结论", "", renderLocators(loc, limit)];
  if (loc?.note) lines.push("", `> ${loc.note}`);
  return lines.join("\n");
}

const pickZh = (r) => ({
  para: r.para,
  para_id: r.paraId,
  page: r.page,
  env: r.env,
  text: String(r.text ?? ""),
});

/** 取与单元对齐的译文段。数据里带 zh_para_ids 就精确取；没有就如实说明，不硬凑。 */
function zhSnippetsForUnit(config, unit) {
  let idx;
  try {
    idx = getZhIndex(config).idx;
  } catch {
    return { rows: [], aligned: false, note: "译文层未安装或读取失败" };
  }
  if (!idx) return { rows: [], aligned: false, note: "译文层未安装" };
  const ids = [unit?.zh_para_ids, unit?.zh?.para_ids, unit?.zh_ids, unit?.paras_zh].find((x) =>
    Array.isArray(x),
  );
  if (ids && ids.length) {
    const rows = [];
    for (const raw of ids) {
      const s = String(raw ?? "").trim();
      if (!s) continue;
      // 兼容两种写法：裸 para_id（归属 unit.work）与 "pkg#para_id"。
      let pkg = unit.work;
      let pid = s;
      const sep = s.indexOf("#");
      if (sep > 0) {
        pkg = s.slice(0, sep);
        pid = s.slice(sep + 1);
      }
      let i = idx.byKey.get(`${pkg}#${pid}`);
      // 老数据可能只给数字 para；只有在该书同号唯一时才敢用，重复就如实不取。
      if (i == null && /^\d+$/.test(pid)) {
        const list = idx.byPara.get(`${pkg}#${Number(pid)}`) ?? [];
        if (list.length === 1) i = list[0];
      }
      if (i != null && idx.rows[i]) rows.push(pickZh(idx.rows[i]));
    }
    if (rows.length) return { rows, aligned: true, note: null };
  }
  return {
    rows: [],
    aligned: false,
    note:
      `该单元没有 zh_para_ids 对齐信息；可用 ` +
      `kb_zh(work="${unit.work}", query="${oneLine(unit.name ?? unit.number ?? "", 20)}") 查同书译文。`,
  };
}

function renderUnit(unit, nb, zh) {
  const lines = [`# ${unit.cite ?? unit.uid}`, ""];
  lines.push(`- 作品：${unit.work}${unit.work_title ? `《${unit.work_title}》` : ""}`);
  if (unit.kind) lines.push(`- 类型：${unit.kind}${unit.number ? ` · 编号 ${unit.number}` : ""}`);
  if (unit.chapter) {
    const ch = unit.chapter;
    lines.push(`- 章：${typeof ch === "object" ? `§${ch.num ?? ""} ${ch.title ?? ""}`.trim() : ch}`);
  }
  const sec = unit.section;
  if (sec) lines.push(`- 节：§${sec.num ?? ""} ${sec.title ?? ""}`.trim());
  const p = unit.page;
  if (p && (p.start != null || p.end != null))
    lines.push(`- 原书页：p.${p.start ?? "?"}${p.end != null && p.end !== p.start ? `–${p.end}` : ""}`);
  if (unit.src?.file)
    lines.push(`- 源码：${unit.src.file}:${unit.src.line ?? "?"}${unit.src.end_line ? `–${unit.src.end_line}` : ""}`);
  if (unit.confidence) lines.push(`- 置信度：${unit.confidence}`);
  if (unit.name && unit.name !== unit.number) lines.push("", `## ${oneLine(unit.name, 200)}`);
  const statement = String(unit.statement ?? "").trim();
  if (statement) lines.push("", "## 陈述", "", oneLine(statement, 6000));
  const text = String(unit.text ?? "").trim();
  if (text && text !== statement) lines.push("", "## 原文", "", oneLine(text, 12000));
  const uses = nb?.uses ?? [];
  const usedBy = nb?.usedBy ?? nb?.usedById ?? nb?.used_by ?? [];
  const proof = nb?.proof ?? null;
  if (uses.length || usedBy.length || proof) {
    lines.push("", "## 引用关系");
    if (uses.length) lines.push(`- 先修（用到）：${uses.map((x) => refCite(nb?.kb, x)).join("；")}`);
    if (usedBy.length) lines.push(`- 被引用：${usedBy.map((x) => refCite(nb?.kb, x)).join("；")}`);
    if (proof) lines.push(`- 证明：${refCite(nb?.kb, proof)}`);
  }
  if (nb?.prev || nb?.next) {
    lines.push("", "## 相邻陈述");
    if (nb.prev) lines.push(`← ${refCite(nb.kb, nb.prev)}`);
    if (nb.next) lines.push(`→ ${refCite(nb.kb, nb.next)}`);
  }
  lines.push("", "## 对应译文段");
  if (zh?.rows?.length) {
    for (const r of zh.rows)
      lines.push(`- ${r.page != null ? `p.${r.page}` : "无页码"}（para ${r.para}）${oneLine(r.text, 900)}`);
  } else {
    lines.push(`_${zh?.note ?? "没有对齐的译文段。"}_`);
  }
  return lines.join("\n");
}

function outlineCounts(nodes) {
  let chapters = 0;
  let sections = 0;
  let units = 0;
  const walk = (ns, depth) => {
    for (const n of ns ?? []) {
      const num = String(n?.num ?? n?.number ?? "");
      const numeric = /^\d+(?:\.\d+)*$/.test(num);
      if (depth === 0 && numeric) chapters += 1;
      else if (depth === 1 && numeric) sections += 1;
      units += Number(n?.units ?? n?.count ?? 0) || 0;
      walk(n?.children ?? n?.sections ?? [], depth + 1);
    }
  };
  walk(nodes, 0);
  return { chapters, sections, units };
}

function renderOutlineTree(nodes, depth = 0) {
  const lines = [];
  for (const n of nodes ?? []) {
    const pad = "  ".repeat(depth);
    const num = n.num ?? n.number ?? "";
    const title = n.title ?? n.name ?? "";
    const ps = n.page_start ?? n.page?.start ?? n.start ?? null;
    const pe = n.page_end ?? n.page?.end ?? n.end ?? null;
    const cnt = n.units ?? n.count ?? null;
    const pg = ps != null ? `（p.${ps}${pe != null && pe !== ps ? `–${pe}` : ""}）` : "";
    lines.push(`${pad}- ${num ? `${num} ` : ""}${title}${pg}${cnt != null ? ` · ${cnt} 单元` : ""}`);
    const theorems = (n.theorems ?? n.numbers ?? []).filter((x) => x != null && x !== num);
    if (Array.isArray(theorems) && theorems.length)
      lines.push(`${pad}    编号：${theorems.map((x) => refCite(null, x)).join(", ")}`);
    const kids = n.children ?? n.sections ?? [];
    if (Array.isArray(kids) && kids.length) lines.push(...renderOutlineTree(kids, depth + 1));
  }
  return lines;
}

function renderNeighbors(kb, uid, nb, dir = "all") {
  const d = String(dir || "all").trim() || "all";
  const want = {
    uses: d === "all" || d === "uses",
    usedBy: d === "all" || d === "usedBy",
    proof: d === "all" || d === "proof",
    prev: d === "all" || d === "prev",
    next: d === "all" || d === "next",
  };
  const lines = [`# 邻居：${refCite(kb, uid)}`, ""];
  if (d !== "all") lines.push(`方向：${d}`, "");
  const section = (title, arr) => {
    lines.push(`## ${title}`);
    if (!Array.isArray(arr) || !arr.length) {
      lines.push("_（空）_");
    } else {
      for (const x of arr) lines.push(`- ${refCite(kb, x)}`);
    }
    lines.push("");
  };
  if (want.uses) section("先修（它用到的）", nb?.uses);
  if (want.usedBy) section("被引用（用到它的）", nb?.usedBy);
  if (want.proof) section("证明", nb?.proof ? [nb.proof] : []);
  if (want.prev) {
    lines.push("## 前一条陈述");
    lines.push(nb?.prev ? `← ${refCite(kb, nb.prev)}` : "← （无）");
    lines.push("");
  }
  if (want.next) {
    lines.push("## 下一条陈述");
    lines.push(nb?.next ? `→ ${refCite(kb, nb.next)}` : "→ （无）");
    lines.push("");
  }
  return lines.join("\n");
}

// ---------- 构建报告（kb_stats v2） ----------

function reportCandidates(config) {
  const dirs = [];
  if (config.repo) dirs.push(join(config.repo, "data", "kb"), join(config.repo, "kb"));
  dirs.push(BUNDLED_KB, join(OUT_ROOT, "kb"), OUT_ROOT);
  return dirs.map((d) => join(d, "build_report.json"));
}

function readBuildReport(config, prefDir) {
  const cands = prefDir ? [join(prefDir, "build_report.json"), ...reportCandidates(config)] : reportCandidates(config);
  for (const p of cands) {
    if (!existsSync(p)) continue;
    try {
      return { path: p, data: JSON.parse(readFileSync(p, "utf8")), error: null };
    } catch (err) {
      return { path: p, data: null, error: String(err?.message ?? err) };
    }
  }
  return { path: null, data: null, error: null };
}

async function collectEngineStats(config, { eager = false } = {}) {
  const info = kbDirOf(config);
  const alreadyLoaded = engCache.ok && engCache.dir === info.dir && engCache.mod;
  if (!eager && !alreadyLoaded) {
    const rep = readBuildReport(config, info.dir || null);
    const rd = rep.data;
    if (rd) {
      return {
        ok: true,
        loaded: false,
        works: rd.works ?? null,
        units: rd.units ?? null,
        numbered: rd.numbered ?? null,
        paged: rd.paged ?? null,
        build_warnings: Number(rd.warn_count ?? (Array.isArray(rd.warnings) ? rd.warnings.length : 0)),
        load_ms: null,
        query_ms: null,
        source: info.source,
        kb_dir: info.dir,
        build_report_path: rep.path,
        build_report_error: rep.error,
        warnings: Array.isArray(rd.warnings) ? rd.warnings.slice(0, 5) : [],
      };
    }
  }
  const eng = await getEngine(config);
  if (!eng.ok) {
    return {
      ok: false,
      code: eng.code,
      error: eng.error,
      text: eng.text,
      works: null,
      units: null,
      numbered: null,
      paged: null,
      build_warnings: null,
      load_ms: null,
      query_ms: null,
      source: eng.source ?? "missing",
      kb_dir: eng.dir ?? null,
      build_report_path: null,
      build_report_error: null,
      warnings: [],
      by_work: null,
    };
  }
  const kb = eng.mod.kb;
  const units = Array.isArray(kb?.units) ? kb.units : [];
  const rep = readBuildReport(config, eng.dir);
  const rd = rep.data ?? null;
  const works =
    rd?.works ??
    (Array.isArray(kb?.works)
      ? kb.works.length
      : kb?.works && typeof kb.works === "object"
        ? Object.keys(kb.works).length
        : new Set(units.map((u) => u.work)).size);
  const numbered =
    rd?.numbered ?? units.filter((u) => u.number != null && String(u.number).trim() !== "").length;
  const paged = rd?.paged ?? units.filter((u) => u?.page?.start != null || u?.page_start != null).length;
  const build_warnings = rd ? Number(rd.warn_count ?? (Array.isArray(rd.warnings) ? rd.warnings.length : 0)) : null;
  let query_ms = null;
  try {
    const t0 = performance.now();
    await eng.mod.locate.locate(kb, { question: "全忠实函子", limit: 1 });
    query_ms = Math.round(performance.now() - t0);
  } catch {
    query_ms = null;
  }
  return {
    ok: true,
    loaded: true,
    works,
    units: rd?.units ?? units.length,
    numbered,
    paged,
    build_warnings,
    load_ms: eng.loadMs,
    query_ms,
    source: eng.source,
    kb_dir: eng.dir,
    build_report_path: rep.path,
    build_report_error: rep.error,
    warnings: rd && Array.isArray(rd.warnings) ? rd.warnings.slice(0, 5) : [],
    by_work: rd?.by_work ?? null,
  };
}

// ---------- 渲染 ----------

const pnum = (card) => {
  const p = Array.isArray(card.pages) ? card.pages : [];
  if (!p.length) return "无页码";
  return p.length === 1 ? `p.${p[0]}` : `p.${p[0]}–${p[p.length - 1]}`;
};

const srcLine = (card) => {
  const s = Array.isArray(card.sources) ? card.sources.filter(Boolean) : [];
  if (!s.length) return "";
  const first = s[0];
  const grade = first?.grade ? `[${first.grade}] ` : "";
  const text = String(first?.text ?? first?.ref ?? first ?? "").replace(/\s+/g, " ").slice(0, 140);
  return `\n   来源：${grade}${text}`;
};

const trustLabel = (st) =>
  st === "verified" ? "已核（≥2 轮）" : st === "checked" ? "已核（引文可核）" : st === "disputed" ? "有争议" : "未复核";

/** 摘要截断：优先断在句末/公式对里，别在 LaTeX 中间切一刀 */
function cutSummary(raw, max = 260) {
  const t = String(raw ?? "").replace(/\s+/g, " ").trim();
  if (t.length <= max) return t;
  const win = t.slice(0, max);
  let cut = -1;
  for (const ch of ["。", "；", "！", "？", "，"]) {
    const at = win.lastIndexOf(ch);
    if (at > max * 0.45) {
      cut = at + 1;
      break;
    }
  }
  if (cut < 0) {
    const at = win.lastIndexOf(" ");
    cut = at > max * 0.45 ? at : max;
  }
  let out = t.slice(0, cut);
  // $...$ 没闭合就补到下一个 $，别把公式切一半
  if (((out.match(/\$/g) || []).length) % 2 === 1) {
    const next = t.indexOf("$", cut);
    if (next !== -1 && next - cut < 80) out = t.slice(0, next + 1);
  }
  return out.trimEnd() + "…";
}

function renderHits(items, hint = "") {
  if (!items.length) return "（没有命中已核卡片。可加 include_draft 试试，或换关键词。）" + hint;
  return items
    .map(({ card }, i) => {
      const body = cutSummary(card.summary, 260);
      return (
        `[${i + 1}] ${card.title}  (${card.id})\n` +
        `   ${trustLabel(card.status)} · ${card.kind}${card.level ? "/" + card.level : ""} · ${card.work} · ${pnum(card)}` +
        (body ? `\n   ${body}` : "") +
        srcLine(card) +
        (card.caveat ? `\n   ⚠ ${card.caveat}` : "")
      );
    })
    .join("\n\n") + hint;
}

const LANG_LABEL = { en: "英文", ja: "日文", zh: "中文", other: "其它" };

function renderSourceHits(items) {
  if (!items.length)
    return "（原文层没有命中。原文段落是底本逐字文本，换个更贴近原文的说法试试——比如把中文术语换成英文/日文写法。）";
  return items
    .map(({ row, snippet: sn }, i) => {
      const page = row.page != null ? `p.${row.page}` : "无页码";
      return (
        `[${i + 1}] ${row.pkg} · ${page} · 原文(${LANG_LABEL[row.lang] ?? row.lang})` +
        `\n   ${sn}` +
        `\n   → 读整页上下文：kb_source(pkg="${row.pkg}", page=${row.page ?? 1})`
      );
    })
    .join("\n\n");
}

function renderSourcePage(ctx, config) {
  if (!ctx) return "没有这一段（检查 pkg 与 page）。";
  const head = `# ${ctx.pkg} · p.${ctx.page} 原文`;
  const body = ctx.rows
    .map((r) => {
      const mark = r.page === ctx.page ? "▍" : " ";
      const page = r.page != null ? `p.${r.page}` : "—";
      const text = String(r.text).replace(/\s+\n/g, "\n").trim();
      return `${mark} [${page}] ${text}`;
    })
    .join("\n\n");
  const tail = [
    "",
    "—— 以上是底本原文（本库不发布原文 PDF，只放已公开的抽文）。",
    "卡片层对着同一件事可能有更省事的说法：kb_search(query=…, layer=\"cards\")。",
  ].join("\n");
  return `${head}\n\n${body}\n${tail}`;
}

function renderZhHits(items, q) {
  if (!items.length)
    return "（译文层没有命中。译文是逐段对照底本译的中文，换成更朴素的词、或只留一个关键词再试。）";
  return items
    .map(({ row }, i) => {
      const pg = row.page != null ? ` · 原书 p.${row.page}` : "";
      const tier = row.tier ? ` · ${row.tier} 级` : "";
      const pid = String(row.paraId ?? "");
      // para 是每讲局部编号，会重复；para_id 才是全书唯一键。
      const read = pid
        ? `kb_zh(pkg="${row.pkg}", para_id="${pid}")`
        : `kb_zh(pkg="${row.pkg}", para=${row.para ?? 1})`;
      const aux =
        row.para == null
          ? ""
          : row.paraDup > 1
            ? `（本书 para=${row.para} 有 ${row.paraDup} 段，以 para_id 为准）`
            : `（para=${row.para}）`;
      return (
        `[${i + 1}] ${row.pkg} · 段 ${row.para ?? "?"} · ${row.env}${pg}${tier}` +
        `\n   ${zhSnippet(row.text, q, 220)}` +
        `\n   → 读前后文：${read}${aux}`
      );
    })
    .join("\n\n");
}
function renderCard(card, config) {
  const lines = [
    `${card.title}${card.title_en ? `  /  ${card.title_en}` : ""}`,
    `id: ${card.id}`,
    `作品: ${card.work}   类型: ${card.kind}${card.level ? `   层: ${card.level}` : ""}   可信度: ${trustLabel(card.status)}`,
    `页码: ${pnum(card)}`,
  ];
  if (Array.isArray(card.aliases) && card.aliases.length) lines.push(`别名: ${card.aliases.join(" / ")}`);
  if (Array.isArray(card.prereqs) && card.prereqs.length) lines.push(`前置: ${card.prereqs.join(", ")}`);
  if (Array.isArray(card.links) && card.links.length) {
    lines.push("关联:");
    for (const l of card.links.slice(0, 12)) {
      lines.push(`  · ${l.rel ?? "related"} → ${l.to ?? l.id ?? JSON.stringify(l)}`);
    }
  }
  if (card.summary) lines.push("", String(card.summary).trim());
  if (Array.isArray(card.sources) && card.sources.length) {
    lines.push("", "来源:");
    for (const s of card.sources.slice(0, 8)) {
      lines.push(`  · ${s?.grade ? `[${s.grade}] ` : ""}${String(s?.text ?? s?.ref ?? s).slice(0, 200)}`);
    }
  }
  if (card.evidence_quote) lines.push("", `证据引文：${String(card.evidence_quote).slice(0, 220)}`);
  if (card.terms) lines.push("", `术语：${JSON.stringify(card.terms).slice(0, 300)}`);
  if (card.review) lines.push("", `复核：${JSON.stringify(card.review).slice(0, 240)}`);
  if (card.caveat) lines.push("", `⚠ ${card.caveat}`);
  const root = config.pageRoots?.[card.work];
  if (root) lines.push("", `回源：${join(root, `p${String((card.pages ?? [0])[0] ?? 0).padStart(3, "0")}.png`)}`);

  return lines.join("\n");
}

// ---------- 插件 ----------

export function apply(ctx, rawConfig) {
  const config = normalizeConfig(rawConfig);
  const outSchema = {
    type: "object",
    additionalProperties: false,
    properties: {
      ok: { type: "boolean" },
      error: { type: "string" },
      text: { type: "string" },
      value: { type: "object", additionalProperties: true },
    },
  };
  const renderText = (_args, value) => [{ type: "text", text: value?.text ?? "(无输出)" }];

  const guarded = async (fn) => {
    try {
      const r = await fn();
      return typeof r === "string" ? { ok: true, text: r } : { ok: true, ...r };
    } catch (err) {
      if (err?.code === "NO_DATA") return { ok: false, text: err.message };
      return { ok: false, text: "知识库调用失败：" + (err?.message ?? err) };
    }
  };

  const searchTool = {
    name: "kb_search",
    description:
      "检索数译知识库：默认查资料卡（structure 化、带页码与可信度）；也可以查原文层（底本逐字文本，覆盖卡片还没做到的部分）。" +
      "layer=cards 只查卡片，layer=zh 只查中文译文，layer=source 只查原文，layer=both / all 三层都给。" +
      CONTRACT +
      "要定位到某书某节某定理（带原书页、可引用），用 kb_locate。",
    parameters: {
      type: "object",
      properties: {
        query: { type: "string", description: '关键词或术语，可中英混写（例："Hecke 特征层"、"Gromov-Witten"、"仿射 Grassmann"）。按空白分词；中文不切词也能查，中拉混写会自动拆开；词间默认 AND，命中不足时自动放宽并标注。' },
        layer: { type: "string", description: '查哪一层：cards（默认，资料卡）/ zh（中文译文）/ source（原文）/ both 或 all（三层都给）' },
        kind: { type: "string", description: "只查某一类卡：concept/theorem/proof/chain/example/term/errata/alignment/work/note" },
        work: { type: "string", description: "只查某一部作品，如 SY02-14 / glc / bdh" },
        level: { type: "string", description: "只查某一深度层：L0 名词 / L1 定义 / L2 定理 / L3 证明骨架 / L4 跨书论证链" },
        lang: { type: "string", description: "原文层限定语种：en / ja / zh / other" },
        env: { type: "string", description: "译文层限定段落类型：text/theorem/proof/definition/example/remark" },
        tier: { type: "string", description: "译文层限定等级：A / B" },
        include_draft: { type: "boolean", description: "卡片层是否包含未复核卡片（default false）。返回里会标“未复核”。" },
        limit: { type: "number", description: "每层返回条数上限，默认 6，最大 20" },
      },
      required: ["query"],
    },
    output: { schema: outSchema, render: renderText },
    timeoutMs: 15000,
    execute(args = {}) {
      const q = String(args.query ?? "").trim();
      if (!q) return { ok: false, text: "query 不能为空。" };
      // 术语级英→中：只换术语、删英文虚词，不碰公式，不做全文翻译。
      const bridge = bridgeQuery(q, getBridgeTerms(config));
      const eq = bridge.changed ? bridge.text : q;
      if (!queryTokens(eq).length) {
        return { ok: true, text: "（查询里只有疑问词/虚词，没有可检索的主题词。换成具体术语再试，例如「辛形式」「几何朗兰兹对应」。）" };
      }
      const rawLayer = String(args.layer ?? "").trim();
      const layer = ["cards", "source", "zh", "both", "all"].includes(rawLayer) ? rawLayer : "cards";
      const limit = Math.min(Math.max(Number(args.limit) || 6, 1), 20);
      const wantCards = layer === "cards" || layer === "both" || layer === "all";
      const wantZh = layer === "zh" || layer === "both" || layer === "all";
      const wantSrc = layer === "source" || layer === "both" || layer === "all";
      const multi = (wantCards ? 1 : 0) + (wantZh ? 1 : 0) + (wantSrc ? 1 : 0) > 1;
      return guarded(() => {
        const parts = [];
        if (wantCards) {
          const { idx } = getIndex(config);
          const items = search(idx, eq, {
            kind: args.kind,
            work: args.work,
            level: args.level,
            include_draft: !!args.include_draft,
            limit,
          });
          let hint = "";
          const onlyWork = items.length > 0 && items.every((x) => x.card.kind === "work");
          // 「弱」= 命中全落在摘要里，标题一个主题词都没有（说明只是边角提及）
          const qk = queryTokens(eq);
          const weak = items.length > 0 && !items.some((x) => {
            const t = String(x.card.title ?? "").toLowerCase();
            return qk.some((k) => t.includes(k));
          });
          if (!items.length || onlyWork || weak) {
            const bit = [];
            try {
              const { idx: zidx } = getZhIndex(config);
              if (zidx) {
                const n = searchZh(zidx, eq, { limit: 20 }).length;
                if (n) bit.push(`译文层有 ${n >= 20 ? "20+" : n} 段`);
              }
            } catch { /* 译文层缺失不影响卡片层 */ }
            try {
              const { idx: sidx } = getSourceIndex(config);
              if (sidx) {
                const n = searchSource(sidx, eq, { limit: 20 }).length;
                if (n) bit.push(`原文层有 ${n >= 20 ? "20+" : n} 段`);
              }
            } catch { /* 原文层缺失不影响卡片层 */ }
            const drafts = search(idx, eq, { include_draft: true, kind: args.kind, work: args.work, level: args.level, limit: 20 }).length;
            const tail = drafts ? `；另有 ${drafts} 张未复核卡，加 include_draft:true 可看` : "";
            if (bit.length) {
              hint += onlyWork
                ? `\n\n（提示：以上都是书级速览卡，还没有具体概念卡；${bit.join("，")}命中——加 layer="all" 看具体段落${tail}。）`
                : weak
                  ? `\n\n（提示：已核卡片里只有边角提及，还没有专门讲这个主题的卡；${bit.join("，")}命中——加 layer="all" 看具体段落${tail}。）`
                  : `\n\n（提示：${bit.join("，")}命中——加 layer="all" 一起看${tail}。）`;
            } else if (drafts && !onlyWork) {
              hint += `\n\n（提示：已核卡片没有命中，但有 ${drafts} 张未复核卡可能相关，加 include_draft:true 试试。）`;
            }
          }
          parts.push(
            multi ? `## 资料卡层（结构化结论，带页码与可信度）\n\n${renderHits(items, hint)}` : renderHits(items, hint),
          );
        }
        if (wantZh) {
          const { idx: zidx } = getZhIndex(config);
          if (!zidx) parts.push("译文层数据缺失（包内 data/zh 没有，也没找到 repo/01_corpus_zh）。");
          else {
            const items = searchZh(zidx, eq, {
              pkg: args.work && zidx.byPkg.has(String(args.work)) ? String(args.work) : undefined,
              env: args.env,
              tier: args.tier,
              limit,
            });
            parts.push(
              multi
                ? `## 译文层（我们自己的中文译文，覆盖最全）\n\n${renderZhHits(items, eq)}`
                : renderZhHits(items, eq),
            );
          }
        }
        if (wantSrc) {
          const { idx: sidx } = getSourceIndex(config);
          if (!sidx) parts.push("原文层数据缺失（包内 data/src 没有，也没找到 repo/01_corpus_src）。");
          else {
            const items = searchSource(sidx, eq, {
              lang: args.lang,
              pkg: args.work && sidx.byPkg.has(String(args.work)) ? String(args.work) : undefined,
              limit,
            });
            parts.push(
              multi
                ? `## 原文层（底本逐字文本，卡片没覆盖的地方看这里）\n\n${renderSourceHits(items)}`
                : renderSourceHits(items),
            );
          }
        }
        const body = parts.join("\n\n");
        const note = bridge.matched.length
          ? `> 英文术语已桥接：${bridge.matched.map((m) => `${m.en} → ${m.zh}`).join("；")}\n\n`
          : "";
        return {
          text: note + body,
          value: { query: q, effective_query: eq, matched_terms: bridge.matched },
        };
      });
    },
  };

  const sourceTool = {
    name: "kb_source",
    description:
      "读底本原文的整页上下文（默认前后各 2 段）。资料卡说“某书 p.12 讲了 X”时，用这个把那一页原文调出来自己核一遍；" +
      "也可以只给 pkg + query，会自动找最相关的一页。只覆盖仓库已公开的原文抽文（不是全书）。",
    parameters: {
      type: "object",
      properties: {
        pkg: { type: "string", description: "工程/作品编号，如 SY02-15、SEM-9407087（用 kb_search layer=source 找）" },
        page: { type: "number", description: "页码（底本 PDF 页）。省略时按 query 自动选页" },
        query: { type: "string", description: "只给 pkg 时用来定位最相关页面的关键词" },
        around: { type: "number", description: "上下文段数，默认 2，最大 6" },
      },
      required: ["pkg"],
    },
    output: { schema: outSchema, render: renderText },
    timeoutMs: 15000,
    execute(args = {}) {
      const pkg = String(args.pkg ?? "").trim();
      if (!pkg) return { ok: false, text: "pkg 不能为空。" };
      const around = Math.min(Math.max(Number(args.around) || 2, 0), 6);
      return guarded(() => {
        const { idx: sidx, source } = getSourceIndex(config);
        if (!sidx) return "原文层数据缺失（包内 data/src 没有，也没找到 repo/01_corpus_src）。";
        if (!sidx.byPkg.has(pkg)) {
          const have = pkgList(sidx);
          return `原文层没有工程 ${pkg}。目前有原文的 ${have.length} 个工程：${have.join(", ")}`;
        }
        const page = Number.isFinite(Number(args.page))
          ? Number(args.page)
          : bestPageFor(sidx, pkg, String(args.query ?? ""));
        const ctx = pageContext(sidx, pkg, page, around);
        if (!ctx) return `${pkg} 没有 p.${page} 这一段。`;
        return renderSourcePage(ctx, config);
      });
    },
  };

  const zhTool = {
    name: "kb_zh",
    description:
      "读中文译文的某一段及前后文（默认前后各 2 段）。只知道工程编号时可给 query，自动在这一部里找最相关的一段。" +
      "para 是每讲局部编号，跨讲会重复；已知 para_id 时优先用它精确取段。" +
      "与 kb_source 的区别：kb_source 回到底本原文，kb_zh 看我们自己译成中文的对应段落。",
    parameters: {
      type: "object",
      properties: {
        pkg: { type: "string", description: "工程编号，如 SY01-07（用 kb_search layer=zh 找）" },
        para: { type: "number", description: "段号（每讲局部编号，可能重复；重复时会列出候选）" },
        para_id: { type: "string", description: "全书唯一段 id（kb_search layer=zh 的页脚给出），优先于 para" },
        query: { type: "string", description: "不给 para / para_id 时，用它在这一部里找最相关的一段" },
        around: { type: "number", description: "前后各取几段，默认 2，最大 6" },
      },
      required: ["pkg"],
    },
    output: { schema: outSchema, render: renderText },
    timeoutMs: 15000,
    execute(args = {}) {
      const pkg = String(args.pkg ?? "").trim();
      if (!pkg) return { ok: false, text: "pkg 不能为空。" };
      const around = Math.min(Math.max(Number(args.around) || 2, 0), 6);
      return guarded(() => {
        const { idx } = getZhIndex(config);
        if (!idx) return "译文层数据缺失（包内 data/zh 没有，也没找到 repo/01_corpus_zh）。";
        if (!idx.byPkg.has(pkg)) return `没有这个工程的译文：${pkg}（用 kb_search(layer="zh") 找工程编号）`;
        const paraId = String(args.para_id ?? "").trim();
        let para = args.para != null && Number.isFinite(Number(args.para)) ? Number(args.para) : null;
        let ctx = null;

        if (paraId) {
          ctx = paraContext(idx, pkg, null, around, paraId);
          if (!ctx) return `没有这一段：${pkg} para_id=${paraId}`;
        } else {
          if (para == null) {
            const q2 = String(args.query ?? "").trim();
            if (!q2) return "要么给 para / para_id，要么给 query。";
            const best = bestPara(idx, pkg, q2);
            if (!best) return `${pkg} 里没有命中「${q2}」的段落。`;
            // best 是行对象：有 para_id 就精确读，避免 query 命中的段在同号里被覆盖。
            ctx = best.paraId
              ? paraContext(idx, pkg, null, around, best.paraId)
              : paraContext(idx, pkg, best.para, around);
          } else {
            ctx = paraContext(idx, pkg, para, around);
          }
        }
        if (!ctx) return `没有这一段：${pkg} 段 ${para ?? paraId}`;

        if (ctx.ambiguous) {
          const rows = ctx.candidates.map((i) => idx.rows[i]);
          const first = rows.find((r) => r.page != null) ?? rows[0];
          const lines = [
            `# ${pkg} · 段 ${ctx.para} 不唯一（本书有 ${rows.length} 段同号）`,
            "",
            "`para` 是每讲/每个源文件里的局部段号，跨讲会重复；旧版按后写覆盖，读到的可能不是你要的那段。请改用全书唯一的 `para_id`：",
            "",
            ...rows.map(
              (r) =>
                `- para_id=${r.paraId || "?"} · 原书 p.${r.page ?? "?"} · ${r.file || "?"} · ${r.env} · ${oneLine(r.text, 60)}`,
            ),
            "",
            `→ 读其中一段：kb_zh(pkg="${pkg}", para_id="${first.paraId || ""}")`,
          ];
          return lines.join("\n");
        }

        const centerRow = ctx.span[ctx.centerOffset] ?? idx.rows[ctx.center];
        const idText = centerRow.paraId || String(centerRow.para ?? "?");
        const bits = [];
        if (centerRow.para != null) bits.push(`para=${centerRow.para}`);
        if (centerRow.page != null) bits.push(`原书 p.${centerRow.page}`);
        const within = bits.length ? `${bits.join("，")}，` : "";
        const head = `# ${pkg} · 段 ${idText} 中文译文（${within}前后各 ${around} 段）`;
        const body = ctx.span
          .map((r, k) => {
            const mark = k === ctx.centerOffset ? "▍" : " ";
            const meta = `[段 ${r.para ?? "?"}${r.paraId ? ` · id ${r.paraId}` : ""} · ${r.env}${
              r.tier ? ` · ${r.tier} 级` : ""
            }${r.page != null ? ` · 原书 p.${r.page}` : ""}]`;
            return `${mark} ${meta}\n${String(r.text).trim()}`;
          })
          .join("\n\n");
        const tail = [
          "",
          '—— 以上是本库自己的中文译文。想核对底本原话：kb_source(pkg, page)；想找结构化结论：kb_search(layer="cards")。',
        ].join("\n");
        return `${head}\n\n${body}\n${tail}`;
      });
    },
  };


  const cardTool = {
    name: "kb_card",
    description: "读一张资料卡的全文（依赖、来源、证据引文、caveat）以及它的回源信息。" + CONTRACT,
    parameters: {
      type: "object",
      properties: { id: { type: "string", description: "卡片 id，如 SY01-26.MS-05 或 glc.concept.hecke-eigensheaf-oper" } },
      required: ["id"],
    },
    output: { schema: outSchema, render: renderText },
    timeoutMs: 15000,
    execute(args = {}) {
      const id = String(args.id ?? "").trim();
      if (!id) return { ok: false, text: "id 不能为空。" };
      return guarded(() => {
        const { idx } = getIndex(config);
        const card = cardById(idx, id);
        return card ? renderCard(card, config) : `没有这张卡：${id}（用 kb_search 找 id）`;
      });
    },
  };

  const briefTool = {
    name: "kb_brief",
    description:
      "生成“阅读前置包”：动笔翻译/精读一部新书之前，先看我们已经入库的相关卡片（跨书线索）。" +
      "传 work=已入库作品编号，或 query=新书主题。结果仍是线索，不是结论。" + CONTRACT,
    parameters: {
      type: "object",
      properties: {
        work: { type: "string", description: "已入库作品编号，如 SY02-08 / glc" },
        query: { type: "string", description: "新书主题关键词（work 为空时用）" },
        limit: { type: "number", description: "最多列几张，默认 10" },
      },
      required: [],
    },
    output: { schema: outSchema, render: renderText },
    timeoutMs: 15000,
    execute(args = {}) {
      const limit = Math.min(Math.max(Number(args.limit) || 10, 1), 30);
      const work = String(args.work ?? "").trim();
      const query = String(args.query ?? "").trim();
      return guarded(() => {
        const { idx } = getIndex(config);
        if (work) {
          const own = idx.docs.filter((d) => String(d.card.work) === work).map((d) => d.card);
          if (!own.length) return `库里没有作品 ${work}。已有作品：${[...worksOf(idx).keys()].slice(0, 40).join(", ")}`;
          const ranked = own
            .slice()
            .sort(
              (a, b) =>
                (STATUS_W[b.status] ?? 0) - (STATUS_W[a.status] ?? 0) ||
                String(a.kind).localeCompare(String(b.kind)) ||
                String(a.title).localeCompare(String(b.title)),
            )
            .slice(0, limit);
          const cross = crossBook(idx, own.slice(0, 40), work, Math.max(6, Math.floor(limit / 2)));
          return [
            `# 阅读前置包：${work}（已入库作品）`,
            "",
            `本作品已入库 ${own.length} 张卡，按可信度排序取前 ${ranked.length} 张：`,
            "",
            renderHits(ranked.map((card) => ({ card }))),
            "",
            "## 跨书线索（别的作品里可能讲过同一件事）",
            "",
            cross.length ? renderHits(cross) : "_没有找到跨书线索。_",
          ].join("\n");
        }
        if (!query) return "请给 work 或 query 之一。";
        const hits = search(idx, query, { limit, include_draft: false });
        return [
          `# 阅读前置包：${query}`,
          "",
          hits.length
            ? renderHits(hits)
            : "_库里没有已核卡片覆盖这个主题。可以换关键词，或先补卡片（kb/cards）再把数据打进插件。_",
        ].join("\n");
      });
    },
  };

  const clip = (s, max) => {
    const t = String(s ?? "").trim();
    return t.length > max ? `${t.slice(0, max)}\n…（已截断，共 ${t.length} 字）` : t;
  };

  const pickFn = (eng, name) => {
    const fn = eng?.mod?.units?.[name] ?? eng?.mod?.locate?.[name];
    return typeof fn === "function" ? fn : null;
  };

  const locateTool = {
    name: "kb_locate",
    description:
      "知识定位器：把一句困惑定位到「某书·某节·某定理·原书某页」。返回可直接引用的 cite、原文摘录 excerpt、为什么是它的 why、读懂它缺的预备 needs。" +
      "定位不到会明确说 located:false 并给低置信候选，不硬凑。先看目录可用 kb_outline。",
    parameters: {
      type: "object",
      properties: {
        question: { type: "string", description: '你要弄明白的问题，中文或英文都行（例："全忠实函子跟积分变换是什么关系？"）' },
        work: { type: "string", description: "限定作品编号，如 SY08-02（可省略）" },
        kind: { type: "string", description: "限定单元类型：definition/theorem/lemma/proposition/corollary/proof/text/section 等（可省略）" },
        limit: { type: "number", description: "返回几条定位，默认 5，最大 10" },
      },
      required: ["question"],
    },
    output: { schema: outSchema, render: renderText },
    timeoutMs: 20000,
    execute(args = {}) {
      const q = String(args.question ?? "").trim();
      if (!q) return { ok: false, text: "question 不能为空。" };
      const limit = Math.min(Math.max(Number(args.limit) || 5, 1), 10);
      const requestedWork = String(args.work ?? "").trim();
      const alias = aliasOf(requestedWork);
      return (async () => {
        const eng = await getEngine(config);
        if (!eng.ok) return engineUnavailable(eng);
        const fn = pickFn(eng, "locate");
        if (!fn) return { ok: false, text: "知识定位引擎缺少 locate() 接口。" };
        let loc;
        try {
          loc = await fn(eng.mod.kb, { question: q, work: requestedWork || undefined, kind: args.kind, limit });
        } catch (err) {
          const msg = String(err?.message ?? err);
          return { ok: false, text: `定位失败（引擎内部错误）：${msg}`, value: { ok: false, error_code: "LOCATE_FAILED", error: msg } };
        }
        if (!loc || typeof loc !== "object") {
          return { ok: true, text: "定位引擎没有返回结果。", value: { ok: true, located: false, locators: [] } };
        }
        let text = renderLocate(q, loc, limit);
        const value = {
          ok: true,
          ...loc,
          ...(alias ? { requested_work: requestedWork, alias_of: alias } : {}),
        };
        // 别名目标只有卡片、没有知识单元时，别只说「没有作品」：指出卡片层在哪。
        if (alias && !loc.located && /没有作品/.test(String(loc.note ?? ""))) {
          try {
            const { idx } = getIndex(config);
            const cards = idx.docs.filter((d) => String(d.card.work) === (alias || requestedWork));
            if (cards.length) {
              text += `\n\n> ${requestedWork} → ${alias}：单元层没有 ${alias}，但卡片层有 ${cards.length} 张卡；可用 kb_search(query=…, work="${alias}") 或 kb_card(id=…)。`;
              value.card_hits = cards.length;
            }
          } catch {
            /* 卡片层缺失不影响定位结果 */
          }
        }
        return { ok: true, text, value };
      })();
    },
  };

  const getUnitTool = {
    name: "kb_get_unit",
    description:
      "取一个知识单元的全文：陈述、原书页、TeX 源码位置、引用关系（先修/被引用/证明）、相邻编号陈述，以及已对齐的译文段。" +
      "uid 从 kb_locate 拿；也可以不给 uid，用 work + number 或 work + section 找。",
    parameters: {
      type: "object",
      properties: {
        uid: { type: "string", description: '单元 uid，如 "SY08-02:3.2:theorem:3.2.1"（kb_locate 返回）' },
        work: { type: "string", description: "作品编号，如 SY08-02（没有 uid 时用）" },
        number: { type: "string", description: '原生编号，如 "3.2.1"（配 work 使用）' },
        section: { type: "string", description: '章节号，如 "3.2"（配 work 使用，取该节第一个单元）' },
      },
      required: [],
    },
    output: { schema: outSchema, render: renderText },
    timeoutMs: 20000,
    execute(args = {}) {
      const uid = String(args.uid ?? "").trim();
      const requestedWork = String(args.work ?? "").trim();
      const work = aliasOf(requestedWork) || requestedWork;
      const number = String(args.number ?? "").trim();
      const section = String(args.section ?? "").trim();
      if (!uid && !(work && (number || section))) {
        return { ok: false, text: "给 uid，或给 work + number / work + section。" };
      }
      return (async () => {
        const eng = await getEngine(config);
        if (!eng.ok) return engineUnavailable(eng);
        const getUnit = pickFn(eng, "getUnit");
        const neighbors = pickFn(eng, "neighbors");
        if (!getUnit) return { ok: false, text: "知识定位引擎缺少 getUnit() 接口。" };
        const query = uid ? { uid } : number ? { work, number } : { work, section };
        const label = uid || (number ? `${work} ${number}` : `${work} §${section}`);
        let unit;
        try {
          unit = await getUnit(eng.mod.kb, query);
        } catch (err) {
          const msg = String(err?.message ?? err);
          return { ok: false, text: `取单元失败：${msg}`, value: { ok: false, error_code: "GET_UNIT_FAILED", error: msg } };
        }
        if (!unit) {
          return { ok: true, text: `没有这个单元：${label}`, value: { ok: true, unit: null, query } };
        }
        let nb = null;
        if (neighbors) {
          try {
            nb = await neighbors(eng.mod.kb, unit.uid, "all");
          } catch {
            nb = null;
          }
        }
        const zh = zhSnippetsForUnit(config, unit);
        const value = { ok: true, unit, neighbors: nb, zh };
        return { ok: true, text: renderUnit(unit, nb, zh), value };
      })();
    },
  };

  const outlineTool = {
    name: "kb_outline",
    description:
      "看一部作品的目录骨架：章、节、节下显式编号的定理/定义，以及原书页范围与单元数。先看骨架再 kb_locate，比直接搜更稳。",
    parameters: {
      type: "object",
      properties: {
        work: { type: "string", description: "作品编号，如 SY08-02" },
        depth: { type: "number", description: "展开到第几层，默认 2，最大 6" },
        numbers_only: { type: "boolean", description: "只列带显式编号的条目，默认 false" },
      },
      required: ["work"],
    },
    output: { schema: outSchema, render: renderText },
    timeoutMs: 20000,
    execute(args = {}) {
      const requested = String(args.work ?? "").trim();
      if (!requested) return { ok: false, text: "work 不能为空。" };
      const alias = aliasOf(requested);
      const work = alias || requested;
      const depth = Math.min(Math.max(Number(args.depth) || 2, 1), 6);
      const numbersOnly = Boolean(args.numbers_only);
      return (async () => {
        const eng = await getEngine(config);
        if (!eng.ok) return engineUnavailable(eng);
        const outline = pickFn(eng, "outline");
        if (!outline) return { ok: false, text: "知识定位引擎缺少 outline() 接口。" };
        if (!eng.mod.kb?._byWork?.has(work)) {
          let cards = 0;
          try {
            const { idx } = getIndex(config);
            cards = idx.docs.filter((d) => String(d.card.work) === work).length;
          } catch {
            cards = 0;
          }
          const have = (eng.mod.kb?.works ?? []).map((w) => w.work);
          const text = cards
            ? `库里没有作品 ${work} 的知识单元（kb_outline 只看单元层）；卡片层有 ${cards} 张 ${work} 的卡片，可用 kb_search(work="${work}") 看。`
            : `库里没有作品 ${work}。已有作品：${have.slice(0, 40).join("、")}${have.length > 40 ? " 等" : ""}`;
          return {
            ok: true,
            text,
            value: {
              ok: true,
              work,
              requested_work: requested,
              alias_of: alias,
              depth,
              numbers_only: numbersOnly,
              tree: [],
              counts: { chapters: 0, sections: 0, units: 0 },
            },
          };
        }
        let tree;
        try {
          tree = await outline(eng.mod.kb, work, { depth, numbersOnly });
        } catch (err) {
          const msg = String(err?.message ?? err);
          return { ok: false, text: `取目录失败：${msg}`, value: { ok: false, error_code: "OUTLINE_FAILED", error: msg } };
        }
        const raw = Array.isArray(tree) ? tree : (tree?.children ?? tree?.tree ?? tree?.sections ?? []);
        const isNum = (n) => /^\d+$/.test(String(n?.num ?? n?.number ?? ""));
        const nodes = [...raw].sort((a, b) => Number(isNum(b)) - Number(isNum(a)));
        const title = tree?.work_title ?? tree?.title ?? work;
        const counts = outlineCounts(nodes);
        const head = [
          `# ${alias ? `${requested} → ${work}` : work}${title && title !== work ? `《${title}》` : ""} 目录`,
          "",
          `章 ${counts.chapters} · 节 ${counts.sections} · 单元 ${counts.units}（depth=${depth}${numbersOnly ? " / numbers_only" : ""}）`,
          "",
        ];
        const body = nodes.length ? renderOutlineTree(nodes).join("\n") : "_目录为空（该作品可能没有章节结构）。_";
        return {
          ok: true,
          text: [...head, body].join("\n"),
          value: {
            ok: true,
            work,
            requested_work: requested,
            alias_of: alias,
            title,
            depth,
            numbers_only: numbersOnly,
            tree,
            counts,
          },
        };
      })();
    },
  };

  const neighborsTool = {
    name: "kb_neighbors",
    description: "看一个知识单元的邻居：它用到的（先修）、用到它的（被引用）、它的证明，以及相邻的上一条/下一条编号陈述。用来决定「还该读什么」。",
    parameters: {
      type: "object",
      properties: {
        uid: { type: "string", description: "单元 uid（kb_locate / kb_get_unit 返回）" },
        dir: {
          type: "string",
          enum: ["all", "uses", "usedBy", "proof", "prev", "next"],
          description: "只看某一方向：all（默认）/ uses 先修 / usedBy 被引用 / proof 证明 / prev 前一条陈述 / next 后一条陈述",
        },
      },
      required: ["uid"],
    },
    output: { schema: outSchema, render: renderText },
    timeoutMs: 20000,
    execute(args = {}) {
      const uid = String(args.uid ?? "").trim();
      if (!uid) return { ok: false, text: "uid 不能为空。" };
      const dir = String(args.dir ?? "all").trim() || "all";
      return (async () => {
        const eng = await getEngine(config);
        if (!eng.ok) return engineUnavailable(eng);
        const neighbors = pickFn(eng, "neighbors");
        if (!neighbors) return { ok: false, text: "知识定位引擎缺少 neighbors() 接口。" };
        let nb;
        try {
          nb = await neighbors(eng.mod.kb, uid, dir);
        } catch (err) {
          const msg = String(err?.message ?? err);
          return { ok: false, text: `取邻居失败：${msg}`, value: { ok: false, error_code: "NEIGHBORS_FAILED", error: msg } };
        }
        if (!nb) return { ok: true, text: `没有这个单元：${uid}`, value: { ok: true, uid, neighbors: null } };
        return { ok: true, text: renderNeighbors(eng.mod.kb, uid, nb, dir), value: { ok: true, uid, dir, neighbors: nb } };
      })();
    },
  };

  const statsTool = {
    name: "kb_stats",
    description:
      "知识库现状：卡片数 / 可信度分布 / 各作品规模 / 带页码比例。用来判断某本书的卡是否可信、是否值得先补校。",
    parameters: { type: "object", properties: {}, required: [] },
    output: { schema: outSchema, render: renderText },
    timeoutMs: 15000,
    execute() {
      return (async () => {
        try {
          const { idx, dir, source, repo, stamp } = getIndex(config);
        const cards = idx.docs.map((d) => d.card);
        const by = (fn) => {
          const m = new Map();
          for (const c of cards) m.set(fn(c) ?? "?", (m.get(fn(c) ?? "?") ?? 0) + 1);
          return [...m.entries()].sort((a, b) => b[1] - a[1]);
        };
        const pages = cards.filter((c) => Array.isArray(c.pages) && c.pages.length).length;
        const withSrc = cards.filter((c) => Array.isArray(c.sources) && c.sources.length).length;
        const lines = [
          `库：${dir}`,
          `来源：${source === "bundled" ? "包内自带数据（data/cards）" : `外部仓库 ${repo}`}` +
            ` · ${stamp?.files ?? "?"} 个文件 · ${((stamp?.bytes ?? 0) / 1048576).toFixed(1)} MB`,
          "",
          `共 ${cards.length} 张卡 / ${worksOf(idx).size} 部作品`,
          "",
          "== 可信度 ==",
          ...by((c) => c.status).map(([k, v]) => `  ${String(k).padEnd(10)} ${v}   ${trustLabel(k)}`),
          "",
          "== 类型 ==",
          ...by((c) => c.kind).map(([k, v]) => `  ${String(k).padEnd(10)} ${v}`),
          "",
          `带页码（可回溯）：${pages}   带来源：${withSrc}`,
          "",
          "== 卡片最多的 12 部作品 ==",
          ...[...worksOf(idx).entries()]
            .sort((a, b) => b[1] - a[1])
            .slice(0, 12)
            .map(([w, n]) => `  ${String(w).padEnd(14)} ${n}`),
        ];
        const drafts = cards.filter((c) => c.status === "draft").length;
        if (drafts) lines.push("", `未复核（draft）：${drafts} 张 —— 默认不会被检索到，需 include_draft。`);

        // 原文层
        const { idx: sidx, dir: sdir, source: ssource } = getSourceIndex(config);
        if (sidx) {
          const st = sourceStats(sidx);
          const langs = [...st.langs.entries()]
            .sort((a, b) => b[1] - a[1])
            .map(([k, v]) => `${LANG_LABEL[k] ?? k} ${v}`)
            .join(" · ");
          lines.push(
            "",
            "== 原文层（底本逐字文本）==",
            `来源：${ssource === "bundled" ? "包内自带数据（data/src）" : `外部仓库 ${sdir}`}`,
            `共 ${st.total} 段 / ${st.pkgs.size} 个工程 / ${(st.chars / 1e6).toFixed(1)}M 字符 · ${langs}`,
            "检索：kb_search(layer=\"source\") / 读页：kb_source(pkg, page)",
            "",
            "原文段落最多的 10 个工程：",
            ...[...st.pkgs.entries()]
              .sort((a, b) => b[1].paras - a[1].paras)
              .slice(0, 10)
              .map(([p, e]) => `  ${String(p).padEnd(14)} ${String(e.paras).padStart(5)} 段 · ${e.pages.size} 页`),
          );
        } else {
          lines.push("", "== 原文层 ==", "未安装原文数据（包内 data/src 缺失）。卡片层不受影响。");
        }
        // 译文层
        const { idx: zidx, dir: zdir, source: zsource } = getZhIndex(config);
        if (zidx) {
          const zt = zhStats(zidx);
          const envs = [...zt.envs.entries()]
            .sort((a, b) => b[1] - a[1])
            .slice(0, 6)
            .map(([k, v]) => `${k} ${v}`)
            .join(" · ");
          lines.push(
            "",
            "== 译文层（我们自己的中文译文）==",
            `来源：${zsource === "bundled" ? "包内自带数据（data/zh）" : `外部仓库 ${zdir}`}`,
            `共 ${zt.paragraphs} 段 / ${zt.projects} 个工程 / ${(zt.chars / 1e4).toFixed(1)} 万汉字 · 带页码 ${zt.pages} 页`,
            `段落类型：${envs}`,
            '检索：kb_search(layer="zh") / 读前后文：kb_zh(pkg, para)',
          );
        } else {
          lines.push("", "== 译文层 ==", "未安装译文数据（包内 data/zh 缺失）。卡片层不受影响。");
        }

        let v2;
        try {
          v2 = await collectEngineStats(config);
        } catch (err) {
          v2 = {
            ok: false,
            code: "ENGINE_LOAD_FAILED",
            error: String(err?.message ?? err),
            text: `知识单元层统计失败：${err?.message ?? err}`,
          };
        }
        const vlines = ["", "== 知识单元层（v2 定位器）=="];
        if (!v2.ok) {
      vlines.push(v2.text ?? "未就绪（没有 units.jsonl(.gz) 或 B 的 lib 缺失）。");
        } else {
          const warnLine = `构建告警：${v2.build_warnings == null ? "未找到 build_report.json（未统计）" : `${v2.build_warnings} 条`}`;
          const dataLine = `数据：${v2.kb_dir}（${v2.source === "bundled" ? "包内 data/kb" : v2.source === "out" ? "out/ 原型产物" : "外部仓库"}）`;
          if (v2.loaded === false) {
            vlines.push(
              `单元：${v2.units ?? "?"} 个 / ${v2.works ?? "?"} 部作品 / 带编号 ${v2.numbered ?? "?"} / 带页 ${v2.paged ?? "?"}（build_report 统计）`,
              warnLine,
              "加载：尚未加载（按需：首次 kb_locate / kb_get_unit 时加载，约 3 秒） · 查询：未测",
              dataLine,
              "定位入口：kb_locate(question) / kb_outline(work) / kb_get_unit(uid)",
            );
          } else {
            vlines.push(
              `单元：${v2.units} 个 / ${v2.works} 部作品 / 带编号 ${v2.numbered} / 带页 ${v2.paged}`,
              warnLine,
              `加载：${v2.load_ms} ms（本进程首次） · 查询 warm p50：${v2.query_ms == null ? "未测" : `${v2.query_ms} ms`}`,
              dataLine,
              "定位入口：kb_locate(question) / kb_outline(work) / kb_get_unit(uid)",
            );
          }
          if (v2.warnings.length) vlines.push("最近告警：", ...v2.warnings.map((w) => `  - ${oneLine(w, 200)}`));
        }
        return {
          ok: true,
          text: [...lines, ...vlines].join("\n"),
          value: { ok: true, cards: cards.length, ...v2 },
        };
        } catch (err) {
          if (err?.code === "NO_DATA") return { ok: false, text: err.message };
          return { ok: false, text: "知识库调用失败：" + (err?.message ?? err) };
        }
      })();
    },
  };

  ctx.effect(() => ctx.tools.register(searchTool), "dsh-kb: tool kb_search");
  ctx.effect(() => ctx.tools.register(sourceTool), "dsh-kb: tool kb_source");
  ctx.effect(() => ctx.tools.register(zhTool), "dsh-kb: tool kb_zh");
  ctx.effect(() => ctx.tools.register(cardTool), "dsh-kb: tool kb_card");
  ctx.effect(() => ctx.tools.register(briefTool), "dsh-kb: tool kb_brief");
  ctx.effect(() => ctx.tools.register(locateTool), "dsh-kb: tool kb_locate");
  ctx.effect(() => ctx.tools.register(getUnitTool), "dsh-kb: tool kb_get_unit");
  ctx.effect(() => ctx.tools.register(outlineTool), "dsh-kb: tool kb_outline");
  ctx.effect(() => ctx.tools.register(neighborsTool), "dsh-kb: tool kb_neighbors");
  ctx.effect(() => ctx.tools.register(statsTool), "dsh-kb: tool kb_stats");
}
