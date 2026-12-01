# ch17b 交接单

**状态**：完成（待合册复核）
**范围**：§17.3–§17.4，含 §17.2.14 末段承接；原书 pp.300–309（p.310 为空白页），底本 PDF p-312–p-321
**块边界**：承 ch17a（§17.2.14 在 p.299 中途收束），**不写 `\chapter`**，首行即无段号续文「因此，我们只对 $\Ker a\hookrightarrow\hat\fg\otimes\OO_Z$ 取……的余不变量」；块尾为 p.308 收束句「……但这已超出本书的范围。」＋§17.4 文献注记五段＋`\endgroup`。

## 交付物

| 文件 | 内容 |
| --- | --- |
| `源码/chunks/ch17b.tex` | §17.3（17.3.1–17.3.20，含定理 3、引理 2、证明 3、注 1）＋§17.4 文献注记；597 行；3 条 `\tag` 编号式（(17.3.1)–(17.3.3)）、20 条无编号显示式、1 幅 tikz 插图（p.301）、1 幅 `array` 交换图（p.307）、6 条 `\zhnote`、8 处 `\term`；无 `\ref`（跨块引用全写文字） |
| `工程文件/block-reports/ch17b-report.md` | 结构对照（25 行）、公式核对清单（26 条，含页面图逐字核对）、双波浪号记号考据、译注清单、新增术语、笔误与疑点、排版说明、未决事项 |
| `工程文件/block-reports/ch17b-formula-fixes.tsv` | 8 条：5 条照排＋【原文如此】＋脚注（`R=\Spec\C[\epsilon]/(\epsilon^2)`、$z_\rho$、p.304 漏 tilde、$\mathcal X'_{g,1}$、漏帽），2 条同类简写照排备查（p.308 两处），1 条英文拼写误（coinvariats） |
| `工程文件/work/handoff/ch17b.md` | 本文件 |
| `工程文件/work/glossary.tsv` | 末尾追加 10 行（8 个 `\term` 词＋anchor map、TDO 两个补缺）；既有行未动 |

## 自检结果

```
tools/check_chunk.py ch17b
error 0 | undefined 0 | missing char 0 | Overfull 0
check_ch17b.pdf: 8 pages
```

- 页数：`_build/ch17b/check_ch17b.log` 的 `Output written on ... (8 pages`；原书 10 页正文（300–309），中文排版更密，页数差不是漏译。脚本页数正则被含空格与换行的超长路径破坏，显示「页数 ?」，与 ch16b/ch17a 同。
- **渲染方式**：`pymupdf`（`page.get_pixmap(dpi=110)`）逐页导出 PNG 目视 8 页，中文、公式、脚注均正常。本机 poppler 缺 Adobe-GB1，`pdftoppm` 会整页丢中文字形；ch17a 用 `mutool draw`，两种都可以，**不要用 pdftoppm 判断「缺字」**。
- 目视结论：无溢出、无缺字；6 条脚注都落在被注页（p.1、p.3、p.4、p.5、p.7 各一，p.7 有两处页码相邻）；插图与交换图均在版心内。

## 记号铁律（合册时不可全局替换）

