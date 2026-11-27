# Langlands 对偶群

> `satake17/concept/langlands-dual-group` · 轨道 O · 总览与主定理 · 状态 dev

> **先自测**：$G^\vee$ 究竟从哪里来，为什么它不只是根系数据上的一个形式对偶？

## 一句话

对偶群先由环面与根系数据对偶地定义，$G$ 与 $G^\vee$ 通常不同构；几何 Satake 把它变成可构造的对象：$\mathrm{Sat}_G$ 的纤维函子自同构群就是 $G^\vee$，对偶两次回到 $G$。

## 定义

设 $G$ 为约化群，$T\subset G$ 为极大环面。若 $T=\mathbb C^n/\Lambda$（$\Lambda$ 为格），定义对偶环面 $T^\vee=(\mathbb C^n)^*/\Lambda^*$，$\Lambda^*$ 为对偶格；一般 $G$ 的 Langlands 对偶群 $G^\vee$ 由对偶根系数据确定：$X^*(T^\vee)=X_*(T)$、$X_*(T^\vee)=X^*(T)$，正根与正余根互换。几何 Satake 给出不依赖这些选择的构造：$G^\vee\cong\mathrm{Aut}^\otimes(H^\bullet)$。

**记号**：$G^\vee$：Langlands 对偶群；$X^*(T)$、$X_*(T)$：特征标、余特征标格；$H^\bullet:\mathrm{Sat}_G\to\mathrm{Vect}_k$：纤维函子。

## 要点（为什么需要它）

1. 环面情形是 Fourier 对偶的代数版：$T=\mathbb C^n/\Lambda$ 的对偶是 $(\mathbb C^n)^*/\Lambda^*$；对 $T=(\mathbb C^\times)^r$ 得到 $T^\vee=(\mathbb C^\times)^r$，但对偶交换权与余权。
2. 一般约化群用对偶根系数据定义：根与余根互换、权与余权互换；这解释了 $SL_n\leftrightarrow PGL_n$、$SO_{2n+1}\leftrightarrow Sp_{2n}$、$SO_{2n}\leftrightarrow SO_{2n}$ 的对偶表（例 1.2）。
3. $(G^\vee)^\vee\cong G$，但对偶不保持同构型：$G$ 与 $G^\vee$ 可以完全不同（$GL_n$ 自对偶只是特例）。
4. 几何 Satake 的意义在于把「定义」升级为「构造」：$\mathrm{Sat}_G$ 连同纤维函子 $H^\bullet$ 经 Tannaka 重构给出 $G^\vee$，无需预先选环面与根系；底本因此说这是「从 $G$ 到 $G^\vee$ 的桥，而且是仅有的桥之一」。
5. $G^\vee$ 不作为底域 $k$ 上的代数群出现：几何在 $\mathbb C$ 上做，表示取在系数环 $R$ 上（如 $R=\mathbb C$ 或 $\overline{\mathbb Q}_\ell$）；把它当成 $k$-群谈 $k$-点会出问题。

## 核心公式

$$
T=\mathbb C^n/\Lambda\;\Longrightarrow\;T^\vee=(\mathbb C^n)^*/\Lambda^*X^*(T^\vee)=X_*(T),\qquad X_*(T^\vee)=X^*(T)G^\vee\cong\mathrm{Aut}^\otimes(H^\bullet)
$$

$$
X^*(T^\vee)=X_*(T),\qquad X_*(T^\vee)=X^*(T)
$$

$$
G^\vee\cong\mathrm{Aut}^\otimes(H^\bullet)
$$

## 定理与证明（或缺口）

### 例 1.2（对偶对照表）

$GL_n\leftrightarrow GL_n$、$SL_n\leftrightarrow PGL_n$、$SO_{2n+1}\leftrightarrow Sp_{2n}$、$SO_{2n}\leftrightarrow SO_{2n}$，且 $(G^\vee)^\vee\cong G$。

> 证明状态：**none**。

出处：`A p.2`

## 常见误解

- $G^\vee$ 不是「$G$ 的表示范畴的对偶」这么简单：必须带上纤维函子才能用 Tannaka 重构；只说「两个范畴等价」造不出群。
- 对偶交换根与余根，因此也交换单根与单余根；把 $G$ 的根系数据原样搬给 $G^\vee$ 会得到错误的正根与错误的部分旗簇。
- 底本定理 1.1 的 $k$ 既是底域、又被脚注当作系数环（脚注写「arbitrary ring $k$」），讲对偶群时容易误以为 $G^\vee$ 定义在 $k$ 上；实际 $G^\vee$ 是复群（或 $\overline{\mathbb Q}_\ell$-群），$k$ 只决定表示取在哪个环上。
- $SL_n$ 的对偶是 $PGL_n$ 而不是 $SL_n$；$GL_n$ 自对偶是特例，不能用 $GL_n$ 的经验推一般约化群。

## 相关卡

[几何 Satake 定理](../concepts/geometric-satake.md) · [Satake 范畴 $\mathrm{Sat}_G$](../concepts/satake-category.md) · [仿射 Grassmann 簇](../concepts/affine-grassmannian.md) · [Schubert 胞腔与维数公式 $\langle2\rho,\mu\rangle$](../concepts/schubert-cell.md)

## 出处（印刷页）

- A p.1–2（A p.2）
- A p.2（A p.2）

> 说明：据底本 §1（pp.1–2）与译注本 §1 改写；$k$/$R$ 同名问题沿用旗舰卡的译注，见 `资料卡/04-术语文献勘误.md`。
