# BLK-003 · Sheridan 2013 · Lectures on Homological Mirror Symmetry（IAS，十一讲）

> 黑板讲座（全程黑板手写、无讲义页、无官方字幕）→ 英中对照语料。
> B 站原页面：<https://www.bilibili.com/video/BV1ss411P7Tx>（av27538676，11 P，UP 主「长明-R」；
> 简介只有一行 `https://youtu.be/jO1qomIugK0`，注明 "Given by Nick Sheridan at IAS, 2013."）。
> 与 `BLK-001` / `BLK-002` 并列的黑板类（BLK）条目；规程见
> `04_playbook/24_视频讲义提取与笔记规范_v1.md` §1.1。

## 元数据卡（§4，系列级）

| 字段 | 值 |
| --- | --- |
| `id` | `BLK-003` |
| 题名 | Lectures on Homological Mirror Symmetry |
| 讲者/机构 | Nicholas (Nick) Sheridan / Institute for Advanced Study（Princeton University，Veblen Research Instructor） |
| 场合 | IAS Mathematics Lectures, 2013 秋（B 站标题：`【同调镜像对称】【IAS】Lectures on Homological Mirror Symmetry by Nick Sheridan`） |
| 日期 | 2013（视频标题未逐讲标日期；B 站上传 2018-07-23，原 YouTube 描述 "Given by Nick Sheridan at IAS, 2013."） |
| 来源 | Bilibili `BV1ss411P7Tx`（aid 27538676，11 P，cid 见下表；无官方字幕；未登录最高 480p） |
| 时长 | 总 15:44:25（56665 s）；逐讲见下表 |
| 讲义规模 | 无讲义页（黑板）；自建主题大纲 **117 节**，**671 个内容块**，**946 个原始 ASR 段** |
| 语言 | 音轨 en；语料 en + zh |
| 提取日期 | 2026-12-15 |
| 工具链 | PyAV 19.0.2 解码 / faster-whisper 1.2.1 `large-v3`（CUDA, float16, batch 4）/ 纠错表（11 份 fixes.tsv）+ 主题小节对齐 / 子代理分批翻译（每批 8 块） |
| 质量等级 | **B（未核）** —— 流水线跑通、逐块英中对照；未做 §5① 的公式/板书逐符号抽核 |
| 权利 | 转写、对齐、译文：CC BY 4.0；原视频、音轨、抽帧**不入仓**（`_local/` 已 gitignore） |
| 复核 | 2026-12-15：`tools/check_all.py` 语料十一讲全部 6/6；`tools/check_notes.py` 听课笔记十一讲 11/11（109 页 / 44 张板书截图）；未做板书公式逐处回帧核对 |

## 分讲与产物

每讲一个目录 `source/pXX/`，文件命名 `BLK-003_pXX_*`：

| 分讲 | 时长 | cid | 主题大纲 | ASR 段 / 块 | 节 | 命中卡 | 英文字符 / 中文字符 |
| --- | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| [p01](source/p01/BLK-003_p01_corpus_en_zh.md) | 00:57:42 | 47512384 | 第 1 讲 · 同调镜像对称导论（B 模型、A 模型与课程路线） | 71 / 54 | 6 | 9 | 22346 / 7432 |
| [p02](source/p02/BLK-003_p02_corpus_en_zh.md) | 01:31:25 | 47448484 | 第 2 讲 · 闭弦 A 模型与 Gromov–Witten 不变量 | 96 / 68 | 12 | 4 | 28129 / 10013 |
| [p03](source/p03/BLK-003_p03_corpus_en_zh.md) | 01:25:26 | 47448485 | 第 3 讲 · 闭弦不变量与 operad 代数 | 82 / 61 | 12 | 2 | 23964 / 8956 |
| [p04](source/p04/BLK-003_p04_corpus_en_zh.md) | 01:26:22 | 47448566 | 第 4 讲 · 大数量子上同调与 Kontsevich 递推 | 75 / 55 | 12 | 2 | 21979 / 8147 |
| [p05](source/p05/BLK-003_p05_corpus_en_zh.md) | 01:28:59 | 47448627 | 第 5 讲 · Gerstenhaber 代数与 B 型模型 | 78 / 57 | 12 | 4 | 22905 / 8562 |
| [p06](source/p06/BLK-003_p06_corpus_en_zh.md) | 01:27:23 | 47512904 | 第 6 讲 · 闭弦 B 模型与镜像对称 | 101 / 71 | 10 | 5 | 30013 / 11200 |
| [p07](source/p07/BLK-003_p07_corpus_en_zh.md) | 01:32:58 | 47510522 | 第 7 讲 · 辛上同调与 BV 代数 | 95 / 66 | 11 | 7 | 27498 / 9974 |
| [p08](source/p08/BLK-003_p08_corpus_en_zh.md) | 01:29:53 | 47510523 | 第 8 讲 · 拉格朗日 Floer 上同调与乘积结构 | 87 / 65 | 11 | 4 | 26980 / 9587 |
| [p09](source/p09/BLK-003_p09_corpus_en_zh.md) | 01:27:07 | 47510909 | 第 9 讲 · Fukaya 范畴与 A∞ 范畴 | 81 / 55 | 9 | 8 | 24130 / 8437 |
| [p10](source/p10/BLK-003_p10_corpus_en_zh.md) | 01:24:43 | 47511318 | 第 10 讲 · 从开弦到闭弦 | 88 / 59 | 11 | 8 | 26741 / 10175 |
| [p11](source/p11/BLK-003_p11_corpus_en_zh.md) | 01:32:27 | 47511867 | 第 11 讲 · 同调镜像对称与椭圆曲线 | 92 / 60 | 11 | 11 | 27420 / 9724 |
| **合计** | **15:44:25** | — | **11 讲** | **946 / 671** | **117** | **15 张（去重）** | **282105 / 102207** |

