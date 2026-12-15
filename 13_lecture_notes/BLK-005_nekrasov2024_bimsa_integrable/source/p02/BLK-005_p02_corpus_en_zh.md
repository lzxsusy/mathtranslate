# Nikita Nekrasov, BIMSA 2024, Integrable Many-Body Systems and Gauge Theories · 第 2 讲（2/5）— 英中对照

英文＝转写纠错稿，中文＝对照本课程 BLK-005 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。
本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。


## §1 复化作为一种方法：从实相空间路径到全纯辛相空间

**[00:00:02–00:00:34]** §1 复化作为一种方法：从实相空间路径到全纯辛相空间 · 引子

> And we now have the second lecture by Nikita Nekrasov. So yesterday we were talking about simple classical things. Today we'll go to more complex things. And then the day after tomorrow we'll start quantizing and dualizing and do other things. So today we'll complexify.

现在我们进入 Nikita Nekrasov 的第二讲。昨天我们讲的是简单的经典内容。今天我们会进入更复杂的内容。然后后天我们会开始量子化和对偶化，以及做其他事情。所以今天我们要做复化。

**[00:00:39–00:01:51]** §1 复化作为一种方法：从实相空间路径到全纯辛相空间 · 引子

> So complexification is a process, it's an art, it's a mindset. So R becomes C, Z2 becomes, well, depending on how complex you are, could be U1, could be C star. So what happens to classical mechanics? Here we have options. because so last yesterday remember at some point we were discussing that we're discussing paths spaces of paths in phase space and you would like we would like to complexify the space of paths in phase space and so one way to do it is to

所以复化是一个过程，它是一门艺术，也是一种思维方式。于是 R 变成 C，Z2 变成——嗯，取决于你有多“复”，可以是 U1，也可以是 C star。那么经典力学会发生什么？这里有几种选择。因为，所以昨天，记得在某个时候我们在讨论的是相空间中的路径空间，你们希望、我们希望能把相空间中的路径空间复化，所以一种做法是

**[00:01:51–00:03:31]** §1 复化作为一种方法：从实相空间路径到全纯辛相空间 · 引子

> complexify the phase space but keep the paths keep the paths real so if I denote my phase space by p I'll make them into paths in the in the in some in the complexification of the phase space and so what's the complexification of phase space that's a complex manifold with holomorphic symplectic structure so this is So it's a 2-0 form, which is closed and non-degenerate. So why do that? There's various reasons to at least think about it. One is to make use of complex analysis. So even if your original problem is very real,

把相空间复化，但保持路径、保持路径为实，所以如果我把我的相空间记为 P，我会把它们变成路径，变成，变成某个，变成相空间复化中的路径，那么相空间的复化是什么？那是一个带全纯辛结构的复流形，所以这是一个，所以这是一个 2-0 形式，它是闭的且非退化的。那么为什么要这么做？至少有几个理由去考虑它。其一，是为了利用复分析。所以即使你的原问题非常“实”，

**[00:03:31–00:04:00]** §1 复化作为一种方法：从实相空间路径到全纯辛相空间 · 引子

> involves dynamics in real phase space. You might want to do statistical mechanics when you integrate over the phase space some measure. Probability measure may be induced from Liouville form, Liouville measure, and the Hamiltonian. But you're interested in integral quantities, in averages. Now, to compute an integral, you don't have to integrate over the space you are given.

涉及实相空间中的动力学。你可能想做统计力学，这时你要在相空间上对某个测度积分。概率测度可以由 Liouville 形式、Liouville 测度和哈密顿量诱导出来。但你关心的是积分量、平均值。现在，要计算一个积分，你不必在给定的那个空间上积分。

**[00:04:00–00:04:37]** §1 复化作为一种方法：从实相空间路径到全纯辛相空间 · 引子

> You can use Stokes' theorem and deform your integration contour, and so then, more often than not, you end up integrating all the contours in the complexification of regional space. Yes, you see, that's good, yes, that's the thing, so real pass, real pass, real pass. So, because, what is time? Time is a way of, okay, I'm not going to talk about what is time, but time is just a label.

你可以用 Stokes 定理并形变你的积分围道，于是，多半情况下，你最后会在这个实空间的复化中对所有围道积分。对，你看，这很好，对，就是这样，所以实路径，实路径，实路径。因为，什么是时间？时间是……一种，好，我不打算谈论什么是时间，但时间只是一个标签。

**[00:04:37–00:05:11]** §1 复化作为一种方法：从实相空间路径到全纯辛相空间 · 引子

> Time is just a label. And so I label points in my phase space. Now I want to make this space of this path a complex space. It just means that I make my target complex. It's a literal complexification of the space of paths. Now there is another approach. So this is a bifurcation. Take complex paths in the original space.

时间只是一个标签。于是我给我的相空间中的点打上标签。现在我想把这个路径空间变成一个复空间。这只是说我把我的目标空间变成复的。这是对路径空间的字面意义上的复化。现在还有另一种做法。所以这是一个分岔。取原空间中的复路径。

**[00:05:11–00:06:03]** §1 复化作为一种方法：从实相空间路径到全纯辛相空间 · 引子

> This is where string theory starts. So you replace word lines by world sheets, and that gives you another way of kind of complexification, complexifying the problem. We will find eventually, maybe if time permits, that these things are actually related. That if you really try to, when you really start approaching, especially the approach in quantization as a study of periods, you will end up studying not just paths, but maps of high-dimensional objects into the face. But we'll get there in due time. So now that this simple process

这就是弦论开始的地方。于是你把世界线替换为世界面，这给了你另一种复化的方式，把问题复化。我们最终会发现，也许如果时间允许的话，这些事物实际上是相关的。如果你真的试图，当你真正开始处理，尤其是把量子化作为对周期的研究来处理时，你最终要研究的不只是路径，而是高维对象到这个空间中的映射。但我们会在适当的时候讲到那里。所以现在这个简单的过程


## §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化

**[00:06:03–00:06:47]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

> kind of allows to freely talk about things which otherwise are hard to discuss in full generality. And that is, so let me continue now with my example of the many-body system, which I will now take to be elliptic. So I will write the Hamiltonian as I did yesterday. Again, maybe with the same mistake I did yesterday.

在某种程度上允许我们自由地谈论那些否则很难在完全一般的情形下讨论的事情。也就是说，现在让我继续讲我的多体系统的例子，我现在要把它取成椭圆的。所以我会像昨天那样写出哈密顿量。再次，也许带着我昨天犯的同一个错误。

**[00:06:48–00:07:33]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

> But now I will generalize the potential which was the rational or trigonometric function with the second order pole at the diagonal to an elliptic function. So this is a Weierstrass function on some elliptic curve. So it's a function which has two dimensional lattice of periods.

但现在我要把这个势一般化，它原来是带有对角线处二阶极点的有理函数或三角函数，现在我要把它推广成椭圆函数。所以这是某个椭圆曲线上的 Weierstrass 函数。所以它是一个具有二维周期格的函数。

**[00:07:33–00:08:58]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

> and the parameter which characterizes this lattice tau is a complex number with a positive imaginary part and unless you make tau very special, like purely imaginary, this function is not real on real axis and so it would make the dynamics formally defined by this Hamiltonian look awkward unless you allow P and X to be complex. So, I mean, just thinking about this problem makes it natural to allow, I wish I knew, okay, so it's natural to allow P and X to be complex, but then an interesting phenomenon happens. Now, it turns out that

而刻画这个周期格的参数 tau 是一个虚部为正的复数，除非你把 tau 取得非常特殊，比如纯虚，否则这个函数在实轴上不是实的，于是由这个哈密顿量形式地定义的动力学看起来会很别扭，除非你允许 P 和 X 是复的。所以，我的意思是，光是想这个问题就让人自然地允许，但愿我知道，好吧，所以自然地允许 P 和 X 为复，但这时会发生一个有趣的现象。现在，结果表明

**[00:09:01–00:10:09]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

> The fact which on real axis, so when P and X were real, and you studied the configurations of finite energy, and so it was obvious that for the real function, you cannot let points collide, because that would require infinite energy. Once P and X become complex, you can actually keep the energy finite by allowing particles to approach each other by making the momenta very large and complex in such a way that the potential compensates the kinetic energy so the phase space is actually more interesting and so we can take the cotangent bundle to this elliptic curve to the power N

这个事实：在实轴上，也就是当 P 和 X 为实时，你研究有限能量的位形，那么对于实函数，显然你不能让点碰撞，因为那会需要无限大的能量。一旦 P 和 X 变成复的，你实际上可以通过让粒子相互靠近而保持能量有限，办法是让动量非常大且为复，以某种方式使势能补偿动能，所以相空间实际上更有趣，因此我们可以取这个椭圆曲线的余切丛的 N 次幂

**[00:10:10–00:11:34]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

> I will not delete diagonals. I will divide by the symmetric group, and then I will resolve the singularities of this symmetric product. So it is actually a smooth hyperkähler manifold. Hyperkähler in this context means that, I mean, I did not introduce enough data to really appreciate What it is, it means that in addition to the symplectic form, which is in these coordinates, which are not the global coordinates, it's just dp, dx, it also has a metric. Say it again? Sorry, what is n is 1 to n? Yeah, well, if n is equal to 1, then you just take t star of e.

我不会删掉对角线。我会除以对称群，然后我会消解这个对称积的奇点。所以它实际上是一个光滑的超凯勒流形。这里的超凯勒意思是，我的意思是，我没有引入足够的数据来真正领会它是什么；它的意思是，除了辛形式之外——在这组坐标下，而这组坐标不是整体坐标，它只是 dp, dx——它还有一个度量。你再说一遍？抱歉，什么，n 是从 1 到 n？对，嗯，如果 n 等于 1，那么你就取 t star of e。

**[00:11:34–00:12:22]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

> If N is equal to 1, there is no potential. It's just one part. So N equals 1 is also true, but it's kind of trivial. So your phase space is just T star of E, and the Hamiltonian is just 1 half P squared. Okay? Yes. No, no, no, it's a parameter. So tau is a parameter, just like nu.

如果 N 等于 1，就没有势。它只是一个粒子。所以 N 等于 1 也成立，但它有点平凡。于是你的相空间就是 T star of E，哈密顿量就是 1 half P squared。好吗？对。不，不，不，它是一个参数。所以 tau 是一个参数，就像 nu 一样。

**[00:12:25–00:12:59]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

> So nu is a couple of constants, it's a parameter, and tau is also a parameter. The model has some parameter. So there are different physical contexts in which this arises. You can say that your particles still live on the real axis, on the circle. So there is a... Okay, now I can use the... I get to use the color chalk. So inside this elliptic curve, there is an actual real S1.

所以 nu 是一对常数，它是一个参数，而 tau 也是一个参数。这个模型有一些参数。所以这个模型出现在不同的物理背景中。你可以说你的粒子仍然生活在实轴上，在圆上。所以有一个……好，现在我可以使用……我可以使用彩色粉笔了。所以在这个椭圆曲线内部，有一个真正的实 S1。

