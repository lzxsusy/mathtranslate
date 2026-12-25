# BLK-019 / YL04 精读笔记 v1 · R4 独立红队审校（首轮）

- 审校者：R4_yl04（独立审校；未参加 R1/R2/R3，不改稿、不改证据账本、不改队列、不改 README）。
- 日期：2026-12-25。
- 被审版本：`13_lecture_notes/BLK-019_yale2026_categorical/notes/BLK-019_精读笔记_v1.tex` 与同名 PDF（28 页）。
- 冻结输入：同条目 `source/deep/transcript_audit.tsv`（196 块）、`source/deep/board_evidence.jsonl`（47 行）、`source/deep/claim_evidence.tsv`（128 行）；并只读 R1/R2 报告、Lead 的 `evidence_freeze_YL04.md`、`blueprint_review_YL04.md`、`round1/` 冻结副本。
- 版本钉（SHA-256 小写）：tex `75cc03cbfe19ad9ae8983a76862e32eaabab5917a7b48c29943213c210c399c1`；PDF `4660cd355922e9d119995d8008df7a8e9e9828238bb242a77f9a52fa99cf6afc`；claim `1b7fbc33f8c87609df952ae5c5a1d2eddf4e7e1a4981848d1a715307124f08e4`；transcript `379d5e350ea5d6d07e7c7b0998196581f97a34a5d9c75dde4b85f43630c46e58`；board `f0046c855251a24126bedb0f04ef5610de530ecf21685d4bd5a81ae938378061`。tex/PDF/claim 三者与 `source/deep/round1/round1_hashes.json` 的登记一致，本轮审的就是冻结首轮，未被替换。

> **结论：REVISE／退修（首轮）。高 0 项、中 4 项、低 5 项。**
> 首稿有真内容，不是时间摘要：定义、条件、推演补链、最低维例子、边界与未证清单都在。但证据账本的 `confidence` 字段把 14 行来源为 medium 的 claim 记成 high（中）；§6 的 c) 论证把“G adjoint / $\check G$ 单连通”两组假设混着用（中）；E5 的“证明要点”用了不成立的“纤维余调＝余调的纤维”这一步（中）；E4 之后的 $n=1$ 一步把“连通”当成 $\Gamma(\mathcal O)=k$ 的理由（中）。
> **本轮不得进入 D6；不得登记为“精读 v1 已完成”或成品。** D3 结构深度初判基本达标但上述中项使“核心推导可逐步复算”尚未全绿；D4 因 R4-M01 未销不能过；D5 只完成首轮独立审校，尚无复测。须 R3 修订成 v2、同一 R4 逐项复测、Lead 判定后才谈 PASS。

---

## 1. 统计与作者自报核对

| 项目 | 实测 | 作者自报／核对 |
|---|---|---|
| 汉字（CJK，`[\u4e00-\u9fff]`） | 全 tex 15,237；`\begin{document}` 后 15,191＝读前须知 876 ＋ 六章正文 11,636 ＋ 附录 A–F 2,679 | “全文 15,237” ✓（含导言区标题）；“主文”六章实为 11,636 |
| PDF | 28 页；0 error、0 Overfull、10 Underfull、80 条 hyperref “Token not allowed in a PDF string” 警告 | 28 页 ✓；编译通过 |
| 结构 | `\section` 12（六章＋六附录，另有不编号的读前须知）、`\subsection` 46、`\zb` 整理者按 10 段、4 张 longtable | 未自报 |
| 行间公式 | 62 个 `\[…\]` ＋ 2 个 `align*` ＝ 64 组；`\label` 17、`\ref/\eqref` 81，无未解析引用 | 未自报 |
| `\ev` 证据标记 | **168** ＝ board 59 次（39 个不同 B 号）＋口述 109 次（92 个不同 b 号）；置信 high 121 / medium 46 / low 1；provenance 只有 board_read 59 / speaker_stated 109 | 168 ✓；唯一 low 是 B012，只作定位 |
| claim 表 | 128 行＝122 行 `YL04-Cnnn` ＋ 6 行 `XS-nnn`；speaker_stated 65 / board_read 47 / editor_derived 10 / external_standard 6；confidence high 89 / medium 38 / low 1 | “128 claim”实为 128 行（122 条 YL04 claim ＋ 6 条外标）；分布 ✓ |
| 证据覆盖机检 | 168 个 `\ev` 的 t、confidence、provenance 与冻结账本 **168/168 一致**；claim 表 t_refs↔evidence_ids **0 失配**；claim 表 evidence_ids 全部存在；168 个 `\ev` 用到的 131 个不同 id **全部**在 claim 表有行 | 无缺；另有 5 个只在 claim 表、不在 `\ev`：B005、B006、B036、b014、b064（可接受的补充） |
| 板书账本 | 47 行 high 19 / medium 27 / low 1；按 final-use 排除 B036 后 46＝19/26/1 | ✓；B036 只在 C090，final 式只引 B047（C089） ✓ |
| 文字账本 | 196 块，0.0–7213.07 s；corrected 140 / retained 33 / uncertain 23；high 161 / medium 21 / low 14；我另把 `_local/asr/p01_v3.json` 的 text 与账本 raw **196/196 逐字相等、start 196/196 相等** | 与 R1 报告及 Lead 冻结 ✓ |
| 自测/补链 | 自测 10 题（明示整理者编写）；整理者补链索引 E1–E9 ＋ 条件边界归纳 C119（editor_derived 共 10 行） | ✓ |

