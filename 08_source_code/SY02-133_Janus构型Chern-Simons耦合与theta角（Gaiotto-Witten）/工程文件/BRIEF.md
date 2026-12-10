# SY02-133 BRIEF — Janus 构型、Chern–Simons 耦合与 θ 角（Gaiotto–Witten）

## 交付物
| 项 | 路径 |
| --- | --- |
| 成品 | `成品/SY02-133_Janus构型Chern-Simons耦合与theta角（Gaiotto-Witten）.pdf`（53 页） |
| 源码 | `源码/main.tex`、`源码/chunks/ch01–ch14.tex`、`源码/refs.tex`、`源码/front/导读.tex` |
| 图件 | `源码/figures/fig1–fig3.pdf`（由 arXiv 源 EPS 转 PDF；原件在 `源码/figorig/`） |
| 资料卡 | `资料卡/00-速览.md`、`01-概念.tsv`（20 条）、`02-命题.tsv`（14 条）、`03-条款索引.md`、`04-术语文献勘误.md` |
| 工程记录 | `工程文件/work/{通读笔记.md,疑点清单.tsv,glossary.tsv,definitions.tsv,chunks.json,contracts/}` |
| 发表元数据 | `03_translations_meta/SY02-133/投稿信息.md` |

## 底本来源与抓取方式
1. 底本为 arXiv:0804.2907v1（2008-04-17 提交，67 页；后发表于 JHEP 04 (2010) 061）。工程内工作副本 `工程文件/work/底本.pdf` 是 arXiv 下载的 PDF（67 页：标题页 1 页 + 印刷页码 p.1–p.66；正文 §1–参考文献为 p.2–p.66，共 65 页）。
2. 抓取流程：PDF → `pdftotext -layout` 逐页转文本，得 `work/pages/p001–p067.txt`；合并为 `work/fulltext.txt` 供通读与检索。
3. 未取得作者 LaTeX 源，译文 LaTeX 由本项目按底本重排：节次、公式编号、图号、文献编号与底本一一对应；`refs.tex` 按底本参考文献重建，仅把 `\Bbb`／`\frak` 一类旧宏换成 `\mathbb`／`\mathfrak`。
4. 页边小字 `\ysrc{...}` 锚定底本印刷页码，便于逐页对照；中文正文页数少于底本，属正常排版压缩。

## 分块策略
1. 14 块按节切分，块界尽量落在节标题或小节标题处，平均约 2 千汉字／块；块与块之间以「上一块给出什么、本块必须接受什么」的接口相连，不按页硬切。
2. 分块表 `work/chunks.json` 记录每块的 PDF 页范围与源文字符数；译文块 `源码/chunks/ch01–ch14.tex` 与之一一对应。
3. 块页界（PDF 页）：ch01 3–8、ch02 8–13、ch03 13–16、ch04 16–20、ch05 20–26、ch06 26–33、ch07 33–37、ch08 37–42、ch09 42–44、ch10 44–51、ch11 51–57、ch12 57–60、ch13 60–63、ch14 64–65。
4. 块内汉字数（合计 25,912）：2492 / 1533 / 1095 / 1510 / 3444 / 2645 / 2254 / 1710 / 1026 / 2844 / 2826 / 799 / 827 / 907。

## 译前契约
`work/contracts/ch01–ch14.md` 共 14 张，逐块冻结接口，字段包括：块范围、原文开头、一句话主题、断言清单、关键定义、记号约定、前提与依赖、明确不做的、下游接口。全部 `状态: 已审`（lead 2026-12-10 审，核对节标题、页界、公式与图编号）。规矩是「只审这张卡，不审全文」：契约未审不得动笔，动笔后不回改上游接口。

## 门禁
1. 编译门禁：`cd 源码 && xelatex main.tex` 连跑三遍，日志四项计数全为 0——0 error、0 Overfull、0 Underfull、0 Missing character；目录、交叉引用、`\ysrc` 页锚在第三遍稳定。
2. 工程门禁：`translate_kit.py gate` 通过（块覆盖、编号闭合、图与文献引用可解析）；`translate_kit.py check` 全部通过（黑名单 0、译注来源 0 缺失、引用闭合、残留 0）。
3. 数字门禁：正文汉字数、块数、页数、字节数与 `STATUS.md`、`投稿信息.md` 对齐；成品 PDF 复制后重算 sha256，不沿用编译中间值。

