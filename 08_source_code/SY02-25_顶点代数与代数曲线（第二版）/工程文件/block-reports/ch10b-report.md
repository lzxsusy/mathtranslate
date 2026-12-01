# ch10b 块交稿报告

块：第 10 章 §10.4–§10.6（原书 pp.176–186；底本 PDF p-188–p-198）
译稿：`源码/chunks/ch10b.tex`（551 行、25 903 字符、汉字 4 410 个）
编译：`tools/check_chunk.py ch10b` → **error 0 / undefined 0 / missing char 0 / Overfull 0**；`check_ch10b.pdf` 共 **10 页**

---

## 1. 结构对照（原书编号一处不缺）

| 原书编号 | 中文标题 / 内容 | 原书页 | 译稿位置 |
| --- | --- | --- | --- |
| — | 承接 §10.3 的两句收尾（「泛函实现」之名；亏格零与海森堡两种特例） | 176 | 正文首段（不设小标题） |
| 10.3.7 | 注：$(\mathcal V^{\boxtimes n})^*$ 非拟凝聚，改用对偶层；与 de Rham 上同调的对偶 | 176 | `\statement{注}{10.3.7}{}` |
| 10.3.8 | 注：一般模的单值性与 Knizhnik–Zamolodchikov 方程 | 176 | `\statement{注}{10.3.8}{}` |
| §10.4 | 亏格零的共形块 | 176 | `\section`＋`sec:10.4` |
| 10.4.1 | 共形块空间（$H(\mathbb{P}^1,0,V)$ 一维） | 176–177 | `\para{10.4.1}{共形块空间}` |
| 10.4.2 | 泛函实现（(10.4.1)(10.4.2)） | 177 | `\para{10.4.2}{泛函实现}`＋`eq:10.4.1`、`eq:10.4.2` |
| 10.4.3 | 把 $\mathcal Y$ 延拓到 $\mathbb{P}^1$（$\mathcal Y_0$、$V^\vee$、$\mathbb{C}^\times$-扭） | 177–178 | `\para{10.4.3}{把 $\mathcal Y$ 延拓到 $\mathbb{P}^1$}` |
| 10.4.4 | 引理：$\langle\varphi,\mathcal Y_0\cdot C\rangle$ 延拓为 $\mathbb{P}^1$ 上亚纯截面 | 178 | `\statement{引理}{10.4.4}{}`＋`thm:10.4.4` |
| 10.4.5 | 在点 $\infty$ 附近的展开（(10.4.3)–(10.4.5)） | 178–179 | `\para{10.4.5}{在点 $\infty$ 附近的展开}` |
| 10.4.6 | 命题：反变模（(10.4.6)） | 179 | `\statement{命题}{10.4.6}{}`＋`eq:10.4.6` |
| 10.4.7 | 证明（(10.4.7) 与两条无编号恒等式） | 179 | `\statement{证明}{10.4.7}{}` |
| 10.4.8 | 另一证明（对合 $\omega$、(10.4.8)） | 179–180 | `\para{10.4.8}{另一证明}`＋`eq:10.4.8` |
| 10.4.9 | 注：$M^\vee$ 上的反变模结构 | 180 | `\statement{注}{10.4.9}{}` |
| 10.4.10 | 共形块（$C(\mathbb{P}^1,(0,\infty),(V,V^\vee))$、(10.4.9)） | 180 | `\para{10.4.10}{共形块}`＋`eq:10.4.9` |
| 10.4.11 | 局部性与结合性的新解释（(10.4.10)、两幅图、四个幂级数） | 180–181 | `\para{10.4.11}{局部性与结合性的新解释}`＋`eq:10.4.10` |
| 10.4.12 | 注：交织算子 $\binom{M_3}{M_2\,M_1}$、$V_\lambda(z)$ 的例子 | 181 | `\statement{注}{10.4.12}{}` |
| §10.5 | 海森堡共形块的泛函实现 | 182 | `\section`＋`sec:10.5` |
| 10.5.1 | 定义：多重微分层 $\Omega_r$ 与 $\Omega_\infty$（(10.5.1)） | 182 | `\statement{定义}{10.5.1}{}`＋`eq:10.5.1` |
| 10.5.2 | 注：局部坐标形式（(10.5.2)）、Grothendieck 的定义 | 182 | `\statement{注}{10.5.2}{}`＋`eq:10.5.2` |
| 10.5.3 | 命题：$\Pi_x^*\simeq\Omega_\infty(D_x)$ | 183 | `\statement{命题}{10.5.3}{}`＋`thm:10.5.3` |
| 10.5.4 | 证明（(10.5.3)(10.5.4)、单射性） | 183 | `\statement{证明}{10.5.4}{}` |
| 10.5.5 | $\Pi_x$ 与外尔代数（$\widetilde{\mathcal H}$、$\mathcal K_x$、过滤） | 183–184 | `\para{10.5.5}{$\Pi_x$ 与外尔代数}` |
| 10.5.6 | 引理：配对 $\widetilde{\mathcal H}_x^{(r)}\times\Omega_r(D_x^\times)\to\mathbb{C}$ 良定义 | 184 | `\statement{引理}{10.5.6}{}`＋`thm:10.5.6` |
| 10.5.7 | 证明（$r=2$ 的三段留数计算、(10.5.5)） | 184–185 | `\statement{证明}{10.5.7}{}`＋`eq:10.5.5` |
| 10.5.8 | 推广（$\widetilde{\mathcal H}_N$、$\bar H_x$、$\Omega_r^N(D_x^\times)$） | 185 | `\para{10.5.8}{推广}` |
| 10.5.9 | 命题：$C(X,x,\pi)\simeq\Omega_\infty(X)$ | 185 | `\statement{命题}{10.5.9}{}`＋`thm:10.5.9` |
| 10.5.10 | 证明（$\omega_n$ 的延拓、留数实现） | 185–186 | `\statement{证明}{10.5.10}{}` |
| — | 交换图（$C(X,x,\pi)$／$\Pi_x^*$／$\bar H_x^*$ 对 $\Omega_\infty$） | 186 | `tikzcd`，图下 `\srcpage{186}` |
| 10.5.11 | 零水平的情形（$\pi^0$、$\kappa=0$、$\widehat{\Sym}H^0(X,\Omega)$） | 186 | `\para{10.5.11}{零水平的情形}` |
| §10.6 | 文献注记 | 186 | `\section`＋`sec:10.6` |

