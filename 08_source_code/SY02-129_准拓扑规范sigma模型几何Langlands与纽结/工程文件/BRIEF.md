# SY02-129 派工书（BRIEF）

## 底本

- 作者：Meng-Chwan Tan
- 题名：*A Quasi-Topological Gauged Sigma Model, Its Chiral Algebra And Knot Invariants*
- 来源：arXiv:2408.13879 [hep-th]
- 页数：164 页；正文 p3–p156，参考文献 p157–p164
- 底本 PDF：`工程文件/work/底本.pdf`；逐页文本：`工程文件/work/pages/`；全文：`工程文件/work/fulltext.txt`

## 分块

18 块，页界见 `工程文件/work/chunks.json`（裸数组），源块 `src_chunks/chNN.src.tex`。

| 块 | 页 | 主题 |
| --- | --- | --- |
| ch01 | 3–12 | 引言；准拓扑规范 sigma 模型及其手征代数 |
| ch02 | 12–21 | 上同调 $H^*_\epsilon$ 的一般性质与不变量 $I$ |
| ch03 | 21–28 | 上同调的分类：$\mathfrak p^5$ 情形与局部化 |
| ch04 | 28–37 | 非 Abel 超群 $T(2,2,2)$ 的全反全纯变形 |
| ch05 | 37–45 | 超荷变形与 $Q^{top}_\epsilon$ |
| ch06 | 45–55 | $N=4$ SYM 的超荷与 $Q_\epsilon$ |
| ch07 | 55–62 | 手征环的定义与 $N=2$ $SU(n)$ 计算 |
| ch08 | 62–71 | TCDO 的构造与关键性质 |
| ch09 | 71–78 | 手征环的进一步性质 |
| ch10 | 78–89 | TCDO 与手征环的同构 |
| ch11 | 89–97 | 手征环的计算续 |
| ch12 | 97–106 | 几何 Langlands 对应 |
| ch13 | 106–115 | 扭结不变量 |
| ch14 | 115–125 | 行间算符与真空模空间 |
| ch15 | 125–134 | 手征代数 |
| ch16 | 134–142 | 手征代数与 $Q$ 的关系 |
| ch17 | 142–152 | 手征代数与 $Q$ 的进一步讨论 |
| ch18 | 152–157 | 总结与展望 |

## 规范

`工程文件/work/翻译规范.md`（含末尾「排版红线」）为唯一规范；`通读笔记.md` 先于落笔；`glossary.tsv` 48 条术语、`definitions.tsv` 13 条定义；`疑点清单.tsv` 7 条全部结案；18 块契约均「已审」。

## 质检

- `xelatex -interaction=nonstopmode` 连续三遍：0 error / 0 Overfull / 0 Underfull / 0 Missing character
- `translate_kit.py gate` 与 `check` 全过
- 正文汉字 74,391；成品 114 页
