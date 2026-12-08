# KIT-003 · Frenkel 2008 · Introduction to the Langlands Program, III

KITP miniprogram *Gauge Theory and Langlands Duality*（2008）第三讲的中文要点笔记。

| 项 | 值 |
|---|---|
| 讲者 | Edward Frenkel（Berkeley） |
| 日期 | 2008-07-23 |
| 时长 | 见 `source/KIT-003_timeline.jsonl` 末条 `t_end` |
| 形态 | 黑板/手写讲稿 |
| 讲义 | 5 页，纯扫描手写，无文字层 |
| 等级 | P0 完整笔记（中文重述，非逐字稿） |

## 产物

- `notes/main.tex` / `notes/main.pdf`：中文要点笔记，公式 LaTeX 重排，每处判断带 `[p=N]` 与 `[t=hh:mm:ss]`。
- `source/KIT-003_timeline.jsonl`：章节时间轴。
- `source/terms.tsv`：术语对照。
- `source/KIT-003_cards.jsonl`：知识卡。
- `source/board_changes.json`：翻页/改写峰值。

## 与 KIT-002 的衔接

第二讲讲椭圆曲线与阿代尔环（数论一侧），第三讲把同一张表搬到 $\mathbb{F}_q$ 上的曲线：
$\Q\leadsto\F_q(X)$、素数 $\leadsto$ 曲线上的点、$\Gal(\Qbar/\Q)\leadsto\Gal(\bar F/F)$，
最后落到 Drinfeld/Lafforgue 定理与 Weil 引理（向量丛）。两讲合起来是"从数论到几何"的完整一段。

## 权利边界

讲义、录像、音频版权归 UC Regents 与讲者本人。本条目**不发布逐字稿**；
`_local/` 内音视频、讲义原页、ASR 产物全部 gitignore。引用讲者观点时保留时间戳。

## 复现

```bash
cd tools
python pages.py 200
python fetch.py frenkel3 --video
python frames.py 10 6
python asr.py
```

模型复用 `../KIT-001_kavli2008_frenkel_intro/_local/models/large-v3`。
