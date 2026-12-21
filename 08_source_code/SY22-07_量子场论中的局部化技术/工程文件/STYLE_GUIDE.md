# SY22-07 文体与体例（STYLE_GUIDE）

> 继承 `04_playbook/01_数学文献翻译纪律.md` 与 `17_仓库理念与上传规范.md`；本文件只写本篇差异与裁决。术语冻结表见 `工程文件/work/glossary.tsv`（78 条数据），定义见 `definitions.tsv`（22 条 d01–d22），疑点见 `疑点清单.tsv`（30 条；已解 23、存档 7、未解 0）。

## 一、文体

1. 现代汉语学术物理语体；本篇是「导言 + 17 篇摘要式介绍 + 关系图说明」，以陈述、转述为主，句意顺、逻辑连接（However/although/therefore/in particular/also/for example）逐一保留（「然而/尽管/因此/特别是/也/例如」）。
2. 不增删论证、不改作者观点强弱；作者对他人成果的转述保持「作者称/文中讨论/概述」语气。`conjecture` 译「猜想」，`believed` 译「人们相信」，`guessed/conjectured` 译「猜测」，`expected/proposed` 等保留预期/提议语气（详见 `02-命题.tsv` P12、P17、P22、P23、P25）。
3. 英文长句可拆分，但一句只承载一个逻辑重心；避免「被……所……」「进行……的讨论/研究」「对于……而言」「关于……的讨论」等翻译腔。
4. 英文术语、人名、机构名与汉字之间留半角空格；中文用全角标点；行内公式句末标点置于公式之后。人名一律保留拉丁：Pestun、Zabzine、Benini、Le Floch、Morrison、Dumitrescu、Willett、Mariño、Pufu、Dimofte、Hosomichi、Zarembo、Tachikawa、Rastelli、Razamat、Qiu、Minahan、Pasquetti、Kim、Lee、Weyl、Cartan、Zamolodchikov、Wilson、't Hooft、Jeffrey、Kirwan、Gromov、Witten、Calabi、Yau、Sasaki、Einstein、Liouville、Chern、Simons、Yang、Mills、Atiyah、Singer、Berline、Vergne、Bott、Festuccia、Seiberg、Higgs、Coulomb（作「库仑」依仓库 T0409）、AdS、CFT、ABJM 等。
5. 缩写照源保留：SUSY、AGT、AdS/CFT、M 理论、UV、RG、QFT 不出现在正文（题名 quantum field theory 译「量子场论」）；`q-deformed` 的 q 保留拉丁；`3d/3d`、`2d/4d`、`2d`、`3d`、`4d`、`5d` 等维度缩写照源（标题照 `SU.tex` 原拼写，如 `5d` vs `5D`、`super Yang-Mills`）。
6. 贡献标题（拉丁原文）与作者名照 `SU.tex` 原拼写，不译、不音译、不统一大小写；正文中对其主题用中文说明。译名仅在资料卡「中文主题（查找用）」列出现，不冒充原题。

## 二、数学零改动（硬规则）

1. 本篇无编号公式、无 `equation/align/$$` 行间数学、无定理/定义环境、无 `\label`/`\ref`。行内 `$...$` 共 42 个（ch03 8、ch04 18、ch05 16），与源逐字符一致（仅空白归一）；`tools_checkchunks.py` 与 `tools_matheq.py` 双重比对。
2. 照源不修改的记号例：`$\mathcal{N}=(2,2)$`、`$\mathcal{N}=(2,0)$`、`$\mathcal{N}=(0,2)$`、`${\mathcal N}=1$`（注意源在 [13] 写 `{\mathcal N}` 而前文写 `\mathcal{N}`，逐处照源，未统一）、`$\mathcal N=1^{*}$`、`$SL(N, \mathbb{C})$`、`$SU(2)$`、`$U(N)$`、`$N^3$`、`$S^2$`、`$S^3$`、`$S^4$`、`$S^5$`、`$S^1 \times S^3$`、`$S^2 \times S^1$`、`$S^3 \times S^1$`、`$\mathbf{S}^4$`、`${\mathcal{N}}=2$`、`$(2,0)$`、`$N$`、`$M$`、`$\mathcal{S}$`。
3. 正文里的 `3d`、`4d`、`2d/4d`、`AdS/CFT`、`SUSY`、`'t Hooft` 等不是数学模式，不增补 `$`；`M-theory` 文本作「M 理论」，`M$` 只在源有 `$M$` 处保留。
4. 原文笔误/语法小瑕不改源（源 tex 与 bbl 均不动）；中文按正确语义译出并记录于 `疑点清单.tsv` / `04-术语文献勘误.md`。原文 `superymmetric`、`sublagebra`、`exampe` 不进入译文拼写。

