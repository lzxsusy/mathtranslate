# HANDOFF — SY02-60《相对朗兰兹对偶》

> 交接班文档。每次班次结束更新：做到哪、下一步、坑。**没做完就写没做完，不许写「基本完成」。**

## 当前状态（2026-12-09 01:10，通宵班 —— 本期已交付 v1.0）

- 阶段：**已完成**（全 43 块译毕、构建通过、台账/站点回填、已推 atomgit main `d3148afb`）
- 成品：`成品/相对朗兰兹对偶_中译注本.pdf`，**461 页**（底本 474 页），xelatex 三遍 **0 error / 0 Overfull / 0 Missing character / 0 undefined refs / 0 undefined cites**
- 结构：5 部分 18 章 + 附录 A–E + 目录 + 索引；354 条编号条目；术语 133 条对齐；`\srcpage` 页锚 176 处
- 台账：`_meta/每日翻译计划.tsv`（seq=10 → 已完成）、`_meta/几何Langlands讲座清点.tsv`（no=2 → 已译）、`RELEASE_REGISTER.csv` 新增 SY02-60 行、`03_translations_meta/SY02-60/投稿信息.md`、`版权与署名.md`
- 资料卡：`资料卡/00-速览.md`（结构地图 + 术语 + 文献地位）、`01-导引与核心定义.md`、`02-主要定理清单.md`、`03-阅读路径.md`、`04-术语文献勘误.md`
- 统计/站点：`make_stats.py --write`、`tools/build_site.py` 已跑；MANIFEST 已重算

## 下一班可做的（非阻塞）

1. 抽检精读：ch6（几何 Satake）、ch8（Plancherel 代数）、ch12（整体猜想）建议人工对照底本再核一遍公式与定理编号。
2. 索引质量：现为英文/数学键的 `\index{}`，如需中文索引可做一轮键名规范化（`preamble.tex` 的 `\indexsetup` 已就位）。
3. 未决事项（见 `资料卡/04-术语文献勘误.md` 第五节）：ch29 与原文若干非逐字符差异、显示式内英文 `\mbox` 统一译否、`\yizhu` 全书 0 处（如需译注可整书补）。

## 坑（踩过的）

- 作者源码 `\documentclass`/`\newcommand` 只在 BZSVpaper.tex；切块时若整文件当正文会重复 documentclass → 已用 build_skeleton 剥掉导言区。
- `abstract` 在 amsart 里必须在 `\maketitle` 之后；本工程手工排标题+摘要，不用 `\maketitle`。
- `nomencl`+`makeindex` 组合会卡批量模式 → 已改用 `\index`+`\printindex`（`\label{index}` 由 `\indexsetup{othercode=…}` 产生）。
- `translate_kit.py check` 只扫 `chunks/`：`\label{part:structure}`（在 main.tex）与 `\label{index}`（preamble 生成）必报「悬空引用」，属工具误报；作者原文换行切断的 `\ref`/`\label` 已就地合成一行。
- PDF 页图/文本层属 L4，不入库；`_bsv_build/` 在仓外，用完即删。
- 大文件手写 `\begin{equation}` 时注意 `Overfull \hbox`：`\xymatrix` 宽图需 `\resizebox` 或拆行（ch31/ch33 的多行箭头图已按此处理）。
