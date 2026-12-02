# cards-ch02 报告：第 2 章（原书 p.53–156）

- 范围：2.1–2.9；原文块 `02-01`…`02-15`；译文对照 `源码/chapters/02-*.tex`（只作行文参考，定义以原文为准）。
- 产出：**14 张 concept + 6 张 statement**，写入 `资料卡/cards/concepts/`、`资料卡/cards/statements/`。
- 校验：20/20 可 `json.load`、UTF-8 无 BOM；`quote` 全部由脚本从 chunk 逐字切片（非手抄），`工程文件/tools/check_cards.py` 反查 `bd_src/p{PDF}.txt` 全部命中；全库输出 `cards=36 errs=0 warns=0`；`pages` 为原书印刷页、`pdf_pages=pages+2`；`status="未复核"`、`rights="rewritten"`。

## concept 卡（14）

| id | 页 | 一句话 |
| --- | --- | --- |
| `SY02-81.concept.d-x-scheme` | 80 | 带沿 $X$ 的平坦（可积）联络的 $X$-概形；交换 $\mathcal{D}_X$-代数几何化，“微分方程的解”成为 $\mathcal{D}_X$-代数的点（2.3.1；兼收 0.2）。 |
| `SY02-81.concept.ind-d-scheme` | 89 | 严格 ind-概形（闭嵌入的正向极限）在 $\mathcal{D}$-模世界的版本；水平截面空间 $\mathrm{Spf}\langle R\rangle$ 一般为 ind-仿射 ind-概形，$X$ 紧时才退化为概形。 |
| `SY02-81.concept.horizontal-section-space` | 90 | 函子 $F\mapsto\operatorname{Hom}(R,F\otimes\mathcal{O}_X)$ 由拓扑代数 $\langle R\rangle$ 表示，$\mathrm{Spf}\langle R\rangle$ 是 $X$ 上 $R$ 的平坦截面空间（一般是 ind-仿射 ind-概形）。 |
| `SY02-81.concept.de-rham-complex` | 134 | $DR_X(N)$（次数 $[0,1]$，$H^1=h(N)$）；相对版本 $DR_{Y/X}$ 满足 $DR_X(DR_{Y/X})=DR_Y$，另有绝对 de Rham DG 代数 $DR_{\mathcal{D}}$（$\omega_X[-\dim X]$ 的预解）。 |
| `SY02-81.concept.lie-star-algebra` | 96 | $\mathcal{D}$-模版本的 Lie 代数：括号是 $*$-配对（沿对角线分布的微分算子），使 $h(L)$ 成为 Lie 代数，是 Tate 扩张与特征类的载体。 |
| `SY02-81.concept.lie-star-algebroid` | 108 | 带 anchor 的 Lie$^*$ 代数，$h(L)$ 以水平导子作用在 $\mathcal{O}_Y$ 上；是通常 Lie 代数胚的复合张量版本，$E(V)$ 是其基本例子。 |
| `SY02-81.concept.coisson-algebra` | 113 | 交换 $\mathcal{D}_X$-代数带满足 Leibniz 规则的 Lie$^*$ 括号；几何上对应 $\Omega_Y$ 上的 Lie$^*$ 代数胚结构。 |
| `SY02-81.concept.picard-groupoid` | 101 | 对象与态射都可逆的张量群胚；组织 Lie$^*$ 代数的 $\omega_X$-扩张（$P(L)$）与 Lie$^*$ 代数胚的 $\mathcal{O}_Y$-扩张（$P^{cl}(L)$）。 |
| `SY02-81.concept.torsor` | 131 | 群（或群胚/群形式概形）单传递作用的空间；书中三处：$Tate(V)$ 是 $P^{cl}(\Theta_Y)$-torsor、$Y\to X$ 是 $K$-torsor、弱等变 Tate 结构的 torsor。 |
| `SY02-81.concept.tate-extension` | 120 | 对配对 $\langle\ \rangle:V\otimes V'\to\omega_X$ 的典范中心扩张 $0\to\omega_X\to G^{\flat}\to G_{\mathrm{Lie}}\to0$；通常迹/行列式扩张在 $\mathcal{D}$-模世界的替身。 |
| `SY02-81.concept.tate-structure` | 130 | 把 $E(V)$ 扩张为 $E(V)^{\flat}$ 并使竖直部分等同于 $\mathfrak{gl}(V)^{\flat}$ 的数据；存在性是上同调障碍 $ch^D_1$，并对应 cdo 代数。 |
| `SY02-81.concept.characteristic-class` | 129 | $\tau_V\in H^{\dim X+1}(\mathfrak{gl}(V),\mathcal{O})$ 及 $ch^D_a(V)\in H^{2a+1}(Y,h(DR^{\geq a}_{Y/X}))$：Chern 类在 $\mathcal{D}$-模世界的替身，$ch^D_1$ 是 Tate 结构障碍。 |
| `SY02-81.concept.harish-chandra-pair` | 150 | $(g,K)$：$K$ 仿射群概形，$g$ 是 Tate 向量空间的 Lie 代数，$\operatorname{Lie}K\hookrightarrow g$ 开嵌入且 $K$ 作用相容；$\mathcal{M}(g,K)$ 是增广复合张量范畴，对应点栈 $B(g,K)$。 |
| `SY02-81.concept.c-stack` | 154 | 由 Lie 代数胚 $L$ 在 $Y$ 上作用取商 $Y/L$ 的抽象化；统一 $\mathcal{D}$-模（$L=\Theta$）、$\mathcal{D}_X$-模（水平叶状结构）与 $(g,K)$-模（点栈）。 |

