# SY02-128 五膜与纽结

Edward Witten, *Fivebranes And Knots*, arXiv:1101.3216v2（2011，150 页）。

- 成品：`成品/SY02-128_五膜与纽结.pdf`（106 页、1,148,925 字节、sha256 前 16 位 `ada9b4f06083a2ea`、77,845 汉字）。
- 源码：`源码/main.tex` + `chunks/ch01–ch16.tex` + `refs.tex`（112 条文献）+ `front/导读.tex`。
- 资料卡：`资料卡/`（五件套：速览、概念 25 条、命题 16 条、条款索引含节页 42 行、术语文献勘误）。
- 工程记录：`工程文件/BRIEF.md`、`工程文件/STATUS.md`、`工程文件/work/`（通读笔记、疑点 10 条全解、术语 167 条、定义 12 条、16 块契约、页映射）。
- 质检：三遍 `xelatex` 0 error / 0 Overfull / 0 Underfull / 0 Missing character；`translate_kit.py gate` 与 `check` 全部通过。
- 构建：`cd 源码 && xelatex main.tex`，连续三遍（xeCJK/ctex fandol）。
- 页面：PDF 页号 = 印刷页 + 1，页锚 `\ysrc{PDF 页号}`；原文页→成品页映射见 `工程文件/work/`。
- 版权：演绎作品，CC BY-NC-SA 4.0，详见 `版权与署名.md`。
