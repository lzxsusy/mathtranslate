# s11–s12 译校报告（融合积与几何 Satake 定理的证明）

- 交付：`源码/sections/s11-symmetric-monoidal.tex`（173 行，汉字 978）、`源码/sections/s12-proof.tex`（193 行，汉字 1573）。合计 2551 汉字。
- 底本页：s11 = p.30、p.31、p.32 上半；s12 = p.32 下半、p.33、p.34。
- 密度自查：§11 约 445 汉字/页（该节有 3 张交换图 + 6 处行间公式，公式密集）；§12 约 680 汉字/页。与主控校准的 450–650 汉字/页同一量级。
- 主控问「s11 是否漏译 11.4 的证明思路与 11.6 的约束说明」：**底本对命题 11.4 与定理 11.6 都只给陈述、没有证明或证明思路**（p031 命题 11.4 后直接接「We can now build an "external" convolution」；p032 定理 11.6 后紧接 §12 标题）。11.6 的「约束」本身就是定理正文那句「存在结合约束与交换约束，故有典范同构 ……（即 $\Sat_X$ 对称幺半）」，已逐句译出并在公式后补出括注。故无漏译，亦无从补译。

## 1 两节论证要点

### §11（Satake 范畴的对称幺半结构）

1. Satake 范畴上的卷积 $m_*(\mathcal{A}_1\widetilde\boxtimes\mathcal{A}_2)$ 先验地只结合、不交换；本讲要把它与「分解版本」上的融合积作比较，由融合积的交换性反推卷积是对称幺半的，并得到对称幺半的超上同调函子 $\bigl(P_{L^+G}(\GrG),\star\bigr)\to\bigl(\Vect_{\overline{\mathbb{Q}}_l},\otimes\bigr)$。
2. 工作场景换成 BD Grassmann 簇 $\mathcal{G}r_{X^I}\to X^I$ 与相对该映射的 ULA 对象全子范畴 $\Sat_{X^I}$；分解空间 $\mathcal{G}_X$ 的公理就是「重复一个点 = 只取一次」「无交并 = 逐点乘积」。
3. 命题 11.4 是粘合判据：$f$-ULA 且 $\mathcal{A}|_U$ 反常 ⇒ $\mathcal{A}$ 反常且等于 $j_{!*}(\mathcal{A}|_U)$，并有 $i^*[-1]\mathcal{A}\simeq i^![1]\mathcal{A}$（且两者都反常）。它保证「在开集上给外积、再中间延拓」得到反常层。
4. 外卷积 $\boxstar$ 即 $j_{!*}(\mathcal{A}_1\boxtimes\cdots\boxtimes\mathcal{A}_n)$；取对角线得内卷积 $\otimes$；函子 $\SatG\to\SatX$、$\mathcal{A}\mapsto\overline{\mathbb{Q}}_l\widetilde\boxtimes\mathcal{A}[1]$ 尊重幺半结构，其 $H^*$ 与 $i_x^*$ 复合给出到 $\Vect$ 的函子。
5. 定义 11.5 把 $I$ 重融合积实现为 $i_I^*[-k+1](j_I)_{!*}\bigl((\boxtimes_i\mathcal{A}_{X,i})|_{U^I}\bigr)$；定理 11.6 给出结合与交换约束（$\star_{i\in I}\simeq\star_{j\in J}\star_{i\in I_j}$，$I_j=\Phi^{-1}(j)$），即 $\Sat_X$ 对称幺半。

### §12（几何 Satake 定理的证明，Rok，12/1/17）

