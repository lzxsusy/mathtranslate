# VLN-006 · Gaitsgory 2021 · Classical and geometric Langlands over function fields（第 5 讲）

> **类型**：`video-notes`（讲义导读，非逐字稿）
> **状态**：`notes/` 已交付（9 页 PDF + LaTeX 源）；转写与录像仅存本机 `_local/`
> **质量等级**：**B 级** —— 完整转写 + 时间轴 + 抽帧核对 11 处公式/定义；未逐句回听
> **整理日期**：2026-12-13
> **规范**：`04_playbook/24_视频讲义提取与笔记规范_v1.md`

## 1 来源

| 项 | 值 |
|---|---|
| 讲者 | Dennis Gaitsgory（Harvard） |
| 场合 | 华罗庚讲座（Hua Luogeng Lecture），Tsinghua University；系列第 5 讲（本栏连续编号，见下方「系列说明」） |
| 日期 | 2021-12-12 |
| 视频 | PACM 站点 `2021.12.12-1.mp4`（`pacm_lecture` 页内直链） |
| 时长 | **01:36:32**（5,792.4 s）；正课 00:00–01:19:20，其余为问答与道别 |
| 形态 | **电子手写**：Zoom 共享 iPad 白板（Notability），竖版 1280×960、25 fps；无幻灯片、无黑板 |
| 语言 | 讲义英文；音轨英文；Q&A 有听众提问 |
| 权利 | 讲者观点与手写内容归讲者；本仓内容为自产中文导读（CC BY 4.0）。**手写页截图、录像、关键帧不入仓** |

与前几讲（VLN-002/003/004/005）同一套 iPad 环境、同一系列。本讲是该系列的**收口讲**：
前 12 分钟复习，中段把谱作用搬到「限制变分」局部系统上，后半场造范畴迹的机器，
最后给出全系列的中心定理与一个猜想。

> **系列说明（2026-12-13 去重复核）**：PACM 站点每个录制日上传两个切版。逐段对齐后的结论是：12.2-1 与 12.2-2 是同一讲（偏移 942 s）、12.7-1 与 12.7-2 是同一讲（偏移 505 s）、12.9-1 与 12.9-2 是同一文件（sha256 相同）、12.12-1 与 12.12-2 是同一讲（偏移 468 s）。**去重后本系列共 4 讲**：12.2（第 1 讲）、12.7（第 2 讲）、12.9（第 3 讲）、12.12（第 4 讲，最后一讲，讲者在 12.9 末尾原定 12-16 加开第四讲，实际在 12.12 收尾）。本栏既有的 VLN-003 用的是 12.2 的第二个切版（与 VLN-002 同一讲），VLN-004 用的是 12.7-1，因此本栏的连续编号比系列实际序数大 1；本条目沿用本栏编号记「第 5 讲」；它同时是本系列的最后一讲（系列第 4 讲）。若要把编号改回系列序数，需先把 VLN-003 合并进 VLN-002、把 VLN-004 改标第 2 讲——本夜未改动既有条目，留待 owner 定。

## 2 本讲在做什么

1. **复习（00:07:56–00:15:14）**：重讲 $\mathrm{LocSys}_n^{\mathrm{Betti}}$ 的定义、
   普适对象 $A$、幂零奇异支撑子范畴与 $\mathrm{Qcoh}(\mathrm{LocSys})$ 的作用。
2. **限制变分（00:15:14–00:41:00）**：层论换成可构造层后，局部系统叠要换成
   $\mathrm{LocSys}_n^{\mathrm{restr}}$；它在几何上是「半单化固定」的闭子叠的形式完备化之不交并，
   故称限制变分。平行定理与按半单化的分裂照旧成立，猜想右端是
   $\mathrm{IndCoh}_{\mathrm{Nilp}}$。
3. **范畴迹的机器（00:41:00–01:08:01）**：从有限维向量空间的迹讲到 DG 范畴里的范畴迹
   （$=$ 自函子的 Hochschild 同调），算例是 $\mathrm{Qcoh}(Y)$ 上 $\phi_*$ 的迹 $=\Gamma(Y^\phi,\mathcal{O})$；
   可构造层上外积不再是等价，只能得到单向映射，即「局部项」。
4. **主定理（01:08:01–01:19:20）**：$\mathrm{Bun}_n$ 全范畴上的迹只映射到紧支撑函数；
   缩到幂零奇异支撑子范畴后该映射成为同构——自守函数由几何还原。把作用图表取迹，
   得到 V.~Lafforgue 的作用；把猜想两边取迹，得到「自守函数 $=\Gamma(\mathrm{LocSys}^{\mathrm{arith}},\omega)$」。
5. **问答（01:19:20–01:36:32）**：混合层、Frobenius 不动点的两种含义、经典模形式的 Hecke 算子、
   级结构与分歧、更细分解的可能、$\ell$ 进情形 $\boxtimes$ 失效的反例。

导读正文见 `notes/main.tex` / `notes/VLN-006_讲义导读_v1.pdf`。

## 3 产出清单

