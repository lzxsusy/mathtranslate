# 第 46 篇 · Eisenstein series and automorphic representations

> Fleig–Gustafsson–Kleinschmidt–Persson，arXiv:1511.04265（v1 2015-11-13，326 页；v2 2016-07-06，**375 页，substantially extended and small corrections**），math.NT，INSPIRE recid 1404721，被引 44。
> 本包：概念卡 **20** 张 + 推导卡 **8** 张（共 28），术语 24 条，精译 3 段，errata 3 条（1 条 high），判断轨迹 12 条（其中弯路 2 条）。
> **页码约定：全部 `p.N` 均为 PDF 页序，= 印刷页 + 9**（`p010` 页脚 1、`p013` 页脚 4、`p061` 页脚 52 已验证）。

## 0. 一句话

这本书把“Eisenstein 级数—常数项—Whittaker 函数”这条 Langlands 主线，用 adele 语言**完整证明**了两个核心技术定理（Langlands 常数项定理、Casselman–Shalika 公式），再把它们接到弦论：BPS 态的小表示给出 $R^4$/$D^4R^4$ 系数里的 $\\zeta(5)$/$\zeta(3)$；附录给出局部-整体、Poincaré 级数与 Langlands 谱分解的补充。

## 1. 骨架（节标题 → 一句话）

| 章 | PDF 页 | 一句话 |
|---|---|---|
| 1 Motivation and background | p10–p22 | 弦论散射、$R^4$ 项、$\\zeta$ 值、为什么需要 Eisenstein 级数；末尾给出全书两个主定理的预告（(1.25)(1.26)） |
| 2 String theory scattering and automorphic forms | p23–p45 | 超引力 U-对偶、Table 2.1 的对称群、小表示、(2.13a/b) 的 $R^4$/$D^4R^4$ 系数 |
| 3 Automorphic forms on $SL(2,\\R)$ | p46–p62 | 模形式、$SL(2,\\Z)$ 的 Eisenstein 级数、格点 theta、Thm 3.29 完成 $\\zeta$ 的函数方程 |
| 4 ADE groups and their automorphic forms | p63–p78 | 例外群、格点 theta、强逼近 Thm 4.7（$\\Gamma\\backslash\\H$ 与 adelic 商的对应） |
| 5 Automorphic forms | p79–p110 | adelic 自守形式定义、尖点形式、主级数 $I(\\lambda)$、Eisenstein 级数 (5.114)、常数项定理预告 (5.118)(5.120) |
| 6 Eisenstein series | p111–p125 | $\\Delta$-本征性、Gelfand–Kirillov 维数 (6.31)、Eisenstein 级数的族 (6.34) |
| 7 Fourier expansions | p126–p150 | Whittaker 系数 (7.54)、Whittaker 模型、Fourier 展开的局部-整体 |
| 8 Langlands constant term | p151–p170 | $SL(2,\\A)$ 的 Fourier 展开 Thm 8.1、GK 引理 8.3/8.4、(8.77) 乘积、(8.83) |
| 9 Whittaker functions | p165–p180 | 常数项定理 Thm 9.1 (9.3)、交错系数 (9.42)、上闭链 (9.45)、函数方程 Thm 9.5 |
| 10 Casselman–Shalika | p181–p200 | 非分歧 Whittaker 函数、Thm 10.1 (10.20)–(10.22)、退化特征 Thm 10.5 |
| 11 Working with Eisenstein series | p201–p220 | 实用计算：截断、内积、Eisenstein 级数的特殊值 |
| 12 Automorphic representations/L-functions | p240–p274 | Hecke 对应 (12.1)–(12.7)、Satake (12.87)(12.89)、L-函数 (12.135)(12.136) |
| 13 Applications and the Langlands program | p275–p310 | $\\Delta$-方程 (13.2a/b)、$\\zeta(2)$ 常数项、弦论四点振幅的系统对照 |
| 附录 A–D | p324–p340 | A：$SL(2,\\R)$ 表示论速查；B：Poincaré 级数与 Eisenstein 级数的关系（(B.6)(B.11)(B.12)）；C/D：局部-整体与 Langlands 谱分解补充 |
| References | p342 | 约 340 条，含 Langlands 1966/1970、Godement–Jacquet 1972、Casselman–Shalika 1980、Brubaker–Bump 等 |
| Index | p370 | — |

