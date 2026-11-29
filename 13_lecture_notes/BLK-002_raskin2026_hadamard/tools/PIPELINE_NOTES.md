> **迁移说明（2026-11-29）**：本文是写在 `mathproject/raskin-2025-07-glpc/pipeline/` 里的原始笔记，里面的命令仍按旧目录（`asr/`、`alignment.jsonl` 在工程根）书写。迁到 `13_lecture_notes/BLK-001/` 后，**命令以 `tools/README.md` 为准**；本文的坑条目（17 条 + BLK-002 新增 6 条）仍然有效，值钱的就是这些。

# pipeline：从 B 站视频到对齐语料的全部脚本

一次完整重跑的顺序就是下面 `## 步骤` 里的顺序。所有脚本都是「读一个文件、写一个文件」，
中间产物（视频、音频、模型、`blocks.jsonl`、翻译批文件）都在仓外的
`C:/Users/admin/Downloads/raskin_work/`，**不提交**。

| 脚本 | 作用 | 产物 |
| --- | --- | --- |
| `dl.py` | 取 B 站 dash 最大码率的 video/audio | `raskin_work/{video,audio}/lec1.m4s` |
| `asr.py` | faster-whisper large-v3 全量转写（1800 s 一段，带术语 `initial_prompt`） | `<prefix>.json` / `<prefix>.srt` |
| `fix_asr.py` | 按 `asr/asr_fixes.tsv` 纠错，只写副本 | `asr/transcript_fix.json` |
| `make_blocks.py` | 把 ASR 段合并成对齐块（60–120 块） | `asr/blocks.jsonl` |
| `align.py` | 手工判定的块→讲义锚点表，生成 88 行对齐 | `alignment.jsonl` |
| `labels.json` | 讲义 88 个 `\label` 的编号/类型/页码/所属节（由 `main.aux` + `sections/*.tex` 生成） | — |
| `translate_batches.py` | 切翻译批，并把冻结术语表嵌进 `PROTOCOL.md` | `raskin_work/trans/batch_NN.json` + `PROTOCOL.md` |
| `collect_zh.py` | 合并各批 `*.zh.json`，先校验条数与 id 全等再写 | 回填 `alignment.jsonl` 的 `zh` |
| `build_deliverables.py` | 渲染 `transcript_en.md`、`transcript_en_zh.md`、`cards_hits.jsonl`，并校验每张卡在数据集索引里 | 三个交付文件 |
| `gen_notes_map.py` | 生成 `notes_map.md`（§1–§5 逐节、§5.1–§5.2 逐条） | `notes_map.md` |
| `check_anchors.py` | 单独校验 anchor：`\label` 去 tex 里 grep，`sec:*` 映射到 `\subsection` 行；命中率 <90% 非零退出 | — |
| `check_all.py` | BRIEF 第 6 步的 6 条自检（内含同一套 anchor 校验），一条不过就非零退出 | — |

## 步骤

```bash
export PYTHONIOENCODING=utf-8
PY="C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe"

cd raskin_work && $PY <repo>/pipeline/dl.py                     # 1. 下载
$PY <repo>/pipeline/asr.py audio/lec1.m4s asr/lec1 1800         # 2. 转写（GPU，约 15 min）
$PY <repo>/pipeline/fix_asr.py asr/lec1.json <repo>/asr/transcript_fix.json   # 3. 纠错
$PY <repo>/pipeline/make_blocks.py <repo>/asr/transcript_fix.json <repo>/asr/blocks.jsonl 260
$PY <repo>/pipeline/align.py                                    # 5. 对齐
$PY <repo>/pipeline/translate_batches.py                        # 6. 切批 + 协议
#    → 8 个子代理各译一批，写 raskin_work/trans/batch_NN.zh.json
$PY <repo>/pipeline/collect_zh.py                               # 7. 合译
$PY <repo>/pipeline/build_deliverables.py                       # 8. 渲染
$PY <repo>/pipeline/gen_notes_map.py
$PY <repo>/pipeline/check_anchors.py                            # 9. 锚点校验
$PY <repo>/pipeline/check_all.py                                # 10. 六条自检
```

## 参数（`make_blocks.py` / `asr.py` / `align.py`）

- ASR `chunk_s = 1800`：3 段，墙钟 311/322/252 s（RTX 3060 6G，`float16`，`batch_size=8`）。
- `make_blocks`：`MIN_CHARS=240`、`MAX_CHARS=900`、`MAX_GAP=4.0`、`target=260` → **88 块**。
  `target=200` → 105 块，`320` → 80 块；88 块均值 56 s，最长 224 s，落在 BRIEF 的 60–120 块内。
- `align.py` 的 `SPEC` 是**人为判定**的表，不是规则生成的：换讲次必须重写这张表。

## 坑（前 10 条来自 elliott-2021-glkw，后 6 条是本工程新踩的）

