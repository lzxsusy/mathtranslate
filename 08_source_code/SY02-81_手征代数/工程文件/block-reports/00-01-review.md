# 校订报告 00-01（导言）

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 范围：原书 p.1–7（PDF p.3–9）；源文 `bd_src/chunks_v2/00-01.txt`
- 译稿：`源码/chapters/00-01.tex`（157 行；`\frontchapter{导言}{intro}` 起，p.7 脚注 4 止）
- 对照材料：`bd_src/pages/p003.png`–`p009.png`；`工程文件/术语表.tsv`；`工程文件/STYLE_GUIDE.md`

## 结论

**通过（已修 7 处：P1 1 处，P2 6 处）。** 逐段、逐式对照原书页面图核对：14 个编号段落（0.0–0.13）与唯一无编号小节（p.3 “Remarks.”）全部对应；10 个带号公式、0.4 的未编号长式与 5 个脚注逐符号核对无误；未发现数学内容、量词、方向、编号、术语类的 P1 错误。唯一 P1 为题词署名行未照录原文（见下）。修改后编译通过：6 页，0 缺字，无 Overfull/Underfull。

## P1 修改清单（1 处）

### P1-1　原书 p.1（PDF p.003）　题词署名行：音译改为西里尔原文

- 原文：
```
Анон., «Акт экспертизы», ок. 1956.†
```
- 原译（行 6）：
```
Anon., ``Akt \`ekspertizy'', ok. 1956.\textsuperscript{\dag}
```
- 改后（行 6）：
```
{\fontspec{Times New Roman}\itshape Анон., «Акт экспертизы», ок. 1956.}\textsuperscript{\dag}
```
- 依据与验证：STYLE_GUIDE §3.1 要求题词“作者署名行保留原文”。原译者报告称默认西文字体 lmroman 无西里尔字形、曾出现 114 条 `Missing character`，故改用拉丁转写；本次改用 00-02 已在用的 `\fontspec{Times New Roman}` 局部包裹（仍受外层 `\begin{quote}\itshape` 控制，斜体字号不变）。改后编译 `Missing character` 计数为 0，渲染显示 “Анон., «Акт экспертизы», ок. 1956.†”，与原文一致。

## P2 修改（6 处）

| # | 页码 | 原文 | 原译 | 改后 |
|---|---|---|---|---|
| 2 | p.3 注(i) | an object of a different nature | 是另一性质的对象 | 是性质不同的对象 |
| 3 | p.3 0.3 | make perfect sense | 都有完美的意义 | 都完全有意义 |
| 4 | p.5 0.7 | an ind-affine ind-scheme | 是一个归纳仿射归纳概形 | 是一个归纳仿射的归纳概形 |
| 5 | p.5 0.8 | with an additional property (existence of unit) | 外加一个附加性质（单位的存在） | 外加一条性质（单位的存在） |
| 6 | p.5 0.9 | if the latter vanishes | 若后者消失 | 若后者为零 |
| 7 | p.6 0.11 | the open stratum $\mathcal{R}(X)_n^\circ$ | 开层 $\mathcal{R}(X)_n^\circ$ | 开分层 $\mathcal{R}(X)_n^\circ$ |

均为词义/搭配层面的就地修补，不涉及句法与编号。

## 遗留疑点（1 处）

1. **† 脚注与题词重复**（p.1）。原书题词为俄文，† 脚注是其英译；中译本题词已译成中文，脚注却照译英译，导致同一句中文在题词与脚注各出现一次，且脚注引文后多一个逗号（`“…信息。”，匿名…`）。建议二选一：(a) 脚注改录俄文原文（用 `{\fontspec{Times New Roman}\itshape …}` 包裹）并保留“（签署这部《爱国者法案》……）”一句；(b) 删去脚注中的重复引文，只留「匿名，〈鉴定书〉，约 1956 年。（……）」。因涉及题注体例，未擅改，待统一。

## 覆盖率

- 编号段落：**14/14**（0.0、0.1、…、0.13）。
- 无编号小节：**1/1**（p.3 “Remarks.” (i)(ii) → `\bdhead{注.}`；本块无 Lemma/Proof/Example）。
- 页标记：**7/7**（`% [p.1]`–`% [p.7]`，位置与原书分页一致）。
- 脚注：**5/5**（†、1、2、3、4；† 之后正文脚注仍从 1 起）。
- 带号公式：**10/10**：(0.1.1)–(0.1.7)、(0.3.1)、(0.8.1)、(0.9.1)；`\tag` 编号与原文一致。
- 额外核对：0.4 未编号长式 `\otimes^{I,J}_{i_0,j_0}`、0.11 复合式 `j_*j^*A\boxtimes A=\dots`。

## 核对记录

- 公式：对照 `p003`–`p009` 逐符号核对 δ^{(i)}(x−y)、∂_x^i∂_y^j、`\otimes_{\C}`、`\otimes^{!}`、`\Delta_*^{(I)}`、`j^{(I)}_*j^{(I)*}`、`P_I^{*}/P_I^{ch}`、`\boxtimes`、`\Delta_*`、`D_{X\times X}`、`\omega_X^{\otimes-1}`、`\mathcal{J}(Y/X)`（花体 J 与原文一致），均一致。
- 编译：临时目录 `_rev0001`，`test1.tex` = `\input{preamble}` + `\begin{document}\input{00-01}\end{document}`，xelatex 两遍 exit 0，6 页；`Missing character` = 0；无 Overfull/Underfull；仅模板既有的 `hyperref Warning: Ignoring empty anchor`。
- 未改而核可：(1) “the space(s) of classical fields” 的 (s) 未在中文体现（中文无单复数，原译者已登记）；(2) “X is compact” 译“紧”（代数几何惯例）；(3) “yonder Russia” 译“当年在俄国”，略失反讽，属风格取舍。