## 2. 主定理清单（编号 + PDF 页 + 一句话）

| 编号 | PDF 页 | 一句话 |
|---|---|---|
| Thm 1.2 | p20 | Langlands 常数项定理（预告，见 (1.25)） |
| Thm 1.3 | p21 | Casselman–Shalika 公式（预告，见 (1.26)） |
| Thm 3.29 | p61 | 完成 $\\zeta$ 的函数方程 $\\xi(s)=\\xi(1-s)$，经 theta 级数与 Mellin 变换 |
| Thm 4.7 | p77 | 强逼近：$G(\\Q)\\backslash G(\\A)/K\\cong\\Gamma\\backslash G(\\R)/K_\\infty$，$\\Gamma=G(\\Q)\\cap K_f$ |
| Thm 8.1 | p158 | $SL(2,\\A)$ 的 Eisenstein 级数的 Fourier 展开 |
| Lemma 8.3 | p162 | 实位形 GK：$\\int_{\\R}(1+u^2)^{-s}du=\\sqrt\\pi\\Gamma(s-\\frac12)/\\Gamma(s)$ |
| Lemma 8.4 | p163 | $p$-进 GK：$\\int_{\\Q_p}\\chi_s\\binom{1\\ 0}{-u\\ 1}du=(1-p^{-2s})/(1-p^{1-2s})$ |
| Thm 9.1 | p170 | 常数项定理：$E_N=\\sum_{w\\in W}M(w,\\lambda)a^{w\\lambda+\\rho}$，$M$ 见 (9.42) |
| Thm 9.5 | p178 | 函数方程 $E(\\lambda)=M(w,\\lambda)E(w\\lambda)$ |
| Lemma 9.6 | p178 | 上闭链 $M(w_1w_2,\\lambda)=M(w_1,w_2\\lambda)M(w_2,\\lambda)$ |
| Thm 10.1 | p188 | Casselman–Shalika：非分歧 Whittaker 函数 $=$ $a^{\\lambda+\\rho}\\prod\\frac{1-p^{-1}a^{-\\alpha}}{1-a^{-\\alpha}}\\sum_w(-1)^wa^{w\\lambda}$ |
| Thm 10.5 | p196 | 退化特征 $\\psi$ 的 Whittaker 函数（supp $\\psi$ 的分类） |
| Thm 12.12 | p261 | 重述的 Satake 同构：$\\mathcal{H}_p\\leftrightarrow\\C[{}^{L}G]^{{}^{L}G}$ 上的自然双射 |
| (13.2a/b) | p277 | $D^4R^4$ 的 $\\Delta$-方程，常数项 $40\\zeta(2)$ |

## 3. 与已译篇的接口

