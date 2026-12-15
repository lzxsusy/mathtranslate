# Nick Sheridan, IAS 2013, Lectures on Homological Mirror Symmetry · 第 6 讲（6/11）— 英中对照

英文＝转写纠错稿，中文＝对照本专栏 HMS 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。
本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。


## §1 闭弦B模型与超上同调

**[00:00:16–00:00:52]** §1 闭弦B模型与超上同调 · 正文

> All right, so get started. So I thought since I didn't give a completely precise definition of the Gerstenhaber algebra last time, and since we saw that the signs are actually important when we're defining the closed string B model, I've just written it up there with all correct signs. So last time we saw...

好，我们开始吧。那么我想，既然上次我没有给出 Gerstenhaber 代数的完全精确定义，而且既然我们看到在定义闭弦 B 模型时符号确实很重要，我就直接把它连同所有正确的符号写在那里了。那么上次我们看到……

**[00:00:58–00:01:53]** §1 闭弦B模型与超上同调 · 正文

> Gromov-Witten invariants make cohomology of a symplectic manifold M into a Gerstenhaber algebra over this Novikov ring that we required because of the non-compactness of our moduli spaces of J-holomorphic curves. But these guys had trivial Lie bracket, so they're just the same as graded commutative associative algebras.

Gromov–Witten 不变量使辛流形 M 的上同调成为这个 Novikov 环上的 Gerstenhaber 代数，我们之所以需要这个环，是因为我们的 J-全纯曲线模空间非紧。但这些对象的 Lie 括号是平凡的，所以它们就等同于分次交换结合代数。

**[00:01:53–00:02:48]** §1 闭弦B模型与超上同调 · 正文

> So in fact all this structure is, you know, is not same. So this was the symplectic side of things. If M on the algebraic geometry side, if M is a complex manifold or a non-singular variety over some algebraically closed field K, then we defined the tangential cohomology of M.

所以实际上，所有这些结构，你知道，并不相同。所以这是辛的那一侧。在代数几何这一侧，如果 M 是复流形，或者是某个代数闭域 K 上的非奇异簇，那么我们就定义了 M 的切向上同调（tangential cohomology）。

**[00:02:51–00:03:52]** §1 闭弦B模型与超上同调 · 正文

> is the cohomology of the exterior algebra on the holomorphic tangent bundle of M, and this was a Z-graded Gerstenhaber algebra, where the product was exterior product on this exterior algebra on tangent vectors, and this bracket was the Schouten-Nijenhuis. Okay, now we also had another kind of B model.

是全纯切丛的外代数上的上同调，而这是一个 Z-分次的 Gerstenhaber 代数，其中乘积是这个切向量外代数上的外积，而这个括号是 Schouten–Nijenhuis 括号。好，现在我们还有另一种 B 模型。

**[00:03:52–00:04:47]** §1 闭弦B模型与超上同调 · 正文

> closed string B model, a Landau-Ginzburg model, which means M is, as before, either a complex manifold or a non-singular variety, but equipped with a regular function W, so either a regular function on our non-singular variety or a holomorphic function to C on a complex manifold.

闭弦 B 模型，一个 Landau–Ginzburg 模型，意思是 M 和以前一样，要么是复流形，要么是非奇异簇，但装备了一个正则函数 W，也就是要么是我们非奇异簇上的正则函数，要么是复流形上到 C 的全纯函数。

**[00:04:53–00:06:57]** §1 闭弦B模型与超上同调 · 正文

> then this exterior algebra on the holomorphic tangent vectors equipped with the differential bracket with W is a complex of sheaves, complex of vector bundles and this is a correction because I said the wrong thing last time which Chris Brav pointed out we define the tangential cohomology, closed string B model of this guy, to be the hyper-cohomology of this complex of sheaves, or the right derived global section functor applied to this complex. So what I said last time was that this was cohomology of, cohomology of these exterior algebra on tangent, holomorphic tangent bundle,

那么这个全纯切向量上的外代数，配上由与 W 取括号给出的微分，是一个层复形、向量丛复形；这是一个更正，因为我上次说错了，是 Chris Brav 指出的，我们把这个东西的切向上同调、闭弦 B 模型定义为这个层复形的超上同调，或者对这个复形应用右导出整体截面函子。所以我上次说的是，这是……的上同调，是全纯切丛上这些外代数的上同调，

**[00:06:57–00:08:44]** §1 闭弦B模型与超上同调 · 正文

> together with this differential and then you take cohomology so that is a page in a spectral sequence computing this guy but not the actual, not the correct thing. Okay, so for example how one might write down a complex computing this hyper-cohomology M as a non-singular variety over C we could analytically define this to be a complex of zero-q forms, smooth zero-q forms with values in holomorphic polyvector fields with the differential del bar plus bracket with w and in fact this bracket with w turns out to be the same thing as contraction with dw just from the definition of the Schouten-Nijenhuis bracket

加上这个微分，然后取上同调，那是计算这个东西的谱序列中的一页，但不是真正的、不是正确的东西。好，那么例如，当 M 是 C 上的非奇异簇时，要如何写出计算这个超上同调的复形呢，我们可以解析地把它定义为 zero-q 形式——光滑的 zero-q 形式、取值于全纯多向量场——的复形，微分是 del bar 加上与 w 取括号；而事实上，仅从 Schouten–Nijenhuis 括号的定义就可以看出，这个与 w 取括号恰好等于与 dw 的缩并。

**[00:08:57–00:09:36]** §1 闭弦B模型与超上同调 · 正文

> So the correct way to regard this, or the way I want to regard this, is as a Z mod 2 graded Gerstenhaber algebra. Because bracket with W actually decreases the natural grading on our exterior algebra, so somehow it's going opposite to what you would usually expect to be the way the differential would go on a complex of sheaves.

所以看待这个的正确方式，或者说我想看待它的方式，是把它看作一个 Z mod 2 分次的 Gerstenhaber 代数。因为与 W 取括号实际上会降低我们外代数上的自然分次，所以不知怎么地，它跟人们通常预期的层复形上微分的走向是相反的。

**[00:09:36–00:10:29]** §1 闭弦B模型与超上同调 · 正文

> but we want to take the grading to be the sum of these two gradings so we want to regard it as Z mod 2 graded so another important case which will cover many cases that we'll do today W has isolated critical points then the singular set of W is zero dimensional

但我们希望把分次取为这两个分次之和，所以我们想把它看作 Z mod 2 分次。那么另一个重要情形——它将涵盖我们今天要做的许多情形——W 有孤立临界点，于是 W 的奇异集是零维的。

**[00:10:37–00:12:38]** §1 闭弦B模型与超上同调 · 正文

> then this complex of sheaves looks like this and we have a quasi-isomorphism between this complex which locally just looks like a Koszul complex for the derivatives, partial derivatives of W and since W has isolated critical points that means all the higher cohomology sheaves in this complex vanish except for the one here and here you just get O mod the image of DW which is this sheaf I of ideals so this gives a quasi-isomorphism and that means you just get global sections of O mod I which is the coordinate ring of the singular set of W which is direct sum over all points

