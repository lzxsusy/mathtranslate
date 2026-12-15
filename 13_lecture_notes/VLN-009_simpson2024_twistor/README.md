# VLN-009 · Simpson 2024 · Twistor families of connections…（第 1 讲）

> **类型**：`video-notes`（讲义导读 + 自绘示意图，非逐字稿）
> **状态**：`notes/` 已交付（6 页 PDF + LaTeX 源，含 4 张自绘 TikZ 图）；转写与录像仅存本机 `_local/`
> **质量等级**：**B 级** —— 全片转写 + 时间轴 + 7 处板书抽核 + 官方讲义 PDF 双锚点；未逐句回听
> **整理日期**：2026-12-15
> **规范**：`04_playbook/24_视频讲义提取与笔记规范_v1.md`

## 1 元数据

| 字段 | 值 |
|---|---|
| `id` | VLN-009 |
| `题名` | Twistor families of connections, Higgs bundle calculations and applications to spectral varieties in the geometric Langlands correspondence |
| `讲者/机构` | Carlos Simpson / CNRS, Université Côte d'Azur |
| `场合` | 陈省身冠名讲座（Chern Lectures），YMSC, Tsinghua University；两讲之一 |
| `日期` | 2024-05-28（周二 10:30，清华西阶梯教室；第 2 讲 2024-05-30，队列 V12） |
| `来源` | PACM 页内直链 `archive.ymsc.tsinghua.edu.cn/ftp/talk/Twistor_families_of_connections_Higgs_bundle_calculations_and_applications_to_spectral_varieties_in_the_geometric_Langlands_correspondence/2024.5.28.mp4` |
| `时长` | **01:07:11**（实测 4,031.3 s；排队表原估 71 min） |
| `讲义规模` | 官方讲义 PDF 四节 15 页（YMSC 站）；板书 211 个变化点（5 s 帧差）；本导读抽核 7 处板书，未逐页转写 |
| `语言` | 音轨 en + 板书 en；导读中文 |
| `提取日期` | 2026-12-15 |
| `工具链` | curl 直链 / PyAV 19.0.2 / faster-whisper large-v3（CTranslate2, float16, CUDA, RTX 3060）449 段 / 6,608 词 |
| `质量等级` | B |
| `权利` | 讲者观点与板书内容归讲者；本导读自撰（CC BY 4.0）。**录像、抽帧、官方讲义 PDF 不入仓**；按 PACM 口径不出逐字稿 |
| `复核` | 2026-12-15，抽核 7 处板书（00:13:20 / 00:16:47 / 00:23:25 / 00:41:00 / 00:49:20 / 00:51:00 / 00:55:00）与官方讲义逐式比对 |

## 2 本讲在做什么

陈省身讲座两讲中的第一讲，对应官方讲义 §1–§2（含 §2.5）与 §3 的公式段：

1. **三个模空间与 λ-连接（00:02:19–00:09:04）**：M_B / M_dR / M_H 放进 Hodge 模空间
   M_Hod→A¹ 的形变；非 Abel Hodge 理论史（NS→DUY→Hitchin→Corlette→Simpson）。
2. **twistor 空间最小模型（00:09:04–00:18:46）**：四元向量空间 V ↔ P¹ 上斜率 1 半稳定
   丛 V≅O(1)^{⊕2d} 配无不动点对合 σ；Γ(P¹,V)^σ≅V_κ（讲义 Prop 2.1）；四元流形的
   twistor 性质 = preferred section 法丛 ⊕O(1)。
3. **Deligne 黏合（00:18:46–00:35:20）**：Tw(M_B^s)=M_Hod(X)⨿M_Hod(X̄) 沿 Gm 以
   λ↦λ⁻¹ 黏合成 M_DH→P¹；定理 M_DH≅Tw(M)（光滑点）；Deligne 来信轶事与
   Verbitsky 的奇点提醒；framed 版给出权重 0/1/2 分层。
4. **拟射影情形（00:35:20–00:57:30，本讲主旨）**：抛物权重与留数特征值在对应中
   互相混合（每 puncture 处 R³）；来源是 H¹(X) 混合 Hodge 结构的 weight 2 部分与
   Γ(P¹,O(2))^σ≅R³；Sabbah–Mochizuki 转移公式；黑板收束 ∇_λ=λ∂+∂̄+φ+λφ̄。
5. **问答（00:58:03–01:06:42）**：Q̄ 结构、特征 p / Fargues–Fontaine（Scholze 提法，
   讲者「I don't see a way」）、为何不预先固定抛物权重、Greb–Kebekus–Peternell–Taji
   uniformization 的余维条件。

导读正文见 `notes/main.tex` / `notes/VLN-009_讲义导读_v1.pdf`。

## 3 产出清单

```
VLN-009_simpson2024_twistor/
├── README.md                     本文件
├── notes/
│   ├── main.tex                  LaTeX 源（xelatex，两遍 0 error、0 Overfull）
│   └── VLN-009_讲义导读_v1.pdf   6 页；含 4 张自绘示意图，不含任何板书截图
├── source/
│   ├── timeline.jsonl            31 条（t0/t1 秒 + hh:mm:ss + 中文小标题 + 要点 + 综述/SY 映射），
│   │                             首尾相接覆盖 0–4031 s
│   └── terms.tsv                 40 条（库内已有 15 条沿用，新登记 25 条）
├── tools/
│   ├── README.md                 复现说明（命令逐条可复制）
│   ├── paths.py                  路径约定（环境变量，无本机绝对路径）
│   ├── probe.py                  时长 + 8 帧判形态
│   ├── slides.py                 5 s 步长抽帧 + 屏幕区裁切 + 帧差找换板
│   ├── frames.py                 等距抽细节帧
│   ├── asr.py                    faster-whisper large-v3，1800 s 分块断点续跑
│   └── transcript.py             JSON → 带时间戳纯文本（只落 _local/）
└── _local/                       ⚠ 不提交（.gitignore）：视频、ASR、关键帧、官方讲义 PDF
```

