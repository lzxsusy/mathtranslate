# BLK-010 · Edward Witten · Gauge Theory, Geometric Langlands, and All That

> PIRSA:18030085，2018-03-22。**B 级（可用待校）**：全程 large-v3 原始转写后逐块校订英文并全译中文；不是逐字听校稿。`EN` 为校订英文（去掉纯口头填充），`中文` 为完整口述中译。时间锚点对应官方录像。

机器可读版本：[BLK-010_en_zh.jsonl](BLK-010_en_zh.jsonl)；连续中文稿：[BLK-010_zh_全译.md](BLK-010_zh_全译.md)。

## B0001 · 00:00:00–00:00:27

**EN.** So, I'll sort of be trying to provide an introduction or an overview of gauge theory and geometric Langlands, but I don't want to give the same talk I would have given a decade ago, so it can't be as systematic as that one would have been. Also, I expect that the audience is highly varied in your points of view and in what you already know about it, so I'll give an overview of sorts, and I hope you'll all get something out of it.

**中文.** 所以，我算是试着为规范理论和几何 Langlands 提供一个导论或概述，但我不想讲一场我十年前会讲的报告，所以它不可能像那时会讲的那样系统。另外，我估计听众的观点各异，对这个主题已有的了解也差别很大，所以我会作一个某种意义上的概述，希望你们每个人都能从中有所收获。

## B0002 · 00:00:27–00:01:15

**EN.** So, the story starts in six dimensions. In six dimensions, for each type of simply laced Lie group, A, D, or E—and here we specify only the Dynkin diagram, not the group—there is a six-dimensional superconformal field theory. Well, the conformal group in six dimensions—

**中文.** 故事从六维开始。在六维中，对每一种单链（simply laced）李群，也就是 A、D 或 E 型——这里我们只指定 Dynkin 图，而不指定群本身——都有一个六维超共形场论。嗯，六维的共形群——

## B0003 · 00:01:15–00:01:49

**EN.** Well, the conformal group in six dimensions would be SO(2,6), which would be the group of conformal motions of six-dimensional Minkowski space. So here we're going to have a supergroup that contains SO(2,6). And it's actually, well, it's sort of an orthosymplectic supergroup, OSp(2,6|4), but I'm going to call it SO(2,6) with a tilde (triality).

**中文.** 嗯，六维的共形群会是 SO(2,6)，也就是六维闵可夫斯基空间的共形运动群。所以这里我们将有一个包含 SO(2,6) 的超群。而它实际上，嗯，算是一种正交辛超群 OSp(2,6|4)，但我要把它称为带 tilde 的 SO(2,6)（三元性）。

## B0004 · 00:01:49–00:02:38

**EN.** And the tilde refers to triality. So SO(2,6) is a version of—as a complex Lie group, it is a form of SO(8); it is a different real form from the group SO(8). You should remember that SO(8) has triality. Here, in the physical realization, it is extremely important that SO(8) has triality. So this is a version of—it might be less unfamiliar if I wrote OSp(8|4). That would be part of an infinite family of orthosymplectic supergroups. But here it is important that you can make a triality transformation on the SO(8) factor.

**中文.** 这里的 tilde 指的是三元性。所以 SO(2,6) 是一个版本——作为复李群，它是 SO(8) 的一种形式；而作为实李群，它是与 SO(8) 不同的实形式。你们应该记得 SO(8) 具有三元性。在这里的物理实现中，SO(8) 具有三元性这一点极其重要。所以这是一个版本——如果我写成 OSp(8|4)，可能就不会那么让人陌生。那会是一个无穷族正交辛超群中的一员。但在这里重要的是，你可以对 SO(8) 因子作三元性变换。

## B0005 · 00:02:38–00:03:10

**EN.** So that the generators become spinors of SO(8). The reason I'm mentioning this triality is simply to help you understand that six dimensions is going to be the maximum for superconformal field theory, because we have to use the last of the exceptional isomorphisms among Lie groups. So this is sort of the end of the line for superconformal field theory, and it's the starting point from which one understands gauge theory and geometric Langlands.

**中文.** 从而使生成元成为 SO(8) 的旋量。我提到三元性，原因很简单，就是帮助你们理解：六维将是超共形场论所能达到的最大维度，因为我们必须用到李群之间最后一个例外同构。所以，这可以说是超共形场论的终点，同时又是理解规范理论与几何 Langlands 的起点。

## B0006 · 00:03:16–00:04:07

**EN.** Okay. So all I've said so far is that the starting point for gauge theory in geometric Langlands is this exotic six-dimensional superconformal field theory. And it has two properties that classically would be incompatible. The first is that if you abelianize it, you get not gauge fields, but gerbes—

**中文.** 好。到目前为止，我所说的就是：几何 Langlands 中规范理论的起点，是这种奇特的六维超共形场论。它有两个在经典上本应不相容的性质。第一，如果你把它阿贝尔化，得到的不是规范场，而是 gerbe——

## B0007 · 00:04:08–00:04:57

**EN.** which means, for physics, that you get two-form connections. You get gauge fields that are two-forms rather than one-forms of the maximal torus. And the second is that if you reduce on a circle, you get gauge fields of G, which is the group of type A, D, or E. So G here is any simple Lie group of type A, D, or E.

**中文.** 这在物理上意味着，你得到的是二形式联络。你得到的是极大环面的二形式规范场，而不是一形式规范场。第二，如果你在一个圆上约化，你得到的是 G 的规范场，其中 G 是 A、D 或 E 型群。所以这里的 G 是任意 A、D 或 E 型单李群。

## B0008 · 00:05:00–00:05:29

**EN.** If you reduce on a circle, you see a nonabelian gauge theory of G. But if you abelianize, then you see instead two-form gauge fields of the maximal torus. What does abelianize mean? For physicists, it means moving on the Coulomb branch. I understand that in the mathematics of geometric Langlands, there is an analogous operation of considering support at a regular semisimple element.

**中文.** 如果你在一个圆上约化，你会看到 G 的非阿贝尔规范理论。但如果你阿贝尔化，你看到的反而是极大环面的二形式规范场。阿贝尔化是什么意思？对物理学家来说，它意味着在库仑分支上移动。据我理解，在几何 Langlands 的数学中，有一个类似的操作，即考虑在正则半单元素处的支撑。

## B0009 · 00:05:29–00:06:10

**EN.** So, assuming that one of those two statements made sense to you: this six-dimensional theory can be abelianized, and when you abelianize it, you see two-form connections rather than ordinary gauge theory. But if instead you reduce on a circle, you get gauge fields of a simple nonabelian Lie group. If you're following me, these two facts should sound hopelessly incompatible, because there are two ways to simplify the theory—either by abelianizing or by 'decategorifying,' reducing one dimension—leading in one case to two-form connections and in the other case to one-form connections of a nonabelian group.

**中文.** 那么，假定那两种说法中有一种对你来说是有意义的：这个六维理论可以阿贝尔化，而当你把它阿贝尔化时，你看到的是二形式联络，而不是普通规范理论。但如果你反过来在一个圆上约化，你得到的是一个非阿贝尔单李群的规范场。如果你跟得上我的思路，这两个事实听起来应当是极度不相容的，因为简化这个理论有两种方式——要么阿贝尔化，要么“去范畴化”（decategorifying），即约化掉一个维度——一种情形导致二形式联络，另一种情形导致非阿贝尔群的一形式联络。

## B0010 · 00:06:11–00:06:33

**EN.** So, as a physicist or mathematician trying to reconcile these facts classically, you'd say that if you didn't simplify it, it must have had two-form fields of the nonabelian group. But that's precisely what doesn't exist classically. So, if you're a physicist, you know that there's no Yang-Mills theory for two-form gauge fields—or at least, if you don't recognize that fact, you should try to convince yourself of it later.

**中文.** 所以，作为一位试图从经典角度调和这些事实的物理学家或数学家，你会说：如果不作简化，它一定从一开始就带有非阿贝尔群的二形式场。但这恰恰是经典上并不存在的东西。所以，如果你是物理学家，你知道对于二形式规范场，并不存在 Yang-Mills 理论——或者至少，如果你还不认识这个事实，之后应该设法说服自己相信它。

## B0011 · 00:06:35–00:07:19

**EN.** And if you're a mathematician, you probably know that H^1 has a nonabelian version that has to do with vector bundles, but H^2 does not have an analogous nonabelian version. But this theory descends from the mists, from the quantum world, in one of two ways in which you can simplify it and understand it better—in a way that, from a classical point of view, would have implied that it started life with what doesn't exist: the nonabelian theory of the gerbe, or two-form gauge field. So that's the underlying mystery, if you like, of the six-dimensional superconformal field theory. And it's that which leads to geometric Langlands, and all kinds of other crazy things.

**中文.** 如果你是数学家，你大概知道 H^1 有非阿贝尔版本，它与向量丛有关，但 H^2 没有类似的非阿贝尔版本。然而，这个理论是从迷雾中、从量子世界里来的；你可以用两种方式之一来简化它、更好地理解它，而这种简化从经典观点来看，会意味着它一开始就带着某种并不存在的东西：gerbe 的非阿贝尔理论，或者说二形式规范场。所以，如果你愿意，这就是六维超共形场论背后根本的谜团。而正是它引向几何 Langlands，以及各种其他疯狂的东西。

## B0012 · 00:07:22–00:08:13

**EN.** So, to continue with point 2, to be more specific: we take our six-manifold to be a five-manifold times a circle of radius r, or circumference 2πr. And then the effective action that we get in five dimensions—well, it's what you'd expect for Yang-Mills theory, where F is the curvature and the action, as usual, is the integral of the square of the curvature—except for one completely crazy fact: instead of the action being proportional to r, as it would be in classical dimensional reduction—

**中文.** 那么，继续第二点，更具体地说：我们取六维流形为一个五维流形乘以一个半径为 r、周长为 2πr 的圆。然后，我们在五维得到的有效作用量——嗯，就是你会预期的 Yang-Mills 理论的作用量，其中 F 是曲率，作用量照例是曲率平方的积分——只除了一件极其疯狂的事实：作用量并不像经典维数约化中那样正比于 r——

