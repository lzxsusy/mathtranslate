# SY02-114 Nahm 极点边界条件（Nahm Pole Boundary Condition）

Rafe Mazzeo、Edward Witten, *The Nahm Pole Boundary Condition*, arXiv:1311.3167v2（2013-12-03），61 页。中文译注本，成品 52 页。

- 成品：`成品/SY02-114_Nahm极点边界条件（Mazzeo-Witten）.pdf`（52 页，746,185 字节，sha256 前 16 位 `1015cca6f19330c7`）
- 源码：`源码/main.tex`（amsart + ctex，`fontset=fandol`）+ `源码/chunks/ch01–ch17.tex` + `源码/refs.tex` + `源码/front/导读.tex`
- 资料卡：`资料卡/`（`00-速览.md`、`01-概念.tsv`、`02-命题.tsv`、`03-条款索引.md`、`04-术语文献勘误.md`）
- 工程记录：`工程文件/work/`（通读笔记、疑点清单、`definitions.tsv`、`glossary.tsv`、`chunks.json`、底本 PDF 与 arXiv 源）

## 目录结构

```
SY02-114_Nahm极点边界条件（Mazzeo-Witten）/
├── 成品/SY02-114_Nahm极点边界条件（Mazzeo-Witten）.pdf
├── 源码/
│   ├── main.tex            主文件：宏包、定理环境、标题与摘要
│   ├── refs.tex            参考文献（thebibliography，19 条）
│   ├── front/导读.tex      导读（问题背景、主要结果、阅读路线、体例）
│   └── chunks/ch01–ch17.tex 17 块正文
├── 资料卡/                 五件套
├── 工程文件/work/          译前与译中记录
├── README.md
└── 版权与署名.md
```

## 构建

Windows + MiKTeX + xelatex，中文走 ctex 的 fandol 字体集，不需要额外安装字体：

```
cd 源码
xelatex -interaction=nonstopmode main.tex
xelatex -interaction=nonstopmode main.tex
xelatex -interaction=nonstopmode main.tex
```

第一遍生成目录与交叉引用，第二、三遍稳定编号；参考文献用 `refs.tex` 内的 `thebibliography`，不需要 bibtex 或 biber。

## 质量门

| 项 | 结果 |
|---|---|
| 编译（xelatex 三遍） | 0 error |
| 排版 | 0 Overfull box、0 Underfull box |
| 字体 | 0 Missing character |
| 成品页数 | 52（底本 61 页） |
| 正文篇幅 | 约 36,945 汉字（17 块 34,706 + 导读 1,784，另摘要与参考文献说明） |
| 交叉引用与目录 | 无未定义引用 |

## 版权与许可

见 [`版权与署名.md`](版权与署名.md)。底本著作权归原作者；本译本为演绎作品，按 CC BY-NC-SA 4.0 方式提供，原作者或出版方要求即撤下。

## 审校状态

译稿完成一轮通读与术语统一，疑点清单 12 条（含原文笔误与术语歧义）全部处理完毕，译文对原文笔误采取「照录并加译注」的处理方式，具体见 `资料卡/04-术语文献勘误.md`。译稿尚未经第三方独立审校；发现错误请在仓库提 issue。
