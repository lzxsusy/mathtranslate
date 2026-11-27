# s02 Bruhat–Tits 树（pp.2–5）译稿报告

- 译文：`源码/sections/s02-bruhat-tits.tex`（169 行，首行 `% s02 —— 底本第 2 节（pp.2–5）`）
- 底本：`工程文件/work/原文/s02_p02-05.txt`（1239 英文词）+ `工程文件/work/pages/p002.png`–`p005.png`（公式、上下标逐页对图核对）
- 规模：1940 汉字（含脚注、图注，不含注释行）；1940/1239 = 1.57，高于 §1 的 1.28（1271 字/996 词），逐句对应、无删节

## ① 论证要点

1. **先搭语言**：完备离散赋值域 $K$、赋值 $v$、整数环 $\cO_K$、极大理想 $\mathfrak m$、素元 $\pi$、$q=|\cO_K/\mathfrak m|$；范数 $|x|_c=c^{v(x)}$ 非 Archimedes，命题 2.1 把单位球 $\{|x|_c\le1\}$ 识别为 $K$ 的相伴整数环（取 $c=1/q$）。例 2.2（$\QQ_2$ 与以 2 为底的 Laurent 级数）、例 2.3（$\FF_p((t))$）给直觉。
2. **顶点**：$K^2$ 中的格（定义 2.4：$\cO_K$-子模且 $\Lambda\otimes_{\cO_K}K=K^2$），格空间 $\cong GL_2(K)/GL_2(\cO_K)$；模去 $\pi$ 的幂得顶点集 $PGL_2(K)/PGL_2(\cO_K)$。
3. **代数核心**：定理 2.5（主除子定理）——两格的基只差对角伸缩 $\pi^m,\pi^n$；由此定义边（$|m-n|=1$，等价地 $L_2\supsetneq L_1'\supsetneq\pi L_2$），并用脚注说明良定义。
4. **连通与树**：命题 2.6 用主除子定理把任意两格沿一条「公寓」串起来（连通）；命题 2.7 把任意简单链搬到标准轴 $\cO_K e_1+\cO_K e_2\supsetneq\pi(\cdots)\supsetneq\cdots$，推论 2.8 断言无圈，故 $G$ 是树。证明梗概里处理了「无穷多次共轭」的收敛性（$g_i=\begin{pmatrix}1&x_i\\0&1\end{pmatrix}$，$x_i\in\mathfrak m^i$）。
5. **回到表示论**：$SL_2$ 作用保 $m-n$ 奇偶 $\Rightarrow$ 二部树（对应 $PGL_2$ 仿射 Grassmann 簇有两个连通分支）；$PSL_2$ 双陪集 $\leftrightarrow$ 最高权；树上 Hecke 算子 $T_nf(v)=\frac1n\sum_{|w-v|=n}f(w)$；定理 2.9（经典 Satake）收尾，几何 Satake 是其范畴化类比。

## ② 新增术语表

| english | 中文 | 依据 |
| --- | --- | --- |
| complete field | 完备域 | 通用 |
| associated ring of integers | 相伴整数环 | 底本文义（"This ring is called…"） |
| uniformizer | 素元 | glossary（冻结） |
| lattice | 格 | glossary（冻结） |
| apartment | 公寓 | Serre《Trees》的建筑术 apartment；译文夹注英文 |
| chain / simple chain | 链 / 简单链 | 底本脚注 6 的舞步说明 |
| rescaling | 伸缩 | 底本文义（$L_1=\pi^\ell L_2$） |
| bipartite tree | 二部树 | 通用 |
| Smith normal form | Smith 标准形 | 通用代数（译注 3） |
| highest weight | 最高权 | 通用 |
| dominant coweight | 支配余权 | 译注 9（Cartan 分解） |
| Kottwitz parameter | Kottwitz 参数 | 译注 8（Kottwitz 1984） |
| representation ring | 表示环 | 通用 |

## ③ 底本笔误

