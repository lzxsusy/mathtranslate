# BLK-018 / YL03 精读笔记 v1 · R4 独立红队审校（首轮）

- 审校者：R4_yl03（独立审校；未参加 R1/R2/R3，不写稿、不改账本、不改队列）。
- 日期：2026-12-25。
- 被审版本：`13_lecture_notes/BLK-018_yale2026_automorphic/notes/BLK-018_精读笔记_v1.tex` / 同名 PDF（23 页）。
- 冻结输入：同条目 `source/deep/transcript_audit.tsv`（209 块）、`source/deep/board_evidence.jsonl`（57 条）、`source/deep/claim_evidence.tsv`（100 行数据）。
- 版本钉：tex `5ff0eb16ca32490ecb95694c03c7b03469c43b6dd34df5384d2e1780be550369`；PDF `5ae9eafa9e37a7f07819418f72e3976baa5707dedcaeb71c04ed6fcff819fd55`；claim `6dc9d0b85e87e5edbd4e654bee8e93f912153d652822f767928c7665579869d9`；board `7aa2d235f5ffc3eee2d9a4d20af8357432609d6548d144f6a0745cde541d0c12`；transcript `ec2ef2dc1640e12f76e45e0764456da5ccefb49988f2f59cd860a0ea60c54915`。
  注：R3 自检登记的 PDF 旧哈希为 `303dab0…`，当前 PDF 文件 mtime 23:22:06（晚于 tex 23:20:29），应系其后重编译；抽查正文与 tex 一致，此处只记版本钉已变。

> **结论：REVISE／退修（首轮）。高 0 项、中 2 项、低 9 项。**
> 首稿有真功夫，不是长摘要；但证据账本对正文的覆盖不全（中），§6.5 条件链的“整理者按”有一处实质逻辑缺口（中）。
> **本轮不得进入 D6；不得登记为“精读 v1 已完成”或成品。** D3 结构深度初判基本达标，D4 证据忠实尚有中项未销，D5 独立审校只完成首轮、尚未复测。须 R3 修订、同一 R4 复测销项、Lead 判定后才行。

---

## 1. 统计与作者自报核对

| 项目 | 实测 | 作者自报／核对 |
|---|---|---|
| 汉字（CJK） | 全文 tex 15,057；`\begin{document}` 后 15,008（去注释）；§1–7 正文 11,897；读前须知 591；附录 A–F 2,520 | R3 自检 15,057 ✓（同口径为全文 CJK）；PDF 抽取 CJK 15,847 ✓ |
| PDF | 23 页；0 error；0 Overfull；6 Underfull；89 条 hyperref “Token not allowed in a PDF string” 警告 | 23 页 ✓；R3 自检 0 error ✓（警告为低级清理，不阻断） |
| 行间公式 | 35 处：`\[…\]` 22 + `equation` 13（两处 `array` 交换方块在其中） | 未自报 |
| 行内公式 | 约 635 对（全部 `$…$` 定界符计 696 对，含行间环境内者） | 未自报 |
| `\ev` 证据标记 | 147 个 = 板书 22 次（19 个不同 B 号）+ 口述 125 次（113 个不同 b 号）；置信 high 91 / medium 55 / low 1 | R3 自检 147 ✓，但“low 2 处”✗：逐个数只有 b209 一个 low `\ev`（b039 只在正文叙述里提 low，不是 `\ev`） |
| `\zb` 整理者按 | 41 段（含少量段内附 `\ev`） | 未自报 |
| claim 表 | 100 行、100 个 claim_id；board_read 17 / speaker_stated 67 / speaker_speculation 1 / editor_derived 11 / external_standard 4；high 59 / medium 39 / low 2 | 与 R3 自检逐项一致 ✓ |
| 板书账本 | 57 条：high 3（B008、B013、B023）/ medium 27 / low 27 | ✓；正文只引用这三条 high |
| 文字账本 | 209 块：high 127 / medium 63 / low 19；`corrected≠raw` 168；3 处 chunk 重叠 0.99/1.00/0.85 s；两处大缺口 37.41 s / 10.02 s | 全部 ✓；且 `_local/asr/p01_v3.jsonl` 的 raw 与 R1 `raw` 209/209 去空白后逐字相同 ✓ |
| 自测/补链 | 自测 8 题（明示整理者编写）✓；整理者补链索引 5 条 ✓ | ✓ |

**claim 表—正文的机器对应（重点）**：147 个 `\ev` 出现对应 132 个不同证据号；claim 表共 124 个不同证据号。交集 118；**14 个 `\ev` 证据号在 claim 表完全没有行**（详见 R4-M01）；另有 6 个账本证据号只在 claim 表、不出现在任何 `\ev`：b005、b030、b039、b121、b165、b181（不算错，但说明两套引用并非互映）。

---

## 2. 结构与深度（逐章）

| 节 | 初判 | 依据（简述） |
|---|---|---|
| §1 导读 | 合格 | 问题（自守/谱侧抛物结构是否相容）、三行“三个等号”、边界与阅读路线都在；没有冒充已证。 |
| §2 自守侧 Eis、伴随、存在性 | 好 | 有定义、左伴随 Hom 计算、proper 障碍与 Drinfeld 紧化/ULA 的讲者路线、GL₂ 旗的完整补链与 P¹ 例；边界明确（“不证明存在”“只限 GL2”“不借不可约局部系统”）。 |
| §3 谱侧 | 好 | 定义、拟光滑/Tor 振幅、提升=上三角=扩张⇒可约；只在 GL₂ 对照用可约性，并明确不推广。多数公式 medium，文中如实标注。 |
| §4 TFDC | 好 | 方块的逐箭头解释；把“交换”读成自然同构的数据；归一化只写到“未核”；G=T 的最低维核对正确。 |
| §5 证明骨架（一） | 合格（骨架级） | 约化到 B=T、对偶图、Step1（CT_*=CT_!、基变换、Zastava、除子）、Step2（partial enhancement）都有交代；但许多步骤是讲者 outline，本稿并未、也未声称给出完整证明。 |
| §6 证明骨架（二） | 基本合格，有一处中项 | 两类紧生成元、a_G、内自同态、整体截面=自同态、η 条件图景都在；但 §6.5 的“四步”把一处逻辑写坏了（R4-M02）。 |
| §7 代表计算 | 好 | Claim 的条件（g≥2、G adjoint）写全；Kirillov 模型只作定性；PGL₂ 的 H¹(ω)=k→A¹、G_m 单传递→点为商→H•(pt)=k 的链条可复算；a posteriori 与 Betti 对照、纤维重数、最后问答均有边界。 |

