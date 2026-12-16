# BLK-006 交接（2026-12-16 13:56，主人 14:00 关机，18:00 续做）

> **状态：2026-12-16 18:40 已完成**（三讲 6/6，队列 NK01–NK03 已完成）。以下保留为当时的交接记录。

## 本轮已完成

1. 主人给的 15 行 b23 链接已全部解析；去重后 14 个 BV，按「整系列」展开为 93 个单元（seq 61–153），主队列现 153 条。写入：
   - `13_lecture_notes/queue/视频语料队列.tsv`
   - `13_lecture_notes/queue/新批视频清单_2026-12-16.md`
   - `13_lecture_notes/视频语料排队_2026-11.md` §9、`13_lecture_notes/README.md` 计数
2. 选定并开工 **Nakajima ICTP 2019 Coulomb branches 三讲**：
   - 目录 `13_lecture_notes/BLK-006_nakajima2019_coulomb/`
   - 工具从 BLK-005 复制并改造（paths.py 3 讲元数据、ASR 提示词、下载器、术语表、check_all、build_series 等）
   - 形态已确认：黑板 852×480（`_local/ictp/frames/p01/t00030.png`、`t00600.png`）
   - `source/BLK-006_glossary.tsv`（约 100 条）、`source/BLK-006_references.md` 已建
   - p01 已完整跑通到译文：ASR 105 段 → fixes 44 条 + overrides（修掉 1 段 g 循环）→ 72 块 / 8 节 → 7 批译文全部合并（72/72，无缺）→ `corpus_en.md` / `corpus_en_zh.md` / `notes_map.md`
   - `BLK_PART=p01 python tools/check_all.py --partial`：5/6，只缺 `notes/p01_lecture_note.md`

## 18:00 必须接着做（按顺序）

1. **p01 笔记**：写 `notes/p01_lecture_note.md`（≥500 B，建议 4000–8000 汉字），照 BLK-005 的讲稿笔记体裁；然后 `BLK_PART=p01 python tools/check_all.py` 应 6/6。
2. **p02/p03 下载**：`_local/ictp/video/p02.m4s.part` 只有 53 MB，**删掉重下**；`$env:BLK_PART='p02'; python tools/dl_parts.py`，再 p03。注意 B 站 CDN 用 curl 会 0 字节挂死；已改为 requests + backup URL。若仍慢/挂，重新取 playurl 再试。
3. **p02/p03 ASR**：`$env:BLK_PART='p02'; $env:BLK_BATCH='2'; python tools/asr.py _local/ictp/audio/p02.m4s source/p02/BLK-006_p02_asr 300`（p01 用 120 s 分块成功；1800 s 大块曾 OOM/失败；输出目录必须存在）。然后 fix_asr（写 fixes.tsv + overrides.json）→ make_blocks（240）→ sections.json（自己按转写切 8 节，覆盖全部段）→ align → translate_batches --per 11 → 子代理逐批译 → collect_zh → gen_notes_map → build_deliverables → check_all。
4. **系列收尾**：`python tools/build_series.py`、`python tools/stats.py`；写 `README.md`（系列元数据 + 各讲表 + 已知问题）；写 `notes/BLK-006_系列总览.md`（可仿 BLK-005）；可写 `notes/BLK-006_三讲笔记合集.md`。
5. **队列与索引**：TSV 的 NK01–NK03 改 `已完成`，note 写 `BLK-006_.../source/pNN`；`13_lecture_notes/README.md` 的「现有条目」表加 BLK-006 一行；`视频语料排队_2026-11.md` 追加 §10 记录。
6. **闸门与提交**：三讲 `check_all.py` 全 6/6；跑 `tools/check_numbers.py`（若教材仓根有）和 `git status` 确认无 `_local/`；只 add 本批路径并 commit/push。注意仓库其他修改是别人未提交的，不要 `git add -A`。

## 关键状态与命令

- 当前工作目录：`D:\数译发布\gitee_shuyi\13_lecture_notes\BLK-006_nakajima2019_coulomb`
- p01 译文批次在 `_local/ictp/trans/p01/batch_NN.zh.json`（7 批，已校验）
- 队列 NK 三行目前：NK01 进行中，NK02–NK03 排队
- 不要在 18:00 前依赖联网重跑；18:00 恢复后先 `git status` / 看本文件
