# VLN-016 · Binyong Sun · Low degree cohomologies of congruence groups

**质量等级 B（可用待校，未达 A）。** 本条目是 IMS–NUS“Mini Courses On the Langlands Program: Endoscopy and Beyond”中 Binyong Sun（与中国科学院数学与系统科学研究院，joint work with Jian-Shu Li）于 2019-01-02 所作报告的投影幻灯片（VLN）讲记与英中对照语料。报告问：对实约化群的格 $\Gamma$（整体定理中取同余子群），低次群上同调 $H^i(\Gamma;F)$ 是否由 $G$ 的连续上同调与 $F$ 的 $\Gamma$-不变向量算出？讲者先写出从 $F^\Gamma\otimes H_{\mathrm{ct}}^i(G;\mathbb C)$ 到 $H^i(\Gamma;F)$ 的典范线性映射，再陈述 Li--Sun（2018 预印本）整体定理：当 $i<r_G$ 时它是同构，其中 $r_G$ 是无限维不可约酉表示出现非零连续上同调的最小次数。为解释这个界，报告回顾了连续上同调与光滑上同调的定义（强同态、相对内射、强内射分解；Hochschild--Mostow 与 Blanc 的结果），并陈述关键局部定理：对支配正特征标 $\nu$ 与不可约可酉化 Casselman--Wallach 表示 $\sigma$，$H_{\mathrm{ct}}^i(G;F\otimes\operatorname{Ind}_P^G(\nu\otimes\sigma))$ 在 $i<r_G$ 时消失。讲者以 $SU(m,n)$、$SL_n(\mathbb R)$ 两个例子说明新界优于 Matsushima、Borel 的经典结果，又用 Kostant 定理与根系逐情形分析勾勒局部定理证明。整体定理的证明则借 Franke 定理把群上同调化为自守形式空间的光滑上同调，用 Franke 的增长滤过及分级公式让局部定理逐级消去 $t>0$ 的部分，再用 Eisenstein 级数处理几乎平方可积部分，最后在低次只剩平方可积自守形式并识别为 $F^\Gamma\otimes H_{\mathrm{ct}}^i(G;\mathbb C)$。结尾问答讨论为何假设同余（Franke 定理的阿代尔证明是主要原因，Eisenstein 步骤是否需要同余讲者明说“I'm not sure”）以及余紧情形可取消同余假设、无需 Franke 滤过。全稿为 ASR large-v3 草稿上的透明轻校与逐块中译，未回听、未系统逐符号核对，数学引用前请回原录像与官方讲义。

## 元数据卡

| 字段 | 内容 |
| --- | --- |
| id | `VLN-016`（slug `VLN-016_sun2019_congruence`） |
| 题名 | Low degree cohomologies of congruence groups（同余群的低次上同调） |
| 讲者/机构 | **Binyong Sun**，中国科学院数学与系统科学研究院（Academy of Mathematics and Systems Science, Chinese Academy of Sciences）；题名页注明 joint with **Jian-Shu Li**。不据拼音臆造中文名，语料保留拉丁名 |
| 场合 | Mini Courses On the Langlands Program: Endoscopy and Beyond，IMS–NUS，2018-12-17 至 2019-01-04，Venue: IMS Auditorium |
| 日期 | **2019-01-02（周三）09:00–10:00**，据 IMS 活动存档周表 `wk1.html`；不是 B 站上传日 |
| 来源 | Bilibili `BV1Dv411y76y` **p=3**，cid `232519164`，<https://www.bilibili.com/video/BV1Dv411y76y/?p=3>；平台显示上传日 2020-09-05（再上传日期）。官方存档摘要 `wk1.pdf` 第 6 页与同题讲义 `sun.pdf` 只作核对 |
| 时长 | **00:50:16**（页面 3016 s，实测 3015.853 s） |
| 讲义规模 | 官方同题讲义 `sun.pdf` **34 页**（仅整理者核对）；**实际逐页转录 0 页**（本稿不声称逐页取图/逐页转写）；每秒扫描得幻灯片变化候选 **91** 个（不等于页数），全尺寸抽读 probe 8 帧并通览候选联络表；语料 **43 块 / 16 主题** |
| 语言 | 报告英语；语料 `en_raw`/`en` 英文，`zh` 中文；笔记中文（XeLaTeX + ctexart） |
| 提取日期 | 2026-12-18 |
| 工具链 | PyAV 解码与 `tools/scan_slides.py` 每秒指纹扫描；faster-whisper **large-v3**（batched，3 个 1200 s 分块，95 原始段、约 4486 原始词）；`tools/segment.py 45 72` 切 43 块；上下文+官方 PDF 最小英文轻校并逐块中译；XeLaTeX 三遍；`pdfinfo`/`pdftotext`/自渲染抽看校验 |
| 质量等级 | **B（可用待校，未达 A）**：仅作线索；未回听、未抽核 ≥30 处公式、未做母语数学审校 |
| 权利 | 自产笔记、语料、时间轴与脚本可按 CC BY 4.0 登记；原报告与原讲义、官方 PDF、视频/音轨/截图权利归原权利人，**页图、帧、视频与原始 ASR 草稿不入仓**（只在被忽略的 `_local/`）。引用短句/公式均带时间锚点并署名 |
| 复核 | 2026-12-18，子智能体整理：通读并逐块校译 43 块；官方 `sun.pdf` 通读 34 页结构并渲染目核 14 页公式；抽看最终 PDF 9 页排版；未回听、未逐符号核对每一帧。详见 [`source/review_notes.md`](source/review_notes.md) 与 [`source/verification.txt`](source/verification.txt) |

