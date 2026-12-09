# VLN-002 · Gaitsgory 2021 · Classical and geometric Langlands over function fields（第 1 讲）

> **类型**：`video-notes`（讲义导读，非逐字稿）
> **状态**：`notes/` 已交付（7 页 PDF + LaTeX 源）；转写与录像仅存本机 `_local/`
> **质量等级**：**B 级** —— 完整转写 + 时间轴 + 抽帧核对 4 条公式；未逐句回听，三处英文直引仍为 ASR 原文（PDF 内标「核」）
> **整理日期**：2026-12-09
> **规范**：`04_playbook/24_视频讲义提取与笔记规范_v1.md`

## 1 来源

| 项 | 值 |
|---|---|
| 讲者 | Dennis Gaitsgory（Harvard） |
| 场合 | 华罗庚讲座（Hua Luogeng Lecture），Tsinghua University；八讲系列第 1 讲 |
| 日期 | 2021-12-02 |
| 视频 | PACM 站点 `2021.12.2-1.mp4`（`pacm_index.html` 内直链） |
| 时长 | **01:25:53**（5152.9 s）；正课 00:12:32–01:11:00，其余为致辞与问答 |
| 形态 | **电子手写**：Zoom 共享 iPad 白板（Notability），右侧摄像头小窗；无幻灯片、无黑板 |
| 语言 | 讲义英文；音轨英文；Q&A 有听众提问 |
| 权利 | 讲者观点与手写内容归讲者；本仓内容为自产中文导读（CC BY 4.0）。**手写页截图、录像、关键帧不入仓** |

前 9 分 29 秒为静音黑屏占位（Zoom 等待画面 + "ipad" 占位），不要按内容缺失处理。

## 2 本讲在做什么

经典（算术）Langlands 在函数域上的形式，以及把「找 Hecke 算子的联立特征值」重写成
「自守函数空间在 Galois 侧交换代数的谱上做分解」。两条主线：

1. **算术侧**：$\Bun_n(\F_q)$ 的自守函数 + Hecke 算子 $T_x$；Langlands 猜想（$T_x$ 的特征值来自
   Galois 表示，$\lambda_x=\operatorname{Tr}\sigma(\mathrm{Frob}_x)$）与 L. Lafforgue 定理。
2. **换成谱分解**：交换代数 $A$、$a_x\mapsto T_x$、$V$ 作为 $\operatorname{Spec}A$ 上的拟凝聚层；
   修正（只看得到半单化）之后得到叠 $\mathrm{LocSys}^{\mathrm{arith}}_n$ 与其粗模空间（Scholze、朱歆文、AGKRRV），
   以及 V. Lafforgue 的作用定理。留下的问题是「这个模是哪个模」——几何侧的入口。

导读正文见 `notes/main.tex` / `notes/VLN-002_讲义导读_v1.pdf`。

## 3 产出清单

```
VLN-002_gaitsgory2021_cglff/
├── README.md                     本文件
├── notes/
│   ├── main.tex                  LaTeX 源（xelatex，两遍 0 error）
│   └── VLN-002_讲义导读_v1.pdf     7 页；不带 deck/手写页图像
├── source/
│   ├── timeline.jsonl            章节时间轴 26 条（t0/t1 秒 + hh:mm:ss + 中文小标题 + 出处）
│   └── terms.tsv                 术语 30 条（中英、等级、术语库依据、首次出现）
└── _local/                       ⚠ 不提交（.gitignore）：视频、ASR、关键帧、日志
```

`_local/` 内容（仅本机，可复现）：

- `media/2021.12.2-1.mp4`（270 MB）
- `asr/l1.json`、`asr/l1.srt`（faster-whisper large-v3，669 段）
- `frames/probe/p0[0-7]_t*.jpg`（8 张判定形态用的抽帧）
- `tools/probe.py`、`tools/asr.py`（本条目自带的小工具）

## 4 复现

```bash
# 1 取视频（PACM 站点直链，页内有 mp4 地址）
python tools/probe.py            # 时长 + 抽帧判形态

# 2 转写（CPU 约 31 分钟；有 GPU 可改 device="cuda"）
python tools/asr.py          # -> _local/asr/l1.json / l1.srt

# 3 生成 PDF（两遍，交叉引用才稳定）
cd notes
xelatex -interaction=nonstopmode -jobname=VLN-002_讲义导读_v1 main.tex
xelatex -interaction=nonstopmode -jobname=VLN-002_讲义导读_v1 main.tex
```

## 5 闸门结果（2026-12-09）

| 闸门 | 结果 |
|---|---|
| `xelatex` 两遍 | 0 error（1 处 0.6 pt overfull，肉眼不可见） |
| `python make_stats.py --check` | 见仓库根闸门记录（本次随提交更新 `_meta/stats.json`） |
| `python tools/check_numbers.py` | PASS |
| `python build_manifest.py` + `python tools/check_manifest.py` | `RESULT: OK` |
| 引用核验 | 31 个时间戳逐个回对 ASR 窗口，全部命中；见 `source/timeline.jsonl` |

## 6 已知局限

- **未逐句回听**：转写为 ASR（large-v3 在 5,152 s CPU 上跑 31 分钟）；三处英文直引未做听感核对，PDF 内以
  `核` 上标标出。
- **人名/机构名以 ASR 为准**：开场致辞者 ASR 记为 "Professor Yao"，据「哈佛同事」推断为 Yau 丘成桐，
  未二次确认；AGKRRV 六人名单按讲者口述还原（Arinkin–Gaitsgory–Kazhdan–Rozenblyum–Raskin–Varshavsky）。
- **手写页未转录**：本条目按 PACM 口径只做中文导读 + 术语 + 时间轴，不做逐字稿；手写公式仅转录进入导读的 4 处。
- 讲者提到「下周讲亏格 0 的例子」「下周用阿代尔群写 Hecke 算子」，属于第 2 讲的预告，本导读未展开。

## 7 队列

`13_lecture_notes/queue/视频语料队列.tsv` 中本行：`VLN-002`，PACM 第 1 讲，已做完第 1 讲。
