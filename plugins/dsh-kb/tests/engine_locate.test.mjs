// 检索行为单测：意图切分、跨语言、同义词、拒答、可解释性、确定性。
// 运行：node --test tests/engine_locate.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';
import { loadKb } from '../lib/units.js';
import { locate } from '../lib/locate.js';
import { analyze } from '../lib/intent.js';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const kb = loadKb(join(ROOT, 'out'));
const run = (q, extra = {}) => locate(kb, { question: q, ...extra });
const uids = (r) => r.locators.map((l) => l.uid);

test('意图切分：剥套话、去英文停用词（of/the/and/with）', () => {
  const a1 = analyze('请问什么是全忠实函子？', { terms: kb.terms, works: kb.works });
  assert.deepEqual(a1.concepts, ['全忠实', '函子']);
  assert.equal(a1.question_type, 'definition');

  // 旧版栽在这：of/the 没去掉 → 0 条
  const a2 = analyze('derived category of coherent sheaves', { terms: kb.terms, works: kb.works });
  assert.ok(a2.concepts.includes('导出范畴'), `concepts=${a2.concepts}`);
  assert.ok(a2.concepts.includes('凝聚层'), `concepts=${a2.concepts}`);

  const a3 = analyze('the derived category and the coherent sheaves with exact functors', { terms: kb.terms, works: kb.works });
  assert.ok(!a3.concepts.some((c) => /^(the|of|and|with)$/i.test(c)));
});

test('同义词：完全忠实 ≡ 全忠实（语料里「完全忠实」0 次）', () => {
  const a = analyze('完全忠实函子', { terms: kb.terms, works: kb.works });
  assert.ok(a.concepts.includes('全忠实'), `concepts=${a.concepts}`);
});

test('跨语言：英文问句命中中文单元', () => {
  const a = analyze("when is a functor isomorphic to a Fourier–Mukai transform?", { terms: kb.terms, works: kb.works });
  assert.ok(a.concepts.includes('积分变换'), `concepts=${a.concepts}`);
  assert.ok(a.properties.includes('同构'), `properties=${a.properties}`);
});

test('A1 凝聚层 + 正合函子 + 积分变换 → 定理 3.2.1，why/needs 可解释', () => {
  const r = run('凝聚层的导出范畴里，一个正合函子什么时候同构于积分变换？');
  assert.equal(r.located, true);
  assert.equal(r.locators[0].uid, 'SY08-02:3.2:theorem:3.2.1');
  const top = r.locators[0];
  assert.match(top.cite, /§3\.2/);
  assert.match(top.cite, /定理 3\.2\.1/);
  assert.match(top.cite, /p\.548/);
  assert.ok(top.why && top.why.trim(), 'why 不能为空');
  assert.doesNotMatch(top.why, /score|分值|得分/i, 'why 不该是裸分数');
  const needs = JSON.stringify(top.needs || []);
  assert.match(needs, /全忠实|式\s*\(?30\)?/, `needs=${needs}`);
});

test('A2 等价分类 → top3 含定理 3.2.2', () => {
  const r = run('凝聚层导出范畴之间的等价怎么分类？');
  assert.ok(uids(r).slice(0, 3).includes('SY08-02:3.2:theorem:3.2.2'), `locators=${uids(r)}`);
});

test('A3/A4 全忠实 / 完全忠实 → 定义 1.3（同义变体同落点）', () => {
  for (const q of ['什么是全忠实函子？', '完全忠实函子']) {
    const r = run(q);
    assert.equal(r.locators[0].uid, 'SY08-02:1.1:definition:1.3', `${q} → ${uids(r)[0]}`);
  }
});

test('A5 英文（含 of 停用词、en dash）→ 同一落点 3.2.1', () => {
  for (const q of [
    'derived category of coherent sheaves: when is a functor isomorphic to a Fourier–Mukai transform?',
    'when is a functor isomorphic to a Fourier-Mukai transform?',
  ]) {
    const r = run(q);
    assert.equal(r.locators[0].uid, 'SY08-02:3.2:theorem:3.2.1', `${q} → ${uids(r)[0]}`);
  }
});

test('A6 库里没有的主题（谱序列）→ 拒答或至多 1 条低置信', () => {
  const r = run('凝聚层的导出范畴的谱序列');
  if (r.located) {
    assert.ok(r.locators.length <= 1 && r.locators[0].confidence === 'low', `凑了 ${r.locators.length} 条`);
  } else {
    assert.ok(r.note && r.note.length > 0, '拒答时必须说明原因');
    assert.match(r.note, /谱序列/, 'note 应点明缺的是什么');
  }
});

test('确定性：同一 query 两次输出 JSON 完全一致', () => {
  const q = '凝聚层的导出范畴里，一个正合函子什么时候同构于积分变换？';
  assert.equal(JSON.stringify(run(q)), JSON.stringify(run(q)));
  const q2 = 'Orlov 等价';
  assert.equal(JSON.stringify(run(q2)), JSON.stringify(run(q2)));
});

test('limit / work / kind 过滤生效', () => {
  const r = run('全忠实函子', { limit: 2 });
  assert.ok(r.locators.length <= 2, `limit 没生效：${r.locators.length}`);
  const w = run('全忠实函子', { work: 'SY08-02' });
  assert.ok(w.locators.every((l) => l.work === 'SY08-02'), 'work 过滤没生效');
  const k = run('全忠实函子', { kind: 'definition' });
  assert.ok(k.locators.every((l) => l.kind === 'definition'), 'kind 过滤没生效');
});