## 命名与目录约定
- 工程目录名：`SY02-133_Janus构型Chern-Simons耦合与theta角（Gaiotto-Witten）`；成品文件名与目录同名，扩展名 `.pdf`。
- 顶层固定五件：`README.md`、`版权与署名.md`、`源码/`、`成品/`、`资料卡/`、`工程文件/`（前二者为文件，后四者为目录）。
- `源码/` 只放构建入口与素材：`main.tex`、`chunks/`、`front/`、`figures/`、`refs.tex`；临时编译产物（`.aux`、`.log`、`.toc`、`.xdv`、试排目录 `_pol132/`、`_wtest/`）不进成品，也不进资料卡。
- `工程文件/work/` 存过程资产：`pages/`（逐页文本）、`fulltext.txt`、`chunks.json`、`glossary.tsv`、`definitions.tsv`、`疑点清单.tsv`、`通读笔记.md`、`contracts/`、`底本.pdf`。
- `资料卡/` 编号固定为 `00-速览`、`01-概念`、`02-命题`、`03-条款索引`、`04-术语文献勘误`；TSV 一律 UTF-8 无 BOM、制表符分隔、首行表头。

## 已知坑
1. `\def\16`：原稿把 `\1` 与 `6` 粘成一个控制序列，xelatex 直接报错；本工程改名为 `\sixteen`（`\def\1{{\bf 1}}` 等粗体数字宏同理，均在 `main.tex` 内重定义）。
2. amsart 摘要行内公式：amsart 会对摘要跑 `\uppercasenonmath`，摘要里的 `$\mathcal N=4$` 等行内公式易被误改大小写或报错；本工程把 `\uppercasenonmath` 重定义为空，摘要内改用文字表述「$N$ 等于 4」。
3. 裸希腊字母：正文直接写 `θ`、`ψ` 会落到 CJK 字体里，出现字形不一致或缺字；一律写数学模式 `$\theta$`、`$\psi$`，`\zhnote` 内亦然。
4. fandol 不嵌入：本机 TeX 的 fandol 字体不回退（中文缺字、PDF 字体不嵌入），必须 `ctex` 选项 `fontset=windows`；换机器编译时先确认目标机装有 Fandol 或改用 windows 字体集。
5. 三套归一化：`k_{mn}`、`k̂=(k,ω)`、附录 C 末的 `k_{mn}/2π` 不是同一套；`c=1/(2\cos\psi)`（(3.127)）与 `g^2\theta_{YM}/8\pi^2=\tan\psi`（附录 D）跨节引用时最容易错一个 2 或一个 π，译文照录并在译注标明来源。
6. `\theta` 双关：§3 起 `\theta` 既指超空间坐标又指规范 θ 角，译文从 §3 起统一写 `\theta_{YM}`（「规范 θ 角」），超空间坐标保留 `\theta^\alpha`。

## 完稿对账
| 项 | 值 |
| --- | --- |
| 成品页数 | 53 |
| 成品字节 | 529,999 |
| sha256（前 16） | `c80791a728037259` |
| 三遍 xelatex | 0 error / 0 Overfull / 0 Underfull / 0 Missing character |
| 块数 | 14 |
| 正文汉字 | 25,912 |
| 译注 | 21 |
| 术语 / 定义 / 疑点 | 27 / 8 / 6（未解 0） |
| 公式与图 | (1.1)–(1.2)、(2.1)–(2.86)、(3.1)–(3.152)、附录 (A.1)–(A.10)、(C.1)–(C.26)、(D.1)–(D.12)；图 1–3 |
| gate / check | 通过 / 全部通过 |
| 编号一致性 | 节 1–3 与附录 A–D、公式、图 1–3、文献 [1]–[14] 与底本一致 |
