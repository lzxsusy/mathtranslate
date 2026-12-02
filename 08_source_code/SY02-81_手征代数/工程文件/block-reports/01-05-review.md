# 块 01-05 校订报告

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 源文：`bd_src/chunks_v2/01-05.txt`（407 行；PDF p.43–p.48 / 印刷页 p.41–p.46）
- 校订对象：`源码/chapters/01-05.tex`（83 行，22645 字节，CJK 汉字 2936）
- 页面图：`bd_src/pages/p043.png … p048.png`（逐页 `read_image`，关键公式再放大 6–9 倍核对字形）
- 体例/术语依据：`工程文件/STYLE_GUIDE.md`、`工程文件/术语表.tsv`

## 一、结论

| 级别 | 数量 | 说明 |
|---|---|---|
| **P1**（公式错、数学内容、编号、术语） | **修 4 处**（3 行） | ① `Hom_{\mathcal M^!}`→`Hom_{\mathcal M}`；②③④ `\gr` 的 F 上下标（3 处） |
| P2（句子/排版） | 修 3 处 | "模"→"模去"、"即使"→"即一个使"、"被愚蠢滤过滤过"→"带有愚蠢滤过" |
| 遗留（源文自身问题 / 译名待定） | 4 条 | 见第五节，均照录未擅改 |

- 未改 `\srcnum` 编号体系、未加 `\label/\ref`、未新增宏、未动 preamble 与 main.tex；改动全部为就地 `edit`，无整段重写。
- 编译验证：`_rev0105.tex`（`\input{preamble}` + `\input{chapters/01-05}`）用 xelatex 编译，exit 0，**4 页，0 错误，0 Overfull**（仅 1 处 Underfull hbox，出现在 p.41 首段的稀疏行，无关紧要）；重渲后逐页目视确认 4 处 P1 修改点渲染正确。

## 二、结构与硬指标（机械核对）

| 项 | 期望（以源文为准） | 实测 | 结论 |
|---|---|---|---|
| `\srcnum` | 4（1.4.14、1.4.15、1.4.16、1.4.17） | 4（行 2、28、58、66） | ✓ 编号连续，与源文逐字一致（含末尾"1.4.14."式连点） |
| 无编号小节 | 18（引理 4、命题 1、证明梗概 3、引理的证明 1、注 8、练习 1） | 18 | ✓ 逐一对应，无合并无漏译 |
| 页标记 `% [p.N]` | 6（p.41–p.46 各一次） | 6（行 1、17、34、45、55、68） | ✓ 位置落在源文实际分页处 |
| 带号公式 `\tag` | 2（1.4.14.1、1.4.17.1） | 2 | ✓ 编号与出现位置（p.42、p.46）一致 |
| 脚注 | 2（15、16，均在 p.46） | 2 | ✓ 锚点句一致 |
| 花括号 / `$` / 环境 | 配平 | 差 0 / 偶 / `equation*` 2 对配平 | ✓ |
| 块首 / 块尾 | 起 `1.4.14.`；止于 1.4.17 末注"…is constant on the h(C¹⊗P)-orbits." | 一致 | ✓ 未越入 1.4.18（该节在 PDF p.48 下半页起，属 01-06 块） |
| 交叉引用 | 与源文一一对应 | 1.4.5、1.4.10、1.4.13、1.4.14(ii)/(iii)、1.4.2、1.4.3、1.4.6(ii)、1.4.11、1.4.16(iii)、1.4.5.1、1.4.2.1、1.1.16、1.3.12 全中 | ✓ 无悬空、无错位 |
| 英文残留 | 0 处整段 | 去公式/命令后只剩首现括注与 Koszul、de Rham-Chevalley、pro- 等专名 | ✓ |
| `\boxtimes` | 源文本块无 ⊠ | 0 | ✓ 无 ⊠/⊗ 混用 |
| Unicode 数学符号 | 禁用 | 0 | ✓ |

## 三、逐页核对（印刷页；每页逐段对齐）

