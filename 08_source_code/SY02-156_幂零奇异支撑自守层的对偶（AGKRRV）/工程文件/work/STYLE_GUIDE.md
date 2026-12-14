# 体例指南 · SY02-156（≤120 行）

> 与 `译块须知.md`、`04_playbook/01_数学文献翻译纪律.md` 并用；本页只列本工程高频约定。

## 1. 划界与格式
1. 每块只译 excerpt 中**非 `%` 注释**的英文正文；原 LaTeX 的 `%` 注释（如被整体注释的旧定理、Remark 与 B.4 末注释块）逐字符保留，不译、不删、不激活。
2. 数学与结构零改动：`$...$`、`$$...$$`、`\[...\]`、`equation`/`multline`/`align` 等环境、`\begin{...}`/`\end{...}`、`\label`/`\ref`/`\eqref`/`\pageref`/`\cite` 键、自定义宏（`\cG`、`\Bun`、`\Shv`、`\IndCoh`、`\Nilp`、`\sP`、`\sR`、`\sH`、`\ps`? 以原文为准、`\on{}`、`\sotimes`、`\blacktriangle` 等）原样保留。
3. 只译正文句子、`\title`（第一参数可译，第二参数谨慎不动）、`\section`/`\ssec`/`\sssec` 标题文字、abstract、caption、`\item` 文本、`\footnote` 正文、`\emph{}` 内英文词；不译命令名、键名与 `\label`。
4. 不创建/修改 `源码/` 下任何文件；不写 chunks；G0 阶段只读与写 `工程文件/work/` 交付物。
5. 文件一律 UTF-8 无 BOM、LF；中文全角标点，英文术语/数字与汉字间留半角空格。

## 2. 术语（冻结表见 `glossary.tsv`）
6. 一律从表：自守层、幂零奇异支撑、奇异支撑（不用“奇点支撑”）、整体幂零锥、Verdier 对偶、Verdier 自对偶、Serre 函子、Serre 范畴、范畴迹、Hecke 作用/函子/叠、整 Hecke 函子、几何 Satake、投影算子、伪对角、伪恒等函子、非标准对偶、对偶适配（duality-adapted）、紧可达（constraccessible）、余截断（cotruncative）、可截断（truncatable）、普遍 Nilp-余截断、ULA（保留缩写，首现括注“泛局部无环”）、由核定义、由核余定义（codefined）、核函子、安全（safe）、混合范畴、miraculous 函子/对偶/自对偶（暂拟“奇迹…”，保留英文，待裁）、miraculous 相容、miraculous 叠、Ran 版本、扭曲箭头、常值层、对偶化层、尖点层。
7. 人名不音译：Arinkin、Gaitsgory、Kazhdan、Raskin、Rozenblyum、Varshavsky、Drinfeld、Beilinson、Verdier、Serre、Lurie、Chevalley、Yom Din、Deligne–Lusztig、Steinberg、Hansen–Scholze、Braverman、Lafforgue、Xue；首现按需保留原文。
8. 表外新词先查 `01_corpus_zh/数语规范/TERMS.tsv` 与 `08_source_code` 既有工程术语表（尤其 SY02-155）；仍无定译则**保留英文**并在 handoff 报告 Lead，不自造中文。
9. 术语改名/新增须回写 `glossary.tsv` 与 `definitions.tsv`，不在译文里悄悄换词。

