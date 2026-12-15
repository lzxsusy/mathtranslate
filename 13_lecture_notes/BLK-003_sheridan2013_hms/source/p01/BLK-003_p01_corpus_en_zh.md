# Nick Sheridan, IAS 2013, Lectures on Homological Mirror Symmetry · 第 1 讲（1/11）— 英中对照

英文＝转写纠错稿，中文＝对照本专栏 HMS 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。
本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。


## §1 开场：B 模型、A 模型与 Gromov–Witten 不变量

**[00:00:15–00:01:45]** §1 开场：B 模型、A 模型与 Gromov–Witten 不变量 · 引子

> All right, so thanks very much for the invitation. It's going to be really fun. So I'm going to put, so I do notes on my computer so I can easily put them online so you can go look at them on that website if you want. Okay, so in this first talk, so since the plan is to have a few lectures and really like, You know, actually cover quite a bit of material about homological mirror symmetry. This first talk is going to be quite vague. I'm going to try and explain what homological mirror symmetry is about and give a summary of what kind of stuff we'll talk about. But it will be much more vague and less technical than the subsequent talks. Sorry if that feels like a waste of time. Okay, so we're going to be studying...

好，非常感谢邀请。这会非常有意思。那么我打算放，嗯，我在电脑上写笔记，这样我可以很方便地放到网上，你们想看的话可以去那个网站上看。好，那么在第一次讲座里，因为计划是讲几次课，而且真的，你知道，实际上要覆盖相当多关于同调镜像对称的内容。这第一次讲座会相当模糊。我会试着解释同调镜像对称到底是怎么回事，并概述我们将会讲些什么。但它会比后面的讲座模糊得多，技术性也没那么强。如果让你觉得这是浪费时间，很抱歉。好，那么我们将要研究……

**[00:01:45–00:02:44]** §1 开场：B 模型、A 模型与 Gromov–Witten 不变量 · 引子

> invariance of complex manifolds. So, okay, to a first approximation, M is going to be a smooth manifold. J is going to be an integrable complex structure. It's just an endomorphism of square minus one of the tangent bundle, which is integrable in the sense you know. And, of course...

复流形的不变性。那么，好，作为初步近似，M 将是一个光滑流形。J 将是一个可积复结构。它不过是切丛的一个平方为负一的自同态，你知道，这里的可积是这个意义下的。当然……

**[00:02:44–00:04:23]** §1 开场：B 模型、A 模型与 Gromov–Witten 不变量 · 引子

> later on they won't have to be smooth manifolds of course we can have other algebra geometric objects not even necessarily schemes there'll be other kinds of things coming up all right some running terminology invariants of a complex manifold we'll be studying various different kinds of invariants of these and these are called the B model So this terminology goes back to a paper by Witten, I think, but certainly won't be talking about that. So one example is the closed string B model, something like a Hodge structure or periods of holomorphic differential forms. Okay, so there are some...

之后它们当然不必是光滑流形，我们可以有别的代数几何对象，甚至不一定是概形，还会有其他种类的东西出现。好，一些常说的术语，复流形的不变量，我们会研究这些对象的各种不同种类的不变量，这些被称为 B 模型。这套术语我想可以追溯到 Witten 的一篇论文，但我们肯定不会讲那个。那么一个例子是闭弦 B 模型，像是 Hodge 结构或者全纯微分形式的周期之类的东西。好，那么有一些……

**[00:04:24–00:05:11]** §1 开场：B 模型、A 模型与 Gromov–Witten 不变量 · 引子

> invariance of a complex manifold, and those are the ones we'll mostly be studying in mirror symmetry. Then there's also what we're going to call the open string B model. This will be a category of coherent sheaves on M. So a coherent sheaf, safe for the, you know, if you're not...

复流形的不变性，这些是我们在镜像对称中主要会研究的。然后还有我们所谓的开弦 B 模型。这将是 M 上的凝聚层范畴。那么凝聚层，〔?〕，你知道，如果你不是……

**[00:05:12–00:06:28]** §1 开场：B 模型、A 模型与 Gromov–Witten 不变量 · 引子

> super happy with algebraic geometry to start off by thinking of complex submanifold equipped with a holomorphic vector bundle so this we will see later on in symplectic geometry in what sense that basically the the in string theory the closed string B model looks at deals with things that kind of Riemann surfaces with some kind of cylindrical ends, and you think of these ends as the strings, so they're kind of closed strings. And the open string B model looks at surfaces which have some kind of boundary conditions, and, well, maybe I should more accurately should draw it like this, and then your strings are kind of like going between the boundary conditions like that.

非常满意，可以一开始把它想成带有一个全纯向量丛的复子流形。这个我们之后在辛几何里会看到，在什么意义下，基本上，嗯，在弦论里，闭弦 B 模型考虑的是那种带有某种柱状端的 Riemann 曲面，你把这些端想成弦，所以它们算是闭弦。而开弦 B 模型考虑的是带有某种边界条件的曲面，嗯，也许我该更准确地画成这样，然后你的弦大概就像这样在边界条件之间穿行。

**[00:06:28–00:07:25]** §1 开场：B 模型、A 模型与 Gromov–Witten 不变量 · 引子

> So, I mean, you know, I've got no idea what this actually means, but that's, you know, we'll see when we do symplectic geometry, the invariants will actually at least look like this. Yeah. Okay. Alright, so these are the kinds of invariants of complex manifolds and complex geometry that we'll be looking at. Sorry, let me give myself a bit of room here. Get rid of that. Okay. So, a symplectic manifold, we have a...

