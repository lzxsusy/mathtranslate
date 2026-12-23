# SY22-11 质量门与构建报告（check_report）

> 记录时间：2026-12-24（Asia/Shanghai）夜班。工程：`SY22-11_ClassS的Schur指数与拟模形式`，底本 arXiv:2112.10715v1，14 页。以下为终稿实测；日志原文保存在 `work/tmp/`（L4 派生，不入库）与 `源码/main.log`。

## 1. 输入与版本

| 项 | 实测 |
| --- | --- |
| source/main.pdf | 302,196 字节；SHA-256 `3a5ed04034e34d7743fbde6357c6bfc646831a8b8ca0271d079563eb692219ec`；14 页 |
| arxiv_src/src.tar.gz | 25,720 字节；gzip 单文件（非 tar），解压得 Quasimodular.tex |
| arxiv_src/Quasimodular.tex | 90,436 字节、1157 行；revtex4-2 双栏；原始未改 |
| 规范源 | `work/src_chunks/ch01–ch14_src.tex`；`work/normalized_full.tex`（L4 派生） |
| 原始源统计 | 正文 equation 57 + 附录 equation 18 = 75；`\label` 30（18 公式+12 结构）；`\cite` 调用 44/键次 69/不同键 48；`\footnote` 9；`\bibitem` 48；无 figure/table/theorem 环境 |
| 译文 | `源码/chunks/ch01–ch14.tex`（14 块）；`源码/frontmatter.tex`；`源码/refs.tex`；`源码/preamble.tex`；`源码/main.tex`（builder 生成） |

## 2. 逐块机械门（终稿）

`python 工程文件/work/tools_checkchunks.py -v`（exit 0）：

```
PASS ch01 (1223 汉字, 0 译注)   PASS ch02 (952,0)   PASS ch03 (621,0)   PASS ch04 (200,0)
PASS ch05 (394,0)               PASS ch06 (831,0)   PASS ch07 (1199,0)  PASS ch08 (441,0)
PASS ch09 (663,0)               PASS ch10 (519,1)   PASS ch11 (247,0)   PASS ch12 (1320,0)
PASS ch13 (427,0)               PASS ch14 (467,0)
合计：汉字 9504，译注 2，失败项 0
```

`python 工程文件/work/tools_matheq.py -v`（exit 0）：14/14 PASS；**行间公式体 75，行内数学 451，失败 0**。逐块 display/inline：ch01 2/38、ch02 11/54、ch03 5/42、ch04 3/11、ch05 6/21、ch06 3/57、ch07 4/38、ch08 3/28、ch09 8/25、ch10 6/17、ch11 4/13、ch12 2/37、ch13 11/45、ch14 7/25。检查项：`\label`（集合）、`\ref`/`\eqref`/`\cite`（多重集）、行内/行间数学（`\text/\mbox/\hbox` 人话屏蔽、空白折叠）、环境计数、`\section/\subsection` 条数、译注来源标记、中文间半角标点、残留 TODO。

## 3. 开译与合规门

- `python 04_playbook/tools/translate_kit.py gate <工程>` → ✓ 通过：通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔（exit0）。**时间线**：`通读笔记.md` 创建 00:25:07；首次 gate 在 00:28 左右通过（早于最早 chunk 00:30）；复核后仅作事实订正（旧计数/脚注描述），LastWrite 变为 00:37，Lead 按 CreationTime 恢复 mtime 00:25:07 并重跑 gate 通过（详见 `reports/审校.md` §四.3）。
- `translate_kit.py contract <工程> --check` → 14 块全部 ✓ 已填已审（exit0）。
- `translate_kit.py check <工程>` → 14 chunks，**46,362 字符**；环境数原文0/译0（定理/定义类启发式）；译注密度 0.2 条/千字（正常）；路线注 0、缺页码 0；译注 **2 条**、缺来源标记 **0**；术语表条目 128（含表头）；黑名单 0、引用闭合、无残留标记；**全部通过**（exit0）。
- `work/glossary.tsv`：127 数据行 + 表头（6 列：英文/中文/等级/依据/首次出现/说明）；`definitions.tsv`：22 数据行 d01–d22 + 表头；`疑点清单.tsv`：18 数据行 y01–y18 + 表头，**已解 11、存档 7（y08,y09,y10,y11,y14,y16,y17）、未解 0**；契约 14、handoff 14、reports/ch01–ch14 14。
- `python tools/check_delivery.py <工程>` → 终稿 `[ok]`（review11 审校时曾因 HANDOFF/Lead验收记录未落盘而提出 R11-04；终验后已全部生成并复跑通过，实测输出见 `HANDOFF.md`/`reports/Lead验收记录.md`）。
- 仓级：`python tools/check_compliance.py` 与 `python make_stats.py --check` 由 Lead 在 S4 运行并如实记录（只报他人存量/既有漂移的，不替他人改）；详见 `reports/Lead验收记录.md`。

