# Nikita Nekrasov, BIMSA 2024, Integrable Many-Body Systems and Gauge Theories · 第 5 讲（5/5）— 英中对照

英文＝转写纠错稿，中文＝对照本课程 BLK-005 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。
本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。


## §1 开场：瞬子计数与可积系统的会合，以及 qq-character 的“特征标”之名

**[00:00:00–00:01:07]** §1 开场：瞬子计数与可积系统的会合，以及 qq-character 的“特征标”之名 · `ChN §8.1 p.40` · 正文

> Okay, few very quick organizational announcements. First one is we put closing remarks on the schedule and I suspect that probably not very many people will show up for closing remarks so we will stay for maybe two extra minutes after Nikita's lecture to officially say thank you and the closing remarks after lunch or after whenever after exercises yeah we'll just extend the exercises problem-solving and informal discussions part okay and we have the last lecture of the workshop and the last lecture of Nikita's course so our goal in this lecture course is to connect the two stories the story of enumeration

好，几分钟非常简短的组织通知。第一件事，我们把闭幕致辞放进了日程，我猜大概不会有太多人来参加闭幕致辞，所以我们会在 Nikita 的讲座之后多留一两分钟，正式说声谢谢，闭幕致辞就放在午餐之后，或者随便什么时候，练习之后，对，我们就把练习、解题和非正式讨论那部分延长一下，好。这是本次工作坊的最后一场讲座，也是 Nikita 课程的最后一场讲座，所以我们这门讲座课的目标是把两个故事联系起来：枚举的故事

**[00:01:08–00:02:07]** §1 开场：瞬子计数与可积系统的会合，以及 qq-character 的“特征标”之名 · `ChN §8.1 p.40` · 正文

> of instantons or integration of moduli spaces of shapes, and the story of integrable systems, quantum integral systems, classical integral systems. Both stories are very rich and vast, so I only touched on maybe some aspects of those, but I want to connect them today, and my goal would be to arrive at this blackboard with at least with understanding of the origin of Lax operators of integral systems from the geometry of moduli spaces of instantons and their generalizations. Before we do that, I want to comment and maybe explain why these observables which we introduced yesterday, or the day before yesterday, why they were called qq-characters and so why they are characters.

瞬子的故事，或者说图形模空间上的积分的故事，以及可积系统的故事——量子可积系统、经典可积系统。这两个故事都非常丰富、非常广阔，所以我可能只触及了其中的某些方面，但今天我想把它们联系起来，我的目标是至少能走到黑板这儿，至少理解可积系统的 Lax 算子如何从瞬子模空间及其推广的几何中产生。在做这件事之前，我想评论一下，也许解释一下为什么我们昨天、或者前天引入的这些观测量，为什么被称为 qq-特征标，以及为什么它们是特征标。

**[00:02:07–00:02:36]** §1 开场：瞬子计数与可积系统的会合，以及 qq-character 的“特征标”之名 · `ChN §8.1 p.40` · 正文

> So one way to illustrate it is to generalize the problem and these observables in such a way that the classical Lie algebras and the root systems associated with simple Lie algebras will appear and then these observables will be indeed related to the characters of the mental representations of the Lie algebras.

那么一种说明方式是推广这个问题和这些观测量，使得经典李代数以及单李代数相关的根系会出现，然后这些观测量确实会与李代数的基本表示的特征标联系起来。


## §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数

**[00:02:36–00:03:06]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

> in particular, Koli asked me at some point how does it work for other root systems so I just want to sketch the construction and it will be useful also in understanding some aspects of this relation so okay so what were we doing yesterday so yesterday we said that we were studying some kind of enumerative problem which by localization became a statistical mechanical problem for

特别是，Koli 有一次问我，对其他根系这是怎么运作的，所以我想简单勾勒一下这个构造，这也会有助于理解这个关系的一些方面。好，那么我们昨天在做什么？昨天我们说，我们在研究某种枚举问题，它通过局域化变成了一个统计力学问题，针对……

**[00:03:06–00:04:14]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

> and the problem originally was computing some integrals over the moduli space of sheaves and the sheaves were living on a two-dimensional, complex two-dimensional plane which I call C^2_{12} and I mentioned several times in Andrei's lecture you heard today that it is actually, we should think of this C^2 as sitting inside 4-dimensional complex manifold, in fact, Calabi-Yau fourfold, which is locally a four-plane with coordinates 1, 2, 3, 4. And so there is a transverse, there's some transverse space which intersects with our plane only at one point. And so that plane was C^2_{34}. So then yesterday we started playing

而问题原本是在层的模空间上计算一些积分，这些层生活在一个二维的、复二维的平面上，我称它为 C^2_{12}；我在 Andrei 的讲座里提到过好几次，你们今天也听到了，实际上，我们应该把这个 C^2 看成嵌在一个四维复流形里，其实是一个 Calabi–Yau 四维流形，它局部就是一个坐标为 1、2、3、4 的四维平面。所以存在一个横向的、有一个横向空间，只与我们的平面交于一点。那个平面就是 C^2_{34}。于是昨天我们开始摆弄

**[00:04:14–00:05:35]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

> with this problem I introduced the defect which was so the defect was obtained by performing an orbifold which was acting inside a two-dimensional plane which was and so we had an orbifold in this space so that when you observe it from the blue point of view you only see that something is happening along a line, along a complex curve, or along a two-dimensional surface, and so that looks like a surface defect to the observer who lives, who is attached to that plane, so he sees just a surface defect. But, of course, to the observer who sees, who looks at it from, you know, from beyond, U, right?

这个问题，我引入了缺陷，缺陷是这样得到的：做一个轨形，它作用在一个二维平面内部，那个平面是……所以我们在空间里有一个轨形，这样当你从〔?〕视角看时，你只会看到沿着一条线、沿着一条复曲线，或者沿着一个二维曲面有什么事情在发生，所以对住、附着在那个平面上的观察者来说，这看起来就像一个面缺陷，他只看到一个面缺陷。但当然，对那个看着、从，你知道，从外面看的观察者来说，U，对吧？

**[00:05:35–00:07:15]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

> Who sees it as a two-compact dimensional object? I want to be gender neutral. But now when you look at it, you can ask, but why did we do this? Why only C^2_{34} plane? Why couldn't we do some kind of 4-befold in, let's say, 3-4 plane? And what will, again, the Earth observer living on this plane of reality, We'll see. And so let's do that. So let me redraw that picture. Again, this is C^2_{12}. And so we have some rank N sheaves, or for physicists, U(N) instantons. And now I have the transverse complex dimensional plane. And I want to...

谁把它看成一个二维复对象？我想保持性别中立。但现在当你看它时，你可以问：我们为什么这样做？为什么只有 C^2_{34} 平面？为什么我们不能在，比如说，34 平面里做某种四维流形？而且，住在这个现实平面上的地球上的观察者，又会看到什么？好，那我们就来这样做。让我把那张图重新画一遍。再说一次，这是 C^2_{12}。我们有一些秩 N 的层，或者对物理学家来说，是 U(N) 瞬子。现在我有横向的复维数平面。我想……

**[00:07:15–00:08:20]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

> and so on and so forth. So, we can modify this geometry in such a way that the observer who lives here doesn't see anything at all. So, for this observer, the world is flat and carried on three turtles and so everything is nice and quiet, but the transfer space is modified. So, let me modify it by Introducing some group, gamma, which will act here and introduce some kind of four-befall structure. And so what are the natural groups? Well, because of various considerations of supersymmetry or maybe symplectic structure for algebraic geometry, it is natural to take the group gamma to be a subgroup of SU(2), or SL(2) for the price.

等等等等。所以，我们可以修改这个几何，使得住在这里的观察者根本看不到任何东西。对这个观察者来说，世界是平的，驮在三只乌龟上，一切都美好而安静，但横向空间被修改了。让我通过引入某个群 gamma 来修改它，gamma 会作用在这里，并引入某种四重结构。那么哪些是自然的群呢？嗯，由于超对称的各种考虑，或者也许是为了代数几何的辛结构，自然地把群 gamma 取成 SU(2) 的子群，或者用 SL(2) 代替。

**[00:08:28–00:09:06]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

> And there is an ADE choice of these subgroups. But let me not kill you with the... No, there is no... So I see. So this guy sees the world is flat. No defects. No, here the world was not flat because it was a surface defect. So something was going on along the two-dimensional surface. There was some, you know, there is some bump on the road. But here nothing is happening.

这些子群有 ADE 的选择。不过别让我用……把你们烦死。不，没有……我明白了。所以这位看到世界是平的。没有缺陷。不，这里的世界不平，因为有一个面缺陷。所以沿着二维曲面有什么事情在发生。你知道，路上有个小坑。但在这里什么也没发生。

**[00:09:31–00:10:14]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

> No, no, of course not. You look at all rank N torsion-free sheaves. It's just localization. Because you have the framing at infinity, you localize with respect to the maximal torus of the framing. So it's a product of, so your sheaf will split as a direct sum of rank 1 torsion-free sheaves. No, you integrate over all, but the fixed points of the framing group action would be the split sheaves.

不，不，当然不是。你看的是所有秩 N 的无挠层。这只是局域化。因为你在无穷远处有框架，你关于框架的极大环面做局域化。所以它是一个乘积，你的层会分裂成秩 1 无挠层的直和。不，你是在所有东西上积分，但框架群作用的不动点会是那些分裂的层。

**[00:10:18–00:11:44]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

> I mean, it's just, alright, so this is what we want to do, and the, in fact, there is not much, okay, let me take as an example, so this example, and this is a special example, but it's connected directly to what we are doing here. So let me take the group to be Z_{r+2}, I apologize for the strange notation, so it acts, by Z3, Z4 going to omegas, omega is the primitive root of unity. And now we just, okay, so now I also need to explain some live framing space. So what you probably have also inferred from Andrei's talk was that this rank N sheaves

我是说，只是，好吧，这就是我们想做的，而且实际上，没有太多，好，让我举个例子，就这个例子，这是一个特殊的例子，但它直接与我们现在做的事相关。让我把群取成 Z_{r+2}，我为这个奇怪的记号道歉，它作用，Z3、Z4 映到 omega，omega 是本原单位根。现在我们就，好，现在我还需要解释某种〔?〕框架空间。那么你们大概也从 Andrei 的报告中推断出，这些秩 N 的层

**[00:11:44–00:12:54]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

> They sort of correspond to doing something on the kind of fattening of this plane, and this fattening is of kind of length N. So if you try to think geometrically about what this Rancanshi describes, they describe kind of surfaces with multiplicity, and this multiplicity is sort of spread out in this transfer direction. So these N guys So this N, and guys, they actually look like, so what I'm trying to say is that you should think of this rank N as sort of corresponding to N points, N points dancing on this transverse plane. And now that I have the group action, and the group acts on this plane, well, it might act on those points somehow.

