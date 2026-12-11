# Agent A · 5 卡核验（2026-12-11）

本批负责 sample.json 序号 1–5。只记录，未改 `datasets/**`。

## 1. ggl44/concept/hypotheses-de-reduction
verdict: issue
confidence: high
path: datasets/ggl44/cards/concepts/hypotheses-de-reduction.json
checks:
- [A/definition] ok — §3.1 原文「Soit G un groupe réductif sur un corps global F」之后紧接「Nous supposerons donc que G, et par conséquent aussi son groupe dérivé」(G_der)「est quasi-déployé」；正合列 (3.1) 逐字为「{1} → A → Z × G_der → G → {1}, A = G_der ∩ Z」。卡的「G 与 G_der 拟分裂」「A=G_der∩Z」「char F∤|A| ⇒ A étale」（p.18「Si l'ordre de A est premier à la caractéristique c'est aussi le cas」）都对得上（PDF p.17–18 = 印刷 p.17–18）。
- [A/formula] ok — p.18 取 Z_{s_G} ⊂ Z_sp(A_F) 使 Z_{s_G}Z_sp(F)\Z_sp(A_F) 紧、G^+(F)=Z_{s_G}G(F)，p.19「le caractère central est trivial sur Z^+(F)」「ne considérer que le quotient G^+(F)\G(A_F)」；测度式 (3.10) 在 p.24，m_G:=∫_Q dt 同页定义，卡 formulas[1] 的 τ(G)m_G 正确。
- [B/sources] issue — 三条 quote 分别落在 p.17 / p.18 / p.21，都能在源文件里逐词定位；但卡自己的 formulas[1] 所依赖的 (3.10) 与 m_G 在 p.24，sources 三条（17/18/21）没有覆盖该页，而 provenance_note 自称「据 p.17–24」。
- [C/internal] ok — related 两张（ordre-du-pole-mu、application-c-discriminant）均存在；definition/notation/key_points 中 Z、Z_sp、s_G、Z_+、G_+ 记号前后一致；pitfalls 与正文不冲突（pitfall 1 的扭化 (3.14)、pitfall 2 的 H^1 无限与 key_points 3 自洽）。
issues:
- severity: minor | aspect: sources | field: sources（缺 p.24 条目）
  card_says: `$$G_+(F)=Z_{s_G}G(F),\\qquad \\mathrm{meas}(G_+(F)\\backslash G(\\mathbb A_F))=\\tau(G)m_G$$`
  problem: 该式的第二个等式就是 (3.10)，在 PDF/印刷 p.24；m_G 的定义（「Ce dernier facteur anodin mG」）也在 p.24。sources 只到 p.17/18/21，按手册 §4.5 第 5 条「卡自己的公式出现在 pages 之外」即算页码缺口，无法从 sources 复核 τ(G)m_G。
  should_be: 补一条 source：text=A, section="3.2 Mesures", pages=[24,24], anchor="A p.24 eq (3.10)", quote 取 p.24 该页原句（如 "Ce dernier facteur anodin mG"）。
  evidence: kind=pdf, ref=1003.4578 p024.txt L24–L30（PDF p.24 = 印刷 p.24）, quote=Ce dernier facteur anodin mG
  quote_grep: `grep -F "Ce dernier facteur anodin mG" /tmp/dvsrc/1003.4578/p024.txt` → 命中该行（OK）；同一文件 L26 有「(3.10)」
unverifiable_aspects: 无。（key_points[2] 的「A étale 使 H^1(F,A) 有限」是原文未明写的标准事实，内容为真，只作 A 类 pass 处理，不列 unverifiable。）
notes: 页码口径：1003.4578 的 PDF 页 = 印刷页（p017 页眉 17、p021 页眉 21、p024 页眉 24），偏移 0，与 _source_map 一致。sources 的 quote 用「´+e / `+e / ˆ+e」重音记号（r´eductif、ﬁx´e、caract`ere），与 pdftotext -layout 的组合重音不同形但同词；已按重音归一逐词核对 p.17/18/21 三句，词序与符号未变。
formalization_notes: 三条假设可逐条写成 Lean 假设：(1) IsQuasiSplit G ∧ IsQuasiSplit G_der；(2) IsEtale (A : Subgroup)（等价于 ¬(char F ∣ Nat.card A)）；(3) 只考虑 central character 在 Z_+(F) 上平凡的 π。需要先形式化 (3.1) 的短正合列与 Z_{s_G} 的存在性；「A étale ⇒ H^1(F,A) 有限」要单独补（全局域上有限群概形的 H^1 有限）。

