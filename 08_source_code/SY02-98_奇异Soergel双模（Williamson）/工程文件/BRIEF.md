# SY02-98《奇异 Soergel 双模》工程 BRIEF

## 一、原文表

| 项 | 内容 |
| --- | --- |
| 题名 | Singular Soergel bimodules（奇异 Soergel 双模） |
| 作者 | Ben Elias, Geordie Williamson |
| 出处 | *Int. Math. Res. Not. IMRN* 2013, no. 20, 4555–4632 |
| arXiv | 1010.1283v3（2024-01-02 修订，v3 含文末 Erratum） |
| 底本 | `source/main.pdf`（71 页，623350 字节） |
| 源文件 | arXiv e-print（`source/src.tar.gz`，实为 gzip 单文件）解出 `source/tex/ssbim.tex`，3698 行 / 198693 字节，UTF-8 |
| 文档类 | `\documentclass[12pt]{amsart}`，`\input xy` + `\xyoption{all}`（无 TiKZ） |
| 结构 | 正文 7 节（§1 引言、§2 Coxeter 群与 Schur 代数胚、§3 双模与同态、§4 不变量/图/标准模、§5 等变 Schubert 演算、§6 旗/特征标/平移、§7 奇异 Soergel 双模及其分类）+ 勘误 1 节 + 两份 thebibliography |
| 定理环境 | theorem 11、proposition 15、lemma 27、corollary 6、definition 6、remark 7、conjecture 1、proof 44、introtheorem 5、introconjecture 1、deprop 2 |
| 公式环境 | equation* 197、equation 37、align* 45、align 5、gather* 5、eqnarray* 8、displaymath 27、array 11 |
| 参考文献 | 第一份 `\begin{thebibliography}{00}`（源 3283–3418，随 c12）；第二份 `\begin{thebibliography}{BBE23}`（源 3678–3690，随 c13） |

## 二、施工方式

1. **底本**：`curl -L -o src.tar.gz https://arxiv.org/e-print/1010.1283` 成功；`gzip -dc` 解出完整 LaTeX 源（非 tar）。原文件直接 xelatex 可编译（70 页、0 error），故**不重建源码**，只做切块与中文化。
2. **切块**：`tools_make_chunks.py` 按 `\excise{...}` 花括号配对整体删除（`\excise` 宏定义为空、不排版，共 11 处），再按页/节边界切成 13 块，写入 `源码/源文/c01..c13.tex`；第一份参考文献随 c12，勘误与第二份文献合为 c13。切块后 `cat 源文/c01..c13 | diff` 与 `sed -n '219,3698p' source/tex/ssbim.tex` 仅差被删的 excise 块。
3. **翻译**：一块一个子代理（同时最多 8 个）；每块必须读 `contracts/cNN.md` + `glossary.tsv` + `通读笔记.md` 第五节；译完跑 `python tools_mathcheck.py cNN` 必须 0 差异（显示公式/行内公式多重集、环境序列、label/ref/cite 序列、excise 块一致）。
4. **合稿**：`源码/main.tex` = 原前导区（保留全部宏与 `\newtheorem` 计数器）+ ctex 注入块 + 中文标题/摘要 + `\tableofcontents` + `\input{chunks/c01..c13}`。注入内容一律放 `\AtBeginDocument{}`（ctex 在 `\begin{document}` 会重置 `\contentsname` 等）。
5. **编译**：xelatex 三遍（`PATH` 含 MiKTeX），`tools_finalize.py` 统计 error/Overfull hbox/Overfull vbox/Missing character/未定义引用并复制到 `成品/`。
6. **验收**：0 error / 0 Overfull \hbox / 0 Overfull \vbox / 0 Missing character / 0 未定义引用；`translate_kit.py gate` 与 `check` 全过。

## 三、分块表

