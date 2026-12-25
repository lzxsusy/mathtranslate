# BLK-018 · YL03 · 从 Eisenstein 级数到 $a_G$：几何 Langlands 的一条证明路线

> **加工版本=精读v1；质量等级=B；独立复核=通过。** 公开精读笔记不是逐字稿，不是讲者审定讲义。口述部分只做文本校读、**未回听**；板书只核读原帧可读处；讲者身份与机构待核。引用前请依时间/证据号回原片。

## 元数据卡

| 字段 | 值 |
|---|---|
| id / 队列 | **BLK-018**；主线队列 `YL03`（`seq=66`，原队列状态 `已完成`） |
| 题名 | 精读笔记题名《从 Eisenstein 级数到 $a_G$：几何 Langlands 的一条证明路线》（整理者据实际内容所拟）；上传者分 P 标题“自守侧几何化与赫克特征层”（非官方标题） |
| 来源 | [Bilibili BV1CpQPByE9d p=3](https://www.bilibili.com/video/BV1CpQPByE9d?p=3)，cid `37396418298`；UP 主 science中英课程资源，上传日 2026-04-10（上传日不是授课日） |
| 讲者/机构 | **待核，不写实名**；B 站页面未署名，本讲 raw ASR 未给出可自我确认的自我介绍；不从其他讲次或论文作者回填 |
| 时长 | 名义 127 min；PyAV 实测视频 **7618.933 s = 02:06:58.933**，音频 7618.946 s；整讲计 1 个单元（>100 min 仍不拆成两个验收单元） |
| 形态 | **实体绿板手写，无投屏幻灯片**；多块滑动板、远/近机位；原生 **1280×720**、30 fps、视频流约 149 kbps（强压缩 720p，**不称高清**）；底部有烧录英中字幕、左上水印，讲者频繁遮挡 |
| 语言 | 音轨自动检测英语（large-v3 五 chunk 均 en，最低概率 0.99707；仅机器检测、非听觉复核）；笔记中文 |
| 权利 | 录像、画面、字幕权利归原作者/权利人；公开转载不等于开放许可或开放训练许可。本条目只发布自撰中文笔记、极短引语、自产账本/脚本；**不转载录像、音频、原帧或字幕**。原媒体/帧只在条目 `_local/`（gitignore） |
| 加工版本 | **精读v1**（内部首稿因 R4 退修另存 `source/deep/round1/`；现交付为经修订并复测通过的最终读者稿） |
| 质量等级 | **B（可用待校，不是 A）**：未回听；板书仅抽样核读且多为 medium/low；不升 A，不宣称已做 30 处逐符号回帧核验 |
| 独立复核 | **通过**：首轮 REVISE（高0/中2/低9）→ 修订 v2 → 原 R4 逐项复测 **PASS** → 1 个低排版项清理后 R4 确认关闭；D6 由 Lead 完成 |
| 提取/定稿日期 | 2026-12-25 |

## 交付物

- **公开精读笔记（主读本）**：[BLK-018_精读笔记_v1.pdf](notes/BLK-018_精读笔记_v1.pdf)，**20 页**；源 [BLK-018_精读笔记_v1.tex](notes/BLK-018_精读笔记_v1.tex)。全文 tex 汉字 **13,786**（PDF 可抽文本 14,520 汉字），行间公式 **38** 组、行内约 636 对。
- **R1 文字校读账本**：[transcript_audit.tsv](source/deep/transcript_audit.tsv)，209 块，0.94–7612.91 s；raw 与 corrected 分列，confidence/status 逐行；修正 154 / 保留 36 / 存疑 19，置信 high 127 / medium 63 / low 19。仅文本校读、未回听；讲者身份留白。
- **R2 原帧板书账本**：[board_evidence.jsonl](source/deep/board_evidence.jsonl)，57 条，覆盖 0–7618.9 s 共 13 主题；high 3 / medium 27 / low 27；read_latex 非空 37。每条有实际 PTS、帧路径、读法与限制，机器回核 PTS 一致；原帧只在 `_local/`。
- **核心 claim 账本**：[claim_evidence.tsv](source/deep/claim_evidence.tsv)，**112 行**；字段口径见 [claim_evidence_README.md](source/deep/claim_evidence_README.md)。provenance：board_read 18 / speaker_stated 79 / speaker_speculation 1 / editor_derived 11 / external_standard 3；每行单枚举。`confidence` = 所引来源最低置信（source_min_confidence 同值，high 56/medium 54/low 2）；editor_derived 另记 `derivation_confidence`（high 10 / medium 1）。正文 117 个 `\ev`（109 个不同证据号）逐个对回冻结账本并全被 claim 表覆盖。
- **独立审校报告**：[review_report.md](source/deep/review_report.md)（首轮与二轮复测、D6 前排版清理复核同文；首轮另冻结于 [round1/](source/deep/round1/)）。首轮发现 2 中 9 低；v2 将 11/11 关闭，新低项 N1（孤立标点）清理后由 R4 确认关闭，最终 **PASS（内容候选/B；D6 由 Lead）**。
- **团队与闸门记录**：[team_log.md](source/deep/team_log.md)；[metadata.json](source/deep/metadata.json)；[d6_check.txt](source/deep/d6_check.txt)；[verification.txt](source/deep/verification.txt)（条目自动闸门原样输出）；[round1/](source/deep/round1/) 保留退修首稿与 hash（不在主读本目录）。
- **工具**：`tools/paths.py`、`fetch.py`（公开匿名 DASH 下载）、`grab.py`（原帧）、`asr.py`（large-v3、无讲者/术语提示）、`check_deep.py`（D6 条目闸门）。命令见 [tools/README.md](tools/README.md)（只写相对路径/环境变量）。

## 内容概览（B 级，详见正文与 claim 账本）

本讲在上一讲的 Langlands 函子周围加入**抛物结构**：自守侧以 $\mathrm{Eis}_!=p_!q^*$ 从 Levi 侧送层到 $G$，其右伴随是常项 $CT_*=q_*p^!$；de Rham 中这个左伴随存在并非六函子通例，讲者把它归到 Braverman–Gaitsgory 的分析、Drinfeld 紧化与 ULA。谱侧对应物 $\mathrm{Eis}^{\mathrm{spec}}$ 只在可约方向有不同几何；在 $\mathrm{GL}_2$ 对照中，自守侧任意负次数子线丛很多，而谱侧上三角提升给出扩张、因而可约（此对照不推广到所有群）。本稿用 RR/Serre 对偶与求值满射补出“一般截面无处零”的步骤，并注明这是整理者按。

中心陈述是讲者标作 **TFDC** 的交换方块：$L_G\circ\mathrm{Eis}_!\simeq\mathrm{Eis}^{\mathrm{spec}}\circ L_M$（连同 $L_M,L_G$；Betti/restricted 同理），全称与归一化/移位细节未读定，笔记不补全称。证明只是讲者给的**提纲**：约化到 $B=T$、过对偶范畴、Step 1 算 $CT_*(\mathrm{Poinc})$（第二伴随、纤维积、Zastava 与零点除子）、Step 2 的 partial enhancement；随后由两类紧生成元、$a_G=L_G^{\mathrm{coarse}}(\mathrm{Poinc})$ 及其单位 $\eta:\mathcal O\to a_G$，讲者说只要 $\eta$ 是同构，几何 Langlands 猜想就成立。**本讲没有证明 $\eta$ 同构，也没证明 GLC**；Barr–Beck 所需假设未逐条给出。整理者只展开标准连接（形式伴随、截面=自同态、条件链、torus 核对）与已核例子，并纠正了“conservative＋有左伴随即等价”的误读：真正用的是 Barr–Beck 等价下 $L_G^{\mathrm{temp}}$ 对应遗忘函子，$\eta$ 同构时 $a_G\simeq\mathcal O$ 才使其退化为等价。

最后样本计算 $\Gamma(a_G)=k$（$g\ge2$、$G$ adjoint）只是纲要：讲者引 Kirillov 模型、$\mathrm{PGL}_2$ 的 $H^1(\omega)=k$ 与 $\mathbb G_m$ 单传递作用把自同态降到标量；低亏格不成立（讲者明说 serious，但本讲未给反例）。条件性的 de Rham 对照是 $\mathrm{LS}_{\check G}$ 上 $\mathcal O$ 的整体截面只有标量；Betti 侧取 loop 的迹可以造出许多函数，Fourier 反演只是类比。详见正文 §1–7 与附录。

## 证据口径与已知边界

- **D1 全场覆盖**：R1 raw 209 块覆盖 0.94–7612.91 s，5 个 ASR chunk 自动检测 en；仅文本校读，**未回听**。raw 自身 3 处约 1 s chunk 边界重叠原样保留（b099/b100、b151/b152、b197/b198），只计一次逻辑过渡；两处 >10 s 无 ASR 段（37.41 s、10.02 s）不补内容；尾部约 6 s 无文本。
- **D2 画面落地**：R2 实际解码 228,568 帧，10 s 全程扫描 762 张后逐主题抽读 57 条原帧；**只有 B008、B013、B023 三条 high**，其余只按 medium/low 使用。讲者遮挡、字幕压底、149 kbps 强压缩使许多上下标读不清；R2 的 `read_latex` 空或 note 记疑处，主笔不补公式。
- **D3 推理深度**：独立 R4 首轮判结构非长摘要、核心复算通过；2 个中项（claim 覆盖不全、条件链“conservative＋left adjoint⇒等价”错误）与 9 个低项已由 v2 实质修复并由 R4 复测 PASS；最终只保留“候选/B”等级，不称教材。
- **D4 证据忠实**：纯板读=`board_read`，口述=`speaker_stated`，猜测/类比=`speaker_speculation`，补链=`editor_derived`，标准事实=`external_standard`；混合拆行。medium 的存疑下标/箭头（如 $a_G$ 的板上下标、$\check q$ 小箭头、`D(Bun_G)` 简写）保留限制；`TFDC` 全称、Step 1 第二行、$j_1,j_2$、$\CT^{spec}$ 精式、B051 上标不明式均不采用。
- **版本与事故留痕**：无角色递归删共享目录、无覆盖他人文件事故。Lead 外包 ASR 首个 wrapper 一次 `FileNotFoundError`（未提前创建 asr 目录）在落盘前崩溃，已修正并重跑，不涉及证据丢失；R1-yl03 与 R2-yl04 的私有草稿实际落在各自条目内层 `_local/.../roles/<同名>`，Lead 已复制/纳入对应工作区，无共享证据冲突（见 team_log）。
- **权利/隔离**：PACM/KITP 条款不适用于本 B 站公开转载，但按保守口径仍未把原媒体、帧、字幕文件入仓；只 `_local/` 留原件。未触碰 `08_source_code/`、`datasets/`、`01_corpus_zh/`；未回填全局术语表。旧粗加工/他班脏改动未冒充本班成果。

## 复现与校验

在条目根（仓库不需本机绝对路径）：
```powershell
python tools/check_deep.py
```
它读取 `source/deep/` 的冻结账本、raw ASR（有则逐字比）、claim 表、tex/PDF、README/metadata 与队列行，写 `source/deep/d6_check.txt`；全部 PASS 才允许队列记 `已完成`。`xelatex` 3 pass 0 error、0 Overfull（7 条 Underfull 不阻断，无 hyperref token/Missing char/undefined ref）；`mathlocal.cmd lint` 退出 0。Lead 用 `latex_look` 实看最终 PDF p1、p11、p14、p20（标题/证据标记、GL₂ 与 Zastava 主文、§6.5 重写的条件链、末页边界），并在清理后复查无孤立标点。

 > 本条目可以当**线索/学习用 B 级精读候选**；引用前回原片相应时间，专业结论仍需专家审阅。不是 A，不是逐字稿，不是讲者审定。
