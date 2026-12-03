# notes_S10

## 覆盖

- 文件/节/行范围：
  - 中文 `08_source_code/SY02-82_调和分析迹公式与志村簇（Clay 4）/源码/chapters/p01f.tex` 第 1–558 行；英文 `源码en/p01f.tex` 第 1–944 行。
  - 中文 1–3 行为源文件注释（“Arthur，《迹公式导论》，第二部分第 29–30 节…”），5 行为 `\providecommand{\iddots}`，7 行为 `\section{稳定迹公式}`（英文 7 行 `\section{The Stable Trace Formula}`），558 行为 `\clearpage`。即本切片 = §29 **稳定迹公式**全部，无跨节残段；§30 从 p01f.tex:559（英文 945）起，不在本片。
- 切块：按空行切分，中文 74 块、英文 74 块，逐块 1:1 完全对齐（块首末位置一一对应，无增删块；块内句数逐块相同）。中文行数约为英文的 0.59 倍，属汉英排版密度差异（英文每段多硬换行）。
- 中文 PDF 页实测（`tools/find_page.py` 文本层逐字命中）：**PDF 198–212 = 印刷 185–199**，与任务书完全一致。
  - §29 标题在 PDF p.198 顶部，与页眉同页（该页页眉已作「29 稳定迹公式」），故起点就是 p.198；p.212 末为推论 29.10 与本节末段；p.213 起为「30 经典群的表示」。无跨节页。