**不是长摘要**：每章都有可指认的问题、定义、结论、推导/步骤和边界；GL₂ 的 Serre 对偶—求值—一般截面补链与 PGL₂ 的简单传递核对是真正“能复算”的部分。主文 11,897 汉字（含题头须知约 1.25 万，全文 1.50 万），在 1.5–2 万字以内起步的建议内，**没有为长而长的注水证据**；但附录 B–F、各节“证据状态”与无数 `\ev` 仍明显复写（低，R4-L07）。

**是否把条件当已证 / 是否新造定理**：通篇把“η 同构⇒GLC”写成条件句，明确“本讲未证 η”、Barr–Beck 前提未给、TFDC 只引述，未发现把猜测写成事实的新定理。唯一越出“标准连接步骤”的整理者公式问题是 R4-M02 的推理表述（结论本身是讲者 b167 的条件结论，方向没错）。

---

## 3. 发现清单（按严重度；未销项一律 OPEN）

### 高：0 项

未发现高严重度问题：没有发现核心公式读反、把未证条件写成已证、或把低置信片段升格成核心定理。下节的两条“中”未清前仍不能 PASS。

### 中

#### R4-M01【中｜OPEN】claim 表没有覆盖 14 个 `\ev` 证据号；正文“完整逐条对应”不实
- **位置**：`source/deep/claim_evidence.tsv`（全表）对照 `notes/BLK-018_精读笔记_v1.tex`；tex L931“完整逐条对应见同目录 source/deep/claim_evidence.tsv”。
- **事实**：147 个 `\ev` 中，下列 14 个证据号在 claim 表**没有任何一行**（共 14/147 次、14/132 个不同证据号，约 9.5%/10.6%）：
  `b022`（谱侧“先拉回再推前”，§3.1）、`b027`（自然同构的数据，§4.2）、`b018`（只 outline 证明，§4.2）、`b051`（谱常项 q_*p^*，§5.2）、`YL03-B028`、`YL03-B029`（Step 1 板，§5.3）、`b074`（除子是零点除子，§5.3）、`b077`（博士论文归属，§5.3）、`b078`、`b079`、`b080`、`b082`（compactified Eisenstein／难度守恒，§5.3）、`b123`（IndCoh_Nilp 的 Levi 量词，§6.1）、`b133`（“恰有一个”，§6.6）。
  其中 b018、b027、b078–b082、b133、b077 是实质性归属/结论。另有 `b009`（medium，“p_! 需 proper 才良好”的出处）既不进 `\ev` 也不进 claim 表（见 R4-L03）。
- **为什么是问题**：R3 自检宣称“每条核心结论/独立展示公式/editor_derived 关键补料均须有行”“每行至少一个 id 出现在正文”，正文也称“完整逐条对应”；D4 要求逐条可追。被 14 个 `\ev` 引到的句子无法在 claim 表追溯，且其中有实质归属。它不是数值错误，但属于**证据账本完整性的真实缺陷**，会阻碍 D4 机检。
- **证据**：对 tex 的 `\ev` 正则抽取（147 个，参数 4 个，无缺参）与 claim 表 evidence_ids 求差；`16 ev ids …` 见上列。147 个 `\ev` 与冻结账本的证据号、时刻、confidence、provenance **逐个一致**（0 error），说明不是引用假号，纯粹是 claim 表漏行。
- **修法**：为这 14 个证据号补 claim 行，或把其并入已有同义行（改 evidence_ids/t_refs，别把不同 claim 硬并）；b009 同时补；逐行写 note_locator、t_refs、provenance、confidence（及必要的 note）。若决定不把某些纯引导句称为 claim，则把 L931 的“完整逐条对应”改成“核心结论逐条对应”，并列出不映射的 id。建议至少把 b018/b027/b077/b078–b082/b133 列为正式 claim。

#### R4-M02【中｜OPEN】§6.5 四步条件链：把“函子”写成“对象”，并把 conservative＋左伴随当等价判据
- **位置**：§6.5 正文 tex L612、L614；自测第 8 题答案 L916 同错。参见 claim ED006。
- **原文**：“由 \eqref{eq:temp-mod}，$L_G^{\mathrm{temp}}$ 是 $a_G$ 模范畴里的对象”；以及“（iii）由 \eqref{eq:temp-mod} 与 $L_G^{\mathrm{temp}}$ 有左伴随、conservative，得 $L_G^{\mathrm{temp}}$ 是等价”。
- **为什么错/风险**：
  1. $L_G^{\mathrm{temp}}$ 是**函子**（temp→QC），不是 a_G-模范畴里的对象；这是范畴层面的类型错写，会误导读者以为 a_G 模等于一个函子。
  2. **conservative＋有左伴随不推等价**（例如 Ab↪Grp 有左伴随阿贝尔化、保守且忠实，但不本质满）。原句把 Barr–Beck 的假设当成了等价判据。真正缺的那一句是：在 Barr–Beck 给出的等价 temp ≃ a_G-Mod(QC) 下，$L_G^{\mathrm{temp}}$ 对应**遗忘函子** a_G-Mod(QC)→QC（或单子是 a_G⊗−）；于是若 η 是同构，a_G≃O，单子/代数退化为单位，遗忘函子（即 $L_G^{\mathrm{temp}}$）是等价。保守性与左伴随存在是 Barr–Beck 的输入/伴随来源，不是这一结论的充分理由。
  3. 讲者 b167 只说“if eta is an equivalence, then LG temp is an equivalence”（条件句子，方向正确），没有给出这条错误判据；错在整理者把它“规整成四步”的补链。故不属讲者归属错误，属整理者越界展开。
