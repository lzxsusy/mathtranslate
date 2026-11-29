# CHANGELOG —— SY02-54

## 2026-11-30 · 首版（阶段 2）

- 底本：D. Gaiotto, E. Witten, *Supersymmetric Boundary Conditions in N=4 Super Yang–Mills Theory*，arXiv:0804.2902v2（2008-07-16），89 页；J. Stat. Phys. 135 (2009) 789。
- 全文全译：印刷页 3–88（§1–§4 + 参考文献），9 个分片，页锚 `\ysrc{3}`–`\ysrc{88}` 每页一个；编号公式 184 个（2.1–2.45、3.1–3.80、4.1–4.59），编号照原文、不重排。
- 前置：`front/preface.tex`（导读）、`front/guide.tex`（符号与约定）、`front/translator.tex`（译者说明）。
- 工程文件：`BRIEF.md`、`STATUS.md`、`work/{通读笔记.md,疑点清单.tsv,glossary.tsv,STYLE_GUIDE.md,WORKER_BRIEF.md}`。
- 新增卡集 `datasets/gw08/`：系统资料卡，概念卡为主，逐卡带印刷页、`pdf_pages = pages + 1`、逐字英文 quote 与指向本工程 chunk 行号的 anchor；与旧流水线的 `datasets/ggl21/`（13 卡）并存，互不覆盖。
- 12 幅膜构型图暂以占位框呈现，图题已译；重绘版待后续补入（见 `datasets/gw08/NOTES.md` 与 `工程文件/STATUS.md`）。
