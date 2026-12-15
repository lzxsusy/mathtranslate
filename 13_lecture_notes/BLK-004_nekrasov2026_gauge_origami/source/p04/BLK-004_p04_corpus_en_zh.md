# Nikita Nekrasov, Pre-Strings 2026, Supersymmetric Gauge Theories, Localization, and Gauge Origami · 第 4 讲（4/5）— 英中对照

英文＝转写纠错稿，中文＝对照本课程 BLK-004 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。
本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。


## §1 开场：Gieseker–Nakajima 模空间与待算的等变积分

**[00:00:02–00:01:14]** §1 开场：Gieseker–Nakajima 模空间与待算的等变积分 · 引子

> Is it on now? I think it's now. Okay, good. Good. So, yesterday we learned about the ADHM construction of the moduli space of instantons, and I told you that there is a way to slightly deform the space-time in such a way that the moduli space becomes smooth and so we are we can reduce the problem of computing the complicated infinite dimensional path integral to something which is mathematically manageable namely we need to compute the sum of integrals over there this nicely so this is Gieseker–Nakajima

现在开着吗？我想现在开了。好，很好。很好。那么，昨天我们学了瞬子模空间的 ADHM 构造，我告诉过你们，有一种方式可以把时空稍微形变一下，使得模空间变得光滑，于是我们就可以把计算那个复杂的无穷维路径积分的问题，约化为某种在数学上可处理的东西，也就是我们需要计算那边这些积分之和，这样挺好，所以这就是 Gieseker–Nakajima

**[00:01:17–00:02:26]** §1 开场：Gieseker–Nakajima 模空间与待算的等变积分 · 引子

> moduli space, I will not tell you what is this moduli space of in mathematical language, in physics language it is the moduli space of instantons, of U(N) instantons, so here it's important that the gauge group is actually U(N), not SU(N), because you cannot define SU(N) gauge fields on noncommutative space, and so what we want to integrate is the exponential of the negative of the equivariant differential applied to the connection form, pre-connection form lambda A bar and the equivariant differential depends on the parameter A so A lives in the Lie algebra of the gauge group and the way I set up things so actually we can think that we can view A as a complex parameter

模空间，我不会告诉你这个模空间在数学语言里是什么的模空间；在物理语言里，它是瞬子的模空间，U(N) 瞬子的模空间，所以这里重要的是规范群实际上是 U(N)，而不是 SU(N)，因为你不能在非对易空间上定义 SU(N) 规范场；而我们要积分的是等变微分作用于联络形式、即预联络形式 lambda A bar 上所得结果的负值之指数，而这个等变微分依赖于参数 A，所以 A 生活在规范群的李代数里；按我安排的方式，其实我们可以认为可以把 A 看作一个复参数

**[00:02:26–00:03:01]** §1 开场：Gieseker–Nakajima 模空间与待算的等变积分 · 引子

> and A-bar as its conjugate, but really the integral will be A-bar independent. So it's going to be a function of A only. And so here lambda, so I said about the real normalization which defines lambda. I didn't spell it out in detail. For now, you can just think of lambda as a fugacity. So like exponential of chemical potential for the instanton charge.

而 A-bar 是它的共轭，但实际上这个积分将不依赖于 A-bar。所以它只会是 A 的函数。那么这里的 lambda，我说过定义 lambda 的那个实归一化。我没有详细展开。目前你们可以把 lambda 就当成一个逸度。就像是瞬子荷的化学势的指数。


## §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB

**[00:03:01–00:03:41]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> Now, I alluded to, I didn't explain it in detail, but such integrals have a way of being computable by simpler means than just integrating over the whole space. And that's the subject of localization. So let me spend a few moments reviewing that. So localization in equivariant cohomology. So the setup.

现在，我提到过但没有详细解释，这类积分有一种方式可以用比在整个空间上积分更简单的方法算出来。这就是局域化的主题。那么让我花几分钟回顾一下。也就是等变上同调中的局域化。那么先看设定。

**[00:03:43–00:04:20]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> abstractly, so abstract setup is a manifold with group action, something we've been talking about a lot, and so the space we want to study is a space of equivariant differential forms, which is just a space of functions on the supermanifold obtained by taking the tangent bundle to M, reversing the parity, multiplying by the Lie algebra, and dividing by the group.

抽象地说，抽象设定是一个带群作用的流形，这个我们讲过很多了，而我们要研究的空间是等变微分形式的空间，它不过是一个超流形上的函数空间，这个超流形是这样得到的：取 M 的切丛，反转宇称，乘以李代数，再除以群。

**[00:04:20–00:05:31]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> action simultaneously on the manifold, its tangent model, and on the Lie group by, on the Lie algebra by a joint action. So the way I wanted to represent this space, so the elements of this space are functions on Lie algebra valued in ordinary differential forms on your manifold M with the requirement that This map from xi to alpha xi is G-equivariant. So for any G and G, alpha of G inverse xi G is equal to G star alpha xi of xi. Okay, so that's the setting. And now imagine that I want to suppose that alpha is an equivariant form. And so fix phi, an element of the Lie algebra.

同时作用在流形上、它的切模型上，并且通过一个联合作用作用在李群上、也就是李代数上。那么我想用来表示这个空间的方式，是：这个空间的元素是从李代数到流形 M 上普通微分形式的函数，要求是从 xi 到 alpha xi 的这个映射是 G-等变的。所以对任意 G 和 G，alpha(G inverse xi G) 等于 G star alpha(xi)。好，这就是设定。现在设想我想要假设 alpha 是一个等变形式。那么固定 phi，李代数的一个元素。

**[00:05:33–00:06:03]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> so then alpha evaluated on phi is the differential form and so as a differential form if it has a top degree component I could integrate it over the manifold so the question is what can we say about the small partition function which is a function so it's a function on the Lie algebra and just from the fact that alpha was equivariant form it follows that this function

那么 alpha 在 phi 处的取值就是一个微分形式，而作为一个微分形式，如果它有最高次分量，我就可以把它在流形上积分，所以问题是：关于这个小的配分函数我们能说什么；它是一个函数，是李代数上的函数，而仅从 alpha 是等变形式这一事实就可以推出，这个函数

**[00:06:04–00:06:42]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> depends only on the conjugacy class of phi. So it's because, so I'm of course, I'm assuming here that there are no boundary terms. So in the simple case, let me just assume that the manifold has no boundary or that if there is a boundary, then alpha of phi decays sufficiently fast. This is actually more the case for our problem. So then there is a remarkable fact.

只依赖于 phi 的共轭类。这是因为，当然，我在这里假设没有边界项。所以在简单的情形下，我就假设流形没有边界，或者如果有边界，那么 alpha(phi) 衰减得足够快。我们的问题其实更属于这种情况。那么接下来有一个惊人的事实。

**[00:06:44–00:07:11]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> First observed by Dutch mathematicians Duistermaat and Heckman in a completely different form. So Duistermaat and Heckman were interested in the study of symplectic quotients and they were following the homology class of the symplectic form on the reduced, on the symplectic quotient, so something which I talked a little bit about.

最先由荷兰数学家 Duistermaat 和 Heckman 以一种完全不同的形式观察到。Duistermaat 和 Heckman 当时对辛商的研究很感兴趣，他们在追踪辛形式在约化空间上、在辛商上的同调类，这个我稍微讲过一点。

**[00:07:11–00:07:39]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> And so they were interested in how this cohomology class depends on the parameter like zeta in the level of the moment map. So if you change the level of the moment map for the abelian reduction, you get symplectic manifolds with varying symplectic form. And so what Duistermaat and Heckman observed was that the cohomology class was linear in this parameter from that.

于是他们感兴趣的是，这个上同调类如何依赖于参数，比如矩映射的能级中的 zeta。所以如果你改变阿贝尔约化的矩映射能级，就会得到辛形式随之变化的辛流形。而 Duistermaat 和 Heckman 观察到的是，这个上同调类关于这个参数是线性的，由此

**[00:07:39–00:08:22]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> you could derive the following remarkable fact that for the symplectic manifold with the U(1) action or the torus action so now if V is the vector field which generates this action and the Hamiltonian because it comes with the Hamiltonian H then Duistermaat–Heckman the observation about the cohomology class of the reduced symplectic form led to the following

可以推出下面这个惊人的事实：对于带 U(1) 作用或环面作用的辛流形，现在如果 V 是生成这个作用的向量场，并且有哈密顿量，因为它带有一个哈密顿量 H，那么 Duistermaat–Heckman 关于约化辛形式上同调类的观察就引出了下面这个

**[00:08:22–00:09:46]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> remarkable formula that the integral over the manifold with respect to the symplectic volume form of the exponential of the negative of the Hamiltonian is equal to the sum over the critical points so the fixed points of the of the U(1) action e to the negative the value of the Hamiltonian at such point divided by beta to the power m so M is the half of the dimension of my symplectic manifold and here you have a product of integers which you compute by linearizing the U(1) action on the tangent space to your manifold M at the fixed point P and so this so if you have a

惊人的公式：关于辛体积形式、以哈密顿量负值为指数的那个东西在流形上的积分，等于对临界点——也就是 U(1) 作用的不动点——求和，每项是 e 的负的该点处哈密顿量值次方，除以 beta 的 m 次方，其中 m 是我这个辛流形维数的一半；而这里你有一个整数之积，它通过把 U(1) 作用在流形 M 上固定点 P 处的切空间上线性化算出来。所以这……所以如果你有一个

**[00:09:48–00:10:20]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> The group action on the manifold, and this group preserves a point, then you can linearize this group action, and so you will get the representation of your group on the tangent space, and so that would mean that this tangent space will split as a sum of irreducible representations of U(1), so you know the group of rotations has, its irreducible representations are two real dimensional, and so they look like rotations of a two-dimensional plane,

流形上的群作用，如果这个群保持一个点不动，那么你可以把这个群作用线性化，于是你会得到你的群在切空间上的表示，这就意味着这个切空间会分解成 U(1) 的不可约表示之和；你知道，旋转群，它的不可约表示是二维实的，所以它们看起来就像二维平面上的旋转。

**[00:10:20–00:11:05]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> The only difference between different representations is the rate of rotation. And so the representations are classified by a choice of an integer. So this integer tells you how many times you make the rotation of the plane as you make the whole rotation on the group. And so there are these local integers, which, let me call them Ws. They're called weights.

不同表示之间唯一的区别是旋转的速率。所以这些表示由一个整数的选取来分类。这个整数告诉你，当你在群上转一整圈时，你在平面上转了多少次。所以有这些局部整数，让我把它们叫 Ws。它们叫作权。

