# Nikita Nekrasov, Pre-Strings 2026, Supersymmetric Gauge Theories, Localization, and Gauge Origami · 第 5 讲（5/5）— 英中对照

英文＝转写纠错稿，中文＝对照本课程 BLK-004 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。
本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。


## §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化

**[00:00:00–00:00:33]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

> And so what I want to start with is type IIB string in 10 dimensions. So the spacetime would be the natural spacetime for type IIB string, which is just 10-dimensional Minkowski space. I will cheat a little, so I will work. Well, maybe I'll cheat later. So let's pretend I'm going to say something honest about it.

那么我想从十维的 IIB 型弦讲起。这里所说的时空就是 IIB 型弦的自然时空，也就是十维 Minkowski 空间。我会稍微偷个懒，所以我先这样做。嗯，也许我待会儿再偷懒。那么我们先假装我要对它讲一些诚实的话。

**[00:00:33–00:01:41]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

> And so as you know, type IIB string has a host of D-branes. It has D-instantons, D1 strings, D3-branes, D5s, D7s, and D9s, but which I will not put because adding D9s modifies the theory, makes it something else. And so if you have a stack of, let's say, N, parallel Dp-branes, then at low energy, the open strings which end on those branes, the dynamics will be described by the maximal super Yang-Mills theory in appropriate number of space time dimensions. So it's a maximal super Yang-Mills in P plus 1 dimensions. In particular, if you do it in for D(-1)-instantons,

那么，正如你们所知道的，IIB 型弦有一大堆 D-膜。它有 D-瞬子、D1 弦、D3-膜、D5 膜、D7 膜和 D9 膜，不过我不会放 D9 膜，因为加上 D9 膜会改变这个理论，让它变成别的东西。所以，如果你有一叠，比如说 N 个平行的 Dp-膜，那么在低能下，那些终止在这些膜上的开弦，其动力学将由适当维数的时空中的极大超 Yang–Mills 理论来描述。所以它是 P 加 1 维中的极大超 Yang–Mills 理论。特别地，如果你对 D(-1)-瞬子这样做，

**[00:01:42–00:02:56]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

> So D(-1)-branes are objects whose world volume is zero-dimensional, P plus 1. So they are like points in spacetime, the instantons in that sense. So they're instants. And so their behavior would be described by something like a zero-dimensional gauge theory, which is a matrix model. And so this matrix model will have OK, so if I do it in less exotic circumstances in p plus 1 dimensions with p is greater than 0, then the theory, so the maximal super Yang-Mills theory has the gauge field, so the gauge field has exactly p plus 1 component, and it has scalars, so this number of components of the scalars will be

所以 D(-1)-膜是那种世界体积为零维的物体，也就是 P 加 1。所以它们就像时空中的点，从这种意义上说是瞬子。所以它们是瞬时的。那么它们的行为将由某种零维规范理论来描述，也就是一个矩阵模型。那么这个矩阵模型会有……好，如果我在不那么奇特的情形下，在 p 加 1 维中做，其中 p 大于 0，那么该理论，也就是极大超 Yang–Mills 理论，有规范场，规范场恰好有 p 加 1 个分量；它还有标量，那么标量的分量数将是

**[00:02:56–00:04:10]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

> The number you need to complement p plus 1 to 10. And so the bosonic part of the Yang-Mills action would have the Yang-Mills term, the kinetic terms for the scalars, and the potential term. And in addition, there are fermions. The total number of components of those fermions will be 16. So this is all in the adjoint of U(N).

也就是把 p 加 1 补足到 10 所需要的那个数。那么 Yang–Mills 作用的玻色部分会有 Yang–Mills 项、标量的动能项以及势能项。此外还有费米子。这些费米子的分量总数将是 16。所有这些都是处在 U(N) 的伴随表示中。

**[00:04:11–00:04:40]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

> Now, if I compactify some of these dimensions, so for example, it will be convenient for me to work on the product of R^8 and the two-dimensional torus, and so I can try to remain honest, and for my purposes, the torus would have to be Minkowski torus, so that the remaining compact dimensions could be still Euclidean.

现在，如果我把其中一些维数紧化，那么举例来说，对我方便的做法是在 R^8 与二维环面的乘积上工作；这样我还可以尽量保持诚实，而为了我的目的，这个环面必须是 Minkowski 环面，这样剩下的紧致维数仍然可以是欧氏的。

**[00:04:41–00:05:30]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

> So if some of these dimensions of the branes correspond to compactified dimensions, then there is an interesting relation between those theories. So I can change. So compactifying the T^2 means replacing R1 P by R P minus 3. Sorry. P minus 1.

所以，如果这些膜的某些维数对应紧化的维数，那么这些理论之间就有一种有趣的关系。所以我可以改变……那么紧化 T^2 意味着把 R^{1,P} 换成 R^{P-3}。抱歉，是 P 减 1。

**[00:05:30–00:06:39]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

> times T^2. And so very naively, what you can see, so if you write this, if you study this theory on the partially compactified space-time and do Kaluza–Klein reduction, so think of T^2 as being small, then the components of the gauge field along the torus direction will become the additional scalars in the lower dimensional theory. So if this torus has dimensions, the directions P, P plus 1, then the components of the gauge field A sub P and A sub P plus 1 will become the new scalars, so 10 minus P, of the lower dimensional theory.

再乘以 T^2。所以非常朴素地看，如果你把这个理论写在部分紧化的时空上并做 Kaluza–Klein 约化，也就是把 T^2 想得很小，那么规范场沿着环面方向的分量就会变成低维理论中额外的标量。所以如果这个环面有维数，也就是方向 P、P 加 1，那么规范场的分量 A_P 和 A_{P+1} 就会变成新的标量，也就是低维理论中的 10 减 P 个。

**[00:06:40–00:07:21]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

> Now, in string theory, there is a duality which relates the theory on the small torus to the theory on the large torus. This is called T-duality. If you were at Nati's lecture yesterday, so he was studying quantum mechanics of a particle on a circle. So in quantum mechanics of a particle on a circle, we see a remnant of that duality, not as a symmetry of the theory, but as a symmetry of partition function.

现在，在弦理论中有一种对偶，它把小环面上的理论与大环面上的理论联系起来。这叫做 T 对偶。如果你昨天来听了 Nati 的讲演，他当时研究的是圆周上粒子的量子力学。所以在圆周上粒子的量子力学里，我们会看到那种对偶的一个遗迹，它并不是理论的对称性，而是配分函数的对称性。

**[00:07:21–00:07:56]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

> So that was the duality which Nati didn't talk about, which exchanged the inverse temperature and the mass. But, so if you add an additional circle for the world sheet, so study maps of the two-dimensional surfaces into a circle, then you actually get a duality which will make the theories on the circle of radius R.

那就是 Nati 没有谈到的那种对偶，它交换逆温度和质量。但是，如果你为世界面再加上一个圆周，也就是研究从二维曲面到圆周的映射，那么你实际上会得到一种对偶，它会使半径为 R 的圆周上的理论

**[00:07:56–00:08:32]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

> circumference 2πr, and the circle of radius inverse are equivalent. So that duality will exchange the momentum and winding modes. So for quantum mechanical problem, we only saw the momentum yesterday, so that was the quantum number J. And the winding, it was the winding of the instanton trajectories, but that was not a quantum number.

周长为 2πr 的圆周上的理论，与半径为倒数的圆周上的理论是等价的。所以那种对偶会交换动量模式和缠绕模式。对于量子力学问题，我们昨天只看到了动量，也就是量子数 J。而缠绕，那是瞬子轨迹的缠绕，但它不是一个量子数。

**[00:08:32–00:09:08]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

> for the particle theory. But if you have a string, then the string can both wind around the target circle and also have a momentum around it. And so this, in two descriptions, the exchange of the momentum quantum number and volume quantum number is part of the symmetry underlying this equivalence. So this is the duality for closed strings. Now, for superstrings,

这在粒子理论中是这样。但如果你有弦，那么弦既可以绕目标圆周缠绕，也可以绕它携带动量。所以在两种描述中，动量量子数和体积量子数的交换是这种等价性背后对称性的一部分。所以这是闭弦的对偶。现在，对于超弦，

**[00:09:08–00:09:49]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

> things a little bit more subtle because you also have fermions on propagating on string worldsheet and so this duality actually changes the types of worldsheet chirality those fermions have and so it doesn't, so a single T duality doesn't map the type IIB theory to itself, it maps type IIA to type IIB but doing two T dualities, because I have two torus, will map type IIB

事情就稍微更微妙一些，因为还有费米子在弦世界面上传播，所以这个对偶实际上会改变那些费米子所具有的世界面手性类型；因此一次 T 对偶并不会把 IIB 型理论映到它自己，它把 IIA 型映到 IIB 型；但做两次 T 对偶，因为我有两个环面，就会把 IIB 型

**[00:09:51–00:10:28]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

> to type IIB, but on the geometries of completely different type. So if I start with the torus, for simplicity, if I start with the torus, which is just rectangular torus of sizes R1 and R2, then the dual description will have the rectangular torus of the inverse sizes. By the way, are there any questions about this?

映到 IIB 型，但是在完全不同类型的几何上。所以为简单起见，如果我从环面出发，也就是从尺寸为 R1 和 R2 的矩形环面出发，那么对偶描述会有一个尺寸取倒数的矩形环面。顺便问一下，关于这个有什么问题吗？

**[00:10:30–00:11:02]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

> Well, it's too bad, because, you know, the sizes are usually measured in centimeters, so what do you measure one over the size in? That should have been the question. So there is a string scale, which is important for these transformations. So if my first torus is getting smaller and smaller, then the dual torus will be getting larger and larger. And so on the dual side,

嗯，太可惜了，因为你们知道，尺寸通常是用厘米来量的，那么尺寸的倒数是用什么单位来量的呢？本该问这个问题。所以有一个弦尺度，它对这类变换很重要。所以如果我的第一个环面越来越小，那么对偶环面就会越来越大。于是在对偶侧，

**[00:11:02–00:11:40]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

> If I start, for example, with the theory on the stack of D5-branes, so that would look like a six-dimensional super Yang-Mills theory, then in the limit when R1 and R2 go to zero, I will end up with a theory on the stack of D3-branes on non-compact space. So that's the conventional story, and so there is this relation between those theories in different dimensions.

举例来说，如果我从一叠 D5-膜上的理论出发，那看起来会是一个六维超 Yang–Mills 理论；那么当 R1 和 R2 趋于零的极限下，我最终会得到非紧空间上一叠 D3-膜上的理论。所以这就是通常的故事，不同维数的这些理论之间有这样一种关系。


## §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造

**[00:11:40–00:12:22]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

> So what I want to do today, I want to make a little tweak to this story so that this duality becomes less trivial and becomes something useful. So the first step was that start with NG5 branes wrapping T^2, so more precisely they wrap T^2 cross R^{1,3} inside T^2 cross R^8.

所以我今天想做的是，给这个故事做一点小小的改动，让这个对偶变得不那么平凡，变得有用。那么第一步是，从包裹 T^2 的 NG5 膜开始；更准确地说，它们在 T^2 × R^8 中包裹 T^2 × R^{1,3}。

**[00:12:24–00:13:12]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

> and take the limit R1, R2 to 0 and these D3-branes on R^{1,3} inside R^{1,9}. Okay, so the dual torus got decompactified and so it's now part of the R^{1,9}. So that's the usual story and so at lower energies this gives me N=4 U(N) super Yang-Mills theory.

并取 R1、R2 趋于 0 的极限，这些就是在 R^{1,9} 中的 R^{1,3} 上的 D3-膜。好，那么对偶环面解紧化了，所以它现在是 R^{1,9} 的一部分。这就是通常的故事，而在低能下这给出 N=4 U(N) 超 Yang–Mills 理论。

