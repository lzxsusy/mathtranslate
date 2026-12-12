# 吹胀链、吹落与端点

- **id**：`sy0363/concept/blowup-chain`
- **类型**：concept
- **节**：§4
- **问题**：吹胀与吹落怎样改变曲线构型的自交数，为什么吹胀次数有 12 的上限？

> 在底上吹胀交点每次让相邻曲线自交数各加一并插入 −1 曲线；反复吹落 −1 曲线得到端点。

## 定义

对曲线构型 $\mathcal{C}=x_{1}\cdots x_{r}$（数字为自交数取负）吹胀两条曲线 $\Sigma_{i},\Sigma_{i+1}$ 的交点：两者自交数各加一，中间插入一条新的 $-1$ 曲线；吹胀 $j$ 次后 $x^{(j)}=x+j$（式 (4.8)），并要求 $x^{(j)}\le 12$。反方向是吹落一条 $-1$ 曲线 $E$：删去 $E$，与它相交的曲线自交数 $n\to n-1$，曲线类 $[\Sigma]\to[\Sigma]+[E]$（式 (4.1)(4.2)）。反复吹落所有 $-1$ 曲线直到构型不含 $-1$，所得构型称为端点 $\mathcal{C}_{\text{end}}$，对应底 $B_{\text{end}}$。

**记号**：$x$ 与 $x^{(j)}$：自交数的绝对值与吹胀 $j$ 次后的值；$E$：被吹落的 $-1$ 曲线；上标 $(j)$ 是次数，不是幂。

## 关键点

- 上标 $(j)$ 是吹胀次数，不是幂：$x^{(j)}=x+j$（式 (4.8)；疑点清单 A13）。
- 天花板 $12$ 来自 Zariski 分解：$-n$ 曲线的系数 $\alpha_{n}=(n-2)/n$，当 $n>12$ 时 $\alpha_{n}>5/6$，无论再怎样吹胀都得不到非奇异 F-理论模型；$n=12$ 是饱和值（附录 B，p.37–39）。
- §6 还有第二种吹胀：在曲线的光滑点（非交点）吹，$x\to x+1$ 并长出一条 $-1$ 挂在侧面，例如 $414\to4151$（p.30–31）。
- 端点例子包括底 $B=\mathbb{C}^{2}$ 与 NHC 本身；极小消解从端点反向吹胀，是唯一的（p.13–14）。

## 公式

```latex
x^{(j)}=x+j
[\Sigma]\to[\Sigma]+[E],\qquad [\Sigma_{\text{new}}]^{2}=-(n-1)
\alpha_{n}=\frac{n-2}{n},\qquad \alpha_{n}>\frac{5}{6}\iff n>12
```

## 常见错误

- 吹落 $\ne$ 同时收缩：吹落是逐条删去 $-1$ 曲线，同时收缩（contract）是把整族曲线一次缩到一点，判据是邻接矩阵正定（附录 B，疑点 C2）。
- 原文 (3.13) 把 $1221\to121\to11$ 压成 $1221\to11$ 一步，缺少 $121$；按规则逐步做应补出这一步（疑点清单 E4）。
- $(12)$ 是单条自交数 $-12$ 的曲线，不是两条曲线 $1,2$；$314$、$414$ 同理是链而非整数（表 1 题注；疑点 A2）。

## 出处

- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §4 极小模型的分类，(4.1)(4.2)（印刷页 12；PDF 页 13）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_04.tex:71-79`
  - 引文：When we do this, the self-intersection of the remaining curves intersecting each such −1 curve will also shift.
- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §4，(4.8) 与吹胀上界（印刷页 14；PDF 页 15）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_04.tex:123-128`
  - 引文：Each such blowup shifts the self-intersection of the original curve, so after j blowups, the self-intersection will be −x(j) where:
- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §4 端点定义（印刷页 13；PDF 页 14）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_04.tex:81-81`
  - 引文：We shall refer to this as the “endpoint” of a configuration of curves, C →... →Cend, and the corresponding base as Bend.

加工说明：据底本 §4 与附录 B 重写；(4.1)(4.2)(4.8) 对照 PDF p.13–15，12 上限的算术取附录 B。

---
权利：`rewritten`；状态：`dev`；核验：`source-verified`。
