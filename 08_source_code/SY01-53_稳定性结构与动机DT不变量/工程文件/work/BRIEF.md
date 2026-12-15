# 翻译简报：KS 0811.2435

## 基本信息

| 项目 | 内容 |
|------|------|
| 论文 | Stability structures, motivic Donaldson-Thomas invariants and cluster transformations |
| 作者 | Kontsevich & Soibelman |
| arXiv | 0811.2435v1 |
| 页数 | 148 页 |
| 翻译日期 | 2026-12-15 |
| 译者 | agent-3 (AI) |

## 完成度

### 已交付

| 文件 | 状态 | 说明 |
|------|------|------|
| source/main.tex | ✅ 完成 | 主文件骨架，含 preamble + \input |
| source/preamble.tex | ✅ 完成 | 宏包、定理环境、自定义命令 |
| source/chunks/ch01.tex | ✅ 完成 | 第1章引言 §1.1-1.4 完整翻译 |
| source/chunks/ch02.tex | ✅ 完成 | §2.1-2.9 完整翻译 (pp.20--44)，17 编号公式，xelatex 通过；详见下方「§2 分次李代数的稳定性条件」 |
| source/chunks/ch03.tex | ✅ 完成 | §3.1-3.4 完整翻译 (pp.45--60)，xelatex 通过 |
| cards/00-速览.md | ✅ 完成 | 论文速览卡 |
| cards/01-概念.tsv | ✅ 完成 | 24 条核心概念 |
| cards/02-命题.tsv | ✅ 完成 | 9 条关键命题/定理 |
| cards/03-论证链.md | ✅ 完成 | 主线逻辑图 + 依赖关系 |
| work/glossary.tsv | ✅ 完成 | 40+ 条术语对照 |
| work/BRIEF.md | ✅ 本文件 | |

### 未完成

- ch01.tex §1.5-1.6（类比与推测、论文内容概述）
- ch02.tex §2.2-2.9（稳定性数据重新表述、壁交叉公式详细推导等）
- ch03.tex 公式图像核对（见文末「§3 完成情况」疑点 1-4）
- ch04-ch08 全部章节
- 公式图像核对（PDF 文本层公式不可信，需逐符号回图像验证）

## 难度评估

| 维度 | 评级 | 说明 |
|------|------|------|
| 数学深度 | ★★★★★ | 涉及 A∞-范畴、动机理论、丛代数、可积系统等多个前沿领域 |
| 术语密度 | ★★★★☆ | 大量新定义（稳定性结构、动机 DT、定向数据等），但 termbase 已有基础 |
| 公式复杂度 | ★★★★☆ | pro-幂零群无穷乘积、辛同胚分解、超几何级数等 |
| 篇幅 | ★★★★★ | 148 页，8 章，是本次批次中最长的论文 |
| 跨领域引用 | ★★★★☆ | 物理（BPS、SYM）、代数几何（DT、GW）、表示论（箭图、Hall 代数）、组合（丛代数） |

**总体难度：极高。** 建议作为长期工程分阶段完成。

## 疑点与待核事项

1. **§1.4 末尾超几何级数公式**：PDF 文本提取不完整，需回 PDF 图像逐符号核对 $F_k(t)$ 的表达式。已在 ch01.tex 中标记 `\todo`。

2. **Conjecture 1 的等价形式**：原文说"if one decomposes $T_{1,0}^k \cdot T_{0,1}^k$ in the opposite order then all exponents will belong to $k\Z$"，需确认这里的上标 $k$ 是幂次还是参数标记。

3. **支撑性质的常数 C**：定义中 C > 0 的存在性与范数选择有关，但文中未明确 C 是否依赖于稳定性条件。从上下文推断应为给定稳定性条件的固有常数。

4. **ind-可构造的精确定义**：§1.2 仅给出粗略描述，完整定义在 §3.1。翻译 ch01 时采用了直觉性表述，需在 ch03 中严格化。

5. **Schur 对象与 Behrend 公式的对应**：§1.3 声称"can be identified with"，但未给出显式映射。这是理解动机 DT 不变量数值化的关键桥梁。

## 术语决策记录

