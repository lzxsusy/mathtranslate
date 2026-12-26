# BLK-020 · YL05 · 特征 $p$ 的几何 Langlands：范畴的迹、Frobenius 迹定理与特殊化

> **加工版本=精读v1；质量等级=B；独立复核=通过。** 这是一份据公开转载黑板课录像整理的 B 级中文精读笔记，不是逐字稿、不是讲者审定讲义；口述仅文本校读、**未回听**，板书只在原帧可读处取用。引用前请按时间与证据号回原片。

## 元数据卡

| 字段 | 值 |
|---|---|
| id / 队列 | **BLK-020**；主线队列 **YL05**（seq=68，原状态 排队→已完成） |
| 题名 | 精读笔记题名《特征 $p$ 的几何 Langlands：范畴的迹、Frobenius 迹定理与特殊化》（整理者据内容拟）；上传者分 P 标题「几何朗兰兹：非阿贝尔泊松求和与范畴化」（非官方题名） |
| 讲者/机构 | **待核，不写实名**。页面未署名，raw ASR 无自我确认；不从其他讲次或论文作者回填。板书里的合作者字样只照录，不当讲者身份。 |
| 场合 | Bilibili 公开转载课程；上传者标为系列第 5/6 讲；授课日/机构未由源页确认 |
| 日期 | 上传 2026-04-10（上传日，非授课日）；精读定稿 2026-12-26 |
| 来源 | [Bilibili BV1CpQPByE9d p=5](https://www.bilibili.com/video/BV1CpQPByE9d?p=5)，cid `37448517570` |
| 时长 | 名义 134 min；PyAV 实测容器 **8032.133 s = 02:13:52.133**，末帧 PTS 8032.100 s；音频 8032.146 s；整讲计 1 个单元 |
| 形态/像素 | **实体绿板手写、无投屏**；原生 1280×720、30 fps、H.264、约 693 kbps（低码率，字缘软，**不称高清**）；底部烧录中英双语字幕、左上水印、讲者频繁遮挡 |
| 讲义规模 | 无 deck；R1 220 块；R2 58 条（12 主题）；精读 PDF **27 页**，tex CJK **13,957**（PDF 抽文 CJK 14,759）；行间展示 48 块（24 个编号式） |
| 语言 | 音轨 faster-whisper large-v3 自动检测 5/5 en（最低 0.943359；机器检测、非听觉复核）；笔记中文 |
| 工具链 | 公开匿名 DASH（`tools/fetch.py`）/ PyAV 抽帧 / faster-whisper large-v3（无术语或讲者提示，VAD，beam5，1800s×5）/ XeLaTeX ctexart / `latex_look` |
| 质量等级 | **B（可用待校，不是 A）**：未回听；板书抽样核读；medium/low 明示；不宣称 30 处逐符号回帧验证或讲者审定 |
| 权利 | 原录像/画面/字幕版权归作者或权利人；公开转载不等于开放许可。只发布自撰中文、极短引语、自产账本/脚本，不转载媒体/音频/原帧/字幕文件。原帧只在条目 `_local/`（gitignore） |
| 复核 | R4 独立红队：首轮 **REVISE**（高0／中3／低7）→ R3 修订 v2 → 原 R4 复测 **PASS**（高0／中0；1 条低残余非阻断）→ Lead D6 |

## 交付物

- **公开精读笔记（主读本）**：[BLK-020_精读笔记_v1.pdf](notes/BLK-020_精读笔记_v1.pdf)（27 页，SHA-256 `6b83510c54b31c90bd0964abedc2684451db62c3847e223f9dfcd6228316f33c`）；源 [BLK-020_精读笔记_v1.tex](notes/BLK-020_精读笔记_v1.tex)（SHA-256 `fac04a4a9bb6e25b0953d10c2272fd0e4de280eb125b9c6d20655a736a1e2fa0`）。正文 14 节（七个主题章＋导读/速查/工作台/边界/术语/自测/证据）；`\ev` 81 次／81 个不同证据号。
- **R1 文字校读账本**：[transcript_audit.tsv](source/deep/transcript_audit.tsv)，220 块，0.0–8028.21 s，12189 raw words；corrected 104／retained 71／uncertain 45；confidence high 166／medium 46／low 8；132 块 corrected≠raw。仅文本校读、未回听；raw 未改。
- **R2 原帧板书账本**：[board_evidence.jsonl](source/deep/board_evidence.jsonl)，58 条（YL05-B001–B058），覆盖 120.0–8032.0 s、12 主题，每主题 ≥3 条；high 17／medium 31／low 10。每条 `t` 与帧文件实际 PTS/文件名一致；原帧只在 `_local/`。
- **核心 claim 账本**：[claim_evidence.tsv](source/deep/claim_evidence.tsv)，**111 行**；字段口径见 [claim_evidence_README.md](source/deep/claim_evidence_README.md)。provenance：speaker_stated 62／board_read 36／speaker_speculation 1／editor_derived 9／external_standard 3；confidence high 60／medium 50／low 1；逐行 `confidence = min(所引证据 confidence)`。
- **独立审校报告**：[review_report.md](source/deep/review_report.md)（首轮 REVISE 与第二轮 PASS 同文；首轮冻结于 [round1/](source/deep/round1/)）。结论：高0／中3／低7 → v2 后中 3 全销、低 7 全销，残余 1 条纯元数据低项（R4-Y05-L03-R）非阻断；D6 重编哈希已由原 R4 确认。
- **团队与闸门**：[team_log.md](source/deep/team_log.md)；[metadata.json](source/deep/metadata.json)；[d6_check.txt](source/deep/d6_check.txt)；[verification.txt](source/deep/verification.txt)；[round1/](source/deep/round1/) 退修首稿（tex/PDF/claim）与首轮审校报告/哈希。
- **工具**：`tools/paths.py`、`fetch.py`、`grab.py`、`asr.py`、`check_deep.py`；Lead 用 `_local/deep/work/lead_1226/check_evidence.py`、`lead_claim_gate.py`（只读校验，未入公开树）。

## 内容概览（B 级，详见正文与 claim 表）

本讲讲 **特征 $p$ 的几何 Langlands 的 partial progress**（讲者在板上明说与 D. Gaitsgory 合作，但不据此认定讲者身份）。全讲分两段，由「迹」串联。

**第一段（前 67 分钟，其中 1:01–1:07 为问答）**：在 $k=\overline{\mathbb F}_p$ 上，先由 AGKRRV 对 $\Shv_{N,\nilp}(\Bun_G)$ 的两条结构定理（张量积公式、典范自对偶）定义范畴迹 $\operatorname{tr}_{\mathcal C}(T)\in\Vect$（coev–$(T\otimes\mathrm{id})$–ev 配方、循环性、函子性）。再陈述
\[
\operatorname{tr}_{\Shv_{N,\nilp}(\Bun_G)}(\Phi^*_{\Bun_G})\simeq\Fun_c(\Bun_G(\mathbb F_q)).
\]
证明骨架是 Grothendieck 迹形式；最自然的 coev $\Delta_!e_{\Bun_G}$ 给出「显然」的紧支撑计算，但真正的 coev 是 $\emb^R(\Delta_!e_{\Bun_G})$，差的一个由 C. Xue 的 shtuka 上同调局部常值定理填补的缺口（讲者明确说这是算术输入，不是从第一原理证）。谱侧把 restricted GLC 的推论写成 $\Fun_c(\Bun_G(\mathbb F_q))\simeq\Gamma(\LS^{\mathrm{arith}}_{\cG},\omega)$；并用 $\mathcal O\to\omega$ 的「almost iso」说明微妙之处。

**第二段（从 1:07 起）**：换到特征 0 的 $K$，用 Witt 向量环 $R_0=W(k)$ 上的整模型（曲线形变、Lisse 特殊化、$\pi_1$）构造特殊化函子 $\Sp\colon\Shv(Y_K)\to\Shv(Y_k)$（本质上是 nearby cycles）。讲者写下带问号的「主定理」：$\Sp$ 在幂零奇异支撑子范畴上「should be an equivalence?」——**只是期待，不是已证**。随后给出与特征 0 GLC 的交换图、全忠实性与本质像的推论、Poincaré sheaf 的 ULA 性质与伴随判据的证明思路。

**整理者按**：正文的 W1–W9 是明确标注的补链/自测：$\Vect_{fd}$ 的迹＝矩阵的迹、$A$-mod 的 Hochschild 配对、迹的函子性链、紧对象给迹元素（紧性判据的正确方向）、QCoh 迹的固定点公式、伴随判据、Weil 层逐点迹、天真 vs 真 coev、$G=\{1\}$ 退化核对。均只在假设明确时成立，不是讲者原话。

## 证据口径与边界

- **D1 全场覆盖**：R1 220 块覆盖 0.0–8028.21 s（12189 raw words）；7 处 >8 s gap（9.38/24.22/13.51/11.81/17.15/8.32/8.26 s）不补写；1 处 raw 继承 chunk 边界重叠 b100→b101 0.99 s 保留原时标、下游不重复计词。全 220 块均「仅文本校读、未回听」。
- **D2 画面落地**：R2 58 条覆盖 12 主题，high 17／medium 31／low 10；58/58 条实际帧 PTS 由 R2 自检与 Lead 机检回接；原帧 1280×720 只在 `_local/`。low 多因遮挡/花体字小（B018/B025/B038/B043–B046/B049/B053–B054 等），只作定位/明示存疑，不单独支撑定理或精确公式。B042 原板带问号；B046 的 $P_{\square}$ 下标看不清，$\square$ 是占位不是原文；B019 的 $X(\mathbb F_q)=X^{\Phi}$ 读法为 medium 且被遮。
- **D3/D4 推理与忠实**：含 7 个主题章＋导读/速查/推导工作台/边界/术语/自测；`\ev` 81 次／81 个不同证据号（board 36／stated 44／speculation 1；high 55／medium 22／low 4，4 个 low 全在显式存疑句）。claim 111 行逐项 `confidence=min` 0 差、`\ev` 全部被 claim 覆盖；纯板读不标 speaker_stated，混合来源拆行。四类来源（讲者口述、讲者猜想、板读、整理者推演）逐条可回查。
- **D5 独立审校**：R4 非 R1–R3，首轮 REVISE（高0/中3/低7）；v2 逐项复测 PASS、高0/中0；残余 R4-Y05-L03-R（claim README 行序元数据）低、非阻断。R4 独立看了 7 张原帧、读 raw ASR 并机检；两轮报告与哈希见 [review_report.md](source/deep/review_report.md)。
- **D6 权利与闸门**：xelatex 0 error／0 Overfull／无 undefined；`mathlocal.cmd lint` 退出 0；Lead `latex_look` 重编并实看 p1、p21、p22（W4 紧性、W6 Yoneda 修复）。公开树无媒体/原帧/本机绝对路径；术语表不回填 `01_corpus_zh`，不碰 `08_source_code` / `datasets`。完整结果见 [d6_check.txt](source/deep/d6_check.txt)。
- **重要口述/板书勘误**：口述 ASR 约 6957.9–7036.8 s 把「Verdier duality」误听为「Fourier duality」；原帧 t=6990、7050 板读为 **Verdier** 并接 Miraculous duality，正文以板书为准（b186 只作口述证据并保留说明）。
- **边界**：特征 $p$ GLC 只是 partial progress（$p$「mildly large」无定量）；$\Sp$ 主定理是带问号的期待；AGKRRV、C. Xue、Fontaine–Lafforgue excursion operators、BLV、Grothendieck 特殊化、Gabber Künneth、Saito 混合特征 singular support、Schieder/Zastava 局部模型都只是讲者引用/黑箱，本讲不证。讲者身份待核；不称 A 级、不称经审稿讲义。