## B0013 · 00:08:14–00:08:37

**EN.** where you would integrate over the fiber and get a factor of the volume of the fiber. Here you get a factor of the inverse of the volume of the fiber. Now, the fact that you get the inverse volume is a completely elementary fact that follows from conformal invariance. The six-dimensional theory was conformally invariant. So if we rescale all lengths in six dimensions, we'll leave this effective action invariant.

**中文.** 在那种情况下，你会对纤维积分，得到一个纤维体积因子。而这里，你得到的是纤维体积的倒数因子。得到体积的倒数，这是一个完全初等的事实，它可由共形不变性推出。六维理论是共形不变的。所以，如果我们重新缩放六维中的所有长度，就会使这个有效作用量保持不变。

## B0014 · 00:08:37–00:09:10

**EN.** Rescaling lengths would multiply r by a constant, but it would also multiply the five-dimensional lengths by a constant. And because F squared has dimension four—but we're in five dimensions. Remember, a curvature has a derivative: the connection naturally scales like a derivative, so F scales like a second derivative. So here we in fact have four derivatives but five integrations. So this scales like length, so it has to be multiplied by inverse length.

**中文.** 缩放长度会把 r 乘以一个常数，但也会把五维长度乘以一个常数。因为 F² 的量纲是 4——不过我们在五维中。记住，曲率带有导数：联络自然按导数的方式缩放，所以 F 按二阶导数的方式缩放。所以这里实际上是四个导数，却有五次积分。因此它的缩放行为像长度，必须再乘上一个长度的倒数。

## B0015 · 00:09:12–00:09:30

**EN.** So the scaling of the effective action with inverse length simply follows from six-dimensional conformal invariance, but it also shows that this is not coming from a classical operation of integration over the fiber. It's coming from some kind of quantum duality and going from six to five dimensions.

**中文.** 因此，有效作用量按长度倒数缩放，这一点直接来自六维共形不变性；但它也表明，这并不是通过对纤维作经典积分得来的，而是来自某种从六维到五维的量子对偶。

## B0016 · 00:09:32–00:09:58

**EN.** It's that quantum duality by which what didn't really exist classically—the nonabelian gerbe theory—manages to materialize in five dimensions as a concrete nonabelian gauge theory. Now, there's a variant of step two that I want to briefly mention, which is a twisted reduction on a circle.

**中文.** 正是通过这种量子对偶，经典上并不真正存在的东西——非阿贝尔 gerbe 理论——才得以在五维中显现为一个具体的非阿贝尔规范理论。现在，第二步有一个变体，我想简要提一下，那就是在圆上的扭曲约化。

## B0017 · 00:10:06–00:10:29

**EN.** I'm going to mention it just because I want to explain how Lie groups that are not simply laced come in. So, in six dimensions, we only had an ADE classification. So, what I've described so far will give us gauge theory of ADE groups in five dimensions—gauge theory of simply laced groups.

**中文.** 我提这一点，只是因为我想要解释非单链（non-simply-laced）李群是如何出现的。在六维中，我们只有 ADE 分类。所以，到目前为止所描述的构造，会给我们五维中 ADE 群的规范理论，也就是单链李群的规范理论。

## B0018 · 00:10:29–00:11:21

**EN.** How are we going to get a non-simply-laced group? Well, non-simply-laced groups are related to pairs—I'm not sure what to call them—consisting of a simply laced group G and an automorphism of G; I'm just calling the automorphism star. Well, for example, the group G₂ would be related to Spin(8) and triality. Here you can take an automorphism star whose cube is 1, and G₂ is the fixed-point set of Spin(8) under that operation.

**中文.** 我们怎样得到非单链群呢？嗯，非单链群与一些对有关——我不知道该怎样称呼它们——这些对由单链群 G 和 G 的一个自同构组成；我就把这个自同构称为 star。嗯，例如群 G₂ 会与 Spin(8) 和三元性有关。这里你可以取一个立方为 1 的自同构 star，而 G₂ 就是 Spin(8) 在该操作下的不动点集。

## B0019 · 00:11:21–00:11:46

**EN.** So there are certain pairs consisting of a simply laced group and an automorphism; and for such pairs, this six-dimensional theory actually has an automorphism. And therefore, when you compactify on a circle, there's a twisted compactification.

**中文.** 所以，存在某些由单链群和一个自同构组成的对；对于这样的对，这个六维理论实际上具有一个自同构。因此，当你在一个圆上紧化时，就有一种扭曲紧化。

## B0020 · 00:11:51–00:12:35

**EN.** And when you make the twisted compactification, you get in five dimensions gauge theory not of the H that would classically be associated to the pair consisting of G and the automorphism, but gauge theory of the Langlands–GNO dual group. For example, G₂ is self-dual. So if you want to get G₂ gauge theory in five dimensions, you'd start with D₄ in six dimensions, and on a circle you'd make a twisted compactification by this automorphism of order three.

**中文.** 而当你作扭曲紧化时，你在五维得到的并不是经典上会与 G 和该自同构组成的对相关联的那个 H 的规范理论，而是 Langlands–GNO 对偶群的规范理论。例如，G₂ 是自对偶的。所以，如果你想在五维得到 G₂ 规范理论，你会从六维的 D₄ 出发，然后在一个圆上，用这个三阶自同构作扭曲紧化。

## B0021 · 00:12:41–00:13:30

**EN.** So that's the cast of characters in five dimensions. Those are the basic constructions. Now we want to discuss topological field theories, which I'm going to abbreviate as TQFTs—topological quantum field theories. But the first T is going to be in quotes, because our topological field theories do not truly satisfy all the axioms of topological field theory.

**中文.** 这些就是五维中的登场角色，那些就是基本构造。现在我们要讨论拓扑场论，我要把它缩写为 TQFT，也就是拓扑量子场论。但第一个 T 要加引号，因为我们的这些拓扑场论并不真正满足拓扑场论的全部公理。

## B0022 · 00:13:31–00:13:52

**EN.** They fail because of a lack of compactness. There isn't time to discuss it, and there won't really be time to explain it properly. But none of the pseudo-topological field theories that we construct truly obey all the properties of a topological field theory, because at certain crucial stages, a lack of compactness will cause difficulties.

**中文.** 它们之所以失败，是因为缺乏紧致性。没有时间讨论这一点，也实在不会有时间把它解释清楚。但我们构造的这些伪拓扑场论，没有一个真正满足拓扑场论的全部性质，因为在某些关键阶段，紧致性的缺乏会造成困难。

## B0023 · 00:13:52–00:14:31

**EN.** So, also, we're only going to take a sort of shortcut to a loose explanation of how they're constructed. So, in n dimensions—well—we have this OSp(2,6|4), whose bosonic subgroup has this factor of Sp(4), which is the same as Spin(5), by another one of the exceptional isomorphisms of Lie groups.

**中文.** 此外，我们只打算走个捷径，粗略地说明它们是如何构造的。那么，在 n 维中——嗯——我们有这个 OSp(2,6|4)，它的玻色子群含有 Sp(4) 这个因子；由李群的另一个例外同构，Sp(4) 等同于 Spin(5)。

## B0024 · 00:14:32–00:15:14

**EN.** In dimension n, physicists call this the R-symmetry group. In dimension n, you construct these almost topological field theories by using homomorphisms from Spin(n) to the R-symmetry group, which here is Spin(5). So, such a homomorphism should have some properties, which we won't try to work out today.

**中文.** 在 n 维中，物理学家把这个群称为 R 对称群。在 n 维中，你要利用从 Spin(n) 到 R 对称群的同态来构造这些“几乎拓扑”的场论，而这里的 R 对称群是 Spin(5)。所以，这样的同态应当具有某些性质，我们今天不打算把这些性质推导出来。

## B0025 · 00:15:14–00:16:03

**EN.** But, for example, the trivial one won't be any good. So, in dimension 6, we'd need a homomorphism from Spin(6) to Spin(5). There are no interesting ones. So we're out of luck. In dimension 5, there's one, because now we're taking Spin(5) to Spin(5), and the identity homomorphism works fine. So we have some good fortune there. And there's one construction in dimension 4—

**中文.** 但举例来说，平凡的那个同态是不行的。所以，在六维中，我们需要一个从 Spin(6) 到 Spin(5) 的同态。不存在有意思的同态，所以我们运气不好。在五维中，有一个同态可行，因为现在是从 Spin(5) 到 Spin(5)，恒等同态就很好用。所以我们在那里还有点运气。而在四维有一种构造——

## B0026 · 00:16:03–00:16:39

**EN.** We're trying to map Spin(4) to Spin(5). Well, we have another exceptional isomorphism: Spin(4) is SU(2) × SU(2). Well, first of all, we can do the same thing we did before and embed Spin(4) in Spin(5) in the obvious way, just using the fact that 5 = 4 + 1: Spin(4) is a subgroup of Spin(5). Because this exceptional isomorphism gives us more freedom, there are a couple more things we can do.

**中文.** 我们试着把 Spin(4) 映射到 Spin(5)。嗯，我们有另一个例外同构：Spin(4) 就是 SU(2) × SU(2)。嗯，首先，我们可以做和之前相同的事情，以显而易见的方式把 Spin(4) 嵌入 Spin(5)，只需利用 5 = 4 + 1 这个事实：Spin(4) 是 Spin(5) 的子群。这个例外同构给了我们更多自由度，所以我们还可以做几件别的事情。

## B0027 · 00:16:41–00:17:11

**EN.** And there actually are three choices that lead to almost topological field theories. They are associated, respectively, to geometric Langlands; to what people sometimes call Vafa-Witten theory; and to a version of Seiberg-Witten theory with an adjoint-type multiplet, also sometimes called N = 2*—the theory people call N = 2*.

**中文.** 而实际上有三种选择会通向“几乎拓扑”的场论。它们分别与几何 Langlands、人们有时所称的 Vafa-Witten 理论，以及带伴随型多重态的 Seiberg-Witten 理论的一个版本相关；后者有时也被称为 N = 2*，也就是人们所称的 N = 2* 理论。

