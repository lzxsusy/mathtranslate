# Nikita Nekrasov, Pre-Strings 2026, Supersymmetric Gauge Theories, Localization, and Gauge Origami · 第 3 讲（3/5）— 英中对照

英文＝转写纠错稿，中文＝对照本课程 BLK-004 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。
本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。


## §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量

**[00:00:00–00:00:52]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

> Fall off the stage. I see some students that have already fallen off. So my lectures are doing a good job. Okay, so today we're talking about the moduli spaces of instantons. And so today I'm going to be talking about the specific gauge group, which will be the group U(N). And the number K will be the second Chern class we talked about yesterday. So it's an integer.

掉下舞台。我看到有些学生已经掉下去了。所以我的课效果不错。好，那么今天我们讲瞬子模空间。今天我要讲具体的规范群，也就是群 U(N)。而数 K 将是昨天我们谈到的第二陈类。所以它是一个整数。

**[00:00:59–00:01:38]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

> So this space, yesterday I defined it as the space of solutions to the anti-self-duality equations. So remember this is the projection of the curvature of a connection on the principal bundle P over spacetime manifold X. The space of self-dual forms defined using the metric.

那么这个空间，昨天我把它定义为反自对偶方程的解空间。记得这是主丛 P 上联络的曲率在时空流形 X 上的投影。自对偶形式的空间，是用度规定义的。

**[00:01:38–00:02:54]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

> on X. So for the purposes of, so there are different purposes. You can study this moduli space. So mathematicians started to produce invariants of four manifolds. And so for them, it's interesting to study them on compact four manifolds. But for physicists, we're interested, as physicists, we're interested in non-perturbative effects in quantum field theory and so the most interesting for manifold in that respect is actually the Euclidean space R4 so today x is going to be R4 and the metric is going to be just flat metric or it's a Weyl rescaled version so so the trick here is that the

在 X 上。那么出于不同的目的，有不同的研究动机。你可以研究这个模空间。数学家开始借此生成四维流形的不变量。所以对他们来说，在紧致四维流形上研究这个空间很有意思。但对物理学家来说，作为物理学家，我们关心的是量子场论中的非微扰效应，所以在那个意义上最有意思的流形其实是欧氏空间 R4。因此今天 x 将是 R4，度规将只是平坦度规，或者是它的 Weyl 重标度版本。所以这里的窍门是

**[00:02:54–00:04:23]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

> The Hodge star, which acts on two forms, so when acting on two forms, this operation only depends on the conformal class of the metric. So there are other structures which are sensitive to the choice of sigma, and so there are slightly different versions of this definition depending on what sigma we choose. So in particular, One can study conformal compactification. So there is a four-dimensional sphere, the round sphere, as a topological space, it is just the space R4 with one point at it. So just like the two-dimensional sphere, you can imagine a two-dimensional sphere, and it's so put it on a plane, then there is a

作用于 2-形式上的 Hodge 星，当它作用在 2-形式上时，这个操作只依赖于度规的共形类。所以还有其他结构对 sigma 的选取是敏感的，因此根据我们选择什么 sigma，这个定义会有略微不同的版本。特别地，人们可以研究共形紧化。有一个四维球面，即圆球面，作为拓扑空间，它就是 R4 再加上一个点。就像二维球面一样，你可以想象一个二维球面，把它放在平面上，那么就有

**[00:04:23–00:04:55]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

> stereographic projection, so to every point of the sphere except for the north pole, you associate a point on the plane by shooting a ray out of the northern pole through the point on the sphere, and it will hit your plane at some point. So every point on the plane will be mapped to a point on the sphere, one-to-one correspondence, except for the north pole. So this is the point which is added.

球极投影。对球面上除北极之外的每个点，你从北极射出一条穿过球面上该点的射线，它会在某处击中你的平面，这样就把球面上的点对应到平面上的一个点。于是平面上的每个点都会映到球面上的一个点，一一对应，除了北极。所以这就是被加进去的那个点。

**[00:04:56–00:05:33]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

> So if you take the flat metric on the plane and pull it back to the sphere, you'll get something singular, but you can repair that by using the rescale metric. So this formula works in any dimension, in 2 and in 4 in particular. So this is a smooth metric on the 4-sphere, and it's a conformal to the actually round sphere metric.

所以如果你取平面上的平坦度规并把它拉回到球面上，你会得到某个奇异的东西，但你可以用重标度度规来修补。这个公式在任意维数都成立，特别是在 2 维和 4 维。所以这是 4-球面上的一个光滑度规，而且它共形于真正的圆球面度规。

**[00:05:33–00:06:00]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

> So if I'm just looking at this equation as a partial differential equation on the components of the gauge field connection A, locally I will not be able to tell you whether I'm sitting on R4 or on S4 because the conformal classes of the metrics are the same.

所以如果我只把这个方程看作关于规范场联络 A 的分量的偏微分方程，局部上我无法告诉你我是坐在 R4 上还是 S4 上，因为度规的共形类是相同的。

**[00:06:00–00:07:12]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

> There is a way of course to tell up the space apart because this moduli space has a metric which descends from the metric on the space of all gauge fields so remember this was the space of connections on the bundle P and so this has a L2 metric which does depend on the scaling factor so that's the metric which so I'll just give you the norm the norm of the infinitesimal variation of a connection. So remember yesterday we discussed that connections were one forms defined on the total space of a principal bundle, and they had some invariance or equivalence properties with respect to the group action. So the variation of the connection, which is a kind of difference of two connections, so that was a, it's a one form which is horizontal.

当然有办法区分这两个空间，因为这个模空间有一个度规，它是从所有规范场构成的空间上的度规下降而来的。记得这是丛 P 上联络构成的空间，所以它有一个 L^2 度规，而它确实依赖于缩放因子。就是这个度规，我只给你范数，即联络的无穷小变分的范数。记得昨天我们讨论过，联络是定义在主丛全空间上的一形式，并且它们关于群作用有一些不变性或等价性质。联络的变分，也就是两个联络的差，它是一个水平一形式。

**[00:07:12–00:08:18]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

> So it's almost the basic form, so almost comes from X itself, but it still transforms in that adjoint representation as you move points around on the bundle. But if you take the, if you build something invariant, so something which is invariant under that adjoint action, for example, you can take the So the variation, act on it with the Hodge star, take a trace. So trace here means just the Killing form, and for the U(N), you can just take a trace in the natural representation. So this is something which is actually defined on x itself. So it's a well-defined full form, which you can integrate over x. And so now if you write this in components, this notation, the indices are i, j. So this is just...

所以它几乎是一个基本形式，几乎来自 X 本身，但当你绕丛上的点移动时，它仍然按伴随表示变换。但如果你取……如果你构造某个不变的东西，某个在该伴随作用下不变的东西，例如你可以取……对这个变分用 Hodge 星作用，再取迹。这里的迹就是 Killing 型；对于 U(N)，你可以在自然表示中取迹。所以这其实是定义在 x 本身上的东西。它是一个良定义的四形式，可以沿 x 积分。现在如果你把分量写出来，这个记号里指标是 i、j。所以这其实就是……

**[00:08:18–00:09:01]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

> So if you count the powers of sigma in this expression, so you have something like e to the, so e to the 2 sigma, so G is the determinant, so that will have e to the 8 sigma, square root will take it, make it into the 4 sigma, and inverse G has e to the minus 2 sigma, so there is e to the 2 sigma, integral g for x. So this is for the metric.

所以如果你数一下这个表达式里 sigma 的幂次，你有类似 e 的……e 的 2 sigma 次方；G 是行列式，所以它会有 e 的 8 sigma 次方，开平方会把它变成 4 sigma，而 G 的逆有 e 的负 2 sigma 次方，于是剩下 e 的 2 sigma 次方，再对 x 积分 g。这是关于度规的。

**[00:09:02–00:09:33]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

> which I chose here. And so now you see that the metric on the space of gauge fields is really sensitive to the conformal scaling of the, the value scaling of the space-time metric. So certain modes which are normalizable on S4 will not be normalizable on R4 and vice versa. Now, so this was the metric, so this is kind of a flat metric, but it's a flat metric on the

这就是我在这里选的。所以现在你看到，规范场空间上的度规确实对时空度规的共形缩放——尺度缩放很敏感。因此某些在 S4 上可归一的模式在 R4 上就不可归一，反之亦然。那么，这是度规，这有点像平坦度规，但它是……上的平坦度规

**[00:09:33–00:10:07]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

> On the infinite dimensional space of all connections, we want to do two things. We want to restrict it onto the space of connections solving the vanishing self-dual part of the curvature equation, and then we want to project it onto the quotient space. So all this, so once you, so this is kind of a nonlinear surface sitting inside the flat space.

在所有联络构成的无穷维空间上，我们想做两件事。我们想把它限制到满足曲率的自对偶部分为零方程的联络空间上，然后把它投影到商空间。所以所有这些……所以这是某种坐在平坦空间内部的非线性曲面。

**[00:10:07–00:10:38]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

> So when you have something curved like a sphere, for example, sitting inside the Euclidean space, even though the ambient metric is flat, the induced metric is not. And so then there is also projection with respect to the group action. So this further complicates things. So the resulting space, M sub k, in general, has a highly non-trivial, highly curved metric.

所以当你有一个像球面那样弯曲的东西，比如坐在欧氏空间里，即使周围环境的度规是平坦的，诱导度规也不是平坦的。然后还要关于群作用做投影。所以这让事情更加复杂。因此得到的空间 M_k 一般具有高度非平凡、高度弯曲的度规。

**[00:10:38–00:11:11]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

> And it would be impossible, I guess, to study it. I mean, to study it, you need to solve some nonlinear equations involving the projection. You needed to do the gauge fixing here, and so on and so forth. But sometimes there are shortcuts having to do with the additional symmetries of the problem.

我猜要研究它是不可能的。我是说，要研究它，你需要解一些涉及投影的非线性方程。你需要在这里做规范固定，等等等等。但有时候由于这个问题额外的对称性，会有一些捷径。


## §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源

**[00:11:11–00:12:42]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

> is nice because it has a complex structure. In fact, it has several complex structures. The technical term is hyperkähler. So it has a triplet of complex structures. So these are all operators. on R4 as on the vector space, but it's also, and having this, so if I take the flat metric, so let me just denote by G, G naught, the flat metric, so if I now substitute any of these complex structures into the flat metric, I will get something antisymmetric, so these are

这很好，因为它有复结构。事实上，它有好几个复结构。技术术语是超凯勒。所以它有一组三个复结构。这些都是算子。在 R4 上，作为向量空间，但它也是……而且有了这个，那么如果我取平坦度规，让我用 G、G_0 表示平坦度规，那么如果我现在把这些复结构中的任何一个代入平坦度规，我会得到反对称的东西，所以这些是

**[00:12:45–00:14:17]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

> I guess these are not just the operators which square to minus 1, they're also compatible with them. So this is actually a condition that I want them to be compatible with the metric in the sense that the so-defined bilinear forms are actually anti-symmetric. So what we did on the first lecture when we organized the coordinates of the Euclidean space into the 2x2 matrix, which I think was something like that. Maybe this is not the most, it's not the way which I want. So today I want to organize them slightly differently. Bear with me. I'll just change some signs. Yeah, I guess that will do. So imagine that I took these linear combinations of coordinates, so x1 plus ix2 and x3 plus ix4, I call them Z1.

