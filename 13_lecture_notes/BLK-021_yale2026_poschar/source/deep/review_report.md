# BLK-021 / YL06 精读笔记 v1 · R4 独立红队审校（首轮）

- **审校者**：R4_yl06（独立审校；未参加 R1/R2/R3；本轮只读共享文件，只写私有区与本报告；未改稿、未改账本/notes/README/队列）。
- **日期**：2026-12-26（夜班首轮）。
- **被审版本**：`13_lecture_notes/BLK-021_yale2026_poschar/notes/BLK-021_精读笔记_v1.tex`（91,278 B；SHA-256 `8dff593eb33a6ee1850e3cc60a96e40e8a1fcf31caf7a3941aca466b78ac4af9`）；同名 PDF 24 页（414,606 B；SHA-256 `023aac1ab4736f1887f52f11e7f4047b752fa2a78143aee84055846f913334d0`）；`source/deep/claim_evidence.tsv` 105 行（35,284 B；SHA-256 `334e3e8bb442c53ec2bf0bac8b1578b0924646a985c0ab0813ed728bf03229c0`）。
- **冻结账本**：`source/deep/board_evidence.jsonl` 48 条（SHA-256 `8195bc8412fbbe4653f90dbe9fc8d6bcfd1d7d7ad6610b75fa61bc64964ba593`）；`transcript_audit.tsv` 220 块（SHA-256 `8225ec49d899d19fc25e7fa2be7f331e1ac7c228d0231fdd171a9027e6d83bb1`）。`source/deep/round1/` 的 v1 tex/pdf/claim 副本实测哈希与上列钉值一致（README 副本同为 `5cacfa8456059b6f4bf19db251ab143920d5eb8a059cc00899d61fb39f63e62b`）。
- **参考（只读，未采信其结论）**：Lead 的 `evidence_freeze_YL06.md`（含补核段）、`blueprint_review_YL06.md`；R2 的原始帧/账本与 crops；R1 的原始 `_local/asr/p01_v3.json`。派工单所列 `R3_yl06/R3_report_v1.md` 在目录中**未找到**（只见到 `stats_v1.json`、蓝图、样例与脚本）；不影响本次独立审校。

> **结论：REVISE／退修（首轮）。高 0 项、中 2 项、低 9 项。**
>
> 首稿不是长摘要：主线（Thm 1 → 滤过 → SL2 例 → H_e/L_e/Thm 2 → fake forms → 约化环引理/flow → 纯性 → gerbe outline）完整，evidence 宏与 claim 表机检 0 错，B043「不可约」的高置信原帧可复核，medium/low 的总分寸基本守住。但有两处**中**项必须先改：① B044 的 `e` 是**系数域**，稿子 L445 却注成「e 是一个幂等元」，并把板书的代数直积解释错了（E4 的证明本身正确，但应把幂等元改名为 ε）；② E1 把「j 是 A-线性」当作由 Theorem 1(2)(3) 推出，实际它是一条没有写进 Theorem 1 的额外相容性输入：只在 §12.1 的假设行里静默出现，§4.2 正文与 claim C090 却当既定事实（蓝图 V1 曾把它列为假设，定稿 §4.2 丢了）。在这两项销项、R3 交 v2 由同一 R4 复测前，**不得**记为首轮通过，也不得进入 D6 或登记「精读 v1 已完成」。

---

## 1. 统计与自报核对（R4 独立重跑）

机检脚本在私有区：`r4_mech_check.py`、`r4_checks2.py`；原始输出 `mech_check_out.txt`、`checks2_out.txt`、`pdf_text.txt`。下表全部为独立实测，不采用 R3 的 `stats_v1.json` 作输入。

| 项目 | R4 独立实测 | 与自报／说明 |
|---|---|---|
| 文件钉 | tex 91,278 B、PDF 414,606 B、claim 35,284 B，三哈希均等于派工钉值 | ✓；round1 副本同哈希 |
| 汉字 | `\begin{document}` 后去注释 13,073；含题头全文去注释 13,120；PDF `pdftotext` 抽得 13,795（含目录/页眉重排） | R3 自报 `tex_cjk 13124`，与我的 13,120 差 4（计法口径），同一量级；正文+附录均在 1.25–1.7 万目标内 |
| PDF | 24 页；A4；CJK 字体嵌入；`pdftotext` 无 U+FFFD、无「□」、无「??」；无缺字 | ✓ R3 自报 24 |
| 编译 | `xelatex` log：0 error、0 Overfull、38 条 Underfull、0 Missing character、0 undefined；40 条 hyperref「Token not allowed in a PDF string」 | ✓「0 error/无未解析引用/无 Overfull」；underfull/hyperref 为外观级警告，不阻断 |
| 展示公式 | 38 个 `equation` 环境，另 1 个 `aligned` 块；38 个编号连续 | ✓ R3 自报 38 |
| `\ev` | 正则 well-formed **86** 次、86 个不同证据号、无重复；provenance board_read 34 / speaker_stated 52；confidence high 57 / medium 29 / low 0；**ID、t=floor、confidence、provenance 对账 0 error** | ✓ R3 自报 86/86、34/52、57/29/0。原始 `\ev` 词串 87 次，多出的 1 次是 L18 的 `\newcommand{\ev}[4]` 定义本身，不是调用 |
| `\ev`→claim | 86 个 `\ev` 证据号全部被某行 `evidence_ids` 覆盖；无一个 `\ev` 用 low；52 个口述 \ev 的 status 全为 corrected 35/retained 17，无 uncertain | ✓ |
| claim 表 | 105 行，`YL06-C001`–`C105` 唯一；provenance 34/55/12/4；confidence high 65 / medium 40；derivation_confidence high 12 / medium 4；每行 `t_refs`、`evidence_ids` 非空且逐项时刻/序号一致；**confidence＝所引证据按 low<medium<high 的最小信度 0 error**；source_min 同值；无一行引 low | ✓ README/§15 的 105、34/55/12/4、65/40、12/4 全部对上 |
| 覆盖外扩 | 证据并集 99＝86（\ev）＋13（正文未内嵌，editor/external 同段补证） | ✓ README 的「13 个」对 \ev 部分为真；但正文还有 9 个**未用 \ev**的正向引用不在 claim 表，见 R4-Y06-L05 |
| 板书账本 | 48 条 B001–B048 连续唯一；high 15/medium 26/low 7；read_latex 空 B040/B041；superseded：B029/B030→B043、B032→B035；t 范围 60–7889.233 s；**48 条 frame 路径全部存在，帧名 `tHHMMSS_mmm.jpg` 与 t=floor 全部相符** | ✓ 派工统计。t 最大不是 B048(7220) 而是 B041(7889.233)；账本未按 t 排序，`min/max` 才算范围 |
| 口述账本 | 220 块 b001–b220；high 132/medium 68/low 20；status retained 59/corrected 138/uncertain 23；t 0–7882.93 s；**原 `_local/asr/p01_v3.json` 220 项：raw 去空白 220/220 与账本 raw 相同，start/end 220/220 相同** | ✓ R1 大账；raw 可信到「账本忠实转录 ASR」这一层（未回听音频） |
| `\ref`/标签 | 55 个 label 唯一；全部 `\ref`/`\eqref` 有定义；log 0 undefined | ✓ |
| note_locator | 35 个不同 § 编号全部真实存在（含 §12.1–12.6）；无错节。9 条标题只省略了行内公式（如 §5.1「定义：把 按轨道闭包滤过」、§8.2「{sigma Arth}」），编号仍对，非错引 | ✓ 结构相符 |
| 泄漏扫描 | tex 无真正的本机绝对路径（正则 `[A-Za-z]:[\\/]` 的命中全是 `\mathcal C\rightleftarrows…` 之类的数学误报）；无 R1–R4 角色码、无 round1/review 字样；**有 1 处 `_local`（L799）**。PDF 同：0 绝对路径、0 R1–R4、1 个 `_local` | ✗ 一处内部路径名，见 L04 |
| claim 文本残留 | `claim_evidence.tsv` C100 notes（TSV 第 101 行）有「**R4 应回查原帧/原块**」；C099 notes（第 100 行）「**草稿式形式化**」 | ✗ 内部角色码/流程语，见 L04 |