**机检范围**：用我自己的脚本从 tex 抽 `\ev`（四参数，逐项比账本），抽 claim（逐行比 id、t_refs、min confidence、provenance），并复算统计。脚本与输出留在 `13_lecture_notes/_local/deep/work/roles/R4_yl04/`（`mech_check.py`、`mech_check2.py`、`locator_check.py`、`evstats.py`、`stats2.py` 及对应 `.out.txt`／`board_dump.txt`／`transcript_dump.txt`）；只写私有区，不改共享输入。

**机检给出、人工确认为真的不一致**：只有下表 R4-M01 的 14 行 confidence 字段；其余 t、id、provenance 关系无错。

---

## 2. 结构／深度逐章

| 节 | 初判 | 依据（简述） |
|---|---|---|
| §1 导读（1.1–1.8） | 合格，偏厚 | 问题（证明 dR GLC 的 outline）、$\eta$、$A_G$、Poincaré 对象、三条 input、化简假设（G adjoint、$g\ge2$、$g=2$ 无 SL₂）、两条几何事实、问答（为何 IndCoh、过滤 vs 直和）、路线图都在；条件是口吻而非已证。问答部分逐问铺陈较多、后文再复述。 |
| §2 证明 A（2.1–2.7） | 好（有一补链瑕疵） | Hecke 本征层、Whittaker 系数、正合性（甲）、$\Poin_!=\Poin_*$（乙）、$t$-结构夹逼、逐点到向量丛、引理 A/B 都成形；**唯一问题在 E5 的证明要点（R4-M03）**。 |
| §3 几何输入与主证明（3.1–3.10） | 好（有一处过度推断） | 三角、局部上同调、CM 次数下界、$H^0$ 比较、RH 得 $\mathcal O^{\oplus n}$、$\Gamma(A_G)=k\Rightarrow n=1$、$\eta$ 逐点检查、长正合列、a)b)c 分工都有；**$n=1$ 把连通当作 $\Gamma(\mathcal O)=k$（R4-M04）**。 |
| §4 拟光滑与虚拟维数（4.1–4.6） | 好 | 定义 $T_S\in[0,1]$、$\kd$、$\vd=\chi(T_S)$、classical 判据、两侧不等式、局部模型、双数例子、toy $0\times_{\mathbb A^n}0$、$\Gm$ 热身、B047 改号史都在；未发现新错。 |
| §5 输入 b) 维数账（5.1–5.11） | 强 | Claim 1/2（含障碍与秩一扭曲）、两片分层、$-\,1$ 的来源、代入与消项、$g=2$ 例外、没有 $-1$ 的对照、$\PGL_2/\PGL_3$ 小例都可逐步复算；**算术全部独立验过（见 §4.1）**。 |
| §6 输入 c)（6.1–6.4） | 骨架合理，记号和假设须修 | 稳定丛、仿射纤维、$\pi_1$、稠密开集论证都在，且诚实地标 medium；**“$G$ 单连通时 $\Bun_G$ 单连通”与 §4–5 的 G adjoint 相冲突（R4-M02）**。 |
| 附录 A–F | 齐全，重复偏多 | 术语表、证明路线、时间轴、E1–E9 索引、自测 10 题、证据与可信度说明都在；但各章“证据状态”＋附录 B/D/F＋两处勘误的多次重述，元叙述偏重（R4-L03）。 |

**不是长摘要**：六章都能指认“定义—结论—推演—例子—边界”。最像补链的是 §5 的维数账和 §2 的 $t$-结构夹逼，均能纸笔跟着算。**没有**把“讲者 outline”写成已证 GLC：§6.3、§F 反复写明三条 input、a)、c)、RH、CM、$\Gamma(A_G)=k$、Claim 1/2 的完整证明不在本讲；没有把 $\coeff_*$ 在 $\Shv_{N,\mathrm{nilp}}$ 上正合直接冒充“已证 $t$-exact”：文中把它归为讲者引用的（甲）＋口述 b072，$t$-结构的夹逼另列为 E4 整理者引理。**没有**发现把外部标准结果冒充讲者新定理，也没有新造“定理”。

---

## 3. 发现清单（按严重度；未销项一律 OPEN）

### 高：0 项

没有发现关键公式读反、把未证 GLC 写成已证、或把 low 证据当核心依据。两处勘误史（B036→B047；B041 第二行 $(2g-2)$→口述 $2g-1$）的最终代数采用正确，见 §4.2。

### 中

#### R4-M01【中｜OPEN】claim 表 14 行的 `confidence`／`source_min_confidence` 与所引证据的最小置信不符：medium 被写成 high
- **位置**：`source/deep/claim_evidence.tsv` 全表的 `confidence`、`source_min_confidence` 两列；对照 R3 的字段说明 `_local/deep/work/roles/R3_yl04/claim_evidence_README.md` 第 12–13 行（“claim-level，等于所引各项证据 confidence 的最小值”“source_min_confidence 由 evidence_ids 机械计算的最小值，与 confidence 相同”）。
- **事实（机检，逐行可复算）**：128 行中有 **14 行** `confidence=high` 且 `source_min_confidence=high`，但把 `evidence_ids` 映回冻结账本后最小值是 **medium**（high>medium>low）：
  `YL04-C010, C028, C046, C047, C049, C067, C071, C098, C099, C109, C110, C119, C121, XS-003`。
  其中 board_read 2 行（C010 的 B022 medium＋B023 high；C047 的 B019/B021 都 medium）、speaker_stated 4 行（C028 的 b098/b100；C071 的 b107；C098 的 b171；C099 的 b177 都是 medium）、editor_derived 7 行（C046、C049、C067、C109、C110、C119、C121）、external_standard 1 行（XS-003 的 B019/B020/B021 都 medium）。按两列现状分布 high 89／medium 38／low 1，`source_min_confidence` 分布与 `confidence` 完全相同——不是独立重算出来的。
