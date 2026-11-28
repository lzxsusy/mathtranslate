# c08 报告

- 单元：V2-C08-INTRO / S01 / S02 / S03 / S04 / S05 / S06 / S07 / S08 / S09 / A（共 11）
- 页数：358–411（54 页）
- 编译：0 error，PDF 46 页（两遍 `check_chapter2.py ch08 --units INTRO,01,02,03,04,05,06,07,08,09,A`，0 Missing character，0 Overfull）
- 目检：p1（章首）/ p7（§2.1）/ p15（§4.3–§5）/ p19（§5.4 图表）/ p26（§6.3）/ p30（§7.2）/ p34（§8.2）/ p38（§9.1–9.2）/ p43（附录 A 标题与 A.1）/ p46（末页）
- 术语新词：6 条（见 term-proposals-c08.md：broid 胚、bra 胸罩、Annul 保持英文、universal enveloping 泛包络代数、Ω^fake 保持记号、inertia Lie algebra 惯性李代数）
- errata：4 条（4.1.4、6.3.1、7.3.5、9.3.1；均已在正文加译者注脚注）
- nLab 卡：5 张（新建 atiyah-lie-algebroid；更新 lie-algebroid、square-zero-extension、formal-moduli-problems-and-dg-lie-algebras、monad）
- 缺口：1 条（G-036 inertia groupoid：nLab 只有 inertia orbifold）
- partial / 未完成：无

## 说明

- 11 个文件均在 `src/vol2/ch08/`，首行 `% source: vol2 p.X-Y`；节、小节、段号、定理类可选参数照原文编号。
- 交换图逐页用 `read_image` 对照 png 核对；箭头方向、标签位置按原文修正（§5.4 三图、§6.2.5 三层图、§9.3 3×3 图、附录 A 两图）。
- 长公式按版面拆行（§6.2、§7.3.8、§8.4、§9.3、附录 A），重编译后 0 Overfull。
- 原文 4 处实质问题按 errata 处理，不静默改动数学内容；9.3.1 的 Υ^R_X(T(X)) 与 T^naive(X) 统一为后者并加注说明。
