# ch07b 报告 —— §4.7 整体对偶的证明

## 1. 页范围与结构

| 项 | 内容 |
|---|---|
| 原文页 | PDF **p.35（第 14 行起）– p.47（第 23 行止）**，共 13 页 |
| 起点 | p.35 第二段 "From the analysis in section 4.2 we know…"，即 §4.7 正文开始；p.35 顶部那段 Remark 4.6 已由 ch07.tex 译出，本块不重复 |
| 终点 | p.47 末句 "…as a $Z(G)$-torsor over $\mathcal Isom(\widetilde{LHS}/Z,\widetilde{RHS}/Z)|_{\mathrm{Hom}(\pi_1({}^LG),P^D)\times P}$." |
| 节 | 4.7（全节）+ 4.7.1 / 4.7.2 / 4.7.3 三个 run-in 小标题 |
| 不在本块 | p.47 第 24 行起的 "5 Extensions and refinements"、"5.1 Extension to reductive groups"（属 ch08） |

## 2. 编号条目

**编号公式 14 个，连续 (16)–(29)**（编译后 aux 核对：`eq:16`…`eq:29` 共 14 条，编号逐一对应）：

| 公式 | 内容 | 页 |
|---|---|---|
| (16) | $\Higgs_0\xrightarrow{\sim}({}^L\Higgs)^D,$ | p.35 |
| (17) | $\Higgs_{0,\Ctil}\xrightarrow{\sim}({}^L\Higgs_{\Ctil})^D,$ | p.35 |
| (18) | 三角形交换图（$\mathrm{coroot}_{\mathfrak g}$ 在顶） | p.35 |
| (19) | $0\to{}^LP_{\Ctil}\to{}^L\Higgs_{\Ctil}\to\pi_1({}^LG)\to0.$ | p.36 |
| (20) | $\nu((\tilde x_1,\phi_1),(\tilde x_2,\phi_2)):\pi_1({}^LG)\to{}^LP_{\Ctil}$ | p.38 |
| (21) | $0\to BZ(G)\to\Higgs_{0,\Ctil}\xrightarrow{\mathbf{pr}}P_{\Ctil}\to0.$ | p.38 |
| (22) | $N(\cdot,\cdot):=\mathcal M_{\tilde x_1,\tilde x_2}\otimes(\bm{\Phi}_1^{-1}\otimes\bm{\Phi}_2)$ | p.41 |
| (23) | $0\to T/Z(G)\to N(\cdot,\cdot)/Z(G)\to P_{\Ctil}\to0$ | p.41 |
| (24) | $\phi_{N(\cdot,\cdot)}=({{}^L\mathbf e}_{\tilde x_1}-{{}^L\mathbf e}_{\tilde x_2})-(\phi_{\bm\Phi_1}-\phi_{\bm\Phi_2})=\nu(\cdot)\circ{}^L\mathbf q$ | p.44 |
| (25) | $0\to T/Z(G)\to N/Z(G)\to P\to0$ | p.44 |
| (26) | $0\to\mathbb G_m\to\mathcal P\to\underline{P}^D\to0,$ | p.45 |
| (27) | $0\to\mathbb G_m\to\nu^*\mathcal P\to\underline{\pi_1({}^LG)}\to0.$ | p.45 |
| (28) | 四列五行、纵向箭头一律向上的短正合列图 | p.47 |
| (29) | $\widetilde{LHS}\big|_{\mathrm{Hom}(\pi_1({}^LG),P^D)\times P}={}^{LHS}\times_{Z(G)}T$ 两行 | p.47 |

**定理类 9 个**（`lem`/`rem`/`thm`，均不传数字可选参，按节自动编号；独占编译时 section=0，故显示为 0.x，接入 main.tex 后为 4.x）：

| 原文编号 | 环境 | 页 |
|---|---|---|
| Lemma 4.7 | `lem` | p.37 |
| Lemma 4.8 | `lem` | p.38 |
| Remark 4.9 | `rem` | p.39 |
| Lemma 4.10 (a)(b)(c) | `lem` + `enumerate` | p.39 |
| Lemma 4.11 | `lem` | p.41 |
| Lemma 4.12 | `lem` | p.42 |
| Theorem 4.13 (a)(b) | `thm` + `enumerate` | p.42 |
| Lemma 4.14 | `lem` | p.44 |
| Remark 4.15 | `rem` | p.46 |

