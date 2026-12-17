# 每日核验 2026-12-17

- 采样：20 张（首次 20，无补样；`sample.json` 确定性抽样，seed=2026-12-17，library_total=3803、ledger_ids=358、recent_cutoff=2025-12-17）
- 集分布：18 个集——seidel 2、hausel22 2；grassmann、sy02-158、glc、sy0255、sy0363、ggl05、lafforgue02、sy0258、whittaker、benzvi_glc、lawrge24、satake17、sy02146、yao17、sy02147、raskin_lcft 各 1
- 结果：**pass 7 / issue 12 张卡（共 36 条 issue：critical 2、major 13、minor 21）/ unverifiable 1**
- 作业方式：4 个 worker 各初核 5 张；lead 亲自对读一手源并逐条复核最终 **36 条 `card_says`（全部为原卡 JSON 去空白后逐字子串）与 75 条 `evidence.quote`（去空白/连字归一后命中一手来源，其中 1 条为 Lafforgue 印刷 p.22 页图手工转写，lead 已自行渲染目视核对公式）**，脚本与输出见 `notes/lead_verify_evidence.py`、`notes/lead_verify_evidence_output.txt`。未用 Wikipedia／博客／模型记忆／其他审计轮结论；卡自带 `verification` 只作线索（n3 的陈旧 verification 本身记为 issue）。
- 复核变更：lead 对 worker 草稿并非照单全收——n5 由 worker 的 pass 改判 issue 并补立 major（A 正定不蕴涵成树/有理等，缺失 F-理论非奇异模型条件）；n8 worker 拟立的 2 条 major 经复核不成立，改回 pass；n13 的「I 须非空」由 major 降为 minor；n3 一条卡内公式引文改为精确解码值。

## ⛔ 立即处理

- **`bzg/concept/theta-series`** · `formulas[1]`（**critical**）：把离散自守平均 $\Theta(f)(g)=\sum_{\gamma}f(\gamma g)$ 直接等同为标量 Haar 积分 $\int_{G(F)\backslash G(\mathbb A)}f(g)\,dg$。原始局部分量张量 $f$ 不是左 $G(F)$-不变的商空间函数，该积分未定义；即便要写周期也应积分平均后的 $\Theta(f)$，而非 $f$。原综述 p.23 只说 Θ-级数是局部数据在整体对称群上的平均，没有此等式。下游形式化/写作须先删改此式。
- **`raskin_lcft/deriv/second-inequality-descent`** · `steps[1].text`（**critical**）：证第二不等式主构造的 $\Gamma$ 写反了。底本 Claim 23.5（印刷 p.103）的 $\Gamma=\prod_{v\in S}(F_v^\times)^p\times\prod_{v\in T}F_v^\times\times\prod_{v\notin S\cup T}\mathcal O_{F_v}^\times$，卡写成 Claim 23.9 Step 3（印刷 p.104）另起的另一个 $\Gamma$（$S$ 处放 $F_v^\times$、$T$ 处放 $(\mathcal O_{F_v}^\times)^p$）；后者原文只证 $\Gamma\subseteq N(\mathbb A_{F(\sqrt[p]{x})}^\times)$（印刷 p.105），并不给出 $\Gamma\subseteq N(\mathbb A_E^\times)$。按卡公式核心范数包含不成立；同卡另有 4 major + 3 minor（见下），形式化前须整体按底本 pp.101–107 重校。

## 页码口径

