# agt-d 交付报告：附录 A（Liouville 理论）

## 1. 交付文件

- `源码/chunks/appA.tex`（172 行，UTF-8），首行注释：`% block: appA | source lines 1036-1197 | pages 19-22`
- 只写此文件；未改动 `源码/main.tex`、`源码/preamble.tex`、`源码/refs.tex` 及其他 chunk。

## 2. 公式统计

- **编号公式 21 个：A.1 – A.21**。与 arXiv PDF 附录 A（PDF p.20–23，即印刷 p.19–22）逐页比对，编号、顺序、内容一一对应。
  - `equation` 环境 19 个；`multline` 2 个（A.17、A.19）→ 合计 21 个编号。
  - 无编号：`align*` 1 个（$\mathcal F^{5pt}_{g=0}$ / $\mathcal F^{2pt}_{g=1}$，源文 eqnarray 两行本无编号，JHEP 版亦无）；A.4 的 `gathered` 两行合用一个编号；A.3 内嵌 `pmatrix`。
- 编号实现（块内局部，不污染 B/C）：块首
  `\let\appAtheequation\theequation` + `\renewcommand{\theequation}{A.\arabic{equation}}` + `\setcounter{equation}{0}`，
  块末 `\let\theequation\appAtheequation`。整书编译验证：`cb`=A.1、`infiniteproduct`=A.12、`gamma-shift`=A.14、`infiniteproduct2`=A.15、`DOZZ`=A.19，全部与 JHEP 版一致。
- **图 2 个**：`source/sewing`（源 Figure 4）、`source/quivertorussewing`（源 Figure 5）。整书编译后自动成为「图 4」「图 5」，与源文 Figure 4/5 恰好一致（前面 ch02、ch03 共 3 图）。正文引用用 `\ref`，未硬编码数字。

## 3. 引用

4 处 `\cite`，共 **11 个 key**，全部能在 `源码/refs.tex` 找到 `\bibitem`：

| # | key |
|---|---|
| 1 | `Barnes` |
| 2 | `Belavin:1984vu` |
| 3 | `Sonoda:1988mf` |
| 4 | `Moore:1988qv` |
| 5 | `DiFrancesco:1997nk` |
| 6 | `Dorn:1994xn` |
| 7 | `Zamolodchikov:1995aa` |
| 8 | `Teschner:1995yf` |
| 9 | `Teschner:2001rv`（出现两次：综述引用 + DOZZ 链） |
| 10 | `Teschner:2003en` |
| 11 | `Nakayama:2004vk` |

## 4. 拿不准的 3 处

1. **A.9 的 `R \rightarrow RT`**：源文字面如此（`R → RT = …`），我原样保留，没有改写成「把 $T(z)$ 插入后的顶点记作 $RT$」。若 ch04/ch05 正文对「修改过的顶点」用了别的记号（如 $R^{(T)}$、$\tilde R$），此处需与正文统一。
2. **A.13 `\Gamma_2(x^*)=\Gamma_2(x)^*`**：星号位置严格照抄——左边在 $x$ 上，右边在整个 $\Gamma_2$ 上。数学上通常等价，但源文有意这样写，未做「规范化」。若通读笔记对实值性另有约定，请复核。
3. **A.1 独有的术语**（glossary 未收）：「后代」（descendant）、「顶点」（vertex，指 R/S 顶点）、「传播子」（propagator）、「能级」（level）、「Gram 矩阵」「Kac 行列式」。我按 CFT 通行译法处理；若全书要统一成「下降态 / 顶点算符 / 级」等，需在 glossary 补条并回改。另：任务说明里写「中央荷」，但 `glossary.tsv` 与 ch03/ch04 都用「中心荷」，已按 glossary 统一为**中心荷**（3 处）。

## 5. 源文笔误与处理

| # | 位置 | 源文 | 处理 |
|---|---|---|---|
| 1 | A.18 之后一句 | 算子写作 $V_{\alpha_i}=e^{2\alpha\phi}$，指数缺下标 $i$（按定义应为 $e^{2\alpha_i\phi}$） | 公式逐字保留，加 `\zhnote`：「源文（含期刊版）此处指数写作 2αφ，按定义应为 2α_iφ；此处保留源文写法。」 |
| 2 | A.10 ↔ A.11 | $\zeta_2(s;x\|\epsilon_1,\epsilon_2)$ 用分号，而 A.11 中写成 $\zeta_2(s,x\|\epsilon_1,\epsilon_2)$（逗号） | 照抄，未统一（两版 PDF 均如此） |
| 3 | A.16 前 | “The central chrage is then”（`chrage` 拼错，JHEP 版同样错） | 译作「中心荷为」，不保留拼写错误 |
| 4 | A.2 | $k=\sum_{i=1}^{N} n_i$ 中 $N$ 兼作求和上限与级数名 | 公式照抄，译文按语境译「该后代的能级」 |
| 5 | F 展开式 | 源文 eqnarray 两行均无编号 | 用 `align*` 保持无编号（若误编为 equation 会打乱 A.9 之后全部编号） |

## 6. 可编译性

- **单元编译**（临时目录，preamble 的 `\Im`/`\Re` 改成 `\renewcommand` 后，两遍 xelatex）：0 个 `!` 错误、0 Overfull、输出 4 页正常。
- **整书编译**（ch01–ch06 + appA/B/C，23 页）：附录 A 起于 p.13，A.1–A.21、图 4/图 5、脚注 8 全部正确。整书报出的 12 个 `!` 全部来自**其他 chunk** 的 `../source/*.eps`（从 `源码/` 目录编译时路径正确），appA 无一处报错。
- 版式核对（渲染 PDF 后逐页比对源文）：A.4 用 `equation`+`gathered` 复刻「两行共用一个编号、编号垂直居中」；A.17/A.19 用 `multline` 复刻第二行右缩进；A.3 矩阵、A.10 积分、A.19 分式、A.16 的 $c=1+6Q^2$ 均逐字核对通过。

## 7. 需要主控处理（不在我权限内）

1. **`源码/preamble.tex` 有既存 bug**：`\newcommand{\Im}`、`\newcommand{\Re}` 与 amsmath 冲突，直接编译 `源码/main.tex` 报 `! LaTeX Error: Command \Im already defined.`（连带 `\Re`）。建议改 `\renewcommand` 或删除这两行。
2. **图源只有 EPS**（`source/sewing.eps`、`source/quivertorussewing.eps` 等 14 个）：需先转出同名 PDF（`gs -dEPSCrop -sDEVICE=pdfwrite` 或 `epstopdf`），否则整书图片缺失。我的 chunk 内有 `\appAfig` 兜底宏（有 PDF 就用，没有则输出占位框并提示），因此即使未转换也能编译通过；其他 chunk 直接写 `../source/xxx` 无扩展名，没转换会直接报错。
3. ch03.tex 有 1 个 `figure` 但没有 `\label`（不影响我，仅提示）。
