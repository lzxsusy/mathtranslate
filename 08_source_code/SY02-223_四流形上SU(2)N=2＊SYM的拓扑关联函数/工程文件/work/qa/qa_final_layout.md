# SY02-223 终稿编译与版面验收（Lead，2026-12-21）

## 一、交付二进制

- `源码/main.pdf` 与 `成品/SY02-223_四流形上SU(2)N=2＊SYM的拓扑关联函数.pdf` 逐字节相同：**147 页，1,297,982 字节，sha256 `5e99484d85d6bb49c8d3f3c1a52fa4460859d1c688b90711a4618f68d2a273e5`**（最终 `latex_look` 重编后同步复制）。
- 编译引擎：MiKTeX `xelatex`，`-interaction=nonstopmode -halt-on-error -file-line-error`。主文件 `源码/main.tex`：amsart + ctex（fandol）中文，沿用作者全部数学宏；唯一图件 `源码/figures/fundgamma2F.pdf`；参考文献 `源码/refs.tex` 为作者源内联 `thebibliography` 186 条原貌。
- 最终日志：`work/qa/latex_delivered.log`（`latex_look` 对最终源码编译后的日志，0 error、0 Overfull hbox/vbox、0 Underfull hbox/vbox、0 Missing character、0 undefined reference/citation、0 rerun warning），`main_delivered.aux` 为对应交叉引用快照。

## 二、编号方案的根因修复（终稿关键修复）

- 作者源开头把 `%\numberwithin{equation}{section}` 注释掉，JHEP3 类下底本仍按节编号（p.25 有 (2.56)、(2.57)…，p.26 有 (2.64)、(2.65)…，p.97 有 (7.13)–(7.15)，附录有 (A.12)/(B.18) 等）。最初直接移植到 amsart 时沿用了全局流水编号，使 \ref 显示为 59、67、…，与底本编号体系不一致。
- Lead 在 `源码/main.tex` 与生成脚本 `work/tools_prepare.py` 显式加入 `\numberwithin{equation}{section}`，清理 aux 后重编；最终 `main.aux` 实测：`Cttv2 → 2.56`、`tauvtauUV → 2.64`、`CphijC → 2.65`、`SW1Final → 7.23`、`u2DPSfinal → 7.32`、`u3DPSfinal → 7.40`，与底本公式号一致；终稿 PDF 抽检 p.98 显示 (7.13)–(7.15)、p.137 符号表交叉引用 (2.17)、(2.20)、(4.16)、(4.18)、(7.23) 等均为按节编号。公式本体、标签、引用键、公式顺序均未改。
- 底本 p.9 原稿写 identities (2.64)/(2.65)，而 p.139 §9 与源 label 指示 (2.56)/(2.64)；译文两处各按源自动引用（故也保留作者源内部不一致），只在 `资料卡/04` 新增 E60 登记并提醒作者核对；资料卡 00/03 的 §9 条目按 (2.56)、(2.64) 表述。

## 三、编译门（目标项实测）

从删除 `main.aux/log/out/toc/pdf` 的干净状态开始编译三轮：

| 轮次 | exit | pages | error | Overfull hbox | Overfull vbox | Underfull hbox | Underfull vbox | Missing character | undefined ref/cite |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 冷启动 pass1 | 0 | 145 | 0 | 0 | 2（1.28618pt、2.79031pt，跨页引用未稳定时临时） | 0 | 0 | 0 | 有（正常首轮，Rerun to get 3） |
| 稳定后 pass2 | 0 | 147 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 稳定后 pass3 | 0 | 147 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 稳定后 pass4 | 0 | 147 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 最终 `latex_look` 重编（2 passes） | 0 | 147 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

- **结论：终稿在 aux 稳定后连续三轮（pass2–4）及最终交付编译均为 0 error / 0 Overfull hbox / 0 Overfull vbox / 0 Underfull hbox / 0 Underfull vbox / 0 Missing character / 0 undefined ref or cite。** 冷启动首轮的两条 Overfull vbox 是交叉引用未稳定时的临时页流，不是终稿问题；未用 `\hbadness/\vbadness` 改阈值掩盖，所有日志 `work/qa/latex_cold_pass1.log`、`latex_final_pass1..3.log`、`latex_delivered.log` 可复核。
- 非阻断类/字体提示（不影响上述门禁，未隐藏）：amsart 关于 abstract 位置的提示、hyperref PDF string、`!h` float specifier、amsmath split/`\atop`、\frak obsolete、Fandol 某 sc 字形与 `\SMALL invalid in math mode` 后用默认字形等。中文正文、希腊字母与全部目标字符实际 0 Missing；数学渲染见抽检页。

## 四、版面清零轨迹

- 初稿（全部中文换算完但未调版）实测 **65 条 Overfull hbox、1 条 Overfull vbox、1 条 Underfull hbox**（主要是原英文宽公式与重排后的表格）。
- Lead 仅作排版处理，不改数学或自然语言命题：对 38 个超宽显示式按超出量局部加 `{\footnotesize…}`（35 个）、`{\scriptsize…}`（2 个：ch18:150、ch21:283）、`{\tiny…}`（1 个：ch21:99）；对 3 个表：ch22 表局部 footnotesize，ch23 表局部 footnotesize 且 p 列宽 3/5/5cm→2.4/4.5/4.5cm，ch30 长符号表局部 footnotesize 且 p 列宽 2/12cm→2/9.6cm；ch26 脚注的 Eilenberg-Maclane 加 `\mbox` 并删去冗余「在此」以免 underfull。逐项见 `work/qa/layout_changes.tsv`（42 个起始行记录，含表与 mbox）。
- 上述处理只增加字体/间距/列宽等排版 token；`mech_check.py` 的白名单只忽略 `footnotesize/scriptsize/small/tiny/mbox` 控制序列计数，另对作者 `$u-$plane` 连字符误入数学模式的唯一排版小疵按 `$u$` 书面规范化；**其余 label/ref/eqref/cite、环境、控制序列、行内/行间数学逐块仍与作者源匹配（30/30 OK）。**

## 五、视觉验收（交付 PDF）

- `latex_look` 最终构建：147 页、toc 91 entries；渲染第 1 页至 120 dpi 并读图：中文题名、作者、摘要、译者导读起首清晰，版心居中，无文字重叠/截断，页脚 1。`latex_look` 报告的 9 项为类/字体/浮动体等非门禁提示，不是 error 或盒子问题。
- 用 PyMuPDF 从最终 `源码/main.pdf` 另渲染并目检：**p.98**（§7.2 最密的 `\tiny` 公式块及上下文）：公式虽小仍完整可读，无裁切或越界，编号 (7.13)–(7.15) 正常；**p.105**（§7.3 表 5 与表 6 所在表格页）：表线完整、居中，无溢出，正文接续正常；**p.137**（附录 D 长符号表尾页）：两列长表完整未越界，符号与说明逐行对齐，公式引用已是 (2.17)/(2.20)/(4.16)/(4.18)/(7.23)/(7.32)/(7.40) 等按节编号。
- 视觉记录仅证明版面无裁切与可读性；语义验收见四份独立 QA 报告及 Lead 回改记录。
