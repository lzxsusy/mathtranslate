# ch11 块交稿报告

**块名**：ch11（第 11 章 自由场实现 I，原书 pp.187--202，§11.1--§11.4；底本 PDF pp.199--214）
**译稿**：`源码/chunks/ch11.tex`（438 行、43 569 字节、汉字 7 497 个；`\tag` 18 个、`\statement` 12 个、`\para` 14 个、`\zhnote` 3 条）
**编译**：`tools/check_chunk.py ch11` → `块 ch11 通过`，`error 0 | undefined 0 | missing char 0 | Overfull 0`；`_build/ch11/check_ch11.pdf` 共 **12 页**。

## 1. 结构对照

| 原书编号 | 中文标题 | 原书页 | 译稿位置 |
| --- | --- | --- | --- |
| 章导语 | 自由场实现的总纲、半无限几何、第 13--14 章的应用 | 187 | `ch11.tex:4--6` |
| §11.1 | 想法 | 187 | `ch11.tex:8` |
| 11.1.1 | 共形嵌入（式 (11.1.1)） | 187 | `ch11.tex:10` |
| 11.1.2 | 注：物理观点（自由玻色场 vs WZW） | 188 | `ch11.tex:25` |
| 11.1.3 | 顶点代数与微分算子 | 188 | `ch11.tex:27` |
| 11.1.4 | 引理：同态与共形维数 1 的顶点算子 | 188 | `ch11.tex:29` |
| 11.1.5 | 证明 | 188--189 | `ch11.tex:31` |
| 11.1.6 | 无标题段：$U(W)$ 与 $\widehat\fg\to U(W)$ | 189 | `ch11.tex:40` |
| §11.2 | 有限维情形（含外尔代数、式 (11.2.1)） | 189 | `ch11.tex:46` |
| 11.2.1 | 例：$\fsl_2$、$\mathbb P^1$、$B_-$、大胞腔 $U$ | 190 | `ch11.tex:68` |
| 11.2.2 | 习题（式 (11.2.2)） | 190 | `ch11.tex:81` |
| 11.2.3 | 旗流形（式 (11.2.3)、大胞腔、$N_+$） | 190 | `ch11.tex:94` |
| 11.2.4 | Verma 模与反变 Verma 模 | 191 | `ch11.tex:110` |
| 11.2.5 | 注：反自同构 $\omega$ 与反变模 | 192 | `ch11.tex:133` |
| 11.2.6 | $\C[N_+]$ 与 $M_\chi^*$ 的等同 | 192 | `ch11.tex:144` |
| 11.2.7 | 注：整权、线丛 $\mathcal L_\chi$、扭微分算子层 | 193 | `ch11.tex:179` |
| 11.2.8 | 习题（式 (11.2.4)） | 193 | `ch11.tex:183` |
| 11.2.9 | 外尔代数的表示（式 (11.2.5)--(11.2.7)） | 194 | `ch11.tex:190` |
| 11.2.10 | 例：$S=T^*V$ 与三种拉格朗日子空间（式 (11.2.8)） | 194 | `ch11.tex:208` |
| 11.2.11 | 扭 Verma 模 | 195 | `ch11.tex:221` |
| §11.3 | 无限维情形 | 195 | `ch11.tex:235` |
| 11.3.1 | 广义旗流形 | 195--196 | `ch11.tex:237` |
| 11.3.2 | 仿射代数的情形（式 (11.3.1)、(11.3.2)） | 196 | `ch11.tex:249` |
| 11.3.3 | 半无限旗流形 | 197 | `ch11.tex:270` |
| 11.3.4 | 无限维大胞腔上的向量场 | 199 | `ch11.tex:296` |
| 11.3.5 | 注：$\Fun\mathcal K$ 与 $\Vect\mathcal K$ 的级数描述 | 199--200 | `ch11.tex:323` |
| 11.3.6 | $L\fsl_2$ 的作用（式 (11.3.3)--(11.3.6)） | 200 | `ch11.tex:339` |
| 11.3.7 | 海森堡顶点代数（式 (11.3.7)、(11.3.8)） | 201 | `ch11.tex:384` |
| 11.3.8 | 引理（式 (11.3.9)） | 201 | `ch11.tex:398` |
| 11.3.9 | 注：与费米顶点超代数 $\bigwedge$ 的对照、$\beta\gamma$-系统 | 201 | `ch11.tex:418` |
| 11.3.10 | 需要正规序 | 202 | `ch11.tex:422` |
| §11.4 | 文献注记 | 202 | `ch11.tex:432` |

## 2. 公式核对清单

逐式对照页面图（p-199 至 p-214）与文字层，**公式零改动**。打勾者为逐符号核对通过。

