# VLN-013 · 陈麟 · Introduction to Geometric Langlands Theory（第 2 段录像）

> **2023-09-26，PACM 上传第 2 条（队列 V15，seq 21）；课堂实际自报第 3 讲**。承接上一段录像的 $\mathrm{GL}_1$ 对应，本讲从代数叠语言讲到 $\Bun_G$、Hecke 叠/仿射 Grassmannian、几何 Satake，最后给出 $\mathrm{GL}_n$ 极小 Hecke 特征层的定义并预告下讲证明。**仅自撰中文导读，不是逐字稿**。
>
> **交付**：11 页中文导读 [PDF](notes/VLN-013_讲义导读_v1.pdf)（源 [main.tex](notes/main.tex)）＋ [17 段时间轴](source/timeline.jsonl)＋ [36 条术语](source/terms.tsv)＋ [工具与复现](tools/README.md)。**质量等级 B（可用待校）**。

## 元数据卡（规程 24 §4）

| 字段 | 值 |
|---|---|
| `id` | VLN-013 |
| `题名` | *Introduction to Geometric Langlands Theory*（2023 年秋清华大学课程；本录像板书主题为 $\Bun_G$、Hecke 叠与 Hecke 特征层） |
| `讲者/机构` | 陈麟（Lin Chen）／清华大学丘成桐数学科学中心（YMSC） |
| `场合` | 清华大学 2023 秋课程 *Introduction to Geometric Langlands Theory*；PACM 课程录像页上传第 2 条；讲者开场自报课堂进度第 3 讲 |
| `日期` | 2023-09-26（录像画面日期戳；PACM 前一条上传为 2023-09-21） |
| `来源` | PACM 课程录像页 <https://archive.ymsc.tsinghua.edu.cn/pacm_course?html=Introduction_to_Geometric_Langlands_Theory.html>，文件 `2023.9.26.mp4`；课程主页 <https://windshower.github.io/linchen/teaching/f2023.html> |
| `时长` | 01:37:10（PyAV 实测 5830.32 s ≈ 97.17 min，含约 7 分钟课间/散谈；末约 9 s 静音） |
| `讲义规模` | 录像为**实体黑板手写、无投屏幻灯片**；无对应单讲 deck。只读核对官方 2025-08-08 修订课程讲义 §2.1–§2.7（pp.12–15）；本条目发布 11 页导读、17 段时间轴、36 条术语；780 段原始 ASR 仅本地定位 |
| `语言` | 板书与讲授：英语；导读、术语表：中文（术语尽量按库内定译；新词只在本条登记） |
| `提取日期` | 2026-12-17 至 2026-12-18（前夜抽帧并转写，2026-12-18 续做、整理并过闸门） |
| `工具链` | Python 3.12 / PyAV / faster-whisper large-v3（CTranslate2 4.9，CUDA float16，4×1800 s 分块、末块约 430 s，断点续跑）→ 关键帧与课程讲义只读核对 → XeLaTeX/ctexart 两遍 → `tools/verify_delivery.py` |
| `质量等级` | **B（可用待校）**：全程 large-v3 得 780 个原始片段、约 9,192 词，只作定位；远场课堂 ASR 对术语大量误听，数学定义按关键帧和官方修订讲义互证后重述；未逐句回听、未做 A 级 30 处逐符号公式抽核 |
| `权利` | PACM 页声明不得商用、未经许可不得转载。本条目只做自撰中文导读、术语、章节时间轴、短小转述与带时间戳出处；**不出逐字稿/英中对照，不转载板书截图**。录像、抽帧、ASR 原件、参考讲义只在 `_local/`（不入仓）。自产叙述按仓内 A 类口径（代码 MIT、自产文本 CC BY 4.0） |
| `复核` | 2026-12-18：XeLaTeX 两遍 0 error（11 页、0 Overfull、0 Missing character、0 undefined reference）；`tools/verify_delivery.py` 通过时间轴、术语、时间锚点、隔离与 PDF 检查；与官方讲义 §2.1–§2.7 只读对照。**仍为 B 级** |

## 这一讲讲什么

