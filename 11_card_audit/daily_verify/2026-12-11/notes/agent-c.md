# agent-c 核验笔记（卡 11–15）

> 只记录，不改 `datasets/**`。一手源：`/tmp/dvsrc/` 下按页切好的 `pNNN.txt`（pdftotext -layout，页码=PDF 页）。
> 页码口径先确认，再判 B 类。所有 `evidence.quote` 均用 `grep -F` 在源文件里验过（命令与输出见各卡 `quote_grep`）。

## 11. functoriality/concept/novikov-field
verdict: issue
confidence: high
path: datasets/functoriality/cards/concepts/novikov-field.json
checks:
- [A/definition] ok — 定义式与来源 (11) 逐符号一致：`a_k∈k`、`λ_k∈R`、`lim λ_k=+∞`；`T^λ` 记录辛面积的说法与 p.6–7 的 `T^{ω(v)}`（式 (13)(14)）一致。来源 PDF p.6 = 印刷 p.6（§2.1.1 在此页，§2.2 从 p.9 开始，无页偏移）。
- [A/theorem] issue — `theorems[0]` 把「有间隙性与逐阶收敛」列为定理，但来源 p.10 的 Remark 2.10 只说用形式幂级数否则微分未必收敛（"the differential would not necessarily converge"），并未陈述「有间隙」；gapped 的定义在 §2.4 的 Definition 2.24（PDF p.18），`μ_k=Σ T^λ μ_k^λ` 是式 (40)（同页）。卡自己的 `gap_note` 也写「这是构造性约定而非定理」。
- [B/sources] issue — `sources[0]` 写 `section="§2.2"`、`pages=[9,10]`，但卡自己的定义式 (11) 在 PDF p.6（§2.1.1）；p.9–10 只覆盖 §2.2 开头与 Remark 2.10。按 §4.5 门槛，定义正文落在 `pages` 之外即页码错。
- [B/sources] ok — 第二条定理（单调/正合系数下降）确实出自 Remark 2.10（p.10）：可下到 k、`Λ_poly`、balancedness、比较图 (20) 均见 p.10。
- [C/internal] ok — summary/key_points/pitfalls 对 `Λ`（域）与 `Λ_poly`（有限和子环）、`Z/2Z` 与特征 0 的说法彼此不冲突；related 三条 id 均存在。
issues:
- severity: minor | aspect: sources | field: sources[0].pages
  card_says: `"section": "§2.2", "pages": [9, 10]`
  problem: 卡的 Novikov 域定义直接标「式(11)」，而式 (11) 在 PDF p.6（§2.1.1）；`pages: [9,10]` 只覆盖 §2.2 与 Remark 2.10，覆盖不到自己的定义式。
  should_be: `"pages": [6, 9, 10]`（或把定义单列 p.6，section 写 §2.1.1–§2.2）
  evidence: kind=pdf, ref=/tmp/dvsrc/local/functoriality/p006.txt L6–L14（式 (11) 在 L10–14）, quote=`For simplicity, we will take k = Z=2Z`
  quote_grep: `grep -F "For simplicity, we will take k = Z=2Z" /tmp/dvsrc/local/functoriality/p006.txt` → OK
- severity: major | aspect: theorem | field: theorems[0].statement
  card_says: `Novikov 系数下每条条带对 T 的指数等于其辛面积；只有当能量谱离散（有间隙）时，无穷多面积递增的贡献才能被收进系数`
  problem: 该条被列为定理、`source` 写「注 thm:2.10」，但 Remark 2.10（p.10）没有「有间隙性」或「μ_k 的幂级数表达」的陈述；gapped 是 Definition 2.24（p.18），μ_k 的 T-展开是式 (40)（p.18）。且卡自己的 `gap_note` 承认它是「构造性约定而非定理」，层级自相矛盾。
  should_be: 从 `theorems[]` 降为 definition/remark，`source` 改「§2.4 Definition 2.24 与式 (40)，PDF p.18」
  evidence: kind=pdf, ref=/tmp/dvsrc/local/functoriality/p018.txt L28, quote=`Definition 2.24. A gapped, filtered, curved A1 -algebra`
  quote_grep: `grep -F "Definition 2.24. A gapped, filtered, curved A1 -algebra" /tmp/dvsrc/local/functoriality/p018.txt` → OK；另 `grep -F "such as monotonicity or exactness, one can take coefficients" .../p010.txt` → OK（Remark 2.10 只谈系数域）