**机检结论**：`\ev`、t、confidence、provenance、claim 最小置信、`\ev` 覆盖、t_refs、结构标签这些硬闸门在 v1 上**全部真实通过**（不是照抄 R3 自报）。已知问题不在这些硬闸门，而在 B044 读解、E1 的隐含假设、以及低危编校/可读性/证据外延。

**已注意到但不算 finding 的几处**：9 条 locator 标题省了数学（编号对）；40 条 hyperref PDF-string 警告与 38 条 Underfull 只是外观级；B015 的括号「(and on compactly supported functions)」账本 note 说是旁白转述、非板上字，但正文紧接一句已把它归到口述 b038，可接受；`\ev` 的短号只印 B007/b019，不印 t/置信，读起来比旧例清爽。

---

## 2. 逐章结构 / 深度判断

| 节 | 判断 | 主要依据（简） |
|---|---|---|
| §1–§2 导读、一分钟结论、五步线 | 合格 | 「读完能回答的问题」具体，不是目录复述；§1 与 §2 两次总结有部分重叠（L08）。 |
| §3 谱侧目标、两条动机、迹形式 | 好 | `Fun(Bun_G(F_q))≃Γ(L^arith,ω)`、Mitya 之问、Arthur 重数动机、trace 模板都有；反向为何不行按 b010–b012 只作「紧对象」说明；E2 的模板/方向忠实。 |
| §4 Theorem 1 → 自由生成 E1 | 结构好，**有中项** | 三条逐条对原板 B007；「集中 0 次」主语是 A 不是 Γ(ω) 的边界点得清楚；但 L197 把 j 的 A-线性当 (2) 的推论，见 M02。 |
| §5 幂零滤过、AG 支撑、Frobenius 迹 | 好 | Fil 定义、Nilp≤e、T*[-1] 的 shift/Tate 谨慎、B013 被手遮不补、B014 的 Fil_e=QC 存疑只作导航，均守住。仅 L255 有 `(1)`/`Φ` 残留（L03）。 |
| §6 G=SL2 小例（E3） | 好 | 正合列/`Fil_0=kerΣ`/商一维的线性代数正确；`∫v_Poin=0` 引 b043 高；群胚 1/|Aut| 只作低危备注不当公式。仅 L658 的式号坏了（L02）。 |
| §7 JM、H_e、Arthur 的 SL2、L_e、Theorem 2 | 好 | 线性重约、可连通分支、|g|^{±1/2} 需选 √q、L_e^{⊗2}≃O、e 偶时 O、正负支分解、non-canonical、Vect^♡/usual sense 的 medium 限定均在；Theorem 2(1) 不写死公式，只给口述（b057 low 明标）。 |
| §8 fake forms、eigenfunction→Arth、约化环引理、flow、纯性 | 核心，**有中项** | V. Lafforgue 观察按 B028 high；B042/B043 高纯正确、量词限定好（只对 eigenfunction 产生、半单、非「所有半单参数」，no proper parabolic/factor）；E4 证明数学正确但把板读 e 读错（M01）；E5 条件化且不是严格证明，标得诚实；纯性只按 Deligne/Lafforgue 引用。 |
| §9 构造 outline（gerbe、Lie 分级、Clifford、Preygel、Heisenberg） | 合格 | 全段标明 outline；B036–B039/B046–B048 medium 与「连接符没读清不补」到位；未把 Clifford/矩阵分解当已证定理。 |
| §10 边界问答（cuspidal、Whittaker、Lusztig–Spaltenstein、pseudo-Eisenstein） | 好 | pseudo-Eisenstein 与真正 Eisenstein 的区分、广义 Whittaker「不知道对偶是什么」、special nilpotent 的猜测不升格，都对。 |
| §11–§15 速查、推导工作台、术语、自测、证据说明 | 结构整齐、可读性有小问题 | §11 公式表条件列可用；§12 的 E4 证明与正文重写、E1/E3/E5 也重述（L08）；§15 的自报计数及「无 Overfull」等与实测相符；L01/L04/L07 见清单。 |

**是不是定义–推导–例子结构**：是。不是「讲稿翻译 + 摘要」：§4 有 A-模读法、§6 有可手算的 SL2 正合列、§8.3 有完整 E4 证明与反例、§8.4 有 flow 逆否的形式化；每节基本按「定义/条件 → 推导 → 边界」展开。

**深度与克制**：没有为显得深刻而新造定理的明显例子，也没有拿「整理者按」冒充讲者定理（E4 明标 editor_derived，E5 只作 speaker_stated 的复述加条件化）。唯一捏造出的解释是 B044 的「e=幂等元」（M01），以及 E1 把 A-线性当成既定（M02）。B043 的 high 原文我亲自看过，不是滥用旧 low B029/B030；B014/B012–B013/B019–B020 的存疑/大纲/只作性质都到位；Deligne/Laurent Lafforgue 纯性、ε 因子、V. Lafforgue 观察、pseudo-Eisenstein 均只按引用或确认为 Remark。

**可读性/篇幅/注水**：总量 13,073 汉字（约 24 页）在 1.25–1.7 万目标内，主文（§3–§10）约 7,683，附录 §11–§15 约 3,531（27%），前文导航约 1,719。对读过几何 Langlands 的读者可独立读懂，但需要跟着 `L^arith/L^rest`、两套 e 和大量灰度小证据号。**没有严重注水**；但「每个概念只在最合适处完整讲一次」在推导工作台未完全做到：E4 的证明在 §8.3 与 §12.4 两次完整出现，E1/E2/E3/E5 同样重述（文字非逐字，语义重复）。建议压缩（L08，低，不阻断）。

---

## 3. 发现清单（按严重度；未销项一律 OPEN）

### 高：0 项

未发现高严重度错误：没有把 low 当定理/公式；没有把 B043 的不可约扩张到「所有半单参数」；没有把 L_e 的构造 outline 说成已证；没有把 low B014 的 Fil_e=QC 当公式；没有伪造高置信公式。B043 的原帧亲自看过（下节）。

### 中

#### R4-Y06-M01【中｜OPEN】B044 的 `e` 是系数域，不是幂等元——E4 的读解/注文与证明符号冲突
- **定位**：tex §8.3 **L443–445**（引文与紧接的「板上的 M=e、×e 是简写，表示 e 是一个幂等元、M 是它给出的直因子」）；连带 §12.4 L670–680（证明里令 `e:=m/χ(m)` 作幂等元）、§11 速查 L627（`M=ke, e²=e, A≃k×A(1−e)`）、claim `YL06-C097`（TSV L98，证明称 e 幂等）与 `YL06-C098`（L99，又说 e 记系数域）。
- **问题**：B044 的板书原文是 `Then M=e, A≃A_0×e as algs.`；这个 `e` 是**系数域**（板上首行写 “any reduced comm. ring / e = Q̄_ℓ” 一类的字；口述 b115 明确说 “M, of course, is isomorphic to E, and A is isomorphic to A0 times E as algebra”）。故 `M=e` 意为「一维子模 M 就是系数域 e（作为 1 维 k-空间）」，`A≃A_0×e` 是以**域 e** 为直因子的直积，并不是说「e 是一个幂等元」。稿件在 L456 自己也说 B045 的 `e[x,y]`「e 是系数字母（与前面系数域记号一致）」，与 L445 自相矛盾。
- **我亲自看到的依据**：B044 原帧 `frames/scan15/t011145_000.jpg`（t=4305，R2 账本 medium）：`Pf. A=Exc_{H_e} any reduced comm. ring / e=…; Suppose M⊂A some 1-dim'l submodule. Then M=e, A≃A_0×e as algs.`（已放大 `r4_B044_top.png`/`r4_B044_conclusion.png`）；同板下半 B045 的 `e[x,y]/(xy,y^2)⊃e·y` 也使用 e 作域；口述 b115（corrected，medium，t_start 4248.72）逐字如上。
- **后果**：作为板读注文，「e 是一个幂等元」是**额外捏造的解释**，不是板书；E4 陈述把 `A≃A_0×e` 读成含幂等元的代数式会误导读者；而且与文中幂零元 `e`、系数域 `e` 三义冲突。**证明本身（L672–678）在数学上是对的**：取 0≠m∈M，有 am=χ(a)m，reduced 给 χ(m)≠0，ε:=m/χ(m) 是幂等元，M=kε，A≃k×A(1−ε)；反例 R=k[x,y]/(xy,y²)、M=ky 也正确。要改的是对板上 e 的身份，以及把幂等元换名。
- **建议修法**：① 删 L445 的「e 是幂等元」整句；改为「板上 e 是系数域（口述 E；见 B045），M≅e；A≃A_0×e 是对系数域 e 的代数直积」。② §12.4 的证明把幂等元一律改名 `ε:=m/χ(m)`，写成 `M=kε`、`A≃k×A(1−ε)`、`Aε→k`；§11 L627 同。③ C097 claim_text 同步改名，C098 保持「e 记系数域」；不要再说 B044 的 e 是幂等元。
- **v2 复测**：检索 `幂等元`、`M=e`、`A_0×e`；确认 §8.3 引文后不再把 e 叫幂等元；§12.4/§11 全部用 ε；C097 与 C098 的 e / ε 一致。