## B0028 · 00:17:16–00:17:53

**EN.** So for today, we're interested in the route that leads to geometric Langlands. But the same exceptional isomorphism that enabled two more theories to exist in four dimensions leads to this theory having additional properties. We actually get a one-complex-parameter family of theories, parameterized by what Kapustin and I called psi.

**中文.** 所以今天，我们感兴趣的是通向几何 Langlands 的那条路径。但是，让四维中能够多出另外两种理论的那个例外同构，也使得这个理论具有额外的性质。我们实际上得到一个单复参数族的理论，它由 Kapustin 和我称为 psi 的参数来刻画。

## B0029 · 00:18:02–00:18:53

**EN.** And, turning to geometric Langlands duality: I think I should first say why there is a nontrivial duality. So remember, we went from six dimensions to five dimensions; something concrete materialized out of the mist, but r was in the denominator, telling us that that was a highly nonclassical operation. Now we're going to compactify on a second circle, so we're compactifying on a two-torus, a product of two circles—

**中文.** 接下来是几何 Langlands 对偶。我想我首先应该说一说，为什么存在一个非平凡的对偶。回想一下，我们从六维走到五维；某种具体的东西从迷雾中显现出来，但 r 出现在分母中，告诉我们那是一个高度非经典的操作。现在我们要在第二个圆上紧化，也就是在一个二维环面上紧化——它是两个圆的乘积——

## B0030 · 00:18:53–00:19:27

**EN.** and to make things simple, we could think of it as an orthogonal product of two circles of circumference 2πr and 2πs. So we build it from a rectangle. In a moment, we'll allow a parallelogram, but you could start by compactifying on a rectangle. If you compactify on a rectangle, well, the first compactification was nonclassical and gave us a factor of 1/r. But now that we understand what we're doing, since we have a classical action, the second step will be simply classical integration over the fiber.

**中文.** 为了使事情简单，我们可以把它看成两个正交的圆之积，其周长分别为 2πr 和 2πs。所以我们用矩形来构造它。过一会儿我们将允许平行四边形，但你可以先在矩形上紧化。如果在矩形上紧化，嗯，第一次紧化是非经典的，给了我们一个 1/r 的因子。但现在我们已经明白自己在做什么，因为我们有一个经典作用量，所以第二步将只是对纤维作经典积分。

## B0031 · 00:19:28–00:20:01

**EN.** So now the length will appear in the numerator. So when we reduce to the four-dimensional effective action, we're going to get (s/r) ∫ d^4x tr F^2. But, you see, there was a complete symmetry between s and r microscopically. The combined operation was to compactify on a rectangle whose length in one direction was proportional to s while its length in the other direction was proportional to r.

**中文.** 所以现在，长度会出现在分子中。因此，当我们约化到四维有效作用量时，我们将得到 (s/r) ∫ d^4x tr F^2。但是你看，在微观层面上，s 和 r 之间曾存在完全的对称性。组合起来的操作是在一个矩形上紧化：它在某一个方向上的长度正比于 s，而在另一个方向上的长度正比于 r。

## B0032 · 00:20:00–00:20:23

**EN.** So that joint operation is completely symmetric under interchange of S and R. It was up to us to do it in two stages: the first stage we couldn't understand classically, and the second stage we could understand classically. The first stage gave a factor of 1/R that followed from conformal invariance, and the difficulty of explaining that step classically is the underlying difficulty in understanding geometric Langlands.

**中文.** 所以这一联合操作在交换 S 和 R 下完全对称。把它分作两个阶段来做，是我们自己的选择：第一阶段我们无法从经典上理解，第二阶段则可以从经典上理解。第一阶段给出了因子 1/R，它源于共形不变性；而要从经典上解释这一步的困难，正是理解几何 Langlands 的根本困难。

## B0033 · 00:20:24–00:21:16

**EN.** But the second step was classical and gave us simply a factor of S. So we conclude that the underlying symmetry between S and R—well, I guess I should remind you that in gauge theory you usually write 1 over the coupling constant squared, but you see, what's behaving as the coupling constant is R over S. The underlying symmetry of exchanging S and R means that the four-dimensional theory is invariant under inverting the coupling constant, so this is an operation that exchanges weak and strong coupling.

**中文.** 但第二步是经典的，它只给了我们一个因子 S。于是我们得出结论：S 和 R 之间存在底层对称性——嗯，我想我应该提醒你们，在规范理论中通常写的是耦合常数平方的倒数；但你们看，这里起耦合常数作用的是 R/S。交换 S 和 R 的这种底层对称性意味着，四维理论在把耦合常数取倒数时不变，所以这是一个交换弱耦合与强耦合的操作。

## B0034 · 00:21:16–00:21:47

**EN.** So small e is the semi-classical region, where classical physics is a good approximation and you can understand it. Large e is the opposite: strong coupling, where the dragons live. But this theory will have a symmetry between weak and strong coupling. Now, I've explained it for the case of a parallelogram—sorry, a rectangle—but more generally, we could compactify on a genus-one Riemann surface with any flat metric corresponding to a parallelogram in the plane.

**中文.** 所以 e 小是半经典区域，在那里经典物理是很好的近似，你可以理解它；e 大则是相反的情形：强耦合，巨龙出没的地方。但这个理论将具有交换弱耦合与强耦合的对称性。现在，我是就平行四边形——抱歉，是长方形——的情形解释的；但更一般地，我们可以在一个亏格 1 的 Riemann 面上紧化，其平坦度量对应于平面中的一个平行四边形。

## B0035 · 00:21:49–00:22:19

**EN.** So you could think of it as: you take in the plane a parallelogram with corners 0, 1, τ, and 1 + τ, where τ is any point in the upper half plane. And then the symmetry exchanging S and R becomes τ → −1/τ. But more generally, you would argue that what we have here, fundamentally, is a rank-2 lattice in the plane.

**中文.** 所以你可以这样想：在平面中取一个平行四边形，四个顶点是 0、1、τ 和 1 + τ，其中 τ 是上半平面中的任意一点。于是交换 S 和 R 的对称性变成 τ → −1/τ。但更一般地，你会论证，我们这里从根本上得到的是平面中的一个秩 2 格。

## B0036 · 00:22:21–00:22:48

**EN.** Our genus-one surface is the quotient of the complex plane by the rank-2 lattice generated by 1 and τ. But we could have picked any other basis for the same lattice, and that would have had the effect of τ going to (Aτ + B)/(Cτ + D). And in the gauge theory, τ is then interpreted—if you're a little bit more precise than I've been with the formulas—

**中文.** 我们的亏格 1 曲面是复平面除以由 1 和 τ 生成的秩 2 格所得的商。但我们本来也可以选取同一个格的任意另一组基，其效果是使 τ 变为 (Aτ + B)/(Cτ + D)。而在规范理论中，如果你在公式上比我刚才稍微精确一点，τ 就会被解释为——

## B0037 · 00:22:48–00:23:29

**EN.** The gauge theory has a coupling constant e, which I wrote down but didn't normalize quite carefully. It also has a theta angle that multiplies a second term in the action. And the precise statement about the duality is that the SL(2,Z) symmetry of the genus-one Riemann surface acts on τ as τ → (Aτ + B)/(Cτ + D), where A, B, C, and D are entries of a matrix in SL(2,Z).

**中文.** 规范理论有一个耦合常数 e；我写下了它，但没有很仔细地归一化。它还有一个 θ 角，乘在作用量中的第二项上。关于对偶性的精确陈述是：亏格 1 Riemann 面的 SL(2,Z) 对称性作用在 τ 上，方式为 τ → (Aτ + B)/(Cτ + D)，其中 A、B、C、D 是某个 SL(2,Z) 中矩阵的元素。

## B0038 · 00:23:36–00:24:07

**EN.** So this description is for simply laced Lie groups. Remember that if the Lie group isn't simply laced, then in the first step we made a twist. So in the non-simply-laced case, we don't simply have a Riemann surface of genus one. We have a Riemann surface of genus one with a twist around one cycle, where the twist was by an outer automorphism that's of order 2 or 3.

**中文.** 所以这一描述针对的是单链 李群。记住，如果 李群不是单链的，那么在第一步我们作了一个扭曲。因此在非单链情形，我们并不只是有一个亏格 1 的 Riemann 面；我们有一个亏格 1 的 Riemann 面，它绕着一个循环带有扭曲，而这个扭曲由一个 2 阶或 3 阶的外自同构实现。

## B0039 · 00:24:07–00:24:36

**EN.** For example, if we're doing G2, the outer automorphism was of order 3. So, in the non-simply-laced case, we have a genus-one surface that is endowed with a flat bundle of order 2 or 3. And you could define SL(2,Z), but it will permute the different flat bundles. If you want the symmetry of the particular construction, you have to look at the subgroup of SL(2,Z) that leaves that flat bundle fixed—that obeys a congruence condition, so it leaves that flat bundle fixed.

**中文.** 例如，如果我们讨论的是 G2，外自同构的阶为 3。所以在非单链情形，我们有一个亏格 1 曲面，它带有一个 2 阶或 3 阶的平坦丛。你可以定义 SL(2,Z)，但它会置换不同的平坦丛。如果你想要这个特定构造的对称性，就必须看 SL(2,Z) 中保持那个平坦丛不变的子群——它满足一个同余条件，因此保持那个平坦丛不变。

## B0040 · 00:24:43–00:25:33

**EN.** I'd like to stress that this SL(2,Z) is a symmetry of the complete physical theory, not just of the twisted, almost topological field theory, such as the one that enters geometric Langlands.

**中文.** 我想强调，这个 SL(2,Z) 是整个物理理论的对称性，而不只是进入几何 Langlands 的那种扭曲的、几乎拓扑的场论的对称性。

## B0041 · 00:25:34–00:26:16