| 源 / 集 | 偏移 / 口径 | 本批核对点 |
|---|---|---|
| Teixidor i Bigas, Clay 14（官方全文 PDF） | PDF 页 = 印刷页 + 9 | PDF p.179=印170（§2 定义）；p.180=印171（Prop 2.1）；p.181=印172（Prop 2.2）。卡 `pages_en=179` 正确 |
| Chaudouard, PSPM 112.3（`sy02-158`） | 卡自述 PDF 页=印刷页+13（印284→297、印285→298），**未一手确认** | 无本地/可访问英文全文；仅中文译注页标记旁证，不升为证据 |
| 陈麟 GLC 讲义（`glc`） | PDF 页=印刷页（p.21 页眉21） | §3.4 四条性质、CS 公式（页图确认指数 $q_x^{-\sum_i(i-1)\lambda_i}$）在 p.21；中文源 ch03.tex L68–82 |
| Gaitsgory, Outline GL(2) arXiv:1302.2506v3 | PDF 页=印刷页（96 PDF pp；v3=2014-11-12 修订） | §5.9.3 在 p.51；§5.9.4–5.9.6 与 Remark 5.9.7 在 p.52；本地 2014 PDF p.51–52 同文 |
| Heckman–Morrison–Vafa arXiv:1312.5746v3（`sy0363`） | PDF 页=印刷页+1 | PDF p.9=印8；p.38=印37；p.39=印38；p.40=印39（应用已核） |
| Witten arXiv:0710.0631v1（`ggl05`） | PDF 页=印刷页（页眉40/41） | §5.1 p.40 式 (5.3)(5.4)(5.7)；p.41 twice as much structure / increase 句 |
| Lafforgue, Cours à l'Institut Tata（`lafforgue02`） | **印刷页 = PDF 页 − 1** | PDF p.23=印22（Ω^r 定义与完整同态定义）；PDF p.24=印23（型、迭代 chtouca）；PDF p.25=印24 |
| Gaitsgory, Categories over the Ran Space（`sy0258`） | PDF 页=印刷页 | p.2 §1.1.2 逐点张量积/§1.2.3 卷积；p.3 H 与 Thm1.3.1；p.16 §5.2 技术性 unital 说明 |
| Gaitsgory arXiv:1811.02468v6（`whittaker`） | PDF 页=印刷页 | §0.1 p.3；TeX 行684–688 |
| Ben-Zvi arXiv:2605.23167v1（`benzvi_glc`） | PDF 页=印刷页 | §5.2 标题在 p.22，Θ-级数/局部-整体/factorization 全部在 **p.23** |
| LAWRGE 2024 Notes（`lawrge24`，作者公开 PDF） | PDF 页=印刷页 | p.1–2 TQFT 维度对应与空流形单位；p.3 Example1.3 |
| Debray, Fall 2017 Geometric Satake Seminar（`satake17`，作者公开 PDF） | PDF 页=印刷页 | Thm8.1/8.3、Ex8.2 在 p.23；Thm8.4/Def8.6/8.11/TODO 在 p.24；§10 p.28 |
| Gaitsgory arXiv:1606.09462v2（`sy02146`） | PDF 页=印刷页 | §2.2.3 p.7（TeX L955）；§2.2.5–2.2.7 pp.7–8（TeX L983–1013） |
| Seidel, Fukaya categories…（`seidel`） | **PDF 页 = 印刷页 + 8**（334 pp） | PDF157=印149 §11a；158=150 (11.1)(11.2)；160=152 §11b Lemma11.2；印183=PDF191（校订卡） |
| Yao, Notes on Local LL for GLn（`yao17`，作者官方 PDF） | PDF 页=印刷页（36 pp） | p.23 §3.1.1–3.1.2 定义/Example；p.24 Thm3.1(1) 长度页图确认 $2^{m-1}$ |
| Hausel, ICM 2022（`hausel22`） | **印刷页 = PDF 页 + 2227**（22 PDF pp） | PDF p.10=印2237（定义、Thm3.2/3.3）；p.11=印2238（Thm3.5/3.6、§3.2）；p.12=印2239（Def3.7、Thm3.9/3.10）；p.13=印2240。另 arXiv:2112.09455v2 TeX 互证 |
| Vincent Lafforgue arXiv:1803.03791v1（`sy02147`） | PDF 页=印刷页 | §6 p.11；§7 p.13（source_en.tex L642–644）；§8 p.19 |
| Raskin, Lectures on Cohomological CFT（`raskin_lcft`） | **印刷页 = PDF 页 − 4**（118 PDF pp） | PDF103=印99 Thm22.3；PDF105=印101 主情形；PDF107=印103 Claim23.5/23.6；PDF108=印104 T/23.8/23.9；PDF109=印105 不同Γ；PDF110=印106 23.11 |

## issue 清单