所以，我是说，你知道，我完全不知道这到底是什么意思，但这就是，你知道，等我们做辛几何的时候会看到，这些不变量至少会看起来像这样。对。好。那么，这些就是我们会研究的复流形与复几何的那类不变量。抱歉，让我给自己腾点地方。把这个擦掉。好。那么，辛流形，我们有一个……

**[00:07:25–00:08:20]** §1 开场：B 模型、A 模型与 Gromov–Witten 不变量 · 引子

> Again, a smooth manifold, and rather than a complex structure, it's equipped with a symplectic form, which is a two-form on the manifold, which is required to be non-degenerate, meaning its top wedge power is a volume form, i.e. doesn't vanish anywhere, and closed.

同样是一个光滑流形，不过它不是带有复结构，而是带有一个辛形式，那是流形上的一个 2-形式，要求非退化，意思是它的最高次外幂是一个体积形式，也就是处处不为零，并且是闭的。

**[00:08:20–00:09:07]** §1 开场：B 模型、A 模型与 Gromov–Witten 不变量 · 引子

> So you can think about this closed condition as being kind of like the integrability condition for the complex structure. Invariants of symplectic manifolds we call the A-model. Again, as far as mathematicians are concerned, historical reasons, because this is what Witten called them in a paper a while ago. So examples of the A-model.

所以你可以把这个闭性条件想成有点类似于复结构的可积性条件。辛流形的不变量我们称为 A 模型。同样，就数学家而言，是出于历史原因，因为这是 Witten 不久前在一篇论文里对它们的称呼。那么，A 模型的例子。

**[00:09:23–00:10:30]** §1 开场：B 模型、A 模型与 Gromov–Witten 不变量 · 引子

> are the Gromov-Witten invariants, okay, so maybe Gromov-Witten invariants are not as familiar as Hodge structures and periods of differential forms, so these are counts of holomorphic curves in M and the way the symplectic form enters is these have to be weighted by E to the negative symplectic area, okay.

是 Gromov–Witten 不变量，好，那么也许 Gromov–Witten 不变量不像 Hodge 结构和微分形式的周期那样熟悉，所以这些是 M 中全纯曲线的计数，而辛形式进入的方式是这些曲线必须用 E 的负辛面积次幂来加权，好。

**[00:10:31–00:11:00]** §1 开场：B 模型、A 模型与 Gromov–Witten 不变量 · 引子

> So you might think this looks more like a complex invariant since we're looking at holomorphic curves. In fact, it turns out that these Gromov-Witten invariants only depend on a choice of almost complex structure, meaning an endomorphism of the tangent bundle with square minus one and no integrability condition. So the complex structure enters in a very flexible way.

所以你可能会觉得这看起来更像一个复不变量，因为我们看的是全纯曲线。事实上，这些 Gromov–Witten 不变量只依赖于一个殆复结构的选择，所谓殆复结构就是一个切丛的自同态，其平方为负一，且没有可积性条件。所以复结构以非常灵活的方式进入。

**[00:11:01–00:11:49]** §1 开场：B 模型、A 模型与 Gromov–Witten 不变量 · 引子

> The really important thing is the symplectic structure which tells you how to weight these counts of curves. That's a theorem you can prove. Any symplectic manifold has an almost complex structure like this. Is it easy to say how? I'll be able to say how in just a sec actually, or sketch how.

真正重要的是辛结构，它告诉你如何给这些曲线的计数加权。这是一个可以证明的定理。任何辛流形都有这样一个殆复结构。要说明怎么做容易吗？其实我马上就能说明怎么做，或者草拟一下怎么做。


## §2 开弦 B/A 模型、Kähler 结构与镜像对称的元陈述

**[00:11:50–00:12:52]** §2 开弦 B/A 模型、Kähler 结构与镜像对称的元陈述 · 正文

> So I know, well, maybe Tudor knows the exact title to you or... No, okay, so they're called topological twists of a more complicated object called a conformal field theory. So there's something like this which, as I understand it, is one of these things that's kind of difficult to really define mathematically.

所以我知道，嗯，也许 Tudor 知道确切标题，或者……不，好，它们被称为一个更复杂对象的拓扑扭曲，这个对象叫做共形场论。所以有类似这样的东西，据我理解，它是那种很难真正在数学上定义的东西之一。

**[00:12:52–00:13:24]** §2 开弦 B/A 模型、Kähler 结构与镜像对称的元陈述 · 正文

> and we're kind of not there to actually look at this thing itself but there are two kind of simpler things you can cook up out of it the A and the B models the A model turns out to have to do with symplectic geometry the B model turns out to have to do with complex geometry I can I'll after the talk I'll put it up on the website whatever the that paper is okay so these are the Gromov-Witten invariants so

而我们某种程度上并不是真的要去看这个东西本身，但你可以从中构造出两类更简单的东西，即 A 模型和 B 模型；A 模型结果与辛几何有关，B 模型结果与复几何有关。我可以……我会在报告之后把它放到网站上，不管那篇论文是什么，好。那么这些就是 Gromov–Witten 不变量，那么

**[00:13:28–00:15:09]** §2 开弦 B/A 模型、Kähler 结构与镜像对称的元陈述 · 正文

> some examples of Gromov-Witten invariants number of lines through two points in CPN so these are two generic points and of course I mean a complex line CP1 and of course this number is equal to one you also have number of lines on a cubic surface CP3 this is another famous Gromov-Witten invariant, 27 lines on a generic cubic surface. And then we have one that we're particularly interested in because it shows mirror symmetry in a very favorable light, which is ND, the number of degree D curves on quintic three-fold M in CP4. So this is a smooth degree 5 hypersurface in CP4. So we have...