- **最清楚的证据是这 14 行自己的 `note` 就写着 medium**：C010“合读取 medium”；C028“b098,b100 medium -> 取 medium”；C047“取 medium”；C071“取 medium”；C098“取 medium”；C099“-> medium”；C046/C049/C109/C110/C119/C121“source_min=medium；derivation_confidence=high”；XS-003 是标准范畴论却挂了三个 medium 语境证据。字段与同一行的 note 自相矛盾。例：C109 引 B041(high)、B042(high)、B043(medium)，行内却写 confidence=high、source_min_confidence=high、derivation_confidence=high，note 写“source_min=medium”。
- **为什么是问题**：这违反 R3 自己写的口径；对 C010/C028/C047/C071/C098/C099 还把 medium 证据支撑的合取/口述读成了 high。按题定口径，`derivation_confidence=high` 只能记“整理者推导的可靠度”，不能把来源证据的最小值一起抬到 high。若不改，D4“中低不确定项如实留痕”与“claim confidence 新口径”不成立。（结论本身未因此变假，但账本的可信度标注失真。）
- **修法**：将上述 14 行的 `confidence`、`source_min_confidence` 都改为 medium（`derivation_confidence` 仍保留 high 给 7 条 editor_derived；C120 现为 confidence=medium、derivation high，可作为模板）；或者若确定要改口径，另设 `claim_confidence`，把“来源最小置信”和“整理者推导置信”分列并同步改 README 与正文图例。建议走第一条，逐行重算 min 后机检“min(evidence)==confidence==source_min_confidence”0 失配、并抽查 C109/C121。
- **下一轮复测**：重跑逐行 min；确认 128 行 `confidence==source_min_confidence==min(evidence confidence)`（editor 行仍另记 derivation）；确认 C109/C110/C121 的字段与 note 一致；确认正文没有把 high 只当“字面清楚”的说明掩盖了来源降级。

#### R4-M02【中｜OPEN】§6 的 c) 论证把“G adjoint 的 \check G 单连通”混成“G 单连通”；换号后的 G 到底是谁没有说清
- **位置**：tex L558（“Switch from $\check G$ to $G$”）、L693（用“$\check G$ 没有 $\SL_2$ 因子”的附加假设）、L705（“取 $G$ 为 adjoint（所以 $\check G$ 单连通）”）、L735 与 L741–760（§6 开头说回到 $\mathcal L_{\check G}^{\irred}$ 的单连通，随后全写 $\mathcal L_G$、$\Bun_G$、L756“当 $G$ 单连通时，$\Bun_G$ 单连通”）、L958（自测 10 的答案同）；claims C113/C116/C117。
- **事实**：§1.3 的 standing hypothesis 是 $G$ adjoint $\Leftrightarrow\check G$ 单连通（B007）；B034 的换号之后 §4.5–§5.9 仍以 G 为原来的 adjoint 群来算（“取 G 为 adjoint”L705；例子 $\PGL_2$ 被排除、$\PGL_3$ 保住 L707–709；附加假设写成“$\check G$ 无 $\SL_2$ 因子”L693）。到 §6.2 却直接使用定理“$G$ 单连通 $\Rightarrow\Bun_G$ 单连通”。adjoint 的 $G$ 一般并不单连通（如 $\PGL_2$），这条定理不能用在它身上；若这里实际想换回“原来那个单连通的 $\check G$”，那么 §5 的附加假设就该在新记号下写成“$G$ 本身无 $\SL_2$ 因子”，例子应改成 $G=\SL_2$（被排除）／$\SL_3$（保住），L705 的“取 G 为 adjoint”也不对。二选一都必须明说。
- **旁证**：同一问题的另一个症状是 B043 板读“$|N_P|=1\Rightarrow G$ has an $\SL_2$-factor”（L693、L728、L106）：adjoint G 不能字面含 $\SL_2$ 因子，应指出这是“type $A_1$ 因子（adjoint 情形即 $\PGL_2$）”，或此时 G 其实是单连通的 $\check G$。原帧 t=01:57:30（`scan15/t007050.000.jpg`）与 B043 的 read_latex 确实如此，不是笔记抄错，是换号前后没对齐。
- **为什么是问题**：c) 是 three-inputs 之外三条几何输入之一；写不对它所作用的对象和假设，§6 的证明就是“用了不满足前提的定理”。不需要新数学，但 v2 必须让读者知道 §6 的 G 是谁、为什么单连通、附加假设如何换写。
- **修法（建议）**：在 §6.1 开头显式“换回谱侧”：写 $\mathcal L_{\check G}^{\irred}$、$\Bun_{\check G}$、$\check G$ 单连通（由 G adjoint，B007），并说明 t=01:59 的板书/口述用 G（B044 的 read_latex 是 $\Bun_G$，照实注“板书记法”）。同时把 §5.7 的“G has an $\SL_2$-factor”注明是 $A_1$ 型（adjoint 情形 $\PGL_2$）；自测 10 的答案同步改。如不想换回，就在 §6 开头重定义 G 为单连通对偶并改 §5 的假设与例子，二者选一、全局一致。
- **下一轮复测**：检索 §6 的每个 $\Bun_G$、$\mathcal L_G$、L756、L958；确认每条“单连通”前提都有对象与依据；确认 $g=2$ 假设与例子记号一致。

