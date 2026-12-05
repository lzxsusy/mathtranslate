# BRIEF — SY02-111《复现与反常层》

## 一、原文

| 项 | 内容 |
| --- | --- |
| 题名 | Resurgence and perverse sheaves |
| 中译名 | 复现与反常层 |
| 作者 | Mikhail Kapranov（Kavli IPMU）、Yan Soibelman（Kansas State University） |
| arXiv | 2512.22718v1（2025-12-30），44 页 |
| 底本 | 原生 LaTeX（`source/src.tar.gz` 解出 `source/tex/Maxim-60-2.tex`，146 KB，无 `\input` 依赖）；PDF `source/main.pdf` 44 页 |
| 献词 | 献给 Maxim Kontsevich，贺其六十寿辰 |
| 题词 | 波德莱尔《巴黎的梦》（*Rêve parisien*）四行 |
| 结构 | §0 引言 + §1 反常层及其 Fourier 变换（回顾）+ §2 反常层的外星导数：初等理论（主体）+ §3 复现理论：卷积代数（纲领）+ 参考文献 29 条 |

## 二、施工方式

1. **流程**：交接 → 底本 → 通读 → 术语 → 分块译 → 质检 → 回填（playbook 30 / 17 / 02）。G0 闸门（通读笔记 / 疑点清单未解=0 / 术语与定义 / 7 张契约已审）已通过。
2. **分块**：按源文件行号切成 7 块（每块 4–6 页），一块一个子代理，并发上限 8。块边界已知会切断句子/证明，译文按「续写」处理，不补标题、不补导语。
3. **数学零改动**：`$…$`、`$$…$$`、`\[…\]`、`equation/gathered/align/xymatrix/tikzpicture` 环境、`\label/\ref/\eqref/\cite`、`\begin{}`/`\end{}`、宏（`\ol`、`\bPhi`、`\Fc`、`\Mc`、`\St`、`\Perv`、`\CC`、`\lra`）一律原样。只允许改**散文**：标题、`\paragraph{}`、定理正文、证明、脚注、`\text{}/\mbox{}/\emph{}` 里的人话、图注里的人话。
4. **`\iffalse … \fi`**（源 L1205–1225、L3438–3445、L3803–3809）是作者注释掉的废弃段落，PDF 无此内容：**原样保留、不翻译**。
5. **每块自查**：`python 工程文件/tools_verify_chunk.py source/chunks_src/chNN.tex 源码/chunks/chNN.tex` 必须输出「通过」（数学片段多重集、环境/`\label`/`\ref`/`\cite` 序列、行数、译注、标点、残留全部核对）。
6. **译注**：每块 2–3 条 `\zhnote{[来源：原文 §x p y]…}` 或 `\zhnote{[译者按：…]}`，只放在正文段落里（不进公式、不进表格、不进 `\begin{itemize}` 的数学项）。首块出现处可说明「resurgence 译作复现」的约定。
7. **拼装与编译**：`源码/main.tex`（中文前置页）+ `\input{chunks/ch01..ch07}` + `\input{refs}`；xelatex 三遍，验收 0 error / 0 Overfull `\hbox` / 0 Overfull `\vbox` / 0 Missing character / 0 未定义引用。

## 三、分块表

| 块 | 源行 | 页 | 小节 | 主要内容 | 状态 |
| --- | --- | --- | --- | --- | --- |
| ch01 | L575–846 | 2–6 | §0、§1.1 | 引言（三章纲领）、Borel 求和与 Borel 平面 | 待译 |
| ch02 | L847–1426 | 7–12 | §1.2、§1.3 | 曲线反常层、消失圈/运输映射、Picard-Lefschetz（命题 1.2.8）、GMV（1.3.2/1.3.3）、$\Perv^0$ 提升（1.3.5） | 待译 |
| ch03 | L1427–1830 | 13–18 | §1.3 尾、§1.4、§1.5、§2、§2.1 | $\mathrm{FT}$ 与 Stokes 滤过（1.4.2/1.4.4）、Lefschetz 反常层（1.5.2）、加法卷积（2.1.1/2.1.2/2.1.4） | 待译 |
| ch04 | L1831–2327 | 19–24 | §2.1 尾、§2.2 | Φ 单子（2.1.6）、直线运输（2.2.4）、带回避运输（2.2.6）、外星运输（2.2.7/2.2.8）、引理 2.2.12 | 待译 |
| ch05 | L2328–2915 | 25–30 | §2.2 尾、§2.3 A–D | $\Xi_\Delta$ 等价（2.2.13）、矩阵元定理（2.3.2/2.3.3）、平行四边形（Fig.8）、Stokes 算子（2.3.8） | 待译 |
| ch06 | L2916–3397 | 31–36 | §2.3 E–H、§3、§3.1 A–B | $\St$ 张量性（2.3.9）、$\Delta_\omega$ 与 Leibniz（2.3.10）、$S_\zeta=\St_\zeta$（2.3.11）、重述 2.3.13；复现反常层纲领 | 待译 |
| ch07 | L3398–3837 | 37–42 | §3.1 C–D、§3.2–§3.4 | pro-ana-étale（3.1.1/3.1.2）、COHA（3.2 与注 3.2.1）、墙穿越（3.3）、Chern-Simons（3.4） | 待译 |

参考文献 `refs.tex`（L3838–3973）**不译**，只做编译接入（`thebibliography` 原样）。

## 四、完稿对账（收尾时填）

- [ ] 成品 `成品/SY02-111_复现与反常层.pdf`（44 页左右，≥ 42 页）
- [ ] `源码/`（main.tex + preamble.tex + chunks/ch01..ch07 + refs.tex）
- [ ] `工程文件/work/`（通读笔记.md、疑点清单.tsv、glossary.tsv、definitions.tsv、chunks.json、contracts/ch01..ch07.md）
- [ ] `工程文件/BRIEF.md`、`HANDOFF.md`
- [ ] `资料卡/` 五件套（00-速览、01-概念 ≥10、02-命题 ≥8、03-条款索引、04-术语文献勘误）
- [ ] `版权与署名.md`
- [ ] `03_translations_meta/SY02-111/投稿信息.md`
- [ ] `translate_kit.py gate` 通过、`check` 全部通过
- [ ] 全稿 grep 「重生」= 0

## 五、已知坑

1. **环境名是作者自定义**（`prop/thm/lem/cor/rem/rems/defi/definition/ex/exas/refo`），中文名在 `preamble.tex` 的 `\newtheorem` 处给出；chunk 内**不改**环境名，否则编号与 `\label` 对不上。
2. **宏不得重命名**：`\ol\Perv`、`\bPhi_a`、`\Fc`、`\Mc`、`\St_\zeta`、`\CC`、`\lra`、`\xymatrix` 前导都在 preamble/源里定义；改名即编译失败。
3. **跨块断句**：ch02/ch03 边界切在命题 1.3.5 的证明中间，ch06 起于「$\St_\zeta$ 可逆」的句子中间；这些块开头不要补「（续）」等字样，直接接着译。
4. **公式排版**：`xymatrix`/`gathered` 很宽，译后可能出现 Overfull；只准调 `\emergencystretch`、`@C-18pt@R-6pt`，不准改数学。
5. **原文笔误**（aribtrary、smoorth、identications、cyclies、compelx、expecially、shead、multiplies、apprioriate、set-theoreical、his、obtaining、intermetiate）按正字译出，记账在 `资料卡/04-术语文献勘误.md`。
6. **术语铁律**：resurgence = **复现**，严禁「重生」；全稿（标题、摘要、正文、术语表、资料卡、投稿信息）统一。