**块边界**：起于承接 §10.3 的两句（p.176 首段，ch10a 止于其前一句），止于 p.186 §10.6 末句「……把黎曼面上解析函数的若干恒等式解释为此类关联函数。」**未写 `\chapter`**，不重复章标题与 §10.1–§10.3。

**编号统计**：15 条 `\tag` 公式（(10.4.1)–(10.4.10) 十条、(10.5.1)–(10.5.5) 五条）；10 个 `\para` 小标题；15 个 `\statement`（2 注＋定义 1＋引理 2＋命题 3＋证明 4＋注 3）；3 条 `\zhnote`；3 幅图。

---

## 2. 公式核对清单（逐条比对页面图 p-188–p-198）

| 编号 | 原书页 | 内容要点 | 结果 |
| --- | --- | --- | --- |
| (10.4.1) | 177 | $C(\mathbb{P}^1,(x_i),(V))_{i=1}^n\simeq C(\mathbb{P}^1,0,V)=\mathbb{C}\varphi_0$ | 一致 |
| (10.4.2) | 177 | $\langle\varphi_{z_1,\dots,z_n},A_1\otimes\cdots\otimes A_n\rangle=\langle\varphi_0,Y(A_1,z_1)\cdots Y(A_n,z_n)\vert 0\rangle\rangle$ | 一致（双尖括号照排） |
| (10.4.3) | 178 | $\mu_z(y)=e^{-zy^2\partial_y}\big((-z^{-2})^{-y\partial_y}\cdot y\big)$ | 一致（三层括号逐层核对） |
| (10.4.4) | 178 | $\langle\varphi,Y(R(\mu_u)A,u^{-1})\cdot C\rangle$ | 一致 |
| (10.4.5) | 179 | $R(\mu_u)=e^{uL_1}(-u^{-2})^{L_0}$ | 一致 |
| (10.4.6) | 179 | $\langle\widetilde Y(A,z)\cdot\varphi,C\rangle=\langle\varphi,Y(e^{zL_1}(-z^{-2})^{L_0}\cdot A,z^{-1})\cdot C\rangle$ | 一致 |
| (10.4.7) | 179 | $\widetilde Y(A,z)\widetilde Y(B,w)=\widetilde Y(Y(A,z-w)B,w)$ | 一致 |
| (10.4.8) | 179 | $\omega(A_{[n]})=(-1)^{\Delta+1}\sum_{m\ge0}\frac{1}{m!}(L_1^mA)_{[2\Delta-n-m-2]}$ | 一致（下标四项顺序逐个核对） |
| (10.4.9) | 180 | $\langle\Phi_{z_1,\dots,z_n,\infty},A_1\otimes\cdots\otimes A_n\otimes\varphi\rangle=\langle\varphi,Y(A_1,z_1)\cdots Y(A_n,z_n)\vert 0\rangle\rangle$ | 一致 |
| (10.4.10) | 180 | $\langle\Phi_{0,z,\infty},C\otimes A\otimes\varphi\rangle=\langle\varphi,Y(A,z)C\rangle$ | 一致 |
| (10.5.1) | 182 | 多重微分的投影条件 $\Omega^{\boxtimes n}(2\Delta)/\Omega^{\boxtimes n}(2\Delta-\Delta_{ij})\vert_{\Delta_{ij}}\simeq\Omega^{\boxtimes(n-2)}(2\Delta)\boxtimes\OO_{\Delta_{ij}}$ | 一致（下标 $ij$ 与 $\Delta_{ij}$ 核对） |
| (10.5.2) | 182 | $\omega_n(z_1,\dots,z_n)=\big(\omega_{n-2}(\dots\hat z_i\dots\hat z_j\dots)/(z_i-z_j)^2+\text{regular}\big)dz_i\,dz_j$ | 一致 |
| (10.5.3) | 183 | $\omega_n=\langle\varphi,b(z_1)\cdots b(z_n)\vert 0\rangle\rangle dz_1\cdots dz_n$ | 一致 |
| (10.5.4) | 183 | $\omega_n=\sum_{i_1,\dots,i_n\in\mathbb{Z}}\langle\varphi,b_{i_1}\cdots b_{i_n}\vert 0\rangle\rangle z_1^{-i_1-1}\cdots z_n^{-i_n-1}dz_1\cdots dz_n$ | 一致（指数 $-i_k-1$ 全对） |
| (10.5.5) | 184 | $\langle\omega,f_1\cdots f_n\rangle=\Res_{z_1=0}\cdots\Res_{z_n=0}f_1(z_1)\cdots f_n(z_n)\omega_n(z_1,\dots,z_n)$ | 一致 |