**[00:11:14–00:11:44]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> So something which is, okay, we'll actually skip it. So there is some issue with this choice of the sign of those weights. It has to do with the choice of orientation. So the symplectic form gives you a way of arranging things. So you could say that one vector is first and the second vector is the second if the value of the symplectic form on the pair of vectors is positive. So that gives you a way for arranging things. And so the claim is that

那么某个东西，好，我们其实跳过它。这些权的符号选取有点问题。这与定向的选取有关。辛形式给了你一种安排次序的方式。你可以说一个向量在前、第二个向量在后，如果辛形式在这一对向量上的取值为正。这样就给了你一种安排次序的方式。而断言是

**[00:11:44–00:12:20]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> All you need to do, you just need to sum over all fixed points. And at each fixed point, you need to do some local computation involving these weights. So this, of course, assumes that the points are isolated. So if your group acts with them, so in general, it might have fixed submanifolds, then the formula is slightly more complicated.

你只需要做一件事，就是对所有不动点求和。在每个不动点处，你需要做一些涉及这些权的局部计算。当然，这假设这些点是孤立的。所以如果你的群作用〔?〕，一般来说，它可能有固定子流形，那么公式就稍微复杂一些。

**[00:12:21–00:12:50]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> So what was interesting from the physics point of view was that this was an example of a WKB formula, because you can view, you can look at this, so if you think of beta as being the, maybe if you make beta imaginary, this formula is completely analytical beta, so if I make it imaginary, it looks like you're computing an oscillating integral, and on the right-hand side, what you see are exactly the points where the phase of this oscillating integral is stationary.

从物理观点看有趣的是，这是 WKB 公式的一个例子，因为你可以看，你可以把 beta 看作……也许如果你让 beta 变成虚数，这个公式关于 beta 是完全解析的，所以如果我把它取成虚数，看起来就像你在计算一个振荡积分，而在右边，你看到的正好是使这个振荡积分相位驻定的点。

**[00:12:50–00:13:30]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> In usual, in this typical situation, when you evaluate the oscillating integrals, you'll get, so this is the sum over stationary points, but then, so then indeed there is a contribution of the stationary point, and there is the square root of the determinant of the matrix of second derivatives, 1 over h-bar, this sum.

在通常的、这种典型情形下，当你计算振荡积分时，你会得到，这是对驻点求和，但是，确实有一个驻点的贡献，还有二阶导数矩阵行列式的平方根，1 除以 h-bar，这个求和。

**[00:13:31–00:14:34]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> question about the choice of the branch of the square root but then there is an infinite series of corrections in h-bar and this series is usually is not convergent so it's in a asymptotic series so next week you will hear yet another review about how to resum the series if possible but so the fact So what is observed by Duistermaat and Heckman is that there are situations where you have an integral of exactly this form, but there are no corrections beyond this one loop term. So this is called one loop, and these are high loop corrections. So Duistermaat and Heckman observed this fact. They actually had a more general claim. So the more general claim is you can have the action of not a single circle, but a torus.

关于平方根分支的选取问题，但之后还有 h-bar 的无穷级数修正，而这个级数通常不收敛，所以它是一个渐近级数，所以下周你们还会听到另一个回顾，讲在可能的情况下如何对这个级数重新求和，但是……所以事实是，Duistermaat 和 Heckman 观察到的是，有些情形下你有一个恰好是这种形式的积分，但除这个单圈项之外没有别的修正。所以这叫单圈，而这些是高圈修正。Duistermaat 和 Heckman 观察到了这个事实。他们其实有一个更一般的断言。更一般的断言是，你可以有的不是单个圆周的作用，而是环面的作用。

**[00:14:34–00:15:05]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> So then you have not one vector field, but a bunch of vector fields. So then here you would have not one temperature, but many temperatures or fugacities or chemical potentials. And so this formula will become even more interesting, but it will still have this exact WKB flavor.

那么你有的就不是一个向量场，而是一堆向量场。于是这里你有的就不是一个温度，而是许多温度，或者说逸度、化学势。这样这个公式会变得更有趣，但它仍然有这种精确的 WKB 风味。

**[00:15:12–00:16:13]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> So the point is that this denominator is built out of integers multiplied by the chemical potential. So the denominator is not always an integer, but it's an integral linear function of the parameters in exponential. So then came Sir Michael Atiyah and Bott, I think, and they recognized that what the was an example of localization and equivariant cohomology. And so this is what, so this is how to reformulate the claim. The formulation is the following, that the object that Duistermaat and Heckman are integrating is actually exponential. So you see this omega to the power m divided by m factorial, it's a term in the expansion of the exponential of omega.

所以要点是，这个分母由整数乘以化学势构成。所以分母不总是整数，但它在指数上关于这些参数是一个整线性函数。然后 Michael Atiyah 爵士和 Bott 出现了，我想是他们认识到，这个正是局域化和等变上同调的一个例子。所以这是，这就是如何重新表述这个断言。表述如下：Duistermaat 和 Heckman 在积分的对象其实是一个指数。你看到这个 omega 的 m 次方除以 m 阶乘，它是 omega 的指数展开中的一项。

**[00:16:13–00:17:28]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> the only term which you need to integrate because that you need to integrate the top degree form so this whole thing can be repackaged in this form and then you can interpret the vector beta 1 beta r as the element of the Lie algebra of the torus U(1) to the r so this is my phi and so what we want to So the observation is that this combination of the symplectic form, which is a form plus something linear in phi times the Hamiltonians, is actually the equivariantly closed form. So it's U(1) to the R. The only thing maybe is I need to change the sign. So remember, the equivariant differential is the sum of d plus i_V.

唯一需要积分的那一项，因为你需要积分最高次形式，所以这一整坨可以重新包装成这种形式，然后你可以把向量 beta 1 ... beta r 解释为环面 U(1) 的 r 次方的李代数元素，所以这就是我的 phi，而我们要……那么观察是，这个辛形式的组合——也就是一个形式加上某个关于 phi 线性乘以哈密顿量的东西——其实是等变闭形式。所以是 U(1) 的 R 次方。唯一可能的是我需要改符号。记住，等变微分是 d 加上 i_V 之和。

**[00:17:28–00:18:15]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> But what is V sub phi? This is precisely the sum beta. So these are my elementary, so these are vector fields which generate the individual circle actions. So if I apply this operator to this inhomogeneous differential form, which is just an example of an equivariant form of degree 2, so there are several things.

但 V_phi 是什么？这正好是 beta 之和。这些是我的基本……这些是生成各个圆周作用的向量场。所以如果我把这个算子作用到不齐次微分形式上，它就是一个 2 次等变形式的例子，那么有几件事。

**[00:18:21–00:18:54]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> And there is minus beta. So in the first line, D kills omega because we're on the symplectic manifold. So it acts on the Hamiltonians, produces differentials of Hamiltonians. On the second line, there is a term linear in beta, which is the contraction of vector field with the symplectic form.

还有负的 beta。那么在第一行，D 消去 omega，因为我们处在辛流形上。所以它作用在哈密顿量上，产生哈密顿量的微分。在第二行，有一个关于 beta 线性的项，也就是向量场与辛形式的缩并。

**[00:18:54–00:19:36]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> And then the last term is zero because the contraction of vector fields with the function is zero. So you cannot lower a degree below zero. And this is zero because this is the definition of the Hamiltonian. So this is my line here. So Duistermaat–Heckman formula is an example of such an integral. And so what I see here in both proof is that this formula holds for general equivariantly closed forms. And in fact,

最后一项是零，因为向量场与函数的缩并是零。所以你不可能把次数降到零以下。而这是零，因为这就是哈密顿量的定义。所以这是我这里的这一行。所以 Duistermaat–Heckman 公式就是这种积分的一个例子。因此我在这里看到，在两个证明中，这个公式对一般的等变闭形式都成立。而事实上，

**[00:19:37–00:20:47]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> In the case where a group which doesn't have to be a compact group or doesn't have to be a nonabelian group acts on your manifold, you choose maximal torus, so this choice of phi, so phi defines a maximal torus inside the group. How does it define it? It defines it using Hermann Weyl's argument, namely if you take the The one parametric subgroup, which is generated by phi, so this, so when s belongs to r, this actually densely fills a torus inside the group. Just think about, take a general anti-Hermitian matrix of size 2x2 with zero trace, and think about its exponential with an arbitrary coefficient, so there is a specific

在一个群作用在你的流形上的情形，这个群不必是紧群，也不必是非阿贝尔群，你选取极大环面，所以这个 phi 的选取，phi 定义了群内的一个极大环面。它怎么定义呢？它是用 Hermann Weyl 的论证定义的，也就是如果你取由 phi 生成的一参数子群，那么当 s 属于 R 时，这实际上稠密地填满群内的一个环面。想一想，取一个 2x2 的、迹为零的一般反厄米矩阵，再想它带任意系数的指数，那么有一个特定的

**[00:20:47–00:21:26]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> a abelian subgroup of the group SU , namely the subgroup of matrices which are diagonal in the basis where you diagonalize your original matrix. And so that's a specific torus which this element defines. Generically, of course, I'm assuming that this is a generic element. And so, so I T and both, Duistermaat–Heckman, I think double N.

SU 群的一个阿贝尔子群，也就是在把原矩阵对角化的基下为对角矩阵的那个子群。所以这就是这个元素定义的特定环面。一般来说，当然，我假设这是一个一般的元素。那么所以〔?〕Duistermaat–Heckman，我想 double N。

**[00:21:26–00:22:01]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> So they tell you that this integral is equal to the sum over the fixed points of the torus action on the manifold, assuming these are points, not submanifolds. So what you need to do, you just evaluate. So you take the zero degree component of alpha. The tricky thing is that I'm integrating the top degree component of alpha, like here on the left-hand side.

他们告诉你，这个积分等于环面作用在流形上的不动点之和，假设这些是不动点而不是子流形。所以你要做的只是求值。你取 alpha 的零次分量。微妙之处在于，我积分的是 alpha 的最高次分量，就像这里左边那样。

**[00:22:01–00:22:35]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> So I had to expand the exponential to get a degree 2M differential form, but on the right-hand side in the numerator, I only see the zero degree component of alpha. So they talk to each other. And then here I have the similar product. Now it's the value of the weight of the ith weight of the linearization of the torus action on the tangent space. So again,

所以我得展开指数来得到 2M 次的微分形式，但在右边的分子里，我只看到 alpha 的零次分量。所以它们相互呼应。然后这里我有类似的乘积。现在它是环面作用在切空间上线性化的第 i 个权的值。那么同样，