- **修法**：重写 (i)–(iv)： (i) 假设 η 同构 ⇒ a_G≃O；(ii) a_G-Mod(QC)≃QC；(iii) 由 adjunction（作用 Poinc ⊣ L_G^temp）的 Barr–Beck，temp≃a_G-Mod，且在此等价下 $L_G^{\mathrm{temp}}$ 就是遗忘函子，a_G≃O 时它是等价；(iv) 再用紧生成/Arinkin–Gaitsgory 识别本质像得 L_G 等价。删掉“是 a_G 模范畴里的对象”，并同步改自测 8 的答案。可写“这里没有把 conservative＋左伴随当一般等价判据”。
- **下一轮测试**：v2 中检索“对象”“左伴随、conservative”“conservative”句；逐字复读 §6.5 与自测 8，确认显式出现“遗忘函子”或“单子 a_G=O”的识别；确认没有残余“conservative+left adjoint⇒equivalence”的句子。

### 低（建议 v2 一并修；不单独构成退修阻断，但未改前仍记 OPEN）

#### R4-L01【低｜OPEN】§1 先修把标准伴随方向写反
- **位置**：tex L91：`（$f_*\dashv f^*$、$f_!\dashv f^!$）`。
- **问题/证据**：`⊣` 按全篇用法是“左伴随于”，标准是 $f^*\dashv f_*$（更别说同篇 L150、L158 自己写对了 $q^*\dashv q_*$）。应作 $f^*\dashv f_*$、$f_!\dashv f^!$。
- **修法**：改 `$f^*\dashv f_*$`。这里只是先修清单，不影响正文推导。

#### R4-L02【低｜OPEN】§5.2 说“两条竖箭头都由 QC(LS_G∨) 作用在 DM(Bun_G) 上”
- **位置**：tex L392，对照 L379–385 的图。
- **问题**：右列是 QC(LS_T∨)→DM(Bun_T)，其竖直箭头应是“QC(LS_T∨) 作用在 DM(Bun_T) 上、把 O 送 Poincaré（T 版）”，与左列的 G 不同。按字面理解“两条都是 G”与图不符。
- **修法**：改成“左、右两列分别由 QC(LS_G∨) 作用在 DM(Bun_G)、QC(LS_T∨) 作用在 DM(Bun_T) 给出，均把 O 送到对应的 Poincaré 对象”。（b052 的口述只直接说左侧，右侧由图形/类比给出，可标整理者读图。）

#### R4-L03【低｜OPEN】“p_! 要 proper 才性质良好”一句缺 b009 的出处
- **位置**：tex L173–174，`\ev{t=00:06:28}{b010}{high}` 只管到“紧化”。proper 的条件来自 b009（t_start 362.90，medium，R1 记“p lower shriek only … if proper”），该块既无 `\ev` 也无 claim 行。
- **修法**：在“proper 性之类的好条件”后补 `\ev{t=00:06:2x}{b009}{medium}{speaker_stated}`（按账本起点向下取整到秒；本稿口径 b009→00:06:02），并加 claim 行/并入 M01 的补行。保持“讲者的 de Rham 语境解释、非普遍定理”的限定。

#### R4-L04【低｜OPEN】把 ASR 的 “order of the characteristic cycle” 直接写成“重数”
- **位置**：tex L660（§6.6，Whittaker 系数“维数等于某点的特征循环的重数”），块 b138 medium。
- **证据**：R1 transcript_audit 对 b138 的 note 明写“'order of the characteristic cycle' 疑为 multiplicity，未改”；R1 报告把它列为不确定词。正文没有“疑为/未听校”的标记，等于把一个未回听的词义固定成“重数”。
- **修法**：写“某种重数（转写作 order，仅文本校读）”或加脚注；或删去该细节只保留“维数等于某点特征循环的某种重数（未核）”。不要让它承重（它不在主推导里，只需如实降级）。

#### R4-L05【低｜OPEN】claim 表的 confidence 口径混用：editor_derived 行不是来源最小值
- **位置**：`claim_evidence.tsv` 的 ED001/ED002/ED003/ED005/ED006/ED008/ED009。
- **事实**：非 editor 行 99/100 的 confidence＝所引证据的最小 confidence（只有 XS003 external high 对 medium，属另一类）；editor 行却有 7/11 不等：ED005 high 而其 B040、b147 是 medium；ED006 medium 而其 b154/b156/b165/b167 都 high；ED008 high 而 b191 medium；ED009 high 而 b193 medium；ED001/2/3 high 而 B010/B016 medium。正文 L72 说“high/medium/low 是证据本身的置信”，自检也把两列直接说成一致。
- **修法**：若 confidence 是“整理者推导的可靠度”，应在 TSV 表头/README 说明，别与 evidence confidence 混列；否则统一取来源最小值（或另设 claim_confidence、source_confidence 两列）。

#### R4-L06【低｜OPEN】XS001 的 Riemann–Roch 被记为所用，但正文推导没有用它
- **位置**：tex L221、L890、L931；claim XS001。
- **事实**：§2.4 的实际链条是 Serre 对偶→H¹=0→求值满射→一般截面无处零（还有关联簇维数计）。行间没有出现 RR 公式 $h^0-h^1=\deg+r(1-g)$，也没有用它算 $\dim H^0(E\otimes Q)$。把 RR 说成“给出求值满射”名不副实（h¹ 消失其实来自 Serre 对偶+负次数）。
- **修法**：要么在补链中真正用 RR 算 $h^0(E\otimes Q)=\deg E-d+2-2g$，要么删 XS001 及把 RR 列在方法里的字样。Serre 对偶与求值满射照旧成立。

#### R4-L07【低｜OPEN】证据标记与附录复写偏重，局部妨碍阅读
- **位置**：全文；各节“证据状态”（§2–§7 共 6 段）；附录 B（关键公式）、C（依赖表）、D（补链索引）、E（自测）、F（证据与可信度）。
- **量**：147 个 `\ev` 分布在 §1–§7：1/16/10/6/42/43/29；主文 11,897 汉字 ≈ 每 81 字一个 `\ev`；另有 41 个 `\zb`。§5–§6 有 85 个 `\ev`，原 PDF 第 5、11 页可见段落被 〔t=…·b…·confidence·provenance〕 频繁切断。附录 2,520 汉字（占全文 17%），B–F 与正文/各节证据状态多重复写。
- **判断**：内容不水，但**阅读流畅性明显被证据元数据拖累**；`\ev` 的 t、b 号、confidence、provenance 同为正文小字，读者要越过大量记号。§10.6 说公开笔记不是项目工作日志。
- **修法（不阻断）**：核心结论处保留短 `\ev`（或只留证据号），其余 t/置信/来源移到脚注或一个末表；删/合七段“证据状态”；合并附录 B/C/D 为一张表；自测留 5 题或更短。**不要为了缩短而删 GL₂ 的补链和必要边界。**

