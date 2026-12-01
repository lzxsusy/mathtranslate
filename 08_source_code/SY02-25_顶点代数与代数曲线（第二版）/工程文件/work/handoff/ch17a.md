# ch17a 交接单

**状态**：完成（待合册复核）
**范围**：第 17 章章首 + §17.1–§17.2，原书 pp.291–299（底本 PDF p-303–p-311）
**块边界**：本块是第 17 章首个块，起于 `\chapter{顶点代数与模空间 I}` + `\label{ch:17}`，止于 p.299 末句「如 (A.3.5) 中那样，并带有自然的李代数胚结构。」**ch17b 自 §17.3（p.300）起，不写 `\chapter`**。

## 交付物

| 文件 | 内容 |
| --- | --- |
| `源码/chunks/ch17a.tex` | 章首 + §17.1（17.1.1–17.1.10）+ §17.2（17.2.1–17.2.14），477 行；3 条 `\tag` 编号公式（(17.2.1)–(17.2.3)）、13 条无编号显示式、24 个编号项（引理 5、证明 2、定义 1、注 3、`\para` 13）、4 条 `\zhnote`、2 个 `\term`；无 `\ref`（跨块引用全写文字），式引用用 `\eqref` |
| `工程文件/block-reports/ch17a-report.md` | 结构对照（26 行）、公式核对清单（3 条编号式＋14 条关键无编号式）、译注清单、新增术语、笔误与疑点、排版说明、未决事项 |
| `工程文件/block-reports/ch17a-formula-fixes.tsv` | 2 条：$N(I)$ 的 $\in$→$\subset$（照排＋【原文如此】）、contangent→cotangent（按原意译，备查） |
| `工程文件/work/handoff/ch17a.md` | 本文件 |
| `工程文件/work/glossary.tsv` | 末尾追加 2 条（fusion algebra 融合代数、localization functor 局部化函子）；既有行未动 |

## 自检结果

```
tools/check_chunk.py ch17a
error 0 | undefined 0 | missing char 0 | Overfull 0
check_ch17a.pdf: 7 pages
```

- 页数：`_build/ch17a/check_ch17a.log` 的 `Output written ... (7 pages)`；原书 9 页（291–299），中文排版更密，页数差不是漏译。脚本页数正则被含空格与换行的路径破坏，显示「页数 ?」，与 ch16b 同。
- **渲染坑**（同 ch15b/ch16b）：本机 poppler 缺 Adobe-GB1 语言包，`pdftoppm`/`pdfimages` 会把中文整页丢字；看版面用 `mutool draw -q -r 110 -F png`。已用 mutool 逐页目视 7 页：无溢出、无缺字、4 条脚注均落在被注页。

## 记号铁律（合册时不可全局替换）

1. **半直积**一律 `\ltimes`（U+22C9）：$\Der_0\OO\ltimes\fg(\OO)$、$\Aut\OO\ltimes G(\OO)$、$\Der\OO\ltimes\fg(\OO)$、$\mathcal V^{\mathcal P}=\widehat{\mathcal P}\times_{\Aut\OO\ltimes G(\OO)}V$。
2. **17.2.12 的普通斜体**：公式 $(g\otimes f)\cdot(l\otimes h)=[g,l]\otimes fh+g\otimes(a(g\otimes f))(h)$ 及后文 $l$、$\widetilde l$、$l_s$、$\widetilde l_s$ 的 $g,l$ 是**普通斜体**，不是 $\fg$ / `\mathfrak l`；同段其余 $\fg$ 才是哥特体。原书即不统一，照排。
3. **拓扑生成元**：$\widehat R\widehat\otimes\OO_x$、$\widehat R\widehat\otimes\mathfrak m_x$ 的「帽」在 $R$ 上（`\widehat R\widehat\otimes`），不是整段 `\widehat{}`；$\underline{\Aut}\OO$、$\underline{\Aut}_X$ 用下划线宏 `\underline{\Aut}`。
4. **$\Ad$ 无宏**：preamble 只有 `\ad`（preamble.tex:126）；本块 3 处写作 `\operatorname{Ad}`（$\operatorname{Ad}\rho(\partial_t)$、$\operatorname{Ad}_k(a)$、作用 $\operatorname{Ad}$）。本块未改 preamble。
5. **花体**：$\mathcal V$（顶点代数丛）、$\mathcal M$、$\widehat{\mathcal M}$、$\mathcal V^{\boxtimes n}$、$\mathcal V^{\mathcal P}$、$\mathcal T$、$\DD$（`\mathcal D`）、$\OO$、$\KK$；$\mathfrak M_{g,1}$、$\widetilde{\mathfrak M}_{g,n}$、$\overline{\mathfrak M}_{g,n}$ 用哥特体 M。
6. **17.2.10 的 $\mathfrak k$**：$\Ind^{U(\fg)}_{U(\mathfrak k)}$、$U(\fg)/U(\fg)\mathfrak k$、$\mathfrak k\subset\fg$ 均为哥特体 k。

## 合册注意

1. **`\term` 重复**：`ch18b.tex:17` 有 `\term{fusion algebra}{融合代数}`，但 ch17a（p.291）更早；合册保留 ch17a、删 ch18b 那处。`手征 de Rham 复形` 已在 `intro_a.tex:37` 首现，本块 p.295 只作回指，未加 `\term`；glossary 第 145 行首现列作 ch19a，未改。
2. **块尾**：勿在 ch17a 末补句号或内容；ch17b 首行应从 §17.3 的标题起。
3. **笔误复查**：p.298 的 $N(I)$ 中 $\in$ 已照排并加脚注 3（与 ch01/ch02a 的【原文如此】写法一致，显示「【译注】【原文如此】」）；p.292 的 “contangent” 已按「余切」译出，正文无标记。
4. 本块引用了跨块编号 §6.2.3、§6.5、§6.6、§7.1.1、§7.3.4（命题）、§7.3.8、§7.3.9、§9.2、§17.3.2（定理）、§18.5、§A.2.3、§A.3.2、(A.3.5)、定理 5.5.3、定理 6.6.3，全部写成文字；合册若要统一为 `\ref`，需另起一轮全库替换。
