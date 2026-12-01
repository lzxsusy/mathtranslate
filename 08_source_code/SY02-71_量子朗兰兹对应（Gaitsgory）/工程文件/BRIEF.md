# BRIEF —— SY02-71《量子朗兰兹对应》

## 一、项目身份

| 项 | 内容 |
|---|---|
| 编号 | SY02-71（主题域 SY02 几何朗兰兹） |
| 原名 | *Quantum Langlands Correspondence* |
| 作者 | Dennis Gaitsgory |
| 底本 | 未刊笔记，2007-11-13，**11 页**；无 arXiv 编号、无 DOI、无正式发表版本 |
| 中译名 | 《量子朗兰兹对应》 |
| 权利状态 | 作者未刊手稿（作者自存）；本库发布译文、译注与工程文件 |
| 语言 | 英文 → 简体中文 |
| 成品 | `deliverable/SY02-71_量子朗兰兹对应_译注本.pdf`，19 页，XeLaTeX 三遍编译 |

## 二、这篇笔记讲什么

一句话：**局部量子朗兰兹对应 = 圈群 $G((t))$ 的范畴表示论与对偶圈群 $\check G((t))$ 的范畴表示论之间的一个 2-等价，它按水平 $c\mapsto -1/c$ 对换，把 Whittaker 范畴送到 Kazhdan--Lusztig 范畴，再把后者送回来。**

全文分六节，逻辑上是一条直线：

1. **§1 被圈群作用的范畴**（1.1–1.8）。约定"范畴 $\mathcal C$ 被圈群 $G((t))$ 在水平 $c$ 上作用"这一现成概念；给出两个基本范畴 $D_{c,-c}(G((t)))$-mod（左水平 $c$、右水平 $-c$，典範等价于 $D_{-c,c}$）与 $\widehat{\mathfrak g}_c$-mod；定义 Whittaker 函子 $\mathrm{Whit}(\mathcal C)$；给出三条基本计算 (1)–(4)，其中 (4) $\mathrm{Whit}(\widehat{\mathfrak g}_c\text{-mod})\simeq\mathcal W^c_{\mathfrak g}$-mod 把 Whittaker 与 $W$-代数接上。
2. **§2 手性范畴**（2.1–2.14）。手性范畴 = $X^n$ 上一族 $\mathcal O$-模范畴 $\mathcal A_n$ 加因子化同构；作者自称这是"$E_2$-范畴的 $\mathcal D$-模版本"。核心是两个例子：$D_c(\mathrm{Gr}_G)$-mod 与 $\mathrm{Whit}^c(\mathrm{Gr}_G)$；核心是**猜想 2.10**（$G((t))$ 在水平 $c$ 上的作用 $\Leftrightarrow$ $D_c(\mathrm{Gr}_G)$-mod 的模范畴结构）与**定理 2.13**（[FG1]：$G((t))$ 的作用与 $\mathrm{KL}^c_G$-模结构交换）。后者是整篇的技术枢纽：对圈群，取代 $\mathrm{Rep}(H)$ 的是手性范畴 $\mathrm{KL}^c_G$。
3. **§3 局部量子朗兰兹**（3.1–3.17）。先给 Lurie 的猜想 3.2：$c$ 非负有理时 $\mathrm{Whit}^c(\mathrm{Gr}_G)\simeq \mathrm{KL}^{1/c}_{\check G}$（$c$ 无理时两边都退化为 [BFS] 的可因子化层，[Ga] 已证）。再提出主猜想：2-函子 $\Psi^{c,-1/c}_{G\to\check G}$ 由两条性质刻画——$\mathrm{Whit}(\mathcal C)\simeq\mathrm{KL}(\check{\mathcal C})$、$\mathrm{KL}(\mathcal C)\simeq\mathrm{Whit}(\check{\mathcal C})$。随后把它拆成三步（3.5–3.8）、给出几何侧的例子（3.9–3.11：$\mathrm{Fl}$、$D$-模、$\check I$-等变）、$W$-代数对偶（3.12–3.13）、以及"水平 $c$ 的 $G$-作用 $\leftrightarrow$ 水平 $-1/c$ 的 $\check G$-作用"的载体 $\mathrm M^{c,-1/c}_{G\to\check G}$（3.14）。3.15 的两个推论 (10)(11) 是后文整体化的关键工具；3.16–3.17 把 Harish-Chandra 双模解释成 $(\mathrm{Whit}\times\mathrm{Whit})$。
4. **§4 整体量子朗兰兹**（4.1–4.10）。曲线 $X$ 上：猜想 4.2（[Sto]）$\mathcal D^c(\mathrm{Bun}_G)$-mod $\simeq\mathcal D^{-1/c}(\mathrm{Bun}_{\check G})$-mod；局部化函子 $\mathrm{Loc}$ 与 Poincaré 级数函子 $\mathrm{Poinc}$；猜想 4.5 说这两个函子在猜想 3.2 下逐点交换；4.6–4.8 处理分歧点（$\mathrm{Bun}_{G,x}$、$G[[t]]$ 与 $I$ 的不变子范畴，回收 4.2）；4.9–4.10 是多点版本。
5. **§5 $c=0/\infty$ 处的局部对应**（5.1–5.9）。$c=\infty$：$\mathrm{Conn}_G(D^\times)$ 上的范畴、$\widehat{\mathfrak g}_\infty$-mod $=\mathrm{QCoh}(\mathrm{Conn}_G(D^\times))$、$\mathrm{KL}^\infty_G\simeq\mathrm{Rep}(G)$、猜想 5.3（弱不变子函子是 2-等价）、猜想 5.4（$\mathrm{LocSys}_G(D^\times)$ 上的范畴结构 $\Leftrightarrow$ $\mathrm{Rep}(\check G)$-模结构）、5.5 的四个已知等价（$W^\infty_\mathfrak g$、$\mathrm{Whit}^\infty(\mathrm{Gr})$、$\mathrm{Whit}^\infty(\mathrm{Fl})$、$\mathrm{Isom}$）。$c=0$：猜想 3.2 读作 $\mathrm{Whit}^0(\mathrm{Gr}_G)\simeq\mathrm{Rep}(\check G)$（成立），猜想 3.11 读作 [AB] 的定理，猜想 3.2 的 $c=\infty$ 读作 $\mathrm{KL}^0_G\simeq\mathrm{QCoh}(\mathrm{Op}^{\mathrm{unr}}_{\check G})$（[FG3] 定理）。5.7–5.8 是两条新的猜想（$\widehat{\mathfrak g}_0$-mod$^{\check I}$ 与 $\mathrm{Op}^{\mathrm{nilp.ram.}}$；Harish-Chandra 双模与 $\mathrm{Isom}$ 群胚）。5.9 说明 $c=0$ 时 $\mathrm{Whit}$ 不是 2-等价，要补 Arthur $\mathrm{SL}_2$。
6. **§6 $c=0/\infty$ 处的整体对应**（6.1–6.4）。$c=0$ 时猜想 4.2 化为经典几何朗兰兹（猜想 6.2），4.5 的交换图化为 Beilinson--Drinfeld 用 opers 构造 Hecke 特征层的定理；$0\leftrightarrow\infty$ 对换则预测：把左侧"Whittaker 系数"$\mathcal D$-模送到右侧的 tautological 凝聚层，这正是 [Ga] 的扭化 Whittaker 模型。6.3–6.4 把这一图象推广到分歧情形：$\mathrm{Whit}(\mathcal D^0(\mathrm{Bun}_{G,x}))\simeq \mathrm{QCoh}(\mathrm{LocSys}_{\check G}(X-x))$ 作为 $\mathrm{LocSys}_G(D^\times)$ 上的范畴（猜想 6.4）。

