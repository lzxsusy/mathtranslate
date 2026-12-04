---
license: cc0-1.0
language:
  - zh
  - fr
tags:
  - mathematics
  - langlands-program
  - fundamental-lemma
  - endoscopy
  - hitchin-fibration
  - formalization
task_categories:
  - text-generation
  - question-answering
pretty_name: 数译·Ngô 李代数基本引理资料卡
---

# ngo08：Ngô《李代数基本引理》资料卡

来源：Ngô Bảo Châu, *Le lemme fondamental pour les algèbres de Lie*,
arXiv:0801.0446v3 [math.AG], 2 May 2008；197 页 PDF，正文原书页 1–192，参考文献 p193–194。
中译与译注见 `08_source_code/SY02-85_Ngo_李代数基本引理/`。

## 范围与口径

- 本集只覆盖该论文，不把讲义、综述或作者后续工作混入。
- 卡是中文重写（`rights = rewritten`），不是原文翻译；逐字引文只放在 `sources[].quote`。
- 页码一律用**原书印刷页**；`anchor` 指向 `工程文件/work/pages/pNNN.txt` 的行范围。
- 物理/数学陈述分开：论文是证明，不是“期望”；卡中不得把未证情形写成已证。
- 术语以 `08_source_code/SY02-85.../工程文件/work/glossary.tsv` 与
  `01_corpus_zh/数语规范/TERMS.tsv` 为准；`Hitchin`/`Néron`/`Kostant`/`Chevalley`/`Springer` 等保留原文。

## 卡片

目标 **30 张**（`concept` 30 张），覆盖论文 §1–§8 与引言：

- A 批 10 张：基本引理、非标准基本引理、稳定共轭、κ-轨道积分、内窥数据/群、转移因子、判别式、Kostant 截面、Chevalley 态射。
- B 批 10 张：仿射 Grassmann 形、仿射 Springer 纤维、正则中心化子、Hitchin 纤维化、cameral 覆盖、Néron 模型、δ 不变量、乘积公式、支撑定理、几何稳定化。
- C 批 10 张：点数计数、κ-加权计数、稳定轨道积分、各向异性开集/计数、SL(2) 计算、配对群、Waldspurger 猜想、连通分支群、正则半单。

卡片文件在 `cards/concepts/`；`index.jsonl` 由 `tools/build_index.py` 生成，
`related` 只指向本集已存在的 id；`md/index.md` 是可读索引。

- 每张卡带原书页码、逐字法文引文、`pages/pNNN.txt` 锚点与中文对读。
- `verification.jsonl` 记录每卡的 `source-only` 核验状态。
- 数学陈述与证明状态分开；论文没有的编号不自造。

## 校验

```bash
python tools/card_spec_check.py --set ngo08 --strict
```

`verification.status = source-only` 表示只据论文原文与工程译注核对，未做外部 nLab/文献复核。

## 许可

我们自己的卡片文字与元数据以 **CC0 1.0** 放弃权利；原文逐字引文仍属原作者/出版方，仅作引用。