它们差不多对应于在这个平面的某种增厚上做些什么，而这种增厚的长度大概是 N。所以如果你试着从几何上想这个秩 N 层所描述的是什么，它们描述的是带重数的曲面，而这个重数在这个横向方向上铺开。所以这些 N 个家伙，这个 N 个，这些家伙，它们实际上看起来像，所以我想说的是，你应该把秩 N 想成大致对应 N 个点，N 个点在这个横向平面上跳舞。现在有了群作用，群作用在这个平面上，那么它可能会以某种方式作用在那些点上。

**[00:12:54–00:14:07]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

> and so we want to so there are different ways of different group actions depending on how this group acts on the collection of those points and so one kind of again the simplest way to to let the group act is to say that these points actually form orbits of this group and so in the sense that you say that this is the space of N functions on N So this is bold face N. This is the number N on N copies of gamma orbits. In other words, I'm trying to represent something which on the quotient space, and the quotient is actually, well, it's a singular space. So this is the C^2_{34} divided by gamma. We discussed those quotients for R equals to 0.

所以我们想要，群作用有不同的方式，取决于这个群如何作用在这些点的集合上。那么最简单的一种让群作用的方式是说这些点实际上构成这个群的轨道，意思是你把他说成这是 N 个函数在 N 上的空间。这是粗体 N。这是数 N，在 gamma 轨道的 N 个副本上。换句话说，我试图表示某个东西在商空间上，而这个商其实是一个奇异空间。这就是 C^2_{34} 除以 gamma。我们讨论过 r 等于 0 时的那些商。

**[00:14:07–00:14:47]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

> at one of the previous lectures, but, so again, we can, so if you introduce the invariants, I'll change notations, that as an algebraic manifold, this is just a surface described by the equations AB equals C to the power r+2. Wait, wait, wait, wait, wait, wait. So I just want to say that on this quotient space, I have endpoints, okay? So endpoints here.

在之前的某次课上，但，那么再说一次，我们可以，所以如果你引入不变量，我会换记号，作为一个代数流形，这只是一个由方程 AB 等于 C 的 r+2 次幂所描述的曲面。等等，等等，等等，等等，等等，等等。我只想说，在这个商空间上，我有 N 个点，好吗？所以这里的 N 个点。

**[00:14:51–00:16:14]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

> and each point on the quotient space, unless it sits at the singularity itself, will leave to an orbit. So this is one orbit, this is another orbit, and so on. So on the covering space, it means that I have N times (r+2) rank, N times (r+2), sheaves with gamma action. Yes, what's the question? So, you see, okay, these are sheaves on C^2, but what I'm trying to describe, I'm trying to describe, you know, kind of a fiber. The fiber of this sheaf should be viewed as a space of complex functions on the zero-dimensional scheme on the transfer space. Yes.

而商空间上的每个点，除非它正好位于奇点上，都会提升到一个轨道。所以这是一个轨道，这是另一个轨道，等等。所以在覆盖空间上，这意味着我有秩 N 乘以 (r+2)，N 乘以 (r+2)，带 gamma 作用的层。对，问题是什么？所以，你看，好，这些是 C^2 上的层，但我想描述的是，我想描述的是，你知道，某种纤维。这个层的纤维应该被看成横向空间上零维概形上的复函数空间。对。

**[00:16:18–00:17:20]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

> Right, right. So somewhere, somewhere, somewhere in the sky, there is the rank one sheaf, and we push it forward down. Well, yeah, so because of n copies, but, you know. It's a torsion sheaf on this four-dimensional space. Yes, yes. No, no, of course, this is kind of, this is all infinitesimal picture. I'm just trying, yeah. We have...

对，对。所以在天上某处，某处，有一个秩 1 层，我们把它向下前推。嗯，对，因为有 n 个副本，不过你知道。它是这个四维空间上的一个挠层。对，对。不，不，当然，这有点，这全都是无穷小的图景。我只是在试图，对。我们有……

**[00:17:20–00:17:51]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

> Well, I mean, this is getting inside the meat of the problem. Of course, there are, I mean, we're not just counting sheaves. We have sheaves and we have sections of adjoint bundle twisted by this normal bundle. So in principle, there is room for actually going, you know, finite distance in this space. That's just a question whether you have solutions where the Higgs field has non-trivial values.

嗯，我是说，这已经进入问题的核心了。当然，有，我是说，我们不只是数层。我们有层，还有被这个法丛扭曲的伴随丛的截面。所以原则上，在这个空间里确实有走到有限距离的余地。这只是个问题：你是否会有希格斯场取非平凡值的解。

**[00:17:52–00:18:59]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

> Since we work equivalently with respect to many symmetries, including the torus which acts on that space, we actually cannot move anywhere outside this point because of the torus symmetry. But if you remove this symmetry, then you can go all the way. Okay, so all this is to say that The space N and its character will now split as a sum over both the colors which we had before and the new object which is the irreducible representation of the group gamma. So the group gamma, being cyclic group,

因为我们关于许多对称性等变地工作，其中包括作用在那个空间上的环面，所以由于环面对称性，我们实际上不能移出这个点之外的任何地方。但如果你去掉这个对称性，那么你可以一路走下去。好，所以所有这些是说，空间 N 和它的特征标现在会分裂成一个求和，对之前已有的颜色和新对象求和，这个新对象是群 gamma 的不可约表示。群 gamma 作为循环群，

**[00:19:00–00:20:15]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

> has a ring of representations which is generated by one-dimensional reducible representations. So let me just call it E0 R1. So these are EREPs where the generator of the cyclic group acts by its S power. So s goes from 0 to r+1. And so I just, for each representation, for each reduced representation, I have an n-dimensional shape. So I have an n-dimensional vector space which will be the fiber of the trivialization of my shape at infinity in that space. And these are now equivariant parameters for the framing group acting there. So the framing group is now GL(N).

有一个表示环，由一维不可约表示生成。让我就把它叫做 E0 R1。这些是不可约表示，其中循环群的生成元以它的 S 次幂作用。所以 s 从 0 到 r+1。那么对每个表示，对每个不可约表示，我有一个 N 维的层。所以我有一个 N 维向量空间，它将是我这个层在无穷远处的平凡化的纤维，在那个空间里。而这些现在是作用在那里的框架群的等变参数。所以框架群现在是 GL(N)。

**[00:20:15–00:21:44]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

> to the power r+2. So for each irreducible representation of my group gamma, I have its own frame. And so if you formulated the problem of doing instanton counting as an integral of, is it a Rief product? Maybe it is a Rief product, yes. These are actually invariants. These are the, so for me this is the, So this is the subgroup of the huge framing group which commutes with the group Z_{r+2}. It's not a real product. Okay. And so the moduli space of how we call them, let's call them quiver instantons, is just the, well, it's the Z_{r+2} invariant locus in the

的 r+2 次幂。所以对群 gamma 的每个不可约表示，我有它自己的框架。那么如果你把做瞬子计数的问题表述成对……的积分，它是圈积吗？也许它就是圈积，对。这些实际上是某些不变量。这些是，所以对我来说这是，所以这是巨大的框架群中与群 Z_{r+2} 对易的子群。它不是真正的积。好。那么，我们该怎么称呼它们，让我们叫它们箭图瞬子，它们的模空间不过是，嗯，它是……中的 Z_{r+2} 不变轨迹

**[00:21:45–00:23:12]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

> derived moduli space of framed rank N(r+2) sheaves on P^2 with trivialization over P^1 at infinity and now this trivialization involves, so the trivialization is now includes the group, the decomposition of the fiber at infinity as a representation in irreducible representations of the group gamma. And my requirement here is that the ranks of the isotypical components are all equal to N. So that's what it means to be a regular sheaf. Now, the new phenomenon is that, well, basically it means that

在 P^2 上带框架的秩 N(r+2) 层的导出模空间，在无穷远处的 P^1 上有平凡化，而现在这个平凡化涉及，所以平凡化现在包含群，把无穷远处的纤维分解成群 gamma 的不可约表示中的表示。我在这里的要求是，各个同型分量的秩都等于 N。这就是正则层的含义。现在，新的现象是，嗯，基本上意味着

**[00:23:14–00:24:35]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

> It's just a collection of torsion-free sheaves. So E_i is torsion-free on P^2. It is trivialized over P^1 with infinity. So they all have ranks equal to N, but they can have different return classes. disjoint union over now the vectors of instanton charges. And so in doing the counting, we will be summing over these charges with new parameters. And that's the proliferation of the coupling constants, which we also saw in this example. So it means that what used to be the single Q will now become a collection, q_0, ..., q_{r+1}.

它只是一族无挠层。所以 E_i 在 P^2 上是无挠的。它在无穷远处的 P^1 上被平凡化。所以它们的秩都等于 N，但它们可以有不同的陈类。现在按瞬子荷向量取不交并。所以在做计数时，我们会带着新参数对这些瞬子荷求和。这就是耦合常数的增殖，我们在这个例子里也看到了。所以这意味着，以前单个 Q 现在会变成一族，q_0, ..., q_{r+1}。

**[00:24:38–00:25:45]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

> So we'll be, we'll have the z function and other functions which are now collections of, so the arguments are all of these two varying parameters, the vector of q couplings, but we still have the three parameters epsilon 1, epsilon 2, epsilon 3, because the symmetry, we still have the symmetry of rotations of this plane and We also have a symmetry of rotation of that plane. What's so special about the cyclic group is that the, well, it commutes with the torus action, so we don't lose any parameters. If you take the dihedral or icosahedral, or I forgot what they called, so the groups which are, the Kleinian groups which correspond to the exceptional,

所以我们会有 z 函数和其他函数，它们现在是集合，所以自变量都是这些两个变化参数，q 耦合的向量，但我们仍然有三个参数 epsilon 1、epsilon 2、epsilon 3，因为对称性，我们仍然有这个平面旋转的对称性，我们还有那个平面旋转的对称性。循环群特别的地方在于，嗯，它与环面作用对易，所以我们不会丢失任何参数。如果你取二面体群或二十面体群，或者我忘了它们叫什么，就是那些群，对应例外的

**[00:25:45–00:26:16]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

> exceptional series, then they actually, they will rotate Z3 into Z4, and so you will not, we will not have the independent symmetry of, with epsilon 3 and epsilon 4 parameters, so we will have to impose an additional relation on epsilon 1 and epsilon 2. So that theory is slightly more complicated because of that, because you have fewer parameters to play with.

例外系列的克莱因群，那么它们实际上，它们会把 Z3 旋转成 Z4，所以你不会，我们不会有带 epsilon 3 和 epsilon 4 参数的独立对称性，所以我们必须在 epsilon 1 和 epsilon 2 上施加一个额外关系。所以那个理论因此稍微更复杂一些，因为你可以玩的参数更少。

