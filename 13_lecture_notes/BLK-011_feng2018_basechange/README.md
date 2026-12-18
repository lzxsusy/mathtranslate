# BLK-011 · Tony Feng · A base change fundamental lemma via the geometry of shtukas

**质量等级 B（可用待校，未达 A）**。本条目是 2018-12-26 Tony Feng 在 IMS–NUS “Mini Courses on the Langlands Program: Endoscopy and Beyond” 所作白板报告的 large-v3 ASR 校译语料与中文讲记。据录音，讲者先从经典数域上的自守形式出发，类比对有限域上的光滑射影曲线定义函数域的自守形式，指出函数域的双陪集空间是离散的，于是借模空间 of shtukas 把几何引入：从满足 Frobenius 拉回与自身同构的平凡 shtuka $\mathrm{Sht}_G^0$ 出发，放松为允许在一点有极点、极点阶由支配余特征标 $\mu$ 度量的 $\mathrm{Sht}_G^\mu$，再允许有限多个极点，把所得模空间的上同调称为高阶自守形式。报告的主题——函数域上的基变换基本引理——被表述为扭曲轨道积分与普通轨道积分之间的“汇率”：一方面用迹公式把循环基变换的整体比较归约为局部比较，另一方面沿 Ngô 的想法把问题倒读成完全分裂退化情形 $F^r/F$ 的高阶迹比较 Claim*，并指出 Claim* 与基本引理等价。证明的几何想法是让极点从同一点形变到多个不同点：在坐标互异的开稠密子集上，Langlands–Kottwitz 展开两侧都只剩普通轨道积分，因而无需基本引理即可比较，再由连续性延拓回对角线；这一形变依赖函数域几何，讲者说特征零中没有这些对象。最后讲者说明从球面推广到 parahoric Hecke 代数的额外困难：连续性需要前推系数层是局部系统，紧合性可用充分分歧的可除代数修补，光滑性只在球面级成立；parahoric 级下须改用邻近轮，并以带卷积结构的局部模型（节点等奇点）定性追踪迹的改变。讲者在问答中明言目前只对 $\mathrm{GL}_n$ 成立，预期一般群最终的障碍来自内窥中的稳定性问题，但坦言自己并不真懂内窥、是来学习的，故本稿是诚实的 B 级候选稿而非定稿。

## 元数据卡

| 字段 | 内容 |
| --- | --- |
| `id` | `BLK-011`（白板报告 BLK） |
| `题名` | A base change fundamental lemma via the geometry of shtukas（中文拟译：通过 shtukas 的几何看基变换基本引理） |
| `讲者/机构` | Tony Feng / Stanford University, USA |
| `场合` | Mini Courses on the Langlands Program: Endoscopy and Beyond（IMS–NUS，2018-12-17 至 2019-01-04） |
| `日期` | 2018-12-26（报告日，据 IMS–NUS 存档周表；周表排程 14:00–15:00。B 站上传日 2020-09-05 不是报告日） |
| `来源` | Bilibili `BV1Dv411y76y` p=1，cid 232518225（页面时长 3945 s=01:05:45；实测音轨约 3944.33 s） |
| `时长` | 01:05:45 |
| `讲义规模` | 白板报告无投影幻灯片/无原 deck；抽看 9 帧白板；语料 **47 块 / 108 个原始 ASR 段 / 16 个时间轴主题 / 55 条术语**；讲记 PDF **18 页** |
| `语言` | 音轨英语（en）；语料为英文轻校 + 中文逐块全译；讲记为中文 |
| `提取日期` | 2026-12-18 |
| `工具链` | PyAV 取流/抽帧；faster-whisper large-v3（CUDA，float16，分块 4×1200 s）；`tools/segment.py 45 72`；脚本化人工/智能体逐块校译；XeLaTeX + ctexart 连续三遍 |
| `质量等级` | **B（可用待校，未达 A）** |
| `权利` | 笔记与语料 CC BY 4.0；录像、截图、原始 ASR 草稿与模型权重仅在本地 `_local/`（已 gitignore），不入库；公开同题 notes 只作术语核对，不转载原文 |
| `复核` | 整理者逐块通读轻校英文与中译、token 对齐自查 47 行、时间轴连续性与锚点核对、PDF 文本层检查；白板仅抽看 9 帧；**未逐句回听、未系统逐符号核验**，引用前请回录像。主智能体已生成 `source/metadata.json` 并复跑校验：**PASS（706 checks，exit 0）**（见 `source/verification.txt`）；详细复核见 `source/review_notes.md`。 |

