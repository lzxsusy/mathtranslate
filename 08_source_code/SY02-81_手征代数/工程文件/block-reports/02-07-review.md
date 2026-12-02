# 校订报告 02-07（2.5.7–2.5.10：Lie! 余代数 vs Lie* 代数、ω-扩张、Kac–Moody 与 Virasoro 扩张）

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 范围：原书 p.99–p.106（PDF p.101–p.108）；源文 `bd_src/chunks_v2/02-07.txt`（494 行，8 页）
- 译稿：`源码/chapters/02-07.tex`（174 行；`% [p.99]` 2.5.7 起，p.106 2.5.10 末段“fulfills the promise made in (c) above”止）
- 对照材料：`bd_src/pages/p101.png`–`p108.png`；`工程文件/术语表.tsv`；`工程文件/STYLE_GUIDE.md`

## 结论

**通过（已修 5 处：P1 1 处，P2 4 处）。** 逐段、逐式对照原书页面图核对：4 个编号段落（2.5.7–2.5.10）与 16 个无编号小节（引理×3、证明×3、例×2、注/Remarks×6、推论×1、定义×1）全部对应，编号无错位；22 个 (i)(ii)(a)(b) 小项齐备；5 个带号公式与 13 个脚注（58–70）逐一核对，符号、上下标、正负号、左右方向均与底本一致。数学内容（假设与结论、量词、作用方向、对偶方向、推出/拉回方向）未发现 P1 错误；1 处 P1 属**页标记切分错位**（p.105 页首整句被算进 p.104）。未发现 ⊠/⊗ 混用（11 处 `\boxtimes` 均对应底本 ⊠）。改后 xelatex 编译通过：6 页，Overfull 0，Missing character 0。

## P1 修改清单（1 处）

### P1-1　原书 p.105 页首（PDF p.107）　`% [p.105]` 页标记错位一整句

- 原文（p.105 页首，紧接页眉）：
```
L^s one should choose (locally) a square root L^{⊗1/2}; then L^s = L^{⊗1/2} ⊠ L^{⊗1/2}|_{X^(n)}.
If Θ_X acts on L, then L^s is a (σ, Θ_X)-equivariant line bundle.
```
- 原译（行 141 整段注，行 143 页标记，行 144 起 (b)）：
```
…于是 $X$ 上的线丛 $\mathcal{L}$ 给出 $X^{(n)}$ 上的 $\sigma$-等变线丛 $\mathcal{L}^{\mathfrak{s}}$。为构造 $\mathcal{L}^{\mathfrak{s}}$，应当…（整段注结束）

% [p.105]
(b) 我们将对 $n=2$ 用 (a) 来构造 …
```
- 改后（行 141–143）：
```
…于是 $X$ 上的线丛 $\mathcal{L}$ 给出 $X^{(n)}$ 上的 $\sigma$-等变线丛 $\mathcal{L}^{\mathfrak{s}}$。为构造
% [p.105]
$\mathcal{L}^{\mathfrak{s}}$，应当（局部地）选取平方根…
```
- 依据：原书 p.105 的页首正落在 “To construct” 与 “L^s one should choose…” 之间（跨页断句），而原译把整句“为构造 L^s…”留在标记之前，等于把 p.105 的第一句算进 p.104。本块其余 7 个标记都按“页首所在句/短语处切分”（`% [p.103]` 切在“它与 JG-作用交换”前、`% [p.104]` 切在“h(A^ℓ_1⊗R)→h(R) 的核”前），此处应同样处理。只搬动标记，不动一个字，页数仍为 8，`\srcnum`/`\tag` 不受影响。

## P2 修改（4 处）

| # | 页码 | 原文 | 原译 | 改后 |
|---|---|---|---|---|
| 1 | p.99（行 8） | because of their connection with chiral algebras | 因为它们与手征代数（chiral algebra）的联系。 | 因为它们与手征代数（chiral algebra）有联系。 |
| 2 | p.101（行 55） | one has a canonical isomorphism Hom_{D_X}(K^ℓ,R^ℓ)=Sympl(R^ℓ) functorial in the D_X-algebra R^ℓ | 此外，有关于 $\mathcal{D}_X$-代数 $R^\ell$ 是函子的典范同构 … | 此外，典范同构 … 对 $\mathcal{D}_X$-代数 $R^\ell$ 具有函子性。 |
| 3 | p.102（行 78） | the only non-zero components of the action … are [ , ]_{g_D} and φ̃_D | 的唯一非零分量是 … | 的仅有的非零分量是 … |
| 4 | p.104（行 129） | an action of Aut(JF) that integrates the adjoint action of g(F)_D on g(F)^κ_D | （该作用积分 $\mathfrak{g}(\mathcal{F})_\mathcal{D}$ 在 … 上的伴随作用） | （该作用以 … 的伴随作用为无穷小作用） |

