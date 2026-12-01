# ch16a 交接单

## 状态 / 范围 / 块边界

- 状态：**已交付**。`源码/chunks/ch16a.tex` 编译通过（error 0 / undefined 0 / missing char 0 / Overfull 0），10 页。
- 范围：第 16 章章首 + §16.1–§16.4，原书 pp.267–278（PDF p.279–290），含编号项 16.1.1–16.1.16、16.2.1–16.2.7、16.3.1–16.3.5、16.4.1–16.4.8，共 36 项。
- 块首：`\chapter{顶点李代数与经典极限}` + `\label{ch:16}`，无须承接前块。
- 块尾：按原书 p.278 末句截断，译稿最后一句为「也就是说，$G$-丛上的联络诱导出」，其后以 `%` 注释标明截断。**ch16b 必须以该句的宾语续起**（原文：a connection on a $G$–bundle induces a connection on …），勿在 ch16a 末尾补句号。

## 交付物

| 文件 | 说明 |
| --- | --- |
| `源码/chunks/ch16a.tex` | 正文译稿，651 行，10 页 |
| `工程文件/block-reports/ch16a-report.md` | 结构对照、公式核对、译注清单、笔误清单、排版说明 |
| `工程文件/block-reports/ch16a-formula-fixes.tsv` | 原书笔误/疑点 6 条（6 列，制表符分隔） |
| `工程文件/work/glossary.tsv` | 末尾追加 ch16a 新增术语 10 条（未改动既有行） |

## 自检结果

```
> python tools/check_chunk.py ch16a
============
ch16a     通过
  页数 ?  | error 0 | undefined 0 | missing char 0 | Overfull 0
```

（「页数 ?」是脚本对长路径的既有解析问题；实际页数取自 `_build/ch16a/check_ch16a.log`：`Output written ... (10 pages)`。该 log 中 Underfull 计数为 0。）

逐页目视（mutool 渲染 10 页 PNG）：章首无空页；四条译注中两条落在页底且无孤行；无 Overfull 竖线；16.1.12 的行内长公式已改为 display，原「整行拉松」现象消失。

## 合册注意（记号铁律）

1. **黑体形式变量**：水平用 $\mathbf{k}$，中心荷用 $\mathbf{c}$——$\C[\mathbf{k},\mathbf{k}^{-1}]$、$V_{\mathbf{k}}$、$V'_{\mathbf{k}}$、$V^\lambda_{\mathbf{k}}$、$\mathbf{k}^{-1}\cdot V'_{\mathbf{k}}$、$\Vir_{\mathbf{c}}$、$\Vir^\lambda_{\mathbf{c}}$、$((\lambda/\mathbf{c})\cdot\Vir^\lambda_{\mathbf{c}})$。特化取值写正体 $k\in\C^\times$：$V_{\mathbf{k}}/((\mathbf{k}-k)\cdot V_{\mathbf{k}})\cong V_k$。**二者不可混**（见译注 #4）。
2. **上划线**：$\overline{J}^a_m=\mathbf{k}^{-1}J^a_m$（16.3.1）、$\overline{J}^a_m=\frac{\lambda}{\mathbf{k}}J^a_m$（16.3.4）、$\overline{L}_m=\frac{\lambda}{\mathbf{c}}L_m$（16.3.5）；但 16.3.3 第二式上划线盖住整个括号：$[\overline{J}^a_r,\overline{J}^b_s]=\mathbf{k}^{-1}\bigl(\overline{[J^a,J^b]}_{r+s}+(J^a,J^b)\delta_{r,-s}\bigr)$。原书如此，切勿「统一」成只盖 $J$/$L$。
3. **斜体 / 正体**：$vir_c$、$v_k(\fg)$、$Vac(L)$、$Vac_\lambda(L)$ 一律斜体照排（原文如此）；$\Vir_{\mathbf{c}}$ 用正体 `\Vir`。16.3.5 末句的斜体 $Vir^\lambda_\infty$ 是原书笔误，已登记 tsv，合册勿改。
4. **花体**：$\mathcal{Y}_{-,x}$、$\mathcal{Y}^\vee_{-,x}$（16.1.16）、$\mathcal{L}$、$\mathcal{L}^r_{\mathcal{O}_x}$（16.1.15）、$\mathcal{Z}(V)$（16.2.6）、$\mathcal{C}onn$（16.4.3/16.4.7/16.4.8，原书即花体 C + onn）。16.1.16 正文里的 $Y_-$ 是普通斜体，与花体 $\mathcal{Y}$ 不同体（见译注 #2）。
5. **`\statement` 粘连**：preamble 的 `\statement` 末尾带 `\ignorespaces`，正文以数学起首时会与编号粘连。本块在 16.1.7、16.1.9、16.1.12 三处补 `\ ` 解决；其余以汉字起首，与 ch15a 已交付块一致。若后续全书统一修 preamble，本块这三处 `\ ` 可一并撤掉，不影响编译。
6. **跨块引用**：本块对 §1.4、§2.4.4、§4.1.1、§4.1.2、§5.7.2、§6.4.6、§6.5、§11.3.4、§12.2.1、§18.4 及定理 2.3.11、命题 3.2.5、公式 (2.4.2)(3.3.12) 均为纯文本引用，未用 `\ref`，合册不会出现 ??。`\tag` 公式 6 条，label 为 `eq:16.1.1`、`eq:16.1.2`、`eq:16.2.1`、`eq:16.2.2`、`eq:16.3.1`、`eq:16.4.1`。

## 新增术语（10 条，已入 glossary）

polar part 极部｜local Lie algebra 局部李代数｜conformal algebra 共形代数｜symmetric algebra 对称代数｜coadjoint action 余伴随作用｜Hamiltonian operator 哈密顿算子｜residue pairing 留数配对｜Poisson manifold 泊松流形｜Poisson submanifold 泊松子流形｜affine algebra 仿射代数

## 遗留与建议

1. **`Vac(L)` 待全书统一时决断**：本条按原书斜体照排并加译注；若后续确认原书本意为 $\mathrm{Vac}(L)$（真空模的常见记号）或 $V^{\mathrm{ac}}(L)$，只需全局替换 `Vac`，译注 #1 随之删除，正文语义不受影响。
2. **`\mathcal{C}onn` 的观感**：原书即「花体 C + onn」，与「联络空间」的通常写法 $Conn$ 不同。若合册时决定统一为 `\mathrm{Conn}`，需同时改 16.4.3/16.4.7/16.4.8 共 7 处，并同步 ch16b。
3. **译注密度**：4 条 / 10 页，恰在上限，合册若压缩脚注，优先保留 #1（原文笔误）与 #4（记号易混）。
4. 本块未改 preamble.tex、main.tex 及其他块，未执行任何 git 操作，未复制底本 PDF/页面图入仓。
