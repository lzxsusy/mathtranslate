# VLN-003 · Gaitsgory 2021 · Classical and geometric Langlands over function fields（第 2 讲）

> **类型**：`video-notes`（讲义导读，非逐字稿）
> **状态**：`notes/` 已交付（7 页 PDF + LaTeX 源）；转写与录像仅存本机 `_local/`
> **质量等级**：**B 级** —— 完整转写 + 时间轴 + 抽帧核对 4 条公式；未逐句回听
> **整理日期**：2026-12-11
> **规范**：`04_playbook/24_视频讲义提取与笔记规范_v1.md`

## 1 来源

| 项 | 值 |
|---|---|
| 讲者 | Dennis Gaitsgory（Harvard） |
| 场合 | 华罗庚讲座（Hua Luogeng Lecture），Tsinghua University；八讲系列第 2 讲 |
| 日期 | 2021-12-02 |
| 视频 | PACM 站点 `2021.12.2-2.mp4`（`pacm_lecture` 页内直链） |
| 时长 | **01:10:10**（4,210.7 s）；正课 00:00–00:55:14，其余为问答 |
| 形态 | **电子手写**：Zoom 共享 iPad 白板（Notability），右侧摄像头小窗；无幻灯片、无黑板 |
| 语言 | 讲义英文；音轨英文；Q&A 有听众提问 |
| 权利 | 讲者观点与手写内容归讲者；本仓内容为自产中文导读（CC BY 4.0）。**手写页截图、录像、关键帧不入仓** |

与第 1 讲（VLN-002）同一套 iPad 环境、同一系列；本讲没有开场致辞，00:00 即开始复习。

## 2 本讲在做什么

本讲是第 1 讲的直接续篇，可以分成三段：

1. **复习（00:00–00:30）**：把第 1 讲的 $\Bun$、Hecke 叠、自守函数、Hecke 算子 $T_x$、
   Langlands 猜想与 L. Lafforgue 定理重讲一遍。这一段与 VLN-002 高度重合，导读从简。
2. **改写谱问题（00:32–00:47）**：联立特征向量未必存在，而且只对应 $V$ 的挠部分；改为找
   交换代数 $B$ 及 $a_x\in B$ 使 $a_x\mapsto T_x$。但迹只记得半单化，按共轭取商又是叠；
   两个毛病相消，按半单化取商得到仿射概形。
3. **两条定理与留下的问题（00:47–00:55）**：Galois 表示构成代数叠 $\LocA$，其粗模空间
   $\LocAc$ 仿射；$\LocAc$ 的函数环典范地作用在自守函数空间上。于是 $V$ 是 $\LocAc$-模，
   但定理没说它是哪个模——这就是下一讲的入口。

正课在 55:14 结束；问答（55:14–01:10:10）里讲者补出几何侧的对象：$\LocG$ 对任意底域有定义、
是形式代数叠，$\LocA$ 是它的 Frobenius 不动点，且粗模空间与叠之间的映射 $r$ 只在不可约
轨迹上同构。**本讲不是几何 Langlands 的陈述课**；几何侧的完整陈述留给后续讲次。

导读正文见 `notes/main.tex` / `notes/VLN-003_讲义导读_v1.pdf`。

## 3 产出清单

```
VLN-003_gaitsgory2021_cglff_p2/
├── README.md                     本文件
├── notes/
│   ├── main.tex                  LaTeX 源（xelatex，两遍 0 error）
│   └── VLN-003_讲义导读_v1.pdf     7 页；不带 deck/手写页图像
├── source/
│   ├── timeline.jsonl            章节时间轴 29 条（t0/t1 秒 + hh:mm:ss + 中文小标题 + 出处）
│   └── terms.tsv                 术语 30 条（中英、等级、术语库依据、首次出现）
├── tools/
│   ├── README.md                 复现命令
│   ├── paths.py                  路径约定（环境变量，无本机绝对路径）
│   ├── probe.py                  时长 + 8 帧判形态
│   └── asr.py                    faster-whisper large-v3，分块断点续跑
└── _local/                       ⚠ 不提交（.gitignore）：视频、ASR、关键帧、模型
```

`_local/` 内容（仅本机，可复现）：

- `media/2021.12.2-2.mp4`（251,564,436 字节）
- `asr/l2.json`、`asr/l2.srt`（faster-whisper large-v3，554 段）
- `frames/probe/p0[0-7]_t*.jpg`（8 张判定形态用的抽帧）

## 4 复现

```bash
# 1 取视频（PACM 页内直链；文件 251,564,436 字节）
curl -C - -o _local/media/2021.12.2-2.mp4 \
  'https://archive.ymsc.tsinghua.edu.cn/ftp/talk/Classical_and_geometric_Langlands_over_function_fields/2021.12.2-2.mp4'

# 2 判形态（时长 + 8 帧）
python tools/probe.py

# 3 转写（CPU int8；有 CUDA 且装了 cuBLAS 可用 VLN_DEVICE=cuda）
VLN_MODEL=<large-v3 目录> VLN_DEVICE=cpu VLN_COMPUTE=int8 python tools/asr.py

# 4 生成 PDF（两遍，交叉引用才稳定）
cd notes
xelatex -interaction=nonstopmode -jobname=VLN-003_讲义导读_v1 main.tex
xelatex -interaction=nonstopmode -jobname=VLN-003_讲义导读_v1 main.tex
```

## 5 闸门结果（2026-12-11）

| 闸门 | 结果 |
|---|---|
| `xelatex` 两遍 | 0 error（0 overfull） |
| `python make_stats.py --check` | 见仓库根闸门记录（本次随提交更新 `_meta/stats.json`） |
| `python tools/check_numbers.py` | PASS |
| `python build_manifest.py` + `python tools/check_manifest.py` | `RESULT: OK` |
| 引用核验 | 29 条时间轴逐条回对 ASR 窗口；公式抽核 4 处（见 notes §方法与可信度） |

## 6 已知局限

- **未逐句回听**：转写为 ASR（large-v3 在 4,210.7 s CPU 上跑约 30 分钟）；英文直引仍是
  ASR 原文，未做听感核对。
- **前 30 分钟是复习**：与 VLN-002 大量重合，导读只保留骨架与必要定义，细节回看 VLN-002。
- **几何侧只到问答**：$\LocG$、$\LocSys^{\mathrm{crit}}$、$r$ 的同构性都是问答里说的，
  手写板只给了公式；本导读不把后续讲次的内容倒灌进来。
- **人名/机构名以 ASR 与手写板为准**：定理二的三位署名按 52:37 手写板记作
  V. Lafforgue、X. Cong、AGKRRV；其余人名（Scholze、朱歆文、Kazhdan 等）按通行拼写还原。
- 手写页未转录：按 PACM 口径只做中文导读 + 术语 + 时间轴，不做逐字稿；公式仅转录进入导读的
  4 处。

## 7 队列

`13_lecture_notes/queue/视频语料队列.tsv` 中 V02 行：PACM Gaitsgory 2021 第 2 讲，已完成。
