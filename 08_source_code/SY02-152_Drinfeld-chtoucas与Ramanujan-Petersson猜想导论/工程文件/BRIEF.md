# 工程简报 · SY02-152

## 交付物

| 项 | 路径 |
|---|---|
| 成品 | `成品/SY02-152_Drinfeld-chtoucas与Ramanujan-Petersson猜想导论.pdf` |
| 源码 | `源码/main.tex`、`源码/chunks/ch01–ch03.tex`、`源码/front/导读.tex` |
| 资料卡 | `资料卡/00-速览.md`、`01-概念.tsv`、`02-命题.tsv`、`03-条款索引.md`、`04-术语文献勘误.md` |
| 工程记录 | `工程文件/work/{通读笔记.md,疑点清单.tsv,glossary.tsv,definitions.tsv,chunks.json,contracts/,png/}` |
| 发表元数据 | `03_translations_meta/SY02-152/投稿信息.md` |

## 底本

- L. Lafforgue，*Chtoucas de Drinfeld et conjecture de Ramanujan–Petersson*，Astérisque 243（1997）的**导论**（原书 p.5–13，9 页法文）。
- 文件：`工程文件/work/底本.pdf`（9 页，从 Numdam 公开版 332 页中提取）；页面图版在 `工程文件/work/png/p001–p009.png`。
- 结构：连续散文，无小节；p.5 两个猜想，p.6 主定理，p.7–9 chtoucas 与 Lefschetz 数，p.10–13 与迹公式比较与致谢。

## 分块策略

3 块按页均分（每块 3 页，约 6–7K 字符）；每块一张译前契约（已审）。

| 块 | 底本页 |
|---|---|
| ch01 | p.5–7 |
| ch02 | p.8–10 |
| ch03 | p.11–13 |

## 译文要点

- 底本无 LaTeX 源，文本层有 OCR 损伤；公式一律对照 `png/pNNN.png` 写成 LaTeX，不确定处在译注登记。
- 页边 `\ysrc{p}` 锚定原书页码；译注 `\zhnote{[来源：…]}`。
- 只译导论；五章正文与参考文献不译，正文结束即止。
- 质检：xelatex 三遍 0 error / 0 Overfull / 0 Underfull / 0 Missing character；`translate_kit.py gate` 与 `check` 通过。