**EN.** So what's called classical geometric Langlands is the study of the case where ψ is infinity or zero. They're exchanged—I should say that ψ transforms the same way that τ does, so infinity and zero are exchanged by ψ → −1/ψ. So that's the classical geometric Langlands duality.

**中文.** 所谓的经典几何 Langlands，研究的是 ψ 等于无穷大或零的情形。它们被交换——我应该说明，ψ 的变换方式与 τ 相同，所以无穷大与零通过 ψ → −1/ψ 互换。这就是经典几何 Langlands 对偶。

## B0042 · 00:26:16–00:26:45

**EN.** And people in that field also study what they call quantum geometric Langlands, which corresponds to generic ψ. Well, so far in the discussion, we have compactified to four dimensions. But geometric Langlands is usually defined by further specialization, which is to compactify further on a Riemann surface C.

**中文.** 这个领域的人还研究他们所称的量子几何 Langlands，它对应于一般的 ψ。嗯，到目前为止的讨论中，我们已经紧化到了四维。但几何 Langlands 通常是通过进一步特化来定义的，也就是在一个 Riemann 面 C 上进一步紧化。

## B0043 · 00:26:50–00:27:20

**EN.** So you go from four dimensions: you take your four-manifold to be of the form of a two-manifold times C. And if you think of C as being fixed, then you have a two-dimensional effective theory on M2. Now, in two-dimensional topological field theory, the basic things you consider are boundary conditions.

**中文.** 于是你从四维出发：把你的四维流形取成一个二维流形乘以 C 的形式。如果你把 C 看作固定的，就得到一个位于 M2 上的二维有效理论。现在，在二维拓扑场论中，要考虑的基本对象是边界条件。

## B0044 · 00:27:23–00:28:14

**EN.** Boundary conditions in two dimensions form a category. And geometric Langlands is a statement about the categories of boundary conditions that you get for fixed C at ψ equal to zero or infinity, and, more generally, at generic ψ if you want to study quantum geometric Langlands. Some of the most interesting boundary conditions can be defined universally, independent of C.

**中文.** 二维中的边界条件构成一个范畴。而几何 Langlands 是一个关于边界条件范畴的陈述：固定 C，在 ψ 等于 0 或无穷大时得到这些范畴；如果你想研究量子几何 Langlands，则更一般地，在一般的 ψ 处也会得到相应的范畴。一些最有趣的边界条件可以普适地定义，与 C 无关。

## B0045 · 00:28:15–00:28:44

**EN.** And Davide and I studied such boundary conditions about 10 years ago, and I'd like to tell you a few words about the boundary conditions that are defined universally. But there's one more thing I want to say: remember that in five dimensions, we had one theory.

**中文.** 大约 10 年前，Davide 和我研究过这类边界条件；我想用几句话谈谈那些可以普适地定义的边界条件。不过我还想再说一件事。记得在五维中，我们有一个理论。

## B0046 · 00:28:47–00:29:12

**EN.** In four dimensions, we had a family parameterized by ψ. So, given this, you should ask whether among the four-dimensional theories there is one that actually can be lifted to five dimensions. Well, it's actually almost obvious there must be, because whatever the five-dimensional theory was, if we reduce it on a circle, we'll get some four-dimensional theory.

**中文.** 在四维中，我们有一族由 ψ 参数化的理论。既然如此，你应该问：这些四维理论中是否有一个真的能够提升到五维。嗯，这实际上几乎显而易见：一定存在，因为无论那个五维理论是什么，只要把它在一个圆上约化，我们就会得到某个四维理论。

## B0047 · 00:29:13–00:29:40

**EN.** So it'll have to be either in this family or else in one of the other families that I briefly mentioned. So, actually, ψ = ∞ is the one that descends from five dimensions. That means that among the categories studied in geometric Langlands, the one that naturally lifts to a 2-category—meaning it comes from five dimensions—is the one at ψ = ∞.

**中文.** 所以它要么属于这一族，要么属于我简要提到的其他某一族。实际上，ψ = ∞ 是从五维降下来的那一个。这意味着，在几何 Langlands 所研究的范畴中，能够自然地提升为一个 2-范畴——也就是说，来自五维——的是 ψ = ∞ 处的那个范畴。

## B0048 · 00:29:41–00:30:02

**EN.** And according to, essentially, the analysis by Kapustin and Saulina, that 2-category is a Rozansky–Witten deformed version. And unfortunately, it's very hard to make a brief statement. That's limiting, so maybe I should resist the temptation to try to…

**中文.** 而据基本上由 Kapustin 和 Saulina 所作的分析，那个 2-范畴是一个 Rozansky–Witten 变形版本。遗憾的是，很难作出简短的陈述。这有局限，所以也许我应该抵制尝试这样做的诱惑……

## B0049 · 00:30:02–00:30:25

**EN.** The ψ = ∞ category is a certain category of coherent sheaves. And in general, for complex symplectic manifolds, Kapustin and Saulina described a lift of that to a Z2-graded 2-category. And that is supposed to be the d = 5 lift—the lift to five dimensions—of the ψ = ∞ case of geometric Langlands.

**中文.** ψ = ∞ 的范畴是某个凝聚层范畴。一般地，对于复辛流形，Kapustin 和 Saulina 描述了把它提升为一个 Z2 分次的 2-范畴。这应该就是 d = 5，即几何 Langlands 的 ψ = ∞ 情形向五维的提升。

## B0050 · 00:30:27–00:30:56

**EN.** Anyway, where are we going to go? So we're going to discuss boundary conditions. Question: Are you saying that ψ = ∞ is the only point where this should be possible? Answer: Yes. The only one that comes from a five-dimensional topological theory in the same sense.

**中文.** 总之，我们接下来要讲什么？我们要讨论边界条件。问：你是说 ψ = ∞ 是唯一可能做到这一点的点吗？答：是的。是唯一在同样意义下来自五维拓扑理论的那一个。

## B0051 · 00:30:57–00:31:49

**EN.** So, of course, the physical theory comes from six dimensions. In six dimensions, there wasn't a topological twist. In five dimensions, there was one topological twist, and it descends to ψ = ∞ in four dimensions. I want to tell you about universal boundary conditions, but there's another building block I wanted to tell you about, which is that we should discuss defects. What a defect means in general is that somehow, in D = 6, on some submanifold our theory can be modified in an interesting way that depends on a choice of discrete data on that submanifold and on the codimension of the submanifold.

**中文.** 当然，这个物理理论来自六维。在六维中没有拓扑扭曲。在五维中有一个拓扑扭曲，它下降到四维中的 ψ = ∞。我想谈谈普适边界条件，但我还想告诉你们另一个基本构件，那就是我们应当讨论缺陷。一般说来，缺陷的意思是：在 D = 6 中，我们的理论在某个子流形上可以以某种有趣的方式被修改，而这种修改依赖于在该子流形上对离散数据的选择，也依赖于该子流形的余维。

## B0052 · 00:31:49–00:32:22

**EN.** There are two important classes of defects: there are two-dimensional defects, and there are codimension-2 defects. The two-dimensional defects are labeled by representations of G. And the codimension-2 defects are labeled by, roughly speaking, nilpotent conjugacy classes.

**中文.** 有两类重要的缺陷：二维缺陷和余维 2 缺陷。二维缺陷由 G 的表示来标记。而余维 2 缺陷粗略地说由幂零共轭类来标记。

## B0053 · 00:32:23–00:33:14

**EN.** We'll get to that in a bit. So both of them play an important role in geometric Langlands. Although there won't be time for a proper explanation, I want to at least briefly mention the role that the two-dimensional defects play before getting to boundary conditions, where the codimension-two defects will be important. So, for the two-dimensional defects: they play at least two roles. First of all, our six-manifold was a 2-torus times a 4-manifold. Now, one thing which we can do when we're going to discuss…

**中文.** 我们稍后会谈到这一点。所以这两类缺陷在几何 Langlands 中都起着重要作用。虽然不会有时间作恰当的解释，但我想至少简要提一下二维缺陷所起的作用，然后再讲边界条件，届时余维 2 缺陷将会很重要。那么，对于二维缺陷：它们至少起两种作用。首先，我们的六维流形原先是一个二维环面与一个四维流形的乘积。现在，当我们准备讨论……

## B0054 · 00:33:14–00:33:52

**EN.** …a two-dimensional defect: we have to pick a two-manifold in six dimensions, and there are different choices. One choice is to take a circle inside the 2-torus times a one-manifold—I'll call it M1, inside M4, of course. Now, there are different choices because there are different topologically inequivalent ways to embed a circle in a two-manifold. And, if you remember, the basic electric-magnetic duality exchanged the two directions in the very basic case where the torus is rectangular.

**中文.** ……一个二维缺陷：我们必须在六维中选一个二维子流形，而且有不同选择。一种选择是在二维环面内取一个圆周，再乘以一个一维流形——当然，我把它称为 M4 内的 M1。这里有不同选择，因为把圆周嵌入二维流形有拓扑上不等价的方式。而且，如果你还记得，基本的电磁对偶在环面为长方形的这个最基本情形中交换了环面的两个方向。

## B0055 · 00:33:55–00:34:15

**EN.** That was the case we started with. The most obvious embedded circles are going to be vertical or horizontal. Those will correspond to what are called Wilson and 't Hooft operators in the gauge theory. And remember, the basic duality exchanged the two directions in the torus. So it will exchange Wilson and 't Hooft operators.

**中文.** 那就是我们一开始的情形。最明显的嵌入圆周是竖直的或水平的。它们在规范理论中对应于所谓的 Wilson 线与 't Hooft 线。并且请记住，基本对偶交换了环面的两个方向，所以它会把 Wilson 线与 't Hooft 线互换。

## B0056 · 00:34:18–00:35:07

**EN.** We could make more general SL(2,Z) transformations, and they will map those two options to other options. But these are the basic cases to keep in mind. Then, when we specialize to M4 = M2 × C, we can embed M1 in M2 × C in various ways. But one choice which is important in geometric Langlands is to take a point P in C and simply embed M1 in M2. And since geometric Langlands is concerned with boundaries—categories of boundary conditions—we take M2 to be a Riemann surface with boundary. The discussion is only local along the boundary, so we don't care what the rest of M2 is. All that we care about is that it has…