- 第 1 条：“because of their connection with…”原译作“因为…的联系”，句子缺谓语（“联系”悬空），补“有”即成语。
- 第 2 条：原译“有关于 R^ℓ 是函子的典范同构”把 functorial in R^ℓ 直搬成“关于…是函子的”，不成句；改为“典范同构 … 对 R^ℓ 具有函子性”，语义不变。
- 第 3 条：分量恰有两个（[ , ]_{g_D} 与 φ̃_D），“唯一…是 A 与 B”自相矛盾；改“仅有的…是 A 与 B”。
- 第 4 条：integrates 在此是“群作用是该李代数作用的积分/以之为无穷小作用”，原译“积分”在中文默认微积分义，易误读为对作用做积分；改为“以…伴随作用为无穷小作用”，与 2.5.9 中 “the corresponding action of Lie(JG)=g_D coincides with the action we defined previously”一句衔接一致。

## 遗留疑点（4 处）

1. **原书 p.99 的两处笔误，译文未照录（静默修正）**：(a) 引理 (b) 印作 “corresponds to some Lie* **coalgebra**”，但 (c) 与全段语境均作 Lie* algebra，且 Lie* coalgebra 无定义；(b) 同页 “V(N^ℓ)(R^ℓ) = Hom(**L**^ℓ, R^ℓ)” 中 L^ℓ 应为 N^ℓ。译文分别作“Lie* 代数”“N^ℓ”。若编委会要求严格照录，需回退，但回退后 (b) 与 (c) 自相矛盾。
2. **原书 p.104 注 (i) 脱排一个 ⊗**：底本印作 “Ω¹_{Y/X}⊗g(F)ω”，按公式语义应为 Ω¹_{Y/X}⊗g(F)⊗ω（该联络取值于 Ω¹_{Y/X}⊗g(F)⊗ω）。译文补作 ⊗ω，属修补；若坚持照录可删。
3. **记号体系与底本的差别（有意细化，未改）**：底本对 P(L)、P^κ、P*、P(λ) 一律用花体 𝒫；译文把 Virasoro 的 ω^⊗2-扭子与 𝒪_X-模扩张写作 𝔓(λ) 与 𝒫(λ) 以示区别（p.105 (ii) 同句内二者并出，底本靠上下文区分）。属为消歧而作的细化，待统稿裁定。
4. **条目编号未用 `\bditem`**：全块 22 个 (i)(ii)(a)(b) 小项写作行首括号文本（渲染为不缩进换行），未用 `\bditem`。02-03、02-06、02-08 用 `\bditem`，02-01、02-02、02-04、02-05 与本块不用，全书不统一；本块按邻近块保持原样，未动。

## 覆盖率

- 编号段落：**4/4**（2.5.7、2.5.8、2.5.9、2.5.10）。
- 无编号小节：**16/16**——p.99 引理+证明；p.100 例（2.5.6(b)(i) 的标准 Lie* 结构）、例（辛簇）；p.102 注（Θ_X 的作用）；p.103 引理（A_1）+证明、推论；p.104 注 (i)(ii)；p.105 注（截面 s）、注（Baer 和）、定义（Virasoro）、注（完美性）、引理（Θ♭_D(ν) 与 −2 倍）+证明；p.106 注 (i)(ii)。
- 小项：**22/22**（2.5.7 的 (i)–(v) 5 个；p.99 引理 (a)(b)(c) 3 个；p.103 证明 (i)–(iii) 3 个；p.104 注 (i)(ii) 2 个；2.5.10 的 (a)(b)(c) 3 个与 (b)(i)(ii) 2 个；p.104 分裂性质 (a)(b) 2 个；p.106 注 (i)(ii) 2 个）。
- 页标记：**8/8**（`% [p.99]`–`% [p.106]`），切分位置与原书页首一致（p.105 为本次修正）。
- 脚注：**13/13**（58–70，连续无缺；59 原书锚在“section of⁵⁹”，译文按体例移置句末）。
- 带号公式：**5/5**（2.5.7.1、2.5.7.2、2.5.9.1、2.5.9.2、2.5.9.3），`\tag` 与原文编号一一对应；本块所有行间公式均带号，无未编号 display。
- 额外核对的行内公式：Example 的 ∑_{i,j}∂_i⊗((1⊗dx_j)∧(∂_j⊗dx_i)) 与 g*⊗Λ²g*⊂g*⊗Λ²(Dg*)；K^ℓ=Coker(𝒟Λ²Θ→𝒟Θ) 与 K^ℓ−∼→Ker(𝒟O→O_X)；Stab_ν=Ker(Θ_D→Ω²_D)=Ker(Ω¹_D→Ω²_D)=Im a；s(f)(x,y)=f(x)+½f′(x)(y−x)+¼(f″−f′²/f)(y−x)²+…；Θ^♭_D(ν)=−2·Θ^♭_D(λ)；λ^{⊗m}=(ω^{⊗m/2}⊠ω^{⊗m/2})(mΔ)/((m−3)Δ) 与 m𝔓↪Diff(ω^{⊗1−m/2},ω^{⊗m/2})；(f(t)∂_t)(ρ_t)=1/12 f‴(t)dt² 与末段 1/12 f‴(t)g(t)dt。

