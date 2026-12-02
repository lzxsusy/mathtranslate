# 校订报告 02-14（2.9.3–2.9.9　$\mathcal{L}$-模的复合张量结构；李代数胚的局部化；Harish-Chandra 与 Gelfand–Kazhdan 结构）

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 范围：原书 p.147–154（PDF p.149–156）；源文 `bd_src/chunks_v2/02-14.txt`（465 行，8 页）
- 译稿：`源码/chapters/02-14.tex`（175 行，26620 字节；`% [p.147]` 起 2.9.3 末段，p.154 Exercises (ii) 止）
- 对照材料：`bd_src/pages/p149.png`–`p156.png`；对 p.149–150 的群胚记号 $\mathcal{K}$、p.150 的 $B_K$、p.152 的 $\tilde Y$／$\hat Y$ 另作 3–16 倍局部放大核对；`工程文件/术语表.tsv`；`工程文件/STYLE_GUIDE.md`

## 结论

**通过（P1 修 3 类／27 处符号；P2 修 3 处；遗留疑点 2 类，未改）。** 逐段比对 8 页原文：7 个编号段落（2.9.3、2.9.4、2.9.5、2.9.6、2.9.7、2.9.8、2.9.9）齐备且 `\srcnum` 一致；13 个无编号引导小节（注 3、引理 1、证明 2、练习 3、命题 2、证明概要 1、Exercises 1）全部有对应，无漏段；7 个带号公式（2.9.3.1、2.9.6.1、2.9.6.2、2.9.7.1、2.9.8.1、2.9.9.1、2.9.9.2）的 `\tag` 与原文一一对应；4 条脚注（127–130）齐备；8 个页标记（p.147–154）齐备。未发现整段英文残留，未发现编号错位。

问题集中在**记号还原不彻底**：底本 2.9.6 用花体 $\mathcal{K}$ 记光滑群胚、2.9.6 习题用分类叠记号 $B_K$、2.9.8 用 $\tilde Y$ 记拉回构造，译稿分别平化成直立 $K$、$BK$、$\hat Y$。其中 $K$／$\mathcal{K}$ 的混同有实际后果——同一块内 $K$ 又是仿射群概形（2.9.7、2.9.8），读者会把群胚与群概形当成同一对象；$B_K$ 的下标丢失后 $BK$ 无法读作分类叠。三处均已按页面图改正（共 27 个符号）。

改后以临时包装 `_chk0214.tex`（`\input{preamble}` + `\begin{document}\input{chapters/02-14}\end{document}`）xelatex 两遍编译：exit 0，5 页，`!` 错误 0，Missing character 0，Overfull/Underfull 0。包装与中间文件已删除。

## P1 修改清单（3 类，27 处符号）

### P1-1　原书 p.149–150（PDF p.151–152）　2.9.6：光滑群胚 $\mathcal{K}$ 误作 $K$（23 处）