**无编号展示 43 处**（`\[ … \]`）。**图示**：`(18)`、`(28)` 两个带编号图用 `tikzcd`；另有 5 张内嵌交换图用 `tikzcd`（p.36 短正合列映射图；p.43 扩张图 $0\to T\to\bm\Phi\to P\to0$；p.42 Theorem 4.13(b) 与 p.43 的群胚同构图；p.40 扩张同构图），p.39 Lemma 4.10 证明中的拉回方块用 `tikzpicture`（中央带 `\square`）。`proof` 环境 5 个。

## 3. 译注

**3 条**（`yizhu` 环境，自动编号「译注 1/2/3」，正文不手写编号）：

1. **译注 1**（p.36，紧接"选取 (19) 的一个分裂，等价于选取一个与群结构相容的平凡化"）：说明 neutralization 译作「平凡化」的理由，与「可平凡化的 $Z(G)$-gerbe」同词根。依据：本书术语表 + 原著 p.36 上下文（I 级）。
2. **译注 2**（§4.7.2，$\mathcal L_{\tilde x}$ 的扩张式之后）：说明「方形结构」（square structure）是谱数据上由 $T$-主齐性空间、扭变 $\mathbf i$、标架 $\mathbf b$ 一并张量积给出的附加群结构，并指向本节 Remark 4.9。依据：原著 p.39 Remark 4.9 自述（A 级）。
3. **译注 3**（Remark 4.15 中"改用跷跷板定理"处）：跷跷板定理（see-saw theorem）出处 [Mumford, *Abelian Varieties*] Ⅱ §5。依据：本书术语表已定条 + Mumford 经典教材（A 级）。

## 4. 回图核对过的符号（逐个）

文本层会丢 `\bar`/`\tilde`/`\underline`/`\bm`，并把 `\mathcal`/`\mathbb`/斜体压成同一字形；凡区别只在字形上的，都用 `crop.py` 裁原页（900–1600 dpi）后用 `read_image` 看清再落笔。逐条：