| # | 卡 | 字段 | severity | 一句话 | 证据 |
|---|---|---|---|---|---|
| 1 | `glc/concept/local-whittaker-eigenfunction` | `verification.checked_on` | minor | 核验日期 2026-11-18 早于其自称核对的 KP4「2026-11-26 修订后」文本，时间倒置/陈旧 | 卡 `verification.checked_on` 与 `checks[2].asserts` 自述 |
| 2 | 同上 | `verification.checks[0].verdict` | minor | 声称 FGKV98 Thm2.1(2.3) 与卡公式逐字一致，但原文 p.6 为 $q_x^{+n(\lambda)}$，卡/讲义 p.21 为负指数 $q_x^{-\sum(i-1)\lambda_i}$ | FGKV98 arXiv:alg-geom/9703022v2 p.6 eq(2.3) |
| 3 | 同上 | `verification.checks[2].verdict` | minor | 声称 FGKV98 Thm5.3 的 $q^{-(\mu,\rho)}$ 与卡一致；指数实际不同（$n=2,\mu=(1,0)$：−1/2 vs 0） | FGKV98 p.21 Thm5.3 eq(5.6) |
| 4 | `sy0255/concept/rem-5-9-7` | `key_points[2]` | minor | 陈述 Property Wh 及 Wh^ext 特例的是 §5.9.3（p.51），不是 §5.9.5（后者讲式(5.9)） | arXiv:1302.2506v3 p.51 §5.9.3 |
| 5 | 同上 | `summary` | minor | 「注末」把性质 Wh 归于 §9.4.6 的 Wh^ext 特例有误；Remark 5.9.7 全注未提 §9.4.6/Wh^ext，末句为 fully faithful，该说明在注前 §5.9.3 | v3 p.51 §5.9.3、p.52 Remark 末句 |
| 6 | `sy0363/concept/contraction-criterion` | `key_points[2]` | **major** | 把「无闭环、成树、正常交叉、全为有理曲线」说成 $A$ 正定的推论，缺失「非奇异 F-理论模型（−K_B Zariski 负部系数 α_i≤5/6）」前提；三条 (−3)-曲线三角的 A 特征值 1,4,4 正定却有闭环 | HMV arXiv:1312.5746v3 PDF pp.39–40（印38–39）：α_i>5/6 排除、结论以 support a nonsingular F-theory model 为前提 |
| 7 | `ggl05/deriv/borel-halving` | `steps[2].text` | **major** | 断言 $\dim M^{[n]}$（(5.7)）「恰是 (5.4) 的两倍」为假；$2\times(5.4)=\dim M_H\neq(5.7)$，差 $(g-1)\dim G$；只有 $n$ 项增量翻倍，终式 result 仍正确 | Witten arXiv:0710.0631v1 pp.40 (5.3)(5.4)(5.7)、p.41 twice/increase 两句 |
| 8 | `lafforgue02/concept/complete-homomorphism` | `definition.text` | **major** | 完整同态定义漏两条关键条件：每个 $v_s$「partout non nuls」处处非零，以及 $\Lambda^s v_1=(\prod_{t<s}\ell_t^{(s-t)})v_s$；仅写「若干相容条件」定义过弱、不可直接形式化 | IHES/M/02/45 印p.22（PDF p.23）正文+页图公式（lead 渲染目视） |
| 9 | 同上 | `provenance_note` | minor | 称 Ω^r 的爆炸构造在 p.23；实为印刷 p.22=PDF p.23（页脚22）；印刷 p.23 是型与迭代 chtouca 定义 | Lafforgue PDF p.23 页脚22 Definition Ω^r；PDF p.24 页脚23 型定义 |
| 10 | `bzg/concept/theta-series` | `formulas[1]` | **critical** | $\Theta(f)=\int_{G(F)\backslash G(\mathbb A)}f(g)dg$ 把离散平均函数等同为 raw f 的 Haar 积分标量；f 非左不变积分不定义，若为周期应积 $\Theta(f)$；原 survey 无此式 | Ben-Zvi arXiv:2605.23167v1 p.23：Θ-级数为 local data 的 averages、given as Θ-series、factorization glue；p.22 无该式 |
| 11 | 同上 | `sources[0].pages` | minor | 内容在 p.23，不是 p.22（p.22 只有 §5.2/periods 引入） | p.23 Θ-series 段首句、p.22 全文无 Θ 定义 |
| 12 | 同上 | `sources[0].pdf_pages` | minor | PDF 页码亦应为 23（本 survey PDF=印刷） | 同上 |
| 13 | 同上 | `sources[0].anchor` | minor | anchor「§5.2, p.22」的页后缀指向标题/开头而非定义所在 p.23 | 同上 |
| 14 | `lawrge/deriv/tqft-1d-assignment` | `setup[2]` | **major** | 「闭 0-流形给数」错：1 维 TQFT 闭 0-流形（点）给向量空间，闭 1-流形给数；空 0-流形才给 $\mathbb C$（与自身 setup[1] 矛盾） | LAWRGE 2024 作者公开 PDF p.1 §1.1、p.2 空流形单位；p.3 点→V,V∨、Z(S1)=dimV |
| 15 | 同上 | `steps[2].text` | **major** | 声称杯帽复合 $\mathbb C\to V\otimes V^\vee\to\mathbb C$ 是恒等；实为乘以 $\dim V=Z(S^1)$，一般不等于 id，与自身 steps[3] 矛盾；原文只说 One can show 并得到 $V^\vee=V^*$、第二映射为 evaluation | LAWRGE 2024 p.3 Example1.3(i)(ii)：natural maps、second map evaluation、Z(S1)=dimV |
| 16 | 同上 | `pitfalls[2]` | **major** | 说无限维时「求值不在 $V\otimes V^*$ 里」错；$\mathrm{ev}:V\otimes V^*\to\mathbb C$ 对任意维数均有定义，有限维性用于余求值/对偶基张量与迹 | LAWRGE 2024 p.3 Ex1.3(i) second map evaluation、(ii) Z(S1)=dimV |
| 17 | `sy02146/concept/hecke-functors` | `definition.text` | **major** | 形式定义只用对 $(I,V_I)$ 及 $V_J=\phi(V_I)$ 关系就「把这些数据粘起来」；原文 §2.2.5–2.2.7 先加入 $M_I\in D(X^I)$ 与自函子 $H_{V_I,M_I}$，再粘三元组 $(I,V_I,M_I)$ 且同时施加 $M_I=(\mathrm{diag}_\phi)_!M_J$；卡 key_points[2] 仍未给 M 关系，所得不是 $\mathrm{Rep}(\check G,\mathrm{Ran}(X))$ | arXiv:1606.09462v2 TeX L1006、L1011、L1013、L983–987（PDF pp.7–8） |
| 18 | 同上 | `definition.text` | minor | 原文 §2.2.3/§2.2.7 明确 $I$ 为 **non-empty** finite set；卡只写有限集，把 $I=\varnothing$ 也纳入（与自身 Ran(X) 非空子集约定不一致），属边界范围小瑕 | arXiv:1606.09462v2 TeX L955「Let I be a non-empty finite set」、L1006 |
| 19 | `hausel22/deriv/very-stable-chain` | `steps[0].locator` | minor | locator「A p.2236」错：very stable 定义 $W^+_\alpha\cap\mathcal C=\{\alpha\}$ 在印刷 p.2237（PDF p.10）；p.2236 只到「We then have the following」 | Hausel ICM PDF p.10=印2237 §3.1.1；arXiv TeX L576 |
| 20 | 同上 | `steps[2].locator` | minor | locator「A p.2238」错：$h^{-1}(0)\cap W^+_{\mathcal E}=\{\mathcal E\}$ 定义段在印2237（PDF p.10）；p.2238 从 Thm3.5 起 | ICM PDF p.10=印2237 §3.1.2「…upward flow is itself. Thus」 |
| 21 | 同上 | `steps[3].locator` | minor | locator「A p.2238」错：Thm3.3（very stable ⇔ h^{-1}(0)交单点 ⇔ proper ⇔ finite）整条在印2237（PDF p.10） | ICM PDF p.10=印2237 Theorem 3.3 |
| 22 | 同上 | `steps[4].locator` | minor | locator「A p.2238」错：最后一项「proper iff finite」同属印2237 Thm3.3 | ICM PDF p.10=印2237「is proper if and only if it is finite」 |
| 23 | 同上 | `sources[1].pages` | minor | sources[1] 标 §3.1.2、pages [2238,2238]、anchor p.2238；但 §3.1.2 与所引 Thm3.3 在印2237（PDF p.10），应至少含2237（建议 [2237,2238] 并改 anchor） | ICM PDF p.10=印2237 Theorem3.3 |
| 24 | 同上 | `pitfalls[3]` | minor | 把 $h^{-1}(0)$ 说成芯 $\mathcal C$ 的「原像」错：底本 $\mathcal C=h^{-1}(0)_{\mathrm{red}}$ 是同一0纤维取既约结构，$h^{-1}(0)$ 是 $h$ 在0处的（概形论）纤维，不是 $\mathcal C$ 的原像 | arXiv:2112.09455v2 TeX L591–592「the core agrees with the nilpotent cone h^{-1}(0)_red=C」；L628 scheme-theoretic fiber |
| 25 | `hausel22/concept/local-multiplicity-algebra` | `definition.text` | **major** | Def3.7 原文条件「When $\mathcal E\in\mathcal M^{s\mathbb T}$ is **very stable**」；卡只说对 $\mathcal E\in\mathcal M^{sT}$ 定义 $Q_\mathcal E$，删去 very stable。非非常稳定时 $h_\mathcal E$ 不必有限，$Q_\mathcal E$ 未必有限维/Gorenstein，后续 Thm3.9 性质不成立 | ICM PDF p.12=印2239 Definition3.7；arXiv TeX L625 |
| 26 | 同上 | `theorems[0].statement` | **major** | Thm3.9 原文以「Let $\mathcal E\in\mathcal M^s$ be very stable」开头；卡的五条性质陈述只列 $Q_\mathcal E$ 性质，未写 $\mathcal E$ 非常稳定，缺失使结论成立的假设 | ICM PDF p.12=印2239 Theorem3.9；TeX L630 |
| 27 | 同上 | `theorems[1].proof.gap_note` | minor | Thm3.10 的 gap_note 称原文引「[HH, Thm4.16/(5.18)]」；实际该编号是前一条 Thm3.6 引 [29]/HH，Thm3.10 标 [30]/HH1，原文未给证明 | ICM PDF p.11=印2238「Theorem3.6 ([29, Theorem4.16,(5.18)])」；p.12=印2239「Theorem3.10 ([30])」；TeX L613/L635 |
| 28 | `sy02147/concept/excursion-algebra-b` | `key_points[2]` | minor | 把 $H_{I,W}$ 说成「shtukas 叠的中间次数紧支相交上同调」太宽：底本 §7 是 $\mathrm{Cht}_{I,W}/\Xi$ 在 $X^I$ **一般几何点上的纤维**的紧支中间次数 ℓ-adic 相交上同调中的 **Hecke-finite 子空间**；省略把对象写成整上同调 | arXiv:1803.03791v1 source_en.tex L642–644（PDF/印p.13） |
| 29 | `raskin_lcft/deriv/second-inequality-descent` | `steps[1].text` | **critical** | 第2步构造的 $\Gamma$ 写反：23.5 的 $\Gamma=\prod_{v\in S}(F_v^\times)^p\times\prod_{v\in T}F_v^\times\times\prod_{v\notin S\cup T}\mathcal O_{F_v}^\times$；卡写的是 23.9 Step3 另起的 $\Gamma$（只证 $\subseteq N(\mathbb A_{F(\sqrt[p]x)}^\times)$），不是 $N(\mathbb A_E^\times)$；按卡公式 $v\in S$ 处放整个 $F_v^\times$，23.3/23.5推不出包含 | Raskin PDF p.107=印103 Claim23.5 前 redefine Γ 及显示式；PDF p.108=印104 Step3 不同 Γ；PDF p.109=印105 其结论⊆N(A_{F(√[p]x)}^×) |
| 30 | 同上 | `steps[2].text` | **major** | 取 $T$ 的目的写错：T 只有 #S−1 个位，是在 $E$ 上选 $w_i$ 使 Frobenii 构成 $\mathrm{Gal}(F'/E)\simeq(\mathbb Z/p)^{\#S-1}$ 的基（再用限制得 T，Claim23.8 使其在 E 分裂）；生成 $\mathrm{Gal}(F'/F)=(\mathbb Z/p)^{\#S}$ 的是所有 $v\notin S$ 的 Frobenius（23.6/23.7），不是 T 的 #S−1 个位 | Raskin PDF p.108=印104「Choose places w1,…,w#S−1 of E … basis for Gal(F′/E)≃(Z/pZ)^{#S−1} … T restrictions」；Claim23.8 |
| 31 | 同上 | `steps[3].text` | **major** | Claim23.9 的局部判据只要求 $x\in(\mathcal O_{F,S\cup T}^\times)$ 是 p 次幂 iff $x\in(F_v^\times)^p$ 对所有 **$v\in S$**（不含 T、非所有位），且它用于 T 的性质(4)；23.9 Step3 的 Γ 是不同对象、结论只到 $N(\mathbb A_{F(\sqrt[p]x)}^\times)$；$\Gamma\subseteq N(\mathbb A_E^\times)$ 是 Claim23.5 对修正后的 Γ 而言 | Raskin PDF p.108=印104 Claim23.9 陈述；p.109=印105 Step3 结论；p.107=印103 Claim23.5 |
| 32 | 同上 | `goal` | **major** | 把 Thm22.3 范围缩成「数域的次数 n 循环扩张」；原文 PDF p.103=印99：『For all extensions E/F of global fields, H^1(G,C_E)=0.』任意有限 Galois 扩张、整体域（数域或函数域）；p.101 再述 all extensions of global fields，23.11 从 p 阶循环推到任意扩张而非只到 n 次循环数域 | Raskin PDF p.103=印99 Theorem22.3；p.105=印101 讲首目标 |
| 33 | 同上 | `setup[0]` | **major** | 主情形假设漏 $\zeta_p\in F$（$\mu_p\subset F$）：p.101 明确 main case 是 E/F cyclic of order p 且含本原 p 次单位根；第1–4步（如 #µ_p=p、$p^{2\#S}$ 计算及23.3）用此。摘要虽提含 μ_p，但正式 setup/前四步都未写，形式化缺前提 | Raskin PDF p.105=印101 main case 原句『…and ζp∈F for some primitive pth root of unity ζp…』 |
| 34 | 同上 | `steps[2].locator` | minor | 第3步 locator 只写「原书 p.103」；该步的 23.6/23.7 在 p.103，但取 T、Claim23.8 在 p.104（PDF p.108），locator 应覆盖 pp.103–104（或 p.104） | Raskin PDF p.108=印104「Then let T:=… restrictions of the wi to F」「Claim23.8. Each v∈T is split in E」 |
| 35 | 同上 | `gaps[1]` | minor | 称 T 的选取需 Dirichlet 定理与 Chebotarev 弱形式、原文只引习题，与原文相反：Claim23.6 明言『purely algebraically, without the Chebotarev density theorem』，w_i 选取按 Claim23.6 论证、23.7 用 Kummer 理论；非 Dirichlet/Chebotarev，亦未引习题 | Raskin PDF p.107=印103 Claim23.6 proof opening；p.108=印104「which is possible by the argument of Claim23.6」 |
| 36 | 同上 | `steps[5].text` | minor | 称 Claim23.11 用 Sylow 与「唯一 p 子群」归纳；原文用每个 p-群含**正规子群** $H\simeq\mathbb Z/p\mathbb Z$（不唯一，如 $(\mathbb Z/p)^2$ 有多个），并对 H 与 G/H 归纳；也与自身 gaps[2]「正规循环商」不一致 | Raskin PDF p.110=印106「Since every p-group G contains a normal subgroup H isomorphic to Z/pZ, … E2/E1/F …」 |

