# 篇二笔记：Wee Teck Gan, *Explicit constructions of automorphic forms: theta correspondence and automorphic descent*

- 作者：Wee Teck Gan
- 底本：*The Langlands Program III: Periods, L-Functions, and the Relative Trace Formula*, PSPM 112.3 (2025)
- 印刷页：139–200；PDF 页：152–213（偏移 +13）
- 写作范围：§2 轨道（全集卡片 `track: "§2"`），slug 前缀 `a2-`

## 1. 结构图

| 节 | 印刷页 | 内容 |
|---|---|---|
| §1 Introduction | 140–142 | theta 对应的历史、在 Langlands 纲领中的位置、全文路线图 |
| §2 The main players | 142–145 | 2.1 约化对偶对；2.2 元辛群；2.3 Weil 表示；2.4 Schrödinger 模型；2.5 theta 函数；2.6 元辛覆盖的分裂 |
| §3 The problems | 145–147 | 3.1 局部限制问题（光滑与 L²）；3.2 整体 theta 提升 |
| §4 Some local results | 147–150 | 4.1 Howe 对偶；4.2 进一步问题；4.3 Rallis 塔；4.4 守恒与二分；4.5 大/小 theta |
| §5 A basic tool: the doubling seesaw | 150–153 | 5.1 seesaw 对与恒等式；5.2 doubling seesaw；5.3 Howe 对偶证明草；5.4 Θ(1)；5.5 Mackey 理论；5.6 等秩二分 |
| §6 The doubling zeta integral | 153–156 | 6.1 局部 doubling zeta 积分；6.2 与 epsilon 二分；6.3 稳定范围与酉性；6.4 L² 问题 |
| §7 Global results | 156–160 | 7.1 整体 theta 提升；7.2 与局部提升相容；7.3 整体 Rallis 塔；7.4 Rallis 内积；7.5 Siegel–Weil；7.6 整体 doubling zeta 积分 |
| §8 Contact with the Langlands program | 160–165 | 8.1 未分歧提升；8.2 A-参数与 Adams 猜想；8.3 应用；8.4–8.10 Chen–Zou、J.S. Li 不等式与齐性 |
| §9 Exceptional theta correspondence | 165–171 | 9.1 例外对偶对；9.2 极小表示；9.3 Howe 对偶；9.4 周期转移；9.5 周期乒乓；9.6 Howe 对偶证明草；9.7 应用 |
| §10 Theta correspondence and the relative Langlands program | 171–174 | 10.1 相对 Langlands；10.2 SV 猜想回答；10.3 超曲面例；10.4 theta 的位置 |
| §11 Hamiltonian G-varieties and quantizations | 175–180 | 11.1 辛流形；11.2 矩映射；11.3 例；11.4 辛约化；11.5 量子化；11.6–11.9 例、矩映射、约化、theta |
| §12 An extended relative Langlands program | 180–182 | 12.1 扩展 RLP；12.2 对偶 Hamiltonian 簇；12.3 重访 theta（Gross–Prasad） |
| §13 Theta correspondence and relative functoriality | 182–186 | 13.1 O(L⊥)-周期；13.2 测试函数空间；13.3 转移；13.4 基本函数/基本引理；13.5 相对特征恒等式；13.6 其他例 |
| §14 Automorphic descent | 187–191 | 14.1 思想；14.2 GRS 下降；14.3 Rankin–Selberg 动机；14.4 Jiang–Zhang 扭曲下降；14.5 另一 Rankin–Selberg 积分；14.6 与非缓增 GGP |
| §15 Generalized doubling and double descent | 191–194 | 15.1 广义 doubling；15.2 函子提升；15.3 double descent |
| References | 195–200 | 文献表（未写卡） |

## 2. 编号条目清单

