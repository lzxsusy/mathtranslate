# glc3 —— GLC III（arXiv:2409.07051）资料卡集

本集是工程 **SY02-77（几何 Langlands 猜想 III：与抛物诱导的相容性）** 的结构化资料卡，
规范见同目录 `SCHEMA.md`，校验工具 `tools/lint_glc3.py` 与 `tools/check_quotes.py`。

## 1. 底本

- 作者：Justin Campbell, Lin Chen, Dennis Gaitsgory, Sam Raskin
- 原题：*Proof of the Geometric Langlands Conjecture III: Compatibility with Parabolic Induction*
- 版本：arXiv:2409.07051v1 [math.AG]，330 页（2024-09-11）
- 译本：`08_source_code/SY02-77_几何Langlands猜想III_抛物诱导相容性/`
- `quote` 逐字取自底本 PDF 文本层（`工程文件/work/pdftext/pNNN.txt`），页码为印刷页（= PDF 页），由 `tools/check_quotes.py` 回查。

## 2. 覆盖范围

本篇是五篇系列第三篇。它把第 II 篇的临界 FLE 与 Jacquet 函子焊接起来，从而证明
Langlands 函子 $\mathbf{B}_G$ 与 Eisenstein 级数、常数项相容；在“GLC 对真 Levi 子群成立”
的归纳假设下推出 $\mathbf{B}_G$ 在 Eisenstein 生成子范畴上的等价（定理 17.1.2）。
卡集只覆盖本篇内容，不代替 [GLC1]、[GLC2]、[FR]、[Ga4]、[Ga5] 等前置文献。

## 3. 轨道（track）

| 轨道 | 主题 | 对应原文 |
| --- | --- | --- |
| A | 局部半无限范畴（几何侧与谱侧） | §1–§2 |
| B | Kac–Moody 模的 Jacquet/Wakimoto 函子 | §3–§4 |
| C | 临界 FLE 与 Jacquet 的相容性及其证明 | §5–§7 |
| D | 几何侧全局函子 | §8–§11 |
| E | 谱侧全局函子 | §12–§13 |
| F | Langlands 函子与主定理 | §14–§17 |

## 4. 文件

```
glc3/
├── SCHEMA.md              字段规范（本集唯一权威）
├── README.md              本文件
├── index.jsonl            索引（lint --build 重建，勿手改）
├── verification.jsonl     核验记录（lint --build 重建）
├── cards/concepts/*.json  资料卡正本
└── tools/                 lint_glc3.py、check_quotes.py
```

## 5. 校验

```bash
PYTHONIOENCODING=utf-8 python tools/lint_glc3.py --build
PYTHONIOENCODING=utf-8 python tools/check_quotes.py
```

要求 `error == 0` 且引文回查全过才能合入。
