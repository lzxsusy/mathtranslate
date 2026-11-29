# BRIEF —— SY02-61《边界条件的 S-对偶与几何 Langlands 纲领》

> 底本：Davide Gaiotto, *S-duality of boundary conditions and the Geometric Langlands program*, arXiv:1609.09030v2 [hep-th], 8 Nov 2016；Prepared for submission to JHEP；57 页 PDF，正文原书页 1–54，参考文献 p52–54。
> 本工程按「几何 Langlands 讲座每日翻译计划」的施工标准建立；工程文件与译稿同步维护。

## 1. 原文表

| 项 | 内容 |
|---|---|
| 编号 | SY02-61 |
| 中文题名 | 边界条件的 S-对偶与几何 Langlands 纲领 |
| 英文题名 | S-duality of boundary conditions and the Geometric Langlands program |
| 作者 | Davide Gaiotto（Perimeter Institute for Theoretical Physics） |
| 体裁 | hep-th 研究论文（JHEP submission），不是教材/综述 |
| 底本 | arXiv:1609.09030v2 [hep-th]，2016-11-08 |
| 页数 | 57 页 PDF；正文原书页 1–54；参考文献 p52–54 |
| 字符 | 约 123,654 字符（`fulltext.txt`，含参考文献与页眉） |
| 结构 | §1 引言与结论；§2 Neumann 型边界条件与物质界面；§3 U(1) 粒子–涡旋对偶；§4 双基本/基本界面；§5 一般 NS5/D5 界面；§6 正交辛例子；§7 tri-fundamental SU(2)^3 界面；§8 规范群约化；§9 D-模；§10 局部系统模空间上的层；附录 A 拉格朗日子流形与生成函数；B N=4 SQM 的超对称 Berry 联络；C BBB 膜范畴；D 规范群约化；参考文献 |
| 公式 | 按节编号；正文含大量 exchange/边界条件公式，文本层上下标丢失严重 |
| 图 | 若干示意图/交换图，文本层只剩箭头与字母；需回原页图像核对后重画或改排 |
| 参考文献 | 25 条（[1]–[25]），保留英文原貌 |

## 2. 原文性质

这是四维 \(\mathcal N=4\) 超对称规范理论研究论文，不是数学教材。它的核心不是“证明”几何 Langlands，而是给出一套物理构造：把四维的半 BPS 边界条件经扭化紧化后，得到二维的膜/层；再借助 S-对偶与镜像对称，说明这些对象为什么应当成对出现。原文大量使用“we expect”“should”“can be thought of”这类物理语气；译文必须保留“物理期望 / 数学陈述”的界限，不得把物理构造写成已证明的定理。

原文的论证方式是“例子驱动”：先给一般框架（§1–§2），再用 U(1)、D5/NS5、正交辛、tri-fundamental、规范群约化等例子逐类验证，最后用 D-模与层把物理图像翻译成数学对象（§9–§10）。因此译文不能只抓定义；每个例子的“边界条件—界面—膜—层”对应关系都要译清。

## 3. 一句话主旨

四维 \(\mathcal N=4\) 规范理论的半 BPS 边界条件在 S-对偶下成对；扭化紧化到 Riemann 面 \(C\) 后，BAA 型边界条件给出 Hitchin 模空间中的复拉格朗日子流形，BBB 型给出超全纯丛/层；S-对偶于是表现为镜像对称，一对 S-对偶边界条件给出几何 Langlands 的一对对偶对象。

## 4. 五步逻辑链