我猜这些不只是平方等于 -1 的算子，它们还与之相容。所以这其实是我希望它们与度规相容的一个条件，意思是这样定义的双线性形式实际上是反对称的。所以第一讲里我们把欧氏空间的坐标组织成 2x2 矩阵时所做的，我记得大概是那样的。也许这不是最……这不是我想要的方式。所以今天我想稍微换一种方式组织它们。请包涵。我只改一些符号。对，我猜这样就行了。那么想象我取了这些坐标的线性组合，x1 加 i x2 和 x3 加 i x4，我把它们叫作 Z1。

**[00:14:17–00:16:14]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

> Z2, so this is then Z2, Z1, minus Z1 bar, Z2 bar, so the first row would be the row of, the first column would be the column of coordinates which are holomorphic in the I complex structure, so now if I act on my vector so on my matrix with operator like I0-I so then this is not what I want to do so the exercise which I want to make is to say that the form Omega-I defined in this way will come out to be the standard Kähler form on C2

Z2，所以这就是 Z2、Z1、负 Z1 杠、Z2 杠，那么第一行将是……第一列将是在 I 复结构下全纯的坐标列，所以现在如果我用像 I0-I 这样的算子作用在我的向量上、作用在我的矩阵上，那么这不是我想做的。我想做的练习是说明：用这种方式定义的 Omega-I 形式，结果会是 C2 上的标准 Kähler 形式。

**[00:16:14–00:16:46]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

> And instead of computing omega j and omega k themselves, just doing the rearrangement, so some SU rotation which will change my Z1, Z2 into the holomorphic coordinates and other complex structures, I will just tell you what will be the result of this computation if I combine them in this way. So from that, we can compute what omega j and omega k will be by taking real and imaginary parts of that.

我不去直接计算 omega j 和 omega k 本身，只是做重新排列，做某个 SU 旋转，把我的 Z1、Z2 变成全纯坐标以及其他复结构下的坐标，我只要告诉你，如果我把它们这样组合，这个计算的结果会是什么。由此，我们可以通过取实部和虚部来算出 omega j 和 omega k 会是什么。

**[00:16:47–00:17:47]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

> So this structure on R4 induces this triplet of symplectic structures on the space of gauge fields. So now I can write. So here I'm not using Hodge star, just using the wedge product of forms. And so all this, so this triplet of forms is all, so these are, they are invariant.

所以 R4 上的这个结构在规范场空间上诱导出这组三个辛结构。现在我可以写了。这里我不用 Hodge 星，只用形式的外积。所以所有这些，这组三个形式全部……它们是，它们是不变的。

**[00:17:49–00:18:42]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

> So the triplet is invariant, and each form itself is invariant under the action of the gauge group, so the group of gauge transformations. So in classical mechanics, so recall something from classical mechanics. If you have a symplectic manifold, so the space with the closed 2-form, these are all closed 2-forms, obviously, because these are just those kind of constant forms on the

所以这组三个是不变的，而且每个形式本身在规范群，也就是规范变换群的作用下不变。那么在经典力学里，回忆一下经典力学里的东西。如果你有一个辛流形，也就是带闭 2-形式的空间，显然这些全都是闭 2-形式，因为它们只是在……上的那种常形式

**[00:18:42–00:19:35]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

> on the fine spaces. So if you have a symplectic manifold with an action of the group preserving the symplectic form, under small technical additional assumptions, this would imply that this action is generated by Hamiltonians, which can be arranged into a map of your manifold to the space dual to the Lie algebra of the symmetry group.

在……空间上。所以如果你有一个辛流形，并且有一个保持辛形式的群作用，在小的技术性附加假设下，这将意味着这个作用由哈密顿量生成，而这些哈密顿量可以排成一个从你的流形到对称群李代数的对偶空间的映射。

**[00:19:36–00:20:27]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

> What it means is that in our notations from yesterday, so for every element of the Lie algebra, we have the vector field, and so remember these vector fields were supposed to commute like so, so the contraction of each vector field with the symplectic form is closed. So we use the, we use Cartan formula, and we use the fact that the two-form closed is closed.

它的意思是，用我们昨天的记号，对李代数的每个元素，我们有一个向量场，而且记得这些向量场应该这样交换，所以每个向量场与辛形式的缩并是闭的。于是我们用……用 Cartan 公式，并且用到这个 2-形式是闭的事实。

**[00:20:29–00:21:11]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

> And so the technical assumption is that it is actually exact. So assume knot homology at this stage. So mu sub psi is a function. It's a Hamiltonian which generates this particular vector field v sub psi. And this function is linear in psi. So we can combine them together into a single vector valued function on M.

所以技术性假设是它实际上是恰当的。在这个阶段假设〔?〕。所以 mu_psi 是一个函数。它是一个哈密顿量，生成这个特定的向量场 v_psi。而这个函数关于 psi 是线性的。所以我们可以把它们合起来，变成 M 上的一个向量值函数。

**[00:21:11–00:22:19]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

> so it's valued in the space of linear functions on Lie algebra so the construction in classical mechanics or is also known as symplectic geometry is to produce another manifold which is usually denoted as M double slash G by taking the zero level of this moment map and dividing it by the group action so there is another assumption which is called the lack of classical, the absence of classical anomaly, which I will also make, so it's another cohomology computation. So the second assumption, which is important, is that this property, which is the part of the symmetry structure, carries over to the Poisson brackets of the moment maps, namely, so if you compute

所以它取值于李代数上线性函数的空间。经典力学里，或者也叫辛几何里的构造，是产生另一个流形，通常记作 M // G，做法是取这个矩映射的零水平集，再除以群作用。还有另一个假设，叫作没有经典……经典反常的缺失，我也要作这个假设，所以这是另一个上同调计算。第二个重要的假设是，这个性质，也就是对称结构的一部分，会传递到矩映射的泊松括号上，即，如果你计算

**[00:22:20–00:23:11]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

> The Poisson brackets, it's just omega inverse, which is also the value of the symplectic form on the pair of the corresponding vector fields. So this is something which should be a Hamiltonian generating the vector field corresponding to the commutator of the algebra element xi1, xi2. So it is equal to the moment map evaluated on the commutator.

泊松括号，它就是 omega 的逆，也就是辛形式在对应向量场对上的取值。所以这应该是一个哈密顿量，生成对应于代数元素 xi1、xi2 的交换子的向量场。所以它等于矩映射在交换子上的取值。

**[00:23:12–00:24:40]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

> but there might be a constant-constant term because the Hamiltonians are defined up to constants and so my assumption is that you can change the definitions of your muse in such a way that this constant is absent so it's not always possible so it's also absence of certain cohomology so it's an assumption if this assumption is satisfied then the zero level of mu is invariant under the group action and you can take the quotient so the great fact about the instanton equations is that this space is a kind of a triple trifecta it's a triple version of of this construction where we take the moment maps and divide by the action of the group so what I

但可能会有一个常数项，因为哈密顿量只定义到常数，所以我的假设是，你可以改变你的 mu 的定义，使得这个常数消失。但这并非总是可能，所以这同样是某种上同调的缺失，是一个假设。如果这个假设满足，那么 mu 的零水平集在群作用下不变，你就可以取商。关于瞬子方程的一个了不起的事实是，这个空间是某种三重……三连击，是这个构造的三重版本，其中我们取矩映射并除以群作用。所以我

**[00:24:40–00:25:57]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

> really set here was that I actually did what I did I actually computed for you the self-dual part of the curvature in those coordinates and identified identified with the moment maps for the gauge group action for for all these three symplectic forms so it's it was a little bit too fast but We don't have too much time, so let me just quote the results. So if you take the curvature, which, as we discussed in local trivialization, is a two-form, valued in the algebra, and now rewrite it, instead of using the real coordinates, x1, x2, x3, x4, use the holomorphic coordinates, z1, z2, then the self-dual part of the

在这里真正做的是，我确实做了我所做的：我实际上为你们在那些坐标下计算了曲率的自对偶部分，并把它与规范群作用对于这三个辛形式的矩映射等同起来。所以这有点太快了，但我们没有太多时间，所以我只把结果列出来。如果你取曲率——正如我们在局部平凡化中讨论的，它是一个取值于代数的 2-形式——现在把它重写，不用实坐标 x1、x2、x3、x4，而用全纯坐标 z1、z2，那么曲率的自对偶部分

**[00:25:57–00:26:31]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

> of the curvature will organize into three components, which I can further organize into the, sometimes it's called the real component, and this is called the complex component. So being anti-self-dual, being an instanton, means that your curvature has these remarkable properties that it's, so F plus is equal to zero, means that F02, which is this guy,

会被组织成三个分量，我可以进一步把它们组织成……有时叫作实分量，而这个叫作复分量。所以反自对偶、是瞬子，意味着你的曲率具有这些了不起的性质：F 加等于零，意味着 F02，也就是这个东西，

**[00:26:38–00:28:09]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

> is equal to zero, and F11, which has a priori, well, there are four components of one-one type, so this notation means how many dzs and how many dz bars your two-form has, so this is the part which is proportional to the Kähler form, so maybe I should write it like that, so solving undisturbed duality equations is the same thing as doing this triple symplectic quotient and there is a theorem proven by Hitchin, Roček, Lindström, and Karlhede saying that this quotient space also has a hyperkähler structure so that means that it has a triplet of of symplectic forms

等于零，而 F11，它先验地有……嗯，1-1 型有四个分量，所以这个记号表示你的 2-形式里有多少个 dz 和多少个 dz 杠，所以这是与 Kähler 形式成比例的部分，也许我应该那样写。因此解反自对偶方程，等同于做这个三重辛商。有一个由 Hitchin、Roček、Lindström 和 Karlhede 证明的定理说，这个商空间也有超凯勒结构，这意味着它有一组三个辛形式

**[00:28:10–00:28:40]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

> and the triplet of complex structures such that they all come from one metric. So there is a metric and there is a triplet of complex structures, the same for J and K, and they are all compatible. And they are also covariantly constant. So in flat space, it was not needed, but for the general...

以及一组三个复结构，使得它们都来自同一个度规。所以有一个度规和一组三个复结构，对 J 和 K 也是一样，而且它们全都相容。它们还是协变常数的。所以在平坦空间里这不需要，但对一般的……

**[00:28:40–00:29:46]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

> Manifold is what we want to impose. We want to impose that the complex structures are covariantly constant. So in dimension 4, real dimension 4, being hyperkähler means that you are Einstein. So it means that your metric actually solves Einstein equations. So it means that your manifold is a Calabi-Yau 2. So this can only happen when your manifold has dimension which is divisible by 4. So R4 was the simplest case. The space of gauge fields is a kind of infinite dimensional case, but also, as we discussed many times, the space of gauge fields has a functional dimension 4 because the gauge field has four components. Now, these spaces, which we want to explore, they are finite dimensional when things are, well,

流形，是我们要施加的条件。我们要施加复结构是协变常数的条件。所以在 4 维，实维数为 4 时，超凯勒意味着你是 Einstein 的。也就是说你的度规实际上解 Einstein 方程。也就是说你的流形是 Calabi–Yau 2。所以这只有在你的流形维数能被 4 整除时才可能发生。R4 是最简单的情形。规范场空间是一种无穷维的情形，但也正如我们多次讨论的，规范场空间具有函数维数 4，因为规范场有四个分量。现在，我们想探索的这些空间，当事情……嗯，它们是有限维的。

**[00:29:48–00:30:30]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

> The boundary conditions are properly set. And so they will have dimension 4. Long and beautiful story about how people studied the spaces. I will have to cut many, many corners. So I will just explain to you what do we know about the space today for R4. And so today, so since R4 is non-compact, for this problem to be well-posed, we need to impose some boundary conditions. So we want to say that we want the gauge field to

