# BRIEF —— SY02-62《从六维看几何 Langlands》

- 原编号：SY02-52（计划表 seq 2）。因 `08_source_code/SY02-52_Whittaker范畴的局部与整体（Gaitsgory）` 与 `SY02-53_正特征下的几何Langlands（Chen–Zhu）` 已被并行未提交工程占用，本工程改用 **SY02-62**，其余元数据不变。
- 作者：Edward Witten
- 底本：`C:\Users\admin\Desktop\数译发布\langlands_src\witten-geometric-langlands-six-dimensions-0905.2720.pdf`
- 出处：arXiv:0905.2720v1 [hep-th], 17 May 2009
- 原文页数：30 页（p001–p030）
- 计划天数：1 天（2026-11-29）
- 体裁：会议讲稿 / 综述，面向数学读者
- 主题：几何 Langlands 对应的六维起源；四维 $\mathcal N=4$ 超杨–Mills 的 S-对偶作为六维 $(0,2)$ 理论紧化在 $T^2$ 上的残余对称性；曲面 $C$ 上紧化给出共形块与 BPS 态的两种计算。
- 分块：6 块，每块 5 页（ch01 p001–p005 … ch06 p026–p030）
- 公式：39 条，按节编号；脚注 9 条；Remark 8 条
- 术语：见 `工程文件/work/glossary.tsv`；定义接口见 `工程文件/work/definitions.tsv`
- 译前契约：`工程文件/work/contracts/ch01..ch06.md`，均已审
- 质量门：`translate_kit.py gate` + `check`；xelatex 三遍，0 error / 0 Overfull / 0 Missing character
- 成品：`工程文件/成品/SY02-62_从六维看几何Langlands（Witten）_中译注本.pdf`
- 资料卡：`datasets/witten09/` 30 张（`card_spec_check --set witten09 --strict` hard=0）；工程内 `资料卡/` 五件套
- 投稿信息：`03_translations_meta/SY02-62/投稿信息.md`
- 状态：**已完成**（2026-11-29，v1.0）

## 七步进度

1. 交接：已读计划表、playbook 30、17、02；编号冲突已处置（改 SY02-62）。
2. 底本：已复制 `work/source.pdf`；文本层完整（约 10 万字符）。
3. 通读：`work/通读笔记.md` 已成稿（主旨/论证/体裁/阅读顺序）。
4. 术语：`work/glossary.tsv`（86 条）、`work/definitions.tsv`（12 条）已冻结；疑点清单未解=0。
5. 分块译：已完成，`源码/chunks/ch01.tex`–`ch06.tex`。
6. 质检：xelatex 三遍 0 error / 0 Overfull / 0 Missing character；`gate` 与 `check` 均通过。
7. 回填：成品 PDF（29 页）、投稿信息、RELEASE_REGISTER、两 TSV、站点、推送均已完成。

## 与原文的边界

- 不补写、不改写、不合并、不调顺序；讲稿语气保留。
- 物理启发式论证不升格为定理；数学陈述不弱化。
- 原文省略的常数因子不补；原文未交代的定义用译注说明，不替作者补定义。
