# 精译选段

四段均取自上文骨架中的关键节点（p.3 引言立场、p.25 Steinberg–Hitchin 底、p.38 为何需要截断、p.46 主项），译文按原句逐句对译，术语沿用 terms.tsv 的定名。

## [p.3] L 函数、L 包与 Arthur 分类

> Les fonctions L sont des produits (pris sur toutes les places v finie ou infinie) $L(s,\pi,\rho)=\prod_v L(s,\pi_v,\rho)$ rattachés à des formes automorphes ou plutôt à des L-paquets de formes automorphes d'un groupe $G$ et à une représentation $\rho$ de son L-groupe. Arthur a proposé une classification des formes automorphes qui ne sera réalisé qu'à partir de la fonctorialité, qui elle-même ne peut sans doute être établie qu'en même temps que la classification.

L 函数是遍取所有位（有限位或无限位）的乘积 $L(s,\pi,\rho)=\prod_v L(s,\pi_v,\rho)$，它附着于自守形式——更准确地说，附着于群 $G$ 的自守形式的 L 包——并附着于 $G$ 的 L 群的一个表示 $\rho$。Arthur 提出了自守形式的一种分类，而这种分类只有在函子性到手之后才会实现；反过来，函子性恐怕也只能与分类同时建立。因此，要理解本文的策略，至少要理解这样一种分类将由哪些要素组成；而要在一般情形下建立它，人们预期要动用迹公式与递归。

## [p.25] 为什么要把稳定类搬到 Steinberg–Hitchin 底上

> Dans cet article nous ne traiterons que la partie elliptique régulière de la formule des traces […] Pour l'utiliser il nous faudra une description convenable des classes de conjugaison semi-simples stables, donc de ce que nous appelons la base de la fibration de Steinberg-Hitchin. […] Il s'avère que les classes stables dans $G_{der}(F)$ sont rattachées aux points d'un espace vectoriel de dimension finie sur $F$ et cela permet de traiter la somme qui apparaît dans la formule des traces d'une tout autre façon que celles utilisées antérieurement.

本文只处理迹公式的椭圆正则部分，这一部分将用于一个 $f=\prod_v f_v$，其中各 $f_v$ 光滑且紧支。为了使用它，我们需要对稳定的半单共轭类有一个合适的描述，也就是对我们所称的 Steinberg–Hitchin 纤维化的底有一个合适的描述。事实是，$G_{der}(F)$ 中的稳定类附着于 $F$ 上某个有限维向量空间的点；这就使迹公式中出现的那一个和可以用与以往完全不同的方式来对待。作者随后提醒读者：$F$ 既可以是数域，也可以是函数域——这一句是全文两套论证（§1 数域、§2 函数域）的分岔口。

## [p.38] 为什么必须截断才能做 Poisson 求和

> Les fonctions $\theta_v(a;s)$ de la formule (3.32) sont des fonctions sur $A_v$ à support compact. Il est bien connu qu'elles sont bornées mais pas nécessairement lisses. […] la transformée de Fourier locale, $\hat\theta_v(a;s)$, n'est pas à support compact et la convergence de l'intégrale qui définit la transformée de Fourier globale $\hat\theta(a;s)=\prod_v\hat\theta_v(a;s)$ n'est pas acquise. Puisque nous proposons d'utiliser la formule de Poisson, le comportement de $\theta_v$ et de $\theta$ exige une étude plus poussée.

(3.32) 中的函数 $\theta_v(a;s)$ 是 $A_v$ 上具有紧支集的函数。众所周知，它们有界，但未必光滑。除局部问题之外，乘积 $\theta(a;s)=\prod_v\theta_v(a_v;s)$ 的行为即使取 $s=1$、各 $f_v$ 为 $G(O_v)$ 的特征函数也并不显然。特别地，局部 Fourier 变换 $\hat\theta_v(a;s)$ 不具有紧支集，而定义整体 Fourier 变换 $\hat\theta(a;s)=\prod_v\hat\theta_v(a;s)$ 的那个积分是否收敛也还没有着落。既然本文打算使用 Poisson 公式，$\theta_v$ 与 $\theta$ 的行为就需要更细致的研究，因为通常形式的 Poisson 公式要求函数在自对偶对 $F\subset\mathbb A$ 上足够好，而这里的 $\theta$ 连逐位的紧支都保不住。作者随即说明，这一步的具体想法来自 Jayce Getz 的一个观察：他在 [G] 中已经遇到过类似的困难，因此本文改用截断的 Poisson 公式，先取 $S'$ 外的测试函数为 $1_{K_v}$，把 $S'$ 之外的因子打包，再对 $S'$ 取极限。

## [p.46] 主项就是平凡表示的贡献

> À présent l'évidence la plus persuasive de la promesse de notre stratégie est qu'elle permet d'isoler la contribution dominante pour $G$ semi-simple et simplement connexe […] Il s'avère que ce terme dominant est donné par $\hat\theta(0)$. […] Il en résulte que la seule représentation automorphe de dimension 1 de $G_{der}(\mathbb A_F)$ est la représentation triviale $\pi_0$.

目前，我们的策略之许诺最有力的证据在于：它允许把 $G$ 半单且单连通时的主贡献分离出来。事实上，对任何满足本文条件的群，区别 $G=G_{der}$ 与一般情形只剩下形式上的问题。结果是，这个主项由 $\hat\theta(0)$ 给出。我们设 $G=G_{der}$，并且 $G$ 几乎处处——甚至处处——拟分裂；于是 $G_{der}(F_v)$ 的导出子群就是它自己。由此推出，$G_{der}(\mathbb A_F)$ 唯一的 1 维自守表示是平凡表示 $\pi_0$；这一步用的是 $G$ 处处拟分裂时导出子群的 Arthur 参数只有平凡一个，脚注把 [St2] 列为可查的出处。据 (1.3)，对 $G$ 的 L 群的表示 $\rho$ 与 (1.14) 的测试函数 $f$，主项因此是 $\prod_i\zeta^S(s+i)\prod_{v\in S}\mathrm{tr}\,\pi_v(f_v)$，其中整数 $i$ 取自与主幂零元相连的 $\mathrm{SL}(2)\to{}^L G$ 嵌入，是 $z\mapsto\rho\cdot\varphi\begin{pmatrix}z&0\\0&z^{-1}\end{pmatrix}$ 各权的半。它等于 $\mathrm{tr}\,\pi_0(f)$，也就等于 $\int_{G(\mathbb A_F)}f(g)\,dg=\prod_v\int_{G(F_v)}f_v(g_v)\,dg_v$——这正是本文要证的主项。