那么这个层复形看起来是这样的，并且在这个复形之间有一个拟同构，这个复形局部上看起来只是关于 W 的导数、偏导数的 Koszul 复形；而且由于 W 有孤立临界点，这意味着这个复形中所有高阶上同调层都消失，除了这里的这一个；而这里你得到的只是 O mod DW 的像，也就是这个理想层 I。所以这给出了一个拟同构，这意味着你得到的只是 O mod I 的整体截面，也就是 W 的奇异集的坐标环，它是对所有点的直和

**[00:12:47–00:13:25]** §1 闭弦B模型与超上同调 · 正文

> of the local rings, the coordinate rings of the singular points of W. So a sheaf of ideals defines a subscheme. That subscheme is exactly, by definition, the singular set of W, and our closed string B model is the direct sum over all singular points of the coordinate ring of that singularity there.

局部环的直和，也就是 W 的奇异点的坐标环。所以一个理想层定义了一个子概形。按定义，那个子概形正是 W 的奇异集，而我们的闭弦 B 模型就是所有奇异点处该奇点的坐标环的直和。

**[00:13:26–00:15:12]** §1 闭弦B模型与超上同调 · 正文

> that zero-dimensional scheme. Another example which will come up at some stage in future, not necessarily in this talk, but I'll just record it. If we just have an affine scheme, so some smooth sub-variety of some affine space, C to the N, then these sheaves don't have any higher cohomology on, because it's an affine affine space. So you just get basically what I said yesterday was the general definition, which was incorrect. Sorry, not yesterday, last time. Global tangent vectors, derivations, k-derivations of R, contraction with DW. So this is just a complex of R modules now. So this is something we can really...

那个零维概形。另一个例子将来某个时候会出现，不一定在这次讲座里，但我先把它记下来。如果我们只有仿射概形，也就是某个仿射空间 C to the N 的光滑子簇，那么这些层没有任何高阶上同调，因为它是仿射的、仿射空间。所以你基本上得到的是我昨天所说的那个一般定义，而那是不正确的。抱歉，不是昨天，是上次。整体切向量、导子、R 的 k-导子，与 DW 的缩并。所以现在这只是一个 R 模复形。所以这是我们可以真正……


## §2 Kodaira-Spencer 类

**[00:15:12–00:15:44]** §2 Kodaira-Spencer 类 · 正文

> There's no sheaf cohomology involved here. So now I want to give some examples of these kinds of things and where we see mirror symmetry coming up and giving us interesting equivalences between Gerstenhaber algebras or, as it will turn out, just graded commutative associative algebras because so far we don't know anything with a non-trivial Lie bracket.

这里不涉及层上同调。那么现在我想给出这类东西的一些例子，并看看镜像对称在哪里出现，给我们带来 Gerstenhaber 代数之间——或者结果会是分次交换结合代数之间——有趣的等价，因为到目前为止我们还不知道任何带有非平凡 Lie 括号的东西。

**[00:15:45–00:17:38]** §2 Kodaira-Spencer 类 · 正文

> but to see something non-trivial I need to tell you a little bit about Kodaira-Spencer classes so these arise when rather than having a single variety or single Landau-Ginzburg model we have a family of such so if we have some family of smooth complex varieties so I'm going to work analytically here although later we will actually explicitly use the algebraic version of this but I'm going to explain them in analytic terms so this is just a complex manifold together with a holomorphic map down to another complex manifold all of whose fibers fit together into a family of smooth complex manifolds or varieties and for each point in the base

但为了看到非平凡的东西，我需要给你们稍微讲一点 Kodaira–Spencer 类。所以它们出现在：我们不是只有一个簇或只有一个 Landau–Ginzburg 模型，而是有这样一族。如果我们有一族光滑复簇——这里我打算用解析的方式处理，虽然之后我们实际上会明确使用它的代数版本，但我先用解析的语言来解释——那么这就是一个复流形，连同一个到另一个复流形的全纯映射，它的所有纤维拼成光滑复流形或簇的一族，并且对于基中的每个点

**[00:17:38–00:18:27]** §2 Kodaira-Spencer 类 · 正文

> Sorry, for each point in the base, let's call MB to be the fiber over that point. And there's a map, the Kodaira-Spencer map, from the tangent space to be at that point, mapping into the first sheaf cohomology, the holomorphic tangent vectors, to the fiber MB over that point, which sits inside our...

抱歉，对于基中的每个点，我们把 MB 称作该点上的纤维。并且有一个映射，即 Kodaira–Spencer 映射，从基在该点处的切空间，映入第一层上同调——取值为纤维 MB 上全纯切向量的那一个，而它位于我们的……

**[00:18:30–00:20:24]** §2 Kodaira-Spencer 类 · 正文

> tangential cohomology of the fiber. So to define this, take V in the tangent space of the base, lift it upstairs to some V tilde, which is in, I'm going to phrase it like this, A00 of Tm, which is just the same thing as smooth sections of the holomorphic tangent bundle, and we take del bar of this lift, that's a zero-one form with values in tm, it's in the image of a zero-one of tm b, essentially because del bar v equals zero, and then you define the Kodaira-Spencer map of v to be the pre-image of del bar v tilde.

纤维的切向上同调中。所以为了定义这个，取基的切空间中的 V，把它提升到上面成为某个 V tilde，它属于——我这样表述——A00 of Tm，这其实就等于全纯切丛的光滑截面；然后我们取这个提升的 del bar，那是一个取值在 tm 中的 zero-one 形式，它位于 a zero-one of tm b 的像中，本质上是因为 del bar v 等于零，然后你把 v 的 Kodaira–Spencer 映射定义为 del bar v tilde 的原像。

**[00:20:29–00:22:59]** §2 Kodaira-Spencer 类 · 正文

> This defines a class in the Dolbeault cohomology of the holomorphic tangent bundle, which, of course, is identified with the usual cohomology of that holomorphic tangent bundle. And, in fact, because it's 0, 1, in fact, lies in H1 of Tn. So another way of saying this is we have a short exact sequence of holomorphic vector bundles and the Kodaira-Spencer class from H0 of TB to H1 of TMB is a connecting homomorphism in the corresponding long exact sequence in sheaf cohomology.

这在全纯切丛的 Dolbeault 上同调中定义了一个类；当然，它等同于该全纯切丛的通常上同调。而且事实上，因为它是 0, 1，事实上位于 Tn 的 H1 中。所以换一种说法就是，我们有一个全纯向量丛的短正合列，而从 TB 的 H0 到 TMB 的 H1 的 Kodaira-Spencer 类是层上同调中相应长正合列里的连接同态。

**[00:23:00–00:23:42]** §2 Kodaira-Spencer 类 · 正文

> Okay, so that's what a Kodaira-Spencer class is just for a, in a family of varieties. If we have a family of Landau-Ginzburg models, that means we have a family of varieties as before, together with a holomorphic function on the total space, whose restriction to each fiber gives the Landau-Ginzburg model in that family, of that fiber.

好，这就是在一个簇族中 Kodaira-Spencer 类是什么。如果我们有一族 Landau–Ginzburg 模型，那意味着我们像之前一样有一族簇，再加上全空间上的一个全纯函数，其限制到每个纤维，给出那个纤维的、该族中的 Landau–Ginzburg 模型。

