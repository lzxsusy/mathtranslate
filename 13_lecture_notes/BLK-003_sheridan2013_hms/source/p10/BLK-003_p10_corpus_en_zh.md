# Nick Sheridan, IAS 2013, Lectures on Homological Mirror Symmetry · 第 10 讲（10/11）— 英中对照

英文＝转写纠错稿，中文＝对照本专栏 HMS 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。
本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。


## §1 开场与课程安排

**[00:00:15–00:00:55]** §1 开场与课程安排 · 题外

> Yes, 11. Yes, so I guess this is the second last for this semester because I'm away next week, you're away the week after, and then I'm away the week after, and then there's one, and then I'm away the week after that, so I guess we only have two. In three weeks. Yes, I guess...

对，11。对，所以我想这是这一学期倒数第二次，因为我下周不在，你下下周不在，然后我再下周不在，然后还有一次，然后我再下一周不在，所以我想我们只有两次了。三周内。对，我想……


## §2 A∞ 态射与拟等价

**[00:00:55–00:03:01]** §2 A∞ 态射与拟等价 · 正文

> I only have today and the next one, so today I'm going to talk about getting closed string out of open string. Next time, I guess I'll talk about the derived category and some simple examples of homological mirror symmetry. Right, okay. Okay, so today, closed open maps. So first I want to say what this notion of equivalence between A-infinity algebras or categories that I didn't make explicit last time, what that actually is. So if we've got A-infinity algebras, A and B, then an A-infinity morphism is a collection of maps from A tensor S to B for all S greater than or equal to 1, satisfying this equation.

我只有今天和下一次，所以今天我要讲从开弦得到闭弦。下次，我想我会讲导出范畴以及同调镜像对称的一些简单例子。对，好。好，那么今天，闭-开映射。那么首先我想说，我上次没有明确讲过的 A-infinity 代数或范畴之间的等价这个概念，它到底是什么。所以如果我有 A-infinity 代数 A 和 B，那么 A-infinity 态射就是一族从 A tensor S 到 B 的映射，对所有 S 大于等于 1，满足这个方程。

**[00:03:28–00:04:35]** §2 A∞ 态射与拟等价 · 正文

> So the sum over all ways of inserting a mu, this is a mu A, inside an F, F is our part of the morphism, and that's equal to the sum over all ways of putting Fs everywhere inside a mu B, and there are no signs on that side. Okay, in particular...

所以对所有把一个 mu——这是 mu A——插入到一个 F 里面的方式求和，F 是我们态射的一部分，这等于把所有 F 放进一个 mu B 里面的所有方式求和，而且那一边没有符号。好，特别地……

**[00:04:44–00:06:11]** §2 A∞ 态射与拟等价 · 正文

> We have this equation for F1, which means we have a well-defined, we have a chain map from cohomology of A to cohomology of B. I should say the degree of these maps is 1 minus S. So that's the first part of this equation for S equals 1 in that equation. S equals 2 in that equation gives us this.

我们有关于 F1 的这个方程，这意味着我们有一个良定义的、我们有一个从 A 的上同调到 B 的上同调的链映射。我应该说这些映射的次数是 1 减 S。所以这是那个方程中 S 等于 1 的第一部分。那个方程中 S 等于 2 就给我们这个。

**[00:06:11–00:07:44]** §2 A∞ 态射与拟等价 · 正文

> which implies that F1 is an algebra homomorphism. So from our A-infinity structure, we remember one part of the data we get from it is that the cohomology of the differential mu1 is an associative algebra, but that's not everything. and an A-infinity morphism is a souped-up version of an algebra homomorphism but it keeps track of all these higher associativities. There exists a notion of composition of A-infinity morphisms and if this cohomology level map is an isomorphism

这蕴含 F1 是一个代数同态。所以从我们的 A-infinity 结构，我们记得从中得到的一部分数据是，微分 mu1 的上同调是一个结合代数，但这并不是全部。而 A-infinity 态射是代数同态的一个加强版本，但它追踪所有这些更高阶的结合性。存在 A-infinity 态射的复合这个概念，并且如果这个上同调层面的映射是同构

**[00:07:51–00:08:44]** §2 A∞ 态射与拟等价 · 正文

> we call F a quasi-isomorphism and this is the correct notion of equivalence between A-infinity algebras we always want to determine them up to quasi-isomorphism so basically using exactly the same formulae we define the notion of an A-infinity functor

我们称 F 为拟同构，而这是 A-infinity 代数之间等价的正确概念，我们总是想要在拟同构的意义下确定它们，所以基本上使用完全相同的公式，我们定义 A-infinity 函子的概念

**[00:08:50–00:10:29]** §2 A∞ 态射与拟等价 · 正文

> between A infinity categories, and if the cohomology level functor F1 is an equivalence of categories, we call F a quasi-equivalence. Okay, one of the, just an aside, one of the nice things about A infinity morphisms and A infinity A-infinity quasi-isomorphisms and A-infinity quasi-equivalences is that they can always be inverted up to homotopy. So this makes the theory of these things very convenient because we don't have any of this kind of formally inverting quasi-isomorphisms that makes working with...

在 A infinity 范畴之间，并且如果上同调层面的函子 F1 是范畴的等价，我们称 F 为拟等价。好，其中一个——顺便说一句——A infinity 态射以及 A infinity A-infinity 拟同构和 A-infinity 拟等价的一个好处是，它们总是可以在同伦意义下取逆。所以这使这些东西的理论非常方便，因为我们没有任何这种形式上把拟同构取逆的做法，那会让处理……变得……


## §3 Fukaya 范畴与 DG 增强

**[00:10:29–00:13:09]** §3 Fukaya 范畴与 DG 增强 · 正文

> derived categories sometimes difficult when in the A-infinity world this is more convenient. So last time we introduced the Fukaya category of a symplectic manifold M under certain assumptions. It's an A-infinity category and at least for the versions that that make sense to talk about the it is independent of all choices made in its construction up to this notion of A-infinity quasi-equivalence. So that's the sense in which it's independent of choices. Indeed, we work with a, when we, in algebraic geometry, we don't work with a triangulated category, we work with a DG enhancement of it.

导出范畴有时很困难，而在 A-infinity 世界里这更方便。所以上次我们在某些假设下引入了辛流形 M 的 Fukaya 范畴。它是一个 A-infinity 范畴，而且至少对于那些讲得通的版本，它在构造中所做的所有选择的意义下，在 A-infinity 拟等价这个意义下是独立的。所以这就是它独立于选择的意义。事实上，我们处理一个，当我们，在代数几何中，我们不是处理一个三角范畴，而是处理它的一个 DG 加强。

