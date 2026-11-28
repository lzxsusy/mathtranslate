# 《导出代数几何》第一卷 校对组交接书

版本：2026-11-26 20:20
交接对象：独立校对组（新对话窗口 / 新 agent）
目标：**只校对，不重译**。逐章核对中译稿与原书，产出可执行的校订清单与 nLab 资料卡；不修改正文源文件，不改主控文件。

---

## 0. 先读这些（按顺序）

工程根目录：`C:/Users/admin/Downloads/DAG-数译`

1. `BRIEF.md` —— 工程总规范（术语、编号、质量门、nLab 卡规则）。
2. `TERMINOLOGY.md` —— **冻结术语表**，只读；表外词按「本表 > 香蕉空间 > nLab 判断 > 保持英文」。
3. `PROGRESS.md` —— 77 个单元的页码与完成状态（当前全 done）。
4. `reports/AGENT_BRIEF.md` —— 原译手的作业书（版式、文件命名、自检命令）。
5. `reports/vol1-final-report.md` —— 终期报告（完成度、已知局限）。
6. `reports/errata-summary.md` —— 165 条 errata 分类，**26 条数学/记号类优先复核**。
7. `reports/plan-vol1.md` —— 章/节/PDF 页范围与文件清单。

原书：`original/vol1.pdf`（568 页，只读，数学内容以 PDF 正文为准）
译本：`build/vol1.pdf`（477 页，术语对齐后）＋ `src/vol1/**/*.tex`
参考资料库：`C:/Users/admin/Downloads/无穷范畴参考资料/`
- `参考索引.md`（434 条术语 → nLab 链接）
- `nlab-pages.tsv`（20,215 条页面索引，可 grep）
- `cards/`（已有 53 张卡，勿重复造同名卡）
- `gaps.tsv`（29 条缺口）

---

## 1. 校对范围

全书 12 章 + 卷首 + 书末，按下列分组并行。每组的 PDF 页范围以 `reports/plan-vol1.md` 与 `PROGRESS.md` 为准。

| 组 | 范围 | 原书页 |
|---|---|---|
| front | 前言、致谢、引论、Part I/II/III/附录导言 | 8–43、206–213、310–323、458–463 |
| ch01-03 | 第 1–3 章 | 44–203 |
| ch04-06 | 第 4–6 章 | 214–307 |
| ch07-09 | 第 7–9 章 | 324–455 |
| ch10-12 | 第 10–12 章 + 参考文献/两个索引 | 464–568 |

**每个组必须逐章覆盖，不许只抽几页。** 若时间不够，按章写 `partial` 并说明覆盖了哪些页，不许虚报。

---

## 2. 校对什么（按优先级）

### A 级：数学与事实（必须逐条核）
- 定义/定理/命题/引理的**量词、方向、正负号、上下标、交换图箭头**是否与原书一致。
- 公式编号、定理编号是否为原书编号（原书格式：`节.小节.条`，如 4.3.2；附录 `A.1.5`）。
- 是否有**漏译的段落、公式、脚注、交换图**；是否有原文没有的增补（译者注除外）。
- 原文错误是否按「照原文译 + 译者注」处理，而不是静默改正。
- 交叉引用（如「见 §2.1.3」「由推论 3.1.4」）是否指向正确条目。

### B 级：术语与体例
- 是否违反 `TERMINOLOGY.md` 冻结表（一词一译；`ind-/inf-/pro-/n-` 前缀、QCoh/IndCoh/Ind/Pro/DAG/ppf 等保持英文的规则）。
- 表外新词是否走「本表 > 香蕉空间 > nLab > 保持英文」，是否登记到 `reports/term-proposals-*.md` / PROGRESS §9。
- 人名、定理名、缩写是否保留英文；英文括注是否每章首次出现时给出。
- 编号段落 `\pnum`、小节 `\subrun`、定理环境可选参数是否与原书版式对应。

### C 级：中文与排版
- 明显语病、硬译、指代不清、句子断裂；只记录，不重写全章。
- LaTeX：未定义宏、缺字、overfull 超过 5pt、tikzcd 箭头/标签错误、脚注丢字。
- 页眉、目录、索引、参考文献格式。

---

## 3. 产出格式（必须）

每组在 `reports/` 下写三个文件，tag 用组名（front / ch01-03 / ch04-06 / ch07-09 / ch10-12）：

