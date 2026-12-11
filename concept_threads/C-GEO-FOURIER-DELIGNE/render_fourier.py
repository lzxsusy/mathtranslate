import json
from pathlib import Path
d=json.loads(Path('thread.json').read_text(encoding='utf-8'))
def cell(x): return str(x).replace('|','\\|').replace('\n',' ')
ev='\n'.join(f"| {e['evidence_id']} | `{Path(e['source_file']).name}:{e['source_lines']}` | {e['page_pdf']} | {e['relation']} | {cell(e['role'])} |" for e in d['evidence'])
tr='\n'.join(f"| {t['task_id']} | {t['type']} | {','.join(t['source_refs'])} | {cell(t['question'])} |" for t in d['tasks'])
dis='\n'.join('- '+x for x in d['concept']['distinctions'])
cav='\n'.join('- '+x for x in d['caveats'])
md=r'''# Fourier–Deligne 变换与 Fourier 塔

> thread: `C-GEO-FOURIER-DELIGNE` · 状态: candidate · 源: 陈麟 GLC 讲义 ch05

## 1. 一句话
__DEF__

## 2. 核心陈述
__THM__

## 3. 定义与对象
- $V\to S$：秩 $r$ 向量丛；$V^\vee$ 对偶；配对 $\langle-,-\rangle:V\times_S V^\vee\to\A^1$。
- 核：$\langle-,-\rangle^*\cL_\psi$，其中 $\cL_\psi$ 是 $\Ga$ 上的 Artin–Schreier 层。
- 变换：$\cK\in D_c^b(V)$，
  $$\mathsf F_{V/S}(\cK):=p^\vee_!(p^*\cK\otimes\langle-,-\rangle^*\cL_\psi)[r](r/2).$$
- $[r]$：移位；$(r/2)$：Tate 扭转。$r/2$ 可为半整数，系数域须含 $\sqrt q$（$\Qell$ 满足）。
- $D_c^b(V)$：$V$ 上有界构造层的导出范畴；$p,p^\vee$ 是 $V\times_S V^\vee$ 的两个投影。
- 开子叠：$j:\Coh_1'\hookrightarrow\Coh_1^+$，$q:\Coh_1'\to\Tor$ 为商映射；$\Coh_k^+$ 参数化 $(M_k,s:\Omega_X^{k-1}\to M_k)$，$\Coh_k'$ 是 $s$ 在一般点单射的开轨迹。

## 4. 机制
1. **Verdier 对偶**：$p^\vee_!$ 与 $p^\vee_*$ 经 Verdier 对偶只差一个移位和 Tate 扭转；$[r](r/2)$ 恰好抵消该差，故 $\mathsf F$ 对反常 $t$-结构 $t$-正合。
2. **为什么能用于 GLC**：Whittaker 配对把 $\Aut_E'$ 识别为 $\mathsf F(j_!q^*\cL_E)$；难点从“紧支撑推前是否保反常性”转成“$j_!q^*\cL_E$ 是否洁净”。
3. **Fourier 塔**：$F_1=q_1^*\cL_E$，$F_{k+1}=\mathsf F(j_{k,!}F_k)|_{\Coh_{k+1}'}$；最终 $F_n|_{\Bun_n'}=\Aut_E'$ 的 Fourier 描述。
4. **$C_k$ 条件**：$\Ext^1(\Omega_X^{k-1},M_k)=0$ 与 $\operatorname{ndeg}(M_k^{\mathrm{tf}})>nk(2g-2)$；后者保证 Serre 对偶扩张丛与消失定理可用。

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
- `pdf_checked=false`、`human_reviewed=false`；5/5 quote 已 source-checked。
- 待核：$[r](r/2)$ 的 t-正合性证明在 KL85 §2（本讲义只述）；Fourier 塔的 $C_k$ 最终定义在 ch05:87-99，尚未覆盖所有中间层。
- **源文错误**：E2 末句“t-正合函子把单对象送到单对象”过强；t-正合不保简单性。正确说法是：$\mathsf F$ 是范畴等价（KL85；Juteau Cor. 5.2.4）且 t-正合，才保单反常层并排除平移。

## 9. 变更记录
- 初版：5 证据（E1-E5）/ 8 任务；E2 标为 warning；E3 应用、E4 塔、E5 条件。
'''
md=md.replace('__DEF__',d['concept']['definition_zh']).replace('__THM__',d['theorem']).replace('__DIS__',dis).replace('__CAV__',cav).replace('__EV__',ev).replace('__TR__',tr)
Path('THREAD.md').write_text(md,encoding='utf-8')
print('rendered',len(ev),len(tr))