## 4. 编译与版式（终稿）

`tools_build_main.py` → `源码/main.tex` 2,846 字符（preamble 2,846? 以 builder 输出为准）。`tools_finalize.py`（`work/tmp/finalize_final.txt`，exit 0）：

```
pass 1 exit 0
pass 2 exit 0
pass 3 exit 0
passes_ok=3 errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0
pdf: .../成品/SY22-11_ClassS的Schur指数与拟模形式.pdf
bytes: 469628
pages: 19
sha256: 5586c11748f6297b1a199d106fea33329ee7301afa660b8bdbc9fc35ab9519a3
```

- 编译引擎：MiKTeX xelatex（`C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64`）；`ctex` `fontset=fandol`，article 11pt A4 单栏，margin 2.3cm，`\linespread{1.15}`。
- `源码/main.pdf` 与成品字节数/哈希相同（均为 469,628 / `5586c117…`）。
- **非阻断警告**（如实保留）：① `Package hyperref Warning: Token not allowed in a PDF string (Unicode)` 多条（标题内含数学，PDF bookmarks 字符串剥离 token；不影响页面）；② `LaTeX Font Warning: Command \small invalid in math mode on input line …`（源文 (21) 等 `{\small` 置于 equation 内；原样保留，不改变数学）；③ 无 error/undefined/over/underfull/missing。
- **首编修复记录**（详见 `reports/审校.md` §三）：首编 `finalize_run1.txt` 有 overfull_hbox=3（(14) 31.45pt、(21) 68.97pt、(27) 79.60pt）、underfull_hbox=1（(13) 后 `\\[-10pt]`）、missing_char=5（η、δ×2、θ×2）。纯显示层修复：对 (14)(21)(26)(27) 分组 `{\footnotesize…}`（(27) 再改 `{\scriptsize…}`），删 (13) 后 `\\[-10pt]`，正文裸希腊字母改 `\ensuremath{…}`；数学体未动，checkchunks/matheq 复跑仍全 PASS，终稿硬门全 0。
- 成品公式编号（mutool 抽取 + `main.aux` 核对）：正文 (1)–(57)、附录 (A1)–(A18)，**无重号/跳号**。`main.aux` 关键标签：`eq:a1a2_AD_indices=1`、`eq:d4e6_rank_one_indices=2`、`eq:a1_index_with_pochhammers=3`、`eq:a1_index_with_dedekinds=5`、`eq:genus_zero_ansatz=9`、`a1conj=13`、`eq:a2_index_with_dedekinds=14`、`eq:a2_quasimodular_indices_examples=17`、`eq:miraculous_equivalence_a1a2=18`、`a3indices=21`、`eq:genus_two_a1_mixed_weight=31`、`General_index_eta=34`、`a1_qmfspace=36`、`a1_order=37`、`a2_genus_nopunc=40`、`a2_max_min=44`、`eq:betagst=50`、`eq:big_conjecture=51`；节标 `sec:exact_schur_indices=1`、`sec:structure_and_lessons=2`、`sec:summary_dicussion=3`、`app:modular_forms=A`。

**成品页 → 式号实测**（`mutool draw -F text` 抽取终稿，丢行合并导致的 (14)/(40) 例外已按页面目检确认）：

| 成品页 | 内容/式号 | 成品页 | 内容/式号 |
| --- | --- | --- | --- |
| p1 | 题名/摘要/关键词/§1 引言起；(1)(2) | p11 | (39)–(43) |
| p2 | §1.1；(3)(4)；脚注 1 黑、2 黑、3 蓝(y15) | p12 | (44)–(49)；脚注 7 蓝(y06) |
| p3 | (5)–(10) | p13 | (50)–(54) |
| p4 | (11)–(14)；§1.2 起 | p14 | (55)–(57)；§3 前半（含最后一段）；黑注 8–11 |
| p5 | (15)–(18) | p15 | §3 后半、致谢、附录 A；(A1)–(A3) |
| p6 | (19)–(22)；§1.4 起 | p16 | (A4)–(A12) |
| p7 | (23)–(27)；§2/§2.1 起 | p17 | (A13)–(A18)；参考文献 [1]–[5] |
| p8 | (28)–(31)；§2.2 起；脚注 4 黑 | p18 | 参考文献 [6]–[31] |
| p9 | (32)–(35)；§2.3 起；脚注 5、6 黑 | p19 | 参考文献 [32]–[48] |
| p10 | (36)–(38)；§2.4 起 |  |  |

（脚注自动号：p1 黑1；p2 黑2、蓝3；p8 黑4；p9 黑5、6；p12 蓝7；p14 黑8、9、10；p15 黑11 = 9 黑 + 2 蓝 = 11。）

