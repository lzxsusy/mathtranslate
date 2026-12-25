// 意图切分单测：剥套话、去停用词、同义词、跨语言、作品识别、问句型判定。
// 运行：node --test tests/engine_intent.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import { analyze, detectQuestionType, detectWork, normalizeText } from '../lib/intent.js';

const WORKS = [{ work: 'SY08-02', title: '凝聚层的导出范畴' }, { work: 'SY07-05', title: '导出范畴' }];
const A = (q) => analyze(q, { terms: [], works: WORKS });
const group = (a, zh) => [...a.groups.concepts, ...a.groups.properties].find((g) => g.zh === zh);

test('中文问句剥套话：什么是/什么时候/怎么 不进入概念或未知词', () => {
  const a = A('凝聚层的导出范畴里，一个正合函子什么时候同构于积分变换？');
  assert.deepEqual(a.concepts, ['凝聚层', '导出范畴', '正合函子', '积分变换']);
  assert.deepEqual(a.properties, ['同构']);
  assert.equal(a.question_type, 'theorem');
  assert.deepEqual(a.unknown, []);
  assert.equal(a.work, null, '主题短语里的书名不算点名作品');
});

test('英文停用词 of/the/and/with 必须去掉', () => {
  const a = A('derived category of coherent sheaves and the exact functor with adjoint');
  for (const w of ['of', 'the', 'and', 'with']) {
    assert.equal(a.cleaned.split(/\s+/).includes(w), false, `停用词 ${w} 没去掉：${a.cleaned}`);
  }
  const all = [...a.concepts, ...a.properties];
  assert.ok(all.length >= 3, `英文查询没认出概念：${JSON.stringify(all)}`);
  assert.ok(all.includes('导出范畴'), `derived category 没映射到导出范畴：${JSON.stringify(all)}`);
});

test('同义词 完全忠实 → 全忠实（同一概念组，且是概念+性质）', () => {
  const a = A('完全忠实函子');
  assert.ok(a.concepts.includes('全忠实'), `没把「完全忠实」归到「全忠实」：${JSON.stringify(a.concepts)}`);
  const g = group(a, '全忠实');
  assert.ok(g.forms.includes('完全忠实'), '别名字面形没进 forms');
});

test('跨语言：中文条目带英文形，英文问法回到同一条目', () => {
  const zh = A('凝聚层的导出范畴里的积分变换');
  const it = group(zh, '积分变换');
  assert.ok(it, '中文没认出积分变换');
  assert.ok(it.forms.some((f) => /fourier/i.test(f)), '积分变换没带英文形');

  const en = A('when is a functor isomorphic to a Fourier–Mukai transform?');
  assert.ok(en.concepts.includes('积分变换'), `英文没回到「积分变换」条目：${JSON.stringify(en.concepts)}`);
  assert.ok(en.properties.includes('同构'), 'isomorphic 没映射到同构');
  assert.equal(en.question_type, 'theorem');
});

test('连字符变体归一（en dash / 普通连字符 / 双连字符）', () => {
  for (const q of ['Fourier–Mukai transform', 'Fourier-Mukai transform', 'Fourier--Mukai transform', 'Fourier Mukai transform']) {
    const a = A(`when is a functor isomorphic to a ${q}?`);
    assert.ok(a.concepts.includes('积分变换'), `${q} 没识别：${JSON.stringify(a.concepts)}`);
  }
});

test('「什么是…」判 definition，问证明判 proof，问分类判 theorem', () => {
  assert.equal(detectQuestionType('什么是全忠实函子？'), 'definition');
  assert.equal(detectQuestionType('证明定理 3.2.1'), 'proof');
  assert.equal(detectQuestionType('凝聚层导出范畴之间的等价怎么分类？'), 'theorem');
  assert.equal(detectQuestionType('举一个 Fourier–Mukai 变换的例子'), 'example');
  assert.equal(detectQuestionType('全忠实函子'), 'general');
});

test('作品识别：work id、《书名》、显式指称；裸标题不当点名作品', () => {
  assert.equal(detectWork('SY08-02 里的定理 3.2.1', 'SY08-02 里的定理 3.2.1', WORKS), 'SY08-02');
  assert.equal(detectWork('《凝聚层的导出范畴》第 3 章讲什么', '《凝聚层的导出范畴》第 3 章讲什么', WORKS), 'SY08-02');
  assert.equal(detectWork('这本书《凝聚层的导出范畴》讲什么', '这本书《凝聚层的导出范畴》讲什么', WORKS), 'SY08-02');
  // 主题短语包含书名，但不是点名作品 → 不锁作品（否则 ×1.5 会把阈值打穿）
  assert.equal(detectWork('凝聚层的导出范畴里，积分变换是什么？', '凝聚层的导出范畴里，积分变换是什么？', WORKS), null);
});

test('未知词抽取：库里没有的中文词/英文专名要留下线索', () => {
  const a = A('凝聚层的导出范畴的谱序列');
  assert.ok(a.concepts.includes('谱序列'), `谱序列 没被识别为概念：${JSON.stringify(a.concepts)}`);
  const o = A('Orlov 爆破定理说的是什么？');
  assert.ok(o.unknown.includes('Orlov'), `Orlov 没进 unknown：${JSON.stringify(o.unknown)}`);
  assert.ok(o.concepts.includes('爆破'), `爆破 没被识别：${JSON.stringify(o.concepts)}`);
});

test('normalizeText：小写、破折号归一、压空白、去零宽', () => {
  assert.equal(normalizeText('  Fourier–Mukai\u200b  TRANSFORM  '), 'fourier-mukai transform');
  assert.equal(normalizeText('A — B'), 'a - b');
});

test('确定性：同一问题两次 analyze 结果一致', () => {
  const q = '凝聚层的导出范畴里，一个正合函子什么时候同构于积分变换？';
  assert.deepEqual(A(q), A(q));
});
