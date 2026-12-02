# 校订报告 02-10（2.7.3–2.7.9　Tate 扩张）

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 范围：原书 p.120–127（PDF p.122–129）；源文 `bd_src/chunks_v2/02-10.txt`
- 译稿：`源码/chapters/02-10.tex`（160 行，29765 字节；`% [p.120]` 2.7.3 起，p.127 2.7.9 引理证明止）
- 对照材料：`bd_src/pages/p122.png`–`p129.png`（对 p123/p124/p125/p126 的关键公式另作局部放大核对）；`工程文件/术语表.tsv`；`工程文件/STYLE_GUIDE.md`

## 结论

**通过（P1 修 18 处／4 类；P2 修 4 处）。** 逐段、逐式对照原书页面图：7 个编号段落（2.7.3–2.7.9）与 16 个无编号小节（命题 3、引理 2、子引理 1、练习 2、注 2、证明 6）全部对应，编号无错位、无漏段；9 个带号公式（2.7.4.1、2.7.4.2、2.7.5.1–2.7.5.5、2.7.6.1、2.7.7.1）的 `\tag` 与原文一一对应，符号、正负号、左右方向经页面图逐条核对无误；16 个脚注（87–102）齐备。译文整体忠实，未发现命题、量词或函子方向的实质性误译。

问题集中在**记号的上标／下标层级**：译者把原书的 `·^l`、`·^r`、`\tilde·^l`、`Δ^{1=2}_*` 一律写成了下标形式（`·_l`、`·_r`、`\tilde·_l`、`Δ_{1=2*}`），另有一处 `Δ_*` 误作 `Δ^*`（推前与拉回方向相反）与两处 `\mathcal{C}omu_D(X)` 排印失当——共 4 类 18 处，已全部按页面图改正。另有 2 处页标记早置一段／一段落、1 处指代动词不当、1 处花体字形，作为 P2 一并修正。

改后以临时包装 `_rev0210.tex`（`\input{preamble}` + `\begin{document}\input{chapters/02-10}\end{document}`）xelatex 两遍编译：exit 0，6 页，`Missing character` 0，Overfull 0，Underfull 0。包装与中间文件已删除，`源码/` 未留多余文件。

## P1 修改清单（18 处）

### P1-1　原书 p.121（PDF p.123）　2.7.3：左右作用记号的上标误作下标（11 处）

- 原文（p.121 首段与第三段）：
```
... mutually commuting * pairings (left and right action) in ·^l ∈ P*_2({G_β,G^♮},G^♮)
and ·^r ∈ P*_2({G^♮,G_β},G^♮) ...
To define ·^l, consider the morphism ·_V ⊠ id_{V'} : G ⊠ V ⊠ V' → Δ^{1=2}_*(V ⊠ V')
... we get the morphism ~·^l : G ⊠ j_*j^*(V ⊠ V') → Δ^{1=2}_* j_*j^*(V ⊠ V')
... endomorphisms ḡ_i~·^l ... Now ·^l is the completion of ~·^l ...
One defines ·^r in a similar way ...
```
（`·` 上的 `l`、`r` 在底本中是**上标**，见 p122 页末 `·^l ∈ P^*_2(...)`、`·^r ∈ P^*_2(...)` 与 p123 页首 `To define ·^l`、`~·^l` 的排印。）

- 原译（行 22、27、29）：
```
$\cdot_l\in P^*_2(\{\mathcal{G}_\beta,\mathcal{G}^\natural\},\mathcal{G}^\natural)$ 与 $\cdot_r\in P^*_2(...)$
为定义 $\cdot_l$…… $\widetilde{\cdot}_l\colon …… \bar g_i\widetilde{\cdot}_l$…… 现在 $\cdot_l$ 就是 $\widetilde{\cdot}_l$……
以类似方式定义 $\cdot_r$。显然，$\cdot_l,\cdot_r$ 在……
```
- 改后：
```
$\cdot^l\in P^*_2(...)$ 与 $\cdot^r\in P^*_2(...)$
为定义 $\cdot^l$…… $\widetilde{\cdot}^{\,l}\colon …… \bar g_i\widetilde{\cdot}^{\,l}$…… 现在 $\cdot^l$ 就是 $\widetilde{\cdot}^{\,l}$……
以类似方式定义 $\cdot^r$。显然，$\cdot^l,\cdot^r$ 在……
```
- 依据：2.7.2（上一块）与本块均以 `·^l`、`·^r` 区分**左、右作用**；写成 `·_l` 后与 2.7.5 中 `·_V`（`G` 在 `V` 上的作用，底本确为下标 `V`）的记号体例相混，读者无法分辨哪个是作用方向标记。上标 `l`／`r` 是原书区分左右作用的唯一标记，属公式错误，非排印偏好。