unverifiable_aspects: []
notes: 页码口径：PDF p.N = 印刷 p.N（无偏移）。p.9 含 §2.2 标题，p.10 含 Remark 2.10，p.6 含 §2.1.1 与式 (11)，p.18 含 §2.4 Definition 2.24/式 (40)。另：`theorems[1].source` 写「原书 p.9」也偏一页（Remark 2.10 在 p.10），但 `sources` 区间 [9,10] 能覆盖，未单列 issue。
formalization_notes: Novikov 域可直接写成 Lean 的 `Λ := {f : ℝ → k // support f ...}`+收敛条件；「gapped」应作为 `Filtered`/`Gapped` 结构单独定义，不能塞进定理前提。

## 12. ggl45/deriv/gl1-twisted-trace-check
verdict: issue
confidence: high
path: datasets/ggl45/cards/derivations/gl1-twisted-trace-check.json
checks:
- [A/formula] issue — `steps[0].why` 把曲线的 ζ 写成 `det(1-q^{-s}Fr,H^1)/det(1-q^{-s}Fr,H^0)`，漏掉 `H^2=Qℓ(-1)` 因子；正确的 Euler 乘积要三项 `det(H^1)/(det(H^0)det(H^2))`，否则下一句「去掉 H^2 的极点」无对象。`steps[0].text` 给出的 `ζ̃(1)^{-1}=det(H^0)/det(H^1)` 本身与 p.59 一致（差 ln q 已由 `gaps` 声明）。
- [A/example] ok — 五步算术与 p.59–60 一致：`ζ̃(1)^{-1}=q^{g-1}(q-1)/∏(1-α_i)`（p.59）→ `#{σ}=∏(1-α_i)`（p.60，Λ•H^1 上 Frobenius 的交替和）→ 相乘得 q−1；p.60 原文「Thus, the sum (7.23) is equal to q − 1.」`∏(q-α_i)=q^g∏(1-α_i)` 用到了 α_i 成对互逆，成立。
- [B/sources] issue — 三条 `sources[].quote` 都不是 p059/p060 文本层的逐字子串：把公式编号 (7.23) 挪到行首、把 `ζ̃(1)^{-1}` 写成 `eζ(1)−1`、跨行/跨公式拼接；`grep -F` 全部失败。内容可读，但不是「逐字引文」。
- [B/sources] ok — 三条 anchor 的页/式号对：eq (7.23) p.59，eq (7.24)(7.25) p.60；`pages` [59,59]/[60,60] 正确。
- [C/internal] ok — summary 的 `∏(1-α_i)`、`gaps` 对 `q` 幂归一化的保留、pitfalls 对 `RHom` 取在 `D(Pic^0)` 的说法与 steps 一致；related 三条 id 均存在。
issues:
- severity: major | aspect: formula | field: steps[0].why
  card_says: `；在 $s=1$ 取留数即去掉`
  problem: 同一句里把 `ζ(s)` 写成 `det(1-q^{-s}Fr,H^1)/det(1-q^{-s}Fr,H^0)`，缺 `det(1-q^{-s}Fr,H^2)`；缺了 H^2 因子就根本没有「H^2 的极点」可去，与后半句自相矛盾，也不是曲线的 Euler 乘积。
  should_be: `ζ(s)=det(1-q^{-s}Fr,H^1)/(det(1-q^{-s}Fr,H^0)·det(1-q^{-s}Fr,H^2))`
  evidence: kind=pdf, ref=/tmp/dvsrc/1004.5323/p059.txt L27–28, quote=`In other words, we remove the factor corresponding to H`
  quote_grep: `grep -F "In other words, we remove the factor corresponding to H" /tmp/dvsrc/1004.5323/p059.txt` → OK（原文明确要「去掉 H^2 因子」）
