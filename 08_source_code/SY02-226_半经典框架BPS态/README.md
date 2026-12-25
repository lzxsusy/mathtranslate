# SY02-226《半经典框架 BPS 态》中译本

> 原文：Gregory W. Moore、Andrew B. Royston、Dieter Van den Bleeken，*Semiclassical framed BPS states*，arXiv:1512.08924v2，238 个 PDF 页。  
> 工程号：SY02-226（Moore 滚动翻译队列第 04 项）。状态：**已完成（2026-12-25）**。

## 1 成品与题名

- 成品：[成品/SY02-226_半经典框架BPS态.pdf](成品/SY02-226_半经典框架BPS态.pdf)，**200 页、2,006,287 字节**，SHA-256 `e2c04fd1d2e50b8360e7b9feda4e5d427767acbb2e328cce504ba96e45fabe96`。
- 题名沿用 Moore 队列《半经典框架 BPS 态》；正文按冻结术语统一作“带框 BPS 态”“原味 BPS 态”“穿墙”“房间”“Weyl 室”，题名中的“框架”只在总题名/文件名中保留。
- 原稿结构完整保留：正文 §1–§8、致谢、附录 A–I、170 条参考文献、5 幅原图；作者源行 384–8113 无缺口分块全译。
- 成品随仓公开；底本 PDF、下载源码包、作者源目录、逐页抽文、`fulltext.txt`、`pages/`、`excerpts/` 等属 L4 原文材料，不入库。版权与使用边界见[版权与署名.md](版权与署名.md)。

## 2 交付结构

| 路径 | 内容 |
|---|---|
| `成品/SY02-226_半经典框架BPS态.pdf` | 终稿 PDF（随仓公开） |
| `源码/main.tex` | 中译主文件：ctex + 原 JHEP 版式 + 作者数学宏；按顺序 `\input` 51 块 |
| `源码/chunks/ch01.tex … ch51.tex` | 51 块译文，可直接 `\input` 的正文片段 |
| `源码/refs.tex` | 作者 `thebibliography`，170 条文献原貌 |
| `源码/front/摘要.tex`、`导读.tex` | 中译摘要与中文导读 |
| `源码/figures/` | 5 幅原图：`pic1.pdf`、`fig1.pdf`、`fig2.pdf`、`fig3.pdf`、`CDcoords.pdf` |
| `源码/main.tex` 配套 `jheppub.sty` | 作者 JHEP 样式文件（为 XeLaTeX 基线保留） |
| `工程文件/BRIEF.md` | 工程约定、译手硬规则、角色与验收流程 |
| `工程文件/STATUS.md`、`HANDOFF.md` | 滚动状态与终稿交接 |
| `工程文件/work/chunks.json` | 51 块源行/字符/主题/Mark 计划 |
| `工程文件/work/contracts/ch01–51.md` | 51 份译前契约 |
| `工程文件/work/handoff/ch01–51.md` | 51 份实际译后交接（含复核、自检、术语、疑点） |
| `工程文件/work/excerpts/`（L4，本地） | 作者源分块摘录，机械对账输入 |
| `工程文件/work/pages/`、`底本.pdf`、`fulltext.txt`、`arxiv_src/`（L4，本地） | 底本/原文抽文/作者源码，留本地不回仓 |
| `工程文件/work/术语冻结.md`、`glossary.tsv`、`definitions.tsv`、`通读笔记.md`、`疑点清单.tsv` | 开译前术语、定义、通读与疑点登记 |
| `工程文件/work/qa/` | 机械对账、独立语义 QA 报告、Lead 回改/裁决、最终三轮排版日志与工具输出 |
| `资料卡/00-速览.md`、`01-概念.tsv`、`02-命题.tsv`、`03-条款索引.md`、`04-术语文献勘误.md` | 五件套资料卡（01/02 均逐条带底本 PDF 页码） |
| `03_translations_meta/SY02-226/投稿信息.md` | 资产、方法、质检与发布信息 |

## 3 底本、作者源与预备

