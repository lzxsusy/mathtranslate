# SY02-123 交接（HANDOFF）

## 状态

**进行中**，首夜 2026-12-06 收工。已译 **§1–§8（底本 p1–p24，ch01–ch04，4/13 块）**，成品 27 页可编译。

## 下一夜从这里开始

1. **补契约再落笔**：`工程文件/work/contracts/` 现有 ch01–ch04（已审）。开工 ch05 前先
   `python 04_playbook/tools/translate_kit.py contract ch05 <工程根>` 生成卡片，填满字段、把 `状态: 未审` 改成 `状态: 已审`。**gate 对已存在但没填的卡片直接判失败。**
2. **ch05 起点 = 底本 p25**（§9「GCFT via Frobenius」，2025 年 10 月 2 日讲，记录者 Vladyslav Zveryk）。
   原文取文：`工程文件/work/pages/p025.txt` 起。
3. 每块流程：读 `pages/pNNN.txt` → 写 `chunks/chNN.tex`（`% ---------------------------------------------------------------- pXXX` 分页注释保留）→
   `cd 源码 && xelatex main.tex`（先跑两遍看页数与 Overfull）→ `latex_look` 抽看 1–2 页。
4. `main.tex` 末尾按顺序 `\input{chunks/chNN}`，新增块记得加。

## 已知的坑（今晚踩过）

- **编号**：原文各类条目各自连续编号（Theorem/Definition/Remark/Example/Claim…）。新块开头先数一遍上一块末号：
  当前末号 定理 9、命题 4、引理 2、推论 3、断言 6（另 1 条无编号）、定义 13、例 21、注 18、练习 2、事实 1、问题 1、式 (16)。
- 原文 Claim 在各讲重新从 1 起，译文连续编号；遇到时加 `\zhnote{[来源：原文 §x pNN] 原文此处重新从 Claim 1 开始……}`。
- 分页跨块的长证明（如命题 4）不要用 proof 环境，改用 `\noindent{\itshape 证明（……接续见下节）．}`。
- **公式**：用 `\begin{equation}…\tag{N}\end{equation}`；amsart 默认**左编号**，与已交付各卷一致，不要改 reqno。
- **不要**用裸字符串替换改 `\i`（会毁掉 `\item`/`\in`/`\iota`/`\infty`/`\iff`）。
- 中文标题不要用 `\scshape`（Fandol 无小型大写，会退化成全大写）。
- `latex_look` 报 `DIFF: 0%` 且带 "before the edit" 时是缓存，不能据此判断改动无效；以 `xelatex` 重编 + `pdfinfo` 页数为准。

## 收尾清单（全译完再做）

- `translate_kit.py gate` / `check`（check 的路线偏离按全文 200 个标记算，届时应落在 0.6–1.6）
- 成品改名 `SY02-123_几何Langlands导论（Raskin Yale 2025）_中译注本_v1.0.pdf`
- 补 `资料卡/`（五件套）、更新 `03_translations_meta/SY02-123/投稿信息.md`（改成 v1.0）、`RELEASE_REGISTER.csv` 备注
- `python make_stats.py --write`、`python tools/build_site.py`
- `git push atomgit master:main`

## 别动

- `_meta/`、`RELEASE_REGISTER.csv`、`site/` 由主控统一回填；并行批（SY02-110/111/112、SY03-21）的未提交文件不要碰。
- 不要 `git add -A`。