## 2. satake17/concept/hecke-correspondence
verdict: issue
confidence: high
path: datasets/satake17/cards/concepts/hecke-correspondence.json
checks:
- [A/definition] ok — p.35 原文「Heckex is the space of pairs of principal G-bundles on C and isomorphisms between them on C \ x」「The Hecke correspondence is a GrG-bundle with structure group LG+」「a functor SatG →End(Shv(BunG C)), where by sheaves we really mean D-modules」，与卡 definition/notation/pitfalls[0][1] 逐句对应（印刷 p.35 = PDF p.35）。
- [A/formula] ok — (13.1) H_x ⇉ Bun_G C 与 (13.2) ∏_x Rep G^∨ 的作用、以及「preserves the additional structure of these operators」的等价陈述都在 p.35；formulas[1] 的 Sat_G → End(Shv(Bun_G C)) 与原文一致。
- [B/sources] issue — 唯一 source 的 quote 逐字命中 p.35，页码也对；但 formulas[0] 的第二个等式 H_x = Bun_G C ×_{Bun_G(C\x)} Bun_G C 是 (13.3)，在 p.36（卡自己的 provenance_note 也写「§13.2（p.36）(13.3)」），sources 未覆盖 p.36。
- [C/internal] ok — pitfall 引的「定理 11.6」在底本 §11 真实存在（原文全文.txt L2053「Theorem 11.6. There is an associativity and commutativity constraint for the fusion product … (I.e. SatX is symmetric monoidal.)」）；related 四张均存在；summary 的「把这批算子同时对角化」与 key_points[2] 的 QCoh(Loc)≃D-Mod 保 Hecke 算子一致。
issues:
- severity: minor | aspect: sources | field: sources[0].pages
  card_says: `\\mathcal{H}_x\\rightrightarrows\\mathrm{Bun}_G C,\\qquad \\mathcal{H}_x=\\mathrm{Bun}_G C\\times_{\\mathrm{Bun}_G(C\\setminus x)}\\mathrm{Bun}_G C`
  problem: 该式的第二个等式是 (13.3)（p.36），第一个等式 (13.1) 在 p.35。sources[0] 的 pages 只有 [35,35]，p.36 的纤维积识别没有出处条目，属「卡自己的公式出现在 pages 之外」（§4.5-5）。
  should_be: 追加一条 source：section="§13.2", pages=[36,36], anchor="A p.36 eq (13.3)", quote 取 p.36「BunG(C ⨿C\x C) = BunG C ×BunG(C\x) BunG C,」。
  evidence: kind=txt, ref=08_source_code/SY02-49_几何Satake讨论班讲义/工程文件/work/原文/s13_p34-38.txt「原文第 36 页」块, quote=BunG(C ⨿C\x C) = BunG C ×BunG(C\x) BunG C,
  quote_grep: `grep -F "BunG(C ⨿C\\x C) = BunG C ×BunG(C\\x) BunG C," "08_source_code/SY02-49_几何Satake讨论班讲义/工程文件/work/原文/s13_p34-38.txt"` → 命中（OK）；同块有「(13.3)」
unverifiable_aspects: 无。物理版本「意大利饺/ravioli」的中译（§13.2 p.36）属解释性补充，不算错，故不单列 issue。
notes: 页码口径：该 txt 首行自注「底本页 34–38（PDF 页 = 印刷页，偏移 0）」，块内页码 34/35/36/37/38 与块首标记一致；quote 的「Heckex」是 Heckex 下标 x 的文本层写法，与原文同形。sources[0].quote 跨行（"…one obtains a" 换行 "sheaf KV…"），按手册允许的断句处理，逐词一致。
formalization_notes: 可形式化为「对应」而非函子：H_x 是 Gr_G-丛（结构群 L^+G），Hecke 算子 T_V 由 H_x 的双投影作卷积。形式化时要显式写出 H_x = Bun_G C ×_{Bun_G(C\x)} Bun_G C 这个拉回方块，以及 x≠x′ 交换性引用 Sat_G 的对称幺半结构（定理 11.6），不能当显然。

