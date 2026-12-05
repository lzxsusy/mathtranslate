# hit06 —— SY02-92《G2 谱曲线与 Langlands 对偶》资料卡集

底本：N. J. Hitchin, *Langlands duality and G₂ spectral curves*, arXiv:math/0611524v1 [math.AG], 2006-11-17，33 页。
对应译注工程：`08_source_code/SY02-92_G2谱曲线与Langlands对偶（Hitchin）/`。

**30 张卡：24 张概念卡 + 6 张推导卡**，覆盖底本 §2–§6 的主线（§1 引言不单独出卡，其内容散入各卡）。
每张卡都锚回正文 `源码/chunks/ch-*.tex` 的具体行，并附一条逐字英文引文，页码用底本页脚号（1–33，与 PDF 页号偏移 0）。

## 30 秒入口

1. 想快速看懂「这篇在干什么」：读 `concept/spectral-curve` → `concept/fq-involution` → `deriv/cubic-invariance`。
2. 想跟一条完整的推导：`deriv/spectral-curve-exact-sequence`（§2.1）→ `deriv/prym-norm-map`（§2.2）→ `deriv/sp-so-spectral-correspondence`（§4.3）→ `deriv/g2-two-coverings`（§5.4）→ `deriv/cameral-quotient`（§6.2–6.3）→ `deriv/cubic-invariance`（§6.5）。
3. 想查某个术语怎么译：`terms.tsv`（136 条，与正文《术语表》完全一致）。

## 轨道表

| 节 | 主题 | 概念卡 | 推导卡 |
| --- | --- | --- | --- |
| §2 | 一般线性群：Higgs 丛、谱曲线、对偶阿贝尔簇 | 7 | 0 |
| §2.1 | 谱曲线正合列 (1) | 0 | 1 |
| §2.2 | Prym 簇与 Norm 映射 | 3 | 1 |
| §3 | Sp(2m) 的谱曲线 | 1 | 0 |
| §4.1 | SO(2m+1) 的谱曲线 | 1 | 0 |
| §4.2 | SO(2m+1) 的重构丛 | 1 | 0 |
| §4.3 | Sp/SO 对偶与 Thaddeus 更正 | 1 | 1 |
| §5.1 | G₂ 与七维三形式 | 1 | 0 |
| §5.3 | G₂ 谱曲线 | 1 | 0 |
| §5.4 | 中间曲线与两条覆盖 | 1 | 1 |
| §5.5 | 定理 2：G₂ Higgs 丛的构造 | 1 | 0 |
| §5.6 | 两个 Prym 之交 | 1 | 0 |
| §6.2 | cameral 曲线 W | 1 | 0 |
| §6.2–6.3 | 由 W 的商得到 S 与 S∨ | 0 | 1 |
| §6.4 | D₆ 作用与切空间 | 1 | 0 |
| §6.5 | 对合、三次形式、特殊 Kähler | 3 | 0 |
| §6.5 | 三次形式的不变性 | 0 | 1 |

## 口径（与通用规范一致的几条，重要）

- **页**：`sources[].pages` 是底本页脚号（= PDF 页号，偏移 0）。本集所有卡的 `pages` 都是整数列表。
- **引文**：`sources[].quote` 是逐字英文，能在 `工程文件/work/底本_full.txt` 里逐字找到（空白归一化后子串匹配）。不做任何「意译引文」。
- **锚点**：`sources[].anchor` 形如
  `08_source_code/SY02-92_G2谱曲线与Langlands对偶（Hitchin）/源码/chunks/ch-2.tex:L15-L19`，
  行号落在该卡 `pages` 所对应页的 `\ysrc{}` 页界之内；页界跨文件时（第 2、5、14 页）允许锚在相邻 chunk。
- **状态**：全部 `status: dev`、`rights: rewritten`（中文表述为重写，公式与编号沿用原文）。
- **不作主张**：卡片只复述底本已有的内容；底本的笔误在卡里如实标注（见 `NOTES.md`），不静默改正。

## 校验

```bash
# 1) 规范校验（仓库根执行）
python tools/card_spec_check.py --set hit06 --strict        # 期望 0 hard error
# 2) 引文逐字命中 + 锚点页界
python datasets/hit06/tools/check_quotes.py --pdf-text "08_source_code/SY02-92_G2谱曲线与Langlands对偶（Hitchin）/工程文件/work/底本_full.txt"
# 3) 索引与页表
python datasets/hit06/tools/gen_index.py --check
python datasets/hit06/tools/gen_map.py --check
```

## 目录

```
datasets/hit06/
├── README.md            本文件
├── NOTES.md             选卡逻辑、与正文的对应、待核项
├── SCHEMA.md            本集字段口径（在通用规范之上的补充）
├── MAP.md               页→卡 / 节→卡（脚本生成）
├── terms.tsv            136 条术语（英文 / 中文 / 说明）
├── index.jsonl          30 行，与卡数一致
├── cards/
│   ├── concepts/        24 张
│   └── derivations/     6 张
└── tools/
    ├── check_quotes.py  引文与锚点校验（按 ===== PDF PAGE n ===== 分页）
    ├── gen_index.py     由 cards/ 重建 index.jsonl
    └── gen_map.py       由 index.jsonl 重建 MAP.md
```

## 限制

- 只覆盖底本正文；参考文献 [1]–[25]、致谢、落款不出卡。
- 底本无图（逐页核查 `get_images()==0`、`get_drawings()` 为空），故没有「图卡」。
- 卡片与正文的一致性只保证到「页码 + 引文 + 行号」这一层；正文若日后增删行，需重跑 `make_cards.py` 与 `check_quotes.py`。
