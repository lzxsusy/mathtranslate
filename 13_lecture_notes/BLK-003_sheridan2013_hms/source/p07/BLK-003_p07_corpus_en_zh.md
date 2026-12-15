# Nick Sheridan, IAS 2013, Lectures on Homological Mirror Symmetry · 第 7 讲（7/11）— 英中对照

英文＝转写纠错稿，中文＝对照本专栏 HMS 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。
本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。


## §1 闭弦不变量与操作子回顾

**[00:00:16–00:01:49]** §1 闭弦不变量与操作子回顾 · 引子

> Okay, so, all right, reminder. We saw the closed string invariants, and we saw that they're best described using the language of operads. So let me make a chart of the things we had seen. So we had kinds of operads, and...

好，那么，好吧，提醒一下。我们看过了闭弦不变量，也看到用 operad 的语言来刻画它们最合适。那么让我把看到过的东西列成一张表。我们有各种 operad，还有……

**[00:01:59–00:03:42]** §1 闭弦不变量与操作子回顾 · 引子

> The first kind we saw was the homology of the Deligne-Mumford compactification, the moduli space of genus zero curves with k plus one marked points. Algebras over that operad are called cohomological field theories, and we saw an example on the A model side was the Gromov-Witten invariants, we saw that this can be phrased as, so there was, there's this kind of whole suite of algebraic operations satisfying certain compatibilities coming from these moduli spaces. These naturally act on the Gromov-Witten invariants, well, the Gromov-Witten invariants provide an action algebra structure of this operad on the

我们看到的第一种是 Deligne–Mumford 紧化的同调，也就是带 k 加一个标记点的亏格零曲线的模空间。这个 operad 上的代数叫作上同调场论，我们看到在 A 模型这一边的一个例子是 Gromov–Witten 不变量，我们看到这可以表述为，曾经有，有那么一整套代数运算，它们满足来自这些模空间的某些相容性。这些自然地作用在 Gromov–Witten 不变量上，嗯，Gromov–Witten 不变量给出这个 operad 的一个作用代数结构，作用在……

**[00:03:42–00:05:42]** §1 闭弦不变量与操作子回顾 · 引子

> cohomology of our manifold. And then we saw that actually all those higher operations can be, and their compatibilities can be expressed as saying the big quantum cup product is associative. Okay, this was for k greater than or equal to 2. Yes, for this one, yes. Yes, exactly. Sorry? Right. Okay, on the B model, We did not see how you construct the structure of a cohomological field theory out of algebraic geometry, and I seriously doubt we will get time to see that, because we want to focus on other things, but this is explained in a paper by Barannikov-Kontsevich. But what we did see was algebra, the structure of an algebra...

我们流形的上同调上。然后我们看到，其实所有这些高阶运算都可以，它们的相容性都可以表述为说大量子杯积是结合的。好，这是对 k 大于等于 2 而言的。对，就这个，对。对，正是这样。抱歉？对。好，在 B 模型上，我们没有看到如何从代数几何构造出上同调场论的结构，而且我严重怀疑我们会有时间看到这一点，因为我们想专注于其他事情，但这一点在 Barannikov–Kontsevich 的一篇论文里有解释。但我们确实看到了代数，一个代数的结构……

**[00:05:42–00:06:28]** §1 闭弦不变量与操作子回顾 · 引子

> over this operad coming from the homology of configuration space of k points in the complex plane. This is called the Gerstenhaber algebra, and we saw that, forgetting about all the, okay, the big quantum cup product, just the small quantum cup product equips the cohomology of our manifold M.

这个 operad 上的代数，它来自复平面中 k 个点的配置空间的同调。这叫作 Gerstenhaber 代数，我们看到，忘掉所有那些，好，忘掉大量子杯积，只用小量子杯积就赋予了我们流形 M 的上同调

**[00:06:28–00:06:58]** §1 闭弦不变量与操作子回顾 · 引子

> with the structure of a Gerstenhaber algebra just because there's a map of operads in this direction because if you have C, K points, you can regard that as CP1 with infinity removed and K marked points and therefore get a map from this space to this space and hence a map on homology. So quantum cohomology is already an algebra over this guy, therefore it becomes an algebra over this guy.

以 Gerstenhaber 代数的结构，这仅仅是因为在这个方向上有 operad 的映射，因为如果你有 C，K 个点，你可以把它看作去掉无穷远点并带 K 个标记点的 CP1，因此得到一个从这个空间到这个空间的映射，从而得到同调上的映射。所以量子上同调已经是这个家伙上的代数，因此它就成为这个家伙上的代数。

**[00:07:05–00:08:12]** §1 闭弦不变量与操作子回顾 · 引子

> and over here on the algebraic geometry side what we put here was the tangential cohomology of our algebraic variety where this tangential cohomology was the sheaf cohomology of our manifold coefficients in the exterior algebra on the tangent sheaf.

而在这边代数几何这一侧，我们在这里放的是我们代数簇的切向上同调，其中这个切向上同调是我们流形的层上同调，系数取在切层的外代数中。

**[00:08:24–00:09:43]** §1 闭弦不变量与操作子回顾 · 引子

> This had the wedge product and Schouten-Nijenhuis bracket, where, if you recall, Gerstenhaber algebra has two operations, an associative product and a Lie bracket, which are compatible in the sense that bracket with A is a derivation. There are some signs here coming from the gradings, which I'm...

它有楔积和 Schouten–Nijenhuis 括号，这里，如果你还记得，Gerstenhaber 代数有两个运算，一个结合积和一个李括号，它们相容的意义是，与 A 取括号是一个导子。这里有一些来自分次的符号，我……

**[00:09:43–00:11:05]** §1 闭弦不变量与操作子回顾 · 引子

> skating over, is a derivation for the product for all A. So we saw that this tangential cohomology of our manifold had that structure of a Gerstenhaber algebra. And if we had a Landau-Ginzburg model, which was a variety equipped with a regular function, we could also cook up this structure. But then we saw something confusing, which was that This map from here, from configuration space to compactified moduli space of curves kills the Lie bracket. The Lie bracket comes from a class in H1 of configuration space with two points corresponding to the two points rotating around each other and that homology class dies under this map.

略过了一些符号，对所有 A 来说它都是乘积的导子。所以我们看到我们流形的这个切向上同调具有 Gerstenhaber 代数的结构。而且如果我们有一个 Landau–Ginzburg 模型，也就是一个配备正则函数的簇，我们同样可以构造出这个结构。但之后我们看到了一些令人困惑的东西，那就是从这里的映射，从配置空间到曲线的紧化模空间，杀死了李括号。这个李括号来自配置空间中两个点的一个 H1 类，对应于两个点互相绕着旋转，而这个同调类在这个映射下死掉了。

