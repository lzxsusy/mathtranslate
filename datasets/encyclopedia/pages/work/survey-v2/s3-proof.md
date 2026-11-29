## §3 2024 五部曲：证明的轮廓

**本节回答**：上一节把主定理固定为 $D(\mathrm{Bun}_G)\simeq \mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$；本节回答它是怎么被证明的——2024 年那组论文各证了哪一块、彼此怎样咬合？SCH26 的十步论证地图上，每一步用哪台机器、哪一步背后是外部大定理？为什么证明不是「对每个局部系统造一个特征层」，而是「先选定正确的子范畴，再用两个构造源生成整个层范畴，最后只在尖点处做一次刚性收口」？三根支柱——Whittaker 层、Kac–Moody 局部化、谱作用与 $D_{\mathrm{Nilp}}$——各撑住哪一段，抽掉哪根会塌？读完本节，你应当能默写十步地图、指出三处「先信一次」的外部输入，并说清五篇论文各自不可替代的位置。

结论先行：**证明是一台范畴机器，不是一串逐点构造。** 它先把自守侧的层范畴改造成正确的子范畴 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$，再把 Hecke 作用对角化为谱叠上的作用，然后用两个构造源——Eisenstein 级数与 Kac–Moody 局部化——生成整个范畴，最后把剩下的尖点部分归约成一条「重数一」的刚性陈述。理解这条流水线，比记住任何单个定理编号都重要：编号会变，流水线的形状不会。

### 3.1 五篇论文速览与依赖结构

结论先行：五部曲不是五篇并列的论文，而是一条有方向的流水线——第 I 篇给骨架与一个方向，第 II 篇给唯一的局部构造引擎，第 III 篇把 Eisenstein 侧与谱侧对齐、把问题归约到尖点，第 IV 篇给出尖点收口所需的双伴随并处理经典群，第 V 篇收口重数一；char $p$ 论文再把特征 $0$ 的结论退化到正特征。

「五部曲」是本文（编者）对 2024 年五篇预印本的合称，文献里常写作 GLC I–V，并非原作者使用的术语。同一套证明在 BZ26 的两种记账里分别被写成「三篇论文加一部两卷本专著」〔BZ26 p.2〕与「五篇论文序列」〔BZ26 p.26〕：三篇短文是 I、IV、V，两卷本对应 II、III 两篇长文。两种记账指同一组论文，不是两套证明，页数与编号也不必逐篇一一对应；以下按 arXiv 五篇组织，因为 SCH26 的十步地图按这个版本编排。

| 编号 | arXiv | 页数 | 核心产出 | 在十步中的位置 |
|---|---|---|---|---|
| I | 2405.03599v3 | 43 | 构造 Langlands 函子 $L_G$（一个方向），并把 de Rham / Betti / 受限各版本归一到同一个猜想〔GLC I 定理 1.6.2；定理 3.5.6〕 | 步 7 的骨架 |
| II | 2405.03648 | 448 | 临界水平的基本局部等价（FLE）与 Kac–Moody 局部化，以及它与整体函子的交互〔SCH26 定理 11.4 p.51〕 | 步 9 |
| III | 2409.07051 | 330 | 与抛物诱导、常数项的相容性；在 Eisenstein 生成的子范畴上为等价〔SCH26 定理 10.1 p.47〕 | 步 8 |
| IV | 2409.08670 | 64 | ambidexterity：尖点限制的左右伴随相同；归约到「一般位置 oper 结构空间可缩」，经典群由 BKS 收口〔CL23 定理 16.8.1 p.81；注 16.9.2 p.82〕 | 步 10 的一半 |
| V | 2409.09856v3 | 62 | 重数一定理：不可约局部系统对应的 Hecke 特征层唯一〔SCH26 §12 p.52–53；注 12.1 p.53〕 | 步 10 |
| char $p$ | 2508.02237 | 77 | 把特征 $0$ 的等价退化为特征 $p$ 的 $\mathrm{LocSys}'$ 版本〔SCH26 定理 2.12 p.18〕 | 定理 2.11 之后的补丁 |

{{card:bzg/concept/proof-map}}

五篇的分工不是按页数切的，而是按 CL23 的「五部件」切的。CL23 把主定理的证明拆成五块：粗 Langlands 函子 $L_G^0$ 的构造与刻画、从粗函子到 $\mathrm{IndCoh}_{\mathrm{Nilp}}$ 的重整化提升、Eisenstein 与常数项的相容性、Eisenstein 生成子范畴上的归纳、以及尖点收尾〔CL23 §16 p.76–83〕。第 I 篇对应第一块并统一四个形式版本；第 II 篇对应第三块的常数项侧与第五块的 oper 几何；第 III 篇对应第三、四块；第 IV 篇对应第五块的 (c)(d)(e) 三步；第 V 篇收第五块最后的尾。换句话说，五篇论文的边界大体就是五部件的边界，只是第 II 篇同时跨了两块——这也是它 448 页的原因之一。这个对照值得记住，因为它把「为什么需要五篇」变成一个可检查的问题：任何一篇若真能被省掉，它负责的那一块就必然在别处被重新证一遍。

另需交代 char $p$ 论文的位置：它不在五部件里，而是定理 2.11 之后的一层补丁。CL23 的五部件表只覆盖特征 $0$；特征 $p$ 的结论要另走「提升到 $W(k)$、由一般纤维退化」的路线，其代价是出现 $\mathrm{LocSys}'$〔SCH26 定理 2.12 p.18〕。这也是为什么 3.10 节的边界矩阵把特征 $p$ 单列一行，而不是并进「已证」一栏。

读这张表还有两个提醒。其一，第 I 篇的四版本等价不是附带结果：de Rham、Betti、étale 以及受限与非受限版本之间，只有通过这一篇的等价才能互相搬运；「证明可以只在 de Rham 做、其余版本免费得到」这句话的代价，就是这一篇 43 页〔GLC I 定理 3.5.6〕。其二，第 IV 篇最短（64 页），却承担尖点收口的核心输入——篇幅与重要性在这条链上完全不成比例，这也是为什么不能用页数估计一篇论文的分量。

依赖关系要分两层读。第一层是**语言依赖**：第 I 篇提供全套词汇——函子 $L_G$、Hecke 特征层、de Rham 与 Betti 四版本等价〔GLC I 定理 3.5.6〕——其余四篇都在第 I 篇的语言里补全。第 I 篇构造的是「自守侧 $\to$ 谱侧」的一个方向，并给出它的唯一刻画〔GLC I 定理 1.6.5〕；要变成等价，还必须补上反方向的构造与像的刻画，这正是 II–V 分担的部分。第二层是**技术依赖**：第 III 篇的主要定理用第 II 篇的 Kac–Moody 局部化〔据 SCH26 §10 p.48 与 CL23 §16 p.77–80 的转述〕；第 V 篇的尖点收口需要第 IV 篇「左右伴随相同」这条输入〔SCH26 §12 p.52〕。arXiv 编号顺序（I、II 在 5 月，III–V 在 9 月）不等于逻辑顺序：逻辑上 I 最先、V 最后，中间三篇是三个彼此独立的补丁。

页数本身就是一个信号。按 arXiv 摘要页数计，五篇合计约 950 页，加上 char $p$ 论文约 1024 页；其中 II 与 III 占去四分之三。这不是一篇文章的体量，而是一台把 2015 年以来所有技术积累装进去的机器：AG15 的幂零支撑（2015）、Ben-Zvi–Nadler 与 Nadler–Yun 的 Betti 谱作用（2018、2019）、AGKRRV 的限制变差与 Frobenius 迹（2020、2021）、Heyer–Mann 的 ambidexterity 形式化（2024）、Kuppel 的 prim 刻画（2024）。五部曲的贡献不是发明其中任何一件，而是把它们装配成一条闭环。

### 3.2 十步论证地图

结论先行：SCH26 的十步不是十篇论文的摘要，而是十个「被引用的定理」组成的依赖链：每一步的输出是下一步的输入，三根支柱分别插在步 4–5、步 7、步 9。下面逐步给编号与原文印刷页；凡是本报告只转述、未核原文内部编号的地方，一律标「据 SCH26」。

**第 1 步 · 数域 $\to$ 函数域（§1，p.2–10）**。起点是数域版中心问题：描述带 Hecke 代数 $\mathbb{T}$ 作用的向量空间 $\mathcal{A}(M/\Gamma)$〔SCH26 问题 1.2 p.3；假设 1.1 p.3〕。Scholze 接着指出，$\mathbb{T}$ 的局部因子由 Satake 同构识别为 $\mathcal{O}(\hat G/_{\mathrm{ad}}\hat G)$〔SCH26 p.4–5〕，于是「Hecke 特征值」就是「对偶群里的共轭类」。但这条路线在数域本身走不通：注 1.9 明说这一策略在第一步就无可挽回地失效，因为不存在 $X_{\overline{\mathbb{F}}_q}$ 的类比〔SCH26 注 1.9 p.10〕。整条证明因此住在函数域与几何世界里，这一步是前提而非论证。

**第 2 步 · 陈述猜想（§1–§2，p.5–18）**。数域版猜想说 $\mathcal{A}(M/\Gamma)$ 可提升为 $\mathrm{LocSys}_{\hat G}$ 上的拟凝聚层，且该层就是对偶复形〔SCH26 猜想 1.5 p.6〕；但它卡在两个未定义的概念上——$\hat G$-局部系统是什么、$\mathrm{LocSys}_{\hat G}$ 是哪种叠〔SCH26 注 1.6 p.6–7〕。几何版把这两个位置换掉：$D(\mathrm{Bun}_G)\simeq\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$，$D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$-线性，归一化把结构层送到 Whittaker 层〔SCH26 猜想 2.10 p.17〕。归一化不是装饰：它把这个等价钉死到相差唯一同构〔SCH26 注 9.4 p.42〕。

