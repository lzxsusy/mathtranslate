# 校订报告 02-04（2.2 复合张量结构 · 2.3 D_X-概形）

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 范围：原书 p.76–84（PDF p.78–86）；源文 `bd_src/chunks_v2/02-04.txt`
- 译稿：`源码/chapters/02-04.tex`（214 行；`% [p.76]` 2.2.15 起，p.84 2.3.11 证明止）
- 对照材料：`bd_src/pages/p078.png`–`p086.png`；`工程文件/术语表.tsv`；`工程文件/STYLE_GUIDE.md`

## 结论

**通过（已修 6 处：P1 1 处，P2 5 处）。** 逐段、逐式对照原书页面图核对：17 个编号段落（2.2.15–2.2.20、2.3.1–2.3.11）与 19 个无编号小节（注/引理/证明/定理；引理与证明合并计为 12 个小节）全部对应，编号无错位；12 个带号公式的符号、上下标、正负号、左右方向逐一核对无误；8 处 `\boxtimes` 与原书 ⊠ 用法一致，未发现 ⊠/⊗ 混用；7 个脚注（35–41）齐备。数学内容方面只有 1 处 P1：2.2.17 起句的配对符号在底本中脱排，译文照录后句子不成句（见下）。改后 xelatex 编译通过：7 页，0 缺字，0 Overfull，2 处 Underfull（长公式行内松排，非错误）。

## P1 修改清单（1 处）

### P1-1　原书 p.77（PDF p.079）　2.2.17 起句：配对符号脱漏

- 原文（底本此处亦无 ⟨⟩，系排版脱漏）：
```
The canonical pairing ∈ P*_2({V°,V},ω_X) together with the trace morphism
tr : RΓ_DR(X,ω_X) → k[−n] yields a canonical pairing
```
- 原译（行 34）：
```
典范配对 $\in\mathcal{P}^*_2(\{V^\circ,V\},\omega_X)$ 与迹态射 $\operatorname{tr}:R\Gamma_{DR}(X,\omega_X)\to k[-n]$ 一起给出典范配对
```
- 改后（行 34）：
```
典范配对 $\langle\,\rangle\in\mathcal{P}^*_2(\{V^\circ,V\},\omega_X)$ 与迹态射 $\operatorname{tr}:R\Gamma_{DR}(X,\omega_X)\to k[-n]$ 一起给出典范配对
```
- 依据：2.2.16 同一对象写作 `⟨ ⟩ ∈ P^*_2({M°,M},ω_X)`（行 23），本句的“典范配对”正是 `P^*_2` 中的元素；缺符号后中译读作“典范配对 ∈ P^*_2”，主语与关系词粘连，句义不成立。补 ⟨⟩ 只是补出被脱排的符号，不改变数学内容；`\tag{2.2.17.1}` 及后续引理、证明均不受影响。

## P2 修改（5 处）

| # | 页码 | 原文 | 原译 | 改后 |
|---|---|---|---|---|
| 1 | p.77 脚注 38 | profinite-dimensional vector space | 射有限维向量空间 | 投射有限维向量空间 |
| 2 | p.80 2.3.2 等 4 处 | quasi-coherent as O_X-modules | 作为 $\mathcal{O}_X$-模拟凝聚 | 作为 $\mathcal{O}_X$-模为拟凝聚 |
| 3 | p.76 2.2.15 | carries two commuting right D_X-actions | 带有两个交换的右 $D_X$-作用 | 带有两个彼此交换的右 $D_X$-作用 |
| 4 | p.78 2.2.18 | the canonical morphism h(M°) → h^!(M) of augmentation functors | 以及增广函子的典范态射 | 以及增广函子之间的典范态射 |

- 第 1 条（行 43 脚注）：“profinite-dimensional”=有限维空间的逆向极限，“射有限维”不成词，改为“投射有限维”。
- 第 2 条（行 128、157×2、164，共 4 处）：原译“$\mathcal{O}_X$-模拟凝聚”是“模”+“拟凝聚”连排所致，字面易读成“模拟凝聚”；改为“作为 $\mathcal{O}_X$-模为拟凝聚”。译者报告（`02-04-report.md:122`）曾把该短语列为“暂定、待统稿补录术语表”，本改动即统稿建议，见“遗留疑点”第 2 条。
- 第 3 条（行 12）：中文“两个交换的右 D_X-作用”中的“交换”可被读成“交换性”，补“彼此”限定，语义与原书 commuting 一致。
- 第 4 条（行 53）：原句“以及增广函子的典范态射 h(M°)→h^!(M)”缺“之间”，易误读为“增广函子（本身）的典范态射”；补出后指向 h 与 h^! 两个函子之间的态射。