**[00:13:01–00:13:32]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

> And, of course, classically, if I put initial... So if I start with the configuration of points which are real, which all belong to this circle, and put some initial conditions for momenta, let's say, also real, then for tau complex, the Hamiltonian will...

当然，在经典情况下，如果我放置初始……所以如果我从一个点的位形开始，这些点是实的，全都属于这个圆，并且给动量一些初始条件，比如说也是实的，那么当 tau 为复时，哈密顿量会……

**[00:13:34–00:14:04]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

> will force these particles to move around, so they will not be confined to the circle. But you can still restrict your motion by forcing, by somehow adjusting the momenta so that the coordinates continue to be real. And so you can, so when you quantize, you can look for, so if we write,

会迫使这些粒子四处运动，于是它们不会被限制在圆上。但你仍然可以通过强迫、通过以某种方式调整动量，使坐标继续保持为实，来限制你的运动。于是你可以，所以当你量子化时，你可以寻找，所以如果我们写，

**[00:14:15–00:14:44]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

> So in quantum problem, we would make out of this function a differential operator. So the operator will be acting on functions, some kind of functions of x. And even though the functions will have some, they're analytic, so they're defined on, in some neighborhood of the circle.

所以在量子问题中，我们会把这个函数做成一个微分算子。于是这个算子将作用在函数上，某种关于 x 的函数。而且尽管这些函数会有一些，它们是解析的，所以它们定义在，在圆的某个邻域中。

**[00:14:44–00:15:34]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

> You can restrict your functions by requiring that they're normalizable only when x is on the circle. Nevertheless, you don't have to restrict tau to be purely imaginary, so that the Hamiltonian will have in general, so this operator H2 hat, which is H2, will have in general complex eigenvalues as functions of nu and tau.

你可以通过要求函数只在 x 位于圆上时可归一化来限制你的函数。尽管如此，你不必把 tau 限制为纯虚，所以哈密顿量一般会有，所以这个算子 H2 hat，也就是 H2，一般会有复本征值，作为 nu 和 tau 的函数。

**[00:15:34–00:16:04]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

> So you can make both parameters nu and tau complex. So what is not quite trivial and interesting is that on this true phase space, the symplectic form omega, despite this formula, despite the appearance that it looks like an exact form, is actually not exact. So these coordinates p and x are not the global coordinates. They don't cover everything.

所以你可以把 nu 和 tau 两个参数都取成复的。所以并不平凡且有趣的一点是，在这个真正的相空间上，辛形式 omega，尽管有这条公式，尽管看起来像一个恰当形式，实际上并不是恰当的。所以这些坐标 p 和 x 不是整体坐标。它们不能覆盖全部。

**[00:16:04–00:16:47]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

> This form has a non-trivial cohomology class. No, it's not exact. It's not exact. It's not exact. It's not trivial in cohomology. And so there is a two-dimensional, real two-dimensional sphere inside the space such that the period of this form is proportional to nu. And so the coupling constant, the coefficient in front of the potential term, actually measures the

这个形式有一个非平凡的上同调类。不，它不是恰当的。它不是恰当的。它不是恰当的。它在上同调中不平凡。所以在这个空间内部有一个二维的、实二维的球面，使得这个形式的周期正比于 nu。因此耦合常数，即势能项前面的系数，实际上衡量的是

**[00:16:47–00:17:29]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

> topological non-triviality of the symplectic form. So there is this tool which arises because of this resolution of singularities. Maybe we can discuss the case N equals to 2 to see how it comes about. So let's take N equals to 2 case. And let me, for simplicity, just restrict to the so-called center of mass.

辛形式的拓扑非平凡性。所以有这个工具，它是因为这个奇点消解而产生的。也许我们可以讨论 N 等于 2 的情形，看看它是怎么来的。所以我们取 N 等于 2 的情形。为了简单，让我只限制到所谓的质心

**[00:17:34–00:18:20]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

> frame. So it just means that we, in the language of yesterday, we performed the symplectic quotient. So this phase space is acted by the group. The group is actually the elliptic curve itself. So this group acts by shifting all coordinates by the same amount. So this transformation doesn't change there.

系。所以这只是说，用昨天的语言，我们做了辛商。于是这个相空间被一个群作用。这个群实际上就是椭圆曲线本身。所以这个群通过把所有坐标平移相同的量来作用。所以这个变换不会改变那里。

**[00:18:20–00:18:54]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

> Hamiltonian, and the moment map for this, the momentum map in this case is precisely the momentum. It's just the sum of all coordinates. So we can, as an exercise, we can perform the reduction by saying, by fixing the moment, momentum to be zero, and identifying configurations of points related by the overall shift. Yes. Yes.

哈密顿量，而这个的矩映射，在这种情况下动量映射正好就是动量。它就是所有坐标之和。所以我们可以，作为练习，我们可以做这个约化，方法是说，通过把动量固定为零，并认同那些由整体平移相联系的点的位形。对。对。


## §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期

**[00:19:03–00:19:36]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

> That's why we're going through this example. You see, the point is that, okay, we will go through the example, but I just want to repeat what I said. What I said was that the coordinates P and X don't cover the whole phase space. You add something to the phase space while keeping the fact that the Hamiltonian is well-defined. So you can allow X1 approach X2.

这就是为什么我们要过这个例子。你看，要点是，好吧，我们会过这个例子，但我只是想重复我说过的话。我说的是，坐标 P 和 X 不能覆盖整个相空间。你往相空间里添加一些东西，同时保持哈密顿量是良定义的这一事实。所以你可以允许 X1 趋近 X2。

**[00:19:36–00:20:57]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

> At the same time, P goes to infinity in some way, yet the Hamiltonian is fine. Yes, nu is relatively unique. What do you mean uniquely? I just wrote nu. Oh, nu goes to minus nu. That's the question. Okay. The fact, the way I resolve the singularities of this symmetric product, produces a manifold which has a complex structure which depends on mu. So, okay, so the phase space, this reduced phase space, the reduced phase space in this case is the quotient of the cotangent bundle to elliptic curve. The elliptic curve here is just being, let's say, x1 minus x2.

与此同时，P 以某种方式趋于无穷，但哈密顿量仍然没问题。对，nu 相对来说是唯一的。你说的唯一是什么意思？我只是写了 nu。哦，nu 变成负 nu。那是问题所在。好。这个事实，我消解这个对称积奇点的方式，产生了一个流形，它有一个依赖于 mu 的复结构。所以，好，那么这个相空间，这个约化相空间，在这种情况下约化相空间是椭圆曲线余切丛的商。这里的椭圆曲线就取成，让我们说，x1 减 x2。

**[00:20:57–00:22:24]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

> this is the coordinate on this elliptic curve this is the invariant on these transformations and Z2 exchanges X1 and X2 and so it maps X2-X but it also acts on the momenta because it exchanges momentum P1 and P2 so this is how my group acts so there is a naive phase space which is just a quotient of the cotangent bundle to the elliptic curve by the involution which changes the sign so that involution has fixed points and now each fixed point locally first of all, do we know how many fixed points does it have? because I said so let me erase that oh, I'm supposed to go from left to right

这是这个椭圆曲线上的坐标，这是在这些变换下的不变量，而 Z2 交换 X1 和 X2，所以它映射 X2-X，但它也作用在动量上，因为它交换动量 P1 和 P2，所以这就是我的群作用的方式，于是有一个朴素的相空间，它只是椭圆曲线余切丛对这个改变符号的对合的商，所以那个对合有不动点，现在每个不动点局部地，首先，我们知道它有多少个不动点吗？因为我说过，所以让我擦掉那个，哦，我应该从左往右

**[00:22:33–00:23:11]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

> Four, good, good, very good. Indeed, it has four fixed points. So, okay, so this is my picture. So the elliptic curve has four points on which the evolution x to minus x, which are fixed under this evolution, so these are the points x equals to 0, 1 half, tau over 2, 1 plus tau over 2, and then we have a fiber.

四个，好，好，很好。确实，它有四个不动点。所以，好，这就是我的图景。所以椭圆曲线上有四个点在演化 x 到负 x 下是不动的，也就是在这个演化下不动，所以这些点是 x 等于 0、1 half、tau over 2、1 plus tau over 2，然后我们还有一条纤维。

**[00:23:11–00:24:08]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

> of the cotangent bundle, and so we just, so in this fiber, the evolution also acts by changing signs, so the zero in the fiber times this point are the fixed points. So let me look at this fixed point, and then it will be easier to, it will be analogous at other fixed points. Four, four. P, so P goes to minus P minus X.

余切丛的，所以我们只是，所以在这条纤维中，演化也通过改变符号来作用，所以纤维中的零乘以这个点就是不动点。所以让我看这个不动点，然后就更容易，在其他不动点处会是类似的。四，四。P，所以 P 变成负 P 减 X。

**[00:24:09–00:25:25]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

> So we have, so X is defined up to the shifts by integers and integer multiples of tau, but P is defined as it is. So the only way to be fixed is to set P equals to zero. Yes? You heard what? Sorry. So, so the, right, but... Okay, as Senya would say, this is not a question. Yeah, it's more subtle than that. Of course, 16 is the number of fixed points of the evolution acting on the four-dimensional torus. So if you try to make elliptic both coordinates and momenta, this whole phase space now is built out of the abelian varieties of dimension 2, and so then 16 is important because that's how you make K3.

所以我们有，所以 X 定义到由整数和 tau 的整数倍平移为止，但 P 就按它本身定义。所以唯一能不动的方式是令 P 等于零。对吧？你听到什么？抱歉。所以，所以，对，但是……好，正如 Senya 会说的，这不是一个问题。对，这比那更微妙。当然，16 是那个演化作用在四维环面上的不动点数。所以如果你试图把坐标和动量都变成椭圆的，那么这整个相空间现在是由二维阿贝尔簇构成的，于是 16 很重要，因为那就是你构造 K3 的方式。

**[00:25:25–00:26:01]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

> So what I'm presenting to you is a baby version of K3 manifold. But the special feature of this story is that the local geometry near each of these fixed points is identical. In general, this space has more complex deformations than are available to us. So at each of these fixed points, so this is the local picture.

所以我向你们展示的是 K3 流形的一个婴儿版本。但这个故事的特殊之处在于，每个这些不动点附近的局部几何是相同的。一般来说，这个空间有比我们所能利用的更多的复形变。所以在每个这些不动点处，这就是局部图景。

**[00:26:01–00:27:08]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

> I will explain why I draw them this way. So you can resolve singularities by gluing in a two-dimensional sphere at each of these points. And in general, you can make the spheres completely independent of each other. So you would have four-dimensional space of parameters, but this will not be related to the integrable system which we are discussing. So for K3, for example, each of these 16 fixed points on the four-dimensional torus comes with its own parameter, and that's why K3 eventually has lots of complex deformations. In our case, we have more symmetry, and so we have only one deformation accessible to us, available to us.

