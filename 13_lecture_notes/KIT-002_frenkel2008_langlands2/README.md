# KIT-002 · Frenkel 2008 · Introduction to the Langlands Program, II

KITP miniprogram *Gauge Theory and Langlands Duality*（2008）第二讲的中文要点笔记。

| 项 | 值 |
|---|---|
| 讲者 | Edward Frenkel（Berkeley） |
| 日期 | 2008-07-22 |
| 时长 | 见 `source/KIT-002_timeline.jsonl` 末条 `t_end` |
| 形态 | 黑板/手写讲稿（讲者照自己的手写页讲） |
| 讲义 | 4 页，纯扫描手写，无文字层 |
| 等级 | P0 完整笔记（中文重述，非逐字稿） |

## 产物

- `notes/main.tex` / `notes/main.pdf`：中文要点笔记，公式 LaTeX 重排，每处判断带 `[p=N]` 与 `[t=hh:mm:ss]`。
- `source/KIT-002_timeline.jsonl`：章节时间轴（`t_start`/`t_end`/`title_zh`/`page`）。
- `source/terms.tsv`：术语对照（中文 / 英文记号 / 讲义页 / 出处）。
- `source/KIT-002_cards.jsonl`：知识卡（概念/定理/链条），可直接入 `kb/`。
- `source/board_changes.json`：翻页/改写峰值，用来把讲义页映射到时间。

## 权利边界

讲义、录像、音频版权归 UC Regents 与讲者本人。本条目**不发布逐字稿**：
`_local/` 里的 `video.mov`、`audio.m4b`、`pages/`、`frames/`、`asr.*` 全部 gitignore，
只随仓库发布中文重述笔记、时间轴、术语与卡片。引用讲者观点时保留时间戳，便于回到录像核对。

## 复现

```bash
cd tools
python pages.py 200        # 讲义 -> _local/pages/pNN.png（200 dpi）
python fetch.py frenkel2 --video
python frames.py 10 6      # 翻页峰值 -> source/board_changes.json
python asr.py              # 仅内部定位用，产物在 _local/，不进仓库
```

模型复用 `../KIT-001_kavli2008_frenkel_intro/_local/models/large-v3`（`KIT_MODEL` 可覆盖）。
