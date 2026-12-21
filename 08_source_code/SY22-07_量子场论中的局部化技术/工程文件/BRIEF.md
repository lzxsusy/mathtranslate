# SY22-07 工程简报（BRIEF）

## 一、底本

- 题名：*Localization techniques in quantum field theories*（中译《量子场论中的局部化技术》）
- 作者：Vasily Pestun、Maxim Zabzine、Francesco Benini、Tudor Dimofte、Thomas T. Dumitrescu、Kazuo Hosomichi、Seok Kim、Kimyeong Lee、Bruno Le Floch、Marcos Mariño、Joseph A. Minahan、David R. Morrison、Sara Pasquetti、Jian Qiu、Leonardo Rastelli、Shlomo S. Razamat、Silvu S. Pufu、Yuji Tachikawa、Brian Willett、Konstantin Zarembo，共 **20 人**；**21 个单位**（`arxiv_src/authordata.tex`）。
- 出处：arXiv:1608.02952v5 [hep-th]，2016-10-13；底本 PDF **9 页**（**287,193 字节**，本机 `source/main.pdf`，offset 0，印刷页 = PDF 页；SHA-256 `7530dd84…db6eac2`）。
- 体裁：Journal of Physics A 专卷的**导言/前言**（foreword）。§1 Summary 自述专卷范围、编排、成书经过与引用格式；§2 Individual chapters 逐篇概述 17 篇贡献（标题+作者+一段摘要式介绍，`\volcite{PZ}`…`\volcite{KL}`）；§3 Volume structure 给章节非线性依赖与 17 节点关系图。无编号公式、无定理/定义/引理环境、无表格；原文 `\footnote` **2 个**（p2 预印本两 URLs；p8 图致谢 Yuji Tachikawa）；参考文献 17 条（`SU.bbl`）。
- 源文件：arXiv e-print 解包后的 `arxiv_src/SU.tex`（**348 行**，18,844 字节，SHA-256 `6e30433c…7cfa1`）、`authordata.tex`（2,624 字节）、`SU.bbl`（3,614 字节）、`SUdef.tex`、`header.tex`、`interrelation.pdf`（原图 25,145 字节）、`anc/LocQFT.pdf`（全卷 PDF）。`source/`、`arxiv_src/` 为 L4，工程 `.gitignore` 排除，不入库。
- 中文短题/成品名：**量子场论中的局部化技术**（工程目录 `SY22-07_量子场论中的局部化技术`；成品 `成品/SY22-07_量子场论中的局部化技术.pdf`）。

## 二、目标

按唯一任务书《自动推进任务书_2026-12-21.md》完成 S1 翻译 → S2 校对 → S3 资料卡+论证地图+结构图 → S4 本地工程文件；数学零臆造，原文笔误/图文不一致照排并注；xelatex 七项硬门全 0；`translate_kit gate/check`、`tools_checkchunks.py`、`tools_matheq.py`、`check_delivery.py` 实测；只写本工程与 `03_translations_meta/SY22-07/投稿信息.md`，**不碰** git、施工表、根 `.gitignore`、RELEASE_REGISTER、MANIFEST、stats、inventory 或其它工程（均由 Lead 负责）。

## 三、状态（最终，2026-12-22 凌晨）

**S1 翻译、S2 校对、S3 资料卡/论证地图/结构图、S4 本地工程文件全部完成。** 本班为主控 worker-07 单线完成（未派译手 subagent）；独立审校、仓级登记与提交推送由 Lead 负责（不在本班范围）。最终实测见 `work/check_report.md`，审校见 `reports/审校.md`。

