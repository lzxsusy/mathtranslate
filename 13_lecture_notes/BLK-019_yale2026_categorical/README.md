# BLK-019 · YL04 · de Rham 几何 Langlands 猜想：一份证明大纲

> **加工版本=精读v1；质量等级=B；独立复核=通过。** 这不是逐字稿、不是讲者审定讲义。口述只做文本校读、**未回听**；板书只核读原帧可读处；讲者身份/机构待核。引用前请按时间与证据号回原片。

## 元数据卡

| 字段 | 值 |
|---|---|
| id / 队列 | **BLK-019**；主线队列 `YL04`（`seq=67`，原队列状态 `已完成`） |
| 题名 | 精读笔记题名《de Rham 几何 Langlands 猜想：一份证明大纲》（整理者拟）；上传者分 P 标题“几何朗兰兹对应的范畴表述”（非官方题名） |
| 来源 | [Bilibili BV1CpQPByE9d p=4](https://www.bilibili.com/video/BV1CpQPByE9d?p=4)，cid `37446881084`；UP 主 science中英课程资源，上传日 2026-04-10（上传日非授课日） |
| 讲者/机构 | **待核，不写实名**；页面未署名，本讲 raw ASR 无自我确认；不从其他讲次/论文作者回填 |
| 时长 | 名义 120 min；PyAV 实测容器 **7221.366 s = 02:00:21.366**，全量解码 216,641 帧、末帧 PTS 7221.333 s；音频 7221.373 s；整讲计 1 个单元 |
| 形态 | **实体绿板手写，非投屏/幻灯片**；多块板、远/近景和摇镜；原生 **1280×720**、30 fps、H.264 约 900.7 kbps（名义 720p、低码率字缘软，**不称高清**）；底部烧录英中双语字幕、左上水印，讲者频繁遮挡 |
| 语言 | 音轨 large-v3 自动检测 5/5 为 en，最低概率 .99707（机器检测、非听觉复核）；笔记中文 |
| 权利 | 原录像/画面/字幕版权归作者或权利人；公开转载不等于开放许可；只发布自撰中文、极短引语、自产账本/脚本，不转载媒体/音频/原帧/字幕文件。原件只在条目 `_local/`（gitignore） |
| 加工版本 | **精读v1**（首稿因 R4 退修另存 `source/deep/round1/`；交付为修订并复测通过的最终稿） |
| 质量等级 | **B（可用待校，不是 A）**：未回听；板书抽样核读；medium/low 明示；不宣称 30 处逐符号回帧验证或讲者审定 |
| 独立复核 | **通过**：首轮 REVISE（高0/中4/低5）→ 修订 v2 → 原 R4 复测 **PASS**（低项后由 R3 清理，R4 确认全部销项）；D6 由 Lead 完成 |
| 提取/定稿日期 | 2026-12-25 夜班，复审落盘 2026-12-26 凌晨 |

## 交付物

- **公开精读笔记（主读本）**：[BLK-019_精读笔记_v1.pdf](notes/BLK-019_精读笔记_v1.pdf)，**25 页**；源 [BLK-019_精读笔记_v1.tex](notes/BLK-019_精读笔记_v1.tex)。tex 汉字 **14,595**（PDF 可抽文本 15,227 汉字），行间展示公式 **65 组**（含 2 个 align*），行内公式多组。
- **R1 文字校读账本**：[transcript_audit.tsv](source/deep/transcript_audit.tsv)，196 块，0.0–7213.07 s；corrected 140 / retained 33 / uncertain 23；置信 high 161 / medium 21 / low 14；156 块 corrected≠raw。仅文本校读、未回听；raw 与 corrected 分列；4 处源继承 chunk 边界重叠保留原样、3 处 >10 s 无 ASR 段不补内容。
- **R2 原帧板书账本**：[board_evidence.jsonl](source/deep/board_evidence.jsonl)，**47 行**（含 1 条被后续终态取代的早期态），覆盖实际末帧前 0–7221.333 s 共 10 主题；总 high 19 / medium 27 / low 1，final-use 46 条为 high 19 / medium 26 / low 1。每条实际 PTS、原帧/裁剪路径、读法、note 与置信；原帧只存 `_local/`。**两条重要勘误**：① 讲者把 `v.dim=k.dim+|Z_H|`（B036 @5824 early）改成 **`v.dim=k.dim−|Z_H|`**（**B047 @5870，high 最终态**）；② B041 @6780 原板两行并存，第一行 `(2g−1)` 对、第二行 `(2g−2)` 为板书笔误，R1 b185 high 明说 off by 改 `2g−1`，最终代数只用更正后，不伪造已修正的假板书。见 `R2_report.md` 私有报告 errata。
- **核心 claim 账本**：[claim_evidence.tsv](source/deep/claim_evidence.tsv)，**128 行**；字段与 confidence 口径见 [claim_evidence_README.md](source/deep/claim_evidence_README.md)。provenance：speaker_stated 65 / board_read 47 / editor_derived 10 / external_standard 6；每行单枚举。`confidence=source_min_confidence=min(所引证据置信)` 128/128（high 75 / medium 52 / low 1）；editor_derived 另给 `derivation_confidence`（10/10 high）。正文 **64 个 `\ev` / 58 个不同证据号**逐个对回冻结账本且全部被 claim 覆盖。
- **独立审校报告**：[review_report.md](source/deep/review_report.md)（首轮、二轮、D6 前低项清理复核三段同文；首轮冻结于 [round1/](source/deep/round1/)）。首轮退修高0/中4/低5；v2 **PASS（精读v1候选/B）**；3 个非阻断低项清理后 R4 确认全部销项、无未决高/中/低；D6 由 Lead。
- **团队与闸门**：[team_log.md](source/deep/team_log.md)；[metadata.json](source/deep/metadata.json)；[d6_check.txt](source/deep/d6_check.txt)；[verification.txt](source/deep/verification.txt)；[round1/](source/deep/round1/) 退修首稿四件/三件哈希留档。
- **工具**：`tools/paths.py`、`fetch.py`、`grab.py`、`asr.py`、`check_deep.py`。命令见 [tools/README.md](tools/README.md)；路径无本机绝对路径。

## 内容概览（B 级，详见正文与 claim 表）

本讲是 de Rham 几何 Langlands 猜想的**证明大纲**。开头立 Goal：用 Kac–Moody 临界层定位的三条输入（$\eta$ 在可约 locus 上为同构；$A_{G,\mathrm{irred}}$ 为 perfect 复形；它带正则奇点的平坦联络），在 $G$ adjoint（$\check G$ 单连通）、曲线亏格 $g\ge2$ 下，把 GLC 主要由 $\eta:\mathcal O_{\mathrm{LS}_{\check G}}\to A_G$ 的同构来控；此处 $A_G=L_G^{\mathrm{coarse}}(\mathrm{Poin})$，其整体截面 $R\Gamma$ 的标量性是主证明的一部分。**三条输入不是本讲证明的定理**，讲者只说明其来源与用法。

主线分两层。**证明 A**：在不可约谱点 $\sigma$，Hecke 本征层范畴 $A_{G,\sigma}$-mod 由 Hecke 作用与 Whittaker 系数 $\operatorname{oblv}$ 联系；讲者引用正合性结果（甲，归 Kevin Lin）推出 $t$-结构一侧，再用 $\mathrm{Poin}_!=\mathrm{Poin}_*$（up to Eisenstein error，乙）得另一侧，把 $A_{G,\sigma}$ 夹在余调次数 0。整理者以极小自由复形补出“逐点 deg0 perfect ⇒ 向量丛”的引理，并明示其有限型/代数闭/perfect 假设。**几何输入与主证明**：讲者陈述 a) $L_G$ classical LCI ⇔ classical quasi-smooth；b) $\mathcal L_G^{\mathrm{red}}\subset\mathcal L_G$ 余维 ≥2；c) 取回谱侧时 $\mathcal L_{\check G}^{\mathrm{irred}}$ 的 Betti 单连通。沿可约 locus 的局部上同调三角、Cohen–Macaulay 次数下界与 codim≥2 得 $H^0$ 比较；由正则奇点联络/其整体截面标量断言与 Riemann–Hilbert（外部标准，特征 0）得到 $A_{G,\mathrm{irred}}\simeq\mathcal O^{\oplus n}$，再以 $k\simeq k^n$ 得 $n=1$、逐点单位映射同构，从而 $\eta$ 为同构。笔记特别指出“连通⇒整体截面为常数”是错的（$\mathbb A^1$ 反例）；$\Gamma(\mathcal O)=k$ 只按讲者的 medium 板读断言引用，并区分 $H^0\Gamma$ 的两种读法（若读 $H^0R\Gamma$，用 $R\Gamma$ 左 $t$-正合与可约项 $\in D^{\ge2}$）。

