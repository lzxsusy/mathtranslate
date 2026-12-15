# Nikita Nekrasov, Pre-Strings 2026, Supersymmetric Gauge Theories, Localization, and Gauge Origami · 第 2 讲（2/5）— 英中对照

英文＝转写纠错稿，中文＝对照本课程 BLK-004 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。
本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。


## §1 开场与回顾：扭转 N=2 超 Yang–Mills 的拓扑荷项

**[00:00:04–00:02:48]** §1 开场与回顾：扭转 N=2 超 Yang–Mills 的拓扑荷项 · 正文

> Can you hear me? Yes. Yeah, it's on. Yeah, I think it should be on. Okay. Okay, welcome back. Okay, so... Now we will have the second session of Professor Nekrasov's lecture. Take it away. Thank you. So yesterday we started exploring your N=2 super Yang-Mills theory in twisted formulation. So let's finish that calculation. So I saw that the action of the theory had two parts. So one was the integral of the four-form observable associated to some invariant polynomial on the Lie algebra. And this polynomial was chosen to be a quadratic function. So essentially quadratic Casimir on the Lie algebra times some complex constant, which today we'll denote as tau_0.

你们能听见我吗？能。对，开着。对，我觉得应该是开着的。好。好，欢迎回来。好，那么……现在我们开始 Nekrasov 教授讲座的第二讲。请你讲吧。谢谢。那么昨天我们开始探讨你们的 N=2 超对称 Yang–Mills 理论的扭曲表述。那我们把这个计算做完。我们看到这个理论的作用量有两部分。一部分是某个与李代数上不变多项式相对应的四形式可观测量的积分。而这个多项式被选为二次函数。所以本质上就是李代数上的二次 Casimir 乘以某个复常数，今天我们把它记作 tau_0。

**[00:02:48–00:03:24]** §1 开场与回顾：扭转 N=2 超 Yang–Mills 的拓扑荷项 · 正文

> so this four-form observable which we were supposed to calculate as an exercise actually turns out to be pretty simple in this case it is just the the density of a topological charge so it's some expression which we can construct out of the curvature of the gauge field I apologize yesterday I didn't write the formula for the curvature so remember we were so our basic field

所以这个我们本该作为习题计算的四形式可观测量，在这个情形下其实结果相当简单，它就是拓扑荷的密度，就是我们可以用规范场的曲率构造出来的某个表达式。我道歉，昨天我没有写出曲率的公式。所以记得我们当时……我们的基本场

**[00:03:24–00:04:59]** §1 开场与回顾：扭转 N=2 超 Yang–Mills 的拓扑荷项 · 正文

> is a gauge field, which is a connection on some principal bundle. So X is our spacetime. Maybe I should call it M. Let's call it X. So X is a four-dimensional spacetime manifold. But for the duration of today's lecture, unlike the conventional spacetime manifold, which has the Lorentzian signature pseudo-Riemannian metric, We will endow X with the Riemannian metric for the reasons which I will probably have little time to explain, but so let's just bear with me. So this is unlike the real spacetime. And so one way to understand gauge theory is that it's a truncated version of general relativity in higher dimensions, which works, which lives on special spaces.

是一个规范场，是某个主丛上的联络。那么 X 是我们的时空。也许我该称它为 M。就叫它 X 吧。X 是一个四维时空流形。但在今天整场讲座期间，与通常的时空流形不同——通常的时空流形带有洛伦兹号差的伪黎曼度量——我们要给 X 赋予黎曼度量，原因我大概没多少时间解释，所以请各位包涵。所以这与真实的时空不同。理解规范理论的一种方式是：它是更高维广义相对论的截断版本，这种版本成立，生活在特殊的空间上。

**[00:04:59–00:05:38]** §1 开场与回顾：扭转 N=2 超 Yang–Mills 的拓扑荷项 · 正文

> So the space is P, which are the, well, P is a manifold, which has an action of the group G. The action is supposed to be free, so no stabilizers. Every point moves freely under the action of the group. And so the space of orbits of this action is precisely our space-time manifold X. So we don't experience P directly. We only see X.

那么这个空间是 P，它们是……嗯，P 是一个流形，带有群 G 的作用。这个作用应该是自由的，所以没有稳定子。每个点在群作用下都会自由地移动。于是这个作用的轨道空间正好就是我们的时空流形 X。所以我们并不直接体验 P。我们只看到 X。

**[00:05:39–00:06:53]** §1 开场与回顾：扭转 N=2 超 Yang–Mills 的拓扑荷项 · 正文

> fields of quantum field theories which we explore on X typically are actually defined on P and enjoy some equivalence properties so in particular the connection A is not a field on X so A is a one form on P valued in the Lie algebra of the group so it's a So if you choose a basis in G, then you've got just a bunch of one forms on P. But of course, so if I gave you a generic one form on P, that would be a field with many, many degrees of freedom, many more degrees of freedom that we want.

我们在 X 上研究量子场论的场，通常其实是定义在 P 上的，并且具有某种等价性质。特别地，联络 A 不是 X 上的场，A 是 P 上的一个取值于群李代数的一形式，所以它是……所以如果你在 G 里选一组基，你就得到 P 上的一堆一形式。但当然，如果我给你 P 上的一个一般的一形式，那会是一个具有许多许多自由度的场，比我们想要的自由度多得多。

**[00:06:53–00:07:23]** §1 开场与回顾：扭转 N=2 超 Yang–Mills 的拓扑荷项 · 正文

> invariance and equivariance conditions on A. So that locally, the only degree of freedom you have is a choice of a Lie algebra variable function on X. But the trick is that it is so locally and there is some non-trivial gluing going on. And so that's the origin of the fact that certain expressions which we write, which seem to be exact, actually not exact. So let's continue with this.

对 A 的不变性和等变性条件。因此局部地，你唯一的自由度就是选择一个取值于李代数的 X 上的函数。但窍门在于，它只是局部的，而且存在某种非平凡的粘合。这正是某些我们写出来的、看起来是恰当的表达实际上并不恰当的原因所在。那我们继续。


## §2 群作用、超流形上的微分形式与 Lie 导数

**[00:07:23–00:08:37]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

> So what does it mean to have a G action? So G action, so this is something which we need to discuss anyway because we will be exploring various options, various versions of the story, so let me just tell you a few geometric facts about that. So general setup, manifold M and the Lie group, G which So in our case, in the present case, M is P, but imagine that M could be space of fields, and the Lie group, in this case, it's a finite-dimensional Lie group, but in general, it could be maybe an infinite-dimensional group of maps or something like that. So one thing which comes with the action, so what is action? Action is the smooth map, right? So to every element of the group and to every point.

那么有一个 G 作用是什么意思？G 作用，这是我们无论如何都要讨论的东西，因为我们会探讨这个故事的种种选项、种种版本，所以我就先告诉你们一些关于它的几何事实。一般设定：流形 M 和李群 G，其中……在我们的情形、当前的情形里，M 是 P，但设想 M 可以是场的空间，而李群，在这个情形下是有限维李群，但一般来说，它可能是无限维的映射群或类似的东西。那么作用带来的一件事，什么是作用？作用就是光滑映射，对吧？所以对群的每个元素和每个点……

**[00:08:37–00:09:51]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

> on your manifold, you associate a new point on the manifold G.M. And so this map should have some properties which are compatible with the fact that G is a group. So G itself has a map, multiplication, G1, G2 goes to G1.G2, and that map has many properties, which is what makes it a group, like associativity, The existence of a unit element and so on and so forth. And so then when you replace the second factor G by the manifold M, you also want some properties to hold. For example, that if you compose two elements of G and act on them, it's the same thing as you first act on them with G and then act a second time. So there are certain compositions you can do. And so you want this

在你流形上的每个点，你对应到流形上一个新的点 G.M。所以这个映射应该具有一些与 G 是群这一事实相容的性质。G 本身有映射，乘法，G1, G2 映到 G1.G2，而这个映射有很多性质，正是这些性质使它成为群，比如结合律、单位元的存在等等等等。那么当你把第二个因子 G 替换成流形 M 时，你也希望一些性质成立。例如，把 G 的两个元素复合起来再作用，和先用 G 作用一次再作用第二次，是同一回事。所以有一些复合可以做。于是你希望这个……

**[00:09:51–00:10:30]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

> various compositions to be compatible just to the side of course people try to generalize everything and so you can generalize the notion of the group where the associativity which is the fact that two ways of making these compositions agree is replaced by something more general and so this the group action can also be generalized to something more general like homotopy group action but let's let's not be more general let's just do

各种复合是相容的。当然人们总想把一切推广，所以你可以推广群的概念，把结合律——即两种做这些复合的方式一致——替换成更一般的东西，于是群作用也可以推广成更一般的东西，比如同伦群作用。但我们还是别往更一般的方向走了，我们就做……

**[00:10:30–00:11:23]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

> This standard case. And now having a Lie group means that you have some smoothness properties. So we want all these maps to be smooth. And it means that you can also go to the infinitesimal version. So the infinitesimal version means to have a map from the Lie algebra to the space of vector fields. I will denote this map by letter V. So this, the element of the Lie algebra.

这个标准情形。现在有了李群，意味着你有一些光滑性。所以我们希望所有这些映射都是光滑的。这也意味着你可以过渡到无穷小版本。无穷小版本就是有一个从李代数到向量场空间的映射。我用字母 V 记这个映射。所以这个，李代数的元素……

**[00:11:24–00:13:01]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

> is mapped to the vector field V sub xi, so xi goes to V sub xi, and the consequence of all these compatibility conditions is that if you take, so on the one hand I can expand this in some basis, and moreover I can write the vector field in some coordinates on M, so what we want, we want the commutator of these vector fields as vector fields on M, so which in coordinates, that means doing some computation involving derivatives, so we want that to be equal to the vector field which corresponds to the commutator in the Lie algebra. So this is V of psi 1, psi 2, and so if I use my generators of the Lie algebra,

被映到向量场 V sub xi，即 xi 映到 V sub xi，而这些相容性条件的后果是，如果你取……一方面我可以在某组基下展开它，而且我还可以把向量场写在 M 的某组坐标里，所以我们想要的，是这些向量场作为 M 上的向量场的对易子，用坐标来说，就是做一些涉及导数的计算，我们希望它等于李代数中对易子所对应的那个向量场。所以这是 V of psi 1, psi 2，那么如果我用李代数的生成元，

**[00:13:03–00:13:37]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

> So the generators have some... So to the choice of a basis on the algebra, you have the choice of the structure constants. And so this is going to be equal F ABC, Xi1A, Xi2B, VC, mu. So having the action of the group, it means to have a collection of vector fields such that they obey...

