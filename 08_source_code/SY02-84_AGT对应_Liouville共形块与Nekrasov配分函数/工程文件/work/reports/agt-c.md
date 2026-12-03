# 译者 C 报告 · ch04 / ch05 / ch06（AGT，arXiv:0906.3219v2）

## 1. 完成情况

| chunk | 源文行 | 页 | `equation` | `align` | `multline` | 编号公式 | 文件 |
|---|---|---|---|---|---|---|---|
| ch04 | 639–849 | 11–15 | 6 | 2（4 行 4 号） | 4 | 14 条，顺序 (4.1)–(4.14) | `源码/chunks/ch04.tex`（191 行） |
| ch05 | 850–906 | 15–16 | 9 | 0 | 0 | 9 条，顺序 (5.1)–(5.9) | `源码/chunks/ch05.tex`（62 行） |
| ch06 | 907–1026 | 16–18 | 0 | 0 | 0 | 无编号公式（1 张表） | `源码/chunks/ch06.tex`（106 行） |

- 数学环境序列与源文逐一对应：ch04 为 `multline, equation, equation, multline, multline, equation, equation, align, equation, multline, equation, align`（12 个环境 → 14 个编号），§5 为 9 个 `equation` 连排。**未合并、未拆并、未增删、未重排**。
- 三块均以对应 `\section{...}` 开头，首行注释为 `% block: chNN | source lines a-b | pages p-q`，全文无 `\documentclass` / `\begin{document}`。
- ch04 保留 3 条脚注、2 处 `\emph`（源文 `{\em ...}`）；ch05 保留 1 处译注；ch06 保留 2 处 `\emph`。
- §6 的 **16 条开放问题逐条用 `enumerate` 保留**（一条未并），表格 8 行词典按源文保形（含题注 `\label{table}`、表 1）。
- 源文 §6 的 `\newpage` 未保留，仅以注释 `% 源文此处有 \newpage，译文不保留` 说明。

## 2. `\cite` key 清单（23 个，全部落在 `refs.tex` 的 36 条内）

- **ch04**（14 处 `\cite`）：`Dorn:1994xn`、`Zamolodchikov:1995aa`、`Teschner:1995yf`、`Nekrasov:2003rj`、`Hollowood:2003cv`、`Iqbal:2007ii`、`Pestun:2007rz`（×2）、`Ponsot:1999uf`、`Teschner:2003en`、`Teschner:2003at`、`Teschner:2005bz`、`Teschner:2008qh`、`Hadasz:2009sw`、`Nanopoulos:2009au`
- **ch05**：无 `\cite`（源文 §5 本身不含引用）
- **ch06**（10 个 key）：`Eguchi:2003it`、`Iqbal:2004ne`、`Witten:1993ed`、`Aganagic:2003db`、`Aganagic:2003qj`、`Ooguri:2004zv`、`Marino:2004cn`、`Nekrasov:2004vw`、`Shadchin:2005cc`、`Pestun:2007rz`

key 一律照抄，未改名；`\cite{a,b}` 多 key 未拆。

## 3. 交叉引用

- 本块定义的 label：`sec:correlators`、`OSV`、`1-point-on-torus`、`sec:T`、`ward`、`mint`、`aint`、`sec:speculation`、`table`。
- 引用到他块：`app:liouville`（×2）、`app:nekrasov`、`sec:one-loop`、`gamma-shift` —— 分属 appA / appB（尚未写），单独编译显示 `??`，属预期。
- 块内引用全部解析正确：`\eqref{OSV}`→(4.2)、`\eqref{1-point-on-torus}`→(4.9)、`\eqref{ward}`→(5.3)、`\eqref{mint}`→(5.5)、`\ref{table}`→表 1。

## 4. 拿不准的 3 处

1. **`b=1/b=1`**（ch04，源文 111 行 “when $b=1/b=1$”）。字面照译作 “在 $b=1/b=1$ 时”。数学上 $b=1/b$ 已给出 $b=1$，后一个 “=1” 冗余；若原意为 $b=1/b$（或就是 $b=1$），请主控定夺，我不擅自删改公式内容。
2. **表格末行 `|Z_\text{full}^2|`**（源文 ch06 表格）。这显然是 $|Z_\text{full}|^2$ 的排版笔误；译文按 $|Z_\text{full}|^2$ 排（见 §5-2）。若要求“逐字保留源文笔误”，需改回 `|Z_\text{full}^2|`。
3. **`puncture` 体例**。glossary 条目为 `puncture → 穿刺点`（“首现写 puncture（穿刺点）”），同时 glossary 又收了 `带 puncture 的球面` 这一拉丁文写法；ch01–ch03 的实际做法是“首现括注一次，其后一律用 puncture”（38 处 puncture / 3 处穿刺点）。为使全书标题一致（ch03 已有 `带四个 puncture 的球面`、`带一个 puncture 的环面`），我沿用了“其后用 puncture”的做法。若主控决定全书改译“穿刺点”，ch04–ch06 共 5 处需替换（ch04: 27、114、151；ch05: 33；ch06: 35）。

## 5. 源文笔误（3 处）

