# ch06a 交接单

**状态**：完成（待合册复核）
**范围**：第 6 章章首 + §6.1–§6.4，原书 pp.99–110（底本 PDF p-111–p-122）
**块边界**：起于 `\chapter{顶点代数丛}\label{ch:6}` 与 4 段章导语，止于 p.122 末行公式
`R(\rho)Y(A,\rho(z))R(\rho)^{-1}(\rho'(z))^\Delta dz^\Delta`。
p.123 首句「由命题 6.4.4，此表达式与 $Y(A,z)dz^\Delta$ 相合，命题得证」归 ch06b，本块未写。

## 交付物

| 文件 | 内容 |
| --- | --- |
| `源码/chunks/ch06a.tex` | 全块译稿，664 行；9 条编号公式、40 组无编号 display、14 条编号断言、10 个编号段落、5 条 `\zhnote` |
| `工程文件/block-reports/ch06a-report.md` | 结构对照（29 项）、公式核对清单、笔误表（3 条）、新增术语（8 条）、疑点（6 条） |
| `工程文件/block-reports/ch06a-formula-fixes.tsv` | 3 条原文笔误，含原文/应为/依据/处理 |
| `工程文件/work/glossary.tsv` | 末尾追加 8 条术语（standard disc … primary field） |
| `工程文件/work/handoff/ch06a.md` | 本文件 |

## 自检结果

```
tools/check_chunk.py ch06a
error 0 | undefined 4 | missing char 0 | Overfull 0
Output written ... (10 pages)
```

- 逐页目视（PyMuPDF 110 dpi 渲染 `_build/ch06a/pg1.png`…`pg10.png`）10 页：无溢出、无缺字、无公式越界；脚注 5 条均落在正确段落。
- `undefined 4` 全是跨块 `\ref`：`sec:6.5`（ch06b）、`sec:2.4`（ch02b）、`sec:1.4`（ch01，两处），均已核实存在于对应块。
- 页数：`check_chunk.py` 显示「页数 ?」是日志路径折行导致解析失败，实际 10 页（preamble + 本块），非原书 12 页。

## 合册注意

1. `main.tex` 尚未 `\include` 本章（由负责人统一挂入）。本块的 `\chapter` 把章号置 6、节计数器归零，四个 `\section` 依次编为 6.1–6.4；**ch06b 不得再写 `\chapter`**（它已改用 `\setcounter{section}{4}`，合册时该行应删除或保留均不影响编号，请负责人在 `\include` 后核对）。
2. label 已就位：`ch:6`、`sec:6.1`–`sec:6.4`、`eq:6.1.1`–`eq:6.1.3`、`eq:6.3.1`–`eq:6.3.5`、`eq:6.4.1`、`thm:6.1.4`、`thm:6.1.6`、`thm:6.2.1`、`thm:6.3.2`、`thm:6.3.5`、`thm:6.4.4`、`thm:6.4.7`、`def:6.3.4`、`def:6.4.1`。
   - **ch06b 必须定义 `sec:6.5`**：本块章导语写的是 `\S\ref{sec:6.5}`（已确认 ch06b 有该 label）。
3. 块内公式用 `\eqref`；跨块一律写原书字面编号（公式 (2.4.2)(3.3.1)(3.3.12)(4.4.3)(5.3.8)、引理 6.5.6、§1.2.1、§5.3.1、§8.3.1、§9.1.2、§17.1.3、§18.4、§§4.4.3 与 5.5.5、§A.1、§A.1.2），不依赖其他块是否已挂入。
4. 未改动 `preamble.tex`、`main.tex`、其他 chunk；仅按契约在 `work/glossary.tsv` **末尾追加** 8 条术语。

## 记号约定（供 ch06b 及第 7 章沿用）

