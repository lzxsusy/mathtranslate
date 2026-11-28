# front 组校对报告（卷首与卷末导言）

- 组别：front（卷首/卷末导言）
- 校对范围：原书 PDF 页 **8–23、24–25、26–37、40–43、206–213、310–323、458–463**
- 依据：`reports/REVIEW_HANDOFF.md` §0–§7；`BRIEF.md`；`TERMINOLOGY.md`；`reports/AGENT_BRIEF.md`；`reports/vol1-final-report.md`；`reports/plan-vol1.md`
- 产出：`reports/review-front.tsv`（21 条）、本报告、`reports/review-cards-front.md`
- 原则：只读 `original/`、`src/`、主控文件；不改正文、不编译整本、不 push。数学以原书 PDF 为准；原文错照译+注，不重译。

## 1. 覆盖与结论

| 文件 | 原书页 | 行数 | 对照结论 |
|---|---|---|---|
| `src/vol1/preface.tex` | 8–23 | 602 | 逐段 1:1；俄文题词+英译+汉译、§1–§3、1.1–3.4.8、公式 (1.1)–(2.8)、tikzcd 图、11 条脚注全部有对应，无漏段 |
| `src/vol1/acknowledgements.tex` | 24–25 | 10 | 三段 1:1（Lurie；Drinfeld/Francis/Raskin；Khan/Lysenko），无漏译错译 |
| `src/vol1/introduction.tex` | 26–37 | 476 | 1.1–3.2.2 全在；公式 (1.1)–(1.8)、(2.1)–(2.5)、(3.1)–(3.4) 与原文一致；仅 1 处图缺信息 + proper 术语 |
| `src/vol1/frontmatter.tex` | — | 3 | 仅 `\inputif` 三个卷首文件，无需对照 |
| `src/vol1/part1-intro.tex` | 40–43 | 131 | 0.3/0.4、§1.1–1.6、2.1–2.4、3.1–3.4 全在；1 处标题层级丢失、2 处术语 |
| `src/vol1/part2-intro.tex` | 206–213 | 303 | 1.1–2.8、(1.1)–(2.4) 全在；**唯一结构性漏译：缺 §1 小节标题** |
| `src/vol1/part3-intro.tex` | 310–323 | 600 | §1–§5、1.1–5.2、(1.1)–(4.2) 全在；图（p314/p315/p318）逐箭头一致；notation 与注文问题见下 |
| `src/vol1/appendix-intro.tex` | 458–463 | 216 | §1–§3、1.1–3.4、(1.1)–(2.1) 全在；仅 1 处原书自身不一致未注 |

**A/B/C 计数：A = 1，B = 10，C = 10，共 21 条。**
type 分布：term 7、latex 4、omission 3、style 3、numbering 2、math 1、typo 1。

总体判断：这批导言的翻译完成度高——没有整段漏译、没有公式抄错（唯一公式问题是方向，见 A-1），脚注与图基本逐一对应。真正需要主控决策的是 **proper 全按英文保留** 这一系统性术语问题（不只 front，全书 63 处），以及 **part2 导言缺 §1 标题**、**p321–322 的 c/X 上下标记号混用**。

### 校对方法

1. 用 `tools/pdf_pages.py text` 抽取 `original/vol1.pdf` 对应页全文，按 `===== PDF PAGE n =====` 切页后与 `src` 逐段对齐（连字符断词、ﬁ 连字已处理）。
2. 公式、图、题词用 `tools/pdf_pages.py png` 渲染 150 dpi，再用 `read_image` 目验（p19/33/35/37/40/41/206/210/315/318/321/322/458 等）。
3. 结构化核对：`check_numbering.py` 比对 `\pnum/\subrun/\runhead` 与原书条目（preface 24=24；intro 32 全在；part1 16；part2 13；part3 16 但 2.3.1 缺席；appendix 17=17）。
4. 术语核对：按 `TERMINOLOGY.md` 冻结表 grep 本组 8 个文件，并全库 grep `共尾/余终`、`proper`、`connective` 统计一致性。

