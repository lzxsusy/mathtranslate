# BRIEF —— SY02-75《Vafa–Witten 理论：不变量、Floer 同调、Higgs 丛、几何 Langlands 对应与范畴化》

## 一、项目身份

| 项 | 内容 |
|---|---|
| 编号 | SY02-75（主题域 SY02 几何朗兰兹） |
| 原名 | *Vafa–Witten Theory: Invariants, Floer Homologies, Higgs Bundles, a Geometric Langlands Correspondence, and Categorification* |
| 作者 | Meng-Chwan Tan（新加坡国立大学物理系） |
| 底本 | arXiv:2305.15948，2023-05-25，16 页；AMS Proc. Symp. Pure Math. 107（String Math 2022 会议录）版，正式出版信息以 AMS 为准 |
| 中译名 | 《Vafa–Witten 理论：不变量、Floer 同调、Higgs 丛、几何 Langlands 对应与范畴化》 |
| 权利状态 | 底本为作者自存 arXiv 预印本；正式版版权归 AMS。本库只发布译文、译注与工程文件，不发布原文 PDF/图版 |
| 语言 | 英文 → 简体中文 |
| 成品 | `deliverable/SY02-75_Vafa-Witten理论_译注本.pdf` |

## 二、这篇论文讲什么

一句话：**把 Vafa–Witten 理论（4d $\mathcal N=4$ 规范理论的拓扑扭曲）的配分函数，同时读成 Higgs 丛模空间上的 Gromov–Witten 不变量、三维边界上的 VW Floer 同调、VW 型 Atiyah–Floer 对应，以及参数 $q$ 为纯虚数的量子几何 Langlands 对应；$S$-对偶 $\tau\mapsto-1/(n_{\mathfrak g}\tau)$、$G\mapsto{}^LG$ 是所有这些对偶的同一条来源。**

七节的结构：

1. **§1** 写出 VW 方程（BPS 方程），给出新的 $\tau$-依赖四维不变量 $\mathcal Z_{\rm VW}=\sum_k a_k q^{m_k}$，其中 $a_k$ 是虚零维模空间上的虚拟零形式积分、$m_k$ 是 VW 数。
2. **§2** 在 $M_4=\Sigma\times C$ 上紧化到二维，得到靶为 Hitchin 模空间（复结构 $I$ 下即 Higgs 丛模空间）的 $\mathcal N=(4,4)$ A-模型；其配分函数就是 Higgs 丛的 GW 不变量，从而 $\mathcal Z_{\rm VW}=\mathcal Z_{\rm GW}$、$a_k=\tilde a_l$。
3. **§3** 在 $M_4=M_3\times\mathbb R^+$ 上取边界，把边界 VW 理论读成靶为复化联络空间 $\mathfrak A$、势为复 Chern–Simons 泛函的 SQM，得到赋值给 $M_3$ 的新 Floer 同调 $\mathrm{HF}^{\rm VW}_*$。
4. **§4** 对 $M_3$ 作 Heegaard 分裂，把 $\mathrm{HF}^{\rm VW}_*$ 与 Higgs 丛模空间里 Lagrangian 膜 $(L_0,L_1)$ 的 Floer 同调等同，得到 VW 型 Atiyah–Floer 对应；由此物理地证明并推广 Abouzaid–Manolescu 关于消失轮环层超上同调 $\mathrm{HP}^*(M_3)$ 的猜想。
5. **§5** 由 4d $S$-对偶推出 VW 不变量、GW 不变量、VW Floer 同调、Lagrangian Floer 同调与 $\mathrm{HP}^*$ 五个层面的 Langlands 对偶。
6. **§6** 把 $A$-膜范畴的同调镜像对称翻译成 $\mathcal D^c$-模的量子几何 Langlands 对应（$q$ 纯虚），并在 $\mathrm{Im}\,\tau\to\infty$ 的经典极限得到相干层范畴与临界扭曲 $D$-模的经典对应。
7. **§7** 用「压平一个方向、把它终结在边界上」实现范畴化：数 → 向量空间 → 1-范畴 → 2-范畴 → 3-范畴，并把上述所有对偶汇成一张交换图（图 3）。

## 三、本版做了什么

1. **全文译注**：摘要 + §1–§7 + 参考文献条目全译，无节译、无删节；节号、公式编号（按节编号，如 (2.17)）、图号与原文一致。
2. **译注与校勘**：正文脚注式译注若干条（带 `[来源：…]` 或「译者按」），另设【校勘】标记原文笔误（如 §1 脚注 "differentio-geometric"）。
3. **图**：图 1、图 2 用作者源文件转出的 PDF 直接排版；图 3（八层对偶网）按原文 tikz-cd 重绘，节点与箭头标签一一对应。
4. **导读与译者说明**：`front/preface.tex`（内容提要）、`front/translator.tex`（底本、编号、术语表、与仓库主线的关系）。

## 四、编译

- `ctexbook`，`fontset=windows`，`oneside`；`xelatex` 三遍。
- 本机中文长路径会让 MiKTeX 报 `Path too long.`，编译在短路径 `C:\tmp\sy75` 进行，成品复制回 `deliverable/`。
- 图 1/2 已由作者包内 `*-eps-converted-to.pdf` 提供，避免 xelatex 读 eps。

## 五、不在本版范围内

- 不补底本没有的证明；作者标为「物理推导」的地方，译文照译，不升级为定理。
- 不把 arXiv 版与 AMS 正式版做逐字校勘（正式版出版后另立校订任务）。
- 不评价文中猜想的数学严格性；译注只解释术语与论证跳步。
