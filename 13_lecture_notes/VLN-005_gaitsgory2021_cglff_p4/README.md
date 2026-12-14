# VLN-005 · Gaitsgory 2021 · Classical and geometric Langlands over function fields（第 4 讲）

> **类型**：`video-notes`（讲义导读，非逐字稿）
> **状态**：`notes/` 已交付（8 页 PDF + LaTeX 源）；转写与录像仅存本机 `_local/`
> **质量等级**：**B 级** —— 完整转写 + 时间轴 + 抽帧核对 9 处公式/定义；未逐句回听
> **整理日期**：2026-12-13
> **规范**：`04_playbook/24_视频讲义提取与笔记规范_v1.md`

## 1 来源

| 项 | 值 |
|---|---|
| 讲者 | Dennis Gaitsgory（Harvard） |
| 场合 | 华罗庚讲座（Hua Luogeng Lecture），Tsinghua University；系列第 4 讲 |
| 日期 | 2021-12-09 |
| 视频 | PACM 站点 `2021.12.9-1.mp4`（`pacm_lecture` 页内直链） |
| 时长 | **01:41:42**（6,102.5 s）；正课 00:00–01:00:00，01:02–01:04 技术休息，其余为问答 |
| 形态 | **电子手写**：Zoom 共享 iPad 白板（Notability），竖版；无幻灯片、无黑板；右下角页码 $k/N$ |
| 语言 | 讲义英文；音轨英文；Q&A 有听众提问 |
| 权利 | 讲者观点与手写内容归讲者；本仓内容为自产中文导读（CC BY 4.0）。**手写页截图、录像、关键帧不入仓** |

与第 1–3 讲（VLN-002/003/004）同一套 iPad 环境、同一系列，本讲开头的复习即第 3 讲的内容。
本讲是该系列从「搭入口」转向「逐个层论检验愿望」的一讲。

讲者在本讲末尾把 2021-12-16 那次称为「第四讲，也是本系列最后一讲」（`[t=01:02:15]`），
与本条目按站点文件名排出的「第 4 讲」序数不同；导读按任务口径记第 4 讲，正文提到下一次时写「下一次讲」。

> **系列说明（2026-12-13 去重复核）**：PACM 站点每个录制日上传两个切版。逐段对齐后的结论是：12.2-1 与 12.2-2 是同一讲（偏移 942 s）、12.7-1 与 12.7-2 是同一讲（偏移 505 s）、12.9-1 与 12.9-2 是同一文件（sha256 相同）、12.12-1 与 12.12-2 是同一讲（偏移 468 s）。**去重后本系列共 4 讲**：12.2（第 1 讲）、12.7（第 2 讲）、12.9（第 3 讲）、12.12（第 4 讲，最后一讲，讲者在 12.9 末尾原定 12-16 加开第四讲，实际在 12.12 收尾）。本栏既有的 VLN-003 用的是 12.2 的第二个切版（与 VLN-002 同一讲），VLN-004 用的是 12.7-1，因此本栏的连续编号比系列实际序数大 1；本条目沿用本栏编号，系列真实序数见上。若要把编号改回系列序数，需先把 VLN-003 合并进 VLN-002、把 VLN-004 改标第 2 讲——本夜未改动既有条目，留待 owner 定。

## 2 本讲在做什么

1. **复习与三个愿望（00:00:33–00:13:48）**：重列 D-模、Betti、平展三种层论及其「小」子范畴；
   把第 3 讲的愿望拆成三条——局部系统的叠 $\mathrm{LocSys}_n$、万有对象
   $\mathcal A\in\Qcoh(\mathrm{LocSys}_n)\otimes\Shv(X)$、$\Qcoh(\mathrm{LocSys}_n)$ 的作用等于大 Hecke 函子 $T$。
2. **技术插曲（00:07:55–00:10:25）**：范畴指稳定 $\infty$-范畴；张量积由双线性函子的泛性质刻画，
   $(B_1\text{-mod})\otimes(B_2\text{-mod})\simeq(B_1\otimes_E B_2)\text{-mod}$。
3. **D-模情形（00:14:22–00:37:51）**：Tanaka 对偶定义 $\mathrm{LocSys}^{\mathrm{dR}}_n$，秩 $n$ 条件自动满足；
   定理（Drinfeld–Gaitsgory）给出唯一的谱作用；随后写出几何 Langlands 猜想
   $\mathrm{D\text{-}mod}(\mathrm{Bun}_n)\simeq\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_n)$。
4. **Betti 情形（00:37:51–00:55:12）**：Tanaka 模板照用且自动落到局部常值层；但「$\mathcal A$ 的作用 $=T$」
   做不到，必须把自守侧缩到幂零奇异支撑子范畴（Nadler–Yun、AGKRRV），
   对应猜想为 Ben-Zvi–Nadler 版。
5. **接口与问答（00:55:12–01:40:56）**：三个「小理论」留待下一次统一处理，那才是接回经典理论的地方；
   问答覆盖三角范畴里的极限、Arthur $\mathrm{SL}_2$、$n=1$ 的练习、谱作用的证明（局部化与两类生成元）、
   量子 Langlands（twisted D-模、$1/\kappa$、FLE）与稳定 $\infty$-范畴的技术红利。

导读正文见 `notes/main.tex` / `notes/VLN-005_讲义导读_v1.pdf`。

