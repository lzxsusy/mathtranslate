# intro_b 交接单

- 块：`intro_b`（原书 pp.6–10；PDF 18–22）
- 产物：`源码\chunks\intro_b.tex`（189 行，正文汉字 3682）、`工程文件\block-reports\intro_b-report.md`、`工程文件\block-reports\intro_b-formula-fixes.tsv`（表头 + 16 行）
- 编译：error 0 | missing char 0 | Overfull 0 | Underfull 0 | undefined 1（仅 `ch:1`）| 4 页

## 一、接续（最要紧，合书前必须核）

本块**不含** `\chapter`，正文从 intro_a 的截断句续写：

- intro_a 末句应为「……可以等同于」，**不带句号**；
- intro_b 首句是「X 上 $G$-丛的模空间上"非交换 theta 函数"的空间。」；
- 两句须落在**同一自然段**：intro_a 文件最后一行与 intro_b 文件第一行之间**不要插空行**。`\TeX` 在水平模式遇到 `\input` 文件结束不会补 `\par`，空行会把这句话拦腰断成两段（已用 4 页小样实测）。
- 本文件头部注释与正文之间也未留空行，改动头部注释时请保留这一点。

## 二、编译实况

在 `源码` 目录：

```
python tools/check_chunk.py intro_b
```

- error 0、missing char 0、Overfull 0、Underfull 0。
- `undefined 1`：唯一 `\ref` 指向 `ch:1`（见第四节），单块编译看不到 ch01，合书后正常，不是 error。
- **该脚本报的「页数 ?」不可信**：xelatex 日志把长路径折行，正则匹配不到；真实页数 4（用 PyMuPDF 数，见下）。
- **不要用 `convert_file` 转 PNG 看校样**：本机渲染器缺 Adobe-GB1 CMap，中文会整片空白（ch01 同样如此），那是渲染问题不是丢字。改用
  `python` + `pymupdf`：`page.get_pixmap(dpi=140).save(...)` 中文正常；`page.get_fonts()` 可见 FandolSong/Sans 已嵌入。

## 三、待合并术语（26 条，本块未写 `glossary.tsv`）

| 原文 | 译文 |
|---|---|
| sheaf of coinvariants | 余不变量层 |
| Virasoro uniformization | Virasoro 一致化 |
| Kac–Moody uniformization | Kac–Moody 一致化 |
| Harish-Chandra pair | Harish-Chandra 对 |
| Hecke eigensheaf | Hecke 特征层 |
| Hecke correspondence | Hecke 对应 |
| Ran space | Ran 空间 |
| factorization space | 因子化空间 |
| universal chiral algebra | 万有手征代数 |
| quantum Drinfeld–Sokolov reduction | 量子 Drinfeld–Sokolov 约化 |
| integrable hierarchy | 可积梯队 |
| soliton equation | 孤子方程 |
| coset construction | 陪集构造 |
| orbifold theory | 轨形理论 |
| free fermion vertex superalgebra | 自由米子顶点超代数 |
| boson–fermion correspondence | 玻色–费米对应 |
| rational vertex algebra | 有理顶点代数 |
| twisted module | 扭模 |
| Goddard uniqueness theorem | Goddard 唯一性定理 |
| Reconstruction Theorem | 重构定理 |
| functional realization | 泛函实现 |
| Lie\* algebra | Lie$^*$ 代数 |
| Picard variety | Picard 簇 |
| geometric Langlands conjectures | 几何 Langlands 猜想 |
| Langlands dual group | Langlands 对偶群 |
| Lie algebra cohomology | 李代数上同调 |

已有的 190 行术语表术语全部照用，未改动。

## 四、章引用现状（若统一改成 `\ref` 就靠这一节）

- 正文（不含译注）章引用 31 处：`\ref{ch:1}` 1 处 + 纯文字 30 处；译注内另有 3 处（第 17 章、第 4 章 ×2）；节引用 1 处 `§18.4`。
- 纯文字写法一律是「第 n 章」或「第 n–m 章」，可用 `grep -n "第 [0-9]" 源码/chunks/intro_b.tex` 定位；`第 \ref{ch:1} 章` 是唯一例外，替换时别重复加 `\ref`。
- 依据：契约 `工程文件\work\contracts\intro_b.md:25`「若该章标签已存在，否则用纯文字」＋ 第 40 行「各章标签由 Lead 统一维护」。现全库只有 `ch01.tex` 有 `\label{ch:1}`，故其余全留纯文字。
- 一旦 Lead 补齐 `ch:2`…`ch:20`、`sec:18.4`，本块只需替换，无结构改动。

## 五、需要 Lead 拍板的三件事

1. **`\term`**：本块未用。glossary 把「手征代数」「因子化代数」等的首现登记在 ch19a/ch20a/ch09，导论再加英文夹注会重复。若改成「全书首现必须在导论」，请在本块对应词首次出现处补 `\term`，并删后续章节的标注。
2. **KZ 简称**：本块 p.9 按 glossary 写成「Knizhnik–Zamolodchikov 方程（KZ 方程）」；若 intro_a 已给过简称，删本块括注。
3. **导论编号**：`\chapter{导论}` 若参与编号会占掉「第 1 章」，intro_a 里的字面「第 1 章」将指错。建议导论用 `\chapter*` 或置于 `\frontmatter`（与 intro_a 报告同一风险）。

## 六、不要动的

`preamble.tex`、`main.tex`、其他 chunk、任何既有 `\label`、`glossary.tsv` 均未改；未做 git 操作；底本 PDF 与页面图未复制入库。