#### R4-M03【中｜OPEN】E5（逐点次数 0 ⇒ 向量丛）的“证明要点”把 $H^i(F_x)$ 当成 $H^i(F)$ 的纤维，推理不成立（结论本身为真）
- **位置**：tex L315（§2.5 的整理者按）、L333–335（引理 B 的证明要点）、L910–911（附录 E5）；claim C049、XS-004。
- **原文**：“完美复形的纤维余调是上半连续的，于是每个 $H^i(F)$（$i\ne0$）的纤维都在每点为 0；由 Nakayama 引理，$H^i(F)=0$（$i\ne0$）。于是 $F\simeq H^0(F)$。又 $F$ perfect、仅有一个余调层，这迫使 $H^0(F)$ 具有有限 Tor 维数；有限生成且有限投射维数的模是有限局部自由的，故 $H^0(F)$ 是向量丛。”
- **反例／错在哪**（两处）：(a) 对 perfect 复形，$H^i(F_x)=H^i(F\otimes^{\mathbb L}k(x))$ 与“$H^i(F)$ 的纤维 $H^i(F)\otimes k(x)$”**不相等**。取 $R=k[t]$、$F=[R\xrightarrow{t}R]$（1、0 两次）：$H^0(F)=k$、$H^1(F)=0$，但在 $t=0$ 的纤维 $F_0=[k\xrightarrow{0}k]$ 有 $H^1(F_0)=k\ne0$；在 $t\ne0$ 又有 $H^1(F_t)=0$。所以“所有纤维余调只在 0”不能按该句从“$H^i(F)$ 的纤维”推出；Nakayama 那一步的前提没有建立。(b) 后半句“有限生成且有限投射维数的模是有限局部自由的”本身也不成立：$k[t]/(t)$ 是有限生成 $k[t]$ 模、投射维数 1，却不是局部自由。由“$F$ perfect、只有一个余调层”只得到 $H^0(F)$ 有有限投射维数，**并不得到维数 0**；要局部自由必须另证 $\operatorname{pd}=0$（或 Tor 振幅 $[0,0]$）。所以整段“标准证明要点”两步都接不上（命题本身仍真）。
- **结论仍为真，正确修法**：改走 perfect 复形的局部自由/振幅判据：在局部环上取有界有限自由极小复形（$d\subset\mathfrak m$），$F\otimes k$ 的微分全 0，$\dim H^i(F_x)$ 就是第 i 项的秩；所有纤维只在 0 有上同调 ⇒ 极小复形只在 0 次有自由项 ⇒ $F$ 拟同构于有限自由模置于 0 次。或直接引用“perfect 复形的 tor 振幅可由所有几何点的纤维检测”（$[0,0]$）。若引用该标准判据，写清“几何点/代数闭”与有限型。还可在 E5 保留“只在少数 $k$-点检查不足”的边界，它是对的。
- **为什么是问题**：E5 是“逐点次数 0 ⇒ $A_{G,\irred}$ 是向量丛”的整理者补链，是 §2→§3 的桥；错在证明而非命题。按 §10.5“整理者补料要能独立复算，不能因为是整理者按就放过”，须改。
- **下一轮复测**：读 v2 的新 E5 全文，确认不再出现“$H^i(F)$ 的纤维”与 $H^i(F_x)$ 混同的句子；确认用极小复形或 tor 振幅判据且写出假设；同步改 XS-004 的措辞（不能说这个证明只用了“上半连续＋Nakayama”）。

#### R4-M04【中｜OPEN】§3.8 用“不可约 locus 连通”当作 $\Gamma(\mathcal O)=k$ 的理由；这一步撑起 $H^0\Gamma(\mathcal O^{\oplus n})=k^n\Rightarrow n=1$
- **位置**：tex L459（“这里用到不可约 locus 连通……于是 $\mathcal O$ 的整体截面只有标量 $k$”），连带 L417–420（$n=1$ 的比较）、L902（E2“再整体截面得 $H^0\Gamma$ 同构，与 $\Gamma(A_G)=k$ 合用得 $k\cong k^n$”）；claim C061/C064/C068。
- **为什么错**：连通（甚至连通光滑）不推出整体函数只有常数：$\mathbb A^1$ 连通但 $\Gamma(\mathcal O)=\mathbb C[t]$。必须有 proper／紧致，或其他独立的整体函数计算。文中的 $A_{G,\irred}\cong\mathcal O^{\oplus n}$ 是拟凝聚层同构，跨到 $\Gamma$ 后要用 $\Gamma(\mathcal O^{\oplus n})=\Gamma(\mathcal O)^n=k^n$；这一步不能由 $x\mapsto\dim H^0(F_x)$ 的连通性替代。板上确实直接写了 $H^0(\Gamma(\mathcal O^{\oplus n}))=k^n$（B029，medium），所以结论可能来自讲者的“last time”；但正文给的解释“连通 ⇒ 只有标量”是非推论。
- **修法**：二选一并写清：(a) 把 $\Gamma(\mathcal O^{\cdots})=k$ 作为讲者 B029 的板书断言/上次已知事实直接引用（保留 medium），删掉“连通于是”的因果句；(b) 若有 proper 或整体函数计算的真依据，补出假设与出处。不要用连通性作理由。若要用 $H^0\Gamma=H^0R\Gamma$ 的读法，说明 $C_{\red}\in\mathcal D^{\ge2}$ 经 $R\Gamma$（左 t-正合）仍落在 $\ge2$，故 $H^0R\Gamma$ 也同构（见 R4-L05）。
- **下一轮复测**：检索“连通”与“整体截面／只有标量”；确认 v2 不再写“连通 ⇒ $\Gamma(\mathcal O)=k$”；确认 $n=1$ 的链条其余部分（$k\cong k^n$）仍成立。