**[00:11:05–00:11:40]** §1 闭弦不变量与操作子回顾 · 引子

> The guys we find here from quantum cohomology always have trivial Lie bracket. So, since tangential cohomology, this Schouten-Nijenhuis bracket need not always be trivial. We wondered what structure it is on M that makes it be trivial. And that is, although we didn't phrase it that way last time, that is exactly, has to do with...

我们从量子上同调这里找到的那些东西，它们的 Lie 括号总是平凡的。所以，由于切向上同调，这个 Schouten–Nijenhuis 括号不一定总是平凡的。我们想知道 M 上是什么结构使它变得平凡。而这就是，尽管上次我们没有那样表述，这正是、必定与……


## §2 BV代数与Calabi-Yau情形

**[00:11:42–00:14:08]** §2 BV代数与Calabi-Yau情形 · 定义

> the Batalin-Vilkovisky algebras, which is the last kind of operad I'll talk about. Okay, so what we saw last time, actually, let me give you the definition of a BV algebra and then explain how we saw that this has that structure last time. So, a Gerstenhaber algebra, sorry, a BV algebra is a Gerstenhaber algebra with one extra bit of structure called the BV operator denoted delta usually from our algebra to itself it's a unary operator it's got degree minus one this vertical line notation is what I was using for degree even homogeneous element it squares to zero and it relates the Lie bracket

Batalin–Vilkovisky 代数，这是我要讲的最后一类 operad。好，那么上次我们看到的是，其实让我先给出 BV 代数的定义，然后解释上次我们是怎么看到它具有那种结构的。那么，一个 Gerstenhaber 代数，抱歉，一个 BV 代数就是带有一点额外结构的 Gerstenhaber 代数，这个额外结构叫作 BV 算子，通常记为 delta，通常是从我们的代数到它自身，它是一个一元算子，次数为负一，这个竖线记号是我用来表示次数的，偶齐次元，它的平方为零，并且它把 Lie 括号

**[00:14:12–00:17:03]** §2 BV代数与Calabi-Yau情形 · 定义

> to the associative product via this equation. And now, what we saw last time, that if we have capital omega, oops, sorry, nowhere vanishing N0 form on M, i.e. a holomorphic volume form, then contraction with omega maps from well let me say a co-chain level so smooth complex valued PQ forms on M to what's this going to be N minus contraction with omega maps us from so this script A conventional notation for oh I'm sorry no it's not so M forms with values in the

通过这个方程与结合乘积联系起来。而现在，上次我们看到，如果我们有大写的 omega，哎呀，抱歉，M 上处处非零的 N0 形式，即一个全纯体积形式，那么与 omega 的缩并从，嗯，让我说在余链层面，即 M 上光滑的复值 PQ 形式，到——这会是什么，N 减——与 omega 的缩并把我们从，那么，这个花体 A 是通常的记号，哦抱歉，不，不是，那么是 M 上取值于

**[00:17:11–00:18:49]** §2 BV代数与Calabi-Yau情形 · 定义

> in the exterior algebra on tangent vector fields into n minus p forms on, oh my goodness, okay, p forms, okay, I'm sorry, do you know what I mean? I've got confused with the notation, but p forms valued in q polyvector fields to p forms valued in n minus q differential forms. Sorry for the messing up the notation. And then, of course, we have the del bar differential on here. We also have the del differential, holomorphic differential on here. The pullback of del via contraction with our holomorphic volume form is called delta.

切向量场的外代数中，到 n 减 p 形式，哦天哪，好，p 形式，好，抱歉，你知道我什么意思吗？我把记号搞混了，不过是从取值于 q 个多向量场的 p 形式到取值于 n 减 q 个微分形式的 p 形式。抱歉记号弄乱了。然后，当然，我们这里有 del bar 微分。我们这里也有 del 微分，即全纯微分。通过与我们全纯体积形式缩并把 del 拉回，叫作 delta。

**[00:18:58–00:21:22]** §2 BV代数与Calabi-Yau情形 · 定义

> and on the level of cohomology equips this tangential cohomology with the structure of a BV algebra and this so first del squared equals zero because this del squared equals zero and then this formula is known as the Tian-Todorov lemma. It's a computation you can Okay, you can just do it locally in local coordinates. Okay, yes, this is exactly, in this situation, the statement of the Tian-Todorov lemma. Okay, so if M is equipped with a holomorphic volume form, then we have this BV algebra structure, and furthermore, if M is compact, furthermore, then the holomorphic differential,

并且在上同调层面，赋予这个切向上同调 BV 代数的结构，而这个——所以首先 del 平方等于零，因为这个 del 平方等于零，然后这个公式叫作 Tian–Todorov 引理。这是一个计算，你可以——好，你可以在局部坐标里局部地做。好，对，这正好是，在这个情形下，Tian–Todorov 引理的陈述。好，那么如果 M 配备了一个全纯体积形式，那么我们有这个 BV 代数结构，而且，如果 M 是紧的，而且，那么全纯微分，

**[00:21:22–00:22:57]** §2 BV代数与Calabi-Yau情形 · 定义

> on cohomology of differential forms vanishes because, well, by Hodge theory, because the Hodge-to-de Rham spectral sequence degenerates. Okay? So this was our explanation of the origin of vanishing of the Lie bracket over on the algebraic geometry side. If we had a compact Calabi-Yau manifold. Calabi-Yau means comes equipped with a holomorphic volume form. Then we have this BV algebra structure in which this BV operator vanishes, being the pullback of something that vanishes by an isomorphism, and in particular the bracket vanishes by that relation star up there. Okay, but now...

在微分形式的上同调上为零，因为，嗯，由 Hodge 理论，因为 Hodge–de Rham 谱序列退化。对吧？那么这就是我们对代数几何一侧 Lie 括号消失的起源的解释。如果我们有一个紧的 Calabi–Yau 流形。Calabi–Yau 意味着配备了一个全纯体积形式。那么我们有这个 BV 代数结构，在其中这个 BV 算子为零，因为它是通过一个同构为零的某个东西的拉回，并且特别地，由上面那个带星号的关系，括号为零。好，但是现在……


## §3 C*上的BV结构

**[00:22:57–00:23:41]** §3 C*上的BV结构 · 例

> Now we have another question going back in the other direction that what should correspond to a BV algebra on the algebraic geometry side in which this BV operator doesn't vanish. So for example a non-compact variety can very easily have this BV operator non-trivial. So there is still a question about what that should...

