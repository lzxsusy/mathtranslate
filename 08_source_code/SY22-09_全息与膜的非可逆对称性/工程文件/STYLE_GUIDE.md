# SY22-09 文体与体例（STYLE_GUIDE）

> 继承 `04_playbook/01_数学文献翻译纪律.md`、`17_仓库理念与上传规范.md` 与任务书；本篇差异以本文件为准。术语冻结表 `work/glossary.tsv`（137 条数据），定义 `work/definitions.tsv`（22 条，d01–d22），疑点 `work/疑点清单.tsv`（28 条：已解 20、存档 8、未解 0）。

## 一、文体

1. 现代汉语数学物理书面语；一句一个逻辑重心，长句可拆但不删条件、不增删论证、不改变作者语气强弱。原文为理论物理快报（APS two-column），主文用小标题分段，本工程在中文单栏版中保留为加粗行内标题。
2. 避免「被……所……」「进行……的讨论／计算／研究」「对于……而言」等翻译腔；保留作者的评价、展望与猜想标记（如 `tempting to conjecture` 作「人们也很容易猜想」，`we propose` 作「我们提出」，`natural candidate` 作「自然候选」，不升格为已证唯一结论）。
3. 英文术语、拉丁人名、数学符号与汉字之间留半角空格；中文全角标点；行内公式的句末标点放在公式外。常见缩写 QFT、SymTFT、TQFT、SET、SYM、Myers、Hanany–Witten、Klebanov–Strassler、D3/D5/D7、F1 保留拉丁。
4. 原文有明显拼写错误（trival、fiels、mimicks、Super-Yang Mills 连字符）在译文中按语义自然表达并记入勘误；不把拼写错误带入中文，不改任何数学。

## 二、数学零改动（硬规则）

1. 所有 `$...$`、`equation`/`align`/`aligned`/`array`/`smallmatrix` 内记号逐字符按 arXiv e-print `Non-InvsHolov2.tex` 保留；仅翻译数学外的散文、图注与必要的人话 `\text{}`（如 `\text{hence}`→`\text{因此}`）；运算符名 STr、Tr、vol、ln、here/there、D5、D7 等保留。
2. 源旧式公式宏 `\be,\ee,\ba,\ea,\beq,\eeq,\nn` 只做等价的 LaTeX 环境规范化（`equation/aligned/nonumber`）；不改变任何数学符号或行结构。源前置 `\ssn,\fab` 等批注色宏与草稿注释行在正式 e-print 中未进入正文，不译。
3. 保留所有 `\label`（含 `fig:HW` 及各编号式标签）、`\ref`、`\eqref`、`\cite`、`\footnote`；不增删引用键、文献编号或证明环境。源无 theorem/definition/lemma 环境，本工程不新造。
4. 原书疑似笔误与记号张力一律照排不擅改，以蓝色 `\zhnote` 就近说明并存疑点/勘误。已登记的关键项：附录 B 前 $I_9^{\rm D7}$ 末项 `(da-B_2)^3` 配 `1/4!` 疑指数漏为 4；附录 A p6 圆度规 $d\phi_i$ 疑漏平方；正文 $G_{\beta_1}=\widetilde G_{\beta_1}$ 与附录 (A8)–(A10) 字面推得的负号不一致；(A16)/(A17) 左端相位缺 `1/(2M)` 写法与主文不同；附录 C 度规 $d\Omega_2$ 疑漏平方及 (C1)/(C7) 根式记号差异。均照源，不改式。
5. 源 `\mathcal A^{N,-1}`（上标 $N$）、`\mathcal A^{M,2}`、$PSU(M)=SU(M)/\mathbb Z_M$ 等按源。式 (4) 前 $M$ 为奇数的条件保留在其紧邻语境；p4 的 D7/Myers 论证自称对任意整数 $M$ 适用，不将此转写为对所有 $M$ 的式 (4) 证明。

## 三、结构与公式编号