**[00:13:10–00:13:42]** §3 Fukaya 范畴与 DG 增强 · 正文

> So a particular example of an A-infinity category is one that only has mu1 and mu2, and that's a DG category by definition. And there are many ways of cooking up a DG category underlying your category of coherent sheaves, and working with those DG categories indeed has much nicer properties, which we'll talk about in the next lecture.

那么，A-infinity 范畴的一个特例是只有 mu1 和 mu2 的范畴，按定义这就是一个 DG 范畴。而且，构造你的凝聚层范畴底下的 DG 范畴有很多种方式，跟这些 DG 范畴打交道确实有更好的性质，我们下一讲会谈到这个。


## §4 Hochschild 上同调与 Morita 不变性

**[00:13:42–00:14:42]** §4 Hochschild 上同调与 Morita 不变性 · 正文

> It's the right thing to work with for mirror symmetry. When we set up an equivalence between the Fukaya category and the category of coherent sheaves, it will be an A-infinity quasi-equivalence in this sense, where on the category of coherent sheaves we're working with the DG structure underlying it. Yes, that's the idea. I mean, we'll replace everything by an injective resolution. Exactly. So we defined the Hochschild cohomology.

对镜像对称来说，这才是正确的处理对象。当我们建立 Fukaya 范畴与凝聚层范畴之间的等价时，它将是在这个意义下的 A-infinity 准等价，其中在凝聚层范畴那边，我们处理的是它底下的 DG 结构。对，就是这个想法。我是说，我们会把一切换成一个内射分解。完全正确。那么我们定义了 Hochschild 上同调。

**[00:14:43–00:15:24]** §4 Hochschild 上同调与 Morita 不变性 · 正文

> of an A-infinity category C. It is the cohomology of the Hochschild co-chain complex with the differential that is Gerstenhaber bracket by the structure maps mu regarded as an element of the Hochschild co-chain complex. This was how we defined what it means to be an A-infinity category was mu is an element of the Hochschild co-chain complex.

A-infinity 范畴 C 的 Hochschild 上同调。它是 Hochschild 上链复形的上同调，微分是对结构映射 mu 作 Gerstenhaber 括号，其中 mu 视为 Hochschild 上链复形的一个元素。这就是我们定义 A-infinity 范畴含义的方式——也就是 mu 是 Hochschild 上链复形的一个元素。

**[00:15:26–00:17:07]** §4 Hochschild 上同调与 Morita 不变性 · 正文

> it's naturally a Gerstenhaber algebra and it's a theorem which can refer to as Morita invariance suggests there's a more general version of the theorem but the version we'll be concerned with is if C and D are quasi-equivalent A-infinity categories then they have isomorphic Hochschild cohomologies but note

它自然地是一个 Gerstenhaber 代数，而且有一个可以称为 Morita 不变性的定理——它暗示这个定理有更一般的版本，但我们将关心的版本是：如果 C 和 D 是准等价的 A-infinity 范畴，那么它们的 Hochschild 上同调同构，但要注意

**[00:17:11–00:17:44]** §4 Hochschild 上同调与 Morita 不变性 · 正文

> But it's not true that, for example, if you replace your A-infinity category C by its cohomology category, so that's a perfectly good A-infinity category, it just only has mu2 in it, it doesn't have any other A-infinity operations. And that one is, the cohomology category of this one is, by definition, the same as the cohomology category of that one.

但并不是说，例如，如果你把你的 A-infinity 范畴 C 换成它的上同调范畴——那是一个完全没问题的 A-infinity 范畴，它里面只有 mu2，没有任何其他的 A-infinity 运算。而那个范畴的，这个范畴的上同调范畴，按定义与那个范畴的上同调范畴相同。

**[00:17:44–00:20:25]** §4 Hochschild 上同调与 Morita 不变性 · 正文

> but their Hochschild cohomologies are not the same. So it's very important that you take this A-infinity version. That is the right one to work with. So that's the last example I'm going to do. But yes, there is. So there is a natural homomorphism of Gerstenhaber algebras from the quantum cohomology or if M is non-compact then the symplectic cohomology and this is called the closed open string map for obvious reasons so here we have our closed string invariants that I so belabored these are the quantum cohomology or the symplectic cohomology here this Fukaya category is what we

但它们的 Hochschild 上同调并不相同。所以采用这个 A-infinity 版本非常重要。那才是正确的处理对象。那么这就是我要讲的最后一个例子。不过，是的，确实有。所以有一个 Gerstenhaber 代数的自然同态，从量子上同调出发，或者如果 M 是非紧的，那么从辛上同调出发，这被称为闭-开弦映射，原因很显然。那么这里我们有我如此大费周章讲过的闭弦不变量，也就是量子上同调，或者辛上同调，这里的 Fukaya 范畴就是我们


## §5 闭-开弦映射的动机与预期

**[00:20:25–00:21:31]** §5 闭-开弦映射的动机与预期 · 正文

> called the open string invariants. And this is how you relate the two. There's a map from the closed string invariants to Hochschild cohomology of the open string invariants. And this has a bunch of useful properties. So I'm going to summarize a bit of philosophy about it before explaining the definition. It's expected to be an isomorphism for nice M.

所谓开弦不变量。这就是把两者联系起来的方式。有一个从闭弦不变量到开弦不变量的 Hochschild 上同调的映射。它有一堆有用的性质。所以在解释定义之前，我先概述一点关于它的哲学。对于性质好的 M，这预期是一个同构。

**[00:21:35–00:22:49]** §5 闭-开弦映射的动机与预期 · 正文

> No, for Weinstein manifolds, this should be, for Weinstein manifolds, symplectic cohomology to Hochschild cohomology of the wrapped Fukaya category, if Bourgeois, Ekholm, Mandela, Eliashberg's work, you know, is brought to completion and brought into this, the appropriate framework, then this will be true for Weinstein manifolds. For compact M, There are criteria which guarantee this is an isomorphism, which are weaker than it's an isomorphism. But, yeah, this is not worked out in detail. I mean, there are examples. For example, if one works with a non-compact manifold and one puts here the compact Fukaya category, if one doesn't enlarge it to the wrapped in this one, if M is compact,

不，对于 Weinstein 流形，这应该是——对于 Weinstein 流形，从辛上同调到 wrapped Fukaya 范畴的 Hochschild 上同调，如果 Bourgeois、Ekholm、Mandela、Eliashberg 的工作，你知道，被完成并纳入这个适当的框架之中，那么对 Weinstein 流形这就会成立。对于紧的 M，有一些准则可以保证这是同构，这些准则比它是同构要弱。不过，对，这还没有被详细做出来。我是说，是有例子。例如，如果一个人处理一个非紧流形，并且在这里放上紧 Fukaya 范畴，如果不把它扩大成这里的 wrapped，如果 M 是紧的，

