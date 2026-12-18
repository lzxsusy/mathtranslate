# BLK-011 复核笔记（review_notes）

条目：`BLK-011_feng2018_basechange` · Tony Feng, Stanford University · *A base change fundamental lemma via the geometry of shtukas* · IMS–NUS 2018-12-26 · Bilibili `BV1Dv411y76y` p=1（cid 232518225）· 页面时长 3945 s=01:05:45（实测音轨约 3944.33 s）· 形态 BLK（白板报告）· **质量等级 B（可用待校，未达 A）**。

## ① 来源链与日期

- **报告日**：2018-12-26，据 IMS–NUS 存档周表（`wk1.html` 对应周表）：活动 “Mini Courses on the Langlands Program: Endoscopy and Beyond”，2018-12-17 至 2019-01-04；Tony Feng 的报告排在 2018-12-26 14:00–15:00。
- **摘要**：摘要册 `_endo_wk1.txt` / `wk1.pdf` 第 4 页（Updated as of 2 January 2019），题名同录像，讲者标 Stanford University, USA；摘要说要用 shtukas 模空间的群上同调比较给出函数域上基变换基本引理的几何方法，想法基于 Ngô Bao Châu，并承诺引入 shtukas 模空间。摘要只有一段，不是讲义。
- **来源与上传日**：公开录像来自 Bilibili `BV1Dv411y76y` 的第 1 P，cid 232518225，页面显示时长 01:05:45。平台上传日 **2020-09-05 是存档/上传日期，不是报告日**；报告日以存档周表为准。讲者开场还说自己为报告写了 notes、也许很快会在网上公布（t≈00:00:01），这与公开的 `tony.pdf` 相符，但该 notes 是**同题综述笔记**，不是本场逐字稿。
- **官方同题 notes**：存档 PDF 11 页，题名与报告相同，目录四节：1 Automorphic forms over function fields；2 The base change fundamental lemma；3 Ideas of the proof；4 The parahoric case；PDF 生成日为 2018-12-25（报告前一天）。它写成完整的数学综述，有精确的对偶与指标，**只作术语、人名、标准陈述的核对**（详见 ④）。

## ② 形态目检（白板报告 BLK）

全程单一机位拍摄实体白板，讲者用深色马克笔手写；没有投影幕、幻灯片或电子讲义页入画。讲者常挡住白板中部，机位随人移动，白板左/右缘时而出画，笔迹整体偏浅偏小。因此按施工单 §1.1 走 BLK 路线：ASR 是主底本，只抽看已有 10 个审阅时刻帧中的 9 帧（12/18 现场 `read_image` 查看），不逐格抽帧、不逐页转写、不猜不清公式。看到的时间点与可辨内容：