### 低（建议 v2 一并修；不单独构成退修阻断，但未改前仍记 OPEN）

#### R4-L01【低｜OPEN】术语表把“$\Shv_{N,\mathrm{nilp}}$ 上正合”误记为“输入 1) 的 exactness”
- **位置**：tex L815（附录 A 记号与术语小表）。
- **事实**：全文里“exactness”是引用结果（甲）（Kevin Lin：$\coeff_*$ 在 $\Shv_{N,\mathrm{nilp}}$ 上正合，B018 / b063），不是 input 1)。input 1) 是“$\eta$ 在可约 locus 上同构”（B008）。同一术语表的其他地方与 §2.3 都写对了。
- **修法**：改“（甲）的 exactness 在这里成立”，或“$\coeff_*$ 在其上正合（（甲），引用）”。

#### R4-L02【低｜OPEN】claim 的 `note_locator` 有多处是旧节号残留，与当前 PDF 节号不符
- **位置**：`claim_evidence.tsv` 的 `note_locator` 列；对照 `notes/BLK-019_精读笔记_v1.toc`。
- **事实**：机筛有 30 条“所标节号不出现在其任一 \ev 所在节”；逐条读后至少下列为真错（举例）：C019–C023 标 §1.6，实为 §1.7（插问）；C036–C039 标 §2.2，实为 §2.3（两条引用结果）；C044 标 §2.3，实为 §2.4；C059 标 §3.3，实为 §3.2；C061 标 §3.4，实为 §3.3；C064 标 §3.4，实为 §3.5；C065–C067 标 §3.4，实为 §3.6；C068 标 §3.4，实为 §3.8；C071–C072 标 §3.5，实为 §3.7；C080 标 §4.2，实为 §4.3；C106–C108 标 §5.6，实为 §5.7；C109 标 §5.7，实为 §5.8；C110 标 §5.7，实为 §5.9；C111–C112 标 §5.8/§5.4，实为 §5.5；C120–C122 标 §C，实为附录 D；XS-004 标 §2.5，实为 §2.6。另有 C056、C057、C069 等同类偏移。
- **影响**：不影响证据 id/t；但 `note_locator` 是必需列，读者按它翻不到正文，D4 可追性打折。v2 改稿后节号还会再变，宜最后统一由脚本按 `\label` 重生成。
- **修法**：逐条重对当前 `.toc` 或在 tex 里插入锚点后由脚本生成；建议把 claim 的 note_locator 改为“节号 + 小节标题”（二者取一也可）。

#### R4-L03【低｜OPEN】证据元叙述偏重、多处复写，妨碍“读者版”的可读性
- **量**：168 个 `\ev`（正文 166，附录 2），约每 75 个正文汉字一个；六个“证据状态／证据状态与限定”小节合计约 850 个汉字（另 §6 的证据状态短）；附录 2,679 汉字占全文 17.6%，其中附录 B“证明路线与证据一览”、D“整理者补链索引”、F“证据与可信度说明”都与正文/各章证据状态重复，尤其 B032/B036/B041 的改号与 B047 的正确式在 §4.4–§4.5、§5.5、§F 及附录 B 反复出现三到四次。
- **判断**：内容不水，主文只有 11,636 汉字；但公开稿仍像带审校日志的工作稿：频繁的 gray 〔时间·id·confidence·provenance〕 切断句子，每章末尾再复述置信，附录再复述一次。§10.6 要求“读者版与审校材料分家”“一个概念只完整讲一次”。R3 自评“概念只讲一次、附录只作索引与自测”与实际有出入。
- **修法（不阻断，但建议 v2 做）**：核心结论处保留短证据号（或脚注），把 confidence/provenance 的系统明细集中到一张末表；删／并六段“证据状态”，删附录 D（E1–E9 已在正文），把附录 B 与 F 并成一张“未决与引用一览＋置信说明”；保留改号史一处（§4.4）并在 §5.5 只交叉引用。不要为缩短删掉 §5 的复算、E3/E4/E8/E9、$\PGL_3$ 小例与条件边界。

#### R4-L04【低｜OPEN】共享层缺 `source/deep/claim_evidence_README.md`；D6 所需 README/metadata 尚未见
- **事实**：任务列明的输入 `source/deep/claim_evidence_README.md` 不在共享区；它只在 `_local/deep/work/roles/R3_yl04/claim_evidence_README.md`。本轮可见的 `source/deep/` 仅有 `board_evidence.jsonl`、`claim_evidence.tsv`、`transcript_audit.tsv`、`round1/`；条目根没有 `README.md`／`metadata.json`，更无队列登记。lead 的 `evidence_gate_YL04.json` 只覆盖 R1/R2。
- **影响**：字段口径文件没进共享层，外部复核者无从知道 `confidence` 的定义（也与 R4-M01 相扣）；D6 必然未过。不是 R3 本轮必须独力做的，但须 Lead 在 D6 前落位，本轮只报告、不写。
- **修法**：Lead 把定稿 README 复制到 `source/deep/`；补条目 README/metadata/队列与自动校验后再由 Lead 判 D6。

