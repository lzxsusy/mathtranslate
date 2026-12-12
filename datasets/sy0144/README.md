# sy0144 · Raskin《W-代数与 Whittaker 范畴》资料卡集

底本：Sam Raskin, *W-algebras and Whittaker categories*, arXiv:1611.04937v1（2016-11-15），96 页。
中译注本：`08_source_code/SY02-144_W代数与Whittaker范畴（Raskin）/`。

本集共 20 张卡：16 张 `concept`（覆盖 §1–§7 的主线定义与定理）+ 2 张 `derivation`（有限 Skryabin 的证明、从青春期构造推出不变量=余不变量）+ 2 张 `correction`（底本两处笔误）。

## 口径

- **页码**：`pages` 取底本 PDF 页序 = 印刷页眉页码（偏移 0）。每张卡的 `pages` 覆盖该卡自己的定义/陈述；证明在别页时写进 `theorems[].source`。
- **引文**：`quote` 为英文原文逐字，取自 arXiv v1 的 PDF 文本层并与 TeX 源（`Whit.tex` / `appendices.tex`）对校；只截取不含复杂公式的完整句段，避免文本层把上下标压平造成的失真。
- **锚点**：`anchor` 指向中译注本 `源码/chunks/cNN.tex` 的行区间；由 `tools/make_cards.py` 按 `\label` 自动定位，可机械复现。没有 `\label` 的小节用中文关键词定位。
- **层级**：底本定理/引理/命题/推论/注的层级不升不降；卡片的 `theorems[].name` 用编译后的编号（如「定理 2.1.1」），与译文一致。
- **术语**：与工程 `工程文件/work/glossary.tsv` 一致；`W-algebra`→W-代数、`adolescent`→青春期、`baby`→婴儿、`invariants/coinvariants`→不变量/余不变量、`level`→水平。
- **状态**：`reviewed` = 已逐条对过底本 PDF 页与 TeX 源（E1）；`dev` = 已对源但未做第二轮人工复核。本集当前全部为 `reviewed` 或 `dev`，无 `published`。

## 文件

```
sy0144/
  README.md            本文件
  SCHEMA.md            字段与校验口径
  MAP.md               原文页码 → 卡片 → 论证位置
  cards/concepts/*.json
  cards/derivations/*.json
  cards/corrections/*.json
  index.jsonl          由 tools/gen_index.py 生成
  verification.jsonl   由 tools/gen_index.py 生成
  tools/make_cards.py  卡片源数据（唯一真源），生成 cards/*.json
  tools/gen_index.py   生成 index.jsonl 与 verification.jsonl
  tools/make_map.py    生成 MAP.md
```

## 校验

```bash
python tools/card_spec_check.py --set sy0144 --strict
python datasets/sy0144/tools/gen_index.py --check
python datasets/sy0144/tools/make_map.py --check
```

新卡或返工必须 `--strict` 且 hard=0；`index.jsonl` 与卡片必须一致。
