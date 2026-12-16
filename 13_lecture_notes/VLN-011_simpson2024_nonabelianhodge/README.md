# VLN-011 · Simpson 2024 · Current topics in nonabelian Hodge theory

> **类型**：`video-notes`（讲义导读 + 自绘示意图，非逐字稿）
> **状态**：`notes/` 已交付（8 页 PDF + LaTeX 源，含 1 张自绘 TikZ 图）；转写与录像仅存本机 `_local/`
> **质量等级**：**B 级** —— 全片转写 + 时间轴 + 35 处幻灯片抽核；未逐句回听
> **整理日期**：2026-12-16
> **规范**：`04_playbook/24_视频讲义提取与笔记规范_v1.md`

## 1 元数据

| 字段 | 值 |
|---|---|
| `id` | VLN-011 |
| `题名` | Current topics in nonabelian Hodge theory |
| `讲者/机构` | Carlos Simpson / CNRS, Université Côte d'Azur |
| `场合` | Online Colloquium（周五现代数学报告），Tsinghua YMSC；Zoom 线上 |
| `日期` | 2024-05-24（周五 16:30–17:30） |
| `来源` | PACM 页内直链 `archive.ymsc.tsinghua.edu.cn/ftp/talk/Current_topics_in_nonabelian_Hodge_theory/2024.5.24.mp4` |
| `时长` | **01:00:16**（实测 3,616.4 s；排队表原估 60 min） |
| `讲义规模` | 投影幻灯片 `colloquium.pdf` 共 59 页（屏幕共享）；5 s 步长帧差得 150 个变化点；本导读抽核 35 处幻灯片 |
| `语言` | 幻灯片 en + 音轨 en；导读中文 |
| `形式` | 投影幻灯片（1394×846 屏幕共享，右讲者小窗；PDF 浏览器显示页码） |
| `提取日期` | 2026-12-16 |
| `工具链` | curl 直链 / PyAV 19.0.2 / faster-whisper large-v3（CTranslate2, float16, CUDA, RTX 3060）670 段 / 9,208 词 |
| `质量等级` | B |
| `权利` | 讲者观点与幻灯片内容归讲者；本导读自撰（CC BY 4.0）。**录像、抽帧不入仓**；按 PACM 口径不出逐字稿 |
| `复核` | 2026-12-16，抽核 35 处幻灯片（定义、定理/猜想、人名与文献） |

## 2 本讲在做什么

这是 Simpson 在清华 YMSC 周五现代数学报告的线上综述，梳理非 Abel Hodge 理论近年的方向：

1. **基础架构（00:03:52–00:14:05）**：三个模空间 M_B / M_dR / M_H；Riemann–Hilbert、
   非 Abel Hodge 对应、Kähler 形式性；形式同构（Goldman–Millson）与 Hitchin 局部芽；
   twistor 空间、Deligne–Hitchin 黏合、首选截面法丛 O(1)^d（weight 1）。
2. **NAMHS（00:14:05–00:17:55）**：Katzarkov–Pantev–Simpson 2000 的非 Abel 混合 Hodge
   结构；Toën 的 schematic homotopy type、Wallbridge 的高阶 Tannakian 对偶、Anel–Toën
   的完美复形模叠、Porta–Yu–Holstein 等的导出模叠。
3. **Motivic points（00:17:55–00:26:42）**：来自几何的局部系统；M_B(Q̄)∩M_dR(Q̄) 点
   都是 motivic 的猜想（Grothendieck period 类比）；rigid⇒motivic；Esnault–Groechenig
   的整性定理；Langer–Simpson rank 3 / SU(2,1) 推论。
4. **有限 braid 轨道与紧分支（00:26:42–00:36:20）**：Lam–Landesman–Litt 的 k≤6 与
   Katz 中卷积；Deroin–Tholozan–Toulisse 的 SU(p,q) 紧分支；Dubas 的 upward middle
   convolution 猜想；uniformization 的 Yau 定理推广与 Patel 的经典 Hermitian 对称空间。