所以这些生成元有某些……所以对代数上基的选择，你有结构常数的选择。所以这会等于 F ABC, Xi1A, Xi2B, VC, mu。那么有了群的作用，就意味着有一族向量场，它们服从……

**[00:13:37–00:15:07]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

> algebraic differential relations. So these are derivatives on M, and these are the structure constants on the Lie algebra. So you have some non-trivial conditions on the vector fields, implying that they represent the action of the group, the infinitesimal action of the group on the manifold. So having that, we can construct certain operations on the space of differential forms on M. So this is space of forms. And so anticipating going back to gauge theory, I want to tell you that the space of differential forms, so this is something which you locally represent as a collection of functions, right? So the I form, it's an assignment of the

代数微分关系。这些是 M 上的导数，而这些是李代数上的结构常数。所以你对向量场有一些非平凡的条件，表明它们表示群的作用，即群在流形上的无穷小作用。有了这个，我们就可以在 M 的微分形式空间上构造某些运算。这就是形式空间。这么就先预告一下要回到规范理论，我想告诉你们，微分形式空间，这是你局部地把它表示成一族函数的东西，对吧？所以 I 形式，它是给每个……指定

**[00:15:07–00:15:49]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

> of a collection of functions labeled by an anti-symmetric choice of i-tuple of indices, compatible, of course, with the coordinate transformations. So you can also view this as a function on the supermanifold, which is the tangent bundle to your manifold M with reverse parity of fibers.

由反对称的 i 元指标组标记的一族函数，当然要与坐标变换相容。你也可以把它看成超流形上的函数，这个超流形就是你流形 M 的切丛，但纤维的宇称反转。

**[00:15:50–00:16:23]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

> So it's the same object, but I just want to interpret it differently. So dx, which are locally defined 1-forms, well, they carry the upper index, so under the coordinate transformations, they transform as the components of a tangent vector, but they anti-commute. And so you can kind of axiomatize that by calling them new type of coordinates. So the coordinates which...

所以这是同一个对象，我只是想换一种解释。那么 dx，它们是局部定义的 1-形式，它们带的是上指标，所以在坐标变换下，它们像切向量的分量那样变换，但它们反交换。所以你可以把它们称为一种新类型的坐标，从而把它们公理化。就是那种坐标……

**[00:16:26–00:17:33]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

> So this is the language which is convenient for generalizations to the infinite dimensional setting which we will be doing in field theory. So this is the space on which we want to play. So this is space of differential forms. And now having a collection of vector fields gives us a collection of operators so first of all we have always the de Rham differential which we can now write in this language so if I write it in this language what you see is actually a vector field it's because there is a different differentiation right so it's a vector field on M but its coefficients are the coordinates on the fibers of this super manifold

所以这种语言便于推广到无限维情形，也就是我们在场论里要做的事。这就是我们想玩的空间。这就是微分形式空间。而现在，有一族向量场就给了我们一族算子。首先我们总有 de Rham 微分，现在可以用这种语言写出来；如果我用这种语言写，你看到的其实是一个向量场，因为它是一种不同的微分，对吧？所以它是 M 上的向量场，但它的系数是这个超流形纤维上的坐标。

**[00:17:33–00:18:26]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

> So it's a vector field, but it has odd coefficients. So it's odd. And it has a property that its commutator with itself, which is also the same thing as a square, so it's a super commutator, is equal to 0, which in this language is a triviality because, so x does not differentiate psi because psi is a different coordinate, right? So you have a space with coordinates x and psi. And so my vector field differentiates x, but does not differentiate psi.

所以它是向量场，但它有奇系数。所以它是奇的。它有一个性质：它与自身的对易子，也就是平方，这是超对易子，等于 0，用这种语言这是平凡的，因为 x 不微分 psi，因为 psi 是另一个坐标，对吧？所以你有一个带坐标 x 和 psi 的空间。而我的向量场微分 x，但不微分 psi。

**[00:18:26–00:19:02]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

> So if I try to apply it twice, I will get the product of psi mu, psi nu, the second derivative with respect to X. But this expression is symmetric in mu nu, while this expression is antisymmetric because of the commutation. So this is 0. So let's try to find maybe other vector fields where we can make use, make...

所以如果我试着作用两次，我会得到 psi mu 与 psi nu 的乘积乘以对 X 的二阶导数。但这个表达式在 mu nu 上是对称的，而那个表达式由于反交换是反对称的。所以这就是 0。那我们试着找找也许别的向量场，我们可以利用，做……

**[00:19:03–00:20:25]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

> and so these vector fields, so let's try to construct an odd vector field which differentiates along Psi direction as opposed to D which differentiates along X direction and let me, but I want it to be odd just as this one so the coefficients would be even and so let me choose as coefficient functions the components of the vector fields which I got from the group action. So that way, I get an, well, it's a vector field, but I can also view it as an operator acting on differential forms, which I will denote as Iota V sub psi. Yes, it's the equality of spaces. This actually, in fact, it's the equality of algebras. So right now, you can multiply those guys.

那么这些向量场，我们试着构造一个奇向量场，它沿 Psi 方向微分，而 D 沿 X 方向微分，并且我想让它像这个一样是奇的，这样系数就会是偶的，那么我就选我从群作用得到的那些向量场的分量作为系数函数。这样我就得到一个……好吧，它是向量场，但我也可以把它看成作用在微分形式上的算子，我把它记作 Iota V sub psi。对，这是空间的相等。这实际上，其实是代数的相等。所以现在，你可以把这些东西乘起来。

**[00:20:25–00:21:18]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

> and so this multiplication of differential forms is equivalent to multiplication of functions so you see the space of functions is actually it's a ring the difference between the ordinary functions on ordinary spaces and functions on super spaces is that the ring of functions on ordinary space is a commutative ring you can multiply functions in any order. Well, multiplication of functions in the supermanifold is a supercommutative ring. So there is a Z2 grading. And so this grading is precisely the parity of the number of psi in this decomposition. This space is actually not just Z2 grade, it's actually Z graded. So it's a more, has an additional structure, which is the

这种微分形式的乘法等价于函数的乘法。所以你看，函数空间其实是一个环。普通空间上的普通函数与超空间上的函数之间的区别在于，普通空间上函数的环是交换环，你可以按任意次序乘函数。而超流形上函数的乘法是一个超交换环。所以有一个 Z2 分次。而这个分次正好是这个分解中 psi 数目的宇称。这个空间其实不只是 Z2 分次的，它其实是 Z 分次的。所以它有一个更多的、额外的结构，这就是……

**[00:21:19–00:22:19]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

> The counting of number of psi, but the word super only cares about the Z2 part. These are differential forms, it's not a function. Yes, yes, or maybe complex, yeah, I didn't specify the values. Yes, yes, okay, so this is an odd vector field of ΠTM, but also

对 psi 数目的计数，但“超”这个词只关心 Z2 部分。这些是微分形式，不是函数。对，对，或者也许是复值的，对，我没有指定取值。对，对，好，所以这是 ΠTM 上的奇向量场，但也是……

**[00:22:26–00:23:01]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

> So it's also an operator on differential forms, on de Rham complex of M, which sends an I form to I-1 form. So in this language, it's obvious because it differentiates with respect to psi, so it takes in a function with I psi's and produces a function with I-1 psi's, so it lowers the number of psi's. Whereas the D operator increases the number of psi's.

所以它也是 M 的 de Rham 复形上微分形式上的算子，把 I 形式映到 I-1 形式。用这种语言这是显然的，因为它对 psi 微分，所以它输入一个带 I 个 psi 的函数，产出一个带 I-1 个 psi 的函数，所以它降低 psi 的数目。而 D 算子增加 psi 的数目。

**[00:23:03–00:23:44]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

> It raises the degree of the form. So there is an interesting operation you can do by taking the commutator or super commutator of D and I and Iota, and that's the Lie derivative. So the Lie derivative is actually, I mean, it's an interesting operation. So it's an anti-commutator.

它提升形式的次数。那么有一个有趣的运算，你可以取 D 和 I 和 Iota 的对易子或超对易子，那就是 Lie 导数。所以 Lie 导数其实是，我是说，它是个有趣的运算。所以它是反对易子。

**[00:23:51–00:24:29]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

> So if we compute it using the formulas I gave you, now it's a purely bosonic operation, but it has two parts. So there is a part where it would differentiate the coefficient functions, and then there is a part where it would act on size. And so you can understand this operation as being the infinitesimal version of the action of diffeomorphisms on differential forms.

所以如果我们用我给你们的公式来计算它，现在它是一个纯玻色的运算，但它有两部分。一部分会微分系数函数，然后还有一部分会作用在〔?〕上。所以你把这个运算理解成微分同胚作用在微分形式上的无穷小版本。

**[00:24:29–00:25:33]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

> So if you go from X mu, so substitute into the expression of a differential form, so when you substitute, you substitute here and also substitute here, and then take the epsilon to the first power term in the expansion, so that will give you the action of the Lie derivative. So now we can explain what is the condition on the Lie algebra valid one form.

所以如果你从 X mu 出发，代入微分形式的表达式，你代入这里，也代入这里，然后取展开中 epsilon 的一次幂项，那就给出 Lie 导数的作用。现在我们可以解释对取值于李代数的一形式的条件是什么。


## §3 联络、曲率与基本形式：示性类如何落到 X 上

**[00:25:35–00:26:40]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

> for it to qualify as a connection. So it has to obey the following properties, that the contraction of the vector fields representing the G action on P with A is equal to the corresponding Lie algebra element, so two conditions. So that means that in some sense, along the orbits of the group action, This connection one form looks like the left invariant differential form on the group So the orbit is a copy of the group It's a copy of the group, but it is not exactly the group because there is no preferred point on this group So there's no obvious identification of where is the unit element is, where is the initial point And so the only condition you can impose

才能算作联络。它必须服从以下性质：表示 P 上 G 作用的向量场与 A 的缩并等于相应的李代数元素，所以是两个条件。这意味着在某种意义上，沿着群作用的轨道，这个联络一形式看起来像群上的左不变微分形式。所以轨道是群的一个副本。它是群的一个副本，但并不正好是群，因为这上面没有优先点。看不出单位元在哪里、初始点在哪里，没有明显的辨认方式。所以你唯一能加的条件

**[00:26:40–00:27:12]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

> may use the invariant forms. And so this is what this condition is, algebraically. And the second condition is that the Lie derivative, so the infinitesimal version of the transport of this one form along the orbit, so that up to a sign, it is just the commutator of xi with the value of this one form.

……就只能利用不变形式。所以从代数上说，这就是这个条件的内容。第二个条件是 Lie 导数，也就是这个一形式沿轨道移动的无穷小版本，差一个符号，正好是 xi 与这个一形式的值的对易子。

**[00:27:12–00:27:42]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

