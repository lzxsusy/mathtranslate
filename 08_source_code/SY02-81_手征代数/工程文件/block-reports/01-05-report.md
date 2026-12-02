# 块 01-05 译稿报告

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 源文：`bd_src/chunks_v2/01-05.txt`（407 行；PDF p.43–48 / 印刷页 p.41–46）
- 输出：`源码/chapters/01-05.tex`（83 行；首行 `% [p.41]` + `\srcnum{1.4.14.}`，末行到 p.46 Remark 的 "…is constant on the h(C¹ ⊗ P)-orbits."）
- 指标：编号段落 4 个（`\srcnum` 实测 4：1.4.14、1.4.15、1.4.16、1.4.17）；页标记 6 个（`% [p.41]` … `% [p.46]`，全覆盖）
- 中文字数：2934（仅计 CJK 汉字；含 CJK 标点为 3353）
- 块首写法：直接从 `\srcnum{1.4.14.}` 起，不补 `\section`（1.4 节标题「复合几何初步」不在本块范围）；块尾止于 1.4.17 末的 Remark，不越入 1.4.18

## 一、段落清单（源文 → 译文，逐段对应，无合并无省略）

| 源文位置 | 内容 | 译文 |
|---|---|---|
| p.41 | 1.4.14「de Rham–Chevalley 复形」首段（作超设定） | `\srcnum{1.4.14.}` + 1 段 |
| p.41 | (i) 子复形 C_A(𝓛,M)⊂C(𝓛,M)、h(𝓛_†)-作用、C_A(𝓛):=C_A(𝓛,A) | `\bditem{i}` 1 段 |
| p.41 | 「内蕴版本」过渡句 | 1 段 |
| p.41 | (ii) 在任意含幺阿贝尔张量 k-范畴 M^! 中定义（不用复合结构） | `\bditem{ii}` 1 段 |
| p.41 | A 交换含幺、𝓛° 为 A-模；Lie A-余代数胚结构 = Sym_A(𝓛°[−1]) 上次数 1、平方 0 的奇微分；记 C_A(𝓛°) | 1 段 |
| p.41 | 𝓛°-作用/𝓛°-模结构 = Sym_A(𝓛°[−1])⊗_A M 上的 d_{𝓛°}-作用；由 M→𝓛°⊗_A M 唯一确定；记 C_A(𝓛°,M) | 1 段 |
| p.41 | 𝓛°-模范畴 M(A,𝓛°) 是张量范畴；⊗M_α 上的作用与 C_A(𝓛°,⊗M)=⊗_{C_A(𝓛°)}C_A(𝓛°,M_α) | 1 段 |
| p.41 | (iii) 回到复合张量范畴设定 | `\bditem{iii}` 1 段 |
| p.41 | 对偶 𝓛°、典范 *-配对 ⟨⟩∈P*_{A2}({𝓛°,𝓛},A) 非退化（在 M(A)^{*!} 中） | 1 段 |
| p.41 | 引理（Lie* A-代数胚结构 ↔ Lie A-余代数胚结构，自然双射） | `\bdhead{引理.}` |
| p.41 | 证明梗概（余伴随作用 ad°_𝓛；τ(id_𝓛,⟨⟩)−⟨[ ],id_{𝓛°}⟩；2-变元 A-线性；非退化 ⇒ 存在唯一 ad°_𝓛；分次交换^! 代数 Sym_A(𝓛°[−1])；𝓛_† 作用；𝓛[1] 零化 A；双向验证留给读者） | `\bdhead{证明梗概.}` 1 段 + `\hfill$\square$` |
| p.41 | 对偶 Lie 余代数胚与 de Rham–Chevalley DG 代数 C_A(𝓛)=C_A(𝓛,A):=C_A(𝓛°) | 1 段 |
| p.42 | 注：DG 代数 = Spec A 模 𝓛 作用的商空间上的函数代数 | `\bdhead{注.}` |
| p.42 | 引理（𝓛-模与 𝓛°-模双射，与张量积相容）+ 张量范畴自然等价 | `\bdhead{引理.}` + `(1.4.14.1)` |
| p.42 | 证明梗概（φ∈P*_2 对第一变元 A-线性 ↔ Hom(M,𝓛°⊗_A M)；1.4.2） | `\bdhead{证明梗概.}` + □ |
| p.42 | 内蕴 de Rham–Chevalley 复形 C_A(𝓛,M):=C_A(𝓛°,M)；h(C_A(𝓛,M))≃→C_A(𝓛,M)（1.4.5.1） | 1 段 |
| p.42 | 注 (i)：M⊗_A Sym_A(𝓛°[−1]) 上的 𝓛_† 作用；微分由「𝓛_†-作用与微分相容」刻画 | `\bdhead{注.}` (i) |
| p.42 | 注 (ii)：1.4.13 情形下 C_A(𝓛_A)=C(𝓛,A)、C_A(𝓛_A,M)=C(𝓛,M) | (ii) |
| p.42 | 1.4.15「Lie 余代数胚与形式群胚」首段（M^! 可为任意含幺阿贝尔 k-范畴，⊗ 右正合，char k=0，许多平坦对象；仿射概形对偶；M^! 中的形式仿射概形） | `\srcnum{1.4.15.}` + 1 段 |
| p.42 | A、Y:=Spec A、𝒢=Spf E；结构投影 𝒢→Y×Y、"恒等态射" Y↪𝒢；I⊂E 为 i 的理想；平坦性（I-进拓扑代数、I/I² 平坦、Sym_A(I/I²)≃→ΣI^n/I^{n+1}）；Lie A-余代数胚平坦 | 1 段 |
| p.42 | 命题（Spec A 上平坦形式群胚 ≃ 平坦 Lie A-余代数胚） | `\bdhead{命题.}` |
| p.42 | 证明梗概 (a)：C:=C_A(P)，构造 𝒢=Spf E；想法（Spec C 是轨道空间的 DG 版本，𝒢 是 Y 在 Spec C 上的纤维平方，DG 意义下取纤维平方并适当完备化） | `\bdhead{证明梗概.}` (a) |
| p.42 | C 作为滤过拓扑 pro-代数：C=lim←C_n，F^n:=C^{≥n} 愚蠢滤过，gr^F C=Sym_A(P[−1]) | 1 段 |
| p.43 | T_n:=A⊗^L_{C_n}A；用 C_n-平坦消解计算；投影链；E_n:=H^0T_n 为交换代数；A⊗_{C_n}C_n→T_n←C_n⊗_{C_n}A 表明 T_n、E_n 是 A⊗A-代数 | 1 段 |
| p.43 | 引理（H^{>0}T_n=0；投影满；I_n:=Ker(E_n→A)；Ker(E_n→E_m)=I_n^{m+1}；Σ_a I_n^a/I_n^{a+1}=Sym^{≤n}_A P） | `\bdhead{引理.}` |
| p.43 | 引理的证明（愚蠢滤过、滤过消解、gr^F T_n=A⊗^L_{gr^F C_n}A、Koszul 消解计算） | `\bdhead{引理的证明.}` + □ |
| p.43 | 令 E:=lim←E_n；I-进拓扑 A⊗A-代数；I:=lim←I_n；ΣI^n/I^{n+1}=Sym_A P；在 𝒢=Spf E 上定义群胚结构（𝒢_a:=Spf E^{(a)}，a+1 份 Spec C 的适当完备化 DG 纤维积，𝒢_0=Y、𝒢_1=𝒢；标准投影 𝒢_a→𝒢×_Y…×_Y𝒢 为同构；同伦商/分类空间 BG） | 1 段 |
| p.43 | 注：𝒢 带 Lie A⊗A-余代数胚 P_1:=(P⊗A)×(A⊗P) 的典范余作用（C_n^F、Φ_n、gr^aΦ_n=(Sym^{≤n}_A(P[−1]))^{⊗2}⊗_{A⊗A}T_n、⊕_a H^a gr^a Φ_n、谱序列首项、微分、取极限得 (Sym_{A⊗A}(P_1[−1]))⊗_{A⊗A}E 上的微分） | `\bdhead{注.}` 1 段 |
| p.43 | 余作用与群胚结构相容；每个 Y^{a+1}-概形 𝒢_a 带 Lie 余代数胚 P_a 的自然作用 | 1 段 |
| p.43 | (b) 平坦形式群胚 𝒢=Spf E ⇒ P:=I/I²；Sym_A(P[−1]) 等同于 𝒢 上不变形式的 de Rham 代数；由 de Rham 微分给出 Lie 余代数胚结构 | (b) 1 段 |
| p.43 | DR^{(1)}_{𝒢/Y}（相对第一结构投影）；DR^{(1)}_{𝒢_2/𝒢}（𝒢_2:=𝒢×_Y𝒢） | 1 段 |
| p.44 | 相对第一投影 𝒢×_Y𝒢→𝒢；第二投影与乘积映射给出拉回态射；等化子 = 左不变形式的 DG 代数 DR^{(ℓ)}_{𝒢/Y} | 1 段 |
| p.44 | 忘掉微分：DR^{(ℓ)}_{𝒢/Y}→i*DR^{(1)}_{𝒢/Y}=Sym_A(P[−1]) 为同构；已定义 P 上的 Lie A-余代数胚结构 | 1 段 |
| p.44 | 注：右不变形式 DR^{(r)}_{𝒢/Y}；由 g↦g^{-1} 得典范同构 DR^{(ℓ)}≃→DR^{(r)} | `\bdhead{注.}` |
| p.44 | (c) 两函子互逆（第一方向）：P ↦ 𝒢 ↦ P′，P_1-余作用，A⊗P-分量上的微分，DR^{(1)}_{𝒢,P}，DR^{(1)}_{𝒢/Y}≃→DR^{(1)}_{𝒢,P}，逆映射把 Sym(P[−1]) 与 DR^{(ℓ)}_{𝒢/Y} 等同，与微分相容 ⇒ P≃→P′ | (c) 第 1 段 |
| p.44 | (c) 第二方向：𝒢=Spf E、C、𝒢′=Spf E′；"恒等态射" Y↪𝒢 给出 DR^{(1)}_{𝒢/Y}→A，核为 DG 理想，用其幂定义 F^n；C↪DR^{(1)}_{𝒢/Y} 与 F^· 相容；投影为拟同构；E′_n:=H^0(A⊗^L_{C_n}A)→(DR^{(1)}_{𝒢/Y}/F^{n+1})⊗_{C_n}A=E/I^{n+1}=:E_n；取极限得 𝒢≃→𝒢′；与复合律相容留给读者 | (c) 第 2 段 + □ |
| p.44 | 注：等价说法（形式单纯概形 𝒢_·=B𝒢；Spec Q^·⊂𝒢_· 极大单纯子概形；Q^1=E/I²；余单纯代数；规范复形 C；C^0=A、C^1=P；C 严格交换；Sym_A(P[−1]) 作为分次代数；结构与 (b) 一致） | `\bdhead{注.}` |
| p.45 | 练习（P-作用 = 𝒢-作用；M(A,P) = 𝒢-等变 A-模范畴） | `\bdhead{练习.}` |
| p.45 | 回到复合设定：Lie* A-代数胚 𝓛 如 1.4.14(iii)；对偶 𝓛° 平坦；𝒢=𝒢_𝓛；𝓛-模 = 𝒢_𝓛-等变 A-模（由练习与 (1.4.14.1)） | 1 段 |
| p.45 | 1.4.16「切代数胚」：Der(A,M)⊂Hom_{M^!}(A,M)；可表，泛导子 d:A→Ω_A | `\srcnum{1.4.16.}` + 1 段 |
| p.45 | 更一般：Der(A,M)({N_i})_I⊂P*_{\tilde I}；对 A 的导子条件 φ(id_{N_i},·_A)=·_M(φ⊗_1 id_A)+·_M(φ⊗_2 id_A)；φ⊗_{1,2}id_A 的定义（1.4.3）；X_i-值 *-运算复合仍是导子；I=∅ 回到 Der(A,M) | 1 段 |
| p.45 | 由 1.4.6 注 (ii)（P* 左正合）ψ↦ψ(id_{N_i},d) 等同；若 N_i 是 A-模则等同 P^*_{A\tilde I} 与对 N_i 为 A-线性的子空间 | 1 段 |
| p.45 | 𝓓er(A,M):=𝓗om_{M(A)*}(Ω_A,M) 存在（1.3.12）；P*_I({G_i},𝓓er(A,M))=Der(A,M)({G_i})_I⊂P*_I({G_i},A,M) | 1 段 |
| p.45 | Θ_A:=𝓓er(A,A) 是 Lie* A-代数胚（切代数胚）；τ∈P*_2({Θ_A,A},A) 为泛导子；锚条件唯一确定 [ ]∈P*_2({Θ_A,Θ_A},Θ_A)；相容性 (i)(ii) 显然 | 1 段 |
| p.45 | 注 (i)：Θ_A 泛性（LieAlg*_A 中唯一态射 τ:𝓛→Θ_A，锚态射；𝓛^◇:=Ker τ 为最大 Lie* A-子代数） | `\bdhead{注.}` (i) |
| p.45 | 注 (ii)：*−配对非退化 ⇒ C_A(Θ_A)=DR_A、DR^i=Ω^i_A:=Λ^iΩ_A | (ii) |
| p.45 | 注 (iii)：ℰ(M)；ℰ(M)^◇；𝔤𝔩(M) | (iii) |
| p.45 | 1.4.17「联络」首段（A-模上联络只用到张量范畴结构；曲率；下面解释 Lie* 代数胚背景下的联络） | `\srcnum{1.4.17.}` + 1 段 |
| p.46 | 𝓛 如 1.4.14(ii)、C=C_A(𝓛)；P 为 Lie* A-代数、ℰ 为 P-扩张；短正合列 0→P→ℰ→𝓛→0（i、π 为 Lie* A-代数胚态射） | 1 段 |
| p.46 | 𝓛-联络 = A-线性截面 ∇:𝓛→ℰ；曲率 c(∇):=[∇,∇]−∇([ ])∈P*_2({𝓛,𝓛},P)⊂P*_2({𝓛,𝓛},ℰ)；斜对称、A-双线性；c(∇)∈h(C²⊗P) | 1 段 |
| p.46 | 考虑 Lie* C-代数 C⊗P；∇ 定义 d_C-导子 d_∇:P→C¹⊗P，对应 [∇,id_P]∈P*_2({𝓛,P},P)（1.4.2.1） | 1 段 |
| p.46 | 联络集合是 Hom(𝓛,P)=h(C¹⊗P) 的主齐性空间；(1.4.17.1) c(∇+ν)、d_{∇+ν} | 1 段 + `(1.4.17.1)` |
| p.46 | 注：Θ_A-联络简称联络；ℰ(M) 上联络 = M 上联络，等同 Hom(M,Ω²_A⊗M)=h(Ω²_A⊗𝔤𝔩(M)) 等同曲率 | `\bdhead{注.}` |
| p.46 | 两个集合：(i) ℱ(P)（P-扩张 + 联络）；(ii) 𝒟(P)（对 (𝔡,c)：𝔡 为 d_C-导子且为 Lie* 括号的导子（脚注 16），c∈h(C²⊗P)，𝔡(c)=0、𝔡²=ad_c）；称相容 | (i)(ii) 两段 + 脚注 15/16 |
| p.46 | h(C¹⊗P) 作用于两集合（ν-平移），含脚注 15（(ℰ,∇) 刚性） | 1 段 |
| p.46 | 引理：ℱ(P)→𝒟(P)，(ℰ,∇)↦(d_∇,c(∇)) 为双射且与 h(C¹⊗P)-作用相容 | `\bdhead{引理.}` + □ |
| p.46 | 注：更大的集合 𝒟′(P)（仅 𝔡²=ad_c）；作用按同一公式延拓；(𝔡,c)↦𝔡(c) 在轨道上为常数 | `\bdhead{注.}` |

