# 编译报告（SY01-37）

日期：2026-12-07
引擎：XeLaTeX（MiKTeX），`ctexart` + `fontset=fandol`
命令：在 `源码/` 下连续执行两遍 `xelatex -interaction=nonstopmode main.tex`（第二遍用于目录/引用/页码稳定）。

## 一、最终结果

| 指标 | 结果 |
|---|---|
| 退出码 | 0 |
| PDF 页数 | **61** |
| `!` 错误 | **0** |
| Overfull \hbox | **0** |
| Underfull \hbox | 3（badness 2799 / 10000 / 5893，均为段落伸缩小问题，不影响版面） |
| Undefined references / citations | **0** |
| Missing character | **0** |
| 重复书签 | 0 |
| 目录条目 | 59 |

## 二、合稿期修过的问题

| # | 问题 | 处理 |
|---|---|---|
| 1 | `\insfigscaled` 以 `\medskip\noindent` 开头，紧跟正文时被当作同段内联 minipage，图冲出右边界（290pt、144pt Overfull） | 定义改为 `\par\medskip\noindent`，图另起段 |
| 2 | 旧版 `siunitx.sty` 与 `\num` 的复数写法冲突（`Invalid number` / `\bar` 未定义） | 删除 `\usepackage{siunitx}`，改 `\newcommand{\num}[1]{#1}`；表列 `S[...]`→`c`；25 处 `\num{a+bi E-3}` 改为 `\num{a+bi}\times10^{-3}` |
| 3 | `\tr`、`\tt`、`\te` 被误当宏使用（原文是斜体 $r,t,e$） | 改回 `r(`、`t =`、`e =` |
| 4 | ch07 opers 对照表 4.79pt Overfull | 表前 `\setlength{\tabcolsep}{4pt}` |
| 5 | `\autoref` 显示英文 Figure/Section | 补 `\figureautorefname` 等 7 个中文名 |
| 6 | `\input{refs_bbl}` 缺文件 | 由 `refs.bbl` 复制为 `refs_bbl.tex`（85 条，自带 `thebibliography`） |
| 7 | `blkarray` 未使用但缺包 | 删除 `\usepackage{blkarray}` |
| 8 | 数学环境内的 `\text{ for }` 未译（5 处） | 统一改为 `\text{ 当 }`（ch02×2、ch04×2、ch06b×1） |

## 三、结构核对

- 编号公式 **146** 条：§1 8、§2 22、§3 9、§4 32、§5 7、§6 51、§7 5、A 12；末式为 (7.5)、(A.12)。
- 图 **21** 幅，编号 1–21 连续；源文件与 `figures/` 一一对应。
- `\label` 110 个，`\ref`/`\eqref`/`\autoref` 全部可解析（0 undefined）。
- 参考文献 85 条，正文引用编号与原文一致。
- 脚注 35 条，编号随原文。

## 四、版面抽检

| 页 | 内容 | 结果 |
|---|---|---|
| 1 | 标题页+摘要 | 标题、英文题名、作者单位、原文信息、摘要、关键词均正常 |
| 14 | (2.13) 与 \underbrace | 可读；下括注略挤，无溢出 |
| 40 | 图 14 与 §6.7 正文 | 图不再与正文重叠，图注完整 |
| 47 | §7 开头 + opers 对照表 | 4 列均在版心内 |
| 61 | 参考文献末页 | 正常结束 |

> 说明：临时编译文件（`*.aux`、`*.log`、`*.out`、`build*.out`、`_*test*`、`tmp_test*`）已清理；`源码/main.pdf` 仅作构建产物，交付以 `成品/` 为准。
