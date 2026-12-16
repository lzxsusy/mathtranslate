# BLK-006 工具链（Nakajima ICTP 2019，Coulomb branches，三讲黑板）

全部脚本从 `paths.py` 取路径，不写死本机绝对路径；可用环境变量覆盖
（`BLK_PART`、`BLK_WORK`、`BLK_MODEL`、`BLK_DEVICE`、`BLK_COMPUTE`、`BLK_BATCH`、`BLK_THREADS`）。

| 脚本 | 作用 | 备注 |
|---|---|---|
| `dl_parts.py` | 从 B 站拉某讲音频/480p 录像到 `_local/ictp/{audio,video}/pNN.m4s` | `BLK_PART=p01 python tools/dl_parts.py`；未登录上限 480p，板书仍可辨 |
| `contact.py` | 每 N 秒抽一帧并拼成带时间戳的联络表 `_local/ictp/frames/pNN/contact.png` | 只作定位与读板书，不入仓 |
| `frame_at.py` | 在指定秒数抽一帧（读板书公式用） | `BLK_PART=p01 python tools/frame_at.py 1234` |
| `asr.py` | faster-whisper large-v3 转写（1800 s 分块、断点续跑、术语 initial_prompt） | `BLK_PART=p01 python tools/asr.py _local/ictp/audio/p01.m4s source/p01/BLK-006_p01_asr 1800` |
| `fix_asr.py` | 按 `source/pNN/BLK-006_pNN_fixes.tsv`（真实 TAB）纠错，不改原始转写；若有 `BLK-006_pNN_overrides.json` 则按段覆写 | `BLK_PART=p01 python tools/fix_asr.py source/p01/BLK-006_p01_asr.jsonl source/p01/BLK-006_p01_asr_fixed.json` |
| `make_blocks.py` | 按长度 + 静音间隙切块（黑板类不按标点硬切） | 产出 `blocks.jsonl` |
| `align.py` | 按 `sections.json` 的 `from_seg/to_seg` 给每块标 `section/kind/confidence` | `anchor/page` 留空（无讲义页） |
| `translate_batches.py` | 生成翻译批次 `batch_NN.json` 与 `PROTOCOL.md`（冻结术语表取 `source/BLK-006_glossary.tsv`） | `BLK_PART=p01 python tools/translate_batches.py --per 11` |
| `collect_zh.py` | 校验并合并 `batch_NN.zh.json` 回 `alignment.jsonl` | 缺批会报告 |
| `gen_notes_map.py` | 生成 `notes_map.md`（主题小节 ↔ 块 ↔ 时间） | |
| `build_deliverables.py` | 生成 `corpus_en.md`、`corpus_en_zh.md`、`cards_hits.jsonl` | |
| `check_all.py` | 6 项自检（结构/小节/notes_map/中文/笔记/首尾覆盖） | `--partial` 时跳过中文检查 |
| `build_series.py` | 合并三讲的对齐结果与统计 | 产出 `source/BLK-006_all_en_zh.jsonl`、`source/BLK-006_stats.json` |
| `stats.py` | 打印各讲规模（填 README 表用） | |

## 单讲标准顺序

```bash
export BLK_PART=p01
python tools/dl_parts.py
python tools/asr.py _local/ictp/audio/p01.m4s source/p01/BLK-006_p01_asr 1800
python tools/fix_asr.py source/p01/BLK-006_p01_asr.jsonl source/p01/BLK-006_p01_asr_fixed.json
python tools/make_blocks.py source/p01/BLK-006_p01_asr_fixed.json source/p01/BLK-006_p01_blocks.jsonl 240
python tools/align.py
python tools/translate_batches.py --per 11
python tools/collect_zh.py
python tools/gen_notes_map.py
python tools/build_deliverables.py
python tools/check_all.py
```

三讲都完成后：`python tools/build_series.py`、`python tools/stats.py`。

转写、录像、音轨、抽帧、模型权重只在 `_local/`（已 gitignore），从不入仓。
