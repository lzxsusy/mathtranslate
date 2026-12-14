# C-GEO-CASSELMAN-SHALIKA — 几何 Casselman–Shalika 与 Hecke 移动

## 0. 一句话
D-移位 Whittaker 系数等于普通 Whittaker 系数经 $V^D$ 的 Hecke 作用；Hecke 移动定理把不落在 $\mathrm{Nilp}_{\mathrm{irreg}}$ 的奇异支撑移到 Kostant 分支，从而补全重整化 Whittaker 系数在温和子范畴上的保守性证明。

## 1. 概念边界
- 本 thread 讨论的是 **D-移位 Whittaker 系数** $\coeff_D$，不是普通 $\coeff$ 的换记号。$D=0$ 只是特例；一般 $D$ 改变 Whittaker 叠与 Hecke 作用。
- 主公式：$\coeff_D(\cF)\simeq\coeff(V^D\star\cF)$（E1）。这里 $V^D\in\Rep(\check G)_{\mathrm{Ran}}$，$\star$ 是 Hecke/谱作用。
- Hecke 移动定理（E2）是存在性命题：若 $\SS(\cF)\not\subset\mathrm{Nilp}_{\mathrm{irreg}}$，则存在 $D$ 使 $\mathrm{Nilp}_{\mathrm{Kos}}$ 出现在 $\SS(V^D\star\cF)$ 中。它不是“任意 $D$ 都行”。
- 保守性定理的陈述在 E6；E3 是它的证明（$\Shv_{\mathrm{Nilp}}$ 情形，de Rham 由 E3 末句的比较方块同证），证明用 E1 + E2 + E4 + E8。

## 2. 主定理与 D-移位
E1 定义 $D=\sum_i\check\lambda_i x_i$、$V^D$、$D$-移位 Whittaker 叠 $\Bun_N^{\Omega,D}$，并断言
$$\coeff_D(\cF)\simeq\coeff(V^D\star\cF).$$
若 $\mathrm{Nilp}_{\mathrm{Kos}}$ 作为 $\SS(V^D\star\cF)$ 的分支出现，则 $\coeff_D(\cF)\ne0$。这一步的非消失来自 E4 的微局部指标定理。

## 3. Hecke 移动
E2 的前提是 $\SS(\cF)\not\subset\mathrm{Nilp}_{\mathrm{irreg}}$；源文陈述的是充分条件，未论证必要性。结论是“存在 $D$”，不是“对一切 $D$”。证明走仿射 Springer 纤维的局部计算 + 全局铺展；本 thread 不重写证明。

## 4. 保守性证明
E3 的链条：
1. $\cF$ 温和，$\Coeff^{\mathrm{ren}}_{\mathrm{restr}}(\cF)=0$；
2. Hecke 相容性 $\Rightarrow$ 所有 $\coeff_D(\cF)=0$；
3. 若 $\SS(\cF)\not\subset\mathrm{Nilp}_{\mathrm{irreg}}$，E2 给出 $D$ 使 Kostant 分支出现，E1/T03 得 $\coeff_D\ne0$，矛盾；
4. 故 $\SS(\cF)\subset\mathrm{Nilp}_{\mathrm{irreg}}$，E8 得 $\cF$ 反温和；
5. 温和与反温和小交为零，故 $\cF=0$。

de Rham 情形由 E3 末句的“比较方块”同一论证给出；§4 只展开 $\Shv_{\mathrm{Nilp}}$ 情形。

## 5. $\Coeff^{\mathrm{ren}}$ 与标量 $\coeff$ 的区别
E5：$\Coeff^{\mathrm{ren}}$ 由余作用 $\coact$ 后接 $\mathrm{Id}\otimes\coeff$ 定义；$\Gamma(\Coeff^{\mathrm{ren}}(\cF))\simeq\coeff(\cF)$ 只是恢复性质，不是定义。$\LocSys$ 一般非仿射，$\Gamma$ 不能刻画整个谱值对象。

