# SY02-116 交接单（HANDOFF）

**状态：已交付。** 底本全文（§1–§6 + 附录 A + 参考文献）已译完，整书三遍 xelatex 编译通过，构件清单齐备。

## 一、底本与成品

| 项 | 值 |
|---|---|
| 底本 | Edward Witten, *Gauge Theory And Wild Ramification*, arXiv:0710.0631v1（63 页） |
| 底本 PDF | `工程文件/work/底本.pdf`（737,396 字节，书页码 = PDF 页码） |
| LaTeX 源 | arXiv e-print 原始源 `wild.tex`（4,326 行）+ 7 个 EPS；存 `工程文件/work/src_raw/`，UTF-8 转换副本 `工程文件/work/wild_utf8.tex` |
| 成品 | `成品/SY02-116_规范理论与野分歧.pdf` |
| 成品规格 | **58 页**，**776,409 字节**，sha256 前 16 位 **c029de1f29d79ae5** |

## 二、目录结构

```
SY02-116_规范理论与野分歧/
├── BRIEF.md                    工程简报（含必读清单）
├── 版权与署名.md
├── 源码/
│   ├── main.tex                主文件（preamble + 标题 + 摘要 + 输入各块）
│   ├── refs.tex                参考文献（25 条，标题保留英文）
│   ├── front/导读.tex          译者导读
│   ├── chunks/ch01..ch19.tex   译文分块（19 块）
│   └── 图/wild1..wild7.pdf     由 EPS 转出的图
├── 成品/SY02-116_规范理论与野分歧.pdf
├── 资料卡/                     五件套（00 速览 / 01 概念 14 条 / 02 命题 12 条 / 03 条款索引 / 04 术语文献勘误）
└── 工程文件/
    ├── work/
    │   ├── 通读笔记.md          含「开工前阅读确认」（12 份必读，逐条）
    │   ├── 疑点清单.tsv         21 条（D01–D21），未解 = 0
    │   ├── glossary.tsv        219 条（en / zh / basis / note）
    │   ├── definitions.tsv       8 条
    │   ├── chunks.json          19 块元数据（页码区间供 gate 用）
    │   ├── contracts/           19 份译前契约（均「状态: 已审」）
    │   ├── src_chunks/          19 份原文切片（校对基准）
    │   ├── tools/               全流程脚本（见下）
    │   ├── pages/               底本逐页文本（01..63）
    │   └── 底本.pdf / wild_utf8.tex / src_raw/
    └── HANDOFF.md               本文件
```

## 三、重编译

```bash
cd 源码
xelatex -interaction=nonstopmode main.tex   # 三遍
xelatex -interaction=nonstopmode main.tex
xelatex -interaction=nonstopmode main.tex
```

或用脚本（自动三遍、计数、搬到 `成品/`）：

```bash
python 工程文件/work/tools/build.py --deliver
```

`工程文件/work/tools/` 里的其它脚本：

| 脚本 | 作用 |
|---|---|
| `mk_source.py` | latin-1 原始源 → UTF-8，切 19 块，EPS → PDF |
| `mk_skeleton.py` | 生成 refs.tex / 导读占位 / chunks 占位 |
| `mk_figs.py` / `patch_figs.py` / `fix_figs.py` | 测图 ink bbox，生成 `trim/clip` 参数并统一写入 |
| `verify_chunk.py` | 逐块比对数学片段多重集、环境数、label/ref/cite 序列、残留英文、标点、译注来源 |
| `gen_contracts.py` / `gen_glossary.py` / `add_gloss.py` | 生成契约与术语/定义/疑点表 |
| `build.py` | 三遍编译 + 计数 + 交付 |
| `stats.py`（临时脚本见 `/tmp`） | 统计汉字、译注、条目数 |

## 四、分块表

