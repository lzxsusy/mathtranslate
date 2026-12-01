# ch16b 交接单

**状态**：完成（待合册复核）
**范围**：第 16 章 §16.4 尾（原书 p.279 上半）＋ §16.5–§16.9，原书 pp.279–290（底本 PDF p-291–p-302）
**块边界**：开头先接 ch16a 末句「…也就是说，$G$-丛上的联络诱导出」续译 §16.4.9–§16.4.10（p.279 上半），随后才是 §16.5 标题；止于 p.290 §16.9 末句「经典 Drinfeld–Sokolov 约化最初正是在 [DS] 中引入的。」。本块**不写 `\chapter`**；章标题与 §16.1–§16.4 主体在 ch16a。
**接缝注意**：ch16a 末行是断句（无句号，后附注释「原文在 p.278 末句 "a connection on" 处截断，续见 ch16b。」），ch16b 第一段直接从「伴随丛上的一个联络；……」起笔，**合册时不要把两段接成一句或补标点**。

## 交付物

| 文件 | 内容 |
| --- | --- |
| `源码/chunks/ch16b.tex` | §16.4 尾＋§16.5–§16.9，684 行、汉字 6 278 个；5 条 `\tag` 编号公式（(16.5.1)、(16.6.1)–(16.6.3)、(16.7.1)）、15 个无编号显示式、14 个 `\para`、14 个 `\statement`、4 条 `\zhnote`；无 `\ref`（跨块引用全写文字） |
| `工程文件/block-reports/ch16b-report.md` | 结构对照（32 行）、公式核对清单（5 条编号式＋三十余条关键无编号式）、译注清单、新增术语、笔误与疑点、排版说明、未决事项 |
| `工程文件/block-reports/ch16b-formula-fixes.tsv` | 5 条：1 条照排＋【原文如此】、1 条英文衍字备查、3 条疑点备查 |
| `工程文件/work/handoff/ch16b.md` | 本文件 |
| `工程文件/work/glossary.tsv` | 末尾追加 12 条（见下）；既有行内容未动（行尾统一为 LF，原文件 CRLF/LF 混排） |

## 自检结果

```
tools/check_chunk.py ch16b
error 0 | undefined 0 | missing char 0 | Overfull 0
check_ch16b.pdf: 9 pages

tools/check_coverage.py
ch16b  OK  原文 28, 中文覆盖 28, 缺 0
```

- 页数：本机 `pdfinfo`／`_build/ch16b/check_ch16b.log` 的 `Output written ... (9 pages)`；脚本自身页数正则被折行路径破坏显示「?」，与 ch15b 同。
- **节号显示 15.5–15.9 是脚本行为**：`check_chunk.py` 对 b 块只写 `\setcounter{chapter}{15}`，块内无 `\chapter`，故计数器停在 15。合册后为 16.5–16.9，不是编号错误。
- **渲染坑**（与 ch15b 相同）：本机 poppler 缺 Adobe-GB1 语言包，`pdftoppm`/`pdftotext` 会把中文整页丢字；看版面用 `mutool draw -q -r 105 -F png`。已用 mutool 逐页目视 9 页：无溢出、无缺字、两个矩阵与 itemize 位置正常、4 条脚注均落在被注段落所在页。

## 新增术语（12 条，已追加至 `glossary.tsv` 末尾）

tautological Poisson structure 重言泊松结构／hamiltonian reduction 哈密顿约化／moment map 矩映射／involutive ideal 对合理想／loop space 环路空间／Griffiths transversality Griffiths 横截性／classical W-algebra 经典 W-代数／reduced Poisson manifold 约化泊松流形／Kirillov–Kostant structure Kirillov–Kostant 结构／vertex Poisson superalgebra 顶点泊松超代数／subprincipal symbol 次主象征／coisson algebra coisson 代数。

## 合册注意（记号铁律，不可全局替换）

1. **oper 保留原文**，不译；`$\fg$-oper`、`$GL_n$-oper`、`$SL_n$-oper`、`$PGL_n$-oper` 同。
2. **$\operatorname{Proj}$** 是本块临时写法（preamble 无 `\Proj`）：射影联络的空间记 `\operatorname{Proj}`，带脚标时 `\operatorname{Proj}_{\frac c6}`；**$\mathbf O$**（开 $B$-轨道）用 `\mathbf O`，与字母 $O$、$\OO$ 区分。
3. **$\fn_\pm,\fb_\pm$** 与 ch15a/ch15b 一致用 fraktur；$\mathfrak a_+$、$\mathfrak a$ 就地写 `\mathfrak`。p.289 原文该处疑排粗体正体 $\mathbf n_+$，本块统一 fraktur，未单列笔误。
4. **$\mathbf k$ 与 $k$**：粗体是形式变量（$\C[\mathbf k^{-1}]$），普通是取值；`$d_{\mathbf k}=d_{st}+\mathbf k\chi$`、`$C^\bullet_{\mathbf k}(\fg)$`、`$\mathcal W_{\mathbf k}(\fg)$`、`$C^\bullet_\infty(\fg)$`、`$\mathcal W_\infty(\fg)$` 不可混。同理 `$\mathbf h$` 与 `$h$`。
5. **两端指数方向**：$\mathcal E_1\simeq\Omega^{\frac{n-1}{2}}$（p.283）；算子 $\Omega^{\frac{-n+1}{2}}\to\Omega^{\frac{n+1}{2}}$（p.284，原书负号在分子上，已照录）。
6. 分数指数一律 `\frac`（如 `\Omega^{\frac{n-1}{2}}`、`\operatorname{Proj}_{\frac c6}`），与全书一致；矩阵用 `pmatrix`（本块三处：式 (16.6.1)、(16.6.2)、$p_-dt$）。
7. 跨块引用写文字（「第 15 章」「§16.4.3」「引理 15.2.7」「推论 15.4.6」「定理 16.3.2」「引理 16.4.5」），**不要**改成 `\ref`；合册若要统一，需另起一轮全库替换。
8. **$\mathcal{C}onn$**（联络空间）沿用 ch16a 的 `\mathcal{C}onn` 花体写法，本块已把原先一处 `\operatorname{Conn}` 统一过来；$\mathcal{C}onn_{\mathcal P}$ 同。$\hat\fg^{\mathcal P}$ 的上标是花体 $\mathcal P$。

## 待合册确认

1. ch16a 末行断在「…也就是说，$G$-丛上的联络诱导出」（无句号，附注释指向 ch16b）；本块首段从「伴随丛上的一个联络；……」续起，再接 `\section{Virasoro 泊松结构}`。合册时应保持这两段相接、不要补标点或合并。
2. `thm:16.5.1`…`thm:16.8.4` 共 13 个标签暂无外部引用者；如后续块要引，按编号取用。
3. 原文笔误 2 条需在合册版式下复查观感：p.288 的 $\mathcal C'(\fg))/N_+[[t]]$ 多括号（已排）＋脚注 4；p.284 的「as in at」在中文里已自然消解（无标记）。
