# BLK-020 / YL05 · 精读 v1 团队与闸门记录

> 内部审校附录，不是读者版。全部为仓库相对路径；原媒体/原帧只在 `_local/`。本班 2026-12-26 22:30（Asia/Shanghai）起，D6 落盘于当夜。

## 0. 本班范围与额度（Lead）

- 班前现场读取 `13_lecture_notes/queue/视频语料队列.tsv`：**无 `进行中`**；最小排队 seq=68 YL05（134 名义分钟），次 seq=69 YL06（132）。68+69=266≤360；再加 seq70 BS01(104)=370>360，按规程「下一行会超 360 分留到下晚」不装入。**本班投入额度 2 单元 / 266 名义分钟**；实际开工 2 项（YL05、YL06），不宣称四篇。
- 本条目：BLK-020，`13_lecture_notes/BLK-020_yale2026_poisson`；队列 YL05 seq68；Bilibili `BV1CpQPByE9d` p=5，cid 37448517570；上传者分 P 标题「几何朗兰兹：非阿贝尔泊松求和与范畴化」（非官方题名）；讲者/机构待核，未写实名。
- 共享树有他班大量存量改动：本班只写本班两条目、列级 README/`视频语料排队_2026-11.md` 的本班行、以及队列 TSV 本班两行；未 `add -A`、未 reset/stash、未替人提交。共享文件的提交用基于 HEAD 仅叠加本班改动的 blob 入 index，他人未提交的改动未混入本班提交（见当班总报/提交输出）。

## 1. 开工核源（Lead 探针，R1/R2 独立再证）

- `tools/fetch.py` 公开匿名 DASH（无登录/无 cookie）下载：video.m4s 696.1 MB、audio.m4s 131.9 MB。`_local/media/playurl_summary.json`：video 1280×720 avc1.640033 bandwidth 693307，audio 30280 131358，timelength_ms 8032146。
- Lead 探针 `_local/media/lead_probe_av.json`：容器 8032.133 s = 02:13:52.133；h264 1280×720、30 fps、time_base 1/16000；全量解码 **240,964 帧**；首帧 PTS 0.0、末帧 PTS 8032.100；audio 8032.146054 s（aac 44100 2ch、345915 帧）。约 693 kbps 低码率（PyAV stream 元数据 bit_rate 985099 与文件平均口径不同），**不称高清**。R2 独立 probe 一致（`_local/deep/work/roles/R2_yl05/R2_av_probe.json`）。
- Lead 抽 28 张探针帧 `_local/frames/probe_lead/` 与 contact_01/02.png 目检：实体绿板手写、无投屏；多块板/摇镜；底部烧录中英双语字幕、左上水印；讲者频繁遮挡。
- ASR（`tools/asr.py`）：faster-whisper large-v3，自动语言，无讲者/术语提示，VAD，beam5，1800 s×5 chunks → `_local/asr/p01_v3.json/.jsonl/.srt`。自动检测 5/5 en，概率 0.998047/0.999023/0.989258/0.999512/0.943359（机器检测，非听觉复核）。220 块、0.0–8028.21 s、12189 words。raw 未改（SHA `34460fd2a608eac2468b90ed0f07920270c64e64890f412781e2a149a1aad40b`）。
- 私有区（条目内）：`_local/deep/work/roles/R1_yl05`、`R2_yl05`、`R3_yl05`、`R4_yl05`、`lead/`；Lead 总控另在 `13_lecture_notes/_local/deep/work/lead_1226/`。各角色只写自己区；共享 `source/deep/` 只写各自最终账本；**无递归删共享/他人文件**。

## 2. 真实派工与交付（subagent）

真实 subagent 标识：`r1-yl05`、`r2-yl05`、`r3-yl05`、`r4-yl05`（R4 未参加 R1–R3）；并发峰值 4，≤8。每个只做本角色任务，无假派工。

