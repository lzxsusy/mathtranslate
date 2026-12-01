# 变更记录

## 2026-12-01

### 建工程与底本处理

- 从 `01_Neitzke_Moduli_of_Higgs_Bundles_UT_Austin_2016.pdf`（125 页，1,052,475 B，pdfTeX 生成、有文字层，构建 `ae661c9` / 2021-11-28）建工程，号段 SY02-66（磁盘最大号 65 之后）。
- `translate_kit.py prep` 产出 `work/pages/p001..p125.txt`、`fulltext.txt`（282,876 字符）、`pages.json`、`chunks.json`。
- 底本性质记录：作者自标 "Preliminary and incomplete draft"，p1 自述 "extremely incomplete, unreliable, full of mistakes and omissions"。**用户指令要求全译**，故按全译处理，并在译者说明与资料卡中明确标注草稿性质。

### 编号体例认定（本书最大的坑）

- 原文有三套独立计数器，格式上都打印成 `X.Y`：章（1–7）、小节（54 个）、定理类陈述（239 条）；另有独立习题计数器（120 道）。
- 早期用「行首类型词 + 编号」正则抽取，会漏掉无括注标题的命题 5.6、5.7、6.38（只数出 236 条），也会把习题误当陈述。
- 改为整页空白归一后按「编号从 1 起连续递增」贪心恢复，得到 239 条、无缺号：§2 56 / §3 52 / §4 27 / §5 37 / §6 40 / §7 27；习题 120 道。工具：`work/tools/_inventory.py`（权威清单）、`_mkchunks.py`（显式起止编号）、`_mkcontracts.py`、`_mkindex.py`、`_checkchunks.py`。
- 类型分布：Definition 88、Proposition 65、Example 49、Theorem 20、Lemma 10、Corollary 7。

### 体系文件

- `work/译写规范.md`：陈述体例（类型 + 编号 + 可选括注标题）、环境清单、公式 `\tag`、译注上限与来源要求、文本层损坏的还原规则。
- `work/glossary.tsv` 132 条、`work/definitions.tsv` 32 条（带页码来源）、`work/通读笔记.md`（四节）、`work/疑点清单.tsv`（21 行，未解 0）、13 张已审译前契约。
- `work/chunks.json` + `work/_chunkmap.tsv`：13 块按节切分，每块带起止页、字符数、陈述编号清单。
- `源码/preamble.tex` 自 SY02-64 改造：新增 `\mkenv` 双可选参数（编号 + 括注标题），最终用 `\NewDocumentEnvironment{O{} O{}}` 实现；宏表扩充到 Higgs 丛所需的 `\Bun \Conn \Higgs \GL \SL \SU \SO \Spin \tM \fX` 等。
- `源码/main.tex`：标题页（中英题名、作者、125 页、底本版本号、数译 v1.0）+ 译者说明七段 + 目录 + 13 块。

### 分块翻译（13 块 / 239 条）

| 块 | 页 | 陈述 | 条数 | 习题 |
|---|---|---|---|---|
| ch01 | 9–16 | 2.1–2.20 | 20 | 7 |
| ch02 | 17–25 | 2.21–2.54 | 34 | 4 |
| ch03 | 26–37 | 2.55–3.17 | 19 | 19 |
| ch04 | 38–47 | 3.18–3.37 | 20 | 11 |
| ch05 | 48–55 | 3.38–3.41 | 4 | 11 |
| ch06 | 56–62 | 3.42–3.51 | 10 | 6 |
| ch07 | 63–70 | 3.52–4.25 | 26 | 5 |
| ch08 | 71–79 | 4.26–5.16 | 18 | 13 |
| ch09 | 80–91 | 5.17–5.37 | 21 | 14 |
| ch10 | 92–99 | 6.1–6.13 | 13 | 7 |
| ch11 | 100–107 | 6.14–6.33 | 20 | 9 |
| ch12 | 108–116 | 6.34–7.7 | 14 | 11 |
| ch13 | 117–125 | 7.8–7.27 + 参考文献 | 20 | 3 |

