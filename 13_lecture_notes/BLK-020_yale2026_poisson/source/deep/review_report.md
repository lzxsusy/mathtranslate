# BLK-020 / YL05 · R4 独立红队审校报告（首轮）

- **审校者**：R4-yl05（私有区 `R4_yl05`）。独立红队，未参加 R1/R2/R3；本轮没有再派子代理。
- **日期**：2026-12-26
- **被审版本**：`notes/BLK-020_精读笔记_v1.tex` / `.pdf`、`source/deep/claim_evidence.tsv`（v1 冻结件）
- **结论**：**REVISE / 退修**。高 **0** · 中 **3** · 低 **7**（共 10 条，均 **OPEN**）。
- **写入边界**：只写本私有区与本报告 `source/deep/review_report.md`；未改稿，未改 R1/R2 账本、notes、README、队列。共享首轮报告只此一份。

> 一句话结论：主定理叙述、证据边界（B042 问号、B019 medium、low 只定位、B046 用 □ 占位、B049 只当要证目标）整体过关，未发现高严重度错误，也未发现把未证结论写成已证。但「推导工作台」W4、W6 各有一处会被认真读者抓住的数学/记号错误（不是排版小疵），时间导航又把 §2.4 的主题放错时段——所以首稿不能算成品，判 **REVISE**。另有一批 claim 元数据、悬空式号、公开层卫生与覆盖小项，见 L01–L07。

---

## 0. 被审件与哈希（独立重算）

| 件 | SHA-256 | 字节 | 复核 |
|---|---:|---:|---|
| `notes/BLK-020_精读笔记_v1.tex` | `883fd4fa0214073dbc265b4ab646710b125ee4af57729291f5ce9e105155e78c` | 105,587 | 与冻结值一致 |
| `notes/BLK-020_精读笔记_v1.pdf` | `501fc964e3dbeb473199711372d3acc250d777891bd37ca143297e7bb2c285be` | 453,452 | 与冻结值一致 |
| `source/deep/claim_evidence.tsv` | `0fa2efe1f107a2b579044a76656ca5246b1e52dd7ce98ec3f8b86db1130e47b0` | 30,408 | 与冻结值一致 |
| `source/deep/round1/BLK-020_精读笔记_draft_round1.tex` | 同上 tex | | 与 v1 逐字节相同 |
| `source/deep/round1/BLK-020_精读笔记_draft_round1.pdf` | 同上 pdf | | 与 v1 逐字节相同 |
| `source/deep/round1/claim_evidence_round1.tsv` | 同上 tsv | | 与 v1 逐字节相同 |

另核对冻结账本哈希：`transcript_audit.tsv` `87a02cb7…e19b`（182,483 B），`board_evidence.jsonl` `defe8406…e7425`（61,821 B），`claim_evidence_README.md` `c084304b…cafb`（3,678 B），`_local/asr/p01_v3.json` `34460fd2…d40b`（79,195 B）。均与 Lead 冻结记录一致。

私有机检产物：`scripts/r4_gate.py` → `r4_gate_result.json`；`scripts/r4_locator_check.py` → `r4_locator_result.json`；另有 `tmp_*.py` 为逐项复核脚本。PDF 目视渲染在 `pages/`。

---

## 1. 统计与自报核对（独立机检，不引用 Lead 结果当真）

### 1.1 R1 / R2 账本

| 项 | 我方独立值 | 与冻结自报 |
|---|---|---|
| R1 块数 / 时间 | 220 块，0.0–8028.21 s | 一致 |
| R1 confidence | high 166 / medium 46 / low 8 | 一致 |
| R1 status | retained 71 / corrected 104 / uncertain 45 | 一致 |
| raw words / corrected≠raw | 12,189 / 132 | 一致 |
| R1 vs 原 raw JSON | 220/220 raw text 相同；220/220 start/end 相同 | 一致；raw JSON SHA 匹配 |
| R2 条数 / 主题 / span | 58 条；12 themes；120.0–8032.0 s | 一致 |
| R2 confidence | high 17 / medium 31 / low 10 | 一致 |
| R2 原帧 | 58/58 路径存在；文件名 PTS 与 `t` 差 <0.001 s | 一致 |
| low 口述块 | b065,b075,b133,b163,b178,b193,b215,b218（8） | 一致 |
| low 板读 | B018,B025,B038,B043,B044,B045,B046,B049,B053,B054（10） | 一致 |

### 1.2 `\ev`（81 次）逐项

| 项 | 我方值 |
|---|---|
| 源码里 `\ev` token | 82 = 81 个调用 + 1 个 `\newcommand{\ev}` 定义；无游离残片 |
| 严格四参解析 / 不同证据号 | 81 / 81（无同一号重复调用） |
| confidence | high 55 / medium 22 / low 4 |
| provenance | board_read 36 / speaker_stated 44 / speaker_speculation 1 |
| 指向的证据种类 | 板书 B### 36、口述 b### 45（与 provenance 逐条相符） |
| id 存在 / t 等于账本 / conf 等于账本 | 81 / 81 / 81，**0 错**（B 用 `t_str`；b 用 `floor(t_start)` 的 HH:MM:SS） |
| provenance 与证据来源相符 | 36 个 B 全是 board_read；45 个 b 全是 speaker_stated/speaker_speculation；**0 错** |
| 被 claim `evidence_ids` 覆盖 | 81/81，0 漏 |

**low 的 4 个 `\ev` 调用**（B043 L509、B045 L528、B046 L547、B053 L577）逐条看过上下文：全部是「板读 only low / 本稿不把它当确定公式」的存疑说明，不是拿 low 支撑定理。B049 low 不是 `\ev`，出现在编号式 (8.2) 中，但同段明写「板读只到 low，本稿把 (8.2) 当作『要证的目标』，不当作已证事实」，并在速查表标「板读 low，口述」。B044/B054 等只在 caveat 里出现。**没有发现把 low 当确定式。** B046 的 `□` 全文明确是占位；B019 全文两处明说 medium 且被挡；B042 的问号在 §1.1、§7.1 与速查表保留。均合格。

### 1.3 claim 表（111 行）

| 项 | 我方值 | 核对 |
|---|---|---|
| 行数 / 编号 | 111 行；YL05-C001–C111 连续、无重复 | ✓ |
| confidence | high 60 / medium 50 / low 1 | 与 README/R3 一致 |
| provenance | speaker_stated 62 / board_read 36 / editor_derived 9 / external_standard 3 / speaker_speculation 1 | 一致 |
| `confidence` = 所引证据最小值 | 111/111；`source_min_confidence` 亦 111/111 等于 confidence | **0 错**（独立按 high>medium>low 重算） |
| evidence_ids 存在 / 格式 | 111 行全部存在；B 用 `YL05-Bnnn`、b 用 `bnnn` | ✓ |
| `t_refs` 与 `evidence_ids` 同数、同序、逐项对应 | 111/111；逐对 time == 账本值 | ✓（比 Lead gate 的「任一条 1 秒内」更严） |
| provenance 与来源种类 | 单一来源行无混类；editor_derived 9 行（C091–C099，derivation_confidence 全 high）；external_standard 3 行（C100–C102）按设计引用讲者/板书出现处，均非 \ev | ✓ |
| 所引 distinct evidence | 199 个：board 50/58，ASR 149/220 | — |
| 未用板书 8 条 | B001,B003,B009,B012,B051,B056,B057,B058 | 属收尾/重复/过程帧；B051 是 01:55:30 的 coev 比较图（正文没有把它写成 claim），其余未入 claim 表也不影响其作为背景 |
| `derivation_confidence` | 仅 editor_derived 9 行非空且全 high — 但 W4/W6 有错（见 M01/M02），*该自评 high 本身过高* | ⚠ |

### 1.4 结构、PDF、展示公式