我会解释我为什么这样画它们。所以你可以通过在每个这些点处粘入一个二维球面来消解奇点。而一般来说，你可以让这些球面彼此完全独立。那么你就会有一个四维的参数空间，但这不会与我们在讨论的可积系统相关。所以比如对 K3，四维环面上这 16 个不动点中的每一个都带有自己的参数，这就是为什么 K3 最终有大量的复形变。在我们的情形中，我们有更多的对称性，所以我们只有一个形变能为我们所接触、为我们所利用。

**[00:27:08–00:27:47]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

> So let me just discuss what's going on locally. So locally, we can model this on C^2. So C^2 is also a complex symplectic manifold with symplectic form dz1, dz2. And so I want to consider the orbifold of C^2 by the cyclic group of order 2, which changes the sign of both coordinates.

所以让我只讨论局部发生了什么。所以局部地，我们可以在 C^2 上建模。C^2 也是一个复辛流形，辛形式为 dz1, dz2。所以我想考虑 C^2 对二阶循环群的轨形，这个群把两个坐标都改变符号。

**[00:27:51–00:28:55]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

> The quotient is the spectrum of the ring of invariant functions. So what are the invariant functions? The invariant functions are the product z1, z2, z1 squared, and z2 squared. So any polynomial in z1 and z2, which is invariant under the simultaneous changes of coordinates, can be expressed as a polynomial in these three variables, but they are not independent. So there is a relation, namely if I take the product of YZ, I get X squared. And so this equation describes a cone in C^3, and that's why I drew this quotient as a cone. So this cone is X squared equals YZ in C^3.

商是不变函数环的谱。那么不变函数是什么？不变函数是乘积 z1 z2、z1 的平方和 z2 的平方。所以任何 z1 和 z2 的多项式，如果它在同时改变坐标下不变，都可以表示为这三个变量的多项式，但它们不是独立的。所以有一个关系，也就是如果我取 YZ 的乘积，我得到 X 的平方。于是这个方程描述了 C^3 中的一个锥，这就是为什么我把这个商画成一个锥。所以这个锥是 C^3 中的 X squared equals YZ。

**[00:28:56–00:29:34]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

> Now, you can, essentially you can blow up the singularity and describe it as, so we can blow up and make it into the total space of O(-2) bundle over CP^1. And so there is a, there will be a non-contractible two-dimensional sphere inserted in place of the singular.

现在，你可以，本质上你可以把奇点吹胀，并把它描述为，所以我们可以吹胀，把它变成 CP^1 上 O(-2) 丛的全空间。于是有一个，将会有一个不可缩的二维球面被插入，取代这个奇异

**[00:29:34–00:30:48]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

> point of the cone, but you can also do a complex deformation. And so complex deformation, just one second, is the same thing, but if you look at it from the side, so to speak. So complex deformation is just adding a constant here. So this is now a constant, a parameter. Yes, what's the question? So this is where... So for the moment I'm just looking at the geometry of this space. I'm not paying attention to the function itself. The Weierstrass function actually behaves differently at this point. So it is singular at one of these points and it's non-singular at other points. So indeed that's going to be...

锥的点，但你也可以做一个复形变。所以复形变，等一下，是同一件事，但可以说，如果你从侧面看它。所以复形变就是在这里加一个常数。所以现在这是一个常数，一个参数。对，问题是什么？所以这是……所以目前我只是在看这个空间的几何。我没有关注函数本身。Weierstrass 函数实际上在这个点处行为不同。所以它在这些点中的一个点是奇异的，而在其他点是非奇异的。所以确实那将会是……

**[00:30:48–00:31:24]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

> important, but I just want to discuss how is it, you know, how is it this local geometry changes when we resolve the singularities. So this is not resolution, this is deformation. Now, if you think about this complex surface as a real four-dimensional manifold, you can actually, it has many complex structures.

重要的，但我只想讨论，你知道，当我们消解奇点时，这个局部几何是如何变化的。所以这不是消解，这是形变。现在，如果你把这个复曲面看成实的四维流形，你实际上可以，它有许多复结构。

**[00:31:24–00:33:05]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

> and so what looks like a blow-up in one complex structure will look like a complex deformation in another complex structure and so from the real geometric point of view these are all equivalent procedures and so what this procedure does it replaces this space by a new space so now it's a non-singular quadric so now we can look at this two-form which in these coordinates would be expressed as dy, for example, dz, divided by 4x, right? And now I keep this form, but I deform the relation between x, y, and z. So now it happens, it turns out that this form has a non-trivial period because, so...

所以在一个复结构中看起来像吹胀的东西，在另一个复结构中会看起来像一个复形变，因此从实几何的观点看，这些都是等价的过程，所以这个过程的所作所为是把这个空间替换成一个新空间，于是现在它是一个非奇异的二次曲面，所以现在我们可以看这个二形式，它在这组坐标下会表示为 dy，比如，dz，除以 4x，对吧？现在保持这个形式不变，但我形变 x、y 和 z 之间的关系。所以现在发生，结果表明这个形式有一个非平凡的周期，因为，所以……

**[00:33:05–00:34:02]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

> Let me rewrite this equation as follows. Let me say x is zeta times little x, y is zeta times y plus square root of minus 1z, and z is negative zeta y minus square root of minus 1z. This is just a parameterization. So now this equation becomes simply that x squared plus y squared plus z squared is equal to 1. So it's the equation of the sphere, but it's actually, it's a complexification of the sphere. So it's, so there is a, sorry, there is a real sphere when x, y, and z are real. And so that's the non-contractible S2, which I promised.

让我把这个方程改写如下。让我说 x 等于 zeta 乘以小 x，y 等于 zeta 乘以 y 加 square root of minus 1 z，而 z 等于负 zeta y 减 square root of minus 1 z。这只是一个参数化。所以现在这个方程就简单地变成 x 的平方加 y 的平方加 z 的平方等于 1。所以这是球面的方程，但它实际上是，它是球面的复化。所以它是，所以有一个，抱歉，当 x、y 和 z 为实时，有一个实球面。所以那就是我承诺的不可缩的 S2。

**[00:34:02–00:34:50]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

> Since I'm just changing, making a change of variables, x, y, and z have both real and imaginary parts. So what this place, the differential of omega is zero. Differential of omega is zero because, because x, y, and z have a relation. So this is, okay. So, so this form is, okay, I will not leave.

因为我只是做变量替换，x、y 和 z 既有实部也有虚部。所以这个地方，omega 的外微分是零。omega 的外微分是零，因为，因为 x、y 和 z 有一个关系。所以这是，好。所以，所以这个形式是，好，我不会离开。

**[00:34:50–00:35:28]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

> Very specific, but it would look like dx, dy, dz over x. Maybe there are some square root of minus 1, maybe over 2. So now I claim that if I restrict this form on the real sphere, so this restricted on S2, which is defined by the equation that x, y, and z are real, this is just a volume form.

非常具体，但它看起来会像 dx、dy、dz 除以 x。也许有一些 square root of minus 1，也许除以 2。所以现在我声称，如果我把这个形式限制到实球面上，也就是限制到 S2 上，S2 由 x、y 和 z 为实这一方程定义，这就只是一个体积形式。

**[00:35:28–00:36:39]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

> just volume form on a two-dimensional sphere. Just write it. So x is cosine theta, y is sine theta, cosine phi, z is sine theta, sine phi. So this will be just the standard volume form. And so it has a non-trivial, you know, famous non-trivial period, which is 4pi, I guess. So this form, therefore, has a non-trivial period proportional to zeta. Okay, so Going back to this case, to this example, N equals to 2, I want to do the similar analysis with this invariance, but now directly in the elliptic case. So if I have two variables, p and x, but now x is an elliptic variable, so it's defined after the periods, and I want to make a quotient with respect to the symmetry,

就是二维球面上的体积形式。写出来。所以 x 是 cosine theta，y 是 sine theta, cosine phi，z 是 sine theta, sine phi。所以这就只是标准体积形式。于是它有一个非平凡的，你知道，著名的非平凡周期，我猜是 4pi。所以这个形式因此有一个正比于 zeta 的非平凡周期。好，那么回到这个情形，回到这个例子，N 等于 2，我想对这个不变性做类似的分析，但现在直接在椭圆情形中做。所以如果我有两个变量，p 和 x，但现在 x 是一个椭圆变量，所以它是模周期定义的，而我想关于这个对称性取商，


## §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化

**[00:36:39–00:38:06]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

> What are the invariant functions on this space? I'm allowing functions which have poles in X, otherwise we would be without functions because the elliptic curve is compact. So one function which is famously invariant under X going to minus X is the Weierstrass function. I should have written the formula, by the way, for P. If we start with Simplicial complexes that maybe we need a formula for the function. Yes, because that's a symmetry. It's a symmetry of the Hamiltonian and it's a symmetry of the symplectic form. So there's also a constant, which I don't remember, plus a constant, which is usually chosen so that the expansion of this function near zero starts at the x squared term. So there's no constant term.

这个空间上的不变函数是什么？我允许函数在 X 中有极点，否则我们就没有函数了，因为椭圆曲线是紧的。所以一个著名地在 X 变到负 X 下不变的函数是 Weierstrass 函数。顺便说一下，我本应该写出 P 的公式。如果我们从单纯复形开始，也许我们需要这个函数的公式。对，因为那是一个对称性。它是哈密顿量的对称性，也是辛形式的对称性。所以还有一个常数，我不记得了，加上一个常数，通常会这样选取，使得这个函数在零附近的展开从 x 的平方项开始。所以没有常数项。

**[00:38:07–00:38:40]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

> So my Hamiltonian in this notation, the Hamiltonian is essentially p squared plus nu squared, the function of x. And so it has a symmetry which changes the sign. The Hamiltonian itself, of course, has a symmetry which changes separately the sign of p and x. But it's not the symmetry of the symplectic form. We have a symplectic form. So if I change the sign of x, I want to change the sign of p.

所以用这个记号，我的哈密顿量本质上是 p 的平方加上 nu 的平方乘以这个 x 的函数。所以它有一个改变符号的对称性。当然，哈密顿量本身有一个分别改变 p 和 x 符号的对称性。但它不是辛形式的对称性。我们有一个辛形式。所以如果我改变 x 的符号，我就要改变 p 的符号。

**[00:38:41–00:39:15]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

> Okay, so let me call this function capital X. So this would be the analog of, I think, what I called Y. Now, there's another function. So if I take the derivative of the Weierstrass function, it is, so if ℘ is, since ℘ is an even function, the derivative is an odd function. So I can multiply it by P and produce another invariant function.

好，那么让我把这个函数称为大写 X。所以这会是我认为我称为 Y 的那个东西的类比。现在，还有另一个函数。所以如果我取 Weierstrass 函数的导数，它是，所以如果 ℘ 是，由于 ℘ 是偶函数，导数就是奇函数。所以我可以把它乘以 P，产生另一个不变函数。

**[00:39:16–00:40:29]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

> So I apologize, it will be slightly different. Let me call this x1. That I will call capital Y. And then there is another function, p squared. So we'll call it, let me call it x2. So here I, so I got myself another three invariant functions. And every invariant function of p and x, which is meromorphic with respect to x, It will be a polynomial in these three functions. But again, as before, they are not independent. And so, what is the relation between them? Well, let's try, let's compute y squared. So y squared is p squared times the square of the Weierstrass function, so p squared is x2, and the square of the Weierstrass function is a cubic polynomial in x1. So this is