**[00:13:14–00:14:21]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

> and N=4 if you follow this description has gauge field and six scalars which I will denote now by phi and there is a Spin(6) symmetry acting on fields of that theory so if I'm being more precise so you don't see Spin(6) by acting on bosonic fields on bosonic fields you only see SO(6) So in order to see Spin(6), you need to be more precise, explicit about the fermions. But since we have fermions, I will be talking about the spin groups. So there is a Spin(6) symmetry, and there is a Spin(4) of Euclidean rotations acting on the vector field.

而 N=4，如果你遵循这种描述，它有规范场和六个标量——我现在用 phi 来表示它们；还有 Spin(6) 对称性作用在该理论的场上。所以更准确地说，如果你只看它作用在玻色场上，你看不到 Spin(6)，只能看到 SO(6)。因此为了看到 Spin(6)，你需要对费米子更加精确、更加明确。但因为我们有费米子，我会谈论自旋群。所以有一个 Spin(6) 对称性，还有一个作用于向量场上的欧氏旋转 Spin(4)。

**[00:14:23–00:15:00]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

> Compared to the theory we were studying, so far we were studying pure N=2 super Yang-Mills. So N=4 super Yang-Mills, it is N=2 super Yang-Mills with matter. So the two scalars out of six could be joined with a mu, so I call them 5, 5, 5 and 5, 6.

相对我们一直在研究的理论——到目前为止我们研究的是纯 N=2 超 Yang–Mills——所以 N=4 超 Yang–Mills 就是带物质的 N=2 超 Yang–Mills。所以六个标量中的两个可以用一个 μ 合并起来，我把它们叫做 5、5、5 和 5、6。

**[00:15:01–00:16:14]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

> so this is the vector multiplet we've been studying so this we can combine into the field sigma and its conjugate and then the additional four scalars so this form the bosonic part of the hypermultiplet which we did not have time to discuss Now, if I wanted to study the theory on curved manifolds, so replace the Minkowski space by a Riemannian 4-manifold, then I need to somewhat, I need to be more careful with the way my fields transform under the Lorentz symmetry, because normally it would just break all supersymmetry. In string theory context, I cannot simply replace

所以这就是我们一直在研究的矢量多重态，我们可以把它们组合成场 sigma 及其共轭，然后剩下额外的四个标量，这构成超多重态的玻色部分，我们之前没有时间讨论。现在，如果我想研究弯曲流形上的理论，也就是把 Minkowski 空间换成黎曼 4-流形，那么我需要稍微……我需要对场在 Lorentz 对称性下的变换方式更加小心，因为通常这会破坏所有超对称性。在弦理论的语境下，我不能简单地替换

**[00:16:14–00:17:16]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

> and so on. And so on. And so on. And so on. require the metric to be Einstein in particular but since I also want to have some supersymmetry preserved we have further constraints so the Calabi-Yau constraints are an example of those so we're actually somewhat limited with the choices of geometry we can play with but so one thing which we can do is to study SU

等等。等等。等等。等等。特别地，要求度规是 Einstein 的；但因为我还想保留一些超对称性，我们还有进一步的约束，Calabi–Yau 约束就是这类约束的一个例子。所以我们能玩的几何选择实际上是受到一些限制的。不过我们能做的一件事是研究 SU

**[00:17:16–00:18:02]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

> k-holonomy manifolds. Say it again? Yeah, you could put a conformal theory on the curved manifold. A conformal theory you could put on a curved manifold. That's not a problem. There are several conformal theories one can be talking about, so I don't know which conformal theory... Yeah, yeah, there are many things which can go wrong. But you could do that. The problem is that we want to...

k-和乐流形。再说一遍？对，你可以把共形理论放在弯曲流形上。共形理论你可以放在弯曲流形上，这没问题。可以谈论的共形理论有好几种，所以我不知道是哪一种共形理论……对，对，有很多事情可能出问题。但你可以那么做。问题在于我们想要……

**[00:18:02–00:18:30]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

> We want string theory to make sense on this manifold, and that's not just conformal theory. There are other things to be worried about, for example, the supersymmetry. And so I want to constrain my 10-dimensional geometry to have a special holonomy so that I can hope to have a nice supersymmetric string background.

我们想要弦理论在这个流形上有意义，而这不仅仅是共形理论的问题。还有其他需要担心的事情，比如超对称性。所以我想约束我的十维几何，使它具有特殊和乐，这样我才有希望得到一个好的超对称弦背景。

**[00:18:30–00:19:53]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

> So K could be 4. So K could be 2, 3, or 4. And the simplest thing to do that is to treat R^8 as C^4 and work on the twisted bundle. So what I want to do now, I want to replace the direct product of the two torus. and the eight-dimensional Euclidean space by fibration. So the fibers are still flat spaces, but now I want the metric on the total space to be no longer a direct product metric, but still be flat so that I'm still okay with Einstein equations, but have a holonomy. So my space X would be, mathematically, it's a quotient.

所以 K 可以是 4。所以 K 可以是 2、3 或 4。而做到这一点的最简单办法，是把 R^8 看作 C^4，并在扭丛上工作。那么我现在想做的是，把两个环面与八维欧氏空间的直积换成一个纤维化。纤维仍然是平坦空间，但现在我希望全空间上的度规不再是一个直积度规，但仍然平坦，这样我仍然满足 Einstein 方程，但具有和乐。所以我的空间 X 在数学上是一个商。

**[00:19:54–00:20:43]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

> So it's a quotient of R^{10} by the action of the two-dimensional lattice, so Z cross Z, but the lattice acts by affine linear transformations. So let me split the vector in R^{10}. So I want to think of it as a sum. So let me call the vectors in R2.

所以它是 R^{10} 在二维格——也就是 Z × Z——作用下的商，但格的作用是仿射线性变换。那么让我把 R^{10} 中的向量拆开。我想把它看成两个之和。让我把 R^2 中的向量

**[00:20:44–00:22:23]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

> is y's and vectors in R^8 is x and so my lattice action will be shifting y by so I will be translating y's for fixed and at the same time I will be rotating R^8 so for two integers in 1 and in 2 where G1 and G2 are some elements of Spin(8), the group of rotations of 8-dimensional space, which I will assume to be commuting, so that way it actually doesn't matter how I wrote the product. Is it clear what I'm doing? So I'm doing twist and shift at the same time. So now I want to glue, so I want to identify

记作 y，而 R^8 中的向量记作 x。那么我的格作用会把 y 平移……也就是说，我会在固定这些 y 的同时，旋转 R^8；具体地，对两个整数 n_1 和 n_2，其中 G1 和 G2 是 Spin(8)（八维空间的旋转群）的某些元素，我假定它们对易，这样我写乘积的方式其实就无所谓了。我在做的事情清楚吗？所以我是同时做扭曲和平移。那么现在我想粘合，也就是我想等同

**[00:22:23–00:23:40]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

> the points obtained by those combinations of translations and rotations so since these transformations preserve the metric I'm not changing the fact that the metric on my space is flat but now the causal structure is a little bit tricky because if I make a loop so this is the base It's two torus, which is just the space of y vectors. I'm just forgetting about the x part. And then over each point in the y space sits the vector space of x's. So now if you try to make a loop here and take a point here and carry it around,

由这些平移和旋转的组合得到的点。因为这些变换保持度规，我并没有改变我的空间上的度规是平坦的这一事实；但现在因果结构有点微妙，因为如果我做一个回路——那么这是底空间，它是一个二维环面，也就是 y 向量的空间，我只是忘掉 x 部分。然后在 y 空间的每一点之上都坐着 x 的向量空间。所以现在如果你试着在这里做一个回路，取这里的一点并带着它绕一圈，

**[00:23:40–00:24:18]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

> Then it will not come back, but it will come back to, so if this was the point X, then down here it will be the point, let's say it's a cycle to E1, so it's a point obtained by some rotation. So there is a distinguished section of this bundle, the zero section, so that's a copy of the torus itself, but everything else gets rotated.

那么它不会回到原处，而是会回到……所以如果这是点 X，那么在下面这里它会变成这样的点，比如说这是 E1 的一个循环，那么它是一个经过某个旋转得到的点。所以这个丛有一个特殊的截面，即零截面，那是环面自身的一个拷贝，但其他一切都会被旋转。

**[00:24:18–00:25:02]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

> If you try to find the closed loop in this geometry, closed geodesic loop, you have much fewer loops than you have in the ordinary space because only the loops which sit at the origin in R^8 close up in this geometry. So bottom line, fewer closed geodesics than on R^{10} or on the direct product.

如果你试着在这个几何中找闭合回路、闭合测地回路，你会发现回路比普通空间里少得多，因为在这个几何中，只有坐在 R^8 原点的那些回路才会闭合。所以底线是：闭合测地线比 R^{10} 上或直积上要少。

**[00:25:06–00:25:37]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

> So if you take a direct product metric, so trivial G1 or G2, then you can take any loop on the torus, place it over any point on R^8 and translate, it will be equally good geodesics in this metric. But with a twist, the boundary conditions are such that as you go around, you have to rotate, and so that's for irrational angles, for generic angles, no matter how many times you come, you make

所以如果你取直积度规，也就是 G1 或 G2 是平凡的，那么你可以在环面上取任意一个回路，把它放在 R^8 的任意一点上并平移，它在这个度规下同样会是测地线。但有了扭曲以后，边界条件使得你绕一圈时必须旋转；所以对于无理角、对于一般的角，无论你绕多少圈，你

**[00:25:37–00:26:25]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

> The loop on the base, you will not come back on the fiber. So it's an interesting small deformation but quite useful. So the parameters of this deformation are the eigenvalues of G1 and G2. So since these are commuting matrices, we can simultaneously diagonalize them. Of course, these are rotation matrices, so diagonalization should be understood in the sense of

在底空间上做回路，你都不会回到纤维上的同一点。所以这是一个有趣的小形变，但相当有用。那么这个形变的参数是 G1 和 G2 的本征值。因为它们是可对易的矩阵，我们可以同时对角化它们。当然，它们是旋转矩阵，所以对角化应该理解为

**[00:26:26–00:27:34]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

> The normal form of rotation matrices. But since I mentioned, I want to impose further restrictions. And so the space being SU(4) manifold means that even though the geometric objects like vectors get transported non-trivially under the parallel transport, the SU(4) means that there is a spinor non-zero spinor, which is covariantly constant. So spinors also get rotated by the action of my twist parameters, but they get rotated in the spin representation. So this is where the fact that it's a spin group is important. Spin group has, so Spin(8) is also known as D4, has a vector 8-dimensional representation.

旋转矩阵的标准形。但既然我提到了，我还想施加进一步的限制。空间是 SU(4) 流形意味着，尽管像向量这样的几何对象在平行移动下会被非平凡地搬运，SU(4) 意味着存在一个旋量、一个非零旋量，它是协变常的。所以旋量也会被我的扭曲参数的作用所旋转，但它们是在自旋表示中被旋转的。这就是为什么它是自旋群这一点很重要。自旋群有——Spin(8) 也称为 D4——它有一个八维的向量表示，

**[00:27:34–00:28:03]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

> and has two spin representations. And so I want this twist G1 and G2 be such that they preserve a vector in one of the spin representations. And that means that, in fact, these rotations belong to a subgroup SU(4) sitting inside the spin group.

它还有两个自旋表示。所以我希望这个扭曲 G1 和 G2 能够保持其中一个自旋表示里的一个向量。这意味着，实际上，这些旋转属于坐在自旋群内部的子群 SU(4)。

**[00:28:06–00:28:30]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

