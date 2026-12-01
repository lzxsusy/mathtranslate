# ch18a 块交付报告

| 项 | 内容 |
| --- | --- |
| 块 | ch18a（第 18 章首块） |
| 原书范围 | pp. 311–318（PDF p-323 – p-330） |
| 译稿 | `源码/chunks/ch18a.tex`（442 行） |
| 编译 | error 0 / undefined 0 / missing char 0 / Overfull 0，共 6 页 |
| 交稿时间 | 2026-11-23 |

## 1 结构对照

| 原书编号 | 中文标题 | 原书页 | 译稿行 |
| --- | --- | --- | --- |
| 第 18 章 | 顶点代数与模空间 II | p.311 | 11 |
| §18.1 | 丛的模 | p.311 | 28 |
| 18.1.1 | Kac–Moody 单值化 | p.311 | 46 |
| 18.1.2 | 定理（传递作用） | p.312 | 56 |
| 18.1.3 | 证明 | p.312 | 61 |
| 18.1.4 | 切空间的等同 | p.312 | 81 |
| 18.1.5 | 整体单值化 | p.312 | 115 |
| 18.1.6 | 定理（[BL1, DSi]） | p.313 | 119 |
| 18.1.7 | 注（$G(\mathcal K)$ 更肥） | p.313 | 131 |
| 18.1.8 | 水平 0 处的局部化 | p.313 | 144 |
| 18.1.9 | 命题（$\mathcal U(V)_{\mathrm{out}}$ 被保持） | p.313 | 173 |
| 18.1.10 | 证明 | p.313 | 176 |
| 18.1.11 | 余不变量层 | p.314 | 181 |
| 18.1.12 | 非零水平 | p.314 | 191 |
| 18.1.13 | 多点情形 | p.315 | 256 |
| 18.1.14 | 曲线与丛的模空间 | p.315 | 306 |
| 18.1.15 | Heisenberg 代数的情形 | p.316 | 329 |
| 18.1.16 | 一般局部化原理 | p.316 | 354 |
| §18.2 | 模空间的局部结构 | p.317 | 391 |
| §18.3 | 模空间的全局结构 | p.318 | 428 |

块尾按原书在 p.318 末句 “...by computing the spaces of conformal blocks in the case” 处截断，正文停在半句「……来求 $\Gamma_k$ 的维数：」，末行注释注明续见 ch18b。

## 2 公式核对清单

全部展示式与行内式均回页面图 p-323 – p-330 逐条核对（文字层只作定位用）。

| # | 位置（译稿行） | 公式 | 备注 |
| --- | --- | --- | --- |
| 1 | 87–92 | $G(\mathcal K_x)^{\mathcal P}_{\mathrm{out}}\backslash G(\mathcal K_x)$（resp. $G(\mathcal K_x)_{\mathrm{out}}\backslash G(\mathcal K_x)/G(\mathcal O_x)$） | 上标花体 $\mathcal P$、下标正体 out |
| 2 | 99–101 | $\mathfrak g^{\mathcal P}_{\mathrm{out}}\backslash\mathfrak g(\mathcal K_x)/\mathfrak g(\mathcal O_x)$ | 切空间 |
| 3 | 104–107 | $H^1(X,\mathfrak g_{\mathcal P})\simeq\mathfrak g^{\mathcal P}_{\mathrm{out}}\backslash\mathfrak g(\mathcal K_x)/\mathfrak g(\mathcal O_x)$ | 小平–Spencer |
| 4 | 108–111 | 其中 $\mathfrak g^{\mathcal P}_{\mathrm{out}}=\Gamma(X\setminus x,\mathfrak g^{\mathcal P}_{\mathrm{out}})$ | 原书自指，见 §5 |
| 5 | 122–128 | $\widetilde{\mathfrak M}_G(X,x)\simeq G(\mathcal K_x)_{\mathrm{out}}\backslash G(\mathcal K_x)$；$\mathfrak M_G(X)\simeq G(\mathcal K_x)_{\mathrm{out}}\backslash G(\mathcal K_x)/G(\mathcal O_x)$ | `aligned`，两行 |
| 6 | 186–189 | $H^{\mathcal P}(X,x,V)=\mathcal V_x/U^{\mathcal P}_{X\setminus x}(\mathcal V_x)\cdot\mathcal V_x$ | 定义 10.1.6 |
| 7 | 205–207 | $\theta_W=\det R^\bullet\pi_*W_{\mathfrak P}$ | 万有丛用哥特体 $\mathfrak P$ |
| 8 | 209–212 | $\bigwedge{}^{\max}H^0(X,W_{\mathcal P})\otimes\bigwedge{}^{\max}H^1(X,W_{\mathcal P})^*$ | |
| 9 | 219–221 | $\bigwedge_W\simeq\bigwedge{}^{\otimes\dim W}$ | 指数为 $\otimes\dim W$ |
| 10 | 228–231 | $cas(\mathfrak g)=2h^\vee$；$\bigwedge_{\mathfrak g}$ 上水平 $2h^\vee$ | $cas$ 与 ch03 一致用斜体 |
| 11 | 242–246 | $\theta_W^{-1}\simeq\mathcal L_G^{\otimes cas(W)}$，`\tag{18.1.1}`、`\label{eq:18.1.1}` | 全书唯一编号式 |
| 12 | 384–388 | $\mathfrak G=\mathcal K_x$，$\mathcal G_+=\mathcal O_x^\times$，$\widehat{\mathcal P}_x$ | 原书符号问题，见 §5 |