- ✔ (11.1.1) $C_W(X,(x_i),(M_i))_{i=1}^N\hookrightarrow C_V(X,(x_i),(M_i))_{i=1}^N$（两端下标 $i=1$、上标 $N$ 均在）。
- ✔ (11.2.1) $0\to\Fun U\to\mathcal D_{\le1}(U)\to\Vect U\to0$。
- ✔ (11.2.2) $e\mapsto\partial/\partial y$，$h\mapsto-2y\,\partial/\partial y$，$f\mapsto-y^2\,\partial/\partial y$。
- ✔ (11.2.3) $\fg=\fn_+\oplus\fh\oplus\fn_-$。
- ✔ (11.2.4) $e\mapsto\partial/\partial y$，$h\mapsto-2y\,\partial/\partial y+\nu$，$f\mapsto-y^2\,\partial/\partial y+\nu y$。
- ✔ (11.2.5) $A=A(S)=T^\bullet S/I$；$I$ 由 $\{a\otimes b-b\otimes a-(a,b)\cdot1\}$ 生成。
- ✔ (11.2.6) $[a,b]=(a,b)\cdot1$。
- ✔ (11.2.7) $M_L=\Ind^{A}_{\Sym^\bullet L}\C$。
- ✔ (11.2.8) $(a,b)=-(b,a)=\langle a,b\rangle$，$a\in V$，$b\in V^*$。
- ✔ (11.3.1) $\widehat\fg=\widehat\fn_-\oplus\widehat\fh\oplus\widehat\fn_+$，其中
  $\widehat\fn_-=(\fn_-\otimes1)\oplus(\fg\otimes t^{-1}\C[t^{-1}])$，
  $\widehat\fh=(\fh\otimes1)\oplus\C K$，
  $\widehat\fn_+=(\fn_+\otimes1)\oplus(\fg\otimes t\C[t])$。
- ✔ (11.3.2) $\fn_\pm[t,t^{-1}]\oplus\fh[t^{\mp1}]$。
- ✔ (11.3.3) $e_n\mapsto\partial/\partial x_n$，$h_n\mapsto-2\sum_{-i+j=n}x_i\,\partial/\partial x_j$，$f_n\mapsto-\sum_{-i-j+k=n}x_ix_j\,\partial/\partial x_k$。
- ✔ (11.3.4) $a(z)=\sum_{n\in\Z}a_nz^{-n-1}=\sum_{n\in\Z}(\partial/\partial x_n)z^{-n-1}$。
- ✔ (11.3.5) $a^*(z)=\sum_{n\in\Z}a_n^*z^{-n}=\sum_{n\in\Z}x_{-n}z^{-n}$。
- ✔ (11.3.6) $e(z)\mapsto a(z)$，$h(z)\mapsto-2a^*(z)a(z)$，$f(z)\mapsto-a^*(z)^2a(z)$。
- ✔ (11.3.7) $[a_n,a_m^*]=\delta_{n,-m}$，$[a_n,a_m]=[a_n^*,a_m^*]=0$。
- ✔ (11.3.8) $a_n|0\rangle=0\ (n\ge0)$，$a_n^*|0\rangle=0\ (n>0)$。
- ✔ (11.3.9)
  $Y(a_{n_1}\cdots a_{n_k}a_{m_1}^*\cdots a_{m_l}^*|0\rangle,z)
  =\prod_{i=1}^k\frac{1}{(-n_i-1)!}\prod_{j=1}^l\frac{1}{(-m_j)!}
  :\partial_z^{-n_1-1}a(z)\cdots\partial_z^{-n_k-1}a(z)\partial_z^{-m_1}a^*(z)\cdots\partial_z^{-m_l}a^*(z):$；
  乘积次序、阶乘分母、$\partial_z$ 的幂次、首尾冒号均与页面图一致。

无号公式亦逐条核对，未改：$[\partial/\partial y_i,y_j]=\delta_{ij}$；$B_-$ 与 $U$ 的矩阵式；$(v_a\cdot f)(y)=\partial_\varepsilon f(\exp(-\varepsilon a)y)|_{\varepsilon=0}$；$N_+$ 与 $\fb_\pm$；$V^\vee=\bigoplus_{\alpha\in A}V_\alpha^*$；$M_\chi=U(\fg)\otimes_{U(\fb_+)}\C_\chi$；两个 $U(\fg)$ 分解；$M_\chi^*=\Hom^{\mathrm{res}}_{U(\fb_-)}(U(\fg),\C_\chi)$；$(x\cdot f)(v)=f(\omega(x)\cdot v)$；$H^1$ 长链；$v_h\cdot y_\alpha=-\alpha(h)y_\alpha$ 与 $v_h\cdot\phi_{\mathrm e^\alpha}=\phi_{[h,\mathrm e^\alpha]}=\alpha(h)\phi_{\mathrm e^\alpha}$；$L\fsl_2=\fsl_2((t))$；$L\mathbb A^1$；$\mathcal K=\lim_{\longrightarrow}\mathfrak m^N$；$\mathfrak m^N\simeq t^N\C[[t]]=\Spec\C[x_m]_{m\ge N}$；$P_0+\sum_{n<0}P_nx_n$；$\sum_{n\in\Z}P_n\partial/\partial x_n$；$e_n=e\otimes t^n$ 及 $\exp(-\varepsilon e_n)$ 的矩阵式；$M\simeq\C[a_n]_{n<0}\otimes\C[a_m^*]_{m\le0}$；$[T,a_n]=-na_{n-1}$、$[T,a_n^*]=-(n-1)a_{n-1}^*$；$-2\sum_{n\in\Z}a_n^*a_{-n}$。

