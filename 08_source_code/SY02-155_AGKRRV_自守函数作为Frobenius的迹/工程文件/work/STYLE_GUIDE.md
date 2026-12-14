# 体例指南 · SY02-155（≤120 行）

> 与 `译块须知.md`、`04_playbook/01_数学文献翻译纪律.md` 并用；本页只列本工程的高频约定。

## 1. 划界与格式
1. 每块只译 excerpt 中**非 `%` 注释**的英文正文；原 LaTeX 的 `%` 注释（含被整体注释的 Appendix“Co-shtukas”，ch09 行 125–639）逐字符保留，不译、不删、不激活。
2. 数学与结构零改动：`$...$`、`$$...$$`、`\begin{...}`/`\end{...}`、`\label`/`\ref`/`\eqref`/`\cite` 键、自定义宏（`\sR`、`\CK`、`\Shv`、`\IndCoh`、`\LocSys`、`\Frob`、`\sotimes`、`\on{}` 等）原样保留。
3. 只译正文句子、`\title`/`\section`/`\ssec`/`\sssec` 标题文字、abstract、caption、item 文本、footnote 正文、`\emph{}` 内英文词、`\item` 文本；不译 `\label`、`\ref`、键名与命令名。
4. 不创建/不修改 `源码/` 下任何文件；不写 chunks 译文；本 G0 阶段只读。
5. 文件一律 UTF-8 无 BOM、LF；中文全角标点，英文术语/数字与汉字间留半角空格。

## 2. 术语（冻结表见 `glossary.tsv`）
6. 以下一律从表：自守层、自守函数、非分歧、幂零奇异支撑（**不用**“奇点支撑”，见 Q01）、奇异支撑、整体幂零锥、范畴迹、Hecke 作用/函子、整 Hecke 函子、shtuka（保留英文）、shtuka 上同调、IndCoh、QCoh、QLisse(X)、Shv_Nilp、Bun_G、LocSys^restr（受限变分局部系统叠）、LocSys^arithm（算术 Langlands 参数叠）、Drinfeld 层、Beilinson 谱投影、局部项、朴素局部项、真局部项、Serre 局部项、弱 Weil 结构、层–函数字典、lisse sheaf 光滑层、ULA（保留缩写，首现括注“泛局部无环”）、由核定义、由核余定义（codefined，待裁 Q06）、叠、代数叠、预叠、2-范畴、Ran 版本、扭曲箭头。
7. 人名不音译：Frobenius、Hecke、Langlands、Beilinson、Drinfeld、Serre、Verdier、Lurie、Hochschild、Poincaré、Whittaker、Eisenstein、Kazhdan、Lafforgue、Xue；首现按需括注通行中译或说明保留原文。
8. 表外新词先查 `01_corpus_zh/数语规范/TERMS.tsv` 与 `08_source_code` 既有术语表；仍无定译则**保留英文**并在 handoff 报告 Lead，不自造中文。暂拟术语（miraculous functor、constraccessible、truncatable、cotruncatable 等）首现保留英文并括注暂拟中译。
9. 术语改名/新增须回写 `glossary.tsv`，不在译文里悄悄换词。

