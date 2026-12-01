# BRIEF —— SY02-74《一个广义消失猜想》

## 一、项目身份

| 项 | 内容 |
|---|---|
| 编号 | SY02-74（主题域 SY02 几何朗兰兹） |
| 原名 | *A Generalized Vanishing Conjecture* |
| 作者 | Dennis Gaitsgory |
| 底本 | 未刊手稿，页脚日期 October 18, 2010，**7 页**；无 arXiv 编号、无 DOI、无正式发表版本 |
| 中译名 | 《一个广义消失猜想》 |
| 权利状态 | 作者未刊手稿；本库发布译文、译注与工程文件 |
| 语言 | 英文 → 简体中文 |
| 成品 | `deliverable/SY02-74_一个广义消失猜想_译注本.pdf`，11 页，XeLaTeX 两遍编译 |

## 二、这篇笔记讲什么

一句话：**Hecke 函子在 $\mathcal D(\mathrm{Bun}_G)$ 上的作用，经由"经典局部化" $\mathrm{Loc}_{\check G,\mathrm{cl}}:\mathrm{Rep}(\check G)_{[\mathrm{Ran}]}\to\mathrm{QCoh}(\mathrm{LocSys}_{\check G})$ 分解；若这一点成立，$\mathcal D(\mathrm{Bun}_G)$ 就成为 $\mathrm{LocSys}_{\check G}$ 上的范畴，于是所有"高阶消失"定理（如 $\mathrm{GL}_n$ 的几何 Langlands 消失猜想）都成为形式推论。**

作者自述（摘要）：内容出自 2010 年 7 月 29 日 D. Arinkin、V. Drinfeld、D. Gaitsgory、D. Kazhdan 的一次谈话。

1. **§1 表述**（1.1–1.10）。先给经典局部化函子 $\mathrm{Loc}_{\check G,\mathrm{cl}}$ 与其右伴随 $\Gamma_{\check G,\mathrm{cl}}$，引用 [BD] 的**定理 1.2**（$\Gamma$ 全忠实：$\mathrm{QCoh}(\mathrm{LocSys}_{\check G})$ 是 $\mathrm{Rep}(\check G)_{[\mathrm{Ran}]}$ 关于 $\ker\mathrm{Loc}_{\check G,\mathrm{cl}}$ 的局部化，三角层面即 Verdier 商）；1.3 给出 $\Gamma$ 的显式描述（求值丛），1.4 推广到任意带联络的 Artin 叠 $Z$：$\mathrm{QCoh}(Z_{\mathrm{Ran}})\rightleftarrows\mathrm{QCoh}(\mathrm{Sect}^\nabla(X,Z))$。1.5 引入 Hecke 函子 $\mathcal F\star M$；**猜想 1.6** 断言该作用经 $\mathrm{Loc}_{\check G,\mathrm{cl}}$ 分解——即 $\mathrm{Loc}(\mathcal F)=0\Rightarrow\mathcal F\star M=0$，据 [BoD] 等价于"$1\to\Gamma_{\check G,\mathrm{cl}}(\mathcal O)$ 作用后为同构"，后者正是 Beilinson 的"谱投影子"猜想。**推论 1.8**：$\mathrm{QCoh}(\mathrm{LocSys}_{\check G})$ 在 $\mathcal D(\mathrm{Bun}_G)$ 上的幺半作用。1.9 把猜想 1.6 与 $\mathrm{GL}_n$ 情形已知的**消失猜想**（[Ga] 的主定理：$\mathrm{Av}^d_\sigma=0$ 当 $d>(2g-2)mn$；Lysenko 的任意 $G$、$\mathrm{rk}(\sigma)>\dim(V)$ 版本）联系起来，并说明 $\ell$-进情形目前不知如何证明。1.10 给证明思路（Drinfeld：临界水平表示经局部化得到的 $\mathcal D$-模是"可控"的）。
2. **§2 临界水平的局部化**（2.1–2.16）。**主引理 2.2**：若 $\mathcal F\in\ker(\mathrm{Loc}_{\check G,\mathrm{cl}})$、$M\in\mathrm{KL}_{G,\mathrm{crit}[\mathrm{Ran}]}$，则 $\mathcal F\star\mathrm{Loc}_{G,\mathrm{crit}}(M)=0$。证明用 [FG1]：$\mathrm{KL}_{G,\mathrm{crit},x}$ 是 $\mathrm{Op}^{\mathrm{m.f.}}_{\check G,x}$ 上的范畴，而 $\mathrm{Op}^{\mathrm{m.f.}}_{\check G,x}$ 没有单值的 opers。**定理 2.4** 把它升级为分解：$\mathrm{Loc}_{G,\mathrm{crit}}$ 分解为 $\mathrm{KL}^{(n)}\to\mathrm{KL}^{(n)}\times_{\mathrm{Op}^{\mathrm{m.f.}}_x}\mathrm{Op}^{\mathrm{glob}}\to\mathcal D(\mathrm{Bun}_G)$，且 Hecke 作用与沿 $\pi:\mathrm{Op}^{\mathrm{m.f.,glob}}\to\mathrm{LocSys}_{\check G}$ 的拉回一致。2.5 指出"$\mathrm{Loc}_{G,\mathrm{crit}}$ 的本质像生成 $\mathcal D(\mathrm{Bun}_G)$"是错的（$\mathrm{Bun}(G)$ 非拟紧），但其失效程度可控。2.6–2.9 对 Eisenstein 级数系统 $\mathrm{Eis}_!$ 证明同样结论（**定理 2.7**），并由此得到 $\mathcal D(\mathrm{Bun}_G)$ 由 $\mathrm{Loc}_{G,\mathrm{crit}}$ 与 $\mathcal D(\mathrm{Bun}_G)^{\mathrm{Eis}}$ 共同生成。2.11 引入**尖点子范畴** $\mathcal D(\mathrm{Bun}_G)^{\mathrm{cusp}}$（Eisenstein 级数的右正交），2.12–2.14 证明"$\mathrm{Loc}_{G,\mathrm{crit}}$ 的像生成 $\mathcal D(\mathrm{Bun}_G)$ 的尖点部分"，2.15–2.16 给出证明框架（Weyl 模作紧生成元、Verdier 对偶下的局部化判据、以及关键的**引理 2.16**：$(\mathrm{Loc}_{G,\kappa}\otimes\mathrm{Loc}_{G,-\kappa})(\mathrm{CDO}(G)_{\kappa,-\kappa[\mathrm{Ran}]})\simeq\Delta_*(\omega_{\mathrm{Bun}_G})$）。

