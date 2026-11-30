# CHANGELOG —— SY02-64《几何表示论：范畴 O 与局部化》

## 2026-11-30

### 建工程
- 底本取自 `Gaitsgory 课程讲义合集.zip` / `02-几何表示论 课程讲义/GRepTheory_Math267y_Fall2005_CatO.pdf`（61 页，Harvard Math 267y, Fall 2005）。
- 归档入口：`04_playbook/34_Gaitsgory课程讲义清点与排期_2026-11.md`、`_meta/Gaitsgory课程讲义清点_2026-11.tsv`、
  `_meta/每日翻译计划.tsv` seq 12。
- `translate_kit.py prep` 跑完：61 页 / 145,392 字符 / 约 39.8k tok；`work/pages/p001–p061.txt` 逐页文本。

### 通读与译前冻结
- `work/通读笔记.md`：主旨、论证（四条线）、体裁、阅读顺序、底本问题五节写完。
- `work/疑点清单.tsv`：18 条，全部「已决」，未解 = 0。重点三类：文本层连字/上下标压平、原文引用失准
  （p014 的「引理 2.15」、p018/p023 的「命题 3.10」、p052 的「命题 8.4」）、记号混用（$w\cdot\lambda$ 与 $w\lambda$、
  $\mathfrak{h}^*\!//W$ 与 $\mathfrak{h}/W$、$M^\vee$ 与 $M^*$）。
- `work/glossary.tsv` 约 95 条 + `work/definitions.tsv` 19 条，核心术语冻结点见 BRIEF。
- `work/chunks.json` 按 10 个节重写（prep 默认的 11×6 页切法不要）；`work/contracts/ch01–ch10.md` 十张译前契约全部签署为「已审」。
- `translate_kit.py gate` 通过：通读、疑点、术语、定义、契约五项齐备。

### 译本骨架
- `源码/preamble.tex`：从 SY02-63 改造；踩坑一处——`\renewenvironment{yizhu}` 在未定义时直接报
  `LaTeX Error: Environment yizhu undefined`，改 `\newenvironment` 并删多余的 `\makeatother` 后通过。
- `源码/main.tex`：标题页 + `\section*{译者说明}`（原文性质 / 编号约定含 33 条公式清单 / 译注标记 / 术语约定 /
  PDF 文本层 / 与原文的边界）+ 目录 + 十块 `\input`。
- 十块占位文件建好时 `xelatex` 通过（5 页，0 error）。

### 分块翻译
- 10 块派给 10 个并行译者（子代理并发上限 8，ch09/ch10 排在第二批）。
- 已落盘：ch01（§1，1.1–1.20）、ch02（§2，2.1–2.17）、ch05（§5 前半，5.1–5.11）、ch06（§5 后半，5.12–5.20）。
- 记号统一：$\mathfrak{g}$-模一律 $M$（不用 $\mathcal{M}$）；$\mathcal{M}$ 只在 §5–§8 指 D-模，与 $M$ 区分。
  ch01 原文若写成 $\mathcal{M}$ 的已统一为 $M$。
- 稿袋 `资料卡/01-结果清单.md` 已写：110 条编号陈述逐条定位，附「承重陈述 8 条」。

### 十块全部落盘（20:10–20:25）
- ch03 §3（3.1–3.22）、ch04 §4（4.1–4.28）、ch07 §6（6.1–6.24）、ch08 §7–§8（7.1–8.8）、ch09 §9（9.1–9.17）、ch10 §10（10.1–10.9）。
- `work/_verify.py` 复核：ch01 20 / ch02 17 / ch03 22 / ch04 28 / ch05 11 / ch06 9 / ch07 24 / ch08 27 / ch09 17 / ch10 9 = **184 条编号条目，与原文逐一对应、无缺无重**。

### 排错记录（编译）
- `preamble.tex` 曾同时加载 `tikz`+`usetikzlibrary{cd}` 与 `tikz-cd`，`cd` 环境重复定义，报
  `! LaTeX Error: \mathrm allowed only in math mode.` 与 `! Package pgf Error: Single ampersand used with wrong catcode.`；
  改为只留 `\usepackage{tikz-cd}` 后消失。
- `ch07.tex` 的交换图曾被 `\resizebox{\linewidth}{!}{...}` 包裹，盒子内 `&` catcode 出错（同样三条报错）；改为图内直接
  `\begin{tikzcd}[column sep=1.0em,row sep=1.7em]` 并删去残留右括号。
- `main.tex` 中 `\verb|M ∨ λ|` 一类示例触发 `Missing character: There is no ∨ in font [lmmono12-regular]`（等宽字体无希腊字母）；
  改排为 `{\ttfamily M}\,$\vee$\,$\lambda$`，missing character 归零。
- 环境头孤行（「命题 9.7.」单独留在页脚）：`\mkenv` 加 `\clubpenalty/\widowpenalty=10000`；对「环境头 + enumerate/行间公式」
  的 13 处（ch03 4、ch04 1、ch07 2、ch09 6、ch10 2）在头部后插 `\par\nobreak\noindent`。
- `Proposition-Construction` 四条（8.4、9.3、9.7、9.10）改用新环境 `\mkenv{pc}{命题—构造}`，避免印出重复的「命题 … 命题—构造。」；
  配对替换 `\end{prop}` 时漏改曾报 `! LaTeX Error: \begin{pc} on input line 246 ended by \end{prop}.` ×4，已修。

### 译注来源标记
- `check` 首轮报「译注无来源」30 条（每块 3 条）。写 `work/_fixyizhu.py`：以每条译注前最近的编号条目定页，
  补 `[来源：原文 pNNN]`（编号→页来自 `资料卡/03-条款索引.md`）。复跑 `check`：`全部通过：黑名单 0、译注来源 0 缺失、引用闭合、无残留标记`。

### 完工（2026-11-30）
- 编译：**70 页，0 error，0 Overfull，0 Missing character**，无 undefined reference；`latex_look` 抽检标题页、p2 译者说明、
  p5 §1 起始、p50 §6 末/§7 头、p60 §9.4–9.6、p70 末页，版式正常。
- 资料卡六件齐：00 速览、01 结果清单（110 条主线条目）、02 论证地图、03 条款索引（全 184 条）、04 术语文献勘误、05 原文勘误详注。
- `translate_kit.py check` 通过、`gate` 通过。
- 事实订正：原文 §8.4 是「命题—构造 8.4」（Proposition-Construction），并非「无此命题」；`work/疑点清单.tsv` 第 16 行、
  `资料卡/05-原文勘误详注.md` 第 4 条、`资料卡/01-结果清单.md` 8.4 行三处已同步。