### 与既有 errata 的关系

本页范围内 `errata-front-a.tsv`（15 条）与 `errata-front-b.tsv`（11 条）共 26 条，译文均已按「照录+译者注」处理（p22 Part II、p28 两处数学笔误、p31 Φ(β)∘Φ!(α)、p33 Corr(C)^{2-Cat}、p35 does quite meet/This done/In turns out、p42 faithully、p208/p209/p310/p317/p316/p319/p321/p322/p461/p462 等）。**本报告不重复登记原书笔误**，只补 3 条「译文处理与注文本身」的问题（TSV 第 12、13、15 条，分别对应 p322、p316、p319 的既有条目）。

## 2. 最严重 10 条

### ① A-1（p321，part3-intro.tex:567–575）Segal 映射方向写反

原文只印乘积对象、**没有箭头**：「the map c^1 ×_{c^0} … ×_{c^0} c^1, given by the product of the maps [1]→[n], … is an isomorphism」。而「[1]→[n] 之积给出的」典范映射是 `c_n → ∏`（Segal 条件的方向）。译文补成 `c_1×_{c_0}…×_{c_0}c_1 ⟶ c_n`，方向与原书及标准 Segal 条件相反；同构断言虽仍成立，但「given by」所描述的映射不再是同一个。建议改 `c_n ⟶ ∏`，或照原书不写箭头加图注。

### ② B-1（p206，part2-intro.tex:4）part2 导言缺 §1 小节标题

原书 p206 在「Introduction」下有粗体居中小节标题 **“1. Ind-coherent sheaves vs quasi-coherent sheaves”**；译文 `\section*{导言}` 之后直接进正文，而同一文件 :165 的 §2 有 `\runhead{2.\ 如何构造 IndCoh？}`——§1/§2 不对称，是明显的排版漏项。建议 :4 插入 `\runhead{1.\ Ind-凝聚层与拟凝聚层}`。这是本组唯一的结构性漏译。

### ③ B-2（全书 63 处，front 27 处）proper 一律保留英文

TERMINOLOGY §7 反例清单明确写「必须译，不许偷懒留英文：… proper …」，冻结译名为 **真态射（proper morphism）**。但：
- `preface.tex` 8 处（:106/130/235/273/326/448/566/599，p10–23）
- `introduction.tex` 5 处（:53/73/111/127/198，p27–30）
- `part2-intro.tex` 5 处（:124/208/210/216/240，p208/210）
- `part3-intro.tex` 10 处（:127…:500，p312–320）

值得注意的是 `part3-intro.tex:154` 同一句里把 “proper adjunction” 正确译成「真伴随」，却把 “f is proper” 留成「$f$ 是 proper」；part2 同页 2.3 标题也用「真伴随」。这说明不是不会译，而是**没有统一执行**。全库 grep 显示 ch04/ch05/ch06/ch07 同样存在（63 处），建议主控做一次全局决策与替换；替换时避开 `\mathrm{proper}`（如 `Corr(…)^{proper}` 这类数学标记）与 proper base change 等专名。TSV 按文件合并成 4 条，行号、页码在 `line`/`pdf_page` 列以逗号列出。

### ④ B-3（p322，part3-intro.tex:592）IndCoh(X^1) 被改成下标，脚注却说「照原样保留」

原书正文是 `IndCoh(X^1)`、`Segal object X^•`，只有图里混用 `X_1/X_0` 与 `X^1`。译文正文改成 `X_{\bullet}`、`IndCoh(X_1)`（图仍是 `X^1`），脚注却写「原文此处上标 $X^1$ 与下标 $X_1$ 混用，照原样保留」——**注文与实际处理不符**，且与译文自己的图不一致。建议正文恢复 `IndCoh(X^1)`、`X^{\bullet}`，脚注只说明「图内 $X_1$、$X_0$ 系原文如此」。

