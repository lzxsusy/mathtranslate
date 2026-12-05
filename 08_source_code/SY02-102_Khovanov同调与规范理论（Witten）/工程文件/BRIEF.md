# BRIEF · SY02-102 Khovanov 同调与规范理论（Witten）

## 交付物

| 项 | 路径 |
| --- | --- |
| 成品 PDF | `成品/SY02-102_Khovanov同调与规范理论（Witten）.pdf`（15 页，422,346 字节） |
| 源码 | `源码/main.tex` + `源码/chunks/ch01–ch05.tex` + `源码/refs.tex` + `源码/front/导读.tex` |
| 图件 | `源码/figures/{Fig1,SurfaceBound,Bordism,Fig2,RevMarkers,Fig6}.pdf`（由 arXiv EPS 转 PDF 并裁到内容框） |
| 资料卡 | `资料卡/00–04` 五件套 |
| 工程档案 | `工程文件/work/`（底本、逐页文本、通读笔记、疑点清单、术语表、定义表、契约、chunks.json） |
| 投稿信息 | `03_translations_meta/SY02-102/投稿信息.md` |

## 方法

1. 底本：arXiv:1108.3103v2 的 LaTeX 源码（非 PDF 重建），公式/编号/图号/文献键一律沿用源码。
2. 分块：5 块（§1+§2 / §3 / §4 / §5 / §6+§7+致谢），每块译前契约见 `work/contracts/ch01–ch05.md`。
3. 版式：amsart + ctex（fontset=fandol），页边小字「原文 p. N」逐页锚定底本 PDF 页；节标题改为加粗居中
   （原文小型大写对中文不适用），定理环境保留但原文未用。
4. 图件：EPS → PDF（ghostscript）→ 按内容框裁切（PyMuPDF cropbox），宽度按原比例，不放大。
5. 质检：`translate_kit.py gate` / `check` 全通过；xelatex 三遍 0 error / 0 Overfull / 0 Underfull / 0 Missing character。

## 完稿对账

| 项 | 数值 |
| --- | --- |
| 成品页数 | 15 |
| 成品字节 | 422,346 |
| sha256 前 16 位 | `1db3273573bff106` |
| 块数 | 5 |
| 各块汉字数 | ch01 1778 / ch02 1004 / ch03 1621 / ch04 915 / ch05 1834（合计 7152） |
| 译注数 | 3（`\zhnote`，均带来源标记） |
| 术语/定义/疑点 | 20 / 8 / 8（未解 0） |
| 公式编号 | §2 (2.1)–(2.15)、§3 (3.1)–(3.4)、§4 (4.1)–(4.3)、§5 (5.1)–(5.3)、§6 (6.1)–(6.2)、§7 (7.1) 与原文逐一对应 |
| 图 | 6 张（图 1–图 6），与原文 Fig1/SurfaceBound/Bordism/Fig2/RevMarkers/Fig6 对应 |
| gate / check | 通过 / 全部通过 |
| xelatex | 0 error / 0 Overfull / 0 Underfull / 0 Missing character（仅 1 条 FandolSong sc 形状替换警告） |

## 遗留

- 1 条无害字体警告：`TU/FandolSong-Regular(0)/m/sc` 未定义（amsart 的 \address 等用小型大写作用于中文），
  ctex 自动替换为常规字形，不影响排版。
