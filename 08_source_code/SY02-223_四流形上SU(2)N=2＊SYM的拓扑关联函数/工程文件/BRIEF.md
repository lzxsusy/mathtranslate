# SY02-223 BRIEF — 四流形上 SU(2) N=2* SYM 的拓扑关联函数（Manschot–Moore）

- 底本：Jan Manschot, Gregory W. Moore, *Topological correlators of $SU(2)$, $\mathcal N=2^*$ SYM on four-manifolds*, arXiv:2104.06492v1 [hep-th]，169 页（PDF 页即本工程 `p.N` 口径；印刷页脚通常 N−1）。
- 工程根：`08_source_code/SY02-223_四流形上SU(2)N=2＊SYM的拓扑关联函数`；底本、作者源 `2starUplane_v21arXiv.tex`（9419 行，正文行255–8351，内联参考文献行8356–9414）、原图 `fundgamma2F.pdf`、逐页文本、fulltext、pages/excerpts 均位于 `工程文件/work/` 的 L4 区，不入仓。题名目录用全角 `＊` 替代 Windows 非法 `*`，文档内规范题名仍为《四流形上 SU(2) N=2* SYM 的拓扑关联函数》。
- 目标：按仓库标准全文译为中文译注本 + 资料卡五件套 + 独立QA + gate/contract/check_delivery + RELEASE_REGISTER + 仅本任务路径提交推送；宁少勿虚报。
- 结构：30 块，按作者源自然节界切分，覆盖 §1–§9、致谢、附录 A–D；范围与分工见 `_meta/并行翻译批次_2026-12-21_Moore_SY02-223.md` 与 `work/chunks.json`。参考文献186条保持英文原貌转存 `源码/refs.tex`，不译。
- 译法：原 JHEP3 源改 amsart+ctex(fandol)，沿用作者数学宏（`\CN,\CM,\CF,\bfmu,\fs` 等不改名）；恢复 JHEP3 按节公式编号 `\numberwithin{equation}{section}`。只译自然语言；全部公式、上下标、编号、label/ref/eqref/cite、表格/图结构照源；原图 `fundgamma2F.pdf` 入 `源码/figures/`。作者以 `\\` 手排的52处正文换行改 `\par`、删1处单式末尾非法 `\\`，属机械兼容不改数学。
- 关键术语：wall-crossing=穿墙；topological twisting=拓扑扭曲；topological correlator=拓扑关联函数；almost complex structure=殆复结构（ACS）；vector multiplet=矢量多重态；hypermultiplet=超多重态；u-plane integral=u-平面积分；prepotential=预势；mock modular form=mock 模形式；holomorphic anomaly=全纯反常；contact term=接触项；monodromy=单值变换、single-valuedness=单值性；Euler class/number/characteristic=Euler 类/数/示性数；M5-膜统一；compact deformation 由紧算子给出的形变；原函数统一。详见 `work/术语冻结.md`、`glossary.tsv`（256条）与资料卡04。
- 质量与状态：正文44,595汉字，成品147页/1,297,982字节，三遍稳定 xelatex 目标门禁全零，机械对账30/30 OK，独立 QA S0/G5/A17 全部关闭；详见 `STATUS.md`、`HANDOFF.md`、`work/qa/qa_final_layout.md` 与四份 qa223 报告。