1. **四维出发**：\(\mathcal N=4\) 规范理论有 S-对偶 \(G\leftrightarrow {}^L G\)，把 Wilson 线与 't Hooft 线互换；半 BPS 边界条件保持一半超对称。
2. **扭化紧化**：把理论放在 \(C\times \Sigma\) 上并取 topological twist；BAA 扭化保留 Higgs 丛的复结构，BBB 扭化保留平坦丛/局部系统的复结构。
3. **BAA 侧**：边界条件在 Hitchin 模空间 \(M_H(C,G)\) 中给出复拉格朗日子流形 \(L(C,G,B)\)；line defect 的作用对应 Hecke 修正。
4. **BBB 侧**：同一对象在 \(M_H(C,{}^L G)\) 上给出超全纯丛/层 \(V(C,G,B)\)；S-对偶把 BAA 膜送到 BBB 膜，把复拉格朗日子流形送到层。
5. **几何 Langlands**：BAA 膜量子化后是 \(\mathrm{Bun}_G\) 上的 D-模，BBB 膜是 \(\mathrm{Loc}_{{}^L G}\) 上的层；于是 S-对偶的一对对偶边界条件给出几何 Langlands 的一对对偶对象。

## 5. 分块表

分块由 `translate_kit.py prep --pages-per-chunk 8 --offset 2` 生成；每块 8 页，共 7 块（ch08 为空）。

| 块 | 原文页 | 内容 | 关键节 | 预估输入 |
|---|---|---|---|---|
| ch01 | p1–8 | 封面/目录、§1 引言与结论、§1.1 扭化紧化、§2 开头 | §1, §1.1, §2 | ~5,000 tok |
| ch02 | p9–16 | §2 边界超多重态/界面、§2.3 边界规范理论、§2.4 光滑 sigma 模型、§3 开头 | §2.2–§3 | ~5,000 tok |
| ch03 | p17–24 | §3 U(1) 例子、§4 双基本/基本界面、§5 开头 | §3–§5.1 | ~5,000 tok |
| ch04 | p25–32 | §5 一般 NS5/D5、§6 正交辛、§7 tri-fundamental、§8 开头 | §5–§8 | ~5,000 tok |
| ch05 | p33–40 | §8 规范群约化、§9 D-模、§10 层、附录 A、附录 B 开头 | §8–§B.1 | ~5,000 tok |
| ch06 | p41–48 | 附录 B 的 SQM/Berry 联络/Dirac 算子/ADHM | §B.1–§B.3 | ~5,000 tok |
| ch07 | p49–56 | 附录 C BBB 膜范畴、附录 D 规范群约化、参考文献 | §C–§D | ~4,500 tok |

## 6. 施工六步（每块）

1. **读契约**：`work/contracts/chNN.md` 已审才动笔；契约写死本块的断言、定义、记号、公式清单。
2. **整块读原文**：读 `work/pages/pNNN.txt` 或 `fulltext.txt` 对应段，先抓论证骨架，不逐句查词典。
3. **定术语**：把本块首次出现的术语补进 `work/glossary.tsv`；与 `01_corpus_zh/数语规范/TERMS.tsv`、SY02-37 GLOSSARY 对表。
4. **写 chunk**：只写 `源码/chunks/chNN.tex` 正文；不改 `main.tex`/`preamble.tex`；公式用 `\tag{}` 保留原文编号；图用 TikZ 重画或按上下文改排。
5. **handoff / report**：在 `work/handoff/chNN.md` 写交接口，在 `work/reports/chNN.md` 写本块实际做了什么、卡在哪里、译注几条、公式核对结果。
6. **回填契约**：把实际译注条数、公式编号核对结果写回 `contracts/chNN.md` 的“状态”与“备注”。

## 7. 质量标准

- 一句一逻辑重心，长句拆到 60–70 汉字以内；全角标点；英文术语与汉字之间留半角空格。
- 术语以 `work/glossary.tsv` 为准；首次出现可括注英文，之后不再注。
- 译注只写在“不解释便会误解”的地方：原文排印错误、记号歧义、物理术语的数学含义、原文跳过的关键推理。每千字不超过 3 条；每条必须有 `[来源：…]`，无外部依据时写 `[译者按（无外部依据）：…]`。
- 公式编号照原文；原文没有的编号不要新增。定理类词（Theorem/Lemma/Proposition）按原文照译，不擅自升格为“定理”。
- 参考文献保留英文原貌，不译标题；只把 “References” 译为“参考文献”。
- 不补写、不改写、不合并段落。原文的笔误（如 “Sheafs”“De Rahm”“so SQM”）按正常拼写排，必要时在 `reports/chNN.md` 登记，不加译注。
- 物理语气要保留：`we expect` → “我们期望”，`should` → “应当”，`can be thought of as` → “可以看作”；不要改成“可以证明”。