5. **P=W（00:36:20–00:42:09）**：MHS 不保持；de Cataldo–Hausel–Migliorini 的 perverse
   Leray 滤过；Maulik–Shen、Hausel–Mellit–Minets–Schiffmann 等定理；几何 P=W 猜想。
6. **无穷远、twistor 重述与拟射影（00:42:09–00:52:49）**：Mazzeo–Swoboda–Weiss–Witt
   的渐近 / exact WKB；Parreau 的 harmonic maps to buildings；实群与 Cayley 对应；
   λ-连接、Deligne 黏合、四元数、preferred sections；mixed twistor weight 0/1/2。
7. **foliation 与特征 p（00:52:49–01:00:16）**：非 Abel Hodge foliation 的最新宣布；
   Mochizuki–Sabbah 的 wild 情形；Ogus–Vologodsky、Faltings 小表示、Lan–Sheng–Zuo 的
   Higgs–de Rham flow；Fargues–Fontaine 曲线类比与次周讲座预告。

导读正文见 `notes/main.tex` / `notes/VLN-011_讲义导读_v1.pdf`。

## 3 产出清单

```
VLN-011_simpson2024_nonabelianhodge/
├── README.md                     本文件
├── notes/
│   ├── main.tex                  LaTeX 源（xelatex，两遍 0 error、0 Overfull）
│   └── VLN-011_讲义导读_v1.pdf     8 页；含 1 张自绘示意图，不含任何幻灯片截图
├── source/
│   ├── timeline.jsonl            27 条（t0/t1 秒 + hh:mm:ss + 中文小标题 + 要点），
│   │                             首尾相接覆盖 0–3616 s
│   └── terms.tsv                 49 条（库内已有 6 条沿用，新登记 43 条）
├── tools/
│   ├── README.md                 复现说明（命令逐条可复制）
│   ├── paths.py                  路径约定（环境变量，无本机绝对路径）
│   ├── probe.py                  时长 + 8 帧判形态
│   ├── slides.py                 5 s 步长抽帧 + 幻灯片区裁切 + 帧差找换页
│   ├── frames.py                 等距抽细节帧
│   ├── asr.py                    faster-whisper large-v3，1800 s 分块断点续跑
│   └── transcript.py             JSON → 带时间戳纯文本（只落 _local/）
└── _local/                       ⚠ 不提交（.gitignore）：视频、ASR、关键帧
```

`_local/` 内容（仅本机，可复现）：

- `media/2024.5.24.mp4`（293,730,550 字节）
- `asr/l1.json`、`asr/l1.srt`、`asr/l1_transcript.txt`（670 段 / 9,208 词）
- `frames/probe/p0[0-7]_t*.jpg`（8 张判形态）、`frames/slides/s*.jpg`（150 个变化点）

## 4 复现

命令都在条目根目录执行；脚本只读 `_local/`，不写仓库其他位置。

```bash
# 1 取视频（PACM 页内直链；293,730,550 字节；curl -I 可先核对 Content-Length）
mkdir -p _local/media
curl -C - -o _local/media/2024.5.24.mp4 \
  'https://archive.ymsc.tsinghua.edu.cn/ftp/talk/Current_topics_in_nonabelian_Hodge_theory/2024.5.24.mp4'

# 2 判形态（时长 + 8 帧）
python tools/probe.py

# 3 找换页（5 s 步长；幻灯片区裁切 VLN_BOX=24,96,1048,816）
VLN_BOX=24,96,1048,816 python tools/slides.py

# 4 转写（GPU；无 CUDA 时 VLN_DEVICE=cpu VLN_COMPUTE=int8）
VLN_MODEL=<large-v3 目录> VLN_DEVICE=cuda VLN_COMPUTE=float16 python tools/asr.py

# 5 转写结果转带时间戳纯文本
python tools/transcript.py

# 6 生成 PDF（两遍）
cd notes
xelatex -interaction=nonstopmode -jobname=VLN-011_讲义导读_v1 main.tex
xelatex -interaction=nonstopmode -jobname=VLN-011_讲义导读_v1 main.tex
```