- **p.41**：1.4.14 首段 + (i)(ii)(iii) + 引理 + 证明梗概 + 对偶余代数胚一句。`C_A(L,M)⊂C(L,M)`、`h(L_†)`、`P^*_{A2}({L°,L},A)`、`τ(id_L,⟨⟩)−⟨[],id_{L°}⟩∈P^*_3({L,L,L°},A)`、`ad°_L∈P^*_2({L,L°},L°)`、`L[1]⊂L_†` 全部与图一致；`L_†` 确为下标匕首。
- **p.42**：注（Spec A 模 L 作用的商空间上的函数）+ 引理 +(1.4.14.1)+ 证明梗概 + 内蕴复形 + 注 (i)(ii) + 1.4.15 首段 + 命题 + 证明梗概 (a)。`Hom(M,L°⊗_A M)`、`h(C_A(L,M))≃→C_A(L,M)`、`Sym_A(I/I²)≃→ΣI^n/I^{n+1}` 一致；**发现 `gr_F C`（F 为下标，放大 6 倍确认）被误排为 `\gr^F C`**。
- **p.43**：`T_n:=A⊗^L_{C_n}A` 段 + 引理 + 引理的证明 + `Set E:=lim←E_n` 段 + 形式群胚构造 + 注（P₁-余作用）+(b)。`Σ I_n^a/I_n^{a+1}=Sym^{≤n}_AP`、`gr_F T_n=A⊗^L_{gr_FC_n}A`、`H^{>0}gr_F T_n=0=H^{<0}gr^{≤n}_FT_n`、`H^0gr^F_·T_n`、`gr^·Φ_n=gr^·C^F_n⊗^L_{C_n}gr^·C^F_n`、`⊕_a H^agr^aΦ_n`、`(Sym^·_{A⊗A}(P_1[−1]))⊗_{A⊗A}E` 逐一放大比对；**行 37 的三处 `\gr` 中，前两处（`gr_F T_n`、`gr_F C_n`）与 `H^{>0}gr_F T_n` 的 F 均为下标，译文误作上标，已改**；`gr^F_·T_n`、`gr^{≤n}_F`、`gr^aΦ_n` 确为上标，译文正确。
- **p.44**：`DR^{(1)}_{G/Y}`→等化子→`DR^{(ℓ)}_{G/Y}`、`DR^{(r)}`（g↦g⁻¹ 的同构）、(c) 两段、末注（Q^·、Q^1=E/I²、C^0=A、C^1=P、严格交换、Sym_A(P[−1])）。`E′_n:=H^0(A⊗^L_{C_n}A)`、`(DR^{(1)}/F^{n+1})⊗_{C_n}A=E/I^{n+1}=:E_n` 一致；`∑_a` 的 `_a` 为译者所加（底本仅作 Σ，义为对 a 求和，无害）。
- **p.45**：练习 + 1.4.16（`Der(A,M)⊂Hom_M(A,M)`、`Der(A,M)({N_i})_I⊂P^*_{\tilde I}`、`φ⊗₁id_A`/`φ⊗₂id_A`、`P^*_{A\tilde I}`、`𝒟er(A,M):=ℋom_{M(A)^*}(Ω_A,M)`、`P^*_{\tilde I}({G_i},𝒟er(A,M))`、`Θ_A:=𝒟er(A,A)`、τ 为泛导子、`[]∈P^*_2({Θ_A,Θ_A},Θ_A)`）+ 注 (i)(ii)(iii)（`h(Ω²_A⊗𝔤𝔩(M))`、`ℰ(M)^◇`、`C_A(Θ_A)=DR_A`、`DR^i=Ω^i_A:=Λ^iΩ_A`）+ 1.4.17 首段。**发现 `Hom_{\mathcal{M}^!}(A,M)` 的下标多了一个 `!`（放大 8 倍确认底本仅作 script M），已改**。
- **p.46**：1.4.17 正文（`0→P\xrightarrow{i}ℰ\xrightarrow{\pi}L→0`、`c(∇):=[∇,∇]−∇([])`、`c(∇)∈h(C²⊗P)`、`d_∇:P→C¹⊗P`、`Hom(L,P)=h(C¹⊗P)`）+ (1.4.17.1) + 注（Θ_A-联络、`Hom(M,Ω²_A⊗M)=h(Ω²_A⊗𝔤𝔩(M))`）+ ℱ(P)/𝒟(P) + 引理 + 末注 + 脚注 15/16。脚注 15"Pairs (ℰ,∇) are rigid…"、脚注 16"I.e., 𝔡 is a d_C-derivation for the C-module structure and a derivation for the Lie* bracket."译文逐字对应。