现在我们有了另一个问题，回到另一个方向，即：代数几何一侧的什么应该对应于一个其 BV 算子不为零的 BV 代数。所以，例如一个非紧簇可以很容易地使这个 BV 算子非平凡。所以仍然有一个问题：那应该……

**[00:23:42–00:25:39]** §3 C*上的BV结构 · 例

> correspond to on the symplectic geometry side. So, for example, we might take our algebraic variety to be C star and our holomorphic volume form to be Z inverse DZ. Then we have our function ring, C of Z, Z inverse, our regular functions on C star, and to get polyvector fields, we just need to adjoin a single anti-commuting variable, Del-Del-Z, the holomorphic vector field, Del-Del-Z, on this, on C-star. And we have natural, sort of obvious product, and you can compute the BV operator, just mapping this complex via contraction with this volume form to holomorphic differential, sorry, differential forms, and then applying

对应于辛几何一侧的什么。所以，例如，我们可以取我们的代数簇为 C star，我们的全纯体积形式为 Z inverse DZ。那么我们有我们的函数环，C of Z, Z inverse，即 C star 上的正则函数，而要得到多向量场，我们只需要添加一个反对易变量，Del-Del-Z，即全纯向量场 Del-Del-Z，在这个上，在 C-star 上。我们有自然的、某种显然的乘积，而且你可以计算 BV 算子，只需把这个复形通过与这个体积形式缩并映射到全纯微分，抱歉，微分形式，然后作用

**[00:25:39–00:26:38]** §3 C*上的BV结构 · 例

> The del operator, as opposed to del bar, pulling that back, and you will find that the BV operator applied to z to the k, del del z, is equal to z to the k minus 1, k minus 1 times that, from the differentiation. Okay? Because contraction with omega sends this guy to...

是 del 算子，而不是 del bar，把它拉回，然后你会发现，BV 算子作用在 z to the k 上，del del z，等于 z to the k minus 1，k minus 1 乘以那个，这是求导带来的。对吧？因为与 omega 的缩并把这个东西送到……

**[00:26:38–00:28:06]** §3 C*上的BV结构 · 例

> Z to the K-1, Del sends it to K-1, Z to the K-1, DZ, which that, yeah, oh, yes, sorry, yes, excellent, okay, now it commutes, great, thank you. Okay, so this BV operator is non-zero, therefore, and you can also see the Lie bracket, for example, The simplest Lie bracket is Del Del Z, bracketed with Z, is by definition Del Z Del Z is 1. So clearly the BV operator is not 0, the Lie bracket is not 0. So if we're going to have a mirror to C star, then we really can't have something like quantum cohomology, we need something new here. And what that's going to be...

Z to the K-1，Del 把它送到 K-1，Z to the K-1，DZ，那个，对，哦，对，抱歉，对，很好，好，现在它交换了，太好了，谢谢。好，所以这个 BV 算子非零，因此，你还能看到 Lie 括号，例如，最简单的 Lie 括号是 del del Z，与 Z 取括号，按定义就是 del Z del Z 是 1。所以显然 BV 算子不为 0，Lie 括号不为 0。所以如果我们想要一个 C star 的镜像，那么我们就真的不能有像量子上同调那样的东西，我们需要这里有些新东西。而那将会是……


## §4 框架构形空间与操作子结构

**[00:28:06–00:28:54]** §4 框架构形空间与操作子结构 · 正文

> is symplectic cohomology. And that's going to be the main subject of today's talk, invented by Helmut among others, by the way. So, from what we've seen so far, usually on the B model side, we kind of, you know, we cook up, you know, we take a description of an operad that kind of looks like this, in terms of all the operations that we need on it, and then just construct them.

就是辛上同调。而这将会是今天讲座的主题，顺便说一下，它是由 Helmut 等人发明的。那么，从我们目前所看到的情况来看，通常 B 模型这一边，我们有点，你知道，我们炮制出，你知道，我们取一个差不多长成这样的 operad 的描述，按照我们需要的其上所有运算，然后就直接把它们构造出来。

**[00:28:54–00:29:36]** §4 框架构形空间与操作子结构 · 正文

> on this tangential cohomology. On the A-model side, for the Gromov-Witten invariants, they kind of emerged naturally from the kinds of moduli spaces of holomorphic curves that we use to define algebraic operations. So we kind of need a description like this of this operad. And such a description exists. It's reduced homology of framed configuration space. So let me tell you...

在这个切上同调上。在 A 模型这一边，对于 Gromov–Witten 不变量，它们可以说是自然地出现在我们用来定义代数运算的那类全纯曲线模空间之中。所以我们多少需要这个 operad 的这样一个描述。而这样的描述是存在的。它是带标架配置空间的约化同调。那么让我告诉你……

**[00:29:36–00:29:39]** §4 框架构形空间与操作子结构 · 正文

> how that works.

这是怎么起作用的。

**[00:30:04–00:32:50]** §4 框架构形空间与操作子结构 · 正文

> Yeah, I mean, presumably, I mean, I'm much hotter on the symplectic side of the story than the algebraic, sorry, but presumably yes. Yes. C star. It's dual to itself, yes. Okay. So let me, so this is framed. The capital F stands for framed. Configuration space. This is fibration over the usual configuration space that we've already seen, and the fiber over some configuration of k points is the space of choices of unit tangent vectors at those k points. And to define our operad structure, we define, let me do an example, almost the same as the

对，我的意思是，大概吧，我的意思是，我对辛的那一边比对代数那一边熟悉得多，抱歉，但大概是的。对。C star。它自对偶，对。好。那么让我，那么这是带标架的。大写 F 代表带标架的。配置空间。这是我们已经见过的通常配置空间上的一个纤维化，而某个 k 点配置上的纤维，是在那 k 个点处选择单位切向量构成的空间。而为了定义我们的 operad 结构，我们定义，让我举一个例子，几乎和……一样

**[00:32:50–00:35:01]** §4 框架构形空间与操作子结构 · 正文

> composition rules for configuration space oh sorry let me let me write out so composition in the second position from frame configuration space of three points so this composition looks like this we take so we take two configurations one of three points one of two points and we want to insert the first one into the second one in position two. And the only difference is this thing has to respect framings in that we insert it in position two, rotated in accordance with the framing at that second marked point. So number one stays the same. Number two is going to look like this. So it's this first configuration, rotated.