所以我道歉，它会稍有不同。让我把这个称为 x1。那个我会称为大写 Y。然后还有另一个函数，p 的平方。所以我们把它称为，让我称它为 x2。所以这里我，所以我给自己弄到了另外三个不变函数。而且 p 和 x 的每个不变函数，只要关于 x 是亚纯的，它都会是这三个函数的多项式。但再次，和之前一样，它们不是独立的。所以它们之间的关系是什么？嗯，让我们试试，让我们计算 y 的平方。所以 y 的平方是 p 的平方乘以 Weierstrass 函数的平方，所以 p 的平方是 x2，而 Weierstrass 函数的平方是 x1 的三次多项式。所以这是

**[00:40:30–00:41:53]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

> for x1 cubed minus g2, x1 minus g3. So this function solves the KdV equation, which is when g2 and g3 can be explicitly computed. So the way to prove it, you... Expand left-hand side and right-hand side and x near 0. You make sure that all singular terms agree. And then the left-hand side minus the right-hand side has no more singularities on x. Therefore, it's a constant. And if you adjust constant so that this constant will be 0. So G2 and G3 are expressed in terms of the fourth and the sixth Eisenstein series.

x1 的三次方减去 g2、x1 减去 g3。所以这个函数解 KdV 方程，这是当 g2 和 g3 可以显式计算时。所以证明它的方法是，你……在 x 接近 0 时展开左边和右边。你要确保所有奇异项都一致。然后左边减去右边在 x 上没有更多奇点了。因此，它是一个常数。如果你调整常数使得这个常数为 0。所以 G2 和 G3 用第四和第六 Eisenstein 级数来表示。

**[00:41:55–00:42:20]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

> All right, so this is the equation which replaces this quadratic which we had in the local picture. Now, if you expand this cubic polynomial in terms of its roots, well, near each of the roots, you'll have the same story, and there is a fourth, so the fourth point, the fourth singularity.

好，所以这就是取代我们在局部图景中那条二次方程的方程。现在，如果你按根来展开这个三次多项式，嗯，在每个根附近，你会得到同样的故事，而且还有第四个，所以第四个点，第四个奇点。

**[00:42:20–00:43:30]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

> which is actually an interesting one for this system is when x1 goes to infinity. So now, so my phase space, if you like, so my phase space is a complex surface which, whose affine part, so there is a part of it which is described by this equation to the extent that This equation is not all of the elliptic curve. So the elliptic curve is compact, and this equation describes the complement to a point. So this is the algebraic curve. So I need to either projectivize this equation, make a homogeneous equation of degree 3.

对这个系统来说实际上很有趣的一个是当 x1 趋于无穷时。所以现在，所以我的相空间，如果你愿意，所以我的相空间是一个复曲面，它的仿射部分，所以它有一部分由这个方程描述，而到这个程度这个方程并不是整条椭圆曲线。所以椭圆曲线是紧的，而这个方程描述的是去掉一个点的补集。所以这是代数曲线。所以我需要要么把这个方程射影化，做成一个三次齐次方程。

**[00:43:30–00:44:17]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

> or just say that I'm adding a point. And so when I'm adding some points, I will partially compactify the surface and the net result, and this is where I'm actually heading, is that, right, so this is a complex surface, right, so this is a surface. It's a two-dimensional, two complex-dimensional manifold. And now I want to represent this two-dimensional manifold as a fibration.

或者就说明我在添加一个点。所以当我添加一些点时，我会部分紧化这个曲面，而净结果是，这也正是我要去的地方，就是，对，所以这是一个复曲面，对，所以这是一个曲面。它是一个二维的、复二维的流形。现在我想把这个二维流形表示成一个纤维化。

**[00:44:18–00:44:57]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

> over one complex dimensional base, so it's a base of complex dimension 1, fibers which will be also of complex dimension 1, and the fibers being elliptic curves, but now the complex structure of these elliptic curves will vary, will depend on the point on the base. And so let me just, I will just massage this equation so that you will see how it goes.

到一维复的基底上，所以这是一个复维数为 1 的基底，纤维也将是复维数为 1 的，而这些纤维是椭圆曲线，但现在这些椭圆曲线的复结构会变化，会依赖于基底上的点。所以让我只是，我会只是摆弄一下这个方程，这样你们就会看到它是怎么进行的。

**[00:44:57–00:45:29]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

> Remember that we had the Hamiltonian. So the Hamiltonian H expressed in terms of my invariants is simply X2 plus nu squared X1. So now I substitute this into the equation. So I say that Y squared is equal to H minus nu squared X1. I put 4.

记得我们有哈密顿量。所以用我的不变量表示的哈密顿量 H 就是 X2 加上 nu 的平方 X1。所以现在我把这个代入方程。所以我说 Y 的平方等于 H 减去 nu 的平方 X1。我放上 4。

**[00:45:33–00:46:22]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

> I'm tired of writing x1, so let me erase index 1. So now x is x1. So e1, e2, e3 are the roots of this polynomial. So just like g2 and g3 are Eisenstein series, e1, e2, e3 are some theta constants. They sum up to 0. So now think of this equation as follows. Let me rescale h and call it nu squared times u.

我厌倦了写 x1，所以让我擦掉下标 1。所以现在 x 就是 x1。所以 e1、e2、e3 是这个多项式的根。所以就像 g2 和 g3 是 Eisenstein 级数一样，e1、e2、e3 是一些 theta 常数。它们之和为 0。所以现在把这个方程按如下方式看待。让我重新标度 h，把它称为 nu 的平方乘以 u。

**[00:46:24–00:47:22]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

> So then, this will look like 4 nu squared U minus X, and then this thing. And so, when I fix the value of my Hamiltonian, of the energy function, the fiber, so this set of all points in the phase space which have the same energy, is a solution of this equation. And now this deformation slash resolution consist of adding a point at infinity. So I'm just adding a point x going to infinity and y going to infinity as x squared separately for different use. So I'm doing this, I'm doing the opposite to the, I forgot what it's called, reduced suspension, right?

那么，这会看起来像 4 nu 的平方 U 减去 X，然后是这个东西。于是，当我固定我的哈密顿量、能量函数的值时，纤维，也就是相空间中所有具有相同能量的点的集合，是这个方程的一个解。现在这个形变斜杠消解包含在无穷远处添加一个点。所以我只是添加一个点，x 趋于无穷，而 y 趋于无穷时像 x 的平方，分别对不同的 u。所以我在做这个，我在做与那个相反的事，我忘了它叫什么，约化悬挂，对吧？

**[00:47:24–00:47:53]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

> No, not, I'm not, okay, not that opposite, not that opposite, I'm just, I'm doing, I'm making a refined suspension, refined suspension, so I'm making a suspension, different suspension over different points on the brain. So I'm coming back to, okay, in other words, if I just take the affine curve given by this equation, well, so this is, so y squared equals polynomial of degree 4.

不，不是，我不是，好，不是那个相反，不是那个相反，我只是，我在做，我在做一个精化悬挂，精化悬挂，所以我在做一个悬挂，在底空间上的不同点处做不同的悬挂。所以回到，好，换句话说，如果我只是取由这个方程给出的仿射曲线，嗯，所以这是，所以 y 的平方等于四次多项式。

**[00:47:53–00:48:38]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

> You know that this is also an elliptic curve, but it's a fine curve, so it's an elliptic curve missing two points now. So I'm adding back in those two points, compactifying the fibers. So now the complex structure of this elliptic curve depends on U. It depends on the cross ratio of U, E1, E2, E3, and so it will degenerate.

你知道这也是一个椭圆曲线，但它是一条仿射曲线，所以它现在是一条缺少两个点的椭圆曲线。所以我把这两个点加回去，紧化纤维。所以现在这条椭圆曲线的复结构依赖于 U。它依赖于 U、E1、E2、E3 的交比，所以它会退化。

**[00:48:39–00:49:15]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

> four points on the base. If I compactify, I can compactify the base by adding the point of infinity, so that way I will make it CP1, and there are points E1, E2, E3, where my fibers degenerate. So all this we see once we complexify the problem.

底上的四个点。如果我紧化，我可以通过添加无穷远点来紧化基底，这样我就能把它变成 CP1，而有点 E1、E2、E3，在这些点处我的纤维退化。所以所有这些，我们一旦把问题复化就能看到。

**[00:49:15–00:49:44]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

> because over different points, the fibers degenerate in different ways, and you cannot see that if you only look at the real slice. Elliptic curves behave in a kind of irregular way if you try to slice them on the real, if you look only on the real points, but once you complexify, everything becomes regular and beautiful.

因为在不同点上方，纤维以不同方式退化，而如果你只看实切片，你就看不到这一点。如果你试图在实轴上切它们，如果你只看实点，椭圆曲线的行为会有点不规则，但一旦你复化，一切都会变得规则而美丽。


## §5 Krichever Lax 表示与复化 2d Yang–Mills 的回顾

**[00:49:44–00:50:57]** §5 Krichever Lax 表示与复化 2d Yang–Mills 的回顾 · `ChN §5 p.15` · 构造

> persists for all Ns, not just N equals to 2. But to see that, we need to describe the Lax presentation for elliptic Calogero-Moser system, and it was found by Igor Krichever in 1980. Maybe earlier, but that's when it was published. By doing, by finding this Lax presentation, Krichever actually discovered what later became known as Hitchin systems. And now, in the framework of these lectures, when things are related to gauge theories, I will present this construction as the analog of the construction we had yesterday for two-dimensional Yang-Mills theory, but after we've complexified something.

对所有 N 都成立，而不只是 N 等于 2。但要看到这一点，我们需要描述椭圆 Calogero–Moser 系统的 Lax 表示，它是由 Igor Krichever 在 1980 年发现的。也许更早，但那是它发表的时候。通过这样做，通过找到这个 Lax 表示，Krichever 实际上发现了后来被称为 Hitchin 系统的东西。而现在，在这些讲座的框架中，当事情与规范理论相关时，我会把这个构造呈现为昨天我们对二维 Yang–Mills 理论所作构造的类比，不过是在我们复化了某个东西之后。

**[00:50:57–00:51:48]** §5 Krichever Lax 表示与复化 2d Yang–Mills 的回顾 · `ChN §5 p.15` · 构造

> So let me proceed in this way. So I would claim that this is actually kind of a complexification of 2d Yang-Mills construction from yesterday. So let me very, very briefly review what we did yesterday, especially for those who arrived later, and I will avoid unnecessary details.

所以让我按这种方式进行。所以我会声称，这实际上是昨天二维 Yang–Mills 构造的某种复化。所以让我非常、非常简短地回顾我们昨天做了什么，尤其是为那些后来才到的人，我会避免不必要的细节。

**[00:51:48–00:53:02]** §5 Krichever Lax 表示与复化 2d Yang–Mills 的回顾 · `ChN §5 p.15` · 构造