| 英文 | 中文 | 依据 | 备注 |
|------|------|------|------|
| stability structure | 稳定性结构 | termbase.jsonl #785 | Bridgeland 稳定性条件的推广 |
| central charge | 中心荷 | termbase.jsonl #1109 | 物理文献常用"中心荷" |
| charge lattice | 荷格 | 物理惯例 | Γ 的物理名称 |
| Support Property | 支撑性质 | 直译 | 首字母大写保留原文惯例 |
| motivic DT invariant | 动机 DT 不变量 | 组合译法 | "motivic" 译为"动机的" |
| pro-nilpotent Lie group | pro-幂零 Lie 群 | 标准译法 | pro- 前缀保留 |
| cluster transformation | 丛变换 | termbase.jsonl #1962 | 与"簇变换"区分 |
| spherical collection | 球面对象族 | 意译 | 非"球面集合" |
| orientation data | 定向数据 | 直译 | 奇维 CY 范畴上的额外结构 |
| quasi-classical limit | 准经典极限 | 物理惯例 | 取 Euler 示性数的极限 |

## 建议后续工作

### 短期（1-2 周）
1. 完成 ch01.tex §1.5-1.6
2. 完成 ch02.tex 全章（核心：壁交叉公式的详细推导）
3. ~~完成 ch03.tex 全章~~（已完成，见文末「§3 完成情况」）；对 §3 中 k/k̄ 归属与势公式做 PDF 图像复核
4. 对所有已译公式进行 PDF 图像核对

### 中期（1-2 月）
5. 翻译 ch04-ch05（动机函数与定向数据）
6. 翻译 ch06（动机 DT 不变量的核心构造）
7. 扩充资料卡覆盖 ch04-ch06

### 长期（3-6 月）
8. 翻译 ch07-ch08（准经典极限、丛变换联系）
9. 全文校订、术语统一
10. 补充译者注和评注

### 质量提升
- 邀请领域专家审阅 §1.4 壁交叉公式和 §6 动机 DT 部分
- 与 Joyce [32-34] 和 Bridgeland-Toledano Laredo [10] 的中译本（如有）做术语对齐
- 建立本文与 GMN 壁交叉公式的显式对照表

## 编译说明

```bash
cd source/
xelatex main.tex
xelatex main.tex  # 第二次编译生成目录和交叉引用
```

所需宏包：ctexart, amsmath, amssymb, amsthm, mathtools, mathrsfs, bm, graphicx, tikz-cd, hyperref, geometry。

## 致谢

本翻译基于 arXiv:0811.2435v1 公开预印本。术语参照了 `gitee_shuyi/01_corpus_zh/termbase.jsonl` 中的已有译法。

---

## §3 完成情况（2026-12-15，ks-ch03）

### 范围与产出

| 项目 | 内容 |
|------|------|
| 原文范围 | pp.45--60（`source_text.txt` 中 `===== PAGE 45 =====` 至 PAGE 60 第 4 节标题前；任务描述的「约 36--59 页」为粗估） |
| 输出 | `source/chunks/ch03.tex`，334 行，替换原 20 行骨架 |
| 覆盖 | §3.1 Ind-可构造范畴；§3.2 对象栈；§3.3 Ind-可构造 Calabi--Yau 范畴与势；§3.4 稳定性结构空间上的拓扑。无 `\todo`，无省略公式 |
| 编号对照 | Definition 6--10 → 定义 3.1--3.5；Remark 14--17 → 注记 3.1--3.4；Proposition 6/7/8 → 命题 3.1/3.2/3.5；Theorem 5 → 定理 3.3；Corollary 2 → 推论 3.4（定理类环境共用计数器，编号按出现顺序）。对照表已写入本章首条译者注 |
| 补充宏 | chunk 开头 `\providecommand`：`\Gal \Ker \Mat \Sym \Cycl \Tr \Iso \Fun \Diag \naive`；`\renewcommand{\proofname}{证明}`。未改动 preamble |
| 编译 | `xelatex -interaction=nonstopmode -halt-on-error` 两遍均 exit=0；0 error，0 overfull/underfull。未定义引用仅为前向引用 `sec:4, sec:4.2, sec:5, sec:6, sec:6.1, sec:7, sec:7.1`（对应章节尚未翻译） |
| 引用 | 沿用 ch01 的数字方括号风格 [9] [35] [37] [41] [42] [46] [65]；他处定理引用 `thm:1.1`、`ex:1.1`、`def:stability-data` |

### 疑点与待核事项