配置空间的复合规则。哦，抱歉，让我，让我写出来。那么从三点的带标架配置空间在第二个位置上的复合，所以这个复合看起来是这样的。我们取，我们取两个配置，一个三点的配置，一个两点的配置，我们想把第一个插入第二个的位置二。唯一的差别是，这个东西必须遵循标架：我们把它插入位置二，并按第二个标记点处的标架旋转。所以一号保持不变。二号看起来会像这样。所以它就是这个第一个配置，经过旋转。

**[00:35:01–00:35:52]** §4 框架构形空间与操作子结构 · 正文

> in accordance with this framing. Yes, so to get this on the level of spaces, you would really need to think about these as disks with some marked point on the boundary. But for our purposes, we're really only interested in the homology of these spaces. And this is enough to give a well-defined operation on the level of homology. A section of which...

按照这个标架。对，所以要在空间的层面上得到这个，你真的需要把它们看成边界上带一些标记点的圆盘。但就我们的目的而言，我们真正感兴趣的只是这些空间的同调。而这足以在同调的层面上给出一个良定义的运算。它的一个截面……

**[00:35:53–00:36:26]** §4 框架构形空间与操作子结构 · 正文

> I mean, you're kind of saying by convention... Yes, yes, precisely, yeah. There's a vertical line sort of at infinity. You're thinking about things on CP1 with framings, including the framing at infinity, and then you're using that framing at infinity to define how you define the isomorphism with C, CP1 minus infinity.

我是说，你有点像在按约定地说……对，对，正是如此，对。在无穷远处有一条竖线之类的东西。你在考虑 CP1 上带标架的东西，包括无穷远处的标架，然后你用那个无穷远处的标架来定义你如何定义与 C、也就是 CP1 去掉无穷远点之间的同构。


## §5 Getzler定理

**[00:36:28–00:38:56]** §5 Getzler定理 · 定理

> Okay, and now the theorem, due to Getzler, is that algebras over the operad, okay, you need to be a little bit careful in flow degrees, you need to take reduced homology for one input, and for the others you take just usual homology. Algebras over this operad, are equivalent to BV algebras. Okay? And the... Oh, no. So, idea of the proof. Do the what? No, not on the level of homology. Because if... Yeah. I mean, for these structures, there are...

好，那么现在定理，归功于 Getzler，是说这个 operad 上的代数——好，你在 flow 次数上〔?〕要稍微小心一点，你需要对一个输入取约化同调，对其余的取普通同调。这个 operad 上的代数等价于 BV 代数。好吧？然后……哦，不。那么，证明的想法。做那个什么？不，不是在同调层面上。因为如果……对。我是说，对于这些结构，有……

**[00:38:56–00:40:33]** §5 Getzler定理 · 定理

> For some of these structures there are more sophisticated things you could talk about on sort of things on the chain level, but things we're talking about on homology level are really less technicalities in how you set them up. Okay, so the idea of the proof is that the BV operator in our BV algebra corresponds to the class in first homology of frame configuration space of a single point just given by single point rotating the framing around. That's a one cycle in this space of framed configurations because it's a unit tangent vector. This space is S1, isomorphic to S1 because we're taking things up to translations and so on.

对于其中一些结构，你可以在链层面的东西上谈论更精细的东西，但我们在同调层面上谈论的东西，确实在如何设置它们方面技术性更少。好，那么证明的想法是，我们 BV 代数中的 BV 算子对应于单点的标架位形空间的一阶同调中的那个类，它由单点把标架转一圈给出。那是这个带标架位形空间中的一个 1-闭链，因为它是一个单位切向量。这个空间是 S1，同构于 S1，因为我们是在把东西模掉平移等等之后来考虑的。

**[00:40:37–00:42:29]** §5 Getzler定理 · 定理

> and then, so if that's the BV operator, so frame configuration space on two points is isomorphic to a torus. You've got two points which up to scaling and translation can just rotate around each other and then you've got, so that gives one S1 and then you've got these two guys who can The framings can rotate around, and that gives you two more S1 factors. And then the Lie bracket, so if this is a picture of the torus, there's a cube with opposite sides identified, the Lie bracket corresponds to the one cycle that kind of goes diagonally, and the terms in equation star, which has now been erased, basically they corresponded to

然后，那么如果那就是 BV 算子，那么两点上的标架位形空间同构于一个环面。你有两个点，在差一个缩放和平移的意义下，它们可以就绕着彼此转，然后你还有，所以那给出一个 S1，然后你还有这两个家伙，它们的标架可以转来转去，那又给出两个 S1 因子。然后 Lie 括号，那么如果这是环面的图景，就是把一个立方体的对边粘合起来，Lie 括号对应于那条有点对角地绕过去的 1-闭链，而方程 star（现在已经被擦掉了）里的那些项，基本上它们对应于

**[00:42:29–00:43:09]** §5 Getzler定理 · 定理

> applying the BV operator to the product which corresponds to taking this configuration and rotating it through 360 degrees applying the BV operator to one input then taking the product with the other or taking applying the BV operator to the other input and taking the product those three terms correspond to these three sides of the the torus but i'm not going to say more about the

把 BV 算子作用到乘积上，这对应于取这个位形并把它旋转 360 度；把 BV 算子作用到其中一个输入上然后再与另一个取乘积；或者把 BV 算子作用到另一个输入上再取乘积；这三项对应于环面的这三条边，但我不打算再更多地说关于这个

**[00:43:09–00:43:53]** §5 Getzler定理 · 定理

> the proof so the obviously the the serious work in the proof is showing that these the the BV operator the bracket and the product generate everything and that the Gerstenhaber relations and BV relations generate all the relations between them that's the the serious work of the theorem okay but now so now I want to say now I want to start talking about this symplectic cohomology

证明，所以显然证明中真正困难的工作是证明这些——BV 算子、括号和乘积生成了一切，并且 Gerstenhaber 关系和 BV 关系生成了它们之间的所有关系，这就是这个定理真正困难的工作，好，但现在，那么现在我想说，现在我想开始讲这个辛上同调


## §6 Liouville流形与完成

**[00:43:53–00:45:49]** §6 Liouville流形与完成 · 定义

> and show you how it, for example, gives us the mirror to this C star. Okay, maybe I can get rid of it. Okay, so symplectic cohomology is an invariant of certain non-compact symplectic manifolds, which, well, the definition is more general than this, but we'll look at it for Liouville manifolds.

并且向你们展示它如何，例如，给出这个 C star 的镜像。好，也许我可以把它去掉。好，那么辛上同调是某些非紧辛流形的一个不变量，这个，嗯，定义比这更一般，但我们会针对 Liouville 流形来看它。

**[00:45:52–00:46:54]** §6 Liouville流形与完成 · 定义