**另核的关键无编号式**：$V=\bigoplus_{n\ge0}V_n$ 且各 $V_n$ 有限维（p.176）；$U_{\mathbb{P}^1\setminus0}(V_0)$ 由 $A_{(n)}$（$n<0$）张成、$H(\mathbb{P}^1,0,V)=V_0/U_{\mathbb{P}^1\setminus0}(V_0)\cdot V_0$（p.176）；$\langle\varphi,\mathcal Y_0(\imath_t(A))\cdot C\rangle=\langle\varphi,Y(A,t)\cdot C\rangle$（p.177）；$V^\vee=\bigoplus_{n\ge0}V_n^*$（p.178）；$\mu_z(y)=(y+z^{-1})^{-1}-z=-\frac{z^2y}{zy+1}=-z^2y+z^3y^2-\cdots$（p.178）；换元后两条恒等式（p.179）；$\omega_2=\frac{\omega_0}{(z_1-z_2)^2}+\text{regular terms}$ 与 $\Res_{z_2=0}g(z_2)\omega_0\frac{\partial f(z_2)}{\partial z_2}dz_2=-\omega_0\Res fdg$（p.184）；$\widetilde{\mathcal H}^{(r)}$、$\widetilde{\mathcal H}_x^{(r)}$、$\Pi_x^{(r)}$ 三处 span 过滤式与商式（p.183–184）；$\pi^{(r)}$（p.184）；$\Omega_{r,\kappa=0}(X)$ 与 $b(z)b(w)=\frac{\kappa}{(z-w)^2}+\reg$（p.186）。均与页面图一致。

