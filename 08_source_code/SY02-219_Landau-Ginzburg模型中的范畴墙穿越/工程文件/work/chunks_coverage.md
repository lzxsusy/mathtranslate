# SY02-219 分块覆盖简表（G0，供 Lead 审阅）

- 依据：`工程文件/work/chunks.json`（14 块，按节/小节对齐，已替换旧的 14 个每 6 页初块）。
- 摘录：`工程文件/work/excerpts/ch01.tex`–`ch14.tex`，覆盖源 tex 第 80–871 行，无缺行；ch14 摘录含 Appendix C 与源 bibliography（源行 631–871），但译文 ch14.tex 只写 Appendix C，文献由 `源码/refs.tex` 承担。
- 契约：`工程文件/work/contracts/ch01.md`–`ch14.md` 均由 `translate_kit.py contract` 生成后逐张填实；Lead 已于 2026-12-16 审阅并签字（状态 `已审`），`translate_kit.py contract --check` 与 `gate` 已通过。契约内的源行/页范围与 `chunks.json`、`excerpts` 一致，均按 2026-12-16 冻结术语（fan=扇、A∞-连字符、thimble 首现括注、junction=接合点、winding number=缠绕数、puncture=穿刺点等）改写。
- 字符数取摘录正文（不含本工程加的 `%` 头部说明行）；token 为 `translate_kit` 同一估算口径。

| 块 | 内容 | 源 tex 行 | PDF 页 | excerpt 字符数 | token | 契约状态 |
|---|---|---|---:|---:|---:|---|
| ch01 | §1 Introduction and Outline（§1.1–1.4） | 80–152 | 3–11 | 21,548 | 5,986 | 已审（Lead 2026-12-16 签字） |
| ch02 | §2 Wall-Crossing of BPS Indices（含半平面扇 Claim） | 153–229 | 11–19 | 20,774 | 5,771 | 已审（Lead 2026-12-16 签字） |
| ch03 | §3.1 BPS Chain Complexes | 230–251 | 20–23 | 8,111 | 2,254 | 已审（Lead 2026-12-16 签字） |
| ch04 | §3.2 ζ-instantons and Interior Amplitudes | 252–279 | 24–28 | 8,644 | 2,402 | 已审（Lead 2026-12-16 签字） |
| ch05 | §3.3 + §4 Statement of Categorical Wall-Crossing | 280–339 | 29–36 | 11,420 | 3,173 | 已审（Lead 2026-12-16 签字） |
| ch06 | §5 ζ-instantons and Brane Categories（§5.1–5.2） | 340–369 | 37–40 | 6,018 | 1,672 | 已审（Lead 2026-12-16 签字） |
| ch07 | §6 前言 + §6.1–6.2 Left/Right Configuration | 370–405 | 40–43 | 4,865 | 1,352 | 已审（Lead 2026-12-16 签字） |
| ch08 | §6.3–6.4 Canonical Representatives + Main Claim | 406–445 | 43–50 | 10,185 | 2,830 | 已审（Lead 2026-12-16 签字） |
| ch09 | §7 The Fermion Degree of a ζ-instanton | 446–494 | 50–57 | 12,793 | 3,554 | 已审（Lead 2026-12-16 签字） |
| ch10 | §8 Examples（§8.1–8.3） | 495–558 | 57–66 | 14,033 | 3,899 | 已审（Lead 2026-12-16 签字） |
| ch11 | §9 + Acknowledgements | 559–577 | 66–68 | 3,574 | 993 | 已审（Lead 2026-12-16 签字） |
| ch12 | Appendix A Some Basic Homological Algebra | 578–606 | 68–71 | 4,416 | 1,227 | 已审（Lead 2026-12-16 签字） |
| ch13 | Appendix B A∞ Algebras and Morphisms | 607–630 | 71–75 | 8,086 | 2,247 | 已审（Lead 2026-12-16 签字） |
| ch14 | Appendix C + References（文献另出 refs.tex） | 631–871 | 76–80 | 9,049 | 2,514 | 已审（Lead 2026-12-16 签字） |

## 备注

- 节边界与页边界常与相邻块重叠（如 §5 与 §6 均在 p.40、§6 与 §7 均在 p.50、§7 与 §8 均在 p.57、§8 与 §9 均在 p.66、附录 A 与 B 均在 p.71），实际切分以源 tex 行为准。
- 公式编号范围：ch01 (1)–(29)、ch02 (30)–(71)、ch03 (72)–(98)、ch04 (99)–(120)、ch05 (121)–(179)、ch06 (180)–(195)、ch07 (196)–(214)、ch08 (215)–(275)、ch09 (276)–(317)、ch10 (318)–(367)、ch11 无、ch12 (368)–(393)、ch13 (394)–(423)、ch14 (424)；源文 424 个编号公式须逐式保留。
- 图件 18 个已全部复制到 `源码/figures/`（与源 tex 引用名一致）；被 `%` 注释的旧图 `ellipticinstanton2.png` 不在源文件集合中，也不复制。
- 附录切换：源 tex 在 ch11 末有 `\begin{appendix}`、ch14 有 `\end{appendix}`；`main.tex` 在 ch12 前统一插入 `\appendix`，译文不写这两个标记。
- 定理环境：底本 12 个不编号的定理类段落标题（Claim/Theorem/Proposition/Remark/Notation 等）在译文中用 main 的无编号环境 claim/thm/prop/rem/defn/notn 呈现，不编号；这也使 `translate_kit.py check` 的「路线偏离」环境计数能够对齐。
- 公式适配：源 350 对 `\bea/\eea` 由 main 的定界宏在读取时转换成 `align`；源无 `\cr`、无 `\nonumber`，有 9 处嵌套 `split`，已全量测试。底本公式为全局连续编号 (1)–(424)，故 main 不采用 SY02-216 的 `\numberwithin{equation}{section}`。
- 测试编译：`工程文件/work/_buildtest/sample_test.tex`（main 前导 + sample + refs）已 xelatex 通过；`front_test.tex`（题名/摘要/导读/目录/sample/refs）两遍通过；`full_test.tex`（全部 excerpts 的原文 + refs）两遍通过，日志 `EQCOUNT=424`、0 error、0 missing character；详见交接报告。
