# 校订报告 02-08（2.5 Lie\* 代数与代数胚（续） · 2.6 Coisson 代数）

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 范围：原书 p.106–113（PDF p.108–115）；源文 `bd_src/chunks_v2/02-08.txt`
- 译稿：`源码/chapters/02-08.tex`（171 行；`% [p.106]` 2.5.11 起，p.113 §2.6 导言止）
- 对照材料：`bd_src/pages/p108.png`–`p115.png`；`工程文件/术语表.tsv`；`工程文件/STYLE_GUIDE.md`

## 结论

**通过（已修 10 处：P1 6 处，P2 4 处）。** 逐段、逐式对照原书页面图核对：13 个编号段落（2.5.11–2.5.23）与 24 个无编号小节（引理/证明/注/例/练习/命题）全部对应，编号无错位；8 个页标记与分页位置一致；本块无带号公式，2.5.21 的 2 个无编号行间公式逐符号核对无误；未发现 ⊠/⊗ 混用（本块原文无 ⊠）。译文总体忠实，问题集中在公式上标（$\mathfrak{g}^\ell_\mathcal{L}$ 漏 $\ell$）、作用方向（$Q$-作用）与两个脚注的重复录入。改后以临时包装 `\input{preamble}` + `\input{chapters/02-08}` 单章编译：xelatex 一次通过，6 页，0 error，0 缺字，0 Overfull，3 处 Underfull（`_t0208.log` 行 83–84，长行松排，非错误）；并用 latex_look 逐页渲染 p1–p6 复核修改处。

## P1 修改清单（6 处）

### P1-1　原书 p.106（PDF p.108）　2.5.12 末：重复录入 2.5.10 的脚注 69、70

- 原文（脚注 69、70，锚点在 2.5.10 注 (d)，属 02-07 块）：
```
69 Here x, y are coordinates on X × X corresponding to t.
70 Here we identify P with 3P, 4P by means of multiplications by 3 and 4.
```
- 原译（改前行 17 末，另起一行有说明注释）：
```
……因此完备化 $\hat h_x^{Lie}(L)$ 是拓扑李代数。\footnote{这里 $x,y$ 是 $X\times X$ 上对应于 $t$ 的坐标。}\footnote{这里我们借助乘以 $3$ 与 $4$ 的乘法把 $\mathfrak{P}$ 与 $3\mathfrak{P}$、$4\mathfrak{P}$ 等同起来。}
% 上面两个脚注在底本 p.106 页末，锚点在上一页的 2.5.10 注 (d) 内；02-07 已录，此处删去。
```
- 改后（行 17 末）：
```
……因此完备化 $\hat h_x^{Lie}(L)$ 是拓扑李代数。
```
- 依据：`02-07.tex:169`、`02-07.tex:172` 已在 2.5.10 注 (d) 的 (i)、(ii) 对应锚点录入同文脚注（译文脚注自动编号，重复录入会多出两个错位脚注，且锚点落到 2.5.12 句末）。删去后本块脚注只剩 71（2.5.18 末）与 72（2.5.19），与原书一致。

### P1-2　原书 p.107（PDF p.109）　2.5.14：主语错位（把 $D$ 说成子空间）

- 原文：
```
A vector subspace of D is open in the Ξ_x-topology if its intersection with every D^{≤n} is open.
```
- 原译（行 36）：
```
向量子空间 $D$ 在 $\Xi_x$-拓扑中是开的，当且仅当它与每个 $D^{\le n}$ 的交是开的。
```
- 改后（行 36）：
```
$D$ 的一个向量子空间在 $\Xi_x$-拓扑中是开的，当且仅当它与每个 $D^{\le n}$ 的交是开的。
```
- 依据：原译“向量子空间 $D$”把 $D$ 本身当成了子空间，数学对象错；原文是“$D$ 的（任意）向量子空间”。改后与后文“对每个开子空间 $P\subset D^{\le2}$”衔接。

### P1-3　原书 p.108（PDF p.110）　2.5.16：$\mathcal{Y}_{\text{ét}}$ 三层嵌套畸形