---

## 3. 译注清单（3 条，10 页／3 条，符合「每 2–3 页≤1 条」）

| # | 位置 | 落点 | 依据标注 |
| --- | --- | --- | --- |
| 1 | 命题 10.4.6 后 | 反变模的坐标倒换 $z\mapsto z^{-1}$ 与共形变换因子同时出现，转置的是「带因子的作用」而非原作用 | [来源：原书 p.190 公式 (10.4.5)–(10.4.6)] |
| 2 | 注 10.5.2 后 | 「自举条件」的直观读法：$\omega_{n-2}$ 是 $\omega_n$ 沿对角线的 $(z_i-z_j)^{-2}$ 系数 | [来源：原书 p.183 与 §4.5 公式 (4.5.6)] |
| 3 | 引理 10.5.6 前（(10.5.5) 后） | 留数次序自外向内，与 $\mathbb{C}((z_1))\cdots\mathbb{C}((z_{n-1}))[[z_n]]$ 的嵌套次序相配 | [来源：原书 p.184 公式 (10.5.5) 后的说明] |

无「无外部依据」类译注。

---

## 4. 新增术语（9 条，已追加至 `工程文件/work/glossary.tsv`）

| english | 中文 | 依据 |
| --- | --- | --- |
| polydifferential | 多重微分 | 定义 10.5.1「多重微分层 $\Omega_r$」（p.182） |
| symmetric group | 对称群 | 定义 10.5.1 条件 (1)（p.182） |
| diagonal | 对角线 | $\Delta$ 与 $\Delta_{ij}$ 的说法（p.182、p.184） |
| projective line | 射影直线 | §10.4.1「$\mathbb{P}^1$ 是射影直线」（p.176） |
| restricted dual | 限制对偶 | §10.4.3「限制对偶向量空间 $V^\vee$」（p.178） |
| degeneration | 退化 | §10.4.11「$\mathbb{P}^1$ 的三种退化」（p.181） |
| completed symmetric algebra | 完备对称代数 | 10.5.11「$\widehat{\Sym}H^0(X,\Omega)$」（p.186） |
| inverse system | 逆向系 | §10.5.1「层 $\Omega_r$ 构成逆向系」；其极限沿用 ch10a 已定的「投射极限」（p.182） |
| insertion point | 插入点 | §10.4.11「插入点 $z\in\mathbb{P}^1$」（p.180；ch10a 已用而未登记，此处补） |

---

## 5. 原文笔误与疑点（详见 `ch10b-formula-fixes.tsv`，共 6 条）

