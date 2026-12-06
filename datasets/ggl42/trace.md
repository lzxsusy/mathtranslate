# 42 · 判断与弯路

四栏：判断点 / 依据 / 结论与理由 / 事后确认。标「弯路」的是真实走错再改正的。

| 判断点 | 依据 | 结论与理由 | 事后确认 |
| --- | --- | --- | --- |
| 中文定名用「循环空间」还是「圈空间」（弯路） | 先在库内 grep「循环空间」0 命中；39 号包 terms 与卡片用「导出圈空间」 | 改用「导出圈空间」作定名，「圈空间」降为别名。理由：库内既有译名优先，避免同一概念两套中文 | terms.tsv 首行与 9 张概念卡 aliases 统一；term_index 只报英文撞名，中文无冲突 |
| bash 里设 PYTHONIOENCODING（弯路） | `set PYTHONIOENCODING=utf-8` 后中文仍乱码 | 改为 `export`，并在 Python 里 `sys.stdout.reconfigure`。理由：set 只设 shell 变量，不导出给子进程 | 之后所有读取输出正常，未再乱码 |
| arXiv 源包格式（弯路） | 先按 tar.gz 用 tar 解压报错 | 实为 gzip 单文件（无 tar 头），改用 Python `gzip.decompress`。理由：arXiv 对单文件源只做 gzip | external/v1–v4/main.tex 均解出，字节数 140791/140800/141047/145853 |
| v1–v4 是小修还是大改 | 先验假设「版本多、差异应零碎」 | diff 结果 v1↔v4 992 行、v3↔v4 989 行，而 v1↔v2 仅 2 行。结论：v4 是大改写，v1–v3 只是零星修补 | 写进 notes「版本差异」段：Setting 1.1、[GR2] 归因、Thm 5.9/5.10 都是 v4 新增 |
| p.12 `Tr(Γg)` 是笔误还是抽取错误（弯路） | 初判「大概率是 OCR 把 Γf 认成 Γg」 | 下载四版 TeX，发现源文件就写 `\Gamma_g`（v4 main.tex:1092），且 p.25 Prop 4.1(2) 同一断言写作 `Tr(f) ≃ Γ_f` 限制到对角上。结论：真笔误 E1，置信度 medium（同稿互证，缺两处独立外证，不升 high） | errata E1 与 fixed-point-formula 卡 corrections 均记录；原文未改 |
| p.15 `∫_{τ(f,s)}` 的 s | 同段只定义 α:Z≃X×_Y W；τ(f,α) 定义在 p.12；s 到 p.29 才出现 | 判为笔误 E2（medium），应为 τ(f,α) | errata E2；volume-forms 卡按 α 引用 |
| p.36 两条 [BN10b] | 四版 TeX 均有两个 `\bibitem[BN10b]`；arXiv abs 页核实 1002.3636=Loop Spaces and Connections、1004.5120=Loop Spaces and Representations | 判为标签重复 E3，给 high（两处独立出处：两个 arXiv 编号各自的标题页） | errata E3；derived-loop-space 卡 corrections 记此条 |
| p.34「Corollarys」 | v4 新增段（v1–v3 无）；两处出现 | 判为 v4 引入的拼写错误 E4（medium） | errata E4；sheaf-theory 卡 corrections 记此条 |
| p.5 `B/B ≃ eG/G` 是笔误吗（弯路） | 初拟记一条 errata（e 应为 \tilde） | 查 TeX 源为 `\tilde{G}/G`，是 OCR 丢波浪号，不是作者笔误。结论：撤销该条，只在 notes 里作观察说明 | errata.tsv 保持 4 条，未被这条污染 |
| 引文长度 | lint 报 162、121、130 字符超限 | 截短到 ≤120 且保持逐字（不跨句拼接） | 5 处截短后 lint 0 错、verify_pages 36 条全命中 |
| ABL 引文第一次写错（弯路） | 写成 "Let G be aﬃne group" | verify_pages 报「原文里搜不到」；核对 p.4 原文为 "Let G be an aﬃne group"。补上 an 后通过 | 该条 quote 现为 12–120 字符且逐字命中 p.4 |
| 概念卡数量 | 初计划 11 张，写到第 5 张发现 trace-and-dimension 与 dualizable-morphism 内容重叠 | 合并边界：trace 卡只讲 Tr/dim 与 S¹-作用，dualizable-morphism 卡只讲 continuous/dim(f)/抽象 GRR。定为 9 概念 + 4 推导 | lint 报 13 张（9/4），在 8±2 与 3±1 范围内 |
| locator 写不写式号 | 初稿想写 "A p.31 (5.2)" 来定位 base change | p.31 上并没有编号 (5.2) 的式子，audit_locators 会按「页号+式号」核对而报错。改为 "A p.31，Prop 5.3 的证明" | audit_locators 输出 OK，四检全过 |
| nLab 外部来源选页 | 想引 nLab "trace of a dualizable object" | 该页 404；改用 "dualizable object"（含 Trace 小节）+"Hochschild homology"+"derived loop space"三页 | notes 外部来源表 6 条，其中 nLab 3 条，满足 ≥3 |
| Thm 1.4 在 p4 还是 p5 | 初记「主定理 p5」 | 核对 p.4 为定理本体（四条），p.5 是对第 (4) 条的解读与 Remark 1.6 | notes 主定理清单与卡片 sources 均写 p.4 |

## 弯路小结

真正的「写错—发现—改正」有 5 处：中文定名（循环空间→导出圈空间）、`set`→`export`、tar.gz→gzip、Γg 初判为 OCR 错（反转为真笔误）、`B/B ≃ eG/G` 初判为笔误（反转为 OCR 噪声）。另有 ABL 引文漏字一处，属操作失误，也照实记在第 12 行。