**[00:22:54–00:24:08]** §5 闭-开弦映射的动机与预期 · 正文

> I don't know examples where it just doesn't work, but if you put here for M the Kodaira-Thurston manifold, for which it's very difficult to find any nice Lagrangians, you know, it's not clear that there will be, I mean, you could imagine having a manifold here which doesn't have any nice objects of its Fukaya category at all, and then You know, maybe the Fukaya category is empty. If one enlarges it in some sort of way that we don't know how to define, then yes, maybe this is true, but that's the style of things where this doesn't work, when M doesn't have enough nice Lagrangians in it. This one is right. Yeah, and it's really that the Fukaya category is wrong because somehow geometric Lagrangians are not enough to see the right open string theory or something.

我不知道它完全不成立的例子，但如果你在这里把 M 取为 Kodaira–Thurston 流形，对它来说很难找到任何好的拉格朗日子流形，你知道，不清楚会不会有，我是说，你可以想象这里有一个流形，它的 Fukaya 范畴根本没有任何好的对象，然后你知道，也许 Fukaya 范畴是空的。如果以某种我们不知道如何定义的方式把它扩大，那么是的，也许这是对的，但那就是这类不成立的情形，当 M 里面没有足够多好的拉格朗日子流形的时候。这个是对的。对，而且真正的问题就是 Fukaya 范畴不对，因为不知怎么地，几何的拉格朗日子流形不足以看出正确的开弦理论之类的。

**[00:24:08–00:24:45]** §5 闭-开弦映射的动机与预期 · 正文

> something along those lines. Physicists have various ideas on what other things should be in the Fukaya category. They think the Fukaya category should have the fundamental class of M in it, not Lagrangian things, co-isotropic branes. But there one has some kind of very non-local effects running around, trying to do things with boundary conditions on that.

大致就是那一类的东西。物理学家对于 Fukaya 范畴里还应该有什么别的东西有各种各样的想法。他们认为 Fukaya 范畴里应该有 M 的基本类，不是拉格朗日的那种东西，而是余各向同性膜。但在那里，会有某种非常非局域的效应在四处活动，试图用那上面的边界条件来做事情。

**[00:25:32–00:26:53]** §5 闭-开弦映射的动机与预期 · 正文

> but I mean there's some interesting examples I mean I've seen some talks by Sergei Gukov where he talks about the fundamental class of the manifold as if it were an object of the Fukaya category and uses it to get some interesting knot invariants out that's so somehow physicists know how to play with this and we don't but anyway okay so that's one remark So, okay, and here's another one that also I don't believe is fully worked out in all the detail that it should be true in. It's expected to respect more operadic structure than just the Gerstenhaber algebra structure that sort of always exists on the Hochschild cohomology of an A-infinity category.

但我是说，有一些有趣的例子，我是说，我见过 Sergei Gukov 的一些报告，他在里面把流形的基本类当作 Fukaya 范畴的一个对象来谈论，并用它得到一些有趣的纽结不变量，所以不知怎么地，物理学家知道怎么摆弄这个，而我们不知道，但不管怎样，好，那么这是一点说明。那么好，还有另一点，我也不认为它应当成立的全部细节都已被完整做出。人们期望它尊重的操作子结构，比那种总是存在于 A∞ 范畴的 Hochschild 上同调上的 Gerstenhaber 代数结构更多。


## §6 高阶结构与生成性

**[00:26:54–00:28:10]** §6 高阶结构与生成性 · 正文

> and the exact nature of this, I mean, it's understood in many cases, I mean, what this is, but it really depends on what kind of symplectic manifold M is. If it's Calabi-Yau, Fano, non-compact, a Landau-Ginzburg model, all these things involve different different additional algebraic structures that exist on the Fukaya category and therefore different operadic structures that exist on its Hochschild cohomology which are respected I mean for example you know we saw that quantum cohomology is not just a Gerstenhaber algebra it's a cohomological field theory it has a whole lot of extra interesting structure and it's expected that there should be some

还有它的确切性质，我是说，在很多情形下人们是明白的，我是说，它到底是什么，但这确实取决于辛流形 M 是哪一类。如果它是 Calabi–Yau、Fano、非紧的、Landau–Ginzburg 模型，所有这些东西都涉及 Fukaya 范畴上存在的不同的、不同的额外代数结构，因而涉及其 Hochschild 上同调上存在的不同的操作子结构，而这些结构是被尊重的，我是说，比如你知道，我们看到量子上同调不只是 Gerstenhaber 代数，它是一个上同调场论，它有一大堆额外有趣的结构，并且人们期望应该存在某种

**[00:28:11–00:29:50]** §6 高阶结构与生成性 · 正文

> algebraic structure on the Fukaya category that allows you to construct the same structure on its Hochschild cohomology so that this map respects that structure. But if it's in the literature then I'm hopelessly confused about it. There are meant to be statements like this. Finally, there also exist results along the lines of if C is a full subcategory of the Fukaya category and when we

Fukaya 范畴上的代数结构，使得你可以在它的 Hochschild 上同调上构造同样的结构，从而这个映射尊重那个结构。但如果这在文献里有，那我就彻底搞糊涂了。本来应该存在诸如此类的陈述。最后，还存在这样一类结果：如果 C 是 Fukaya 范畴的一个充满子范畴，并且当我们

**[00:29:50–00:30:56]** §6 高阶结构与生成性 · 正文

> to find the closed open string map from quantum cohomology just to the Hochschild cohomology of this subcategory. So this might be like only looking at some finite collection of Lagrangians or something. If this is an isomorphism, then C generates the Fukaya category in an appropriate sense. Sorry for running out of space. Well, it certainly has too many. I mean, so you mean too few in this sense? Yes. But in the cases, so, I mean, like I was saying,

来找到从量子上同调到这个子范畴的 Hochschild 上同调的闭–开弦映射。所以这可能就像只看某个有限的拉格朗日子流形集合之类的东西。如果这是一个同构，那么 C 在适当的意义下生成 Fukaya 范畴。抱歉，黑板空间不够了。嗯，它当然有太多。我是说，所以你在这个意义下是指太少？是的。但在那些情形里，那么，我是说，就像我刚才说的，

**[00:30:57–00:31:24]** §6 高阶结构与生成性 · 正文

