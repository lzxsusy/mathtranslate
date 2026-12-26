# BLK-021 · YL06 · 正特征几何 Langlands 的谱侧：幂零滤过、Arthur 参数与 $G_e$-gerbe

> **加工版本=精读v1；质量等级=B；独立复核=通过。** 这是一份据公开转载黑板课录像整理的 B 级中文精读笔记，不是逐字稿、不是讲者审定讲义；口述仅文本校读、**未回听**，板书只在原帧可读处取用。引用前请按时间与证据号回原片。

## 元数据卡

| 字段 | 值 |
|---|---|
| id / 队列 | **BLK-021**；主线队列 **YL06**（seq=69，原状态 排队→已完成） |
| 题名 | 精读笔记题名《正特征几何 Langlands 的谱侧：幂零滤过、Arthur 参数与 $G_e$-gerbe》（整理者据内容拟）；上传者分 P 标题「几何朗兰兹：正特征、算术几何与应用」（非官方题名） |
| 讲者/机构 | **待核，不写实名**。页面未署名，raw ASR 无自我确认；不从其他讲次或论文作者回填 |
| 场合 | Bilibili 公开转载课程；上传者标为系列第 6/6 讲；授课日/机构未由源页确认 |
| 日期 | 上传 2026-04-10（上传日，非授课日）；精读定稿 2026-12-26 |
| 来源 | [Bilibili BV1CpQPByE9d p=6](https://www.bilibili.com/video/BV1CpQPByE9d?p=6)，cid `37448777771` |
| 时长 | 名义 132 min；PyAV 实测容器 **7889.266 s = 02:11:29.266**，末帧 PTS 7889.233 s；音频 7889.273 s；整讲计 1 个单元 |
| 形态/像素 | **实体绿板手写、无投屏**；原生 1280×720、30 fps、H.264、约 421 kbps（极低码率，字缘更软，**不称高清**）；底部烧录中英双语字幕、左上水印、讲者频繁遮挡、部分远景广角 |
| 讲义规模 | 无 deck；R1 220 块；R2 **48 条**（12 主题，含 4110–4230、7000–7220 补核）；精读 PDF **23 页**，tex CJK **12,644**（PDF 抽文 CJK 13,323）；行间展示 38 块（36 equation＋2 `\[\]`） |
| 语言 | 音轨 faster-whisper large-v3 自动检测 5/5 en（最低 0.977051；机器检测、非听觉复核）；笔记中文 |
| 工具链 | 公开匿名 DASH（`tools/fetch.py`）/ PyAV 抽帧 / faster-whisper large-v3（无术语或讲者提示，VAD，beam5，1800s×5）/ XeLaTeX ctexart / `latex_look` |
| 质量等级 | **B（可用待校，不是 A）**：未回听；板书抽样核读；多处 medium/low；不宣称 30 处逐符号回帧验证或讲者审定 |
| 权利 | 原录像/画面/字幕版权归作者或权利人；公开转载不等于开放许可。只发布自撰中文、极短引语、自产账本/脚本，不转载媒体/音频/原帧/字幕文件。原帧只在条目 `_local/`（gitignore） |
| 复核 | R4 独立红队：首轮 **REVISE**（高0／中2／低9）→ R3 修订 v2 → 原 R4 复测 **PASS**（高0／中0；L09 低残余非阻断）→ Lead D6 |

## 交付物

- **公开精读笔记（主读本）**：[BLK-021_精读笔记_v1.pdf](notes/BLK-021_精读笔记_v1.pdf)（23 页，SHA-256 `393a40e65378d74bfd406b4a1d42e017a11e5ad7497b176a64f79a0c5415d0ab`）；源 [BLK-021_精读笔记_v1.tex](notes/BLK-021_精读笔记_v1.tex)（SHA-256 `ee6ca1fe091d8b03dcd26d0cacf1304161da55d62ca3964ca79c1c9abcf581bf`）。正文 15 节（八主题章＋导读/速查/工作台/术语/自测/证据）；`\ev` 86 次／86 个不同证据号。
- **R1 文字校读账本**：[transcript_audit.tsv](source/deep/transcript_audit.tsv)，220 块，0.0–7882.93 s，12360 raw words；corrected 138／retained 59／uncertain 23；confidence high 132／medium 68／low 20；152 块 corrected≠raw。仅文本校读、未回听；raw 未改；3 处 raw 继承 chunk 边界重叠与 3 处 >8 s gap 原样保留。
- **R2 原帧板书账本**：[board_evidence.jsonl](source/deep/board_evidence.jsonl)，**48 条**（YL06-B001–B048；B042–B048 为 4110–4230、7000–7220 补核），覆盖 60.0–7889.233 s、12 主题；high 15／medium 26／low 7。B029/B030 标 `superseded_by=YL06-B043`，B032→YL06-B035；原低号不作结论。
- **核心 claim 账本**：[claim_evidence.tsv](source/deep/claim_evidence.tsv)，**115 行**；字段口径见 [claim_evidence_README.md](source/deep/claim_evidence_README.md)。provenance：speaker_stated 65／board_read 35／editor_derived 11／external_standard 4；confidence high 69／medium 46／low 0；逐行 `confidence = min(所引证据 confidence)`。
- **独立审校报告**：[review_report.md](source/deep/review_report.md)（首轮 REVISE 与第二轮 PASS 同文；首轮冻结于 [round1/](source/deep/round1/)）。结论：高0／中2／低9 → v2 后中 2 全销、低 L01–L08 销、L09 低残余非阻断；D6 重编哈希已由原 R4 确认。
- **团队与闸门**：[team_log.md](source/deep/team_log.md)；[metadata.json](source/deep/metadata.json)；[d6_check.txt](source/deep/d6_check.txt)；[verification.txt](source/deep/verification.txt)；[round1/](source/deep/round1/) 退修首稿（tex/PDF/claim）与首轮审校报告/哈希。
- **工具**：`tools/paths.py`、`fetch.py`、`grab.py`、`asr.py`、`check_deep.py`；Lead 用 `_local/deep/work/lead_1226/check_evidence.py`、`lead_claim_gate.py`（只读校验，未入公开树）。

## 内容概览（B 级，详见正文与 claim 表）

本讲接着上一讲的谱侧等价 $\Fun(\Bun_G(\mathbb F_q))\simeq\Gamma(L^{\mathrm{arith}}_{G^\vee},\omega)$，要把右端「做得更显式」。

**Theorem 1**：$\Gamma(L^{\mathrm{arith}}_{G^\vee},\mathcal O)=\Exc_{G^\vee}$ 集中在余同调次数 $0$ 且为约化交换代数；$\Gamma(\mathcal O)\to\Gamma(\omega)$ 单射；在 Langlands 等价下 $1$ 对应 Poincaré 函数。**整理者明确列为假设**（E1 的相容性假设，讲者未陈述未证明）：若 $j$ 还是 $A=\Gamma(\mathcal O)$-线性的，则 $j(a)=a\cdot v_{\mathrm{Poin}}$，得 $A\simeq A\cdot v_{\mathrm{Poin}}$ 为自由秩 1 的 $A$-模——**不是**说 $\Gamma(\omega)$ 本身自由。

**幂零滤过与 $\SL_2$ 小例**：$\Fil_e\IndCoh_{\Nilp}:=\IndCoh_{\Nilp_{\le e}}(L_{G^\vee})$，$\Nilp_{\le e}=\{(\sigma,\varphi)\mid\varphi|_x\in\overline{\mathcal O}_e\}$；Frobenius 迹把滤过送到 $\Gamma(\omega)/\Fun_c$。$G=\SL_2$、$e$ 主幂零时给出 $0\to\Fil_0\Fun_c\to\Fun_c\xrightarrow{\Sigma}\bar{\mathbb Q}_\ell\to0$，$\Fil_0=\{\int f=0\}$，商为一维。

**Arthur 的 $\SL_2$、$H_e$ 与 $L_e$**：Jacobson–Morozov $\rho_e:\SL_2\to G^\vee$、$H_e=\operatorname{Cent}_{G^\vee}(e)$、带 $|g|^{\pm1/2}$ 的限制映射、线丛 $L_e$（$L_e^{\otimes2}\simeq\mathcal O$，偶 $e$ 时 $L_e\simeq\mathcal O$）、Theorem 2 的两分支分解与推论。

**假自守形式到 Arthur 参数**：$\operatorname{gr}^e\Fun_c$ 的「fake automorphic forms」、$\Exc_{G^\vee}$-局部有限的 fake discrete 定义、V. Lafforgue 观察、eigenfunction 给出半单 $\sigma^{\mathrm{Arth}}:W_X\to H_e$；约化环引理给孤立点，flow 逆否论证把不可约性条件化地推出（口述为主，板书部分 medium）；Laurent Lafforgue 纯度给权 0 的 Arthur 型 Ramanujan。

**构造 outline**：$G_e$-gerbe 的函子路线、$\check{\mathfrak g}_{\ge i}$ 分级、Heisenberg 扩张、正交丛的 Clifford 代数、Preygel 的矩阵分解解释（`IndCoh(q^{-1}(0))^{G_m}→MF(q)^{G_m}=IndCoh_{G_e}(Y)` 等，medium）与 $\mathbb G_m$ 商 $q^{-1}(0)/\mathbb G_m$。$L_e$ 的构造只给 outline，不冒充已证定理。

**整理者按**：工作台 E1–E6 为条件推导/边界（E4 约化环引理的证明与反例、E5 flow 的条件形式、E3 的 $\SL_2$ 一维商），均标明假设；自测明示整理者编写。

## 证据口径与边界

- **D1 全场覆盖**：R1 220 块覆盖 0.0–7882.93 s（12360 raw words）；3 处 >8 s gap（26.21／16.9／10.3 s）不补写；3 处 raw 继承 chunk 边界重叠（b048→049 1.0 s、b099→100 0.99 s、b149→150 1.0 s）保留原时标、下游不重复计词；尾部 7882.93–7889.261 s 无 raw。全 220 块均「仅文本校读、未回听」。
- **D2 画面落地**：R2 48 条覆盖 12 主题，high 15／medium 26／low 7；48 条路径与 PTS 逐条回接。补核 B042@4150 high（eigenfunction→$\sigma^{\mathrm{Arth}}$）、**B043@4182 high「$\sigma^{\mathrm{Arth}}$ is irreducible」**、B044/B045 medium（约化环引理＋反例）、B046/B047 medium（Preygel）、B048 medium（Heisenberg 开笔）。B044 的 $e$ 是系数域（不是幂等元）；幂等元在整理者证明中记 $\varepsilon$。B014 下半 Fil 标签、B012/B013 的 $T^*[-1]$ 后半等存疑，只作导航。low 只作时间锚，不支撑结论。
- **D3/D4 推理与忠实**：八主题章＋导读/速查/工作台/术语/自测/证据；`\ev` 86 次／86 个不同证据号（board 34／stated 52；high 57／medium 29／low 0）。claim 115 行逐项 `confidence=min` 0 差、`\ev` 全覆盖；E1 的 A-线性、E5 的 flow 等补充均显式标「整理者按」并写假设。纯板读不标 speaker_stated。
- **D5 独立审校**：R4 非 R1–R3，首轮 REVISE（高0/中2/低9）；v2 逐项复测 PASS、高0/中0，L09（B007 左上 joint-work 署名未入 R2 账本，只在已知限制披露）低残余非阻断，另有 3 条非阻断小观察。R4 亲看 B043/B042/B044/B045/B007 原帧、读 raw/corrected ASR 并机检；报告与哈希见 [review_report.md](source/deep/review_report.md)。
- **D6 权利与闸门**：xelatex 0 error／0 Overfull／无 undefined；`mathlocal.cmd lint` 退出 0；Lead `latex_look` 重编并实看 p1、p7（E1 相容性假设）、p12（B044 域/幂等元修复）。公开树无媒体/原帧/本机绝对路径；术语表不回填 `01_corpus_zh`，不碰 `08_source_code` / `datasets`。完整结果见 [d6_check.txt](source/deep/d6_check.txt)。
- **边界**：本讲不是自足证明稿。Theorem 1 的「集中 0 次、约化」用到 Deligne 权理论与 Laurent Lafforgue 定理（b084 medium，讲者自述引用）；$L_e$ 构造仅 outline；不可约性的 flow 论证主要口述；多条板书为 medium/low。纯性、$\varepsilon$-因子比较、V. Lafforgue 观察、pseudo-Eisenstein、Lusztig–Spaltenstein 对偶等只按引用/边界写。讲者身份待核；不称 A 级、不称经审稿讲义。
