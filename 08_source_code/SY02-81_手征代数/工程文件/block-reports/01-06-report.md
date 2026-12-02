# 块 01-06 译稿报告

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 源文：`bd_src/chunks_v2/01-06.txt`（PDF p.48–54 / 印刷页 p.46–52）
- 输出：`源码/chapters/01-06.tex`（98 行；首行 `% [p.46]` + `\srcnum{1.4.18.}`，末行 `\end{itemize}`，即 p.52 上 1.4.28 证明末的三个「–」项）
- 指标：编号段落 11 个（`\srcnum` 实测 11：1.4.18、1.4.19、1.4.20、1.4.21、1.4.22、1.4.23、1.4.24、1.4.25、1.4.26、1.4.27、1.4.28，= 任务书指标）；页标记 7 个（`% [p.46]` … `% [p.52]`，= 任务书页数）
- 中文字数：2330（仅计 CJK 汉字）
- 块首写法：1.4.18 是**编号段落**而非节首，故直接从 `\srcnum{1.4.18.}` 起，不补 `\chapter`、不补 `\section`（1.4 节标题「复合几何初步」在 01-04 块已给出）
- 块尾：止于 1.4.28 证明末的 `□`，未越入 1.4.29

## 一、段落清单（源文 → 译文，逐段对应，无合并无省略）

