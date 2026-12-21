# SY22-06 文体与体例（STYLE_GUIDE）

> 继承 `04_playbook/01_数学文献翻译纪律.md` 与 `17_仓库理念与上传规范.md`；本文件只写本篇差异与裁决。术语冻结表见 `工程文件/work/glossary.tsv`，定义见 `definitions.tsv`，疑点见 `疑点清单.tsv`。

## 一、文体

1. 现代汉语学术物理／数学物理语体，一句一个逻辑重心，主谓尽量早出现；英文长句可拆分，但不增删论证、不改变条件与结论的强弱。
2. 不用「被……所……」「进行……的讨论/计算/研究」「对于……而言」「使得……得以……」「关于……的讨论」等翻译腔；避免一句超过 60–70 汉字（公式列举句从宽）。
3. 英文术语、人名、基金号、机构名与汉字之间留半角空格；全角标点；行内公式句末标点放在公式之后。
4. 人名保留拉丁，不音译：Calogero、Moser、Krichever、Sutherland、Wilson、Weierstrass、Fubini、Study、Yang、Baxter、Ruijsenaars、Sklyanin、Casimir、Verma、Toda、Weyl、Lie、Hamilton、Fock、Freund、Losev、Olshanetsky、Rosly、Shatashvili、Zabrodin、Rubtsov、Soros、ProMathematika、RFFI 等。
5. 原文 §1–§2 的推导用陈述语气；§3 的 `propose`、`hypothetical`、`expect`、`hope`、`suggest`、`should` 分别译「提出」「假想」「预期／希望」「提示」「应当」，不得升格为已证。

## 二、数学零改动（硬规则）

1. 行内 `$...$`、`equation`/`eqnarray`/`$$...$$` 全部逐字符照源；只把源旧宏 `\beq/\eeq` 规范为标准 `equation` 环境；保留 `\label`、`\ref`、`\cite` 的参数与多重集，不改写、不合并、不新增引用。
2. 原稿自定义数学宏在中文导言重定义：`\curve`=$\Sigma_\tau$、`\intc`=$\int_{\Sigma_\tau}$、`\slnc`=$\mathfrak{sl}_N(\mathbf C)$ 的源字体写法、`\SLnc`、`\sun`、`\elg`、`\eld`、`\ppz`、`\aaz`、`\ggz`、`\haha`=$\theta_{11}$、`\lll`=$\lambda$。译块照源使用这些宏，不另造符号。
3. 旧字体开关 `{\sf i}`、`{\bf C}`、`{\cal G}`、`{\cal O}`、`{\it sl}` 等原样；不把源 `Im \tau` 改为 `\operatorname{Im}`；不把正文非数学的 `j`、`3d` 增补为数学模式。
4. 原书疑似笔误/记号张力照排 + 就近 `\zhnote`：式 (1.3) 第三行 $g\bar\partial g$ 疑漏 $-1$；`Fubini-Shtudi` 拼写；$\tau_2$ 未定义；迹恒等式中 $-\wp(z)$ 在分式与求和之外；Toda 约化 $a_i=x_i+(j-1)b/\kappa$ 的 $i/j$ 混用。详见疑点清单 y03、y04、y09、y10、y11。

## 三、结构与公式编号

- 底本为 1994 年 `\documentstyle[12pt]{article}` 单栏旧稿；成品用 article + ctex(Fandol) A4 11pt 单栏、2.5cm 边距、1.15 行距。
- 节号沿用阿拉伯数字 1–4：`\section{二维流代数}`、`\section{哈密顿约化与可积模型}`、`\section{二维 Yang–Mills 理论的椭圆变形}`、`\section{致谢}`。§4 原文 `Acknowledegments` 拼写照勘误，中文标题「致谢」；它是第 4 节。参考文献由 `refs.tex` 自动排在 `\section{致谢}` 后，不编号「参考文献」。
- **公式编号不按节归零**（旧式计数器累计）：(1.1) p2、(1.2) p2、(1.3) p2、(1.4) p2、(1.5) p3、(2.6) p4、(3.7) p5。因此 ch03 在 §2 标题后写 `\setcounter{equation}{5}`，ch05 在 §3 标题后写 `\setcounter{equation}{6}`；否则现代 article 会输出 (2.1)、(3.1) 而偏离底本。
- 无编号 `$$...$$` 不新增编号；式 (1.3) 为三行 `eqnarray`（前两行 `\nonumber`、末行 `\label{graction}`），保持原环境；标签集合 `cocycle, pairing, graction, sympl, moment, solution, ellaction` 全保留。
- 参考文献 `源码/refs.tex` 由 `tools_make_refs.py` 从底本 `thebibliography` 原样摘录 10 条；不译、不纠错、不删未被正文引用的 [3]。
- 无图、无表、无定理/定义环境、无原文脚注。

## 四、译注（`\zhnote`）

1. 统一用导言定义的 `\zhnote{...}`（蓝色脚注，自动编号），放所注中文词句之后，绝不放进数学环境或 `$...$` 内部。
2. 每条以 `[依据：原书 …]`、`[译者按：…]` 或 `[译者按（上下文核对，无外部依据）：…]` 开头；`translate_kit check` 认 `[来源：`、`[译者按`、`[依据：` 或 `\cite{`。
3. 只注真会卡住处：关键记号/约定、疑误与作用域。每块 0–4 条，全篇目标约 10–14 条。解释性注不得冒称外部来源；不引网络二手，只在必要时用原书内部依据与上下文说明。
4. 注中也不得出现半角中文标点、`待核`/`待补`/`TODO`/`???`/黑名单词。已冻结必注：ch02 式 (1.3) 漏逆号；ch03 Fubini–Shtudi 拼写与 $\mathcal O_\nu^-$ 上标混用；ch04 $\tau_2$、$-\wp(z)$ 作用域、$i/j$ 下标；其余可选注依契约。