Gromov–Witten 不变量的一些例子：CPN 中过两点的直线数目，所以这是两个一般点，当然我指的是复直线 CP1，当然这个数目等于一；你还有三次曲面 CP3 上的直线数目，这是另一个著名的 Gromov–Witten 不变量，一般三次曲面上的 27 条直线。然后我们有一个特别感兴趣的例子，因为它在非常有利的视角下展示了镜像对称，就是 ND，即 CP4 中五次三维流形 M 上次数为 D 的曲线数目。所以这是 CP4 中的一个光滑 5 次超曲面。所以我们有……

**[00:15:15–00:15:51]** §2 开弦 B/A 模型、Kähler 结构与镜像对称的元陈述 · 正文

> The first two numbers were computed at least before the... I think this was maybe computed in the 60s or something, and this is the 70s or 80s. Anyway, I mean, these had been known for some time at least. N3 is also some number that I haven't memorized. And then before mirror symmetry, the rest of these counts weren't known. And mirror symmetry fixed this in a very cool way. Sorry?

前两个数字至少是在……之前算出来的，我想这个也许是在 60 年代左右算出来的，而这个是在 70 年代或 80 年代。不管怎样，我的意思是，至少这些已经为人所知有一段时间了。N3 也是一个我没有背下来的数字。而在镜像对称之前，其余的这些计数是不知道的。镜像对称以一种非常酷的方式解决了这一点。抱歉？

**[00:15:52–00:17:26]** §2 开弦 B/A 模型、Kähler 结构与镜像对称的元陈述 · 正文

> Yes, yes. So the degree is the cohomology class, which in a hypersurface in CP4, the cohomology class of your symplectic form is Poincaré dual to a hyperplane section, say. So N1 has symplectic area 1, N2 has symplectic area 2, and so on. The sort of, the generating function, as Tom said, would really look like, so I guess to be consistent with that I should really write E to the, but in practice we really do write a generating function. The symplectic area appears in these exponents in the generating function there. We can substitute T, whatever, to get that formula, E to the minus one.

对，对。所以次数就是上同调类，而在 CP4 中的一个超曲面里，你的辛形式的上同调类可以说与一个超平面截面庞加莱对偶。所以 N1 的辛面积是 1，N2 的辛面积是 2，依此类推。那种……生成函数，正如 Tom 所说，看起来其实会像，所以我想为了与那保持一致，我其实应该写成 E 的……，但实践中我们确实会写一个生成函数。辛面积出现在那里生成函数中的这些指数里。我们可以代入 T，随便什么，来得到那个公式，E 的负一次方。

**[00:17:33–00:18:11]** §2 开弦 B/A 模型、Kähler 结构与镜像对称的元陈述 · 正文

> And I guess because there are people here who are interested in this invariant, I'll just say that for an open symplectic manifold, the closed string A model is symplectic cohomology, which is also a really interesting invariant, somewhat different from the Gromov-Witten invariants. But we even have a co-inventor. Okay, so that's the closed string A model. The open string A model...

我想，既然在座有人对这个不变量感兴趣，我就简单说一句：对于开辛流形，闭弦 A 模型是辛上同调，它也是一个非常有趣的不变量，与 Gromov–Witten 不变量有些不同。不过，我们甚至连共同发明人都在场。好，所以这就是闭弦 A 模型。开弦 A 模型……

**[00:18:21–00:19:29]** §2 开弦 B/A 模型、Kähler 结构与镜像对称的元陈述 · 正文

> is the Fukaya category, which maybe I should just say it's the subject of the next lecture rather than get into its technical details. But it's a very interesting symplectic invariant of a manifold. Okay. So for us, the symplectic and complex structures will come together in a Kähler structure.

就是 Fukaya 范畴，或许我干脆只说它是下一讲的主题，而不深入它的技术细节。但它是流形的一个非常有趣的辛不变量。好。那么对我们来说，辛结构和复结构将在 Kähler 结构中结合在一起。

**[00:19:29–00:20:42]** §2 开弦 B/A 模型、Kähler 结构与镜像对称的元陈述 · 正文

> on a manifold. So a manifold will have a symplectic form and a complex structure satisfying a compatibility condition that when you substitute, when you put J in, apply J to the first entry of the symplectic form omega, then you get a two-form, well, a two-tensor field, and this should be a Riemannian metric. So that's, so there are certainly, you know vast quantities of symplectic manifolds that don't admit any such structure and complex manifolds that don't admit any such structure but you know we're kind of in a you know for mirror symmetry at least these seem to be the ones that are most natural to study the ones where they come together and this is also how you you cook up and

在流形上。那么一个流形会有一个辛形式和一个复结构，满足一个相容性条件：当你代入、当你把 J 放进去，把 J 作用到辛形式 omega 的第一个变量上，你就得到一个二形式——嗯，一个二阶张量场，而它应当是一个 Riemann 度量。所以，确实有、你知道，大量辛流形不允许任何这样的结构，也有复流形不允许任何这样的结构，但你知道我们大致处在——你知道，至少对于镜像对称来说，这些似乎是最自然要研究的东西，也就是它们结合在一起的那些情形，而且这也是你如何构造出并……

**[00:20:42–00:21:45]** §2 开弦 B/A 模型、Kähler 结构与镜像对称的元陈述 · 正文