> So let's just check the degrees that this is meaningful. See, xi is the element of the Lie algebra. So it's just a constant parameter of this formulation. So to this xi, I have a vector field. Vector field is kind of a changing object. So I contract this vector field with the one form, and I get a scalar function. So the condition is that this function is a constant, and it's equal to xi itself.

那我们检查一下各量的次数，看看这有没有意义。你看，xi 是李代数的元素。所以它只是这个表述里的一个常参数。对这个 xi，我有一个向量场。向量场是某种变化的对象。我把这个向量场与一形式缩并，就得到一个标量函数。所以条件是，这个函数是常数，并且等于 xi 本身。

**[00:27:43–00:28:17]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

> So here I'm doing the Lie derivative. Lie derivative doesn't change the degree of the form, right, because it's an anti-commutator of the operation which raises the degree and lowers the degree. And so it maps one forms to one forms, and this is the condition I want it to obey. So I want it, so it is not invariant under the action of the group, but it transforms in adjoint representation. So as I carry it along the orbit,

所以这里我在做 Lie 导数。Lie 导数不改变形式的次数，对吧，因为它是提升次数和降低次数的运算的反对易子。于是它把一形式映到一形式，这就是我希望它服从的条件。所以我希望它……所以它在群作用下不是不变的，而是按伴随表示变换。所以当我把它沿轨道搬运时，

**[00:28:17–00:29:03]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

> I transform the values of this one form by the adjoint action, which is the commutator infinitesimally. And so these two conditions imply that locally you can always, so if you trivialize the bundle, so locally U alpha is kind of a small domain, then over this domain, so the restriction of the manifold P is just the product.

我通过伴随作用变换这个一形式的值，无穷小地就是取对易子。这两个条件意味着局部地你总能……所以如果你把丛平凡化，局部上 U alpha 算是小区域，那么在这个区域上，流形 P 的限制就是乘积。

**[00:29:03–00:29:49]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

> G cross this domain. So then on this restriction, the one form on this product is essentially the sum of something, so G is a coordinate, so G is now, it's a coordinate on the fiber, on G, and A alpha is the one form.

G 叉乘这个区域。那么在这个限制上，这个乘积上的一形式本质上是某几项之和，所以 G 是坐标，G 现在是纤维上的坐标，在 G 上，而 A alpha 是一形式。

**[00:30:06–00:30:47]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

> So A alpha is one form now on this small domain in the base valued in the Lie algebra. So what's hidden here is that I had this manifold P, which had some maybe complicated topology. So these were the orbits of my group. So this is the small domain in the base. And in order to identify the portion, so this is P.

所以 A alpha 现在是底空间这个小区域上的取值于李代数的一形式。这里隐藏的是，我有这个流形 P，它可能有某种复杂的拓扑。这些是我的群的轨道。所以这是底空间里的小区域。而为了辨认出这部分，这就是 P。

**[00:30:50–00:31:24]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

> And the general, the whole piece is complicated. So there is some section which I had to choose. That way, so I've embedded X alpha, which was the domain in the base. I've embedded it inside the total space. And so that, I use that to say that, okay, now the points of intersection of my section with the fiber would be the points one on the group. So everything else.

而一般的，整块东西很复杂。所以我必须选某个截面。这样，我把 X alpha——也就是底空间里的区域——嵌入到全空间里面。然后我用它来说，好，现在我的截面与纤维的交点就是群上的点 1。那么其它一切……

**[00:31:28–00:32:31]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

> can be parameterized by choice of the group element and the choice on the base. And so in this parameterization, that's the expression for a connection form. And so the arbitrariness is a choice of the one form on this section or on the base. But then these things have to be done carefully on different patches. And so then you have some business of relating This locally defined one-forms on different coordinate patches. You have transition functions, so on and so forth. I will not get there. So the bottom line is that intrinsically the one-form A is defined not on spacetime X, but on the covering space, on the total space P. And that means that not everything you write in terms of A actually makes sense as a function on spacetime.

……可以用群元素的选择和底空间上的选择来参数化。所以在这个参数化里，这就是联络形式的表达式。所以任意性就在于在这个截面或者底空间上选这个一形式。但随后这些事必须在不同的坐标片上仔细地做。于是你就有一些工作，要把这些局部定义的一形式在不同坐标片之间联系起来。你有转移函数，等等等等。我不打算讲到那里。要点是，本质上，一形式 A 不是定义在时空 X 上，而是定义在覆盖空间上，定义在全空间 P 上。这意味着你用 A 写出的东西并不都真的作为时空上的函数有意义。

**[00:32:31–00:33:06]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

> And so in particular, this object here, so the curvature, it is a two-form, again, it is defined on P, valued in the algebra, but this complicated expression, the reason why it is complicated, why it is not just the derivative of A, is that now, if you go through my conditions here, if I didn't make a mistake, you will see that it has now this remarkable property that the curvature

特别地，这里的这个对象，也就是曲率，它是一个二形式，同样定义在 P 上，取值于代数，但这个复杂的表达式，它之所以复杂、之所以不只是 A 的导数，原因在于现在，如果你检查我这里的这些条件——如果我没有弄错的话——你会看到它现在有这个值得注意的性质：曲率

**[00:33:08–00:33:42]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

> is actually a horizontal form. So even though it's a two-form on the covering space, but if you try to substitute into it vectors along the fiber, you get zero. So it only knows about the base directions, but it is not invariant. It is still not invariant under the action of the group. It transforms in the adjoint representation just like the connection had.

其实是水平形式。所以尽管它是覆盖空间上的二形式，但如果你把沿纤维方向的向量代进去，你会得到零。所以它只知道底空间方向，但它不是不变的。它在群作用下仍然不是不变的。它像联络那样按伴随表示变换。

**[00:33:43–00:34:22]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

> So it means that the curvature itself still does not live on X, but anything built out of the invariant polynomials on the Lie algebra, where you substitute F, lives on X. So this is a well-defined four-form on X. Because now, this object, if I define it on P, so there is one question you can ask, how to characterize the space of differential forms on X?

所以这意味着曲率本身仍然不生活在 X 上，但任何用李代数上的不变多项式构造出来、把 F 代进去的东西，都生活在 X 上。所以这是 X 上定义良好的四形式。因为现在，这个对象，如果我在 P 上定义它，那么有一个问题你可以问：如何刻画 X 上的微分形式空间？

**[00:34:25–00:35:47]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

> inside the space of differential forms on P. So there's a projection, the fiber, again, being a copy of the group. So this space is bigger, of course, because, well, there's a whole group over every point of X. So there are more differential forms on P than differential forms on X. But this projection allows you to take pullbacks, and so you can embed differential forms on the base into the differential forms on the total space. So inside this space, there are differential forms on X. And so what are they? So they are identified as basic differential forms. So they actually solve, so these are differential forms which obey the following condition, that the vector fields representing the group action contract with them to zero, and the Lie derivative

在 P 上的微分形式空间里面。存在一个投影，纤维又是群的一个副本。所以这个空间当然更大，因为每个 X 上的点上方都有一整个群。所以 P 上的微分形式比 X 上的微分形式多。但这个投影允许你取拉回，于是你可以把底空间上的微分形式嵌入到全空间上的微分形式里。所以在这个空间里，有 X 上的微分形式。那它们是什么？它们被认定为基本微分形式。它们实际上满足……这些就是服从以下条件的微分形式：表示群作用的向量场与它们缩并为零，并且 Lie 导数

**[00:35:49–00:37:05]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

> also acts on them by zero so these are invariant so this this condition is called invariance and this condition is called horizontality I mean in one direction it is easy to check that if the form alpha is a pullback of something from X then it doesn't have legs to contract with vector fields which are acting along which are along the fiber and the same goes for the invariance. But there is a reverse statement as well. So if you have something which is basic, then it comes from differential form of X. So it means that this object here O_4(P) is a basic differential form on P. Therefore, it's a form on X.

也以零作用在它们上，所以它们是不变的。这个条件叫作不变性，这个条件叫作水平性。我是说，一个方向很容易检查：如果形式 alpha 是从 X 上某个东西的拉回，那它就没有腿去和沿纤维作用的向量场缩并，不变性也一样。但反过来也有一个陈述：如果你有一个基本的东西，那它就来自 X 的微分形式。所以这意味着这里的这个对象 O_4(P) 是 P 上的基本微分形式。因此，它是 X 上的形式。

**[00:37:06–00:37:36]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

> And it is closed. So why is it closed? Well, that's because the curvature, well, curvature here is built out of two things, the commutator and the differential. If I compute the differential of the curvature, the first term will be killed because d squared is zero, as we check here. But there is something non-trivial coming from the commutator.

而且它是闭的。为什么是闭的？嗯，这是因为曲率……这里的曲率由两样东西构成，对易子和微分。如果我计算曲率的微分，第一项会被消掉，因为 d 的平方是零，正如我们这里检查的。但从对易子那里会冒出一些非平凡的东西。

**[00:37:42–00:38:31]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

> But now you can replace dA by the curvature itself because the last term to some coefficient is equal to zero and that's the Jacobi identity. So there is a mental thing here that the Jacobi identity on the Lie algebra, which is a remnant of the associativity on the group, which is the remnant of a commutativity of a certain diagram, remember the two types of multiplications, and so that

但现在你可以把 dA 替换成曲率本身，因为最后一项乘以某个系数等于零，而那就是 Jacobi 恒等式。所以这里有一个心智层面的东西：李代数上的 Jacobi 恒等式是群上结合律的残留，而结合律又是某个图交换性的残留，记得那两种乘法吧，所以那……

**[00:38:31–00:39:09]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

> that is part of the fact that the certain differential squares to zero which is actually also hidden commutativity of a diagram also boundary of boundaries equal to zero so all this conspires together and it leads to the so-called Bianchi identity which is that D_A F equals to zero and that you use to show that this this form is closed okay yes

那是某个微分的平方为零这一事实的一部分，这其实也隐藏着一个图的交换性，还有边界的边界等于零。所以这一切凑在一起，就导致所谓的 Bianchi 恒等式，即 D_A F 等于零，你用它来证明这个形式是闭的。好，对。

**[00:39:15–00:39:56]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

> Sorry. I mentioned pullback in one place and sections in a different place. Yes. Right. Thank you. So, sorry. So, this differential is differential on P. Yes. But then, I mean, when you put it down to... So, maybe the question was about this object A alpha? Yeah. So, A alpha was the pullback of A with respect to the section. Yes.

抱歉。我在一个地方提到拉回，在另一个地方提到截面。对。没错。谢谢。那么，抱歉。这个微分是 P 上的微分。对。但然后，我是说，当你把它落到……那么，问题也许是关于这个对象 A alpha？对。所以 A alpha 是 A 关于截面的拉回。对。

**[00:39:58–00:40:31]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

