# 引文与页锚核验（SY02-59）

- 卡片数：36
- 逐字引文：sources=36，ok=36，bad=0（全部命中底本文字层）
- 页锚：36/36 与 `\srcpage` 窗口一致
- 结构：card_spec_check --set sy0259 --strict → cards=36 hard_cards=0 warn_cards=0 strict=True
- 术语：term_align 124 条，0 冲突；check_terms 缺 0、违例 0
- 编译：xelatex 3 pass，0 error / 0 Overfull / 0 Missing character
- 结论：通过
