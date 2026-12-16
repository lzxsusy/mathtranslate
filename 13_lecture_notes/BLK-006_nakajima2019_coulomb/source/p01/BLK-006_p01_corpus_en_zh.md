# Hiraku Nakajima, ICTP 2019, Coulomb Branches of 3d N=4 Gauge Theories · 第 1 讲（1/3）— 英中对照

英文＝转写纠错稿，中文＝对照本课程 BLK-006 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。
本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。


## §1 开场、输入数据与物理动机

**[00:00:09–00:00:43]** §1 开场、输入数据与物理动机 · 引子

> Okay, so I'd like to thank other organizers for invitation and give me a chance to talk here. So I will talk on Coulomb branch of supersymmetric gauge theory, which I'm working on with Braverman and Finkelberg for several years. So we write, we wrote several papers on the subject, sometimes with other colleagues.

好，那么我要感谢其他组织者的邀请，并给我一个在这里作报告的机会。那么我会讲超对称规范理论的库仑分支，这是我和 Braverman 以及 Finkelberg 合作做了好几年的工作。那么我们写，我们写了好几篇关于这个主题的文章，有时也和其他同事一起。

**[00:00:46–00:01:17]** §1 开场、输入数据与物理动机 · 引子

> So in these works, we try to give a mathematical rigorous definitions on what physicists call Coulomb branch of the gauge theory. So the first talk is about the motivation and some basic idea of the definition of our, basic idea behind our definition, mathematical definition of the Coulomb branch. So the input data is the following. So G is a complex reductive group.

那么在这些工作中，我们试图对物理学家所称的规范理论的库仑分支给出数学上严格的定义。那么第一次报告是关于动机，以及我们定义的一些基本想法——我们定义背后的基本想法，库仑分支的数学定义。那么输入数据如下。那么 G 是一个复约化群。

**[00:01:23–00:01:59]** §1 开场、输入数据与物理动机 · 引子

> it's a general linear group and sometimes we also consider a maximal compact subgroup so for GLN it's a unitary group and I take M so this is a symplectic representation of G so when you consider a maximal compact subgroup this is a cotangent group.

它是广义线性群，有时我们也考虑极大紧子群，所以对 GLN 来说它是酉群，我取 M，那么这是 G 的一个辛表示，所以当你考虑极大紧子群时，这是一个余切群。

**[00:02:09–00:03:17]** §1 开场、输入数据与物理动机 · 引子

> representation of the maximal compact subgroup. So symplectic representation mean that, so this is a usual representation and also M is a symplectic vector space which is preserved by the group G. So this particular example which, in fact later I will assume this assumption. So if N is a complex representation of G, then you just take direct sum with its dual representation, it has a natural symplectic form and this is a particular example of a symplectic representation. Then, a physicist assigns to the the data a 4d N=2 supersymmetric gauge theory and then by, also by, compactification by S^1, so you get 3d N=4.

——极大紧子群的表示。那么辛表示的意思是，这是一个通常的表示，同时 M 是一个由群 G 保持的辛向量空间。那么这个特殊的例子，实际上我后面会假设这个假设。那么如果 N 是 G 的一个复表示，那么你就取它与它的对偶表示的直和，它有自然的辛形式，这是辛表示的一个特殊例子。然后，物理学家给这些数据指派一个 4d N=2 超对称规范理论，然后通过，也通过 S^1 紧化，那么你就得到 3d N=4。


## §2 Higgs/Coulomb 分支、超 Kähler 商与量子化

**[00:03:25–00:04:29]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

> so this is a quantum field theory and so mathematically it's not clear what it is about there is no rigorous definition but anyway so given G and M you consider connections on the principal G_C bundles and so this is basically a connection, G_C connection, plus spinors with values in M. So since M is a representation of G or G_C, so you can consider the associated vector bundle for the given G_C bundle and take tensor product with spinner bundle and you consider the section.

那么这是一个量子场论，所以数学上不清楚它到底是什么，没有严格的定义，但无论如何，给定 G 和 M，你考虑主 G_C 丛上的联络，那么这基本上是一个联络，G_C 联络，加上取值在 M 中的旋量。那么由于 M 是 G 或 G_C 的表示，你可以考虑给定 G_C 丛的相伴向量丛，并与旋量丛作张量积，然后你考虑截面。

**[00:04:29–00:06:00]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

> of the quantum fields, and you introduce certain Lagrangian, take a path integral, and you consider a quantum field theory. Those are the quantum field theory which physicists consider. Then, from them, they assign the so-called Higgs branch, and also Coulomb branches. So this is a hyper-Kähler manifold, C-star action, SO(3) action, preserving the Riemannian metric, but rotating, in fact, with SU2 action. So in my lecture, we only see the S^1 action in SU(2) action, possibly with singularities. And Higgs branch is easy to do.

——量子场的，你引入某个拉格朗日量，做路径积分，然后你考虑一个量子场论。那些就是物理学家所考虑的量子场论。然后，从它们，他们指派所谓的希格斯分支，以及库仑分支。那么这是一个超 Kähler 流形，C-star 作用、SO(3) 作用，保持黎曼度量，但实际上，是通过 SU2 作用旋转。那么在我的报告里，我们只看到 SU(2) 作用中的 S^1 作用，可能有奇点。而希格斯分支很容易处理。

**[00:06:00–00:06:44]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

> define, so Higgs branch is, this is hyper Kähler quotient of M by G, G or G_C, so I use the following notation, M triple slash G, so this is a symplectic reduction, so you have moment map and take affine algebraic geometric quotient, mu inverse zero is affine variety and take.

定义，那么希格斯分支是，这是 M 对 G 的超 Kähler 商，G 或 G_C，那么我用下面的记号，M triple slash G，所以这是一个辛约化，所以你有矩映射并取仿射代数几何商，mu 逆零是仿射簇，然后取。

**[00:06:44–00:07:38]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

> GIT quotient, or it is also different, so if you consider hyper-Kähler moment map, so this is this funny, fancy mu is hyper-Kähler moment map, take zero. And the Coulomb branch is more difficult to define, and at least, so we define the Coulomb branch as a affine algebraic variety, symplectic structure, holomorphic symplectic, on regular locus.

GIT 商，或者它也是不同的，所以如果你考虑超 Kähler 矩映射，那么这是这个有趣的、花哨的 mu 是超 Kähler 矩映射，取零。而库仑分支更难定义，至少，我们把库仑分支定义为一个仿射代数簇，在正则轨迹上有辛结构，全纯辛结构。

**[00:07:41–00:08:40]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

> together with, oh, by the way, so I should say that this SU2 action is induced from SU2 action on M given by the cotangent magnetic field. SU2 is considered as pure. It's going to number with absolute value one. So you have multiplication and descent to the quotient space. So I drag to explain this. Yeah, blackboard is too small, so I need to erase. I hope this is readable. Is this readable from the back? Ah, I even don't have eraser somewhere.

