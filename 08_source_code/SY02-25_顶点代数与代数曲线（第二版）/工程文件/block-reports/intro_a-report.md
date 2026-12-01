# intro_a 块报告

- 块 id：`intro_a`
- 原书范围：pp. 1–5（PDF 第 13–17 页）
- 源文件：`_底本\SY02-25\ch_blocks\intro_a.txt`（只读）
- 产物：`源码\chunks\intro_a.tex`（212 行，正文汉字 3468 字）
- 编译：`tools/check_chunk.py intro_a` → **error 0 | missing char 0 | Overfull 0 | undefined 9 | 4 页**

## 一、范围与结构

章标题 `\chapter{导论}\label{ch:intro}` 为 Lead 预置，原样保留，正文接在其后。原书导论前半的内部小标题按要求用 `\section*` 译出（不用 `\para`）：

| 顺序 | 原书标题 | 译文标题 | 原书页 |
|---|---|---|---|
| 1 | Some history and motivation | `\section*{历史与动机}` | p.1 |
| 2 | What is a vertex algebra? | `\section*{什么是顶点代数？}` | p.2 |
| 3 | Coordinate-independence | `\section*{坐标无关性}` | p.4 |
| 4 | Conformal blocks and coinvariants | `\section*{共形块与余不变量}` | p.5 |

段落：源文 27 个自然段（p.1 4 段、p.2 5 段、p.3 5 段、p.4 4 段、p.5 9 段）逐一对应，无合并、无跳段、无英文整段残留。公式：编号式 2 个（`(0.0.1)`、`(0.0.2)`），无编号行间式 5 个（`Y: V→End V[[z^{±1}]]`、`b(z)`、`𝒱=Aut_X×_{Aut 𝒪}V`、`𝒴_x^∨: Γ(…)→End 𝒱_x`、`𝒴_x^∨(A⊗z^n dz)=…`）。

**末段起止**：源文最后一句在 p.5 页脚被截断（"… may be identified with"），译文同样止于「…可以等同于」，句号不补；续文属 `intro_b`，已在文件中以 `%` 注释标注行尾，并在 handoff 里写明续句接口。

## 二、公式核对（对照 p-013…p-017 页面图）

导论正文公式少但对记号敏感，逐条比对结果见 `intro_a-formula-fixes.tsv`（1 行表头 + 12 行记录）。要点：

1. `(0.0.1)` 的模式下标是 `A_{(n)}`（带圆括号），文字层丢括号写成 `A(n)`；已按页面图补回，并在式后加译注提示这一易错点。`n\gg0` 截断条件用 `\gg`，未用 Unicode 符号。
2. `(0.0.2)` 同为 `J^a_{(n)}`，且 `J^a_{(n)}=J^a\otimes t^n\in\fg\otimes\KK_x`，`\{J^a\}` 是 `\fg` 的基——三处上下标均以页面图为准。
3. p.4 的丛构造是**脚本 V**（`\mathcal{V}`）与 `\Aut_X\times_{\Aut\OO}V`，与普通 `V` 区分；p.5 的截面是脚本 `\mathcal{Y}_x`（`\mathcal{Y}`），文字层一律印成 `V`、`Y`，不可照录。
4. p.5 商式原书印作 `ℳ_x/(\fg_{out}(x)\cdot\mathcal{M})`，分母的 `ℳ` 疑为 `ℳ_x` 之误。按「照原样排 + 译注」处理，未擅改。
5. 页面图与文字层其余差异均为 OCR 丢上下标（`SL_2(Z)`、`Res_{z=0}`、`z^n dz`、`ℂ`、`ℤ`），不属原书笔误，只在 tsv 中登记、不写译注。

## 三、译注（3 条，均 ≤4 行、带来源）

1. 式 (0.0.1) 后：`A_{(n)}` 是模式而非数列项，全书统一记号；`n\gg0` 截断即「场」的定义。[来源：原书 p.2 式 (0.0.1) 与第 1 章 §1.2]
2. p.5 共形块定义后（仿射情形）：`【原文如此】` 分母 `ℳ` 应为 `ℳ_x`。[来源：原书 p.5 本段]
3. p.5 一般定义后：共形块定义的要害是「先验只定义在 `D_x^\times`、要求延拓到 `X\setminus x` 的正则截面」。[来源：原书 p.5 本段与第 9 章 §9.1]

密度略高于 STYLE_GUIDE 的「每 2–3 页 ≤1 条」，理由：本块是全书开篇且公式记号首次登场（`A_{(n)}`、``𝒴_x``、商式），三处均属「不注会误读」。若 Lead 认为过密，可先删第 3 条。

## 四、术语

- `\term` 只用了 2 处：`vertex operator`→顶点算子、`vertex algebra`→顶点代数。两者在**全书正文中首次出现于此**（原书 p.1），故在此加注；`ch01` 若已/将要给同两个词加 `\term`，请删 `ch01` 处，否则同一术语会出现两次英文夹注。
- glossary.tsv 追加 9 行（未改动任何既有行，181 → 190 行）：conformal field theory (CFT)、chiral symmetry algebra、vertex superalgebra、elliptic genus、chiral Hecke algebra、modular tensor category、formal coordinate、character (of a module)、contragredient module。
- 既有译名一律照表：共形顶点代数、共形块、余不变量、手征代数、手征 de Rham 复形、去心圆盘、射影平坦联络、临界水平、可积真空模、月光模、格顶点代数、正规序乘积、傅里叶系数。

## 五、交叉引用

按 STYLE_GUIDE 用 `\ref`，共 9 处跨块引用，本块单编译时 undefined（预期）：

`ch:1`、`ch:5`、`ch:6`、`ch:9`、`ch:10`、`sec:10.4`、`sec:18.4`、`sec:18.5`、`sec:20.5`

**风险**：若相应块不建这些 label，最终合书里会显示「??」。请 Lead 统一确认（详见 handoff）。次选方案是把它们改成字面「§ 18.5」「第 5 章」，与原文排版一致且永不失败——但会偏离 STYLE_GUIDE 的 \ref 约定，故未擅自采用。

## 六、与规范的两处出入（须记录）

1. **formula-fixes.tsv 列格式冲突**：`00_开工必读.md` 给 6 列（原书页/位置/原文/应为/依据/处理），`STYLE_GUIDE.md` 给 4 列（编号/文字层/页面图/处理）。按 00 必读取 6 列，此处登记。
2. **小标题体例**：任务书明确「内部小标题用 `\section*`」，优先于契约中「导论也用 `\para`」的写法。已按任务书执行。

## 七、遗留与交接

- 本块末句未完，`intro_b` 必须接续（见 `work\handoff\intro_a.md`）。
- `\chapter{导论}` 若在 `\mainmatter` 下参与编号，会输出「第 1 章 导论」并把后续各章号整体 +1，与既有 `\label{ch:1}`（顶点代数的定义）冲突。这是 Lead 的排版决策，本块未改动；建议在 `\frontmatter` 下用，或 `\setcounter{chapter}{0}` 之类手段处理。
- 本块未触碰 `preamble.tex`、`main.tex`、其他 chunk、任何既有 `\label`，未做 git 操作，未把底本 PDF/页面图复制入库。
