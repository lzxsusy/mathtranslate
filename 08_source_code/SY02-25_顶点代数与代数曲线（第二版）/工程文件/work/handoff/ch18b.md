# ch18b 交接单

**状态**：完成（2026-11-23），已通过 `check_chunk.py ch18b` 自检。

**范围**：第 18 章 §18.3 末段–§18.6，原书 pp.319–327（底本 PDF p-331–p-339；p-340 即原书 p.328 为空白页）。

**块边界**
- 起：p.319 首行 "of ℙ¹ and three points with insertions of integrable ĝ-modules of level k"（p.318 末句 "…in the case" 之后的续句）。译稿以「…… 即曲线取 $\mathbb{P}^1$、其上取三个点，插入水平为 $k$ 的可积 $\widehat\fg$-模。」开头，**不设标题**，省略号即页缝标记。
- 止：p.327 §18.6 末句「手征 de Rham 复形的 orbifold 版本由 [FrSz2] 引入。」
- 本块**不写 `\chapter`**；含 `\section` 三个：§18.4 临界水平下仿射代数的局部化、§18.5 手征 de Rham 复形（标签 `sec:18.5`）、§18.6 文献注记。

## 交付物

| 文件 | 内容 |
| --- | --- |
| `源码/chunks/ch18b.tex` | 正文 509 行、19 252 字符、汉字 4 564 个 |
| `工程文件/block-reports/ch18b-report.md` | 结构对照、公式核对、译注清单、笔误疑点、合册注意 |
| `工程文件/block-reports/ch18b-formula-fixes.tsv` | 5 条（4 条加【原文如此】，1 条备查） |
| `工程文件/work/handoff/ch18b.md` | 本文件 |
| `工程文件/work/glossary.tsv` | 末尾追加 4 行 |

## 自检结果

```
$ python tools/check_chunk.py ch18b
ch18b    通过
  页数 ? | error 0 | undefined 0 | missing char 0 | Overfull 0
_build/ch18b/check.log: Output written on check_ch18b.pdf (7 pages)
```

- 原书 9 页 → 中文 7 页（行距与字号差，正常）。
- check PDF 上节号显示 **17.4 / 17.5 / 17.6**：`check_chunk.py` 对 b 块只写 `\setcounter{chapter}{17}`，且本块不写 `\chapter`，故如此；合册后自动恢复 18.4–18.6。与 ch15b/ch16b 相同，非错误。
- 脚本打印「页数 ?」是路径折行导致的正则失配，页数以 `check.log` 的 `(7 pages)` 为准。

## 编号与标签

`\tag` 5 条：(18.3.1)、(18.4.1)、(18.4.2)、(18.5.1)、(18.5.2)（与页序一致）。无编号显示式 21 个。
`\statement` 5 个：引理 18.4.1、证明 18.4.2、定理 18.4.4、定理 18.4.8、引理 18.5.3。`\para` 11 个。
标签 12 个：`eq:18.3.1`、`eq:18.4.1`、`eq:18.4.2`、`eq:18.5.1`、`eq:18.5.2`、`sec:18.4`、`sec:18.5`、`sec:18.6`、`thm:18.4.1`、`thm:18.4.4`、`thm:18.4.8`、`thm:18.5.3`。
跨块引用一律写文字（「§17.2.14」「定理 12.3.6」「命题 16.8.4」「§20.5.2」等），本块 `\ref` 0 次。

## 与邻块的衔接

- **ch18a**：其末句应止于 p.318 末「…来求 $\Gamma_k$ 的维数：」；本块首句接「…… 即曲线取 $\mathbb{P}^1$……」。`ch18a.tex:7` 已声明 `sec:18.4`、`thm:18.4.4` 由本块提供——本块确已提供，且另提供 `thm:18.4.1`、`thm:18.4.8`。
- **ch19a**：§18.6 是第 18 章末节，第 19 章自 §19.1 起，无重叠。
- (18.3.1) 的 display 与「若能自然地定义共形块上的乘积」整段都在 p.319，故本块自带 `\tag{18.3.1}`，**ch18a 不应再有**这条编号。

## 新增术语（已追加至 glossary.tsv）

