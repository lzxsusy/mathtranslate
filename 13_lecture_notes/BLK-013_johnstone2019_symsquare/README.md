# BLK-013 · Daniel Johnstone · On the stable transfer factor for the symmetric square lifting from GL2 to GL3

**质量等级 B（可用待校，未达 A）。** 这是 IMS–NUS“Mini Courses on the Langlands Program: Endoscopy and Beyond”（2018-12-17 至 2019-01-04）中 Daniel Johnstone（University of Minnesota, USA；公开摘要注明 joint work with **Zhilin Luo**）于 **2019-01-02** 所作约一小时**白板报告**的中文讲记与逐块英中语料。报告问的是：从 $\mathrm{GL}_2(F)$ 到 $\mathrm{GL}_3(F)$（$F$ 为 $p$ 进域）的对称平方提升，其稳定转移因子能否显式计算？据录音，讲者先解释所谓稳定转移因子是一个实现稳定特征标（对偶地稳定轨道积分）转移的分布，并以 Gelfand–Graev 的 $\mathrm{SL}_2$、极大椭圆环面情形为例，说明它可由环面特征标的 Mellin 变换与 Fourier 反演得到；再介绍他在博士论文中对 $G=\mathrm{SL}_L$（$L$ 为奇素数）、$H$ 为极大椭圆非分歧环面的类似计算，以及为写出超尖特征标所需的 Howe 分解、Yu 构造和 Adler–DeBacker–Spice 特征标公式。报告后段转述他与 Zhilin Luo 的进行中合作：取 $H=\mathrm{GL}_2$、$G=\mathrm{GL}_3$，$L$ 群之间是对称平方映射；$\mathrm{GL}_2$ 的超尖 $\pi_\psi$ 被送到由 Levi $M=\mathrm{GL}_1\times\mathrm{GL}_2$ 抛物诱导出的容许表示 $\Pi_\psi$。讲者借 Van Dijk（1972）的旧公式把 $\Pi_\psi$ 的特征标化归到已完全理解的 $\mathrm{GL}_2$ 特征标理论，再利用超尖离散谱上的特征标正交性作 Fourier 反演，把待求核的一部分写成旧核的正则化卷积。讲者反复强调：这**只是核的一大块，远非完整核或完整答案**；其他谱部分、形式操作的理由与非稳定/内窥一侧均未在本场处理，目前也不知道任何具体例子。原始录像为 Bilibili `BV1Dv411y76y` p=4（cid 232522899），页面时长 4046 s = 01:07:26；全部细节以本目录的 `source/` 与编译讲记为准，引用前请回原录像。

## 元数据卡

| 字段 | 内容 |
| --- | --- |
| id | BLK-013（白板报告 BLK- 路线；`13_lecture_notes` 条目） |
| 题名 | On the stable transfer factor for the symmetric square lifting from GL2 to GL3（从 GL2 到 GL3 的对称平方提升：稳定转移因子） |
| 讲者/机构 | Daniel Johnstone，University of Minnesota, USA；公开摘要注明 joint work with Zhilin Luo |
| 场合 | IMS–NUS, Mini Courses on the Langlands Program: Endoscopy and Beyond（第一周） |
| 日期 | 2019-01-02（排程 10:15–11:15；存档摘要册更新至 2019-01-02；Bilibili 上传日 2020-09-05 不是报告日） |
| 来源 | Bilibili `BV1Dv411y76y` p=4，cid 232522899；公开存档摘要册 wk1 第 5 页；无公开 slides/讲义 |
| 时长 | 01:07:26（4046 s；本地视频实测约 4045.66 s；ASR 原始段覆盖 0.88–4041.07 s） |
| 讲义规模 | 白板报告，无幻灯片；只审阅 10 张既有帧（不逐页转写）；原始 ASR 124 段 → **55 块**；**14** 个时间轴主题；**48** 条术语；讲记 PDF **14 页** |
| 语言 | 音轨英语；白板英语；讲记中文；JSONL 保留 `en_raw`/`en`/`zh` 三层 |
| 提取日期 | 2026-12-18 |
| 工具链 | PyAV 读流 → faster-whisper large-v3（CUDA float16，1200 s 分块，VAD 500 ms）→ `tools/segment.py 45 72` → 逐块轻校英/中译 → XeLaTeX/ctexart 三遍 |
| 质量等级 | **B（可用待校，未达 A）**：ASR large-v3 草稿 + 上下文轻校英文 + 中译；未逐句回听，未系统逐符号核板书 |
| 权利 | 自产讲记、术语、时间轴、校译、脚本按仓内 A 类自产口径（可 CC BY 4.0）；讲者原话/板书事实归讲者，引用带时间锚点；原始录像、音频、帧、模型权重只在 `_local/`（gitignore），不入库；帧图不转载、无公开 slides |
| 复核 | 2026-12-18，AI 据 large-v3 逐块校译并通读；目检 10 帧并只放大既有帧局部；`source/metadata.json` 已由主智能体生成；最终自动闸门 `source/verification.txt` 为 **PASS（810 checks）**；B 级边界见下 |

