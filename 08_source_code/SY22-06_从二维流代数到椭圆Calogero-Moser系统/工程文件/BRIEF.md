# SY22-06 工程简报（BRIEF）

## 一、底本

- 题名：*Elliptic Calogero-Moser System From Two Dimensional Current Algebra*（中译《从二维流代数到椭圆 Calogero–Moser 系统》）
- 作者：Alexander Gorsky、Nikita Nekrasov（Institute of Theoretical and Experimental Physics, Moscow；源题目页报告号 ITEP-NG1/94, hepth/9401ddd 照录）。
- 出处：arXiv:hep-th/9401021v1 [hep-th]，1994-01-06；底本 PDF **8 页**（96,495 字节；本机 `source/main.pdf`，offset 0，印刷页 = PDF 页；PDF 元数据与原页边注为 arXiv:hep-th/9401021v1 6 Jan 1994，题下 `\today` 排印为 2018-09-24 系编译日）。
- 体裁：1994 年旧式 `\documentstyle[12pt]{article}` 单文件短稿；无图、无表、无定理/定义环境、无原文 `\footnote`；4 节、编号公式 7 条、无编号 `$$` 行间式 13 条、17 次 `\cite`、10 条参考文献。
- 源文件：arXiv e-print `src.tar.gz`（5,959 字节，单个 gzip 旧式 TeX；响应头 `Content-Disposition: attachment; filename="arXiv-hep-th9401021v1.gz"`）→ 解压 `arxiv_src/hep-th9401021.tex`（14,117 字节，379 行）。`source/`、`arxiv_src/`、原始抽取文本与页图均为 L4，仅本机保留，`.gitignore` 排除，不入库。
- 任务队列：`D:\数译发布\全景物理数学2022_参考文献\施工表.tsv` 的 **SY22-06 / P2022-0701 / §6.3 / W1 / 8 页**行。2026-12-21 20:00 开工现场：115 行；SY22-01/02/03/04/05 已完成（5），待译 109（6147 页），无进行中，无推送失败备注；SY22-06 目录不存在、无他人占用，按工程号取最早待译并立即置「进行中 / 开始 2026-12-21 20:00 / 备注 S1 开工…」。

## 二、目标

按唯一任务书《自动推进任务书_2026-12-21.md》完成 S1 翻译 → S2 校对 → S3 资料卡+论证地图+结构图 → S4 登记/质量门/提交推送；数学零臆造，原文笔误或记号张力照排加译注，xelatex 三遍硬门与 `translate_kit gate/check`、`check_delivery`、独立只读审校；只推进这一篇。

## 三、状态

**S1 翻译、S2 校对、S3 资料卡/论证地图/结构图、S4 登记/质量门/提交推送均已完成（2026-12-21 夜班，Asia/Shanghai）。** 最终 commit、推送哈希与仓规实测原文见 `HANDOFF.md`、`work/check_report.md`。

- 底本 8 页 → 成品 **5 页**，**269,041 字节**，SHA-256 `ee304c5f245d8e371208570c2e3db5ab80ecf39052ec8e043f75cb3947d463be`（前 16 位 `ee304c5f245d8e37`）。
- S1：**7 块**全译（ch01–ch07）；正文汉字 **1657**（ch01 167 / ch02 62 / ch03 355 / ch04 182 / ch05 432 / ch06 401 / ch07 58），译注 **11** 条（全部 `\zhnote` 蓝色脚注、有依据标记）；编号公式 **(1.1)–(1.5)、(2.6)、(3.7)**；行间公式体 20（7 编号环境 + 13 无编号 `$$`），行内数学 65；参考文献 **10** 条照录。
- 术语 **98** 条；定义 **21** 条 d01–d21；疑点 **26** 条 y01–y26（**已解 18、存档 8、未解 0**；存档 y03/y05/y09/y10/y11/y14/y17/y20）；通读笔记四节齐；7 张译前契约均「已审」。
- S2：`tools_checkchunks.py` **7/7 PASS，失败 0**；`tools_matheq.py` **20/65 全部一致，失败 0**；xelatex 三遍每遍 exit0，`errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0`；`translate_kit gate` exit0、`check` exit0；Lead 目检全部原书 p1–p8 与成品 p1–p5；独立只读审校 review06：初稿严重0/一般0/建议5，Lead 采纳 R06-01–04 并重编译，终稿独立复核确认 R06-01–04 全部关闭、R06-05（脚注短尾行轻微观感）保留可接受，**最终严重 0、一般 0、建议 1（仅可选观感）**，结论**可签收**。
- S3：资料卡概念 **30** 条、命题 **25** 条 P01–P25；论证地图 **24** 节点 N01–N24 / **30** 边 E01–E30；结构图 TikZ 自绘 `资料卡/figs/结构图.tex` → `结构图.pdf`（1 页）→ `结构图.png`（200 dpi）；五件套 `00-速览.md / 01-概念.tsv / 02-命题.tsv / 03-条款索引.md / 04-术语文献勘误.md` 齐。数量与文件实测见 `work/check_report.md`。
- S4：`03_translations_meta/SY22-06/投稿信息.md`、`RELEASE_REGISTER.csv` 本行、根 `.gitignore` 本工程成品 PDF 例外、施工表本行、`MANIFEST.json`（仅本次 index 更新）与本次 commit/push 记录见 `HANDOFF.md`、`work/check_report.md`。全仓 `check_compliance` 存量 R5（SY02-145 未登记，非本工程）与 `make_stats --check`/`inventory --check` 的他人脏工作树存量漂移如实记录、不代改。

## 四、目录结构