## 3. 记号（全篇易错）
10. `\sotimes` = `!-张量`；`\overset{*}\otimes` = `*-张量`；`\boxtimes` = 外张量；三者不可互换。
11. 默认拉回为 `!`-拉回；`f_!`、`f_*`、`f_\blacktriangle` 与 `f^!`、`f^*` 严格区分；`f_▲` 是重整化直接像，`f_!` 是紧支/左伴随直接像。
12. `\on{C}^\cdot_c`（紧支上链）与 `\on{C}^\cdot_\blacktriangle`（重整化上链）不可互换；`ev^l_Y` 用 `C_c` 与 `⊗*`，`ev_Y` 用 `C_▲` 与 `⊗!`。
13. 三种自对偶分开：Verdier 自对偶（单位 `u_{Shv(Y)}`、余单位 `ev_Y`）、miraculous 自对偶（`Mir_Y` 与 `ev` 复合）、非标准自对偶（单位 `ps-u_{Bun_G,Nilp}`、余单位 `ev^l_{Bun_G}`）；不得统称“自对偶”。
14. `\sR∈Rep(\cG)_Ran`（Beilinson 谱投影对象）、`\sP=\sH_\sR`（投影算子）、`\sP_{\Bun_G,\Nilp}`、`\sP_{\CY,\CN}`、`\sP_{\on{co}}`、`\on{Ps-Id}`（伪恒等函子）是不同符号；不可混。
15. `\on{ps-u}_Y=(\Delta_Y)_!(\ul\sfe_Y)`、`\on{ps-u}_{\Bun_G,\Nilp}=(\sP\boxtimes\sP)(\on{ps-u}_{\Bun_G})`、`\on{ps-u}_{\CY,\CN}` 下标不可漏；`ps-u` 不展开全称，不臆造“伪单位”。
16. 对角对象三分：`u_Y=(\Delta_Y)_*(\omega_Y)`、`u^naive_Y`（非拟紧/可截断）、`u_{Y,\on{co}_1}`、`u_{Y,\on{co}_2}`；另有 Verdier 自对偶单位 `u_{Shv(Y)}`；不可合并。
17. `\Shv(Y)_{\on{co}}`、`\Shv_\Nilp(Y)_{\on{co}}`、`\Shv(Y\times Y)_{\on{co}_1}`、`_{\on{co}_2}`、`\Shv(Z\times Y)_{\on{co}_Z}`、`_{\on{co}_Y}` 下标照抄；`co_1/co_2` 不互换。
18. `\on{Id}^{\on{naive}}_Y` 与 `\on{Id}_Y` 不同；`\on{Id}^l_\CY` 是余定义恒等；`\on{Id}^{\on{naive}}_{\Bun_G}\circ\Mir^{-1}_{\Bun_G}` 顺序照原文。
19. `\Shv_\Nilp(\Bun_G)`、`\Shv_{\frac{1}{2}\on{-dim}\times\Nilp}`、`\Shv_\CN(\CZ)`、`\Shv_{\CN\times\Nilp}` 下标照抄；不删分数维 `\frac{1}{2}` 与 `\{0\}`。
20. `\on{ev}^l`、`\on{ev}^{\on{Mir}}`、`\on{ev}_{\Bun_G,L?}` 以上标注记为准；`\ev_\CY^l(F_1,\Mir_\CY(F_2))\to\ev_\CY(F_1,F_2)` 的方向照原文。
21. 底域 `k`（代数闭）与系数域 `\sfe`（特征 0 代数闭）区分；不要写成 `\mathbb C` 或混用 `\Ql`。
22. 花体 `\CY,\CN,\CZ,\CU,\CV,\CF,\CG,\CQ,\CP` 与 `\sP,\sQ,\sH,\sR` 原样保留；不改成普通 Y,N,Z,U 或 P,Q,H,R。
23. 附录编号排版为 A.x.y / B.x.y / C.x.y；原文 `\section` 计数器机器读出 6/7/8 是提取现象，译文一律用原 `\ref` 宏，不硬编码 A/B/C 或 6/7/8。
24. 公式编号与定理编号一律用 `\ref`/`\eqref`/`\thmref` 等原宏；不在译文中硬编码数字。确需在译注给编号时，回查 `pages/`（勿信 `pagerange.tsv` 的粗估）。
25. 原书笔误照录不擅改，必要时加 `\zhnote` 说明：`and is variants`（应为 its variants）；`ev_Y:=C^·_▲(\Bun_G,...)`（应为 Y）；Cor 1.8.3 目标项写 `\Bun_G`（疑应为 U）；原文 `\sfe_Y` 与 `\ul\sfe_Y` 不一致处照原文。
26. `\on{Sat}_I`、Hecke 叠、`\hl,\hr,s`、`\sigma,\tau`、`j^?`、`\iota_U^R`、`\iota^{\on{fake-op}}` 等记号照抄；`\sigma` 换位与 `\tau` Chevalley 对合不混。
27. `\Shv(Y)=\lim^*_U\Shv(U)`、`\Shv(Y)_{\on{co}}=\colim_{*,U}\Shv(U)`、`\colim_!` 与 `\lim^?` 的上下标不可交换。
28. `\sH_\CV` 的下标 `\CV` 与 `\sH_{\CV,\on{co}}` 的 co 下标区分；`\CV^\tau` 与 `\CV^\vee` 不混。
29. `\on{ps-u}_{\Shv_\CN(\CY)}` 是范畴论对象（∈Shv_N(Y)⊗Shv_N(Y)），与 `\on{ps-u}_{\CY,\CN}` 在 Theorem 5.5.9 下对应；保留两种写法。
30. 条件性表述（如 `Assuming [AGKRRV, Conjecture 14.1.8]`）必须保留；不得删成无条件。

