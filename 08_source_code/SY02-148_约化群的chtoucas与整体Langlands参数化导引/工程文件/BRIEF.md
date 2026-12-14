# SY02-148 BRIEF — 约化群的 chtoucas 与整体 Langlands 参数化导引

## 0. 认领

| 项 | 值 |
|---|---|
| 队列 | `_meta/拉夫格文献翻译队列_2026-12.tsv` 第 03 行（计划日 2026-12-13） |
| 工程号 | **SY02-148**（137 已被威腾工程占用；按「08_source_code 最大号 +1」现场取号） |
| 认领时间 | 2026-12-13 12:30 |
| 认领人 | lead；子代理分工见 `work/TEAM.md` |
| 选目理由 | 队列当日篇；59 页英文讲义，作者把 [Laf12] 的证明想法完整展开，是 02 号（31 页综述）的下一层；有 LaTeX 电子源 |

## 1. 底本

- 作者：Vincent Lafforgue（CNRS & Institut Fourier, UMR 5582, Université Grenoble Alpes）
- 题名：*Introduction to chtoucas for reductive groups and to the global Langlands parameterization*
- 出处：arXiv:1404.6416v4（2017-12-24），59 页英文；作者自述为 [Laf14] 法文第 5 版的英译。
- 电子源：arXiv e-print 单文件（latin-1，已转 UTF-8 存 `work/source_en.tex`，226,042 字符；正文至文献表 206,659 字符）。
- 结构：12 节（§1 引言、§2 陈述与主要想法、§3 非分裂情形与补充、§4 Varshavsky 的 chtoucas、§5 命题 A-B-C 的证明、§6 主定理证明、§7 造腿/灭腿态射、§8 可构造子层、§9 特殊化与 Hecke 有限上同调、§10 Satake 相容、§11 与几何 Langlands 的联系、§12 与先前工作的关系）；92 条文献。
- 权利：arXiv 预印本；译文 `rewritten`，底本 L4 禁入。

## 2. 分块

17 块（`work/chunks.json`），每块 9.0–14.8K 字符，块界一律落在段首或定理/定义环境起点（脚本校验过环境深度与 `$$` 奇偶）。两块跨节，见各契约的「覆盖」。

## 3. 翻译决定

1. **术语**：沿用 SY02-147（同一系列）glossary 85 条并扩到 89 条；`chtouca` 保留法文（复数 `chtoucas`），`shtuka` 只作别名；`excursion operator` 巡游算子、`creation/annihilation operator` 造腿/灭腿算子（首现括注英文）。
2. **人名不音译**：Lafforgue、Drinfeld、Varshavsky、Arthur、Satake、Hecke、Langlands、Xiao–Zhu、Genestier 等。
3. **编号**：定理类环境共用 `[section]` 计数（与原文导言区一致），公式 `\numberwithin{equation}{section}`；`\thmref/\propref/...` 已在中文化导言里重定义为「定理~\ref」等。
4. **文献表不译**（92 条，`源码/refs.tex`）。
5. **图**：原文用 `\begin{CD}`（amscd）与少量 `xymatrix`，一律照抄，不改箭头。
6. **译注**：只做桥梁与歧义两类，每条带「来源：原文 §x，p.xx」；每块 ≤4 条。
7. **页锚**：每段 `\ysrc{PDF 页}`。

## 4. 交付物

成品 PDF、源码（main + 17 chunks + 引言 + 导读 + refs）、资料卡五件套、`datasets/sy02148/` JSON 卡、`RELEASE_REGISTER.csv` 一行、`03_translations_meta/SY02-148/`、队列 03 回填。

## 5. 状态

- [x] 认领、取号、底本与电子源、17 块切分、17 张契约、术语表
- [x] S1 十七块翻译（两波并行，17 个 high 档会话）
- [x] S2 装配（xelatex ×3：0 error / 0 Overfull / 0 Underfull / 0 Missing character / 0 undefined；成品 57 页）
- [x] S3 验收（v1/v2 双验收：结构/抽样全绿；术语与体例裁定后定稿）
- [x] 资料卡五件套 + `datasets/sy02148/` 25 张 JSON 卡（quote 32/32、card_spec 0 错）
- [x] 登记（RELEASE_REGISTER / 03_translations_meta / 队列 03 / CHANGELOG 片段）

## 6. 已知风险

1. **篇幅**（59 页，约 3.5 倍于 02）：分 17 块两波并行；块间记号依赖重，契约里已标覆盖节。
2. **定理环境多**（2 thm / 11 prop / 9 lem / 14 defi / 21 rem / 1 cor / 1 observation）：编号只按 `[section]` 共享计数器，不允许按类型重编。
3. **块界跨节**：ch14 跨 §7 尾/§8/§9 头，ch15 跨 §9/§10，ch16 跨 §10/§11/§12；译手须先读契约的「覆盖」。
4. **`\begin{CD}`**（amscd）与 `xymatrix` 混用：照抄，不转 tikz。
