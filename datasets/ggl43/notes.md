# 第 43 篇 · Global topology of the Hitchin system

> 作者 Tamás Hausel；arXiv:1102.1717v2（v1 2011-02-08，v2 2011-09-10，41 页），Handbook of Moduli 综述。
> 本包产物：概念卡 10 张、推导卡 3 张、术语 26 条、选段精译 4 段、勘误 7 条。

## 0. 页码约定

- 一律用 PDF 页序。本篇 PDF 页 = 印刷页（核对：`txt/43/p002.txt` 页脚为 2，`txt/43/p041.txt` 页脚为 41），所以 `[p.N]` 与印刷页码一致。
- 卡片 `sources.pages` 为 PDF 页，`anchor` 形如 `A p.14 §3.2`；公式锚点只在该公式确实出现在该页时才写（如 `A p.34 eq (5.17)`），已用 `audit_locators.py` 与自写脚本双重核对。
- 引用版本为 v2。**v1 的编号与 v2 不同**（§3.5 起整体差 1，见 §5 版本差异），凡从 v1 抄来的编号必须换算。

## 1. 一句话

Hitchin 系统是 SYZ 镜像的代数实现：正则纤维互为对偶 Abel 簇（Theorem 3.7），其上的 gerbe 平凡化把两侧的纤维对偶性提升为导出等价/上同调层面的「拓扑镜像对称」（Conjecture 3.20/3.23），本文综述它在 n=2,3 的证明（Theorem 3.24、4.17）以及由 perverse 滤过（P=W，Conjecture 5.3/5.9）与 Ngô 基本引理（(5.17)）给出的统一图景。

## 2. 文章骨架

| 节 | 页 | 一句话 |
| --- | --- | --- |
| 摘要 | 1 | 综述 Hitchin 系统总空间上同调的若干结果与猜想：Hodge 数满足镜像对称，证明 n=2,3。 |
| §1 Introduction | 1 | Hitchin 系统、镜像对称、Langlands 对偶的三重背景；N=4 超对称规范理论的 S-对偶经 KW 约化给 TMS。 |
| 1.1 Mirror symmetry | 4 | 拓扑检验 (1.1)–(1.3)；HMS 与 SYZ 两条进路。 |
| 1.2 Langlands duality | 6 | 对偶群 ^L G；^L GL_n=GL_n、^L SL_n=PGL_n、^L PGL_n=SL_n。 |
| 1.3 Hitchin system | 7 | 完全可积系统的定义（proper + generic fibre 环面）。 |
| §2 Higgs bundles and the Hitchin system | 8 | 模空间、Hitchin 映射、SL_n/PGL_n 变体、上同调的已知情形。 |
| 2.1 Moduli of vector bundles | 8 | N^d 半稳定丛；det 映射；ˇN^Λ。 |
| 2.2 The Hitchin system | 9 | T^*N 的 Higgs 对；χ:T^*N→A；Theorem 2.1、2.5、2.7。 |
| 2.3 SL_n and PGL_n | 11 | A_0、ˇχ、χ̂；M_Dol 与 ˇM_Dol/Γ。 |
| 2.4 Cohomology | 12 | 只有 n=2 完全已知（[HT1,HT2]）；Γ 在 H^*(ˇM) 上非平凡。 |
| §3 Topological mirror symmetry | 12 | 谱曲线 → 正则纤维 → 对偶 → gerbe → stringy 多项式 → 猜想与 n=2 验证。 |
| 3.1 Spectral curves | 13 | C_a⊂Tot(K)，s_a=λ^n+a_1λ^{n−1}+…+a_n。 |
| 3.2 Generic fibres | 14 | E=π_{a*}(L)、L=M(Δ)、d′=d+n(n−1)(g−1)、Theorem 3.3。 |
| 3.3 The case of SL_n and PGL_n | 15 | Prym^{d′}、范映射 Nm、Prym^0=ker Nm。 |
| 3.4 Duality of the fibres | 16 | 正合列对偶化得 ˇP_a=P̂_a；Theorem 3.7（SYZ 镜像）。 |
| 3.5 Gerbes | 17 | A-torsor/A-gerbe 定义；ˇB（µ_n-gerbe）非平凡；Theorem 3.11。 |
| 3.6 Stringy Serre polynomial | 18 | (3.15)/(3.19)；Theorem 3.17（crepant §）；Remark 3.18。 |
| 3.7 Topological mirror test | 20 | Conjecture 3.20/3.23；Theorem 3.22/3.24；3.27/3.28；Remark 3.29/3.30。 |
| 3.8 The case n=2 | 22 | C^× 作用的 Morse 分解；Theorem 3.32；弦论侧 (3.33)。 |
| §4 TMS for character varieties | 24 | 特征簇、非交换 Hodge、Frobenius 计数、n=2 的算术验证。 |
| 4.1 Arithmetic technique | 26 | Hodge–Tate 型 ⇒ E(X;u,v)=E(X,uv)；Theorem 4.11（Katz）。 |
| 4.2 Arithmetic harmonic analysis | 26 | Frobenius 型公式 (4.12)/(4.13)；Green 1955。 |
| 4.3 The case n=2 | 27 | (4.14)–(4.16)；Theorem 4.17。 |
| §5 Solving our problems | 29 | Hard Lefschetz / perverse TMS / S-对偶影子 / 基本引理四条线。 |
| 5.1 Hard Lefschetz | 29 | (5.1) 回文性、(5.2) curious HL、P=W（Conjecture 5.3、Theorem 5.4）。 |
| 5.2 Perverse TMS | 30 | perverse Serre 多项式 (5.6)–(5.8)、Conjecture 5.9、(5.11)。 |
| 5.3 Cohomological shadow of S-duality | 31 | (5.12)–(5.15)：FM 变换的 cohomological shadow。 |
| 5.4 From TMS to the fundamental lemma | 33 | A_ell、BBDG、支撑定理、(5.17)、Ngô 稳定化公式。 |
| §6 Conclusion | 34 | 与 GV/GW/DT/PT 不变量的联系；[GHS] 的 motivic 推进。 |
| References | 35–41 | 见 §5 的编号问题（[Gr]、[Se] 各重号）。 |