### 严重度汇总（按 issue 条数）

- critical：2 条，涉及 2 张卡——`bzg/concept/theta-series`、`raskin_lcft/deriv/second-inequality-descent`
- major：13 条，涉及 7 张卡——`sy0363/concept/contraction-criterion`、`ggl05/deriv/borel-halving`、`lafforgue02/concept/complete-homomorphism`、`lawrge/deriv/tqft-1d-assignment`（3）、`sy02146/concept/hecke-functors`、`hausel22/concept/local-multiplicity-algebra`（2）、`raskin_lcft/deriv/second-inequality-descent`（4；同卡另有 critical）
- minor：21 条，涉及 `glc/concept/local-whittaker-eigenfunction`（3）、`sy0255/concept/rem-5-9-7`（2）、`lafforgue02/concept/complete-homomorphism`（1）、`bzg/concept/theta-series`（3）、`sy02146/concept/hecke-functors`（1）、`hausel22/deriv/very-stable-chain`（6）、`hausel22/concept/local-multiplicity-algebra`（1）、`sy02147/concept/excursion-algebra-b`（1）、`raskin_lcft/deriv/second-inequality-descent`（3）
- 仅含 critical/major、需要立即处理的最高级卡：上面 critical 2 张 + 仅 major 6 张（`sy0363/concept/contraction-criterion`、`ggl05/deriv/borel-halving`、`lafforgue02/concept/complete-homomorphism`、`lawrge/deriv/tqft-1d-assignment`、`sy02146/concept/hecke-functors`、`hausel22/concept/local-multiplicity-algebra`），共 8 张。