**维数账（输入 b）**：先说明拟光滑导出概形的虚拟维数/ Krull 维数、$T_S\in[0,1]$、toy $0\times_{\mathbb A^n}0$ 的 $K=0,v=-n$、热身 $G_m$ 的 $v=K-1$，再用最终态 B047 的 $v=\mathrm{K.dim}-|Z_H|$。Claim 1 给纤维统一粗界 $(2g-1)|N_P|$（来源：$N_P$-扭曲、$H^1(T)$ 与 $H^2_{\mathrm{dR}}$ 界）；Claim 2 给 $\mathcal L_P\to\mathcal L_M$ generically smooth。两片取最大时，“光滑片用相对维数 $(2g-2)|N_P|$，坏 locus 余维≥1 时用 $(2g-1)|N_P|$”得到关键的 **−1**，代入 $M=P/N_P$、$|G|=|M|+2|N_P|$、WLOG 极大抛物 $\dim Z_M=1$，化简为 $2\le(2g-3)|N_P|$。$g\ge3$ 自动；$g=2$ 只余 $|N_P|=1$ 的 $A_1$ 极小因子（adjoint 即 $\mathrm{PGL}_2$ 型），恰由补充假设排除。整理者补了 $\mathrm{PGL}_2$ 的 $N=1$ 会卡住、$\mathrm{PGL}_3$ 的 $N=2$ 恰好取等的可复算小例；无“−1”时门槛应为 $3\le(2g-3)N$。最后 c) 的稳定丛/仿射纤维/基本群论证只按讲者 medium 板读列作骨架，**不把 outline 冒充完整证明或已证 GLC**。