## 6. 非分歧判据
E7：$\cC$ 温和当且仅当从球面不变量 $\cC^{G(\cO)}$ 到 Whittaker 不变量的函子在相关生成子范畴上保守；导出 Satake 给出伴随/重构，几何 Casselman–Shalika 把球面到 Whittaker 的比较识别为 $\Sph_{G,x}\to\Rep(\check G)$ 的过渡。该判据来源 [Gai18]，是 §13.2 的局部判据；它与 E3 所证的保守性定理（陈述在 E6）不同层次、互不推导，不是 E3 的应用。

## 7. 常见误读
1. **“$\coeff_D$ 就是 $\coeff$”**：错；$D$-移位改变 Whittaker 叠，$D=0$ 只是特例。
2. **“取 $D$ 足够大就自动非零”**：错；E2 是存在性移动，且前提是 SS 不落入 $\mathrm{Nilp}_{\mathrm{irreg}}$。
3. **“反温和就是零”**：错；E8 是子范畴相等，反温和与温和只交于零。
4. **“$\Gamma$ 恢复 $\coeff$ 就定义了 $\Coeff^{\mathrm{ren}}$”**：错；E5 的 note 明确否定。
5. **“E7 的局部判据证明了 E3 的保守性定理（陈述在 E6）”或反向“E3 推出 E7”**：都错；E7 是局部非分歧判据，E3 是保守性定理的证明（陈述在 E6），两者不同层次、互不推导。

## 8. 证据表
| 证据 | 源 | 页 | 关系 | 作用 |
|---|---|---|---|---|
| E1 | `ch13.tex:121-126` | [67] | definition | 定义有效除子 D、V^D、D-移位 Whittaker 叠与 coeff_D，并陈述几何 Casselman–Shalika 公式及其非消失推论。 |
| E2 | `ch13.tex:128-132` | [67] | mechanism | Hecke 移动定理：若 SS(F) 不落在 Nilp_irreg 内，则存在 D 使 Kostant 分支出现在 SS(V^D ⋆ F) 中。 |
| E3 | `ch13.tex:134-139` | [67] | mechanism | 用 Hecke 移动定理与温和/反温和小交为零，证明重整化 Whittaker 系数在温和子范畴上的保守性。 |
| E4 | `ch13.tex:106-118` | [66, 67] | mechanism | Kostant 分支与 Færgeman–Raskin 微局部指标定理；Kostant 分支出现则 coeff 非零，是 E1 非消失判据的局部输入。 |
| E5 | `ch13.tex:21-38` | [64] | definition | 定义标量 coeff 与谱值 Coeff^ren（余作用公式）；Gamma 取截面恢复标量系数，但该恢复性质不刻画谱值对象。 |
| E6 | `ch13.tex:11-18` | [64] | definition | 本章目标：Coeff^ren 在 de Rham/Betti 受限的温和子范畴上保守；系数为零则对象为零。 |
| E7 | `ch13.tex:61-69` | [65] | boundary | 非分歧情形的局部判据：C 温和 iff 球面不变量到 Whittaker 不变量的函子在相关生成子范畴上保守；来源 [Gai18]，左右温和局部相同是预期。该判据与 E3 所证的保守性定理（陈述在 E6）不同层次、互不推导，不是 E3 的应用。 |
| E8 | `ch13.tex:96-104` | [66] | boundary | 微局部定理：Shv_{Nilp_irreg}(Bun_G)=Shv_{Nilp}(Bun_G)^{anti-temp}（子范畴相等）；‘温和与反温和小交为零’见 E3 证明 ch13.tex:138 与译注 ch13.tex:101，不是本条定理的单独内容。 |