以及，哦，顺便说一下，我应该说明这个 SU2 作用是由 M 上由余切〔?〕给出的 SU2 作用诱导的。SU2 被看作〔?〕。它是一个绝对值为 1 的数。所以你作乘法并下降到商空间。那么我试着解释这个。对，黑板太小了，所以我需要擦掉。我希望这是可读的。从后面看能看清吗？啊，我连橡皮擦都找不到。

**[00:08:45–00:09:27]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

> What? Ah, this one? So eraser depends on the country, so each country have different eraser, so I believe Japan has most advanced eraser, so if you have a chance to visit us, just you will see, and we have eraser cleaner that is really good industry in Japan. So anyway, this is what I want to say. Ah, another assumption, maybe, when, when...

什么？啊，这个？那么橡皮擦因国家而异，每个国家有不同的橡皮擦，所以我相信日本有最先进的橡皮擦，所以如果你有机会来访问我们，你就会看到，而且我们有橡皮擦清洁器，这在日本是非常好的产业。那么不管怎样，这就是我想说的。啊，另一个假设，也许，当，当……

**[00:09:28–00:10:58]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

> M, as I said, M is N plus N. And also, in fact, it is interesting that, so byproduct of our construction, so which seems to be not recognized in physics. until recently also. So this is quantization. So in general, if X is affine algebraic variety with four-dimensional symplectic structure or maybe Poisson structure in more general. So it means, in particular, the coordinate ring of X has Poisson bracket with the usual properties of the Poisson bracket ripening through.

M，正如我所说，M 是 N 加 N。而且，事实上，有趣的是，我们构造的副产品，这似乎在物理学中直到最近也没有被认识到。那么这是量子化。那么一般来说，如果 X 是具有四维辛结构的仿射代数簇，或者更一般地，有 Poisson 结构。那么它意味着，特别地，X 的坐标环有 Poisson 括号，具有 Poisson 括号的通常性质〔?〕。

**[00:10:59–00:12:00]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

> then we say H-bar, so this is algebra over polynomial in one variable with variable H-bar is a quantization of X by definition, so if you make H-bar to be zero, so which, I mean, you just take this quotient, so this is isomorphic coordinate ring of the variety, and the second, so if you take function F, take F and G, then the Poisson bracket FG is recovered by the following formula, so you take leaf,

那么我们说 H-bar，所以这是一个关于单变量多项式的代数，变量是 H-bar，按定义它是 X 的量子化，所以如果你让 H-bar 为零，那么，我是说，你只需取这个商，所以这同构于这个簇的坐标环，第二点，那么如果你取函数 F，取 F 和 G，那么 Poisson 括号 FG 由下面的公式恢复出来，那么你取 lift，

**[00:12:00–00:12:50]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

> of F and G, and take commutator, then at H bar equals zero, this becomes commutative ring, so if you take commutator, this is divisible by H bar, so this is equal to Poisson bracket, up to maybe this, module, module, module H bar. So this is a usual way to define Poisson bracket.

F 和 G 的，然后取交换子，那么在 H-bar 等于零时，这就成为交换环，所以如果你取交换子，它能被 H-bar 整除，所以这等于 Poisson 括号，至多差一个也许这个，模、模、模 H-bar。所以这是定义 Poisson 括号的通常方式。

**[00:12:50–00:13:20]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

> if you have a non-commutative deformation of a commutative algebra, then you define Poisson blockade in this formula. So you get Poisson algebra. And conversely, if you have Poisson algebra, then you ask whether this kind of non-commutative deformation exists or not. And when you find such non-commutative, it is called that it is a quantization mix.

如果你有一个交换代数的非交换形变，那么你用这个公式定义 Poisson 括号。于是你得到 Poisson 代数。反过来，如果你有一个 Poisson 代数，那么你就问这种非交换形变是否存在。而当你找到这样的非交换形变时，它就被称为一个量子化〔?〕。

**[00:13:21–00:13:53]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

> and for Higgs branch, at least when m is n, so example, maybe I can write it here, so if m is N ⊕ N^*, then you consider differential operator, h bar, more precise, h bar differential operator, ring of h bar differential operator.

而对于 Higgs 分支，至少当 m 是 n 时，那么比如，也许我可以写在这里，那么如果 m 是 N ⊕ N^*，那么你考虑微分算子，h-bar，更确切地说，h-bar 微分算子，h-bar 微分算子的环。

**[00:14:00–00:14:31]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

> on N, so you take a half Lagrangian subspace and you consider a differential. H-bar differential operator is something like H-bar times differential. Then you have the commutation relation with variable X, and if you specialize H-bar equal to zero, then you get symplectic form like this.

在 N 上，那么你取一个半拉格朗日子空间，然后你考虑一个微分。H-bar 微分算子大概是 H-bar 乘以微分。然后你得到与变量 X 的交换关系，并且如果你令 H-bar 等于零，那么你就得到像这样的辛形式。

**[00:14:31–00:15:56]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

> and so this is a quantization, this is a quantization of just the C of N ⊕ N^* or maybe just variety and Higgs branch is a reduction and there's, so reduction is a basically algebraic procedure so first you take the level set of the moment and then take invariant part so So you have, maybe, yeah, this is a little too small, maybe I'll just erase this Then you have the so-called quantum Hamiltonian reduction It's not so difficult, but I, for the sake of time, I don't recall it So basically you take the levels at the moment, but take the variance Then you get quantization So this is for Higgs branch And so our definition

所以这是一个量子化，这是 N ⊕ N^* 的 C 的量子化，或者也许只是簇的量子化，而 Higgs 分支是一个约化，并且有——所以约化基本上是一个代数手续，所以首先你取矩映射的水平集，然后取不变部分，所以 所以你，也许，对，这个有点太小了，也许我就把它擦掉 然后你得到所谓的量子 Hamiltonian 约化 这不太难，但我，为了节省时间，我不记得了 所以基本上你取矩映射处的水平集，但取不变的部分 然后你就得到量子化 所以这是对 Higgs 分支的 而我们的定义

**[00:15:56–00:17:47]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

> it automatically gives also the quantization. in this sense. In fact, that is the way how we define the symplectic structure. So we introduce quantization of the Coulomb simultaneous and define the formula which I just erased gives a symplectic form of this Coulomb branch. So I hope this is somehow from it becomes a little bit clear how we approach this problem. So I'm just trying to define the variety itself. So we think that the ring of function on the variety is more fundamental. Maybe I forget to mention that I denote the Coulomb branch by MC, coordinate ring of MC.

它在这个意义上也自动给出了量子化。事实上，这正是我们定义辛结构的方式。所以我们引入库仑分支的量子化，而定义我刚才擦掉的公式，它给出这个库仑分支的辛形式。所以我希望这样一来，多少能更清楚一点我们是如何处理这个问题的。我只是在试图定义这个簇本身。所以我们认为簇上的函数环更基本。也许我忘了提，我用 MC 表示库仑分支，MC 的坐标环。