**[00:23:49–00:25:51]** §2 Kodaira-Spencer 类 · 正文

> and I'm going to insert affine because that's the only case I found in the literature although there's an obvious guess for what the Kodaira-Spencer class should be if it's not affine. So in this case we again choose a lift v tilde of v so there's not a very unified presentation here rather than choosing a smooth lift we're actually choosing locally a holomorphic lift of v and then evaluating it on the superpotential W that defines some function which includes inside the tangential cohomology of that fiber MB with the restricted superpotential W. And you can show this as independent of the choice of lift V tilde. Okay, so now let's write some examples of mirror closed string guys.

而我要加上仿射，因为那是我在文献中找到的唯一情形，尽管如果不是仿射的话，对于 Kodaira-Spencer 类应该是什么也有一个显然的猜测。所以在这个情形下，我们再次选取 v 的一个提升 v tilde，这里并没有一个很统一的表述：我们不是选取一个光滑提升，而是实际上局部地选取 v 的一个全纯提升，然后把它在超势 W 上求值，这定义了一个位于该纤维 MB 的 tangential cohomology 中的函数，带限制的超势 W。而且你可以证明这不依赖于提升 V tilde 的选取。好，那么现在让我们写一些镜像闭弦方面的例子。


## §3 镜像对称猜想

**[00:26:09–00:27:41]** §3 镜像对称猜想 · 正文

> So first I want to say our A and B models will be defined over lambda naught in general, but it's easier to prove their equivalent, indeed to define them properly, if we work over lambda naught with an inverse to the generator T adjoined. So to write this out...

所以首先我想说，我们的 A 模型和 B 模型一般是在 lambda naught 上定义的，但如果我们在一并加入生成元 T 的逆的 lambda naught 上工作，就更容易证明它们等价，实际上也更容易正确定义它们。那么把它写出来……

**[00:27:59–00:28:45]** §3 镜像对称猜想 · 正文

> lambda naught was the same definition, something like formal power series except with real powers, and these lambda j were restricted to be non-negative. Now we invert t, so we allow all real powers. And now this is a field. In fact, it's algebraically closed. Okay. So mirror symmetry predicts if m is mirror to m check.

lambda naught 也是同样的定义，有点像形式幂级数，只不过幂是实数幂，而这些 lambda j 被限制为非负。现在我们反转 t，所以允许所有实数幂。现在这是一个域。事实上，它是代数闭的。好。那么镜像对称预测，如果 m 与 m check 互为镜像，

**[00:28:47–00:30:00]** §3 镜像对称猜想 · 正文

> which is some variety over lambda, this field. Then we have this lambda algebra quantum cohomology. So we're just taking the original quantum cohomology which was defined over lambda naught and tensoring it with lambda. Now we have this tangential cohomology of the mirror M-check. We have some automorphism of lambda.

其中它是这个域 lambda 上的某个簇。那么我们有这个 lambda 代数，量子上同调。所以我们只是取原来定义在 lambda naught 上的量子上同调，并与 lambda 作张量积。现在我们有镜像 M-check 的 tangential cohomology。我们有 lambda 的某个自同构。

**[00:30:00–00:31:51]** §3 镜像对称猜想 · 正文

> lambda, between these base fields over which our two algebras are defined, and this map between quantum cohomology, the thing on one side, and tangential cohomology, the thing on the other side, is an isomorphism of lambda algebras, but where you somehow have to change the, this one's a lambda algebra via this map, this one's a lambda algebra via this map so or in another way if you want to think of these as families of guys living over spec of this guy they only they only match up after you do some formal change of variables in the base so this is what's called the mirror map yes although well a priori M could just be a symplectic manifold M check should be an algebraic variety

lambda，在我们的两个代数所定义于其上的这些基域之间，而这个映射——从量子上同调（一边的东西）到 tangential cohomology（另一边的东西）——是一个 lambda 代数同构，但这里你不知怎么地得改变一下，这个代数通过这个映射成为 lambda 代数，那个代数通过这个映射成为 lambda 代数，所以，或者换个说法，如果你把这些看作生活在这个东西的 spec 上的东西的族，它们只有在你在基上做某种形式变量替换之后才匹配得上。所以这就是所谓的镜像映射，对，尽管先验地 M 可能只是一个辛流形，而 M check 应该是一个代数簇。

**[00:31:57–00:33:34]** §3 镜像对称猜想 · 正文

> This is, I guess, the best way to phrase mirror symmetry would be for certain pairs of varieties which we've identified should be mirror, the conjecture is that this should be true. Not necessarily, no. Yes. Well, since, okay, so maybe I should, there are, I mean, so there are mirrors, for example, to all Calabi-Yau and Fano hypersurfaces in toric varieties, which is a pretty large class of things. There's a big list which physicists compiled of things that maybe aren't quite hypersurfaces or...

我想，表述镜像对称的最好方式大概是：对于某些我们已经认定应该互为镜像的簇对，猜想是这应该成立。不一定，不是。对。嗯，那么，好吧，所以也许我应该，有，我是说，那么，有镜像，例如，对所有环面簇中的 Calabi–Yau 和 Fano 超曲面都有镜像，这是一类相当大的东西。物理学家整理了一份大清单，里面是一些也许不完全是超曲面或者……的东西。

**[00:33:34–00:34:39]** §3 镜像对称猜想 · 正文

> sub-varieties of toric varieties but maybe a quotient followed by blow-ups and things. There are many directions in which it generalizes. This is also not the most general formulation even of closed string mirror symmetry as we'll see hopefully next lecture. If M is, rather than a compact manifold, is a non-compact symplectic manifold, a Liouville manifold, then here one has to put symplectic cohomology, and here one still has tangential cohomology. So, I mean, there are very many conjectural examples and directions in which it can be generalized. No, not in complete generality, no. I don't know if it's, so for example,

环面簇的子簇，但也许是先取一个商，然后再做爆破之类。它在许多方向上都有推广。这甚至也不是闭弦镜像对称最一般的表述，希望下节课我们会看到这一点。如果 M 不是紧流形，而是非紧辛流形，一个 Liouville 流形，那么这里必须放入辛上同调，而这里仍然是切向上同调。所以，我是说，有很多猜想性的例子和可以被推广的方向。不，不是完全一般的情形，不。我不知道是不是——所以，比如说，

**[00:34:39–00:35:09]** §3 镜像对称猜想 · 正文

> mirror symmetry seems to be mostly about something happening in families. So here we have some family of varieties over this lambda, spec of lambda. You can think of it as a family of complex varieties over spec of lambda. And this family should have some very nice degeneration at sort of the...

镜像对称似乎主要是关于在族中发生的事情。所以这里我们有某个族，参数为 lambda，即 spec of lambda。你可以把它想成 spec of lambda 上的一族复簇。而这个族应当在某种……处有一个非常好的退化。

**[00:35:09–00:36:18]** §3 镜像对称猜想 · 正文

> when you work over lambda naught you should be able to plug a singular fiber back into the middle of this family and that fiber should have a certain nice form maximally unipotent monodromy and not all varieties have degenerations that look like that so those for example one shouldn't expect to have mirrors although there are some Some cases in the physics literature where it's conjectured that nevertheless some version of mirror symmetry holds for some that don't have degenerations like that. So there's a big unknown landscape. Yes. That's right. And for example, we'll very soon see examples where M is mirror to a Landau-Ginzburg model.

