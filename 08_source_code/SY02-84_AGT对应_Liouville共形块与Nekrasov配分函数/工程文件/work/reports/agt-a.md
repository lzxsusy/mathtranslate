# 译者 A 报告 · ch01 / ch02（AGT，arXiv:0906.3219v2）

## 1. 完成情况

| chunk | 源文行 | 页 | `equation` | `align` | 编号公式 | 文件 |
|---|---|---|---|---|---|---|
| ch01 | 48–159 | 2–3 | 0 | 0 | 0（§1 全为叙述，无编号公式） | `源码/chunks/ch01.tex` |
| ch02 | 160–301 | 3–6 | 2 | 1（3 行） | 5 条，顺序 (2.1)–(2.5) | `源码/chunks/ch02.tex` |

- ch02 的 5 条编号公式：`m_a\pm m_b\pm m_c`（1 条）；`8_v/8_s/8_c` 分解（1 个 `align`，3 行 3 号）；`m_a\pm m_b,\ m_c\pm m_d`（1 条）。未合并、未增删、未重排。
- 另有 2 个 `figure` 环境（非公式、不编号），共 5 张图，见 §6-D。
- 两块均以 `\section{...}` 开头，未含 `\documentclass`、`\begin{document}`、`\appendix`；首行注释按 `% block: chNN | source lines a–b | pages p–q` 格式。

## 2. `\cite` key 清单（10 个，均在 `refs.tex` 36 条内）

- ch01（5 处 `\cite`）：`Gaiotto:2009we`×2、`Nekrasov:2002qd`、`Nekrasov:2003rj`、`Pestun:2007rz`、`Dorn:1994xn`、`Zamolodchikov:1995aa`、`Teschner:1995yf`
- ch02（4 处 `\cite`）：`Seiberg:1994aj`×2、`Dorey:1996bn`、`Grimm:2007tm`、`Gaiotto:2009we`
- key 一律照抄，未改名、未拆分多 key 的 `\cite{a,b}`。

## 3. 交叉引用

- ch01 引用：`sec:review`、`sec:blocks`、`sec:correlators`、`sec:T`、`sec:speculation`、`app:liouville`、`app:nekrasov`、`app:u1`。
- ch02 定义：`sec:review`、`fig:nf4`、`fig:T06`；引用：`fig:nf4`、`fig:T06`、`sec:renormalization`（该 label 在 `source/Liouville.tex:1423`，即附录 B.2 “Example”，由译者 E 的 appB 提供）。
- 除 `sec:review` 外，其余 label 都在别的块里，单独编译我这两块时只会出现 “undefined reference” 警告，属正常。

## 4. 拿不准的 3 处

1. `$m^2_{a,b,c,\cdots}$`（源 27 行：“the corresponding mass parameters as $m^2_{a,b,c,\cdots}$”）。
   §2 其余各处质量参数均为一次方（$m_a,m_b,m_c$、$m_a\pm m_b$），此处 $m^2$ 疑为笔误；按“公式符号逐字核对源文”保留原样，未改。
2. 六 puncture 线性箭图左图末项（源 128 行）：“and two fundamentals of $\SU(2)_1$ with masses $m_e\pm m_f$”。
   按三节点线性箭图 $1-2-3$ 与 puncture $a\!-\!f$ 的分配，这两组基本表示应接在 $\SU(2)_3$ 上，源文 $\SU(2)_1$ 疑为笔误。正文照源文译，另加一处 `\zhnote` 说明（全篇唯一译注）。
3. `pairs of pants` 的译法。glossary 未收此词；首现处理为 “pairs of pants（裤子，即三孔球面）”，后文单用“裤子”。若主控希望统一为“三孔球面”，只需全局替换（共 15 处：ch01 中 “pairs of pants” 1 处 + “裤子” 3 处，ch02 中 “裤子” 11 处）。

## 5. 源文笔误（2 处）

1. 源 128 行 `$\SU(2)_1$` 应为 `$\SU(2)_3$`（见 §4-2，已加译注）。
2. 源 27 行 `$m^2_{a,b,c,\cdots}$` 疑应为 `$m_{a,b,c,\cdots}$`（见 §4-1，未改、未注）。
   另：源 86 行 “deformed by the mass to the adjoint hypermultiplet” 英文略拗口（意为“经质量变形、使伴随 hypermultiplet 获得质量”），已按此义译，不算笔误。

## 6. 编译验证与需主控处理的问题

验证方式：在 `源码/` 下建临时 `_probe.tex`（`\input{preamble}` + `\input{chunks/ch01}` + `\input{chunks/ch02}`），xelatex 跑两遍。结果：**3 页、0 overfull hbox、两图正常嵌入、译注正常**；除下列 A 外无 error。临时文件已删除，未改动 `main.tex`、`preamble.tex`、`refs.tex` 及他人 chunk。

- **A. `preamble.tex` 自身报错**：`:41` `\newcommand{\Im}`、`:42` `\newcommand{\Re}` 与 amsmath 冲突 →
  `! LaTeX Error: Command \Im already defined.` / `Command \Re already defined.`（不致命，但每次编译 2 条 error）。建议改 `\renewcommand` 或删除。
- **B.（会传染给所有译者）本机旧式 `\cal` 已失效**：LaTeX2e 2026-11-01（MiKTeX 26.5）下 `\show\cal` 给出 `\cal=macro: ->\protect\cal`，任何 `${\cal N}$` 直接 `! Undefined control sequence.`。源文通篇 `${\cal N}$`，照抄必炸。我已把两块中全部 `{\cal N}`→`\cN`、`{\cal T}`→`\mathcal{T}`、`{\cal M}`→`\mathcal{M}`。**建议主控立即通知 B–E 四位**。
- **C. `\FF` 宏不可用**：`preamble.tex:44` 的 `\FF` 展开为 `\cF_{#1}...`，但 `\cF` 未定义（只定义了 `\CalF`）。ch03、appB 凡用 `\FF` 必报 Undefined control sequence。建议在 preamble 补 `\newcommand{\cF}{\mathcal F}`（我这两块未用 `\FF`，未改 preamble）。
- **D. 图片路径**：图源为 `source/*.eps`，而 `main.tex` 在 `源码/`。我写作 `\includegraphics[scale=.5]{../source/nf4-1}`（不带扩展名，xelatex 可直接嵌入 EPS，已实测）。若主控调整目录结构，需同步改这 5 处路径。
- **E. 公式编号格式**：amsart 默认全文连续编号，我这两块得到 (1)–(5)。若要求与原文一致的 (2.1)–(2.5)，需在 preamble 加 `\numberwithin{equation}{section}`（属主控权限）。另注意 `源码/chunks/appA.tex:5` 用了 `\renewcommand{\theequation}{A.\arabic{equation}}`，这是全局定义，会一直影响到其后的 appB、appC 编号，建议主控统一处理。

## 7. 术语处理

- `puncture` 首现 “puncture（穿刺点）”（ch01 第 1 段），其后用 “puncture/穿刺点”。
- `N=2*`：ch01 首现作 “$\cN=2^*$ $\SU(2)$ 理论（即 N=2* 理论……）”。
- `conformal block`→共形块；`quiver`→箭图；`bifundamental`→双基本表示；`neck`→细颈；`gauging`→“取作规范群/作为规范群耦合”（避免“规范化”歧义）。
- 符号一律不译：$\tau,\tau_\text{IR},\tau_\text{UV},q,a_i,m_i,\epsilon_{1,2},\Lambda$ 等；$\mathbb{CP}^1\setminus\{0,1,\infty\}$ 保留。