### P2-5　原书 p.84（PDF p.086）　2.3.11 证明末段：句子粘连、主语错位

- 原文：
```
for Li, M ∈ M(X,Aℓ) the above adjunction identifies the descent data
with operations ψ ∈ P*_{A I}({Li}, Bℓ⊗M) whose composition with the two arrows
Bℓ⊗M ⇉ Bℓ⊗Bℓ⊗M, b⊗m ↦ b⊗1⊗m, 1⊗b⊗m, coincide.
```
- 原译（行 214）：
```
与运算 $\psi\in\mathcal{P}^*_{A\,I}(\{L_i\},B^\ell\otimes_{A^\ell}M)$ 等同起来，而这些运算与两个态射 $B^\ell\otimes_{A^\ell}M\rightrightarrows B^\ell\otimes_{A^\ell}B^\ell\otimes_{A^\ell}M$，$b\otimes m\mapsto b\otimes1\otimes m,\ 1\otimes b\otimes m$，的复合互相重合。
```
- 改后（行 214）：
```
与满足如下条件的运算 $\psi\in\mathcal{P}^*_{A\,I}(\{L_i\},B^\ell\otimes_{A^\ell}M)$ 等同起来：$\psi$ 与两个态射 $B^\ell\otimes_{A^\ell}M\rightrightarrows B^\ell\otimes_{A^\ell}B^\ell\otimes_{A^\ell}M$（$b\otimes m\mapsto b\otimes1\otimes m$ 与 $b\otimes m\mapsto1\otimes b\otimes m$）的复合相同。
```
- 说明：原译“运算与态射的复合互相重合”把“ψ 与两个态射复合所得结果相同”压缩成一句主谓不明的话（“运算……的复合”可被读成复合的对象是运算），且两个箭头被逗号串在一处；改为“满足如下条件……：ψ 与两个态射……的复合相同”，数学内容（ψ 经两箭头拉回一致，即下降数据）不变。

## 遗留疑点（4 处）

1. **P1-1 的 ⟨⟩ 是校订补出的**（原书 p.77 §2.2.17 首句脱排）。若编委会坚持“严格照录底本”，需回退该处；但回退后该句在中文里不成句。建议保留补正并在勘误表中登记“原书 p.77 2.2.17 首句漏排 ⟨⟩”。
2. **术语表建议补录**：`quasi-coherent as O_X-module → 作为 O_X-模为拟凝聚`（原译者报告列为暂定项）。本块 4 处已按此统一；若术语表另定写法，需全书同步替换。
3. **`\text{\text{\text{é}t}}` 三重嵌套**（行 128、155、164 共 6 处；02-03、02-05、03-01 等全书多处同样写法）。编译无碍，但属冗余嵌套，宜全书统一为 `\text{ét}`。因牵涉多块且非本块错误，未擅改。
4. **两处底本自身的小瑕疵，照录未改**：(a) 2.2.15 末式 `\underline{\operatorname{Hom}}(K,M\otimes D_X)\otimes D_X`（行 17），第二个 ⊗ 底本即无下标；(b) 2.2.18 注首行 `\otimes^!_I`（行 55），扫描件上 I 下标几不可辨、源文本层无 I，译文按 2.2.12 记号补 I，如判定误加可删。

## 覆盖率

- 编号段落：**17/17**（2.2.15、2.2.16、2.2.17、2.2.18、2.2.19、2.2.20、2.3.1–2.3.11）。
- 无编号小节：**19/19**（分计注/引理/证明/定理；引理与证明合并计为 12 个小节）：2.2.16 注(i)(ii)；2.2.17 引理+证明+注；2.2.18 注；2.2.19 引理+证明；2.2.20 引理+证明；2.3.1 注；2.3.3 引理+证明+注；2.3.6 定理+证明；2.3.9 引理+证明；2.3.11 引理+证明。
- 页标记：**9/9**（`% [p.76]`–`% [p.84]`，分页位置与原书一致；2.3 节标题在原书 p.79 页末，译文 `\section` 位置相应）。
- 脚注：**7/7**（35–41；33、34 属 02-03 块，未重复）。
- 带号公式：**12/12**（2.2.15.1、2.2.16.1、2.2.17.1、2.2.17.2、2.2.19.1、2.2.20.1、2.3.1.1、2.3.2.1、2.3.2.2、2.3.3.1、2.3.11.1、2.3.11.2），`\tag` 与原文编号一一对应。
- 额外核对的无编号行间公式：2.2.15 复合式；2.2.18 注五步等同链；2.2.19 证明中 Tr 构造与两个 Hom 式；2.2.20 证明的 `\Delta^{(I)}_*M/\Delta^{(I)}_*M_\xi`；2.3.9 证明的二式同构；2.3.11 伴随方向 `f^*` / `f_\cdot`。

