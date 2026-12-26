# SY02-141 STYLE_GUIDE（Lead，2026-12-26）

一页纸。完整规则以 `work/翻译手册.md`、`work/术语冻结.md` 为准。

## 文体
- 中文数学工作者写给同行看的中文：条件在前、结论在后；长法文句化开；不用翻译腔「人们有」「我们有一个 … 的事实」。
- 人名、专名不音译；首次出现的核心术语可括注法文（如「巡游算子（opérateur d'excursion）」），同一块内不反复括注。
- 中文用全角标点；数学模式内照源文；法文引号 ``…'' → “…”（在数学外）。中文与行内公式之间按底本 LaTeX 原样即可（写作时在源码可留可不留空格，但不要写空命令）。
- 不用「笔者」「我们认为」；照原文「我们」/「本文」；原文 `on` 可译「我们」或无人称。

## 数学与结构（硬）
- `$...$` / `$$...$$` / `\[...\]` / gather / align / equation / itemize / enumerate 等环境与里面的符号、上下标、括号、编号、`\nonumber`、`\label`、`\eqref`、`\ref`、`\cite`、环境名一律逐字保留；不增删公式，不私自改错。
- 作者宏照用：`\wh`（widehat）、`\ov`/`\ol`、`\ta`、`\tu`、`\restr{}{}`、`\s{}`、`\Fq`、`\Qlbar`、`\mc`、`\mf`、`\mb`、`\mbf`、`\on`、`\Frob`、`\Cht`、`\Gr`、`\Bun`、`\dem`、`\cqfd` 等（导言区已逐条移植）。不要另造宏。
- 不写导言区、不写 `\begin{document}`、不写 `\tableofcontents`、不翻文献表。

## 页锚与译注
- 每块源文里的每个 `% ===== PDF PAGE n =====` 在译文中对应一条独立成行的 `\ysrc{n}`，放在该页起点所在/最近的段首或环境前，不进数学模式。
- `\zhnote{…}` 只在术语首现/歧义时用，≤2 条/块，结尾必须有 `[来源：原文 p.N，§…。]` 形式的真实出处；不编文献。

## 术语（最常用）
chtouca(s) 保留原文；patte 腿；opérateur d'excursion 巡游算子；morphisme de création/annihilation 造腿/灭腿态射；coalescence des pattes 腿的合并；fusion 融合；cohomologie essentielle 本质上同调；cohomologie négligeable 可忽略上同调；correspondance de Langlands Langlands 对应；paramètre de Langlands global 整体 Langlands 参数；paramétrisation de Langlands globale 整体 Langlands 参数化；espace propre généralisé / espace caractéristique 广义特征空间；caractère 特征标；faisceau pervers 反常层；faisceau d'intersection 相交层；correspondance cohomologique 上同调对应；partie Hecke-finie Hecke 有限部分；homomorphisme de spécialisation 特殊化同态；réseau 格；réduit 既约；torseur 主丛；champ 叠；niveau level（级）；place 位；corps résiduel 剩余域；uniformisante 一致化子；groupe déployé 分裂群；modification 修正；minuscule 保留原文（不译「极小」）。
