# 44 · Frenkel–Langlands–Ngô《Formule des traces et fonctorialité: le début d'un programme》

底本：arXiv:1003.4578v2（2010-09-29，54 页，法语，math.RT），PDF 页 = 印刷页。发表信息经三处独立核对为 *Ann. Sci. Math. Québec* **34** (2010), no. 2, 199–243（详见 §4 外部来源表；arXiv comment 只写 "to appear"，页码 199–243 与 arXiv 的 54 页不同，是排版版）。

## 1. 骨架（节 → 一句话）

| 节 | 页 | 一句话 |
|---|---|---|
| 引言 | 1–3 | 要用稳定迹公式的算子侧把 L 函数的极点阶读成函子性的重数。 |
| §1 Pôles des fonctions L et fonctorialité | 3–12 | 对数导数把 Euler 积变成可逐项数的算术和，Hecke 算子 $L_v(s,\rho)$ 把局部 L 因子搬进测试函数，于是 $L(s,\pi,\rho)$ 的极点阶 $=\mu(\pi)$ 应等于平凡表示的重数。 |
| §2 Le cas des corps de fonctions | 12–17 | 函数域上同一构造层论化：$\prod_v L_v$ 展开成对有效除子的和，Hecke 算子变成 $\mathrm{Bun}_G$ 上的积分算子，本征值由局部系统 $\mathcal L_\rho(\sigma)$ 给出，Lemme 2.6 把它算成 $S^dH^*_c$。 |
| §3.1 Hypothèses | 17–19 | 三条工作假设（拟分裂、$A$ étale、$G_+$ 有限体积）把问题归约到 $z$-扩张后的半单单连通情形。 |
| §3.2 Mesures | 19–25 | 用整体加法特征定自对偶测度，乘积测度与 Tamagawa 测度的比值正好是 $L(1,\sigma_{T/G})$，这是后文 $\theta_v$ 的归一化来源。 |
| §3.3 La base de la fibration de Steinberg–Hitchin | 25–30 | 椭圆正则稳定类的参数落在 $T/W$ 这个仿射空间（SH 底）上，故稳定迹公式的这部分就是底上点的 Poisson 求和。 |
| §3.4 Les éléments elliptiques réguliers dans la formule stable | 30–34 | 把椭圆正则项写成 (3.17)，稳定化系数 $\iota(F,T,G)$ 后逐轨道积分（Orb），得 (3.25) 的「L 乘轨道积分」。 |
| §3.5 Intégration le long des classes de conjugaison stable | 34–38 | 沿纤维 $c^{-1}(a)$ 积分，用 $\omega_a=\pm\Delta\,\omega_{T\setminus G}$ 与两种测度的换算，定义 $\theta_v(a;s)$（(3.32)）。 |
| §4 Adélisation de la formule des traces | 38–46 | $\theta_v$ 紧支但不光滑、$\hat\theta_v$ 不紧支，必须先做 Getz 截断；截断后 $S'$ 外的因子打包成 $\Pi_{S'}$ 与 $L^{S'}$，再对自对偶对做 Poisson 求和，得双重极限 (4.13)。 |
| §5 Le terme dominant | 46–52 | 主项 $=\prod_i\zeta^S(s+i)\prod_{v\in S}\mathrm{tr}\,\pi_v(f_v)$；Prop. 5.6 证明 $\hat\theta(0)=\int_{G(\mathbb A)}f$，靠 $G^{tvl}$ 上的局部系统 $\mathcal L$ 与 Weil II。 |
| 参考 | 53–54 | 31 条文献，[K2][K3][N][D][FN] 是本文实际依赖的支柱。 |

## 2. 主定理清单（编号 + PDF 页 + 一句话）

| 编号 | 页 | 一句话 |
|---|---|---|
| (1.5)–(1.6) | 7 | 对数导数 = 算术和；Ramanujan 才允许截成 $n=1$ 项加 $O(N\mathfrak p_v^{-2})$。 |
| (1.9)=(1.10) | 9 | 函子性判据：极点阶 $\mu(\pi)$ = 平凡表示在 $\rho|_{{}^{\lambda}H_\pi}$ 中的重数（期望，非定理）。 |
| (1.11)–(1.14) | 9–10 | Hecke 算子 $L_v(s,\rho)$ 与测试函数 $f=\bigotimes L_v(s,\rho)\otimes\bigotimes_{v\in S}f_v$。 |
| (2.1)–(2.2) | 12 | 函数域上 $\prod_v L_v$ 的除子展开。 |
| Lemme 2.6 / (2.7) | 16 | 本征层：$K_{\rho,d}(F)=F\otimes S^dH^*_c(U,\mathcal L_\rho(\sigma))$。 |
| (3.1) | 17 | $1\to A\to Z\times G_{der}\to G\to1$（$z$-扩张）。 |
| (3.10) | 24 | $\mathrm{meas}(G_+(F)\backslash G(\mathbb A_F))=\tau(G)m_G$。 |
| (3.13)–(3.15) | 26–29 | SH 底的坐标 $b_i$、非分裂扭化 $b'_i=\varepsilon_i(\sigma)b_{i\sigma}$、$B_\eta(F)\times Z_\eta(F)$ 分解。 |
| (3.17) | 30 | 椭圆正则项 = 对 $G(F)$-类的和加测度 $\mathrm{meas}_{\mathrm{prod}}(T_\gamma^+(F)\backslash T_\gamma)$。 |
| (3.21)–(3.22) | 32 | $\iota(F,T,G)=|\ker[E(T/F)\to E(T/\mathbb A_F)]|/K(T/F)=\tau(G)/\tau(T)$。 |
| (3.30)–(3.32) | 36 | $\omega_A=\pm\Delta\,\omega_{T\setminus G}$；$\theta_v(a;s)=L_v(s,\sigma_{T/G})|\Delta(t)|_v\mathrm{Orb}(t_{st},f_v)$。 |
| Lemme 3.26 | 34 | 严格闭子概形的 $F_v$-点测度为 0，故可在 $G^{rs}$ 上积分。 |
| Prop. 3.29 | 35 | $\Delta(t)=\pm t^{-\rho}\prod_{\xi>0}(\xi(t)-1)$，$\Delta^2=D$ 是 $A$ 上的函数。 |
| Lemme 4.1 | 39 | 局部化：给定紧集与有限 Galois 不变权集，存在 $S'$ 使 $S'$ 外 $\prod_j(1-\lambda_j(t))$ 只能为 0 或单位。 |
| Lemme 4.2 | 40 | 取 $S'$ 使 $F^{S'}\subset\mathbb A^{S'}$ 自对偶、$\mathrm{meas}(F^{S'}\backslash\mathbb A^{S'})=1$。 |
| (4.5)–(4.6) | 41 | $q_v^{-\dim T}\lvert T(\kappa_v)\rvert=L(1,\sigma_T)^{-1}$；$\mathrm{Orb}(\gamma_{st},f_v)=q_v^{-\dim G_{der}}\lvert G_{der}(\kappa_v)\rvert$。 |
| (4.7)–(4.8) | 43 | $\theta(\gamma_{st};s)=L^{S'}(s,\sigma_{T/G})\Pi_{S'}\prod_{v\in S'}\theta_v$。 |
| (4.13) | 45 | $\hat\theta(0)=\lim_{S'\to\infty}\lim_{s\downarrow1}\hat\theta_{S'}(0;s)$。 |
| Lemme 5.4 / (5.5) | 47 | $G(O_v)$ 上 $\theta_v(b_v;1)=q_v^{-\dim G+\dim T}\lvert G(\kappa_v)\rvert/\lvert T(\kappa_v)\rvert=L_v(1,\sigma_{T/G})\lvert G_{der}(\kappa_v)\rvert/q_v^{\dim G_{der}}$。 |
| **Prop. 5.6** | 47 | **主定理**：$\lim_{S'}\lim_{s\downarrow1}\hat\theta_{S'}(0;s)=\int_{G(\mathbb A)}f\,dg$，且 $\prod_v\int_{G(F_v)}f_v\,dg_v$ 收敛、逐位 $\lim_{s\to1}\hat\theta_v(0,s)=\int_{G(F_v)}f_v$。 |
| Lemme 5.8 | 48 | $G(O_v)\backslash G^{tvl}(O_v)$ 的测度 $O(q_v^{-2})$。 |
| (5.7) | 48 | 只需 $\hat\theta_v(0,s)=1+O(q_v^{-3/2})$。 |
| Lemme 5.10 | 51 | 在 $G^{tvl}(O_v)$ 上 $(X^*(T_{\bar g_v})\otimes\mathbb Q_\ell)^{I_v}\cong\mathcal L_{\bar g_v}$。 |
| Lemme 5.13 / (5.12) | 52 | $\sum_{\bar g_v\in G^{rs}(\kappa_v)}\mathrm{tr}(\mathrm{Fr}_v,\mathcal L_{\bar g_v})=O(q^{\dim G-1/2})$。 |

## 3. 与库内已译 / 已有卡的接口

| 库内篇目 | 具体卡 | 接口 |
|---|---|---|
| sy02-32（同一篇论文的另一套译文卡包，24 概念 + 3 推导） | base-steinberg-hitchin、troncature-de-getz、faisceau-l-rho、mesure-de-tamagawa、formule-des-traces-stable、groupe-lambda-h、lieu-tres-valuatif、satake-geometrique | 本包的全部译名与 p.25–36、p.46–52 的公式逐条与它对照；它已覆盖的 24 个概念本包不复造，只从「算子化 / 判据 / 截断-对偶-主项」这条线上另立 8 张。 |
| hav04（稳定迹公式、轨道积分、内窥、Selberg 迹公式） | 稳定迹公式、轨道积分 | C5 的 (3.17)–(3.22) 是它的稳定化版本；D2 的 $\mathrm{Orb}$ 用法与它一致。 |
| be19（Beyond Endoscopy、自守 L 函数、用迹公式检验转移） | 用迹公式检验函子性转移、自守 L 函数 | C2 的算术和与 C3 的判据正是 Beyond Endoscopy 的出发点，本文 §1 是它的形式化。 |
| lbook04（Langlands 函子性、L 群） | 函子性、L 群 | C3 的判据表述以它为背景（重数 = 极点阶）。 |
| ggl42（不动点迹公式） | 不动点迹公式 | D1 的 Grothendieck–Lefschetz 迹公式、D4 的 Weil II 应用与它同源。 |
| bdh（Hitchin 纤维化、${}^L G$） | Hitchin 纤维化 | C4 的「Steinberg–Hitchin 底」是 Hitchin 底的经验类比，但本文的底是 $T/W$ 仿射空间，不等于 Hitchin 模空间，勿混。 |
| ngo08（内窥数据）、fw07（经典/几何内窥） | 内窥数据、内窥转移 | C5 的 $\iota(F,T,G)$ 与 D3 的 $\phi$（内窥转移项）的来处。 |

说明：任务书列出的 01/02/06/11/16/23/28/36 在本机 checkout 的 `out/` 里**没有**对应卡包（只有 03–45），`datasets/` 也不在本 checkout（在发布仓）。上表只写实际打开核对过的篇目：sy02-32、hav04、be19、lbook04、ggl42、bdh、ngo08、fw07。

## 4. 核对与勘误

### 外部来源

| 来源 | 定位 | 核了什么 |
|---|---|---|
| arXiv abs 页 `arxiv.org/abs/1003.4578` | v2（2010-09-29），54 页，math.RT | 标题、作者、版本、页数与底本一致；英文摘要「sum over a finite-dimensional vector space over the global field, which we call the Steinberg-Hitchin base」与「the leading term of the dual sum (the value at 0) is precisely the dominant term of the trace formula」分别对应本文 p.25–26 与 p.47 的 Prop. 5.6，确认两条核心断言不是二次转述。 |
| AMS MathSciNet 评论（转贴 `math.mit.edu/~zyun/Review_FLN.pdf`） | 书目行 | 发表信息 *Ann. Sci. Math. Québec* 34 (2010), no. 2, 199–243；用来校正 XREF.md 里可能写成 2011/35 的年份卷号。 |
| Ngô Bảo Châu 简历（Collège de France 个人页） | 论著第 18 条 | 同上书目，第三处独立确认（arXiv comment 只说 "to appear"，不含卷号）。 |
| Frenkel–Ngô, *Geometrization of trace formulas*, arXiv:1004.5323 | 本文 [FN]，p.16 引用处 | 本文 Lemme 2.6 明说层论证明推给该文，确认 p.16 只做「两边化成函数再比较」而非完整证明。 |
| datasets/sy02-32（同篇另译卡包） | base-steinberg-hitchin、troncature-de-getz、lieu-tres-valuatif 等 | p.35–36 的 $\Delta$、$\theta_v$ 与 p.41–43 的 $\Pi_{S'}$、$L^{S'}$ 公式逐条对照；并核对译名（Steinberg–Hitchin 底、截断、$G^{tvl}$）。 |
| datasets/hav04、be19、lbook04、ggl42 | 稳定迹公式、Beyond Endoscopy、函子性、不动点迹公式 | (3.17) 型椭圆项、极点阶判据、Lefschetz 迹公式三处的外部对照，均与本文自洽。 |

### 勘误

| 序 | 位置 | 原写法 | 订正 | 置信度 |
|---|---|---|---|---|
| E1 | p.32 | 「la somme de (3.3) non pas sur toutes les classes régulières {γ} de G(F) comme dans (3.1)」及同段「la somme sur γ de (3.1)」 | (3.3)→(3.19)（$G(\mathbb A_F)$-共轭类之和），(3.1)→(3.17)（$G(F)$-类之和） | high |
| E2 | p.7 | 「la conjecture de la conjecture de Ramanujan」 | 「la conjecture de Ramanujan」 | medium |
| E3 | p.38 | 「une exposition plus sytématique」 | 「systématique」 | low |

E1 的依据：①本篇 (3.1) 是 p.17 的正合列 $1\to A\to Z\times G_{der}\to G\to1$、(3.3) 是 p.21 的加法特征 $\chi(x)=\chi_0(\mathrm{tr}_{F/\mathbb Q}(x))$，都不是「对类的求和」，而 (3.17) 是 $G(F)$-类之和、(3.19) 是其 $G(\mathbb A_F)$ 版本；②同段上一句已正确自引「de (3.19) est écrite sous la forme (3.20)」，且 p.31–32 的 (3.20) 恰好紧接 (3.19)。两条独立冲突 ⇒ high。两处引用都不涉及本包任何卡片的正面断言（本包未按错号引用），故 errata「影响卡片」列留空，卡片不加 corrections。E2/E3 只影响行文，依据 2 记 `-`。勘误明细同时写入 `errata.tsv`。

### 未列为勘误的疑点

- p.45 脚注 10：「Un rapporteur a été troublé par cette limite double. Avec raison. En effet l'ordre des limites est indifférent.」——先说「他有理由不安」又说「顺序无关」，逻辑上别扭，但这是修辞而非数学错误；本文也未给一致收敛证明（已记入 D3 的 gaps）。
- p.10 「un mélange d'additif et de multiplicatif」：指 $L_v(s,\rho)$ 作为算子族的双重身份，不是笔误。
- (4.5) 的方向：初读怀疑应为除法，但 (3.5)+(3.6)、(5.5) 的显式计算、$G_m/\mathbb Q_p$ 的 $\lvert\mathbb Q_p^\times\rvert=q^{\dim T}/L(1,\sigma_T)$ 三处一致，确认是乘法，**不列为勘误**（详见 trace.md 的弯路记录）。
- p.47 用「$s\downarrow1$」（$s$ 下降）而 Prop. 5.6 的逐位陈述写「$s\to1$」，是同一件事的两种写法。

### 版本与页码

- 底本 v2（2010-09-29）54 页；v1（2010-03-24）未取得。印刷页与 PDF 页一一对应（p003 页脚 3，p054 为最后）。
- 发表版 199–243 共 45 页，与 v2 的 54 页排版不同，**式号不可直接搬到发表版**（这也是 E1 只能靠内部自洽判定的原因）。
- arXiv 版把引言与 §1 连续编号（引言无编号），发表版可能另加编号，引用一律以 v2 页码为准。

## 5. 不懂

1. **为什么 (3.30) 的常数只能是 $\pm1$**：作者用「两边同次、$W$-不变」加比较最高权项，只对 $F=\mathbb Q$、$T$ 分裂写出；一般基域上 $\omega_A$ 与 $\omega_T$ 的比较缺一个整体单位（$\mathbb A_F^\times/F^\times$ 的类数），我不确定这一步在一般 $F$ 上到底怎么补。
2. **$G^{tvl}$ 的几何意义**：「判别式赋值 $\le1$」在局部域上对应什么约化几何，作者只用 Steinberg 的余维估计。为什么偏偏是 $\le1$ 而不是 $\le2$，读完仍只有「刚好够用」的印象。
3. **双重极限的一致性**：$\hat\theta_{S'}(0;s)$ 对 $s$ 的极限在 $S'$ 上是否一致？若不一致，(4.13) 的次序就真的是被规定的而非可交换的，本文脚注没有回答。
4. **非椭圆环面项的「先加后减」**：p.45 说要在 $\theta-\varphi$ 与 $\hat\theta-\hat\varphi$ 的差上做，$\varphi$ 的具体形式（内窥转移）本文没写，我无法验证这部分是否真能闭合。
5. **为什么要 $G_{der}$ 单连通**：文中说 $z$-扩张可做到，但 $z$-扩张会改 $G$ 的中心、从而改 (3.10) 的 $\tau(G)$；这一改法对 $\iota(F,T,G)=\tau(G)/\tau(T)$ 的影响我没算清。