> Right. And if you want the curvature on X, you can take the exterior derivative of that A alpha, right? Yeah, so you can take the pullback of the curvature. Yeah. Get this. Okay. And so you can, so because the pullbacks, so right, so maybe one thing to mention is that pullbacks commute with the exterior derivatives. So the similar formula for the curvature you can write locally.

对。如果你想要 X 上的曲率，你可以取那个 A alpha 的外微分，对吧？对，所以你可以取曲率的拉回。对。得到这个。好。所以你可以，因为拉回，对，也许要提一点：拉回与外微分交换。所以你可以局部地写出类似的曲率公式。

**[00:40:37–00:41:07]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

> Is that what you're asking? No. Yeah, that's fine. But what I'm getting at is I don't understand why you have a four-form on X because I thought in order to get that, you need to pull back the F from a global section. And I don't understand why we're allowed to do that. I can understand why you have it. So this guy, as it stands, it was defined on P. Yes.

你问的是这个吗？不是。对，没关系。但我想说的是，我不明白为什么你有一个 X 上的四形式，因为我以为要得到它，你需要从某个整体截面拉回 F。我不明白为什么我们可以这样做。我能理解你为什么有它。所以这个东西，按它本来的样子，是定义在 P 上的。对。

**[00:41:07–00:41:37]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

> Sorry, this P is a different P. It's called P_2. So this is a differential four-form on P as it's defined. So F is a two-form on P, valued on the algebra. I multiply two copies of that and then use the invariant polynomial on the algebra to make this into a scalar. And so this becomes a four-form valued, just the number-valued four-form.

抱歉，这个 P 是另一个 P。它叫 P_2。所以按定义，这是 P 上的微分四形式。F 是 P 上的二形式，取值于代数。我把它的两个副本乘起来，然后用代数上的不变多项式把它变成标量。于是这变成一个取值的四形式，就是数值的四形式。

**[00:41:37–00:42:15]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

> But then I said that it's not an arbitrary form, it's a basic form. So you check two things, so using the horizontality of the curvature, it's easy to verify the horizontality, but there's also a second condition that the fact that the curvature is not invariant but transforms on the adjoint action, and this polynomial which I used is invariant on the adjoint action, implies that the Lie derivative is equal to zero.

但然后我说它不是任意的形式，它是基本形式。所以你要检查两件事：利用曲率的水平性，很容易验证水平性；但还有第二个条件，即曲率不是不变的、而是在伴随作用下变换，而我用的这个多项式在伴随作用下不变，这就意味着 Lie 导数等于零。

**[00:42:17–00:42:50]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

> So that makes this object a basic differential form, and then I quoted the theorem saying that the basic forms are the forms on the base. Oh, okay, thank you. So F is globally defined on X, but the connection might not be globally defined on X. So F is defined on P, but trace of F squared is defined on X. Okay, yeah, that's great, thank you. And this is called the characteristic class, second Chern class, so the first Pontryagin class. And so it represents, well, okay, so the fact that it's a class means that

这样就使这个对象成为基本微分形式，然后我引用了定理，说基本形式就是底空间上的形式。哦，好，谢谢。所以 F 是整体定义在 X 上的，但联络可能不是整体定义在 X 上的。所以 F 定义在 P 上，但 F 平方的迹定义在 X 上。好，对，太好了，谢谢。这叫作示性类，第二陈类，还有第一 Pontryagin 类。所以它表示……好吧，对，它是类这件事意味着……


## §4 示性类的拓扑不变性、规范群与商空间路径积分

**[00:42:50–00:43:28]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

> It is actually something which is associated to the bundle itself, not necessarily to the choice of the curvature, connection. So this is the beginning of the story of topological invariance, which is quite important on its own. So I defined O_4 of P_2 by using connection on the bundle.

它其实是与丛本身相联系的东西，不一定与曲率、联络的选择有关。所以这就是拓扑不变性这个故事的开端，它本身就相当重要。我通过使用丛上的联络定义了 O_4 of P_2。

**[00:43:29–00:45:25]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

> but you can ask what happens if I change the connection so if I go from one connection to another so both connections on P well the claim is that the difference it is actually a d of some of some three form which depends on all three ingredients but it's a wealth so this is well-defined on X so so the interesting fact is that the differential form O_4 depends on A, period. But its cohomology class depends only on the bundle. And this is what is usually called c_2. So the 2 here is the 2 here. So if you have a polynomial of higher degree, you can try to construct a high-dimensional characteristic class. They will be relevant for the high-dimensional base X. Okay.

但你可以问，如果我换联络会发生什么，所以如果我从一个联络变到另一个联络，两个都是 P 上的联络。嗯，断言是，它们的差其实是某个三形式的 d，这个三形式依赖于全部三个要素，但它是一个〔?〕，所以这在 X 上是定义良好的。所以有趣的事实是，微分形式 O_4 依赖于 A，句号。但它的上同调类只依赖于丛。这就是通常所谓的 c_2。所以这里的 2 就是这里的 2。所以如果你有一个更高次的多项式，你可以试着构造一个高维示性类。它们会对高维底空间 X 有用。好。

**[00:45:25–00:46:05]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

> So let me leave this as an exercise. Let's continue with this. So there was the most important term, kind of the, not important, but the non-trivial term was the term which was Q-exact. You see, the thing is that this guy, it measures, it's the integral of O_4 over X. If X has no boundary, it's just a number.

那我把这个留作习题。我们继续。那么曾经有一个最重要的项，算是……不是重要，而是非平凡的那个项，是 Q-正合的项。你看，事情是，这个东西，它度量的是，它是 O_4 在 X 上的积分。如果 X 没有边界，它就只是一个数。

**[00:46:05–00:47:05]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

> So it's just a number which depends on P. So in quantum gauge theory, sum over P's and then integrate over A's on a given P. So the space of A's, the space of connections on a given bundle, I will call, denote by A sub P. This space, A sub P itself, is actually also acted on by a group.

所以它只是一个依赖于 P 的数。所以在量子规范理论里，对 P 求和，然后在给定的 P 上对 A 积分。A 的空间，给定丛上的联络空间，我把它记作 A sub P。这个空间 A sub P 本身，其实也被一个群作用。

**[00:47:06–00:47:55]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

> So there is actually a group. And so we actually want to integrate over the quotient space where the group G_P is a tricky bastard to define. It's called the group of gauge transformations. It's a subgroup of the group of diffeomorphisms of P. But of course, the general diffeomorphisms will completely break the structure of the symmetry G.

所以其实有一个群。而我们其实想要在商空间上积分，其中群 G_P 是个很难定义的东西。它叫作规范变换群。它是 P 的微分同胚群的一个子群。但当然，一般的微分同胚会彻底破坏对称性 G 的结构。

**[00:47:55–00:49:39]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

> commutes with the G action but in addition they have to preserve the fibration structure so what they do so G_P is a group of maps of P to itself such that G commutes with G action and covers the identity map of the base so so in other words Let me actually call this F. So for any element of my group, so F of G dot P and any point P. So this property has to be satisfied. But that itself is not enough because that would still allow you to have some transformations which will map a fiber over one point on spacetime to another point on spacetime.

与 G 作用对易，但此外它们还得保持纤维化结构，所以它们做的事……G_P 是一族从 P 到自身的映射组成的群，使得 G 与 G 作用对易，并且覆盖底空间的恒等映射，所以换句话说，我还是把这个叫作 F 吧。那么对于我群里的任意元素，F of G dot P，以及任意点 P。这个性质必须满足。但仅仅这样还不够，因为那仍然会允许你有某些变换，把一个时空点上的纤维映到另一个时空点上。

**[00:49:39–00:51:07]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

> and so we don't want that we also we only want the um so it means that the projection so this is the second condition this is what it means to cover the identity map so in other words my diffeomorphism can only act along the fibers so for so it preserves the fibers so f so it's a tricky group uh in textbooks we I don't spend much time discussing it actually. It can be described as a group of sections of the bundle associated with the bundle P using the adjoint action. So it's a bundle whose fiber is a group, but the transition functions, which I start talking about, involve the adjoint versions of transition functions of the original bundle P.

而我们不想要那个，我们也只想要……嗯，所以它意味着投影……这是第二个条件，这就是覆盖恒等映射的意思，换句话说，我的微分同胚只能沿着纤维作用，所以它保持纤维，所以 f……这是个棘手的群，呃，教科书里我……其实我们并不花很多时间讨论它。它可以描述为与丛 P 相伴的丛（用伴随作用）的截面所构成的群。所以它是一个纤维为群的丛，但转移函数，就是我一开始谈到的那些，涉及原丛 P 的转移函数的伴随版本。

**[00:51:07–00:51:41]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

> If you sit on the chart, so on X alpha, F looks like a map, X alpha to the group. So locally, of course, the gauge transformations are just functions on the base valued in the group, and so that's what you usually see as a description of how the gauge transformations act. So usually...

如果你坐在坐标卡上，也就是在 X alpha 上，F 看起来是一个映射，从 X alpha 到群。所以局部地，规范变换当然就是底空间上取值于群的函数，这就是你通常看到的对规范变换如何作用的描述。所以通常……

**[00:51:48–00:52:40]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

> So in other words, an element of the gauge group, I can represent it as a collection of the group valued locally defined maps with some conditions on overlaps. And so the pullback of a connection, it is also a connection. So if A is a connection, then this is also a connection. And its local representation,

换句话说，规范群的一个元素，我可以把它表示成一族局部定义的取值于群的映射，并在重叠处带有一些条件。那么联络的拉回也是一个联络。所以如果 A 是联络，那么这个也是联络。而它的局部表示……

**[00:52:57–00:53:39]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

> differs from the local presentation of the original connection by the familiar formulas. Except that maybe I can't use left and right action. So in quantum gauge theory, we want to integrate over the space of gauge equivalence classes of connections on the given bundle, and we also want to sum over the bundles themselves, all topological types of the bundles.

与原来联络的局部表述相差一些熟悉的公式。只不过也许我不能用左作用和右作用。所以在量子规范理论中，我们要在给定丛上联络的规范等价类空间上积分，而且我们还要对丛本身求和，对所有拓扑类型的丛求和。

**[00:53:40–00:54:47]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

> So maybe there is a better language, which I haven't yet found, where we have a unified object, a connection on the bundle as a single object, and then we just divide by the group of symmetries of those pairs. My suspicion is that this is not going to be defined in the language of usual spaces with group actions, So there is a branch of mathematics which is being developed, which involves category theory, where these things are probably better placed. And so that uses the language of groupoids and algebroids, things like that. But let's not get too depressed too early. The point is that this leading term in the action which I wrote