- 原文：
```
Then h(L) is a sheaf of Lie algebras (on Y_ét) acting on O_Y by horizontal O_X-derivations.
```
- 原译（行 58）：
```
此时 $h(\mathcal{L})$ 是（$\mathcal{Y}_{\mathrm{\text{\text{é}t}}}$ 上的）李代数层……
```
- 改后（行 58）：
```
此时 $h(\mathcal{L})$ 是（$\mathcal{Y}_{\text{ét}}$ 上的）李代数层……
```
- 依据：`\mathrm{\text{\text{é}t}}` 三重嵌套使 é 的抑扬符脱离正体、字形错乱（渲染为 “ét” 的散架形式），属公式/符号错误；改为与全书一致的 `\text{ét}`。改后渲染正常。

### P1-4　原书 p.109（PDF p.111）　2.5.18：$Q$-作用与 $P$-作用的方向写反

- 原文：
```
One says that P is a topological Lie Q-algebroid if the bracket on P, the Q-action on P, and the P-action on Q are continuous.
```
- 原译（行 89）：
```
若 $P$ 上的括号、$P$ 在 $Q$ 上的 $Q$-作用以及 $P$ 在 $Q$ 上的 $P$-作用都是连续的。
```
- 改后（行 89）：
```
若 $P$ 上的括号、$P$ 上的 $Q$-作用以及 $Q$ 上的 $P$-作用都是连续的。
```
- 依据：Q-action on P 是“$Q$ 在 $P$ 上的作用”，P-action on Q 是“$P$ 在 $Q$ 上的作用”；原译把两者都写成“$P$ 在 $Q$ 上”，第一个方向反了（且两个 $Q$-作用/ $P$-作用并列时对象混淆）。此句是 2.5.18 定义拓扑 Lie $Q$-代数胚的全部条件，方向不能错。

### P1-5　原书 p.110（PDF p.112）　2.5.19 证明末：$\Xi^{RL}_x$ 漏 $\mathcal{L}$ 的 mathcal

- 原文：
```
We leave it to the reader to show that (R_ζ, L_ζ) ∈ Ξ_x^{RL}.
```
（原书上标为 script L，与 2.5.19 起句 $\Xi_x^{R\mathcal{L}}$ 同）
- 原译（行 110 末）：
```
我们留给读者证明 $(R_\zeta,\mathcal{L}_\zeta)\in\Xi^{RL}_x$。
```
- 改后（行 110 末）：
```
我们留给读者证明 $(R_\zeta,\mathcal{L}_\zeta)\in\Xi^{R\mathcal{L}}_x$。
```
- 依据：2.5.19 起句（行 104）与引理陈述均作 `\Xi^{R\mathcal{L}}_x`，此处 `\Xi^{RL}_x` 少了 `\mathcal`，上标变成两个斜体字母 $RL$，与全块记号不一致。

### P1-6　原书 p.112（PDF p.114）　2.5.22、2.5.23：$\mathfrak{g}_\mathcal{L}$ 漏上标 $\ell$（3 处）

- 原文（三处均有上标 $\ell$）：
```
The Lie algebra g^ℓ_L of the latter formal group scheme equals (Coker τ)^ℓ ...
Notice that G acts on g^ℓ_L by adjoint action ...
The corresponding Lie algebra g^ℓ_L equals g(F_Y) ...
```
- 原译（行 148、150、154）：
```
后一个形式群概形的李代数 $\mathfrak{g}_\mathcal{L}$ ……
注意 $\mathcal{G}$ 通过伴随作用作用在 $\mathfrak{g}_\mathcal{L}$ 上……
相应的李代数 $\mathfrak{g}_\mathcal{L}$ 等于 $\mathfrak{g}(\mathcal{F}_\mathcal{Y})$……
```
- 改后（行 148、150、154）：
```
后一个形式群概形的李代数 $\mathfrak{g}^\ell_\mathcal{L}$ ……
注意 $\mathcal{G}$ 通过伴随作用作用在 $\mathfrak{g}^\ell_\mathcal{L}$ 上……
相应的李代数 $\mathfrak{g}^\ell_\mathcal{L}$ 等于 $\mathfrak{g}(\mathcal{F}_\mathcal{Y})$……
```
- 依据：原书此段三处均印 $\mathfrak{g}^\ell_{\mathcal{L}}$（与 $\Theta^\ell_\mathcal{Y}$、$\mathfrak{g}^*(\mathcal{F})^\ell_\mathcal{D}$ 同一上标体系）；漏掉后与同段另两处无 $\ell$ 的 $\mathfrak{g}_\mathcal{L}$ 混同。**注意**：同段“Thus $\mathfrak{g}_\mathcal{L}$ is a Lie algebra…”与“$\Theta_\mathcal{Y}\twoheadrightarrow\operatorname{Coker}\tau=\mathfrak{g}_\mathcal{L}$”原书确实无 $\ell$，照录未改（见遗留疑点 2）。

