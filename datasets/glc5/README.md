# glc5 —— GLC V（arXiv:2409.09856）资料卡集

本集是工程 **SY02-79（几何 Langlands 猜想 V：重数一定理）** 的结构化资料卡，
规范见 `SCHEMA.md`，校验工具 `tools/lint_glc5.py`、`tools/check_quotes.py`、`tools/audit_numbers.py`。

## 1. 底本

- 作者：Dennis Gaitsgory, Sam Raskin
- 原题：*Proof of the geometric Langlands conjecture V: the multiplicity one theorem*
- 版本：arXiv:2409.09856v3（v1 2024-09-15；v3 2026-01-16），62 页
- 译本：`08_source_code/SY02-79_几何Langlands猜想V_重数一定理/`
- `quote` 逐字取自底本 PDF 文本层，页码为印刷页，由 `tools/check_quotes.py` 回查。

## 2. 覆盖范围

本篇是 GLC 五篇证明系列的收尾：在 GLC I–IV 的函子、保守性、可约轨迹等价与 $A_{G,\mathrm{irred}}$ 经典向量丛性基础上，证明不可约轨迹上的单位映射 $\mathcal O\to A_{G,\mathrm{irred}}$ 是同构，从而完成 GLC；并给出重数一定理、非纯内形式 GLC 与算术变体。卡集只覆盖本篇（19 张）。

## 3. 轨道（track）

| 轨道 | 主题 | 对应原文 |
| --- | --- | --- |
| A | 总览、GLC 陈述、换群归约、低亏格 | §0–§3 |
| B | 基本群计算、稳定丛几何 | §4、§7、附录 A |
| C | 核心证明：中心作用、真空 Poincaré、$A_{G,\mathrm{irred}}$、§5.5 | §5–§6 |
| D | 2-Fourier–Mukai 变换、Verdier 对偶、非纯内形式、算术变体 | §8 |

## 4. 校验

```bash
PYTHONIOENCODING=utf-8 python tools/lint_glc5.py --build
PYTHONIOENCODING=utf-8 python tools/check_quotes.py
PYTHONIOENCODING=utf-8 python tools/audit_numbers.py
```

三项均 0 error 才允许入库。