**[00:22:42–00:23:11]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> So here, these are the representations, the irreducible representations of the torus. They're also two-dimensional. So if you have a U(1) or U(1) to some power, the irreps of that group are always two-dimensional. The difference is that between U(1) or U(1) to the R is that the weights will be just R-dimensional vectors now.

所以这里，这些是环面的表示，不可约表示。它们也是二维的。所以如果你有一个 U(1) 或者 U(1) 的某次幂，那个群的不可约表示总是二维的。区别在于，在 U(1) 和 U(1) 的 R 次方之间，现在权只是 R 维向量。

**[00:23:12–00:24:20]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> And so they compare them with this element of the Lie algebra, phi, and get something linear on the Lie algebra with integral. So this is our component integral vector. That's it. So the thing to keep in mind is that this expression has signs. So it's unlike the steepest descent approximation where you keep the, when you only look at the value at the critical point with the minimal value of your function and exponential, here you keep all contributions, and some of them will come with positive and some of them will come with negative signs. So I will invite you to do this computation for the two-dimensional sphere, which has a U(1) action, just rotation around the vertical axis. The Hamiltonian will be just the function, the projection to the vertical axis.

所以它们把这个与李代数的这个元素 phi 比较，得到一个李代数上整系数的线性东西。这就是我们的分量整向量。就是这样。要记住的是，这个表达式带符号。它不像最速下降近似，在那种近似里你只保留，当你只看函数最小值处的临界点的值和指数时，这里你保留所有贡献，其中一些会带正号，一些会带负号。所以我会请你们对二维球面做这个计算，它有 U(1) 作用，就是绕竖直轴的旋转。哈密顿量就只是那个函数，即到竖直轴上的投影。

**[00:24:21–00:25:17]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

> and you will see that the integral will be the sum of two terms, in fact the difference, something like that. So that gives you a way of computing integrals if you're lucky enough that your integrand is in equivariant form. But the job now is to classify the fixed points and to understand how the group action linearizes near those fixed points.

你会发现这个积分是两项之和，其实是差，类似那样。所以如果你的被积函数恰好是等变形式，这就给了你一种计算积分的办法。但现在的工作是分类不动点，并理解群作用在这些不动点附近如何线性化。


## §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点

**[00:25:19–00:26:16]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

> So this is the equivariant form. So we could expect localization in the same material fashion. The trouble is that if I take the maximal torus, the T-fixed locus is not zero-dimensional. So roughly speaking, this locus of fixed points consists of the configurations

那么这就是等变形式。所以我们可以以同样的〔?〕方式期待局域化。麻烦在于，如果我取极大环面，T-不动点轨迹就不是零维的。所以粗略地说，这个不动点轨迹由这样的构型组成

**[00:26:25–00:27:21]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

> So it's roughly the k-th symmetric product of R4. So it's a space of configurations of k points. It is slightly more complicated than just symmetric product. It's the so-called Hilbert scheme of points. But this is a minor detail. The point is that it's a space with dimensionality and with complicated normal bundle. So the direct use of the fixed point formula is not possible. You need to have a version of the formula with the invariant sub-manifolds. And so that's a messy business. But the trick is that maybe you can find a larger group which acts on this space with isolated points.

所以它大致是 R4 的第 k 个对称积。所以它是 k 个点构型的空间。它比单纯的对称积稍微复杂一点。它是所谓的点希尔伯特概形。但这是个次要细节。要点是，它是一个有维数、并且法丛很复杂的空间。所以不能直接使用不动点公式。你需要有公式的带不变子流形的版本。那是件麻烦事。但窍门是，也许你可以找到一个更大的群，它作用在这个空间上且不动点是孤立的。

**[00:27:21–00:28:50]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

> compute this integral as a function of phi for the larger group and then if you'd like you can take a limit so trick so if M so if there are maybe two groups acting on your manifold so compute compute the the integral by fixed points of larger torus and then try to take a limit when the the parameter for the additional group is sent to zero. So try to compute Z of phi in this way. So find the larger group with isolated fixed points, and then if you don't need this larger group, just send the corresponding parameter to zero. In this example, the analogous trick would be to say that if you want to compute the volume of the sphere,

对更大的群，把这个积分作为 phi 的函数算出来，然后如果你愿意，可以取极限，所以窍门就是，如果 M，如果可能有两个群作用在你的流形上，那么就用更大环面的不动点去计算这个积分，然后试着在额外群对应的参数趋于零时取极限。所以试着用这种方式计算 Z(phi)。所以找到不动点孤立的大群，然后如果你不需要这个更大的群，就把相应的参数送到零。在这个例子里，类似的窍门是说，如果你想计算球面的体积，

**[00:28:50–00:29:36]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

> First compute its equivariant volume with its exponential factor and then send beta to zero. Then the contribution of each term will be singular, but in the sum, the singularities will cancel. And you'll get an interesting relation between the volume of the sphere and its heights, the heights of its north and south poles. So, yes. This is what I said. It's a space. Yes, yes. It's a submanifold, yes. It's a space of point-like instantons.

先带着指数因子计算它的等变体积，然后把 beta 送到零。那时每一项的贡献都会是奇异的，但在求和里，奇性会抵消。你会得到球面体积与它的高度——它南极和北极的高度——之间的一个有趣关系。那么，对。这就是我说的。它是一个空间。对，对。它是一个子流形，对。它是点状瞬子的空间。

**[00:29:45–00:30:33]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

> Not R4, not. It's a submanifold of this moduli space of instantons. So it's a point, a particular point of that space is a configuration of K points on R4, the centers of the instantons. So, in the language of the matrices B1, B2, I, and J, roughly speaking, J is 0 for this locus, I is almost 0, and B1 and B2 are essentially, so B1 and B2 commute, so if you could diagonalize them, then the joint eigenvalues would be a collection of K points on C2, and that's roughly what this space parameterizes.

不是 R4，不是。它是瞬子模空间的子流形。所以它是一个点，那个空间的一个特殊点就是 R4 上 K 个点的构型，即瞬子的中心。那么，用矩阵 B1、B2、I、J 的语言来说，大致上，J 在这个轨迹上为 0，I 几乎是 0，而 B1 和 B2 本质上，B1 和 B2 对易，所以如果你能把它们对角化，那么联合本征值就会是 C2 上 K 个点的一个集合，而这大致就是这个空间所参数化的东西。

**[00:30:41–00:31:14]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

> I mean, it's a bit, okay, it's a bit, I mean, I simplified. So actually, this fixed locus splits into the branches labeled by the partitions of K as a sum of N integers, and then this is actually the disjoint union of all partitions of K into sum of K parts, N parts.

我是说，这有点，好，这有点，我是说，我简化了。实际上，这个固定轨迹分成由 K 分拆成 N 个整数之和所标记的分支，然后这其实是所有把 K 分拆成 K 个部分之和——N 个部分——的不交并。

**[00:31:14–00:31:54]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

> and then you have the product of Hilbert schemes of K1, K2, KN points on C2. So this is the exact mathematical statement. So this is the fixed point locus. This is always... Well, if K equals to zero, it's zero-dimensional. So some of these parts could be zero. I mean, K1 could be zero. But the sum has to be K. So, yeah, it is always... The dimension is 2K. Complex dimension is 2K.

然后你有 C2 上分别有 K1、K2、KN 个点的希尔伯特概形之积。所以这就是精确的数学陈述。这就是固定点轨迹。它总是……嗯，如果 K 等于零，它就是零维的。所以这些部分里有一些可能是零。我是说，K1 可能是零。但总和必须是 K。所以，对，它总是……维数是 2K。复维数是 2K。

**[00:32:04–00:33:16]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

> No, there is no canonical way to design H. It's the art to find such an H. So we will find such an H for our problem. So we are lucky to be working on the space R4, which has a lot of interesting symmetries. And so the symmetry which we want to use, which is preserved by the deformation taking the The original instantons to this Gieseker–Nakajima moduli space is the group U(2) of rotations. So this is going to be my group H. So this is the group which preserves a particular complex structure. So you see I had to fix the complex structure on R4. So what is the choice? What selected this complex structure is actually the choice of the deformation parameter.

不，没有构造 H 的典范方式。找到这样的 H 是一门艺术。所以我们会为我们的问题找到这样的 H。我们很幸运工作在空间 R4 上，它有许多有趣的对称性。我们想使用的对称性，也就是把原瞬子变到 Gieseker–Nakajima 模空间的形变所保持的对称性，是旋转群 U(2)。所以这将是我的群 H。这个群保持一个特定的复结构。你看，我得固定 R4 上的复结构。那么选择是什么？选中这个复结构的东西，其实是形变参数的选取。

**[00:33:16–00:33:57]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

> So in general, you can deform these ADHM equations by vector in R3. That's the equations you can study. But you can always rotate this vector by the ordinary rotation of R4 to make it point in one particular direction. Let's say it points in the third direction. So that gives a specific complex structure.

所以一般来说，你可以用 R3 中的一个向量来形变这些 ADHM 方程。这是你可以研究的方程。但你总可以用 R4 的普通旋转把这个向量转到一个特定方向。比如说它指向第三个方向。这就给出了一个特定的复结构。

**[00:33:57–00:34:47]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

> So the choice of this complex structure breaks the general rotation group to the group U(2). So this is the group which acts on Z1 and Z2 by general transformations. So it's a matrix alpha, beta, gamma, delta, which is in U(2). So it's a unitary, but not necessarily with the unit determinant. And so that's the group which we'll be using for the further reduction of the set of fixed points.

所以这个复结构的选取把一般旋转群破缺到群 U(2)。这个群通过一般变换作用在 Z1 和 Z2 上。所以它是一个矩阵，alpha、beta、gamma、delta，属于 U(2)。所以它是酉的，但不一定行列式为 1。这就是我们接下来用来进一步约化不动点集合的群。

**[00:34:47–00:35:23]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

> So this is for the torus of the gauge group, and now inside this space there is a smaller subspace, which now is zero-dimensional, which are the fixed points of the combined action of the group of constant gauge transformations, in fact the maximal torus of that group, and the group of rotations preserving complex structure, in fact the maximal torus of that group.

所以这是对于规范群的环面，而现在在这个空间里有一个更小的子空间，它现在是零维的，也就是由常值规范变换群——其实是它那个群的极大环面——和保持复结构的旋转群——其实是它那个群的极大环面——的联合作用的不动点。

**[00:35:23–00:36:20]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

> So the maximal torus, so once again, in our case, G is U(N), H is U(2), so these are rotations, and so the maximal torus of this group acts by just phase rotations of the two coordinate functions. So geometrically, just take R4, split it as an orthogonal sum of two planes, and just do independent rotations in those planes.