## P2 修改（4 处）

| # | 页码 | 原文 | 原译 | 改后 |
|---|---|---|---|---|
| 1 | p.110 2.5.18 证明 (ii) | the action map on L_η, R_ν takes values in R_ξ | 使得 $\mathcal{L}_\eta$、$R_\nu$ 上的作用映射取值于 $R_\xi$ | 使得在 $\mathcal{L}_\eta\times R_\nu$ 上的作用映射取值于 $R_\xi$ |
| 2 | p.110 2.5.18 证明末段 | the action map on Q′, P′ takes values in R_ξ | 使得 $Q'$、$P'$ 上的作用映射取值于 $R_\xi$ | 使得在 $Q'\times P'$ 上的作用映射取值于 $R_\xi$ |
| 3 | p.112 2.5.22 | (首用括注) | 称 $\mathcal{L}$ 是椭圆的（elliptic） | 称 $\phi$ 是椭圆的（elliptic），$\mathcal{L}$ 处删括注 |
| 4 | p.113 2.5.23 | $\operatorname{Conn}(\mathcal{F})$ | $\mathcal{C}onn(\mathcal{F})$ | $\operatorname{Conn}(\mathcal{F})$ |

- 第 1、2 条（行 98、100）：原文的作用映射是 $\mathcal{L}_\eta\times R_\nu\to R_\xi$、$Q'\times P'\to R_\xi$（双变量的双线性映射），原译“$\mathcal{L}_\eta$、$R_\nu$ 上的作用映射”读作两个映射，改为“在 $\mathcal{L}_\eta\times R_\nu$ 上”。
- 第 3 条（行 144、146）：`elliptic` 的首个括注原放在“称 $\mathcal{L}$ 是椭圆的”，但该术语在上一句“称 $\phi$ 是椭圆的（elliptic）”已首次使用；按 STYLE_GUIDE“首用括注一次”，把括注移到 $\phi$ 处，$\mathcal{L}$ 处径用“椭圆的”。
- 第 4 条（行 160）：`\mathcal{C}onn` 把 “C” 排成花体、其余字母正体，与 02-07 及 2.5.9 的 `\operatorname{Conn}` 不一致；改为 `\operatorname{Conn}`。

## 遗留疑点（6 处）