边界条件被恰当地设定时。所以它们会有维数 4。关于人们如何研究这些空间，有一个漫长而美丽的故事。我不得不跳过很多很多细节。所以我只给你们解释今天我们对于 R4 上的这个空间知道些什么。那么今天，因为 R4 是非紧的，要让这个问题提得合适，我们需要施加一些边界条件。我们想说，我们希望规范场


## §3 无穷远处边界条件、瞬子数与扭量球

**[00:30:30–00:31:44]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

> approach, flat connection, so it means, so practically just means that, so it approaches a gauge field which has the form G inverse DG for some function defined, so this is different G, let me call it H, so DH, for some function defined in the neighborhood of infinity, and then this number K, then can be traced to the topological properties of this function H. So if I'm sitting on R4, so my observation point goes to infinity, then the neighborhood of infinity, especially if I look at it from the point of view of the one-point compactification, from S4 point of view, so there is a three-sphere, so let's say large sphere,

趋近……平坦联络，也就是说，实际上就是说，它趋近于一个具有 G 逆 DG 形式的规范场，其中函数定义在……这是另一个 G，让我把它叫作 H，即 DH，其中函数定义在无穷远附近。然后这个数 K 就可以追溯到函数 H 的拓扑性质。所以如果我坐在 R4 上，让我的观察点走向无穷远，那么无穷远附近，特别是如果我从一点紧化的观点、从 S4 的观点来看它，就有一个三维球面，比如说大球面，

**[00:31:49–00:32:18]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

> And so what I want, I want my gauge field approach, so as X goes to infinity, approach something which is essentially R-independent, and as far as the X-dependence is concerned, it has this form, so where H is essentially the map from the 3-sphere to the group.

所以我想要的是，我希望我的规范场趋近，当 X 走向无穷远时，趋近于某个本质上与 R 无关的东西，而就随 X 的依赖而言，它具有这种形式，其中 H 本质上是从三维球面到群的映射。

**[00:32:19–00:33:28]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

> and so the so as a map from a three sphere to the group it has a topological characterization so a class a class it realizes in the third homotopy group of the group G so I think so if you now imagine that G itself is a group SU so if G were SU(2)(2) topologically SU is a three sphere so SU(2) is actually the space of all those axes whose norm is equal to 1. So remember, we had this identity. So if R is equal to 1, that means that I'm sitting on a 3-sphere, but that means from the point of view of this matrix that it's a unitary matrix. And so if G is SU , then you just have a map of a 3-sphere into 3-sphere, and this map has a winding number. So it turns out that for the simple Lie groups, you can embed an SU(2) into G.

所以把它看作一个从三维球面到群的映射，它有拓扑刻画，即它在群 G 的第三同伦群中实现的一个类。所以我想，如果你现在想象 G 本身就是 SU 群，如果 G 是 SU(2)，拓扑上 SU(2) 是一个三维球面，SU(2) 实际上就是所有范数等于 1 的轴构成的空间。记得我们有这个恒等式。如果 R 等于 1，那意味着我坐在一个三维球面上，而从矩阵的角度看，这意味着它是一个酉矩阵。所以如果 G 是 SU，那么你就只是有一个从三维球面到三维球面的映射，而这个映射有绕数。结果表明，对于单李群，你可以把 SU(2) 嵌入 G。

**[00:33:28–00:34:36]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

> by some homomorphism and that will exhaust essentially topology relevant for this at this level so this group is Z and so this winding number of the map of three-sphere to SU(2) which is also three sphere generalizes to the to any simple group and can be computed as an integral of a three sphere of properly normalized 3-form, so this is a left-right invariant 3-form on the group, so trace here, it's, I mean you can always take a trace in adjoint representation, this is not the minimal normalization, for the SU(N) you can just take a trace in the n-dimensional representation, so that would be the way to measure this number.

通过某个同态，这在这个层面上基本上穷尽了相关的拓扑。这个群是 Z，所以从三维球面到 SU(2)（它也是三维球面）的映射的这个绕数，可以推广到任意单群，并且可以计算为三维球面上恰当归一化的 3-形式的积分。这是群上的左右不变 3-形式。这里的迹，我是说，你总是可以在伴随表示中取迹，这并不是最小归一化；对于 SU(N)，你可以在 n 维表示中取迹，那将是测量这个数的方式。

**[00:34:36–00:35:30]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

> So we're studying the space of connections whose asymptotics at infinity is fixed to have that particular winding number of the pure gauge which the gauge field approaches and so that becomes the label K in my notation. This number So remember I said that on R4, because R4 is contractible, every G bundle is trivial, it could be trivialized, but once we impose this condition, you can actually extend your bundle to the bundle over the one-point compactification over S4, and over S4, not every bundle is trivial. So then this winding number becomes precisely there.

所以我们研究的是这样一些联络构成的空间：它们在无穷远处的渐近行为被固定为具有规范场所趋近的纯规范的那个特定绕数，于是这就成为我记号里的标签 K。这个数……记得我说过，在 R4 上，因为 R4 可缩，每个 G-丛都是平凡的，可以被平凡化；但一旦我们施加这个条件，你实际上可以把你的丛延拓为一点紧化 S4 上的丛，而在 S4 上，并非每个丛都平凡。于是这个绕数就恰好变成那个东西。

**[00:35:30–00:36:04]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

> This pure gauge, this gauge of summation of infinity becomes precisely the transition function, the clutching function defining the bundle over S4. And so that's why this number will be the second Chern class of the extension of our bundle to the four-sphere. All right. Okay. So we have K and we have N in the gauge group. So what do we know about the space?

这个纯规范，这个无穷远处的规范变换，恰好变成过渡函数，即定义 S4 上丛的粘合函数。所以这就是为什么这个数将是我们丛延拓到四维球面上的第二陈类。好。行。那么我们有 K，规范群里还有 N。关于这个空间我们知道什么？

**[00:36:04–00:37:09]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

> So the construction which I will present is a distillation of the construction which was built by many people starting with I think Mikhailov and Shabat and Mikhailov and Zakharov representation of these equations, so this being zero means that if you only look on your connection in antiholomorphic directions of spacetime, then you see that the curvature in those directions vanishes. So it looks like some zero curvature equation. And it turns out that this can be extended to not just the antiholomorphic directions in one complex structure, but you can use the fact that you have this triplet of complex structures. In fact, we have the whole two sphere.

我将要展示的构造，是对许多人建立的构造的提炼，据我所知始于 Mikhailov 和 Shabat 以及 Mikhailov 和 Zakharov 对这些方程的表示。这个为零意味着，如果你只看联络在时空反全纯方向上的部分，你会发现那些方向上的曲率为零。所以它看起来像某个零曲率方程。结果表明，这不仅可以推广到一个复结构下的反全纯方向，还可以利用你有这组三个复结构这一事实。事实上，我们拥有整个二维球面。

**[00:37:09–00:37:55]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

> which is now called the twistor sphere. Mainly, if you have a triplet of numbers ABC which define the point on the unit sphere in three dimensions, then this combination of the operators I, J, and K will define the complex structure because of the relations which are erased. In fact, so you can deduce the relations from this requirement.

它现在被称为 twistor 球面。具体地说，如果你有一组三个数 ABC，它们定义了三维中单位球面上的点，那么算子 I、J、K 的这个组合将定义一个复结构，因为〔?〕的关系。实际上，你可以从这个要求推出这些关系。

**[00:37:55–00:38:35]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

> So you have the whole two sphere worth of complex structures representative of the, so representative, so let me fix complex number U, maybe non-zero complex, well, actually complex number U. So instead of the coordinates Z1 and Z2, I will now define some combination like Z1 plus U Z2 bar.

所以你拥有整个二维球面那么多的复结构，代表……代表……让我固定复数 U，也许是非零复数，嗯，其实就是复数 U。所以我不再用坐标 Z1 和 Z2，现在我要定义某个组合，比如 Z1 加 U Z2 杠。

**[00:38:36–00:39:21]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

> and Z2 minus U1, U inverse Z1 bar. So you can maybe normalize it. Well, let me not, let me stay within holomorphic parameterization. So this complex U is in one-to-one correspondence with maybe U and if you allow U to go to infinity. So U parameterizes the sphere of complex structures.

以及 Z2 减去 U 的逆乘以 Z1 杠。所以也许你可以归一化它。嗯，还是不了，我保持在全纯参数化里。所以这个复数 U 与……也许 U 一一对应，如果你允许 U 趋于无穷的话。所以 U 参数化了复结构构成的球面。

**[00:39:22–00:40:14]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

> And so if I call this Z1U, Z2U, then the claim is that the totality of these equations is equivalent to one equation, namely that the curvature in the directions Z1, U bar, Z2 bar vanishes for every U. And so this is the beginning of an integrability story, which led to the twistor program of Penrose.

所以如果我把这些叫作 Z1U、Z2U，那么断言是：这些方程的总和等价于一个方程，即曲率在 Z1、U 杠、Z2 杠方向上的分量对每个 U 都为零。所以这就是一个可积性故事的开始，它引出了 Penrose 的 twistor 纲领。

**[00:40:14–00:41:37]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

> and word, which led to the Atiyah–Drinfeld–Hitchin–Manin construction, which I'm going to present now. So the final construction is very simple. It's basically linear algebra. But it's nice to know there is some interesting algebraic geometry behind it and also some history. Yes. So rewrite this component of the curvature in terms of the some fixed complex structure and so this will eventually I mean I might be wrong with some coefficients but it's something like U FZ1 bar Z2 bar inverse sorry yeah maybe inverse plus FZ1 Z1 bar plus FZ2 Z2 bar plus U FZ1 Z2 so so the point is that

以及……它引出了 Atiyah–Drinfeld–Hitchin–Manin 构造，我现在就要讲这个构造。最终的构造非常简单。它基本上就是线性代数。但知道它背后有一些有趣的代数几何以及一些历史，是很好的。好。那么用某个固定的复结构重写曲率的这个分量，那么这最终会……我是说，某些系数我可能弄错，但大概是 U F_{Z1 杠 Z2 杠} 的逆——抱歉，对，也许是逆——加上 F_{Z1 Z1 杠} 加上 F_{Z2 Z2 杠} 加上 U F_{Z1 Z2}。所以要点是

**[00:41:38–00:42:34]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

> The 0-2 component of the curvature in the varying complex structure, if you expand it in this sphere, as you vary the point on the sphere, it will sweep a three-dimensional subspace, which is the space of all self-dual 2-forms. So roughly in organizing my coordinates into the running complex holomorphic coordinates, I use U and U inverse. So when you expand the curvature in powers of U, you'll see three structures, degree 1, degree minus 1, and degree 0. And the claim is that these are the three components which you have there, is the conjugate one, of course. So the construction which everything boils down to is the...

曲率在变化的复结构中的 0-2 分量，如果你在这个球面上展开它，随着你改变球面上的点，它会扫过一个三维子空间，也就是所有自对偶 2-形式构成的空间。所以粗略地说，把我的坐标组织成变化的复全纯坐标时，我用 U 和 U 的逆。所以当你把曲率按 U 的幂展开时，你会看到三种结构：次数 1、次数 -1 和次数 0。断言是，这些就是你那里有的三个分量，当然还有共轭的那一个。所以一切归结为的构造是……


## §4 ADHM 构造：四元组、方程与 U(K) 商

**[00:42:35–00:43:13]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

> study of linear operators acting between a couple of vector spaces. So we've, imagine, so we have, so we fixed numbers little k and n, and now I want to fix vector spaces. So fix, so these are complex vector spaces, and I will, so imagine that they have a Hermitian, Hermitian structure. So there is a Hermitian form on either of them.

研究作用在几个向量空间之间的线性算子。所以我们想象，我们有，我们固定数小 k 和 n，现在我要固定向量空间。固定……这些是复向量空间，我将……想象它们具有厄米结构。所以它们每个上面都有一个厄米形式。