### R1 文字校读/听读 — `r1-yl05`
- 输入：`_local/asr/p01_v3.json`、detection、Lead 源信息（仅路径与任务，无术语提示）。
- 输出 `source/deep/transcript_audit.tsv`：**220 行**，9 列：block_id b001–b220、t_start/t_end、raw、corrected、confidence、basis、status、notes。s 覆盖 0.0–8028.21 s；corrected 104 / retained 71 / uncertain 45；confidence high 166 / medium 46 / low 8；corrected≠raw 132。220/220 raw 与 JSON 逐字一致、时标逐字符一致；每行 basis 含「仅文本校读，未回听」。
- **仅文本校读、未回听**；无真实听觉回路；未看画面、未改 raw。私有：`R1_report.md`（通读主题段、校订类别、疑点）、`R1_selfcheck.txt`、`named_corrections.tsv`（50 条）。
- 警告：1 处 raw 继承 chunk 边界重叠 b100→b101 0.99 s（3600 s 接缝），原时标保留，下游不得重复计词；>8 s gap 7 处（9.38/24.22/13.51/11.81/17.15/8.32/8.26 s）不补。RAW SHA-256 `87a02cb7b9c93283846c3559c05eae5bcde40a3b75da8121d5597a1da7ebe19b`。
- 代表校订（raw⇒corrected）：sheaths⇒sheaves；atoll shoes⇒étale sheaves；lowly compact house door space⇒locally compact Hausdorff space；bungee⇒Bun_G；Hackey-Agin chief⇒Hecke eigensheaf；Stuckas⇒shtukas；width vectors⇒Witt vectors；vague group⇒Weil group；Zostava⇒Zastava；Kuneth⇒Künneth；UOA⇒ULA；operas⇒opers。

### R2 板书/画面核读 — `r2-yl05`
- 输入：原视频 `_local/media/video.m4s`、Lead 探针；ASR 仅定位，不据以补公式。R2 独立 PyAV probe 一致（240,964 packets，末帧 seek 最大 PTS 8032.100 s）。
- 输出 `source/deep/board_evidence.jsonl`：**58 行** YL05-B001–B058，覆盖 120.0–8032.0 s、**12 主题**，每主题 ≥3 条；**high 17 / medium 31 / low 10**；每行有 evidence_id,t,t_str,kind,frame_local_or_page,read_latex,confidence,used_for,note（另有 theme_id/reading_crops 等）。全 58 条文件名/actual PTS/账本 t 一致（R2 独立 PyAV seek+decode 逐条；Lead check_evidence 0 error）。
- 抽帧：全片 15 s 扫描 537 帧（`frames/scan15/`，`tHHMMSS_mmm.jpg`；原 1280×720）→34 张联系表导航；多段密抽/裁剪（crops ~451，仅辅助读，`reading_crops` 指向原帧）；原帧只在 `_local`。`R2_report.md`、`R2_selfcheck.txt`（58/58 PASS）。
- **流程事记（已修）**：(a) 初版帧名 `tHHMMSS.mmm` / 一次迁移产生 `tt` 前缀，被 Lead gate 拒 → R2 原人统一为 `tHHMMSS_mmm.jpg` 并改路径；t 数值未动。(b) R2 曾读到正在分段落盘的 ASR 中间态（100 块）并在报告误写「只有 100 段、3600 s 后无 ASR」→ Lead 指出后，R2 重读最终 220 块，撤回该说法并更新主题定位/报告。
- 重要读法：B002 k=F̄_p；B007 trace coev–(T⊗id)–ev；B009–B014 AGKRRV 张量积与 canonical self-duality，coev=emb^R(Δ_!e)；B020/B021 Frobenius 迹定理；B024 trace 循环性；B028/B030–B032 restricted/arithmetic LocSys 与 Fun_c≃Γ(ω)；B035–B039 Witt 整模型/Sp；**B042 原板带问号「should be an equivalence?」**；B046 P 的下标不清，账本用 □ 占位仅 low。
- 重要勘误：最终 ASR 约 6957.9–7036.8 s 把板上的 Verdier 误听成 Fourier；t=6990/7050 原帧是 **Verdier duality**，正文以板书为准。
- LOW（只作定位/显式存疑，不支撑定理）：B018, B025, B038, B043, B044, B045, B046, B049, B053, B054。medium 保留 rest/arith 上标、检查 G 的勾、K/k、□ 等限定。账本 SHA-256 `defe8406297d1ddc8f031cf5cde03d40cf5633bec1209d329828cad3258e7425`。

