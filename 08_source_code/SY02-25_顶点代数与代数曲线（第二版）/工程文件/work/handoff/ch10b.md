# ch10b 交接单

**状态**：完成（待合册复核）
**范围**：第 10 章续块，原书 pp.176–186（底本 PDF p-188–p-198）＝ §10.4、§10.5、§10.6，另含 §10.3 在 p.176 的两句收尾与注 10.3.7、注 10.3.8
**块边界**：起于承接 §10.3 的两句（p.176 首段「对曲线 $X$ 及任意顶点代数 $V$……」，ch10a 止于其前一句），止于 p.186 §10.6 末句「……把黎曼面上解析函数的若干等式解释为此类关联函数。」本块**不写 `\chapter`**；章标题与 §10.1–§10.3 在 ch10a。

## 交付物

| 文件 | 内容 |
| --- | --- |
| `源码/chunks/ch10b.tex` | §10.4–§10.6，551 行、汉字 4 410 个；15 条 `\tag` 编号公式（(10.4.1)–(10.4.10)、(10.5.1)–(10.5.5)）、15 个 `\statement`、10 个 `\para`、3 幅图（2 幅 TikZ＋1 个 `tikzcd`）、3 条 `\zhnote` |
| `工程文件/block-reports/ch10b-report.md` | 结构对照（32 行）、公式核对清单（15 条编号式＋十余条关键无编号式）、译注清单、新增术语、疑点、排版说明 |
| `工程文件/block-reports/ch10b-formula-fixes.tsv` | 6 条：2 条原文笔误（照排＋【原文如此】）、4 条备查（字体不一致、口径不一、拼写、同一对象的两种记号） |
| `工程文件/work/handoff/ch10b.md` | 本文件 |
| `工程文件/work/glossary.tsv` | 末尾追加 9 条（见下），未改动既有行 |

## 自检结果

```
tools/check_chunk.py ch10b
error 0 | undefined 0 | missing char 0 | Overfull 0
```

- 页数：脚本的页数正则被折行路径破坏，显示「?」；以 `_build/ch10b/check.log` 的 `Output written ... (10 pages)` 与 PyMuPDF 读 PDF 均为 **10 页**（原书 11 页：中文更紧凑，且本块无跨页占位图）。
- 逐页目视（mutool 120–300 dpi 渲染 10 页）：三幅图位置、尺寸、箭头与标签正常；3 条脚注均落在被注段落所在页；无溢出、无缺字、无公式越界。
- **渲染坑**：本机 poppler（MiKTeX `pdftoppm`/`pdffonts`，`convert_file` 亦走它）缺 Adobe-GB1 语言包，渲染中文会整页丢字并报 `Missing language pack for 'Adobe-GB1' mapping`——那是渲染器的问题，不是 PDF 缺陷。看版面请用
  `mutool draw -q -r 120 -F png -o p.png <pdf> <页>`。`latex_look` 对本块不可用（它在 `_build` 目录编译，`\input{preamble}` 相对路径找不到 preamble.tex）。

## 合册注意