所以也许有一种更好的语言，我还没找到，在那里我们有一个统一的对象，把丛上的联络当作单个对象，然后我们就除以这些对的对称群。我的直觉是，这不会用通常的带群作用的空间的语言来定义。所以有一个正在发展中的数学分支，涉及范畴论，这些东西大概更适合放在那里。它用的是群胚和代数胚（algebroid）之类的语言。但我们还是别太早沮丧。要点是，我写的作用量里的这个领头项

**[00:54:47–00:55:33]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

> only knows about this guy. So this is what this leading term is measured. And the second term, this Q-exact term, is what's needed to integrate over the space of connections. Now, the finite dimensional story, which I started to develop, might be a little bit misleading in the sense that in finite dimensions, you can sometimes develop the theory of integrations over P, and then

它只知道这个东西。所以这就是这个领头项所度量的。而第二项，这个 Q-正合的项，是对联络空间积分所需要的东西。现在，我开始展开的有限维故事可能有点误导，因为意义在于，在有限维里，你有时可以先发展在 P 上积分的理论，然后……

**[00:55:33–00:56:03]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

> The integration over X, like a quotient space, would be just a subfield. In the infinite dimensional setting, at least the way we know how to define things now, it looks like it doesn't make sense to integrate over A sub P, but it probably makes sense to integrate over the quotient space. So this has to do with the property of quantum field theory called renormalizability, which I will not be able to...

在 X 上积分，就像在商空间上积分，就只是在子域上……在无限维情形下，至少以我们目前知道如何定义事情的方式，直接在 A sub P 上积分看起来没有意义，但在商空间上积分大概是有意义的。所以这与量子场论中称为可重整性的性质有关，我没法……

**[00:56:04–00:57:30]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

> So the slogan is that this is well-defined by QFT standards. I mean, integration over that is well-defined by QFT standards. But in order to kind of motivate my construction, I need to tell you something about the old-fashioned approach, something which works in finite dimensions, where we develop some theory of integrations over quotients by first working on the covering space. And so the finite dimensional model of path integral over this quotient space, so this is the so-called paradigm of cohomological field theory in the old-fashioned way. So this is Witten of late 80s, I would say.

所以口号是：按 QFT 的标准，这是定义良好的。我是说，在它上面积分按 QFT 的标准是定义良好的。但为了给我的构造一些动机，我需要告诉你们一些关于老派做法的东西，某种在有限维里有效的东西，在那里我们发展关于商空间上积分的理论，办法是先在覆盖空间上做。所以这个商空间上路径积分的有限维模型，这就是所谓的老派方式的上同调场论范式。这大概要说是 80 年代末的 Witten。


## §5 一般范式：场、方程、对称性与反对称瞬子模空间

**[00:57:30–00:58:51]** §5 一般范式：场、方程、对称性与反对称瞬子模空间 · 定义

> paradigm of fields, equations, symmetries. So in our case, the fields are basically the connections. The symmetry is the group of gauge transformations. There is a third ingredient, which I call equations, which is hidden inside psi. Psi is this Q exact term there. And so in our case, the pure N=2 super Yang-Mills theory in twisted formulation is this story of integration over the space of fields solving the equations, the equations being the anti-self-duality equation. But in general, so this is an instance, but the general story is the following. And I need to tell you about the general story because I will practically use various versions of this general story. So in general,

场、方程、对称性的范式。所以在我们的情形里，场基本上就是联络。对称性是规范变换群。还有第三个要素，我称为方程，它藏在 psi 里面。Psi 就是那里的那个 Q-正合项。所以在我们的情形里，扭曲表述下的纯 N=2 超对称 Yang–Mills 理论就是这个故事：在解方程的场空间上积分，方程是反自对偶方程。但一般地，这只是一个实例，一般的故事如下。我需要告诉你们一般的故事，因为我实际会用到这个一般故事的各种版本。所以一般地，

**[00:58:51–00:59:37]** §5 一般范式：场、方程、对称性与反对称瞬子模空间 · 定义

> I assume I have some space, which I will call manifold F, F for fields. There is a group action. It doesn't have to be free. So in the case of principal bundles is where the G action is free, but not all actions are free. And the action of the gauge group, for example, is not free. And I will assume there is a vector bundle over my space of fields.

我假设我有某个空间，我称它为流形 F，F 代表场。有一个群作用。它不一定是自由的。在主丛的情形里，G 作用是自由的，但并非所有作用都自由。比如规范群的作用就不是自由的。我还要假设我的场空间上有一个向量丛。

**[00:59:38–00:59:58]** §5 一般范式：场、方程、对称性与反对称瞬子模空间 · 定义

> bundle of equations, hence it's called E. And so I assume that the group acts both on the base and on the bundle.

方程丛，所以它叫作 E。我假设群同时作用在底空间和丛上。

**[01:00:05–01:00:52]** §5 一般范式：场、方程、对称性与反对称瞬子模空间 · 定义

> Both have G actions and they're compatible. So again, there is a commutative diagram. Okay, so now suppose there is a section. So solving the equations means looking for the zeros of that section. So what I want to learn how to do is to be able to integrate over the zero locus of this section divided by the action of the group.

两者都有 G 作用，并且它们是相容的。所以又有一个交换图。好，那么现在假设存在一个截面。解方程意味着寻找那个截面的零点。所以我想学会做的是能够在把这个截面的零点集除以群作用之后，在它上面积分。

**[01:00:53–01:01:22]** §5 一般范式：场、方程、对称性与反对称瞬子模空间 · 定义

> So I should have added that, of course, so E is a vector bundle. It means that the fibers have a structure of vector spaces, and the group action has to preserve this vector space structure. Therefore, zero, so zero is a distinguished point in the vector space, is preserved by the group action. So this is, that's why it's a meaningful definition. So this set of zeros of the

所以我当然应该补充这一点：E 是一个向量丛。这意味着纤维具有向量空间的结构，而群作用必须保持这个向量空间结构。因此，零，也就是向量空间中的那个特殊点，被群作用保持。所以这就是，这就是为什么这个定义是有意义的。所以这个零点集合……

**[01:01:22–01:02:05]** §5 一般范式：场、方程、对称性与反对称瞬子模空间 · 定义

> In other words, it's a G-equivariant section. G acting on S of F is equal to S on G of F. This is what it means to be a G-equivariant, where this G action is on the total space and this G action is on the base. So this is, we call this the moduli space, the moduli space of solutions of S. And what we want to do, we want to have an integral representation for

换句话说，它是一个 G-等变截面。G 作用在 S(F) 上等于 S 作用在 G(F) 上。这就是 G-等变的意思，其中这个 G 作用是在全空间上，而那个 G 作用是在底空间上。所以这个，我们称之为模空间，S 的解的模空间。而我们要做的，我们想要一个积分表示，用于……

**[01:02:06–01:03:25]** §5 一般范式：场、方程、对称性与反对称瞬子模空间 · 定义

> for integrals over M. I want to learn how to integrate over M some differential forms. I want to do this in terms of the integrals over F, maybe something else. So in the present context, saying that I want to integrate something over the moduli space of solutions of self-duality or anti-self-duality equations, so it means that for every choice of P, I'm looking for a space of connections whose curvature is anti-self-dual, so remember F+, so here star depends on the choice of the metric on X, so remember X had the metric, and so two forms are mapped to two forms by the Hodge star in four dimensions.

……M 上的积分。我想学会如何对 M 上的某些微分形式做积分。我想用 F 上的积分，也许还有别的什么，来做到这一点。所以在当前的语境中，说我想对自对偶或反自对偶方程的解的模空间上的某个东西积分，这就是说，对于每一个 P 的选取，我寻找的是一个联络空间，其曲率是反自对偶的，记得 F+，这里 star 依赖于 X 上度量的选取，记得 X 带有度量，而在四维中 Hodge star 把 2-形式映到 2-形式。

**[01:03:25–01:04:09]** §5 一般范式：场、方程、对称性与反对称瞬子模空间 · 定义

> And this is where the signature of the metric is important for the Riemannian metric, star squares to 1. And so you can decompose the space of two forms into self-dual and anti-self-dual forms. This is what we used yesterday at the level of vector spaces. So remember there were the space of two forms on R4 or two vectors splits as the sum of three-dimensional

而这正是度量的符号差重要的地方：对于黎曼度量，star 的平方等于 1。于是你可以把 2-形式的空间分解为自对偶形式与反自对偶形式。这就是我们昨天在向量空间层面上用过的东西。所以记得有 R4 上的 2-形式空间，或者说 2-向量，它分裂为三维的……

**[01:04:09–01:05:21]** §5 一般范式：场、方程、对称性与反对称瞬子模空间 · 定义

> self-dual and anti-self-dual forms. So I want to impose the restriction now on my gauge field, saying that this curvature is anti-self-dual, and I will identify the gauge fields related by gauge transformations. So why is this a reasonable problem to begin with? Mathematically, at least in terms of the number of equations and symmetries, so the gauge field A, remember it's a one form, locally it's a one form on X, so it has locally four, four Lie algebra valued components, this equation takes values here, which is a three-dimensional space, so that's a three, so this is three equations, and we identify, we divide by the action of the group, which is generated by functions, so this is

自对偶与反自对偶形式之和。所以我现在要对我的规范场施加限制，说这个曲率是反自对偶的，而我会把由规范变换联系起来的规范场等同起来。那么为什么这从一开始就是一个合理的问题？在数学上，至少从方程和对称性的数目来看，规范场 A，记得它是一个 1-形式，局部地它是 X 上的一个 1-形式，所以局部它有四个、四个取李代数值的分量，这个方程取值在这里，这是一个三维空间，所以那是三个，所以这是三个方程，然后我们等同，我们除以群的作用，这个群由函数生成，所以这是……

**[01:05:22–01:05:55]** §5 一般范式：场、方程、对称性与反对称瞬子模空间 · 定义

> one extra degree of freedom going away so this is at least looks like a balanced problem mathematically the real check is whether the linearization of the equation is the elliptic operator and physically this will translate to the condition that the kinetic term which we will define from the action which we are going to write again gives a well-defined propagator to

多出来的一个自由度被去掉了，所以这至少在数学上看起来像是一个平衡的问题；真正的检验是方程的线性化是否是一个椭圆算子，而在物理上，这将转化为这样一个条件：我们将从作用量（我们会再次写下它）中定义的那个动能项，会给出一个定义良好的传播子，作用于……


## §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化

**[01:05:56–01:07:19]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

> to our fields. So now let me recall the expression which I had yesterday, and then we'll try to interpret it in this paradigm. So the expression I had yesterday had four terms, or three terms, depending on how you count. So one was linear in the field chi. So chi, remember, was a self-dual two-form valued in the Lie algebra, and I will, today we'll write pi for fermions, so it's a fermionic form, plus, so psi is one form valued in the Lie algebra. Actually, when I write Lie algebra, what I really mean is the bundle associated with the principal bundle whose fiber is the Lie algebra. And this is actually sections of those bundles twisted by one form or two forms, so sigma bar

