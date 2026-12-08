# SY02-58 译员工单（WORKER）

工程根：`C:/Users/admin/Desktop/数译发布/wt_sy0258/08_source_code/SY02-58_几何Langlands笔记Ran空间上的范畴`
你只负责一节：`源码/chunks/sNN.tex` 与 `工程文件/reports/sNN.md`。**不要动别的文件**（preamble、macros、main、refs、sections.json、glossary 都是共享的）。

## 0. 开工必读（按顺序）

1. `工程文件/STYLE_GUIDE.md` —— 体例，硬约束。
2. `工程文件/work/STRUCTURE.md` —— 你这一节的页锚、`\ssec`/`\sssec` 数、条目环境序列、编号公式位置。**结构以此为准。**
3. `工程文件/work/glossary.tsv` —— 冻结术语表，照用。
4. `工程文件/work/src/sNN.tex` —— 你这一节的英文文字层（已按底本页分段，页与页之间有 `% ==== 底本第 N 页 ====`）。
   它只有英文措辞可信；**公式全是乱序的，必须看页图**。
5. `工程文件/work/pages/pNN.png` —— 底本页图（150dpi，1275×1650）。用 read_image 看。**公式以此为准。**

## 1. 写作要求

- **全译**：不许留英文段落（人名、术语名、文献代号除外）。判据：`check_sections.py` 会抓「疑似未译段落」。
- 公式逐符号重建（页图为唯一依据）。拿不准的个别符号，按数学常识取最合理者，并在 `reports/sNN.md` 记「存疑」。
- 编号：普通编号段落用 `\sssec{}`；定理/命题/引理/推论/引理-构造用对应环境；无编号 Remark 用 `\begin{rem}`。
  条目环境与 `\sssec` 共用计数器，**不要手写编号**，也不要遗漏任何一个编号段落（会整体错号）。
- 页锚：每页正文开始处放 `\srcpage{页码}`，顺序单调、覆盖本节全部页、不重复。
- 编号公式：只有 STRUCTURE.md 里列的 (2.1)(2.2)(4.1)–(4.5)(5.1) 用 `\begin{equation}…\end{equation}`，且必须依次是本节第 1、2…个带编号公式；其余展示公式用 `\[…\]`。
- 禁用 `\ref \eqref \label \cite \pageref \autoref`。
- 不新增宏、不新增宏包；用 `macros.tex` 里已有的记号或原样 LaTeX。
- 译注 `\yizhu{类别：…}` 每节 ≤4 处，四类见 STYLE_GUIDE。

## 2. 文件骨架（照此形状写）

```tex
\section{D($\Bun_B^{rat}$) 的 Ran 版本}
\srcpage{5}
本节我们说明用 Ran 空间构造范畴 $D(\Bun_B^{rat})$ 的两种变体……

\ssec{$\Bun_B$ 的极化版本}
\srcpage{5}
考虑定义在 $\Ran_X$ 上的如下归纳叠 $\Bun_B^{polar}$：对有限集 $I$，……

\sssec{}
我们定义……

\begin{prop}
该函子是等价。
\end{prop}
\begin{proof}
事实上，更强的断言成立。……
\end{proof}
```

## 3. 自检（必须全绿才交付）

```bash
cd "C:/Users/admin/Desktop/数译发布/wt_sy0258/08_source_code/SY02-58_几何Langlands笔记Ran空间上的范畴"
PYTHONUTF8=1 python 工程文件/tools/compile_section.py sNN        # 必须 0 error
PYTHONUTF8=1 python 工程文件/tools/check_sections.py sNN --verbose # 必须 PASS
```
（`check_terms.py` 要等六节齐了才跑，你不用管；但术语要照表用。）

## 4. 交付物

- `源码/chunks/sNN.tex`（完整译文，可编译）
- `工程文件/reports/sNN.md`，内容：
  1. 结构核对表：页锚 → 起止内容；编号段落清单；条目清单与编号；
  2. 译注清单（位置 + 类别 + 一句内容）；
  3. 新增术语表（英文 / 采用译名 / 理由）；
  4. 存疑与遗留（页码 + 具体问题），没有就写「无」；
  5. 自检结果（两条命令的输出摘要）。

## 5. 交回

在你的最终回复里只报三行：`sNN 完成；X 页 / Y 个编号段落 / Z 个条目；compile_section 0 error，check_sections PASS`，
再附一行存疑条数。不要贴译文全文。