### ⑤ B-4（p321，part3-intro.tex:567/573/577/590）同段内 c_•/c_1 与 c^1/c^2 两套记号

原书 p321 全节用上标：`c^•`、`c^1`、`c^2`、`Φ(c^1)`，图也作 `c^2 → c^1×c^1`。译文散文里改用下标 `c_•`/`c_1`，只有 tikzcd 图保留 `\bc^2/\bc^1`。读者会以为 `c_1` 与 `c^1` 是不同对象。建议统一为上标（与图及 p322 一致），或全改下标并在首见处说明。

### ⑥ B-5（p23、p41）「余终性」应为「共尾性」

`preface.tex:599`「第二卷第三章第 4.3 节的余终性（cofinality）结果」、`part1-intro.tex:37`「…极限/余极限、余终性、左/右 Kan 延拓…」。冻结表 `cofinal — 共尾`（TERMINOLOGY.md:66），全书其余 **27 处**均作「共尾/共尾性」（含第 1 章 §2.2 节标题「共尾性」），只有这 2 处自造「余终性」。属同词不同译，应统一。

### ⑦ B-6（p42）connective 留英文

`part1-intro.tex:66`「$k$ 上 connective 交换 DG 代数的相反范畴」。冻结表 `connective / coconnective — 连通 / 余连通`（TERMINOLOGY.md:73），同段后面已用「连通」相关说法。应作「连通交换 DG 代数」。

### ⑧ C-1（p35，introduction.tex:423）第二类图丢掉了「纵向同构」

原书 p35 的图在每组 `c_i ⇓ c_{i+1}` 处有弧形同构箭头，表示与 (3.2) 的两行对象由同构的纵向 1-态射相连；译文只画 `⇓`，紧接着的「也就是说，它们与图表 (3.2) 相同，但纵向 1-态射都是同构」失去图面支撑。建议补弧形箭头或加图注。

### ⑨ C-2（p316，part3-intro.tex:268）2.3.1 标题样式与编号双问题

原书 run-in 标题是「粗体编号＋斜体标题」，同类 lead-in（真伴随/对偶/张量结构/投影公式）译文都用 `\frontbhead` 斜体；此处用 `\noindent\textbf{2.3.1.}\ \textbf{开伴随}`，既样式不一致，又因手写编号逃过 `\pnum/\subrun` 编号核对（`check_numbering.py` 正好报缺 2.3.1）。建议改用 `\subrun{2.3.1}{开伴随}`。

### ⑩ C-3（p316、p322）译者注声称「照原样」，正文却已改

两处：`part3-intro.tex:328`（原文 “morphism in Y”，正文已改 `\cC`，注却称「照原样译出」）、`:592`（见 B-3）。做法本身（改正+注）可以接受，但注文必须与正文一致，否则读者无法判断哪句是原文。建议把注文改为「译文按 $\cC$ 处理」/「正文统一为下标，原文图内混用」。

**其余 C 级（TSV 第 1、14、15、17、19、20、21 条）**：preface:7 字体行硬编码本机路径且冗余；part3:176「由于由上述」多一个「由」；part3:465「第 V.2 章」与 §4.1「第 8 章」矛盾未注；appendix:214 `Sq` 与 §1.3 `Sq^{Pair}` 不一致未注；part1:5「为什么需要这些预备知识？」未作标题；part1:122「概形拟紧的」、part2:36「概形且拟紧态射」形容词压缩。

## 3. 已核对「不算错」的项（避免误改）