```
VLN-006_gaitsgory2021_cglff_p5/
├── README.md                     本文件
├── notes/
│   ├── main.tex                  LaTeX 源（xelatex，两遍 0 error、0 Overfull）
│   └── VLN-006_讲义导读_v1.pdf     9 页；不带手写页图像
├── source/
│   ├── timeline.jsonl            章节时间轴 43 条（t0/t1 秒 + hh:mm:ss + 中文小标题 + 出处）
│   └── terms.tsv                 术语 37 条（中英、等级、术语库依据、首次出现）
├── tools/
│   ├── README.md                 复现说明
│   ├── paths.py                  路径约定（环境变量，无本机绝对路径）
│   ├── probe.py                  时长 + 8 帧判形态
│   ├── frames.py                 等距抽 24 张细节帧（读公式用）
│   ├── asr.py                    faster-whisper large-v3，分块断点续跑
│   └── transcript.py             JSON → 带时间戳纯文本（只落 _local/）
└── _local/                       ⚠ 不提交（.gitignore）：视频、ASR、关键帧、模型
```

`_local/` 内容（仅本机，可复现）：

- `media/2021.12.12-1.mp4`（174,189,474 字节）
- `asr/l5.json`、`asr/l5.srt`、`asr/l5_transcript.txt`（948 行 / 9,544 词）
- `frames/probe/p0[0-7]_t*.jpg`（8 张判形态抽帧）、`frames/detail/t*.jpg`（24 张，公式抽核用）

## 4 复现

命令都在条目根目录执行；脚本只读 `_local/`，不写仓库其他位置。

```bash
# 1 取视频（PACM 页内直链；文件 174,189,474 字节）
curl -C - -o _local/media/2021.12.12-1.mp4 \
  'https://archive.ymsc.tsinghua.edu.cn/ftp/talk/Classical_and_geometric_Langlands_over_function_fields/2021.12.12-1.mp4'

# 2 判形态（时长 + 8 帧）
python tools/probe.py

# 3 抽细节帧（公式抽核用，24 张）
python tools/frames.py

# 4 转写（CPU int8；有 CUDA 且装了 cuBLAS 可用 VLN_DEVICE=cuda）
VLN_MODEL=<large-v3 目录> VLN_DEVICE=cpu VLN_COMPUTE=int8 python tools/asr.py

# 5 转写结果转带时间戳纯文本
python tools/transcript.py

# 6 生成 PDF（两遍，交叉引用才稳定）
cd notes
xelatex -interaction=nonstopmode -jobname=VLN-006_讲义导读_v1 main.tex
xelatex -interaction=nonstopmode -jobname=VLN-006_讲义导读_v1 main.tex
```

## 5 闸门结果（2026-12-13）

| 闸门 | 结果 |
|---|---|
| `xelatex` 两遍 | 0 error；0 Overfull（8 处 Underfull 均为表格列宽，非版面溢出） |
| 页数 | 9 页（规范要求 7±2） |
| 引用核验 | 43 条时间轴逐条对 ASR 窗口；相邻条目首尾相接，覆盖 00:00:00–01:36:32 |
| 公式抽核 | 11 处（清单见 `notes/main.tex` 第 7 节「方法与可信度」） |
| 术语一致性 | `notes/main.tex` 术语表 14 行与 `source/terms.tsv` 对应行的首次出现时间一致 |

## 6 已知局限

- **未逐句回听**：转写为 ASR（large-v3 在 5,792.4 s 上跑）；英文直引仍是 ASR 原文，未做听感核对。
- **前 12 分钟是复习**：与 VLN-005 高度重合，导读只保留骨架与必要定义。
- **五处「待回看」**（正文已就地标注，见 `notes/main.tex` 方法与可信度）：
  $\mathrm{LocSys}^{\mathrm{restr}}$ 定义式里手写板把 $\mathrm{Spec}(R)$ 当环用的记号；
  01:04:21 的「weak Weil structure」听写不清；01:12:18 的四个人名未核；
  01:10:08 所说「长论文」的出处未在音轨中出现；手写板上一处被裁掉的上标。
- **讲义规模**：按画面右下角 Notability 页码估计约 18 板，未逐页清点。
- 手写页未转录：按 PACM 口径只做中文导读 + 术语 + 时间轴，不做逐字稿。

## 7 队列

`13_lecture_notes/queue/视频语料队列.tsv` 中 V05 行：PACM Gaitsgory 2021 第 5 讲，已完成。

## 8 引用格式

```
Gaitsgory, Dennis. Classical and geometric Langlands over function fields（第 5 讲）.
华罗庚讲座, Tsinghua University, 2021-12-12. 录像 01:36:32.
数译《视频讲义专栏》VLN-006 导读（2026-12-13）.
```

正文引用讲者观点时一律带 `[t=hh:mm:ss]`，可据此回录像核对。

## 9 权利

讲者观点与手写内容归讲者；本导读的中文叙述、章节结构、时间轴与术语对齐为整理者自产，
以 CC BY 4.0 发布。**手写页截图、关键帧与录像不入仓**；不发布逐字稿、不做英中对照。