- 14 个编号 section、63 个 subsection（另有 `\section*` 读前须知），TOC 编号与 claim locator 的节号一致；111 条 claim 的 `§x.y 标题` **都解析到真实的小节**。5 条标题只是把 `\texorpdfstring` 的数学/纯文本二选一写成单行（§5.4 的 `Fun_c≃Γ(ω)`、§6.2 的 `π1`），语义相同，不算错。
- **locator 内容一致性**：逐条把 claim 的 evidence 与所在小节的正文比对，10 条不在该小节字面出现：9 条是「范围引用」（如 `b139--b141`、`b069--b074`、`B014、B020--B023、b057--b060`）被我的字面检查漏掉，**1 条是真不符：C080 写成 §7.5，但 b185 从未在 §7.5 出现（在 §8.3/§8.5/§8.6/§11.6）→ L03**。另外 8 个 `\ev` 的 id 在其出现位置的同一小节没有对应 claim 行（§1.1 的重复引用、§7.2/§7.3/§8.1/§8.4 的 low 骨架）——都是题头复述或 low 汇总行 C111 的覆盖，属允许写法；不是错。
- **PDF**：28 页；PDF 抽文 CJK **15,332**；tex CJK **14,498**（去注释 14,494）；`\zb` 7 个；`longtable` 4 个；`\tag` 24 个。
- **展示公式**：`\[…\]` 块 46 个（开闭各 46，成对），另有 aligned/gathered/array 等内嵌环境，未见 equation 环境；46 比蓝图参考上限 45 多 1，**不构成问题**。
- 编译日志：0 error；0 undefined reference；0 Overfull hbox；25 Underfull hbox（纯排版伸展）。PDF 无 `??`。
- 目视渲染（私有 `pages/`）：第 1 页（标题/读前须知）、第 10 页（4.1–4.3）、第 19 页（8.6、§9 表首页）、第 28 页（14.5–14.6）均正常，无裁切、无溢出、无重叠。第 19 页可见悬空的「(8.4)」，第 28 页可见时间导航表（见 M03、L01）。

### 1.5 公开层卫生

- tex：Windows/Unix 绝对路径 0；`R1/R2/R3/R4` 角色码 0；「审稿/复核/审校/待办/工作日志/自审/销项」0；`lead_1226`/`evidence_freeze`/`round1` 0；没有 claim id 进正文。**1 处 `_local`**：L884「原帧仅在 \texttt{\_local}，不公开」→ L04。
- `claim_evidence.tsv`：无绝对路径、无角色码、无审稿词。
- `source/deep/claim_evidence_README.md`：**L45 出现「若待 R4 后退回而写 v2」**，把角色码和审稿轮次写进了共享交付物 → L04（tex 本身没有，不改这条结论）。
- 长英文引语都很短（最长几句约 40–76 字符），有中文解释；无 R1/R2 报告复抄、无自审段落。未见角色复抄进正文。
- 引语/代码标记中无 `R4` 等残留；`\texttt{B020}` 等短号正确。

### 1.6 Citation 覆盖（比 Lead gate 多做的部分）

- 正文里出现的 `B###`/`b###` 短号 458 次、215 个不同号；**没有不存在的号**。
- 19 个短号在正文出现但不在任何 claim 行的 `evidence_ids`：
  - 4 个只是范围/统计：`B001`、`b001`、`B058`、`b220`；
  - 1 个只在 §14.3 medium 名单：`B056`；
  - 8 个 low 口述块只在 §14.3 low 名单：`b065,b075,b133,b163,b178,b193,b215,b218`（不支撑结论）；
  - **6 个是真正的旁证引用而不入 claim 表**：`b013`(L159)、`b016`(L183)、`b052`(L696)、`b055`(L214)、`b073`(L696)、`b128`(L488) → L05。
- 反方向：claim 里被引、但正文没有字面出现的只有 `b071,b072,b140`，均落在已写的范围写法 `b069--b074` / `b139--b141` 内，正常。

### 1.7 Lead 机检的盲区（我这次补上的）

1. `check_evidence.py` 只验 R1/R2 账本，不读 claim 表、tex、PDF。`lead_claim_gate.py` 只 `glob` 第一份 `notes/*.tex`，不钉哈希 → 无法证明被审的正是冻结 v1；不验 PDF 页数/CJK/展示公式/日志。
2. `\ev` 的 provenance 只查「在允许集合内」，不查「B### 必须是 board_read、b### 必须是 speaker_stated/speculation」→ 我逐条查了，0 错。claim 的单一 provenance 与证据种类是否混类也不查（我查：0 混类；external_standard 3 行按设计引用 B037/b119/b120、b187、B022/b056）。
3. t_refs 只做「与任一 evidence 差 ≤1 s」的 warning，不查同数同序逐项相等 → 我查：111/111 同数同序逐项精确；`\ev` 的 t/conf 逐条精确。
4. 不查 `note_locator` 是否真实存在、claim 是否真在那一节 → 我查出 C080 错位（L03），其余 OK。
5. 不查 low 是否真的只作存疑 → 我逐条看上下文，通过。
6. 不查字面公式号引用 → 我查出悬空 `(8.4)`（L01）。
7. 不查「medium 板读清单」是否完整 → 我查出漏 B011/B015（L02）。
8. 不查时间导航与账本时点是否一致 → 我查出 §2.4 的循环性/紧对象放错时段（M03）。
9. 不查 README 的「按阅读顺序排列」、claim 表的阅读顺序 → 查出 C100–C102 逆序（L03）。
10. 不查编辑者推导的数学对错（只查字段自洽）→ 我复算 W1–W9，查出 W4/W6 两处（M01/M02）；其余 W1/W2/W3/W5/W7/W8/W9 复算通过。
11. 不查公开 README 是否含 R4 角色码、tex 是否含 `_local` → 查出（L04）。
12. 不查正文所有短号引用是否进 claim 表（只查 `\ev` 的 id）→ 查出 6 个旁证（L05）。

---

## 2. 逐章结构 / 深度判断（全文 927 行通读）

| 章 | 判断 |
|---|---|
| 读前须知 | 形式很好：来源、权利、未回听/未核、五类 provenance、短号时点规则、low 只定位，都在正文前交代。`_local` 一处（L04）。 |
| §1 导读 | 一分钟结论与六步主线准确；把「partial progress」「B042 问号」「p 只 mildly large」摆在最前是对的。小疵：「第一段（约前 61 分钟）」与 1:07 的分段不符（M03）。 |
| §2 范畴的迹 | 定义→A-mod/Hochschild 例→coev–action–ev→循环性/函子性/紧对象，层级清楚。W4 的紧性判据写错（M01）；W6 在 §10。 |
| §3 AGKRRV | 两条定理、座右铭、Verdier 对照分得清；明确「引用而非证明」；medium 的 arrows/coev 下标照账本保留。好。 |
| §4 Frobenius 迹定理 | 全稿最强的一章：一条恒等式两个 coev（naive vs 真 emb^R）→ C. Xue 缺口；「据其口述」「medium」都到位。B019、B021 的 medium/high 区分正确。好。 |
| §5 谱侧 | Frobenius 不动点定义、functor of points、QCoh/IndCoh 迹、restricted GLC 前提、almost iso 的边界都到位。好。 |
| §6 混合特征 | Witt 整模型、Lisse 特殊化图、wild 警告、Sp 的有限系数直极限次序讲得清楚。只是一些小段把「要证/引用/标准」混排但已有标明。好。 |
| §7 Sp 主定理 | 全章保问号；「条件式推论」专设 §7.5，反复写「若 (7.1)」。没有把 should be an equivalence 写成已证。好（§8.3 那句「若还有 (⇒) 方向」语意不顺，并入 M02 的顺句建议）。 |
| §8 证明机制 | ULA/Poincaré/伴随判据/对偶的路线与未付账目列得诚实；low 只画骨架并说「不把每个箭头当确定公式」。悬空 (8.4)（L01）；§8.6 与 §8.5 有一定重复。 |
| §9 速查 | 32 行表便于查；但它是全稿最长的一段复述，和 §2–§8 大量同义（L07）。 |
| §10 推导工作台 | 方向和内容是加分项：给了假设、量词、来源，W1/W2/W3/W5/W7/W8/W9 我都能复算通过。**但 W4、W6 两处有实质错误（M01/M02）**，因此「derivation_confidence=high」目前名不副实。 |
| §11 边界/问答 | 把「仍是猜想」「只从上方界重数」「O→ω 一般不同构」「wild 未决」都写清；GL_n 与一般群的区别保留。好。 |
| §12 术语表 | 简洁，能独立查阅；个别 LS 漏 \cG 下标（L06 类）。 |
| §13 自测 | 明示整理者编写，10 题＋要点，未冒充讲者；答案与正文一致（但 W4/W6 的答案/要点间接受 M01/M02 影响）。 |
| §14 证据说明 | 总体是全稿的另一强项：统计、短号回查、low/medium、Verdier vs Fourier 冲突、黑箱一览、时间导航。**但 medium 名单漏两条（L02）、时间导航错位（M03）**，`_local` 一词（L04）。 |

