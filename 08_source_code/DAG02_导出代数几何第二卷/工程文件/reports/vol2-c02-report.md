# c02 报告（第二卷第 2 章 ind-概形与 inf-概形）

- 单元：V2-C02-INTRO / S01 / S02 / S03 / S04（5/5）
- 页数：108–147（40 页）
- 编译：0 error，0 Overfull，0 Missing character，PDF 33 页（`tools/check_chapter2.py ch02 --tag c02f --units INTRO,01,02,03,04`，pass1/2 exit=0）
- 目检：p108 / p109 / p110 / p111（INTRO）、p112–p121（S01，逐页对照）、p122–p133（S02，逐页对照）、p134–p136（S03）、p137 / p139 / p141 / p143 / p145 / p146（S04）；编译后目检 `_lookc02.pdf` 第 5、6、7、28、30、31、33 页
- 术语新词：23 条（见 `reports/term-proposals-c02.md`）
- errata：7 条（见 `reports/errata-c02.tsv`）
- nLab 卡：3 条（读 ind-scheme、formal scheme、de Rham space 三个条目并落卡；`nlab_card.py check --strict`：71 张卡，0 error，0 todo）
- 缺口：2 条（G-025 inf-scheme、G-026 ind-inf-scheme：nLab 均无条目，DAG 自造，以本书定义为准）
- partial / 未完成：无

## 1. 单元与文件

| 单元 | 文件 | 原文页 | 内容 |
| --- | --- | --- | --- |
| INTRO | `src/vol2/ch02/sec-02-intro.tex` | 108–111 | 0.1 inf-概形定义与三条性质、0.1.1–0.1.3 推论 4.4.6 的两部分、0.2 ind-概形三种等价定义与主要结果、0.2.3 形式概形、0.2.4 与 inf-概形的差别、0.3 ind-inf-概形 |
| S01 | `src/vol2/ch02/sec-02-01.tex` | 112–121 | §1.1–§1.8：ind-概形定义、平坦下降（命题 1.2.2）、形变理论（命题 1.3.2、定理 1.3.12）、截断（命题 1.4.2、推论 1.4.5）、闭浸入（命题 1.5.4）、拓扑条件（定义 1.6.2–1.6.11）、有限型（定理 1.7.7）、幂零概形 ind-概形（命题 1.8.5、推论 1.8.6） |
| S02 | `src/vol2/ch02/sec-02-02.tex` | 122–133 | 命题 1.8.5 的证明、§2.1–§2.7：定理 1.3.12 与定理 1.7.7 的完整证明（含图 (2.1)(2.2)(2.3)(2.4)(2.5)） |
| S03 | `src/vol2/ch02/sec-02-03.tex` | 134–136 | §3：定义 3.1.2（inf-/ind-inf-概形）、例 3.1.3（de Rham 预叠、形式完备化）、定义 3.1.5、推论 3.2.2、引理 3.2.5、引理 3.3.2、推论 3.3.4、推论 3.3.5 |
| S04 | `src/vol2/ch02/sec-02-04.tex` | 137–147 | §4：定理 4.1.3、推论 4.1.4/4.1.5、注 4.1.6、§4.1.7–4.1.14 证明、定理 4.2.5、推论 4.2.6、§4.2.7–4.2.12 证明（含非交换图 (4.3)）、命题 4.3.2/4.3.6、推论 4.3.3/4.3.4、命题 4.4.5、推论 4.4.6、§4.4.7 |

## 2. 处理要点

