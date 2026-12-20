# BRIEF — 从晶体熔化到箭图 Yangian

## 任务

将 Wei Li、Masahito Yamazaki 的论文 *Quiver Yangian from Crystal Melting*（arXiv:2003.08909v3，140 PDF 页）完整译成简体中文，保留 JHEP 版式、公式、图与编号，交付可重编源码和 126 页成品 PDF，并按仓库规范整理五件套资料卡与机器可读卡集。

## 底本

| 项 | 内容 |
|---|---|
| 作者 | Wei Li（中国科学院理论物理研究所）、Masahito Yamazaki（东京大学 Kavli IPMU） |
| 预印本 | arXiv:2003.08909v3 [hep-th]，2022-02-21 最后修订，140 PDF 页；源包 32 文件（主 TeX 431,851 字节 + 3 个样式/bst + 预生成 bbl + 27 个 PDF 图文件；正文共 34 个图题，含行内 TikZ 图） |
| 出版 | JHEP 11 (2020) 035，DOI: 10.1007/JHEP11(2020)035 |
| 结构 | 摘要、目录、§1–§10、致谢、附录 A、87 条参考文献 |
| 源文件 | arXiv e-print tar.gz：`QuiverYangianV3-minimal.tex`、`jheppub.sty`、`nb.bst`、`utphys.bst`、预生成 `.bbl`、`figures/` |
| 文字层 | TeX 原生；无需 OCR。中文排印用 XeLaTeX + CTeX 的 Windows 字体集（Fandol 在本机 xdvipdfmx 不显示汉字，已实测改用 windows）。 |

## 翻译范围与体例

- 全文翻译：题名、摘要、正文、节/小节标题、34 个图题、脚注、致谢、附录 A。公式、环境、编号、标签、交叉引用、图文件、87 条参考文献原貌保留（参考文献不译）。
- 公式本体的数学符号、上下标、括号、对齐不改；只翻译 `\textrm/\text/\mbox` 内给读者看的自然语言标签，行内 TikZ 两处 `crystal κ` 节点改“晶体 κ”。原始 PDF 图内英文轴标不动。
- 源文疑似错误/笔误照录公式与引用键，在译注或疑点清单说明；行文明显笔误按上下文顺译。
- 专名保留 Yangian、BPS、Calabi–Yau、Serre、Drinfeld、MacMahon、Kähler、OPE；quiver=箭图，crystal melting=晶体熔化，plane partition=平面分拆，bond factor=键因子，charge function=荷函数，truncation=截断。

## 交付状态

- [x] 八份分稿并行初译（part01–part08）。
- [x] 八份分稿独立第二轮交叉审校；组长复核术语与统一。
- [x] 结构校验八份 PASS；有意编辑性差异逐项留痕。
- [x] XeLaTeX 多遍编译：126 页；无 error、无 undefined、无 Missing character。
- [x] 修复中文行文新增的 6 处段落越界与关系框越界；33 overfull/1 underfull 多为原稿固有宽公式/TikZ，已在 QA 报告披露。
- [x] 项目资料卡五件套（`资料卡/00–04`）。
- [x] 机器可读卡集 `datasets/sy0156/`：15 张，`draft`，schema strict 校验待记录。

## 已知风险

1. 译稿经两轮交叉审校但未由领域专家署名认证，研究引用请回查英文原文。
2. 原稿本身有宽公式/TikZ 警告，未改公式内容。
3. JSON 卡片是全稿子集（不是逐段全量）；全部 `draft`，不可冒充 reviewed evidence。