## 三、本版做了什么

1. **全文译注**：底本 7 页全译，无节译、无删节；段落号 1.1–1.10、2.1–2.16 与定理/引理/命题/推论的编号（定理 1.2、猜想 1.6、推论 1.8、主引理 2.2、定理 2.4、定理 2.7、推论 2.9、命题 2.10、引理 2.12、推论 2.13、命题 2.14、引理 2.16）一律沿用底本。
2. **页锚**：`\ysrc{n}` 在切口侧页边印浅色方括号数字 `[n]`，对应底本第 $n$ 页。
3. **译注与校勘**：
   - 脚注译注 4 条（经典局部化与 $\mathrm{Ran}$ 空间、"谱投影子"猜想、临界水平与 $\mathrm{Op}^{\mathrm{m.f.}}$、参考文献不补书目信息）。
   - 独立【校勘】3 处：§2.4 底本 `statelemt` 应为 statement；§2.11 底本 `deboted` 应为 denoted；§1.9 两处把参数写作 $(V_n\otimes\sigma)^{(n)}$ 而判据却用 $d$，疑为 $(V_n\otimes\sigma)^{(d)}$ 与 $(V\otimes\sigma)^{(d)}$。
   - 【译注】1 处：§2.4 为版面临时引进的缩写 $\mathrm{KL}^{(n)}$、$\mathrm{Op}^{\mathrm{m.f.}}_x$、$\mathrm{Op}^{\mathrm{glob}}$（原文一律写全称）。
4. **导读与译者说明**：`front/preface.tex`（内容提要：这篇七页纸做了四件事）、`front/translator.tex`（六节，含 16 行术语表与校勘清单）。
5. **工程文件**：本 BRIEF、`build.bat`、`work/术语表.tsv`。

## 四、技术要点（编译）

- 文档类：`ctexbook`，`[11pt,a4paper,UTF8,fontset=windows,openany,oneside]`。**必须 `oneside`**：`twoside` 下 `\chapter*` 的 `\cleardoublepage` 会在每章后插空白页。
- 节标题不用自动编号：`\mysection{1}{标题}`（= `\clearpage` + `\@makeschapterhead` + `\addcontentsline` + `\markboth`），`\mysection*` 版不另起页，只给第 1 节用。宏内部用到 `\@...`，**定义必须包在 `\makeatletter...\makeatother` 内**，否则报 `! You can't use \spacefactor in vertical mode`。
- 定理类环境一律手写编号（`\begin{thm}{2.4}`），与底本一一对应。
- 行间公式 `\[...\]` 后**不能紧跟** `\footnote`（垂直模式下会报 `! Missing $ inserted`）；需要注就在公式前用 `\tn`，或改用 `ynote` 环境。
- 三行以上的 `:=` 定义放同一行公式会 Overfull，改 `aligned` 分三行。
- 编译：`工程文件/build.bat`（`chcp 65001` → `cd ..\源码` → `xelatex` 三遍 → 复制到 `..\deliverable`）。

## 五、切片依据

| 片 | 底本页 | 内容 |
|---|---|---|
| `ch-a1-01.tex` | 1–4 | §1 表述全节，定理 1.2、猜想 1.6、推论 1.8 |
| `ch-a2-01.tex` | 4–7 | §2 临界水平的局部化全节，主引理 2.2、定理 2.4/2.7、命题 2.10/2.14、引理 2.12/2.16 |
| `ch-refs.tex` | 7 | 参考文献 7 条 + 书目信息说明 |

## 六、不在本版范围内

- 不补底本没有的 arXiv 编号、DOI、出版状态（底本参考文献只给"作者 + 篇名"，条末无标点）。
- 不把作者的猜测改写成定理；凡底本未给出证明的地方，译文也不给。
- 不引入底本没有的术语表外记号；§2.4 的缩写已在译注中声明。
