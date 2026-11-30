# BRIEF —— SY02-63《亏格零解析几何 Langlands 的顶点代数构造》

- 作者：Davide Gaiotto（Perimeter Institute）
- 底本：`datasets/witten09` 之外的物理侧补充压缩包第 07 篇；PDF 解压在 `C:\Users\admin\Desktop\数译发布\langlands_src\物理侧补充_2026-11\07_Gaiotto_2110.02255.pdf`（原 PDF 不入仓）
- 出处：arXiv:2110.02255v2 [hep-th]，25 Oct 2024（JHEP 投稿版）
- 原文页数：33 页（p001–p033；印刷页 1–32，对应 PDF 2–33）
- 计划天数：1 天（2026-11-30）
- 体裁：研究论文，二维手征代数技术构造解析几何 Langlands 的乘法核
- 主题：$K_3(x,x',x'')=1/\sqrt{\det A}$ 作为三组 $\mathfrak{sl}_2$ Gaudin 哈密顿量的联合本征核；辛玻色子关联函数、tri-fundamental 表示、Ramond 模与 oper 方程、$\mathrm{SO}(2N+1)\subset\mathrm{SO}(2N+2)$ 对偶核、非手征 BRST 约化。
- 分块：6 块。ch01 p001–p006、ch02 p007–p012、ch03 p013–p018、ch04 p019–p024、ch05 p025–p030、ch06 p031–p033（按内容微调：ch03 止于 §2.8，ch04 起 §3，ch05 覆盖 §3.3–§4，ch06 覆盖 §5 与参考文献）
- 公式：96 条，按节编号；脚注 5 条；无图
- 术语：见 `工程文件/work/glossary.tsv`（66 条）；定义接口见 `工程文件/work/definitions.tsv`（9 条）
- 译前契约：`工程文件/work/contracts/ch01..ch06.md`，均已审
- 质量门：`translate_kit.py gate` + `check`；xelatex 三遍，0 error / 0 Overfull / 0 Missing character
- 成品：`工程文件/成品/SY02-63_亏格零解析几何Langlands的顶点代数构造（Gaiotto）_中译注本.pdf`（27 页）
- 资料卡：`datasets/gaiotto21/` 30 张（A/B/C 三批），lint `cards=30 hard=0 warn=0`；`资料卡/` 五件套已完成
- 投稿信息：`03_translations_meta/SY02-63/投稿信息.md`
- 状态：**全部完成**（2026-11-30，v1.0；含资料卡 30 张与五件套）

## 七步进度

1. 交接：已读计划表、playbook 30、17、02；在物理侧补充 23 篇中筛出 9 篇已译，选定未译第 07 篇（理由：33 页/一天、直承 SY02-23 解析路线、构造性而非综述）。
2. 底本：已复制 `work/source.pdf`；`prep` 六块；`work/fulltext.txt` 73,221 B。
3. 通读：`work/通读笔记.md` 已成稿（主旨/论证/体裁/阅读顺序/风险点）。
4. 术语：`work/glossary.tsv`（66 条）、`work/definitions.tsv`（9 条）已冻结；疑点清单 10 条全部已决。
5. 分块译：已完成，`源码/chunks/ch01.tex`–`ch06.tex`。
6. 质检：xelatex 三遍 0 error / 0 Overfull / 0 Missing character；`gate` 与 `check` 均通过。
7. 回填：成品 PDF（27 页）、投稿信息、RELEASE_REGISTER、两 TSV、站点与推送已完成；资料卡 30 张与 `资料卡/` 五件套已完成。

## 与原文的边界

- 不补写、不改写、不合并、不调顺序；论文语气保留。
- 物理启发式论证不升格为定理；数学陈述不弱化。
- 原文省略的常数因子不补；原文未交代的定义用译注说明，不替作者补定义。