**深度/注水判断**：这不是时间摘要，而是「定义—推导—例子—边界」的数学精读；W1–W9 可复算，B042 的猜测地位、B019 的中等信念、B043–B046/B049 的 low 限定、B046 的 □ 占位全部守住。没有发现为显得深刻而新造定理、无证推广或严格性比较；没有把猜想写成定理。问题是**局部**的：两处编辑补链的错、时间导航的错，以及复述偏多。
**重复**：逐字重复的长句 0 条；但概念级复述多：`should be an equivalence` 10 次、「带问号」11 次、`mildly large` 9 次、`O→ω` 17 次；§1.2/§2.5/§3.3/§5.7/§8.5–8.6 层层小结，§9 速查 326 CJK、§13 自测 478 CJK 再复述。28 页、14,498 CJK 的总量对 2h13m 的课不算膨胀，**不判「注水」硬伤**；只列低项 L07 供 v2 取舍（v2 不要把内容再加长）。
**可读性**：逻辑线能独立读懂；每个符号首次出现基本有解释。个别处「讲者说」「整理者按」虽多但可辨。W4/W6 两处修好前，认真的数学读者会在 §10 卡住，这是判 REVISE 的核心理由。

---

## 3. 发现清单（每条：状态 OPEN；建议修法给 R3/Lead 转 v2）

### 中严重度（3）

#### R4-Y05-M01 · **中** · OPEN — W4 的紧性判据写错：$\Phi_F$ 保余极限/有右伴随不需要 $F$ 紧；紧的是**右伴随**

- **定位**：`notes/BLK-020_精读笔记_v1.tex` L688（§10.4 第一段）与 L298（§4.2 的整理者按括注）；对应 `YL05-C094`（editor_derived，`derivation_confidence=high`）。
- **问题**：原文「考虑函子 $\Phi_F:\Vect\to\mathcal C$，$V\mapsto V\otimes F$。紧性等价于 $\Phi_F$ 保余极限，因而有右伴随。」
  1) $\Phi_F$ 在可展示对称幺半 DG 范畴里**对任何 $F$ 都保余极限**（张量对每个变量保余极限），并不需要 $F$ 紧；
  2) 因而「有右伴随」对任何 $F$ 都成立（伴随函子定理），也不能由紧性「因而」得到；
  3) 紧性真正保证的是**右伴随** $G(H)=\underline{\Hom}_{\mathcal C}(F,H)$ 保（滤过）余极限——这正是 (2.3) 的前提（W3 的假设 L671 与讲者 b069 都明确写了「$G$ 也保余极限」）；W4 没有验证它，却在 L692 直接使用 (2.3)。
- **依据**：标准伴随函子定理 + 紧对象定义；$F$ 紧 $\iff\Hom(F,-)$ 保滤过余极限。对照 W3 L671 与 b069 的原文「I assume the right adjoint commutes with colimits also.」
- **建议修法**：
  - 将 L688 改为：「$\Phi_F\colon\Vect\to\mathcal C$ 总有右伴随 $G(H)=\underline{\Hom}_{\mathcal C}(F,H)$；$F\in\mathcal C^c$ 等价于 $G$ 保余极限（滤过余极限）。于是 (2.3) 的前提满足。」
  - 同步改 L298 括注「$F\in\mathcal C^c$ 等价于函子 $V\mapsto V\otimes F$ **的右伴随**保余极限」。
  - `YL05-C094` 的 `claim_text`/`note` 里「⇔…有右伴随」的写法也要跟着改；修好后再决定 `derivation_confidence=high` 是否保留。
- **为什么不是低**：这是「紧对象为什么给 trace 的一个元素」的**核心理由**；照现文读，读者会认为任意 $F$ 都有右伴随（对），但由紧性才敢用 (2.3)（错），推理链断开。结论对、证明句错，属可复算推导的实质错误。

#### R4-Y05-M02 · **中** · OPEN — W6 伴随判据的证明把 Hom 的范畴下标/映射方向写反（W3 另有 `\eta_G` 未定义）

- **定位**：`notes/…v1.tex` L726 与 L728（§10.6 证明），关联 L567（§8.3「若还有 (⇒) 方向…」语意不顺）、L684（W3 的 `\eta_G`，前文定义的是 `\eta`）。对应 `YL05-C096`（editor_derived，`derivation_confidence=high`）。
- **问题**（设定是 L719 刚写的 $F\colon\mathcal C\to\mathcal D$、$G\colon\mathcal D\to\mathcal C$，$D,D'\in\mathcal D$）：
  - L726 写 $\Hom_{\mathcal D}(GD,GD')\cong\Hom_{\mathcal C}(FGD,D')$，**两边范畴都反了**：$GD\in\mathcal C$、$FGD\in\mathcal D$，正确的伴随式是 $\Hom_{\mathcal C}(GD,GD')\cong\Hom_{\mathcal D}(FGD,D')$。
  - L728「$G$ 给出的映射 $\Hom_{\mathcal D}(GD,GD')\to\Hom_{\mathcal C}(D,D')$」：$G$ 给出的映射是 $\Hom_{\mathcal D}(D,D')\to\Hom_{\mathcal C}(GD,GD')$；不存在文中所写方向的自然映射（$\Hom_{\mathcal D}(GD,GD')\to\Hom_{\mathcal C}(D,D')$ 没有定义）。
  - 同句的「与 $\varepsilon_D$ 复合 $\Hom_{\mathcal C}(D,D')\to\Hom_{\mathcal C}(FGD,D')$」也应为 $\Hom_{\mathcal D}(D,D')\to\Hom_{\mathcal D}(FGD,D')$。
  - 结论 $G$ 全忠实 $\iff\varepsilon\colon FG\to id_{\mathcal D}$ 同构是真的，但按现文逐符号读，证明不是合法的 Yoneda 论证。
  - L684 的「第一步用 $\eta_G\colon id\to GF$」中的 $\eta_G$ 前文未定义（应为 $\eta$）；这是同类的记号未清。L567「若还有 (⇒) 方向的『FG→id 是 iso』，就得到全忠实」句法也有问题（应为 ⇔ / 反向），建议一并改成「由伴随-Yoneda 判据，等价于…」。