> One can imagine cooking up examples where this is not an isomorphism, but they're pretty strange. I mean, we don't want to rule them out from mirror symmetry consideration, but certainly we want to look at examples of mirror symmetry first where we have nice generating sets for the Fukaya category. Those are, I think, almost everything that mirror symmetry has been studied for. You expect this to be an isomorphism.

人们可以想象拼凑出一些例子，使得这不是同构，但它们相当古怪。我是说，我们不想从镜像对称的考虑出发把它们排除掉，但当然我们首先想看那些我们拥有 Fukaya 范畴的好的生成集的镜像对称例子。我想，镜像对称被研究过的几乎所有东西都是这类。你会期望这是一个同构。


## §7 闭-开映射的定义与性质

**[00:31:25–00:33:56]** §7 闭-开映射的定义与性质 · 正文

> and then, yes, definitely the Fukaya category has too many objects because, I mean, there are many, many Lagrangian submanifolds, of course. Okay, so how does one define this closed open map? So if we have some element alpha, a class in quantum cohomology, we want to define CO of alpha to be a Hochschild cochain, which means if we take in some generators of the morphism spaces in the Fukaya category, we should have a rule for spitting out their product under this Hochschild co-chain. And the rule is, using our visual notation for moduli spaces of J-holomorphic disks from last time, this is the rule. One counts J-holomorphic disks

然后，是的，Fukaya 范畴肯定有太多对象，因为，我是说，当然有非常非常多的拉格朗日子流形。好，那么怎么定义这个闭–开映射？所以如果我们有某个元素 alpha，量子上同调里的一个类，我们想把 alpha 的 CO 定义为一个 Hochschild 上链，这意味着如果我们输入 Fukaya 范畴中态射空间的一些生成元，我们应该有一条规则来吐出它们在这个 Hochschild 上链作用下的乘积。这条规则就是，用我们上次对 J-全纯圆盘的模空间所用的视觉记号，规则是这样的。数 J-全纯圆盘

**[00:33:56–00:34:52]** §7 闭-开映射的定义与性质 · 正文

> that look exactly like the ones we used to define the structure maps in the Fukaya category, except we put an additional marked point in the interior of the disk and constrain it to lie on a cycle Poincare dual to the cohomology class alpha. So I guess I'm using closed cycles to represent my...

这些看起来和我们在 Fukaya 范畴中用来定义结构映射的那些完全一样，只不过我们在圆盘内部又加了一个标记点，并把它限制在一个与上同调类 alpha Poincare 对偶的闭链上。所以我想我是在用闭链来表示我的……

**[00:34:52–00:36:03]** §7 闭-开映射的定义与性质 · 正文

> my cohomology classes, so really I'm acting as if the differential in quantum cohomology is zero. You're not losing much by that. So what I'm claiming is that this rule for defining C-O defines a chain map from quantum cohomology to our Hochschild cochain complex. And the proof looks like this. We look at the boundary points.

……我的上同调类，所以实际上我是在当作量子上同调中的微分是零来做事。这样做不会损失多少。那么我断言的是，这个定义 C-O 的规则给出了从量子上同调到我们的 Hochschild 上链复形的一个链映射。证明看起来是这样的。我们来看边界点。

**[00:36:04–00:38:16]** §7 闭-开映射的定义与性质 · 正文

> of the Gromov compactification of the one-dimensional component of this moduli space. There are two kinds of boundary points one needs to add to get a compact moduli space. These things are going to bubble off like this, and then this looks like CO of alpha, this looks like our A-infinity structure mu, So this can be written as mu, Gerstenhaber bracket, CO of alpha. And the other possibility is that P0 stays inside the same component as this interior marked point. Then this looks like CO of alpha, this looks like mu, and this gives us Gerstenhaber product of CO of alpha with mu.

是这个模空间一维部分的 Gromov 紧化上的边界点。要得到紧模空间，需要加进两类边界点。这些会像这样鼓出来，然后这看起来像 CO of alpha，这看起来像我们的 A∞ 结构 mu，所以这可以写成 mu、Gerstenhaber 括号、CO of alpha。另一种可能是 P0 留在与这个内部标记点相同的分支中。那么这看起来像 CO of alpha，这看起来像 mu，这就给出了 CO of alpha 与 mu 的 Gerstenhaber 乘积。

**[00:38:17–00:39:33]** §7 闭-开映射的定义与性质 · 正文

> So we get this plus this equals zero, or in other words, Gerstenhaber bracket of mu with CO of alpha equals zero, which of course is the same as saying the differential of CO of alpha equals zero. If instead one... if instead one had a chain complex here and when we're working with cycles then also this point could run into the boundary of our cycle and we would get DCO plus COD equals zero and when one works with symplectic cohomology for example that's more important to keep track of but this proves that this map is well defined as a map to

所以我们得到这个加上这个等于零，换句话说，mu 与 CO of alpha 的 Gerstenhaber 括号等于零，这当然等同于说 CO of alpha 的微分等于零。如果反而……如果反而这里有一个链复形，而我们处理的是闭链，那么这个点也可能撞到我们闭链的边界上，我们就会得到 DCO 加上 COD 等于零；而当人们处理辛上同调之类的东西时，追踪这一点就更重要。但这证明了，作为到……的映射，这个映射是良定义的

**[00:39:33–00:42:13]** §7 闭-开映射的定义与性质 · 正文

> Hochschild cohomology and basically again by looking at some modulized spaces of holomorphic disks in a slightly more clever way one proves that it respects both the algebra and Lie algebra structures that constitute the Gerstenhaber algebra I did the case of the algebra structure in my notes, but I think in the interests of seeing explicit examples, maybe it's more fun if we skip that and see some examples. So we might have M being the cylinder, L being just a circle going once around the cylinder. In this case,

Hochschild 上同调，基本上，再一次通过以稍微更巧妙的方式考察某些全纯圆盘的模空间，就能证明它同时保持构成 Gerstenhaber 代数的代数结构与李代数结构。我在笔记里做了代数结构的情形，但我觉得，为了看到显式例子，跳过它去看一些例子也许更有趣。所以我们可能取 M 是圆柱，L 只是绕圆柱一圈的一个圆。在这种情况下，


## §8 圆柱上的闭-开映射

**[00:42:25–00:43:10]** §8 圆柱上的闭-开映射 · 正文

> As we've seen, the Floer cohomology of a Lagrangian with itself is isomorphic to the Morse cohomology, the Morse cochain complex of the underlying Lagrangian, which in this case has one generator theta modulo the relation theta squared, cohomology of a circle. Actually, we don't need the Novikov ring here.

