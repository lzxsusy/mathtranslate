# 块 01-04 校订报告

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 源文：`bd_src/chunks_v2/01-04.txt`（印刷页 p.34–p.41 / PDF p.36–p.43）
- 校订对象：`源码/chapters/01-04.tex`（171 行，23818 字节，CJK 汉字 3255）
- 页面图：`bd_src/pages/p036.png … p043.png`（逐页 `read_image`，关键公式再放大 3–7 倍核对）
- 体例/术语依据：`工程文件/STYLE_GUIDE.md`、`工程文件/术语表.tsv`

## 一、结论

| 级别 | 数量 | 说明 |
|---|---|---|
| **P1**（数学内容、编号、术语、交叉引用错误） | **0** | 未发现需改的 P1 |
| P2（排版） | 修 1 处 | `01-04.tex:144` 两处多余空格（"是 李余括号"、"中 李余代数"），已删 |
| 遗留（源文自身问题，须 Lead 知悉/决定） | 4 条 | 见第五节；其中 3 条照录未改，1 条译稿已按数学含义处理 |

- 未改 `\srcnum` 编号体系、未加 `\label/\ref`、未新增 `\newcommand`、未动 preamble/main.tex。
- 编译验证：`\input{preamble}+\input{chapters/01-04}`，xelatex 2 passes，**5 页，0 错误**；抽看 p.1、p.2 渲染，δ 公式、$\otimes$ 下标、$h(L_\dagger)$、脚注、□ 位置正常，无 Overfull。

## 二、结构与硬指标（机械核对）

| 项 | 期望 | 实测 | 结论 |
|---|---|---|---|
| `\srcnum` | 10（1.4.4–1.4.13） | 10 | ✓ 编号连续无缺无重 |
| 页标记 `% [p.N]` | 8（p.34–p.41 各一次） | 8 | ✓ 顺序正确 |
| 带号公式 `\tag` | 3（1.4.5.1、1.4.6.1、1.4.6.2） | 3 | ✓ 编号与源文一致 |
| 无号行间公式 `\[…\]` | — | 5 | 与译稿报告一致 |
| 脚注 | 原书 9–14 共 6 个 | 6 | ✓ 锚点位置一致 |
| 花括号 / `$` / 环境 | 配平 | 差 0 / 偶 / 5–5 | ✓ |
| 块首/块尾 | `1.4.4.` 起、(L,τ)-刚性化句止 | 一致 | ✓ 未越入 1.4.14（在 `01-05.tex:2`） |
| 交叉引用 | 与源文同 | 40 vs 41，仅差 `1.2.8` | ✓ 该处为脚注 8（属 01-03 块，已见 `01-03.tex:357`），非本块缺漏 |

## 三、逐页核对（页码为印刷页；逐段与源文对齐，无合并、无省略）

- **p.34**：1.4.4 + 引理 + 证明两段 + 注。$h(M)\to\operatorname{Hom}_{\mathcal M}(L,M)$ 的下标经 7 倍放大确认只作 $\mathcal M$（无 `(L)`），译文正确；单位对象原书即写作 $\mathcal{M}^{*!}_L$，照录。
- **p.35**：1.4.5 全段 + δ 公式 + $L_\dagger$ 作用 + 注 (i)(ii) + (1.4.5.1) + 超 DG 段 + 滤过段。δ 公式系数经放大确认为 $\tfrac12$（源文本层误作 "2"，**译文 $\tfrac12$ 正确**，不予改动）；$L_\dagger$ 为**下标**匕首（非上标）；$C^a(L,M):=\prod_n$ 经放大确认是大乘积 ∏（非余积）。
- **p.36**：1.4.6 + 引理 + 证明八段。$A$-线性的两个运算、$\varphi\otimes_{i_0}id_A$ 的属空间、结构映射复合链、$\operatorname{End}_{\mathcal{M}(A)}(A)\xrightarrow{\sim}\Gamma(A)$ 均与图一致。
- **p.37**：注 (i)(1.4.6.1) + 基变换 (1.4.6.2) + 注 (ii) 左伴随 + 注 (iii) + 1.4.7 开头。$\otimes^{I\sqcup I}_{I,I}(\varphi,\{id_A\}_{i\in I})$、$\cdot_I\otimes id_G$、脚注 9/10 一致。
- **p.38**：可靠定义（含脚注 11）+ 注 (i)(ii)(iii) + 1.4.8 + 1.4.9 开头。对角线理想经放大确认为 $\mathcal{J}$（源文本层误作 `I`，**译文 $\mathcal{J}$ 正确**）；$(\otimes F_i)_R:=\otimes(F_{iR})$ 原书即如此排（不是 $\otimes(F_i)_R$），译文照录无误。
- **p.39**：1.4.9 引理/证明 + 1.4.10 前半。$P^*_{A,L,I}=P^*_{LI}\cap P^*_{AI}$、$-\langle\,\rangle\in P^*_2(\{L[1],L^\circ[-1]\},\mathbf{1})$、$\nu$ 与 $-\tfrac12\cdot$、$\varprojlim$、$M\hat\otimes\mathcal{C}(L)$、脚注 12/13 一致（极限一律"投射极限"，无"归纳极限"误用）。
- **p.40**：1.4.10 后半（$\mathcal{C}(L,A)$ 为 $A$ 的 $\mathcal{C}(L)$-形变）+ 注（李余括号、$\operatorname{Hom}(M,L^\circ\otimes M)$）+ 1.4.11 定义 + 1.4.12 + 引理 + 注。1.4.11 起原书用花体 $\mathcal{L}$，译文统一作 $\mathcal{L}$，正确。
- **p.41**：1.4.13 + 引理 (i)(ii) + 刚性化一句。$L_A:=A\otimes L$、$\mathbf{1}_A\otimes id_L$、$\mathcal{M}(A,L_A)^{*!}\to\mathcal{M}(A,L,\tau)^{*!}$ 一致；(i) 同段内联、(ii) 另起段，与图一致。

