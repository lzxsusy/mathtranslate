# 译者 E 报告 · appB / appC（AGT，arXiv:0906.3219v2）

## 1. 完成情况

| chunk | 源文行 | 页 | `equation` | `multline` | `align` | 编号公式 | 文件 |
|---|---|---|---|---|---|---|---|
| appB | 1198–1457 | 23–27 | 19 | 4 | 3（8 行） | 31 条，(B.1)–(B.31) | `源码/chunks/appB.tex`（245 行） |
| appC | 1458–1539 | 28–30 | 4 | 0 | 2（3+3 行） | 10 条，(C.1)–(C.10) | `源码/chunks/appC.tex`（100 行） |

- appB 的 `\nonumber` 为 0：19 + 4 + 8 = 31 条编号，与源文逐一对应，未合并、未增删、未重排。
- appC 的编号落点严格照源文 `\nonumber`：C.1–C.3 为球面三行（C.3 落在 `Z^{g=0,n=6}` 首行，`\times` 续行不编号）；C.4 = `∏(1-q_1⋯q_m)^{2m_in(Q-m_out)}`；C.5 = 环面 eqnarray 第 1 行（`Z^{g=1,n=1}`），C.6 = 第 3 行（`Z^{g=1,n=2}` 的 `×` 续行），C.7 = 末行（`Z^{g=1,n=3}` 最后一个 `×` 续行）；C.8 = `\label{foo}`，C.9 = `\label{bar}`，C.10 = `Z^{g=1}_{U(1)}`。共 6 处 `\nonumber`。
- 源文 eqnarray 已改为 `align`（原因见 §6）：amsart 是 leqno（公式号在左），eqnarray 不预留编号宽度，环面长公式会把编号压在 `Z` 上（实测重叠 10 pt）。改 `align` 后编号由 amsmath 预留宽度，实测无重叠。
- 两块均以 `% block: …` 注释开头，紧接 `\section{...}`，无 `\documentclass`、无 `\appendix`。
- 顶部各有一行 `\numberwithin{equation}{section}`：preamble 现已有同样声明，此行幂等（ch04 也如此），若主控要统一可一并删除。

## 2. `\cite` key 清单

- appB：9 处 `\cite`，7 个 key —— `Nekrasov:2002qd`、`Nekrasov:2003rj`、`Fucito:2004gi`、`Shadchin:2005cc`、`Hollowood:2003cv`、`Iqbal:2007ii`、`Grimm:2007tm`。全部在 `refs.tex` 内，key 照抄未改。
- appC：无 `\cite`。

## 3. 交叉引用

- appB 定义：`app:nekrasov`、`fig:hook`、`bifund-vs-fund1`、`bifund-vs-fund2`、`sec:one-loop`、`oneloop-vector`、`oneloop-hyper`、`sec:renormalization`、`IR-UV-masslessNf4`。
  引用：`\eqref{bifund-vs-fund1/2}`、`\eqref{oneloop-vector}`×3、`\eqref{oneloop-hyper}`、`\eqref{IR-UV-masslessNf4}`、`\ref{fig:hook}`，以及跨块引用 `\eqref{infiniteproduct2}`×2（appA 的 A.15，已解析，无 ??）。
- appC 定义：`app:u1`、`fig:quiver1`、`fig:quiver2`、`foo`、`bar`；引用 `\ref{fig:quiver1}`×2、`\ref{fig:quiver2}`。

## 4. 逐式核对（脚本比对，非人工目测）

把两块的每个 display 与源文逐字符比较（去掉空白、`\label`、`\nonumber`、`\left/\right`、`\,`）：

- **appB：26/26 个 display 的公式体与源文完全一致，0 处差异。**
- appC：6 个 display 中 4 个完全一致；另 2 个只差**行末逗号**（我为排版加的标点，公式本身无差异，见 §7-1）。

## 5. 拿不准的 3 处

1. **(B.12)/(B.13) 的 `ε_+ − m`**：源文写双基本的交换 `z(…;m)=z(…;ε_+−m)`，未解释为何是 `ε_+−m`；我按原文照抄、未加译注（不补原文没有的数学），但读者可能困惑是否应为 `−m`。是否加 `\zhnote` 请主控定。
2. **(B.29) 的低能预势符号**：源文写成 `\cF`，而 (B.15) 的函数也写作 `\cF`；二者是否同一对象原文未明说。我按源文使用 `\cF`，未统一称谓。
3. **(C.8) 与 (C.9) 的指数差一个 −1**：C.8 为 `∑_{i}2m_i(Q−m_i)−1`，C.9 为 `2m_in(Q−m_out)` 无 −1。源文如此；C.4 同样无 −1，故可能是源文自洽的约定，我照抄未改。