| 源文位置 | 内容 | 译文 |
|---|---|---|
| p.46 | 1.4.18「Coisson 代数与奇 Coisson 代数」定义段（A∈𝒞omu(𝓜^!)；复合 Poisson 括号 = Lie* 括号 { }；τ_{{} } 为伴随作用；Leibniz 法则；称 Coisson 代数） | `\srcnum{1.4.18.}` + 1 段 |
| p.46 | 由 1.4.13 (i)：{ } 给出 A⊗A 上 Lie* A-代数胚；投影 A⊗A→Ω_A 的核为理想；Ω_A 继承唯一结构使 d 为 Lie* 代数态射、τ_{Ω_A}(d,id_A)={ } | 1 段 |
| p.47 | 反之：Ω_A 上的 Lie* A-代数胚结构给出二元 ∗ 运算 { }:=τ_{Ω_A}(d,id_A)；斜对称且 d{ }=[d,d]∈P*_2({A,A},Ω_A) ⇒ Coisson 括号；Coisson 括号 ≅ 满足条件的代数胚结构 | 1 段 |
| p.47 | 𝒞ois(𝓜^{*!}) 是张量范畴：(A,{ }) = ⊗A_i、{ } = Σ_i { }^∼_i（⊗_{I∖{j}}A_i-线性延拓）；𝟏 为单位对象 | 1 段 |
| p.47 | 注：A_i→A 是 Coisson 代数态射且彼此 Coisson 交换；该数据泛；B 的态射 = 一族彼此 Coisson 交换的 φ_i | `\bdhead{注.}` |
| p.47 | 例 (i) L Lie* 代数 ⇒ Sym L 带唯一 Coisson 括号，L=Sym¹L↪Sym L 为 Lie* 代数态射（Kostant–Kirillov）；ℒie(𝓜*)→𝒞ois(𝓜*) 左伴随于「遗忘交换^!结构」函子 | `\bdhead{例.}` + `\bditem{i}` |
| p.47 | 例 (ii) A 交换^!、L 为 Lie* A-代数胚 ⇒ Sym L:=Sym_A L 带唯一括号（{Sym^p,Sym^q}⊂Sym^{p+q−1}，在 Sym¹×Sym¹ 上为 [ ]，在 Sym¹×Sym⁰ 上为 τ_L）；Sym Θ_A 为余切丛上函数代数及典范 Coisson 结构 | `\bditem{ii}` |
| p.47 | 例 (iii) 扭变版本：L^♭ 为 L 被 𝟏 的中心扩张；Sym^♭L := Sym(L^♭)/两嵌入之差生成的理想；商代数继承括号；代数胚版本 Sym^♭_A L | `\bditem{iii}` |
| p.47 | 超 / DG 超设定；n-Coisson 括号 { }∈P*_2({A[−n],A[−n]},A[−n])，A[−n] 的伴随作用满足 Leibniz；n=0 为通常 Coisson；Ω_A[−n] 为 Lie* 代数胚 | 1 段 |
| p.47 | 注 (i) 只有 n 的奇偶性有意义（奇 / 偶 Coisson）；注 (ii) 纯粹张量（非复合）设定下称 n-Poisson、奇/偶 Poisson 代数 | `\bdhead{注.}` (i)(ii) |
| p.47 | 例：Sym_A(L[n]) 自然为 n-Coisson 代数（在 Sym¹×Sym¹ 为 [ ]、Sym¹×Sym⁰ 为 τ_L 刻画）；Sym_A(Θ_A[1]) 为奇 Coisson 代数，奇括号称 Schouten–Nijenhuis 括号；Sym_A(Θ_A[n]) 为 n-Coisson 代数 | `\bdhead{例.}` |
| p.48 | 练习：ν∈Hom_A(L,A) ⇒ 次数 1 导子 d_ν（在 Sym¹ 上为 ν）；与奇 Coisson 括号相容 ⇔ ν∈C_A(L)¹ 闭；Θ_A 典范配对非退化时 ⇔ d_ν 为 Schouten–Nijenhuis 括号的导子 | `\bdhead{练习.}` |
| p.48 | n-Coisson 代数 A、Θ_A 典范配对非退化；𝒞_A(Ω_A[−n]) 为 Ω_A[−n] 的 de Rham–Chevalley 代数，作为分次代数等于 Sym_A(Θ_A[n−1])，故为 n−1-Coisson 代数；de Rham–Chevalley 微分与括号相容 ⇒ 𝒞_A(Ω_A) 为 DG n−1-Coisson 代数；奇 Coisson 时 𝒞^{cois}(A) 为 Coisson 代数 | 1 段 |
| p.48 | n−1-Coisson 括号与愚蠢滤过相容；完备化 𝒞^{cois}(A):=lim← 𝒞_A(Ω_A[−n])/𝒞_A(Ω_A[−n])^{≥a} 为拓扑 (n−1)-Coisson 代数；谱为 Spec A 的「辛叶空间」 | 1 段 |
| p.48 | 1.4.19「哈密顿约化」：{I,I}⊂I ⇒ I 在 A/I 上以 Lie* 代数作用；B:=(A/I)^I；B 为 A/I 的 !-子代数并继承括号 {b₁,b₂}={b̄₁,b̄₂} mod I；α:L→A 时 B:=(A/α(L)A)^L；称 (B,{ }) 为 (A,{ }) 的哈密顿约化 | `\srcnum{1.4.19.}` |
| p.48 | 1.4.20「Coisson 模」：Coisson A-模 = A-模 M + τ_{{} }-作用（A 看作 Lie* 代数）τ^{(A)}_M∈P*_2({A,M},M)，为对 A-变元的导子；范畴 𝓜(A,{ }) | `\srcnum{1.4.20.}` |
| p.48 | 𝓜(A,{ }) ≅ 𝓜(A,Ω_A)，等价把 Ω_A-模 M 送到同一 M、τ^{(A)}_M 来自 d:A→Ω_A 的态射；𝓜(A,{ }) 带典范增广复合张量结构，记 𝓜(A,{ })^{*!} | 1 段 |
| p.48 | 1.4.21「BRST 约化（Coisson 版本）」首段：哈密顿约化的精细版本，1.4.26 中比较；以下默认 DG 超对象（范畴 𝒞𝓜^s，1.1.16 约定），A∈𝒞𝓜^s 时 h(A) 为超 k-模复形，k⊃ℚ | `\srcnum{1.4.21.}` |
| p.48 | 设 L,L′∈𝒞𝓜^s、∗-配对 ⟨ ⟩∈P*_2({L′,L},𝟏)；L[1]⊕L′[−1] 看作交换 Lie* 代数 | 1 段 |
| p.49 | 中心扩张 (L[1]⊕L′[−1])^♭=L[1]⊕L′[−1]⊕𝟏，换位子 =⟨ ⟩；𝒞l_c:=Sym^♭(L′[−1]⊕L[1])（1.4.18 例 (iii)；脚注 17）；Clifford Coisson 代数；额外 ℤ-分次 𝒞l^{(·)}_c：L[1]⊂𝒞l^{(−1)}、L′[−1]⊂𝒞l^{(1)} | 1 段 + 脚注 |
| p.49 | (i) 显然嵌入 Sym(L′[−1])、Sym(L[1])→𝒞l_c；乘积态射 Sym(L′[−1]⊕L[1])=Sym(L′[−1])⊗Sym(L[1])→𝒞l_c 为交换^!代数同构 | `\bditem{i}` |
| p.49 | (ii) Coisson 括号在 L′[−1]、L[1] 上为零；二者之间的 { } 配对等于 ⟨ ⟩ | `\bditem{ii}` |
| p.49 | (iii) 子对象 L⊗L′=L[1]⊗L′[−1]⊂𝒞l^{(0)}_c 为 Lie* 子代数；括号与 1.4.2 的结合^!代数结构一致；正规化 L[1]、L′[−1]⊂𝒞l^{(±1)}_c，伴随作用与 1.4.2 一致 | `\bditem{iii}` |
| p.49 | 简单引理的铺垫：A∈𝒞𝓜^s，Coisson 𝒞l_c-模 A⊗𝒞l_c；F_c:=L[1]⊂𝒞l_c 在 h(A⊗𝒞l_c) 中的中心化子，即伴随作用给出之 ψ 的核；F_c⊃h(A⊗Sym(L[1])) | 1 段 |
| p.49 | 引理 1.4.22：∗-配对 ⟨ ⟩ 非退化（1.4.2）⇒ F_c=h(A⊗Sym(L[1])) | `\srcnum{1.4.22.}` + `\bdhead{引理.}` |
| p.49 | 证明：h(A⊗𝒞l^{(a)}_c)=⊕h(A⊗Sym^n(L′[−1])⊗Sym^{n−a}(L[1]))；取 n 最大的非零分量 ν̄；χ:=ψ(ν) 送 L[1] 到 a−1 部分；χ̄ 与投影的复合；Leibniz 公式：χ̄ 在乘积映射下的像为 nν̄；ν∈F_c ⇒ χ=0 ⇒ nν̄=0 ⇒ n=0 | `\bdhead{证明.}` + □ |
| p.49 | 1.4.23：L 为 Lie* 代数，∗ 对偶 L^∘:=ℋom(L,𝟏) 存在，典范配对 ⟨ ⟩∈P*_2({L^∘,L},𝟏) 非退化（1.4.2）；L 在 L[1] 上的伴随作用给出 Lie* 代数态射 β:L→L⊗L^∘=L[1]⊗L^∘[−1]⊂𝒞l^{(0)}_c；视 β∈h(𝒞l^{(0)}_c⊗L^∘)；β̃_c∈h(𝒞l_c[1]) 为乘积映射下的像 | `\srcnum{1.4.23.}` |
| p.49 | A 为 Coisson 代数、α:L→A 为 Lie* 代数态射；分次 Coisson 代数 A⊗𝒞l_c；分次 Lie* 代数态射 (1.4.23.1) ℓ:L_†→A⊗𝒞l_c；L_† 为 1.1.16 的可缩 DG Lie* 代数，ℓ 的分量 ℓ^{(0)}=α+β、ℓ^{(−1)}:=复合 L[1]↪𝒞l^{(−1)}→A⊗𝒞l | 1 段 + `(1.4.23.1)`；脚注 17 属 p.49 |
| p.50 | 把 α 改写为 ᾶ∈h(A⊗L^{∘even})⊂h(A⊗𝒞l_c[1])；β̄ 为 β̃_c 在 𝒞l_c→A⊗𝒞l_c 下的像；(1.4.23.2) ϑ_c:=ᾶ+½β̄∈h(A⊗𝒞l_c[1])=Hom(k[−1],h(A⊗𝒞l_c)) | 1 段 + `(1.4.23.2)` |
| p.50 | 这是（经典）BRST 荷；其伴随作用是分次 Coisson 代数 A⊗𝒞l_c 上次数 1 的奇导子 d，称 BRST 微分 | 1 段 |
| p.50 | 命题 1.4.24：(i) {ϑ_c,ϑ_c}=0 ⇒ d²=0；记 DG Coisson 代数 (A⊗𝒞l_c,d) 为 𝒞_BRST(L,A)_c；(ii) ℓ 与微分交换 ⇒ DG Lie* 代数态射 (1.4.24.1) ℓ:L_†→𝒞_BRST(L,A)_c | `\srcnum{1.4.24.}` + `\bdhead{命题.}` (i)(ii) |
| p.50 | 称此为 ϑ 或 d 的 BRST 性质；(iii) ϑ_c 是使 [ϑ_c,ℓ^{(−1)}]=ℓ^{(0)} 的唯一偶零次元，d 是使 dℓ^{(−1)}=ℓ^{(0)} 的唯一次数 1 奇导子 | (iii) |
| p.50 | 证明：(i)(ii) 直接计算；(iii) 由下一引理给出；记 𝒟er_c 为 A⊗𝒞l_c 的 Coisson 导子分次 Lie 代数 | `\bdhead{证明.}` |
| p.50 | 引理 1.4.25：映射 h(A⊗𝒞l^{(a)}_c)→𝒟er^a_c→Hom(L[1],A⊗𝒞l^{(a−1)}_c)（前者为伴随作用，后者 δ↦δℓ^{(−1)}）当 a>0 时单 | `\srcnum{1.4.25.}` + `\bdhead{引理.}` |
| p.50 | 证明：(a) δℓ^{(−1)}=0 ⇒ δ 把 L^∘[−1]、A 分别送进 𝒞l^{(a+1)}_c、𝒞l^{(a)}_c 中的中心化子，由 1.4.22 为零 ⇒ δ=0；(b) 第一箭头的核在 L[1] 的中心化子中，由 1.4.22 当 a>0 时为零 | `\bdhead{证明.}` (a)(b) + □ |
| p.50 | 视作适当同伦范畴的对象：𝒞_BRST(L,A)_c 为 A 关于 α 的 BRST 约化；上同调为分次 Coisson 代数 H_BRST(L,A)_c；若 H^{>0}_BRST(L,A)_c=0 则约化是正规的，此时 BRST 约化为通常 Coisson 代数 H⁰_BRST(L,A)_c | 1 段 |
| p.50 | 1.4.26：与哈密顿约化比较；Ā:=A/α(L)A（交换^!代数）；A 上的 L-作用（经 α 与 Coisson 括号）给出 Ā 上的 L-作用；I 为 𝒞_BRST(L,A)_c 中 ℓ^{(−1)} 的像生成的 DG 理想；A⊗Sym(L^∘[−1])→A⊗𝒞l_c/I 满，核由 α(L) 生成；𝒞_BRST/I=Ā⊗Sym(L^∘[−1])；BRST 微分给出 A⊗Sym(L^∘[−1]) 上通常的 Chevalley 微分（1.4.10）⇒ DG 交换^!代数满态射 (1.4.26.1) 𝒞_BRST(L,A)_c↠𝒞(L,Ā) | `\srcnum{1.4.26.}` + `(1.4.26.1)` |
| p.51 | 取零次上同调得交换代数典范态射 (1.4.26.2) H⁰_BRST(L,A)_c→Ā^L；易见与 Coisson 括号相容 | 1 段 + `(1.4.26.2)` |
| p.51 | 1.4.27：𝓜 上的复合张量结构可编码为单个伪张量结构 𝓜^c（见 3.2）；把零散多重线性运算统一；对 I-族 L_i∈𝓜、M∈𝓜、S∈Q(I)（1.3.1）定义 (1.4.27.1) P^c_I({L_i},M)_S | `\srcnum{1.4.27.}` + `(1.4.27.1)` |
| p.51 | k-模 c-运算为 (1.4.27.2) P^c_I({L_i},M):=⊕_{S∈Q(I)}P^c_I({L_i},M)_S | `(1.4.27.2)` |
| p.51 | c-运算自然复合：J→I、J-族 K_j、φ∈P^c_I({L_i},M)_S、ψ_i∈P^c_{J_i}({K_j},M)_{T_i}；对 R∈Q(J)，R-分量当 R≰T、I 或 I 与 R 在 Q(T) 中不横截时为零；满足条件时 φ(ψ_i)_R=φ(γ_s)，γ_s:=⊗^{T_s}_{I_s,R_s}ψ_i∈P*_{R_s}({⊗_{j∈J_r}K_j},⊗_{i∈I_s}L_i)⊗(⊗_{t∈T_s}ℒie_{J_t})（脚注 19）；复合之积（脚注 20）；结合性留给读者 | 1 段（含注 18–20） |
| p.51 | 定义了 𝓜 上阿贝尔（1.1.7）伪张量结构 𝓜^c；P^c_I({L_i},M)^n:=⊕_{S∈Q(I,|I|−n)}P^c_I({L_i},M)_S（Q(I,m) 由商 I↠S、|S|=m 组成）为自然 ℤ-分次；P^c_I^{|I|}=Hom(⊗_I L_i,M)⊗ℒie_I、P^c_I^0=P*_I；嵌入与投影定义 P^!⊗ℒie→P^c→P*，与复合相容 ⇒ 伪张量函子 (1.4.27.3) 𝓜^!⊗ℒie→𝓜^c→𝓜^* | 3 段 + `(1.4.27.3)` |
| p.51 | 注：由 1.1.12，复合伪张量结构 𝓜^{*!} 由 𝓜^c 连同 P^c 上的 ℤ-分次唯一确定 | `\bdhead{注.}` |
| p.51 | 引理 1.4.28：𝓜^c 中的 Lie 代数 = 𝓜^{*!} 中无单位的 Coisson 代数 | `\srcnum{1.4.28.}` + `\bdhead{引理.}` |
| p.51 | 证明起：二元 c-运算 μ∈P^c_2(M) = 一对 (·,{ })，·∈Hom(M⊗M,M)、{ }∈P*_2(M)（脚注 21）；μ 的斜对称 = · 的对称 + { } 的斜对称；Jacobi 恒等式 ⇔ 三个（对应分次分量）恒等式 | `\bdhead{证明.}` 起 |
| p.52 | 三个恒等式（–）：⊗[ ] 的 Jacobi（由 1.1.10 即 · 的结合性）；{ } 的 Jacobi；{ } 通过 · 的导子作用；□ | `\begin{itemize}` 三项 + `\hfill$\square$` |