## §3 Coulomb 分支的坐标环、monopole 算符与二维 TQFT

**[00:17:49–00:18:38]** §3 Coulomb 分支的坐标环、monopole 算符与二维 TQFT · 构造

> So this is a MC, as I said, MC is alpha and algebraic variety and we consider polynomial functions on MC So this is of MC, and in fact MC will be recovered, so if you use the construction, standard construction, geometric geometry, so once you have the commutative ring with several nice properties, then you can recover the variety as its spectrum, so you consider space of medials and put some topologians, consider.

所以这是 MC，正如我所说，MC 是一个仿射代数簇，我们考虑 MC 上的多项式函数 所以这是 MC 的〔?〕，事实上 MC 会被恢复出来，所以如果你使用这个构造，标准构造，几何几何〔?〕，那么一旦你有一个具有若干良好性质的可交换环，你就可以把这个簇作为它的谱恢复出来，所以你考虑极大理想的空间并赋予某种拓扑，考虑。

**[00:18:39–00:19:19]** §3 Coulomb 分支的坐标环、monopole 算符与二维 TQFT · 构造

> functions only. I will not record it, this is standard. So for affine algebraic variety it is the same as defining the affine variety and also this commutative. So I rather construct this commutatively. And in fact this is called chiral ring in physics or sometimes called ring of, ring of monopolar operators.

只考虑函数。我不记下来了，这是标准的。所以对于仿射代数簇，这和定义这个仿射簇是一回事，而且这个也是交换的。所以我宁愿用交换的方式构造它。而事实上这在物理中被称为手征环，或者有时被称为，被称为，被称为单极子算子的环。

**[00:19:26–00:20:00]** §3 Coulomb 分支的坐标环、monopole 算符与二维 TQFT · 构造

> So the element of this ring is called the monopole operator So this is the operator acting on the Hilbert space in quantum field theory So how you should consider these monopole operators So take a point and its neighborhood, small neighborhood in R^3

所以这个环的元素被称为单极子算子 所以这是量子场论中作用在 Hilbert 空间上的算子 那么你应该如何考虑这些单极子算子 那么取一个点以及它的邻域，R^3 中的小邻域

**[00:20:05–00:21:06]** §3 Coulomb 分支的坐标环、monopole 算符与二维 TQFT · 构造

> So I cannot write the three-dimensional picture, but this is a picture in 3D, and I have a point. And the boundary, boundary is minus two sphere. Then, so if you have quantum field theory, then quantum field theory gives a partition function, which is a number assigned for three manifolds given by path integral over the space of all fields. And if you have this kind of boundary, three manifold with boundary, then you consider the space of boundary conditions. And this function, partition function depends on the boundary condition. So it gives element in the space of function on this boundary condition.

所以我画不出这个三维的图，但这是一幅三维的图，我有一个点。然后边界，边界是一个二维球面。那么，如果你有量子场论，那么量子场论给出一个配分函数，它是对所有场的空间作路径积分而赋给三维流形的一个数。而如果你有这种边界，带边界的三维流形，那么你考虑边界条件的空间。而这个函数，配分函数依赖于边界条件。所以它给出这个边界条件上的函数空间中的一个元素。

**[00:21:06–00:21:51]** §3 Coulomb 分支的坐标环、monopole 算符与二维 TQFT · 构造

> So from this, for physics to assign the quantum Hilbert space So I hope you, so you are familiar with Atiyah Segal's axiomatic approach to topological quantum field theory So for three manifolds you assign numbers and for two manifolds you assign the Hilbert space So this is a boundary condition

所以由此，物理学要指定量子 Hilbert 空间。所以希望你们，嗯，你们熟悉 Atiyah Segal 关于拓扑场论的公理化方法。所以对三维流形你指定数，对二维流形你指定 Hilbert 空间。所以这是一个边界条件。

**[00:22:03–00:22:47]** §3 Coulomb 分支的坐标环、monopole 算符与二维 TQFT · 构造

> then you observe that this should be commutative ring and this is chiral ring and element in here, H, is monopole operator. So why it is commutative ring and how you consider the multiplication? So this is, I mean if you are familiar with TKFT then maybe you have heard about two-dimensional TKFT, the one-dimensional smaller version.

然后你观察到这应该是一个交换环，这是手征环，而这里的元素 H 是单极算子。那么为什么它是交换环，以及你如何考虑乘法？这是，我的意思是，如果你熟悉 TKFT，那么也许你听说过二维 TKFT，那个低一维的较小版本。

**[00:22:47–00:24:00]** §3 Coulomb 分支的坐标环、monopole 算符与二维 TQFT · 构造

> so if you consider the pair of points, so you get multiplication and in fact the TQFT, two-dimensional TQFT is nothing but Frobenius algebra. We have the same for here. So instead of pair of points, I consider the following picture. So I have two points and I consider two spheres surrounding these two points and this is a, three manifold with boundary, so I denote this by X, so boundary of X is S^2 and S^2 and S^2, we have three boundaries, two are in, orientations are different for inner two spheres and outer two, so then, so partition function for X should give homomorphism from Z of S^2, tensor of Z of S^2,

所以如果你考虑一对点，你就得到乘法；而事实上 TQFT，二维 TQFT 无非就是 Frobenius 代数。我们这里也一样。所以不是取一对点，我考虑下面这幅图。所以我有两个点，我考虑两个环绕这两个点的球面，而这是一个带边的三维流形，所以我把它记作 X，那么 X 的边界是 S^2 和 S^2 和 S^2，我们有三个边界，其中两个是，内侧两个球面与外侧两个的方向不同，那么，所以 X 的配分函数应该给出一个同态，从 Z(S^2)，张量 Z(S^2)，

**[00:24:00–00:24:49]** §3 Coulomb 分支的坐标环、monopole 算符与二维 TQFT · 构造

> So, as I said, this is H, right? So, this is multiplication. And I hope it is clear that this is commutative because, so I take, I write two points and I take two surrounding, two spheres, but, so this is a three-dimensional picture, so there is no particular ordering for this point and this point, among this point and this point.

所以，正如我所说，这是 H，对吧？所以，这就是乘法。我希望这很清楚，它是交换的，因为，嗯，我取，我写下两个点，然后取两个环绕的，两个球面，但是，嗯，这是一幅三维的图，所以对这个点和这个点没有特定的次序，在这个点和这个点之间。

**[00:24:49–00:25:22]** §3 Coulomb 分支的坐标环、monopole 算符与二维 TQFT · 构造

> so you can continuously change these two points and somehow this multiplication should be invariant under this kind of change so it is commutative and also associativity is also clear if you consider the picture at one more point. So from this consideration, this H should be a commutative ring.

