# ggl35 笔记：局部几何 Langlands 对应与仿射 Kac–Moody 代数

底本：Edward Frenkel、Dennis Gaitsgory，*Local geometric Langlands correspondence and affine Kac–Moody algebras*，arXiv:math/0508382v3（v1 2005-08-20，v2 2005-11-18，v3 2006-07-11），155 页。PDF 页码与印刷页码一致（p001 页脚为 1），本包 `pages` 一律用 PDF 页序。

本包范围：首轮卡片，覆盖 Introduction（p2–13）、Part I–IV 的主线（opers、Miura opers、critical level 表示范畴、主猜想 6.1.1 与主定理 6.3.2、regular opers、Wakimoto 模、Π 与 Π_reg、半无限上同调），附录 §19–§23 只做骨架级扫读。

## 1 骨架

| 部分 | 节 | 页 | 一句话 |
| --- | --- | --- | --- |
| 引言 | 0.1–0.10 | 2–13 | 从经典局部 Langlands 出发，把「表示」换成「带 G((t)) 作用的范畴」C_σ，给出 (0.9) 元猜想与两个主结果 |
| I | §1 Opers | 14 | oper=(F_G,∇,F_B)，∇/F_B 落在开轨道 O；F_H≅ω^ρ̌；B((t))-规范形 (1.7)；Op(D)≅V_can[[t]] |
| I | §2 Singularities | 20 | Op^ordk、Op^RS=Op^ord1、Op^nilp 三层次；Thm 2.6.1 把幂零奇点 oper 等同于 RS-oper |
| I | §3 Miura opers | 27 | 四元组加水平反 Borel 约化；generic Miura≅H-联络 (3.1)；Miura 变换 (3.3)；§3.6 幂零版四对象 |
| I | §4 Groupoids | 37 | IsomOp 形式光滑、(4.4) Ω^1≅isomOp；§4.3 Drinfeld–Sokolov 约化 (4.7)；Op^reg 余各向同性 |
| II | §5 Categories | 47 | ĝ_κ–mod 与 I/I0/I-monodromic 三种可积性；Z_crit≅Fun(Op_ǧ(D×))；nilp 子范畴 |
| II | §6 Main conjecture | 49 | Conj 6.1.1：D^b(ĝ_crit–mod^nilp)^{I0}≅D^b(QCoh(MOp^nilp))；部分可积商版 Main Thm 6.3.2 |
| II | §7 Generalities | 52 | Op^reg⊂Op^nilp⊂Op^RS⊂Op^ordk 与中心商链；诱导模 Ind_{t^k g[[t]]}；Thm 7.4.2 Ω^1(Z)≅isomOp |
| II | §8 Regular opers | 59 | Γ:D_crit(Gr_G)–mod→ĝ_crit–mod 正合忠实；Hecke 范畴与 Γ_Hecke；Thm 8.7.1 全忠实；Thm 8.9.1/8.11.1 |
| II | §9 Proof of 8.11.1 | 68 | 在 ĝ_crit–mod^nilp 中算 Ext，Lemma 9.1.1 化到 Sym^•((ǧ/ň)_{Z^reg}) |
| III | §10 Free field | 71 | βγ 系统与 Heisenberg 的自由场实现；Wakimoto 模的解析侧 |
| III | §11 Wakimoto I | 77 | 用 N−-轨道/特征 ψ 构造 Wakimoto 模 |
| III | §12 Wakimoto II | 80 | 卷积形式与中心特征的计算 |
| III | §13 Critical level | 84 | (13.1) W^w_crit(R)≅Dist^ch⊗R；Prop 13.2.1：λ+ρ 反支配时 Wakimoto≅Verma |
| IV | §14 Π | 89 | Π=Γ(G/B,Ξ) 是 O_0 的大投射模，h0≅End(Π)；Main Thm 14.4.5：R^iHom(Π,M)=0 (i>0) |
| IV | §15 Π_reg | 94 | Π_reg=Π⊗_{Z^nilp}Z^reg；经 Gr_G 的 IC 给出 Thm 15.2.1 与 lifting |
| IV | §16 Proofs | 97 | 把 Thm 15.2.1 归约到 Π 与 M_{w0} 的比较 |
| IV | §17 Proof of 15.2.1 | 100 | 比较 Ext^•(Π_reg,Π_reg) 与 Ext^•(Ξ,Ξ)，用 (17.1)–(17.3) 谱序列 |
| IV | §18 Semi-infinite | 105 | H^{∞/2+•}(n−((t)),tn−[[t]],−⊗Ψ_{−ρ̌})≅Hom(Π,−)（Thm 18.2.1） |
| V | §19 Miscellanea | 110 | 补充事实（含 §19.8 BRST 复形）；§20 群概形在范畴上的作用（§20.2 无穷小平凡作用、§20.4 Harish-Chandra 作用） |
| V | §20–§22 | 120–147 | 群 ind-scheme 上的 D-模（§21）、卷积（§22：把 §20 推广到群 ind-scheme） |
| V | §23 | 148 | 拓扑代数上的范畴 |

