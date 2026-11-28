# 第一卷施工计划（DAG I 中译）

- 工期：2026-11-26 18:00 — 2026-11-27 06:00（06:00 硬停）
- 范围：12 章 / 77 个单元 / 488 页（按 PROGRESS.md 单元页范围计）
- 目标：src/vol1 全部单元逐段对应；`main.tex` 编译出 build/vol1.pdf；PROGRESS 全绿；卡片与缺口登记完成。

## 0. 总原则

1. 数学内容以 `original/vol1.pdf` 正文为准；文字层公式/交换图乱码一律渲图核对，不许猜。
2. 逐段对应、不省略、不留空定理、不用「略」占位；原文错误照译 + 译者注，不静默修正。
3. 术语按 `TERMINOLOGY.md` 冻结表；表外词按「本表 > 香蕉空间 > nLab > 保持英文」，新词只进 §9 待议区（由 lead 统一改）并登记。
4. 每个 subagent 只写自己章目录 `src/vol1/chMM/` 与自己代号的 reports 文件；不改 main.tex / preamble.tex / TERMINOLOGY.md / PROGRESS.md。
5. 每章/每组译完必须 `python tools/check_chapter.py ...` 0 error；再抽 2–3 页渲图目检。

## 1. 章节与任务分配

| 代号 | 章 | 标题 | PDF 页 | 单元数 | 输出目录 |
|---|---|---|---|---|---|
| ch01a | 1 | 一些高等代数 | 44–81 | 4 | src/vol1/ch01/ |
| ch01b | 1 | 一些高等代数 | 82–106 | 4 | src/vol1/ch01/ |
| ch01c | 1 | 一些高等代数 | 107–131 | 3 | src/vol1/ch01/ |
| ch02 | 2 | 导出代数几何基础 | 132–177 | 5 | src/vol1/ch02/ |
| ch03 | 3 | 预栈上的拟凝聚层 | 178–203 | 4 | src/vol1/ch03/ |
| ch04 | 4 | 概形上的 Ind-凝聚层 | 214–247 | 8 | src/vol1/ch04/ |
| ch05 | 5 | Ind-凝聚层作为对应范畴上的函子 | 248–279 | 6 | src/vol1/ch05/ |
| ch06 | 6 | QCoh 与 IndCoh 的相互作用 | 280–307 | 5 | src/vol1/ch06/ |
| ch07a | 7 | 对应 (∞,2)-范畴 | 324–356 | 3 | src/vol1/ch07/ |
| ch07b | 7 | 对应 (∞,2)-范畴 | 357–387 | 3 | src/vol1/ch07/ |
| ch08 | 8 | 对应范畴的延拓定理 | 388–423 | 7 | src/vol1/ch08/ |
| ch09 | 9 | 对应范畴上的（对称）幺半结构 | 424–455 | 5 | src/vol1/ch09/ |
| ch10 | 10 | 2-范畴基础 | 464–499 | 7 | src/vol1/ch10/ |
| ch11 | 11 | (∞,2)-范畴的直化与 Yoneda | 500–531 | 8 | src/vol1/ch11/ |
| ch12 | 12 | (∞,2)-范畴中的伴随 | 532–565 | 5 | src/vol1/ch12/ |
| front-a | 卷首 | 前言/致谢/引言/第一篇导言 | 8–43 | 4 块 | src/vol1/ |
| front-b | 卷首 | 第二/三篇导言、附录导言 | 206–463 | 3 块 | src/vol1/ |

## 2. 逐单元明细