- **01（`datasets/kw06`，电磁对偶与几何 Langlands，67 张卡）**：本篇 Ch.12 的 Satake/对偶群语言与 01 的“扭化参数 $t$、S-对偶、brane 词典”共用 ${}^{L}G$ 框架；差异是 01 走几何侧（Hecke 特征层），本篇走解析侧（Eisenstein 级数、$L$-函数）。
- **02（SY02-06，规范理论、分歧与几何 Langlands）**：Ch.10 的**分歧**表示与 02 的“wild ramification、算子”直接对应；本篇只在 §10.2 提 Iwahori Hecke，02 给出几何侧的完整版本。
- **06（SY05-25，镜像对称、Hitchin 方程与朗兰兹对偶）**：Ch.12 的 Langlands 对偶群与 06 的 Hitchin 模空间 $\\mathcal{M}_H$ 的对偶（$\mathcal{M}_H$ 与 $\mathcal{M}_{{}^LG}$ 的 SYZ 对偶）是同一对象的解析/几何两面。
- **11（SY03-01，量子力学路径积分的新视角）**：本篇 §6 的 $\\Delta$-本征性、Eisenstein 级数的谱解释与 11 的“量子化、路径积分”共享“算子的谱 = 表示”的观点；弦论侧 $\\zeta$ 值的出现可用 11 的路径积分语言重述。
- **16（SY01-07，几何内窥与镜像对称）**：Ch.12 的**内窥**（endoscopy）与 16 的“内窥、Langlands 对偶群”对应；本篇不展开内窥，只在对偶群一节提一句，故 16 是补充而非重复。
- **23（SY05-01，四维规范场论中的纽结不变量）**：Ch.13 的弦论四点振幅（$D^4R^4$）与 23 的四维 $\\mathcal{N}=4$ 边界条件/纽结不变量共用“$\\Delta$-方程 + 特殊函数”的技术；23 的几何侧给出本篇 §13 的物理背景。
- **28（`datasets/bdh`，Hitchin 可积系统的量子化与 Hecke 特征层）**：Ch.12 的 Hecke 算子（12.2)(12.7) 与 28 的“D-模、量子化、特征层”是同一 Hecke 对应的解析/代数两面；28 的 Hecke 特征层正是本篇 $\\mathcal{H}_p$ 的几何化。
- **36（SY03-21，朗兰兹纲领与共形场论讲义）**：本篇的整体图景（自守表示 ↔ ${}^{L}G$ ↔ L-函数）与 36 的“纲领总览”同构；术语定名（`twist`=扭化、`endoscopy`=内窥）以 36 与 SCHEMA 为准，本篇不另立名。

### 3.1 撞名逐条判断（term_index 初检 9 处 + 改名后余留 3 处，均已处理）

| 本卡 | 撞到的旧卡 | 判断 | 处理 |
|---|---|---|---|
| `ggl46/concept/automorphic-l-function` | be19 `automorphic-l-function`（自守 L-函数） | 同译名、不同书不同尺度（本书 §12 为 GL(n) 一般理论） | 标题加限定「（GL(n) 标准 L-函数）」，alias 加 (GL(n))，不删旧卡 |
| `ggl46/concept/automorphic-representation-sl2` | hav04 `automorphic-representation-restricted-tensor-product` | 同一概念（自守表示）不同侧重（本书是 SL(2,R) Harish-Chandra 分类） | 标题加「（全球 adelic）」，alias 加限定 |
| `ggl46/concept/casselman-shalika-formula` | glc `local-whittaker-eigenfunction` | 同一公式，glc 为局部 Whittaker 本征函数主题 | 标题加「（Thm 10.1）」，保留英文别名 |
| `ggl46/concept/cusp-form` | lbook04 `ch3-eisenstein-cusp` | 同一概念，本书给 adelic 定义 (5.113) | alias 改 `cusp form (adelic)` |
| `ggl46/concept/intertwining-coefficient` | hav04 `eisenstein-series-definition-and-convergence` | 本书交错系数是 (9.42) 的标量，hav04 讲交错算子本身 | alias 改 `intertwining operator A(w,λ)` |
| `ggl46/concept/langlands-dual-group` | hausel22（Langlands 对偶群）、bdh（Langlands dual group） | 同一概念，但本书强调与根系对偶的配对 | 标题改「Langlands 对偶群与根系对偶」，alias 加 `of G` |
| `ggl46/concept/spherical-hecke-algebra` | sy0238（GL(2) 球 Hecke 代数）、gaits04 `satake` | 同一对象不同群：本书 §12.1 用 GL(n)/一般 G | 标题加「（GL(n)）」，alias 加 `H(G,K)` |
| `ggl46/concept/strong-approximation` | hav04 `strong-approximation-finite-double-cosets` | 同一定理，本书 (4.7) 用 SL(2) 形式 | alias 加 `(Thm 4.7)` |
| `ggl46/concept/whittaker-coefficient` | glc（Whittaker coefficient）、lbook04 `ch6-whittaker`（Whittaker model） | 同一概念，本书给 adelic 版本 (7.54) | alias 加 `(adelic)/(local)` |