所以你可以连续地改变这两个点，而且不知怎么地，这个乘法应该在这种变化下不变，所以它是交换的；如果你再考虑多一个点的图，结合性也是清楚的。所以由这个考虑，这个 H 应该是一个交换环。

**[00:25:22–00:25:47]** §3 Coulomb 分支的坐标环、monopole 算符与二维 TQFT · 构造

> and this is Kähler. So in order to define the Coulombs, as I said, Coulombs branch can be recovered from this chiral ring by spectrum. So it is enough to define.

而这是 Kähler 的。所以为了定义库仑，正如我所说，库仑分支可以通过谱从手征环恢复出来。所以只要定义就够了。


## §4 90 年代的尝试：Seiberg–Witten 方程与 Casson 不变量

**[00:26:03–00:26:53]** §4 90 年代的尝试：Seiberg–Witten 方程与 Casson 不变量 · 构造

> Yeah, in fact, in the 90s, people studied this kind of problem, at least in specific situations, conventionally. Somehow, this approach sometimes worked well, but sometimes not, because of some technical issues, which I will mention afterwards. So this is the nanosensor, for example, or maybe it's...

对，事实上在 90 年代，人们就研究过这类问题，至少在特定情形下是按常规方式。不知怎么地，这种方法有时很有效，但有时不行，因为一些技术问题，我之后会提到。所以例如这是〔?〕，或者也许是……

**[00:26:53–00:27:38]** §4 90 年代的尝试：Seiberg–Witten 方程与 Casson 不变量 · 构造

> three-dimensional version is . So first people consider, so I return back the original input. So you maybe, but for here, you better to consider the maximal complex subgroup. So you have compact regroup and its cotangent representation. Then, so you can consider the generalized Seiberg-Wittgen equation.

三维版本是〔?〕。所以首先人们考虑，所以我回到原来的输入。所以也许你，不过在这里，你最好考虑极大紧子群。所以你有紧实群及其四元数表示。然后，所以你可以考虑广义 Seiberg–Witten 方程。

**[00:27:46–00:28:33]** §4 90 年代的尝试：Seiberg–Witten 方程与 Casson 不变量 · 构造

> so you can consider partial differential equation in four-dimensional or three-dimensional, but I just considered a three-dimensional case. So it is a equation for here is A, so this is a G connection, G-C connection. Yeah, you must be a little bit more careful for what makes sense of this. To write down the equation, if you are familiar with Seiberg-Witten equations, it will be clear how I should correct it, but somehow I just give you a schematic way to understand the equation. So S is m-valued.

所以你可以考虑四维或三维的偏微分方程，但我只考虑了三维的情形。所以这是一个方程，这里的是 A，所以这是一个 G 联络，G-C 联络。对，你必须稍微更小心一点，弄清楚什么才有意义。要写出这个方程，如果你熟悉 Seiberg–Witten 方程，那么我该怎么修正它就会很清楚，但不管怎样，我只是给你们一个理解这个方程的示意性方式。所以 S 是旋量值的。

**[00:28:35–00:29:18]** §4 90 年代的尝试：Seiberg–Witten 方程与 Casson 不变量 · 构造

> value spinner, then you consider the equation that S is cubed by data cooperator and also, so you consider the hyper-Kähler moment map for S is equal to F of A. So mu of S is roughly half value, valued in, so hyper-Kähler moment map is map from M to the algebra of G.

旋量值的，然后你考虑方程，S 被 Dirac 算子〔?〕，并且，嗯，你考虑对 S 的超 Kähler 矩映射等于 F(A)。所以 μ(S) 大致是〔?〕，取值于，嗯，超 Kähler 矩映射是从 M 到 G 的李代数的映射。

**[00:29:18–00:30:00]** §4 90 年代的尝试：Seiberg–Witten 方程与 Casson 不变量 · 构造

> dual, more precisely, tensor with R^3. But R^3 is an imaginary part of the cotonium and that is identified with V-algebra for SP1. And this, for this, you must replace this by, replace by one-forms. So once S is appropriately understood, then mu of S has values in one form with values in the dual.

对偶，更准确地说，张量 R^3。但 R^3 是四元数的虚部，而它被等同于 Sp(1) 的李代数。而这个，对此，你必须把这个替换成，替换成 1-形式。所以一旦 S 被恰当地理解，那么 μ(S) 取值于 1-形式，取值在对偶中。

**[00:30:00–00:30:30]** §4 90 年代的尝试：Seiberg–Witten 方程与 Casson 不变量 · 构造

> of the real algebra. So maybe this is what this time. So curvature lives in the same space. Curvature is G star violet, one form. So this equation doesn't make sense. As I said, I cheated a little bit, but schematically the equation is correct. At least if all the bundles are trivial locally, this is, my explanation is correct. So anyway, this is some partial differential equation, and if you take

实代数的。所以也许这一次就是这样。所以曲率住在同一个空间里。曲率是 G〔?〕值的一形式。所以这个方程没有意义。就像我说过的，我稍微作弊了一下，但示意性地，这个方程是对的。至少如果所有丛在局部上都是平凡的，这个，我的解释是对的。所以总之，这是某个偏微分方程，而如果你取

**[00:30:31–00:31:11]** §4 90 年代的尝试：Seiberg–Witten 方程与 Casson 不变量 · 构造

> quotient by gauge group, this is elliptic, and you just count the number, so, so, so, so, partition function, g, g for m, x3, is number, number of solutions, so, for example, the, the, the simplest case, Casson's theory is a case when G_C is SU2 and m is equal to zero, so, in this case, there's no first equation, and the second equation just means the curvature is zero, so you consider,

对规范群取商，这是椭圆的，然后你只数数目，所以，所以，所以，所以，配分函数，g，g for m，x3，是解的数目，数目，所以，例如，最，最，最简单的情形，Casson 的理论是 G_C 为 SU2 且 m 等于零的情形，所以在这个情形，没有第一个方程，而第二个方程只意味着曲率是零，所以你考虑，

**[00:31:11–00:31:55]** §4 90 年代的尝试：Seiberg–Witten 方程与 Casson 不变量 · 构造

> flat connection and you just count flat, flat connection. That is basically definition of Casson invariant. Then for three manifold, so this is closed case. And if G of, if you have two manifold, G of S^2 is roughly homology of moduli space solutions of 2D version, 2D reduction.

平坦联络，然后你只数平坦，平坦联络。那基本上就是 Casson 不变量的定义。然后对于三维流形，所以这是闭的情形。而如果 G of，如果你有二维流形，G of S^2 大致是模空间的同调，二维版本、二维约化的解。

**[00:32:01–00:32:23]** §4 90 年代的尝试：Seiberg–Witten 方程与 Casson 不变量 · 构造

> of this equation. For the case of Casson invariant, so, as I said, the equation is just the flat, mean the flat connections. Solution of the equation just mean the flat connections. And the 2D version is just the same, the flat connection of two minus fours.