**第 3 步 · 自守侧范畴化（§2，p.11–19）**。定理 2.2 说明层范畴确实是函数空间的范畴化：$\mathrm{tr}(\mathrm{Fr}\mid D(\mathrm{Bun}_G))\cong\mathcal{A}_c(\mathrm{Bun}_G(\mathbb{F}_q))$〔SCH26 定理 2.2 p.12〕。注意它的关键前提——$D(\mathrm{Bun}_G)$ 必须取带幂零奇异支撑的层，这是 Laumon 1987 第 6 节的洞见〔SCH26 §2 p.12〕，也是第 4 步的伏笔。同一步给出谱作用的存在：$D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$ 作用在 $D(\mathrm{Bun}_G)$ 上并细化 Hecke 作用〔SCH26 定理 2.7 p.16〕。注 2.8 点明其含义：自守形式空间从 $\mathbb{T}$-模提升为 $\mathrm{LocSys}_{\hat G}$ 上的模，这就已经是「自守 $\to$ Galois」方向〔SCH26 注 2.8 p.16〕。这一步的分量在注 2.3 里有一句提纲挈领的话：几何 Langlands 用范畴做代数，最终证出的是 Arthur–Ramanujan 这类具体数论陈述〔SCH26 注 2.3 p.13〕；Raskin 2025 已宣布与 Gaitsgory、V. Lafforgue 合作的推论，即函数域情形的 Arthur–Ramanujan〔SCH26 §1 p.9〕。换句话说，第 3 步不是「准备」，而是把「函数空间的范畴化」单独证掉。

**第 4 步 · 选对子范畴（§3，p.19–23）**。先说要选什么：de Rham 情形自守侧取的是**完整**的 $D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)$——SCH26 明说这里「不取 (ind-)holonomic 子范畴」〔SCH26 §3 p.23〕；需要取子范畴的是 Betti/étale 情形，那里正确的自守范畴是 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)\subset D(\mathrm{Bun}_G)$〔SCH26 §2 p.17；§3 p.22〕。定理 3.4 给出子范畴的三重刻画：幂零奇异支撑 $\iff$ Hecke-lisse $\iff$ 属于 $\mathrm{Ind}\,D(\mathrm{Bun}_G)^{\mathrm{prim}}$，并把这个全子范畴记作 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$〔SCH26 定理 3.4 p.21〕。证明路线不对称：(2)$\Rightarrow$(1) 是 AGKRRV 2020b 的定理 14.4.4，(2)$\Rightarrow$(3) 要等第 6 步的投影子〔据 SCH26 定理 3.4 p.21 转述〕。同一步的注 3.1–3.3 交代六函子形式化的两套约定：作者自承对 $(-^!, -_*)$ 那一套「只有表面理解」，本报告改用 $(-^*, -_!)$ 以便与 D-模六函子相容，但这个选择对 GLC 等价不重要〔SCH26 注 3.1–3.3 p.20–21〕。值得单独记下的是三种刻画各自服务于谁：几何学家用 (1)，因为奇异支撑是 Hitchin 系统的语言；表示论学家用 (2)，因为它把问题化成 Hecke 算子在 $X$ 方向的局部常值性；形式化学家用 (3)，因为 prim 是六函子里不需要额外几何输入的那个定义。三种语言能互相翻译，才是这一步被称为「选对子范畴」而不是「定义一个子范畴」的原因。

**第 5 步 · 谱作用的三种强度（§4–§5，p.23–33）**。Betti 情形：给出 $D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G}^{\mathrm{Betti}})$ 作用，等价于给出关于 $I$ 函子式的幺半正合函子 $\mathrm{Rep}(\hat G^I)\to\mathrm{End}(\mathcal{C})^{B\pi_1^I}$〔SCH26 定理 5.1 p.26〕，而 $D_{\mathrm{Nilp}}$ 上的作用由此得到〔SCH26 推论 5.3 p.28〕。de Rham 情形难得多的：定理 5.9 说 $D(\mathrm{Bun}_G)$ 作为 $\mathrm{LocSys}^{\mathrm{dR,Gest}}_{\hat G}$ 上的范畴层支撑在子空间 $\mathrm{LocSys}^{\mathrm{dR}}_{\hat G}\hookrightarrow\mathrm{LocSys}^{\mathrm{dR,Gest}}_{\hat G}$ 上，等价地，$D_{\mathrm{qc}}(*/\hat G)_{\mathrm{Ran}}$ 的作用经过 Verdier 商分解〔SCH26 定理 5.9 p.32〕。这一步是分水岭：Betti 与 étale 的谱作用「本质上是形式废话」，de Rham 的谱作用用到了 Kac–Moody 局部化，因而是非平凡定理〔SCH26 注 2.9 p.17〕。三种强度还各有一句技术注脚：命题 5.8 说 $D_{\mathrm{qc}}(*/\hat G)_{\mathrm{Ran}}$ 满足 1-affine 性，这是把谱作用写成范畴层的前提〔SCH26 命题 5.8 p.31〕；注 5.10 解释 de Rham 情形为什么不能指望更强的结论——取 lisse 对象的函子不与基变换交换，所以「沿 $X^I$ 局部常值」这种精确刻画在 de Rham 没有对应物；注 5.11 则承认，至今不知道如何用生成元与关系把 $\mathrm{LocSys}^{\mathrm{dR}}_{\hat G}$ 从 $\mathrm{LocSys}^{\mathrm{dR,Gest}}_{\hat G}$ 里切出来〔SCH26 注 5.10–5.11 p.32–33〕。

**第 6 步 · 投影子与 Frobenius 迹（§7–§8，p.35–40）**。注 7.1 造出 Beilinson 谱投影子 $P:D(\mathrm{Bun}_G)\to D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$，它是谱局部化的拉回，且不是包含的伴随〔SCH26 注 7.1 p.36〕。例 8.1 把范畴迹还原成循环 Bar 复形：对 $\mathcal{C}=D(A)$，$\mathrm{tr}(F\mid\mathcal{C})$ 由 $[\cdots\to A\otimes A\otimes A\to A\otimes A\to A]$ 计算〔SCH26 例 8.1 p.38〕。定理 8.2 是本章的枢纽：$\mathrm{tr}(\mathrm{Frob}\mid D_{\mathrm{Nilp}}(\mathrm{Bun}_G))\cong\mathcal{A}_c(\mathrm{Bun}_G(\mathbb{F}_q))$〔SCH26 定理 8.2 p.39〕。注 8.3 交代另一半：谱侧的 Frobenius 迹用 Gaitsgory–Rozenblyum 2017 的 IndCoh 机器算，直接得多〔SCH26 注 8.3 p.40〕。

**第 7 步 · Whittaker 层与 Langlands 函子（§9，p.40–45）**。粗 Langlands 函子 $L_G^{\mathrm{coarse}}:D_{\mathrm{Nilp}}(\mathrm{Bun}_G)\to D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$ 定义为谱作用的右伴随〔SCH26 定义 9.2 p.42〕；定理 9.3 说它存在唯一的保余极限提升 $L_G:D_{\mathrm{Nilp}}(\mathrm{Bun}_G)\to\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$，且把紧对象送到最终余连通对象〔SCH26 定理 9.3 p.42〕。核心技术是几何 Casselman–Shalika：$D_{\mathrm{qc}}(*/\hat G)\to D^!(LU^{\Theta}\backslash^{\psi}\mathrm{Gr}^{\Theta}_G)$，$V\mapsto\mathrm{Sat}(V)\star\Delta$ 是范畴等价〔SCH26 定理 9.6 p.44〕，由此 $\mathrm{Whit}(G)\cong D_{\mathrm{qc}}(*/\hat G)_{\mathrm{Ran}}$，Poincaré 函子 ${\mathrm{Poinc}}_!$ 与之相容〔SCH26 推论 9.7 p.45〕。顺带说一句注 9.5 的技术背景：投影 $[\mathrm{Gr}_G]_D\to[*]_D$ 是 1-étale 但非 1-proper，所以层范畴层面拉回有好左伴随、没有好右伴随；正确的「层范畴」是把左伴随施于单位范畴层，得 $D^!(\mathrm{Gr}_G)=\mathrm{colim}_!D(\mathrm{Gr}_{G,\le\mu})$〔SCH26 注 9.5 p.43〕。这条注解释了为什么定理 9.6 的两侧都带 $!$：不是记号偏好，而是没有更好的选择。

**第 8 步 · Eisenstein 与第二伴随（§10，p.45–49）**。定理 10.1 断言常数项 $\mathrm{CT}^{P^-}_!$ 是 Eisenstein 函子 $\mathrm{Eis}^P_!$ 的右伴随，而且这条伴随关系在核的 $(\infty,2)$-范畴层面就成立〔SCH26 定理 10.1 p.47〕，来源是 Drinfeld–Gaitsgory 2016。注 10.2 解释为什么这一步逼出 $\mathrm{IndCoh}_{\mathrm{Nilp}}$：$\mathrm{Eis}^P_!$ 保紧对象，而 $D_{\mathrm{qc}}$ 上的谱对应物不保〔SCH26 注 10.2 p.48〕。秩归纳要求把 $G$ 的尖点部分与真 Levi 部分分开，第二伴随正是让「Eisenstein 生成」这句范畴陈述可用的函子性。