| 块 | 源码行（1-based） | PDF 页 | 内容 | 汉字 |
|---|---|---|---|---|
| ch01 | 95–276 | 1–3 | §1 引言 | 1951 |
| ch02 | 277–523 | 4–6 | §2.1 预备知识 | 2106 |
| ch03 | 524–752 | 7–10 | §2.2–2.3 Stokes 射线 / 扩大扇区 | 2006 |
| ch04 | 753–887 | 11–12 | §2.4–2.5 Stokes 矩阵 / 分类 | 1226 |
| ch05 | 888–1095 | 13–15 | §2.6–2.7 全局视角 / 拓扑解释 | 2037 |
| ch06 | 1096–1273 | 16–18 | §2.8–2.9 等单值形变与辛结构 / 本文策略 | 1873 |
| ch07 | 1274–1567 | 19–21 | §3.1–3.2 交换奇点局部模型 / Hitchin 模空间 | 2234 |
| ch08 | 1568–1891 | 22–26 | §3.2（续）–3.4 复结构 I、对偶、曲面算符、量子参数 | 3107 |
| ch09 | 1892–2078 | 27–29 | §4.1–4.2 序算符与无序算符 / 曲面算符的类比 | 1572 |
| ch10 | 2079–2330 | 30–33 | §4.3–4.4 β 依赖 / 野情形 | 2077 |
| ch11 | 2331–2555 | 34–37 | §4.5–4.6 平坦联络 / 与等单值性的关系 | 1840 |
| ch12 | 2556–2681 | 38–39 | §5 前言（四个基本事实） | 1264 |
| ch13 | 2682–2905 | 40–42 | §5.1 与余切丛的关系 | 1941 |
| ch14 | 2906–3209 | 43–46 | §5.2–5.3 拓扑 / 从 A-膜到 D-模 | 2657 |
| ch15 | 3210–3448 | 47–49 | §5.4–5.5 对偶的重述 / 对称性 | 2428 |
| ch16 | 3449–3642 | 50–52 | §6.1 半单奇点 | 1830 |
| ch17 | 3643–3780 | 53–54 | §6.2（前段）非半单奇点 | 1291 |
| ch18 | 3781–3981 | 55–57 | §6.2（后段）D-模描述 / 一般情形的提示 | 2096 |
| ch19 | 3982–4177 | 58–62 | 附录 A Stokes 矩阵的例子 | 1716 |

合计 **37,252 汉字**（不含公式与英文术语），译注 **57 条**（每块 3 条）。

## 五、术语与口径

- 第一依据：`01_corpus_zh/数语规范/几何Langlands术语表_v2.tsv`；第二依据：`SY02-113`、`SY02-114` 的 `glossary.tsv`；冲突以全局表为准，均记入 `资料卡/04-术语文献勘误.md`。
- 本工程 219 条术语在 `工程文件/work/glossary.tsv`（列 en / zh / basis / note），依据列按 `原书:` / `原始论文:` / `本库:` / `通行:` 写法。
- 关键裁决：wild ramification = 野分歧、tame = 驯顺分歧、irregular singularity = 非正则奇点、isomonodromic deformation = 等单值形变、surface operator = 曲面算符（与 SY02-113 的「算符」一致；SY02-115 题名作「算子」，不改他工程，只在勘误 T01 记录）、brane = 膜、Stokes/Borel/Levi 等保留原文。

## 六、原文勘误

`工程文件/work/疑点清单.tsv` 21 条（D01–D21，全部「已解」，未解 = 0），对应 `资料卡/04-术语文献勘误.md` 第三节 E01–E15。处理原则统一：**数学零改动，照录原文，以译注说明**。

## 七、质检结论（可复现）

| 项 | 结果 |
|---|---|
| `verify_chunk.py`（19 块） | **19/19 PASS**（数学片段多重集、环境数、label/ref/cite 序列、`\def` 行、结构计数全部一致） |
| `translate_kit.py gate` | `✓ 通过：通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔` |
| `translate_kit.py check` | `全部通过：黑名单 0、译注来源 0 缺失、引用闭合、无残留标记` |
| xelatex 三遍 | error **0**、Overfull \hbox **0**、Overfull \vbox **0**、Missing character **0**、未定义引用 **0** |

check 的附加提示：环境数「原文 1 个定理/定义类标记，译文 0 个」——底本正文未使用定理环境（全是散文体叙述），故此提示为正常现象；译注密度 1.4 条/千字；术语表 220 条，未在译文出现的 52 条（多为同义词备条）。

## 八、已知事项与后续可做

1. **`\zhnote{}` 内不用 `$…$`**：`verify_chunk.py` 会把脚注里的 `$…$` 计入数学片段多重集而误报；需要数学时用 `\ensuremath{…}`（已在 ch09/ch16/ch18 使用）。
2. **7 张图**用 `\includegraphics[width=…,trim={…},clip]{图/wildN.pdf}` 嵌入：EPS 的 BoundingBox 比实际墨迹大，故按 ink bbox 裁切，宽度按原文 `\epsfxsize=3in` 折算。改图会破坏 `verify_chunk.py` 的 `\includegraphics` 计数一致性，须同步改 `src_chunks/`。
3. **原文局部 `\def` 不可删**：全书 30 余处局部宏（`\CA`、`\EUM`、`\MM` 等）就写在正文流里，删掉会让后文报错。
4. **`\neg` 被原文重定义为 `\negthinspace`**（用于 `{}^L\neg G`），不是逻辑否定，不得"修正"。
5. 目录只列到节（`tocdepth=1`）；如需小节，改 `main.tex` 中该设置即可。
6. 参考文献 25 条按惯例保留英文原貌，未译标题。