## statement 卡（6）

| id | 页 | 一句话 |
| --- | --- | --- |
| `SY02-81.stmt.2.3.6` | 82 | 仿射 $\mathcal{D}_X$-概形上 $\mathcal{O}_Y[\mathcal{D}_X]$-模的投射性对 Zariski/étale 拓扑是局部性质，支撑 vector $\mathcal{D}_X$-丛的局部定义（2.3.10 起）。 |
| `SY02-81.stmt.2.5.16` | 108 | Lie$^*$ 代数胚的伴随丛/de Rham–Chevalley 复形（$L=\Theta_Y$ 时即 $DR_{Y/X}$）与 $E(V)$ 的构造；$E(V)$ 是 2.8 中 Tate 结构的载体。 |
| `SY02-81.stmt.2.7.3` | 120 | $G^{\flat}$ 上存在唯一 Lie$^*$ 结构使伴随作用由 $G^{\flat}\to G_{\mathrm{Lie}}$ 给出；Tate 扩张是中心扩张且循环，推广 2.5.9 的 Kac–Moody 扩张。 |
| `SY02-81.stmt.2.8.13` | 135 | $ch_a^{\mathcal{D}}(V)=ch_{a+1}(F\omega_X^{-1/2})=ch_{a+1}(F)-2ch_a(F)ch_1(\omega_X)$（经 2.8.12.1）；$ch_1^{\mathcal{D}}$ 是 $ch_2(F\omega^{-1/2})$ 的像。 |
| `SY02-81.stmt.2.9.7` | 151 | $\dim g/k<\infty$ 时 $\mathcal{M}(g,K)$ 是阿贝尔增广复合张量范畴（$P^*_I$ 公式 2.9.7.1，增广 $h(N)=Ext^n(k,N)$）。 |
| `SY02-81.stmt.2.9.12` | 156 | $c$-栈 $Q$ 的 $\mathcal{O}$-模构成阿贝尔增广复合伪张量范畴，$c$-态射拉回是增广伪张量函子；$Q=Y/L$ 时即 $\mathcal{M}_\ell(Y,L)$。 |

## 覆盖对照（任务指定 15 项 → 卡）