#### R4-Y06-M02【中｜OPEN】E1 把未证、未在 Theorem 1 内的「j 是 A-线性」当成 (2)(3) 的推论
- **定位**：tex §4.2 **L197**（「于是 (2) 的映射 j 是 A-线性的：j(ab)=a·j(b)」）及 L204–212 的结论；§12.1 **L640–648**（假设里列「j:A→V 是 A-模同态」，又写「这正是 Theorem 1(2)」紧接在 `j 单射` 后）；claim `YL06-C090`（TSV L91，derivation_confidence=high，notes 只说「A 由张量作用在 Γ(ω) 上（标准）」）与 `YL06-C091`（L92，明说「不引入新的几何假设」）。
- **问题**：B007 的三条（我看了原帧）分别是 (1) Γ(O) 在 coh deg 0 且 reduced；(2) Γ(O)→Γ(ω) **单射**；(3) `1∈Γ(O)` 对应 Poincaré 函数。**(2) 只给 j 单射；(3) 只给 j(1)=v_Poin；没有一条说 j 与 A=Γ(O) 的作用相容。** b019–b024 的口述只把 1↔Poincaré 与「(Exc·Poinc fn) 是 free rank 1」作为断言（b021 high），没有给出 j(ab)=a·j(b) 的证明或由来。要让「由 (2) 的单射性得 `ker μ=0`」成立，必须另知 μ=j，即 j 是 A-模同态。**蓝图 v1 第 17 行曾把它写成假设（「Langlands 等价与 A-作用相容」），定稿 §4.2 却变成事实，§12.1 又反而把它列为 E1 的前提、还说「不引入新的几何假设」**——自相矛盾。
- **复算看法**：**条件命题本身正确**：若 A 交换 k-代数、V 是 A-模、j:A→V 是 A-模同态、j 单射且 j(1)=v_Poin，则 μ(a)=a·v_Poin=j(a) 单射，A≅A·v_Poin；不假设 Γ(ω) 自由；不用 Thm1(1)。问题只在「实际 j 有 A-线性」未被证明：§12.1 虽在假设行写了 j 是 A-模同态，§4.2 与 C090 却把它当定理推论，C091 还说「不引入新的几何假设」，所以「三条合起来推出自由秩 1」这一段**不是只由 (2)(3) 得到的**。
- **建议修法**：在 §4.2 把 A-线性从「于是」改成显式前提：「**整理者补的标准结构假设**：Frobenius 迹映射 j 与 A=Γ(O) 的作用相容（等价地 j 是 A-模同态）；Theorem 1 本身只给 j 单射与 j(1)=v_Poin。若接受此相容性，则有…」。或给出由构造/自然性得到该相容性的理由（本讲未述）。把 C090 的 derivation_confidence 降为 medium（或注明是条件推导），改 C091 的「不引入新的几何假设」；§12.1 的假设处写明缺这一条。
- **v2 复测**：检索「A-线性」「相容」；确认 §4.2 紧邻处有「假设/相容/不是 Theorem 1 的内容」字样；C090/C091 文本与 derivation_confidence 已改；不能仍把「由 (2)(3)」写成无条件推出。

### 低（建议 v2 一并修；未改前仍 OPEN）

#### R4-Y06-L01【低｜OPEN】「约 25 分钟的问答」与实际时长不符
- **定位**：tex §13.2 **L719**：「本讲在致谢（“OK, thanks everyone.”，约 b204 之后）后进入约 25 分钟的问答」。
- **依据**：b204 t_start=7401.52（02:03:21），末块 b220 t_end=7882.93，视频末 7889.266，最后可解码帧 PTS 7889.233。b204 后到视频末 = **487.7 s ≈ 8.1 分钟**（到末块 raw 文本末 481.4 s ≈ 8.0 分钟），不是 25 分钟。b205（7441.07）起是问答；b204 本身以「thanks everyone」收束报告。
- **修法**：改「约 8 分钟（02:03:21–02:11:29）的问答」/「约 8 分钟」；若指全程问答（约 5000 s 起），另句写清。别动 §10 的 5000–6250/7440 说法（那两句分指别的区间，未核以外不另判）。

#### R4-Y06-L02【低｜OPEN】§12.3 的式号 (6.1) 是坏引用；且「题\\式」被排版断行
- **定位**：tex §12.3 **L658**：`$\Sigma:H\to\bar{\mathbb Q}_\ell$ 为题\\式 (6.1) 中的映射`。
- **依据**：aux 里 `eq:sl2-seq` 的编号是 **13**（`\newlabel{eq:sl2-seq}{{13}{9}…}`），PDF 第 9 页该列也印 (13)；全文方程按 article 全局 1–38 编号，**没有 (6.1)**。`\\` 使 PDF 断成「…为题」换行「式 (6.1) 中的映射」（PDF 第 19 页）。
- **修法**：改成 `\eqref{eq:sl2-seq} 中的映射`（或「§6.1 的式 (13)」），删 `\\`。
- **v2 复测**：PDF/tex 不再出现 `(6.1)` 与「题\\式」。

#### R4-Y06-L03【低｜OPEN】§5.2 残留「由 (1) 中 Φ 的幂零性」——(1) 不相干、Φ 未定义
- **定位**：tex §5.2 **L255**：`由 (1) 中 $\Phi$ 的幂零性，$\Nilp$ 本身也是「$\varphi$ 幂零」的 locus。`
- **问题**：前文 (1)=`eq:langlands-recap` 的两条等价，没有幂零性；全文其余处写小写 `$\varphi$`，`Φ` 只此一次。很可能是旧稿编号/大小写残留，读者会找不到「(1) 中的 Φ」。
- **修法**：改成「由 $\varphi$ 的幂零性，$\Nilp$ 本身就是『$\varphi$ 幂零』的 locus」或直接删该理由（由 B012 的 Λ=Nilp 定义已足）。

#### R4-Y06-L04【低｜OPEN】内部流程痕迹进公开层：tex L799 的 `_local`；claim 表 C100 notes 的「R4 应回查…」与 C099「草稿式形式化」
- **定位**：tex §15 **L799**：「原帧只在本地 `\texttt{\_local}` 私有区」（PDF p.24 同印）；`source/deep/claim_evidence.tsv` **L101**（C100）notes：「…不能把本稿的 E5 当作已严格证明的定理；**R4 应回查原帧/原块**。」；**L100**（C099）notes：「derivation_confidence=medium（**草稿式形式化**）」。
- **问题**：公开稿出现私有目录名 `_local`；随稿交付的 claim 表出现角色码 R4 与对审校的任务指令、稿内自评「草稿式」。R1–R4 角色码/审校轮次不进公开层是硬约定；与「无角色码」的机检目标不符（tex 本身 0 个 R 码，但 claim 表有）。
- **修法**：tex L799 改为「原帧不随稿发布，只在私有工作区」；C100 notes 删最后一句（保留「不能当作严格证明」的事实）；C099「草稿式形式化」改中性「只有口述式形式化，非严格证明」。重扫 `R[1-4]|_local|草稿|回查`。
- **v2 复测**：tex/PDF/claim/README 扫描 `R4|R3|R2|R1|_local|回查|草稿式` 为 0 或只剩非角色含义的合法项。

