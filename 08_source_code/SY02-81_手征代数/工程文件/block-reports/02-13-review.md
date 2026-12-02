# 校订报告 02-13（2.8.17–2.9.2　jet 旗空间上的 Tate 结构；c-栈情形）

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 范围：原书 p.140–147（PDF p.142–149）；源文 `bd_src/chunks_v2/02-13.txt`（534 行）
- 译稿：`源码/chapters/02-13.tex`（161 行，21507 字节；`% [p.140]` 起 2.8.17，p.147 PBW 证明末 □ 止）
- 对照材料：`bd_src/pages/p142.png`–`p149.png`；对 p143 的 `π^*(Ω¹_Q⊗O_X)` 三处、p144 的 `Ω²_{JQ/X}` 直和项式另作局部 3 倍放大核对；`工程文件/术语表.tsv`；`工程文件/STYLE_GUIDE.md`

## 结论

**通过（P1 修 5 处／1 类；P2 修 2 处；遗留疑点 2 处，未改）。** 逐段比对 8 页原文：3 个编号段落（2.8.17、2.9.1、2.9.2）齐备且 `\srcnum` 一致；10 个无编号引导小节（注 3、定理 1、证明 2、练习 1、例 2、命题 1）全部有对应，无漏段；8 个带号公式（2.8.17.1–2.8.17.4、2.9.1.1、2.9.2.1–2.9.2.3）的 `\tag` 与原文一一对应；7 个脚注（120–126）齐备；8 个页标记（p.140–147）齐备。未发现术语张冠李戴、也未发现整段英文残留。

问题集中在**推前／拉回方向**：2.8.17 证明中的 `π^*`（拉回，上标星）被译者一律写成 `π_*`（推前，下标星），共 5 处。这是本块唯一具有数学后果的错误——`π^*(Ω¹_Q⊗O_X)`、`D_X⊗π^*(Ω¹_Q⊗O_X)≅Ω¹_{JQ/X}`、`(π^*Ω¹_Q⊗ω_X)_D≅Ω^{1r}_{JQ/X}` 与 `Ω²_{JQ/X}⊂(Ω¹_{JQ/X})^{⊗2}=D_X⊗(π^*Ω¹_Q⊗D_X⊗π^*Ω¹_Q)` 中 `π` 的作用方向若取反，同构式的两侧维数／层论含义即不成立；而同段落的 `π_*h(·)`、`Rπ_*h(·)`、`π_*O_{JQ}` 在底本中确为推前，译者在那里正确，故错误只在 `π^*` 的五处。已全部按页面图改正。另修 2 处 P2（一处破句、一处"模拟凝聚"笔误）。

改后以临时包装 `_rev0213.tex`（`\input{preamble}` + `\begin{document}\input{chapters/02-13}\end{document}`）xelatex 两遍编译：exit 0，5 页，`!` 错误 0，`Missing character` 0，Overfull 0，Underfull 0。包装与中间文件已删除，`源码/` 未留多余文件。

## P1 修改清单（5 处／1 类）

### P1-1　原书 p.141–142（PDF p.143–144）　2.8.17 证明：`π^*`（拉回）误作 `π_*`（推前）（5 处）

- 原文（p.143 第 7–10 行、p.144 第 1–3 行）：
```
The morphism of O_{JQ}-modules π^*(Ω¹_Q ⊗ O_X) → Ω¹_{JQ/X} yields an isomorphism
of left O_{JQ}[D_X]-modules D_X ⊗ π^*(Ω¹_Q ⊗ O_X) ≅ Ω¹_{JQ/X} or right
O_{JQ}[D_X]-modules (π^*Ω¹_Q ⊗ ω_X)_D ≅ Ω^{1r}_{JQ/X}.
... Ω²_{JQ/X} is a direct summand in (Ω¹_{JQ/X})^{⊗2} =
D_X ⊗ (π^*Ω¹_Q ⊗ D_X ⊗ π^*Ω¹_Q); ...
```
（`π` 上为**上标星**，即 `π` 为 `JQ → Q_X` 时的拉回；紧接下句 "Therefore π_*h(Ω¹_{JQ/X}) = Rπ_*h(Ω¹_{JQ/X}) = … ⊗ π_*O_{JQ}" 中的 `π_*` 才是取下标的推前，底本此处混用两种记号。）

