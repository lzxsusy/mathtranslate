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
  - expert-annotated
  - formalization
task_categories:
  - text-generation
  - question-answering
pretty_name: 数译·Ngô 李代数基本引理资料卡（v0.1）
---

# 数译·Ngô《李代数基本引理》资料卡（v0.1）

这是 30 张中文概念卡，覆盖 Ngô Bảo Châu 2008 年证明“基本引理”的原始长文
*Le lemme fondamental pour les algèbres de Lie*（arXiv:0801.0446v3）。
每张卡带原书印刷页、逐字法文引文、`pages/pNNN.txt` 行锚点、中文重写与常见误读。

## 这不是什么

- 不是论文全文翻译：译文在仓库 `08_source_code/SY02-85_Ngo_李代数基本引理/`，本集只放卡。
- 不是“几何 Langlands 已证”的宣传：Ngô 证的是算术侧的基本引理，不是 GLC 主定理。
- 不是 30 张“逐字引文卡”的完整语料：`quote` 是短引文，长论证用中文重写；需要回源时按 `anchor` 查原文页。

## 数量

| 批次 | 张数 | 覆盖 |
|---|---:|---|
| A 基础 | 10 | §1–§2：基本引理、稳定共轭、κ-轨道积分、内窥数据/群、转移因子、判别式、Kostant 截面、Chevalley 态射 |
| B 几何 | 10 | §3–§4：仿射 Grassmann 形、仿射 Springer 纤维、正则中心化子、Hitchin 纤维化、cameral 覆盖、Néron 模型、δ 不变量、乘积公式、支撑定理、几何稳定化 |
| C 计数 | 10 | §5–§8：点数计数、κ-加权计数、稳定轨道积分、各向异性开集/计数、SL(2) 计算、配对群、Waldspurger 猜想、连通分支群、正则半单 |
| **合计** | **30** | 全部 `concept`，`status=dev`，`source-only` |

## 文件

```text
README.md
LICENSE
CITATION.cff
dataset_infos.json
data/cards.jsonl          # 30 张卡的完整 JSON
data/index.jsonl          # 轻量索引（id/title/pages/path）
data/verification.jsonl   # 逐卡 source-only 核验记录
data/glossary.tsv         # 221 条法—英—中术语
data/source_info.md       # 底本、权利、页映射、编译信息
```

## 卡片字段

每张卡含：

- `id`（`ngo08/concept/<slug>`）、`type`、`track`、`title`、`aliases`
- `summary`、`question`、`definition.text/notation`
- `key_points`（5–7 条）、`formulas`
- `theorems[]`：原文编号/陈述/`proof.status`（`complete`/`sketch`/`cited`/`none`）/`gap_note`
- `pitfalls`（3–5 条）
- `sources[]`：`book`、`section`、`pages`（原书印刷页）、`quote`（逐字法文）、`quote_zh`、`anchor`（`pages/pNNN.txt:Lx-Ly`）
- `related[]`（本集内真实交叉链接）
- `rights=rewritten`、`status=dev`、`verification.status=source-only`

## 页映射

- `工程文件/work/pages/pNNN.txt` 的 `NNN` = 原书印刷页（`p001` = 原书 p1；`p197` = 原书 p197）。
- `sources[].pages` 用原书印刷页；中译 PDF 页与原书不对应，引用时以原书页 + 中译节号为准。
- 卡片 `anchor` 指向原书页文本，不是中译 PDF 页。

## 校验

```bash
python tools/card_spec_check.py --set ngo08 --strict
# cards=30 hard_cards=0 warn_cards=0
```

`verification.status = source-only`：只据 arXiv 法文原文与工程译注核对，未做外部 nLab/文献复核。
`quote` 有少量排版归一化（连字符断行、上下标压平、弯/直引号），内容逐字；需要绝对字符级引用时按 `anchor` 回源。

## 许可

我们自己的卡片文字、索引与术语表以 **CC0 1.0** 放弃权利；原文短引文仍属原作者/出版方，仅作引用。
译文与译注见仓库，按 L2 公开·受限（可撤下）处理。

## 引用

```bibtex
@misc{shuyi_ngo08_2026,
  title  = {数译·Ngô《李代数基本引理》资料卡（v0.1）},
  author = {数译项目组},
  year   = {2026},
  note   = {30 concept cards, CC0-1.0},
  url    = {https://github.com/lzxsusy/mathtranslate}
}
```

底本：

```bibtex
@article{Ngo2008,
  author  = {Ng{\^o}, B{\^a}o Ch{\^a}u},
  title   = {Le lemme fondamental pour les alg\`ebres de Lie},
  journal = {arXiv:0801.0446v3 [math.AG]},
  year    = {2008}
}
```
