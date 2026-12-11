# Springer 解消与 Grothendieck–Springer 图（挠层叠版）

> thread: `C-GEO-SPRINGER` · 状态: candidate · 源: 陈麟 GLC 讲义 ch04/ch02

## 1. 一句话
长度 $d$ 的挠层叠 $\Tor^d$ 的完整旗叠 $\widetilde{\Tor}^d$，经忘旗映射 $\pi$ 给出解消；在无重数轨迹上经刚性化成为有序 $S_d$ 覆盖，并与 $\mathfrak{gl}_d$ 的 Grothendieck–Springer 图平行。

## 2. 核心陈述
$\pi:\widetilde{\Tor}^d\to\Tor^d$ 在 $\Tor^{d,\mathrm{rss}}$ 上经刚性化后是有序 $S_d$ 覆盖；$\Spr_E^d=\pi_!o_d^*(E^{\boxtimes d})[d]$ 是反常层；局部于一点它退化为 Springer 解消，整体与 $\mathfrak{gl}_d$ 的 Grothendieck–Springer 图平行，并在 étale 局部模型下成为 GS 解消。

## 3. 定义与对象
- 固定域 $k$（代数闭，char 0），$X$ 为光滑射影连通曲线。$\Qell$ 取 $\ell\ne\operatorname{char} k$ 的系数。
- $\Tor^d$：$X$ 上长度 $d$ 的挠 coherent 层叠；$\Tor^d\simeq[\Quot^{\circ,d}_{\cO_X^{\oplus d}}/\GL_d]$，其中 $\Quot^{\circ,d}$ 是源文记号，参数化 $\cO_X^{\oplus d}$ 的长度 $d$ 商；$\circ$ 记源文所需的开条件（精确的 Hilbert 多项式/稳定性条件以源文为准；本 thread 只用其对象，不依赖该条件），$\GL_d$ 作基变换。
- $\widetilde{\Tor}^d$：完整旗 $0=M_0\subset\cdots\subset M_d=M$，$\length(M_i/M_{i-1})=1$；$\pi$ 忘旗。
- 映射：$o_d:\widetilde{\Tor}^d\to X^d$ 记录有序商支撑 $(x_1,\dots,x_d)$；$s_d:\Tor^d\to X^{(d)}$ 记录支撑的对称幂；$r_d:X^d\to X^{(d)}$ 为对称化。
- $\Tor_x^d$：$\Tor^d$ 在 $x$ 的 punctual 纤维（支撑恰为 $x$）；$\cN_d\subset\mathfrak{gl}_d$ 为幂零锥。
- **局部模型（两层，勿混）**：支撑恰在 $x$ 的 punctual 纤维 $\Tor_x^d\simeq\cN_d/\GL_d$（通常 Springer/幂零层）；允许支撑移动的 étale 局部模型是 $\Tor^d\simeq\mathfrak{gl}_d/\GL_d$（Grothendieck–Springer 层）。
- 全局：$\mathfrak c_d=\mathfrak t_d/W$（$\mathfrak t_d$ 为 Cartan，$W=S_d$），$\mathfrak{gl}_d^{\mathrm{reg}}$ 为正则元素（中心化子维数 $d$）。
- $E$：$X$ 上的 $\Qell$-局部系统（rank $r$，可取光滑 $\Qell$-层）；$E^{\boxtimes d}$ 为 $X^d$ 上的外积。$\pi_!$ 为 proper 导出直像，$[d]$ 为 perverse 平移；下文 $\Spr_E^d$ 取 perverse 对象。

## 4. 机制
1. 旗叠给出 Springer 型 proper 映射（本 thread 按“解消”类比使用）；$\pi$ 的纤维是旗的选取。
2. 在无重数轨迹上每个支撑带 $\Gm$ 自同构，形成 $\Gm^d$-band 的胚叠。
3. 刚性化消掉 band 后，$\pi$ 成为有序 $S_d$ 覆盖 $X^{d,\mathrm{rss}}\to X^{(d),\mathrm{rss}}$。
4. $\Spr_E^d=\pi_!o_d^*(E^{\boxtimes d})[d]$ 是反常层；$S_d$ 作用来自 rss 覆盖的 Springer 单值，经中间延拓扩展，不是旗的字面置换。