| # | 符号 | 文本层给的 | 回图定案 | 页/dpi |
|---|---|---|---|---|
| 1 | (16) 主式 | `Higgs0 −→(LHiggs)D` | $\Higgs_0\xrightarrow{\sim}({}^L\Higgs)^D$；原文主字体为花体 H+斜体 iggs，本书统一用既有宏 `\Higgs` | p.35 / 1000 |
| 2 | (17) 下标 | `0, eC` | $0,\Ctil$（波浪号在 C 上） | p.35 / 1000 |
| 3 | (18) 左箭头标签 | `e′˜x` | $\mathbf e'_{\tilde x}$（粗体 e，撇在上标位） | p.35 / 1000 |
| 4 | (18) 右箭头标签 | `eD′˜x` | $\mathbf e^{D\prime}_{\tilde x}$：**D 与撇同为上标，且没有 `{}^L` 前缀** | p.35 / 1000 |
| 5 | (18) 顶点 | `corootg` | $\mathrm{coroot}_{\mathfrak g}$（正体 coroot，Fraktur g） | p.35 / 1000 |
| 6 | 分支群 | `Z(LG)∧ = Hom(Z(LG), C×)` | $Z({}^LG)^\wedge=\mathrm{Hom}(Z({}^LG),\mathbb C^\times)$，C 为黑板体 | p.35 / 1200 |
| 7 | 格同构 | `LΛ ∼= Λ∨` | ${}^L\Lambda\cong\Lambda^\vee$ | p.35 / 1200 |
| 8 | 算子标签 | `Transλ,˜x`、`Tensλ,˜x` | 上标形式 $\mathrm{Trans}^{\lambda,\tilde x}$、$\mathrm{Tens}^{\lambda,\tilde x}$ | p.35 / 1400 |
| 9 | (19) 对偶列首项下方 | 一对短竖线 + `BZ(G)` | `\pi_1({}^LG)^D\underset{BZ(G)}{\|}`（原文以双竖线标注"该项即 BZ(G)"） | p.36 / 1100 |
| 10 | p.36 映射图 | `Le′`、`Le`、`Lq` | ${}^L\mathbf e'_{\tilde x}$、${}^L\mathbf e_{\tilde x}$、${}^L\mathbf q$；**q 是粗体**，标签在箭头下方 | p.36 / 1100 |
| 11 | p.37 覆盖 | `eC0_RHS →eC0` | $\Ctil^0_{RHS}\to\Ctil^0$（RHS 斜体下标） | p.37 / 1100 |
| 12 | p.37 群胚 | `U RHS`、`R RHS` | 花体 $\mathcal U_{RHS}$、$\mathcal R_{RHS}$ | p.37 / 1100 |
| 13 | p.38 点 | `L ∈ LP D eC` | 黑板体 $\mathbb L$（与 p.44 的 $(\sigma^*N)_{\mathbb L}$ 同一符号） | p.38、p.44 / 1100 |
| 14 | p.39 谱数据三元组 | `(L, i, b)` | $(\mathcal L,\mathbf i,\mathbf b)$：L 花体、i 与 b **粗体** | p.39 / 1000 |
| 15 | p.39 拉回方块 | `σx` + 中央方框 | $\sigma_{\tilde x}$，中央为 `\square`（笛卡儿方块的标记） | p.39 / 1000 |
| 16 | p.40 扩张 $\bm\Phi$ | `Φ` | **粗体** $\bm\Phi$（不是普通 $\Phi$） | p.40 / 1000 |
| 17 | p.40 线丛 | `L′x̃` | $\mathcal L'_{\tilde x}$（花体 L 加撇） | p.40 / 1000 |
| 18 | p.41 记号 | `N((...))`、`M x̃1x̃2` | $N$ 为普通斜体（不加粗）；$\mathcal M_{\tilde x_1,\tilde x_2}$ 为花体 | p.41 / 1100 |
| 19 | p.42 同构 $l$ | `l : Higgs0` | 小写斜体 $l$ | p.42 / 1000 |
| 20 | p.42 图 | `r`、`u` | **正体** $\mathrm r$、$\mathrm u$；$\cong$ 标在箭头**下方**，$\Rightarrow$ 为纵向下行双箭头 | p.42 / 1000 |
| 21 | p.43 同构 $\mathbf a_{\Ctil}$ | `a eC` | **粗体** $\mathbf a_{\Ctil}$（正体粗 a） | p.43 / 1100 |
| 22 | p.43 Poincaré 主齐性空间 | `P →P eC × LP eC` | 花体 $\mathcal P$（不是 $\mathbb P$），与 (26) 同一符号 | p.43、p.45 / 1100 |
| 23 | p.44 投影 | `Lq` | ${}^L\mathbf q$ 粗体 | p.44 / 1100 |
| 24 | p.44 (i)(ii) 记号 | `LHS N,L` | 左上前缀 + 以逗号开头的下标：${}^{LHS}N_{,\mathbb L}$、${}^{RHS}N_{,\mathbb L}$ | p.44 / 1000 |
| 25 | p.45 (26) 右端 | `P` + 细横线 + `D` | $\underline{P}^D$（下划线 = 常值群概形） | p.45 / 1100 |
| 26 | p.45 (27) 右端 | `π1(LG)` + 细横线 | $\underline{\pi_1({}^LG)}$（同样带下划线） | p.45 / 1100 |
| 27 | p.45 Ext 链 | `(†)`、`(‡)` | 作等号上标：`\overset{(\dagger)}{=}`、`\overset{(\ddagger)}{=}` | p.45 / 1100 |
| 28 | p.46 Remark 4.15 | `LHS`、`RHS` | **无波浪号**的左上前缀 ${}^{LHS}$、${}^{RHS}$ | p.46 / 1100 |
| 29 | p.47 (28) 图 | 纯文本层几乎无箭头信息 | 纵向箭头**全部向上**（上端、下端各两个 `0`）；两个 $\mathrm{coroot}$ 之间为双线 `═`；第一列两个 $\mathrm{coroot}$ 之间为 `‖` | p.47 / 1400 |
| 30 | p.47 (29) | `LHS` | **带波浪号** $\widetilde{LHS}$、$\widetilde{RHS}$（与 #28 成对照） | p.47 / 1100 |
| 31 | p.47 $\mathcal Isom$ | `Isom` | 花体 I + 正体 som：`\mathcal{I}\mathrm{som}` | p.47 / 1100 |
| 32 | p.47 triv | `triv0`、`triv` | **粗体** $\mathbf{triv}_0$、$\mathbf{triv}$ | p.47 / 1100 |

