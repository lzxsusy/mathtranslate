# BRIEF · SY02-144《W-代数与 Whittaker 范畴》

> 底本：Sam Raskin, *W-algebras and Whittaker categories*, arXiv:1611.04937v1（2016-11-15，96 页；本工程据 arXiv 源文件 `Whit.tex` + `appendices.tex` + `Whit.bbl`）。
> 编号说明：`SY02-134`–`SY02-143` 在姊妹仓（gitee `shuyi`）已被 Witten/Lafforgue 队列占用，本仓顺延取 **SY02-144**，避免撞号（见 `版权与署名.md`）。

## 一、原文表

| 项 | 内容 |
|---|---|
| 原题 | W-algebras and Whittaker categories |
| 中文题名 | W-代数与 Whittaker 范畴 |
| 作者 | Sam Raskin（MIT） |
| 底本 | arXiv:1611.04937v1，96 页；pdflatex 排版，页眉含印刷页码 |
| 源文件 | `工程文件/work/source/Whit.tex`（7016 行）+ `appendices.tex`（3609 行）+ `Whit.bbl`（57 条文献） |
| 主题分类 | math.RT / math.AG（局部几何 Langlands、顶点代数） |
| 结构 | §1 引言（31 小节）；§2 青春期 Whittaker 构造；§3 辅助计算；§4 Drinfeld–Sokolov 实现；§5 仿射 Skryabin；§6 自由场实现；§7 应用；附录 A（滤过、Harish-Chandra 模、半无限上同调、KK 扭转、群概形作用、Tate 设定） |

## 二、施工方式（按 `04_playbook/48_流水线三段式`）

1. 底本是**原生 LaTeX**：按 `\section`/`\subsection` 边界切 16 块，每块一个子代理、一块一会话。
2. **只译散文**；数学环境、`\label/\ref/\eqref/\cite`、`xymatrix`、公式编号一律原样保留。环境名（`thm`/`defin`/`rem`…）不动，定理环境标题由 `\newtheorem` 统一汉化。
3. 术语以 `工程文件/work/glossary.tsv` 为唯一裁决；新术语先登记 `definitions.tsv` 并报 Lead。
4. 译注用 `\zhnote{...}`，必须带 `[来源：…]` 或 `[译者按（无外部依据）…]`。
5. 每块交付：`源码/chunks/cNN.tex` + 5 行单块报告（段落数/环境数是否与源文一致、新译名、真疑点）。
6. 三遍 xelatex（`tools/build.sh`），要求 0 error / 0 Overfull / 0 Missing character / 0 未定义引用。

## 三、分块表