## 2 主定理清单

| 编号 | 页 | 一句话 |
| --- | --- | --- |
| Prop 1.3.1 | 17 | B((t)) 作用自由，每个 oper 等价类有唯一规范形 ∇0+p_{-1}dt+v(t)dt，v∈V_can((t)) |
| Thm 2.6.1 | 24 | Op^nilp_g→Op_g(D×) 是函子闭嵌入，且同构到 Op^{RS,̟(−ρ̌)}_g |
| Prop 3.3.1 | 29 | generic Miura oper 的模空间≅H-联络空间 Conn_H(ω^ρ̌) |
| Thm 5.1.1 | 48 | κ≠κ_crit 时 Z_κ(ĝ)=C；κ=κ_crit 时 Z_crit(ĝ)≅Fun(Op_ǧ(D×)) |
| Conj 6.1.1 | 49 | D^b(ĝ_crit–mod^nilp)^{I0}≅D^b(QCoh(MOp^nilp_ǧ)) |
| Thm 6.2.3 [Bez] | 51 | D^b(D(Fl_G)–mod)^{I0}≅D^b(Coh(St_Ǧ/Ǧ)) |
| Thm 6.3.1 [Bez] | 52 | 部分可积商版：fD^b(D(Fl_G)–mod)^{I0}≅D^b(QCoh(Spec(h0)×ẽN_Ǧ/Ǧ)) |
| Main Thm 6.3.2 | 52 | fF: fD^b(ĝ_crit–mod^nilp)^{I0}≅D^b(QCoh(Spec(h0)×Op^nilp_ǧ))，且保 t-结构 |
| Thm 8.4.1 | 61 | Γ:D_crit(Gr_G)–mod→ĝ_crit–mod 正合忠实，经 Γ_ren 分解后全忠实 |
| Thm 8.7.1 | 64 | LΓ_Hecke 在 D^b(D(Gr_G)^{Hecke}_crit–mod) 上全忠实 |
| Thm 8.9.1 | 66 | Ext^•_{D(ĝ_crit–mod^reg)^{G[[t]]}}(V_crit,V_crit)≅Sym^•_{Z^reg_g}(ǧ_{Z^reg_g}) |
| Thm 8.11.1 | 68 | H^•(pt/G)→Ext^•(V_crit,V_crit) 与 Sym^•(ǧ)^Ǧ --τ--> Sym^•(ǧ)^Ǧ 的对应 |
| Prop 13.2.1 | 85 | λ+ρ 反支配时 W^{w0}_{crit,λ}≅M_λ（Verma 模） |
| Main Thm 14.4.5 | 94 | 对 M∈ĝ_crit–mod^{I,m}_nilp，i>0 时 R^iHom_{D^b(ĝ_crit–mod^nilp)^{I0}}(Π,M)=0 |
| Thm 15.2.1 | 96 | 有典范映射 M_{w0,reg}⊗ω_x^{⟨ρ,ρ̌⟩}→L_{w0}，满射且核部分可积，并诱导 Π_reg 一侧的同构 |
| Thm 18.2.1 | 106 | H^{∞/2+•}(n−((t)),tn−[[t]],−⊗Ψ_{−ρ̌})≅Hom(Π,−) 作为 fD^b 上的函子 |

## 3 与已译文献的接口

### 3.1 术语与旧卡（term_index 撞名处理）

