# VLN-008 · Gan 2025 · The Langlands program for Classical Groups（第 2 讲）

> **类型**：`video-notes`（讲义导读，非逐字稿）
> **状态**：`notes/` 已交付（9 页 PDF + LaTeX 源）；转写与录像仅存本机 `_local/`
> **质量等级**：**B 级** —— 全片转写 + 时间轴 + 十九处幻灯片抽核；未逐句回听
> **整理日期**：2026-12-14
> **规范**：`04_playbook/24_视频讲义提取与笔记规范_v1.md`

## 1 元数据

| 字段 | 值 |
|---|---|
| `id` | VLN-008 |
| `题名` | The Langlands program for Classical Groups |
| `讲者/机构` | Wee Teck Gan / National University of Singapore |
| `场合` | 华罗庚讲座（Hua Luogeng Distinguished Lecture Series），Tsinghua YMSC；两讲之二（末讲） |
| `日期` | 2025-02-27（第 1 讲 2025-02-25，见 VLN-007） |
| `来源` | PACM `pacm_lecture?html=The_Langlands_program_for_Classical_Groups.html` 页内直链 `2025.2.27.mp4` |
| `时长` | **01:08:25**（4,105.6 s）；正课 00:00:11–01:01:33，其后问答与主持通知至 01:08:23 |
| `讲义规模` | 幻灯片 35 个换页/变化点（5 s 步长帧差），未逐页转写；导读逐字抽核 19 处幻灯片 |
| `语言` | en + en（幻灯片英文，音轨英文） |
| `提取日期` | 2026-12-14 |
| `工具链` | PyAV 19.0.2 / faster-whisper large-v3（CTranslate2, float16, CUDA, RTX 3060）/ 5 s 帧差定位 |
| `质量等级` | B |
| `权利` | 讲者观点与幻灯片归讲者；本导读自撰（CC BY 4.0）。**幻灯片截图、关键帧、录像不入仓**；不出逐字稿 |
| `复核` | 2026-12-14，抽核 19 处幻灯片（含标题页、A27/A26/A25 定理与 ECR/LIR 页）|

## 2 本讲在做什么

这是华罗庚讲座两讲中的第二讲，也是末讲。它紧接第 1 讲（VLN-007）的「典型群 Langlands 纲领」框架，
专讲 Gan 与 Atobe、Ichino、Kaletha、Mínguez、Shin 的合作工作
《Local Intertwining Relations and Co-tempered A-Packets of Classical Groups》（2024-10，220 页）：

1. **Arthur 框架与条件性（00:00:11–00:10:38）**：Arthur（2012–2013）对拟分裂典型群建立局部与整体
   Langlands 猜想，但书中引用四个「待完成」预印本 A24–A27，并假设稳定迹公式可推广到扭曲情形。
   Moeglin–Waldspurger 补上扭曲稳定化（并覆盖 A24），仍留下**扭曲加权基本引理**未知。
   2023 年 5 月六人京都合住两周、2024 年 10 月交出 220 页预印本补齐 A25–A27；
   Arthur 的结果现在只条件于扭曲加权基本引理。
2. **回顾 Arthur 的谱分解（00:10:38–00:27:50）**：L² 离散谱含非缓增表示，故需把 L-参数扩大为
   A-参数（L_F×SL₂）；近等价类由椭圆 A-参数参数化；用整体互反可把猜想的 L_F 换成 GL 的尖点表示
   （SO_{2n+1} 的辛表示与外平方 L-函数）；局部 A-包由分量群 Irr(A(ψ_v)) 参数化。
3. **正规化与 Whittaker 数据、交织算子（00:27:50–00:40:59）**：内窥理论处处要选正规化；
   A27/A26 处理其相容性，A25 负责手造种子情形。
4. **A27 / A26（00:40:59–00:53:51）**：A27 对典型群证明 Arthur 归一化与 Shahidi 归一化在 λ=0 相同；
   A26 对扭化 GL_N 证明 θ_A=R_P(θ_{M,A})（LIR）。
5. **A25（00:53:51–01:01:36）**：用 Aubert–Zelevinsky 对合从缓增 L-包构造余缓增 A-包
   Π_ψ={AZ(π)}，证明存在修正后的双射 J(ψ):Π_ψ↔Irr(A_ψ)，使 ECR 与 LIR 成立；
   LIR 的标量计算试了 Hecke 代数近一年未成，最终用加强 A26 的办法解决。
6. **问答（01:01:36–01:08:23）**：分量群上的双射、扭曲加权基本引理（分裂情形由 Chaudouard–Laumon
   约 2008 年完成）、上一讲 Calabi–Yau 只是「讲故事」、京都两周与 A25 难点、次日讨论会通知。

