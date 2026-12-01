# SY08-05 工程简报（BRIEF）

> 这份文件是工程的「遗嘱」：任何人（或任何智能体）接手时，只读这一份就能接着干，
> 不需要再问作者当初为什么这样定。**改动本文件必须写进 §九 变更记录。**

## 一、目标

把 Dennis Gaitsgory 的 *Ind-coherent sheaves*（arXiv:1105.4857v8，2018-05-28 定稿，**124 页**）译成中文译注本，
并配一整套可检索的资料：五件套资料卡（速览 / 结果清单 / 论证地图 / 条款索引 / 术语文献勘误）+
若干概念卡 + 一份**导读笔记**（不在正文里，单独成篇）。

- 读者定位：读过 Hartshorne / Vakil 级别代数几何、知道导出范畴与 t-结构，但没系统学过
  「导出代数几何 + 归纳凝聚层」这套机器的研究生与青年学者。
- 它要解决的问题：IndCoh 这套机器散落在 Gaitsgory 的十余篇论文与 [GR] 两卷书里，
  本文是**唯一成体系的入口**，也是几何 Langlands 猜想「谱侧为什么必须是 IndCoh」的出处。
- 交付判定：见 §七 验收标准。

## 二、底本

| 项 | 内容 |
|---|---|
| 文件 | `底本_Gaitsgory_IndCoherentSheaves_arXiv1105.4857.pdf`（工程根目录） |
| 版本 | arXiv:1105.4857**v8**，PDF 生成于 2018-05-28；v7 为 2012-09-22 |
| 篇幅 | 124 页（PDF 页 = 印刷页，**1:1，无偏移**，可直接互查） |
| 结构 | 引言（§0.1–0.7，p3–12）+ 三部分：I 初等性质（§1–4，p13–46）、II 对应、!-拉回与对偶（§5–9，p47–99）、III 推广到叠（§10–11，p100–123）+ 参考文献 p124 |
| 逐页文本 | `工程文件/pages/pNNN.txt`（已把 ﬁ/ﬀ/ﬂ 等连字归一） |
| 逐页图像 | `工程文件/pages/pNNN.png`（160 dpi）——**公式的唯一权威** |
| 裁图 | `python 工程文件/prep.py crop 12 0.10 0.55 out.png`；`cropx 12 0.05 0.5 0.1 0.6 out.png` 可只取一栏 |
| Python | `C:\Users\admin\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe`（含 pymupdf） |

**铁律：文本层只能当检索线索。** PDF 文本层里 `∗` 与 `*` 不分、`!` 与 `1` 不分、
上下标错位、交换图塌成一串字母。凡涉及公式、上下标、交换图，一律回 PNG 目视核对。

## 三、术语决策（本工程最重要的一条，不许再议）

2026-12-01 作者（主人）明确指示：**按中文数学社区的通行术语，不许各译各的**。