## 5. 差异与边界
- $\Tor^d$ 是挠层叠；$\widetilde{\Tor}^d$ 是旗叠；$\Tor^{d,\mathrm{rss}}$ 是无重数轨迹。
- **覆盖只在 rss + 刚性化后**：$\pi$ 在非 rss 上不能假定是覆盖；$\pi|_{\Tor^{d,\mathrm{rss}}}$ 已是 representable finite étale $S_d$-torsor，刚性化把 $X^{d,\mathrm{rss}}\to X^{(d),\mathrm{rss}}$ 下降成空间层覆盖；不是“不刚性化就完全不是覆盖”。
- **经典 Grothendieck–Springer 解消（标准构造，非本 thread 的全局图）**：
  令 $G=\GL_d$，$B\subset G$ 为 Borel，$\mathfrak b=\operatorname{Lie} B$，$\widetilde{\mathfrak g}=G\times_B\mathfrak b$，$\mu:\widetilde{\mathfrak g}\to\mathfrak g$，$(g,x)\mapsto\operatorname{Ad}_g x$。有交换方块（**非 Cartesian**）：
  $$\begin{array}{ccc}
  \widetilde{\mathfrak g}=G\times_B\mathfrak b & \xrightarrow{\mathrm{eig}} & \mathfrak t_d\\
  \downarrow{\mu} & & \downarrow\\
  \mathfrak g=\mathfrak{gl}_d & \xrightarrow{\chi} & \mathfrak c_d=\mathfrak t_d/W
  \end{array}$$
  $\mu$ 是 Grothendieck 解消：proper、非双有理（一般 $W:1$）；纤维 $\mu^{-1}(x)=\{B\in G/B:x\in\mathfrak b\}$ 是旗簇的闭子簇（$x$ 幂零时为 Springer 纤维），仅 $x=0$ 时为整个旗簇；只在幂零锥上退化为 Springer 解消。$\mathrm{eig}$ 取特征值。Kostant 截面是 $s:\mathfrak c_d\to\mathfrak g^{\mathrm{reg}}$，满足 $\chi\circ s=\mathrm{id}$；$\mathfrak t_d\to\mathfrak c_d$ 是 $W$-覆盖、无整体截面；$\mathfrak g^{\mathrm{reg}}/\GL_d\to\mathfrak c_d$ 没有整体 $W$-作用，纤维也不是 $W$。本 thread 的 $\Tor^d$ 只在 $\Tor^d\simeq\mathfrak g/\GL_d$ 的 étale 局部模型处与此图平行；**不存在**把 $\Tor^d$ 直接接到 $X^{(d)}$ 的全局 GS 图。$\cN_d/\GL_d$ 只对应幂零纤维的通常 Springer 部分。
