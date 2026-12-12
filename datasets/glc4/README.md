# glc4 —— GLC IV（arXiv:2409.08670）资料卡集

本集是工程 **SY02-78（几何 Langlands 猜想 IV：伴随性）** 的结构化资料卡，
规范见 `SCHEMA.md`，校验工具 `tools/lint_glc4.py`、`tools/check_quotes.py`、`tools/audit_numbers.py`。

## 1. 底本

- 作者：D. Arinkin, D. Beraldo, L. Chen, J. Faergeman, D. Gaitsgory, K. Lin, S. Raskin, N. Rozenblyum
- 原题：*Proof of the Geometric Langlands Conjecture IV: Ambidexterity*
- 版本：arXiv:2409.08670，64 页
- 译本：`08_source_code/SY02-78_几何Langlands猜想IV_伴随性/`
- `quote` 逐字取自底本 PDF 文本层，页码为印刷页，由 `tools/check_quotes.py` 回查。

## 2. 覆盖范围

本篇完成 de Rham 情形 GLC 证明的最后几步：Langlands 函子在尖点范畴上双伴随；把 GLC 归约到不可约局部系统叠上经典带联络向量丛；证明 GLC 等价于一般 oper 结构空间的 contractibility；并用 [BKS] 对经典群推出 GLC。卡集只覆盖本篇。

## 3. 轨道（track）

| 轨道 | 主题 | 对应原文 |
| --- | --- | --- |
| A | Langlands 函子与左伴随 | §1–§3 |
| B | 右伴随与不可约部分 | §4–§5 |
| C | 证明 I：up/down opers、ind/oblv | §6–§7 |
| D | 证明 II：Ran 嵌入与相对版本 | §8–§9 |

## 4. 校验

```bash
PYTHONIOENCODING=utf-8 python tools/lint_glc4.py --build
PYTHONIOENCODING=utf-8 python tools/check_quotes.py
PYTHONIOENCODING=utf-8 python tools/audit_numbers.py
```

三项均 0 error 才允许入库。
