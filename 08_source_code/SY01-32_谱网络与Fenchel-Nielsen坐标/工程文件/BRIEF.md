# SY01-32 工程简报（BRIEF）

## 一、底本

- 题名：*Spectral networks and Fenchel–Nielsen coordinates*
- 作者：Andrew Neitzke
- 出处/版本：Lotte Hollands, Andrew Neitzke, Spectral networks and Fenchel–Nielsen coordinates, arXiv:1312.2979v2，2015-12-16，63 页；Lett. Math. Phys. 106 (2016) 811–877
- 页数：原文 63 页，译本 58 页
- 底本类型：arXiv 预印本；底本 PDF 属 L4，只在本机 `00_原文/`，不入库。

## 二、目标

把底本完整译为中文 LaTeX 成品，数学零改动、中文书面语、全角标点；产出可独立编译的源码、成品 PDF、资料卡五件套与投稿元信息。

## 三、结构与文件

```
SY01-32_谱网络与Fenchel-Nielsen坐标/
├─ 源码/            main.tex + preamble.tex + chunks/ + figures/ + refs
├─ 成品/SNFN_谱网络与Fenchel-Nielsen坐标_v1.0.pdf
├─ 资料卡/          00-速览 01-结果清单 02-论证地图 03-条款索引 04-术语文献勘误
├─ 工程文件/
│  ├─ BRIEF.md  STYLE_GUIDE.md
│  └─ work/         01_通读笔记 02_疑点清单 03_分块与编号对账 glossary.tsv reports/
├─ 投稿信息.md
└─ 版权与署名.md
```

## 四、关键决定

- 工程按章/节切块（详见 `工程文件/work/03_分块与编号对账.md`），每块单独编译自检后再合稿。
- 公式编号与原书逐条一致；定理/定义/例等环境编号也照原文，不重新编号。
- 数学以原 PDF 图形/源码逐字核对；原文笔误照译并记入 `02_疑点清单.md`，不擅改。
- 参考文献保留英文，条目号与原文一致；插图取自原 PDF（或按原图重绘），图注照译；原文无图注者译本不加。
- 术语以 `工程文件/work/glossary.tsv` 为准；与全库术语表冲突处在 `资料卡/04-术语文献勘误.md` 备案。

## 五、状态（2026-12-07）

- 版本：v1.0；成品 58 页。
- 编号公式：95/95；插图：41 幅编号图 + 2 幅重绘交换图；文献：31。
- 编译：xelatex 三遍 0 error / 0 Overfull / 0 Missing character / 0 undefined。
- 资料卡五件套齐。
- 备注：成品 58 页；xelatex 三遍 0 error/0 Overfull/0 Missing character；95/95 编号公式、41 编号图 + 2 重绘交换图、21 脚注、31 文献；资料卡五件套齐；术语 43 条。