## 8. 已知坑

1. **PDF 连字/重音丢失**：`diﬀerent`、`ﬁeld`、`ﬂat`、`K¨ahler`、`Ngˆo` 等是文本层假象；按正确拼写排。
2. **上下标丢失**：`N = 4` 常是 \(\mathcal N=4\)；`∨G`/`LG` 是 \({}^{L}G\)；`SU(2)3` 是 \(SU(2)^3\)；`S1` 是 \(S^1\)；`T3` 是 \(T^3\)；`H0` 是 \(H^0\)；`K⊗d` 是 \(K_X^{\otimes d}\)；`Pn−1` 是 \(\mathbb P^{n-1}\)。凡遇紧邻字母的数字，先怀疑上/下标。
3. **BAA/BBB 的定义方向**：BAA = 保留 Higgs 丛的复结构（A-模型侧）；BBB = 保留局部系统的复结构（B-模型侧）。不要把 BAA/BBB 与 A/B 模型简单等同；原文 §1.1.2–1.1.3 是定义处。
4. **S-对偶的方向**：原文说 S-对偶把 \(G\) 的边界条件送到 \({}^{L}G\) 的边界条件；BAA 与 BBB 在 S-对偶下互换。写反了整篇的物理结论就反了。
5. **“Geometric Langlands”大小写**：原文标题用大写 G/L；正文常写 “Geometric Langlands duality/program”。译文统一“几何 Langlands 纲领/对应”，不写“几何朗兰兹”。
6. **膜与层的对应**：BAA 膜量子化为 \(\mathrm{Bun}_G\) 上的 D-模；BBB 膜是 \(\mathrm{Loc}_{{}^L G}\) 上的层。不要写成“BAA 膜是层、BBB 膜是 D-模”。
7. **Nahm 极点**：附录 D 的 Nahm pole 边界条件涉及 \(\mathfrak{sl}_2\) 嵌入、Slodowy slice、\(t_0(K^{1/2})\)；这些是原文的专门构造，不要按常识改写。
8. **Dirac–Higgs 丛**：附录 B 的 Dirac 算子、ADHM、hyperholomorphic Berry connection 是技术核心；公式多，文本层错位严重，必须回图核对。
9. **文献引用**：[1] Kapustin–Witten, hep-th/0604151；[2] Witten 2015；[4][5] Gaiotto–Witten 2008；[24] Witten 2016 报告；[25] Witten 2009。不要替作者补 arXiv 号或改年份。
10. **人名**：Gaiotto、Witten、Kapustin、Hitchin、Nahm、Chan–Paton、Del Zotto、Bhardwaj 等用通行译名；首次出现可括注英文。

## 9. 状态

- 2026-11-29：建立工程；`prep` 完成 7 块；BRIEF/STYLE_GUIDE/main.tex/preamble.tex 已落盘；ch01 样板已译并编译通过（8 页，0 error、0 missing character，仅 1 处 underfull）；`reader` 已完成通读笔记、疑点清单、glossary 与 7 份契约；ch02–ch07 由 4 个翻译子智能体完成。
- 2026-11-29 15:32：全篇 47 页编译通过，0 error、0 Missing character、0 multiply defined；TOC 附录编号已修（A/A.1、B/B.1/B.3.1 等）；中文空白问题已由 `fontset=windows` 修复。
- 2026-11-29：资料卡 `datasets/gaiotto16/` 完成 30 张 concept 卡；`card_spec_check --strict` 为 30/0/0；`index.jsonl`、`verification.jsonl`、`md/` 已生成；五件套 00–05 已落盘。
- 2026-11-29：v1.0 完成，待上传；上传前只 stage 本工程、`datasets/gaiotto16/`、`03_translations_meta/SY02-61/` 与 `RELEASE_REGISTER.csv`。