> In order to define what a Liouville manifold is, I first need to say what a Liouville domain is. So a Liouville domain is a symplectic manifold M with boundary del M. So a domain is going to be something with boundary. A Liouville manifold is going to be kind of a completion where you add an infinite end onto the boundary. Let me introduce it like this.

为了定义什么是 Liouville 流形，我首先需要说什么是 Liouville 域。所以一个 Liouville 域是一个带边界 del M 的辛流形 M。所以一个域将是带有边界的东西。一个 Liouville 流形将是一种完备化，你把一个无穷端加到边界上。让我这样来引入它。

**[00:47:18–00:48:26]** §6 Liouville流形与完成 · 定义

> So, Liouville one form is just primitive for the symplectic form. So, in particular, the cohomology class of the symplectic form in these Liouville manifolds is zero. And we have an extra piece condition, which is the Liouville vector field Z, which is defined by contraction.

那么，Liouville 1-形式就是辛形式的一个原形式。因此特别地，在这些 Liouville 流形中辛形式的上同调类是零。而且我们还有一条额外的条件，就是 Liouville 向量场 Z，它由缩并定义。

**[00:48:26–00:50:55]** §6 Liouville流形与完成 · 定义

> of Z with omega is this Liouville one-form theta, and this Z should point outwards at infinity, or outwards at the boundary. Okay. This, no. Like I was saying, you should think about this as, this is a preliminary stage in defining a Liouville manifold, which will be something where we add some infinite cone having infinite symplectic volume on kind of at infinity to the boundary of M. This makes the boundary of M into a contact manifold, which this is something lots of people study. Yeah, it's some kind of convexity condition. So any such M, any Liouville domain M, can be completed to a non-compact symplectic manifold M hat by attaching

Z 与 omega 的缩并就是这个 Liouville 1-形式 theta，而这个 Z 在无穷远处应当指向外侧，或者在边界处指向外侧。好。这个，不对。就像我刚才说的，你应该把这看作定义 Liouville 流形的初步阶段，Liouville 流形会是在 M 的边界上加上某个在无穷远处具有无穷辛体积的无穷锥之类的东西。这使得 M 的边界成为一个接触流形，这是很多人研究的内容。对，这是某种凸性条件。所以任何这样的 M，任何 Liouville 区域 M，都可以通过粘上……完备化为一个非紧辛流形 M hat

**[00:50:58–00:53:55]** §6 Liouville流形与完成 · 定义

> a copy of the boundary crossed zero to infinity along the boundary of this M with the symplectic form D of E to the R times theta restricted to, sorry, boundary of M where R is the parameter on this zero to infinity. Okay, so we've seen okay so the completion of a Liouville domain is a Liouville manifold okay and all of the Liouville manifolds we will consider will be completions of Liouville domains in this sense so we don't need any more general definition okay

边界的一个拷贝乘以从零到无穷，沿着这个 M 的边界，配上辛形式 D of E to the R times theta 限制到，抱歉，M 的边界上，其中 R 是这个从零到无穷的区间的参数。好，所以我们看到了，好，Liouville 区域的完备化是 Liouville 流形，好，而我们将考虑的所有 Liouville 流形在这种意义下都是 Liouville 区域的完备化，所以我们不需要更一般的定义，好

**[00:53:57–00:54:33]** §6 Liouville流形与完成 · 定义

> It's a property. Yeah. Right. Yeah, yeah. Yes. I mean, so Mark McLean, who was here last year, also considered what he called infinite-type Liouville manifolds, which are ones that kind of have some filtration by Liouville domains, but it need not necessarily terminate, and constructed interesting examples of these as well. So, yeah.

这是一个性质。对。对。对，对。是。我是说，去年在这里的 Mark McLean 也考虑了他所谓无限型 Liouville 流形，这类流形大致上有一列由 Liouville 区域给出的滤过，但它不一定会终止，而且他也构造了这类流形的一些有趣例子。所以，对。

**[00:54:34–00:55:34]** §6 Liouville流形与完成 · 定义

> The symplectic cohomology we'll define for these things will somehow only depend on the completion, not on the Liouville domain in the way that we define it. So examples, smooth, complex, affine varieties can be equipped with a canonical Liouville manifold structure. So they may admit others.

我们要为这些东西定义的辛上同调，在某种意义上只依赖于完备化，而不依赖于我们定义它时所用的 Liouville 区域。所以看例子，光滑复仿射簇可以被赋予一个典范的 Liouville 流形结构。它们也可能允许其他结构。

**[00:55:34–00:56:26]** §6 Liouville流形与完成 · 定义

> but there is a canonical one that's particularly nicely tied to the complex geometry of the affine variety. Another example is the cotangent bundle of any smooth compact manifold can be given a canonical Liouville manifold structure. Yes, also, yeah. Yes, well.

但有一个典范的结构，它特别优美地与仿射簇的复几何联系在一起。另一个例子是任何光滑紧流形的余切丛可以被赋予一个典范的 Liouville 流形结构。是，还有，对。是，嗯。

**[00:56:26–00:57:33]** §6 Liouville流形与完成 · 定义

> If you compactify your affine variety, then I think it is actually important that you make sure the compactification is nice enough so that you have some smooth normal crossings divisor compactification. And then you choose... ample line bundle with a metric with positive curvature and the, I mean, you know, that means the symplectic form has some kind of form that looks like this, where this row, I think, is minus log of the norm of some section of your line bundle, holomorphic section, and then

如果你把你的仿射簇紧化，那么我认为实际上重要的是你要确保这个紧化足够好，使得你得到一个光滑的正规交叉除子紧化。然后你选取……一个带有正曲率度量的丰沛线丛，而且，我是说，你知道，这意味着辛形式具有某种看起来像这样的形式，其中这个 row，我想，是你线丛某个截面的范数的负对数，是全纯截面，然后

**[00:57:34–00:58:05]** §6 Liouville流形与完成 · 定义

> DC of this Kähler potential is going to be your primitive for your symplectic form. And then you can show that this admits some kind of compact, some Liouville domain of which this thing is the... Well, I mean, this thing is going to have finite volume, so you kind of need to say that there exists a Liouville domain and it's...

这个 Kähler 势的 DC 将成为你辛形式的原形式。然后你可以证明它允许某种紧的，某个 Liouville 区域，而这个东西是该区域的……嗯，我是说，这个东西将具有有限体积，所以你需要说存在一个 Liouville 区域，并且它是……


## §7 辛上同调的生成元与BV结构

**[00:58:05–01:00:48]** §7 辛上同调的生成元与BV结构 · 定义