## 3. sy02124/derivation/proof-barr-beck-lurie
verdict: issue
confidence: high
path: datasets/sy02124/cards/derivation/proof-barr-beck-lurie.json
checks:
- [A/theorem] ok — 与 arXiv 原 PDF p.9 的 Proof 逐句对应：G′ 保守 ⇒ 只需 F′ 全忠实；等价于伴随映射 X↦G′∘F′(X) 是同构；再「after applying the forgetful functor A-modC → C」；最后「G(F(A•(X))) is split with the −1-st term being X」+ 条件 (ii) 得 G(|F(A•(X))|) ≃ |G(F(A•(X)))| ≃ X。原文首句确为「We'll prove the ”if” direction」，卡标「只证若方向」诚实。
- [B/sources] issue — 四条 quote 都能在 textDG.pdf p.9/p.10 找到（仅字形归一：源抽取把 prime 写成 G0/F 0、引号是 ”if”），anchor 行号 s03.tex L31–36 / L38 / L39–42 / L62–72 也确实覆盖对应中文；但 sources[0].section 写「3.1 一般设定」，anchor 指向的 s03.tex:4 实际是 `\subsection{一般框架}`。
- [C/internal] issue — steps[4] 说 4.6.1 与 4.8.1 的证明都「遗忘函子保守 + 像生成」调用 3.1.2；p.12 的 4.6.1 证明确有 image generates 一步，但 4.8.1 的证明只有「it suffices to observe that the forgetful functor … is conservative」，没有像生成。
- [C/internal] ok — 命题编号 3.1.1 / 3.1.2 / 3.2.1 与 sections.json 的 seq 一致（["Proposition","3.1.1"], ["nitem","3.1.2"], ["Proposition","3.2.1"]）；relations/related 均存在；gaps 对「仅当」方向与第 2 步补出的「遗忘函子保守」有明确交代。
issues:
- severity: minor | aspect: sources | field: sources[0].section
  card_says: `"section": "3.1 一般设定"`
  problem: anchor 指向的 s03.tex:4 是「\subsection{一般框架}」，全文没有「一般设定」；底本英文为「3.1. The General set-up.」，译稿统一作「一般框架」。三张卡（theorem/barr-beck-lurie、derivation/proof-barr-beck-lurie、concept/monad）都沿用了旧名「一般设定」。
  should_be: 改作 `"section": "3.1 一般框架"`
  evidence: kind=tex, ref=源码/chunks/s03.tex:4, quote=\subsection{一般框架}
  quote_grep: `grep -F "\subsection{一般框架}" "08_source_code/SY02-124_几何Langlands笔记DG范畴/源码/chunks/s03.tex"` → 命中 L4（OK）
- severity: minor | aspect: internal | field: steps[4].text
  card_says: `同一判据在 §4 反复出现：4.6.1 与 4.8.1 的证明都以「遗忘函子保守 + 像生成」调用 3.1.2（Easy Barr-Beck），即 $G$ 与余极限交换时的简化版。`
  problem: 4.8.1 的证明（p.12）只检查遗忘函子保守，没有「像生成」；把两处证明的论据写成同一套，夸大了一致性。
  should_be: 改为「4.6.1 的证明用『遗忘函子保守 + 像生成』，4.8.1 的证明只用『遗忘函子保守』，两者都调用 3.1.2」。
  evidence: kind=pdf, ref=textDG.pdf p.12（印刷 p.12）Proposition 4.8.1 的 Proof, quote=it suffices to observe that the forgetful
  quote_grep: `grep -F "it suffices to observe that the forgetful" /tmp/dvsrc/textDG/p012.txt` → 命中（OK）；紧跟的 "functor A-modO ⊗ C → O ⊗ C ≃ C ... is conservative."
unverifiable_aspects: 无（英文底本本地不入库，已按 §4.3 取一手：https://people.mpim-bonn.mpg.de/gaitsgde/GL/textDG.pdf ，2026-12-11 下载，17 页，PDF 页 = 印刷页）。
notes: 页码口径：textDG.pdf 页眉数字即印刷页（p009 页眉 9、p010 页眉 10、p012 页眉 12），偏移 0。sources 的 quote 与原 PDF 文本层的差异仅为：prime 被抽取成 0（G0/F 0）、引号是 ”if” 而非直引号 "if"、行末断词；逐词与符号未变，故 B3 判 ok。卡自带 verification 的 p09.txt 路径在仓库内不存在（work/src/ 是 L4 已 gitignore），属预期，不作 issue，但其断言已用下载的 PDF 复核为真。
formalization_notes: 可直接写 Lean：Adjunction F ⊣ G、Monad A=G∘F、G' : D → A-Mod_C、F'(X)=|F(A^•X)|；条件是 G conservative + (∀ X• : Simplicial D, IsSplit (G X•) → |G X•| ≅ G |X•|)。注意「−1-st term being X」要经遗忘函子 A-Mod_C → C 解释，否则 X 的类型不对。