**[00:26:16–00:27:37]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

> But for now, let's stay within A-series. And so, okay, instanton here. And then we have this huge product over, oh, sorry, sorry, sorry, sorry. Of course, we'll have now the sum over the collections of partitions, which now will be labeled by two integers, alpha and S, So for each sheaf, it will split into sum of rank one sheaves, and they all are monomial ideal sheaves, so they're labeled by their own partition. So it's now N times (r+2) tuple of Young diagrams, and so the number k_s is just the sum over alpha from 1 to N of the size of diagram on the S.

但眼下，让我们待在 A 系列里。那么，好，这里的瞬子。然后我们有这个巨大的乘积，对……哦，抱歉，抱歉，抱歉，抱歉。当然，我们现在会有对分拆集合的求和，这些分拆现在将由两个整数 alpha 和 S 标记。所以对每个层，它会分裂成秩 1 层的和，它们全都是单项式理想层，所以由它们自己的分拆标记。所以现在是 N 乘以 (r+2) 元组的杨图，而数 k_s 就是对 alpha 从 1 到 N 求和，在 S 上的图的大小。

**[00:27:38–00:28:10]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

> But then the measure which you put here can be obtained simply from the formulas which we had already by the simple rule. So you write the formula for the theory with the gauge group of that rank, and then you just keep terms of Z_{r+2} charge equal to 0. So what is the charge?

但然后你在这里放的测度，可以简单地由我们已经有的公式通过一个简单规则得到。你写下具有那个秩的规范群的理论的公式，然后你只保留 Z_{r+2} 荷等于 0 的项。那么荷是什么？

**[00:28:10–00:29:30]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

> So again, we will assign the charges to this parameter, so this guy will have charge S, just read it off the index, epsilon 1 and epsilon 2 have charge 0, epsilon 3 has charge 1, and epsilon 4 has charge minus 1. So you take the expression from Wednesday, so these expressions were some linear functions of A, epsilon, and epsilons, and then you just compute the charge of the linear combination of this expression to be simply the sum alpha s times s, plus m3 minus m4, modulo r+2. So if this is 0, then you keep this factor, and if it's not, you just throw it away.

那么再说一次，我们会给这个参数指定荷，所以这个家伙会有荷 S，直接从指标读出来，epsilon 1 和 epsilon 2 的荷为 0，epsilon 3 的荷为 1，epsilon 4 的荷为 -1。你取星期三的那个表达式，所以这些表达式是 A、epsilon 和 epsilons 的某些线性函数，然后你只要计算这个表达式的线性组合的荷，就是 alpha s 乘以 s 的和，加上 m3 减 m4，模 r+2。所以如果这是 0，你就保留这个因子；如果不是，就把它扔掉。


## §3 McKay 图、线性 A_r 理论退化与 A_1 测度

**[00:29:36–00:30:00]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

> So the big gauge, so that's the, this is the thing which is hard to understand in quantum field theory, but this is what you learn in string theory course. So this is, the big gauge group doesn't exist, actually. It was, yes, yes. I mean, maybe it exists in some, you know, in this.

所以大规范群，所以这就是，这是在量子场论中很难理解的东西，但这是你在弦理论课上学到的。所以这是，大规范群实际上不存在。它曾经，对，对。我是说，也许它存在于某些，你知道，在这个里面。

**[00:30:00–00:30:31]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

> If you add back all string excitations, so this becomes D-brains, we're doing some kind of open strings, but this orbifold projection, it's a projection, it does not exist. So the gauge group is what survives the projection. Yes. Maybe, sorry, sorry, sorry, no. Of course...

如果你把所有弦激发加回来，那么这就变成 D-膜，我们在做某种开弦，但这个轨形投影，它是一个投影，它不存在。所以规范群是投影后存活下来的东西。对。也许，抱歉，抱歉，抱歉，不。当然……

**[00:30:31–00:30:54]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

> I'm speaking from the perspective of quantum field theory. But these days, one should speak from the perspective of condensed matter theory. And in condensed matter, you know, gauge symmetries and all kinds of projections, they are all effective things. These are things which exist at low energy. So, for example, there is famous Kitaev toric code, which is a kind of a gauge theory.

我是从量子场论的角度说的。但如今，人们应该从凝聚态理论的角度来说。在凝聚态中，你知道，规范对称性和各种投影，它们全都是有效的东西。这些是在低能下存在的东西。比如说，有著名的 Kitaev 环面码，它是一种规范理论。

**[00:30:54–00:31:47]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

> In his approach, all gauge constraints are just low energy approximations. So maybe there is some bigger theory in which... So the instantons will be with this gauge group. So these are the instantons which I'm counting. Of course. Yes, yes. So it's a collection of...

在他的方法中，所有规范约束都只是低能近似。所以也许存在某个更大的理论，在其中……所以瞬子会带有这个规范群。所以这些就是我正在计数的瞬子。当然。对，对。所以它是一族……

**[00:31:47–00:32:18]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

> r+2 U(N) instantons, but the whole story is that these are now instantons with matter. So this word derived means that from a conventional field's point of view, it's a theory with bifundamental hypermultiplets. So they talk to each other. So they solve different equations. They solve these non-Abelian Seiberg–Witten equations with matter fields.

r+2 个 U(N) 瞬子，但整个故事是，这些现在是带物质的瞬子。所以“导出”这个词意味着，从传统场的观点看，它是一个带双基本超多重态的理论。所以它们彼此对话。所以它们解不同的方程。它们解这些带物质场的非阿贝尔 Seiberg–Witten 方程。

**[00:32:20–00:33:13]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

> Well, on the localization locus, they are actually instantons. The metric fields vanish on the solutions of the equations. But the fluctuations contribute to the integral, and that's what we are discussing. Yes, yes, that's what I'm doing. I'm just explaining quiver gauge theory in this geometric way. Yes. So when you do it carefully, so when you do it carefully, and that's, maybe that's, let me...

嗯，在局域化轨迹上，它们实际上是瞬子。物质场在方程的解上为零。但涨落对积分有贡献，这就是我们在讨论的。对，对，这就是我在做的。我只是用这种几何方式解释箭图规范理论。对。所以当你仔细做时，所以当你仔细做时，而且那是，也许那是，让我……

**[00:33:13–00:33:50]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

> Draw the picture which Andrei alluded to. So let me just draw the picture, maybe it will answer a thousand questions. So the picture is the following. So we organize the representations of the group Z_{r+2} into McKay graph. So what is this graph? So the vertices are representations, R0, R1, and so on, and this is R, r+1.

画出 Andrei 暗示的那张图。让我把图画出来，也许它能回答一千个问题。图是这样的。我们把群 Z_{r+2} 的表示组织成 McKay 图。那么这个图是什么？顶点是表示 R0、R1，等等，而这是 R_{r+1}。

**[00:33:50–00:34:29]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

> and the edges are decompositions of the tensor product of each representation with a two-dimensional representation which I have defined for you but there, this is my two-dimensional representation so this is, so it decomposes with some multiplicities and so these multiplicities are encoded by this graph so of course it's a two-dimensional representation which is actually a sum of two one-dimensional representations and so

边是每个表示与一个二维表示的张量积的分解，这个二维表示我已经给你们定义过，但那里，这是我的二维表示，所以这个是，它带着一些重数分解，所以这些重数由图编码。当然，它是一个二维表示，它实际上是两个一维表示的和，所以

**[00:34:29–00:35:11]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

> So if you multiply this guy, you'll get the sum of these two. If you multiply this guy, you'll get the sum of these two. And now, in doing what I did, you promote these vertices into vector spaces. And in fact, you promote them into sheaves. So they become sheaves of rank N. And so we study the moduli spaces of those sheaves. But on top of those sheaves, so we should think of

所以如果你乘这个家伙，你会得到这两个的和。如果你乘这个家伙，你会得到这两个的和。现在，在做我所做的事情时，你把这些顶点提升为向量空间。事实上，你把它们提升为层。所以它们成为秩 N 的层。于是我们研究这些层的模空间。但除了这些层之外，所以我们应该考虑

**[00:35:11–00:35:52]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

> These moduli spaces of abstracted space with abstractions coming from derived homs between sheaves connected by the edges. And so that's what we're doing. So we integrate over the product of the usual moduli spaces of framed sheaves. The equivariant, I mean, again, well, some kind of elliptic class of those things.

这些模空间，是带有障碍的空间，障碍来自由边连接的层之间的导出 Hom。所以这就是我们在做的。我们对通常的带框架层模空间的乘积进行积分。等变地，我是说，再说一次，嗯，这些东西的某种椭圆类。

**[00:35:52–00:36:37]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

> So, sum, and then epsilon 3 is the argument of this, of this elliptic class. Yes, so this is called A_{r+1}-hat theory. r equals minus 1 is the, r equals minus 1 is the minimum one. It's when I do nothing. And so that's A_0-hat which we started with. Okay, so it looks like I'm...

所以，求和，然后 epsilon 3 是这个，这个椭圆类的自变量。对，所以这叫做 A_{r+1}-hat 理论。r 等于 -1 是，r 等于 -1 是最小的一个。那是我什么都不做的时候。所以那就是我们开始时的 A_0-hat。好，所以看起来我在……

**[00:36:37–00:38:00]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

> complicated things, but I actually want to simplify things. And all this is done for the sake of illustration. So to arrive there, let me now take the limit. The example continued. So now I set q_0 and q_{r+1} to 0. So what that means, it means that of this chain of sheaves, these guys, and now just fixed vector spaces. Just trivial sheets. Just vector spaces. No, no, no, no. So, okay, for the experts, for the experts, the mass of the bifundamental which connects the nodes S and S plus 1, the fundamental field, is computed as follows. It is epsilon 3 over r+2.

使事情复杂化，但我实际上想简化事情。而所有这些都是为了说明而做的。为了到达那里，让我现在取极限。例子继续。现在我把 q_0 和 q_{r+1} 设为 0。那么这意味着什么，它意味着在这条层链中，这些家伙，现在只是固定向量空间。只是平凡层。只是向量空间。不，不，不，不。好，对专家们，对专家们，连接节点 S 和 S+1 的双基本场的质量，这个基本场，计算如下。它是 epsilon 3 除以 r+2。

**[00:38:00–00:39:31]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

> plus the difference of the Yuan parts of the Coulomb parameters. So it's the sum over alpha from 1 to N of S plus 1 minus A alpha S. All right. Okay, let's spend more time. So why is this a simplification? Well, because then actually things start looking much, much, much simpler than they looked before. And in particular, If, let's say, r is equal to... So this gives me A_r type theory. So as you can see, this is now... This part is a Dynkin diagram of A-A-R type. And these are just some decorations. So in particular for the A1, let me just tell you what is the measure which we will get for A_1 theory. So now...