脚注（源文 15、16）全部译出，用 LaTeX 自动编号；全书累计到本块时应恰为 15、16（取决于前块的脚注总数，本块不硬写编号）。

## 二、公式清单

编号式 2 个，均用 `equation*` + `\tag`：

- (1.4.14.1) `\mathcal{M}(A,\mathcal{L})\xrightarrow{\sim}\mathcal{M}(A,\mathcal{L}^\circ)`
- (1.4.17.1) `c(\nabla+\nu)=c(\nabla)+d_\nabla(\nu)+\tfrac12[\nu,\nu],\qquad d_{\nabla+\nu}=d_\nabla+\ad_\nu`

其余为行内或未编号式，逐条照录：⟨⟩∈P*_{A2}({𝓛°,𝓛},A)；τ(id_𝓛,⟨⟩)−⟨[ ],id_{𝓛°}⟩∈P*_3({𝓛,𝓛,𝓛°},A)；ad°_𝓛∈P*_2({𝓛,𝓛°},𝓛°)；C_A(𝓛°,⊗M)=⊗_{C_A(𝓛°)}C_A(𝓛°,M_α)；(𝓛,A)-双模结构下 φ⊗_{1,2}id_A；Sym_A(I/I²)≃→ΣI^n/I^{n+1}；gr^F C=Sym_A(P[−1])；T_n:=A⊗^L_{C_n}A；E_n:=H^0T_n；I_n:=Ker(E_n→A)；Ker(E_n→E_m)=I_n^{m+1}；Σ_a I_n^a/I_n^{a+1}=Sym^{≤n}_A P；E:=lim←E_n；gr^F T_n=A⊗^L_{gr^F C_n}A；H^0gr^F T_n=Sym^{≤n}_A P；Φ_n:=C_n^F⊗^L_{C_n}C_n^F；gr^aΦ_n=(Sym^{≤n}_A(P[−1]))^{⊗2}⊗_{A⊗A}T_n；⊕_a H^a gr^aΦ_n=(Sym^{≤n}_A(P[−1]))^{⊗2}⊗_{A⊗A}E_n；DR^{(1)}_{𝒢/Y}→DR^{(1)}_{𝒢_2/𝒢}；E′_n:=H^0(A⊗^L_{C_n}A)→(DR^{(1)}_{𝒢/Y}/F^{n+1})⊗_{C_n}A=E/I^{n+1}=:E_n；ψ↦ψ(id_{N_i},d)；P^*_I({G_i},𝓓er(A,M))=Der(A,M)({G_i})_I；DR^i=Ω^i_A:=Λ^iΩ_A；0→P\xrightarrow{i}ℰ\xrightarrow{\pi}𝓛→0；c(∇)∈h(C²⊗P)；d_∇:P→C¹⊗P 对应 [∇,id_P]∈P*_2({𝓛,P},P)；(𝔡,c)↦(𝔡+ad_ν,c+δ(ν)+½[ν,ν])。

