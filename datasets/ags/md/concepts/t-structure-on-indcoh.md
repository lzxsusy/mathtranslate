---
id: ags/concept/t-structure-on-indcoh
type: concept
track: C
---

# $\mathrm{IndCoh}_Y(Z)$上的 t-结构与「$-\infty$」直觉

> $\mathrm{IndCoh}_Y(Z)$带有一个 t-结构，其最终余连接部分与$\mathrm{QCoh}(Z)$的相应部分重合，因此两个范畴的差别只出现在非常负的度数上——引言中「差别在$-\infty$处」说的就是这件事。命题 4.4.5 进一步断言$\Psi^{Y,\mathrm{all}}_Z$与$\Psi^Y_Z$在正部给出等价，命题 4.4.7 断言该 t-结构紧生成。

**问题**：为什么$\mathrm{IndCoh}_Y(Z)$与$\mathrm{QCoh}(Z)$「几乎一样」，而这个「几乎」又为什么必须用 t-结构（而不是等价）来说？

## 定义

对锥状 Zariski 闭子集$Y\subset\mathrm{Sing}(Z)$，在$\mathrm{IndCoh}_Y(Z)$上定义 t-结构：$\mathcal{F}\in\mathrm{IndCoh}_Y(Z)^{\leq0}$当且仅当$\Psi^Y_Z(\mathcal{F})\in\mathrm{QCoh}(Z)^{\leq0}$（4.4.1）。等价的判据是$\Xi^{Y,\mathrm{all}}_Z(\mathcal{F})\in\mathrm{IndCoh}(Z)^{\leq0}$（引理 4.4.2）。推论 4.4.3：$\Psi^{Y,\mathrm{all}}_Z$与$\Psi^Y_Z$都是 t-正合的。命题 4.4.5：这两个函子诱导正部上的等价$\mathrm{IndCoh}(Z)^{\geq0}\to\mathrm{IndCoh}_Y(Z)^{\geq0}\to\mathrm{QCoh}(Z)^{\geq0}$。

*记号*：$Y\subset\mathrm{Sing}(Z)$锥状 Zariski 闭子集；$\Psi^{Y,\mathrm{all}}_Z:\mathrm{IndCoh}(Z)\to\mathrm{IndCoh}_Y(Z)$；$\Psi^Y_Z:\mathrm{IndCoh}_Y(Z)\to\mathrm{QCoh}(Z)$；$\Psi_Z=\Psi^Y_Z\circ\Psi^{Y,\mathrm{all}}_Z$；$\Xi^{Y,\mathrm{all}}_Z$为$\Psi^{Y,\mathrm{all}}_Z$的左伴随。

## 要点

- 定义只约束非正部分：$\mathrm{IndCoh}_Y(Z)^{\leq0}$由$\Psi^Y_Z$的像落在$\mathrm{QCoh}(Z)^{\leq0}$来刻画，所以负部是「从$\mathrm{QCoh}$借来的」。
- 「$-\infty$」直觉：$\mathrm{IndCoh}_Y(Z)$与$\mathrm{QCoh}(Z)$的最终余连接部分完全一致，差别只在非常负的度数上；所以任何只涉及有界上方（或最终余连接）信息的论证都可以在两个范畴之间自由搬运。
- 命题 4.4.5 把这一点说得更硬：$\Psi^{Y,\mathrm{all}}_Z$与$\Psi^Y_Z$在$\geq0$部分是等价，即 t-结构在正部与$\mathrm{QCoh}$无差别，全部内容都在负部。
- 命题 4.4.7：该 t-结构是紧生成的（定义见 4.4.6），因此截断、谱序列、紧对象生成这些技术手段都可以照搬。
- 当$Y=\mathrm{Sing}(Z)$时它退化为$\mathrm{IndCoh}(Z)$的典范 t-结构；所以$\mathrm{IndCoh}_Y(Z)$的 t-结构可以看作把典范 t-结构沿$Y$「收缩」后的结果。
- 这一 t-结构是整篇论文里唯一同时用到$\mathrm{IndCoh}$与$\mathrm{QCoh}$两侧信息的结构；后面的局部化（§4.5）与函子性（§7）都以它为参照。

## 关键公式

- $$\mathcal{F}\in\mathrm{IndCoh}_Y(Z)^{\leq0}\iff\Psi^Y_Z(\mathcal{F})\in\mathrm{QCoh}(Z)^{\leq0}.$$
- $$\mathcal{F}\in\mathrm{IndCoh}_Y(Z)^{\leq0}\iff\Xi^{Y,\mathrm{all}}_Z(\mathcal{F})\in\mathrm{IndCoh}(Z)^{\leq0}.$$
- $$\Psi^{Y,\mathrm{all}}_Z:\mathrm{IndCoh}(Z)^{\geq0}\xrightarrow{\sim}\mathrm{IndCoh}_Y(Z)^{\geq0},\qquad\Psi^Y_Z:\mathrm{IndCoh}_Y(Z)^{\geq0}\xrightarrow{\sim}\mathrm{QCoh}(Z)^{\geq0}.$$

## 定理与证明

### 命题 4.4.5（引用）

函子$\Psi^{Y,\mathrm{all}}_Z$与$\Psi^Y_Z$诱导等价$\mathrm{IndCoh}(Z)^{\geq0}\to\mathrm{IndCoh}_Y(Z)^{\geq0}\to\mathrm{QCoh}(Z)^{\geq0}$。


*出处*：命题 4.4.5，p.36

### 命题 4.4.7（引用）

上述 t-结构是紧生成的。


*出处*：命题 4.4.7，p.37


## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），§4.4，p.36，`源码/sections/s04-indcoherent.tex:L183-L187`
  > Note that for Y = Sing(Z), this t-structure coincides with the canonical t-structure on IndCoh(Z) of [IndCoh, Sect. 1.2].
- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），§1.3，p.11，`源码/sections/s01-intro.tex:L343-L343`
  > The category IndCohY (Z) has a t-structure whose eventually coconnective part identifies with that of QCoh(Z).

## 制作说明

据底本§4.4（p.36–37）与引言§1.3(d)（p.11）改写，锚点见译本 s04-indcoherent.tex:L183-L187 与 s01-intro.tex:L343；status=dev，尚未复核。

## 关联

- `ags/concept/indcoh-with-support`
- `ags/concept/singular-support`
- `ags/concept/pointwise-singular-support`
- `ags/concept/serre-duality-on-indcoh`