### P1-2　原书 p.121（PDF p.123）　2.7.3：`Δ^{1=2}_*` 的上标 `1=2` 被压入下标（4 处）

- 原文：
```
·_V ⊠ id_{V'} : G ⊠ V ⊠ V' → Δ^{1=2}_*(V ⊠ V')。 Here ... and Δ^{1=2} is the diagonal embedding (x,y) ↦ (x,x,y)
... → Δ^{1=2}_* j_*j^*(V ⊠ V') ... ⊂ Δ^{1=2}_*(N_α)
```
（`1=2` 为**上标**，`*` 为**下标**。）

- 原译（行 27）：
```
$\to\Delta_{1=2*}(V\boxtimes V')$ …… $\Delta_{1=2}$ 是对角嵌入 …… $\to\Delta_{1=2*}j_*j^*(V\boxtimes V')$ …… $\subset\Delta_{1=2*}(N_\alpha)$
```
- 改后：
```
$\to\Delta^{1=2}_*(V\boxtimes V')$ …… $\Delta^{1=2}$ 是对角嵌入 …… $\to\Delta^{1=2}_*j_*j^*(V\boxtimes V')$ …… $\subset\Delta^{1=2}_*(N_\alpha)$
```
- 依据：`Δ^{1=2}` 是「把第 1、2 个因子等同」的对角嵌入，`1=2` 标明等同的是哪两个因子，底本排在上标位；`Δ_{1=2*}` 把上标压成下标后与 `Δ_*`（推前）的下标 `*` 粘连成 `1=2*`，记号本身失去可读性。

### P1-3　原书 p.122（PDF p.124）　2.7.5：`Δ_*` 误作 `Δ^*`（1 处，方向错）

- 原文：
```
The dual D-module V° equals F°_D where F° := F*ω_X, so j_*j^*(V ⊠ V°) = (j_*j^*F ⊠ F°)_D
and Δ_*(V ⊗ V°) = (j_*j^*(F ⊠ F°)/F ⊠ F°)_D.
```
- 原译（行 60）：
```
且 $\Delta^*(V\otimes V^\circ)=(j_*j^*(F\boxtimes F^\circ)/F\boxtimes F^\circ)_D$
```
- 改后：
```
且 $\Delta_*(V\otimes V^\circ)=(j_*j^*(F\boxtimes F^\circ)/F\boxtimes F^\circ)_D$
```
- 依据：等号左边是 `X` 上的 `V⊗V°` 经对角嵌入**推前**到 `X×X` 的对象（右边 `(…)_D` 支撑在对角线上），与同段 `Δ_*h(j_*j^*(V⊠V°)) = Δ_*j_*j^*(F⊠F°)`（行 70）、`Δ_*𝔤𝔩̄(V)^♭`（行 71）、2.7.4 的 `Δ_*ω_X` 同一用法；`Δ^*` 是拉回，方向相反，且 `V⊗V°` 在 `X` 上，`Δ^*` 无从作用。

### P1-4　原书 p.124（PDF p.126）　2.7.6：`𝒞omu_𝒟(X)` 排印失当（2 处）

- 原文（p.126）：
```
suppose we have A^ℓ ∈ 𝒞omu_𝒟(X), V,V' ∈ M(X,A^ℓ) ...
```
（首字母花体 `𝒞`，下标为花体 `𝒟`。）

- 原译（行 93、109）：
```
$R^\ell\in\mathcal{C}omu_D(X)$　　$A^\ell\in\mathcal{C}omu_D(X)$
```
- 改后：
```
$R^\ell\in\operatorname{Comu}_{\mathcal{D}}(X)$　　$A^\ell\in\operatorname{Comu}_{\mathcal{D}}(X)$
```
- 依据：`\mathcal{C}omu_D(X)` 会把 `D` 排成斜体变量、`omu` 排成斜体，与全书记号体系不符；本丛书 03-02 块（`03-02.tex:58`）对该对象的标准写法是 `\operatorname{Comu}_{\mathcal{D}}(X)=\operatorname{Comu}^{!}(X)`，此处按全书统一。（字形层面的花体 `𝒞` 与罗马 `C` 之别见「遗留疑点」第 1 条。）

## P2 修改（4 处）

### P2-1　页标记 `% [p.122]` 早置一段（原书 p.121/122 边界）

- 原译（改前第 43–44 行）：页标记紧接上一段之后、置于 `\srcnum{2.7.4.}` 之前，把 2.7.4 首段算作 p.122。
- 改后：`\srcnum{2.7.4.}` 仍在行 43，`% [p.122]` 下移至行 45，紧接 `Tate 扩张满足下述性质：`（行 46）之前。
- 依据：p124.png（印刷页 122）首行即 `The Tate extension satisfies the following properties:`；2.7.4 首段（「若 V 是向量 D_X-丛……」）实排于印刷页 121 页末，与 p123 上的脚注 88、89 同页。

