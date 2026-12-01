# ch10a 块交稿报告

块：第 10 章开头（原书 pp.167–175，§10.1–§10.3；底本 PDF p-179–p-187）
译稿：`源码/chunks/ch10a.tex`（311 行、21 100 字符、汉字 3 904 个）
编译：`tools/check_chunk.py ch10a` → **error 0 / undefined 0 / missing char 0 / Overfull 0**（Underfull 1，为末页短行，不处理）；`check_ch10a.pdf` 共 **8 页**

---

## 1. 结构对照（原书编号一处不缺）

| 原书编号 | 中文标题 | 原书页 | 译稿位置 |
| --- | --- | --- | --- |
| 章导语 | —（共形块研究的续篇、泛函实现观点、$\mathbb{P}^1$ 三点） | 167 | `\chapter{共形块 II}\label{ch:10}` 后 1 段 |
| §10.1 | 多点 | 167 | `\section` + `sec:10.1` |
| 10.1.1 | 定义（$C_V(X,(x_i),(M_i))_{i=1}^n$） | 167 | `\statement{定义}{10.1.1}{}`＋`thm:10.1.1` |
| — | 曲线上的插入点示意图（原书无编号、无图注） | 167 | `center`＋TikZ，图下 `\srcpage{167}` |
| 10.1.2 | 对偶定义（$U_\Sigma(V)$、$\mathcal Y^\vee_{M,x_i}$、余不变量） | 167–168 | `\para{10.1.2}{对偶定义}` |
| 10.1.3 | 非整分次的情形（$\tau_i$、$\mathcal M_{(x_i,\tau_i)}$） | 168 | `\para{10.1.3}{非整分次的情形}` |
| 10.1.4 | 模函子（函子、稳定曲线、因子化） | 168 | `\para{10.1.4}{模函子}` |
| 10.1.5 | 扭共形块（$\mathcal M^{\mathcal P}$、$\mathcal Y^{\mathcal P}_{M,x}$） | 168–169 | `\para{10.1.5}{扭共形块}` |
| 10.1.6 | 定义（$\mathcal P$-扭共形块空间 $C^{\mathcal P}_V$ 与 $H^{\mathcal P}_V$） | 169 | `\statement{定义}{10.1.6}{}`＋`thm:10.1.6` |
| 10.1.7 | 一般情形（$\Aut_+\OO\ltimes G^+(\OO)$、$\mathcal Y^{\mathcal P,\phi}_{M,(x,\tau)}$） | 169 | `\para{10.1.7}{一般情形}` |
| §10.2 | 共形块的函子性 | 169 | `\section` + `sec:10.2` |
| (10.2.1) | 定义式 | 170 | `eq:10.2.1` |
| 10.2.1 | 引理（$C_W\hookrightarrow C_V$） | 170 | `\statement{引理}{10.2.1}{}`＋`thm:10.2.1` |
| 10.2.2 | 例（$\mathrm{Vir}_c\to V$、$V_k(\fg)$ 的 $\fg\otimes\C[X\setminus\{x_i\}]$-不变泛函） | 170 | `\statement{例}{10.2.2}{}`＋`thm:10.2.2` |
| §10.3 | 手征关联函数 | 171 | `\section` + `sec:10.3` |
| 10.3.1 | 定理（在 $y$ 处插入真空得典范同构） | 171 | `\statement{定理}{10.3.1}{}`＋`thm:10.3.1` |
| 10.3.2 | 证明（$n=1$、$M_1=V$；$\tilde\varphi_y$ 的构造） | 171–173 | `\statement{证明}{10.3.2}{}`＋`thm:10.3.2` |
| (10.3.1) | $Z=\{x\times X\}\cup\Delta\subset X^2$ | 172 | `eq:10.3.1` |
| — | $Z$ 与其形式邻域示意图（原书无编号、无图注） | 173 | `center`＋TikZ，图下 `\srcpage{173}` |
| 10.3.3 | 定理（$\widehat Z$ 上的正则截面必延拓） | 173 | `\statement{定理}{10.3.3}{}`＋`thm:10.3.3` |
| 10.3.4 | 证明（$p$、$\Delta_n$、$p_n$、$\mathcal E_n$） | 173 | `\statement{证明}{10.3.4}{}`＋`thm:10.3.4` |
| 10.3.5 | 两点函数（(10.3.2)–(10.3.5)） | 173–174 | `\para{10.3.5}{两点函数}`＋`eq:10.3.2`–`eq:10.3.5` |
| 10.3.6 | $n$ 点函数（(10.3.6)–(10.3.10)、交换图） | 175 | `\para{10.3.6}{$n$ 点函数}`＋`eq:10.3.6`–`eq:10.3.10` |

