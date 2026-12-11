# agent-d：第 16–20 张外部核验（2026-12-11）

> 只记录，未修改 `datasets/**`。一手源：`/tmp/dvsrc/`、`/tmp/bchn/`（arXiv:2302.00039v1）、`/tmp/w15.txt`（arXiv:1506.04293v3）、Sandvik `fulltext.txt`。
> 页码口径逐卡写在 `notes`。

## 16. sy02-31/concept/constructible-vs-coherent
verdict: issue
confidence: high
path: datasets/sy02-31/cards/concepts/constructible-vs-coherent.json
checks:
- [A/definition] issue — `definition.text` 说"在 Langlands 参数空间（固定无穷小特征）上取 $G$-等变可构造层"；一手源说 L-包由**参数中心化子的分量群**的不可约表示、即不可约等变局部系统参数化（arXiv:2302.00039v1 p.3 = 书 p.423）。$G(K)$ 不作用在 Langlands 参数空间上，等变群不是 $G$；卡自己 theorem 1 的 `proof.steps[1]` 又只写"参数轨道上的不可约等变局部系统"，前后不一致。
- [A/theorem] ok — 两条 cited 定理的骨架与源一致：Vogan 猜想（Grothendieck 群层面、固定中心特征、纯内型）见 p.3；阿基米德情形归 ABV/Soergel 见 p.1 摘要；凝聚形式（Fargues [Fa16]、Zhu、Hellmann [He20]、FS21 的"自守→伽罗瓦"方向、扭量线驯顺几何 Langlands [BN07,BN10b]）见书 p.425（arXiv p.5）。卡把两者都标 `cited`，没有把猜想写成定理。
- [A/formula] ok — `formulas[1]` 与源 p.2–3 逐字一致：`Hf = C[B(Fq)\G(Fq)/B(Fq)] = End_{G(Fq)}(C[G(Fq)/B(Fq)])`，且 `Hf ≅ End_{N/G}(S)`、`S = μ_* C_{Ñ/G}[dim(G/B)]`；`formulas[2]` 的 `k[u] ≃ H^*_{S^1}(pt) ≃ H^*(CP^∞)` 见 p.7。
- [B/sources] ok — 三条 quote 都能在 arXiv 全文逐字定位：quote1 在 p.1（摘要）、quote2 在 p.2、quote3 在 p.7。印刷页 421/422/427 = arXiv 印刷页 1/2/7（书页 = arXiv 页 + 420），与 quote 所在页一一对应，页码没有漂移。
- [B/sources] unverifiable — `pdf_pages` 434/435/440（= 印刷页 + 13）取决于正式出版 PDF 的偏移；arXiv 版不带书 PDF 页码，无法核。
- [C/internal] ok — related 4 条（loop-space / koszul-duality / soergel-conjecture / z1-parameter-space）均存在；summary 说"可构造侧是凝聚侧某个满子范畴沿圆作用形变时的一般纤维"与 definition（$u=0$ 凝聚、$u\neq0$ 可构造）一致；pitfall[2]（$u=0$ 只给 $S^1$-不变凝聚满子范畴，不是可构造侧本身）与正文不冲突。
- [C/internal] ok — key_points[4] "把 $u$ 取逆（周期循环层）则两个极限被等同起来"经查是有源的：p.27–28 说 Koszul 对偶下 `C ⊗k k[u,u^{-1}] ≃ D ⊗k k[u,u^{-1}]`（"underlying categories C, D need not be equivalent, but their 2-periodic versions ... are identified"），不判 issue。
issues:
- severity: minor | aspect: definition | field: definition.text
  card_says: `上取 $G$-等变可构造层`
  problem: 参数空间上的等变群写成了 $G$。一手源（arXiv:2302.00039v1 p.3 = 书 p.423）只说 L-包由"参数中心化子的分量群"的不可约表示、即不可约**等变局部系统**参数化；$G(K)$ 不作用在参数空间上（作用的是 $\check G$ 的共轭与中心化子分量群）。卡自身 theorem 1 的 `proof.steps[1]` 也写"参数轨道上的不可约等变局部系统"，未提 $G$，与 definition 打架，形式化时会给出错误的等变群。
  should_be: 改为"取等变可构造层（等变局部系统，等变群为参数中心化子的分量群 / $\check G$-共轭）"，或直接删去"$G$-"。
  evidence: kind=txt, ref=arXiv:2302.00039v1 p.3（书 p.423）L134-137, quote="irreducible equivariant local systems"
  evidence: kind=txt, ref=arXiv:2302.00039v1 p.3（书 p.423）L135, quote="of the centralizer of the corresponding Langlands parameter"
  quote_grep: `grep -F -c "irreducible equivariant local systems" /tmp/bchn/all.txt` → 1（OK）；`grep -F -c "of the centralizer of the corresponding Langlands parameter" /tmp/bchn/all.txt` → 1（OK）
