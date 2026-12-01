# ch15b 交接单

**状态**：完成（待合册复核）
**范围**：第 15 章续块，原书 pp.255–266（底本 PDF p-267–p-278，p-278 为空白页）＝ §15.3.3 尾部、§15.4、§15.5
**块边界**：起于承接 ch15a 末句「……是中心的」的那个「。」（原书 p.254 跨页，句子未完，ch15b 正文首字符故意是「。」），止于 p.265 §15.5 末句「引理 15.4.4 取自 [DS]。」。本块**不写 `\chapter`**；章标题与 §15.1–§15.3 在 ch15a。

## 交付物

| 文件 | 内容 |
| --- | --- |
| `源码/chunks/ch15b.tex` | §15.3.3 尾部＋§15.4＋§15.5，630 行、汉字 4 398 个；10 条 `\tag` 编号公式（(15.4.1)–(15.4.10)）、12 个 `\para`、6 个 `\statement`、34 个无编号显示式、4 条 `\zhnote`、7 处跨块 `\ref` |
| `工程文件/block-reports/ch15b-report.md` | 结构对照（21 行）、公式核对清单（10 条编号式＋二十余条关键无编号式）、译注清单、新增术语、笔误与疑点、排版说明、未决事项 |
| `工程文件/block-reports/ch15b-formula-fixes.tsv` | 7 条：4 条原文笔误（照排＋【原文如此】）、3 条备查（英文衍字、⊕ 无下标、两个复形基环不同） |
| `工程文件/work/handoff/ch15b.md` | 本文件 |
| `工程文件/work/glossary.tsv` | 末尾追加 13 条（见下），未改动既有行 |

## 自检结果

```
tools/check_chunk.py ch15b
error 0 | undefined 7 | missing char 0 | Overfull 0
```

- `undefined 7` 全部是跨块 `\ref`：`thm:15.1.9`×3、`thm:15.1.3`、`thm:12.3.10`、`thm:5.2.5`、`thm:18.4.4`。单块编译必然显示 ??，合册后解析；若 ch15a 未定义 `thm:15.1.9`/`thm:15.1.3`，需回填。
- 页数：脚本的页数正则被折行路径破坏，显示「?」；以 `_build/ch15b/check.log` 的 `Output written ... (9 pages)` 为准（原书 12 页，含空白 p.266；中文更紧凑）。
- **渲染坑**（与 ch10b 相同）：本机 poppler（`convert_file` 亦走它）缺 Adobe-GB1 语言包，渲染中文会整页丢字——那是渲染器问题，不是 PDF 缺陷。看版面用 PyMuPDF 或 `mutool draw -q -r 100 -F png`。`latex_look` 对本块不可用（`_build` 下 `\input{preamble}` 相对路径找不到）。
- 逐页目视（PyMuPDF 100 dpi 渲染 9 页）：无溢出、无缺字、无公式越界；4 条脚注均落在被注段落所在页。

## 合册注意（记号铁律，不可全局替换）