#### R4-L05【低｜OPEN】$H^0\Gamma$ 的读法与“再取整体截面”的步骤未说明到可核
- **位置**：tex L397–402、L459（§3.8），L902（E2）；对照 `H^0\Gamma` 的板读（B029，medium）。
- **问题**：文中说“现记板书的写法，把 $H^0$ 与 $\Gamma$ 合成 $H^0\Gamma$；它表示先取整体截面再看余调；若愿意也可读成 $H^0$ of $R\Gamma$”。两种读法不是同一件事：若 $H^0\Gamma=\Gamma\circ H^0$，由 $H^0(A_G)\cong H^0(j_*A)$ 直接取 $\Gamma$ 可以；若 $H^0\Gamma=H^0R\Gamma$，则仅凭 $H^0$ 的层同构并不直接得到超上同调同构，需要把 $R\Gamma$ 作用到三角上并用 $C_{\red}\in\mathcal D^{\ge2}$（$R\Gamma$ 左 t-正合，仍 $\ge2$）再得 $H^0R\Gamma(A_G)\cong H^0R\Gamma(j_*A)$。结论两者都可成立，但应把所用的那条写清，别让读者以为只靠 $H^0$ 层的同构。
- **修法**：v2 在 §3.3/§3.8 首次使用处写出上段两行论证（用 $R\Gamma$ 的读法最顺），并继续保留“板读字形 H^0Γ 存疑”。

---

## 4. 已通过的关键复算与独立回查

### 4.1 手算／独立复算（不依赖下游稿结论）

| 项 | 结果 |
|---|---|
| 两片最大式 ⇒ (5.1) | $\max\{\kd_M+(2g-2)|N_P|,\ \kd_M-1+(2g-1)|N_P|\}$；因 $(2g-2)|N_P|\le(2g-1)|N_P|-1$（$|N_P|\ge1$），两片都 $\le\kd_M+(2g-1)|N_P|-1$。**对** |
| (5.2) 的代入与 $\dim Z_M=1$ | $(2g-2)|M|+\dim Z_M+|N_P|(2g-1)-1$ 中 $\dim Z_M=1$ 与 $-1$ 相消，得 $(2g-2)|M|+(2g-1)|N_P|$。**对** |
| 消项 ⇔ (5.3) | 比较 $(2g-1)N\le2(2g-2)N-2$ ⇔ $2\le(4g-4-2g+1)N=(2g-3)N$。**对** |
| $g$ 的分情况 | $g\ge3$：$(2g-3)N\ge3\ge2$；$g=2$：$N\ge2$。板读 $|N_P|=1\Rightarrow A_1$，Dynkin 邻点给 $\alpha_i+\alpha_j$ 根空间；$G$ adjoint 情形即 $\PGL_2$。**逻辑通**（但换号须按 R4-M02 说清） |
| 没有 $-1$ 的对照 | 粗界给 $3\le(2g-3)N$，不是 2；$g=2$ 要求 $N\ge3$。**对** |
| $\PGL_2$、$\PGL_3$ 小例 | $\PGL_2$：$N=1,M=\Gm$，(5.2)=5、目标 $2\cdot3-2=4$，$5\le4$ 失败，等价 $2\le1$；$\PGL_3$：$N=2,M=\GL_2$，(5.2)=$2\cdot4+3\cdot2=14$、目标 $16-2=14$ 取等。$\dim\PGL_n=n^2-1$、$\dim\GL_2=4$、$|N_P|=(|G|-|M|)/2$、$|N_P|=k(n-k)$ 均对。**对** |
| $|G|=|M|+2|N_P|$ | $\mathfrak g=\mathfrak m\oplus\mathfrak n\oplus\mathfrak n^-$，$\dim\mathfrak n=\dim\mathfrak n^-$。**对** |
| 一般不等式与 $H^2$ 界 | $\vd=\chi(T_S)=\dim H^0-\dim H^1$（q.sm）；$H^2_{dR}(X,L)\cong H^0_{dR}(X,L^\vee)^*$，$\dim H^0\le\operatorname{rank}L=|N_P|$，故 $|N_P|(2g-2)+|N_P|=(2g-1)|N_P|$。**对** |
| toy $0\times_{\mathbb A^n}0$ | $\kd=0$、$\vd=-n$、$T_0=k^n$ 在余次数 1（b146）：$\chi=-n$。**对** |
| CM 的二维核对 E3 | $Y=\mathbb A^2,Z=\{0\}$：$H^0_Z=H^1_Z=0$；$H^2_Z(\mathcal O_Y)\cong k[x^{-1},y^{-1}]/\big(k[x,y,x^{-1},y^{-1}]\big)$ 中 $x^{-1}y^{-1}\ne0$，且作为 $k$-空间无限维。$i^!\mathcal O_Y$ 集中在余次数 2（=codim）。**对** |
| $t$-结构伴随之 E4 | 对 $F\dashv$（此处 $F=\ob$）：$F$ 左 t-正合 ⇔ 右伴随 $R$ 右 t-正合；$F$ 右 t-正合 ⇔ 左伴随 $L$ 左 t-正合（由 $\operatorname{Hom}(Lx,y)=\operatorname{Hom}(x,Fy)$ 的消失判据即得）；故 $F=\ob$ t-正合时 $L$ 右 t-正合，由 $R\simeq L$ 得 $L$ 也左 t-正合。$L(k)=A_{G,\sigma}$。**引理方向对**（注：字面上由“$F$ t-正合”其实已可推出 $L$ 也左 t-正合；文中走 (乙)+$R\simeq L$ 是讲者路线，不因此变错。$F$ t-正合只出自讲者口述 b072，不是本稿自证。） |
| RH／$\mathcal O^{\oplus n}$ | 输入 3 的带正则奇点平坦联络 + c) Betti $\pi_1^{\mathrm{Betti}}$ 平凡 ⇒ 表示平凡 ⇒ 向量丛与联络平凡，$A_{G,\irred}\cong\mathcal O^{\oplus n}$。文中明标 $\mathrm{char}\,0$、$\texttt{external\_standard}$、不证 RH。**逻辑口径对**（对 DM 栈的 RH 细节未展开，属讲者引用范围） |
| B036→B047 与 B041 的最终代数 | §5 从 (5.1) 起一律用 B047 的减号（最终式 $\vd=\kd-|Z_H|$）；B036 只在 §4.4 改号史、§F、附录一处，claim 仅 C090 引它；B041 第一行 $(2g-1)$ 正确、第二行原板 $(2g-2)$ 只出现在“原板照录”的 display L656–660，随后 (5.2)/(5.3) 用 $(2g-1)$。**通过** |