unverifiable_aspects: ["pdf_pages 434/435/440 的书 PDF 偏移（需正式出版 PDF）", "参考文献 [Vo93, ABV92, So01, Lu95b, Sol18, Sol19, Fa16, Zhu25, He20, FS21, BN07, BN10b] 的条目本身未逐条核对"]
notes: 页码口径：arXiv:2302.00039v1 自带书页眉（"CIRCLE ACTIONS AND LOCAL LANGLANDS 3/5/7"），书页 = arXiv 页 + 420；据此 421/422/427 全部对上。卡记 `pdf_pages` = 印刷页 + 13 是书 PDF 口径，无法核。本地 `08_source_code/SY02-31_.../源码/chunks/ch-a5-01.tex` 只有中文译注，无英文底本，故改走 arXiv；quote 的英文与 arXiv 逐字一致（quote3 原文在 "nat- ⏎ urally" 处断词，属排版连字符，不算改词）。
formalization_notes:
- 可直接形式化的是两条 `cited` 定理的骨架；`definition.text` 里的等变群必须先改对（分量群），否则 Lean 命题的等变对象类型会错。
- `u` 的类型要显式：$k[u]\simeq H^*_{S^1}(\mathrm{pt})$ 带 $|u|=2$，形变是 $k[u]$-线性范畴；"两个极限"要写成 $u\mapsto0$ 的纤维与 $u\neq0$ 的局部化，不能写成等式。

## 17. csw/concept/polarization
verdict: unverifiable
confidence: low
path: datasets/csw/cards/concepts/polarization.json
checks:
- [A/definition] unverifiable — 定义（$P\subset T_{\mathbb C}M$ 子丛，① $\omega|_P=0$ ② $[P,P]\subset P$ ③ $\dim_{\mathbb C}P=\tfrac12\dim M$；量子态 = 沿 $P$ 协变常数的截面）是几何量子化的标准表述，但本卡没有可核的一手源，无法逐字对读。注意 ③ 若按"拉格朗日 = 极大各向同性"理解则被 ① 蕴含，"三条条件缺一不可"（key_points[0]）需原文确认后才能成立。
- [A/theorem] unverifiable — 定理（紧 Kähler、$P=T^{0,1}M$ 时 $\mathcal H_P=H^0(M,\mathcal L)$ 且有限维）无法对源；proof.steps[1] 用"$\mathcal L$ 正（$c_1$ 为 Kähler 类）时 $H^0$ 有限维"，但紧流形上任意全纯线丛的 $H^0$ 都有限维（椭圆正则性），正性是多余条件——不构成数学错误，但证明理由与所用条件不匹配。
- [B/sources] unverifiable — 卡记印刷 pp.367–368、`pdf_pages` 17–18；该刊 121 卷从 p.351 起算，$351+16=367$，页号算术自洽（PDF p.17 = 印刷 p.367）。但本地 `datasets/_audit/third_party_2026-11-26/tmp/sources/witten1989.pdf` 只有 1163 字节，`head` 显示是 Incapsula 的 HTML 错误页（`<html ... NOINDEX`），不能作证据；`anchor` 指向的 `witten1989/sections/s04-canonical.tex` 在仓库与 `D:/数译发布` 全盘 `find` 均不存在。正式版在 Springer（doi 10.1007/BF01217730）付费墙内，未取得合法全文。
- [C/internal] ok — related 3 条（prequantization-determinant-line / holomorphic-sections / half-form-correction）均存在；`formulas` 三行与 definition 的三条条件、$\nabla_Xs=0$、$P=T^{0,1}M\Rightarrow$ 全纯逐字对应；theorem.statement 与 summary/key_points 不冲突；`sources[0].section` 与 `theorems[0].source` 的 "§3.1" 一致。
issues: []
unverifiable_aspects: ["witten1989 §3.1 The Holomorphic Viewpoint 正文（极化三条条件与紧 Kähler 定理）", "quote（本卡 sources 无 quote 字段）", "pdf_pages 17–18 的实际内容"]
notes: 试过：① 本地 `witten1989.pdf`（HTML 错误页，1163 B）；② `08_source_code` 下没有 Witten 1989（Jones 多项式）的中译工程；③ 网络检索只命中 studyres / docshare 之类扫描 OCR 转载，非合法一手源，按 §4.4 未采用；④ Springer 原文付费。故判 unverifiable。
formalization_notes:
- 若形式化，需要显式补：$(M,\omega)$ 紧 Kähler、$\mathcal L$ 为 prequantum 线丛（$c_1(\mathcal L)=[\omega]$）、$P=T^{0,1}M$；③ 应写成 $P\oplus\bar P=T_{\mathbb C}M$（或"极大各向同性"）而不是单写维数。
- `proof.status: "complete"` 在"无源可核"前提下不宜采信；该定理实际依赖 $\bar\partial$-算子椭圆正则性，可直接用 Mathlib 的椭圆算子理论另起证明。

