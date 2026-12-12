# glc2 —— GLC II（arXiv:2405.03648）资料卡集

本集是工程 **SY02-76（几何 Langlands 猜想 II：Kac–Moody 局部化与 FLE）** 的结构化资料卡，
规范见同目录 `SCHEMA.md`，校验工具 `tools/lint_glc2.py` 与 `tools/check_quotes.py`。

## 1. 底本

- 作者：D. Arinkin, D. Beraldo, L. Chen, J. Faergeman, D. Gaitsgory, K. Lin, S. Raskin, N. Rozenblyum
- 原题：*Proof of the Geometric Langlands Conjecture II: Kac–Moody localization and the FLE*
- 版本：arXiv:2405.03648v3 [math.AG]，448 页
- 译本：`08_source_code/SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE/`
- `quote` 逐字取自底本 PDF 文本层，页码为印刷页（= PDF 页），由 `tools/check_quotes.py` 回查。

## 2. 覆盖范围

本篇是五篇系列第二篇，把第 I 篇的 Langlands 函子 $\mathbf{B}_G$ 与临界水平的
Kac–Moody 局部化焊接起来。核心是临界 FLE（基本局部等价）
$\mathrm{FLE}_{G,\mathrm{crit}}:\mathrm{KL}(G)_{\mathrm{crit}}\xrightarrow{\sim}\mathrm{IndCoh}^*(\mathrm{Op}^{\mathrm{mf}}_{{}^LG})$
与主定理（§20）的交换图表。卡集只覆盖本篇内容，不代替 [CR]、[FF]、[FG2]、[Ra2] 等前置文献。

## 3. 轨道（track）

| 轨道 | 主题 | 对应原文 |
| --- | --- | --- |
| A | 局部输入：几何 Satake、Casselman–Shalika、KL 范畴 | §2–§3 |
| B | opers 与无限型 IndCoh | §4–§5 |
| C | Feigin–Frenkel、临界 FLE、缓增、对偶 | §6–§10 |
| D | 全局化：Whittaker 系数、Poincaré、局部化 | §11–§12、§14–§16 |
| E | 有单位性与局部到整体函子 | §13、附录 §23/§28/§29 |
| F | Hecke 特征性质与主定理 | §17–§20 |

## 4. 文件

```
glc2/
├── SCHEMA.md              字段规范（本集唯一权威）
├── README.md              本文件
├── index.jsonl            索引（lint --build 重建，勿手改）
├── verification.jsonl     核验记录（lint --build 重建）
├── cards/concepts/*.json  资料卡正本
└── tools/                 lint_glc2.py、check_quotes.py
```

## 5. 校验

```bash
PYTHONIOENCODING=utf-8 python tools/lint_glc2.py --build
PYTHONIOENCODING=utf-8 python tools/check_quotes.py
```

要求 `error == 0` 且引文回查全过才能合入。