## 5. 原文笔误（译文一律照原文，仅在 `% [Tutor Note: …]` 留痕）

| # | 页 | 原文 | 应为 | 处理 |
|---|---|---|---|---|
| 1 | p.37 | "a etale Galois cover" | an étale | 中文不体现冠词，行末 Tutor Note + 本表 |
| 2 | p.39 | "The ideni-tity isomorphism"（页末断词） | identity | 同上 |
| 3 | p.40 | "is isomorphisc to" | isomorphic | 同上 |
| 4 | p.42 | "tensorizaton operators" | tensorization | 同上 |
| 5 | p.43 | "construct a isomorphism of groupoids" | an isomorphism | 同上 |
| 6 | p.43、p.45 | "Poincare"（多处脱重音） | Poincaré | 同上 |
| 7 | p.43 | $\mathbf a^{-1}_{\Ctil}(\tilde x,\phi)=(\tilde x,((\mathrm{id}\times\phi)^*\mathcal P).$ 括号不配对（3 开 2 闭） | 应有第 3 个右括号 | **照原样排**，行末 Tutor Note |
| 8 | p.45 | "the sequence 25 is split" | the sequence (25) | 照原文（中文作"序列 25"），Tutor Note |
| 9 | p.45 | `\mathrm{Ext}^1_P(\pi_1({}^LG),\mathbb G_m))` 多一个右括号 | 应为一个 | 照原文，Tutor Note |
| 10 | p.47 | `{}^LL\to\pi_1({}^LG)`（"surjective homomorphism"） | 疑为 `{}^L\Lambda\to\pi_1({}^LG)` | 照原文 `{}^LL`，Tutor Note，**待核**（见 §6） |
| 11 | p.41 | `\mathbf{pr}:\Higgs_{0,P_{\Ctil}}\to P_{\Ctil}`（下标 "0,P_C̃"） | 本节他处一律 `\Higgs_{0,\Ctil}` | 照原文，Tutor Note |
| 12 | p.41 | "…/Z(G) Pulling back the $Z(G)$-torsor…" 句末缺句点 | 应有句点 | 中文按句读断开，Tutor Note |

另注：p.35 (18) 右箭头标签写作 $\mathbf e^{D\prime}_{\tilde x}$，与同页正文的 ${}^L\mathbf e'_{\tilde x}$ 记法不同（缺 `L`、`D` 进了上标）。**未判为笔误**：ch07.tex:181 所据的 p.34 原文已有同一记号，属作者习惯，照原文排。

## 6. 真实卡住的 gap 与查证过程

1. **p.36 的 `BZ(G)` 标注（结构 gap，已解决）**。文本层只给出 `π1(LG)D` 与下方孤立的 `BZ(G)`，看不出二者如何连接。裁 p.36 该行（1100 dpi）后确认：$\pi_1({}^LG)^D$ 正下方画一对**短竖线 ‖**，`BZ(G)` 标在竖线之下，表示"该项即 $BZ(G)$"。LaTeX 无现成写法，最终用 `\underset{BZ(G)}{\|}` 复现，并加 Tutor Note 说明。

2. **p.44–p.47 的 `${}^{LHS}$ 与 $\widetilde{LHS}$ 之别（文本层不可判，已解决）**。文本层里两者都退化成 `LHS`，一开始怀疑是同一记号的两种排版错误。逐处回图（p.44 (i)(ii)、p.46 Remark 4.15、p.47 (29) 三处，1000–1100 dpi）后确认这是**两套自洽的记号**：左上前缀 ${}^{LHS}$/${}^{RHS}$ 记 $Z(G)$-主齐性空间，波浪号 $\widetilde{LHS}/\widetilde{RHS}$ 记 $T$-主齐性空间；p.44 与 p.46 用前者，p.47 的 (29) 与 $\mathcal Isom$ 用后者。故不作笔误处理。

3. **(28) 的箭头方向（文本层完全无信息，已解决）**。文本层只剩节点文字与一堆 IMAGE 细线。裁 p.47 该图（1400 dpi）后确认：**四列中所有纵向箭头一律向上**，上端与下端各有两个 `0`，第一列两个 $\mathrm{coroot}$ 之间是 `‖`，第三、四行之间的两个 $\mathrm{coroot}$ 之间是双线 `═`。初稿按"从上往下"排错，回图后整体翻转（`\arrow[u]`）。

4. **p.47 的 `{}^LL`（未决，标待核）**。回图确认字面就是 `${}^LL\to\pi_1({}^LG)$`（斜体 L，非 $\Lambda$），不是文本层抽取错误。但 (28) 第二行用的却是 ${}^L\Lambda$，且数学上只有沿 ${}^L\Lambda\to\pi_1({}^LG)$ 拉回 (19) 才能得到 (28) 的第二行，故极可能是笔误。**未擅自改**：照原文排 `${}^LL$`，加 Tutor Note 并在本表登记。查证范围：只核了本 PDF 该处字形与上下文，未获取 arXiv 源码或其他版本，故不能断言。→ 待核。

5. **术语 gap：square structure / neutralization（已用译注定案）**。术语表未收这两条，ch06/ch07 也未出现。`neutralization` 定译「平凡化」（与"可平凡化的 gerbe"同根，且与 p.36 "splitting ⟺ neutralization" 的等价陈述一致）；`square structure` 定译「方形结构」，并在译注 2 说明其含义，避免读者误以为是几何对象的方形。两条都写进 handoff。

6. **p.43 花体 $\mathcal P$ 与 p.45 (26) 的同一性（已解决）**。文本层 `P` 无法区分 $\mathbb P$ / $\mathcal P$ / $P$。分别裁 p.43 与 p.45 两处（1100 dpi）比对，字形一致，均为花体 $\mathcal P$；而粗模空间用的 $P$ 是普通斜体。已统一。

7. **p.42 Theorem 4.13(b) 图中 `r`、`u` 的正斜体（已解决）**。250 dpi 下看像斜体，放大到 1000 dpi 后确认是**正体** $\mathrm r$、$\mathrm u$，与 $l$（斜体）不同 —— 原文对这三个映射有意作了字形区分。

## 7. 编译自查

```
cd 源码 && xelatex -interaction=nonstopmode _t_ch07b.tex
```

* 退出码 0；`_t_ch07b.log` 中 `^! ` **0 个**、`Missing character` **0 个**、`Overfull` **0 个**；输出 **11 页**。
* aux 核对：`eq:16`…`eq:29` 共 14 条，编号连续，无跳号。
* 另有 9 条 `Underfull \hbox`（中文行末拉伸，前文各 chunk 同样存在）与 1 条 `Font Warning: TU/FandolSong-Regular(0)/b/it undefined`（`yizhu` 环境标题的 CJK 粗斜体缺字形，来自 preamble 的既有设定，不影响排版与字数要求），均非本块引入的可修项。
* 未改 `main.tex`、`preamble.tex` 或任何他人 chunk；本文件顶部只加了 7 个 `\providecommand`（`\cU \cR \cP \cM \cI \bL \Lcoroot`），均用 `\providecommand` 以免与别处冲突。

## 8. 交接摘要

见 `工程文件/handoff/ch07b.md`。要点：`\Higgs` 是 `\mathbf` 而非原文花体（本书既定）；`\bm{\Phi}` 必须用 `bm`（`\mathbf\Phi` 会触发 57 次 Missing character）；`{}^{LHS}` 与 `\widetilde{LHS}` 不可互换；`N_{,\mathbb L}` 下标以逗号开头是原文写法，不是笔误。