正如我们已经看到的，一个拉格朗日子流形与自身的 Floer 上同调同构于 Morse 上同调，即其底层拉格朗日子流形的 Morse 上链复形；在这里它有一个生成元 theta，模关系 theta 的平方，也就是一个圆的上同调。其实，我们这里不需要 Novikov 环。

**[00:43:14–00:45:07]** §8 圆柱上的闭-开映射 · 正文

> because M is an exact symplectic manifold and L is an exact Lagrangian which means omega equals d theta, omega is exact and this primitive when restricted to L is also exact. So the reason we need the Novikov ring in general is to keep track of the fact that holomorphic disks might have larger and larger areas but in this exact case all holomorphic disks in a given moduli space have the same area by Stokes theorem using the exactness so it's better to write this as being defined over C rather than over the Novikov field okay so we have this underlying co-chain complex

因为 M 是一个恰当辛流形，L 是一个恰当的拉格朗日子流形，这意味着 omega 等于 d theta，omega 是恰当的，而这个原函数限制到 L 上也是恰当的。所以一般而言我们需要 Novikov 环的原因是，要记录全纯圆盘可能具有越来越大的面积这一事实；但在这种恰当的情形下，利用恰当性由 Stokes 定理，给定模空间中的所有全纯圆盘都有相同的面积。所以最好把它写成是在 C 上而不是在 Novikov 域上定义的。好，所以我们有这个底层的上链复形

**[00:45:07–00:45:39]** §8 圆柱上的闭-开映射 · 正文

> we saw that in fact this isomorphism respects the algebra structure and in fact for the circle there's no higher A-infinity structure involved this is actually an isomorphism as A-infinity algebras just just for grading reasons there's no it's not not true for grading reasons but there but it's true that there are there is no higher A-infinity structure on the cohomology of the circle

我们看到，事实上这个同构保持代数结构；而且事实上对于圆来说，不涉及更高阶的 A∞ 结构——这实际上是作为 A∞ 代数的同构，只是仅仅因为分次的原因，没有……不，并不是因为分次的原因才成立，但是，确实，圆的上同调上没有更高阶的 A∞ 结构

**[00:45:40–00:46:38]** §8 圆柱上的闭-开映射 · 正文

> So, it's easy to compute, well, it's standard to compute what the Hochschild cohomology of this is, we only have to deal with the algebra structure. There's a theorem called the HKR isomorphism, Hochschild-Kostant-Rosenberg. It's actually a much more general result, but one very special case of it says we have some anti-commuting variables theta i, then the algebra they generate

所以，这很容易计算，嗯，计算这个的 Hochschild 上同调是标准的，我们只需要处理代数结构。有一个定理叫 HKR 同构，即 Hochschild-Kostant-Rosenberg。它其实是一个更一般得多的结果，但它的一个非常特殊的情形说：如果我们有一些反对易变量 theta i，那么它们生成的代数

**[00:46:44–00:49:26]** §8 圆柱上的闭-开映射 · 正文

> so this is an exterior algebra on n generators and this is isomorphic to formal power series ring in n generators commuting together with the original n anti-commuting generators and this is via a very explicit map we send a Hochschild co-chain Phi to Phi of ZZZ all the way through all Z's where Z is the sum of ZI times theta I. So is it clear what that formula means? How that gives a map from here to here? So phi might be, so the Hochschild co-chain complex consists of maps like this. This might be phi S.

所以这是 n 个生成元上的外代数，而它同构于 n 个彼此交换的生成元上的形式幂级数环，与原来的 n 个反对易生成元在一起，这是通过一个非常显式的映射实现的：我们把 Hochschild 上链 Phi 送到 Phi(ZZZ, 一路全是 Z, Z)，其中 Z 是 ZI 乘 theta I 的和。那么这个公式是什么意思清楚吗？它怎样给出从这里到这里的映射？那么 phi 可能是，呃，Hochschild 上链复形由这样的映射组成。这可能是 phi S。

**[00:49:27–00:51:21]** §8 圆柱上的闭-开映射 · 正文

> takes in s elements of our underlying algebra spits out another element of the algebra so we define that this maps to this element here where you think of the z i's as just being numbers which you can commute out the front by linearity but the theta rise are really elements of this algebra that you know we have to know what phi s does to them it's some kind of symmetrization of phi s and the result will be something in here oh yes which so the z i's will come out the front by linearity and the final result of this phi will be some element of this algebra which gives us the dependence on theta i like this okay anyway we'll

它接收我们底空间代数中的 s 个元素，吐出一个代数中的元素，所以我们定义它映到这里的这个元素，其中你把 z i 就当成数，可以通过线性把它们交换到前面去，但 theta 那些其实是这个代数里的元素，你知道，我们必须知道 phi s 对它们做什么；它是 phi s 的某种对称化，结果会是这里面的某个东西，哦对，所以 z i 会通过线性跑到前面，而 phi 的最终结果会是这个代数里的某个元素，这就给出了像这样对 theta i 的依赖，好，不管怎样我们将

**[00:51:21–00:53:44]** §8 圆柱上的闭-开映射 · 正文

> We'll see an example in a little bit. So in this case, the actual cohomology of a circle is just this. Now we saw earlier that the symplectic cohomology of C star was isomorphic to the tangential cohomology of C star. which is the mirror to itself. This map sends z to the n to e to the nz and del del z maps to theta. Okay, and I'm really confident this is the right answer but yesterday when I was trying to write it out I got a bit confused so maybe I should put a bit of a warning symbol here because I couldn't work it out but I'm 95% sure this is correct.

我们等一下就会看到一个例子。所以在这个情形，圆的上同调实际上就是这个。之前我们看到 C star 的辛上同调同构于 C star 的切向上同调，而 C star 是它自己的镜像。这个映射把 z to the n 送到 e to the nz，而 del del z 送到 theta。好，我很有信心这是正确答案，但昨天我试图把它写出来的时候有点搞糊涂了，所以也许我应该在这里放一个警告符号，因为我算不出来，但我 95% 确定这是对的。


## §9 三叶结拉格朗日量与低阶 A∞ 结构

**[00:53:46–00:54:19]** §9 三叶结拉格朗日量与低阶 A∞ 结构 · 正文

> Okay, but then there's the next example we're going to do. So in this example, we saw that there was no higher A-infinity structure to deal with here. We could just compute Hochschild cohomology of the algebra. That gave us all the information we needed to deal with. Now I'm going to look at the next simplest case I know where there is a non-trivial A-infinity structure.