| english | 中文 | 级别 | 出处 |
| --- | --- | --- | --- |
| fusion algebra | 融合代数 | B | p.319（本块 `\term` 首现） |
| root datum | 根数据 | B | p.323 |
| gerbe | gerbe（不译） | C | p.326 |
| holonomic | holonomic（不译） | C | p.323（与 ch13「holonomic 微分方程组」一致，本次补登） |

复用已有词条：critical level 临界水平、quasi-conformal 拟共形、coinvariant 余不变量、chiral de Rham complex 手征 de Rham 复形、projective connection 射影联络、lacing number **lacing 数**（ch14 已定，勿写「花边数」）、Weyl algebra 外尔代数、Fock space/representation 福克空间/福克表示、theta function、uniformization theorem 单值化定理、Hecke eigensheaf Hecke 特征层。

## 合册注意（记号铁律）

1. **丛模叠**：本块与 ch18a 用 `\mathfrak M_G(X)`（ch18a 41 处、本块 28 处，合计 68 处）；`intro_b.tex`（2 处）与 `ch20a.tex`（5 处）用 `\mathcal M_G(X)`。原书印花体 $\mathcal M$。**合册前全书统一一次**；若改 `\mathcal`，只需对 ch18a/ch18b 全局替换，其余不动。
2. **共形块空间用普通字母**：$C(X,x,V)$、$C^L(X,x,V_\Z)$、余不变量 $H(X,x,V)$——不加 `\mathcal`（ch09 起的全书惯例，虽原书为花体）。
3. **圆盘**：普通 $D$、$D_x$；`\DD` 只留给 D-模层 $\mathcal D$、$\DD'$、$\DD_{-h^\vee}$。注意 §18.4.7 的 $\DD'$ 是**加撇**的层（$\mathcal L_G$ 的 $(-h^\vee)$ 次幂上的微分算子层）。
4. **两套花体 V**：顶点代数本身用正体 $V_k(\fg)$、$V_{-h^\vee}(\fg)$；配上曲线后的扭丛与模族用花体 $\mathcal V_{-h^\vee}(\fg)$、$\mathcal V_{\rho,x}$（原书如此，勿统一）。
5. **中心**：$\mathcal Z(V)$（顶点代数中心）与 $\mathfrak z(\widehat\fg)$（临界水平中心，原书 fraktur z）并存，勿混。
6. **对偶**：${}^{L}\fg$、${}^LG$、$\Op_{{}^{L}\fg}(X)$，写在前置上标位置（`{}^{L}`）。
7. **§18.5 的层与代数**：$\widetilde A_N$（外尔代数）、$C\ell_N$（Clifford）、$\bigwedge^\bullet_N$（用 `\bigwedge^\bullet`，与 ch09/ch15b 同）、$\widehat M_N$、$\widehat\Omega^\bullet_N$、$\widetilde W_N$、$\widetilde{\Aut}\OO_N$、$\OO_N$、$\Omega^i_N$、$T_N$、$A^{\le i}_N$。
8. **其他就地写法**：`\operatorname{Loc}_{{}^{L}G}(X)`（preamble 无 `\Loc`）；`\Sym'(vir_{-6})` 的 `vir` 用普通斜体（与 ch16a 一致，**未**加 `\mathit`/`\mathrm`）；`\Spec\C[S_n]_{n\le-2}=\Op_{\fsl_2}(D)`；`\partial_t^2-q(t)`。
9. **分次环**：p.319 原书把 $\bigoplus_{k\ge0}\Gamma_{Nk}$ 与 $\bigoplus_{k\ge0}C(X,x,L_k(\fg))$ 并列写出（等号两侧各写一遍），译文照排，勿「化简」。
10. **别动**：`preamble.tex`、`main.tex`、其他 `chunks/*.tex`。本块未新增宏、未新增 bib 键。

## 页面图核对提示（给后续块）

本机 poppler 缺 Adobe-GB1 语言包，`pdftoppm`/`pdftotext` 会把中文整页丢字（报 `Missing language pack for 'Adobe-GB1'`）——文档本身没问题。看版面用：
`gs.exe -q -dNOPAUSE -dBATCH -sDEVICE=png16m -r120 -sOutputFile=out-%d.png check_ch18b.pdf`
或 `mutool draw -q -r 105 -F png`。底本文字层会把 $\bigwedge^\bullet_N$ 压成 $V^\bullet_N$、把花体 $\mathcal V$ 压成正体 $V$、把上下标压平，**公式必须回页面图核**。