**中文.** 我们可以作更一般的 SL(2,Z) 变换，它们会把这两种选项映到其他选项。但这些是要记住的基本情形。然后，当我们特化到 M4 = M2 × C 时，我们可以用多种方式把 M1 嵌入 M2 × C。但有一种选择在几何 Langlands 中很重要：取 C 中一点 P，直接把 M1 嵌入 M2。又因为几何 Langlands 关心的是边界——边界条件的范畴——我们取 M2 为带边界的 Riemann 面。讨论只是在边界附近局部地进行，所以我们不关心 M2 的其余部分是什么。我们只关心它具有……

## B0057 · 00:35:07–00:35:51

**EN.** …a boundary that is endowed with some boundary condition, corresponding to an object in the category of boundary conditions. And then we take M1 to be a line parallel to the boundary, living at a point in C which isn't drawn. Well, with M1 being parallel to the boundary, you see that from a topological point of view, you could move M1 up to the boundary; and the boundary with another Wilson line parallel to it—or a 't Hooft line, another line operator parallel to it—is just a composite boundary condition. So in this setup, we get what, to use a language I don't know, is a functor on the category of boundary conditions.

**中文.** ……一条被赋予某个边界条件的边界，该边界条件对应于边界条件范畴中的一个对象。然后我们把 M1 取为一条平行于边界的线，它位于 C 中一个没有画出的点处。由于 M1 平行于边界，你可以看到，从拓扑观点看，可以把 M1 移到边界上；而带有另一条与它平行的 Wilson 线的边界——或者一条 't Hooft 线，即另一个与它平行的线算子——只不过是一个复合边界条件。于是在这个设定中，我们得到的——嗯，用一门我不懂的语言来说——是边界条件范畴上的一个函子。

## B0058 · 00:36:01–00:36:43

**EN.** So the electric and magnetic duality will map the functors on the category of boundary conditions that come from Wilson lines to the corresponding functors that come from the 't Hooft lines. And that leads to what are called the geometric Hecke operators. The Wilson operators are something you can understand classically. The 't Hooft operators, as you might guess from their rather subtle definition in quantum field theory, are more subtle objects; they are the more subtle part of the geometric Langlands correspondence. So the fact that the Wilson operators are mapped to 't Hooft operators is one of the main statements about geometric Langlands. Now, we specialized this construction a lot to get to this story.

**中文.** 因此，电磁对偶会把边界条件范畴上来自 Wilson 线的函子，映到来自 't Hooft 线的相应函子。这就引出了所谓的几何 Hecke 算子。Wilson 线是经典上可以理解的东西。而 't Hooft 线——从它们在量子场论中相当微妙的定义，你或许能猜到——是更微妙的对象；它们是几何 Langlands 对应中更微妙的部分。所以，Wilson 线被映到 't Hooft 线这一事实，是关于几何 Langlands 的主要陈述之一。现在，为了讲到这一步，我们已经把这一构造作了很大程度的特化。

## B0059 · 00:36:44–00:37:05

**EN.** And obviously, there are different ways we could have embedded a two-manifold in T² × M4. But just for fun, I'm going to consider one more option: I could take a point in T² times a two-surface inside M4. I'd better not call it M2, because I've used that name; I'll call it σ.

**中文.** 显然，我们本来可以用不同方式把一个二维流形嵌入 T² × M4。但只是为了好玩，我打算再考虑一种选择：取 T² 中的一个点，乘以 M4 内的一个二维曲面。我最好不要把它叫作 M2，因为我已经用过这个名字了；我就叫它 σ。

## B0060 · 00:37:09–00:37:32

**EN.** And then, in geometric Langlands, we specialize to the case that M4 is M2 × C. And again, there are different sigmas we can use, but I could simply take σ to be M2, again, times a point in C. So that's another thing which we can do with the same codimension-2 defect.

**中文.** 然后，在几何 Langlands 中，我们特化到 M4 = M2 × C 的情形。同样，我们可以使用不同的 σ，但我完全可以简单地取 σ 为 M2 再乘以 C 中的一个点。所以，这是我们可以用同一个余维 2 缺陷做的另一件事。

## B0061 · 00:37:33–00:38:00

**EN.** And if you do that, then, as explored by Gukov and Witten, that leads to the ramification in geometric Langlands—ramification around the point that we picked in C. So I think that's as much as I'll say about two-dimensional defects, but we're left with the codimension-two defects.

**中文.** 如果你那样做，那么，正如 Gukov 和 Witten 所探讨的，这会导致几何 Langlands 中的分歧——在我们于 C 中选定的那个点周围的分歧。所以我想，关于二维缺陷我就讲这么多；但我们还剩下余维 2 缺陷。

## B0062 · 00:38:00–00:38:31

**EN.** What are they good for? To explain what they're good for, I should get to what I promised I was going to discuss: I promised we would discuss some boundary conditions that can be constructed in a universal way, irrespective of the compactification on C. So, in geometric Langlands, you compactify on C and consider the category of boundary conditions when you specialize to M4 = M2 × C.

**中文.** 它们有什么用？为了解释它们有什么用，我应该回到我承诺要讨论的内容：我答应过，我们会讨论一些可以普适地构造、与在 C 上的紧化无关的边界条件。所以，在几何 Langlands 中，你在 C 上紧化，并在特化到 M4 = M2 × C 时考虑边界条件的范畴。

## B0063 · 00:38:32–00:38:52

**EN.** But certainly, any boundary condition you could define for any M4 will also make sense in this situation. So if we want to understand the categories of boundary conditions, we should first understand the ones that are universal in that sense. They don't depend on the choice of C. And a lot of important operations in geometric Langlands have to do with things that are universal in that sense.

**中文.** 但当然，你能为任意 M4 定义的任何边界条件，在这种情形下也同样有意义。所以，如果我们想理解边界条件的范畴，就应当先理解在这个意义下普适的那些。它们不依赖于 C 的选择。而几何 Langlands 中许多重要的操作，都与这种意义下普适的对象有关。

## B0064 · 00:38:52–00:39:44

**EN.** They don't depend on C. So let's just start in six dimensions. Well, knowing nothing about a six-dimensional theory, how would we nevertheless construct a boundary condition in that theory? That might be hard, but if we're willing to reduce on a circle, we can do it. So I don't know what to tell you in d = 6; so we'll make it easier and specialize to M5 × S¹. That's an easier problem. So, knowing nothing about a theory in six dimensions, how would you construct a boundary condition for that theory when specialized to six-manifolds of the form M5 × S¹? That you actually can do.

**中文.** 它们不依赖于 C。那我们就从六维开始。嗯，在对六维理论一无所知的情况下，我们究竟怎样才能在该理论中构造一个边界条件？这可能很难；但如果我们愿意在一个圆上约化，就能做到。所以在 d = 6 中我不知道该怎么告诉你；我们把它简化一下，特化到 M5 × S¹ 的情形。那是一个更容易的问题。那么，在对六维理论一无所知的情况下，当特化到形如 M5 × S¹ 的六维流形时，你如何为该理论构造边界条件？这件事你其实可以做到。

## B0065 · 00:39:44–00:40:34

**EN.** Because a circle is a boundary, you just draw this picture. So near its boundary—near a boundary, M5 looks like some M4 times a half-line, and the picture I've drawn maps to a half-line with the fiber being a circle. So if you take this two-manifold I've drawn and multiply it by M4, take its Cartesian product with M4, first of all, that's a smooth six-manifold, so if you had a six-dimensional theory you don't need any more information to define it

**中文.** 因为圆是一个边界，所以你只要画这张图。所以在它边界附近——在边界附近，M5 看起来像某个 M4 乘以一条半直线，而我画的这张图对应的是一条半直线，其纤维是一个圆。所以，如果你取我画的这个二维流形，把它乘以 M4，取它与 M4 的笛卡尔积，首先，那是一个光滑的六维流形，所以如果你有一个六维理论，你不需要任何更多信息就能定义它

## B0066 · 00:40:34–00:41:01

**EN.** to define the theory on that six-manifold; but secondly, from the point of view of the reduced theory on M5, it looks like a boundary condition, because away from the tip of the cigar we have a circle fibration over a five-manifold, but the reduced five-manifold has a boundary.

**中文.** 以便在那个六维流形上定义这个理论；但其次，从 M5 上约化后的理论的观点来看，它看起来像一个边界条件，因为在雪茄的尖端之外，我们有一个以五维流形为底的圆纤维化，但约化后的五维流形有边界。

## B0067 · 00:41:03–00:41:28

**EN.** So this picture represents a boundary in five dimensions, and it's a boundary that we can construct universally. What I've said was so elementary that I'm terribly sorry if I've confused you. And if I have, I don't know how to straighten it out. I could try to say the same thing again.

**中文.** 所以，这张图表示五维中的一个边界，而且它是一个我们可以普适地构造的边界。我所说的内容如此初等，如果我让你们困惑了，我非常抱歉。如果确实如此，我也不知道该怎么把它讲清楚。我可以试着把同样的事情再讲一遍。

## B0068 · 00:41:45–00:42:36

**EN.** So, M4 × ℝ₊ isn't a manifold, of course. It's a manifold with boundary. It's not—but if there's a hidden circle that you don't know about when you're doing your theory on M5, that means that away from the boundary you have not this interval but the interval times a circle, a cylinder. And while the half-line—while the line can't end smoothly, the cylinder can. So any theory reduced on a circle has a universal boundary condition. Now there are a lot more universal boundary conditions which we can make, because, as I told you, the theory has codimension-two defects; and if you have a theory with a codimension-two defect, then you can make more boundary conditions