**[00:43:14–00:43:48]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

> So the modern way of denoting things is that this k-space will be denoted with a circle, and the n-space will be denoted with a square. And now we start drawing arrows. There are different schools of how you draw arrows, what picture do you get, but that's basically what we want to study. So these are vector spaces, but our goal is to study operators. So there is an operator I.

现代的记号方式是，这个 k-空间用一个圆圈表示，n-空间用一个方块表示。现在我们开始画箭头。关于怎么画箭头、会得到什么图，有不同的流派，但这基本上就是我们想研究的东西。这些是向量空间，但我们的目标是研究算子。所以有一个算子 I。

**[00:43:48–00:44:42]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

> nothing to do with the complex structure I but unfortunately there are not so many letters so we are bound to have some redundancy so there are operators I and J which are just linear operators between the spaces and there are two operators which are called B1 and B2 well so they act so these are operators in K so there is some so in this way we can define kind of a finer dimensional model

这与复结构 I 没有关系，但不幸的是字母没那么多，所以我们难免有些重复。有算子 I 和 J，它们只是空间之间的线性算子；还有两个算子叫作 B1 和 B2，它们作用在……它们是 K 中的算子。所以有些……这样我们就能定义某种有限维模型

**[00:44:43–00:45:23]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

> of the space of gauge fields. So it's the space of quadruples, B1, B2, I, J, which is the cotangent bundle to the space of Hom, maybe from K to K plus N would be the most economical way of describing this space. It has complex dimension, so it's twice because of the cotangent bundle, K times (K+N).

它是规范场空间的……所以它是四元组 B1、B2、I、J 构成的空间，这是 Hom 空间的余切丛，也许从 K 到 K+N 是描述这个空间最经济的方式。它有复维数，因为是余切丛所以是两倍，K 乘以 (K+N)。

**[00:45:25–00:46:29]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

> So I and J are rectangular matrices of size K times N, and B1 and B2 are square matrices of the size K by K. So then Atiyah, Drinfeld, Hitchin, and Manin tell you you need to solve So not all operators are good, so we want to impose some constraints now. So these constraints organize into something similar to mu i and mu j and mu k. So I will write, this is going to be the commutator of V1 with V2 plus ij. So roughly speaking, what this sum is, you're trying to...

所以 I 和 J 是 K 乘 N 大小的矩形矩阵，B1 和 B2 是 K 乘 K 大小的方阵。那么 Atiyah、Drinfeld、Hitchin 和 Manin 告诉你需要解……不是所有算子都好，所以我们现在要施加一些约束。这些约束组织成类似于 mu i、mu j 和 mu k 的东西。我会写，这将是 V1 与 V2 的交换子加上 ij。所以粗略地说，这个和是什么，你是在试图……

**[00:46:29–00:47:00]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

> Explore all possible ways of getting from the space K following the arrows and coming back in just two steps. So one option is to enter, so leave K by J, you end up in N, then return by I. So this is this term, IJ. Another option is to leave by B2, return by B1, and the last option is leave by 1, return by B2.

探索所有从空间 K 出发沿着箭头走、并且只用两步就回来的可能方式。一种选择是，从 K 出发经 J 离开，你到达 N，然后经 I 回来。所以这就是 IJ 这一项。另一种选择是经 B2 离开、经 B1 回来，最后一种选择是经 B1 离开、经 B2 回来。

**[00:47:00–00:47:31]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

> For some reason, which of course is not justified just by the counting of paths, these routes are taken with the opposite signs. So if you like Pahammer symbols, maybe you can Pahammer contours. Sorry, not symbols. That might remind you of the Pahammer contour. But really, the reason to write things like that is that this is the Hamiltonian.

出于某种原因——当然仅仅靠路径计数是无法证明的——这些路径被取了相反的符号。所以如果你喜欢 Pochhammer 符号，也许你可以 Pochhammer 围道。抱歉，不是符号。那可能会让你想起 Pochhammer 围道。但真正那样写的原因是，这是哈密顿量。

**[00:47:40–00:49:02]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

> generating the action of the group GL(K) which is the natural symmetry of the space so it acts by sending B1, B2, I, J so G is just any invertible matrix acting in the k-space and so it's a Hamiltonian written with respect to the holomorphic symplectic form Omega J plus Omega K which is trace delta B1 delta B2 plus trace delta I delta J. So this commutator, the minus sign between B1, B2 and B2, B1 is because of the symplectic form here. So I chose some ordering who is 1, who is 2. So, okay, so what we want, we want to impose this condition and then we want...

生成群 GL(K) 的作用，这是这个空间天然的对称性，它通过把 B1、B2、I、J 变到……来作用。所以 G 就是作用在 k-空间中的任意可逆矩阵，因此这是关于全纯辛形式 Omega J 加 Omega K 写出的哈密顿量，也就是 trace delta B1 delta B2 加 trace delta I delta J。所以这个交换子，B1、B2 与 B2、B1 之间的负号，是因为这里的辛形式。所以我对谁是谁做了某种排序。那么，好，我们想要的是，我们想施加这个条件，然后我们想……

**[00:49:02–00:49:38]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

> either to divide by the action of the group GL(K), which is a complex group. And again, I'm cutting some corners. It's a bit trickier. So instead of dividing by that group, we impose one more condition, which uses the Hermitian form. In other words, uses the real symplectic form, Omega I, which is trace delta B1, delta B1 dagger, delta B2 dagger.

要么除以群 GL(K) 的作用，它是一个复群。我又在跳过一些细节。这稍微棘手一点。所以我们不除以那个群，而是再施加一个条件，它用到厄米形式。换句话说，用到实辛形式 Omega I，它等于 trace delta B1 delta B1 dagger、delta B2 dagger。

**[00:49:55–00:50:33]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

> So this form, omega i, is not invariant under the general linear transformations because I have here dagger, and dagger is not respected by this formula, but it is invariant under the subgroup of unitary operators. So they will preserve this form, and the action of this subgroup is generated by the real moment map, which is the final

所以这个形式 omega i 在一般线性变换下不变性不成立，因为这里有 dagger，而这个公式不保持 dagger，但它在酉算子子群下是不变的。所以它们会保持这个形式，而这个子群的作用由实矩映射生成，这就是最终的

**[00:50:39–00:51:37]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

> ADHM equation. So the claim of this gentleman is that by solving these equations up to the action of the group U(K), we'll get the moduli space of framed instantons, which is the same space except that we divide by the reduced version of the gauge group.

ADHM 方程。所以这位先生的断言是，把这些方程解到差一个群 U(K) 的作用，我们就得到带框架瞬子的模空间，它和那个空间一样，只不过我们除以规范群的约化版本。

**[00:51:38–00:52:54]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

> So these are the gauge transformations which approach one at infinity. So one reason why one should impose this condition that the gauge transformations when we use are trivial at infinity, approach the unity at infinity sufficiently fast, is the fact that we want to use the flat metric on on X in defining the metric on the space of gauge fields. And so for that, so if you have a gauge transformation which does not approach, which is not trivial to infinity, then the norm of the corresponding change of the gauge field will diverge. So we want to restrict that. So there is one trouble, problem with this. Of course, mathematicians are

所以这些是在无穷远处趋近于 1 的规范变换。我们应该施加这个条件——我们使用的规范变换在无穷远处平凡，足够快地趋近于单位元——的一个原因是，我们想在定义规范场空间上的度规时使用 X 上的平坦度规。为此，如果你有一个规范变换不趋近……在无穷远处不平凡，那么规范场相应变化的范数就会发散。所以我们想限制这一点。这有一个麻烦，一个问题。当然，数学家们

**[00:52:54–00:54:04]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

> more precise and so the statement is that not every point, not every solution to these equations this and this equals to zero actually corresponds to a non-singular instanton gauge field so one so you need to delete some bad solutions for example the zero matrices, so when everything is equal to zero, B and I and J equals to zero, obviously solves these equations, and so these are bad solutions, they don't correspond to non-singular gauge fields, so I forgot the proper term, let me just call it proper, so proper means trivial stabilizer, you see I'm going to divide by U(K), right, so I'm

更加精确，所以陈述是：并不是每个点，并不是这些方程——这个等于零、那个等于零——的每个解都真正对应一个非奇异的瞬子规范场。所以你需要删掉一些坏解，例如零矩阵：当一切都为零，B、I、J 等于零时，它显然解这些方程，所以这些是坏解，它们不对应非奇异的规范场。我忘了那个恰当术语，就让我把它叫作“恰当”吧，恰当的意思是稳定子平凡。你看，我要除以 U(K)，对吧，所以我

**[00:54:04–00:55:09]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

> dividing by those transformations, and I only want to keep those solutions of the ADHM equations, B1, B2, I, J, for which there is no, so the stabilizer is what preserves this, so G is an stabilizer if this is equal to B1, B2, I, and J, so stabilizer is 0 means stabilizer is equal to 1, identity, so this The solution which I quoted when b1 and b2 and i and j equal to 0 has a very large stabilizer. The whole group is a stabilizer of the solution, so it's not good. There are other solutions where, for example, if you take i and j equals to 0, then you can have solutions with b1, b2 non-zero. For example, when b1 and b2 are normal matrices,

除以那些变换，我只想保留 ADHM 方程的那些解 B1、B2、I、J，对它们没有……稳定子是保持这个东西不变的，所以如果 G 把 B1、B2、I、J 保持不变，G 就是稳定子。稳定子为 0 意味着稳定子等于 1，即单位元。我引用的当 b1、b2、i、j 都等于 0 时的那个解有一个非常大的稳定子。整个群都是这个解的稳定子，所以它不好。还有其他解，例如如果你取 i 和 j 等于 0，那么你可以有 b1、b2 非零的解。例如，当 b1 和 b2 是正规矩阵时，

**[00:55:09–00:55:33]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

> and which commute with each other, so they can be all simultaneously diagonalized. Then, so this will define an interesting locus in the space of solutions of this equation, but that locus will have a stabilizer, namely the group of diagonal matrices which commute with diagonal matrices. And so it's, again, not...

并且彼此对易，所以它们可以全部同时对角化。那么这将在该方程的解空间中定义一个有趣的轨迹，但这个轨迹会有一个稳定子，即与对角矩阵对易的对角矩阵构成的群。所以它同样，不是……

**[00:55:35–00:56:15]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

> So again, we're supposed not to take those. So it means that the proper space is obtained by solving equations and then deleting some bad solutions and then taking the quotient. And so that's the moduli space of solutions of anti-self-duality equations. And this is, in principle, what the path integral we were discussing localizes onto.

所以同样，我们不应该取那些。这意味着恰当的空间是这样得到的：解方程，然后删掉一些坏解，然后取商。这就是反自对偶方程解的空间。原则上，这就是我们讨论的路径积分局域化到的东西。

**[00:56:16–00:57:40]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

> the integral over all fields A, Psi, Chi, Eta, Sigma, Sigma bar, e to the minus S, with gauge fixing, understood, and so this will become the sum over the instanton charges, some parameter, so some version of the, so remember this S, So the action we had was a sum of two terms. So there was an integral of a four observable constructed out of the quadratic Casimir and something Q-exact. So the Q-exact part we play with, so the answer does not depend on the details on the parameters hidden inside the Q-exact part, but the four observable

对所有场 A、Psi、Chi、Eta、Sigma、Sigma 杠的积分，e 的负 S 次方，规范固定已经默认，于是这将变成对瞬子荷的求和，某个参数，某种版本的……记得这个 S，我们有的作用是两项之和。有一项是对一个由二次 Casimir 构造的〔?〕可观测量积分，加上某个 Q-恰当的东西。所以 Q-恰当部分我们可以随便动，答案不依赖于隐藏在 Q-恰当部分里的参数的细节，但那个〔?〕可观测量


