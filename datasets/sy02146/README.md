# sy02146 · Gaitsgory《几何朗兰兹理论的近期进展》资料卡集

底本：Dennis Gaitsgory, *Recent progress in geometric Langlands theory*, arXiv:1606.09462v2（2016-09-10，22 页；Séminaire Bourbaki 2016-02-16 报告文本的英文版）。
中译注本：`08_source_code/SY02-146_几何朗兰兹理论的近期进展（Gaitsgory）/`（19 页）。

本集共 **19 张卡**：14 张 `concept`、3 张 `derivation`、2 张 `correction`。覆盖 §1 历史与元问题、§2 Hecke 作用与谱分解、§3 整体非分歧的修正与证明路线、§4 局部 2-范畴与 1-仿射。

## 30 秒入口

1. 「纲领到底想说什么」→ `concept/best-hope`、`concept/spectral-decomposition`。
2. 「Hecke 作用怎么组织」→ `concept/spherical-hecke-algebra`、`concept/satake-isomorphism`、`concept/geometric-satake`、`concept/hecke-functors`。
3. 「为什么 naive 等价不对」→ `concept/arthur-parameter`、`concept/indcoh-nilpotent`。
4. 「怎么证明」→ `concept/extended-whittaker`、`derivation/fgv-as-special-case`。
5. 「局部情形用什么语言」→ `concept/sheaf-of-categories`、`concept/one-affine`、`concept/locsys-formal-disc`、`derivation/local-global-level`。
6. 「原文有哪些笔误」→ `correction/abstract-typo`、`correction/source-typos`。

## 轨道表

| track | 卡片 |
|---|---|
| `§1.1` | `deligne-construction`、`best-hope`、`derivation/deligne-descent` |
| `§2.1` | `spherical-hecke-algebra`、`satake-isomorphism` |
| `§2.2` | `geometric-satake`、`hecke-functors` |
| `§2.3` | `spectral-decomposition` |
| `§2.4` | `fgv-vanishing`、`derivation/fgv-as-special-case` |
| `§3.1` | `arthur-parameter` |
| `§3.2–3.3` | `indcoh-nilpotent` |
| `§3.4` | `extended-whittaker` |
| `§4.1` | `derivation/local-global-level` |
| `§4.3` | `sheaf-of-categories`、`one-affine` |
| `§4.4` | `locsys-formal-disc` |
| `摘要` | `correction/abstract-typo` |
| `§1–§4` | `correction/source-typos` |

## 口径

- **页码**：`sources[].pages` 取 arXiv 版 PDF 页序（标题页 = 1，无前置页偏移）。
- **引文**：`sources[].quote` 为英文底本逐字文本；由生成脚本对 `工程文件/work/source/main.tex` 作空白归一化后校验存在性。
- **锚点**：`sources[].anchor` 指向中译注本 `源码/chunks/cNN.tex:L起-L止`，可机械解析；摘要笔误卡锚 `源码/main.tex`。
- **层级**：`theorems[].name` 与底本编号一致；`proof.status` 为 `none`（定义/注/猜想）、`cited`（证明在底本，本卡不复述）或 `sketch`（带 `gap_note`）。
- **状态**：全部 `dev` + `rewritten`——据底本改写，未做逐条外部核验；不声称 `reviewed`。

## 文件

```
cards/concepts/*.json      14 张概念卡
cards/derivations/*.json    3 张推导卡
cards/corrections/*.json    2 张校勘卡
index.jsonl               卡片索引（id/type/track/title/summary/pages/aliases）
verification.jsonl        生成与校验记录
tools/gen_index.py        重建 index.jsonl
SCHEMA.md                 本集补充口径
MAP.md                    卡片地图
```

## 与邻近工程的关系

- `SY02-16`（Zhu ICM 2022）：本文的后续进展。
- `SY02-21`（Dhillon）：局部范畴表示论入门，对应本文 §4.1。
- `SY02-77/78/79`（GLC I/III/IV）：2024 年证明；本文 §3.4 是它们的路线前身。
- `SY02-95`（Raskin 谱分解）：本文 §4.4 定理的出处。
- `SY02-144`（Raskin W-代数）：使用本文 §3.4 的 Whittaker 语言。
