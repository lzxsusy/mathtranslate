# SY02-05《电磁对偶与 Langlands 纲领之间》中译本 · 回炉讨论版

**Between Electric-Magnetic Duality and the Langlands Program**  
David Ben-Zvi（UT Austin，2021 年春）　笔记：Jackson Van Dyke

> 2026-12-25 回炉重校。原旧版校订记录保存在 [`../旧版校对记录/`](../旧版校对记录/)，仅作历史对照；本目录及其成品、源码、资料卡、批注、回炉记录是当前终稿。

## 一、文献事实与底本

这不是 Witten 的论文，而是 David Ben-Zvi 的 17 章课程讲义，由 Jackson Van Dyke 现场记录；Kapustin–Witten 的 *Electric-Magnetic Duality and the Geometric Langlands Program*（参考文献 `[KW07]`）是主要灵感之一。

- 底本：作者网页公开的 2021 版 PDF，共 **304 个物理页**（未出版课程讲义；原 PDF 权利归作者，**底本 PDF 不入本仓**）。
- 公开位置：<https://web.ma.utexas.edu/users/vandyke/notes/langlands_sp21/langlands.pdf>；作者仓库 <https://github.com/jacksontvd/langlands_sp21>（正文相同，仅致谢页有异）。
- **页码口径**：本书引用原文一律用 **PDF 物理页序号**（从 1 起）；印刷页一般比它小 1。17 章起页：9, 21, 29, 45, 61, 75, 89, 95, 115, 133, 179, 207, 222, 242, 251, 265, 280。

## 二、2026-12-25 回炉做了什么

| 项目 | 终稿结果 |
|---|---|
| 编译成品 | **322 页**，2,910,566 bytes，SHA-256 `CB8362479FBBB0CD5B9DD7B368D8326EFEF11D6B091DB73CE42372C3ABD1AEB7`；旧版 314 页。 |
| 交换图 | 旧版 149 个 `array` 中 141 个用于图式的对象被替换；最终 **132 个 `tikzcd` + 62 个 `tikzpicture` = 194 个可编辑 TikZ 环境**。 |
| 旧图误排 | 不只换载体：修复悬空箭头、虚构节点、方向/线型错误、漏标签与不忠实原图的假方块；例 `(5.94)`、`(10.12)`、`(11.15)(11.17)`、`(12.9)(12.26)`、`(15.22)(15.57)`、`(16.87)(16.88)`、`(17.72)`。 |
| 保留位图 | 仅 **27 处**仍在用的位图引用（24 显式 `includegraphics` + 2 `diageq` + 1 `diagram`），全部是几何示意/手写墨迹/普通表等**非交换图**，台账逐项登记。 |
| 数学审读 | 三名高智能审读员逐页核对 17 章。旧译、失准旧概括、错误旧注直接改；原文高置信笔误在正文校正并紧邻注明“原文作 X → 校正 Y＋理由”；未决不硬猜。 |
| 可见批注 | **41 条**蓝色 `reforgenote`（R1 12、R2 14、R3 15，其中含必要校记），PDF 内直接可见；另抽出独立 Markdown 汇编。 |
| 附录旧注 | 原 256 条源内旧 `% Tutor Note` 保留作底稿，错误者改/撤；共享 `appendix_notes.tex` 对 **28 处**确定错误旧注原位替换/重写并加【回炉更正】，未决不升格。 |
| 资料卡 | **57 张**独立卡（易错点16、论证桥14、概念13、结果10、猜想4）＋五件套＋**24 道讨论题**＋可重建索引。 |
| 验证 | 干净副本 `latexmk -C` 后 xelatex/latexmk **exit 0**；Undefined control 0、Missing character 0、未解析引用 0；Overfull 2 均为旧附录原有段落，未新增。独立验收 **PASS，必须回修项 0**。 |

## 三、交付入口