- **依据**：三角恒等式：$G$ 在 Hom 上给出的映射 $f\mapsto G(f)$ 在伴随 $\Hom_{\mathcal D}(FGD,D')\cong\Hom_{\mathcal C}(GD,GD')$ 下对应 $f\circ\varepsilon_D$；于是 $G$ 全忠实 $\iff$ 每个 $\varepsilon_D$ 为同构（Yoneda）。b180 的「identity for D」也与此一致。
- **建议修法**（可直接替换 L724–728 的证明骨架）：
  > 对 $D,D'\in\mathcal D$，由 $F\dashv G$ 有 $\Hom_{\mathcal C}(GD,GD')\cong\Hom_{\mathcal D}(FGD,D')$。考虑复合 $\Hom_{\mathcal D}(D,D')\xrightarrow{G}\Hom_{\mathcal C}(GD,GD')\cong\Hom_{\mathcal D}(FGD,D')$；它把 $f$ 送到 $f\circ\varepsilon_D$。故 $G$ 全忠实 $\iff$ 对每个 $D,D'$，「与 $\varepsilon_D$ 复合」$\Hom_{\mathcal D}(D,D')\to\Hom_{\mathcal D}(FGD,D')$ 是双射 $\iff$（Yoneda）每个 $\varepsilon_D\colon FGD\to D$ 为同构。
  - 同时修 `YL05-C096` 的 note/claim_text；`derivation_confidence=high` 待复测后再保留。
- **为什么不是低**：这是 §8.3「为什么这能 work」的形式依据，也是 W6 的整段证明；现文两处 Hom 下标错、一处映射不存在，属「错误证明」而非排版错。

#### R4-Y05-M03 · **中** · OPEN — 时间导航把 §2.4「循环性、紧对象」放进 00:00–00:11，与账本时点不符；「第一段约前 61 分钟」与 1:07 分界也不一致

- **定位**：`notes/…v1.tex` L910（§14.6 时间导航表首行；PDF p28 可目视）与 L93（§1.1）。不改任何数学结论，但这是证据导航的事实错误。
- **问题**：首行「00:00–00:11 开场；DG 范畴、对偶、Hochschild、迹、**循环性、紧对象**」把后两主题放错时间。独立核对账本时点：
  - B007 00:09:30、B008 00:10:30（trace/coev）；
  - 循环性 B024 = **00:40:00**（我亲看原帧 `t004000_000.jpg`，板上正是 $\mathcal C\xrightarrow{T}\mathcal D\xrightarrow{S}\mathcal C\Rightarrow tr_{\mathcal C}(ST)\simeq tr_{\mathcal D}(TS)$）；
  - 紧对象的核心迹元素 B022 = **00:34:00**，口述 b073–b077 = 00:42:36–00:46:02；函子性 B026/B027 = **00:43:00 / 00:44:00**。
  这些实际发生在 Frobenius 迹定理（26:45 起）讲完之后的回过身「sideboard」段（b067 39:23 起、b069 40:30 起）；时间表第二行「00:26–00:46 Frobenius 迹定理…」也没有把它们计入，于是读者按表去 0–11 分钟找循环性/紧对象找不到。另 L93 写「第一段（约前 61 分钟）…第二段（从 1:07 起）」，漏了 1:01–1:07 的问答；第二节实际从 b113 t=3992.34 (66:32) / B034 t=4020 (67:00) 起。6 分钟不是小数。
- **依据**：`board_evidence.jsonl` 的 B022/B024/B026/B027 的 t；R1 b067–b077 的 t_start；B034 t=4020；我亲看的 t004000 帧。
- **建议修法**：
  - 首行改为「00:00–00:11 开场；DG 范畴、对偶、Hochschild、迹（含矩阵比喻；至 §2.3）」；
  - 在时间导航增一行「00:34–00:46（插叙/回到 §2.4）：trace(α) 与紧对象；循环性；函子性；紧对象→紧支撑（§2.4）」；并把「00:26–00:46」行注成「含上述 §2.4 插叙」。
  - L93 改「约前 67 分钟（其中 1:01–1:07 为问答）」或「前 61 分钟技术部分＋约 6 分钟问答」。
  - 顺带核对表内「本稿位置」：§2.4 的时点归 §2.4，不要因为它被编排在 §2 就都塞进 0–11 分钟。

### 低严重度（7）

#### R4-Y05-L01 · **低** · OPEN — 悬空式号「(8.4)」被引用但全文没有这个编号式

- **定位**：L589（§8.6「未完成的证书有…(ii) $\Sp$ 与对偶、Gabber Künneth 的相容（8.4）」；PDF p19 可见）。全文 `\tag` 只有 24 个：2.1–8.2，**没有 8.3/8.4**；括号数字引用里唯一无对应 `\tag` 的就是 8.4。因为写的是文本不是 `\ref`，LaTeX 不会报 undefined。
- **问题**：读者按号找不到那个式子；这一条又是「未完成证书」清单之一，指不到对象会削弱清单的严肃性。
- **依据**：`\tag` 清单与括号数字引用的集合差；`\tag` 列表止于 (8.2)。
- **建议修法**：把「（8.4）」改成文字定位（如「§8.4 的 $(\Sp^R)^\vee=\Sp$ 与 Gabber Künneth 叙述」，或给 §8.4 那个展示另加 `\tag{8.3}`/`{8.4}`）；然后全文搜 `(8.4)`/`（8.4）` 只留真存在的号。

#### R4-Y05-L02 · **低** · OPEN — §14.3 的「medium 板读」清单漏 B011、B015

- **定位**：L888（§14.3）。清单自称「medium 的板读（照账本使用，不升格）」，实际列了 B005–B008、B014、B019、B026/27、B028–B031、B033、B035–B037、B040/41、B042、B047/48、B050、B052、B055/56；**漏 B011、B015**。
- **依据**：R2 `confidence`：B011=medium（座右铭 (3.2)、L240）、B015=medium（evaluation (3.3)、L250）；两者的 claim 行 YL05-C018 / C022 也是 medium；速查表对 B015 标了 med，但 B011 连速查里都没有单列。正文提到了"个别连笔词存疑"，不等于 §14.3 的「全列」成立。
- **建议修法**：在 L888 清单加「\texttt{B011}（座右铭，连笔存疑）、\texttt{B015}（evaluation 的 $C_c^\bullet$ 指数记号不清）」；速查若列 (3.2) 一并标 `(med)`。改后重数一遍 31−4 未用=27 个被引 medium 板读，应悉数覆盖。

#### R4-Y05-L03 · **低** · OPEN — claim 元数据两处与最终结构不符：C080 的 locator 错位；README 的「按阅读顺序」对 C100–C102 不成立

- **定位**：
  - `claim_evidence.tsv` 的 `YL05-C080` 行：`note_locator = §7.5 条件式的推论…`、`evidence_ids = b185`；但 **b185 在 §7.5 从未出现**（§7.5 只有 b153 等）；b185 实际出现在 §8.3 L573、§8.5 L583、§8.6 L589、§11.6 L786；且同一条内容已有 `YL05-C086`（§8.3，含 b185）覆盖。应把 C080 的 locator 改到 §8.3（或并入 C086/删重复行）。
  - `claim_evidence_README.md` L4 说 111 行「按读者稿的阅读顺序排列」；但 C100（§6.2）、C101（§8.4）、C102（§4.2）被追加在 C099（§10.9）之后，C103 起才是 §11——按 locator 有 2 次回退（C100、C102）。README 要么改成「正文阅读顺序 → W1–W9 → 3 条 external_standard 补录 → §11」，要么重排（重排要重编号，成本大，建议只改说明）。
- **依据**：我方 locator 机检（`r4_locator_result.json`）与 claim 顺序比较；C080/C086 两行原文。
- **建议修法**：改 C080 locator；改 README 那句话并注明 C100–C102 是 external_standard 补录。无需动 confidence。

#### R4-Y05-L04 · **低** · OPEN — 公开层卫生：tex 提到私有目录 `_local`；共享 claim README 出现「R4」角色码/审稿轮次

- **定位**：`notes/…v1.tex` L884「原帧仅在 \texttt{\_local}，不公开」；`source/deep/claim_evidence_README.md` L45「若待 R4 后退回而写 v2，此说明随 claim 表更新」。
- **问题**：不是绝对路径，不构成主机路径泄露；但读者版公开提到内部私有目录名、共享交付物出现审校角色码与轮次，和「读者版无角色码/审稿轮次」的收口口径不一致。R3 自检只说「tex」干净是对的；Lead 机检没看 README。
- **依据**：正则扫 tex 的 `_local` 命中 1 行；README 扫 `R4` 命中 1 行。其余 abs path、R1/R2/R3/R4、审稿/待办/自审/工作日志在 tex 中均为 0。
- **建议修法**：tex 改为「原帧不随稿发布（只作内部定位）」；README L45 改为「若经退修重编，此说明与哈希同步更新」。若 README 属内部件也要去掉角色码。

#### R4-Y05-L05 · **低** · OPEN — 6 个旁证口述短号入了正文却不在任何 claim 的 `evidence_ids`

- **定位**：L159 `（b013）`、L183 `（b016）`、L214 `（b055）`、L488 `（b128）`、L696 `（b052）`、`（b073）`。它们各自所在句对应的 claim 行没有收录这些号（全表 `evidence_ids` 的并集里查不到这 6 个）。另 8 个 low 口述块只在 §14.3 名单、不进 claim 表（按「只定位」设计可接受）。
- **依据**：短号与 claim `evidence_ids` 集合差；这 6 条 confidence 分别是 b013 medium、b016 high、b052 high、b055 medium、b073 medium、b128 high。**正式要求「所有 `\ev` 的 id 被 claim 覆盖」是 81/81 通过的**，所以这是覆盖完备性问题，不是 \ev 错。
- **建议修法**：把这 6 个号补进各自所在 claim 的 `evidence_ids`（注意 b013/b055/b073 为 medium，会把原行 confidence 拉到 medium；如不想降，可另立「旁证」行并注明 min）；或删掉这些无 claim 的括注。r128=b128 high 加入 C0xx 只影响证据数不影响 conf。改后重算 `source_min_confidence`。

#### R4-Y05-L06 · **低** · OPEN — 文字/记号小疵：`U LA`、未定义的 `\eta_G`、`LS` 多处漏 `\check G` 下标；§2.4 有一句未标「整理者按」的推广

- **定位**：
  - L786「U LA 归约」→「ULA」（1 处；正则 `U LA` 仅此）。
  - L684「$\eta_G$」→「$\eta$」（前文 W3 刚定义 $\eta:id\to GF$）。
  - 多处 `\LS^{rest}` / `\LS^{arith}` 不写 $\check G$：L405、L409、L425（多处）、L587、L626、L638、L759、L763 等。**没有出现把 LS 写成错误的下标 G 的情形**（无 G/checkG 混号）；只是不统一。可在 §5.1 首次定义处加一句「以下在不会混处略去 $\check G$ 下标」，或一律补 `_{\cG}`。
  - L214 末「由 (2.1) 的复合，迹对直和可加…在 DG 情形它是复形，可以取 Euler 特征。这些形式性质讲者没有逐条展开，但都由定义直接读出。」是整理者补的（未加 `\zb`、未入 claim 表）；「取 Euler 特征」在无有界/有限维假设时只是形式口号。建议加一句 `整理者按` 与适用边界，或删去「Euler 特征」四字。
- **依据**：正则/全文检索；与 (2.1) 定义式的线性性；W7/W4 的边界口径。
- **建议修法**：如上逐条小改；不得因为改 L06 改变 claim conf（未入表）。

#### R4-Y05-L07 · **低** · OPEN（可读性/可压缩，非阻塞）— 复述层叠偏多：§1.2＋§2.5＋§3.3＋§5.7＋§8.5–8.6＋§9 速查＋§13 自测＋§14.6

- **定位/观察**：全文没有逐字重复的长句（0 条）；但概念级重复明显：`should be an equivalence` 10 次、`带问号` 11 次、`mildly large` 9 次、`O\to\omega` 17 次；§9 速查 326 CJK 基本是 §2–§8 的缩写重复；§13 自测 478 CJK 又答一遍；§8.6 与 §8.5、§5.7 与 §5.4、§1.2 与 §1.1 都是同一链的再述。28 页 / 14,498 CJK / 46 个展示块对 2h13m 的课**不算注水**，结构仍是「定义—推导—例子—边界」，不是时间摘要。
- **建议修法**（可选）：v2 不新增内容；可删 §8.6 后半与 §8.5 重复的清单、把 §9 中已在上文完整画出的长公式行压成短指路（保留带 low/med 的两行）、§14.6 的三句限定与 §1.1 三边界合并其一。若 Lead 认为 28 页略长，这是可压的地方；若作为复习材料保留速查/自测也合理，不阻塞通过。

---

## 4. 我亲自回查的原始证据（不是只读 R2 账本）

### 4.1 原帧（`read_image` 直接看 1280×720 的 scan15 原帧；不是 crop 预览）

| 帧文件 | 时点 / 证据 | SHA-256（前 16） | 我看到了什么 | 和稿中是否一致 |
|---|---|---|---|---|
| `…/R2_yl05/frames/scan15/t003030_000.jpg` | 00:30:30 B020 | `18aa5d6d71e4e1c6…` | 板上「Thm: ∃ canon. isomorphism」；$tr_{Shv_{N,nilp}(Bun_G)}(\Phi^*_{Bun_G})\simeq Fun_c(Bun_G(\mathbb F_q))$；其下注「Q̄_ℓ-valued fins w/ finite support on Bun_G(F_q)」；讲者遮右侧 | 与 (4.1) 的写法、右端「$\bar Q_\ell$ 值有限支撑」一致；B020 high 成立 |
| `…/t013145_000.jpg` | 01:31:45 B042 | `62e28e08015e27fe…` | 「Thm 1) Sp: Shv_Nilp(Bun_{G,K}) → Shv_Nilp(Bun_{G,k}) （should be an equivalence?）」问号清楚可见；下方开始写 Thm 2 的板 | 与 §7.1「带问号/只是期待」逐字一致；**不能**读成已证等价 |
| `…/t013245_000.jpg` | 01:32:45 B043 | `d1c143fced1581af…` | 「2) Shv_Nilp(Bun_{G,K})」斜箭头上方花体 $\Gamma^{rest}_{G,K}$（或近似）指向 IndCoh_Nilp(LS^rest_G(X_K))；左侧向下 Sp 到 Shv_Nilp(Bun_{G,k})；底部 → IndCoh_Nilp(LS^rest_G(X_k))，底部标签 $\Gamma^{rest}_{G,k}$；讲者手臂遮左下 | 与 low 骨架一致；没有看到清楚的右列竖箭头，R3 (7.2) 留空是对的；注意原板是「左上—右上」斜箭头，R3 把它拉成方框图只是可读重排，§7.2 已写明是骨架/不逐箭头当确定式 |
| `…/t000930_000.jpg` | 00:09:30 B007 | `2d5855bc2e22a10c…` | 「Given C dualizable and T:C→C … can form tr_C(T)∈Vect. Explicitly: Vect --coev→ C⊗C^∨ → …」；后半被讲者手臂遮住 | 与 §2.3 的 (2.1) 的 coev 段一致；遮挡解释了 B007/B008 只到 medium，稿中没有把它升成 high |
| `…/t014700_000.jpg` | 01:47:00 B046 | `c33c1e8988aae19c…` | 「Idea: 2) Main content is that Sp(Poinc_{?,K})=Poinc_{?,k}. Stan: Poinc_{?,R0} is ULA/R0.」；Poinc 的下标是花体草写，不能可靠转成某标准符号；右边「3) reduces to a ULA assertion…」只露一部分 | 与「账本用 □ 占位、只给 low」一致；稿件用 $\square$ 明确说是占位，没有把 □ 当原文；口述 b170 的 Poincaré sheaf 另有出处 |
| `…/t015630_000.jpg` | 01:56:30 B052 | `2358bacad1986b20…` | 「Idea: Sp commutes w/ **Verdier** duality ⇒ also commutes w/ Miraculous duality」可读；后半被身体遮 | 证实 b186 的 ASR「Fourier duality」是误听，稿中从板书作 Verdier、并披露冲突是对的；medium 的整条置信也合适 |
| `…/t004000_000.jpg` | 00:40:00 B024 | `b6d48d5a4e20145c…` | 板上就是 $e \xrightarrow{T} D \xrightarrow{S} e$，$tr_e(ST)\simeq tr_D(TS)$；字幕也在讲「trace on ts …」 | 证实循环性发生在 00:40，不是 00:00–00:11；支持 M03 的时间导航纠错 |

