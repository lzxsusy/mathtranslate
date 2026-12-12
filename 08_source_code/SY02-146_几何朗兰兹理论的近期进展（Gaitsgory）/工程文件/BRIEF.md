# BRIEF · SY02-146《几何朗兰兹理论的近期进展》

> 底本：Dennis Gaitsgory, *Recent progress in geometric Langlands theory*, arXiv:1606.09462v2（2016-09-10，22 页；Séminaire Bourbaki，2016-02-16 报告文本的英文版）。
> 编号说明：`SY02-134`–`145` 已由姊妹仓与本仓既有工程占用；本工程取 **SY02-146**，避开撞号。
> 施工依据：`04_playbook/01_数学文献翻译纪律.md` v2.1、`04_playbook/48_流水线三段式_施工装配验收_v1.md`、`04_playbook/23_资料卡制作规范_v1.md`。

## 一、原文表

| 项 | 内容 |
|---|---|
| 原题 | Recent progress in geometric Langlands theory |
| 中文题名 | 几何朗兰兹理论的近期进展 |
| 作者 | Dennis Gaitsgory（哈佛大学） |
| 底本 | arXiv:1606.09462v2，2016-09-10，22 页；amsart，页眉含印刷页码 |
| 源文件 | arXiv e-print 单文件 `main.tex`（2,024 行，2026-12-13 取得） |
| 体裁 | Séminaire Bourbaki 报告（2016-02-16）的英文文本；综述性讲义 |
| 主题分类 | math.AG（几何朗兰兹、导出代数几何） |
| 结构 | §1 引言（历史、四个元问题、术语记号）；§2 Hecke 作用（经典与几何 Satake、谱分解、消没猜想）；§3 整体非分歧几何朗兰兹（最佳希望的失效与修正、IndCoh、证明现状）；§4 局部几何朗兰兹（2-范畴、范畴的层、1-仿射、LocSys(Ď)） |

## 二、施工方式

1. 底本是**原生 LaTeX 单文件**：按 `\section` 边界切 4 块（c01 §1；c02 §2；c03 §3；c04 §4 + 文献）。
2. **只译散文**；数学环境、`\label/\ref/\eqref/\cite`、公式编号、`$$…$$` 一律原样保留。环境名（`thm`/`defn`/`rem`…）不动，定理环境标题由 `\newtheorem` 统一汉化。
3. 术语以 `工程文件/work/glossary.tsv` 为唯一裁决；新术语先登记并报 Lead。
4. 译注用 `\zhnote{...}`，必须带 `[来源：…]` 或 `[译者按（上下文推断，无外部依据）…]`；本工程正文未新增解释性长注，术语问题集中登记在 `资料卡/04-术语文献勘误.md`。
5. 页锚 `\srcpage{N}` 用底本 **PDF 页序**（1–22，无前置页偏移），置于该页正文起始段之前，页边显示 `p.N`。
6. 三遍 xelatex（`tools/build.sh`），要求 0 error / 0 Overfull / 0 Missing character / 0 未定义引用。

## 三、分块表

| 块 | 源文行 | 节次 | 底本页 | 内容 |
|---|---|---|---:|---|
| c01 | 570–838 | §1.1–1.4 | 1–5 | 历史（Deligne、Drinfeld、Laumon、Beilinson–Drinfeld）；四个元问题；术语与记号 |
| c02 | 839–1203 | §2.1–2.4 | 5–10 | 球 Hecke 代数与 Satake 同构；几何 Satake 与 Hecke 函子；谱分解；FGV 消没猜想 |
| c03 | 1204–1573 | §3.1–3.4 | 11–16 | 最佳希望为何失效；IndCoh 修正；整体幂零锥；证明路线与现状 |
| c04 | 1574–2019 | §4.1–4.4 + 文献 | 17–22 | 局部 2-范畴；范畴的层与 1-仿射；LocSys(Ď)；Raskin 定理；参考文献 |

## 四、完稿对账

- 底本 22 页；成品 19 页（中文更紧凑，页数不追平）。
- 源/译 4 块环境数逐块相等（0/0、6/6、13/13、8/8）。
- 编译日志 0 error / 0 Overfull / 0 Missing character / 0 未定义引用。
- 页锚 22 个（1–22 全覆盖）；`$$` 显示公式 72 个（源 72，c04 的纯文字「层级」一行为排版合并）。
- 参考文献 24 条照排，文献标题不译。

## 五、已知坑（本工程实测）

1. `\bGamma` 原定义为 `\mathbf{\Gamma}`，Latin Modern 粗体数学缺大写 Γ，会报 `Missing character ^^@`；本工程改为 `\boldsymbol{\Gamma}`。
2. `\mathcal{Av}` 中字母 `v` 不在 Euler Script 字体中，会报 `Missing character: no v in eusm10`；改用 `\mathrm{Av}`。
3. 数学模式里直接写中文（如「集合的元素 → 范畴的对象」）会落到 Latin Modern，报缺字；改为正文行内表述。
4. amsart 的 `\author{…\\[4pt] 单位}` 会把 `[4pt]` 与单位带进页眉；作者行只留姓名。
5. ctex 下定理体若沿用 plain 样式会触发 SimSun 伪斜体；在 `\newtheorem` 前设 `\theoremstyle{definition}`，定理体保持正体。

## 六、状态

- [x] 通读（`work/通读笔记.md`、`work/读书笔记.md`）
- [x] 术语冻结（`work/glossary.tsv`，112 条）、定义登记（`work/definitions.tsv`，12 条）
- [x] 疑点清单（`work/疑点清单.tsv`，未解 0）
- [x] 4 块译文（S1）
- [x] 装配（S2）：19 页，0/0/0/0
- [x] 验收（S3）：术语 grep、编号奇偶、抽样对照
- [x] 资料卡五件套 + 结构化卡集（`datasets/sy02146/`）
- [x] 登记（`RELEASE_REGISTER.csv`、`03_translations_meta/SY02-146/`）
