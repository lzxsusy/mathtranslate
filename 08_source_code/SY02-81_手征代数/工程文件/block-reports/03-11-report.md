# 块报告 · 03-11

## 1. 基本信息

- 底本：`C:\Users\admin\Downloads\bd_src\chunks_v2\03-11.txt`（436 行，23 406 字节，正文英文字符约 21 909）
- 原书印刷页：**p.231–p.238**（PDF 233–240），页标记 8 个
- 块首：`3.8.10. Theorem. (i) One has [d, d] = 0; hence d²_{A,α} = 0.`（p.231 首行）。本块不落在节首：§3.8 的 `\section{BRST（又称半无限）同调}` 已由 03-10 给出，故块首直接写 `\srcnum{3.8.10.}`，未写 `\chapter`/`\section`
- 块尾：`...This provides a canonical identification of the BRST homology from 3.8.14 (Variant) with those from 3.8.22.`（p.238）。p.238 下半页的 `3.9. Chiral differential operators` 及其导言段落属下一块 03-12（已核 `03-12.txt` 首行即 `3.9. Chiral diﬀerential operators`），本块未收录
- 交付：`源码/chapters/03-11.tex`（210 行，26 601 字节）
- 中文字数（汉字计）：**3425**（邻块 03-04 = 3483、03-05 = 3605、03-09 = 3353、03-10 = 3631，同量级）

## 2. 编号段落清单（共 16 个）