| 指定概念 | 卡 | 页 |
| --- | --- | --- |
| $\mathcal{D}_X$-概形 | `concept.d-x-scheme` | 80 |
| 水平截面空间 | `concept.horizontal-section-space` | 90 |
| Lie$^*$ 代数 | `concept.lie-star-algebra` | 96 |
| Lie$^*$ 代数胚 | `concept.lie-star-algebroid` | 108 |
| coisson 代数 | `concept.coisson-algebra` | 113 |
| Tate 扩张 | `concept.tate-extension` | 120 |
| Tate 结构 | `concept.tate-structure` | 130 |
| 特征类（Chern 类） | `concept.characteristic-class` | 129 |
| $c$-栈 | `concept.c-stack` | 154 |
| Harish-Chandra 情形 | `concept.harish-chandra-pair` | 150 |
| de Rham 复形 $DR_{\mathcal{D}_X}$ | `concept.de-rham-complex` | 134 |
| Picard 群胚 | `concept.picard-groupoid` | 101 |
| 主齐性空间（torsor） | `concept.torsor` | 131 |
| 归纳 $\mathcal{D}$-概形 | `concept.ind-d-scheme` | 89 |

14/14 全覆盖；6 张 statement 分别取 2.3 主命题（2.3.6）、2.5 构造（2.5.16）、Tate 扩张唯一性（2.7.3）、特征类计算（2.8.13）、Harish-Chandra（2.9.7）、$c$-栈框架（2.9.12）。

## 与既有卡的关系

- `d-x-scheme`：原 cards-ch01 卡以 0.2 为定位（页 3）。2.3.1 才是正式定义，且全书 id 唯一，故本批**接掌**该 id 并合并：摘要保留 0.2 线索，定义按 2.3.1（交换 unital $\mathcal{O}_X$-代数 + 沿 $X$ 的可积联络），`pages` 取 80、`pdf_pages` 82。ch01 报告中该卡页码请按 80 读，id 不变、引用不受影响。
- `ind-pro-object`（ch01，页 5）保留：那是一般 ind/pro 对象；新增 `ind-d-scheme` 专指 2.4.1 的 strict ind-scheme 与水平截面空间的 ind-仿射性，两者不重复。
- 其余 11 张 ch01 concept 与 5 张 statement 未改动；全库依赖 `depends_on` 均可解析（校验器 0 warn）。

## 选卡说明与未做候选

- 2.8.9（$ch^D_1$ 消失 ⇔ Tate 结构存在、$Tate(V)\simeq C_\zeta$）作为“障碍”要点并入 `tate-structure`、`characteristic-class` 两卡，未单独立卡，避免与 2.8.13 重复。
- 未做候选（按优先级）：2.8.17 Miura opers 与旗空间 jet scheme、2.9.8 $(g,K)$-结构与 2.9.9 Gelfand–Kazhdan 万有 D-模、2.7.5 诱导 Tate 扩张、2.5.9–2.5.10 Kac–Moody/Virasoro 扩张、2.3.19 vector $\mathcal{D}_X$-概形、2.4.2/2.4.9 紧/仿射水平截面的有限性、2.5.21 $\hat h^R_x(\Theta_R)$、2.6.5 Hamilton 约化、2.6.7–2.6.8 Conn/opers、2.7.14 局部化、2.8.14 弱等变、2.8.15 bitorsor、2.8.16 下降、2.9.6 $BK$ 栈、2.9.10 $c$-秩、2.9.11 商构造。

## 存疑

1. `stmt.2.5.16` 引文 `is surjective, so E(V ) is an extension of ΘY by gl(V ).` 起句在句中（原文跨 179–180 行），定位可靠、可读性稍弱；若要更整，可改为从 `The morphism τ: E(V ) →ΘY` 起引（需处理箭头字符）。
2. `stmt.2.8.13` 引文含原文行内断字 `chD\na (V ) equals the image of`（即 $ch^D_a$），按逐字规则保留原样。
3. `lie-star-algebra` 引文 56 字符止于 `Lie∗algebras.`（紧随 `Therefore a Lie∗algebra is …`），定义正文已补全括号的完整内容。