> So short, long story short, if these rotations, if both of them preserve a spinor, then maybe up to a change of the orientation, which will flip the two types of spinor representations, that will define the distinguished complex structure on R^8. So R^8 will become C^4. And then...

所以，简而言之，长话短说，如果这些旋转、如果它们两者都保持一个旋量，那么也许在改变定向之后——这会翻转两种类型的旋量表示——那就会在 R^8 上定义一个特定的复结构。于是 R^8 变成 C^4。然后……

**[00:28:30–00:30:00]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

> and then these rotations will be just the SU transformations of that C^4 and so they can be simultaneously diagonalized so they will have four eigenvalues each the fact that they are in the SU(4) means that the product of those eigenvalues is equal to 1 so the sum of the phases is equal to 0 and it is convenient to organize these parameters into two quadruples of complex parameters so I'm slightly simplifying messages is correct that

然后这些旋转就会只是那个 C^4 的 SU 变换，所以它们可以同时对角化，于是它们各有四个本征值。它们属于 SU(4) 这一事实意味着那些本征值的乘积等于 1，所以相位之和等于 0。把这些参数组织成两组四个复参数很方便，所以我稍微做了简化，〔?〕这样说才对。


## §3 Calabi–Yau 五维流形 Z_ε 与包裹其上的 D5-膜

**[00:30:00–00:30:29]** §3 Calabi–Yau 五维流形 Z_ε 与包裹其上的 D5-膜 · 构造

> So once I performed this procedure, so I obtained a 10-dimensional, in fact, 5-complex dimensional manifold, which depends on epsilon. So it's a Calabi-Yau 5, which is appropriate for the fifth lecture, which is the fiber bundle over an elliptic curve, so it's a T^2.

那么一旦我做完这个步骤，我就得到一个十维的、实际上是五复维的流形，它依赖于 epsilon。所以它是一个 Calabi–Yau 五维流形，这正适合第五讲；它是一个椭圆曲线——也就是 T^2——上的纤维丛。

**[00:30:29–00:31:14]** §3 Calabi–Yau 五维流形 Z_ε 与包裹其上的 D5-膜 · 构造

> with the complex structure which I will not talk about. So it's a bundle over T^2 with the fiber C^4 and the twist specified by the parameters epsilon. Mathematically, so this Z epsilon is the total space of a direct sum of four line bundles over the elliptic curve whose tensor product is trivial.

带有我不会去谈的复结构。所以它是 T^2 上的丛，纤维为 C^4，扭曲由参数 epsilon 指定。在数学上，这个 Z_epsilon 是椭圆曲线上四个线丛直和的全空间，这些线丛的张量积是平凡的。

**[00:31:14–00:32:01]** §3 Calabi–Yau 五维流形 Z_ε 与包裹其上的 D5-膜 · 构造

> So this parameter is epsilon. They should be thought of as points on the elliptic curve, which is the Jacobian of this elliptic curve. So that's the space-time. And now we want to add D-brains. So we add... Sure. The spinors are defined on the 10-dimensional space here. So, I mean, that's part of the construction. So this, I'm defining for you the...

所以这个参数是 epsilon。它们应该被看成椭圆曲线上的点，也就是这条椭圆曲线的 Jacobian。这就是时空。现在我们要加入 D-膜。所以我们加入……当然。旋量是在这里的十维空间上定义的。我是说，那是构造的一部分。所以这个，我是在为你们定义……

**[00:32:01–00:32:31]** §3 Calabi–Yau 五维流形 Z_ε 与包裹其上的 D5-膜 · 构造

> The space as a quotient of Euclidean space. So pick a trivial bundle, pick a flat metric here, trivial connection, and just lift these translations to the spin group. So that will define for you the transport. So this is how I am just saying that take G1 and G2 literally the image in the, so I need to, this is why the twist is specified not by the rotation.

这个空间作为欧氏空间的商。所以取一个平凡丛，在这里取一个平坦度规、平凡联络，然后把这些平移提升到自旋群。那就会为你们定义搬运。所以这就是我在说的：把 G1 和 G2 字面地取作那个〔?〕中的像，所以我需要……这就是为什么扭曲不是由旋转

**[00:32:31–00:33:02]** §3 Calabi–Yau 五维流形 Z_ε 与包裹其上的 D5-膜 · 构造

> matrices, but the elements of the spin group. So here I'm embedding Spin(8) into Spin(1,9), which is the whole group of the whole thing. So if you're watchful, you would realize that my base torus, actually this y had to be Minkowski. But then I'm talking about complex parameters. So a little bit of fishy business going on here.

矩阵指定的，而是由自旋群的元素。所以这里我把 Spin(8) 嵌入 Spin(1,9)，它是整个东西的整个群。所以如果你足够留心，你会意识到我的底环面，实际上这里的 y 必须是 Minkowski 的。但接着我又在谈论复参数。所以这里有一点不太对劲的地方。

**[00:33:05–00:33:45]** §3 Calabi–Yau 五维流形 Z_ε 与包裹其上的 D5-膜 · 构造

> What can I say? It's still a work in progress. So it's a better understanding of what is the complex geometry. I mean, okay, sorry. This is the good solid mathematical outcome of the little bit shaky string construction. So now we add N D5-branes, which will wrap a submanifold. So what they will wrap? They will wrap W epsilon 1 epsilon 2 over...

我能说什么呢？这仍然是一个正在进行中的工作。所以这是对复几何是什么的一个更好的理解。我是说，好吧，抱歉。这是那个有点摇摇晃晃的弦构造的坚实数学结果。所以现在我们加入 N 个 D5-膜，它们会包裹一个子流形。那么它们包裹什么呢？它们会包裹 W_{epsilon 1 epsilon 2}，在……

**[00:33:46–00:34:26]** §3 Calabi–Yau 五维流形 Z_ε 与包裹其上的 D5-膜 · 构造

> So this will be a fiber. So let me split this four-dimensional space C^4. I will write it as C^4, 1, 2, 3, 4. So I'm just trying to denote the coordinates on the space adapted to the eigenbasis of my rotation matrices. So the matrices G, basically, so I can...

所以这会是一个纤维。那么让我把这个四维空间 C^4 拆开。我会把它写成 C^4，1、2、3、4。我只是想表示空间上适应于我的旋转矩阵本征基的坐标。基本上就是矩阵 G，所以我可以……

**[00:34:26–00:35:00]** §3 Calabi–Yau 五维流形 Z_ε 与包裹其上的 D5-膜 · 构造

> So I will write it without indices. So G acting on z_i multiplies it by e^{ε_i} z_i. So G is a kind of combined rotation. And so I can split this as a sum of C^2_{1,2} and C^2_{3,4}. So this summed by rotation matrices will act by multiplying z_1 and z_2 by epsilon 1 and epsilon 2, and then this will be something transverse.

所以我会不写指标地写它。所以 G 作用在 z_i 上会把它乘以 e^{ε_i} z_i。所以 G 是一种组合的旋转。于是我可以把它拆成 C^2_{1,2} 与 C^2_{3,4} 的和。那么，这个和项所对应的旋转矩阵会通过把 z_1 和 z_2 乘以 epsilon 1 和 epsilon 2 来作用，然后这会是横截的某个东西。

**[00:35:00–00:35:35]** §3 Calabi–Yau 五维流形 Z_ε 与包裹其上的 D5-膜 · 构造

> So, I'm going to... So, inside this 10-dimensional space, there is a 6-dimensional submanifold, which is the sub-bundle over E, whose fibers are the 2-complex dimensional planes inside the 4-complex dimensional planes. And so, my D5-branes will be wrapping this 6-dimensional... So, this is 6-real or 3-complex dimensional, and this was...

所以，我要……那么，在这个十维空间内部，有一个六维子流形，它是 E 上的子丛，其纤维是四复维空间中的二复维平面。所以我的 D5-膜会包裹这个六维的……所以这是六实维、也就是三复维，而这是……

**[00:35:38–00:36:43]** §3 Calabi–Yau 五维流形 Z_ε 与包裹其上的 D5-膜 · 构造

> 10 real 5 complex dimensional. So I said that it's a Calabi-Yau 5-fold. I didn't explain why. The point is that the holomorphic form DZ1, DZ2, DZ3, DZ4 is invariant under the SU action. This is actually what makes it an SU . And then I can multiply it by holomorphic differential on T^2 built out of these y vectors. And so that gives me holomorphic 5-form, so that's what makes this geometry Calabi-Yau 5, it's a non-compact version of the Calabi-Yau manifold, so inside I have a 3-fold which is not a Calabi-Yau in the sense that the 3-form, dz1, dz2, times dzy is not well defined.

十实维、五复维。所以我说它是一个 Calabi–Yau 五重流形。我没有解释为什么。关键在于全纯形式 DZ1、DZ2、DZ3、DZ4 在 SU 作用下是不变的。实际上正是这一点使它成为一个 SU〔?〕。然后我可以把它乘以 T^2 上由这些 y 向量构成的全纯微分。这样就给出全纯 5-形式，这正是使这个几何成为 Calabi–Yau 五维几何的原因；它是 Calabi–Yau 流形的非紧版本，所以在它内部我有一个三重流形，但它不是 Calabi–Yau，因为 3-形式 dz1、dz2 乘以 dz_y 并不是良定义的。

**[00:36:46–00:37:17]** §3 Calabi–Yau 五维流形 Z_ε 与包裹其上的 D5-膜 · 构造

> because under the holonomy on E, this will pick up a factor into the epsilon 1 plus into the epsilon 2. So the submanifold is not the Calabi-Yau submanifold, but the ambient space is Calabi-Yau, therefore, at least some aspects of string theory should be good. And now I'm wrapping the D5-branes over the submanifold. The crucial thing is that the normal bundle to the submanifold is such that the whole thing is Calabi-Yau. So that would effectively make the...

因为在 E 上的和乐作用下，它会带出一个 epsilon 1 加上 epsilon 2 的因子。所以这个子流形不是 Calabi–Yau 子流形，但环境空间是 Calabi–Yau 的，因此弦理论的至少某些方面应该是没问题的。现在我把 D5-膜包裹在这个子流形上。关键之处在于这个子流形的法丛使得整体是 Calabi–Yau 的。所以那会有效地使……


## §4 Ω-形变的 N=2* 理论：质量形变、参数与对称性

**[00:37:18–00:38:05]** §4 Ω-形变的 N=2* 理论：质量形变、参数与对称性 · 定义

> N=4, super Yang-Mills theory, which lives on this submanifold twisted and preserve a fraction of supersymmetry. But what kind of theory is that? So now the low energy on the stack of N D5-branes on this W submanifold, so inside Z5, epsilon 1, epsilon 2, epsilon 3.

N=4 超 Yang–Mills 理论，它生活在这个子流形上，被扭曲并保留一部分超对称性。但那是怎样一种理论呢？那么现在，在这叠 N 个 D5-膜上、在这个 W 子流形上的低能理论，是在 Z5、epsilon 1、epsilon 2、epsilon 3 内部。

**[00:38:05–00:39:17]** §4 Ω-形变的 N=2* 理论：质量形变、参数与对称性 · 定义

> Epsilon-4 is a deformed version of N=4 super Yang-Mills. So there are three parameters of deformation. And so what is this deformation does? Well, it makes it costly for things to move around along the fiber. So you can move freely along the base torus. It doesn't cost you anything, but only if you do it close to the point x equals to zero in C^4. So the moment you try to separate yourself, if you make a whole rotation, remember you'll get distorted, and so that costs some energy to the open strings, for example, because they get stretched, it costs energy. So this becomes a mass deformation. So you cannot give mass to vector fields, to gauge fields.

