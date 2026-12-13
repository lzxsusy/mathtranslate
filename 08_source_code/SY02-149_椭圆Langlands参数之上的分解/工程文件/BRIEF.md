# 工程简报 · SY02-149《椭圆 Langlands 参数之上的分解》

## 交付物

| 项 | 路径 |
|---|---|
| 成品 | `成品/SY02-149_椭圆Langlands参数之上的分解.pdf` |
| 源码 | `源码/main.tex`、`源码/chunks/ch01–ch07.tex`、`源码/refs.tex` |
| 资料卡 | `资料卡/00-速览.md`、`01-概念.tsv`、`02-命题.tsv`、`03-条款索引.md`、`04-术语文献勘误.md` |
| 工程记录 | `工程文件/work/{通读笔记.md,疑点清单.tsv,glossary.tsv,definitions.tsv,chunks.json,contracts/}` |
| 发表元数据 | `03_translations_meta/SY02-149/投稿信息.md` |

## 底本

- Vincent Lafforgue、朱歆文，*Décomposition au-dessus des paramètres de Langlands elliptiques*，arXiv:1811.07976v2（2019-12-11），15 页，法文，math.AG。
- 文件：`工程文件/work/底本.pdf`（15 页）；法文 LaTeX 源（latin1→UTF-8）在 `工程文件/work/source_fr.tex`，据此直译。
- 结构：卷首 + §1 陈述 + §2 GL_r + §3 Arthur–Kottwitz + §4 不可形变性 + §5 chtoucas 上同调 + §6 Drinfeld 构造 + §7 椭圆情形。见 `资料卡/03-条款索引.md`。

## 分块策略

7 块按节切（§1、§4+§5、§7 各拆两半），块界见 `工程文件/work/chunks.json`，每块先出译前契约、审过后动笔。

| 块 | 底本页 | 覆盖 | 源字符 |
|---|---|---|---|
| ch01 | p1–p2 | 卷首 + §1 前半 | 7,560 |
| ch02 | p2–p4 | §1 末段 + §2 | 4,595 |
| ch03 | p4–p6 | §3 | 7,066 |
| ch04 | p6–p9 | §4 + §5 | 10,669 |
| ch05 | p9–p11 | §6 | 9,166 |
| ch06 | p11–p13 | 注 6.3 末 + §7 前半 | 4,797 |
| ch07 | p13–p14 | §7 后半与结论 | 5,135 |

## 译文要点

- 法文长句先断句再译；公式一律照抄，`$$`→`\[...\]`，带编号 `gather` 保留原 label。
- 页边 `\ysrc{p}` 锚定底本 PDF 页；`\zhnote{[来源：…]}` 记译注（ASCII 方括号）。
- 定理环境沿用原文 [section] 计数：`thm/prop/lem/cor/defi/rem/rems/exemple/question/sous-lem`。
- 原文笔误（法英混排、TeX 拆字）只登记不改。
- 质检：xelatex 三遍 0 error / 0 Overfull / 0 Underfull / 0 Missing character；`translate_kit.py gate` 与 `check` 通过。
