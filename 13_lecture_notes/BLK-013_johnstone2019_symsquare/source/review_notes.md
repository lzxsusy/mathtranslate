# BLK-013 审阅与可信度说明（review notes）

> Daniel Johnstone（University of Minnesota, USA），*On the stable transfer factor for the symmetric square lifting from GL2 to GL3*，IMS–NUS“Mini Courses on the Langlands Program: Endoscopy and Beyond”，2019-01-02；Bilibili `BV1Dv411y76y` p=4（cid 232522899），页面时长 4046 s（实测约 4045.66 s）。**质量等级 B（可用待校，未达 A）。**

## 1. 来源链

- **公开存档周表/摘要册**：IMS–NUS 存档的“Mini Courses on the Langlands Program: Endoscopy and Beyond”（2018-12-17 至 2019-01-04）第一周资料。摘要册文本页脚为“Updated as of 2 January 2019 / Abstracts 5 of 8”，第 5 页有
  “On the stable transfer factor for the symmetric square lifting from GL2 to GL3”，作者 Daniel Johnstone，University of Minnesota, USA；摘要为
  “I will discuss work in progress towards an explicit computation of the stable transfer factor for the symmetric square lifting from GL2(F) to GL3(F) for F a p-adic field. This is joint work with Zhilin Luo.”
  本机只读文本位于 `C:\Users\admin\Downloads\_endo_wk1.txt`（第 5 页附近）；任务消息给出的报告日期为 **2019-01-02**，排程 **10:15–11:15**。摘要明确是 *work in progress*，不能把任何“最终公式”冒充已发表的定理。
- **录像**：Bilibili `BV1Dv411y76y` 第 4 P，cid 232522899。平台上传日 **2020-09-05** 只是转载/上传日期，**不是**报告日期。页面时长 4046 s = 01:07:26；本地 `_local/media/p04.mp4` 实测约 4045.66 s（`paths.DURATION_SECONDS = 4046`）。本文所有 `[t=hh:mm:ss]` 都相对这一 P 的起点（00:00:00 为录像开头），不是墙上时钟。
- **公开讲义**：没有查到公开 slides/板书照片/会议笔记。公开材料只有存档摘要/周表，故本条目完全按规程 §1.1 的 BLK 路线：**large-v3 ASR 为主要底本，白板帧只作形态判定与极少量清楚板书的旁证**。

## 2. 形态目检（10 张已有帧 + 只裁不增的局部放大）

主智能体预抽的 `_local/frames/probe/p04_*.jpg` 共 10 张，我逐一用图像阅读看了：**0002、0030、0150、0600、1200、1800、2400、3000、3600、3900 s**。没有用 `probe.py` 再加新时刻；只用 Pillow 把既有帧的清楚区域放大/略增对比度存入 `_local/frames/crops/` 以辅助辨读，未入库。

- **0002 s**：白板还空着，讲者抱着一叠纸从讲台前走过；机位为报告厅平视。**0030 s**：已写出标题 “Some Stable Transfer Factors”，下一行可见 “F nonarch. local field” 正在写；笔色蓝、字迹细。可见是**实体白板手写，没有投影幕/幻灯片**。
- **0150 s**：镜头偏到报告厅一侧，板面只露一部分，讲者遮挡中段；能辨到 `GL`、`L-parameters` 一类字样，顶端括号内的姓氏/年份读不准，**不作原话引用**。
- **0600 s**：镜头较正，板面分左右两块。左块有 “Theorem …” 标题与一个大积分式（含 `χ_G(g)`、`ψ(t^{-1})`、`dt` 形），右块顶端可见 “Langlands (S&T 2013)” 字样（括号内缩写并不清楚）；下面可辨 “Seek a distribution K on G × H …”，以及关系 `χ^H ↦ χ^G` 和 `χ^G(g) = ∫_H K(g,h) χ^H(h) dh` 的轮廓。讲者身体挡住左块下部。
- **1200 s**：镜头转到另一段板面。顶端可辨 “Theorem (J, 2017)”（括号内字母读作 J 但不够清楚），下面是一行带 `q` 的幂、`C_T`、`D_G(g)` 与一个求和的较长公式；讲者背对镜头正在写字，遮住左半，不能逐符号核读。
- **1800 s**：近景，左块公式被讲者遮挡，右块可辨 “Characters of G”、“(Howe, 1970s)”、“ψ ∈ T(F)”、“ψ ↦ Π_ψ”等字样；中间有 `Tr`、迹比值一类式子，笔迹浅。
- **2400 s**：顶端标题近似 “Character Formula (Adler–DeBacker–Spice)”（姓氏连写，读法有不确定），下方是 `χ_π(g) = …` 的长公式，含 `D_G(g)`、`E`、`Π`、`log` 等记号；右块可辨 “n = ℓ prime”、“we can only have ψ = ψ_0·ψ_1”、“= GL_2, G^0 = T”。讲者在前景走过，挡住右下。
- **3000 s**：左块较清楚：“… obtained by parabolic induction from a representation of the Levi M = GL(1) × GL(2) ⊂ GL(3)”；下方可见 `η_ψ = ψ ⊗ Π_{ψ^2}` 形（下标/上标未全核）。右块较清楚：“First work of Van Dijk, 1972 / The character of Π_ψ may be computed via …”。头挡住部分公式。
- **3600 s**：镜头向左移且略糊，讲者在写一个带两个积分与核 `K(g,t)` 的长式子；只能确认“又在写一个长积分公式”，不转录。
- **3900 s**：镜头清楚，可辨 “To compute K(g,h) we want to do some sort of Fourier inversion”；下面有分块矩阵 `g = (λ, m)`（λ 属 GL1、m 属 GL2 形）、积分号与 `D_H(g^w)/D_G(g^w)` 的比值、求和下标含 `E/F quadratic` 等；讲者面向镜头，胸口以下挡住下缘。