#### R4-Y06-L05【低｜OPEN】9 个正文正向证据引用不在 claim 表（不是 `\ev`，但 README 的「13 个额外」账没算它们）
- **定位/清单**：`YL06-B001`（L717）；`b004`（L704）；`b050`/`b051`（L618）；`b063`（L621）；`b098`/`b099`（L751）；`b139`/`b140`（L754）。它们都真实存在（无假号），但不是 `\ev` 调用，也不在任何 claim 行 `evidence_ids` 里。
- **事实**：我抽取 tex 里所有 b\d{3} 与 B\d{3}（含短号、含正文散文里的引用），剔除 86 个 `\ev` 的 ID，再与 claim evidence_ids 并集求差：共 23 个。其中 14 个是**正当的非 claim 提及**（被取代 B029/B030/B032/B035；低/uncertain 注记 b034/b041/b057/b155/b183；chunk 重叠 b048/b049/b100/b149/b150），**剩 9 个是支持断言的正向引用**，上列。README 的「另引 13 个正文未内嵌的证据号」只包括有 claim 行的；这 9 个不在其中，读者按 §15「逐条时间与置信见 claim_evidence.tsv」会查不到。
- **修法**：为这 9 个补 claim 行/并入已有同文行的 evidence_ids+t_refs（note_locator 用实际节；confidence 取 ledger 原值），或把散文里的号删掉改交叉引用；README 的「13」改为新的实数并注明另有的 caveat-only 提及。

#### R4-Y06-L06【低｜OPEN】Ben-Zvi、Venkatesh 两姓名只由 medium/uncertain 的 b205 给出，正文只引了 high 的 b206
- **定位**：tex §9.1 **L489**、§10.2 **L573**（`\ev{t=02:04:32}{b206}{high}{speaker_stated}`）。
- **事实**：b205（t=7441.07–7471.92，**medium / uncertain**，R1 note「Ben-Zvi 为保守姓氏校正」「'they representation' 疑 theta 但未改」）corrected 才含「Ben-Zvi and Venkatesh」；b206（high，7472.4–7489.41）只说「joint with them」「spectral relative Langlands」，**没有名字**。b205 既未在 tex 出现、也不在 claim 表。→ 把两个名字当 high 事实引，依据不足；不是说讲者没说，而是名字转写的置信没标。
- **修法**：在 L489/573 补 b205 的 \ev（medium/uncertain），或写「与两位合作者（转写作 Ben-Zvi、Venkatesh，b205 medium 未核）合作」；把名字加入 claim 行并写 confidence=medium/status uncertain。不要给这两个名字 high。

#### R4-Y06-L07【低｜OPEN】E6 的 provenance 分类与正文自述冲突；§1.3 仍写「E1–E5」
- **定位**：tex §12.6 **L696**「本稿不在 `\texttt{editor\_derived}` 中给它补证明，只把它记作讲者的声明」；claim **C101（TSV L102）** 的 provenance 仍为 `editor_derived`、derivation_confidence=medium（计入 12 条 editor 行）；§1.3 **L104**「整理者推导（E1--E5）」——实际工作台有 E1–E6。
- **问题**：E6 只是「不补证」的索引说明，不该以 editor_derived 计入「整理者补」；分类与自述互相打脸。§1.3 的范围陈述漏 E6。
- **修法**：C101 拆两行（B015 一条 `board_read` medium；b038;b039 合并一条 `speaker_stated` medium），或保留 editor_derived 但把 E6 明确降为「索引说明、非推导」并从 editor_derived 的补证计数中剔除（derivation_confidence 留空并说明）。§1.3 改 E1–E6；README/§15 的 editor 计数 12→11（若改）。
- **v2 复测**：逐条读 12 个 editor 行，确认不含 C101；§1.3 覆盖 E1–E6。

#### R4-Y06-L08【低｜OPEN】推导工作台把正文的 E1/E2/E3/E4/E5 再写一遍；§1 与 §2 两次总结，附录偏重（低度冗余，不到「注水」）
- **定位**：§12 全文（L634–696）对 §4.2（E1）、§3.3/§12.2（E2）、§6.2（E3）、§8.3（E4）、§8.4（E5）的复写；尤其 E4 的证明在 §8.3 L447 与 §12.4 L672–678 两次完整出现；§1 与 §2 都是全讲总览。
- **量**：正文（去注释）13,073 汉字；主文 §3–§10 7,683，附录 §11–§15 3,531（27%），前文导航 1,719。逐字不重（12-gram 重合不到 1%），但语义多重复。
- **判断**：总量在目标内，不算注水到要退修；但按「每个概念只在最合适处完整讲一次」，工作台只该留正文没说的**假设/量词/反例/玩具**（如 E1 的边界失败、E3 的 k² 玩具、E4 的 e 身份修正），其余指向正文即可；可省约 500–1000 字，读者负担会小。
- **修法（不阻断）**：§12 改「条件与失败边界清单」并回引 §4.2/§6.2/§8.3/§8.4；§1 与 §2 合为一节或把 §2 改成一句路线图；不要在压缩时删 E4 的证明/反例本身（§8.3 保留完整证明即可）。

#### R4-Y06-L09【低｜OPEN】B007 左上角的 joint-work 署名未收
- **定位**：B007 原帧 `frames/scan15/t001200_000.jpg`（t=720，high）**左上角**板书：`Everything today: joint w/ Gaitsgory & V. Lafforgue.`（R2 的 B007 `read_latex` 没录这一栏，所以只读账本会漏）。正文仅以「Arinkin–Gaitsgory 的理论」「V. Lafforgue 的观察」提到两人，**从未说今日报告是与他们的合作**（§4 三条陈述处 L175 只引 B007 的 Theorem 1）。
- **判断**：不影响数学；属署名/归属完整性（尤其公开稿是中文精读，读者会把这当作讲者个人的定理）。
- **修法**：在 §4 开头或来源说明加一句：「B007 原帧左上角另记：今日内容与 Gaitsgory、V. Lafforgue 合作。」（不写讲者实名，仍可写板上的合作者）。或至少在 §15 的已知限制注明该栏未收。若加入，按 high 板读。

### 其他观察（不计 finding，供 v2/Lead）

- 9 条 `note_locator` 的行内数学被抽掉（§5.1「把 按轨道闭包」、§6.2「读出 与商」、§7.3「线丛 与」、§8.2「半单的 {sigma Arth}」）；§ 编号全对。可不改，或在 TSV 里补 plain text 数学（如 IndCoh_Nilp、Fil_0、L_e）。
- 38 Underfull + 40 hyperref PDF-string 警告不阻断；若顺手，用 `\texorpdfstring` 清 40 条。
- `\ev` 无空格四参、t=floor：52 个口述 all corrected/retained（corrected 35 / retained 17）、无 uncertain/low；86 个 unique 全用一次。这个纪律值得保留。
- 原帧未在公开层：tex 无 `\includegraphics`（已查），PDF 无图；只出现 `_local` 一词。

---

## 4. 我亲自回查的原帧与 ASR（不只读下游账本）

### 4.1 原帧（我自己打开原图/自裁放大，不是只看 R2 的 read_latex）