## 核对记录

- **公式**（逐页对照 p078–p086）：2.2.15 `\mathcal{H}om^*(L,M)=\underline{\operatorname{Hom}}_{D_X}(L,M\otimes_{\mathcal{O}_X}D_X)`、`\varepsilon\in\mathcal{P}^*_2`、`c` 的复合式（末项 `\otimes D_X` 底本即如此）；2.2.16 `M^\circ=\underline{\operatorname{Hom}}_{D_X}(M,\omega_X\otimes D_X)`、`h(M^\circ)\to h^!(M)`、`(F_D)^\circ=(F^*\otimes\omega_X)_D`、`({}_DF)^\circ=(F^*)_D`；2.2.17 `(2.2.17.1)`、`(2.2.17.2)`、`R\Gamma_{DR}(X,V^\circ)\leftrightarrow R\Gamma_{DR}(X,V)[n]`；2.2.18 五步链（含 `\otimes^!_I`、`\mathcal{B}^*_I`、`\Delta^{(I)}\cdot G`、`\Delta^{(I)}_*G_D`）；2.2.19 `h_{IJ}`、`(\ast)` 的 `\mathcal{I}^Ns=0`、`\mathcal{D}^{\otimes I}_X\otimes\mathcal{O}^{\otimes J}_X`；2.2.20 `(2.2.20.1)`、`\Delta^{(I)}_*M_\xi\subset\Delta^{(I)}M`、`n(a,b,i)` 与 `n(a,b_i,i)`（底本前后两处下标不一致，照录）；2.3.1 `A\mapsto A^\ell=A\omega_X^{-1}`；2.3.2 `\operatorname{Sym}(D_X\otimes R)` 的商理想、`(\mathcal{J}Z)_{D(X)}\xrightarrow{\sim}Z(X)`；2.3.3 `\mathcal{O}_{X(n)}=\mathcal{O}_X^{\otimes2}/\mathcal{I}^n`、`\mathcal{T}B`；2.3.4 关系 `\tau\cdot a-a\cdot\tau=\tau(a)`、`f\cdot\tau=f\tau`；2.3.9 正合序列与二式同构；2.3.11 `(2.3.11.1)`/`(2.3.11.2)` 方向。以上均与底本一致，未发现上下标或左右方向错误。
- **⊠ 与 ⊗**：`\boxtimes` 共 8 处（2.2.18 注 4 处、2.2.19 末段 3 处、2.2.20 证明 1 处），与原书 ⊠ 一一对应；标量/模张量一律 `\otimes`（含 `\otimes_{\mathcal{O}_X}`、`\otimes_{D_X}`、`\otimes_{A^\ell}` 等下标），无混用。
- **术语**：D_X-模、凝聚、拟凝聚、完美、紧合、向量 D_X-丛、伪张量、复合张量、operad（运算元）、jet 均按术语表；`operad（运算元）` 在本块 2.3.11 首现处括注（与译者报告一致），其后径用 operad；“增广函子”“伪张量函子”括注见于 02-03，按“每块首用括注”处理保留。
- **英文残留**：正文除人名/文献标签/固定术语（étale、jet、operad、fpqc、Serre、Grothendieck、Raynaud–Gruson、Kaplansky、Mittag-Leffler、Euler–Lagrange）外无整段英文。
- **机械**：`\srcnum` 17、`\tag` 12、页标记 9、`$` 1118（偶）、花括号净差 0、`\begin`/`\end` 13 对、无 `\TODO`、无手写脚注编号、无 `\label`/`\ref`。
- **编译**：临时包装 `_rev0204.tex`（`\input{preamble}` + `\begin{document}\input{chapters/02-04}\end{document}`），xelatex 两遍 exit 0，7 页；`Missing character` 0；Overfull 0；Underfull 2（行 157–158、191–192，长公式行内松排所致）。另以“仅把第 2 条 P2 改回原译”的副本作对照编译：行 157–158 段原有 2 处 Underfull（badness 3088、2689），改后降为 1 处（1215），即本次措辞调整未新增坏行，反而少 1 处。包装与中间文件已删除，未在 `源码/` 留下多余文件。