- 底本 9 页 → 成品 **7 页**，**302,270 字节**，SHA-256 `d61ad96751b6c29ce310ed2e8153ebb7ef6f18f9d1c59cbb77239e2e87b730de`（前 16 位 `d61ad96751b6c29c`）。
- S1：**6 块**全译（ch01–ch06）；正文汉字 **3006**（ch01 461 / ch02 84 / ch03 622 / ch04 756 / ch05 1007 / ch06 76）；译注 **11** 条（全部 `\zhnote`、全部 `[依据：…]`）；原文脚注 **2** 条照译（编译后脚注 1–13 连续）；行内数学 **42** 个逐字符一致；无行间公式；17 个 `\volcite` 键（24 次调用）；参考文献 **17** 条照录。
- 术语 **78** 条数据（79 行含表头）；定义 **22** 条 d01–d22；疑点 **30 条** y01–y30（**已解 23、存档 7（y04,y05,y06,y07,y08,y09,y11）、未解 0**）；通读笔记四节齐；6 张契约均「已审」。
- S2：`tools_checkchunks.py -v` **6/6 PASS，失败 0**；`tools_matheq.py -v` 行内 42 全一致、失败 0；xelatex 三遍每遍 exit0：`errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0`；`translate_kit gate` exit0、`check` exit0、`contract --check` exit0；成品逐页 MuPDF 渲染并目检 7 页；主控自审 **严重 0、一般 0 遗留**（自审发现并修复 4 项一般版式/衔接问题，见 `reports/审校.md`）。
- S3：资料卡五件套齐；概念 **34** 条、命题 **26** 条 P01–P26；论证地图 **17 节点 N01–N17 / 21 边 E01–E21**（实线 16 + 虚线双向 5）；结构图 `figs/结构图.tex` → `.pdf`（**1 页，50,334 字节**，SHA-256 `d7baa531…6931bc1`）→ `.png`（**4512×2323 px，200 dpi，545,681 字节**）；xelatex 日志 0 error/0 Overfull/0 Underfull/0 Missing/0 Warning；图目检无重叠、无乱码、节点均标底本页。`源码/interrelation.tex` → `源码/interrelation.pdf`（中文重绘，**1 页，22,563 字节**，SHA-256 `6030ba29…7a1a62`），日志 0 error/Overfull/Underfull/Missing。
- S4（本地部分）：`版权与署名.md`、`BRIEF.md`、`HANDOFF.md`、`STYLE_GUIDE.md`、`work/check_report.md`、`03_translations_meta/SY22-07/投稿信息.md` 已写。**由 Lead 补做**：独立审校、施工表状态/完成时间、RELEASE_REGISTER 行、根 `.gitignore` 的成品 PDF 例外、MANIFEST/stats/inventory、git 提交与推送。`check_delivery.py` 结果见 check_report（`投稿信息.md` 写好后再跑，实测记入报告）。

## 四、目录结构

```
SY22-07_量子场论中的局部化技术/
├── source/main.pdf                  底本（L4，gitignore）
├── arxiv_src/                       e-print 源（L4，gitignore）
├── .gitignore                       排除 source/、arxiv_src/、编译中间品、页图/原文/源块/抽取文本/tmp
├── 版权与署名.md
├── 成品/SY22-07_量子场论中的局部化技术.pdf
├── 源码/
│   ├── main.tex                      由 tools_build_main.py 生成：article+ctex(Fandol)+题名/20作者/21单位/摘要/关键词/原题题注/目录+6块+refs
│   ├── refs.tex                      17 条 bibitem，由 tools_make_refs.py 从 SU.bbl 照录，只加 \raggedright
│   ├── interrelation.tex / .pdf      §3 原图中文重绘（TikZ standalone，1 页）
│   └── chunks/ch01–ch06.tex          6 块译文，11 条 \zhnote
├── 工程文件/
│   ├── BRIEF.md  STYLE_GUIDE.md  HANDOFF.md
│   ├── reports/审校.md
│   └── work/
│       ├── 通读笔记.md  glossary.tsv  definitions.tsv  疑点清单.tsv  chunks.json  check_report.md
│       ├── contracts/ch01–ch06.md     6 张译前契约（均「已审」）
│       ├── src_chunks/ pages/ pages_png/ orig_pages/ tmp/  （L4 派生/临时，gitignore）
│       ├── tools_split.py tools_make_refs.py tools_build_main.py tools_finalize.py tools_render.py
│       ├── tools_checkchunks.py tools_matheq.py
└── 资料卡/
    ├── 00-速览.md  01-概念.tsv  02-命题.tsv  02-论证地图.md  03-条款索引.md  04-术语文献勘误.md
    └── figs/结构图.tex → 结构图.pdf → 结构图.png
工程外：03_translations_meta/SY22-07/投稿信息.md
```

## 五、流程与关键决定

