# VLN-010 · Simpson 2024 · Twistor families of connections…（第 2 讲）

> **类型**：`video-notes`（讲义导读 + 自绘示意图，非逐字稿）
> **状态**：`notes/` 已交付（7 页 PDF + LaTeX 源，含 2 张自绘 TikZ 图）；转写与录像仅存本机 `_local/`
> **质量等级**：**B 级** —— 全片转写 + 时间轴 + 18 处幻灯片抽核 + 官方讲义 §3–§4 逐式互校；未逐句回听
> **整理日期**：2026-12-16
> **规范**：`04_playbook/24_视频讲义提取与笔记规范_v1.md`

## 1 元数据

| 字段 | 值 |
|---|---|
| `id` | VLN-010 |
| `题名` | Twistor families of connections, Higgs bundle calculations and applications to spectral varieties in the geometric Langlands correspondence（第 2 讲） |
| `讲者/机构` | Carlos Simpson / CNRS, Université Côte d'Azur |
| `场合` | 陈省身冠名讲座（Chern Lectures II），YMSC, Tsinghua University；两讲之二 |
| `日期` | 2024-05-30（第 1 讲 2024-05-28，见 VLN-009） |
| `来源` | PACM 页内直链 `archive.ymsc.tsinghua.edu.cn/ftp/talk/Twistor_families_of_connections_Higgs_bundle_calculations_and_applications_to_spectral_varieties_in_the_geometric_Langlands_correspondence/2024.5.30.mp4` |
| `时长` | **01:15:19**（实测 4,519.5 s；排队表原估 71 min） |
| `讲义规模` | 官方讲义 PDF（YMSC 站，四节 15 页）§3–§4 即本讲内容；投影幻灯片 156 个换页/变化点（5 s 帧差）；本导读抽核 18 处幻灯片，未逐页转写 |
| `语言` | 幻灯片 en + 音轨 en；导读中文 |
| `形式` | 投影幻灯片（1920×1080，左放映右教室机位），非电子手写 |
| `提取日期` | 2026-12-16 |
| `工具链` | curl 直链 / PyAV 19.0.2 / faster-whisper large-v3（CTranslate2, float16, CUDA, RTX 3060）1,136 段 / 10,881 词 |
| `质量等级` | B |
| `权利` | 讲者观点与幻灯片内容归讲者；本导读自撰（CC BY 4.0）。**录像、抽帧、官方讲义 PDF 不入仓**；按 PACM 口径不出逐字稿 |
| `复核` | 2026-12-16，抽核 18 处幻灯片（计算设置、DPS 定理、Hitchin 纤维、wobbly 除子、Kummer 166 构形、抛物权 1/2 与 1/4、3/4 等）与官方讲义逐式比对 |

## 2 本讲在做什么

陈省身讲座两讲中的第二讲，对应官方讲义 §3（高阶直接像）与 §4（Donagi–Pantev program）：

1. **回顾调和丛与抛物扩张（00:02:42–00:14:00）**：Hitchin 方程→Hermitian–Yang–Mills–Higgs；
   tame、弱留数条件、抛物扩张 E_{a_1,…,a_k}；Mochizuki 定理 3.1 的抛物 Chern 类判据。
2. **Twistor D-模与高阶直接像（00:14:00–00:19:00）**：Sabbah–Mochizuki 的 Rees 构造 /
   Mellin 变换 / 六函子形式；λ=0 纤维对应高阶直接像 Higgs 丛。
3. **相对 L² Dolbeault 复形（00:16:59–00:29:25）**：D=D^vert+D^horiz 设定；
   DOL_{L²}(X/Y,E)_b = (W_0E_{b,vert} --φ^{X/Y}--> W_{-2}E_{b,vert}⊗Ω¹(log D))；
   DPS 2016 定理 3.2；孤立零点时复形退化为支撑在谱簇 Z=Zero(φ^{X/Y}) 上的商层 G。
4. **几何 Langlands 谱数据与 Donagi–Pantev program（00:29:25–00:52:05）**：
   wobbly 除子 W 与 very stable 丛；T*X ~ M_H 双有理、Hitchin 纤维作为谱覆盖
   （亏格 2 时次数 2^{3g-3}=8）；爆破 Prym Y→X；电–磁对偶给出对偶线丛 L；
   D–P 猜想与 rank 2 结果（arXiv:1910.02357、2403.17045）。
5. **亏格 2 显式构造（00:52:05–01:03:18）**：Narasimhan–Ramanan 的 X(0)=P³、X(1)；
   Kummer 166 构形；奇次 α=1/2 借 6d 次覆盖算 Chern 类；偶次 tacnode 处
   权重 1/2 及 1/4 或 3/4；Hecke 特征层性质用高阶直接像验证。
6. **挑战与问答（01:03:18–01:15:19）**：六项推广挑战；覆盖次数公式、两讲关系、
   抛物权分母与分歧、wobbly 奇点与幂零阶、三重点局部贡献。

导读正文见 `notes/main.tex` / `notes/VLN-010_讲义导读_v1.pdf`。

## 3 产出清单

```
VLN-010_simpson2024_twistor_p2/
├── README.md                     本文件
├── notes/
│   ├── main.tex                  LaTeX 源（xelatex，两遍 0 error、0 Overfull）
│   └── VLN-010_讲义导读_v1.pdf     7 页；含 2 张自绘示意图，不含任何幻灯片截图
├── source/
│   ├── timeline.jsonl            22 条（t0/t1 秒 + hh:mm:ss + 中文小标题 + 要点 + 讲义/SY 映射），
│   │                             首尾相接覆盖 0–4519 s
│   └── terms.tsv                 44 条（库内已有 4 条沿用，新登记 40 条）
├── tools/
│   ├── README.md                 复现说明（命令逐条可复制）
│   ├── paths.py                  路径约定（环境变量，无本机绝对路径）
│   ├── probe.py                  时长 + 8 帧判形态
│   ├── slides.py                 5 s 步长抽帧 + 屏幕区裁切 + 帧差找换页
│   ├── frames.py                 等距抽细节帧
│   ├── asr.py                    faster-whisper large-v3，1800 s 分块断点续跑
│   └── transcript.py             JSON → 带时间戳纯文本（只落 _local/）
└── _local/                       ⚠ 不提交（.gitignore）：视频、ASR、关键帧、官方讲义 PDF
```