当你在 lambda naught 上工作时，你应该能够把一条奇异纤维插回这个族的中间，并且那条纤维应该具有某种很好的形式，即最大幂幺单值化，而且并非所有簇都有看起来那样的退化，所以那些……例如，人们不应期待它们有镜像，尽管在物理文献中有一些情形被猜想：对于那些没有这种退化的簇，镜像对称的某种版本仍然成立。所以这是一片巨大的未知领域。对。没错。而且例如，我们很快就会看到 M 的镜像是一个 Landau–Ginzburg 模型的例子。

**[00:36:21–00:36:51]** §3 镜像对称猜想 · 正文

> So rather than just a variety, it's one of these things with a function on it. So here one had, you know, quantum cohomology of M should be tangential cohomology of M check, quantum cohomology of M check should be tangential cohomology of M. It should be somehow transitive. And here one also expects a statement like that, but the way one defines the A model here and the A model here is completely different.

所以它不只是一个簇，而是这种带有一个函数的东西。所以这里本来有，你知道，M 的量子上同调应该是 M 的切向上同调，检查一下，M 的量子上同调，检查一下，应该是 M 的切向上同调。它应该以某种方式具有传递性。而这里人们也期待一个类似的陈述，但在这里定义 A 模型的方式，和这里定义 A 模型的方式，是完全不同的。


## §4 镜像映射与形变

**[00:36:53–00:37:46]** §4 镜像映射与形变 · 正文

> So yeah, there are many strange things. Yeah, I mean... Yeah, I mean, I guess most examples one talks about mirror symmetry for are algebraic Kähler varieties. I'm not sure if... Well, I guess there probably are some examples of symplectic tori that maybe have mirrors that aren't necessarily...

所以对，有很多奇怪的东西。对，我是说……对，我是说，我猜大多数人们谈论镜像对称的例子都是代数 Kähler 簇。我不确定是否……嗯，我猜大概有一些辛环面的例子，它们的镜像也许不一定是……

**[00:37:46–00:39:20]** §4 镜像映射与形变 · 正文

> algebraic, but yeah, there are very few examples going outside the world of just algebraic varieties with their Kähler forms, where much is known. Okay, and so, by the way, since the question was asked about this automorphism of lambda, in the cases that I know, often the mirror map comes from an automorphism of formal power series sitting inside lambda, which is then lifted to an automorphism of lambda, and there is some ambiguity in the choice of that lift. But the automorphism of formal power series is well defined, or something in that vein. Just in case that helps it seem less...

代数的，但对，走出仅仅带有 Kähler 形式的代数簇这一范围、并且已知很多的例子非常少。好，那么，顺便说一下，既然问题问到了 lambda 的这个自同构，在我已知的情形中，镜像映射常常来自位于 lambda 内部的形式幂级数的一个自同构，然后它被提升为 lambda 的一个自同构，而该提升的选择存在一些歧义。但形式幂级数的自同构是良定义的，或者类似的说法。只是万一这能让它看起来不那么……

**[00:39:21–00:40:03]** §4 镜像映射与形变 · 正文

> less massive, this sort of choice of this automorphism. No, because this, I mean, an automorphism here just has to send, well, there has to be some kind of continuity with respect to the filtration by powers of t. It's essentially determined by sending t to some formal power series whose leading order term is some multiple of t.

不那么庞大，这种对这个自同构的选择。不，因为，我是说，这里的自同构只需要把……嗯，必须关于按 t 的幂给出的滤过有某种连续性。它本质上由把 t 送到某个形式幂级数所决定，该形式幂级数的首项是 t 的某个倍数。

**[00:40:09–00:42:07]** §4 镜像映射与形变 · 正文

> Yes, so this, the point is that this, it comes from the same line of reasoning as showing that this lambda is algebraically closed, that T has arbitrary, you know, roots in a, I can explain that more. I guess that's a vague way to start a sentence. Compare what I was talking about in the first lecture. We have this moduli space of symplectic structures, which you should think of as spec of this coefficient field lambda. This moduli space of... Sorry, I should really be saying that this map's inside here. So we have this automorphism of our ground field lambda down here, and then this is...

对，所以这，关键是这，它来自与证明这个 lambda 是代数闭的相同的推理路线，即 T 有任意的，你知道，在 a 中的根，我可以再多解释一些。我猜这是一个开始句子的模糊方式。比较我在第一讲中谈到的内容。我们有这个辛结构的模空间，你应该把它想成这个系数域 lambda 的 spec。这个……的模空间……抱歉，我真正应该说这个映射在这里面。所以我们这里有我们的基域 lambda 的这个自同构，在这儿下面，然后这是……

**[00:42:07–00:43:52]** §4 镜像映射与形变 · 正文

> giving us some family of symplectic structures. In fact, this is whatever our caliform is and then scalings of it. And here this is giving us some family of complex structures somehow because our variety is defined over lambda. One can think of this as giving a map from spec lambda into complex moduli space. And in this picture, so another thing I said in the first lecture was in some sense there's this extended symplectic moduli space which is isomorphic to quantum cohomology and the tangent space to our base maps into here from this map here similarly there's an extended complex moduli space and the tangent vector in here maps to the class of the symplectic form

给我们带来某个辛结构族。事实上，这就是我们的 caliform〔?〕无论是什么，然后再取它的缩放。而这里，这以某种方式给我们带来某个复结构族，因为我们的簇是定义在 lambda 上的。可以把它想成给出从 spec lambda 到复模空间的一个映射。在这幅图景中，那么我在第一讲里说过的另一件事是，在某种意义上存在这个扩张的辛模空间，它同构于量子上同调，而我们底空间的切空间通过这里的这个映射映入这里；类似地，存在一个扩张的复模空间，而这里的切向量映到辛形式的类

**[00:43:56–00:44:31]** §4 镜像映射与形变 · 正文

> in degree two quantum cohomology, and here, this is the algebraic analog of the Kodaira-Spencer map. So somehow this, our theory itself, our quantum cohomology, or tangential cohomology, contains informations about deformations of itself, of the symplectic structure, or of the complex structure.

在二次量子上同调中；而这里，这是 Kodaira–Spencer 映射的代数类比。所以不知怎么地，这个，我们的理论本身，我们的量子上同调，或 tangential cohomology，包含着关于它自身形变、辛结构形变或复结构形变的信息。

**[00:44:31–00:45:06]** §4 镜像映射与形变 · 正文

> and on the complex side this is identified with the Kodaira-Spencer map which is well known to describe first order deformations of complex structure and on the symplectic side it takes this vector T del del T and sends it to the class of the symplectic form omega. So with this additional bit of information we can start getting, writing down some interesting examples.

而在复侧，这被等同于 Kodaira–Spencer 映射，众所周知它描述复结构的一阶形变；在辛侧，它取这个向量 T del del T，并把它送到辛形式 omega 的类。所以有了这一点额外的信息，我们就可以开始得到、写下一些有趣的例子。

**[00:45:30–00:46:08]** §4 镜像映射与形变 · 正文

