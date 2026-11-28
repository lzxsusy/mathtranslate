# 第二卷施工计划（DAG II 中译）

- 日期：2026-11-27 21:45 — 2026-11-28 06:00（06:00 硬停）
- 范围：9 章 / 69 个单元 / 467 页（PDF 页；按 PROGRESS.md 单元页范围计）
- 目标：`src/vol2` 全部单元逐段对应；`main-vol2.tex` 编译出 `build/vol2.pdf`；PROGRESS 第二卷全绿；errata、gaps、nLab 卡登记完成。

## 0. 总原则

1. 数学内容以 `original/vol2.pdf` 正文为准；文字层公式/交换图乱码一律渲图核对，不许猜。
2. 逐段对应、不省略、不留空定理、不用「略」占位；原文错误照译 + 译者注，不静默修正。
3. 术语按 `TERMINOLOGY.md` 冻结表；表外词按「本表 > 香蕉空间 > nLab > 保持英文」，新词只进 §9 待议区（lead 统一改）并登记。
4. 每个 subagent 只写自己章目录 `src/vol2/chMM/` 与自己代号的 reports 文件；不改 main-vol2.tex / preamble.tex / TERMINOLOGY.md / PROGRESS.md。
5. 每章/每组译完必须 `python tools/check_chapter2.py ...` 0 error；再抽 2–3 页渲图目检。
6. 06:00 硬停：做不完的单元标 partial 并写明缺哪几页，不许虚报。

## 1. 章节、页范围与任务分配

| 代号 | 章 | 标题 | PDF 页 | 单元 | 输出目录 |
|---|---|---|---|---|---|
| vol2-ch01 | 1 | 形变理论 | 44–107 | INTRO,01–10（11） | src/vol2/ch01/ |
| vol2-ch02 | 2 | ind-概形与 inf-概形 | 108–147 | INTRO,01–04（5） | src/vol2/ch02/ |
| vol2-ch03 | 3 | ind-inf-概形上的 IndCoh | 148–187 | INTRO,01–06（7） | src/vol2/ch03/ |
| vol2-ch04 | 4 | 应用：晶体 | 188–219 | INTRO,01–04（5） | src/vol2/ch04/ |
| vol2-ch05 | 5 | 形式模 | 232–251 | INTRO,01,02（3） | src/vol2/ch05/ |
| vol2-ch06 | 6 | 李代数与余交换余代数 | 252–315 | INTRO,01–07,A,B,C（11） | src/vol2/ch06/ |
| vol2-ch07 | 7 | 形式群与李代数 | 316–357 | INTRO,01–06（7） | src/vol2/ch07/ |
| vol2-ch08 | 8 | 李代数胚 | 358–411 | INTRO,01–09,A（11） | src/vol2/ch08/ |
| vol2-ch09 | 9 | 无穷小微分几何 | 412–465 | INTRO,01–07,A（9） | src/vol2/ch09/ |
| vol2-front | 卷首卷末 | 前言 / 第二卷导言 / 两篇 Part 导言 / 参考文献说明 | 8–43, 222–231, 460–467 | 6 | src/vol2/（lead 自译） |

### 单元页范围与文件名

ch01（形变理论，44–107）：
- INTRO 44–50 → `sec-01-intro.tex`
- S01 Push-outs of schemes 51–55 → `sec-01-01.tex`
- S02 (pro)-cotangent and tangent spaces 56–62 → `sec-01-02.tex`
- S03 Properties 63–67 → `sec-01-03.tex`
- S04 (pro)-cotangent complex 68–74 → `sec-01-04.tex`
- S05 Square-zero extensions 75–82 → `sec-01-05.tex`
- S06 Infinitesimal cohesiveness 83–85 → `sec-01-06.tex`
- S07 Deformation theory 86–91 → `sec-01-07.tex`
- S08 Consequences 92–95 → `sec-01-08.tex`
- S09 Criterion of laftness 96–101 → `sec-01-09.tex`
- S10 Square-zero extensions of prestacks 102–107 → `sec-01-10.tex`

ch02（ind-概形与 inf-概形，108–147）：
- INTRO 108–111；S01 Ind-schemes 112–121；S02 Proofs 122–133；S03 (Ind)-inf-schemes 134–136；S04 Nil-closed embeddings 137–147

ch03（ind-inf-概形上的 IndCoh，148–187）：
- INTRO 148–152；S01 ind-schemes 153–158；S02 Proper base change 159–163；S03 IndCoh on (ind)-inf-schemes 164–168；S04 Direct image 169–176；S05 Correspondences 177–183；S06 Self-duality 184–187

ch04（应用：晶体，188–219）：
- INTRO 188–192；S01 Crystals on prestacks and inf-schemes 193–198；S02 A functor out of correspondences 199–202；S03 Inducing crystals 203–206；S04 Comparison with classical D-modules 207–219

ch05（形式模，232–251）：
- INTRO 232–234；S01 Formal moduli problems 235–241；S02 Groupoids 242–251

ch06（李代数与余交换余代数，252–315）：
- INTRO 252–254；S01 Algebras over operads 255–267；S02 Koszul duality 268–277；S03 Associative algebras 278–282；S04 Lie algebras and co-commutative co-algebras 283–288；S05 The universal enveloping 289–293；S06 The envelope via loops 294–296；S07 Modules 297–305；A Proof of Theorem 2.9.4 306–309；B Proof of PBW 310–311；C Commutative co-algebras and bialgebras 312–315

ch07（形式群与李代数，316–357）：
- INTRO 316–320；S01 Formal moduli problems and co-algebras 321–329；S02 Inf-affineness 330–333；S03 From formal groups to Lie algebras 334–344；S04 Proof of Theorem 3.1.4 345–348；S05 Modules 349–352；S06 Actions on prestacks 353–357

ch08（李代数胚，358–411）：
- INTRO 358–361；S01 The inertia group 362–364；S02 The definition 365–368；S03 Examples 369–372；S04 Modules and the universal enveloping 373–375；S05 Square-zero extensions 376–384；S06 IndCoh of a square-zero extension 385–390；S07 Global sections 391–394；S08 Modules over a monad 395–400；S09 Relation to the classical 401–406；A IndCoh on push-outs 407–411

ch09（无穷小微分几何，412–465）：
- INTRO 412–417；S01 Filtrations and the monoid A1 418–423；S02 Deformation to the normal bundle 424–430；S03 The canonical filtration 431–434；S04 The case of groups 435–437；S05 Infinitesimal neighborhoods 438–444；S06 The filtration on U 445–448；S07 The regular embedding 449–455；A Weil restriction 456–465

## 2. Phase 2 并行安排

第一波（6 个）：ch01、ch02、ch04、ch06、ch08、ch09。
第二波（3 个）：ch03、ch05、ch07 —— 第一波任一完成即补位。

## 3. Phase 3–5

1. `main-vol2.tex` 已 include 全部章；xelatex 两遍 → `build/vol2.pdf`。
2. `tools/term_check.py`（无参数，扫全部 .tex）；`tools/check_all.py` 复查。
3. 编号/交叉引用/缺字/目录/参考文献/索引体检；`tools/merge_progress.py`、`tools/merge_errata.py` 合卷。
4. `PROGRESS.md` 第二卷 69 行全绿；`reports/vol2-final-report.md`。
