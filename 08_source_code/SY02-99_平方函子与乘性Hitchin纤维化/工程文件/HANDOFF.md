# SY02-99 交接单（HANDOFF）

## 一、成品

- `成品/SY02-99a_论平方函子与Gaitsgory-Rozenblyum猜想.pdf`（上篇单独上传）：**23 页**，518,575 字节，sha256 前 16 位 `be547297b3f3c048`。
- `成品/SY02-99b_乘性Hitchin纤维化与Langlands对偶.pdf`（下篇单独上传）：**56 页**，897,107 字节，sha256 前 16 位 `6f884cac2d51f7f1`。
- `成品/SY02-99_平方函子与乘性Hitchin纤维化.pdf`（合卷，供对页阅读与存档）：**81 页**，1,105,039 字节，sha256 前 16 位 `baa7e844fab3b8e1`。
- 合卷与两份单独成品均 xelatex 三遍，`0 error / 0 Overfull \hbox / 0 Overfull \vbox / 0 Missing character / 0 未定义引用`。
- 仅两条 LaTeX Warning，均属原文或字体：① `Label 'table:gray conjectures' multiply defined`（上篇原文两张表共用同一 label，原样保留）；② `Font shape TU/FandolSong-Regular(0)/m/sc undefined`（Fandol 无小型大写，自动回退正体，不影响字形缺失计数）。

## 二、源码与复现

```
源码/
  main.tex            合卷：卷首 + 目录 + 上篇 + 下篇 + \printbibliography
  main_a.tex          上篇单独成品（不含卷首/篇页）
  main_b.tex          下篇单独成品（不含卷首/篇页）
  main_b.bbl          main_b 构建用（biblatex 按 jobname 找 .bbl）
  preamble.tex        合卷导言区（两篇宏合并 + 中文化注入），305 行
  chunks/a00,a01–a09  上篇卷首与正文
  chunks/refs_a.tex   上篇 23 条 amsalpha 风格文献
  chunks/b00,b01–b14  下篇卷首与正文（b12 含 \appendix）
  main.bbl            下篇 biblatex 数据（= paper2_arxiv.bbl）
  dynkin-diagrams.sty 表 1–4 的 Dynkin 图所需
```

复现：

```bash
cd 源码
export PATH="/c/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64:$PATH"
xelatex -interaction=nonstopmode main.tex   # 三遍
```

如需从底本重建块：`python 工程文件/tools/prep_chunks.py`，再由 `gen_preamble.py` 生成导言区、`map_pages.py` 更新页码映射、`gen_contracts.py` 生成契约、`check_chunk.py --all` 逐块质检。

## 三、关键决定（与理由）

1. **用 arXiv 原生 LaTeX 源**，不用 PDF 重建：两篇 e-print 都拿到了，行号、宏、文献一次到位。
2. **合卷用 `\part` + 重置计数器**：上篇 1–21 页、下篇 22–72 页，两篇都按节编号；上篇定理 A、B 保留字母编号（原文如此）。
3. **宏冲突改名**：上篇 `\C,\D,\E,\P,\Q,\S,\X,\Y,\Z` → `\sC…\sZ`，`\Vert`→`\Vrt`，上篇 `\cite`→`\acite`（下篇 `\C=\mathbb C` 等保留原义）。数学内容逐字符未动。
4. **文献双轨**：上篇 thebibliography（`refs_a.tex`）+ 下篇 biblatex（读现成 `main.bbl`），`\defbibheading` 改成 `\section*{#1}` 以避免 `\@mkboth` 在 `\printbibliography` 触发的竖直模式错误。
5. **`\co`**：原文 `\textup{\textrm{2-op}}` 在 `^` 后单 token 位置会让 XeLaTeX 报 `\textfont` 未定义，改为等价的 `\ensuremath{\mathrm{2\text{-}op}}`，渲染不变。
6. **版心**：amsart 默认 12.7cm 导致 7 处 Overfull；按原文版心改为左右 2.7cm（`geometry`），全部消失，未拆任何公式。
7. **`\usepackage[no-math]{fontspec}`**：amsart + fontspec 在 9pt 字号会崩 `\textfont`，no-math 解决且不影响 ctex。
8. **下篇卷首手写标题块**：amsart 的 `\maketitle` 只能用一次（用完即 `\@cleartopmattertags` 清除 `\title/\author`），故下篇用 center 环境排版标题、作者、日期，再用 `\markboth` 接上页眉；摘要仍用 amsart 的 `abstract` 环境（仅一条“Abstract should precede \maketitle”类警告，版式正常）。
9. **图环境**：tikzcd / dynkin 图逐字符照抄，唯一一次子代理给 tikzcd 加了 `[column sep=small,row sep=small]`，已被 lead 还原为原文。