- `introduction.tex:318–325`（p33）2-态射方块：原书本身把 α′/β′ 标在外层 `c_{0,1}`、α/β 标在 `c'_{0,1}`，译文照抄，不是译错；:249 的译者注已说明 p31 文本里 α/β 的问题。
- `introduction.tex:95/109`（p28）与 `part2-intro.tex:108`（p208）：对既有 errata 的 `lim QCoh→IndCoh`、`IndCoh(X_j)→IndCoh(X_i)`、`QCoh(𝒳)⇉QCoh(𝒴')` 均已照录并加注，符合 BRIEF 的处理原则。
- `preface.tex:486`「从第 3.2–3.3 节中提取这条信息」：原书 p19 这句与「given by tensoring…」**同属一段**，译文合并正确（早先疑为并段，已撤销）。
- 图逐箭头核对一致：p210（part2 §2.4 的 2-态射图）、p314（part3 §2.2 的 γ 图）、p315（复合图）、p318（3.5 分离映射图）、p322（卷积图，混用系原文如此）。
- 公式核对一致：(1.1)–(2.8)（preface）、(1.1)–(1.8)/(2.1)–(2.5)/(3.1)–(3.4)（introduction）、(1.1)–(1.3)/(2.1)–(2.4)（part2）、(1.1)–(4.2)（part3）、(1.1)–(2.1)（appendix）；`D^{Serre}_X: IndCoh(X)^∨→IndCoh(X)`、`f^{IndCoh}_*`、`Ψ_X`、`Υ_X` 方向均与原文一致。
- 脚注：preface 11 条（余诱导、形式群分类栈、de Rham 预栈、properness、余完备、连续、有限 Tor 维数、Ψ 等价/光滑、laft、5% 可跳过、切空间）逐条对应；part2/part3/appendix 导言脚注亦逐条对应。

## 4. 未覆盖 / partial

- **排版效果未逐页比对**：本组不做整本编译，只抽查了 `build/vol1.pdf` p5（前言首页，题词三段显示正常、西里尔字形齐全）。插入 part2 §1 标题、修改 p321 公式后的实际分页/断行需要主控在合并时再看一次。
- **章 wrapper 页未核对**：p38–39、44、205、214、309、324、457、464 等分属各 Part 的章目录/wrapper，不在本组 8 个文件内；`frontmatter.tex` 也不含 part 导言（由章 wrapper 引入）。
- **p13–17 的 3 个小 tikzcd 图**：以源码与文本对应为主，未逐像素比对（图很小、原文抽取完整）。
- **目录/索引**：未核对 `backmatter.tex` 的索引词条对「共尾/ind-完备化/de Rham 预栈」等的收录（属主控/backmatter 组）。
- **原书 p25 空白页**：确认无内容，不计漏译。

## 5. 建议主控跟进

1. **全局决策 proper**：先定替换表（proper morphism→真态射，proper map→真映射，properness→真性，`sch&proper`→`sch&真`），排除 `\mathrm{proper}` 与 `proper base change` 等专名，再批量替换 63 处；本组 4 条 TSV 可直接作为 front 的清单。
2. 插入 part2 §1 标题，并确认 `\runhead` 编号不会与 §2 的「2.」冲突。
3. 统一 p321–322 的 `c/X` 上下标记号；若决定沿用下标，p322 的脚注必须改写。
4. 「余终性」2 处、「connective」1 处可直接改（低风险）。
5. 两处「照原样保留」脚注（p316、p322）与正文对齐。

## 6. 证据文件（只读临时件，非交付物）

- 原文抽取：`build/txt/review-front/front-08-25.txt`、`front-26-43.txt`、`front-206-213.txt`、`front-310-323.txt`、`front-458-463.txt`
- 原书页 PNG：`build/png/review-front/orig-p019/033/035/037/040/041/206/210/315/318/321/322/458.png`；建库版前言页 `built-p05-preface.png`
- 脚本：`build/txt/review-front/{map_pages,list_proper,dump_trans,dump_trans2,check_numbering,render_orig2,render_orig3,make_tsv}.py`
- 核对输出：`page_map.txt`、`proper_pages.txt`、`numbering_check.txt`