`source/metadata.json` 已由主智能体生成并统一写入统计，最终校验 **PASS（706 checks，exit 0）**；统计与 `README.md` 一致：blocks 47、asr_segments 108、timeline 16、terms 55、pdf_pages 18、anchors 63、changed_blocks 46、low_confidence_blocks 2、raw_words 7800、zh_chars_pdf 12998。同题公开材料为 `tony.pdf`（11 页作者自撰综述 notes，生成日 2018-12-25）与摘要册第 4 页；它们是同题综述/摘要，**不是本场白板的逐字稿或投影**。

## 产物清单

| 文件 | 说明 |
| --- | --- |
| `notes/main.tex` | 中文讲记 LaTeX 源（ctexart，63 个不同 `\tv` 锚点/135 次出现，8 处 `quote` 环境，八节齐全含 8 个主题子节、55 条术语 longtable、16 主题时间轴 longtable） |
| `notes/BLK-011_notes_zh_v1.pdf`（与 `notes/main.pdf` 同步同一文件） | 编译好的中文讲记 v1，**18 页**，A4，XeLaTeX 三遍 |
| `source/BLK-011_en_zh.jsonl` | **唯一底稿**，47 行：每行保留 `id,t_start,t_end,frame,en_raw,asr_segments` 原值并补 `en,zh,section,kind,cards,confidence,uncertainty,source_tier` |
| `source/BLK-011_en_zh.md` / `source/BLK-011_zh_全译.md` | 由 `export_corpus.py` 从 JSONL 导出的三层对照人读版 / 中文逐块全译稿 |
| `source/timeline.jsonl` | 16 个主题，`seq`、`t0,t1`、`t0_str,t1_str`、`kind,title,gist,cite`；t0=0 连续覆盖到 3945 s，相邻 t1==下一 t0 |
| `source/terms.tsv` | 真 TAB、UTF-8 无 BOM，表头 `en\tzh\tterm_id\tnote`，**55 条**；与仓库 `TERMS.tsv` 对应者填 T 编号（44 条已有），无对应者 11 条登记 `本条目新增` |
| `source/review_notes.md` | 复核笔记（>14 KB）：来源链、形态目检 9 帧、ASR 误听表与 confidence、对齐缺陷系统修复统计、公开材料边界、B 级边界 |
| `source/corrections.tsv` | `export_corpus.py` 生成，46 个 en≠en_raw 块的逐块修正留痕（真 TAB） |
| `source/notes_map.tsv` | `export_corpus.py` 生成，16 主题与归属块映射 |
| `source/metadata.json`、`source/verification.txt` | `metadata.json` 已由主智能体生成；`verification.txt` 为主智能体最终复跑 `verify_delivery.py --write-report` 的结果：**PASS（706 checks）** |
| `tools/` | 主智能体预置流水线脚本（未改）：`fetch.py, probe.py, asr.py, segment.py, export_corpus.py, verify_delivery.py, paths.py, README.md` 等 |

### 核心底稿字段与统计

- 47 块来自 108 个 raw ASR 段，全部 `asr_segments` 之和 = 108；`en_raw` 逐字等于该块所含 raw 段的空格拼接（校验器会复核）。
- `confidence`：high 4（b008、b015、b021、b035）／medium 41／low 2（b010、b020）。**不是全 high**；公式集中段与听写失真段为 medium/low，具体可疑词见每行 `uncertainty`。
- `kind`：intro 1、lecture 41、summary 3、answer 2；`cards` 均为 `[]`；`source_tier` 固定为 `ASR large-v3 draft + contextually checked English + Chinese translation; B-level unverified copy`。
- `zh` 每块完整非空、至少一句中文，保留讲者的 I think/maybe/we don't know/kind of 等语气；听写不清处写〔?〕或说明，不补造。

### 对齐修复记录（主智能体质检后重做）

首轮译稿曾按较粗编辑段落切分，导致 b015–017、b023–026、b028–032、b034–035、b039–041 等块 `en/zh` 与固定 raw 块跨块错位。已**按 `_local/work/blocks_raw.jsonl` 的每个块逐块重写**（实际重写 19 块：b015–b017、b022–b026、b028–b032、b034–b035、b038–b041，另 b042 首词校回 raw 的 `By sort of`；b022 为自查补修），不改 raw、t_start/t_end/frame/en_raw/asr_segments。修复后 token 自查：`len(en)/len(raw)` 范围 **0.97–1.05**（全部在 0.85–1.20）；raw token 多重集合被 en 覆盖最低 **0.92**（b032，清理口语碎片），其余 ≥0.93；序列相似度 0.92–1.00；47 块起止内容逐块核对一致。`corrections.tsv` 仅词级/短语级轻校，无整段搬移。`notes/main.tex` 的锚点同步重核，63 个不同锚点全部在时长内，口播锚点均落在所引 ASR 块内或紧邻起点 1 秒内；白板帧观察时刻保留 `t≈` 语义。

## 自检与复核

在本条目目录实际运行（默认工作目录 `_local` 已含 `asr/`、`media/`）：

