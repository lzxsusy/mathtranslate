# L0 机器预检报告（hav04）

对象：中文源 `p01a–f, p02a–b, p08` ↔ 英文源同名文件；共 9 个文件。
方法：按 `\section` 切节；段数比取译文/原文；环境、`\label/\ref/\cite`、定理编号多重集逐节比；未译检测为中文行内连续 6+ 拉丁词。

## 文件级

| 文件 | 中节数 | 英节数 | 中段数 | 英段数 | cite(中) | cite(英) | 结论 |
|---|---:|---:|---:|---:|---:|---:|---|
| p01a | 9 | 9 | 151 | 151 | 43 | 43 | PASS |
| p01b | 7 | 7 | 160 | 161 | 0 | 0 | PASS |
| p01c | 5 | 5 | 151 | 151 | 49 | 49 | PASS |
| p01d | 6 | 6 | 230 | 230 | 154 | 154 | PASS |
| p01e | 2 | 2 | 111 | 112 | 87 | 87 | PASS |
| p01f | 3 | 3 | 315 | 315 | 75 | 75 | PASS |
| p02a | 6 | 6 | 486 | 486 | 0 | 0 | PASS |
| p02b | 12 | 12 | 572 | 574 | 0 | 0 | PASS |
| p08 | 9 | 9 | 163 | 163 | 36 | 36 | PASS |

## 失败清单

共 0 条（详见 `l0_failures.tsv`）。


## 提示项（非失败）

共 7 条（详见 `l0_notes.tsv`）。编号多重集差异已抽查为译注/图引用/复数写法，未计入失败；未译候选均为术语括注或参考文献英文题名。

- `p01a` 编号：定理编号多重集不同（多为译注/图引用）：zh-only ['8.3'] / en-only []
- `p01b` 编号：定理编号多重集不同（多为译注/图引用）：zh-only ['11.2', '11.2', '13.3', '8.3'] / en-only []
- `p01d` 编号：定理编号多重集不同（多为译注/图引用）：zh-only ['17.4', '20.5'] / en-only []
- `p02b` 编号：定理编号多重集不同（多为译注/图引用）：zh-only ['14.3', '14.4', '15.1', '7.11', '8.19'] / en-only []
- `p02b` 未译：未译候选 1 行：simple PEL data of type A or C
- `p02b` 段数：段数 572≠574（差 2，可能在容差内，L1 复核）
- `p08` 编号：定理编号多重集不同（多为译注/图引用）：zh-only ['1.6'] / en-only []

## 术语候选（英文章节出现、中文段未见规范译名；等级 A/B/S）

共 22 条；仅作提示，不擅自改术语表，写卡用「（暂译）」并进 `术语候选.tsv`。

- `p01a` degree → 次数（A/confirmed）
- `p01a` fourier transform → Fourier 变换（A/confirmed）
- `p01a` lie algebra → Lie 代数（A/confirmed）
- `p01a` obstruction → 障碍（A/frozen）
- `p01a` rigid → 刚性的（A/frozen）
- `p01b` eisenstein series → 艾森斯坦级数（A/confirmed）
- `p01b` jacobian → Jacobian簇（B/frozen）
- `p01b` proper → 紧合（A/confirmed）
- `p01b` unipotent → 幂幺（B/confirmed）
- `p01c` admissible → 容许的（A/frozen）
- `p01c` embedded → 嵌入的（B/frozen）
- `p01c` nonarchimedean → 非阿基米德的（A/frozen）
- `p01d` archimedean place → 阿基米德素位（B/frozen）
- `p01d` intersection cohomology → 相交上同调（A/confirmed）
- `p01d` profinite group → 射有限群（B/frozen）
- `p01e` orientation → 定向（B/frozen）
- `p01e` unipotent radical → 幂幺根（A/confirmed）
- `p01e` unramified → 非分歧（A/confirmed）
- `p01f` category → 范畴（B/frozen）
- `p02a` quasi-projective variety → 拟射影代数簇（B/frozen）
- `p02b` restricted product → 限制直积（B/frozen）
- `p08` ramified → 分歧的（A/frozen）

**结论：L0 全项通过。**
