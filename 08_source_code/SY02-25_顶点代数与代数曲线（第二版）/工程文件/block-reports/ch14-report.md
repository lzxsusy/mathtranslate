# ch14 译稿报告：求解 KZ 方程

- 块：`ch14`（原书第 14 章，印刷 pp.233–244，底本 PDF pp.245–256）
- 译稿：`源码\chunks\ch14.tex`，391 行（含首部 4 行说明注释），24 378 字符，汉字 4 869
- 编译：`check_chunk.py ch14` → **error 0，missing char 0，Overfull 0**，undefined 1（`Reference 'ch:12'`，跨块，ch12 未写）；共 **10 页**
- 公式核对：底本页面图 p-245…p-256 逐页比对（130 dpi 全页；凡有疑处 300/400 dpi 局部放大复核）。公式、式号、段号一字未动

## 1. 结构对照

| 原书编号 | 中文标题／内容 | 原书页 | 译稿位置（行） |
| --- | --- | --- | --- |
| CHAPTER 14 | 求解 KZ 方程（`\chapter`，`\label{ch:14}`） | 233 | 6–8 |
| §14.1 | 自由场实现视角下的共形块 | 233 | 10 |
| 14.1.1 | 海森堡李代数的共形块 | 233 | 12 |
| 14.1.2 | 引理：限制映射给出 $(\C v^{\otimes N})^*$ | 234 | 60–68 |
| (14.1.1) | $C^0_{W_k}(\mathbb{P}^1,(x_i),(W_{\nu_i,k}))_{i=1}^N\simeq(\C\mathbf v)^*$ | 234 | 65 |
| 14.1.3 | 共形块函子性的应用（嵌入 (14.1.2)） | 234 | 70–78 |
| 14.1.4 | 变动插入点：线丛 $\mathcal L$、向量丛 $\mathcal G$、联络算子 $\nabla_i$ | 234–235 | 80–94 |
| 14.1.5 | 引理：水平截面 $\tau(\mathbf x)$ 及 $\prod_{i<j}(x_i-x_j)^{\nu_i\nu_j/2(k+2)}$ | 235 | 96–101 |
| 14.1.6 | 限制 $\widehat{\fsl}_2$-共形块（(14.1.3)、(14.1.4)） | 235–236 | 102–118 |
| 14.1.7 | 引理：由 (14.1.5) 得 $\Phi$ 满足 KZ 方程 | 236 | 120–124 |
| 14.1.8 | 证明 | 236 | 126–131 |
| 14.1.9 | 显式解（(14.1.6)） | 236 | 132–141 |
| 14.1.10 | 引理：$\Phi$ 除最高权子空间外为零 | 236 | 142–143 |
| 14.1.11 | 证明 | 236–237 | 144–163 |
| §14.2 | 推广：奇异向量 | 237 | 164 |
| 14.2.1 | 引入额外的点（(14.2.1)、(14.2.2)） | 237–238 | 166–195 |
| 14.2.2 | 引理：$B=a_{-1}v_{-2,k}$ 的 $e_n,h_n,f_n$ 作用与 OPE | 238 | 197–210 |
| 14.2.3 | 命题：$\mu=-2$ 时满足 KZ 方程，差全导数 | 238 | 211–212 |
| 14.2.4 | 证明（(14.2.3)） | 238–240 | 213–273 |
| §14.3 | 求解 | 240 | 274 |
| 14.3.1 | 积掉辅助变量（局部系统、de Rham 复形、配对） | 240–241 | 276–310 |
| (14.3.1) | $\ell=\tau(\mathbf z,\mathbf w)(\cdots)$ 及乘积式 | 240 | 291–294 |
| 14.3.2 | 定理（(14.3.2)）：积分给出 KZ 方程的解 | 241 | 311–316 |
| 14.3.3 | 注：单值性由 $U_q\fsl_2$ 的 $R$-矩阵给出 | 241 | 317 |
| 14.3.4 | 显式公式 | 241–242 | 319–342 |
| 14.3.5 | 推论 | 242 | 343–348 |
| 14.3.6 | 注：维数比较给出全部解 | 242 | 349–350 |
| 14.3.7 | 用 Gauss–Manin 联络解释 | 242–243 | 351–362 |
| 14.3.8 | 推广到任意 $\fg$ | 243–244 | 363–379 |
| 14.3.9 | 注：与顶点算子 $N$ 点函数的关系 | 244 | 381–384 |
| §14.4 | 文献注记 | 244 | 385–391 |

块边界：起于 `\chapter{求解 KZ 方程}`（ch14.tex:6），止于 §14.4 末句「……见 [FFR]。」（ch14.tex:391）。本章无图、无表，无 `\label{fig:}`／`\label{tab:}`。

## 2. 公式核对清单

编号式（11 条）全部逐条比对页面图，编号、符号、上下标、括号与原文一致：