加上库仑参数的〔?〕部分的差。也就是对 alpha 从 1 到 N 求和，S 加 1 减 A alpha S。好吧。好，我们多花点时间。为什么这是一个简化？因为这样一来，事情实际上开始看起来比以前简单得多得多得多。特别是，如果，比如说，r 等于……所以这给我 A_r 型理论。正如你看到的，现在这是……这部分是 A_r 型的 Dynkin 图。而这些只是一些装饰。特别是对 A1，让我告诉你们我们将为 A_1 理论得到的测度是什么。所以现在……

**[00:39:31–00:40:06]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

> A_1 means that I only have, so now s goes from 1 to r. This is why it was some strange choice of the group 0 plus 1. So now we have only r times N partitions to sum over. And for A1, we'll have our old, good old set of N partitions. And this measure will be now...

A_1 意味着我只有，所以现在 s 从 1 到 r。这就是为什么当时群的选择是某种奇怪的 0 加 1。所以现在我们要对 r 乘以 N 个分拆求和。而对 A1，我们会有以前那套好的 N 个分拆。而这个测度现在会是……

**[00:40:06–00:40:56]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

> The product over alpha, alpha prime. We'll have the denominator, which are the products over the partitions as before, with legs and arms. But the numerator will be now a different type of object built out of Yang diagram, which follows by this projection. So this is an interesting fact about the...

对 alpha、alpha prime 的乘积。我们会有分母，像以前一样是分拆上的乘积，带有腿和臂。但分子现在会是另一种对象，由杨图构造，它由这个投影得出。所以这是一个有趣的事实，关于……

**[00:40:56–00:42:25]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

> Okay, so what it will be, it will be A alpha minus M, so now I will introduce notation, so a_{0,s}, which we still have, I will call m^-_s, and AR plus, so notation, a_{0,s} will be called m^-_s, and a_{r+1,s}. plus epsilon 1 plus epsilon 2 will be called m^+_s. So, yeah, so you have bifundamentals for the middle nodes and fundamentals for the two. And for A1, there will be only two fundamentals. Yeah, but this is general. So, okay, yes, that's what I want to say. So this will be the content polynomial times, and then the product over S from 1 to N.

好，那么它会是什么，它会是 A alpha 减 M，所以现在我要引入记号，我们把仍然有的 a_{0,s} 叫做 m^-_s，以及 a_{r+1,s} 加 epsilon 1 加 epsilon 2 叫做 m^+_s。所以，对，所以中间节点有双基本，两个端点有基本。对 A1，只会有两个基本。对，但这是一般情形。好，对，这就是我想说的。所以这将是内容多项式乘以，然后对 S 从 1 到 N 的乘积。

**[00:42:27–00:43:44]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

> So these are contents of boxes. So in denominator you have arms and legs, and numerator you have contents. And you got it just by doing this general procedure. But it's a much simpler theory to analyze. And now to this whole picture of this beautiful world, we'll now add the qq-character, qq-character. So now I will add one-dimensional objects, so rank one sheaf extending in that direction. So this guy is no longer happy. What? Something happens at one point. Well, for the general theory, we'll have to take the formula which I wrote, which was the sum over one partition.

所以这些是格子的内容。所以在分母里你有臂和腿，分子里你有内容。而你只是通过做这个一般程序就得到了它。但它是一个分析起来简单得多的理论。现在，在这个美丽世界的整幅图景上，我们现在要加入 qq-特征标，qq-特征标。所以现在我要加入一维对象，也就是在那个方向延伸的秩 1 层。所以这个家伙不再高兴了。什么？在某一点发生了什么事。嗯，对一般理论，我们得取我写过的那个公式，那是对一个分拆求和。


## §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character

**[00:43:44–00:44:15]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

> and do the orbifold projection. But now in this simplified case, the qq-character... So first of all, sorry, I should explain one thing. When I say rank one sheaf, now because of the orbifold structure, because of the orbifold group acting on the space, I need to specify also how does it transform under the group action.

并做轨形投影。但现在在这个简化情形中，qq-特征标……首先，抱歉，我应该解释一件事。当我说秩 1 层时，现在由于轨形结构，由于轨形群作用在空间上，我还需要指定它如何在群作用下变换。

**[00:44:15–00:45:23]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

> and so we have even for rank one we now have r+2 choices because the fibers infinity can transform in one of these useful representations of the group and so we have that's why we'll have not a character but characters so they will be labeled by so fundamental qq-characters they will be labeled by the letter S It will be the functions of X. And, oh my God, I need to start with the definition of the Y-observable. So the Y-observables also get their orbifold dress. But that's kind of easy, and that's almost, so now we'll just have, yes, yes, yes, you see I have laxa print.

所以即使对秩 1，我们现在也有 r+2 个选择，因为无穷远处的纤维可以按群的这些不可约表示之一来变换，所以我们有，这就是为什么我们有的不是单个特征标而是特征标族，所以它们会被标记，基本 qq-特征标将由字母 S 标记。它们将是 X 的函数。而且，天啊，我需要从 Y-观测量的定义开始。Y-观测量也得到它们的轨形外衣。但那挺容易的，而且那几乎，所以现在我们只需有，对，对，对，你看我有一个〔?〕打印稿。

**[00:45:25–00:46:01]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

> No, I said that we'll go back to the complicated case of A_0-hat, but we need to first grow some muscles. And so we will deal with simple linear quiver type theories first, and then we'll go back to this. Yeah, of course, these theories also correspond to quantum integral systems. They're just not Calogero. They're Calogero with spin degrees of freedom. Okay, so first...

不，我说过我们会回到 A_0-hat 的复杂情形，但我们需要先长点肌肉。所以我们会先处理简单的线性箭图型理论，然后再回到这个情形。对，当然，这些理论也对应于量子可积系统。它们只是不是 Calogero。它们是带自旋自由度的 Calogero。好，那么首先……

**[00:46:01–00:46:31]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

> So if I have a, so the Y-observable, which was, remember it was a sheaf, which was essentially fiber of the tautological sheaf at this point. So now this tautological sheaf has, well, this point has an orbifold action. And so I need to specify which one, which representation I'm taking. So let me just write the formula for you.

所以如果我有一个，那么这个 Y-观测量，记得它是一个层，本质上是在这个点处重言层的纤维。现在这个重言层有，嗯，这个点有一个轨形作用。所以我需要指定我取的是哪一个，哪一个表示。让我把公式写给你们。

**[00:46:32–00:47:22]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

> It's the same formula we had before, but now it's just a little bit refined because it has now this additional index. It is the same formula. I'm just using, so just put the index S at appropriate places. It is a little bit misleading that it is so simple. Maybe in the exercise session we'll compute the y-observables in the presence of the surface defect, which is different from default.

这和我们以前有过的公式相同，但现在只是稍微精化了一点，因为它现在有这个额外的指标。是同一个公式。我只是在用，所以只要把指标 S 放在合适的位置。它如此简单，有点让人误解。也许在习题课上我们会计算有面缺陷时的 Y-观测量，那和默认情形不同。

**[00:47:22–00:48:01]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

> There you will see that it is a little bit different. It was less simple, but still straightforward. So basically I'm just introducing the Y-observables for each of these gauge groups. Very natural thing. So this should go like... You could repeat the same story. We start with this observable. Its expectation values will have poles. We'll try to cancel them. Now the cancellations will depend on which instanton...

在那里你会看到它有点不同。它没那么简单，但仍然直接。所以基本上我只是在为这些规范群中的每一个引入 Y-观测量。非常自然的事情。所以这应该像……你可以重复同样的故事。我们从这个观测量开始。它的期望值会有极点。我们会试图消去它们。现在，消去将取决于哪个瞬子……

**[00:48:01–00:49:08]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

> so in which gauge group the instantons are sitting and something interesting will start happening because now the nodes of the quiver will start talking to each other so you see I again I cancelled the poles in the summation of a Yang diagram corresponding to the node ES but then I introduced the poles from s-1 and s+1. And so we'll need to close it up. Yes, yes, right. So all this, so this formula is just the same summation over the single Yang diagram we had before, but now this Yang diagram is colored. And now it is colored according to the Z_{r+2} action.

瞬子位于哪个规范群中，然后一些有趣的事情会开始发生，因为现在箭图的节点会开始彼此交谈。所以你看，我又一次在对应于节点 ES 的杨图求和中消去了极点，但接着我引入了来自 s-1 和 s+1 的极点。所以我们需要把它闭合起来。对，对，没错。所以所有这一切，这个公式只是和以前一样的对单个杨图的求和，但现在这个杨图是染色的。现在它按照 Z_{r+2} 作用来染色。

**[00:49:09–00:49:40]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

> So now if I draw it carefully, or try to draw it carefully, if this is Z3 and this is Z4 direction, so now the colors are according to the distance to the diagonal. So these guys, so my diagram, so the rule is the following, that you give this box color S, so this is Z_{r+2}.

所以现在如果我仔细地画它，或者试着仔细画它，如果这是 Z3 方向，这是 Z4 方向，那么现在颜色取决于到对角线的距离。所以这些家伙，我的图，规则如下：你给这个格子颜色 S，所以这是 Z_{r+2}

**[00:49:41–00:50:20]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

> charge S. And so all these boxes have charge S. And now in this direction Z3 grows, so this box will have charge S plus 1. So the color is blue. And this box will have charge S plus 2. And so the weight of the diagram, so the weight of that diagram will be q_s to the power 3, and then q_{s+1}.

荷 S。所以所有这些格子都有荷 S。现在在这个方向上 Z3 增长，所以这个盒子会有荷 S 加 1。所以颜色是蓝色。而这个盒子会有荷 S 加 2。于是图的权重，这个图的权重会是 q_s 的 3 次幂，然后 q_{s+1} 的

**[00:50:20–00:51:31]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

> to the power 2, and then q_{s+2} to the power 2, but in fact, because of the periodicity, if the diagram grows sufficiently far away, you may get additional contributions, but now, if I'm in the AR situation, where q_0 is equal to 0, and q_{r+1} is equal to 0, If my diagram grows too far to the right or too far to the left, its weight will be killed. Its weight will be zero. So only lambdas for which every box, so every box lambda has Z_{r+2} parity charge equals to S plus I minus J, they should be strictly

的 2 次幂，然后 q_{s+2} 的 2 次幂，但事实上，由于周期性，如果图延伸得足够远，你可能会得到额外贡献，但现在，如果我在 A_r 情形中，其中 q_0 等于 0，q_{r+1} 等于 0，如果我的图向右或向左延伸得太远，它的权重就会被杀死。它的权重会变成零。所以只有那些 lambda，使得每个盒子，每个盒子 lambda 都有 Z_{r+2} 宇称荷等于 S 加 I 减 J，它们应该严格地

**[00:51:31–00:52:10]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

