# Hitchin–Frenkel–Ngô 纤维化及其相交复形（中文译本）

原文：Alexis Bouthier, *La fibration de Hitchin–Frenkel–Ngô et son complexe d'intersection*,
arXiv:1409.1275v3（2014-09-03 首次提交，2015-12-14 修订为 v3；44 页，法文，math.GR）。

本译本以 arXiv 提供的 **LaTeX 原始源码**（单文件 `hitchin2.tex`）为底本：
只翻译法文散文，**数学宏、公式符号与结构、标签、引用、文献条目原样保留**；文本标签宏 `\rmq/\rmqs` 已中文化，为中文编译补充 `\og/\fg`。
并逐句核对全部数学片段：公式内容未改，仅因中文语序使个别行内公式在句内的位置移动；公式内两处 `\text` 文字已按中文译出（详见 `工程文件/审校报告.md`）。

## 仓库目录

```
成品/SY02-228_Hitchin-Frenkel-Ngo纤维化及其相交复形.pdf
                             编译成品（52 页）
源码/main.tex                中文主文档（可独立编译）
源码/main_head.tex           导言区备份
源码/parts/00_摘要.tex       中文摘要
源码/parts/00_导读.tex       来源考订、图表核查、翻译体例与版权说明
源码/parts/zh_01_intro_a.tex … zh_10_conj_b.tex
                             正文 10 个切片
源码/parts/98_参考文献.tex   参考文献
源码/parts/99_术语对照.tex   术语对照表
工程文件/审校报告.md         逐图验收、修订清单与编译记录
GLOSSARY.md                  翻译术语表（含香蕉空间出处）
```

按仓库 L4 规范，法文原文、原 PDF 与逐块原文对照切片只留本地，不入库；上述中文源码可独立编译。

## 编译


```bash
cd 源码
xelatex main.tex
xelatex main.tex
xelatex main.tex
```

需要 ctex、Fandol 字体、xy、amsmath、longtable、booktabs、enumitem（TeX Live 2022+ 自带）。

## 术语标准

译名以「香蕉空间」（https://bananaspace.org/）的既有条目为准。其词条库含
en/fr/de 多语对照块，本文据此自动反查并逐条标注出处：

| 法文 | 中文 | 依据 |
|---|---|---|
| fibration | 纤维化 | 香蕉空间《纤维化》 |
| champ | 叠 | 香蕉空间《分类叠》《代数叠》 |
| complexe d'intersection | 相交复形 | 香蕉空间《错致层》 |
| faisceau pervers | 错致层 | 香蕉空间《错致层》 |
| faisceau caractère | 特征层 | 香蕉空间《特征层》 |
| semigroupe | 半群 | 香蕉空间《半群》 |
| unipotent | 幂幺 | 香蕉空间《特征层》 |
| grassmannienne affine | 仿射 Graßmann 形 | 香蕉空间《仿射 Graßmann 形》 |
| restriction de Weil | Weil 限制 | 香蕉空间《Weil 限制》 |
| corps local | 局部域 | 香蕉空间《局部域》 |
| fibré principal | 主丛 | 香蕉空间《主丛》 |

香蕉空间未收的词条（torseur→挠形、cocaractère→余作用、intégrale orbitale→轨道积分 等）
按中文文献通行译法处理，并在术语表中注明「中文文献通行译法（香蕉空间未收）」。

## 图表

**原论文不含任何插图**：源码中无 `includegraphics`、`figure` 环境、`tikz` 图形，也无外部图像文件。
正文中的「图」是由 `xy` 宏包绘制的交换图，共 **21 处 `\xymatrix`**（10 个方形/方块、3 个三角形图表、1 个 V 形投影图表、1 个较复杂的交换图表、6 条正合列），
本身即 LaTeX 代码，已随原文代码原样保留。
因此本译本不另行插图；逐幅核对结果见 `工程文件/审校报告.md`。

## 版权

原论文版权归 Alexis Bouthier 所有，许可证以 arXiv 页面为准（https://arxiv.org/abs/1409.1275）。
本译本供学习与交流使用，请勿用于商业分发；转载时请保留导读中的来源说明与原始链接。