## 产物清单

| 产物 | 说明 | 实际规模/状态 |
| --- | --- | --- |
| [`notes/VLN-016_notes_zh_v1.pdf`](notes/VLN-016_notes_zh_v1.pdf) | 中文讲记最终命名 PDF（XeLaTeX 三遍；与 `main.pdf` 同步） | **16 页** |
| [`notes/main.tex`](notes/main.tex) | 讲记 LaTeX 源；ctexart；覆盖八个固定专题，主题小节 8 个、`quote` 环境 5 处、去重 `\tv{}` 锚点 41 个（含重复共 63 个） | 16 页编译通过；0 error/Overfull/Missing character |
| [`source/VLN-016_en_zh.jsonl`](source/VLN-016_en_zh.jsonl) | **唯一底稿**：每个 raw 块一行，含 `id,t_start,t_end,frame,en_raw,en,zh,asr_segments,section,kind,cards,confidence,uncertainty,source_tier` | **43 块**，覆盖全部 **95** 个原始 ASR 段；zh 非空 |
| `source/VLN-016_en_zh.md` | `export_corpus.py` 自底稿导出的三层可读对照（raw / en / zh） | 43 块 |
| `source/VLN-016_zh_全译.md` | 导出的中文全译稿（按块，带时间） | 43 块 |
| [`source/timeline.jsonl`](source/timeline.jsonl) | 16 个内容主题，0 s 连续覆盖到 3016 s，`t0_str/t1_str/cite` 与秒数一致 | **16 主题** |
| `source/notes_map.tsv` | 由 timeline 生成的 16 行主题—块映射（每行至少一个 blocks） | 16 行 |
| [`source/terms.tsv`](source/terms.tsv) | 真 TAB、UTF-8 无 BOM；四列 `en\tzh\tterm_id\tnote`；英文 key 唯一 | **43 术语**：17 条匹配仓内 `TERMS.tsv` 的 T 编号，26 条 `本条目新增` |
| `source/corrections.tsv` | `export_corpus.py` 自动列的 `en_raw≠en` 块（含 en_raw/en/uncertainty） | **43 行**（每块至少标点/大小写规范化；实质误听更正逐条可查） |
| [`source/review_notes.md`](source/review_notes.md) | 来源链、形态目检、ASR 误听清单、官方 PDF 使用页、B 级边界、工具 bug 记录 | 约 13 KB |
| `source/verification.txt` | `python tools/verify_delivery.py --write-report` 输出 | 主智能体写入 metadata 并复跑后 **PASS（655 checks）**、退出 0 |
| `source/metadata.json` | 主智能体据实际交付文件生成（来源、时长、统计、权利、B 级边界） | 已生成：43 块 / 95 ASR 段 / 16 主题 / 43 术语 / 16 页 PDF / 41 个去重锚点 |
| `tools/` | `paths.py, fetch.py, asr.py, probe.py, scan_slides.py, segment.py, export_corpus.py, verify_delivery.py, README.md` | 未修改 |