脚注：源文 17–21 共 5 条，全部译出（LaTeX 自动编号）：
17（p.49）下标 "c" 代表 coisson 或 classical；18（p.51）此处 T:=⊔T_i∈Q(J)；19（p.51）记号见 1.3.12；20（p.51）Lie 运算的复合是 ℒie_{I_s}⊗(⊗_{t∈T_r}ℒie_{J_t})→ℒie_{J_r} 一族映射的张量积，用到 T_r≃→I_s（横截性）；21（p.51）用等同 k→ℒie₂，1↦[ ]。

## 二、公式清单

带编号式 8 个，均 `equation*` + `\tag`，编号与源文逐字一致：

- (1.4.23.1) `\ell\colon L_\dagger\to A\otimes\mathcal{Cl}_c`
- (1.4.23.2) `\eth_c:=\tilde\alpha+\tfrac12\tilde\beta\in h(A\otimes\mathcal{Cl}_c[1])=\Hom(k[-1],h(A\otimes\mathcal{Cl}_c))`
- (1.4.24.1) `\ell\colon L_\dagger\to\mathcal{C}_{\mathrm{BRST}}(L,A)_c`
- (1.4.26.1) `\mathcal{C}_{\mathrm{BRST}}(L,A)_c\twoheadrightarrow\mathcal{C}(L,\bar A)`
- (1.4.26.2) `H^0_{\mathrm{BRST}}(L,A)_c\to\bar A^L`
- (1.4.27.1) `P^c_I(\{L_i\},M)_S:=P^*_S\Big(\Big\{\bigotimes_{i\in I_s}L_i\Big\},M\Big)\otimes\Big(\bigotimes_{s\in S}\mathcal{L}\mathrm{ie}_{I_s}\Big)`
- (1.4.27.2) `P^c_I(\{L_i\},M):=\bigoplus_{S\in Q(I)}P^c_I(\{L_i\},M)_S`
- (1.4.27.3) `\mathcal{M}^!\otimes\mathcal{L}\mathrm{ie}\to\mathcal{M}^c\to\mathcal{M}^*`

