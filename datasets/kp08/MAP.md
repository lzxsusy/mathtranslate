# kp08 · 页码地图（印刷页 → 卡片）

由 `tools/gen_map.py` 从卡片 `sources[].pages` 生成；印刷页为底本页眉，
`pdf_pages = pages + 1`（底本 PDF 第 1 页是印刷页 0 的封面）。同一张卡可覆盖多页，表中取最小页。

## §1 Introduction（pp.1–3）

| 印刷页 | 卡片 | 类型 |
|---|---|---|
| p.1 | `kp08/concept/l0-line-bundle` 全纯线丛 L_0 | concept |
| p.1 | `kp08/concept/montonen-olive-duality` Montonen–Olive 对偶 | concept |
| p.1 | `kp08/concept/twisted-d-module` 扭化 D-模 | concept |
| p.2 | `kp08/concept/lacing-number-ng` Lacing 数 n_g | concept |
| p.2 | `kp08/concept/quantum-geometric-langlands` 量子几何朗兰兹对偶（QGL） | concept |
| p.3 | `kp08/concept/twist-parameter-tau` 复化耦合 τ 与扭化参数 q | concept |
| p.3 | `kp08/deriv/mo-parameter-map` Montonen–Olive 对偶在扭化参数与耦合上的映射 | derivation |

## §2 GL-twisted theory at $t=0$（pp.4–5）

| 印刷页 | 卡片 | 类型 |
|---|---|---|
| p.3 | `kp08/concept/gl-twisted-theory` GL-扭化理论 | concept |
| p.4 | `kp08/concept/t-zero-endpoint` t=0 端点 | concept |
| p.5 | `kp08/deriv/localization-partition-function` 配分函数的局部化与 τ 无关性 | derivation |

## §3 Reduction to two dimensions（pp.5–6）

| 印刷页 | 卡片 | 类型 |
|---|---|---|
| p.5 | `kp08/concept/hitchin-moduli-mh` Hitchin 模空间 M_H(G,C) | concept |
| p.5 | `kp08/deriv/reduction-to-hitchin` 从四维 GL-扭化理论约化到 Hitchin 模空间上的 A-模型 | derivation |
| p.6 | `kp08/concept/hyperkahler-structures` 超 Kähler 结构 I、J、K | concept |

## §4 From A-branes to noncommutative B-branes（pp.6–9）

| 印刷页 | 卡片 | 类型 |
|---|---|---|
| p.7 | `kp08/concept/boundary-observables-quantization` 边界可观测量的量子化 | concept |
| p.7 | `kp08/concept/canonical-coisotropic-brane` 典范余各向同性 A-膜（c.c. 膜） | concept |
| p.7 | `kp08/concept/distinguished-coisotropic-brane` 特异余各向同性 A-膜（d.c. 膜） | concept |
| p.7 | `kp08/concept/flat-connections-moduli` 平坦联络模空间 M_flat(G_C,C) | concept |
| p.7 | `kp08/deriv/dc-brane-boundary-algebra` d.c. 膜的边界可观测代数即量子化全纯函数层 | derivation |
| p.8 | `kp08/concept/azumaya-algebra` Azumaya 代数与高秩 d.c. 膜 | concept |
| p.8 | `kp08/concept/derived-morita-equivalence` 导出 Morita 等价 | concept |
| p.10 | `kp08/concept/oper` Oper 与 oper 膜 | concept |

## §5 From noncommutative B-branes to twisted D-modules（pp.10–12）

| 印刷页 | 卡片 | 类型 |
|---|---|---|
| p.10 | `kp08/concept/twisted-cotangent-bundle` 扭化余切丛 A_L(M) | concept |
| p.12 | `kp08/concept/prequantum-k-half` 预量子化修正 K^{1/2} | concept |
| p.12 | `kp08/deriv/quantize-twisted-cotangent` 扭化余切丛的量子化给出 q = −i Im τ | derivation |

## §6.1 Line operators（p.13）

| 印刷页 | 卡片 | 类型 |
|---|---|---|
| p.13 | `kp08/concept/line-operators-t-zero` t=0 处的线算子 | concept |
| p.13 | `kp08/deriv/no-t-hooft-line-operator` t=0 处不存在 't Hooft 型线算子 | derivation |

## §6.2 Surface operators（p.14）

| 印刷页 | 卡片 | 类型 |
|---|---|---|
| p.14 | `kp08/concept/surface-operators` 曲面算子 | concept |

## §6.3 Ramified quantum geometric Langlands（pp.14–16）

| 印刷页 | 卡片 | 类型 |
|---|---|---|
| p.15 | `kp08/concept/parabolic-higgs-moduli` 抛物 Higgs 模空间 M_H(G,C;p_1,…,p_s) | concept |
| p.15 | `kp08/deriv/ramified-surface-operator-map` 曲面算子与分歧量子几何 Langlands 的推导 | derivation |
| p.16 | `kp08/concept/ramified-qgl` 分歧量子几何朗兰兹对偶 | concept |