`_local/`（已被 `.gitignore` 排除）保存媒体硬链接、完整 raw ASR `p03_v3.json/.srt/.jsonl`、审阅帧、幻灯片扫描候选与联络表、官方 PDF 的本地核对文本/渲染页、编辑用的 `editorial_*.py` 与构建脚本；均不入仓。

## 自检与复核

- **编译**：在 `notes/` 连续运行 `xelatex -interaction=nonstopmode -halt-on-error main.tex` 三遍，三次退出码均为 0，日志记 `Output written on main.pdf (16 pages)`；`main.log` 无 `!` 错误、无 `Overfull \hbox/\vbox`、无 `Missing character`、无未定义引用或未定义控制序列。最终 PDF 复制为 `notes/VLN-016_notes_zh_v1.pdf`（288510 字节，PDF 头正常）。
- **PDF 文本层抽查**：`pdftotext -layout -enc UTF-8` 抽得约 3.3 万字符、中文字符 **9438** 个、16 个换页；用校验器同款正则查 TeX 命令/原始上下标泄漏（`\\[A-Za-z]{2,}`、`\\[_&%#]`、`[A-Za-z]^\\{`、`[A-Za-z]_\\{` 等）为 **0**；无 U+FFFD/□/TODO。正文只有 `tools/` 文件名与 JSONL 字段名在 `\texttt{}` 中合法地带下划线；术语表、时间轴表格中无裸 `G_k`、`x^{rev}`、`\_` 之类文本。
- **目视抽查**：用 `latex_look` 编译并渲染第 1 页（题名页）；用 `pdftoppm` 100 dpi 渲染并亲自读图检查最终 PDF 的第 **1、2、5、8、9、11、12、13、14** 页，覆盖题名、元数据表、导读与论证线、两个例子/连续上同调、广义特征空间与滤过定义、Franke 分级公式与四步证明、术语表跨页续表、时间轴 longtable 跨页续表。中文正常，公式为数学模式，未见内容相互覆盖或伸出页面；第 14 页起初“序号”列过窄，已加宽列宽并重编译重看。`latex_look` 只报告若干 Underfull（由两端对齐/`\sloppy` 引起），校验器硬闸的 Overfull 为 0。
- **锚点与引文**：`\tv{}` 去重 41 个（远超 ≥12），全部为真实块起点的 `hh:mm:ss` 且 ≤3016 s；8 个 `\subsection` 每节均有至少一个锚点；`quote` 环境 5 个（≥2），引文均标“录音轻校中译”，整理者补注均以 `\zm`（整理者按：）开头。摘要、论证线、主题小节与结论均为自写中文，不复制他条目正文或模板。
- **verify 结果（最终）**：`python tools/export_corpus.py` → `exported 43 blocks; 16 timeline themes`。主智能体写入 `source/metadata.json` 并修正校验器的原始段归属方式后，运行 `python tools/verify_delivery.py --write-report` → **PASS（655 checks）**、退出 0；原样输出见 `source/verification.txt`。子智能体交稿时曾因 metadata 尚未生成报 11 项缺字段，均已随 metadata 生成消除。
- **边界归属（已由主智能体修复）**：旧校验器用闭时间窗归属 raw 段，相邻块共享边界时会把下一块首段重复计入。主智能体把归属改为按每块 `asr_segments` 顺序取原始段、逐块核对 `en_raw` 逐字拼接，并允许 chunk 边界处 ≤1.1 s 的合法收尾裁剪。本条目保留 `_local/work/blocks_raw_untrimmed.jsonl` 原输出；20 个相接块各把 `t_end` 缩短 0.12 s 的本地处理使相邻块不重叠，`en_raw`、`asr_segments`、`t_start`、`frame` 均未改。更新后的校验器已复跑 PASS，并同步到其余条目。
- **B 级边界**：43 块中 confidence high 4 块（b009、b013、b014、b033）、medium 35 块、low 4 块（b024、b040、b041、b042）。b024 的局部定理证明计算段 ASR 连续输出二十余个无意义 “a”，只能保留骨架并标〔?〕；b040–b042 的问答只有讲者零碎答话被转写、提问者语音缺失，不能重建完整问题。ASR 高频误听（cohomologies→homologies、discrete→discursive、sheaf→shift、Casselman–Wallach→Kazuma/Cosmo/Casimir/cosmogonocular、Harish-Chandra→Harychandra/Harchange、Fréchet→stress-based、Kostant→constant、ρ_0^∨→low zero check、coweights→co-whites、nonnegative 丢 non→negative、Blanc 误归 Franke、定义中的 zero 实为 nonzero 等）已逐条在 `uncertainty` 或 `review_notes.md` 记录。特别是 b008 的“非零”与 b010 的 not my own result、b021 的 ≥0 不能只读 `en_raw`；但轻校本身也未回听，仍可能与原话有差。**未逐句回听、未逐符号核对所有帧、未做母语数学审校、未升级到 A。**
- **官方 PDF 核对范围**：通读 `sun.pdf` 34 页结构；以 110 dpi 本地渲染目核第 5、7、9、10、21、22、25、26、28、29、30、31、32、33 页的公式与归属；讲记排出的公式限于这些页。第 29 页密集的黑板式 Langlands 分解并集未硬排；第 23 页只印“根系逐情形分析”，Kostant 定理、正规化诱导移位、Casselman–Wallach 范畴等价、几乎平方可积部分的直和分解等明确标为讲者口述或讲授补充。官方 PDF 页图与整段文字未入仓；`tony.pdf` 是另一场报告的同题 notes，不是本场白板逐字稿，未用作底本。

