# ch10a 交接单

**状态**：完成（待合册复核）
**范围**：第 10 章开头，原书 pp.167–175（底本 PDF p-179–p-187）＝§10.1、§10.2、§10.3
**块边界**：起于 `\chapter{共形块 II}\label{ch:10}`（含 p.167 章导语），止于 p.175 末句「……实现了 $\mathcal V^*_x$ 与 $C(X,x,V)$。」§10.3 在本块内收尾；下一块 ch10b 自 p.176 接续，不要再重复章标题与 §10.1–§10.3。

## 交付物

| 文件 | 内容 |
| --- | --- |
| `源码/chunks/ch10a.tex` | 章首＋§10.1–§10.3，311 行；11 条 `\tag` 编号公式（(10.2.1)、(10.3.1)–(10.3.10)）、2 幅 TikZ 示意图、1 个 `tikzcd` 交换图、5 条 `\zhnote` |
| `工程文件/block-reports/ch10a-report.md` | 结构对照、公式核对清单（27 条）、译注清单、新增术语（14 条）、疑点 |
| `工程文件/block-reports/ch10a-formula-fixes.tsv` | 仅 2 行核对备查；本块无原文公式笔误 |
| `工程文件/work/handoff/ch10a.md` | 本文件 |

## 自检结果

```
tools/check_chunk.py ch10a
error 0 | undefined 0 | missing char 0 | Overfull 0
Underfull 1（末页短行，不处理）
```

- 页数：脚本的页数正则被折行路径破坏，显示「?」；以 PyMuPDF 读 `_build/ch10a/check_ch10a.pdf` 得 **8 页**。
- 逐页目视（100 dpi 渲染 8 页）：两幅 TikZ 图（p.167 曲线＋插入点；p.173 $Z$ 的形式邻域）位置、引线与尺寸正常；5 条脚注均落在被注段落所在页；无溢出、无缺字、无公式越界。
- `undefined 0`：本块内部 `\eqref`/`\ref` 全部有目标，跨章引用一律直书编号（见下）。
- label：`ch:10`、`sec:10.1`–`sec:10.3`、`thm:10.1.1`、`thm:10.1.6`、`thm:10.2.1`、`thm:10.2.2`、`thm:10.3.1`–`thm:10.3.4`、`eq:10.2.1`、`eq:10.3.1`–`eq:10.3.10`。两幅图无图注、无 `fig:` label（原书该二图亦无编号图注）。

## 合册注意

1. `main.tex` 未改；`\chapter` 只出现一次（本章有续块 ch10b，章标题归本块，ch10b 不得再写 `\chapter`）。
2. 跨块引用全部写成原书编号文本，不用 `\ref`：定理 7.3.2、命题 7.3.4、定理 7.3.7、定义 7.1.1、定义 7.1.5、定理 7.1.6、§7.3.8、§7.3.9、§7.3.11、引理 3.4.5、定理 4.5.1、§9.2.5、§9.5.3、注 9.3.10、§19.6.5、§20.2.4、第 14 章、第 17 章、§A.2.3。本块内部用 `\eqref`/`\ref`。
3. **记号四条铁律**（合册后不可被全局替换破坏）：
   - 顶点代数用 `V`、`W`、`M`（斜体），向量丛一律花体 `\mathcal V`、`\mathcal W`、`\mathcal M`、`\mathcal P`；文字层的直立体是 OCR 丢花体，不可照抄。
   - 扭用上标：`\mathcal M^{\mathcal P}`、`\mathcal M^{\mathcal P,\phi}_{(x,\tau)}`、`(\mathcal V^{\mathcal P})^*`；截面 `\mathcal Y^{\mathcal P}_{M,x}`、`\mathcal Y^{\mathcal P,\phi}_{M,(x,\tau)}`。`\mathcal P` 与 `\widehat{\mathcal P}` 不可混（前者主 $G$-丛，后者 $\Aut\OO\ltimes G(\OO)$-丛）。
   - $n$ 重外积用 `\boxtimes`：`\mathcal V^{\boxtimes n}`、`(\mathcal V\boxtimes\mathcal V)^*(\infty\Delta)`；不要写成 `\otimes`。
   - `\mathring{X}^n=X^n\setminus\Delta`（X 上加小圈）；`\widehat Z` 是形式完备化，与 `Z` 区分；`\OO_{X^n}(\infty\Delta)` 是层，`\OO_X` 是结构层。
4. 特殊写法：
   - 层截面的水平性用 `\Gamma_\nabla`，与联络交换的同态用 `\Hom_{D_x^n,\nabla}(\cdots,\cdots)`、`\Hom_{X^n,\nabla}(\cdots,\cdots)`（下标带 $\nabla$，原书如此）。
   - 两幅示意图用 `\begin{center}…\begin{tikzpicture}…\end{tikzpicture}\par\smallskip{\small\srcpage{167}}\end{center}` 的写法（同 ch01/ch02a），不加 `\caption`；`\zhnote` 不可紧贴 `\end{center}`（会单独占行），应挂在图前/图后段落的句末。
   - 末条 `\zhnote` 已从 `\end{center}` 之后移到「使得有交换图」句末，ch10b 勿改回。
5. 待统一（全库层面）：modification 本块译「修正」（B 级），若后块（如 §20.2 手征代数）另有定名，需回改本块 1 处；「投射极限」沿用 ch07 §7.3，未采「投影极限」。
