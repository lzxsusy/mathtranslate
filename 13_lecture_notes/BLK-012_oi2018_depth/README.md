# BLK-012 · Masao Oi · On depth in the local Langlands correspondence

Masao Oi（University of Tokyo, Japan）2018-12-26 在 IMS–NUS 的 *Mini Courses on the Langlands Program: Endoscopy and Beyond* 所作白板报告的中译讲记与语料。**质量等级 B（可用待校，未达 A）**：这是 AI 读的候选稿，不是可以直接引用的定稿。

据 large-v3 转写，报告问的是局部 Langlands 对应（LLC）是否保持“深度”：讲者先回顾一维局部类域论中单位滤过对应 Weil 群分歧滤过的原型，再把表示一侧的深度定义为 Moy–Prasad 滤过下固定向量非零的最小水平，把 L-参数一侧的深度定义为其在惯性滤过上平凡的最小水平。主定理断言：在剩余特征 $p$ 大于 $G$ 的矩阵大小两倍时，拟分裂经典群的 $L$-包中成员深度的最大值等于对应参数的深度；若 $G$ 为酉群，则包内深度为常数，从而对每个成员都有 $d(\pi)=d(\phi)$。证明经内视提升把比较搬到 $GL_N$，以内视特征关系（“特征道尽一切”）为杠杆：第一步把深度理解为特征展开的最优半径，转移半径得到最大深度等式；第二步对正深度基本引理变体取特征函数，用投影算子读出固定向量维数，并经半单下降在酉群情形得到所需转移。非酉经典群只得到非标准内视转移等困难；非拟分裂酉群经局部 theta 提升与 Pan 的深度保持、LLC 对 theta 提升的二次扭曲描述回到拟分裂情形。问答提到 Reeder–Yu 用简单超尖点表示构造的深度保持反例，讲者结论是深度保持既依赖剩余特征也严重依赖群类型。上述全部以录音 ASR 为底本；白板笔迹浅、镜头移动大，只抽看 8 张既有帧作形态判定与少量清楚字样的旁证，不逐页转写、不猜不清公式。

## 元数据卡

| 字段 | 内容 |
| --- | --- |
| `id` | BLK-012（白板报告 BLK，属于 `13_lecture_notes`） |
| 题名 | On depth in the local Langlands correspondence（局部 Langlands 对应中的深度） |
| 讲者/机构 | Masao Oi / University of Tokyo, Japan |
| 场合 | Mini Courses on the Langlands Program: Endoscopy and Beyond（IMS–NUS，2018-12-17 至 2019-01-04） |
| 日期 | **2018-12-26**（存档周表日期；排程 15:30–16:30，不是上传日） |
| 来源 | Bilibili `BV1Dv411y76y`，**p=2**，cid 232521769；页面显示的上传日 2020-09-05 只是转载日 |
| 时长 | 01:00:53（3653 s；视频流实测约 3652.15 s） |
| 讲义规模 | 实体白板报告：无投影幻灯片、无官方讲义页数；只抽看 8 张既有审阅帧判形态/核读少量清楚板书；语料 48 块 / 17 主题 / 56 术语；讲记 PDF 13 页 |
| 语言 | 音轨英语；讲记中文；语料 JSONL 保留 `en_raw`（未校 ASR）、`en`（轻校英文）、`zh`（逐块中译）三层 |
| 提取日期 | 2026-12-18 |
| 工具链 | 公开 Bilibili 流（主智能体取流）→ faster-whisper large-v3（主智能体队列，92 段）→ `python tools/segment.py 45 72` → 轻校英文 + 逐块中译（整理者）→ XeLaTeX + ctexart 三遍 |
| 质量等级 | **B（可用待校，未达 A）**：全量 large-v3、逐块校译、自动结构闸门与 PDF 抽看；未逐句回听、未逐符号核板、未核对讲者论文原文 |
| 权利 | 自产讲记、术语、时间轴、脚本按仓内规范；讲者原话与公式内容权归讲者，引用带时间锚点并署名；原始媒体、帧图、raw ASR 只在 `_local/` 不入库 |
| 复核 | 2026-12-18：自动闸门结果见 `source/verification.txt`；人工式复核仅限亲看 8 张审阅帧、通读 ASR 全文并逐块校译；B 级边界与复核建议见 `source/review_notes.md`、`notes/main.tex` 第八节 |