## 3. 证据冻结 → 蓝图快检 → 成稿 → R4 → v2

- **冻结**：Lead `check_evidence.py YL05 --write` → R1 errors 0 / R2 errors 0，RESULT PASS（仅 raw overlap warning）；`evidence_gate_YL05.json`、`evidence_freeze_YL05.md`（`13_lecture_notes/_local/deep/work/lead_1226/`）。之后才让 R3 动笔。
- **蓝图快检**：R3 私有 `blueprint_v1.md`（七主题章：范畴迹→AGKRRV→Frobenius 迹→谱侧/迹公式→混合特征 Sp→Sp 主定理/推论→证明机制；E1–E8）与 `sample_v1.md`（Frobenius 迹定理，正文 CJK 728→后续 836；Lead 机检 20→22 个 \ev 0 错）。Lead `blueprint_review_YL05.md`：同意扩写附条件（B042 问号不写成已证；low 只定位；纯板读不冒 speaker；editor 补链标按；\ev 与 claim 机械规则；防注水）。R3 据此写全文。
- **v1 成稿（已归档 round1）**：tex `883fd4fa…`、PDF 28 页 `501fc964…`、claim 111 行 `0fa2efe1…`；`source/deep/round1/` 存 `BLK-020_精读笔记_draft_round1.tex/.pdf`、`claim_evidence_round1.tsv`、`round1_hashes.json`。
- **R4 独立红队首轮**：**REVISE/退修，高0／中3／低7，全 OPEN**（报告 SHA `d2acce67…`，并存 `round1/review_report_round1.md`）。
  - M01 §10.4 W4 紧性判据错：Φ_F 对任意 F 都保余极限有右伴随；紧性真正保证的是右伴随 Hom_C(F,−) 保（滤过）余极限，才能用 (2.3)；C094 derivation 重评。
  - M02 §10.6 W6 Yoneda 证明 Hom 下标/方向写反，应 Hom_C(GD,GD′)≅Hom_D(FGD,D′)，f↦f∘ε_D；η_G 未定义 / 「(⇒) 方向」措辞一并改；C096 重评。
  - M03 时间导航错：循环性/紧对象不在 00:00–00:11，B024=00:40:00、B022=00:34:00、B026/B027=00:43/00:44、b073–b077=00:42:36–00:46:02；「第一段约前61分钟」漏 1:01–1:07 问答，实际到 1:07（b113 66:32 / B034 67:00）。
  - L01 悬空 (8.4)；L02 medium 清单漏 B011/B015；L03 claim locator/README 顺序；L04 tex `_local`+README R4 码；L05 6 个旁证口述号不入 claim（b013/b016/b055/b128/b052/b073）；L06 U LA/η_G/LS 下标/未标整理者按；L07 复述偏多。
  - R4 亲看原帧 7 张（B020/B042/B043/B007/B046/B052/B024）并直读 raw ASR 220 块（没回听）。