- `p01_0001.jpg`（t≈00:00:01）：白板空白，讲者站讲台，无投影设备；判形态。
- `p01_0150.jpg`（t≈00:02:30）：左上标题 “I. Evolution of automorphic forms”；经典情形 $G(\mathbb Q)\backslash G(\mathbb A_{\mathbb Q})/\prod_p G(\mathbb Z_p)$ 与函数域 $G(F)\backslash G(\mathbb A_F)/\prod_{v\in|X|}G(\mathcal O_v)$，旁注 “completed local ring at $v$”。这是本场白板最清楚的一帧，也只摘录关键词与记号。
- `p01_0600.jpg`（t≈00:10:00）：中上 “…uli of shtukas”（左缘略裁，读作 moduli of shtukas）、 “as discrete groupoids”、“zeros/poles at $v\in X$”；公式被讲者手臂部分遮挡。
- `p01_1200.jpg`（t≈00:20:00）：左侧 “Function-field”、$[G]=\mathrm{Sht}_G^0\to\mathrm{Sht}_G^\mu$ 示意、“aut. forms”、“higher aut. forms”；中部被遮挡。此处白板内容落后于口播（口播已在基本引理一句），说明不能把同一时刻的画面当作该时刻口播的逐字对照。
- `p01_1800.jpg`（t≈00:30:00）：右侧标题 “III Base change FL”、“Idea: FL provide ‘exch…’”（右缘出画）、“$F_v$ = local field”、$\gamma\in G(F_v)$、$G_\gamma$、$\mathcal O_\gamma(f)=\int\cdots$ 开头；积分符号其余部分出画，未据白板补全公式。白板写的是 III，说明讲者板书时另有 I、II 等大纲段号，但不能据此重建现场全部编号。
- `p01_2400.jpg`（t≈00:40:00）：中上 “Claim*” 与一个迹等式；下半模糊且被手遮，只确认带星号的断言结构。
- `p01_3000.jpg`（t≈00:50:00）：较清楚的 “Claim*” 迹等式；下方有 “L-K” 竖线连接两个求和（一边含 $TO_{\delta\sigma}$、一边含 $\mathcal O_\gamma(b(\cdots))$）；有注记 “factor at $x_0$”、右侧 “$\forall x\in X^{r}_{\mathrm{dist}}\subset X^{r}$”。求和下标与函数括号不全清楚，不逐符号转写。
- `p01_3600.jpg`（t≈01:00:00）：左侧 “can replace $G$ by division algebra”打勾、“true w/ spherical level”；右侧迹等式部分入画。
- `p01_3900.jpg`（t≈01:05:00）：中部 “To get … par, … problematic”、“correct with nearby cycles”与两圈示意；左侧 “local models to under[stand] singularities”与扭结交叉草图；右侧 “Choose models with structure of convolution”。细小括号与下标不清，不据此猜公式。

未查看的帧只有已有的 `p01_0030.jpg`；没有为本条另抽新帧，没有把 `_local/frames` 的图像写入仓库。白板结论只用于：判形态；旁证口播中的标题/关键词如 Claim*、L-K、division algebra、spherical level、nearby cycles、local models、convolution；**不把白板当逐符号公式底本**。讲记中所有数值公式都标明来自同题 notes 的标准陈述或口播的规范化，并明确非板书逐字。

## ③ ASR 质量观察与不确定处

底本为 faster-whisper large-v3（后台 CUDA float16，分 4 个 1200 s 段；日志 `DONE p01 108 segs`，本地 raw 于 2026-12-18 23:19:32 完整后我才运行 `python tools/segment.py 45 72`）。原始 raw 108 段只读不改；按脚本切成 **47 块**，每块 1–3 段，实际块长 45–110 s（单段可长达约 50 s，故实际块长超 72 s 上限的情况不少）。`en_raw` 逐字保留；`en` 是透明轻校，`zh` 是逐块完整中译。`corrections.tsv` 共 46 行（47 块中仅 1 块 en 与 raw 逐字相同），全部改动可回查 raw。

### 实际看到的高频误听与处理

| 类别 | raw 实例 | 轻校/处理 | 把握 |
|---|---|---|---|
| 人名 | Wei / Bayes（Weil 的观察与定理）、Lamont（Laumon）、Shimmer（Shimura）、Kotwitz（Kottwitz）、Kozel（Clozel）、LaBesse（Labesse）、Cutwoods / Cotwist（Kottwitz）、Cosell（Clozel）、go（Ngô）、Hartwitz（？） | 前几项上下文、白板或同题 notes 足以确定，轻校并记 uncertainty；Hartwitz 暂标 Haines 但明确“仅凭录音不能确定”，notes 文献归属只作外侧佐证 | 除 Hartwitz 外较有把握；Hartwitz 低 |
| 数学术语 | holes（poles）、discreet（discrete）、collated（completed）、anamorphisms（endomorphisms）、stock（stalk）、cohates / co-8（co-characters）、hard measures（Haar measures）、applied by（implied by）、scaleless（scalars）、L-K/Langlands-Cutwoods/Cotwist（Langlands–Kottwitz）、a billion varieties（？abelian varieties） | 明显音近且被上下文/同题 notes 支持者轻校；`a billion varieties` 仅据“晶体上同调、Frobenius 线性映射非同构”的上下文猜为 abelian varieties，保留 low 并写入 uncertainty | 明白的轻校有把握；abelian varieties 低 |
| 记号/公式被读成散词 | G of F on G of A；G of OV, G of FV（少一个因子）；G sub delta sigma；TO of the sigma of F；F/G to the R；G^r 缺失；GL-n/GLN；R-fold/mu I/v_i's | 保留口语数学词序，仅做可读规范化；补出的数学内容用方括号或明确记在 uncertainty（如 `is just G^r` 据同题 notes §3.1）；不改 raw | 中；不能保证逐符号 |
| 口语重组 | kind of / sort of / whoops / wait / still on the board, no；so this is the thing which shifts each factor by one（指代循环置换） | 保留语气词与自我修正，中译保留“也许/大致/我不知道”等；个别人称指代加“据上下文” | 中 |
| 问答缺提问 | b039、b046、b047 只有讲者回答或复述，无听众问题原声 | 不虚构提问者；译文按讲者口语原序，注明指代跳跃 | 中/低 |