- severity: minor | aspect: sources | field: sources[0].quote
  card_says: `(7.23) X σ q−(g−1)eζ(1)−1 = q−(g−1)eζ(1)−1 · #{σ : WF →GL1}`
  problem: 该 quote 是把 p.59 非版面文本层中分散的多行（`X`、`e −1 = q −(g−1) ζ(1)`、`(7.23)`、`σ`）重排拼接而成，`ζ̃(1)` 还退化成 `eζ(1)`；不是任何一段源文本的逐字子串，无法用 `grep -F` 复核（sources[1]/[2] 同样跨公式拼接）。
  should_be: 用连续的逐字片段，例如 `where σ runs over all unramified homomorphisms WF → GL1 .`，或改为转述并去掉 `quote`
  evidence: kind=pdf, ref=/tmp/dvsrc/1004.5323/p059.txt L32–33, quote=`where σ runs over all unramified homomorphisms WF → GL1 .`
  quote_grep: `grep -F "where σ runs over all unramified homomorphisms WF → GL1 ." /tmp/dvsrc/1004.5323/p059.txt` → OK；`grep -F "(7.23) X σ" ...`（卡的原 quote）→ 无输出（失败）
unverifiable_aspects: []
notes: 页码口径：PDF p.N = 印刷 p.N（p.59 页眉 GEOMETRIZATION OF TRACE FORMULAS 59，p.60 页眉 60 EDWARD FRENKEL AND NGÔ BAO CHÂU）。`sources` 的 (7.24) 引文把 `H • (LocGL1 , O)` 的 display 与前后句拼在一起，同属 B3。
formalization_notes: 核心恒等式可直接形式化（有限域曲线 + Lefschetz）；需显式保留 `ln q` 的归一化约定，否则 `ζ̃(1)^{-1}` 差常数因子。

## 13. grassmann/concept/torsion-freeness-criterion
verdict: issue
confidence: medium
path: datasets/grassmann/cards/concepts/torsion-freeness-criterion.json
checks:
- [A/theorem] ok — Prop 2.8 与 Lemma 2.9 与 pp0802.1021 PDF p.5 逐字一致：`F` GV 时 `F` M-正则 ⇔ `RŜ(RΔF)[g]` 无挠；Lemma 2.9 是 `codim Supp Ext^i(G,O_X)>i (i>0)`。命题/引理编号真实存在（p.1 摘要也点名 Proposition 2.8）。
- [A/definition] ok — WIT_g 引 Theorem 2.3(3)（PDF p.4）；`RΔF:=RHom(F,O_X)`（p.4）；逆方向的谱序列 `E_2^{ij}=Ext^i(Ext^j(G,O_X),O_X)⇒H^{i-j}G`、`E_2^{00}=G^{**}` 与 p.5 证明逐项对得上；`E_∞^{00}` 为唯一可能非零项、过滤链给出 `G⊂G^{**}` 也对。
- [B/sources] issue — `pages_zh="138"` 与 `pages_en="154"` 按集内换算矛盾：本集 README 定「英文 PDF 页 = 原书页 + 9」，工程报告定「中译 = 原书 − 6」，故 中译 = 英文 PDF − 15 = 139；卡自己的 `pitfalls[0]` 也写「中译 p.139 引理 2.9 的证明」。
- [B/sources] unverifiable — `anchor: chapters/ch08.tex:113` ：本仓库 `08_source_code/GRASSMANN-…/` 只剩 `产出/`，没有 `源码/`（或 `source/`）目录，无法切行核对 anchor；题录与页映射改用 arXiv 逐页文本核对。
- [C/internal] ok — summary（GV→M-正则判别）、theorem 名「命题 2.8」、pitfalls（`O_{X̂}` 印刷、过滤链首项印成 F、无挠≠局部自由）彼此一致；related 三条 id 均存在。
issues:
- severity: minor | aspect: sources | field: sources[0].pages_zh
  card_says: `"pages_zh": "138"`
  problem: 与同卡 `pages_en: "154"` 及集内固定偏移不自洽（138 应比 154 小 15 = 139）；且卡自己的 pitfall 已把引理 2.9 的证明记在「中译 p.139」。英文 PDF p.154 = arXiv p.5（该页同时含 Prop 2.8 与 Lemma 2.9）。
  should_be: `"pages_zh": "139"`（引理证明尾部在 p.140）
  evidence: kind=pdf, ref=/tmp/dvsrc/local/pp0802.1021/p005.txt L15–16（arXiv p.5 = 英文 PDF p.154 = 原书 p.145 = 中译 p.139）, quote=`Proposition 2.8. Let X be an abelian variety of dimension g, and let F be a GV -sheaf on X.`
  quote_grep: `grep -F "Proposition 2.8. Let X be an abelian variety of dimension g, and let F be a GV -sheaf on X." /tmp/dvsrc/local/pp0802.1021/p005.txt` → OK