### 4.2 亲自打开的原帧／放大（14 张；不是只读账本）

| 证据 | 我打开的文件（相对 `R2_yl04/frames/`） | 看到的内容／与稿核对 |
|---|---|---|
| B036 @01:37:04 | `crops/t5824_combining_zoom.png` | 右栏 `v.dim = k.dim + |Z_H|`，下一行 `(2g−2)|H|` —— 早期态确实为加号。**与 B036/S090 一致** |
| B047 @01:37:50 | `crops/t5870_combining_zoom.png` | 同栏 `v.dim = k.dim − |Z_H|`，下 `(2g−2)|H|`，上注 center of H —— 最终为减号。**B047 正确，R3 最终采用对** |
| B041 @01:53:00 | `crops/t6780_b041_lines_zoom.png` | 第一行 `… ≤ K.dim(LS_M) + |N_P|(2g−1) − 1`；第二行 `= (2g−2)|M| + dim Z_M + |N_P|(2g−2) − 1`；下 `WLOG: P⊊G is a maximal parabolic`。两行并存、笔误在第二行。**E002 原样保留、最终用 (2g−1) 对** |
| B043 @01:57:30 | `scan15/t007050.000.jpg` | `2 ≤ [(4g−4)−(2g−1)] |N_P| = (2g−3)|N_P|`；下 `|N_P|≥1`、`2g−3≥2 ⇔ g≠2`；右 `if |N_P|=1 ⇒ G has a SL2 factor`（字略被挡但可辨）；同板顶上还见 B042 的 `(2g−2)|G|−2=…` 展开。**读法一致** |
| B038 @01:40:00 | `scan15/t006000.000.jpg` | `Claim 1: ∀σ∈LS_M, K.dim(fiber at σ) ≤ (2g−1)|N_P|`；左 `LS_P→LS_M`、`M=P/N_P`、`N_P=unip. radical`。**一致** |
| B040 @01:46:00 | `scan15/t006360.000.jpg` | `Claim 2: LS_P→LS_M is generically smooth`；`obst. to smoothness is H^2_dR((n_P)_σ)`；余特征行（形似 `2ρ∨_G−2ρ∨_M: G_m→T`，并箭头到 `Z_M^0`）；`Easy to see: can modify σ by some rk 1 l.s. to make the H^2 vanish`。**note 只取 'a cocharacter' 是保守但不误；不能据 ASR 硬补板读** |
| B039 @01:42:12 | `dense_claim1/t006132.000.jpg` | `Reason: fiber = twisted version of LS_{N_P}`；`K.dim(LS_{N_P})≤v.dim+dim H^1(tangent complex)=|N_P|(2g−2)+dim H^2_dR(local system of rank …)≤|N_P|(2g−2)+|N_P|`。**与 §5.2 逐项一致** |
| B029 @01:13:15 | `crops/t4395_conclusion.png` | `H^0(A_G)≅H^0(j_*A_{G,irred})`、`H^0Γ(A_G)≅H^0Γ(A_{G,irred})`、`=k`（last time）、`H^0(Γ(O^{⊕n}))=k^n ⇐ n=1`。$H^0Γ$ 的 Γ 字形确与 RΓ 难分。**板读字形对；R4-L05 的读法提示必要** |
| B008 @00:14:09 | `dense_inputs/t000849.000.jpg` | 三条 Input：1) $\eta$ 在 red'ble 上 iso；2) $A_{G,irred}$ perfect cplx；3) admits flat ∇ w/ reg. sings.；旁边小字 “closed … reducible local systems”。**一致** |
| B032 @01:28:45 | `crops/t5325_inequality_wide.png` | `v.dim(S) ≤ k.dim ≤ v.dim + max_{s∈S} dim H^1(T_{S,s})`。**一致**（末下标字细，medium 合理） |
| B021 @00:45:15 | `crops/t2715_bottom.png` | `Kevin also shows Poinc_! = Poinc_* up to Eisenstein "error" ⇒ oblv^R = oblv^L ⇒ A_{G,σ} is in degs ≥0 too`。**一致** |
| B027 @01:03:30 | `scan15/t003810.000.jpg` | `A_{G,irred} is a v.b. w/ flat ∇ w/ reg. sings`；`c) ⇒ A_{G,irred} ≅ O_{L_G^{irred}}^{⊕n}`。**一致**（本帧没有看清 +RH 小字，属 B027 的 medium 注，不反驳） |
| B028 @01:10:15 | `scan15/t004215.000.jpg` | `i^! A_G = i^! O_{L_G} (by Eisenstein theory)`、`CM variety Y, i:Z→Y closed, i^! O_Y ∈ coh. degs ≥ codim Z`、`For us: i^! O is in degs ≥2 by a)+b)`。**一致** |
| B044 @01:59:43 | `crops/t7183_stable_remark.png` | `Bun_G^{stble} ⊆ Bun_G has codim ≥2 outside SL2, g=2`；`LS_G ×_{Bun_G} Bun_G^{stble} ⊆ LS_G^{irred}`。**一致**；也正因此见 R4-M02 的换号问题（该板确实写 G） |