Epsilon-4 是 N=4 超 Yang–Mills 的一个形变版本。所以有三个形变参数。那么这个形变的作用是什么呢？嗯，它使得沿纤维方向移动东西变得有代价。所以你可以沿底环面自由移动，这不花费你任何东西，但前提是你是在 C^4 中 x 等于零的点附近这么做。一旦你试图离开自己，如果你做一个完整的旋转，记住你会被扭曲，所以这会让开弦花费一些能量，例如因为开弦被拉伸了就耗费能量。所以这成为一个质量形变。所以你不能给向量场、给规范场质量，

**[00:39:17–00:39:53]** §4 Ω-形变的 N=2* 理论：质量形变、参数与对称性 · 定义

> that would be incompatible with gauge invariance. So the only thing you can give mass to is this matter hypermultiplet. So you get mass to the hypermultiplet. And remember, so we had this six, we had this four field, phi 1, phi 2, phi 3, phi 4. So in principle, you could have four different masses for four different scalars. That would be incompatible with supersymmetry.

那会与规范不变性不相容。所以你唯一能赋予质量的是这个物质超多重态。于是你让超多重态获得质量。记得我们有过这六个，我们有过这四个场 phi 1、phi 2、phi 3、phi 4。所以原则上，你可以让四个不同的标量有四个不同的质量。但那会与超对称性不相容。

**[00:39:53–00:40:18]** §4 Ω-形变的 N=2* 理论：质量形变、参数与对称性 · 定义

> So if you want to preserve N=2 supersymmetry, you have to give the same mass to all four guys. This mass actually can be called complex, and this mass is actually equal to the parameter epsilon 3 or epsilon 4. So here you can catch me because... So these are two twist parameters for the transverse directions.

所以如果你想保留 N=2 超对称，你就必须给这四个家伙相同的质量。这个质量实际上可以称为复质量，而这个质量实际上等于参数 epsilon 3 或 epsilon 4。所以这里你可以抓我的把柄，因为……所以这些是横向方向的两个扭曲参数。

**[00:40:18–00:40:58]** §4 Ω-形变的 N=2* 理论：质量形变、参数与对称性 · 定义

> So the transfer directions to the brane are described by the fluctuations of the scalar fields. So these directions are precisely normal. Well, the thing is that this theory has additional deformations, epsilon 1 and epsilon 2. So it is not the conventional super Yang-Mills theory, which has a supersymmetry closing onto the Poincaré generators, which translate spacetime.

所以横向于膜的方向由标量场的涨落描述。所以这些方向恰好是法向的。嗯，问题在于这个理论还有额外的形变，epsilon 1 和 epsilon 2。所以它不是通常的超 Yang–Mills 理论——通常的理论有一个闭合到 Poincaré 生成元的超对称，那些生成元作时空平移。

**[00:40:58–00:41:34]** §4 Ω-形变的 N=2* 理论：质量形变、参数与对称性 · 定义

> Here the translational invariance is broken because I had the origin of rotation chosen here. So it is what is called the Ω-deformed N=2 theory. The technical name for this theory is Ω-deformed N=2* super Yang-Mills. So N=2* means N=4 broken to N=2.

这里平移不变性被破坏了，因为我把旋转的原点选在了这里。所以这就是所谓的 Ω-形变 N=2 理论。这个理论的技术名称是 Ω-形变 N=2* 超 Yang–Mills 理论。所以 N=2* 意味着 N=4 被破缺到 N=2，

**[00:41:34–00:42:46]** §4 Ω-形变的 N=2* 理论：质量形变、参数与对称性 · 定义

> by the mass term for the hypermultiplet. So this is what makes it N=2*. And this additional rotational deformation deforms it further to the Ω-deformed theory. So this additional deformation is precisely what was responsible for the nice localization formula we had yesterday for the for the partition function. So going over a few subtleties, from that you can actually write quite explicitly the partition function of the theory. So now it depends on the same Coulomb parameters, A1, AN. So these are the eigenvalues of the sigma field.

由超多重态的质量项。所以这就是使它成为 N=2* 的原因。而这个额外的旋转形变把它进一步形变成 Ω-形变理论。所以这个额外的形变正是我们昨天为配分函数得到的漂亮局域化公式的原因。处理几个微妙之处后，你实际上可以相当显式地写出这个理论的配分函数。所以现在它依赖于同样的库仑参数 A1、AN。这些是 sigma 场的本征值，

**[00:42:46–00:43:25]** §4 Ω-形变的 N=2* 理论：质量形变、参数与对称性 · 定义

> is the scalar in the vector multiplet. So it depends now on, so instead of the parameter lambda, I will now go back to the microscopic gauge coupling tau. I will use the notation which is convenient for comparison with elliptic formulas. So usually we denote the instanton counting parameter by the letter Q.

它是矢量多重态中的标量。所以现在它依赖于……那么不再用参数 lambda，我现在要回到微观规范耦合 tau。我会使用便于与椭圆公式比较的记号。所以通常我们用字母 Q 来表示瞬子计数参数。

**[00:43:25–00:44:08]** §4 Ω-形变的 N=2* 理论：质量形变、参数与对称性 · 定义

> But because of the other letters Q which are used in the counting of weights, I'm using the Q slash as the notation for instanton counting parameter. So this is the instanton counting parameter. And now I have four epsilon parameters, actually only three. The sum is equal to zero. But why do I write it as four parameters? Because there is a symmetry.

但因为权的计数中还用了别的字母 Q，我就用 Q slash 作为瞬子计数参数的记号。所以这就是瞬子计数参数。现在我有四个 epsilon 参数，实际上只有三个，它们的和等于零。但为什么我要把它写成四个参数呢？因为有一个对称性。

**[00:44:08–00:44:40]** §4 Ω-形变的 N=2* 理论：质量形变、参数与对称性 · 定义

> The whole setup had a symmetry of permutations of four parameters. So that symmetry was partly broken by my choice of the space time for the brane. So before I introduced d-brains and open strings, there was a complete symmetry permuting all four coordinates. So it was S4. But now I chose...

整个设定具有四个参数置换的对称性。所以这种对称性被我为膜选择的时空部分地破坏了。所以在我引入 D-膜和开弦之前，有一个置换所有四个坐标的完整对称性。所以它是 S4。但现在我选择了……

**[00:44:41–00:45:19]** §4 Ω-形变的 N=2* 理论：质量形变、参数与对称性 · 定义

> The splitting 1, 2, 3, 4, and so this symmetry is broken down to the product of Z_2 × Z_2, so they exchange epsilon 1, epsilon 2, and they exchange epsilon 3, epsilon 4. So you could have written the argument as just three epsilons, but then the symmetry would be acting in a slightly complicated way. Okay, so this is going to be the generalization of the formula I wrote yesterday.

这个 1、2、3、4 的拆分，所以这个对称性被破缺到 Z_2 × Z_2 的乘积，也就是它们交换 epsilon 1、epsilon 2，以及交换 epsilon 3、epsilon 4。所以你本来可以只把论证写成三个 epsilon，但那样对称性的作用方式就会稍微复杂一些。好，那么这将是我昨天写的公式的推广。


## §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限

**[00:45:23–00:46:51]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

> but the advantage of the notation which I introduced is that the generalization can be written very simply so it's the same sum over n-tuples of Young diagrams so now I want to raise Q to the power A squared over so K is the sum over the sizes and here we just write this plethystic exponential applied to 1-Q3 over 1-Q1 inverse, 1-Q2 inverse, S lambda, S lambda, star. So this is lambda, which in practical terms means that, so this can be unpacked. This is still actually manageable, relatively manageable formula. So let me give you a taste of what this measure factor looks like.

但引入这个记号的好处是，推广可以写得非常简单：它仍然是对 n 元杨图组的求和，现在我想把 Q 提到 A 的平方除以〔?〕的幂，而 K 是对尺寸求和，这里我们只要写上这个 plethystic 指数，作用在 1-Q3 除以 1-Q1 inverse、1-Q2 inverse、S lambda、S lambda, star 上。这就是 lambda，从实际意义上讲这意味着……所以这可以展开。这仍然是可处理的、相对可处理的公式。让我给你们尝尝这个测度因子是什么样子。

**[00:46:58–00:48:51]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

> so it's a product over the pairs of colors alpha beta and it's actually only for terms so I will use the shorthand notation a alpha beta is a alpha minus a beta and then the product over the boxes i j ah sorry I don't have enough space I will be so it's boxes remember the boxes we parameterize by a pair of pair of indices so i goes down and j goes horizontally so the first pair of factors will be a alpha beta plus epsilon 1 lambda alpha i minus j plus 1 plus epsilon 2 sorry incorrect yeah it's not okay actually so it's lambda beta i

所以它是对颜色对 alpha beta 的乘积，而且实际上只对项……所以我会用简写记号 a_{alpha beta} 等于 a_alpha 减 a_beta，然后是对盒子 i j 的乘积，啊抱歉，我没有足够的空间了，我会……所以是盒子，记住盒子我们用一对、一对指标来参数化，i 向下走，j 水平走，所以第一对因子是 a alpha beta 加上 epsilon 1 lambda alpha i 减 j 加 1 加上 epsilon 2，抱歉，不对，对，这不对，实际上所以是 lambda beta i

**[00:48:52–00:49:44]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

> minus j plus lambda transposed j minus i and then in numerator I write the same thing plus epsilon 3 and then here you write the similar product with the when you take a product over the boxes in the beta partition so similar thing so the geometric meaning of this of these numbers I just want to point out two things so first of all these are integers integers integers

减 j 加上 lambda transposed j 减 i，然后在分子里我写同样的东西加上 epsilon 3，然后这里你写类似的乘积，当你在 beta 分拆的盒子上取乘积时，类似的东西。所以这些数的几何意义，我只想指出两件事。首先，这些是整数、整数、整数。

**[00:49:44–00:50:19]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

> So this expression is, as promised, it's an integer linear combination of the parameters A and epsilon, and the numerator is almost the same linear combination except that there is epsilon 3 added. So geometrically, it's easier to explain, the simplest case to interpret these numbers is when alpha is equal to beta, then what these expressions measure, they measure

所以这个表达式正如所承诺的，是参数 A 和 epsilon 的整数线性组合，而分子几乎是同样的线性组合，只是多加了 epsilon 3。所以从几何上更容易解释，解释这些数的最简单情形是 alpha 等于 beta 时，那么这些表达式衡量的是，它们衡量的是

**[00:50:19–00:51:11]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

> the number of boxes to the right of the given box ij and the number of boxes below it so this is called the arm this is called the leg so the leg the leg goes here the arm goes here but Actually, so here we have a pair of Young diagrams, pair of partitions for the index alpha and the index beta. And so it could be that, so actually I need to measure the arm of one box relative to another Young diagram. So sometimes these numbers are negative, sometimes they're positive. So this is why these are integers, not positive integers.

给定盒子 ij 右边的盒子数以及它下方的盒子数。所以这叫做臂，这叫做腿。腿，腿在这里，臂在这里。但实际上，这里我们有一对杨图，是对于指标 alpha 和指标 beta 的一对分拆。所以可能是这样，实际上我需要测量一个盒子相对于另一个杨图的臂。所以有时候这些数是负的，有时候是正的。这就是为什么它们是整数，而不全是正整数。

**[00:51:11–00:52:31]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

> case of the Plancherel measure, which is N=1 case, which somebody asked me about yesterday. So if N is equal to 1, then there is only one index, and then these numbers are always positive. Right. Very good question. So it's an exercise. So it is not obvious from the way I wrote, but it is actually equal to. And so it uses a very important feature of this weights that, in fact, I could have written this as follows. I could have kept it as a single product and then put here epsilon 4 instead of epsilon 3 and down here I would have written epsilon 1 plus epsilon 2 minus this expression. So this follows from the remarkable fact about the