未编号的行内 / 行间式逐条照录，主要者：{ }∈P*₂({A,A},A)；d{ }=[d,d]∈P*₂({A,A},Ω_A)；{ }=Σ_{i∈I}{ }^∼_i；{ }^∼_j∈P*₂({A,A},A)；Sym^♭L；集合 𝔉(P)、𝔇(P)、(𝔡,c)；c(∇) 类公式不在本块；𝒞l_c:=Sym^♭(L′[−1]⊕L[1])；𝒞l^{(−1)}_c、𝒞l^{(1)}_c、𝒞l^{(0)}_c、𝒞l^{(±1)}_c；F_c=h(A⊗Sym(L[1]))；L^∘:=ℋom(L,𝟏)；⟨ ⟩∈P*₂({L^∘,L},𝟏)；β:L→L⊗L^∘=L[1]⊗L^∘[−1]⊂𝒞l^{(0)}_c；β̃_c∈h(𝒞l_c[1])；ℓ^{(0)}=α+β；ℓ^{(−1)}:L[1]↪𝒞l^{(−1)}→A⊗𝒞l；[ϑ_c,ℓ^{(−1)}]=ℓ^{(0)}；dℓ^{(−1)}=ℓ^{(0)}；h(A⊗𝒞l^{(a)}_c)→𝒟er^a_c→Hom(L[1],A⊗𝒞l^{(a−1)}_c)；Ā:=A/α(L)A；𝒞_BRST/I=Ā⊗Sym(L^∘[−1])；P^c_I({L_i},M)^n；Q(I,|I|−n)；P^c_I^{|I|}=Hom(⊗_I L_i,M)⊗ℒie_I。