## 复现

环境与命令见 [`tools/README.md`](tools/README.md)。在本条目目录（默认 `ENDO_WORK` 为 `_local`）按序：

```bash
python tools/scan_slides.py                 # 可选：只在 _local/frames/slides 写候选帧与 scan.json
python tools/segment.py 45 72               # 完整 raw p03_v3.json -> _local/work/blocks_raw.jsonl
# 本地一次性工作（_local/work，不入仓）：因校验器边界 bug 的 0.12 s 裁剪与逐块编辑构建
python _local/work/apply_boundary_trim.py
python _local/work/build_corpus.py
python _local/work/build_timeline.py
python _local/work/build_terms.py
python tools/export_corpus.py               # -> en_zh.md / zh_全译.md / corrections.tsv / notes_map.tsv
cd notes && xelatex -interaction=nonstopmode -halt-on-error main.tex   # 连跑三遍
python tools/verify_delivery.py --write-report
```

`_local/work/editorial_a.py`、`editorial_b.py` 与 `build_*.py` 是本稿逐块 en/zh/uncertainty 的编辑记录（仅本地）；清洁检出中若无这些文件，直接运行 `tools/export_corpus.py` 与 `verify_delivery.py` 校验的是已入库的 `source/` 结果，不依赖它们。导出脚本不会重写底稿；若人工修订底稿，重跑导出与校验即可。

## 引用与权利

建议引用：Sun, Binyong (joint with Jian-Shu Li). “Low degree cohomologies of congruence groups.” Mini Courses On the Langlands Program: Endoscopy and Beyond, IMS–NUS, 2019-01-02. 整理讲记：数译仓库 `VLN-016`（B 级候选稿，据公开录像 Bilibili BV1Dv411y76y p=3 的 ASR large-v3 草稿轻校并对照官方同题讲义 `sun.pdf`；未回听）。任何学术引用请以原报告/原讲义为准，本稿仅作检索线索。

本条目自产文字、时间轴、术语表、中文全译与流水线脚本可按仓库规程以 CC BY 4.0 登记；报告原文、官方 PDF 与视频/音频/截图的权利属于讲者、IMS–NUS 及相应权利人，本仓只作引用、整理与链接，**不转载原页图、整段原文、视频或音轨**。若权利人要求撤下，按仓库 `04_playbook/24_视频讲义提取与笔记规范_v1.md` §9 处理。引用公式/原话请带 `\tv{}` 或 `t=hh:mm:ss` 锚点并注明是 ASR 轻校稿。