> `source/metadata.json` 已由主智能体据实际交付文件生成（统计与底稿一致）；复跑 `python tools/verify_delivery.py --write-report` → **PASS（719 checks）**、退出 0，原样输出见 `source/verification.txt`。

## 产物清单

| 产物 | 路径 | 说明 / 实际规模 |
| --- | --- | --- |
| 中译讲记 PDF | `notes/BLK-012_notes_zh_v1.pdf`（与 `notes/main.pdf` 同一文件） | XeLaTeX + ctexart 三遍；**13 页**；8 节齐全、8 个主题小节、35 个不同 `\tv` 时间锚点（共 52 处）、9 个 `quote` 环境 |
| 讲记源码 | `notes/main.tex` | 宏 `\tv`、`\zm`；公式在数学模式，表格无源码泄漏；`main.log` 局部不入库 |
| 英中对照核心底稿 | `source/BLK-012_en_zh.jsonl` | **48 块**，覆盖全部 **92 个 raw 段**（4484 原始词，0.94–3640.4 s）；`en_raw` 原样未改；每块有 `en/zh/section/kind/cards/confidence/uncertainty/source_tier`；high 6 / medium 34 / low 8 |
| 英中对照（人读） | `source/BLK-012_en_zh.md` | `tools/export_corpus.py` 导出的三层对照 |
| 中文全译稿 | `source/BLK-012_zh_全译.md` | 按块中文全译，存疑处有 〔?〕 |
| 纠错账本 | `source/corrections.tsv` | 真 TAB；每块 `en_raw` 与轻校 `en` 的差异及 `uncertainty` |
| 时间轴 | `source/timeline.jsonl` | **17 个主题**，从 0 连续覆盖到 3653 s；字段 seq/t0/t1/t0_str/t1_str/kind/title/gist/cite |
| 主题—块映射 | `source/notes_map.tsv` | 17 行，由 export 脚本从底稿与时间轴生成 |
| 术语表 | `source/terms.tsv` | **56 条**，真 TAB、UTF-8 无 BOM，表头 `en zh term_id note`；仓内已有词条填 T####，其余写“本条目新增” |
| 审阅札记 | `source/review_notes.md` | 8500 余字节；来源链、8 帧目检、ASR 误听与 low 块、公开材料用法、B 级边界 |
| 自动校验报告 | `source/verification.txt` | 主智能体提供的 `verify_delivery.py --write-report` 生成（见下文“自检与复核”） |
| 主智能体元数据 | `source/metadata.json` | 已生成：来源链/时长/权利/B级边界/统计（48块、92段、17主题、56术语、13页PDF、35锚点） |
| 工具链 | `tools/`（`paths.py`、`fetch.py`、`asr.py`、`segment.py`、`export_corpus.py`、`probe.py`、`verify_delivery.py`、`tools/README.md`） | 未改动；复现命令见 `tools/README.md` |
| 本地私有材料 | `_local/asr/`、`_local/frames/probe/`、`_local/work/`、`_local/media/`、`_local/models/` | 均在 `.gitignore` 内，不入库；含 raw ASR、8 张审阅帧、分段中间件、视频与模型权重 |

## 自检与复核

实际运行与结果：

