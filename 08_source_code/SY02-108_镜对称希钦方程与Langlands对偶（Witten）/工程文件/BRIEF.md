# SY02-108 施工单：镜像对称、Hitchin 方程与 Langlands 对偶

## 原文

| 项 | 值 |
|---|---|
| 作者 | Edward Witten（IAS） |
| 题名 | Mirror Symmetry, Hitchin's Equations, And Langlands Duality |
| 来源 | arXiv:0802.0999v1，2008-02-07（原稿题注 2007 年 2 月） |
| 篇幅 | 15 页；`HitchinFinal.tex` 995 行 / 51,076 字节；参考文献 24 条（agsm 作者-年） |
| 结构 | §1 A-模型与 B-模型；§2 镜像对称与 Hitchin 方程；§3 Hitchin 纤维化（含 §3.1 若干提示）；§4 分歧；§5 野分歧；§6 四维规范场论与栈（含 §6.1 栈） |
| 数学环境 | `align`×2、`equation`×2、`array`×1（交换图）、`abstract`×1；`\remark` 实例 2 处（原稿只起不结）；无 theorem / proposition 实例 |

## 施工方式

1. 底本 `source/HitchinFinal.tex` 复制为 `源码/源文/orig.tex`；`tools_build_main.py --split` 切三块（切点吸到环境深度 0），同时把 `.bbl` 转成 `源码/refs.tex`。
2. 通读笔记 → 疑点清单 → 术语表 / 定义表 → 契约 → 分块并行翻译（一代理一块）→ lead 合稿并逐块结构校验（`work/check_chunk.py`、`work/mathdiff.py`）。
3. 只有英文散文被译成中文；`$...$`、`\[...\]`、环境内容、`\label/\ref/\eqref/\cite`、`\begin/\end`、`\def`、注释逐字保留。
4. 版式沿用 SY02-95 的 CTEX 注入块，但 `fontset` 由 fandol 改 **windows**（本机 fandol 静默丢字），并加 `\raggedbottom`、`\emergencystretch=6em`、`\tolerance=5000`、`\uppercasenonmath` 置空（放前导区，放 `\AtBeginDocument` 无效）。
5. 三遍 xelatex 至收敛 → `tools_finalize.py` 统计并拷成品。

## 分块

| 块 | 行范围 | 内容 | 原件 | 译件 | 汉字 |
|---|---|---|---|---|---|
| c01 | 118–297 | §1、§2 | 180 行 | 117 行 | 1,831 |
| c02 | 299–571 | §3、§4 | 271 行 | 74 行 | 2,905 |
| c03 | 573–990 | §5、§6（含 §6.1） | 418 行 | 78 行 | 4,787 |

## 完稿对账（2026-12-05 结项）

- [x] 底本复制、切块可复现
- [x] 通读笔记（四节齐）早于 `源码/chunks/*.tex`
- [x] 疑点清单未解 = 0（q01–q18 共 18 条，含并发事故补录）
- [x] 术语 70 条、定义 14 条
- [x] 三份契约均「已审」
- [x] `translate_kit.py gate` / `check` 全过
- [x] 三遍 xelatex：0 error、0 Overfull \hbox、0 Overfull \vbox、0 Missing character、0 未定义引用
- [x] 第 1 页、中段页（p9 / p12）、参考文献页（p14–16）肉眼核对
- [x] 成品、投稿信息、资料卡五件套、版权与署名、HANDOFF 齐备