公式逐条对 page 图（p043–p048，1275×1650，150 dpi）核对：⊗ 的下标（_A、_{C_n}、_{gr^F C_n}、_{A⊗A}）、⊗^L 的上标 L、上标/下标位置（P^*_I、C_A(𝓛°)、Ω^i_A、DR^{(ℓ)}、F^n、Sym^{≤n}_A）、花体与粗体（𝓛、𝒢、𝔤𝔩、𝔡）均已照录；拿不准处（P 是否花体、𝔡 是否 fraktur、D(𝓟) 花体、⊕ 与 Σ）另行裁图放大核对。

## 三、术语处理

冻结术语按 `术语表.tsv` 照用（chiral algebra 手征代数、pseudo-tensor/compound tensor 伪张量/复合张量、Lie* algebra Lie*-代数、operad 运算元、de Rham、Chevalley、Koszul、Ran 保留等）。

本块新出现、术语表未收的处理（建议入表）：

| 英文 | 译法 | 备注 |
|---|---|---|
| Lie* A-algebroid | Lie* A-代数胚 | |
| Lie A-coalgebroid | Lie A-余代数胚 | |
| Lie* algebra | Lie*-代数 | 星号上标保留 |
| de Rham–Chevalley complex / DG algebra | de Rham–Chevalley 复形 / DG 代数 | |
| dual Lie coalgebroid | 对偶 Lie 余代数胚 | |
| coadjoint action | 余伴随作用 | |
| adjoint action | 伴随作用 | |
| odd differential | 奇微分 | |
| inner version | 内蕴版本 | |
| commutative^! algebra | 交换^! 代数 | 感叹号上标保留 |
| compound tensor category | 复合张量范畴 | |
| formal groupoid | 形式群胚 | |
| flat (groupoid / module) | 平坦（群胚 / 模） | |
| I-adic topological algebra | I-进拓扑代数 | |
| orbit space | 轨道空间 | |
| homotopy quotient | 同伦商 | |
| classifying space | 分类空间 | |
| fiber square | 纤维平方 | 源文 "fiber square" |
| formal simplicial scheme | 形式单纯概形 | |
| coaction | 余作用 | |
| cosimplicial algebra | 余单纯代数 | |
| normalized complex | 规范复形 | |
| strictly commutative | 严格交换 | |
| pro-algebra | pro-代数 | 保留 pro- |
| filtered resolution | 滤过消解 | |
| flat resolution | 平坦消解 | |
| stupid filtration | 愚蠢滤过 | 原文带引号，译文保留引号 |
| Koszul resolution | Koszul 消解 | |
| quasi-isomorphism | 拟同构 | |
| equalizer | 等化子 | |
| invariant differential forms | 不变微分形式 | 左/右不变 |
| projection | 投影 | |
| tangent algebroid | 切代数胚 | |
| anchor morphism | 锚态射 | |
| derivation | 导子 | |
| universal derivation | 泛导子 | |
| representable | 可表的 | |
| connection | 联络 | |
| curvature | 曲率 | |
| P-extension | P-扩张 | |
| torsor | 主齐性空间（torsor） | |
| rigid | 刚性的 | |
| coisson algebra / compound Poisson bracket | Coisson 代数 / 复合 Poisson 括号 | |
| tangent / cotangent | 切 / 余切 | |
| B𝒢 | B𝒢 | 保留记号 |

