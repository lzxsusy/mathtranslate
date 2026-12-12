# sy0363 资料卡：Heckman–Morrison–Vafa《六维 SCFT 的分类与广义 ADE 轨形》

> 语言：中文。底本：Jonathan J. Heckman, David R. Morrison, Cumrun Vafa,
> *On the Classification of 6D SCFTs and Generalized ADE Orbifolds*,
> arXiv:1312.5746v3，JHEP 05 (2014) 028，47 页。
> 中译注本：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/`。
> 本数据集只发布改写后的卡片，不发布原文、译文全文或 PDF。

## 1. 规模

- **12 张卡**：10 张概念卡 + 1 张猜想卡 + 1 张推导卡。
- 每张卡带原文页码（印刷页 + PDF 页）、逐字英文引文、caveat（`pitfalls` 或 `gaps`）。
- 覆盖：F-理论六维极限、C²/Γ 轨形端点、广义 ADE 刚性族、E-弦、不可希格斯化簇（NHC）、
  吹胀链、邻接矩阵正定判据、装饰/调节、张量分支与希格斯分支、粘合条件、完备性猜想、
  13131 吹落复算。

## 2. 文件

```
datasets/sy0363/
├── cards/concepts/*.json        # 10 张概念卡
├── cards/conjectures/*.json     # 1 张猜想卡
├── cards/derivations/*.json     # 1 张推导卡
├── index.jsonl                  # 逐卡摘要索引
├── verification.jsonl           # 核验台账（每条 = 校验方式 + 结论）
├── md/*.md                      # 人读渲染（与卡同步）
├── taxonomy.md                  # 按节分类
├── MAP.md                       # 卡片地图（节 / 页码 / 锚点）
├── SCHEMA.md                    # 字段规范
├── README.md
├── workflow/PRODUCTION.md       # 生产流程与证据链
└── tools/
    ├── cards_concepts.py        # 卡 1–4 数据
    ├── cards_concepts2.py       # 卡 5–8 数据
    ├── cards_concepts3.py       # 卡 9–12 数据
    └── make_cards.py            # 校验与生成
```

## 3. 复跑

```bash
cd datasets/sy0363/tools
python make_cards.py             # 生成 cards/、md/、index、verification、taxonomy、MAP
python make_cards.py --check     # 只自检
cd <仓库根>
python tools/card_spec_check.py --set sy0363 --strict   # 仓库规范 lint（目标：hard=0、warn=0）
```

## 4. 页码与引文口径

- 底本 PDF p.1 为封面/摘要，页脚从 PDF p.3 起印 “2”，故 **印刷页 = PDF 页 − 1**。
- 卡的 `sources.pages` 一律为**印刷页**，`pdf_pages` 另列 PDF 页，并带 `page_note` 说明偏移。
- `quote` 取自底本 PDF 文字层，只把连字 `ﬁ`/`ﬂ` 还原为 `fi`/`fl`，其余逐字；
  公式细节写进 `formulas`，不塞进引文。

## 5. 权利与核验

- `rights: "rewritten"`：定义、解释与批注均为据底本重写，不复制原文或译文长句；
  单处引文仅为核验用短句。
- `verification.status: "source-verified"`：每卡至少核过「原文页码 + 逐字引文 + 数学内容」；
  推导卡的数值另由 numpy 独立复算（见 `workflow/PRODUCTION.md`）。
- `status: "dev"`：已完成 E1（底本 PDF/原文 LaTeX）核对，但未走 `11_card_audit/` 的双盲外部审计，
  故不标 `reviewed`/`published`。

## 6. 与底本的关系

- 术语以 `08_source_code/SY03-63_.../工程文件/术语表.md` 为准；与 `01_corpus_zh/数语规范/`
  的差异见该表「冲突清单」。
- 卡片不替代工程内的通读笔记、疑点清单与校对记录；凡“原文如此”的异常，卡内以 caveat 标注并指向疑点编号。