| 编号 | 印刷页 | 一句话 |
|---|---|---|
| Proposition 4.1 (Finiteness) | 147 | 对任意 π∈Irr(O(V))，Θ(π) 有限长；相关 Hom 空间有限维 |
| Theorem 4.2 (Howe duality theorem) | 147–148 | Θ(π) 有唯一不可约商 θ(π)；θ 在非零像上单射 |
| Proposition 4.3 | 149 | 首现指数 r₀^± 存在且 ≤dim V；塔性质；超尖点首现层不可约超尖点；尖点支集相容 |
| Theorem 4.4 (Conservation relation) | 149 | 两个塔的首现指数之和 = dim V（对 σ 则为 dim W） |
| Corollary 4.5 (Dichotomy) | 149 | dim W⁺+dim W⁻=2dim V 时两个提升恰一个非零 |
| Theorem 4.6 | 150 | 离散系列/缓增/阿基米德稳定范围内 Θ(π)=θ(π) 的已知情形 |
| Theorem 5.1 (Epsilon dichotomy) | 153 | θ_{W,V^ε,ψ}(σ)≠0 当且仅当 ε=z_ψ(σ)ε(½,σ,ψ) |
| Theorem 6.1 | 155–156 | Sakellaridis：Ω 的酉内积按 Sp(W) Plancherel 测度分解，J_σ 由 local doubling zeta 积分给出；谱支集在缓增对偶 |
| Proposition 7.1 | 157 | 若 Θ(σ)⊂A₂(O(V)) 非零，则 Θ(σ)≅θ^abs(σ)，特别地不可约 |
| Proposition 7.2 | 157 | 整体 Rallis 塔：首现层 cusp、之后非 cusp、r≥dim W 时平方可积 |
| Theorem 7.3 | 157–158 | 整体首现层不可约尖点且 theta 送回 Sp(W) 得 σ；之后各层与非零尖点形式正交 |
| Theorem 7.4 | 159–160 | Rallis 内积公式与 theta 提升非零的局部-整体判据 |
| Theorem 8.1 | 161 | 未分歧 theta 对应的 Hecke 代数满同态与 Satake 参数显式 f* |
| Conjecture 8.2 (Adams) | 162 | 整体 theta 提升的 A-参数为 Ψ⊕S^{dim V−dim W−1} |
| Theorem 8.3 | 163 | J.S. Li：稳定范围内 L²([Sp(W)]) 含 θ^abs 的直积分 |
| Corollary 8.4 | 164 | m₂(π)≤m₂(θ^abs(π))≤m(θ^abs(π))≤m(π) |
| Theorem 8.5 | 164 | Chen–Zou：非拟分裂偶正交群的 A₂ 按椭圆 A-参数分解（弱函子提升） |
| Proposition 8.6 | 165 | J.S. Li 不等式取等条件：ψ tempered，或 V 的 Witt 指数 0/1 |
| Theorem 8.7 | 165 | tempered ψ 时 A_ψ 符合 Arthur 猜想；k-rank≤1 时 Arthur 猜想成立 |
| Question (p.165) | 165 | 是否总有 m₂(π)=m₂(θ^abs(π))=m(θ^abs(π))=m(π) |
| Definition 13.1 | 184 | 测试函数的对应（transfer） |
| Definition 13.2 | 185 | 基本函数 f₀=p(Φ₀)、φ₀=q(Φ₀) |
| Lemma 13.3 | 185 | 基本函数 f₀ 与 φ₀ 对应 |
| Lemma 13.4 | 185 | f·φ₀ 对应 λ(f)·f₀ |
| Theorem 13.5 | 186 | 相对特征恒等式 B_{σ,ℓ}∘t=B_{θ(σ),f(ℓ)} |
| Theorem 14.1 | 188 | Bessel 下降 D(Π) 非零不可约尖点，是近等价类中唯一全局 generic 成员 |
| Theorem 15.1 | 193 | 每个经典群的尖点表示都有到相应 GL 的弱函子提升 |
| Theorem 15.2 | 194 | double descent DD(Π) 尖点，且其不可约组成由 σ₁≅σ₂ 且 Π 为弱提升刻画 |

未编号但重要的公式/构造：(9.1)–(9.2) 周期转移；(13.1)–(13.2) 测试函数图；(14.1) Bessel–Fourier 系数、(14.2) 扭曲 L-函数积分；(7.1) Rallis 内积展开；§10.2 的 SV 猜想 (a)–(d)；(§15.1) 广义 doubling zeta 积分。

## 3. 本篇卡片清单（15 张：13 概念 + 2 推导）

