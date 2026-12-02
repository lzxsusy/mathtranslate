# cards-ch01 报告：导言 + 第 1 章（原书 p.1–52）

- 范围：导言 0.1–0.16 + 第 1 章 1.1–1.4；原文块 `00-01`、`00-02`、`01-01`…`01-06`；译文对照 `源码\chapters\` 同名 tex。
- 产出：**12 张 concept + 5 张 statement**，写入 `资料卡\cards\concepts\`、`资料卡\cards\statements\`。
- 校验：17/17 可 `json.load`、UTF-8 无 BOM；`quote` 逐字命中原文块且全库唯一（`check_pages_ch01.py` 反查页标记，`bad=0`）；`pages` 与原书印刷页一致、`pdf_pages=pages+2`；`status="未复核"`、`rights="rewritten"`；`verify_cards_ch01.py` 输出 `concept=12 statement=5 bad=0`。

## concept 卡（12）

| id | 页 | 一句话 |
| --- | --- | --- |
| `SY02-81.concept.chiral-algebra` | 5 | 手征代数 = 手征结构下带单位的 Lie 代数：$\mu\in P^{ch}_2(\{\mathcal{A},\mathcal{A}\},\mathcal{A})$ 满足斜对称与 Jacobi，模掉极点部分后是 $\mathcal{A}^\ell$ 上的 Poisson 括号。 |
| `SY02-81.concept.chiral-homology` | 7 | 手征同调 = 幂零手征代数 $\mathcal{A}$ 的模范畴的导出函子 $H^{ch}_i(\mathcal{A},M)$；$H^{ch}_0$ 与因子化代数的整体截面一致（定位用，细目归第 4 章）。 |
| `SY02-81.concept.factorization-algebra` | 6 | 因子化代数 = $\mathcal{O}$-模 $\mathcal{A}^\ell$ 连同 $j^*j_*(\mathcal{A}^\ell\boxtimes\mathcal{A}^\ell)\xrightarrow{\sim}j^*\Delta_*(\mathcal{A}^\ell)$；3.4 证明它与手征代数等价。 |
| `SY02-81.concept.pseudo-tensor-category` | 11 | 伪张量范畴 = 只有多线性映射空间 $P_I(\{L_i\},M)$ 而无张量积的范畴，公理为 1.1.1 的 (i)(ii)（含满射复合与单位）。 |
| `SY02-81.concept.compound-tensor-category` | 26 | 复合（伪）张量范畴 = $*$ 与 $!$ 两套运算由 $\langle\ \rangle^{I}_{S,T}$（1.3.6）连接，满足 1.3.7 的公理 (i)–(iv)。 |
| `SY02-81.concept.operad` | 12 | operad（运算元）= 单对象伪张量范畴；因此 $P^{\mathcal{B}}_I$ 可按基数记 $\mathcal{B}_n$，$\Sigma_n$ 作用 + 复合即 operad 公理。 |
| `SY02-81.concept.b-algebra` | 14 | $\mathcal{B}$-代数 = 伪张量函子 $\mathcal{B}\to\mathcal{M}$；$\mathcal{A}ss/\mathcal{C}om/\mathcal{L}ie/\mathcal{P}ois$ 分别给出结合/交换/李/Poisson 代数。 |
| `SY02-81.concept.ch-I-operations` | 5 | $P^{ch}_I=\operatorname{Hom}(j_*j^*\boxtimes L_i,\Delta_*M)$：先删对角线再延拓，从而容纳极点；手征代数就是 $\mathcal{M}(X)^{ch}$ 中的 Lie 代数。 |
| `SY02-81.concept.d-x-scheme` | 3 | $\mathcal{D}_X$-概形 = 带沿 $X$ 平坦联络的 $X$-概形（交换 $\mathcal{D}_X$-代数 = qcoh $\mathcal{O}_X$-代数 + 平坦联络），$J(Y/X)$ 是基本例子。 |
| `SY02-81.concept.ind-pro-object` | 5 | ind 对象 = 正向极限、pro 对象 = 反向极限；水平截面空间 $\langle Y\rangle=\operatorname{Spf}\langle A\rangle$ 是 ind-仿射 ind-概形，$X$ 紧时才是概形。 |
| `SY02-81.concept.compound-geometry` | 32 | 1.4 节“函数按 $!$ 乘、算子按 $*$ 作用”的整套代数几何：矩阵代数、Chevalley 复形、Lie$^*$ 代数胚、coisson 代数、BRST 约化。 |
| `SY02-81.concept.boxtimes-vs-tensor` | 2 | $\boxtimes$ 是 $X\times X$ 上外张量积、$\otimes$ 是 $\mathcal{O}_X$-张量积、$\otimes^{!}$ 是右 $\mathcal{D}$-模的 $!$ 张量积——三者不可混，手征运算用前两者加 $\Delta_*$。 |

## statement 卡（5）

| id | 页 | 一句话 |
| --- | --- | --- |
| `SY02-81.stmt.1.1.4` | 12 | 单对象伪张量范畴与 operad 是同一回事（$\mathcal{B}_n=P^{\mathcal{B}}_n$，公理逐条对应）。 |
| `SY02-81.stmt.1.1.10` | 15 | $\mathcal{L}ie(\mathcal{M}\otimes\mathcal{L}ie)=\mathcal{C}om(\mathcal{M})$：$[\ ,\ ]_M=\cdot_M\otimes[e_1,e_2]$，Jacobi $\iff$ 结合律。 |
| `SY02-81.stmt.1.3.2` | 25 | 横截/互补判据：$|S|+|T|=|I|+|\inf|$、$|\inf|=1$ 与二部图是森林/树三者等价。 |
| `SY02-81.stmt.1.3.11` | 28 | 对偶 $M\mapsto M^{\circ}$ 有典范伪张量扩张 $\mathcal{M}^{\circ!}\to\mathcal{M}^{*}$（用 $\kappa_i$ 与 $\langle\ \rangle^J_{I,\tilde I}$ 合成）。 |
| `SY02-81.stmt.1.4.28` | 51 | $\mathcal{M}^{c}$ 中的李代数 = 无单位 coisson 代数（Jacobi 分拆为结合律 + 括号 Jacobi + Leibniz）。 |

## 未做候选

- 第 1.4 节工具链可再拆：1.4.2 非退化 $*$ 配对/矩阵代数；1.4.5 Chevalley 复形与 $H^\cdot(L,M)$；1.4.7 可靠增广函子；1.4.11–1.4.12 Lie$^*$ 代数胚与切代数胚 $\Theta_A$；1.4.14 Lie 余代数胚/de Rham–Chevalley；1.4.15 形式群胚；1.4.18 coisson 代数；1.4.19 Hamilton 约化；1.4.24 BRST 约化。
- 导言可用：0.13 OPE 与因子化张量积、0.14 手征代数的经典极限、0.15 顶点代数（$X=\mathbb{A}^1$ 情形）、0.16 $\dim X>1$ 的失败。
- 第 1 章可用：1.2.13 手征模、1.1.7 $k$-operads、1.3.14 复合张量范畴的刻画。
- 说明：手征同调只作定位（细目归第 4 章）；$\mathcal{D}_X$-概形按用户指示留在本批（1.4 中确有使用）。