#### R4-L08【低｜OPEN】“确定的范数”是错字
- **位置**：tex L715：“精确的公式没有读定；本稿不把它写成一条确定的**范数**”。应为“公式”。
- **修法**：改“公式”。（该句前文正是“精确的公式没有读定”。）

#### R4-L09【低｜OPEN】术语表把 CT_* 的左/右伴随写含糊反了
- **位置**：tex L813：“$\CT_*$ … 与 $\Eis_!$ 左伴随”。
- **问题**：全篇的正确说法是 $\Eis_!\dashv\CT_*$，即 **CT_* 是 Eis_! 的右伴随**（L141“Eis_! 左伴随于它”）。术语表这句可读成 CT_* 是左伴随，方向相反。
- **修法**：改“是 $\Eis_!$ 的右伴随（$\Eis_!\dashv\CT_*$）”。

### 其他观察（不计 finding，留给 v2/Lead）

- B023 的 high 用的是 27:30 裁剪帧 `zoom/z_1650_tfdc.png`；该帧下部被讲者头部挡了一部分。我用同板邻帧 `scan/st002720_000.jpg`、`st002740_000.jpg`、`st002750_000.jpg` 见到较完整的下排 `IndCoh_Nilp(LS_G∨)` 与右上 `D(Bun_G)`，与 read_latex 相符。建议 B023 note 里补记“同板邻帧辅助”，并不改变其 high。
- R2 的 B031/B032 写 `Bun_N^Q`，正文统一用口述的 `Bun_N^ω` 并在 L427、L819 明说字形未核——这个处理是对的，没有用 ASR 补板书。
- 低置信 b039 的英文短语（56 字符）被引用；全稿只有这一条 56 字符的英文长串，其余是极短词/引语，**未发现长段英文逐字稿、原帧/图片、绝对路径或 R1–R4 角色码**。`\includegraphics` 未出现。
- 编译有 89 条 hyperref “Token not allowed in a PDF string” 警告（标题里的数学），0 error、0 Overfull、6 Underfull；不阻断，v2 可用 `\texorpdfstring` 清理。

---

## 4. 已通过的关键复算与独立回查

### 4.1 手算／复算（未依赖下游稿）

| 项 | 结果 |
|---|---|
| 形式伴随 | 对 F∈Shv(Bun_M),G∈Shv(Bun_G)：Hom(p_!q^*F,G)≅Hom(q^*F,p^!G)≅Hom(F,q_*p^!G)；用 p_!⊣p^!、q^*⊣q_* 各一次。正确；且稿中明说这只是“若存在则伴随”，不证 p_!,q^* 存在。**通过** |
| GL₂ 旗（Serre 对偶/求值） | deg(K⊗E∨⊗L(x))＝(2g−2)−degE+d+1，d 足够负时为负 ⇒ h⁰=0 ⇒ H¹(E⊗L⁻¹(−x))=0；短正合列给 H⁰(E⊗L⁻¹)→(E⊗L⁻¹)_x 满射。秩 2 ⇒ 每个 x 的坏截面条件余维 2；关联簇维数＝h⁰−1< h⁰，故一般截面无处零，得 L↪E。**通过** |
| P¹ 例 | E=O⊕O，对每个 d≥0，(x^d,y^d) 无公共零点 ⇒ O(−d)↪O^⊕2。**通过**（且论证对 g=0 也成立，稿中“不需要 g≥2”是对的） |
| GL₂ 谱侧可约 | 上三角 B-提升（对角 L1,L2）↔ 0→L1→E→L2→0；E 含真线子局部系统 ⇒ 可约。稿中只用于 GL₂ 对照，没有借“不可约局部系统存在”。**通过** |
| G=T 最低维 | q=p=id ⇒ Eis_!=CT_*=id，方块两个横向都是恒等，竖向为同一个 L_T。形式核对成立，且明说只查记号、不证一般 G。**通过** |
| 截面＝自同态 | RΓ(LS,a_G)≅RHom_QC(O,a_G)≅RHom_D(Poinc,Poinc)：第一式 global sections＝单位张量–Hom；第二式用 a_G 为内自同态对象。与 b147 口述及 B040 的 B “associative alg./unit map” 一致；稿中也明确区分 a_G 与 REnd(Poinc)。**通过** |
| PGL₂ 样本 | Serre 对偶 H¹(X,ω_X)≅H⁰(X,O_X)∨=k；RΓ(X,ω) 的 H¹ 部分为 A¹。G_m 在 A¹∖{0} 上单传递（λ=b/a），商为点；常值层 End＝H•(pt)=k。**通过** |
| 条件边界 | g≥2、G adjoint、η 同构**未证**、Barr–Beck 前提未给、TFDC 只引述——这些在 §6.5、§7.1、证据说明中一致保留；低亏格没有编造反例；a posteriori 写成条件读法。**通过** |
| 标准事实 | Serre 对偶、六函子伴随、RR 公式叙述、Barr–Beck 的粗略说法本身无错（RR 未实际使用见 L06）。**通过** |

### 4.2 亲自回看的 R2 原帧/放大（10 张 zoom 全看 + 7 张 frames + 3 张 scan 邻帧）