`tools/term_index.py check` 初报 4 处撞名，处理原则：本包卡片是「本篇语境下的具体对象」，不兼并旧卡；别名加限定词区分，最终复检 0 处。

| 本包卡 | 旧包卡（撞名别名） | 处理 |
| --- | --- | --- |
| ggl35/concept/critical-level-center | glc/concept/feigin-frenkel-center（Feigin-Frenkel center） | 保留卡片；别名「Feigin-Frenkel center」→「Feigin-Frenkel center (critical level)」。旧卡讲一般定理，本卡专指本篇 Z_crit≅Fun(Op_ǧ(D×)) 与 nilp/reg 中心商链 |
| ggl35/concept/oper | bdh/concept/g-oper-definition（oper） | 保留卡片；别名「oper」「g-oper」→「oper (on the formal disc)」「affine oper」。两卡互为外部依据，本卡加奇异点层次的规范形与 V_can 描述 |
| ggl35/concept/semi-infinite-cohomology | glc/concept/drinfeld-sokolov-reduction（半无限上同调作别名） | 保留卡片；别名限定为「semi-infinite cohomology (Feigin complex)」。旧卡别名指 DS 约化用到的复形，本卡指 §18 的 H^{∞/2+•} 与 Hom(Π,−) 的同构 |
| ggl35/concept/thickened-steinberg | satake17/concept/springer-resolution（Steinberg variety） | 保留卡片；别名「Steinberg variety」→「thickened Steinberg variety」。本卡是 ãg×_g ãN 的加厚（非约化）版本，不是经典 Springer 纤维的 Steinberg 簇 |

另：`ggl35/concept/hecke-eigensheaf-category` 原带别名「Hecke category」，与 lawrge/concept/hecke-category 撞名且语义不同（本卡是 critical level 的 Hecke 特征层范畴），已删去该别名。

### 3.2 可复用记号

- 全篇 g 单、伴随型；ǧ 为其 Langlands 对偶；G 与 Ğ 对应。
- Z_g≅Fun(Op_ǧ(D×))，商链 Z_g↠Z^ordk_g↠Z^RS_g↠Z^nilp_g↠Z^reg_g（p52–53）。
- 三类约化：Op^reg⊂Op^nilp⊂Op^RS=Op^ord1⊂Op^ordk。
- 三类可积性：I-integrable ⊂ I0-integrable，I-monodromic 更大；partially integrable 是 Serre 子范畴（p52）。

### 3.3 与库内已译篇的对照

TASK.md 点名的 01/02/06/11/16/23/28/36 在本库尚无产出（`out/` 下目前只有 22 个其他包），无法逐篇对照；下面是与已存在的相邻篇的接口。

| 篇 | 题目/作者 | 接口点 |
| --- | --- | --- |
| 12_ggl12 | Witten，*Fivebranes and Knots* | 只作格式与卡密度的参照，无内容依赖 |
| 15_ggl15 | Kapustin–Saulina，*The Algebra of Wilson–'t Hooft Operators* | 对偶群的表示与 Hecke 作用，对应本篇 §0.3 的 (0.4)/(0.5) |
| 17_ggl17 | Tan，*Quasi-Topological Gauged Sigma Models…* | 复述 opers 参数化的临界层代数与 Wakimoto 模，与 Thm 5.1.1、§13 一致 |
| 18_ggl18 | Tan，*Gauging Spacetime Symmetries…* | 临界层经典 W-代数与自由场实现，对应本篇 §10–§13 |
| 24_ggl24 | Teschner，*Quantization of the Hitchin moduli spaces…* | Hitchin 空间/opers 的量子化，对应本篇 §1.5 的 Hitchin 滤过 |
| 26_ggl26 | Kapustin–Setter–Vyas，*Surface operators…and Langlands duality* | 谱曲线/oper 与 Langlands 对偶，对应本篇 §2 的奇异点分类 |
| 数据集旧卡 | bdh/concept/g-oper-definition、glc/concept/feigin-frenkel-center、satake17/concept/springer-resolution | 撞名处理见 3.1；bdh 的 oper 定义是本篇 §1.1 的独立出处 |

## 4. 核对与勘误

### 4.1 XREF 五项回填