好，不过接下来是我们准备做的下一个例子。所以在这个例子里，我们看到这里不需要处理更高的 A∞ 结构。我们可以直接计算这个代数的 Hochschild 上同调。这就给了我们处理所需的全部信息。现在我要看下一个我知道的最简单的例子，其中存在非平凡的 A∞ 结构。

**[00:54:19–00:56:27]** §9 三叶结拉格朗日量与低阶 A∞ 结构 · 正文

> and it's crucial that we take it into account to even for this closed open map to be well defined and that is my favorite example which is a pair of pants together with a trefoil Lagrangian so An unfortunate thing about this one is that it's immersed, which introduces some philosophical difficulties and some technical difficulties, but they're okay for this one. So what does... Sorry? I don't know. I guess so, yeah. If it's the smallest geodesic, I guess... Yes, I can't think of any other. Yeah.

而且即使只是要让这个闭-开映射有定义，把它考虑进去也是至关重要的，这是我最喜欢的例子，它就是裤子曲面连同一条三叶结拉格朗日子流形。这个例子有一个不幸的地方，它是浸入的，这带来了一些哲学上的困难和一些技术上的困难，不过对这个例子来说还好。那么什么……抱歉？我不知道。我想是吧，对。如果它是最短的测地线，我想……是的，我想不出别的了。对。

**[00:56:29–00:57:11]** §9 三叶结拉格朗日量与低阶 A∞ 结构 · 正文

> I'm not sure if that has any significance. So we want to know what the Floer cohomology of this Lagrangian is. Well, as usual, we have the underlying cohomology of our Lagrangian, which in this case we're going to label as having generators 1 and theta1 wedge theta2 wedge theta3.

我不确定那是否有任何意义。所以我们想知道这个拉格朗日子流形的 Floer 上同调是什么。嗯，像往常一样，我们有这个拉格朗日子流形的底空间上同调，在这个情形我们把它标记为有生成元 1 和 theta1 wedge theta2 wedge theta3，

**[00:57:11–00:57:45]** §9 三叶结拉格朗日量与低阶 A∞ 结构 · 正文

> for reasons which will become apparent. However, because it's immersed, it also has self-intersection points that arise not because we perturbed it off itself by some Hamiltonian, but because they were there in the first place. And each of those gives rise to two generators of its endomorphism algebra. So we're going to call this one theta1 and theta2 wedge theta3. This one theta2.

原因之后会变得清楚。不过，因为它是浸入的，它还有自交点，这些自交点不是因为我们用 Hamiltonian 把它从自身扰动开而产生的，而是一开始就存在于那里。而每一个自交点都给出它的自同态代数的两个生成元。所以我们把这个叫做 theta1，另一个叫 theta2 wedge theta3。这个叫 theta2。

**[00:57:46–00:59:55]** §9 三叶结拉格朗日量与低阶 A∞ 结构 · 正文

> theta one wedge theta three this one theta three and theta one wedge theta two so the whole thing is isomorphic to an exterior algebra on three generators just as a vector space so far okay so maybe I can explain a little bit why there are two generators for each intersection point in case that's not clear so remember this was The way we motivate our definition of Floer cohomology of the Lagrangian with itself is Floer cohomology of the Lagrangian with a little Hamiltonian push-off of itself. So there's, in blue, phi of L. So it has these two generators, 1 and theta 1 wedge theta 2 wedge theta 3, coming from the Morse cohomology of the circle. That's these two guys.

θ₁∧θ₃——这个是 theta three，而 θ₁∧θ₂，所以整个东西同构于三个生成元上的外代数，至少在向量空间层面是这样。到目前为止没问题。那么也许我可以稍微解释一下为什么每个交点有两个生成元，万一这一点还不清楚。所以记住，我们引出拉格朗日子流形与自身的 Floer 上同调的定义的方式，就是拉格朗日子流形与它的一个很小的哈密顿推离的 Floer 上同调。所以那里蓝色的就是 phi of L。所以它有两个生成元，1 和 theta 1 wedge theta 2 wedge theta 3，来自圆周的 Morse 上同调。就是这两个家伙。

**[00:59:55–01:01:44]** §9 三叶结拉格朗日量与低阶 A∞ 结构 · 正文

> then for each of the original self-intersection points we get two intersection points of L with phi of L, which we label theta1, theta2, and theta3, as I've done there. So we have mu1, the differential, is just equal to the Morse differential, which equals zero, purely for topological reasons. It's just simply saying if you pick any two of these generators, and look for just a topological strip between them. There's just no topological possibility for a strip like that. So the only ones you get are the Morse differential which kind of corresponds to this long strip going all the way along here and ending up there or going the other direction and ending up there and those two cancel. So mu1 is zero. We also have mu2 of theta1

然后对于每一个原来的自交点，我们得到 L 与 phi of L 的两个交点，我们把它们标为 theta1、theta2 和 theta3，就像我在那里做的那样。所以有 mu1，也就是微分，它恰好等于 Morse 微分，而 Morse 微分等于零，纯粹是拓扑上的原因。这无非是说，如果你取这些生成元中的任意两个，去找它们之间的一个拓扑带状图，那样的带状图在拓扑上根本不可能存在。所以你得到的只有 Morse 微分，它大致对应于这条沿着这里一直走、最后到那里的长带状图，或者往另一个方向走、最后到那里，而这两者相消。所以 mu1 是零。我们还有 mu2 of theta1

**[01:01:44–01:04:52]** §9 三叶结拉格朗日量与低阶 A∞ 结构 · 正文

> theta2 is theta1 wedge theta2 this comes from so we have a disc like this which has input theta1 input theta2 output theta1 wedge theta2 we also have the triangle on the other side the one opposite the purple one on the back of the pair of pants That gives us the product in the opposite direction. This gives that our endomorphism algebra is an exterior algebra just on the level of mu2. So far we've only done the associative algebra part of the structure. Okay, any questions? Is it clear how this is working? I mean, they're these intersection points.

theta2 是 theta1 wedge theta2，这来自——所以我们有一个像这样的圆盘，输入 theta1、输入 theta2，输出 theta1 wedge theta2；我们在另一边也有那个三角形，就是紫色那个对面的、在裤子曲面背面的那一个。那给了我们反方向上的乘积。这就给出：我们的自同态代数在 mu2 的层面上就是一个外代数。到目前为止我们只做了这个结构的结合代数部分。好，有问题吗？这样运作清楚吗？我是说，这些就是那些交点。

**[01:04:58–01:05:32]** §9 三叶结拉格朗日量与低阶 A∞ 结构 · 正文

> but then, I mean, theta 1 wedge theta 2 is somehow the same intersection point as theta 3 but regarded as sort of going in the opposite direction. You should think about a generator of your Floer cohomology as being a constant path from L0 to L1. So in this case you have a constant path from one sheet of L to the other sheet of L.

