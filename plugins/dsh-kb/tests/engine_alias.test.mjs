// 作品别名：卡片层用读书会代号（glc/bdh），单元层用工程编号（SY02-33/SY02-14）。
// 回归：kb_outline("glc") 曾显示章 0/单元 0，kb_locate(work="glc") 曾报「库里没有作品」。
// 运行：node --test tests/engine_alias.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { aliasOf, resolveWork, WORK_ALIASES } from '../lib/work_alias.js';

const HERE = dirname(fileURLToPath(import.meta.url));
const ROOT = resolve(HERE, '..');

async function loadTools() {
  const entry = pathToFileURL(join(ROOT, 'lib', 'index.js')).href + `?v=${Date.now()}`;
  const mod = await import(entry);
  const tools = new Map();
  await mod.apply({ effect(fn) { if (typeof fn === 'function') fn(); }, tools: { register(t) { tools.set(t.name, t); } } }, {});
  return tools;
}

test('别名表只做显式映射，大小写不敏感，SY 编号不动', () => {
  assert.deepEqual(WORK_ALIASES, { glc: 'SY02-33', bdh: 'SY02-14' });
  assert.equal(aliasOf('glc'), 'SY02-33');
  assert.equal(aliasOf('GLC'), 'SY02-33');
  assert.equal(aliasOf(' bdh '), 'SY02-14');
  assert.equal(aliasOf('SY02-33'), null);
  assert.equal(aliasOf('unknown'), null);
  assert.deepEqual(resolveWork('glc'), { requested: 'glc', work: 'SY02-33', alias: 'glc' });
  assert.deepEqual(resolveWork('SY02-33'), { requested: 'SY02-33', work: 'SY02-33', alias: null });
});

test('kb_outline：glc/bdh 解析到真实作品，标题标出别名，value 带 alias_of', async () => {
  const tools = await loadTools();
  const outline = tools.get('kb_outline');
  assert.ok(outline, 'kb_outline 未注册');

  const glc = await outline.execute({ work: 'glc' });
  assert.match(glc.text, /glc → SY02-33《几何Langlands理论导论/);
  assert.match(glc.text, /章 16/);
  assert.equal(glc.value.alias_of, 'SY02-33');
  assert.equal(glc.value.requested_work, 'glc');

  const bdh = await outline.execute({ work: 'bdh' });
  assert.match(bdh.text, /bdh → SY02-14《Hitchin可积系统的量子化与Hecke特征层》/);
  assert.match(bdh.text, /章 53/);
  assert.equal(bdh.value.alias_of, 'SY02-14');
});

test('kb_outline：未知作品仍明确报「没有作品」，不退化成空目录', async () => {
  const tools = await loadTools();
  const r = await tools.get('kb_outline').execute({ work: 'NOSUCH' });
  assert.match(r.text, /库里没有作品 NOSUCH/);
});

test('kb_locate(work="glc") 不再报没有作品，落到 SY02-33 的定义', async () => {
  const tools = await loadTools();
  const r = await tools.get('kb_locate').execute({ question: 'Hecke 特征层的定义是什么？', work: 'glc', limit: 1 });
  assert.doesNotMatch(r.text, /库里没有作品/);
  assert.match(r.text, /作品别名：glc → SY02-33/);
  assert.match(r.text, /SY02-33/);
  assert.match(r.text, /定义 1\.1\.3/);
  assert.equal(r.value.alias_of, 'SY02-33');
  assert.ok(r.value.located);
});
