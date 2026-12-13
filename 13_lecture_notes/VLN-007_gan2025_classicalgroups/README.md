# VLN-007 · Gan 2025 · The Langlands program for Classical Groups（第 1 讲）

> **类型**：`video-notes`（讲义导读，非逐字稿）
> **状态**：`notes/` 已交付（7 页 PDF + LaTeX 源）；转写与录像仅存本机 `_local/`
> **质量等级**：**B 级** —— 全片转写 + 时间轴 + 七处幻灯片逐字抽核；未逐句回听
> **整理日期**：2026-12-13
> **规范**：`04_playbook/24_视频讲义提取与笔记规范_v1.md`

## 1 元数据

| 字段 | 值 |
|---|---|
| `id` | VLN-007 |
| `题名` | The Langlands program for Classical Groups |
| `讲者/机构` | Wee Teck Gan / National University of Singapore |
| `场合` | 华罗庚讲座（Hua Luogeng Distinguished Lecture Series），Tsinghua YMSC；两讲之一 |
| `日期` | 2025-02-25（第二讲 2025-02-27） |
| `来源` | PACM `pacm_lecture?html=The_Langlands_program_for_Classical_Groups.html` 页内直链 `2025.2.25.mp4` |
| `时长` | **01:00:04**（3,604.3 s）；正课 00:04:22–00:59:48 |
| `讲义规模` | 幻灯片 106 个换页/变化点（5 s 步长帧差），未逐页转写；导读引用 6 页逐字抽核 |
| `语言` | en + en（开场致辞亦为英文） |
| `提取日期` | 2026-12-13 |
| `工具链` | PyAV 19.0.2 / faster-whisper large-v3（CTranslate2, float16, CUDA, RTX 3060）/ 5 s 帧差定位 |
| `质量等级` | B |
| `权利` | 讲者观点与幻灯片归讲者；本导读自撰（CC BY 4.0）。**幻灯片截图、关键帧、录像不入仓**；不出逐字稿 |
| `复核` | 2026-12-13，抽核 7 张幻灯片 + 2 页例子（11 处公式/记号） |

## 2 本讲在做什么

这是两讲制的第一讲，讲者刻意不谈 Langlands 纲领的全体，只讲**一条路线**：

1. **搭台子（00:04:22–00:34:09）**：典型群是什么、周期表式的「分类」、局部 vs 整体
   （自守表示＝出现在 $L^2(G(\mathbb{Q})\backslash G(\mathbb{A}))$ 分解中的成分）、
   Langlands 用 Galois 表示 + 对偶群作参数、LLC 与 L-包、整体互反的装配图。
2. **分水岭（00:34:09–00:46:19）**：$\mathrm{GL}_n$ 已由 Harris–Taylor / Henniart 解决；
   对一般 $G$，「找那个带作用的簇 $X$」这条路走不通，于是改「修路」＝函子性。
3. **本讲主题（00:46:19–01:00:04）**：修路要在不借 Galois 侧的前提下定义；
   1970 年代 Langlands 的方案是**内窥 + 稳定迹公式**。稳定共轭 → 补空间
   $I(G(F))=SI(G(F))\oplus\mathcal{E}(G(F))$ → 内蕴的 L-包 → 内窥群的传递因子；
   再用 Kottwitz–Shelstad 的**扭内窥**把典型群接到 $\mathrm{GL}_N$，Arthur（2012–2013）
   用稳定迹公式收口。讲者在此停住，技术细节留到第二讲。

导读正文见 `notes/main.tex` / `notes/VLN-007_讲义导读_v1.pdf`。

## 3 产出清单

```
VLN-007_gan2025_classicalgroups/
├── README.md                     本文件
├── notes/
│   ├── main.tex                  LaTeX 源（xelatex，两遍 0 error、0 Overfull）
│   └── VLN-007_讲义导读_v1.pdf     7 页；不含幻灯片图像
├── source/
│   ├── timeline.jsonl            20 条（t0/t1 秒 + hh:mm:ss + 中文小标题 + 出处），首尾相接覆盖 0–3604 s
│   └── terms.tsv                 31 条（库内已有 13 条，新登记 18 条）
├── tools/
│   ├── README.md                 复现说明（命令逐条可复制）
│   ├── paths.py                  路径约定（环境变量，无本机绝对路径）
│   ├── probe.py                  时长 + 8 帧判形态
│   ├── slides.py                 5 s 步长抽帧 + 投影区裁切 + 帧差找换页
│   ├── frames.py                 等距抽 24 张细节帧（读公式用）
│   ├── asr.py                    faster-whisper large-v3，1800 s 分块断点续跑
│   └── transcript.py             JSON → 带时间戳纯文本（只落 _local/）
└── _local/                       ⚠ 不提交（.gitignore）：视频、ASR、关键帧、模型
```