> completion is independent of all the choices that you make. Yes, up to symplectomorphism. Well, up to Liouville isomorphism, which is more complicated than I'm saying. Okay. Right. So, recall that for any contact one form, there's an associated Reeb vector field, R, defined by the following two properties at contraction of R with the D of our contact one form equals zero, whereas when we evaluate the one form on our vector field R, the outcome is one. So the easiest way to give you an idea for what the symplectic cohomology of a Liouville manifold is, is that if you have some Liouville domain of which it is the completion, then the symplectic cohomology is

完备化与你所作的一切选择无关。对，差一个辛同胚。嗯，差一个 Liouville 同构，这比我在说的要复杂。好。对。那么，回忆一下，对任意接触 1-形式，都有一个相伴的 Reeb 向量场 R，它由以下两条性质定义：R 与我们接触 1-形式的 D 的缩并等于零，而当我们把这个 1-形式作用在向量场 R 上时，结果是 1。那么，让你对 Liouville 流形的辛上同调有个概念，最容易的方式是：如果你有一个 Liouville 区域，它是该流形的完备化，那么辛上同调就是

**[01:00:49–01:03:47]** §7 辛上同调的生成元与BV结构 · 定义

> the cohomology of a certain chain complex whose generators we can identify explicitly. The cohomology of the generators are of two types. There are generators, is generated by the cohomology of the interior of our manifold and then for each orbit, gamma of the Reeb vector field R, you have two generators, yes, periodic orbit, sorry, yes, that would be a pretty crazy chain complex, yes, multiple covers of the same orbit are okay, yeah, okay, yeah, the one orbit and the double cover of the same orbit are different for this purpose, and this is assuming the orbits of R are isolated,

某个链复形的上同调，它的生成元我们可以显式地辨认出来。生成元的上同调有两种类型。有生成元，是由我们流形内部的上同调生成的，然后对 Reeb 向量场 R 的每条轨道 gamma，你有两个生成元，对，周期轨道，抱歉，对，那会是一个相当疯狂的链复形，对，同一轨道的多重覆盖是可以的，对，好，对，就这个目的而言，同一条轨道和同一条轨道的二重覆盖是不同的，而这假定 R 的轨道是孤立的，

**[01:03:51–01:04:58]** §7 辛上同调的生成元与BV结构 · 定义

> which is a generic condition on the contact form. Sorry? Okay, sure. Yes, sure. Okay. Okay. So, looks like I'm probably not going to get to tell you in detail why this is, how to motivate this definition, but co-chains, Morse co-chains is best.

这是关于接触形式的一个一般性条件。抱歉？好，当然。对，当然。好。好。那么，看起来我大概没机会详细告诉你为什么是这样、怎么来启发这个定义，但上链，Morse 上链最好。

**[01:05:07–01:08:25]** §7 辛上同调的生成元与BV结构 · 定义

> Yes. Yeah, that's... Okay. One could imagine doing things with other kind models for co-chain complex, but... Right. I'll... Because they're... Oh, no. Go. And then there are only one. They're parameterized orbits, so there's an S1 family for each orbit, and you need to break the symmetry. And that is important. Yes, absolutely. And that is precisely this loop coming up for the BV orbit. Okay, so theorem is that this symplectic cohomology is naturally a BV algebra. So I'm going to...

对。对，那是……好。可以想象用别的类型的模型来做上链复形，但是……对。我会……因为它们……哦，不。请讲。然后只有一个。它们是带参数的轨道，所以每条轨道有一个 S1 族，而你需要打破这个对称性。这很重要。对，绝对重要。而这正好是为 BV 轨道出现的这个圈。好，那么定理是：这个辛上同调自然是一个 BV 代数。所以我要去……

**[01:08:25–01:09:04]** §7 辛上同调的生成元与BV结构 · 定义

> quickly show you an example of how this gives you the mirror to C star and then super quickly try and explain roughly why this is true. Okay, so no, not yet. Oh yes, I haven't defined anything at all. Yeah, yeah. There is a D and there exist operations and so on, yeah.

快速给你展示一个例子，说明这如何给出 C star 的镜像，然后再超快地粗略解释一下为什么这是对的。好，那么不，还不是现在。哦对，我什么都还没定义呢。对，对。有一个 D，并且存在一些运算等等，对。


## §8 C*的镜像对应

**[01:09:23–01:10:13]** §8 C*的镜像对应 · 例

> So here is a Liouville domain whose completion is C star, but it's a domain, it's the compact version with boundary. And now we have, yes, it has two components. Yes, exactly. So in this case, the differential will be zero, and the generators, well, there's generators for the...

所以这里有一个 Liouville 区域，它的完备化是 C star，但它是区域，是带边界的紧版本。现在我们有，对，它有两个连通分支。对，正是如此。所以在这种情况下，微分将是零，而生成元，嗯，有来自……的生成元

**[01:10:13–01:10:48]** §8 C*的镜像对应 · 例

> cohomology of the interior, like I said the differential turns out to be zero in this case, cohomology of the interior, then the Reeb vector field rotates this way around that boundary, that way around the other boundary, so there's one loop that contributes gamma hat, gamma check, there's two loops,

内部上同调，就像我所说，这种情况下微分结果是零，内部上同调，然后 Reeb 向量场绕那个边界这样转，绕另一个边界那样转，所以有一个圈贡献 gamma hat、gamma check，有两个圈，

**[01:10:55–01:11:36]** §8 C*的镜像对应 · 例

> that contributes gamma 2, let's call this gamma 1 hat, gamma 1 check, and so on and so on. Then over here we've got gamma minus 1 hat, gamma minus 1 check. Over here we've got gamma minus 2 hat, gamma minus 2 check. And when we write the correspondence between this and...

它贡献 gamma 2，我们把这里叫做 gamma 1 hat、gamma 1 check，等等等等。然后在这边我们有 gamma minus 1 hat、gamma minus 1 check。在这边我们有 gamma minus 2 hat、gamma minus 2 check。当我们写下这个与……之间的对应时

**[01:11:36–01:13:32]** §8 C*的镜像对应 · 例

> The tangential cohomology of C star, the generators here of cohomology of C star correspond to Z del del Z and the identity. Generators here correspond to Z squared del del Z and Z, Z cubed del del Z and Z squared del del Z, Z to the negative one. Z inverse del del Z and Z to the negative 2 and so on and so on and one can check if I fully define symplectic cohomology so that this statement made sense one can check that the symplectic cohomology of C star is isomorphic via this correspondence I just wrote down with C of Z, Z inverse, del del Z