| 源码行 | 内容 | PDF | 印刷 |
|---|---|---|---|
| 7 | §29 标题 | 198 | 185 |
| 136–153 | $K$-群定义（两种附加结构、直和/不交并约定） | 201 | 188 |
| 155–162 | $K$-群上的不变迹公式 (29.7) | 202 | 189 |
| 172–176 | 转移因子 $\Delta_V$ 作为首要对象 | 203 | 190 |
| 204–214 | (29.11) $f'(\delta')=\sum_\gamma\Delta_G(\delta',\gamma)f_G(\gamma)$、对偶满射列 | 204 | 191 |
| 228–257 | 内窥族 $\mathcal E_{M'}(G)$、$\iota_{M'}(G,G')$、(29.12)(29.13) | 204–205 | 191–192 |
| 289–295 | 猜想（推广的基本引理）(29.17) | 206 | 193 |
| 299–309 | 定理 29.3 | 206 | 193 |
| 343–349 | 定理 29.4 | 207 | 194 |
| 367–377 | 定理 29.5 | 207 | 194 |
| 391–397 | 定理 29.6 | 208 | 195 |
| 427–439 | 命题 29.7 | 209 | 196 |
| 459–471 | 命题 29.8 | 210 | 197 |
| 508–528 | 推论 29.9（内窥/稳定迹公式 (29.28)） | 211 | 198 |
| 540–550 | 推论 29.10 | 212 | 199 |

## 核对方式与结果

- **显示公式**：55 个 `\[...\]` + 33 个 `equation` + 2 个 `align*` = 90 个，中英逐块比对（统一 `\text{...}` 内容与全部空白后）**完全一致** → 无符号、系数、上下标、编号级别的公式错。
- **行内公式**：74 块逐块比对（先剔除 10 条译者脚注中的数学）。差异只有三类书写噪声：`\mathcal{H}` vs `\mathcal H`（花括号）、`r_M^G` vs `r^G_M` / `G_V^Z` vs `G^Z_V` 一类上下标次序（渲染同义）、`SequenceMatcher` 在同一块内的分词换位。**无实质改动**。
- **环境计数**（中英完全相同）：`theorem` 4、`proposition` 4、`corollary` 2、`subequations` 4、`equation` 33、`align*` 2、`cases` 2、`split` 3；定理类合计 10 个。另有 1 个**非环境的猜想**（289 行 `\noindent\textbf{猜想。}`，英文对应 “Conjecture. (A generalization of the fundamental lemma.)”）。
- **编号引用**：用正则 `(29|23|22...)\.\d+|§\d+|第\d+节|年份` 抽出中英各 101 条，序列完全一致（仅块内换位：中 38 行 ↔ 英 64 行的 (29.1)、中 74 行 ↔ 英 126 行的 (29.1)）。(29.4)(29.7)(29.9)–(29.29) 的“由…得到”“对偶于”“是…的一般类似物”等引用均对得上。
- **人名**：Langlands、Shelstad、Kottwitz、Vogan、Arthur 出现次数中英一致（按行数统计时 Langlands 英 10 行/中 8 行、Shelstad 6/5，是因为中文有两行各含两次，按出现次数核后相同）→ 无漏译人名。
- **定理类陈述 100% 逐句核对**：命题 29.1/29.2、定理 29.3/29.4/29.5/29.6、命题 29.7/29.8、推论 29.9/29.10 的 (a)(b) 断言全部对照，重点句包括：
  - 29.3(b)/29.5(b)：“除非 $M'=M^*$，否则为零；在 $M'=M^*$ 时，它是稳定的” ↔ “vanishes unless $M'=M^*$, in which case it is stable”；
  - 29.4(b)/29.6(b)：“对 $\Delta^{\mathcal E}$ 中不属于 $\Delta$ 的任意 $\delta$，有 $b^G(\delta)=0$” ↔ “in the complement of $\Delta(...)$ in $\Delta^{\mathcal E}(...)$”；
  - 命题 29.7/29.8 的展开式与 $I_{\mathrm{orb}}$、$I_{t,\mathrm{unit}}$ 的分解（含 $\mathcal L_0$ 与 $\Gamma^{\mathcal E}$、$\Pi^{\mathcal E}_t$ 的指标）；
  - 推论 29.9 的 (29.28(a)) 内窥迹公式与 (29.28(b)) 稳定迹公式；
  - 推论 29.10 的 $S^G_{t,\mathrm{disc}}(f)$ 与 (30.2) 分解的方向（“$I_{t,\mathrm{disc}}=\sum_{G'}\iota(G,G')bS^{G'}_{t,\mathrm{disc}}(f')$”）。
  全部与英文一致，无条件强弱、量词、数字方向偏差。
- **正文覆盖**：74 块全部通读并逐块对照（远超“正文 ≥90%”）；脚注（10 条译注）全读，无图注（本节 0 图 0 表）。

## 存疑（C 级，未入台账）

1. `源码/chapters/p01f.tex:222`：「上述构造以 $G$ 的局部内窥数据的乘积 $G'_V$ 为基础。」英文：“The constructions above were given in terms of products $G'_V$ of local endoscopic data for $G$.” 下一句才是 “The stabilization is based primarily on global endoscopic data.”（「稳定化则主要以整体内窥数据为基础」）。中文把 “in terms of”（表述方式）并成「以…为基础」，与下句的 “based on” 撞车，逻辑对比被削弱。建议：「上述构造是用 $G$ 的局部内窥数据的乘积 $G'_V$ 表述的。」属 C/精度边缘。
2. `源码/chapters/p01f.tex:224`：「将上述分布的转移系数专用于 Levi 子群 $M\in\mathcal L$」英文：“Specializing the distributional transfer coefficients above to Levi subgroups $M \in \mathcal L$”。“专用”含排他义，specialize 宜作「特殊化到 / 限制到」。C/术语边缘。
3. `源码/chapters/p01f.tex:311`：「我们要求子集 [$\Delta(G_V^Z,\zeta_V)=\Delta^{\mathcal E}\cap S\mathcal D$] 是 $\Delta^{\mathcal E}(G_V^Z,\zeta_V)$ 的子集，且为 $S\mathcal D(G_V^Z,\zeta_V)$ 的一组基」英文：“we require that the subset $\Delta(...) = \Delta^{\mathcal E}\cap S\mathcal D$ of $\Delta^{\mathcal E}$ be a basis of $S\mathcal D$”。中文把英文同位语 “of $\Delta^{\mathcal E}$” 误拆成一条要求，产生同义反复（子集性本是定义而非条件），但“为 $S\mathcal D$ 的一组基”这一实质要求保留。C。
4. `源码/chapters/p01f.tex:279`：「这个第二问题在非分歧赋值 $v\notin V_{\mathrm{ram}}(G)$ 下的类似问题尤其值得关注」——一句两个「问题」，可改「第二问题…的类似情形」。C/文体。
5. 排版层（C，不逐条记）：多处 display 公式后紧跟「。」（178、204、224、259、443 等行；英文句号位于公式之后或径省），以及 display 前用「，/。」起头的句子（如 162 行「，对任意 $f$…」），系重排时保留原标点，不影响语义。

## 译注核对（英文原书自身缺陷，中译以脚注标出，均正确，不记错）

| 中文行 | 译者脚注要点 | 英文对应处 | 判定 |
|---|---|---|---|
| 17 | $M(\mathbb{Q})$ 应为 $M(F)$ | en17 “rather than $M(\mathbb{Q})$-conjugacy classes” | 成立（本文在一般数域 $F$ 上工作） |
| 44 | basis 与 $\Gamma$ 之间多一个 of；$\Gamma$ 本身即所取的基 | 英文对应句 | 成立 |
| 74 | 空间里的 $G_V^Z$ 应为 $M_V^Z$ | 英文对应句 | 成立（$\pi$ 是 $M_V$ 的表示） |
| 84 | 上式印为 $v\notin S$，应为 $v\notin V$ | 英文对应式 | 成立 |
| 88 | 末尾对 $\pi$ 所写集合应为 $\Pi_{t,\mathrm{disc}}(M,V,\zeta)$ | 英文对应式 | 成立 |
| 170 | 连通分支指标集应为 $\pi_0(G)$（原文 $\pi_1(G)$） | en319 $\pi_1(G)$ | 成立 |
| 279 | oribital 系 orbital 拼写错误 | en505 “weighted oribital integrals” | 成立 |
| 283 | 上式将示性函数记作 $u_v$，原文此处写作 $u_k$ | en509 “where $u_k$ is the characteristic function” | 成立（正文公式 281 行用 $u_v$，与脚注自洽） |
| 383 | 谱侧应为 $\mathcal F^{\mathcal E}$（原文 $\mathcal D^{\mathcal E}$） | 英文对应句（约 en658） | 成立 |
| 502 | 末句 $\gamma\times k$ 应为 $\pi\times c$ | 英文对应句（约 en850） | 成立 |

另记英文自身**未被脚注标出**的小瑕（不影响中译，备日后若做英文本勘误）：en486 “quasi-split” 与全篇 “quasisplit” 不一致；en429 “identity embedding of $G'$ and ${}^LG$” 应为 “into”。

## 统计

- 段（空行块）：中文 74 / 英文 74，1:1。
- 显示公式：90（55 `\[` + 33 `equation` + 2 `align*`）；行内公式逐块无实质差异。
- 环境：theorem 4、proposition 4、corollary 2、subequations 4、equation 33、align* 2、cases 2、split 3；猜想 1（非环境）。
- 译者脚注：10 条（17、44、74、84、88、170、279、283、383、502 行）；英文 `\footnote` 0 条。
- 图 0、表 0。
- 页：PDF 198–212（印刷 185–199），15 页。
- 台账：A=0、B=0、C=0（errata_S10.tsv 仅表头）。

## 结论

本切片**未发现 A/B 类错误**，故 errata_S10.tsv 只保留 13 列表头（UTF-8、无 BOM、制表符分隔）。零条结论的依据是：90 个显示公式逐块全等、74 块正文全文逐块对照、10 个定理类陈述逐句核对、101 条编号引用与 5 个人名逐一对应、10 条译者脚注全部复核为英文原书缺陷的正确标注。C 级文字/排版问题 5 项记于上「存疑」，不占台账。无法定位 PDF 页的条目数：0。
