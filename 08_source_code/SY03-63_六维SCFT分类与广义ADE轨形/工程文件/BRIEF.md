# SY03-63 翻译与译注工作规范（BRIEF）

> 本项目所有角色开工前必须完整读完本文件，再读仓库根的四份上位规范（见 §1）。
> 与 Lead 的口头说明冲突时以本文件为准；与本文件冲突时以上位规范为准。

## 0. 项目概况

- 底本：Heckman–Morrison–Vafa, *On the Classification of 6D SCFTs and Generalized ADE Orbifolds*, JHEP 05 (2014) 028，arXiv:1312.5746，47 页。
- 体例：研究论文。6 节正文 + 3 个附录；大量交换图、Dynkin 型图、表格；公式密集（6D SCFT 的曲线/装饰数据、E-string、blow-up 链）。
- 目标：**中文、结构化、公式无损、带学术译注**的 LaTeX 源码 + 可编译成品 PDF + 语料 + 资料卡。
- 译注要有真内容：讲清「为什么这一步成立」「这个记号在原文献里指什么」「与仓内哪本译本对应」，**禁止空话批注、禁止机翻腔**。

## 1. 上位规范（按顺序读，冲突时上位优先）

1. `04_playbook/01_数学文献翻译纪律.md`（v2.1，数学正确性与来源底线）
2. `MEMORANDUM_01_论证精读与语料生产.md`（七条铁律、七级证据、八道闸门）
3. `04_playbook/23_资料卡制作规范_v1.0`（做卡时必读，交付前跑 lint）
4. `04_playbook/17_仓库理念与上传规范.md` + 仓库根 `COMPLIANCE.md`
5. `01_corpus_zh/数语规范/`（术语与记号：先查这里，再查 nLab/Stacks/EMS，最后落到 A 级原始文献）

## 2. 目录与文件（本项目根目录）

```
SY03-63_六维SCFT分类与广义ADE轨形/
  投稿信息.md             ← 已由 Lead 建好
  底本/                   底本 PDF（只读，不改）
  源码_原文/              arXiv e-print 解包的原始 LaTeX（只读；onezeroFINALv3.tex 是主文件）
  工程文件/               BRIEF（本文件）、通读笔记、疑点清单、拆片计划、逐章报告、校对记录
  源码/                   ← 要产出的中文 LaTeX 工程
    main.tex              Lead 维护（导言区、标题页、\input 全部 chunk）
    sections/chunk_NN.tex 各角色按分片写，一个分片一个文件
    figures/              从原 PDF 300 dpi 裁切/重画的图
  成品/                   编译出的中译注本 PDF
  资料卡/                 项目内导读卡（md）
```

## 3. 工作流（阶段顺序不可跳）

| 阶段 | 负责 | 产出 | 闸门 |
|---|---|---|---|
| P0 拆片 | 考据员 | 逐页 PNG（150 dpi）、逐页文字层、图清单、`chunk_NN.md` 任务卡、拆片计划 | 页数、图数、公式编号区间与原文一致 |
| P1 通读 | 综述员 + 推导员 | `工程文件/通读笔记.md`、`工程文件/疑点清单.md` | 疑点「未解」= 0 才准开译 |
| P2 译注 | 综述员 + 推导员（按 chunk 分工） | `源码/sections/chunk_NN.tex` | 每片自检表（公式数、图数、术语一致） |
| P3 合并编译 | 制图员（Lead 复核） | `源码/main.tex` 完整、`成品/*.pdf` | 编译 0 error、图无缺、编号连续 |
| P4 校对 | 校对员 | `工程文件/校对勘误表.tsv`（只报不改） | 逐章抽查 ≥ 30% 段落，数学错误单独标 |
| P5 回改 | 综述员/推导员 | 按勘误表修订 chunk | 勘误表全部「已处理/已驳回+理由」 |
| P6 入库与资料卡 | 资料卡员 | 语料、术语表、资料卡、索引、登记 | `tools/card_spec_check.py` 通过、`_meta/stats.json` 重算 |

## 4. 翻译写法（硬性）

- 只写片段：不加 `\documentclass`/`\begin{document}`/`\usepackage`/`\title`；编号自动生成，**不写编号**。
- 不用 `\label`/`\ref`/`\cite`：引用一律手写纯文本「式 (3.7)」「图 2」「文献 [12]」。
- 公式：用 `\tag{...}` 保留原文编号；上下标、希腊字母、指标顺序逐字符核对，**以页图为准，文字层不可靠**。
- 术语：6D SCFT 术语表以 `01_corpus_zh/数语规范/` 与仓内 SY03 系列既有译法为准（tensor branch / Higgs branch / E-string / blow-up / base / fiber / decoration / non-Higgsable cluster 等），新造译法要写进 `工程文件/术语表.md` 并注明依据。
- 图：能用 TikZ 重画的优先重画；位图从底本 300 dpi 裁出放 `figures/`，**不得改图内容**。
- 译注：写 `% [译注：...]`，每条必须有依据（仓内既有译文 / nLab / Stacks / 原始文献），无依据的写 `% [译注（无外部依据）：...]`。

## 5. 纪律（红线）

- 不改别人的 `chunk_*.tex`、不改 `main.tex`、不并行跑 `xelatex`（Lead 统一编译）。
- 不删底本、不改 `源码_原文/`。
- 不编造文献、不编造页码、不编造定理编号；不确定就写进疑点清单。
- 任何「已完成」的结论都要附可核验证据（文件路径 + 行号/页号 + 计数）。

## 6. 交付与入库（P6 细则）

1. `源码/` 可重建：进 `源码/` 跑 `xelatex main.tex` 三遍出 PDF。
2. `成品/SY03-63_六维SCFT分类与广义ADE轨形_中译注本.pdf`。
3. `01_corpus_zh/` 的 `zh_paragraphs.jsonl` 增补本项目段落（按既有脚本 `tools/build_src_corpus.py` 的口径）。
4. `datasets/sy0363/`：8–12 张卡（concept 为主，可含 1–2 张 derivation），照 `datasets/sy0117/` 的目录结构；卡必须过 `tools/card_spec_check.py`，`verification.jsonl` 记录每张卡的核验方式。
5. `03_translations_meta/SY03-63/投稿信息.md`（与项目内的同名文件一致）。
6. `RELEASE_REGISTER.csv` 增行；`_meta/stats.json` 由 `python make_stats.py --write` 重算。