- **全文逐段对应**：原文每个 `\pnum`、每条定理/引理/推论/定义/注均一一译出，无省略、无空定理、无「略」。定理类环境的可选参数照抄原文编号（`\begin{theorem}[1.3.12]` 等）。
- **编号照抄**：`\section{}`、`\subrun{1.1}{}`、`\pnum{1.1.1}` 与原文完全一致；独立公式保留原编号 (0.1)、(1.1)–(1.6)、(2.1)–(2.5)、(4.1)–(4.3)。
- **交换图**：全部用 `tikzcd` 重排（p113 四行大图、p114 2×2 图、p123 三角形、p128–p129 的 (2.3)(2.4)(2.5)、p139 的 D 图、p142 的 $\mathbf{C}'$ 图、p143 的非交换图 (4.3)）。文字层的箭头与图乱码一律以 PNG 渲图核对，不猜。
- **每个新概念首次出现给定义**：ind-概形（定义 1.1.2）、$n$-余连通/经典/约化 ind-概形（定义 1.1.5）、ind-仿射（定义 1.6.2/1.6.3）、ind-概形态射（定义 1.6.5）、ind-闭浸入（定义 1.6.7）、(ind)-紧合/(ind)-有限（定义 1.6.11）、幂零概形的 ind-概形（定义 1.8.2）、inf-概形/ind-inf-概形（定义 3.1.2）、(ind)-inf-概形态射（定义 3.1.5）、幂零闭映射（§4.1.1）、幂零同构（§4.3.1）；DAG 自造词一律英文原样 + 我们的定义。
- **符号**：`{}^{\mathrm{cl}}`、`{}^{\mathrm{red}}`、`{}^{\le n}`、`{}^{<\infty}\Sch^{\mathrm{aff}}_{\mathrm{ft}}`、`\mathring{S}`（Čech 脉）、`\Spf(k[[t]])`、`\mathrm{LKE}`、`\Pro`、`\QCoh(Z)^\heartsuit` 等全部按原文；文件顶部用 `\providecommand` 自带宏，不依赖 preamble 扩充。
- 未改动 `PROGRESS.md`、`main-vol2.tex`、`preamble.tex`、`TERMINOLOGY.md` 及其它章目录。唯一额外文件是仓库根的编译辅助文件 `_lookc02.tex`（用 `\inputif` 依次 input 五个单元，供 `latex_look` 目检），可随时删除。

## 3. 目检记录

| 页 | 检查内容 | 结果 |
| --- | --- | --- |
| p113（编译 p5） | 四行大交换图（Step 1） | 完整，不溢出 |
| p114（编译 p6） | Step 2 的 2×2 图 | 正常 |
| p112–p121 | §1.3 pro-余切公式、§1.5 图、§1.7 条件 (d) | 与原文一致 |
| p128/p129 | (2.3)(2.4)(2.5) 的形状与箭头方向 | 与原文一致 |
| p139 | D 图竖箭头向上 | 已改正为 `\arrow[u]` |
| p143 | (4.3) 非交换方块含向上竖箭头 | 正常 |
| p147（编译 p33） | 左伴随 $Z\mapsto Z\sqcup_{\red Z}X_0$ | 正常 |

`latex_look` 报的 warning 仅 `fancyhdr \headheight is too small`（preamble 层面，非本章内容；留给 lead 处理）。

## 4. errata

7 条，全部在 `reports/errata-c02.tsv`，正文对应处均有 `\footnote{译者注：…}`（照原文译，不静默修正）：

1. p109 §0.1.2：`the category of S→Z→X_nil-isom` 应为沿该分解范畴取余极限（存疑，已加注）。
2. p110 定义 (b')：原文 `Same as (a)`，应为 `Same as (b)`（已按上下文改正并加注）。
3. p110 §0.2.2(ii)：`with S ∈ Sch_aft`，应为 `Z ∈ Sch_aft`（一仍原文并加注）。
4. p118 定义 1.6.5：`n-connective affine scheme` 应为 `n-coconnective`（一仍原文并加注）。
5. p133 §2.7.2：`the right vertical arrow … implies that the right vertical arrow`，第二个 `right` 应为 `left`（已按上下文译出并加注）。
6. p143 §4.2.10：两处 `\Maps_{S/}(S',Y)` 的 `Y` 应为 `\cX`（一仍原文并加注）。
7. p145 §4.4.1：`{}^{<\infty}\Sch^{\mathrm{aft}}\times_{{}^{\mathrm{red}}\Sch_{\mathrm{ft}}}\{X_0\}` 与 §4.4.3/§4.4.6 的仿射版本不一致（存疑）。

## 5. 遗留与下一轮建议

- 全章术语已按冻结表；新增 23 条见 `reports/term-proposals-c02.md`，其中 `pseudo-nilpotent embedding — 伪幂零浸入`、`contractible — 可缩的`、`(co)Cartesian fibration` 建议 lead 并入总表。
- `\mathring{S}` 在 `tikzcd` 节点内为 textstyle，`\colim_\alpha` 的下标落在右侧而非正下方；与原书排版略有差异，不影响语义。若整卷统一要求 displaystyle，可在 preamble 给 `tikzcd` 加 `cells={nodes={style=...}}`（属 preamble 改动，未做）。
- 若后续要做更细的 nLab 留痕，可补 `nilpotent ideal`、`cotangent complex`、`crystalline site` 三条卡（本章的 nil-closed、pro-余切空间、de Rham 预叠与它们相关；其中 ind-scheme/formal-scheme/de-rham-space 已落卡）。
