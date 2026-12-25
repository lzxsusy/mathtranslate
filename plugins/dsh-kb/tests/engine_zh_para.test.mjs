// 译文段落唯一键：para 是「每讲局部段号」，跨讲会重复；para_id 才是全书唯一键。
// 回归：SY02-09 的 para=16 有 16 段，p.103 与 p.197 同号，旧索引后写覆盖。
// 运行：node --test tests/engine_zh_para.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { loadZhRows, buildZhIndex, paraContext } from '../lib/zh.js';

const HERE = dirname(fileURLToPath(import.meta.url));
const ROOT = resolve(HERE, '..');
const IDX = buildZhIndex(loadZhRows(join(ROOT, 'data', 'zh')));

test('SY02-09 para=16 不是一段：16 段同号，paraDup 是最终行数', () => {
  const list = IDX.byPara.get('SY02-09#16');
  assert.ok(list && list.length === 16, `para=16 行数=${list?.length}，期望 16`);
  const p103 = IDX.rows.find((r) => r.paraId === 'bc353da50a80b01b');
  assert.equal(p103.para, 16);
  assert.equal(p103.page, 103);
  assert.match(p103.file, /lecture12\.tex$/);
  assert.equal(p103.paraDup, 16, 'paraDup 被逐行累加写成了插入序号');
});

test('byKey 用 pkg#para_id，p.103 与 p.197 各回各段', () => {
  const a = paraContext(IDX, 'SY02-09', null, 2, 'bc353da50a80b01b');
  assert.ok(a && !a.ambiguous, 'para_id 没取到唯一段');
  assert.equal(a.center, IDX.byKey.get('SY02-09#bc353da50a80b01b'));
  assert.equal(a.span[a.centerOffset].page, 103);
  assert.match(a.span[a.centerOffset].text, /Hecke函子/);
  assert.ok(a.span.every((r) => r.file === a.span[0].file), '前后文跨出了同一讲');

  const b = paraContext(IDX, 'SY02-09', null, 2, '6004f117bbcf4daa');
  assert.equal(b.span[b.centerOffset].page, 197);
  assert.notEqual(a.center, b.center);
});

test('只给 para=16 不猜：返回 ambiguous + 16 个候选', () => {
  const c = paraContext(IDX, 'SY02-09', 16, 2);
  assert.equal(c.ambiguous, true);
  assert.equal(c.candidates.length, 16);
  assert.ok(c.candidates.some((i) => IDX.rows[i].paraId === 'bc353da50a80b01b'));
  assert.ok(c.candidates.some((i) => IDX.rows[i].paraId === '6004f117bbcf4daa'));
});

test('kb_zh 工具：para_id 精确命中 p.103；para=16 不猜并提示 para_id', async () => {
  const entry = pathToFileURL(join(ROOT, 'lib', 'index.js')).href + `?v=${Date.now()}`;
  const mod = await import(entry);
  const tools = new Map();
  await mod.apply({ effect(fn) { if (typeof fn === 'function') fn(); }, tools: { register(t) { tools.set(t.name, t); } } }, {});
  const kbZh = tools.get('kb_zh');
  assert.ok(kbZh, 'kb_zh 未注册');

  const exact = await kbZh.execute({ pkg: 'SY02-09', para_id: 'bc353da50a80b01b' });
  assert.match(exact.text, /原书 p\.103/);
  assert.match(exact.text, /Hecke函子/);
  assert.match(exact.text, /para_id=bc353da50a80b01b|id bc353da50a80b01b/);

  const broad = await kbZh.execute({ pkg: 'SY02-09', para: 16 });
  assert.match(broad.text, /不唯一（本书有 16 段同号）/);
  assert.match(broad.text, /bc353da50a80b01b/);
  assert.match(broad.text, /6004f117bbcf4daa/);
  assert.match(broad.text, /kb_zh\(pkg="SY02-09", para_id=/);
});