> above zero and strictly less than r+1. So once again, the weight of the diagram is the product over all boxes in the diagram Q with the index S plus I minus J. So this is what replaces what we had previously as Q to the size lambda. So this is the weight. And now, so I don't want Q zero or Q r+1 appearing in this product because that would kill the contribution.

大于零且严格小于 r+1。那么再说一次，图的权重是图中所有盒子上 q 的乘积，指标为 s+i-j。所以这取代了我们之前的 Q 的 lambda 大小次幂。所以这就是权重。现在，我不希望 Q 零或 Q r+1 出现在这个乘积中，因为那会杀死贡献。

**[00:52:10–00:53:06]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

> So that restricts my choice of lambdas. And so there is only finite number of lambdas. And in fact, this finite number is equal to r+1 choose S. In fact, these are fixed points in the Grassmannian, Schubert cells, or vectors in S fundamental representation. Say it again? Yes?

这限制了我对 lambda 的选择。所以只有有限个 lambda。事实上，这个有限数等于 r+1 选 S。事实上，这些是 Grassmannian 中的不动点、Schubert 胞腔，或者说是 S 基本表示中的向量。再说一遍？对？

**[00:53:11–00:53:45]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

> No, no, no. So those homes, they were in the measure which I raised. So this is now something new. So this is counting in your length. So this is counting homs between this rank 1 sheaf and that, and those. Yes, so these are these things. Right, right, right. Okay, so the qq-character in this case.

不，不，不。所以那些 hom，它们在我提出来的测度里。所以现在这是新的东西。所以这是在计数你的长度。所以这是在数这个秩 1 层与那个、那些之间的 hom。对，所以这些就是这些东西。对，对，对。好，所以这个情形中的 qq-特征标

**[00:53:46–00:55:18]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

> ends up being a rather simple thing. So let me write the formula. So, okay, remember, so by this rule, Y naught of X is just a polynomial, just a product of, I should have, sorry, this is wrong notation. This is zero, this is alpha, so alpha, alpha, I apologize. And similarly, Y r+1 of X plus epsilon 1 minus epsilon 1 minus epsilon 2 is product simply because for the nodes 0 and r+1, the partitions are empty. So the boundary consists of just single box with the trivial contents of this. So now I can write the formula.

结果是一个相当简单的东西。让我写下公式。好，记得，按照这个规则，Y 零（X）只是一个多项式，只是一个乘积，我本应该，抱歉，这是错误记号。这是零，这是 alpha，所以 alpha，alpha，我道歉。类似地，Y r+1（X 加 epsilon 1 减 epsilon 1 减 epsilon 2）是乘积，仅仅因为对于节点 0 和 r+1，分拆是空的。所以边界只由单个盒子组成，带有这个的平凡内容。所以现在我可以写出公式。

**[00:55:18–00:56:36]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

> Let me introduce a shorthand notation. Epsilon without index is just epsilon 1 plus epsilon 2. And then it's a sum over all L-element subsets of the set containing 0 to nr plus 1. And this is the product of B from 1 to L, Z, I, lambda, IB. Where I introduced, again, so I apologize, I have to introduce a little bit of notation. So Lambda_i(x) is z_i times Y_{i+1} over Y_i, i from 0 to r, and ZI is z_0 times q_1...q_i.

让我引入一个简写记号。不带指标的 epsilon 就是 epsilon 1 加 epsilon 2。然后这是对所有 L 元子集的求和，子集取自包含 0 到 nr 加 1 的集合。这是 B 从 1 到 L 的乘积，Z，I，lambda，IB。我在哪里引言了，再说一次，抱歉，我得引入一点记号。所以 Lambda_i(x) 是 z_i 乘以 Y_{i+1} 除以 Y_i，i 从 0 到 r，而 ZI 是 z_0 乘以 q_1……q_i。

**[00:56:36–00:57:45]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

> So this is some excessive notation, but it is convenient for calculations. So if you ever looked at Frenkel–Reshetikhin paper on Q-characters, you would start recognizing something. So lambdas are kind of quantum eigenvalues of something. Okay, made a mistake, minus L. So it looks like you're doing some kind of symmetric functions of these eigenvalues, but the arguments are shifted from time to time. So this is a little bit of non-commutativity going on here. So now let me do a very, very fast forward. How much time do I have? Okay, super fast forward. Say some keywords.

所以这是一些过度的记号，但它对计算很方便。如果你看过 Frenkel–Reshetikhin 关于 qq-特征标的文章，你就会开始认出一些东西。所以 lambda 是某种东西的量子本征值。好，犯了个错误，减 L。所以看起来你在做这些本征值的某种对称函数，但自变量时不时地被平移。所以这里有一点非交换性在发生。现在让我非常非常快地快进。我还有多少时间？好，超级快进。说几个关键词。


## §5 ε1,ε2→0 极限形状、生成函数与谱曲线

**[00:57:45–00:58:30]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

> Let's take epsilon 1, epsilon 2 going to zero limit. So then it turns out that in this limit, the expectation values, which we were computing, which we were discussing, and so on, they factorize. So I'm talking about properly normalized expectation values. So this is 1 over, in this limit, this is in this limit. So this is called the limit shape.

让我们取 epsilon 1、epsilon 2 趋于零的极限。那么结果表明，在这个极限中，我们一直在计算、一直在讨论的那些期望值，等等，它们分解了。我说的是适当归一化的期望值。所以这是 1 除以，在这个极限中，这是在这个极限中。所以这叫做极限形状

**[00:58:33–00:59:07]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

> phenomenon, and so it goes back to Vershik and Kerov, Logan and Shepp from the 70s. And the main importance of this limit for us is that on the one hand, I told you that the expectation values of the qq-characters, before they can limit, they were analytic functions of x, have no poles in x.

现象，它可以追溯到 70 年代的 Vershik 和 Kerov、Logan 和 Shepp。这个极限对我们的主要重要性在于，一方面，我告诉过你们，qq-特征标的期望值，在取极限之前，它们是 x 的解析函数，在 x 中没有极点。

**[00:59:07–00:59:41]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

> Yet, by inspection of this expression, you can see that, let's say, in cohomological theory, well, in any theory actually, so it has no pulse, so it's a holomorphic section of some line bundle, and these expressions, they are sums of terms which are all sections of line bundles of the same degree. So this whole thing is a holomorphic section of some line bundle.

然而，通过检查这个表达式，你可以看到，比如说，在上同调理论中，嗯，实际上在任何理论中，它没有极点，所以它是某个线丛的全纯截面，而这些表达式是若干项的和，这些项全都是同次线丛的截面。所以整个东西是某个线丛的全纯截面。

**[00:59:42–00:59:55]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

> which is good. On the other hand, we can now, in this limit, we can relate this expectation value, let me call it Ts of x.

这是好事。另一方面，我们现在，在这个极限中，我们可以把这个期望值，让我把它叫做 T_s(x)，联系起来。

**[01:00:01–01:00:42]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

> of degree N, line bundle over elliptic curve. This is the elliptic curve of elliptic cohomology theory. On the other hand, by this factorization property, this is equal to the expectation value of the product of expectation values. And so we can sums and products of expectation values. This was before taking limit.

次数为 N，椭圆曲线上的线丛。这是椭圆上同调理论的椭圆曲线。另一方面，由于这个分解性质，它等于期望值乘积的期望值。所以我们可以对期望值做求和与乘积。这是在取极限之前。

**[01:00:43–01:01:23]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

> And now we have that TS is just the sum, so it's Y0 times the elementary symmetric, so divide by the product Z0 times the S elementary symmetric function of this quantity lambda, so lambda 0 lambda r+1. So now lambda, these are actually expectation values.

而现在我们有 T_S 只是一个求和，所以它是 Y0 乘以初等对称，所以除以乘积 Z0 乘以这个量 lambda 的 S 次初等对称函数，也就是 lambda 0 lambda r+1。所以现在 lambda，这些实际上是期望值。

**[01:01:23–01:02:36]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

> of ZI, so now lambda I is the expectation value in the limit. Okay, so we now have a system of algebraic equations. So you have, you need to start by, you fix some polynomials, or polynomials of some theta functions of degree N, and you want to recover lambdas by inverting this relation. So how to do that? Well, the simple way to do this is to compute the introduce a generative function. So let's multiply it by this product. Multiply ATS of X and multiply by variable Z inverse to the power S. And let's take the sum from 0 to r+1. So then this is going to be just the product Y0 of X from 0 to r+1, 1 minus Z inverse.

……ZI 的，所以现在 lambda I 就是极限中的期望值。好，所以我们现在有一个代数方程组。所以你需要，你需要从，你先固定一些多项式，或者是某个 N 次 theta 函数的多项式，然后你想通过反解这个关系来恢复 lambda。那么怎么做呢？嗯，简单的方法是计算——引入一个生成函数。那么让我们用它乘以这个乘积。乘以 X 的 ATS，再乘以变量 Z 逆的 S 次幂。然后让我们从 0 到 r+1 求和。于是这就会是乘积 Y0 of X 从 0 到 r+1，1 减去 Z 逆。

**[01:02:36–01:03:10]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

> ZI, YI plus 1, divided by YI. So the left-hand side, we note it as R(x,z). So it's a holomorphic section of line bundle of degree N with respect to X, and it's a polynomial of degree r+1 with respect to Z inverse. So there's some finite dimensional set of parameters which control this thing. So this is kind of algebraic object.

……ZI，YI 加 1，除以 YI。所以左边，我们把它记作 R(x,z)。那么它是关于 X 的、次数为 N 的线丛的一个全纯截面，并且是关于 Z 逆的 r+1 次多项式。所以存在某个有限维的参数集合来控制这个东西。所以这算是一种代数对象。

**[01:03:15–01:03:54]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

> And the set of zeros, so if I set this to zero, I'll get an algebraic curve in elliptic curve cross P^1. So the elliptic curve is where X lives, and P^1 is where Z lives. And what does this curve describe? It describes the sheets of this function. So ZI, that's very...

然后零点集合，所以如果我把这个设为零，我就会得到椭圆曲线乘 P^1 中的一条代数曲线。所以椭圆曲线是 X 所在的地方，而 P^1 是 Z 所在的地方。那么这条曲线描述什么？它描述这个函数的各个叶。所以 ZI，这非常……

**[01:03:55–01:04:32]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

> Y is observation. So ZI's are fixed parameters. They were my Kaplan constants. Notice it's just one equation. It just has, this equation has many branches. So these are branches. So I'll start using this blackboard because we are getting too close and closer to where we want to get. And this is what we were working on with Igor Krichever, I mean, the last months when he was with us. So this is,

Y 是一个可观测量。所以 ZI 是固定参数。它们是我的 Kaplan 常数。注意这只是一个方程。它只是有，这个方程有许多分支。所以这些是分支。那么我开始用这块黑板，因为我们越来越接近我们想达到的地方了。而这是我和 Igor Krichever 一起研究的东西，我是说，在他和我们在一起的最后几个月里。所以这是，