## 五、术语冻结（摘录，完整 98 条见 `glossary.tsv`）

- elliptic Calogero–Moser system=椭圆 Calogero–Moser 系统；Lax operator=Lax 算子；Lax matrix=Lax 矩阵；Krichever 保留；integrable Hamiltonian system=可积哈密顿系统；Hamiltonian reduction=哈密顿约化；cotangent bundle=余切丛；central extension=中心扩张。
- current algebra=流代数；two-dimensional current algebra=二维流代数；current group=流群；loop group=环路群（**不写圈群**）；Lie algebra=李代数；elliptic curve=椭圆曲线；modular parameter=模参数；2-cocycle=2-余循环（不写 2-上闭链）；holomorphic 1-differential=全纯 1-微分；A-cycle/B-cycle=A-圈/B-圈；pairing=配对；dual=对偶。
- symplectic form=辛形式；symplectic manifold=辛流形；moment map=矩映射（不写动量映射）；semisimple=半单；maximal torus=极大环面；coadjoint orbit=余伴随轨道；large gauge transformation=大规范变换；flat connection=平坦联络；moduli space=模空间；matrix elements=矩阵元；diagonal/non-diagonal components=对角/非对角分量。
- meromorphic function=亚纯函数；pole=极点；monodromy=单值性；section（线丛）=截面；theta function=theta 函数；Weierstrass $\wp$ 函数保留；invariant=不变量；coupling constant=耦合常数；quantum correction=量子修正；Toda chain=Toda 链；Toda lattice=Toda 格点；Toda theory=Toda 理论。
- trigonometric Calogero–Moser model=三角 Calogero–Moser 模型；Sutherland model=Sutherland 模型；effective theory=有效理论；zero mode=零模；gauge field=规范场；cylinder=柱面；Wilson line=Wilson 线；symmetric power=对称幂；fundamental representation=基本表示；elliptic deformation=椭圆变形；Yang–Mills theory=Yang–Mills 理论；action=作用量；gauge field strength=规范场强；time-like circle=类时圆；Lagrangian=拉格朗日量；Chern–Simons action=Chern–Simons 作用量；external magnetic field=外磁场；wave function=波函数；spectrum=谱。
- regular representation=正则表示；irreducible representation=不可约表示；affine Lie algebra=仿射 Lie 代数；Verma module=Verma 模；highest weight=最高权；level（仿射表示）=水平；intertwiner=缠结算子（不写缠绕/纠缠）；path integral=路径积分。
- elliptic Sklyanin algebra=椭圆 Sklyanin 代数；asymmetric spin system=非对称自旋系统；nearest-neighbour interaction=最近邻相互作用；quadratic algebra=二次代数；finite-difference operator=有限差分算子；elliptic function=椭圆函数；differential operator=微分算子；spin=自旋；Casimir=Casimir 算子；two-particle elliptic Calogero–Moser Hamiltonian=两粒子椭圆 Calogero–Moser 哈密顿量。
- spectral parameter=谱参数；world sheet=世界面；Yang–Baxter equation=Yang–Baxter 方程；elliptic Ruijsenaars model=椭圆 Ruijsenaars 模型；tower of integrable Hamiltonians=可积哈密顿量塔；solitonic interpretation=孤子解释；finite-gap solution=有限隙解；KP hierarchy=KP 层级；matrix model=矩阵模型。
- **不要译的专名/记号**：Calogero、Moser、Krichever、Sutherland、Weierstrass、Fubini、Study、Wilson、Yang、Baxter、Ruijsenaars、Sklyanin、Casimir、Verma、Toda、KP、Chern、Simons、Soros、ProMathematika、RFFI、N.N. 等；`$R_\nu$`、`$\mathcal O_\nu^\pm$`、`$\theta_{11}$`、`$\wp$`、`$\omega_{m_jn_j}$`、`$a_{ij}$`、`$f_i f_j^*$`、`$g\bar\partial g$`、`$\bar\partial$`、`$\tau_2$`、`$F_{t\bar z}$`、`$S_\tau$`、`$M_{\lambda,\kappa}$` 等记号照源。

## 六、逐块自检与交接

1. 只写 `源码/chunks/<自己块>.tex` 与 `工程文件/work/handoff/<自己块>.md`；不改 main.tex、refs.tex、其他块、本指南、glossary、definitions、疑点、contracts、chunks.json、页图/原文；不跑 git、不跑 xelatex、不写仓库级文件。
2. 写前完整读 `work/src_chunks/<块>_src.tex`、`contracts/<块>.md`、`通读笔记.md`、`glossary.tsv`；公式/歧义看 `work/orig_pages/orig_pN.png`（L4 派生，不入库）。
3. 写后运行 `python 工程文件/work/tools_checkchunks.py chNN -v`（只读，不编译）应 PASS；交接写块 id、源行与页、实际汉字/译注数、自检结果、术语使用、原文疑点/新增候选、给 Lead 的复核点（不贴全文）。
4. Lead 会逐块重读、对照源/页图复核并最终验收；译手自述不当作证据。