| 证据/时间 | 我打开的文件 | 我实际看到 / 与稿件核对 |
|---|---|---|
| **B043 @4182.0**（key） | `R2_yl06/frames/key/t010942_000.jpg`（1280×720 原帧，SHA256 eeee671a…）；自裁 `r4_B043_statement.png`、`r4_B043_sigma_top.png` | 右栏三行：`Then σ^{Arth} is irreducible` / `(it does not factor through` / `a parabolic subgp.)`；讲者在右侧但不挡字。左栏：`We obtain a semisimple W_X→H_e(Q̄_ℓ)`、下方 `← SL_2×W_X→G^∨(Q̄_ℓ)`、底 `W_X↑` 与 `Lafforgue's Langlands param.` 斜箭头。→ **B043 的 high 成立**；稿中「只对 eigenfunction 得到的半单 σ」「不经过真抛物子群」的限定与图一致；没有把 B043 当「所有半单参数都不可约」。上标看起来是 σ^{Arth}（与账本同读法）。 |
| **B042 @4150.0**（key） | `frames/key/t010910_000.jpg` | 左板 `Applications: f∈gr^e Fun_c(Bun_G(F_q)) an eigenfn for Exc_{G∨}, or even better Exc_{H_e}`；右板上半同样 `We obtain a semisimple…`，两行箭头 W_X→H_e 与 SL2×W_X→G，底部 Lafforgue's Langlands param. 斜箭头。→ 稿中 §8.2 的引用、箭头方向、半单词与 B042 一致；`σ^{Arth}`/`σ^{arth}` 的大小写区分**字形细**，按账本读法，未另凭图像强定（见未决）。 |
| **B044 @4305.0**（scan15） | `frames/scan15/t011145_000.jpg` + 自裁 `r4_B044_top.png`、`r4_B044_conclusion.png` | 整板：`Pf. A=Exc_{H_e} any reduced comm. ring / e=Q̄_ℓ`（e 为系数域）；`Suppose M⊂A some 1-dim'l submodule.`；`Then M=e, A≃A_0×e as algs.`。→ **e 是域，不是幂等元**；稿 L445 的注错（M01）。同板下半的 `(Counterexample: e[x,y]/(xy,y^2) ⊃ e·y.)` 在邻帧可见。 |
| **B045 @4350.0**（scan15） | `frames/scan15/t011230_000.jpg`、`crops/ringcounter_4350.png`（局部被裁但可读）、`r4_B045_counter_1280.png` | 原帧下半：`Counterexample: e[x,y]/(xy, y^2) ⊃ e·y`（分母的 y² 小但可辨；⊃ 是形近读法）。→ 正文 §8.3 公式与 B045 medium 限制一致；e 与 B044 一样是系数域。稿件只作「非约化反例」且标 medium，对。 |
| **B007 @720.0**（scan15） | `frames/scan15/t001200_000.jpg` | 全板无遮挡：`Thm. 1: 1) Γ(L^{arith}_{G∨},O) is in coh deg 0, and is a reduced commutative algebra. 2) Γ(…,O)→Γ(…,ω) is injective. 3) Under (Langlands), 1∈Γ(…,O) ↔ Poincaré fn (fn of Poincaré sheaf).`；**左上另有** `Everything today: joint w/ Gaitsgory & V. Lafforgue.` → 三条与 §4.1 逐字相符；左上的 joint-work 署名未收（L09）。 |
| B038/B039/B047 等 | 只核了账本/口述，没有逐张重看全部原帧（见范围限制） | — |

观察：原帧上确实有反复的「Poincaré」「Lafforgue」等手写连笔；上标 arith/arth 的字母高矮在 720p 下难分。R2 把 arith/rest 上标一致记作 medium 的谨慎是对的；R4 未以放大强行改其置信。

### 4.2 我亲读的 ASR block（raw 与 corrected 都看；不是只看 corrected 或下游报告）

- 重点逐块：**b019–b024**（1↔Poincaré、free rank 1、primes 约定）；**b043–b047**（SL2 例、Σ/∫、H_e、线性重约）；**b050–b051**（|g|^{±1/2}、√q）；**b055–b058**（Tate twist、L_e、Thm2(1) 的 low 不确定）；**b062–b063**（usual sense）；**b069**（μ2 recipe）；**b079–b086**（ε 因子、Deligne/L. Lafforgue、1 的 const fn.、top graded piece）；**b098–b101**（V. Lafforgue eigenfunction→cuspidal、fake discrete）；**b111–b117**（semi-simple σ^Arth、irreducible 的 parabolic 口径、**b115 的 M≅E、A≅A0×E**、反例）；**b119–b128**（isolated 点、flow：cochar、只改 Frobenius、non-constant、to sigma Arthur）；**b134–b135**（Tannakian、weight 0 → Ramanujan）；**b139–b140**（weight0 只看 W_X、要补 √q 才是 Langlands 参数）；**b142–b150**（cuspidal、constant term、pseudo-Eisenstein、约化→isolated 的复述、L² 期待）；**b152**（0th term = span of Poincaré）；**b176–b206**（grading、nilpotent、Killing 的 degree −2、Heisenberg、正交丛/Clifford、Preygel、G_m、q^{-1}(0)、thanks、Ben-Zvi/Venkatesh、relative Langlands）；**b215–b220**（derived Satake、singular support、Lusztig–Spaltenstein、special nilpotent 猜测、末尾）。
- 我亲自跑了 `_local/asr/p01_v3.json` 对 `transcript_audit.tsv` 的 raw：**220/220** 去空白后相同，start/end 220/220 相同（见 §1）。**没有回听音频**，所以仅能确认「稿与账本/ASR 文本一致」，不能确认同音/否定/量词听辨本身。
- 关键对照结论：
  - b115 的 `M, of course, is isomorphic to E, and A is isomorphic to A0 times E as algebra.` 直接反证 L445 的「e 是幂等元」→ M01。
  - b021 只有 `the excursion submodule generated by the Poincaré function ... is actually a free module of rank 1` 的断言，前后无 `j is A-linear` 之类的话 → M02。
  - b112–b113 的 irreducible 口径、b125–b128 的 flow、b134–b135 的纯性、b140 的 twist 警告，均与 §8 的文字一致（没有超出）。
  - b204 的 thanks 在 7401.52 起、结束后只有到 7882.93 的问答文本 → L01 的 8 分钟。

---

## 5. 通过的关键复算（我自己算，不借下游稿）

| 项 | 结果 |
|---|---|
| E1 的条件命题 | **正确（在 A-线性假设下）**：若 j 是 A-模同态、j 单射、j(1)=v_Poin，则 μ(a)=a·v_Poin=j(a)，ker μ=ker j=0，A≅A·v_Poin；不声称 Γ(ω) 自由、不用 Theorem1(1)。**缺的只是实际 j 的 A-线性**（M02）。 |
| E2 迹形式 | **通**：F:C⇄D:G、F 保紧（⇔连续右伴随）＋自然变换 FT⇒SF ⇒ tr_C(T)→tr_D(S)；反向 IndCoh→QC 不保紧故不套模板。B005 与 b010–b012 的文本支持；template 的 ⇒ 与板上的「→」只差记号。 |
| E3 SL2 正合列 | **通**：正合列在 Q̄ℓ 处给 Σ 满射、在 Fun_c 处给 Fil_0=kerΣ，商≈Q̄ℓ；`v_Poin∈Fil_0` 需 b043 的 Σv=0（高）；不依赖 Σ 显式值。k²、Σ(x,y)=y 的玩具：ker=ke₁、商=k，**对**。 |
| E4 约化环引理 | **数学通**：0≠m∈M，am=χ(a)m（a↦χ(a) 是 k-代数同态：χ(1)=1，χ(ab)=χ(a)χ(b)）；m²=χ(m)m，reduced⇒m²≠0⇒χ(m)≠0；ε=m/χ(m) 幂等，M=kε，A=Aε×A(1−ε)≅k×A(1−ε)；εA→k 与 c↦cε 互逆。未用有限型/有限维。**不改的是这个证明；改的是符号 e（M01）**。 |
| E4 反例 | **通**：R=k[x,y]/(xy,y²)，M=ky（y∉ideal，1 维；x·y=0、y·y=0，故 M 是子模）；y²=0 非约化；若 M=Re，e=cy，e²=c²y²=0⇒e=0⇒M=0 矛盾。**对**。 |
| E5 flow（条件式） | **通（作为口述的条件化，不是严格证明）**：σ 半单、孤立；若可约（不经过 proper parabolic/特征收缩子群口径），则存在 λ:G_m→H_e 使 σ 因子过 λ 的中心化子；σ_t(Fr)=λ(t)σ(Fr)、其余生成元不变；λ(t) 中心化 σ 才能保持关系（讲者 b128）；非恒定、t=1 回 σ ⇒ 不孤立，矛盾。这是口述的逆否，不是板读定理；稿件限定到位。 |
| E6「迹送滤过」 | **只按讲者话转述**：B015 medium 的原话是 "By trace of Frobenius this gives a filtration on Γ(ω) (and on compactly supported functions)"，没有给自然变换/滤过层的构造；§12.6 没有补证明是对的。只是 provenance 分类与「E1–E5」范围要改（L07）。 |
| 有争议处的克制 | B042/B043：只用 high 新号；不用旧 low B029/B030。B014/B012–B013：未补死式。B019/B020：只性质/outline。B044–B048：medium 及连接符存疑保留。Deligne/L. Lafforgue/ε/V. Lafforgue：只引。**均通过（除已列 M01）。** |