1. **k 与 k̄ 的归属（PDF p.47, 51--52）**：文本层丢失上划线。公理 A3) 中的概形 $S_i$、丛 $\mathrm{HOM}_i^n$，以及 §3.2 中的 $Z_i$、$\mathcal{A}$、$Y_i$，均按上下文（原文强调 $\mathrm{Gal}(\bar k/k)$-等变性）取在 $\bar k$ 上，已加译注。需对照 PDF 确认。
2. **命题 6 的「扭曲型」句（p.50）**：四个 $\mathcal C(k)$ 的 k/k̄ 归属在文本层中不可分辨。按「在 $\bar k$ 上同构的 $k$-对象在 $k$ 上同构」理解（与 $H^1(\mathrm{Gal}(\bar k/k),G_E)$ 的解释及后文 $\mathrm{Iso}(\mathcal C(k))\simeq\sqcup Y_i(k)/\mathrm{GL}(N_i,k)$ 一致），已加译注。
3. **总势公式（p.54）**：$W_E^{\mathrm{tot}}(\alpha)=\sum_{n\ge2} W_n(\alpha,\ldots,\alpha)/n$，文本层版式无法区分「除以 n」与「乘以 n」，按 CY 方程一致性取除以 n。
4. **注记 17（p.56）**：$[W]=u\,\mathrm{Tr}$、$[W_k]=u^k\,\mathrm{Tr}$ 与 $\deg u=+2$ 的次数约定未逐一核算，照原文直译。
5. **原文笔误（p.49）**：「$\sigma(E)$ is isomorphic to $E$」应为 $\sigma(E')\simeq E'$，已按显然意图修正。
6. **记号冲突（p.56）**：注记 17 中 $k$ 同时表示基域与整数（$d=2k+1$，$W_k$），照原文保留。
7. **图像核对未完成**：本次执行模型不支持读图，已渲染 `work/ch03_pages/ks-045.png` … `ks-060.png`，但未能目视核对；PDF 副本为 `work/ks0811.pdf`。

---

## §2 分次李代数的稳定性条件（ch02.tex，ks-ch02 子代理）

| 项目 | 内容 |
|------|------|
| 覆盖 | 原文 PDF pp.20--44（第 2 章实际止于 p.44，第 3 章自 p.45 开始；比任务描述的"约 20--35"多出 §2.7--2.9）。§2.1 稳定性数据、§2.2 重新表述、§2.3 拓扑与壁交叉公式、§2.4 穿越第二类壁、§2.5 不变量 Ω(γ) 与二重对数函数、§2.6 辛双环面、§2.7 复可积系统、§2.8 与 Joyce/Bridgeland--Toledano Laredo 的关系、§2.9 gl(n) 上的稳定性数据。无 `\todo`，无省略公式，无"证明从略"（原文本身为 sketch 的照译为"只概述证明"） |
| 篇幅 | 614 行 LaTeX；显示公式 58 个（编号 17 个 `eq:2.1`--`eq:2.17`，均经 `\eqref` 或 `\ref` 引用；无编号 `\[ \]`/`multline*` 41 个） |
| 定理类 | 定义 5（Def 1--5）、定理 3（Thm 2--4）、命题 5（Prop 1--5）、引理 2（Lem 1--2）、推论 1（Cor 1）、猜想 2（Conj 2--3）、注记 10（Rem 4--13）、例 1（Ex 2）、证明 8 段。preamble 已有 `conjecture` 环境，未重复定义 |
| 编号对照 | 定理类环境沿用 preamble 的 `[section]` 自动编号（theorem/lemma/proposition/corollary/conjecture 共用计数器），**每个环境行尾以 `% 原文 ...` 注释标出原文编号**，便于对照。对照：Def 1--5 → 定义 2.1--2.5；Rem 4--13 → 注记 2.1--2.10；Thm 2 → 定理 2.1、Prop 1 → 命题 2.2、Prop 2 → 命题 2.3、Lem 1 → 引理 2.4、Cor 1 → 推论 2.5、Thm 3 → 定理 2.6、Prop 3 → 命题 2.7、Thm 4 → 定理 2.8、Prop 4 → 命题 2.9、Lem 2 → 引理 2.10、Conj 2 → 猜想 2.11、Conj 3 → 猜想 2.12、Prop 5 → 命题 2.13；Ex 2 → 例 2.1 |
| 补充宏 | chunk 开头 `\providecommand`：`\Supp \Li \Spf`；其余用 preamble 既有宏（`\Stab \Arg \inner \rk \Hom \calD \calH \calO \calM \calN \G \P` 等），`\ker` 用 LaTeX 内置。未改动 preamble。保留旧骨架标签 `def:stability-data` 作为定义 2.1 的别名（ch03.tex 第 332 行引用它） |
| 节标题 | §2.5 原文 "Invariants Ω(γ) and the dilogarithm" 译为"不变量 Ω(γ) 与二重对数函数"（骨架原作"二对数函数"，改为通行译法"二重对数"）。§2.9、§2.5 标题含数学式，用 `\texorpdfstring` 处理书签 |
| 编译 | `cd source && xelatex -interaction=nonstopmode -halt-on-error -output-directory=build main.tex` 两遍均 **exit=0**；0 error，0 Overfull/Underfull，0 hyperref 警告（日志 `build/ch02_final.log`）。未定义引用仅为前向引用 `sec:4, sec:4.2, sec:5, sec:6, sec:6.1, sec:7, sec:7.1, sec:8`（对应章节尚未翻译；其中 `sec:6` 在注记 2.6、`sec:8` 在 §2.6 末为本章引用） |
| 引用 | 沿用 ch01 的数字方括号风格 [1] [8] [10] [11] [13] [18] [24] [27] [28] [29] [32] [40] [73]；原文脚注 7--10 译为普通 `\footnote` |
| 术语 | 沿用 glossary.tsv 与 ch01：稳定性数据/中心荷/支撑性质/pro-幂零/严格扇形/壁/壁交叉公式/顺时针顺序/本原向量/辛格/二重对数函数。新增：第一类壁/第二类壁、边缘稳定性壁（wall of marginal stability）、平行移动、单值性（monodromy）、截面（section）、主齐性空间（torsor）、伪 Hermite 形式、整仿射结构、吸引子流、Stokes 乘子、纯辫子群、Cartan 对合 |

### 公式核对方法与疑点

**核对方法**：本执行模型不支持读图，故用 PyMuPDF 对关键页（p.27, 30, 31, 33, 34, 36, 39--43）做逐词/逐字符坐标转储（`work/dump_words.py`、`work/dump_chars.py`，结果在 `work/words_dump.txt`），据此确定上下标归属。已据此确认：壁交叉公式 (eq:2.3) 的乘积范围与箭头方向；eq:2.7 的求和条件 $\gamma/n\in\Gamma$；eq:2.9 的 $y_i\prod_j x_j^{b_{ij}}=-1$；eq:2.13 $I_n$ 的 $n-1$ 个分式；eq:2.16 猜想 3 中 $\prod_{1\le j\le m} 1/l_j!$ 的归属；eq:2.17 的因子顺序。

**待核与译注**（3 条译者注）：
1. **p.38 $\mathcal{W}^{(1)}$ 的定义**：原文"the union over all $t\in\mathbb{C}^*/\mathbb{R}_{>0}$ of the sets of internal vertices of all trees in $\mathcal{W}^{(1)}$"——被定义的 $\mathcal{W}^{(1)}$ 又出现在定义中，按上下文应为各 $\mathcal{W}_t$ 中树的内部顶点。照译并加译注。同行 "swap the whole space" 显然是 "sweep" 之误，按"扫过"译出。
2. **p.38 插图**：原文在 Seiberg--Witten 例子后有一幅示意图（文本层仅有标签 $b_-, b_+$），译本未复制，加译注说明。
3. **p.42 分部积分公式**：文本层（字符级坐标确认）为 $\int_{v_2}^{+i\infty} e^{v_1 z_1(\varepsilon)}\frac{dv_1}{v_1}=\frac{1}{z_1(\varepsilon)}\frac{e^{v_1 z_1(\varepsilon)}}{v_2}+r_1(\varepsilon)$，照译；由分部积分主项似应为 $-\frac{1}{z_1(\varepsilon)}\frac{e^{v_2 z_1(\varepsilon)}}{v_2}$（指数中 $v_1$ 疑为 $v_2$），加译注。
4. **§2.2 的 $\Omega^1(\mathcal{D})_b$**：下标 $b$ 原文未解释（疑为 bounded 或允许边界极点），照原文保留。
5. **§2.8 "$E_\alpha\in U(\mathfrak{g}_C)$ 取值"**：原文先说取值于完备泛包络代数，后证实在 $\mathfrak{g}_C$ 中，照译。
6. **§2.4 命题 4 的 $\widetilde a:X_1\to\mathfrak g$**：原文说 "such that $\widetilde a(\gamma,Z)\in\mathfrak g_\gamma$"，与 $\Omega(\gamma)$ 的记号无冲突，照译。
7. **图像核对未完成**：模型不支持读图，已渲染 `work/pages/p027.png` … `p043.png`，但未能目视核对；建议人工抽查 p.27（壁交叉公式）、p.33（$\Omega$ 分解）、p.41（猜想 3）。
