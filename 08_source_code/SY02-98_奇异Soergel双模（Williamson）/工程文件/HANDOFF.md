# SY02-98 HANDOFF（交接说明）

> 面向接手本工程的人/会话。**本文件为完稿版**，最后更新：2026-12-05 15:15。

## 一、一句话状态

**已完工**：底本（arXiv 电子源 + 71 页 PDF）→ 13 块按页切块 → 逐块中译 → 三遍 xelatex 出 82 页成品 → `translate_kit.py` gate 与 check 双双通过。成品与全部必交产物已落盘，**未做任何 git 操作**。

## 二、目录

```
SY02-98_奇异Soergel双模（Williamson）/
├─ source/                  底本（main.pdf 71 页、tex/ssbim.tex、src.tar.gz）——不入库
├─ 源码/
│  ├─ main.tex              拼装入口：中文前置页 + ctex 注入 + \input{chunks/c01..c13}（文献另置 refs.tex 后置）
│  ├─ refs.tex              第一份参考文献（37 条，3283–3418 行切出）
│  ├─ 源文/cNN.tex          英文原件（切块快照，只读，供 diff 用）
│  ├─ chunks/cNN.tex        译稿（13 块）
│  └─ main.pdf/log/aux/toc  编译产物
├─ 工程文件/
│  ├─ BRIEF.md              原文表 / 施工方式 / 分块表 / 完稿对账 / 已知坑
│  ├─ HANDOFF.md            本文件
│  └─ work/
│     ├─ 通读笔记.md         主旨 / 论证 / 体裁 / 阅读顺序
│     ├─ 疑点清单.tsv        D01–D12（9「已决」+ 3「已解」），未解 0
│     ├─ glossary.tsv        45 条术语（含表头 46 行）
│     ├─ definitions.tsv     14 条定义（含表头 15 行）
│     ├─ chunks.json         13 块页码/主题
│     ├─ 编译统计.json       最终编译统计（本文件数据来源）
│     ├─ contracts/cNN.md    每块契约，「状态: 已审」
│     ├─ pages/ pNNN.txt     底本逐页文字层（页码核对用）
│     └─ page_marks.json     页 ↔ 块起始映射
├─ 资料卡/                   五件套（00 速览 / 01 概念 22 条 / 02 命题 18 条 / 03 条款索引 / 04 术语文献勘误）
├─ 成品/SY02-98_奇异Soergel双模.pdf
├─ 版权与署名.md
├─ tools_make_chunks.py      按行切块（含 \excise 配对屏蔽）
├─ tools_pages.py            用 PDF 文字层定位每块起始印刷页（NFKC 归一化连字）
├─ tools_build_main.py       拼装 main.tex / 中文化前导区
├─ tools_prep_meta.py        生成 work/ 元数据与契约
├─ tools_check_chunk.py      逐块自检（环境/label/ref/cite/数学多重集/英文/标点/译注）
├─ tools_mathcheck.py        源文 ↔ 译稿 数学多重集/环境序列/label 序列比对
└─ tools_finalize.py         三遍编译 + 统计 + 成品 + sha256
```

## 三、施工约定（接手必读）

1. **只动 `源码/chunks/`**；`源码/源文/` 只读；`main.tex`、工具脚本改动前先看 BRIEF「已知坑」。
2. **数学零改动**：`$...$`、`\[...\]`、`\begin/end`、`\label/\ref/\eqref/\cite`、`xymatrix` 图内部保持原字符；只译散文与 `\text{}`/`\mbox{}`/`\emph{}` 内的人话。允许的**排版性**改动只有两类（不动物件内容）：长公式加 `gathered` 断行/`\\` 换行，`\xymatrix@C-…@R-…` 收字节距。
3. 每块译完跑 `python tools_mathcheck.py cNN` 与 `python tools_check_chunk.py cNN`，都要 0 差异。
4. 编译：`cd 源码 && PATH=/c/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64:$PATH xelatex -interaction=nonstopmode main.tex` 三遍；或 `python tools_finalize.py`。
5. **禁止 git**：台账与提交由总控回填。

## 四、分块与译者