**中文.** 所以，M4 × ℝ₊ 当然不是一个流形。它是一个带边流形。它不是——但如果在 M5 上做理论时存在一个你不知道的隐藏的圆，那就意味着在远离边界的地方，你有的不是这个区间，而是区间乘以一个圆，也就是一个圆柱。而半直线——线不能光滑地终止，圆柱却可以。所以，任何在圆上约化的理论都有一个普适边界条件。现在，我们可以造出多得多的普适边界条件，因为正如我告诉过你们的，这个理论有余维二缺陷；而如果一个理论有余维二缺陷，你就可以造出更多的边界条件

## B0069 · 00:42:36–00:42:57

**EN.** in a universal way. Namely, the tip of the cigar is a codimension-two manifold, and by placing your defect at the tip of the cigar without spoiling any symmetries of the problem, you modify the picture. So in any theory with a codimension-two defect—that means, compactified on a circle—you can construct boundary conditions in a universal way.

**中文.** 以普适的方式。也就是说，雪茄的尖端是一个余维二的流形；把你的缺陷放在雪茄的尖端，同时不破坏问题的任何对称性，你就修改了这张图。所以，在任何具有余维二缺陷的理论中——也就是说，当它紧化在一个圆上时——你都可以用普适的方式构造边界条件。

## B0070 · 00:43:01–00:43:32

**EN.** So this theory has got a lot of defects, so there are a lot of universal boundary conditions in five dimensions. I also told you there was a twisted almost topological field theory in five dimensions. But this boundary condition actually does not make sense in that twisted theory. The reason it doesn't is that although this picture made sense in six dimensions, the whole holonomy group no longer has a Spin(5) subgroup, no longer reduces to Spin(5), because the reduction to Spin(5) was because the circle factored off, but now it doesn't factor off.

**中文.** 所以这个理论有很多缺陷，因此在五维中有很多普适边界条件。我还告诉过你们，五维中有一个扭曲的“几乎拓扑”场论。但这个边界条件在那个扭曲理论中实际上没有意义。它没有意义的原因是：尽管这张图在六维中有意义，整个和乐群却不再有 Spin(5) 子群，不再约化到 Spin(5)，因为当初能约化到 Spin(5)，是因为圆分离成了一个独立的因子，但现在它不再分离出来。

## B0071 · 00:43:34–00:44:16

**EN.** So this is, for physicists, a completely sensible boundary condition in the six-dimensional theory, but it doesn't make sense in the five-dimensional topological field theory I told you about. However, we can reduce on another circle. So now—first of all, we'll work on M4 times a product of two circles, which is closer to where geometric Langlands actually is. So we're going to discuss universal boundary conditions in four dimensions. And now, you see, I'll draw this picture: it's a product of two circles, but the first one is the boundary of that cigar.

**中文.** 所以，对物理学家来说，这在六维理论中是一个完全合理的边界条件，但在我跟你们讲过的那五维拓扑场论中，它没有意义。不过，我们可以再在另一个圆上约化。所以现在——首先，我们要在 M4 乘以两个圆的乘积上工作，这更接近几何 Langlands 实际所在的地方。所以我们要讨论四维中的普适边界条件。现在你们看，我来画这张图：它是两个圆的乘积，但第一个圆是那个雪茄的边界。

## B0072 · 00:44:18–00:44:39

**EN.** So this is now a universal construction of boundary conditions in a four-dimensional theory. Again, there might be a defect at the tip of the cigar. And by the way, if there was a twist around the circle, there are defects that match that twist. The twist forces us to have a defect, but there's a family of defects compatible with the twist, so that's how you would get non-simply-laced Lie groups.

**中文.** 所以现在这是一个在四维理论中构造边界条件的普适方案。同样，雪茄的尖端处可能有一个缺陷。顺便说一句，如果绕着圆有一个扭曲，那么就有与那个扭曲相匹配的缺陷。扭曲迫使我们有一个缺陷，但存在一族与扭曲相容的缺陷，所以你就是这样得到非单链李群的。

## B0073 · 00:44:39–00:45:13

**EN.** Anyway, since there was more freedom in constructing twisted topological field theories in four dimensions, this picture is compatible with geometric Langlands at ψ = ∞, assuming that the circle that's the boundary is the first one, the one that we used in descending from the mist.

**中文.** 总之，由于在四维中构造扭曲拓扑场论有更多自由度，这张图在 ψ = ∞ 时与几何 Langlands 相容，前提是作为边界的那个圆是第一个圆，也就是我们在从迷雾中降下来时所用的那一个。

## B0074 · 00:45:17–00:45:39

**EN.** So, therefore, for every defect, we get an object in geometric Langlands that exists universally, independent of C, independent of the Riemann surface C, because we could define it without picking a C. So you can ask, what are these objects in geometric Langlands if we do compactify on a circle—

**中文.** 所以，对于每一个缺陷，我们都得到几何 Langlands 中的一个对象，它普适地存在，与 C 无关，与黎曼曲面 C 无关，因为我们不选取 C 也能定义它。所以你可以问：如果我们紧化在一个圆上，几何 Langlands 中的这些对象是什么——

## B0075 · 00:45:44–00:46:03

**EN.** Sorry, I meant compactifying on a surface C. Well, geometric Langlands, loosely speaking, has to do with homomorphisms from the fundamental group to the dual group. Well, the gauge group here is usually called the dual group. But actually, there's something called Arthur's SL(2).

**中文.** 抱歉，我是说紧化在曲面 C 上。嗯，粗略地说，几何 Langlands 与从基本群到对偶群的同态有关。嗯，这里的规范群通常被称为对偶群。但实际上，还有一个叫做 Arthur 的 SL(2) 的东西。

## B0076 · 00:46:06–00:46:29

**EN.** So, number theorists would say that you have a homomorphism from π1 × SL(2). Unfortunately, I'm telling you one or two sentences about something I know essentially nothing about, just to match with the physics statement here. But there's really a homomorphism from SL(2,R) × π1 to G.

**中文.** 所以，数论学家会说，你有一个从 π1 × SL(2) 到对偶群的同态。很遗憾，我要用一两句话讲一件我基本上完全不懂的事情，只是为了和这里的物理陈述对应起来。但实际上，确实有一个从 SL(2,R) × π1 到 G 的同态。

## B0077 · 00:46:29–00:46:49

**EN.** And if we're going to do something which is universal, independent of C, it'd better map π1(C) to nothing, because we don't know anything about C. So these will be homomorphisms that are trivial in C, but they correspond to homomorphisms from Arthur's SL(2) to the dual group.

**中文.** 而如果我们要做一件普适的、与 C 无关的事情，它最好把 π1(C) 映为平凡，因为我们对 C 一无所知。所以这些同态在 C 上是平凡的，但它们对应于从 Arthur 的 SL(2) 到对偶群的同态。

## B0078 · 00:46:53–00:47:11

**EN.** So all such possible ρ's arise for suitable defects. So the obvious one, which was the case of no defect—in other words, the one I would have told you about had we not known that there are codimension-two defects—we had precisely one universal boundary condition.

**中文.** 所以，所有这类可能的 ρ 都会由合适的缺陷产生。那么，最明显的那一个，也就是没有缺陷的情形——换句话说，如果我们不知道存在余维二缺陷，我本来会讲给你们听的那一个——当时我们恰好只有一个普适边界条件。

## B0079 · 00:47:12–00:47:46

**EN.** That actually corresponds to what's called a principal embedding. So if you don't know the phrase principal embedding, for G = SL(N), it means that the image of SL(2) is irreducible in the N-dimensional representation. So at one extreme, you get the principal embedding, and then there are all kinds of other embeddings, and at the other extreme is ρ = 0.

**中文.** 那实际上对应于所谓的主嵌入。所以，如果你不知道主嵌入这个说法，那么对于 G = SL(N)，它的意思是 SL(2) 的像在 N 维表示中是不可约的。所以在一个极端，你得到主嵌入，然后还有各种各样其他的嵌入，而在另一个极端是 ρ = 0。

## B0080 · 00:47:49–00:48:38

**EN.** So ρ = 0 is actually the most obvious one in the gauge theory. So ρ = 0 corresponds to Dirichlet boundary conditions for gauge fields. And as explained in my work with Davide, following a long chain of physics papers, the other ones have to do with Dirichlet modified by a Nahm pole. The Nahm pole means that some of the scalar fields have a pole—they diverge along the boundary. And the principal embedding, which corresponds to not having a defect, is the case that the Nahm pole is as big as possible. So—

**中文.** 所以 ρ = 0 实际上是规范理论中最明显的一个。所以 ρ = 0 对应于规范场的 Dirichlet 边界条件。而正如在我与 Davide 合作的工作中所解释的——这是经过一长串物理学论文得来的——其余的情形都与经 Nahm 极点修正的 Dirichlet 边界条件有关。Nahm 极点意味着某些标量场有一个极点，它们沿着边界发散。而对应于没有缺陷的主嵌入，是 Nahm 极点尽可能大的情形。所以——

## B0081 · 00:48:38–00:49:27

**EN.** On one side of the duality, these are the basic objects that you can see in a universal way, irrespective of the choice of C. So this corresponded to the Nahm pole with Dirichlet at the bottom. Dirichlet is the case that the Nahm pole is zero. But we could consider the dual boundary conditions, where you take the second circle instead, in the same construction, to be the boundary of the tube.

**中文.** 在对偶的一侧，这些就是你能够以普适的方式看到的基本对象，与 C 的选择无关。所以这对应于底部带有 Dirichlet 边界条件的 Nahm 极点。Dirichlet 是 Nahm 极点为零的情形。但我们可以考虑对偶的边界条件：在同样的构造中，反过来把第二个圆作为管的边界。

## B0082 · 00:49:28–00:50:15

**EN.** So, we sort of worked out what the duals were. So, the regular Nahm pole—the regular Nahm pole corresponds to the principal embedding. So, it's called regular because—well, without getting into too much technicality, given that I have eight more minutes, it's hopeless to give a proper explanation—but the sort of the most generic pole, the maximal pole, turns out to be the dual of Neumann boundary conditions in the gauge theory.

