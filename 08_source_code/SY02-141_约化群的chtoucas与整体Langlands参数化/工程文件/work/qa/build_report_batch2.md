# SY02-141 装配编译 / 质量门报告（§1–§3 阶段稿）

- 日期：2026-12-27（Asia/Shanghai）
- 范围：前班引言 p1–p40（ch01–ch08）+ 本班 §1–§3 p41–p64（ch09–ch16）；**不是全译**。
- 编译：xelatex 三遍（先清 main.aux/main.log/main.toc/main.out/main.pdf）；rc=[0, 0, 0]，耗时=[3.6, 3.5, 3.5] s
- 成品：D:\数译发布\wt_sy02141_sec1\08_source_code\SY02-141_约化群的chtoucas与整体Langlands参数化\成品\SY02-141_约化群的chtoucas与整体Langlands参数化_§1-§3阶段稿.pdf
- 成品 PDF 页数：61
- 成品字节：641396；sha256：ac13a95bc3cd61e31308d20859ea27b42d8a43c4c75b48760ad7f50062b5dd9f
- 最终一轮 log：error=0 / Overfull hbox=0 / Overfull vbox=0 / Underfull hbox=0 / Underfull vbox=0 / Missing character=0 / undefined ref=63 / undefined cite=0 / undefined control=0 / rerun=0
- 正文汉字（去 % 注释，chunks ch01–ch16）：22487；分块：ch01 2064，ch02 1889，ch03 2026，ch04 1547，ch05 1658，ch06 1463，ch07 1545，ch08 2411，ch09 1179，ch10 1085，ch11 563，ch12 1622，ch13 724，ch14 1028，ch15 1124，ch16 559
- 本班新增（ch09–ch16）汉字：7884

## error / overfull / missing / undefined 样例（最多各 12 行）

### undefined ref (63)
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
    LaTeX Warning: Reference `GL-previous-works' on page 6 undefined on input line 
    LaTeX Warning: Reference `para-non-deploye' on page 8 undefined on input line 1

## 未定义引用的不同 label（38）

GL-previous-works、dec-param-cor-thm、para-non-deploye、dec-param-cor-thm-non-deploye、para-non-deploye-statement、complements-non-split、conj-arthur、conj-algebre-B-Qbar、mod-ell、para-meta、quotient-adelique-deploye、rem-une-classe-ker1、prop-coal-frob-cas-part、rem-justif-norm-crea-annihil、cor-hecke-etendus-compo、prop-eichler-shimura、prop-action-Hf、bijectivite-Hecke-fini、surjectivite-Hecke-fini、injectivite-sp、prop-a-b-texte、prop-cusp-hecke-finies、subsubsection-Arthur、lem-ptes-SIW、f-W,x,xi-texte、art-prop-SIf-i-ii-iii、Xi-n、rem-pseudo-car-Taylor、prop-harris、S-non-ram-prelim2、subsection-link-langl-geom、rem-lapid、trace-brav-var-piIW、para-def-coh、para-creation-annih、frob-coalescence-cas part、construction-S-proprietes、para-dec-param-Langlands

## 说明
- 本阶段含引言与 §1–§3（源行 2079–3242；p64 的 §3 证明/末注已译）；§4–§16 与文献表未译，指向后文的引用仍会显示 ??。
- 本报告由 工程文件/work/qa/build_batch2.py 生成；不调 TeX 诊断阈值。