我们的场。现在让我回忆一下我昨天的那个表达式，然后我们试着在这个范式中解释它。我昨天的表达式有四项，或三项，取决于你怎么数。其中一项关于场 chi 是线性的。chi，记得，是一个取李代数值的自对偶 2-形式，而今天我们将用 pi 来记费米子，所以它是一个费米形式，加上，psi 是一个取李代数值的 1-形式。其实，当我说李代数时，我真正指的是与那个主丛相伴的丛，其纤维是李代数。而这里其实是那些被 1-形式或 2-形式扭曲的丛的截面，所以 sigma bar……

**[01:07:20–01:09:27]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

> is just the algebra valued scalar so this is a Hodge star sending one forms to three forms this is one form so all this is a four-form and then the last term involves scalars only times the volume form so I want to explain the meaning of these two terms maybe okay first let me compute the action of the Q operator and then we'll so that we'll see that it can be mapped to a conventional quantum field theory so let's compute HOMFLY so that will give me if I'm not mistaken H was the auxiliary field and I don't have to write plus plus trace d A sigma so this is the bosonic part and then there is a fermionic part which is equally important so there is minus so I will organize things

只是取代数值的标量，所以这是一个把 1-形式映到 3-形式的 Hodge star，这是 1-形式，所以整个这是一个 4-形式，然后最后一项只涉及标量乘以体积形式。所以我想解释这两项的含义，也许——好，首先让我计算 Q 算符的作用，然后我们就会，这样我们就会看到它可以被映射到一个通常的量子场论。那么让我们计算〔?〕，这样会给我，如果我没记错的话，H 是辅助场，而我不需要写加上加上 trace d A sigma，所以这是玻色部分，然后还有一个费米部分，它同样重要，所以有负号，所以我要把东西整理成……

**[01:09:28–01:10:16]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

> in degree of the nonlinear out here, so minus, sorry, psi, I will write it like that, so I will change, integrate by parts, plus higher-order terms. So the higher-order terms involve Yukawa couplings, meaning two fermions and one boson, and what else? So let me first, they're actually important, but let me not talk about them right now.

按这里的非线性项的阶数，所以负号，抱歉，psi，我会这样写，所以我要改，分部积分，加上高阶项。所以高阶项涉及汤川耦合，意思是两个费米子和一个玻色子，还有什么呢？所以先让我，它们其实很重要，但让我现在先不谈它们。

**[01:10:16–01:10:51]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

> So let's just focus on this part. So this part is the kinetic term for fermions. And so what it looks like, it looks like a pairing of a two-component, sorry, of a four-component object built out of a scalar and a self-dual two-form with a Dirac-like operator acting on another four-component object built out of psi. So this Dirac operator

所以我们只关注这一部分。这一部分是费米子的动能项。它看起来像是一个配对，两分量的，抱歉，四分量对象的配对，这个对象由标量和一个自对偶 2-形式构成，与一个类 Dirac 算符配对，该算符作用在由 psi 构成的另一个四分量对象上。所以这个 Dirac 算符……

**[01:10:57–01:12:29]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

> This Dirac-like operator, I mean, it is a twisted version of Dirac operator, but it's the nice one because it's defined in terms of the differential forms. So it acts from the space of one forms to the space of zero forms plus two forms, all twisted by the algebra. And this is a collapsed form of the, so there's an associated Atiyah-Hitchin Singer complex, which is obtained by moving certain things around. So what you can do, you can act on the Lie algebra valued functions with the operation of covariant derivative, so dA is d plus, and then you can again act with the operation of covariant derivative from one forms to two forms, but we'll

这个类 Dirac 算符，我的意思是，它是 Dirac 算符的一个扭曲版本，但它是个好的版本，因为它用微分形式来定义。所以它从 1-形式的空间作用到 0-形式加 2-形式的空间，全部被代数扭曲。而这是……的一个塌缩形式，所以有一个相伴的 Atiyah–Hitchin–Singer 复形，它通过把某些东西挪动位置而得到。所以你能做的是，你可以用协变导数的运算作用在取李代数值的函数上，所以 dA 是 d 加上，然后你可以再次用协变导数的运算从 1-形式作用到 2-形式，但我们将……

**[01:12:29–01:12:59]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

> Compose it with a projection from two forms to self-dual two forms. And so what this operator d slash is, it's the sum of the second operator plus the conjugate of the first one. It's a standard kind of operation you can do with a complex. So a complex of vector spaces is a Z-graded space, and you can collapse it into a Z2-graded space by taking the sum of all odd components and all even components.

再把它与从 2-形式到自对偶 2-形式的投影复合。那么这个算符 d slash 是什么呢，它是第二个算符加上第一个算符的共轭。这是你对一个复形可以做的标准操作。向量空间的复形是一个 Z-分次空间，而你可以通过取所有奇数分量之和与所有偶数分量之和，把它塌缩成一个 Z2-分次空间。

**[01:12:59–01:13:29]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

> And then by dualizing the differential, so you map this to a Dirac-like operator. And so this is the operator which defines the kinetic term for the fermions. And so your theory, our theory would be nice, would be well-behaved if this operator paired most of the fermionic modes. And so in particular, if it had at most a finite number of zero modes.

然后通过对微分对偶化，你把它映到一个类 Dirac 算符。所以这就是定义费米子动能项的算符。所以你的理论，我们的理论如果这个算符把大多数费米子模式配对起来，就会很好、性态良好。特别地，如果它至多有有限个零模。

**[01:13:29–01:14:20]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

> And that's what it means to be elliptic. Elliptic means that this operator and its conjugate have finite dimensional kernels. So nice problem. Actually not elliptic, but Fredholm, but also elliptic kernel. So it means that from the point of view of path integral, so the zero modes of this operator are the modes of the fields which you need to supply.

这就是椭圆的意思。椭圆意味着这个算符和它的共轭有有限维的核。所以是个好问题。其实不是椭圆，而是 Fredholm，但也有椭圆核。所以这意味着从路径积分的观点看，这个算符的零模是那些你需要提供……

**[01:14:20–01:14:56]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

> or you need to extract from the higher order terms in order for the integral to be non-zero. Because one thing I should remind you about the supermanifolds is how we integrate over them. So there is this canonical measure of ΠTM such that the integral of a function of this canonical measure is just the integral over M of the top degree form.

……或者说你需要从高阶项中提取出来的场的模式，才能让积分非零。因为关于超流形我应该提醒你的一件事，是我们如何对它们积分。所以有 ΠTM 的这个标准测度，使得一个函数关于这个标准测度的积分，就是 M 上最高次形式的积分。

**[01:15:09–01:15:36]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

> So by this rule, any component of alpha which has less psi than the maximal number will give zero, drops out of this integral. So in other words, for every d psi you have in the measure, you have to have psi from the integrand to be non-zero. So here, if you imagine that you have an infinite dimensional integral.

所以按照这个规则，alpha 的任何 psi 数目少于最大数目的分量都会给出零，从这个积分中掉出去。换句话说，测度中每一个 d psi，你都必须从被积函数中有一个 psi，积分才非零。所以这里，如果你设想你有一个无穷维积分……

**[01:15:36–01:16:37]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

> over the space of all Psi's, all Eta's, and all Chi's, then the part of the kinetic term for the fermions where this operator acts non-trivially on Psi and Chi Eta, so it will give you something quadratic in the exponent, which you can formally speaking expand and produce the top degree form, but if Some modes of psi are annihilated by this slash, so they are not present in the action, or at least not in the quadratic part of the action, and so without additional work, the integral will be simply zero. So that's one thing to keep in mind. Now, let's go, let's look at the first term. So what does the first term tell us about the dynamics of the gauge sector of the theory?

……在所有 Psi、所有 Eta 和所有 Chi 的空间上，那么费米子动能项中这个算符在 Psi 和 Chi、Eta 上非平凡作用的那部分，它会在指数中给你一个二次的东西，形式上你可以把它展开并产生最高次形式，但如果 psi 的某些模式被这个 slash 湮灭，它们就不出现在作用量中，或者至少不出现在作用量的二次部分中，那么没有额外的工作，积分就简单地等于零。这是要记住的一点。现在，让我们走，让我们看第一项。第一项告诉了我们理论的规范部分的动力学什么？

**[01:16:37–01:17:18]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

> Well, as promised, this field H is the auxiliary field. It enters the Lagrangian without derivatives. So we can eliminate it just by doing the Gaussian integral or by equations of motion. So if I integrate H out, my bosonic part of the action involving A will now have two terms. So it will be the term 1 half tau_0 trace F wedge F.

嗯，正如所承诺的，这个场 H 是辅助场。它不带导数地进入拉格朗日量。所以我们可以通过做高斯积分或通过运动方程来消去它。所以如果我把 H 积掉，我作用量中涉及 A 的玻色部分现在将有两项。它将是 1 half tau_0 trace F wedge F 这一项。

**[01:17:18–01:18:09]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

> integral over X, plus 1 over e_0 squared of 4, trace F plus F plus. Because remember, H is a self-dual form, so it only couples with the self-dual part of F. So that looks a bit odd, but you can rewrite this as a sum of the topological term.

在 X 上的积分，加上 1 over e_0 squared of 4，trace F plus F plus。因为记得，H 是自对偶形式，所以它只与 F 的自对偶部分耦合。所以这看起来有点奇怪，但你可以把它改写成一个和：拓扑项……

**[01:18:11–01:19:30]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

> multiplied by another coefficient, what we call i theta, plus, so here the full curvature is present, so the difference of this term with that, of that, so the difference between this term and that term is that this is F plus squared plus F minus squared, and this guy is F plus squared minus F minus squared, so if my tau_0 was something like theta_0 over 2 pi plus 4πi over e_0 squared, then this crazy way of writing my action with tau multiplying the topological term and then e_0 squared multiplying the norm of F plus squared is equivalent to the standard way of writing the Yang-Mills action with the theta term. So this is the standard. Now, ordinarily, we would like the path integral

……乘以另一个系数，我们称之为 i theta，加上，所以这里出现的是完整的曲率，所以这一项与那一项的差别，那个的差别，所以这一项和那一项的差别是：这个是 F plus squared 加 F minus squared，而这位是 F plus squared 减 F minus squared，所以如果我的 tau_0 是像 theta_0 over 2 pi 加上 4πi over e_0 squared 这样的东西，那么这种疯狂地写我的作用量的方式——用 tau 乘拓扑项，再用 e_0 squared 乘 F plus squared 的范数——等价于写带 theta 项的 Yang–Mills 作用量的标准方式。所以这是标准的。现在，通常，我们希望路径积分……

