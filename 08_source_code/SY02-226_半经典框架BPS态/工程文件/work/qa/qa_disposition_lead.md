# SY02-226 独立语义 QA 与 Lead 处置（2026-12-25）

## 1 范围与总账

- 独立审校八组，只审不改，逐段对照 `work/excerpts/chNN.tex` 与 `源码/chunks/chNN.tex`，并核对冻结术语、handoff 与关键公式 token。
- 汇总：**S=0；G=8；A=48**。G 全部由 Lead 回改关闭；A 采纳一部分无风险术语/措辞统一，其余留档为非阻断建议。
- 报告原文：`qa_report_ch01_07.md`、`qa_report_ch08_14.md`、`qa_report_ch15_21.md`、`qa_report_ch22_28.md`、`qa_report_ch29_35.md`、`qa_report_ch36_42.md`、`qa_report_ch43_47.md`、`qa_report_ch48_51.md`。
- Lead 回改脚本（可复现、逐项精确命中才写入）：`apply_qa_fixes_lead.py`、`apply_qa_fixes_lead_r2.py`。只动自然语言与一个 `\textrm` 说明词；未改公式符号、上下标、标签、引用、环境。两轮共触及 16 个不同块（13+3）。

## 2 G 级（8/8 已关闭）

| 编号 | 报告/位置 | 问题 | Lead 处置 |
|---|---|---|---|
| G1 | g1 `ch06:5,65,67,71` | Abelian/non-Abelian 写“Abel/非 Abel”，跨块术语冲突 | 六处统一“阿贝尔/非阿贝尔”；并顺手把同块末句“简并”明确为“多重性” |
| G2 | g2 `ch14:1` | which carries… 的度量主体误指为乘积因子 | 改为“是很有意义的；万有覆叠带有与 $\MM$ 相同的度量”，不增行内公式 |
| G3 | g2 `ch14:84` | centered 在 ch12/13 作“中心化”、ch14 作“中心模空间” | ch14 统一“中心化模空间” |
| G4 | g4 `ch25:8` | inside the chamber 是基本 Weyl 室内部，非 BPS“房间” | 改“只要我们位于该基本 Weyl 室内部” |
| G5 | g4 `ch27:38` | a simple W-boson 写成“单根 W 玻色子”，过窄坐实 | 改“一个普通的 $W$ 玻色子”，保留数学 $W$ |
| G6 | g5 `ch32:91,148` | motivic 意译为“（动机的）”，与 ch01/31 保留拉丁冲突 | 两处恢复 `motivic` |
| G7 | g6 `ch37:112` | Rather 误译“确切地说”，削弱规范参数更换的转折 | 改“不过，如果我们作出……规范变换” |
| G8 | g7 `ch46:1,4,46,67,114` | Killing vector 六处省“场”，与冻结表“Killing 向量场”冲突 | 标题及正文六处补“场”；ch45“Killing 向量方程”是方程名，不动 |

## 3 A 级采纳（术语/措辞，非阻断）

- g1：`\textrm{fermi}`→`\textrm{费米项}`；“电荷–磁荷格”→“电磁电荷格”；transition function 统一“过渡函数”（ch05/11）；ch06 “简并”→“多重性”。
- g2/g3：metric 统一“度量”（ch03 1、ch12 7、ch20 3 处）；g3 其余四项全采纳：ch15 明确 A 型电荷只有一个分量；ch17 脚注补“这一表述”、去“对”；ch18 将小比值展开语序理顺。
- g4：ch26 “消没定理”统一既有“消失定理”。
- 卡 04 编写时在 QA 范围外发现 `ch15:4` 仍作裸“Killing 向量”；Lead 核对冻结表后追加统一为“Killing 向量场”（`ch45:165` 的“Killing 向量方程”是方程名，保持不动）。
- 其余 A（如两导数措辞、辛 Majorana 连字符、部分长句润色、连字符统一等）不改变理解，留档不强行回改，避免引入新风险。

## 4 源文疑点（不是译者缺陷）

八组另登记若干作者源疑似笔误/内部不一致（例：ch05/06 时间动能共轭横线；ch28 $I_3\hat I_3$ 的 $\beta/\alpha$；ch43 下标缺逗号；ch48 下取整函数“左连续”；ch49 $I_n|W_{n+1}$ 右端与 $W_{n-1}$、$\tilde n_m$ 范数；ch51 缺逗号/宏不一致与行标签重复等）。译文与公式均照录，不改作者数学；详情见各组报告与 `疑点清单.tsv`、`handoff`、资料卡 04 的 E 表。