**块边界**：起于 `\chapter{共形块 II}\label{ch:10}`（含 p.167 章导语），止于 p.175 末句「……沿两两对角线取极点的层的截面，实现了 $\mathcal V^*_x$ 与 $C(X,x,V)$。」§10.3 在本块内收尾，未越入 p.176。

---

## 2. 公式核对清单（逐条对页面图 p-179…p-187，非文字层）

文字层把花体丢成直立体（`Mi`、`V`、`W`、`P`），把上下标拍平（`L0 Mi`、`D×xi`），并把 $\boxtimes$ 讹成 `⊠`/丢字。以下每式均按页面图写：

- ✔ 定义 10.1.1：$\varphi$ 是 $\bigotimes_{i=1}^n\mathcal M_{i,x_i}$ 上的线性泛函；条件式为 $\langle\varphi,A_1\otimes\cdots\otimes(\mathcal Y_{M_i,x_i}\cdot A_i)\otimes\cdots\otimes A_n\rangle$，$i=1,\dots,n$；要求这些 $\mathcal V^*|_{D_{x_i}^\times}$ 截面延拓为 $X\setminus\{x_1,\dots,x_n\}$ 上**同一个**正则截面（p-179）
- ✔ 10.1.2：$U_\Sigma(V)=\Gamma(\Sigma,h(V^r))$；典范映射 $\Gamma(\Sigma,h(V^r))\to\bigoplus_{i=1}^n\Gamma(D_{x_i}^\times,h(V^r))$；$\Sigma=X\setminus\{x_1,\dots,x_n\}$；同态 $U_\Sigma(V)\to\bigoplus_{i=1}^n U(\mathcal V_{x_i})$（花体在 $U(\cdot)$ 内，放大 ×4 核实）；$\mathcal Y^\vee_{M,x_i}:U(\mathcal V_{x_i})\to\End\mathcal M_{i,x_i}$，$\mu\mapsto\Res_{x_i}\langle\mathcal Y_{M_i,x_i},\mu\rangle$；$C_V=\Hom_{U_\Sigma(V)}(\bigotimes_{i=1}^n\mathcal M_{i,x_i},\C)$；$H_V$ 为对 $U_\Sigma(V)$ 作用的商（p-180）
- ✔ 10.1.3：$\mathcal M_{(x_i,\tau_i)}$ 是 $\Aut_{x_i,\tau_i}$-扭；截面 $\mathcal Y_{M_i,(x_i,\tau_i)}$；$C_V(X,(x_i),(\tau_i),(M_i))_{i=1}^n$、$H_V(\cdots)$（p-180）
- ✔ 10.1.4：$(M_i)_{i=1}^n\mapsto C_V(X,(x_i),(M_i))_{i=1}^n$；文献 [Seg2, Fe2, Gaw, Z2, BaKi]；$L_k(\fg)$、$L_c(p,q)$ 有限维 [FFu2, BFM, TUY]（p-180）
- ✔ 10.1.5：$\Vir\ltimes\widehat\fg$、$\Der_0\OO\ltimes\fg(\OO)$、$\Aut\OO\ltimes G(\OO)$、$\widehat{\mathcal P}$、$\mathcal M^{\mathcal P}$、$\mathcal Y^{\mathcal P}_{M,x}$ 是 $(\mathcal V^{\mathcal P})^*|_{D_x^\times}$ 的 $\End\mathcal M^{\mathcal P}_x$-值截面（p-181）
- ✔ 定义 10.1.6：$C^{\mathcal P}_V(X,(x_i),(M_i))_{i=1}^n$ 为 $\bigotimes_{i=1}^n\mathcal M^{\mathcal P}_{i,x_i}$ 上泛函；式同 10.1.1 但换 $\mathcal Y^{\mathcal P}$、$(\mathcal V^{\mathcal P})^*$；$H^{\mathcal P}_V$ 为对 $U^{\mathcal P}_\Sigma(V)$（§9.5.3）的商，$\Sigma=X\setminus\{x_1,\dots,x_n\}$（p-181）
- ✔ 10.1.7：$\Aut_+\OO\ltimes G^+(\OO)$、$\phi:G\simeq\mathcal P_x$、$\widehat{\mathcal P}^\phi_{(x,\tau)}$、$\mathcal M^{\mathcal P,\phi}_{(x,\tau)}$、$\mathcal Y^{\mathcal P,\phi}_{M,(x,\tau)}$ 是 $(\mathcal V^{\mathcal P})^*|_{D_x}$ 的截面；末句「把仿射代数 $\widehat\fg$ 换成海森堡李代数 $\mathcal H$」（p-181）
- ✔ (10.2.1)：$\langle\varphi,A_1\otimes\cdots\otimes(\mathcal Y^W_{M_i,x_i}\cdot A_i)\otimes\cdots\otimes A_n\rangle$，$i=1,\dots,n$；延拓为 $\varphi_{A_1,\dots,A_n}\in\mathcal W^*(X\setminus\{x_1,\dots,x_n\})$；投影到 $\mathcal V^*$ 后在 $D_{x_i}$ 上等于同式换 $\mathcal Y^V$；$\varphi:\bigotimes_{i=1}^n\mathcal M_{x_i}\to\C$（p-182）
- ✔ 引理 10.2.1：$C_W(X,(x_i),(M_i))_{i=1}^n\hookrightarrow C_V(X,(x_i),(M_i))_{i=1}^n$（p-182）
- ✔ 例 10.2.2：$\mathrm{Vir}_c\to V$；$C_V\hookrightarrow C_{\mathrm{Vir}_c}$；$\Vect(X\setminus\{x_1,\dots,x_n\})$ 作用；$V_k(\fg)$、$k\ne-h^\vee$、$\fg\otimes\C[X\setminus\{x_1,\dots,x_n\}]$-不变泛函；$U(V_k(\fg))$ 为「$V_k(\fg)$ 的全部顶点算子的 Fourier 系数构成的大李代数」（p-182）
- ✔ §10.3 开头：$L_0^{M_i}$、$\mathcal M_1\boxtimes\cdots\boxtimes\mathcal M_n$、$(\mathcal M_1\boxtimes\cdots\boxtimes\mathcal M_n)^*$、$\mathring{X}^n=X^n\setminus\Delta$（p-183）
- ✔ 手征关联函数：$\langle\varphi_{y_1,\dots,y_n},A_1\otimes\cdots\otimes A_n\rangle$ 与记法 $\langle A_1(y_1)\cdots A_n(y_n)\rangle$（p-183）
- ✔ 定理 10.3.1：$C_V(X,(x_1,\dots,x_n,y),(M_1,\dots,M_n,V))\simeq C_V(X,(x_1,\dots,x_n),(M_1,\dots,M_n))$，限制到 $\mathcal M_{1,x_1}\otimes\cdots\otimes\mathcal M_{n,x_n}\otimes|0\rangle$（p-183）
- ✔ 证明 10.3.2：$\varphi_A$；$\tilde\varphi_y\in(\mathcal V_x\otimes\mathcal V_y)^*$，$\langle\tilde\varphi_y,A\otimes B\rangle=\varphi_A(B)$；$\langle\tilde\varphi_y,A\otimes|0\rangle\rangle=\langle\varphi,\mathcal Y_x(|0\rangle)\cdot A\rangle=\langle\varphi,Y(|0\rangle,y-x)\cdot A\rangle=\langle\varphi,A\rangle$（p-183）
- ✔ p-184 四式：$\langle\tilde\varphi_y,A\otimes B\rangle=\langle\varphi,Y(B,y-x)\cdot A\rangle$；$\langle\tilde\varphi_y,(\mathcal Y_x(C)\cdot A)\otimes B\rangle=\langle\varphi,Y(B,y-x)Y(C,t_x)\cdot A\rangle$；$\langle\tilde\varphi_y,A\otimes(\mathcal Y_y(C)\cdot B)\rangle=\langle\varphi,Y(Y(C,t_y)\cdot B,y-x)\cdot A\rangle$；$Y(B,y-x)Y(C,t_x)=Y(C,t_x)Y(B,y-x)=Y(Y(C,t_y)\cdot B,y-x)$（因 $t_x-(y-x)=t_y$）
- ✔ p-184 两展开：$\sum_{n\le N}\langle\varphi,Y(B,y-x)C_{(n)}\cdot A\rangle t_x^{-n-1}$、$\sum_{m\le M}\langle\varphi,Y(C,t_x)B_{(m)}\cdot A\rangle(y-x)^{-m-1}$（$C_{(n)}$、$B_{(m)}$ 带括号下标）
- ✔ (10.3.1)：$Z=\{x\times X\}\cup\Delta\subset X^2$；$\widehat Z$（p-184）
- ✔ 定理 10.3.3 / 证明 10.3.4：$\mathcal E$、$s$、$p$、$\Delta_n$、$p_n$、$\mathcal E_n=\mathcal E|_{\Delta_n}$、$p^*\mathcal E\to(p_n)_*\mathcal E$（p-185）
- ✔ 10.3.5 与 (10.3.2)：$\varphi_2$、$\langle\varphi_2,A_1\otimes A_2\rangle=\langle\varphi,Y(A_1,z_1)Y(A_2,z_2)|0\rangle\rangle$、$\C[[z_1,z_2]][(z_1-z_2)^{-1}]$（p-186）
- ✔ (10.3.3)：$\mathcal V^*_x\hookrightarrow\Gamma_\nabla(D_x^2,(\mathcal V\boxtimes\mathcal V)^*(\infty\Delta))=\Hom_{D_x^2,\nabla}(\mathcal V\boxtimes\mathcal V,\OO_{X^2}(\infty\Delta))$（p-186）
- ✔ (10.3.4)：$C(X,x,V)\hookrightarrow\Gamma_\nabla(X^2,(\mathcal V\boxtimes\mathcal V)^*(\infty\Delta))=\Hom_{X^2,\nabla}(\mathcal V\boxtimes\mathcal V,\OO_{X^2}(\infty\Delta))$；另有映射 $C(X,x,V)\hookrightarrow\Gamma_\nabla(X,\mathcal V^*)=\Hom_{X,\nabla}(\mathcal V,\OO_X)$（p-186）
- ✔ (10.3.5)：$\mathcal V^*_x\to\Gamma_\nabla(D_x^2,\mathcal V^*_2)$、$C(X,x,V)\to\Gamma_\nabla(X^2,\mathcal V^*_2)$（p-186）
- ✔ 自举条件：$\langle\varphi,Y(A_1,z_1)Y(A_2,z_2)|0\rangle\rangle=\langle\varphi,Y(Y(A_1,z_1-z_2)\cdot A_2,z_2)|0\rangle\rangle$（p-186）
- ✔ (10.3.6)：$\langle\varphi_n,A_1(x_1)\otimes\cdots\otimes A_n(x_n)\rangle$（p-187）
- ✔ (10.3.7)：$\langle\varphi_n,A_1(z_1)\otimes\cdots\otimes A_n(z_n)\rangle=\langle\varphi,Y(A_1,z_1)\cdots Y(A_n,z_n)|0\rangle\rangle$，右端为 $\C[[z_1,\dots,z_n]][(z_i-z_j)^{-1}]_{i\ne j}$ 的元素（p-187）
- ✔ (10.3.8)：$\mathcal V^*_x\hookrightarrow\Gamma_\nabla(D_x^n,(\mathcal V^{\boxtimes n})^*(\infty\Delta))=\Hom_{D_x^n,\nabla}(\mathcal V^{\boxtimes n},\OO_{X^n}(\infty\Delta))$（$D_x^n=\Spec\C[[z_1,\dots,z_n]]$）（p-187）
- ✔ (10.3.9)：$C(X,x,V)\hookrightarrow\Gamma_\nabla(X^n,(\mathcal V^{\boxtimes n})^*(\infty\Delta))=\Hom_{X^n,\nabla}(\mathcal V^{\boxtimes n},\OO_{X^n}(\infty\Delta))$（p-187）
- ✔ (10.3.10)：$\langle\varphi_n,A_1(z_1)\otimes\cdots\otimes A_n(z_n)\rangle=\langle\varphi_{n-1},A_1(z)\otimes\cdots\otimes(Y(A_i,z_i-z_j)A_j)(z_j)\otimes\cdots\otimes A_n(z_n)\rangle$（p-187）
- ✔ 交换图：$C(X,x,V)\xrightarrow{\sim}\Gamma_\nabla(X^n,\mathcal V^*_n)$、$\mathcal V^*_x\xrightarrow{\sim}\Gamma_\nabla(D_x^n,\mathcal V^*_n)$，两条竖向箭头原书无标签，译稿亦不加（p-187）