- `_checkchunks.py` 逐块核对：13 块全部 OK，239 条一条不缺、一条不重，习题 120 道与 `_inventory` 完全一致。
- ch04 起初漏了 3.18/3.19（原文这两条与 3.20 之间的分界落在页界上），由补丁任务补入，并加译注指出 3.19 陈述里的 $(1-i\zeta I_3)$ 与证明里的 $(1+\zeta I_3)$ 不一致。
- ch09 收尾含 §6 标题与引言段（按页归属），ch10 从 6.1 起、不再开 `\section`；首次拼装时两处都开了 `\section{Higgs 丛}`，导致 `Label 'sec:6' multiply defined`，删 ch10 的那处后消失。

### 编译排错

1. `\newenvironment{#1}[2][]` 在 LaTeX 里只能有一个可选参数，`\begin{defn}[2.11][矩映射]` 会把正文当第二个必选参数吞掉，报 `! Extra }, or forgotten $.` 与 `Missing character: There is no ） in font [lmroman12-regular]`。改为 `\NewDocumentEnvironment{#1}{O{} O{}}`（xparse 语法，LaTeX2e 内核自带），问题消失。
2. `源码/` 下残留上一轮构建的 `main.aux`（里面有两份 `sec:6`），使 `-output-directory` 的构建一直读旧 aux、反复报重复标签。清掉 `源码/main.aux` 等产物后正常。
3. 命题—构造式的长公式 (6.74)（$GL(2)$ 的 Hitchin 截面）超宽 18.9 pt，改用 `gathered` 断成两行。
4. 环境头「中文名 + 编号 + （括注标题）」里，中文全角右括号与句点之间被 xeCJK 插入胶，看上去像「） .」。改为把句点放进右括号所在组并加 `\kern-0.30em` 收拢。
5. `\verb|...|` 里出现希腊字母/数学符号会报 `Missing character: There is no ∂ in font [lmmono12-regular]`，改为数学式与 `\texttt{}`。

**最终编译**：xelatex 三遍，**116 页，0 error，0 Overfull，0 Missing character，无重复标签**；残留 4 条 Underfull（「短行 + 长公式」，不影响版面）。

### 质检

- `translate_kit.py check`：首轮报 5 处「残留标记」（`待核`/`待补` 出现在译注的正常行文里），改写措辞后 **全部通过**：黑名单 0、译注来源 0 缺失、引用闭合、无残留标记；译注 40 条、术语 132 条。
- `translate_kit.py gate`：**通过**（通读笔记齐、疑点未解 = 0、术语与定义已登记、13 张契约已审、通读早于落笔）。
- `latex_look` 抽检：p1 标题页、p3 目录、p82 §5 末与 §6 头（环境头版式、命题 5.36 与例 5.37 的括注标题）、p116 参考文献末页。

### 资料卡六件

- `00-速览.md`、`01-结果清单.md`（28 条承重，A–F 六组）、`02-论证地图.md`（六条主链 + 三条岔路）、`03-条款索引.md`（239 条陈述 + 120 道习题）、`04-术语文献勘误.md`（术语 30 条裁决、51 条文献用途分组、10 条命名坑、3 条待核）、`05-原文勘误详注.md`（会算错的 5 条、作者留的洞、记号冲突、文本层损坏、参考文献 5 条问题、没做的事）。

### 已核实并写入译注/资料卡的原文问题（摘要）

- (7.1) p111 `d = −K(g−1) = ½χ(C)` 漏因子 $K$；同页 $d'=-K^2(g-1)=½\chi(\Sigma)$ 自洽，可见错在 (7.1) 第二等号。
- 定理 5.16 的指标公式 p78 作者自己写「looks a bit suspicious for $g<2$」。
- 命题 2.56 p26 `ker Ω ⊕ ker Ω` 应为 $\ker\Omega\oplus\ker\overline{\Omega}$。
- (6.38) p96 的 `1` 是 $\mathrm{End}(E)$ 的单位元，不是数字 1。
- p85 `D∞̸ ∈O` 应为 $D_\infty\notin O$；全书 `≠/∉` 破损 33 处。
- 参考文献 51 条：正文 65 组 `\cite` 全在范围内；约 15 条缺标题；4 处 DOI 带 UT Austin 代理前缀。

### 待办（下一版）

- `03_translations_meta` 与 `RELEASE_REGISTER` 登记、`版权与署名.md` 生成、队列表更新、推送 AtomGit / Gitee。