## §5 瞬子展开、单圈行列式与重整化标度

**[00:57:40–00:58:50]** §5 瞬子展开、单圈行列式与重整化标度 · 构造

> persists, and so what it will give us, it will give us some expression which, if I normalize things properly, will be e to the 2 pi i τ_0 k, where τ_0 was the parameter of the ultraviolet Lagrangian, the complexified gauge coupling, and then there is an integral over the, over these moduli spaces which we just described, so it's a framed moduli space which inherits. So there are two things which come with this evaluation. So remember I said that when I play with the parameters of psi, so one of the parameters was e_0 squared. So when I send this parameter e_0 to 0, the measure was highly peaked near the locus of anti-self-dual connections.

保留下来。于是它会给我们一个表达式，如果我把东西归一化好，就是 e 的 2πi τ_0 k 次方，其中 τ_0 是紫外拉格朗日量的参数，即复化规范耦合。然后还有一个对这些模空间——我们刚才描述的那些——上的积分，所以它是一个带框架的模空间，它继承……所以这个赋值附带两样东西。记得我说过，当我调节 psi 的参数时，其中一个参数是 e_0 的平方。所以当我把这个参数 e_0 送到 0 时，测度高度集中在反自对偶联络的轨迹附近。

**[00:58:50–00:59:25]** §5 瞬子展开、单圈行列式与重整化标度 · 构造

> Well, there is still an integral over the kind of fluctuations around this locus. So this is the moduli space of instantons, but there are also fluctuations. And so the fact that I could take the limit where this coupling constant goes to zero without changing the answer still leaves us with some one-loop contributions.

嗯，仍然有一个关于这个轨迹周围某种涨落的积分。所以这是瞬子模空间，但还有涨落。所以我能够取这个耦合常数趋于零的极限而不改变答案，这一事实仍然给我们留下一些单圈贡献。

**[00:59:27–00:59:59]** §5 瞬子展开、单圈行列式与重整化标度 · 构造

> So they, formally speaking, they're independent of the coupling, so that's why we cannot rule them out. And because of the problem is still infinite dimensional, in principle, there is some regularization to be done. So there is some divergence, actually, coming from the fact that, well, we're dealing with infinite dimensional integrals, and this divergence is regularized. So if we're doing...

所以它们，形式上来说，与耦合无关，这就是为什么我们不能把它们排除掉。而且因为这个问题仍然是无穷维的，原则上需要做一些正则化。实际上有一些发散，来自我们处理的是无穷维积分这一事实，而这个发散会被正则化。所以如果我们在做……

**[00:59:59–01:01:11]** §5 瞬子展开、单圈行列式与重整化标度 · 构造

> things in the N=2 super Yang-Mills. This divergence will lead to the renormalization of the parameter τ_0, which I put in the original Lagrangian by the powers of the ultraviolet cutoff parameter, which comes from evaluating this integral. And the result is that, so for pure N=2 super Yang-Mills, The power of the ultraviolet cutoff will be not, well, it will be a specific number, which depends on the gauge group, which for SU(N) will be 2N. And so then, the more or less standard renormalization procedure tells us that we need to adjust this bare parameter tau in such a way that as we remove the cutoff, this combination of the cutoff and the bare coupling remain constant.

N=2 超 Yang–Mills 理论中的事情。这个发散将导致参数 τ_0 的重整化，这个参数是我放入原拉格朗日量的，重整化通过紫外截断参数的幂次进行，而这些幂次来自计算这个积分。结果是，对于纯 N=2 超 Yang–Mills，紫外截断的幂次将不是……嗯，它将是一个具体数，依赖于规范群，对 SU(N) 将是 2N。于是，或多或少标准的重整化程序告诉我们，我们需要调整这个裸参数 tau，使得当我们去掉截断时，截断与裸耦合的这个组合保持常数。

**[01:01:11–01:02:17]** §5 瞬子展开、单圈行列式与重整化标度 · 构造

> remain finite. And so this defines the actual parameter of the theory, the infrared scale, which conventionally is called lambda, so lambda has dimension of mass. So this discussion can be made maybe more rigorous and at least nicer looking if instead of the pure N=2 theory, which is, as gauge theory is asymptotically free, I start with an N=4 theory which has a vanishing beta function for the gauge coupling in the ultraviolet. So if I start with N=2 theory, sorry, with N=4 theory or N=2 theory with additional matter, then

保持有限。于是这就定义了理论的实际参数，红外标度，习惯上称为 lambda，所以 lambda 具有质量的量纲。那么，如果我不从纯的 N=2 理论出发——它作为规范理论是渐近自由的——而是从一个 N=4 理论出发，这个理论的规范耦合在紫外有消失的 beta 函数，那么这个讨论也许可以变得更严格，至少看起来更漂亮。所以如果我从 N=2 理论出发，抱歉，从 N=4 理论出发，或者从带额外物质的 N=2 理论出发，那么

**[01:02:17–01:03:16]** §5 瞬子展开、单圈行列式与重整化标度 · 构造

> Those fluctuations, the determinants, the computation of the determinants of fluctuations will have no cut-off dependence. It will give rise to finite contribution and then this effective mass scale of the N=2 theory will be generated by playing with the well-defined parameters of the perturbation from N=4 theory down to N=2, like mass terms or Yeah, mass terms and the gauge couplings. But at this point, so let's just trust me, so this is what the whole mystery of quantum field theory will essentially combine to, just one scale which multiplies the contributions of different instanton charges. The only interesting fact is that this scale

那些涨落，行列式，涨落行列式的计算将不会有截断依赖。它会给出有限的贡献，然后 N=2 理论的有效质量标度将通过调节从 N=4 理论微扰到 N=2 理论的良定义参数来产生，比如质量项，或者，对，质量项和规范耦合。但在这一点上，那么姑且相信我，这就是整个量子场论的谜团本质上会归结为的东西：就一个标度，它乘上不同瞬子数的贡献。唯一有趣的事实是这个标度

**[01:03:16–01:04:40]** §5 瞬子展开、单圈行列式与重整化标度 · 构造

> So the degree, the power of the scale depends on the instanton charge. And this number is nothing but the dimension of the space. Sorry, probably I want to have 4K here. No, 2K, sorry. Yeah, that's right. This is the complex dimension of the space. So remember, A had dimension 2K times K plus N. So I've imposed 3 times K squared real equations, and I'm dividing by the K square real dimensional group, so this is in complex units, this is 2K times K plus N minus one half 3K squared plus K squared, so this counting, so what this says is that I have a power of cutoff for every complex dimension

所以该标度的次数，幂次，依赖于瞬子数。而这个数不是别的，正是空间的维数。抱歉，这里我大概想要 4K。不，2K，抱歉。对，没错。这是空间的复维数。记得，A 的维数是 2K 乘以 K 加 N。所以我施加了 3 乘以 K 平方个实方程，并且我除以 K 平方维的实群，所以按复单位来算，这就是 2K 乘以 K 加 N 减去二分之一乘 3K 平方加 K 平方，所以这样计数，所以这说明我对每个复维数都有一个截断的幂次

**[01:04:40–01:05:11]** §5 瞬子展开、单圈行列式与重整化标度 · 构造

> of this moduli space. So in some sense, this cutoff contribution or this effective scale contribution comes from the comparing the normalizations of the zero modes on the moduli space and the original normalizations of the field modes in my path integral using the metric which I start with. Okay, but now what is it that we integrate over this frame moduli space of instantons?

这个模空间的。所以在某种意义上，这个截断贡献或者说这个有效标度贡献来自比较模空间上零模的归一化和我路径积分中场模的原始归一化，用的是我出发时所用的度规。好，但现在我们在这个带框架的瞬子模空间上积分的是什么？


## §6 等变微分形式、等变上同调与局域化测度

**[01:05:11–01:06:06]** §6 等变微分形式、等变上同调与局域化测度 · 定义

> it is an untrivial differential form which we in principle can extract from the action which I wrote and I will write it for you now in the following way so D so I need to explain two ingredients what is this letter D and what is this lambda so D is equivariant

它是一个非平凡的微分形式，原则上我们可以从我写下的作用量中提取出来，现在我就按下面的方式写给你们，就是 D，所以我需要解释两个要素：字母 D 是什么，lambda 是什么。那么 D 是等变的

**[01:06:11–01:06:50]** §6 等变微分形式、等变上同调与局域化测度 · 定义

> de Rham differential. So it's a covariant respect to certain symmetry group. So what is the symmetry group? It's the copy of the gauge group, just finite dimensional group, acting on my space M. So G, which is U(N), in fact, SU(N), acts. Why does it act? Well, because, see, my space was defined in terms of the operators acting between vector spaces.

de Rham 微分。所以它关于某个对称群是协变的。那么这个对称群是什么？它是规范群的一份拷贝，一个有限维群，作用在我的空间 M 上。所以 G 作用，它是 U(N)，实际上是 SU(N)。它为什么作用？嗯，因为你看，我的空间是用作用在向量空间之间的算子来定义的。

**[01:06:50–01:07:36]** §6 等变微分形式、等变上同调与局域化测度 · 定义

> and I use the symmetry of one vector space to define my space so I perform some quotient with respect to it but that space I put in square because I didn't want to quotient by the symmetry acting on that node but it still acts and so and so this so my equations the equations which I'm solving are invariant under the under those transformations so they generate some non-trivial

我利用一个向量空间的对称性来定义我的空间，所以我对它做了某个商，但那个空间我放在方括号里，因为我不想对作用在那个节点上的对称性取商，但它仍然作用，所以所以这个，所以我解的方程在这些变换下是不变的，所以它们生成某种非平凡的

**[01:07:37–01:08:45]** §6 等变微分形式、等变上同调与局域化测度 · 定义

> Now if you have a space with a group action, remember we had this, so we have the operator D which acts on the space of differential forms, and we also have the operator of contraction with the vector field for every vector field, but now Since I have a group action, so I have the vector field for every element of the Lie algebra, so I could try to combine them into a linear combination. Of course, it will depend on xi, so now I will explain how to make this xi dependence meaningful. But before I do that, so let's just explore what this operator does.

现在，如果你有一个带群作用的空间，记得我们有过这个，所以我们有作用在微分形式空间上的算子 D，我们还有对每个向量场与向量场缩并的算子，但现在，由于我有一个群作用，所以我对李代数的每个元素都有对应的向量场，于是我可以试着把它们组合成一个线性组合。当然，它会依赖于 xi，所以现在我要解释如何让这个 xi 依赖变得有意义。但在此之前，就让我们先看看这个算子会做什么。

**[01:08:45–01:09:59]** §6 等变微分形式、等变上同调与局域化测度 · 定义

> It does something crazy to the degree of the differential forms it acts on because this guy raises the degree, this guy lowers the degree, but at least it changes the parity, so both terms have the same parity, and then it doesn't square to zero. Square is the Lie derivative with respect to V sub xi. So there is a way to fix both issues by changing the space on which this operator acts so let's be a little bit more abstract for just one blackboard so go back to the general case of the manifold and the G action so we have a homomorphism from the Lie algebra to vector fields so what we want to do, we want to define now a new space which will be called the space of equivariant

它把它作用的微分形式的次数弄得很古怪，因为这个家伙提升次数，这个家伙降低次数，但至少它改变奇偶性，所以两项奇偶性相同，然后它的平方不为零。平方是关于 V sub xi 的李导数。所以有一种办法可以通过改变这个算子作用的空间来修正这两个问题，那么我们就稍微抽象一点，用一块黑板的时间，回到流形和 G 作用的普遍情形，所以我们有一个从李代数到向量场的同态，那么我们要做什么呢，我们现在想定义一个新的空间，它被称为等变的