## 4. 译注
31. 每块约 3–5 条 `\zhnote{...}`，紧跟被注内容；必须二选一标记：
    - `\zhnote{[来源：原书 §x p.y；...] ...}`（页码以 `pages/` 实测为准）
    - `\zhnote{[译者按（上下文推断，无外部依据）：...]}`（或无外部依据的 `[译者按（无外部依据）：...]`）
32. 仅引 A/B/I 级来源；B 级白名单仅 nLab、Stacks Project、ProofWiki（须与 A 级交叉、正文不缓存）；严禁 playbook §2.5.9 所列黑名单平台与内容平台；不编造页码/定理号/链接/日期。
33. 解释性译注优先引原书自身节页（A 级）或本库工程（I 级，如 TERMS Txxxx、SY02-155 glossary）；外部来源须写清条目/版本，未实际核验不得虚构。
34. 不把 nLab/Stacks 句子直译照抄；转述并给出处；不把模型记忆当来源；不把“线索级”写成权威。
35. 译注不得截断（LaTeX 注释中不出现 `%`、不写跨行公式）；不留 `TODO`/`FIXME`/`待补`/`待核`/`XXX`/`???` 或任何占位符。
36. 原书笔误只可照录并在译注说明原书作什么、上下文应如何理解；绝不悄悄改数学，绝不改完不留痕。

## 5. 文风
37. 学术中文，忠实、不增删、不改论证强度；原文 “we argue/we claim” 译“我们论证/我们断言”，开放问题（Question 4.6.7）保持开放，条件结果保持条件。
38. 不用“笔者”“我们看到”“众所周知”等添加语；不把作者的 “obviously/essentially” 升级为“严格证明了”。
39. 中文数学文风：主谓早现、短定语；消灭“被……所……”“进行……的讨论”“对于……而言”“使得……得以”；一句不超过 60–70 汉字（列公式可放宽至 90）；不堆“以及”。
40. 一逗到底改用句号/分号；分号只并列对等成分；英文引号改全角引号；公式句末标点放在公式之后。
41. 直引定理/定义名称首现可括注英文（如“投影算子（projector）”“紧可达（constraccessible）”），之后按冻结表统一，不中英混用两套词。
42. 不补写作者省略的证明；需要点拨的跳步只进译注，不进正文，并写清“由 X 得”的具体引用（A/B/I 级）。

## 6. 自检与交付
43. 译手只写 `源码/chunks/<chunk>.tex` 与 `工程文件/work/handoffs/<chunk>.md`；不改公共 work 文件、main.tex、refs.tex、他人 chunk；不 git 操作。
44. 交活前跑 `python 工程文件/work/verify_chunk.py <chunk>`，必须输出 `OK <chunk>`；有 FAIL 就地修到过。
45. handoff ≤200 字：覆盖范围、译注数、存疑、自检结果；新术语/新疑点回填 Lead。
46. 本 G0 阶段交付：`通读笔记.md`、`glossary.tsv`、`definitions.tsv`、`疑点清单.tsv`、`contracts/ch01..14.md`、本 `STYLE_GUIDE.md`；`疑点清单` 无“未解”，`待核` 项须在译注中降级为“译者按（上下文推断，无外部依据）”并列入批注计划。
47. 页码一律以 `pages/pNNN.txt` 的 `BOOK PAGE` 与内容为准；`pagerange.tsv` 与 `chunks.json` 的 from/to 只是粗估（实测有数页偏差），不作为译注依据。
48. 若发现本指南与 `译块须知.md` 冲突：以 `译块须知.md` 与用户/Lead 指令为准，并在 handoff 中记录冲突。