## 四、与源文的不一致 / 存疑点

1. **1.4.17 首句的互引**：源文作 "as in 1.4.14(ii)"（PDF 文本层与页面图均如此）。译文照录 1.4.14(ii)，未改写。
2. **C 的字形**：1.4.14 起源文多用斜体 *C*（C_A(𝓛,M)、C(𝓛,M)、C_n、C^1⊗P），与花体 𝒞_A(𝓛)（1.4.14 末与 1.4.15 等处）并存。译文沿用这一区别：斜体 `C` 用于前者，花体 `\mathcal{C}_A` 用于 de Rham–Chevalley DG 代数；同一对象两处字形不同系照源文，不统一。
3. **P 的字形**：源文 P^*_I、P*_{A2} 的 P 为斜体（非花体），译文用斜体 `P`；𝒟(P)、ℱ(P)、𝒟′(P) 为花体，用 `\mathcal{D}`、`\mathcal{F}`。
4. **Σ 与 ⊕**：p.42 "Sym_A(I/I²)≃→ΣI^n/I^{n+1}"、p.43 "Σ_a I_n^a/I_n^{a+1}"、p.45 "ΣI^n/I^{n+1}" 源文用大写 Σ，译文照用 `\sum`；p.44 的 "⊕_a" 源文为带圈加号，译文用 `\oplus`。
5. **𝔡 与 c**：p.46 的 𝒟(P) 中对 (𝔡,c)，𝔡 为 fraktur d（裁图核对），c 为斜体；译文用 `\mathfrak{d}` 与 `c`。
6. **短正合列的方向标**：源文 i、π 标在箭头下方，译文用 `\xrightarrow{i}`、`\xrightarrow{\pi}` 标在上方，语义不变。
7. **"fiber square"** 译作「纤维平方」（不是「纤维积」），以贴近源文 "square"（DG 意义下的方形）。
8. **"orbit space"** 译作「轨道空间」，"quotient space" 译作「商空间」，二词在 1.4.14 注与 1.4.15 (a) 中并存，按源文分译。
9. **页码标记**：`% [p.41]`…`% [p.46]` 依源文页分界插入，插在跨页处首个段落的开头（页中无编号，故不插在句中）。
10. **块边界**：源文 1.4.17 末 Remark 的最后一句在本块内完整译出（"…is constant on the h(C¹⊗P)-orbits."）；1.4.18 起属下一块，未译、未越界。

