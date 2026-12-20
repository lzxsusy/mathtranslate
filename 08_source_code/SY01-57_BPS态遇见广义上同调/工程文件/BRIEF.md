# BRIEF — SY01-57 BPS 态遇见广义上同调

## 任务

将 Dmitry Galakhov 的论文 *BPS States Meet Generalized Cohomology*（arXiv:2303.05538v3（2023-03-09，31 PDF 页，2 幅编号图））完整译成简体中文，保留原稿的数学结构、编号、参考文献与图形，交付可独立重编的 XeLaTeX 源码、中文成品 PDF，并按仓库规范制作项目级资料卡五件套与机器可读 JSON 卡集。

## 底本与范围

- 作者/单位：Dmitry Galakhov；俄罗斯科学院信息传输问题研究所（IITP）、库尔恰托夫研究所（NRC Kurchatov Institute）。
- 底本：arXiv:2303.05538v3（2023-03-09，31 PDF 页，2 幅编号图）；原稿页数 31。
- 结构：题名/摘要 + 目录 + §1–§4 + 致谢 + 附录 A + 113 条参考文献。
- 全文翻译：题名、摘要、目录标题、正文、节/小节标题、图题/表题/表头、脚注、致谢、附录自然语言；参考文献条目不译，数学公式、标签、引用键、环境不改。
- 仅对数学模式内 `\mbox/\text/\textrm` 的普通词语标签作中文化，算子名和符号保留。
- 中文用 XeLaTeX + ctex（fontset=fandol, scheme=plain）；保留作者原文档结构与字号，必要处仅作排版适配（见 STYLE_GUIDE）。

## 交付

- [x] 正文按自然段边界切成 8 个逐行对齐分块，AI 译手分稿全译。
- [x] 每块运行自动校验：行数、环境、标签/引用、控制词计数、数学骨架、注释原样、可见中文覆盖；全部 PASS。
- [x] 合稿并 XeLaTeX 四遍编译；结构、交叉引用与成品页检查。
- [x] 项目级资料卡五件套与 `datasets/sy0157/` 的 12 张 `draft` JSON 卡；`card_spec_check.py --strict` hard=0, warn=0。
- [x] 元数据、版权说明、Release Register 行。

## 质量边界

- 本卷是 AI 辅助初译 + 自动结构校验 + 组长统稿，不是人工领域专家署名审校稿。
- 译文与资料卡均为 `draft`/演绎作品，研究引用请回查英文原文。
- 编译/排版警告以 `工程文件/work/reports/QA_REPORT.md` 与构建统计为准，不隐瞒也不夸大。