## 四、质检记录

- 逐块 `工程文件/tools/check_chunk.py --all`：23 块全部 ✓（环境配对、label/ref/cite 序列、数学片段多重集、汉字数、译注 2–3 条、半角标点、残留标记）。
- `translate_kit.py gate`：`✓ 通过：通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔`。
- `translate_kit.py check`：`全部通过：黑名单 0、译注来源 0 缺失、引用闭合、无残留标记。`
- 译注 68 条；术语 71 条；定义 20 条；疑点 13 条（全部「已解」）；概念卡 16 条；命题卡 12 条。
- 正文 23 块合计 36,863 汉字（含卷首 37,033）。

## 五、遗留与注意

1. **上篇两张表共用 label `table:gray conjectures`**（原文缺陷）：任何 `\ref` 都指向第一张表；译文照录，`04-术语文献勘误.md` 已记。若要修，需同时改 a02 的 label 与其引用。
2. **上篇日期以脚注形式出现在首页底部**（amsart 的 `\@adminfootnotes` 行为），未另做版式；如要放作者下方，需重写 `\@setabstract`/标题块。
3. **下篇摘要**在标题块之后由 `abstract` 环境排印，LaTeX 会警告“Abstract should precede \maketitle”，内容与版式正常。
4. **Fandol 无小型大写**：`sc` 形状回退正体；全文没有真正需要小型大写的语义。
5. **`mathalfa` / `mathdots` / `kpfonts` 本机缺失**：下篇 Euler 花体改用 `eucal[mathscr]`，字形与原 PDF 略有差别；上篇 `\mathscr` 同款。数学内容不变。
6. 上篇 `\OOmega`、`\doublestroke`、`\flnote` 等宏正文零使用，未并入导言区。
7. 工程量：底本 72 页（上篇 21 + 下篇 51），译文 23 块、36,863 汉字、68 条译注。

## 六、产物清单

| 路径 | 内容 |
| --- | --- |
| `成品/SY02-99_平方函子与乘性Hitchin纤维化.pdf` | 81 页成品 |
| `源码/` | main.tex、preamble.tex、chunks/（26 个 tex）、main.bbl、dynkin-diagrams.sty |
| `工程文件/BRIEF.md` | 施工单（含分块表、对账） |
| `工程文件/HANDOFF.md` | 本文件 |
| `工程文件/work/通读笔记.md` | 两篇主旨/论证/体裁/阅读顺序 |
| `工程文件/work/疑点清单.tsv` | 13 条，全「已解」 |
| `工程文件/work/glossary.tsv` | 71 条术语 |
| `工程文件/work/definitions.tsv` | 20 条定义 |
| `工程文件/work/chunks.json` | 23 块的行范围、页码、token |
| `工程文件/work/contracts/*.md` | 23 张块契约（状态：已审） |
| `工程文件/tools/` | prep_chunks / gen_preamble / map_pages / gen_contracts / check_chunk |
| `资料卡/00-速览.md` … `04-术语文献勘误.md` | 五件套 |
| `版权与署名.md` | 版权声明 |
| `03_translations_meta/SY02-99/投稿信息.md` | 台账与上传信息 |
