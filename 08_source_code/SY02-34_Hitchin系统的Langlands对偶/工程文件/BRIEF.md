# BRIEF —— SY02-34《Hitchin 系统的 Langlands 对偶》

## 原文

| 项 | 内容 |
|---|---|
| 原题 | *Langlands duality for Hitchin systems* |
| 作者 | R. Donagi, T. Pantev |
| 版本 | arXiv:math/0604617v3 [math.AG], 22 Dec 2011（未正式发表，v3 即定稿） |
| 规模 | 75 页（PDF 页 = 印刷页 + 0；标题页、目录各 1 页，正文 p.2–72，参考文献 p.72–75） |
| 结构 | §1 引言（含 1.1 主结果 / 1.2 提纲 / 1.3 未决问题 / 1.4 回顾与记号）；§2 经典极限；§3 室 Prym 簇的对偶；§4 Higgs gerbe 的对偶（4.1–4.7）；§5 推广与精细化（5.1 约化群 / 5.2 广义 1-动机 / 5.3 导出范畴的等价 / 5.4 Hecke 特征层）；§6 室 Prym 的拓扑结构（6.1 / 6.2）；附录 A Hecke 函子与谱数据 |
| 文件名 | `math-0604617_Donagi_hitchin-langlands.pdf` |
| 底本位置 | `C:\Users\admin\Desktop\补充文献_2026-11-24\03_Hitchin与非阿贝尔Hodge\` |

**原文性质。**研究论文（research article），非讲义、非综述。特点有四：

1. **四条主定理（A–D）一次宣布，证明分散在 §3–§5 与附录**。定理 A（底空间同构 + 纤维级对偶）、定理 B（B−Δ 上两个 Higgs gerbe 的对偶）、定理 C（约化群情形）、定理 D（阿贝尔化 Hecke 特征层）。§1.1–1.2 是全文的“地图”，译者必须让读者在那里就把 A–D 的**陈述**读清楚，否则后面无处对照。
2. **公式全文连续编号**（(1), (2), …），定理类条目（定理/引理/命题/推论/定义/断言/注/猜想）**按节共用一套连续编号**（定义 1.1、引理 3.3、断言 3.5、注 4.15 等）。四条主定理用字母 A–D，不占节号。译本的编号必须与原文逐一对应，否则读者按原文页码查找会全线错位。
3. **重记号（accent）在 PDF 文本层全部丢失**（见“已知坑”第 1 条）。原文区分 $\overline{\mathcal T}\supset\mathcal T\supset\mathcal T^0$、$\widetilde C$ 与 $C$、$\widetilde x$ 与 $x$、$\bar p$ 与 $p$，这些差别在纯文本抽取里**一个都不剩**。任何“读文本→写 LaTeX”的流程都会在此处静默出错，必须回页面图核对。
4. **原文有真实笔误与记号不统一**（如集合构造子把 $\in$ 打成 $\subset$、“Langlads”/“discriminats”/“isomorphsim” 之类拼写、$\mathrm{root}_{[{}^L\mathfrak g]}$ 下标带方括号而另处不带）。译本一律照原文保留并出译注或登记，不改正文。

## 一句话主旨

Hitchin 系统对群 $G$ 与对其 Langlands 对偶群 ${}^LG$ **互为对偶**：底空间经不变双线性型同构且保持判别除子，判别式之外的纤维是对偶极化阿贝尔簇；这个纤维级对偶可以整体提升为两个 Higgs gerbe 之间（$B-\Delta$ 上）作为交换群栈的对偶，从而把非中性连通分支、Fourier–Mukai 导出等价、以及几何 Langlands 预言中的 Hecke 特征层的“经典极限”统一在同一句话里。

## 五步逻辑链

1. **底空间与室覆盖**（§1.2.1, §3 开头）：Hitchin 底 $B=H^0(C,(K_C\otimes\mathfrak t)/W)$ 只依赖 $(\mathfrak g,W)$；选一个 $G$-不变双线性型给出 $\mathrm{l}^{\mathrm{base}}:B\to{}^LB$，保持判别除子，并提升为万有室覆盖的同构 $\mathrm{l}^{\mathrm{cam}}$。类型 B/C 互换，F/G 下 $\mathrm{l}^{\mathrm{base}}$ 非恒等（交换长/短根）。
2. **三个群概形**（§3）：$\overline{\mathcal T}\supset\mathcal T\supset\mathcal T^0$ 是 $C$ 上的交换群概形；Hitchin 纤维是 $\mathcal T$-主齐性空间（[DG02]），连通分支群是 $\pi_1(G)$。比较 $H^1(C,\cdot)$ 得 $\mathrm{cochar}(P_b)\cong \mathrm{cochar}({}^LP_{\mathrm{l}^{\mathrm{base}}(b)})^\vee$，且极化相容 → 定理 A。
3. **从纤维到 gerbe**（§4）：非中性分支 $\mathrm{Higgs}_\alpha$ 是 $\mathrm{Higgs}_0$-主齐性空间，其对偶是 $B-\Delta$ 上的 $U(1)$-gerbe；这些 gerbe 全部由单个 $Z(G)$-gerbe $\mathrm{Higgs}$ 经 $\beta:Z(G)\to U(1)$ 诱导。关键在于用**阿贝尔化 Hecke 对应** $\mathrm{Trans}_{\lambda,\tilde x}$ 把各分支串起来，再用**阿贝尔化张量化算子** $\mathrm{Tens}_{\lambda,\tilde x}$ 在对偶侧作对应操作 → 定理 B。
4. **约化群与 1-动机**（§5）：把简单群的结果沿 $1\to K\to G\times H\to G\to 1$ 推广到连通约化群（定理 C），并把 $B-\Delta$ 上的交换群栈纳入 [Lau96] 的广义 1-动机框架，得导出范畴的等价与 Hecke 特征层（定理 D）。
5. **拓扑输入**（§6）：定理 A 的极化相容性最终依赖对室 Prym 余特征标的显式计算——用局部系统 $A=(p^0_*\Lambda)^W$ 的 Leray 谱序列与 Poincaré 对偶，给出 $\mathrm{cochar}(P_b)$ 的显式公式（命题 6.5、推论 6.6）。

## 分块表

| 块 | 节 | PDF 页 | 原始文件 | 编号条目 | 图 | 目标文件 | 状态 |
|---|---|---|---|---|---|---|---|
| 1 | §1.1–1.2.1 | 2–4 | 原文/p002–p004 | 定理 A | — | chunks/ch01.tex | ☑ |
| 2 | §1.2.2–1.2.3 | 4–6 | p004–p006 | 定理 B | — | chunks/ch02.tex | ☑ |
| 3 | §1.2.4–1.4 | 6–10 | p006–p010 | 定理 C、D、定义 1.1 | — | chunks/ch03.tex | ☑ |
| 4 | §2 | 10–16 | p010–p016 | 猜想 2.1、定义 2.4、猜想 2.5 | — | chunks/ch04.tex | ☑ |
| 5 | §3 | 16–24 | p016–p024 | 引理 3.2–3.3、断言 3.5、推论 3.6 | 3×3 交换图 | chunks/ch05.tex | ☑ |
| 6 | §4.1–4.4 | 24–30 | p024–p030 | 引理 4.1、4.2、定理 B(7) | — | chunks/ch06.tex | ☑ |
| 7a | §4.5–4.6 | 30–35 | p030–p035 | 引理 4.5、注 4.6、(11)–(15) | (13)(14) 交换图 | chunks/ch07.tex | ☑ |
| 7b | §4.7 | 35–47 | p035–p047 | (16)–(29)、引理 4.7–4.14、注 4.9/4.15、定理 4.13 | (18)(28) | chunks/ch07b.tex | ☑ |
| 8 | §5.1 | 47–56 | p047–p056 | 定理 C 的证明、(30)–(47) | 12 幅 tikzcd | chunks/ch08.tex | ☑ |
| 9 | §5.2–5.4 | 56–60 | p056–p060 | 引理 5.3、5.4、推论 5.5、定理 D | 2 图 + 2 表 | chunks/ch09.tex | ☑ |
| 10 | §6 | 60–67 | p060–p067 | (48)–(51)、引理 6.1–6.3、命题 6.5、推论 6.4/6.6 | Figure 1（p.61）+ 重绘 2 图 | chunks/ch10.tex | ☑ |
| 11 | 附录 A | 67–72 | p067–p072 | 注 A.1、定义 A.2、(A.1)(A.2) | 3 幅交换图 | chunks/ch11.tex | ☑ |
| 12 | 参考文献 | 72–75 | p072–p075 | 39 条 | — | chunks/ch12.tex | ☑ |

### 完稿对账（2026-11-25 收工）

| 项 | 原文 | 译本 |
|---|---|---|
| 页数 | 75（p.1–p.75） | 70（含封面、译者说明、两页目录） |
| 编号公式 | 51 个，(1)–(51) | 51 个，aux 核对 1–51 连续无跳号 |
| 编号图表 | 1 个（Figure 1, p.61） | 1 个（重绘），另重排 12 幅 tikzcd 与 6 幅块图 |
| 章节 | 6 节 + 附录 A + 参考文献 | 1–6 节 + 附录 A + 参考文献，TOC 32 条 |
| 编译 | — | 0 error / 0 Missing character / 0 Overfull / 0 未定义引用 |
| 参考文献 | 39 条 | 39 条；正文引用键 32 个，表内缺键 0 个（7 条原著未引） |

## 施工流程（每块）

1. 读 `work/通读笔记.md` 对应节 + `work/glossary.tsv` + 上一块 `work/handoff/chNN.md`。
2. 读该块 `原文/pNNN.txt`，**同时打开 `pages/pNNN.png` 逐符号核对**（尤其重记号 $\bar{\ }$、$\tilde{\ }$、上标 ${}^L$、方括号下标）。
3. 写 `源码/chunks/chNN.tex`：保留原文编号、不补写、不合并、不拆分段落层级。
4. 单块编译：`xelatex -interaction=nonstopmode main.tex`。
5. 写 `work/reports/chNN.md`（5 行：页范围 / 编号条目数 / 译注数 / 回图核对处 / 遗留问题）+ `work/handoff/chNN.md`（200 字以内）。
6. 回写 `work/glossary.tsv`、`work/疑点清单.tsv`、`work/外调查证记录.md`。

## 质量标准

- **忠实**：不增删论断；原文的跳步照跳，另出译注说明“原文此处未展开”。
- **排版**：公式环境只用 `equation`（多行用 `align`）；交换图用 `tikz-cd` 重绘并在 reports 登记“译者图为重绘”。
- **语言**：一句一逻辑重心，单句 ≤60–70 汉字；全角标点；英文术语与汉字间半角空格；译注只在会误解处出现，≤120 字，必带 `[来源：…]` 或 `[译者按（无外部依据）：…]`。
- **编译**：未定义引用 0、重复书签 0、Overfull 0、缺字 0。

## 交付物

`成品/SY02-34_Hitchin系统的Langlands对偶_中文译注版.pdf` + `源码/`（main.tex, preamble.tex, chunks/）+ `工程文件/`（BRIEF、通读笔记、疑点清单、glossary、reports、handoff、外调查证记录）。

## 已知坑

1. **文本层丢重音**：`pymupdf` 抽取把 $\overline{\mathcal T}$、$\widetilde{\mathcal T}$、$\mathcal T^0$ 一律抽成 `T`（`T ⊃T ⊃T 0`）；$\widetilde C$ 抽成 `eC`/`fCb`；$\bar p$ 抽成 `¯p` 但位置乱。结论：**任何带重记号的符号都必须回页面图**，且 170 dpi 不足以区分 $\mathcal T$ 与 $\overline{\mathcal T}$，需 ≥900 dpi 局部裁切。
2. **$\mathcal T$ 不是极大环面 $T$**：正文的 $\mathcal T$ 是 $C$ 上的正则中心化子群概形（[DG02]），与 $\mathfrak t$、$T$ 极易混淆。译文首次出现处出译注。
3. **公式号在左侧**（`leqno`），且全文连续编号——不能套模板里的 `\numberwithin{equation}{section}`。
4. **只有一处编号图**（Figure 1，PDF p.61 的弧系图）；其余交换图都是文本层拼的，抽取后成碎片，必须逐张回图用 `tikz-cd` 重绘。
5. **原文 p.48 附近 (30)(31) 两个正合列里字母 $G$ 被用了两次**（整体约化群 vs 单因子的乘积），须回图确认后出译注。
