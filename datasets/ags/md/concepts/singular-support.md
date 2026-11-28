---
id: ags/concept/singular-support
type: concept
track: A
---

# 奇异支撑

> 对拟光滑 DG 概形 $Z$ 上的归纳凝聚层，用奇点概形 $\mathrm{Sing}(Z)$ 中的锥形闭子集刻画其「奇异方向」，比支集更细。

**问题**：为什么 $\mathrm{IndCoh}(Z)$ 中的对象需要一个比支集更细的支撑概念？它怎么定义？

## 定义

设 $Z$ 是拟光滑 DG 概形。对 $\mathcal{F}\in\mathrm{IndCoh}(Z)$，其**奇异支撑**定义为 $\mathcal{F}$ 经 (4.2) 的作用视作分次 $\Gamma(\mathrm{Sing}(Z),\mathcal{O}_{\mathrm{Sing}(Z)})$-模时的支撑：
$$\mathrm{SingSupp}(\mathcal{F}):=\mathrm{supp}_{\Gamma(\mathrm{Sing}(Z),\mathcal{O}_{\mathrm{Sing}(Z)})}(\mathcal{F})\subset\mathrm{Sing}(Z).$$

*记号*：$\mathrm{Sing}(Z)=\mathrm{Spec}\bigl(\mathrm{Sym}_{\mathcal{O}_Z^{\mathrm{cla}}}(H^1(T(Z)))\bigr)$，其中 $H^1(T(Z))$ 赋予次数 $2$；$T(Z)$ 是切复形，$Z$ 拟光滑保证 $T^*(Z)$ 完美。

## 要点

- 由定义 4.1.4，$\mathrm{SingSupp}(\mathcal{F})$ 是 $\mathrm{Sing}(Z)$ 中的锥形 Zariski 闭子集，且由 $\mathcal{F}$ 作为分次 $\Gamma(\mathrm{Sing}(Z),\mathcal{O})$-模的支撑完全决定。
- 对 $\mathcal{F}\in\mathrm{Coh}(Z)=\mathrm{IndCoh}(Z)^c$，$\mathrm{SingSupp}(\mathcal{F})$ 等于分次 $\Gamma(\mathrm{Sing}(Z),\mathcal{O})$-模 $\mathrm{End}^\bullet_{\mathrm{Coh}(Z)}(\mathcal{F})$ 的支撑（引理 4.1.7，借自 [BIK, Theorem 11.3]）。
- $Z$ 拟光滑时 $T^*(Z)$ 完美，故 $T(Z)[-1]$ 可视为 $\mathrm{QCoh}(Z)$ 中的 Lie 代数（推论 G.2.7），这是 (4.2) 中作用存在的前提。
- $\mathrm{IndCoh}_Y(Z)$ 恰由 $\mathrm{SingSupp}\subseteq Y$ 的对象张成（定义 4.1.5），这把奇异支撑翻译成子范畴，进而可谈函子性。

## 关键公式

- $\mathrm{SingSupp}(\mathcal{F}):=\mathrm{supp}_{\Gamma(\mathrm{Sing}(Z),\mathcal{O}_{\mathrm{Sing}(Z)})}(\mathcal{F})\subset\mathrm{Sing}(Z)$
- $\mathrm{SingSupp}(\mathcal{F})=\mathrm{supp}\bigl(\mathrm{End}^\bullet_{\mathrm{Coh}(Z)}(\mathcal{F})\bigr)$，$\mathcal{F}\in\mathrm{Coh}(Z)$
- $\mathcal{F}\in\mathrm{QCoh}(Z)\iff\mathrm{SingSupp}(\mathcal{F})=\{0\}$

## 定理与证明

### 引理 4.1.7（奇异支撑的显式刻画）（引用）

对 $\mathcal{F}\in\mathrm{Coh}(Z)$，$\mathrm{SingSupp}(\mathcal{F})$ 等于分次 $\Gamma(\mathrm{Sing}(Z),\mathcal{O}_{\mathrm{Sing}(Z)})$-模 $\mathrm{End}^\bullet_{\mathrm{Coh}(Z)}(\mathcal{F})$ 的支撑。


> 缺口：原文证明只有一句：立得自引理 3.4.4(b)；该引理属 §3 的抽象支撑理论，完整论证需回看 [BIK]。

*出处*：arXiv:1201.6343v4, Lemma 4.1.7（p.34）


## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），4.1，p.34，`源码/sections/s04-indcoherent.tex:L47-L52`
  > The singular support of F ∈ IndCoh(Z), denoted SingSupp(F), is supp_{Γ(Sing(Z),O_Sing(Z))}(F) ⊂ Sing(Z).

## 制作说明

定义、引理与公式均按底本 p.34 页面图重建；[BIK] 为底本参考文献中的 Bezrukavnikov–Indian–Kaledin 型支撑理论。

## 关联

- `ags/concept/indcoh-with-support`