---

## 6. 范围限制 / 未决（全部 OPEN，待 v2 复测）

**范围限制**：
1. **没有回听音频**；只读 R1 的 raw/corrected，并独立验证 raw ASR JSON 与账本 raw 220/220 一致。同音、否定、量词、连笔上标的最终听辨/视辨不由我保证。
2. 原帧是**抽样**：亲自看了 B007、B042、B043、B044、B045 五张原帧和自裁放大（约 9 个 crop）；其他 B 号只读了账本/口述（B008/B014/B019/B020/B031/B038/B039/B047 等）。没有逐张重读 48 帧，也未重跑 R2 的全帧扫描/重新评级；对 R2 的 medium 读法（B044 的 `over`、B045 的 ⊃、B046/B047 的连接符）按账本限定，未独立改级。
3. 未查外部论文；对 Deligne/Laurent Lafforgue 纯性、Tannakian、JM、正交丛/Clifford 的**表述自洽**负责，未核其历史归属/标准原文；讲者身份未核（本稿不写实名是对的）。
4. 只审 v1；本轮无 v2、无复测。没改任何共享文件；只写本报告与私有区（`r4_mech_check.py`、`r4_checks2.py`、`dump_blocks.py`、`mech_check_out.txt`、`checks2_out.txt`、`pdf_text.txt`、`all_blocks_dump.txt`、`all_boards_dump.txt`、`r4_B0*.png`、`page-*.png` 等）。
5. 未审 README、metadata、队列、团队登记（不在本轮范围，且不得改）。派工单所列 `R3_report_v1.md` 盘上未见；不影响独立审校。

**未决（OPEN）**：
- **R4-Y06-M01**：B044 的 e=系数域；改 §8.3 注、§12.4 幂等元改名 ε、§11、C097，并让 C098 自洽。v2 复测 quoted text/符号扫描。
- **R4-Y06-M02**：E1 的 A-线性必须显式列为整理者补的相容性假设（或另给根据）；C090/C091/derivation_confidence/§12.1 同改，不得再写「只由 (2)(3)」「不引入新的几何假设」。
- **R4-Y06-L01 … L09**：逐项按上表修；L08 可经 Lead 同意只修部分但须记明；L09 署名建议补。
- **不要求消除的「未核」**（v2 也不得升格为已核）：B042/B043 两个 σ 上标的逐字大小写；B044 的 `over`/`M=e` 字形、B045 的 ⊃、B046/B047 的中间连接符；L^arith/L^rest 上标连笔；flow 没有干净板书；E5 的 σ_t 精确式/自然变换；Theorem2(1) 的精确式（b057 low）；讲者身份/机构。
- **v2 复测建议**：R3 交 v2 后，我先重跑 `r4_mech_check.py`/`r4_checks2.py`（或同逻辑脚本）与 hash；按 M01 修改点读 §8.3/§12.4/§11/C097 原文；按 M02 读 §4.2 L197 相邻与 §12.1，查「相容/假设」；再抽查新增的 claim 行（L05/L06）t/conf/prov；重数 editor 行数。**高 0/中 2 未清前不写 PASS；本首轮不是通过。**

---

*R4_yl06 · 2026-12-26 夜班首轮 · 报告完*

---

# 第二轮复测（v2）· R4_yl06

- **复测者**：R4_yl06（同一 R4 原人；未参加 R1–R3；本轮只读复核，未改稿、未改账本/README/队列）。
- **复测日期**：2026-12-26 夜班第二轮。
- **v2 钉（实测均等于 Lead 消息）**：`notes/BLK-021_精读笔记_v1.tex` 87,271 B，SHA-256 `ee6ca1fe091d8b03dcd26d0cacf1304161da55d62ca3964ca79c1c9abcf581bf`；同名 PDF 23 页，409,649 B，SHA-256 `c703988d29c7a33bdaae1bedae6f80bb4d5d345f2c180ecd937a5787e9aa8033`；`source/deep/claim_evidence.tsv` 115 行（含表头 116 行），38,591 B，SHA-256 `0e6214e3df5202dada5e3f3274db9eb422462a75e6d508d94f3293dba0433b1c`；`claim_evidence_README.md` 3,406 B，SHA-256 `e9e8ce77502c64e47446e75dcfdaadf7cb22a0b77f1976108217b8f0c9218c41`。
- **旧版本未动**：round1 的 v1 tex/pdf/claim/README 副本哈希仍为 `8dff…`/`023a…`/`334e…`/`5cac…`；本报告追加前两副本哈希仍为 `EA93229AB00FCB3F319D862746DEE769042E7AECC71CF6F66C566F2263195381`。`round1_hashes.json` 本轮按登记更新（目录里同时出现首轮 R4 报告副本），这是登记动作，不是被审稿或账本被改。`board_evidence.jsonl`（`8195…`）与 `transcript_audit.tsv`（`8225…`）哈希未变。
- **本轮读取**：v2 tex 全部 755 行（并对 v1→v2 全文 diff 逐段读）、claim 115 行（读 diff 与新增行）、README；重跑 `r4_mech_check.py`/`r4_checks2.py`（原输出另存 `v1_*` 对照）；重抽 v2 PDF 文本并渲染目视 v2 第 7、12、18、22 页（其余页文字抽检）；重开 B044 原帧裁图。**未回听音频**。

> **复测结论：PASS — 精读 v1 候选／质量 B；D6 由 Lead。**
> **高/中：0／0**（首轮两个中项全部 **CLOSED**）。首轮低 9 项：**L01–L08 CLOSED；L09 部分残余（低，仍 OPEN，明确不阻断本 PASS）**。另有 2–3 条非阻断的小观察（见本轮第 3 节），不计 finding，不影响 PASS。此 PASS 只表示首轮 R4 的中项清零、实质修完、机检通过；**不代替 Lead 的 D6（正式 PDF/元数据/条目校验/登记）**。

## 第二轮 1. v2 机检与自报核对（R4 重跑）