- 成品：article + ctex(Fandol) 11pt A4 单栏，`geometry` 边距 2.3cm，行距 1.15，`\raggedbottom`、`\allowdisplaybreaks[1]`；题名、原题、作者、单位、关键词、原题出处与摘要由 `源码/frontmatter.tex` 排于首页，后接 `chunks/ch01`–`ch10`、参考文献、`\appendix` 后 `chunks/ch11`–`ch16`。作者四名与三单位照源拉丁原文。
- 主文小标题：引言、场论、从全息构造对称性、对称性生成元、$PSU(M)$ 的远红外、D-膜作为对称性生成元、非可逆融合与 Myers 效应、对 't Hooft 线的作用与 Hanany–Witten、展望、致谢、说明；附录三节自动 A、B、C。
- 编号：`\numberwithin{equation}{section}` + `\theequation` 在主文（section=0）为阿拉伯整数 1–17；附录为 A/B/C 前缀，依源 A1–A17、B1–B8、C1–C8，共 50 个编号式。源式 (16) 是 `equation` 内嵌 11 列 `tabular` 膜配置表，整表逐格照录。
- 参考文献：`refs.tex` 由 `tools_make_refs.py` 从 `Non-InvsHolov2.bbl` 照录 41 条；只把 REVTeX 的可选作者年标签改标准数字 `\bibitem{key}`，使 `\cite` 输出 [1]–[41]，不改文献文字、不删条目。显示层用 `\footnotesize`、`\raggedright`、`\linespread{0.98}` 使 41 条在主文后连续排于成品 p6–p7，防止 6 条溢出到附录前孤立页（Lead 版式调整，不改内容）。
- 原文脚注 2 条用 `\footnote{}` 照译（ch06 一条、ch07 一条）；新增 9 条 `\zhnote{}` 蓝色【译注】（ch01、ch03、ch04、ch05、ch06、ch09、ch11、ch14、ch15 各 1 条）。原文脚注与译注统一自动编号，成品脚注 1–11；对应表见 `资料卡/03-条款索引.md`。

## 四、译注口径（9 条）

- 每条均带 `[依据：原书 pN …]` 或 `[译者按（…）]` 标记；`tools_checkchunks.py` 与 `translate_kit check` 都不报缺失。内容只注真会卡住处：装束（ch01）、$b$ 为基点（ch03）、$G_{\beta_1}$ 符号张力（ch04）、$\mathcal A^{N,-1}$ 上标照源（ch05）、hyper-polar coordinates 直译（ch06）、膜配置表 X 标记（ch09）、圆度规疑漏平方（ch11）、(A16)–(A17) 系数/文字张力（ch14）、$I_9^{\rm D7}$ 指数笔误（ch15）。
- 译注不在数学环境/公式内；不写待补、待核、TODO、???；中文全角标点；不引任何低质来源。密度约 1.0 条/千字（translate_kit check 提示正常）。

## 五、术语冻结（摘要；完整 137 条见 `work/glossary.tsv`）