本录像的开场先复盘上次的 $\mathrm{Aut}_E$：$\mathrm{GL}_1$ 情形可得到仍为局部系统的特征层，但非阿贝尔情形要在模叠 $\Bun_G$ 上造层。讲者随即补代数叠语言：预叠取值在群胚、Grothendieck 拓扑、切赫下降定义 $\tau$-叠、$G$-主丛的分类叠 $B_\tau G$；再给出 $\Bun_{G,X/S}$ 的定义与它作为 Artin 叠（仿射对角、带开穷竭与光滑图册）的定理。

为建立几何直观，他用大半段时间讲 $\mathrm{GL}_n$：秩 $n$ 向量丛、使高阶直像消失与求值满射的开子叠 $U_r$ 如何穷竭模叠、为何不连通且分支不拟紧，以及自同构群逐层变小的“洋葱”。休息前陈述阿代尔均匀化 $\Bun_G(k)\simeq G(\mathcal O_X)\backslash G(\A_X)/G(K)$ 及平凡性假设。

下半场先定义全局 Hecke 叠（在动点修改一个 $G$-torsor），固定一个 torsor 为平凡得到相对仿射 Grassmannian $\Gr_{G,X}$；再用沿动点形式圆盘的正环路群 $\Lplus G_X$、全环路群 $LG_X$ 与无限级 $\Bun_G^\infty$ 把 Hecke 叠实现为 $\Lplus G_X$ 沿 $\Bun_G$ 的扭曲积。固定点的局部 Hecke 叠给出双商；几何 Satake 陈述球面反常层与 $\check G$ 表示幺半等价，由此定义 Hecke 算子。最后对 $\mathrm{GL}_n$ 用极小余权 $\omega_i$ 写出初等修改（长度 $i$ 的挠商），给出特征层条件 $H_i^n(\mathcal F)\simeq\wedge^i E\boxtimes\mathcal F$，并预告下次证明“带适当对称相容性的首个极小算子足以推出全部极小算子”。

**讲次错位须记住：**队列 V15 的“第 2 讲”是上传序号；录像实际是继 09-19 概论、09-21 几何类域论之后的第三讲。官方修订本 §2.6 起有比录像更精确的星号/归一化与证明；本导读把超出口播的规范化公式明确置于“整理者按”。相邻第一段录像见 [VLN-012](../VLN-012_chen2023_introgl/)。

## 产物清单

| 路径 | 内容 |
|---|---|
| [notes/VLN-013_讲义导读_v1.pdf](notes/VLN-013_讲义导读_v1.pdf) | **主交付**：11 页 A4 自撰中文导读；元数据卡、导读、七步论证线、八个主题小节（每节设问与收尾）、讲者伏笔、术语简表、17 段时间轴、方法与可信度、讲次对应、参考文献 |
| [notes/main.tex](notes/main.tex) | 与 PDF 同步的 XeLaTeX 源（ctexart）；讲者观点以 `[t=hh:mm:ss]` 标时，整理者数学补充以“整理者按”区分 |
| [source/timeline.jsonl](source/timeline.jsonl) | 17 行主题时间轴：`seq,t0,t1,t0_str,t1_str,kind,title,gist,cite`；整数秒首尾相接 0–5830，含休息段与 B 级边界说明 |
| [source/terms.tsv](source/terms.tsv) | 36 条术语：`id,en,lang,zh,level,status,basis,t_first,source`；17 条引用库内 `TERMS.tsv` 既有定译，19 条标“新词待裁定”仅本条登记，不改全局表 |
| [tools/README.md](tools/README.md)、`tools/*.py` | 探形态、抽帧、ASR、定位文本、交付自检；路径走环境变量，无本机绝对路径 |
| `.gitignore` | 排除 `_local/`、LaTeX/Python 中间产物、模型权重 |

`_local/` 本机留有录像（296,063,766 B）、42 帧相关文件、780 段 ASR 及只读参考讲义文本；均不入仓。`source/` 只发布时间轴、术语，没有 ASR 原文或英中对照。

## 闸门与自检（2026-12-18）

