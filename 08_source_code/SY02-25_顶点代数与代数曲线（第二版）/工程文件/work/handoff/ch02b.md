# ch02b → ch03 交接

## 1. 接缝（最重要）

**开头**：本块**没有** `\chapter`，第一行是 `\setcounter{section}{3}`，然后直接
`\section{仿射 Kac--Moody 代数及其顶点代数}\label{sec:2.4}`。合书时接在 ch02a 的
定理 2.3.12 之后即可，中间不要加任何标题。

**结尾**：本块末句完整，停在原书 p.46 末行：

> 重构定理 2.3.11 归功于 [FKRW]。

ch03 从第 3 章章首起，无需续接本块任何半截句。

## 2. ✅ 已解决：p.38 顶部的 2.3.13 已由本块补写

原书 **p.38 页首**有两段属 §2.3 的文字：

1. **2.3.13. Remark.**（"Heisenberg Fock 表示 π 的一个本质特征……"）；
2. 紧随其后的自然段（"The Reconstruction Theorem will be strengthened below in
   Theorem 4.4.1 in two ways: …"）。

初稿时这两段无人认领（ch02a 实际写到定理 2.3.12 就收尾了）。**Lead 已指派本块补写**
（m00493），现已写入 `chunks/ch02b.tex` 文件首端、`\section{仿射 Kac--Moody 代数…}`
之前，编号照原书 `\para{2.3.13}{注}`；编译后仍 8 页、error 0、missing char 0、Overfull 0。

注意：这两段在**书页上属 §2.3**，只是按 Lead 指示物理上放在 ch02b 块首。拼接后它们在
§2.4 标题之前，位置与原书一致，无需再调整。ch02a 那边**不必**再补，否则重复。


## 3. 已固定的记号（ch03 及以后请沿用）

| 记号 | 含义 | 本块写法 |
|---|---|---|
| `\KK`、`\OO` | $\C((t))$、$\C[[t]]$ | 脚本 K / O，勿写成 `\mathcal{K}` 以外的写法；p.42 起原书统改此记号 |
| `\fg`、`\fh`、`\fsl_n` | 单李代数、Cartan 子代数、$\mathfrak{sl}_n$ | 用宏；`\fsl_n` 已在 preamble 定义 |
| `L\fg` | 形式环路代数 $\fg((t))$ | `L` 正体紧贴 `\fg`，不写 `\mathcal{L}` |
| `\widehat{\fg}` | 仿射 Kac–Moody 代数 | `\widehat`，不用 `\hat` |
| `\fg[[t]]` | 正子代数 | 双中括号，不用 `\mathcal{O}` |
| `\fg[[t]]\oplus\C K` | 抛物子代数 | `\oplus`，`K` 与 `\C` 之间留细空 |
| `J^a_n`、`J_{a,n}` | 模式；对偶基的模式 | 上标 $a$ 为基指标，下标 $a$ 为对偶基指标，**不可混**（§2.5.10 全靠它缩并） |
| `J_a(z)` | 对偶基的场 | 与 `J^a(z)` 成对出现 |
| `h^\vee` | 对偶 Coxeter 数 | `\vee` 上标，不是 `h^*` |
| `\Vir` | Virasoro 代数 | 宏；`\Vir_c` 为真空模 |
| `\Der\KK`、`\Der\OO` | 导子李代数 | `\Der` 宏 |
| `D` vs `\DD` | 圆盘 $D=\Spec\C[[t]]$ / D-模的 $\mathcal{D}$ | **原书是两个不同字形**，别混用 |
| `\C_k`、`\C_c` | 一维模（水平 $k$ / 中心荷 $c$） | 下标分别为 $k$、$c$ |

## 4. `\term` 已用尽

本块对全书首现的术语只加 3 个：`\term{vacuum representation}{真空表示}`（p.39）、
`\term{defining representation}{定义表示}`（p.38）、`\term{Segal--Sugawara vector}{Segal--菅原向量}`（p.46）。
后续块对这三个词**不要再用 `\term`**。

**注意冲突**：`conformal vertex algebra 共形顶点代数` 的 glossary 行把首现记为 ch06a，
但它其实首现于本块 §2.5.8（原书 p.44 定义 2.5.8）。本块没加 `\term`（不越权改 glossary）。
若 ch06a 也未加，统稿时要补到本块。

## 5. 结构与体例（Lead 统稿请留意）

- 节编号：本块靠 `\setcounter{section}{3}` 从 §2.4 起。合书后若 ch02a 正常结束，这一行是
  幂等的；若哪天挪块，**别忘了它**。
- 编号公式：(2.4.1)–(2.4.6)、(2.5.1)–(2.5.7)，label 为 `eq:2.4.1` … `eq:2.5.7`。
  断言 label：`thm:2.4.5`（定理 2.4.5）、`thm:2.5.4`（引理 2.5.4）、`def:2.5.8`（定义 2.5.8）。
  图 label：`fig:2.4`、`fig:2.5`。节 label：`sec:2.4`、`sec:2.5`、`sec:2.6`。
- 图：两幅塔图用 `\begin{center}…tikzpicture…\captionof{figure}{…\srcpage{…}}…\end{center}`
  （**非浮动**，因为浮动版会把 itemize 从中间劈开，见交付报告 §4）。图号会排成「图 2.1」「图 2.2」。
- **图风格与 ch02a 不一致**：ch02a 的两幅图**不带 caption**（理由：原书无图号）。本块带。
  合书时请二选一：或给 ch02a 补图注，或去掉本块的 `\captionof`（改成图下小字行）。
- 公式编号与原书一致，未改动任何系数；三处原书笔误照排并加脚注（见 `ch02b-formula-fixes.tsv`）。

## 6. 编译

```
cd 源码
python tools/check_chunk.py ch02b
```

结果：error 0、undefined 0、missing char 0、Overfull 0、8 页。

## 7. 待 Lead 决策（本块未擅自改动）

1. **p.38 顶部 2.3.13 + 末段归属**（见 §2）——最要紧，否则成书缺内容。
2. **图风格统一**（见 §5）：ch02a 无图注、本块有图注，须统一。
3. **glossary**：追加 18 条新术语（清单见交付报告 §7）；把 `conformal vertex algebra`
   的首现块从 ch06a 改到 ch02b。
4. 本块末页（第 8 页）只有 §2.6 最后两行，是单块编译的版式落差；与 ch03 拼接后即消失，
   无需调排版。