| slug | 类型 | 标题 | 印刷页 | 一句话 |
|---|---|---|---|---|
| `a2-theta-setup` | concept | Theta 对应的主角与基本问题 | 142–147 | 对偶对、Weil 表示、局部/整体 theta 提升与四问 |
| `a2-howe-duality` | concept | Howe 对偶定理 | 147–148 | 有限性、唯一不可约商、小 theta 提升单射 |
| `a2-rallis-tower` | concept | Rallis 塔与首现 | 148–150 | Witt 塔、首现指数、塔性质、稳定范围 |
| `a2-conservation-dichotomy` | concept | 守恒关系与二分 | 149–153 | 首现指数求和、二分、epsilon 二分 |
| `a2-doubling-zeta` | concept | Doubling 构造与 zeta 积分 | 150–156 | seesaw、doubling seesaw、局部 zeta 积分、L² 谱分解 |
| `a2-adams-conjecture` | concept | Adams 猜想与 A-参数 | 160–165 | 未分歧提升、Adams 猜想、Chen–Zou |
| `a2-exceptional-theta` | concept | 例外 theta 对应 | 165–171 | 例外对偶对、极小表示、周期转移与乒乓 |
| `a2-theta-relative-langlands` | concept | Theta 对应与相对 Langlands | 171–174 | SV 球簇对偶数据；theta 不在球簇框架但同属自然模问题 |
| `a2-hamiltonian-quantization` | concept | Hamiltonian 簇与量子化 | 175–180 | 矩映射、辛约化、量子化与 theta 的对应 |
| `a2-extended-rlp` | concept | 扩展的相对 Langlands 纲领 | 180–182 | 对偶 Hamiltonian 簇；theta 的对偶是 Gross–Prasad |
| `a2-relative-functoriality` | concept | Theta 对应与相对函子性 | 182–186 | O(L⊥)-周期、测试函数转移、相对特征恒等式 |
| `a2-automorphic-descent` | concept | 自守下降 | 187–191 | GRS 下降与 Jiang–Zhang 扭曲下降 |
| `a2-generalized-doubling` | concept | 广义 doubling 与 double descent | 191–194 | 广义 zeta 积分、弱函子提升、Ginzburg–Soudry 双下降 |
| `a2-rallis-inner-product` | derivation | Rallis 内积公式 | 158–160 | 由 seesaw、Siegel–Weil 与全局 zeta 积分推出 Theorem 7.4 及非零判据 |
| `a2-automorphic-descent-rankin-selberg` | derivation | 自守下降的 Rankin–Selberg 机理 | 188–189 | 由 L(s+½,Π×σ) 的极点说明 D(Π) 的组成 |

## 4. 术语对照

| 英文 | 中文（正式/暂译） |
|---|---|
| theta correspondence | theta 对应（theta 保持原文） |
| reductive dual pair | 约化对偶对 |
| metaplectic group / cover | 元辛群 / 元辛覆盖（暂译，亦作辛双覆盖） |
| Weil representation | Weil 表示（韦伊表示，暂译） |
| big theta lift / small theta lift | 大 theta 提升 / 小 theta 提升 |
| first occurrence | 首现（首现指数） |
| tower property | 塔性质 |
| stable range | 稳定范围 |
| conservation relation | 守恒关系 |
| dichotomy / epsilon dichotomy | 二分 / epsilon 二分 |
| doubling seesaw | doubling seesaw（倍增跷跷板，暂译） |
| doubling zeta integral | doubling zeta 积分（倍增 zeta 积分，暂译） |
| Seesaw identity | seesaw 恒等式 |
| Siegel–Weil formula | Siegel–Weil 公式（西格尔–韦伊公式） |
| Rallis inner product formula | Rallis 内积公式（拉利斯内积公式） |
| spherical variety | 球簇 |
| Hamiltonian G-variety | 哈密顿 G-簇 |
| moment map | 矩映射（动量映射） |
| symplectic reduction | 辛约化 |
| quantization | 量子化 |
| minimal representation | 极小表示 |
| period transfer / period ping-pong | 周期转移 / 周期乒乓（暂译） |
| automorphic descent | 自守下降 |
| Bessel descent | Bessel 下降（贝塞尔下降） |
| twisted automorphic descent | 扭曲自守下降 |
| generalized doubling | 广义 doubling（广义倍增，暂译） |
| Speh representation | Speh 表示 |
| double descent | 双下降（double descent） |
| weak functorial lift | 弱函子提升 |
| A-parameter | A-参数 |
| relative functoriality | 相对函子性 |
| relative character | 相对特征 |
| fundamental lemma | 基本引理 |

## 5. 存疑、勘误与未覆盖