| 项目 | v2 独立实测 | 与自报／v1 对比 |
|---|---|---|
| 哈希／页数 | 上列 tex/PDF/claim/README 均等于钉值；PDF 23 页（v1 24 页），A4，409,649 B；字体内嵌、无 tofu/「□」/「??」/缺字 | ✓ Lead 的 v2 钉值 |
| 编译 | 0 error、0 Overfull、38 Underfull、0 Missing character、0 undefined、40 条 hyperref PDF-string 警告（v1 同：38/40） | ✓「0 error、无未解析、无 Overfull」仍真；外观级警告未增 |
| 汉字 | 我口径：body（`\begin{document}` 后去注释）**12,593**（v1 13,073，−480）；含题头 **12,640**（v1 13,120）；`pdftotext` 13,323（v1 13,795，含目录重排） | R3 报 13,124→12,644，与我同口径差 4（计数口径）；R3 报压缩 −957 字，我 CJK 实测 §2 377→90（−287）、§12 1,116→436（−680），合计 −967，同量级，口径差 10，不影响结论。全文仍在 1.25–1.7 万目标内 |
| 展示公式 | 36 个 `equation` 环境 + 1 `aligned`（v1 38+1；删了 §12 的 3 个重写公式、加了 1 个 A-线性假设公式） | 未影响其他编号；`\ref` 全部解析 |
| `\ev` | **仍 86 次、86 个不同证据号、无重复**；provenance board_read 34／speaker_stated 52；confidence high 57／medium 29／low 0；ID、t=floor、confidence、provenance **0 error**；86 个 ID 与出现次序和 v1 **完全相同**（未借改稿增删证据宏）；86 个全被 claim evidence_ids 覆盖；52 个口述 status corrected 35/retained 17、无 uncertain | ✓ R3/§15 报的 86 等全对 |
| claim 表 | **115 行**，C001–C115 唯一；provenance **board_read 35／speaker_stated 65／editor_derived 11／external_standard 4**；confidence **high 69／medium 46／low 0**；derivation_confidence 非空：high 10／medium 5；每行 t_refs↔evidence_ids 与账本时刻/置信逐项一致 **0 error**；confidence=所引证据最小信度（low<medium<high）**0 error**；无行引 low | ✓ README/§15.2 的 115、35/65/11/4、69/46 全对（derivation 口径小注见第 3 节） |
| 覆盖 | claim 证据并集 110＝86（\ev）＋**24** 个正文未内嵌的号：原 13 个 editor/external 同段补证＋**9 个正向短号直引**（B001、b004、b050、b051、b063、b098、b099、b139、b140，C106–C114）＋**b115、b205**（C097、C115）。86 个 \ev 全部被覆盖 | ✓；v1 的 9 个正向直引缺口已清零 |
| 仍不在 claim 的正文 token | 14 个，全部是 caveat-only／旧号：被取代 B029/B030/B032/B035；low/uncertain 提醒 b034/b041/b057/b155/b183；chunk 重叠 b048/b049/b100/b149/b150。**无正向引用未覆盖** | 与 README「其余是 caveat-only」一致 |
| 结构/引用 | 16 sections、42 subsections；58 labels 唯一；所有 `\ref`/`\eqref` 有定义；log 0 undefined；无 `?` | ✓ |
| 泄漏 | tex：`_local` 0、R1–R4 0、round1/review 0、`(6.1)` 0、`Φ` 0、「约25分钟」0；PDF 同（0 绝对路径、0 角色码、0 `_local`）；claim+README：R4/R3/R2/R1 0、`_local` 0、草稿式／回查／红队／审校 0。tex 仅 L718 的「回查」是普通动词「可…回查」 | ✓；L04 已清 |
| note_locator | 所有 locator 的**数值节号**存在（`§3.1`…`§13.2`；§12.1–§12.6 仍都在 toc，只是 claim 的 locator 没有逐条指向 12.4–12.6，非问题）。23 条标题不逐字等于 toc：9 条是 v1 已存在的省数学；**4 条是 §12.1–12.3 改名后仍留旧标题（C091/C092/C093/C096，数值仍对）**；其余 10 条是「§8.3 与 §12.4」「§11 速查」这类多节/表内描述性 locator，不是错节 | ✓ 数值定位全对；旧标题为低度装饰残留，见第 3 节 |
| 自报核对 | R3 说 115 行、新增 C106–C115、editor 11 等。我实测：115 行；editor 11（C101 移出）；新增 C106–C115；C090/C091/C097/C098 改文案；README 分布与正文 §15.2 一致 | ✓；仅 §15.1「§12 的整理者推导」旧措辞未改（§12 现名「工作台：条件、失败边界与小核对」），措辞级非数值 |

**自报与实测结论**：v2 的 115 行 claim、86 个 \ev、新 C106–C115（t/conf/prov 全由机检核）、C090/C091 降为 derivation medium、C101 改 speaker_stated 全真实；没有靠改冻结账本升格证据。`_local`／角色码／坏式号／Φ／25 分钟都已不在公开层。

## 第二轮 2. 首轮 finding 逐项销项（同一 R4 复测）

| ID | 首轮摘要 | v2 核对（行号= v2 tex 行；TSV 行= 当前文件行） | 状态 |
|---|---|---|---|
| **R4-Y06-M01** | B044 的 e 被误注为幂等元 | §8.3 **L438–442**：引文改为「约化交换 e-代数（e=Q̄ℓ 为系数域）」，L440 明说 `e` 是系数域（b115 用大写 E）、`M=e` 是系数域、`A≃A0×e` 是域直因子、**不是**幂等元；证明改用 ε=m/χ(m)；§12.4 L642–643、§11 速查 L622、§14 答 9 L705、C097/C098（TSV L98–99）同步；C097 还引 b115（t=01:10:48） | **CLOSED** |
| **R4-Y06-M02** | E1 的 A-线性被当成 Thm1(2)(3) 推论 | §4.2 **L178、L187–192、L214**：显式「相容性假设（整理者补，非 Theorem 1 内容）」并注明讲者未陈述未证明；§1.1 L87、§1.2 L95、§2 L111、§11 L603、§14 答 2 L698 均带「E1 假设下」；§12.1 L634 把它叫条件命题；**C090、C091 derivation_confidence high→medium**，文案改「不是 Theorem 1 内容/本讲未证明」 | **CLOSED** |
| R4-Y06-L01 | 「约 25 分钟问答」错 | L672 改「约 8 分钟（02:03:21--02:11:29）」；b204 7401.52、视频末 7889.266 → 487.7 s≈8.1 min，数字对 | CLOSED |
| R4-Y06-L02 | §12.3 坏引用「题\\式 (6.1)」 | 旧 §12.3 整段重写：L640 用 `\eqref{eq:sl2-seq}`，L290 已正确地 \eqref；全 tex 无 `(6.1)`、无 `Φ`；PDF 解析为式 **14**（v2 新增式 (6) 后原 v1 的式 13 顺延），见 aux `eq:sl2-seq={14}` | CLOSED |
| R4-Y06-L03 | §5.2「由 (1) 中 Φ」残留 | L250 改「由 φ 的幂零性…」，无 Φ；不相关 (1) 已去 | CLOSED |
| R4-Y06-L04 | `_local` / claim R4 角色码 /「草稿式」 | tex L752 改「原帧不随稿发布，只在私有工作区」；全文/PDF `_local`=0、R1–R4=0；claim C100 notes 去 R4；C099 去「草稿式」；README/claim token 扫描全 0。仅 L718「可回查」正常动词 | CLOSED |
| R4-Y06-L05 | 9 个正向直引未入 claim | **C106–C114** 新增 9 行（对应 B001、b004、b050、b051、b063、b098、b099、b139、b140），t_refs/conf/prov 经机检 0 error；另 C115=b205、C097 加 b115。并集 110（86+24）；正向直引全有 claim；剩余 14 个全是 caveat/旧号 | CLOSED |
| R4-Y06-L06 | Ben-Zvi/Venkatesh 两姓名只源 b205 却只引 high b206 | L484：「两位合作者——口述转写作 Ben-Zvi、Venkatesh（**b205，medium、状态 uncertain**），而 high 的 b206 只说 joint with them」；§10.2 L568 改「两位合作者（姓名转写见 §9.1 的 medium 注记）」；**C115** 记 b205（medium/uncertain）；不再把名字挂 high | CLOSED |
| R4-Y06-L07 | C101/E6 provenance 冲突；§1.3 E1–E5 | C101（TSV L102）→ **speaker_stated**，evidence=b038;b039（均 medium），t 00:22:31;00:23:14，confidence medium；editor_derived=11；§12.6 L648–649 明「不是推导，只是索引」；§1.3 L104 改「E1–E6」；README 同步 | CLOSED |
| R4-Y06-L08 | §12 重写正文推导、§1/§2 两次总结 | v2 body 12,593（−480）、whole 12,640；§2 377→90，§12 1,116→436；§12 只留 E1 的相容性/失败边界、E2 方向一句、E3 k² 玩具、E4 e/ε 校正、E5 条件化提示、E6 索引；无重复的 E4 证明。正文 E4 完整证明只留在 §8.3 | CLOSED |
| R4-Y06-L09 | B007 左上 joint-work 署名未收 | §15「已知限制」新增 (vii) L724：「核对 B007 原帧时另见左上角一行 joint-work 署名；该栏不在当前冻结的 48 条板读账本中，本稿不把它当作已入账证据（也不凭转述补合作者姓名），待原账本补录后另行处理。」**已披露存在**，但**未写出原帧可读的署名内容**（`Everything today: joint w/ Gaitsgory & V. Lafforgue.`）——原 L09 的「归属完整性」只部分修 | **残余 OPEN（低，不阻断）** |

