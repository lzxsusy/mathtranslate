// 英文查询 → 中文术语的术语级桥（不是全文翻译）。
// 回归：What/Why 被当成未知概念，kb_locate 明明库里有却报「没定位到」。
// 运行：node --test tests/engine_bridge.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { bridgeQuery, isEnglishStop } from '../lib/bridge.js';

const HERE = dirname(fileURLToPath(import.meta.url));
const ROOT = resolve(HERE, '..');
const TERMS = JSON.parse(readFileSync(join(ROOT, 'data', 'kb', 'terms.json'), 'utf8'));

async function loadTools() {
  const entry = pathToFileURL(join(ROOT, 'lib', 'index.js')).href + `?v=${Date.now()}`;
  const mod = await import(entry);
  const tools = new Map();
  await mod.apply({ effect(fn) { if (typeof fn === 'function') fn(); }, tools: { register(t) { tools.set(t.name, t); } } }, {});
  return tools;
}

test('停用词删除 + 术语最长匹配', () => {
  const r = bridgeQuery('What does the geometric Satake equivalence send IC_lambda to?', TERMS);
  assert.equal(r.changed, true);
  // 2026-12 术语表修订后，规范写法在拉丁词两侧加了排版空格；语义不变。
  assert.match(r.text, /几何\s*Satake\s*等价/);
  assert.doesNotMatch(r.text, /\b(What|does|the|to)\b/i);
  assert.ok(r.matched.some((m) => m.en === 'geometric Satake equivalence' && /几何\s*Satake\s*等价/.test(m.zh)));
  assert.equal(isEnglishStop('What'), true);
  assert.equal(isEnglishStop('theorem'), false);
});

test('公式与反斜杠命令原样保留，不被当英文翻译', () => {
  const q = '$\\mathcal{F}$ and the geometric Satake equivalence';
  const r = bridgeQuery(q, TERMS);
  assert.match(r.text, /^\$\\mathcal\{F\}\$/);
  const only = bridgeQuery('$\\mathrm{Sat}_G$', TERMS);
  assert.equal(only.text, '$\\mathrm{Sat}_G$');
  assert.equal(only.changed, false);
  assert.deepEqual(only.matched, []);
});

test('没命中的英文保留原样，不猜、不全文翻译', () => {
  const r = bridgeQuery('Milicic single reflection', TERMS);
  assert.match(r.text, /Milicic/i);
  assert.match(r.text, /reflection/i);
  assert.equal(r.changed, false);
});

test('kb_search 英文查询：effective_query 是桥后文本，并回报 matched_terms', async () => {
  const tools = await loadTools();
  const r = await tools.get('kb_search').execute({ query: 'What does the geometric Satake equivalence send IC_lambda to?', layer: 'cards', limit: 2 });
  assert.match(r.text, /英文术语已桥接：geometric Satake equivalence → 几何\s*Satake\s*等价/);
  assert.match(r.value.effective_query, /几何\s*Satake\s*等价/);
  assert.ok(r.value.matched_terms.length >= 1);
  assert.match(r.text, /Satake/);
});

test('kb_locate 英文 What/Why：不再把疑问词当未知概念', async () => {
  const tools = await loadTools();
  const locate = tools.get('kb_locate');

  const what = await locate.execute({ question: 'What does the geometric Satake equivalence send IC_lambda to?', limit: 3 });
  assert.ok(what.value.located, `What 句没定位到：${what.text.slice(0, 200)}`);
  assert.doesNotMatch(what.text, /没定位到/);
  assert.doesNotMatch(what.text, /缺的是与『What』/);

  const why = await locate.execute({ question: 'Why is the Hecke eigensheaf unique?', limit: 3 });
  assert.ok(why.value.located, `Why 句没定位到：${why.text.slice(0, 200)}`);
  assert.match(why.text, /Hecke\s*特征层/);
  assert.doesNotMatch(why.text, /『Why』/);
});
