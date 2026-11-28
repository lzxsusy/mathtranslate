# F09 骨架与卡片分布

底本：Frenkel, *Gauge Theory and Langlands Duality*, Bourbaki 1010, 32 页。页码为 PDF 页。

| 原文 | 主题 | 首卡覆盖 |
|---|---|---|
| 引言 p.1–3 | Weil 三栏、对偶群、S-对偶预告 | 背景 |
| §1 p.3–6 | Langlands 纲领、自守表示、$L$-包 | 背景 |
| §2 p.6–9 | 几何 Langlands、Hecke 特征层 | 背景 |
| §3 p.9–11 | 范畴化版本、Wilson 函子 | 首卡 key point 5 |
| §4 p.11–14 | 4d $\mathcal N=4$、S-对偶 (4.1)、扭化、紧化 | 首卡定义、定理 1 |
| §5 p.14–22 | Hitchin 模空间、镜像 (5.2)、三角 (5.3)、(5.4) | 首卡定义、定理 2；推导卡 |

## 配套推导卡

| id | 内容 |
|---|---|
| `frenkel09/deriv/sdual-to-triangle` | 四步：S-对偶 → 扭化/紧化 → 镜像 (5.2) → $B_{cc}$ 与 (5.4) → 三角下边 |
| §5.4 p.20–22 | 分歧、曲面算子 | 暂未展开 |
| §6.1 p.22–25 | 几何内窥、分数膜 | 首卡 key point 6 的背景 |
| §6.2 p.25–29 | Nahm 极点、Arthur $\mathrm{SL}_2$、DG 叠、6d 起源 | 首卡 key point 6、定理 3 |
| 参考文献 p.30–32 | 57 条 | 不建卡 |

## 后续可拆卡

1. `frenkel09/concept/s-duality-lacing`：S-对偶与 $n_g$。
2. `frenkel09/concept/hitchin-mirror-symmetry`：从扭化到 (5.2)。
3. `frenkel09/concept/nahm-pole-arthur-sl2`：边界条件、Nahm 方程、Arthur $\mathrm{SL}_2$。
4. `frenkel09/concept/six-dimensional-origin`：6d $(0,2)$ 与 $\mathrm{SL}_2(\mathbb Z)$。

首卡先做“总桥”，推导卡拆两步构造；后续拆卡时把首卡相应段落改为摘要并加 `related`。