那么极大环面，再说一次，在我们的情形里，G 是 U(N)，H 是 U(2)，所以这些是旋转，而这个群的极大环面只通过两个坐标函数的相位旋转来作用。所以几何上，只需取 R4，把它分成两个平面的正交和，然后在这两个平面里做独立的旋转。

**[00:36:20–00:37:57]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

> So what are the fixed points? The fixed points are now, so instead of the union over a single partition of K into N parts, now we will have a more sophisticated set of N partitions, N Young diagrams, such that the sizes sum up to K. And so these guys are points, so this is for mathematically oriented part of the audience, so these are points, so these are just points, they are isolated points, so these are special, so the picture I drew yesterday was that, so the modulus space of instantons looks like a cone from the outside, but then this deformation replaces the conical singularity by kind of a smooth part,

那么不动点是什么？现在不动点是，不再是单个把 K 分拆成 N 个部分的分拆上的并，现在我们将有一个更精细的 N 个分拆的集合，N 个杨图，使得大小总和为 K。而这些家伙是点，这是对听众里数学取向的那部分人说的，这些是点，就只是点，它们是孤立点，所以这些是特殊的，我昨天画的图是，瞬子模空间从外面看像一个锥，但这个形变把锥形奇点替换成了某种光滑的部分，


## §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学

**[00:37:57–00:38:44]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

> and then on the smooth part you have a bunch of special points and so each of these points is something like that now to maybe remove the veil of mystery let me give you a little bit more information about those fixed points so after all so remember what we are doing so we need to solve the ADHM equations so find the matrices

然后在光滑部分上你有一堆特殊的点，所以这些点每个都大致长那样，现在为了稍微揭开神秘的面纱，让我给你们多讲一点关于这些不动点的信息，毕竟，记住我们在做什么，我们需要解 ADHM 方程，也就是找到矩阵

**[00:39:02–00:40:16]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

> So the solutions of those equations would give you the whole moduli space, but now we want special solutions. Special solutions are such that given an element A, which is the element of the Lie algebra of the group So the maximal torus of the group U(N) is a group of diagonal matrices. Its Lie algebra is n-dimensional vector space. I complexify, so I get n-dimensional complex vector space. And so the parameter, an element of this Lie algebra is just an n-tuple of complex numbers. And so the second argument, so this is my additional trick. So something which I introduced to

那么这些方程的解会给出整个模空间，但现在我们要特殊的解。特殊解是这样的：给定一个元素 A，它是群的李代数的一个元素。群 U(N) 的极大环面是对角矩阵构成的群。它的李代数是 n 维向量空间。我复化一下，就得到 n 维复向量空间。所以参数，这个李代数的一个元素，就是一串 n 个复数。而第二个参数，这是我的额外窍门。是我引入的某个东西，用来

**[00:40:16–00:40:49]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

> regularize maybe or simplify the fact that instead of integrating over those complicated spaces, I want to sum over the isolated points. And so since this is something I introduced as a kind of regularization parameter, I chose to call it epsilon. And this epsilon is actually two numbers. So this comes from the maximal torus of the group of rotations of four-dimensional Euclidean space.

正则化，或者简化，使得我不必在那些复杂的空间上积分，而是对孤立点求和。既然这是我作为某种正则化参数引入的东西，我就把它叫作 epsilon。而这个 epsilon 其实是两个数。它来自四维欧氏空间的旋转群的极大环面。

**[00:40:49–00:42:19]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

> the quadruple b1, b2, i, and j such that the infinitesimal or actually finite transformation with those parameters can be undone by compensating group element and I'm so I'm going to cheat a little bit and just I will not be solving this equation it's hard to solve it I will replace it by the stability condition. So you will quote some result which is not too difficult to understand if you like gradient flows, but let me just quote it. So solving this equation, this is equivalent to saying that for any subspace K prime inside K such that the image

四元组 b1、b2、i、j，使得带这些参数的无穷小变换——其实是有限变换——可以被补偿群元素抵消，而我……所以我要稍微作弊一下，我不会去解这个方程，它很难解，我会用稳定性条件来替代它。我会引用某个结果，如果你喜欢梯度流，它不太难理解，但让我就直接引用它。所以解这个方程，等价于说，对 K 内的任意子空间 K prime，使得其像

**[00:42:20–00:43:46]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

> of I. Remember, I was the map from N to K, and J was the opposite map, and B1 and B2 were operators in K. So if the subspace is such that the image of N is contained in it, and it is invariant under the action of B1 and B2, then it follows that K' is either equals to 0 or No, it is, okay, so it's properly, so it follows a key, prime is equal to k. So this is called stability, and so instead of solving this equation with positive parameters zeta, you can just try to check that this stability condition is satisfied, so it's equivalent. And so I will be now only concerned with solving the first equation, imposing stability and imposing the invariance under the

I 的像。记住，I 是从 N 到 K 的映射，J 是反向的映射，B1 和 B2 是 K 里的算子。所以如果子空间满足 N 的像包含在其中，并且它在 B1 和 B2 的作用下不变，那么就有 K' 要么等于 0，或者……不，它是，好，所以准确地说是推出 K prime 等于 K。所以这叫作稳定性，于是你不用在正参数 zeta 下去解这个方程，你可以只试着检查这个稳定性条件是否满足，所以它是等价的。那么我现在只关心解第一个方程、施加稳定性、并施加在……下的不变性

**[00:43:46–00:44:14]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

> transformations generated by A and epsilon. The payoff is now my conditions do not involve daggers. So everything is formulated in terms of complex holomorphic data. So now what about I? So I, so this is where I usually make a mistake.

由 A 和 epsilon 生成的变换。好处是我的条件现在不再涉及匕首号了。所以一切都是用复全纯数据来表述的。那么现在 I 怎么样？那么 I，我通常就是在这里犯错。

**[00:44:29–00:45:42]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

> So the left-hand side shows how my matrices B1, B2, I, and J transform under the exponentiation, under the action of the exponent of the algebra elements. So under the general group transformation from my global group. And the right-hand side says that the result can be undone by symmetry transformation. So it means that if you can find such G, for every A and epsilon, then your quadruple B1, B2, I, J corresponds to a fixed point, a fixed point of the maximal torus, which is the product of TG and TH. And so it means that at the fixed point, you have a representation. So you see, for every A and epsilon, I have an assignment of the group element, and this assignment is kind of...

左边显示我的矩阵 B1、B2、I、J 在指数化下、在代数元素的指数的作用下如何变换。也就是在我的全局群的一般群变换下。而右边说的是，结果可以被对称变换抵消。也就是说，如果你能对每个 A 和 epsilon 找到这样的 G，那么你的四元组 B1、B2、I、J 就对应一个不动点，极大环面的不动点，这个极大环面是 TG 和 TH 的乘积。所以这意味着在不动点处，你有一个表示。你看，对每个 A 和 epsilon，我有一个群元素的赋值，而这个赋值是某种……

**[00:45:42–00:46:57]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

> is a homomorphism, so if I multiply it by a number, well, if I rescale my epsilon and A, the corresponding Gs will multiply, so it means that the K-space, remember I had this K-dimensional space, is a representation of the torus. It's a general story. So if you work on the space, which itself is a quotient of something by a symmetry group, and you have a group action on this quotient, then the fixed points of the group action on the quotient correspond to the representations of the symmetry group into the group you're quotient by. So I have a homomorphism from T to GL(K).

是一个同态，所以如果我把它乘以一个数，嗯，如果我重新缩放我的 epsilon 和 A，相应的 G 们会相乘，所以这意味着 K-空间，记住我有这个 K 维空间，是环面的一个表示。这是一般的故事。所以如果你在一个空间上工作，它本身是某个东西关于一个对称群的商，而你又在这个商上有一个群作用，那么这个群作用在商上的不动点就对应于对称群到你所商掉的群里的表示。所以我有一个从 T 到 GL(K) 的同态。

**[00:46:57–00:48:23]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

> and since it's a abelian group it means that this space will split as a sum of irreps which are one complex dimensional and so that means that K splits first of all as a sum of N subspaces which are eigenspaces for individual U(1) to the N so K So I will say that each of the A acts on Ki by a multiplication by each of the Ai. And then further, so usually I use this, call this the index alpha. And this K alpha further splits, so this is one-dimensional now. So this subspace K alpha ij, it is acted on by the epsilon by, so this is the eigenvalue.

而且因为它是阿贝尔群，这意味着这个空间会分解成一维复不可约表示之和，于是首先 K 分解成 N 个子空间之和，这些子空间是各个 U(1) 的 N 次方的本征空间，所以 K，我会说每个 A 作用在 Ki 上就是乘以相应的 Ai。然后进一步，我通常用，把这个叫作指标 alpha。而这个 K alpha 进一步分解，所以现在这是一维的。那么这个子空间 K alpha ij，它被 epsilon 作用，以，所以这就是本征值。

**[00:48:23–00:49:17]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

> So these are the eigenvalues. And the question is, so the only, what remains is to figure out what are the allowed values of I and J in this decomposition. And so this is a little bit of work, but which I don't have time to go through here. I'll just state the answer. So the answer is that the fixed points are in one-to-one correspondence with the collections of N Young diagrams.

所以这些是本征值。而问题是，唯一剩下的就是弄清楚在这个分解里 I 和 J 的允许取值是什么。这有点工作量，但我没时间在这里细讲。我就陈述答案。答案是，不动点与 N 个杨图的集合一一对应。

**[00:49:18–00:50:41]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

> lambda alpha is a picture like that and so let's introduce let's use coordinates on the diagram so each so little squares now it's a good time to use the chalk so each yellow square gives rise to a vector so it's a vector and this is the vector which So if I spend, if I multiply it by C, this is my subspace K alpha IJ. So this is the alpha here, I is the row number, so I is the row number, so it goes from 1 and continues, and J is a column number. So the way this space K is arranged and the way the operators B1 and B2 act,

lambda alpha 是那样的一幅图，那么让我们引入，让我们用图上的坐标，所以每个小方块，现在是时候用粉笔了，所以每个黄色方块给出一个向量，所以它是一个向量，这就是这个向量……所以如果我张成，如果我把它乘以 C，这就是我的子空间 K alpha IJ。所以这里的这个 alpha，I 是行号，所以 I 是行号，它从 1 开始继续，而 J 是列号。那么这个空间 K 被安排的方式，以及算子 B1 和 B2 作用的方式，

**[00:50:42–00:52:00]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

> simply, actually it's kind of simple, so in terms of the actual matrices, so J actually is zero for these solutions, I takes the vector, so it takes the vector, the basis vector in the n-dimensional space in the basis where A is diagonal and sends it to the the box number 1 1 inside the partition lambda alpha so that's the way the operator i acts so i just sends the basis vector alpha into this box and then b1 takes the box so this is the alpha so takes this box alpha ij