## 18. sandvik25/concept/wakimoto-sheaves
verdict: issue
confidence: high
path: datasets/sandvik25/cards/concepts/wakimoto-sheaves.json
checks:
- [A/definition] ok — 与源 p.5 逐字一致：$\Delta_w=j_{w!}k_{\mathrm{Fl}_{G,w}}[\ell(w)]$、$\nabla_w=j_{w*}k_{\mathrm{Fl}_{G,w}}[\ell(w)]$；$\mathbb W_\lambda=\nabla_{\lambda_1}\star_I\Delta_{-\lambda_2}$，$\lambda=\lambda_1-\lambda_2$、$\lambda_i\in X^\vee_+$；key_points[0] 的"余标准在前、标准在后"也与定义的书写次序一致。
- [A/theorem] ok — 命题 2.5.1(1)(2)(3) 与 2.5.2(1)(2)(3)（Mirković）逐条对上 p.5：长度可加时 $\Delta_x\star_I\Delta_y\cong\Delta_{xy}$、$\nabla_x\star_I\nabla_y\cong\nabla_{xy}$；$\Delta_x\star_I\nabla_{x^{-1}}\cong\Delta_e\cong\nabla_{x^{-1}}\star_I\Delta_x$；$\Delta_x\star_I\nabla_y$ 反常；$\mathbb W_\lambda$ 与分解无关、支撑在 $\mathrm{Fl}_{G,\lambda}$、$\mathbb W_\lambda\star_I\mathbb W_\mu\cong\mathbb W_{\lambda+\mu}$。
- [A/notation] issue — key_points[2] 用 $\mathrm{Fl}_{G,\lambda}$ 并追加"不是 $\mathrm{Fl}_{G,w_\lambda}$ 的一般并"；但源里该符号只在 Prop 2.5.2(2) 出现一次、全文未定义（`grep -F -c "FlG,λ"` = 1），卡的 `definition.notation` 也只定义了 $\mathrm{Fl}_{G,w}$。括号里的否定断言在源中没有任何依据，形式化时无法翻译。
- [B/sources] ok — `section: §2.5`、`pages: [5,5]`（该集 README 明确"印刷页 = PDF 页，偏移 0"，页眉亦为 "5"）覆盖 2.5.1/2.5.2/2.5.3 全部正文；`provenance_note` 说 $\lambda\mapsto w_\lambda$ 在 §4.3（p.10）属实（p.10 有 "There is a bijection $X^\vee\leftrightarrow \tilde W_{\mathrm{ext}},\ \lambda\mapsto w_\lambda$"）。
- [C/internal] issue — pitfall[1] 的定位与对象都不对：原文那句提醒在 §5 图 (7) 之后（PDF p.12），不在定理 4.4.1 证明（p.10–11）之后；而且原文说的是 $\mathrm{Av}^{\mathrm{IW}}(\mathbb W_\lambda)$ 与 $\Delta^{\mathrm{IW}}_\lambda$ 在 Grothendieck 群中同类，不是 $\mathbb W_\lambda$ 本身。
issues:
- severity: minor | aspect: internal | field: pitfalls[1]
  card_says: `（定理 4.4.1 证明后的提醒）`
  problem: 定位错、对象也错。源里这句在 §5 图 (7) 之后（PDF p.12），不是定理 4.4.1 的证明之后（那在 p.10–11）；且原文断言的是 $\mathrm{Av}^{\mathrm{IW}}(\mathbb W_\lambda)$ 与标准对象 $\Delta^{\mathrm{IW}}_\lambda$ 在 Grothendieck 群中同类，$\mathbb W_\lambda$ 是 $I$-等变层、$\Delta^{\mathrm{IW}}_\lambda$ 是 IW 层，不取平均根本不能比较。
  should_be: `（§5 图 (7) 之后的提醒）`，并把句子主语改成 $\mathrm{Av}^{\mathrm{IW}}(\mathbb W_\lambda)$：它与 $\Delta^{\mathrm{IW}}_\lambda$ 不同构，但在 $\mathrm{D}^{\mathrm{b}}_{\mathrm{IW}}(\mathrm{Fl}_G)$ 的 Grothendieck 群中同类。
  evidence: kind=txt, ref=Sandvik fulltext.txt PDF p.12 L7, quote="AvIW(Wλ) is not isomorphic to the standard object"
  quote_grep: `grep -F -c "AvIW(Wλ) is not isomorphic to the standard object" fulltext.txt` → 1（OK）；同页下一行 "they represent the same class in the Grothendieck group of DbIW(FlG)" 亦为 1