公式逐条对页面图（p048–p054，1275×1650，150 dpi）核对：⊗ 的下标（_A、_{I_s}、_{J_r}、_{T_s}、_{I∖{j}}）、上标与装饰（\otimes^{T_s}_{I_s,R_s}、^{*!}、^{!}、^{(a)}、^{(−1)}）、花体（𝓜、𝓛ie、𝒞l、𝒞、𝒞ois、𝒞omu、𝒞𝓜）、粗体（𝟏）、分次上标 n 均已照录。

## 三、术语处理

冻结术语按 `术语表.tsv` 照用（chiral algebra 手征代数、Lie* algebra Lie*-代数、Lie* algebroid Lie*-代数胚、coisson algebra Coisson 代数、symmetric algebra 对称代数、derivation 导子、pseudo-tensor/compound tensor 伪张量/复合张量、torsor 主齐性空间 等）。首现处均给「中文（English）」。

本块新出现、术语表未收的处理（建议入表）：

| 英文 | 译法 | 备注 |
|---|---|---|
| compound Poisson bracket | 复合 Poisson 括号 | 首现给出英文 |
| coisson bracket | Coisson 括号 | Coisson 不译 |
| coisson algebra / n-coisson algebra | Coisson 代数 / n-Coisson 代数 | |
| odd / even coisson algebra | 奇 / 偶 Coisson 代数 | |
| Lie* A-algebroid | Lie* A-代数胚 | |
| commutative^! algebra | 交换^! 代数 | 感叹号上标保留 |
| symmetric^! algebra | 对称^! 代数 | |
| associative* algebra | 结合^! 代数 | 源文 associative\*（星号上标） |
| tensor category | 张量范畴 | |
| left adjoint | 左伴随 | |
| forgetting functor | 遗忘函子 | 「遗忘交换^!代数结构」函子 |
| Kostant–Kirillov bracket | Kostant–Kirillov 括号 | 人名保留 |
| Schouten–Nijenhuis bracket | Schouten–Nijenhuis 括号 | 人名保留 |
| twisted symmetric algebra | 扭对称代数 | 首现给出英文 |
| central extension | 中心扩张 | |
| super / DG super | 超 / DG 超 | |
| Hamiltonian reduction | 哈密顿约化 | 小写 hamiltonian 按专名处理 |
| ideal | 理想 | |
| Lie* algebra action | Lie* 代数作用 | |
| invariant (subobject) | 不变（子对象） | |
| quotient action | 商作用 | |
| coisson module | Coisson 模 | |
| augmented compound tensor structure | 增广复合张量结构 | |
| BRST reduction | BRST 约化 | BRST 不译 |
| BRST charge / differential | BRST 荷 / BRST 微分 | |
| classical BRST charge | （经典）BRST 荷 | |
| Clifford coisson algebra | Clifford Coisson 代数 | |
| centralizer | 中心化子 | |
| graded Lie algebra | 分次 Lie 代数 | |
| coisson derivation | Coisson 导子 | |
| injective | 单（射） | 「是单的」 |
| homotopy category | 同伦范畴 | |
| cohomology | 上同调 | |
| regular reduction | 正规约化 | 源文 regular；取「正规」而非「正则」以免与正则性混淆 |
| Chevalley differential | Chevalley 微分 | |
| surjective morphism | 满态射 | |
| pseudo-tensor structure | 伪张量结构 | |
| c operation | c-运算 | |
| composition of operations | 运算的复合 | |
| transversal | 横截 | |
| abelian pseudo-tensor structure | 阿贝尔伪张量结构 | |
| Lie algebra in 𝒞 | 𝒞 中的 Lie 代数 | |
| without unit | 无单位 | |
| associativity | 结合性 | |

