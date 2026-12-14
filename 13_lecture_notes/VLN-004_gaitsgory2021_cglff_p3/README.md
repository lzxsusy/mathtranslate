# VLN-004 · Gaitsgory 2021 · Classical and geometric Langlands over function fields（第 3 讲）

> **类型**：`video-notes`（讲义导读，非逐字稿）
> **状态**：`notes/` 已交付（7 页 PDF + LaTeX 源）；转写与录像仅存本机 `_local/`
> **质量等级**：**B 级** —— 完整转写 + 时间轴 + 抽帧核对 6 处公式/定义；未逐句回听
> **整理日期**：2026-12-12
> **规范**：`04_playbook/24_视频讲义提取与笔记规范_v1.md`

## 1 来源

| 项 | 值 |
|---|---|
| 讲者 | Dennis Gaitsgory（Harvard） |
| 场合 | 华罗庚讲座（Hua Luogeng Lecture），Tsinghua University；八讲系列第 3 讲 |
| 日期 | 2021-12-07 |
| 视频 | PACM 站点 `2021.12.7-1.mp4`（`pacm_lecture` 页内直链） |
| 时长 | **01:10:54**（4,254.9 s）；正课 00:00–00:58:13，其余为问答 |
| 形态 | **电子手写**：Zoom 共享 iPad 白板（Notability），竖版；无幻灯片、无黑板 |
| 语言 | 讲义英文；音轨英文；Q&A 有听众提问 |
| 权利 | 讲者观点与手写内容归讲者；本仓内容为自产中文导读（CC BY 4.0）。**手写页截图、录像、关键帧不入仓** |

与第 1、2 讲（VLN-002、VLN-003）同一套 iPad 环境、同一系列。本讲是该系列从经典侧
转向几何侧的**转轴讲**。

## 2 本讲在做什么

1. **复习（00:00–00:11:49）**：重讲 $\Bun$、Hecke 叠、Hecke 算子、$\LocSysA$ 与粗模空间，
   以及「自守函数空间是哪个拟凝聚层」这个未答问题。与 VLN-002/003 高度重合，导读从简。
2. **换范式（00:12:21–00:22:58）**：底域取代数闭；基本对象从函数空间升为自守层范畴
   $\Shv(\Bun)$；依次列出 Betti 层、可构造层、$D$-模、平展 $\ell$ 进层，并说明全部取导出范畴。
3. **Hecke 结构（00:22:58–00:36:23）**：Hecke 函子 $T_x$、大 Hecke 叠 $H\to X$、
   大函子 $T$，以及逐点/整体 Hecke 特征层的定义（含交换性数据）。
4. **第一个惊喜（00:36:23–00:40:38）**：非零特征层的 $\Lambda$ 必是秩 $n$ 局部系统；
   但讲者说这「太容易、不够有趣」，因为特征层是人为造出来的。
5. **范畴谱分解（00:40:38–00:58:13）**：希望 $\Qcoh(\LocSys)$ 作用、$A_x$ 的作用等于 $T_x$；
   为了在族里做，$A$ 要住进 $\Qcoh(\LocSys)\otimes\Shv(X)$，这一步必须用高阶代数
   （稳定 $\infty$-范畴、Lurie 张量积）。今日新材料在这个愿望处结束。

导读正文见 `notes/main.tex` / `notes/VLN-004_讲义导读_v1.pdf`。

## 3 产出清单

```
VLN-004_gaitsgory2021_cglff_p3/
├── README.md                     本文件
├── notes/
│   ├── main.tex                  LaTeX 源（xelatex，两遍 0 error）
│   └── VLN-004_讲义导读_v1.pdf     7 页；不带 deck/手写页图像
├── source/
│   ├── timeline.jsonl            章节时间轴 41 条（t0/t1 秒 + hh:mm:ss + 中文小标题 + 出处）
│   └── terms.tsv                 术语 34 条（中英、等级、术语库依据、首次出现）
├── tools/
│   ├── README.md                 复现命令
│   ├── paths.py                  路径约定（环境变量，无本机绝对路径）
│   ├── probe.py                  时长 + 8 帧判形态
│   └── asr.py                    faster-whisper large-v3，分块断点续跑
└── _local/                       ⚠ 不提交（.gitignore）：视频、ASR、关键帧、模型
```

`_local/` 内容（仅本机，可复现）：

- `media/2021.12.7-1.mp4`（156,712,214 字节）
- `asr/l3.json`、`asr/l3.srt`（faster-whisper large-v3，592 段）
- `frames/probe/p0[0-7]_t*.jpg`（8 张判形态抽帧）、`frames/detail/t*.jpg`（公式抽核）

## 4 复现

```bash
# 1 取视频（PACM 页内直链；文件 156,712,214 字节）
curl -C - -o _local/media/2021.12.7-1.mp4 \
  'https://archive.ymsc.tsinghua.edu.cn/ftp/talk/Classical_and_geometric_Langlands_over_function_fields/2021.12.7-1.mp4'

# 2 判形态（时长 + 8 帧）
python tools/probe.py

# 3 转写（CPU int8；有 CUDA 且装了 cuBLAS 可用 VLN_DEVICE=cuda）
VLN_MODEL=<large-v3 目录> VLN_DEVICE=cpu VLN_COMPUTE=int8 python tools/asr.py

# 4 生成 PDF（两遍，交叉引用才稳定）
cd notes
xelatex -interaction=nonstopmode -jobname=VLN-004_讲义导读_v1 main.tex
xelatex -interaction=nonstopmode -jobname=VLN-004_讲义导读_v1 main.tex
```

## 5 闸门结果（2026-12-12）

| 闸门 | 结果 |
|---|---|
| `xelatex` 两遍 | 0 error（0 overfull；2 处 underfull 为表格列宽，非版面溢出） |
| `python make_stats.py --check` | 见仓库根闸门记录（本次随提交更新 `_meta/stats.json`） |
| `python tools/check_numbers.py` | PASS |
| `python build_manifest.py` + `python tools/check_manifest.py` | `RESULT: OK` |
| 引用核验 | 41 条时间轴逐条回对 ASR 窗口；公式抽核 6 处（见 notes §方法与可信度） |

## 6 已知局限

- **未逐句回听**：转写为 ASR（large-v3 在 4,254.9 s CPU 上跑约 37 分钟）；英文直引仍是
  ASR 原文，未做听感核对。
- **前 12 分钟是复习**：与 VLN-002/003 重合，导读只保留骨架与必要定义，细节回看前两讲。
- **定理二署名**：讲者本讲口述作「Manson--Lafforgue」，第 2 讲的整理记为
  V.~Lafforgue、X.~Cong 与 AGKRRV；本导读按第 2 讲记，并在此注明差异。
- **几何侧只到入口**：$\LocSys$ 尚未定义、幂零奇异支撑只作预告，本导读不把后续讲次的内容
  倒灌进来。
- **人名/机构名以 ASR 与手写板为准**：Laumon、Springer、Riemann--Hilbert 等按通行拼写还原。
- 手写页未转录：按 PACM 口径只做中文导读 + 术语 + 时间轴，不做逐字稿；公式仅转录进入导读的
  6 处。

## 7 队列

`13_lecture_notes/queue/视频语料队列.tsv` 中 V03 行：PACM Gaitsgory 2021 第 3 讲，已完成。