**[01:19:33–01:20:13]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

> of a theory defined on the spacetime manifold X to have the following property. That if you change the orientation of X, you want the path integral to be replaced by its complex conjugate. So this is a kind of Euclidean version of the time reversal symmetry in quantum mechanics. Time reversal has to do with complex conjugation. And presently, the way things are arranged, usually,

……一个定义在时空流形 X 上的理论的路径积分具有以下性质。如果你改变 X 的定向，你希望路径积分被它的复共轭替换。这是量子力学中时间反演对称性的一种欧几里得版本。时间反演与复共轭有关。而目前，按现在这样的安排，通常……

**[01:20:13–01:20:48]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

> This term doesn't change sign when you change the orientation of the manifold, but this term being defined as an integral of a differential form changes sign. So if theta is real, then this is the same thing as complex conjugation. So the standard approach to quantum field theory would take the theta to be real, e_0 to be real, and so that would be the definition.

这一项在改变流形定向时不改变符号，但这一项作为微分形式的积分来定义，会改变符号。所以如果 theta 是实数，那么这就等同于复共轭。所以量子场论的标准做法会取 theta 为实数、e_0 为实数，那就会是定义。

**[01:20:48–01:22:10]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

> The way things were arranged yesterday with this Q operator, the actual quantity my path integral depends on is not theta_0 or e_0 squared separately, but it is this combination which I call tau. So my theory depends on tau_0, and it does not have the property that the change of orientation changes my theory to its complex conjugate because tau_0 bar does not appear at all as in Q cohomology. And partly it has to do with the fact that if I change orientation, I change the self-duality to anti-self-duality and vice versa, and so I'm changing the problem to a conjugate problem. Okay, but now, so now I want to exploit the fact that I'm interested in correlators of Q closed observables.

昨天用这个 Q 算符安排事物的方式下，我的路径积分实际依赖的量不是 theta_0 或 e_0 squared 分别地，而是我称之为 tau 的这个组合。所以我的理论依赖于 tau_0，并且它不具有这样的性质：改变定向会把我的理论变成它的复共轭，因为 tau_0 bar 在 Q 上同调中根本不出现。这部分原因在于，如果我改变定向，我就把自对偶换成反自对偶，反之亦然，所以我是在把问题换成一个共轭问题。好，但现在，现在我想利用这样一个事实：我感兴趣的是 Q-闭可观测量的关联函数。

**[01:22:11–01:22:49]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

> Therefore, I can change e_0 while keeping τ0 intact. So if I start changing e_0, which enters this part of Lagrangian, ellipsoid, but don't touch τ0, which is outside, which multiplies trace f, wedge f, then my correlation functions don't change. So what will happen if I send e_0 to 0?

因此，我可以在保持 τ0 不变的同时改变 e_0。所以如果我开始改变 e_0——它进入拉格朗日量的这一部分，〔?〕——但不碰 τ0，τ0 在外面，它乘以 trace f wedge f，那么我的关联函数就不变。那么如果我把 e_0 送到 0，会发生什么？

**[01:22:52–01:24:32]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

> Well, then, so then, so then this term disappears, and then the integral over H becomes a delta function. In other words, having E to the minus 1 over e_0 squared, F plus squared in the action, so this measure has, so this becomes localized at the locus F plus equals to zero. And if I neglect these higher order terms, Then my path integral over eta and chi is a fermionic delta function. So it tells me that psi should solve these equations. And so what is the meaning of those equations? Well, this equation tells me that psi is annihilated by the differential from omega 1 to omega 2+. And this equation tells me that psi is orthogonal to the image of the differential from omega 0.

嗯，那么，那么这个项就消失了，然后对 H 的积分就变成一个 delta 函数。换句话说，作用量中有 E 的负 1 over e_0 squared、F plus squared，所以这个测度有，所以它变得局域在 F plus 等于零的轨迹上。而如果我忽略这些高阶项，那么我对 eta 和 chi 的路径积分就是一个费米 delta 函数。所以它告诉我 psi 应该解这些方程。那么这些方程的意义是什么呢？嗯，这个方程告诉我 psi 被从 omega 1 到 omega 2+ 的微分湮灭。而这个方程告诉我 psi 与从 omega 0 出发的微分的像正交。

**[01:24:32–01:25:58]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

> Psi is now, it's a harmonic representative of the first cohomology of Atiyah–Hitchin–Singer complex. What does this complex compute? It computes the tangent bundle or tangent space to the moduli space of instantons. So let me say it slowly. So if I take the limit e_0 squared to zero, whatever correlation function of Q-exact observables I was computing It's path-integral representation becomes localized, squished onto the locus of anti-self-dual connections in this field space divided by the group of gauge transformations because we're only dealing with gauge invariant observables. So if I try to draw a cartoon of that, so the original problem was to integrate over the still infinite dimensional space of

Psi 现在，它是 Atiyah–Hitchin–Singer 复形第一上同调的一个调和代表。这个复形计算什么？它计算瞬子模空间的切丛，或切空间。所以让我慢慢说。如果我把 e_0 squared 取极限到零，无论我在计算什么 Q-恰当可观测量的关联函数，它的路径积分表示都会局域化、被压扁到反自对偶联络在这个场空间中的轨迹上，再除以规范变换群，因为我们只处理规范不变的可观测量。所以如果我试着画一幅漫画，原本的问题是要在仍然是无穷维的……上积分


## §7 局域化到瞬子模空间：费米零模、稳定子与 R^4 预告

**[01:25:59–01:26:35]** §7 局域化到瞬子模空间：费米零模、稳定子与 R^4 预告 · 定理

> equations of the space of gauge fields by the group of gauge transformations. So these are the G_P orbits. But now, by playing with the parameter of my family of Lagrangians, I've managed to find the finite dimensional kind of tiniest subspace. So this is this moduli space of instantons on P. Sorry, I will not repeat it. Instantons.

……方程的规范场空间，除以规范变换群。所以这些是 G_P 轨道。但现在，通过摆弄我这族拉格朗日量的参数，我设法找到了有限维的、最小的那类子空间。所以这就是 P 上的这个瞬子模空间。抱歉，我不重复它了。瞬子。

**[01:26:46–01:27:20]** §7 局域化到瞬子模空间：费米零模、稳定子与 R^4 预告 · 定理

> So this is the A part of the story. So A is localized onto this space M. The fermions, well, so I said that I integrate out eta and chi and produce the equations of psi. And so psi essentially belongs now to the parity odd version of the tangent bundle to the moduli space of instantons. So A belongs here, psi.

所以这是故事中 A 的部分。所以 A 被局域到这个空间 M 上。费米子，嗯，我说过我积掉 eta 和 chi 并产生 psi 的方程。所以 psi 现在本质上属于瞬子模空间切丛的奇宇称版本。所以 A 属于这里，psi……

**[01:27:20–01:28:35]** §7 局域化到瞬子模空间：费米零模、稳定子与 R^4 预告 · 定理

> belongs here. What about sigma and sigma bar? Well, I could introduce another coefficient here, let me call it e_1 squared. And so e_1 squared will enter here. So if I send e_1 squared to infinity, that forces the scalar both sigma and sigma bar to become covariantly constant. And so it means that sigma belongs to the Lie algebra of the stabilizer of my gauge field A or its gauge equivalence class. And so if this point on my moduli space of instantons belongs to the regular orbit of the group, gauge group, so the orbit where the group was acting freely without fixed points, then the stabilizer is trivial.

……属于这里。那么 sigma 和 sigma bar 呢？嗯，我可以在这里引入另一个系数，我称之为 e_1 squared。于是 e_1 squared 会出现在这里。所以如果我把 e_1 squared 送到无穷，那就迫使标量 sigma 和 sigma bar 都变成协变常数的。所以这意味着 sigma 属于我的规范场 A 的稳定子的李代数，或者它所在的规范等价类的稳定子。所以如果瞬子模空间上的这个点属于群的，规范群的正则轨道，也就是群自由作用而没有不动点的轨道，那么稳定子是平凡的。

**[01:28:36–01:29:20]** §7 局域化到瞬子模空间：费米零模、稳定子与 R^4 预告 · 定理

> And so sigma would be zero for the smooth part of M_P. But if the moduli space develops a singularity, then the sigma direction opens up, and then my path integral needs to be, I mean, it's no longer easy to define it because I need to find some measure coming from nonlinear terms. So what we are going to do tomorrow, we're going to face these problems.

所以对于 M_P 的光滑部分，sigma 会是零。但如果模空间发展出奇点，那么 sigma 方向就打开了，然后我的路径积分需要，我的意思是，它不再容易定义了，因为我需要找到某个来自非线性项的测度。所以我们明天要做的，就是面对这些问题。

**[01:29:20–01:29:56]** §7 局域化到瞬子模空间：费米零模、稳定子与 R^4 预告 · 定理

> So we're going to discuss, so tomorrow I will take X to be R4, and R4 is non-compact, so some of the things which I said so far would not be valid, and so when you work with non-compact space, the proper replacement of the gauge group will be the group of gauge transformations approaching

所以我们要讨论，明天我会把 X 取成 R4，而 R4 是非紧的，所以我到目前为止说的一些东西将不再成立，而当你处理非紧空间时，规范群的恰当替代将是趋近于……的规范变换群。

**[01:30:01–01:30:33]** §7 局域化到瞬子模空间：费米零模、稳定子与 R^4 预告 · 定理

> Unity at infinity, sufficiently fast. So this is the group of framed gauge transformations. You see, over R4, the bundle is trivial. But so it is also not clear, this topology I was talking about, the different topological types of principal bundles, how do I classify them on R4? So one way to do this would be to embed this into some compactification.

在无穷远处足够快地趋近于单位。所以这是带框架规范变换群。你看，在 R4 上，丛是平凡的。所以也不清楚，我一直在说的这个拓扑，主丛的不同拓扑类型，我如何在 R4 上对它们分类？所以一种做法是把它嵌入到某个紧化中。

**[01:30:33–01:31:22]** §7 局域化到瞬子模空间：费米零模、稳定子与 R^4 预告 · 定理

> S4 or CP2 or other spaces, and then study gauge theory and the compactification of R4 with some boundary conditions. Well, it turns out you don't, well, it turns out there is something you can extract from that, and we will define the framed moduli space of instantons. So it will be singular, and so we will find a way of deforming the problem.

S4 或 CP2 或其他空间，然后研究规范理论以及带某些边界条件的 R4 的紧化。嗯，结果你不需要，嗯，结果你确实能从中提取出一些东西，而我们将定义带框架的瞬子模空间。所以它会是奇异的，于是我们会找到一种形变这个问题的方法。

**[01:31:43–01:32:14]** §7 局域化到瞬子模空间：费米零模、稳定子与 R^4 预告 · 定理