> complex structure compatible in the right sense with your symplectic form. Once you're given a symplectic form, you know that any manifold admits a Riemannian metric. Once you've cooked up a Riemannian metric, you can cook up an almost complex structure like this. Actually, maybe a more convincing thing for me to have said earlier on is that this This condition about the existence of a two-form whose top power is a volume form means the structure group of the tangent bundle of the manifold gets reduced to sp2n and that is homotopy equivalent to un. It's also homotopy equivalent to gl.

复结构以恰当的意义与你的辛形式相容。一旦给定辛形式，你知道任何流形都承认一个 Riemann 度量。一旦你构造出一个 Riemann 度量，你就可以像这样构造出一个殆复结构。其实，也许我早先更该说的是：这个关于存在一个二形式、其最高次幂是体积形式的条件，意味着流形的切丛的结构群约化到 sp2n，而它与 un 同伦等价。它也与 gl 同伦等价。

**[00:21:45–00:23:54]** §2 开弦 B/A 模型、Kähler 结构与镜像对称的元陈述 · 正文

> in C, I guess, whatever you need to reduce the structure group to to get an almost complex structure on there. Okay, so we've said the kinds of, so we're looking at complex manifolds and their invariants, closed string and open string B model, symplectic manifolds and their invariants, closed string and open string. So now we can state what sort of a meta mirror symmetry statement that there exist pairs of spaces so these won't always be smooth manifolds but that's a good case to think of to start with and then equivalences in whatever sense of the word is appropriate so the A model the symplectic invariance on M which only depend on the symplectic form omega

在 C 中，我想，就是你需要把结构群约化到的任何东西，以便在那里得到一个殆复结构。好，那我们已经说了这些种类，所以我们在看复流形及其不变量，闭弦与开弦 B 模型，辛流形及其不变量，闭弦与开弦。那么现在我们可以陈述某种元镜像对称的断言：存在成对的空间——这些不一定是光滑流形，但那是一个很好的起点例子——然后在任何恰当意义下的等价，即 M 上的 A 模型，那个只依赖于辛形式 omega 的辛不变量……

**[00:23:54–00:24:40]** §2 开弦 B/A 模型、Kähler 结构与镜像对称的元陈述 · 正文

> they don't depend on the complex structure, is equivalent to the B model on the mirror manifold. So we call these manifolds mirror to each other, and so mirror symmetry basically says that the symplectic and complex invariants get swapped between these two kinds of manifolds. Okay, so let's make sure I've got...

它们不依赖于复结构，等价于镜像流形上的 B 模型。所以我们称这些流形互为镜像，那么镜像对称基本上就是说，辛不变量和复不变量在这两类流形之间被互换。好，那我们确认一下我有没有……


## §3 模空间、复化辛结构与镜像映射

**[00:24:46–00:25:55]** §3 模空间、复化辛结构与镜像映射 · 正文

> Okay, so of course, symplectic and complex structures come in families. So we'll call script M for moduli space, M-symp of M, to be the space of symplectic structures on M up to equivalence, which of course means a diffeomorphism respecting the symplectic form in the obvious way. And similarly,

好，当然，辛结构和复结构都以族的形式出现。所以我们用花体 M 表示模空间，M-symp of M 是 M 上辛结构的等价类空间，这里的等价当然是指一个以显然的方式保持辛形式的微分同胚。类似地，

**[00:26:07–00:26:56]** §3 模空间、复化辛结构与镜像映射 · 正文

> I'll denote by M subcomplex the manifold, the space of complex structures up to equivalence. And now I want to make the statement that this equivalence of A and B models should hold in families. Yes, yes, so in fact we'll see they locally, in the cases we're interested in, they have the structure of a manifold of a certain dimension.

我会用 M subcomplex 表示流形——表示复结构的等价类空间。现在我想陈述：A 模型与 B 模型的这种等价应该在族上成立。对，对，所以事实上我们会看到，在局部，在我们感兴趣的情形中，它们具有某个维数的流形的结构。

**[00:26:56–00:29:21]** §3 模空间、复化辛结构与镜像映射 · 正文

> which I'll tell you what it is. Yeah, okay, so I probably should, you're right. So in fact, we really want to look at sort of complexified symplectic structures on M. So what does that mean? That means we need a symplectic form together with another two-form B, and we want to weight, we actually want to weight our counts of curves by the symplectic area of U, that's the homology class of that term, together with a complex term E to the IB of U. I guess very quickly I'm going to stop caring about the B field until much later on.

这个我会告诉你是什么。对，好，所以我大概应该……你说得对。所以事实上，我们真的很想考察 M 上某种复化辛结构。那么这是什么意思？这意味着我们需要一个辛形式，以及另一个二形式 B，而我们想加权，我们实际上想用 U 的辛面积——那是该项的同调类——再加上一个复项 E to the IB of U，来给我们的曲线计数加权。我想很快我就会不再关心 B 场，直到很久以后。

**[00:29:21–00:29:53]** §3 模空间、复化辛结构与镜像映射 · 正文

> I guess I, you know, of course you need it to make sense of what I'm about to say, but maybe you can, without too much harm, you know, not worry about the B field for a while yet. No, no, it's independent. Yes. Yeah. Okay. So if M and M check mirror.

我想，你知道，当然你需要它来理解我接下来要说的话，但也许你可以，不会有太大害处，你知道，暂时先不操心 B 场。不，不，它是独立的。对。对。好。所以如果 M 和 M check 互为镜像。

**[00:30:23–00:32:40]** §3 模空间、复化辛结构与镜像映射 · 正文