- non-invertible symmetry=非可逆对称性（TERMS T1338）；Symmetry Topological Field Theory (SymTFT)=对称性拓扑场论（SymTFT）；symmetry generator=对称性生成元；topological defect=拓扑缺陷；topological surface operator=拓扑面算子；line defect=线缺陷；'t Hooft line='t Hooft 线；'t Hooft anomaly='t Hooft 反常；anomaly inflow=反常流入。
- mixed 't Hooft anomaly=混合 't Hooft 反常；Pontryagin square=Pontryagin 平方；minimal TQFT=极小拓扑场论；dress/dressing=装束（工程拟定）；condensation defect=凝聚缺陷；fusion rule=融合规则；group-like fusion rules=群样融合规则；gauging=规范化；background field=背景场；spin manifold=自旋流形；chiral symmetry=手征对称性。
- holography=全息；Klebanov–Strassler=Klebanov–Strassler；Klebanov–Tseytlin=Klebanov–Tseytlin；conifold 保留英文；deformed conifold=形变的 conifold；Calabi–Yau 锥；Sasaki–Einstein 流形；duality cascade=对偶级联；near-horizon geometry=近视界几何；Bianchi identity=Bianchi 恒等式；base-point flux=基点通量；consistent truncation=一致截断；discrete gauge field=离散规范场。
- brane=膜，D3-brane=D3-膜，D5-brane=D5-膜，D7-brane=D7-膜，F1-string=F1-弦，anti-brane=反膜，probe brane=探针膜；worldvolume/world-volume=世界体积；tension=张力；Wess–Zumino term=Wess–Zumino 项；WZ/DBI action=WZ/DBI 作用量；flux=通量；worldvolume gauge flux=世界体积规范通量；BPS 保留；Myers effect=Myers 效应；Hanany–Witten transition=Hanany–Witten 跃迁；tachyon condensation=快子凝聚。
- Gauss law constraint=Gauss 定律约束（后文可简称 Gauss 约束）；canonical momentum=正则动量；Hamiltonian formalism=Hamilton 形式；Euclidean time=欧氏时间；variational/functional derivative=变分/泛函导数；chain rule=链式法则；Lagrange multiplier=Lagrange 乘子；compact scalar=紧标量；domain wall=畴壁；VEV=真空期望值；Symmetry Enhanced Topological Phase (SET)=对称性增强拓扑相（SET，随原文 Enhanced 字面）；Stückelberg pairing=Stückelberg 配对；Abelian Chern–Simons theory=阿贝尔 Chern–Simons 理论；Dijkgraaf–Witten theory=Dijkgraaf–Witten 理论；confinement=禁闭，deconfining=退禁闭。
- self-dual/selfduality=自对偶/自对偶性；half-space gauging=半空间规范化；Wilson surface=Wilson 面；holonomy=和乐；EOM=运动方程；Hodge star=Hodge 星号（* 照源）；hyper-polar coordinates=超极坐标（保留英文括注，工程拟定）；non-Abelian=非阿贝尔；adjoint representation=伴随表示；symmetrized trace=对称化迹；pullback=拉回；bound state=束缚态；polarize=极化。
- 完整表包括对称性生成元、各维度形式、带电/磁、算子类型、D-膜族、附录推导词条与易混记号；不修改全局 TERMS 或其他工程。

## 六、逐块自检与 Lead 终验

1. 译手每人只负责一块，写 `源码/chunks/chNN.tex`、`work/handoff/chNN.md`、`work/reports/chNN.md`；不跑 git、不编译。Lead 先通读全文、冻结术语与定义、发 16 张契约卡，然后以 high 档派 16 名译手，Lead 逐块复核语义、公式、编号、引用、脚注、术语并写回 9 条译注和 3 条版式调整。
2. `python 工程文件/work/tools_checkchunks.py -v` 比对清理源与译文：所有 label/ref/cite/数学/环境/汉字/译注/中文半角标点；`python 工程文件/work/tools_matheq.py -v` 二次抽取行间/行内公式。最终 16/16 PASS、matheq 失败 0（显示数学体 51、编号公式 50、行内 546）。
3. Lead 编译/版式调整只改显示层：`ch01` 的 figure 用 `[H]` 防浮动到题名之前；`ch13` δL 用 `{\scriptsize …}`、A8/A9/A10 用 `{\small …}`；`ch15` B1 用 `{\small …}`；`ch16` C7 用 `{\footnotesize …}`、章节标题数学用 `\texorpdfstring`。这些均不改数学字符；复跑 checkchunks/matheq 仍全 PASS、xelatex 全 0。
4. 独立只读审校由未参与翻译的 `review09` 完成，报告 `reports/独立审校_review09.md`；Lead 处置见 `reports/Lead验收记录.md`。`work/check_report.md` 留全部命令、计数、抽检与交付门结果。
5. 禁止：改 `source/`、`arxiv_src/`、他人工程、全局术语表、施工表/登记；禁止破坏性 git。`source/`、`arxiv_src/`、`work/pages*`、`work/orig_pages/`、`work/src_chunks/`、`fulltext*.txt`、`final_text.txt`、`active_source.txt` 等 L4/派生均被工程 `.gitignore` 排除，不入库、不进 Release。