- 原文（p.149 末段起，p.150 引理证明）：
```
... so Y is the quotient stack of Z modulo the action of a smooth groupoid
𝒦 = Z ×_Y Z. ... For Z as above let p1, p2 : 𝒦 → Z be the structure projections,
e : Z → 𝒦 the “unit” section of 𝒦 over the diagonal Z ↪ Z × Z. Denote by
Θ^{(1)}_{𝒦/Z}, Θ^{(2)}_{𝒦/Z} the tangent bundle along the fibers of p1, p2.
... Θ^{(1)}_{𝒦/Z} ↪ p1†Θ_{Z/Y} = Θ_{𝒦/Y} ... Since φ_𝒦 = p1†φ_Z, the restriction
of φ_𝒦 to Θ^{(1)}_{𝒦/Z} ... Consider a canonical embedding Θ^{(1)}_{𝒦/Z} ↪ p2†L_Z = L_𝒦
and a projection L_𝒦 = p1†L_Z ↠ p1*L_Z.
```
- 原译（行 63、73、75、77）：
```
其中 $Z$ 是概形，于是 $\mathcal{Y}$ 是 $Z$ 模光滑群胚 $K=Z\times_{\mathcal{Y}}Z$ 的作用的商叠
设 $p_1,p_2:K\to Z$ 是结构投影，$e:Z\to K$ 是 $K$ 在对角线 … 上的“单位”截面
$\Theta^{(1)}_{K/Z}\hookrightarrow p_1^\dagger\Theta_{Z/\mathcal{Y}}=\Theta_{K/\mathcal{Y}}$、$\phi_K=p_1^\dagger\phi_Z$
$\Theta^{(1)}_{K/Z}\hookrightarrow p_2^\dagger\mathcal{L}_Z=\mathcal{L}_K$ 与投影 $\mathcal{L}_K=p_1^\dagger\mathcal{L}_Z\twoheadrightarrow p_1^*\mathcal{L}_Z$
```
- 改后：
```
于是 $\mathcal{Y}$ 是 $Z$ 模去光滑群胚 $\mathcal{K}=Z\times_{\mathcal{Y}}Z$ 的作用所得的商叠
设 $p_1,p_2:\mathcal{K}\to Z$ 是结构投影，$e:Z\to\mathcal{K}$ 是 $\mathcal{K}$ 在对角线 … 上的“单位”截面
$\Theta^{(1)}_{\mathcal{K}/Z}\hookrightarrow p_1^\dagger\Theta_{Z/\mathcal{Y}}=\Theta_{\mathcal{K}/\mathcal{Y}}$、$\phi_{\mathcal{K}}=p_1^\dagger\phi_Z$
$\Theta^{(1)}_{\mathcal{K}/Z}\hookrightarrow p_2^\dagger\mathcal{L}_Z=\mathcal{L}_{\mathcal{K}}$ 与投影 $\mathcal{L}_{\mathcal{K}}=p_1^\dagger\mathcal{L}_Z\twoheadrightarrow p_1^*\mathcal{L}_Z$
```
- 依据：p151／p152 放大图（3 倍）显示该字母通篇为花体 $\mathcal{K}$（弧形斜体，与斜体 $K$ 字形不同），其下标也写作 $\Theta^{(1)}_{\mathcal{K}/Z}$、$\phi_{\mathcal{K}}$、$\mathcal{L}_{\mathcal{K}}$。译稿用直立 $K$ 会与本块 2.9.7/2.9.8 的群概形 $K$（$G_{\mathrm{red}}$）冲突；同段 "Z 模光滑群胚 K 的作用" 亦缺"模去"，一并补顺（"模去……的作用所得的商叠"）。计 23 个符号：$\mathcal{K}$ 4、$\Theta^{(1)}_{\mathcal{K}/Z}$ 6、$\Theta^{(2)}_{\mathcal{K}/Z}$ 4、$\Theta_{\mathcal{K}/\mathcal{Y}}$ 3、$\phi_{\mathcal{K}}$ 4、$\mathcal{L}_{\mathcal{K}}$ 2。

### P1-2　原书 p.150（PDF p.152）　2.9.6 习题：分类叠 $B_K$ 误作 $BK$（3 处）

- 原文（p.152 习题）：
```
Suppose that Y is covered by a point ·, so Y = B_K where K is an algebraic group.
... LieAlg_{B_K} → HC_K, L ↦ (l, φ, α), ... since we have a Lie O-algebra L♦ on B_K
```
- 原译（行 79、81、83）：
```
故 $\mathcal{Y}=BK$，其中 $K$ 是代数群
\mathcal{L}\mathrm{ieAlg}_{BK}\to\mathcal{HC}_K
是因为我们有 $BK$ 上的 Lie $\mathcal{O}$-代数 $\mathcal{L}^\diamond$
```
- 改后：
```
故 $\mathcal{Y}=B_K$，其中 $K$ 是代数群
\mathcal{L}\mathrm{ieAlg}_{B_K}\to\mathcal{HC}_K
是因为我们有 $B_K$ 上的 Lie $\mathcal{O}$-代数 $\mathcal{L}^\diamond$
```
- 依据：底本三处均为 $B_K$（p152 放大图下标清晰）；$B_K$ 是分类叠记号，而 $BK$ 在本书他处不作此义。译文把下标降为基线，等于换了记号。

### P1-3　原书 p.152（PDF p.154）　2.9.8：$\tilde Y$ 误作 $\hat Y$（1 处）