| 块 | 原文页 | 内容 | 源文行数 | 契约 |
| --- | --- | --- | --- | --- |
| c01 | p1–p3 | §1 引言前半 + §1.1 应用（开头）：奇异 Soergel 双模的定义与支撑、Schur 代数胚、主定理 1/1.2/1.4、Soergel 猜想、HOMFLYPT 等应用 | 202 | contracts/c01.md |
| c02 | p4–p8 | §1.1 应用（后半）+ §1.2 分类概览 + §1.3 全文结构 + §2.1 Coxeter 群（双陪集、Bruhat 序、Kilmoyer/Howlett、Poincaré 多项式） | 249 | contracts/c02.md |
| c03 | p9–p16 | §2.2 Hecke 代数（标准基/KL 基、对合、乘法公式）+ §2.3 Schur 代数胚（前半：标准基） | 298 | contracts/c03.md |
| c04 | p17–p21 | §2.3 Schur 代数胚（`*`-乘法、生成元定理）+ §3 双模与同态 + §4.1 反射忠实表示 + §4.2 奇异标准模 | 221 | contracts/c04.md |
| c05 | p22–p28 | §4.3 扩大正则函数 R(X) + §4.4 标准模与标量扩张（Theorem 4.4.1） | 308 | contracts/c05.md |
| c06 | p29–p35 | §4.5 支撑（支撑引理、标准模支撑）+ §5 等变 Schubert 演算（φ_x、R(p) 滤过） | 311 | contracts/c06.md |
| c07 | p36–p41 | §6.1 nabla 旗范畴、Soergel「hin-und-her」引理、平移函子与平移定理 | 260 | contracts/c07.md |
| c08 | p42–p45 | §6.2 消没与分裂（Ext 消没、标准模分裂、Proposition 6.2.6） | 200 | contracts/c08.md |
| c09 | p45–p48 | §6.3 delta 旗、delta 版 hin-und-her、对偶 D 的等价性（Prop 6.3.6） | 232 | contracts/c09.md |
| c10 | p49–p53 | §7.1 Bott–Samelson 与奇异 Soergel 双模定义 + §7.2 同态（Theorem 7.6）+ §7.3 局部结果（开端） | 253 | contracts/c10.md |
| c11 | p53–p58 | §7.3 局部结果（`R_loc`、special stalk、Theorem 7.9）+ §7.4 一般同态公式（Theorem 7.10）与分类 | 242 | contracts/c11.md |
| c12 | p58–p66 | §7.5 特征标与 Soergel 猜想（Theorem 7.12/7.13）+ 致谢 + 第一份参考文献（37 条） | 266 | contracts/c12.md |
| c13 | p67–p71 | 勘误：Theorem 1.2 的反例、quick fix、Brundan 综合修法、不可分解对象、评论与致谢、第二份文献（2 条） | 276 | contracts/c13.md |

（分块依据 `工程文件/work/chunks.json` 的 `from/to` 页码；页数以底本 PDF 印刷页为准。）

## 四、完稿对账（2026-12-05 15:11）

| 项 | 值 |
|---|---|
| 成品 | `成品/SY02-98_奇异Soergel双模.pdf`，82 页，835,346 字节 |
| sha256 前 16 位 | `94f94777df1000bf` |
| xelatex 三遍 | 0 error / 0 Overfull \hbox / 0 Overfull \vbox / 0 Missing character / 0 未定义引用 |
| 块数与汉字 | 13 块 / 22,029 汉字（另 39 条 `\zhnote`） |
| 术语 / 定义 / 命题 / 疑点 | 45 / 14 / 18 / 12（未解 0） |
| gate | `✓ 通过：通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔` |
| check | `全部通过：黑名单 0、译注来源 0 缺失、引用闭合、无残留标记。` |

细节与并发现场说明见 `工程文件/HANDOFF.md` 第三、五、六节。

## 五、已知坑

1. **页码不以 xelatex 重排为准**：把底本用 xelatex 重编译后分页与 arXiv PDF 差 1 页以上；一切页码引用（译注、契约、资料卡）以 `source/main.pdf` 的印刷页为准。
2. **`\excise{...}` 共 11 处**（源 263/275/519/839/930/1362/1696/2309/2679/2695/3253），宏不排版但内容含旧版定理与记号表；切块时按花括号配对整体删除，不可只删一行。
3. **勘误节第二个 `\maketitle`**（源 3424）会重复排标题页，已删；勘误作为第 8 节接排。
4. **定理编号**：`\newtheorem{theorem}[subsubsection]` 与 subsubsection 共享计数器，编号形如 `2.1.1`；`introtheorem` 独立编号 1、2、4。中文化只改显示名，不动计数器。
5. **v3 封面单署 Williamson**：arXiv v3 标题页与源文件 `\author` 只有 Geordie Williamson（Elias 被注释掉）；按 IMRN 2013 原论文署名两位作者，并在版权页说明。
6. **Theorem 1.2 按字面为假**：勘误给出 `ch(R^I)=v^{-ℓ(w_I)}·^IH^I≠^IH^I`；正文照译并加译注指向勘误，不合并改写。
7. **ctex 重置**：`\contentsname`、`\abstractname`、`\refname`、`\@setdate`、`\uppercasenonmath` 的改动必须写在 `\AtBeginDocument{}`，写在前导区无效。
8. **中文断行**：`\emergencystretch` 之外，长公式用 `gathered` 断行、`\xymatrix@C-18pt@R-6pt` 收字节距，**不得改数学内容**。
9. **两份参考文献**：条目是文献数据不译；`\bibitem[BBE23]` 的可选标签要保留，否则引用闭合检查会挂。
10. **`\S` 引用**：勘误用 `\S 3`、`\S 7.5` 这种手写节引用，保留字符，不改写成 `\ref`。