## 3. 主命题清单

「归属」列区分**本文证明**（本文给出的推导/验证）与**引用**（直接引用他人结果）。

| 编号 | PDF 页 | 一句话 | 归属 |
| --- | --- | --- | --- |
| Theorem 2.1 | 9 | Γ=Pic^0(C)[n] 在 H^*(ˇN^d) 上作用平凡，故 H^*(ˇN^d)=H^*(N̂^d) | 引用 [HN] |
| Theorem 2.5 | 11 | Hitchin 映射的坐标函数 Poisson 交换、dim A=dim N、generic fibre 是 Abel 簇开子集 ⇒ 代数完全可积 | 引用 Hitchin 1987 |
| Theorem 2.7 | 11 | χ 是 proper 代数完全可积系统，generic fibre 是 Abel 簇 | 引用 [Hi1],[Ni],[Fa] |
| Theorem 3.3 | 15 | a∈A_reg 时 χ^{−1}(a)≅Pic^{d′}(C_a)；SL_n 换 Prym^{d′} | 引用 Hitchin 1987, [BNR] |
| Theorem 3.7 | 17 | 正则纤维 ˇM_a、M̂_a 分别是互为对偶的 ˇP_a、P̂_a 的 torsor | 引用 [HT] |
| Theorem 3.11 | 18 | Triv_{U(1)}(ˇB^e\|ˇM^d_a)≅M̂^e_a，对称地 Triv(B̂^d\|M̂^e_a)≅ˇM^d_a | 引用 [HT] |
| Theorem 3.17 | 19 | crepant resolution π:Y→X/Γ ⇒ E^{st}(X/Γ)=E(Y) | 引用 [Ko2],[BaD] |
| Conjecture 3.20 | 20 | E(ˇM^d_DR)=E^{B̂^d}_{st}(M̂^e_DR)（TMS，De Rham 版） | 猜想（[HT]） |
| Theorem 3.22 | 20 | E(ˇM^d_DR)=E(ˇM^d_Dol)，twisted 版同 | 引用 [HT, Thm 6.2,6.3] |
| Conjecture 3.23 | 20 | 同一猜想的 Dolbeault 版 | 猜想（[HT]） |
| Theorem 3.24 | 20 | Conjecture 3.23（故 3.20）对 n=2,3 成立 | 引用 [HT] |
| Conjecture 3.27 | 21 | E_κ(ˇM^d)=E(ˇM^e_γ/Γ,L)(uv)^{F(γ)}，γ=w(κ)（细化到 Γ̂ 分量） | 猜想 |
| Conjecture 3.28 | 22 | κ=1 情形：E_1(ˇM^d)=E(ˇM^e/Γ)，等价 E(M̂^d)=E(M̂^e) | 猜想 |
| Theorem 3.32 | 23 | Γ 在 H^*(F_i) 上只在中间度 2g−2i−1 非平凡，维数 binom(2g−2,2g−2i−1)（系数见 errata E2） | 引用 [Hi1](7.13) |
| Theorem 4.3 | 25 | GL_n/SL_n/PGL_n 三情形 M_Dol≅M_DR≅M_B（非交换 Hodge） | 引用 [Si],[Co],[Do] |
| Conjecture 4.4 | 25 | Betti 版 TMS：E(ˇM^d_B)=E^{B̂^d}_{st}(M̂^e_B) | 猜想 |
| Theorem 4.7 | 25 | Galois 共轭给出保 MHS 的同构 ⇒ E_1(ˇM^d_B)=E(M̂^d_B)=E(M̂^e_B) | **本文证明** |
| Remark 4.8 | 25 | 更强的 M_Dol 版 ⇒ Conjecture 3.28 成立 | **本文** |
| Theorem 4.11 | 26 | polynomial count ⇒ E(X/C,q)=\|X(F_q)\| | 引用 [HV, App. by Katz] |
| Theorem 4.17 | 28 | n=2 时 Conjecture 4.5、4.4 成立 | **本文证明**（Morse + 算术两条路） |
| Conjecture 5.3 | 30 | P=W：P_k(M_Dol)≅W_{2k}(M_B) | 猜想 |
| Theorem 5.4 | 30 | G=GL_2,PGL_2,SL_2 时 P=W | 引用 [CHM] |
| Conjecture 5.9 | 31 | perverse TMS：PE(ˇM^d_Dol;x,y,q)=(xyq)^{dim}PE^{B̂^d}_{st}(M̂^e_Dol;x,y,1/(qxy)) | 猜想 |
| (5.17) | 34 | H^{r,s}_p(ˇM_a)_κ≅H^{r−F(γ),s−F(γ)}_{p−F(γ)}(ˇM_{a,γ}/Γ)，等于 [Ng, Thm 6.4.2] 的 SL_n 情形 | **本文给出对应**（细节另文） |