---

## 3. 译注清单（5 条，均为页下脚注）

1. 定义 10.1.1 后：「同一个」正则截面与「各自延拓」的区别——把各点局部截面粘成一个整体亚纯截面。[来源：原书 p.168 首段]
2. §10.1.2 末：两个 $U$ 不是一回事（整体 $U_\Sigma(V)=\Gamma(\Sigma,h(V^r))$ 与单点 $U(\mathcal V_{x_i})$），由典范映射与留数 $\Res_{x_i}$ 相联。[来源：原书 p.168 §10.1.2]
3. 引理 10.2.1 后：嵌入方向 $C_W\hookrightarrow C_V$，$W$-共形块经 $\mathcal W^*\to\mathcal V^*$ 自动成为 $V$-共形块。[来源：原书 p.170 §10.2]
4. 定理 10.3.1 后：在 $y$ 插真空不改变共形块，同构即「去掉真空插入」；这是把 $n$ 点函数归结为 $\mathcal V^*_x$ 的出发点。[来源：原书 pp.171–172]
5. §10.3.6 交换图前：自举条件的用处——沿对角线把 $n$ 点函数化为 $(n-1)$ 点函数，再「除以」这些关系得到 $\mathcal V^*_n$。[来源：原书 p.175 §10.3.6]

