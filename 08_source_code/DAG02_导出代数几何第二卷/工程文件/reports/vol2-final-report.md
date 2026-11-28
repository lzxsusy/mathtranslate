# 第二卷（inf-概形与形式几何）整卷中译终报

- 日期：2026-11-28（会话 2026-11-27 21:42 → 2026-11-28 01:15）
- 底本：`original/vol2.pdf`，467 页（Part I 第 1–4 章，Part II 第 5–9 章）
- 译稿：`src/vol2/`（按节一文件，78 个章内文件 = 69 单元 + 9 个 wrapper；另有 6 个卷首卷末文件）
- 成品：`build/vol2.pdf`（405 页）

## 1. 完成度

| 章 | 标题 | PDF 页 | 单元 | 状态 |
|----|------|--------|------|------|
| 卷首 | 前言 / 致谢 / 第二卷导言 / 两部分导言 | 8–43, 222–231 | 5 | done |
| 1 | 形变理论 | 44–107 | 11 | done |
| 2 | ind-概形与 inf-概形 | 108–147 | 5 | done |
| 3 | ind-inf-概形上的 IndCoh | 148–187 | 7 | done |
| 4 | 应用：晶体 | 188–219 | 5 | done |
| 5 | 形式模 | 232–251 | 3 | done |
| 6 | 李代数与余交换余代数 | 252–315 | 11 | done |
| 7 | 形式群与李代数 | 316–357 | 7 | done |
| 8 | 李代数胚 | 358–411 | 11 | done |
| 9 | 无穷小微分几何 | 412–465 | 9 | done |
| 卷末 | 参考文献 / 记号索引 / 索引 | 460–467 | 2 | done |

`PROGRESS.md`：第二卷 76 行全部 `done`（69 正文单元 + 7 个卷首卷末行），两卷合计 153 单元。

## 2. 质量门

- **xelatex**：3 遍均 exit 0；405 页；**error 0**、Missing character 0、undefined control sequence 0。
- **Overfull**：12 处，最大 5.5pt（均小于 6pt，视觉不可见）；上一轮 5 处 13–103pt 已全部修掉。
- **交叉引用**：PDF 全文 `??` 0 处；`tools/check_all2.py` 扫 75 个节文件，「缺 source 行 / 占位符 / 禁用命令 / 本机绝对路径 / 编号重复或不连续 / 页范围重叠」共 0 问题。
- **术语**：`tools/term_check.py --strict` 扫 184 个 .tex，0 可疑；全库「操作子」0 处（统一「算畴」）。
- **逐段对应**：五组独立审计（c04 审 ch1/ch2/ch4；c01 审 ch6；c06 审 ch5；c09 审跨章一致性与 ch9；c03 审页级覆盖；c02 补审 ch9），A/B/C 级问题共 30 余条全部返修；页级覆盖审计 467 页认领 438 页（93.8%），未认领 29 页 = 空白 8 + 结构页 9 + 当时未译的 ch7 11 页 + 致谢 1 页（ch7 交付后已补齐）。
- **目检**：ch1–ch9 各抽 2–4 页渲图核对（含公式、交换图、脚注、运行标题、pnum 小标题）。

## 3. errata

`reports/errata-vol2.tsv`：**82 行（81 条）**，其中原书 typo / 数学错误 / 缺假设 / 引用错误均「照译 + 译者注 + errata 登记」，未静默修正。典型：
- p44 §0.1.1 幂零嵌入定义中 `${}^{\mathrm{cl}}S_2$ 应为 ${}^{\mathrm{cl}}S'_1$；
- p55 命题 1.4.2 证明中 `X` 应为 `X'_2`；
- p248 推论 2.2.4 第二、三项的投影写错；
- p434 §3.3.1 多套一处 `\IndCoh`；p447 §6.4 应为 §6.3；
- p458 (A.5) 左上 `\cZ_2` 与交换图箭头矛盾（按 `\cZ_1` 排并加注）；
- p321 导言 0.5.2 曾被整段漏译（审计 A-1），已补译。

## 4. 缺口与 nLab 留痕

- `无穷范畴参考资料/gaps.tsv` 新增 **G-023–G-042（20 条）**，累计 42 条；主要缺口：inf-scheme / ind-inf-scheme 无 nLab 条目（DAG 自造词）、nil-closed embedding、ind-proper morphism、Weil restriction、deformation to the normal bundle、Chevalley functor、inertia group/monad、cofree^fake、B^enh/Chev^enh、ind-nilpotent、RealSplitSqZ。
- `cards/` 累计 **81 张** nLab 查证卡（其中 `used_in` 标注第二卷的 17 张，含 formal moduli problem、Chevalley–Eilenberg algebra、Lie algebra、Hopf algebra、Koszul duality、operad、Lie algebroid、Hodge theory 等）；`nlab_card.py check --strict` = 0 error / 0 todo。

## 5. 术语

- 第二卷新词 **64 条**已登记 `TERMINOLOGY.md` §9.1（含 3 条冲突待裁：ass-gr、scaled、tautological）；5 条偏离逐条裁定。
- 本卷 lead 裁定并已落地：`deformation to the normal bundle → 形变到法丛`（normal bundle=法丛、cone=正规锥，冻结表 :225 已同步）；`universal enveloping algebra → 泛包络代数`（与「李代数的泛包络」并存）；`contractible → 可缩`（去掉多余「的」，但保留「是可缩的」谓语形式）。
- 全库统一：embedded → 浸入（闭浸入/幂零浸入/ind-闭浸入）、filtration → 滤过、operad → 算畴、PreStk_laft / PreStk_laft-def 下标。

## 6. 遗留与下一轮建议

1. **§9.1 三条冲突待裁**：ass-gr（相伴分次 vs 保持英文）、scaled（缩放概形 vs 保留）、tautological（万有映射 vs 平凡函子）——建议下一轮统一后回改正文并重编。
2. **12 处 ≤5.5pt Overfull**：视觉不可见，可在下一轮顺手调行。
3. **索引**：术语索引 119 条 + 记号索引 357 条按原书英文原样排；c00 曾报「少量重复条目」，本轮未逐条合并，建议下一轮以原书 p433–434 为底本去重。
4. **p38 `S^-` 记号**与 **vol1 书目 [Lu5]/[Lu6] 副标题** 两处存疑，已在 `reports/vol2-qa-consistency.md`/back-report 记录，待核。
5. 全部审计报告：`reports/vol2-qa-{c05,c06,c07,c08,c09,consistency,coverage}.md`。

## 7. 产物清单

- `build/vol2.pdf`（405 页，0 error，0 缺字）
- `src/vol2/`（85 个 .tex：7 个卷首卷末/宏文件 + 78 章内文件）
- `reports/errata-vol2.tsv`、`reports/term-vol2-appendix.md`、`reports/plan-vol2.md`
- `无穷范畴参考资料/gaps.tsv`、`cards/*.json`
- `PROGRESS.md`（两卷全绿）