## 6. 编译验证

隔离副本（`/tmp/b2`：复制 `main.tex`/`preamble.tex`/`refs.tex` 与全部 chunk，图放到 `../source`）用 xelatex 编 3 遍：

- **23 页，0 error，0 Overfull `\hbox`，无 undefined reference，无 `??`。**
- 唯一 overfull：`Overfull \vbox (1.56775pt too high)` 出现在输出第 16 页，即 **appA 的末页**，不在本块；可在 appA 加 `\raggedbottom` 或微调浮动体消除。
- 本块页码：**appB = PDF p17–p20，appC = PDF p21–p22**。
- 图：`../source/{hook,quiver,necklace}.eps`，xelatex 可直接嵌入；编译 cwd 须为 `源码/`。
- 编号：全文为 `(B.1)…(B.31)`、`(C.1)…(C.10)`，逐页核对齐全、顺序正确、与正文无重叠（用 `pdftotext -bbox` 量化检查：48 个 (B.x)/(C.x) 词块，重叠 0）。
- **建议主控在 `preamble.tex` 末尾加 `\raggedbottom`**：amsart 默认 `\flushbottom`，不满页时公式间距被拉伸，appC 页曾出现 98 pt、60 pt 的空白；加 `\raggedbottom` 后最大空白降到 37 pt，且 above 的 overfull `\vbox` 也消失（实测 23 页、0 error、0 overfull、0 underfull vbox）。这是全局排版参数，我未擅改 preamble。

## 7. 源文笔误 / 可疑处（译文一律照源文，未擅改）

1. 源 appB 62 行：`Y^T=(\lambda_1'\ge \lambda_2\ge \cdots)` 第二项漏撇号，应为 `\lambda_2'`。
2. 源 appB 74 行：`\vec a_1=(a_{1,1},a_{2,1})` 与 37 行 `\vec a_i=(a_{i,1},a_{i,2})` 矛盾，应为 `a_{1,2}`。
3. 源 appC 21–22 行：(C.3) 行尾 `\times \\` 与续行 `\times & &` 连用，原 PDF 上确实印出两个 `×`（排版冗余，非数学错误）。
4. 源 appC 51–52 行：用 `\text{\small …}` 把整行公式塞进盒子，原 PDF 该行字号偏小；我改用 `align` 分行，字号统一。
5. 源 appC (C.1) 用 `q`，但前文只定义 `q_i`，未定义 `q=\prod_i q_i`（源文如此；C.2 起改用 `q_1,q_2`）。
6. `工程文件/BRIEF.md` 的页映射“原书页 = PDF 页”与实际差 1：PDF p.24 页脚为 `– 23 –`，附录 B 从印刷 p.23 起。

## 8. 术语处理（按 glossary）

- instanton = 瞬子；instanton partition function = 瞬子配分函数；one-loop determinant = 单圈行列式；classical action = 经典作用量；U(1) factor = U(1) 因子；bifundamental = 双基本表示；antifundamental = 反双基本表示；adjoint = 伴随；Young diagram/tableau = Young 表；arm/leg length = 臂长/腿长；prepotential = 预势；Barnes double Gamma = Barnes 双 Gamma 函数；Bernoulli number = Bernoulli 数；modular lambda function = 模 lambda 函数；double cover = 二重覆盖；branch point = 分支点；cross ratio = 交比；theta angle = theta 角。
- 不译：`q=e^{2\pi i\tau}`、`\Lambda`、`\mu_i`、`\epsilon_{1,2}`、`τ_UV/τ_IR`、`a_i`、`Q`。

## 9. 需要主控知悉的协作事项

- 22:04 起 `源码/chunks/` 下所有 chunk 被统一为 CRLF 行尾（内容未变）；期间 `appC.tex` 一度是 `align*`（无编号）版本，C.1–C.10 丢失。我已按源文编号规则重写为 `align` 编号版并复验：**C.1–C.10 齐全、无重叠**。若主控在我写入后（22:10 之后）又改过 `appC.tex`，请以本报告的编号规则为准复核。
- `preamble.tex` 现已修好 `\Im`/`\Re`（改 `\renewcommand`）、定义 `\cF`、并加了 `\numberwithin{equation}{section}`；我的两块不依赖 `\FF`（全文未使用）。