**[01:04:32–01:05:04]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

> very much in the spirit of his view of many things. So if I draw this in this way, so this is x, very good, very good. No, no, no, z0 and z, etc. are fixed variables. Wait, wait, wait, wait, wait, let me draw this. Okay, so I'm drawing this now for the...

非常符合他对许多事情的看法。所以如果我这样画，那么这是 x，很好，很好。不，不，不，z0 和 z 等等是固定变量。等等等等，让我画这个。好，所以我现在正在为……画这个。

**[01:05:05–01:05:45]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

> Let me go to the rational limit so that I can draw things. Well, there are no good formulas in any case. Okay, let's not slow me down for the moment. Let me say something and then we can discuss. So over this point, my curve, so this is X plane, so this is infinity on the X line, and then these guys will be the points.

让我转到有理极限，这样我才能画东西。嗯，反正也没有好的公式。好，暂时别让我慢下来。让我说点什么，然后我们可以讨论。所以在这个点上面，我的曲线，所以这是 X 平面，所以这是 X 直线上的无穷远，然后这些家伙就是那些点。

**[01:05:45–01:06:26]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

> which Vanya is talking about, z0, z1, zr plus 1, and now the curve is a set of zeros of this equation, so then it will, you know, do something, and over, okay, maybe I should have written it in another direction, okay, what did you want to ask? There are no good formulas for y's in any case, so the formulas for y's are the solutions of an algebraic equation.

也就是 Vanya 在说的那些，z0, z1, zr 加 1，而现在这条曲线是这个方程的零点集合，所以它就会，你知道，做点什么，并且在，好，也许我本该朝另一个方向写，好，你想问什么？反正 y 没有什么好公式，所以 y 的公式就是一个代数方程的解。

**[01:06:26–01:07:06]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

> Go to Galois, you know, good formulas for Ys. Yeah, but it's as good as it gets. But the point is, so which I should have said, was that nevertheless the original parameters, the original variables A, which we had to fix, so they will be related to the periods. Yes, yes, yes, so the genus...

去找 Galois，你知道，Y 的好公式。对，但也就这样了。但关键是，我本该说的是，尽管如此，原本的参数，我们本来必须固定的那些原始变量 A，它们将会和周期有关。对，对，对，所以亏格……

**[01:07:07–01:07:52]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

> The genus is what you want. So the genus, this curve, is the product of r times N. Well, it's a curve of, so we're just accounting degree and using a junction formula. Okay, so you get the curve. So this is the curve. So this is the curve, and we want to say that this is a spectral curve. But it's a spectral curve for what? So we need to produce an operator.

亏格就是你要的。所以亏格，这条曲线的亏格，是 r 乘 N 的乘积。嗯，它是……的曲线，所以我们只是在算次数，并用一个伴随公式。好，于是你得到这条曲线。所以这就是那条曲线。所以这就是那条曲线，我们想说的是，这是一条谱曲线。但它是关于什么的谱曲线？所以我们需要构造一个算子。


## §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式

**[01:07:52–01:09:20]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

> So my claim is that there is an operator also, such that the determinant of that operator, which depends on two variables x and z, is equal to this object here. So let's build that, and then we'll discuss the details. So to get the operator, we need to now do both things. So we combine this orbit folding, which we had before, and we introduce the orbifold in the 2-4 plane. So now add surface defect. So we add surface defect by introducing also the Z_N-orbifold. And so in a sense, we are dealing with an orbifold structure with respect to a bigger group. And so the representations of this bigger group are labeled now by two integers.

所以我的断言是，也存在一个算子，使得那个算子的行列式（它依赖于两个变量 x 和 z）等于这里的这个对象。那么让我们把它构造出来，然后再讨论细节。为了得到这个算子，我们现在需要做两件事。所以我们把之前有的这个轨道折叠结合起来，并且我们在 2-4 平面中引入轨形。那么现在加上面缺陷。所以我们通过同时引入 Z_N-轨形来添加面缺陷。因此某种意义上，我们正在处理一个相对于更大群的轨形结构。于是这个更大群的表示现在由两个整数来标记。

**[01:09:20–01:10:00]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

> circular or linear quiver structure will get an extra dimension so now each each thing will become so this is now is Z_N cyclic structure and so on so that starts approaching so that becomes so the whole thing starts looking like a lattice model on the two-dimensional torus but it's pretty concretely very concretely what will happen was will be that now each

环形或线性箭图结构会得到一个额外的维度，所以现在每个每个东西都会变成，所以现在这是 Z_N 循环结构等等，所以那开始接近，所以那变成，所以整个东西开始看起来像二维环面上的一个格点模型，但这相当具体地，非常具体地，将会发生的是，现在每个

**[01:10:00–01:10:56]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

> Y-observable S YS will become now a bunch of Y-observables. So now Omega, so S labels representations of Z_{r+2} group and Omega labels representations of the Z_N group. So this guy is now, so I'm writing this, okay, so this is, and then, so this is going to be the product over all partitions of a given type.

Y-可观测量 S YS 现在会变成一堆 Y-可观测量。所以现在 Omega，所以 S 标记 Z_{r+2} 群的表示，而 Omega 标记 Z_N 群的表示。所以这个家伙现在是，所以我正在写这个，好，所以这是，然后，所以这会是对给定类型的所有分拆的乘积。

**[01:10:56–01:12:57]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

> S, and here, so here the condition, so this is if beta plus J-1 is equal to S modulo N, so this is an example of the projection, so this is delta beta plus, it means what? It means what? Sorry. Who is not zero. Oh, yeah, yeah, so back to the general case. Yeah, back to the general case. So I'm writing the formula for, I'm writing the microscopic formula first, and then we'll go to limit epsilon. There will be what? Wait, wait a second, okay. So now, basically, I can organize this rectangular collection of observables into a collection of diagonal matrices. So I will...

S，这里，所以这里的条件，所以这是如果 beta 加 J 减 1 等于 S 模 N，所以这是一个投影的例子，所以这是 delta beta 加，它意味着什么？它意味着什么？抱歉。哪个不是零。哦，对，对，所以回到一般情形。对，回到一般情形。所以我正在写公式，我先写微观公式，然后我们会取 epsilon 极限。会有什么？等等，等一下，好。所以现在，基本上，我可以把这组矩形的可观测量组织成一组对角矩阵。所以我会……

**[01:12:58–01:13:44]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

> It turns out that you can package everything into matrices. So I keep the index S, which is the quiver index, and organize N-1. So it's a diagonal N by N matrix. Why is it a matrix? Well, because of this shift. So if you have good eyes, you will see that I have one condition in one factor and another condition which has a shift by one.

结果你可以把一切都打包进矩阵。所以我保留指标 S，也就是箭图指标，并组织 N-1。所以这是一个 N 乘 N 的对角矩阵。为什么是矩阵？嗯，因为这个平移。所以如果你眼力好，你会看到我在一个因子中有一个条件，另一个条件是平移了一位的。

**[01:13:44–01:14:14]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

> another factor so it turns out that the way to organize these quantities into fractional qq-character which is now which is what we'll encode encode the limit shape of the system you write the product of matrices and the matrices will have the form C hat Z hat

另一个因子，所以结果是，把这些量组织成分数 qq-特征标的方法，现在这就是我们将编码系统的极限形状的东西，你写矩阵的乘积，而矩阵会具有形式 C hat Z hat

**[01:14:23–01:14:58]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

> y0 of x. So this is in the limit epsilon 1, epsilon 2 to 0, but the thing is that this is the similar sum, so it's a sum of the matrix product now, 0, z hat, s minus 1, and then it's a matrix of the Q2 characters, x, and then there is a, let's see, z.

y0 of x。所以在 epsilon 1, epsilon 2 趋于 0 的极限中，但问题是这是类似的求和，所以现在它是一个矩阵乘积的求和，0, z hat, s 减 1，然后它是一个 Q2 特征标的矩阵，x，然后有一个，让我看看，z。

**[01:15:02–01:15:36]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

> So where is C? So HATS stands for matrices. Not everything is diagonal. So far, Y is a diagonal, but there is one non-diagonal matrix in this business, and it generates the rest. So there is this matrix C, which is a cyclic shift with the multiplication by z inverse at the end. So it's a matrix nth root of z inverse.

那么 C 在哪里？所以 HATS 代表矩阵。并非一切都是对角的。到目前为止，Y 是对角的，但这件事里有一个非对角矩阵，并且它生成其余的东西。所以有这个矩阵 C，它是一个循环平移，末尾还乘以 z 逆。所以它是一个矩阵，z 逆的 n 次根。

**[01:15:36–01:16:08]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

> So this little shift which you have in these formulas can be packaged in the following statement that this matrix product, so it's a product which is ordered in some way, I think it's in that direction. So it has r+1 factors. The claim is that if you open brackets and decompose and reorder things, so here you have this shift matrix.

所以这些公式里的这个小平移可以打包成如下陈述：这个矩阵乘积，所以它是一个以某种方式排序的乘积，我想是朝那个方向。所以它有 r+1 个因子。断言是，如果你展开括号并分解、重新排序，所以这里你有这个平移矩阵。

**[01:16:08–01:17:25]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

> raised to the power S. The coefficient of this object will be the collection of the qq-characters, so fractional qq-characters. So this is again a diagonal matrix whose entries are now the fractional qq-characters. And the main theory about fractional qq-characters is that the expectation values are also regular. So Z matrix It's a diagonal matrix again, so its entries are z i omega, and so z i omega plus 1 over z i omega is q i omega. So now that we have both quiver and the surface defect, we have these fractional couplings in abundance, so we can parameterize them in this way. So this is regular, and so it's a holomorphic section.

的 S 次幂。这个对象的系数将会是 qq-特征标的集合，也就是分数 qq-特征标。所以这又是一个对角矩阵，其元素现在是分数 qq-特征标。而关于分数 qq-特征标的主要理论是，期望值也是正则的。所以 Z 矩阵它又是一个对角矩阵，所以它的元素是 z i omega，于是 z i omega 加 1 除以 z i omega 是 q i omega。所以现在既然我们同时有箭图和面缺陷，我们就有大量的这种分数耦合，所以我们可以用这种方式来参数化它们。所以这是正则的，因此它是一个全纯截面。

**[01:17:26–01:18:36]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

> of degree 1 bundle. And so that's the whole excitement, that it's just degree 1. So it has only one, it's degree 1 because of that. You see, by doing this, Z_N-orbifold, I've managed to factorize my Y-observable into products of something of rank 1. So more geometrically, so previously, so the Y-observable, without surface defect was the it was a kind of fiber of the rank n-sheaf and now with the surface defect I'm splitting into into one-dimensional components just splitting it with the surface and so this is a homomorphic section of degree 1 bundle and now I'm organizing them in this diagonal matrix and so now this is an operator so let me call it

