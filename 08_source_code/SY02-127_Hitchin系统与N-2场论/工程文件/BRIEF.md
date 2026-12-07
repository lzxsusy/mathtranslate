# SY02-127 工程简报（BRIEF）

## 一、底本

- 题名：*Hitchin systems in N=2 field theory*
- 作者：Andrew Neitzke
- 出处/版本：Andrew Neitzke, Hitchin systems in N=2 field theory, arXiv:1412.7120v2，22 页（AGT 专辑综述）
- 页数：原文 22 页，译本 25 页
- 底本类型：arXiv 预印本；底本 PDF 属 L4，只在本机 `00_原文/`，不入库。

## 二、目标

把底本完整译为中文 LaTeX 成品，数学零改动、中文书面语、全角标点；产出可独立编译的源码、成品 PDF、资料卡五件套与投稿元信息。

## 三、结构与文件

```
SY02-127_Hitchin系统与N-2场论/
├─ 源码/            main.tex + preamble.tex + chunks/ + figures/ + refs
├─ 成品/HSN2_Hitchin系统与N2场论_v1.0.pdf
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

- 版本：v1.0；成品 25 页。
- 编号公式：32/32；插图：0（3 个 tikzcd 交换图）；文献：60。
- 编译：xelatex 三遍 0 error / 0 Overfull / 0 Missing character / 0 undefined。
- 资料卡五件套齐。
- 备注：成品 25 页（封面 1 + 目录 1 + 正文 18 + 文献 5）；0 error/0 Overfull/0 Missing character；32/32 编号公式、9 脚注、3 交换图、60 文献；资料卡五件套齐。