> We looked at the following infinite-dimensional symplectic manifold. So let me just call it P-infinity. It was the space of pairs E and A, where E was the function on the circle valued in this simple Lie algebra, or maybe simple Lie algebra, and A was the one form, the circle valued in the, also valued in Lie algebra, and multiplied by a finite dimensional orbit. So, okay, so the algebra was actually SU(N). The orbit was the N-1 dimensional projective space. And we were performing a symplectic reduction by the action of the group, by the loop, of the action of the loop group. So G is SU(N). And loops here are

我们看了下面这个无穷维辛流形。所以让我就叫它 P-infinity。它是偶对 E 和 A 的空间，其中 E 是圆上取值于这个单李代数、或者也许是单李代数的函数，而 A 是一个形式，圆上取值于，也取值于李代数，并乘以一个有限维轨道。所以，好，所以这个代数实际上是 SU(N)。轨道是 N-1 维射影空间。我们当时在做辛约化，通过群的作用，通过圈群的作用。所以 G 是 SU(N)。而这里的圈是

**[00:53:02–00:54:47]** §5 Krichever Lax 表示与复化 2d Yang–Mills 的回顾 · `ChN §5 p.15` · 构造

> Again, so these are arbitrary maps of a circle into the group. These are not marked loops. There's no base point here. But the base point appears once I define the action of loop group. Okay, let me just review the action of loop group on this data. So G, which is G of X, so X is point on the circle, acts on the pair E, So this is just a pointwise conjugation, and this is the gauge transformation of a connection, and now the point Z of the orbit is acted on by evaluation at the marked point. So now we need to mark a point. Maybe I was using inverse. So my circle

又来了，所以这些是把圆映入群的任意映射。这些不是带标记的圈。这里没有基点。但一旦我定义圈群的作用，基点就出现了。好，让我只回顾圈群在这个数据上的作用。所以 G，也就是 G of X，其中 X 是圆上的点，作用在偶对 E 上，所以这只是逐点共轭，而这是联络的规范变换，现在轨道上的点 Z 通过在该标记点处求值来被作用。所以现在我们需要标记一个点。也许我是在用逆。所以我的圆

**[00:54:47–00:56:03]** §5 Krichever Lax 表示与复化 2d Yang–Mills 的回顾 · `ChN §5 p.15` · 构造

> now has a base point which I call zero and so the moment map for this combined action on the cotangent to the phase space and this finite dimensional orbit is the covariant derivative of electric field E plus delta function so it's a distribution supported at this base point and J is the finite dimensional moment map describing the embedding of CP^{N-1} into the dual space of the Lie algebra. And this is where the coupling constant appears. So let me write explicitly what is J. So if I represent this point by a sequence of complex numbers whose norm is fixed to be 1,

现在有一个基点，我称它为零，所以对这个在相空间的余切丛和这个有限维轨道上的组合作用的矩映射，是电场 E 的协变导数加上 delta 函数，所以它是一个支撑在这个基点处的分布，而 J 是有限维矩映射，描述 CP^{N-1} 到李代数的对偶空间中的嵌入。这就是耦合常数出现的地方。所以让我明确写出 J 是什么。所以如果我用一个范数固定为 1 的复数序列来表示这个点，

**[00:56:03–00:57:13]** §5 Krichever Lax 表示与复化 2d Yang–Mills 的回顾 · `ChN §5 p.15` · 构造

> Then, so this J is nu times ZI ZJ bar minus delta IJ. So this is the, it's a traceless square root of minus 1. So this is traceless anti-Hermitian N by N matrix, which is what an element of the algebra of SU(N) should be. So nu is gives you the scale of things. So that's the parameter. And so yesterday what we found was that if you solve this equation and then compute the Hamiltonian, which is the integral of a circle trace E squared, this becomes the trigonometric Calogero-Moser-Hamiltonian. So today we'll complexify.

那么，所以这个 J 是 nu 乘以 ZI ZJ bar 减去 delta IJ。所以这是，它是无迹的 square root of minus 1。所以这是无迹反厄米 N 乘 N 矩阵，这正是 SU(N) 代数的一个元素应该的样子。所以 nu 给你事物的尺度。所以那就是参数。所以昨天我们发现的是，如果你解这个方程，然后计算哈密顿量，也就是沿圆对 trace E 平方的积分，这就会变成三角 Calogero–Moser 哈密顿量。所以今天我们要复化。

**[00:57:13–00:57:48]** §5 Krichever Lax 表示与复化 2d Yang–Mills 的回顾 · `ChN §5 p.15` · 构造

> So I did not explain what was, so I said that Z2 complexifies into a circle, but I didn't say what the circle complexifies to. And so one way to complexify a circle is to make it an elliptic curve. Yes, it's a point on the projection space. You see, O is CP^{N-1}. So it's a collection, these are N complex numbers, this is the equation they obey, and they're defined up to their overall phase.

所以我没有解释什么曾是，所以我说 Z2 复化成一个圆，但我没有说这个圆复化成什么。所以把圆复化的一种方式是把它变成一个椭圆曲线。对，它是射影空间上的一个点。你看，O 是 CP^{N-1}。所以它是一组，这些是 N 个复数，这是它们满足的方程，而它们定义到整体相位为止。

**[00:57:48–00:58:30]** §5 Krichever Lax 表示与复化 2d Yang–Mills 的回顾 · `ChN §5 p.15` · 构造

> So this matrix is invariant under the isobarol phase rotation. So this is a well-defined embedding of CP^{N-1} into the space of fine-bind Hunter-Humishian matrices. So this is all you need to know. We derived it yesterday from a longer discussion, but this is all you need to know for the procedure. So we just solve this equation, U equals to 0.

所以这个矩阵在整体相位旋转下不变。所以这是 CP^{N-1} 到无迹反厄米矩阵空间中的良定义嵌入。所以这就是你需要知道的全部。我们昨天从更长的讨论中推导出了它，但这就是你为这个程序所需要知道的全部。所以我们只需解这个方程，U 等于 0。

**[00:58:30–00:59:10]** §5 Krichever Lax 表示与复化 2d Yang–Mills 的回顾 · `ChN §5 p.15` · 构造

> Substitute here, and you'll get the Hamiltonian. I want to generalize this now, okay? Yes. Yes. So you can, okay, very good point. So you can ask what will happen if you move this point in here. Nothing will change. But what will change things is that if you add two points, three points, so you can have many points, that will change the system. So this is what I said yesterday when you said it could have many lines.

代入这里，你就会得到哈密顿量。现在我想把这个一般化，好吗？对。对。所以你可以，好，很好的观点。所以你可以问，如果我把这个点移到这里会发生什么。什么都不会改变。但会改变事情的是，如果你加两个点、三个点，所以你可以有许多点，那会改变系统。所以这就是昨天当你说它可能有许多线时我说的话。


## §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数

**[00:59:11–00:59:47]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

> We can go there, but I want to briefly explain how this is generalized in this case. So I want to replace the circle by an elliptic curve. So I'm fattening the circle. And you have options how to view the analog of this phase space. So new phase space.

我们可以往那边讲，但我想简要解释一下在这种情况下这是如何推广的。那么我想把圆替换成一条椭圆曲线。也就是我在把圆加粗。至于如何看待这个相空间的类比，你有几种选择。那么新的相空间。

**[00:59:47–00:59:52]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

> is now going to be the space of pairs.

现在将要成为二元组的空间。

**[01:00:02–01:00:32]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

> Okay, I call it E, even though usually it's called phi, so E will be now, it's a bit silly to, you know, to be, okay, so this is still just a function on, so this is a two-dimensional torus, which is, which has a complex structure, but I will, I'm allowing just arbitrary functions.

好，我把它叫作 E，尽管通常它被称为 phi，所以 E 现在是，这样有点傻，你知道，就是，好吧，所以这仍然只是……上的一个函数，所以这是一个二维环面，它，它具有复结构，但我会，我允许任意函数。

**[01:00:33–01:01:05]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

> functions of Z and Z bar. So these are not meromorphic functions. Sorry, X, yeah, Z and Z bar. Let me distinguish. So the coordinate on the elliptic curve, the holomorphic coordinate will be Z, will be denoted by Z. So it's a function of Z and Z bar, function on T2, valued in complexification of my Lie algebra. So it's now valued in sl(N,C), Lie algebra. And A bar,

是 Z 和 Z bar 的函数。所以这些不是亚纯函数。抱歉，X，对，Z 和 Z bar。让我区分一下。椭圆曲线上的坐标，全纯坐标将是 Z，记作 Z。所以它是 Z 和 Z bar 的函数，是 T2 上的函数，取值于我的李代数的复化中。所以它现在取值于 sl(N,C) 李代数。而 A bar，

**[01:01:05–01:02:14]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

> will be the 0-1 connection. So really, this function is actually, it's a 1-0 form, and A-bar is 0-1 connection. This becomes important when you generalize this to arbitrary Riemann surface. On elliptic curve, you have global coordinates. global one differential so you can trivialize everything. But what's important is that the gauge group will act in a way which depends on the choice of a complex structure. So now I will explain what this means. So I'm just complexifying ingredients and kind of making it much more expensive in terms of the number of degrees of freedom.

将是 0-1 联络。所以实际上，这个函数其实是 1-0 形式，而 A-bar 是 0-1 联络。当你把它推广到任意黎曼曲面时，这一点就变得重要了。在椭圆曲线上，你有全局坐标，全局的一微分，所以你可以把一切都平凡化。但重要的是，规范群的作用方式将取决于复结构的选择。那么现在我来解释这是什么意思。所以我只是在把各组成部分复化，并且在自由度数目方面让它昂贵得多。

**[01:02:14–01:02:46]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

> Now, what is OC? So OC is a complexification of CP^{N-1}. So here we had Z, the vector, Z vector, so Z was DC to the N, and as in Andrei's lecture, so Z was non-zero, considered up to the overall scaling, which I fixed partially by requiring that the norm was equal to 1.

那么，OC 是什么？OC 是 CP^{N-1} 的复化。这里我们有 Z，向量，Z 向量，所以 Z 曾是 DC to the N 中的，而且正如 Andrei 的讲座中那样，Z 是非零的，按整体缩放来考虑，我通过要求范数等于 1 部分地固定了这个缩放。

**[01:02:46–01:04:03]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

> So now, complexifying this means making Z and Z-bar independent. So O is now the space of pairs Z in C to the N, W in C to the N dual, in the dual space, such that the value of W on Z, so this is the analog of this norm, is equal to 1. up to the scaling. So here we had U1 and U1 becomes C star. One way to complexify U1 is to make it C star. So C star acts simply by scaling Z and W in the opposite way. Okay, so now we can define the analog of J. So make it into a matrix of the form ZIWJ.