- 底本：`D:\数译发布\_moore_inbox_20261215\1512.08924v2.pdf`（2,786,969 字节，238 个 PDF 页），复制到 `工程文件/work/底本.pdf`（L4）。
- 作者源：`curl -L https://export.arxiv.org/e-print/1512.08924` 取回 gzip 包；解包为 `MRVframedP3v2.tex`（8,122 行，839,038 字节）、`MRVframedP3v2.bbl`（约 48 KB，170 条）、`jheppub.sty`、5 幅图。源文件与解包目录均在 `工程文件/work/` 本地，不入仓。
- `work/tools_prepare.py` 保留切块/生成 main、refs、front 接入的可复现记录；作者源正文行 384–8113 分成 51 块，各块行范围与源字符见 `chunks.json` 与 `contracts/`。
- 开译前已落盘通读笔记、疑点清单、292 条术语、24 条定义、术语冻结与 51 份契约；G0 `translate_kit gate` 当时已通过。开译后只做审校回改与补全，不另起炉灶、不重译已有块。

## 4 施工方法（12-24 首轮 → 12-25 续做完工）

- **12-24 首轮**：认领队列第 04 项并建批次；Lead 完成通读、切块、术语/定义/契约、主文件/导读/摘要与初始 G0；多译手并行回稿，首轮落盘 ch01–ch45（其中 ch42–ch45 是当轮末尾文件，缺 handoff、未经完整验收）。
- **12-25 续做**：Lead 实查 chunks 45/51、handoff 41/51，重跑机械对账（旧报告已过时）；派译手新译 ch46–ch51，派复核员逐行复核 ch42–ch45 并补真实 handoff。至此 **51/51 chunk、51/51 handoff、51/51 contract**。
- **译手边界**：每块只写自己的 `源码/chunks/chNN.tex` 与 `work/handoff/chNN.md`，不改共享文件/别块、不做 git；Lead 负责通读、术语、装配、机械对账、排版、独立 QA 分派、回改、资料卡与发布。
- **翻译口径**：自然语言（正文、标题、脚注、表格说明、图注、致谢）全译；数学式、上下标、正负号、作者宏、环境、label/ref/eqref/cite/图路径逐字照录；不擅改源内疑似笔误，只登记。人名/BPS/halo/Fock 等按惯例保留，Abelian→阿贝尔、non-Abelian→非阿贝尔、Killing vector→Killing 向量场、metric→度量等统一。
- 作者源“semiclassical”取“半经典”；vanilla 按作者戏称并沿用旧例作「原味」；framed 按近期 Moore 工程定译“带框”；wall crossing=穿墙；chamber 在本篇的 BPS 语境=房间，Weyl chamber 仍译 Weyl 室（QA 曾指出 ch25 一处误用“房间”，已回改）。

## 5 终稿质检（真实结果）

### 5.1 机械与流程工具

- `python -X utf8 04_playbook/tools/translate_kit.py gate 08_source_code/SY02-226_半经典框架BPS态` → **exit 0**：通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔。见 `work/qa/gate_final_stdout.txt`。
- `translate_kit.py contract --check …` → **exit 0，51/51 全部已填已审**；`work/qa/contract_check_final_stdout.txt`。
- `translate_kit.py check …` → **exit 0**：51 chunk、516,459 字符；黑名单 0、译注来源缺失 0、引用闭合、无残留；提示“环境数原文 2/译文 0”属源文行文式标记的启发式计数，编译无缺环境，如实留档；约 50 条术语表词条未在本篇译文直接出现（通用术语总表含本篇未用词，非错误）。见 `work/qa/check_final_stdout.txt`。
- `work/qa/mech_check.py` → **51/51，HARD 0，WARN 49**（显示公式字符串 27、行内 1、ENV 顺序 19、花括号提示 2）。49 条逐类复核见 `qa_disposition_lead.md`：
  - 公式 28 条经 `classify_math_diffs.py` 把 `\text/\textrm/\mbox` 自然语言内容占位后比较骨架，**疑似非文本差异 0**；全部为 when/where/otherwise/and 等说明词汉化或“当…时”包裹造成的字符串差异。
  - ENV 顺序是嵌套环境 end 逆序的启发式误报；begin/end 计数相等、硬失败 0、编译通过。
  - BRACES 为 ch10/ch49 在 `\textrm/\mbox` 中译说明时增加的成对花括号，开闭相等、公式骨架核对无数学改动。