1. `reports/review-<tag>.tsv` —— 逐条问题，UTF-8，Tab 分隔，表头固定：
   ```
   chapter	file	line	pdf_page	severity	type	original_en	current_zh	problem	suggested_fix	evidence
   ```
   - severity：`A` 数学/事实，`B` 术语/漏译，`C` 文字/排版。
   - type：`omission` / `math` / `term` / `numbering` / `latex` / `style` / `typo`。
   - `original_en` 抄原书英文（可截断，但保留关键短语）；`current_zh` 抄现译；`evidence` 写核对依据（PDF 页、公式号、nLab 条目）。
2. `reports/review-<tag>.md` —— 覆盖范围（章/节/页）、问题计数（A/B/C）、最严重的 10 条、未覆盖部分、总体判断。
3. `reports/review-cards-<tag>.md` —— 本组新生成的卡：slug、对应术语、用在哪节、nLab 链接。

**不要直接改 `src/vol1/` 正文**。所有修改建议写进 TSV，由主控统一应用；如某条是明显 LaTeX 编译错误（如未定义宏），可在报告里给出精确 sed/替换命令。

---

## 4. nLab 资料卡（硬要求）

凡为校对而**实际读过**一个 nLab 条目（Idea/Definition/References 任一节），就必须在资料库落一张卡。查过不留卡等于没查。

工作目录：`C:/Users/admin/Downloads/无穷范畴参考资料`

```bash
PY="C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe"
"$PY" tools/nlab_card.py new "<slug>" --why "DAG vol1 <章> 校对：核对 <术语> 的定义/文献"
# 然后编辑 cards/<slug>.json
"$PY" tools/nlab_card.py check --strict
```

卡片至少写清：
- `definition_zh`：自己的话，≥20 汉字，不能抄英文。
- `key_points`：≥3 条，写「为什么这样定义 / 与相邻概念差在哪 / 易错点」。
- `references`：nLab 页 References 给的原始文献，英文原样，≥1 条；不许编。
- `our_term`：对应冻结表哪个词；没有先例写「无先例-保持英文」。
- `used_in`：`vol1 chMM §X.Y`。
- `status`: `reviewed`；卡内**不得出现** `C:/Users/...` 绝对路径。
- `id` 必须是 `nlab/concept/<文件名 stem>`；`nlab_url` 以 `https://ncatlab.org/nlab/show/` 开头。

**每组至少 3 张新卡**（front 组至少 2 张）；优先补已有 55 张卡未覆盖、且正文真正用到的概念。不要为凑数造卡；不要重复已有 slug。写完把清单交给主控，**不要自己跑 `index`**（避免并发写索引冲突；主控最后统一跑）。

---

## 5. “传到仓库”

资料卡的**源头**是本机资料库 `无穷范畴参考资料/cards/`。校对结束后由主控统一：
1. `nlab_card.py check --strict`（0 error / 0 todo）；
2. `nlab_card.py index` 重建 `cards/INDEX.md`；
3. 把本卷新增卡与索引复制到发布仓库的独立目录
   `C:/Users/admin/Desktop/数译发布/gitee_shuyi/07_refs_nlab/cards-dag-vol1/`，
   写 `MANIFEST.tsv`（slug / title_zh / used_in / status）；
4. 复核 diff 后 commit + push（AtomGit 为主，Gitee 镜像）。

**校对组不要自行 push**；只负责把卡写对、写全，并在报告里列清单。主控统一提交，避免多手并发改仓库。

---

## 6. 边界与纪律

- 只读：`original/vol1.pdf`、`TERMINOLOGY.md`、`BRIEF.md`、`PROGRESS.md`、`main.tex`、`preamble.tex`、别人的章目录。
- 只写：`reports/review-*`、`cards/` 下自己的新卡。
- 不改 `src/vol1/` 正文；不改 `main.tex`/`preamble.tex`；不改 `PROGRESS.md`；不改冻结术语表。
- 不调用 `ask_user_question`；遇到不确定的数学判断，写进 TSV 的 `problem`，标 `A` 或「存疑」，不要猜。
- 编译单章用：`"$PY" tools/check_chapter.py <chNN> --tag review-<tag> --units ... --offset N`；不要编译整本 `main.tex`。
- 时间：先完成覆盖，再润色；做不完标 partial 并逐章报缺口。
- 无 `read` 工具时用 `ops_inspect_local_file`；读 PDF 文本用 `tools/pdf_pages.py text vol1 A-B`，核对公式/图用 `png` + `read_image`。

---

## 7. 完成回复格式

```
<tag> 校对完成
覆盖：<章/节/页>
问题：A <n> / B <n> / C <n>（TSV 路径）
新卡：<n> 张（slug 列表）
未覆盖/partial：<具体>
```