unverifiable_aspects: ["anchor chapters/ch08.tex:113（本仓库无该源文件，无法核行号）", "中译 p.138/139 无中文底本可直接翻页，只能按集内偏移推算"]
notes: 页码口径：arXiv PDF p.5 = 英文（Clay 14）PDF p.154 = 原书 p.145；中译 = 原书 − 6 = 139。已按要求先核标题/主题：pp0802.1021 首页即「REGULARITY ON ABELIAN VARIETIES III: RELATIONSHIP WITH GENERIC VANISHING AND APPLICATIONS」（Pareschi–Popa），§2 正是 GV/M-正则，命题 2.8、引理 2.9 都在，与卡完全对得上，不是错配源。
formalization_notes: Prop 2.8 可形式化为「GV + M-正则 ⇔ Ext 支集余维」；需先形式化「无挠」（`G→G^{**}` 单射）与 `Ext` 的支集余维，Lemma 2.9 的谱序列部分是主要工作量。

## 14. functoriality/concept/phi-sharp
verdict: pass
confidence: high
path: datasets/functoriality/cards/concepts/phi-sharp.json
checks:
- [A/definition] ok — Definition 3.14（PDF p.30）对象侧式 (67) 在链尾追加 `L12`、态射侧式 (68) 把 `hom(L1^0,L1^1)⊗…⊗hom(L1^{r-1},L1^r)` 送到 `hom((L1^0,L12),(L1^r,L12))`，与卡逐项一致；「接缝在输出标记点横截/平行于边界」见 p.30 首段。
- [A/theorem] ok — A∞ 关系式 (69) 在 p.30 末；p.30 明写「Picture proof … following [MWW18, Theorem 1.1]」，与卡 `gap_note` 的 MWW 定理 1.1 对得上；同伦 (70)(71) 与「strip-shrinking 翻译为函子同伦」在 p.31，MWW 定理 1.2 的假设（`L12,L23` 复合嵌入 + 单调性）也见 p.31。
- [B/sources] ok — §3.6 从 p.29 起，Definition 3.13/3.14 在 p.29–30，式 (65)(67)(68)(69) 在 p.29–30，式 (70)(71) 在 p.31；`pages [29,31]`、两个 `theorems[].source`（p.30 / p.31）均覆盖。
- [C/internal] ok — summary 的「末尾追加 + 刚性拼接」与 definition/key_points 一致；pitfalls 明确「同伦不是相等」并保留嵌入复合/单调性假设，与 p.31 一致；related 四条 id 均存在。
issues: []
unverifiable_aspects: []
notes: 页码口径：PDF p.N = 印刷 p.N（p.29 页脚 29、p.30/31 页脚 30/31）。卡把 p.31「Recall that … are homotopic if …」的**定义**写进了 `theorems[1].statement` 的前半句，但后半句的 MWW 1.2/Ψ 才是定理内容；属解释性铺陈，未改数学，判 pass。另 `Definition 3.14` 的对应写成 `L12 ⊂ M1^- × M2`，源文 OCR 作 `M1 × M2`，属记号层面（辛对应惯例），见 p.29 上下文，不计错。
formalization_notes: 函子性 (69) 的符号与退化枚举需照 MWW 原文核；同伦 (71) 是「带收缩同构」的代数影子，形式化时要把「同伦」与「相等」分开建模。