| 证据 | 我打开的文件 | 我看到的内容／与稿核对 |
|---|---|---|
| B013 @00:08:30 | `R2_yl03/frames/ev_t000830_000.png`（+ 自裁放大 `crop_830_def.png`）、`zoom/z_510_def.png` | 左板 `Def Eis_! : Shv(Bun_M)→Shv(Bun_G)`，下写 `p_! q^*`；右板 Rmk1 `Eis_! is left adj. to CT_* = q_* p^!`、Rmk2 “CT_* is evidently defined … Braverman–Gaitsgory ⇒ Eis_! is defined”。与 §2 的 high/medium 板读相符。**一致** |
| B010 @00:05:30 | `zoom/z_330_left.png`、`frames/ev_t000530_000.png` | Rmk1 的 `CT_*=q_*p^!` 可见（p 的上标 ! 可辨）；Rmk2 存在性句。**一致** |
| B016 @00:14:30 | `zoom/z_870_spec.png` | `Eis^spec: IndCoh_Nilp(LS_M∨)→IndCoh_Nilp(LS_G∨)`；斜箭头旁 `p∨_* q∨^*`；`q∨ quasi-smooth ⇒ q∨* exists`；另有无 Nilp 的 `IndCoh(LS_G∨)` 一行。**一致**，稿不录无 Nilp 行是对的 |
| B023 @00:27:30 | `zoom/z_1650_tfdc.png`，另 `scan/st002720_000.jpg`、`st002740_000.jpg`、`st002750_000.jpg` | 上排左 `D-mod(Bun_M)`、右 `D(Bun_G)`（原样确非 D-mod）；竖 L_M、L_G；下排 `IndCoh_Nilp(…M)`→`IndCoh_Nilp(…G)`，下方 Betti & restricted。**一致**；右上 D(Bun_G) 的“简写读法”标注诚实 |
| B030 @00:37:30 | `zoom/z_2250_inputs.png` | `Various geometric inputs: Thm (Drinfeld–Gaitsgory,…): CT_*=CT_!`；括注只清楚到 “2nd a…”，稿不补它。**一致** |
| B031 @00:39:30 | `zoom/z_2370_ctdiag.png` | `Bun_N^Q ×_{Bun_G} Bun_B`、到 Bun_N^Q/Bun_B/Bun_G/Bun_T 的箭头、A¹ 的指数映射。**一致**（上标确实像 Q，稿用口述 ω 并标未核） |
| B032 @00:44:30 | `zoom/z_2670_zast.png` | `Zast ⊂ Bun_N^Q ×_{Bun_G} Bun_B`；`Check: pull-push for … is the same as for Zast`；左 “two flags generically transverse / open Zastava space”。**一致** |
| B038 @01:24:00 | `frames/ev_t012400_000.png` | `Def: a_G ∈ QCoh(LS_G∨)`，下一行等号及 `L_{G,?}(Poinc)`；下标粘连、读不实。“Ran? 存疑”如实。**一致** |
| B040 @01:26:30 | `frames/ev_t012630_000.png` | 右板 “See a_G is an associative alg. in QCoh(LS_G∨) … receives a map η: O_{LS_G∨}→a_G unit map”。**一致** |
| B043 @01:41:00 | `frames/ev_t014100_000.png` | 左板 `L_{G,temp}: D-mod(Bun_G)_temp→QCoh`、 “has a left adj. (acting on Poinc)”、“is conservative (by FR)”；右板 Upshot (Barr–Beck)。**一致** |
| B046/B050 @01:49:30 / 01:59:00 | `frames/ev_t014930_000.png`、`frames/ev_t015900_000.png` | `Sample calculation: Claim (dR): Γ(a_G)=k if g≥2 (genus)`；B050 右侧新增 “G is adjoint”。**一致**（B050 还露出 Poinc=j… 的碎片，稿未采用，属保守） |
| B051 @02:01:30 | `frames/ev_t020130_000.png` | `A posteriori: this corresponds to Γ(LS_G^?⊗Θ)=k`，上/下标不清；稿“不采用”正确。**一致** |
| B029 @00:35:30 | `zoom/z_2130_step1.png` | `Step 1: Calculate where O goes`、`~ CT_*(Poinc)` 及另一条带 q^*、δ 的式子；与 §5.3 “第二路不写公式”一致。**一致** |
| B033 @00:51:30 | `zoom/z_3090_div.png` | 只能看清少量 `…→ Bun_T`、`∑ n_i α_i^∨` 片段（low）。稿没有用它支撑公式。**一致** |

**ASR 原文回查**：`_local/asr/p01_v3.jsonl` 的 raw 与 R1 `transcript_audit.tsv` 的 raw 去空白后 209/209 相同（我亲自跑对比）；逐块读了 raw/corrected 的关键块：b009–b011、b020–b024、b031、b039、b043、b048、b058、b060、b084、b086、b090、b094、b100、b118–b125、b130–b136、b142–b147、b151、b154、b156、b161–b162、b165–b168、b170、b172、b174–b175、b180–b186、b189–b209。未回听音频。

**机器核对（我亲自跑）**：147 个 `\ev` 的 t 与账本起点（b 为 floor 到秒）／板读 t_str、confidence、provenance 全部一致（0 error）；100 行 claim 的 t_refs 与 evidence_ids 的时刻一一对应（0 error）；所有 `\ref/\eqref` 可解析（0 unresolved）；无 `\includegraphics`、无绝对路径、无角色码；PDF 23 页、0 error、0 Overfull、6 Underfull。**`\ev`→冻结账本 0 错，但 `\ev`→claim 表有 14 个缺口（R4-M01）**。

---

## 5. 权利与元信息

- 标题与题头明确“**质量等级 B（未核）**”，不是 A；正文明确“口述仅文本校读，**没有回听**，不是逐字稿”“引用前回原片”。**讲者身份与机构待核**、不写实名。右上元信息与文稿一致。**通过**。
- 公开层未发现原始帧/图/音频、`\includegraphics`、长段英文逐字稿（最长英文串为 b039 的 56 字符低置信引语，已注明 low）、本机绝对路径、R1–R4 角色码或内部审校报告复抄。Bilibili 信息只在题头来源；权利声明在。**通过**（以我可见的 tex/PDF 为限）。
- 引号短句是转述/板书词，稿中已作说明；没有把低置信整段升格为逐字引语。

---

## 6. 范围限制

1. **没有回听音频**：只读 R1 raw/corrected 文本，并核对 raw 与原 ASR jsonl 一致。口述中的同音、否定、量词、下标仅凭文本不能最终判定（R1 已声明）。因此我“确认”的是**稿与账本的对应和可复算性**，不是“听辨无误”。
2. **原帧是抽样**：看了 R2 的 10 张 zoom 全图、7 张 frames 与 3 张 scan 邻帧（共 20 张），不是 57 条全看；B023 的 high 我依据相邻 scan 帧辅助确认，未独立重新评级 R2 的 confidence。未重跑 10 s 全程扫描，也未复核 R2 每条 read_latex 的像素。
3. 未查外部论文/讲义；只核了稿中作为标准事实使用的 Serre 对偶、伴随、Barr–Beck 的表述。讲者归属的“给某人/某文”只按转述对照，不判断学术史；讲者身份未核。
4. 只审 v1；没有 v2，也没有复测。未审 README、metadata、队列、团队登记（本轮不写）。
5. 没有重算完整证明本身（讲者亦只 outline）；对 §5–§6 的“通过”指作为**证据忠实的骨架叙述**，不表示学术证明已完成。