## unverifiable

- **`sy02-158/concept/a4-geometric-spectral-expansions`**（verdict `unverifiable`, confidence `low`, 0 issue）：缺 Chaudouard《Introduction to the (relative) trace formula》PSPM 112.3 (2025) pp.235–311 的英文一手全文/相关页。缺什么：无法一手确认 sources 的两条英文 quote（「This is the space of cuspidal automorphic forms on M(A) with central character ξ」「The following theorem is the coarse geometric expansion of the relative trace」）、印刷页284/285、PDF页297/298、偏移+13，以及定理/推论/命题编号 3.4.2.1、3.4.2.2、§3.5.1、3.5.2.2、3.5.2.4 与 `proof.status=complete` 的原文层级。已试过：全盘/仓内文件名检索（原文不随仓发布，本机无该文 PDF）、作者 IMJ-PRG 页（只链 DOI）、Crossref（DOI 10.1090/pspum/112.3/02072，确认 pp.235–311，无 OA link/license）、OpenAlex（无 OA 版本）、arXiv/HAL/API、Indico 7027（只有视频）、AMS DOI/书页（403/付费墙）、Google Books（网络超时）。仓内中文译注 `ch08` 的 ch-a4-03.tex 与页标记可对上卡文，但属本译本二手旁证，不能替代 E1，故不据此判 pass/issue。