## 4. ggl27/concept/nahm-pole-boundary-condition
verdict: issue
confidence: high
path: datasets/ggl27/cards/concepts/nahm-pole-boundary-condition.json
checks:
- [A/definition] ok — strict NPBC「we want to leave φca unconstrained at y = 0 but to constrain φcy , Aca to vanish at y = 0」（PDF p.19）、(1)/(2) 两条等价表述（p.20）、h⊂c 与 h⊥ 的分配（p.20「parts of Aa and φy vanish at y = 0」「valued part of φa to vanish at y = 0」）全部逐句对得上；ρ=0 时 (2.3) 对应 strict、h=c=g 时 i*φ=0 对应 (2.4) 也与 p.20 原文一致。formula[1] 的 i*(⋆φ)=0 ⟺ n⌟φ=0 即原文 (2.9)（p.8「n xφ = 0 along ∂M , or equivalently … i∗ (⋆φ) = 0」）。
- [A/theorem] issue — theorems[0].proof.steps[0] 的 indicial 根表写成「±1 与 j_σ、j_σ+1」，与 (2.41)/(2.42) 不符（见 issue 1）。
- [B/sources] issue — A 的两条 quote（p.18 §2.4 起首、p.20 strict 表述）页码按本包 PDF 页序均正确；但 C 源把 He 1808.03886 的 Def 2.1 标成 p.10，实际在 p.3（见 issue 2）。
- [C/internal] ok — 卡内 c、h、h⊥、φ^c/A^c 记号统一，formulas 与 definition 的 h/h⊥ 分配一致；related 五张均存在；corrections E2（p006「Ths would give」应为「This would give」）经核属实（PDF p.6）。
issues:
- severity: major | aspect: theorem | field: theorems[0].proof.steps[0].text
  card_says: `正则时 indicial roots 为 ±1 与 j_σ、j_σ+1（j_σ≥1），都不在 (−1,0] 中。`
  problem: (2.41) 给出对 (a_a, φ_y) 的根为 {−j_σ, j_σ+1}，(2.42) 给出对 (φ_a, a_y) 的根为 {j_σ, −j_σ−1}，每个 j_σ 块合起来是 ±j_σ 与 ±(j_σ+1)。j_σ=1 的块必然出现（su(2) 三元组），所以 ±1 确实是根；但 j_σ>1 时卡的集合 {−1,1,j_σ,j_σ+1} 漏掉 −j_σ 与 −j_σ−1（例如 j_σ=2 时漏 −2、−3），作为「indicial roots 为 …」的等式是错的。结论「都不在 (−1,0] 中」仍成立（漏掉的根都 ≤−1），但这一步的根表不能直接形式化。
  should_be: 「正则时每个 j_σ 块给 ±j_σ 与 ±(j_σ+1)（j_σ≥1；j_σ=1 块必在，故含 ±1、±2），都不在 (−1,0] 中。」
  evidence: kind=pdf, ref=1311.3167 p017.txt L13–L22（PDF p.17 = 印刷 p.16）(2.41)/(2.42), quote=So for η = 0, the possible values of λ are jσ + 1 and −jσ .
  quote_grep: `grep -F "So for η = 0, the possible values of λ are jσ + 1 and −jσ ." /tmp/dvsrc/1311.3167/p017.txt` → 命中（OK）；同页 L10–L22 为 (2.41)/(2.42) 两张根表（pdftotext 表格乱码，需对照 p017 页图）
- severity: minor | aspect: sources | field: sources[2].pages
  card_says: `"pages": [ 10, 10 ]`
  problem: sources[2] 标「C p.10, He 1808.03886 Def 2.1」，但 arXiv:1808.03886 的 Definition 2.1（Nahm pole solution，A ∼ O(y^{−1+ǫ}), Φ ∼ y^{−1}e + O(y^{−1+ǫ})）在 PDF/印刷 p.3；p.10 是 §3.1.2 的展开计算，与 Def 2.1 无关。sources[3] 的「CAG 28 (2020) §2」同样标 p.10。
  should_be: sources[2] 改为 pages=[3,3], anchor="C p.3, He 1808.03886 Def 2.1"；若 sources[3] 指的是期刊版 CAG 28 (2020)，需写明期刊页码并另给可核来源。
  evidence: kind=pdf, ref=1808.03886 p003.txt L53–L55（页眉 3）, quote=Definition 2.1. A solution (A, Φ) to (1) over M is a Nahm pole solution if for any point
  quote_grep: `grep -F "Definition 2.1. A solution (A, Φ) to (1) over M is a Nahm pole solution if for any point" /tmp/dvsrc/1808.03886/p003.txt` → 命中（OK）；全 19 页只有 p003 命中