> Sorry, yes, that was very imprecise. I should have said of M, of M check, that, yeah, it is on the M side, we're talking about a moduli space of symplectic structures parameterized by spec of lambda. This corresponds to some fixed symplectic form and its scale, scales, by just multiplying it by a constant.

抱歉，对，那非常不精确。我本应该说 M 的、M check 的，那个，对，是在 M 这一侧，我们谈的是由 spec of lambda 参数化的辛结构的模空间。这对应于某个固定的辛形式以及它的缩放，缩放，就是把它乘以一个常数。

**[00:46:09–00:47:31]** §4 镜像映射与形变 · 正文

> and over on this side we have some moduli space of complex structures on M check and we have some which is the same as a family of well we're given a family of varieties over this lambda which one can think of as a map from spec of lambda into the moduli space of complex structures on this variety but this is somehow maybe a bit of motivation The main point here is that the class of the symplectic form in quantum cohomology corresponds to the Kodaira-Spencer class of T del del T in tangential cohomology under this map here. And this will allow us to get more control on what it means for these guys to be equivalent and write down some...

而这一侧，我们有 M check 上复结构的某个模空间，我们有某个……这等于一族……嗯，我们给定这个 lambda 上的一族簇，可以把它想成从 spec of lambda 到该簇上复结构模空间的一个映射，但这大概算是一点动机。这里的要点是，辛形式在量子上同调中的类，在这个映射下，对应于 tangential cohomology 中 T del del T 的 Kodaira–Spencer 类。这将使我们能更好地控制这些东西等价意味着什么，并写下一些……


## §5 环面与椭圆曲线

**[00:47:31–00:49:14]** §5 环面与椭圆曲线 · 例

> explicit consequences so here's a not very interesting example M is the torus in this case quantum cohomology is just an exterior algebra on two generators over this so this is exterior algebra this is Novikov field which is just the same thing as the usual cohomology of the torus that's because There are no J-holomorphic spheres, no non-constant J-holomorphic spheres mapping into the torus. Therefore, the quantum cup product doesn't get deformed from the classical cup product. The mirror to this is a smooth elliptic curve over the Novikov field lambda, and one can compute that actually

明确的推论。所以这里有一个不太有趣的例子：M 是环面。在这种情况下，量子上同调就是两个生成元上的外代数，系数在这个……所以这是外代数，这是 Novikov 域，它和环面的通常上同调是完全一样的。那是因为不存在 J-全纯球面，不存在映入环面的非常值 J-全纯球面。因此，量子杯积不会被经典杯积形变。它的镜像是在 Novikov 域 lambda 上的光滑椭圆曲线，而人们实际上可以算出

**[00:49:15–00:50:06]** §5 环面与椭圆曲线 · 例

> Again, this tangential cohomology doesn't contain very much information about which particular elliptic curve we're taking. It also is isomorphic to an exterior algebra on two generators. So for example, you could think, so in analytic language, for a smooth elliptic curve over C, well, the holomorphic tangent bundle to the elliptic curve is trivial.

再一次，这个 tangential cohomology 并不包含很多关于我们取的是哪一条具体椭圆曲线的信息。它同样同构于两个生成元上的外代数。比如，你可以想，在解析的语言下，对于 C 上的光滑椭圆曲线，嗯，椭圆曲线的全纯切丛是平凡的。

**[00:50:13–00:50:47]** §5 环面与椭圆曲线 · 例

> with a global section del del z and the cohomology of the structure sheaf has rank 2 and we get an exterior algebra on the generators dz bar del del z if we work with Dolbeault cohomology for example or one can work with whatever other version of sheaf cohomology in this case. Okay.

带有一个整体截面 del del z，而结构层的上同调秩为 2，并且我们得到生成元 dz bar del del z 上的外代数，如果我们例如使用 Dolbeault 上同调的话，或者在这个情形下也可以用任何其他版本的层上同调。好。

**[00:50:48–00:52:03]** §5 环面与椭圆曲线 · 例

> so that didn't actually contain very much interesting information which so over for the elliptic curve the open string invariants are much more interesting also the higher genus Gromov-Witten invariants higher genus version of mirror symmetry is also much more interesting but I'm not going to talk about that as far as closed string invariants are concerned go, it's pretty boring. So next example, M is CP1, and we saw earlier that the quantum cohomology of CP1, rather than being lambda of Z mod Z squared, as the classical cohomology of CP1 is, here the quantum cup product of two point classes is a fundamental class because of the J-holomorphic sphere, which is just the...

所以那其实并没有包含多少有趣的信息，那么，对椭圆曲线来说，开弦不变量要有趣得多；还有更高亏格的 Gromov–Witten 不变量、更高亏格版本的镜像对称也要有趣得多，但我不打算讲那个；就闭弦不变量而言，它挺无聊的。那么下一个例子，M 是 CP1，我们之前也看到，CP1 的量子上同调并不像 CP1 的经典上同调那样是 lambda of Z mod Z squared，在这里，两个点类的量子杯积是一个基本类，因为那条 J-全纯球面，它恰好就是……


## §6 CP1 的镜像 Landau-Ginzburg 模型

**[00:52:04–00:52:49]** §6 CP1 的镜像 Landau-Ginzburg 模型 · 例

> the fundamental class of CP1. And that gives z squared equals t times the identity, rather than zero. So the mirror here is a Landau-Ginzburg model. It's spec of lambda of z, z inverse, with w check, tz plus tz inverse. So this is an affine guy. It also has isolated singularities.

CP1 的基本类。于是这给出 z squared 等于 t 乘单位元，而不是零。所以这里的镜像是 Landau–Ginzburg 模型。它是 lambda of z, z inverse 的 spec，配上 w check，tz 加 tz inverse。所以这是一个仿射的东西。它也有孤立奇点。

**[00:52:52–00:53:39]** §6 CP1 的镜像 Landau-Ginzburg 模型 · 例

> So we get the Jacobian ring of W check, which you can check is, so dwt minus tz to the minus 2, t is invertible, which is why it was nice that we work over lambda rather than lambda naught, so this is just lambda of z mod z squared equals 1.

所以我们得到 W check 的 Jacobian 环，你可以验证它是，嗯，dwt 减 tz 的负 2 次方，t 是可逆的，这就是为什么我们在 lambda 而不是 lambda naught 上工作会很好，所以这就只是 lambda of z mod z squared 等于 1。

**[00:53:49–00:54:26]** §6 CP1 的镜像 Landau-Ginzburg 模型 · 例

> and the identification with quantum cohomology of CP1 is, well, Kodaira-Spencer class of T del del T equals T del del T W check, which is TZ plus TZ inverse, which Z inverse equals Z in this tangential cohomology.

而它与 CP1 的量子上同调的等同是，嗯，T del del T 的 Kodaira–Spencer 类等于 T del del T W check，也就是 TZ 加 TZ inverse，其中 Z inverse 在这个 tangential cohomology 里等于 Z。

**[00:54:32–00:56:59]** §6 CP1 的镜像 Landau-Ginzburg 模型 · 例