次数为 1 的丛的。所以这就是全部令人兴奋的地方，它只是次数 1。所以它只有一个，由于那个，它是次数 1。你看，通过这样做，Z_N-轨形，我成功地把我的 Y-可观测量分解成一些秩为 1 的东西的乘积。所以更几何地，所以之前，所以没有面缺陷的 Y-可观测量是，它像是秩 n 层的某种纤维，而现在有了面缺陷，我把它拆成一维的分量，只是用面把它切开，所以这是次数 1 丛的一个全纯截面，现在我把它们组织进这个对角矩阵，所以现在这是一个算子，所以让我把它叫作

**[01:18:36–01:19:38]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

> D hat of X and Z. And as a function of X, now we take a limit and do everything on the expectation values. So this is now expectation values, expectation values, expectation values. And look at what have we achieved. This is an operator-valued function of X and Z. As a function of X, it's a linear function. It's a section of degree one line bundle. As a function of Z, well, it's still a polynomial of some degree, but it's built out of very simple things. So if I want to reconstruct these entries, I need to learn how to factorize the matrix into the product of matrices of the form one minus a shift operator.

D hat of X and Z。而作为 X 的函数，现在我们取一个极限，一切都在期望值上进行。所以现在这是期望值、期望值、期望值。看看我们取得了什么。这是 X 和 Z 的一个算子值函数。作为 X 的函数，它是一次函数。它是次数为 1 的线丛的一个截面。作为 Z 的函数，嗯，它仍然是一个某个次数的多项式，但它是用非常简单的东西构造出来的。所以如果我想重构这些元素，我需要学会如何把矩阵分解成形如 1 减去一个平移算子的矩阵的乘积。

**[01:19:39–01:20:40]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

> and Anton Dzhamay here is one of the experts on that in this business but if you are a very simple minded person we just look at the solutions of the equation this is equal to zero so if you solve this equation well it's a matrix product so one of the factors will have to annihilate this guy so you can actually recover the entries from the eigenfunction So if you know the kernel of this operator, you will recover eventually these guys. There's a bit of a story of how to deal with the multivariateness and so on, and I will not get into that. So what's the relation of that? I'm almost finished with this part of the story. What's the relation of this matrix relation equation with this equation? That's the relation.

而这里的 Anton Dzhamay 是这行里那方面的专家之一，但如果你是个头脑非常简单的人，我们就看这个方程等于零的解，所以如果你解这个方程，嗯，它是一个矩阵乘积，所以其中一个因子将不得不湮灭这个家伙，所以你实际上可以从本征函数恢复这些元素。所以如果你知道这个算子的核，你最终会恢复这些家伙。关于如何处理多变量性之类的，有一些故事，我不会深入。那么那和这个的关系是什么？我这部分故事快讲完了。这个矩阵关系方程和这个方程的关系是什么？那就是关系。

**[01:20:46–01:21:24]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

> Okay, let's, let's, now let's get, no, no, no, we get Lax operator without, this is the relation, so the relation is this one, this is the relation. If you take the determinant of this operator, the right-hand side or left-hand side, the left-hand side will be the product of determinants, and then a simple fact about the products of shift matrix and diagonal matrix. If A is a diagonal matrix,

好，我们，我们，现在让我们得到，不，不，不，我们得到 Lax 算子，没有，这就是关系，所以关系就是这个，这就是关系。如果你取这个算子的行列式，右边还是左边，左边将是行列式的乘积，然后有一个关于平移矩阵和矩阵的乘积的简单事实。如果 A 是一个对角矩阵，

**[01:21:25–01:21:58]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

> Then the determinant of this guy is simply 1-Z inverse determinant of A. We can do it in exercises. So the determinant will factorize, and lo and behold, these Ys without heads are just the products of the fraction of Ys. So these are just determinants of the Ys with heads. And also ZIs are determinants of capital ZI heads, and so on and so forth.

那么这个家伙的行列式就是简单的 1-Z 逆乘以 A 的行列式。我们可以在练习里做这个。所以行列式会分解，你瞧，这些没有 hat 的 Y 就是分数 Y 的乘积。所以这些就是带 hat 的 Y 的行列式。还有 z_i 是带 hat 的大写 ZI 的行列式，等等等等。


## §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统

**[01:21:59–01:22:28]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

> So, if my determinant vanishes, which is where my spectral curve sits, then this operator has a kernel, and so then I can play this game of solving for this Y. Now, where is the Lax operator? This is not yet the Lax operator of the form we understand. Let me do it in the rational case.

所以，如果我的行列式为零，也就是我的谱曲线所在之处，那么这个算子有核，于是我可以玩这个求解这个 Y 的游戏。现在，Lax 算子在哪儿？这还不是我们理解的那种形式的 Lax 算子。让我在有理情形下做一下。

**[01:22:28–01:23:02]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

> And I'll leave it to you as an exercise to do it in the elliptic case. It should not be that difficult. In the rational case, because D is a degree 1 polynomial in X, there's a general formula for degree 1 polynomials, right? So this is X times D0 of Z plus D1 of Z.

我会把它作为练习留给你们，在椭圆情形下做。应该不会太难。在有理情形下，因为 D 是关于 X 的 1 次多项式，而 1 次多项式有一个通用公式，对吧？所以这是 X 乘以 D0 of Z 加上 D1 of Z。

**[01:23:05–01:23:35]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

> Now, d0 of z is actually a very simple thing. In order to extract d0, we just need to take a limit when x goes to infinity. And the only way we can get something linear in x is that we extract x from here, and here we just replace them by unity. So d0 is simply the product of 1 minus c hat zi hat.

现在，d0 of z 其实是一件非常简单的东西。为了提取 d0，我们只需要取 x 趋于无穷时的极限。而我们得到关于 x 线性东西的唯一方式是，我们从这里提取出 x，而这里我们只需把它们替换为 1。所以 d0 就是 1 减去 c hat zi hat 的乘积。

**[01:23:40–01:25:22]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

> So we can write this as d0 of z times x minus l hat of z, where l hat of z will be now the Lax operator, which is d0 z inverse d1 of z. So now this object has singularities in z variable, because by this formula, the determinant of d0 of z is simply 1 minus z inverse zi. So singularities, so the poles, so poles of L of z are at z equals z0, z1, zr plus 1, and therefore, so we can rewrite it as a sum with some residues.

所以我们可以把它写成 d0 of z 乘以 x 减去 l hat of z，其中 l hat of z 现在将是 Lax 算子，也就是 d0 z 逆 d1 of z。所以现在这个对象在 z 变量中有奇点，因为根据这个公式，d0 of z 的行列式就是 1 减去 z 逆 zi。所以奇点，所以极点，所以 L of z 的极点在 z 等于 z0, z1, zr 加 1 处，因此，所以我们可以把它重写成一个带有一些留数的求和。

**[01:25:23–01:25:58]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

> And because of the nature of this operator, the residues would be rank 1 matrices. Simply, why they're rank 1? That's simply because, well, when you invert an operator, which is a polynomial in Z, the residues, so the poles are at the zeros of the determinant, and the residues are essentially the projections of the kernel of the dual operator.

而且由于这个算子的性质，留数会是秩 1 矩阵。简单地说，为什么它们是秩 1？那只是因为，嗯，当你对一个算子求逆时，而它是 Z 的多项式，留数，所以极点在行列式的零点处，而留数本质上是其对偶算子核的投影。

**[01:25:58–01:26:26]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

> depend on everything. L hat depend on Z hat. And if you like, yeah, maybe you can organize them into A's. So they contain information both about the theory without surface defect, which from the point of view of integral system are integrals of motion.

依赖于一切。L hat 依赖于 Z hat。如果你愿意，对，也许你可以把它们组织成 A。所以它们既包含关于没有面缺陷的理论的信息，从可积系统的观点来看这些是运动积分。

**[01:26:26–01:27:43]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

> but they have twice as much information in there because the surface defect brings the data of these ZI's which are not visible in the bulk theory and so these are actually degrees of freedom which actually change in the lax flow ZI's are the parameters of the surface defect The product, so the product of omega, okay, so z i hat is, for each i, it's n numbers. The product is fixed by their gauge coupling constant, which leaves you with n-1 parameters. So these are dynamical parameters. So that way you have n-1 dynamical parameters times r. And the total dimension of the phase space would be twice that.

但它们那里有双倍的信息，因为面缺陷带来了这些 ZI 的数据，这些在体理论中不可见，所以它们其实是自由度，在 Lax 流中真正改变。ZI 是面缺陷的参数。乘积，所以 omega 的乘积，好，所以 z i hat 是，对每个 i，它是 n 个数。乘积由它们的规范耦合常数固定，这就给你留下 n-1 个参数。所以这些是动力学参数。这样你就有 n-1 个动力学参数乘以 r。而相空间的总维数将是其两倍。

**[01:27:45–01:28:24]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

> because that also includes the integrals of motion. Okay, so now this is Lax operator and no, A's are just integrals of motion. Yes, okay, so okay, so okay, once again, so we have A alpha S, so A alpha S, right, so these were our parameters, so we don't get more parameters by orbifolding.

因为那也包括运动积分。好，所以现在这是 Lax 算子，不，A 只是运动积分。对，好，所以好，所以好，再说一遍，所以我们有 A alpha S，所以 A alpha S，对吧，所以这些是我们的参数，所以我们不会通过轨形化得到更多参数。

**[01:28:24–01:28:57]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

> So how many parameters we have here? So we have N and we have R plus, originally we had r+2, but of these R are parameters which are corresponding to the dynamic gauge group plus 2 which are masses. Now out of these N parameters, because of this relation, the centers of masses are sent to masses.

那么我们这里有多少参数？我们有 N，还有 R 加上，本来我们有 r+2，但其中 R 是参数，对应于动力学规范群，加上 2 个是质量。现在在这 N 个参数中，由于这个关系，质心被送到质量。

**[01:28:59–01:30:00]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

> So these are dynamical, plus 1, which is the external parameter, which is the mass parameter. So you have N-1 times R times R coulomb modulus. So these are the parameters of your theorem. In fact, that should be the genus of the curve. Yes, yes. So they count, so for each of these rank N sheaves, the parabolic structure of the sheaf along the curve requires additional parameters because now the quotients can have no trivial first Chern class. So I'm counting all of those and these are the counting parameters. Right. Okay, so this is called, so this is going to be the Lax operator of Gaudin.

所以这些是动力学的，加上 1，也就是外部参数，是质量参数。所以你有 N-1 乘以 R 乘以 R 库仑模量。所以这些是你的定理的参数。事实上，那应该是曲线的亏格。对，对。所以它们计数，所以对于这些秩 N 的每个层，层沿曲线的抛物结构需要额外的参数，因为现在商可以具有非平凡的第一陈类。所以我把所有这些都数进来，而这些就是计数参数。对。好，所以这叫作，所以这将是 Gaudin 的 Lax 算子。