**ASR 原文回查**：我亲自比对了 `_local/asr/p01_v3.json` 与 `transcript_audit.tsv`：196/196 的 text 等于 raw、196/196 的 start 相等。逐块读了 raw/corrected 的关键块：b008–b011、b014–b015、b020–b026、b048、b050–b054、b062–b068、b072–b077、b079–b080、b084、b088–b091、b097–b100、b104–b111、b116–b123、b136 附近、b146、b153–b172、b176–b181、b183–b196（尤其 b185/b186/b187/b188、b190–b194、b196）。b185 的 raw 确有 “Wait, I'm off by. Sorry, this was 2g minus 1.”，b186 的 $4g-4-(2g-1)$、b188 的 Dynkin 邻点都是在原文里。**没有回听音频**，所以“听到的”与“校读的”只能按 R1 的文本口径；我没有用 ASR 去替板书定字形。

---

## 5. 权利与元信息

- 题头与 §F 明写 **质量等级 B（未核）**；明说口述仅机器转写文字校读、**没有回听**、不是逐字稿、不是讲者审定；“讲者身份与所属机构待核”，全文无讲者实名（文中出现的 Kevin Lin 是**讲者归功的对象**，不是讲者姓名）；明确 medium 的存疑下标/箭头照实保留，low 只定位。**通过**。
- 公开 tex/PDF 未发现原始帧、音频、`\includegraphics`、长段英文逐字稿（最长的英文串是板书句或极短口述引语，如 “Wait, I'm off by. Sorry, this was 2g minus 1.” 13 词）；没有本机绝对路径；没有 R1–R4/Lead 角色码或内部审校报告复抄。`_local` 只在“原帧只在 \_local 私有区”这一句里出现，不是路径。Bilibili 编号只在题头来源。**通过**（以可见 tex/PDF 为限）。
- 补一句边界：原帧只在 `_local`，我的报告也只列相对账本的文件名，不复制原帧。

---

## 6. 范围限制

1. **没有回听音频**：只读 R1 raw/corrected 文本，并核 raw 与源 ASR jsonl 一致。口述同音、否定、量词、上下标仅凭文本不能最终判定；本轮确认的是“稿↔账本一致、算术可复算、原帧关键点目视一致”，不是“听辨无误”。
2. **原帧是抽样**：我开了 14 张（含 B036/B047 两张同板改号前后，以及 B041/B043/claim1/claim2/B029/B008/B032/B021/B027/B028/B044）。没有再看 47 条的全部，也没有重跑 R2 的 15 s 全程扫描/所有密集帧；confidence 的等级是 R2 的，我仅复核其中关键几条。
3. **外部文献未查**：没有独立查 Beilinson–Drinfeld、Kevin Lin、Riemann–Hilbert、Cohen–Macaulay 的原文；只按标准事实的表述核了内部一致性。讲者归属的名字/论文史不判定。`2ρ∨` 的板读我目视似有 2ρ 形，但尊重 R2 的 medium、本稿不写确切式，没有问题；若 v2 想升级它，需原人回看并改账本，不是 R4 本轮改。
4. **只审 v1**，没有 v2、没有复测；没有审 README、metadata、队列、team_log（本轮不写、不改）；`source/deep/claim_evidence_README.md` 不在共享层，见 R4-L04。
5. 未重做完整 GLC 证明（讲者也只是 outline）；所有“通过”仅指证据忠实与骨架推导层面，不表示学术证明已完成。

---

## 7. 闸门判定（本轮）

| 门 | 初判 | 理由 |
|---|---|---|
| D1 全场覆盖 | 初判基本过 | R1 196 块覆盖 0.0–7213.07 s、4 处源继承重叠与尾部 8 s 已说明；我复核 raw↔源 196/196。未回听。 |
| D2 画面落地 | 初判基本过（抽样） | 168 个 `\ev` 与账本一致，14 张原帧核对通过；未全看 47 条。 |
| D3 推理深度 | 结构深度足，但尚未全绿 | 各章定义/条件/推导/例子/边界齐全；R4-M03（E5 证明）、R4-M04（连通⇒Γ(O)=k）使“逐步可复算”有缺口；R4-M02 的换号影响 §6 的 proof。 |
| D4 证据忠实 | **不过（本轮）** | R4-M01 的 14 行 confidence 升格未销；R4-L02/L05 是次要项。 |
| D5 独立审校 | 进行中 | 这是首轮；须 R3 出 v2、同一 R4 逐项复测、Lead 判。 |
| D6 权利与闸门 | **本轮不判、目前不能进** | 权利口径未见违例（§5）；但处于退修，且共享 README/metadata/队列未就位（R4-L04）。编译本身 28 页、0 error。 |

**判定：REVISE／退修。状态：v1 不得作为“精读 v1 完成”登记；高 0、中 4、低 5 全 OPEN；待 R3 修 v2 后由 R4_yl04 原人复测。**