补充：p.29 的 curious Hard Lefschetz (5.2) 是猜想（n=2 已由 [HV, §5.3] 证明）；p.31 的 (5.14)/(5.15) 是 S-对偶影子的同构陈述，本文只在正则轨迹上可证。

## 4. 与库内已译文献的接口

| 篇 | 库内对象 | 接口 |
| --- | --- | --- |
| 01 | KW06《电磁对偶与几何朗兹》67 张卡（datasets/kw06） | KW 的 S-对偶是本篇全部猜想的物理来源（摘要 p.1）；本篇 (5.12) D^b(Coh(ˇM_DR))≃D^b(Fuk(M̂_DR)) 是 KW 镜像的数学形式。KW 的 t 参数 ↔ 本篇 ζ_n^d（d 决定中心元），故「t 的相位」与「degree d」是同一参数的两种写法 |
| 02 | 规范理论、分歧与几何朗兹（SY02-06） | 本篇 §3.1 的谱曲线分歧除子 Δ 即 02 的分歧概念；02 的 wild ramification 对应本篇 §5 的 A_red/非既约谱曲线（本篇未展开，只在 §5.4 边缘出现） |
| 06 | 镜像对称、Hitchin 方程与朗兹对偶（SY05-25） | 06 的 Hitchin 模空间 = 本篇 M_Dol/M_Hit；本篇 §3.2 的谱对应与 §3.3 的 Prym 纤维是 06 中 A/B 膜图像的显式几何。注意 06 对 n=2 局部模型 C^{2m}/±1 的处理与本篇 Remark 3.18 有张力（见 §6） |
| 11 | 量子力学路径积分（SY03-01） | 仅在 SYZ 与半经典极限层面相关：本篇 §1.1 的 SYZ 图景、§5.3 的 FM 变换可视为 11 的路径积分在半经典极限下的几何实现；无公式级接口 |
| 16 | 几何内窥与镜像对称（SY01-07） | 本篇 §5.4 的对称性 Γ:=ˇP_ell/ˇP^0_ell 与内窥的对称群同源；Ngô 稳定化公式 (5.17) 正是 16 的内窥函子性在 Hitchin 纤维化上的形式。16 的「内窥」术语沿用 |
| 23 | 四维规范场论中的纽结不变量（SY05-01） | KW 的 S-对偶来自 N=4 规范理论，本篇摘要即以此开头；23 的边界条件/纽结不变量对应本篇 d 的「t 参数」物理解释，属背景接口 |
| 28 | Hitchin 可积系统的量子化与 Hecke 特征层（datasets/bdh） | 本篇 §5.3 的 Hecke 特征层、D-模与 (5.12) 导出等价正是 28 的量子化图景；本篇只做上同调层面（不变量、E-多项式），28 做 D-模层面，二者互补：本篇的 TMS 是 28 的 Hecke 本征性的「de Rham 影子」 |
| 36 | 朗兹纲领与共形场论讲义（SY03-21） | 术语与总图景沿用 36：§1.2 的对偶群 ^L G、§5.4 的基本引理/内窥均在 36 的框架内；36 的「翻译器」视角对应本篇 §5.3 的 cohomological shadow |