1. **$\widehat V_{\mathrm{stab}}$ 是「帽」不是「波浪」**：p.300 通篇 `\widehat V_{\mathrm{stab}}`，与后文 $\widehat V$ 的用法一致；不要批量替换成 `\widetilde`。
2. **$\C_1$ 是空心 C**：一维表示 $\C_1$、诱导表示 $\Ind_{U(\mathfrak k\oplus\C\mathbf 1)}^{U(\hat\fg)}\C_1$；其中的 $\mathfrak k$ 是**哥特体 k**，不是普通斜体 $k$。
3. **$\hat{\mathfrak l}$ 只出现一次**：p.300「设 $\hat\fg$ 是李代数 $\hat{\mathfrak l}$ 的李子代数，并给定 $\hat{\mathfrak l}\otimes\OO_Z$ 的子层 $\tilde{\mathfrak l}$」；17.3.10、17.3.20 里的 $\mathfrak l$ **无帽**（原书即如此），不要统一。
4. **双波浪号**：§17.3.20 的「带非零切向量模空间」写作 `\widetilde{\widetilde{\mathfrak M}}{}_{g,n}`，与带形式坐标的 $\widetilde{\mathfrak M}_{g,n}$ 是两个不同对象（原书用两层 wide-tilde，见 report 的字符层考据）。合册时若换字体/引擎，需目视确认两条波浪仍可分辨。
5. **$z_\rho$ 与 $z$ 并存**：p.302 首次出现 $(X_\rho,x_\rho,z_\rho)$，其后一律 $(X_\rho,x_\rho,z)$。照原书，已加脚注 3 说明，**不要统一改写**。
6. **$\mathcal D$ 家族**：$\mathcal D_Z$（普通微分算子层）、$\mathcal D'_Z$/$\mathcal D'_S$（TDO 层，撇号）、$\mathcal D_c$（中心荷 $c$ 的 TDO 层）、$\Delta(V)$ 与 $\widetilde\Delta(V)$。四处不可混。
7. **$\bigwedge$ 作代数名**：$\bigwedge$ 是 §5.3.1 的自由费米顶点超代数（不是 $V$ 的花体），$\widetilde\Delta(\bigwedge)$、中心荷 $c(\mu)=-2(6\mu^2-6\mu+1)$。
8. **`\statement` 后接行内公式要加控制空格**：`\statement{定理}{17.3.11}{}` 的正文以 `$` 起头时，写成 `\ $\mathcal U(V)_{\mathrm{out}}$ …`，否则排成「17.3.11.$\mathcal U(V)$」。本块仅此一处。
9. **无标题编号段**：17.3.10 原书只有编号没有标题，用 `\par\medskip\noindent\textbf{17.3.10.}\ 现在照……`（沿 `chunks/ch11.tex:40` 的写法），不要用 `\para{17.3.10}{}`——后者会多印一个句点。

## 合册注意

1. **节号**：单块 check 构建把 `chapter` 置 16 再 `\section`，预览显示「16.3 曲线的模」「16.4 文献注记」；合册时 ch17a 的 `\chapter{顶点代数与模空间 I}` 已把计数器推到 17，实际排 17.3 / 17.4。不是错误，勿改。
2. **无 `\label` 冲突**：本块只有 `sec:17.3`、`sec:17.4`、`eq:17.3.1`–`eq:17.3.3` 与 6 个 `\stmtlabel`（`thm:17.3.2`、`rem:17.3.3`、`thm:17.3.6`、`thm:17.3.11`、`thm:17.3.13`、`thm:17.3.19`），全部新建，未改既有 label。
3. **跨块引用全写文字**：§6.2.3、§6.5.4、§9.2.5、§9.2.7、§10.1.2、§10.1.3、§17.2.6、§17.2.12、§17.2.14、§19.6.5、§A.3.3、(5.3.8)、(7.2.3)、注 9.3.10、引理 6.5.6、定理 6.5.4、定理 9.2.6、定理 10.3.1、定理 17.3.2。合册若要统一改成 `\ref`，需另起全库替换轮次。
4. **脚注编号**：6 条 `\zhnote` 自动编号；合册后编号会随前文脚注数变化，勿在正文硬写「脚注 3」之类（本块正文与 report 里的编号只用于说明）。
5. **图**：p.301 插图无 caption（照 ch10a 的无题图样式），图下 `{\small\srcpage{301}}`；p.307 交换图用 `array`，未编号、未加 caption，与 ch17a 的「无编号显示式」处理一致。
6. **笔误复查**：5 条已加脚注、2 条只登记（p.308 的 $\mathfrak M_{g,n}$ 简写，与脚注 4 同类）。若合册要求每处都加注，需再补两条；若要求统一改写为 $\widetilde{\mathfrak M}_{g,n}$，需与 report 结论一并调整。
