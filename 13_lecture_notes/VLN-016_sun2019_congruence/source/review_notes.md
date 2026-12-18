# VLN-016 · 复核与来源笔记（整理者工作记录，B 级）

## ① 来源链：报告日、存档页与平台上传日分开写

- **条目**：`VLN-016`，目录 `VLN-016_sun2019_congruence`；讲者 **Binyong Sun**（不要据拼音臆造汉字名，语料与笔记一律保留拉丁名），单位为中科院数学与系统科学研究院（Academy of Mathematics and Systems Science, Chinese Academy of Sciences）；合作者 **Jian-Shu Li**。工作题名 *Low degree cohomologies of congruence groups*。
- **报告日期与时段**：IMS–NUS 活动存档周表 `wk1.html`（Mini Courses On the Langlands Program: Endoscopy and Beyond，2018-12-17 至 2019-01-04，Venue: IMS Auditorium）列 **Wednesday, 02 Jan 2019, 09:00am–10:00am**，讲者 Binyong Sun，Chinese Academy of Sciences, China，题名同本条目并链接 `files/sun.pdf` 与录像。这是报告日期 **2019-01-02** 的直接依据，也解释了为什么 50 分钟报告落在 1 小时时段内。页面已在线核对：<https://imsarchives.nus.edu.sg/oldwww2/events/2018/lang/wk1.html>。
- **摘要册**：同一活动存档 `wk1.pdf`（本地只读文本副本来自主智能体提供的 IMS 存档摘要册，更新至 2019-01-02）第 6 页有摘要：*We prove the vanishing of certain low degree cohomologies of some induced representations. As an application, we determine certain low degree cohomologies of congruence groups. Basic theory of continuous cohomologies, and Franke's filtration of the space of automorphic forms will be reviewed. This is a joint work with Jian-Shu Li.* 摘要只用于确认主题与报告定位，**不**当作录音逐字稿；录音实际也讲了第 1 节的完整设定、连续/光滑上同调定义、局部定理与整体定理的证明路线。
- **视频**：Bilibili `BV1Dv411y76y` 第 3 P，cid `232519164`；平台页面时长 **3016 s = 00:50:16**，实测解码 3015.853 s。**B 站上传日 2020-09-05 是再上传日期，不是报告日期**；报告日以 IMS 存档周表 2019-01-02 为准。存档页另给 YouTube 录像链接，本次没有使用 YouTube 流。
- **官方同题讲义**：IMS 存档 `files/sun.pdf`（本地只读副本 `D:\endo_work\ref\sun.pdf`），34 页，Beamer（pdfTeX）生成，题名页署 Binyong Sun (joint with Jian-Shu Li)、2019.1.2。它只作**整理者核对**：不入仓页图、不整段搬 `pdftotext`；语料和讲记只写自产叙述、短引与带 `\tv{}`/时间锚点的公式。官方 PDF 是报告前/当日上传的讲义，不能保证与录像每一秒的投影逐页同步。

## ② 形态目检：VLN 投影幻灯片（左侧 4:3 幻灯片 + 右侧白板/讲者）

- 录像 1920×1080；左侧约 x=164..1108、y=170..898 为幻灯片，右侧为讲者/白板小机位，白板大部分时间为空或只有零星板书，不是本条目底本。形态按施工单固定为 **VLN**。
- 已运行 `python tools/scan_slides.py`：每秒采样 1 帧、共 3016 样本，阈值 2.0，得到 **91 个幻灯片变化候选**并保存在 `_local/frames/slides/`（均不入仓）。**变化候选数 91 ≠ 讲义页数 34**：候选包含淡入淡出/翻页中间帧、讲者前后回翻造成的重访与短暂回跳。我们把这 91 个候选拼成 8 张联络表逐张目检，并用已有全尺寸 probe 帧亲自核读 8 个时刻：**t=1 s（题名页）、15 s（题名页）、120 s（第 1 节第 3 页）、600 s（Example 1，官方 PDF 第 9 页）、1200 s（4. A key local result，第 21 页）、1800 s（Franke 定理页，第 26 页）、2400 s（Franke 分级公式页，第 32 页）、2900 s（Problem/前人结果页，第 6 页）**。因此帧只作形态与主题对齐证据，不是逐页转录。
- 目检得到的大致放映顺序：00:00:32 Contents → 00:01:26 第 1 节开头 → 00:02:59 系数 F 与层 → 00:03:41 线性映射 → 00:05:10 ff. 同构问题/整体定理/临界次数 → 00:08:49 附近 Remark 与 Example 1（600 s 正见 Example 1）、Example 2 → 00:10:52 起第 2 节（连续上同调）→ 00:14:41 起第 3 节（光滑上同调）→ 00:16:33 Facts → 00:19:01 第 4 节局部定理（1200 s 正见）→ 00:21:40 支配特征标定义 → 00:23:32 证明：根系逐情形 → 00:24:09 起第 5 节 Franke → 00:28:02 起第 6 节 Franke 滤过 → 00:33:20 A_P(R) 作用、广义特征空间 → 00:34:19 ff. Langlands 分解、滤过定义 → 00:39:15 Franke 分级定理 → 00:41:00 起第 7 节证明（45:35 见过 Thank you! 页）→ 45:35 之后讲者快速回翻较早页面。扫描还在约 05:39–06:18、23:22–24:12、26:59–27:15 等时刻捕到相邻页/前页的短暂回跳；它们更像放映翻页或过渡的瞬时状态，不能当作独立讲义页。**具体某公式的口头讲解时刻以 ASR 块时间为准，不强行说成某官方页码。**
- 官方 PDF 与录像可见页的内容一致（题名、7 节目录、整体/局部定理、Franke 滤过与最后证明页均见）。官方 PDF 个别印刷与讲者口头有差：如第 27 页首条 OCR 文本作 P0 a minimal split torus，而讲者 00:31:47 左右说 "Sorry, this is a minimal parabolic in G, P0"；讲记从讲者口头版本并注明。官方 PDF 第 22 页写 ≥0，而 ASR 两次丢成 negative；以投影和数学定义校正。