1. **原书 p.112 的 “Coker τ” 应为 “Coker φ”**：2.5.22 定义 $\phi:M\to N$ 的椭圆性时写 “$\operatorname{Coker}\tau$ 是有限秩局部投射 $\mathcal{O}_\mathcal{Y}$-模”，此段尚未出现 $\tau$（$\tau$ 是下一段锚态射），从上下文与 2.5.22 后文 “$(\operatorname{Coker}\phi)^\ell$” 看应为 $\operatorname{Coker}\phi$。译文照录底本。建议在勘误表登记，或经编委会同意后改译为 $\operatorname{Coker}\phi$ 并出校记。
2. **原书 p.112 同段 $\mathfrak{g}^\ell_\mathcal{L}$ 与 $\mathfrak{g}_\mathcal{L}$ 混用**：三处带 $\ell$（已按原书补上），“Thus $\mathfrak{g}_\mathcal{L}$ is a Lie algebra…”“$\operatorname{Coker}\tau=\mathfrak{g}_\mathcal{L}$”两处无 $\ell$。译文逐处照录。若全书统一为带 $\ell$ 的记号，需与 02-09、2.7 节协调。
3. **fraktur 与 mathcal 的跨块不一致**：原书用 $\mathfrak{F}_\mathcal{Y}$（G-主齐性空间）、$\mathfrak{A}$（泛群胚），02-07 与本块译作 `\mathcal{F}`、`\mathcal{A}`（本块 `\mathcal{F}` 29 处、`\mathcal{A}` 5 处），而 02-09 起用 `\mathfrak{F}`。本块未改（与 02-07 保持一致优先）；若统一为 fraktur，须 02-07、02-08 一起改。
4. **原书 p.109 2.5.17 “right $\mathcal{O}_\mathcal{Z}[\mathcal{D}_X]$-modules” 的 $\mathcal{O}_\mathcal{Z}$ 疑为 $\mathcal{O}_\mathcal{Y}$ 之误**（$\mathcal{L}$ 作用在 $\mathcal{O}_\mathcal{Y}$ 上，拉回到 $\mathcal{Z}$ 之前应是 $\mathcal{O}_\mathcal{Y}$-模）。译文照录，未改。
5. **`\srcnum` 与 `\bdhead` 连排导致分行**：`\srcnum{2.5.13.}\bdhead{引理.}` 渲染为“2.5.13.”单独一行、“引理.”另起一行（2.5.18、2.5.19、2.5.20 同）。这是 `preamble.tex` 中 `\srcnum` 自带 `\par` 的排版行为，全书一致，不属本块译文错误，未改；若统稿要改为同行，需 Lead 调 preamble。
6. **Coisson 首用括注**：§2.6 首段“Coisson 代数（Coisson algebra）”按“每节首用括注”保留；但 1.4.18 处已出现过同一括注，若全书统一为“仅全书首用”，此处应删。另 2.5.14“与 $\Xi_x$ 相反，拓扑 $\Xi_x^{Lie}$ 有可数基”系 as opposed to 的直译，可润色为“与 $\Xi_x$ 不同”，属 P3，未改。

## 覆盖率

- 编号段落：**13/13**（2.5.11、2.5.12、2.5.13、2.5.14、2.5.15、2.5.16、2.5.17、2.5.18、2.5.19、2.5.20、2.5.21、2.5.22、2.5.23）。
- 无编号小节：**24/24**：2.5.11 引理+证明+注+例；p.107 注；2.5.13 引理+注+证明；2.5.14 例+引理+证明+注；2.5.15 引理+证明；2.5.17 例；2.5.18 引理+证明+注；2.5.19 引理+证明；2.5.20 练习；2.5.21 命题+证明；2.5.23 例。§2.5.16、§2.5.17、§2.5.22 的标题段与 §2.6 标题亦逐一核对。
- 页标记：**8/8**（`% [p.106]`–`% [p.113]`，分页位置与原书一致；§2.6 标题在原书 p.113 页中，译文 `\section` 位置相应）。
- 脚注：**2/2**（71、72，均为内嵌 `\footnote`）；69、70 属 02-07 块，未重复。
- 带号公式：**0/0**（本块原文无 `\tag` 编号公式）；额外核对 2 个无编号行间公式（2.5.21 的 $\operatorname{Der}_{cont}$ 等同式与投影式），符号、上下标、方向均与底本一致。

## 核对记录