## 15. lbook04/concept/ch1-dirichlet-char
verdict: pass
confidence: high
path: datasets/lbook04/cards/concepts/ch1-dirichlet-char.json
checks:
- [A/theorem] ok — 定理 3.1 与英文底本印刷 p.4 逐字对应：`(a,q)=1` 时无穷多 `p≡a (mod q)`，且 `Σ_{p≤X,p≡a}1/p=(1/φ(q))loglog X+O(1)`（booksrc L360–370）。
- [A/formula] ok — (3.1) 的乘积下标 `p|q/q̃`、函数方程 (3.3) `Λ(χ,s)=ε(χ)q^{1/2-s}Λ(\barχ,1-s)`、ε 的两分支（偶 `τ/√q`、奇 `-iτ/√q`）与 booksrc 印刷 p.5–6 及中译 `ch01.tex` 式 (3.4) 完全一致；χ_4 的 `L(χ_4,1)=π/4` 也在 p.5。
- [B/sources] ok — 印刷页由 booksrc 页眉钉死：p.3 页眉 L270、p.5 页眉 L373、p.6 页眉 L427、p.7 页眉 L475；§3 从印刷 p.4 起，`pages [4,5]` 覆盖定义/L 函数/正交关系，`pages [5,7]` 覆盖 (3.1)/函数方程/本原性。`section="§3"` 正确。
- [B/sources] unverifiable — 两个 `pdf_pages`（[12,13]、[13,15]，即印刷页 + 8）无法验证：本地 `datasets/_audit/third_party_2026-11-26/tmp/sources/lbook.pdf` 损坏（`pdfinfo` 报 `Couldn't find trailer dictionary`），source_map 亦标「lbook.pdf 损坏，不要当证据」。只能确认印刷页，不能确认 PDF 页偏移。
- [C/internal] ok — summary/definition/pitfalls 对「模 vs 导子」「ε 分支」「(3.1) 下标」一致；annotations 的 Gauss 和与「Γ 因子的有限域类比」见 booksrc p.6；related 三条 id 均存在。
issues: []
unverifiable_aspects: ["sources[0].pdf_pages [12,13] 与 sources[1].pdf_pages [13,15]：本地 lbook.pdf 损坏，无法打开 PDF 定位；印刷页 4–7 已由 booksrc 页眉确认"]
notes: 页码口径：booksrc.txt 无 `===== PDF p.N =====` 标记，靠页眉（`I. Elementary Theory of L-Functions I 5`、`6 E. Kowalski`、`… I 7`）定位**印刷页**；卡称 PDF 12–13 ⇒ 偏移 +8，与第二条 [13,15] 内部自洽，但缺可读 PDF 无法实证，故只报印刷页。试用路径：`datasets/lbook04/`（无 pdf）、`datasets/_audit/third_party_2026-11-26/tmp/sources/lbook.pdf`（损坏）。卡无 `quote` 字段，B3 无逐字引文可校。
formalization_notes: Dirichlet 特征与 L 函数的定义可直接形式化；定理 3.1 的 `loglog` 主项需要 `L(χ,1)≠0`（尤其实特征/类数公式），是该章后面才补的深结果，形式化时应作为显式假设或单独引理。