行内式另核：$G(R\widehat\otimes\mathcal O_x)$、$\mathfrak g_{\mathcal P}=\mathcal P\times_G\mathfrak g$、$t^k\sum_{i>N}a_it^i$、$C^{\mathcal P}(X,x,V_k(\mathfrak g))$、$\mathrm{Hom}_{\mathfrak g_{\mathrm{out}}}(L_k(\mathfrak g)_x,\mathbb C)$、$L=v_0(\mathfrak g)$、$\mathrm{Lie}(L)=\mathfrak g(\mathcal K)$、$\mathcal G(\mathcal V)$/$\mathcal G(L)$/$\mathcal G(V)_+$、$U_{X\setminus x}(V)$、$W_{\mathfrak P}=\mathfrak P\times_G W$、$\mathcal C\ell_W$、$\mathcal D_{cas(W)}$、$\theta_{\mathfrak g}$、$\mathfrak M_{G,g,1}$/$\widetilde{\mathfrak M}_{G,g,1}$/$\widetilde{\mathfrak M}_{G,g,n}$、$\mathrm{Aut}\mathcal O\ltimes G(\mathcal O)$、$\mathrm{Der}\mathcal K\ltimes\mathfrak g(\mathcal K_x)$、$\mathrm{Vir}\ltimes\widehat{\mathfrak g}$、$\mathrm{Aut}_+\mathcal O\ltimes G^+(\mathcal O)$、$J(X)$、$\widehat J(X)$、$v_0(\mathfrak g)$。

## 3 译注清单

全书通例：`\zhnote` 渲染为脚注「【译注】…」，故均以「【原文如此】/注意」起句并带来源。

| # | 位置（译稿行） | 落点 | 内容摘要 | 依据标注 |
| --- | --- | --- | --- | --- |
| ① | 109 | 脚注 | §18.1.4「其中…」等号两端同一符号，自指；按前句应作 $\Gamma(X\setminus x,\mathfrak g_{\mathcal P})$ | [来源：原书 p. 312 页面图] |
| ② | 248 | 脚注 | §18.1.12「Picard 群 $\mathfrak M_G(X)$」漏 of/Pic，否则与「同构于 $\mathbb Z$」矛盾；§18.2 同页印作 “the Picard group of $\mathfrak M_G(X)$” | [来源：原书 p. 315、p. 317 页面图对照] |
| ③ | 299 | 脚注 | §18.1.13 末段主丛箭头左端印作带帽的 $\widehat{\mathfrak M}_G(X)$，同段前句所记却是 $\widetilde{\mathfrak M}_G(X)$；按文意左端应为总空间 | [来源：原书 p. 315 页面图，与同段 $\phi_i$ 定义对照] |
| ④ | 403 | 脚注 | §18.2 易错点：$\mathcal D_k$-模纤维的对偶给出共形块，$\mathcal D_k$ 自身纤维的对偶给出形式邻域上的截面；两者混同是读本节最常见的错误 | [来源：原书 p. 317 相邻两句对照] |
| — | 382 | 行内 | §18.1.16 第三条 bullet 线丛情形的主齐性空间印作 $\widehat{\mathcal P}_x$（应为 $\widehat{\mathcal L}_x$），照排并加行内标记 | 不加脚注，登记见 §5 |

## 4 新增术语

向 `工程文件/work/glossary.tsv` 末尾追加 8 条（已按英文键查重，无重复）：

| 英文 | 中文 | 等级 | 依据 | 首现 |
| --- | --- | --- | --- | --- |
| TDO (twisted differential operator) | TDO（扭微分算子） | B | 原书 §18.1.11（p.314）“TDO sheaf” | ch18a |
| theta line bundle | theta 线丛 | A | 原书 §18.1.11（p.314） | ch18a |
| adjoint bundle | 伴随丛 | B | 原书 §18.1.4（p.312） | ch18a |
| gluing construction | 粘贴构造 | B | 原书 §18.1.3（p.312） | ch18a |
| Picard group | Picard 群 | B | 原书 §18.1.12（p.315） | ch18a |
| Jacobian variety | Jacobi 簇 | B | 原书 §18.1.14（p.316） | ch18a |
| Harish-Chandra pair | Harish-Chandra 对 | B | 原书 §18.1.13（p.315） | ch18a |
| enveloping vertex algebra | 包络顶点代数 | A | 原书 §16.1.11（p.270）；ch16a 已用未登记 | ch16a |