> So we get 2TZ. And so we get the two rings are isomorphic, where this map sends Z to 2TZ. So this corresponds to the point class in our quantum cohomology, which is cohomologous to the symplectic form. and this corresponds to the Kodaira-Spencer class on this side and then we also have an automorphism of the base ring, lambda, which sends T to 4T squared and one can check that this diagram of algebra is commutes. So now, a more non-trivial example. So, yeah, so we also need to know where T goes.

于是我们得到 2TZ。于是我们得到这两个环是同构的，其中这个映射把 Z 送到 2TZ。所以这对应于我们量子上同调中的点类，它与辛形式上同调等价。而这一侧对应于这一侧的 Kodaira–Spencer 类，然后我们还有基环 lambda 的一个自同构，它把 T 送到 4T squared，并且可以验证这个代数图表是交换的。那么现在，一个更非平凡的例子。那么，对，所以我们还需要知道 T 被送到哪里。

**[00:56:59–00:58:21]** §6 CP1 的镜像 Landau-Ginzburg 模型 · 例

> and T maps to 2T squared, 4T squared, thank you, which then maps into here by the obvious inclusion map and Z maps to 2TZ here and in particular Z squared maps to 4T squared times Z squared which gets identified with 4T squared, and on this side, T mapped to 4T squared. I mean, so, this looks very, very trivial. We'll see later why these identifications should be made in this way. This one, yes. This one down here, I just told you what the mirror map was that made this way. Yes, this one is, yes. That's because this is the Kodaira-Spencer class on this side.

而 T 映到 2T squared，4T squared，谢谢，然后它通过明显的包含映射映入这里，而 Z 在这里映到 2TZ，特别地 Z squared 映到 4T squared 乘以 Z squared，它被等同为 4T squared；而这一边，T 映到 4T squared。我是说，所以，这看起来非常非常平凡。我们之后会看到为什么这些等同应该以这种方式来做。这一个，对。下面这一个，我刚才告诉过你们镜像映射是什么，它是这样定的。对，这个是，对。那是因为这是这一侧的 Kodaira–Spencer 类。


## §7 Fano 超曲面与商构造

**[00:58:21–01:00:00]** §7 Fano 超曲面与商构造 · 定义

> and this is the class of the symplectic form on this side. So now let's look at the case of a smooth degree A hypersurface in CPN plus one with the standard symplectic form. And we're going to look at the monotone Fano case that the degree is less than or equal to N plus one. Then the mirror, first I need to tell you M check twiddle is, oops, n plus two dimensional affine space over our coefficient field lambda and we'll call the coordinate functions u1 through un plus two w check

而这是这一侧辛形式的类。那么现在让我们看 CPN plus one 中一个光滑的次数为 A 的超曲面、带标准辛形式的情形。我们要看单调 Fano 情形，即次数小于或等于 N 加 1。那么镜像，首先我需要告诉你们，M check twiddle 是，哎，我们的系数域 lambda 上的 n 加 2 维仿射空间，我们会把坐标函数叫做 u1 到 un 加 2，w check

**[01:00:00–01:00:57]** §7 Fano 超曲面与商构造 · 定义

> bundle, so again we have an affine thing, W check twiddle looks like that, so this is a Landau-Ginzburg model as I've defined it, but it's not exactly the mirror to a smooth degree A hypersurface. To do that we have to quotient it by a certain group, which we call gamma, and it's the kernel of the sum map from Z mod A to the N plus 2.

bundle，所以再次，我们有一个仿射的东西，W check twiddle 看起来像那样，所以这是我按定义所说的 Landau–Ginzburg 模型，但它并不恰好是光滑的次数为 A 的超曲面的镜像。要做到这一点，我们必须对它取某个群的商，我们把这个群叫做 gamma，它是从 Z mod A 到 N 加 2 的和映射的核。

**[01:00:57–01:03:06]** §7 Fano 超曲面与商构造 · 定义

> mapping to Z mod A, which acts on M tilde check via the A-th roots of unity, multiplying the coordinate functions UI. So note that W tilde check is gamma invariant. that's because since we're multiplying by a-th roots of unity these guys don't change when we multiply ui by an a-th roots of unity and since we're taking the kernel of the sum map here this product of all n plus two of them also doesn't change when we multiply them by a-th roots of unity as long as their sum is zero so we define m check

映射到 Z mod A，它通过 A 次单位根作用在 M tilde check 上，把坐标函数 UI 乘以这些单位根。所以注意 W tilde check 是 gamma 不变的。这是因为，既然我们乘以 a 次单位根，当我们把 ui 乘以 a 次单位根时，这些不变；而既然我们在这里取和映射的核，所有 n 加 2 个的这个乘积，当我们把它们乘以 a 次单位根时也不变，只要它们的和为零。所以我们定义 m check

**[01:03:11–01:04:52]** §7 Fano 超曲面与商构造 · 定义

> to be the quotient of m tilde check by this group gamma, w check to be the induced superpotential from w check, w tilde check. No, that's correct. This is overkill in the case of... Yeah, this is... Yeah. There are even different dimensions. That's correct. Yes. Yes. And I guess later, I guess this will become clearer when we talk about the open string things, homological mirror symmetry. There we'll say, you know, two things are equivalent.

定义为 m tilde check 对这个群 gamma 的商，w check 为从 w check、w tilde check 诱导得到的超势。不，那是对的。这在……的情形下是大材小用。对，这是……对。甚至有不同的维数。那是对的。是的。是的。而且我猜后面，我猜当我们谈论开弦的东西、同调镜像对称时，这会变得更清楚。在那里我们会说，你知道，两个东西是等价的。

**[01:04:52–01:05:30]** §7 Fano 超曲面与商构造 · 定义

> two varieties, for example, should be equivalent if they have the same category of coherent sheaves on them. And then they will give rise to the same theory. Alright, so I need to tell you what we do about this taking a quotient. Somehow that's not the point of the computation I want to do because it turns out to only involve the very simple part of that guy. So I'll just tell you that

两个簇，举例来说，如果它们上面有相同的凝聚层范畴，就应该是等价的。然后它们会给出相同的理论。好，所以我需要告诉你们，对于这个取商我们怎么办。不知怎么，那不是我想做的这个计算的重点，因为结果它只涉及那个东西非常简单的部分。所以我只告诉你


## §8 雅可比环与 Kodaira-Spencer 类

**[01:05:30–01:06:29]** §8 雅可比环与 Kodaira-Spencer 类 · 正文

> The correct tangential cohomology of this guy contains a copy of tangential cohomology of this guy, which is much easier to define the gamma-equivariant part of it, which is the Jacobian ring of this. Gamma-equivariant part of the Jacobian ring of this guy. W tilde, check. And what is the Jacobian ring? It's this guy, gamma-equivariant part mod gamma-equivariant part of that, ideal.

这个东西的正确的 tangential 上同调包含这个东西的 tangential 上同调的一个拷贝，其中它的 gamma 等变部分定义起来要容易得多，这个 gamma 等变部分就是这个东西的雅可比环。这个东西的雅可比环的 gamma 等变部分。W tilde, check。那么什么是雅可比环？就是这东西，gamma 等变部分 模 那个的 gamma 等变部分，那个理想。

**[01:06:41–01:07:34]** §8 雅可比环与 Kodaira-Spencer 类 · 正文