## 9. 任务
| 任务 | 类型 | 证据 | 要求 |
|---|---|---|---|
| T01 | state_theorem | E1,E5 | 写出 $D=\sum_i\check\lambda_i x_i$、$V^D$、$\coeff_D$ 的定义，并陈述几何 Casselman–Shalika 公式 $\coeff_D(\cF)\simeq\coeff(V^D\star\cF)$。 |
| T02 | explain_mechanism | E1,E5 | 说明为什么 $\coeff_D$ 不能简单写成 $\coeff(\cF)$ 或 $\coeff(V^D)\cdot\coeff(\cF)$；$D$-移位改变了什么？ |
| T03 | proof_completion | E1,E4 | 证明 E1 的非消失推论：若 $\mathrm{Nilp}_{\mathrm{Kos}}$ 作为 $\SS(V^D\star\cF)$ 的分支出现，则 $\coeff_D(\cF)\ne0$。 |
| T04 | state_theorem | E2 | 精确陈述 Hecke 移动定理，并区分它与“对任意 $D$ 都有 $\mathrm{Nilp}_{\mathrm{Kos}}\subset\SS(V^D\star\cF)$”。 |
| T05 | proof_completion | E1,E2,E3,E4,E8 | 用 E1/E2/E4 与 E8 补全 E3 的保守性证明：设 $\cF$ 温和且 $\Coeff^{\mathrm{ren}}_{\mathrm{restr}}(\cF)=0$，证明 $\cF=0$。 |
| T06 | boundary | E8,E3 | 解释 $\mathrm{Nilp}_{\mathrm{irreg}}$、反温和与温和三者的关系；为什么“支撑落在 $\mathrm{Nilp}_{\mathrm{irreg}}$”不等于“对象为零”？ |
| T07 | explain_mechanism | E5 | 写出 $\Coeff^{\mathrm{ren}}$ 的余作用定义，并解释为什么 $\Gamma(\LocSys,\Coeff^{\mathrm{ren}}(\cF))\simeq\coeff(\cF)$ 不能刻画 $\Coeff^{\mathrm{ren}}(\cF)$。 |
| T08 | cross_source_synthesis | E1,E3,E5,E6 | 把 $\coeff_D$、$\coeff$、$\Coeff^{\mathrm{ren}}$ 三者的关系写成一条链，并指出哪一步是定理、哪一步是定义。 |
| T09 | explain_mechanism | E7,E3 | 在非分歧情形，写出用球面不变量与 Whittaker 不变量判定温和性的判据，并说明它和 E3 所证的保守性定理（陈述在 E6）的关系。 |
| T10 | error_detection | E1,E2,E3,E4 | 下面两种说法错在哪里：(a) “$\coeff_D$ 对任意 $\cF$ 都非零，所以 Whittaker 系数自动保守”；(b) “只要取 $D$ 足够大，就能让任意 $\cF$ 的 $\coeff_D$ 非零”。 |

## 10. 质量与缺口
- 源文：`ch13.tex:11-139`；8 条证据逐行 quote；未做 PDF 逐页人工核。
- 公式：KaTeX 0 错（119 formulas）；`pdf_checked=false`、`human_reviewed=false`。
- 待 B0/B2：重点检查 E1 公式的 $D$-移位方向、E2 的存在性/前提、E3 的“所有 D-系数为零”步骤、E5 的余作用是否被误写成 $\Gamma$ 定义。
- 发布前必须：B2≥28/30、0 hard failure；KaTeX 0 error；card 155 与 thread 索引同步。

## 11. 源文摘录（逐字）
### E1 `121-126`
```tex
\section{其他 Whittaker 系数与 Hecke 平移}\label{sec:13.6}\index{Hecke 移动定理|hyperpage}
令 $D=\sum_i\check\lambda_i x_i$ 为 $X$ 上取值于 $\check\Lambda^+$ 的有效除子。它对应一个对象 $V^D\in\Rep(\checkG)_{\mathrm{Ran}}$。在点互异的轨迹上，这是放置在各点 $x_i$ 的表示 $V^{\check\lambda_i}$ 的张量积；在 Ran 空间上，则是相应的因子化延拓。还有相应的 $D$-移位 Whittaker 叠；为避免固定某一种符号约定，此处将它记为 $\Bun_N^{\Omega,D}$，其系数记为 $\operatorname{coeff}_D$。
\begin{theorem*}{几何 Casselman–Shalika 公式}
\[\operatorname{coeff}_D(\cF)\simeq\operatorname{coeff}(V^D\star\cF).\]
\end{theorem*}
因此，若 $\mathrm{Nilp}_{\mathrm{Kos}}$ 作为 $\operatorname{SS}(V^D\star\cF)$ 的分支出现，则 $\operatorname{coeff}_D(\cF)\ne0$。由于 $\operatorname{Coeff}^{\mathrm{ren}}$ 与 Hecke／谱作用相容，这一非消失蕴涵 $\operatorname{Coeff}^{\mathrm{ren}}(\cF)\ne0$。
```

