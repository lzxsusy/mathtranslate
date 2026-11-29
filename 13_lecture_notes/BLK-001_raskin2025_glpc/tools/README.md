# tools —— BLK-001 流水线（可重跑，无本机绝对路径）

所有脚本都从 `paths.py` 取路径；要换机器只设环境变量：

| 变量 | 默认 | 说明 |
| --- | --- | --- |
| `BLK_WORK` | `<BLK-001>/_local` | 视频、音频、抽帧、ASR 模型、翻译批次 |
| `BLK_MODEL` | `$BLK_WORK/models/large-v3` | faster-whisper 模型目录 |
| `BLK_REPO` | 由本目录位置推导 | 仓库根（`13_lecture_notes/` 的上一层） |

依赖：`av`（PyAV，解码用，本机 19.0.2）、`faster-whisper` 1.2.1 + `ctranslate2`（CUDA 可用则 GPU）。
本机实测：`large-v3` + `float16` + RTX 3060 6G，84 分钟音频 3 块共约 15 分钟墙钟。

## 命令（按顺序，逐条可复制）

```bash
cd 13_lecture_notes/BLK-001_raskin2025_glpc
export BLK_WORK=$PWD/_local

# 1 取流：在工作区里写 video/lec1.m4s 与 audio/lec1.m4s（B站 dash，取最大码率）
mkdir -p $BLK_WORK/video $BLK_WORK/audio && cd $BLK_WORK && python <repo>/13_lecture_notes/BLK-001_raskin2025_glpc/tools/dl.py

# 2 抽帧判形态（BRIEF 步骤 0）：只抽 8 张看有没有讲义页，不逐格取图
python tools/probe.py            # 见 PIPELINE_NOTES.md；判完即可，帧不入仓

# 3 ASR：每 1800 s 一块，断点续跑
python tools/asr.py $BLK_WORK/audio/lec1.m4s $BLK_WORK/asr/lec1 1800

# 4 纠错：真制表符表，只写副本
python tools/fix_asr.py $BLK_WORK/asr/lec1.json source/BLK-001_asr_fixed.json

# 5 切块：89 块（target=260 字符，静音 >4 s 或 900 字符上限断开）
python tools/make_blocks.py source/BLK-001_asr_fixed.json source/BLK-001_blocks.jsonl 260

# 6 锚定：89 块 → page/section/anchor/kind/cards（已有 zh 会保留，可反复重跑）
python tools/align.py

# 7 翻译：切 8 批（每批 11 块）交子代理，同一批的 .zh.json 回收到 $BLK_WORK/trans
python tools/translate_batches.py --per 11
python tools/collect_zh.py

# 8 出人读版与卡片命中
python tools/build_deliverables.py

# 9 自检（BRIEF 第 6 步 6 条）
python tools/check_all.py
python tools/check_anchors.py
```

## 脚本

| 脚本 | 作用 |
| --- | --- |
| `paths.py` | 路径约定（唯一允许出现路径的地方） |
| `dl.py` | B站 dash 取流（BV1FrugzBEj2 / cid 30978080835） |
| `asr.py` | PyAV 解码 + faster-whisper 分块转写，每块落盘（崩溃不丢前文） |
| `fix_asr.py` | 按 `source/BLK-001_fixes.tsv` 纠错；表里没有真 TAB 直接退出 |
| `make_blocks.py` | 合并相邻 ASR 段成内容块 |
| `align.py` | 手工锚定表 `SPEC` + 末尾致谢切分（`TAIL_ASIDE`） |
| `translate_batches.py` | 切批 + 生成 `PROTOCOL.md`（含冻结术语表） |
| `collect_zh.py` | 校验并合并 8 批译文，任一不过则不写 |
| `build_deliverables.py` | 生成 `corpus_en.md` / `corpus_en_zh.md` / `cards_hits.jsonl` |
| `check_anchors.py` | 22 个 anchor 在 tex 里 grep；`sec:*` 映射到 `\subsection` 行 |
| `check_all.py` | 6 条自检（结构 / 锚点 / notes_map / 中文残留 / 卡片 / 开头结尾） |
| `labels.json` | 讲义 88 个编号条目（label → 编号 / 类型 / 页 / 所属节） |

## 几步不能省的原因

- **ASR 必须 large 级**：small.en 把 Hecke 写成 Hecker、eigensheaves 写成 eigenshields，后面全歪。
- **`initial_prompt` 必须带讲义术语**（本工程 120 条）：不带的版本 `Rep(G∨)_Ran` 会变 `rep-g-check-run`。
- **切块按长度不按标点**：whisper 几乎不输出句末标点，靠标点切块只会得到 73 块且长短悬殊。
- **`asr_fixes.tsv` 的 TAB 必须是真的 `\t`**：写成 `\\t` 时规则静默失效，纠错 0 命中。
- **翻译分批并发上限 8**（本机子代理上限），每批 11 块正好 8 批。
- **`align.py` 重跑要保留 `zh`**：改 `SPEC` 后重跑不会把译文清空。

更细的坑（16 条，含本工程新踩的 6 条）见 `PIPELINE_NOTES.md`——那份是迁移前写在 `mathproject` 里的版本，
命令以本 README 为准，坑的描述仍然有效。
