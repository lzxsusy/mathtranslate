# SY02-215 BRIEF — 膜弯曲与单极子模空间（Moore–Royston–Van den Bleeken）

## 交付物
| 项 | 路径 |
| --- | --- |
| 成品 | `成品/SY02-215_膜弯曲与单极子模空间.pdf`（43 页） |
| 源码 | `源码/main.tex`、`源码/chunks/sample.tex + ch01–ch09.tex`、`源码/refs.tex`、`源码/front/导读.tex` |
| 图件 | `源码/figures/`（17 个 PDF，对应图 1–15；fig10、fig12 各由 a/b 两文件叠放），直接取自 arXiv 源码包 |
| 资料卡 | `资料卡/00-速览.md`、`01-概念.tsv`（22 条）、`02-命题.tsv`（12 条）、`03-条款索引.md`、`04-术语文献勘误.md` |
| 工程记录 | `工程文件/work/{通读笔记.md,疑点清单.tsv,glossary.tsv,definitions.tsv,chunks.json,contracts/,handoff/,arxiv_src/,check_report.md}` |
| 发表元数据 | `03_translations_meta/SY02-215/投稿信息.md` |

## 底本
Gregory W. Moore, Andrew B. Royston, Dieter Van den Bleeken, *Brane bending and monopole moduli*, arXiv:1404.7158v2 [hep-th]（2016-01-09），MIFPA-14-14，为投稿 JHEP 准备；50 页（正文 46 页 + 参考文献 46 条）。`工程文件/work/底本.pdf` 为 arXiv PDF。

## 方法
1. 直接使用 arXiv LaTeX 源码（`work/arxiv_src/MRVdimP2_v2.tex` + `.bbl`，UTF-8/ASCII 无需转码）；公式、编号、图号、脚注、文献键一律照源码。
2. 版面沿用仓库派工标准：amsart 11pt + ctex（fontset=fandol）+ \ysrc 页锚（底本 PDF 页）+ \zhnote 蓝色译注；节标题加粗居中；目录单独起页（tocdepth=2，含小节）。
3. 作者宏原样保留（含 \gm、\fMM、\tHooft 及 \a\b\d\t\S 等单字母宏）；bbm 黑板体以 AMS \mathbb 等价替代（Type3 位图无法嵌入 xelatex，已验证 0 Missing character）。
4. 环境坑：xelatex+ctex(fandol) 下，若全文首个数学式出现在 \small/\footnotesize 语境（amsart 摘要、脚注），触发 `! \scriptfont N is undefined`；已在 main.tex \AtBeginDocument 加正常字号数学预热盒修复（不影响输出）。
5. 九块分工（按节界）：ch01 §1；ch02 §1尾+§2 至(2.17)；ch03 §2尾+§3；ch04 §4；ch05 §4尾+§5 至(5.12)；ch06 §5尾+§6；ch07 §6尾+§7；ch08 §7尾+§8.1–8.2；ch09 §8.2尾+§8.3+§9+致谢。参考文献由 refs.tex（bbl 照录）承担。

## 完稿对账
| 项 | 值 |
| --- | --- |
| 成品页数 | 43 |
| 成品字节 | 1,602,253 |
| sha256（前 16） | `fe7dcaff6a868bfc` |
| 三遍 xelatex | 0 error / 0 Overfull / 0 Underfull / 0 Missing character / 0 悬空引用 |
| 块数 | 9（+样板段 sample.tex） |
| 各块汉字 | ch01 1865 / ch02 2494 / ch03 2076 / ch04 1334 / ch05 1346 / ch06 1761 / ch07 2831 / ch08 2575 / ch09 2930（合计 19,212） |
| 译注 | 8 条（均带 [来源：…]/[依据：…]；样板段另含 1 条体例示范） |
| 术语 / 定义 / 疑点 | 122 / 20 / 17（未解 0） |
| 公式与图 | (2.1)–(2.19)、(3.1)–(3.5)、(4.1)–(4.9)、(5.1)–(5.12)、(6.1)–(6.23)、(7.1)–(7.2)、(8.1)–(8.20)；图 1–15，编号与原文一致 |
| gate / check | ✓ 通过 / 全部通过（黑名单 0、译注缺来源 0、引用闭合、残留 0、译注密度 0.4 条/千字） |
| 原文疑似笔误 | 4 处照录+处理：图 12 正文与图注矛盾（译注）、图 1 caption「mononpole」、(6.6) coth 宗量脱漏 r（译注）、脚注 12「to to」等小疵（勘误卡登记） |