- severity: minor | aspect: definition | field: key_points[2]
  card_says: `支撑在 $\\mathrm{Fl}_{G,\\lambda}$（不是 $\\mathrm{Fl}_{G,w_\\lambda}$ 的一般并）`（此串按卡 JSON 原样照抄，`\\` 是文件里的转义；校验器用 json.dumps 后比较）
  problem: $\mathrm{Fl}_{G,\lambda}$ 在源全文只出现一次（Prop 2.5.2(2)）且从未定义；卡 `definition.notation` 只定义了 $\mathrm{Fl}_{G,w}$。括号里"不是 $\mathrm{Fl}_{G,w_\lambda}$ 的一般并"是卡自行追加的断言，源中没有，属于无法核的记号 + 无源结论。
  should_be: 删去括号内断言；或在 `definition.notation` 里给出 $\mathrm{Fl}_{G,\lambda}$ 的定义（源未定义，需回原报告/作者处确认），并把 key_points[2] 改成"支撑在 Prop 2.5.2(2) 所记的 $\mathrm{Fl}_{G,\lambda}$（源未定义该符号）"。
  evidence: kind=txt, ref=Sandvik fulltext.txt PDF p.5 L36, quote="(2) The sheaf Wλ is supported on FlG,λ."
  evidence: kind=txt, ref=Sandvik fulltext.txt（全文计数）, quote="FlG,λ"
  quote_grep: `grep -F -c "(2) The sheaf Wλ is supported on FlG,λ." fulltext.txt` → 1（OK）；`grep -F -c "FlG,λ" fulltext.txt` → 1（OK，证明全文仅此一处、无定义）