`_local/` 内容（仅本机，可复现）：

- `media/2024.5.28.mp4`（2,043,106,236 字节）
- `asr/l1.json`、`asr/l1.srt`、`asr/l1_transcript.txt`（449 段 / 6,608 词）
- `frames/probe/p0[0-7]_t*.jpg`（8 张判形态）、`frames/slides/s*.jpg`（211 个变化点）、
  `frames/detail/d*.jpg`（14 张定点细节帧，其中 7 张用于抽核）
- `deck/ymsc_lecture_notes.pdf` + `.txt`（官方讲义，YMSC 站，仅本机核对用）

## 4 复现

命令都在条目根目录执行；脚本只读 `_local/`，不写仓库其他位置。

```bash
# 1 取视频（PACM 页内直链；2,043,106,236 字节；curl -I 可先核对 Content-Length）
mkdir -p _local/media
curl -C - -o _local/media/2024.5.28.mp4 \
  'https://archive.ymsc.tsinghua.edu.cn/ftp/talk/Twistor_families_of_connections_Higgs_bundle_calculations_and_applications_to_spectral_varieties_in_the_geometric_Langlands_correspondence/2024.5.28.mp4'

# 2 判形态（时长 + 8 帧）
python tools/probe.py

# 3 找换板（5 s 步长；屏幕区裁切 VLN_BOX=16,224,1760,1396 已内置默认）
python tools/slides.py

# 4 转写（GPU；无 CUDA 时 VLN_DEVICE=cpu VLN_COMPUTE=int8）
VLN_MODEL=<large-v3 目录> VLN_DEVICE=cuda VLN_COMPUTE=float16 python tools/asr.py

# 5 转写结果转带时间戳纯文本
python tools/transcript.py

# 6 生成 PDF（两遍）
cd notes
xelatex -interaction=nonstopmode -jobname=VLN-009_讲义导读_v1 main.tex
xelatex -interaction=nonstopmode -jobname=VLN-009_讲义导读_v1 main.tex
```

## 5 闸门结果（2026-12-15）

| 闸门 | 结果 |
|---|---|
| `xelatex` 两遍 | 0 error；0 Overfull；0 Missing character |
| 页数 | 6 页 |
| 时间轴 | 31 条首尾相接，覆盖 00:00:00–01:07:11（生成脚本断言 `t0` 等于上一条 `t1`） |
| 板书抽核 | 7 处逐式比对（00:13:20 / 00:16:47 / 00:23:25 / 00:41:00 / 00:49:20 / 00:51:00 / 00:55:00），另与官方讲义 PDF 全文互校 |
| 术语一致性 | `notes/main.tex` 术语表与 `source/terms.tsv` 对应行首次出现时间一致 |

## 6 已知局限

- **未逐句回听**：转写是 ASR（large-v3 在 4,031.3 s 上跑）；英文直引仍是 ASR 原文。
- **专名已按通行拼写改正**：Chern、Wilfried Schmid（ASR 作 "Wilbur Smith"）、
  Verbitsky、Sabbah–Mochizuki、Fargues–Fontaine、Scholze；Q4 人名按已知系列校订为
  Greb–Kebekus–Peternell–Taji（置信度中等）；00:16:07 "Hitchin Carlita and the other
  two" 按四元 twistor 文献校为 Hitchin–Karlhede–Lindström–Roček（未坐实原话）。
- **黑板 ∇_λ 约定**：板书作 ∇_λ=λ∂+∂̄+φ+λφ̄，与官方讲义 §3 的写法互为共轭约定，
  导读按板书原样记录并注明。
- **00:02:50 "chaotic case"** 疑为 "p-adic case"，未能坐实，存疑照录。
- **本讲未涉及讲义 §4**（Donagi–Pantev 谱簇部分在第二讲，队列 V12）。

## 7 队列

`13_lecture_notes/queue/视频语料队列.tsv` 中 V11 行（seq 17）：PACM Simpson 2024
Twistor 第 1 讲，已完成。下一单元为 V12（seq 18，同系列第 2 讲，2024.5.30.mp4，
1,166,629,335 字节，已探明可下载）。

## 8 引用格式

```
Simpson, Carlos. Twistor families of connections, Higgs bundle calculations and
applications to spectral varieties in the geometric Langlands correspondence（第 1 讲）.
陈省身冠名讲座, Tsinghua YMSC, 2024-05-28. 录像 01:07:11.
数译《视频讲义专栏》VLN-009 导读（2026-12-15）.
```

正文引用讲者观点时一律带 `[t=hh:mm:ss]`，可据此回录像核对。

## 9 权利

讲者观点与板书内容归讲者；本导读的中文叙述、章节结构、时间轴、自绘示意图与术语对齐
为整理者自产，以 CC BY 4.0 发布。**板书截图、关键帧、录像与官方讲义 PDF 不入仓**；
按 PACM 页面声明不发布逐字稿、不做英中对照。