> then we expect that there are diffeomorphisms between the moduli space of symplectic structures and the moduli space of complex structures on the mirror and with this identification the equivalence of A and B models holds in families okay so these diffeomorphisms are called mirror maps okay so it's the This is also going to be important terminology later. The mirror map is how we identify the space of symplectic structures with the space of complex structures. No. Yes, it could be. So this B doesn't have restrictions on being non-degenerate or... Oh, well, I guess it has to be a cohomology class. But...

那么我们预期，辛结构的模空间与镜像上的复结构的模空间之间存在微分同胚，并且在这个等同之下，A 模型与 B 模型的等价在族中成立，好，所以这些微分同胚被称为镜像映射，好，所以这是那个——这个术语之后也会很重要。镜像映射就是我们如何把辛结构的空间与复结构的空间等同起来。不。对，可能是。所以这个 B 并不要求非退化，或者……哦，嗯，我想它必须是一个上同调类。但是……

**[00:32:41–00:33:22]** §3 模空间、复化辛结构与镜像映射 · 正文

> It's certainly much more flexible than the choice of a symplectic form. Okay. Yes, that's right. Yes, you don't. I guess the point is that the moduli space of complex structures is already naturally a complex manifold, whereas the moduli space of symplectic structures...

它当然比辛形式的选择灵活得多。好。对，没错。对，你不用。我想关键在于，复结构的模空间本身已经自然地是一个复流形，而辛结构的模空间……

**[00:33:22–00:34:12]** §3 模空间、复化辛结构与镜像映射 · 正文

> has the structure of a real manifold locally, and we need to add in the complex part to make it match up with the moduli space of complex structures. They're all symplectomorphic, yes, so they're all diffeomorphic in a way, preserving. Well, I'm not sure I know what the... I mean, everything on this side is diffeomorphic.

局部具有实流形的结构，我们需要补上复的部分，才能让它与复结构的模空间匹配起来。它们全都是辛同胚的，对，所以它们在某种意义上都是微分同胚的，保持着……嗯，我不确定我知道那个……我是说，这一边的一切都是微分同胚的。

**[00:34:13–00:35:20]** §3 模空间、复化辛结构与镜像映射 · 正文

> It's just a different choice of this two-form with certain properties, omega, that we're making. And then we're additionally making another choice of this B. We're just, I'm not sure what the, sorry, what's the question? I mean, so everything on the symplectic side is diffeomorphic? Yes, that's right. Yes. Did that make sense? Okay.

这只是我们所做的、对这个具有某些性质的两形式 omega 的不同选择。然后我们还额外对 B 做了另一个选择。我们只是，我不确定那个，抱歉，问题是什么？我是说，所以辛这一边的一切都是微分同胚的？对，没错。对。这样讲能理解吗？好。

**[00:35:20–00:36:13]** §3 模空间、复化辛结构与镜像映射 · 正文

> Okay, so the tangent space, a little bit worried I'm not going to get to finish this. Yes, what we're saying is points in here, this moduli space, are parameterized by a choice of omega and B. Each such choice gives us a J, a complex structure here.

好，那么切空间——我有点担心我讲不完这个。对，我们说的是，这里的点，这个模空间中的点，由 omega 和 B 的选择来参数化。每一个这样的选择都给我们一个 J，这里的一个复结构。

**[00:36:19–00:38:04]** §3 模空间、复化辛结构与镜像映射 · 正文

> No. J, the complex structure on the underlying C-infinity manifold knows about B. Yes. Okay, sorry for the confusion. Okay, now, the, so I think I should maybe skip some stuff. Let me say very briefly that you have extended versions of these moduli spaces which contain these as sub-manifolds and the tangent spaces to these extended versions look like this so I just feel I should say this because it's the answer to Tom's question I promised and the non-extended version here is so this is

不。J，底层 C-infinity 流形上的复结构是知道 B 的。对。好，抱歉造成了混淆。好，现在，那个，所以我想我或许应该跳过一些内容。让我非常简短地说，你们有这些模空间的扩张版本，它们把这些模空间作为子流形包含在内，而这些扩张版本的切空间看起来是这样的，所以我只是觉得我应该讲这个，因为这是我答应过的 Tom 的问题的答案，而这里的非扩张版本是——所以这是……

**[00:38:07–00:39:45]** §3 模空间、复化辛结构与镜像映射 · 正文

> of course the Hodge cohomology which gives us the cohomology of M and so the tangent space to the usual space of symplectic structures is just the second cohomology sitting inside all of the cohomology and this is what we know is the tangent space to the set of symplectic structures on a manifold by Moser's theorem for symplectic geometry people and similarly tangent space to the extended moduli space of complex structures is the direct sum of all cohomology groups of exterior powers of the tangent bundle of M manifold and this contains the tangent space to the usual moduli space of complex structures which is H1 of M, first sheaf cohomology of the tangent bundle of M.

当然，这是 Hodge 上同调，它给出 M 的上同调；所以通常的辛结构空间的切空间，就是位于全部上同调之中的二阶上同调，而我们知道，对做辛几何的人来说，由 Moser 定理，这就是流形上辛结构集合的切空间；类似地，复结构的扩展模空间的切空间，是 M 流形的切丛各外幂的所有上同调群的直和，而这个空间包含通常的复结构模空间的切空间，也就是 M 的 H1，即 M 的切丛的一阶层上同调。

**[00:39:45–00:41:08]** §3 模空间、复化辛结构与镜像映射 · 正文