| 项 | 检查内容 | 结论 |
| --- | --- | --- |
| ① 主定理陈述与符号 | Main Thm 6.3.2 在 p52 的导出范畴版与 p89 的阿贝尔版（fĝ_crit–mod^{I,m}_nilp≅QCoh(Spec(h0)×Op^nilp_ǧ)）目标项一致；Conj 6.1.1 与 6.3.2 的差别仅在是否取部分可积商 | 一致，两处都入 main-conjecture 卡 |
| ② 关键公式的系数/符号/指数 | (1.7) v∈V_can⊗R((t))；(2.5)/(2.6) q(t)/t 的留数∈n；(3.1) φ_ı 的典范平凡化；(8.4)/(8.5) Sym^•_{Z^reg}(ǧ_{Z^reg})；(13.1) Dist^ch⊗R；Thm 15.2.1 的 ω_x^{⟨ρ,ρ̌⟩} twist | 与 v3 tex 逐条对过；twist 一项 v1 缺、v3 补（见 4.3） |
| ③ 命题编号与交叉引用 | p49 Lemma 5.2.1「will be established in Sect. 7.7」；p52「see Sect. 22」；p110 §20/§22 分工；Thm 15.2.1 的证明在 §17、Main Thm 14.4.5 的证明在 §16/§17 | 全部核过；§22 一条原疑错引，已排除（4.3） |
| ④ 数值/维数一致性 | h0 是长度 |W| 的幂零代数（p52）；Op_g(D)≅V_can[[t]] 与 dim V_can=dim g−dim h 相容；F_H≅ω_X^{ρ̌}（Lemma 1.1.1） | 无矛盾 |
| ⑤ 记号前后定义 | txt 抽取把 ĝ_crit 印成 bg_crit、把 ň 印成 bn，属 OCR；Z^nilp 与 Op^nilp 的下标 n 统一；I0 与 I 的包含关系 | 卡片统一用 ĝ_crit/ň，不沿用抽取误形 |

### 4.2 外部来源

| # | 来源 | 位置 | 复述/被引用的内容 | 与本篇一致性 |
| --- | --- | --- | --- | --- |
| 1 | Beilinson–Drinfeld，*Quantization of Hitchin's integrable system and Hecke eigensheaves* | §3.1、§4.3–4.4、§5.5–5.6 | opers 的定义与唯一规范形；正则奇点 oper 的延拓；Γ(Gr_G,F_V)≅V_crit⊗_{Z^reg}V_{Z^reg} | 一致；本篇 §1.3、§2.2、§8.4 直接引用 [BD1] 的编号 |
| 2 | Frenkel，*Lectures on the Langlands Program and Conformal Field Theory*（hep-th/0512172） | §8.2（中心）、§8.5（自由场实现）、§9（局部几何 Langlands） | 中心≅Fun(Op_{^L g}(D))；Wakimoto/free field realization 的构造；局部猜想中「范畴代替表示」 | 一致；与本篇 Thm 5.1.1、§10–13、§0 同型 |
| 3 | Frenkel，*Wakimoto modules, opers and the center at the critical level*（Adv. Math. 195, 2005） | Prop 6.3、Remark 6.4、Prop 10.4 | λ+ρ 反支配时 Wakimoto≅Verma；generic Miura≅H-联络 | 一致；本篇 Prop 13.2.1、Prop 3.3.1 分别标注引自 [F] |
| 4 | Bezrukavnikov，*Kac–Moody algebras and geometric Langlands*（tamely ramified 情形） | 关于 D(Fl_G)–mod^{I0} 与 St_Ǧ/Ǧ 上凝聚层的等价 | 本篇 Thm 6.2.3、Thm 6.3.1 以 [Bez] 为黑箱引用 | 一致（未独立验证其证明） |
| 5 | 库内旧卡 ggl17/concept/oper-parametrized-critical-algebra、ggl17/concept/wakimoto-critical-level、ggl18/concept/classical-w-algebra-critical-level | 卡片 | oper 参数化的临界层代数；临界层 Wakimoto 模；自由场实现 | 一致；撞名处理见 3.1 |

### 4.3 勘误