## ③ ASR 质量观察：large-v3 原始 95 段、4486 词，实际误听与处理

- `tools/segment.py 45 72` 在完整 ASR 上切出 **43 块**（95 原始段全部覆盖，无遗漏）；`en_raw` 逐字保留，`en` 只作最小必要轻校，所有改动进 `source/corrections.tsv`（自动从 en_raw≠en 的行生成）。**43 块全部与 en_raw 有可见差异**（含标点/大小写；其中含实质术语或否定校正）。轻校依据：上下文、同一讲者前后术语、官方 PDF 与可见投影。未回听，不能保证每处改词与声学逐音对应。
- **工具 bug 与边界修正（如实记录）**：`tools/verify_delivery.py` 归属原始段时用闭窗口 `t_start-0.11 <= raw.start <= t_end+0.11`，而 `segment.py` 的相邻块首尾恰好相接（如 b001.t_end=67.41=b002.t_start=raw[2].start），所以下一块首段被重复计入上一块，首次校验报 `covered=115/95`、`en_raw` 不逐字一致；这是校验器与切块器的边界口径冲突，不是原文丢失或被改写。我们不能改 `tools/`，也不动 `_local/asr/p03_v3.json`；处理：把 `segment.py` 原始输出原样归档到 `_local/work/blocks_raw_untrimmed.jsonl`，另以 `_local/work/apply_boundary_trim.py` 只把 20 个与下一块首段相邻的非末块 `t_end` 缩短 0.12 s（其余 23 块保持原值；`id/t_start/frame/en_raw/asr_segments` 均未动，两处原始段重叠 0.47 s/1.0 s 仍由 segment.py 的裁剪决定），写入本地 `blocks_raw.jsonl` 后重建 `source/VLN-016_en_zh.jsonl`。修正后每个原始段恰好归属一块（95/95），`en_raw` 逐字拼接检查通过；时间轴、锚点、正文均不受影响。正式 `source/VLN-016_en_zh.jsonl` 的 `t_end` 以裁剪后的本地 `blocks_raw.jsonl` 为准。该 bug 已请主智能体知悉，是否修脚本由主智能体决定。
- 高频误听（均实际出现，括号为块号）：
  - cohomologies→**homologies**（b001，题名页校正）；homology→cohomology（b016）。
  - discrete→**discursive**（b002）；repetition→representation（b002 等）；sheaf→**shift**（b003）；interpretation→interpolation（b002）。
  - Casselman–Wallach→**Kazuma-Wallach、Cosmo-Wallach、Casimir-Wallach、cosmogonocular**（b019、b020、b026、b027）；Harish-Chandra→**Harychandra、Harchange**（b020、b026、b027）；Rep_G、Rep_G^∞ 被听成 "I call it G / representation G infinite"（b012、b016）。
  - Hausdorff→**hostile / host**（b012、b013、b015、b017）；direct summand→**direct cement / direct smart / direct span**（b013、b016）；Fréchet→**stress-based / Fourier topology**（b017、b026）。
  - Hochschild–Mostow→Hofstra and Mostow（b013）；Kostant→**constant**（b023、b025，b024 亦疑）；nilpotent→neoplaton（b023）。
  - 记号连读：g_C→"GC"、Z(g_C)→"ZGC"、(g,K)→"GK"；ρ_0^∨→**low zero check**、coweights→co-whites / co-ways（b033、b034）；ρ_P→"low peak notes"、weights→whites（b031）。
  - 关键否定/归属被吞或错配：**H_ct^i(G;F⊗π)≠{0}** 被转成 "this guy is zero"（b008，若照 raw 会把临界次数定义读反）；"This is not my own result" 的 not 丢失（b010）；底页 (Blanc) 的等式被说成 "Franke proved this"（b017）；支配特征标配对 ≥0 被转成 negative（b021）；"So we get such an equality" 被转成 inequality（b037）。这些均据底页/上下文轻校并在 `uncertainty` 逐条注明，不回写成讲者逐字。