> and so these mirror maps, these diffeomorphisms give us identifications between the Hodge cohomology and the tangent vector cohomology and this gives rise, in a way I won't say exactly how, to if M and the mirror are Calabi-Yau varieties Then we get this thing where the Hodge diamonds are reflections of each other, which is where the name mirror in mirror symmetry comes from the fact that we kind of have this reflection about this 45 degree line. So the answer to the question about the dimensions of the moduli spaces is these dimensions of these cohomology groups. Yes, there certainly are.

所以这些镜像映射、这些微分同胚给出了 Hodge 上同调与切向量上同调之间的等同；这会在一种我无法准确说清的方式下导致——如果 M 和它的镜像都是 Calabi–Yau 簇，那么我们就得到这样的情形：它们的 Hodge 菱形互为反射，这正是“镜像对称”中“镜像”这个名字的来源，也就是我们大致上关于这条 45 度直线有这种反射。所以关于模空间维数的问题，答案就是这些上同调群的维数。是的，当然有。

**[00:41:08–00:41:39]** §3 模空间、复化辛结构与镜像映射 · 正文

> And in fact, as far as we're concerned, we will only ever be looking at some formal neighborhood of some singular point in these moduli spaces. That's all mathematicians know how to prove the A and B models are defined, where we take these to be basically formal schemes, formal neighborhoods of a point.

事实上，就我们而言，我们只会去看这些模空间中某个奇点附近的某个形式邻域。数学家们能证明 A 模型和 B 模型有定义的全部内容也就到此为止，我们基本上把这些当作形式概形、一个点的形式邻域。

**[00:41:39–00:43:31]** §3 模空间、复化辛结构与镜像映射 · 正文

> you know the philosophy is that it should kind of extend to be much more general than that okay yeah right because right because of course this uh right yeah you get right so so they were looking at Calabi-Yau three folds which basically have 1 0 0 1 0 0 1 0 0 and then you have H1 1 here and then this is the same by serguality and this is H1 2 This is the same by complex conjugation. So if you enumerate all these things and look at the values of H1 and H12, you see this symmetry because this reflection exchanges them. Or are you saying... That's what you mean. So let me tell you very quickly about closed string mirror symmetry. This was still meta mirror symmetry. This was about the modulized...

你知道，这种理念是它应该能推广到比这更一般得多的情形，好，对，对吧，因为，对了，因为当然，这个，嗯，对，对，你得到了，对，所以他们在看 Calabi–Yau 三维流形，它们基本上有 1 0 0 1 0 0 1 0 0，然后这里你有 H1 1，然后由 Serre 对偶（serguality）这是相同的，而这是 H1 2，由复共轭这是相同的。所以如果你把所有这些列出来，看 H1 和 H12 的值，你就会看到这个对称性，因为这种反射交换了它们。还是说你是说……这就是你的意思。那么让我非常快地讲一下闭弦镜像对称。这仍然是 meta 镜像对称。这是关于模空间化的……


## §4 闭弦镜像对称：Gromov–Witten 不变量与周期

**[00:43:31–00:44:09]** §4 闭弦镜像对称：Gromov–Witten 不变量与周期 · 正文

> The spaces that parameterize the A and B models. Yeah, yeah, okay, so here, what I'm going to do now is plug in what we, you know, one version of what the A model is. So when we're looking at closed string kind of invariants, the closed string A model is the Gromov-Witten invariants of a manifold. The closed string B model, oh.

也就是参数化 A 模型和 B 模型的空间。对，对，好，那么这里，我现在要做的是代入我们，你知道，A 模型是什么的一个版本。所以当我们看闭弦类的不变量时，闭弦 A 模型就是流形的 Gromov–Witten 不变量。闭弦 B 模型，哦。

**[00:44:09–00:44:57]** §4 闭弦镜像对称：Gromov–Witten 不变量与周期 · 正文

> periods or Hodge structure of the underlying complex manifold. So this is what closed string mirror symmetry should say. If we want to compute Gromov-Witten invariants of a manifold M, we should be able to express them in terms of periods of different polymorphic differential forms on this mirror M check.

是底层复流形的周期，或者说 Hodge 结构。所以这就是闭弦镜像对称应该说的内容。如果我们想计算流形 M 的 Gromov–Witten 不变量，我们应该能够用这个镜像 M check 上不同的 polymorphic 微分形式的周期来表达它们。

**[00:44:57–00:45:38]** §4 闭弦镜像对称：Gromov–Witten 不变量与周期 · 正文

> So this was used to a spectacular effect by Candelas, de la Ossa, Green and Parkes to predict these numbers N-D that I wrote up here for all D. And so that, you know, they cooked up some M check that ought to be the mirror to the quintic threefold and they basically computed these periods, okay, very roughly.

所以 Candelas、de la Ossa、Green 和 Parkes 以惊人的效果使用了这一点，来预测我在这里写下的这些数 N-D，对所有 D。就这样，你知道，他们构造出了某个 M check，它应当是五次三维流形的镜像，然后他们基本上计算了这些周期，好，非常粗略地。

**[00:45:38–00:46:24]** §4 闭弦镜像对称：Gromov–Witten 不变量与周期 · 正文

> and this gave them predictions for what these counts of curves should be and these predictions were finally verified and verified in much more generality for all Calabi-Yau and Fano complete intersections and toric varieties by Givental and Lian–Liu–Yau by about 96. Okay, so now...

