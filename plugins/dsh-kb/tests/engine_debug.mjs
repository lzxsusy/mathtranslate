// 临时调试脚本：跑 6 条验收查询，打印打分细节。正式测试见 engine_locate.mjs。
import { loadKb } from '../lib/units.js';
import { locate, debugRank } from '../lib/locate.js';

const kb = loadKb(new URL('../out', import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1'));
console.log('loaded', kb.stats.units, 'units', kb.stats.works, 'works', 'in', kb.stats.loadMs, 'ms');

const QS = process.argv.slice(2).length ? process.argv.slice(2) : [
  '凝聚层的导出范畴里，一个正合函子什么时候同构于积分变换？',
  '凝聚层导出范畴之间的等价怎么分类？',
  '什么是全忠实函子？',
  '完全忠实函子',
  'when is a functor isomorphic to a Fourier–Mukai transform?',
  '凝聚层的导出范畴的谱序列',
];

for (const q of QS) {
  const t0 = process.hrtime.bigint();
  const r = locate(kb, { question: q, debug: true });
  const ms = Number(process.hrtime.bigint() - t0) / 1e6;
  console.log('\n=== ' + q);
  console.log(`located=${r.located} qt=${r.intent.question_type} concepts=${JSON.stringify(r.intent.concepts)} props=${JSON.stringify(r.intent.properties)} unknown=${JSON.stringify(r.intent.unknown)}  ${ms.toFixed(1)}ms`);
  for (const d of debugRank() || []) {
    console.log(`  #${d.rank} ${d.score.toFixed(4)} cov=${d.conceptCov} pcov=${d.propCov} ${d.uid}`);
    console.log(`       c: ${d.cHits.map((h) => h.zh + '@' + h.field + ':' + h.w).join(', ')}`);
    if (d.pHits.length) console.log(`       p: ${d.pHits.map((h) => h.zh + '@' + h.field + ':' + h.w).join(', ')}`);
  }
  for (const l of r.locators) {
    console.log(`  >> [${l.confidence}] ${l.uid}`);
    console.log(`     why: ${l.why}`);
    if (l.needs.length) console.log(`     needs: ${l.needs.map((n) => n.cite).join(' | ')}`);
  }
  console.log('  note: ' + r.note);
}
