# BLK-021 / YL06 · 精读 v1 团队与闸门记录

> 内部审校附录，不是读者版。全部为仓库相对路径；原媒体/原帧只在 `_local/`。本班 2026-12-26 22:30（Asia/Shanghai）起，D6 落盘于当夜。

## 0. 本班范围与额度（Lead）

- 班前现场读取 `13_lecture_notes/queue/视频语料队列.tsv`：**无 `进行中`**；最小排队 seq=68 YL05（134 名义分钟），次 seq=69 YL06（132）。68+69=266≤360；再加 seq70 BS01(104)=370>360，按规程留到下晚。**本班投入额度 2 单元 / 266 名义分钟**；实际开工 2 项（YL05、YL06），不宣称四篇。
- 本条目：BLK-021，`13_lecture_notes/BLK-021_yale2026_poschar`；队列 YL06 seq69；Bilibili `BV1CpQPByE9d` p=6，cid 37448777771；上传者分 P 标题「几何朗兰兹：正特征、算术几何与应用」（非官方题名）；讲者/机构待核，未写实名。
- 共享树有他班大量存量改动：本班只写本班两条目、列级 README/`视频语料排队_2026-11.md` 的本班行、以及队列 TSV 本班两行；未 `add -A`、未 reset/stash、未替人提交。共享文件的提交用基于 HEAD 仅叠加本班改动的 blob 入 index，他人未提交的改动未混入本班提交（见当班总报/提交输出）。

## 1. 开工核源（Lead 探针，R1/R2 独立再证）

- `tools/fetch.py` 公开匿名 DASH（无登录/无 cookie）下载：video.m4s 414.8 MB、audio.m4s 129.8 MB。`_local/media/playurl_summary.json`：video 1280×720 avc1.640033 bandwidth 420566，audio 30280 131638，timelength_ms 7889273。
- Lead 探针 `_local/media/lead_probe_av.json`：容器 7889.266 s = 02:11:29.266；h264 1280×720、30 fps、time_base 1/16000；全量解码 **236,678 帧**；首帧 PTS 0.0、末帧 PTS 7889.233；audio 7889.273379 s（aac 44100 2ch、339762 帧）。约 421 kbps 极低码率（PyAV stream 元数据 bit_rate 801467 与文件平均口径不同），字缘更软，**不称高清**。R2 独立 probe 一致（`_local/deep/work/roles/R2_yl06/R2_av_probe.json`）。
- Lead 抽 27 张探针帧 `_local/frames/probe_lead/` 与 contact_01/02.png 目检：实体绿板手写、无投屏；多块板/摇镜/广角；底部烧录中英双语字幕、左上水印；讲者频繁遮挡；末段可见阶梯教室观众。
- ASR（`tools/asr.py`）：faster-whisper large-v3，自动语言，无讲者/术语提示，VAD，beam5，1800 s×5 chunks → `_local/asr/p01_v3.json/.jsonl/.srt`。自动检测 5/5 en，概率 0.999512/0.999512/0.998047/0.977051/0.999512（机器检测，非听觉复核）。220 块、0.0–7882.93 s、12360 words。raw 未改（SHA `2dd4672dc7e87330a27dadb9b16609c036dd48548fe8f3e51267d9a2d8e09a3f`）。
- 私有区（条目内）：`_local/deep/work/roles/R1_yl06`、`R2_yl06`、`R3_yl06`、`R4_yl06`、`lead/`；Lead 总控在 `13_lecture_notes/_local/deep/work/lead_1226/`。各角色只写自己区；共享 `source/deep/` 只写各自最终账本；**无递归删共享/他人文件**。

## 2. 真实派工与交付（subagent）

真实 subagent 标识：`r1-yl06`、`r2-yl06`、`r3-yl06`、`r4-yl06`（R4 未参加 R1–R3）；并发峰值 4，≤8。每个只做本角色任务，无假派工。