本轮 `errata.tsv` 只有表头，0 条数据行：**本稿未发现笔误**。逐条核对后没有发现达到「两处独立出处冲突」的笔误；下面两条候选都排除，另记 v1→v3 的作者修版（因底本即 v3，不算勘误）。

**候选 1（排除）：p52 的「see Sect. 22, where the latter notion is introduced」。** 初看像是错引 §20（Harish-Chandra 作用在 §20.4 引入，p48 也引 §20.4）。核对 p110 原文：「In Sect. 20 we introduce the notion of action of a group-scheme on an abelian category」「In Sect. 22 we generalize the discussion of Sect. 20 to the case of group ind-schemes」；而 p52 该处的群是 G((t))，属群 ind-scheme，正属 §22 的范围。故引用正确，不记勘误。

**候选 2（排除）：p95 的「Gr_G^{ρ̌}−Gr_G^{ρ̌}」上下同标。** 从 txt 看像笔误，查 v3 源码该处为 `$\ol\Gr_G{}^{\check\rho}-\Gr_G^{\check\rho}$`，即闭包减轨道，txt 抽取丢了上划线（`\ol`），原文无误。

**v1→v3 的作者修版（5 处，均已在底本 v3 中订正，故不入 errata）：**

1. Thm 15.2.1 的映射由 M_{w0}→ 补成 M_{w0}⊗ω_x^{⟨ρ,ρ̌⟩}→（两处）；卡片按 v3 带 twist 写法。
2. Wakimoto 模的 twist 由 t^{λ̌}⋆ 改为 t^{w_0(λ̌)}⋆。
3. §3.6 的过滤项由 (F^j/F^{j−1})_{ω_D^{ρ̌}} 改为 F^j/F^{j−1}⊗ω_D^{⟨λ,ρ̌⟩}。
4. 仿射 Weyl 群的迁移条件由 b_k=⟨μ̂_k+ρ_aff,ά_aff,k⟩ 改写为 b_k·(α_aff,k,α_aff,k)=2·(α_aff,k,μ̂_k+ρ_aff)。
5. §20 的 Φ 由 C((g,K)mod)→C(g mod)^K 改为 C(g mod)^H→C((g,H)mod)，并把 [1] 里的 𝔰𝔨 改为 𝔥。

做法：下载 arXiv 源码（v1 `external/v1/paper.tex`，v3 `external/v3/paper.tex`）按空行切段、压缩空白后比对，得 235 个段落级 hunk（行级 387 个，多为换行重排）；其中含数字变化的 29 个 hunk 逐一人工核过，只有上述 5 处是内容修补，其余是记号统一（如 `\Op(\D^\times)`→`\on{Op}_{\fg}(\D^\times)`、`\cdot/H`→`\on{pt}/H`）。

高置信笔误：0 条。辅助依据：全文无未解析的 `??` 引用；抽查的式号与所在页一致（(1.7) p17–18、(2.5) p24–26、(8.4) p66、(13.1) p84–85、(15.1) p95、(17.1) p100）。

## 5 不懂/遗留

1. **Thm 2.6.1 证明第一步的函数性**：Deligne 延拓的唯一性（正则奇点 + 解析意义的单幂幺 monodromy）只在 C-点层面理解，没在 R-族上逐条核。
2. **§17 的谱序列**：(17.1)–(17.3) 三条谱序列的收敛与 h0-Koszul 复形的匹配只按陈述记，未复算。
3. **§18 的归一化**：半无限上同调的 ∞/2 平移、Ψ_{λ̌} 的 ψ-扭化符号与 [Fe] 的约定是否逐字一致，未核原文献。
4. **附录 §19–§23**：只扫了小标题（§19.8 BRST 复形、§20.2 无穷小平凡作用、§22 卷积），未细读证明。
5. **Thm 8.11.1 的 τ**：Sym^•(ǧ)^Ǧ→Sym^•(ǧ)^Ǧ 与 H^•(pt/G) 生成元的显式对应没展开。
6. **h0 的结构**：只用「长度 |W|、≅End(Π)、≅H(Ğ/B̌)」，未给出显式代数描述。
7. **§10–§12 的自由场计算**：βγ 系统的算子细节未逐步核，只取 §13 的结论与 Prop 13.2.1。