这个方程的。对于 Casson 不变量的情形，所以，就像我说过的，方程就是平坦，意思是平坦联络。方程的解就只是指平坦联络。而二维版本完全一样，是二维〔?〕的平坦联络。

**[00:32:24–00:33:44]** §4 90 年代的尝试：Seiberg–Witten 方程与 Casson 不变量 · 构造

> and it is the famous space, I mean it has similarities but this is also identified with moduli space of rank two, C1, 0, stable bundles and it is a projective variety and you consider this homology and if you have X with, so three manifold with boundary, sigma, then you have GX3 in G of sigma 2, so this is a sum, cycle, cycle in moduli space, given by boundary condition. So you consider the, maybe, so it depends on the equation, but, so basically, you consider sum, sum, sigma.

而且它是那个著名的空间，我的意思是它有相似之处，但这个也被等同于秩二、C1、0、稳定丛的模空间，而且它是射影簇，然后你考虑这个同调，而如果你有 X 带，所以带边 sigma 的三维流形，那么你有 GX3 在 G of sigma 2 中，所以这是一个和、圈，模空间中的圈，由边界条件给出。所以你考虑这个，也许，所以这取决于方程，但是，所以基本上，你考虑和，和，sigma。


## §5 S^2 上的可约解与奇点障碍

**[00:33:44–00:35:40]** §5 S^2 上的可约解与奇点障碍 · 注

> so you consider the moduli space varying all the boundary conditions and take boundary value gives some cycle so this is a heuristic approach and under some assumption of X and Sigma people succeeded to realize this idea. So basically, basically, to avoid singularities of modular spaces. But somehow, so this assumption is too restrictive and because of this, I mean, this is partial, only partial success, not full success and somehow,

所以你考虑模空间，让所有边界条件变化，取边界值给出某个圈，所以这是一个启发式的方法，而在 X 和 Sigma 的某些假设下，人们成功实现了这个想法。所以基本上，基本上，是为了避免模空间的奇点。但不知怎么地，所以这个假设太强了，而且因为这个，我的意思是，这只是部分，只是部分成功，不是完全成功，而且不知怎么地，

**[00:35:40–00:36:39]** §5 S^2 上的可约解与奇点障碍 · 注

> this approach is not so much studied afterwards. And also, in this approach, usually you get, and also as I said, so we should take sigma to be S^2, so in fact S^2 is somehow because of this issue, so people don't consider this case, then the solution, all solutions of star are basically reducible, so if you are familiar with Seiberg-Witten theory, then S^2 has positive scalar curvature.

这个方法后来没有怎么被研究。而且，在这个方法里，通常你会得到，而且就像我说过的，所以我们应该取 sigma 为 S^2，所以事实上 S^2 不知怎么地因为这个问题的缘故，所以人们不考虑这个情形，那么解，star 的所有解基本上都是可约的，所以如果你熟悉 Seiberg–Witten 理论，那么 S^2 有正标量曲率。

**[00:36:39–00:37:26]** §5 S^2 上的可约解与奇点障碍 · 注

> then from this equation you derive Seiberg–Witten. So it is a reducible solution. That means that this is, the moduli space is completely singular. usually people study the moduli space which has mild singularity so you have irreducible, generically you have irreducible connections, irreducible solutions and in some smaller dimension you might have reducible but somehow by dimension counting argument for homology or something you just avoid those singularities. That is the way people justify this approach. So in this approach

那么从这个方程你导出 Seiberg–Witten。所以它是一个可约解。那意味着这个，模空间完全奇异。通常人们研究有轻微奇点的模空间，所以你有不可约的，一般地你有不可约联络、不可约解，而在某个更小的维数里你可能有可约的，但不知怎么地通过同调之类的维数计数论证，你就能避开那些奇点。这就是人们为这个方法辩护的方式。所以在这个方法里

**[00:37:26–00:38:55]** §5 S^2 上的可约解与奇点障碍 · 注

> this sigma is the worst case, you cannot apply this kind of, and also, so in this approach, I mean, if this moduli space is some reasonable space, maybe reasonable is not a good word, but some usual variety, so this is mostly smooth and might have some some smaller singularities for smaller dimensions, then the homology group is finite dimensional, Z of S^2 would be finite dimensional, then also you must define a co-multiplication on this, so that this is commutative, but then anyway, so this, because this is finite, this is zero-dimensional, zero-dimensional variety.

这个 sigma 是最坏的情形，你不能应用这种，而且，所以在这个方法里，我的意思是，如果这个模空间是某个合理的空间，也许“合理”不是一个好词，而是某个通常的簇，所以它大多是光滑的，并且在更小的维数里可能有一些，一些更小的奇点，那么同调群是有限维的，Z of S^2 会是有限维的，然后你还必须在这上面定义余乘法，使得这是交换的，但然后无论如何，所以这个，因为这是有限的，这是零维的，零维簇。

**[00:38:56–00:39:35]** §5 S^2 上的可约解与奇点障碍 · 注

> I mean still algebraic geometries can still study some non-trivial zero-dimensional variety but this is not correct, not correct, Coulomb branch. Coulomb branch is, maybe I didn't say, the Coulomb branch, the dimension of the Coulomb branch is twice of the length of the group. So this is completely wrong if this would be a zero-dimensional.

我的意思是，代数几何仍然可以研究一些非平凡的零维簇，但这是不对的，不对，库仑分支。库仑分支是，也许我没说过，库仑分支，库仑分支的维数是群的长度的两倍。所以如果这是零维的，那就完全错了。

**[00:39:35–00:39:41]** §5 S^2 上的可约解与奇点障碍 · 注

> So somehow it means that you must really work on the singularities on the moduli space

所以不知怎么地，这意味着你必须真正处理模空间上的奇点。


## §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理

**[00:40:14–00:41:11]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

> the equation, so our approach, so we use, we replace S^2 by Ravioli, maybe I, so here in Italy I should, I must remember what is the right correct word, so this is a singular version of Ravioli, so you, right, we are in this way, so this is the union of, so these are formal disks.

这个方程，那么我们的做法，那么我们用，我们把 S^2 换成 Ravioli，也许我，那么在这里，在意大利我应该，我必须记住正确的词是什么，那么这是 Ravioli 的单数形式，那么你，对，我们是这样，那么这是并集，那么这些是形式圆盘。

**[00:41:15–00:41:41]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

> and we check the times, it's the punctured form of this, D minus zero. So in fact, as I initiated in the motivation, I mentioned that these two balls are very small. So you consider the point singularities. So you really don't consider the S^2. So this, I wrote this picture.

然后我们检查〔?〕，这是它的穿孔形式，D 减去零。所以事实上，正如我在动机中最初提到的，我提到这两个球非常小。所以你考虑点奇点。所以你实际上不考虑 S^2。所以这个，我画了这张图。

