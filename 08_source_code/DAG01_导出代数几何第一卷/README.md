# 导出代数几何 第一卷：对应与对偶

Dennis Gaitsgory、Nick Rozenblyum 著，数译（DSH）中译工程。

- 原书：*Derived Algebraic Geometry I: Correspondences and Duality*（作者电子版，568 页）
- 卷次：第一卷 / 共两卷（第二卷已完成，见 `../DAG02_导出代数几何第二卷/`）
- 结构：12 章、77 个单元，含 ch10–ch12 三个附录
- 成品：477 页中文 PDF（`成品/vol1.pdf`，2.0 MB；按台账 DAG01 的「随仓公开」级别入库，权利人通知即撤）
- 编译：XeLaTeX（MiKTeX 26.5）3 遍，0 error、0 缺字，4 处 overfull 均小于 4pt
- 术语：按香蕉空间对齐（2026-11-26），29 条术语表条目修订，详见 `工程文件/reports/term-alignment-applied.md`
- 质量门：`term_check.py --strict` 0 可疑；`check_all.py --strict` 86 个正文文件 0 问题
- 校对：五组独立校对，A 级问题已修；errata 165 条、缺口 29 条、nLab 卡 68 张
- 第二卷：467 页 → 405 页，9 章 69 单元 + 7 卷首卷末行，2026-11-28 收卷（见 DAG02）

## 目录

```
成品/        交付说明（PDF 不入库）
源码/        main.tex + src/vol1/**（preamble、12 章、卷首卷末）
工程文件/    BRIEF、PROGRESS、TERMINOLOGY、构建/检查/合并脚本、reports/
资料卡/      指向 07_refs_nlab/cards-dag-vol1 的说明
```

## 重建

```bash
cd 源码
xelatex -interaction=nonstopmode main.tex
xelatex -interaction=nonstopmode main.tex
xelatex -interaction=nonstopmode main.tex
```

依赖：TeX Live/MiKTeX（ctex、tikz-cd、amsthm、fancyhdr、hyperref、makeidx 等），字体为 Windows 自带的 Noto Serif SC / Noto Sans SC；`src/vol1/preamble.tex` 里有字体路径，非 Windows 环境需改为本机字体。

## 版权

原书版权归原作者与出版方；中文译文版权归译者。仅供学习、研究，禁止商业用途。