简单地说，其实这挺简单的，用实际的矩阵来说，J 在这些解上其实是零，I 取这个向量，它取 n 维空间里的基向量，在 A 对角化的基下，把它送到分拆 lambda alpha 里的编号 1 1 的方块，这就是算子 i 作用的方式，所以 i 就是把基向量 alpha 送到这个方块里，然后 b1 取这个方块，所以这是 alpha，所以取这个方块 alpha ij

**[00:52:00–00:53:33]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

> and sends it to the box alpha i plus 1 j if this box is present or to zero. So for example, if my partition has this form, then B1, then the operator B1 will have the Jordan block form. So it maps this vector to this vector, this vector to this vector, this vector to this vector, this vector to this vector here and this is to zero. So this is the way B1 acts, and B2 sends the box with coordinates alpha ij to the box with coordinates alpha ij plus 1, if lambda alpha contains it, and to 0 otherwise. So in this example, B2 sends everything to 0. So B2 is simply 0, B1 is non-zero, it's a Jordan block of length

如果这个方块存在，就把它送到方块 alpha i+1 j，否则送到零。举个例子，如果我的分拆是这个形状，那么 B1，那么算子 B1 会有 Jordan 块的形式。它把这个向量映到这个向量，这个向量映到这个向量，这个向量映到这个向量，这个向量映到这里的这个向量，而这个映到零。这就是 B1 作用的方式；而 B2 把坐标为 alpha ij 的方块送到坐标为 alpha i j+1 的方块，如果 lambda alpha 包含它，否则送到 0。所以在这个例子里，B2 把所有东西都送到 0。所以 B2 就是 0，B1 非零，它是一个长度为


## §5 瞬子配分函数：切空间特征标与 plethystic 指数

**[00:53:35–00:55:05]** §5 瞬子配分函数：切空间特征标与 plethystic 指数 · 定理

> 6. Okay, so this is the combinatorics of the space of fixed points, and so that leads to the formula, so the final formula for this part of the story, for the instanton partition function, which is a function of A, epsilon, and lambda, which is the sum over simply all So, n-tuples of partitions. I just remind you that Young diagram is a picture for partition of an integer, which is called the size of the partition, which is a total number, the number of squares. And the partition is by the, so usually we write it as the sum over i, lambda i, so i is the

6。好，那么这就是不动点空间的组合学，这引出公式，这部分故事的最终公式，对于瞬子配分函数，它是 A、epsilon 和 lambda 的函数，这是对所有，就简单地对所有 n 元分拆组求和。我只提醒你们，杨图是一个整数分拆的图像，这个整数叫作分拆的大小，也就是总数，方块数。而分拆是由，我们通常把它写成对 i 求和 lambda i，所以 i 是

**[00:55:05–00:55:37]** §5 瞬子配分函数：切空间特征标与 plethystic 指数 · 定理

> row number, and lambda i is the number of squares in the row. So this is what we partition. We're partitioning the total number of squares into the sum of the numbers which represent the number of squares in the row. Of course, there is a symmetry between the rows and columns, so there is a transposed partition when you count columns, not the rows. And then, according to the

行号，而 lambda i 是该行的方块数。这就是我们所分拆的东西。我们把总方块数分拆成一些数之和，这些数表示各行的方块数。当然，行与列之间有对称性，所以当你数列而不是数行时，就有一个转置分拆。然后，根据

**[00:55:38–00:56:55]** §5 瞬子配分函数：切空间特征标与 plethystic 指数 · 定理

> so okay so with this lambda factor to the power the size of the partition lambda alpha so this is just the factor lambda to the power 2k N rewritten in this way so that's an easy part the difficult part is the product of weights so what we need to write here is the The product of those, so this is some linear function of A alphas, epsilon 1 and epsilon 2, and the total number of these linear functions is the dimension of the moduli space, it's a complex dimension of the moduli space, which is 2k N. So I explained to you what is the fixed point,

好，那么有这个 lambda 因子的分拆 lambda alpha 的大小次方，所以这不过是 lambda 的 2k N 次方重新写成这种方式，这是容易的部分。困难的部分是权之积。我们这里需要写的是这些的乘积，这是 A alphas、epsilon 1 和 epsilon 2 的某个线性函数，而这些线性函数的总数是模空间的维数，是模空间的复维数，也就是 2k N。那么我给你们解释了不动点是什么，

**[00:56:55–00:58:21]** §5 瞬子配分函数：切空间特征标与 plethystic 指数 · 定理

> in terms of the matrices B1, B2, I, and J. But then the further work is to compute the linearization of the story section on the tangent space. So we need to linearize on the tangent space to the moduli space. And this is the space of the kind of variations of my matrices, which solve The linearized version of the equations, right, so delta B1B2 plus B1 delta B2 plus delta IJ, well, this is fortunately zero, plus I delta J, which is not zero, equals to zero, modulo symmetries. So among the variations, there are such that can be obtained by a local gauge transformation, so modular

用矩阵 B1、B2、I、J 来表达。但接下来要做的工作是计算〔?〕截面在切空间上的线性化。所以我们需要在模空间的切空间上做线性化。而这是我的矩阵的那些变分的空间，它们解方程的线性化版本，对吧，所以 delta B1 B2 加 B1 delta B2 加 delta I J，嗯，这个幸好是零，加 I delta J，它不是零，等于零，模去对称性。所以在这些变分里，有一些可以通过局部规范变换得到，所以模掉

**[00:58:21–00:59:32]** §5 瞬子配分函数：切空间特征标与 plethystic 指数 · 定理

> solutions of this equation of the form psi v1, psi v2, minus psi i for any k by k matrix psi. So this is the vector space. This is the tangent space. So it's a kernel. of the linearization of the equations, modulo the image of the linearization of the symmetries. And what we need to do, we need to know how the torus acts on that quotient space. And then, so that will give us the linear functions, the weights, which we'll put in denominator. So this can be done. And the result is most...

这个方程的解，形如 psi v1、psi v2、负 psi i，对任意 k×k 矩阵 psi。所以这就是那个向量空间。这就是切空间。所以它是方程线性化的核，模去对称性线性化的像。而我们需要做的是，需要知道环面如何作用在那个商空间上。然后这就会给出线性函数，也就是权，我们会把它们放在分母里。这是可以做到的。而结果是极……

**[00:59:32–00:59:59]** §5 瞬子配分函数：切空间特征标与 plethystic 指数 · 定理

> So the convenient way of packaging the result uses the language of plethystic exponents. So this is something which you might use anyway. So these linear functions, remember I called them the weights.

那么包装这个结果的方便方式是用 plethystic 指数的语言。这反正是你可能用得上的东西。这些线性函数，记住我叫它们权。

**[01:00:07–01:02:07]** §5 瞬子配分函数：切空间特征标与 plethystic 指数 · 定理

> So here I need to compute the product of some linear functions. But I first compute the sum of exponentials of those linear functions. And so this will be called wi of n epsilon. So it's some character. So this is called the character. And well, it turns out it has a pretty complex expression where K, where N is just the sum of exponentials of A's, and K is the character, so K, it's a character form of what I just described in terms of the way the operators B act. So K is the sum, so Q1 is e to the epsilon 1, Q2 is epsilon 2, and the rule is that

那么这里我需要计算一些线性函数的乘积。但我先计算这些线性函数的指数之和。这将被叫作 wi of n epsilon。所以它是某个特征标。所以这叫作特征标。嗯，结果它有一个相当复杂的表达式，其中 K，其中 N 只是 A 的指数之和，而 K 是特征标，所以 K，它是我刚才用算子 B 作用方式所描述的东西的特征标形式。所以 K 是这个和，Q1 是 e 的 epsilon 1 次方，Q2 是 epsilon 2，规则是

**[01:02:07–01:02:36]** §5 瞬子配分函数：切空间特征标与 plethystic 指数 · 定理

> So I gave you the formula for N and K, and star means A goes to negative A, epsilon goes to negative epsilon. So K star is the same expression with all these guys' negatives. So the remarkable thing is that when you open the brackets, there are lots of cancellations. So the way it's written, this is an expression which has pluses and minuses.

那么我给了你们 N 和 K 的公式，star 表示 A 变成负 A，epsilon 变成负 epsilon。所以 K star 是把所有这些家伙都取负的同一表达式。惊人的是，当你把括号展开时，会有大量抵消。按照现在的写法，这是一个带正号和负号的表达式。

**[01:02:37–01:03:20]** §5 瞬子配分函数：切空间特征标与 plethystic 指数 · 定理

> But when you open brackets and do the cancellations, you'll get only pluses. And that's a reflection of the smoothness of this moduli space. And so now, if you have an expression for the sum of exponentials, how to get it to the product of those things? Well, this is what the plethystic exponent does for you. So let me just use it as a definition. Now, if you play this game,

但当你展开括号并做消去时，你只会得到正号。而这是这个模空间光滑性的反映。那么现在，如果你有一个指数之和的表达式，怎么把它变成这些因子的乘积？嗯，这就是 plethystic 指数为你做的事。所以我就把它当作定义来用。现在，如果你玩这个游戏，


## §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT

**[01:03:21–01:04:02]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

> You'll notice that even this expression, which I said was compact, can be further compactified if you use the following object. So this is the so-called virtual character. So to compute it, you need to multiply k by exponential of epsilon 1, 1 minus exponential epsilon 1, y minus exponential epsilon 2. So what does this thing does?

你会注意到，即使是我说很紧凑的这个表达式，如果你使用下面的对象，也可以进一步紧化。所以这就是所谓的虚特征标。所以要计算它，你需要把 k 乘以 epsilon 1 的指数式，1 减去 epsilon 1 的指数式，y 减去 epsilon 2 的指数式。那么这个东西是做什么的？

**[01:04:02–01:05:10]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

> So for every, so remember K is the, it's the sum over all boxes of the type alpha ij, and there is something which is, so this thing exponential is called the content of the box. So C of the box is just A alpha plus epsilon 1 i minus 1 plus epsilon 2 j minus 1. So it just counts, so it's just some, if you like, I have the total number K of little squares, which I have organized into N-Yang diagrams. But now if I apply this content function, so content, then they become spread as points on the complex plane. So I have a point, let's say A1, and maybe A1 plus epsilon 1.