- 原译（行 26、43）：
```
$\mathcal{O}_{\mathcal{J}Q}$-模的态射 $\pi_*(\Omega^1_Q\otimes\mathcal{O}_X)\to\Omega^1_{\mathcal{J}Q/X}$
$\mathcal{D}_X\otimes\pi_*(\Omega^1_Q\otimes\mathcal{O}_X)\xrightarrow{\ \sim\ }\Omega^1_{\mathcal{J}Q/X}$
$(\pi_*\Omega^1_Q\otimes\omega_X)_{\mathcal{D}}\xrightarrow{\ \sim\ }\Omega^{1r}_{\mathcal{J}Q/X}$
$\mathcal{D}_X\otimes(\pi_*\Omega^1_Q\otimes\mathcal{D}_X\otimes\pi_*\Omega^1_Q)$
```
- 改后：
```
$\pi^*(\Omega^1_Q\otimes\mathcal{O}_X)\to\Omega^1_{\mathcal{J}Q/X}$
$\mathcal{D}_X\otimes\pi^*(\Omega^1_Q\otimes\mathcal{O}_X)\xrightarrow{\ \sim\ }\Omega^1_{\mathcal{J}Q/X}$
$(\pi^*\Omega^1_Q\otimes\omega_X)_{\mathcal{D}}\xrightarrow{\ \sim\ }\Omega^{1r}_{\mathcal{J}Q/X}$
$\mathcal{D}_X\otimes(\pi^*\Omega^1_Q\otimes\mathcal{D}_X\otimes\pi^*\Omega^1_Q)$
```
- 依据：底本这几处 `π` 后的星号明显高于 x 高度（p143/p144 放大图可辨），与紧随其后的 `π_*h(·)`、`Rπ_*h(·)`、`π_*O_{JQ}`（星号在基线下方）字形不同。数学上 `Ω¹_{JQ/X}` 由 `π^*Ω¹_Q` 与 `dO_{JQ}` 生成，`D_X⊗π^*(Ω¹_Q⊗O_X) ≅ Ω¹_{JQ/X}` 正是左 `D_X`-模版本的"pullback 描述"；若取 `π_*`，该同构在纤维次数上不成立（`π_*` 是沿 `π` 推前、取截面，不是一个 `O_{JQ}`-模的有限生成对象），故属公式错误而非排印偏好。同段其余 `π_*` 已逐一核对，未误改。

## P2 修改清单（2 处）

### P2-1　行 64　2.8.17 证明 (ii)：介词"对"致破句

- 原文（p.145）：
```
The pair (E(Θ_{JG})^♭, α_γ) satisfies the conditions from 2.8.16.
```
- 原译：
```
对 $(\mathcal{E}(\Theta_{\mathcal{J}G})^\flat,\alpha_\gamma)$ 满足 2.8.16 的条件。
```
- 改后：
```
二元组 $(\mathcal{E}(\Theta_{\mathcal{J}G})^\flat,\alpha_\gamma)$ 满足 2.8.16 的条件。
```
- 依据："对……满足……"缺谓语，句子不成立；补出主语"二元组"（the pair）即通顺，且与该句下文的"由同处的命题，它给出……"衔接。

### P2-2　行 124　2.9.2：`模拟凝聚` 笔误

- 原文（p.146）：
```
Then left, resp. right, L-modules are the same as left (resp. right) U(L)-modules
which are quasi-coherent as O_X-modules.
```
- 原译：
```
……与作为 $\mathcal{O}_X$-模拟凝聚的左（分别地，右）$U(\mathcal{L})$-模相同。
```
- 改后：
```
……与作为 $\mathcal{O}_X$-模拟凝聚的左（分别地，右）$U(\mathcal{L})$-模相同。
```
- 依据：`quasi-coherent` 在全稿统一作"拟凝聚"；"模拟凝聚"会被读成"模拟·凝聚"，是明显笔误。

## 未改动但已核对的要点（抽样）