Plancherel 测度的情形，也就是 N=1 的情形，昨天有人问过我。所以如果 N 等于 1，那么只有一个指标，这时这些数总是正的。对，非常好的问题。所以这是一个练习。从我写的方式看不出来，但它实际上等于……所以它利用了这个权的一个非常重要的性质，事实上我本来可以这样写：我可以把它保持为单个乘积，然后在这里写上 epsilon 4 而不是 epsilon 3，而在下面我会写 epsilon 1 加 epsilon 2 减去这个表达式。所以这来自关于……的非凡事实

**[00:52:31–00:53:01]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

> I mean, mathematically, it follows from the remarkable fact about this moduli space which we, moduli space of instantons and its deformation. Remember I said it was a hyperkähler manifold. In particular, it means it's a holomorphic symplectic manifold. And so when you have a holomorphic symplectic structure, the weights which you compute for the torus action come in pairs. So for every weight, there is a weight.

我是说，在数学上，它来自关于这个模空间的非凡事实，也就是我们说的瞬子模空间及其形变。记得我说过它是一个超凯勒流形。特别地，这意味着它是一个全纯辛流形。所以当你有一个全纯辛结构时，你为环面作用计算出的权是成对出现的。所以对每一个权，都有一个权，

**[00:53:05–00:54:07]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

> of this form, because that's the weight of the symplectic form. This is what I have here. This is the same weight. So this formula, localization formula will organize itself into something like that. W plus epsilon 3 over W, epsilon 1 plus epsilon 2 minus W, and then epsilon 1 plus epsilon 2 plus epsilon 3 minus W, but this is equal to So this is equal to negative epsilon 4 because of this SU(4) constraint. So this is W plus epsilon 3, W plus epsilon 4, W, W minus epsilon 1 minus epsilon 2. So this is manifestly invariant under the exchange of epsilon 3, epsilon 4, and epsilon 1, epsilon 2.

这种形式的权，因为那是辛形式的权。这就是我在这里写的。这是同一个权。所以这个公式，局域化公式，会自己组织成类似这样的东西：W 加 epsilon 3 除以 W、epsilon 1 加 epsilon 2 减 W，然后 epsilon 1 加 epsilon 2 加 epsilon 3 减 W，但这等于……所以这等于负的 epsilon 4，因为这个 SU(4) 约束。所以这是 W 加 epsilon 3、W 加 epsilon 4、W、W 减 epsilon 1 减 epsilon 2。所以它在 epsilon 3、epsilon 4 的交换下以及 epsilon 1、epsilon 2 的交换下明显不变。

**[00:54:07–00:54:37]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

> Sorry, it is manifest invariant on the exchange of epsilon 3, epsilon 4. It is not yet manifest invariant on the exchange of epsilon 1, epsilon 2 because that could change W. And that exchange has to do with the fact that for every partition, there is a transposed partition. So that symmetry is restored by summing over different fixed points. But the tricky symmetry is the one which I've broken here by choosing to write

抱歉，它在 epsilon 3、epsilon 4 的交换下明显不变。它在 epsilon 1、epsilon 2 的交换下还不是明显不变的，因为那可能会改变 W。而那个交换与这样一个事实有关：对每一个分拆，都有一个转置分拆。所以那个对称性通过在不同不动点上求和而恢复。但棘手的对称性是我在这里通过选择写成……而破坏的那个。

**[00:54:37–00:55:06]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

> Q3 and not Q4. I could have written Q4. It's actually restored at the level of the instanton contributions. It is a bit trickier actually to maintain it at the level of the perturbative contribution, so it has to do with interesting anomalies of, but I will not, I don't have time to discuss that. Yes, question?

是 Q3，而不是 Q4。我本来可以写成 Q4。它在瞬子贡献的层面上其实恢复了。要在微扰贡献的层面上保持它其实要更棘手一些，所以这和某些有趣的异常有关，不过我不会——我没有时间讨论那个。对，有问题吗？

**[00:55:09–00:55:44]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

> Well, it depends on how you take the limit. So the conventional larger limit eliminates instantons. So the conventional larger limit for gauge theory is to scale the gauge coupling to zero and to infinity while keeping the 't Hooft coupling fixed. So that means that this Q parameter goes to zero.

嗯，这取决于你如何取极限。那么通常的大 N 极限会消去瞬子。规范理论中通常的大 N 极限，是把规范耦合缩放到零、缩放到无穷，同时保持 't Hooft 耦合固定。所以这意味着这个 Q 参数趋于零。

**[00:55:44–00:56:46]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

> just plain goes to zero. So all the non-perturbative effects disappear and you are left with just the one loop contribution. So when people use this formalism to test holography or, I don't know, some resurgence in ankles for super Yang-Mills, what they're actually doing, they're taking this trivial one loop effect and Explore the properties of the single counterintegral which converts it to, let's say, sphere partition function. So they are not learning anything about the real nonperturbative physics of N=4 in that way. But PR is PR. But there are other limits one can do. And so you can ask how to get the pure super Yang–Mills. So the theory we start with, how to get that theory from this formalism.

就只是趋于零。所以所有非微扰效应都消失了，只剩下一圈贡献。所以当人们用这套形式来检验全息，或者，我不知道，检验超 Yang–Mills 的某种 resurgence〔?〕时，他们实际上做的是，取这个平庸的一圈效应，然后研究单个围道积分的性质，这个围道积分把它变成，比如说，球面配分函数。所以他们这样并没有学到关于 N=4 真正非微扰物理的任何东西。但 PR 就是 PR。不过还有别的极限可以取。于是你可以问，怎么得到纯超 Yang–Mills。所以，我们出发的那个理论，怎么从这套形式中得到那个理论。

**[00:56:46–00:57:11]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

> And that can be done in a different limit. So there are other limits one can take. And so one limit is to take epsilon 3 to infinity, Q to 0. But now, so Q, remember, Q is exponential. And in terms of the couplings, it's the minus 8π²/g² plus i theta.

而这可以在另一个极限下做到。所以还有别的极限可以取。其中一个极限是让 epsilon 3 趋于无穷，Q 趋于 0。但现在，记住，Q 是指数形式的。用耦合常数来表示，它是负的 8π²/g² 加上 i theta。

**[00:57:12–00:57:47]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

> This theta is the same theta Nati had yesterday but adapted to a different dimensionality of the problem. So I can take a limit when Q to the power times epsilon 3 to the power 2N is kept finite. So why such a limit? Well, you can see from this expression, if epsilon 3 is very large, then it will dominate each term in the numerator.

这个 theta 就是 Nati 昨天用的那个 theta，只是适配了问题的不同维数。所以我可以取一个极限，让 Q 的幂乘以 epsilon 3 的 2N 次幂保持有限。为什么取这样的极限？嗯，从这个表达式可以看出，如果 epsilon 3 很大，那么它会在分子中的每一项中占主导。

**[00:57:47–00:58:51]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

> All these complications will be irrelevant, so this whole thing will go to epsilon 3 to the power, just the number of factors in this product, and the number of factors in this product is exactly 2Nk, because I have the size of lambda alpha, the size of lambda beta, and then the sum over alpha and beta, so it's that number, times the times Q to the K. So this is the pre-factor from here. So Q goes to 0, but this goes to infinity, and so this combines to 2NK finite. So this is the flow to the pure super Yang-Mills theory. And so in that description, there's no cutoff. Everything was finite. We just generated the low energy scale by starting with the ultraviolet.

所有这些复杂之处都会变得无关紧要，所以这一整块会变成 epsilon 3 的……次幂，指数就是这个乘积中的因子数，而这个乘积中的因子数恰好是 2Nk，因为我有 lambda alpha 的大小、lambda beta 的大小，然后对 alpha 和 beta 求和，所以就是这个数目，乘以 Q 的 K 次幂。所以这就是从这儿来的前因子。于是 Q 趋于 0，但这个趋于无穷，所以组合起来得到有限的 2NK。这就是流向纯超 Yang–Mills 理论的流动。而在这种描述里，没有截断。一切都是有限的。我们只是从紫外出发，生成了低能标度。

**[00:58:51–00:59:21]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

> asymptotically conformal theory, and perturbating, giving a mass, large mass to some of the fields so that they essentially decouple, but the way we keep scaling the mass and the microscopic gauge coupling left us with a finite lower energy scale and non-perturbative physics, which is still here. So effectively what it will do, it will replace Q by lambda here and just eliminate Q3 in this numerator.

渐近共形理论，然后做微扰，给某些场一个质量，很大的质量，让它们基本上解耦，但我们同时缩放质量和微观规范耦合的方式，留给了我们一个有限的低能标度，以及仍然在这里的非微扰物理。所以它实际上会做的是，把这里的 Q 换成 lambda，并且在这个分子里直接把 Q3 消掉。


## §6 qq-特征标、相交膜与规范折纸

**[00:59:23–00:59:58]** §6 qq-特征标、相交膜与规范折纸 · 构造

> Okay, so now I want to speed up a little bit and explain about the observables, which I introduced yesterday. So the question is, can we interpret the local observables in gauge theory in the language of branes, which we were discussing here? And so it turns out that this observable, Y, X plus epsilon 1 plus epsilon 2, plus, so...

好，那么现在我想稍微加快一点，讲讲我昨天引入的可观测量。问题是，我们能不能用我们这里一直在讨论的膜的语言来解释规范理论中的局域可观测量？结果发现，这个可观测量，Y，X 加上 epsilon 1 加上 epsilon 2，再加上，那么……

**[00:59:59–01:01:12]** §6 qq-特征标、相交膜与规范折纸 · 构造

> Ah. so let's do now theory with epsilon 3 finite then it turns out that this combination y plus lambda over y which I wrote yesterday gets an nontrivial generalization so now it becomes it actually becomes an infinite series and it took me some time to compute it with enough accuracy to recognize a certain structure so originally I was working in the theory in the limit when epsilon goes to 0, epsilon 1, epsilon 2. And so you don't see such a factor. Again, it's a... So here you can ask, how about the symmetry exchanging epsilon 1 and epsilon 2? Well, this combination is actually is symmetric, again, because of the fact that the sum of four guys is equal to 0.

啊。那么现在我们来做 epsilon 3 有限的理论，结果发现我昨天写的 y 加 lambda 除以 y 这个组合得到了一个非平凡的推广，现在它变成了，它实际上变成了一个无穷级数，我花了一些时间才把它算到足够的精度，从而认出某种结构，所以最初我是在 epsilon 趋于 0、epsilon 1、epsilon 2 的极限下的理论中工作。所以你看不到这样的因子。再说，它是一个……所以这里你可以问，交换 epsilon 1 和 epsilon 2 的对称性怎么样？嗯，这个组合其实是对称的，同样，因为四个东西之和等于 0。

**[01:01:13–01:01:52]** §6 qq-特征标、相交膜与规范折纸 · 构造

> So this is negative epsilon 2 plus epsilon 3, and this is negative epsilon 2 plus epsilon 4. So you can exchange epsilon 2, epsilon 1. It's actually an infinite sum. So the nice observable, which is called the qq-character for N=2* theory, it's an infinite sum. So it's a sum, and so when you recognize what is this sum over, it's a sum over a single partition, and then there is some ratio of things.

所以这是负 epsilon 2 加 epsilon 3，而这是负 epsilon 2 加 epsilon 4。所以你可以交换 epsilon 2、epsilon 1。它其实是一个无穷和。所以这个很好的可观测量，叫做 N=2* 理论的 qq-特征标，它是一个无穷和。所以它是一个和，而当你认出它是对什么求和时，它是对单个分拆的求和，然后还有某些东西的比值。