## 3. 原文笔误

正文**照排原文**，紧跟 `【原文如此】`，并以 `\zhnote` 说明；公式本身一字未改。

| 原书页 | 位置 | 原文 | 应为 | 依据 | 处理 |
| --- | --- | --- | --- | --- | --- |
| 192 | §11.2.5 注第 2 句 | 把 $\fn_+$ 的标准生成元 $f_i$ 送到 $\fn_+$ 的标准生成元 $e_i$ | 第一个 $\fn_+$ 应为 $\fn_-$ | $f_i$ 属 $\fn_-$，$e_i$ 属 $\fn_+$；页面图 p-204 放大裁图确认 | 照排 + `【原文如此】` + `\zhnote`；`ch11.tex:133`（注在 138 行） |
| 192 | §11.2.6 第 1 段 | the modified action of $\fh$ on $V$ remains diagonalizable | $V$ 应为 $\C[N_+]$ | 同页上下文只讨论 $\C[N_+]$，无另设的 $V$；页面图 p-204 裁图确认 | 照排 + `【原文如此】` + `\zhnote`；`ch11.tex:162`（注在 163 行） |
| 199 | §11.3.4 第 4 段 | $s_{\infty,M}:\Fun\mathcal K\to\Fun\mathfrak m^N$ | $s_{\infty,M}$ 应为 $s_{\infty,N}$ | 靶为 $\Fun\mathfrak m^N$，核由 $x_k,\ k<N$ 生成；$s_{\infty,M}$ 的靶是 $\Fun\mathfrak m^M$；页面图 p-211 裁图确认 | 照排 + `【原文如此】` + `\zhnote`；`ch11.tex:312`（注在 313 行） |

三条译注均以 `[译者按（无外部依据）：…]` 收尾；无外部文献依据。

## 4. 译注清单

1. §11.2.5：第一个 $\fn_+$ 应为 $\fn_-$，由根向量的标准约定即知（`ch11.tex:138`）。
2. §11.2.6：$V$ 应为 $\C[N_+]$，据上下文无另设的 $V$（`ch11.tex:163`）。
3. §11.3.4：$s_{\infty,M}$ 应为 $s_{\infty,N}$，靶与核的生成元对不上（`ch11.tex:313`）。

## 5. 新增术语

已向 `工程文件/work/glossary.tsv` **追加 18 条**，未改动既有行：

| 英文 | 中文 |
| --- | --- |
| flag manifold | 旗流形 |
| big cell | 大胞腔 |
| generalized Borel subalgebra | 广义 Borel 子代数 |
| semi-infinite flag manifold | 半无限旗流形 |
| formal loop space | 形式环路空间 |
| Lagrangian subspace | 拉格朗日子空间 |
| category $\mathcal O$ | 范畴 $\mathcal O$ |
| Schubert cell | Schubert 胞腔 |
| twisted Verma module | 扭 Verma 模 |
| contragredient Verma module | 反变 Verma 模 |
| scheme of infinite type | 无限型概形 |
| conformal embedding | 共形嵌入 |
| unipotent | 幂幺 |
| $\beta\gamma$-system | $\beta\gamma$-系统 |
| co-free | 余自由 |
| one-cocycle | 一上闭链 |
| anti-involution | 反自同构 |
| fermionic vertex superalgebra | 费米顶点超代数 |

## 6. 疑点与说明

1. **$\rho_k$ 不是笔误**：p.188 11.1.5「The fact that $\rho_k$ is a homomorphism」中的 $k$ 确为下标（页面图 p-200 放大裁图可见），照排，未登记、未加注。
2. **$A_\infty^{(m)}$ 的 $n\le m$**：p.198 原文为 $n\le m$，且与「$A_\infty^{(0)}$ 即 §9.4.4 的 $A_\infty$」自洽；照排，未登记。$x_i(t)=\sum_{n\le m}x_{i,n}t^{-n}$ 同此。
3. **11.2.11 末句**：原文「all maximal commutative subalgebras in $A$ arise this way」语法略怪，但数学意思清楚（$A$ 的极大交换子代数都如此得到）；按原意译，未加注。
4. **Clifford 代数记号**：本章 p.201 原文用 $\mathcal C$（`ch11.tex:418`），而 ch05a 译稿作 `\mathcal{C}l`；两处不一致，建议合册时统一（不影响本章编译）。
5. **页数显示**：`check_chunk.py` 打印「页数 ?」，是该脚本第 76 行正则 `r"Output written on .*?\((\d+) pages?"` 无 DOTALL、被 xelatex 日志中的长路径折行截断所致；日志末行与 PyMuPDF 均为 12 页，未改脚本。
6. **中文渲染目检**：本机 `convert_file` 走 poppler，缺 Adobe-GB1 时中文整页丢失；目检改用 PyMuPDF 渲染，PDF 本身无缺字。
7. **跨块引用**：第 13、14 章及 §2.1.2、§2.4.4、§4.1.1、§5.3.1、§9.4.4、§10.2.2、§12.1.1 等一律直书编号，未用 `\ref`，合册后不会出现 `??`。