### R1 文字校读/听读 — `r1-yl06`
- 输入：`_local/asr/p01_v3.json`、detection、Lead 源信息（仅路径与任务，无术语提示）。
- 输出 `source/deep/transcript_audit.tsv`：**220 行**，9 列：block_id b001–b220、t_start/t_end、raw、corrected、confidence、basis、status、notes。覆盖 0.0–7882.93 s；corrected 138 / retained 59 / uncertain 23；confidence high 132 / medium 68 / low 20；corrected≠raw 152。220/220 raw 与时标逐字符一致；每行 basis 含「仅文本校读，未回听」。
- **仅文本校读、未回听**；无真实听觉回路；未看画面、未改 raw。私有：`R1_report.md`、`R1_selfcheck.txt`、`named_corrections.tsv`（44 条）。RAW SHA-256 `8225ec49d899d19fc25e7fa2be7f331e1ac7c228d0231fdd171a9027e6d83bb1`。
- 警告：3 处 raw 继承 chunk 边界重叠 b048→b049 1.0 s、b099→b100 0.99 s、b149→b150 1.0 s（1800/3600/5400 s 接缝），原时标保留，下游不重复计词；3 处 >8 s gap（3971.41–3997.62 26.21 s；6328.4–6345.3 16.9 s；7430.77–7441.07 10.3 s）不补；尾部 7882.93–7889.261 s（6.331 s）无 raw 文本。
- 代表校订（raw⇒corrected）：locuses/luxus⇒LocSys；INCO-NILP/int code nope⇒IndCoh_Nilp；bungee⇒Bun_G；DRAM⇒de Rham；leaves sheaves⇒lisse sheaves；vague group⇒Weil group；tape twist⇒Tate twist；Jacobson-Marz/Marzov⇒Jacobson–Morozov；end-co⇒IndCoh；right of joint⇒right adjoint；Deligne's/Dilettan's⇒Deligne's；Tanakhian⇒Tannakian；Vincent Lafforgue（试校 uncertain）；Hecke-Agen⇒Hecke eigen；Whitaker⇒Whittaker；Benz V⇒Ben-Zvi；Lustig-Spaltenstein⇒Lusztig–Spaltenstein。

### R2 板书/画面核读 — `r2-yl06`
- 输入：原视频 `_local/media/video.m4s`、Lead 探针；ASR 仅定位，不据以补公式。R2 独立 PyAV probe 一致（container 7889.266 s；236375 packets；末帧 PTS 7889.233）。
- 输出 `source/deep/board_evidence.jsonl`：初版 41 条 → Lead 冻结 → **原 R2 有限补核（4110–4230、7000–7220 密抽帧）后 48 条**（YL06-B001–B048；旧号不重排，B042–B048 追加）；覆盖 60.0–7889.233 s、**12 主题**；**high 15 / medium 26 / low 7**；read_latex 非空 46（B040/B041 留空=无新板）。全 48 条文件名/actual PTS/账本 t 一致（R2 自检 48/48；Lead gate 0 error）。
- 抽帧：全片 15 s 扫描 526 帧（`frames/scan15/tHHMMSS_mmm.jpg`，原 1280×720）→33 张联系表；`frames/key` 关键帧 + 149 张补核密抽；crops 只辅助读，`reading_crops` 指原帧；原帧只在 `_local`。`R2_report.md`（含 §10 补核）、`R2_selfcheck.txt`。
- **流程事记（已修）**：(a) 初稿帧名 `tHHMMSS.mmm` 被 D6 解析当 total-seconds 报错；R2 全量改名为 `tHHMMSS_mmm.jpg` 并同步 manifest/ledger 路径；同时纠正 B001/B002 两个初稿 t=100/215→60/135（与 pts 一致），t 值未乱。(b) 初版 41 条冻结后，Lead 请原 R2 有限补核 → 48 条并重 gate；旧 B029/B030 标 `superseded_by=YL06-B043`、B032→YL06-B035。
- 补核新增：**B042@4150 high**（eigenfunction→半单 σ^Arth、σ^arth）、**B043@4182 high `Then σ^{Arth} is irreducible (does not factor through a parabolic subgp.)`**、B044@4305 medium reduced ring lemma、B045@4350 medium 反例 e[x,y]/(xy,y²)⊃e·y、B046@7100/B047@7180 medium Preygel、B048@7220 medium Heisenberg 大图开笔。仍读不清：B046/B047 的 IndCoh(0×_A0)…连接符/项、flow 4440–4700 无干净公式帧（口述+图示，未写 read_latex，没把 ASR 写成板书）；B044 的 e 是系数域（不是幂等元）。
- 账本 SHA-256 `8195bc8412fbbe4653f90dbe9fc8d6bcfd1d7d7ad6610b75fa61bc64964ba593`（48 行版；初版 41 行 `f397b571…` 已被取代）。low 只作时间锚/存疑；medium 保留上标 arith/rest、≤e、G_e、□、Vect^♡ 等限定。

