#!/usr/bin/env node
/**
 * dsh-kb 验收脚本 v1.0（设计 §5 A1–A10 + 旧工具回归 + 确定性 + 性能）
 *
 * 用法：
 *   node tests/acceptance.mjs            # 全量
 *   node tests/acceptance.mjs --json     # 额外输出一份机器可读结果
 *
 * 约定（重要）：
 *   - PASS：真的满足断言；
 *   - FAIL：有数据/引擎，但结果不满足——退出码 1；
 *   - SKIP：A 的产物或 B 的模块还没交付，明确打印原因，不计入 FAIL。
 *   退出码非 0 只允许因为真实 FAIL，绝不把 SKIP 当通过。
 */
import { existsSync, readFileSync, readdirSync } from "node:fs";
import { homedir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const ROOT = resolve(HERE, "..");
const OLD_ROOT = join(homedir(), ".dsh", "profiles", "desktop", "node_modules", "dsh-kb");

const results = [];
let fatal = null;

class SkipError extends Error {}
const skip = (msg) => {
  throw new SkipError(msg);
};
const assert = (cond, msg) => {
  if (!cond) throw new Error(msg);
};
const eq = (actual, expected, msg) => {
  if (actual !== expected) throw new Error(`${msg}（实际 ${JSON.stringify(actual)}，期望 ${JSON.stringify(expected)}）`);
};
const contains = (haystack, needle, msg) => {
  if (!String(haystack ?? "").includes(needle)) throw new Error(`${msg}（没找到 ${JSON.stringify(needle)}）`);
};

async function run(name, fn) {
  const t0 = performance.now();
  try {
    await fn();
    results.push({ name, status: "PASS", ms: Math.round(performance.now() - t0) });
    console.log(`[PASS] ${name}  (${Math.round(performance.now() - t0)} ms)`);
  } catch (err) {
    const ms = Math.round(performance.now() - t0);
    if (err instanceof SkipError) {
      results.push({ name, status: "SKIP", reason: err.message, ms });
      console.log(`[SKIP] ${name}  —— ${err.message}`);
    } else {
      results.push({ name, status: "FAIL", reason: String(err?.message ?? err), ms });
      console.log(`[FAIL] ${name}  —— ${err?.message ?? err}`);
    }
  }
}

/** 注册一个包里的全部工具，返回 name -> tool */
async function loadPlugin(pkgRoot) {
  const entry = pathToFileURL(join(pkgRoot, "lib", "index.js")).href + `?v=${Date.now()}`;
  const mod = await import(entry);
  assert(typeof mod.apply === "function", `${pkgRoot} 没有导出 apply()`);
  const tools = new Map();
  const ctx = {
    effect(fn) {
      if (typeof fn === "function") fn();
    },
    tools: {
      register(tool) {
        tools.set(tool.name, tool);
      },
    },
  };
  await mod.apply(ctx, {});
  return tools;
}

async function call(tools, name, args = {}) {
  const tool = tools.get(name);
  assert(tool, `工具 ${name} 没有注册`);
  const out = await tool.execute(args);
  assert(out && typeof out === "object", `${name} 没有返回对象`);
  return out;
}

function knownCardId() {
  const dir = join(ROOT, "data", "cards");
  assert(existsSync(dir), `缺卡片数据：${dir}`);
  for (const f of readdirSync(dir).sort()) {
    if (!f.endsWith(".jsonl")) continue;
    for (const line of readFileSync(join(dir, f), "utf8").split(/\r?\n/)) {
      if (!line.trim()) continue;
      try {
        const c = JSON.parse(line);
        if (c.id) return c.id;
      } catch {
        /* 跳过坏行 */
      }
    }
  }
  throw new Error("卡片数据里找不到任何 id");
}

const KB_CANDIDATES = [join(ROOT, "data", "kb"), join(ROOT, "out", "kb"), join(ROOT, "out")];

function findKbDir() {
  for (const dir of KB_CANDIDATES) {
    if (!existsSync(dir)) continue;
    if (existsSync(join(dir, "units.jsonl")) || existsSync(join(dir, "units.jsonl.gz"))) return dir;
    try {
      if (readdirSync(dir).some((f) => f.endsWith(".units.jsonl") || f.endsWith(".units.jsonl.gz"))) return dir;
    } catch {
      /* 忽略 */
    }
  }
  return null;
}

function bLibs() {
  return ["units.js", "intent.js", "locate.js", "cite.js"].map((f) => ({
    file: f,
    ok: existsSync(join(ROOT, "lib", f)),
  }));
}

function median(xs) {
  const a = [...xs].sort((x, y) => x - y);
  return a[Math.floor(a.length / 2)];
}

async function main() {
  console.log("dsh-kb 验收 v1.0（知识定位器）");
  console.log(`Node ${process.version} · 包根 ${ROOT}`);
  const kbDir = findKbDir();
  const libs = bLibs();
  const libReady = libs.every((x) => x.ok);
  console.log(`知识单元数据：${kbDir ?? "未就绪（data/kb、out/kb、out 均无 units.jsonl）"}`);
  console.log(`B 模块：${libReady ? "就绪" : "缺失 " + libs.filter((x) => !x.ok).map((x) => x.file).join(" / ")}`);
  console.log("");

  const tools = await loadPlugin(ROOT);
  // 对照基准必须是改造前的 v0.4.x；装成 v1.0 后再跑就不能拿自己跟自己比。
  let oldVersion = null;
  try {
    oldVersion = JSON.parse(readFileSync(join(OLD_ROOT, "package.json"), "utf8")).version;
  } catch {}
  const oldTools =
    existsSync(join(OLD_ROOT, "lib", "index.js")) && String(oldVersion ?? "").startsWith("0.")
      ? await loadPlugin(OLD_ROOT)
      : null;
  if (oldVersion) console.log(`旧包对照基准：v${oldVersion}${oldTools ? "" : "（不是 0.x，跳过逐字对照）"}`);

  // ---------- 结构 ----------
  await run("C0 包结构与 10 个工具注册", async () => {
    const expected = [
      "kb_search",
      "kb_source",
      "kb_zh",
      "kb_card",
      "kb_brief",
      "kb_locate",
      "kb_get_unit",
      "kb_outline",
      "kb_neighbors",
      "kb_stats",
    ];
    for (const name of expected) assert(tools.has(name), `缺工具 ${name}`);
    eq(tools.size, expected.length, "注册的工具数量不对");
    for (const [name, tool] of tools) {
      assert(tool.description && tool.description.length > 10, `${name} 没有像样的 description`);
      assert(tool.parameters?.type === "object", `${name} parameters 不是 object schema`);
      assert(tool.output?.schema, `${name} 没有 output.schema`);
      assert(typeof tool.output.render === "function", `${name} 没有 output.render`);
      assert(Number.isFinite(tool.timeoutMs), `${name} 没有 timeoutMs`);
    }
    const searchDesc = tools.get("kb_search").description;
    contains(searchDesc, "kb_locate", "kb_search description 末尾没提示 kb_locate");
  });

  // ---------- 旧工具回归 ----------
  const cardId = knownCardId();
  let coldMs = null;
  await run("C1 旧工具冷启动 <5s 且 kb_search 有结果", async () => {
    const t0 = performance.now();
    const r = await call(tools, "kb_search", { query: "Hecke 特征层", limit: 5 });
    coldMs = Math.round(performance.now() - t0);
    assert(r.ok === true, "kb_search 返回 ok:false");
    contains(r.text, "Hecke", "结果里没有 Hecke");
    assert(!/只有疑问词/.test(r.text), "被当成疑问词拒绝了");
    assert(coldMs < 5000, `冷启动 ${coldMs} ms ≥ 5000 ms`);
  });

  await run("C2 kb_card(已知 id) 回归", async () => {
    const r = await call(tools, "kb_card", { id: cardId });
    assert(r.ok === true, `kb_card(${cardId}) 返回 ok:false`);
    contains(r.text, cardId, "卡片输出里没有 id");
    assert(r.text.length > 120, "卡片输出太短");
  });

  await run("C3 kb_brief(SY02-08) 回归", async () => {
    const r = await call(tools, "kb_brief", { work: "SY02-08" });
    assert(r.ok === true, "kb_brief 返回 ok:false");
    contains(r.text, "SY02-08", "阅读前置包里没有作品号");
    assert(r.text.length > 80, "阅读前置包太短");
  });

  await run("C4 旧工具与 v0.4.0 输出逐字一致（search / card / brief）", async () => {
    if (!oldTools) skip("本机没有 v0.4.0 旧包，无法对照");
    const cases = [
      ["kb_search", { query: "Hecke 特征层", limit: 5 }],
      ["kb_card", { id: cardId }],
      ["kb_brief", { work: "SY02-08" }],
    ];
    for (const [name, args] of cases) {
      const now = await call(tools, name, args);
      const old = await call(oldTools, name, args);
      assert(now.ok === old.ok, `${name}: ok 不一致（新 ${now.ok} / 旧 ${old.ok}）`);
      if (now.text !== old.text) {
        let i = 0;
        while (i < now.text.length && i < old.text.length && now.text[i] === old.text[i]) i++;
        throw new Error(
          `${name} 输出与旧版不一致（第 ${i} 字起）：新…${JSON.stringify(now.text.slice(i, i + 80))} / 旧…${JSON.stringify(old.text.slice(i, i + 80))}`,
        );
      }
    }
  });

  await run("C5 kb_stats v2 字段齐全", async () => {
    const r = await call(tools, "kb_stats", {});
    assert(r.ok === true, "kb_stats 返回 ok:false");
    for (const k of ["works", "units", "numbered", "paged", "build_warnings", "load_ms", "query_ms"]) {
      assert(r.value && k in r.value, `kb_stats 缺字段 value.${k}`);
    }
    contains(r.text, "知识单元层", "kb_stats 文本没有 v2 段");
    contains(r.text, "共 ", "旧的卡片统计段丢失");
    if (kbDir && libReady) {
      assert(Number(r.value.units) > 0, "有数据时 kb_stats units 仍为 0/null");
      assert(Number(r.value.works) > 0, "有数据时 kb_stats works 仍为 0/null");
      if (r.value.loaded === true) assert(r.value.load_ms != null, "引擎已加载但 kb_stats 缺 load_ms");
    }
  });

  // ---------- 新工具在引擎缺失时的降级 ----------
  await run("C6 新工具在引擎缺失时优雅降级", async () => {
    if (libReady && kbDir) skip("引擎与数据已就绪，降级用例不适用");
    const r = await call(tools, "kb_locate", { question: "全忠实函子" });
    assert(r.ok === false, "引擎缺失时 kb_locate 仍返回 ok:true（可能在硬凑）");
    contains(r.text, "未就绪", "没有明确说明引擎未就绪");
    eq(r.value?.error_code, "ENGINE_UNAVAILABLE", "error_code 不是 ENGINE_UNAVAILABLE");
  });

  // ---------- A1–A10 ----------
  const ready = () => {
    if (!libReady) skip("B 的 lib/units.js|intent.js|locate.js|cite.js 尚未交付");
    if (!kbDir) skip("A 的知识单元产物（data/kb 或 out/kb）尚未交付");
  };
  const locate = async (question, extra = {}) => {
    const r = await call(tools, "kb_locate", { question, limit: 5, ...extra });
    assert(r.ok === true, `kb_locate 返回 ok:false：${r.text}`);
    assert(r.value && Array.isArray(r.value.locators), "kb_locate 没有结构化 locators");
    return r;
  };

  await run("A1 中文问积分变换 → top1 定理 3.2.1 可引用", async () => {
    ready();
    const r = await locate("凝聚层的导出范畴里，一个正合函子什么时候同构于积分变换？");
    eq(r.value.located, true, "located 不是 true");
    const top = r.value.locators[0];
    assert(top, "没有 locators");
    eq(top.uid, "SY08-02:3.2:theorem:3.2.1", "top1 uid 不对");
    for (const s of ["§3.2", "定理 3.2.1", "p.548"]) contains(top.cite, s, "cite 缺关键信息");
    assert(top.why && String(top.why).trim(), "why 为空");
    const needs = JSON.stringify(top.needs ?? []);
    assert(/全忠实|式\s*\(?30\)?/.test(needs), `needs 没指出全忠实定义或式(30)：${needs}`);
  });

  await run("A2 等价分类 → 定理 3.2.2 +「每个等价由积上对象表示」", async () => {
    ready();
    const r = await locate("凝聚层导出范畴之间的等价怎么分类？");
    const top3 = r.value.locators.slice(0, 3);
    assert(top3.some((x) => /theorem:3\.2\.2$/.test(String(x.uid))), "top3 没有 theorem:3.2.2");
    const joined = top3.map((x) => [x.excerpt, x.why, x.cite, x.name].join(" ")).join(" ");
    assert(/每个等价/.test(joined), "没说「每个等价」");
    assert(/积上/.test(joined), "没说「积上对象」");
  });

  await run("A3 什么是全忠实函子 → top1 定义 §1.1（1.1.2/1.3）", async () => {
    ready();
    const r = await locate("什么是全忠实函子？");
    const top = r.value.locators[0];
    assert(top, "没有 locators");
    eq(top.kind, "definition", "top1 不是 definition");
    eq(String(top.work), "SY08-02", "top1 不是 SY08-02");
    assert(String(top.section) === "1.1" || /§1\.1/.test(String(top.cite)), `top1 不在 §1.1：${top.cite}`);
    assert(
      /definition:1\.(3|1\.1\.2)$/.test(String(top.uid)) || /定义\s*1\.(3|1\.1\.2)/.test(String(top.cite)),
      `top1 不是定义 1.1.2/1.3（实际 ${top.uid}）`,
    );
  });

  await run("A4 英文问同一问题 → 同 A1", async () => {
    ready();
    const r = await locate(
      "derived category of coherent sheaves: when is a functor isomorphic to a Fourier–Mukai transform?",
    );
    eq(r.value.located, true, "located 不是 true");
    const top = r.value.locators[0];
    eq(top.uid, "SY08-02:3.2:theorem:3.2.1", "英文问法 top1 uid 不对");
    for (const s of ["§3.2", "定理 3.2.1", "p.548"]) contains(top.cite, s, "cite 缺关键信息");
  });

  await run("A5 Orlov 等价 → 命中 §3.2 / Orlov，不只回 Morita", async () => {
    ready();
    const r = await locate("Orlov 等价");
    const top3 = r.value.locators.slice(0, 3);
    const joined = top3
      .map((x) => [x.uid, x.cite, x.excerpt, x.why, x.section].join(" "))
      .join(" ");
    const hit = top3.some(
      (x) => String(x.section) === "3.2" || /Orlov/i.test([x.cite, x.excerpt, x.why].join(" ")),
    );
    assert(hit, `top3 没有 §3.2 / Orlov（实际 ${top3.map((x) => x.uid).join(", ")}）`);
    assert(!/Morita/.test(joined) || /Orlov|积|全忠实/.test(joined), "只回了 Morita");
  });

  await run("A6 谱序列（库里没有）→ 拒答或至多 1 条低置信", async () => {
    ready();
    const r = await locate("凝聚层的导出范畴的谱序列");
    const locs = r.value.locators ?? [];
    assert(locs.length <= 1, `返回了 ${locs.length} 条，属于凑数`);
    if (r.value.located === true) {
      assert(locs.length === 1 && locs[0].confidence === "low", "located:true 但不是低置信单条");
    }
  });

  await run("A7 完全忠实函子 → top1 同 A3（术语变体）", async () => {
    ready();
    const r = await locate("完全忠实函子");
    const top = r.value.locators[0];
    assert(top, "没有 locators");
    eq(top.kind, "definition", "top1 不是 definition");
    eq(String(top.work), "SY08-02", "top1 不是 SY08-02");
    assert(String(top.section) === "1.1" || /§1\.1/.test(String(top.cite)), `top1 不在 §1.1：${top.cite}`);
    assert(
      /definition:1\.(3|1\.1\.2)$/.test(String(top.uid)) || /定义\s*1\.(3|1\.1\.2)/.test(String(top.cite)),
      `top1 不是定义 1.1.2/1.3（实际 ${top.uid}）`,
    );
  });

  await run("A8 同一查询两次结果完全一致", async () => {
    ready();
    const q = "凝聚层的导出范畴里，一个正合函子什么时候同构于积分变换？";
    const a = await locate(q);
    const b = await locate(q);
    eq(JSON.stringify(a.value), JSON.stringify(b.value), "两次结果不一致");
  });

  await run("A9 kb_outline(SY08-02) → ≥3 章，§3.2 有 3.2.1/3.2.2/3.2.3", async () => {
    ready();
    const r = await call(tools, "kb_outline", { work: "SY08-02" });
    assert(r.ok === true, `kb_outline 返回 ok:false：${r.text}`);
    const m = String(r.text).match(/章\s*(\d+)/);
    const chapters = m ? Number(m[1]) : (String(r.text).match(/^- /gm) ?? []).length;
    assert(chapters >= 3, `章数 ${chapters} < 3`);
    for (const n of ["3.2.1", "3.2.2", "3.2.3"]) contains(r.text, n, "目录里没有编号");
  });

  await run("A10 kb_get_unit(A1 uid) → 正文含全忠实/Φ_E，src 指 ch03a.tex", async () => {
    ready();
    const r = await call(tools, "kb_get_unit", { uid: "SY08-02:3.2:theorem:3.2.1" });
    assert(r.ok === true, `kb_get_unit 返回 ok:false：${r.text}`);
    const unit = r.value?.unit;
    assert(unit, "没有返回 unit");
    const prose = [unit.statement, unit.text, unit.summary].join("\n");
    assert(/全忠实/.test(prose), "正文没有「全忠实」");
    assert(/(?:Φ|\\Phi)\s*_?\s*\{?\s*\\?c?E\s*\}?/.test(prose), "正文没有 Φ_E / \\Phi_{\\cE}");
    assert(String(unit.src?.file ?? "").includes("ch03a.tex"), `src.file=${unit.src?.file}，不是 ch03a.tex`);
  });

  await run("C8 kb_neighbors 冒烟（先修/被引用/前后单元）", async () => {
    ready();
    const r = await call(tools, "kb_neighbors", { uid: "SY08-02:3.2:theorem:3.2.1" });
    assert(r.ok === true, `kb_neighbors 返回 ok:false：${r.text}`);
    const n = r.value?.neighbors;
    assert(n && Array.isArray(n.uses) && Array.isArray(n.usedBy ?? n.usedById), "neighbors 结构不对（缺 usedBy/usedById）");
    assert(n.prev?.uid && n.next?.uid, "没有上一条/下一条陈述");
  });

  await run("C9 kb_neighbors(dir=next) 只显示下一条陈述", async () => {
    ready();
    const r = await call(tools, "kb_neighbors", { uid: "SY08-02:3.2:theorem:3.2.1", dir: "next" });
    assert(r.ok === true, `kb_neighbors 返回 ok:false：${r.text}`);
    contains(r.text, "下一条陈述", "没有下一条陈述小节");
    assert(!/先修（它用到的）|被引用（用到它的）/.test(String(r.text)), "dir=next 仍渲染了先修/被引用");
    eq(r.value?.dir, "next", "value.dir 不是 next");
  });

  // ---------- 性能 ----------
  await run("C7 warm p50 < 500ms", async () => {
    const useLocate = libReady && kbDir;
    const times = [];
    for (let i = 0; i < 5; i++) {
      const t0 = performance.now();
      if (useLocate) await locate("一个函子什么时候可以看成某个积分变换？");
      else await call(tools, "kb_search", { query: "Hecke 特征层", limit: 5 });
      times.push(performance.now() - t0);
    }
    const p50 = Math.round(median(times));
    console.log(`        · 计时：${times.map((x) => Math.round(x)).join(" / ")} ms，p50=${p50} ms（${useLocate ? "kb_locate" : "kb_search"}）`);
    assert(p50 < 500, `warm p50 ${p50} ms ≥ 500 ms`);
  });

  // ---------- 汇总 ----------
  const pass = results.filter((r) => r.status === "PASS").length;
  const fail = results.filter((r) => r.status === "FAIL").length;
  const skipN = results.filter((r) => r.status === "SKIP").length;
  console.log("");
  console.log("=== 验收汇总 ===");
  console.log(`PASS ${pass} · FAIL ${fail} · SKIP ${skipN} · 总计 ${results.length}`);
  if (skipN) {
    console.log("SKIP 原因：");
    for (const r of results.filter((x) => x.status === "SKIP")) console.log(`  - ${r.name}：${r.reason}`);
  }
  if (coldMs != null) console.log(`冷启动：${coldMs} ms`);
  if (process.argv.includes("--json")) {
    console.log(JSON.stringify({ pass, fail, skip: skipN, results }, null, 2));
  }
  if (fail > 0) {
    console.log("");
    console.log("有真实失败：不要安装这个包，先把 FAIL 修掉。");
    process.exitCode = 1;
  } else if (skipN > 0) {
    console.log("");
    console.log("没有失败，但有未完成项（SKIP）；SKIP 不等于通过。");
  }
}

main().catch((err) => {
  fatal = err;
  console.error("");
  console.error(`[FATAL] 验收脚本自身失败：${err?.stack ?? err}`);
  process.exitCode = 1;
});