- **R3 v2 修订**：按清单逐项实质修（不是只改字）：W4 重写为右伴随保余极限，W6 正确 Yoneda 箭头，时间导航改「前 67 分钟（其中 1:01–1:07 问答）」并把 §2.4 挪到 00:34–00:46 插叙；删 (8.4) 段、补 medium 清单、修正 locator、清 `_local`/R4 读码、删 6 个未 claim 的旁注（b013/b016/b055/b128/b052/b073）；修 ULA/η/LS 下标、删 Euler 推广句；删 §2.5/§3.3/§8.6 重复段，CJK 14498→13957，页 28→27，should 10→7，带问号 11→8。
- **R4 第二轮复测**：**PASS（精读 v1 候选／B；D6 由 Lead）**；高 0／中 0；首轮中3 全 CLOSED、低7 全 CLOSED；残余 1 条非阻断低项 **R4-Y05-L03-R**（claim README 行序 / C080 locator 回退一句说明，纯元数据）。报告 SHA `a930f22c…`。R4 独立复算 W4/W6 证明、核对 v2 哈希与 \ev/claim 不变（81/81；111 行；confidence=min 111/111）。
- **v2 最终公开**：tex `fac04a4a9bb6e25b0953d10c2272fd0e4de280eb125b9c6d20655a736a1e2fa0`（102,302 B，CJK 13,957）；PDF 27 页（447,224 B）；claim 111 行（SHA `a8879caa3597002e032a22e8c74a123113a67f2dfa02a248a2ef23d420c14a34`）；claim README `b5d91a98…`。\ev 81 次/81 个不同证据号（board 36 / stated 44 / speculation 1；high55/medium22/low4，4 low 全在显式存疑句）；claim provenance board_read36/speaker_stated62/speaker_speculation1/editor_derived9/external_standard3；claim conf high60/medium50/low1；derivation_confidence editor 9 high；展示式 48 块（24 编号）。
- **D6 重编哈希确认**：Lead `latex_look` 以 xelatex 重编最终 tex（2 passes，27 页，0 error，同 tex）→ PDF 内容不变但哈希改为 **`6b83510c54b31c90bd0964abedc2684451db62c3847e223f9dfcd6228316f33c`**；原 R4 独立确认 PASS 适用重编后 hash、无新 finding，并追加到共享 `review_report.md`（最终 SHA `8c068df6ff77a1046706d1aba76d9d5faf3e8f8aab8e3136ffe0bd9ff0c0ad56`，55,583 B）。Lead 实看 p1、p21（W4）、p22（W6），页面/公式/编号清楚无裁切，0 页差。

## 4. 事故、纠偏与边界

- **无破坏性事故**：无角色递归删共享/他人目录、未覆盖别人文件；无绝对路径进公开 tex（D6 扫描 PASS）。**已在冻结前纠正的流程偏差**：R2 初版帧名/`tt` 路径被 gate 拒并改名修复；R2 报告误读 ASR 中间态（100 块）后重读最终 220 块并撤回；本条目无 R2 账本科学勘误。
- **R3 v1 的硬错由 R4 独立抓到**（W4 紧性方向、W6 Yoneda Hom 方向、时间导航）→ v2 修 → 原 R4 复算 PASS；说明首稿不计成品、退修复测有效。R4 首轮 10 条全 OPEN，未提前记完成；v2 后高/中清零。low 残余 1 条（L03-R）非阻断、如实留档。
- **低置信/不确定如实**：R1 45 块 uncertain、11 块 low 可信度；R2 10 条 low 只定位；B042 原板带问号只作期待；B046 的 □ 占位不还原；B018/B025/B054 等极淡/遮挡不引公式；B019 medium 被遮的 X(F_q)=X^Φ 照实保留；口述部分仅文本校读、未回听（非听觉复核）。
- **证据边界**：本讲不是 GLC 的证明，只是 partial progress；p「mildly large」无定量；Sp 主定理不是已证定理；AGKRRV、C. Xue、Fontaine–Lafforgue、BLV、Grothendieck 特殊化、Gabber Künneth、Saito 等只按引用/黑箱。讲者待核。
- **Lead D6**：`python tools/check_deep.py` 最终写出 `source/deep/d6_check.txt`/`verification.txt`（结果见该文件）；`mathlocal.cmd lint` exit 0；README/metadata/队列 note 写 `加工版本=精读v1；质量等级=B；独立复核=通过`。最终 git 提交/push 自证见当班总报。