## 3. 证据冻结 → 蓝图快检 → 成稿 → R4 → v2

- **冻结**：Lead `check_evidence.py YL06 --write` → R1 errors 0 / R2 errors 0，RESULT PASS（初版 41 行 23:06；补核 48 行 23:12 重跑仍 PASS；仅 3 overlap warnings）；`evidence_gate_YL06.json`、`evidence_freeze_YL06.md`（含补核段）。之后才让 R3 动笔；补核后已通知 R3-yl06 使用 48 行最终账本。
- **蓝图快检**：R3 私有 `blueprint_v1.md`（八章：谱侧目标/迹形式→Thm1→幂零滤过→SL2 小例→Arthur SL2/Thm2→fake forms→G_e-gerbe 构造→边界；E1–E6）与 `sample_v1.md`（Theorem1 的自由秩 1 子模；正文 CJK 804；12 个 \ev 0 错）。Lead `blueprint_review_YL06.md`：同意扩写附条件（补核前 4110–4230、7000–7220 不清处不得用 ASR 造 board_read；low只锚点；E1 的 A-线性列为假设；\ev/claim 规则；防注水）。补核到位后 R3 按 48 行账本写作。
- **v1 成稿（已归档 round1）**：tex `8dff593e…`（91,278 B）、PDF 24 页 `023aac1a…`、claim 105 行 `334e3e8b…`、README `5cacfa84…`；`source/deep/round1/` 存 `BLK-021_精读笔记_draft_round1.tex/.pdf`、`claim_evidence_round1.tsv`、`round1_hashes.json`。
- **R4 独立红队首轮**：**REVISE/退修，高0／中2／低9，全 OPEN**（报告 SHA `ea93229a…`，并存 `round1/review_report_round1.md`）。
  - M01 B044 的 e 是**系数域**，不是幂等元：§8.3 L443–445 误注「e 是一个幂等元」，连带 §12.4、§11、C097。亲看 B044 t4305 原帧+b115：M is isomorphic to E，A≅A0×E as algebras；E4 证明本身数学正确（令 ε=m/χ(m)），把板读 e 恢复为域、幂等元改名 ε。
  - M02 E1 的「j 是 A-线性」不是 Theorem 1(2)(3) 的推论：§4.2 L197 当事实、§12.1 又列假设、C091 说「不引入新的几何假设」；B007 原帧只有 (2) j 单射、(3) j(1)=v_Poin，b019–b024 无 j 的 A-线性。须显式列为整理者补的相容性假设或降 derivation_confidence。
  - 低 L01「约25分钟问答」实8.1分钟；L02 坏式号(6.1)；L03 stray Φ/(1)；L04 tex `_local`+claim R4 字；L05 9 个正向引用未入 claim（YL06-B001、b004、b050、b051、b063、b098、b099、b139、b140）；L06 名字只由 medium/uncertain b205 给出；L07 E6 provenance 自相矛盾、§1.3 写 E1–E5；L08 工作台重复；L09 B007 左上 joint-work 署名未收。
  - R4 亲看原帧 B043/B042/B044/B045/B007 并读对应 raw/corrected ASR，「未回听音频」。
