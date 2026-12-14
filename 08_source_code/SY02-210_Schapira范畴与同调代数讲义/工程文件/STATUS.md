# SY02-210 范畴与同调代数（Schapira）中译注本 —— STATUS

底本：Pierre Schapira, *Categories and Homological Algebra*,
`C:\Users\admin\Downloads\GL_待译_47\Z_基础补充\Schapira_Categories-and-Homological-Algebra.pdf`
（109 页；页首自署 “31/12/2020 updated 01/09/2021”）。

## 1. 底本文字层

**有文字层。** `pdfinfo` 报 109 页；`pdftotext` 输出非空（338 KB），正文可检索；
无需按页图识读。翻译时仅对若干公式/交换图用 PyMuPDF 渲染页面图核对上下标与箭头。

## 2. 进度

- **已译**：底本第 1--40 页，即封面、目录、引言（原书 p.5--6）、第 1 章（p.7--22）、
  第 2 章（p.23--39；p.40 原为空白页）。
- **未译**：底本第 41--109 页：
  - 第 3 章 加法范畴（p.41--52）
  - 第 4 章 阿贝尔范畴（p.53--82）
  - 第 5 章 局部化（p.83--90）
  - 第 6 章 三角范畴（p.91--98）
  - 第 7 章 导出范畴（p.99--108）
  - 参考文献（p.109）
- 本册为**节译**，正文页与章节连续编号；续译时按同样结构追加 `ch-03…` 等文件即可。

## 3. 数量统计

| 项目 | 数值 |
|---|---|
| 底本页数 | 109 |
| 已译底本页 | 1--40（正文 p.5--39） |
| 成品 PDF 页数 | 33（`成品/SY02-210_Schapira范畴与同调代数讲义_中译注本.pdf`） |
| 译块（chunk 源文件） | 7 个：`ch-00-intro`, `ch-01a/b/c`, `ch-02a/b/c`；另有 `front/translator.tex` |
| 一级标题 | 3（引言、第 1 章、第 2 章） |
| 小节 | 11（1.1--1.5，2.1--2.6） |
| 页锚 `\ysrc{}` | 36 个（覆盖 p.5--39；p.26 有两处起始锚） |
| 译者注 `\tn{}` | 4 条（滤过的、Yoneda 嵌入、左右伴随、滤过范畴条件） |
| 术语条数 | 70（`工程文件/glossary.tsv`） |

### 环境数：原文 vs 译文（已译范围 p.5--40）

| 环境 | 原文 | 译文 |
|---|---:|---:|
| 定理 Theorem | 2 | 2 |
| 命题 Proposition | 11 | 11 |
| 引理 Lemma | 1 | 1 |
| 推论 Corollary | 6 | 6 |
| 定义 Definition | 22 | 22 |
| 注 Remark | 4 | 4 |
| 例 Example(s) | 21（Example 11 + Examples 10） | 21 |
| 记号 Notation | 2 | 2 |
| 习题 Exercise | 18（1.1--1.6，2.1--2.12） | 18 |

说明：用 `^\s*(Proposition|Lemma|…)\s*\d+\.\d+\.` 统计原文行首标题时，命题会多出 1 条
（p.12 “Proposition 1.2.3 is visualized…”）、引理会多出 1 条（p.27 行首引用），
实为标题的分别为 11 与 1，与译文一致。

## 4. 编译

```
cd 源码
xelatex -interaction=nonstopmode main.tex   # 共三遍
```

- 三遍均 exit 0；第 3 遍日志：**0 error，0 Missing character**。
- 仅有少量 `Overfull \hbox`（约 1--2 行宽），不影响版式。
- 版式沿用骨架的 `\mysection`/`\ysrc`/`\tn` 机制；新增 `\mysub`（小节标题）、
  `exa`（例）、`nota`（记号）环境。未加载 `accents`，未用到 `\dot`。
- 页眉改为“范畴与同调代数（Schapira 2020/2021）”。

## 5. 疑点清单（原文本身及重排注意事项）

1. **公式重排的总风险**：原书由 LaTeX 排印，翻译据 PDF 文字层重排公式与上下标，
   并对定义、命题与主要公式渲染页面图抽查。仍可能有与底本细微不同的字形（例如原文
   用 `\mathcal C`，译本统一用宏 `\CC`；`Hom` 用 `\mathrm{Hom}`）。
2. **交换图**：均以 `tikz-cd` 重排，个别示意图做了简化：
   - p.24 乘积泛性质的“扇入”图只画了乘积及其投影图，$Y\to\prod X_i$ 的态射在正文说明；
   - p.16 函子态射的 2-胞腔示意（$\theta$ 在 $F_1,F_2$ 之间）图中略去 $\theta$，定义已说明；
   - 其余（Mor(C)、C_Z/C^Z、核与余核、纤维积等）均按原图重排。
3. **原文疑误（照录，未擅改）**：
   - (2.4.3) 第一个式子底本印作 $\operatorname{Coker}(W\Rightarrow X_0\times X_1)$，
     按上下文（余积、余核）疑应为 $X_0\sqcup X_1$；译文照录，读者注意。
   - 命题 2.5.5 证明末行 $\Hom_{\CC'^{\wedge}}(Y,\cdots)$ 照录。
   - p.37 例 2.6.11 原文称 “germ … at $0$” 而邻域记为 $x$，译文统一作“在 $x$ 处”。
   - p.13 式 (1.2.3) 与例 1.3.9 的记号（例 1.3.9 只有 (ii) 无 (i)）照录。
4. **原文 (2.3.1) 定义中** “$\beta(s)(x_j)=x_i$ for all $s\in\Hom_I(i,j)$”照录。
5. **术语**：原文 filtered 与 filtrant 混用，译本统一“滤过的”，并加注说明
   “有向的/滤子化的”等同义译法；`adjoint` 统一“伴随”，`homotopy` 统一“同伦”。
6. **底部页码**：\ysrc 锚点为底本 PDF 页码（与原书页眉页码一致）。

## 6. 复现与产物

- 源文件：`源码/main.tex`, `源码/preamble.tex`, `源码/front/translator.tex`,
  `源码/chunks/{ch-00-intro,ch-01a,ch-01b,ch-01c,ch-02a,ch-02b,ch-02c}.tex`
- 中间文本：`work/src.txt`（pdftotext 输出）
- 成品：`成品/SY02-210_Schapira范畴与同调代数讲义_中译注本.pdf`
- 术语表：`工程文件/glossary.tsv`（70 条，列为 术语/译名/首见页；首见页为底本页码）