已在 glossary 中、本块沿用而未新增：moduli stack 模叠、Harish-Chandra localization、conformal block 共形块、ind-group ind-群、formal neighborhood 形式邻域、Lie algebroid 李代数胚、local Lie algebra 局部李代数、torsor 主齐性空间、polydifferential 多重微分、bootstrap condition 自举条件。

## 5 原文笔误与疑点

明细见 `工程文件/block-reports/ch18a-formula-fixes.tsv`（6 条）。要点：

1. p.312「其中 $\mathfrak g^{\mathcal P}_{\mathrm{out}}=\Gamma(X\setminus x,\mathfrak g^{\mathcal P}_{\mathrm{out}})$」自指（脚注①）。
2. p.313「$(\mathcal P,s)\in\mathfrak M_{g,1}$」漏波浪号（应为 $\widetilde{\mathfrak M}_{g,1}$）；照排，仅登记。
3. p.315「the Picard group $\mathfrak M_G(X)$」漏 of/Pic（脚注②）。
4. p.315 主丛「$\widehat{\mathfrak M}_G(X)\to\widetilde{\mathfrak M}_G(X)$」装饰不一致（脚注③）。
5. p.316「$\mathcal O_X^\times$-bundle $\widehat J(X)$」以 $X$ 代 $x$；照排，仅登记。
6. p.317 线丛情形印作 $\widehat{\mathcal P}_x$（应为 $\widehat{\mathcal L}_x$）；照排 + 行内【原文如此】。

另有两处**不算笔误、但需合册时留意**：
- p.313「any vector $x\in\mathfrak g$」借用了点的字母 $x$ 表示李代数向量，照译未改。
- p.314 $\mathcal D_k\simeq\widetilde\Delta(\mathcal V_k(\mathfrak g)_x)$ 与 §18.2 的 $\mathcal D_k\simeq\Delta(\mathcal V_k(\mathfrak g)_x)$ 一个带波浪、一个不带，均照原书排。

## 6 图表与排版

- p.316 的「Heisenberg / Kac–Moody / Virasoro ↔ 线丛 / $G$-丛 / 复结构」三段对照，原书称 diagram 且无编号，译为 `center` + `tabular{ccc}`，`$\longleftrightarrow$` 居中，不用 figure、不加编号、不加竖线。
- 全块无其他图、无表；未使用 `\srcpage`（无重绘图）。
- 唯一编号式为 (18.1.1)，其余展示式均 `\[ \]`。
- Overfull 0、Underfull 0。

## 7 未决事项与合册注意

1. **§18.4 与定理 18.4.4 的标签不在本块**：按块边界（pp.311–318）与 `ch18b.txt` 起始页（p.319 起 §18.4），`\label{sec:18.4}` 与 `\label{thm:18.4.4}` 由 ch18b 提供，本块不写（否则 multiply defined）。任务书里这两条命名要求应由 ch18b 满足。
2. **ch18b 的 `thm:18.4.4` 用裸 `\label`**：`ch18b.tex:107` 是 `\statement{定理}{18.4.4}{} … \label{thm:18.4.4}`，未用 `\stmtlabel{18.4.4}{thm:18.4.4}`，合册后 `\ref{thm:18.4.4}`（`ch15b.tex:604` 引用了它）将得到 “18.4” 而非 “18.4.4”。建议 Lead 转告 ch18b 改为 `\stmtlabel`。
3. **契约中「不写章标题」一句**系 b 块样板文字；本块为第 18 章首块，按 STYLE_GUIDE §4 与任务书写了 `\chapter{顶点代数与模空间 II}` 与 `\label{ch:18}`。
4. **记号约定**：模空间一律哥特体 `\mathfrak M`（与页面图一致）；$Aut_x$ 用斜体（页面图如此，ch06a/ch06b 同），与 ch17b 的花体 `\mathcal Aut_X` 不同；W-代数写作 `$\mathcal W$-代数`（页面图为花体 W），ch15a 作 `W-代数`，合册时需统一。
5. 正文交叉引用一律写死数字（「定理 17.3.2」「(7.2.3)」「§9.5.3」），与 ch09/ch16b/ch17a/ch17b/ch18b 的既有做法一致，未用 `\ref`/`\eqref`。
6. 本块未使用 `\term`（全书首现无法判定），新术语只入 glossary。

## 8 自检

在 `源码` 目录执行：

```
python tools/check_chunk.py ch18a
```

输出（控制台为 GBK，此处转写）：

```
ch18a 通过
页数 ? | error 0 | undefined 0 | missing char 0 | Overfull 0
```

页数取 `_build/ch18a/check_ch18a.log` 的 `Output written ... (6 pages)`，即 **6 页**（脚本的页数正则对含全角括号的路径失效，故显示 `?`）。
