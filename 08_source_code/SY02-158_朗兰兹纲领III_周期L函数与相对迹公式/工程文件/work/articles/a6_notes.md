# a6 分篇笔记：Sakellaridis, “Local and global questions ‘beyond endoscopy’”

- 作者：Yiannis Sakellaridis（NSF DMS-2101700）
- 底本：*The Langlands Program III: Periods, L-Functions, and the Relative Trace Formula*, PSPM 112.3 (2025)
- 印刷页：337–379；PDF 页：350–392（PDF = 印刷页 + 13）
- 篇内结构：6 节 + Acknowledgment + References；本篇无编号的 Definition / Proposition / Lemma / Corollary / Example / Conjecture 环境，编号条目只有 Remark 2.1、Remark 2.2 与 5 条 Theorem。
- 卡片：13 张（11 concept + 2 derivation），全部以 `a6-` 开头。

## 1. 结构图（节 → 印刷页 → 内容）

| 节 | 印刷页 | 一句话内容 |
|---|---|---|
| Abstract | 337 | 内窥接近完成后的下一步；Langlands 2000 年提案与 Braverman–Kazhdan 纲领的联系 |
| §1 Introduction | 337–341 | 导言与全文路线 |
| §1.1 The Langlands program and L-functions | 337–339 | L-函数的历史地位；Beyond Endoscopy 的“手工”插入 L-函数；已有成功与不足；reductive monoids 的几何化 |
| §1.2 Outline of this article | 339–340 | 逐节路线；大写/小写 Beyond Endoscopy 的区分；Fourier 变换与辛几何的悖论 |
| §1.3 Notation | 340–341 | 不变商 $X/\!/G$、Schwartz 测度 $S(X)$、半密度 $D(X)$、卷积作用 $\star$ |
| §1.4 Convention on citations | 341 | 仅发表结果标 “Theorem”；未发表结果与断言也讨论但不标定理 |
| §2 Local stable transfer; the lift from tori to SL2 | 341–348 | 局部稳定转移算子与 tori→SL2 |
| §2.1 Stable test measures, functions, and half-densities | 341–343 | $S(G/\!/G)_{\rm st}$ 由 pushforward 给出；轨道积分、Weyl 判别式、半密度 |
| §2.2 Transfer operators | 343–344 | $T_\iota$ 与 $\Theta_\varphi\circ T_\iota=\Theta_{\iota_*\varphi}$；稳定特征的稠密性 |
| §2.3 Local transfer from tori to SL2 | 344–345 | Theorem 2.3（Langlands）；GGPS 公式 (2.6)；显式算子 (2.7) |
| §2.4 Kuznetsov transfer from tori to SL2 | 345–347 | Whittaker/Kuznetsov 空间；Theorem 2.4；非标准空间与基本引理 (2.9) |
| §2.5 Some early takeaways | 347 | 转移算子可计算、结构统一、适合 Poisson 求和；Kuznetsov 公式是节点 |
| §2.6 Comparisons involving the adjoint quotient in higher rank | 347–348 | Johnstone 的高秩 tori→PGLn；Johnstone–Luo 的 $\mathrm{Sym}^n$ |
| §3 Same-rank comparisons and separation of the Arthur classes | 348–353 | 同秩比较、Arthur 类分离 |
| §3.1 Stable Kuznetsov–Selberg transfer for SL2 | 348–350 | Rudnick、Altuğ、FLN 的局部理论；Theorem 3.1；非标准空间 $\mathrm{SL}(\mathrm{Ad},1)$ |
| §3.2 Stable Kuznetsov–Arthur transfer for SLn | 350–351 | Arthur 假设 [Art18]；与 Wan 的进行中比较；(3.3) 的 3 维 Fourier 变换与修正因子 |
| §3.3 Transfer between relative trace formulas in rank 1, and a symplectic interpretation | 351–353 | 球簇相对迹公式的转移；Theorem 3.2；(3.4)；余切栈与几何量化解释 |
| §4 Schwartz spaces encoding L-functions | 353–356 | Godement–Jacquet；Braverman–Kazhdan 的 $D_r$；Ngô 猜测；Plancherel 分解；奇异球簇 |
| §5 Fourier and Hankel transforms | 356–366 | Fourier/Hankel 变换 |
| §5.1 Desiderata | 356–357 | $\gamma_r\star\Theta_\pi$、(5.2)、$r$-Fourier 变换与 $D_r$ |
| §5.2 The case of finite fields | 357–358 | perverse 层 $J_r$ 的构造；Theorem 5.1 |
| §5.3 The case of local fields | 358–360 | 局部核的修正；Lafforgue 对 $GL_2$ 对称幂的公式；Luo–Ngô 推广 |
| §5.4 Fourier transforms on other nonlinear spaces | 360–364 | 球簇上的非线性 Fourier 变换 |
| §5.4.1 The parabolic case | 361–363 | 仿射闭包 $U\backslash G$；正规化 Eisenstein 级数；Braverman–Kazhdan 空间；IC 公式 |
| §5.4.2 Other cases | 363–364 | 纤维化球簇；Garrett 三重积；Getz–Liu 三元二次空间 |
| §5.5 Hankel transforms for the (relative) trace formula | 364–366 | Hankel 变换 |
| §5.5.1 Hankel transforms for the standard relative trace formula | 364–365 | Waldspurger 周期；Xue 的对合；Prasad–Takloo-Bighash 猜想 |
| §5.5.2 Hankel transforms for the (relative) trace formula with nonstandard test measures | 365–366 | 由 $r$-Fourier 下降得到 $H_r$；Jacquet 公式 (5.3) |
| §6 Global comparisons | 366–375 | 整体比较 |
| §6.1 Poisson summation for the trace formula of GL2 | 367–370 | FLN–Altuğ；图 (6.1)；平凡表示、伴随 L-值与非标准空间 |
| §6.2 Comparison between the Jacquet and Kuznetsov trace formulas | 370–371 | 图 (6.2)；Kloosterman 卷积；变形与 Hankel 变换 |
| §6.3 Functional equation of the standard L-function | 371–372 | Herman 的 Voronoi 型公式；图 (6.3) 的期待 |
| §6.4 Lifting from tori to GL2 | 372–374 | Venkatesh 的图 (6.4)、(6.5)、(6.6)；Tate zeta 积分；函子性 |
| §6.5 General discussion | 374–375 | 六点展望：留数、dimension data、Kuznetsov vs Arthur–Selberg、局部转移算子的核心地位 |
| Acknowledgment | 375 | 致谢 Ngô 与 Lafforgue 的 Fourier 核笔记 |
| References | 375–379 | 参考文献 |

