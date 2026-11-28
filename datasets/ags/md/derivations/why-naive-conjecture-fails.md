---
id: ags/deriv/why-naive-conjecture-fails
type: derivation
track: H
---

# 为什么朴素猜想不成立：Eisenstein 相容性作为判据

> 朴素「best hope」把谱侧取为$\mathrm{QCoh}(\mathrm{LocSys}_{G^\vee})$，它在环面时成立，但对$G=\mathrm{SL}_2$、$X=\mathbb{P}^1$已失效。把Eisenstein相容性作为判据可证明：任何包含$\mathrm{QCoh}$且与所有$\mathrm{Eis}^{P}_{\mathrm{spec}}$交换的候选谱侧范畴，都必须包含$\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$——后者是满足条件的最小子范畴。

**问题**：为什么$\mathrm{Dmod}(\mathrm{Bun}_G)\simeq\mathrm{QCoh}(\mathrm{LocSys}_{G^\vee})$这一朴素形式不成立？Eisenstein级数的相容性如何把谱侧逼到$\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}$？

## 目标

从朴素best hope的失效出发，用Arthur参数的启发式说明必须改用$\mathrm{IndCoh}$，再以Eisenstein函子的相容性给出精确判据：$\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}$是含$\mathrm{QCoh}$且与Eisenstein相容的最小子范畴。

## 设定

- 设$G$是连通约化群，$X$是光滑连通完全曲线；$\mathrm{Bun}_G$是$G$-丛叠，$\mathrm{LocSys}_{G^\vee}$是$G^\vee$-局部系统叠，$\mathrm{Nilp}^{\mathrm{glob}}\subset\mathrm{Arth}_{G^\vee}=\mathrm{Sing}(\mathrm{LocSys}_{G^\vee})$是整体幂零锥。对每个真抛物子群$P\subset G$，有D-模侧$\mathrm{Eis}^{P}_{!}$与谱侧$\mathrm{Eis}^{P}_{\mathrm{spec}}$。

## 步骤

1. 陈述朴素猜测：$\mathrm{Dmod}(\mathrm{Bun}_G)\simeq\mathrm{QCoh}(\mathrm{LocSys}_{G^\vee})$，即把谱侧直接取为拟凝聚层。  
   *为什么*：这是Beilinson–Drinfeld的best hope：它把几何Langlands化归为最简单的「谱侧=局部系统的拟凝聚层」，在$G$为环面时由Fourier变换实现（[Lau2,Lau1,Rot1,Rot2]）。
2. 记录反例：当$G=\mathrm{SL}_2$、$X=\mathbb{P}^1$时，best hope失效；底本引[Laf]的显式计算为证。  
   *为什么*：这说明失败不是技术性缺陷，而是「谱侧范畴选错了」：对非环面$G$，$\mathrm{QCoh}(\mathrm{LocSys}_{G^\vee})$与$\mathrm{Dmod}(\mathrm{Bun}_G)$不可能等价。
3. 给出启发式原因：自守表示应由Arthur参数（Galois表示加上被其像中心化的幂零元$A\in\mathfrak{g}^\vee$）参数化；几何上应改为考虑$(\sigma,A)$的模叠，即$\mathrm{Arth}_{G^\vee}=\mathrm{Sing}(\mathrm{LocSys}_{G^\vee})$。  
   *为什么*：既然Arthur参数含幂零元，谱侧就必须「看见」$\mathrm{LocSys}_{G^\vee}$的奇点：$\mathrm{LocSys}_{G^\vee}$不光滑，$\mathrm{QCoh}$看不见$-1$次的奇点方向，必须换成$\mathrm{IndCoh}$。
4. 提出修正形式：$\mathrm{Dmod}(\mathrm{Bun}_G)\simeq\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$（猜想11.2.2）。  
   *为什么*：$\mathrm{IndCoh}$计入奇点，而$\mathrm{Nilp}^{\mathrm{glob}}$恰好切出Arthur参数中$A$幂零的部分；两者合起来才是「带幂零元的局部系统」的层论化身。