unverifiable_aspects: []
notes: A = Colton Sandvik《The Arkhipov–Bezrukavnikov Equivalence》(BunG Seminar 2025-01-29)，印刷页 = PDF 页（偏移 0，见 `datasets/sandvik25/README.md`）。源用 `08_source_code/SY02-40_.../工程文件/work/原文/fulltext.txt` 的 `===== PDF p.N =====` 标记定位（2.5 节起 p.5 第 245 行）。公式里的 ∇/Δ/⋆/λ 均按全文原字符 grep，未改写。
formalization_notes:
- 定义部分可直接写：$\lambda\in X^\vee$，取 $\lambda_1,\lambda_2\in X^\vee_+$，$W_\lambda:=\nabla_{\lambda_1}\star_I\Delta_{-\lambda_2}$；但"与分解无关"必须显式给 $\lambda_1,\lambda_2$ 的支配性条件。
- `proof.status: "gap"` 可保留（源确实只陈述）；若要 Lean 化，需先有 Bruhat 分层、$!$/$*$ 扩张与卷积的形式化背景。

## 19. grassmann/concept/geometric-satake-correspondence
verdict: unverifiable
confidence: low
path: datasets/grassmann/cards/concepts/geometric-satake-correspondence.json
checks:
- [A/theorem] unverifiable — 定理 2.1 的三条同构（$H^*(\mathrm{Gr}^\lambda)\cong V_\lambda$；$H^*(\widetilde{\mathrm{Gr}}^{\underline\lambda})\cong V_{\lambda_1}\otimes\dots\otimes V_{\lambda_n}$；$H^{\mathrm{top}}(m_{\underline\lambda}^{-1}(L_0))\cong(V_{\lambda_1}\otimes\dots\otimes V_{\lambda_n})^G$）无法对一手源：本地没有 Clay 14 第 5 章（Kamnitzer）的英文或中文全文，`08_source_code/GRASSMANN-精读_.../` 只有 `产出/` 笔记，没有 `source/chapters/ch05.tex`。
- [A/definition] unverifiable — 定义取 $\mathrm{Gr}=G^\vee(\mathcal K)/G^\vee(\mathcal O)$ 而等价到 $\mathrm{Rep}(G)$（即把标准表述里的 $G$ 与 $G^\vee$ 互换）。这与该项目 `ch05-笔记.md` 记的同一约定一致，但那只是二手转述，不能作证据，故不判 issue 只判 unverifiable。
- [B/sources] unverifiable — 源只给 `pages_zh: 84` / `pages_en: 93` / `anchor: chapters/ch05.tex:92`，无 `quote`；84→93 与该集"原书 p. = 中译 p. − 1、英文 PDF p. = 中译 p. + 9"的口径自洽，但 anchor 行号无法核（无 tex 文件）。
- [C/internal] ok — related 4 条（local-convolution-grassmannian / factorization-property / affine-grassmannian / curve-operator）均存在；`formulas` 三行与 theorem 的 (i)(ii)(iii) 一一对应；`sources` 字段符合 `datasets/grassmann/SCHEMA.md` 要求的 `book/section/pages_zh/pages_en/anchor` 形态；summary/key_points/pitfalls 之间没有互相矛盾。
issues: []
unverifiable_aspects: ["Clay 14 第 5 章（定理 2.1 及其证明、§2.5 的具体位置）", "anchor chapters/ch05.tex:92 指向的内容"]
notes: 试过：① `datasets/grassmann/`（无 `pdf/`、`external/`）；② `08_source_code/GRASSMANN-精读_.../`（只有产出笔记）；③ `D:/数译发布/work` 下只有 `sy0130/parts/ch05.tex`，内容是 quiver Coulomb branch，不是 Clay 第 5 章；④ 未联网取 Clay 14（无确定合法入口）。线索（未作 issue，因出自二手笔记）：该项目 `ch05-笔记.md` 记 Theorem 2.1 在 `ch05.tex:74–89`，与卡的 `:92` 不一致，需拿到 tex 才能定。
formalization_notes:
- 若能取到本章，先确认 $\mathrm{Gr}$ 用 $G$ 还是 $G^\vee$ 造、$V_\lambda$ 属于哪个群，再落 Lean；这是本卡最容易写反的一处。
- (iii) 的 $H^{\mathrm{top}}$ 需要"半小（semismall）"与 $m^{-1}(L_0)$ 的半维数纤维作为显式假设。