### P2-2　页标记 `% [p.127]` 早置一段落（原书 p.126/127 边界）

- 原译（改前第 146–147 行）：页标记紧接上一段之后、置于 `\srcnum{2.7.8.}` 之前，把 2.7.8 与 2.7.9 首段算作 p.127。
- 改后：`\srcnum{2.7.8.}` 上移至行 146，页标记下移至行 156（2.7.9 引理证明中），紧接 `（即 $s^F_c$、$s^F_d$）` 之后（`）% [p.127]` 行末注释，吃掉换行，正文不产生空格）。
- 依据：源文 p.129 首行为 `defined as restrictions of s^F_c, s^F_d, and s'_c := …`，即页界落在该句 `（即 s^F_c、s^F_d）｜的限制给出` 之间；2.7.8 及其后一段「根据 2.7.7，Lie 代数……」实属印刷页 126。

### P2-3　原书 p.124（PDF p.126）　2.7.6：指代动词

- 原译（行 116）：`我们再次提到 3.8 中 $\mathcal{G}^\flat_A$ 的自然 Clifford 实现`
- 改后：`我们再次参见 3.8 中 $\mathcal{G}^\flat_A$ 的自然 Clifford 实现`
- 依据：原文 `again, we refer to 3.8 for a natural Clifford realization`；「提到」在中文里是「提及」，不是「参见」，指向读者去该处查证的语气弱。

### P2-4　原书 p.121（PDF p.123）　2.7.3 子引理证明：`𝒟iff(X)^*` 的首字母花体

- 原译（行 41）：`视为 $\mathrm{Diff}(X)^*$ 中的 Lie 代数`
- 改后：`视为 $\mathcal{D}\mathrm{iff}(X)^*$ 中的 Lie 代数`
- 依据：p123 页面图该处首字母为花体 `𝒟`（`𝒟iff(X)*`），与同句的 `Diff(F,F)_X`（罗马）并非同一字体；本块按页面图恢复。

## 遗留疑点（5 处，均非数学错误）

1. **下标 `_D` 与花体 `_\mathcal{D}` 未统一**：原书区分花体 `𝒟`（微分算子层／`𝒟`-模的 `𝒟`）与罗马 `D`（如 `F_D = F⊗_{𝒪_X}𝒟_X` 的 `D` 表示「诱导 D-模」）。本块 `(j_*j^*F⊠F°)_D`、`F°_D`、`\mathrm{Diff}(F,F)_D`、`\mathcal{D}^{\mathrm{Lie}}_D`、`\mathrm{gr}\,\mathcal{D}_D` 等处的下标，译文一律用罗马 `D`。这与全书其他块的既有写法一致（02-06 等亦如此），故未擅改；若统稿决定区分，需全书统一替换。
2. **`D^{Lie}` 的字形**：原书 p.123 作斜体 `D^{Lie}_𝒟`（`D` 为斜体、下标花体 `𝒟`），译文作 `\mathcal{D}^{\mathrm{Lie}}_D`。数学对象相同（把 `𝒟 = 𝒟_X` 视为 Lie 代数），属字形层面偏差，未改。
3. **`I^\ell := \operatorname{Ker}(A^\ell\otimes_{A^\ell}A^\ell\to A^\ell)` 的 ⊗ 下标**：p.126 页面图该处行末只有 `⊗`，下标在扫描图上不可辨；译文按上下文补 `\otimes_A`（张量确实取在 `A` 上），属合理补足，保留待核。
4. **`gr 𝒟_𝒟 = ⊕_{n≥0} Θ^{⊗n}_X 𝒟` 末尾的 `𝒟`**：页面图上该符号位于 `Θ^{⊗n}_X` 的基线与下标之间，无法判定是独立因子还是 `Θ` 的下标；译文作独立因子 `\Theta_X^{\otimes n}\mathcal{D}`，两种读法数学上等价，未改。
5. **底本疑误照录**：2.7.4(ii) 「It comes from the transposition of the multiples symmetry of (2.7.2.2)」，`multiples` 疑为 `multiple`／`multiplication` 之误，译文照录为「多重对称性的转置」。建议在勘误表中登记。

## 覆盖率

