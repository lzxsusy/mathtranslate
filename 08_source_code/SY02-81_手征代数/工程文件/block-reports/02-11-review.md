# 校订报告 02-11（2.7.10 – 2.8.10）

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 范围：原书 p.127–p.134（PDF p.129–p.136）；源文 `bd_src/chunks_v2/02-11.txt`（548 行）
- 译稿：`源码/chapters/02-11.tex`（修订后 207 行、31401 字节）
- 对照材料：`bd_src/pages/p129.png`–`p136.png`（八页全部读图，另对 p.129/p.132/p.134/p.135/p.136 的疑难公式作局部放大）；`工程文件/术语表.tsv`；`工程文件/STYLE_GUIDE.md`；02-06 块处理节号的先例（`02-06.tex:138-140`）

## 结论

**通过（P1 修 14 处，P2 修 3 处）。** 逐段、逐式对照原书页面图：15 个编号段落（2.7.10–2.7.14、2.8.1–2.8.10）与 21 个无编号小节（注 5、引理 6、证明 6、命题 2、推论 1、定义 1）全部对应，无漏段、无错位；8 个页标记、9 个带号公式、9 条脚注（源 103–111）齐备；$\boxtimes$ 与 $\otimes$ 未混用；左右模方向、映射方向、正负号逐条核对无误。数学内容方面的问题集中在三处：2.8 节标题的重复编号（1 处）、$c(\nabla^\flat)$ 的上标错位（3 段 11 例）、cohomology class 误作“余调类”（2 处）。改后 `xelatex` 编译通过（6 页，0 错误 0 警告）。

## P1 修改清单（14 处）