- 原文（p.154 第 1–5 行）：
```
Our Y defines a G-torsor Ŷ on X equipped with a flat connection. Namely, let
X̂ ⊂ X × X be the formal completion at the diagonal. Then Ỹ is the pull-back of
Y by the first projection X̂ → X considered as an X-scheme via the second projection
X̂ → X; the G-action on Ŷ comes from the G-action on Y ...
```
- 原译（行 131）：
```
我们的 $Y$ 定义了 $X$ 上带有平坦联络的 $G$-主齐性空间 $\hat{Y}$。即，设 $\hat{X}\subset X\times X$ 是在对角线处的形式完备化。则 $\hat{Y}$ 是把 $Y$ 经第一投影 $\hat{X}\to X$ 拉回、…
```
- 改后：
```
……则 $\tilde{Y}$ 是把 $Y$ 经第一投影 $\hat{X}\to X$ 拉回、…
```
- 依据：底本此处用波浪号 $\tilde Y$（构造出的对象），紧接着的 "$G$-action on $\hat Y$" 才回到 $\hat Y$——底本自身混用两个记号，译文原先一律作 $\hat Y$，把"构造"与"命名"两步并成一步。改后与底本逐字对应；同句后两个 $\hat Y$ 保留不动。

## P2 修改清单（3 处）

1. **行 92　2.9.7 (ii)**：原文 "We consider a collection $(\mathfrak{g},K)=(\mathfrak{g},K,\phi,\alpha)$"，`collection` 译"集合"会被读成数学上的 set；改为"一组数据"。
2. **行 106　2.9.7**：原文 "for a collection $\{M_i\}$ … of $G$-modules"，"对 $G$-模的集合"改为"对 $G$-模的族"（与全稿对族 $\{M_i\}$ 的说法一致）。
3. **行 155　2.9.9**：原文 "is a rule $M$ which assigns …"，"是一个规则 $M$"改为"是一条法则 $M$"（01-01 译稿即以"法则"译 rule，见伪张量函子的定义）。

## 未改动但已核对的要点（抽样）

- **带号公式**：7 个 `\tag` 与原文逐条对照，符号与上下标无误——$\omega_{\mathcal{L}}:=\det(\mathcal{L}^*)[\operatorname{rk}\mathcal{L}]$、$\otimes^!N_i=(\otimes(N_i\otimes\omega_{\mathcal{L}}^{-1}))\otimes\omega_{\mathcal{L}}$、$\mathcal{M}^\ell(X,\mathcal{L})\xrightarrow{\sim}\mathcal{M}^r(X,\mathcal{L})$、$\Delta^{(I)}_{\mathcal{L}*}N=N\otimes_{U(\mathcal{L})}\mathcal{B}^*_I$、$\Theta^{(1)}_{\mathcal{K}/Z}\oplus\Theta^{(2)}_{\mathcal{K}/Z}\xrightarrow{\sim}\Theta_{\mathcal{K}/\mathcal{Y}}$、$E^{(I)}=\varinjlim\operatorname{Ext}^{(|I|-1)n}_{F^{(I)}}(F^{(I)}/\mathcal{J},F^{(I)})$、$\Delta^{(I)}_*N=E^{(I)}\otimes_{F^{(I)}}\hat{\Delta}_*N$、$P^*_I(\{M_i\},N)=\operatorname{Hom}_{G^I}(\otimes M_i,\Delta^{(I)}_*N)\otimes\lambda_I^{\otimes n}$、$(\mathfrak{g}/\mathfrak{k})\otimes\mathcal{O}_Y\to\pi^*\Theta_X$。逐式对照页面图，未发现上下标错位或正负号错误。
- **左右与方向**：2.9.3 的 $\mathcal{L}^-$、$M\mapsto M^r=M\otimes\omega_{\mathcal{L}}$；2.9.4 的 $(U(\mathcal{L})-U(\mathcal{L})^{\otimes I})$ 与 $(U(\mathcal{L})^{\otimes I}-U(\mathcal{L}))$ 双模方向；2.9.5 左 $\mathcal{L}$-模给左 $\pi^\dagger\mathcal{L}$-模、右模给右模及 $\pi^\circ$ 的作用式；2.9.8 泛左 $\mathcal{D}$-模到 $\mathcal{M}^{*!}_n$ 的函子——均与底本一致，未见左右互换。
- **$\boxtimes$ 与 $\otimes$**：源文本块 3 处 $\boxtimes$（$\mathcal{L}_i=\mathcal{O}_X^{I\setminus\{i\}}\boxtimes\mathcal{L}$、$\operatorname{Hom}(\boxtimes M_i,\Delta^{(I)}_{\mathcal{L}*}N)$、$\boxtimes M_i^{(Y)}\to Q\otimes\lambda^{\otimes n}$）译稿均作 `\boxtimes`，其余张量积均作 `\otimes`，无混用。
- **交叉引用**：1.3.12、1.3.18–1.3.20、1.4.15、2.2.2、2.2.3／2.2.6／2.2.7、2.2.12、2.4.8、2.9.1（例 (i)、注 (ii)）、2.9.3、2.9.5 注 (iii)、2.9.10–2.9.12、(2.9.10.2)（底本如此，实指 (2.9.8.1)，照录）、(2.9.1.1)、(2.9.3.1)——逐一核对，编号与指向无误。
- **术语**：李代数胚、复合（伪）张量结构／范畴、增广、operad、c-栈、叠、主齐性空间（torsor 首现括注在 2.9.8 (i)）、摩天大楼层（skyscraper sheaf）、刚性化、包络代数、Harish-Chandra 对、Gelfand–Kazhdan 结构——与 `术语表.tsv` 及前块（01-01、02-13）一致；`operad` 因前文已首现，本块不再括注。
- **编号体例**：底本 "2.9.4 The compound tensor structure." 无点，译稿 `\srcnum{2.9.4}` 照录未加点；其余六个编号段均按 "2.9.x." 排。`\srcnum`、页标记、`\bdhead` 均未改动。
- **底本自身笔误照录（未改，见遗留）**：$\pi^\circ N:=\pi^*M\otimes\omega_{Y/X}$（应为 $\pi^*N$）、作用式中 $\nu\in\omega_{X/Y}$（应为 $\omega_{Y/X}$）、"For a G-module V let $\hat\Delta_*N:=$…"（V 与 N 不一致）。p.149 顶部残留的脚注 126 属上一块，其锚点与正文已在 `02-13.tex` 译出，本块不重复。