## 2. 编号条目清单

本篇没有编号定义、命题、引理、推论、例、猜想；以下为全部编号 Remark/Theorem。猜想均以行文或外部文献引用形式出现（Ngô 猜想、Arthur 假设 [Art18]、Prasad–Takloo-Bighash 猜想 [PTB11]），未编号。

| 编号 | 页码 | 类型 | 一句话 |
|---|---|---|---|
| Remark 2.1 | 342 | remark | 存在对应伴随商（stack）$G/G$ 的检验测度空间 $S(G/\!/G)$，等于纯内形式 Schwartz 空间余不变量的直和；群情形只需拟分裂形式 |
| Remark 2.2 | 343 | remark | 去掉 “tempered” 后陈述仍应成立，但 Beyond Endoscopy 技巧未必能捕捉非 tempered L-packet 的特征关系，因为标准模的特征（而非 Langlands 商的特征）在族中表现良好 |
| Theorem 2.3 (Langlands) | 344 | theorem | $H=T$ 一维环面、$G=SL_2$ 时满足 (2.5) 的转移算子 $T_\iota$ 存在（Arch 与非 Arch 情形）；证明见 [Lan13, §2] |
| Theorem 2.4 | 346 | theorem | 存在 Kuznetsov 转移 $T_\iota:S((N,\psi)\backslash G/(N,\psi))\to S(T)$，使 $T_\iota^*\chi=J_\chi$；公式 (2.8) 为 Fourier 变换乘 $\eta$ |
| Theorem 3.1 ([Sak22a, Theorem 4.2.1]) | 349 | theorem | 乘 $D_1$ 的卷积给出单射 $T:S((N,\psi)\backslash G/(N,\psi))\to S(G/\!/G)_{\rm st}$，且 $T^*\Theta_\Pi=J_\Pi$ |
| Theorem 3.2 (S., Gan–Wan) | 352 | theorem | $G^*=SL_2,\ G=SO_{2n},\ X=SO_{2n-1}\backslash SO_{2n}$ 时 $Tf(x)=|x|^{n-2}D_{3-n}\star f$ 给单射且 $T^*I_\theta(\Pi)=J_\Pi$；有扩张 (3.4) |
| Theorem 5.1 (Braverman–Kazhdan, Cheng–Ngo, Chen) | 358 | theorem | 有限域上 $J_r$ 的 Frobenius 迹乘以计测度是共轭不变测度，对每个不可约 $\pi$ 作用为 $\gamma(\pi,r)$ |