## 三、结构与编号

- 底本为 amsart 12pt 旧稿；成品用 article + ctex(Fandol)、A4 11pt 单栏、2.5cm、1.15 行距。题名《量子场论中的局部化技术》+ 英文原题、20 位作者（照 `authordata.tex`，含 `Silvu S. Pufu`）、21 个单位、中文摘要、关键词、原题题注（原题/arXiv v5/日期/9 页/20 作者 21 单位）。
- 节号 1–3：`\section{概述}`（Summary）、`\section{各篇贡献}`（Individual chapters）、`\section{全卷结构}`（Volume structure）。原文有 Contents，成品保留 `\tableofcontents`（4 条：概述 2、各篇贡献 3、全卷结构 5、参考文献 6；2026-12-22 最终实测）。参考文献 `\addcontentsline{toc}{section}{参考文献}`。
- 参考文献：`源码/refs.tex` 由 `tools_make_refs.py` 从 `SU.bbl` 的 `\begin{thebibliography}...\end{thebibliography}` 原样摘录 17 条；只加 `\raggedright`（显示层）；含 `\href`、`{\tt ...}`、`{\bf xx}`、`{\bf 000}` 与占位，逐字保留不译。编号 [1]–[17] 与 `\volcite{PZ}`…`\volcite{KL}` 键一致；导言 `\newcommand{\volcite}[1]{\cite{Contribution#1}}`。原短版宏 `\def\volcite#1{Contribution \cite{Contribution#1}}`（`header.tex` 84–86 行）中的标签词 “Contribution” 未排入，只保留编号；这是有意的版式简化，不删键、不改引用次数（审校 R07-06）。
- 图：§3 原图 `\includegraphics[scale=0.4]{interrelation}` 保留；`源码/interrelation.tex` 为中文重绘（17 节点、21 条边；原图 Pasquetti 15/Minahan 16 照原图标注；`源码/interrelation.pdf` 由 xelatex 编译 1 页，22563 字节；工程 `.gitignore` 不忽略该 PDF）。资料卡 `figs/结构图.tex` 为 S3 地图（N01–N17 按正文编号，节点标底本页，新图例）；两者分开，不混用。
- 原文 2 个脚注保留；新增译注 11 条（编号 2–4、5–7、8–10、11、13 等，编译后 1–13 连续）。原文脚注不加颜色/不加「【译注】」；`\zhnote` 为蓝色脚注、前置「【译注】」。

## 四、译注（`\zhnote`）

1. 导言定义：`\newcommand{\zhnote}[1]{\ifhmode\nobreak\fi\footnote{\textcolor{blue!50!black}{【译注】#1}}}`。只放中文散文里，**绝不放进数学环境或 `$...$`**。
2. 每条必须有 `[依据：原书 …]`（本工程全部 11 条用 `[依据：…]`；无外部网络来源）。依据写原书页/节/图/脚注或源行，不引二手。
3. 只注真会卡住处：localization 译名（译注 2）、长 URL 原样保留（3）、原文 `exampe` 拼写小瑕（4）、supergeometry「超几何」歧义（5）、库仑/Higgs 分支局部化的含义（6）、`four or fewer supersymmetry` 未写明指生成元/超荷（7）、F 定理的 F 与 F 理论无关（8）、trifundamental 译法（9）、超对称「指标」与指标定理「指标」同名异义（10）、`it is believed to be` 的相信语气（11）、原图 Pasquetti/Minahan 15/16 互换（13）。
4. 注中也不得出现半角中文标点、`待核`/`待补`/`TODO`/`???`/黑名单词；本工程全部通过。
5. 注的密度 11 条 / 3006 汉字 = 3.7 条/千字（translate_kit 提示 2.7 条/千字（正常）——因统计字符串含非汉字；checkchunks 不计密度失败）。目标 8–16 条，实际 11 条。

## 五、术语冻结（摘录，完整 78 条见 `glossary.tsv`）

