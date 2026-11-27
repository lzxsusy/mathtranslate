# 中性 Tannakian 范畴

> `satake17/concept/tannakian-category` · 轨道 D · Tannakian 重构 · 状态 dev

> **先自测**：Tannaka 重构凭什么只凭「纤维函子的张量自同构群」就把一个抽象张量范畴认成某个群的表示范畴？

## 一句话

带纤维函子的刚性 abelian 张量范畴：Tannaka 重构断言它等价于某个代数群的有限维表示范畴，且该群就是纤维函子的张量自同构群。这是几何 Satake 中 $G^\vee$ 的「来源」。

## 定义

设 $(C,\otimes)$ 是刚性、abelian、$\mathbb C$-线性的张量范畴（张量=对称幺半），$\mathrm{End}(\mathbf 1)=\mathbb C$，并设 $\omega:C\to\Vect_{\mathbb C}$ 是正合、忠实、线性的张量函子（纤维函子）。定理 7.1 断言：存在 $\mathbb C$ 上的群 $G$ 使 $C\cong\Rep_{\mathbb C}(G)$，且 $G\cong\mathrm{Aut}^\otimes(\omega)$；称这样的 $C$ 为中性 Tannakian 范畴，$\mathrm{Aut}^\otimes(\omega)$ 记作 $\pi_1^{\mathrm{Tan}}(C)$。

**记号**：$\Vect_{\mathbb C}$ 为有限维 $\mathbb C$-向量空间范畴（脚注 29）；$\mathrm{Hom}^\otimes(F,G)$ 为张量自然变换集；$\mathrm{Aut}^\otimes(\omega)$ 以 $R$-点定义为 $\mathrm{Hom}^\otimes(R\otimes\omega(-),R\otimes\omega(-))$。

## 要点（为什么需要它）

1. 四组假设各司其职：刚性（使重构出的是群而非幺半群）、abelian（提供核与余核）、$\mathrm{End}(\mathbf 1)=\mathbb C$（排除多个单位对象）、$\omega$ 正合忠实（把范畴中的线性代数还原为 $\Vect$ 中的线性代数）。
2. 证明走 Barr–Beck：把 $C$ 实现成单子 $V\mapsto G\times V$ 上的代数范畴。玩具情形 $\omega=\mathrm{Res}_e^G$ 给出 $T(V)\cong G\times V$ 与 $\Rep(G)\cong T\text{-}\mathrm{Alg}$；一般情形用 $\mathrm{Hom}(\omega X,X)$ 扮演 $\mathrm{Hom}(\mathrm{Ind}\,\mathrm{Res}\,X,X)=G\times X$ 的角色。
3. $G$ 是群概形而不只是抽象群：须证 $R\mapsto\mathrm{Hom}^\otimes(R\otimes\omega(-),R\otimes\omega(-))$ 可表；这一步用到 Deligne 张量积 $C\otimes_kR$（朴素张量积的饱和）。
4. 主应用在几何 Satake：$\mathrm{Sat}_G$ 半单、$\omega=H^\bullet$ 正合忠实（命题 12.3），故 $(\mathrm{Sat}_G,\star,\omega)$ 是中性 Tannakian（命题 12.4），重构出的 $\widetilde G=\mathrm{Aut}^\otimes(H^\bullet)$ 就是 $G^\vee$。
5. $\pi_1^{\mathrm{Tan}}$ 的类比：局部系统范畴 $Loc_X\cong\Rep(\pi_1(X,x))$ 时，$\pi_1^{\mathrm{Tan}}(\langle L\rangle_\otimes)$ 是单值表示的 Zariski 闭包（例 9.4–9.5）；这是「Tannaka 重构 = 表示论版本的基本群」的精确形式。

## 核心公式

$$
\omega:C\to\Vect_{\mathbb C}\ \text{正合忠实线性张量}\ \Longrightarrow\ C\cong\Rep_{\mathbb C}(G),\quad G\cong\mathrm{Aut}^{\otimes}(\omega)\mathrm{Aut}^{\otimes}(\omega)(R)=\mathrm{Hom}^{\otimes}\bigl(R\otimes\omega(-),\,R\otimes\omega(-)\bigr),\qquad \pi_1^{\mathrm{Tan}}(C):=\mathrm{Aut}_C(\omega)\mathrm{Sat}_G\ \simeq\ \Rep(G^{\vee}),\qquad G^{\vee}\cong\mathrm{Aut}^{\otimes}\bigl(H^{\bullet}(-)\bigr)
$$

$$
\mathrm{Aut}^{\otimes}(\omega)(R)=\mathrm{Hom}^{\otimes}\bigl(R\otimes\omega(-),\,R\otimes\omega(-)\bigr),\qquad \pi_1^{\mathrm{Tan}}(C):=\mathrm{Aut}_C(\omega)
$$

$$
\mathrm{Sat}_G\ \simeq\ \Rep(G^{\vee}),\qquad G^{\vee}\cong\mathrm{Aut}^{\otimes}\bigl(H^{\bullet}(-)\bigr)
$$

## 定理与证明（或缺口）

### Tannaka 重构（定理 7.1）

$(C,\otimes)$ 刚性 abelian $\mathbb C$-线性张量范畴、$\mathrm{End}(\mathbf 1)=\mathbb C$、$\omega:C\to\Vect_{\mathbb C}$ 正合忠实线性张量函子，则存在群 $G$ 使 $C\cong\Rep_{\mathbb C}(G)$ 且 $G\cong\mathrm{Aut}^\otimes(\omega)$。

> 证明状态：**sketch**。原文只给证明思路（Barr–Beck + 引理 7.8 造正则表示 + 定义 7.9 的余核实现 $P\otimes_AM$），最后取 $X$ 的极限得 $C\cong\mathrm{Mod}_A$；本卡不复述技术细节。

出处：`A p.20`

## 常见误解

- 「张量范畴」有歧义：本书指对称幺半范畴（脚注 24 提醒有人只指幺半），且对称结构是 data——平凡符号规则与 Koszul 符号规则给出不同的 $\mathrm{Aut}^\otimes$（脚注 25）。
- 「忠实」是强假设，不能省：没有它，重构出的是单子/幺半群而非群；几何 Satake 中正是靠 $\omega(IC_\mu)\ne0$ 来验证忠实（命题 12.3 用分解定理）。
- $G$ 依赖 $\omega$：同一 $C$ 上两个不等价的纤维函子给出同构但不同的群，$\pi_1^{\mathrm{Tan}}$ 的记号总伴随一个选定的 $\omega$。
- 本书 $\Vect$ 恒指有限维向量空间（脚注 29）；把无限维表示纳入会破坏正合性与刚性的框架。

## 相关卡

[代数包络](../concepts/algebraic-envelope.md) · [约化 $\iff$ 表示范畴半单](../concepts/reductive-iff-semisimple.md) · [Satake 范畴 $\mathrm{Sat}_G$](../concepts/satake-category.md) · [用 Tannaka 重构认出 $G^\vee$](../derivations/tannaka-recover-g.md)

## 出处（印刷页）

- A p.20（A p.20）
- A p.21（A p.21）
- A p.20（A p.20）

> 说明：据底本 pp.20–22（§7 定理 7.1、术语表 7.2、定义 7.3–7.9、引理 7.6/7.8）改写；术语照 `work/glossary.tsv`（neutral Tannakian category 中性 Tannakian 范畴、fiber functor 纤维函子）。