unverifiable_aspects: sources[3]「CAG 28 (2020) §2」的期刊版页码无法核（本地只有 arXiv 版 1808.03886；未取到 CAG 正式版 PDF），只能确认 arXiv 版内容。
notes: 页码口径：1311.3167 的 PDF 页 = 印刷页 + 1（p018 页脚「– 17 –」、p020 页脚「– 19 –」、p006「– 5 –」）；本包 notes.md 已声明 sources.pages 一律用 PDF 页序，故卡里 A 源 p.18/p.20 是对的，不按印刷页报错。1808.03886 的 PDF 页 = 印刷页（p005 页眉 5、p011 页眉 11）。
formalization_notes: 可形式化：h⊂c⊂g 子代数、h⊥ 为 c 中正交补；条件为 A_a^{h⊥}=0、φ_y^{h⊥}=0、φ_a^{h}=0 加「余项比 1/y^{1/2}（或 j_σ=1/2 不出现时 1/y）更不奇异」。'regular' 应定义为「ρ principal 或 min j_σ=1」，两者在 G≠SU(N) 时不等价（p.18 附录 A 的提醒），不要在 Lean 里当等价引理。

## 5. whittaker/concept/whittaker-model
verdict: issue
confidence: high
path: datasets/whittaker/cards/concepts/whittaker-model.json
checks:
- [A/definition] ok — p.2「Whittaker model of V is defined as the space of coinvariants」＋「where N ⊂ G is the maximal unipotent, and χ : N (K) → C∗ is a non-degenerate character」；p.3 两条几何定义「Whit(C) := C^{L(N),χ} by imposing L(N)-equivariance against χ」与「the corresponding category of coinvariants Whit(C)co := C_{L(N),χ}」，以及 (0.1)「Ps-Id : Whit(C)co → Whit(C)」的方向，与卡 definition/formulas 完全一致。
- [A/theorem] issue — key_points[2] 把「Ps-Id 是等价」记成「本文的关键结果之一」，底本明说是 [Ras] 的结果、本文只给另一证明（见 issue 1）。
- [B/sources] ok — 唯一 source 的 quote 在 p.3 逐字命中（原文「… two ways in which one can proceed1:」带脚注号，卡截到 "proceed." 可接受）；anchor `源码/chapters/00a_intro.tex:41` 正是该段中译的首行。
- [C/internal] ok — summary、definition、formulas 三处 Whit / Whit_co / Ps-Id 记号统一；key_points[4] 的「L(N) 是群 ind-概形」与 p.3 脚注 2 一致；related 四张均存在。
issues:
- severity: minor | aspect: theorem | field: key_points[2].text
  card_says: `它在 Whittaker 情形是等价（本文的关键结果之一），这正是全文主线的起点。`
  problem: 底本 p.3 原文是「One of the key results of the paper [Ras] is that the functor (0.1) is an equivalence. In the present paper, we give an alternative proof of this result.」——等价性是 Raskin [Ras] 的结果，本文只给替代证明。中译 00a_intro.tex 已把「[Ras]」漏掉并写成「本文的关键结果之一是……本文给出这一结果的另一证明」（自相矛盾），卡片沿用了这个归因错误。
  should_be: 「它在 Whittaker 情形是等价（Raskin [Ras] 的关键结果，本文给出另一证明），这正是全文主线的起点。」
  evidence: kind=pdf, ref=1811.02468 p003.txt L28–L30（PDF p.3 = 印刷 p.3）, quote=One of the key results of the paper [Ras] is that the functor (0.1) is an equivalence. In the present
  quote_grep: `grep -F "One of the key results of the paper [Ras] is that the functor (0.1) is an equivalence. In the present" /tmp/dvsrc/1811.02468/p003.txt` → 命中（OK）；下句为 "paper, we give an alternative proof of this result."
unverifiable_aspects: 无。
notes: 页码口径：1811.02468v6 的 PDF 页 = 印刷页（p003 页眉 3、p012 页眉 12），偏移 0；标题页确为「THE LOCAL AND GLOBAL VERSIONS OF THE WHITTAKER CATEGORY」、arXiv:1811.02468v6 [math.AG] 30 Oct 2021，与 sources 的 book 字段一致。
formalization_notes: 经典侧：Whit(V)=V_{N(K),χ}（扭化余不变，向量空间）；几何侧两个候选 C^{L(N),χ} 与 C_{L(N),χ} 只有在 Ps-Id 为等价时才可互换，形式化时不要把二者定义成同一个东西。「非退化 χ」与「L(N) 是 ind-概形」是两条独立假设，需要显式写出。