- localization=**局部化**（不写定域化/局域化；仓库 master 旧条不采用，任务书冻结）；localization technique=局部化技术；equivariant localization=等变局部化；equivariant cohomology=等变上同调；Weyl model=Weyl 模型；Cartan model=Cartan 模型；Cartan subalgebra=Cartan 子代数。
- partition function=**配分函数**（不写分区函数）；supersymmetric index=**超对称指标**；AGT correspondence=AGT 对应；holomorphic blocks=**全纯块**；'t Hooft limit='t Hooft 极限；AdS/CFT correspondence=AdS/CFT 对应；M-theory=M 理论；F-theorem=F 定理；F-maximization=F 极大化；a-theorem=a 定理；c-theorem=c 定理；index theorem=指标定理。
- Coulomb/Higgs branch localization=库仑分支局部化/Higgs 分支局部化；elliptic genus=椭圆亏格；Jeffrey–Kirwan residue=Jeffrey–Kirwan 留数；mirror symmetry=镜像对称；Seiberg duality=Seiberg 对偶；Gromov–Witten invariants=Gromov–Witten 不变量；gauged linear sigma model=规范线性 sigma 模型；Zamolodchikov metric=Zamolodchikov 度量；conformal manifold=共形流形；Calabi–Yau manifold=Calabi–Yau 流形。
- rigid supersymmetry=刚性超对称；off-shell supergravity=离壳超引力；squashed $S^4$=压扁的 $S^4$；lens space=透镜空间；matrix integral/matrix model=矩阵积分/矩阵模型；ABJM model=ABJM 模型；topological string=拓扑弦；free energy=自由能；RG flow=重整化群流（RG flow）；degrees of freedom=自由度。
- complex Chern–Simons theory=复 Chern–Simons 理论；3d/3d correspondence=3d/3d 对应；quantum modularity conjecture=量子模性猜想；Wilson loop=**Wilson 环**（line 才作 Wilson 线）；'t Hooft operator='t Hooft 算子；surface operator=**面算子**；holography=全息；non-perturbative=非微扰；UV-completion=UV 完备化；superconformal field theory=超共形场理论；shortened multiplets=缩短多重态；vector multiplet=矢量多重态；hypermultiplet=超多重态；adjoint representation=伴随表示；'t Hooft coupling='t Hooft 耦合。
- toric Sasaki–Einstein manifold=环面 Sasaki–Einstein 流形；field redefinition=场重定义；differential form=微分形式；q-deformed Yang–Mills theory=q 变形 Yang–Mills 理论；Liouville theory=Liouville 理论；trifundamental multiplet=三基本多重态；class $\mathcal S$=$\mathcal S$ 类。
- **不要译的专名/记号**：全部人名（上列）、arXiv、SUSY、AdS/CFT、AGT、ABJM、UV、RG、q、3d/3d、2d/4d、Chern–Simons、Yang–Mills、Gromov–Witten、Calabi–Yau、Sasaki–Einstein、't Hooft、Jeffrey–Kirwan、Wilson、Higgs、Weyl、Cartan 等；不要改 `$\mathbf{S}^4$`、`$\mathcal{N}$` 花体、`$\mathcal{S}$`、`$SL(N,\mathbb{C})$` 等记号。

## 六、逐块自检与交接

1. 本工程为单主控执行（worker-07），未派译手 subagent；每块译文写前读 `work/src_chunks/chNN_src.tex`、`contracts/chNN.md`、`通读笔记.md`、`glossary.tsv`；公式/图看 `work/orig_pages/orig_pN.png`（L4 派生，不入库）。
2. 每块契约在开译前写好并「已审」（6 张，审阅 worker-07 2026-12-22）；写后跑 `tools_checkchunks.py -v` 与 `tools_matheq.py -v`，全部 PASS。
3. 逐块复核：标题/作者照拉丁原文；段落逐段对照源行，无漏段；`\volcite` 键、`\href` URL、脚注、`\includegraphics` 参数保留；`\zhnote` 逐条有依据；数学 42 条全一致。
4. 装配与编译由 `tools_build_main.py` + `tools_finalize.py` 完成；改译文后须重跑 `tools_build_main.py`（若改的是 TITLE/PREAMBLE）与三遍 xelatex；改译块不必重建 main.tex，但须重编译与重渲染。
5. 底本、源块、页图、原 PDF、编译中间品均 L4/忽略，不入库；成品 PDF 与 `源码/interrelation.pdf`、资料卡图均需被 git 跟踪（根 `.gitignore` 的 `成品/*.pdf` 例外由 Lead 添加）。