**第 9 步 · Kac–Moody 局部化与 opers（§11，p.49–52）**。定义 11.1 引入 $\mathrm{Op}^{\mathrm{monfree}}_{\hat G}$：形式圆盘上带平坦联络的 $\hat G$-丛（全平凡，由中心点处一个挠子决定）加去心圆盘上的 oper 结构〔SCH26 定义 11.1 p.50〕。定理 11.4 是五部曲中与第 II 篇对应的一步：临界水平 Kac–Moody 表示范畴 $\mathrm{KL}(G)_{\mathrm{crit}}$ 等价于 $\mathrm{IndCoh}^*(\mathrm{Op}^{\mathrm{monfree}}_{\hat G})_{\mathrm{Ran}}$，并与 $L_G$、$\mathrm{Loc}_G$、$\mathrm{Poinc}^{\mathrm{spec}}$ 构成交换图〔SCH26 定理 11.4 p.51〕。注 11.5 说明它的用法：给一个带 oper 结构的局部系统，就能造出 $\mathrm{Bun}_G$ 上一个 D-模，且它正是该系统的 Hecke 特征层〔SCH26 注 11.5 p.51〕。补一句注 11.2 的技术内容：映射 $f:*/LG\to*/(LG)_{\mathrm{dR}}$ 把 $f_{1\sharp}\mathbf{1}$ 变成 $*/(LG)_{\mathrm{dR}}$ 上的范畴层，其底范畴 $*/(LG)^{\wedge}$ 就是 Kac–Moody 表示；取球向量（$L^+G$-不变量）后得到 $D_{\mathrm{qc}}(*/(L^+G\subset LG)^{\wedge})$〔SCH26 注 11.2 p.50〕。这段交代了为什么第 9 步的「自守侧」是表示范畴而非层范畴：它本来就是 $\mathrm{Bun}_G$ 上 D-模的局部模型。

**第 10 步 · 尖点收口（§12，p.52–53）**。Eisenstein 侧（第 III 篇）与 Kac–Moody 侧（第 II、IV 篇）都已与谱侧相容，剩下常数项函子的核，即尖点部分。收口路线是：尖点函子 $\mathbb{L}^{\mathrm{cusp}}_G$ 保守（Færgeman–Raskin 2025）$\Rightarrow$ 左右伴随相同 $\Rightarrow$ 单子 $A_{\hat G}$ 自对偶 $\Rightarrow$ $A_{\hat G}$ 是局部系统 $\Rightarrow$ 由 BKS 的连通性得 $A_{\hat G}\cong\mathcal{O}$ 的若干拷贝 $\Rightarrow$ 重数一〔SCH26 §12 p.52–53〕。注 12.1 交代为什么把「处处重数一」化为「整体截面层重数一」：de Rham 情形 $\mathrm{LocSys}$ 的整体截面极少，只有后者适合在自守侧计算〔SCH26 注 12.1 p.53〕。

{{card:bzg/concept/spectral-action}}

三根支柱到这里就位了，值得单独点名，因为它们是「抽掉就塌」的三处。

**支柱一：Whittaker 层（最尖、最刚性）。** 它同时承担三件事——归一化（结构层 $\mapsto$ Whittaker 层）、几何 Casselman–Shalika（Whittaker 侧就是 $\mathrm{Rep}(\hat G)$ 侧）、保守性（Whittaker 系数为零则对象为零）。抽掉它，等价只能定义到相差自同构，尖点形式也没有可用的检测器。

**支柱二：Kac–Moody 局部化（唯一的构造来源）。** 它是「从谱数据造自守对象」的唯一一般程序，且只在 D-模设定存在〔SCH26 §2 p.19；BZ26 §5.5 p.25〕。抽掉它，「Galois $\to$ 自守」方向没有构造，秩归纳里「由 opers 生成」的那一半不存在。

**支柱三：谱作用与 $D_{\mathrm{Nilp}}$（把几何变成可计算函子）。** 抽掉它，Hecke 作用无法对角化，定理 2.2 与定理 8.2 的迹都不可算，整个「范畴做代数」的框架落空。

```mermaid
flowchart TD
    S1["1 数域 → 函数域<br/>问题 1.2 p.3；注 1.9 p.10"] --> S2["2 陈述猜想<br/>猜想 1.5 p.6；猜想 2.10 p.17"]
    S2 --> S3["3 自守侧范畴化 + 谱作用<br/>定理 2.2 p.12；定理 2.7 p.16"]
    S3 --> S4["4 选对子范畴<br/>定理 3.4 p.21"]
    S4 --> S5["5 谱作用的三种强度<br/>定理 5.1 p.26；推论 5.3 p.28；定理 5.9 p.32"]
    S5 --> S6["6 投影子 + Frobenius 迹<br/>注 7.1 p.36；例 8.1 p.38；定理 8.2 p.39"]
    S6 --> S7["7 Whittaker 与 L_G<br/>定义 9.2；定理 9.3、9.6；推论 9.7"]
    S7 --> S8["8 Eisenstein 第二伴随<br/>定理 10.1 p.47"]
    S8 --> S9["9 KM 局部化与 opers<br/>定义 11.1 p.50；定理 11.4 p.51"]
    S9 --> S10["10 尖点收口 §12 p.52–53"]
    P1["支柱一：Whittaker 层"] -.-> S7
    P2["支柱二：Kac–Moody 局部化"] -.-> S9
    P3["支柱三：谱作用 / D_Nilp"] -.-> S4
    P3 -.-> S5
```

图的读法：实线是依赖，虚线是三根支柱插入的位置。注意支柱三插了两次——它既是步 4 的判据（$D_{\mathrm{Nilp}}$ 的刻画），又是步 5 的对象（谱作用）；这不是重复，而是同一件事在两个层面的出现。另一点图上没有画：第 10 步之外还有一条回到第 2 步的边——对定理 2.12 取 Frobenius 迹得定理 1.7〔SCH26 §2 p.19〕，它经第 6 步的定理 8.2 落地。整条链因此是闭环，而非单向流水线；BZ26 把它形容为「包围并攻占」而不是「沿测地线直取」〔BZ26 §6 p.26〕。

### 3.3 自守侧层范畴与谱作用

结论先行：$D(\mathrm{Bun}_G)$ 能被「谱分解」，是因为它作为范畴自对偶，而且带一个交换代数的模结构；谱作用给出主定理的一半（自守 $\to$ Galois），另一半（Galois $\to$ 自守）才是 2024 年工作的重心。

先说自对偶。在核 $(\infty,2)$-范畴 $\mathcal{K}_D$ 中，$D(\mathrm{Bun}_G)$ 的对偶是它自己，自对偶数据由单位 $\Delta_!\mathbb{Q}_\ell:\mathbf{1}\to D(\mathrm{Bun}_G)\otimes_{\mathcal{K}_D}D(\mathrm{Bun}_G)$ 与余单位 $\pi_!\Delta^*$ 给出〔SCH26 §7 p.37〕。为什么光滑性就够：$\mathrm{Bun}_G$ 是光滑 Artin 叠，任何态射的 $f^*$ 与 $f^!$ 只差一个平移，Verdier 对偶直接把范畴送到自身的对偶，两种六函子形式化在紧对象层没有差别〔SCH26 注 3.3 p.21〕。这不是技术细节：没有自对偶，就定义不了范畴迹（第 6 步），也无法在 §12 对尖点函子取对偶。

再说谱作用。定理 2.7 给出 $D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$ 在 $D(\mathrm{Bun}_G)$ 上的作用，并细化 Hecke 作用〔SCH26 定理 2.7 p.16〕。把它翻译成一句人话：每个自守层都沿谱叠分解，分解的「坐标」是 $\hat G$-局部系统。注 2.8 说得更准确——自守形式空间从 $\mathbb{T}$-模提升为 $\mathrm{LocSys}_{\hat G}$ 上的模，这已经是「自守 $\to$ Galois」方向〔SCH26 注 2.8 p.16〕。为什么只是「半壁」：它承诺「自守对象沿谱叠分解」，却不承诺「每个局部系统都出现、且出现的对象唯一」。后者需要反方向，即 Galois $\to$ 自守；历史上这一方向靠逐个参数构造（opers $\to$ Hecke 特征层），2024 年升级成「两个构造源生成整个范畴」。

强度是有层次的，这一点最容易被忽略。Betti 与 étale 情形，谱作用几乎由 Hecke 作用形式地给出〔SCH26 定理 5.1 p.26；推论 5.3 p.28〕；de Rham 情形，作用的存在需要 Kac–Moody 局部化，且只以「支撑性」的形式出现——$D(\mathrm{Bun}_G)$ 支撑在 $\mathrm{LocSys}^{\mathrm{dR}}_{\hat G}$ 上〔SCH26 定理 5.9 p.32〕。这就是为什么整条证明最后落在 de Rham：它最难，但也最丰富——只有它同时拥有 D-模、opers 与 Kac–Moody 表示论。

还有一处微妙：严格成立谱分解的是子范畴 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$，不是整个 $D(\mathrm{Bun}_G)$〔SCH26 推论 5.3 p.28〕。这与 §2 里「把 $\mathrm{QCoh}$ 换成 $\mathrm{IndCoh}_{\mathrm{Nilp}}$」是同一件事的两面：陈述层面对应到 $\mathrm{IndCoh}_{\mathrm{Nilp}}$，证明层面则先把自守侧缩到 $D_{\mathrm{Nilp}}$。两侧的「削」是配套的。

把自对偶与谱作用放在一起看，$D(\mathrm{Bun}_G)$ 的行为确实像一个「范畴 Hilbert 空间」：自对偶给内积式的配对，谱作用给乘法算子，Hecke 算子就是这些乘法算子的一族可交换实现〔BZ26 §5.1 p.21〕。BZ26 用这个比喻解释为什么朴素谱侧必须换成 $\mathrm{IndCoh}$：非紧性与尖点增长条件让某些「特征向量」只能以广义函数的形式存在，而 $\mathrm{IndCoh}_{\mathrm{Nilp}}$ 正是「波前集幂零的广义函数」的范畴〔BZ26 §5.1 p.21–22〕。比喻之后严格地说：这不是定理，而是一条把三个技术选择（自对偶、$\mathrm{IndCoh}$、幂零支撑）串起来的启发式；把它当证明，就会犯 3.10 节末要点名的那个错误。