## 遗留疑点（2 类，均未改）

1. **p.148　公式 $\mathcal{O}_X:=\Delta^{(I)}\mathcal{O}_X=\mathcal{O}_{\mathcal{T}^{(I)}}/\mathcal{J}$ 中的小符号**：底本在 $\Delta$ 的右上标 $(I)$ 之后、$\mathcal{O}_X$ 之前有一个位于基线附近的小圆点（文本层抽作 "·"），16 倍放大后仍无法判定是下标 $L$、句点还是别的记号。译文作 $\Delta^{(I)}\mathcal{O}_X$（与"取对角嵌入的提升"的用法相符），未擅补符号。建议日后核对原书影印或勘误表。
2. **底本笔误 3 处**：$\pi^\circ N$ 定义式右侧的 $\pi^*M$（应为 $\pi^*N$）、作用式中的 $\nu\in\omega_{X/Y}$（应为 $\omega_{Y/X}$）、"For a G-module V let $\hat\Delta_*N$"（V 与 N 不一致）。三处均照录底本、未改译，若全稿有 errata 汇总处可一并登记。

## 覆盖率

| 项目 | 底本 | 译稿 | 状态 |
|---|---|---|---|
| 编号段落 | 2.9.3、2.9.4、2.9.5、2.9.6、2.9.7、2.9.8、2.9.9（7 个） | 同（`\srcnum` 7 处） | 全覆盖，编号一致 |
| 无编号引导小节 | 注 3、引理 1、证明 2、练习 3、命题 2、证明概要 1、Exercises 1（13 个） | 同（`\bdhead` 13 处） | 全覆盖 |
| 带号公式 | 2.9.3.1、2.9.6.1、2.9.6.2、2.9.7.1、2.9.8.1、2.9.9.1、2.9.9.2（7 个） | 同（`\tag` 7 个） | 全覆盖，编号一致 |
| 脚注 | 127–130（4 条） | 同（`\footnote` 4 处） | 全覆盖 |
| 页标记 | p.147–154（8 页） | `% [p.147]`–`% [p.154]` | 齐备 |
| 公式核对 | — | 逐式对照页面图（含 6 处局部放大） | 100% |
| 编译 | — | xelatex ×2，exit 0，5 页，无 error／missing char／overfull | 通过 |
