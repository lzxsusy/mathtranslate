# SY02-153 四维 $\CN=2$ 超对称场论的拓扑扭曲（Moore–Saxena–Singh）

G. W. Moore, V. Saxena, R. K. Singh, *Topological Twisting of 4d $\mathcal{N}=2$ Supersymmetric Field Theories*, arXiv:2411.14396v1（2024-11-21，97 页）。

- 成品：`成品/SY02-153_四维N=2超对称场论的拓扑扭曲（Moore-Saxena-Singh）.pdf`（92 页，3.71 万汉字）
- 源码：`源码/main.tex` + `chunks/ch01–ch16.tex` + `refs.tex` + `front/导读.tex` + `figures/`（2 张图取自 arXiv 源码原图）
- 资料卡：`资料卡/`（五件套：速览、概念、命题、条款索引、术语文献勘误）
- 工程记录：`工程文件/work/`（底本、逐页文本、全文、chunks.json、通读笔记、疑点清单、术语表、定义表、16 张译前契约、每块原文摘录）
- 构建：`cd 源码 && xelatex main.tex`（三遍，amsart + ctex/fandol）

## 口径

- **数学零改动**：原文 123 条自定义宏（`\CN \CS \CQ \CO \CF \IX \IT \n \mr \mf \s` 等）逐行移植进 `main.tex` 导言区，译文与原文可逐式对照；所有 `\label/\ref/\eqref/\cite` 键原样保留。
- **唯一一处刻意的字体改写**：原文 `\mr{\Lambda}`（sans 体的希腊大写 Λ）在 XeLaTeX + TU 编码下 lmsans 无该字形，会掉字；本译本写作 `\Lambda`（数学直立大写，视觉效果相同）。同类处理共 6 处（附录 A 1 处、附录 F 4 处、附录 C 1 处 `\mr{\IZ}`→`\IZ`）。详见 `资料卡/04-术语文献勘误.md`。
- **参考文献不译**：123 条保留英文原条目与原文的「作者-年份」标签（如 `[ACDP+15]`），由底本自带 `.bbl` 转换，编号与原文一致。底本因采用 `amsalpha` 风格而显示为作者缩写+年份，与正文 `\cite` 键一一对应。
- **公式排版**：原文 `claim` 用 mdframed 灰底，译文改为无底纹斜体段落；附录 A 的双层 `tabular` 长表改为 `longtable` + `p{}` + `\raggedright`，345 条符号一条不删。

## 质检记录

| 项 | 结果 |
| --- | --- |
| xelatex 三遍 | 0 error / 0 Overfull / 0 Underfull / 0 Missing character |
| `translate_kit.py gate` | 通过（通读笔记齐、疑点未解 0、术语 97 / 定义 17 已登记、16 张契约已审、通读早于落笔） |
| `translate_kit.py check` | 全部通过（黑名单 0、译注来源缺失 0、引用闭合、无残留标记） |
| 译注 | 52 条，密度 1.2 条/千字 |

## 与仓内其他译作的关系

Moore 本人的短综述《四维 $\CN=2$ 场论与物理数学》（SY03-02，arXiv:1211.2331）可作入门前篇；基础与 S-对偶可先读 SY02-04、SY02-03；类 $\CS$ 理论的物理背景对照 SY03-04、SY03-09。本文补上的是「把 $\CN=2$ 理论放到一般四维流形上还算不算拓扑理论」这一层。