| 块 | 原文页 | 内容 | 源行数 | 原译者 |
|---|---|---|---|---|
| c01 | p1–p4 | §1 引言、§1.1 应用（Soergel 猜想、Harish-Chandra、HOMFLYPT、spherical） | 202 | t01 |
| c02 | p4–p8 | §1.1 后半、§1.2 总览、§1.3 结构、§2.1 Coxeter | 249 | t02 |
| c03 | p8–p16 | §2.2 Hecke 代数胚、§2.3 Schur 代数胚（开端） | 298 | t03 |
| c04 | p16–p21 | §2.3 后半、§3、§4.1 反射忠实、§4.2 奇异标准模 | 221 | t04 |
| c05 | p22–p28 | §4.3 扩大正则函数环 R(X)、§4.4 标准模与标量扩张 | 308 | t05 译本被覆盖（现状版本经复核） |
| c06 | p29–p35 | §4.5 支撑、§5 等变 Schubert 演算 | 311 | t06 |
| c07 | p36–p41 | §6、§6.1 nabla 旗 | 260 | t07 |
| c08 | p42–p45 | §6.2 消没与分裂 | 200 | t08 |
| c09 | p45–p48 | §6.3 delta 旗、对偶 D | 232 | t09 复核 |
| c10 | p49–p53 | §7.1 Bott–Samelson 与定义、§7.2 同态、§7.3 开端 | 253 | t10 |
| c11 | p53–p58 | §7.3 局部结果、§7.4 一般同态公式与分类 | 242 | t11 |
| c12 | p58–p66 | §7.5 特征标与 Soergel 猜想、致谢、第一份文献 | 266 | t12 |
| c13 | p67–p71 | 勘误（Theorem 1.2 反例、quick fix、Brunda 综合修法、不可分解对象、评论）、第二份文献 | 276 | t13 |

> 关于 c05/c09：本工程在 14:30–14:47 间有第二条同工程流程并发写 `源码/chunks/`，部分块被其版本覆盖。裁决为「不抢写，谁通过终检留谁」；所有块最终都经 `tools_mathcheck.py`（数学多重集、环境序列、label/ref/cite 序列）与 `tools_check_chunk.py` 双检通过，c05/c09 另做了逐段人工复核。

## 五、验收对账（2026-12-05 15:24 终稿）

| 项 | 值 |
|---|---|
| 成品 | `成品/SY02-98_奇异Soergel双模.pdf` |
| 页数 | **82 页**（底本 71 页） |
| 字节 | **835,346** |
| sha256 前 16 位 | **`94f94777df1000bf`**（全 `94f94777df1000bf82365cbe8182a88655102bbcd1f0ac9a29fe6256f94945a7`） |
| error | **0** |
| Overfull \hbox | **0** |
| Overfull \vbox | **0** |
| Missing character | **0** |
| 未定义引用/文献 | **0 / 0** |
| 块数 | 13 |
| 汉字总数 | 22,029（13 块合计，去注释、只计 U+4E00–U+9FFF） |
| 译注 | 39 条 `\zhnote`（每块 3 条） |
| 术语 / 定义 / 命题 / 疑点 | 45 / 14 / 18 / 12（未解 0） |

**闸门原话**

- `python ../../04_playbook/tools/translate_kit.py gate .` →
  `✓ 通过：通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔`
- `python ../../04_playbook/tools/translate_kit.py check .` →
  `全部通过：黑名单 0、译注来源 0 缺失、引用闭合、无残留标记。`
  （附：13 个 chunk / 130,402 字符；原文 76 个定理/定义类标记、译文 71 个；译注 39 条、缺来源 0 条；术语 46 条、未出现 3 条）

## 六、关键决策与坑

- **13 块按页切**（非按源行 17 块）：契约、页码、资料卡「原文位置」都以 PDF 印刷页为准，按页切让每块译注可写实际页码。
- **两处 `\maketitle`**：勘误节第二个已删，避免重复标题页。
- **`\excise{}` 11 处**：宏不排版但内含旧版定理与记号表，按花括号配对整体剔除；`tools_mathcheck.py` 会单独比对 `\excise` 体内容是否逐字保留。
- **`\appendixtocname` 未定义**：amsart 下不能 `\renewcommand`，已从 CTEX 注入块删除。
- **Theorem 1.2 字面为假**：正文照译，译注指向勘误（c01 L107、c12 §7.5、c13 反例段）。
- **v3 单署**：arXiv v3 封面与 `\author` 只有 Williamson（Elias 被注释）；按 IMRN 2013 原论文署两位作者，版权页说明。
- **构建隔离**：由于同工程另一流程在 15:10–15:17 仍并发改 `源码/`，终稿改在 `工程文件/work/_build/` 的独立快照里编译三遍（避免 aux 互相踩踏造成假性未定义引用），再拷回 `成品/`；`_build/` 可随时删。
- **Overfull 清零**：终稿 6 处越界（c05 p24 的 R(X) 定义、c10 p51 的系数式、c13 p68/p69/p70 三条长链式）用「`\text{}` 内措辞收字 + `gathered` 断行 + `gather*` 内加断行」消除，数学符号一个未动；`tools_mathcheck.py` 的归一化只忽略 `\\`、`&` 与 `gathered/aligned` 包装，其余逐字比对（13/13 一致）。
- **并发写冲突**：见第四节说明；最终所有块均通过双检，无半英半中的成品。

## 七、遗留 / 后续

- 未 push，未改 `_meta/`、`RELEASE_REGISTER.csv`、`site/`、`datasets/`、`kb/`、`13_lecture_notes/`——台账由总控回填。
- `03_translations_meta/SY02-98/投稿信息.md` 已填最终数字；上传入口 `https://mathtranslations.org/upload/`。
- check 报告「术语 3 条未在译文中出现」（K20–K22，属扩展术语/勘误专用词），非缺陷，未删。