### E2 `128-132`
```tex
剩余的几何输入是\cite{FR25}中的 Hecke 移动定理：
\begin{theorem*}{}
若 $\operatorname{SS}(\cF)\not\subset\mathrm{Nilp}_{\mathrm{irreg}}$，则存在 $D$，使 $\mathrm{Nilp}_{\mathrm{Kos}}$ 作为 $\operatorname{SS}(V^D\star\cF)$ 的分支出现。
\end{theorem*}
该定理通过仿射 Springer 纤维的局部计算，以及一个全局铺展论证证明。非正式地说，Hecke 修改可以将任意一般位置正则的幂零奇异方向移动到 Kostant 分支。
```

### E3 `134-139`
```tex
\begin{proof}

现在设 $\cF\in\Shv_{\mathrm{Nilp}}(\Bun_G)^{\mathrm{temp}}$，并假设相应的重整化系数为零，即在受限理论中假设
\[\operatorname{Coeff}^{\mathrm{ren}}_{\mathrm{restr}}(\cF)=0.\]
Hecke 相容性于是蕴涵每个 $D$-系数都消失。由 Hecke 移动定理，$\operatorname{SS}(\cF)\subset\mathrm{Nilp}_{\mathrm{irreg}}$。因此，$\cF$ 是反温和的。由于温和子范畴与反温和子范畴的交为零，得到 $\cF=0$。这就证明了保守性。通过上面的比较方块，同一论证给出 de Rham 情形的陈述。
\end{proof}
```

### E4 `106-118`
```tex
\section{Kostant 分支与第一个系数}\label{sec:13.5}\index{Kostant 分支|hyperpage}\index{微局部指标定理|hyperpage}\index{特征圈|hyperpage}\index{微茎|hyperpage}
全局 Kostant 截面是 Chevalley 映射的 Kostant 截面 $\mathfrak g^*/\!/G\to\mathfrak g^{*,\mathrm{reg}}$ 的全局对应物，并在取 $G$ 的商后理解。进行通常的全局扭转选择后，它在 Hitchin 底空间零点上的值给出一个特殊的正则幂零轨迹，记作 $\mathfrak f^{\mathrm{glob}}\subset\mathrm{Nilp}$。令 $\mathrm{Nilp}_{\mathrm{Kos}}$ 为包含这个轨迹的唯一不可约分支。在微局部意义下，$\mathrm{Nilp}_{\mathrm{Kos}}$ 是指数 Whittaker 核的对应物，如\cite{NT25}中移位微茎的解释所示：将 Lagrange 图像 $d\psi\subset T^*\Bun_N^\Omega$ 与从 $\Bun_N^\Omega$ 到 $\Bun_G$ 的 Lagrange 对应复合，就得到全局 Kostant 切片。

特征圈计算首先对紧的可构造对象表述；可呈示范畴中的保守性陈述则由连续性与紧生成推出。

对可构造对象 $\cF\in\Shv_{\mathrm{Nilp}}(\Bun_G)$，将其特征圈写为
\[\operatorname{CC}(\cF)=\sum_{Z\subset\mathrm{Nilp}}c_Z(\cF)[Z],\qquad c_Z(\cF)\in\mathbb Z,\]
\srcpage{67}
其中求和遍及 $\mathrm{Nilp}$ 的不可约分支。
\begin{theorem*}{Færgeman–Raskin 微局部指标定理\cite{FR25}}
\[\chi(\operatorname{coeff}(\cF))=(-1)^{\dim\Bun_G}c_{\mathrm{Nilp}_{\mathrm{Kos}}}(\cF).\]
\end{theorem*}
因此，若 $\mathrm{Nilp}_{\mathrm{Kos}}$ 作为 $\operatorname{SS}(\cF)$ 的不可约分支出现（等价地，以非零特征圈重数出现），则 $\operatorname{coeff}(\cF)\ne0$。证明使用正则幂零轨迹的光滑性，以及全局 Kostant 截面沿特殊轨迹 $\mathfrak f^{\mathrm{glob}}$ 与 Hitchin 零纤维相交这一事实。
```