### 3.4 $D_{\mathrm{Nilp}}$ 与 ambidexterity

结论先行：主定理在 de Rham 情形定义在完整的 $D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)$ 上；在 Betti/étale 情形，正确的自守范畴取 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$，这个子范畴有三种等价刻画；六函子形式化与 ambidexterity 的作用，是让这三种刻画可以互相翻译——把「几何条件」（奇异支撑）换成可计算的「Hecke 条件」（沿曲线局部常值）。

为什么 Betti/étale 情形缩小范畴不会漏掉对象，可以给一个直观理由（严格地说，这不构成证明）：Eisenstein 级数给出连续谱，若允许全 $D(\mathrm{Bun}_G)$，谱侧就必须承载连续族的「广义函数」，而 $\mathrm{QCoh}$ 只承载多项式型对象，两边不可能等价。定理 3.4 把该留的部分精确地切出来：$A\in D(\mathrm{Bun}_G)$ 满足以下三条之一（在 $p$ 对 $G$ 充分大且非挠时三者等价）——(1) 幂零奇异支撑，即奇异支撑落在 $T^*\mathrm{Bun}_G=\mathrm{Higgs}_G$ 的幂零锥（Hitchin 零纤维）里；(2) Hecke-lisse，即对所有 $V\in\mathrm{Rep}(\hat G)$，$T_V(A)\in D(\mathrm{Bun}_G\times X)$ 沿 $X$ 局部常值；(3) $A\in\mathrm{Ind}\,D(\mathrm{Bun}_G)^{\mathrm{prim}}$〔SCH26 定理 3.4 p.21〕。

三条各有用处。条件 (1) 是几何的，连接 Hitchin 系统与微局部理论；条件 (2) 是可算的，它只说 Hecke 作用没有在 $X$ 方向产生非平凡变化；条件 (3) 是形式的，prim 指在 $*$-拉回下稳定的对象，属于六函子形式化的语言。证明路线也不对称：(1)$\Rightarrow$(2) 用奇异支撑对光滑拉回与固有前推的良好性（Nadler–Yun 2019 的定理 5.2.1、6.1.1）；(3)$\Rightarrow$(2) 先用 Heyer–Mann 2024 的引理 4.4.18(ii) 把 prim 对象归约到紧对象，再用「固有 $X$ 上 prim $\iff$ 可对偶」（推论 4.5.18）把 $p_!(B\otimes T_V(A))$ 压成局部系统；(2)$\Rightarrow$(1) 则是 AGKRRV 2020b 的定理 14.4.4；(2)$\Rightarrow$(3) 要等第 6 步的投影子〔据 SCH26 定理 3.4 p.21 转述〕。

{{card:bzg/concept/indicoh-nilpotent-support}}

六函子形式化的角色常被误解。注 3.1–3.3 交代的是「用哪套约定」：作者选择 $(-^*, -_!)$ 而不是 AGKRRV 2020b 的 $(-^!, -_*)$，理由是前者与 D-模六函子相容；两套在紧对象层只差 Verdier 对偶，而 $\mathrm{Bun}_G$ 光滑，所以 $D(\mathrm{Bun}_G)$ 与选择无关〔SCH26 注 3.1–3.3 p.20–21〕。作者甚至自承对另一套「只有表面理解」——这句话值得记住：§3 读起来抽象，是因为形式化被当成黑箱用，真正要的是那三条刻画。

ambidexterity 一词在这里第一次出现，但它的用处在 §12。字面意思是「左右伴随同时存在且相同」；在 §3 它已经是条件 (3) 的技术基础（prim 的稳定性），在 §12 它是尖点收口的枢纽：尖点函子的左伴随与右伴随同构，才能把单子的平凡性化成可算的自对偶问题〔SCH26 §12 p.52；CL23 定理 16.8.1 p.81〕。最后给一个反例说明 (2)$\ne$(3)：Betti 情形下 $D_{\mathrm{Nilp}}$ 仍刻画 Hecke-lisse 层，却不蕴含 prim；玩具模型是 $S^1$ 上的 $D(*/\mathbb{Z})\subset D(S^1)$——$\mathbb{G}_m$ 的结构层是紧对象，但它的茎是无穷维的，不是 prim〔据 SCH26 §3 p.21 转述〕。为什么 Betti 与 étale 有这样的差别？至少可以指出一条线索（以下是一种直观解释）：Betti 情形下 BZN 隔离出的正确范畴正是 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$，它是 $D(\mathrm{Bun}_G)$ 的真全子范畴〔SCH26 §2 p.17；§3 p.22〕；在该子范畴上幂零奇异支撑与 Hecke-lisse 等价，故 Hecke-lisse 不再额外筛选，而 prim 是更强的有限性条件——$S^1$ 的例子说明，一个对象可以在每点都有无穷维茎却不违反 Hecke-lisse。étale 与 de Rham 情形多了 Frobenius 或 D-模结构，局部系统与茎的对应更紧，两条件才重新对上；定理 3.4 要求 $p$ 充分大且非挠，正是为了让 étale 的六函子形式化与 $\mathrm{Ind}\,D^{\mathrm{prim}}$ 的刻画能兼容。

### 3.5 Beilinson 谱投影子与 Frobenius 迹

结论先行：$P:D(\mathrm{Bun}_G)\to D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$ 是一个「谱局部化」，它既证明 $D_{\mathrm{Nilp}}$ 由 prim 对象归纳生成，又让范畴迹可算；由此定理 8.2 把 $\mathrm{tr}(\mathrm{Frob}\mid D_{\mathrm{Nilp}})$ 算成 $\mathcal{A}_c$，主定理才回到函数层面（定理 1.7）。

构造的骨架是：$D(\mathrm{Bun}_G)$ 是 $D_{\mathrm{qc}}(*/\hat G)_{\mathrm{Ran}}$ 上的模；沿 $i:\mathrm{LocSys}^{\mathrm{ét}}_{\hat G}\times_{\mathrm{Gest}(D(e))}[*]_D\hookrightarrow\mathrm{LocSys}^{\mathrm{ét,Gest}}_{\hat G}$ 把作用局部化，就得到 Hecke 局部化 $D(\mathrm{Bun}_G)^{\mathrm{Hecke}}$，它恰好是 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$；投影子定义为 $P:=i^*$〔SCH26 §7 p.35–36〕。$i$ 是 1-étale 且 1-proper（截断意义下），容许 $!$-函子性，$i^*$ 还有截面 $i_!$〔SCH26 命题 5.8 p.31〕。注 7.1 提醒不要把它想成开或闭浸入：$P$ 不是包含 $i_!$ 任一侧的伴随，应当把 $i$ 想成「局部闭，甚至更怪」〔SCH26 注 7.1 p.36〕。

投影子带来两个副产品。第一，自对偶性下降：$D(\mathrm{Bun}_G)$ 的自对偶数据经 $P$ 作用后给 $D_{\mathrm{Nilp}}$ 一个自对偶结构；包含 $D_{\mathrm{Nilp}}\subset D(\mathrm{Bun}_G)$ 保紧对象，结合 AGKRRV 2020b §4 得 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)=\mathrm{Ind}\,D(\mathrm{Bun}_G)^{\mathrm{prim}}$（Kuppel 2024）〔SCH26 §7 p.37〕。第二，「神奇自对偶」被解释了：prim 对象取伴随会得到一个反自等价，这正是自对偶的来源。第三，造 Hecke 特征层的通用配方：对一个 $\hat G$-局部系统 $\varphi$，用 $D_{\mathrm{qc}}(\mathrm{LocSys})$ 中的 $i_!$（摩天楼层）作用并投影到 $\varphi$ 的 Hecke 特征空间；作者提醒「并不清楚这样能否得到非零对象」〔SCH26 §7 p.37–38〕——这个提醒很重要，它说明投影子给的是「框架」，非零性要靠 §9 的 Whittaker 层来保证。

然后是迹。对称幺半范畴里对偶对象 $V$ 的自同态 $f$ 的迹是 $\mathbf{1}\to V\otimes V^*\xrightarrow{f\otimes\mathrm{id}}V\otimes V^*\to\mathbf{1}$；对可对偶可表现范畴 $\mathcal{C}$ 与自函子 $F$，范畴迹 $\mathrm{tr}(F\mid\mathcal{C})\in\mathrm{End}_{\mathrm{PrL}_e}(\mathbf{1})=D(e)$，紧生成蕴含可对偶（Efimov 2025 把 K-理论推广到这里）〔SCH26 §8 p.38〕。例 8.1 是最具体的计算：$\mathcal{C}=D(A)$ 时，迹由循环 Bar 复形 $[\cdots\to A\otimes A\otimes A\to A\otimes A\to A]$ 计算，微分是 $a\otimes b\mapsto ab-ba$、$a\otimes b\otimes c\mapsto ab\otimes c-a\otimes bc+ca\otimes b$；$F=\mathrm{id}$ 时这就是 Hochschild 同调。紧对象 $X$ 带上 $\alpha:X\to F(X)$ 给出迹里的一个类 $[X,\alpha]$，在几何情形它被送到 $x\mapsto\mathrm{tr}(\mathrm{Frob}_x\mid F_x)$〔SCH26 例 8.1 p.38〕。

{{card:glc/concept/categorical-trace}}