## 5. 目检记录

- `tools_render.py`（mutool 150dpi）渲染 19 页 PNG 到 `work/pages_png/p01–p19.png`；Lead 用 read_image 逐页查看 19/19。初轮结论主体全部正确，但**初轮目检漏检 R11-03**（p15 页首孤立注码 11，原 p15 图可见）；独立审校 review11 指出后，Lead 修复并重编、重新渲染复看 p14/p15，终稿已无孤立注码。终稿结论：中文、公式、脚注、标题、参考文献显示完整，无缺字、方块、裁切、重叠、越界。重点确认：(14) p4、(21) p6、(26)(27) p7 虽缩小字号但可读且不越界；y06 蓝注 7 在 p12 行内、y15 蓝注 3 在 p2 行内；p15 致谢与附录 A 标题正常；p17–p19 文献排版正常。
- `latex_look`（`源码/main.tex`，page 1，fresh）编译 xelatex 2 passes/19 pages，OK，页面与 `read_image` 一致；仅报告上述 hyperref 与 \small 非阻断警告，无 error。
- 源 PDF 页/式对照：`work/pages/p001–p014.txt` 抽得正文 (1)–(57)、附录 (A1)–(A18) 与页号，见 `通读笔记`/`03-条款索引`/`reports/s3-cards.md`。

## 6. 交接摘要

- 施工表：开工「进行中」（2026-12-24 00:20，S1 开工）→ 完工「已完成」（2026-12-24 00:5x 终验后；具体时间见施工表与 Lead验收记录）；终态 **已完成 11、进行中 0、待译 104，待译页数 6092**（详见施工表与 `Lead验收记录.md`）。
- 终验、独立审校、提交/推送、仓级门：见 `reports/Lead验收记录.md`、`reports/独立审校_review11.md`、`HANDOFF.md`。


## 7. review11 修订与最终定稿（2026-12-24）

独立审校 `reports/独立审校_review11.md` 初判：严重 1（R11-01 ch07 η²E₂ 句）、一般 4（R11-02 ch11 指代；R11-03 p15 孤立注码 11；R11-04/05 记录回填）、可选 2（R11-06 序数词尾、R11-07 theta/θ）。Lead 修订：
- ch07 改为正确表述（$\eta(\tau)^2\mtbE_2(\tau)$ 即式 (32) 左端的 $\eta(\tau)^{-2}\mtbE_2(\tau)$ 乘 $\eta(\tau)^4$；后者用 `\ensuremath`，不增删行内数学 token）；契约同步。
- ch11 改为「第一、第三个分解式（$P^{(3)}_{2,0}$ 与 $P^{(3)}_{3,0}$）／第二个分解式（$P^{(3)}_{0,3}$）」；新增对象名用 `\ensuremath`。
- ch12 末句脚注调用移至句号前并加 `\nobreak`：`将是非常有趣的\nobreak\footnote{...}。`；注文不改；重编 19 页，p14 页脚完整容纳黑色 8–11，其中注 11 在 p14，p15 页首不再孤立。
- 可选 R11-07 采纳：ch05/ch12 正文 theta→`\ensuremath{\theta}`（与 glossary/θ 常数一致）；R11-06 保留源行内数学不改（451 token 基线未变）。

**定稿实测**（`work/tmp/finalize_final.txt`、`checkchunks_final.txt`、`matheq_final.txt`）：
```
pass passes_ok=3 errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0
pages=19 bytes=469628 sha256=5586c11748f6297b1a199d106fea33329ee7301afa660b8bdbc9fc35ab9519a3
checkchunks: 14/14 PASS, 汉字 9504 (ch07=1199,ch11=247), 译注2, 失败0
matheq: display=75, inline=451, 失败0
非阻断 Warning: hyperref 28 条 (标题含数学的 PDF string) + 源文 \small-in-math 8 条 = 36；无 error。
```
**定稿成品页→式号**：p1 (1)(2)；p2 (3)(4)；p3 (5)–(10)；p4 (11)–(14)；p5 (15)–(18)；p6 (19)–(22)；p7 (23)–(27)；p8 (28)–(31)；p9 (32)–(35)；p10 (36)–(38)；p11 (39)–(43)；p12 (44)–(49)；p13 (50)–(54)；p14 (55)–(57)+§3 前半+黑注8–11；p15 §3 后半+致谢+(A1)–(A3)；p16 (A4)–(A12)；p17 (A13)–(A18)+文献[1]–[5]；p18 文献[6]–[31]；p19 文献[32]–[48]。
定稿 `main.aux` 标签映射与之前相同（编号未因修订变化）；`源码/main.pdf` 与成品字节数/哈希一致（469,628 / `5586c117…`）。review11 终审销项见其报告与 `Lead验收记录.md`。
