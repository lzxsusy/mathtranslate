# BRIEF —— SY02-51《规范场论与朗兰兹对偶》

> 底本：Edward Frenkel, *Gauge Theory and Langlands Duality*, Séminaire Bourbaki, 61e année, 2008–2009, no 1010, Juin 2009；arXiv:0906.2747v1 [math.RT]，2009-06-15，32 页。
> 本工程是“几何 Langlands 讲座每日翻译计划”D1（2026-11-28）首篇。工程文件与译稿同步维护。

## 1. 原文表

| 项 | 内容 |
|---|---|
| 编号 | SY02-51 |
| 中文题名 | 规范场论与朗兰兹对偶 |
| 英文题名 | Gauge Theory and Langlands Duality |
| 作者 | Edward Frenkel（UC Berkeley） |
| 体裁 | Séminaire Bourbaki  exposé（综述性讲稿），no 1010 |
| 底本 | arXiv:0906.2747v1，2009-06-15 |
| 页数 | 32 页（PDF p1–p32；正文 p1–p29，参考文献 p30–p32） |
| 字符 | 约 88,064 字符（文本层，含参考文献） |
| 图 | 无照片；有 3 处交换图/纤维示意图（式 (2.1)、(5.1)、(5.3) 与 §6.1 的两类奇异纤维），以文字/箭头排印，文本层会错位 |
| 结构 | 引言；§1 Langlands 纲领；§2 几何 Langlands 对应；§3 范畴化版本；§4 进入物理；§5 Hitchin 模空间的镜像对称（5.1 对偶 Hitchin 纤维化、5.2 膜范畴、5.3 等价三角、5.4 分歧）；§6 更一般的膜（6.1 几何内窥、6.2 更一般边界条件的 S-对偶）；参考文献 |
| 编号公式 | (0.1)、(1.1)、(2.1)–(2.4)、(3.1)–(3.3)、(4.1)–(4.2)、(5.1)–(5.4)、(6.1)–(6.3)，共 19 条 |

## 2. 原文性质

这是 Bourbaki 讨论班的综述报告，不是研究论文，也不是教材。它的目标不是给出新证明，而是把三条线索——Langlands 纲领、几何 Langlands 对应、四维超对称规范场论的 S-对偶——接成一张图。原文对数学侧只陈述结果与构造，对物理侧只作启发式说明；凡是“物理论证”的地方，作者都明确标明是物理上的期望，而非数学定理。翻译时必须保留这种“数学陈述 / 物理启发”的分界，不得把物理推导写成已证明的数学结论。

原文的体裁决定了译文的语气：讲稿体，句子较短，作者用 “we”“I will sketch”“it turns out” 这类口吻。译文用“我们”“下面简述”“可以证明”等对应说法，但不要添加原文没有的过渡句或评价。

## 3. 一句话主旨

从 André Weil 的“三栏大图”出发，把 Langlands 对应几何化，再用四维 N=4 超杨–Mills 的 S-对偶与 Hitchin 模空间的镜像对称，解释几何 Langlands 对应为什么会出现、以及它应该以何种范畴等价的形式成立。

## 4. 五步逻辑链

1. **Weil 三栏**：数域、有限域上的曲线、黎曼面三者平行；Langlands 对应是“左两栏”之间的翻译，几何 Langlands 是“右栏”的 analogue。
2. **几何化**：把 Galois 表示换成平坦 ${}^LG$-丛，把自守表示换成 $\Bun_G$ 上的 Hecke 特征层；对应写成“每个平坦丛对应一个非零 D 模”，并进一步范畴化为 $\mathrm{D}\text{-mod}(\Bun_G)$ 与 $\mathrm{QCoh}(\mathrm{Loc}_{{}^LG})$ 的等价。
3. **进入物理**：四维 $\mathcal N=4$ 超杨–Mills 有 S-对偶 $G_c\leftrightarrow {}^LG_c$；扭化后取拓扑扇区，紧化在曲线 $X$ 上得到二维 sigma 模型。
4. **镜像对称**：紧化后的 A-模型以 Hitchin 模空间 $M_H(G)$ 为目标，B-模型以 $Y({}^LG)$ 为目标；S-对偶变成镜像对称，其几何机制是对偶 Hitchin 纤维化的纤维逐点 T-对偶。
5. **更一般的膜**：当平坦丛有自同构（内窥、连续自同构）时，Hitchin 纤维奇异，需要用分数膜、Arthur 的 $\mathrm{SL}_2$、DG 叠等更细的结构来修正；物理上的“六维理论”给出 S-对偶的最终解释。

## 5. 分块表

分块由 `04_playbook/tools/translate_kit.py prep --pages-per-chunk 4` 生成；每块 4 页，共 8 块。