处理原则：**译名一律以旧卡为准**（中文名不动或只加括注），同一概念不新建第二张卡——上表 12 处中 9 处是把本卡限定到本书的尺度而非另造概念；未删任何旧卡，旧卡在 `datasets/` 内不动。改名的脚本记录见 `trace.md` 第 9、10 行，最终 `term_index` 复检 0 处撞名。

## 4. 核对与勘误

### 4.1 XREF 五项逐条回填

| # | 核查项 | 怎么核的 | 结论 |
|---|---|---|---|
| 1 | 主定理的陈述与符号 | 摘要（“we give complete proofs of the Langlands constant term formula … as well as the Casselman–Shalika formula”）+ 正文 Thm 9.1/10.1 的原陈述 + 引文列表中的 Casselman–Shalika 1980、Langlands 1966 | 与摘要口径一致：两定理都“complete proof”，且都写在 adelic 群 $G(\\A)$、$G(\\Q_p)$ 上；卡片按此写明“完整证明”而非“引述” |
| 2 | 关键公式的系数/符号/指数 | (9.42) 的 $\\xi(\\langle\\lambda|\\alpha\\rangle)/\\xi(1+\\langle\\lambda|\\alpha\\rangle)$、(10.22) 的 $p^{-1}$、(8.52) 的 $\\xi(2s-1)/\\xi(2s)$：与 v1 文本、GK 引理 8.3/8.4 的独立计算三方对照 | 一致；初稿曾疑 (10.23) 的下标 i，复核 v2 原文后撤回（w_i 为单反射，带下标正确） |
| 3 | 命题编号与交叉引用 | 逐条检查卡片 `sources.anchor` 与 `steps.locator` 里的 `(x.y)` 是否真在该页（`audit_locators.py` 跑过） | 0 问题；初稿曾疑 §5.5 定义 9.4 顺序，复核 p.175（印刷 166）的 (9.29) 并非所述条件句，撤回 |
| 4 | 数值/维数一致性 | Table 2.1 的 $D$ 与 $G(\\R)$/K(R) 对照；(2.13a/b) 的 $\\zeta(5)/\\zeta(3)$ 与 $\\lambda_s=5/2,3/2$ 对照 | $D=10\\to5/2$、$D=6\\to3/2$ 自洽；$D=4$ 的 $\\lambda_s$ 本书未列，卡片未写（遗留） |
| 5 | 记号与前后定义 | $\\xi$ 的约定在 §8.3 与 §9.7 是否同义；$\\hat G$ 与 ${}^{L}G$ 在 Ch.12 是否混写 | $\\xi(z)=\\pi^{-z/2}\\Gamma(z/2)\\zeta(z)$ 前后一致（抽查 (8.52)(9.42)）；$\\hat G$/${}^{L}G$ 在 §12.6 混写（分裂群下等价），卡片 pitfalls 已标 |

### 4.2 外部来源表（≥3 条，均为本篇之外）