## 5. 核对与勘误

### 外部来源

| 来源 | 定位 | 核对结论 |
| --- | --- | --- |
| arXiv:1102.1717 摘要页（abs） | 版本/摘要 | 41 pages，v1 2011-02-08、v2 2011-09-10，to appear in Handbook of Moduli；v2 摘要与 `txt/43/p001.txt` 一致；「small changes and clarifications」与本地 v1/v2 diff 相符（§3.5 起编号 +1、§3.2 记号 L→M、摘要措辞、拼写修正） |
| [HT] Hausel–Thaddeus, arXiv:math/0205236（Invent. Math. 153 (2003) 197–229） | §4 的 (4.1) 定义、Prop 8.2、Conj (5.1)、Thm (3.7)、(10.6) | 本篇 (3.15)/(3.19) 的 stringy 定义与 HT (4.1) 逐字一致（含 F(γ) 与 gerbe 版）；HT Prop 8.2 印作 (1/r)(r^{2g}−1)…，其证明句为 Summing over the r^{2g}−1 identical terms，支持 Theorem 3.32 的系数订正（errata E2）；HT Conj (5.1) 即本篇 Conjecture 3.20，HT (10.6) 即 Theorem 3.24 |
| Hitchin 1987, Proc. LMS（[Hi1]） | Theorem 3.32 的出处 (7.13) | **未取得全文**（付费墙）。故 Theorem 3.32 原始系数无法直接核对，E2 采用「[HT] 外部 + 本篇 p.28 内部」两条依据；引用 [Hi1](7.13) 的卡片在 provenance_note 中标明 |
| [HN] Harder–Narasimhan, Math. Ann. 212 (1974/75) | p.26 Remark 4.9 的 Theorem 3.3.2 | **未取得原文**。已确认 [HN] 指 Harder–Narasimhan（此前误以为 Hausel–Ngô/Thaddeus，属误判，已撤回，见 trace 第 5 条）；该编号是否准确存疑但无证据，不列勘误 |
| [Ve] Verbitsky, arXiv:math/9903175 | p.19 Remark 3.18 | **未取得原文**；「our orbifolds never have crepant resolutions」与本库 06 篇的 n=2 局部模型认识存在张力，记入 §6「不懂」，不判笔误 |

### 版本差异（v1 → v2，diff ratio 0.9463，289 处）

| 位置 | v1 | v2 | 性质 |
| --- | --- | --- | --- |
| 版本行 | 8 Feb 2011 | 10 Sep 2011 | 修版 |
| §1 开头 | Here we … | We …；删去重复的 the global topology of the Hitchin system | 措辞 |
| §3.2 (3.2) | E=π_{a*}(L(Δ)) | E=π_{a*}(L)，并插入 L=M(Δ) and | **记号改写**：核由 L 改名 M，数学等价（已在 D1 核算：deg π_*L=deg L−n(n−1)(g−1)，L=M(Δ) 的次数正是 d′） |
| §3.5 起 | Theorem 3.10、3.11、…；Conjecture 3.19/3.22/3.23 | 3.11、3.12、…；3.20/3.23/3.24 | **编号整体 +1**（v2 在 §3.5 插入 (3.10) 编号段）；卡片一律用 v2 |
| §4 | 4.2…4.15；无 Remark 4.2/4.9 | 4.3…4.17；新增 Remark 4.2（PGL_n 的 n 个分支）、Remark 4.9（[HN]） | 新增内容 + 编号 +1 |
| §5.1 | We have P = W and … | We have P = W, more precisely, … | 措辞精确化 |
| §5.3 | proposal says | conjecture implies | 措辞 |
| 拼写 | toplogical | topological | 拼写修正（说明作者会修小错，但下面 E1–E4 未被修） |
| 参考文献 | [GHS] in preparation；[HP] preprint | arXiv:1104.5558；去 preprint | 更新 |