**[00:41:41–00:42:49]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

> But in fact, I don't really consider the fuse which is defined over the outside of these balls. So in fact, I consider the fuse which has singularity at this point. This is more correct intuition for monopole operator. S^2 is not completely correct, so this, I should consider this S^2 is very, very small, otherwise it's not, and this is more complete, more correct picture, and use more algebra, geometric language, so in fact this, fortunately, people, language, people has developed corresponding things in geometric representation, this is the affine Grassmannian, so this is a correct moduli space, so I will,

但事实上，我并不真正考虑那个 fuse〔?〕，它定义在这些球的外面。所以事实上，我考虑那个在这一点有奇点的 fuse〔?〕。这对单极算子是更正确的直觉。S^2 并不完全正确，所以这个，我应该认为这个 S^2 非常非常小，否则就不对，而这是更完整、更正确的图景，并且使用更多代数、几何语言，所以事实上这，幸运的是，人们，〔?〕，人们在几何表示中发展了相应的东西，这就是仿射 Grassmann 形，所以这是一个正确的模空间，所以我将，

**[00:42:50–00:43:55]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

> tomorrow I will give some more detailed discussion for D and D^*. So, there are several ways to understand it. One is, so you consider K, K is a ring of formal row and power, field of row and power series, and consider O, so this is formal power series, so spec of K is D times, spec of O is D, and affine Grassmannian is defined as G of K divided by G of O. This is one way, but also this is space of polynomial maps. There's a topological approach to affine Grassmannian. Polynomial map from S^1 to maximum compact group and divided by, by, a conjugate, no, no, no.

明天我会对 D 和 D^* 给出更详细的讨论。那么，有几种方式理解它。一种是，那么你考虑 K，K 是形式〔?〕幂级数环，是〔?〕幂级数域，然后考虑 O，那么这是形式幂级数，那么 spec K 是 D times〔?〕，spec O 是 D，而仿射 Grassmann 形定义为 G of K 除以 G of O。这是一种方式，但它也是多项式映射的空间。对仿射 Grassmann 形有一种拓扑途径。从 S^1 到极大紧群的多项式映射，然后除以，除以，一个共轭，不，不，不。

**[00:43:57–00:45:14]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

> the action from the light market. this is polynomial map from S^1 to G_C which sends F of 1 to time, unit, unit element in the group. So this is the kind of space which topologist has been studied for many years. So this is the case when you don't have the matters, so maybe I didn't mention that what is matters, so there's spinors with various in the representation, M is called matters, and this is the case when there is no matters, so we should consider that, instead of the generic moduli space on S^2, we should consider affine Grassmannian as moduli space of the equation on S^2, so with M equals zero, should be replaced.

来自〔?〕的作用。这是从 S^1 到 G_C 的多项式映射，它把 F of 1 送到〔?〕，单位，群中的单位元。所以这是拓扑学家研究了很多年的那类空间。所以这是当你没有物质的情况，所以也许我没有提到什么是物质，所以有各种表示中的旋量，M 称为物质，而这是没有物质的情况，所以我们应该考虑，不是 S^2 上的一般模空间，而应该考虑仿射 Grassmann 形作为方程在 S^2 上的模空间，所以 M 等于零，应该被替换。

**[00:45:40–00:46:00]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

> So this is an infinite dimensional variety. So the moduli space is usually finite dimensional because of the local nature. This is infinite dimensional. So that is, this is good because we really want a very big commutative ring as homology of some space.

所以这是一个无穷维簇。所以模空间通常是有限维的，因为局部性质。这个是无穷维的。所以也就是说，这很好，因为我们确实想要一个非常大的交换环，作为某个空间的同调。

**[00:46:00–00:46:43]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

> so finite dimensional space is not good space to work, to have this infinite dimensional vector space as a homological. And for when m is N ⊕ N^*, we consider the space R. So this is the space which we introduced in our definition. So R is, or maybe R with G.

所以有限维空间不是适合工作的好空间，不是用来把无穷维向量空间作为同调的好空间。而当 M 是 N ⊕ N^* 时，我们考虑空间 R。所以这是我们在定义中引入的空间。所以 R 是，或者也许 R 配上 G。

**[00:46:44–00:47:47]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

> G-O action, so R divided by G of O, so this is some stack, infinite dimensional stack, is a moduli stack, bundles, G bundles, and valued sections. So more precisely, what does it mean? So we have moduli of P1, S^1, so this is a bundle and a section on upper disk, and also P2, S^2.

G-O 作用，所以 R 除以 G of O，所以这是某种叠，无穷维叠，是模叠，丛，G 丛，以及取值截面。所以更确切地说，这是什么意思？所以我们有 P1、S^1 的模，所以这是一个丛和上圆盘上的一个截面，还有 P2、S^2。

**[00:47:48–00:49:18]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

> on D, and gluing, FI, P1, restrict to puncture, this to P2. respecting S^1 and S^2. So this is a moduli space we will consider. So then we claim that H_* of G of O, in fact, so because this is global quotient stack, so this is nothing but the equivariant homology of this space R. So R is defined by, so R is, assuming that P2, P, P, P2, P2 is a trivial one. In fact, because of this, this, this identification, so once S^1 is given, then S^2 is automatically defined, automatically introduced by this isomorphism. So you don't need to specialize it. So anyway, I will send the detail, more, more detail tomorrow.

在 D 上，以及粘合，FI，P1，限制到穿孔，这个限制到 P2。关于 S^1 和 S^2。所以这是我们将考虑的模空间。那么我们声称 G of O 的 H_*，事实上，因为这是全局商叠，所以这不过是这个空间 R 的等变同调。所以 R 由以下定义，所以 R 是，假设 P2、P、P、P2、P2 是平凡的那个。事实上，因为这个，这个，这个识别，所以一旦 S^1 给定，那么 S^2 就自动定义，由这个同构自动引入。所以你不需要特别指定它。总之，我明天会发送细节，更多、更多细节。

**[00:49:19–00:50:56]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

> So, anyways, so I have considered this equivariant homology and this has convolution product So basically by the same rule which, same way as intuition So instead of balls, two balls surrounding two singularities So we consider three copiers of disks glued over about the puncture disk. Then you have projection, Pij, and you define P1, 3, so the convolution product is defined in the usual way. So this defines the product. So this is a little bit, I cheat a little bit because in order to pull back homology class, you must have the Poincare duality, but...

那么，不管怎样，我考虑了这个等变同调，它有卷积乘积。基本上按同样的规则，跟直觉同样的方式。所以不是球，围绕两个奇点的两个球，我们考虑三份圆盘，在穿孔圆盘附近粘合。然后你有投影 Pij，然后你定义 P1, 3，所以卷积乘积按通常方式定义。这就定义了乘积。所以这有一点，我稍微作弊了一下，因为为了拉回同调类，你必须有 Poincare 对偶，但是……