1. **先通读后落笔**：读任务书、样板、playbook 要点；通读 `SU.tex` 348 行与 9 页原图（`orig_p1–p9.png`、`pages/p001–p009.txt`），先写 `通读笔记.md`，再写 `glossary.tsv`、`definitions.tsv`、`疑点清单.tsv`、`chunks.json`、6 张手写契约；`translate_kit gate` 通过前不写任何 chunk。
2. **分块**（`chunks.json`）：ch01 §1 前段 p2（48–86）；ch02 §1 后段引用段 p2（87–114）；ch03 §2 开头+[1]–[4] p3–p4（116–170）；ch04 [5]–[10] p4–p5（172–243）；ch05 [11]–[17] p5–p7（245–328）；ch06 §3 正文+图 p8（330–337）。源行连续覆盖 §1–§3 与图（行 171、244、329 为块间空行；48–337 全区间无遗漏）。
3. **翻译**：17 篇贡献标题/作者保留拉丁原文；每篇介绍逐段译全；`\volcite` 17 键原样；行内数学照源（特殊：`${\mathcal N}=1$` 在 [13] 与 `$\mathcal N=1$` 逐处照源；`$S^1 \times S^3$` 等含空格照源）；原文脚注 2 条照译；新增 11 条 `\zhnote`（只注真会卡住处）。
4. **排版**：article + ctex(Fandol) A4 11pt、2.5cm、1.15 行距；题名页 20 作者 21 单位（`\fontsize{8.4}{9.9}` 压缩单位表以让目录留在一页）；保留 `\tableofcontents`（p1，4 条：概述 2/各篇贡献 3/全卷结构 5/参考文献 6）；脚注不齐右行（`\let\SYoldfootnote\footnote` + `\raggedright`）消除 URL Underfull；移除源块段末 `\\`（仅排版强制换行，非内容）消除空行 Underfull；去掉源 §3 前 `\newpage`（仅分页命令）避免 p5 大片空白并让 §3 正文接在 p5。以上均为排版层，不改正文文字/数学。
5. **§3 图**：`源码/interrelation.tex` 用 standalone + TikZ + ctex Fandol 重绘中文 17 节点、21 条边（与原图逐边核对，含 5 条虚线双向），照原图编号（Pasquetti 15/Minahan 16），自然宽 36.6cm，正文 `scale=0.4` 后约 14.6cm 宽，落在成品 p6 顶部；`源码/interrelation.pdf` 实测不被工程 `.gitignore` 忽略（`git check-ignore` 不命中；工程 `.gitignore` 只忽略 `源码/interrelation.aux|log`，不含 pdf）。`资料卡/figs/结构图.tex` 为 S3 地图：N01–N17 按正文编号（N15 Minahan、N16 Pasquetti），每节点加底本页，加图例与编号订正注，200 dpi PNG。
6. **质量门**：全部在工程根实跑，原文/命令输出见 `work/check_report.md`；未改任何全局表/其他工程/git。

## 六、已知偏差与遗留

- 底本 9 页（amsart 单栏）→ 成品 7 页（A4 中文 article）：版式差异非增删；成品多出关键词（译者拟）与原题题注（明示非底本字段）。
- §3 原图 15/16 编号互换照原图重绘并在译注 13 说明；S3 结构图按正文订正。原文拼写/语法小瑕（exampe、sublagebra、superymmetric 等）、作者名 Silvu/Silviu 不一致、bbl 的 xx/000 占位均记录不改。
- 任务书提「4 个原文脚注」，实测 2 个；已按实测登记（03 条款索引、04、疑点 y12），不虚报。
- 文献未外部核验（未联网）；17 条照录，`\volcite` 24 次/17 键。
- 排版可选观感（未处理、不影响硬门）：部分拉丁作者名在行末按 LaTeX 规则断词（如 Du-mitrescu、Raza-mat）；关键词在「全纯块；'t Hooft 极限」间换行；成品 p7 只有文献 [12]–[17]（末页大半空白，因参考文献自然跨页）。均无溢出/缺字/重叠。
- 无未解翻译阻塞；未解疑点 0。
- 仓级未做（Lead）：施工表、RELEASE_REGISTER、根 `.gitignore` 成品 PDF 例外、MANIFEST/stats/inventory、git、独立审校。

## Lead 终验回填（2026-12-22）

S1–S4 已全部完成。独立审校 `review07` 初评严重 0、一般 3、建议 5；Lead 已关闭 R07-02、R07-03，并采纳 R07-04/05/06/08 的修订或说明；R07-01（成品 p4 一处指代可再润色）作为不阻断签收的已知文风项留待再版，R07-07 可选润色保留。成品 PDF 未变：**7 页 / 302,270 字节 / SHA-256 `d61ad96751b6c29ce310ed2e8153ebb7ef6f18f9d1c59cbb77239e2e87b730de`**。Lead 独立重跑 gate/check/contract/checkDelivery/checkchunks/matheq 全通过；逐项处置与终验见 `reports/Lead验收记录.md` 及 `reports/独立审校_review07.md`。仓级登记、commit 与推送由 Lead 完成，最终哈希见施工表备注与 git 日志。