C* 的 tangential cohomology（切向上同调）：这里 C* 的上同调的生成元对应于 Z del del Z 和恒等元。这里的生成元对应于 Z squared del del Z 和 Z，Z cubed del del Z 和 Z squared del del Z，Z to the negative one。Z inverse del del Z 和 Z to the negative 2，等等等等。而且可以检验——如果我把辛上同调完整地定义出来，使这个陈述有意义的话——可以检验 C* 的辛上同调通过我刚刚写下的这个对应，同构于 C of Z, Z inverse, del del Z。

**[01:13:32–01:14:17]** §8 C*的镜像对应 · 例

> where this one anti-commutes, isomorphic to tangential cohomology of C-star as BV algebras. So we say C-star is mirror to itself because here we have the A model on C-star, here we have the B model on C-star. Usually mirror symmetry switches on the two sides of mirror symmetry. The A model on one side is the B model on the other side. So it makes sense to...

其中这个反对易，作为 BV 代数同构于 C* 的 tangential cohomology。所以我们说 C* 是它自己的镜像，因为这里我们有 C* 上的 A 模型，这里我们有 C* 上的 B 模型。通常镜像对称在镜像对称的两侧之间切换。一侧的 A 模型是另一侧的 B 模型。所以这说得通……

**[01:14:17–01:16:00]** §8 C*的镜像对应 · 例

> So this is one side, this is the other side, they just happen to be the same. There ought to be, but all of the constructions of the BV structure and so on are really kind of done on the homology level. but I would expect that you can make some co-chain level statement about homotopy BV algebras and that it should still be true, yes. But it's harder to construct those kinds of structures. Okay. Alright, and now if you want a fun exercise, you can do the next case. The symplectic cohomology of a pair of pants is isomorphic to the

所以这是一侧，这是另一侧，它们只是碰巧相同。应该存在，但 BV 结构等等所有这些构造，实际上都算是在同调层面上完成的。但我期望你能对同伦 BV 代数做出某种上链层面（co-chain level）的陈述，而且它应该仍然成立，对。但构造那类结构更难。好。好吧，现在如果你想要一个有趣的练习，你可以做下一个情形。裤子曲面（pair of pants）的辛上同调同构于


## §9 裤子与Landau-Ginzburg模型

**[01:16:03–01:17:19]** §9 裤子与Landau-Ginzburg模型 · 例

> tangential cohomology of the Landau-Ginzburg model whose variety is C3 with the function XYZ on it which we showed because this is an affine variety that this is isomorphic to the Jacobian, well I shouldn't really say Jacobian, it's the cohomology of polyvector fields on C3 which is, exactly looks like this, with the differential bracket, Schouten-Nijenhuis bracket, with x, y, z, the function x, y, z. So, something kind of suggestive, I mean, the singular, I mean, so if this function had isolated critical points, this would look like the Jacobian ring of this function, which picks up information about the singularities.

变体是 C3、上面带有函数 XYZ 的 Landau–Ginzburg 模型的 tangential cohomology；我们之前证明过，因为这是一个仿射簇，它同构于 Jacobian，嗯，其实我不该说 Jacobian，它是 C3 上多向量场的上同调，它看起来正好就是这样，微分是括号，Schouten–Nijenhuis 括号，关于 x, y, z，函数 x, y, z。所以有点暗示性，我的意思是，奇异，我是说，如果这个函数有孤立临界点，这看起来就会是这个函数的 Jacobian 环，它捕捉了关于奇点的信息。

**[01:17:19–01:18:09]** §9 裤子与Landau-Ginzburg模型 · 例

> In this case, it doesn't have isolated critical points. It has critical points, the union of the three coordinate lines, the x-axis, the y-axis, and the z-axis. So it looks like three complex lines meeting in a single point. So you can kind of see why these spaces would have something to do with each other. But we'll see more about this example in the future.

在这个情形下，它没有孤立临界点。它有临界点，三条坐标轴线的并，x 轴、y 轴和 z 轴。所以它看起来像三条复直线交于一点。所以你可以大致看出为什么这些空间会彼此有些关系。但这个例子我们以后会看得更多。


## §10 辛上同调的环路空间描述

**[01:18:09–01:18:45]** §10 辛上同调的环路空间描述 · 正文

> Okay, now let me finally tell you a tiny bit about the definition of symplectic cohomology. But I'm not going to come back to it next time because, I mean, it's already been seven lectures and we haven't got on to any categories yet, which is kind of what the main point is of homological mirror symmetry is meant to be about.

好，现在让我最后给你们讲一点点辛上同调的定义。但我下次不会再回到它了，因为，我是说，已经讲了七讲了，我们还没讲到任何范畴，而这大概正是同调镜像对称的要点所在。

**[01:18:46–01:19:58]** §10 辛上同调的环路空间描述 · 正文

> morally, look at the loop space of your manifold M-hat that we're trying to take symplectic cohomology of, the map space of C-infinity maps from S1 into there, into M-hat, in here, yes. On the target, no. Just C-infinity maps from S1 into the target. Oh, okay. Okay. Alright. Okay.

从道德上讲，看我们想取辛上同调的那个流形 M-hat 的环路空间，也就是从 S1 到那里、到 M-hat 的 C-infinity 映射的映射空间，在这里，对。到目标上，不。只要从 S1 到目标的 C-infinity 映射。哦，好。好。好吧。好。

**[01:19:58–01:22:24]** §10 辛上同调的环路空间描述 · 正文

> Sorry, all right. Sorry, okay, yeah, maybe I forgot to check which one is convention, sorry. So this is, okay. So we're taking this action functional on our space of maps from S1 into our manifold, which is the integral of the primitive of our symplectic form plus some perturbing term H.

抱歉，好吧。抱歉，好，对，也许我忘了检查哪一个是约定，抱歉。所以这是，好。所以我们正在从 S1 到我们流形的映射空间上取这个作用量泛函，它是我们的辛形式的原函数的积分加上某个扰动项 H。

**[01:22:24–01:22:55]** §10 辛上同调的环路空间描述 · 正文

> where H depends on S1 and position in the manifold M-hat and H is required to have a certain very nice form out towards infinity in this non-compact thing that we added on to the boundary of our Liouville domain. It's supposed to only be a function of distance out from the boundary where this H

其中 H 依赖于 S1 以及流形 M-hat 中的位置，并且要求 H 在我们在 Liouville 域边界上加上的这个非紧致的东西里、朝无穷远方向具有某种非常好的形式。它应该只是距离边界向外距离的函数，其中这个 H

**[01:23:02–01:24:09]** §10 辛上同调的环路空间描述 · 正文

> So its derivative at zero should be small, should have positive second derivative, and its derivative should go to plus infinity as r goes to plus infinity. Right, this is the important one.