**[01:01:55–01:02:39]** §6 qq-特征标、相交膜与规范折纸 · 构造

> taken over, again, the product over there, addable and removable boxes, but now the contents of those boxes are counted with different coefficients, with coefficients epsilon 1, epsilon 2, similar things, and then some rational function epsilon 1, epsilon 3, and epsilon 4. So what's so special about this crazy combination of observables?

同样，取那里的乘积，可加框和可去框，但现在那些框的内容用不同的系数来计数，用系数 epsilon 1、epsilon 2，诸如此类，然后还有某个关于 epsilon 1、epsilon 3 和 epsilon 4 的有理函数。那么这组疯狂的可观测量组合到底有什么特别之处？

**[01:02:39–01:03:15]** §6 qq-特征标、相交膜与规范折纸 · 构造

> The special fact about it is that it has access to non-trivial relations between the instanton contributions of different instanton charge. So the main claim is that if I call this the observable X of X, the expectation value in N=2* theory with epsilons has no poles in x.

它特别的地方在于，它能够触及不同瞬子电荷的瞬子贡献之间的非平凡关系。所以主要的论点是，如果我把这个可观测量称为 X 的 X，那么在带 epsilon 的 N=2* 理论中，它的期望值在 x 中没有极点。

**[01:03:16–01:03:49]** §6 qq-特征标、相交膜与规范折纸 · 构造

> So each term, the expectation value of each contribution, of each summand here, in a particular instanton sector, given by a particular set of partitions, has a complicated structure of poles and zeros, but they cancel in the whole sum. And so you can ask, but what does it come from? So where do I get such an expression from? And the hint is that these contents are measured using epsilon 3 and epsilon 4.

所以每一项，这里每一个求和项的期望值，在由一组特定分拆给出的特定瞬子扇区中，有着复杂的极点和零点结构，但它们在总和中相互抵消。于是你可以问，但这是从哪儿来的？我从哪里得到这样的表达式？线索在于，这些内容是用 epsilon 3 和 epsilon 4 来度量的。

**[01:03:49–01:04:35]** §6 qq-特征标、相交膜与规范折纸 · 构造

> And when you look carefully about this pre-factor, so I gave you one example of that, you realize this is actually an integral over an auxiliary moduli space of instantons. So this X of X is actually the sum over the moduli space of instantons of charge K of rank 1, but these instantons now are living on the plane C^2_{34}.

而当你仔细看这个前因子时——我给过你一个这样的例子——你会意识到这其实是对一个辅助的瞬子模空间的积分。所以这个 X 的 X 其实是对电荷 K、秩 1 的瞬子模空间的求和，但这些瞬子现在生活在一个平面 C^2_{34} 上。

**[01:04:36–01:05:14]** §6 qq-特征标、相交膜与规范折纸 · 构造

> and then some class. So then you ask yourself, okay, how do I engineer such an observable? So where could it come from? So there is an auxiliary gauge theory, four-dimensional gauge theory. So these are the instantons in that gauge theory. And now this epsilon-1 dependence is such that it looks like N=2* gauge theory with mass epsilon-1. So playing the role of the mass.

然后还有某个类。于是你问自己，好，我要怎么构造这样一个可观测量？它能从哪儿来？有一个辅助的规范理论，四维规范理论。这些就是那个规范理论中的瞬子。而现在这个 epsilon-1 依赖是这样的：它看起来像是质量为 epsilon-1 的 N=2* 规范理论。所以 epsilon-1 扮演了质量的角色。

**[01:05:21–01:05:57]** §6 qq-特征标、相交膜与规范折纸 · 构造

> So where is it in this construction which I sketched? So I had N D5-branes macroscopically spanning the complex plane C^2_{12}, and somewhere here there is another theory living on the transverse plane C^2_{34}. And so here the rank is 1. I'm summing over a single partition.

那么它在我勾勒的这个构造中的哪里呢？我有 N 个宏观上张成复平面 C^2_{12} 的 D5-膜，而在这里的某处有另一个理论生活在横向平面 C^2_{34} 上。所以这里的秩是 1。我在对单个分拆求和。

**[01:05:57–01:06:40]** §6 qq-特征标、相交膜与规范折纸 · 构造

> And what's miraculous is that, so I have, here I have a summation of instantons, and here I have a summation of instantons, and I'm weighting the instantons with the same parameter Q. So it means that these are kind of, these instantons are shared between the two components of the spacetime. So long story short, you just need to study the configuration of intersecting branes. So add D5-brane.

而神奇的是，我在这里有瞬子的求和，在这里也有瞬子的求和，而且我用同一个参数 Q 给这些瞬子加权。所以这意味着这些瞬子有点像是，这些瞬子是在时空的两个分支之间共享的。长话短说，你只需要研究相交膜的构型。所以加上 D5-膜。

**[01:06:45–01:07:28]** §6 qq-特征标、相交膜与规范折纸 · 构造

> C^2_{34}. So it's a different sub-bundle. So it intersects the plane on which the four-dimensional space on which the rank-N theory lives at one point. And so to the low-energy observer who lives here, this additional theory just looks like a local operator coming from something very heavy. So it's something which sits here. And so that's the observable.

C^2_{34}。所以这是一个不同的子丛。所以它与秩 N 理论所生活的四维空间所处的那个平面相交于一点。而对于生活在这里的低能观测者来说，这个额外的理论看起来就像是从某个非常重的东西来的局域算符。所以它是坐在这里的某个东西。而这就是那个可观测量。

**[01:07:28–01:08:10]** §6 qq-特征标、相交膜与规范折纸 · 构造

> that we are computing here. But really, fundamentally, this is just a partition function of a combined system, combined theory consisting of n branes stretched in this direction and one brane stretched in that direction. And the parameter x is nothing but the Coulomb parameter, Coulomb modulus of that theory.

我们这里在计算的可观测量。但真正从根本上说，这只是一个组合系统、组合理论的配分函数，这个组合理论由在这个方向上伸展的 n 个膜和在那个方向上伸展的一个膜组成。而参数 x 不过是那个理论的库仑参数、库仑模量。

**[01:08:11–01:08:36]** §6 qq-特征标、相交膜与规范折纸 · 构造

> String theoretically. So now if you have a combined system of branes stretching this way and that way, you have different types of open strings. So you have open strings which end with both ends on the horizontal brane. So those will furnish the degrees of freedom of U(N) gauge theory. You have open strings which with both ends on that brane, those furnish the fields of U(N) gauge theory. But there is a new sector.

从弦论上说。所以现在如果你有一个由这样和那样伸展的膜组成的组合系统，你会有不同类型的开弦。有两端都落在水平膜上的开弦。那么这些会提供 U(N) 规范理论的自由度。你也有两端都在那个膜上的开弦，那些提供 U(N) 规范理论的场。但有一个新的扇区。

**[01:08:41–01:09:12]** §6 qq-特征标、相交膜与规范折纸 · 构造

> coming from the branes which with one end, coming from strings with one end on horizontal brane and one end on the vertical brane. So it is integrating out those strings that I produce these couplings. So this is from the H strings. So those products, those ratios of Y-observables are precisely the contributions of those off-diagonal modes. Whereas...

来自那些一端的膜……来自一端在水平膜上、一端在垂直膜上的弦。所以正是对那些弦积分出来，才产生了这些耦合。所以这是来自 H 弦。所以那些乘积，那些 Y-可观测量的比值，正是那些非对角模式的贡献。而……

**[01:09:14–01:09:45]** §6 qq-特征标、相交膜与规范折纸 · 构造

> This pre-factor comes from the vertical-vertical strings. So these are the weights for the instanton integration on the vertical brane. And so that's the beginning of a beautiful story where after some trials and errors you realize that you can study more general configurations. You don't have to study only transversal brane intersections. You can study more sophisticated arrangements.

这个前因子来自垂直-垂直弦。所以这些是垂直膜上瞬子积分的权重。所以这是一个美丽故事的开端：经过一些反复试错，你意识到你可以研究更一般的构型。你不必只研究横向的膜相交。你可以研究更精细的排布。

**[01:09:56–01:11:17]** §6 qq-特征标、相交膜与规范折纸 · 构造

> So you can have N_{AB} branes wrapping C^2_{AB} inside C^4, and you can study the combined system. So viewed from the point of view of the observer living on one of these sheets, those would correspond to local, so point-like, and surface-like observables. So you get surface observables when you have things which intersect along a complex line. For example, you can have C^2_{12} theory coupled to C^2_{13} theory. So these two four-dimensional theories share a two-dimensional space, so there are some degrees of freedom which propagate along a two-dimensional kind of cosmic string inside the four-dimensional space-time.

所以你可以有 N_{AB} 个膜在 C^4 内部包裹 C^2_{AB}，然后你可以研究这个组合系统。所以从生活在其中一张膜片上的观测者来看，那些会对应于局域的，也就是点状的，以及面状的可观测量。当你有沿复直线相交的东西时，你就得到面可观测量。例如，你可以有 C^2_{12} 理论耦合到 C^2_{13} 理论。所以这两个四维理论共享一个二维空间，于是在四维时空内部有一些自由度沿着一根二维的、类似宇宙弦的东西传播。

**[01:11:17–01:12:03]** §6 qq-特征标、相交膜与规范折纸 · 构造

> and so this can be analyzed using this formalism producing interesting formulas and in particular you can get so this whole thing is called gauge origami because if you try to draw this you see a lot of folded pieces of paper hence the name so you can have six stacks of branes in addition and that's probably the most interesting part of the story you can do orbifolds

所以这可以用这套形式来分析，产生有趣的公式，特别是你可以得到……所以这整套东西叫做规范折纸，因为如果你试着把它画出来，你会看到许多折叠的纸片，名字就是这么来的。所以此外你还可以有六叠膜，而这大概是故事中最有趣的部分：你可以做轨形。


## §7 轨道流形、ADE 箭图与 BPS/CFT 对应

**[01:12:03–01:12:39]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

> So you can make these spaces, so these spaces so far were locally flat, so there were some singularities coming from intersections of those branes, but you can make things even more interesting by performing orbifolds by some discrete subgroups of the group SU(4), and so that way we can get, let me sketch two important outcomes.

所以你可以让这些空间——目前为止这些空间都是局部平坦的，虽然有一些来自那些膜相交的奇点——但你可以通过按群 SU(4) 的某些离散子群做轨形，让事情变得更有趣，这样我们就能得到，让我勾勒两个重要的结果。

**[01:12:39–01:14:04]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

> so additional orbit faults so let's let's go back to the theory so let's let's study the setup which we start with with the so I had the rank n theory on C^2_{12} and maybe rank p theory on C^2_{34} so this is this setup is sometimes called the crossed instantons so this configuration is like a cross except it's a quaternionic cross and my instantons are living on that so what one can do, one can pick a subgroup finite dimensional, finite subgroup of SU so there is an ADE classification of these subgroups and adapt the setup to the string construction where you place your original string theory on the orbifold so the orbifold will be so the group gamma will be acting on the SU(4) part

所以附加的轨形，那么让我们回到理论，让我们研究我们出发的这个设置，我有在 C^2_{12} 上的秩 n 理论，也许还有在 C^2_{34} 上的秩 p 理论，所以这个设置有时被称为交叉瞬子，所以这个构型像一个十字，只不过是一个四元数十字，而我的瞬子就生活在那上面。所以可以做的是，你可以选一个子群，SU 的有限维、有限子群，这些子群有 ADE 分类，然后把这个设置调整到弦构造中，把你的原始弦论放在轨形上，那么轨形会是，群 gamma 会作用在 SU(4) 部分上。

**[01:14:06–01:14:53]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

