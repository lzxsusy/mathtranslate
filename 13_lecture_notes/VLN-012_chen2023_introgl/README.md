# VLN-012 · 陈麟 · Introduction to Geometric Langlands Theory（第 1 段录像）

> **2023-09-21，PACM 上传第 1 条（队列 V14，seq 20）**。课堂实际承接 09-19 的概论，讲的是几何 Langlands 的 **GL₁ / 几何类域论**；本条目是自撰中文导读，不是逐字稿。
>
> **交付**：8 页中文导读 [PDF](notes/VLN-012_讲义导读_v1.pdf)（源 [main.tex](notes/main.tex)）＋ [15 段时间轴](source/timeline.jsonl)＋ [24 条术语](source/terms.tsv)＋ [工具与复现](tools/README.md)。**质量等级 B（可用待校）**。

## 元数据卡（规程 24 §4）

| 字段 | 值 |
|---|---|
| `id` | VLN-012 |
| `题名` | *Introduction to Geometric Langlands Theory*（2023 年秋清华大学课程） |
| `讲者/机构` | 陈麟（Lin Chen）／清华大学丘成桐数学科学中心（YMSC） |
| `场合` | 清华大学 2023 秋课程 *Introduction to Geometric Langlands Theory*；PACM 课程录像页上传第 1 条 |
| `日期` | 2023-09-21（录像画面左下日期戳；下一条上传为 2023-09-26） |
| `来源` | PACM 课程录像页 <https://archive.ymsc.tsinghua.edu.cn/pacm_course?html=Introduction_to_Geometric_Langlands_Theory.html>，文件 `2023.9.21.mp4`（公开的课堂录像）；课程主页 <https://windshower.github.io/linchen/teaching/f2023.html> |
| `时长` | 01:16:40（PyAV 实测 4600.4 s ≈ 76.67 min，含约 6 分钟课间休息） |
| `讲义规模` | 录像为 **实体黑板手写、无投屏幻灯片**；PACM 未附对应单讲 deck；课程网页的 *Lecture 1: Overview* 7 页是**另一堂概论课**的讲义，只作核对；本条目产出 8 页导读、15 段时间轴、24 条术语 |
| `语言` | 板书与讲授：英语；导读、术语表：中文（术语按库内定译，新词只在本条登记） |
| `提取日期` | 2026-12-17 至 2026-12-18（2026-12-17 抽帧/转写并起草，2026-12-18 接手补全元数据、复现说明并过闸门） |
| `工具链` | Python 3.12 / PyAV / faster-whisper large-v3（CTranslate2 CUDA float16，3×1800 s 分块）→ 人工读关键帧与两份课程讲义 → XeLaTeX/ctexart 两遍 → `tools/verify_delivery.py` |
| `质量等级` | **B（可用待校）**：large-v3 得 572 个原始片段（约 7048 词）仅作定位，远场录音对术语误听多；不讲者的话不冒充原话，关键主题按抽帧与课程讲义互证。未逐句回听，未做 A 级 30 处逐符号公式抽核 |
| `权利` | PACM 页面声明不得商用、未经许可不得转载。本导读是自撰中文综述，只做章节级时间轴、术语、短小转述与带时间戳出处；**不出逐字稿/英中对照**。录像、音频、抽帧、原始 ASR、参考 PDF 只在 `_local/`（不入仓）。自产叙述按仓内 A 类口径（代码 MIT，自产文本 CC BY 4.0） |
| `复核` | 2026-12-18：两遍 XeLaTeX 0 error（8 页）；`tools/verify_delivery.py` 检查时间轴/术语/时间戳/隔离/PDF；与仓内 `SY02-33` 第 1 章 §1.1 只读对照，差异见 PDF §6。**B 级不升 A** |

## 这一讲讲了什么

开场约三分钟录像从上一段课的残句/杂音开始，ASR 在此完全不可用；从约 `[t=00:01:43]` 起才转入可识别的课堂内容。讲者先区分“性质”与“结构”，随后只聚焦 **阿贝尔情形 GL₁**：

1. 非分歧 Galois 特征标穿过曲线的平展基本群，等价于曲线上的秩一局部系统；
2. 函数域上自守侧是 $\Pic(X)$ 的特征标，要把它几何化到相对 Picard 概形；
3. 给层加乘性结构，使迹函数成为特征标；用 Lang 同源把有限群特征标与乘性秩一局部系统互相翻译；
4. 讲 Deligne 的几何类域论存在性定理（$\Aut_\sigma$）及对称幂—Abel–Jacobi—下降的证明草图。