定理 8.2 就是这套机器的产出：$\mathrm{tr}(\mathrm{Frob}\mid D_{\mathrm{Nilp}}(\mathrm{Bun}_G))\cong\mathcal{A}_c(\mathrm{Bun}_G(\mathbb{F}_q))$〔SCH26 定理 8.2 p.39〕。证明分两半。容易的一半：$\mathrm{tr}(\mathrm{Frob}\mid D(\mathrm{Bun}_G))=\mathcal{A}_c(\mathrm{Bun}_G(\mathbb{F}_q))$，用自对偶数据与不动点 $\mathrm{Bun}_G^{\mathrm{Frob}=\mathrm{id}}=\mathrm{Bun}_G(\mathbb{F}_q)$ 即可。难的一半：由 prim 刻画，$D_{\mathrm{Nilp}}\to D(\mathrm{Bun}_G)$ 在 $\mathcal{K}_D$ 中有右伴随，于是诱导迹映射，要证它是同构；这用到 shtuka 上同调——需证 $\mathrm{tr}(\mathrm{Frob}\circ H_V\mid D(\mathrm{Bun}_G\times X^I))\in\mathrm{Ind}\,\mathrm{Lisse}(X)^{\otimes I}$，其中 $H_V$ 来自 Hecke 对应，它与 Frobenius 图像取纤维积恰好是 shtuka 空间（带 $I$ 条极点的 Frobenius 同构），而 Xue 2025 证明 shtuka 紧支撑上同调是 $X^I$ 上的 ind-lisse 层〔据 SCH26 定理 8.2 p.39 的证明提示转述〕。

{{card:glc/concept/frobenius-twisted-trace}}

为什么这一步不可省，一句话：定理 2.12 是范畴等价，定理 1.7 是向量空间同构；没有定理 8.2，「几何 Langlands 推出函数域 Langlands」这句话是空的。注 8.3 补充了另一半账：谱侧的 Frobenius 迹另有算法，用 Gaitsgory–Rozenblyum 2017 的 IndCoh 机器，比自守侧直接得多〔SCH26 注 8.3 p.40〕。

还有一个容易被跳过的点：投影子 $P$ 不是伴随，这不是缺陷而是信息。若 $i$ 是开或闭浸入，$i^*$ 会自动有左右伴随，$D_{\mathrm{Nilp}}$ 就会是 $D(\mathrm{Bun}_G)$ 的「直和项」；但实际情形更像局部闭，$P$ 只保余极限、不保极限，于是 $D_{\mathrm{Nilp}}$ 的补集不是另一个子范畴，而是必须以 $\mathrm{IndCoh}$ 的方式「重整化」进来。这正是 §2 里「等价不是 $\mathrm{QCoh}$ 而是 $\mathrm{IndCoh}_{\mathrm{Nilp}}$」在证明内部的回声：两边都必须做重整化，只不过一边在谱侧、一边在自守侧。

### 3.6 Whittaker 层与 Langlands 函子

结论先行：Whittaker 层是把「归一化」从一个约定变成定理的关键对象；几何 Casselman–Shalika 定理说 Whittaker 侧就是 $\mathrm{Rep}(\hat G)$ 侧，Langlands 函子因此在紧对象上被唯一钉死。

构造可以写得相当具体。取 $\Theta$ 为 $\Omega_X$ 的平方根，用 $2\rho(\Theta)$ 扭 Borel 得 $B^{\Theta}$ 与单幂根 $U^{\Theta}$；各单根投影 $U^{\Theta}\to\Omega_X$ 求和得 $\psi:U^{\Theta}\to\Omega_X$，过分类空间并用 Serre 对偶 $H^1(X,\Omega_X)=k$ 得 $\psi:\mathrm{Bun}_{U^{\Theta}}\to\mathbb{A}^1$。取 $\mathbb{A}^1$ 上的指数局部系统 $\exp$（D-模里是方程 $\partial_t f=f$ 的解；étale 里是 Artin–Schreier 层），Whittaker 层定义为 $\mathcal{W}_\psi=p_!\psi^*\exp\in D(\mathrm{Bun}_G)$〔SCH26 §9 p.41〕。注 9.1 说它不依赖 $\psi$ 的系数与 $\exp$ 的选取〔SCH26 注 9.1 p.41〕。Betti 情形没有指数局部系统，需添入野 Betti 层（Scholze 2025）或指数动机（Fresán–Jossen 2025）——这是「三版本等价」要付的代价之一。为什么 Betti 要付这个代价：$\mathbb{A}^1$ 上没有非平凡的有限秩局部系统，指数映射在 Betti 世界里根本不存在；D-模与 étale 情形则有 $\exp$（后者是 Artin–Schreier 层）。这正是第 I 篇要证四版本等价的技术原因之一——每个版本都有自己缺的东西，而缺口不能互相替代。

一个真正算得出来的例子：$G=\mathrm{SL}_2$ 时，$\mathrm{Bun}_{U^{\Theta}}$ 分类扩张 $0\to\Theta\to E\to\Theta^{-1}\to0$，扩张类落在 $H^1(X,\Theta^2)=k$；$g\ge2$ 时 $\Theta$ 丰沛，滤过被迫是 Harder–Narasimhan 滤过，于是 $p:\mathrm{Bun}_{U^{\Theta}}\to\mathrm{Bun}_G$ 经 $\mathrm{Bun}_{U^{\Theta}}/T\to\mathrm{Bun}_G$ 分解，第二段是局部闭浸入〔SCH26 §9 p.41–42〕。这就是「$g\ge2$ 时 Whittaker 层极其显式」的确切含义，也是 §12 能算出 $\mathrm{End}(\mathcal{W}_i)=k$ 的原因。

{{card:glc/concept/whittaker-conservativity}}

Langlands 函子的构造是「先取右伴随、再提升」。粗函子 $L_G^{\mathrm{coarse}}$ 是谱作用的右伴随〔SCH26 定义 9.2 p.42〕；定理 9.3 断言存在唯一的保余极限提升 $L_G:D_{\mathrm{Nilp}}(\mathrm{Bun}_G)\to\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$，使 $L_G^{\mathrm{coarse}}=\Psi\circ L_G$（$\Psi$ 是遗忘函子），并把紧对象送到最终余连通对象〔SCH26 定理 9.3 p.42〕。为什么唯一：所有函子保余极限，故由紧对象决定；而 $\Psi$ 在紧对象的像上是等价，提升只能有一个〔SCH26 注 9.4 p.42〕。这一步把「等价」从陈述变成「唯一确定的函子」，刚性来自归一化。归一化之所以有这种刚性，是因为 $\mathrm{IndCoh}_{\mathrm{Nilp}}$ 紧生成，而 $D_{\mathrm{Nilp}}$ 的紧对象在 $L_G^{\mathrm{coarse}}$ 下的像「最终余连通」——两者相差的只是无穷连通的误差项，不影响紧对象之间的映射。换句话说，定理 9.3 的证明不需要构造 $L_G$，只需要验证粗函子在紧对象上「落对了位置」；构造的活由 Whittaker 层与几何 Casselman–Shalika 干。这也是为什么第 7 步的标题是「Whittaker 层与 Langlands 函子」：函数的存在性由抽象论证保证，唯一性由归一化钉死，而可计算性由 Whittaker 层提供。

几何 Casselman–Shalika 是技术核心。定理 9.6 说 $D_{\mathrm{qc}}(*/\hat G)\to D^!(LU^{\Theta}\backslash^{\psi}\mathrm{Gr}^{\Theta}_G)$、$V\mapsto\mathrm{Sat}(V)\star\Delta$ 是范畴等价〔SCH26 定理 9.6 p.44〕；局部上它来自 Iwasawa 分解 $LG=LB\cdot L^+G$ 给出的分层，只有支配的 $\mu$ 的层片承载 $\psi$-等变层，而 $\mu=0$ 给出基对象 $\Delta$〔据 SCH26 §9 p.43–44 转述〕。推论 9.7 把它整体化：$\mathrm{Whit}(G):=\mathrm{colim}_I D^!(LU^{\Theta}\backslash^{\psi}\mathrm{Gr}^{\Theta}_{G,X^I})$，则 $D_{\mathrm{qc}}(*/\hat G)_{\mathrm{Ran}}$ 作用其上且 $\Delta$ 给出等价 $\mathrm{Whit}(G)\cong D_{\mathrm{qc}}(*/\hat G)_{\mathrm{Ran}}$；Poincaré 函子 ${\mathrm{Poinc}}_!:\mathrm{Whit}(G)\to D(\mathrm{Bun}_G)$ 是 $D_{\mathrm{qc}}(*/\hat G)_{\mathrm{Ran}}$-线性的，等于 $A\mapsto A\star\mathcal{W}_\psi$〔SCH26 推论 9.7 p.45〕。

{{card:glc/concept/whittaker-equivalence}}

这一步的意义可以用 CL23 的说法概括：几何 Casselman–Shalika 等价对齐了 Whittaker 与 $\mathrm{Rep}(\hat G)$，而 FLE 对齐了 Kac–Moody 与 opers——两个「巧合」构成证明的两条腿〔CL23 §16 p.76–83〕。BZ26 的比喻更形象：$\delta_0$ 的 Fourier 变换是常数函数 $1$；非阿贝尔情形里「白光」由 Whittaker 周期扮演，而归一化就是把 $\mathcal{W}$ 送到 $\mathcal{O}_{\mathrm{LocSys}}$〔BZ26 §5.4 p.23–24〕。保守性（Færgeman–Raskin 2025）也在这里登场：Whittaker 系数函子在温和部分上保守，即系数全为零则对象为零〔SCH26 §12 p.52；CL23 定理 16.7.1 p.81〕。它是 §12 的引擎，本节先记下，第 3.9 节再用。

### 3.7 Eisenstein 与第二伴随

结论先行：Eisenstein 级数是「从真 Levi 造 $G$ 上对象」的唯一函子性构造，第二伴随定理说它的常数项对偶恰好是右伴随；这把秩归纳从一句口号变成可用的归纳假设，也第二次解释了为什么必须用 $\mathrm{IndCoh}_{\mathrm{Nilp}}$。