1. **`Donaldoson`**（源文 ch06 第 93 行，即开放问题第 9 条）→ 应为 Donaldson。译文直接写作 “Donaldson 不变量”，未加注（属明显拼写错误）。
2. **表格 `|Z_\text{full}^2|`** → 应为 `|Z_\text{full}|^2`（见 §4-2）。译文已按正确形式排。
3. **ch05 第 51 行** “for ${\cal T}_{0,4}$, $\mathcal{T}_{0,5}$, ${\cal T}_{1,0}$ and ${\cal T}_{1,0}$” —— 两次写作 $\mathcal{T}_{1,0}$，据上下文（球面四点、球面五点、环面一点、环面二点）其一应为 $\mathcal{T}_{1,1}$。译文照录原文，并加**全篇唯一**一处 `\zhnote` 说明。

另记一处**非笔误但易误读**：源文同段 `${\cal T}$` 混用 `{\cal T}` 与 `\mathcal{T}` 两种写法（本机 `\cal` 已失效，见 §6-B），译文统一为 `\mathcal{T}`。

## 6. 编译验证与需主控处理的问题

**验证方式**：建隔离目录 `工程文件/work/_agtc_build/`（复制 `preamble.tex`、`refs.tex`、`main.tex` + 三个 chunk，并在 `\tableofcontents` 后加 `\setcounter{section}{3}` 模拟真实章节号），`xelatex` 跑两遍。结果：**8 页、0 error（除下 A）、本块 0 overfull / 0 underfull**；4 条 undefined reference 全属附录（见 §3），无 undefined citation。临时目录与截图已删除，未改动 `main.tex`、`preamble.tex`、`refs.tex` 及他人 chunk。

- **A. `\Im`、`\Re` 撞名（已由主控修复）**：`preamble.tex:41-42` 原用 `\newcommand` 定义 `\Im`、`\Re`，与 kernel 冲突，报
  `! LaTeX Error: Command \Im already defined.` / `Command \Re already defined.`（且 `\Im\tau` 会渲染成哥特体 ℑ）。**主控已于 22:00 改为 `\renewcommand{\Im}{\operatorname{Im}}`、`\renewcommand{\Re}{\operatorname{Re}}`（现 preamble:42-43），此项关闭。**
- **B. `\cF` 全篇未定义（已由主控修复）**：preamble 原只定义 `\CalF`，但 `\FF` 引用了 `\cF`（与译者 A 报告 §6-C 同一问题）。我为让 ch04 单独可编译，在 `ch04.tex:6` 加了 `\providecommand{\cF}{\mathcal F}`；**主控已于 22:00 在 `preamble.tex:28` 补 `\newcommand{\cF}{\mathcal F}`，我这一行现为幂等空操作，可删可留。**
- **C. 公式按节编号（主控已采纳两步）**：`ch04.tex:3-4` 原写 `\numberwithin{equation}{section}` + `\setcounter{equation}{0}`，得到 (4.1)–(4.14)、(5.1)–(5.9)（`\setcounter` 防前面 chunk 的计数器残留）。**主控已于 22:00 在 `preamble.tex:45` 加 `\numberwithin{equation}{section}`；我这四行随之成为幂等冗余，删去后编号不变。** 另请注意 `源码/chunks/appA.tex:5` 的 `\renewcommand{\theequation}{A.\arabic{equation}}` 是全局定义，会影响其后 appB/appC（与本节无关，但请主控一并处理）。
- **D. `{\cal ...}` 在本机 TeX 已失效**（LaTeX2e 2026-11-01）：源文 §5 的 `${\cal T}_{...}$` 已全部改 `\mathcal{T}`，三块现存 0 处 `\cal`。
- **E. 表格 `@{\Bigm|}` 需在数学模式**：源文 `\begin{tabular}{|@{$\Bigm|$}...` 的 `\Bigm` 若写成 `@{\Bigm|}` 会报 `! Missing $ inserted`。ch06 作 `|@{\ $\Bigm|$}c|c@{\ $\Bigm|$}|`，并加 `\small`，实测居中、无 overfull。
- **F. 截图核对方式**：本机 `pdftoppm` 缺 Adobe-GB1 语言包，中文渲染为空白；改用 `mutool draw -F png`（或 PyMuPDF `get_pixmap`）可正常显示，已逐页目验 §4–§6 的 5 页：公式编号、脚注、表格、enumerate 均正常。

## 7. 术语与体例处理

- `puncture`：ch04 首现作 “四个 puncture（穿刺点）”，其后一律 `puncture`；小节标题作 “带四个 puncture 的球面”“带一个 puncture 的环面”（与 ch03 同构小节标题一致）。
- `\SU(2)`、`\SO(3)` 统一用宏 `\SU` / `\SO`（共 21 + 1 处）；`U(1)`、`U(2)`、`Sp(1)` 与源文一致保留 `$U(\cdot)$`、`$Sp(1)$`。
- 其余按 glossary：Liouville 关联函数、共形块、中央荷、顶点算子（源文 exponential operator 处作“Liouville 指数算子”，与 glossary 的“顶点算子”并存，源文此段用 index/exponential，未强改）、初级场、DOZZ 公式、Seiberg–Witten 微分、库仑分支、瞬子、单圈因子、预势、电磁框架、交叉对称性、模不变性。
- `thin neck (or channel)` → “细颈（或沟道）”；`sewing parameter` → “拼接参数”；`descendant` → “后代场”；`chiral boson` → “手征玻色子”；`pants` 相关未出现。
- 译注仅 1 处（ch05 的 `\mathcal{T}_{1,0}` 重复），未补原文没有的数学。