所以它在零处的导数应该是小的，应该具有正二阶导数，并且它的导数当 r 趋于正无穷时应该趋于正无穷。对吧，这个是重要的那个。

**[01:24:15–01:25:50]** §10 辛上同调的环路空间描述 · 正文

> so critical points of this function AH are loops which are one periodic orbits of the Hamiltonian vector field associated to our function H which has this extra S1 parameter which is why I wrote T on both sides and from the way that we set up this function H at infinity. This XH, this Hamiltonian vector field, is going to be some multiple of the Reeb vector field. And then if you have some orbit of the Reeb vector field which had period 7, then that is going to appear as an orbit of this Hamiltonian vector field at the height such that H prime of R equals 7, which is...

所以这个函数 AH 的临界点是环路，它们是与我们函数 H 相关的 Hamiltonian 向量场的 1-周期轨道，我们的函数 H 带有这个额外的 S1 参数，这就是为什么我在两边都写了 T；而由我们在无穷远处设置这个函数 H 的方式，这个 XH，这个 Hamiltonian 向量场，将会是 Reeb 向量场的某个倍数。然后，如果你有 Reeb 向量场的某个轨道，它的周期是 7，那么它就会作为这个 Hamiltonian 向量场的轨道出现，出现在使 H prime of R 等于 7 的那个高度上，这个高度是……

**[01:25:50–01:27:39]** §10 辛上同调的环路空间描述 · 正文

> unique from this this property and then this this final property here means you pick up all possible periods of Reeb orbits okay and then okay so so you get those those kind of periodic orbits coming from you know way out at infinity coming from Reeb orbits you also get things coming from the interior where you kind of require this H be almost like a Morse function and then loops correspond to critical points of that function which is how you get the Morse cohomology of the interior of the manifold. And then finally, so our previous picture of the kinds of objects we were counting to define Gromov-Witten invariants was some kind of

由这个性质是唯一的，然后这里这个最终性质意味着你拾取到 Reeb 轨道的所有可能周期，好；然后，好，于是你得到那些那种来自你懂的、来自很远的无穷远处的周期轨道，来自 Reeb 轨道；你也得到来自内部的东西，其中你有点要求这个 H 几乎是 Morse 函数，然后环路对应于那个函数的临界点，这就是你如何得到流形内部的 Morse 上同调。最后，那么，我们之前用来定义 Gromov–Witten 不变量时所计数的那些对象类的图景是某种

**[01:27:40–01:28:45]** §10 辛上同调的环路空间描述 · 正文

> curve with some marked points on it and those marked points had to lie on some cycles. Now we have our chain complex is not generated by cycles, it's generated by these loops. And these loops are parametrized. They have some marked point on them that, you know, that wasn't there before in the Gromov-Witten theory picture. And these marked points correspond to those framings that we saw in the moduli spaces we used to define the BV operad. So the fact that we're now looking at parameterized loops as generators is the reason why we need these framings and why we get this BV structure. But you'll see that actually the...

带有一些标记点的曲线，并且那些标记点必须位于某些闭链上。现在我们有的链复形不是由闭链生成的，而是由这些环路生成的。而这些环路是参数化的。它们上面有某个标记点，你懂的，那个在 Gromov–Witten 理论的图景里之前并不存在。而这些标记点对应于我们在用于定义 BV operad 的模空间中所看到的那些标架。所以我们现在把参数化的环路看作生成元这一事实，正是为什么我们需要这些标架、以及为什么我们得到这个 BV 结构的原因。但你会看到，实际上这个……


## §11 结语与问答

**[01:28:46–01:29:41]** §11 结语与问答 · 题外

> This stuff about the BV operator being non-zero, that's something that really happens only because we have these big loops. On the small loops coming from the cohomology of the interior, that thing vanishes, like for a compact manifold. Okay, I think that's time. Well, that's the... That's mechanics. It's the action function. Right. I mean, he means string theory.

关于 BV 算子非零的这些东西，那是真正只因为我们有这些大环路才会发生的事情。在来自内部上同调的小环路上，那个东西消失，就像紧流形的情形那样。好，我想时间到了。嗯，那是……那是力学。它是作用量函数。对。我是说，他指的是弦理论。

**[01:29:50–01:30:30]** §11 结语与问答 · 题外

> I'm just wondering if anything is a mathematical construction. Yeah, I don't know if any... I mean, I haven't heard, I haven't seen or heard of any physicists talking about these, like, I mean, as we'll see in the open string picture as well, when we're talking about categories, when we have an open variety, one of the things you want to do is not just kind of look at intersections of things, but look at intersections of things after you, you know, wrap them lots of times around the boundary using this Reeb vector field. And I haven't seen that in physics papers, but, you know, that doesn't mean it's...

我只是想知道有没有什么东西是某种数学构造。对，我不知道有没有……我是说，我没听说过，我没见过也没听说过任何物理学家谈论这些，就像，我是说，正如我们在开弦图景中也会看到的，当我们谈论范畴时，当我们有一个开簇时，你想做的事情之一不只是有点去看一些东西的交，而是去看这些东西在你的使用这个 Reeb 向量场把它们绕边界缠很多圈之后的交。而我在物理论文里没见过那个，但是，你知道，那并不意味着它是……

**[01:30:31–01:31:01]** §11 结语与问答 · 题外

> I can say one more thing, like why this, you know, why a physicist might care, like, okay, if you care about compact Lagrangians in an open symplectic manifold, then the symplectic cohomology is what corresponds to Hochschild cohomology of that category of compact things, even though it kind of looks like compact things have nothing to do with dynamics at the boundary, they tell you about deformations and stuff of compact.

我还能再说一点，就是为什么这个，你知道，为什么物理学家可能会关心，就像，好吧，如果你关心开辛流形中的紧拉格朗日子流形，那么辛上同调就是对应于那类紧对象的范畴的 Hochschild 上同调，尽管看起来紧对象与边界处的动力学没什么关系，它们告诉你紧对象的形变之类的东西。

**[01:31:02–01:32:25]** §11 结语与问答 · 题外

> compact objects. That's right. Because Morse... I mean, it's an infinite dimensional thing, there's no...

紧对象。对。因为 Morse……我是说，这是个无穷维的东西，没有……

**[01:32:41–01:32:50]** §11 结语与问答 · 题外

> There's a little more detail in my notes, but I didn't have time to say it. But they're going online. And there's lots of other references. I'll put references too.

我的笔记里还有更多一些细节，但我没时间讲了。不过它们会放到网上。还有很多其他参考文献。我也会把参考文献放上去。