（帧的完整 SHA-256 见随报告前的工具输出；前 16 位足够定位。所有原帧路径均在 `_local` 私有层，本报告不复抄图像。）

### 4.2 raw ASR / corrected 对应块（直接读 `_local/asr/p01_v3.json` 与 `transcript_audit.tsv`）

- 先独立比对：`p01_v3.json` 220 条、`text` 与账本 `raw` **220/220 相同**，`start/end` 与 `t_start/t_end` **220/220 相同**；raw JSON SHA `34460fd2…d40b` 与冻结一致。不是只信 R1 自检。
- **b060（2177.65–2208.08，confidence medium，status uncertain）**：raw「…using a theorem of Kang-Jue that the cohomology of Stuckas are locally constant… Fontain-Laforgue's excursion operators…」；corrected 只把 Stuckas→shtukas、Fontaine–Lafforgue 拼写/连字符规范化，并保留「Kang-Jue 人名/定理归属不确定」注。稿件 §4.3 只写「据其口述，该定理断言 shtuka 上同调沿曲线局部常值」、带 `\ev{…}{b060}{medium}{speaker_stated}`，姓名 **C. Xue 只从 B023 高置信板书来**；C036 confidence=medium。**一致**，没有把 medium uncertain 说成高置信。
- **b057–b059（2069.42–2175.5，high）**：raw/corrected 读到「…if you ignored this…right adjoint…the statement would be kind of obvious」「…delta shriek of the constant sheaf…Frobenius graph…by base change…compactly supported cohomology of the F_q points」「…another name for compactly supported functions…that wasn't the co-evaluation…the gap between this naive calculation…and the true one is handled…」。稿件 §4.3 的 naive vs 真 coev、得紧支撑函数、差由 C. Xue 补，**一致**。
- **b148（5401.52–5463.09，high）**：「…this should be an equivalence.」/「maps as a quotient into the version in characteristic p」；对应 B042 的「should be an equivalence?」。稿件 §7.1 说「口述同样说 this should be an equivalence」，同时保留问号——**一致**（口述不该被引成已证；稿中不是）。
- **b186（6957.87–6993.97，high，retained）**：raw/corrected 仍作「commutes with a Fourier duality…miraculous duality…this weird and explicit functor…is just specialization」；同段板面（我亲看 t015630）写 **Verdier**。稿件以板书纠为 Verdier，并在 §14.4 披露；**处理正确**。
- **b053/b054（trace(α) 与 connective part）**：raw 读到「…truncation to degrees less than or equal to 0, the connective part…or a map from E into the trace」；稿件 §4.3「只在把复形截断到 ≤0 的 connective part 或说成映射 e→tr_C(T) 之后才被当作一个点」**一致**。
- **b124（4452.77–，medium uncertain）**：raw/corrected 有关 $\mathbb F_p$ 系数下 $p$-torsion、Jacobian、rank $2g$ 的句子残缺；稿件 §6.3 明说 medium/转写残缺，「只取方向性警告」，未把具体数字当定论——**一致**。
- **b172/b170（高）**：「…main content is that this specialization sends the Poincaré sheaf …」「…Poincaré sheaf over R_0 … ULA over the ring R_0…ULA … locally constant in some form」；稿件 §8.1 的 ULA 说法、b170 的 Poincaré 名称**一致**。

