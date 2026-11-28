---
id: ags/concept/e2-algebra
type: concept
track: I
---

# $\mathbb{E}_2$-代数

> $\mathbb{E}_2$-代数即$\mathbb{E}_1$-代数范畴中的结合代数，等价于小圆盘 operad 上的代数（Dunn 可加性）；其内、外两种乘法给出$A^{\mathrm{int-op}}\simeq A^{\mathrm{ext-op}}$，并使$A^{\mathrm{int-op}}\mathrm{-mod}$成为幺半范畴。

**问题**：为什么把$\mathbb{E}_2$-代数定义为$\mathbb{E}_1$-代数里的结合代数？这与 operad 上的定义一致吗？内乘法与外乘法又怎样使$A\mathrm{-mod}$获得幺半结构？

## 定义

按定义，$\mathbb{E}_2\mathrm{-Alg}:=\mathbb{E}_1\mathrm{-Alg}(\mathbb{E}_1\mathrm{-Alg})$，即$\mathbb{E}_2$-代数是结合代数范畴$\mathbb{E}_1\mathrm{-Alg}$中的结合代数对象（E.1.1）；这与「小圆盘 operad 上的模」的定义等价，即 Dunn 可加性定理 [Lu1, Theorem 5.1.2.2]。设$A$为$\mathbb{E}_2$-代数。把$A$遗忘到$\mathbb{E}_1\mathrm{-Alg}$后，其底层对象上的结合代数结构称为内乘法；遗忘到$\mathrm{Vect}$后得到的结构称为外乘法；$A\mathrm{-mod}$默认指内乘法下的模范畴（E.1.2）。内乘法的反乘记作$A^{\mathrm{int-op}}$，外乘法的反乘记作$A^{\mathrm{ext-op}}$；由$S^1$的定向给出典范同构$A^{\mathrm{int-op}}\simeq A^{\mathrm{ext-op}}$，统一记作$A^{\mathrm{op}}$（E.1.3）。

*记号*：$\mathrm{HC}(\mathbf{C}):=\mathrm{Maps}_{\mathrm{Funct}_{\mathrm{cont}}(\mathbf{C},\mathbf{C})}(\mathrm{Id}_{\mathbf{C}},\mathrm{Id}_{\mathbf{C}})$；对对称幺半范畴$\mathbf{O}$，$\mathcal{A}_{\mathbf{O}}:=\mathrm{Maps}_{\mathbf{O}}(\mathbf{1}_{\mathbf{O}},\mathbf{1}_{\mathbf{O}})$；$\mathbf{C}^{\vee}$表示可对偶化范畴$\mathbf{C}$的对偶。

## 要点

- $\mathbb{E}_2\mathrm{-Alg}:=\mathbb{E}_1\mathrm{-Alg}(\mathbb{E}_1\mathrm{-Alg})$与「小圆盘 operad 上的模」的等价就是 Dunn 可加性 [Lu1, Theorem 5.1.2.2]，不是定义上的显然等同（E.1.1）。
- 若$A$是$\mathbb{E}_2$-代数，则$A^{\mathrm{int-op}}\mathrm{-mod}$获得幺半结构，单位对象为$A$，张量积$M_1\otimes_A M_2$粗略地沿外乘法$A\otimes A\to A$诱导（E.2.2）。
- 对对称幺半范畴$\mathbf{O}$，$\mathcal{A}_{\mathbf{O}}:=\mathrm{Maps}_{\mathbf{O}}(\mathbf{1}_{\mathbf{O}},\mathbf{1}_{\mathbf{O}})$是$\mathbb{E}_2$-代数，且$\mathcal{A}_{\mathbf{O}^{\mathrm{op-mon}}}\simeq\mathcal{A}_{\mathbf{O}}^{\mathrm{ext-op}}$（E.2.3）。
- 伴随性（E.2.4）：$\mathbb{E}_2$-代数同态$A\to\mathcal{A}_{\mathbf{O}}$与连续幺半函子$A^{\mathrm{int-op}}\mathrm{-mod}\to\mathbf{O}$是同一份数据；余单位$\mathcal{A}_{\mathbf{O}}^{\mathrm{int-op}}\mathrm{-mod}\to\mathbf{O}$是等价，当且仅当$\mathbf{1}_{\mathbf{O}}$紧生成。
- $\mathrm{HC}(\mathbf{C})$是$\mathbb{E}_2$-代数；$A$在$\mathbf{C}$上的左作用等价于$\mathbb{E}_2$-代数映射$A^{\mathrm{int-op}}\to\mathrm{HC}(\mathbf{C})$，右作用等价于$A\to\mathrm{HC}(\mathbf{C})$（E.3.2）。

## 关键公式

- $\mathbb{E}_2\mathrm{-Alg}:=\mathbb{E}_1\mathrm{-Alg}(\mathbb{E}_1\mathrm{-Alg})$
- $\mathcal{A}_{\mathbf{O}}:=\mathrm{Maps}_{\mathbf{O}}(\mathbf{1}_{\mathbf{O}},\mathbf{1}_{\mathbf{O}})$
- $\mathrm{HC}(\mathbf{C}):=\mathrm{Maps}_{\mathrm{Funct}_{\mathrm{cont}}(\mathbf{C},\mathbf{C})}(\mathrm{Id}_{\mathbf{C}},\mathrm{Id}_{\mathbf{C}})$
- $\mathrm{Hom}_{\mathbb{E}_2\mathrm{-Alg}}(A,\mathcal{A}_{\mathbf{O}})\simeq\mathrm{Funct}^{\otimes}_{\mathrm{cont}}(A^{\mathrm{int-op}}\mathrm{-mod},\mathbf{O})$

## 定理与证明

### 命题 E.2.4（$\mathbb{E}_2$-代数与幺半范畴的伴随）（引用）

设$A$为$\mathbb{E}_2$-代数，$\mathbf{O}$为对称幺半范畴。给出$\mathbb{E}_2$-代数同态$A\to\mathcal{A}_{\mathbf{O}}$与给出连续幺半函子$A^{\mathrm{int-op}}\mathrm{-mod}\to\mathbf{O}$是同一份数据；其单位与余单位分别为恒等$A\to\mathrm{Maps}_{A^{\mathrm{int-op}}\mathrm{-mod}}(A,A)$与$\mathcal{A}_{\mathbf{O}}^{\mathrm{int-op}}\mathrm{-mod}\to\mathbf{O}$，后者是等价当且仅当$\mathbf{1}_{\mathbf{O}}$紧生成。


*出处*：E.2.4，p.137–138


## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），App. E，p.136-137-138-139，`源码/sections/sE-e2.tex:L13-L33`
  > The fact that this definition is equivalent to the definition of E2-algebras as modules over the little discs operad is the Dunn Additivity Theorem

## 制作说明

按底本 App. E（p.136–139）逐段重建；Dunn 可加性与 [Lu1] 引用照录，未补充条件。

## 关联

- `ags/concept/hochschild-cochains-dg-scheme`
- `ags/concept/hochschild-lie-algebra`
- `ags/concept/singular-support`
