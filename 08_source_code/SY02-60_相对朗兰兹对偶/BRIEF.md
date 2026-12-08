# BRIEF — SY02-60《相对朗兰兹对偶》中译注本

## 底本

- 作者：David Ben-Zvi、Yannis Sakellaridis、Akshay Venkatesh
- 题名：*Relative Langlands Duality*
- 出处：arXiv:2409.04677v1，2024-09-07，474 页（含参考文献 23 页）
- 文本层：有；**作者 arXiv LaTeX 源码可用**，故本工程直接改写源码，公式/定理/图表编号与底本逐字一致
- 权利：arXiv 预印本，底本权利归原作者；本译本为演绎作品

## 工程目标

30 天内出「中译注本」成品：正文全译、术语统一、译注带来源等级、可编译 PDF（xelatex 三遍）、页码与底本一一对应（`\srcpage` 页锚）。

## 结构

```
SY02-60_相对朗兰兹对偶/
├─ 源码/            main.tex + preamble.tex + BZSVpaper.bib + chunks/ch01..ch43.tex
├─ 工程文件/
│  ├─ tools/        verify_chunk.py（逐块机检）、gen_contracts.py（契约卡）、build_skeleton.py
│  ├─ work/         通读笔记.md、疑点清单.tsv、glossary.tsv、definitions.tsv、
│  │                chunk_manifest.tsv、chunks.json、contracts/chNN.md、翻译须知.md
│  └─ 成品/         最终 PDF（构建产出）
├─ 资料卡/          速览/概念/命题/条款索引/术语勘误
└─ BRIEF.md / HANDOFF.md / 版权与署名.md
```

## 分块

43 块，按节边界切分，约 10–15 页/块；`工程文件/work/chunk_manifest.tsv` 是权威清单。每块开头 `%% ==== chNN 原书 pA ====`，节标题前有 `\srcpage{pN}` 页锚。

## 施工标准

- 《数学文献翻译纪律》v2.0/v2.1：先通读后落笔（G0 闸门）、译注带来源等级、术语与定义先登记
- 五层资产（L0 速览 / L1 概念 / L2 命题 / L3 论证 / L4 原文）：契约卡覆盖 L1–L2，通读笔记覆盖 L0/L3
- 逐块机检：`python 工程文件/tools/verify_chunk.py chNN`（0 error / 0 Missing character / 中文≥55% / 页锚单调）
- 全量：`python 04_playbook/tools/translate_kit.py gate|check <工程根>`，再 xelatex ×3 + bibtex + makeindex

## 译注口径

`\yizhu{...}` 每块 ≤2 条，四类来源：术语背景 [A]、原文省略 [B]、原文笔误 [A]、存疑 [I]；写不出等级就不写。

## 状态

见 `HANDOFF.md`。更新：2026-12-09 凌晨班。