5. 引入Eisenstein判据：设存在等价$\mathrm{Dmod}(\mathrm{Bun}_G)\simeq\mathrm{IndCoh}_{?}(\mathrm{LocSys}_{G^\vee})$，其中$\mathrm{QCoh}\subset\mathrm{IndCoh}_{?}\subset\mathrm{IndCoh}$，且对所有真抛物子群$P$，方块(13.4)与$\mathrm{Eis}^{P}_{\mathrm{spec}}$交换（至多相差猜想13.2.9中的线丛张量）。  
   *为什么*：这把「谱侧范畴该取多大」变成一个可检验的条件：候选范畴必须容纳自守侧所有Eisenstein级数在谱侧的对应物。
6. 由推论13.3.9，$\mathrm{QCoh}(\mathrm{LocSys}_{G^\vee})$连同所有真$P$的$\mathrm{Eis}^{P}_{\mathrm{spec}}(\mathrm{QCoh}(\mathrm{LocSys}_{M^\vee}))$生成$\mathrm{IndCoh}_{\mathrm{Nilp}^{G}_{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$；因此$\mathrm{IndCoh}_{?}$必须包含这些生成元，从而包含整个$\mathrm{IndCoh}_{\mathrm{Nilp}^{G}_{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$。  
   *为什么*：候选范畴已含$\mathrm{QCoh}$，而Eisenstein交换性又把每个$\mathrm{Eis}^{P}_{\mathrm{spec}}(\mathrm{QCoh}(\mathrm{LocSys}_{M^\vee}))$放进$\mathrm{IndCoh}_{?}$；生成性于是迫使$\mathrm{IndCoh}_{?}\supset\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}$。
7. 得出最小性：$\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$是$\mathrm{IndCoh}(\mathrm{LocSys}_{G^\vee})$中包含$\mathrm{QCoh}(\mathrm{LocSys}_{G^\vee})$、且能与$\mathrm{Dmod}(\mathrm{Bun}_G)$等价并满足上述Eisenstein相容性的最小子范畴（13.3.11）。  
   *为什么*：于是朴素$\mathrm{QCoh}$的失败得到精确解释：它不含Eisenstein像，故太小；而任何够大的相容候选都至少是$\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}$。

## 结果

朴素best hope在非环面$G$上失效（$\mathrm{SL}_2/\mathbb{P}^1$为反例）；Arthur参数的启发式指向$\mathrm{Arth}_{G^\vee}$上的$\mathrm{IndCoh}$，而Eisenstein相容性给出精确下界：候选谱侧范畴必含$\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$，且后者是含$\mathrm{QCoh}$的最小子范畴。因此猜想11.2.2取$\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}$而非$\mathrm{QCoh}$是必然的。

## 缺口

- $\mathrm{SL}_2/\mathbb{P}^1$的反例只引[Laf]的显式计算，本卡未复述该计算，也未验证其与$\mathrm{Nilp}^{\mathrm{glob}}$的具体对应。
- 第5步的Eisenstein相容性以猜想13.2.9（方块至多差线丛张量交换）为前提，该猜想本身未证。
- 「最小性」是相对于「含$\mathrm{QCoh}$且与Eisenstein相容」的候选而言；它不排除其他更大的修正，也不保证这样的候选唯一。
- 从Arthur参数的启发式到$\mathrm{Nilp}^{\mathrm{glob}}$的精确跳跃（为何恰是整体幂零锥而非更小的子集）在底本中是动机性说明，未给出证明。

## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），1.1，p.4，`源码/sections/s01-intro.tex:L10-L14`
  > However, the “best hope” does not hold for groups other than the torus. For example, it fails in the simplest case of G = SL2 and X = P1.
- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），13.3，p.124，`源码/sections/s13-eisenstein.tex:L332-L347`
  > IndCohNilpGglob(LocSys ˇG) is the smallest subcategory of IndCoh(LocSys ˇG) that contains QCoh(LocSys ˇG), which can be equivalent to D-mod(BunG)

## 制作说明

朴素形式、环面情形与SL2反例取§1.1.1（p.4）；Arthur参数与「LocSys不光滑」的启发式取§1.1.2（p.4–5）；Eisenstein生成性取推论13.3.8–13.3.10，最小性取13.3.11（p.124）。

## 关联

- `ags/concept/categorical-langlands-conjecture`
- `ags/concept/global-nilpotent-cone`
- `ags/concept/eisenstein-functor-spectral`
- `ags/concept/tempered-d-modules`