- **R3 v2 修订**：M01 全部改 e=系数域、幂等元记 ε，§8.3/§12.4/§11/§14/C097/C098/b115 同步；M02 显式「相容性假设（整理者补，非 Thm1内容）」并 C090/C091 derivation high→medium；L01 改约8分钟；L02 改 \eqref{eq:sl2-seq}；L03 改 φ；L04 清 `_local`、claim notes 中性化、README 无角色码；L05 新增 C106–C115（9 直引+b205）覆盖；L06 两姓名只挂 b205 medium；L07 C101 改 speaker_stated(b038;b039)，E1–E6；L08 §2 5条→1段、§12 1125→455 汉字，合计−957 汉字；L09 仅在 §15 已知限制披露 B007 有未入账 joint-work 署名。CJK 13124→12644，24→23 页，no v3。
- **R4 第二轮复测**：**PASS（精读 v1 候选／B；D6 由 Lead）**；高 0／中 0；首轮低 L01–L08 CLOSED、**L09 残余 OPEN 低（不阻断）**：§15(vii) 只披露「有 joint-work 署名、未入账、不当作证据」，未写原帧可读的 `Everything today: joint w/ Gaitsgory & V. Lafforgue.`；建议等 R2 账本补录或小补丁，不值得再退修。另 3 条低非阻断小观察：C091/C092/C093/C096 的 note_locator 仍用 v1 旧标题名（数值节号对）；README 对 derivation 分布口径含 external 的说明；§6.3 一句未重述 E1 前提（他处已有）。未开 v3。报告 SHA `b64045be…`（随后 D6 已追加确认，见下）。
- **v2 最终公开**：tex `ee6ca1fe091d8b03dcd26d0cacf1304161da55d62ca3964ca79c1c9abcf581bf`（87,271 B，CJK 12,644）；PDF 23 页（409,649 B）；claim 115 行（SHA `0e6214e3df5202dada5e3f3274db9eb422462a75e6d508d94f3293dba0433b1c`）；claim README `e9e8ce77…`。\ev 86 次/86 个不同证据号（board 34 / stated 52；high57/medium29/low0）；claim provenance board35/speaker65/editor11/external4；claim conf high69/medium46/low0；derivation_confidence high10/medium5；展示块 38（36 equation+2 \[\]）。
- **D6 重编哈希确认**：Lead `latex_look` 以 xelatex 重编最终 tex（2 passes，23 页，0 error，同 tex）→ PDF 内容不变但 hash 改为 **`393a40e65378d74bfd406b4a1d42e017a11e5ad7497b176a64f79a0c5415d0ab`**（pdftotext 文本与重编前逐字节相同）；原 R4 独立确认 PASS 适用重编后 hash、无新 finding，并追加到共享 `review_report.md`（最终 SHA `bc4e301ae2b541d7df018fe61cc2e403fe01c472f246930fb7408a916cef6345`，55,078 B）。Lead 实看 p1、p7（E1 相容性假设）、p12（B044 域/幂等元修复），页面/公式/编号清楚无裁切。

## 4. 事故、纠偏与边界

- **无破坏性事故**：无角色递归删共享/他人目录、未覆盖别人文件；无绝对路径进公开 tex（D6 扫描 PASS）。**已在冻结前纠正的流程偏差**：R2 初稿帧名 `tHHMMSS.mmm` 与 D6 解析不兼容 → 全量改下划线式、同步 manifest/ledger；B001/B002 初稿 t=100/215 误按 total-seconds → 按实际 pts 改 60/135；初版 41 行冻结后补核到 48 行，旧号标 superseded；R1 3 处 overlap 原时标保留 warning。R3-yl06 私有未另写 R3_report_v1.md（R4 提及；自检脚本 validate_r3.py、stats_v1/v2.json 与回执均在，不影响证据与评审）。
- **R4 首轮抓到的硬错/归属错**：B044 把系数域 e 当幂等元；E1 把 A-线性当 Thm1 推论；均由原 R4 独立回原帧抓出 → R3 v2 实质修 → 原 R4 逐项复测 CLOSED。还有低项 9 条，8 销 1 留（L09 非阻断）。首稿未计成品，高/中未清零前未给 PASS。
- **低置信/不确定如实**：R1 uncertain 23、low20；R2 low7 只作时间锚；B042/B043 high 仅指字读清楚，不表示数学已证；B044-48 medium 有连笔/连接符未确认处，不猜补；B014 下半 Fil_e=QCoh 等存疑只导航；B012/B013 T*[-1] 后半不清；B019/B020 L_e 性质 high 但构造仅 outline；flow 只口述；B007 joint-work 署名未入账只披露。
- **证据边界**：本讲不是自足证明稿；Theorem1 的「集中0次、约化」用 Deligne 权理论+Laurent Lafforgue 定理（b084 medium）；Theorem2 的 L_e 构造 outline；不可约性 flow 口述为主；E1 的 j 为 A-线性和 E5 的 flow 都是整理者条件化表述，不是讲者已证定理。讲者待核。
- **Lead D6**：`python tools/check_deep.py` 最终写出 `source/deep/d6_check.txt`/`verification.txt`（结果见该文件）；`mathlocal.cmd lint` exit 0；README/metadata/队列 note 写 `加工版本=精读v1；质量等级=B；独立复核=通过`。最终 git 提交/push 自证见当班总报。