**对 L09 的明确判定**：**仍 OPEN，但明确不阻断 PASS。**理由：它不涉及数学/证据升格（v2 反而明确拒绝把它当已入账证据），只是合作者署名的可读内容未转写；且已在最显眼的 §15 已知限制中以 (vii) 披露「存在 joint-work 署名、未入账、待原账本补录」。若 Lead 要与冻结账本完全一致，可保留现状；若要补，只需在 §15(vii) 或 §4 开头写出原帧那行（我亲看 B007 帧：`Everything today: joint w/ Gaitsgory & V. Lafforgue.`），并标「原帧所见、未入账，不作为证据」；或等 R2 原账本补录。**不建议为此再开一轮退修。**

## 第二轮 3. 非阻断小观察（新／既有口径；不计入首轮 finding 计数）

1. **（新，低，非阻断）§12.1–12.3 改名后 4 条 note_locator 仍是旧标题**：C091「§12.1 E1：Theorem 1(2)(3) 的 A-模读法」、C092/C093「§12.2 E2：迹形式为何给一个方向而不给另一个」、C096「§12.3 E3：G=SL2 的一维商」；实际标题分别是「E1：相容性假设与失败边界」「E2：迹形式的方向性」「E3：一维商的小核对」。**数值节号仍对，不影响读者按 § 找节**；下次动 TSV 时顺手同步即可（C097–C101 的「§8.3 与 §12.4」等是多节描述，不是错）。
2. **（既有，低，非阻断）README「editor 行…derivation_confidence（high 10 / medium 5）」的口径含 external 行**：按 provenance 分开，editor_derived 实际 high 7／medium 4；external_standard 4 行也填了 deriv high 3／medium 1，合计才是 high 10／medium 5。v1 同口径（当时 editor 9/3 + external 3/1 = 12/4，README 也写成 12/4）。不影响机检/claims，建议把括注改「全表有 derivation_confidence 的行」或分列。
3. **（新，措辞级，低，非阻断）§6.3 L305 仍写「$A=\Gamma(\mathcal O)$ 的自由生成元」**，句内没重述「在 E1 的 A-线性相容性假设下」。§4.2 L214 有全局承诺、§1.1/§1.2/§11/§14 均有前提，故只是行文 shorthand，不是把 E1 又收回为定理；若再动稿可补四字「（E1 假设下）」。

## 第二轮 4. 回查与复算（我独立做）

- **回帧**：重开私有裁图 `r4_B044_top.png`（B044 原帧 t=4305 `frames/scan15/t011145_000.jpg` 的放大，SHA256 0350dc79…）：「`Pf. A=Exc_{H_e} any reduced comm. ring / e=Q̄ℓ`」「`Suppose M⊂A some 1-dim'l submodule. Then M=e, A≃A_0×e as algs.`」原读不改；b115 corrected（medium，t_start 4248.72）仍为「M … is isomorphic to E, and A is isomorphic to A0 times E as algebra」。**v2 的 e=系数域表述与源相符**。同一 B044 帧与我首轮所见一致。
- **L09 的帧**：B007 原帧 `frames/scan15/t001200_000.jpg`（t=720 high）左上的 joint-work 行仍在，原文 `Everything today: joint w/ Gaitsgory & V. Lafforgue.`；R2 账本 B007 **没有**该栏（哈希未变）；v2 也没有改账本，只在 §15(vii) 以「未入账、不当作证据」披露。→ 支持「部分修、残余低」的判定。
- **raw ASR**：账本哈希未变；我上一轮的独立对照（`_local/asr/p01_v3.json` 220 项 vs transcript_audit：raw 去空白 220/220、start/end 220/220）继续有效。未回听音频。
- **复算**：v2 只改文字/编号；E1 在新增 A-线性假设下仍是正确条件命题（证明步骤未变）；E4 改为 ε 后证明逐行仍对（0≠m⇒χ(m)≠0⇒ε 幂等⇒M=kε⇒A≅k×A(1−ε)；反例 k[x,y]/(xy,y²)、M=ky 仍对）；E2/E3/E5/E6 未变且原有条件化判断保持。未发现修改引入新的数学错误或证据升格。
- **目视**：v2 p7（E1 新增假设/式(5)–(10) 排版正常、公式不挤）、p12（B044 引文/e=系数域/ε 清晰）、p18（压缩后 §12 开头 E1–E4，排版正常、表格续页可读）、p22（§15.2 的 115/24 行、§15(vii) joint-work 注）均正常；PDF 23 页、末页不空。未重做逐页全目视，但 pdftotext 全页抽检+机检通过。

## 第二轮 5. 最终结论与复测状态

- **结论：PASS（精读 v1 候选／质量 B；D6 由 Lead）。** 首轮 REVISE 的两条中项（M01、M02）已由 v2 实质修完并销项；首轮低 8 项（L01–L08）CLOSED；**L09 残余 OPEN（低）——不阻断 PASS**；其余小观察为可选 polish（非阻断）。**高 0／中 0**。
- 不要求消除的「未核」保持原样（B042/B043 σ 上标大小写、B044 `over`/`M=e` 字形、B045 ⊃、B046/B047 连接符、L^arith/L^rest 连笔、flow 无干净板书、E5 的 σ_t 精确式、Theorem2(1) b057 low、讲者身份/机构）。v2 没有把它们升格。
- 下一步：交 Lead 走 D6（正式 PDF/元数据/条目/登记）。若 Lead 要再补 L09 的署名或 4 条旧 locator 标题，可做小 patch，由同一 R4 复测确认；**不影响本 PASS 判定**。R4 只审到 v2；未改任何共享稿/账本，只追加本报告到共享与私有副本。

*R4_yl06 · 2026-12-26 夜班第二轮复测 · 报告完*

---

## D6 重编最终哈希确认（2026-12-26）

- **确认人**：R4_yl06（同一 R4；本轮仅做轻量哈希/页数/文本/日志确认，未重审全文，未改稿、账本、README、队列）。
- **触发**：D6 阶段 Lead 用 `latex_look` 对同一最终 tex（`ee6ca1fe…`，未动）重编并实看；PDF 字节数不变（409,649 B）但文件哈希因重编改变。R4 对重编后的最终 PDF 再做一次轻量确认。
- **最终 PDF 哈希（新，实测）**：`393a40e65378d74bfd406b4a1d42e017a11e5ad7497b176a64f79a0c5415d0ab`（409,649 B；mtime 2026-12-26 23:49:41；旧重编前 v2 PDF 哈希为 `c703988d…aa8033`，今已被此值取代）。`pdfinfo`：**23 页**、A4、`Creator: LaTeX with hyperref`、`Producer: MiKTeX-dvipdfmx`。
- **未动输入（实测复核）**：tex `ee6ca1fe091d8b03dcd26d0cacf1304161da55d62ca3964ca79c1c9abcf581bf`（87,271 B，mtime 23:42:14）；claim `0e6214e3df5202dada5e3f3274db9eb422462a75e6d508d94f3293dba0433b1c`（115 行，38,591 B）；README `e9e8ce77502c64e47446e75dcfdaadf7cb22a0b77f1976108217b8f0c9218c41`（3,406 B）——**tex、claim、README 全未变**。`board_evidence.jsonl`、`transcript_audit.tsv` 未变。
- **轻量实测**：新 PDF 的 `pdftotext -layout` 输出与重编前 v2 PDF 的文本**逐字节相同**（SHA-256 `f3db933a62a5a7d02cac704b418d68aa1e920c69625f7a78a2938157c7d6c45e`，88,650 B）；**23 页**、CJK 13,323（=重编前）、无 tofu／`□`／`??`／缺字；字体仍嵌入。重编日志（23:49:41，56,516 B）：0 `!` error、0 Overfull、38 Underfull、0 Missing character、0 undefined、40 条 hyperref PDF-string 警告，`Output written on BLK-021_精读笔记_v1.pdf (23 pages).`——与重编前 v2 的页面/文本及警告口径一致。
- **结论**：**第二轮 PASS（精读 v1 候选／质量 B；D6 由 Lead）适用于此重编后的最终 PDF 哈希 `393a40e6…d0ab`。** 这次是同一 tex 的重编，正文文本逐字节未变，页数/日志一致；不改此前逐项销项结论。首轮低项 **L09 残余仍 OPEN（低，不阻断）**，其余低项维持 CLOSED；高 0／中 0。本确认不代替 Lead 的 D6 正式登记。

*R4_yl06 · 2026-12-26 · D6 重编最终哈希确认 · 完*