| 式号 | 内容要点 | 核对 |
| --- | --- | --- |
| (14.1.1) | $\Hom_{\mathcal F^0_{\vec x}}(M^{\otimes N},\C)\simeq(\C v^{\otimes N})^*$，$C^0_{W_k}(\cdots)\simeq(\C\mathbf v)^*$ | ✔ 与 p.234 同 |
| (14.1.2) | $C^0_{W_k}(\mathbb{P}^1,(x_i),(W_{\nu_i,k}))_{i=1}^N\hookrightarrow C^0_{V_k(\fsl_2)}(\cdots)$ | ✔ 箭头方向、下标同 |
| (14.1.3) | $\Hom_{\fg^0_{\vec x}}\big(\bigotimes\mathbb M_i,\mathcal B_N\big)\simeq\Hom_\C\big(\bigotimes M_i,\mathcal B_N\big)$ | ✔ 左 $\mathbb M_i$ 黑板体、右 $M_i$ 斜体，照原书 |
| (14.1.4) | $\Phi(\mathbf x)=\tau(\mathbf x)\big|_{\bigotimes_{i=1}^N\overline W_{\nu_i,k}}$ | ✔ |
| (14.1.5) | $\big(\frac{\partial}{\partial x_i}-L^{(i)*}_{-1}\big)\cdot\tilde\tau(\mathbf x)=0$ | ✔ 上标 $*$ 位置同 |
| (14.1.6) | $(\tau(\mathbf x))(\mathbf v)=(\Phi(\mathbf x))(\mathbf v)=\prod_{i<j}(x_i-x_j)^{\nu_i\nu_j/2(k+2)}$ | ✔ |
| (14.2.1) | $(\fg\otimes t^r)\cdot B=0,\quad r\ge0$ | ✔ |
| (14.2.2) | $\Phi(\mathbf z;\mathbf w)=\tau(\mathbf z,\mathbf w)\big|_{W_B}$，$W_B\overset{\text{def}}{=}\cdots\otimes B\otimes\cdots\otimes B$ | ✔ `\overset{\text{def}}{=}` 照原书「def」置于等号上 |
| (14.2.3) | $L^{(z_i)}_{-1}\cdot\omega=\frac{1}{k+2}\big(e^{(z_i)}_{-1}f^{(z_i)}_0+f^{(z_i)}_{-1}e^{(z_i)}_0+\frac12h^{(z_i)}_{-1}h^{(z_i)}_0\big)\cdot\omega$ | ✔ |
| (14.3.1) | $\ell=\tau(\mathbf z,\mathbf w)\big(\bigotimes v_{\lambda_i,k}\otimes(v_{-2,k})^{\otimes m}\big)=\prod\cdots$（align，tag 在首行，次行 `\notag`） | ✔ 第二个 $\prod$ 原书无下标，照排 |
| (14.3.2) | $\int_{\Delta_{\mathbf z}}\Phi(\mathbf z;\mathbf w)\,dw_1\cdots dw_m$ | ✔ |

无编号显示式（抽查要点）：$\widehat{\mathcal F}$ 与 $\mathcal H$ 的中心扩张、$\Gamma(\vec x)$ 的对角中心扩张、$\mathcal H^0_{\vec x}=\mathcal K^0_{\vec x}$／$\mathcal F^0_{\vec x}=\mathcal K^0_{\vec x}\oplus\Omega^0_{\vec x}$／$\Gamma^0_{\vec x}$ 三式、$\nabla_i=\frac{\partial}{\partial x_i}-\frac{1}{2(k+2)}\sum_{j\ne i}\frac{\nu_i\nu_j}{x_i-x_j}$、引理 14.1.5 中的 $\prod_{i<j}(x_i-x_j)^{\nu_i\nu_j/2(k+2)}$、引理 14.2.2 的六条关系与三项 OPE 式、证明 14.2.4 的三行 align 及其后各式、14.3.4 的 $a^{(w_j)}_{-1}\mapsto\cdots$ 与 $\prod_j\big(\sum_i\partial_{y_i}/(w_j-z_i)\big)$、14.3.7 的 $H^n(X_{y_1})\simeq H^n(\pi^{-1}(N))\simeq H^n(X_{y_2})$、14.3.8 的三重乘积式——均逐符号对过，未改。

记号照排：变量元组用粗体 $\mathbf x,\mathbf z,\mathbf w$（$\tau(\mathbf x)$、$\Phi(\mathbf z;\mathbf w)$、$\mathcal C_{m,\mathbf z}$、$\Delta_{\mathbf z}$）；李代数下标带箭头 $\Gamma(\vec x)$、$\Gamma^0_{\vec x}$、$\fg^0_{\vec x}$、$\mathcal F^0_{\vec z,\vec w}$；$\mathcal B_N$ 花体；$b_0$ 普通斜体。

## 3. 译注清单（6 条，均为页下 `\zhnote`）