PDF 将路线拆为六环、逐节给出板书的核心公式与整理者按。**注意上传序号与课堂实际讲次的错位**：2023-09-21 这段在课程进度上是承接 09-19 概论之后的几何类域论；09-26 那段开场明确说上次已建立 GL₁ 对应、今天是第三讲，讲的是 $\Bun_G$ 与 Hecke 对应（见相邻条目 [VLN-013](../VLN-013_chen2023_introgl_p2/)）。

## 产物清单

| 路径 | 内容 |
|---|---|
| [notes/VLN-012_讲义导读_v1.pdf](notes/VLN-012_讲义导读_v1.pdf) | 8 页 A4 中文导读；封面元数据、六环路线、ℓ-进层/Weil 层、整体类域论、Picard 概形、乘性层与 Lang 同源、Deligne 证明草图、与 SY02-33 逐节对照、方法与局限、参考文献 |
| [notes/main.tex](notes/main.tex) | 与 PDF 同步的 XeLaTeX 源（ctexart）；讲者观点以 `[t=hh:mm:ss]` 标时，整理者补充以“整理者按”区分 |
| [source/timeline.jsonl](source/timeline.jsonl) | 15 行章节级时间轴：`seq,t0,t1,t0_str,t1_str,kind,title,gist,cite`，整数秒首尾相接 0–4600（容器 4600.4 s） |
| [source/terms.tsv](source/terms.tsv) | 24 条术语：`id,en,lang,zh,level,status,basis,t_first,source`；库内已有引 `TERMS.tsv` 原号，新词标“新词待裁定”，不改全局表 |
| [tools/README.md](tools/README.md)、`tools/*.py` | 探形态、抽帧、ASR、定位文本、交付自检；路径由环境变量覆盖，无本机绝对路径 |
| `.gitignore` | 排除 `_local/`、LaTeX/Python 中间产物、模型权重 |

`_local/` 本机留有录像（263,529,483 B）、参考讲义 PDF/文本、探针/抽帧图、完整 ASR；均不入仓。公开发布的只有自撰中文导读、时间轴、术语与脚本。

## 闸门与自检（2026-12-18）

- XeLaTeX 两遍：`Output written on VLN-012_讲义导读_v1.pdf (8 pages)`，0 error。
- `python tools/verify_delivery.py`：见运行输出（时间轴连续、15 条 cite 落在区间内、24 术语 ID 唯一、LaTeX 时间锚点格式与范围、`_local/` 不进版本控制、PDF 8 页）。
- 仓库级 `make_stats.py --check`、`tools/check_numbers.py` 的失败均来自工作树中他人未提交/未刷新的全局统计，原样记录，未用 `--write` 全仓覆盖；详见本轮交接汇报。

## 已经知道的口径与边界

1. **不是逐字稿。** 权利口径下仅做中文导读；PDF 中的公式与叙述是整理稿，出处以 `[t=hh:mm:ss]` 指示；凡标“讲者说／强调”的是课堂转述而非英文逐字引文。ASR 原文不发布。
2. **B 级。** 原始 ASR 对不少术语误听（sheaf/Lang isogeny/Weil 等），开场与休息段有幻觉、杂音；导读按可辨认片段、关键帧与课程讲义互证，不能保证每个公式逐符号等同板书。引用前回原录像或官方讲义。
3. **证明草图为整理者按录像重述。** 录像后约 24 分钟讲对称幂、Abel–Jacobi 射影丛、沿 $S_d$ 下降、中间延拓与降到 $\Pic^0$ 的草图；ASR 不清处依标准论证与课程讲义补足结构，已在 PDF 标明“讲者草图”，不冒充逐字原话。
4. **讲次错位。** 队列 V14 的“第 1 讲”指 PACM 上传第 1 条；课程网页的 Lecture 1（09-19 Overview）不在 PACM 的 20 条上传中。本录像内容对应课程的几何类域论讲次，下一段录像明确承接；不要把录像叫“第 1 条”误解成它已讲完官方讲义全部 Overview 内容。
5. **不与正式语料混放。** 本条目属 `13_lecture_notes` 测试项目；未写入 `01_corpus_zh`、`08_source_code`、`datasets`，未改动 `SY02-33` 工程或全局术语表。

## 复现与引用

命令、环境变量与依赖见 [tools/README.md](tools/README.md)。交付自检：在条目根目录运行 `python tools/verify_delivery.py`。

> 陈麟（Lin Chen）, *Introduction to Geometric Langlands Theory*（2023 秋，清华大学），PACM 录像 `2023.9.21.mp4`，2023-09-21。中文导读：数译仓库 **VLN-012**（v1.0，2026-12-18，B 级可用待校，仅中文导读）。

本条目属 `13_lecture_notes` 视频语料实验（测试项目）。自产中文叙述、术语、时间轴、脚本按仓内 A 类口径；讲者观点、板书与公式的内容权利归原作者，引用均带时间锚点；原始媒体、帧图、ASR 原件与参考讲义不转载。