## 20. leanstmt/witten2015-s09
verdict: unverifiable
confidence: high
path: datasets/leanstmt/cards/statements/witten2015-s09.json
checks:
- [A/theorem] ok — Lean 陈述 `(N ^ 2 * (g - 1) + 1) - g = (N ^ 2 - 1) * (g - 1)` 是 $\mathbb Z$ 上的多项式恒等式：在 $N,g\in[-6,6]$ 的整格上逐点验算全成立，$N=2,g=3$ 时两边都是 6；`by ring` 也正是这类恒等式的证明方式。与 `natural_language` 的"$g_D-g=(N^2-1)(g-1)$"、`backtranslation` 的"对任意整数 $N,g$"一致。
- [A/definition] ok — 前提 $g_D=N^2(g-1)+1$ 与 Witten arXiv:1506.04293v3 §2.6.1 印刷 p.11 的 `gD = gC + (N^2 − 1)(gC − 1) = gC + dim(V) = gC + dim(F)` 一致（$g=g_C$），故 $\dim\mathrm{Prym}=g_D-g=(N^2-1)(g-1)$ 成立。
- [B/sources] unverifiable — 卡无 `sources[]`（`n_sources=0`），只有顶层 `source{paper,arxiv,section,pages}`，按 §3/§6 判 unverifiable。按顶层 source 抽查 arXiv:1506.04293v3：该公式在 **§2.6.1** 印刷 p.11；卡记 `section: "2.6.2"`，而 §2.6.2 是 "Abelianization"（p.13，讲 $E=\psi_*(L)$），并不陈述这条维数公式。`pages` [11,13] 的 p.11 覆盖公式，p.13 覆盖 §2.6.2；另全文 `grep -i prym` 为 0 —— "Prym" 是卡的补充命名，原文只说 fiber 的维数 $=g_C+\dim(F)$。
- [C/internal] ok — `lean/ShuyiFormal/Witten2015/Statements.lean:67` 的 `theorem prym_dim (N g : ℤ) : ... := by ring` 与卡的 `lean.statement` 逐字一致；title/natural_language/backtranslation 三者同义；`gaps: []` 与 notes 里"几何前提未形式化（缺口 G01）不在本卡"的定位一致（与同集 `gno1977-s0x` 这类 arithmetic-core 卡相同）；`verification`（certified、sorry_count 0）按 §4.4 只作线索。
issues: []
unverifiable_aspects: ["sources[] 条目（n_sources=0，无 section/页码/quote 可核）", "section 2.6.2 的归属（原文公式在 2.6.1）", "“Prym” 术语（原文未出现）"]
notes: 按指令以 `n_sources=0` 判 unverifiable；但顶层 source 指向明确，我按 arXiv:1506.04293v3 抽查过：公式实体在印刷 p.11（§2.6.1），页码 [11,13] 不含错页。若 lead 允许把顶层 `source` 当作一手源，则本卡可升级为 1 条 minor（`source.section` 2.6.2 → 2.6.1），我没有单列 issue 以遵守"直接判 unverifiable"。arXiv 版 PDF 页 = 印刷页（页脚 "– 10 –", "– 13 –" 直接可读）。
formalization_notes:
- 卡本身已是可编译的算术恒等式；若要与几何对应，需要额外形式化 $g_D=N^2(g-1)+1$ 这个"谱曲线亏格"前提（缺口 G01），当前 Lean 语句只覆盖维数推论。
- 卡 `lean.imports` 只列 `Mathlib.Data.ZMod.Basic`，而 `Statements.lean` 头部实际有 4 条 import（`Mathlib.RingTheory.RootsOfUnity.Complex`、`Mathlib.LinearAlgebra.Dual.Lemmas`、`Mathlib.LinearAlgebra.Dimension.Finrank`）且 `by ring` 依赖 `Mathlib.Tactic`；卡的 imports 字段不足以独立复现，但不影响陈述与结论。