**未做**：没有回听音频（沿用账本的口述证据边界：口述只据「仅文本校读，未回听」的转写）；没有逐一亲看 58 张原帧（挑了上述 7 张关键帧）；C. Xue 定理、Fontaine–Lafforgue excursion operators 的外部文献条件未另查（讲者也只说是引用）；B019 的 $X(\mathbb F_q)=X^{\Phi_X}$ 遮挡行未亲看原帧，按账本 medium 处理是稳妥的。

---

## 5. 未决 / 不列问题

1. **讲者身份**：仍待核；本报告未查人，也未据任何来源把讲者写成实名（稿件「讲者身份待核」正确）。
2. **b060 的「Kang-Jue」** 归属仍是 R1 标 uncertain 的读法；稿件采用板书 C. Xue、并写「据其口述」，没有把它当确证。是否要在 v2 加脚注说明 raw 中的 Kang-Jue 读法？非必须，不另列 finding。
3. **B043 的完整箭头标签**：原帧手臂遮挡，low 只足够支撑「骨架/方向」；v2 不应为了好看补全未读到的标签。稿件已留白右列竖箭头，正确。
4. **B046 的 $\square$**：原帧根本无法可靠转写口述的 Poincaré sheaf 记号；稿件保留 □ 并明确说不是原文，正确。若 v2 想用 $\mathrm{Poinc}$ 也必须保留「不可辨/占位」说明——现在这样最稳。
5. **B052 的 $(\Sp^R)^\vee=\Sp$ 一行**：B053 只有 low；稿件已说「只作方向提示，不写成精确公式」。本报告不把它当作可引公式。
6. **W5 的「足够好的叠」**：我只核了有限集小例与形式；一般叠的六函子/基变换假设仍是讲者层面的 black box，不视为本稿错误。若 v2 要更严谨，可把「足够好」换成「光滑、拟紧拟分离、可对偶的导出叠（以原文条件为准）」——非必须。
7. **时间导航**、**(8.4)**、medium 清单两处、C080、README 顺序、README 的 R4、`_local`、6 个旁证：都是本报告的低/中项，需 R3 v2 修后由同一 R4 复测销项（本报告全部 OPEN，不自行销）。

---

## 6. 最必须改的 6 条（给 Lead 的优先级）

1. **R4-Y05-M01（中）** — W4 L688/L298：紧性 ⇔ 右伴随保余极限，不是 $\Phi_F$ 保余极限/有右伴随。
2. **R4-Y05-M02（中）** — W6 L726/L728：Hom 下标与映射方向改正；顺带修 L684 `\eta_G` 与 L567 的措辞。
3. **R4-Y05-M03（中）** — §14.6 L910 与 §1.1 L93：时间导航把循环性/紧对象挪到 00:34–00:46（插叙），首段改约 67 分钟；亲看的 t004000 与账本 B022/B024/B026/B027 为证。
4. **R4-Y05-L01（低）** — L589 悬空「(8.4)」补 tag 或改文字定位。
5. **R4-Y05-L02（低）** — §14.3 medium 板读清单补 B011、B015。
6. **R4-Y05-L03（低）** — C080 的 `note_locator §7.5` 改 §8.3；README「按阅读顺序」修正 C100–C102 的补录例外。

其余低项（L04 公开层 `_local`/R4、L05 6 个旁证入 claim、L06 小疵、L07 可压缩）可在 v2 一并处理；L07 是非阻塞建议。

---

# 第二轮复测（对 v2；2026-12-26）

- **审校者**：R4-yl05（同一 R4 原人；未参加 R1/R2/R3，第二轮没有再派子代理）。
- **范围**：只对 v1 → v2 的改动逐项复测销项；未改稿、未改账本/notes/README/队列。上文首轮报告原文一字未改（仅在本文件尾部追加本节）。
- **最终结论**：**PASS（精读 v1 候选／质量等级 B；D6 由 Lead）**。首轮 **高 0 / 中 3 / 低 7** 中，**中 3 全部 CLOSED、低 7 全部 CLOSED**；v2 复核发现 **高 0 / 中 0 / 低残余 1（OPEN，非阻塞）**，即下文的 `R4-Y05-L03-R`（首轮 L03 的残余）。无高、无中。

## R2-0. v2 冻结件与差值（独立重算）

| 件 | SHA-256 | 字节 | 与 Lead 新哈希 |
|---|---:|---:|---|
| `notes/BLK-020_精读笔记_v1.tex`（同路径覆盖为 v2 内容） | `fac04a4a9bb6e25b0953d10c2272fd0e4de280eb125b9c6d20655a736a1e2fa0` | 102,302 | 一致 |
| `notes/BLK-020_精读笔记_v1.pdf`（27 页） | `14121a9d1ddbdee5089e69288cf66a38ee8e4abc43528937e7dee3ed20c10169` | 447,224 | 一致 |
| `source/deep/claim_evidence.tsv` | `a8879caa3597002e032a22e8c74a123113a67f2dfa02a248a2ef23d420c14a34` | 30,890 | 一致 |
| `source/deep/claim_evidence_README.md` | `b5d91a988e2fbe34bbfe034c2841b2acc28f403ed921a3d1b74bdc326c33c90c` | 4,484 | 已更新 |

`round1/` 原样未动：v1 tex `883fd4fa…`、pdf `501fc964…`、claim `0fa2efe1…`、README `c084304b…`、首轮 report `d2acce67…`（均与上一轮所记相同）。我首轮写入的私有 `review_report_round1.md` 亦仍为 `d2acce67…`。**共享 `source/deep/review_report.md` 在本次追加之前仍是 `d2acce67…`**（验证未被改写）。

**差值规模**：tex 927→919 行，CJK 14,498→**13,957**（−541）；PDF 28→**27** 页、PDF 抽文 CJK 15,332→**14,759**；`\ev` 调用 **81→81**、不同号 **81→81**，且我逐条比对 v1/v2 的 `(id,t,conf,prov)` **四元组集合完全相同**（没有用删证据换篇幅）；`\tag` 24→24；展示公式 `\[…\]` 46→**48**（新增 W4 的 `G(H)=…` 与 W6 的复合式），成对 48/48；`\zb` 7→7。claim 111 行逐列 diff：**只动了 3 行**——C080（locator/note）、C094（claim_text/note）、C096（claim_text/note）；其余 108 行与 v1 逐字节相同。R1/R2 账本完全未动（哈希、统计同前一节）。

**v2 独立机检**（脚本 `scripts/r4_gate_v2.py` → `r4_gate_result_v2.json`；`r4_locator_check_v2.py` → `r4_locator_result_v2.json`；diff 在 `diff_v1_v2_tex.txt`）：