### 勘误

共 7 条，明细见 `errata.tsv`（9 列固定表头）。判定的共同纪律：只有「两处独立依据」才判 high；纯排版判 medium/low；不改原文，只在卡片里注明。

- **E1（p.28, (4.14) 末行，high）**：末行缺整体负号。第三行 (2^{2g}−1)q^{2g−2}·(((q−1)^{2g−2}−(q+1)^{2g−2})/2) 展开为 −(2^{2g}−1)Σ_i binom(2g−2,2i−1)q^{2g−3+2i}（m=2g−2，奇数 j 项系数为负），指数集合与印刷末行相同，仅差符号；且 (4.15) 的 E_κ 括号恒负，Σ_{1≠κ}E_κ 必为负。影响卡 `ggl43/concept/character-variety-arithmetic`。
- **E2（p.23, Theorem 3.32，high）**：var 部分的系数印作 (2^g−1)，应为 (2^{2g}−1)。依据：[HT] Prop 8.2 的 r^{2g}−1 与「Summing over the r^{2g}−1 identical terms」；本篇 p.28 明写 Γ̂*「with (2^{2g}−1) elements」，而每个 κ 的中间度维数是 binom。影响卡 `ggl43/concept/morse-decomposition`（卡片 formulas 按订正写，并在 theorems.gap_note 说明）。
- **E3（p.31, Remark 5.10，high）**：`implies Conjecture 5.9` 应为 `Conjecture 3.23`——5.9 是该 Remark 所解释的猜想本身，自蕴含无意义；同段末句写 common generalization of Conjectures 3.20, 3.23 and 4.4。影响卡 `ggl43/concept/perverse-p-equals-w`。
- **E4（p.31, Remark 5.10，high）**：`if we assume Conjecture 5.4` 应为 `Conjecture 5.3`——5.4 是 Theorem 5.4（[CHM]，n=2 已证），P=W 的猜想编号是 5.3。影响卡同上。
- **E5（p.19, (3.15)，medium）**：`Est(X/Γ), u, v)` 的分号误印为右括号，应为 `Est(X/Γ; u, v)`（对比 p.18 Def 3.13 与 p.19 (3.19)）。影响卡 `ggl43/concept/stringy-serre-polynomial`。
- **E6（p.25, Theorem 4.7，low）**：`E1(ˇM^d_B/; u, v)` 多一斜杠，应为 `E1(ˇM^d_B; u, v)`。影响卡 `ggl43/concept/character-variety-arithmetic`。
- **E7（p.33, §5.4，medium）**：`containg` → `containing`（拼写）。不影响卡片。

**判过但不列为勘误的**：p13 与 p14 对同一特征多项式分别用 `a_1,…,a_n` 与 `a_{n−1},…,a_0` 编号（行文不一致，非错）；参考文献 [Gr]（Green / Gross）、[Se]（Seidel / Seshadri）各重号；p27 (4.13) 的求和集合与 |SL_n| 混用（无法排除另有约定，见 §6）；Remark 3.18 的「never」（见 §6）。

### XREF 五项动作回填

1. **主定理陈述与符号**：逐条核对 2.1/2.5/2.7/3.3/3.7/3.11/3.17/3.20/3.22/3.23/3.24/3.27/3.28/3.32/4.3/4.4/4.7/4.11/4.17/5.3/5.4/5.9/(5.17) 的陈述与编号；发现 3 处编号/系数问题（E2、E3、E4）。
2. **关键公式的系数、符号、指数**：(3.15)/(3.19) 与 [HT] (4.1) 一致（外部核对通过）；(4.14) 末行符号（E1）；Theorem 3.32 系数（E2）；(5.11) 的 (p̂−p)/2 平移与 (5.15) 的 −F(γ) 平移是两种不同修正，均非笔误（卡片 pitfalls 已说明）。
3. **命题编号与交叉引用**：Remark 5.10 两处（E3/E4）；v1→v2 编号整体 +1（已按 v2 写卡，v1 编号仅出现在 §5 版本差异表）。
4. **数值与维数一致性**：g_a=n²(g−1)+1=dim N；dim A=Σ(2i−1)(g−1)=n²(g−1)+1；dim A_0=(n²−1)(g−1)；纤维维数 g_a−1；n=2 时 F_i→S^{2g−2i−1}(C) 的覆盖次数 2^{2g}=|Γ|（由此反推 E2）。核算详见 `cards/derivations/spectral-cover-degree.json`。
5. **记号前后一致**：ˇM^d（De Rham/Dolbeault）与 M̂^e（Betti）的上标 d/e 在 §3/§4 之间是交叉使用的，必须逐句读；Γ 既指 Pic^0(C)[n] 也指 ˇP_ell/ˇP^0_ell（§5.4 明说「connects nicely」），卡片中用 Γ 与 Γ_a 区分。

