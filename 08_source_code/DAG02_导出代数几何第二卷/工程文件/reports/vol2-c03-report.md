# c03 报告

- 单元：V2-C03-INTRO / S01 / S02 / S03 / S04 / S05 / S06 与 V2-C05-INTRO / S01 / S02（10/10）
- 页数：第 3 章 p148–187（40 页）；第 5 章 p232–251（20 页）
- 编译：0 error，`check_chapter2.py ch03 --tag c03 --units INTRO,01,02,03,04,05,06` 与 `ch05 --tag c05 --units INTRO,01,02` 各两遍 pass 均 exit=0，缺字=0、Overfull=0；检查 PDF 分别 36 页、17 页（`build/checks2/c03/_check2_c03.pdf`、`build/checks2/c05/_check2_c05.pdf`）
- 目检：c03 编译 PDF p1 / p10 / p29 / p31 / p36，c05 编译 PDF p2 / p6 / p13 / p14 / p17；另与原书 p175、p179、p180、p182、p187、p246、p248 逐图对照（公式密集处以 150 dpi 渲图核对，未凭文字层箭头猜测）
- 术语新词：3 条（见 `term-proposals-c03.md`）
- errata：6 条（`errata-c03.tsv`；其中 5 条已在正文加译者注 footnote——p175 两条、p179、p246、p248，p168 的英文重复 the 仅登记）
- nLab 卡：新建 0 张（读了 `formal-moduli-problems-and-dg-lie-algebras`、`deformation-theory`、`ind-scheme`、`square-zero-extension`、`lie-algebroid` 等既有卡片，本次未新读条目，故未落新卡）
- 缺口：4 条（G-027 `ind-proper morphism`、G-028 `nil-closed embedding`（nLab 作 nilpotent immersion）、G-029 `category of correspondences` 的 (∞,2)-三元组约定、G-030 `right-lax symmetric monoidal` 与 lax 的区分）
- partial / 未完成：无

## 覆盖与自检

- 第 3 章 7 个文件覆盖 §0–§6 全部编号段落、`\subrun` 小节与公式编号；第 5 章 3 个文件覆盖 §0–§2（含 §1.6.8、§2.5.4 收尾）。
- 定理/命题/引理/定义/注记环境的可选参数均照抄原文编号；`\section{}`、`\subrun{}{}`、`\pnum{}` 编号与原文一致。
- 交换图全部以 tikzcd 重排；原书文字层中的箭头乱码（ÐÐÐ）与图乱码一律渲图核对后录入。
- 术语已按 `TERMINOLOGY.md` 冻结表逐条核对并统一：幂零闭嵌入→幂零闭浸入、对应关系→对应／对应范畴、右松→右松弛。

## 边界与说明

- 单元边界按「节」切分而非严格页码，相邻单元首尾页有重叠：INTRO `p.148-153`（§1 标题起于 p153）、S01 `p.153-159`、S02 `p.159-164`、S03 `p.164-169`、S04 `p.169-176`、S05 `p.177-184`、S06 `p.184-187`；ch05 INTRO `p.232-234`、S01 `p.235-241`、S02 `p.242-251`（§1.6.8 续文并入 S02，紧随 `\section{群胚}` 之前）。
- 第 3 章末在原书 p187 以 6.3.2 的两条 itemize 结束（已渲图确认，非缺文）；第 5 章 p251 空白，§2 至 p250 结束。
- 记号约定（ch03 与 ch05 不同）：ch03 概形写 $\Sch^{\mathrm{aff}}_{\mathrm{aft}}$ / $\Sch_{\mathrm{aft}}$，ind-inf-概形 $\indinfSch_{\mathrm{laft}}$；ch05 写 ${}^{\infty}\Sch^{\mathrm{aff}}_{\mathrm{aft}}$（本地宏 `\SchaFT`）。各文件首行以 `\providecommand` 定义本地宏（`\indinfSch`、`\indSch`、`\RKE`、`\DGCont`、`\nilc`、`\ICorr`、`\DSerre` 等），未改 `preamble.tex`。

## errata 摘要

正文加注的 5 条：p175 §4.4.7 第二个 $j^{12,1}$ 应为 $j^{12,2}$（笔误）；p175 §4.4.7 推出方左下角 $\IndCoh(U_1)$ 应为 $\IndCoh(U_2)$（笔误）；p179 定理 5.3.2 限制映射的源为 proper 对应而右端为 nil-closed 函子，类型不匹配（存疑）；p246 §2.3.4 的 $\Grp(\FormMod_{\cX})=\FormGrpoid(\cX)_{/\mathrm{diag}_{\cX}}$ 与 §2.2.1 记号出入（存疑）；p248 §2.4.5 同句两处 $Z$ 同符号致歧义（存疑）。
未加注的 1 条为 p168 §3.3.7 英文重复 "the the"，中译不受影响，仅登记。