## 五、图表

本块无插图、无交换图，未使用 tikzcd，也无 `% DIAGRAM-MISSING`。p.44 的 "⊕_a H^a gr^a Φ_n=…" 是加号下标的行间公式，用普通 `equation*` 排印。

## 六、自检

- `\srcnum` 计数：4（1.4.14、1.4.15、1.4.16、1.4.17，= 任务书指标 4）
- 页标记：`% [p.41]` … `% [p.46]`，共 6 个，覆盖任务书 p.41–p.46
- 反斜杠：全部单写（无 `\\chapter` 一类双写），文件内无 Markdown 围栏
- 配平：花括号差 0；`$` 个数为偶（1070）；`equation*` 2 对
- 英文残留：去掉行内公式与命令后，5 词以上的连续英文串 0 处（无整句未译）
- 编译：`C:\Users\admin\Downloads\tmp105\test105.tex`（`\input{preamble}` + `\input{01-05}`）用 xelatex 编译，exit 0，4 页，0 错误，0 `Missing character`，无 Overfull box
- 目视：110 dpi 逐页检查 g1–g4，`P^*`、`C_A`、`𝓛_†`、`Ω^i_A`、`⊕`、`⊗^L`、`\mathfrak{gl}`、脚注 15/16、`□` 右对齐均正常；中文与公式间距正常
- 中文字数：2934（CJK 汉字），含标点 3353