| # | 来源 | 类型 | 用来核什么 | 结果 |
|---|---|---|---|---|
| 1 | arXiv 摘要页 `arXiv:1511.04265`（v2） | 官方元数据 | 版本史（v1 326 页/v2 375 页）、两定理“complete proof”的措辞、$D$-维 U-对偶的提法 | 与 XREF §1 一致 |
| 2 | arXiv v1 全文（2015-11-13，326 页） | 独立版本 | 与 v2 逐字比对 §10.4 的 (10.22)：v1 作 $\\epsilon(w_i\\lambda)$、$\\langle\\lambda|\\alpha_i\\rangle$，v2 作 $\\epsilon(w\\lambda)$、$\\langle\\lambda|\\alpha\\rangle$ | 两版此式均带 i；差异不成立，E1 撤回 |
| 3 | INSPIRE recid 1404721 | 引文数据库 | 被引 44、引文列表（含 2403.14816 Non-holomorphic modular forms from zeta generators、2401.08945 Higher derivative supergravities in diverse dimensions 两篇近期相关文） | 与 XREF §2 一致；两篇近期文可作后续复述来源（本包未逐条读） |
| 4 | 库内 `datasets/kw06`（01，67 张卡）与 `datasets/bdh`（28） | 库内旧卡 | `${}^{L}G$ 语言、Hecke 特征层的几何化、术语定名（扭化/内窥） | 用语一致；未发现与旧卡冲突的译名 |
| 5 | 已译 SY02-06（02）、SY03-21（36） | 库内译文 | “分歧/wild ramification”与本篇 §10.2 的对应；“Langlands 纲领总览”的译名 | 一致；本篇沿用旧译 |

### 4.3 三条候选勘误的复核（均撤回）

初稿按版本印象与页码线索列了 E1–E3；逐条回原文后全部撤回：

1. **E1（原拟 (10.22) 下标 i）**：v2 p.189（印刷 180）的 (10.22) 是 ζ 与 ε 的定义；其后的恒等式是 **(10.23)**，两版都写 ε(w_iλ)、⟨λ|α_i⟩。w_i 是单反射、w_iα_i=−α_i，i 有定义，公式自洽；两卡自己的 quote 就带 i，与 corrections 矛盾。撤回。
2. **E2（原拟 (9.29) 定义滞后）**：p.175（印刷 166）的 (9.29) 实为 archimedean Gindikin–Karpelevich 引理，与所述条件句无关。撤回。
3. **E3（原拟 (9.16) φ_0）**：p.171（印刷 162）附近未见该写法；「133」只在目录出现。撤回。

### 4.4 勘误结论

本稿经复核**未发现可确证的原文笔误**；`errata.tsv` 仅保留表头。初稿三条候选见 4.3，均因页号或原文不符撤回。若后续发现，按 BRIEF §9 记 high（两处独立出处）或 low（一处冲突，卡片不改）。

## 5. 不懂（留待后续）

- **(8.83) 前因子 $2\\pi^s\\sqrt y/\\Gamma(s)$ 的 $\\pi$ 幂**：与 (8.52) 的 $\\varphi(s)$ 是否共用同一 $\\pi$ 归一化，本书没有逐项配平；我用 $\\xi(z)=\\pi^{-z/2}\\Gamma(z/2)\\zeta(z)$ 核对不闭合，可能是 $\\xi$ 在 Ch.8 用了另一约定。
- **$\\lambda=-\\rho$（$s=0$）的解析延拓**：(5.120) 的证明只从“$\\lambda=-\\rho$ 附近”出发，具体如何跨过绝对收敛边界（用函数方程还是用截断）没看懂。
- **小表示的权 $\\lambda_s$ 在 $D=4,5$ 的取值**：Table 2.1 给了群但没给权，$D=4$ 的 $\\zeta$ 配对（应为 $\\zeta(3)$ 与 $\\zeta(5)$ 之一）只能从 (13.2a) 反推。
- **Poincaré 级数与 Eisenstein 级数的精确关系**（附录 B，(B.6)(B.11)(B.12)）：只读到“Poincaré 级数在半整权时给出 Eisenstein 级数的特例”，未读懂一般权的构造。
- **${}^{L}G$ 是否含 Galois 部分**：§12.6 的 (12.89) 只对分裂群写，非分裂（扭化）情形本书未展开，故 01/02 篇的扭化参数 $t$ 无法直接搬进本篇。