## 证据口径与边界

- **D1**：R1 raw 196 块覆盖 0–7213.07 s；自动检测英语 5/5，最低 .99707；仅文本、未回听。4 处源边界重叠（b052/53、b099/100、b146/147、b195/196 约 1 s）保留，不重计；3 处 >10 s 无 ASR 段不补；末约 8 s 无文本。
- **D2**：R2 独立探针全量解码 216,641 帧，15 s 全程扫描 482 帧；对多段换板/推导密集区间 1.5–3 s 补帧，关键处回原帧/无损裁剪；共 899 帧/裁剪在 manifest，46 条 final-use 证据。高置信 19 条仅表示字读得清，不是数学已证；T4/T5/T8 无 high，关键段多用 medium；`2ρ∨`/余特征系数、`i_σ^*` vs `i_σ^!`、`H^0Γ` 字形、toy 移位、Warmup 中间式等未读全处不猜补。
- **D3/D4**：R4 首轮抓到的 4 个中项（claim confidence 14 行升格；§6 的 $G$ / $\check G$ 换号混用；E5 错把纤维余调当余调纤维且“有限 pd⇒局部自由”；“连通⇒Γ(O)=k”）及低项，R3 v2 均实质修复并由原 R4 复算/回查确认；复测机检 128/128 claim、64/64 `\ev`、0 error、0 Overfull。最终保留 B 级与“未回听/讲者待核/条件 outline”，不升 A、不称讲者审定。
- **事故/纠偏留痕**：无角色递归删共享目录或覆盖他人文件。R3 在复测前发现 B036 符号冲突、B041 原板两行自相矛盾，Lead 让原 R2 回看原帧并保留旧态/新增 B047/E002；R3 低项清理时一次 subagent `ACCOUNT_QUOTA` 失败，编辑与编译已落盘，Lead 接手机检/重编并补完，R4 确认清理通过。见 team_log。
- **权利/隔离**：未触碰 `08_source_code/`、`datasets/`、`01_corpus_zh/`；未回填全局术语表；原媒体/帧/字幕全在 `_local`。本条目是公开 B 站转载的保守自撰整理，不宣称获得开放许可。

## 复现与校验

在条目根：
```powershell
python tools/check_deep.py
```
读取 R1/R2/claim/meta/README/队列，核对每条 `\ev` 与最小置信，写 `source/deep/d6_check.txt` 与 `verification.txt`。xelatex 三 pass **0 error、0 Overfull、0 hyperref warning、6 Underfull、0 Missing char、无 undefined**；`mathlocal.cmd lint` 退出 0；Lead 用 `latex_look` 重编并目视最终 PDF p1、p16、p17（题头/记号、Claim 1/2、B041 原始笔误与更正后的维数账），确认无孤立破折号、标题/公式/编号可读。最终 PDF 哈希以 `metadata.json` 与 R4 清理复核段为准。

> B 级精读候选：可作检索/学习线索，不能当经审校讲义或训练金标准；引用前回原片相应时刻，专业结论需专家复核。不是 A，不是逐字稿。
