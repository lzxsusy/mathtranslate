# SY02-124《几何 Langlands 笔记：DG 范畴通论》——工程说明

- 底本：Dennis Gaitsgory, *Notes on Geometric Langlands: Generalities on DG Categories*（作者网页讲义，末署 2012-12-30），PDF 17 页，无 LaTeX 源。
- 译本：《几何 Langlands 笔记：DG 范畴通论》中译注本 v1.0，2026-12-07，18 页。
- 权利处置：作者自印讲义，成品**不公开**（L4 禁入）；源码 L2 公开·受限，作者要求即撤；底本 PDF、页图、逐页文字层不入库。
- 资料卡：`datasets/sy02124/`，34 张（concept 13 / theorem 13 / derivation 6 / correction 2）。

## 目录结构

| 路径 | 内容 |
|---|---|
| `源码/main.tex` | 主文件：扉页说明、目录、按 s01→s06 + refs 顺序 `\input` |
| `源码/preamble.tex` | 版式与宏：CTeX 中文、三级编号计数器、`\srcpage`/`\yizhu`/`\todo`/`\term`、`nitem`、`\untitledsubsection`、记号宏 |
| `源码/chunks/s01.tex`–`s06.tex` | 六节译文（每节一份，首行 `\section`，译者独立写作） |
| `源码/chunks/refs.tex` | 参考文献（六条，照底本） |
| `工程文件/work/sections.json` | 每节的底本页与条目序列（check_sections 的比对基准） |
| `工程文件/work/glossary.tsv` | 冻结术语表 103 条（英文/中文/等级/说明） |
| `工程文件/work/异译黑名单.tsv` | 禁用译法 13 条 |
| `工程文件/work/术语豁免.tsv` | 语境豁免 3 条（lax / proper / D-module） |
| `工程文件/work/src/s01–s06.tex` | 按节切分的**英文原文**（check_terms 用；从页图重校；**L4，不入库**，`.gitignore` 已排除整个 `work/src/`） |
| `工程文件/work/src/pdfpage/p01–p17.txt` | 底本 PDF 文字层逐页抽取（坐标用；与页图有出入处以页图为准；**L4，不入库**） |
| `工程文件/tools/check_chunk.py` | 单节体检（结构/禁用命令/未译/译注前缀） |
| `工程文件/tools/check_sections.py` | 全书结构闸门（首行/页锚/条目序列/小节数/未译） |
| `工程文件/tools/check_terms.py` | 术语闸门（glossary 覆盖 + 黑名单） |
| `工程文件/tools/build_book.py` | 编译 + 统计（错误/Overfull/缺字/页数） |
| `工程文件/deliverable/*.pdf` | 成品 v1.0 |
| `工程文件/reports/` | 翻译/编译/术语/QA/卡片/逻辑报告 |

## 复现（仓库根目录执行）

```bash
python 08_source_code/SY02-124_几何Langlands笔记DG范畴/工程文件/tools/check_sections.py
python 08_source_code/SY02-124_几何Langlands笔记DG范畴/工程文件/tools/check_terms.py
python 08_source_code/SY02-124_几何Langlands笔记DG范畴/工程文件/tools/build_book.py --passes 3 \
  --out "08_source_code/SY02-124_几何Langlands笔记DG范畴/工程文件/deliverable/SY02-124_几何Langlands笔记DG范畴_中译注本_v1.0.pdf"
python 01_corpus_zh/数语规范/tools/term_align.py "08_source_code/SY02-124_几何Langlands笔记DG范畴"
python datasets/sy02124/tools/gen_index.py --check
python datasets/sy02124/tools/qa_quote_check.py
python tools/card_spec_check.py --set sy02124 --strict
python datasets/langlands_release/tools/build_release.py
python make_stats.py && python tools/build_site.py
```

## 体例要点（与底本对照时先读这里）

1. **三级编号**：定理类环境与普通编号段落（`nitem`）共用一个计数器，输出 `节.小节.序号`，与底本逐条相同；条目序列见 `work/sections.json`。
2. **无标题编号小节**（4.3/4.5/4.6/4.7/4.8）：`\untitledsubsection` 让编号与正文接排，不单占行、不入目录。
3. **页锚**：`\srcpage{n}` 灰体边注标底本页，正文与底本 17 页一一对应。
4. **译注**：`\yizhu{类型：…}` 出脚注，类型限「术语背景 / 原文省略 / 原文笔误 / 存疑」，须给依据；全书 29 条，0 条 `\todo`。
5. **公式**：照排底本，不改号、不合并；底本自编号公式用 `\tag*{}` 保留；交换图用 tikz-cd（3 幅）。
6. **术语**：以 `work/glossary.tsv` 为准，首现 `\term{中文}{English}` 括注；与 `01_corpus_zh/数语规范/几何Langlands术语表_v2.tsv` 逐条对齐（0 冲突）。

## 已知遗留

- 底本 §4 标题居中、正文三级号正体，译文统一 `\section` 左对齐、`nitem` 粗体（体例统一优先，已在 `reports/build.md` 记录）。
- 底本自身笔误 13 处、残缺句 1 处、疑点 5 处，均照底本并出译注，见 `reports/logic.md` 第 6 节。
- 本工程与 `SY02-104`（同一底本的旧译本，2026-12-05）内容重叠，按施工单独立交付，`RELEASE_REGISTER.csv` 备注已注明。

## 发布层增量（2026-12-07）

施工单 §6 要求 `splits/M6/manifest.json` 收录本作品。`build_release.py` 在本分支全量重跑会把其他作品降级（本分支的 `_meta/Langlands语料盘点_2026-12.tsv` 滞后于主工作区未提交的盘点更新，例如 SY02-55 在盘点里是「补充/未归入」），因此**未提交全量重生成结果**，改为按 `build_release.py` 的口径增量写入：

- `datasets/langlands_release/splits/M6/manifest.json`：works 12→13，新增 SY02-124 条目（17 页 / 52 条 / 13 证 / 1 注 / 182 段 / 6731 字 / 34 卡），totals 同步。
- `datasets/langlands_release/release_manifest.json`：M6 与全局 totals 同步同一增量（全局 works 104→105、cards 2431→2465）。
- `_meta/Langlands语料盘点_2026-12.tsv` 已加 SY02-124 行，`_meta/gl_taxonomy.json` 的 M6 已加条目——下次在完整盘点上重跑 `build_release.py`，结果应与本次手工增量一致。

## 不入库清单（L4）

- `工程文件/work/src/`（英文原文切片 + 底本 PDF 文字层）、`工程文件/deliverable/*.pdf`（成品）均由 `.gitignore` 排除，只留本地；复现引文核验需先从底本重建这两类文件。
