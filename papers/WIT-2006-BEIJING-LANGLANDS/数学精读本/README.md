# W06 数学精读本 v1.1

> **为回应“v1.0 太像翻译专刊，应把数学内容突出”而重编的版本。** v1.0《版式标注中英对读校注本》保留为语料档案；本册是主推的**数学优先版**。

成品：[`../deliverables/WIT-2006-BEIJING-LANGLANDS_数学精读本_v1.1.pdf`](../deliverables/WIT-2006-BEIJING-LANGLANDS_数学精读本_v1.1.pdf)
（**60 页**，575,434 字节，SHA-256 `a4e9b455e570211bc0eb9367e22f2e35cc79bae07175e94586bfe0e9cfa8a3a8`）。

## 这一版改了什么

| 维度 | v1.0 语料/对读本 | v1.1 数学精读本 |
|---|---|---|
| 第一眼 | 版式说明、样式戳、批注框 | **数学导读 → 每页顶部「数学焦点」** |
| 前置 | 编校说明（重在底本、版式、批注体例） | **5 页数学导读**：扭化→紧化/镜像→线算子/膜→Hecke→$D$-模，关键公式与三句防误读 |
| 每页顶部 | 无 | **「数学焦点」编者提要**（48/48 页；其中 41 页带独立公式或断言） |
| 原文 | 原色 + `#hex · pt · 斜体/对齐/flags` 样式戳 | 原色排印、**去掉样式戳**，让威腾自己的强调直接呈现 |
| 参考译文 | 与原文争主次 | **小字灰，居原文块下**，保留但不抢戏 |
| 页末注记 | 全部 83 条批注（排版类 40 条最占篇幅） | **只展示数学 13 + 物理 9 = 22 条**；其余 61 条辅助批注退居 data 与 v1.0，附录 C 只列排版索引 |
| 附录 | 页目/术语/批注索引 | A 48 页数学主题索引；B 关键公式与断言速查；**C 版式校勘档案索引（不占正文）** |

正文 PDF 页 7–54 仍是底本 p.1–48，**一页对一页**；页眉 `底本 p.N / 48`，页脚本册页码；无孤行续页。

## 文件

```
数学精读本/
├── README.md               本文件
├── math_core.tsv           48 页「数学焦点」人工源稿（slide/act/theme/formula/core）
├── math_core.jsonl         同上的机器可读派生（editorial:true）
└── 源码/
    ├── main.tex            XeLaTeX 主控（由 tools/build_math_reader.py 生成）
    ├── preamble.tex        v1.1 数学优先版式（青绿数学焦点框、灰小字译文）
    ├── generated_colors.tex
    ├── front/cover.tex     封面（手写）
    ├── front/guide.tex     5 页数学导读（手写）
    ├── slides/m01–m48.tex 逐页生成：数学焦点 + 原文原色 + 小字灰译文 + 数学/物理注记
    └── back/appendix.tex  附录 A/B/C（生成）
```

## 数学焦点的来源与边界

- 48 条 `math_core.tsv` 是 **v1.1 新增的编者按层**，明确不是 Witten 的原文，也不改写原文；
  数据 `editorial: true`。每条按底本页的主题写成 1–3 句数学提要，可显示的公式单独放在 `formula` 列。
- 导读与提要依据 Witten 幻灯片（底本页码逐段可选）与仓内 SY02-37《Kapustin–Witten》中译注本
  （GLOSSARY、思路导读、译注汇编）；少数**超出幻灯片原式**的展开已标 $\dagger$ 并在正文说明
  （例如 p.21 的 $\Psi=\operatorname{Re}\tau+i\operatorname{Im}\tau(t-t^{-1})/(t+t^{-1})$ 取自 SY02-37 译注）。
- 原文/译文/数学物理注记仍来自 `data/w06_blocks.jsonl`、`data/w06_annotations.jsonl`（v1.0 冻结数据，未改）。
- 本册对“物理推导”的定位不变：它**不是**几何 Langlands 的数学证明；p.47 的“给出 $D$-模”只陈述一个方向。
- 版式工程细节没有丢：仍在 v1.0 成品、`工程文件/work/layout/`、`data/w06_annotations.jsonl`（含 40 条排版批注）
  与 `layout_audit.tsv`；v1.1 只是将它们从数学阅读动线上移走。

## 复现

```powershell
cd papers/WIT-2006-BEIJING-LANGLANDS
python -X utf8 tools\build_math_reader.py
cd 数学精读本\源码
xelatex -interaction=nonstopmode -halt-on-error main.tex   # 连跑三遍
```

依赖：MiKTeX XeLaTeX、ctex(fontset=windows)、tcolorbox、longtable、amsmath、hyperref 等；
不依赖底本 PDF 或页图（只读 data/ 与 math_core.tsv）。生成器复用 `tools/build_tex.py` 的 LaTeX 转义与 Unicode 数学符号处理。

## 质量状态

- 生成器：`[OK] math-reader: slides 48, math/physics notes kept=22, formulas=41, colors=18`。
- XeLaTeX 三遍 exit 0；0 error、0 Overfull、0 Underfull（正式日志口径）、0 Missing character、0 Undefined、0 Warning。
- `pdfinfo`：60 页、575,434 字节；`deliverables/...v1.1.pdf` 与 `数学精读本/源码/main.pdf` 同 SHA-256，`.sha256` sidecar 一致。
- 全 60 页 `pdftotext -layout` 对账：PDF1 封面；2–6 导读（ii–vi）；7–54 底本 p.1–48 一页对一页；55–60 附录 A/B/C；无续页。
- 目检：封面、导读 5 页、高风险公式页 p.21/p.23/p.35/p.45、封面页 p.1/p.48、附录三部分首末页；版式与公式显示正常。