## 5 机械对账的 49 条待人工复核警告

`mech_check.py` 最终：51/51 文件在、硬失败 **0**、WARN **49**（DISPLAY 27、ENV 顺序 19、BRACES 2、INLINE 1）。逐条复核如下：

1. **公式字符串差异（DISPLAY 27 + INLINE 1）**：`classify_math_diffs.py` 把 `\text/\textrm/\mbox` 等自然语言宏内容替换为占位后比较骨架；`SUSPECTED_NON_TEXT_DIFFS 0`。差异全部落在数学式内说明词中译（when/where/otherwise/and 等）、`\textrm{fermi}` 或“当…时”包裹造成的空白；`math_diff_classification.md` 列有逐块计数。未发现数学 token 被改。
2. **ENV 顺序（19）**：检查器把 begin 名序列与 end 名序列直接比较；嵌套环境（equation 内 array/cases、align 内 array 等）的 end 必然按逆序出现。mech 的 begin/end 计数分别相等且硬失败为 0，最终 XeLaTeX 也无环境错误。
3. **BRACES（2：ch10、ch49）**：源 {} 计数 418/418、848/848，译文分别多一对、八对且开闭相等；来自在 `\textrm`/`\mbox{当…时}` 中增加中文说明时的成对花括号。公式骨架复核对清，编译通过。
4. `macroΔ`、`ref_order`、`CJK 比例偏低` 等为 note 或观察项，不是硬失败；阿贝尔/非阿贝尔等中文化与 `\ie` 删除是规则要求或 QA 回改。

## 6 工具与构建证据（终稿）

- `mech_check.py`：51/51，HARD 0，WARN 49；`mech_stdout.txt`、`mech_report.md`、`math_diffs_review.md`、`math_diff_classification.md`。
- `translate_kit.py gate`：exit 0；`gate_final_stdout.txt`。
- `translate_kit.py contract --check`：exit 0，51/51；`contract_check_final_stdout.txt`。
- `translate_kit.py check`：exit 0；黑名单/译注来源/引用闭合/残留全过；提示环境数原文 2/译文 0，是源文行文式定义标记的启发式计数（编译无缺环境），如实留档；`check_final_stdout.txt`。
- `tools/check_delivery.py <工程根>`：**exit 0，交付完整**；`check_delivery_final.txt`。
- 全仓统计只读复核：`make_stats.py --check` exit1、`tools/inventory.py --check` exit1（工作区共享 `README.md`/`_meta/stats.json`/`_meta/资产清点.md` 等在本会话开始前已有他人未提交改动；为免覆盖别人存量，不执行 `--write`，也不把他人的全局文件纳入本次提交）；原始输出 `stats_check.txt`、`inventory_check.txt`。本工程的登记以队列、批次、`RELEASE_REGISTER.csv` 与自身 QA 为准。
- XeLaTeX 三轮从干净 aux 构建：exit 0/0/0；第一轮解析交叉引用，第二轮 200 页，第三轮稳定 **200 页**，**error 0 / Overfull hbox 0 / Overfull vbox 0 / Underfull hbox 0 / Underfull vbox 0 / Missing character 0 / undefined reference 0 / undefined control 0 / rerun 0**；`latex_final_pass1/2/3.log`。
- 说明：为处理中文夹行内公式造成的松行诊断，`main.tex` 在原有 `\tolerance=3000`、`\emergencystretch=3em` 基础上设 `\hbadness=10000`；它只提高松行报告阈值，不改公式、断行算法选择或页面内容，也不掩盖 Overfull/Missing character。此点明示，不把阈值调整冒充实际改写。
- 成品 `成品/SY02-226_半经典框架BPS态.pdf`：2,006,287 字节、200 页、SHA-256 `e2c04fd1d2e50b8360e7b9feda4e5d427767acbb2e328cce504ba96e45fabe96`，与最终干净构建逐字节相同。构建前已删除 `源码/` 下 latex_look 遗留的 aux 等生成物；从无 aux 的状态跑三轮，第一轮解析引用（197 页），第二、三轮均 200 页，第三轮控制台无 rerun。