1. 起点：$\omega=H^*(\GrG;-)\colon\SatG\to\Vect$ 是纤维函子；Tannaka 重构给出 $\SatG\cong\Rep_{\wt G}$，于是「$\SatG$ 的性质」可反推「$\wt G$ 的性质」，目标是认出 $\wt G\cong G^\vee$。
2. 半单性（12.1 + 12.2）：$L^+G$-轨道分层给出 Schubert 胞腔 $\Gr^\mu$，其平展单连通 ⇒ 局部系统常值 ⇒ 简单对象只有 $IC_\mu$；于是只需 $\Ext^1(IC_\mu,IC_\nu)=0$。
3. 纤维函子的性质（12.3、12.4）：半单 ⇒ 加性即正合；再用分解定理（$IC(\PP^n)$ 是 $f_*IC(X)$ 的直和项，故 $\omega(IC_\mu)\neq0$）得忠实；单位 $1=IC_{e_0}$ 且 $\omega(1)\cong\mathbb{C}$ ⇒ 中性 Tannakian ⇒ $\SatG\cong\Rep_{\wt G}$。
4. 代数性、连通性、约化（12.5–12.7）：$m|_{\Gr^{\le\lambda}}$ 双有理 ⇒ $IC_\lambda$ 是 $IC_{\lambda_i}^{\star k_i}$ 之积的直和项 ⇒ 有张量生成元 ⇒ $\wt G$ 代数；张量生成元在 $\oplus$-封闭子范畴里可换成 $IC_{k\mu}$ ⇒ $\wt G$ 连通；$\Rep_{\wt G}$ 半单 ⇒ $\wt G$ 约化（= 12.1 的改写）。附 Bott–Samelson 消解的经典对照。
5. 收口（12.8–12.13）：把 $\omega$ 重解为 $\SatG\xrightarrow{b^*}\Sat_B\xrightarrow{t_!}\Sat_T\cong\Vect^{X_*(T)}$（12.8、12.9、12.10）；MV 定理 12.12 用 $S_\nu=LU\cdot t^\nu L^+G$ 的岩泽分层把 $H^k(\GrG;\mathcal{A})$ 分解成各 $H^k_c(S_\nu;\mathcal{A})$，由此 12.11 得 $\wt T\cong T^\vee$ 为极大环面，12.13 得 $X^*(\wt T)\cong X_*(T)_+$，故 $\wt G\cong G^\vee$ ——几何 Satake 定理证完。

## 2 新增术语表（glossary.tsv 未收，建议补入）

| 英文 | 译名 | 出处 | 备注 |
| --- | --- | --- | --- |
| tensor generator | 张量生成元 | p.32（12.5） | 代数群表示论常用语 |
| hypercohomology | 超上同调 | p.30（11.2） | 与「反常层」配套 |
| graded tensor product | 分次张量积 | p.33（12.8） | $\Vect^{X_*(T)}$ 上的幺半结构 |
| highest weight | 最高权 | p.34（12.13） | 与既有「支配余特征标」区分 |
| flag variety | 旗簇 | p.33（12.5 注） | $G/B$ |
| simple reflection | 单反射 | p.33（12.5 注） | Weyl 群的生成元 |
| resolution of singularities | 奇点消解 | p.33（12.5 注） | Bott–Samelson 给出 |
| perverse decomposition | 反常分解 | p.33（12.5 证明） | 分解定理的别称，底本一词两用 |
| factorization property | 分解性质 | p.30（11.2） | 分解空间的公理 |
| étale simply connected | 平展单连通 | p.32（12.2） | 底本 é 省作 e 时亦同 |
| transcendence degree | 超越次数 | p.34（12.11 证明） | 记 $\operatorname{tr.deg}$ |
| cell | 胞腔 | p.33（12.5 注） | 与既有「Schubert 胞腔」一致 |

既有术语一律照 glossary：融合积、分解空间、ULA、中间延拓、外/内卷积、单能根、岩泽分解、支配余特征标、对偶环面、反常层。

## 3 底本笔误（逐页对图核对）