- **confidence 分布**：high 4 块（b009、b013、b014、b033），medium 35 块，**low 4 块：b024、b040、b041、b042**。b024（局部定理证明计算段）ASR 在约 1560 s 前后连续输出二十余个 "a"，无法还原，只保留可辨骨架并标〔?〕；b040–b042 为 45:29 之后问答，提问者的话几乎未被转写，只捕到讲者零碎答话、多次 yes 与残句，不能重建问题全文。b043 也有问答残句但字面清楚，给 medium。另有不少 medium 块内的局部词标〔?〕（如 b003 的 Gadman、b006 的 Zheng Yang、b016 as I look and tell you、b020 all zero representations、b031 localized light、b035 translation by G、b038 A-bar-two、b042 Yier）。
- 英文块内 `[?…]` 表示不确定读音/补语；中文 `〔?…〕`/`〔听写不清：…〕` 与之一致。凡正式公式在笔记出现，均以官方 PDF 目核为准，不把 ASR 的破碎句子包装成定理证明。

## ④ 对公开材料与官方 PDF 的实际使用

- 对 `D:\endo_work\ref\sun.pdf`：先用 `pdftotext -layout -enc UTF-8` 分 34 页阅读结构与文字，再把其中 **14 页（5, 7, 9, 10, 21, 22, 25, 26, 28, 29, 30, 31, 32, 33）以 110 dpi 渲染到本地 `_local/refpages/` 目视核对符号**。讲记中实际照排的公式限于这些核过的页：
  - 第 5 页典范映射 F^Γ⊗H_ct^i(G;C)=H_ct^i(G;F^Γ)→H_ct^i(Γ;F^Γ)→H^i(Γ;F) 与 H_ct^i(G;C)=Hom_K(∧^i(g_C/k_C),C)（对应 b005–b006，锚点 00:03:54、00:04:50）；
  - 第 7 页整体定理与 r_G 定义（b008–b009，锚点 00:06:46、00:07:40）；
  - 第 9、10 页 SU(m,n) 与 SL_n(R) 两个例子的界（b010–b012，锚点 00:08:49、00:09:38、00:10:40）；
  - 第 21、22 页局部定理、支配正特征标配对（b019–b022，锚点 00:19:10、00:21:44）；
  - 第 25、26 页自守形式的直极限、Franke 定理及 G(R) 注（b026–b028，锚点 00:27:45、00:29:17、00:30:17）；
  - 第 30–33 页滤过 A(G)[≤t]、A(G)[<t]、分次商、Franke 分级公式与整体证明四步（b033–b039，锚点 00:35:38、00:36:38、00:37:42、00:39:35、00:40:29、00:42:12、00:43:51）。
- 第 28 页作用公式 (a·φ)(x):=a^{−ρ_P}φ(ax) 与式 (1) 广义特征空间分解用于背景说明；第 29 页 Langlands 分解式的并集/闭包字形较密，只在笔记用文字描述并写最终的支配部分映射，不硬排不确定的上横线细节。第 23 页仅印 "Proof: Case by case analysis of the root systems."，Kostant 定理、正规化诱导移位等来自讲者口述，已在正文明确标注是口述或听写不清，不写成底页公式。
- `D:\endo_work\ref\tony.pdf` 是 **Tony Feng 的同题/同活动报告官方 notes，不是本场 Binyong Sun 的白板逐字稿，也不是本场讲义**；本条目未用它作公式或引文底本（只在施工单说明中提及）。摘要册 `wk1.pdf` 只用于来源链与摘要。
- 没有把 `sun.pdf` 页图、整页 pdftotext 文本或任何视频帧写入 `source/`、`notes/`、`README`；`_local/refpages/` 仅本地核对用，已由 `.gitignore` 排除。

## ⑤ B 级边界与请复核者注意

- 本交付为 **B（可用待校，未达 A）**：ASR 为 large-v3 输出，未逐句回听；时间戳为模型输出，允许秒级误差；`en` 为透明轻校、`zh` 为逐块忠实翻译，不是经过母语数学审校的定稿。
- 讲记公式与记号逐处对照了官方 PDF 所列页，但**没有**逐符号对照每一帧实际投影，也没有系统抽核 ≥30 处公式；不能声称"已验证全部数学"或"逐页逐公式核实"。官方 PDF 与录像实际放映可能有动画/重访/版式微差；凡录像候选与 PDF 页码的对应只写到可目核的主题页级。
- 主要不确定处：问答段（b040–b043）的提问内容缺失、b024 整段计算崩溃；b017 的 attribution（Blanc 对 Franke）虽按底页，但仍应回听；b010 的 SL_n(R)、n−1 与 not my own result 是据上下文/底页推断；b021 的 nonnegative 是据第 22 页纠正被吞的 non；b003 的 Gadman、b006 的 Zheng、b038 的 A-bar-two、b042 的 Yier 等未擅自"正名"。整理者按/补充解释在讲记中均以"整理者按："开始，与原讲者引文分开。
- 引用前请回原录像/官方 PDF；若发现误听或误译，以时间锚点定位到 `source/VLN-016_en_zh.jsonl` 的块并同时更新 `corrections.tsv`（由 export 重新生成）。