## 6. 不懂

- **Remark 3.18**：「our orbifolds never have crepant resolutions」。n=2 时 ˇM 的 orbifold 点局部是 C^{2m}/±1，而 C^{2m}/±1 确有 crepant resolution（Hilbert 型），与「never」冲突。我猜作者是指「不存在与 Γ-作用及 B̂-twisted 版本 (3.19) 兼容的 crepant resolution」，但原文未说明；[Ve] 原文未取得，无法裁定。
- **(4.13) 的 SL_n 计数**：求和号写 Irr(GL_n(F_q)) 却用 |SL_n(F_q)|^{2g−2}，与 §4.2 正文「χ 在 SL_n 上分裂为两个不可约特征」的说明不一致。可能是排版漏改，也可能另有约定（Mereb 2010 的公式未取得）；不列入勘误。
- **Theorem 3.32 的 "var" 定义**：原文未定义 H^*_{var}(F_i) 是变差部分还是商；[Hi1](7.13) 未取得，只能由 |Γ̂*|=2^{2g}−1 与 (4.14) 反推系数（E2）。
- **F(γ) 与 µ_i 的相加**：µ_i 是整数 Morse 指标，F(γ)=Σw_i 取 [0,1) 中的半整数；二者在 (3.31) 与 (3.33) 中如何并置，原文未显式说明（我按「µ_i/2 与 F(γ) 都是 (uv) 的指数」理解，但未证）。
- **(5.17) 与 [Ng, Thm 6.4.2] 的等同**：只有一句「can be identified」，无逐项对照；Ngô 原文未取得。
- **Conjecture 3.28 的失效点**：Remark 3.30 自承 n=2,d=0,e=1 时不成立，但 (4.6)/Theorem 4.7 的 Galois 共轭论证对 d=0 似乎仍给同构；我未能调和「d 与 n 不互素」时具体哪一步失效。
- **p.26 [HN, Theorem 3.3.2]**：原文未取得，编号与内容未核。

## 7. 术语与译名

见 `terms.tsv`（26 条）。统一原则：Hitchin/Langlands/Prym/Higgs/Serre/Hodge 保留人名不译；gerbe、torsor、perverse、crepant 保留原文（首次出现给中文）；twist=扭化，eigenbrane=特征膜，Hecke eigensheaf=Hecke 特征层，ramification=分歧，endoscopy=内窥。

### 术语撞名处理（term_index）

初检 9 处撞名，逐条按「旧卡保留 canonical、本卡加限定」处理，未删卡：

- `hitchin-system`：题名改「Hitchin 系统（Hausel 综述）」，别名改英文 survey 版；hausel22 的 hitchin-system 保留总名。
- `spectral-curve`：题名「谱曲线（Hitchin 系统）」，别名去 `谱覆盖`（fw07 的 spectral-cover 保留）。
- `topological-mirror-symmetry`：题名「拓扑镜像对称（TMS 综述）」，别名 TMS (survey)。
- `character-variety-arithmetic`：别名 `character variety` → `character variety (arithmetic)`（bdh 的 loc-g-betti 保留）。
- `fundamental-lemma-ngo`：别名 `geometric stabilization` → `geometric stabilization in TMS`、`fundamental lemma` → `fundamental lemma (TMS link)`（ngo08/hav04 保留）。
- `langlands-gerbe`：别名 `gerbe of liftings` → `gerbe of liftings (Langlands)`（ggl31 保留）。
- `prym-norm-map`：别名 `norm map`/`Prym variety` 加 `(Prym)`/`(survey)`（hit06 保留）。
- `stringy-serre-polynomial`：别名 `Fermionic shift` → `fermionic shift (stringy)`（hausel22 保留）。
- `deriv/prym-duality`：别名 `dual abelian variety` → `dual abelian variety (Prym)`（hit06 保留）。

复跑 `term_index.py check` 后 0 处；再跑 lint/verify 仍绿。