1. p.30 首句 "introducting" → introducing。
2. p.31 注第一条 "for an arbitrary surjections" → surjection（语法）。
3. p.32 命题 12.3 证明 "Semisimplicitly" → Semisimplicity；"to get fathfulness" → faithfulness。
4. p.32 第二条 bullet 句子残缺："If $\wt G$ is connected, then any subcategory of $\Rep_{\wt G}$ generated under direct sum by finitely many objects it's not closed under tensor product."（漏了谓语半句）。译文照残缺直译并加译注说明，不代为补全。
5. p.34 引理 12.13 证明 "higest weight" → highest。
6. p.30 定义 11.1 句式：「The Satake category $\Sat_G$ is the $L^+G$-equivariant $l$-adic perverse sheaves on the affine Grassmannian $P_{L^+G}(\Gr_G)$」——把范畴当作「仿射 Grassmann 簇」的同位语。译文按数学理顺为「……上的 $L^+G$-等变 $l$ 进反常层，亦即范畴 $P_{L^+G}(\Gr_G)$」，不改内容。
7. 已核对、**不算笔误**：p.33 旗簇分层处的 Weyl 群，文本层作 "Sn"、页面图下标偏小易误读为上标 $S^n$；细看确为**下标** $S_n$（$GL_n$ 的 Weyl 群），译文照抄 $S_n$，未作任何「订正」。
8. 已核对、**不算笔误**：p.32 的 $j^\mu_{!*}\mathbb{C}$（不是 $j_{!*}$ 的笔误，页面图中小标 $\mu$ 清楚）；p.33 的 $(j_I)_{!*}$ 与 $i_I^*[-k+1]$（定义 11.5）逐字核对无误。

## 4 译注清单

原文注（`\ofn`）4 处：p.30 脚注 34（fusion 得名由来）、p.33 脚注 35（TODO：黑板看不清，是猜测）、p.33 脚注 36（这类图表与复合在表示论中常见）、p.33 脚注 37（$\Gr_T$ 有群结构）。

译者注（`\yizhuw`）5 处：

1. §11 开篇（p.30）：「Richard 负责 TeX 录入」指本节笔记由 Richard Hughes 提供，讲者是 Vaibhav，两说并不矛盾（对应疑点清单 Q20；s00 前言已有同义说明，此处就近再点一次）。
2. §11 注（David）：「$1+2=3$」的含义；底本记录者自承没听清，不代为补足。
3. §12 第二条 bullet：底本句子残缺，照残缺直译。
4. §12 命题 12.4：$e_0$「最小的余特征标」与 $IC_{e_0}$（对应疑点清单 Q17），说明单位对象通常取零余权处的 $IC_0$，照录原文不擅改。
5. §12 定理 12.12 (2)：$(t_!b^*\mathcal{A})_\nu$ 指分次等价下对应 $\nu$ 的分次片，故等于 $S_\nu$ 上的紧支上同调。

## 5 存疑

**0 条。** Q17 已按「照原文 + 译注说明」处理并关闭；Q20 在 s00 与 s11 两处说明，无遗留。译文未出现替代讲者补证的地方：凡底本只给「梗概」「证明想法」的（12.1、12.4、12.8），一律照译并保留「梗概／想法」字样。

## 6 自检结果

- `python 工程文件/tools/check_section.py s11 s12` → `[s11] OK (no ! errors)`、`[s12] OK (no ! errors)`，退出码 0。
- 单节编译：s11 排 3 页、s12 排 4 页；log 中 0 条以 `!` 开头的错误，无 Undefined control sequence、无 Overfull/Underfull box。
- 逐式核对（对照 p030–p034 页面图）：定义 11.2/11.5、例 11.3、命题 11.4、定理 11.6、命题 12.1–12.13、(12.9) 的编号与符号均按图重建。
- 页锚：pp.30–34 每页恰好一次。p.32 页首属 §11（该页从定义 11.5 起），故 `\srcpage{32}` 落在 s11；s12 只在 p.33（分解定理续文处）与 p.34（「这可以解释为 $T$ 的几何 Satake」处）放锚，以免重复。
- 一处本地宏：底本用「方框中的星」$\boxstar$ 记多重外卷积，stmaryrd 并未提供该符号，故在 s11 文件头用 `\providecommand{\boxstar}{\mathbin{\boxed{\star}}}` 就地定义（未改 preamble、未改其他文件）。若要收进 preamble 可随时迁移。
- 未改动：preamble.tex、main.tex、其他节、glossary.tsv、STYLE_GUIDE.md；未运行 git、未联网。