- `\ev` 81 次 / 81 distinct；high 55 / medium 22 / low 4；provenance board_read 36 / speaker_stated 44 / speaker_speculation 1；id 存在、t、conf、provenance 与来源种类、claim 覆盖 **全部 0 错**；low 4 个仍是 B043/B045/B046/B053（行号 499/518/537/567），上下文仍是存疑说明。
- claim 111 行：confidence high 60 / medium 50 / low 1；provenance 计数不变；`confidence = min(证据)` 与 `source_min_confidence` **111/111 0 错**；`t_refs` 与 `evidence_ids` 同数同序逐项精确；无未知证据；derivation_confidence 仍仅 9 个 editor_derived（全 high）。
- PDF **27 页**；PDF CJK **14,759**；tex CJK **13,957**；展示式 48 块（24 个 `\tag`）；log **0 error / 0 undefined reference / 0 Overfull**，24 个 Underfull（纯排版伸展）；PDF 无 `??`。
- 公开层卫生：tex 绝对路径 0、角色码 `R1–R4` 0、审稿词 0、`_local` **0**；claim 表 abs/role 0；README 的 `R4` **0**。`should be an equivalence` 10→**7**、`带问号` 11→**8**、`mildly large` 仍 9、`O\to\omega` 17→16。
- `\ev` 集合与 v1 完全一致（见上）；正文短号覆盖：不再有 b013/b016/b055/b128/b052/b073；剩「提到但未入 claim」的只有范围/统计号（B001,b001,B058,b220）、§14.3 名单号（B056）和 8 个 low 口述名单（b065,b075,b133,b163,b178,b193,b215,b218）——均非论证引用。claim 里提及而正文只以范围写出的仍为 b071,b072,b140（无新问题）。
- 题目/文件名：公开件仍名 `…_v1.tex/.pdf`、内页仍印 v1；README 第一段已明写「公开文件名仍是 v1；本版为 v2 内容」。这是同路径覆盖的既定做法，不算错。

**我本轮看的 v2 渲染页**（`pdftoppm` 90 dpi 私有 `pages_v2/`，`read_image`）：**第 21 页**（§10.3 尾＋W4 重写＋W5）、**第 22 页**（W6 证明重写＋W7–W9）、**第 27 页**（§14.2–14.6，含 medium 名单补条目与时间导航新表）。排版正常：W4 的 `G(H)=Hom_C(F,H)` 行与 W6 的 `Hom_C(GD,GD′)≅Hom_D(FGD,D′)`、`Hom_D(D,D′)→^G Hom_C(GD,GD′)≅Hom_D(FGD,D′)` 都清楚渲染，无裁切/溢出。首轮亲看的 7 张原帧哈希复核不变；原帧证据沿用首轮亲查结果（B020/B042/B043/B007/B046/B052/B024）。

## R2-1. 逐项复测表（首轮 10 条）

| 编号 | 首轮严重度 | 复测后状态 | v2 定位 / 核验 |
|---|---|---|---|
| R4-Y05-M01 | 中 | **CLOSED** | W4 L672–676、L680–684；§4.2 整理者按 L286；C094 已重写 |
| R4-Y05-M02 | 中 | **CLOSED** | W6 L712–721；L668 `\eta`；§8.3 L557–561；C096 已重写 |
| R4-Y05-M03 | 中 | **CLOSED** | L93「约前67分钟，其中1:01–1:07为问答」；L901 首行、L904 新增 00:34–00:46 插叙行 |
| R4-Y05-L01 | 低 | **CLOSED** | 原 L588–589 段整段已删；全文 `(8.4)`/`（8.4）` 均 0 次；`\tag` 仍止于 (8.2)，无悬空式号引用 |
| R4-Y05-L02 | 低 | **CLOSED** | L881 medium 清单已补 `B011`（座右铭）、`B015`（evaluation）；速查新增 (3.2) 行标 B011 (med) |
| R4-Y05-L03 | 低 | **CLOSED（主项）＋残余** | C080 locator 已改 §8.3、note 已注明；README 已改「不是全局按阅读顺序」并明列 C100–C102 补录；**但见 R4-Y05-L03-R** |
| R4-Y05-L04 | 低 | **CLOSED** | tex L877 改为「原帧不随稿发布，只作内部定位」，`_local` 0；README 不再含 R4 |
| R4-Y05-L05 | 低 | **CLOSED** | b013/b016/b055/b128/b052/b073 在 tex 中计数 0；短号覆盖只剩范围/名单项（见 R2-0） |
| R4-Y05-L06 | 低 | **CLOSED** | `U LA`→`ULA`（0 次旧写法）；`\eta_G`→`\eta`（0 次）；L331 新增「下文在不致混淆处省略 \cG 下标」；Euler 句已删（全稿仅存原 §8.2「Euler characteristic 类论证」一处，属旧文） |
| R4-Y05-L07 | 低 | **CLOSED** | CJK 13,957、27 页、should 7、带问号 8；删 §2.5/§3.3 两个小结、删部分重复句/重复表行，但无内容断链 |

### M01 复算（是否真的改对）

v2 L672–676 现文：「$\Phi_F\colon\Vect\to\mathcal C$，$V\mapsto V\otimes F$。它对**任何** $F\in\mathcal C$ 都保余极限，因而有右伴随 $G(H)=\underline{\Hom}_{\mathcal C}(F,H)$。紧性 $F\in\mathcal C^c$ 的真正用处，是保证这个右伴随 $G$ 保（滤过）余极限（这就是紧对象的定义；在稳定可展示范畴里 $G$ 也保有限余极限，故满足 (2.3) 所假设的『保余极限』）。于是 (2.3) 可用。」

我的独立复算：$\Phi_F$ 由张量保余极限而保余极限，可展示范畴有右伴随 $G$；$F$ 紧 $\iff$ $\Hom(F,-)$（即 $G$）保滤过余极限；在稳定范畴中右伴随自动保有限余极限，有限+滤过生成全部余极限，故满足 (2.3)。**改正的是原来说错的对象（右伴随而不是 $\Phi_F$）**，且 W4 后半段（α 给 $\Phi_F\Rightarrow T\circ\Phi_F$；取源 Vect、端 id_Vect，目标 C、端 T，左伴随 $\Phi_F$、右伴随 G）逐项正确。L286 的 `\zb` 同步改为「对任何F都有右伴随 G(H)=…；F∈C^c 真正保证 G 保（滤过）余极限」；C094 claim_text/note 同步、不再声称「紧性 ⇔ 有右伴随」。**结论：M01 CLOSED，无残余。**

### M02 复算（是否真的改对）

v2 L712–721 现文：对 $D,D'\in\mathcal D$，由 $F\dashv G$ 有
\[
\Hom_{\mathcal C}(GD,GD')\cong\Hom_{\mathcal D}(FGD,D').
\]
复合
\[
\Hom_{\mathcal D}(D,D')\xrightarrow{G}\Hom_{\mathcal C}(GD,GD')\cong\Hom_{\mathcal D}(FGD,D')
\]
把 $f$ 送到 $f\circ\varepsilon_D$。因此 $G$ 全忠实 $\iff$ 对每个 $D,D'$ 该复合（等价于 $\Hom_{\mathcal D}(D,D')\to\Hom_{\mathcal D}(FGD,D')$，$f\mapsto f\circ\varepsilon_D$）是双射 $\iff$（Yoneda）每个 $\varepsilon_D\colon FGD\to D$ 为同构。

我的独立复算：$F\colon C\to D$、$G\colon D\to C$、$D,D'\in D$，$GD\in C$、$FGD\in D$，故现在的 Hom 下标是**对的**；$G$ 给出的映射方向是 $\Hom_D(D,D')\to\Hom_C(GD,GD')$，经伴随到 $\Hom_D(FGD,D')$；三角恒等式表明其像为 $f\mapsto f\circ\varepsilon_D$，即 $\Hom_D(D,D')\xrightarrow{-\circ\varepsilon_D}\Hom_D(FGD,D')$；由 Yoneda 等价于 $\varepsilon_D$ 同构。**改正后是完整合法的证明。** 同时 L668 的 `\eta_G` 已改 `\eta`；§8.3 L557–561 已把「若还有 (⇒) 方向」句改为「由伴随--Yoneda 判据（W6），G 全忠实 ⇔ F 是商函子 ⇔ counit 是同构」，并与 L561 的 W6 指向相连；C096 claim_text/note 改为正确的 Hom_C/Hom_D 与复合。**结论：M02 CLOSED，无残余。**

### M03 复算（时间导航）