## 四、与源文的不一致 / 存疑点

1. **p.46 漏字的配对**：源文作 "…and the canonical pairing ∈ P*_{A2}({Θ_A,Ω_A},A) is non-degenerate"，`∈` 前缺符号（疑为 ⟨ ⟩）。页面图确认源文如此，译文作「典范配对」而不擅自补符号。
2. **p.47 的 { }^∼_i**：源文为 { } 带波浪上标再加下标 i，用 `\{\ \}^{\sim}_i`；括注「⊗_{I∖{j}}A_i-线性延拓」中 `I∖{j}` 照源文。
3. **p.48 "B is a ! subalgebra of A/I"**：源文此处确有一个孤立的 `!`（页面图核对），疑为「交换^!-子代数」之误。译文照录为「$!$-子代数」，未改写、未加解释。
4. **p.48 的 𝒞𝓜^s**：源文为花体 CM 加上标 s（DG 超对象范畴，1.1.16 约定），译文用 `\mathcal{CM}^s`；同页 "A ∈ 𝒞𝓜^s" 与 "L, L′ ∈ 𝒞𝓜^s" 同。
5. **p.48 的 Ā 与 commutative^! 代数**：源文 "This is a commutative! algebra"（指 Ā=A/α(L)A）与 1.4.20 中 "considered as a plain commutative! algebra" 均带上标感叹号，译文统一作「交换^! 代数」。
6. **p.49 (iii) 的分次上标**：源文 𝒞l^{(-1)}_c、𝒞l^{(1)}_c、𝒞l^{(0)}_c 的括号随上标，译文用 `^{(...)}` 保留括号；`\mathcal{Cl}` 为花体（源文非 fraktur）。
7. **p.49 的 L_†**：源文此处为斜体 L 带 dagger，与 01-05 块的花体 𝓛_† 不同对象，译文用 `L_\dagger` 照录。
8. **p.50 的 ϑ（eth）与 d**：源文 BRST 荷记作 ϑ（eth，非 ∂、非 δ），微分记作 d，二者不同字母。译文用 `\eth_c` 与 `d` 严格区分；1.4.24 (iii) 中 "[ϑ_c,ℓ^{(−1)}]=ℓ^{(0)}"、"dℓ^{(−1)}=ℓ^{(0)}" 亦按源文分列。`\eth` 已随 amssymb 可用（编译验证通过）。
9. **p.50 引理 1.4.25 的 𝒟er^a_c**：源文上标 a（次数），非下标；译文 `\mathcal{D}\mathrm{er}^a_c`。
10. **p.50 证明 (a) 的语序**：源文 "it sends L°[−1] and A to the centralizer of L[1] in, respectively, A⊗𝒞l^{(a+1)}_c and A⊗𝒞l^{(a)}_c"（"in," 后接 respectively，语序倒装）。译文按语义排为「分别送到 … 在 A⊗𝒞l^{(a+1)}_c 与 A⊗𝒞l^{(a)}_c 中的中心化子」，无增删。
11. **p.50 的 Ā**：源文 "Set Ā := A/α(L)A"，译文用 `\bar A`；1.4.26 中 Ā^L 同上。
12. **p.51 的 P^c_I({L_i},M)^n**：源文的 n 为**上标**（PDF 文本层易误读为下标，已按页面图核实），译文用 `^n`；同页 "P^c_I^{|I|}"、"P^c_I^0" 亦为上标。
13. **p.51 的装饰张量积**：复合公式中源文用带上下标的张量号 ⊗^{T_s}_{I_s,R_s}ψ_i，译文原样保留为 `\otimes^{T_s}_{I_s,R_s}`。
14. **p.51 脚注 20**：源文该脚注内用 T_r（而非 T_s），虽与上下文 T_s 不一致，仍照录 T_r。脚注排在「张量积」与「其结合性留给读者验证」之间（源文该脚注记号即落在 "tensor product" 之后）。
15. **p.51 的 𝓜^{*!} 与 𝓜^!**：1.4.27 用 𝓜^! 与 𝓜^{*!} 两种记法（前者在 (1.4.27.3)、后者在注与 1.4.28），译文照源文区分。
16. **p.52 的项**：源文用三个以「–」起首的缩进项，译文用 `itemize` + `label=--`，语义与层次不变；`□` 置于末项行右端。
17. **页码标记**：`% [p.46]`…`% [p.52]` 依源文页分界插入。p.52 的正文起点（"symmetry of · and the skew-symmetry of { }"）是 p.51 句子的接续，本页无独立段落起首，故 `% [p.52]` 放在紧随其后的三项列表之前（与 01-05 的页标记体例一致：插在跨页处首个段落的开头）。
18. **块边界**：p.46 页脚的两条脚注（15 "Pairs (ℰ,∇) are rigid…"、16 "I.e., 𝔡 is a d_𝒞-derivation…"）属 1.4.17，已在 01-05 块译出，本块未重复收录；本块自 1.4.18 起，止于 1.4.28 证明末 □，未越入 1.4.29。