- XeLaTeX 两遍（jobname `VLN-013_讲义导读_v1`）：0 error；输出 11 页 A4；0 Overfull、0 Missing character、0 undefined reference。仅余 5 条正文/元数据的 underfull 松紧提示及 hyperref PDF 书签的 Unicode token 警告，均非错误、不影响版面；已用渲染页实看封面、公式页、术语与时间轴长表。
- `python tools/verify_delivery.py`：时间轴 17 行整数秒连续 0–5830、17 个 cite 均在段内；36 条术语 ID 唯一、所有库内 TERM 号存在且中文对齐、19 个新词无库内同名冲突；`main.tex` 有效 `\tv{hh:mm:ss}` 真人视图时间锚点 193 个（去重少于 193）全部落在片长内；PDF magic/页数/日志同步；`_local/` 未被跟踪且命中忽略；工具无本机绝对路径。
- 仓库级 `make_stats.py --check`、`tools/check_numbers.py` 的基线失败来自工作树中他人未提交或 HEAD 未同步的全局统计数字；本轮不替他人改、不对全仓运行 `make_stats.py --write`，原样记录于交接汇报。`MANIFEST.json`/`_build_summary.json` 已按含本条的 HEAD 重建并 amend，`tools/check_manifest.py` 复检 **RESULT: OK**（33621 文件，mismatch=missing=unlisted=0）。

## 已经知道的口径与边界

1. **B 级、非逐字稿。** PACM 权利口径下只做中文导读；`[t=hh:mm:ss]` 是容器时间（不是画面墙上钟），用于定位主题，不是逐字引文。ASR 仅内部定位、不发布。未逐句回听，未做 30 处系统逐符号公式核对；引用任何具体公式前请回录像关键帧或官方讲义。
2. **ASR 误听极其严重。** large-v3 将 stack/prestack 读成 DAC/DAQ、sheaf 读成 chief/cheep、Grassmannian 读成 alpha-carotene maline、Hecke 读成 Hex/Higel、G-torsor 读成 G-torter/porter、twisted product 读成 treated product 等；开场与休息段还有幻觉字。导读中的公式与标准定义取自讲者所用记号的关键帧和官方 2025-08-08 修订讲义 §2.1–§2.4；不是听写稿。2023 课堂与 2025 修订本可能有增补/改动，均已在 PDF 说明。
3. **只覆盖录像实际讲到的范围。** 题目是概览，但本讲没有证明 Artin 叠定理、仿射 Grassmannian 的 ind-射影性、几何 Satake 等价或 Hecke 特征层存在性；只陈述、解释术语、预告下讲。更精确的 Hecke 算子归一化、对张量积/交换点的完整相容公理在官方讲义后文，本录像只给直观，PDF 用“整理者按”标出。
4. **讲次。** V15 是 PACM 上传第 2 条（2023-09-26）；课堂自报第 3 讲，承接 VLN-012（09-21 的几何类域论 GL₁）。不把它误称课程第 2 讲，也不把 09-19 的 Overview 当作本录像已讲内容。
5. **术语不改全局。** 为遵守本轮“视频派生物只落 `13_lecture_notes/`”的隔离硬约束，新术语只在 `source/terms.tsv` 标“新词待裁定”，没有回写 `01_corpus_zh/数语规范/`；已有术语 ID 只引用不改既有行。
6. **与第一单元合计。** 今晚两单元实测 4600.4 s + 5830.32 s = 10,430.72 s ≈ 173.85 min ≤180 min，均为实体黑板手写中文导读（B 级，仅导读、无逐字稿）。

## 复现与引用

命令、依赖与环境变量见 [tools/README.md](tools/README.md)。交付自检在条目根目录运行 `python tools/verify_delivery.py`。

> 陈麟（Lin Chen）, *Introduction to Geometric Langlands Theory*（2023 秋，清华大学），PACM 录像 `2023.9.26.mp4`，2023-09-26。中文导读：数译仓库 **VLN-013**（v1.0，2026-12-18，B 级可用待校，仅中文导读）。

本条目属 `13_lecture_notes` 视频语料实验（测试项目）。自产中文叙述、术语、时间轴、脚本按仓内 A 类口径；讲者观点、板书与公式的内容权利归原作者，引用均带时间锚点；原始媒体、帧图、ASR 原件与参考讲义不转载。
