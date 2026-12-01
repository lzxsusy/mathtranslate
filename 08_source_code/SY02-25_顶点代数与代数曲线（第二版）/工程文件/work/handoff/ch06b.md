# ch06b 交接单

**状态**：完成（待合册复核）
**范围**：第 6 章 §6.5–§6.7，并前置 §6.4 尾部（6.4.8 证明末句、6.4.9 例）；原书 pp.111–120（底本 PDF p-123–p-132）
**块边界**：起于 p.111 首行「This expression coincides with $Y(A,z)dz^\Delta$ by Proposition 6.4.4」（6.4.8 证明的最后一句，直接承接 ch06a，故本块开头**不加** `\statement{证明}` 头），止于 p.120 末句「…都归功于 E. Frenkel。」。**§6.8 起（p.121）归 ch07**，本块未越界。

## 交付物

| 文件 | 内容 |
| --- | --- |
| `源码/chunks/ch06b.tex` | 全块译稿，578 行、汉字 4 453 个；6 条编号公式、49 组无编号 display、12 条编号断言、9 个 `\para`、3 条 `\zhnote`、8 处 `\term` |
| `工程文件/block-reports/ch06b-report.md` | 结构对照（25 项）、公式核对清单（逐页 22 组）、笔误表（2 条）、新增术语（7 条）、疑点（9 条）、自检结果 |
| `工程文件/block-reports/ch06b-formula-fixes.tsv` | 2 条原文笔误（p.111 的 $k\ne-h^\vee$、p.113 直和号漏 $V_n$） |
| `工程文件/work/handoff/ch06b.md` | 本文件 |

## 自检结果

```
tools/check_chunk.py ch06b
error 0 | undefined 0 | missing char 0 | Overfull 0
Underfull 1（lines 477–479，badness 1946，`\mbox{L.~Takhtajan}` 不可断行）
xelatex: Output written ... (9 pages)
```

- 逐页目视（PyMuPDF 110 dpi 渲染）9 页：版式正常、无缺字、无公式越界；3 条脚注均落位，每条 ≤4 行。
- 页数：工具显示「页数 ?」是日志路径折行导致解析失败，实际 9 页（preamble + 本块），非原书 10 页。
- 编号：`eq:6.5.1`–`eq:6.5.4`、`eq:6.6.1`–`eq:6.6.2` 齐全且顺序与原书一致；`sec:6.5`/`sec:6.6`/`sec:6.7`、`def:6.5.1`、`thm:6.5.4`/`6.5.6`/`6.6.3`/`6.6.7`/`6.6.9`/`6.6.10` 共 16 个 label。

## 合册注意

1. **不写 `\chapter`**：本块承接 ch06a 的 `\chapter{顶点代数丛}`（章号 6），开头只有一句续句 + `\statement{例}{6.4.9}{}`，随后才是 `\section{主构造}`。
2. **节计数器**：块首有 `\setcounter{section}{4}`（合册时 ch06a 结束时本已为 4，属空操作），为的是单块编译时 §6.5 从 5 起编号。`check_chunk.py` 对无 `\chapter` 的 b 块只把章号设为 5，故单块编译显示 5.5/5.6，**合册后为 6.5/6.6，无需改动**。
3. **label 依赖**：块内公式引用用 `\eqref`（10 处）；跨块引用一律写原书编号文本（命题 6.4.7、关系 (6.3.5)、推论 6.1.6、推论 19.4.14、§6.1.2、§6.2.3、§9.1.2、第 8 章、第 17 章、第 19 章），不依赖其他块是否已挂入，`undefined` 恒为 0。
4. **花体区分**（合册排版检查重点）：顶点代数 $V$、丛 $\mathcal V$、对偶 $\mathcal V^*$、截面 $\mathcal Y_x$、一般向量丛 $\mathcal E$、空间 $\mathcal F(V)$。文字层把前四者都拉平成 `V`/`Y`，已逐一按页面图改正。
5. **特殊写法**：
   - 6.5.7 的 Lie 代数元素用粗体 `\mathbf v`（p.127 原书即粗体），勿改回 $v$。
   - `\nu_0(y)^{t\partial_t}`、`v_0^{t\partial_t}`、`v_0(z)^{-L_0}` 是算子幂记号，照排为上标，另有译注解释，勿展开成 `\exp`。
   - `\Aut\OO` 在 §6.7 首段作 `\underline{\Aut}\OO`（ind-群符号），别处不加下划线。
   - `\operatorname{Im}\nabla` 勿写成 `\Im\nabla`（后者是 ℑ 花体）。
   - `\imath_z`、`\imath_w` 用 `\imath`（无点 i），与原书一致。
6. 未改动 `preamble.tex`、`main.tex`、其他 chunk；只在 `work/glossary.tsv` 末尾追加了 7 行。
7. `\span` 类跨块计数（如 `\ref{ch:6}`）本块未使用；若 ch06a 的章 label 名不同，合册时请以 ch06a 为准。

## 需要负责人决定的事

1. **2 条笔误是否回改**：按块规范一律「照排 + 页下【原文如此】+ `\zhnote`」，若出版方要求径改，需同步撤注并留痕（tsv 已备「应为」列）。
2. **$V_k(\fg)_x$ 的字体（块间唯一记号冲突）**：原书 p.111 与 ch06a 都用正体 $V$；但 ch06a 第 26 行译注把「在 $x$ 处扭过的真空模」改记作 $\mathcal V_k(\fg)_x$，并在该块沿用 14 处。本块按原书作 $V_k(\fg)_x$（3 处：p.111 的典范等同式及上下文）。**建议按原书统一回正体**（即改 ch06a，同时撤掉其第 26 行译注中的字体约定）；若改本块更省事，只需把这 3 处改成 `\mathcal V_k(\fg)_x`，文字不动。
3. **页眉**：preamble 的左页眉取 `\leftmark`（由 ch06a 的 `\chapter{顶点代数丛}` 设定），右页眉固定为书名「顶点代数与代数曲线」。本块无 `\chapter`，单块编译时左页眉为空属正常；合册后自动显示「顶点代数丛」，无需在本块设置。

## 核版提醒

- 预览 PDF **不要用 poppler/Ghostscript**（缺 Adobe-GB1 CMap，中文会整段空白），用 PyMuPDF 或 SumatraPDF/Edge。