**中文.** 所以，我们算是弄清楚了什么是对偶。那么，正则 Nahm 极点——正则 Nahm 极点对应于主嵌入。它之所以叫正则，是因为——嗯，不陷入太多技术细节的话，鉴于我只剩下八分钟，要给出恰当的解释是没希望的——但那种最一般的极点，也就是最大的极点，结果证明它是在规范理论中 Neumann 边界条件的对偶。

## B0083 · 00:50:15–00:50:37

**EN.** Neumann boundary conditions for gauge fields mean that the gauge field on the boundary is arbitrary. It's not constrained. There is a constraint on its normal derivative. And then all the other fields obey various boundary conditions that are related to what I said by supersymmetry.

**中文.** 规范场的 Neumann 边界条件意味着边界上的规范场是任意的。它不受约束。受约束的是它的法向导数。然后所有其他场服从各种边界条件，这些条件通过超对称性与我所说的内容相联系。

## B0084 · 00:50:39–00:51:29

**EN.** So, Neumann and Dirichlet are the most classical boundary conditions. But here, Neumann is dual to the one that's farthest from being classical. It's the regular Nahm pole. And the others—the following fact is important as background to what Davide will tell you. Unfortunately, I'm not going to have time to give a very useful introduction to what he'll say. When a gauge field obeys Neumann boundary conditions, that means on the boundary it's unconstrained. And therefore, you can introduce on the boundary an arbitrary set of degrees of freedom that interact in some way with that gauge field. So you can more generally imagine Neumann plus any 3d quantum

**中文.** 所以，Neumann 和 Dirichlet 是最经典的边界条件。但在这里，Neumann 的对偶是离经典最远的那个。它就是正则 Nahm 极点。而其他的——下面这个事实很重要，它是理解 Davide 将要告诉你们的内容的背景。很遗憾，我不会有时间对他要讲的内容作一个很有用的介绍。当规范场服从 Neumann 边界条件时，这意味着它在边界上是不受约束的。因此，你可以在边界上引入任意一组自由度，让它们以某种方式与该规范场相互作用。所以更一般地，你可以想象 Neumann 加上任意一个三维量子

## B0085 · 00:51:29–00:51:50

**EN.** field theory with G symmetry. By the way, it's G and not G∨ because we're on the ψ = 0 side of the duality. But here, it's fairly natural to consider not arbitrary quantum field theories, but superconformal field theories with a lot of supersymmetry.

**中文.** 场论，它具有 G 对称性。顺便说一句，是 G 而不是 G∨，因为我们处在对偶的 ψ = 0 一侧。不过在这里，考虑并非任意的量子场论，而是具有大量超对称的超共形场论，是相当自然的。

## B0086 · 00:51:51–00:52:12

**EN.** And these universal constructions I've told you about will lead to that, because they preserve a lot of supersymmetry. So, while the regular Nahm pole corresponds to Neumann, the other ones correspond to Neumann coupled to some superconformal field theory with G symmetry.

**中文.** 而我告诉过你们的这些普适构造会导致这一点，因为它们保持大量的超对称。所以，正则 Nahm 极点对应于 Neumann，而其他那些对应于 Neumann 耦合到某个具有 G 对称性的超共形场论。

## B0087 · 00:52:14–00:52:36

**EN.** And that's true for all of these. Well, Davide and I said what we were able to about these superconformal field theories, but they're hard to study because they have symmetries that aren't visible. And I'll tell you in a second why that's important. So a lot of what Davide has done more recently with various collaborators is to introduce a new method to study these superconformal field theories.

**中文.** 这对所有这些都成立。嗯，Davide 和我已经就这些超共形场论说了我们所能说的，但它们很难研究，因为它们具有不可见的对称性。我一会儿就会告诉你们为什么这很重要。所以 Davide 最近与多位合作者所做工作的很大一部分，是引入一种研究这些超共形场论的新方法。

## B0088 · 00:52:36–00:52:58

**EN.** And although I'd hoped to give a better introduction than I'll be able to, I'm running out of time too much, so I won't say much. But I want to say something that'll make it clear why it's important for geometric Langlands. At the top, we have the regular Nahm pole, and the dual is simple Neumann. As we go down, the Nahm pole becomes simpler, but the superconformal field theory grows.

**中文.** 虽然我本希望能比实际做到的更好地作个介绍，但我时间太不够了，所以不会多讲。不过我想说一点，好让你们清楚为什么这对几何 Langlands 很重要。在最上面，我们有正则 Nahm 极点，它的对偶是单纯的 Neumann。当我们往下走时，Nahm 极点变得越来越简单，但超共形场论变得越来越大。

## B0089 · 00:52:59–00:53:20

**EN.** And at the bottom, on one side, we had Dirichlet. And on the other side, we have Neumann coupled to a theory that Davide and I called T[G]. And T[G] is an extremely interesting theory because it actually is... I hate to throw this assertion out at the very end of a talk.

**中文.** 而在最下面，在一侧，我们曾得到 Dirichlet；在另一侧，我们得到 Neumann 耦合到一个 Davide 和我称为 T[G] 的理论。而 T[G] 是一个极其有趣的理论，因为它实际上是……我真不想在报告的最后时刻抛出这样一个断言。

## B0090 · 00:53:21–00:54:13

**EN.** But T[G] is actually the universal kernel of geometric Langlands. So why does it have that status? Well, Dirichlet can be defined universally, independent of C. But now suppose we do reduce on C; then, from a global point of view, we can twist Dirichlet, because Dirichlet means the gauge fields are required to be zero on the boundary, but that statement is invariant under making a constant gauge transformation on the boundary.

**中文.** 但 T[G] 实际上是几何 Langlands 的普适核。那么，它为什么具有这种地位呢？嗯，Dirichlet 可以普适地定义，与 C 无关。但现在假设我们确实在 C 上约化；那么，从整体的观点看，我们可以扭曲 Dirichlet，因为 Dirichlet 意味着规范场在边界上被要求为零，而这一陈述在边界上作常数规范变换之下是不变的。

## B0091 · 00:54:13–00:55:04

**EN.** So Dirichlet boundary conditions of a G∨ gauge theory have G∨ as a group of global symmetries. That's what you would say in four dimensions. But now when you compactify on a—for example, on a Riemann surface, but really, if you compactify on anything—when you have global symmetries, you can make twists in going around noncontractible loops by elements of the global symmetry group. So because Dirichlet has G∨ as a group of global symmetries, when you compactify further, you can make boundary conditions that are simply Dirichlet locally, but globally are modified by twisting by an element of the automorphism group.

**中文.** 所以，G∨ 规范理论的 Dirichlet 边界条件以 G∨ 作为整体对称性群。这是你在四维中会说的。但现在，当你在——比方说，在一个黎曼曲面上紧化时，但说真的，如果你在任意东西上紧化，只要你有整体对称性，你就可以在绕过不可缩的圈时用整体对称群的元素来作扭曲。所以，因为 Dirichlet 以 G∨ 作为整体对称性群，当你进一步紧化时，你可以构造出这样的边界条件：它们在局部就是 Dirichlet，但在整体上被某个自同构群的元素作扭曲所修正。

## B0092 · 00:55:10–00:55:57

**EN.** So, to reflect this fact, T[G] actually has G × G∨ global symmetry. So, the fact is, my description is Neumann coupled to something; the something has to have G symmetry in general just so that you can couple it to gauge fields with Neumann boundary conditions. But if it's dual to Dirichlet—Dirichlet has G∨ as a group of global symmetries—so in that special case the something will have G × G∨ symmetry. And T[G] not only has G × G∨ symmetry, but, at least in the simple A case, it even has an automorphism that exchanges the two.

**中文.** 所以，为了反映这个事实，T[G] 实际上具有 G × G∨ 整体对称性。所以，事实是，我的描述是 Neumann 耦合到某个东西；这个“某个东西”一般必须具有 G 对称性，仅仅是为了让你能把它耦合到带有 Neumann 边界条件的规范场。但如果它是 Dirichlet 的对偶——Dirichlet 具有 G∨ 作为整体对称性群——那么在那个特殊情形中，这个“某个东西”将具有 G × G∨ 对称性。而 T[G] 不仅具有 G × G∨ 对称性，而且，至少在 A 型单群的情形中，它甚至有一个交换这两者的自同构。

## B0093 · 00:55:58–00:56:26

**EN.** That's an automorphism that exchanges the Higgs and Coulomb branches. So, if you understood T[G], you would calculate the dual to any G∨ local system simply by taking Neumann coupled to T[G], twisting it by a G∨ flat bundle, and that would be the answer—possibly a slightly abstract-sounding answer.

**中文.** 那是一个交换Higgs 分支与库仑分支的自同构。所以，如果你理解了 T[G]，你就可以计算任何 G∨ 局部系统的对偶：只需取 Neumann 耦合到 T[G]，再用一个 G∨ 平坦丛把它扭曲，那就是答案——也许是一个听起来有点抽象的答案。

## B0094 · 00:56:26–00:56:50

**EN.** But what Davide has been doing is putting that in a more concrete form. Now, the difficulty in understanding it is that although T[G] has G × G∨ symmetry, that fact is difficult to see explicitly. So in our paper, we saw G × (the maximal torus of G∨) inside G × G∨.

**中文.** 但 Davide 一直在做的是把这一点以更具体的形式呈现出来。现在，理解它的困难在于：尽管 T[G] 具有 G × G∨ 对称性，但这一事实很难明确地看出来。所以在我们的论文中，我们看到的是位于 G × G∨ 之中的对称性 G ×（G∨ 的极大环面）。

## B0095 · 00:56:51–00:57:29

**EN.** And by symmetry, we also could have seen T × G∨. So since the symmetry that was manifest was only G × T∨, with such a description we would have been able to describe the dual of a local system of the dual group whose structure group was actually abelian. But you need better methods to have hope to use this method to describe the dual of a nonabelian local system of G∨. And Davide's work is at least some steps in the direction of being able to do that. There's another word I want to say, but maybe I'll stop right now for questions.