所以对于每个，所以记住 K 是，它是所有类型为 alpha ij 的方块的求和，还有某个东西是，所以这个指数式被称为方块的内容。所以方块的 C 就是 A alpha 加上 epsilon 1 i 减 1 加上 epsilon 2 j 减 1。所以它只是计数，所以它只是某种，如果你愿意，我有总共 K 个小方块，我把它们组织成 N 个杨图。但现在如果我把这个内容函数用上去，所以 content，那么它们就变成散布在复平面上的点。所以我有一个点，比如说 A1，也许还有 A1 加 epsilon 1。

**[01:05:10–01:06:37]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

> A1 plus epsilon 2, and maybe here A2, and maybe here AN. So this is an example of the configuration of points I will get by taking the totality of my squares in my Young diagrams and just mapping them on the complex plane by evaluating the contents. So now if I apply this functor, I'll get many cancellations and the result is that this is going to give me a difference of two things. So what are these things? So these are the things which the yellow guys are the guys which can be added to my two Young diagrams. So here I try to draw Young diagrams at some angle.

A1 加 epsilon 2，也许这里还有 A2，也许这里还有 AN。所以这就是我会得到的点配置的一个例子：取我的杨图中所有方块，通过计算内容把它们映射到复平面上。所以现在如果我把这个函子作用上去，我会得到很多消去，结果是这将会给我两个东西之差。那么这些东西是什么呢？所以这些东西就是，黄色那些家伙是可以被加到我的两个杨图上的家伙。这里我试着把杨图斜着画。

**[01:06:39–01:07:11]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

> And so for a given Young diagram, there is a certain number of boxes I can add at the corners to make it grow so that the new object will again be a Young diagram. How many such boxes your diagram has depends on its shape. So some diagrams have many boxes which can be added, like this one with many wiggles, or others have very few, like this one, a single row.

所以对于一个给定的杨图，有一定数量的方块我可以在角上加，使它生长，使得新对象仍然是一个杨图。你的图有多少个这样的方块取决于它的形状。所以有些图有很多可以添加的方块，就像这个有很多弯曲的图，而另一些则很少，像这一个，只有一行。

**[01:07:12–01:07:59]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

> There's only two boxes which can be added, single column, a single row as well. And then there's a dual object, the boxes which can be removed, the corner boxes which can be removed from the diagram. I will draw them as pink. So this combination is a kind of a more economical way of enclosing the shape of the configuration of Young diagrams.

只有两个方块可以添加，单列，单行也是如此。然后有一个对偶对象，可以被移除的方块，即可以从图中移除的角方块。我会把它们画成粉色。所以这个组合是一种更经济地包住杨图配置形状的方式。

**[01:08:00–01:08:33]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

> by keeping only the things which can be added or can be removed. And so there is an exactly difference of, for each Young diagram, the number of boxes which you can add is one greater than the number of boxes you can remove. So there are exactly N terms, like net, the net difference is N, and that's this N here. So it turns out that the most economical way of writing this partition function

只保留那些可以添加或可以移除的东西。所以有一个确切的差，对于每个杨图，你可以添加的方块数比你可以移除的方块数大 1。所以恰好有 N 项，像净，净差是 N，这就是这里的这个 N。所以结果是，写这个配分函数最经济的方式

**[01:08:33–01:09:44]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

> is by saying that you just evaluate the plethystic exponential of S S^*. So S depends on the configuration. So N is, in a sense, S corresponding to the empty set. So when nothing is here, S is just N. And so here I have some numerator. Well, you need to multiply this by its conjugate. Conjugate means, again, that you change the sign of these contents. And then you divide by denominator, and you're supposed to expand in the power series. So this is, in general, it's an infinite series. And so I didn't give you the rule for

就是说你只需计算 S S^* 的 plethystic 指数。所以 S 取决于配置。所以 N 在某种意义上就是空集对应的 S。所以当这里什么都没有时，S 就是 N。所以这里我有一个分子。嗯，你需要把它乘以它的共轭。共轭的意思，同样是，你改变这些内容的符号。然后你除以分母，并且你应该按幂级数展开。所以这通常是一个无穷级数。所以我没有给你们讲把

**[01:09:44–01:10:27]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

> Converting infinite sums of exponentials into products. But here, actually, the series will be finite because this term will cancel the infinite part. So this is exactly what I wrote there. But here is where my story, again, I'm kind of using the fact that I don't have much time to explain. This is actually a very interesting aspect of the story that the full partition function

把指数的无穷和转换成乘积的规则。但这里，实际上，这个级数会是有限的，因为这一项会消去无穷的部分。所以这正是我在那里写的。但这里就是我的故事，又一次，我有点在利用我没有太多时间解释这个事实。这实际上是故事中一个非常有趣的方面，即完整的配分函数

**[01:10:28–01:10:58]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

> So if you carefully set up the computation of gauge theory path integral for over fields living on R4, and you are careful about boundary conditions of infinity, there is a perturbative contribution which I mentioned yesterday. So coming from the actual doing the Feynman diagram computation, one loop Feynman diagram computation, which is present even for zero instanton sector.

所以如果你仔细地建立规范理论路径积分的计算，针对生活在 R4 上的场，并且你小心处理无穷远处的边界条件，那么存在一个我昨天提到的微扰贡献。它来自真正去做 Feynman 图计算，单圈 Feynman 图计算，即使对于零瞬子扇区这也是存在的。

**[01:10:59–01:11:50]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

> and that contribution will exactly cancel this term so the full partition function is equal to the product of Z perturbative times Z instanton and it has a simpler form than the instanton partition function so it is just where this now involves lambda to the power which contains the so k is the sum

而那个贡献会恰好消去这一项，所以完整的配分函数等于 Z perturbative 乘以 Z instanton 的乘积，并且它比瞬子配分函数有更简单的形式，所以它就是，其中现在涉及 lambda 的幂，它包含这个〔?〕所以 k 是求和

**[01:11:55–01:12:25]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

> So it is a classical prefactor, which let's just view it as added by hand. In fact, it's not added by hand, it's derived. So what do I mean by the plethystic exponential applied to a general expression of build out of exponents of As and Epsilons? Well, this is given by Zeta.

所以这是一个经典的前因子，我们就把它看作手工加上的。事实上，它不是手工加上的，它是推导出来的。那么，把 plethystic 指数作用到由 A 和 epsilon 的指数构造出的一般表达式上，我是什么意思呢？嗯，这由 Zeta 给出。

**[01:12:26–01:13:44]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

> regularized, it's actually some kind of determinant, infinite dimension determinant, and it's easiest to define using zeta regularization, so E of this expression, exponential, together with this prefactor, let me just define this whole thing, so it's lambda to the power minus s, gamma function of s, integral from 0 to infinity, dt over t, t to the s, e to the minus minus t epsilon 1, e to the minus minus t epsilon 2, so you see what I did here, I replaced the denominator by, so I replaced e to the minus

正则化，它实际上是某种行列式，无穷维行列式，最简单的是用 zeta 正则化来定义它，所以这个表达式的 E，指数，连同这个前因子，让我把整个东西定义一下，所以它是 lambda 的负 s 次幂，s 的 gamma 函数，从 0 到无穷的积分，dt 除以 t，t 的 s 次幂，e 的负负 t epsilon 1 次幂，e 的负负 t epsilon 2 次幂，所以你看到我在这里做了什么，我把分母替换成，所以我把 e 的负

**[01:13:45–01:14:33]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

> epsilon 1 in one of these terms in denominator by e to minus t epsilon 1 so I'm just rescaling I'm just rescaling all my parameters so s when a goes to t a epsilon goes to t epsilon times another s when a goes to negative t a and epsilon goes to negative t epsilon so you write this as a bunch of exponentials some difference of exponentials for each exponential you need to find the contour so it could be from zero to infinity it could be from zero to negative infinity so depending on on the sign and then you just have this denominator so this the game is the usual game when

分母中这些项里的 epsilon 1 替换为 e 的负 t epsilon 1 次幂，所以我只是在重新标度，我只是在重新标度我所有的参数，所以 s，当 a 变到 t a 时 epsilon 变到 t epsilon，乘以另一个 s，当 a 变到负 t a 且 epsilon 变到负 t epsilon 时，于是你把它写成一堆指数，一些指数之差，对每个指数你需要找围道，所以它可以从零到无穷，也可以从零到负无穷，所以取决于符号，然后你就有了这个分母，所以这个游戏就是通常的游戏，当

**[01:14:33–01:15:06]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

> for S, which has the real part large enough, this integral will be convergent, it will define an analytic function of S, maybe with meromorphic function, and so then you analytically continue to 0 and compute its derivative at 0, so the gamma function has a pole, 1 over gamma function has a 0, but there might be a pole coming from this integral, and so the whole thing, so this

对于 S，其实部足够大时，这个积分会收敛，它会定义 S 的一个解析函数，也许是亚纯函数，然后你解析延拓到 0 并计算它在 0 处的导数，所以 gamma 函数有一个极点，1 除以 gamma 函数有一个零点，但可能有一个来自这个积分的极点，所以整个东西，所以这

**[01:15:06–01:16:11]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

> becomes a ratio product or ratio of the so-called double gamma functions or Barnes gamma functions so the ordinary gamma function so ordinary gamma solves the functional equation and can be sometimes computed as an integral right when x is

变成所谓双 gamma 函数或 Barnes gamma 函数的比、乘积或比，所以普通 gamma 函数，所以普通 gamma 解函数方程，并且有时可以计算为积分，对吧，当 x 是

**[01:16:15–01:17:27]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

> So if real part of X is positive, then there is a convergent integral which defines it, but this formula defines it everywhere. It can also be viewed as a regularized product over all non-negative integers. And so typically, gamma functions show up in localization formulas in two-dimensional theories where you're The weights, the tangent spaces to the fixed points of the spaces you integrate over correspond to holomorphic functions in one complex dimension, so holomorphic functions on the disk. Now, here we are in, so this is typical in two dimensions. Here we are in four dimensions, so here typically we have to take

所以如果 X 的实部是正的，那么就有一个收敛的积分定义它，但这个公式在所有地方都定义它。它也可以被看作对所有非负整数的正则化乘积。所以通常，gamma 函数出现在二维理论的局域化公式中，在那里你〔?〕权重，你所积分空间的不动点处的切空间对应于一个复维数上的全纯函数，也就是圆盘上的全纯函数。现在，我们处于，所以这在二维中是典型的。这里我们处于四维，所以这里我们通常必须取

**[01:17:28–01:18:56]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

> products over all homomorphic functions on complex plane. And so product over ij greater than equal to 1 of expressions of that form, this is what the double gamma function does. And so it solves the, so if you think of this as a first order difference equation, then the Barnes function solves the second order difference equation with two steps. So this is what the partition functions of gauge theories, of supersymmetric gauge theories in four dimensions will give rise to, typically. Remarkably, these functions were used by Dorn, Otto, Zamolodchikov, and Zamolodchikov in expressing the three-point function of Liouville.

