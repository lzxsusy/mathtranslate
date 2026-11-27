# $\mathrm{Sat}_G$ 的半单性与单对象 $IC_\mu$

> `satake17/deriv/satake-semisimple` · 轨道 F · 证明与 Mirković–Vilonen · 状态 dev · 8 步

> **要回答的问题**：为什么 $\mathrm{Sat}_G$ 的简单对象只有 $IC_\mu$，而这就足以让 $H^\bullet$ 成为忠实的纤维函子？

## 一句话

从 Schubert 分层与 $\mathrm{Gr}^\mu$ 平展单连通出发，把 $\mathrm{Sat}_G$ 的单对象收成 $IC_\mu$，再借分解定理证纤维函子忠实，从而得到中性 Tannakian 与 $\mathrm{Sat}_G\simeq\mathrm{Rep}\,\widetilde G$。

## 目标

证明 $\mathrm{Sat}_G$ 半单（命题 12.1）、$\omega=H^\bullet(\mathrm{Gr}_G;-)$ 正合忠实（12.3），并使 $(\mathrm{Sat}_G,\star,\omega)$ 成为中性 Tannakian（12.4）。

## 前提

- $\mathrm{Sat}_G=\mathrm{P}_{L^+G}(\mathrm{Gr}_G)$，$\omega=H^\bullet(\mathrm{Gr}_G;-)\colon\mathrm{Sat}_G\to\mathrm{Vect}$。
- $\mathrm{Gr}_G$ 按 $L^+G$-轨道分层：$\mathrm{Gr}^\mu=L^+G\cdot t^\mu L^+G$（$\mu\in X_*(T)^+$），$\mathrm{Gr}_{\le\mu}=\coprod_{\lambda\le\mu}\mathrm{Gr}^\lambda$；这些轨道称 Schubert 胞腔。
- 反常层的单对象形如 $IC(Y,\mathcal{L})$：$Y$ 为闭层、$\mathcal{L}$ 为 $Y$ 上的局部系统。

## 推导链

| # | 步骤 | 为什么 | 出处 | 可信度 |
|---|---|---|---|---|
| 1 | 单对象只可能是 $IC_\mu$：由引理 12.2，$\mathrm{Gr}^\mu$ 平展单连通，故其上的局部系统 $\mathcal{L}$ 必为常值；于是单对象为 $IC_\mu:=j^\mu_{!*}\mathbb{C}$，$j^\mu\colon\mathrm{Gr}^\mu\hookrightarrow\mathrm{Gr}_{\le\mu}$ 为包含。 | 反常层的单对象由「闭层 + 不可约局部系统」给出；局部系统既已常值，唯一候选就剩 $IC_\mu$，这一步把「分类单对象」化成「枚举 $L^+G$-轨道」。 | `A p.32` | A·原文明确写了 |
| 2 | 于是半单性等价于 $\operatorname{Ext}^1(IC_\mu,IC_\nu)=0$ 对一切 $\mu,\nu\in X_*(T)^+$ 成立。 | 在有足够单对象的 Abel 范畴里，半单当且仅当所有单对象之间的 $\operatorname{Ext}^1$ 消失；这一步把「范畴半单」翻译成「反常层之间的 $\operatorname{Ext}$ 计算」。 | `A p.32` | A·原文明确写了 |
| 3 | $\operatorname{Ext}^1(IC_\mu,IC_\nu)=0$：原文以「this is a fun argument with perverse sheaves and homological algebra that we did not go into」跳过，本卡只注明它可用 BBD 的权与支撑估计补出。 | $IC_\mu,IC_\nu$ 的反常度已知，$\operatorname{Ext}^1$ 可由反常 t-结构的截断与权估计计算；这是标准但非平凡的一步，故不能当作显然。 | `A p.32` | B·原文暗示、我们补的中间步 |
| 4 | $\omega$ 加性显然；在 $\mathrm{Sat}_G$ 半单后，加性即正合（每个短正合列分裂）。 | 半单范畴的短正合列都分裂，故加性函子把正合列送到正合列；这一步把「正合」化归为「加性」。 | `A p.32` | A·原文明确写了 |
| 5 | 忠实性化归为 $\omega(IC_\mu)\neq0$：半单下只需检查单对象，$\omega$ 在单对象上非零即忠实。 | 半单范畴中每个对象是单对象的直和，函子在单对象上非零当且仅当整体非零。 | `A p.32` | A·原文明确写了 |
| 6 | $\omega(IC_\mu)\neq0$：取拟射影 $X$，嵌入 $X\hookrightarrow\mathbb{P}^N$ 并向超平面投影得 $f\colon X\to\mathbb{P}^n$；由分解定理（定理 8.3），$IC(\mathbb{P}^n)$ 是 $f_*IC(X)$ 的直和项，而 $H^\bullet(IC(\mathbb{P}^n))$ 非平凡，故 $H^\bullet(IC(X))\neq0$。 | $\mathbb{P}^n$ 光滑故 $IC(\mathbb{P}^n)=\mathbb{C}[n]$，其上同调不消失；直和项的上同调不消失给出原对象上同调不消失。 | `A p.32` | A·原文明确写了 |
| 7 | 中性：单位 $1=IC_{e_0}$ 且 $\omega(1)\cong\mathbb{C}$，故 $(\mathrm{Sat}_G,\star,\omega)$ 是中性 Tannakian，$\mathrm{Sat}_G\simeq\mathrm{Rep}\,\widetilde G$ 对某个代数群 $\widetilde G$。 | Tannaka 重构要求刚性、对称幺半、$\mathbb{C}$-线性，外加线性正合忠实的纤维函数；前三条已在 §10–§11 建立，本步只补单位对象。 | `A p.33` | A·原文明确写了 |
| 8 | $\widetilde G$ 约化（命题 12.7）：$\mathrm{Rep}\,\widetilde G$ 半单当且仅当 $\widetilde G$ 约化（定理 9.8），故这只是 12.1 的改写。 | 定理 9.8 给出「特征 $0$ 上连通仿射群概形的表示范畴半单 $\iff$ 群约化」；$\mathrm{Rep}\,\widetilde G$ 半单，故 $\widetilde G$ 约化。 | `A p.33` | A·原文明确写了 |

