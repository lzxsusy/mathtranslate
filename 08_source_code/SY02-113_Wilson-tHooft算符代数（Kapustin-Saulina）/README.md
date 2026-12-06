# SY02-113 Wilson–'t Hooft 算符代数（Kapustin–Saulina）

Anton Kapustin, Natalia Saulina, *The algebra of Wilson–'t Hooft operators*, arXiv:0710.2097v1 [hep-th]（2007-10-10），56 页。

作者是加州理工学院的 Anton Kapustin 与 Natalia Saulina。此篇在仓库队列中被归入「Witten 文献」，但并非 Witten 本人的工作；Witten 仅在致谢与参考文献 [5]（Kapustin–Witten）中出现。

- 成品：`成品/SY02-113_Wilson-tHooft算符代数（Kapustin-Saulina）.pdf`（39 页，正文约 22964 汉字）。若仓库中未附该 PDF，可按下方命令自行构建。
- 源码：`源码/main.tex` + `源码/chunks/ch01–ch13.tex` + `源码/refs.tex` + `源码/front/导读.tex`
- 资料卡：`资料卡/`（五件套：速览、概念、命题、条款索引、术语文献勘误）
- 工程记录：`工程文件/work/`（通读笔记、疑点清单、术语表 49 条、定义表 26 条、13 块译前契约、底本 PDF 与逐页文本）
- 目录结构：

```
SY02-113_Wilson-tHooft算符代数（Kapustin-Saulina）/
├── README.md
├── 版权与署名.md
├── 成品/                  # 成品 PDF
├── 源码/                  # main.tex、front/导读.tex、chunks/ch01–ch13.tex、refs.tex
├── 资料卡/                # 00-速览.md、01-概念.tsv、02-命题.tsv、03-条款索引.md、04-术语文献勘误.md
└── 工程文件/work/         # 通读笔记、疑点清单、definitions.tsv、glossary.tsv、pages/、contracts/
```

## 构建

需要 MiKTeX（含 xelatex）与 ctex 的 fandol 字体集，并用 xelatex 编译三遍（第二、三遍用于目录与交叉引用收敛）：

```bash
cd 源码
xelatex main.tex
xelatex main.tex
xelatex main.tex
```

文档类为 amsart 11pt，中文由 ctex（fontset=fandol）与 xeCJK 处理；无需 bibtex（参考文献直接排在 `refs.tex` 的 `thebibliography` 环境中）。

## 质量门

- 编译：xelatex 三遍，**0 error / 0 Overfull / 0 Underfull / 0 Missing character**
- 篇幅：底本 56 页 → 成品 39 页；正文汉字约 22964 字（含导读、正文、参考文献说明）
- 译前契约 13 块全部完成；疑点清单 12 条全部处理并留档；译注 18 处，均标原文页码
- 公式编号、文献编号 [1]–[15] 与底本一致；底本无图、无附录

## 版权与许可

底本著作权归原作者及出版方，本译作为演绎作品并随仓库公开，原作者或出版方要求即撤下。引用与再分发规则见 [`版权与署名.md`](版权与署名.md)。

## 审校状态

译稿已完成并通过上述质量门自检，尚未经外部同行审校。原文中作者自陈未证的论断（§6.3 的 1 次上同调消失、§6.4 的 1 次解是否找全）在译文中保留其强度，未作补证。