但是，我是说，theta 1 wedge theta 2 在某种意义上和 theta 3 是同一个交点，只不过被看成是朝相反方向走的。你应该把 Floer 上同调的一个生成元想成从 L0 到 L1 的一条常值路径。所以在这种情况下，你有一条从 L 的一张叶到 L 的另一张叶的常值路径。

**[01:05:33–01:06:31]** §9 三叶结拉格朗日量与低阶 A∞ 结构 · 正文

> or a constant path going in the reverse direction, and they're different. And one of them is theta 1, one of them is theta 3, one of them is theta 1, which is theta 2. We also have a higher A-infinity product, which looks like this. And this one comes essentially from looking at the same triangle, but we look at it differently.

或者是一条朝反方向走的常值路径，而它们是不同的。其中一个是 theta 1，其中一个是 theta 3，其中一个是 theta 1，也就是 theta 2。我们还有一个更高的 A-infinity 乘积，看起来是这样的。而这个本质上同样来自看同一个三角形，只是我们换一种方式看它。


## §10 高阶积 μ3 与非紧拉格朗日量

**[01:06:31–01:08:01]** §10 高阶积 μ3 与非紧拉格朗日量 · 正文

> degenerate vertex corresponding to one up here so it has inputs theta one theta two theta three and output the identity using uh i don't think so no uh oh um probably it's possible to represent it using some by taking some non-compact and but embedded lagrangians ones that might run out to infinity here, and putting them together and taking the analog of a complex, like in the same way that in the category of coherent sheaves, your objects aren't, in the derived category, your objects aren't just coherent sheaves, they're complexes.

对应于这里上方的一个的退化顶点，所以它有输入 theta one、theta two、theta three，输出恒等元，用的是——呃，我不这么认为，不，呃，哦，嗯，大概是可以把它表示出来的——通过取一些非紧的、但是嵌入的拉格朗日子流形，它们可能会跑向这里的无穷远，把它们放在一起，并取复形的类比，就像在凝聚层范畴里，你的对象不是——在导出范畴里，你的对象不只是凝聚层，而是复形。

**[01:08:02–01:09:15]** §10 高阶积 μ3 与非紧拉格朗日量 · 正文

> I think you can, yes, no, I'm sure that you can, in fact you can make it out of just one, two, three, these three non-compact Lagrangians, yes, because those generate the wrapped category. The nice thing about this one is that there's a very, very finite amount of information you need to check, and just from these, counting these holomorphic triangles and this degenerate, holomorphic, forgone, you can, this actually more or less tells you about the whole structure of the wrapped Fukaya category and symplectic cohomology as well, even though we're only dealing with this compact thing. I didn't get time to tell you that there exists a version with non-compact Lagrangians. Yes. Here's an example for, so what you, the way you define

我想你可以，对，不，我确信你可以，事实上你可以只用一、二、三，这三个非紧的拉格朗日子流形造出它，对，因为那些生成 wrapped 范畴。这个东西的好处在于，你需要检验的信息量非常非常有限，仅仅从这些，数这些全纯三角形以及这个退化的、全纯的〔?〕，你就能——这实际上或多或少告诉了你 wrapped Fukaya 范畴以及辛上同调的整个结构，尽管我们处理的只是这个紧的东西。我没来得及告诉你，存在一个用非紧拉格朗日子流形的版本。对。这里有一个例子，所以你，你定义的方式

**[01:09:15–01:11:02]** §10 高阶积 μ3 与非紧拉格朗日量 · 正文

> So if you have a Lagrangian like this, L is just a line going along your cylinder, you define the Hom space in this category to be generated by intersection points, I mean in fact this is true for any L0, L1, where Phi is not a small Hamiltonian perturbation. phi wraps your Lagrangian around infinitely many times at infinity. Yes, so in fact this one is isomorphic to this. No, no, the Novikov ring is only important for keeping track of areas of holomorphic disks. Okay, I erased it, but in fact still, even though you have infinitely many generators,

所以如果你有一个这样的拉格朗日子流形，L 只是沿着你的柱面走的一条线，你把这一范畴中的 Hom 空间定义成由交点生成的——我是说，事实上这对任何 L0、L1 都成立，其中 Phi 不是小的哈密顿扰动。phi 把你的拉格朗日子流形在无穷远处绕了无穷多圈。对，所以事实上这个同构于这个。不，不，Novikov 环只在记录全纯圆盘的面积时才重要。好，我把它擦掉了，但事实上尽管如此，即使你有无穷多个生成元，

**[01:11:02–01:11:36]** §10 高阶积 μ3 与非紧拉格朗日量 · 正文

> For each moduli space of holomorphic disks you have to look at, the area will be fixed. It will just topologically. In particular, for this non-compact Lagrangian, you get C of Z, Z inverse, where the generators correspond to Z to the N going up this way and Z to the minus N going down this way. And this is an example of mirror symmetry.

对于你必须考察的每一个全纯圆盘模空间，面积都是固定的。它只会是拓扑上的。特别地，对这个非紧的拉格朗日子流形，你得到 C of Z, Z inverse，其中生成元对应于这样往上走的 Z to the N 和这样往下走的 Z to the minus N。而这就是镜像对称的一个例子。

**[01:11:49–01:13:46]** §10 高阶积 μ3 与非紧拉格朗日量 · 正文

> where O is the structure sheaf of C star. So it's important that these non-compact Lagrangians wrapping around infinitely many times are really the right thing to put in here. But I didn't introduce that and I'm sticking with compact Lagrangians in this example. So this mu3 defines a class in the Hochschild cohomology of this algebra which by the Hochschild-Kostant-Rosenberg isomorphism was this formal power series ring tensored with our exterior algebra and the class is by this formula for the HKR isomorphism that I wrote down for you before is

其中 O 是 C star 的结构层。所以重要的是，这些绕无穷多圈的非紧拉格朗日子流形确实是应该放进这里的东西。但我没有介绍那个，所以在这个例子中我坚持用紧的拉格朗日子流形。那么这个 mu3 在这个代数的 Hochschild 上同调中定义了一个类，而由 Hochschild-Kostant-Rosenberg 同构，这个 Hochschild 上同调就是形式幂级数环与我们的外代数作张量积，而这个类由我之前给你们写下的 HKR 同构的那个公式是


## §11 μ3 与 Hochschild 上同调计算

**[01:13:46–01:15:14]** §11 μ3 与 Hochschild 上同调计算 · 正文