**confidence 统计（对齐修复并重校后）**：high 4 块（b008、b015、b021、b035），medium 41 块，low 2 块（b010、b020），无全 high。最不确定处：b010 的 “a billion varieties” 及 Frobenius 的准确含义；b020 连续人名串（第二个人名 Hartwitz 不能仅凭录音归属）；b016–b017 扭曲轨道积分公式的上下限与 `FG` 听写；b027–b028 Claim* 的精确 Frobenius/τ₀ 位置（讲者自己说带星号、某些东西未说准，notes 才有精确式）；b032 “V-I and X and V-I” 口语混叠与 `U`→μ；b039–b041 接续半句与问答指代。每块的 uncertainty 栏有具体说明。

### 对齐缺陷的发现与系统修复（重要）

首轮生成后，主智能体质检发现 `en`/`zh` 与固定 raw 块**跨块错位**：作者初稿按较粗的“编辑段落”切分翻译，但 `segment.py` 按 raw 段的实际边界切块，导致若干整句被放到相邻块。收到通知后我没有只修被点名的几行，而是**以固定 `blocks_raw.jsonl` 的 47 个 t_start..t_end 为唯一界标逐块重做**：

- 先对全部 47 块做 token 多重集合与序列比对，发现越界块为：**b015–b017、b022–b026、b028–b032、b034–b035、b038–b041**（其中 b022 是质检未点名但自查发现的：旧 b022 末尾多出下一块 b023 的开头 “The idea is due to Ngô…”；b023 开头又缺该句）。b042 仅首词由 “a sort of” 校回 raw 的 “By sort of”。共 20 个块在 `_local/work/authored_fix.py` 中按 raw 重写覆盖，其余 27 块逐一看过起止内容与差异 opcodes，无需改动。
- 修复原则：每块 `en` 的**第一词与最后一词/半句与 raw 完全相同**（只允许拼写、标点、符号规范化），不把相邻块的整句搬入或搬出；`zh` 严格重译修正后的该块 `en`。例如：b015 现包含 raw 的 “And for the purposes…” 到 “…function field.”；b016 从 “I want to tell you quickly…” 到 “…this is the”；b017 只从 “Orbit of delta…” 到 “…base change function.”；b023 现从 “The idea is due to Ngô…” 起并止于 “…the twisted trace”；b030 从 “And it’s not hard to show…” 到 “…perform this comparison.”；b031 从 “And where that’s gonna come from…” 到 “…isogenies between them, except”；b034 止于 “Okay, so.”；b035 补回旧漏的整段 “Apparently this claim…”；b038 止于 “…things are”；b039 补回旧漏的 “Over the curve…”；b040 止于 “…a dense open subset,”；b041 从 “So let’s just say away from diagonal…” 起。`en_raw`、`t_start`、`t_end`、`frame`、`asr_segments` 一律未动。
- **修复后自动自查统计**（对 `source/BLK-011_en_zh.jsonl` 47 行逐行）：`len(en tokens)/len(raw tokens)` 最小 **0.97**、最大 **1.05**，全部落在 0.85–1.20；raw token 多重集合被 en 覆盖的比例（含改名）最小 **0.92**（b032 清理口语碎片），其余 ≥0.93，绝大多数 ≥0.96；序列相似度 0.92–1.00。起止词逐块打印核对：47 块首尾内容一致（仅大小写/标点/下标规范化）。`corrections.tsv` 现每行是同一块的词级/短语级修改，不再出现整段从邻块搬入搬出的行。详见 `notes/main.tex` §8 与 `source/verification.txt`。