## 四、本次修改（P1 清单）

| # | 行 | 印刷页 | 原文 | 原译 | 改后 | 级别 |
|---|---|---|---|---|---|---|
| 1 | 58 | p.45 | $\mathrm{Der}(A,M)\subset\mathrm{Hom}_{\mathcal M}(A,M)$ | `\Hom_{\mathcal{M}^!}(A,M)` | `\Hom_{\mathcal{M}}(A,M)` | P1 |
| 2 | 32 | p.42 | $\mathrm{gr}_F C=\mathrm{Sym}_A(P[-1])$ | `\gr^F C` | `\gr_F C` | P1 |
| 3 | 37 | p.43 | $\mathrm{gr}_F T_n=A\overset{L}{\otimes}_{\mathrm{gr}_F C_n}A$ | `\gr^F T_n=A\overset{L}{\otimes}_{\gr^F C_n}A` | `\gr_F T_n=…{\gr_F C_n}A` | P1 |
| 4 | 37 | p.43 | $H^{>0}\mathrm{gr}_F T_n=0=H^{<0}\mathrm{gr}^{\le n}_F T_n$ | `H^{>0}\gr^F T_n=…` | `H^{>0}\gr_F T_n=…` | P1 |
| 5 | 6 | p.41 | …a differential … that makes it a DG $\mathcal{C}_A(\mathcal L^\circ)$-module | "…即使其成为 DG …-模的微分" | "…即一个使其成为 DG …-模的微分" | P2 |
| 6 | 37 | p.43 | $C_n$ is filtered by the stupid filtration | "$C_n$ 被愚蠢滤过滤过" | "$C_n$ 带有愚蠢滤过" | P2 |
| 7 | 40 | p.43 | …the "homotopy quotient" of $Y$ modulo $\mathcal G$ | "是 $Y$ 模 $\mathcal{G}$ 的…" | "是 $Y$ 模去 $\mathcal{G}$ 的…" | P2 |

补充说明：
- 第 1 条是本块唯一一处**数学上实质错误**：`Hom_{\mathcal M^!}` 把同态取在复合张量范畴 $\mathcal M^!$ 中，而底本明确取在 $\mathcal M$ 中（括号注"关于 ! 张量结构"修饰的是导子，不是 Hom 的范畴）。同段下文 `\mathcal{D}\mathrm{er}(A,M):=\mathcal{H}\mathrm{om}_{\mathcal{M}(A)^*}(\Omega_A,M)` 的 `\mathcal{M}(A)^*` 底本如此（带 *），未动。
- 第 2–4 条同源：底本 `gr` 的滤过指标 F 在下、分次对象指标在上（`gr_F C`、`gr_F T_n`、`gr^{≤n}_F`），只有 `gr^F_·T_n` 一处 F 在上；译者把前几处统一误排为上标。改后与底本逐处一致。
- 定稿复核：`grep '\gr[\^_]'` 现为 `\gr_F`×3、`\gr^F`×1（`gr^F_·T_n`）、`\gr^{≤n}_F`×1、`\gr^{·}`×2、`\gr^a`×1，与底本逐处对应。

## 五、遗留问题（源文自身 / 译名待定，均照录未擅改）