> So let me just state the result. The result is that instead of the U(N) theory, we'll now get the Quiver theory. So Quiver will be one of the affine Dynkin diagrams of ADE type. So here this classification, depending on the type of the group gamma you choose. So these are A type, these are D type, and then there are E6 hat.

所以我只陈述结果。结果是，现在我们得到的不是 U(N) 理论，而是箭图理论。这个箭图会是 ADE 型仿射 Dynkin 图中的一个。所以这里这个分类，取决于你所选的群 gamma 的类型。这些是 A 型，这些是 D 型，然后还有 E6 hat。

**[01:15:02–01:16:25]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

> So there are two series and three exceptional cases. So the gauge groups which you get will be the factors will be labeled by the vertices of the diagram, and the ranks will be given by the Dynkin labels. So these are the dimensions of irreducible representations of the group gamma. So for the A-type, you'll get the circular quiver with all ranks equal to N. For D-type, you will have N and then 2N, 2N. And for 6 will be N, 2N, 3N, 2N, 2N, N, N.

所以有两个系列和三个例外情形。你得到的规范群，其因子将由图的顶点标号，而秩将由 Dynkin 标号给出。所以这些是群 gamma 的不可约表示的维数。所以对 A 型，你会得到环形箭图，所有秩都等于 N。对 D 型，你会有 N，然后是 2N、2N。而对于 6，会是 N、2N、3N、2N、2N、N、N。

**[01:16:25–01:17:06]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

> and so on. So these numbers, what they do, they solve the equation. So you can check that for each node, twice the rank of the group at the node is equal to the sum of the ranks of the groups at the neighboring nodes. And so this is the gauge group, and the bifundamental content is also depicted by the diagram. These are the hypermultiplets and the bifundamental representation corresponding to the edges.

等等。这些数，它们做的是，它们解这个方程。所以你可以验证，对每个节点，节点处群秩的两倍等于相邻节点处群秩之和。所以这就是规范群，而双基本内容也由图描绘出来。这些是对应于边的超多重态和双基本表示。

**[01:17:06–01:17:36]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

> In particular, so this theory has many more couplings, so there are coupling constants, Q, I, for each node, so the string theory origin is that they come from the twisted sectors, in the closed strings in the twisted sector, so you can play with those parameters and, for example, you can send some of these couplings to zero, that way...

特别是，这个理论有更多的耦合，所以每个节点都有耦合常数，Q，I，它从弦论上的起源是，它们来自扭曲扇区，来自扭曲扇区中的闭弦，所以你可以摆弄这些参数，例如，你可以把其中一些耦合送到零，那样……

**[01:17:36–01:18:54]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

> you can decouple some of the nodes and make, create theories with fundamental hypermultiplets as opposed to bifundamental so in that way you can simplify some of these formulas and so people explore this main property that the expectation value of such observable has no poles in X and from that one can derive various differential equations on correlation functions, and discovers that these equations were written many, many years ago in a completely different context, in the context of two-dimensional conformal field theories, and so that's the strength, this is the strengthening of the BPS CFT correspondence. One derives in particular BPZ and KZ and KZB equations.

你就可以解耦一些节点，创造出带有基本超多重态而不是双基本超多重态的理论，这样你就可以简化其中一些公式，所以人们探索这个主要性质：这种可观测量的期望值在 X 中没有极点，由此可以推出关于关联函数的各种微分方程，并且发现这些方程在很多很多年前就已经在一个完全不同的背景下写出来了，在二维共形场论的背景下，所以这就是力量所在，这就是 BPS/CFT 对应的加强。人们特别地推出 BPZ、KZ 和 KZB 方程。

**[01:18:58–01:19:42]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

> So this is in four dimensions, right? So these are the equations on BPS correlators in four dimensions, but the equations happen to be the equations from two-dimensional CFT. So that's the correspondence. The second type of orbifolds, which is useful to study, are the orbifolds which involve spacetime itself. Yes? Yes, yes. In fact...

所以这是在四维中，对吧？这些是四维中 BPS 关联函数上的方程，但这些方程碰巧是二维 CFT 的方程。所以这就是那个对应。第二类值得研究的轨形，是涉及时空本身的轨形。对吗？对，对。事实上……

**[01:19:42–01:20:12]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

> If you do it properly, the technical term is that we're studying regular branes, not fractional, but regular branes at orbifold singularity. That theory is not only N=2 supersymmetric, it is N=2 superconformal in the UV. We studied mass-deformed version. This orbifolding can be carried over and write a more sophisticated formula of that type.

如果你做得恰当，技术性的说法是，我们研究的是正则膜，不是分数膜，而是轨形奇点处的正则膜。这个理论不仅是 N=2 超对称的，它在紫外还是 N=2 超共形的。我们研究了质量形变的版本。这种轨形操作可以搬过来，写出一个更精细的那种类型的公式。

**[01:20:13–01:20:50]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

> But what's interesting is that since this orbifolding does something non-trivial to this transfer space, which happens to be the space on which this auxiliary theory lives. So now these qq-characters are obtained by integrating over the moduli space of instantons on the ALE spaces. So you see this space, if you resolve singularities, becomes the asymptotically local Euclidean space.

但有趣的是，由于这种轨形对这个横向空间做了某种非平凡的事情，而这个横向空间恰好是这个辅助理论所生活的空间。所以现在这些 qq-特征标是通过在 ALE 空间上的瞬子模空间上积分得到的。所以你看这个空间，如果你消解奇点，它会变成渐近局部欧氏空间。

**[01:20:50–01:22:04]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

> and the instanton moduli space, so that space was studied by Nakajima in particular who found long time ago that the cohomology of those spaces realize their representations of Kac–Moody algebras and so now we have a kind of new use for those spaces so they furnish their observables in quiver gauge theories whose expectation values are you have this nice regularity property from which the equations follow and so the second type of observables is obtained by taking the orbifold let's say I will take the Z_N orbifold acting on the visible part of spacetime by rotations in the plane in the two-dimensional real plane and compensating so by saying let's say

而瞬子模空间，那个空间被研究过，特别是 Nakajima 很久以前发现这些空间的上同调实现了 Kac–Moody 代数的表示，所以现在我们对那些空间有了一种新的用法：它们在箭图规范理论中提供可观测量，这些可观测量的期望值具有这种很好的正则性，方程由此推出。所以第二类可观测量是通过取轨形得到的，比如说，我取 Z_N 轨形，它通过在实二维平面中的旋转作用在时空的可见部分上，并作补偿，比如说……

**[01:22:10–01:23:18]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

> so this group has to be embedded into the group SU(4) in order to preserve spacetime supersymmetry so one way to embed it is to make it act on let's say the fourth coordinate in the opposite weight compared to the weight of z_2 so this is not always compatible with the gamma group so it is compatible so works for Gamma of A type. And so this type of orbifolding leads to surface defects in 4d gauge theory. The idea being that as a complex manifold, so if I take C^2_{12}, and mod out by Z_N acting in this space, as a complex manifold, it is isomorphic to C^2. You simply use the coordinates z_2^N as the new coordinate.

所以这个群必须嵌入群 SU(4) 中，以保持时空超对称，所以嵌入它的一种方式是，让它作用在比如说第四个坐标上，取与 z_2 的权相反的权，所以这并不总是与 gamma 群兼容，所以它是兼容的，这对 A 型的 Gamma 成立。所以这类轨形会导致四维规范理论中的面缺陷。其想法是，作为一个复流形，如果我取 C^2_{12}，然后对作用在这个空间中的 Z_N 取商，作为一个复流形，它同构于 C^2。你只需把坐标 z_2^N 当作新坐标。

**[01:23:19–01:23:50]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

> but of course this map has some singularity at z_2 = 0 and this is where this defect is sitting so you can model the theory with defect by a theory without defect living on the covering space and so it's a very useful trick and so this has been studied and this is where you get the KZ and KZB equations from but if you, so this is, but it's, it works only for the A-type theories

当然这个映射在 z_2 = 0 处有一些奇性，而缺陷就坐在那里，所以你可以用在覆盖空间上生活的无缺陷理论来模拟带缺陷的理论，所以这是一个非常有用的技巧，这已经被研究过了，KZ 和 KZB 方程就是从这里来的，但如果，所以这是，但它只对 A 型理论成立。

**[01:23:50–01:25:01]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

> And for the D and E type theories, this group has to be extended, again, similar to what Nati was talking about yesterday. So Z_N actually gets extended to Z_{2n}, and you make it act on z_3, z_4 by the simultaneous rotation. And so that gives you different type of defects for which one can also write equations, but not yet been identified with equations in CFT. So this is what Norton Lee, for example, is working on. So I hope I've kind of painted with the, you know, white strokes some picture of an interesting class of theories and computations one can do with them. We, of course, we're very far from the original goal of understanding the transition from the ultraviolet

而对于 D 型和 E 型理论，这个群必须被扩充，同样，类似于 Nati 昨天讲的那样。所以 Z_N 实际上被扩充为 Z_{2n}，你让它通过同时旋转作用在 z_3、z_4 上。这样就给了你不同类型缺陷，人们也可以为它们写出方程，但还没有被认作 CFT 中的方程。所以这正是例如 Norton Lee 正在研究的东西。所以我希望我大概用，你知道，白色笔触勾勒出了一类有趣的理论以及可以对它们进行的计算的图景。我们当然离最初的目标还很远，那个目标是理解从紫外的……


## §8 总结、未完成问题与问答

**[01:25:02–01:25:31]** §8 总结、未完成问题与问答 · 题外

> description of gauge theory to its infrared effective description, but we've gained some mileage, and I'm hopeful that we can progress further, and in particular, the difficult question of finding the right degrees of freedom for describing low energy gauge theory, I think, might be found.

规范理论描述到它的红外有效描述的过渡，但我们已经取得了一些进展，而且我希望我们能继续前进，特别是，为描述低能规范理论寻找正确自由度这个困难问题，我认为是可能被找到的。

**[01:25:31–01:26:06]** §8 总结、未完成问题与问答 · 题外

> continuing along the slides. Thank you for your attention. Thank you. Thank you so much, Nikita. So, you want to take some questions? Yes, sure. Yeah, there are some questions, maybe, yeah. Professor, here, when we're computing the partition function, we're considering the gauge theory of U(N). Is that N the same N as the N D5-branes wrapping? Yes, yes. Okay, so how is that, like...

继续看幻灯片。谢谢大家的注意力。谢谢。非常感谢你，Nikita。那么，你愿意接受一些问题吗？是的，当然。嗯，有一些问题，也许，嗯。教授，这里，当我们计算配分函数时，我们考虑的是 U(N) 规范理论。那个 N 和包裹的 N 个 D5-膜是同一个 N 吗？对，对。好，那么那是怎么回事，就像……

**[01:26:07–01:26:34]** §8 总结、未完成问题与问答 · 题外

> So I can actually, maybe I should explain, comment on something. So remember in the setup, which I was explaining, so we are in 10 dimensions. And so here I used four dimensions and another four dimensions, but there is this additional two dimensions, which if you follow the logic carefully, this was the torus, the dual.

所以我其实可以，也许我应该解释、评论一下某件事。记住在我一直在解释的设置中，我们处在 10 维。这里我用了四维和另外四维，但还有这额外的两维，如果你仔细跟随逻辑，这就是环面，对偶的……

**[01:26:35–01:27:08]** §8 总结、未完成问题与问答 · 题外

> torus, which in the limit, we work in the compactified. So there is additional two dimensions. And so when I draw this picture, I have to specify where on that transverse plane my branes are sitting. So they feel this space, but they are point-like on that space. And so those points are precisely the parameters A1, A2, AN, and the parameter X. So these are...