---

## 7. 未决（全部 OPEN，待 v2 复测）

- **OPEN R4-M01**：claim 表补 14 个 `\ev` 证据号（及 b009）后机检 `evid−claimids=∅`；`claim→ev` 另 6 个只作提示不算错。
- **OPEN R4-M02**：§6.5 四步与自测 8 重写并显式写“遗忘函子/单子”；不得再把 conservative＋左伴随当等价判据。
- **OPEN R4-L01 … R4-L09**：见上，逐项销项（L07 可经 Lead 同意压缩/不改但须记明）。
- **不要求消除的“未核”**（这些是诚实边界，v2 也不得补成已核）：TFDC 全称；a_G 的板上 `L_{G,Ran}` 下标；§5.3 Step 1 的第二路交换式；j₁,j₂ 的精确下标与星/叹次序；B016 无 Nilp 行与 Nilp 行的关系；B051 上标不明式；normalization shift/twist 具体公式；η 同构性的证明；Barr–Beck 的假设；讲者身份/机构。
- 未决问题（讲者路线本身）：η 同构未证；`g≥2` 为何 serious（低亏格反例本讲未给）；`L_G` 由条件链得等价的完整证明细节（本讲只 outline）。这些不是 v1 的“错误”，但不能在 v2 被写成已证。
- **复测判定建议**：R3 交 v2 后，先机检 M01 与文本重写（M02），再抽查 3–5 处新增 claim 行的 t/conf/provenance；2 项中项清零、低项已改或经 Lead 判定可留，方可写“PASS，候选”；D6（PDF/目视/条目校验/登记）仍由 Lead 另行走。

---

*本报告为首轮独立报告；v2 复测时应保留本文件并另起“复测”段追加，不覆盖首轮。私有同文：`13_lecture_notes/_local/deep/work/roles/R4_yl03/review_report_v1.md`；逐项清单：同目录 `R4_recheck_checklist.tsv`。*

---

# 二轮复测（v2）· 同一 R4

- 复测日期：2026-12-25。
- 复测对象：`notes/BLK-018_精读笔记_v1.tex`（sha256 `369a2d7007a4778b7d69b2284d6415f51e0a450130ef8ce498ce107d1dce549d`）；同名 PDF（sha256 `3230f21a2c9674614fb521d6c98ff2d64a0897d7cb099dd936d970a2f07cd449`，20 页）；`source/deep/claim_evidence.tsv`（sha256 `123329f7681fbaee61ae4a3380b72b00ce9e3e9d90e544e4bffae2d3d5fec2d4`，112 行数据）；新增 `source/deep/claim_evidence_README.md`。
- 首轮留存：`source/deep/round1/` 的 tex `5ff0eb16…`、PDF `5ae9eafa…`、claim `6dc9d0b8…`、review `b3d201f9…` 与首轮版本钉逐字节相符；本轮追加前共享 `review_report.md` 前 205 行与 `round1/review_report_round1.md` 逐字相同（16,234 字节）。**首轮结论保留不改。**
- 本轮结论：**PASS（可作精读 v1 候选／B；D6 由 Lead）**。首轮高 0、中 2、低 9：**中 2 全部已销，低 9 全部已销**；未发现新的高/中错误。v2 仅有 **1 个低严重度排版回归 R4-N1**（删 `\ev` 留下的 19 处孤立标点；渲染页 6、11、14、15、16 等可见），不阻断内容/证据门槛，**建议 Lead 在 D6 前让 R3 清理**。D6 仍由 Lead，R4 未做。
- 复测者与首轮同一人（R4_yl03）；本轮未改正文、账本、队列。

## 二轮 1. 首轮 finding 逐项核销

| 首轮项 | 首轮严重度 | 状态 | v2 复核依据 |
|---|---|---|---|
| **R4-M01** | 中 | **已销** | claim 100→**112 行**；新增 `OR069–OR080`、`BR018` 共 13 行，覆盖首轮全部 14 个缺号（b018,b022,b027,b051,b074,b077,b078,b079,b080,b082,b123,b133,YL03-B028,YL03-B029；B028/B029 合并为 BR018），并补 b009→OR080。机检 `\ev` 117 次→109 个不同证据号，**每个都在 claim 表（ev-only=∅）**。`claim_evidence.tsv` 数据 112 行、112 个唯一 claim_id。 |
| **R4-M02** | 中 | **已销** | §6.5 L607–616 重写：明确“在 Barr–Beck 等价下 $L_G^{\mathrm{temp}}$ 对应遗忘函子 $a_G\text{-}\mathrm{Mod}(\QC)\to\QC$”，单子为 $a_G\otimes(-)$；若 η iso ⇒ $a_G\simeq\mathcal O$ ⇒ 遗忘函子为恒等 ⇒ 等价；四步清单同步。L616 加 Ab↪Grp 反例（左伴随 Abel 化、conservative、不本质满）正确。自测第 3 题（L851–852）同步改写。检索确认旧句“是 $a_G$ 模范畴里的对象”“便得到它是等价”已消失。结论与讲者 b165–b167 的条件句不冲突，且仍声明不补 Barr–Beck 假设。 |
| **R4-L01** | 低 | **已销** | L93 已改 $f^*\dashv f_*$、$f_!\dashv f^!$；全文 `f_*\dashv f^*` 检出 0。 |
| **R4-L02** | 低 | **已销** | L390 分写：左列 $\QC(\LS_{\check G})$ 作用在 $\DM(\Bun_G)$、右列 $\QC(\LS_{\check T})$ 作用在 $\DM(\Bun_T)$，右列注明“按图形与类比读出的整理者补充”；旧“两条竖箭头都由…”0 命中。 |
| **R4-L03** | 低 | **已销** | L175–178 在 proper 句后新增 `\ev{t=00:06:02}{b009}{medium}{speaker_stated}`，并保留 b010 的 high；b009 入账为 OR080（medium，t_refs 00:06:02）。与 R1 raw 相符。 |
| **R4-L04** | 低 | **已销** | L662 改为“特征循环的**某种重数（转写作 order，仅文本校读，未回听）**”；不再把未听校词义写成定论。 |
| **R4-L05** | 低 | **已销** | claim 表加 `source_min_confidence`、`derivation_confidence` 两列及 README。逐行机检 112/112：`confidence == source_min_confidence == min(evidence confidence)`；`derivation_confidence` 仅 editor_derived 非空：high 10 / medium 1 / 空 101；README 的 provenance、confidence、derivation 分布全部相符。 |
| **R4-L06** | 低 | **已销** | 全文 `Riemann`、`Roc` 命中 0；XS001 已删（external_standard 3 行：XS002–XS004）。已无“列 RR 而不用”的虚列。 |
| **R4-L07** | 低 | **已销（主诉）** | 实测全文 CJK **13,786**（首轮 15,057）、**20 页**（首轮 23）、`\ev` **117** 次 / **109** 个不同号（首轮 147/132）；自测 **6** 题（首轮 8）；删附录 B–D 与各节“证据状态”（0 处残余）；重编 0 error、0 Overfull、0 hyperref、4 Underfull。首轮要求的必要内容未删：GL₂ 旗 §2.4（L199–222）、谱侧可约 §3.3（L270–286）、PGL₂ §7.3（L722–743）、g≥2 serious 与低亏格不成立（L693）、Eis 依赖 P（L342–344）、η 未证/Barr–Beck 未给/归一化未核 均在。另见新低项 R4-N1（排版回归）。 |
| **R4-L08** | 低 | **已销** | `范数` 全文 0；“不把它写成一条确定的公式”命中 1（L715）。 |
| **R4-L09** | 低 | **已销** | 术语表 L811 已作“是 $\Eis_!$ 的右伴随（$\Eis_!\dashv\CT_*$…）”。 |