> 说明：`source/metadata.json` 已由主智能体生成。最终复跑 `python tools/verify_delivery.py --write-report` 结果为 **PASS（810 checks，exit 0）**，全部校验项通过；报告见 `source/verification.txt`，概览见下方“自检与复核”。

## 产物清单

| 路径 | 内容 | 规模/状态 |
| --- | --- | --- |
| `notes/BLK-013_中译讲记_v1.pdf` | 编译好的中文讲记（14 页） | 与 `main.pdf` 同源；XeLaTeX 三遍；0 error、0 Overfull、0 Missing character |
| `notes/main.tex` | 讲记源码（ctexart，八节齐全，六个 `\subsection` 主题小节） | 约 56 KB，已编译 |
| `source/BLK-013_en_zh.jsonl` | 唯一底稿：每块 `en_raw`（未改）/`en`（轻校）/`zh`（中译）/`section`/`kind`/`cards`/`confidence`/`uncertainty`/`source_tier` | **55** 块、**124** 段 asr_segments；high 10 / medium 37 / low 8 |
| `source/BLK-013_en_zh.md` | 人读版：raw / en / zh 三层对照 | 由 `export_corpus.py` 导出 |
| `source/BLK-013_zh_全译.md` | 按块中文全译（与 JSONL 对应） | 由 `export_corpus.py` 导出 |
| `source/timeline.jsonl` | 14 个主题，连续覆盖 0–4046 s；字段 seq/t0/t1/t0_str/t1_str/kind/title/gist/cite | **14** 段 |
| `source/notes_map.tsv` | 每个时间轴主题所辖块（由 timeline 与块区间导出） | 14 行数据 + 表头 |
| `source/terms.tsv` | 真 TAB、UTF-8 无 BOM；表头 `en\tzh\tterm_id\tnote` | **48** 条；25 条用仓内已核 T 编号，其余 `本条目新增` |
| `source/corrections.tsv` | 所有 `en` 与 `en_raw` 不同的块（`export_corpus.py` 生成） | **50** 行数据 + 表头 |
| `source/review_notes.md` | 来源链、形态目检、ASR 质量与实际疑点、公开材料使用、B 级边界 | 约 12 KB |
| `source/metadata.json` | 条目元数据（主智能体最终版本） | 已生成；统计 blocks 55、asr_segments 124、timeline 14、terms 48、pdf_pages 14 |
| `source/verification.txt` | `verify_delivery.py --write-report` 报告 | 见下 |
| `tools/` | 主智能体预置脚本（`paths/fetch/asr/segment/probe/export_corpus/verify_delivery` 等），本条目**未改** | 可复制命令见 `tools/README.md` |
| `_local/` | 原始媒体、ASR raw/中间件、审阅帧、裁剪放大、作者过程文件（均 gitignore） | **不入库** |

## 自检与复核