## 3 产出清单

```
VLN-005_gaitsgory2021_cglff_p4/
├── README.md                     本文件
├── notes/
│   ├── main.tex                  LaTeX 源（xelatex，两遍 0 error / 0 overfull）
│   └── VLN-005_讲义导读_v1.pdf     8 页；不带手写页图像
├── source/
│   ├── timeline.jsonl            章节时间轴 43 条（t0/t1 秒 + hh:mm:ss + 中文小标题 + 出处）
│   └── terms.tsv                 术语 40 条（中英、等级、术语库依据、首次出现；其中新词 12 条）
├── tools/
│   ├── README.md                 复现命令
│   ├── paths.py                  路径约定（环境变量，无本机绝对路径）
│   ├── probe.py                  时长 + 8 帧判形态
│   ├── frames.py                 等距抽帧
│   ├── asr.py                    faster-whisper large-v3，分块断点续跑
│   └── transcript.py             由 json/srt 生成逐行转写
└── _local/                       ⚠ 不提交（.gitignore）：视频、ASR、关键帧、模型
```

`_local/` 内容（仅本机，可复现）：

- `media/2021.12.9-1.mp4`
- `asr/l4.json`、`asr/l4.srt`、`asr/l4_transcript.txt`（faster-whisper large-v3，974 个时间点 / 981 行）
- `frames/probe/p0[0-7]_t*.jpg`（8 张判形态抽帧）、`frames/detail/t*.jpg`（24 张公式抽核）

## 4 复现

```bash
# 1 取视频（PACM 页内直链；页面只要求免费观看，不得转载）
curl -C - -o _local/media/2021.12.9-1.mp4 \
  'https://archive.ymsc.tsinghua.edu.cn/ftp/talk/Classical_and_geometric_Langlands_over_function_fields/2021.12.9-1.mp4'

# 2 判形态（时长 + 8 帧）
python tools/probe.py

# 3 抽帧（公式核对用；约每 4 分钟一帧）
python tools/frames.py

# 4 转写（CPU int8；有 CUDA 且装了 cuBLAS 可用 VLN_DEVICE=cuda）
VLN_MODEL=<large-v3 目录> VLN_DEVICE=cpu VLN_COMPUTE=int8 python tools/asr.py
python tools/transcript.py

# 5 生成 PDF（两遍，交叉引用才稳定）
cd notes
xelatex -interaction=nonstopmode -jobname=VLN-005_讲义导读_v1 main.tex
xelatex -interaction=nonstopmode -jobname=VLN-005_讲义导读_v1 main.tex
```

## 5 闸门结果（2026-12-13）

| 闸门 | 结果 |
|---|---|
| `xelatex` 两遍 | 0 error；0 overfull；3 处 underfull（均为长表格列宽，非版面溢出） |
| 时间轴自洽 | 43 条首尾相接覆盖 0–6,102 s；全部 43 个边界时间戳逐一回对转写，无估算 |
| 正文时间戳 | 73 处 `[t=]`（去重 68 个）逐一核对，全部来自转写时间点，无估算 |
| 术语列数 | 40 行 × 9 列，与 `source/terms.tsv` 表头一致 |
| 公式抽核 | 9 处（见 `notes/main.tex` §方法与可信度） |

## 6 已知局限

- **未逐句回听**：转写为 ASR（large-v3，CPU）；英文直引仍是 ASR 原文，未做听感核对。
- **三处判读不确定**：$T$ 的移位项（手写板形状近 $[-(n-1)]$，数字不能确定，正文只写「移位」）；
  $\mathrm{loc}$ 的来源与目标（按手写板判读，讲者口述未逐字点明）；
  $n=1$ 论证里 $\mathrm{sym}^d$ 有限平展的确切作用（转写含混）。均已在正文标注。
- **署名差异**：Betti 情形的「当且仅当」定理，讲者口述先归 Nadler–Yun 后改口，手写板作 (NY, AGKRRV)；
  导读按手写板记，并在正文说明。
- **序数差异**：讲者把 2021-12-16 那次称为「第四讲、本系列最后一讲」，与站点文件排序不同（见 §1）。
- **不倾倒后续讲次**：restricted 版 $\mathrm{LocSys}$、两种 $\mathrm{Nilp}$ 的关系都只作预告，不引入后续内容。
- 手写页未转录：按 PACM 口径只做中文导读 + 术语 + 时间轴，公式仅转录进入导读的 9 处。

## 7 引用格式

```
Dennis Gaitsgory. Classical and geometric Langlands over function fields（第 4 讲）.
华罗庚讲座（Hua Luogeng Lecture），Tsinghua University，2021-12-09. 01:41:42.
数译 · 视频讲义专栏 VLN-005 导读（2026-12-13）。
```

## 8 权利

讲者观点、手写内容与音轨归讲者；PACM 站点明写「不得商用、未经许可不得转载」。
本仓只发布**中文导读 + 术语 + 章节时间轴**：不发布逐字稿、不做英中对照、
不放手写页截图与录像；英文引语合计两句、均带 `[t=]`，其余为中文转述。
本导读的中文叙述、结构、时间轴与术语对齐为整理者自产，以 CC BY 4.0 发布。

## 9 队列

`13_lecture_notes/queue/视频语料队列.tsv` 中对应的行由主代理统一更新；本条目不自行改动共享文件。