那么现在，做复化意味着让 Z 和 Z-bar 相互独立。所以 O 现在是由对组成的空间，其中 Z 在 C to the N 中，W 在对偶空间 C to the N 的对偶中，使得 W 在 Z 上的值，也就是这个范数的类比，等于 1，模去缩放。所以这里我们曾有 U1，而 U1 变成 C star。把 U1 复化的一种方式就是把它变成 C star。C star 的作用就是反向缩放 Z 和 W。好，那么现在我们可以定义 J 的类比。把它写成一个形如 ZIWJ 的矩阵。

**[01:04:03–01:05:26]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

> minus W delta ij times nu, maybe square root of minus 1, but it doesn't matter. So this is simply a traceless n by n matrix, element of the Lie algebra of SL(N). And so now I want to make a group of maps of T2 to the complexification of my group, so the group SL(N) acts on this phase space, and it acts as follows. So I need to mark a point, let me call it point Z equals to zero, and so now G of Z and Z bar acts on the quadruple E A bar equivalence class of ZW by, again, pointwise conjugation of E

减去 W delta ij 乘以 nu，也许还要乘上 square root of minus 1，但这不重要。所以这只是一个无迹的 n by n 矩阵，是 SL(N) 李代数的元素。那么现在我想构造从 T2 到我的群的复化的映射构成的群，于是群 SL(N) 作用在这个相空间上，它的作用如下。所以我需要标出一个点，让我称它为点 Z 等于零，那么现在 G of Z and Z bar 作用在四元组 E、A bar、ZW 的等价类上，具体来说，又是对 E 做逐点的共轭

**[01:05:32–01:06:16]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

> So here is where we use the complex structure. So we put here the Dolbeault operator. So I'm only differentiating with respect to Z bar. I'm not touching Z coordinate here. And I evaluate G at its mark point zero. And this is how I act on Z and W. So the action at orbit is by evaluation at this point. So now we need to compute the momentum map.

这里就是用到复结构的地方。我们在这里放上 Dolbeault 算子。所以我只对 Z bar 求导。我这里不动 Z 坐标。然后我在它的标记点零处取值 G。这就是我作用在 Z 和 W 上的方式。所以作用在轨道上就是通过在该点处取值。那么现在我们需要计算矩映射。

**[01:06:16–01:07:12]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

> and perform the reduction. I will do it here. By the way, we don't have a clock today. What is the timing? Perfect. Okay, so the moment map is, we will compute it maybe in the exercise session. So this is the complexification version of the covariant derivative or divergence of the electric field plus the same delta function, but now it's a two-dimensional delta function.

并进行约化。我就在这里做。顺便说一下，今天我们没有钟。现在几点了？好极了。好，那么矩映射是，我们也许会在习题课上计算它。所以这是协变导数或电场散度的复化版本，再加上同样的 delta 函数，但现在它是二维 delta 函数。

**[01:07:16–01:08:22]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

> And so we want to solve this equation and divide by the action of the group. So how to solve this equation? Well, as yesterday, the trick is to find the representative normal form for A bar. So what is the canonical form you can make the 0-1 connection on a trivial bundle look like by performing the complex gauge transformation. So there is a theory by Atiyah, so it's a kind of complexified version of the Floquet-Lyapunov theory, which says that the generic A bar, generic, can be brought to the diagonal constant form, where alpha i's are now complex parameters and they are constants, as z bar, z, z bar are concerned. So there is a gauge.

所以我们要解这个方程，并除以群的作用。那么怎么解这个方程呢？嗯，和昨天一样，诀窍是找到 A bar 的代表标准形。那么通过作复规范变换，你能让平凡丛上的 0-1 联络变成什么样的典范形式呢？有一个 Atiyah 的理论，它是一种复化版本的 Floquet–Lyapunov 理论，它说一般的 A bar，一般的，可以被化到对角常值形式，其中 alpha i 现在是复参数，并且它们是常数，就 z bar、z、z bar 而言。所以存在一个规范。

**[01:08:26–01:09:29]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

> It's only true for generic A-bars, so it means that if you pick one with probability 1, this is true. But of course, you might be unlucky, and if you're unlucky, then something interesting happens. You could always diagonalize it, but the diagonal components need not be connections on the trivial U-1 bundles. So they could have non-trivial first Chern classes. So this is interesting for applications in condensed matter physics, particularly related to the physics of graphene. But I will not talk about this today. I just wanted to make Pasha wake up. Diagonalize means diagonalize. It means direct sum. Yes, direct sum of line bundles.

这只对一般的 A-bar 成立，所以意思是，如果你以概率 1 选一个，它就是成立的。但当然，你可能会不走运，如果你不走运，那么有趣的事情就会发生。你总可以对角化它，但对角分量不一定是平凡 U-1 丛上的联络。所以它们可以有非平凡的第一陈类。所以这对于凝聚态物理中的应用很有意思，尤其是与石墨烯物理相关的应用。但今天我不讲这个。我只是想把 Pasha 弄醒。对角化就是对角化。它意味着直和。对，线丛的直和。

**[01:09:29–01:10:46]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

> So it means that the rank N vector bundle of trivial degree which A-bar represented generically splits as a sum of line bundles of degree 0. And these alphas are, so the alphas represent those line bundles. These are the stable bundles. These are ITM bundles. I don't exclude them. I'm taking them. I exclude not ITM bundles. What I said, it's not always true, but this is what I'm going to work with. What, sorry? Semi-stable. No, semi-stable. These are semi-stable bundles. Because they have sub-bundles, obviously. And they slope zero. So they all slope. This is slope zero, and the sub-bundles are slope zero.

所以意思是，A-bar 一般所表示的平凡次数的秩 N 向量丛，分裂为次数为 0 的线丛之和。而这些 alpha 是，alpha 代表那些线丛。这些是稳定丛。这些是 ITM 丛。我不排除它们。我取它们。我排除的不是 ITM 丛。我所说的，它并不总是成立，但这就是我要处理的。什么，抱歉？半稳定。不，半稳定。这些是半稳定丛。因为它们显然有子丛。而且它们的斜率为零。所以它们斜率都是。这是斜率为零，而子丛的斜率为零。

**[01:10:46–01:11:58]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

> Okay, in practical terms, all I'm saying is that by complex gauge transformation, I can make almost every A-bar diagonal matrix with constant coefficients. And as yesterday, there are remaining gauge transformations of the form, so these are diagonal matrices whose diagonal entries are now periodic functions of z and z bar. So how do you construct a periodic function? So you can either make a combination z minus z bar divided by tau minus tau bar times 2 pi i an integer. So this is invariant under the shifts of z. Remember, we have shifts of z by integer or tau times an integer. So the shifts by integer don't change z minus z bar.

好，实际地说，我想说的就是，通过复规范变换，我可以让几乎每个 A-bar 变成常系数的对角矩阵。和昨天一样，还存在形式的剩余规范变换，具体来说就是对角矩阵，其对角元现在是 z 和 z bar 的周期函数。那么如何构造周期函数呢？你可以取组合 (z 减 z bar) 除以 (tau 减 tau bar) 乘以 2 pi i 的整数倍。所以它在 z 的平移下不变。记住，我们有 z 平移整数或平移 tau 乘整数。所以平移整数不改变 z 减 z bar。

**[01:11:58–01:12:30]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

> shifts by tau times an integer will shift this whole combination by an integer. So e to the 2 pi i is that, or z tau bar minus z bar tau divided by tau minus tau bar. Question? No question. Okay, so these transformations will shift alphas by the z bar derivative of that.

而平移 tau 乘整数将把这个整个组合平移一个整数。所以 e 的 2 pi i 次方就是那个，或者 (z tau bar 减 z bar tau) 除以 (tau 减 tau bar)。有问题吗？没有问题。好，所以这些变换将把 alpha 平移那个量的 z bar 导数。

**[01:12:30–01:13:54]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

> So it will be 2 pi i tau minus tau bar, ni plus mi tau. So it is convenient to introduce variables xi, which are tau2, remember tau2 is the imaginary part of tau, divided by pi alpha i. So these variables will be defined up to the shifts. by an integer or integer times tau. Okay, so that's just, so that partially uses almost all of my gauge symmetry. Now we need to solve this equation with a bar of this form. So we do it analogously to the way we were doing it on the circle. So in the braces where a bar is diagonal, we look at the equations for

所以它将是 2 pi i tau 减 tau bar，ni 加 mi tau。所以引入变量 xi 很方便，它们等于 tau2，记住 tau2 是 tau 的虚部，除以 pi alpha i。所以这些变量将在平移整数或整数乘 tau 的意义下定义。好，所以那只是，所以那部分地用到了我几乎所有的规范对称性。现在我们需要解这个 A bar 具有这种形式的方程。我们类比在圆上做的方式来做。所以在 A bar 是对角的基里，我们看关于……的方程

**[01:13:54–01:14:58]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

> The associated matrix elements of E. So when I is equal to J, the equation is simply that. So it says that the diagonal matrix element of E is holomorphic outside zero and has only a pole of the first order. So the equation d bar equals delta function is solved by a meromorphic function of the first order pole.

E 的相应矩阵元。所以当 I 等于 J 时，方程就是那个。也就是说，E 的对角矩阵元在零以外是全纯的，并且只有一阶极点。所以 d bar 等于 delta 函数的方程由具有一阶极点的亚纯函数解出。

**[01:15:11–01:15:49]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

> Now, this is the complexification of requirement that you have a, of a, so this is, it's a complex analog of the equation we solved, but maybe without paying much attention to it. So if you do it on a circle, the same thing. So you have the, so this is for comparison. You see, to have a pole in complex world is analogous to have a jump in the real world.

现在，这是对拥有一个……一个……的要求的复化，所以这是，它是我们解过的方程的复类比，不过也许当时没太注意。如果在圆上做，也是一样。所以你有，这是用来对比的。你看，在复的世界里有一个极点，类比于在实的世界里有一个跳跃。

**[01:15:50–01:16:28]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

> So in the real world, this equation says that EII is constant outside x equals to 0, and it has a jump, so the value, let's say, minus 0 and plus 0 is equal to JII. So if your function is a constant and has a jump, it means that the jump should vanish.

所以在实的世界里，这个方程说 EII 在 x 等于 0 以外是常数，并且它有一个跳跃，所以这个值，比如说在负 0 和正 0 处，等于 JII。所以如果你的函数是常数并且有跳跃，那就意味着这个跳跃应当消失。

**[01:16:30–01:16:59]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

> This is precisely analogous to the fact that if you have a function on elliptic curve, it has only first order pole at one point, this pole has to be zero, the residue is zero, and function is actually constant everywhere. So this is the complexification of that theory. So JII is equal to zero, and EII, which I will call PI, is a constant.

这正类比于这样一个事实：如果你在椭圆曲线上有一个函数，它在一个点只有一阶极点，那么这个极点必须为零，留数为零，函数实际上处处是常数。所以这是那个理论的复化。所以 JII 等于零，而 EII，我把它叫作 PI，是一个常数。

**[01:17:01–01:18:14]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

> Okay, now let's analyze what is JII. So this is my matrix J, and so JII is square root of minus 1 nu times ZiWi minus 1. And so this equation, saying that this is equal to 0, implies that ZiWi is equal to 1 for all i. And now just like on the circle, We have one more remaining, not one more, but we have other remaining transformations when G is diagonal T1, Tn, when Ti's are in C star, of course product is equal to 1. And so by those transformations, I can make Z equals 1 and W equals 1. So now, let's solve this equation when I is not equal to J.