1. **p.184，(10.5.5) 后的说明**：$f_1(z_1)\cdots f_r(z_r)\omega_r(z_1,\dots,z_r)$ 的后半截写成 $\mathbb{C}((z_1))\cdots((z_n))$，$r$ 与 $n$ 混用。照排，已于公式后加【原文如此】。
2. **p.184，10.5.7 第二个留数式**：末行印成 $f_1(z_1)f_2(z_2)\omega_2$，而同一推导前一行与紧随其后的解释句均作 $f(z_1)f(z_2)\omega_2(z_1,z_2)$。照排，该行末尾加【原文如此】。
3. **p.176，注 10.3.7 末**：$H(X,x,V)$ 的 $V$ 印斜体，与同段前文的花体 $\mathcal V$ 不一致（所指为层 $\mathcal V$ 的共形块空间）。照排，不设标记。
4. **p.183，10.5.5**：$\mathfrak m_x^N\subset\mathcal K_x$ 处括注 $N\in\mathbb{Z}$，而后文过滤只用 $N\ge0$。照排，登记备查（判定为「$N$ 可为任意非负整数」的宽松写法，非笔误）。
5. **p.186，§10.6 末句**：原文 `identifes` 为 `identities` 之误，译文按「恒等式」处理，不设标记（英文字母层面的拼写，无法「照排」）。
6. **p.182，§10.5 开篇**：原文先说 $\pi$ 由 $b(z)$ 生成、$\Pi^*\twoheadrightarrow\Omega$，随即「取 $\lambda=0$，共形向量 $\omega_0=\frac12 b_{-1}^2$」。核对页面图：$\pi$ 即水平 $0$ 的海森堡顶点代数，与 10.5.11 的 $\pi^0$ 同一对象，非笔误，登记备查以免合册时被误改。

---

## 6. 图表与排版

- **图 1**（p.180）：三点共形块示意。$\mathbb{P}^1$ 画成两端圆头的长条，$z$ 处一个向上凸起的半椭圆「管」，管中一支向下的箭头（表示 $z$ 处的插入），$0$、$\infty$ 标在两端。
- **图 2**（p.181）：$\mathbb{P}^1$ 的四种退化。中央一个圆（四个 $\times$，标 $z,w,0,\infty$），三支箭头指向三种退化后的图形（左上两点对、右上上下两点、下方两点并排），对应三个形式幂级数。
- **图 3**（p.186）：交换图，`tikzcd` 三行两列（$C(X,x,\pi)$、$\Pi_x^*$、$\bar H_x^*$ 与 $\Omega_\infty(X)$、$\Omega_\infty(D_x)$、$\Omega_\infty(D_x^\times)$）。
- 三幅图均无编号图注（原书亦无），图下只给 `\srcpage{}`。
- 段内长公式改成独立显示：10.4.12 的 $C(\mathbb{P}^1,(0,z,\infty),(M_1,M_2,M_3^\vee))$ 与 $C_\pi(\mathbb{P}^1,(0,z,\infty),(\pi_\mu,\pi_\lambda,\pi_{-\lambda-\mu}))$ 原为行内式，会撑出 14.08pt／60.58pt 的 Overfull，改为 `\[ \]` 后 Overfull 归零；10.5.11 的两行等式原用 `align*`，改为单行显示（内容不变，两个等号都在），避免第二行等号错位。
- 脚注 3 条都落于被注段落所在页；`\begingroup\interfootnotelinepenalty=10000` 已置于块首。

---

## 7. 未决事项 / 合册注意

1. **章号**：本块不含 `\chapter`；`check_chunk.py` 因 `\setcounter{chapter}{9}`＋`\setcounter{section}{3}` 而把三节显示成 9.4/9.5/9.6，合入 `main.tex`（第 10 章）后即为 10.4/10.5/10.6，非错误。
2. **页数 10 对原书 11 页**：中文比英文紧凑，且本块无 p.181 那种跨页图表占位；逐页目视无挤压、无孤行。
3. **交叉引用**：块内 `\eqref`/`\ref` 全部有目标（`undefined 0`）；跨块引用（定理 4.5.1、§5.1.5、命题 5.1.6、定理 6.5.4、定理 7.3.2、§9.1.8、§9.2.11、§9.4.3 等）按全书惯例直书编号，不用 `\ref`。
4. **`\mathcal Y` 与 `Y`**：坐标无关的截面写花体 $\mathcal Y$（$\mathcal Y_0$、$\mathcal Y_{\mathbb{P}^1}$），算子写 $Y$；反变模的算子写 $\widetilde Y$。合册时勿统一。
5. **`|0\rangle\rangle`**：全块统一双尖括号（右矢的 $\rangle$＋配对的 $\rangle$），与 ch10a 一致。