| # | 页码（PDF） | 位置 | 原文 | 原译 | 改后 |
|---|---|---|---|---|---|
| 1 | p.129（p.131） | 2.8 节标题 | `2.8. Tate structures and characteristic classes`（节标题行） | `\section{Tate 结构与特征类}` 后紧接 `\srcnum{2.8.}` | 删去 `\srcnum{2.8.}` 及其上方失实注释，导言段直接从“Tate 扩张替代了……”开始 |
| 2 | p.132（p.134） | 2.8.4 末、2.8.6、2.8.7 后的注 | C 的偶是 $(\nabla,c(\nabla^\flat))$；$c(\nabla^\flat)\in h(\Omega^2\otimes\mathfrak{gl}(V)^\flat)$ 是 $c(\nabla)$ 的提升；$d^\flat_\nabla(c(\nabla^\flat))=0$；态射 $(\nabla,c(\nabla^\flat))\to(\nabla',c(\nabla'{}^\flat))$；$c(\nabla'{}^\flat)-c(\nabla^\flat)=d^\flat_\nabla(\nu^\flat)+\frac12[\nu^\flat,\nu^\flat]$；平移 $(\nabla,c(\nabla^\flat))\mapsto(\nabla,c(\nabla^\flat)+\omega)$；$(\nabla,c(\nabla^\flat))\to(\nabla,c(\nabla^\flat)+d\mu)$ | 行 134/145/157 共 11 处写作 `c(\nabla)^\flat`、`c(\nabla')^\flat`（$\flat$ 落在 $c(\cdot)$ 外） | `c(\nabla^\flat)`、`c({\nabla'}^\flat)`（$\flat$ 落在 $\nabla$ 上） |
| 3 | p.133（p.135） | 2.8.9 证明、2.8.10 末 | `whose class $ch_1^{\mathcal D}(V)\in H^3(C)=\cdots$`；`This is a cocycle ... whose cohomology class $ch_a^{\mathcal D}(V)$ ...` | 行 177“其余调类 $ch_1^{\mathcal{D}}(V)$”；行 200“其余调类 $ch_a^{\mathcal{D}}(V)$” | “其上同调类” |

### P1-1　p.129　2.8 节标题编号重复（1 处）

- 原文（p.129 页面图，标题行）：`2.8. Tate structures and characteristic classes`；其后导言段以“The Tate extension replaces…”直接开始，**没有**第二个“2.8.”。
- 原译（行 76–78）：

```
\section{Tate 结构与特征类}
% 源文 p.129 的节标题行以“2.8.”开头；节号已由 section 生成，紧随的导言段照录该编号，……
\srcnum{2.8.} Tate 扩张替代了矩阵 Lie$^*$ 代数所缺失的迹映射。……
```

- 改后（行 76–77）：

```
\section{Tate 结构与特征类}
Tate 扩张替代了矩阵 Lie$^*$ 代数所缺失的迹映射。……
```

- 依据：全书 `main.tex` 中 02-01 已 `\chapter{D-概形的几何}`，02-01/02-02/02-04/02-05/02-06/02-08/02-09 依次生成 2.1–2.7，本块 `\section` 自动生成 **2.8**；保留 `\srcnum{2.8.}` 会排成两个 2.8。02-06 块对“2.5.”即“节号只由 \section 生成、不另占 \srcnum”（`02-06.tex:138-140` 注释）。删号后导言段仍是独立段落，`\srcnum` 体系未动，本块 `\srcnum` 由 16 个变为正确的 15 个。
- 说明：单章测试文件没有 `\chapter`，编译时该标题显示为“0.1”；在全书 `main.tex` 中为 2.8，与底本一致。

### P1-2　p.132　$c(\nabla^\flat)$ 的 $\flat$ 位置错误（3 段 11 处）

- 原文（p.134 页面图，printed 132；文字层亦同）：

```
Let C be the sheaf of pairs (∇, c(∇♭)) where ∇ is a connection on V and c(∇♭) ∈ h(Ω2 ⊗ gl(V)♭)
is a lifting of c(∇) such that d♭∇(c(∇♭)) = 0.
...
a morphism (∇, c(∇♭)) → (∇′, c(∇′♭)) is a 1-form ν♭ ... such that ... c(∇′♭) − c(∇♭) = d♭∇(ν♭) + ½[ν♭, ν♭].
...
the translation by ω ... acts on objects of C as (∇, c(∇♭)) ↦ (∇, c(∇♭) + ω) ...
For μ ∈ h(Ω1) the corresponding morphism (∇, c(∇♭)) → (∇, c(∇♭) + dμ) ... is defined by μ1♭ ...
```

页面图上 $\flat$ 一律紧贴 $\nabla$（$c(\nabla^\flat)$），不是 $c(\nabla)^\flat$。
- 原译（行 134/145/157）：`c(\nabla)^\flat`、`c(\nabla')^\flat`，共 11 处：

| 行 | 处数 | 例 |
|---|---|---|
| 134 | 3 | `(\nabla,c(\nabla)^\flat)`、`c(\nabla)^\flat\in h(\cdots)`、`d^\flat_\nabla(c(\nabla)^\flat)=0` |
| 145 | 4 | `(\nabla,c(\nabla)^\flat)\to(\nabla',c(\nabla')^\flat)` 两处，及 `c(\nabla')^\flat-c(\nabla)^\flat` 两处 |
| 157 | 4 | `(\nabla,c(\nabla)^\flat)\mapsto(\nabla,c(\nabla)^\flat+\omega)` 两处，及 `(\nabla,c(\nabla)^\flat)\to(\nabla,c(\nabla)^\flat+d\mu)` 两处 |

- 改后：全部改为 `c(\nabla^\flat)` / `c({\nabla'}^\flat)`。行 151 原本即写作 `c(\nabla^\flat)`、`c({\nabla'}^\flat)`，未动。
- 依据：p.134 页面图；且同块 (2.8.4.1)（行 136）与 2.8.6.1 后的说明（行 151）本来就用 $c(\nabla^\flat)$，原译前后自相矛盾。数学上 $c(\nabla^\flat)$ 是提升联络 $\nabla^\flat$ 的曲率，$c(\nabla)^\flat$ 则无所指。

### P1-3　p.133　“余调类”应为“上同调类”（2 处）

- 原文：`one checks that ζ is a cocycle whose class chD1(V) ∈ H3(C) = …`；`This is a cocycle ... whose cohomology class chDa(V) does not depend on ...`
- 原译：行 177“可以验证 $\zeta$ 是一个余循环，其余调类 $ch_1^{\mathcal{D}}(V)\in H^3(C)=\cdots$”；行 200“由 Stokes 公式，它是一个余循环，其余调类 $ch_a^{\mathcal{D}}(V)$ 不依赖于……”。
- 改后：两处均作“其上同调类”。
- 依据：`术语表.tsv` 有 `cohomology 上同调`；“余调类”非术语表词条，全书其余各处均用“上同调类”（本块行 77 亦用“Lie$^*$ 代数上同调类”）。

## P2 修改（3 处）

| # | 页码 | 原文位置 | 原译 | 改后 |
|---|---|---|---|---|
| 1 | p.130 页界 | 页界在“repeating the usual ｜ Weil construction with the trace map replaced by τV”句中 | `% [p.130]` 原在下一段“我们最感兴趣的是……”之前（行 80） | 移入行 77 句内“通常的”与“Weil 构造”之间；段内注释不改变排版，页界与底本一致 |
| 2 | p.134 页界 | 页界在“$\nabla_n:=$ ｜ $\sum t_i\nabla^i_n$”句中 | 行 193 末 `$\nabla_n:=$` 后空行，再接 `% [p.134]` 与 `$\sum t_i\nabla^i_n$`；空行使该式被断成两个段落（删空行后编译页数由 7 降为 6） | 删去空行，`$\nabla_n:=$` 下紧接 `% [p.134]` 与 `$\sum t_i\nabla^i_n$`，公式连续；复编译为 6 页，断行消失 |
| 3 | p.130（印） | “If V is induced, $V=F_{\mathcal D}$” | 行 85 `$V=F\mathcal{D}$`（$F$ 与 $\mathcal D$ 并列） | `$V=F_{\mathcal{D}}$`（$\mathcal D$ 为 $F$ 的下标，与页面图一致） |

## 遗留疑点（4 处，均为底本侧，译文照录未改）

1. **2.7.11 的 $V'$（行 22，原书 p.127/PDF p.129）**：底本印作 $V^\circ_{\xi'}\in\Xi_x(j_{x*}V')$，页面放大确认为撇号 $V'$（不是 $V^\circ$ 或 $V^\vee$）。但同句前文是 $V_\xi\in\Xi_x(j_{x*}V)$，配对为 $j_{x*}V\boxtimes j_{x*}V^\circ$，此处按数学应是 $V^\circ$。译文照录 $V'$，未改；建议核原书或勘误表登记。
2. **$\zeta_2$ 的 $\Gamma(\mathcal{Y}_3,\dots)$（行 173，原书 p.133/PDF p.135）**：页面图确为
   `ζ2 := −∂0*μ + ∂1*μ − ∂2*μ ∈ Γ(Y3, h(Ω1)) ⊂ Γ(Y2, h(Ω1 ⊗ gl(V)♭))`，
   首项下标 $3$ 与紧接的 $\subset\Gamma(\mathcal{Y}_2,\dots)$ 不一致；$\zeta_2$ 是 2-余链，首项应也是 $\mathcal{Y}_2$。底本如此，照录。
3. **Remark 中的 $\mu1^\flat$（行 157，原书 p.132/PDF p.134）**：页面图印作 $\mu 1^\flat$（$1$ 在基线、$\flat$ 上标），按上下文（用来定义态射的 1-形式）疑为 $\mu^\flat$ 之误。底本如此，照录。
4. **末段 $\chi_n:=p_0^*\chi_1+\cdots$（行 204，原书 p.134/PDF p.136）**：页面图下标确为 $1$（不是 $n-1$，也不是空白）。若按 2.8.8 的构造，$\chi$ 定义在 $\mathcal{Y}_0$ 上，此处更可能是 $p_0^*\chi$；若 $\chi_1$ 指 $\mathcal{Y}_1$ 上的提升，则需另有定义。底本如此，照录，语义待核。

## 其他观察（未计修改）

- `\srcnum{...}` 与 `\bdhead{...}` 连用时，`\bdhead` 的 `\par` 会使编号独占一行（本块 2.7.12、2.7.14、2.8.5、2.8.7、2.8.9 五处；页面图与底本为“2.8.9. Corollary.”同行）。这是 `preamble.tex:163-165` 的全局定义所致，02-02/02-04 等块同样如此，不属本块译错，未改；统稿若要消除，需改 preamble 或统一改用行内写法。
- `\mathcal{Y}_{\text{\text{é}t}}` 的嵌套 `\text` 多次出现，编译与显示正常（页面上为 $\mathcal{Y}_{\text{ét}}$），未作纯样式改动。

## 覆盖率

- **编号段落 15/15**：2.7.10、2.7.11、2.7.12、2.7.13、2.7.14、2.8.1–2.8.10；`\srcnum` 一一对应，无缺号、无重号（2.8 为节标题，由 `\section` 生成）。
- **无编号小节 21/21**：注 5（2.7.10 前、2.7.10 后、2.8.1 后、2.8.7 后、2.8.8 后）、引理 6（2.7.10、2.7.12、2.7.14(iii) 后、2.8.2、2.8.3、2.8.5）、证明 6（2.7.10、2.7.12、2.7.14、2.8.3、2.8.5、2.8.9）、命题 2（2.7.14、2.8.7）、推论 1（2.8.9）、定义 1（2.8.1）。
- **页标记 8/8**：`% [p.127]`–`% [p.134]`。其中 p.130 位于 2.8 导言段句中、p.134 位于 $\nabla_n:=$ 之后，与底本页界一致；其余六处在段首。
- **脚注 9/9**：源 103–111，对应译文 9 条（含 2.7.10 的“向量丛”注、$\Xi^{sp}$、$\Xi^{Lie}$、$\mathfrak{gl}(V)^\flat$ 的 Tate 扩张、$P^*_2$、2.7.4 记号、tr 解释、$cl$ 的含义、偶的刚性）。
- **带号公式 9/9**：2.7.10.1、2.7.12.1、2.7.14.1、2.7.14.2、2.7.14.3、2.7.14.4、2.8.3.1、2.8.4.1、2.8.6.1；`\tag` 编号与底本一致。
- **另行核对的行间/行内公式**：$V\otimes_{\mathcal D_{U_x}}K_x\simeq V_{(x)}$、$V\otimes_{F\otimes\mathcal D_{U_x}}(F\hat\otimes K_x)$、$R_\Delta=-R_x+\int_\eta$、$(d^\flat_\nabla)^2=ad_{c(\nabla)}$、$0\to h(V)_\eta\otimes h(V^\circ)_\eta\to\overline{\mathfrak{gl}}(V)^\natural_\eta\to\overline{\mathfrak{gl}}(V)_\eta\to 0$、$0\to\mathfrak{gl}_f(V_{(x)})\xrightarrow{\alpha}\mathfrak{gl}(V_{(x)})^\natural\xrightarrow{\beta}\mathfrak{gl}(V_{(x)})\to 0$、$\mathcal E(V)^{\flat\diamond}=\operatorname{Ker}(\tau)$、$\zeta_0,\zeta_1,\zeta_2$ 三式、$\rho_n(d\phi)=d\rho_n(\phi)+\sum(-1)^i\rho_{n-1}(\phi|_{\Delta^i_{n-1}})$、$ch_a^{\mathcal D}(V^\circ)=(-1)^{a+1}ch_a^{\mathcal D}(V)$、$\chi_n=p_0^*\chi_1+d_{\nabla^0_n}\mu_n+\frac12[\mu_n,\mu_n]$、$\mu_n=t_1p^*_{01}\mu+\cdots+t_np^*_{0n}\mu$。
- **$\boxtimes/\otimes$**：逐一核对 2.7.10–2.8.10 的全部出现，$\boxtimes$ 仅用于 $j_{x*}V\boxtimes j_{x*}V^\circ$、$V_\xi\boxtimes V^\circ_{\xi'}$、$j_*j^*(V\boxtimes V^\circ)$、$V\boxtimes\omega_X$；其余张量均为 $\otimes$，无混用。
- **编译**：临时包装 `源码/test_0211.tex`（`\input{preamble}` + `\input{chapters/02-11}`），`xelatex` 2 遍，退出码 0，输出 6 页，0 错误、0 警告。页 5 已复核 2.8.6 与 2.8.7 注中 $c(\nabla^\flat)$ 的显示，页 6 已复核 $\nabla_n=\sum t_i\nabla^i_n$ 连续成句。

## 核对记录

- 方法：先以文本层逐段对齐（`chunks_v2/02-11.txt` 548 行 ↔ `02-11.tex` 207 行），再对 p.129–p.136 八页全部读图；对 $F_{\mathcal D}$、$c(\nabla^\flat)$、$\zeta_2$、$\chi_n$、$\mu1^\flat$、$V'$ 六处作 4–6 倍局部放大确认。
- 编译备注：单章包装没有 `\chapter`，节标题显示为“0.1”；这是包装文件的计数器状态，不是译稿编号错误，全书 `main.tex` 中该节为 2.8。
- 未改 `\srcnum` 体系（仅删去重复的节号 2.8）、未新增 `\label/\ref`、未改 `\section` 层级，未触碰其余章节。
- 本轮改动仅涉及 `源码/chapters/02-11.tex` 与本草稿；未改 `preamble.tex`、`main.tex`。