复平面上所有全纯函数的乘积。所以对所有 ij 大于等于 1 的那种形式的表达式取乘积，这就是双 gamma 函数所做的。所以它解，所以如果你把这看作一阶差分方程，那么 Barnes 函数解带有两步的二阶差分方程。所以这就是规范理论的配分函数，四维超对称规范理论的配分函数，通常会产生的东西。引人注目的是，Dorn、Otto、Zamolodchikov 和 Zamolodchikov 使用这些函数来表达 Liouville 的三点函数。

**[01:18:59–01:19:30]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

> theory in two dimensions. And so for the reason which is still mysterious for two-dimensional conformal field theories, these Barnes' gamma functions show up in more or less in every computation in non-rational conformal field theory in two dimensions, even though the natural home is four-dimensional holomorphic theories.

二维理论中的。所以出于对二维共形场论来说仍然神秘的原因，这些 Barnes gamma 函数几乎出现在二维非有理共形场论的每一个计算中，尽管它们的自然家园是四维全纯理论。

**[01:19:31–01:20:41]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

> and so this is the beginning of the BPS CFT correspondence so it's an observation which is now 22 years old that certain computations in supersymmetric theories in four dimensions and sometimes lifted to five and six dimensions so computations involving the so-called BPS sector so operators which are annihilated by some supercharge turned out to be equal to correlation functions of conformal blocks of two-dimensional conformal field theories or maybe the Q-deformations. And so this is the one illustration of this principle. Okay, so in the remaining time, now that I have this compact way of writing formulas, I want to tell you quickly how we can generalize it. So this was done for the...

所以这就是 BPS/CFT 对应的开端，所以这是一个现在已有 22 年的观察：四维超对称理论中的某些计算，有时提升到五维和六维，所以涉及所谓 BPS 扇区的计算，也就是被某个超荷湮灭的算子，结果等于二维共形场论的共形块关联函数，或者也许是 Q 形变。所以这是这个原理的一个例证。好，那么在剩下的时间里，既然我有这种紧凑的写法来写公式，我想快速告诉你们我们如何推广它。所以这是为……所做的


## §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线

**[01:20:41–01:22:10]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

> pure Yang-Mills theory, so pure U(N) N=2 theory, but I promised you to have a class of theories in which, so the whole playground where many things can be computed and derived, actually maybe not, sorry, I actually need to define for you an observable, so something which we can, so this was an expression for the partition function, but My goal was to compute some correlation functions, not just the partition function. And so what are the observables that we can explore? S depends on lambda, right? Yeah, yeah. So let me just repeat that S star of lambda is S lambda when A is replaced to minus A epsilon replaced by minus epsilon. So observables. So we want to study the observables.

纯 Yang–Mills 理论，所以纯 U(N) N=2 理论，但我承诺过要给你们一类理论，在其中，所以整个可以计算和推导很多东西的游乐场，其实也许不是，抱歉，我实际上需要为你们定义一个可观测量，某种我们可以，所以这是一个配分函数的表达式，但我的目标是计算一些关联函数，而不只是配分函数。那么我们可以探索的可观测量是什么？S 依赖于 lambda，对吧？对，对。所以让我再重复一遍，S^* lambda 就是当 A 被替换为负 A、epsilon 被替换为负 epsilon 时的 S lambda。所以可观测量。所以我们想研究可观测量。

**[01:22:10–01:23:34]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

> When we discussed the Q operator, we discussed that there were local observables associated with invariant polynomials into which we substitute the scalar sigma. Now, well, I snuck up on you this rotational symmetry. So what I did to my gauge theory was actually deform it in such a way that the Q differential became the So this was before epsilon was introduced. So now when epsilon is non-zero, what it means is that my Q supercharge is now deformed. And so the way it acts, it slightly changes things. So introduce the vector field in spacetime now, which corresponds to the rotation with parameters epsilon 1 and epsilon 2. So this epsilon 1 times Z1.

当我们讨论 Q 算子时，我们讨论过，存在与不变多项式相关的局域可观测量，我们把标量 sigma 代入其中。现在，嗯，我悄悄给你们引出了这个旋转对称性。所以我实际对我的规范理论所做的，是以这样的方式形变它，使得 Q 微分变成，所以这是在 epsilon 被引入之前。所以现在当 epsilon 非零时，这意味着我的 Q 超荷现在被形变了。所以它作用的方式稍微改变了一些东西。所以现在引入时空中的向量场，它对应于参数为 epsilon 1 和 epsilon 2 的旋转。所以这个 epsilon 1 乘以 Z1。

**[01:23:50–01:24:14]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

> So I want to deform my theory in such a way that the supercharge, which it is invariant under, takes into account the equivariance with respect to the rotations. And so that's what the changes, it changes the way my fields are acted upon.

所以我想形变我的理论，使得它所不变的那个超荷，把关于旋转的等变性考虑进去。所以这就是变化，它改变了我的场被作用的方式。

**[01:24:26–01:25:03]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

> So if you look closely, you will see that now this Q epsilon operator is the equivariant differential, de Rham differential with respect to both gauge transformations and space-time rotations. So now the novelty is now that the gauge invariant functions of sigma are no longer Q invariant unless they are inserted at the fixed point of rotation.

所以如果你仔细看，你会看到现在这个 Q epsilon 算子是等变微分，关于规范变换和时空旋转两者的 de Rham 微分。所以现在的新颖之处是，sigma 的规范不变函数不再是 Q 不变的，除非它们被插入在旋转的不动点处。

**[01:25:10–01:25:41]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

> So it is 0 only at x equals to 0. So once I introduced my parameter epsilon, I gained the computational power, so I managed to compute the integral without doing integration by reducing it to summation, but now the class of observables I can study is slightly reduced. It is actually not reduced because remember we said that in the first lecture we observed that

所以它只有在 x 等于 0 时才为 0。所以一旦我引入我的参数 epsilon，我获得了计算能力，所以我成功地把积分化为求和而不用做积分，但现在我可以研究的可观测量的类别稍微缩小了。它实际上没有缩小，因为记得我们说过在第一讲中我们观察到

**[01:25:41–01:26:09]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

> Yes, you can insert this local observable at every point, but it doesn't matter at which point you insert because the change in the position doesn't change the expectation value. So you might as well insert them all at the origin, at the fixed point of rotation. So this is allowed. So we should be able to compute the expectation values of observables associated with invariant functions inserted at the origin.

是的，你可以在每一点插入这个局域可观测量，但你在哪一点插入并不重要，因为位置的变化不改变期望值。所以你不如把它们全都插在原点，插在旋转的不动点处。所以这是允许的。所以我们应当能够计算与插入在原点的这些不变函数相关的可观测量的期望值。

**[01:26:09–01:26:46]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

> The question is, is there an effective way to do that? So it turns out that the nice observable to work with is a kind of a generating function of all invariant polynomials. So I will call it y of x. So this x has now a different meaning. So this x will be complex number. And so this is, I will put it in quote marks, it's a determinant of x minus sigma.

问题是，有没有一种有效的方法来做这件事？所以结果是，好用的可观测量是所有不变多项式的一种生成函数。所以我把它叫做 y of x。所以这个 x 现在有不同的含义。所以这个 x 将是复数。所以这是，我会把它放在引号里，它是 x 减 sigma 的行列式。

**[01:26:46–01:27:26]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

> is a field in adjoint representation, so it's just the n-by-n matrix. So what do you do with n-by-n matrix? You compute its characteristic polynomial, and x is the argument of that polynomial. I will put it in quote marks, so I will define it actually as the generated function of the single trace operators.

是伴随表示中的一个场，所以它就是一个 n×n 矩阵。那么你对 n×n 矩阵做什么？你计算它的特征多项式，而 x 是那个多项式的变量。我会把它放在引号里，所以实际上我会把它定义为单迹算子的生成函数。

**[01:27:26–01:28:21]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

> For the ordinary matrix, so if sigma were an ordinary n-by-n matrix, then you could, you, it's an easy exercise to resum the series, you will actually get the polynomial, so the determinant which I just erased. But as a local operator, In gauge theory, so trace of sigma to the L is now, it's an operator, so there's some randomness there. And so the products of those traces do not obey the same relations the ordinary products of ordinary matrices obey. And so the expectation value of Y of X need not be a polynomial of X.

对于普通矩阵，所以如果 sigma 是一个普通的 n×n 矩阵，那么你可以，你，重新求和这个级数是一个简单的练习，你实际上会得到多项式，也就是我刚擦掉的那个行列式。但作为一个局域算子，在规范理论中，所以 sigma 的 L 次幂的迹现在，它是一个算子，所以那里有一些随机性。所以这些迹的乘积不满足普通矩阵的普通乘积所满足的同样关系。所以 Y of X 的期望值不必是 X 的多项式。

**[01:28:21–01:29:11]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

> and what it is, so I will just quote the answer, so expectation value of Y of X, a normalized expectation value, so it's a sum over the same lambdas as the partition function, so the same weight, let me call this whole thing Z lambda of A epsilon lambda, so it's Z lambda A epsilon lambda, and here it's a product over white guys,

它是什么，所以我直接给出答案，所以 Y of X 的期望值，一个归一化的期望值，所以它是对与配分函数相同的 lambdas 求和，同样的权重，让我把整个东西叫做 Z lambda of A epsilon lambda，所以它是 Z lambda A epsilon lambda，而这里是白色家伙的乘积，

**[01:29:19–01:30:46]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

> in S plus of lambda and the product over the pink guys in denominator x minus epsilon 1 minus epsilon 2 minus the content of the pink guy so it's a rational function of degree n but it's a rational function so it has poles at the locations of at the contents of the removable corners of the diagram. So the higher instanton charge, the more poles this expression will develop. So it is kind of an amazing fact that you can cancel those poles by finding a clever combination of those observables. So for the pure, so again for pure N=2 U(N) super Yang–Mills, the expectation value

在 S plus of lambda 中，分母中是粉色家伙的乘积，x 减 epsilon 1 减 epsilon 2 减那个粉色家伙的内容，所以它是一个 n 次的有理函数，但它是有理函数，所以它在图中可移除角的内容的位置处有极点。所以瞬子荷越高，这个表达式将发展出越多的极点。所以这是一个有点惊人的事实：你可以通过找到这些可观测量的巧妙组合来消去那些极点。所以对于纯的，所以再次对于纯 N=2 U(N) 超 Yang–Mills，期望值

**[01:30:46–01:31:34]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

