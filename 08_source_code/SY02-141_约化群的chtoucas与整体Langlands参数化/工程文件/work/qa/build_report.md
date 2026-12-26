# SY02-141 装配编译 / 质量门报告（引言阶段稿）

- 日期：2026-12-26（Asia/Shanghai）
- 编译：xelatex 三遍（先清 main.aux/main.log/main.toc/main.out/main.pdf）；rc=[0, 0, 0]，耗时=[3.4, 3.3, 3.2] s
- 成品：D:\数译发布\gitee_shuyi\08_source_code\SY02-141_约化群的chtoucas与整体Langlands参数化\成品\SY02-141_约化群的chtoucas与整体Langlands参数化_引言阶段稿.pdf
- 成品 PDF 页数：42
- 成品字节：513213；sha256：c577897af15d1ac4df2c28efcf37d381cf81b10e94bb09959fd822efe4714b4d
- 最终一轮 log：error=0 / Overfull hbox=0 / Overfull vbox=0 / Underfull hbox=0 / Underfull vbox=0 / Missing character=0 / undefined ref=69 / undefined cite=0 / undefined control=0 / rerun=0
- 正文汉字（去 % 注释，chunks ch01–ch08）：14603；分块：ch01 2064，ch02 1891，ch03 2024，ch04 1547，ch05 1658，ch06 1463，ch07 1545，ch08 2411

## error / overfull / missing 样例（最多各 10 行）

### undefined ref (69)
    LaTeX Warning: Reference `GL-previous-works' on page 5 undefined on input line 
    LaTeX Warning: Reference `dec-param-cor-thm' on page 6 undefined on input line 
    LaTeX Warning: Reference `para-non-deploye' on page 6 undefined on input line 5
    LaTeX Warning: Reference `dec-param-cor-thm-non-deploye' on page 6 undefined on
    LaTeX Warning: Reference `para-non-deploye-statement' on page 6 undefined on in
    LaTeX Warning: Reference `complements-non-split' on page 6 undefined on input l
    LaTeX Warning: Reference `conj-arthur' on page 6 undefined on input line 56.
    LaTeX Warning: Reference `conj-algebre-B-Qbar' on page 6 undefined on input lin
    LaTeX Warning: Reference `mod-ell' on page 6 undefined on input line 58.
    LaTeX Warning: Reference `para-meta' on page 6 undefined on input line 58.

## 说明
- 本阶段只含无编号引言 p1–p40（ch01–ch08）；§1–§16 与文献表未译，阶段稿里 \ref 指向正文的引用只能未定义（如实计数）。
- 本报告由 工程文件/work/qa/build_full.py 生成。
