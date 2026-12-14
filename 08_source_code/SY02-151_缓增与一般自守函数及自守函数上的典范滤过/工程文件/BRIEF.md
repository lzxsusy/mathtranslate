# 工程简报 · SY02-151

## 交付物

| 项 | 路径 |
|---|---|
| 成品 | `成品/SY02-151_缓增与一般自守函数及自守函数上的典范滤过.pdf` |
| 源码 | `源码/main.tex`、`源码/chunks/ch01–ch10.tex`、`源码/refs.tex`、`源码/front/导读.tex` |
| 资料卡 | `资料卡/00-速览.md`、`01-概念.tsv`、`02-命题.tsv`、`03-条款索引.md`、`04-术语文献勘误.md` |
| 工程记录 | `工程文件/work/{通读笔记.md,疑点清单.tsv,glossary.tsv,definitions.tsv,chunks.json,contracts/}` |
| 发表元数据 | `03_translations_meta/SY02-151/投稿信息.md` |

## 底本

- Gaitsgory–V. Lafforgue–Raskin，*Tempered vs generic automorphic functions and the canonical filtration on automorphic functions*，arXiv:2603.26925v2（2026-04-14），46 页，math.NT。
- 文件：`工程文件/work/底本.pdf`（46 页）；LaTeX 电子源在 `工程文件/work/source_en.tex`（以 v2 为准，v3 增补不收入，见 `资料卡/04`）。
- 结构：引言 0.1–0.6 → §1 Poincaré 函数之像 → §2 幂零轨道滤过 → §3 Arthur/Ramanujan–Arthur → 附录 A。见 `资料卡/03-条款索引.md`。

## 分块策略

10 块按源字符数均分（每块约 14K 字符），块界在环境平衡的空行处；每块一张译前契约（已审）。

| 块 | 覆盖 | 源字符 |
|---|---|---|
| ch01 | 引言 0.1–0.2 | 14,153 |
| ch02 | 引言 0.3–0.6 + §1.1 | 14,348 |
| ch03 | §1.2–1.4 | 14,030 |
| ch04 | §1.5–1.6 + §2.1 起 | 14,019 |
| ch05 | §2.1–2.4 | 13,985 |
| ch06 | §2.4–2.7 | 14,142 |
| ch07 | §3.1–3.3 | 13,972 |
| ch08 | §3.4–3.6 | 13,974 |
| ch09 | §3.6–3.7 + 附录 A.1–A.3 | 13,966 |
| ch10 | 附录 A.4–A.6 | 7,451 |

## 译文要点

- 定理环境沿用原文 `[subsubsection]` 编号（0.1.1、1.3.10、A.4.3 等），与原书一致。
- `\ssec{}` / `\sssec{}` 空标题照排（只出编号），有标题的译中文。
- 页边 `\ysrc{p}` 锚定底本 PDF 页（用 `marginnote`，避免 `\marginpar` 推移脚注）；译注 `\zhnote{[来源：…]}`。
- 原文 `\appendix` 保留，附录 A 自动编号。
- 版本：以 v2 底本为准；v3 的增补（K. Lin 注、NSF 致谢、2.7.3 拆条、ℓ-无关表述）不收入。
- 质检：xelatex 三遍 0 error / 0 Overfull / 0 Underfull / 0 Missing character；`translate_kit.py gate` 与 `check` 通过。