- 在条目根目录（默认 `_local` 含 asr/media）实际运行了：`python tools/segment.py 45 72`（最终完整 raw → 55 blocks / 124 segments）；`python tools/export_corpus.py`（exit 0，导出 55 blocks、14 timeline themes）；`python tools/verify_delivery.py --write-report`。主智能体已写入 `source/metadata.json` 并最终复跑：**PASS（810 checks，exit 0）**，报告见 `source/verification.txt`。核对统计一致：blocks 55、asr_segments 124、原始 raw 124 段/6692 词、timeline 14、terms 48、PDF 14 页、anchors 55、changed 50、low 8；无失败项，无占位或泄漏。
- 英文轻校与原文对齐：本人合并脚本对 55 块逐块做了与交付闸门相同的 token 序列相似度（≥0.68）与长度比（0.70–1.30）自检，无 WARN；`en_raw` 经 `verify_delivery.py` 的「verbatim concatenation of raw ASR segments」逐段验证通过；`zh` 每块非空、每块均含足量中文，且只译本块 `en`。
- LaTeX：在 `notes/` 连续运行 `xelatex -interaction=nonstopmode -halt-on-error main.tex` 三遍，exit 0；`main.log` 中 0 error、0 Overfull、0 Missing character、无 Undefined control、引用解析；`pdfinfo` 报 **Pages: 14**；`pdftotext -layout` 文本约 34k 字符、其中汉字约 11.5k，未检出 TeX 命令/裸 `_{}`/`^{}`/`\textasciitilde` 等泄漏、无替换符/tofu、无占位字样；八节标题关键词均在 PDF 文本中。`\tv` 去重后 **55** 个、全部落在 0–4046 s（恰覆盖每块起点）；`quote` 环境 8 处；6 个 `\subsection` 每节均有“本节要回答的问题”和“这一节留下的东西”。
- 目检渲染：用 `latex_look` 亲看了 PDF 第 1 页（封面/元数据不越界、中文正常）、第 11 页（术语 longtable，数学均在 `$...$`，无源码泄漏）、第 13 页（时间轴 longtable 与方法节开头），并用 `pdftotext` 抽查全部页的标题与泄漏。曾发现表格宽出 7.55 pt 的 Overfull，已缩列宽并重编译三遍后通过日志检查；只余 Underfull 警告（不影响闸门）。
- 白板：亲看 10 张预抽帧（0002/0030/0150/0600/1200/1800/2400/3000/3600/3900 s）并只对既有帧作局部放大，结论写在 `source/review_notes.md` §2。未用画面识别冒充逐页转写，不把读音/摘要猜出的长公式当板书原文；少量板面文字仅作旁证并标明暂读。低置信块 b009、b017、b027、b028、b041、b045、b048、b049 的 `uncertainty` 具体列出疑点。
- **B 级边界**：未逐句回听原始音轨；未系统逐符号核验板书公式；英文轻校与中文翻译可能错；主题切分/导读/引文中译是整理者判断；b017 末尾原 ASR 的"Thank you for watching. See you next time."高度疑为 Whisper 片尾幻听：`en_raw` 逐字保留，主智能体质检已从 `en`/`zh` 删除该幻听片段并在 uncertainty 说明。本稿是"AI 读一遍 + 自动闸门通过"的 B 级候选，引用前须回原录像对应 `[t=hh:mm:ss]`；A 级所需当事人回看抽核 ≥5 处板书等条件未做。

## 复现

在条目目录（`13_lecture_notes/BLK-013_johnstone2019_symsquare`）下按 `tools/README.md` 的顺序可重跑：`python tools/fetch.py` → `python tools/probe.py`（只写 `_local/frames/probe/`）→ `python tools/asr.py`（large-v3，写 `_local/asr/`；本条目实际由主智能体统一调度）→ `python tools/segment.py 45 72` → 用 `source/BLK-013_en_zh.jsonl` 从事先的作者记录复现 `en/zh` 等编辑层（编辑层为 AI 人工逐块撰写，非自动机翻）→ `python tools/export_corpus.py` → `cd notes && xelatex -interaction=nonstopmode -halt-on-error main.tex`（连续三次）→ `python tools/verify_delivery.py --write-report`。脚本只使用相对路径/环境变量，不含本机绝对路径；原始媒体、ASR raw、帧、模型只在 `_local/`，该目录已在 `.gitignore` 排除；`source/metadata.json` 已由主智能体写入最终版本。

## 引用与权利

- 自产部分（中文讲记、术语表、时间轴、校译、脚本）按仓库规则可 CC BY 4.0。讲者的原话、题名、白板文字与数学内容的事实归讲者 Daniel Johnstone（并注明 joint work with Zhilin Luo）；本条目只作带时间锚点的引用、转述与整理，不是讲者授权或审定的版本。
- 录像来自 Bilibili 用户转载 `BV1Dv411y76y` p=4；公开存档摘要来自 IMS–NUS 周表。原始视频、音频、审阅帧及其裁剪、原始 ASR 草稿与模型权重均**不入库**、不转载；本目录不含任何帧图片。若权利人要求撤下，按仓库 playbook §9 处理。
- 引用本笔记时请同时标明 **质量等级 B（可用待校）** 与时间锚点，并回原录像核对；不要把它当作已核定的 A 级来源或论文引用。