- **公式与编号**：8 个 `\tag` 与原文逐条对照，编号、符号（`Ω^{1r}_{JQ/X}` 的上标 `1r`、`Ω^{1closed}_Q` 的 `1closed`、`C^{(a)′}`、`U_t^{(\ge a)}`、`({\ast})_a`、`t^{a-1}`）均正确；`h(DR_{JQ/X})_{[1,2)}` 的下标区间共 7 处均为 `[1,2)`，无一写成 `[1,2]`。
- **左右与正负**：`σ^κ_{fν}=σ^κ_ν+2ρ⊗d log f`（`+2ρ`，非 `−`）、`γ_{fν}=ρ⊗d log f+γ_ν`、`b^{♭+♯}_D`、`b̃^{♭/2−♭}_D`、`a/2(id+σ^κ_ν)` 均与底本一致。
- **符号体例**：`\mathcal{L}^\diamond`（底本菱形号）、`\mathcal{L}^-_\dagger`、`b̃^♭_D`、`b^μ_D`、`h^μ_D`、`T_X` 等逐一对照页面图无误；`\boxtimes` 在本块未出现（底本亦无），`\otimes` 用法正确。
- **术语**：Tate 结构／Tate 扩张、Miura oper、李代数胚、包络代数、归纳概形、主齐性空间、增广复合张量范畴、旗空间、jet 概形 均与 `术语表.tsv` 及本书前块（01-03、02-02、02-11 等）一致；`torsor` 首现括注（行 14）保留。
- **段落覆盖**：2.9 引言（六段）、2.9.1（引言段 + 注 (i)(ii) + 两段 + 例 (i)(ii) + 例）、2.9.2（引言段 + 注 (i)(ii) + "Notice that Sym L…" 段 + 命题 + 证明）逐段对应，无缺失、无并段。
- **脚注**：120–126 七条脚注内容与底本逐句对应（含 126 的 "left inverse … u·1 ∈ O_X[t]" 细节）。

## 遗留疑点（2 处，均未改）

1. **p.146 注 (ii) 底本自身残缺**：原文作 “……L^◇ is a Lie O_X-algebra which is O_X-quasi-coherent Θ_X is.”（句末缺 `if`）。译文按语义补成“且只要 Θ_X 是 O_X-拟凝聚的，它就是 O_X-拟凝聚的”。补全方向与 2.9.1 上下文（`L^◇` 由 `L` 与 `Θ_X` 生成）相符，但属译者的重建而非逐字对译，建议日后若能核对原书影印本再加脚注说明。**未改。**
2. **“自同构群归纳概形”（行 78）**：底本 “the group ind-scheme of automorphisms of the formal ball”，现译按“自同构群 + 归纳概形”顺排，可读但略拗口；若全稿有统一说法（如“自同构的归纳群概形”）可一并调整。属体例层面，**未改。**

## 自查备注

- **2.9 节标题层级**：本块按施工计划在 2.9 处排 `\section{Harish-Chandra 情形与 c-栈情形}`（2.9.1、2.9.2 均在本块内，2.9.3 起归 02-14），层级正确；若 Lead 后续调整全文章节划分，需同步检查 02-14 不在开头重复 `\section`。
- **未改动的 `\pi_*`**：本块余下 9 处 `\pi_*`（推前，含 `R\pi_*h(\cdot)`、`\pi_*\mathcal{O}_{\mathcal{J}Q}`）逐处对照页面图，均为底本的下标星，未误改；`[1,2)` 区间 7 处无一写成 `[1,2]`。

## 覆盖率

| 项目 | 底本 | 译稿 | 状态 |
|---|---|---|---|
| 编号段落 | 2.8.17、2.9.1、2.9.2 | 同（`\srcnum` 3 处） | 全覆盖，编号一致 |
| 无编号引导小节 | 注 3、定理 1、证明 2、练习 1、例 2、命题 1 | 同（`\bdhead` 10 处） | 全覆盖 |
| 带号公式 | 2.8.17.1–.4、2.9.1.1、2.9.2.1–.3（8 个） | 同（`\tag` 8 个） | 全覆盖，编号一致 |
| 脚注 | 120–126（7 条） | 同（`\footnote` 7 处） | 全覆盖 |
| 页标记 | p.140–147（8 页） | `% [p.140]`–`% [p.147]` | 齐备 |
| 公式核对 | — | 逐式对照页面图（含 4 处局部放大） | 100% |
| 编译 | — | xelatex ×2，exit 0，5 页，无 error/missing char/overfull | 通过 |
