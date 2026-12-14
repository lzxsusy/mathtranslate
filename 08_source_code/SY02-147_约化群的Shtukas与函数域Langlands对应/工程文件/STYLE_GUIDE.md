# STYLE_GUIDE — SY02-147

> 继承 `01_数学文献翻译纪律.md` 与 `01_corpus_zh/数语规范/README.md`；本文只写本篇的差异。

## 文体

- 底本是**综述**，作者用第一人称复数（we）与直陈式；译文用「我们」「本文」，不用「笔者」。
- 长句按中文语序重写，不逐词直译；一段一意，段首 `\ysrc{页}`。
- 数学陈述用陈述句，不加「可以证明」「不难看出」这类底本没有的修饰。

## 术语（开工前冻结，见 work/glossary.tsv）

- `shtuka/shtukas`、`chtouca`、`fourre-tout` 保留原文；首次出现给一句中文解释。
- `excursion operator` → 巡游算子（仓库已定名，见 TERMS.tsv T0632）。
- `cuspidal` → 尖点；`unramified` → 非分歧；`ramified` → 分歧。
- 人名与专名（Langlands、Drinfeld、Grothendieck、Genestier、Arthur、Satake、Hecke、Weil、Harder–Narasimhan）不音译；`Langlands 对应` 中保留一个半角空格。
- 首次出现的英文缩写（GLC、Tannakian）给全称。

## 公式与记号

- 不改公式内容；行内公式超行宽时改 `$$…$$` 显示，编号保持。
- `\on{Bun}_G`、`\Cht`、`H_{\{I\},W}`、`\widehat G`、`\mathbb F_q`、`\mathcal O_X` 原样。
- 定理环境中文名：定理/命题/引理/定义/注；编号 `[section]` 不变。

## 译注

- 只两类：(a) 底本跳步的桥梁；(b) 底本歧义/笔误。每条 ≤ 3 行，带「来源：原文 §x，p.xx」。
- 纯百科补充、人物轶事不进译注（§14 纪念文字例外，不注）。

## 排版

- `ctex` + `fontset=windows`（fandol 不嵌字，禁用）。
- 三遍 xelatex 后 0 error / 0 Overfull / 0 Underfull / 0 Missing character；Overfull 先调行内公式与 `\emergencystretch`，不许改字。