> This mu3 only has theta1 first, then theta2 second, then theta3 third. So it's going to pick out this one from this first term, then it's going to pick out z2 theta2 from the second term, and z3 theta3 from the third term. And we're going to get this as our class in Hochschild cohomology coming from this higher A-infinity product. And one can show using some kind of order by order deformation theory style argument that because we know what this is as an algebra and then we know this kind of lowest non-trivial A-infinity structure map you can

这个 mu3 只有 theta1 在第一位，然后 theta2 在第二位，然后 theta3 在第三位。所以它会从第一项中挑出这个，然后会从第二项中挑出 z2 theta2，从第三项中挑出 z3 theta3。我们将得到这个，作为我们的由这个更高次的 A-infinity 乘积产生的 Hochschild 上同调中的类。而且人们可以用某种逐阶的形变理论风格的论证来证明，因为我们知道它作为代数是怎样的，并且我们知道这类最低阶的非平凡 A-infinity 结构映射，你就能

**[01:15:15–01:15:45]** §11 μ3 与 Hochschild 上同调计算 · 正文

> You can fix the coefficients of an A-infinity quasi-isomorphism between this and any other A-infinity algebra with these properties. So it certainly doesn't determine all of the A-infinity structure maps here, but it determines them up to quasi-isomorphism, because you have a lot of flexibility to play with this A-infinity morphism.

你可以固定这个 A-infinity 代数和任何其他具有这些性质的 A-infinity 代数之间的一个 A-infinity 拟同构的系数。所以它当然没有确定这里所有的 A-infinity 结构映射，但它把这些映射确定到拟同构为止，因为你在摆弄这个 A-infinity 态射时有很大的灵活性。

**[01:15:45–01:17:06]** §11 μ3 与 Hochschild 上同调计算 · 正文

> I mean, there's A-infinity morphism. I mean, its coefficients exactly kind of come from Hochschild cohomology. All your deformation theory is happening in there. We can also use this to compute the Hochschild cohomology of this A-infinity algebra. This was Hochschild cohomology of the underlying algebra. Now we want to get the A-infinity version. Hochschild cohomology of the A-infinity version. So, okay, let me call this...

我是说，有 A-infinity 态射。我是说，它的系数恰好差不多来自 Hochschild 上同调。你所有的形变理论都发生在那里。我们也可以用这个来计算这个 A-infinity 代数的 Hochschild 上同调。刚才是底层的代数的 Hochschild 上同调。现在我们要得到 A-infinity 版本。A-infinity 版本的 Hochschild 上同调。那么，好，让我把这个叫做……

**[01:17:06–01:18:40]** §11 μ3 与 Hochschild 上同调计算 · 正文

> So we have, this is the definition of our Hochschild-Cochain complex. We define a filtration by this S, this length, how many inputs this guy has. That's the S part of the filtration. The differential can be expanded in terms of how much it lowers the length filtration.

于是我们有，这是我们的 Hochschild 上链复形的定义。我们按这个 S，按长度，也就是这个家伙有多少个输入，来定义一个滤过。这就是滤过的 S 部分。微分可以按照它把长度滤过降低多少来展开。

**[01:18:44–01:20:40]** §11 μ3 与 Hochschild 上同调计算 · 正文

> So the E2 page is just the Hochschild cohomology of A as an algebra, not as an A-infinity algebra, which we've computed. This is by the Hochschild-Kostant-Rosenberg isomorphism. And then the differential on the next page of the spectral sequence is going to be given by bracket with mu3, where mu3 corresponds exactly to this class.

所以 E2 页就是 A 作为代数的 Hochschild 上同调，而不是作为 A-infinity 代数，这个我们已经算出来了。这是由 Hochschild-Kostant-Rosenberg 同构得到的。然后谱序列下一页上的微分将由与 mu3 作括号给出，其中 mu3 恰好对应于这个类。

**[01:20:40–01:21:32]** §11 μ3 与 Hochschild 上同调计算 · 正文

> Gerstenhaber bracket on our Hochschild co-chain complex corresponds to the Schouten-Nijenhuis bracket that we introduced a few lectures ago. Then you can prove for grading reasons that all other differentials vanish. So the Hochschild cohomology of this A-infinity algebra

我们 Hochschild 上链复形上的 Gerstenhaber 括号对应于我们几讲前介绍过的 Schouten-Nijenhuis 括号。然后你可以出于分次的原因证明所有其他微分都消失。所以这个 A-infinity 代数的 Hochschild 上同调

**[01:21:40–01:23:48]** §11 μ3 与 Hochschild 上同调计算 · 正文

> is the Hochschild cohomology of these formal polyvector fields, formal polyvector fields with the differential being Schouten-Nijenhuis bracket with Z1, Z2, Z3. And in fact, I claimed a little, a few lectures ago, that this is actually, the symplectic cohomology is the same thing, only with polynomial rather than formal power series, which was the correct tangential cohomology to associate to the Landau-Ginzburg model, which is mirror to this, mirror to the pair of pants. So if you didn't put this bracket with Z1, Z2, Z3, you know, that...

是这些形式多向量场的 Hochschild 上同调，也就是形式多向量场，其微分是与 Z1、Z2、Z3 的 Schouten–Nijenhuis 括号。而事实上，几讲之前我稍微断言过，这个实际上——辛上同调是同一样东西，只不过用的是多项式而不是形式幂级数，那才是适合与 Landau–Ginzburg 模型相伴的正确切向上同调，而这个模型是它的镜像，是裤子曲面的镜像。所以如果你不加上这个与 Z1、Z2、Z3 的括号，你知道，那……

**[01:23:48–01:24:18]** §11 μ3 与 Hochschild 上同调计算 · 正文

> I mean clearly this would be a completely different chain complex and if you if you put the bracket then there's a very natural one-to-one correspondence between generators of this and generators of the symplectic cohomology of the pair of pants if you don't put the bracket there there isn't such a relationship so having this bracket is you know crucial to getting the right answer and it really comes from this

我的意思是，显然这会是一个完全不同的链复形，而且如果你——如果你把这个括号加上，那么这里就有一个非常自然的一一对应，在这个的生成元与裤子曲面的辛上同调的生成元之间；如果你不加上这个括号，就不存在这样的关系。所以有这个括号，你知道，对于得到正确的答案是至关重要的，而它实际上正来自这个

**[01:24:18–01:24:39]** §11 μ3 与 Hochschild 上同调计算 · 正文

> this higher A-infinity product, this Mu3. It's almost five, so it should probably stop there.

这个更高阶的 A∞ 乘积，这个 Mu3。都快五点了，所以大概应该停在这里了。