**[00:50:56–00:51:36]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

> R is not smooth, so you must be a little bit careful, but still, nevertheless, you can define a convolution product the rigorous way. So I will not explain that part. So anyway, so you can define commutative multiplication on here, and main theorem says that H_* GOR with star is a commutative ring.

R 不是光滑的，所以你必须稍微小心一点，但仍然，不过，你可以用严格的方式定义卷积乘积。所以我不解释那部分。所以不管怎样，你可以在这上面定义交换乘法，而主要定理说，带 star 的 H_* GOR 是一个交换环。

**[00:51:37–00:51:55]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

> finite regenerate, et cetera, et cetera, it has several good properties. Hence, we can define the Coulomb branch as spectral H_*.

有限生成，等等等等，它具有若干良好的性质。因此，我们可以把库仑分支定义为谱 H_*。

**[00:52:09–00:52:51]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

> and quantization. This is automatic. So you consider C^* acting on disk or D and also R acting by loop rotation. So you have disk and origin and you consider that loop rotation. So it acts on the everything, all the space which we consider. So you consider S, S^1-equivariant.

还有量子化。这是自动的。那么你考虑 C^* 作用在圆盘或 D 上，以及 R 通过环路旋转作用。于是你有圆盘和原点，你考虑那个环路旋转。那么它作用在所有东西上，作用在我们考虑的所有空间上。那么你考虑 S，S^1-等变的。

**[00:52:51–00:53:47]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

> sister equivalent, so this is A over H bar, and this is the quantization, so this is our, basically our definition, and so far we checked, so this is somehow a little bit abstract definition, but somehow we have some tool to define, to describe MC more concretely, in particular for Kuiber, the so-called Kuiber gas theory, we explicitly determine what MC is.

〔?〕等价，所以这是 A over H bar，而这是量子化，所以这就是我们的，基本上就是我们的定义；到目前为止我们检验过，所以这多少有点抽象的定义，但总之我们有一些工具来定义、更具体地描述 MC，特别是对箭图，即所谓的箭图规范理论，我们明确地确定了 MC 是什么。

**[00:53:47–00:54:52]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

> in some cases at least. Then it is the same as for what physicists computed in very different way. So because so far no... no counter example that this definition is not correct are found. So we believe this is really correct definition. And in fact I hope that our intuition is motivated from physics so it must, it should be correct really. So let me see. I hope I still have some time to discuss example. So I start with a very trivial example. So I take G to be C^*.

至少在某些情形下。那么这就与物理学家用非常不同的方式算出的结果相同。因为到目前为止没有……没有发现这个定义不正确的反例。因此我们相信这确实是正确的定义。事实上，我希望我们的直觉是由物理启发的，所以它必须，它应当是真的正确。那么让我想想。我希望我还有时间讨论例子。那么我从一个非常平凡的例子开始。我取 G 为 C^*。


## §7 例一：G=C^× 与无物质情形

**[00:54:53–00:55:31]** §7 例一：G=C^× 与无物质情形 · 例

> and N is zero, M equals also zero. Ah, maybe I should emphasize that my representation could be zero, zero representation. And in that case, the affine Grassmann, I only consider the affine Grassmann, not the space R. Then, affine Grassmann of G, so as I said, this is, there are several ways, G of K divided by G of O, but it is also mapped.

而 N 是零，M 也等于零。啊，也许我应该强调，我的表示可以是零，零表示。在那种情形下，仿射 Grassmann 形，我只考虑仿射 Grassmann 形，而不是空间 R。那么，G 的仿射 Grassmann 形，所以正如我说的，这有几种方式，G of K divided by G of O，但它也被映到。

**[00:55:34–00:55:48]** §7 例一：G=C^× 与无物质情形 · 例

> S^1 to G of C, divided by G of C, polynomial, but there is no, I mean, polynomial map, this is...

从 S^1 到 G of C，除以 G of C，多项式，但没有，我是说，多项式映射，这是……

**[00:56:09–00:57:40]** §7 例一：G=C^× 与无物质情形 · 例

> before S^1, but there is no, how to say, this is also S^1, so if you want to have polynomial S^1 to S^1 with this, then it is just Z of n, so n is integers, so this is bunch of points, so you consider corresponding homology group of this. But as I said, this is a quotient stack, so we should consider G(O)-equivariant homology. At each point, of course, this group acts trivially, this is the point. So this is just the equivariant homology of a point, and also you just replace G(O) by a parabolic subgroup, so you can ignore this O part.

在 S^1 之前，但没有，怎么说呢，这也是 S^1，所以如果你想要有从这个到 S^1 的多项式映射，那么它就只是 Z of n，所以 n 是整数，所以这是一堆点，所以你考虑它对应的同调群。但正如我说的，这是一个商叠，所以我们应该考虑 G(O)-等变同调。在每个点，当然，这个群平凡地作用，这就是那个点。所以这只是一个点的等变同调，而且你只是把 G(O) 换成抛物子群，所以你可以忽略这个 O 部分。

**[00:57:41–00:57:49]** §7 例一：G=C^× 与无物质情形 · 例

> So this is a kind of parabolic subgroup, so you can ignore this all part.

所以这是某种抛物子群，所以你可以忽略这个 O 部分。

**[00:58:01–00:59:30]** §7 例一：G=C^× 与无物质情形 · 例

> So it is well known that the homology of point is polynomial in one variable So this I denote by C of W So W is generator for this equivariant homology But I need to distinguish, so this is N, so for each N I have this one So I denote this by R times RN So RN is fundamental class, this point, Z of N So this is the description of this homology group as a vector space. So then I need to describe the multiplication. And in fact, for this, it is well-known multiplication. This is a group. So you have Pontryagin product on this homology group. So more concretely, so if you consider Zn and Zm,

所以众所周知，一个点的同调是单变量的多项式。所以我把这个记作 C of W。那么 W 是这个等变同调的生成元。但我需要区分，所以这是 N，那么对每个 N 我有这一个。所以我把它记作 R 乘 RN。那么 RN 是基本类，这个点，Z of N。所以这就是把这个同调群作为向量空间的描述。那么接下来我需要描述乘法。事实上，对于这个，乘法是众所周知的。这是一个群。所以你有这个同调群上的 Pontryagin 积。更具体地说，那么如果你考虑 Zn 和 Zm，

**[00:59:31–01:00:47]** §7 例一：G=C^× 与无物质情形 · 例

> so this is mapped to the G of n plus m. Point one is multiplication on the target. So it means Rn multiplied Rm is just equal to Rn plus m. So combine these H... star of G of O divided by GL G is C of W and R of 1 and R of minus 1 so these are generated by those three elements and R of 1 times R minus 1 is equal to R of 0 so this is the unit so this is a commutative ring and if you take a spectrum so this is a sequence system