- **成品 PDF**：[`成品/SY02-05_电磁对偶与Langlands纲领之间_回炉讨论版_20261225.pdf`](../成品/SY02-05_电磁对偶与Langlands纲领之间_回炉讨论版_20261225.pdf)
- **讨论备料**：[`资料卡/README.md`](../资料卡/README.md)、[`资料卡/00-速览.md`](../资料卡/00-速览.md)、[`资料卡/讨论题清单.md`](../资料卡/讨论题清单.md)、[`资料卡/index.json`](../资料卡/index.json)
- **批注独立本**：[`批注/回炉批注汇编.md`](../批注/回炉批注汇编.md)、[`批注/回炉批注索引.csv`](../批注/回炉批注索引.csv)、[`批注/回炉批注源.json`](../批注/回炉批注源.json)（与源码 41 条同步）
- **交换图台账**：[`回炉记录/diagrams_D1.md`](../回炉记录/diagrams_D1.md) … D5；逐对象列原 PDF 页、旧形式、新形式、核对要点、私有编译与保留项。
- **审读数学证据**：[`review_R1.md`](../回炉记录/review_R1.md)、[`review_R2.md`](../回炉记录/review_R2.md)、[`review_R3_stage2.md`](../回炉记录/review_R3_stage2.md)；一阶段草案 [`review_R3.md`](../回炉记录/review_R3.md) 保留并标明以 stage2 为准；旧注附录更正稿 [`appendix_R1.md`](../回炉记录/appendix_R1.md)、[`appendix_R2.md`](../回炉记录/appendix_R2.md)、[`appendix_R3.md`](../回炉记录/appendix_R3.md)。
- **验收**：[主控验收报告](../回炉记录/验收报告_主控.md)、[独立验收报告 V](../回炉记录/验收报告_V.md)、[最终静态审计 JSON](../回炉记录/final_static_audit.json)、[回炉作业规程](../回炉记录/回炉作业规程.md)。
- **关键预览**：[旧版 p.134 位图与误方块](../回炉记录/before_preview/baseline-134.png) → [回炉版 PDF p.138 矢量配边图、正确三角恒等图与可见批注](../回炉记录/after_preview/final-p138-138.png)。更多 before/after 在 `回炉记录` 对应目录。

## 四、源码与编译

- 入口：[`源码/main.tex`](../源码/main.tex)、[`源码/preamble.tex`](../源码/preamble.tex)、`源码/chapters/ch01.tex`…`ch17.tex`、`appendix_notes.tex`、`appendix_glossary.tex`、`bibliography.tex`。
- 依赖：XeLaTeX、`ctexbook`、`tikz`、`tikz-cd`、`tcolorbox`（`enhanced jigsaw` 皮肤）、`amsmath`、`hyperref` 等。
- 编译：在 `源码/` 下 `latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex`；或连续两遍 `xelatex main.tex`。
- `figures/` 与 `figures/inline/` 保留旧版图资产供对照，其中未被新源码引用者只是档案，不是缺失依赖。交换图均为 TeX 矢量源码，不再以旧 PNG 充当交换图。

## 五、编辑体例

1. 原书为 live notes，区分“原文如此/疑误/已校/未决”；不把物理启发写成已证定理。
2. 旧译自身错误直接改；原文高置信笔误正文校正时必须紧邻可见校记并保留“原文作 X”的可追溯信息；证据不足者保留原式、只写审慎校记。
3. 交换图以作者原 PDF 墨迹为准，不能用旧 `array` 的错误排法反过来覆盖原文。
4. 原缺 Figure 10.4 不伪造；手写 Figure 10.6 保留位图并登记。少数纯拓扑示意为清晰矢量近似，并非逐像素复刻，D3 台账 §7 已列。
5. 资料卡页码为原 PDF 物理页；终稿状态见 [`资料卡/04-术语文献勘误.md`](../资料卡/04-术语文献勘误.md) 与验收报告 WARN/未决表。

## 六、投稿状态（2026-12-25）

回炉讨论版 v2 已在数译既有条目 [`translation 305`](https://mathtranslations.org/translations/305/) 下以「提交新版本」投稿，站内 **`version id 1303`，提交时间 2026-12-25 01:38（Asia/Shanghai），状态待审核**。简介已更新为 v2；审核期间公开默认仍是旧 v1（314 页），通过后 v2 自动成为默认。提交标题为“电磁对偶与 Langlands 纲领之间（回炉讨论版）”，主文件 2,910,566 bytes（SHA-256 `CB836247…AEB7`），公开附件 `SY02-05_回炉讨论版_源码与资料.zip` 10,862,541 bytes（SHA-256 `908F5BC2…2E77`）。证据与边界见 [`投稿回执.md`](../投稿回执.md)；投的是回炉版，底本权利仍归原作者。

## 七、贡献与许可

中译、回炉重校、可见批注、资料卡与工程文档由 **数译 · DeepSeek 生成（deepseek-flash，2026）** 起草；维护与发布：chaoduicheng（不主张生成内容著作权）。底本及作者原图权利归原作者；译文为底本演绎作品，不代原作者授权、不另设限制，权利人通知即撤。自产元数据、审读文档与脚本为 CC BY 4.0。详见 [`版权与署名.md`](../版权与署名.md)。

*回炉团队：10 个协作 Agent（机械重绘 D1–D5，精读审校 R1–R3，资料卡 C，独立验收 V）＋主控 lead。*