**形态结论**：单机位、白板、顶灯在板面上方反光、字细且浅、镜头时常摇摄/放大、讲者站位与背影遮挡明显。可辨的是标题、人名年份与讨论对象层面；绝大多数具体公式（指标、上下标、求和范围、归一化常数）在此画质下不能可靠核读。因此讲记公式以 ASR 中明确读出的文字为准，白板只作旁证并显式标不确定。

## 3. ASR 质量观察（据最终 large-v3 raw 逐块校译时记录）

本场的原始底本是 faster-whisper **large-v3**（CUDA float16，1200 s 分块，VAD 500 ms；主智能体统一调度，本条目不自行启动 ASR）输出。交付前观察并记录如下（详见 `source/BLK-013_en_zh.jsonl` 的 `uncertainty`、`confidence` 与由 `export_corpus.py` 导出的 `corrections.tsv`）：

- **等待与落盘**：p04 起初与另一路非本批任务争用 GPU，曾延迟并数次重启；主智能体清空 GPU 后以正常 large-v3 独占续跑，日志出现 **`DONE p04`**，最终 raw 为 **124 段、6692 词、0.88–4041.07 s**。此时才把完整版同步到 `_local/asr/` 并重跑 `python tools/segment.py 45 72`，得到 **55 块**（`asr_segments` 合计 124）；未用半截 ASR 定稿。块间有少量 2–3 s 的自然停顿/插话间隙，块内 `en_raw` 为原始段逐字拼接。
- **声学/口语难点**：讲者语速中等、吐字大体清楚，普通叙述段（背景、定义、问答回应）常连续 45–100 s 可读；难点集中在三类：①边写板书边低声说的长公式——上下标、求和范围、判别式/指数只听得到口语描述（b009、b016、b027–b028、b033、b041、b045、b048–b050）；②专名/术语的英文发音被模型按常用词误写；③现场听众提问未被麦克风收清，只留下讲者的回应（b010、b014、b017、b031–b032、b037、b047、b051–b054）。
- **实际看到的高频误听与处理**：`Mellon`→Mellin；`supercuspal / supercustable / super-cuspital / super-custodial / supracospital`→supercuspidal；`How / house / Your how`→Howe（`factorization` 同）；`of U / use construction / JKU`→Yu / Yu's construction / J.-K. Yu；`Pateski-Shapiro`→Piatetski-Shapiro；`Levy`→Levi；`no-potent`→nilpotent；`Brouhaha-Tits`→Bruhat–Tits；`Van Dyck`→Van Dijk；`sim squared / Sim squared`→symmetric square / Sym²；`supercuspital characters`一处讲者口误随即改口为 representations，按口语保留；`commutation`（b051）据上下文校为 computation 并在该块 uncertainty 说明。`SLL / GLL / GLN` 按 SL_L、GL_L、GL_N 归一；`pi sub psi / capital Pi psi / eta psi` 等按 π_ψ、Π_ψ、η_ψ 归一。以上每处修正只落在同一块的 `en`，不跨块搬句，`en_raw` 一字未改。
- **保留疑点、不猜定的例子**：`Steinberg Hitchin bases`（另处作 `Steinberg kitchen base(s)`，所指是基、簇还是别的无法确认，只统一写法）；`vial set / vial elements`（b041、b046，疑为 Weyl 集或专用集合，未猜定）；`sine of T`、`field E times`（b009，疑为 sign/ε_T/E^× 等）；`sine term`（b018，疑 sign term）；`chi-sci`（b012，疑 χ_ψ）；`T-E, D-E-psi`（b048）；`K_e`、`ψ²(T_1)` 还是 `ψ(T_1²)`（b050）；`G_d … at G_1`（b031）；`Tasho`（只出现名，未补全姓氏）；`Ke` 等。此类一律保留可疑原词、加 `[?]` 或写入 `uncertainty`，不据摘要脑补。
- **低置信块与分布**：55 块中 `confidence` 为 **high 10、medium 37、low 8**。low 为 **b009、b017、b027、b028、b041、b045、b048、b049**（公式密集、口语句法崩坏、或转写中出现明显幻听/未完成句）。high 为 b001、b006、b008、b013、b034、b036、b039、b040、b044、b055（均为定义/背景/明确结论或简短致歉，口语清楚、术语普通）；其余 medium。每块的 `uncertainty` 写该块实际可疑词、被归一的口语记号或听不清处，不为填空。
- **明显幻听一处**：b017 末尾 “Thank you for watching. See you next time.” 是 Whisper 常见的片尾套话，出现在讲者公式被打断、听众插话附近，**高度疑为静音/噪声幻听，不是讲者真话**；它在 `en_raw` 中逐字保留；主智能体质检已从 `en`/`zh` 删除该幻听片段（uncertainty 说明），避免把未说过的致谢当作译文入语料。b007 “So Lei talked…” 的 `Lei` 也无法确认是前一位报告人、笔名还是误听，保留 `[?]`。
- **结构性限制**：ASR 不保留停顿、重音与自我更正的完整语境，时间戳为模型估计而非强制对齐；本稿**未逐句回听**，英文 `en` 是透明轻校层而非重新听写，中文 `zh` 只对应本块 `en`，不把相邻块的句子搬进来；`en_raw` 的原始 JSON/SRT 只在 `_local/asr/`。

