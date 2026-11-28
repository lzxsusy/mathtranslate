# 导出代数几何 第二卷：形变、李理论与形式几何

Dennis Gaitsgory、Nick Rozenblyum 著，数译（DSH）中译工程。

- 原书：*Derived Algebraic Geometry II: Deformations, Lie Theory and Formal Geometry*（作者电子版，467 页）
- 卷次：第二卷 / 共两卷（第一卷见 `../DAG01_导出代数几何第一卷/`）
- 结构：9 章、69 个正文单元 + 7 个卷首卷末行（导言、两篇 Part 导言、书目、记号索引、索引）
- 成品：405 页中文 PDF（`成品/vol2.pdf`，1.8 MB；按台账 DAG02 的「随仓公开」级别入库，权利人通知即撤）
- 编译：XeLaTeX（MiKTeX）3 遍，0 error、0 缺字，Overfull 12 处均 ≤5.5pt
- 术语：`TERMINOLOGY.md` 冻结表 485 行；第二卷新增 64 条进 §9.1 待议区（含 3 条冲突待裁）
- 质量门：`term_check.py --strict` 184 个 .tex 0 可疑；`check_all2.py` 75 个节文件 0 问题；PDF 无 `??`
- 校对：五组独立审计（ch01–ch04、ch05、ch06、ch07、ch08 + 跨章一致性 + 页级覆盖），A 级问题全部返修重编
- errata 81 条、缺口 42 条（两卷合计）、nLab 卡 81 张（本卷 17 张，见 `07_refs_nlab/cards-dag-vol2/`）

## 目录

```
成品/        交付说明 + vol2.pdf
源码/        main-vol2.tex + src/vol2/**（preamble、9 章、卷首卷末）
工程文件/    BRIEF、PROGRESS、TERMINOLOGY、构建/检查/合并脚本、reports/
资料卡/      指向 07_refs_nlab/cards-dag-vol2 的说明
```

## 重建

```bash
cd 源码
xelatex -interaction=nonstopmode main-vol2.tex
xelatex -interaction=nonstopmode main-vol2.tex
xelatex -interaction=nonstopmode main-vol2.tex
```

依赖：TeX Live/MiKTeX（ctex、tikz-cd、amsthm、fancyhdr、hyperref、makeidx 等），字体为 Windows 自带的 Noto Serif SC / Noto Sans SC；`src/vol2/preamble.tex` 里有字体路径，非 Windows 环境需改为本机字体。

## 版权

原书版权归原作者与出版方；中文译文版权归译者。仅供学习、研究，禁止商业用途。