好，现在我们来分析 JII 是什么。这是我的矩阵 J，所以 JII 是 square root of minus 1 nu 乘以 (ZiWi 减 1)。所以这个方程，说它等于 0，就意味着对所有 i 有 ZiWi 等于 1。现在就像在圆上一样，我们还有一个剩余，不是还有一个，而是当 G 是对角矩阵 T1、Tn 时我们有其他剩余变换，其中 Ti 在 C star 中，当然乘积等于 1。通过这些变换，我可以让 Z 等于 1、W 等于 1。那么现在，我们来解 I 不等于 J 时的方程。


## §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维

**[01:18:15–01:19:31]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

> so now things are interesting because now outside the origin the solution for EIJ is simply the exponent so it's minus Z bar alpha I minus alpha J I can make it to make my life slightly easier I can put it Z minus Z bar here times some function let me call it L LIJ, which is only allowed to depend on Z. Now, this function should have a pole of first order at zero, so LIJ should have the pole J and J close to zero, and it should also have now some automorphic properties that, well, it should be periodic with the shift of Z by 1, and the shift of Z by tau

所以现在事情有意思了，因为现在在原点之外 EIJ 的解就是指数，所以是负 Z bar alpha I 减 alpha J。我可以让它让我的日子稍微好过一点，我可以在这里放上 Z 减 Z bar 乘以某个函数，让我叫它 L，LIJ，它只被允许依赖于 Z。现在，这个函数在零处应该有一阶极点，所以 LIJ 应该有极点 J，并且 J 接近零，而且它现在还应具有某些自守性质，也就是，它应该在 Z 平移 1 和 Z 平移 tau 下是周期的

**[01:19:34–01:20:46]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

> should precisely compensate the non-invariance of this exponential prefactor. So it should be e to the tau bar minus tau times alpha minus alpha j. Now what is jij? jij, now we simplified z, is simply square root of minus 1 nu 1 divided by z. So it's times 1 minus delta ij. Okay, so these three properties Fix L uniquely, and that's the Krichever-Lax matrix. So Lij of Z up to, so it's the theta, it's the odd theta function. Okay, so just like Andrei, I will not write the argument. I will not write the subscript. It's the odd one of Z plus Xi minus Xj.

应该恰好补偿这个指数前因子的非不变性。所以它应该是 e 的 tau bar 减 tau 乘以 alpha 减 alpha j 次方。现在 jij 是什么？jij，现在我们把 z 简化了，就是 square root of minus 1 nu 乘以 1 除以 z。所以它乘以 (1 减 delta ij)。好，所以这三个性质唯一地固定了 L，这就是 Krichever–Lax 矩阵。所以 Lij(Z) 在相差……的意义下，就是 theta，它是奇 theta 函数。好，就像 Andrei 一样，我不写自变量。我不写下标。它是 Z 加 Xi 减 Xj 的奇 theta 函数。

**[01:20:46–01:22:02]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

> when x is introduced here, divided by theta of z, theta of xi minus xj, square root of minus 1 mu, theta prime of 0, to make sure that the residue is the right one. Okay, so the new phenomenon is now that unlike the trigonometric case when We had the analog, so this electric field E, which when you solve for it, it has the analog of this exponential dependence, but the prefactor, which was responsible for the Lax operator, essentially had no interesting dependence on the position of the circle. Now this function has an interesting z-dependence, which leads to the following beautiful fact.

当 x 在这里被引入时，除以 theta of z、theta of xi minus xj、square root of minus 1 mu、theta prime of 0，以确保留数是正确的。好，那么新的现象现在是，不像三角情形那样，当时我们有类比，这个电场 E，当你解出它时，它具有这种指数依赖的类比，但那个负责 Lax 算子的前因子，本质上对圆上的位置没有任何有趣的依赖。现在这个函数有着有趣的 z 依赖，这引出了下面这个美妙的事实。

**[01:22:02–01:22:36]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

> that, okay, so first of all, so if I now look at E, the electric field, and compute its Casimir, well, okay, so the electric field itself has both Z and Z-bar dependence, but the invariant, so if I compute the Casimir, actually has no Z-bar dependence, it depends only on Z, and of course it follows from this equation.

也就是说，好，首先，如果我现在看 E，这个电场，并计算它的 Casimir，嗯，好，电场本身同时依赖 Z 和 Z bar，但那个不变量，所以如果我计算 Casimir，它实际上没有 Z bar 依赖，它只依赖于 Z，当然这是由这个方程推出的。

**[01:22:36–01:23:23]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

> But it has a, it has a pole. So it's a meromorphic function of Z with now second order pole at Z equals to zero. Now the space of meromorphic functions which have a pole of second order at one point on the elliptic curve is two-dimensional. So they, so such functions, all such functions can perform the Weierstrass function.

但它有一个，它有一个极点。所以它是 Z 的亚纯函数，现在在 Z 等于零处有二阶极点。椭圆曲线上在一个点有二阶极点的亚纯函数构成的空间是二维的。所以它们，所以这样的函数，所有这样的函数都可以由 Weierstrass 函数构成。

**[01:23:23–01:24:37]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

> function, times some constant, plus another constant. And so this other constant, so this first constant is computable, and it's proportional to nu squared, and the other constant is precisely the Hamiltonian, precisely this Hamiltonian H. So now, if we go back to the large phase space, which was the space of E, A bar, and so on, and start the classical evolution generated by the Hamiltonian, which is the regularized, kind of averaged version of Tr E^2. So essentially the second order pole, because it is meromorphic, allows the integral, the principal value integral of Tr E^2 to be well defined. You see the function.

函数乘以某个常数，再加上另一个常数。于是这另一个常数，所以第一个常数是可计算的，它正比于 nu 的平方，而另一个常数恰好就是哈密顿量，恰好就是这个哈密顿量 H。那么现在，如果我们回到大的相空间，也就是 E、A bar 等等的空间，并开始由这个哈密顿量生成的经典演化，这个哈密顿量是 Tr E^2 的正则化的、某种程度上平均化的版本。所以本质上是二阶极点，因为它是亚纯的，使得积分，Tr E^2 的主值积分，能够良好定义。你看这个函数。

**[01:24:38–01:25:16]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

> So dz, dz bar over z squared. So the principal value means that I'm integrating over the complement of a small disk, small round disk. So actually it doesn't have to be round. So the fact that it has a pole is compensated by the fact that this, if I first integrate over the angles, I get zero. So a singular part disappears.

所以是 dz，dz bar over z squared。主值意味着我在一个小圆盘的补集上积分，小的圆盘。其实它不必是圆的。所以它有极点这一事实被这个事实补偿了，就是如果我首先对角变量积分，我得到零。所以奇异部分消失了。

**[01:25:16–01:26:35]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

> and so this is a well-defined Hamiltonian which defines a simple evolution on this infinite dimensional space of E, A bar, etc. and then we project by the action of the of the of the gauge group and produce the highly non-trivial evolution of the of the elliptic Calogero-Moser particles so we can now exhibit The algebraic integrable structure of this phase space of the system using what we've learned. Namely, this phase space now has the structure of a fibration over n-dimensional base with fibers being abelian varieties. So these are the complexified, again, one of the possible complexifications

所以这是一个良好定义的哈密顿量，它在这个 E、A bar 等等的无限维空间上定义了一个简单的演化，然后我们按规范群的作用作投影，就产生了椭圆 Calogero–Moser 粒子的高度非平凡演化，所以我们现在可以利用所学到的东西来展示这个系统的这个相空间的代数可积结构。也就是说，这个相空间现在具有一个在 n 维底空间上的纤维化结构，纤维是阿贝尔簇。所以这些是复化的，再说一次，是可能的复化之一

**[01:26:37–01:27:17]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

> of Liouville-Toray or Friel integrable systems. So what are these abelian varieties and what is this fibration? The fibration is defined as follows. We want to extract as much as possible from this electric field or from this Lax operator. And so the spectral invariance of this Lax operator will be conserved quantities.

即 Liouville-Toray 或 Friel 可积系统的。那么这些阿贝尔簇是什么，这个纤维化又是什么？纤维化的定义如下。我们想从这个电场或从这个 Lax 算子中尽可能多地提取信息。于是这个 Lax 算子的谱不变量将成为守恒量。

**[01:27:17–01:27:52]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

> because on this infinite dimensional space, any flow generated by suitably regularized Casimir of the electric field will produce a flow which commutes with the flow generated by Tr E^2 because anything which is built out of electric field, Poisson commute.

因为在这个无限维空间上，任何由电场的适当正则化的 Casimir 生成的流，都会产生一个与 Tr E^2 生成的流对易的流，因为任何由电场构造出来的东西，都 Poisson 对易。

**[01:27:52–01:28:24]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

> with each other. So these are commuting flows, and because we're reducing by the gauge transformations which don't touch the spectral invariants of E, that's the source of conserved quantities and the integrals of motion. But now, because we got something which depends on the point on the elliptic curve, the spectral invariants vary from point to point.

彼此之间。所以这些是对易的流，而且因为我们按不触及 E 的谱不变量的规范变换作约化，那就是守恒量和运动积分的来源。但现在，因为我们得到了依赖于椭圆曲线上点的东西，谱不变量逐点变化。

**[01:28:25–01:29:40]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

> is, which is convenient to study, is the spectral curve. So this is the set, the vanishing locus of the characteristic polynomial of L of Z. So it's a curve which leaves in, so where does it leave? It leaves, so we have elliptic curve P, we have a back point Z equals to zero when L has a pole, so that means that So, over generic point of elliptic curve, this equation has N solutions. It's time, okay. But over point Z equals to zero, something happens because L has a pole. And so, but the residue at this pole is the matrix of a special form. So it's a matrix which has, it's a difference of the scalar matrix and the matrix of rank 1.

是，便于研究的是，谱曲线。所以这是集合，L of Z 的特征多项式的零点集合。所以它是一条位于……的曲线，它位于哪里？它位于，我们有椭圆曲线 P，我们有一个点 Z 等于零，此时 L 有一个极点，所以这意味着，在椭圆曲线的一般点上，这个方程有 N 个解。是时候了，好。但在点 Z 等于零处，发生了某些事情，因为 L 有极点。所以，但这个极点处的留数是具有特殊形式的矩阵。所以它是一个矩阵，它具有，它是一个标量矩阵与一个秩 1 矩阵之差。

**[01:29:43–01:30:33]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

> and so if you shift well there is a way to okay I will not say it in full detail today so there is a way to So this curve sits in the partial complexification of T star of E minus the point. So there is some, a little bit of blow up you need to do to resolve the structure near Z equals to zero. And the point is that this is, so the claim is that this is genus N-1 curve, which covers

