---
id: ags/deriv/koszul-duality-singularities-of-pt-v
type: derivation
track: A
---

# 由Koszul对偶算出$\mathrm{Sing}(\mathcal{G}_{\mathrm{pt}/\mathcal{V}})\simeq V^*$

> 把$\mathcal{G}_{\mathrm{pt}/\mathcal{V}}=\mathrm{pt}\times_{\mathcal{V}}\mathrm{pt}$写成$\mathrm{Spec}(\mathrm{Sym}(V^*[1]))$，读出其余切复形为$V^*[1]$，代入奇点概形定义即得$\mathrm{Sing}(\mathcal{G})\simeq V^*$；再用Koszul对偶下两类对象的支撑验证该等同。

**问题**：对最简单的非光滑拟光滑DG概形$\mathrm{pt}\times_{\mathcal{V}}\mathrm{pt}$，奇点概形到底是什么？

## 目标

证明$\mathrm{Sing}(\mathcal{G}_{\mathrm{pt}/\mathcal{V}})\simeq V^*$，其中$V=T_{\mathrm{pt}}\mathcal{V}$；并验证在Koszul对偶$\mathrm{IndCoh}(\mathcal{G})\simeq\mathrm{Sym}(V[-2])\text{-}\mathrm{mod}$下，奇异支撑与模的通常支撑一致。

## 设定

- $\mathcal{V}$是光滑概形，$\mathrm{pt}\to\mathcal{V}$是一个$k$-点，$V:=T_{\mathrm{pt}}\mathcal{V}$为有限维$k$-向量空间；$\mathcal{G}:=\mathcal{G}_{\mathrm{pt}/\mathcal{V}}=\mathrm{pt}\times_{\mathcal{V}}\mathrm{pt}$。
- 固定平行化$\mathcal{V}\simeq\mathbb{A}^n$，于是$\mathcal{G}\simeq\mathrm{Spec}(\mathrm{Sym}(V^*[1]))$，即Koszul复形的谱，$V^*$的生成元在度数$1$。
- 使用2.3.1–2.3.4的框架：$T^*(Z)$、$T(Z):=T^*(Z)^\vee$、$\mathrm{Sing}(Z)={}^{cl}\mathrm{Spec}_Z(\mathrm{Sym}_{\mathcal{O}_Z}(T(Z)[1]))$，以及对拟光滑$Z$的$T(Z)\in[0,1]$。

## 步骤

1. 计算余切：$T^*(\mathcal{G})\simeq V^*\otimes\mathcal{O}_{\mathcal{G}}[1]$。  
   *为什么*：$\mathcal{G}\to\mathrm{pt}$的余切由$\mathrm{Sym}(V^*[1])$的生成元给出，生成元度数为$1$，故余切是自由模的一次平移；特别地它完美、Tor-幅度$[-1,0]$，$\mathcal{G}$拟光滑。
2. 对偶得$T(\mathcal{G})\simeq V\otimes\mathcal{O}_{\mathcal{G}}[-1]$，故$H^1(T(\mathcal{G}))\simeq V\otimes\mathcal{O}_{\mathcal{G}}$而$H^0=0$。  
   *为什么*：对偶把Tor-幅度$[-1,0]$翻成$[0,1]$；$H^1$即非光滑度，这里它恰是整个$V$，说明$\mathcal{G}$在每一点都「非光滑到极致」。
3. 代入定义：$\mathrm{Sing}(\mathcal{G})={}^{cl}\mathrm{Spec}\bigl(\mathrm{Sym}(V\otimes\mathcal{O}_{\mathcal{G}})\bigr)=\mathrm{Spec}(\mathrm{Sym}V)\simeq V^*$。  
   *为什么*：$T(\mathcal{G})[1]\simeq V\otimes\mathcal{O}_{\mathcal{G}}$是自由模，其对称代数就是多项式代数；$\mathrm{Spec}(\mathrm{Sym}V)=V^*$，分次结构给出$\mathbb{G}_m$-作用。
4. 自洽性验证：在Koszul对偶$\mathrm{IndCoh}(\mathcal{G})\simeq\mathrm{Sym}(V[-2])\text{-}\mathrm{mod}$下，$\mathcal{O}_{\mathcal{G}}$对应平凡模$k=\mathrm{Sym}(V[-2])/(V)$，其支撑为$\{0\}$；唯一$k$-点处的摩天层对应自由模$\mathrm{Sym}(V[-2])$，其支撑为整个$V^*$。  
   *为什么*：这与1.3.5的断言（$\mathcal{O}_{\mathcal{G}}$的奇异支撑为$\{0\}$、摩天层的奇异支撑为整个$V^*$）逐条吻合：自由模的支撑是整个谱，平凡模的支撑是闭点，故步骤3的等同把「奇异位置」翻译成了「模的支撑」。
5. 去掉平行化：两次平行化的选取只差$V$的一个自同构与Koszul对偶的自然同构，故$\mathrm{Sing}(\mathcal{G})\simeq V^*$的等同不依赖平行化。  
   *为什么*：底本明确指出该等同不依赖平行化的选取；这一步保证$V^*$是$\mathcal{G}$的内在对象而非坐标产物。

## 结果

$\mathrm{Sing}(\mathcal{G}_{\mathrm{pt}/\mathcal{V}})\simeq V^*$，且此等同与平行化无关；在Koszul对偶$\mathrm{IndCoh}(\mathcal{G})\simeq\mathrm{Sym}(V[-2])\text{-}\mathrm{mod}$下，奇异支撑恰是相应分次模的通常支撑，$\mathcal{O}_{\mathcal{G}}\mapsto\{0\}$、摩天层$\mapsto V^*$。

## 缺口

- 平行化无关性：底本只有一句断言（this equivalence does not depend on the choice of a parallelization），未给出两个平行化下Koszul对偶自然同构的细节。
- 「模的通常支撑」与§3的范畴支撑（定义3.3.3）的等同，依赖注3.3.5关于[BIK]支撑取Zariski闭包的说明；本卡只做了两点验证，未证明一般对象的等同。

## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），1.3，p.10，`源码/sections/s01-intro.tex:L280-L280`
  > It is easy to see that Sing(Gpt /V) ≃V ∗.
- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），1.3，p.10，`源码/sections/s01-intro.tex:L282-L282`
  > By contrast, for F being the skyscraper at the unique k-point of Gpt /V, its singular support is all of V ∗.

## 制作说明

推导链据底本p.10的1.3.5与译本s01行重建：余切$V^*[1]$、切复形$V[-1]$、$\mathrm{Sing}$定义取自§2.3，Koszul对偶与支撑对照取自1.3.5；引文取自底本OCR文本。

## 关联

- `ags/concept/scheme-of-singularities`
- `ags/concept/tangent-complex`
- `ags/concept/quasi-smooth-dg-scheme`
- `ags/concept/singular-support`
- `ags/concept/indcoh-with-support`