```
SY22-06_从二维流代数到椭圆Calogero-Moser系统/
├── source/main.pdf                  底本（L4，gitignore）
├── arxiv_src/                       e-print gzip 与解压 tex（L4，gitignore）
├── .gitignore                       排除 source/、arxiv_src/、编译中间品、页图/原文/源块/抽取文本
├── 版权与署名.md
├── 成品/SY22-06_从二维流代数到椭圆Calogero-Moser系统.pdf
├── 源码/
│   ├── main.tex                      由 tools_build_main.py 生成：article+ctex(Fandol)+题名/作者/摘要/译者拟关键词+7块+refs
│   ├── refs.tex                      10 条 bibitem 由 tools_make_refs.py 从源 thebibliography 照录，仅加 \raggedright
│   └── chunks/ch01–ch07.tex          7 块译文，11 条 \zhnote；无 figures/
├── 工程文件/
│   ├── BRIEF.md  HANDOFF.md  STYLE_GUIDE.md
│   ├── reports/独立审校_review06.md   独立只读审校原件（附录终稿复核确认）
│   ├── reports/审校.md               Lead 自审、独立审校逐项处理、终稿复核
│   └── work/
│       ├── 通读笔记.md  glossary.tsv  definitions.tsv  疑点清单.tsv  chunks.json
│       ├── contracts/ch01–ch07.md      7 张译前契约（均「已审」）
│       ├── handoff/ch01–ch07.md        译手初交记录（过程留痕，非验收证据）
│       ├── src_chunks/ pages/ pages_png/ orig_pages/ fulltext_raw.txt  （L4 派生，gitignore）
│       ├── tools_split.py tools_make_refs.py tools_build_main.py tools_finalize.py tools_render.py
│       ├── tools_checkchunks.py tools_matheq.py build_doubts.py
│       └── check_report.md            全部门实测留痕
└── 资料卡/
    ├── 00-速览.md  01-概念.tsv  02-命题.tsv  02-论证地图.md  03-条款索引.md  04-术语文献勘误.md
    └── figs/结构图.tex → 结构图.pdf → 结构图.png
工程外：03_translations_meta/SY22-06/投稿信息.md
```

## 五、流程与关键决定

1. **先通读后落笔**：Lead 读任务书/playbook/样板最终形态，取源、核 8 页原图，先落盘通读笔记/glossary/definitions/疑点/chunks.json 与手写 7 张契约，`translate_kit gate` 通过后才派译手。
2. **分块**（详见 `chunks.json`）：ch01 §1 前段（1.1–1.2）p2；ch02 §1 后段（1.3–1.5）p2–p3；ch03 §2 前段（扩大相空间/约化/对角约束）p3–p4；ch04 §2 后段（非对角解 (2.6)/迹哈密顿量/Toda）p4–p5；ch05 §3 前段（Sutherland/Wilson、Sτ (3.7)、环路群/Verma 模）p5–p6；ch06 §3 后段（Sklyanin/Casimir/谱参数/结论）p6–p7；ch07 §4 致谢 p7。参考文献由 `refs.tex` 负责，不占块。
3. **译手并行**：7 个 subagent 译手 tr01–tr07，各只写自己的 `源码/chunks/chNN.tex` 与 `work/handoff/chNN.md`；不自作 git/xelatex、不改共享文件。Lead 逐块读源复核、润色中文、移动注码/前置来源标记（不改数学），并重跑机器门。
4. **数学保真与旧稿适配**：源旧宏 `\beq/\eeq` 仅在 `src_chunks` 规范为标准 `equation`；其余自定义宏 `\curve,\intc,\slNC,\SLnc,\sun,\elg,\eld,\ppz,\aaz,\ggz,\haha,\lll` 在中文导言重定义，公式与源逐字符对应。旧计数器不在节间归零：ch03 在 §2 标题后 `\setcounter{equation}{5}`、ch05 在 §3 标题后 `\setcounter{equation}{6}`，故编号为 (1.1)–(1.5),(2.6),(3.7)，`main.aux` 与成品均核。旧字体开关、`\mbox{tr}` 等保留。原文数学/记号张力照排+注，见疑点 y03/y04/y05/y09/y10/y11/y13/y14/y17/y20 等。
5. **编译/版式**：article+ctex(Fandol) 11pt A4 单栏、2.5cm、1.15 行距；节号 1–4 与底本一致，参考文献自动 [1]–[10]。第一次编译仅参考文献 [9] 有 1 条 Underfull hbox，经 `\raggedright`（仅显示层）修复后三遍全 0。成品 5 页为中文紧凑排版，不含原文外内容，唯卷首关键词明确标「译者拟关键词」、题录说明明示原题/arXiv/日期。
6. **S2/S3/S4**：Lead 目检 + 独立只读 review06 全稿；S3 cards06 起草，Lead 逐条校页码/数学/引文与结构图节点边；S4 只提交本篇与自己的仓级登记/清单变更。

## 六、已知偏差与遗留

见 `HANDOFF.md`「已知偏差、原文照排与遗留」与 `资料卡/04-术语文献勘误.md`。要点：1994 旧稿 8 页 → A4 中文 5 页（版式差异非增删）；原文数学/记号张力均照排不改（式 (1.3) 第三行疑漏逆号、Fubini-Shtudi 原拼写、O_nu 上标混用、tau2 未定义、−wp(z) 作用域、Toda i/j 混用、Nν 对称幂范围未说、Casimir 未展开、ν²→ν(ν−1) 未推导等）；§3 原文为 proposed/hypothetical/expected，译文不升格；参考文献照录未外核；独立审校仅余 1 条可选版式观感（R06-05）。无未解翻译阻塞。