导读正文见 `notes/main.tex` / `notes/VLN-008_讲义导读_v1.pdf`。

## 3 产出清单

```
VLN-008_gan2025_classicalgroups/
├── README.md                     本文件
├── notes/
│   ├── main.tex                  LaTeX 源（xelatex，两遍 0 error、0 Overfull）
│   └── VLN-008_讲义导读_v1.pdf     9 页；不含幻灯片图像
├── source/
│   ├── timeline.jsonl            25 条（t0/t1 秒 + hh:mm:ss + 中文小标题 + 出处），首尾相接覆盖 0–4105 s
│   └── terms.tsv                 37 条（库内已有 12 条，新登记/沿用前一条目 25 条）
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

- `media/2025.2.27.mp4`（1,191,378,232 字节）
- `asr/l2.json`、`asr/l2.srt`、`asr/l2_transcript.txt`（1,190 段 / 9,782 词）
- `frames/probe/p0[0-7]_t*.jpg`（8 张判形态抽帧）、`frames/slides/s*.jpg`（35 张变化点）、
  `frames/detail/d*.jpg`（补抽的 19 处关键页全文）

## 4 复现

命令都在条目根目录执行；脚本只读 `_local/`，不写仓库其他位置。

```bash
# 1 取视频（PACM 页内直链；1,191,378,232 字节）
mkdir -p _local/media
curl -C - -o _local/media/2025.2.27.mp4 \
  'https://archive.ymsc.tsinghua.edu.cn/ftp/talk/The_Langlands_program_for_Classical_Groups/2025.2.27.mp4'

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
xelatex -interaction=nonstopmode -jobname=VLN-008_讲义导读_v1 main.tex
xelatex -interaction=nonstopmode -jobname=VLN-008_讲义导读_v1 main.tex
```

## 5 闸门结果（2026-12-14）

| 闸门 | 结果 |
|---|---|
| `xelatex` 两遍 | 0 error；0 Overfull（4 处 Underfull 为表格断行，非版面溢出） |
| 页数 | 9 页 |
| 时间轴 | 25 条首尾相接，覆盖 00:00:00–01:08:25（脚本断言 `t0` 等于上一条 `t1`） |
| 公式抽核 | 19 处幻灯片逐字比对（含 00:01:35 / 00:09:00 / 00:13:25 / 00:19:30 / 00:21:55 / 00:26:00 / 00:31:05 / 00:34:10 / 00:40:00 / 00:42:30 / 00:46:30 / 00:49:00 / 00:52:55 / 00:53:50 / 00:55:50 / 00:59:00 / 01:00:25 / 01:01:00） |
| 术语一致性 | `notes/main.tex` 术语表与 `source/terms.tsv` 对应行首次出现时间一致 |

## 6 已知局限

- **未逐句回听**：转写是 ASR（large-v3 在 4,105.6 s 上跑）；英文直引仍是 ASR 原文。
- **专名已按通行拼写改正**：转写把 Moeglin–Waldspurger、Bing Liu、Chi-Heng Lo、Freydoon Shahidi、
  Chaudouard–Laumon、Aubert–Zelevinsky 等写错（清单见 `notes/main.tex` §7）；不确定的名字在正文中
  保留说明，不强行坐实。
- **幻灯片未逐页转写**：按 PACM 口径只做中文导读；35 个变化点只用于定位章节，不代表 35 页
  （幻灯片有动画 build，某些变化点抽到的是未出全的页面，故另补抽 19 张关键页）。
- **A27/A26/A25 的证明细节未展开**：讲者开场即说只讲问题与结果、不讲证明；
  本导读按讲者口述与幻灯片整理，未补写证明。
- **单讲**：本讲是两讲系列末讲；第 1 讲见 VLN-007。

## 7 队列

`13_lecture_notes/queue/视频语料队列.tsv` 中 V10 行（seq 16）：PACM Gan 2025 第 2 讲，已完成。
下一单元为 V11（seq 17，Simpson 2024 Twistor 第 1 讲，71 min）。

## 8 引用格式

```
Gan, Wee Teck. The Langlands program for Classical Groups（第 2 讲）.
华罗庚讲座, Tsinghua YMSC, 2025-02-27. 录像 01:08:25.
数译《视频讲义专栏》VLN-008 导读（2026-12-14）.
```

正文引用讲者观点时一律带 `[t=hh:mm:ss]`，可据此回录像核对。

## 9 权利

讲者观点与幻灯片内容归讲者；本导读的中文叙述、章节结构、时间轴与术语对齐为整理者自产，
以 CC BY 4.0 发布。**幻灯片截图、关键帧与录像不入仓**；按 PACM 页面声明不发布逐字稿、不做英中对照。