这给了他们关于这些曲线计数应当是多少的预测，而这些预测最终得到了验证，并且由 Givental 和 Lian–Liu–Yau 在更大得多的普遍性下、对所有 Calabi–Yau 和 Fano 完全交以及环面簇得到了验证，大约是在 96 年。好，那么现在……

**[00:46:24–00:46:56]** §4 闭弦镜像对称：Gromov–Witten 不变量与周期 · 正文

> No, so when... So it was verified for Calabi-Yau complete intersections in toric varieties. It was also realized that mirror symmetry holds also when M is not Calabi-Yau but rather Fano. But then it's one of these cases where you don't put a complex manifold here. You put what's called a Landau-Ginzburg model, which is...

不，那么当……所以它是在环面簇中的 Calabi–Yau 完全交上得到验证的。人们也认识到，当 M 不是 Calabi–Yau 而是 Fano 时，镜像对称同样成立。但这时就是那种情形之一：你在这里放的不是复流形。你放的是一个叫做 Landau–Ginzburg 模型的东西，它是……

**[00:46:56–00:47:52]** §4 闭弦镜像对称：Gromov–Witten 不变量与周期 · 正文

> homological mirror symmetry. So,

同调镜像对称。那么，


## §5 同调镜像对称：Fukaya 范畴 ↔ 凝聚层

**[00:48:12–00:49:02]** §5 同调镜像对称：Fukaya 范畴 ↔ 凝聚层 · 正文

> So we recall that the open string A model was this Fukaya category that I'll start telling you what it is next time. The open string B model is this category of coherent sheaves of our complex manifold. And mirror symmetry should exchange the two. So we should get an equivalence of categories like this. So why is this good?

那么我们回顾一下，开弦 A 模型就是这个 Fukaya 范畴，我下次会开始告诉你们它是什么。开弦 B 模型是我们这个复流形的凝聚层范畴。而镜像对称应当把这两者交换。所以我们应当得到这样一个范畴等价。那么这为什么好呢？

**[00:49:06–00:50:16]** §5 同调镜像对称：Fukaya 范畴 ↔ 凝聚层 · 正文

> This is expected to imply closed string mirror symmetry. This will be one of the subjects that I'll be talking about later on after I've introduced all the various players in this picture. Oh, and then, so I promised a joke, so here it comes. So one can say that this means the homological mirror symmetry categorifies mirror symmetry, closed string mirror symmetry. So when I used this word in front of Rahul Pandharipande, who's really into doing Gromov-Witten invariance and closed string mirror symmetry, he said the word categorification always reminds him of this song, or this word, Californication, that is this slang word that kind of refers to the phenomenon of

这被期望能够蕴含闭弦镜像对称。这将会是我在介绍了这幅图景中所有各方角色之后，稍后要讲的主题之一。哦，对了，那么我答应过一个笑话，所以它来了。可以说，这意味着同调镜像对称把镜像对称、闭弦镜像对称范畴化了。所以当我在 Rahul Pandharipande 面前用这个词的时候——他非常热衷于做 Gromov–Witten 不变量和闭弦镜像对称——他说，范畴化（categorification）这个词总是让他想起这首歌，或者说这个词，Californication，那是个俚语词，大致指的是这样一种现象：

**[00:50:16–00:50:55]** §5 同调镜像对称：Fukaya 范畴 ↔ 凝聚层 · 正文

> Californians going somewhere else in the U.S. and, you know, effing everything up. So categorification is kind of the same sort of idea. Okay, so this is nice that this categorical version kind of should imply this closed string mirror symmetry. It's also kind of expected, although still...

加州人跑到美国其他地方去，然后，你知道，把一切都搞砸。所以范畴化大致是同一类想法。好，所以这很好，这个范畴版本大概应该能蕴含这个闭弦镜像对称。它也在某种程度上是预料之中的，尽管仍然……

**[00:50:55–00:52:08]** §5 同调镜像对称：Fukaya 范畴 ↔ 凝聚层 · 正文

> you know, not so well understood that this should include higher genus invariants so you're meant to be able to do higher genus Gromov-Witten invariants in terms of the algebraic geometry of the mirror family and for the quintic threefold at least I think, well, the results I told you about before are all for genus zero curves mapping into your manifold there's also a result for genus 1 curves due to Alexey Zinger and then I think things aren't really known but if it kind of all just popped out automatically from proving this equivalence that would be certainly something pretty cool I should say certainly some of Kevin Costello's results are in this direction but I don't understand them yet he's certainly thought very deeply about how to

你知道，还不是很清楚，这是否应当包含更高亏格的不变量，所以你应该能够用镜像族的代数几何来计算更高亏格的 Gromov–Witten 不变量；而对于五次三维流形，至少我想，我之前告诉你们的那些结果全都是关于映射到你的流形中的亏格零曲线的；还有 Alexey Zinger 得到的关于亏格 1 曲线的结果；然后我想，这些事情实际上还不为人所知。但如果这一切都能通过证明这个等价而自动冒出来，那当然会是一件相当酷的事情，我得说。当然，Kevin Costello 的一些结果是在这个方向上的，但我还没有理解它们；他肯定非常深入地思考过如何……

**[00:52:08–00:52:45]** §5 同调镜像对称：Fukaya 范畴 ↔ 凝聚层 · 正文

> what this procedure of getting higher genus Gromov-Witten invariants are. So another thing that we'll see is that homological mirror symmetry extends to many more cases than this version with the Gromov-Witten invariants that I've been telling you about, the closed string version.

