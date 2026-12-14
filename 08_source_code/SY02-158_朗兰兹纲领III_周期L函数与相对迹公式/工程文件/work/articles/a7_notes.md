# a7 分篇笔记：Wei Zhang, *High dimensional Gross–Zagier formula: a survey*

- **作者**：Wei Zhang（MIT）
- **底本**：*The Langlands Program III: Periods, L-Functions, and the Relative Trace Formula*, PSPM 112.3 (2025)
- **印刷页 / PDF 页**：381–412 / 394–425（PDF 页 = 印刷页 + 13）
- **篇内编号**：§7（本集 track `§7`）

## 1. 结构图

| 节号 | 印刷页 | 内容 |
|---|---|---|
| §1 Introduction | 381–384 | 自守周期积分 (1.1)；Waldspurger 公式、Gross–Zagier 公式及 BSD 应用；AGGP 与相对迹公式路线；全文提纲。 |
| §2 Gross–Zagier formula for Shimura curves | 384–385 | 广义 Heegner 假设；Shimura 曲线 $X_{N^+,N^-}$；Heegner 点与公式 (2.5)；Remark 2.1 与 BSD 比较。 |
| §3 AGGP conjecture for unitary Shimura varieties | 386–399 | 特殊对/特殊圈、GGP 对、AGGP 猜想及整模型/parahoric 变体、Jacquet–Rallis RTF、p-adic 变体。 |
| §3.1 Special pairs of Shimura data and special cycles | 386–387 | Definition 3.1；特殊圈的构造；按 $\dim_{\mathbb C}X_G$ 奇偶分两种情形。 |
| §3.2 The main examples for this survey | 387–388 | §3.2.1 Gross–Zagier 对；§3.2.2 Gan–Gross–Prasad 对与维数。 |
| §3.3 The arithmetic Gan–Gross–Prasad conjecture | 388–391 | §3.3.1 高度配对；§3.3.2 arithmetic diagonal cycle、Conjectures 3.4–3.5。 |
| §3.4 The case of smooth integral models | 391–392 | PEL 型整模型；$\widetilde H,\widetilde G$；Conjecture 3.6。 |
| §3.5 The case of regular integral models with parahoric levels | 392–393 | Arakelov–Gillet–Soulé 算术交理论；Conjecture 3.7；Remarks 3.8–3.10。 |
| §3.6 The relative trace formula approach | 393–396 | Jacquet–Rallis 三元组、$J(f',s)$、光滑转移；Conjecture 3.12；Remark 3.11。 |
| §3.7 Hecke functions with regular supports | 395–397 | 交数与 $\partial J$ 的逐位局部化；Conjecture 3.13、Theorem 3.14、Remarks 3.15–3.16。 |
| §3.8 $p$-adic height pairing and a $p$-adic AGGP conjecture | 397–399 | Nekovář $p$-adic 高度、Selmer 群、Disegni–Zhang 的 $p$-adic AGGP 猜想。 |
| §4 AFL and AT conjecture for local Shimura varieties | 399–404 | 局部算术基本引理与算术转移。 |
| §4.1 Unitary Rapoport–Zink spaces | 399–400 | RZ 空间 $\mathcal N_n^{[t]}$、framing、$V_n$、$t$ 与 parahoric 层。 |
| §4.2 The AFL conjecture/theorem | 400–401 | 交数 $\operatorname{Int}(g)$；Theorem 4.1；Remark 4.2。 |
| §4.3 The AFL conjecture of Liu in the Fourier–Jacobi $U(n)\times U(n)$ case | 401–403 | KR 除子 $Z(u)$；半 Lie 版本 Theorem 4.3。 |
| §4.4 Arithmetic Transfer Conjectures | 403–404 | 嵌入 $\delta$、正则解消；Theorem 4.4；Remarks 4.5–4.6。 |
| §5 Some other related works | 404–407 | §5.1 其它 Gross–Zagier 推广；§5.2 BBK 应用；§5.3 函数域 analog。 |
| §5.1 Some other generalizations of Gross–Zagier formula | 404–406 | 算术 Rallis 内积公式、Kudla 纲领与 Kudla–Rapoport 猜想、Li–Liu 高维公式、Liu 的 Fourier–Jacobi 版本、对称对圈、incoherent group。 |
| §5.2 Some arithmetic applications: the Beilinson–Bloch–Kato conjecture | 406–407 | Rankin–Selberg 情形的解析秩零/秩一结果；Loeffler–Zerbes 等；Zhou。 |
| §5.3 Function field analogs | 407 | Shtukas 模空间、Yun–Zhang、Feng–Yun–Zhang。 |
| Acknowledgment | 407 | 致谢。 |
| References | 407–412 | 参考文献 [1]–[97]。 |

## 2. 编号条目清单

| 编号 | 印刷页 | 一句话内容 |
|---|---|---|
| Remark 2.1 | 385 | Manin 常数 $c$；公式 (2.5) 改写成 (2.8) 并与 BSD (2.9) 比较。 |
| Definition 3.1 | 386 | 特殊对 $\delta:(H,X_H)\to(G,X_G)$：单射、球对、$\dim_{\mathbb C}X_H=\lfloor\dim_{\mathbb C}X_G/2\rfloor$。 |
| Remark 3.2 | 386 | 球对条件可能是技术性假设；非球对也可能满足两条条件。 |
| Remark 3.3 | 386 | 枚举特殊对（尤其局部情形）是有趣问题；维度等式非普遍必要。 |
| Conjecture 3.4 | 389 | AGGP：算术周期泛函在 $\pi_f$ 等型分支非零 $\Leftrightarrow$ $\operatorname{Hom}_{H(\mathbb A_f)}(\pi_f,\mathbb C)\ne0$ 且 $L'(1/2,\pi,R)\ne0$。 |
| Conjecture 3.5 | 390 | 假设交数有定义，$\operatorname{Int}_{BB}(f)=\sum_\pi\operatorname{Int}_\pi(f)$；tempered 时的显式公式。 |
| Conjecture 3.6 | 392 | 光滑 PEL 整模型下 Conjecture 3.5 的版本（$\widetilde G,K^\circ_{\widetilde G}$）。 |
| Conjecture 3.7 | 393 | parahoric 层与 Gillet–Soulé 算术交理论下的版本，需选 admissible Green current。 |
| Remark 3.8 | 393 | 可基于 [68] 把猜想推广到一般全实域。 |
| Remark 3.9 | 393 | 分裂位的非 hyperspecial 层与 Drinfeld 层、regular support 下的 ad hoc 交数。 |
| Remark 3.10 | 393 | Zhiyu Zhang 的博士论文处理更一般的 inert 位最大 parahoric 层。 |
| Remark 3.11 | 394 | Jacquet–Rallis 构造动机：Flicker–Rallis 周期探测二次基变换。 |
| Conjecture 3.12 | 395 | $\operatorname{Int}(f)=-\partial J(f')-J(f'_{\mathrm{corr},S}\otimes f'^S)$，且可选 $f'_S$ 使修正项为零。 |
| Conjecture 3.13 | 396 | $\operatorname{Int}_v(f)=-\partial J_v(f')-J(f'_{v,\mathrm{corr}}\otimes f'^v)$，可选 $f'_v$ 使修正项为零。 |
| Theorem 3.14 | 396 | Conjecture 3.13 对 inert $v$、hyperspecial 层、奇剩余特征成立；证明归到 AFL。 |
| Remark 3.15 | 397 | ramified 位 $v_0$ 归到算术转移猜想 [66,67]。 |
| Remark 3.16 | 397 | 可扩大球 Hecke 代数范围；Ramakrishnan 密度定理与 $p$-adic 高度动机。 |
| Theorem 4.1 | 401 | AFL：$\omega(\gamma)\partial\operatorname{Orb}(\gamma,\mathbf1_{G'(O_F)})=-2\operatorname{Int}(g)\log q$。 |
| Remark 4.2 | 401 | 奇数剩余特征限制来自 RZ 理论；预期 $p=2$ 也成立。 |
| Theorem 4.3 | 403 | AFL 半 Lie 版本（$S_n\times V'_n$）：$\omega(\gamma,u')\partial\operatorname{Orb}(\cdots)=-\operatorname{Int}(g,u)\log q$。 |
| Theorem 4.4 | 404 | 最大 parahoric 层的算术转移（ATC）：$\omega(\gamma)\partial\operatorname{Orb}(\gamma,c\mathbf1_{G'(O_F)})=-2\operatorname{Int}(g)\log q$。 |
| Remark 4.5 | 404 | 更多 AT 猜想、ramified 情形的进展、更深层整模型缺失的困难。 |
| Remark 4.6 | 404 | AFL/AT 证明策略是全局的，依赖特殊除子生成级数的模性。 |

> 原文没有编号的定理/命题（如特殊圈的构造、RZ 空间的存在性/半稳定约化、Kudla–Rapoport 猜想、Li–Liu 的高维公式等）在卡片中以 `Unnumbered ... (p.X)` 记录，未自造编号。

## 3. 卡片清单

| slug | 类型 | 标题 | 印刷页 | 一句话 |
|---|---|---|---|---|
| a7-shimura-curve-gross-zagier | concept | Shimura 曲线 Gross–Zagier 公式 | 384–385 | 广义 Heegner 假设下的公式 (2.5)，含与 BSD 的比较。 |
| a7-special-pair-shimura-data | concept | Shimura 数据的特殊对与特殊圈 | 386–387 | Definition 3.1、特殊圈构造与中维/算术中维二分。 |
| a7-ggp-pair | concept | Gan–Gross–Prasad 对与 Shimura 数据 | 387–388 | GGP 对的 signature 条件与正交/Hermite 维数公式。 |
| a7-aggh-conjecture | concept | 算术 Gan–Gross–Prasad 猜想 | 389–390 | Conjectures 3.4–3.5：算术周期、高度配对与 $L'(1/2)$。 |
| a7-relative-trace-formula | concept | Jacquet–Rallis 相对迹公式方法 | 393–395 | 三元组、$J(f',s)$、光滑转移与 Conjecture 3.12。 |
| a7-unitary-rapoport-zink | concept | Unitary Rapoport–Zink 空间 | 399–400 | RZ 空间 $\mathcal N_n^{[t]}$ 的模空间定义、$V_n$ 与半稳定性质。 |
| a7-arithmetic-fundamental-lemma | concept | 算术基本引理（AFL） | 401–403 | Theorems 4.1 与 4.3 及其证明状态、半 Lie 版本等价性。 |
| a7-arithmetic-transfer | concept | 算术转移猜想（AT） | 403–404 | Theorem 4.4 与 ramified/更高秩情形。 |
| a7-kudla-program | concept | Kudla 纲领与算术 Siegel–Weil 公式 | 405 | KR 除子交数、Kudla–Rapoport 猜想及其已证状态。 |
| a7-higher-gross-zagier | concept | 高维 Gross–Zagier 与其他相关工作 | 405–407 | Li–Liu 高维公式、BBK 应用、函数域 analog 等。 |
| a7-reduction-aggh-to-afl | derivation | 从 AGGP 到局部 AFL 的归约 | 396–397 | §3.7 如何把 Conjecture 3.13/Theorem 3.14 归约到 AFL。 |

## 4. 术语对照

| 英文 | 中文（正式/暂译） |
|---|---|
| high dimensional Gross–Zagier formula | 高维 Gross–Zagier 公式（正式） |
| Shimura curve | Shimura 曲线 / 志村曲线（正式：志村曲线） |
| generalized Heegner hypothesis | 广义 Heegner 假设 |
| arithmetic Gan–Gross–Prasad (AGGP) conjecture | 算术 Gan–Gross–Prasad 猜想（AGGP 猜想） |
| unitary Shimura variety | 酉 Shimura 簇 |
| special pair of Shimura data | Shimura 数据的特殊对 |
| special cycle | 特殊圈 |
| arithmetic diagonal cycle | 算术对角圈 |
| spherical pair | 球对 |
| height pairing | 高度配对 |
| Neron–Tate height pairing | Néron–Tate 高度配对 |
| relative trace formula (RTF) | 相对迹公式 |
| transfer / smooth transfer | 转移 / 光滑转移 |
| orbital integral | 轨道积分 |
| arithmetic fundamental lemma (AFL) | 算术基本引理（AFL） |
| arithmetic transfer (AT) | 算术转移（AT） |
| Rapoport–Zink (RZ) space | Rapoport–Zink 空间（RZ 空间） |
| parahoric level | parahoric 层 |
| Kudla's program | Kudla 纲领 |
| arithmetic Siegel–Weil formula | 算术 Siegel–Weil 公式 |
| arithmetic Rallis inner product formula | 算术 Rallis 内积公式 |
| KR divisor | KR 除子 |
| incoherent group | 不相容群（暂译；原文说明为不相容二次/Hermite 空间族的等距群） |
| shtuka | shtuka（Shtukas 模空间，暂不译） |
| Beilinson–Bloch–Kato (BBK) conjecture | Beilinson–Bloch–Kato 猜想（BBK 猜想） |
| Hecke–Kunneth projector | Hecke–Kunneth 投影（底本拼作 Kunneth，通常 Künneth） |
| Gaussian transfer | Gaussian 转移 |
| admissible Green current | 容许 Green 流（暂译） |

## 5. 存疑、底本疑似排印错、未覆盖内容

### 存疑/勘误
- 印刷页 391（PDF p.404）底本作 “Shimira varieties”，应为 “Shimura varieties”。
- 印刷页 401（PDF p.414）底本作 “both simutanously”，应为 “both simultaneously”。
- 印刷页 405（PDF p.418）引文 “in the AGGP Setting” 的 “Setting” 首字母大写，底本如此；卡片引文照录。
- 公式 (2.6) 的文本层把复共轭线排成 `f(z)f(z)`、`ω_f ∧ iω_f`；本卡按 Petersson 内积补出共轭记号，已写入 `a7-shimura-curve-gross-zagier` 的 pitfalls。
- 公式 (4.1) 中第二个 $a$ 在底本文本层上缺少共轭横线；本卡写作 $\bar a$ 并据 Rosati 条件说明。
- 印刷页 385 后的 `#X_{E/K}` 公式无编号（不是 (2.10)）；本卡未使用编号。
- 印刷页 401 的 Remark 4.2 编号在 Theorem 4.1 之后、Remark 4.6 之前，编号本身无矛盾；定理证明段落提前引用 Remark 4.6 属正常交叉引用。

### 未覆盖内容
- §1 中 Waldspurger 公式的精确写法、其它历史文献细目。
- §3.4 的 PEL 模空间 $\mathcal M(r,s)$、wedge/spin 条件与整模型存在性细节（卡片只概述 Conjecture 3.6）。
- §3.5 的 parahoric 层选择、admissible Green current 与 Conjecture 3.7 的完整陈述。
- §3.8 的 Nekovář $p$-adic 高度、Bloch–Kato Selmer 群细节与 $p$-adic AGGP 猜想的精确公式（只在卡片中以背景提及）。
- §4.1 的 RZ framing 细节；§4.2 的 Bessel 圈 AFL 猜想 [95] 与 Liu 的 FL 猜想 [52] 仅作附注，未单列卡片。
- §5.1 中 $U(n)\times U(n)$ Fourier–Jacobi 版本的细节、对称对 $(U(n)\times U(n),U(2n))$ 的 Friedberg–Jacquet 周期与 [38,39] 的稳定 FL；§5.2 中 triple product 等其它应用；§5.3 中 Feng–Yun–Zhang 的函数域 Kudla 纲领细节。

## 复核记录

- 2026-12-15 | sy02-158/concept/a7-arithmetic-transfer | Remark 4.5(ii) 补回原文条件“p 奇” | 依据 p.404 (PDF p.417)
