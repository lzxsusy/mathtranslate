# ags · 凝聚层的奇异支撑资料卡

D. Arinkin、D. Gaitsgory《Singular support of coherent sheaves and the geometric Langlands conjecture》
（arXiv:1201.6343v4，158 页）的**结构化资料卡**：一卡一个可独立核验的数学单元，
覆盖全文的奇异支撑理论（§2–§9）与几何 Langlands 应用（§10–§13）、附录 A–H 的工具。

- 底本：`Arinkin-Gaitsgory_Singular_support_of_coherent_sheaves.pdf`（不入库）
- 译本：`08_source_code/SY02-50_凝聚层的奇异支撑与几何Langlands猜想/`
- 卡片规范：[`SCHEMA.md`](SCHEMA.md)（沿用 [`04_playbook/23_资料卡制作规范_v1.md`](../../04_playbook/23_资料卡制作规范_v1.md) v1.0）
- 总表：[`taxonomy.md`](taxonomy.md)　索引：[`index.jsonl`](index.jsonl)　核验台账：[`verification.jsonl`](verification.jsonl)

## 目录

```
cards/concepts/*.json      概念卡（定义、构造、猜想）
cards/derivations/*.json   推导卡（多步推导链，steps[] 逐步给 why）
cards/corrections/*.json   勘误卡（底本笔误、记号混淆）
index.jsonl                轻量索引：id / track / title / summary / path
verification.jsonl         核验台账（一行一卡）
taxonomy.md                按 track 的总表
md/                        逐卡渲染版（concepts / derivations / corrections）
```

## 轨道

| track | 主题 | 对应底本 |
| --- | --- | --- |
| A | 奇异支撑与奇点概形 | §2、§4 |
| B | 范畴中的支撑（三角 / DG） | §3、附录 C |
| C | 归纳凝聚层与 $\IndCoh_Y(Z)$ | §4、§7 |
| D | 整体完全交与 Koszul 对偶 | §5、§9 |
| E | 逐点进路 | §6 |
| F | 叠上的奇异支撑 | §8 |
| G | $\LocSys_G$ 与整体幂零锥 | §10、§11 |
| H | 几何 Langlands 猜想与相容性 | §12、§13 |
| I | 附录工具（群作用、形变理论、$\mathrm{E}_2$、Hochschild） | 附录 A–H |

## 规模

34 张卡：概念 26、推导 5、勘误 3。按轨道 A 5、B 4、C 4、D 3、E 1、F 1、G 3、H 5、I 8。

## 状态

全部卡片 `status: dev`：已逐句对齐底本原文（`sources.quote` 为底本英文原句、`anchor` 指向译本行号），
通过 `card_spec_check.py --set ags --strict`；尚未人工复核，故不升 `reviewed`。
`verification.jsonl` 逐卡记 `source-only`，不声称「已由外部确认」。

## 校验

```bash
python tools/card_spec_check.py --set ags --strict
python tools/ds_lint.py
python tools/entry_lint.py
```