## 4. 对公开材料的使用

- 只用了存档摘要/周表：确认讲者、机构、题名、日期、时长、合作者 **Zhilin Luo**、以及“work in progress toward explicit computation … stable transfer factor for symmetric square lifting GL2(F) → GL3(F), F p-adic”。这些事实只用于元数据与导读背景，**不**用来补写录音里没说的具体公式/定理。
- 未使用任何同题论文、他人讲义或外部综述作为本场内容的依据；没有公开 slides 可对照。白板标题里的“Langlands (S&T 2013)”“Howe 1970s”“Van Dijk 1972”“Adler–DeBacker–Spice”等只是帧上可辨文字的暂读，不等于整理者已核对过这些文献，也不进入已证实的引文。
- 术语表 `terms.tsv`：T 编号均经 `01_corpus_zh/数语规范/TERMS.tsv` 核实存在且中文列一致；仓内没有的（对称平方提升、稳定转移因子、轨道积分、扭曲轨道积分、稳定共轭、特征标展开、Harish-Chandra 特征标等）写 `本条目新增`，未编造 T 号。

## 5. B 级边界（重要）

- **未逐句回听**原始视频：ASR 的漏词、误听、错人名、把数学符号念法转成怪词，可能原样留在 `en_raw`，轻校也可能校错；`zh` 是基于轻校英文的翻译，可能有误。引用前请回原录像对应 `[t=hh:mm:ss]`。
- **未系统逐符号核验白板公式**：白板字浅、反光、镜头移动、讲者遮挡；讲记中不写不确定的长公式，少量引用的式子也标明是据 ASR/帧的暂读，不能当定理的严格陈述或文献引用。
- 这是“AI 读一遍 + 自动闸门通过”的 **B 级候选稿**，不是 A 级已核定稿，也不是讲者审定的讲义；数学内容可能错、术语可能不地道、时间轴划分是整理者判断。
- 复核方式：按讲记中的 `[t=hh:mm:ss]` 回到 `BV1Dv411y76y` p=4 原录像，对照 `source/BLK-013_en_zh.jsonl` 的 `en_raw/en/zh/uncertainty`、`confidence`，本地 `_local/asr/p04_v3.json` 的原始分段与 `_local/frames/probe/`（仅本地）的审阅帧；发现误听请在仓内 `corrections.tsv` 流程中另行登记。