**[01:10:00–01:10:38]** §6 等变微分形式、等变上同调与局域化测度 · 定义

> G-equivariant differential forms. So this will be the functions on the Lie algebra valued in differential forms which are G-equivariant. So the group G acts here in the adjoint representation. It acts here by pullbacks. And so I want to look at all functions, so all maps from the Lie algebra.

G-等变微分形式的空间。所以这将是李代数上的、取值于微分形式的函数，并且是 G-等变的。群 G 在这里按伴随表示作用。它在这里通过拉回作用。所以我想看所有函数，也就是从李代数出发的所有映射。

**[01:10:38–01:11:28]** §6 等变微分形式、等变上同调与局域化测度 · 定义

> the space of differential forms which commute with the group action. So the objects here are the functions on the Lie algebra so that for every element of the Lie algebra you have an ordinary differential form and the requirement is that if I apply my adjoint transformation to my Lie algebra element this is the same thing as to apply pullback with respect to the group element

到微分形式空间的映射，它们与群作用对易。所以这里的对象是李代数上的函数，使得对李代数的每个元素你有一个普通的微分形式，而要求是：如果我对我的李代数元素施加伴随变换，这等同于用相应的群元素做拉回。

**[01:11:28–01:13:00]** §6 等变微分形式、等变上同调与局域化测度 · 定义

> So take a pullback of the differential form on M. In other words, if you remember the identification of the space of differential forms with functions on the super manifold ΠTM, then this is just the space of the functions on ΠTM cross the Lie algebra divided by the group. So in other words, this is the space of G invariant functions on this product supermanifold. So this is a finite dimensional model for something that topologists study, which is the ordinary differential forms on the product of the manifold times the total space of a classifying bundle, but we don't need that, so it's too international. Okay, so now on that space, my operation D becomes more meaningful if I, sorry, if I extend the grading. So now I want to define the grading on that space.

所以取 M 上微分形式的拉回。换句话说，如果你记得微分形式空间与超流形 ΠTM 上函数空间的等同，那么这就只是 ΠTM 与李代数的乘积上函数空间除以群。换句话说，这是这个乘积超流形上 G-不变函数的空间。所以这是拓扑学家研究的某个东西的有限维模型，也就是流形与分类丛全空间的乘积上的普通微分形式，但我们不需要那个，那样太国际了〔?〕。好，那么现在在那个空间上，我的操作 D 如果——抱歉——如果我扩张分次，就变得更有意义。所以现在我想定义那个空间上的分次。

**[01:13:00–01:14:00]** §6 等变微分形式、等变上同调与局域化测度 · 定义

> So you want action. So the grading will be now a combination of the action on G by scaling and the usual degree of the form on M. So it's a sum. So the rule is that the dependence on G is worth twice as much as degree on M. So let me give you an example. So let's take as an example.

所以你要作用。那么现在分次将是 G 上通过缩放的作用与 M 上形式的通常次数的组合。所以它是一个和。规则是：对 G 的依赖的权是 M 上次数的两倍。让我给你们举个例子。那么让我们取一个例子。

**[01:14:00–01:14:45]** §6 等变微分形式、等变上同调与局域化测度 · 定义

> the group U(1) and as a space let's take R^2 with coordinates x and y and so that's U(1) acting by just usual rotation so dx dy is U(1) invariant thank you yes so it is U(1) invariant therefore it belongs to this space xi so xi is the linear function

群 U(1)，作为空间我们取带坐标 x 和 y 的 R^2，那么这是 U(1) 按通常的旋转来作用，所以 dx dy 是 U(1) 不变的，谢谢，对，所以它是 U(1) 不变的，因此它属于这个空间；xi，那么 xi 是线性函数

**[01:14:51–01:15:24]** §6 等变微分形式、等变上同调与局域化测度 · 定义

> on the Lie algebra of U is adjoint invariant, well because the adjoint action is trivial, the group is abelian, so it's also, so they are both equivariant forms of degree 2, so this is because it's an ordinary 2 form, and this is because it's a linear function, so linear function is worth 2 degrees, the quadratic function will be worth 4 degrees.

在 U 的李代数上的 xi 是伴随不变的，嗯，因为伴随作用是平凡的，群是阿贝尔的，所以它也是，所以它们都是次数 2 的等变形式，这是因为它是普通的 2-形式，而这个是因为它是线性函数，所以线性函数值 2 次，二次函数值 4 次。

**[01:15:29–01:16:34]** §6 等变微分形式、等变上同调与局域化测度 · 定义

> So now D is understood as follows. So D acting on alpha evaluated on the Lie algebra element xi is the ordinary D applied to the evaluation of alpha on xi, is an ordinary differential form, plus the contraction of V corresponding to xi with alpha evaluated on xi. So now both terms raise the degree by one because this just raises the differential form degree and this term lowers the differential form degree by one because it's a contraction but there is an extra power of xi coming from V which is worth two so that's why so that's why this operator raises degree by one and so it has a chance of being the analog of Dirac differential now what about the square so the square is the Lie derivative with respect to xi

所以现在 D 可以这样理解。D 作用在 alpha 上并在李代数元素 xi 处取值，等于普通的 D 作用在 alpha 在 xi 处的取值上，那是一个普通的微分形式，再加上与 xi 对应的 V 与 alpha 在 xi 处取值的缩并。所以现在两项都把次数提升一，因为这个只是提升微分形式次数，而这一项把微分形式次数降低一，因为它是缩并，但来自 V 有一个额外的 xi 幂次，它值 2，所以这就是为什么这个算子把次数提升一，因此它有机会成为 Dirac 微分的类似物。那么平方呢？平方是关于 xi 的李导数

**[01:16:34–01:17:14]** §6 等变微分形式、等变上同调与局域化测度 · 定义

> But because of this condition, if you look at the infinitesimal version of this condition, you will see that actually the Lie derivative with respect to V with xi as a parameter annihilates every alpha of xi. So if you take Lie derivative with respect to another Lie algebra element, this is not zero, but the same xi gives you zero, therefore d squares to zero.

但由于这个条件，如果你看这个条件的无穷小版本，你会看到实际上以 xi 为参数关于 V 的李导数湮灭每一个 xi 处的 alpha。所以如果你关于另一个李代数元素取李导数，这不为零，但同一个 xi 给出零，因此 d 的平方为零。

**[01:17:21–01:18:01]** §6 等变微分形式、等变上同调与局域化测度 · 定义

> and so one can define the new version of cohomology theory so the so-called equivariant cohomology and that's an interesting extension of the ordinary cohomology which in the case where the group G acts on the manifold freely so without stabilizers will just compute for you the cohomology of the quotient space but if the group action is not free then it gives you more information

于是人们可以定义新版本的上同调理论，即所谓的等变上同调，它是普通上同调的一个有趣扩展：在群 G 自由作用在流形上的情形，也就是没有稳定子，它只会给你算出商空间的上同调，但如果群作用不是自由的，那么它给你更多信息

**[01:18:03–01:18:57]** §6 等变微分形式、等变上同调与局域化测度 · 定义

> So you can ask, where does this come from? Okay, yeah, sorry, I should say what is lambda. So what is lambda? Remember that this moduli space MKN came with a dowry, came with a metric, comes with metric, which in the original presentation came from this flat metric on the space of gauge fields, then there was restriction and quotient.

所以你可以问，这是从哪里来的？好，对，抱歉，我应该说说 lambda 是什么。那么 lambda 是什么？记得这个模空间 MKN 自带一份嫁妆，自带度规，带有度规，在最初的表述中它来自规范场空间上的这个平坦度规，然后有约束和取商。

**[01:18:57–01:20:05]** §6 等变微分形式、等变上同调与局域化测度 · 定义

> it turns out remarkably that the same metric you can get by starting with the flat metric on the space of matrices and also restrict and take a quotient so it is closer to you know to being computable but still rather complicated in general but nevertheless it exists and so given the metric and the group action you can define 1 form, which is almost a connection form, but it is not quite. So let me fix an element of the Lie algebra of the group U(N), which I will call sigma bar, for the reason which will be clear later. I'd call it A bar, actually. And from now on, I will assume, I will call psi, from psi I will go to the parameter A, also in the Lie algebra of U(N), change of notation.

结果很妙的是，同样的度规也可以通过从矩阵空间上的平坦度规出发，同样做约束和取商来得到，所以它更接近于，你知道，可计算，但一般而言仍然相当复杂，不过它确实存在。所以给定度规和群作用，你可以定义一个 1-形式，它几乎是一个联络形式，但不完全是。那么让我固定群 U(N) 的李代数中的一个元素，我把它叫做 sigma bar，原因后面会清楚。其实我把它叫做 A bar。从现在起，我会假设——我把它叫做 psi，从 psi 我会过渡到参数 A，它也在 U(N) 的李代数中，记号改变。

**[01:20:13–01:20:42]** §6 等变微分形式、等变上同调与局域化测度 · 定义

> So my D differential is the usual de Rham plus the contraction with the vector field generated by the parameter A in the Lie algebra of U(N). And lambda is the one form which is obtained by taking the metric, substituting into the metric the vector field corresponding to the parameter A bar to different from A. So this is the metric G on the moduli space.

所以我的 D 微分是通常的 de Rham 微分加上与 U(N) 李代数中参数 A 所生成向量场的缩并。而 lambda 是这样一个 1-形式：取度规，把对应于参数 A bar——不同于 A——的向量场代入度规中得到。所以这是模空间上的度规 G。

**[01:20:44–01:21:21]** §6 等变微分形式、等变上同调与局域化测度 · 定义

> and so this lambda for given a bar is just the one form on the moduli space just differential one form remember when we were discussing the principal bundles so principal bundles are manifolds where the group acts freely and on principal bundles we are looking for connection forms so connection forms was a one form varied in the Lie algebra such that the contraction of the vector field generating the group action

所以对于给定的 A bar，这个 lambda 就只是模空间上的一个 1-形式，只是一个微分 1-形式，记得我们讨论主丛的时候，主丛是群自由作用的流形，而在主丛上我们寻找联络形式，联络形式是一个取值于李代数的 1-形式，使得对生成群作用的向量场做缩并

**[01:21:21–01:22:23]** §6 等变微分形式、等变上同调与局域化测度 · 定义

> returns the Lie algebra with the connection form returns the Lie algebra element this vector will correspond to well this one form lambda is close to that but it's not quite because it's not normalized in this way so lambda can be called the pre-connection so in order to qualify for so sometimes you can produce connection out of the pre-connection if the If the group action is free, so then you can normalize this one from lambda by dividing it by the multiplying by the metric, induced metric, so that will give you a connection. But that will be singular if the vector fields have zero somewhere. So this is well defined in general situation. And this is what we find when we do the careful analysis

会返回李代数元素，也就是带有联络形式时它返回李代数元素，这个向量将对应于，嗯，这个 1-形式 lambda 很接近它，但不完全是，因为它没有按这种方式归一化，所以 lambda 可以被称为预联络。那么为了有资格，嗯，有时你可以从预联络产生联络，如果——如果群作用是自由的，那么你可以通过除以它、乘以度规，诱导度规来归一化这个 lambda 1-形式，那样就会给你一个联络。但如果向量场在某处有零点，那就会奇异。所以在一般情形下这是良定义的。这就是我们做仔细分析时发现的

**[01:22:23–01:23:42]** §6 等变微分形式、等变上同调与局域化测度 · 定义