> of the following observable has no poles in X. Therefore, it is a degree N polynomial. And so this is the beginning of the story which explains and drives the so-called Seiberg–Witten geometry. So this is quantum Seiberg–Witten geometry. So it's double quantum.

下述可观测量的期望值在 X 中没有极点。因此，它是一个 N 次多项式。所以这就是解释并驱动所谓 Seiberg–Witten 几何的故事的开端。所以这是量子 Seiberg–Witten 几何。所以它是双重量子。

**[01:31:40–01:32:19]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

> So what one can do, one can take carefully the limit epsilon to zero, which I promised we should be doing, and in that limit, one argues that this sum is dominated by one very large instanton charge, very large Young diagram, and then this expectation value becomes just an algebraic relation, and so this is the curve, this is the Seiberg–Witten curve.

所以人们能做的，是小心地取 epsilon 趋于零的极限，我承诺过我们应该做这个，在那个极限下，人们论证这个求和被一个非常大的瞬子荷、非常大的杨图所支配，然后这个期望值就变成一个代数关系，所以这就是曲线，这就是 Seiberg–Witten 曲线。

**[01:32:21–01:32:41]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

> which encodes the low energy effects of theory for the pure Yang-Mills. Okay, so I think I gave out too much for today, so let's take a break for tomorrow. Questions?

它编码了纯 Yang–Mills 理论低能效应。好，我觉得今天我给得太多了，所以我们休息一下，明天继续。有问题吗？


## §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状

**[01:32:47–01:33:18]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

> Okay, so when you define this, the full partition function, you mentioned that there's a perturbative part. Yes. But I would imagine that the partition function for A equals to 2 super Yang–Mills is just the sum of the instanton sectors. So where does this perturbative part come from? So it's the overall factor, if you like. So it's already, you see it for the trivial instanton sector.

好，所以当你定义这个，完整配分函数时，你提到有一个微扰部分。是的。但我会想象 A 等于 2 的超 Yang–Mills 的配分函数只是瞬子扇区之和。那么这个微扰部分从哪里来？所以它是整体因子，如果你愿意。所以它已经，你在平凡瞬子扇区中就看到它。

**[01:33:18–01:33:53]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

> If lambda is empty, k equals to 0. So this is the integral over the fluctuations around the trivial gauge field, a equals to 0. So that's a ratio of determinants. It's a non-trivial ratio. And it depends on the value of the scalar in the vector multiplet, and it depends on the parameters epsilon. So this one way to see it in the language which I was trying to describe is the following.

如果 lambda 为空，k 等于 0。所以这是对平凡规范场 a 等于 0 周围涨落的积分。所以这是一个行列式之比。它是一个非平凡之比。它依赖于矢量多重态中标量的值，也依赖于参数 epsilon。所以用我试图描述的语言来看它的一种方式如下。

**[01:33:54–01:34:33]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

> So the trivial, so consider the space of all gauge fields, so for let's say P is trivial, so trivial instanton sector, so this is just the space of G-valued one forms on R4. Now think of them as kind of analytic one forms defined locally near the origin, so near X equals to 0.

所以平凡的，所以考虑所有规范场的空间，所以假设 P 是平凡的，所以是平凡瞬子扇区，那么这就是 R4 上 G 值一形式的全部空间。现在把它们看作在原点附近局部定义的解析一形式，所以在 X 等于 0 附近。

**[01:34:35–01:35:09]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

> So you can expand them in power series. So you have A mu, so A, yeah, A mu of X, but now let's just keep expanding. So I, I bar, J, J bar. Z1, I1, Z1 bar, I bar, Y1. So you have that, so you have fields which are labeled by many, many indices, right? So mu runs from 1 to 4, but I, I bar, J.

所以你可以把它们展开成幂级数。所以你有 A mu，所以 A，对，A mu of X，但现在我们就继续展开。所以 I、I bar、J、J bar。Z1、I1、Z1 bar、I bar、Y1。所以你有这个，所以你有被许许多多指标标记的场，对吧？所以 mu 从 1 到 4，但 I、I bar、J。

**[01:35:09–01:35:35]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

> j-bar, go from 1 to infinity, so you have a, so it's like a 4-dimensional lattice times 4. So this is the space of fields. We still have the supersymmetry which tells us that we want to solve the equations F^+ = 0, so you can expand those equations also in power series.

j-bar，从 1 到无穷，所以你有，所以它像一个四维格点乘以 4。所以这就是场的空间。我们仍然有超对称，它告诉我们想要解方程 F^+ = 0，所以你也可以把这些方程展开成幂级数。

**[01:35:35–01:36:50]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

> and subtract the equations so subtract the number of components from the components subtract the equations also subtract gauge transformations and so what you will find that there is a difference so not everything is cancelled what is not cancelled are holomorphic gauge transformations so what remains holomorphic gauge transformations And so we need to, in this localization formula, we need to account for them, they will, they have weights. So a holomorphic gauge transformation generated by a function, which is a matrix-valued function with components alpha and beta, which depend on, depends on Z1 and Z2 holomorphically, so that would come with the weight A alpha minus A beta plus epsilon 1, let's say it's Z1. And so you need to take a product over all these guys.

并且减去方程，所以从分量中减去分量数，再减去方程，还要减去规范变换，于是你会发现有一个差，所以不是所有东西都被抵消了，没有被抵消的是全纯规范变换，所以剩下的是全纯规范变换。所以我们需要，在这个局域化公式中，我们需要考虑它们，它们会，它们有权。所以一个由函数生成的全纯规范变换，它是一个矩阵值函数，分量为 alpha 和 beta，它们依赖于，全纯地依赖于 Z1 和 Z2，那么它会带有权 A alpha 减 A beta 加 epsilon 1，比如说它是 Z1。所以你需要对这些家伙取乘积。

**[01:36:54–01:37:28]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

> And this is exactly the perturbative partition function. So if you look at that, so you can define this using the Barnes function. This is why gamma 2 shows up because it's this double product. And it will behave as exponential of 1 over epsilon 1 epsilon 2, the sum A alpha minus A beta squared, log A alpha minus A beta lambda minus 3 halves.

而这正好是微扰配分函数。所以如果你看它，所以你可以用 Barnes 函数来定义这个。这就是为什么 gamma 2 出现，因为它是这个双乘积。并且它将表现为指数：1 除以 epsilon 1 epsilon 2，乘以求和 A alpha 减 A beta 的平方、log A alpha 减 A beta lambda 减二分之三。

**[01:37:28–01:38:08]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

> So here it's lambda UV, so it's a cut-off, there is a cut-off, which you need to, it's a divergent series, I mean divergent product, but then together with the bare coupling, which enters in this way, in this fashion, so tau naught with lambda UV will combine into the finite scale lambda, which I alluded to. So this is something which people have computed in the 80s, this is called the perturbative prepotential.

所以这里它是 lambda UV，所以它是一个截断，有一个截断，你需要，它是一个发散级数，我是说发散乘积，但然后连同裸耦合一起，它以这种方式，以这种样式进入，所以 tau naught 与 lambda UV 将组合成有限的尺度 lambda，就是我提到过的那个。所以这是人们在 80 年代计算过的东西，这叫做微扰预势。

**[01:38:09–01:38:38]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

> and so this log reflects the asymptotic freedom and if the physics the physical meaning of this log is that if you take U(N) gauge theory and expand it around an abelian background where the scalar in the vector multiplet breaks the gauge symmetry down to a maximal torus then you have a bunch of charged massive fields like W bosons so you have W bosons with indices alpha and beta

所以这个 log 反映了渐近自由，如果物理，这个 log 的物理意义是，如果你取 U(N) 规范理论并围绕一个阿贝尔背景展开，其中矢量多重态中的标量把规范对称性破缺到极大环面，那么你有一堆带电的有质量场，比如 W 玻色子，所以你有指标为 alpha 和 beta 的 W 玻色子

**[01:38:38–01:39:06]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

> And since they are charged under the U(1) alpha and U(1) beta, the loops in which they can run, they will renormalize the gauge coupling. But they will do that until the energy level at which you measure things goes below the mass of W boson. So this is where the running stops. And so what you see here is the stopping point of the RG flow.

而由于它们在 U(1) alpha 和 U(1) beta 下是带电的，它们可以在其中跑的那些圈，它们会重整化规范耦合。但它们会一直这样做，直到你测量事物的能级降到 W 玻色子的质量之下。所以这就是跑动停止的地方。所以你在这里看到的是 RG 流的停止点。

**[01:39:06–01:39:26]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

> in the sector for the U(1) alpha and U(1) beta. Sorry, it's a complicated story. I mean, I just, I realize that I'm not giving you all the details. I'm just giving you glimpses of the story. Yes. Okay. Due to the time limit, one more question.

在 U(1) alpha 和 U(1) beta 的扇区中。抱歉，这是一个复杂的故事。我是说，我只是，我意识到我没有给你们所有细节。我只是给你们故事的一些片段。是的。好。由于时间限制，再问一个问题。

**[01:39:27–01:39:55]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

> Yeah. At the end, you mentioned that there is some large, large Young diagram behind the story. So, does it relate it to the some limit shape theory of Young diagrams, for example, Vershik-Kerov or something like that? Yeah. So, this is a generalization. So, if, so, Vershik-Kerov limit shape is the case of N=1 of that theory, of that story.

对。最后，你提到这个故事背后有一个很大、很大的杨图。那么，它是否把它联系到杨图的某种极限形状理论，比如 Vershik–Kerov 之类的？对。所以，这是一个推广。所以，如果，所以，Vershik–Kerov 极限形状是那个理论、那个故事的 N=1 情形。

**[01:39:56–01:40:26]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

> and so it's a particular case when epsilon 1 is equal to negative epsilon 2 and N=1 then this is this 1970s story of Vershik–Kerov and Logan–Shepp so that then it's precisely the limit shape and this is this and so this Seiberg-Witten curve in this case is the algebraic curve behind the arc sine law of Vershik–Kerov so it's a kind of quick way of deriving the result

所以它是一个特殊情形，当 epsilon 1 等于负 epsilon 2 且 N=1 时，那么这就是 20 世纪 70 年代 Vershik–Kerov 和 Logan–Shepp 的故事，所以那时它正好是极限形状，就是这个，所以这个情形下的 Seiberg–Witten 曲线就是 Vershik–Kerov 的反正弦律背后的代数曲线，所以这是一种快速推导结果的方式。

**[01:40:28–01:40:37]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

> Okay, further questions can be posted during the coffee break. Let's thank Nikita again.

好，进一步的问题可以在咖啡休息期间提出。让我们再次感谢 Nikita。