---

## 4. 新增术语（已追加 glossary.tsv，14 条）

multiple points 多点｜functoriality 函子性｜modular functor 模函子｜chiral correlation function 手征关联函数｜stable curve 稳定曲线｜normalization 正规化｜double point 二重点｜formal completion 形式完备化｜formal neighborhood 形式邻域｜modification 修正｜projective limit 投射极限｜regular section 正则截面｜meromorphic section 亚纯截面｜analytic continuation 解析延拓

（trivialization 平凡化已见 ch09，未重复登记；「投射极限」沿用 ch07 §7.3 用法，不取「投影极限」）

---

## 5. 疑点与未决

- **原书无公式笔误**：`formula-fixes.tsv` 只留表头与两行「核对备查」（p.172 的 `|0\rangle\rangle` 双右尖括号是「内积括号＋右矢括号」，并非笔误；(10.3.3)/(10.3.8) 右端 $\Hom_{X^n,\nabla}$ 的层写在 $X^n$ 上而左端截面在 $D_x^n$ 上，原书如此，未改）。
- **两幅图均为原书无编号、无图注的示意图**，按 STYLE_GUIDE 用 TikZ 重画（p.167 亏格 2 曲线＋三点＋$M_1,M_2,M_n$ 引线；p.173 横线＋竖带＋斜带表示 $Z$ 的形式邻域），图下只给 `\srcpage`，不添图注（不增字）。
- **跨块引用**（定理 7.3.2、命题 7.3.4、定理 7.3.7、§7.3.8–§7.3.11、引理 3.4.5、定理 4.5.1、§9.2.5、§9.5.3、§19.6.5、§20.2.4、第 14 章、第 17 章、§A.2.3）按前章惯例直书编号，不用 `\ref`（目标块多无对应 `\label`，且 ch09 尚未入仓）。
- 章名依契约作「共形块 II」（原书 "Conformal Blocks II"）。
- 末页仅 5 行，属块末截断，非排版缺陷（正文由 ch10b 接续）。