- $\Spr_E^d$ 的反常性（按 E5 的定理，不把 proper 当充分条件）：$E^{\boxtimes d}$ 是 $X^d$（光滑维数 $d$）上的局部系统，故 $E^{\boxtimes d}[d]$ 是 perverse。**proper 导出直像本身不保 perverse**（例如 $\P^1\to\mathrm{pt}$ 会把 $\Q[1]$ 送到两个非零度）；这里需要 $\pi$ 的半小性/纤维维数控制与分解定理：E5 的 Springer 型解消 $\pi$ 是半小的，$o_d$ 在有序支撑分层上光滑，故 $\pi_!o_d^*$ 把 perverse 移回 perverse。本 thread 只引用 E5 的结论，不复述其半小性证明。
- $\Spr_E^d$ 的 $S_d$ 作用来自 rss 覆盖的 Springer 单值（rss $S_d$-覆盖的 deck 变换给出的单值表示），经 IC 中间延拓扩展，不是旗的字面置换。
- “解消”是类比：$\pi$ 是 Springer/G–S 型 proper 映射，$\Tor^d$ 本身光滑，不是奇点解消。
- $\Mod_n^{-i}$ 的对象是二元组 $(\cV'\hookrightarrow\cV)$，$\cV/\cV'\in\Tor^i$；$n$ 为 rank 参数，$-i$ 为 index。本 thread 只把它作有序解消的类比，不展开其构造。
- 例（$d=2$）：$\cO_{x_1}\oplus\cO_{x_2}$ 有 2 个旗；$\cO_p^{\oplus2}$ 的旗参数为 $\P^1$；$\cO/(t^2)$ 只有 1 个旗（支撑点处长度 2）。
- 待核：Kostant 截面存在性用经典定理；源文只给图，不证明；非 rss 纤维分层需逐层核；$\Tor^d$ 与 $X^{(d)}$ 的全局关系未定义（本 thread 不声称全局 GS 图）。

## 6. 证据表
| 证据 | 源 | 页 | 关系 | 作用 |
|---|---|---|---|---|
| E1 | `ch04.tex:45-53` | 27 | definition | 定义长度 d 的挠层叠 Tor(S) 与 Tor^d，以及 Quot 图册；这是全 thread 的对象。 |
| E2 | `ch04.tex:71-81` | 28 | route | 定义旗叠、π、o_d、s_d、r_d 与 Grothendieck–Springer 图；并含 79 行关于标量自同构胚叠/刚性化的 transnote。 |
| E3 | `ch04.tex:76` | 28 | mechanism | 说明只在无重数轨迹上、且经刚性化后 π 才是 S_d 覆盖；不是全空间覆盖。 |
| E4 | `ch04.tex:82-84` | 28 | analogue | 给出与 Grothendieck–Springer 图平行的图表：Kostant 截面 s、正则伴随商、特征多项式商。 |
| E5 | `ch04.tex:87-94` | 29 | route | 定义 Springer–Laumon 层 Spr_E^d；S_d 作用来自 rss 覆盖的 Springer 单值，经中间延拓扩展，不是旗的字面置换。 |
| E6a | `ch02.tex:222-241` | 17 | analogue | 定义 Mod_n^{-i} 与有序解消 φ；为 T01 提供 ch02 侧的对象。 |
| E6b | `ch02.tex:243-256` | 18 | route | 定义 Spr_i=φ_!IC，并给出中间延拓、S_i 作用与 d_i；为 T07 提供 ch02 侧的构造。 |
| E7 | `ch04.tex:173-175` | 31 | special_case | 局部模型：支撑恰在 x 的 punctual 纤维 Tor_x^d≃N_d/GL_d；通常 Springer 解消只出现在局部幂零层，整体是 GS 局部模型。 |

## 7. 任务
| 任务 | 类型 | 证据 | 要求 |
|---|---|---|---|
| T01 | compare_statements | E1,E2,E6a | Tor^d 与 Mod_n^{-i} 都出现“有序解消/旗”，它们是不是同一个对象？给出各自的对象与区别。 |
| T02 | state_theorem | E2 | 写出 \widetilde{\Tor}^d、π、o_d、s_d、r_d，并说明 π 忘去什么。 |
| T03 | explain_mechanism | E2,E3 | 为什么 π 在 \Tor^{d,rss} 上经刚性化才成为 S_d 覆盖？说明标量自同构胚叠与刚性化的作用。 |
| T04 | compare_statements | E4,E7 | 通常的 Springer 解消与 Grothendieck–Springer 图在这里分别指什么？为什么不能把 \mathfrak{gl}_d 换成幂零锥？ |
| T05 | explain_mechanism | E5 | 定义 Springer–Laumon 层 Spr_E^d，并解释为什么它是反常层、S_d 单值作用从哪里来。 |
| T06 | evaluate_argument | E2,E3 | 有人断言“π:\widetilde{\Tor}^d→\Tor^d 是 S_d-覆盖”。这句话在什么意义下对、什么意义下错？ |
| T07 | cross_source_synthesis | E5,E6a,E6b | 比较 ch04 的 Spr_E^d 与 ch02 的 Spr_i：它们的构造公式相同吗？对象和底空间有什么不同？ |
| T08 | evaluate_argument | E4,E7 | 判断：“Grothendieck–Springer 图说明 \mathfrak c_d 与 \mathfrak t_d/W 同构，所以 \mathfrak{gl}_d^{reg}/\GL_d→\mathfrak c_d 是 \mathfrak t_d/W-丛。”错在哪里？ |

## 8. 质量与缺口
- 状态：release_candidate；B0 24/30 PASS、B2 28/30 PASS，0 HF；KaTeX 107/0。
- `pdf_checked=false`、`human_reviewed=false`；8/8 quote 已 source-checked。
- 待核：非 rss 纤维的分层、$\Spr_E^d$ 的 $S_d$ 归一化；Kostant 截面为标准定理。

## 9. 变更记录
- 初版：6 证据（E1–E6）/ 8 任务；B2 首评后拆 E6a/E6b、补 E7，共 8 证据。
- B2 首评 24/30 后：拆 E6a/E6b、补 E7 局部模型；改写“非 rss 纤维正维”为逐层核；统一 T04/T07/T08 的系数/纤维措辞；B2 复核 28/30。
- B0 首评 19/30 后：补符号约定（E、$\Mod_n^{-i}$、$\Tor_x^d$、$\cN_d$、$o_d/s_d$、$\mathfrak c_d/\mathfrak t_d/W$、GS 图、perversity、Quot$^\circ$），修正“在 x 附近”与局部/整体模型冲突，拆 §5 结构，补 d=2 旗例；B1 二修：$\widetilde{\mathfrak g}=G\times_B\mathfrak b$、$\mu$ 纤维是 Springer 纤维而非旗簇，Kostant 方向改正。