所以如果你平移，嗯，有一种办法去，好吧，今天我不详细讲这个，所以有一种办法去。所以这条曲线坐落于 T star of E minus the point 的部分复化中。所以你需要做一些，一点点吹起，来解决 Z 等于零附近的结构。而关键是，这是，所以断言是这是一条亏格 N-1 的曲线，它覆盖

**[01:30:33–01:31:14]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

> essentially covers the elliptic curve. And so the Jacobian of, yes, sorry, and so it depends, so this polynomial, so this is a polynomial of lambda and the meromorphic function of z. So as a polynomial, it has, you know, n-1 non-trivial coefficients. Each coefficient is a meromorphic function of z. There are only so many functions with the singularity at the point z equals to zero.

本质上覆盖椭圆曲线。所以……的雅可比，对，抱歉，所以它依赖于，所以这个多项式，这是 lambda 的多项式，并且是 z 的亚纯函数。所以作为多项式，它有，你知道，n-1 个非平凡系数。每个系数是 z 的亚纯函数。在点 z 等于零处具有奇性的函数只有那么多。

**[01:31:14–01:31:47]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

> So you can count how many parameters you actually have, and you get precisely N parameters. And so let me call them collectively U. So these are the coefficients, the free coefficients in this polynomial. And so for any value of U, you have a specific curve, and this Jacobian is essentially the fiber of this fibration.

所以你可以数一数你实际有多少参数，你会恰好得到 N 个参数。所以我一起把它们叫作 U。这些是系数，这个多项式中的自由系数。所以对任何 U 的值，你有一条特定的曲线，而这个雅可比本质上就是该纤维化的纤维。

**[01:31:48–01:32:19]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

> So this Jacobian, it already has a genus N-1. So there is one more degree of freedom missing, which is elliptic curve itself, which corresponds to the center of mass, which we discussed earlier. Okay, so this is only one of the many, many examples of critical systems which have a lax representation.

所以这个雅可比已经具有亏格 N-1。所以还缺一个自由度，就是椭圆曲线本身，它对应于我们之前讨论过的质心。好，那么这只是具有 Lax 表示的众多，众多例子中的一个。


## §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价

**[01:32:19–01:33:22]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

> with the spectral parameter. And so I gave, in this case, I gave a gauge theory description of that. The other systems, which, for example, the base curve, instead of being elliptic curve with one point, is genus zero curve with many points, are also possible, and they are the complexification of the of the system, which you will get by marking several points on the circle. So, starting the day after tomorrow, we will be describing a completely different story, which will, I mean, look like, start as a different story, which, with origin and gauge theory, but the endpoint will be exactly that structure. So, we will recover these integral systems, both classical and quantum.

带谱参数的。所以在这个情形中，我给出了它的规范理论描述。其他系统，比如基曲线不是带一个点的椭圆曲线，而是带许多点的亏格零曲线，也是可能的，它们是这个系统的复化，通过在圆上标出几个点你会得到这个系统。所以，从后天开始，我们将描述一个完全不同的故事，它将会，我的意思是，看起来像是，从一个不同的故事开始，其起源在规范理论中，但终点恰好是那个结构。所以，我们将恢复这些经典和量子的可积系统。

**[01:33:22–01:34:20]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

> from doing something like probability theory on some finite, I mean infinite, but filtered sets, and the asymptotics of the expectation values in this probability problem will be described by this system. So, questions? Yes. Yeah, let's try to ask this question on Thursday.

从在某些有限的，我是说无限的，但经过滤的集合上做某种类似概率论的事情，而这个概率问题中期望值的渐近行为将由这个系统来描述。那么，有问题吗？好的。对，我们试着在周四问这个问题。

**[01:34:21–01:34:51]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

> I mean, sorry, so the story which I will present will recover this as a result of doing some limit-shaped computation in ordinary cohomology theory. So this is not related to the elliptic genus, at least in the story which I know. So that story which I know has the elliptic version.

我的意思是，抱歉，所以我要讲的故事将通过在普通上同调理论中做某种极限形式的计算来恢复这个结果。所以这与椭圆亏格无关，至少在我知道的故事里是这样。所以我所知道的这个故事有椭圆版本。

**[01:34:51–01:35:14]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

> But that ellipticity goes into the direction of the double elliptic system that Kolya mentioned. So you see here, the fact that the P dependence is rational has to do with the fact that this is related to the cohomology theory. If I go to K theory, the P dependence will become trigonometric. And if I go to elliptic, the P dependence will become elliptic.

但这种椭圆性会朝着 Kolya 提到的双椭圆系统的方向发展。所以你看到这里，P 依赖是有理的这一事实，与它和上同调理论相关这一事实有关。如果我转到 K 理论，P 依赖将变成三角的。如果我转到椭圆，P 依赖将变成椭圆的。

**[01:35:15–01:35:41]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

> But actually, calling this double elliptic is actually the wrong name. So people, I mean, I'm partially responsible for that. The truth of the matter is that once you start making both the fiber and the base elliptic, it's very hard to keep track of who is fibered over who. So in the simplest case, already there's the system of one degree of freedom, N equals to 2.

但实际上，把它叫作双椭圆其实是个错误的名字。所以人们，我的意思是，我对此负部分责任。事实是，一旦你开始把纤维和底空间都变成椭圆的，就很难追踪谁纤维化在谁之上。所以在最简单的情形中，已经有一个自由度的系统，N 等于 2。

**[01:35:42–01:36:06]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

> It turns out that the total space is the abelian variety which is the Jacobian of a curve of genus 2. And so you can locally think of it as describing the fibration of one elliptic curve over another elliptic curve. So it has the moduli of both elliptic curves and the point on one of the curves which describes how you shift over one curve and going around another.

结果表明，全空间是一个阿贝尔簇，它是一条亏格 2 曲线的雅可比。所以局部上你可以把它想成描述一条椭圆曲线在另一条椭圆曲线上的纤维化。所以它具有两条椭圆曲线的模，以及其中一条曲线上的点，这个点描述你如何沿着一条曲线平移并绕另一条曲线走一圈。

**[01:36:06–01:37:13]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

> It's not a global description. Globally, it's just the period matrix of the genus 2 curve, which kind of emerges out of this structure. And that is to be expected for high N as well. Could you please repeat why a diagonal part of E should be constant? Okay, just try to find the meromorphic function of the elliptic curve with with a single first order pole. Yes? So is this moduli space exactly the Hitchin moduli space on an elliptic curve with puncture? With one puncture. With one puncture. With one puncture, with one minimal puncture. Technically it's a minimal puncture. So the fact that the fact that the residue of L at this point is the scalar minus the rank one matrix, that's what makes it minimal. For GLN, right?

这不是一个全局描述。全局上，它只是亏格 2 曲线的周期矩阵，它某种程度上从这个结构中浮现出来。对于大的 N 这也是可以预期的。你能重复一下为什么 E 的对角部分应该是常数吗？好，只要试着找椭圆曲线上带单个一阶极点的亚纯函数。对吧？那么这个模空间恰好是带穿孔的椭圆曲线上的 Hitchin 模空间吗？一个穿孔。一个穿孔。一个穿孔，带一个极小穿孔。严格来说是极小穿孔。所以事实是，L 在这个点处的留数是标量矩阵减去秩一矩阵，这正是使它成为极小的原因。对于 GLN，对吧？

**[01:37:18–01:37:48]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

> Practically, Hitchin system is for any L over not elliptic curve, or curve of genus 2 and higher. Not practically, but technically. That's what Hitchin invented. If you think, you know, if you understand that Hitchin systems live in families over there, the moduli stack of curves, once you start degenerating curves, you will get curves with punctures of lower genus. And that's what, that's just...

实际上，Hitchin 系统是对任何定义在不是椭圆曲线的曲线，或者亏格 2 及更高曲线上的 L。不是实际上，而是技术上。那就是 Hitchin 发明的东西。如果你认为，你知道，如果你理解 Hitchin 系统生活在那里的族中，即曲线的模栈上，一旦你开始让曲线退化，你就会得到更低亏格的带穿孔曲线。而那就是，那只是……

**[01:37:58–01:38:28]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

> Okay, interesting things happen when you impose restrictions, right? So if you make J a generic orbit, then you will get L, which will have this factor, but it will also have a dynamical pre-factor. So you will get what is called a spin Calogero-Moser system.

好，当你施加限制时，有趣的事情就会发生，对吧？所以如果你让 J 成为一个一般轨道，那么你会得到 L，它将有这个因子，但它也会有一个动力学的预因子。所以你会得到所谓的自旋 Calogero–Moser 系统。

**[01:38:28–01:39:31]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

> and I mean there is still some mystery here which is what that Olshanetsky and Perelomov discovered that the systems make sense for any root systems and of course you you explain this using you know kind of sophisticated algebraic structures but there is no Hitchin system which will so if you try to generalize this to other simple Lie groups There are no orbits which will explain the Lax operator for other root systems. So, Hitchin system is not the end of the world. I put it this way. Okay, more questions? I have a very short question. So, there are these special connections that you threw away. When you add, when you modify this face space, just as you did at the beginning, does it mean that you add them back?

我的意思是，这里仍然有些神秘，那就是 Olshanetsky 和 Perelomov 所发现的东西：这些系统对任何根系都有意义，当然你用，你知道，某种复杂的代数结构来解释它，但不存在那样的 Hitchin 系统，所以如果你试图把它推广到其他单李群，没有轨道能解释其他根系的 Lax 算子。所以，Hitchin 系统不是世界的尽头。我这样说吧。好，还有问题吗？我有一个很短的问题。所以，有这些被你扔掉的特殊联络。当你添加，当你修改这个相空间时，就像你在开始时做的那样，这是否意味着你把它们加回来了？

**[01:39:31–01:39:59]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

> You add some of them. Yes, yes, precisely. So in order to make the fiber compact, you need to allow for the situations where in the language, in the usual physics language, some of the particles run away to infinity or they run through each other with infinite speed. And that is described by allowing for unstable bundles. So then what happens is what plays the role of the coordinate, this coordinate, actually

你会加回其中一些。对，对，正是如此。所以为了让纤维紧致，你需要允许这样的情况，用通常的物理语言说，一些粒子跑到无穷远，或者以无限大的速度彼此穿过。而这由允许不稳定丛来描述。那么发生的情况是，扮演坐标角色的是，这个坐标，实际上

**[01:39:59–01:40:30]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

> Loses its meaning because the associated component of the gauge field A-bar now becomes a constant magnetic field, gauge field. So when you have a magnetic field, it means that this alpha actually now has a Z-dependence. It has a linear Z and Z-bar dependence. The zero mode, which alpha is, no longer makes, has a meaning. So, I mean, I don't have the complete story there, but it's just the beginning.

失去了它的意义，因为规范场 A-bar 的相应分量现在变成一个常磁场，规范场。所以当你有磁场时，它意味着这个 alpha 现在实际上有 Z 依赖。它有线性的 Z 和 Z bar 依赖。alpha 所是的那个零模，不再具有，具有意义。我的意思是，我在那里没有完整的故事，但这只是开始。

**[01:40:30–01:40:32]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

> Thank you. Thank you

谢谢。谢谢。