编号公式/图（备查）：(2.1)–(2.3) pushforward（测量/函数/半密度）；(2.4)–(2.5) 转移算子与特征关系；(2.6) GGPS 公式；(2.7) 稳定转移显式公式；(2.8) Kuznetsov 转移公式；(2.9) 基本引理的 Hecke 版本；(3.1) $D_s$；(3.2) 逆转移公式；(3.3) $SL_3$ 转移公式（S.–Wan 进行中）；(3.4) 同构扩张；(4.1) Godement–Jacquet 积分；(4.2)–(4.3) Plancherel；(5.1)–(5.2) gamma 核关系；(5.3) Jacquet 的 $H_{\rm Std}$；(6.1)–(6.4) 四个整体比较图；(6.5)–(6.6) Venkatesh 的转移与 Poisson 求和。

## 3. 本篇卡片清单

| slug | 类型 | 标题 | 印刷页 | 一句话 |
|---|---|---|---|---|
| `a6-after-endoscopy` | concept | 内窥之后的问题 | 337–340 | 内窥接近完成后的问题；Langlands 提案与 Braverman–Kazhdan 纲领的联系 |
| `a6-beyond-endoscopy-program` | concept | Beyond Endoscopy 纲领 | 337–340 | 把 L-函数通过逆 Satake 的 Hecke 级数插入迹公式并取留数；已有结果与局限 |
| `a6-stable-transfer-tori` | concept | 局部稳定转移：从 tori 到 SL2 | 341–345 | 稳定检验测度、转移算子定义；Theorem 2.3 与 GGPS 公式 (2.6)/(2.7) |
| `a6-kuznetsov-tori` | concept | Kuznetsov 转移与 L-函数基本向量 | 345–347 | Whittaker 模型上的 Theorem 2.4；非标准空间与基本引理 (2.9) |
| `a6-same-rank` | concept | 同秩比较：Kuznetsov–Selberg | 348–350 | Theorem 3.1：乘 $D_1$ 的卷积；扩大空间 $\mathrm{SL}(\mathrm{Ad},1)$ |
| `a6-arthur-classes` | concept | Arthur 类分离、高秩与辛解释 | 350–353 | Arthur 假设；(3.3) 的高秩 Fourier 结构；Theorem 3.2 与辛解释 |
| `a6-schwartz-spaces` | concept | 编码 L-函数的 Schwartz 空间 | 353–356 | Godement–Jacquet、$D_r$、Ngô 猜测、Plancherel、奇异球簇 |
| `a6-r-fourier` | concept | r-Fourier 变换与有限域实现 | 356–360 | $\gamma_r$ 与 $r$-Fourier；Theorem 5.1；Lafforgue 修正核 |
| `a6-nonlinear-fourier` | concept | 非线性 Fourier 变换与 Rankin–Selberg | 360–364 | 球簇 Fourier；Rankin–Selberg；抛物线情形；三元二次空间 |
| `a6-hankel` | concept | Hankel 变换与相对迹公式 | 364–366 | 周期平方与商层面变换；Xue 对合；$H_r$ 与函数方程 |
| `a6-global-comparisons` | concept | 整体比较：Poisson 求和与函子性 | 366–374 | 图 (6.1)–(6.4)；Altuğ、Sakellaridis、Herman、Venkatesh |
| `a6-deriv-stable-to-beyond` | derivation | 从稳定迹公式到 Beyond Endoscopy | 341–374 | 稳定测度→局部转移→非标准空间→Poisson 求和→Venkatesh/Altuğ |
| `a6-deriv-fourier-hankel` | derivation | Fourier 与 Hankel 变换的比较 | 349–373 | 三层 Fourier 型结构：$r$-Fourier、转移算子、Hankel 变换 |