经典对照值得先摆出来。上半平面上的 Eisenstein 级数有两种写法：$\sum_{\gamma\in\mathrm{SL}_2(\mathbb{Z})/B(\mathbb{Z})}\mathrm{Im}(\gamma\tau)^s$，或从 $T(\mathbb{Z})\backslash T(\mathbb{R})/\{\pm1\}\cong\mathbb{R}_{>0}$ 上的函数 $y\mapsto|y|^s$ 拉到 Borel 对应再沿纤维求和。叠论版本把「沿纤维求和」写成 $!$-前推：$\mathrm{Eis}_!=q_!p^*$，常数项 $\mathrm{CT}_!=p_!q^*$，其中 $p:\mathrm{Bun}_B\to\mathrm{Bun}_G$、$q:\mathrm{Bun}_B\to\mathrm{Bun}_T$；一般 Levi $M$ 同理〔SCH26 §10 p.46〕。两个函子互为伴随并不是形式废话：它的单位与余单位要用 Bruhat 胞与 Vinberg 幺半群显式构造。

定理 10.1 是这一步的主定理：$\mathrm{CT}^{P^-}_!$ 是 $\mathrm{Eis}^P_!$ 的右伴随，而且这条伴随关系在核的 $(\infty,2)$-范畴层面就成立〔SCH26 定理 10.1 p.47〕，来源是 Drinfeld–Gaitsgory 2016。单位来自核映射 $\Delta_{\mathrm{Bun}_M,!}\mathbf{1}\to f_!\mathbf{1}$，其中 $f:\mathrm{Bun}_P\times_{\mathrm{Bun}_G}\mathrm{Bun}_{P^-}\to\mathrm{Bun}_M\times\mathrm{Bun}_M$；它又来自开 Bruhat 胞 $*/M\hookrightarrow*/P\times_{*/G}*/P^-$ 诱导的开嵌入 $j:\mathrm{Bun}_M\to\mathrm{Bun}_P\times_{\mathrm{Bun}_G}\mathrm{Bun}_{P^-}$，把 $f_!$ 作用于 $j_!\mathbf{1}\to\mathbf{1}$。余单位则用 $\mathbb{A}^1/\mathbb{G}_m$ 上的一族 $\tilde G$（一般纤维 $G$、特殊纤维 $P\times_MP^-$，也来自 Vinberg 幺半群）作双曲局部化〔据 SCH26 §10 p.46–47 转述〕。

与 Hecke 作用的相容性是第 III 篇的内容。自守侧 Eisenstein 与谱侧 Eisenstein 在 Langlands 函子下差一个扭才交换，而第 III 篇的主要定理说，取右伴随后的图表确实交换；证明用 Whittaker 范畴对谱作用的描述，加几何 Casselman–Shalika 与常数项相容，最后归结到 Kac–Moody 局部化〔SCH26 §10 p.48；CL23 §16 p.77–80〕。CL23 把这条写成方形 (16.1) 与常数项方形 (16.2)，并指出 CT 侧要用 Kac–Moody–Whittaker 对偶〔CL23 §16 p.79〕。CL23 把这个机制写得更细：引理 16.3.1 造出一个幂零核 $H_1\to H_2$ 及其 Ran 版本 $\mathrm{Ran}_{x,c}$ 与对合 $\mathrm{inv}^+$，用它们把 Eisenstein 与常数项的复合化成半无限范畴 $\mathrm{SI}_{P^-}\simeq\mathrm{QCoh}^!(\cdots)$ 上的恒等（即 (16.4) 式）〔CL23 §16 p.79〕；常数项一侧则用 Kac–Moody–Whittaker 对偶：$\mathrm{KL}_{G,\mathrm{crit}}\simeq\mathrm{IndCoh}(\mathrm{Op}^{\mathrm{unr}}_{\hat G})$、$\mathrm{KL}_{M,\mathrm{crit}}\simeq\mathrm{IndCoh}(\mathrm{Op}^{\mathrm{unr}}_{\hat M})$，局部函子 $r_P^{\mathrm{KM}}:M\mapsto C^{\infty/2}(\mathfrak{u}((t)),M)$ 的谱对应物由 $\mathrm{SI}_{P^-}^{\mathrm{spec}}$ 的单位对象给出〔CL23 §16 p.78–79〕。

{{card:glc/concept/eisenstein-compatibility}}

{{card:glc/concept/eisenstein-reduction}}

注 10.2 是「为什么需要 $\mathrm{IndCoh}_{\mathrm{Nilp}}$」在证明层面的第二个答案：$\mathrm{Eis}^P_!$ 保紧对象，而 $D_{\mathrm{qc}}$ 上的谱对应物不保（真前推保凝聚复形但不保完美复形）；此时奇异支撑的方向必须沿 $P$ 的单幂根幂零，于是目标范畴只能是 $\mathrm{IndCoh}_{\mathrm{Nilp}}$〔SCH26 注 10.2 p.48〕。§2 讲的是陈述为什么需要它，这里讲的是证明为什么绕不开它——两处理由不同，但指向同一件事。

归纳的用法是这样的：设真 Levi 子群上的 Langlands 等价已成立，则 $L_G$ 在 Eisenstein 生成的子范畴上是等价〔CL23 (16.5) p.80〕；于是整体问题归约到尖点部分。这一句看起来是标准归纳，实际上是整条证明的分水岭：它把「一般 $G$」化成了「尖点 + 真 Levi」，从而把全部困难压进 §12 的一小段。

### 3.8 Kac–Moody 局部化与 opers

结论先行：定理 11.4 把临界水平的 Kac–Moody 表示范畴等同于去心圆盘上 opers 的 $\mathrm{IndCoh}$，并让它与 Langlands 函子交换；这是「从谱数据造自守对象」的唯一一般程序，也就是 Galois $\to$ 自守方向的引擎。

先说 oper 是什么。粗略地说，一个 $\hat G$-oper 是 de Rham $\hat G$-局部系统，连同把底层 $\hat G$-丛约化到 $\hat U^{\Theta}$ 的结构，使得联络在 $\hat T$-丛上有典范形状〔SCH26 §11 p.50〕。$G=\mathrm{SL}_2$ 时它可以写成显式的东西：$E$ 是扩张 $0\to\Theta\to E\to\Theta^{-1}\to0$，联络诱导 $\Theta\to\Theta^{-1}\otimes\Omega^1=\Theta$ 的恒等映射；局部取 $E=\Theta^{-1}\oplus\Theta$ 的平凡化，联络形如 $\partial_t+\begin{pmatrix}0&1\\ q(t)&0\end{pmatrix}$，$q$ 是一个二次微分（这是把 Beilinson–Drinfeld 的标准局部形式按上述 $\Theta$-扭写出来的计算，不是 SCH26 的原文）。于是「opers」不是抽象概念，而是「带循环向量的联络」——$q$ 就是那个循环向量。

定义 11.1 把 oper 搬到形式圆盘上：$\mathrm{Op}^{\mathrm{monfree}}_{\hat G}$ 由形式圆盘 $\mathrm{Spec}(k[[t]])$ 上带平坦联络的 $\hat G$-丛与去心圆盘 $\mathrm{Spec}(k((t)))$ 上的 oper 结构组成〔SCH26 定义 11.1 p.50〕。形式圆盘上带平坦联络的 $\hat G$-丛全都平凡，由中心点处一个 $\hat G$-挠子给出；但这个叠在 Ind/Pro 意义下极度无限型，谱侧范畴必须取 $\mathrm{IndCoh}^*$，其正确 IndCoh 定义本身不平凡。自守侧的对偶物是临界层 Kac–Moody 表示 $\mathrm{KL}(G)$；有限维类比对 $*/\hat G$ 上的 $\mathrm{QCoh}$，Kac–Moody 用 $*/(LG)^{\wedge}$，而球向量（$L^+G$-不变量）给出 $D_{\mathrm{qc}}(*/(L^+G\subset LG)^{\wedge})$〔SCH26 注 11.2 p.50〕。

{{card:bzg/concept/kac-moody-opers}}

定理 11.4 是五部曲里第 II 篇的落点：$\mathrm{KL}(G)_{\mathrm{crit}}\xrightarrow{\ \mathrm{FLE}_G\ }\mathrm{IndCoh}^*(\mathrm{Op}^{\mathrm{monfree}}_{\hat G})_{\mathrm{Ran}}$ 是等价，且与 $L_G$、$\mathrm{Loc}_G$、$\mathrm{Poinc}^{\mathrm{spec}}$ 构成交换图〔SCH26 定理 11.4 p.51〕。它的来源是 ABCCFGLRR 2024 的定理 0.1.2（该编号见 SCH26 定理 11.4 的归属说明），建立在 Feigin–Frenkel 1992 与 Beilinson–Drinfeld 1996 之上；CL23 的定理 15.2.1 是它的非 Ran 版本〔CL23 定理 15.2.1 p.73〕。注 11.3 给出这条等价的正确读法：几何局部 Langlands 应当是 $(\infty,2)$-等价，把 $*/(LG)_{\mathrm{dR}}$ 上的范畴层与去心圆盘上 $\hat G$-局部系统叠上的 $\mathrm{IndCoh}_{\mathrm{Nilp}}$ 版拟凝聚范畴层对应，表示对应局部 opers 叠上的层范畴，取球向量对应「无单值 opers」〔SCH26 注 11.3 p.50〕。

{{card:glc/concept/factorization-fle}}

用法由注 11.5 给出：给一个带 oper 结构的 $\hat G$-局部系统，在右下角造出对象，用 FLE 搬回自守侧，再用 $\mathrm{Loc}_G$ 落到 $\mathrm{Bun}_G$ 上，得到的 D-模正是该局部系统的 Hecke 特征层〔SCH26 注 11.5 p.51〕。这就是「构造整体自守对象的程序」——一句话概括第 9 步的全部作用。