## 结论

$\mathrm{Sat}_G$ 半单，单对象为 $IC_\mu$（$\mu\in X_*(T)^+$），$\omega$ 正合忠实；于是 $(\mathrm{Sat}_G,\star,\omega)$ 中性 Tannakian，$\mathrm{Sat}_G\simeq\mathrm{Rep}\,\widetilde G$ 且 $\widetilde G$ 约化。

## 缺口

- 第 3 步（$\operatorname{Ext}^1$ 消失）原文明确跳过，本卡未补证明，只说明可用 BBD 的权/支撑估计；这是本推导唯一的实质缺口。
- 第 6 步原文只写「$IC(\mathbb{P}^n)$ 的上同调非平凡」；本卡补出 $IC(\mathbb{P}^n)=\mathbb{C}[n]$ 一句（B 级），严格写法还需说明 $IC(X)$ 的直和项在 $f_*$ 下不消失。
- 第 7 步的 $e_0$ 是「最小余特征标」，底本脚注 35 自承是猜的（TODO: couldn’t read this part of the board）；本卡按惯例把它读作零余权，单位对象即 $IC_0$，此点存疑。

## 最容易讲错的地方

- 引理 12.2 是「平展单连通」（étale simply connected），不是拓扑单连通；因此局部系统常值，这一步不能换成「$\mathrm{Gr}^\mu$ 单连通」的拓扑说法。
- $\omega(IC_\mu)\neq0$ 靠分解定理与 $IC(\mathbb{P}^n)$ 的上同调，不是「显然非零」；省掉这一步忠实性就没有依据。
- 底本 p.32 第二条 bullet 句子残缺（generated under direct sum by finitely many objects it is not closed under tensor product），译文照残缺直译；不要据此推断 $\widetilde G$ 连通性的证明。

## 相关卡

[用 Tannaka 重构认出 $G^\vee$](../derivations/tannaka-recover-g.md) · [Satake 范畴 $\mathrm{Sat}_G$](../concepts/satake-category.md) · [反常层](../concepts/perverse-sheaf.md) · [反常分解定理](../concepts/decomposition-theorem.md) · [几何 Satake 定理](../concepts/geometric-satake.md)

## 出处（印刷页）

- A p.32–33（A p.32）

> 说明：按底本 §12 命题 12.1 及其证明（p.32）、命题 12.3（pp.32–33）、12.4 与 12.7（p.33）重排为推导链；第 3、6 步为补证或原文省略，已在 gaps 点名，未把 B 级步骤冒充原文。