`_local/` 内容（仅本机，可复现）：

- `media/2024.5.30.mp4`（1,166,629,335 字节）
- `asr/l1.json`、`asr/l1.srt`、`asr/l1_transcript.txt`（1,136 段 / 10,881 词）
- `frames/probe/p0[0-7]_t*.jpg`（8 张判形态）、`frames/slides/s*.jpg`（156 个变化点）
- 官方讲义 PDF（仅本机核对用）：`VLN-009…/_local/deck/ymsc_lecture_notes.pdf`（共用，15 页）

## 4 复现

命令都在条目根目录执行；脚本只读 `_local/`，不写仓库其他位置。

```bash
# 1 取视频（PACM 页内直链；1,166,629,335 字节；curl -I 可先核对 Content-Length）
mkdir -p _local/media
curl -C - -o _local/media/2024.5.30.mp4 \
  'https://archive.ymsc.tsinghua.edu.cn/ftp/talk/Twistor_families_of_connections_Higgs_bundle_calculations_and_applications_to_spectral_varieties_in_the_geometric_Langlands_correspondence/2024.5.30.mp4'

# 2 判形态（时长 + 8 帧）
python tools/probe.py

# 3 找换页（5 s 步长；屏幕区裁切 VLN_BOX=10,35,1340,1035）
VLN_BOX=10,35,1340,1035 python tools/slides.py

# 4 转写（GPU；无 CUDA 时 VLN_DEVICE=cpu VLN_COMPUTE=int8）
VLN_MODEL=<large-v3 目录> VLN_DEVICE=cuda VLN_COMPUTE=float16 python tools/asr.py

# 5 转写结果转带时间戳纯文本
python tools/transcript.py

# 6 生成 PDF（两遍）
cd notes
xelatex -interaction=nonstopmode -jobname=VLN-010_讲义导读_v1 main.tex
xelatex -interaction=nonstopmode -jobname=VLN-010_讲义导读_v1 main.tex
```

## 5 闸门结果（2026-12-16）

| 闸门 | 结果 |
|---|---|
| `xelatex` 两遍 | 0 error；0 Overfull；0 Underfull |
| 页数 | 7 页 |
| 时间轴 | 22 条首尾相接，覆盖 00:00:00–01:15:19（脚本断言 `t0` 等于上一条 `t1`） |
| 幻灯片抽核 | 18 处逐字比对（含 00:03:05 / 00:06:05 / 00:10:30 / 00:13:45 / 00:17:00 / 00:20:55 / 00:25:40 / 00:29:25 / 00:33:20 / 00:36:20 / 00:37:35 / 00:44:55 / 00:47:10 / 00:49:50 / 00:52:05 / 00:56:00 / 01:00:30 / 01:02:50） |
| 术语一致性 | `notes/main.tex` 术语表与 `source/terms.tsv` 对应行首次出现时间一致 |

## 6 已知局限

- **未逐句回听**：转写是 ASR（large-v3 在 4,519.5 s 上跑）；英文直引仍是 ASR 原文。
- **专名已按讲义与通行拼写改正**：Cattani–Kaplan–Schmid、Kashiwara–Kawai、
  Narasimhan–Ramanan、Tjurin、Newstead、Kummer、trope、tacnode、Mochizuki–Sabbah、
  Donagi–Pantev、Drinfeld、Laumon、Gaitsgory、Arinkin、Grothendieck–Riemann–Roch。
- **幻灯片未逐页转写**：按 PACM 口径只做中文导读；156 个变化点只用于定位章节，
  不代表 156 页（幻灯片有动画 build），实际抽核 18 处。
- **抛物权重的来源**：奇次 α=1/2、偶次 1/2 与 1/4 或 3/4 是讲者经试验/搜索所得，
  讲者明确说是 guess；本导读照录，未补证明。
- **Hecke 特征层幻灯片被跳过**：讲者说「let me skip this slide」，细节留到次周；
  本导读只按口述与讲义 §4.3.2 概括。
- **单讲**：本讲是两讲系列末讲；第 1 讲见 VLN-009。

## 7 队列

`13_lecture_notes/queue/视频语料队列.tsv` 中 V12 行（seq 18）：PACM Simpson 2024
Twistor 第 2 讲，已完成。下一单元为 V13（seq 19，PACM Simpson 2024
nonabelian Hodge 单讲，2024.5.24.mp4）。

## 8 引用格式

```
Simpson, Carlos. Twistor families of connections, Higgs bundle calculations and
applications to spectral varieties in the geometric Langlands correspondence（第 2 讲）.
陈省身冠名讲座, Tsinghua YMSC, 2024-05-30. 录像 01:15:19.
数译《视频讲义专栏》VLN-010 导读（2026-12-16）.
```

正文引用讲者观点时一律带 `[t=hh:mm:ss]`，可据此回录像核对。

## 9 权利

讲者观点与幻灯片内容归讲者；本导读的中文叙述、章节结构、时间轴、自绘示意图与术语对齐
为整理者自产，以 CC BY 4.0 发布。**幻灯片截图、关键帧、录像与官方讲义 PDF 不入仓**；
按 PACM 页面声明不发布逐字稿、不做英中对照。
