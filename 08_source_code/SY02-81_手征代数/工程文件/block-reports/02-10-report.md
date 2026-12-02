# 02-10 块翻译报告

## 一、基本信息

| 项 | 内容 |
|---|---|
| 块号 | 02-10 |
| 源文件 | `bd_src/chunks_v2/02-10.txt`（514 行） |
| 原书页范围 | p.120 – p.127（PDF p.122 – p.129） |
| 交付文件 | `源码/chapters/02-10.tex`（159 行，29702 字节） |
| 块首处理 | 续块（2.7 节中段），无 `\chapter` / `\section`：`% [p.120]` 后直接 `\srcnum{2.7.3.}` |
| 块尾处理 | 止于 2.7.9 注末句 $s_P-s_{P'}=\operatorname{tr}_{P/P'}$；2.7.10、2.7.11 未取 |
| 节 | 2.7 Tate 扩张（节标题在前块已出） |

## 二、自检结果

| 检查项 | 要求 | 实测 |
|---|---|---|
| `grep -c '\srcnum'` | 7 | **7** |
| `grep -c '% \[p\.'` | 8 | **8**（p.120–p.127 连续无缺） |
| 花括号配对 | 相等 | **681 / 681** |
| `\begin` / `\end` 配对 | 相等 | **9 / 9**（全为 `equation*`，无其它环境） |
| `$` 配对 | 偶数 | **1136**（偶数） |
| 公式编号 | 与底本一致 | **9**（2.7.4.1、2.7.4.2、2.7.5.1、2.7.5.2、2.7.5.3、2.7.5.4、2.7.5.5、2.7.6.1、2.7.7.1） |
| 脚注 | 16 条（底本 87–102） | **16** |
| Markdown 围栏 | 0 | **0** |
| 双反斜杠 | 无 | **无**（全文件单反斜杠） |
| 无中文的行 | 仅注释与行间公式 | 符合 |
| 中文字数（汉字） | — | **3432** |
| 编译 | xelatex 通过 | 用 `preamble.tex` 独立编译 **6 页**，0 error，0 overfull/underfull |

## 三、编号段落清单

| 编号 | 原书页 | 内容 |
|---|---|---|
| 2.7.3 | p.120–p.121 | Lie$^*$ 括号 $[\ ,\,]_{\mathcal{G}^\flat}$ 的定义；命题（$\mathcal{G}^\flat$ 的 Lie$^*$-代数结构、中心扩张、循环性质）+ 证明（$\mathcal{G}^\natural$ 的 pro-$\mathcal{D}_X$-双模结构、$\operatorname{tr}$、化归）；引理（$\operatorname{tr}$ 中心）+ 证明 (a)(b)；子引理（$\mathfrak{gl}(\mathcal{D}_X^n)$ 完满）+ 证明 |
| 2.7.4 | p.122 | Tate 扩张的两条性质：(i) 可加性 (2.7.4.1)；(ii) 自对偶性 (2.7.4.2) |
| 2.7.5 | p.122–p.123 | 诱导 $\mathcal{D}_X$-丛；Grothendieck 同构 (2.7.5.1)；扩张 (2.7.5.2)；练习 (i)(ii) 与 2-余循环 (2.7.5.3)；$A(F)$；命题 (2.7.5.4) + 证明（$s_\nabla$、$1^\flat$ 的构造） |
| 2.7.6 | p.124 | 带额外参数的 Tate 扩张 (2.7.6.1)；étale 局部化与代数 $\mathcal{D}_X$-空间 $\mathcal{Y}$ 上的版本 |
| 2.7.7 | p.125–p.126 | Tate 线性代数：c-格 / d-格、Tate 向量空间、紧/离散算子、正合列 (2.7.7.1)；练习（$G\otimes F^*$ 的完备化）；$\operatorname{End}F$ 上的迹 |
| 2.7.8 | p.127 | 线性代数情形的 Tate 扩张；注（$A\mapsto-A^*$ 互换 $s_c$ 与 $s_d$） |
| 2.7.9 | p.127 | 可加性；引理 + 证明（$s_c,s_d$ 与 $s'_c,s'_d$）+ 注（$s_P-s_{P'}=\operatorname{tr}_{P/P'}$） |

结构：16 个 `\bdhead`（命题/证明/引理/子引理/练习/注），4 个 `\bditem`（2.7.4 的 (i)(ii)、2.7.5 练习的 (i)(ii)），9 个编号公式，16 条脚注，与底本逐项对应。

## 四、术语处理

- 术语表已收，照表使用：Tate 扩张、中心扩张、余循环、同调、上同调、滤过、分次的、凝聚 $\mathcal{D}$-模、诱导 $\mathcal{D}$-模、包络代数、导子、余不变量、留数、迹、抛物、旗、分裂、刚性、étale、Lie$^*$-代数、Lie$^*$-代数胚。
- 本块首现、按上下文定译：c-格（c-lattice）、d-格（d-lattice）、Tate 向量空间（Tate vector space）、紧的 / 余紧的（compact / cocompact）、离散算子（discrete operator）、结合$^*$矩阵代数（associative$^*$ matrix algebra）、完满（perfect）、可加性（additivity）、自对偶性（self-duality）、中心项、多重对称性（multiple symmetry）、强相容（strongly compatible）。
- 固定不译照 STYLE_GUIDE 原样保留：Tate、Kac-Moody、Virasoro、Clifford、Grothendieck、Baer、Lie、pro、étale、D。
- 记号字体：$\mathcal{G}$、$\mathcal{G}^\flat$、$\mathfrak{gl}$、$\Theta_X$、$\omega_X$、$\mathcal{D}_X$、$\mathrm{Diff}(F,F)_X$、$\mathcal{C}omu_D(X)$、$\mathcal{M}(X,A)$、$\mathcal{Y}$；$\Delta_*$（O-模推前）与 $\Delta^!$（shriek 拉回）分开。