## 3. 记号（全篇易错）
10. `\sotimes` = `\overset{!}\otimes`（!-张量）；`\overset{*}\otimes` 为 *-张量；`\boxtimes` 为外张量；三者不可互换。
11. 默认拉回为 `!`-拉回；`f_!`/`f_*` 与 `f^*`/`f^!` 严格区分；`(\Frob)_*\simeq(\Frob)_!` 仅在 Frob 紧合时成立，照原文。
12. `\qLisse(Y)` 有两种嵌入 `\eqref{e:! emb}` 与 `\eqref{e:* emb}`，相差 `[2n]`（Y 光滑 n 维）；`X^I` 上差 `[2|I|]`；所有 `[2|I|]`、`[2n]` 照录。
13. `\on{ps-u}_Y:=(\Delta_Y)_!(\ul\sfe_Y)`；不展开 `ps-u` 全称（Q02）。
14. `\on{Tr}(\Phi,\bC)` 是端函子迹（取值 Vect）；`\on{Tr}(T,\bC)\in\bD` 是相对迹（§4.1）；`\on{Tr}(\sH_\CV\circ(\Frob)_*,\Shv_\Nilp)` 是 Sht^Tr 的定义。
15. `\Shv_\Nilp(\Bun_G)`、`\Shv_{\Nilp\times\{0\}}`、`\Shv_{\CN}(\CY)` 的支撑下标照抄；不要把 `\Nilp` 改为小写或漏 `\{0\}`。
16. `!`/`*` 的 Superscript 位置照抄：`p_3^!`、`\Delta_\psi^!`、`\Delta_\CY^*`、`(\Frob)^*`、`\sotimes`、`\otimes^*`。
17. 两个“自对偶”：Verdier 自对偶（单位 `u_{\Shv(\CY)}`，余单位 `\ev_\CY` 用 `C^\cdot_\blacktriangle`）与 `\Shv_\Nilp` 的非标准自对偶（单位 `\ps-u_{\Bun_G,\Nilp}` 或 `\CK_\sR`，余单位 `\ev^l` 用 `C^\cdot_c`）；不得混称。
18. `\mathcal R`（Beilinson 投影）与 `\mathcal R_{\Rep(\cG),\Ran}`、`\mathcal R_{\LocSys^{\restr}}` 三阶段区分；`\mathcal K_\CV` 与 `\mathcal K_\mathcal R` 照抄。
19. `\mathcal A`、`\mathcal A^0`、`^{\on{cl}}\!\LocSys^{\on{arithm,coarse}}` 等上标/前置上标照抄。
20. `\CY,\CN,\CZ,\CU` 等花体宏原样；不要改成普通 Y,N,Z,U。
21. 基域 `k=\ol\BF_q` 与系数域 `\sfe=\ol\BQ_\ell` 区分；`\ol\BQ_\ell` 不写成 `\mathbb C`。
22. `\Frob_\CY` 指几何 Frobenius；固定点叠记 `\CY^{\Frob}`；`\CY(\BF_q)` 指群胚而非集合。
23. `\CC`（一般对称幺半 DG 范畴）与 `\CC_\Ran` 区分；`\DGCat^{\fSet}` 是 `(\infty,2)`-范畴。
24. 公式编号与定理编号一律用 `\ref`/`\eqref`/`\thmref` 等原宏，**禁止硬编码数字**；确需在译注/契约给编号时须回查 pages 文本（已核：Main Thm 0.2.6/0.3.10/0.6.8；Thm 3.1.3/3.2.3/4.1.2/4.2.2/4.3.2/4.3.6/4.4.4/5.2.3/5.3.5/5.4.6/5.5.6/5.6.2/6.1.4/6.2.5/6.4.2；Cor 2.3.3/2.3.5/2.4.9/3.1.4/4.1.4/4.1.6/4.1.10/4.1.12/5.2.6/5.4.8/5.6.4）。
25. 原书笔误照录不擅改，必要时加 `\zhnote` 说明：`\LocSys^{\on{arthm}}` vs `\on{arithm}`（Q03）；§3.4.1 的 `\sG` 应为 `\cG`（Q04）；若干英文拼写小误（Q05）。

## 4. 译注
26. 每块约 2–5 条 `\zhnote{...}`，紧跟被注内容；必须二选一标记：
    - `\zhnote{[来源：原书 §x p.y；...] ...}`（页码以 `pages/` 实测为准）
    - `\zhnote{[译者按（上下文推断，无外部依据）：...]}`（或无外部依据的 `[译者按（无外部依据）：...]`）
27. 仅引 A/B/I 级来源；B 级白名单仅 nLab、Stacks Project、ProofWiki（须与 A 级交叉、正文不缓存）；严禁 playbook §2.5.9 所列黑名单平台与内容平台；不编造页码/定理号/链接。
28. 解释性译注优先引原书自身节页（A 级）或本库工程（I 级，如 SY02-151 glossary、TERMS Txxxx）；外部来源需写清版本/日期，未实际核验不得虚构。
29. 不把 nLab/Stacks 句子直译照抄；转述并给出处；不把模型记忆当来源。
30. 译注不得截断（LaTeX 注释中不出现 `%`、不写跨行公式）；不要留任何占位标记或未完成痕迹。

## 5. 文风
31. 学术中文，忠实、不增删、不改论证强度；原文 “we argue/we claim” 译“我们论证/我们断言”，开放问题保持开放，条件结果保持条件（尤其 §5–§6 的 Conjecture 14.1.8）。
32. 不用“笔者”“我们看到”“众所周知”等添加语；不把作者的 “obviously/essentially” 升级为“严格证明了”。
33. 中文数学文风：主谓早现、短定语；消灭“被……所……”“进行……的讨论”“对于……而言”“使得……得以”；一句不超过 60–70 汉字（列出公式可放宽至 90）；不堆“以及”。
34. 一逗到底改用句号/分号；分号只并列对等成分；英文引号改全角引号。
35. 直引定理/定义名称首现可括注英文（如“Beilinson 谱投影（Beilinson's spectral projector）”“真局部项（true local term）”）；之后按冻结表统一，不中英混用两套词。
36. 不补写作者省略的证明；需要点拨的跳步只进译注，不进正文，并写清“由 X 得”的具体引用。

## 6. 自检与交付
37. 译手只写 `源码/chunks/<chunk>.tex` 与 `工程文件/work/handoffs/<chunk>.md`；不改公共 work 文件、main.tex、refs.tex、他人 chunk；不 git 操作。
38. 交活前跑 `python 工程文件/work/verify_chunk.py <chunk>`，必须输出 `OK <chunk>`。
39. handoff ≤200 字：覆盖范围、译注数、存疑、自检结果；新术语/新疑点回填 Lead。
40. 本 G0 阶段交付：`通读笔记.md`、`glossary.tsv`、`definitions.tsv`、`疑点清单.tsv`、`contracts/ch01..09.md`、本 `STYLE_GUIDE.md`；`疑点清单` 无“未解”，`待核` 项须在译注中降级为“译者按（上下文推断，无外部依据）”并列入批注计划。