> So, we will be dealing with those issues, and in the end, we will be able to, for the unitary group, in the gauge group, we'll be able to finally come up with an expression for the integral of the moduli space of instantons of a class of observables, which will become a sum, a finite sum for a given topological type. And so, and then the remaining two lectures will be exploring the properties of this sum.

所以我们会处理这些问题，最终，我们能够，对于酉群，在规范群中，我们最终能够给出某一类可观测量的瞬子模空间积分的表达式，它会变成一个和，对给定的拓扑类型是一个有限和。然后，剩下的两讲将探索这个和的性质。


## §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类

**[01:32:14–01:32:55]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

> and its connections to string theory and conformal field theory. Okay. Question. Hi. My question is that if you want to find the moduli space by quotienting it, can you find a moment map for that? It's louder. Please speak louder. Oh, sorry. When you try to find the moduli space by quotienting, can you find a moment map for such? Moment maps? Yeah. Yeah, so for R4, this equation

以及它与弦理论和共形场论的联系。好。问题。你好。我的问题是，如果你想通过取商来找到模空间，你能为此找到一个矩映射吗？大声点。请大声点。哦，抱歉。当你试图通过取商来找模空间时，你能为这样的东西找到一个矩映射吗？矩映射？对。对，所以在 R4 上，这个方程……

**[01:32:57–01:33:24]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

> can be interpreted as a hyperkähler moment map for the action of the gauge group. So it's not one, it's three moment maps at the same time. Because remember, F plus is valued in the space of self dual two forms, it's a three-dimensional space. And that corresponds to the fact that on R4 you can define triplet, in fact the whole sphere, but there are three independent symplectic forms.

可以被解释为规范群作用的超凯勒矩映射。所以它不是一，而是三个矩映射同时存在。因为记得，F plus 取值于自对偶 2-形式的空间，那是一个三维空间。这对应于这样一个事实：在 R4 上你可以定义三重，事实上是整个球面，但存在三个独立的辛形式。

**[01:33:25–01:34:09]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

> The symplectic forms on R4 define the symplectic form on the space of gauge fields, and the gauge group action preserves all of them, so each of them comes with the moment map, and their totality is F+. So this moduli space is actually a hyperkähler quotient. When you were performing localization at the end, and you set e_0 squared to 0, you have a term of the action trace HF. I don't understand how, in the middle board.

R4 上的辛形式定义了规范场空间上的辛形式，而规范群作用保持它们全部，所以每一个都有自己的矩映射，而它们的总和就是 F+。所以这个模空间其实是一个超凯勒商。你在最后做局域化的时候，把 e_0 squared 设为 0，作用量里有一项 trace HF。我不明白怎么，在中间那块黑板上。

**[01:34:10–01:34:37]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

> Trace HF, right? And I don't understand how when you integrate out H, you get the self-dual part. So you, well, I told you how, so I told you that if you know how to integrate out H when e_0 is non-zero, you'll get that. Yeah, that's the step I don't really understand how you do it. Oh, you don't understand it? Because, like, why do you get the self-dual part of F if the remaining part... Oh, because H is self-dual. Oh, okay. So this pairing, it pairs self-dual with self-dual forms.

trace HF，对吧？我不明白为什么当你积掉 H 的时候，你得到的是自对偶部分。那么你，嗯，我告诉过你怎么样，我告诉过你，如果你知道当 e_0 非零时怎么积掉 H，你就会得到它。对，那就是我不太明白你怎么做的这一步。哦，你不明白？因为，比如，如果剩下的部分……为什么你会得到 F 的自对偶部分？哦，因为 H 是自对偶的。哦，好的。所以这个配对，它把自对偶与自对偶形式配对。

**[01:34:37–01:35:14]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

> So H is self-dual, so only self-dual part of F enters this product. That's great, thanks. So H is self-dual, see, 2+, 2 comma plus. Maybe I should say that most of what I said is completely general in this paradigm. It doesn't really matter. So let me just reinterpret the first two terms in the general setting.

所以 H 是自对偶的，因此只有 F 的自对偶部分进入这个乘积。太好了，谢谢。所以 H 是自对偶的，看，2+，2 comma plus。也许我该说，我说的大部分内容在这个范式中是完全一般的。它其实无关紧要。所以让我就在一般的情形下重新解释前两项。

**[01:35:14–01:35:52]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

> So the guy is, this is H times the section, minus e_0 squared, H squared. Well, trace is replaced by some pairing, but it's... And the second term is the pairing of the vector field generated by the parameter sigma with the vector field generated by sigma bar. So V here is the vector field on the space of fields.

所以这一项是，这是 H 乘以截面，减去 e_0 squared 乘以 H squared。嗯，trace 被某个配对替换，但它是……第二项是由参数 sigma 生成的向量场与由 sigma bar 生成的向量场的配对。所以这里的 V 是场空间上的向量场。

**[01:36:03–01:37:21]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

> So that type of formulas, so that type of this action is completely general. And what this whole thing does, it gives me what's called a Mathai-Quillen, Mathai-Quillen representative of the Euler class of this bundle. So if you remember your Euler characteristics in two dimensions, so you can compute Euler characteristics of Riemann surface by counting handles, or if you do triangulation, counting vertices, edges, and faces. But you can also take a generic vector field and look for its zeros. And for each zero, you can attach a local invariant, the degree of the zero, or index of the critical point. And all your characteristics will be given by the sum of the indices of the critical points. So this is a completely general phenomenon. If you have a vector bundle,

所以这类公式，这类作用量是完全一般的。而这一整套东西做的是，它给了我所谓的 Mathai–Quillen，这个丛的欧拉类的 Mathai–Quillen 代表。所以如果你记得二维中的欧拉示性数，你可以通过数洞来计算黎曼曲面的欧拉示性数，或者如果你做三角剖分，数顶点、边和面。但你也可以取一个一般向量场并寻找它的零点。对于每个零点，你可以附上一个局部不变量，零点的度，或者临界点的指标。而你所有的示性数都将由临界点指标之和给出。所以这是一个完全一般的现象。如果你有一个向量丛……

**[01:37:21–01:37:51]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

> over a manifold, it comes with a certain characteristic class, so it's a generalization of the c_2 we discussed there, it's a different type of characteristic class, which you can define in terms of differential forms, curvatures, similar to that formula, or you can define it using the generic section, and so if you take the generic section of this bundle, take the locus of zeros of that section,

……在一个流形上，它带有某个示性类，所以它是我们在那里讨论过的 c_2 的推广，它是一种不同类型的示性类，你可以用微分形式、曲率，类似于那个公式来定义它，或者你可以用一般截面来定义它，所以如果你取这个丛的一般截面，取那个截面的零点轨迹……

**[01:37:51–01:38:20]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

> assuming transversality. This locus is a cycle, and the cycle defines the cohomology class by Poincaré duality. That's the Euler class of the bundle. And so this formalism is just a way to write the integral representation for that class. So what supersymmetric gauge theory does, actually, in twisted formulation, it just gives an infinite dimensional representative of the Euler class

……假设横截性。这个轨迹是一个闭链，而这个闭链通过 Poincaré 对偶定义上同调类。那就是这个丛的欧拉类。所以这个形式只是一种为那个类写下积分表示的方式。那么超对称规范理论所做的，其实，在扭曲的表述中，它只是给出一个无穷维的欧拉类代表……

**[01:38:21–01:38:52]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

> of some bundle over the space of connections. And the moduli space of instantons is just the cycle of zeros of that bundle, of the section of the bundle. And so it's really just representative of the Euler class of that bundle. And so my main trick in this lecture course is to use other representatives for the Euler class and to use other symmetries maybe to localize it further. Yes.

……某个丛的欧拉类，这个丛位于联络空间之上。而瞬子模空间就是那个丛的零点闭链，是那个丛的截面的零点闭链。所以它真的只是那个丛的欧拉类的代表。所以我在这个讲座课程中的主要技巧是为欧拉类使用其他的代表，并且也许利用其他对称性进一步局域化它。请讲。

**[01:38:55–01:39:24]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

> For our vector bundles or sheaves in general, do we have any stability conditions? Do we assume any stability conditions? So we'll get to that maybe tomorrow when we'll discuss this space in detail. So it will turn out that precisely the deformation of gauge theory, which makes this moduli space smooth, is the change in stability condition of the appropriate

对于我们的向量丛或者一般的层，我们有稳定性条件吗？我们假设什么稳定性条件吗？所以我们也许明天会谈到这个，当我们详细讨论这个空间时。结果会表明，恰恰是规范理论的形变——它使这个模空间光滑——是适当……的稳定性条件的改变。

**[01:39:25–01:40:09]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

> quotient problem. So the gauge theory as it is given comes with a borderline stability condition which leads to singular spaces. But if you slightly deform it, then things become simpler. I'm sorry, could you remind me of the G_P over there? What is that and how is that acting? G_P was the gauge group of the bundle. It's this group of bundle automorphisms which commute with the group action on the bundle and cover the identity map on the base. So that group acts on the space of connections.

……商问题。所以按原样给出的规范理论带有一个临界的稳定性条件，它导致奇异空间。但如果你稍微形变它，事情就变得简单了。不好意思，你能提醒我一下那里的 G_P 吗？那是什么，它如何作用？G_P 是丛的规范群。它是丛自同构的群，这些自同构与丛上的群作用对易，并且在底空间上覆盖恒等映射。所以这个群作用在联络空间上。

**[01:40:10–01:40:38]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

> and the space we're interested in is the quotient space of the space of connections, modulo the gauge group. So that's an infinite dimensional space. It has functional dimension 3 because connection, remember, has functional dimension 4 and the gauge group has functional dimension 1. And so we impose, we intersect this quotient space with the zero locus of the section. So the section is kind of goes like that.

我们感兴趣的空间是联络空间模掉规范群的商空间。那是一个无穷维空间。它的函数维数是 3，因为联络，记得，函数维数是 4，而规范群的函数维数是 1。然后我们施加，我们把这个商空间与截面的零点轨迹相交。所以这个截面大概是那样走的。

**[01:40:38–01:41:19]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

> Outside is locus and here it just vanishes. So the section is the self-dual part of the curvature. And it has three components. Therefore, on the three-dimensional space, functional space, I impose three functional equations. So I'm getting something finite-dimensional in return. Okay. So further questions can be postponed to the coffee break. Let's thank Nikita again. Thank you. We'll be back 3 p.m., 3 p.m.

外面是轨迹，而这里它只是消失。所以截面是曲率的自对偶部分。它有三个分量。因此，在这个三维空间、函数空间上，我施加三个函数方程。所以我反过来得到有限维的东西。好。进一步的问题可以推迟到茶歇。让我们再次感谢 Nikita。谢谢。我们下午 3 点回来，3 点。
