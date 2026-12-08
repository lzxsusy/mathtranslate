# KIT-001 · Frenkel 2008 · Introduction to the Langlands Program, I

KITP 迷你项目 **Gauge Theory and Langlands Duality**（2008-07-21 起）的开场讲，
Edward Frenkel 用一张三栏表把数论、$\mathbb{F}_q$ 上曲线、黎曼面并排放，再把
"伽罗瓦群 ↔ 基本群"的类比推到朗兰兹对应。这一讲是两场 KITP 研究会（2008 / 2010）
的地图，也是整套 KIT 语料的入口。

## 元数据

| 项 | 值 |
|---|---|
| 编号 | `KIT-001` |
| 系列 | KITP KIT-2008（P0） |
| 讲者 | Edward Frenkel（UC Berkeley） |
| 标题 | Introduction to the Langlands Program, I |
| 日期 | 2008-07-21 |
| 时长 | 61 分 30 秒（录像 3690 s） |
| 形态 | **黑板讲授**（录像 640×480 低码率）+ **手写讲义 6 页**（纯扫描，无文字层） |
| 来源 | `https://online.itp.ucsb.edu/online/langlands-m08/frenkel1/` |
| 讲义 PDF | `.../frenkel1/pdf/Frenkel1_Langlands_KITP.pdf`（697 KB） |
| 录像 | `.../download/langlands_m08/frenkel1/snd/Frenkel1_Langlands_KITP.mov`（32.2 MB） |
| 音频 | 同上 `.m4b`（16.6 MB） |
| 等级 | B（中文重述，非讲者审定） |
| 权利 | **仅导读**：不发布逐字稿、不翻印手写页；见 `../../视频语料排队_2026-11.md §5` |

## 产物

| 路径 | 内容 |
|---|---|
| `notes/main.tex` | 中文要点笔记源文件（`ctexart` + `amsmath`） |
| `notes/KIT-001_讲义笔记_v1.pdf` | 编译产物，4 页 |
| `source/timeline.jsonl` | 章节时间轴：`t0/t1`、中文小标题、对应讲义页 |
| `source/terms.tsv` | 本讲术语（19 条），含英文与出处页 |
| `source/pageinfo.json` | 讲义 PDF 逐页信息（页数、尺寸、文字层字符数=0） |
| `source/board_changes.json` | 每 10 s 抽帧的帧差序列与换板峰值 |
| `source/asr.json` / `.srt` | 英文转写（**内部用**，`.gitignore` 排除，不发布） |
| `tools/` | `fetch.py` `get_model.py` `pages.py` `frames.py` `asr.py` `timeline.py`（路径全走环境变量，见 `tools/README.md`） |

`_local/` 存讲义 PDF、音频、录像、渲染页、抽帧，已 gitignore。

## 复现

```bash
# 0) 环境：仓库根下的 python（含 PyMuPDF / faster-whisper / av）
cd 13_lecture_notes/KIT-001_kavli2008_frenkel_intro/tools
# 1) 下载（KITP 单连接限速 ~20 KB/s，脚本用 16 路 HTTP range 并发，实测 ~210 KB/s）
python fetch.py frenkel1 --video
# 1b) 模型（HF 直连不通；镜像单流会卡在 768 MB，16 路几分钟）
python get_model.py Systran/faster-whisper-large-v3 ../_local/models/large-v3
# 2) 讲义页渲染（200 dpi）
python pages.py 200
# 3) 抽帧找换板（每 10 s，阈值 6.0）
python frames.py 10 6
# 4) 转写（需要 GPU；模型走 HF 镜像）
HF_ENDPOINT=https://hf-mirror.com KIT_MODEL=large-v3 python asr.py
# 5) 编译
cd ../notes && xelatex main.tex && xelatex main.tex
```

## 这一讲讲了什么（给没时间看的人）

1. 三栏表：$\mathbb{Q}$ / $\mathbb{F}_q(X)$ / 黎曼面 $\Sigma$，以及素理想、剩余域、
   整数环的逐行对应。
2. 特征分岔：$\mathbb{Q}$ 特征 0，$\mathbb{F}_q$ 特征 $p$；几何 Langlands 就是
   "把这套搬到特征 $p$ 的曲线上"，物理来源是 S-对偶与镜像对称。
3. 伽罗瓦表示来自代数簇的上同调（椭圆曲线给出二维 motivic 表示）。
4. 类比 $\operatorname{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})\leftrightarrow\pi_1(\Sigma,\sigma)$，
   分歧对应 punctures。
5. 朗兰兹对应：$n$ 维 motivic 伽罗瓦表示 ↔ $\mathrm{GL}_n(\mathbb{A}_\mathbb{Q})$ 的
   尖点自守表示；数值证据是 Frobenius 特征值 ↔ Hecke 特征值。

## 已知限制

- 录像只有 640×480，黑板小字不可靠；数学内容以**手写讲义**为准（讲义页比录像清楚）。
- 讲义 p.6 是空白页，只有铅笔涂痕，不进笔记。
- `[t=]` 锚点由转写 + 换板峰值定位，精确到 ±10 s；引用讲者原话请以录像为准。