| 编号 | 页码 | 内容 |
|---|---|---|
| 3.8.10. | p.231 | **定理**：(i) $[\mathfrak{d},\mathfrak{d}]=0\Rightarrow d^2_{A,\alpha}=0$，DG 手征代数 $(A\otimes\mathcal{Cl},d_{A\otimes\mathcal{Cl}}+d_{A,\alpha})$ 记作 $\mathcal{C}_{\mathrm{BRST}}(L,A)$；(ii) (3.8.10.1) $\ell:L_\dagger\to\mathcal{C}_{\mathrm{BRST}}(L,A)$ 是 DG Lie$^*$ 代数态射；(iii) $\mathfrak{d}$ 在 $h(A\otimes\mathcal{Cl}^{(1)}[1])$ 中唯一、$d_{A,\alpha}$ 作为奇导子唯一；**注** (i)–(iv)（BRST 性质、$\mathcal{D}_X$-空间 $Y$ 上的逐字推广、$\varphi:A\to A'$ 的函子性、经典版本 1.4.24）；**证明**见 3.8.11–3.8.13 |
| 3.8.11. | p.231 | $d_{A,\alpha}\ell^{(-1)}=\ell^{(0)}$ 的计算：$\mu(\tilde\chi,\ell^{(-1)})\in P^{ch}_3(\{L,L^\circ,L\},A\otimes\mathcal{Cl})$ 的四项展开、限制到 $j_*(L\boxtimes L^\circ)\boxtimes L$、两个求和项在 $L\boxtimes L^\circ\boxtimes L$ 上消失、代 $\id_L$ 得 $\ell^{(0)}$ 与 $0$ |
| 3.8.12. | p.231–232 | 唯一性 (iii)：(a) 中心化子 $F=A\otimes\Sym(L[1])$（环滤过、$\gr h(A\otimes\mathcal{Cl})=h(A\otimes\mathcal{Cl}_c)$、$\psi(\bar v)$ 与 1.4.22）；(b) $h(A\otimes\mathcal{Cl}^{(a)})\to\Der^a(A\otimes\mathcal{Cl})\to\Hom(L[1],A\otimes\mathcal{Cl}^{a-1})$ 对 $a\ge 1$ 单射；脚注 67（$\Der^a$ 的含义） |
| 3.8.13. | p.232 | $[\mathfrak{d},\mathfrak{d}]=d_{A,\alpha}(\mathfrak{d})$ 消失：四等号链条 + 脚注 68；末句 3.8.10(ii) 由 3.8.11、3.8.13 推出，$\square$ |
| 3.8.14. | p.232 | **BRST 约化**在 $\mathrm{Ho}\mathcal{CA}(X)$ 中、正则性 $H^a_{\mathrm{BRST}}=0\,(a\ne 0)$；$\mathfrak{d}_N$ 给出 DG $\mathcal{C}_{\mathrm{BRST}}(L,A)$-模；$\mathcal{C}_{\mathrm{BRST}}(L,M)=M\otimes\mathcal{Cl}$ 及其上同调 = BRST（半无限）同调；**变体**（$x\in X$、$A^{as}_x\hat\otimes\mathcal{Cl}^{as}_x$、$\mathfrak{d}\in h_x(j_{x*}A\otimes\mathcal{Cl})$）；**注**（无典范 $j_{x*}\mathcal{Cl}$-模，需选 $\mathcal{Cl}^{as}_x$-模 $C$；$L_X\subset j_{x*}L$ 时取 Clifford 模的纤维） |
| 3.8.15. | p.232–233 | **经典极限**：递增滤过 $\Sym(L^\circ[-1])\cdot\Sym^{\le n}(L[1])$；(3.8.15.1) $\gr\mathcal{Cl}\xrightarrow{\sim}\mathcal{Cl}_c$；$\alpha_c:=\alpha\bmod A_0$、$\gr(A\otimes\mathcal{Cl})=(\gr A)\otimes\mathcal{Cl}_c$、$\ell\bmod A_0=(1.4.23.1)$；**引理** (3.8.15.2) $\gr\mathcal{C}_{\mathrm{BRST}}(L,A)\xrightarrow{\sim}\mathcal{C}_{\mathrm{BRST}}(L,\gr A)_c$ + 经典正则 $\Rightarrow$ 量子正则 |
| 3.8.16. | p.233 | **W-代数**：量子 Drinfeld–Sokolov 约化（[FBZ] 第 14 章）；2.6.8(a) 记号、$\alpha:\fn(\mathfrak{f})_{\mathcal{D}}\hookrightarrow\fg(\mathfrak{f})^\kappa_{\mathcal{D}}$、$U^\kappa$、$\alpha_\psi:=i\alpha+\psi\cdot 1_{U^\kappa}$、幂零性使 $\fn(\mathfrak{f})^\flat_{\mathcal{D}}$ 平凡化；**定理**（正则性，$W^\kappa:=H^0_{\mathrm{BRST}}$）；**注**（一般 $\kappa$ 由 2.6.8 第一个命题经 3.8.15） |
| 3.8.17. | p.233–234 | **Tate 线性代数框架**：$R\hat\otimes T^*=\Hom(T,R)$、$R\hat\otimes T^{*\hat\otimes n}$；拓扑包络代数与 PBW（脚注 69、70）；**注**（$U(L)^\flat$ 与 PBW 条件）；$T^\flat=T\oplus k$、**拓扑 Weyl 代数** $W=U(T)^\flat$、非退化时的 c-格描述与函子 $M\mapsto W\otimes_{W(V^\perp)}M$（全忠实、Kashiwara 引理变体、局部幂零）；对称配对得**拓扑 Clifford 代数** $\mathcal{Cl}=\mathcal{Cl}^{(\cdot)}$（脚注 71）、$\mathcal{Cl}^{(0)}=k$、$\mathcal{Cl}^{(\pm1)}$、$\mathcal{Cl}_{2(0)}$、$\mathcal{Cl}^{(0)}_2/k=\mathfrak{gl}(F)$（脚注 72）、$\mathcal{Cl}^{(0)}=\mathfrak{gl}(F)^\flat$ |
| 3.8.18. | p.234–235 | **命题**：拓扑中心扩张的典范同构 $\mathcal{Cl}^{(0)}\xrightarrow{\sim}\mathfrak{gl}(F)^\flat$；**证明**（$s_c,s_d$、开映射、$s_c-s_d=\tr$、在 $F\otimes F^*$ 上定义为两个乘法复合、连续性、$\square$） |
| 3.8.19. | p.235 | $\ad:L\to\mathfrak{gl}(L)$、**Tate 扩张** $L^\flat$ 为拉回；**注**（c-格 $P$ 的截面 $s_P$、$s_P|_{P'}=s_{P'}+\tr_{P/P'}$）；$\beta:L^\flat\to\mathfrak{gl}(L)^\flat\subset\mathcal{Cl}^{(0)}$、$\beta(1^\flat)=1_{\mathcal{Cl}}$；**BRST 数据** $\alpha(1^\flat)=-1_A$；(3.8.19.1) $\ell^{(0)}:=\alpha+\beta$；(3.8.19.2) $\ell:L_\dagger\to A\hat\otimes\mathcal{Cl}$ 与 $\ell^{(-1)}$；Chevalley 微分 $\delta$ 与 $\ad_{\ell^{(0)}}=[\delta,\ad_{\ell^{(-1)}}]$ |
| 3.8.20. | p.235–236 | **引理**：$a\otimes b\mapsto\ell^{(0)}(a)\cdot b-\ell^{(-1)}(a)\cdot\delta(b)$ 连续延拓为 (3.8.20.1) $\chi:L\hat\otimes L^*\to A\hat\otimes\mathcal{Cl}^{(1)}[1]$；**证明**（左理想 $U$、$P,Q$、$[\ell^{(0)}(a),b]-[\ell^{(-1)}(a),\delta(b)]=0$）；(3.8.20.2) $\mathfrak{d}=d_{A,\alpha}:=\chi(\id_L)$（BRST 荷）与 $d_{A,\alpha}$（BRST 微分） |
| 3.8.21. | p.236 | **定理**：(i) $[\mathfrak{d},\mathfrak{d}]=0$；(3.8.21.1) $\ell:L_\dagger\to\mathcal{C}_{\mathrm{BRST}}(L,A)$；(iii) $\mathfrak{d}$ 与 $d_{A,\alpha}$ 的唯一性；BRST 性质；**证明** (a)–(d)，$\square$ |
| 3.8.22. | p.236–237 | 离散 $A\hat\otimes\mathcal{Cl}$-模上的 $\mathfrak{d}_N$ 与 DG 模结构；固定 $C$ 得 $M$ 的 **BRST（半无限）同调复形**；**注** (i) 纯偶 $L$ 的扭；(ii) “最小” $A=U(L)^{-\flat}$；(iii) 离散 $L$（$s_d$，$\Sym(L[1])$）与紧 $L$（$s_c$，$\Sym(L^*[-1])$）两种分裂，有限维时相差特征标 $\tr\ad$、扭 $\det L$ |
| 3.8.23. | p.237 | 手征版与 Tate 版比较：$x\in X$、$j_x$、$L^\circ$；$L^\circ_{(x)}=\hat h_x(j_{x*}L^\circ)=(L_{(x)})^*$；$\mathcal{Cl}_\cdot$ 与 $\mathcal{Cl}_{(x)}$；3.7.22 的同构 $\mathcal{Cl}^{as}_x\xrightarrow{\sim}\mathcal{Cl}_{(x)}$；$r^\flat$ 的替代构造（脚注 73）、$\Xi^{sp\flat}_x$-拓扑、$r^\flat:\mathfrak{gl}(L)^\flat_{(x)}\to\mathfrak{gl}(L_{(x)})^\flat$；$L$ 为 Lie$^*$ 代数时 $L^\flat_{(x)}\cong(L_{(x)})^\flat$；手征 BRST 数据 $\Rightarrow$ $A^{as}_x$、$\alpha_{(x)}$；$(A\otimes\mathcal{Cl})^{as}_x=A^{as}_x\hat\otimes\mathcal{Cl}_{(x)}$ |
| 3.8.24. | p.237 | **引理**：(3.6.6.2) 的 $h_xj_{x*}A\otimes\mathcal{Cl}\to A^{as}_x\hat\otimes\mathcal{Cl}_{(x)}$ 把 (3.8.9.3) 送到 (3.8.20.2)；**证明**（BRST 性质 + 3.8.21(iii)），$\square$ |
| 3.8.25. | p.237–238 | 支撑在 $x$ 的分次 $j_{x*}A\otimes\mathcal{Cl}$-模范畴 $\simeq$ 离散 $A^{as}_x\hat\otimes\mathcal{Cl}_{(x)}$-模范畴；典范 BRST 微分被引理等同；3.8.14（变体）与 3.8.22 的 BRST 同调典范等同 |

无编号但已译出的段落：`Remarks.` ×1（3.8.10 后）、`Remark.` ×5（3.8.14 变体后、3.8.16 后、3.8.17 中心扩张后、3.8.19 截面后、3.8.22 后）、`Proof.` ×5（3.8.10、3.8.18、3.8.20、3.8.21、3.8.24）、run-in 小标题 `Variant.`（3.8.14）与 `经典极限`/`W-代数`/`Tate 线性代数框架中的 BRST`（3.8.15–3.8.17，源文为小型大写正体）、`Lemma.` ×2（3.8.15.2、3.8.20）、`Theorem.` ×2（3.8.16、3.8.21）、`Proposition.` ×1（3.8.18）；脚注 67–73 共 7 条。

## 3. 编号段落数核对（任务书 vs 源文）

任务书标“编号段落 16 个，首 3.8.10.，末 3.8.25.”。逐字核对源文：**确为 16 个**，行号（`03-11.txt`）为
2（3.8.10）、34（3.8.11）、50（3.8.12）、73（3.8.13）、88（3.8.14）、114（3.8.15）、156（3.8.16）、174（3.8.17）、240（3.8.18）、268（3.8.19）、327（3.8.20）、349（3.8.21）、367（3.8.22）、403（3.8.23）、424（3.8.24）、429（3.8.25）。

任务书提醒“编号段落数可能因源文折行把行首交叉引用或节标题行误计”。本块确实存在这一陷阱：**p.233、p.235、p.237 三页页眉**的 `3.8. BRST, ALIAS SEMI-INFINITE, HOMOLOGY` 各自独立成行且以 `3.8.` 开头，若按“行首 `3.8.`”朴素计数会多出 3 行（得 19）；它们是 running head，已按 STYLE_GUIDE §8 不译不抄，未写成 `\srcnum`。行首的交叉引用在本块没有（`3.8.x` 类引用都出现在句子内部）。故源文编号段落 16 个、`\srcnum` 16 个、任务书 16 个，三者一致。

另：`3.8.15.2`、`3.8.16`、`3.8.18`、`3.8.20`、`3.8.21` 在源文中作 `LEMMA.`/`THEOREM.`/`PROPOSITION.`（小型大写），按“编号段落内嵌定理环境”处理，编号与小标题同行，不另立无号 `\bdhead`。

## 4. 新术语（术语表未收，建议入库）

| english | 建议中译 | 依据 |
|---|---|---|
| BRST property | BRST 性质 | BRST 保留 |
| BRST charge | BRST 荷 | 术语表 charge→荷 |
| BRST reduction / regular reduction | BRST 约化 / 正则约化 | |
| semi-infinite homology | 半无限同调 | 术语表 semi-infinite→半无限 |
| associativity/Coisson algebra | Coisson 代数 | Coisson 保留 |
| coisson algebra isomorphism | Coisson 代数同构 | |
| Tate linear algebra | Tate 线性代数 | Tate 保留 |
| topological Weyl algebra | 拓扑 Weyl 代数 | Weyl 保留 |
| topological Clifford algebra | 拓扑 Clifford 代数 | Clifford 保留 |
| chiral Clifford algebra | 手征 Clifford 代数 | 沿用 03-10 |
| topological enveloping algebra | 拓扑包络代数 | 沿用 03-10 |
| simultaneous normalizer | 同时正规化子 | normalizer→正规化子 |
| central extension | 中心扩张 | |
| open map | 开映射 | |
| continuous section | 连续截面 | |
| character | 特征标 | |
| completed symmetric algebra | 完备对称代数 | |
| topological (super) vector space | 拓扑（超）向量空间 | |
| locally nilpotently | 局部幂零地 | 沿用 03-10 |
| fully faithful | 全忠实 | |
| c-lattice | c-格 | 沿用 02-08/02-10 |
| Tate extension | Tate 扩张 | Tate 保留 |
| contraction/contractible | 可缩 | |
| twisted enveloping algebra | 扭包络代数 | 沿用 03-10 |
| quantum Drinfeld–Sokolov reduction | 量子 Drinfeld–Sokolov 约化 | 人名保留 |
| W-algebra / W^κ | W-代数 | |
| classical limit | 经典极限 | |
| associated graded algebra | 相伴分次代数 | |
| ring filtration | 环滤过 | |
| dimension/degree | 次数 | degree→次数（与 03-10 一致） |
| odd derivation | 奇导子 | |
| support (supported at x) | 支撑（支撑在 $x$ 处） | |
| direct image / complement of a point | 像（$j_{x*}$）/ 余集 | |
| vanish | 消失 | |
| contractible topological Lie DG algebra | 可缩拓扑 Lie DG 代数 | |

## 5. 公式与源文不一致处（均已回看页面图 p233–p240）

1. **文本层上下标全部散行**：`03-11.txt` 把 $A\otimes\mathcal{Cl}$、$L^\circ[-1]$、$\mathfrak{gl}(F)^\flat$、$\ell^{(0)}_1$ 之类拆到相邻行，花体字母 $\mathcal{Cl}$、$\mathcal{D}$、$\mathfrak{gl}$、$\mathfrak{n}$、$\mathfrak{g}$、$\mathfrak{f}$ 全部丢字体信息。全部公式均按页面图（p233–p240.png）重建，未照抄文本层。
2. **3.8.11 的第四项**（p.231）：文本层作 `µ(µ(ℓ(−1) , ℓ(−1) ), δ|L◦[−1] 2)`，两个下标丢失。放大页面图（4 倍裁剪）读作 $\mu(\mu(\ell^{(-1)}_1,\ell^{(-1)}_3),\delta|_{L^\circ[-1]2})$，照录；同项的前一项为 $\mu(\ell^{(-1)}_1,\mu(\delta|_{L^\circ[-1]2},\ell^{(-1)}_3))$。**此处下标 $3$ 与相邻项的 $2$ 不对称，属原书排印，未擅改**，供统稿复核。
3. **(3.8.20.2) 的符号**（p.236）：文本层作 `d = dA,α := χ(idL)`，页面图（p238.png 放大）中等号左边是 **Fraktur $\mathfrak{d}$**、右边是斜体 $d_{A,\alpha}$。译文作 `\mathfrak{d}=d_{A,\alpha}:=\chi(\id_L)`，与 3.8.10 的 $[\mathfrak{d},\mathfrak{d}]=0$ 记号一致。
4. **$\mathcal{Cl}^0_2$ 而非 $\mathcal{Cl}^{(0)}_2$**（3.8.23，p.237）：文本层作 `Cl0 2`、`Cl0 (x)2`；放大页面图（p239.png 3.2 倍裁剪）确认上标是 **$0$**（无括号），故作 $\mathcal{Cl}^0_2$、$\mathcal{Cl}^0_{(x)2}$，与 3.8.17–3.8.18 的 $\mathcal{Cl}^{(0)}_2$ 写法不同——这是原书两处记号不统一，照录。
5. **$\mathcal{Cl}_\cdot$ 的下标点**（3.8.23 开头，p.237）：文本层作 `Let Cl be the graded chiral Clifford algebra`，放大后 $\mathcal{Cl}$ 后有下标点，作 $\mathcal{Cl}_\cdot$。
6. **$\mathcal{Cl}_{2(0)}$**（3.8.17，p.234）：文本层作 `Cl2(0)`，页面图确认下标为 $2(0)$，即同时正规化子 $\mathcal{Cl}_{2(0)}$，与 $\mathcal{Cl}^{(0)}_2$ 区别保留。
7. **(3.8.15.1)/(3.8.15.2) 与其余 4 个带号公式**：原书以 $\xrightarrow{\ \sim\ }$ 表示同构，已用 `\xrightarrow{\ \sim\ }`；8 个 `\tag` 与源文编号逐一对应（3.8.10.1、3.8.15.1、3.8.15.2、3.8.19.1、3.8.19.2、3.8.20.1、3.8.20.2、3.8.21.1）。
8. **3.8.11 第二个显示式**：源文 `µ(ℓ(−1)[ ]13, idL◦[−1]2) + µ(ℓ(−1)1, ad◦L 32)` 中 `[ ]_{13}` 与 `ad°_{L\,32}` 的角标以图为准，作 $\ell^{(-1)}[\,]_{13}$、$\ad^\circ_{L\,32}$。
9. **"Lie\*"**：源文概作 `Lie*`（星号上标），全块统一写 `Lie$^*$`（与 03-01 起各块一致），未作 `Lie^*` 数学模式，以免与星号运算混淆。
10. **p.231 首行之前的三行**（"This is the BRST charge…"）属 3.8.9，已由 03-10 译出，本块未重复收录。

## 6. 图表

无图、无表、无 TikZ 内容。块内只有公式与定理环境，未插入任何 `figure`/`table`/`tikzcd`。

## 7. 自检结果

| 项目 | 期望 | 实测 |
|---|---|---|
| `grep -c '\\srcnum'` | 16（源文三节… 实为 §3.8 内 16 个编号段落） | **16** |
| `grep -c '% \[p\.'` | 8（p.231–p.238） | **8** |
| `\srcnum` 编号 | 3.8.10.–3.8.25. 连号 | 连号无缺、无重 |
| 页标记编号 | 231,232,…,238 各一次 | 一致 |
| 花括号 | 平衡 | depth 收 0，最小值 0（转义 `\{`/`\}` 已跳过） |
| `\begin`/`\end` | 配对 | `equation*` 各 9 个，计数相等 |
| 双反斜杠 | 0 | **0** |
| Markdown 围栏 | 0 | **0** |
| `\documentclass` | 无 | 无 |
| `$` 定界符 | 偶数 | 998（偶） |
| 汉字数 | — | 3425（不含标点与公式） |

## 8. 跳过内容

1. **页眉**：p.233、p.235、p.237 页首的 `3.8. BRST, ALIAS SEMI-INFINITE, HOMOLOGY`，以及各偶数页页首的 `3. LOCAL THEORY: CHIRAL BASICS`，按 STYLE_GUIDE §8 不译不抄。
2. **页码**：各页页眉/页脚的数字（231–238）不录。
3. **块外内容**：p.231 顶部的 3.8.9 结尾段（属 03-10）；p.238 的 §3.9 标题及其导言段（属 03-12）。
4. **脚注**：7 条全部译出（67–73），未跳过。

## 9. 待确认

1. 3.8.11 第四个求和项的内层下标 $\ell^{(-1)}_3$（页面图如此，但与相邻项的 $\ell^{(-1)}_2$ 不对称），建议统稿时再放大原书 p.231 核对一次；若确为 $2$，只需改一个字符。
2. 3.8.23 中 $\mathcal{Cl}^0_2$ 与 3.8.17 的 $\mathcal{Cl}^{(0)}_2$ 记号不统一，已照录；若统稿要求统一，需全块回改并同步 03-12。
3. 3.8.16 的 `loc. cit.` 按“文献引用原样保留”处理，未译为“同上”，以便读者对应原书版式。
4. 3.8.22 注 (iii) 的 $\det L$ 在原书中为正体 `det`，译文用 `\det`，与 03-10 的 $\det$ 用法一致。