> of this action expanded around the instanton configuration. So now what is this exponential of d? So d is applied to lambda, gives me an equivariant form of degree 2, but as a differential form, it is actually a homogeneous object. So d lambda, so it is the usual d, which is a 2 form, plus now a function, which is the metric norm, metric scalar product of the vector field VA with the vector field VA bar. So this is a function, and this is the two-form. So this exponential is essentially e to the minus the norm squared of the vector field times the two-form raised to the maximal power, which is 2 times KN.

对这个作用在瞬子位形附近展开。那么现在这个 d 的指数是什么？d 作用在 lambda 上，给我一个次数 2 的等变形式，但作为微分形式，它实际上是一个齐次对象。所以 d lambda，它就是通常的 d，是一个 2-形式，再加上现在一个函数，它是度规范数，向量场 VA 与向量场 VA bar 的度规标量积。所以这是一个函数，而这是一个 2-形式。所以这个指数本质上是 e 的负的向量场范数平方次方，乘以这个 2-形式的最高次幂，也就是 2 乘以 KN 次幂。

**[01:23:42–01:24:18]** §6 等变微分形式、等变上同调与局域化测度 · 定义

> And so this is power, it's the same power as the power of the infrared scale or the ultraviolet cutoff. So you can kind of guess that this power of cutoff came from the normalization of this two-form lambda. Okay, so this starts looking like something which can be now analyzed maybe in using five-dimensional mathematics.

所以这个幂次，它与红外标度或者紫外截断的幂次相同。所以你可以大致猜到，这个截断的幂次来自这个 2-形式 lambda 的归一化。好，所以这开始看起来像是某种现在也许可以用五维数学来分析的东西。

**[01:24:18–01:24:52]** §6 等变微分形式、等变上同调与局域化测度 · 定义

> because it's a five-dimensional space, it's a usual differential form, we just need to integrate, compute the integral. And one nice thing is that we have two parameters, this integral depends on A and A bar, but the structure of the, so there is a differential here, actually shows that if I vary A bar, at least if I vary A bar without spoiling the convergence of this integral,

因为它是一个五维空间，它是一个通常的微分形式，我们只需要积分，计算这个积分。而一个美妙之处是我们有两个参数，这个积分依赖于 A 和 A bar，但这结构，所以这里有一个微分，实际上表明如果我改变 A bar，至少如果我在不破坏这个积分收敛性的情况下改变 A bar，

**[01:24:52–01:25:20]** §6 等变微分形式、等变上同调与局域化测度 · 定义

> The answer doesn't change. So this answer should be holomorphic, or maybe meromorphic, but at least it's analytic in A. Depends on A, but does not depend on A bar. So A enters the structure of the differential, A bar is just an auxiliary parameter which enters the structure of the stress net lambda, depends on A bar of this one form.

答案不变。所以这个答案应该是全纯的，或者也许是亚纯的，但至少它关于 A 是解析的。它依赖于 A，但不依赖于 A bar。所以 A 进入微分的结构，A bar 只是一个辅助参数，它进入〔?〕lambda 的结构，这个 1-形式依赖于 A bar。


## §7 无穷远不动点、Uhlenbeck 与 Gieseker–Nakajima 紧化

**[01:25:20–01:25:49]** §7 无穷远不动点、Uhlenbeck 与 Gieseker–Nakajima 紧化 · 定理

> So this is like a five dimensional analog of this general, of this infinite dimensional construction when there was this operator Q and something called gauge fermion. So it is needed to make things well defined, but the details of that are not that important, as long as things are convergent. So you can try to ask, okay, what will happen if I send a bar to infinity? Then again, I might expect the same localization.

所以这像是这个一般的、这个无穷维构造的五维类似物，当时有算子 Q 和某种叫做规范费米子的东西。所以为了让事情良定义它是需要的，但那些细节不那么重要，只要东西收敛就行。所以你可以试着问，好，如果我把 A bar 送到无穷大会发生什么？那么我可能同样期望得到同样的局域化。

**[01:25:49–01:26:52]** §7 无穷远不动点、Uhlenbeck 与 Gieseker–Nakajima 紧化 · 定理

> as we had before, but now it's localization on this five-dimensional space. So maybe I will further simplify my life by exploring where this measure will be picked at. And so this measure will be picked at the fixed points of this global symmetry action. But these fixed points are precisely outside my moduli space because you see what what does it mean to be fixed point it means roughly speaking that if I rotate i and j by h this guy is equivalent up to the transformations we are dividing by so well you can guess that basically it will amount to i and j being zero

像我们之前得到的，但现在是在这个五维空间上的局域化。所以也许我会通过探究这个测度会集中在什么地方来进一步简化我的生活。于是这个测度会集中在这个整体对称作用的不动点上。但这些不动点恰恰在我的模空间之外，因为你看，成为不动点意味着什么？粗略地说，意味着如果我按 h 旋转 i 和 j，这个家伙在我们所除掉的变换意义下是等价的，所以嗯，你可以猜到，这基本上归结为 i 和 j 为零

**[01:26:53–01:27:58]** §7 无穷远不动点、Uhlenbeck 与 Gieseker–Nakajima 紧化 · 定理

> which is exactly what we had to delete from the moduli space according per ADHM instruction so it's a so it's an interesting situation where you have an integral over some space the space is non-compact so there is a corner or the apex of a cone so you can see it's a kind of a conical space there is a group action so this is my my group action and The fixed point or fixed points, plural, are at infinity, so somewhere outside the actual space. So the measure of integration is kind of picked near these points which are not in our moduli space. So it's very tempting to add them and so to say that, okay, let's just forget about what

这正是根据 ADHM 构造的指令我们不得不从模空间中删掉的东西，所以这是一个有趣的情形：你有一个在某个空间上的积分，这个空间是非紧的，所以有一个角，或者锥的顶点，所以你可以看出它是一种锥形空间，有一个群作用，所以这是我的群作用，而不动点，或者说不动点们，在无穷远处，所以在实际空间之外的某个地方。所以这个积分测度有点集中在这些不在我们模空间中的点附近。所以很诱人把它们加进来，然后说，好，让我们忘记

**[01:27:58–01:28:32]** §7 无穷远不动点、Uhlenbeck 与 Gieseker–Nakajima 紧化 · 定理

> Wise man told us, let's just take all solutions of those equations and integrate this form over this whole space of solutions. And in fact, there were wise people, men and women, who said that, well, there is actually some meaning to relaxing this condition and adding extra points to the moduli space. And this actually can be done on any form manifold.

智者告诉我们的，让我们就直接取那些方程的所有解，并在这个形式的整个解空间上积分。事实上，有智慧的人们，男男女女，说过，嗯，放宽这个条件并往模空间里添加额外的点，其实是有某种意义的。而这实际上可以在任何〔?〕流形上做。

**[01:28:33–01:29:35]** §7 无穷远不动点、Uhlenbeck 与 Gieseker–Nakajima 紧化 · 定理

> And nowadays this goes under the name of Uhlenbeck compactification. And so what it does, it does, it adds, defines the moduli space MKN. So X is just R4 in our case. So it just means that take all solutions of moment map equations and divide by the action of the group U(K). So forget about this proper, proper condition.

如今这被称为 Uhlenbeck 紧化。那么它做的是，它做的是，它添加，定义模空间 MKN。所以在我们这里 X 就是 R4。所以它只是意味着取矩映射方程的所有解，再除以群 U(K) 的作用。所以忘掉这个 proper，proper 条件。

**[01:29:35–01:29:57]** §7 无穷远不动点、Uhlenbeck 与 Gieseker–Nakajima 紧化 · 定理

> Physically, what it means is that a sequence of instanton solutions may construct a sequence of instanton solutions for which the density of action density

物理上，它的意思是，一列瞬子解可以构造出一列瞬子解，使得作用量密度的密度〔?〕

**[01:30:03–01:31:27]** §7 无穷远不动点、Uhlenbeck 与 Gieseker–Nakajima 紧化 · 定理

> will converge to a delta function, or maybe to a collection of delta functions. And so the Uhlenbeck's theorem says that you can perform local gauge transformations around those points so that the gauge field outside will converge to a smooth gauge field of a lower instanton charge. And so there is a meaning in which, so you can adjoin such configurations which remember about the positions of those delta functions to the moduli space and so this is what you will get. So the result is that our integral will be localized to the vicinity of this, the lowest dimension stratum which consists of the point-like instantons only, so these are the, so this should be the integral over the

会收敛到一个 delta 函数，或者也许收敛到一族 delta 函数。也就是 Uhlenbeck 定理说，你可以围绕这些点做局部规范变换，使得外部的规范场收敛到一个具有更低瞬子数的光滑规范场。所以有某种意义下，你可以把这种记住那些 delta 函数位置的位形添进模空间，于是这就是你会得到的。所以结果是，我们的积分会局域在这个最低维层的附近，这个层只由点状瞬子组成，所以这些是，所以这应该是在……上的积分

**[01:31:27–01:32:40]** §7 无穷远不动点、Uhlenbeck 与 Gieseker–Nakajima 紧化 · 定理

> case symmetric power of R4 of some determinants of something. Unfortunately, this is not a reliable formula because the neighborhood of this strut, so this is not a smooth locus. So first of all, this space is not smooth. It has singularities. And the neighborhood of this locus is not smooth. So you cannot linearize the the group action and to reduce everything to determinants which would be the one loop computation and so this is why I invented the trick which uses yet another compactification which is bigger, larger and with this smoother compactification you actually get a collection of isolated smooth fixed points so this compactification is called Gieseker

情形下 R4 的对称幂上的某些东西的某些行列式的积分。不幸的是，这不是一个可靠的公式，因为这个层的邻域，所以这不是一个光滑轨迹。所以首先，这个空间不是光滑的。它有奇点。而且这个轨迹的邻域也不是光滑的。所以你无法把群作用线性化并把一切归结为行列式，那将是一圈计算。所以这就是为什么我发明了这个技巧，它使用又一个紧化，它更大、更大，而用这个更光滑的紧化，你实际上得到一族孤立的、光滑的不动点，所以这个紧化叫做 Gieseker

**[01:32:44–01:33:27]** §7 无穷远不动点、Uhlenbeck 与 Gieseker–Nakajima 紧化 · 定理

> Nakajima compactification, and the way it's defined is by modifying these equations. So instead of solving the equations that moment maps are equal to zero, you introduce a real number, let's say positive real number, and solve, instead of this equation, you now solve this equation. So now, the matrices simply cannot vanish. See, if they wanted to vanish, then

Nakajima 紧化，它定义为修改这些方程。所以不是解矩映射等于零的方程，而是引入一个实数，比如正实数，然后解——不是这个方程，你现在解这个方程。所以现在，这些矩阵就是不能消失。你看，如果它们想要消失，那么

**[01:33:27–01:33:55]** §7 无穷远不动点、Uhlenbeck 与 Gieseker–Nakajima 紧化 · 定理

> The right-hand side would be zero, but it is not zero. And so it kind of resolves some of the issues which I've been alluding to. It took some time to, so of course, it did not invent this compactification because the names suggest that, so Gieseker introduced this compactification for the general.

右边就会是零，但它不是零。所以它在某种程度上解决了刚才我一直暗示的一些问题。这花了一些时间，当然，这不是我发明的这个紧化，因为名字暗示了这一点，所以 Gieseker 为一般的

**[01:33:55–01:35:02]** §7 无穷远不动点、Uhlenbeck 与 Gieseker–Nakajima 紧化 · 定理