**结论：11/11 首轮 finding 已销。** 首轮高 0 项不变。

## 二轮 2. 复测中新发现

### R4-N1【低｜OPEN，非阻断】删 `\ev` 留下 19 处孤立标点，PDF 可见

- **位置**：v2 tex 的 19 个“只有标点”的行（L242 `；`、L244 `。`、L250 `。`、L447 `。`、L450 `。`、L467 `。`、L476 `。`、L478 `。`、L547 `。`、L553 `；`、L642 `。`、L658 `。`、L666 `。`、L692 `。`、L708 `。`、L711 `。`、L713 `。`、L787 `。`、L789 `。`），都是删去 `\ev{…}` 后遗留的句末标点。
- **实际排版**：渲染页（我抽看 20 页中的 11 页：1、4、6、11、14、15、16、17、18、19、20）中确实可见独立句号/分号：例如 p11 “只需看有限多个点附近的小‘气泡’”与“讲者提到…”之间有一个孤立的“。”；p11 “这只是粗略的话”后另有“。”；p14 $\eta$ 同构引语后的证据标记下一行只有“。”；p15、p16 亦有句首标点的孤行。`pdftotext -layout` 在 p6、p11、p14 也检出纯标点行。
- **影响/严重度**：只是**排版回归**，不改语义、不改公式；读得懂，但显得粗糙，且部分句读被拆开。故记 **低**，不阻断 PASS/候选资格。它来自为满足首轮 L07 而做的删宏操作，属于 v2 新引入，不是首轮 finding 未销。
- **修法**：把这 19 行的标点并回上一句（或恢复必要的 `\ev`，让标点紧跟证据后，例如把 `\ev{…}。` 留在同段）；运行后 `grep` 确认无“仅标点”行；重编 PDF，复看 p6/p11/p14/p15/p16。
- **D6 前建议**：由 R3 做一次纯文本清理并由 Lead 重编；不需要第三轮 R4 内容复测（若 Lead 愿意，可让 R4 只做 1 次 grep + 1 页目视确认）。

### 非 finding 的观察

- **脚注聚合可接受，但本地锚点变弱**：10 条 `同段其余证据号` 脚注共列 26 个不同 id，其中 24 个已不在任何 `\ev` 中（例：b022、b024；b074–b077、b101；b133–b135；b145/B040/b146；b207–b209）。这些 id 全在 claim 表、都在冻结账本、可逐项追；README 的“正文未以 `\ev` 出现但表中保留不算法错”与此一致。只是脚注不给各 id 的 t/confidence，读者若要对应到具体句子需查表。它是首轮 L07 的可读性取舍，**不算缺陷**；若 D6 顺手，可给脚注补极短 t 或少量的 `\ev`。
- **共享 notes 目录下没有 v2 的 `.log`**（只有 tex/pdf）；因此我据 Lead 的哈希核对共享 PDF（20 页），并把 v2 tex 复制到 R4 私有目录用 xelatex 连编三次取得日志：**20 页、0 error、0 Overfull、4 Underfull、0 hyperref warning、0 Missing character**。R3 所称 “hyperref 0” 与我的私有重编一致。（4 Underfull 是低级排版提示，不阻断。）
- v2 保留了“讲者待核、未回听、B 不是 A、未转载原帧”；无 `\includegraphics`、无绝对路径、无 R1–R4 角色码、无内部报告复抄（我另 grep 复核）。删附录 B–D 后所有 `\ref/\eqref` 仍解析（labels 19，refs 15，unresolved 0）。

## 二轮 3. 机检、复算与独立回查