- 编号段落：**7/7**（2.7.3、2.7.4、2.7.5、2.7.6、2.7.7、2.7.8、2.7.9），`\srcnum` 7 个，与原书一一对应。
- 无编号小节：**16/16**——命题 3（2.7.3 命题、2.7.5.4、2.7.5.5）、引理 2（tr 是中心态射；2.7.9 引理）、子引理 1（`𝔤𝔩(𝒟_X^n)` 完满）、练习 2（2.7.5 的 (i)(ii)、2.7.7 末）、注 2（2.7.8 后、2.7.9 后）、证明 6（上述命题 3、引理 2、子引理 1 各附证明）；`\bdhead` 计 16 个，`\bditem{i}` 4 个（2.7.4 的 (i)(ii)、2.7.5 练习的 (i)(ii)），与源文逐项对应。
- 页标记：**8/8**（`% [p.120]`–`% [p.127]`）。其中 p.122、p.127 两个原早置，已按印刷页重排（P2-1、P2-2）；其余 6 个位置与原书一致。
- 脚注：**16/16**（87–102；85、86 的锚点在 2.7.2，属 02-09 块，本块未重复，译文已在该处留注释说明）。
- 带号公式：**9/9**（2.7.4.1、2.7.4.2、2.7.5.1、2.7.5.2、2.7.5.3、2.7.5.4、2.7.5.5、2.7.6.1、2.7.7.1）。
- 额外核对的行间公式：2.7.3 的 `𝒢^♮_α := Δ^!(j_*j^*(V⊠V')/N_α)`、`𝒢^♮ := lim 𝒢^♮_α`、`𝒢^♮_0 := Ker π → ω_X`；2.7.4 推出图 `0→Δ_*ω_X→𝔤𝔩(V,𝔽)^♭→𝔤𝔩(V,𝔽)→0`；2.7.5 的 `\mathrm{Diff}(F,F)_X \xrightarrow{\sim}(j_*j^*F⊠F°)/F⊠F°` 与 `0→F⊠F°→j_*j^*F⊠F°→\mathrm{Diff}(F,F)_X→0`、练习 (i) 的 `s_t`、2-余循环 `(-1)^{m+1}\frac{m!n!}{(m+n+1)!}f^{(m+n+1)}(t)g(t)dt`、`(j^2-j+6^{-1})f'''g\,dt`、`\frac{1}{12}f'''g\,dt`；2.7.5.5 的 `Θ^{2(6j^2-6j+1)}_𝒟`；2.7.7.1 的 `0→k→\operatorname{Hom}_c(F,F)\oplus\operatorname{Hom}_d(F,F)\xrightarrow{\alpha-\beta}\operatorname{Hom}_f(F,F)→0`；2.7.8 的 `s_c+s_d\colon\mathfrak{gl}_c(F)\times\mathfrak{gl}_d(F)\to\mathfrak{gl}(F)^\flat`。

## 核对记录

- **公式**（逐页对照 p122–p129，p123/p124/p125/p126 另作局部放大）：除上述 18 处记号错误外，`\boxtimes`／`\otimes` 用法、`j_*j^*` 的上标、`p_1/p_2` 的左右、`\Delta^!` 与 `\Delta_*` 的区分、`(-1)^{m+1}` 的符号、`j^2-j+6^{-1}` 与 `\frac{1}{12}` 的系数、`g-1` 的亏格项、`\operatorname{tr}_{P/P'}` 的下标，均与底本一致。
- **⊠ 与 ⊗**：`\boxtimes` 47 处、`\otimes` 41 处；凡外部张量（`V\boxtimes V'`、`F\boxtimes F°`、`A\boxtimes B`、`[\mathcal{D}_X]^{\boxtimes2}`）一律 `\boxtimes`，凡模／标量张量（`\otimes_{\mathcal{O}_X}`、`\otimes_{A^\ell}`、`V\otimes V^\circ`、`\Theta_X^{\otimes n}`、`F\otimes\mathcal{D}_X`）一律 `\otimes`，与原书 ✔ 对应，未发现混用。
- **术语**：Tate 扩张、中心扩张、余循环、余不变量、滤过、留数、抛物、c-格／d-格（术语表 `lattice → 格`）、pro-、Tate 向量空间均按表；`Lie^*`、`D`、`\mathcal{D}_X`、`étale`、`Clifford`、`Virasoro`、`Kac-Moody`、`Grothendieck`、`Baer`、`Bernstein–Shvartsman` 按体例保留原文；本块无新术语首现需括注。
- **英文残留**：正文仅剩固定词与人名（Tate、Lie、Clifford、Virasoro、Kac-Moody、Grothendieck、Baer、[BS] 等）；唯一的整句英文在行 24 的 `%` 注释中（说明脚注 85/86 归属 02-09），不参与排版。
- **机械**：`\srcnum` 7、`\tag` 9、`\bdhead` 16、`\bditem` 4、`\footnote` 16、页标记 8；`$` 1136（偶）、花括号净差 0、`\begin`/`\end` 9 对；无 `\label`／`\ref`、无 `\TODO`、无手写脚注编号。
- **编译**：临时包装 `_rev0210.tex`，xelatex 两遍 exit 0，6 页；`Missing character` 0、Overfull 0、Underfull 0。包装与 `.aux/.log/.pdf` 已删除。