1. **PyAV seek 单位是 `time_base` 不是微秒**：`container.seek(int(start/float(stream.time_base)))`。
2. 像素法对不齐讲义页，别再试；要核页码就读 PDF 文本层。
3. OCR 不能用于手写数学；板书读图逐字转录，看不清标 `〔?〕`。
4. **ASR 必须 large 级**：`small.en` 会把 Hecke 写成 Hecker、eigensheaves 写成 eigenshields；
   large-v3 + 100 多条 `initial_prompt` 才可用。
5. 纠错只改副本，`asr/transcript.srt` 与 `asr/transcript.jsonl` 永远保留原始。
6. `asr_fixes.tsv` 的制表符必须是**真 `\t`**，写成 `\\t` 会静默失效（`fix_asr.py` 里有断言）。
7. `translate_batches.py` 清理旧批时只能删自己的 `batch_NN.json`，不能吃掉 `*.zh.json`。
8. 控制台是 GBK：脚本开头 `sys.stdout.reconfigure(encoding='utf-8', errors='replace')`。
9. 子代理并发上限 8，所以按 8 批切（每批 11 块，正好 88）。
10. 翻译协议里要写明「公式原样保留」——否则子代理会把 `Rep(G∨)_Ran` 翻成中文。
11. **whisper 几乎不输出句末标点**：块划分的主条件是长度与静音间隙，标点只能当 tie-breaker；
    早期版本要求「段末有句号」才切块，结果 `target` 调到 90–150 都是 73 块（几乎不切）。
12. 该视频 `cid=30978080835`，未登录最高 480p（video id=32、audio id=30280）。
13. 资料卡 `index.jsonl` 里 `id` 是 `raskin_glc/...`、`path` 是 `cards/concepts/...`，
    校验要在 `id` 上做（只认 `path` 会全部报「卡不存在」）。
14. 讲义 tex 的 `\srcpage` 与 BRIEF 的页码表差 1（§5.1 标 15 对 p16），`page` 字段以 BRIEF 表为准。
15. `\label` 只挂在编号条目上，节首段落没有；故设 `sec:5.1`/`sec:5.2` 两个节级锚点，
    `check_anchors.py` 把它们映射到 `\subsection{...}` 行再 grep。
16. `align.py` 重跑时会保留已有的 `zh`，所以「改锚点 → 重跑 align → 重跑 collect_zh」不会丢译文；
    `tail_split` 也要从 `old` 里取新 aside 的 `zh`（第一版把切出来的块留成空串，重跑就吃掉了一条译文）。
17. 最后一段 ASR 里数学和致谢混在一起，`align.py` 按 `Thanks so much` 切出块 88（`aside`）；
    切点按字符比例落在段内，所以它的 `t0` 是近似值（`confidence=medium`），其余块时间都来自 ASR 段边界。

## BLK-002 新增的坑（六讲系列）

18. **显存**：`large-v3` + `float16` 在 6G 卡上 `batch_size=8` 跑两块就会
    `RuntimeError: CUDA failed with error out of memory`；`BLK_BATCH=4` 稳。
19. **ASR 必须能断点续跑**：崩溃后不要从头再来。`asr.py` 启动时读已有的 `<out>.json`，
    `done = max(end)`，`start + chunk <= done + 1` 的块直接 skip，每块结束 `torch.cuda.empty_cache()`。
20. 六讲共用一个条目：路径全靠 `BLK_PART`（`p1..p6`）分叉，**别把分讲号写进脚本**。
21. 六讲的锚点是「同题不同版」：Raskin 自己的讲法与讲义章节只是大体对应，
    `align.py` 里用 `SPEC_RANGES`（按 ASR 段号手工判定）而不是按时间硬算。
22. 长讲座（>100 分钟）切块 `target` 取 340（115 块左右），仍落在 60–120 的口径里。
23. `\srcpage` 与 `page` 字段的 +1 换算在系列里保持一致（§1.1→p3、§4.1→p12、§5.2→p18），
    否则跨分讲拼起来会错页。

## 自检（`check_all.py`，BRIEF 第 6 步 6 条）

1. `alignment.jsonl` 每行 `json.loads` 通过、`id` 0…N 连续、`t0 < t1`、`t0` 单调递增；
2. 每个 `anchor` 在讲义 tex 里 grep 得到（命中率 ≥90%，实测 100%）；
3. `notes_map.md` 覆盖 §1.1–§5.2 全部 13 小节，未讲的写「未讲」；
4. 中文无残留英文口述整句（专名/公式除外，按「连续 ≥4 个拉丁词」查）；
5. `cards_hits.jsonl` 每张卡都能在 `datasets/raskin_glc/index.jsonl` 找到；
6. 0–120 s 开场白与最后 3 分钟提问/致谢都落在 `kind=aside` 或 `motivation` 块里。