| 块 | 原文页 | 内容 | 关键公式/图 | 预估输入 |
|---|---|---|---|---|
| ch01 | p1–p4 | 封面、引言、§1 开头（Weil 三栏、数域与函数域） | (1.1) | ~3,187 tok |
| ch02 | p5–p8 | §1 末（对偶群、自守表示）、§2 开头（平坦丛、Hecke 特征层、Hecke 函子） | (2.1)(2.2)(2.3) | ~3,117 tok |
| ch03 | p9–p12 | §2 末（几何 Langlands 猜想）、§3 范畴化版本、§4 开头（S-对偶、扭化） | (2.4)(3.1)(3.2)(3.3)(4.1) | ~2,783 tok |
| ch04 | p13–p16 | §4 末（拓扑扭化、紧化、Hitchin 模空间）、§5 开头（Hitchin 映射） | (4.2)(5.1) | ~3,129 tok |
| ch05 | p17–p20 | §5.1 对偶 Hitchin 纤维化、§5.2 膜范畴、§5.3 等价三角 | (5.2)(5.3)(5.4) | ~3,201 tok |
| ch06 | p21–p24 | §5.4 分歧、§6 开头、§6.1 几何内窥（orbifold 奇点、分数膜） | (6.1)(6.2) | ~3,136 tok |
| ch07 | p25–p28 | §6.1 末（Ngo、迹公式）、§6.2 更一般边界条件、Arthur 的 $\mathrm{SL}_2$ | — | ~3,500 tok |
| ch08 | p29–p32 | §6.2 末（六维理论）、参考文献、作者地址 | (6.3) | ~2,410 tok |

## 6. 施工六步（每块）

1. **读契约**：`work/contracts/chNN.md` 已审才动笔；契约里写死了本块的断言、定义、记号、公式清单。
2. **整块读原文**：读 `work/pages/pNNN.txt`（或 `fulltext.txt` 对应段），不逐句查词典；先抓本块的论证骨架。
3. **定术语**：把本块首次出现的术语补进 `work/glossary.tsv` 与 `work/definitions.tsv`；与 `01_corpus_zh/数语规范/TERMS.tsv` 对表。
4. **写 chunk**：只写 `源码/chunks/chNN.tex` 的正文；不改 `main.tex`/`preamble.tex`；公式用 `\tag{}` 保留原文编号；图用 TikZ 重画。
5. **handoff / report / cost**：在 `work/handoff/chNN.md` 写“给下一块的交接口”，在 `work/reports/chNN.md` 写“本块实际做了什么、卡在哪里、译注几条”，在 `work/cost.tsv` 记 token/时间。
6. **回填契约**：把实际译注条数、公式编号核对结果写回 `contracts/chNN.md` 的“状态”与“备注”。

## 7. 质量标准

- 一句一逻辑重心，长句拆到 60–70 汉字以内；全角标点；英文术语与汉字之间留半角空格。
- 术语以 `work/glossary.tsv` 为准；首次出现可括注英文，之后不再注。
- 译注只写在“不解释便会误解”的地方：原文排印错误、记号歧义、物理术语的数学含义、原文跳过的关键推理。每千字不超过 3 条；每条必须有 `[来源：…]`，无外部依据时写 `[译者按（无外部依据）：…]`。
- 公式编号照原文；定理类条目原文用 “Theorem/Lemma/Proposition” 的，按原文编号照排；原文没有的编号不要新增。
- 参考文献保留英文原貌，不译标题；只把 “REFERENCES” 译为“参考文献”。
- 不补写、不改写、不合并段落。原文的笔误（如 “S´eminaire”“diﬀerent” 是 PDF 重音/连字丢失）在译文中按正常拼写排，必要时在 `reports/chNN.md` 登记，不加译注。

## 8. 已知坑

1. **PDF 重音与连字丢失**：`S´eminaire`、`61`eme`、`diﬀerent`、`ﬁnite`、`K¨ahler`、`Ngˆo` 都是文本层假象。译文按正确拼写排：Séminaire、61e、different、finite、Kähler、Ngô。
2. **上下标丢失**：`LG` 实际是 ${}^LG$；`Gc` 是 $G_c$；`Lg` 是 ${}^L\mathfrak g$；`H0` 是 $H^0$；`K⊗d` 是 $K_X^{\otimes d}$；`Pn−1` 是 $\mathbb P^{n-1}$。凡遇紧邻大写字母的 “L”“c”，先怀疑是上/下标。
3. **交换图错位**：式 (2.1)、(5.1)、(5.3) 与 §6.1 的纤维示意图在文本层里只剩箭头和字母，必须按上下文重画；重画后在 `reports/chNN.md` 注明“图按原文重排”。
4. **公式 (2.2) 的箭头方向**：文本层 `h→ x∗h← x ∗(F)` 应读作 $(h_x^{\to})_* (h_x^{\leftarrow})^* F$；这是 Hecke 函子的标准“先拉回再推前”结构。
5. **§5.3 的三角**：文本层只剩 `A-branes on MH(G)`、`B-branes on Y(LG)`、`D-modules on BunG` 三个顶点和乱码箭头；三角的三条边分别是 Homological Mirror Symmetry (5.2)、范畴 Langlands (3.1)、以及 A-膜–D 模对应 (5.4)。重画时按这个顺序。
6. **物理术语的度**：S-duality、mirror symmetry、brane、twisting 这些词在物理中有精细含义，但原文只作启发式使用；译文保留英文缩写，首次出现给中文解释，不展开成物理教材。
7. **人名**：Langlands、Weil、Drinfeld、Lafforgue、Beilinson、Hitchin、Kapustin、Witten、Ngô、Gaiotto、Arthur 等用通行译名；Ngô 的 “ô” 必须保留。
8. **参考文献的 arXiv 编号**：原文 2009 年，部分引用只有期刊信息；不要替作者补 arXiv 号，也不要改年份。

## 9. 状态

- 2026-11-28：建立工程；`prep` 完成 8 块；BRIEF/STYLE_GUIDE/glossary/契约模板已落盘；待填契约、通读笔记、开始 ch01。
- 目标：D1 当天完成全篇 32 页初译，编译出 v1.0 PDF；译注控制在 30 条以内。
