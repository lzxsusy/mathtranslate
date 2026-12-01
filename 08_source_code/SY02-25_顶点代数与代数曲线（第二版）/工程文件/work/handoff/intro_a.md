# intro_a → intro_b 交接

## 1. 接缝（最重要）

本块按原书页面截断，**末句未完**。文件末尾原样停在这里（`源码\chunks\intro_a.tex` 倒数第二段）：

> 一般说来，共形块空间可以看作附着于某个顶点代数的带点代数曲线的不变量。例如，对仿射代数 $\widehat{\fg}$，对应于曲线 $X$ 且带一个 $\widehat{\fg}$ 的可积表示插入的共形块空间，可以等同于

对应原书 p.5 末行 "… may be identified with"，续文在 p.6。

**intro_b 的第一句必须把这个句子补完**（宾语在 p.6 原文里），不得另起一段、不得重复「一般说来……可以等同于」这一截。建议直接写补语（例如「……的某空间」），句号由 intro_b 补。Lead 合书时把两文件首尾相接即可，中间不要插空行以外的内容。

## 2. 已固定的记号（intro_b 请沿用，勿换写法）

| 记号 | 含义 | 本块写法 |
|---|---|---|
| `A_{(n)}`、`J^a_{(n)}` | 顶点算子的模式 | 下标带**圆括号**（原书如此），不要写成 `A_n` |
| `\mathcal{V}` / `V` | 丛 / 向量空间 | 脚本与正体严格区分 |
| `\mathcal{Y}_x`、`\mathcal{Y}_x^\vee` | 内蕴截面及其对偶映射 | 脚本 𝒴，不是 `Y` |
| `\fg_{out}(x)` | `X\setminus x` 上 `\fg` 值正则函数李代数 | 下标 `out` 正体 |
| `\Aut\OO`、`\Aut_X` | 形式坐标的自同构群 / 其丛 | `\Aut` 宏 + `\OO` |
| `D_x^\times=\Spec\KK_x` | 去心圆盘 | `\times` 上标，不用 `*` |
| `\widehat{\fg}`、`\widehat{\fg}_x` | 仿射 Kac–Moody 代数及「附着于 x」者 | `\widehat`，不用 `\hat` |
| `\mathcal{M}_x` | `\widehat{\fg}_x`-模 | 脚本 M |
| `V^\vee` | 反变模（contragredient） | 新定译名「反变模」，见 glossary |

句式基调：中文短句、术语后不再夹英文、数学符号一律走宏（`\gg`、`\otimes`、`\setminus`、`\langle\rangle`），Kac–Moody 等连字符用 ASCII `--`（实测 fandol 下不缺字）。

## 3. `\term` 已用尽

本块只在**全书正文首次出现处**加了 2 个：`\term{vertex operator}{顶点算子}`、`\term{vertex algebra}{顶点代数}`（原书 p.1）。`intro_b` 及其他块对这两个词**不要再用 `\term`**；若 `ch01` 已加，请删 `ch01` 的。

## 4. 跨块 label 需求（本块已引用，待各块建立）

`ch:1`、`ch:5`、`ch:6`、`ch:9`、`ch:10`、`sec:10.4`、`sec:18.4`、`sec:18.5`、`sec:20.5`

单块编译时 9 处 undefined 属预期。**若某块最终不建这些 label，合书里会是「??」**——请 Lead 在合书前跑一遍全书编译确认；实在没有的，可把该处改成字面「§ 18.5」，但需全库统一。

## 5. 结构与体例

- 章标题 `\chapter{导论}\label{ch:intro}` 由 Lead 预置，本块保留未动。
- 导论内部小标题用 `\section*`（4 个：历史与动机 / 什么是顶点代数？/ 坐标无关性 / 共形块与余不变量），`intro_b` 请用同一层级 `\section*`。
- 译注 3 条，均在 `\zhnote`，带 `[来源：…]`；其中 1 条是 p.5 商式分母 `\mathcal{M}` 的 `【原文如此】`。
- 自然段与原书 1:1 对应（p.1 4 段、p.2 5 段、p.3 5 段、p.4 4 段、p.5 9 段，共 27 段）。注意 p.5 首个段落的中文是「描述相应的线性映射 [行间式] 要容易一些，它由公式…定义」：原书这句话被行间式打断，且「It is easier…」另起一段，`intro_b` 续接时不要与之合成一段。
- 公式编号照原书：`\tag{0.0.1}`、`\tag{0.0.2}`，label 为 `eq:0.0.1`、`eq:0.0.2`，`intro_b` 续用 `eq:0.0.3` 起的编号。

## 6. 编译

```
cd 源码
python tools/check_chunk.py intro_a
```

结果：error 0、missing char 0、Overfull 0、4 页、undefined 9。

## 7. 待 Lead 决策（本块未擅自改动）

1. `\chapter{导论}` 若在 `\mainmatter` 下编号，会显示「第 1 章 导论」并使后续章号整体 +1，与 `\label{ch:1}`（顶点代数的定义）冲突。建议放 `\frontmatter`，或用 `\chapter*` + 手工目录项。
2. 本块末段落差较大（末页只排到约 2/3 高），因句子在 p.5 页脚被截断所致；与 intro_b 拼接后即消失，无需调排版。
