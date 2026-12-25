// 加载器 / 查询 API 单测：目录与单文件两种输入、缓存、getUnit、outline、neighbors。
// 运行：node --test tests/engine_units.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';
import { loadKb, getUnit, outline, neighbors, clearCache } from '../lib/units.js';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const OUT = join(ROOT, 'out');
const ONE = join(OUT, 'SY08-02.units.jsonl');

let kb;
test.before(() => { kb = loadKb(OUT); });

test('loadKb(目录)：返回 units/works/sections/terms/stats，且 uid 唯一', () => {
  assert.ok(Array.isArray(kb.units) && kb.units.length > 500, `units=${kb.units && kb.units.length}`);
  assert.ok(Array.isArray(kb.works) && kb.works.length >= 1);
  // sections 是「作品 → 节数组」的对象（不是数组），kb_outline 按作品取
  assert.ok(kb.sections && typeof kb.sections === 'object' && !Array.isArray(kb.sections));
  assert.ok(kb.sections['SY08-02'] && kb.sections['SY08-02'].length > 0);
  assert.ok(kb.stats && kb.stats.units === kb.units.length);
  assert.ok(kb.stats.works >= 1);
  assert.equal(new Set(kb.units.map((u) => u.uid)).size, kb.units.length, 'uid 不唯一');
});

test('loadKb 缓存：同一目录两次调用返回同一对象', () => {
  const a = loadKb(OUT);
  const b = loadKb(OUT);
  assert.equal(a, b);
  clearCache();
  const c = loadKb(OUT);
  assert.notEqual(a, c, 'clearCache 之后应重新加载');
  kb = c;
});

test('loadKb(单个 .units.jsonl 文件) 也能加载', () => {
  clearCache();
  const one = loadKb(ONE);
  assert.ok(one.units.length > 100, `units=${one.units.length}`);
  assert.ok(one.units.every((u) => u.work === 'SY08-02'));
  assert.equal(one.stats.source, 'file', '单文件加载应标记 source=file');
  clearCache();
  kb = loadKb(OUT);
});

test('getUnit：uid / work+number / work+section 三种查法', () => {
  const u = getUnit(kb, { uid: 'SY08-02:3.2:theorem:3.2.1' });
  assert.ok(u, '按 uid 查不到 3.2.1');
  assert.equal(u.kind, 'theorem');
  assert.equal(u.number, '3.2.1');
  assert.ok(u.page && u.page.start === 548);

  const byNum = getUnit(kb, { work: 'SY08-02', number: '3.2.1' });
  assert.equal(byNum && byNum.uid, u.uid);

  const bySec = getUnit(kb, { work: 'SY08-02', section: '3.2' });
  assert.ok(bySec, '按 section 查不到');
  assert.equal(bySec.section.num, '3.2');

  assert.equal(getUnit(kb, { uid: 'NOPE:1:definition:9.9' }), null);
  // 克隆里附带邻居（便于 kb_get_unit 一次返回全貌），但不能污染 kb 里的原对象
  assert.ok(u.neighbors && Array.isArray(u.neighbors.uses), 'getUnit 应附带 neighbors');
});

test('outline：章为根、§3.2 下有 3.2.1/3.2.2/3.2.3，numbersOnly 只留编号节点', () => {
  const o = outline(kb, 'SY08-02');
  assert.equal(o.work, 'SY08-02');
  assert.ok(o.title && o.title.length > 0);
  assert.ok(Array.isArray(o.tree) && o.tree.length >= 3, `tree=${o.tree.length}`);
  const flat = [];
  const walk = (n, depth) => { flat.push({ n, depth }); for (const c of n.children || []) walk(c, depth + 1); };
  for (const n of o.tree) walk(n, 0);
  const sec32 = flat.find(({ n }) => n.num === '3.2');
  assert.ok(sec32, '没有 §3.2 节点');
  // 本节单元挂在 items 上（section 自己也在 items 里）
  const nums = (sec32.n.items || []).map((x) => String(x.number));
  for (const want of ['3.2.1', '3.2.2', '3.2.3']) {
    assert.ok(nums.includes(want), `§3.2 下缺 ${want}：${nums.join(',')}`);
  }
  const only = outline(kb, 'SY08-02', { numbersOnly: true });
  const flat2 = [];
  const walk2 = (n) => { flat2.push(n); for (const c of n.children || []) walk2(c); };
  for (const n of only.tree) walk2(n);
  assert.ok(flat2.length > 0);
  assert.ok(flat2.every((n) => n.num || (n.children && n.children.length)), 'numbersOnly 里出现了未编号叶子');
});

test('neighbors：prev/next 是相邻编号陈述、proof 指向 proved_by、未知 uid 不抛错', () => {
  // 设计 + lead 语义：prev/next 跳过 text/proof，只在编号陈述之间跳
  const nb = neighbors(kb, 'SY08-02:3.2:theorem:3.2.1');
  assert.equal(nb.next && nb.next.uid, 'SY08-02:3.2:theorem:3.2.2', `3.2.1 的 next=${nb.next && nb.next.uid}`);
  assert.ok(nb.prev && nb.prev.number, `3.2.1 的上一条应是编号陈述：${nb.prev && nb.prev.uid}`);
  assert.notEqual(nb.prev.kind, 'text', 'prev 不能是正文段落');
  const nb2 = neighbors(kb, 'SY08-02:3.2:theorem:3.2.2', 'prev');
  assert.deepEqual(Object.keys(nb2), ['prev'], 'dir=prev 只返回 prev 桶');
  assert.equal(nb2.prev && nb2.prev.uid, 'SY08-02:3.2:theorem:3.2.1');
  const lem = neighbors(kb, 'SY08-02:3.2:lemma:3.2.3');
  assert.ok(Array.isArray(lem.usedBy), 'usedBy 必须是数组（键名 usedBy）');
  assert.ok(lem.usedBy.length >= 1, 'lemma 2.1.1/3.2.3 应有被引用记录');
  assert.ok(lem.proof && /proof/.test(lem.proof.uid), `引理 3.2.3 的证明没接上：${lem.proof && lem.proof.uid}`);
  const none = neighbors(kb, 'NOPE');
  assert.ok(none && typeof none === 'object', '未知 uid 应返回空对象而不是抛错');
  assert.deepEqual(none.uses, [], '未知 uid 的 uses 应是空数组');
  assert.deepEqual(none.usedBy, [], '未知 uid 的 usedBy 应是空数组');
  assert.equal(none.prev, null);
  assert.equal(none.next, null);
});