- **正体 $V$** = 顶点代数；**花体 $\mathcal V$** = 曲线上的丛、扭 $\mathcal V_x$、真空模 $\mathcal V_k(\fg)_x$、截面 $\mathcal Y_x$（页面图如此，文字层全讹成正体）。
- $D=\Spec\C[[z]]$ 标准圆盘；$D_x=\Spec\OO_x$ 抽象圆盘；$D_x^\times=\Spec\KK_x$ 去心圆盘。
- 引理 6.1.4 与命题 6.4.7 的微分符号是 $\varpi_x$（**不是** $\varphi$）；留数 $\Res_x$。
- 同构 $\iota_{t_x,x}\colon V\to\mathcal V_x$（`\iota`）；$\Aut_x$ 为 $D_x$ 上全体坐标，右作用 $t_x\cdot\rho=\rho(t_x)$，$(\rho*\mu)(t)=\mu(\rho(t))$。
- 群函子 $\underline{\Aut}\OO=\varinjlim\Spec\C[a_0,a_1,a_1^{-1},a_2,a_3,\dots]/(a_0^N)$；形式加法群 $\widehat{\mathbb G}_a=\operatorname{Spf}\OO$（preamble 无 `\Spf`，本块用 `\operatorname{Spf}`）。
- 复合律 $(\rho_1*\rho_2)(z)=\rho_2(\rho_1(z))$；半直积下标用 $\Aut_+\OO$。
- 费米顶点超代数用 `\bigwedge`（与 ch05a/ch05b 一致），**不是** $V$。
- Virasoro 场 $T(z)=\sum L_nz^{-n-2}$；$z^{j+1}\partial_z\mapsto-L_j$，$L_{-1}=-\partial_z$，$L_0=-z\partial_z$。
- 向量场对应的算子用粗体 $\mathbf v=-\sum v_nL_n$（`\mathbf v`）。
- $\widetilde R(\rho)$（场空间上的作用）与 $R(\rho)$（$V$ 上的作用）严格区分。
- `\overset{\mathrm{def}}{=}` 表示定义式；`\mathrm{reg.}`（正体 reg + 句点）。
- 群/李代数图用 `array{ccc}`，两列 $\cap$ 的个数不同（左 1、右 2），不要合并成 tikzcd。

## 术语

- 新增 8 条已并入 `glossary.tsv`：standard disc 标准圆盘、abstract disc 抽象圆盘、differential 微分、one-form 一次形式、group functor 群函子、prounipotent proalgebraic group 幂单投射代数群、primary vector 原初向量、primary field 原初场。
- 沿用：顶点代数丛、共形/拟共形顶点代数、共形维数、真空模、扭、torsor 主齐性空间、形式坐标、留数。

## 需要负责人决定的事

1. **glossary 订正**：现有 `torsor … 首现 ch06b`、`twist … 首现 ch07` 与实际不符（本块 §6.1.7、§6.4.6 已首现），请改为 `ch06a`。
2. **丛的记号统一**：本块用 $\mathcal V$，ch06b 中段起用 $\mathcal V_X$。建议统一（本块未擅改，因页面图与章导语均作 $\mathcal V$）。
3. **3 条笔误是否回改**：按规范「照排 + 页下【原文如此】+ `\zhnote`」只对 $V_k(\hat\fg)$ 一条执行；另两条为英语行文笔误，中文无法照排，已按文意译出（tsv 备有「应为」列）。

## 遗留风险

1. 6.4.8 的证明在本块末行公式处截断，收尾句在 ch06b 首段；若合册顺序错位，命题 6.4.7/6.4.8 会看似未证完。
2. 章导语 `\S\ref{sec:6.5}` 依赖 ch06b 的 label；若 ch06b 改名，本块显示 ??。
3. 文字层 $V_k(\hat\fg)$（p.101）与 "In contract"（p.100）、"Let V is"（p.107）三处已登记；若日后以 OCR 文本复核，勿按文字层「改正」。
4. $\varpi_x$ 若被误改成 $\varphi_x$，引理 6.1.4 与命题 6.4.7 的记号将与页面图不符（文字层正是 φ，容易误判）。