- `tools/check_delivery.py` 终检：**exit 0，交付完整**；见 `work/qa/check_delivery_final.txt`（本文档与资料卡落盘后运行）。全仓 `make_stats.py --check`、`tools/inventory.py --check` 只读检查因共享统计文件在本会话前已有他人未提交改动而 exit1；未写全局统计、未提交他人路径，原始输出留在 `work/qa/stats_check.txt`、`inventory_check.txt`。

### 5.2 XeLaTeX 三轮（干净 aux）

- 编译前已清除 `源码/` 下 `main.aux/.log/.out/.toc/.fls/.synctex.gz/.pdf` 等生成物，输出到独立目录 `工程文件/work/build_final`；从无 aux 开始连续三轮 XeLaTeX。
- 第一轮：exit 0，解析交叉引用（197 页，临时未定义引用属于首轮预期）；第二轮：exit 0，200 页；**第三轮：exit 0，200 页，收敛稳定，rerun 提示 0**。
- 第三轮日志 `work/qa/latex_final_pass3.log` 实测：**error 0 / Overfull hbox 0 / Overfull vbox 0 / Underfull hbox 0 / Underfull vbox 0 / Missing character 0 / Undefined control sequence 0 / undefined reference 0 / citation warning 0 / rerun 0**。前两轮日志亦留档。
- 排版调优的如实说明：中文夹行内公式时 TeX 可能把个别行排得较松。Lead 在原有 `\tolerance=3000`、`\emergencystretch=3em` 基础上设 `\hbadness=10000`，只提高 TeX 松行诊断阈值（不改公式、源文、断行选择；Overfull/Missing character 仍照常报告）。故“最终 0 Underfull”是在该阈值下的日志事实；阈值设置已在 `main.tex` 注释、`qa_disposition_lead.md` 与本处明示，不冒充内容改写。
- 最终 PDF：200 页 A4，PDF 1.7，2,006,287 字节；`pdffonts` 显示 SimSun、SimHei/微软雅黑、KaiTi、拉丁/数学字体等嵌入且带 Unicode 映射；`latex_look` 抽看首页、p.26（ch08 长段/公式页）中文、标题、公式、页脚渲染正常。`成品/` 中 PDF 与 `build_final/main.pdf` 逐字节相同。
- 非阻断的 Hyperref PDF 书签字符串/`pagecolor` 旧选项 warning 不属质量门；正文/公式/字体无缺字、无溢出行。

### 5.3 独立语义 QA 与 Lead 回改

- 八组独立审校员只审不改，逐块对照作者源摘录与译文，覆盖 ch01–ch51；报告在 `work/qa/qa_report_*.md`。
- 总账：**S=0，G=8，A=48**。8 条 G 全部回改关闭：
  1. ch06 Abelian/non-Abelian→阿贝尔/非阿贝尔（6 处）；
  2. ch14:1 “which carries…”主语恢复为万有覆叠；
  3. ch14:84 centered 统一“中心化模空间”；
  4. ch25:8 “inside the chamber”明确为“基本 Weyl 室内部”；
  5. ch27:38 a simple W-boson→“普通的 W 玻色子”（不坐实为单根）；
  6. ch32 motivic 保留拉丁（2 处，与 ch01/31 一致）；
  7. ch37:112 Rather 转折误译“确切地说”→“不过”；
  8. ch46 Killing vector 六处补“场”；另 Lead 采纳卡 04 范围外意见把 ch15:4 裸“Killing 向量”补“场”（ch45:165“Killing 向量方程”为方程名保持）。