## 五、存疑与处理

1. **脚注 85、86 与 02-09 重复（已解决）**
   底本 p.120 页末三条脚注 85、86、87 在本块 txt 内，但 85（"It is also exact from the left…"）与 86（"Since $\operatorname{Ker}\varepsilon=\dots$"）的锚点在 **2.7.2**。核对 02-09.tex 后确认两条已收于 2.7.2 段（附于 (2.7.2.2) 与"$\langle\ \rangle$ 在 $\operatorname{Ker}\varepsilon$ 上为零"之后）。故本块删去这两条，只保留锚点确在本块的 87；删除处留 `%` 注释说明，见 02-10.tex 首段末。

2. **$s_\nabla$ 的取值域**
   命题 (2.7.5.4) 的扩张为 $\mathfrak{gl}(F\omega_X^{-1/2})^\kappa_D$，而 p.123 证明末句底本印作 "we define $s_\nabla:\mathfrak{gl}(F)\to\mathfrak{gl}(F\omega_X^{\otimes1/2})^\flat$"，$1/2$ 前疑脱 $-$ 号（按上下文应为 $-1/2$）。**按源文照录**，未擅改；若统稿决定校正，改该段末第一个 `\omega_X^{\otimes1/2}` 即可。

3. **"multiples symmetry"**
   p.122 (ii) 自对偶性末句底本作 "It comes from the transposition of the multiples symmetry of (2.7.2.2)."，`multiples` 疑为 `multiple` 之误。译作"多重对称性"，照录原词。

4. **$\Delta_*$、$\Delta^!$ 与底本的 "∆·"**
   p.122 证明中 $\Delta_*\omega_X$（O-模推前）与 $\Delta^!P$（shriek）并用；同页数处扫描作 "∆·"（$\Delta$ 带点），与 $\Delta_*$ 同形同用。本块统一排作 `\Delta_*`。若全书对 "∆·" 另有专门记号，请统稿统一。

5. **$I^\ell$ 的下标**
   2.7.6 中 $I^\ell:=\operatorname{Ker}(A^\ell\otimes_A A^\ell\to A^\ell)$，扫描图上下标不可辨；依脚注 95（右 $A[\mathcal{D}_X]$-模张量积记作 $\otimes_A$ 而非 $\otimes_{A^!}$）排作 $\otimes_A$。

6. **$\mathcal{G}^{Lie}$ 的上下标与写法**
   底本 2.7.2 与 2.7.3 起对同一对象上下标不统一；本块 9 处一律作上标，且与 02-09 的写法统一为 `\mathcal{G}^{Lie}`（初稿曾作 `^{\mathrm{Lie}}`，已改）。

## 六、公式与图形

- 本块**无插图、无交换图**；9 个编号公式全部按页面图（p.122–p.129）逐条核对。
- 重点核对过的：$\mathcal{G}^\natural_\alpha:=\Delta^!(j_*j^*(V\boxtimes V')/N_\alpha)$、$\mathcal{G}^\natural:=\varprojlim\mathcal{G}^\natural_\alpha$；$\mathfrak{gl}(V,\mathcal{F})=\sum V_i\otimes(V/V_{i-1})^\circ=\Delta^!P$；$f(t)\partial_t^m,g(t)\partial_t^n\mapsto(-1)^{m+1}\frac{m!\,n!}{(m+n+1)!}f^{(m+n+1)}(t)g(t)dt$；$1^\flat\in(\omega_X^{\otimes1/2}\boxtimes\omega_X^{\otimes1/2})(\Delta)|_{X^{(1)}}$ 及 $s_\nabla(a)=\mu(\mathsf{s}_\nabla(a)\cdot1^\flat)$；$\Theta^{(2(6j^2-6j+1))}_D\cong\Theta^\flat_D(\omega_X^{\otimes j})$ 与 $(j^2-j+6^{-1})f'''g\,dt$、$\frac{1}{12}f'''g\,dt$；$0\to\operatorname{Hom}_f\to\operatorname{Hom}_c\oplus\operatorname{Hom}_d\xrightarrow{\ \beta\ }\operatorname{Hom}\to0$。

## 七、与相邻块的衔接

- 块首承接 02-09 的 2.7.2 末句（"We denote the canonical morphism $j_*j^*(V\boxtimes V')\to\Delta_*\mathcal{G}^\flat$ by $\mu=\mu_\mathcal{G}$."）；本块未重复 2.7.2 正文，脚注 85、86 已在 02-09。
- 块尾止于 2.7.9 的注；**2.7.10（local duality）与 2.7.11（special topology）留给下一块**（p.129 页面图上另可见其开头，本块未取）。
- 2.7 节标题未在本块出现，若统稿需在章级目录中补，应落在 02-09 或更前。