1. `Copy-Item` 主队列完成的 `p02_v3.json/.srt/.jsonl` 至 `_local/asr/`（日志 `DONE p02` 后全量 92 段）；`python tools/segment.py 45 72` → exit 0，`wrote ... blocks_raw.jsonl: 48 blocks from 92 ASR segments`。未改 `en_raw/t_start/t_end/frame/asr_segments`。
2. 自写 `_local/work/build_corpus.py`（只在本地）由 raw 块与逐块校译稿生成 `source/BLK-012_en_zh.jsonl` 与 `source/timeline.jsonl`；对每块英文轻校与 raw 做 token 长度比/序列相似度诊断：长度比 0.920–1.083，最低相似度 0.830，均高于主智能体预防性口径（长度比 0.70–1.30、相似度 ≥0.68），无跨块搬句；每块中文非空、含汉字。
3. `python tools/export_corpus.py` → exit 0，`exported 48 blocks; 17 timeline themes`；生成 `BLK-012_en_zh.md`、`BLK-012_zh_全译.md`、`corrections.tsv`、`notes_map.tsv`。
4. `xelatex -interaction=nonstopmode -halt-on-error main.tex` 连续三遍 → 三遍 exit 0；`pdfinfo main.pdf`：**Pages 13**、282 KB 左右。`main.log`：Overfull 0、Missing character 0、Undefined control sequence 0、`! ` 错误 0、引用警告 0；仅 1 处轻微 Underfull（表格）。
5. `pdftotext -layout -enc UTF-8` 检查：抽取文本约 2.9 万字符、汉字约 1.0 万；TeX 命令/裸上下标泄漏匹配 0；无 U+FFFD、无方框 tofu；含“导读”“论证线”“时间轴”等标题。
6. `latex_look`（XeLaTeX，13 页，TOC 16 项）渲染并亲看 **第 1 页（元数据）、第 4 页（定义与公式）、第 11 页（术语 longtable）、第 12 页（时间轴 longtable）**：中文正常、公式与表格排版正常，无源码泄漏、无内容溢出页边；修改时间轴列宽后再编译仍为 13 页。时间锚点由脚本自查：35 个不同值，均在 [0,3653] 内。
7. `python tools/verify_delivery.py --write-report`：子智能体交稿时尚未有 metadata.json 的失败项已由主智能体补写并复跑消除；最终为 **PASS（719 checks）**。
8. 收尾复跑：`python tools/export_corpus.py` → 48 blocks / 17 themes；`python tools/verify_delivery.py --write-report` → **PASS（719 checks）**、退出 0；结构、raw 逐字拼接、时间轴、术语表、PDF 文本与日志检查全部 PASS。

**B 级边界。** 自动闸门通过不等于数学正确：未逐句回听音频，未逐符号核验白板，未核对讲者论文，作者名拼写、扭曲特征展开的群/下标、`d(\pi_\phi)^+` 的写法、SO$_{2n}$ 情形的矩阵与 `sp_{2n}` 说法、SUPQP 反例群名均存疑，已在 JSONL 的 `uncertainty`、`review_notes.md` 及讲记随文标〔?〕/medium/low。引用前请回原录像 `BV1Dv411y76y` p=2 对应 `[t=hh:mm:ss]` 复核。

## 复现

环境（Python 3.12 + faster-whisper 1.2.1 + av/PyAV + poppler + XeLaTeX/ctexart）、环境变量与各脚本说明见 `tools/README.md`（不重复抄录）。在本条目目录下的最短流程：

```bash
python tools/fetch.py                         # 取公开 MP4 到 _local/media/p02.mp4（已有则可跳过）
python tools/probe.py                         # 只读抽 5–10 张判形态帧到 _local/frames/probe/
python tools/asr.py                           # large-v3 原始转写 -> _local/asr/p02_v3.json/.srt/.jsonl
python tools/segment.py 45 72                 # 只按长度/标点切块 -> _local/work/blocks_raw.jsonl（48 块）
python tools/export_corpus.py                 # 人读对照、全译、corrections.tsv、notes_map.tsv
cd notes && xelatex -interaction=nonstopmode -halt-on-error main.tex   # 连续三遍
python tools/verify_delivery.py --write-report
```

说明：`en_raw` 是原始 ASR 的逐字拼接（只读底本）；`en` 是整理者最小必要轻校，`zh` 是逐块中译；本稿的生成脚本只在 `_local/work/`（不入库）。运行脚本需要本机 `_local/asr/p02_v3.json`、大型模型权重等私有资产，公开仓库只收转写、校译、术语、时间轴与笔记，原视频与帧不入库。时间轴/术语再生成脚本与 PDF 编译均由整理者实际运行过；未改 `tools/`、根 README、队列或其他条目，未做 git commit。

## 引用与权利

引用本讲内容请署名讲者并以原录像为准：Masao Oi, “On depth in the local Langlands correspondence”, Mini Courses on the Langlands Program: Endoscopy and Beyond, IMS–NUS, 2018-12-26；录像 Bilibili `BV1Dv411y76y` p=2（转载日 2020-09-05）。整理笔记：数译仓库 BLK-012（据公开录像的 large-v3 转写整理，B 级未核稿）。

本条目自产的中文讲记、术语表、时间轴、语料编排与脚本按仓内 A 类自产口径登记（可 CC BY 4.0，具体以仓库总规范为准）；讲者原话、白板字样与数学公式的内容权利归讲者，本稿只作带时间锚点的引用、轻校与翻译。原始录像、音轨、抽帧、模型权重与 raw ASR 草稿一律不入库，只在 `_local/`；如权利人要求撤下，请按仓库规程处理本条目目录，不保留任何本地媒体副本。