v2 L901：「00:00–00:11 开场；DG 范畴、对偶、Hochschild、迹（含矩阵比喻；至 §2.3）」——删掉了循环性/紧对象；新增 L904 行「00:34–00:46 插叙（回到 §2.4）：trace(α)、紧对象、循环性、函子性；紧对象→紧支撑 → §2.4」。这与首轮亲看的 `t004000_000.jpg`（B024=00:40:00 的循环性公式）与账本 B022=00:34:00、B026=00:43、B027=00:44、b073–b077=00:42:36–00:46:02 一致；L93 改为「第一段（约前 67 分钟，其中 1:01–1:07 为问答）」，与 b113 的 66:32 / B034 的 67:00 一致。新增插叙行与「00:26–00:46」行在 34–46 分钟有意重叠，但表内已明写「插叙」，读者不会被指错（若求更齐，可把 00:26–00:46 拆为 00:26–00:34 与 00:34–00:46，**这只是可选美化，不是 OPEN 项**）。**结论：M03 CLOSED。**

### 低项复核补记

- **L01**：v1 L588–589 的整段（含「(8.4)」证书清单）已删除；全文检索 `(8.4)`/`（8.4）` 为 0；`\tag` 集合仍为 2.1–8.2（24 个），括号数字引用与 tag 集合差为空。**CLOSED**。
- **L02**：L881 清单新增 `B011`（座右铭，连笔存疑）与 `B015`（evaluation 的 $C_c^\bullet$ 指数记号不清）；v2 速查新增「座右铭 (3.2)… B011 (med)」行（B015 旧已标 med）。逐项看：v2 中被引的 27 个 medium 板读现已全部列出。**CLOSED**。
- **L04**：L877 改为「原帧不随稿发布，只作内部定位」；tex 中 `_local` 0。/README 中 `R4` 0；全文无绝对路径、无审稿词。**CLOSED**。
- **L05**：6 个旁证括注均删（tex 计数各为 0，无残括号；句读通顺）。删后这些 claim 的 evidence/置信/编号未动（claim diff 只 3 行，与 6 号无关）；「\ev 81/81 覆盖」不变。**CLOSED**。
- **L06**：`U LA` 0、`eta_G` 0；新增 L331「为简洁，下文在不致混淆处把 … 的 \cG 下标省略」明确了解释（原处无 G/checkG 混号，我复查仍无）；L214/Euler 的整理者推广句已删（现全稿唯一 Euler 是 §8.2 对「Euler characteristic 类论证」的原引述）。**CLOSED**。
- **L07**：删了 §2.5、§3.3 两个小结、§8.6 后半段的重复证书清单、§14.6 的重复「三句限定」、速查 5 行、部分重复括注；CJK −541、页 −1、should−3、带问号−3。逐字重复长句 0。内容未失连：L93 仍保留边界，B042 问号仍出现在 §1.1/§7.1/(7.1)式/速查/自测等 5 处（B042 短号 5 次），无引用断链（log undefined 0）。**CLOSED**（非阻塞项）。

## R2-2. 残余 low（1 条，OPEN，非阻塞）

### R4-Y05-L03-R · **低** · OPEN — 把 C080 移到 §8.3 后与 C081 §8.1 形成 1 处行序回退，而新 README 仍称 C001–C090 按阅读顺序

- **定位**：`source/deep/claim_evidence.tsv` 第 80–81 行：C079 §7.4 → **C080 §8.3** → **C081 §8.1**；`source/deep/claim_evidence_README.md` 新写的行序说明「C001–C090 按正文 §1–§8 的阅读顺序；C091–C099 …；C100–C102 …」。
- **依据**：`r4_locator_result_v2.json` 的 `out_of_order` 3 条：C081(§8.1) 在 C080(§8.3) 之后（新增）；C100(§6.2) 在 C099(§10.9) 之后、C102(§4.2) 在 C101(§8.4) 之后（这两条 README 已如实说明为 external_standard 补录）。C080 的 locator 本身已改对（b185 实际在 §8.3/8.5/8.6/11.6，不在 §7.5），这一项不再是问题；问题是**只改 locator 没调行序/说明**。
- **修法（二选一，一行改动即可）**：
  1. 把 README 的「C001–C090 按正文 §1–§8 的阅读顺序」改为「除 C080 已改到实际证据所在的 §8.3（故排在 §8.1 的 C081 前）外，C001–C090 大致按正文顺序」；或
  2. 把 C080 行挪到 C086（同 §8.3）之后，保持 ID 不变、同步更新 README。
- **影响**：纯 claim 表元数据/导航，不影响任何数学陈述、置信、t_refs 或 \ev 覆盖；**不阻塞 PASS**。

（另记不算 finding 的观察：时间导航两行 34–46 有意重叠；claim 表的 C080/C094/C096 `note` 留了「v1 有误→v2 已改」的修订说明，属审计元数据、可接受；公开文件名/内页仍 v1，README 已声明 v2 内容。）

## R2-3. 最终 verdict 与计数

- 首轮：高 0 / 中 3 / 低 7（10 条）。
- v2 复测：**中 3 全部 CLOSED；低 7 全部 CLOSED**（L03 主项 CLOSED、另计残余 1 条）。
- **残余（新计）：高 0 / 中 0 / 低 1（R4-Y05-L03-R，OPEN，非阻塞）**。
- **最终：PASS（精读 v1 候选，质量等级 B；D6 由 Lead）**。据 Lead 的规则「高/中清零且实质修完」，v2 达到：M01/M02 的数学改正我独立复算通过，M03 时间导航对过原帧与账本，其余低项实质修完；余下只是一处 claim 行序/README 说明。无高、无中；不为通过而隐瞒残余。

（本轮 R4 追加写入：`source/deep/review_report.md` 与私有 `_local/deep/work/roles/R4_yl05/review_report_round1.md` 同文；私有另有 `review_report_round2_append.md`、`r4_gate_result_v2.json`、`r4_locator_result_v2.json`、`diff_v1_v2_tex.txt`、`pages_v2/`。）

---

# D6 重编最终哈希确认（2026-12-26）

- **审校者**：R4-yl05。**性质**：轻量确认，不重审全文、不重开 finding。D6 阶段 Lead 用 `latex_look` 对最终 tex 重编并实看（xelatex 2 passes，27 页，0 error，同 tex）；本节的职责是确认 **PASS 适用于重编后的最终 PDF 哈希**。
- **最终 PDF（重编后）**：`notes/BLK-020_精读笔记_v1.pdf`
  - SHA-256 **`6b83510c54b31c90bd0964abedc2684451db62c3847e223f9dfcd6228316f33c`**
  - 447,224 B（与重编前 447,224 B 相同；前一 v2 PDF 哈希 `14121a9d…` 已被本次 D6 重编取代）
  - `pdfinfo`：**27 页**，A4 (595.28×841.89 pts)
  - `pdftotext -layout -enc UTF-8`：**14,759 CJK**、66,127 抽文字符、1,513 行、27 个换页、无 `??`
  - 与第二轮 v2 机检值（27 页 / CJK 14,759 / 66,127 字符 / 1,513 行 / 24 Underfull）逐项一致 → 差异只是重编造成的字节变化，无内容变化。
- **同 tex、claim、README 哈希未变**（独立重算）：
  - tex `fac04a4a9bb6e25b0953d10c2272fd0e4de280eb125b9c6d20655a736a1e2fa0`，102,302 B
  - claim `a8879caa3597002e032a22e8c74a123113a67f2dfa02a248a2ef23d420c14a34`，30,890 B
  - claim README `b5d91a988e2fbe34bbfe034c2841b2acc28f403ed921a3d1b74bdc326c33c90c`，4,484 B
- **重编日志**（`notes/BLK-020_精读笔记_v1.log`，23:49:18 刷新）：0 error、0 undefined references、0 Overfull hbox、**24 Underfull hbox**；有 `Output written on …`。与第二轮 v2 的日志统计一致。
- **确认结论**：**第二轮 PASS（精读 v1 候选／B；D6 由 Lead）同样适用于 D6 重编后的最终 PDF 哈希 `6b83510c…`**。高 0 / 中 0；唯一残余仍为 **R4-Y05-L03-R（低，OPEN，非阻断）**，未新增 finding。除此之外，第二轮报告（中 3 CLOSED、低 7 CLOSED）的所有结论不变。