1. **$\tilde J$ 与 $\hat J$**：§15.4.1–§15.4.2 的极限生成元写 $\tilde J^{\bar a}_n$（(15.4.1)、$\mathbf k^{-1}\tilde J$ 段、四条微分作用公式）；§15.4.11 起回到 §15.2 的场 $\hat J^a(z)$（对应 $f_i$）与 $\hat h^i(z)$。原书这样分，勿互换。
2. **粗体 $\mathbf k$ 与数 $k$**：$\tilde C_{\mathbf k}$、$C_{\mathbf k}$、$d_{\mathbf k}$ 中的 $\mathbf k$ 是形式变量；$C_k$、$H_k$、$\mathcal W_k$ 中的 $k$ 是数。原书严格区分（$(\mathbf k^{-1}-k^{-1})$ 一句同时出现两者），勿合并。
3. **三个复形**：$\tilde C^\bullet_{\mathbf k}(\fg)_0$ 对 $\C[\mathbf k,\mathbf k^{-1}]$ 自由（基 (15.2.2)）；$C^\bullet_{\mathbf k}(\fg)_0$ 是其 $\C[\mathbf k^{-1}]$-子模（(15.4.1) 的 $\C[\mathbf k^{-1}]$-张成）；$C^\bullet_k(\fg)_0$ 是 $\tilde C$ 模 $(\mathbf k^{-1}-k^{-1})$ 之像的商。三者基环不同，非笔误。
4. **上同调下标**：$H^\bullet_k(\fg)$、$\tilde H^\bullet_k(\fg)$ 的下标是 $k$（§15.4.7 起）；$C^\bullet_\infty$、$H^\bullet_\infty$ 专指 $k=\infty$ 的极限。$d_\infty=d_{st}+\tilde\chi$。
5. **$\mathcal C$ 与 $C$**：算子空间用花体 $\mathcal C'(\fg)$、$\mathcal C(\fg)$、$\overline{\mathcal C}'(\fg)$、$\Fun\mathcal C'(\fg)$；复形用斜体 $C^\bullet$。勿统一。
6. **$d_{st}$、$\tilde\chi$、$\chi$**：$\tilde\chi=\mathbf k\chi$；$\chi=\sum_{i\in I}\psi^*_{\alpha_i,1}$。$\chi$ 是谱序列第一个微分，不是极限微分。
7. **块首的「。」**：ch15a 末行「……是中心的」，句子未完；本块正文以「。」开头接续，合册时不要删。
8. **章号显示**：`check_chunk.py` 用 `\setcounter{chapter}{14}`＋`\setcounter{section}{3}`，两节显示成 14.4/14.5；合入 `main.tex` 后为 15.4/15.5，不是错误。
9. **`main.tex`／`preamble.tex` 未改**；只用已有宏（`\fk` 无，实际用 `\fb`、`\fn`、`\fh`、`\fp`、`\fsl`、`\Ker`、`\Img`、`\ad`、`\Tr`、`\Sym`、`\Fun`、`\Id`、`\nu` 等），未新增 `\newcommand`。

## 新增术语（13 条，已追加 `work/glossary.tsv`）

simply-laced 单边／Langlands dual 朗兰兹对偶／geometric Langlands correspondence 几何朗兰兹对应／principal gradation 主分次／gauge transformation 规范变换／resolution 消解／BGG resolution BGG 消解／limit complex 极限复形／q-Serre relations q-Serre 关系／semi-continuity 半连续性／exponents 指数集／quantum Drinfeld–Sokolov reduction 量子 Drinfeld–Sokolov 约化／Cartan matrix Cartan 矩阵。

沿用既有：screening operator 筛选算子、W-algebra W-代数、vertex superalgebra 顶点超代数、vertex Poisson algebra 顶点泊松代数、Heisenberg 顶点代数、福克表示、Verma 模、外尔群、余根；**lacing number 沿用 ch14 的「lacing 数」**（未另立「系边数」）。

## 遗留与建议

1. **原书 4 处笔误已照排并加【原文如此】**（tsv 1–4）：p.257 $\Img\ad p_+$ 应为 $p_-$；p.259 Hochshild 应为 Hochschild；p.260 OPE 左端第二个因子应为 $\hat h^j(w)$；p.264 $\tau\vert_{{}_{L}\fh}$ 应为 $\tau'\vert_{{}_{L}\fh}$。合册时**请勿「修正」**。
2. **p.264 英文衍字**「there there」（“suggests that there there may be a ‘quantum deformation’”）：译文只译一处，不设标记。
3. **块内改写风险已自查**：本块初稿曾把 $\tilde J$ 误作 $\hat J$、给 $M\otimes\bigwedge^\bullet_{\fn_+}$ 多加下标、把 $\tilde C$ 的基环写窄，均已按页面图改正（详见 report §2 末段）。合册时若见这三处「不一致」，以页面图为准。
4. **后续块线索**：§16.8 将说明 $\mathcal W_\infty(\fg)$ 是圆盘上 $\fg$-oper 空间上正则函数的顶点泊松代数（$k^{-1}$ 是量子化参数）；§18.4 给出 $\mathcal Z(V_{-h^\vee}(\fg))\simeq\mathcal W_\infty({}^L\fg)$（定理 18.4.4）。ch16a 起若用到 $\pi_0$、$\tilde\pi_i$、$\nu=\sqrt{k+h^\vee}$、$\overline h^i_n$、$r^\vee$、${}^L\fg$、$\mathcal W_\tau(\fg)$，可直接沿用本块记号。