## 四、本次修改

1. `01-04.tex:144`：`$\nu: L^\circ\to L^\circ\otimes L^\circ$ 是 李余括号` → 删去"是"后空格；同段 `$\mathcal{M}^{!}$ 中 李余代数 $L^\circ$` → 删去"中"后空格。仅排版（P2），不动文字与公式。

## 五、遗留问题（源文自身的问题，译文照录，未擅改）

1. **p.40 / 1.4.11**："结构 * 运算 (a)、(b) 是 $A$-多微分的"——原书定义里只有 (i)(ii) 两个性质，没有 (a)(b) 标号（已放大核对），(a)(b) 是原书悬空引用。译文照录。**建议 Lead 决定是否加译注。**
2. **p.41 / 1.4.10 末**："check that $\mathcal{C}(L)$ coincides with the inner Chevalley complex"——放大确认原书印作 $\mathcal{C}(L)$（疑为 $\mathcal{C}(L,M)$ 之误）。译文照录。
3. **p.41 / 1.4.10**：源文 "$M\hat\otimes\mathcal{C}(L))$ admits a unique differential" 多一个右括号；译文按数学含义写作 $M\hat\otimes\mathcal{C}(L)$，未照录（译稿报告第 2 条已声明，校订认可该处理）。
4. **p.34 / 1.4.4**：同一页内 $\mathcal{M}(L)^{*!}$（引理）与原书排印的 $\mathcal{M}^{*!}_L$（证明第二段）并存，原书自身不统一；译文照录，未擅自统一。

## 六、明确核过、确认不需改的"可疑点"（附证据）

| 位置 | 疑点 | 结论 |
|---|---|---|
| p.35 δ 公式 | 源文本层作 "−2φ([ ],…)" | 图为 $-\tfrac12\varphi$，译文正确 |
| p.38 对角线理想 | 源文本层作 `I` | 图为 $\mathcal{J}$，译文正确 |
| p.38 $(\otimes F_i)_R$ | 疑为 $\otimes(F_i)_R$ | 图为 $\otimes(F_{iR})$，译文照录正确 |
| p.35 $L_\dagger$ | 疑为上标 | 图为下标匕首，译文正确 |
| p.34 $\operatorname{Hom}_{\mathcal M}(L,M)$ | 疑为 $\operatorname{Hom}_{\mathcal M(L)}$ | 7 倍放大确认下标仅 $\mathcal M$ |
| p.35 $C^a(L,M):=\prod_n$ | 疑为 $\coprod$ | 图为 ∏ |
| p.35 $F^{-1}=L_\dagger,F^0=L,F^1=0$ | 滤过方向 | 与图一致 |
| p.36 "右正合"/"左正合" | 方向易错 | 张量积右正合、$P^*_{AI}$ 左正合，均与源文一致 |
| 术语 | Lie*-代数 / Lie*-代数胚 / 李代数胚 / 李余括号 / 李余代数 / 余伴随作用 / 复合张量 / 伪张量 / 增广 / 可靠 / 斜余不变量 / 刚性化 / 拟同构 | 与 `术语表.tsv` 一致（cobracket、coalgebra、polydifferential 表内缺，译法类推合理，建议 Lead 补入术语表） |
| operad 首现 | 表要求首现"operad（运算元）" | 全书首现在 01-01，本块直接用 operad 合规 |
| 英文残留 | — | 去公式与命令后仅 Chevalley / operad / Leibniz，其余 0 |

## 七、与译稿报告（`01-04-report.md`）的出入

- 译稿报告第 4 条担心"脚注 8 未收、全书脚注编号会差 1"：**不成立**，脚注 8 已在 `01-03.tex:357` 收录（其锚点句 p.34 "Our E is a unital associative* algebra" 属上一块）。
- 译稿报告自检的各项计数（srcnum=10、页标记=8、tag=3、`\[…\]`=5、脚注=6、括号/`$` 配平、编译 5 页）经复算全部属实。
- 译稿报告第 6 条称索引集用 `\mathcal{S}`：本块 1.4.6 证明首段"取 $I\in\mathcal{S}$"确为 $\mathcal S$，与全书一致。