为什么不可替代，BZ26 说得很清楚：这个操作涉及不能积分到群的表示（例如 $\mathfrak{g}$ 作用在 $U\mathfrak{g}$ 上），因此只在 D-模设定存在，拓扑世界没有对应物；物理上它依赖复结构，是共形场论而非拓扑场论〔BZ26 §5.5 p.25〕。这句话对全节都有约束力：它也解释了为什么 §4 的物理图像可以解释「为什么该有这个对应」，却不能替代这里任何一步——物理侧没有 Kac–Moody 局部化这种东西。顺带一提 Feigin–Frenkel：临界水平 Kac–Moody 代数的中心同构于 opers 上的函数，这就是「表示论参数 = Langlands 参数」的来源。再补一句 Drinfeld–Sokolov 约化，因为它是 FLE 证明里的具体计算：$\Psi(M)=C^{\infty/2}(\mathfrak{n}((t)),M\otimes k_\chi)$ 把临界表示送到 $\mathrm{IndCoh}(\mathrm{Op}^{\mathrm{unr}}_{\hat G})$，对 Frenkel–Gaitsgory 的阿贝尔 t-结构它是 t-正合的，并与球面几何 Satake 相容；Whittaker 版则给出 $\hat{\mathfrak{g}}_{\mathrm{crit}}$-$\mathrm{Mod}^{\mathrm{Whit}}\simeq\mathrm{IndCoh}(\mathrm{Op}_{\hat G}(D^\times))$〔CL23 定理 15.2.1 p.73〕。另有一个常被引用的数值检查：把水平写成 $\kappa=\kappa_{G,\mathrm{crit}}+c\,\kappa_{\mathrm{Kil},G}$，则对偶水平是 $\check\kappa=\kappa_{\hat G,\mathrm{crit}}+c^{-1}\kappa_{\mathrm{Kil},\hat G}$，$c\to0$ 的边界值正是临界 FLE 的参数〔CL23 §15.4 p.74〕。这条公式说明「临界」不是人为选点，而是对偶下的不动边界。

### 3.9 尖点收口与重数一定理

结论先行：到 §12 时，Eisenstein 方向与 Kac–Moody 方向都已与谱侧相容，唯一剩下的问题是尖点部分；它被归约成「某个完美复形 $A_{\hat G}$ 是不是结构层」的刚性计算，再由 Færgeman–Raskin 的保守性与 BKS 的连通性解决。

设定先写清楚。尖点函子是 $\mathbb{L}^{\mathrm{cusp}}_G:D(\mathrm{Bun}_G)\otimes_{D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})}D_{\mathrm{qc}}(\mathrm{LocSys}^{\mathrm{irred}}_{\hat G})\to D_{\mathrm{qc}}(\mathrm{LocSys}^{\mathrm{irred}}_{\hat G})$，即把自守侧张量到不可约局部系统的开子空间上〔SCH26 §12 p.52〕。Eisenstein 部分已由第 III、IV 篇处理，剩下的是常数项函子的核——这正是「尖点」的函子化定义。

收口是一条四步链。第一步：证 $\mathbb{L}^{\mathrm{cusp}}_G$ 有左伴随 $(\mathbb{L}^{\mathrm{cusp}}_G)^L$ 与右伴随 $(\mathbb{L}^{\mathrm{cusp}}_G)^R$ 且两者同构。源与靶都自对偶，故对偶函子反向；只要证它「差同一扭」既是左也是右伴随——与 Whittaker 系数相容给出右伴随，与 Kac–Moody 局部化相容给出左伴随〔SCH26 §12 p.52；CL23 定理 16.8.1 p.81〕。第二步：只需证 $\mathbb{L}^{\mathrm{cusp}}_G\circ(\mathbb{L}^{\mathrm{cusp}}_G)^R\cong\mathrm{id}$。由 $D_{\mathrm{qc}}(\mathrm{LocSys}^{\mathrm{irred}})$-线性且有左伴随，这个复合由与某完美复形 $A_{\hat G}$ 张量给出；问题化成 $A_{\hat G}\cong\mathcal{O}$。第三步：由与 Kac–Moody 局部化的联系，$A_{\hat G}$ 由 oper 结构空间的同调给出；已证 $A_{\hat G}$ 连通、$H^0$ 以一般 oper 结构空间的连通分支自由生成；左右伴随相同给出 $A_{\hat G}$ 自对偶，连通性把它压成 $0$ 次向量丛，带联络则压成 $\mathrm{LocSys}^{\mathrm{irred}}_{\hat G}$ 上的局部系统〔SCH26 §12 p.52–53〕。第四步：BKS 2022 断言经典群的一般 oper 结构空间非空连通，于是覆盖平凡、$A_{\hat G}\cong\mathcal{O}^{\oplus n}$；数值秩 $n=1$ 由 $\Gamma(\mathrm{LocSys}_{\hat G},\mathcal{O})=k$、$\Gamma(\mathrm{LocSys}_{\hat G},A_G)\cong\mathrm{End}(\mathcal{W}_i)$ 与 $\mathrm{End}(\mathcal{W}_i)=k$ 得到〔CL23 §16 p.82–83；注 16.9.2 p.82〕。

{{card:glc/concept/double-adjunction}}

{{card:glc/concept/cuspidal-conservativity}}

核心输入是 Færgeman–Raskin 2025 的保守性（「尖点形式自动缓增」）。它的证明大意是：Whittaker 系数等于 $T^*\mathrm{Bun}_G$ 在正则幂零轨道处的微茎（精确版见 Nadler–Taylor 2025），而层论微局部性质说缓增层在该处的微茎消失则完全消失；可归约到受限变差部分，即幂零奇异支撑层，于是微茎消失给出更强的支撑约束，与缓增性矛盾〔据 SCH26 §12 p.52 转述〕。这条定理的分量在 SCH26 里被列为三要素之一〔SCH26 注 2.13 p.19〕：没有它，尖点函子的保守性没有着落，「重数一」也就无从谈起。

{{card:glc/concept/km-whittaker-duality}}

注 12.1 是本节最值得记住的技术判断：de Rham 情形 $\mathrm{LocSys}$ 只有极少的整体截面，于是把「处处重数一」化为「整体截面层重数一」；只有后者适合在自守侧计算〔SCH26 注 12.1 p.53〕。与算术 Langlands 的对照也在这里：算术中尖点形式及其 $L$-参数构成离散谱，几何中即便不可约 $\hat G$-局部系统的轨迹也连通、构成连续族，正是这种「连续谱」结构使插值论证可行〔SCH26 注 2.13 p.19〕。

数值秩那一步有一个值得点名的「巧合」：几何 Casselman–Shalika 等价对齐了 Whittaker 与 $\mathrm{Rep}(\hat G)$，FLE 对齐了 Kac–Moody 与 opers；两条腿在 §12 合并成一次初等计算——在 Drinfeld 紧化的开分层 $\mathring A_{\min}\simeq\mathbb{G}_m^{r(G)}\times BU_i$ 上，$\mathcal{W}_i$ 限制为洁净指数对象 $\chi_{\mathrm{glob}}^! E$，$BU_i$ 只贡献单位对象，于是 $\mathrm{End}(\mathcal{W}_i)=k$ 归约成 $\mathbb{G}_m^{r(G)}$ 上的初等计算〔CL23 §16 p.82–83〕。还有一类情形必须点明：上面的论证一般在 $g\ge2$ 且排除 $g=2,G=A_1$ 的范围内进行，例外情形与「其余尖点部分」可以手工处理；中心不连通时结论本质相同，只需在 $A_{\hat G}$ 上加一个额外的扭〔据 SCH26 §12 p.53 转述〕。换句话说，尖点收口不是一条对所有 $G$ 一视同仁的论证，而是「一般情形用连通性、例外情形用手算」的两段式；它被放在最后，是因为前面所有部件必须先到位，手算才有对象可算。

至此特征 $0$ 的定理 2.11 完成；特征 $p$ 的定理 2.12 再由把曲线提升到 $W(k)$ 上的退化论证得到〔SCH26 定理 2.11–2.12 p.18〕。

### 3.10 旧 Laumon–FGV 路线与证明边界矩阵

结论先行：2024 年路线与 1987–2001 年路线不是同一条路的不同技术版本，而是目标不同——旧路线逐个局部系统造特征层，新路线整体证范畴等价；因此新路线能处理旧路线结构上够不到的参数，而旧路线的工具（opers、Whittaker 周期）被吸收为三根支柱中的两根。

旧路线的成绩单要先摆正。Drinfeld 1983 构造了 $\mathrm{Bun}_G$ 上的 $\ell$-进层，再经层–函数字典取迹，这是几何 Langlands 的起点〔SCH26 §1 p.9–10〕。Laumon 1987 处理了函数域版，并且已经预见「必须取带幂零奇异支撑的层」〔SCH26 §2 p.12〕。Frenkel–Gaitsgory–Vilonen 2001 对 $\mathrm{GL}(n)$ 构造了 Hecke 特征层〔BZ26 p.2〕。Beilinson–Drinfeld 1996 用 Kac–Moody 局部化从 opers 写出显式 D-模，并证明它们是特征层、特征值为对应 oper〔BZ26 §5.5 p.25；SCH26 §2 p.19〕。值得强调的是 Beilinson–Drinfeld 的贡献不是「又造了一批特征层」，而是给出了一个从 opers 到 D-模的函子式配方（Whittaker 化加 Kac–Moody 局部化），这正是第 9 步定理 11.4 的前身〔SCH26 注 11.5 p.51；BZ26 §5.5 p.25〕。旧路线缺的不是构造，而是「生成的完备性」：它没有说明这样造出的对象是否张成整个范畴。

旧路线卡在哪，可以列三条（编者按：以下是对上述文献路线的综合判断，非原文论断）。第一，opers 只是 $\mathrm{LocSys}$ 的半维子簇：任一不可约局部系统只在有限多点外有 oper 结构（$\mathrm{GL}_n$ 是 Deligne 的经典结果，一般情形见 Ari16），而选择空间对经典群可缩（BKS22）——但这些是「造点」，不是「造函子」。第二，逐点构造给不出函子性与归一化，也无法证明「所有对象都被生成」；它只能对参数空间的一个子集交作业。第三，一般 $G$、非不可约参数、正特征与分歧情形没有统一处理，每个情形都要另起炉灶。