> So what is the equivariant part of this polynomial ring? It's exactly generated by the monomials that make up this function W tilde check, which we saw were invariant under gamma. And then, what is this ideal? Well, so del del ui of the leading term gives that, del del ui of the next term gives...

所以这个多项式环的等变部分是什么？它恰好由构成函数 W tilde check 的那些单项式生成，而我们看到这些单项式在 gamma 下不变。然后，这个理想是什么？嗯，所以首项的 del del ui 给出那个，下一项的 del del ui 给出……

**[01:07:35–01:09:22]** §8 雅可比环与 Kodaira-Spencer 类 · 正文

> this so when we quotient out by these guys multiplying this by ui gives us that these two generators of this ring here are proportional and taking the product of all these guys over all i from 1 to n plus 2 we get taking the product of all these guys we get each term n plus one times, because there's exactly one of these guys that it's left out of, and then taking the product of all these guys, we get a to the n plus two, t to the n plus two, u one, u n plus two, to the a minus one. Okay? So, and this is another relation in this ideal.

这个，所以当我们对这些东西取商时，把这个乘以 ui 就告诉我们，这个环这里的这两个生成元成比例；而把所有这些东西从 i 等于 1 到 n 加 2 取乘积，我们得到……把所有这些东西取乘积，我们得到每一项出现 n 加 1 次，因为恰好有一个这样的东西被漏掉；然后对所有这些东西取乘积，我们得到 a 的 n 加 2 次方，t 的 n 加 2 次方，u one，u n 加 2，的 a 减 1 次方。好吗？所以，而这是这个理想里的另一个关系。

**[01:09:22–01:10:23]** §8 雅可比环与 Kodaira-Spencer 类 · 正文

> the part that's gamma equivariant, the part involving just these monomials. So the Jacobian ring of this guy, well, since all these generators are some multiple of this guy, multiplying by some invertible element, we can just forget about all these generators, and then we have this one relation on the remaining generator that generates everything. So we get this ring.

gamma 等变的部分，只涉及这些单项式的部分。所以这个东西的雅可比环，嗯，既然这些生成元中的每一个都是这个东西的某个倍数，乘以某个可逆元，我们可以干脆忘掉所有这些生成元，然后我们在剩下的那个生成一切的生成元上有一条关系。所以我们得到这个环。

**[01:10:25–01:11:20]** §8 雅可比环与 Kodaira-Spencer 类 · 正文

> and what's Kodaira-Spencer of this vector field T del del T, sorry, it's sum from i equals 1 to n plus 2, T ui to the a, which in the Jacobian ring is equal to n plus 2 divided by a u. Alright, so I should have said this, this capital u is the generator u1 through un plus 2.

而这个向量场 T del del T 的 Kodaira-Spencer 是什么，抱歉，是从 i 等于 1 到 n 加 2 的求和，T ui 的 a 次方，它在雅可比环里等于 n 加 2 除以 a u。好，所以我该说过，这个大写 u 是生成元 u1 到 un 加 2。

**[01:11:20–01:13:20]** §8 雅可比环与 Kodaira-Spencer 类 · 正文

> multiplied together. Okay? So we get this Jacobian ring with this presentation and this special element in it that's the Kodaira-Spencer class. So on the symplectic side, we have this quantum cohomology of this M. So we take Fermat representative of this degree A hypersurface. And now note that the dual of gamma, which is Z mod A to the N plus 2, mod the diagonal element, the diagonal embedding of Z mod A, acts on this guy again by multiplying coordinates by AF roots of unity. Quantum cohomology of M, one can check, sorry, the gamma star equivariant part of quantum cohomology of M is generated by

乘在一起。好？所以我们得到了这个 Jacobian 环，有这种表示，并且其中有这个特殊元素，就是 Kodaira–Spencer 类。那么在辛的一侧，我们有这个 M 的量子上同调。所以我们取这个次数为 A 的超曲面的 Fermat 代表。现在注意，gamma 的对偶，也就是 Z mod A 的 N 加 2 次方，模掉对角元素，即 Z mod A 的对角嵌入，再次通过将坐标乘以 A 次单位根作用在这个家伙上。M 的量子上同调，可以验证，抱歉，M 的量子上同调的 gamma star 等变部分由……生成


## §9 量子上同调与 27 条直线

**[01:13:21–01:13:59]** §9 量子上同调与 27 条直线 · 例

> the hyperplane class so the cohomology of M has extra generators in it in middle dimension by the Lefschetz hyperplane theorem but none of those are equivariant and all that all that remains in the gamma star equivariant part is things that got restricted from the ambient projective space the hyperplane class D and

超平面类，所以由 Lefschetz 超平面定理，M 的上同调在中间维数有额外的生成元，但那些都不是等变的，而在 gamma star 等变部分中剩下的，都是从环绕射影空间限制过来的东西，超平面类 D 和

**[01:14:06–01:14:54]** §9 量子上同调与 27 条直线 · 例

> I just need to tell you that the symplectic form we want to choose here is n plus 2 times the hyperplane class. You can think about it as Poincaré dual to the union of all the coordinate hyperplanes, of which there are n plus 2. And now we have an algebra isomorphism between this quantum cohomology, that's part of it, and the tangential cohomology, that's the equivariant part of it, which sends...

我只需要告诉你，我们这里要取的辛形式是 n 加 2 乘以超平面类。你可以把它想成所有坐标超平面的并的 Poincaré 对偶，而这样的坐标超平面有 n 加 2 个。现在，我们在这个量子上同调（它的一部分）和那个 tangential cohomology（它的等变部分）之间有代数同构，它把……

**[01:15:00–01:16:34]** §9 量子上同调与 27 条直线 · 例

> the class of the symplectic form to the Kodaira-Spencer class of T del del T. In particular it sends a hyperplane class to 1 on n plus 2 times this Kodaira-Spencer class. And now we know from this presentation of our algebra up there and this form of the Kodaira-Spencer class what relation this guy satisfies in here and therefore what relation this guy must satisfy in quantum cohomology and that contains interesting information so I'll just tell you that this is the relation we get for the hyperplane class in quantum cohomology using these ideas so this is an interesting relation that

辛形式所在的类映到 T del del T 的 Kodaira–Spencer 类。特别地，它把超平面类映到 1/(n+2) 乘以这个 Kodaira–Spencer 类。现在，从上面那个代数的表示以及 Kodaira–Spencer 类的这个形式，我们知道这个家伙在这里满足什么关系，因此这个家伙在量子上同调里必须满足什么关系，而这包含了有趣的信息，所以我就告诉你，这就是我们用这些想法在量子上同调里对超平面类得到的关系，所以这是一个有趣的关系，它

**[01:16:34–01:17:52]** §9 量子上同调与 27 条直线 · 例

> contains non-trivial information about Gromov-Witten invariants of this guy. So you might, for example, take M to be the cubic surface in CP3. Then, of course, we want to know how many, that there are 27 lines on it, and we can compute that from this guy here. In fact, there's a modification that happens only in exactly this this degree which is that this guy actually has an extra term if a equals n plus one if a is in the highest Fano degree there's this extra term that has to be included there and what that influences doesn't influence the Jacobian ring since this is just a constant term but it does influence what the Kodaira-Spencer class is