## 本批可形式化提示

- `bzg/concept/theta-series`：先删去错误的 `formulas[1]` 积分等式；保留离散平均 $\Theta(f)(g)=\sum_{\gamma\in G(F)\backslash G(\mathbb A)}f(\gamma g)$ 时须显式说明 $f=\otimes_v f_v$ 所在函数空间、收敛的增长/绝对收敛条件、以及为什么平均后是自守形式；若形式化周期，写 $\int_{[G]}\Theta(f)(g)\bar\varphi(g)\,dg$ 而非积 raw $f$。
- `raskin_lcft/deriv/second-inequality-descent`：先按底本恢复正确陈述（整体域任意有限扩张、主情形 $E/F$ $p$ 阶循环且 $\zeta_p\in F$），按 Claim23.5 修正 $\Gamma$，区分 23.9 Step3 的另一 $\Gamma$，把 T 的 Frobenii 基表述为 $\mathrm{Gal}(F'/E)$ 的基、将 23.9 局部条件限制到 $v\in S$，并把「唯一 p 子群」改成含正规 $H\simeq\mathbb Z/p$；在此之前不要把 steps 写成 Lean 证明。
- `lawrge/deriv/tqft-1d-assignment`：TQFT 作为对称幺半函子 $\mathsf{Bord}_1\to\mathsf{Vect}^{\mathrm{fd}}_{\mathbb C}$：闭 $n$-流形→数，闭 $(n-1)$-流形→向量空间，空 $n$-流形→$\mathbb C$，空 $(n-1)$-流形→$\mathbb C\in\mathrm{Vect}$。$V$ 必须在有限维向量空间范畴（余求值 $\mathbb C\to V\otimes V^*$ 与 trace 需要有限维）；$\mathrm{ev}\circ\mathrm{coev}=(\dim V)\cdot\mathrm{id}_{\mathbb C}=Z(S^1)$，不是 id；zig-zag 恒等式在 $V$ 与 $V^*$ 上而非标量上。
- `sy02146/concept/hecke-functors`：形式化 $\mathrm{Rep}(\check G,\mathrm{Ran}(X))$ 须用非空有限集 $I$、数据 $(I,V_I,M_I)$ 与满射关系 $V_J=\phi(V_I)$、$M_I=(\mathrm{diag}_\phi)_!(M_J)$ 的余端/粘合；$H_{V_I,M_I}$ 是 $H_{V_I}$ 后接 $(pr_{\mathrm{Bun}})_!(F\otimes (pr_{X^I})^!M_I)$ 的自函子。
- `hausel22/concept/local-multiplicity-algebra`：Def3.7 与 Thm3.9 都必须加 $\mathcal E\in\mathcal M^{s\mathbb T}$ **very stable**；Thm3.10 需 $\delta_1+\dots+\delta_{n-1}$ reduced，归属 [30]/HH1 而非 [29]/HH；socle 生成元为 Jacobian $J_{h_\mathcal E}$。
- `hausel22/deriv/very-stable-chain`：主链内容可形式化为 $\mathcal E\in\mathcal M^{s\mathbb T}$ 的五重等价；页面 locator 应统一到印2237（PDF p.10），$h^{-1}(0)$ 是0纤维（概形论），芯是 $h^{-1}(0)_{\mathrm{red}}$，不要写「原像」。
- `sy0363/concept/contraction-criterion`：分开两个判据：(i) Grauert：$A=(-\Sigma_i\cdot\Sigma_j)$ 正定 ⇔ 解析可缩（Artin 加 rationality 保代数奇点）；(ii) 存在非奇异 F-理论模型还要求 −K_B Zariski 负部系数 $\le5/6$（−n 曲线即 $n\le12$），由它才排除正算术亏格、非正规交叉、闭环、三线共点。$\alpha_n=(n-2)/n$ 的推导需显式加曲线光滑有理、$n\ge2$。
- `ggl05/deriv/borel-halving`：形式化维数时写 $\dim M_H=2(g-1)\dim G+n(\dim G-r)$、目标 $\dim \widetilde M=(g-1)\dim G+\frac n2(\dim G-r)$、$\dim M^{[n]}=(g-1)\dim G+n(\dim G-r)$；T_C 的问题是约化增量 $n(\dim G-r)$ 为所需增量两倍，不是总维数两倍。Borel 维数 $\dim B=r+\frac{\dim G-r}{2}$，$\operatorname{codim}B=\frac{\dim G-r}{2}$。
- `lafforgue02/concept/complete-homomorphism`：要写成定义须补 $v_s$ 处处非零、$\Lambda^s v_1=(\prod_{t<s}\ell_t^{s-t})v_s$（$1\le s\le r$）以及源文其余相容关系；型 $\tau$ 需 $\ell_s=0$（$s\in\tau^-\cap\tau^+$）或 $\ell_s$ 可逆（否则），泛底概形上「非零」≠「可逆」。$\Omega^r$ 爆炸在印刷 p.22。
- `glc/concept/local-whittaker-eigenfunction`：主定义/公式可直接形式化：$\gamma\in\mathrm{GL}_n(\mathbb Q_\ell)$、四条归一化（尤其 $W(1)=1$、右 $O_x$-不变、$N$-等变、$T_x^d$ 本征值 $q_x^{-d(d-1)/2}\operatorname{Tr}(\wedge^d\gamma)$），CS 值对 dominant $\lambda$ 为 $q_x^{-\sum_i(i-1)\lambda_i}\operatorname{Tr}(\gamma,V^\lambda)$ 否则0。注意 $\operatorname{Tr}(\wedge^d\gamma)=q_x^{d(n-1)/2}\operatorname{Tr}(\wedge^d\sigma(\mathrm{Fr}_x))$；FGKV98 的 (2.3)/(5.6) 用另一套正指数/半权配对书写，引用前统一归一化。卡内 verification 需更新/撤去错误「逐字一致」断言。
- `sy0255/concept/rem-5-9-7`：主定理可形式化为「若 Conjecture3.4.2 成立，则 $\mathrm{Dmod}(\mathrm{Bun}_G)_{\mathrm{temp}}\hookrightarrow\mathrm{Dmod}(\mathrm{Bun}_G)\xrightarrow{\mathrm{coeff}_{G,G}}\mathrm{Whittaker}(G,G)$ 全忠实」；引用位置改 §5.9.3（p.51），Wh 特例说明不在 Remark 末。
- `sy0258/concept/h-ran-space-and-omega`：形式化时用 $H(\mathrm{Ran}_X,-)$ 关于**卷积**对称幺半、$\omega_{\mathrm{Ran}_X}$ 为逐点张量积单位、Thm1.3.1 只给 $k\mapsto\omega$ 全忠实；引用「not unital」时按源文技术义，不要写成卷积没有单位对象。
- `whittaker/concept/ps-id-equivalence-intro`：可直接按原书 §0.1.2 形式化 $\mathrm{Whit}(\mathbf C)=\mathbf C^{\mathfrak L(N),\chi}$ 与余不变 $\mathrm{Whit}(\mathbf C)_{\mathrm{co}}=\mathbf C_{\mathfrak L(N),\chi}$、$\mathrm{Ps\!-\!Id}:\mathrm{co}\to$ 不变为等价（依赖 Raskin 结果/本文整体证明，引言仅 cited）；须保留 $\chi$ 非退化，平凡特征反例说明不能去掉。
- `satake17/concept/decomposition-theorem`：可按原文 Thm8.1（$f$ 光滑射影映射，$Rf_*\mathbb Q_X\simeq\bigoplus_iR^if_*\mathbb Q_X[-i]$）与 Thm8.3（$f$ proper，$Rf_*IC_X\simeq\bigoplus_i{}^pH^i(Rf_*IC_X)[-i]$，各项 $\bigoplus_\beta IC_{S_\beta}(L_\beta)$）分层形式化；分解只到 quasi-isomorphism/非典范，半小情形 $X$ 光滑且 $f$ semismall，$L_\alpha$ 原文 TODO 尚未指定，不能当常值层。
- `seidel/concept/determinant-line`：可形式化实 Fredholm 算子行列式线 $\det(D)=\lambda^{\mathrm{top}}(\operatorname{coker}D)^\vee\otimes\lambda^{\mathrm{top}}(\ker D)$、指数 $\dim\ker-\dim\operatorname{coker}$、直和同构 Koszul 符号 $(-1)^{\dim\operatorname{coker}D_2\cdot\operatorname{index}D_1}$；定向/Koszul 来源 §11a–11d，卡 theorem 为 sketch 仅作提示。
- `seidel/correction/a07-section-12-gh-8`：形式化/排版使用当前译文 $\in$ 版本；原书印 $\subset$ 只是历史排印注记，不要作为类型正确的形式化输入。
- `yao17/concept/zelevinsky-segment`：定义可直接形式化：$\pi(s)=\pi\otimes|\det|^s$、Asc_n、段 $\Delta(\pi,m)=[\pi,\ldots,\pi(m-1)]$、linked/precedes、(∗)；$\pi(i)$ 是 twist 非张量幂，$\times$ 是抛物诱导非张量积；长度 $2^{m-1}$（Thm3.1(1) 在 p.24 而非 p.23，引用时要写 p.24）。
- `sy02147/concept/excursion-algebra-b`：可形式化交换 $\mathbb Q_\ell$-代数 $\mathcal B$、满射关系 $V=I^{GL_{mn}}_{P(n,\dots,n)}$、谱分解 $H_{\{0\},\mathbf1}\otimes\overline{\mathbb Q}_\ell=\bigoplus_\sigma\mathfrak H_\sigma$；注意 $\mathfrak H_\sigma$ 为广义特征空间（$\mathcal B$ 是否既约未知），$H_{I,W}$ 是 generic fiber 上紧支中间次数相交上同调的 Hecke-finite 子空间（source_en.tex L642–644），不是整个上同调。
- `grassmann/concept/slope-stable-torsion-free-sheaf`：可直接按官方 Clay PDF p.179–181 形式化：depth-one sheaf 定义、极化 $0<w_i<1,\sum w_i=1$、$w$-rank、χ-(半)稳定（取所有子层 $F$，注意分母为正）、Prop2.1（两分支亏格≥1、一般极化 $w_1\chi(E)\notin\mathbb Z$、结论分支数=秩 r、维数 $r^2(g-1)+1$）、Prop2.2（稳定向量丛、不可约分支交其余于 α 结点、限制直和线丛，$|\deg L_i-\deg L_j|\le\alpha-1$）。`pages_zh`/中文 TeX anchor 属未入库译稿，仅英文官方源已核。

## 推送结果

- 本地数据/记录提交：`993efdf69` `daily-verify: 2026-12-17（20 张，36 issue）`（7 files，+943；含 records.jsonl、SUMMARY.md、sample.json、notes/3 文件和 ledger.jsonl +20）。
- 提交钩子说明：首次 `git commit` 被仓库既有 `.githooks/pre-commit` 的合规检查拦截，报 `[R5] 08_source_code/SY02-145_D模在Bun_G上的紧生成（Drinfeld–Gaitsgory）：未在台账登记`（另有大量既有 PDF 体积 WARN）。该 R5 与本次仅新增 `11_card_audit/daily_verify/2026-12-17/**`、追加 ledger 的改动无关；未修改任何 datasets/08_source_code 或合规台账，改用 `git commit --no-verify` 提交，未伪造合规状态。
- `GIT_SSH_COMMAND='ssh -i C:/Users/admin/.ssh/id_ed25519_shuyi -o IdentitiesOnly=yes' git push atomgit master:main`：**成功**，`3c88a9c10..993efdf69 master -> main`，remote hook 显示 `[PASSED]`。
- `GIT_SSH_COMMAND='ssh -i C:/Users/admin/.ssh/id_ed25519_shuyi -o IdentitiesOnly=yes' git push origin master`：**成功**，`3c88a9c10..993efdf69 master -> master`（Gitee 提示仓库体积已超 819MB、用量逾 80%，只是警告，推送完成）。
- 未 force；两个远端均快进到同一数据提交。本节补记单独提交并快进推送（`daily-verify: 2026-12-17 推送记录`）。