### 讲记锚点同步

对齐修复后重新核对 `notes/main.tex` 全部 `\tv`：63 个不同锚点、135 次出现；凡口播锚点落在块起点附近因四舍五入/0.2 s 小数落在前一块的，统一后移 1 秒进入所引块（例如原 `00:31:09` 引 Ngô 句改为 `00:32:05` 属 b023；原 `00:43:10` 的“所以结论是…”改为 `00:42:09` 属 b030；“归功于 Ngô”由旧 b022 移到 b023 的 `00:32:05`；`00:47:02`/`00:48:19`/`00:55:30`/`00:56:50`/`01:03:06` 等均落入所引块）。白板帧观察时间如 00:30:00、00:40:00、00:50:00、01:00:00、01:05:00 等保留其观察时刻语义，不当口播锚点。时间轴按修正后的块 section 重新生成，16 主题仍连续覆盖 0–3945 s。

## ④ 对公开材料的使用（严格限定）

- **`tony.pdf`（11 页同题 notes）**：只用于（a）核对英文术语、人物名与拼写（Kottwitz、Clozel、Labesse、Haines 等；口播的 Lamont 轻校为 Laumon）；（b）核对标准陈述的形式：轨道积分、扭曲轨道积分、范数、球面基变换公式、Lemma 3.1.1 的循环置换迹恒等式、Claim 3.2.2 的精确迹比较式、Remark 2.1.6/3.2.1；（c）在笔记中明确标注“同题 notes”对照来帮助读者，但不把它当本场口播。讲记里的每个公式段都写了出处标注；没有把 notes 的整句英文当作讲者原话，也没有把 notes 的有序编号当作本场白板编号（白板 t≈00:30:00 写“III Base change FL”，而 notes 是 §2，即编号不同）。
- notes 与本场口播的**差异如实保留**：notes §4.2 讨论 integral models，而本场 ASR 在 parahoric 段没有清楚出现 “integral model” 一词，讲者从紧合性/光滑性直接进入 nearby cycles、节点示意与卷积，笔记不把整模型说成讲者口播；notes 把 p 进结果系统列为 Kottwitz/Clozel/Labesse/Haines，口播的人名串被听写失真，只在 uncertainty 说明对应；notes Claim 3.2.2 给出精确公式，口播自己打星号并说某些东西不准确，笔记把精确式明确标为 notes 对照。
- **摘要册第 4 页**：只核对题名、讲者、机构、活动日期与摘要主题，不从中搬入未在本场出现的定理。

## ⑤ B 级边界（不可越过）

本稿是 **B 级可用待校候选稿**，不是 A 级定稿，不能作为可直接引用的来源。边界：① 未逐句回听音轨，连听写-校读也不是人工听力抽核；② 未做 ≥30 处公式逐符号核对，白板仅 9 帧的关键词旁证，公式以同题 notes 的标准式明确标注对照，可能存有记号/上下标与讲者现场习惯不一致；③ 翻译可能有术语、语气或指代的个别偏差；④ ASR 时间戳为模型输出，不是强制对齐，锚点只保证在该块区间内，不保证到词级；⑤ 问答只有讲者一侧；⑥ 原始媒体、帧、ASR 草稿只在 `_local/`，未提交。引用前请回看录像对应时间点；升 A 需回听抽核、逐符号核对至少 30 处公式/白板摘录，并由他人复核。