> for the four manifolds which are complex surfaces, so it comes from complex structure, and Nakajima understood that this compactification works in the case of R4 in this way, so what we found with Albert Schwarz almost 30 years ago, that this compactification can be interpreted as parameterizing the honest solutions of instanton equations except that an underlying space time is no longer a commutative manifold. So this is, this will parameterize instantons on non-commutative R4. So this parameter Zeta measures how the coordinates on space are non-commutative. Okay, so let's, we'll continue tomorrow with the, so given this nice compactification, this integral will now actually become a sum over

四维流形，也就是复曲面，所以它来自复结构，而 Nakajima 理解了这种紧化在 R4 的情形以这种方式运作，所以几乎 30 年前我和 Albert Schwarz 发现的东西是，这个紧化可以被解释为参数化瞬子方程的真正解，只不过底层的时空不再是一个交换流形。所以这，这将参数化非交换 R4 上的瞬子。所以这个参数 Zeta 度量空间上的坐标如何非交换。好，那么，我们明天继续，那么给定这个漂亮的紧化，这个积分现在实际上将变成一个对……的求和


## §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义

**[01:35:02–01:35:34]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

> of local contributions. And so tomorrow we'll compute them and do the analysis. Thank you. Questions? I have two questions. So one is when you write your path integral in terms of instanton sectors, is it clear how this generalizes when you have observables like quantum lines?

局域贡献的求和。那么明天我们会计算它们并做分析。谢谢。有问题吗？我有两个问题。一个问题是，当你按瞬子扇区写你的路径积分时，当你有像 quantum lines〔?〕这样的可观测量时，它如何推广是否清楚？

**[01:35:34–01:36:00]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

> Magnetic lines and so on. Sorry, I couldn't hear you. Sorry, I'll say it again. When you have Wilson line observables in your path integral. When I have, sorry, what? Wilson lines. Wilson lines, ah. Is it clear how that splits into instanton sectors and generalizes exponential minus d lambda? So unfortunately, Wilson lines are not Q-closed. So I will not be able to tell you anything about Wilson lines.

磁线之类。抱歉，我没听清你。抱歉，我再说一遍。当你的路径积分里有 Wilson 线可观测量时。当我有，抱歉，什么？Wilson 线。Wilson 线，啊。它如何分裂成瞬子扇区并推广到负 d lambda 的指数形式，这清楚吗？所以不幸的是，Wilson 线不是 Q-闭的。所以我没法告诉你任何关于 Wilson 线的事情。

**[01:36:00–01:36:35]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

> The only Q-closed observables we could construct so far, so they are built out of the field sigma, so we can study gauge invariant functions, things like trace sigma to the k, the expectation values, or something which is built out of the curvature and the fermion psi, so this is what we can work with.

到目前为止我们能构造的唯一 Q-闭可观测量，它们由场 sigma 构成，所以我们可以研究规范不变函数，比如 trace sigma 的 k 次方，期望值，或者由曲率和费米子 psi 构造的东西，所以这就是我们可以处理的东西。

**[01:36:35–01:37:00]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

> Okay, thank you. So Wilson lines, I mean, of course, they are interesting observables, but with this method, I wouldn't be able to tell you anything. Thanks. And the second question I had was, you mentioned you need a lack of classical anomalies so that you can quotient the space of connections.

好，谢谢。所以 Wilson 线，我的意思是，当然，它们是有趣的可观测量，但用这个方法，我无法告诉你任何东西。谢谢。我的第二个问题是，你提到你需要没有经典反常，这样才能对联络空间取商。

**[01:37:00–01:37:24]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

> Unrelated to that, if you want to put like spin structures on, there's cohomological obstructions to things like that. So is there any kind of obstruction theory on X that tells you you can't have a classical anomaly? Or how do you know if there's a classical anomaly? So this classical anomaly has more to do with boundaries than with...

与此无关的是，如果你想放上自旋结构之类的东西，那类东西有上同调障碍。那么 X 上有没有某种障碍理论告诉你不能有经典反常？或者你怎么知道有没有经典反常？所以这个经典反常更多地与边界有关，而不是与……

**[01:37:24–01:38:23]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

> The bulk structure of the manifold. So those will show up if x has a boundary. So then there are boundary corrections, boundary terms in the moment map, and those are abstracted. So then, so usually you want to, I mean, part of the reason why we divide by the group of gauge is to avoid that, but you can relax this condition, you can study things on manifolds with boundary, but then not all gauge transformations would be allowed to act on the boundary. Thank you. Is there a small question? So, can you remind me what's the physical, like, meaning of the IJ and B1, B2?

流形的体结构。所以如果 x 有边界，那些就会出现。那么就有边界修正，矩映射中的边界项，而那些是被抽象掉的〔?〕。那么，通常你想要，我的意思是，我们除以规范群的部分原因就是为了避免那个，但你可以放宽这个条件，你可以在带边界的流形上研究东西，但那样就不是所有规范变换都被允许在边界上作用。谢谢。有一个小问题吗？那么，你能提醒我 IJ 和 B1、B2 的物理意义，比如，是什么吗？

**[01:38:25–01:38:56]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

> So I, J, and K are the complex structures. I mean the B1, B2, and I. Oh, in the HM construction. Oh, okay. I mean, so as I said, Wilson lines are hard to study, but there is something maybe related to that. So namely, imagine that you look at the Dirac operator, like Weyl-Dirac operator, in the instanton background. So we are...

所以 I、J 和 K 是复结构。我的意思是 B1、B2 和 I。哦，在 HM 构造中。哦，好的。我的意思是，正如我所说的，Wilson 线很难研究，但也许有某种与此相关的东西。也就是，设想你看瞬子背景中的 Dirac 算子，比如 Weyl–Dirac 算子。所以我们……

**[01:38:56–01:40:09]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

> looking at the sections of the spin bundle coupled to the to some vector bundle associated with the bundle P so it could be choose a representation of the group so for our group SU(N) I'll just choose the defining n-dimensional representation so then there is a Dirac operator which is defined pretty much using this X trick. So we just organize now the derivatives. So the covariant, so the covariant derivative, I'm maybe inventing things slightly, but you will get the picture. So I organized the covariant derivatives in the 2x2 matrix. And so this 2x2 will be the S plus and S minus.

看自旋丛的截面，它耦合到某个与丛 P 相关联的向量丛，所以可以选取群的一个表示，于是对我们的群 SU(N)，我就选定义 n 维表示，那么有一个 Dirac 算子，它几乎就是用这个 X 技巧定义的。所以我们现在就把导数组织起来。所以协变，所以协变导数，我可能稍微编造了一点东西，但你们会明白大意。所以我把协变导数组织进 2x2 矩阵。于是这个 2x2 将是 S plus 和 S minus。

**[01:40:12–01:40:43]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

> Remember two-dimensional spin representations we talked about in the first and second lecture. So if A is an instanton gauge field, then, well, if this bundle comes from a bundle with non-trivial topology, then this operator has an index. There is a difference between the dimension of its kernel and the kernel of the conjugate operator, which acts in the other way.

记得我们在第一讲和第二讲谈过的二维自旋表示。所以如果 A 是一个瞬子规范场，那么，嗯，如果这个丛来自拓扑非平凡的丛，那么这个算子有一个指标。它的核的维数与共轭算子的核的维数之间有一个差，共轭算子以相反方式作用。

**[01:40:43–01:41:15]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

> And for instanton gauge fields, actually, it has only kernel, but no cokernel. So then the space K actually is just the space of L2 zero modes of this operator. So I'm looking not at all sections, but L2 sections. L2 is important because I'm working on non-compact space. And so then, so if psi is a spinor which solves this equation,

而对于瞬子规范场，实际上，它只有核，没有余核。那么空间 K 实际上就是这个算子的 L2 零模空间。所以我看的不是所有截面，而是 L2 截面。L2 很重要，因为我在非紧空间上工作。于是那么，如果 psi 是一个解这个方程的自旋量，

**[01:41:19–01:41:48]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

> Then, remember that A was supposed to go to a pure gauge at infinity. So that means that at infinity, this equation would look like, up to a gauge summation, it will look like an ordinary Dirac equation, when x goes to infinity. And Dirac equation, of course, implies Laplace equation, so each component of the spinor will have to be harmonic at infinity.

那么，记得 A 在无穷远处应该趋于纯规范。所以这意味着在无穷远处，这个方程看起来像，差一个规范求和〔?〕，当 x 趋于无穷时，它会看起来像普通的 Dirac 方程。而 Dirac 方程当然蕴含 Laplace 方程，所以自旋量的每个分量在无穷远处都必须是调和的。

**[01:41:48–01:43:02]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

> Now harmonic functions start as, so there is a harmonic function 1 over R squared, but it's not L2, because it's square is 1 over R to the 4th, the integral diverges. So for this to be L2, it has to be a dipole, has to be a dipole moment, so something like X divided by R cubed, and so there is a, so this is X slash, and so there will be a So I and J essentially show up as the asymptotics of this spinor at infinity. X goes to, R goes to infinity at the fourth. This is, so that's the meaning of these I and J matrices. And the B1 and B2 are simply the projected space-time coordinates. So B1, B2.

现在调和函数从，那么有一个调和函数 1 除以 R 平方，但它不是 L2 的，因为它的平方是 1 除以 R 的四次方，积分发散。所以为了它是 L2 的，它必须是一个偶极，必须是一个偶极矩，所以像 X 除以 R 的三次方这样的东西，于是有一个，所以这是 X slash，于是会有一个 So，I 和 J 本质上作为这个自旋量在无穷远处的渐近行为出现。X 趋于，R 趋于无穷，四次方。这是，所以这就是这些 I 和 J 矩阵的意义。而 B1 和 B2 只是投影后的时空坐标。所以 B1、B2。

**[01:43:02–01:43:38]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

> I'll write them schematically. So you take the space of solutions, you choose, so you can act on this space by multiplication by coordinates. Once you multiply a spinor by a coordinate function, it will no longer solve Dirac equation, but you can project, you can do orthogonal projection onto the space of solutions of Dirac equations. So this is what this side diagram means. And so that way you get an operation.

我会示意地写下它们。你取解空间，你选择，那么你可以通过乘以坐标来作用在这个空间上。一旦你把一个自旋量乘以一个坐标函数，它就不再解 Dirac 方程，但你可以投影，你可以做正交投影到 Dirac 方程的解空间上。所以这就是这个侧边图的意思。这样你就得到一个操作。

**[01:43:38–01:44:03]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

> on the space K. So the multiplications by coordinates commute when you work on the big space of all spinors, but once you project on the subspace, they no longer commute. The remarkable thing is that the failure to commute comes from this asymptotic behavior. And so this is what the ADHM equations say. They say that...

在空间 K 上的操作。所以当你在所有自旋量的大空间上工作时，乘坐标是可交换的，但一旦你投影到子空间上，它们就不再交换。了不起的是，不可交换性来自这个渐近行为。所以这就是 ADHM 方程所说的。它们说……

**[01:44:03–01:44:36]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

> The commutator will be 1 and be 2. It's almost zero. It's just IJ. And the same for these guys. Thank you. This was done by Corrigan and Goddard. Okay, we can postpone further questions to the coffee break. Let's thank Nikita. If you haven't registered yet, there is a name tag and a signing sheet, so please do that. And we will come back at 3, 15 minutes break, 3 p.m.

对易子将是 1 和 be 2〔?〕。它几乎是零。它就是 IJ。对这些家伙也是一样。谢谢。这是由 Corrigan 和 Goddard 完成的。好，我们可以把进一步的问题推迟到茶歇。让我们感谢 Nikita。如果你还没有注册，那里有一个名牌和一张签到表，请去办一下。我们会在 3 点回来，休息 15 分钟，下午 3 点。

**[01:44:37–01:44:39]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

> for synonyms of action.

作为 action 的同义词。