新路线的三个差别正好对应三条卡点。目标改成范畴等价，于是必须先选定 $D_{\mathrm{Nilp}}$ 并证明谱作用；生成方式改成「两个构造源生成整个范畴」（Eisenstein 加 Kac–Moody 局部化），而不是逐个参数造；收口改成「保守性 + 双伴随 + 连通性」的刚性论证，不再构造对象。这也是为什么第 3.1 节的依赖表里，II 与 III 的页数占了四分之三：它们补的正是旧路线缺的「函子性」与「生成性」。

把证明的边界排成矩阵，比任何文字都清楚：

| 情形 | 状态 | 结果 / 障碍 | 依据 |
|---|---|---|---|
| 特征 $0$，de Rham | 已证 | $D(\mathrm{Bun}_G)\simeq\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$ | 〔SCH26 定理 2.11 p.18〕 |
| 特征 $0$，Betti / étale | 已证 | 由第 I 篇的四版本等价归到 de Rham | 〔SCH26 定理 2.11 p.18；GLC I 定理 3.5.6〕 |
| 特征 $p$，$p$ 充分大且非挠 | 已证，但带 $\mathrm{LocSys}'$ | 开闭子叠上的等价 | 〔SCH26 定理 2.12 p.18〕 |
| $\mathrm{LocSys}'=\mathrm{LocSys}$ | 未知 | 仅 $G=\mathrm{SL}_n$ 已知 | 〔SCH26 §2 p.18〕 |
| 数域 | 完全开放 | 策略在第一步失效，无 $X_{\overline{\mathbb{F}}_q}$ 的类比 | 〔SCH26 注 1.9 p.10〕 |
| 分歧（ramified） | 开放 | 五部曲与 CL23 都只处理非分歧 | 〔BZ26 §6.0.1 p.26〕 |
| 局部（loop group） | 开放 | 五部曲不含；第 II 篇只把 Kac–Moody 局部化当工具 | 〔CL23 猜想 1.4.1 p.10〕 |
| 量子 | 开放 | 只在 $\kappa$ 公式层面有形式陈述 | 〔CL23 猜想 1.5.1 p.11；CL23 §15.4 p.74〕 |
| Dolbeault | 一般位置已证，整体开放 | 一般位置由 DP12（Donagi–Pantev 2012）处理 | 〔BZ26 §4.1 p.18；§6.0.4 p.27〕 |
| 数域局部 / $p$ 进 | 另立框架 | Fargues–Fontaine 曲线上的解释 | 〔SCH26 注 2.13 p.19〕 |

{{card:glc/concept/hecke-eigensheaf-oper}}

三处「先信一次」的外部输入要分清性质。其一，五部曲整体（定理 2.11 与定理 2.12）本身：对读者而言它是结论级的大定理，本文只能给轮廓，它的证明就是 II–V 那 900 余页。其二，Færgeman–Raskin 2025 的保守性（JAMS 38(4) 919–995）：这是输入级的，§12 的尖点收口直接引用〔SCH26 §12 p.52〕。其三，ABCCFGLRR 2024 的定理 0.1.2（FLE 与 Kac–Moody 局部化）：也是输入级的，第 9 步与第 10 步的构造都从它出发〔SCH26 定理 11.4 p.51〕。

必须强调：这不是条件性证明。三处输入都是已发表或已张贴的定理，它们的证明不在五部曲正文里，但不构成假设。把它们称「先信一次」，只是说综述读者无法在阅读本节时复核它们——这与「假设黎曼猜想」性质完全不同。另一方面，定理 2.12 的语境也常被误读：它只说存在开闭子叠 $\mathrm{LocSys}'$ 使等价成立，并没说 $\mathrm{LocSys}'=\mathrm{LocSys}$；后者的已知情形只有 $\mathrm{SL}_n$〔SCH26 §2 p.18〕。混合特征下 étale 奇异支撑理论的微妙之处，正是 $\mathrm{LocSys}'$ 出现的原因〔SCH26 注 2.13 p.19〕。

读矩阵要横竖两个方向看。横着看，同一行里「特征 $0$」与「特征 $p$」不是并列的两套证明：后者是把曲线提升到 $W(k)$、用一般纤维的结果退化得到的〔SCH26 定理 2.12 p.18〕。竖着看，每一行的障碍性质不同——数域的障碍是「没有几何对象」，分歧的障碍是「局部系统在穿孔处带单值」，局部的障碍是「群是圈群、范畴是表示范畴而非层范畴」，量子的障碍是「水平不再取临界值，对偶群与水平同时变化」。把障碍分类比把结论分类有用，因为前者告诉你下一步该造什么机器。

### 3.11 小结与接口

三句话总结本节。第一，证明是一台范畴机器：选定 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$、对角化 Hecke 作用、用 Eisenstein 与 Kac–Moody 两个构造源生成整个范畴，最后在尖点处用「保守性 + 双伴随 + 连通性」收口。第二，三根支柱各有不可替代的位置：Whittaker 层提供归一化与检测器，Kac–Moody 局部化提供唯一的构造，谱作用与 $D_{\mathrm{Nilp}}$ 提供可计算性；三处外部输入（五部曲整体、Færgeman–Raskin 2025、ABCCFGLRR 2024）性质各异，但都不是假设。第三，证明的形状比任何单个定理编号都稳定：从数域的失效（注 1.9）到尖点的收口（注 12.1），十步地图解释的不是「谁先谁后」，而是「没有这一步，下一步的输入从哪来」。

如果只记一件事，记这个：证明的每一步都在把「几何问题」换成「可计算的函子问题」——奇异支撑换成 Hecke-lisse，谱作用换成右伴随，Eisenstein 换成第二伴随，opers 换成 Kac–Moody 表示，最后的重数一换成一次 $\mathrm{End}(\mathcal{W}_i)$ 的计算。这条「换」的链条就是 §3 的全部内容；至于每一步换得对不对，读者可以按 3.2 的十步逐条回到原文核对。

给下一节的接口只有一句：证明讲完了，物理侧要回答的是另一件事——为什么物理学家在 2006 年就猜到了它。§4 从 Kapustin–Witten 的电磁对偶与 Hitchin 系统的镜像对称出发，说明几何 Langlands 的主定理在物理侧对应哪个陈述；本节已经埋好两处接缝：Kac–Moody 局部化的「只在 D-模存在、依赖复结构」（BZ26 §5.5 p.25）对应物理上的共形场论而非拓扑场论；而 §12 的「连续谱」现象（注 2.13 p.19）对应谱侧非紧、需要广义函数的物理图像。

> **易错点 / 常见误解**
>
> 1. **五部曲不是五个并列的证明。** 它们是一条流水线上的五段，逻辑顺序是 I $\to$ II $\to$ III $\to$ IV $\to$ V；把五篇当五个独立结果并列，会看不出每一步的输入从哪来。〔SCH26 定理 2.11 p.18；BZ26 p.2〕
> 2. **「先信一次」不等于条件性证明。** 外部输入都是已发表/已张贴的定理；称它们为输入，只是说综述读者无法当场复核，而不是说五部曲建立在假设上。〔SCH26 定理 11.4 p.51；§12 p.52〕
> 3. **特征 $p$ 没有完全证完。** 定理 2.12 给的是开闭子叠 $\mathrm{LocSys}'$，等号只对 $\mathrm{SL}_n$ 已知；而且要求 $p$ 充分大且不是 $G$ 的挠素数。〔SCH26 定理 2.12 p.18〕
> 4. **新路线不是「更快地逐点造特征层」。** 它不逐点构造：先证范畴等价，特征层只是谱侧结构层在归一化下的像。逐点构造属于旧路线（Laumon/FGV），结构上够不到一般参数。〔BZ26 §5.5 p.26〕
> 5. **Kac–Moody 局部化不是纯技术工具。** 它是「Galois $\to$ 自守」方向的唯一构造来源，且只在 D-模设定存在；把它当地基的一部分而不是支柱，就无法解释为什么 de Rham 是主战场。〔SCH26 定理 11.4 p.51；BZ26 §5.5 p.25〕
> 6. **$D_{\mathrm{Nilp}}$ 不是「为了技术方便挑的子范畴」。** 主定理对全 $D(\mathrm{Bun}_G)$ 不成立；削减是陈述的一部分，三种刻画（奇异支撑 / Hecke-lisse / prim）是三种语言里同一件事。〔SCH26 定理 3.4 p.21〕
> 7. **定理 8.2 不是定理 2.2 的重复。** 前者是 $D_{\mathrm{Nilp}}$ 上的迹、后者是 $D(\mathrm{Bun}_G)$ 上的迹；正是子范畴那一条让范畴等价能回到函数层面（定理 1.7）。〔SCH26 定理 2.2 p.12；定理 8.2 p.39〕
> 8. **尖点收口不是「再补一个技术引理」。** 它把「处处重数一」化成「整体截面层重数一」，是整条证明里唯一的刚性收尾；Færgeman–Raskin 的保守性是它的全部内容。〔SCH26 §12 p.52–53；注 12.1 p.53〕
> 9. **opers 不是 $\mathrm{LocSys}$ 的全部。** opers 只是半维子簇，一般位置才存在；把「每个局部系统都是 oper」当成前提，会误读 Beilinson–Drinfeld 定理的适用范围。〔BZ26 §5.5 p.26〕
> 10. **不要把 §3 当成「五篇论文摘要」来读。** 十步地图的每一步都是一个被引用的定理加一句用途说明；读它的正确方式是追问「这一步的输出下一步怎么用」，而不是记住结论本身。〔SCH26 §1 p.1–§12 p.53〕