- **公式**（逐页对照 p108–p115）：2.5.12 的 $\Xi_x^{Lie}$-拓扑基、$h(L_\xi)_x$；2.5.14 的 $D=\mathcal{D}_{\mathcal{O}_x}$、$D^{\le n}$、$D^{a,b}=\{\sum\varphi_i(t)\partial^i,\ \varphi_i(t)\in t^{a+bi}\mathcal{O}_x\}$、$A_b=\operatorname{ad}_{t^{b+1}\partial^2}$、$\operatorname{gr}_i D^{a,b}\to\operatorname{gr}_{i+1}D^{a,b}$、$\bigoplus_{i\ge0}A_b^i(t^a\mathcal{O}_x)$；2.5.15 的 $\hat h_x(L)\to\hat h_x^{Lie}(L)$；2.5.17 的 $M_S:=M\otimes S$、$\mathcal{Y}_S:=\mathcal{Y}\times_X\operatorname{Spec}S$、$\pi^*\mathcal{L}:=\mathcal{O}_\mathcal{Z}\otimes_{\pi^{-1}\mathcal{O}_\mathcal{Y}}\pi^{-1}\mathcal{L}$、$\mathcal{H}om_{\mathcal{O}_\mathcal{Z}[\mathcal{D}_X]}(\pi^*\Omega_\mathcal{Y},\mathcal{O}_\mathcal{Z}[\mathcal{D}_X])$；2.5.18 的 $\Theta_{\mathcal{Q},I,S}$；2.5.19 的 $\hat h_x^{asL}$、$\hat h_x^{LieR}$、$R^{asL}_x$；2.5.21 的 $\operatorname{Der}_{cont}(R^{as}_x,R^\ell_{\xi x})\cong\operatorname{Der}_{\mathcal{D}}(j_{x*}R^\ell,R^\ell_{\xi x}\hat\otimes K_x)=h(j_{x*}\Theta_R\otimes_{j_{x*}R^\ell}(R^\ell_{\xi x}\hat\otimes K_x))$、$N\otimes_{R^\ell_\xi}(R^\ell_{\xi x}\hat\otimes K_x/\mathcal{O}_x)=i_{x*}N^\ell_x$；2.5.22 的 $\mathfrak{g}^\ell_\mathcal{L}=(\operatorname{Coker}\tau)^\ell$、$(\operatorname{Coker}\tau^\circ)^\ell$；2.5.23 的 $\mathfrak{g}^*(\mathcal{F})^\ell_\mathcal{D}$、$\mathfrak{g}(\mathcal{F})_\mathcal{D}$、$\Gamma(\mathcal{Y},h(\mathfrak{g}(\mathcal{F}_\mathcal{Y})\otimes\Omega^1_{\mathcal{Y}/X}))$。以上均与底本一致，未发现上下标、左右方向或正负号错误（$\mathfrak{g}^\ell_\mathcal{L}$ 的 3 处漏 $\ell$ 已修，见 P1-6）。
- **⊠ 与 ⊗**：本块原文无 $\boxtimes$，译文亦无 `\boxtimes`；所有张量积均用 `\otimes`（含 `\otimes_{R^\ell_\xi}`、`\hat\otimes`、`\otimes_{\pi^{-1}\mathcal{O}_\mathcal{Y}}`、`\otimes_{\mathcal{O}_X}`），与原文符形一致，无混用。
- **术语**：Coisson（保留）、oper 空间（保留）、étale（保留）、torsor→主齐性空间（首现 2.5.23 括注）、Lie\* 代数/代数胚/余代数胚、锚态射（anchor morphism）、规范作用（gauge action）、主齐性空间、形式光滑、形式传递、对偶、非退化均与术语表一致；原文的 $D$（2.5.14 中 $x$ 处微分算子李代数）与 $\mathcal{D}_X$（微分算子层）分别保留原符号，未混用。
- **英文残留**：正文除文献标签（[BB]、[BD]、[DG1]、[DG2]、[Di]、[DLM]、[DS]、[FBZ]、[Fr]、[Ku]、[KuM]、[Ma]）、人名（Kac–Moody、de Rham、Chevalley、Virasoro、Ran、Tate）与固定术语（Coisson、oper、étale、torsor、anchor morphism、elliptic、discrete、non-degenerate）外无整段英文。
- **机械**：`$` 1366（偶）、花括号 761/761、`\srcnum` 13、`\tag` 0、`\begin`/`\end` 0 对（全部行内公式）、`\footnote` 2、`\label`/`\ref` 0、无 `\TODO`、无手写脚注编号、`% [p.N]` 8 个。
- **编译**：临时包装 `源码/_t0208.tex`（`\input{preamble}` + `\chapter{手征代数}` + `\input{chapters/02-08}`），`xelatex -interaction=nonstopmode -halt-on-error` 一次通过：exit 0，6 页；`Missing character` 0；Overfull 0；Underfull 3（`_t0208.log` 行 83–84，长行松排）。latex_look 逐页（p1–p6，150 dpi）渲染核对：2.5.12 末脚注已消失、$\mathfrak{g}^\ell_\mathcal{L}$ 上标正常、$\mathcal{Y}_{\text{ét}}$ 正常、$\Xi^{R\mathcal{L}}_x$ 正常、“$P$ 上的 $Q$-作用”正常。包装与中间文件（`_t0208.*`）已删除，未在 `源码/` 留下多余文件。
