# CHANGELOG — SY02-67（Frenkel–Gaiotto 2020）

## 2026-12-01 v1.0 交付

- **中译本完成**：27 块全部译毕并合稿，86 页；三遍 xelatex 后 0 error / 0 Overfull / 0 Underfull / 0 Missing character / 0 undefined reference。
- **前置件定稿**：手工 `titlepage`（规避 ctexart + abstract 吞作者的问题）、摘要页（罗马 i）、译者说明（ii）、目录（iii–v）、正文阿拉伯页码。
- **字体**：`fontset=windows`（SimSun/SimHei），原因是 fandol 版 PDF 用 poppler 无法抽取中文（Adobe-GB1 缺失）；换字体后中文可复制/检索、字体已嵌入。
- **中文浮动体名**：图 / 表 / 摘要 / 参考文献。
- **唯一 `\xymatrix`** 改为 `tikzcd`（§6 的 A-膜/B-膜方框图）。
- **参考文献**照原文不译（69 条），加 `xurl` 修长 URL 断行导致的 Underfull。
- **48 条译注**：覆盖虚词脱落、括号不配对、符号大小写、拼写、指代交叉引用五类原文排印问题，见 `资料卡/05-原文勘误详注.md`。
- **资料卡**：`00-速览`、`01-结果清单`、`02-论证地图`、`03-条款索引`（脚本生成）、`04-术语文献勘误`（421 条术语 + 69 条文献）、`05-原文勘误详注`；`SY02-67.jsonl` 32 张卡（1 work / 15 concept / 5 conjecture / 3 chain / 2 example / 1 definition / 4 term / 1 errata）。
- **引文校验**：32 条 `evidence_quote` 全部经 `tools/check_quotes.py` 回原文核对，0 条不匹配。
- **清理**：散落的 ch08/ch18 调试脚本移入 `tools/_scratch/`。

## v1.1 勘误更正（2026-12-01）

- 译注 19 由「原文号错」改为「读法辨析」：$\ka/(q\ka-1)$ 是核的扭变，$\ka/(1-q\ka)$ 是函子定义域的层级，按 §4.2 的 $F^{G,g}_\kappa\in D_{-\kappa,g(\kappa)}$ 约定二者相差一负号，并非笔误。
- `资料卡/05-原文勘误详注.md` 改为「47 条勘误 + 1 条读法辨析（#19）」，统计段重写。
- `资料卡/SY02-67.jsonl` 的 errata 卡同步更新。
- 重编 86 页，0 error / 0 Overfull / 0 Underfull / 0 Missing character；发布仓推送 `8f7527c1`（AtomGit + Gitee）。

## 待办（下一版）

- 若发布：更新 `C:\Users\admin\Desktop\数译发布\gitee_shuyi\RELEASE_REGISTER.csv`，push 到 AtomGit（`git push atomgit master:main`）。
- 可选：把 §6.1 的 A/B 膜变体逐条补进 `SY02-67.concept.brane` 的 caveat；给 PDF 加 `hyperref` 的 `pdfauthor`/`pdfkeywords` 元数据。