获得更高亏格 Gromov–Witten 不变量的这套程序究竟是什么。所以我们还会看到另一件事：同调镜像对称可以推广到比我一直跟你们讲的这个带有 Gromov–Witten 不变量的版本——即闭弦版本——多得多的情形中去。

**[00:52:45–00:53:30]** §5 同调镜像对称：Fukaya 范畴 ↔ 凝聚层 · 正文

> I shouldn't say that, I mean, there's always a closed string version but sometimes you need homological mirror symmetry to help tell you what the closed string version of mirror symmetry should be. So we'll be seeing, you know, lots of cases where homological mirror symmetry is really, you know, really conceptually simple and, you know, sometimes it really is simpler to understand than closed string mirror symmetry.

我不该那么说，我是说，总有一个闭弦版本，但有时候你需要同调镜像对称来帮你判断镜像对称的闭弦版本应该是什么。所以我们将会看到，你知道，很多情形中同调镜像对称真的，你知道，在概念上非常简单，而且，你知道，有时候它确实比闭弦镜像对称更容易理解。

**[00:53:30–00:54:01]** §5 同调镜像对称：Fukaya 范畴 ↔ 凝聚层 · 正文

> To my mind at least, I guess I study it, so maybe that's an illusion. But we'll see that there are very meaningful statements of homological mirror symmetry you can make for a cylinder, for CP1, for a pair of pants, for a torus, for all sorts of simpler cases where you can get a lot of intuition for what this mirror symmetry is really about. I guess I could finally say, you know, it's, of course...

至少在我看来——我猜我正是研究这个的——所以也许那是一种错觉。不过我们会看到，对于圆柱面、CP1、裤子曲面、环面，以及各种更简单的情形，你都能给出非常有意义的同调镜像对称陈述，在这些情形里你能对镜像对称究竟是怎么回事获得大量直观理解。我猜我最后可以说，你知道，这当然是……

**[00:54:01–00:54:33]** §5 同调镜像对称：Fukaya 范畴 ↔ 凝聚层 · 正文

> well, it's probably well known that the Fukaya category and category of coherent sheaves are really super interesting invariants that really, you know, the Fukaya category has to do with all sorts of gauge theory kind of invariants like, you know, Heegaard Floer theory and stuff like that and the category of coherent sheaves has to do with algebraic geometry and representation theory so there's been lots of very fruitful kind of

嗯，大概众所周知，Fukaya 范畴和凝聚层范畴真的是极其有趣的不变量——你知道，Fukaya 范畴跟各种各样规范理论式的不变量有关，比如你知道的 Heegaard Floer 理论之类的东西，而凝聚层范畴则跟代数几何与表示论有关，所以一直有很多非常富有成效的……


## §6 课程路线：Floer 理论、生成元、SYZ 与热带几何

**[00:54:33–00:56:12]** §6 课程路线：Floer 理论、生成元、SYZ 与热带几何 · 正文

> transport of ideas between the two sides of homological mirror symmetry. So it's a really useful philosophy to learn. So the plan, so the next few lectures will be taken up with an introduction to Lagrangian Floer theory, then the Fukaya category, then we'll get on to what categories of coherent sheaves are. We'll also see there are lots of variants on these, You know, two basic things. There's wrapped Fukaya categories, Fakaya-Seidel category. Instead of coherent sheaves, you've got matrix factorizations. So once I've introduced those basic kinds of invariants that homological mirror symmetry has to do with, I'll start looking at...

在同调镜像对称两侧之间搬运思想。所以这是一门非常值得学习的哲学。那么计划是这样——接下来几讲会用来介绍 Lagrange Floer 理论，然后是 Fukaya 范畴，再然后我们会讲什么是凝聚层范畴。我们还会看到这些东西有很多变体。你知道，基本的两类：有 wrapped Fukaya 范畴、Fukaya–Seidel 范畴。代替凝聚层的是矩阵分解。那么，一旦我介绍了这些同调镜像对称所涉及的基本不变量，我就会开始考察……

**[00:56:12–00:57:00]** §6 课程路线：Floer 理论、生成元、SYZ 与热带几何 · 正文

> examples of homological mirror symmetries starting from you know the really simple things where you can really see everything that's going on up to more complicated things I'll get on to the relationship between closed and open string invariants and this has a lot to do with deformation theory of our of our categories and also also has a lot to do with finding how you go about finding generators for your

同调镜像对称的例子，从你知道的那些非常简单的、能让你真正看清一切的情形开始，一直到更复杂的情形。我会接着讲闭弦与开弦不变量之间的关系，这与我们的，我们的范畴的形变理论有很大关系，而且也和如何去为你的……找到生成元有很大关系。

**[00:57:01–00:57:32]** §6 课程路线：Floer 理论、生成元、SYZ 与热带几何 · 正文

> for Kaya category, category of coherent sheaves. And finally, I'll talk about the SYZ conjecture and tropical geometry, which is, so we'll talk about the program by Mark Gross and Ben Siebert to really come up with a very general construction of mirror varieties and...

Fukaya 范畴、凝聚层范畴。最后，我会讲 SYZ 猜想和热带几何，也就是……我们会讲 Mark Gross 和 Ben Siebert 的计划，他们想要真正给出一种非常一般的镜像簇构造，并且……

**[00:57:32–00:57:39]** §6 课程路线：Floer 理论、生成元、SYZ 与热带几何 · 正文

> sort of outline of how to actually prove homological mirror symmetry for these guys. So I should probably stop now. Okay, thank you.

大致勾勒出如何真正为这些对象证明同调镜像对称。所以我大概现在该停下来了。好，谢谢。