每讲 `source/pXX/` 里的文件（与 `BLK-001` / `BLK-002` 同一套命名）：

| 文件 | 内容 |
| --- | --- |
| `BLK-003_pXX_asr.jsonl` / `.srt` | 原始 ASR 段（946 段合计，**不做任何修正**） |
| `BLK-003_pXX_fixes.tsv` | 纠错表（真制表符 `wrong<TAB>right`） |
| `BLK-003_pXX_asr_fixed.json` | 纠错后的段（派生，可重跑） |
| `BLK-003_pXX_blocks.jsonl` | 按长度/静音切成的内容块（671 块，target=260 字符） |
| `BLK-003_pXX_sections.json` | 主题大纲（`code/title/from_seg/to_seg/kind/confidence/cards`） |
| `BLK-003_pXX_alignment.jsonl` | **主产物**：671 块 × `{id,t0,t1,page,section,anchor,kind,en,zh,cards,confidence}` |
| `BLK-003_pXX_corpus_en.md` | 人读版（英文，带时间戳与主题小节） |
| `BLK-003_pXX_corpus_en_zh.md` | 人读版（英中对照，逐块） |
| `BLK-003_pXX_notes_map.md` | 主题小节 ↔ 块 / 时间对照 |
| `BLK-003_pXX_cards_hits.jsonl` | 命中 `datasets/hms_lnp757` 的资料卡（关键词 + 章节人工标签） |

系列级文件（`source/`）：

| 文件 | 内容 |
| --- | --- |
| `source/BLK-003_all_en_zh.jsonl` | **机器学习用合并导出**：671 行，每行一个块，字段 `id/lecture/lecture_no/lecture_title/section/section_title/kind/confidence/t0/t1/page/anchor/en/zh/cards`（UTF-8，一行一 JSON） |
| `source/BLK-003_stats.json` | 逐讲与合计统计（块数、段数、字符数、节数、卡片） |
| `source/BLK-003_glossary.tsv` | 本专栏冻结 HMS 术语表（90 条，翻译协议嵌入） |

## 听课笔记（notes/）

- 索引：[`notes/README.md`](notes/README.md)
- **合订本**：[`notes/BLK-003_听课笔记_合订本_v1.pdf`](notes/BLK-003_听课笔记_合订本_v1.pdf)（**109 页**，11 讲书签）
- 每讲一份中文重述笔记：`notes/pXX/main.tex` + `notes/pXX/BLK-003_pXX_听课笔记_v1.pdf`（9–11 页），
  含 8 节（元数据摘要 / 导读 / 论证线 / 主题小节 / 讲者留下的问题 / 术语与记号表 / 时间轴 / 方法与可信度）。
- **板书截图**：每讲 2–4 张、合计 **44 张**（`notes/pXX/figures/`，854×480 原帧，按 `[t=hh:mm:ss]`
  从本地录像选取，`notes/pXX/figures.json` 记录来源与图注）。截图由项目负责人明确授权插入本课程笔记；
  讲者原话、板书画面与录像权利仍归 Nick Sheridan / IAS。
- 笔记写作纪律：讲者原话用 `\slq{时间}{英文短句}` 标时间，整理者补充一律 `\zm{...}`/“整理者按：”；
  公式用 LaTeX 重排，黑板看不清处标〔?〕；每篇导言区注明“B 级（未做公式逐条抽核）”。

## 口径

- **黑板类，无配套讲义页**：按 playbook 24 §1.1，`page` / `anchor` 一律为 `null`；`section` 指向
  `BLK-003_pXX_sections.json` 的主题大纲（由转写内容切出，逐讲 6–12 节），在 `notes_map.md` 里
  逐节列出时间与块范围。讲者在第 1 讲提到讲义放在 `math.ias.edu/~nicks/HMS.html`，本次未把该页
  或任何讲义 PDF 取入仓库（页面访问受限；且入仓会触发 L4 原页图像口径）。
