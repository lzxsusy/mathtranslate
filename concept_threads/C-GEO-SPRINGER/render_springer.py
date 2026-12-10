import json
from pathlib import Path
d=json.loads(Path('thread.json').read_text(encoding='utf-8'))
def cell(x): return str(x).replace('|','\\|').replace('\n',' ')
ev=[f"| {e['evidence_id']} | `{Path(e['source_file']).name}:{e['source_lines']}` | {e['page_pdf']} | {e['relation']} | {cell(e['role'])} |" for e in d['evidence']]
tr=[f"| {t['task_id']} | {t['type']} | {','.join(t['source_refs'])} | {cell(t['prompt'])} |" for t in d['tasks']]
dis='\n'.join('- '+x for x in d['concept']['distinctions'])
cav='\n'.join('- '+x for x in d['caveats'])
md=r'''# __TITLE__

> thread: `C-GEO-SPRINGER` · 状态: candidate · 源: 陈麟 GLC 讲义 ch04/ch02

## 1. 一句话
__DEF__

## 2. 核心陈述
__THM__

## 3. 定义与对象
- $\Tor^d$：$X$ 上长度 $d$ 的挠 coherent 层叠；$\Tor^d\simeq[\Quot^{\circ,d}_{\cO_X^{\oplus d}}/\GL_d]$（需 $X$ 真且 $H^0(X,\cO_X)=k$）。
- $\widetilde{\Tor}^d$：完整旗 $0=M_0\subset\cdots\subset M_d=M$，$\length(M_i/M_{i-1})=1$。
- $\pi:\widetilde{\Tor}^d\to\Tor^d$ 忘旗；$o_d$ 记录有序商支撑；$s_d$ 支撑映射；$r_d:X^d\to X^{(d)}$ 对称化。
- 局部模型：$X=\A^1$ 时 $\Tor^d\simeq\mathfrak{gl}_d/\GL_d$；在 $x$ 附近 $\Tor_x^d\simeq\cN_d/\GL_d$。

## 4. 机制
1. 旗叠给出解消；$\pi$ 的纤维是旗的选取。
2. 在无重数轨迹上每个支撑带 $\Gm$ 自同构，形成 $\Gm^d$-band 的胚叠。
3. 刚性化消掉 band 后，$\pi$ 成为有序 $S_d$ 覆盖 $X^{d,\mathrm{rss}}\to X^{(d),\mathrm{rss}}$。
4. $\Spr_E^d=\pi_!o_d^*(E^{\boxtimes d})[d]$ 是反常层；$S_d$ 作用来自 rss 覆盖的 Springer 单值，经中间延拓扩展，不是旗的字面置换。

## 5. 差异与边界
__DIS__

__CAV__

## 6. 证据表
| 证据 | 源 | 页 | 关系 | 作用 |
|---|---|---|---|---|
__EV__

## 7. 任务
| 任务 | 类型 | 证据 | 要求 |
|---|---|---|---|
__TR__

## 8. 质量与缺口
- 状态：candidate；B0/B2 pending。
- `pdf_checked=false`、`human_reviewed=false`；全部 quote 已 source-checked。
- 待核：Kostant 截面存在性（用经典定理，源文只给图）、非 rss 纤维的分层、$\Spr_E^d$ 的 $S_d$ 归一化。

## 9. 变更记录
- 初版：6 证据（E1–E6）/ 8 任务；B2 首评后拆 E6a/E6b、补 E7，共 8 证据。
- B2 首评 24/30 后：拆 E6a/E6b、补 E7 局部模型；改写“非 rss 纤维正维”为逐层核；统一 T04/T07/T08 的系数/纤维措辞。
'''
md=md.replace('__TITLE__',d['title']).replace('__DEF__',d['concept']['definition_zh']).replace('__THM__',d['theorem'])
md=md.replace('__DIS__',dis).replace('__CAV__',cav).replace('__EV__','\n'.join(ev)).replace('__TR__','\n'.join(tr))
Path('THREAD.md').write_text(md,encoding='utf-8')
print('rendered',len(d['evidence']),len(d['tasks']))