## 五、图表

本块无插图、无交换图，未使用 tikzcd，也无 `% DIAGRAM-MISSING`。(1.4.27.1) 中 `\bigotimes` 位于花括号内、下标 i∈I_s，(1.4.27.2) 的直和号下标 S∈Q(I)，均已用普通 `equation*` 排印，编译无 Overfull box 报警。

## 六、自检

- `\srcnum` 计数：11（1.4.18、1.4.19、1.4.20、1.4.21、1.4.22、1.4.23、1.4.24、1.4.25、1.4.26、1.4.27、1.4.28，= 任务书指标 11）
- 页标记：`% [p.46]` … `% [p.52]` 共 7 个（去重后仍为 46–52 共 7 个），= 任务书页数 7
- 编号公式：8 个 `\tag`，编号与源文逐一对应（1.4.23.1、1.4.23.2、1.4.24.1、1.4.26.1、1.4.26.2、1.4.27.1、1.4.27.2、1.4.27.3）
- 反斜杠：全部单写，无 Markdown 围栏（0 处 ` ``` `）、无 `\documentclass`、无 `\usepackage`、无 `\newcommand/\label/\ref/\cite/\input`
- 配平：花括号 324/324（差 0）；`$` 共 920 个（偶数）；`begin`/`end` 各 9 对（8 个 `equation*` + 1 个 `itemize`）
- 段落密度：11 个编号段落 + 全部无编号段落/注/例/练习/引理/证明均逐段对应，无合并、无省略
- 脚注：5 条全译（源文 17–21），编号交给 LaTeX 自动生成，不硬写
- 编译：`latex_look` 对 `源码/main.tex`（xelatex，2 passes）编译成功，输出 64 页，0 error；01-06 落在 PDF 第 42 页（SyncTeX：`01-06.tex:2 → page 42 y=378.4`）；告警仅 hyperref/Underfull/Overfull，无 "Missing character"、无未定义命令（`\eth`、`\mathcal{Cl}`、`itemize[label=--]` 均正常）
- 自检命令输出：`grep -c '\srcnum'` = 11；页标记去重 = 7；`grep -c '```'` = 0
- 中文字数：2330（CJK 汉字）
