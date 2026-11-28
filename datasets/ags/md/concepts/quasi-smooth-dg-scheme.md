---
id: ags/concept/quasi-smooth-dg-scheme
type: concept
track: A
---

# 拟光滑DG概形

> 拟光滑是光滑性在DG概形中的正确推广：余切复形完美且Tor-幅度落在$[-1,0]$，等价于Zariski局部由$\mathcal{O}_Z^{\oplus m}\to\mathcal{O}_Z^{\oplus n}$表出，即完全交的导出版本。

**问题**：对DG概形，什么条件才算「光滑」的正确推广？为什么用余切复形的Tor-幅度，而不用逐点的微分条件？

## 定义

称DG概形$Z$拟光滑，如果其余切复形$T^*(Z)\in\mathrm{QCoh}(Z)$是Tor-幅度为$[-1,0]$的完美复形。等价地，Zariski局部地$T^*(Z)$可由复形$\mathcal{O}_Z^{\oplus m}\to\mathcal{O}_Z^{\oplus n}$表出；又等价于$T^*(Z)$的所有几何纤维在低于$-1$的度数上零调。

*记号*：$T^*(Z)$是$Z$相对$\mathrm{pt}$的余切复形；Tor-幅度$[-1,0]$指$H^i(T^*(Z))$只在$i=-1,0$可能非零。底本把拟光滑也称作l.c.i.（locally complete intersection），见p.17脚注3。

## 要点

- 光滑DG概形的刻画是$T^*(Z)$为向量丛（Zariski局部$\simeq\mathcal{O}_Z^n$，引理2.1.2(a)）；拟光滑把「向量丛」放宽为「Tor-幅度$[-1,0]$的完美复形」，故光滑DG概形必拟光滑。
- 局部模型：Zariski局部$T^*(Z)$同构于两项复形$\mathcal{O}_Z^{\oplus m}\to\mathcal{O}_Z^{\oplus n}$，这正是完全交在导出意义下的相对版本，也是l.c.i.别名的来源。
- 几何纤维判据：只需检验所有几何点的纤维在$<-1$度零调；它与Tor-幅度条件等价，是实际验证时最常用的形式。
- 纤维积刻画（推论2.1.6）：$Z$拟光滑当且仅当Zariski局部可写成$\mathrm{pt}\times_{\mathbb{A}^m}\mathbb{A}^n$型纤维积，即把$Z$实现为光滑概形沿闭嵌入的纤维积。
- 拟光滑DG概形是Gorenstein的（推论2.2.8）：对偶复形$\omega_Z$是同调平移的线丛，故虚拟维数有定义。

## 关键公式

- $T^*(Z)$完美，且$H^i(T^*(Z))=0$对$i\notin\{-1,0\}$
- $T^*(Z)\simeq[\mathcal{O}_Z^{\oplus m}\to\mathcal{O}_Z^{\oplus n}]$（Zariski局部）
- $Z\simeq\mathrm{pt}\times_{\mathbb{A}^m}\mathbb{A}^n$（Zariski局部）

## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），2.1，p.17，`源码/sections/s02-quasismooth.tex:L43-L51`
  > A DG scheme Z is called quasi-smooth 3 if its cotangent complex T ∗(Z) is perfect of Tor-amplitude [−1, 0].
- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），2.1，p.17，`源码/sections/s02-quasismooth.tex:L53-L56`
  > We should emphasize that if Z is a quasi-smooth DG scheme, the underlying classical scheme clZ need not be a locally complete intersection.

## 制作说明

定义2.1.3、注2.1.4、推论2.1.6与2.2.8据底本p.17、p.20与译本s02行重建；引文取自底本OCR文本，跨行断词已拼合。

## 关联

- `ags/concept/tangent-complex`
- `ags/concept/scheme-of-singularities`
- `ags/concept/singular-support`