## 核对记录

- **公式**（逐页对照 p101–p108）：(2.5.7.1) `{Lie! coalgebras}° → {Lie k-algebras in AffSch_D(X)}`；(2.5.7.2) `M(X,N^ℓ) −∼→ M(X,N°)`；(2.5.9.1) `g(a+ν)=Ad_g(a)+κ((g^{-1}dg,a)+ν)`；(2.5.9.2) `α_P:P^κ→P*`；(2.5.9.3) `α_κ:g(F)^κ_D→A_1`；以及 `P*_2({L,L},L^♭)−∼→P*_2({L^♭,L^♭},L^♭)`、`φ̃([a,b],c)=φ̃(a,[b,c])−φ̃(b,[a,c])`、`φ̃(a,b)+φ̃(b,a)=dκ(a,b)`、`d^κ_{∇^v}s_{∇^h}(a)=s_{∇^h}d_{∇^v}(a)−(∇^v_Conn(∇^h),a)`、`s_{∇_R+ψ}(a)=s_{∇_R}(a)−κ(ψ,a)`。以上均与底本一致。
- **上下标**：`Res¹/Res²` 与 `Res^i_D` 确为上标（p.107 放大核对）；`𝒥^a`（理想层）确为花体 𝒥，非 I（p.106 放大核对：“filtration 𝒥^a E”、“E/𝒥E”）；`𝒪*_X ← 𝒪*_{X^(n)}` 为单左箭头，译文 `\leftarrow` 正确。
- **⊠ 与 ⊗**：`\boxtimes` 11 处（行 141 的 `f⊠f|_{X^(n)}` 与 `L^{⊗1/2}⊠L^{⊗1/2}|_{X^(n)}`；行 164 的 `ω_X⊠ω_X(3Δ)`、`ω_X⊠ω_X(∞Δ)`、`ω_X⊠ω_X(Δ)`；行 171 的 `ω^{⊗m/2}⊠ω^{⊗m/2}` 与 `j_*j^*ω^{⊗m/2}⊠ω^{⊗m/2}`），与原书 ⊠ 一一对应；张量积与 `⊗_{𝒪_X}`、`⊗_{𝒟_X}` 一律 `\otimes`，无混用。
- **术语**：主齐性空间（torsor 首现括注，行 96）、余循环（cocycle）、射影联络（projective connection）、中心荷（central charge）、Picard 群胚（groupoid）、稳定化子（stabilizer）、刚性的（rigid）、完美的（perfect）、Baer 和（Baer sum）、主符号（principal symbol）、海森堡（Heisenberg）、仿射 Kac–Moody、jet 保留——均按术语表。
- **英文残留**：正文除固定术语与首现括注外无整段英文；括注共 5 个且各出现一次（torsor、symplectic variety、comodule、chiral algebra、Lie! coalgebra），无重复括注。
- **机械**：`\srcnum` 4、`\bdhead` 16、`\tag` 5、`\footnote` 13、页标记 8、`$` 1512（偶）、花括号净差 0、`\begin`/`\end` 5 对（equation*）、无 `\label`/`\ref`/`\cite`/`\TODO`。
- **编译**：临时包装 `C:\Users\admin\Downloads\_t_0207.tex`（`\input` 绝对路径的 `preamble` 与 `chapters/02-07`），xelatex 两遍 exit 0，6 页；`Missing character` 0；Overfull 0；Underfull 0。6 页全部渲染目检（改动页 p.99/p.101/p.102/p.104/p.105 逐一确认），版式正常。包装与中间文件已删除，未在 `源码/` 留下多余文件。