卡文件路径：`datasets/sy02-158/cards/concepts/a6-*.json`（11 张）、`datasets/sy02-158/cards/derivations/a6-deriv-*.json`（2 张）。

## 4. 术语对照（英文 → 中文；标注正式/暂译）

| 英文 | 中文 | 备注 |
|---|---|---|
| endoscopy | 内窥 | 正式 |
| Beyond Endoscopy（大写） | 保留英文；可译“超越内窥” | 指 Langlands 原始提案；与泛指的小写 beyond endoscopy 区分 |
| beyond endoscopy（小写） | 内窥之后 / 超越内窥的较广想法 | 暂译；原文 339 页明确区分 |
| transfer operator | 转移算子 | 正式 |
| stable test measures | 稳定检验测度 | 正式（原文自创用法） |
| stable orbital integral | 稳定轨道积分 | 正式 |
| Weyl discriminant | Weyl 判别式 | 正式 |
| adjoint quotient / invariant-theoretic quotient | 伴随商 / 不变量商 | 正式 |
| Kuznetsov formula | Kuznetsov 公式 | 正式 |
| Selberg trace formula | Selberg 迹公式 | 正式 |
| relative trace formula | 相对迹公式 | 正式 |
| Bessel character / Bessel distribution | Bessel 特征 / Bessel 分布 | 正式（相对特征） |
| Arthur classes | Arthur 类 | 正式 |
| non-tempered | 非 tempered | 暂译；原文用 non-tempered |
| Steinberg–Hitchin base | Steinberg–Hitchin 基 | 暂译 |
| Arthur–Selberg trace formula | Arthur–Selberg 迹公式 | 正式 |
| reductive monoid | 约化单子（monoid） | 暂译；“monoid” 原文与 translated 均可 |
| arc space | 弧空间 | 正式 |
| intersection complex (IC) | 交上同调层 | 正式 |
| $r$-Schwartz space | $r$-Schwartz 空间 | 暂译 |
| $r$-Fourier transform | $r$-Fourier 变换 | 暂译 |
| Hankel transform | Hankel 变换 | 正式 |
| nonlinear Fourier transform | 非线性 Fourier 变换 | 正式 |
| Poisson summation formula | Poisson 求和公式 | 正式 |
| Plancherel measure | Plancherel 测度 | 正式 |
| spherical variety | 球簇（球面簇） | 暂译 |
| Chevalley involution | Chevalley 对合 | 正式 |
| theta correspondence / theta lift | theta 对应 / theta 提升 | 正式 |
| geometric quantization | 几何量化 | 正式 |
| Waldspurger periods | Waldspurger 周期 | 正式 |
| distinguished ($H$-distinguished) | 可区分 / $H$-区分 | 暂译；建议保留 distinguished |
| base change | 基变换 | 正式 |
| local root number | 局部根数 | 正式 |
| Kloosterman sum / Kloosterman integral | Kloosterman 和 / Kloosterman 积分 | 正式 |
| Ramanujan spectrum | “Ramanujan” 谱 | 原文加引号，指去除 1 维特征的尖点谱 |
| regular centralizers | 正则中心化子 | 暂译 |
| geometric Satake equivalence | 几何 Satake 等价 | 正式 |
| dimension data | 维数数据 | 暂译 |

## 5. 存疑、底本疑似排印错、未覆盖内容

### 5.1 底本疑似排印/抽取问题（未据此改写数学）

- p.361（PDF 374）关于正规化 Epstein/Eisenstein 级数的函数方程印作 “$E^*(z,s)=E^*(1-z.s)$”，疑为排印或 PDF 抽取错误；未据它写公式，卡片只采用 $E^*(z,s)=Z(2s)E(z,s)$。
- p.368（PDF 381）`roughtly` 应为 `roughly`；p.354（PDF 367）脚注 `heighest` 应为 `highest`；p.358（PDF 371）`Deligne–Luztig` 应为 `Deligne–Lusztig`。
- p.370（PDF 383）Altuğ 部分 “holomorphic continuation of such an L-function” 疑为 “meromorphic continuation”；卡片未采用该短语。
- p.368 图 (6.1) 的分式与箭头在文本层严重错位；卡片仅按正文描述图，不复原排版公式。
- p.373 (6.5)/(6.6) 的积分与页码在文本层抽取较乱；卡片 11 只转录 (6.2) 的 Kloosterman 卷积，不明写的式子以文字描述，避免伪造公式。
- 多个 `Ngô`、`Altuğ`、`Lafforgue`、`Exposé` 在文本层为分解字符（`Ngˆo`、`Altu˘g` 等），引文已避开这些专名。