| 单元 | PDF 页 | 输出文件 |
|---|---|---|
| V1-C01-INTRO | 44–52 | src/vol1/ch01/sec-01-intro.tex |
| V1-C01-S01 | 53–62 | src/vol1/ch01/sec-01-01.tex |
| V1-C01-S02 | 63–70 | src/vol1/ch01/sec-01-02.tex |
| V1-C01-S03 | 71–81 | src/vol1/ch01/sec-01-03.tex |
| V1-C01-S04 | 82–86 | src/vol1/ch01/sec-01-04.tex |
| V1-C01-S05 | 87–92 | src/vol1/ch01/sec-01-05.tex |
| V1-C01-S06 | 93–100 | src/vol1/ch01/sec-01-06.tex |
| V1-C01-S07 | 101–106 | src/vol1/ch01/sec-01-07.tex |
| V1-C01-S08 | 107–115 | src/vol1/ch01/sec-01-08.tex |
| V1-C01-S09 | 116–122 | src/vol1/ch01/sec-01-09.tex |
| V1-C01-S10 | 123–131 | src/vol1/ch01/sec-01-10.tex |
| V1-C02-INTRO | 132–135 | src/vol1/ch02/sec-02-intro.tex |
| V1-C02-S01 | 136–146 | src/vol1/ch02/sec-02-01.tex |
| V1-C02-S02 | 147–157 | src/vol1/ch02/sec-02-02.tex |
| V1-C02-S03 | 158–165 | src/vol1/ch02/sec-02-03.tex |
| V1-C02-S04 | 166–177 | src/vol1/ch02/sec-02-04.tex |
| V1-C03-INTRO | 178–179 | src/vol1/ch03/sec-03-intro.tex |
| V1-C03-S01 | 180–187 | src/vol1/ch03/sec-03-01.tex |
| V1-C03-S02 | 188–193 | src/vol1/ch03/sec-03-02.tex |
| V1-C03-S03 | 194–203 | src/vol1/ch03/sec-03-03.tex |
| V1-C04-INTRO | 214–216 | src/vol1/ch04/sec-04-intro.tex |
| V1-C04-S01 | 217–219 | src/vol1/ch04/sec-04-01.tex |
| V1-C04-S02 | 220–223 | src/vol1/ch04/sec-04-02.tex |
| V1-C04-S03 | 224–229 | src/vol1/ch04/sec-04-03.tex |
| V1-C04-S04 | 230–231 | src/vol1/ch04/sec-04-04.tex |
| V1-C04-S05 | 232–237 | src/vol1/ch04/sec-04-05.tex |
| V1-C04-S06 | 238–243 | src/vol1/ch04/sec-04-06.tex |
| V1-C04-S07 | 244–247 | src/vol1/ch04/sec-04-07.tex |
| V1-C05-INTRO | 248–254 | src/vol1/ch05/sec-05-intro.tex |
| V1-C05-S01 | 255–258 | src/vol1/ch05/sec-05-01.tex |
| V1-C05-S02 | 259–264 | src/vol1/ch05/sec-05-02.tex |
| V1-C05-S03 | 265–269 | src/vol1/ch05/sec-05-03.tex |
| V1-C05-S04 | 270–275 | src/vol1/ch05/sec-05-04.tex |
| V1-C05-S05 | 276–279 | src/vol1/ch05/sec-05-05.tex |
| V1-C06-INTRO | 280–284 | src/vol1/ch06/sec-06-intro.tex |
| V1-C06-S01 | 285–287 | src/vol1/ch06/sec-06-01.tex |
| V1-C06-S02 | 288–297 | src/vol1/ch06/sec-06-02.tex |
| V1-C06-S03 | 298–301 | src/vol1/ch06/sec-06-03.tex |
| V1-C06-S04 | 302–307 | src/vol1/ch06/sec-06-04.tex |
| V1-C07-INTRO | 324–334 | src/vol1/ch07/sec-07-intro.tex |
| V1-C07-S01 | 335–341 | src/vol1/ch07/sec-07-01.tex |
| V1-C07-S02 | 342–356 | src/vol1/ch07/sec-07-02.tex |
| V1-C07-S03 | 357–362 | src/vol1/ch07/sec-07-03.tex |
| V1-C07-S04 | 363–372 | src/vol1/ch07/sec-07-04.tex |
| V1-C07-S05 | 373–387 | src/vol1/ch07/sec-07-05.tex |
| V1-C08-INTRO | 388–390 | src/vol1/ch08/sec-08-intro.tex |
| V1-C08-S01 | 391–396 | src/vol1/ch08/sec-08-01.tex |
| V1-C08-S02 | 397–404 | src/vol1/ch08/sec-08-02.tex |
| V1-C08-S03 | 405–410 | src/vol1/ch08/sec-08-03.tex |
| V1-C08-S04 | 411–413 | src/vol1/ch08/sec-08-04.tex |
| V1-C08-S05 | 414–417 | src/vol1/ch08/sec-08-05.tex |
| V1-C08-S06 | 418–423 | src/vol1/ch08/sec-08-06.tex |
| V1-C09-INTRO | 424–426 | src/vol1/ch09/sec-09-intro.tex |
| V1-C09-S01 | 427–430 | src/vol1/ch09/sec-09-01.tex |
| V1-C09-S02 | 431–436 | src/vol1/ch09/sec-09-02.tex |
| V1-C09-S03 | 437–442 | src/vol1/ch09/sec-09-03.tex |
| V1-C09-S04 | 443–455 | src/vol1/ch09/sec-09-04.tex |
| V1-C10-INTRO | 464–467 | src/vol1/ch10/sec-10-intro.tex |
| V1-C10-S01 | 468–472 | src/vol1/ch10/sec-10-01.tex |
| V1-C10-S02 | 473–478 | src/vol1/ch10/sec-10-02.tex |
| V1-C10-S03 | 479–485 | src/vol1/ch10/sec-10-03.tex |
| V1-C10-S04 | 486–491 | src/vol1/ch10/sec-10-04.tex |
| V1-C10-S05 | 492–494 | src/vol1/ch10/sec-10-05.tex |
| V1-C10-S06 | 495–499 | src/vol1/ch10/sec-10-06.tex |
| V1-C11-INTRO | 500–501 | src/vol1/ch11/sec-11-intro.tex |
| V1-C11-S01 | 502–505 | src/vol1/ch11/sec-11-01.tex |
| V1-C11-S02 | 506–509 | src/vol1/ch11/sec-11-02.tex |
| V1-C11-S03 | 510–516 | src/vol1/ch11/sec-11-03.tex |
| V1-C11-S04 | 517–519 | src/vol1/ch11/sec-11-04.tex |
| V1-C11-S05 | 520–523 | src/vol1/ch11/sec-11-05.tex |
| V1-C11-A | 524–529 | src/vol1/ch11/sec-11-A.tex |
| V1-C11-B | 530–531 | src/vol1/ch11/sec-11-B.tex |
| V1-C12-INTRO | 532–533 | src/vol1/ch12/sec-12-intro.tex |
| V1-C12-S01 | 534–540 | src/vol1/ch12/sec-12-01.tex |
| V1-C12-S02 | 541–548 | src/vol1/ch12/sec-12-02.tex |
| V1-C12-S03 | 549–553 | src/vol1/ch12/sec-12-03.tex |
| V1-C12-S04 | 554–565 | src/vol1/ch12/sec-12-04.tex |

