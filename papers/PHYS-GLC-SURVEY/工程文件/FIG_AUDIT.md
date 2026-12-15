# PHYS-GLC-SURVEY 图版目视审计（FIG_AUDIT）

- 审计日期：2026-12-15
- 审计范围：`papers/PHYS-GLC-SURVEY/assets/glp-01.jpg`–`glp-36.jpg`（共 36 张），逐张用 `read_image` 目视；关键小字处另用原图裁切放大核对。对照材料：`figure_map.tsv`、五章正文的 36 条 `![图 ...]` 图注及其前后解释、`chapters/07_appendix_lit_figs.md` 的 E.1/E.2、`EXTERNAL_SOURCES.md` §3.3、`SOURCES.md`。
- 审计边界：**只读**。本次没有改动任何章节、图版或映射文件；本文件是唯一新增产物。

## 0. 总体结论

1. **图号、文件、原讲义页码三者一致**：`figure_map.tsv` 的 36 行里，「原讲义页」= 文件名序号 = 正文图注所标页码（1–36）；未发现错页、错图、缺图。图 0-1 对应封面第 1 页；glp-02–glp-17 右上角可见手写页码 2–17，与文件名逐一相符；glp-18–glp-36 原图未印页码（glp-31 是排版幻灯片），但画面内容按 p18→p36 连续，且与 `figure_map.tsv`、E.2 的行序完全吻合。
2. **图 7-1（原第 19 页，glp-19）确实放在 §7**：位于 `chapters/04_physics_to_glc.md:185`，属 §7.4「范畴化几何 Langlands 与 Hecke 特征层」；图 6-1 与 6-2 之间按原讲义页序插入的是 §7 的图，这一点与 E.2 的说明一致。
3. **图 5-4 / 5-5 对应正确**：glp-25（原第 25 页）画 Homological mirror symmetry，位于 §5.3（`chapters/02_hitchin_mirror.md:338`）；glp-26（原第 26 页）画 Specialize to Hitchin moduli space，位于 §5.3（同文件 :352）。内容、页码、图号均相符。
4. **正文章节图注没有发现「张冠李戴」式的错配**：36 条 `![图 ...]` 图注的主题都对应各自图片，未发现一张图的图注在讲另一张图。真正的问题集中在 **附录 E.2 的 2 条内容说明**（图 4-5 加上了图上没有的 Betti/K；图 6-8 写上了图上没有、且正文自己明确说不要误读的「Dirac 弦」），以及若干条正文对图上小字的转写/符号细节。
5. 按「以章节图注 + 正文解释 + E.2 索引中最严重者计」：**OK 27 张，轻微措辞 7 张，错配 2 张，缺失 0 张**。2 张「错配」仅由附录 E.2 的索引说明造成，图本身的章节图注和主体解释是正确的。

## 1. 全局核对（页码、映射、位置）

- `figure_map.tsv` 36 行与正文 `![图 ...]` 引用一一对应；图片文件 36 个（01–36）全部存在；`assets/` 与 `datasets/encyclopedia/assets/` 各 39 个 glp JPG（含 37–39 留档），与 E.1 当前表述一致。
- E.2 的章节分布统计（Front 1、§1 1、§2 1、§3 2、§4 9、§5 5、§6 13、§7 4，合计 36）与 `figure_map.tsv` 的 chapter 列一致。
- 图 7-1 排在 E.2 图 6-1 与图 6-2 之间，是页码序而非正文章节序；正文把它放 §7.4，E.2 已明确说明这一点，核对无误。
- 图 5-4、5-5 排在原讲义第 25、26 页（glp-25/26），正文归 §5.3，位于 §6 图版之后；E.2 已说明，核对无误。
- 图 6-1（glp-18）原页无印刷页码，位于 §6.1.1；图 6-2（glp-20）紧随图 7-1 之后，正文位置 `chapters/03_branes.md:25`，按原讲义页序 20，无误。
- **异常但不算错配的观察**：glp-31 是与其他手绘页不同的**排版幻灯片**（顶部蓝色栏 "Eigenbrane"），无手写页码；其内容、位置（Line operators as functors → Eigenbrane → Electric e.brane）与 page 31 的映射一致，应是原讲义中插入的一页幻灯片。

## 2. 36 张总表