### 5.1 底本疑似排印错（按页面观察）
- p.142 (§2.2) “theta correapondence”应为 “theta correspondence”；p.143 “unitairizable”；p.146 “unitairizable”“equivairant”；p.145 “sympelctic”等小排印错误。
- p.149 (§4.4) “conjecure”应为 “conjecture”（本卡引文按页面原样保留）。
- p.162 Conjecture 8.2 标题 “Adam's conjecuture”应为 “Adams' conjecture”。
- p.157 Proposition 7.2 用 σ 表述，但 (ii) 写成 Θ_{V_r,W,ψ}(π)；(iii) 写成 Θ_{V_{r0},W,ψ}(σ)⊂A₂(O(V_r))，其中下标 r0 与 r 不一致；p.157–158 Theorem 7.3(ii) 也用 π 代 σ。疑为笔误。
- p.161 Theorem 8.1(a) “Irr(O(V ) × Sp(W) is a quotient”缺右括号。
- p.167 §9.3 “archiemdean”；p.174 §10.4 “multipliciry-free”及标题 “theta correspondonce”；p.175 “defomration”；p.189 “Sourdry” 等。
- p.184 (§13.3) 复合映射写作 C_c^∞(V) \xrightarrow{q} S(N,ψ\SL2)，按 §13.2 的定义 q 是到 C_c^∞(X) 的限制映射、p 才是到 S(N,ψ\SL2) 的映射，疑将 p 误排为 q；卡片按实际定义使用 p。
- p.168 §9.4 公式 (9.1) 中第二个等号写作 Hom_G(Ω_{H',μ},π)，而 (9.2) 及后续用 Ω^H' 类记法；仅记法不统一，不影响内容。

### 5.2 存疑/需要读者注意的表述
- §7.4–§7.6 的分析（含 Theorem 7.4）原文自称 informal discussion；theta 积分与 Eisenstein 级数的正则化、Siegel–Weil 的第二项恒等式细节须以 [GQT14] 为准。
- Theorem 6.1 的源页面跨印刷页 155–156；本卡 `sources` 首条用 p.155，陈述覆盖两页。
- §11、§12 被原作者明确称为 heuristic/philosophical；卡片已将相关断言记为 remark 或 conjecture，未升格为定理。
- Conjecture 8.2、SV 猜想、§12 的对偶数据均为猜想性陈述，卡片 `proof.status` 记为 none。

### 5.3 未覆盖内容
- 参考文献（pp.195–200）未逐条写卡。
- 作者在 Introduction 中明确未讨论的课题：阿基米德 theta 对应的大部分、Lysenko 的几何 theta 对应、Kudla–Millson 几何 theta 提升、Borcherds 奇异 theta 提升；以及 Chao Li / Wei Zhang 讲座中的算术 theta 对应。
- §8.9–8.10 中取等条件的详细讨论、§9.5 周期乒乓的全部计算、§11 量子化的严格化、§13.6 的其他相对函子性实例（PGL₂×F₄、PGL₃²×PGSO₈、GL₃³）、§14.5–14.6 的扭曲 Rankin–Selberg 细节与非缓增 GGP 仅作概述或未单独展开。
- 各引用结果的原始证明（[H89,Wald90,GT16,GSu17,SZ15,GS21,GRS11,JZ20,CFGK19,GiSo21] 等）未在本文中给出，卡片以 `cited` 或 `sketch` 标注。

## 6. 复核记录

- 2026-12-15 | sy02-158/concept/a2-adams-conjecture | Conjecture 8.2 的 gap_note 中“Muić”改为“Mœglin”（局部 Adams 猜想由 Mœglin 启动、Bakić–Hanzer 完成，p.162）。
- 2026-12-15 | sy02-158/concept/a2-automorphic-descent | 修正 summary/question 把 $\Pi=\Pi_1\times\cdots\times\Pi_r$ 说成“尖点表示”：它是尖点表示的抛物诱导；p.187–188。
- 2026-12-15 | sy02-158/deriv/a2-automorphic-descent-rankin-selberg | setup 补上 $\Pi_i$ 为 symplectic type（$L(s,\Pi_i,\wedge^2)$ 在 $s=1$ 有极点）与 $\sum_i d_i=2n$（p.187）。
- 2026-12-15 | a2 全部卡（术语统一） | 依 TERMS.tsv：未分歧→非分歧、tempered→缓增、Eisenstein→艾森斯坦；未改 slug/引文。