**[01:30:00–01:30:35]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

> Garnier system on genus 0 curve with r plus 3 punctures, additional punctures being at 0 and infinity. So in order to make from this Lax operator an holomorphic Higgs field, we multiply by dz. And so maybe divide by 0. Multiply by, so the Higgs field.

亏格 0 曲线上带 r 加 3 个刺点的 Garnier 系统，额外的刺点在 0 和无穷远。所以为了从这个 Lax 算子得到一个全纯 Higgs 场，我们乘以 dz。所以也许除以 0。乘以，所以 Higgs 场。

**[01:30:35–01:31:10]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

> is dz over z times this Lax operator. And I don't have time to verify that when z goes to zero, when z goes to infinity, this operator approaches the diagonal matrix whose eigenvalues are determined by the masses, by these masses. So these are the eigenvalues. So these eigenvalues of the residue of phi at zero or infinity.

是 dz 除以 z 乘以这个 Lax 算子。而我没有时间验证当 z 趋于零、当 z 趋于无穷时，这个算子趋近于对角矩阵，其特征值由质量、由这些质量决定。所以这些就是特征值。所以这些是 phi 在零或无穷处的留数的特征值。

**[01:31:12–01:31:39]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

> So it's a Hitchin system, a kind of meromorphic Hitchin system, where the Higgs field has generic eigenvalues over 0 and infinity, but has rank 1 residue over the points Z0, Zr plus 1. Maybe I overdid it, so maybe... I don't know, it's okay.

所以这是一个 Hitchin 系统，一种亚纯 Hitchin 系统，其中 Higgs 场在 0 和无穷处有一般特征值，但在点 Z0, Zr 加 1 处有秩 1 的留数。也许我做过头了，所以也许……我不知道，没关系。

**[01:31:40–01:32:22]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

> We can scale, I mean, so these guys, Z, were defined up to overall scheme, so I can set one of them to be 1, and so then you'll be left with r parameters. All right. No, no, no, no, the symmetry has been completely, there's no symmetry. The symmetry was used in constructing this, but it can totally disappear. It's interesting. Who has what? Ah, okay, so since LIs are...

我们可以缩放，我是说，所以这些家伙，Z，是在整体缩放意义下定义的，所以我可以把其中一个设为 1，于是你就剩下 r 个参数。好吧。不，不，不，不，这个对称性已经完全，没有对称性。这个对称性在构造这个时被用到了，但它可以完全消失。这很有趣。谁有什么？啊，好，所以既然 LI 是……


## §8 面缺陷期望值、Hamilton–Jacobi 关系与 Lagrange 子簇

**[01:32:22–01:33:05]** §8 面缺陷期望值、Hamilton–Jacobi 关系与 Lagrange 子簇 · 定理

> rank 1, so these are rank 1, so we can do witness products, U, I, when U is a vector and V is a covector, there is a symplectic structure, so these are, okay, okay, very good question, very good question, so why is, how come, where is the Poisson structure? So we need to think about the following, that if we take the expectation value of the surface defect, so this is the

秩 1，所以这些是秩 1，所以我们可以做 wedge 乘积，U, I，当 U 是向量而 V 是余向量时，存在一个辛结构，所以这些是，好，好，非常好的问题，非常好的问题，所以为什么，怎么会，Poisson 结构在哪里？所以我们需要考虑下面这件事，如果我们取面缺陷的期望值，那么这是

**[01:33:05–01:34:24]** §8 面缺陷期望值、Hamilton–Jacobi 关系与 Lagrange 子簇 · 定理

> expectation, so this is the, okay, let me just write it, so it's a surface defect expectation value, if I compute its derivative with respect to ZIS example, okay, almost by definition, so first of all, if I compute the derivative with respect to q_{s,ω}, if you normalize it properly, so that will give you the expectation value of the maybe multiplied by epsilon-1. So this is going to give me something like A S omega plus epsilon-1 S omega. So this is the expectation value of the fractional instanton charge, which you can extract from the expansion of the Y-observable of infinity. And in the limit, in the classical limit epsilon-1, epsilon-2 to 0, so this psi will behave

期望值，所以这是，好，让我把它写出来，所以它是一个面缺陷期望值，如果我计算它对 z_i 的导数，比如说，好，几乎按定义，首先，如果我计算对 q_{s,ω} 的导数，如果你适当归一化，那么那会给你期望值，也许乘以 epsilon-1。所以这会给我类似 A S omega 加上 epsilon-1 S omega 的东西。所以这是分数瞬子电荷的期望值，你可以从无穷远处 Y-可观测量的展开中提取它。而在极限中，在经典极限 epsilon-1, epsilon-2 趋于 0 中，所以这个 psi 会表现得

**[01:34:24–01:34:59]** §8 面缺陷期望值、Hamilton–Jacobi 关系与 Lagrange 子簇 · 定理

> In the quasi-classical way, when S depends on whatever parameters we had, so Z, I, Z, S, Omega, A, S, Omega, and so on. And so this relation will become the relation that the derivative of S with respect to Z will give you the actual entries of U.

以准经典的方式，当 S 依赖于我们有的那些参数时，所以 Z, I, Z, S, Omega, A, S, Omega，等等。于是这个关系将变成这样的关系：S 对 Z 的导数会给出 U 的实际元素。

**[01:34:59–01:35:32]** §8 面缺陷期望值、Hamilton–Jacobi 关系与 Lagrange 子簇 · 定理

> and V vectors. Now, the way to understand this relation is that this is the Hamilton-Jacobi potential which expresses the momenta through coordinates. And so this is where you can derive the symplectic structure on the residues of this Lax operator. So this enumerative geometry produces for you kind of a Lagrangian subvariety.

和 V 向量。现在，理解这个关系的方式是，这是 Hamilton–Jacobi 势，它通过坐标来表达动量。所以这就是你可以推导出这个 Lax 算子留数上的辛结构的地方。所以这种枚举几何为你产生一种拉格朗日子簇。

**[01:35:32–01:36:39]** §8 面缺陷期望值、Hamilton–Jacobi 关系与 Lagrange 子簇 · 定理

> in the phase space of this integrable system, which is generic. So we describe this phase space not point by point, but Lagrangian sub-variety by Lagrangian sub-variety. So that moduli relation, which is the product is equal to the positions of these points, are the dynamical variables. So the coordinates on the phase space and momenta are derived from this Lagrangian subvariety. Okay, so after we've grown the muscle with the linear, with the finite A-type theory, there is a similar but slightly more complicated formula for the original A_0-hat theory, which involves the infinite product in both directions, which is the kind of the matrix version of the product formula for the Jacobi theta function.

在这个可积系统的相空间中，而它是一般的。所以我们不是逐点描述这个相空间，而是逐拉格朗日子簇地描述。所以那个模空间关系，也就是乘积等于这些点的位置，是动力学变量。所以相空间上的坐标和动量是从这个拉格朗日子簇推导出来的。好，所以在用线性、用有限 A 型理论练过肌肉之后，对原来的 A_0-hat 理论有一个类似但稍微更复杂的公式，它涉及两个方向的无穷乘积，这有点像 Jacobi theta 函数的乘积公式的矩阵版本。


## §9 仿射 Â_0 情形、Jacobi 三重积与 Krichever 的椭圆 Calogero–Moser Lax 算子

**[01:36:39–01:37:50]** §9 仿射 Â_0 情形、Jacobi 三重积与 Krichever 的椭圆 Calogero–Moser Lax 算子 · `ChN §8.4 p.44` · 注

> and the formula for Jacobian theta function has a left-hand side and a right-hand side and so the left-hand side will have the product of these guys where the role of yi will be played by y hat without i because there is only one gate group but it's shifted by epsilon 3 and so i now becomes an integer valued and the right hand side will have the qq-characters which again are shifted so and but these interesting products will contain so they will become like Q to the quadratic function and so this is the right hand side of Jacobi identity except that it's now dressed with qq-characters and matrices infinite product here it's finite because it's a finite

而 Jacobi theta 函数的公式有左边和右边，所以左边会有这些家伙的乘积，其中 yi 的角色将由不带 i 的 y hat 来扮演，因为只有一个规范群，但它被 epsilon 3 平移，所以 i 现在变成整数值，而右边会有 qq-特征标，它们又被平移了，所以而且这些有趣的乘积会包含，所以它们会变成类似 Q 的二次函数的东西，所以这是 Jacobi 恒等式的右边，只不过现在它用 qq-特征标和矩阵装饰起来了，这里的无穷乘积是有限的，因为它是有限的

**[01:37:50–01:38:31]** §9 仿射 Â_0 情形、Jacobi 三重积与 Krichever 的椭圆 Calogero–Moser Lax 算子 · `ChN §8.4 p.44` · 注

> Dynkin diagram. And for the affine case, the product will be infinite as in Jacobi triple product identity, which, okay, we should, so we now call it like it's a boson-fermion correspondence, right? So it's a correspondence between Fock space built on fermions and Fock space built on bosons. That's the way we prove it. Right, which, and you can, so there are different, so in this,

Dynkin 图。而对于仿射情形，乘积将是无穷的，就像 Jacobi 三重积恒等式那样，这个，好，我们应该，所以我们现在把它叫作玻色–费米对应，对吧？所以它是建立在费米子上的 Fock 空间与建立在玻色子上的 Fock 空间之间的对应。这就是我们证明它的方式。对，而，你可以，所以有不同，所以在这个，

**[01:38:31–01:39:01]** §9 仿射 Â_0 情形、Jacobi 三重积与 Krichever 的椭圆 Calogero–Moser Lax 算子 · `ChN §8.4 p.44` · 注

> approach. Jacobi is actually A_0-hat. It's not SO2. And then out of that, by, again, this song and dance with projections, you can get any algebra. And so the analog of this D hat will be the yet another representation of the Lax operator of elliptic Calogero–Moser system found by Krichever, but which keeps showing up new faces. And so...

方法里。Jacobi 其实是 A_0-hat。它不是 SO2。然后从那里，通过，又是这套关于投影的又唱又跳，你可以得到任何代数。所以这个 D hat 的类似物将是 Krichever 发现的椭圆 Calogero–Moser 系统的 Lax 算子的又一个表示，但它不断以新面孔出现。所以……

**[01:39:01–01:39:16]** §9 仿射 Â_0 情形、Jacobi 三重积与 Krichever 的椭圆 Calogero–Moser Lax 算子 · `ChN §8.4 p.44` · 注

> As this problem, Igor's legacy keeps going on. I apologize for going over time. Let's thank Nikita. Wonderful.

正如这个问题，Igor 的遗产继续延续。我为超时道歉。让我们感谢 Nikita。太棒了。