| 英文 | 定案 | 依据 | 禁用 |
|---|---|---|---|
| coherent sheaf | **凝聚层** | Stacks Tag 01BX；[香蕉空间·凝聚层](https://bananaspace.org/wiki/凝聚层)；本库 693 处既有译法 | ~~相干层~~（本库旧译 158 处，SY07-05 等，**本项目一律不用**） |
| quasi-coherent sheaf | **拟凝聚层** | Stacks Tag 01BD；香蕉空间；本库 267 处 | ~~拟相干层~~（旧译 18 处） |
| ind-coherent sheaves | **归纳凝聚层**（记作 IndCoh） | Gaitsgory–Roques [IndCoh] Def. 1.2.1；本库 SY02-50 已冻结；首现写「归纳凝聚层（ind-coherent sheaves，记作 $\IndCoh$）」 | ~~Ind-凝聚层~~、~~归纳相干层~~ |
| proper morphism | **紧合态射** | 本库 termbase | ~~固有态射~~ |

- 全表见 `工程文件/work/glossary.tsv`（136 条，`foreign / zh / level / source`），
  全文词形**只许**用表里的 `zh` 列；表里没有的新术语，先加到表里再写正文。
- 「IndCoh / QCoh / Coh / Perf / DG / t-结构 / !-拉回 / ∗-拉回」这类**记号一律不译**，
  正体排版（`\mathrm{}`），与原文逐符号对照。
- 人名：首次出现「英文原名（中文）」，之后用中文（Verdier / Serre / Gorenstein / Noether
  这类已通行的直接用通行写法）；Gelfand、Gaitsgory、Lurie、Krause、Drinfeld 等保留原文。

## 四、交付物

| # | 交付物 | 路径 | 状态口径 |
|---|---|---|---|
| 1 | 中文译注本（LaTeX 源码 + PDF） | `源码/main.tex` + `sections/*.tex` → `成品/归纳凝聚层_中文译注本.pdf` | 两遍 xelatex 无错、无 overfull > 20pt |
| 2 | 工程简报（本文件） | `工程文件/BRIEF.md` | 定稿 |
| 3 | 文风与排版规范 | `工程文件/STYLE_GUIDE.md` | 定稿 |
| 4 | 术语表（TSV + LaTeX 附录） | `工程文件/work/glossary.tsv`、`源码/sections/s90_glossary.tex` | 冻结 |
| 5 | 通读笔记 | `工程文件/work/通读笔记.md` | 每节 3–6 条 |
| 6 | 疑点清单 | `工程文件/work/疑点清单.tsv` | 全部关闭或有结论 |
| 7 | 五件套资料卡 | `资料卡/00-速览.md` … `04-术语文献勘误.md` | §七 |
| 8 | 概念卡（JSON + 说明） | `资料卡/cards/*.json` | §七 |
| 9 | 导读笔记 | `资料卡/导读笔记.md`（另出 PDF 更好） | §七 |
| 10 | 工程总结 | `工程文件/deliverable/工程总结.md` | 收尾写 |

## 五、硬约束

1. **逐页对照**：每个 `sections/*.tex` 文件开头写
   `% 覆盖底本 pNNN–pNNN`，每译完一页留一行注释 `% pNNN`，便于回查。
2. **编号照抄**：正文编号（1.1.1 这类）、定理/定义编号（Def. 1.1.2）、公式编号（(1.1)）
   全部与原文一致。环境语法见 `STYLE_GUIDE.md` §3。
3. **公式零改写**：数学内容不改写、不"顺手化简"、不补证明。原文错的地方进 `\begin{kanwu}`，
   写明「原文疑误 + 依据 + 中译本处理」，正文照译并在脚注指出。
4. **译注必须带来源**（沿用 `playbook/01_数学文献翻译纪律.md` §2.5.3）：
   每条 `yizhu` 末句写 `[来源：A 级 …]` / `[来源：B 级 …]` / `[来源：I 级 SY02-50 …]`；
   没有外部依据的写 `[译者按（无外部依据）：…]`。**禁止编造页码、定理号、链接、访问日期。**

### 来源白名单（只许用这些）

**A 级（可作硬依据，必须能给到定理号/页码）**

- 底本自身：`arXiv:1105.4857`（页/编号直接引）。
- Gaitsgory–Rozenblyum, *A Study in Derived Algebraic Geometry* I–II（[GR]）——底本引用它处最多。
- Gaitsgory–Roques, *Ind-coherent sheaves*（[IndCoh]，即底本；另见讲义版）。
- Lurie, *Higher Topos Theory*（HTT）、*Higher Algebra*（HA）、*Spectral Algebraic Geometry*（SAG）。
- Stacks Project（**A 级但按 Tag 引用**，如 `[Stacks, Tag 08G4]`；它同时充当 B 级框架）。
- Grothendieck–Verdier / Hartshorne *Residues and Duality*、BBD *Astérisque* 100（t-结构与反常层）。
- Arinkin–Gaitsgory, *Singular support of coherent sheaves…*（本库 SY02-50 已译，可互引）。
- B. Toën / Toën–Vezzosi 关于 DG 范畴与导出代数几何的原始论文。
- 底本参考文献表（p124）里出现的每一篇：都属于 A 级候选，但**必须真的查到**再引。

**B 级（定框架、找线索，不得单独支撑定义/定理）**

- nLab 对应词条；Stacks Project 的导览页；EMS / MathWorld / DLMF。
- 正式出版的综述与讲义（如 Gaitsgory 的几何 Langlands 讲义、Drinfeld 的综述）。
- **香蕉空间 bananaspace.org**（中文社区百科）：用来核对中文术语与直觉表述，
  数学陈述仍须回 A 级。底本术语的中文对照以它 + 本库 termbase 为准。

**I 级（内部一致性依据，数学正确性须回 A）**

- 本库已交付工程：`SY02-50`（Arinkin–Gaitsgory，IndCoh 术语与译法）、`SY02-12`（晶体与 D-模）、
  `SY08-03`（给数学家的导出范畴）、`SY02-13`（Gaitsgory 几何 Langlands 非正式导论）、
  `SY02-27`（无穷范畴讲义）、`SY02-44`（扩展 Whittaker 范畴）。
- `corpus/out/terms.tsv`（全库术语表）。

**黑名单（不看、不引、不缓存）**

- 知乎、百度百科/知道、CSDN、简书、微信公众号、B 站/视频课笔记、个人博客、
  "笔记"类课程站、任何 AI 生成摘要。发现引用一律删除并记入 `疑点清单.tsv`。

## 六、分工与文件映射

正文按底本页切块，**一块一个文件**，块界与底本节界重合。
接口：`源码/main.tex` 按顺序 `\input` 下列文件（文件名已固定，不许改名）。

| 文件 | 底本页 | 内容 | 负责 |
|---|---|---|---|
| `s00_translator_note.tex` | — | 译者说明（底本、术语决策、译注体例、致谢） | 主译 |
| `s01_intro.tex` | 3–12 | 引言 §0.1–0.7 | 智能体 A |
| `s02_sec1.tex` | 13–17 | §1 归纳凝聚层（**范译，先读它再动手**） | 主译 |
| `s03_sec2.tex` | 18–21 | §2 非 Noether 情形 | 智能体 A |
| `s04_sec3a.tex` | 22–29 | §3.1–3.3 | 智能体 B |
| `s05_sec3b.tex` | 30–35 | §3.4–3.6 | 智能体 B |
| `s06_sec4.tex` | 36–46 | §4 从 QCoh 继承的性质 | 智能体 C |
| `s07_sec5a.tex` | 47–54 | §5.1–5.3（含 Part II 扉页文字） | 智能体 D |
| `s08_sec5b.tex` | 55–58 | §5.4–5.7 | 智能体 D |
| `s09_sec6.tex` | 59–71 | §6 定理 5.2.2 的证明 | 智能体 E |
| `s10_sec7a.tex` | 72–79 | §7.1–7.4 | 智能体 F |
| `s11_sec7b.tex` | 80–83 | §7.5–7.6 | 智能体 F |
| `s12_sec8.tex` | 84–88 | §8 下降 | 智能体 G |
| `s13_sec9.tex` | 89–99 | §9 Serre 对偶 | 智能体 G |
| `s14_sec10a.tex` | 100–106 | §10.1–10.6（含 Part III 扉页文字） | 智能体 H |
| `s15_sec10b.tex` | 107–109 | §10.7 | 智能体 H |
| `s16_sec11.tex` | 110–123 | §11 Artin 叠上的 IndCoh | 智能体 I |
| `s19_refs.tex` | 124 | 参考文献（照抄，不译标题） | 智能体 G |
| `s90_glossary.tex` | — | 术语对照表（由 `glossary.tsv` 生成） | 主译 |

- 每个文件只写**自己的页**，`\section`/`\subsection` 写在文件开头（照抄译文标题）。
- 扉页文字：p13 顶部 `Part I. Elementary properties.` → 「第一部分 初等性质」（由 `main.tex` 的
  `\partbox` 处理，**不要写进 s02**）；p47 `Part II…`、p100 `Part III…` 同理。
- 交接：每个智能体交回「文件 + 疑点清单行 + 本节 3–6 条通读笔记」，主译负责合稿、编译、抽检。

## 七、验收标准（全部满足才算完）

1. `cd 源码 && xelatex main.tex` 两遍，**0 error**；overfull hbox > 20pt 的数量 ≤ 3 且已记录。
2. 目录层级与底本一致（3 部分 + 11 节 + 57 小节，标题逐条对照）。
3. 术语：全文 `grep -c 相干层` = 0；`grep -c 拟相干` = 0；glossary 每条至少在正文出现一次
   （或注明该词底本未用）。
4. 编号：抽查 20 处交叉引用（如"定理 5.2.2""(9.3)""式 (0.1)"），译文编号与原文一致。
5. 资料卡五件套齐全，`01-结果清单` 覆盖底本全部编号定理/命题/引理（含"证明见 §6"这类）；
   `03-条款索引` 至少 80 条，能落到页；`04` 的勘误每条带页。
6. 概念卡 ≥ 8 张（IndCoh、Coh、t-结构、!-拉回、∗-拉回、Serre 对偶、奇异支撑、Gorenstein 态射…），
   JSON 字段与 `playbook/13` §3 一致，每张有最小例子。
7. 导读笔记 ≥ 6000 字，回答四个问题：为什么需要 IndCoh（三个理由）；本文的证明骨架（三块）；
   与 [GR]/[IndCoh]/几何 Langlands 的位置关系；读它之前该会什么、读之后该读什么。
8. `工程文件/deliverable/工程总结.md` 写清：页数、字数、编号环境计数、译注数、勘误数、
   遗留问题（"校对抽检级"还是"逐句对读级"必须明说，不许含糊）。

## 八、进度

| 日期 | 事件 |
|---|---|
| 2026-12-01 | 立项；提取逐页文本与页图；术语定案（凝聚层 / 归纳凝聚层）；写 BRIEF、STYLE_GUIDE、glossary |

## 九、变更记录

| 日期 | 变更 | 理由 |
|---|---|---|
| 2026-12-01 | 初版 | 立项 |
