# HANDOFF — SY02-60《相对朗兰兹对偶》

> 交接班文档。每次班次结束更新：做到哪、下一步、坑。**没做完就写没做完，不许写「基本完成」。**

## 当前状态（2026-12-09 00:35，通宵班）

- 阶段：**翻译中**（8 名译者并行，按 chunk 分工）
- 已建：43 块骨架（改写作者 arXiv 源码）、preamble（ctex/amsart/术语/译注/页锚宏）、main.tex（五部分 + 附录 + 参考文献）、glossary.tsv（132 条）、definitions.tsv、通读笔记、疑点清单（未解 0）、43 张契约卡（状态已审·结构层）、chunks.json 43 块
- G0 闸门：**通过**（`translate_kit.py gate`）
- 分工：tr-a ch01–06｜tr-b ch07–11｜tr-c ch12–15｜tr-d ch16–20｜tr-e ch21–23｜tr-f ch24–27｜tr-g ch28–33｜tr-h ch34–43

## 下一步

1. 各块 `verify_chunk.py` 转 OK（0 error / 0 Missing character / 中文≥55% / Overfull ≤5）
2. 合并、bibtex + makeindex、xelatex ×3 出 PDF（`成品/`），核页数与底本 474 页、图表齐全
3. 质检抽样：对照底本页图抽查公式/定理/交叉引用；修 4 条机检悬空引用（3 条是 `\label` 被换行切断的假阳性，1 条 `part:structure` 已在 main.tex 补 label）
4. 回填 `_meta/每日翻译计划.tsv`、`_meta/几何Langlands讲座清点.tsv`、`RELEASE_REGISTER.csv`、`03_translations_meta/SY02-60/投稿信息.md`
5. `make_stats.py --write` + `tools/build_site.py`，`git push atomgit master:main`

## 坑（踩过的）

- 作者源码 `\documentclass`/`\newcommand` 只在 BZSVpaper.tex；切块时若整文件当正文会重复 documentclass → 已用 build_skeleton 剥掉导言区。
- `abstract` 在 amsart 里必须在 `\maketitle` 之后；本工程手工排标题+摘要，不用 `\maketitle`。
- `nomencl`+`makeindex` 组合会卡批量模式 → 已改用 `\index`+`\printindex`，索引在成品里可能为空（可接受，索引非本期必交）。
- `\label\n{shear crux}`、`\ref{constructible\nsheaf theories}` 是作者原文换行，LaTeX 能解析，机检会误报。
- PDF 页图/文本层属 L4，不入库；`_bsv_build/` 在仓外，用完即删。