包含关于这个家伙的 Gromov–Witten 不变量的非平凡信息。所以，例如你可以取 M 为 CP3 中的三次曲面。那么当然，我们想知道有多少条——它上面有 27 条直线——而我们可以从这个家伙这里算出来。事实上，有一个修正只在恰好这个次数下发生，那就是：如果 a 等于 n 加 1，如果 a 处于最高的 Fano 次数，那么这个家伙实际上有一个额外的项，必须在那里包含进去；而它所影响的东西并不影响 Jacobian 环，因为这只是一个常数项，但它确实影响 Kodaira–Spencer 类是什么

**[01:17:53–01:19:56]** §9 量子上同调与 27 条直线 · 例

> it adds a term minus a factorial n plus two t to the n plus two if a equals n plus one and the result over here is that you actually replace d by d plus a factorial t in this relation because d doesn't map to the Kodaira-Spencer class d plus a factorial times t does and maybe I'll maybe I'll just say that from this one can extract that the number of lines on the cubic surface is 27. I mean, not trivially. I mean, I can write it out, the proof. That might be nicer. So the quantum cohomology is a symplectic invariant and all cubic surfaces,

当 a 等于 n 加 1 时，它加上一项 $-a!(n+2)t^{n+2}$，而这里的结果是，你实际上在这个关系里把 d 换成 $d + a!\,t$，因为 d 并不映到 Kodaira–Spencer 类，而 $d + a!\,t$ 才映到。也许我就说，从这里可以推出三次曲面上的直线数目是 27。我的意思是，不是平凡地。我的意思是，我可以把证明写出来。那可能更好。所以量子上同调是辛不变量，而所有三次曲面


## §10 问答与结语

**[01:19:56–01:20:51]** §10 问答与结语 · 题外

> are symplectomorphic. There's an argument called Moser's theorem that, I mean, certainly they're all diffeomorphic, right? You can find a family connecting one to another and then there's a way of carrying the symplectic form along with that to any hypersurface in a variety. It's so...

是辛同胚的。有一个叫做 Moser 定理的论证，我的意思是，当然它们全都是微分同胚的，对吧？你可以找到一条连接一个到另一个的族，然后有一种办法把辛形式随着它带到簇中的任意超曲面上。它真是……

**[01:20:54–01:21:24]** §10 问答与结语 · 题外

> In Givental's work on mirror symmetry, he had some really great way of counting holomorphic spheres, and he found that exactly in this A equals N plus 1 case, you have an extra kind of way that spheres can break up that gives you an extra term in the recursion relation you have.

在 Givental 关于镜像对称的工作里，他有一种非常棒的方法来数全纯球面，而且他发现，恰好在 A 等于 N 加 1 的情形下，球面有一种额外的破裂方式，这会给你现有的递推关系增添一个额外的项。

**[01:21:24–01:22:33]** §10 问答与结语 · 题外

> that means you exactly have to add this guy. Then you would, your Kodaira-Spencer, so, since this is just a constant term, that would not change the computation of the Jacobian ring at all. But, when we compute this Kodaira-Spencer class, this deformation class, it gives us an extra non-trivial term in there. And if we don't include that, then the Kodaira-Spencer class does not match up to the symplectic class under this isomorphism here. So we would not get the right relation in quantum cohomology that this guy satisfies. So, right, I mean, it arose naturally in the proof for when Givental was addressing this case of

那意味着你必须正好加上这个东西。那么你的 Kodaira-Spencer，那么，因为这只是常数项，那根本不会改变 Jacobian 环的计算。但是，当我们计算这个 Kodaira-Spencer 类、这个形变类时，它会在其中给我们一个额外的非平凡项。而如果我们不包含它，那么在这个同构下，Kodaira-Spencer 类就无法与辛类对应上。这样我们就得不到这个东西在量子上同调中所满足的正确关系。所以，对，我是说，它在 Givental 处理这个情形的证明中自然地出现了，这个情形是

**[01:22:33–01:23:53]** §10 问答与结语 · 题外

> closed string mirror symmetry. It also arises very naturally in the proof of open string mirror symmetry, that there exactly in this case, there exactly has to be a term like this, which we'll see later. You calculate both sides, yes. Although you can also, I mean, I'm doing this example because it turns out that you can also Yes. Yes. I don't think so, no.

闭弦镜像对称。它在开弦镜像对称的证明中也非常自然地出现，在那里，正是这个情形中，必定存在这样一个项，我们稍后会看到。你计算两边，对。虽然你也可以，我是说，我做这个例子是因为结果表明你也可以……对。对。我不这么认为，不。

**[01:23:53–01:24:58]** §10 问答与结语 · 题外

> Right, but to prove it mathematically, it is an independent computation on both sides. Right, yeah, I mean, in that sense, I mean, it doesn't, it tells you what you're shooting for. I mean, mirror symmetry also inspired the, you know, the whole set of algebraic structures on the Gromov-Witten invariants that I've...

对，但要数学上证明它，两边是各自独立的计算。对，是的，我是说，从这个意义上说，我是说，它并不——它告诉你你的目标是什么。我是说，镜像对称还启发了，你知道，Gromov–Witten 不变量上的那一整套代数结构，也就是我……

**[01:24:58–01:26:12]** §10 问答与结语 · 题外

> that I've been talking about in previous lectures as well. I don't think they were ever expected remotely before mirror symmetry came along. And that is exactly how one calculates Gromov-Witten invariants in the end. So somehow the... Yes, correct. Yes. I mean, I'm not sure I've got a very good general answer for you except to say that...

在前几次讲座中也在谈论的那些。我不认为在镜像对称出现之前，它们曾有一丝被预期到。而这正是人们最终计算 Gromov–Witten 不变量的方式。所以不知怎么地……对，正确。对。我是说，我不确定我能给你一个很好的普遍回答，只能这么说……

**[01:26:13–01:26:41]** §10 问答与结语 · 题外

> Well, this is even more manifest when we do open string mirror symmetry, but on this side, M, if we quotiented M out by this symmetry gamma star, we would get some orbifold guy, and that guy would be equivalent to this M tilde check, W tilde check guy, without any quotienting by gamma.

嗯，当我们做开弦镜像对称时，这一点更加明显，但在这边，M，如果我们把 M 按这个对称性 gamma star 取商，我们会得到某个 orbifold（轨形）的东西，而那个东西会等价于这个 M tilde check、W tilde check 的东西，不需要按 gamma 取任何商。

**[01:26:41–01:27:15]** §10 问答与结语 · 题外

> and so there's always taking a cover is mirrored to taking a quotient. They're kind of reverse. And this is quite manifest when we do the open string world and then in the closed string world there's some, you check what is the correct, well, decategorification of the open string thing. Okay, I guess my time's up. I can explain this if anyone wants but maybe that's best left for...

所以总是有取覆盖对应于取商。它们有点互逆。这一旦我们在开弦的世界里做就比较明显，然后在闭弦的世界里有一些，你检查什么是正确的，嗯，开弦的东西的去范畴化。好，我想我的时间到了。如果有人想，我可以解释这个，但也许最好留到……

**[01:27:15–01:27:18]** §10 问答与结语 · 题外

> for afterwards. Okay, thank you.

留到之后。好，谢谢。