## 三、本版做了什么

1. **全文译注**：底本 11 页全译，无节译、无删节；段落号、猜想/定理号、公式号 (1)–(13) 全部沿用底本。
2. **页锚**：`\ysrc{n}` 在切口侧页边印浅色方括号数字 `[n]`，对应底本第 $n$ 页。
3. **译注与校勘**：
   - 脚注译注 4 条（$D_c$ 与左右水平、$\mathrm{KL}^c_G$ 取代 $\mathrm{Rep}(H)$ 的含义、(3.10) 指猜想、opers 一词）。
   - 独立【校勘】6 处：§2.6 底本括号误置（`$D_c(Gr_G -mod)$`）；§3.14 [Sto] 段脱 `there`；§4.7 脱 `-mod`；[FG1]/[FG2] 的 arXiv 号与底本标注疑互换；§5–§6 中 $G/\check G$ 侧看似不对称但自洽（照译不改）。
   - 独立【译注】1 处（§3.14 的 (8) 中两个 $\mathrm{Whit}$ 分别取哪个水平）。
4. **导读与译者说明**：`front/preface.tex`（背景、$\Psi$ 的两条性质、六节导读、预备知识、与 SY02-57 的互补关系）、`front/translator.tex`（七节，含 21 行术语表与校勘清单）。
5. **工程文件**：本 BRIEF、`build.bat`、`work/术语表.tsv`（44 条）。

## 四、技术要点（编译）

- 文档类：`ctexbook`，`[11pt,a4paper,UTF8,fontset=windows,openany,oneside]`。**必须 `oneside`**：`twoside` 下 `\chapter*` 的 `\cleardoublepage` 会在每章后插空白页。
- 节标题不用自动编号：`\mysection{1}{标题}`（= `\clearpage` + `\@makeschapterhead` + `\addcontentsline` + `\markboth`），`\mysection*` 版不另起页，只给第 1 节用——因为正文首页由 `\clearpage` + `\pagenumbering{arabic}` 已经开好，再清一次页会多出一张空白页。
- 定理类环境一律手写编号（`\begin{conj}{3.2}`），与底本一一对应；切勿改用自动编号。
- 交叉引用：`\eqref{eq:5}` 只用于公式 (1)–(13)；引用猜想/定理时直接写"猜想 3.10"，**不要**写成 `\eqref`（底本的 `(3.10)` 指的是猜想 3.10，不是公式 10，这是底本排版本身容易误读的地方）。
- 编译：`工程文件/build.bat`（`chcp 65001` → `cd ..\源码` → `xelatex` 三遍 → 复制到 `..\deliverable`）。

## 五、切片依据

| 片 | 底本页 | 内容 |
|---|---|---|
| `ch-a1-01.tex` | 1–2 | §1 全节，公式 (1)–(4) |
| `ch-a2-01.tex` | 2–3 | §2 全节，猜想 2.10、定理 2.13 |
| `ch-a3-01.tex` | 3–6 | §3 全节，公式 (5)–(11)，猜想 3.2/3.10/3.11/3.13/3.17 |
| `ch-a4-01.tex` | 6–8 | §4 全节，公式 (12)(13)，猜想 4.2/4.5/4.7/4.10 |
| `ch-a5-01.tex` | 8–10 | §5 全节，猜想 5.3/5.4/5.7/5.8 |
| `ch-a6-01.tex` | 10–11 | §6 全节，猜想 6.2/6.4，参考文献 |

## 六、不在本版范围内

- 九篇被引文献本身未译（[FG1][FG2] 是最直接的技术基础，建议作为下一步）。
- 底本不含证明；译本不补证明，只在译注中指出何处是定理、何处是猜想。
