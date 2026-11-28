# BRIEF · SY02-50 凝聚层的奇异支撑与几何 Langlands 猜想

## 1. 书目

| 项 | 内容 |
| --- | --- |
| 作者 | D. Arinkin, D. Gaitsgory |
| 题名 | *Singular support of coherent sheaves and the geometric Langlands conjecture* |
| 出处 | arXiv:1201.6343v4 [math.AG]，2014-11-03 |
| 篇幅 | 158 页（印刷页 = PDF 页，偏移 0） |
| 主题 | SY02 几何 Langlands |
| 语向 | 英 → 中 |
| 译本 | 本项目 v1.0，全文译注本 |

## 2. 底本与工作文件

- 底本 PDF 不入库（出版社/arXiv 版权）。工作副本：`AG_work/` 下抽文本与页面 PNG。
- 抽文本：`AG_work/pages/pNNN.txt`（p001–p158，逐页 pymupdf 抽取）。
- 页面图：`工程文件/work/pages/pNNN.png`（140 dpi 灰度，已由 `.gitignore` 的 `**/pages/` 排除）。
- 文本层散文可读，但公式、上下标与交换图被打散（如 $\mathrm{Spec}$、$\Sym$ 竖排，$\check G$ 被拆成 `G∨`），**所有公式必须对照页面图重建**，不能直接抄文本层。

## 3. 结构页表（节 → 印刷页）

| 节 | 题名 | 页 |
| --- | --- | --- |
| 1 | Introduction（引言） | 3 |
| 1.1 | Statement of the results（结果陈述） | 3 |
| 1.2 | The point-wise approach（逐点进路） | 7 |
| 1.3 | What else is in the paper（本文其余内容） | 9 |
| 1.4 | Organization of the paper（组织结构） | 13 |
| 1.5 | Conventions（约定） | 14 |
| 1.6 | Acknowledgements（致谢） | 16 |
| 2 | Quasi-smooth DG schemes and the scheme of singularities | 16 |
| 3 | Support in triangulated and DG categories | 22 |
| 4 | Singular support of ind-coherent sheaves | 33 |
| 5 | Global complete intersection and Koszul duality | 41 |
| 6 | Point-wise approach to singular support | 53 |
| 7 | Functorial properties of $\IndCoh_Y(Z)$ | 59 |
| 8 | Singular support on stacks | 75 |
| 9 | Global complete intersection stacks | 85 |
| 10 | The stack $\LocSys_G$: recollections | 91 |
| 11 | Global nilpotent cone and formulation of the conjecture | 102 |
| 12 | Compatibility with Geometric Satake | 105 |
| 13 | Compatibility with Eisenstein series | 119 |
| A | Action of groups on categories | 126 |
| B | Spaces of maps and deformation theory | 129 |
| C | Thomason–Trobaugh "with supports" | 134 |
| D | Finite generation of Exts | 135 |
| E | Recollections on $\mathrm{E}_2$-algebras | 136 |
| F | Hochschild cochains of a DG scheme and groupoids | 139 |
| G | Hochschild cohomology and Lie algebras | 147 |
| H | Other approaches to singular support | 153 |

正文分三部分：第 I 部分（预备）§2–§3，第 II 部分（$\IndCoh$ 的奇异支撑）§4–§9，第 III 部分（几何 Langlands 应用）§10–§13。

## 4. 翻译决定

1. **底本页码即PDF页码**，页首 `\srcpage{N}` 与底本印刷页码一一对应，不做偏移。
2. **编号照抄底本**：定理/命题/引理/推论/定义/例/注的编号（如 Theorem 1.3.8）用 `\numthm{1.3.8}` 原样写入；底本编号跳号处照跳，不重排。
3. **无标题编号段落**（2.2.6. 这类）不造环境，写 `\par\noindent\textbf{2.2.6.}`，与底本版式一致。
4. **公式按页面图重建**，不用文本层；交换图用 tikz-cd 重画，保持与底本同构。
5. **术语**：以 `工程文件/work/glossary.tsv` 为唯一裁决表；表内未收者按全库 `01_corpus_zh/termbase.jsonl` 既有译法，仍无者首次出现时以「中文（English）」给出并登记入表。
6. **译注**：底本脚注用 `\ofn{}`，译注用 `\yizhu{内容}{来源}`；每节译注不超过 4 条，只注术语辨析、底本笔误、与后续章节的呼应。
7. **人名**：音译，且「人名 + 汉字」之间保留一个半角空格（如 `Koszul 对偶`、`Drinfeld 的`）；纯外文人名不译。
8. **底本笔误**：保留原意并在译注/源码注释中标出，另立 correction 资料卡；已发现：§1.3.9(a) 印刷页 11 `$\mathcal{F}\in\QCoh(\mathcal{F})$` 应为 `$\QCoh(Z)$`。

## 5. 状态

| 项 | 状态 |
| --- | --- |
| 源码（`源码/`） | **完成**：21 个 section 文件，正文+附录 A–H+参考文献+术语表；`xelatex main` 三遍 0 error、0 Overfull，168 页 |
| 成品 PDF（`工程文件/deliverable/`） | **完成**：`SY02-50_凝聚层的奇异支撑与几何Langlands猜想_中译注本.pdf`，964 KB |
| 资料卡（`datasets/ags/`） | 34 张（概念 26 + 推导 5 + 勘误 3；A–I 九轨），`card_spec_check.py --set ags --strict` hard=0、warn=0 |
| 五件套（`资料卡/`） | **完成**：00 速览、01 结果清单（270 条）、02 论证地图、03 条款索引、04 术语文献勘误 |
| 术语表并入 `01_corpus_zh/termbase.jsonl` | **完成**：65 条（A 54 / B 11），`pkg=SY02-50`；`build_norm.py --check` 通过 |
| RELEASE_REGISTER + `03_translations_meta/SY02-50/` | 投稿信息已写；登记待跑 `tools/build_release_register.py` |
| 双远端推送（Gitee / AtomGit） | 待推 |

统计：正文 48,840 汉字，tex 源码 8,870 行；译注 22 条（`\yizhu`/`\yizhuw`），原文脚注 23 条（`\ofn`）。

## 6. 验收

- `xelatex main` 三遍 0 error，页数与底本 158 页相当（±20%）→ 168 页，达标。
- `python 工程文件/tools/check_section.py` 全绿；`python make_stats.py --check`、`python tools/check_numbers.py`、`python tools/build_norm.py --check` 通过。
- 资料卡 `python tools/card_spec_check.py --set ags --strict` hard=0、legacy=0。

## 7. 变更记录

- 2026-11-28：建项目；front matter + §1 由主控写，§2–§13 与附录 A–F 由 8 个并行译者写，附录 G、H 与参考文献由主控补。
- 2026-11-28：统一 `\numthm` 前置（amsthm 在 `\begin` 时排标题头）；「锥状」统一（原 s12 用「锥形」）；`\Cone` 等 10 个宏补入 preamble。
- 2026-11-28：附录编号改 `\thesection = 附录~\Alph{section}`，`\l@section` 加宽至 4.6em；p.125 的「推论 3.3.9」径改为 13.3.9 并加译注。
- 2026-11-28：全书编译通过，成品 PDF 与资料卡五件套、34 张卡片完成；术语并入 termbase；RELEASE_REGISTER 登记。