1. **p.46 / 1.4.17 首句**：底本作 "Let $\mathcal L$ be a Lie* A-algebroid as in 1.4.14(ii)"，但 1.4.14(ii) 讲的是 $\mathcal L^\circ$ 上的 Lie 余代数胚结构，此处语境（de Rham-Chevalley 复形 $C=\mathcal C_A(\mathcal L)$）应为 **1.4.14(iii)**。PDF 文本层与页面图两侧均作 (ii)，确认是原书笔误。译文照录 (ii)。**建议 Lead 决定是否加译注**。
2. **p.44 / normalized complex → "规范复形"**：算子代数/单纯集语境通常译"正规化复形"；术语表无此条，译者用"规范复形"。本块仅 1 处，未改。**建议补入术语表并统一**。
3. **p.43 / $\sum_a I_n^a/I_n^{a+1}$**：底本只写 $\sum$（求和指标 a 隐含），译文补 `_a`。属澄清性增补，不改，记此备查。
4. **p.45 / $P^*_I$ 与 $P^*_{\tilde I}$**：底本在同一段中先写 $P^*_{\tilde I}$（1.4.6 注 (ii) 的映射），后一处写 $P^*_I(\{N_i,A\otimes A\},M)$ 未带波浪；译文分别作 `_{\tilde I}` 与 `_I`，与底本一致（底本自身不统一），照录。

## 六、明确核过、确认不需改的"可疑点"（附证据）

| 位置 | 疑点 | 结论 |
|---|---|---|
| p.43 `H^0gr^F_·T_n` | 与同段 `gr_F` 混用，疑为笔误 | 9 倍放大确认底本此处 F 确在**上**；`gr^F_·` 形如分次化算子，照录正确 |
| p.43 `⊕_a H^a gr^a Φ_n` | 疑脱去 `\bigoplus` 的下标 | 5 倍放大确认底本 `a` 在 ⊕ 正下方；译文 `\bigoplus_a` 正确 |
| p.43 `gr^·Φ_n` | 疑为 `gr^aΦ_n` | 放大确认是 `gr` 右上小点（分次化算子），译文 `\gr^{\cdot}` 正确 |
| p.42–43 三处 `lim` | 归纳/投射易混 | 页面图箭头均向左（`lim←`）：`C=lim←C_n`、`E=lim←E_n`、`I=lim←I_n`；译文 3 处全用 `\varprojlim`，**正确** |
| p.41 `P^*_{A2}` | 疑为 `P^*_{A,2}` | 放大为下标 `A2`，译文正确 |
| p.42 `Sym_A(I/I²)≃→ΣI^n/I^{n+1}` | Σ 是否应为直和 | 底本印 Σ（非 ⊕），译文 `\sum` 正确 |
| p.46 `𝔡`（fraktur d）与 `c` | 字形 | 裁图确认 fraktur d；译文 `\mathfrak{d}`、`c` 正确 |
| p.46 `Hom_{\mathcal M(A)^*}(Ω_A,M)` | 上标 `*` | 底本确为 `M(A)^*`（带 *），译文照录，未"顺手"删去 |
| p.41/p.42 首现括注（Lie* A-algebroid、coalgebroid、formal groupoid、tangent algebroid、connection、torsor、quasi-isomorphism、anchor morphism、de Rham-Chevalley complex） | 与 01-04 之"首现"重复 | 全书约定按块首现括注（01-06、02-03 等同例），本块合规 |
| 术语表比对 | Lie* algebroid / Lie algebroid / coalgebroid / torsor / quasi-isomorphism / flat / derivation / curvature / connection / anchor morphism / pro-object / Coisson | 全部按表或按邻块既有译法，无张冠李戴 |

## 七、与译稿报告（`block-reports/01-05-report.md`）的出入

- 报告第 36、39 条把 `gr^F C`、`gr^F T_n` 当作正确写法记录，第 53 条把 `Hom_{M^!}` 当正确写法——**三处均与页面图不符**，是本次 P1 的来源；报告相应描述应视为已作废。
- 报告第 4 条（Σ 与 ⊕）、第 5 条（𝔡）、第 6 条（箭头方向标）、第 9 条（页标记插在跨页首段）、第 10 条（块边界止于 p.46 注末句）经复核**属实**。
- 报告自检的计数（`\srcnum`=4、页标记=6、`\tag`=2、`equation*`=2 对、脚注=2、编译 4 页 0 错误）经复算全部属实；CJK 字数 2934→2936 的差异来自本次 6 处中文改动，正常。
