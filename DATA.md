# 数据说明（DATA）· 数译平行语料

> 版本：v0.1（2026-12-08，数据工程第一批试点）
> 范围：GMN 系列 6 部有 LaTeX 源码的译本（GMN1/2/3、SNFN、HSN2、QFTG）
> 产出：`data/parallel.jsonl`（段落级「原文 TeX ↔ 译文 TeX」对齐）、`data/parallel_stats.json`、`data/glossary.tsv`、`data/cards.jsonl`
> 生成：`python tools/export_corpus.py`（语料）、`python tools/export_glossary_cards.py`（术语/卡片）
> 原则：只读本地翻译工程，不改动 `08_source_code/`；所有原文文本均来自仓库已公开的 arXiv 源码，不引入新的原文扫描件。

## 1. 四个数据集

| 文件 | 内容 | 规模（试点） | 用途 |
|---|---|---|---|
| `data/parallel.jsonl` | 段落级平行语料：同一段落的英文底本 TeX 与中文译文 TeX | **5,485 对**；中文 243,307 tokens / 767,579 字符；英文 334,458 tokens / 1,415,788 字符 | 翻译模型 SFT、双语检索、术语抽取 |
| `data/glossary.tsv` | 系列术语总表（英—中—依据—范围—状态） | 311 条 | 术语约束、评测、词表注入 |
| `data/cards.jsonl` | 资料卡按 `##` 小节切分 | **197 张卡**（8 部 × 5 文件，226,306 字符） | 检索增强、结构化知识、卡式评测 |
| （后续）`data/zh_mono.jsonl` | 中文单语长文（现有 `01_corpus_zh/zh_paragraphs.jsonl` 已覆盖） | <!--stats:corpus.paragraphs-->51,650<!--/stats--> 段 | 中文 CPT / 语言模型冷启动 |

## 2. `parallel.jsonl` 字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | `SY01-32-00001`，工程号 + 5 位流水 |
| `pkg` | string | 仓库工程号（`SY01-27` 等） |
| `book` | string | 内部简称：GMN1 / GMN2 / GMN3 / SNFN / HSN2 / QFTG |
| `seq` | int | 全书内序号（按原文顺序） |
| `chunk` | string | 译文分块文件名（溯源到 `源码/chunks/chNN.tex`） |
| `kind` | string | `text` / `equation` / `heading` |
| `section_zh` / `section_en` | string | 当前一级节标题（中/英） |
| `subsec_zh` / `subsec_en` | string | 当前二级节标题（中/英） |
| `zh` | string | 中文段落，**保留 LaTeX 公式与宏**，未做去标记 |
| `en` | string | 英文段落，保留 LaTeX |
| `zh_chars` / `en_chars` | int | 字符数（含 LaTeX） |
| `ratio` | float | `zh_chars / en_chars`；中文通常 0.4–0.6 |
| `zh_tokens` / `en_tokens` | int | 估算值：中文字符/1.6 + 英文词×1.3；英文按 4.2 字符/token |
| `source` | string | arXiv 号或课程来源 |
| `license` | string | 许可分档，见 §4 |
| `flags` | list | `ratio` 表示长度比异常（<0.25 或 >1.1），需人工抽检 |

## 3. `parallel_stats.json`

按书给出 `zh_blocks / en_blocks / pairs / unpaired_zh / unpaired_en / coverage_zh / median_ratio / zh_tokens / en_tokens`，另给全库合计。

试点结果：

| 书 | 块（中/英） | 对齐对 | 中文覆盖率 | 中位长度比 | 中文 tokens |
|---|---|---:|---:|---:|---:|
| GMN1 | 805 / 794 | 791 | 98.3% | 0.546 | 36,289 |
| GMN2 | 1833 / 1767 | 1758 | 95.9% | 0.524 | 83,923 |
| GMN3 | 1152 / 1146 | 1142 | 99.1% | 0.490 | 58,797 |
| SNFN | 588 / 568 | 562 | 95.6% | 0.479 | 24,269 |
| HSN2 | 214 / 212 | 212 | 99.1% | 0.463 | 9,709 |
| QFTG | 1038 / 1035 | 1020 | 98.3% | 0.598 | 30,320 |

（合计 5,485 对、243,307 tokens；逐书数据以 `parallel_stats.json` 为准。）

## 4. 许可分档

| 档 | 判据 | 发布策略 |
|---|---|---|
| **A** | 底本为公有领域 / CC BY / 作者明确许可 | 可发布原文与译文，可商用 |
| **B** | 底本为 arXiv 预印本（默认保留权利） | **发布译文与对齐语料**，标注底本与「不代作者授权」；商用/再分发需作者许可；原文 PDF 不入库 |
| **C** | 出版社版权 / 无公开许可 | 只做内部研究，不发布原文或全文译文 |

本批 6 部全部为 **B** 档。译文是演绎作品；仓库对译文层不另设限制，也不代原作者授权；权利方通知后 48 小时内撤下。

## 5. 对齐方法

1. 两边都按空行切块；`equation/align/multline/gather/tikzcd` 各自成块（`kind=equation`）；图环境丢弃，`\insfig` 仅保留图注。
2. 全局单调 DP 对齐块序列：段落按「中文/英文长度比」给代代价（中位比 0.5，容差宽），标题按级别，公式块同类优先；gap 代价 0.85。
3. 标题对齐后记录 `section_*` / `subsec_*`，供按节取子集。
4. 拒绝：任一侧为空、长度 <2、标题级别不一致的记录不写入。
5. 已知偏差：
   - 摘要不在 chunks 内（只译正文），因此英文摘要块未配对；覆盖率因此略低于 100%。
   - 公式块高度对齐（ratio≈1.0），但宏名可能不同（如 `\sf` vs `\sfm`），比对数学时应先宏展开。
   - 列表项（`\item`）各自成块，可能与原文列表的切分不完全一致。
   - 目前**没有页级对齐**；页码信息需从 `page_orig` 另行补（后续版本）。

## 6. 复现

```bash
cd 数译发布/gitee_shuyi
python tools/export_corpus.py                 # 6 部全部
python tools/export_corpus.py --only SNFN     # 单部
python tools/export_glossary_cards.py         # 术语 + 卡片
```

依赖：Python 3.10+，仅标准库。

## 7. 下一步

- 扩到全部有 TeX 源码的工程（当前规模见 `_meta/stats.json` 的 `projects.with_tex`），预计 5–10 倍于本试点。
- 加页级对齐（从 `工程文件/work` 的分页标记或 PDF 页码映射）。
- 公式规范化（宏展开、`\left`/`\right` 归一），再做公式级检索。
- 去重与质量闸门：`ratio` 异常、重复段落、译文缺句检测。
- 生成 `data/llms.txt` 与 `data/sitemap.xml` 静态层（草案见 `tools/build_static.py`）。