**中文.** 而由对称性，我们本来也可以看到 T × G∨。所以，既然当时显见的对称性只有 G × T∨，用这样的描述，我们本来能够描述对偶群的一个局部系统的对偶，只要它的结构群实际上是阿贝尔的。但你需要更好的方法，才有希望用这种方法来描述 G∨ 的一个非阿贝尔局部系统的对偶。而 Davide 的工作至少是朝着能够做到这一点迈出的一些步伐。还有一句话我想说，但也许我现在就停下来，回答问题。

## B0096 · 00:57:38–00:58:29

**EN.** Well, it's actually a special case of the theory you're studying. So, for example, T[SU(2)]: you take U(1) with two hypermultiplets of charge 1. So because there are two of them, there's an SU(2) or SL(2) symmetry of the Higgs branch; and because the gauge group is U(1), there's a U(1) symmetry in the Coulomb branch.

**中文.** 嗯，它实际上是你们正在研究的理论的一个特例。所以，举例来说，T[SU(2)]：你取 U(1) 规范群和两个电荷为 1 的超多重态。那么因为有两个这样的超多重态，Higgs 分支有一个 SU(2) 或 SL(2) 对称性；又因为规范群是 U(1)，库仑分支有一个 U(1) 对称性。

## B0097 · 00:58:29–00:59:12

**EN.** But at the origin of the Coulomb branch there's a singularity, and the singularity is an A₁ singularity, and the A₁ singularity actually has SU(2) symmetry. So for the case of T[SU(2)], there's an easy U(1) dual × SU(2) global symmetry, but in the infrared it's enhanced to SU(2) dual × SU(2) because of the nature of the singularity of the Coulomb branch—or at least that's how you would see it, or part of it, mathematically in your work. Any other questions?

**中文.** 但在库仑分支的原点有一个奇点，这个奇点是 A₁ 奇点，而 A₁ 奇点实际上具有 SU(2) 对称性。所以对于 T[SU(2)] 的情形，有一个容易看到的 U(1) 对偶 × SU(2) 整体对称性，但在红外它增强为 SU(2) 对偶 × SU(2)，原因是库仑分支奇点的性质——或者至少在你的工作中，从数学上你会这样来看待它，或者看待其中的一部分。还有别的问题吗？

## B0098 · 00:59:14–00:59:42

**EN.** Can you make some kind of sense of the statement that you would use in the ... [question partly unintelligible; ASR: “worst-involved chiral-logical sequence”]?

**中文.** 你能否对你在……〔提问者的这部分原话听不清；ASR 近似转写为 “worst-involved chiral-logical sequence”〕中所用的那个陈述，作出某种理解？

## B0099 · 00:59:43–01:00:06

**EN.** So I emphasized that a special case of what I was saying is that anything with G symmetry can live on a boundary of a G gauge theory. But likewise, anything with G∨ global symmetry can live on a boundary. So we work on C × M2, but we divide M2 into two halves.

**中文.** 所以我强调过，我所说的话有一个特例：任何具有 G 对称性的理论都可以住在一个 G 规范理论的边界上。但同样，任何具有 G∨ 整体对称性的理论也可以住在一个边界上。所以我们工作在 C × M2 上，但我们把 M2 分成两半。

## B0100 · 01:00:10–01:00:31

**EN.** There's M1 inside M2. We're going to do G gauge theory on one side and G∨ gauge theory on the other side. So here the gauge group is G; here it's G∨. And to complete the picture along the defect, we need a theory with G×G∨ global symmetry. The theory with that property is T[G].

**中文.** 在 M2 里面有 M1。我们要在一侧做 G 规范理论，在另一侧做 G∨ 规范理论。所以这里的规范群是 G，那里的是 G∨。而为了沿缺陷把整幅图像补全，我们需要一个具有 G×G∨ 整体对称性的理论。具有这一性质的理论就是 T[G]。

## B0101 · 01:00:32–01:00:54

**EN.** So here lives T[G], coupled to G on one side and G∨ on the other side. This is a symmetrical description, but if you like, if you want to concretely see the map from a G∨ boundary condition to a G boundary condition, you end the picture over here with any G∨ boundary condition.

**中文.** 所以，这里住着 T[G]，它一侧与 G 耦合，另一侧与 G∨ 耦合。这是一种对称的描述；不过，如果你愿意，如果你想具体地看到从 G∨ 边界条件到 G 边界条件的映射，你可以在这一边用任意一个 G∨ 边界条件来把图像收尾。

## B0102 · 01:00:54–01:01:28

**EN.** And as I said earlier, the microscopic details are different, but the logic is the same as when we were discussing line operators in the effective two-dimensional theory. Here we have a line defect that we move up to the boundary; this gives an effective boundary condition in the G-theory. So the functor from the category of G∨ boundary conditions to the category of G boundary conditions is provided by T[G]. Of course, the picture was symmetrical.

**中文.** 正如我先前所说，微观细节不同，但逻辑与我们在有效二维理论中讨论线算子时相同。这里我们有一个线缺陷，把它移到边界上，就会给出 G 理论中的一个有效边界条件。所以，从 G∨ 边界条件范畴到 G 边界条件范畴的函子，是由 T[G] 提供的。当然，这幅图像是对称的。

## B0103 · 01:01:28–01:01:54

**EN.** If we read it backwards, we would have gotten the functor in the opposite direction. Any other questions? Maybe, but I don't know. Could there be a discussion session where...? Because I have too many to ask. There will be discussion sections. There is something else I'd wanted to explain a little bit.

**中文.** 如果我们把它倒过来读，就会得到相反方向的函子。还有别的问题吗？也许有，不过我不知道。会不会有讨论环节，可以……？因为我想问的问题太多了。会有讨论环节的。还有另外一件事，我本来也想稍微解释一下。

## B0104 · 01:01:55–01:02:32

**EN.** I'll stop if there's another question. There's something else I'd wanted to explain a little bit, but it's hopeless, even in five minutes. Is there a discussion session now? Well, I don't want to be responsible for people missing their refreshments. I think I'll have the discipline to say only a word or two.

**中文.** 如果还有别的问题，我就停下来。还有一件事，我本来也想稍微解释一下，但没希望了，就算有五分钟也不行。现在有讨论环节吗？嗯，我可不想为让大家错过茶点承担责任。我想我会有这份自制力，只说一两句。

## B0105 · 01:02:33–01:02:51

**EN.** So there are these... Okay. When I was working on geometric Langlands, which was mostly 10 to 12 years ago, there was something I was not able to adequately understand. So in mathematical work, it's important that certain things are described in terms of two-dimensional chiral algebras.

**中文.** 所以有这些……好吧。当年我研究几何 Langlands 的时候——那主要是在 10 到 12 年前——有一件事我未能充分理解。所以在数学工作中，有一点很重要：某些东西要用二维手征代数来描述。

## B0106 · 01:02:52–01:03:13

**EN.** And that was not at all clear in any of the papers that Anton Kapustin, Sergei Gukov, and I wrote at the time, and it was just beginning to become clear when I was working with Davide. But Davide understood it much more deeply later. So why do two-dimensional chiral algebras enter in the story?

**中文.** 当时我与 Anton Kapustin、Sergei Gukov 所写的任何一篇论文中，这一点都完全不清楚；而在我与 Davide 合作时，它才刚刚开始变得清楚。但 Davide 后来对它的理解要深刻得多。那么，二维手征代数为什么会进入这个故事呢？

## B0107 · 01:03:13–01:04:04

**EN.** So I've described universal boundary conditions on a four-dimensional theory, but you could try to divide the boundary into pieces and produce interfaces between those boundary conditions. So we could look at corners where, for example, we could put the original here. Well, it takes more than I'm telling you to make sense of this picture, but you could look at the four-dimensional theory on a four-manifold with a corner, where you put one boundary condition here and another boundary condition here. Well, what's turned out is that in that situation you very frequently find that there's a chiral algebra that lives at the corner—the two-dimensional chiral algebra.

**中文.** 所以，我已经描述了四维理论上的普适边界条件；但你可以试着把边界分成若干块，并在这些边界条件之间构造界面。这样我们就可以考察角——比如，我们可以把原来的那个放在这里。嗯，要理解这幅图像，光靠我告诉你们的这些还不够；但你可以考察一个带角的四维流形上的四维理论，在这里放一种边界条件，在那里放另一种边界条件。嗯，结果表明，在这种情况下，你会非常频繁地发现有一个手征代数住在角上——也就是那个二维手征代数。

## B0108 · 01:04:04–01:04:25

**EN.** Remember, in four dimensions the corner is going to be two-dimensional. So this is a natural way that chiral algebras arise in this story. I can't promise it explains everything, but it explains much more than was understood previously, certainly. Now, apart from lacking time, I can't really offer much of an introduction to Davide's work because I don't know it very well.

**中文.** 记住，在四维中，角将会是二维的。所以，这就是手征代数在这个故事中自然出现的一种方式。我不能保证它解释了一切，但它解释的确实比先前所理解的多得多。现在，除了时间不够之外，我也实在无法对 Davide 的工作作多少介绍，因为我对它了解得并不很清楚。

## B0109 · 01:04:25–01:04:50

**EN.** But if I'd had more time, I at least would have told you about what I did. So... Really, I will have the discipline not to try to explain this now. But there is a story that has to do with the Jones polynomial, Khovanov homology, and quantum groups, and how all that stuff will come into this story.

**中文.** 但假如我有更多时间，我至少会告诉你们我所做的工作。所以……说真的，我会克制自己，现在不去尝试解释这个。不过有一个故事，涉及 Jones 多项式、Khovanov 同调、量子群，以及所有这些东西将如何进入这个故事。

## B0110 · 01:04:51–01:05:09

**EN.** And if you make the connection of all those things with what I've been telling you today, you end up learning that you'd better have chiral algebras living at corners. So, disciplining myself to not spoil your refreshments. That's the best I'll be able to say right now. Thank you.

**中文.** 而如果你把所有这些同我今天一直在告诉你们的内容联系起来，你最终会认识到，你最好还是让手征代数住在角上。所以，我要克制自己，别耽误你们享用茶点。现在我能说的最多也就是这些了。谢谢。

