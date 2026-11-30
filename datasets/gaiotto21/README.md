# gaiotto21 资料卡集

Davide Gaiotto, *Vertex Algebra constructions for (analytic) Geometric Langlands in genus zero*,
arXiv:2110.02255v2 [hep-th]（2021 年 10 月首次提交，2024 年 10 月第二版），33 页。

- 工程：`08_source_code/SY02-63_亏格零解析几何Langlands的顶点代数构造（Gaiotto）/`
- 译本：中文译注本 27 页（`工程文件/成品/`）
- 本集：30 张 `concept` 卡，按论文 §1–§5 的顺序编排，分 A/B/C 三批生成

## 页码约定

`工程文件/work/pages/p001.txt`–`p033.txt` 由 `fulltext.txt` 按
`===== BOOK PAGE N (PDF N) =====` 拆出。p001 是无页码的题名页，印刷页 1 起于 p002。

- **印刷页 n = PDF 页 n + 1**；卡片 `sources[].pages` 为印刷页，`pdf_pages` 为 PDF 页。
- `anchor` 形如 `工程文件/work/pages/pNNN.txt:Lx-Ly`，由 `tools/cardlib.py` 的 `src()` 自动定位。
- p001 上的引文（摘要、§1 开头）用 `page_note` 说明“印刷页 1 = PDF 页 1（题名页）”。

## 目录

```
gaiotto21/
├── cards/concepts/*.json   30 张卡（权威数据）
├── md/concepts/*.md        渲染出的 Markdown（供阅读/站点）
├── index.jsonl             索引（id/type/track/title/summary/question/pages/...）
├── verification.jsonl      核验记录（status/checked_on/checks/note）
└── tools/                  生成与渲染脚本
```

## 30 张卡

### A 批（导论与形式基础，§1–§2.2）

| # | id | 主题 |
|---|----|------|
| 1 | `analytic-gl-vertex-program` | 解析几何 Langlands 的顶点代数纲领 |
| 2 | `multiplication-kernel` | 乘法核 $K_3$ |
| 3 | `gaudin-hamiltonians` | Gaudin 哈密顿量 |
| 4 | `kernel-intertwining` | 核的三重交织 |
| 5 | `hecke-operators` | Hecke 算子与 oper |
| 6 | `fractional-linear-covariance` | 分式线性协变 |
| 7 | `nonchiral-and-real-kernels` | 非手征核与实核 |
| 8 | `general-weights` | 一般权 |
| 9 | `symplectic-bosons` | 辛玻色子手征代数 |
| 10 | `ns-vertex-operators` | NS 顶点算子 |

### B 批（关联函数、Ramond 扇区与 tri-fundamental，§2.2–§3.1）

| # | id | 主题 |
|---|----|------|
| 11 | `correlation-determinant` | 关联函数与行列式公式 |
| 12 | `classical-solution` | 经典解、零模与 $V_v$ 的模 |
| 13 | `subalgebra-primaries` | 子代数初级与纯向量 |
| 14 | `weighted-powers` | 加权幂顶点算子 |
| 15 | `ramond-vertex-operators` | Ramond 顶点算子 |
| 16 | `ramond-correlators` | Ramond 关联函数与行列式 ansatz |
| 17 | `spectral-flow` | 谱流 |
| 18 | `boundary-conditions` | 边界条件与实核 |
| 19 | `trifundamental-bosons` | Tri-fundamental 辛玻色子 |
| 20 | `parabolic-bundles` | 亏格零关联函数与抛物丛 |

### C 批（Hitchin、oper、显式核与推广，§3.2–§5.1）

| # | id | 主题 |
|---|----|------|
| 21 | `hitchin-hamiltonians` | Gaudin 与量子 Hitchin 哈密顿量 |
| 22 | `ramond-modules` | Tri-fundamental 的 Ramond 模 |
| 23 | `oper-equation` | Oper 方程与极小 Hecke 算子 |
| 24 | `four-point-explicit` | 四点核的显式公式 |
| 25 | `lame-operator` | Lamé 算子 |
| 26 | `so-dual-kernel` | $\mathrm{SO}(2N+1)\subset\mathrm{SO}(2N+2)$ 对偶核 |
| 27 | `brst-reduction` | 非手征 BRST 约化 $SbV/G$ |
| 28 | `sl2-four-algebra` | $V_{\mathfrak{sl}(2),4}$ 与 $T_{\mathfrak{sl}(2),4}$ |
| 29 | `four-point-kernel` | 四点核 $K_4$ 与顶点算子 $V_4$ |
| 30 | `chiral-algebra-generalizations` | $V_{\mathfrak{sl}(2),n}$ 与更一般的推广 |

## 生成与校验

```bash
cd datasets/gaiotto21
python tools/make_cards_1.py     # 重建 A 批
python tools/make_cards_2.py     # 重建 B 批
python tools/make_cards_3.py     # 重建 C 批
python tools/build_index.py
python tools/build_verification.py
python tools/render_md.py

# 全仓库校验（要求 hard=0, warn=0）
cd ../..
python tools/card_spec_check.py --set gaiotto21 --strict
```

## 状态与权利

- 全部卡片 `status: dev`、`verification.status: source-only`，仅据 arXiv 原文与工程译文核对，未做外部复核。
- `rights: rewritten`：卡文为重写，引文为原文逐字短引，用于学术注释。