### 5.2 存疑（数学口径/归属）

- Theorem 2.3 的证明描述只提到非 Archimedean 情形依赖 Sally–Shalika（特征 0、剩余特征 $\ne 2$），但定理陈述覆盖 Arch 与非 Arch；卡中按原文照录，未补 Arch 证明细节。
- Theorem 2.4 原文声明 “stated up to choices of Haar measures that we will not prescribe”；公式 (2.8) 与基本引理 (2.9) 中的 $\lambda(\eta,\psi)$、$c$ 归一化依赖 [Sak22b]，卡中说明“约定从略”。
- (2.9) 的基本引理原文只陈述，未在本文给出证明或明确指向某页证明；卡 4 将其 `proof.status` 记为 `none`。
- 编号 (3.3) 的转移公式来自作者与 Chen Wan 的 “upcoming work”，非已发表定理；卡 6 只在 key_points/formulas 录入，不列 theorem。
- §5.5.1 的 Prasad–Takloo-Bighash 猜想为外部文献 [PTB11]，离散系列情形由 [Xue21,SX24] 证明；卡 10 保持 `conjecture` 层级，`proof.status=cited` 仅指离散系列情形。
- Ngô 猜测在原文明确已被 [BNS16] 证明；卡 7 保留名称与 `kind=conjecture`，`proof.status=cited`，避免把它升格成底本未编号的定理。
- 卡 4 定义中 $\varphi(\zeta)$ 的矩阵积分由 p.359 文本层重排；若需最终发布，建议对照 PDF 原图核一次符号（特别是 $- \zeta^{-1}$ 与 $\zeta$ 的对角位置）。
- 卡 5 中 Kuznetsov 谱侧的 Hecke 权原文为 “(local factors at $S$)$/L^S(\pi,\mathrm{Ad},1)$”，卡中保留有限个局部因子的限定；卡 11 按 p.369 的简化叙述写 $1/L(\pi,\mathrm{Ad},1)$，两处口径不同但各有原文依据。

### 5.3 未覆盖内容

- §2.6：Johnstone 关于 $n$ 维椭圆环面到 $PGL_n$ 的稳定转移（Gelfand–Graev 型公式的高秩推广）以及 Johnstone–Luo 关于 $\mathrm{Sym}^n:GL_2\to GL_{n+1}$ 的转移核（对 Steinberg 表示扭转不成功）未单独成卡，仅在 §2 相关卡片中未展开；本笔记列出以备补写。
- §5.4.2：Getz–Liu 三元二次空间 $q_1=q_2=q_3$ 的构造细节（$S(Y)\otimes S(V)\to S(X)$、边界项）只在卡 9 概述，未单独成卡。
- §6.3：Herman 的显式 Voronoi 型公式未转录（文本层公式复杂），只保留概念与图 (6.3) 的期待。
- §1.4（引用约定）、Acknowledgment、References 未成卡。
- 所有被引定理在外部文献（[Lan13]、[Sak22a]、[Sak22b]、[GW21]、[CN18,Che21]、[Ven04] 等）中的完整证明均未在卡内复述，仅在 `theorems[].source` 与 `gap_note` 标明出处。
- 底本对 Braverman–Kazhdan–Ngô 纲领的许多次要文献讨论（如 [BBFK]、[LL24]、[GH]、[GHL25] 的细部）只在相关卡片的 key_points 中一两句带过，未逐条展开。

## 复核记录

- 2026-12-15 | sy02-158/concept/a6-hankel | PTB 猜想 proof.status 由 cited 改为 none（仅离散系列情形已证，一般情形仍为猜想） | 依据 p.365 (PDF p.378)