`_local/` 内容（仅本机，可复现）：

- `media/2025.2.25.mp4`（535,553,133 字节）
- `asr/l1.json`、`asr/l1.srt`、`asr/l1_transcript.txt`（910 段 / 8,961 词）
- `frames/probe/p0[0-7]_t*.jpg`（8 张判形态抽帧）、`frames/slides/s*.jpg`（106 张变化点，含前 6 分钟会场镜头）

## 4 复现

命令都在条目根目录执行；脚本只读 `_local/`，不写仓库其他位置。

```bash
# 1 取视频（PACM 页内直链；535,553,133 字节）
mkdir -p _local/media
curl -C - -o _local/media/2025.2.25.mp4 \
  'https://archive.ymsc.tsinghua.edu.cn/ftp/talk/The_Langlands_program_for_Classical_Groups/2025.2.25.mp4'

# 2 判形态（时长 + 8 帧）
python tools/probe.py

# 3 找换页（5 s 步长、投影区帧差）
python tools/slides.py

# 4 转写（GPU；无 CUDA 时 VLN_DEVICE=cpu VLN_COMPUTE=int8）
VLN_MODEL=<large-v3 目录> VLN_DEVICE=cuda VLN_COMPUTE=float16 python tools/asr.py

# 5 转写结果转带时间戳纯文本
python tools/transcript.py

# 6 生成 PDF（两遍）
cd notes
xelatex -interaction=nonstopmode -jobname=VLN-007_讲义导读_v1 main.tex
xelatex -interaction=nonstopmode -jobname=VLN-007_讲义导读_v1 main.tex
```

## 5 闸门结果（2026-12-13）

| 闸门 | 结果 |
|---|---|
| `xelatex` 两遍 | 0 error；0 Overfull（2 处 Underfull 为表格断行，非版面溢出） |
| 页数 | 7 页 |
| 时间轴 | 20 条首尾相接，覆盖 00:00:00–01:00:04（脚本断言 `t0` 等于上一条 `t1`） |
| 公式抽核 | 7 张幻灯片逐字比对（00:22:00 / 00:25:15 / 00:30:50 / 00:36:05 / 00:44:10 / 00:49:10 / 00:58:30），另对照 00:55:26、00:58:06 两页口述 |
| 术语一致性 | `notes/main.tex` 术语表 18 行与 `source/terms.tsv` 对应行首次出现时间一致 |

## 6 已知局限

- **未逐句回听**：转写是 ASR（large-v3 在 3,604.3 s 上跑）；英文直引仍是 ASR 原文。
- **专名已按通行拼写改正**：转写把 Serre / Gross / Ngô Bảo Châu / Henniart / Kottwitz–Shelstad /
  Takeda 等写错（清单见 `notes/main.tex` §7）；哈佛师承一句转写太糊，正文不点名。
- **幻灯片未逐页转写**：按 PACM 口径只做中文导读；106 个变化点只用于定位章节，不代表 106 页。
- **前 4 分钟是主持人介绍**（丘成桐），导读只作背景一句带过。
- **第二讲未做**：讲者明说周四继续，Arthur 之后的整体情形与稳定迹公式技术内容不在本讲。

## 7 队列

`13_lecture_notes/queue/视频语料队列.tsv` 中 V09 行（seq 15）：PACM Gan 2025 第 1 讲，已完成；
V10（seq 16，第 2 讲，`2025.2.27.mp4`，1191 MB）是下一个单元。

## 8 引用格式

```
Gan, Wee Teck. The Langlands program for Classical Groups（第 1 讲）.
华罗庚讲座, Tsinghua YMSC, 2025-02-25. 录像 01:00:04.
数译《视频讲义专栏》VLN-007 导读（2026-12-13）.
```

正文引用讲者观点时一律带 `[t=hh:mm:ss]`，可据此回录像核对。

## 9 权利

讲者观点与幻灯片内容归讲者；本导读的中文叙述、章节结构、时间轴与术语对齐为整理者自产，
以 CC BY 4.0 发布。**幻灯片截图、关键帧与录像不入仓**；按 PACM 页面声明不发布逐字稿、不做英中对照。
