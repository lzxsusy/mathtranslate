# SY02-104 DG 范畴的一般性质 —— 工程简报

## 一、底本

| 项 | 内容 |
|---|---|
| 题名 | Generalities on DG Categories |
| 作者 | Dennis Gaitsgory（哈佛大学数学系） |
| 形态 | 未刊笔记（末署 Date: December 30, 2012），共 17 页 |
| 出版信息 | 无 arXiv 编号、无 DOI、未在期刊发表；作者主页自印的 Notes on Geometric Langlands 系列之一 |
| 结构 | 引言 + 正文 §1–§6 + 参考文献 |
| 主题 | DG 范畴（连续函子、极限与余极限、张量积）；可对偶化的范畴；Barr–Beck–Lurie 定理；模范畴；幺半范畴中的可对偶性；刚性幺半范畴 |

## 二、成品

| 项 | 内容 |
|---|---|
| 成品 | `deliverable/SY02-104_DG范畴的一般性质_译注本.pdf`，27 页（按 PDF 计；目录 i–ii、内容提要 iii、译者说明 iv–vi；正文 1–21） |
| 源码 | `源码/main.tex` + `preamble.tex` + `front/`（preface、translator、errata）+ `chunks/`（8 个） |
| 编译 | MiKTeX xelatex 三遍：**0 error / 0 Overfull / 0 Underfull / 0 warning，PDF 内 `??` 计数 0** |
| 译注规模 | 页锚 24 处、编号公式 10 个、【校勘】13 条、译者注 2 条、术语表 40 条 |
| 版本 | v1.0，2026-12-02 |

编译方式（`工程文件/build.bat`）：

```
xelatex -interaction=nonstopmode main.tex   (三遍；目录页码要到第三遍才收敛)
```

## 三、结构（底本页码 → 成品小节）

| 底本 | 节 | 页 |
|---|---|---|
| 引言 | — | 1 |
| §1 | DG 范畴 | 2–6 |
| §2 | 可对偶化的范畴 | 7–10 |
| §3 | Barr–Beck–Lurie 定理 | 11–12 |
| §4 | 模范畴 | 13–16 |
| §5 | 幺半范畴中的可对偶性 | 17 |
| §6 | 刚性幺半范畴 | 18–21 |
| 参考文献 | — | 21 |

底本没有分「部分」，六节是一条连续的机器：§1 立语言，§2 给对偶，§3 给判据（BBL），
§4–§6 把这三件东西用到模范畴与刚性范畴上。译文不分部分，按原节号排列。

## 四、记号约定

1. `DGCat`、`DGCatcont`、`Funct`、`QCoh`、`IndCoh`、`Hom`、`Tot`、`colim` 一律用直立类记法，不译成中文缩写。
2. 底本用**粗体直立大写字母**表示 DG 范畴（$\mathbf C_1$、$\mathbf D$、$\mathbf O$ 等）；
   本译本沿用书内统一的 $\mathcal C$ 系列记法（`\CC`、`\OO` 等），对应关系为：底本粗体 $\mathbf X$ ↔ 译本 $\mathcal X$。
   同一符号在一节之内不改写法；跨节重名的（如 $\CC$ 兼作「任意 DG 范畴」与「§4 的模范畴」）按上下文区分，不加注。
3. 上标 `^{\on{op}}`、`^{\heartsuit}`、下标 `_{\on{cont}}`、`_{\on{mod}}` 保留为上下标，不写成汉字。
4. `\varphi^1_\OO`、`\varphi^2_\OO` 与自同构 `\phi_\OO` 用两种字形区分（底本混排，见译者说明第 4 节）。
5. 定理类条目按底本编号（如「引理 1.3.3」「命题 2.3.1」），**不重新编号**；公式按底本的序号 (1)–(10)，用 `\tag` 强制。
6. 底本自己的脚注照录（`footnote`）；译者另加的解释性注记写作「译者注」（`\tn`）；底本排印/数学上的疑点写作【校勘】（`jiaokan` 环境）；解释背景或译法取舍的整段注记写作【译注】（`ynote` 环境）。页锚用浅灰方括号标底本页码（`ysrc`），与页脚译本页码区分。

## 五、校勘清单（13 条，均已在正文以【校勘】标出）

1. p.2：底本作「discrading」，应为 `discarding`。
2. p.4：两处拼写有误——「circustamstances」应为 `circumstances`，「assumtion」应为 `assumption`。
3. p.4：松弛极限定义处的 $\CC_j$ 按上下文应为 $\CC_i$（唯一一处会改变读法的记号错误）。
4. p.5：底本作「fully faithﬁl」，应为 `fully faithful`。
5. p.6：「$\CC$ is dualizable, **of** there exists…」，应为 `if`。
6. p.11：底本作 $A_i\in\OO_1$，应为 $A_i\in\OO_i$。
7. p.12：§4.6.1 与 §4.8.1 证明中两处称「命题 3.1.2」，应指 \S3.1.2 的「容易的 Barr–Beck 定理」。
8. p.12：底本作「Hochschild homlogy」，应为 `homology`。
9. p.12：「Assume now that $\OO$ and that the monoidal operation…」$\OO$ 之后有衍文（缺谓语），按显然的意思译出。
10. p.15：「that $\OO$ is naturally an automorphism of $\OO$」主语应为 $\phi_\OO$；同段「ind-exetension」应为 `ind-extension`。
11. p.16：节标题作「Hohschild homology」，应为 `Hochschild`。
12. p.16：底本作 $\mathrm{HC}_{\OO}(\mathbf K')$，与本节 $\mathrm{CH}_{\OO}$ 的记法不一致，应为 $\mathrm{CH}_{\OO}(\mathbf K')$。
13. p.17：参考文献 [FG] 作者名作「D. gGaitsgory」，应为「D. Gaitsgory」；按「参考文献照录」之例未改原文，仅在校勘表中说明。

## 六、与库内其他工程的关系

- **SY02-78**（Gaitsgory《叠上的拟凝聚层》，即 [GL:QCoh]）：本文的「下游」；它 8 次引用本文的引理 1.3.3、2.1.6、2.3.1、2.3.3、命题 3.1.2、推论 4.3.2、6.3.3、6.4.2。
- **SY02-76**（Gaitsgory《范畴的层与 1-仿射性》）：同一套语言的集大成之作，§1–§2 与本文 §1–§2 同源，§5–§6 的模范畴/刚性与本文 §4–§6 逐条对应。
- **SY02-73**（Gaitsgory《可因子化层笔记》）：同一作者、同一未刊笔记形态，本工程直接沿用其 LaTeX 模板与行文风格（中文正文保留英文术语缩写、人名用「·」、文献引用保留 `[GL:DG]` 形式）。
- 术语统一以本工程 `工程文件/work/术语表.tsv`（40 条）为准，并与 SY02-78 的术语表交叉核对（两篇同处一个系列，术语必须一致）。

## 七、进度

- 前置「译者说明」第 4 节列出 13 条【校勘】的总表，与正文中的标记一一对应。
- 底本全文已抽取、通读并产出《通读笔记》后开笔；底本 p.1 的 Introduction 实际只有一段（已调 PDF 首页复核）。
- **v1.0：17 页底本全译完成**（引言、§1–§6、参考文献），无跳节、无占位。
- 已知留待后续的加强项：§1.5 的问题 1.5.1 只列三种已知情形，本文未给反例，译文照录；
  §6 的 Hochschild 部分记号较密，读者宜对照 [GL:QCoh] 命题 3.3.3 一起读。