- **`\ev`↔冻结账本**：117 个 `\ev`，4 参数齐全；口述 99 次（98 speaker_stated + 1 speaker_speculation）、板书 18 次（board_read）；high 73 / medium 44 / low 0（首轮 147 个：high 91 / medium 55 / low 1）。**117/117** 的 t 与账本（b 为 floor 到秒、板为 t_str）、confidence、provenance 全部相符（0 error）；different ids 109。
- **`\ev`→claim 全覆盖**：109 个不同 `\ev` id ⊆ claim 表的 139 个不同 evidence id；`ev-only` 空。反向 claim-only 30 个（含脚注/辅助）为允许的辅助来源。10 个脚注中的 26 个 id 全在 claim 表与账本中。
- **112 行 claim 字段**：112 唯一 id；provenance：speaker_stated 79 / board_read 18 / editor_derived 11 / external_standard 3 / speaker_speculation 1；confidence 56/54/2，source_min_confidence 完全相同；derivation_confidence：high 10 / medium 1 / 空 101，且只在 editor_derived 行非空；`t_refs` 与 `evidence_ids` 同序同数、时点逐一相符；112/112 evidence ids 可解析。**0 error。** 新增 13 行（OR069–OR080、BR018）的 evidence/t/confidence 均对得上。
- **新 claim 的原始 ASR 回查（>2 处）**：
  - OR080 / b009（medium）：R1 corrected 232–255 s “p lower shriek only really exists as a well-behaved functor if this morphism is proper”，支持上述 proper 条件；t=00:06:02。
  - OR069 / b018+b027（high）：b018 “the theorem, which I want to at least outline the proof of…”，b027 “a construction… produce the data of a natural isomorphism… a slightly sloppy way to say it”，支持 outline 与自然同构的数据。
  - OR071 / b051、OR070 / b022、OR072 / b074、OR073 / b077、OR074–077 / b078–b082、OR078 / b123（“for all Levis” 量词）、OR079 / b133：逐块与 `_local/asr/p01_v3.jsonl` 的 raw/`transcript_audit.tsv` corrected 对上（列出关键原话：b051 “q_*p^*… quasi-coherent version”、b123 “apply Eis^spec to perfect complexes for all Levis”）。
  - BR018 / B028–B029：与既有 R2 `zoom/z_2130_step1.png`（Step 1: Calculate where O goes；~CT_*(Poinc)）及 B028/B029 的 read_latex 一致；未改板读。
  - 另重看 v2 页面：p14 的修正段、p19–20 的自测/证据说明与 p18 术语表，文字与表均清晰；没有新的公式/量词错误。与 v1 的完整 diff（84 insertions / 154 deletions）除上述修项、标记压缩、删附录/M02改写外，无其他数学内容改写。
- **作者自报核对**：CJK 13,786 ✓；20 页 ✓；`\ev` 117（109 unique）✓；自测 6 ✓；claim 112 行 ✓；provenance/confidence 分布 ✓；ev-only ∅ ✓；hyperref 0（我的私有重编）✓。自报 “L01–L09 全修” 经逐项复核 ✓。未见 v2 自报不实。
- **首轮已通过的复算仍然成立**：形式伴随 Hom 链、GL₂ 旗的 Serre 对偶/求值/一般截面、P¹ 例、GL₂ 谱侧可约、G=T、sections-end、PGL₂ 的 H¹(ω)=k→A¹、G_m 单传递→点为商、RΓ 自同态等式与 η 条件边界未改（仅 L02 与 M02 相关文字按首轮修）。

## 二轮 4. 范围与未决

- 本轮**未回听音频**；原始 ASR 只做文本与 raw 对照。补查的 frame 仍为既有 R2 原帧/放大，不重新评级 R2 confidence。我的页面目视为 **11/20 页**（1,4,6,11,14,15,16,17,18,19,20）；未逐页看完 20 页。
- 未查外部文献，不判讲者身份/机构；本轮只复测 v1→v2，未做 D6（PDF/条目校验/登记由 Lead）。
- **未决**：仅 **R4-N1（低，非阻断）**；建议 D6 前清掉。首轮所有 M/L 项已销；首轮列出的“不要求消除的未核项”（TFDC 全称、a_G 的 Ran 下标、Step1 第二路、j₁/j₂ 精确式、B051、归一化 shift/twist、η 同构性的证明、Barr–Beck 假设、讲者身份）仍按原样保留、不得在 D6 被写成已核。

---

# D6 前排版清理复核（v3）

- 触发：R3 按 R4-N1 做纯排版清理。新 tex sha256 `865abb1561d2a9bfeac03e33a0a7c20635fffbb86be9ec1320a605dfa0d55bfa`（76,060 B）；新 PDF sha256 `13bd547bd50f9bea8d7ffe3f1c42bc080c85482e0dc05c0714c01c156469f1d6`（20 页）；claim 仍 `123329f7681fbaee61ae4a3380b72b00ce9e3e9d90e544e4bffae2d3d5fec2d4`（112 行，未动）。
- **新旧 tex 比对**（上一轮 v2 sha `369a2d70…` 的私有验证副本 vs 新 tex）：唯一宏变更 `\ev` 由 4 参改 5 参并加 `\mbox`：`\newcommand{\ev}[5]{{\color{evgray}\small\mbox{〔#1\,·\,#2〕#5}}}`。117 个 `\ev` 的**前 4 参**（时刻、证据号、confidence、provenance）与顺序与 v2 逐项相同（117/117）；第 5 参只取 `空／。／；／：`。去掉全部 `\ev` 调用与宏定义、归一化空白和标点后，v2 与 v3 正文**完全相同**（normalized equal=True）——无内容、公式、证据变动。
- **源级纯标点行**：19→**0**；`\ev` 仍 117 次（109 个不同号）。渲染抽看新 p6、p8、p11、p14：未再见到孤立句号/分号（p11“小气泡”“粗略的话”处标点已回句末；p14 η 引语后的“。”已与证据号同行）；pypdf 抽这 4 页也无纯标点行。`pdftotext -layout` 仍把 p11/p14 个别标点抽出为独立行，但与同页渲染目视矛盾，属抽取假阳性，不记缺陷。
- **核销**：**R4-N1 已关闭**。claim 表与上一轮哈希相同，112 行 confidence 口径、\ev↔账本/claim 全覆盖结论均不变（v3 只是排版）。**上一轮 PASS（可作精读 v1 候选／B）继续适用于新 tex `865abb…`、PDF `13bd547b…`**；D6（正式 PDF/条目校验/登记）仍由 Lead。
- **未决 R4 项：无。** 本轮只做 D6 前快速确认，未重开大改，未改正文/账本/队列。

- **Lead 重编最终 PDF 复核**：sha256 666dd94e317eb9bdd957aa0d67731f95e1f338d8982f78b49d5bb8e123588225（376,027 B，20 页；tex 仍 865abb15…）。pdftotext -layout 抽取文本与 13bd… review 版逐字相同（各 42,101 字符；text sha256 cbead6dd…），p11/p14 渲染 PNG 哈希也相同；仅重编译时间戳差异。**文本等同，PASS 仍适用；D6 仍由 Lead。**
