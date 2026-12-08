# 第 46 篇 · 工作流程（实际顺序与产出）

> 对象：Fleig–Gustafsson–Kleinschmidt–Persson, *Eisenstein series and automorphic representations*, arXiv:1511.04265v2（375 页）。
> 页码口径：**PDF 页 = 印刷页 + 9**（`p010` 页脚 1、`p013` 页脚 4 实测）。

## 1. 实际顺序

| 步 | 动作 | 产出 | 耗时占比（估） |
|---|---|---|---|
| 1 | 读 `TASK.md`、`XREF.md`、`BRIEF.md` §9–§10、`cards/SCHEMA.md`、`tools/lint_cards.py` | 明确交付清单、卡字段与 12 条硬校验规则 | 5% |
| 2 | 扫目录页 `txt/46/p003–p008`，再逐章读各章首页（p.9、p.79、p.95、p.109、p.140、p.164、p.177、p.188、p.240、p.259、p.269、p.330） | 13 章骨架 + 主定理 14 条（Thm 1.1–1.4、5.x、9.1、10.1、11.1、12.1、13.1） | 25% |
| 3 | 逐页抽引文（脚本 `_tmp46/q46.py`，输出 `_tmp46/q46.json`，62 条候选） | 每条 12–120 字符、含 PDF 页与 anchor 的可溯引文池 | 20% |
| 4 | 写 20 张概念卡 + 8 张推导卡（脚本 `fill46.py` 回填引文与 pages） | `cards/concepts/*.json`（20）、`cards/derivations/*.json`（8） | 30% |
| 5 | 修 JSON 转义、related 悬空、proof.status 非法值（`repair46.py`、`patch46.py`） | lint 由 40+ 错降到 0 | 8% |
| 6 | 写 `terms.tsv`（29 行含表头）、`excerpts.md`（3 段）、`notes.md`、`errata.tsv` | 术语/精译/笔记/勘误 | 7% |
| 7 | 四项自查 + 撞名 12 处逐条判断 + status 改 `dev` | 全绿；`notes.md §3.1` 撞名表 | 5% |

## 2. 每步产出清单

- **卡片**：概念 20 张（`cards/concepts/`）、推导 8 张（`cards/derivations/`），id 前缀 `ggl46/`，`rights=rewritten`，`status=dev`。
  - 概念：自守形式（adelic）、尖点形式、Eisenstein 级数（adelic）、主级数/诱导表示、常数项、强逼近、Whittaker 系数与模型、Gindikin–Karpelevich 公式、Langlands 常数项定理、交错系数、Eisenstein 函数方程、Casselman–Shalika 公式、球 Hecke 代数与 Satake、SL(2) 经典 Eisenstein 级数、SL(2) Eisenstein 的 Fourier 展开、SL(2) 的自守表示、Langlands 对偶群、自守 L-函数、小表示、例外群/ADE 自守形式。
  - 推导：Langlands 常数项定理（Thm 9.1）、Gindikin–Karpelevich、Eisenstein 函数方程、SL(2) Fourier 展开、Casselman–Shalika、adelic→经典 Eisenstein、小表示四点振幅、Hecke 对应。
- **`terms.tsv`**：28 条（+表头），四列 `英文	中文定名	首见页	备注`。
- **`excerpts.md`**：3 段，`[p.95]` 尖点形式与常数项、`[p.177]` 交错系数、`[p.188]` 非分歧 Whittaker 函数，每段 160–215 汉字。
- **`notes.md`**：骨架（13 章 + 附录 A–D + References/Index 的一句话）、主定理清单 14 条、与 01/02/06/11/16/23/28/36 的接口 + 撞名表、`## 核对与勘误`（XREF 五项回填、外部来源 5 条、三条候选勘误的复核与撤回、4.4 勘误结论）、`## 不懂` 5 条。
- **`errata.tsv`**：表头（经复核未发现可确证的原文笔误，0 条）。
- **`trace.md`**：15 行四栏，8 条真实弯路（含 errata 三条候选复核撤回）。

## 3. 最耗时 / 最易错

- **最耗时**：把“读到的公式”变成“可引用的卡”。375 页里同一个式子会在 §1 预告、§9 证明、§10 再引，必须逐处核对页码与式号；引文抽取脚本跑了 62 条候选，最后用 61 条。
- **最易错**：
  1. 页码口径（PDF vs 印刷）——全包只用一个口径，卡片 `pages` 与 errata 页码统一；
  2. anchor 与 `pages` 不同页（T105 那次）；
  3. 式号所在页（(5.112) 在 p.100 不在 p.99，audit 抓到）；
  4. JSON 里的 LaTeX 转义（单反斜杠会让 `json.load` 直接失败）；
  5. `related` 悬空、`proof.status` 取值（只允许 complete/sketch/gap）；
  6. errata「影响卡片」列必须半角逗号分隔、notes 必须有 `### 勘误` 小节；
  7. 撞名不能靠删卡解决——只能给标题/别名加尺度限定。

## 4. 重做会怎么改

1. 先用脚本一次性把“目录页 + 每章首页 + 主定理页”抽成 `sections.json`，再写卡，省掉回读 375 页的 20%。
2. 引文抽取时同时输出“该页是否含目标式号”，把 (5.112) 这类页错位在写卡前就拦掉。
3. 写卡模板里预置 `title/aliases` 的“尺度限定”字段，撞名在生成阶段就规避，而不是写完再改名。
4. 先跑 `term_index.py build` 再建卡，把旧库 9 处同名概念在开写前就判断完。
5. errata 必须回原文页逐字核（页号、式号、版本差异都不能凭印象），并与 notes 4.4 完全同步；本次初稿三条候选全部撤回。

## 5. 四项自查（实跑输出，2026-12-08）

```
$ python tools/lint_cards.py out/46_ggl46 --max-pages 375 --strict
[ok] 包级检查：核对节 + errata 0 条
[done] 卡 28 张（概念 20 / 推导 8），错误 0

$ python tools/verify_pages.py out/46_ggl46 --strict
[done] 核对 61 条（跳过非 A 来源 0 条），问题 0 条

$ python tools/term_index.py check out/46_ggl46/cards
[done] 检查 28 张卡，与既有语料撞名 0 处

$ python C:\Users\admin\Downloads\audit_locators.py out/46_ggl46 46 375
OK: all locators with eq numbers match their pages
```

## 6. 遗留与不懂（详见 `notes.md §5`）

- (8.83) 的 π 归一化（本书用 $\pi^{-s/2}$ 与 $\xi(s)=\pi^{-s/2}\Gamma(s/2)\zeta(s)$ 的常数因子）未完全对齐；
- v1 与 v2 在 §13 的表述差异未逐句比（只处理了 (10.22) 这一处）；
- 附录 C 的 Poincaré 级数与 Eisenstein 的关系只建了术语条目，未建卡；
- GL(n) 的 Langlands–Shahidi 一般 $L$-函数只在 §12 一笔带过，本篇未展开。