1. **p.3 第 1 段末（Q04）**：原文 "Let $\pi$ be a uniformizer, i.e. a generator of $\mathfrak p$." —— 同段刚把唯一极大理想记为 $\mathfrak m$，$\mathfrak p$ 应为 $\mathfrak m$（图版亦为粗体 p，判定为排印错）。处理：译作「即 $\mathfrak m$ 的一个生成元」，不另加注。
2. **p.3 末段**：原文 "PGL$_2(K)$.PGL$_2(\cO_K)$" —— 句点应为斜杠（等价类空间）。处理：译作 $PGL_2(K)/PGL_2(\cO_K)$。
3. **p.4 命题 2.6 证明**：原文 "$\{\pi^m e,\pi^m f\}$ is a basis for $L_2$" —— 第二个指数按定理 2.5 应为 $n$。处理：译作 $\{\pi^m e,\pi^n f\}$。
4. **p.4 命题 2.6 证明**：原文 "there's an edge from $L_2$ to $\cO_K\cdot\pi^{m-n}e+\cO_K\cdot f$" —— 该格与 $L_2$ 只差一个 $\pi$ 的幂，是同一顶点；相邻条件要求指数差 1，应为 $\pi^{m-n-1}$（把较小的指数 $n$ 加一）。处理：译文订正为 $\pi^{m-n-1}$，并加译注 5 说明。
5. **p.4 命题 2.7 证明首句**：原文 "there's a $g\in GL_2(K)$ such that $g_0L_0$ is the starting vertex … So $g_0$ is our candidate." —— $g$ 与 $g_0$ 混用。处理：译作 $g_0\in GL_2(K)$。

## ④ 译注清单

| 位置 | 类型 | 一句话理由 |
| --- | --- | --- |
| 定理 2.5 句末（脚注 3） | `\yizhu`，源 Serre, *Trees*, §II.1 | 底本只陈述不给证明，且 Q05 追问 $m\le n$ 的约；补标准形（可设 $m\le n$，模顶点可化到 $0\le m\le n$）与 Smith 标准形思路 |
| 命题 2.6 证明中（脚注 5） | `\yizhuw` | 交代底本 $\pi^{m-n}$ 与相邻条件差一：该格与 $L_2$ 只差一个 $\pi$ 的幂，是同一顶点 |
| 「两个连通分支」后（脚注 8） | `\yizhuw` | 把树上的奇偶与 $PGL_2$ 仿射 Grassmann 簇的连通分支（Kottwitz 参数）对应，否则只是一句联想 |
| 双陪集空间后（脚注 9） | `\yizhuw` | 说明 Cartan 分解与「最高权」的对应，否则「已经很 Langlands」落不了地 |

原文脚注（底本 3–7）全部用 `\ofn{}` 译出，位置与底本一致。

## ⑤ 存疑

0 条。

- Q04 已按清单处理（$\pi$ 生成 $\mathfrak m$），已入 ③-1。
- Q05 已按「译注给标准形与证明思路」处理，见 ④-1。
- Q06 照原文取 $c=1/q$，未改。

## ⑥ 自检结果

- `python 工程文件/tools/check_section.py s02` → `[s02] OK (no ! errors)`；XeLaTeX 日志中 Overfull/Underfull = 0。
- 页锚：`\srcpage{2}`（§2 标题下一句前）、`\srcpage{3}`（p.3 正文起）、`\srcpageinl{4}`（「把 $L_1$ 的一组基送到 $L_2$ 的一组基；」之后，边定义处）、`\srcpage{5}`（图前），各一次。
- 编号条目 9 条齐全且与底本一致：2.1 命题、2.2 例、2.3 例、2.4 定义、2.5 定理、2.6 命题、2.7 命题、2.8 推论、2.9 定理；两处无编号 Remark 以「**注.**」段落呈现（preamble 的 `remark` 环境带号，故不用）。
- 图：TikZ 手绘，根为黑点、度 $q+1=4$；4 个白点各引 3 条边到黑点（三层），黑白二部；图注注明「据底本 Figure 1 重绘；原图取自 tex.stackexchange.com/a/135764」。
- 字数：1940 汉字／底本 1239 英文词 = 1.57（§1 为 1.28），未注水、未删节；按 lead 校准，5000–6500 目标作废。
- 定理 2.9 底本只有陈述、无证明（原文紧接「几何 Satake 定理是范畴化类比」一段），故译文亦不补证明。