| 图号 | glp 文件 | 原讲义页 | 正文位置（文件:行/节） | 图上实际主题（1 句） | 状态 | 问题摘要 |
|---|---|---:|---|---|---|---|
| 图 0-1 | glp-01.jpg | 1 | `chapters/00_front.md:88` / 封面节 | 手绘封面标题 "Higgs bundles, Mirror symmetry, Geometric Langlands"，粉色/蓝色云状装饰。 | OK | 无（图注标题多一个 "and"，不影响）。 |
| 图 1-1 | glp-02.jpg | 2 | `chapters/01_start_duality.md:25` / §1.2 | "Geometric Langlands Conjecture"：Arithmetic（Gal(F̄/F)→^LG）与 Automorphic（L²(Γ\G/K)）、Rosetta Stone、flat ^LG-bundles ↔ D-modules on Bun_G，上箭头 Hecke e.fns、下箭头 Hecke Eigensheaf，Weil Uniformization。 | OK | 图注对上下两条 Hecke 箭头的说明已与图一致。 |
| 图 2-1 | glp-03.jpg | 3 | `chapters/01_start_duality.md:142` / §2.3 | "S-Duality"：principal G-bundle、Yang–Mills 作用量、N=4 超对称与 Twist、`(G,τ)↔(^LG,1/τ)`，图上写 "Montonen–Olive duality"、问 why ^LG、第一步 dim 4→2。 | 轻微措辞 | 图注写「GNO/Langlands 对偶」，图上写的是 Montonen–Olive duality；GNO 二字不在图上（正文 :144 反而正确写 Montonen–Olive）。建议图注改为「Montonen–Olive（S-）对偶与 Langlands 对偶群」。 |
| 图 3-1 | glp-04.jpg | 4 | `chapters/01_start_duality.md:261` / §3.3 | "Compaction" M=Σ×C：σ:Σ×C→T*A(Σ×C)，约化到 T*A(C)，High/Low energy dimensions，Low energy approximation ⇒ Dimensional reduction。 | OK | 无。 |
| 图 3-2 | glp-05.jpg | 5 | `chapters/01_start_duality.md:271` / §3.3 | "Compaction"续：平方和作用量、Vol(C)→0 ⇒ S_C→∞，路径积分局域到 S_C(A,φ)=0（classical vacua），QFT topological ⇒ exact；右侧画挂在 Σ 上的小环面。 | 轻微措辞 | 图上**没有出现 Hitchin 方程**（方程在下一张 glp-06），本页只是 S_C=0 局域化；图注与 E.2:178 的「Hitchin 方程」属于下一图的内容或正文的引申。建议改为「紧化平方和作用量与 S_C=0 局域化」。 |
| 图 4-1 | glp-06.jpg | 6 | `chapters/02_hitchin_mirror.md:31` / §4.1 | 红底 Hitchin 方程 F_A−φ∧φ=0、Dφ=D*φ=0；Σ 箭头指向 "Hitchin Modulii Space"，下方 C（亏格 2 曲线）。 | OK | 无。 |
| 图 4-2 | glp-07.jpg | 7 | `chapters/02_hitchin_mirror.md:103` / §4.3 | "HyperKähler"：T*A ⇄ (A,φ) ↔ d₀+A+iφ；Ω_I、Ω_J（Atiyah–Bott）；四元数 IJ=−JI、球面 I,J,K；CP¹ of complex structures；实辛形式 ω_I,ω_J,ω_K。 | OK | 无。 |
| 图 4-3 | glp-08.jpg | 8 | `chapters/02_hitchin_mirror.md:107` / §4.3 | 辛形式 ω、哈密顿量、moment map μ:M→g*、辛商 M//G=μ⁻¹(0)/G；右侧 H 与 dH=ω(X_H,·)、μ⁻¹(0)/G 示意。 | OK | 无。 |
| 图 4-4 | glp-09.jpg | 9 | `chapters/02_hitchin_mirror.md:116` / §4.3 | "HyperKähler Quotient"：规范变换群 G、μ_I=F_A−φ∧φ、μ_J=D_Aφ、μ_K=D_A*φ；T*A///G=三零点交/G；分步约化 J（flat G_C-bundles）与 I（Higgs bundles）；P→C。 | 轻微措辞 | 图上是 T*A、P→C，**没有 T*Bun_G**；E.2:182 写「超凯勒商与 T*Bun_G 的示意」不对（章节图注 :116 与正文 :118 正确）。建议 E.2 改为「超凯勒商与 T*A、P→C 示意」。 |
| 图 4-5 | glp-10.jpg | 10 | `chapters/02_hitchin_mirror.md:132` / §4.4 | "Nonabelian Hodge Correspondence"：De-Rham（flat G_C-connections, Loc_{G_C}, J）与 Dolbeault（Higgs bundles, T*Bun_G, I），same real structure / different complex structure；底部 Serre duality 与 T*Bun_G。 | **错配（仅 E.2）** | 章节图注和正文正确；**E.2:183 写「de Rham / Dolbeault / Betti 与 J,I,K 复结构」，图上只有 De-Rham 与 Dolbeault、只有 J 与 I，没有 Betti，也没有 K**（K 在 glp-07/09/13 才有）。建议 E.2 改为「de Rham / Dolbeault 与 J、I 复结构」。 |
| 图 4-6 | glp-11.jpg | 11 | `chapters/02_hitchin_mirror.md:140` / §4.4 | "Stability"：Flat stable⇔irreducible holonomy；Higgs 斜率判据（图上右端分母笔误写成 rank(L)）；"Irreducible Flat bundles" 与 "Semistable Higgs bundles" 光滑流形 diffeomorphic；dim@x=... 与 stabilizer cut out。 | 轻微措辞 | ① 图注的「φ-不变子丛」是正确补充，但图上只写 "hol. subbundle"；② E.2:184 写「flat/Higgs 丛的稳定与半稳定」，图上 flat 侧只写 stable，没有 flat 半稳定。正文 :156 已专门指出图上 rank(L) 笔误，处理正确。 |
| 图 4-7 | glp-12.jpg | 12 | `chapters/02_hitchin_mirror.md:199` / §4.5 | "Spectral curve"：G=GL(n)，det(φ(x)−λ)=0，λⁿ+Tr(φ)λ^{n−1}+…+det(φ)=0，C̃⊂Kⁿ 为 C 的 n 重覆盖，Jac(C̃)，φ(x)∈ad(E) 特征值图。 | 轻微措辞 | 图注写「一般纤维由其 Jacobian/Prym 描述」，图上只出现 **Jac(C̃)**（GL(n)）；Prym 是正文 :195 对 SU(n) 的推广，不在图上。建议图注注明「GL(n) 为 Jacobian；SU(n) 为 Prym」。 |
| 图 4-8 | glp-13.jpg | 13 | `chapters/02_hitchin_mirror.md:203` / §4.5 | "Hitchin Fibration"：singular fiber、fibers Abelian (Prym)/Lagrangian/half-dimension，discriminant locus（det(φ−λ) 有重根），completely integrable (Beilinson & Drinfeld '04)，geometric quantization ⇒ Hecke operators，底 C[g]^G / ⊕H⁰(C,K^{d_i})。 | OK | 无。 |
| 图 4-9 | glp-14.jpg | 14 | `chapters/02_hitchin_mirror.md:220` / §4.5 | "Langlands dual hitchin moduli"：B₂/C₂ 根与余根互换，Chevalley 等式 C[g]^G≅C[h]^W↔C[h*]^W≅C[^Lg]^{^LG}，公共底上纤维 m_a 与 ^Lm_a。 | OK | 图注的「一般纤维互为对偶」由标题与页序支撑，严格说是下一页（图 5-1）的内容，可接受。 |
| 图 5-1 | glp-15.jpg | 15 | `chapters/02_hitchin_mirror.md:304` / §5.2 | "T-Duality"：fibers m_a 与 ^Lm_a are dual abelian varieties；m_a 参数化 ^Lm_a 上 line bundles；G=GL(n) 时 m_a=^Lm_a=Jac(C̃_a) 自对偶；Cⁿ/Λ 与对偶；h↔h*；T-duality target space。 | OK | 重点核对通过：图注与图上文字逐项相符。 |
| 图 5-2 | glp-16.jpg | 16 | `chapters/02_hitchin_mirror.md:310` / §5.2 | "SYZ Mirror Symmetry"：mirror symmetry σ:Σ→X≈σ:Σ→X̂；S-duality σ:Σ→M_H≈σ:Σ→^LM_H；"Mirror symmetry is T-Duality"；B_reg⊂B dense 上特殊拉格朗日环面纤维化、对偶纤维、SYZ '96 猜想。 | OK | 重点核对通过；「Hitchin 底空间」「超凯勒意义」是正文解释（W08），不是图上文字，但图意一致。 |
| 图 5-3 | glp-17.jpg | 17 | `chapters/02_hitchin_mirror.md:314` / §5.2 | "S-duality → Hitchin's eq. → Nonabelian Hodge theory → T-duality → Mirror Symmetry → categories...?"，中间镜子写 ^L，右上 "To Be Continued"。 | OK | 重点核对通过；「范畴的延续」对应 categories...? 与 To Be Continued。 |
| 图 5-4 | glp-25.jpg | 25 | `chapters/02_hitchin_mirror.md:338` / §5.3 | "Homological mirror symmetry"：D^b(X)（B-branes on X）↔ D Fuk(X̂)（A-branes on X̂），SYZ；0-brane/skyscraper sheaf O ↔ 绕纤维 π̂⁻¹(•) 的 n-brane（flat U(1)/deg 0 hol line bundle）；Jac⁰(π̂⁻¹(•)) 模空间。 | OK | 重点核对通过；图注的「0-膜对应…A-膜」对应图上 0-brane type B 与 n-brane type A。 |
| 图 5-5 | glp-26.jpg | 26 | `chapters/02_hitchin_mirror.md:352` / §5.3 | "Specialize to Hitchin moduli space"：B-branes on m^Flat_{^LG} ↔ A-branes on m^Higgs_{G}（mirror symmetry）；O-modules on Loc_{^LG} ↔ D-modules on Bun_G（Geometric Langlands）；竖向 "???"；两个 dense 包含。 | OK | 重点核对通过；「??? 是 c.c. 膜给出的缺失环节」是正文 :354 的解释，图本身只画 ???。 |
| 图 6-1 | glp-18.jpg | 18 | `chapters/03_branes.md:21` / §6.1 | "Insane in D-BRANE" 双关标题，云中戴眼镜的 D-brane 形象。 | OK | 无。 |
| 图 6-2 | glp-20.jpg | 20 | `chapters/03_branes.md:25` / §6.1.1 | "TQFT"：配分函数/态空间、boundary condition for boundary conditions O_{B,B'}、category of B.C.s、Extended TQFT（n, n−1, n−2, n−3）。 | OK | 无。 |
| 图 6-3 | glp-21.jpg | 21 | `chapters/03_branes.md:29` / §6.1.1 | "D-branes"：2D CFT σ-model、边界条件 B⊂X 带 vector bundle (sheaf) "Chan–Paton"、Preserve conformal invariance ⇒ D-brane、超对称/BRST、Q-cohomology、Derived categories、open strings。 | OK | 「开弦谱」是概括说法；图上有 open strings 与 BRST 上同调，无独立谱公式，可接受。 |
| 图 6-4 | glp-22.jpg | 22 | `chapters/03_branes.md:33` / §6.1.1 | "Open Strings"：Hom(B,B')=H_{B,B'} 为开弦 Hilbert 空间；morphism in B category = string between B & B'；integrate out；边界切割图。 | OK | 无。 |
| 图 6-5 | glp-23.jpg | 23 | `chapters/03_branes.md:49` / §6.1.2 | "B-Branes"：σ:Σ→X (Calabi–Yau)，B-twist Q→∂̄_X，全纯子流形+全纯向量丛，相干 sheaf 的 Abel 化，B-Branes∈D^b(X)。 | OK | 无。 |
| 图 6-6 | glp-24.jpg | 24 | `chapters/03_branes.md:53` / §6.1.2 | "A-Branes (Y,∇)"：Y coisotropic（ω|Y⊥=0），dimY≥½dimX；Lagrangian 是 familiar case，∇ flat；Floer 复形；Fukaya category；D(Fuk(X)) 含 coisotropic branes。 | OK | 图注只点出 Lagrange 情形，图以 coisotropic 起头；正文 :68 已补足，不构成错配。 |
| 图 6-7 | glp-27.jpg | 27 | `chapters/03_branes.md:92` / §6.2.1 | "Wilson operator"：Tr_R P exp(−∮A) 标 "NOT BRST invariant!!"；A_c=A+iφ；W_R(l)=Tr_R P exp(−∮A_c)；Hitchin equations ⇒ A_c flat ⇒ invariant；环面上沿 l 的 parallel transport。 | OK | 重点核对通过。 |
| 图 6-8 | glp-28.jpg | 28 | `chapters/03_branes.md:106` / §6.2.2 | "'t Hooft operator"：U(1) monopole along l；cut out l/twist bundle on slice、c₁=磁荷；F_A pole@l；∫_A T e^{S(A)}=∫_{A_sing@l} e^{S(A)}（disorder）；General G：holo G-bundle on CP¹ ⇔ ρ:U(1)→G；磁荷=ρ 的共轭类；Dirac monopole/monopole worldline。 | **错配（仅 E.2）** | 章节图注正确且未提 Dirac 弦；**E.2:201 写「磁单极、Dirac 弦与磁荷」，图上没有 Dirac 弦，只有 Dirac monopole 与 monopole worldline**，正文 :100 还专门说不要把 worldline 误读成弦。另：正文 :108 转写的积分式漏掉了算子插入 T。 |
| 图 6-9 | glp-29.jpg | 29 | `chapters/03_branes.md:112` / §6.2.2 | "S-Duality on line operators"：'t Hooft（magnetic charges）↔ Wilson（electric charges）；磁荷列表 {U(1)→G}/~、{U(1)→T}/W、{u→t}/W、Λ_cw(G)/W、Λ_w(^LG)/W、{irreps of ^LG}；Wilson 侧 {irreps of G}；inserts magnetic/electric particle。 | 轻微措辞 | 图注正确；**正文 :114 把图上四行 "/W"（Weyl 商）转写成 "/~"**（只有第一行 {U(1)→G}/~ 是 /~）。这是数学上不同的商，建议逐行改为 /W。 |
| 图 6-10 | glp-30.jpg | 30 | `chapters/03_branes.md:124` / §6.2.3 | "Line operators as functors"：modify B.C.s L̂:B→B'；functional、associative、commutative；L shadow of 4D line operator；Σ 边界上的线算子与 B。 | OK | 无。 |
| 图 6-11 | glp-31.jpg | 31 | `chapters/03_branes.md:152` / §6.3.1 | 排版幻灯片 "Eigenbrane"：L̂B=B⊗V；Hom(B̃,B⊗V)=Hom(B̃,B)⊗V；B⊗Cⁿ=n copies；⊗ acts solely on chan-paton sheaf；W_R(l)B=B⊗V ↔ T_{^LR}(l)B̃=B̃⊗V；line ops commute ⇒ simultaneous eigenbranes。 | OK | 重点核对通过；图注的 XB 对应正文记号，图上写 L̂B；图写 sheaf，图注写「丛」，可忽略。 |
| 图 6-12 | glp-32.jpg | 32 | `chapters/03_branes.md:172` / §6.3.2 | "Electric e.brane"：W^p_{^LR} from l⊂Σ×C, p∈C；W^p_{^LR}(•,W)=(•,E_p(^LR)⊗W)；0-brane are e.branes；eigenvalues E(^LR)→C；云标 m^Flat_{^LG}。 | 轻微措辞 | 图注写「M_H(^LG) 上的零维膜…E_q(^LR)」，图上云标的是 **m^Flat_{^LG}**，公式用 **E_p、W^p**（p∈C）；正文 :174 已说明图上 m^Flat 的含义。建议图注改为「M_H(^LG)（J 侧即 m^Flat_{^LG}）…E_p(^LR)」以免与 Higgs 侧混淆。 |
| 图 6-13 | glp-33.jpg | 33 | `chapters/03_branes.md:186` / §6.3.3 | "Magnetic eigenbranes"：Hecke eigensheaf D-module F on Bun_G；H_{^LR,p}(F)≃E_p(^LR)⊗F；Hecke functor、'T Hooft operator!!；magnetic eigenbrane ↔ Hecke eigensheaf；but 't Hooft acts on A-branes…；Q: A-Brane→D module?。 | OK | 重点核对通过。 |
| 图 7-1 | glp-19.jpg | 19 | `chapters/04_physics_to_glc.md:185` / §7.4 | "Categorical Geometric Langlands"：Arithmetic 侧 flat ^LG-bundle→skyscraper sheaf O_E→Loc_{^LG} 上 O-模的导出范畴；Automorphic 侧 Hecke eigensheaf→D-module→Bun_G 上 D-模的导出范畴；双向 equivalence（Daydream）；谱分解 Hecke e.sheaves F_E。 | OK | 重点核对通过；确实位于 §7.4 而非 §6。 |
| 图 7-2 | glp-34.jpg | 34 | `chapters/04_physics_to_glc.md:86` / §7.2 | "Canonical coisotropic brane"：Hom(B,B̃) 是 Hom(B̃,B̃)-模；B_cc support Y=X，U(1) 曲率满足 (ω⁻¹F)²=−1，ω−iF 全纯辛形式；ω_K−iω_J=Ω_I=∫_C δA∧δφ；取商并限制到 T*Bun_G^stable；What is Hom(B_cc,B_cc)?。 | OK | 重点核对通过；图上未出现 (Im τ) 因子，正文 :88 已说明是 τ=i 的简化。 |
| 图 7-3 | glp-35.jpg | 35 | `chapters/04_physics_to_glc.md:143` / §7.3 | "Hom(B_cc,B_cc)"：A-model action 给出 T*Bun_G^stable 上粒子经典作用量、Liouville 1-form；路径积分→deformation quantization→differential operators；Hom(B_cc,B_cc) 为 K_X^{1/2} 上微分算子层；⇒ Hom(B,B_cc) 为 D-模层；electric eigenbrane ↔ Hecke eigensheaf。 | OK | 重点核对通过；图注说的 D-模实际来自 Hom(B,B_cc)，正文 :145 已解释。 |
| 图 7-4 | glp-36.jpg | 36 | `chapters/04_physics_to_glc.md:233` / §7.5 | 总结图：flat ^LG bundle 与 C；Geometric Langlands；Hecke eigensheaf/D-module on Bun_G；Electric e.brane —S-duality→ Magnetic e.brane；Hitchin moduli space 中 m^Flat_{^LG}（B-model）—SYZ→ m^Higgs_G（A-model）；Hom(•,B_cc)。 | OK | 重点核对通过。 |

## 3. 发现的具体问题（按严重程度）

> 记法：`文件:行` 为当前工作树行号；行号可能因后续合稿编辑而轻微移动，节名/引文用于定位。

### 3.1 错配（2 条；均在附录 E.2 索引说明，章节图注正确）

**I-1. 图 4-5（glp-10，原第 10 页）——E.2 声称了图上没有的 Betti 与 K**
- 位置：`chapters/07_appendix_lit_figs.md:183`（E.2 表「图 4-5」行）。
- 原文：「非阿贝尔 Hodge 对应：de Rham / Dolbeault / Betti 与 $J,I,K$ 复结构」。
- 图上实际：标题 "Nonabelian Hodge Correspondence"；左侧 "De-Rham"（flat G_C-connections, Loc_{G_C}）标 **J**，右侧 "Dolbeault"（Higgs bundles）标 **I**；中间 "Same real structure different complex structure"。**没有 Betti，也没有 K**（K=IJ 在 glp-07 的超凯勒球面上出现）。
- 影响：E.2 是图版索引的一部分，读者按索引查图会以为此页讲了 Betti 版本和 K 复结构。
- 建议：把该格改为「非阿贝尔 Hodge 对应：de Rham / Dolbeault 与 $J$、$I$ 复结构」；若要提 Betti，应移到正文对现代版本的讨论，而不是作为此图内容。
- 备注：章节图注 `chapters/02_hitchin_mirror.md:132` 与正文 :134 对此图描述正确，不需要改图注。

**I-2. 图 6-8（glp-28，原第 28 页）——E.2 声称「Dirac 弦」，与图及正文自述冲突**
- 位置：`chapters/07_appendix_lit_figs.md:201`（E.2 表「图 6-8」行）。
- 原文：「't Hooft 线算子：磁单极、Dirac 弦与磁荷」。
- 图上实际：标题 "'T Hooft operator"；文字 U(1) monopole along l、cut out l、twist bundle on slice、c₁=magnetic charge、F_A has pole @ l；右侧画的是 "Dirac monopole / monopole worldline"；一般 G 写 holo G-bundle on CP¹、ρ:U(1)→G、magnetic charge=ρ:U(1)→G/conj。**没有 Dirac 弦**。
- 正文自身：`chapters/03_branes.md:100` 专门说明 Dirac 弦只是坐标选择、不是物理对象，并明确「不要把图 6-8 中的 monopole worldline 误读成…弦」。
- 建议：E.2 该格改为「't Hooft 线算子：Dirac 单极子/单极世界线与磁荷（一般 G 的磁荷 ρ:U(1)→G）」。

### 3.2 轻微措辞 / 转写不精确（7 条）

**M-1. 图 2-1（glp-03）图注把「Montonen–Olive」写成「GNO/Langlands」**
- `chapters/01_start_duality.md:142`：「S-对偶：4d N=4 的 GNO/Langlands 对偶与 (τ,G)↔(τ',^LG)」。
- 图上：`(G,τ) ↔ (^LG,1/τ)` 正下方写 **"Montonen–Olive duality"**；"Q: why ^LG? derive Langlands correspondence from S-Duality? first step: dim 4→2"；没有写 GNO。
- 建议：改为「S-对偶（Montonen–Olive）：…与 Langlands 对偶群 ^LG」；GNO 与 Montonen–Olive 的区分本书 §1.3/§1.4 已强调，图注不应混用。正文 :144 写「Montonen–Olive 对偶」是对的。

**M-2. 图 3-2（glp-05）图注/E.2 的「Hitchin 方程」在下一张图**
- `chapters/01_start_duality.md:271` 图注「紧化与 Hitchin 方程 / 超对称局域化示意」；`chapters/07_appendix_lit_figs.md:178`「紧化后的 Hitchin 方程与超对称局域化示意」。
- 图上：只有 S(A,φ)=∫||F||²+||D*φ||²+topological、Vol(C)→0 ⇒ S_C→∞、localizes to S_C(A,φ)=0、classical vacua、QFT topological⇒exact。Hitchin 方程 F_A−φ∧φ=0、Dφ=D*φ=0 出现在 glp-06（图 4-1）。
- 建议：图注/E.2 改为「紧化平方和作用量的局域化（S_C=0）示意」；正文 :273 的「S_C=0 的经典真空 = Hitchin 方程的解」可保留为解释。

**M-3. 图 4-4（glp-09）E.2 写成 T*Bun_G**
- `chapters/07_appendix_lit_figs.md:182`：「超凯勒商与 $T^*\operatorname{Bun}_G$ 的示意」。
- 图上：P→C、T*A（A 为 P 上联络空间）、T*A///G；没有 Bun_G。
- 建议：改为「超凯勒商与 $T^*\mathcal A$（$P\to C$）示意」；正文 :118 已正确说 T*A。

**M-4. 图 4-6（glp-11）图注/E.2 的稳定性用词**
- `chapters/02_hitchin_mirror.md:140` 图注「Higgs 侧用 φ-不变子丛的斜率判据」；图上只写 "L<E hol. subbundle" 与 "Slope stability!"，没有 φ-invariant。
- `chapters/07_appendix_lit_figs.md:184`「稳定性（flat/Higgs 丛的稳定与半稳定）」；图上 flat 侧只有 "stable ⇔ irreducible holonomy"，没有 flat 半稳定；Higgs 侧有 Semistable。
- 建议：图注可加「（图上简写为 hol. subbundle，精确的 Higgs 版本要求 φ-不变）」；E.2 改为「flat 稳定（不可约和乐）与 Higgs 半稳定/斜率判据」。正文 :156 已正确指出图上 rank(L) 分母笔误，保留。

**M-5. 图 4-7（glp-12）图注加上了图上没有的 Prym**
- `chapters/02_hitchin_mirror.md:199`：「一般纤维由其 Jacobian/Prym 描述」。
- 图上：只标 **Jac(C̃)**，并以 G=GL(n) 为例；Prym 未出现（Prym 出现在 glp-13 的纤维说明与正文对 SU(n) 的解释）。
- 建议：图注改为「GL(n) 情形一般纤维为谱曲线 Jacobian（SU(n) 等为 Prym，见正文）」，或在图注后注明「图中只画 Jac(C̃)」。

**M-6. 图 6-9（glp-29）正文把四行「/W」转写成「/~」**
- `chapters/03_branes.md:114`：「磁荷集合 $\{U(1)\to G\}/\sim$、$\{U(1)\to T\}/\sim$、$\{U(1)\to\mathfrak t\}/\sim$、$\Lambda_{cw}(G)/\sim$、$\Lambda_w({}^L G)/\sim$」。
- 图上：第一行 `{U(1)→G}/~`；以下四行均写 **`/W`**（W 为 Weyl 群）：
  `{U(1)→T}/W`、`{u→t}/W`、`Λ_cw(G)/W`、`Λ_w(^LG)/W`。
- 影响：`/W`（Weyl 商）与 `/∼`（同构/共轭类）不是同一件事；这是对图上文字的直接误读。
- 建议：按图逐行改为 `{U(1)→G}/~、{U(1)→T}/W、{u→t}/W、Λ_cw(G)/W、Λ_w(^LG)/W`。图注 :112 本身正确，不需要改。

**M-7. 图 6-12（glp-32）图注的 M_H、E_q 与图上 m^Flat、E_p 不一致**
- `chapters/03_branes.md:172`：「电本征膜：$\mathcal M_H({}^L G)$ 上的零维膜，Wilson 线把 Chan–Paton sheaf 张量上 $E_q({}^L R)$」。
- 图上：黑云标 **m^Flat_{^LG}**；Wilson 线公式为 `W^p_{^LR}(•,W)=(•,E_p(^LR)⊗W)`，p∈C（不是 E_q）；左侧还写 "0-brane are e.branes"、"V.B. of eigenvalues E(^LR)→C"。
- 说明：正文 :174 已解释「图中零维膜旁的 m^Flat_{^LG} 表示 ^LG 的平坦丛的点/局部系统」，所以正文知道图上是 flat；但图注仍写 M_H(^LG)（若按本书约定指 Higgs 侧，会和图上 flat 标签看起来不一致）。
- 建议：图注改为「$\mathcal M_H({}^L G)$（复结构 $J$ 侧，即图上 $m^{\mathrm{Flat}}_{{}^LG}$）上的零维膜，Wilson 线把 Chan–Paton sheaf 张量上 $E_p({}^L R)$」。

**附带说明（不计入 7 条，但建议顺手修）**
- `chapters/03_branes.md:108`（图 6-8 正文）：转写图上公式为 `$\int_{\mathcal A}e^{S(A)}=\int_{\mathcal A_{\text{sing at }\ell}}e^{S(A)}$`，**漏掉了左端的算子插入 $T$**；图上写的是 `∫_A T e^{S(A)} = ∫_{A_sing @ l} e^{S(A)}`。建议在左端补 `T`（这是 't Hooft 算符插入，不只是对全部场积分）。
- `chapters/02_hitchin_mirror.md:308`（图 5-2 正文）：写图右上问「$\hat M={}^LM$？」；图上实为小写 `m̂ = ^L m?`。属记号大小写，不影响图意。
- `chapters/03_branes.md:152`（图 6-11 图注）：「V 的维数」图上没有直接写 dimension 一词，而是 `B⊗C^n = n copies of B`；可接受，但若要求逐字对应可补「图上以 B⊗Cⁿ 说明维数 n」。
- `chapters/04_physics_to_glc.md:143`（图 7-3 图注）：「Hom(B_cc,B_cc) 的开弦代数与 D-模」——图上 Hom(B_cc,B_cc) 给的是 $K^{1/2}$ 上的微分算子层，D-模来自 Hom(B,B_cc)；正文 :145 已解释，图注可保持，但严格说可改为「…开弦代数与 Hom(B,B_cc) 的 D-模」。

## 4. 统计与最严重 5 项

- 状态统计（36 张）：**OK 27；轻微措辞 7（图 2-1、3-2、4-4、4-6、4-7、6-9、6-12）；错配 2（图 4-5、6-8，均由 E.2 索引说明造成）；缺失 0。**
- 章节图注（36 条 `![图 ...]`）本身：**主题与图一一对应，0 条错配**；至少 3 条图注用词/记号与图上文字有轻微偏差（2-1 的 GNO、3-2 的 Hitchin 方程、6-12 的 M_H/E_q）；4-6 的「φ-不变」、4-7 的「Prym」属正确补充而非虚称。把正文解释与 E.2 一并计入才得到上表的 7/2。
- 最严重 5 项（按读者误导风险排序）：
  1. **图 4-5 / E.2:183**：把图上没有的「Betti」与「K」写成该图内容（图只有 de Rham/Dolbeault 与 I/J）。
  2. **图 6-8 / E.2:201**：写成「Dirac 弦」，图上只有 Dirac monopole / monopole worldline，且正文 :100 明确说弦不是物理对象、不要误读。
  3. **图 6-9 / 正文 :114**：把图上四行 `/W`（Weyl 商）全部转写成 `/∼`；数学含义不同（Weyl 商 vs 共轭类）。
  4. **图 6-8 / 正文 :108**：'t Hooft 算符路径积分公式漏掉左端的算子插入 `T`，把「插入 T 的奇异场积分」写成「全部场积分 = 奇异场积分」。
  5. **图 6-12 / 图注 :172**：图注写 `M_H(^LG)` 与 `E_q`，图上为 `m^Flat_{^LG}` 与 `E_p`（p∈C）；虽然正文 :174 已解释，图注本身仍易与 Higgs 侧混淆。

## 5. 对重点清单的逐项结论

- 图 5-1（glp-15，p15）T-对偶与对偶 Abel 簇：图注、正文、E.2 均与图相符。**OK**
- 图 5-2（glp-16，p16）SYZ/特殊拉格朗日纤维：图注相符；「Hitchin 底空间」「超凯勒意义」是解释性补充，不是图上文字，但不构成虚称。**OK**
- 图 5-3（glp-17，p17）S-对偶路线链：图注与图上链条逐项相符（含 categories...? 与 To Be Continued）。**OK**
- 图 6-7（glp-27，p27）Wilson 线：图注、正文均与图相符（普通和乐 Not BRST invariant、复联络 A+iφ 才 invariant）。**OK**
- 图 6-8（glp-28，p28）'t Hooft 线：章节图注正确；**E.2 的 Dirac 弦错误**，正文积分式漏 T。**错配（E.2）**
- 图 6-9（glp-29，p29）线算子 S-对偶：图注正确；**正文 :114 的 /W→/~ 转写错误**。**轻微**
- 图 6-11（glp-31，p31）本征膜定义：图注与图相符（XB 为正文记号，图写 L̂B）；注：本页是排版幻灯片而非手绘页。**OK**
- 图 6-12（glp-32，p32）电本征膜：图注用 M_H/E_q，图用 m^Flat/E_p。**轻微**
- 图 6-13（glp-33，p33）磁本征膜：图注与图相符（Hecke 特征层、Hecke 函数、't Hooft、Q: A-Brane→D module?）。**OK**
- 图 7-1（glp-19，p19）范畴化几何 Langlands：图注、E.2 与图相符；确认位于 §7.4。**OK**
- 图 7-2（glp-34，p34）c.c. 膜：图注与图相符。**OK**
- 图 7-3（glp-35，p35）开弦代数/D-模：图注与图主体相符；D-模由 Hom(B,B_cc) 给出，正文已说明。**OK**
- 图 7-4（glp-36，p36）三角总结：图注与图相符。**OK**

## 6. 说明

- 本报告以「章节图注 / 正文解释 / E.2 索引」三者中最严重的偏差记状态；如果只看章节图注，则没有 2 条「错配」，只有 2 条轻微（图 2-1 的 GNO 用词、图 6-12 的 M_H/E_q 记号）。
- 没有改动任何图、章节、`figure_map.tsv` 或 `chapters/07_appendix_lit_figs.md`；建议的改法仅供 lead/合稿人决定。
- 目视范围覆盖 36 张；其中 glp-19–glp-36 无印刷页码，页码归属依据 `figure_map.tsv`、E.2 页码表和画面内容连续关系确认；如有原始 39 页 PDF，可再用 PDF 页序做一次机械复核。
