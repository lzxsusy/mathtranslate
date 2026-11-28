---
id: ags/concept/tangent-complex
type: concept
track: A
---

# 切复形与余切复形

> 切复形$T(Z):=T^*(Z)^\vee$是余切复形的对偶；拟光滑时它是Tor-幅度$[0,1]$的完美复形，$H^0$给切空间、$H^1$度量非光滑程度，并生成奇点概形$\mathrm{Sing}(Z)$。

**问题**：为什么要把「切空间」升级成切复形？它为什么只在$0,1$两个度数上有上同调？

## 定义

设$Z$是DG概形且$T^*(Z)\in\mathrm{QCoh}(Z)$完美（拟光滑DG概形便是如此）。把$T^*(Z)$的对偶$T(Z)\in\mathrm{QCoh}(Z)$定义为切复形；此时$T(Z)$完美且其对偶回到$T^*(Z)$（2.3.1）。对拟光滑$Z$，$T(Z)$是Tor-幅度为$[0,1]$的完美复形：只有$H^0$与$H^1$非零，$H^0$是通常切空间，$H^1(T(Z))$度量$Z$的非光滑程度（2.3.3）。

*记号*：$T^*(Z)$为余切复形，$T(Z)$为切复形，$H^1(T(Z))$是$\mathrm{Sing}(Z)$的生成元；$k$-点$(z,\xi)\in\mathrm{Sing}(Z)$满足$\xi\in H^{-1}(T^*_z(Z))$。

## 要点

- 定义只需要$T^*(Z)$完美，不需要拟光滑；但拟光滑保证这一前提，并进一步把Tor-幅度收紧为$[0,1]$。
- 幅度翻转：$T^*\in[-1,0]$蕴含$T\in[0,1]$，故非光滑信息全在$H^1$：$Z$光滑当且仅当$T(Z)$集中在0度，即$H^1(T(Z))=0$。
- $H^1(T(Z))$决定奇点概形：$\mathrm{Sing}(Z)=\mathrm{Spec}_{{}^{cl}Z}(\mathrm{Sym}(H^1(T(Z))))$，故$H^1$越大，$\mathrm{Sing}(Z)\to{}^{cl}Z$的纤维越大。
- $k$-点解释：由对偶$H^{-1}(T^*_z(Z))\simeq H^1(T_z(Z))^\vee$，$\mathrm{Sing}(Z)$的$k$-点正是「点加奇异余向量」$(z,\xi)$（2.3.4）。
- 整体完全交时$T(Z)\simeq\operatorname{Cone}(\iota^*T(\mathcal{U})\to V\otimes\mathcal{O}_Z)[-1]$，其中$\iota\colon Z\hookrightarrow\mathcal{U}$，$V=T_{\mathrm{pt}}\mathcal{V}$（2.3.5）；这是显式计算$H^1$的公式。

## 关键公式

- $T(Z):=T^*(Z)^\vee$，且$T(Z)^\vee\simeq T^*(Z)$
- $H^i(T(Z))=0$对$i\notin\{0,1\}$；$H^1(T(Z))$度量非光滑程度
- $\mathrm{Sing}(Z)=\mathrm{Spec}_{{}^{cl}Z}\bigl(\mathrm{Sym}(H^1(T(Z)))\bigr)$
- $T(Z)\simeq\operatorname{Cone}\bigl(\iota^*T(\mathcal{U})\to V\otimes\mathcal{O}_Z\bigr)[-1]$

## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），2.3，p.20，`源码/sections/s02-quasismooth.tex:L239-L251`
  > Let Z be quasi-smooth. Note that in this case T (Z) is perfect of Tor-amplitude [0, 1].
- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），2.3，p.20，`源码/sections/s02-quasismooth.tex:L234-L237`
  > However, to avoid losing information, one has to use Serre’s duality instead of the “naive” dual.

## 制作说明

2.3.1（切复形定义）、2.3.2（Serre 对偶的警告）、2.3.3（Tor-幅度与$H^1$）、2.3.4（$k$-点）、2.3.5（整体完全交公式）据底本p.20–21与译本s02行重建；引文取自底本OCR文本。

## 关联

- `ags/concept/quasi-smooth-dg-scheme`
- `ags/concept/scheme-of-singularities`
- `ags/concept/singular-support`