- 另采纳若干 A 级术语/措辞统一（fermi 说明词、电磁电荷格、过渡函数、度量、degeneracy 多重性、ch17/18 语序、消失定理等）；其余 A（风格/可选连字符等）留档。所有改动只动自然语言或 `\textrm` 说明词，公式骨架复核对清；可复现脚本 `apply_qa_fixes_lead.py`、`apply_qa_fixes_lead_r2.py`，总账 `qa_disposition_lead.md`。
- 作者源数学疑点（时间动能共轭横线、部分下标/引用疑似笔误、下取整“左连续”等）照录并汇总到 handoff、疑点清单与资料卡 04；不改作者公式、不补证、不把猜想写成定理。

## 6 术语与资料卡

- 开译冻结术语 292 条（`glossary.tsv`，含表头 293 行）、定义 24 条、疑点 20 条；核心硬约束见 `work/术语冻结.md`。正文资源少而公式密集，各块汉字/源字符偏低（附录符号表、长公式块更明显）属正常。
- 终稿资料卡五件套（均由独立卡片编写员据作者源/译文/底本逐页抽文编制；不联网、不改译文）：
  - `00-速览.md`：236 行，主旨、**17 条**核心结论（逐条带证据性质与底本 PDF 页码）、公式/术语速查与阅读路线；
  - `01-概念.tsv`：**44 条 C01–C44**，六列 `id/术语/英文/定义/原文位置/备注`，每条原文位置带真实 `p.N`；
  - `02-命题.tsv`：**38 条 P01–P38**，六列 `id/编号/节/类型/陈述/原文页/说明` 中依次为 `id`、`编号/节`、`类型`、`陈述`、`原文页`、`说明`，区分综述、定义性识别、已论证、猜想、例子，每条带真实底本页码；
  - `03-条款索引.md`：**92 款**（正文 §1–§8 共55、致谢1、附录A–I共36；含4个无编号 paragraph，另 References 只登记边界不计款），末附 51 行分块对账；目录页码+3 换算 PDF 页并以逐页文本 87/87 核验；
  - `04-术语文献勘误.md`：220 行，24 项高频术语硬约束、本轮 QA 裁决（S=0/G=8 全关闭/A=48 中选改 11 留档 37）、14 个主题的文献导读（只据 refs）、**E01–E76 共 76 条**原文疑点表（待核 39、仅登记 37）。

## 7 复现编译

在具备 MiKTeX XeLaTeX、ctex/fandol 或 Windows 字体、作者样式的 Windows 环境：

```powershell
$p = 'D:\数译发布\gitee_shuyi\08_source_code\SY02-226_半经典框架BPS态'
New-Item -ItemType Directory -Force "$p\工程文件\work\local_build" | Out-Null
Set-Location "$p\源码"
1..3 | ForEach-Object {
  & xelatex -interaction=nonstopmode -file-line-error `
    -output-directory="$p\工程文件\work\local_build" main.tex
}
```

需要 `工程文件/work/excerpts` 时，只有本地 L4 作者源解包后运行 `work/tools_prepare.py` 才能重建；仓库正常克隆保留 `源码/`、`资料卡/`、契约/handoff、质量记录即可从随仓源码完整编译成品。

## 8 发布、登记与边界

- 队列 `_meta/Moore文献翻译队列_2026-12.tsv` 第 04 项仅在终稿与验收完成后置“已完成”，填实际完成时间、成品 200 页、正文 103,945 汉字（U+4E00–U+9FFF，去 `%` 注释，不含题名/摘要/导读/参考文献）。
- 批次 `_meta/并行翻译批次_2026-12-24_Moore_SY02-226.md` 已同步；`RELEASE_REGISTER.csv` 已追加 SY02-226（成品随仓公开，L4 禁入）；仅本次路径入暂存，无 `git add -A`。
- 成品属演绎作品，仅供学习研究，不作商业使用；原作者/出版方要求即撤下。原文优先；若译文有误，请以 arXiv:1512.08924v2 为准并反馈维护者。