| 块 | 源行（Whit.tex / appendices.tex） | 节次 | 校样页 | 内容 |
|---|---|---|---:|---|
| c01 | 466–823 | §1.1–1.9 | 1–5 | 引言（一）：有限 W-代数、Kostant 定理、Skryabin 定理 |
| c02 | 824–1205 | §1.10–1.15 | 5–8 | 半无限上同调、仿射 W-代数、仿射 Skryabin 与范畴 Feigin–Frenkel 的陈述 |
| c03 | 1206–1605 | §1.16–1.25 | 8–12 | 不变量=余不变量、Whittaker 对象在 −∞ 处、紧生成元、青春期构造、t-结构 |
| c04 | 1606–1990 | §1.26–2.4 | 12–16 | 总结、全文结构、记号约定、Kac–Moody 群；§2 开篇 |
| c05 | 1991–2394 | §2.4–2.10 | 16–19 | 各阶 Whittaker 范畴的关系、主定理 2.7.1 的陈述、余不变量应用 |
| c06 | 2395–2921 | §2.11–2.14 | 19–24 | 主定理证明（一）：m=∞、干净延拓、Rodier 引理 |
| c07 | 2922–3638 | §2.15–3.4 | 24–31 | 主定理证明（二）；§3 辅助计算、仿射 Springer 理论 |
| c08 | 3639–4238 | §3.5–4.5 | 31–37 | 正则中心化子、回到青春期、Rodier 定理、半经典版本；§4 开篇 |
| c09 | 4239–4960 | §4.6–4.13 | 37–44 | DS 约化、滤过、谱序列收敛、W-模结构 |
| c10 | 4961–5547 | §4.14–5.4 | 44–49 | 模 W_κ^n 的描述、n 的变化；§5 t-结构的构造 |
| c11 | 5548–6154 | §5.5–5.10 | 49–55 | 纤维函子、Ψ 的 t-正合性与保守性 |
| c12 | 6155–6688 | §5.1–6.5 | 55–60 | 仿射 Skryabin 定理的完成；§6 自由场实现、Wakimoto 顶点代数 |
| c13 | 6689–7006 | §7.1–7.9 | 60–63 | 应用：Ψ 的正合性、Arakawa 正合性、Feigin–Frenkel 再论、临界水平 |
| c14 | appendices 1–1196 | A.1–A.20 | 63–74 | 附录：滤过、有限维设定、Harish-Chandra 设定、滤过范畴上的群作用 |
| c15 | appendices 1197–2315 | A.21–A.33 | 74–84 | 附录：Kazhdan–Kostant 扭转、紧 Lie 代数、群概形作用 |
| c16 | appendices 2316–3609 | A.34–A.42；B.1–B.4 | 84–96 | 附录：Tate 设定、半无限上同调、中心扩张、引理 5.3.1 的证明 |

> 页数为「同源英文校样」的页（98 页，与底本 96 页差约 ±2 页）；引用一律以底本印刷页为准，底本次第页码见 `工程文件/work/结构图.tsv`。

## 四、完稿对账

- 底本 96 页；译文页数以编译为准（预计 85–100 页）。
- 定理类条目数量应与原文同量级（原文约 60 个编号环境）；编译日志 0 error / 0 Overfull / 0 Missing character。
- 参考文献照排（57 条），文献标题不译。
- 交付：`源码/main.tex` 可编译、`成品/` PDF、`资料卡/` 五件套、`03_translations_meta/SY02-144/投稿信息.md`。

## 五、已知坑（本工程实测）

1. **`\dot` 被 ctex 在 `\begin{document}` 重置**：原文 `\renewcommand{\dot}{\bullet}`（把上标点当作 bullet 记号，全文 147 处 `C^{\dot}`）；必须在 `\AtBeginDocument` 里再 `\renewcommand{\dot}{\bullet}`，否则 `\mathaccentV` 报错。
2. **不要加载 `accents` 包**：它把 `\dot` 改成带参重音宏，直接炸掉。`\o`/`\ol` 改用 `\overset{\circ}{}` / `\overline{}`。
3. **`\normalsize` 不能出现在 `\author{}` 里**：amsart + ctex 下会报 `\@xsetfontsize` 的 `\def` 错误。作者行只写姓名与单位。
4. ctex 默认 `linespread=1.3`，数学排版过松；本工程用 `linespread=1.0`，页数与底本对齐。
5. 附录与正文共用 `\label` 命名空间；`\ref` 跨块引用很多，**不许改 label**。
6. `\sW`、`\Whit`、`\Gr`、`\Op`、`\LocSys`、`\DGCat` 等宏在导言区，不要重定义。

## 六、状态

- [x] 通读（`work/通读笔记.md`、`work/读书笔记.md`、`work/结构图.tsv`）
- [x] 术语冻结（`work/glossary.tsv`，78 条）、定义登记（`work/definitions.tsv`，12 条）
- [x] 疑点清单（`work/疑点清单.tsv`，未解 0）
- [x] 16 份译前契约已审（`work/contracts/`）
- [ ] 16 块译文（S1）
- [ ] 装配（S2）+ 验收（S3）
- [ ] 资料卡五件套 + 结构化卡集