- **时间锚点**：`t0`/`t1` 来自 ASR 段边界；`sections.json` 的 `from_seg`/`to_seg` 是原始 ASR 段号，
  `align.py` 按块的首段把块归到节。
- **英文**：faster-whisper `large-v3` 原始转写 + 每讲 `fixes.tsv`（真 TAB）纠错后的结果；口语未做
  书面化改写。术语 `initial_prompt` 内置约 170 个 HMS 术语/人名。
- **中文**：子代理按 `PROTOCOL.md` 逐块翻译（不总结、不省略，数学记号原样保留，术语按
  `BLK-003_glossary.tsv`），`collect_zh.py` 逐批校验条数/id/非空后才合并。听不清处 `〔?〕`。
- **切块**：按长度（target 260、上限 900 字符）与静音间隙（>4 s）切，不按句末标点（whisper 几乎不输出标点）。
- **资料卡**：`datasets/hms_lnp757`（36 张）中 15 张被关键词/章节标签命中，**仅作索引参考**，
  未逐卡核对内容；`cards` 字段不代表逐条外部核验。
- **视频/音频/帧**：全部在 `_local/hms/{video,audio,frames}`，候选帧在 `_local/notes_frames/`，
  `_local/` 已 gitignore；本目录只含转写、对齐、译文、笔记源码/PDF、选定的 44 张板书截图与脚本。

## 复现

见 [`tools/README.md`](tools/README.md)。最简命令（设好 `BLK_MODEL` 指向 large-v3 模型目录）：

```bash
cd 13_lecture_notes/BLK-003_sheridan2013_hms
export BLK_PART=p01
python tools/dl_parts.py 01 47512384
python tools/asr.py _local/hms/audio/p01.m4s source/p01/BLK-003_p01_asr 1800
python tools/fix_asr.py source/p01/BLK-003_p01_asr.jsonl source/p01/BLK-003_p01_asr_fixed.json
python tools/make_blocks.py source/p01/BLK-003_p01_asr_fixed.json source/p01/BLK-003_p01_blocks.jsonl 260
python tools/align.py
python tools/translate_batches.py --per 8
python tools/collect_zh.py
python tools/build_deliverables.py
python tools/gen_notes_map.py
python tools/check_all.py
# 全部 11 讲完成后：
python tools/build_series.py

# 听课笔记：抽候选帧 → 每讲写 notes/pXX/main.tex 并编译 → 自检与合订
python tools/extract_note_frames.py p01
# （整理 notes/pXX/main.tex、复制选定截图到 notes/pXX/figures/）
python tools/check_notes.py
python tools/build_notes_book.py
```

## 已知问题

1. **B 级未核**：未做 §5① 的公式/板书逐符号抽核；引用前请回原视频或原讲义核对。
2. **ASR 残留错**：`fixes.tsv` 每讲 11–27 条（合计约 200 条），仍会有听错的人名/术语；黑板板书未逐帧转录，
   `corpus_en.md` 只含口述层，不含板书公式的独立转录（仅 ASR 读出的式子）。
3. **无配套讲义锚点**：`anchor=null` 是刻意的；主题小节是自建大纲，不是讲者官方章节。
4. **翻译为 B 级**：子代理逐块翻译，术语大体按冻结表；个别口语句式偏书面或略去语气词；`check_all.py`
   只机判「无空译 / 无 ≥4 连拉丁词整句」，未逐句人工复核。两处已知已修：p04 块 48 `big quantum cup product`→
   「大量子上杯积」；p10 块 40 的 theta 展开式改为符号写法。
5. **`fixes.tsv` 中的通用规则可能过宽**（如 `operand`、`Poincare` 等小写词），重跑后请以 `corpus_en.md` 为准。
6. **时长**：以 B 站 API 的整秒时长记账；实际媒体解码时长可能相差 1–2 s（如 p01 3461.6 s）。

## 质量与升级

当前 **B**。升 **A** 需要：① 抽核 ≥30 处公式/板书（黑板类逐处标注来源，与录像帧一致）；② 时间轴随机 5 处
回放核对；③ 术语与 `01_corpus_zh/数语规范/` 对齐；④ 人工通读各讲 `corpus_en_zh.md`。升级后改本文件
「质量等级」与「复核」两行，编号不变。

## 版权

讲者 Nick Sheridan；录像版权归 IAS / 原发布方。本目录只含**转写、主题对齐、译文**（整理者自产，
CC BY 4.0），不含视频、音频、画面帧或讲义原页。收到撤下请求按 `COMPLIANCE.md` §9 处理。