1. **首段衔接**：本块首段是 p.176 的新段落（原文在 p.188 顶端另起段），与 ch10a 末段不合并；合册后应保持两段。
2. **跨块引用一律直书编号，不用 `\ref`**：定理 4.5.1、定理 6.5.4、定理 7.3.2、§5.1.5、命题 5.1.6、§4.1.1、§4.5、§9.1.8、§9.2.11、§9.4.3、§10.3.6、注 2.4.3、第 13 章。块内用 `\eqref`/`\ref`，`undefined 0`。
3. **记号铁律**（合册后不可全局替换）：
   - 顶点代数、模写斜体 `V`、`M`、`M_1,M_2,M_3`；向量丛写花体 `\mathcal V`、`\mathcal V_0`、`\mathcal V_0^\vee`。注 10.3.7 末的 `$H(X,x,V)$` 原书印斜体，与同段花体不一致，**照排，勿改**（见 tsv 第 3 条）。
   - 坐标无关的截面写花体 `\mathcal Y`（`\mathcal Y_0`、`\mathcal Y_{\mathbb{P}^1}`）；顶点算子写 `Y`；反变模的算子写 `\widetilde Y`。三者不可统一。
   - 模式下标用圆括号 `A_{(n)}`（§10.4），李代数 $U'(V)$ 的元素用方括号 `A_{[n]}`（§10.4.8）；张成用的下标写 `U_{\mathbb{P}^1\setminus0}(V_0)`。
   - 对偶：抽象空间用 `V^\vee=\bigoplus_{n\ge0}V_n^*`（`\vee`），层/丛的对偶用 `*`（`\mathcal V^*`、`\Pi_x^*`）。`\mathcal V_0^\vee` 属前者（扭后的丛）。
   - 真空写 `|0\rangle\rangle`（右矢的 `\rangle` 加配对的 `\rangle`），全块统一，与 ch10a 一致。
   - 外尔代数的完备化写 `\widetilde{\mathcal H}`、`\widetilde{\mathcal H}_x`、`\widetilde{\mathcal H}^{(r)}_{N,x}`；10.5.8 的「柱状」完备化写 `\bar H_x`。`\mathcal K_x` 是 $D_x^\times$ 上的函数环，`\mathfrak m_x` 是 $x$ 处的极大理想。
4. **图**：三幅图都是「原书无编号、无图注」的示意图，写法为 `\begin{center}…\begin{tikzpicture}…\par\smallskip{\small\srcpage{180}}\end{center}`，**不加 `\caption`**、不留 `fig:` label。图 2（p.181 四种退化）坐标较大（$x\in[-7.5,7.5]$、$y\in[-4.2,5.6]$），合册时若整页版心变化需复核。
5. **长行内公式**：10.4.12 的 `$C(\mathbb{P}^1,(0,z,\infty),(M_1,M_2,M_3^\vee))$` 与 `$C_\pi(\mathbb{P}^1,(0,z,\infty),(\pi_\mu,\pi_\lambda,\pi_{-\lambda-\mu}))$` 已从行内改成独立 `\[ \]`（否则 Overfull 14.08pt／60.58pt）；10.5.11 的两行等式改为单行显示（两个等号都在，内容不变）。
6. **章号显示**：`check_chunk.py` 用 `\setcounter{chapter}{9}`＋`\setcounter{section}{3}` 单独编译，三节显示成 9.4/9.5/9.6；合入 `main.tex` 后为 10.4/10.5/10.6，不是错误，**勿据此改标题**。
7. **`main.tex`／`preamble.tex` 未改**；本块只用 preamble 已有的宏（`\OO`、`\C`、`\Z`、`\Res`、`\Sym`、`\End`、`\Hom`、`\im`、`\imath` 等），未新增 `\newcommand`。唯一写法上的调整是 `\widehat{\mathrm{Sym}}`（10.5.11）：`\widehat{\Sym}` 会把宽帽子只套在首字母上，改用 `\mathrm` 后帽子覆盖整个 `Sym`。

## 新增术语（9 条，已追加 `work/glossary.tsv`）

polydifferential 多重微分／symmetric group 对称群／diagonal 对角线／projective line 射影直线／restricted dual 限制对偶／degeneration 退化／completed symmetric algebra 完备对称代数／inverse system 逆向系／insertion point 插入点。

## 遗留与建议

1. **待复核的三处判断**（详见 report 第 5 节）：注 10.3.7 的斜体 `V`、10.5.5 的 `N\in\mathbb{Z}`、§10.6 的 `identifes`。三条都按原书处理并登记，未擅改。
2. **10.4.11 的四个幂级数**：原文用「位于不同区域的四个幂级数」描述五点块的极限，译稿按原书照译；若后续块（§11 及以后）对「区域」「粘」另有定名，需回改本块 2 处。
3. 全库层面：`\zhnote` 的【译注】编号靠脚注自动计数，本块 3 条落在第 3、7、8 页，符合「每 2–3 页≤1 条」。
