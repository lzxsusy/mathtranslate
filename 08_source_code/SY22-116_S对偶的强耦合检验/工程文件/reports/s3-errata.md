# s3-errata 报告

- 角色：S3 资料卡起草员 s3-errata，只负责术语、文献与原文勘误；只写 `资料卡/04-术语文献勘误.md` 与本报告，未改其他文件，未做 git，未跑 xelatex，未联网。
- 最新基线：按 Lead 2026-12-26 修订后 `S3_事实基线.md`；成品 55 页、809400 字节、SHA-256 `d8ab7e339d7f77b4f11d8660fed00443c0ad67400c06c778ef58fa95c86da9b3`，同字节同哈希于 `源码/main.pdf`；汉字 38205。旧数字未写入。
- 术语表：45 条核心术语，逐条给出 glossary 数据行、英文、冻结中文、等级/来源、**实测底本 PDF 首见页**；不造 TERMS 号，不改 glossary。45 条均在 p001–p100 文字层检索并回读上下文；11 条与 glossary「首次出现」列有页码口径差异（Montonen–Olive duality、Yang–Mills theory、supersymmetric Yang–Mills、topologically twisted、instanton、instanton number、dual group、magnetic flux、signature、mass gap 等，另 Kähler manifold 的独立首见为 p10），已在 §1.1 明列。
- 勘误条数：**33 条**（E01–E33）：A 表英文拼写/排印/措辞 15 条（E01–E15），B 表公式/记号/疑似指代 18 条（E16–E33）。判性汇总：确认的拼写/排印小疵 14 条（含 E17 多逗号）；**疑似未确认 14 条**（E16、E18–E22、E24–E25、E28–E33）；记号张力 2 条（E23、E26）；仅登记未判 1 条（E27）；非误文风/人名顺序观察 2 条（E14、E15）。逐条已核底本页、规范源行，并尽量给出原始 arxiv 源行；全部原文照源未改、未擅补数学。
- 补充 E33：按 s3-props 实测线索回核 p042、p060、p063。p042 式 `vardef`（原印 (3.7)）为 `c=24s+w`；p060 明说 “If we pick s=2”；p063 却写 “Since w=-24 and s=-2 … c=24”。按 w=-24、s=2 得 c=24，按 s=-2 得 c=-72，属原稿数字/符号张力，**照源未改**，列为疑似未确认（y05 泛称条下），已补入资料卡 E33；未改译文。
- 文献：`refs.tex` 62 个 `\bibitem`（p098 [1]–[25]、p099 [26]–[46]、p100 [47]–[62]）；只照录、不译不改、未逐条外部核验。已写清 `switten` 重复（原源 451/3814；规范键 `switten`=[35]、`switten2`=[58]）与两题名差异（[35] “Supersymmetric…”；[58] “Supersymmetry…”），以及 [59] 底本作 `Nucl.Phys.B300 (1999) 360` 的年份张力（不是 Phys. Rev.，仅记原文、未外核）。
- 术语口径：Euler characteristic→欧拉示性数、local operator→局部算子、vacuum degeneracy→真空简并度等有 glossary 依据；`modular object`→模对象、`bulk`→体、`resolution`→消解、`simply laced`→单边型/单链、`level`→level 1/能级 1 等仅 handoff/审校建议且 glossary 未收，Lead 尚待冻结；现行译文 `simply laced` 与 `level` 仍两套并存，`局域算子` 在 ch20 尚存 1 处、Stieffel 拼写在 ch11/ch21/ch22 尚存 4 处，均列为一致性风险（只登记，未改）。
- 核对情况：本卡重数 `\cite` 92 命令/113 键次、`\eqref` 226、`\bibitem` 62与基线一致；复核文件长度/哈希一致；`glossary.tsv` 236、`definitions.tsv` 25、`疑点清单.tsv` 8（y05 仍「未解（非阻塞）」，本卡未回写）。另自 `arxiv_src` 4813 行原件与 `src_chunks` 定位所有源行；式号对照 `main.aux`（成品号）与原印页号。
- 风险／局限：疑似项（尤其 E33 符号张力、E28 交叉引用、E29 `/k+N-1` 括号、E21/E22 指标）须 Lead 最终裁定是否加译注；首见页基于 `work/pages` 文字层 normalization + 上下文回读，未逐页做页图图像级核验；未做任何外部文献/DOI/arXiv 元数据核验，也未独立证明原文数学。所有「疑似」未写成定论。
