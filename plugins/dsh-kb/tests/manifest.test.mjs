// 兼容性回归：DSH 会按 engines.dsh 决定是否加载插件；版本区间写旧了会在启动时被静默跳过。
import test from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));
const ROOT = resolve(HERE, '..');
const pkg = JSON.parse(readFileSync(join(ROOT, 'package.json'), 'utf8'));

test('v1.1.0 清单声明支持 DSH 0.4.0-alpha.1 且仍是可安装 bundle', () => {
  assert.equal(pkg.name, 'dsh-kb');
  assert.equal(pkg.version, '1.1.0');
  assert.equal(pkg.engines.dsh, '^0.4.0-alpha.1');
  assert.equal(pkg.dsh?.bundle?.patch, './cordis.patch.yml');
});

test('v1.1.0 随包数据四层都在，知识单元层不少于重建后的快照', () => {
  for (const rel of ['data/kb/units.jsonl.gz', 'data/zh/zh_paragraphs.jsonl.gz', 'data/src/src_paragraphs.jsonl.gz']) {
    assert.equal(existsSync(join(ROOT, rel)), true, `缺少 ${rel}`);
  }
  assert.ok(readdirSync(join(ROOT, 'data', 'cards')).some((f) => f.endsWith('.jsonl')));
  const kb = readFileSync(join(ROOT, 'data', 'kb', 'build_report.json'), 'utf8');
  const report = JSON.parse(kb);
  assert.ok(report.units >= 188221, `units=${report.units}`);
  assert.ok(report.works >= 253, `works=${report.works}`);
});
