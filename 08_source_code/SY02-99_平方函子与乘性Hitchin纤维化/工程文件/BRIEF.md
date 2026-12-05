# SY02-99 施工单

## 原文（合译两篇，同卷，页码连续）

| 项 | 上篇 | 下篇 |
| --- | --- | --- |
| 题名 | On the squares functor and the Gaitsgory–Rozenblyum conjecture | Multiplicative Hitchin fibrations and Langlands duality |
| 中文题名 | 论平方函子与 Gaitsgory–Rozenblyum 猜想 | 乘性 Hitchin 纤维化与 Langlands 对偶 |
| 作者 | Félix Loubaton, Jaco Ruit | Guillermo Gallego |
| 底本 | arXiv:2507.07807v2，21 页 | arXiv:2509.14364v1，51 页 |
| 主题分类 | math.CT / math.AG | math.AG / math.RT |
| 合卷页 | 1–21 | 22–72 |

- 原文 PDF：`source/paper1_squares.pdf`、`source/paper2_hitchin.pdf`；合卷 `source/volume.pdf`（72 页，pymupdf 合并）。
- LaTeX 源：`source/paper1_arxiv.tex`（1453 行）+ `paper1_arxiv.bbl`；`source/paper2_arxiv.tex`（2203 行）+ `paper2_commands.tex` + `paper2_arxiv.bbl`。均为 arXiv e-print 原件，优先于 PDF 重建。
- 底本与 e-print 只存本机，不入库（`.gitignore`）。

## 施工方式

1. **原生 LaTeX**：按行切块（`工程文件/tools/prep_chunks.py`），23 块（上篇 a01–a09，下篇 b01–b14），每块一个子代理整文件写回。
2. **数学零改动**：`$...$`、`$$...$$`、`\[...\]`、全部环境及其可选参数、`\label/\ref/\eqref/\cite/\acite`、tikzcd / dynkin 图内部逐字符照抄；只译散文、标题、`\text{}\emph{}\caption{}` 内的人话。
3. **宏冲突处理**：上篇的 `\C,\D,\E,\P,\Q,\S,\X,\Y,\Z` 在切块时机械改名为 `\sC…\sZ`（下篇同名宏为 mathbb），`\Vert→\Vrt`，上篇 `\cite→\acite`；preamble 同时保留两套定义。
4. **文献双轨**：上篇用 arXiv 自带的 `amsalpha` 式 `thebibliography`（`源码/chunks/refs_a.tex`），下篇用 biblatex + 现成 `源码/main.bbl`；二者在 xelatex 下共存。
5. **注入中文化**：`源码/preamble.tex` 用 ctex(Fandol) + xcolor + `\emergencystretch=8em` + `\tolerance=5000` + `\zhnote{}`，定理名、目录名、摘要名、参考文献名、日期与 `\proofname` 全部中文化并置于 `\AtBeginDocument{}`；`geometry` 按原文版心设为左右 2.7cm（amsart 默认 12.7cm 版心会导致 7 处 Overfull）。
6. **编译**：xelatex 三遍（PATH 加 MiKTeX 的 `miktex/bin/x64`），验收 0 error / 0 Overfull \hbox / 0 Overfull \vbox / 0 Missing character / 0 未定义引用。
7. **质检**：每块 `工程文件/tools/check_chunk.py`（环境配对、label/ref/cite 序列、数学片段多重集、汉字数、译注 2–3 条、半角标点、残留标记）；全卷 `translate_kit.py gate` 与 `check`。

## 分块表

| 块 | 原文行 | 页 | 内容 |
| --- | --- | --- | --- |
| a01 | 232–369 | 1–4 | 上篇 §1 引言（一）：$(\infty,2)$-范畴、Gray 张量积、平方函子、万有性质、剩余猜想 |
| a02 | 370–501 | 4–6 | 上篇 §1 引言（二）：GR 八条猜想现状、约定 |
| a03 | 502–668 | 6–8 | 上篇 §2.1 形状、§2.2 gaunt 的 Gray 张量积 |
| a04 | 669–848 | 8–11 | 上篇 §2.3 一般 $(\infty,2)$-范畴的 Gray 张量积 |
| a05 | 849–922 | 11–13 | 上篇 §2.4 双 $\infty$-范畴 |
| a06 | 923–1070 | 13–15 | 上篇 §3 有向 Čech 脉、伴随态射、万有性质的铺垫 |
| a07 | 1071–1173 | 15–17 | 上篇 §3.2 平方函子的万有性质 |
| a08 | 1174–1300 | 17–19 | 上篇 §4.1–4.2 经平方表的 Gray 张量积 |
| a09 | 1301–1435 | 19–21 | 上篇 §4.3–4.4 主定理证明收尾 |
| b01 | 68–212 | 22–25 | 下篇 §1 引言（一）：Hitchin、Langlands 对偶、扭乘性、仿射 Dynkin 对偶、主定理 |
| b02 | 213–330 | 25–31 | 下篇 §1 引言（二）：策略、全局阿贝尔化对偶、镜像对称、物理、结构 |
| b03 | 331–522 | 31–34 | 下篇 §2.1–2.2 Picard 栈、cameral 覆盖 |
| b04 | 523–684 | 34–37 | 下篇 §2.3–2.5 对偶群、cameral 曲线、阿贝尔 Hecke |
| b05 | 685–818 | 37–40 | 下篇 §2.6–2.8 广义 Hitchin、一般全局对偶、小结 |
| b06 | 819–1007 | 40–45 | 下篇 §3.1–3.3 非扭乘性 Hitchin 纤维化、Vinberg 半群、Steinberg 拟截面 |
| b07 | 1008–1173 | 45–48 | 下篇 §3.4–3.9 对称性、Galois 描述、群样轨迹、纤维、单边对偶、SL₂ 例 |
| b08 | 1174–1315 | 48–51 | 下篇 §4.1–4.3 折叠、扭共轭、幺半群 |
| b09 | 1316–1465 | 51–55 | 下篇 §4.4–4.7 扭 Steinberg、稳定化子、Galois、$A_{2\ell}^{(2)}$ |
| b10 | 1466–1645 | 55–59 | 下篇 §5 扭乘性 Hitchin 纤维化与扭-非扭对偶 |
| b11 | 1646–1789 | 59–62 | 下篇 §6 秩 3 双线性丛、$A_2^{(2)}$ 显式 |
| b12 | 1790–1911 | 62–65 | 下篇附录 A 乘性几何 Langlands 纲领 |
| b13 | 1912–2044 | 65–67 | 下篇附录 B 对偶定理的拓扑证明 |
| b14 | 2045–2199 | 67–72 | 下篇附录 C Prym 簇综述 |

## 完稿对账（2026-12-05 结项）

- [x] 23 块全部译毕，`源码/chunks/*.tex` 无残留英文散文
- [x] 每块 `check_chunk.py` 通过（数学片段多重集、label/ref/cite 序列一致）
- [x] `translate_kit.py gate` 通过
- [x] `translate_kit.py check` 全部通过
- [x] xelatex 三遍：0 error / 0 Overfull \hbox / 0 Overfull \vbox / 0 Missing character / 0 未定义引用
- [x] 成品 PDF 落 `成品/`，sha256 前 16 位记入 `03_translations_meta/SY02-99/投稿信息.md`
- [x] 资料卡五件套、BRIEF、HANDOFF、版权与署名、投稿信息齐备