## 3. 每手自检命令

```bash
cd C:/Users/admin/Downloads/DAG-数译
PY=C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe
# ch01a
python tools/check_chapter.py ch01 --tag ch01a --units INTRO,S01,S02,S03 --offset 0
# ch01b
python tools/check_chapter.py ch01 --tag ch01b --units S04,S05,S06,S07 --offset 3
# ch01c
python tools/check_chapter.py ch01 --tag ch01c --units S08,S09,S10 --offset 7
# ch02
python tools/check_chapter.py ch02 --tag ch02 --units INTRO,S01,S02,S03,S04 --offset 0
# ch03
python tools/check_chapter.py ch03 --tag ch03 --units INTRO,S01,S02,S03 --offset 0
# ch04
python tools/check_chapter.py ch04 --tag ch04 --units INTRO,S01,S02,S03,S04,S05,S06,S07 --offset 0
# ch05
python tools/check_chapter.py ch05 --tag ch05 --units INTRO,S01,S02,S03,S04,S05 --offset 0
# ch06
python tools/check_chapter.py ch06 --tag ch06 --units INTRO,S01,S02,S03,S04 --offset 0
# ch07a
python tools/check_chapter.py ch07 --tag ch07a --units INTRO,S01,S02 --offset 0
# ch07b
python tools/check_chapter.py ch07 --tag ch07b --units S03,S04,S05 --offset 2
# ch08
python tools/check_chapter.py ch08 --tag ch08 --units INTRO,S01,S02,S03,S04,S05,S06 --offset 0
# ch09
python tools/check_chapter.py ch09 --tag ch09 --units INTRO,S01,S02,S03,S04 --offset 0
# ch10
python tools/check_chapter.py ch10 --tag ch10 --units INTRO,S01,S02,S03,S04,S05,S06 --offset 0
# ch11
python tools/check_chapter.py ch11 --tag ch11 --units INTRO,S01,S02,S03,S04,S05,A,B --offset 0
# ch12
python tools/check_chapter.py ch12 --tag ch12 --units INTRO,S01,S02,S03,S04 --offset 0
# front-a
python tools/check_chapter.py front --tag front-a --files frontmatter.tex,part1-intro.tex
# front-b
python tools/check_chapter.py front --tag front-b --files part2-intro.tex,part3-intro.tex,appendix-intro.tex
```

## 4. 并发波次（保持 5 个在飞，完成一个补一个）

| 波次 | 代号 |
|---|---|
| A | ch01a, ch02, ch03, ch04, front-a |
| B | ch05, ch06, ch07a, ch01b, front-b |
| C | ch07b, ch08, ch09, ch10, ch01c |
| D | ch11, ch12（+ 返工/补译） |

## 5. 里程碑

| 时间 | 事项 |
|---|---|
| 18:00–18:30 | 基础设施、preamble、wrapper、plan、字体编译通过 |
| 18:30–23:30 | 主体翻译（4 波，17 手） |
| 23:30–01:30 | 合卷、term_check、编号/交叉引用、缺字、目录/索引 |
| 01:30–04:30 | 返工：partial/报错/术语偏离/数学核对 |
| 04:30–05:30 | 整卷 PDF 3 遍、页数/书签/目录检查、errata 汇总 |
| 05:30–06:00 | final report + PROGRESS 全绿 + 中文汇报 |

## 6. 风险与回退

- **subagent 失败/超时**：同章换手重派一次；仍失败由 lead 自己补，未完成单元标 partial 并写明页段。
- **编译冲突**：每手用独立 `--tag` 与 `build/checks/<tag>/`；不并发编译 `main.tex`。
- **写冲突**：subagent 不碰 PROGRESS.md；写 `reports/progress-<tag>.tsv` 片段，lead 合并。
- **nLab 卡冲突**：各写各 slug；不跑 `nlab_card.py index`，lead 最后统一 check --strict + index。
- **时间不足**：优先整卷覆盖（每节至少完整译文），其次术语/版式打磨；06:00 硬停。