环面，在这个极限下，我们是在紧化后的……中工作。所以还有额外的两维。所以当我画这幅图时，我必须指定我的膜坐落在那个横向平面上的哪里。所以它们感受到这个空间，但它们在那个空间上是点状的。而那些点正是参数 A1、A2、AN，以及参数 X。所以这些是……

**[01:27:08–01:28:20]** §8 总结、未完成问题与问答 · 题外

> complex parameters. So that's maybe one way to see that that N is that N. So I have N A's, one X, and then one way to interpret this instanton contributions is to say that I had, so the instantons in string theory picture came from D1 strings wrapping the base. So they're all here, but They're also somewhere here. And so those points which I drew yesterday when I was taking A1, A2, and so on, and then was stepping distance epsilon 1 or epsilon 2 out, these are precisely the positions of those dual districts. And so some of them in that formula, so we have now additional shadow of the point X, which is now measured in steps of epsilon 3 and epsilon 4.

复参数。所以这也许是看出那个 N 就是那个 N 的一种方式。所以我有 N 个 A，一个 X，然后解释这些瞬子贡献的一种方式是，我有的，弦论图像中的瞬子来自包裹底空间的 D1 弦。所以它们都在这里，但它们也在这里的某处。而我昨天在取 A1、A2 等等，然后向外走距离 epsilon 1 或 epsilon 2 时画出的那些点，正是那些对偶〔?〕的位置。所以公式里它们中的一些，我们现在有了点 X 的额外影子，它现在是用 epsilon 3 和 epsilon 4 的步长来度量的。

**[01:28:20–01:28:48]** §8 总结、未完成问题与问答 · 题外

> These are epsilon 1, epsilon 2. So this is maybe a few more details which clarify the picture. Any more questions? Yeah. Oh, when you gauge the Z_N symmetry on the string at the end and you get your surface defects, which... Don't gauge, so it's all before. Yeah, but isn't all before being the same as gauging on the worldsheet? Are they different? On the worldsheet, yes, yes, but we are...

这些是 epsilon 1、epsilon 2。所以这也许是一些澄清图景的更多细节。还有更多问题吗？有。哦，当你在最后在弦上把 Z_N 对称性规范化并得到你的面缺陷时，那……不要规范化，所以这都是在此之前。对，但轨形不就是与世界面上规范化一样吗？它们不同吗？在世界面上，是的，是的，但我们是在……

**[01:28:48–01:29:17]** §8 总结、未完成问题与问答 · 题外

> But I'm not describing it in worldsheet terms. Oh, yeah, that's fair. This is the space-time description. Yeah, sure, sure. So when you do the Z_N orbifold and you get these surface operators in your Yang–Mills, do we know what these surface defects are? So we have some, yeah. So we engage theory terms. These are singularities where the curvature...

但我不是用世界面的语言描述的。哦，对，有道理。这是时空描述。对，当然，当然。所以当你做 Z_N 轨形并且在 Yang–Mills 中得到这些面算符时，我们知道这些面缺陷是什么吗？所以我有一些，对。所以用规范理论的话来说，这些是奇点，其中曲率……

**[01:29:18–01:29:50]** §8 总结、未完成问题与问答 · 题外

> The fundamental curvature has a delta function singularity. Okay. So it will be singularity localized at z_2 = 0 point. The coefficient of this delta function singularity can depend on z_1 and z_2, z_1 and ar z_1. And so what it describes, it describes a map from the line, complex line, the plane, C1.

基本曲率有一个 delta 函数奇点。好。所以它会是在 z_2 = 0 点处局域的奇点。这个 delta 函数奇点的系数可以依赖于 z_1 和 z_2，z_1 和 \bar z_1。所以它描述的是，它描述了一个从直线、复直线、平面 C1 出发的映射。

**[01:29:50–01:30:27]** §8 总结、未完成问题与问答 · 题外

> to an orbit of this residue under the group So the generic residue would define the flag variety. So this is the complete flag variety, U(N) over (U(1))^N. And so the surface defects, they are kind of two-dimensional sigma models valued in the flag varieties or in some vector bundles of flag varieties coupled to the supersymmetric gauge theory in the bulk. Is that the same as a 't 't Hooft monopole?

到这个留数在群作用下的轨道的映射。所以一般留数会定义旗簇。所以这是完全旗簇，U(N) 除以 (U(1))^N。所以这些面缺陷，它们是一种取值于旗簇或旗簇的某些向量丛的二维 sigma 模型，与体内的超对称规范理论耦合。这和 't Hooft 单极子是一回事吗？

**[01:30:27–01:31:10]** §8 总结、未完成问题与问答 · 题外

> because you're drilling out... No, no, 't Hooft monopoles are line defects. Oh, okay, okay. So these are surface defects. These are, yeah, they don't correspond to a particle in theory. So these are really something which you bring into the theory as an observer. Okay, thank you. Yes, yes, so that's a good, good, good question, point. See, so what this observer sees...

因为你在钻掉……不，不，'t Hooft 单极子是线缺陷。哦，好，好。所以这些是面缺陷。这些是，对，它们不对应于理论中的一个粒子。所以这些真的是你作为观测者带进理论里的东西。好，谢谢。对，对，所以这是一个好，好，好的问题和要点。看，那么这个观测者看到的……

**[01:31:10–01:31:42]** §8 总结、未完成问题与问答 · 题外

> So she sees N=2* theory with gauge group U(N) with a mass epsilon 3. But there is another observer who sits here. So she sees U(1) theory with also N=2*, but with a mass epsilon 1. So there are different theories on different spaces interacting through a local defect. So they share, there is a kind of junction, if you like.

所以她看到的是规范群为 U(N)、质量为 epsilon 3 的 N=2* 理论。但还有另一个观测者坐在那里。所以她看到的是同样 N=2* 的 U(1) 理论，但质量为 epsilon 1。所以不同的空间上有不同的理论，通过一个局域缺陷相互作用。所以它们共享，可以说有一种连接。

**[01:31:43–01:32:10]** §8 总结、未完成问题与问答 · 题外

> It's like in Josephson junctions, you have two wires, one wire carries one theory, another wire carries another theory, but then you bring them in contact, and you can probe one theory by another. So the reason why this mass is epsilon-1 is that this rotation, the setup used some twist, and so the twist, the mass is the way the twist acts on the normal direction to the brane.

就像在约瑟夫森结中，你有两根导线，一根导线承载一个理论，另一根导线承载另一个理论，但然后你把它们接触起来，你就可以用一个理论来探测另一个理论。所以这个质量是 epsilon-1 的原因是，这个旋转，这个设置用了某种扭曲，所以对于这个扭曲，质量就是扭曲作用在膜的法向上的方式。

**[01:32:11–01:32:43]** §8 总结、未完成问题与问答 · 题外

> For these branes, the tangent directions are 1 and 2, and 3 and 4 are normal directions. But for this brane, the tangent directions are 1 and 2, sorry, the tangent directions are 3 and 4, and normal directions are 1 and 2. So here is 3, 4, and this is 1, 2. So the mass of the matter field is the twist of the transverse direction. So in this more general origami story,

对这些膜来说，切方向是 1 和 2，而 3 和 4 是法方向。但对这个膜来说，切方向是 1 和 2，抱歉，切方向是 3 和 4，法方向是 1 和 2。所以这里是 3、4，而这是 1、2。所以物质场的质量就是横向方向的扭曲。所以在这个更一般的折纸故事中……

**[01:32:43–01:33:23]** §8 总结、未完成问题与问答 · 题外

> You will have, you know, theories living on the A-B brane, and then the masses will be epsilon C and epsilon D for the complement. Any more questions? So what kind of guess theories we can extend this localization beyond U(N)? Very good question. So, well, first of all, these are quiver theories, but of course they're all products of U(N)s. So the method which I'm using...

你会有的，你知道，生活在 A-B 膜上的理论，然后质量将是补集的 epsilon C 和 epsilon D。还有更多问题吗？那么什么样的规范理论，我们能把这套局域化推广到 U(N) 之外吗？非常好的问题。嗯，首先，这些都是箭图理论，但当然它们全都是 U(N) 的乘积。所以我一直在用的方法……

**[01:33:23–01:34:23]** §8 总结、未完成问题与问答 · 题外

> So far, I used the compactification of the moduli space of instantons by the torsion-free sheaves or the noncommutativity of instantons. So that only works for U(N). For classical gauge groups, orthogonal or symplectic, there is an ADHM construction for the singular moduli space. So for some theories, which are asymptotically free, You can use other cohomology theories to compute things. You cannot do it by localization the way I did it, because then you really have a singular locus. But there are some cohomology theories which deal with singular spaces, like intersection cohomology of Goresky and MacPherson. But it doesn't cover the interesting cases of asymptotically conformal theory, so it's not satisfactory. So there is a program which I've been trying to explore for...

到目前为止，我用无挠层或非交换瞬子来紧化瞬子模空间。所以那只对 U(N) 有效。对经典规范群，正交群或辛群，有一个奇异模空间的 ADHM 构造。所以对于一些理论，那些渐近自由的理论，你可以用其他上同调理论来计算。你不能像我那样用局域化来做，因为那样你真的有一个奇异轨迹。但有一些处理奇异空间的上同调理论，比如 Goresky 和 MacPherson 的相交上同调。但它不覆盖渐近共形理论那些有趣的情形，所以并不令人满意。所以有一个我一直在尝试探索的纲领……

**[01:34:24–01:34:52]** §8 总结、未完成问题与问答 · 题外

> The program uses very large compactification of the moduli space of instantons, which works for any gauge group, which uses the idea of Michael Atiyah from a long time ago that gauge instantons in four dimensions can be mapped to the sigma model instantons in two dimensions.

这个纲领使用瞬子模空间的非常大的紧化，它对任意规范群都有效，它使用 Michael Atiyah 很久以前的想法：四维中的规范瞬子可以映射到二维中的 sigma 模型瞬子。

**[01:34:52–01:35:23]** §8 总结、未完成问题与问答 · 题外

> for the target space being the affine Grassmannian, so the loop space of the group. So you can use Kontsevich stable map compactification to get a space, smooth space on which you can do localization like I did so far. The price, unfortunately, at the moment is still too high because you have many, many, many fixed points. You have much more.

其目标空间是仿射 Grassmann 流形，也就是群的环路空间。所以你可以用 Kontsevich 稳定映射紧化来得到一个空间，一个光滑空间，在它上面你可以像到目前为止那样做局域化。可惜目前代价仍然太高，因为你有很多、很多、很多不动点。你有更多……

**[01:35:23–01:35:52]** §8 总结、未完成问题与问答 · 题外

> combinatorics to deal with then just enumeration of partitions. So this is just, it's technically complicated, but conceptually it is possible. So in that way, we can do any gauge group, any matter representation, sky's the limit. Maybe with the advancement of AI, it could become automated or something. Thanks.

要处理的组合问题就只是分拆的枚举。所以这只是，它在技术上很复杂，但概念上是可行的。所以那样的话，我们可以做任意规范群、任意物质表示，没有上限。也许随着 AI 的进步，它可以变得自动化之类的。谢谢。

**[01:35:55–01:36:19]** §8 总结、未完成问题与问答 · 题外

> Okay, then maybe if we have no more questions. Let us thank Nikita. Nikita, we are grateful to have you at CIMIS and lecturer at our school. Thank you so much. Thank you. And we'll be back in 20 minutes for Nathan Seiberg's lecture.

好，那么也许如果没有更多问题了。让我们感谢 Nikita。Nikita，我们很感激你能来到 CIMIS 并作为讲师参加我们的学校。非常感谢。谢谢。我们 20 分钟后回来，接下来是 Nathan Seiberg 的讲座。