```text
python tools/segment.py 45 72      # 日志 DONE p01 后；47 blocks / 108 raw segs
python tools/export_corpus.py      # exported 47 blocks; 16 timeline themes
python tools/verify_delivery.py --write-report
```

编译：在 `notes/` 连续三次 `xelatex -interaction=nonstopmode -halt-on-error main.tex`，三遍 exit=0；`main.log`：0 error、0 Overfull、0 Missing character、0 Undefined control sequence、交叉引用/目录解析。`pdfinfo`：Pages 18、A4。`pdftotext -layout` 后抽检：约 3.8 万字符、中文约 1.3 万字，`\\command` 或 `_`/`^` 原始标记泄漏 0，无替换符/tofu/TODO；八节标题与“质量等级 B”均在文本层。用 `latex_look` 渲染抽查第 1 页（题名/元数据表）、第 12 页（术语 longtable 起始）、第 15 页（时间轴 longtable）；页码正确、中文正常、数学下标为数学排版而非源码、长表跨页重复表头、无出界。编译日志仅有若干 Underfull hbox（来自窄列表格的正常换行），无 Overfull。

`export_corpus.py` 最终导出 **47 blocks; 16 timeline themes**；主智能体生成 `source/metadata.json` 并复跑 `verify_delivery.py --write-report`，结果 **PASS（706 checks，exit 0）**。校验器完整通过项见 `source/verification.txt`；统计与底稿、README 一致。

### B 级边界（必读）

- **未逐句回听**；ASR 为 large-v3 模型输出，时间戳不是强制对齐；锚点定位到秒/块，口头公式的上下标不能据 ASR 逐符号还原。
- **白板只抽看 9 帧**（已有 10 帧中未看 `p01_0030.jpg`），只确认形态与少量标题词/关键词（如 Claim*、L-K、division algebra、spherical level、nearby cycles、local models、convolution、I Evolution of automorphic forms 等），**不逐页转写、不据模糊笔迹猜公式**。
- **同题 notes 非逐字稿**：`tony.pdf` 只核对术语、人名、标准陈述；例如精确的 Claim 3.2.2 迹式、轨道积分/范数球面陈述公式在讲记中明确标注为 notes 对照，不是本场白板或口播逐字；ASR 在 parahoric 段未清楚出现 integral model 一词，讲记不冒充口播。
- **翻译可能有个别错**；主要不确定处：b010 的 `a billion varieties` 疑为 `abelian varieties`（low）；b020 人名串 `Labesse, Hartwitz` 第二人不能仅凭录音确定（low，notes 只作外侧佐证）；b016–b017 扭曲轨道积分上下限与 `FG` 听写；b027–b028 讲者自称带星号的 Claim* 精确位置；b032 `V-I and X and V-I`、`U`→μ；b039–b041 接续半句与问答指代。所有 uncertain 细节逐块写在 JSONL `uncertainty` 与 `review_notes.md`。
- 引用讲者观点或公式前请回看录像对应时间点；本稿只能当线索，不是可直接引用的 A 级来源。

## 复现

见 `tools/README.md`（主智能体预置，未修改）。简要顺序（条目的默认 `_local` 为工作目录，含 media 硬链接；模型权重不入库）：

```bash
python tools/fetch.py
python tools/probe.py
python tools/asr.py                 # large-v3；后台完整完成后日志 DONE p01，108 段
python tools/segment.py 45 72
# 逐块校译写入 source/BLK-011_en_zh.jsonl（本稿的本地作者表在 _local/work/authored_*.py，不入库）
python tools/export_corpus.py
cd notes && xelatex -interaction=nonstopmode -halt-on-error main.tex   # 连续三遍
cd .. && python tools/verify_delivery.py --write-report
```

复现环境：Python 3.12、PyAV、faster-whisper large-v3（CUDA float16）、poppler（pdfinfo/pdftotext）、XeLaTeX + ctexart（MiKTeX/TeX Live）。本地 `_local/` 只保留原始媒体、帧、ASR 草稿、审阅文本与作者表，已被 `.gitignore` 排除，不提交、不入库。

## 引用与权利

- 原报告版权归 Tony Feng 及 IMS–NUS 主办方；Bilibili 存档仅作公开可访问来源，本条目不分发录像或抽帧。引用演讲请署名 Tony Feng, *A base change fundamental lemma via the geometry of shtukas*, IMS–NUS, 2018-12-26，并回原录像核对。
- 同题综述 notes `tony.pdf` 与摘要册只作核对；本条目没有转载其原文或页图，引用其中标准陈述请直接引原 notes 并自行核对。
- 本条目自写的校译语料、术语整理、复核笔记与中文讲记采用 CC BY 4.0；ASR 草稿/作者的本地工作表不入库。若权利人提出异议，按仓库规程撤下相应内容。