### E5 `21-38`
```tex
\section{普通系数函子与重整化系数函子}\label{sec:13.1}\index{Whittaker 系数!重整化|hyperpage}\index{余作用|hyperpage}
固定 Borel 子群 $B=TN$，以及非退化加性特征标 $\psi:N\to\Ga$。令 $\Bun_N^\Omega$ 为通常的 $\Omega$-扭转 $N$-丛叠，它带有投影 $p:\Bun_N^\Omega\to\Bun_G$ 和 Whittaker 特征标 $\psi:\Bun_N^\Omega\to\mathbb A^1$。忽略标准的上同调归一化，第一个 Whittaker 系数是紧支撑 de Rham 上同调
\begin{definition*}{}
\[\operatorname{coeff}(\cF):=C_{\mathrm{dR},c}(\Bun_N^\Omega,p^!(\cF)\otimes\psi^!(\exp))\in\operatorname{Vect}.\]
\end{definition*}
等价地，它是将 $\cF$ 拉回到 Whittaker 叠后，以指数层扭转，再 $!$-推前到一点。移位的选择与 Verdier 对偶和下文的微局部指标公式相容。

谱作用给出
\[\QCoh(\LocSys_{\checkG})\otimes\DMod(\Bun_G)\longrightarrow\DMod(\Bun_G).\]
通过对偶，一个标量值泛函 $c:\DMod(\Bun_G)\to\operatorname{Vect}$ 产生一个谱值泛函
\[\begin{split}
\DMod(\Bun_G)&\xrightarrow{\operatorname{coact}}\QCoh(\LocSys_{\checkG})\otimes\DMod(\Bun_G)\\
&\xrightarrow{\operatorname{Id}\otimes c}\QCoh(\LocSys_{\checkG}).
\end{split}\]
取 $c=\operatorname{coeff}$，便得到 $\operatorname{Coeff}^{\mathrm{ren}}$。它的余单位，也就是取全局截面后得到的标量形式，恢复原来的标量系数：
\[\Gamma(\LocSys_{\checkG},\operatorname{Coeff}^{\mathrm{ren}}(\cF))\simeq\operatorname{coeff}(\cF).\]
\begin{note}
单凭这一恢复性质，不能刻画取值于 $\QCoh(\LocSys_{\checkG})$ 的对象，因为 $\LocSys_{\checkG}$ 一般不是仿射的；其定义是上面的余作用公式。同样的说明也适用于受限 Betti／可构造情形。在谱范畴满足通常的刚性假设时，给出到 $\QCoh(\LocSys_{\checkG})$ 的 $\QCoh(\LocSys_{\checkG})$-线性函子，等价于给出取值于 $\operatorname{Vect}$ 的底层标量函子。这就是标量 Whittaker 泛函能够定义谱值泛函的形式原因。
```