## 5 闸门结果（2026-12-16）

| 闸门 | 结果 |
|---|---|
| `xelatex` 两遍 | 0 error；0 Overfull；0 Underfull |
| 页数 | 8 页 |
| 时间轴 | 27 条首尾相接，覆盖 00:00:00–01:00:16（脚本断言 `t0` 等于上一条 `t1`） |
| 幻灯片抽核 | 35 处逐字比对（p.1–p.59 主要页面：标题、Synopsis、Moduli spaces、Correspondences、Formal isomorphisms、Twistor space、NAMHS、Approaches、Motivic points、Rigid、Esnault–Groechenig、Lam–Landesman–Litt、Deroin–Tholozan–Toulisse、Upward middle convolution、Uniformization、P=W、Geometric P=W、Structure at infinity、Parreau、Real groups、Hodge moduli space、Deligne glueing、Preferred sections、Weight 1、Twistor of quaternionic manifold、Hitchin hyperkähler、Identification、Quasiprojective、Mixed twistor、NH foliation、Mochizuki–Sabbah、Donagi–Pantev、Characteristic p、Higgs–de Rham flow、Next week's talks） |
| 术语一致性 | `notes/main.tex` 术语表与 `source/terms.tsv` 对应行首次出现时间一致 |

## 6 已知局限

- **未逐句回听**：转写是 ASR（large-v3 在 3,616.4 s 上跑）；英文直引仍是 ASR 原文。
- **专名已按通行拼写改正**（Toën、Wallbridge、Anel–Toën、Porta–Yu–Holstein、
  Lam–Landesman–Litt、Deroin–Tholozan–Toulisse、Greb–Kebekus–Peternell–Taji、
  Mazzeo–Swoboda–Weiss–Witt、Gaiotto–Moore–Neitzke、Burger–Iozzi–Parreau–Pozzetti、
  Loray、Masa-Hiko Saito、Zhi Hu、Pengfei Huang、Runhong Zong、Dimakis、
  Esnault–Groechenig、Lan–Sheng–Zuo、Ogus–Vologodsky、Faltings、Scholze 等）；
  个别名字在 ASR 中拼接破碎，已按幻灯片与文献通行写法回改。
- **本讲是综述**：多数结果是讲者转述他人工作，讲者本人自认在特征 p / p-adic 部分非专家；
  本导读不对这些结果作独立核验，只记录讲者表述。
- **部分最新结果尚未写定**：foliation property 的一般情形（Dimakis；Esnault–Groechenig）
  是讲者口头转述的「announced」，未引 preprint。
- **幻灯片未逐页转写**：按 PACM 口径只做中文导读；150 个变化点只用于定位章节，
  实际抽核 35 处；页码由 PDF 浏览器工具栏读出，个别页显示为上下页拼屏。
- **单讲**：本讲与 VLN-009/VLN-010 同作者、相隔数天；讲者在结尾说明这是次周 YMSC
  系列讲座的预告，官方讲义 PDF 见 VLN-009/VLN-010。

## 7 队列

`13_lecture_notes/queue/视频语料队列.tsv` 中 V13 行（seq 19）：PACM Simpson 2024
nonabelian Hodge 单讲，已完成。下一单元为 V14（seq 20，PACM Lin Chen 2023
Intro GL 第 1 讲，95 min）。

## 8 引用格式

```
Simpson, Carlos. Current topics in nonabelian Hodge theory.
Online Colloquium, Tsinghua YMSC, 2024-05-24. 录像 01:00:16.
数译《视频讲义专栏》VLN-011 导读（2026-12-16）.
```

正文引用讲者观点时一律带 `[t=hh:mm:ss]`，可据此回录像核对。

## 9 权利

讲者观点与幻灯片内容归讲者；本导读的中文叙述、章节结构、时间轴、自绘示意图与术语对齐
为整理者自产，以 CC BY 4.0 发布。**幻灯片截图、关键帧与录像不入仓**；
按 PACM 页面声明不发布逐字稿、不做英中对照。
