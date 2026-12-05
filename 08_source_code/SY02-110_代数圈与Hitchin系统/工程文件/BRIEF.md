# SY02-110 代数圈与 Hitchin 系统 —— 工程说明（BRIEF）

## 一、工程信息

- 工程编号：SY02-110
- 中文题名：代数圈与 Hitchin 系统
- 原文题名：Algebraic cycles and Hitchin systems（附法文题名 Cycles algébriques et systèmes de Hitchin）
- 作者：Davesh Maulik（MIT）、Junliang Shen（Yale）、Qizheng Yin（北京大学）
- 底本：arXiv:2407.05177v3，48 页；LaTeX 电子源 `Motive_Hitchin.tex`（2651 行）
- 学科：math.AG（代数几何）、math.NT
- 工程根：`08_source_code/SY02-110_代数圈与Hitchin系统/`

## 二、成品

- PDF：`成品/SY02-110_代数圈与Hitchin系统.pdf`
- 源码：`源码/main.tex`（`tools_build_main.py` 生成）+ `源码/chunks/ch01–ch10.tex` + `源码/refs.tex`
- 资料卡：`资料卡/00-速览.md`、`01-概念.tsv`、`02-命题.tsv`、`03-条款索引.md`、`04-术语文献勘误.md`

## 三、目录结构

```
08_source_code/SY02-110_代数圈与Hitchin系统/
├── source/main.pdf              # 底本（L4，不入库）
├── arxiv_src/                   # arXiv e-print 解包（Motive_Hitchin.tex + 00README.json）
├── 源码/
│   ├── main.tex                 # tools_build_main.py 生成（前导区 + 10 块 + refs）
│   ├── refs.tex                 # 参考文献（thebibliography，原样）
│   └── chunks/ch01–ch10.tex     # 10 块译文（按节切）
├── 工程文件/
│   ├── BRIEF.md / HANDOFF.md
│   ├── tools_build_main.py / tools_finalize.py
│   └── work/
│       ├── 通读笔记.md / 疑点清单.tsv / glossary.tsv / definitions.tsv / chunks.json
│       ├── contracts/ch01–ch10.md
│       ├── src_chunks/          # 源文切块（chNN_src.tex, front_src.tex, refs_src.tex）
│       └── pages/ fulltext.txt pages.json
├── 成品/SY02-110_代数圈与Hitchin系统.pdf
├── 资料卡/{00,01,02,03,04}
└── 版权与署名.md
```

## 四、流程与关键决定

1. **交接 → 底本**：复制本机 PDF 为 `source/main.pdf`；`curl -L https://arxiv.org/e-print/2407.05177v3` 成功取得真源，因此**不必依 PDF 重建源码**（与 SY02-96 不同）。
2. **通读**：写 `工程文件/work/通读笔记.md`（主旨/论证/体裁/阅读顺序四节），并先于 `源码/chunks/*.tex` 落盘（gate 检查 mtime）。
3. **切块**：不用 prep 默认的 8×6 页，改按**节自然边界**切 10 块（§0 / §1 / §2.1 / §2.2 / §2.3 / §2.4+§2.5 / §3 / §4.1+§4.2 / §4.3 / §5），使每块 Theorem 环境数与原文一一对应（`translate_kit.py check` 的环境数比值检查依赖这一点）。
4. **前导区中文化**：ctex(fandol)、xcolor、`\emergencystretch=6em`、`\tolerance=5000`、`\zhnote`、定理名中文、`\uppercasenonmath` 置空、`\contentsname/\abstractname/\refname`、`\@setdate`，全部放 `\AtBeginDocument`；法文摘要照录原文。
5. **逐块翻译**：一块一个子代理（并发 ≤8），每块自查环境配对、label/ref/cite 序列、行间公式条数、半角标点、残留标记；每块 2–3 处 `\zhnote{[来源：原文 §x p y]…}` 或 `\zhnote{[译者按：…]}`。
6. **质检回填**：`04_playbook/tools/translate_kit.py gate` 与 `check` 双通过；xelatex 三遍达 0 error / 0 Overfull \hbox / 0 Overfull \vbox / 0 Missing character / 0 未定义引用。

## 五、已知问题与注意

- 底本 §4.1（p37）的专化对应下标自相矛盾（`\Corr^*_{B_\eta}(X_\eta,Y_\eta)` 与右端 `\mathrm{CH}_*(X_0\times_{B_0}Y_0)` 不同），按铁律不改数学，已在 `资料卡/04-术语文献勘误.md` 记录。
- 底本 §4.2 两处英文语法笔误（`follow`/`take places`）同样只记录不改。
- 底本 `\lambda_0` 的精确取值与 `\varepsilon=\pm1` 的符号均未显式给出，译注说明来源，不臆补。
- 参考文献中 209 行 `\bibitem` 有 6 条被 `%` 注释（投稿版遗留），照原样保留；编译须 0 未定义引用。

## 六、版本

- 2026-12-05：建档、底本与真源入库、切块与契约、10 块翻译、成品编译、质检、资料卡五件套、交接与投稿信息。