### E6 `11-18`
```tex
在 Betti 理论或可构造理论中，相应的谱叠是 $\LocSys^{\mathrm{restr}}_{\checkG}$，而自守侧使用 $\Shv_{\mathrm{Nilp}}(\Bun_G)$，即层范畴中具有幂零奇异支撑的部分。本章记录的定理是重整化 Whittaker 系数函子的保守性：
\begin{theorem*}{}
\[\begin{aligned}
\DMod(\Bun_G)^{\mathrm{temp}}&\xrightarrow{\operatorname{Coeff}^{\mathrm{ren}}}\QCoh(\LocSys_{\checkG}),\\
\Shv_{\mathrm{Nilp}}(\Bun_G)^{\mathrm{temp}}&\xrightarrow{\operatorname{Coeff}^{\mathrm{ren}}_{\mathrm{restr}}}\QCoh(\LocSys^{\mathrm{restr}}_{\checkG}).
\end{aligned}\]
这里，“保守”意味着：若系数为零，则对象本身为零。
\end{theorem*}
```

### E7 `61-69`
```tex
重构映射全忠实，其像是由 $\operatorname{Wh}(\mathcal C)$ 生成的 $\DMod(G(\mathcal K))$-子模。因此，$\mathcal C$ 温和，当且仅当这个像是整个 $\mathcal C$。

非分歧情形更为明确。令
\[\operatorname{Sph}_{G,x}:=\DMod(G(\cO)\backslash G(\mathcal K)/G(\cO))\]
为 $x\in X$ 处的球面 Hecke 范畴。带有强 $G(\cO)$ 作用的 $G(\mathcal K)$-范畴 $\mathcal C$，受其球面不变量 $\mathcal C^{G(\cO)}$ 控制，后者是一个 $\operatorname{Sph}_{G,x}$-模。导出 Satake 给出伴随／重构图景
\[\DMod(G(\mathcal K)/G(\cO))\otimes_{\operatorname{Sph}_{G,x}}\mathcal C^{G(\cO)}\rightleftarrows\mathcal C,\]
而几何 Casselman–Shalika 等价，将从球面到 Whittaker 的比较识别为通常的从 $\operatorname{Sph}_{G,x}$ 到 $\Rep(\checkG)$ 的过渡。因此，在非分歧情形中，$\mathcal C$ 温和，当且仅当从球面不变量到 Whittaker 不变量的函子在相关的生成子范畴上保守。

对于 $\Bun_G$，每个 $x\in X$ 都通过 Hecke 修改给出 $\operatorname{Sph}_{G,x}$ 的作用。Arinkin–Gaitsgory 对 $\DMod(\Bun_G)^{\mathrm{temp}}$ 的定义，是从这一作用转到温和谱 Hecke 范畴得到的。Færgeman–Raskin 的定理证明，这一定义与 $x$ 无关\cite{FR23}。还有左温和与右温和的变体；在局部，预期它们相同，而在全局，这反映为 Whittaker 系数与所选点无关。
```

### E8 `96-104`
```tex
\begin{theorem*}{幂零层情形中的微局部定理\cite{FR25,NT25}}
作为满子范畴，有
\[\Shv_{\mathrm{Nilp}_{\mathrm{irreg}}}(\Bun_G)=\Shv_{\mathrm{Nilp}}(\Bun_G)^{\mathrm{anti}\text{-}\mathrm{temp}}.\]

\begin{transnote}{含糊点拨}
反温和指谱 Hecke 作用中负向部分（$t$-结构负次数）作用为零的层。$\mathrm{Nilp}_{\mathrm{irreg}}$ 去掉一般正则幂零轨迹，于是「支撑落在 $\mathrm{Nilp}_{\mathrm{irreg}}$」等价于「不撞该轨迹」，也就是反温和；这条微局部定理把几何条件翻译成表示论条件，后面才能把 $\operatorname{SS}(F)\subset\mathrm{Nilp}_{\mathrm{irreg}}$ 直接读成 $F$ 反温和，从而它与温和子范畴只交于零对象。[依据：原书 p.66 本段；并见 [FR25]、[NT25]。]
\end{transnote}
\end{theorem*}
它说明：若奇异支撑从不与一般位置正则幂零轨迹相交，则该对象在温和商中不可见；反之亦然。
```
- 2026-12-11 重复披露：本条与另一已发布 thread 有 1 条逐字相同 evidence（见 reports/OVERLAP_AUDIT.md），概念分工不同，披露保留。