那么这被映到 G of n plus m。点一是靶上的乘法。所以这意味着 Rn 乘 Rm 就等于 Rn plus m。所以把这些组合起来，H... star of G of O divided by GL G 是 C of W，以及 R of 1 和 R of minus 1，所以这些由那三个元素生成，并且 R of 1 乘 R of minus 1 等于 R of 0，所以这是单位元，所以这是一个交换环；如果你取谱，那么这是一个〔?〕系统。

**[01:00:50–01:01:22]** §7 例一：G=C^× 与无物质情形 · 例

> C corresponds to the first variable, and C^* corresponds to those two variables. And this is R^3 cross S^1, and this is a flat hyper-Kähler manifold that you have. And in fact, this, I mean, people finished already, so this is too trivial case, so physicists don't consider this example seriously, but, so in this case, physicists said, this is a free theory, so you get Coulomb branch is something trivial, and indeed...

C 对应第一个变量，而 C^* 对应那两个变量。这是 R^3 叉乘 S^1，这是你得到的平坦超 Kähler 流形。事实上，这个，我是说，人们已经做完了，所以这是太平凡的情形，所以物理学家并不认真对待这个例子，但是，所以在这个情形下，物理学家说，这是一个自由理论，所以你得到的库仑分支是某种平凡的东西，而确实……


## §8 例二：M 为 1 维表示与 QCD 的 Coulomb 分支

**[01:01:22–01:02:48]** §8 例二：M 为 1 维表示与 QCD 的 Coulomb 分支 · 例

> Coulomb branch is flat, flat, flat space. Okay, maybe I finish by saying the second example. So second example is you just take N to be one-dimensional vector space. So then the space is almost the same. So R, R, R, R, so R is the pairs. of the affine Grassmannian and together with sections. So you have P1, S^1, and P2, S^2. So in this case, P2 is trivial. And S^1 is, so anyways, this is a trivial bundle. So S^1 is just, just, just formal power C. And the phi, this, in this setting, phi is given by Z to the phi. So R is triple.

库仑分支是平坦的、平坦的、平坦空间。好，也许我就以第二个例子来结束。那么第二个例子就是，你只取 N 为一维向量空间。于是这个空间几乎是一样的。所以 R、R、R、R，所以 R 是那些对〔?〕，即仿射 Grassmann 形，连同截面。所以你有 P1、S^1，以及 P2、S^2。所以在这种情况下，P2 是平凡的。而 S^1 是，总之，这是一个平凡丛。所以 S^1 就只是、只是、只是形式幂 C。而那个 phi，这个，在这个设定下，phi 由 Z 到 phi 给出。所以 R 是三重〔?〕。

**[01:02:48–01:03:20]** §8 例二：M 为 1 维表示与 QCD 的 Coulomb 分支 · 例

> so G of N and S of 1, not a triple pairs. So P1 is a trivial bundle, FI is this one. And the condition is G to the N of S^1 is still in C of G. So because I assume S^1, S^2 are both a section defined over the disk and FI is a identification outside the origin.

所以是 G of N 和 S of 1，不是三元组〔?〕对。所以 P1 是平凡丛，FI 是这一个。而条件是把 G of N 作用到 S^1 上，结果仍在 G 的 C 中。所以因为我假设 S^1、S^2 都是定义在圆盘上的截面，而 FI 是原点外的一个等同。

**[01:03:20–01:04:35]** §8 例二：M 为 1 维表示与 QCD 的 Coulomb 分支 · 例

> So S^1 and S^2 must coincide outside origin by FI That means if I multiply Z of N to S^1, then I get S^2 But S^2 is defined over the whole disk, that is the condition So it means that S^1, if N is positive, then this is automatic S^1 is polynomial, and if you multiply Z of N, this is polynomial n is, but if n is negative, then it means S^1 is, in fact, originally must be, original S^1 must be divisible by minus of n. So somehow, maybe I do a picture. So the picture is, so you have points and n equals zero. We have O and we have O. For positive part, we have O, but for negative part, n equals minus one, we have G.

所以 S^1 和 S^2 必须在原点外由 FI 重合。这意味着，如果我把 Z of N 乘到 S^1 上，就得到 S^2。但 S^2 定义在整个圆盘上，这就是条件。所以它意味着 S^1，如果 N 是正的，那么这是自动的，S^1 是多项式，而如果你乘 Z of N，这是多项式，n 是〔?〕，但如果 n 是负的，那么它意味着 S^1 是，事实上原本必须是，原来的 S^1 必须能被 minus of n 整除。所以不知怎么，也许我画个图。那么这个图是，你有那些点，还有 n 等于零。我们有 O，又有 O。对正的部分，我们有 O，但对负的部分，n 等于负一，我们有 G。

**[01:04:35–01:05:14]** §8 例二：M 为 1 维表示与 QCD 的 Coulomb 分支 · 例

> O and we have Z2, square of O. So the picture is different for positive part and negative part. So because of this, multiplication is different. So if R prime N is fundamental class of the fiber over Z of N, then prime R of 1 times prime R of minus 1.

O，而且我们有 Z2，O 的平方。所以这个图对正的部分和负的部分是不同的。因此由于这一点，乘法是不同的。所以如果 R prime N 是 Z of N 上方的纤维的基本类，那么 R prime of 1 乘以 R prime of minus 1。

**[01:05:16–01:05:55]** §8 例二：M 为 1 维表示与 QCD 的 Coulomb 分支 · 例

> So if you multiply the positive one and negative one, then nothing will change. But if you multiply the positive one and the negative one, then it is no longer a unit. So this is equal to that. So this is a generator form. So I get H_* of G of O divided by R.

所以如果你把正的那个和负的那个相乘，那么什么都不会改变〔?〕。但如果你把正的那个和负的那个相乘，那么它就不再是一个单位。所以这个等于那个。所以这是一个生成元形式〔?〕。所以我得到 G of O 的 H_* 除以 R。

**[01:06:01–01:07:00]** §8 例二：M 为 1 维表示与 QCD 的 Coulomb 分支 · 例

> X and Y, so X is equal to prime of R1, Y equal to plus of R1, and the equation is XY is equal to W, but W is just given by XY, so this is polynomial in two variables, XY, so its spectrum is C2, and this again has a flat metric, and in fact this is, in this case, physicists say, the Coulomb branch of this, this is called QCD in physics literature, and this is a flat, flat R^4, so this is physicist answer, and it matches this. Sorry for over time, I stopped now, today.

X 和 Y，所以 X 等于 prime of R1，Y 等于 plus of R1，方程是 XY 等于 W，但 W 就是由 XY 给出的，所以这是两个变量中的多项式，XY，所以它的谱是 C2，而这又有一个平坦度量，而且事实上这是，在这种情况下，物理学家说，这个的库仑分支，这在物理文献中被称为 QCD，而这是一个平坦的、平坦的 R^4，所以这是物理学家的答案，而且它与这个相符。抱歉超时了，我停在这里，今天。