| 位置（ch14.tex 行） | 类型 | 内容 |
| --- | --- | --- |
| 68 | 点拨 | 修正后的共形块空间一维：不变泛函由它在最高权向量上的取值唯一确定；$\mathcal L$ 的平凡化正靠这一点。来源：原书 p.234 引理 14.1.2 与 §14.1.4 |
| 78 | 【原文如此】 | $\Sigma=\mathbb{P}^1\backslash\{x_1,\dots,x_n\}$ 中 $x_n$ 应为 $x_N$。来源：原书 p.234 §14.1.3 |
| 242 | 【原文如此】 | (14.2.3) 第一项两处分母幂印作 $(z_i-z_j)^n$、$(z_i-w_j)^{m+1}$，保留 $n=0$ 项可见应为 $n+1$。来源：原书 p.239 同页下文「Hence we are left with」 |
| 288 | 【原文如此】 | 恰当形式式中左端微商为 $\partial/\partial w_i$，右端却删去 $\widehat{dw_j}$，应作 $\widehat{dw_i}$。来源：原书 p.240 §14.3.1 |
| 297 | 【原文如此】 | 限制成常值层的应是局部系统 $\mathcal L$，$\mathcal C_{m,\mathbf z}$ 是空间而非层。来源：原书 p.241 局部系统定义段 |
| 375 | 【原文如此】 | 第三个乘积指标为 $s<j$，变量却作 $w_i-w_j$，应作 $w_s-w_j$。来源：原书 p.244 §14.3.8 |

平均密度：10 页 6 条（其中 4 条为原文笔误登记，2 条为易错点点拨），未超体例上限。

## 4. 新增术语（14 条，已追加至 `工程文件\work\glossary.tsv` 末尾）

local system 局部系统｜locally constant sheaf 局部常值层｜Gauss–Manin connection Gauss–Manin 联络｜integration cycle 积分闭链｜auxiliary point 辅助点｜lacing number lacing 数｜Gaudin hamiltonian Gaudin 哈密顿量｜multivalued function 多值函数｜direct image 直接像｜compact support 紧支集｜chain complex 链复形｜cell 胞腔｜de Rham cohomology de Rham 上同调｜top component 顶分量

沿用既有定名（未重复登记）：conformal block 共形块、horizontal section 水平截面、flat connection 平坦联络、monodromy 单值性、restricted dual 限制对偶、total derivative 全导数、critical level 临界水平、singular vector 奇异向量、contragredient module 反变模、Wakimoto module、Verma module、Sugawara construction 菅原构造、one-form 一次形式、de Rham complex de Rham 复形。

## 5. 疑点与未决事项

1. **`\ref{thm:…}` 在本工程不可用**：`\statement`（preamble.tex:160）不 step 任何计数器，紧跟其后的 `\label` 绑定到所在 section，`\ref` 会印成「14.1」。初稿 9 处已改为直书编号，`\label{thm:…}` 全部保留作锚点。**同类隐患**：`源码\chunks\ch15b.tex:214`、`:317`、`:328` 的 `\ref{thm:15.1.9}`、`\ref{thm:15.1.3}` 会印错，需在合册时修（已写入交接单）。
2. **`\zhnote` 不能紧跟显示式**：`\end{align*}`（以及 `\end{center}` 等）之后直接写 `\zhnote` 会另起一段，脚注号独占一行、顶在左边界。本块 p.239 那条已移到显示式之前的句末（ch14.tex:242）。ch10a 交接单记过同类问题。
3. **注 14.3.3 的 $q$**：原书印 `q = exp πi/(k+2)`（无括号），而 14.3.8 印 `q = exp(πi/r^\vee(k+h^\vee))`（有括号）。两处均照排，未统一。
4. **(14.3.1) 第二个 $\prod$ 无下标**：原书为 $\prod(z_i-w_j)^{-\lambda_i/(k+2)}$，照排；语义上应遍历 $i=1,\dots,n$、$j=1,\dots,m$。因属排版省略而非笔误，未加注、未登记。
5. **跨块引用**：§14.1 开篇「第 \ref{ch:12} 章」现显示 ??，属 ch12 未交付；ch12 落地后自动正确，合册时不要改成本字。其余跨块引用（§12.1.1、定理 12.3.1、§13.1.7、§13.2.5、§13.3、§13.3.8、引理 10.2.1、例 10.2.2、§10.4、注 10.4.12、注 15.4.13）一律直书原书编号。
6. **章内标签**：`ch:14`、`sec:14.1`–`sec:14.4`、`eq:14.1.1`–`eq:14.3.2`（11 个）、`thm:14.1.2/14.1.5/14.1.7/14.1.10/14.2.2/14.2.3/14.3.2/14.3.5`（8 个）。断言不编号自增，故这些标签只作锚点，正文引用一律直书。
7. **新定译名「顶分量」**（top degree component / top component）：原书 p.236、p.243 两处均指 $\overline W_{\lambda,k}$；章内统一为「顶分量」，已登记术语表。
8. 本章 p.244 末两段（[SV2, Va] 的同调讨论、临界水平下 Gaudin 哈密顿量的特征向量）原文较短，译文与原文逐句对应，无补充说明；如需读者向的补充，宜放到全书层面的译注，不属本块。
