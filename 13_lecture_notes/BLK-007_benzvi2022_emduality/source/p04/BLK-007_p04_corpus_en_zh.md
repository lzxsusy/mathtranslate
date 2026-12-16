# David Ben-Zvi, INI 2022, The Langlands Program as Electric-Magnetic Duality · 第 4 讲（4/4）— 英中对照

英文＝转写纠错稿，中文＝对照本系列 BLK-007 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。
本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。


## §1 开场：从各维缺陷到余维一缺陷

**[00:00:00–00:01:06]** §1 开场：从各维缺陷到余维一缺陷 · 引子

> Thank you very much. I guess maybe my job is the last speaker, but I wanted to thank the organizers for, I think, what's been a really inspiring workshop. I've seen a lot of connections, a lot of beautiful ideas, so thank you very much. Let me remind you last time we started talking about, we had this kind of picture, we have these two different theories. There's a kind of an automorphic theory and a Galois or spectral theory. This was kind of automorphic and this was maybe the spectral side or the Galois side in the Langlands program.

非常感谢。我想我的任务大概是作为最后一位讲者，但我要感谢组织者，因为我觉得这是一次非常鼓舞人心的工作坊。我看到了很多联系、很多美妙的想法，所以非常感谢。让我提醒大家，上次我们开始谈论时，我们有过这样一幅图景：我们有两个不同的理论。一类是自守理论，另一类是 Galois 理论或谱理论。这一类是自守，这一类也许是 Langlands 纲领中的谱侧或 Galois 侧。

**[00:01:06–00:01:35]** §1 开场：从各维缺陷到余维一缺陷 · 引子

> This had to do with algebraic geometry. This had to do with topology. This, in physics, this kind of picked out magnetic phenomena, and this kind of picked out sort of electric phenomena. And what we started talking about last time was going through defects of different dimensions and seeing what their effect was. There wasn't a whole lot in dimension zero. Gauge theories don't tend to have a lot of local operators, so these were kind of a little hard to

这一类与代数几何有关。这一类与拓扑有关。在物理中，这一类挑出了磁性现象，而这一类挑出了电性现象。上次我们开始谈论的是，逐一考察不同维数的缺陷，看看它们的效果。零维里没有太多东西。规范理论通常没有很多局部算子，所以这些有点难以

**[00:01:35–00:02:01]** §1 开场：从各维缺陷到余维一缺陷 · 引子

> To find the manifestations that are there. But dimension one, these are these line operators, and these had to do with, this is kind of the most important part of this subject, and this had to do with creating a magnetic monopole, or measuring the holonomy of a connection. These are the basic operators that appeared, and these corresponded to the most important things here, which are the Hecke operators and the kind of trace functions.

……找到那里存在的表现。但一维，就是这些线算子，它们与——这是这门学科最重要的部分——制造磁单极子，或者测量联络的和乐有关。这些是出现的基本算子，它们对应于这里最重要的东西，也就是 Hecke 算子和各类迹函数。

**[00:02:01–00:02:17]** §1 开场：从各维缺陷到余维一缺陷 · 引子

> So this is somehow the core that keeps this going. I talked a little bit in dimension two, these surface defects, and I said these surface operators, and these had to do with ramification in the Langlands Program. This had to do with putting level structures.

所以这某种程度上是让这门学问持续下去的核心。我在二维讲过一点，这些曲面缺陷，我说这些曲面算子，它们与 Langlands 纲领中的分歧有关。这与加入级结构有关。

**[00:02:17–00:02:44]** §1 开场：从各维缺陷到余维一缺陷 · 引子

> I forgot to give the physics example, you know, what Faraday would say, which is the picture of a solenoid. So a natural example of a surface defect in electric magnetism is a solenoid. That's something that has extended, one-dimensional extension, you wrap an electric wire, I actually don't know my physics, my electromagnetism, but you wrap a coil of wire, and this extends one-dimensional in space and one-dimensional in time. So that's a typical two-dimensional defect.

我忘了给出物理中的例子，你知道，Faraday 会怎么讲，就是螺线管的图像。所以电磁中曲面缺陷的一个自然例子是螺线管。那是一种延展——一维延展——的东西，你绕一根电线，其实我不太懂我的物理、我的电磁学，但你绕一圈线圈，它在空间上延展一维、在时间上延展一维。所以那是一个典型的二维缺陷。

**[00:02:45–00:03:41]** §1 开场：从各维缺陷到余维一缺陷 · 引子

> In electromagnetism. But what I wanted to talk about today was co-dimension one or dimension three defects in this theory and what do they mean for the Langlands Program. And so let me just start a little bit in the point of view of field theory. You can think about when we're talking about co-dimension one, The natural, you know, so here's a kind of a picture of a co-dimension one defect, so in spacetime. So you can imagine you have a quantum field theory going on in spacetime, and then there's something happening in some co-dimension one submanifold. So that's a kind of very extreme kind of defect. What you really naturally want to do is start to think about

在电磁学中。但我今天想讲的是这个理论中余维一或三维的缺陷，以及它们对 Langlands 纲领意味着什么。所以我先从场论的观点稍微讲一下。当谈到余维一时，自然……你知道，这里是一幅余维一缺陷的图景，在时空中。所以你可以想象有一个量子场论在时空中进行，然后某个余维一的子流形上发生了一些事情。那是一种非常极端的缺陷。你真正自然想做的是开始考虑


## §2 场的界面、边界条件与 Langlands 函子性

**[00:03:41–00:04:06]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

> It's easier to start thinking actually about interfaces where you have two different quantum field theories on the two different sides. So something in co-dimension one can separate. You can have a case where it separates a manifold into two parts. And you can imagine studying in quantum field theory interfaces between two different field theories of the same dimension. So here I have a green theory and I have a yellow theory.

更容易的做法其实是先考虑界面：两个不同的量子场论位于两侧。所以余维一的东西可以分隔。你可以有一种情形，它把一个流形分成两部分。你可以想象在量子场论中研究同一维数的两个不同场论之间的界面。所以这里我有一个绿色理论和一个黄色理论。

**[00:04:06–00:04:36]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

> And I have the green theory makes sense on any manifold. Yellow theory makes sense on any manifold. But then I can try to talk about a notion of an interface between the theories, which is evaluating the theory on kind of bipartite manifolds. I have the green parts and the yellow parts, and they might talk to each other. So that's a notion of an interface in topological field theory. And this is, so interfaces are the natural, kind of the natural class of morphisms, natural idea of morphisms.

我有绿色理论，它在任何流形上都有意义。黄色理论在任何流形上都有意义。但之后我可以试着谈论这两个理论之间的一种界面概念，也就是在某种分块（bipartite）流形上计算这个理论。我有绿色的部分和黄色的部分，它们可能彼此交流。所以这就是拓扑场论中界面的概念。于是，界面是自然的——是自然的一类态射，是自然的态射观念。

**[00:04:36–00:05:05]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

> Morphisms between quantum field theories. Here, specifically, I'm talking about topological field theories. So an interface will be, so in particular, an interface will be something that I can define on, you know, arbitrary geometry of this. That's why I said a defect. It's something I can put on an arbitrary dimension, could mention one thing, but in particular, if I have my favorite, say, for example, three-manifold, I can imagine putting the,

量子场论之间的态射。这里具体来说，我谈的是拓扑场论。所以界面将会是——特别是，一个界面是我可以在任意几何上定义的某种东西。这就是为什么我说缺陷。它是我可以放到任意维数上的东西，〔?〕，但特别是，如果我有我最喜欢的，比如说一个三维流形，我可以想象把

**[00:05:05–00:05:33]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

> Having my three-manifold cross an interval, then putting some interesting interface, and then putting my yellow theory on this three-manifold. So in other words, studying the geometry of just an interval. Manifold, so I take an M, cross an interval, at halftime I put in a defect. And so this kind of picture means that this theory gives me a map from kind of the...

让我的三维流形乘以一个区间，然后放入某个有趣的界面，再把这个黄色理论放在这个三维流形上。换句话说，只研究一个区间的几何。流形，所以取一个 M 乘以区间，在中途放入一个缺陷。于是这样一幅图景意味着，这个理论给出一个从……的映射。

**[00:05:33–00:06:01]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

> So the green theory on M, this defines a morphism from the green theory on M to the yellow theory on M. So that's kind of the data you get for what you might think, what is the morphism of field theories? The kind of thing you'd want a morphism of field theories to do in particular would be for any manifold, you know, any one, two, three manifold, whatever I attach to the green theory on M should give a map to the yellow theory on M and vice versa.

所以绿色理论在 M 上，这定义了一个从 M 上的绿色理论到 M 上的黄色理论的态射。所以这大概就是你得到的数据，你可能会想，场论的态射是什么？你希望场论的态射特别能做到的是，对任何流形，你知道，任何一维、二维、三维流形，我附加到 M 上绿色理论的任何东西，都应该给出到 M 上黄色理论的映射，反过来也一样。

**[00:06:01–00:06:30]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

> I'm not being careful about orientations. So that's the data of an interface. It's the natural notion of morphism in field theories. So in the Langlands program, you can imagine that, so suppose I have this theory. This A_G is supposed to be equivalent to B_{G^∨}.

我并不仔细区分定向。所以这就是一个界面的数据。它是场论中自然的态射概念。于是在 Langlands 纲领中，你可以想象，假设我有这个理论。这个 A_G 应该等价于 B_{G^∨}。

**[00:06:30–00:06:57]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

> Whatever kind of interfaces I can talk about here should correspond to interfaces also known as domain walls. These quote-unmentioned defects should correspond on the two sides. If you have an equivalent of field theories, anything I can do here should correspond to something I can do here. And so this electric-magnetic duality for interfaces, a special case of it in some sense, includes the case of things like Langlands functoriality.

我在这里能谈论的任何界面，都应该对应于界面，也叫畴壁。这些〔?〕缺陷应该在两侧对应。如果你有一个场论的等价，我在这里能做的任何事情都应该对应于我在这里能做的某件事。所以界面的这种电磁对偶——在某种意义上它的一个特例——包含了像 Langlands 函子性这样的情况。

**[00:06:57–00:07:28]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

> So the idea of Langlands functoriality, as Sol explained, comes from a special case here. Again, when I say this, of course, I'm not claiming I understand Langlands functoriality, right? Like this proves, you know, this is just a way of putting it in a box, right? But what is Langlands functoriality about? I had a map. I had a homomorphism of dual groups. Oh, I'm not supposed to be writing here. Well, okay. Suppose I had a homomorphism of algebraic groups.

所以 Langlands 函子性的想法，正如 Sol 所解释的，来自这里的一个特例。再说一次，我这么说的时候，当然并不是声称我理解 Langlands 函子性，对吧？好像这证明了什么——你知道，这只是把它放进一个框子里的一种方式，对吧？但 Langlands 函子性到底讲什么？我有一个映射。我有一个对偶群之间的同态。哦，我不该写在这里。好吧。假设我有一个代数群之间的同态。

**[00:07:28–00:07:56]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

> Then I can imagine that if you have a homomorphism of algebraic groups, then if I have, say, a Galois representation into H^∨, I can compose it to get a Galois representation into G^∨. And so as a result, if I get the space of Galois representations, which I'm calling this local systems, gets a map to go, there's a natural map on spaces of Galois representations, and you can push forward.

那么我可以想象，如果你有一个代数群之间的同态，那么如果我有，比方说，一个到 H^∨ 的 Galois 表示，我就可以复合它，得到一个到 G^∨ 的 Galois 表示。因此，如果我取得 Galois 表示组成的空间——我把它叫做局部系统——它得到一个映射，在 Galois 表示空间上有一个自然的映射，你可以前推。

**[00:07:56–00:08:25]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

> This gives you an operation between everything we do in the algebraic geometry on one side to the algebraic geometry on the other side. So the idea is that a map of dual groups gives a very special kind of interface. It gives them a way of taking anything I do on this Galois theory for H^∨ to get it mapped to G^∨. So this is an example of an interface.

这给出一个操作，把一侧代数几何中我们做的一切，映到另一侧代数几何中去。所以想法是，对偶群之间的映射给出一种非常特殊的界面。它给出一种方式，把我在 H^∨ 的 Galois 理论上做的任何事情映射到 G^∨。所以这是一个界面的例子。

**[00:08:25–00:08:50]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

> It's just a very simple one. It's just coming from a map of groups. Under this duality, this is what's all explained with this idea of functorial lifting. All of a sudden, on the other side of the Langlands correspondence, let's go all the way here, this means that you have the automorphic theory for H. And H, again, H means the dual, I don't know, the dual of this H^∨ I started with.

它只是一个非常简单的例子。它只是来自群之间的映射。在这个对偶下——这一切都用函子提升的想法来解释。突然之间，在 Langlands 对应的另一侧，让我们一路走到这里，这意味着你有一个 H 的自守理论。而这个 H，再说一次，H 指的是对偶——我不知道——是我开始时的那个 H^∨ 的对偶。

**[00:08:51–00:09:19]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

> And you're supposed to have an operation that goes from the automorphic theory for H to the automorphic theory for G. There's some interface given here. And one way to tell that this can't ever be something super easy is that, you know, these groups, for example, don't need to talk to each other at all. There needn't be any maps between H and G. So this is definitely not something that's given in any obvious way in general, but it includes things like the theory of Eisenstein series. There are cases where you can write it down, but most of the time you can't in any obvious way.

而且你应该有一个操作，从 H 的自守理论到 G 的自守理论。这里给出了某个界面。要看出这绝不可能是一件超级容易的事，一个办法是，你知道，这些群，例如，完全不需要互相交谈。H 和 G 之间不必有任何映射。所以一般说来，这绝不是以任何显然的方式给出的东西，但它包括诸如 Eisenstein 级数的理论。有些情形你可以把它写下来，但大多数时候你无法以任何显然的方式写下来。

**[00:09:19–00:09:48]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

> So this is where Langlands Functoriality might be described here. I'm not giving any insight at all about Langlands Functoriality. I'm just saying where would I put it here. But what I'd like to talk about is a little simpler, maybe, or a little different, which is, let me make my life a little easier. Rather than talking about arbitrary interfaces, the simplest kind of interface

所以这就是 Langlands 函子性在这里可能被描述的位置。我一点也没有给出关于 Langlands 函子性的洞见。我只是说我会把它放在这里的什么地方。但我想讲的是稍微简单一点、或者稍微不同一点的东西，那就是，让我把日子过得轻松一点。与其谈论任意的界面，最简单的一种界面

**[00:09:48–00:10:46]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

> So this is what a boundary condition is. So I think of a boundary condition. What is a boundary condition? It means that I can take my green theory and I evaluate it now. I extend it to evaluating with manifolds with marked boundary. I have a specific boundary, and I have cool stuff that can happen on the boundary, and I can think of that as a special case that maybe there's secretly something trivial going on here. So what does that mean in terms of morphism? What do I mean by the trivial theory? So this trivial theory is the thing that, for example, to any form, let's say to any

所以这就是边界条件。所以我考虑一个边界条件。什么是边界条件？它意味着我可以取我的绿色理论，现在来计算它。我把它延拓到带标记边界的流形上。我有一个特定的边界，边界上可以发生一些很酷的事情，并且我可以把它看作一种特例，也许这里暗地里有什么平凡的东西。那么这在态射的语言中是什么意思？我所说的平凡理论是什么意思？这个平凡理论就是这样的东西：例如，对任何——比方说任何

**[00:10:46–00:11:16]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

> Three-manifold, it's supposed to attach a vector space. That vector space will just be the vector space C. It's the unit. The trivial theory on a four-manifold, if this made sense, would be one. The trivial theory on a two-manifold would be just the collection of all complex vector spaces. So what does it mean to have a morphism from the trivial theory? So a morphism, and again, I'm not going to be careful about directions. Morphism is to versus from.

三维流形，它应该附带一个向量空间。那个向量空间就只是向量空间 C。它是单位。四维流形上的平凡理论，如果这有意义的话，会是 1。二维流形上的平凡理论将只是所有复向量空间的集合。那么从平凡理论出发有一个态射意味着什么？一个态射——再说一次，我不会仔细区分方向。态射是到还是从。

**[00:11:16–00:11:45]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

> And this will have to do, well, okay. So a morphism to, say, or from, let's say, from a trivial theory, well, what does that mean? That means that I take my field theory, and on every M, I'm supposed to get a map, say, from the trivial theory of M, which on a three-manifold is just the complex numbers. So a C-linear map like this is just an element of this vector space.

这将与——好吧。所以一个到、或者说从平凡理论出发的态射，那是什么意思？这意味着我取我的场论，并且在每个 M 上，我应该得到一个映射，比方说，从 M 上的平凡理论出发的映射，而在三维流形上那只是复数。所以这样一个 C-线性映射就只是这个向量空间中的一个元素。

**[00:11:47–00:12:15]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

> A map from C to a vector space is the same as just giving a vector. I just look at the image of one. Likewise, a map from vect to a category is just giving an object. So when I think of a boundary condition, I'm going to use this kind of, I've used the notation. If I have a field theory, let's say A is my field theory, say AG, I'm going to use notation. I'll call a boundary condition, I'll call an element of that. That's going to be my notation for a boundary condition.

从 C 到一个向量空间的映射，就等同于给出一个向量。我只看 1 的像。同样，从 vect 到一个范畴的映射，就等同于给出一个对象。所以当我考虑边界条件时，我将使用这种——我用过这个记号。如果我有一个场论，比方说 A 是我的场论，比如说 A_G，我将使用记号。我会把一个边界条件——我会把它记为其中的一个元素。这将是我对边界条件的记号。

**[00:12:16–00:12:41]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

> And the idea is, what a boundary condition does is, in particular, gives you an element of whatever this field theory attaches to any manifold. That's a special case of amorphism. So that's kind of the schematics of what a boundary condition is going to be. Let me point out that this is actually not, in a sense, this is actually not any more special.

想法是，边界条件所做的，特别是给出这个场论在任何流形上附带的那个东西的一个元素。那是态射的一个特例。所以这大概就是边界条件是什么的示意图。让我指出，这实际上并不——在某种意义上，这实际上并不更特殊。

**[00:12:42–00:13:12]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

> So you can think of the whole theory of interfaces in terms of boundary conditions. Because, I don't know, for example, here's an example in algebra. If I have two associative algebras, A and B, A and B are associative algebras, then you can think about a bimodule, something on which the two algebras act.

所以你可以用边界条件来思考整个界面理论。因为，我不知道，例如这里有一个代数中的例子。如果我有两个结合代数 A 和 B，A 和 B 是结合代数，那么你可以考虑一个双模，即两个代数同时作用其上的东西。

**[00:13:12–00:13:42]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

> So the bimodule for these algebras, you could think about, okay, this maybe sounds a little silly, but I can look at module for A tensor B up, or I could think about a functor from A modules to B modules with suitable adjectives put in there. Why am I saying this? This is a natural TQFT picture.

所以这些代数的双模，你可以考虑——好吧，这也许听起来有点傻，但我可以看 A⊗B^{op} 模，或者我可以考虑从 A 模范畴到 B 模范畴的一个函子，加上适当的形容词。我为什么说这个？这是一幅自然的 TQFT 图景。

**[00:13:42–00:14:14]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

> So the TQF2 analog of this is for if I have, you know, Z and W TQFTs, I can think about, you know, so an interface, an interface for Z and W or a boundary condition, boundary conditions for a theory, which I'll call Z if you like tensor, W maybe with an opposite.

所以这件事的 TQFT 类比是这样的：如果我有 Z 和 W 两个 TQFT，我可以考虑，你知道，一个界面，Z 和 W 的界面，或者一个边界条件，某个理论的边界条件，这个理论如果你愿意可以叫做 Z⊗W，也许带一个对偶。

**[00:14:14–00:15:12]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

> Or amorphisms between Z of anything and W of anything. Maybe I'm saying this in a very complicated way. All I'm trying to do is the following picture. I'm just saying that if you're interested in an interface between green and red, you could just fold that over and think about that as a boundary condition for a kind of a theory, which is Green tensor red. Does the picture make sense? I'm saying I have a plane with something in the middle, just fold it around, and now you have something which has green, a disjoint union red in the interior, and you have a boundary for it. Which is just, again, I'm trying to say in an elaborate way, the theory of Langlands functoriality can be thought of in the language of a special case of a theory of periods, maybe with some extra structure.

或者 Z(任何东西) 与 W(任何东西) 之间的态射。也许我这样讲非常复杂。我想做的只是下面这幅图景。我只是说，如果你对绿色和红色之间的界面感兴趣，你可以把它折起来，把它看作某种理论的边界条件，这个理论就是绿色⊗红色。这幅图景讲得通吗？我是说，我有一个平面，中间有东西，把它折起来，现在你有某种东西，内部是绿色与红色的不交并，并且你为它有一个边界。这又只是——我试图用复杂的方式说——Langlands 函子性的理论可以用周期理论的一个特例的语言来思考，也许还带有某些额外的结构。

**[00:15:12–00:15:45]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

> Okay, so that was a long-winded way to kind of say, I'm not going to talk about the general case of neutrality, but in some sense it's sort of encoded in the theory of periods and boundary conditions, which is what I want to explain. Okay, so now, all right, so an example of this, I guess, already appeared in Steve Kudla's talks, where you can think about the theta correspondence.

好，所以那是用一种冗长的方式说，我不会讲一般的〔?〕情形，但在某种意义上它编码在周期和边界条件的理论中，这正是我想解释的。好，那么现在，好，这样的一个例子，我想已经出现在 Steve Kudla 的演讲中了，在那里你可以考虑 theta 对应。

**[00:15:45–00:16:13]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

> You can think about the theta correspondence in a couple of different ways. You can think about it as an operation going between automorphic forms from one group to another in either direction. Or you can think about it given by a single automorphic distribution for the product. You get to choose which way to parse it. And that's the kind of dictionary I'm doing here.

你可以用几种不同方式思考 theta 对应。你可以把它看作从一个群的自守形式到另一个群的自守形式的操作，两个方向都可以。或者你可以把它看作由乘积上的单个自守分布给出。你可以选择用哪种方式解析它。这就是我在这里做的那种字典。


## §3 边界条件的结构；BZSV 纲领与自动量子化

**[00:16:13–00:16:39]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

> Let's talk about boundary conditions. So the rest of the talk is going to be about these boundary conditions and what to interpret them in number theory. So again, let me, before I get to the number theory, let's just draw a couple more pictures. So suppose Z is a topological field theory, and let me call it, say, P is a boundary condition.

我们来谈边界条件。所以演讲的其余部分将是关于这些边界条件，以及如何在数论中解释它们。所以再次，在我进入数论之前，让我们再画几幅图。假设 Z 是一个拓扑场论，并让我——比方说 P 是一个边界条件。

**[00:16:40–00:17:07]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

> What kind of structures does this give you? What does this mean, if you like, structurally? It has, there's kind of, the first thing, I guess I'm kind of repeating myself, the main thing I could do is think about cylinders, evaluate this theory on a cylinder with a boundary, and so this really means that I get an element P of M in Z of M for every manifold M. So for every three-manifold,

这给你什么样的结构？如果你愿意，从结构上说这意味着什么？它有，某种程度上，第一件事——我想我有点在重复自己——我能做的主要事情是考虑柱面，在这个理论中计算一个带边界的柱面，所以这真正意味着，对每个流形 M，我得到 Z(M) 中的一个元素 P(M)。所以对每个三维流形，

**[00:17:07–00:17:40]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

> For every three-manifold, if you'd like, I'll get an element in this vector space or a functional on this vector space. I'm not going to be very careful about duality. You get an element in the vector space for any three-manifold. For every two-manifold, I'll get an object P of this two-manifold in some category attached to this two-manifold. But there's a couple more cool pictures you could draw.

对每个三维流形，如果你愿意，我会得到这个向量空间中的一个元素，或者这个向量空间上的一个线性泛函。我不会太仔细地区分对偶。对任何三维流形，你得到向量空间中的一个元素。对每个二维流形，我会得到这个二维流形的一个对象 P，位于附加到这个二维流形的某个范畴中。但还有几幅更酷的图你可以画。

**[00:17:41–00:18:13]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

> Let me maybe try to spell this out. In the case where Z is my automorphic theory, where do these things, what do these things mean? This means, so here, if I take, so if I take M to correspond to a number field F, that means a boundary condition evaluated in a number field should give a particular element of the space of automorphic forms. Automorphic forms, so there's a particular state in this Hilbert space. I'm getting a particular state in this Hilbert space.

让我试着把这个讲清楚。在 Z 是我的自守理论的情形下，这些东西意味着什么？这意味着，所以这里，如果我取——所以如果我取 M 对应于一个数域 F，那意味着在数域上计算边界条件应该给出自守形式空间中的一个特定元素。自守形式，所以这个 Hilbert 空间中的一个特定状态。我得到这个 Hilbert 空间中的一个特定状态。

**[00:18:13–00:18:39]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

> Or if you'd like to take an inner product with it, it's a functional on-automorphic forms. So a boundary condition is going to be something that gives me a state, a functional on-automorphic forms. It also is going to give me something local. So if I have, again, now I have a local field, let's say like, for example, a finite extension of Q_p, what I'm going to get is

或者如果你愿意取与它的内积，它是自守形式上的一个线性泛函。所以边界条件将会是给出一个状态、一个自守形式上的线性泛函的东西。它也会给我局部的东西。所以如果我有——再次，现在我有一个局部域，比方说 Q_p 的有限扩张，我将得到

**[00:18:39–00:19:08]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

> An object of this category, so in other words that means a representation of the group over this local field. That was in my dictionary, this category is a little bigger than that, but in particular I get a representation this way. So a boundary condition will be a machine, it produces a huge amount of structure, but in particular it will give you a functional on automorphic forms, and it will give you a representation of all these local groups, but there's also a huge amount of compatibilities and structures between them.

这个范畴的一个对象，换句话说，那意味着这个局部域上的群的一个表示。那在我的字典里，这个范畴比那个稍大一点，但特别是，我以这种方式得到一个表示。所以边界条件将是一台机器，它产生大量结构，但特别是它会给你自守形式上的一个线性泛函，并且它会给你所有这些局部群的表示，但它们之间也有大量的相容性和结构。

**[00:19:09–00:19:38]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

> There's a full structure of the field theory relating them. So here's an example of the kind of picture you can draw. If I take a manifold and I excise a bunch of, so here I guess I'm drawing a two-manifold, but maybe you want to think of a three-manifold where I've removed a bunch of knots. So I'm not drawing one direction. So here's my picture like this. So for each, so I think of this as a collection of primes. So I have S is some collection of places.

有整个场论的结构把它们联系起来。所以这里是一幅你可以画的图景的例子。如果我取一个流形，然后我挖掉一堆——所以这里我大概画的是一个二维流形，但也许你想的是一个三维流形，其中我去掉了一堆纽结。所以我没有画一个方向。所以这里是我的图，像这样。所以对每一个——所以我把这个看作素数的集合。所以我有 S，它是某些位的集合。

**[00:19:39–00:20:07]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

> Collection of primes, which again is my collection of knots. So this is my S. It's this collection. Finally, my five dots here is S. So what is the operation you'll get from the field theory? I'll get an operation from the tensor product of these local objects, this P of FVs over V and S. Just so you just have to think about what this bordism picture means in the field theory, you'll get a map from this.

素数的集合，这又是我的纽结集合。所以这是我的 S。就是这个集合。最后，我这里这五个点就是 S。那么你从场论得到的操作是什么？我会得到一个操作，从这些局部对象的张量积出发，也就是这个 ⊗_{v∈S}P(F_v)。你只需要想一想这个配边图景在场论中意味着什么，你就会得到一个从这个东西出发的映射。

**[00:20:07–00:21:04]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

> To what my automorphic theory attaches on this, if you like, the field ramified at S. So this is a kind of a bordism picture. It really comes from taking this picture, crossing it with an interval, and coloring the other side. If my boundary condition is red, I just color this picture red. So it's this, anyway. All right, so this is, There's a particular border that you get. It gives you an operator like this. And I'm putting this on the board here. The reason I'm putting this on the board is this should remind you of the theta series. This is exactly what appeared in Steve Kudla's talk. Maybe he didn't fix a finite set of primes. He did them all at once. You get an adelic version. You can imagine doing this for any finite set of points. But this is going to be a version of a theta series operator. So this is just to say that there's

到我自守理论在这个——如果你愿意——在 S 处分歧的域上所附带的东西。所以这是一种配边图景。它真正来自把这幅图乘以一个区间，然后给另一侧着色。如果我的边界条件是红色，我就把这幅图涂成红色。所以就是这样，不管怎样。好，所以这是——你得到一个特定的配边。它给你一个这样的算子。我把它写在黑板上。我把它写在这里的原因是，这应该让你想起 theta 级数。这正是 Steve Kudla 的演讲中出现的东西。也许他没有固定有限个素数。他一口气做完了所有素数。你得到一个阿代尔版本。你可以想象对任何有限点集做这件事。但这将是 theta 级数算子的一个版本。所以这只是说

**[00:21:04–00:21:31]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

> Giving a boundary condition gives a whole lot of different structures, and they're related in ways, and these ways resonate with things that you already see in the theory of automorphic forms. All right, so, okay, so the idea is that if I could find boundary conditions in theory, I get a whole lot of global and local objects. I also get things in the geometric setting and all these different tiers, if you like, of the Langlands Program, and a whole lot of relations between them.

给出一个边界条件会给出许多不同的结构，它们以各种方式相互关联，而这些方式与你已经在自守形式理论中看到的东西相呼应。好，所以，好，想法是，如果我能在理论中找到边界条件，我就得到一大堆整体和局部对象。我还得到几何背景中的东西，以及 Langlands 纲领所有这些不同层级（如果你愿意）的东西，以及它们之间的大量关系。

**[00:21:32–00:22:04]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

> And moreover, I should be able to find an electric-magnetic duality. I should be able to find a version of this on the spectral side, on the Galois side, that should match up. So this is the picture. So maybe let me give an executive summary for the rest of the talk. And this is the content of our joint work with Sakellaridis and Venkatesh. So here's an executive summary.

而且，我还应该能找到一种电磁对偶。我应该能在谱侧、在 Galois 侧找到它的一个版本，与之相匹配。所以这就是图景。那么也许让我为演讲的其余部分给一个执行摘要。这是我们与 Sakellaridis 和 Venkatesh 合作工作的内容。所以这里是一个执行摘要。

**[00:22:04–00:22:36]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

> The work with, this is, I should write their names, and Venkatesh, I'll just call it BZSV for, so that's the executive summary. What I want to propose, what we propose in our paper is that to interpret the relative Langlands Program, as was beautifully introduced in Sol's talk, I want to think of the relative Langlands Program as equal to, or maybe it's contained in,

与——这是，我应该写下他们的名字——以及 Venkatesh 的工作，我就把它叫 BZSV 吧，所以这就是执行摘要。我想提议的，我们在论文中提议的是，为了解释相对 Langlands 纲领——正如 Sol 的演讲中漂亮地介绍的那样——我想把相对 Langlands 纲领看作等于、或者也许包含于

**[00:22:37–00:23:07]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

> The study of this Langlands program in the picture I've described in the presence of boundary conditions. So thinking about the Langlands program in the presence of a boundary condition is a good way of thinking of what the relative Langlands program is doing. And more specifically, I have this automorphic theory, A_G, this spectral Galois theory, B_{G^∨}. I'm going to study boundary conditions, or let me call P_M.

在我所描述的这幅图景中、在存在边界条件的情况下对这个 Langlands 纲领的研究。所以，在存在边界条件的情况下思考 Langlands 纲领，是思考相对 Langlands 纲领在做什么的一个好办法。更具体地，我有这个自守理论 A_G，这个谱的 Galois 理论 B_{G^∨}。我要研究边界条件，或者让我把它叫做 P_M。

**[00:23:08–00:23:39]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

> Here M is nothing to do with my, it's unfortunate I've been using M for three-manifolds. M is going to be something else that I'll talk about. There's something that M is going to label. And boundary conditions for the automorphic theory are going to correspond to boundary conditions for the spectral theory, where these P's is somehow going to encode the theory of periods of automorphic forms. So P is for periods, and this is going to encode the theory of L-functions, by which I really mean special values.

这里 M 与我的——很不幸我一直用 M 表示三维流形——没有关系。M 将是我要谈的别的东西。有某个东西 M 将要标记。自守理论的边界条件将对应于谱理论的边界条件，其中这些 P 将以某种方式编码自守形式的周期理论。所以 P 代表周期，而这将编码 L 函数的理论，我真正指的是 L 函数的特殊值。

**[00:23:39–00:24:04]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

> of L-functions for Galois representations. So what we are proposing is that the way to organize the theory of periods is as the structure, this kind of schematic structure of a boundary condition. The theory of L-functions for Galois representations is secretly also could be encoded in the same way as a boundary condition for the spectral side and the relation between

Galois 表示的 L 函数的。所以我们提议的是，组织周期理论的方式是把其组织成边界条件的结构，这种示意性的结构。Galois 表示的 L 函数理论暗地里也可以以同样的方式编码为谱侧的边界条件，以及二者之间的关系

**[00:24:04–00:24:33]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

> When periods are given by equal special values of L-functions, they are organized by electromagnetic duality. So electromagnetic duality will tell you which period should correspond to which L-function. So that's kind of the idea. And the idea is a little more specific. I should tell you what these M and M checks are going to be. I'll spell out. That'll be the rest of the talk.

当周期由 L 函数的特殊值相等给出时，它们由电磁对偶来组织。所以电磁对偶会告诉你哪个周期应该对应于哪个 L 函数。这大概就是想法。而这个想法稍微更具体一些。我应该告诉你们这些 M 和 M^∨ 将会是什么。我会详细说明。这将是演讲的其余部分。

**[00:24:33–00:25:02]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

> Now, this idea comes from thinking about electric-magnetic duality for boundary conditions in the physics. So in the physics, this was studied about a decade ago in a very important paper of Gaiotto and Witten. And Gaiotto and Witten studied electric-magnetic duality for boundary conditions in N=4 supersymmetric Yang-Mills. And they said, well, they studied all kinds of exotic boundary conditions, but in particular, there's a class of boundary conditions that came

现在，这个想法来自思考物理中边界条件的电磁对偶。所以在物理中，大约十年前，Gaiotto 和 Witten 的一篇非常重要的论文研究了这个问题。Gaiotto 和 Witten 研究了 N=4 超对称 Yang–Mills 中边界条件的电磁对偶。他们说，好吧，他们研究了各种奇特的边界条件，但特别是，有一类边界条件来自

**[00:25:02–00:25:32]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

> From, in their story, in their story they had a hyperkähler manifold with an action of G. But they were doing physical supersymmetric field theory. I'm only going to do topological field theory. This is going to be a holomorphic symplectic variety. M is not going to be hyperkähler. I'm just going to use holomorphic symplectic space. You have a holomorphic symplectic space with an action of G.

来自——在他们的故事中，他们有一个带 G 作用的超凯勒流形。但他们做的是物理的超对称场论。我只做拓扑场论。这将是一个全纯辛簇。M 不会是超凯勒。我只用全纯辛空间。你有一个带 G 作用的全纯辛空间。

**[00:25:32–00:26:05]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

> And that this gives a class of boundary conditions. And this process is some fancy, higher version of geometric quantization. So I could call this, let me call this, automorphic quantization. This automorphic quantization, which in a special case will be the theory of the Weil representation, this is a way of attaching a boundary condition to this kind of classical data. And it's very analogous to classical geometric quantization, where I study a symplectic manifold, I'm supposed to attach a vector space,

而这给出一类边界条件。这个过程是某种花哨的、更高版本的几何量子化。所以我可以把它叫做——让我把它叫做自守量子化。这种自守量子化，在特殊情形下将是 Weil 表示的理论，是一种把边界条件附加到这类经典数据上的方式。它非常类似于经典几何量子化：我研究一个辛流形，我应该附带一个向量空间，

**[00:26:05–00:26:30]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

> If that symplectic manifold has an action of a group, I'm supposed to attach a representation. So as we heard about, for example, in the orbit method. The orbit method is something of this flavor. You have a symplectic manifold, which is maybe a coadjoint orbit you attach to a representation. This is kind of a higher version, which will relate to that, where I'm attaching this special kind of symplectic manifold with a G-action, and I'll attach to it this much richer beast, which is this boundary condition.

如果那个辛流形有一个群的作用，我应该附带一个表示。所以正如我们听到的，例如在轨道方法中。轨道方法是这种风味的东西。你有一个辛流形，也许是一个余伴随轨道，你把它附到一个表示上。这是某种更高版本，会与那个相关，其中我附加这种带 G 作用的特殊辛流形，并且我会给它附加一个丰富得多的东西，即这个边界条件。

**[00:26:31–00:27:00]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

> But in Gaiotto–Witten's story, in the physics, as I keep saying, the physics is completely symmetric on the two sides. The two sides in this electromagnetic duality look completely symmetric before you start breaking, doing this topological twist. So for them, it's completely natural. Well, you can do the same thing for the dual group. You can talk about a holomorphic symplectic manifold with a G^∨ action, and that will also give a boundary condition for the physical theory.

但在 Gaiotto–Witten 的故事中，在物理中，正如我一直说的，物理在两侧是完全对称的。这个电磁对偶的两侧，在你开始破缺、做这个拓扑扭化之前，看起来完全对称。所以对他们来说，这完全自然。好吧，你可以对偶群做同样的事情。你可以谈论一个带 G^∨ 作用的全纯辛流形，而这也会给出物理理论的一个边界条件。

**[00:27:00–00:27:29]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

> Let me call this spectral quantization just because I'm working on this side. But from the physics, it's the same process. And these don't give all boundary conditions. But in our paper, we propose a particular class which really should correspond. So the expectation is the duality. Certain class of, which I'll hopefully say exactly which class, of G varieties should be dual to a certain class of G^∨ varieties.

让我把这个叫做谱量子化，只是因为我在这一侧工作。但从物理的角度，这是同一个过程。而这些并不给出所有边界条件。但在我们的论文中，我们提出一个特定类，它真的应该对应。所以预期就是对偶。某一类——我希望我能准确说出是哪一类——G-簇应该对偶于某一类 G^∨-簇。

**[00:27:29–00:28:02]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

> And that duality, this geometric duality, will encode the relation of periods and L-functions. And in particular, one thing that's cool about this physics symmetry is that this really is a duality. Into this condition, the dual, I haven't told you exactly what these guys are, but there's a symmetry between the two sides. The double dual should be there. And so that will reflect various phenomena in the number theory.

而这个对偶，这个几何对偶，将编码周期与 L 函数的关系。特别是，这个物理对称性有一点很酷：这真的是一个对偶。在这个条件中，对偶的——我还没有确切告诉你们这些东西是什么——但两侧之间有对称性。双重对偶应该存在。所以这将反映数论中的各种现象。

**[00:28:02–00:28:41]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

> So that's the kind of crash, that's what I'd like to spend the rest of the talk describing. Okay, any questions before I dive into it? So I wrote down this abstract field theory structure to hopefully it resonated with things we've heard this week. Some of the structures appear, for example, in the theory of the theta correspondence, but let me just start from

所以这就是那种——这就是我想在演讲其余部分描述的东西。好，在深入之前有任何问题吗？所以我写下了这个抽象的场论结构，希望它与我们这周听到的东西产生共鸣。其中一些结构出现在，例如，theta 对应的理论中，但让我就从


## §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群

**[00:28:41–00:29:05]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

> The other thing, so what index is a period? Let me repeat some things that were beautifully laid out in Sol's talk. So what are periods of automorphic forms? And this has come up a couple of times that, you know, the use of the word period here is really very different from its use in, I don't know, algebraic geometry, periods associated to cohomology.

另一件事，那么是什么标记一个周期？让我重复一些 Sol 的演讲中漂亮地铺陈的东西。那么自守形式的周期是什么？这个已经出现过几次，也就是，你知道，这里的“周期”一词的用法与它在——我不知道——代数几何中的用法，与上同调相关的周期，非常不同。

**[00:29:05–00:29:36]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

> They agree in various cases, but that's kind of for magic reasons. A priori, this is about a very different notion of period. It really has to do with, there's no algebraic geometry around. It's about taking some automorphic form and integrating it on some special space, which might not have any algebraic structure around. So, okay, so we saw, we saw in Sol's talk several examples of periods. And so let's see, what are the data that you need to label a period? And once one,

它们在各种情形下一致，但那有点是出于神奇的原因。先验地，这是关于一个非常不同的周期概念。它真正与——附近没有代数几何——有关。它是关于取某个自守形式，并在某个特殊空间上积分它，而这个空间可能没有任何代数结构。所以，好，我们看到了，我们在 Sol 的演讲中看到了几个周期的例子。让我们看看，标记一个周期需要什么数据？而一旦

**[00:29:36–00:30:00]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

> The place where these originally came up was I start with a reductive subgroup. I start with, initially I start with a subgroup H of G. So, and I'm going to take an automorphic form and I can integrate automorphic forms on these kind of locally symmetric space for H sitting inside of a locally symmetric space for G. That's the basic example.

这些东西最初出现的地方是，我从一个约化子群开始。我从——最初我从 G 的一个子群 H 开始。所以我将取一个自守形式，我可以在 H 的这些局部对称空间上积分自守形式，而 H 位于 G 的局部对称空间之中。这是基本的例子。

**[00:30:00–00:30:31]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

> So just to draw the picture for modular forms, there's a couple of natural periods. One period is I can integrate along this horizontal line, and this is the constant term in the Fourier expansion. This is the constant term of a modular form, comes as this integral. So that's an example of a period, and that corresponds to the case where H is upper triangular matrices.

所以为了画出模形式的图景，有几个自然的周期。一个周期是，我可以沿着这条水平线积分，这是 Fourier 展开中的常数项。这是模形式的常数项，来自这个积分。所以那是一个周期的例子，它对应于 H 是上三角矩阵的情形。

**[00:30:31–00:31:00]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

> Okay, so that's the local, if you'd like, the space for N. N is not a reductive group, but I can think about this horse cycle as an N orbit, and that's the inclusion of this N space into the G space. So the constant term of a modular form comes this way, but another very different kind of period is I can integrate around a vertical axis. So the vertical one, so this is

好，所以那是局部的，如果你愿意，是 N 的空间。N 不是约化群，但我可以把这条〔?〕看作一个 N-轨道，那是把这个 N 空间包含到 G 空间中。所以模形式的常数项来自这种方式，但另一种非常不同的周期是，我可以沿着一条竖直轴积分。所以竖直的那个，所以这是

**[00:31:00–00:31:30]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

> This is maybe let's call it the T period, where T is diagonal matrices. Diagonal matrices sitting inside of my SL(2). That's an orbit of diagonal matrices. And this T period, maybe a better name for it is the Hecke period. And the Hecke period, Hecke says that if you do this Hecke period, so really this is a version of the Mellin transform. I can integrate against the character of R plus.

我们也许把它叫做 T-周期，其中 T 是对角矩阵。对角矩阵位于我的 SL(2) 中。那是一个对角矩阵的轨道。这个 T-周期，也许更好的名字是 Hecke 周期。而 Hecke 周期——Hecke 说，如果你做这个 Hecke 周期，那么这实际上是 Mellin 变换的一个版本。我可以对 R_+ 的特征积分。

**[00:31:30–00:32:05]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

> Hecke says that this gives the Dirichlet series up to some gamma factor. This gives the Dirichlet series, the L-function, associated to a cusp form. So phi better be a cusp form. So in other words, this vanishes. And then I get the sum of a_n over n^{-s}, where An are my Fourier coefficients. Am I off? No? N to the S.

Hecke 说，这给出 Dirichlet 级数，差一些 gamma 因子。这给出与尖点形式相关联的 Dirichlet 级数，即 L 函数。所以 φ 最好是尖点形式。换句话说，这个为零。然后我得到 a_n 对 n^{-s} 的求和，其中 a_n 是我的 Fourier 系数。我搞错了吗？没有？n 的 s 次方。

**[00:32:05–00:32:32]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

> Right, so I can put the whole, get the whole L-series as a function of s, then I'm going to be interested in the special value. But yeah, but I think this is more, yeah, so then I'm eventually going to want to get the special value, but this description is how Hecke gets the analytic continuation functional equation for the L-series. So that's an important example of a period. Now we saw also in Sol's talk a bunch of other

对，所以我可以把整个——得到整个 L 级数作为 s 的函数，然后我会对特殊值感兴趣。但是，嗯，我觉得这更多是，对，所以我最终会想要得到特殊值，但这个描述是 Hecke 如何得到 L 级数的解析延拓函数方程的方式。所以那是一个重要的周期例子。现在我们在 Sol 的演讲中还看到了一堆其他

**[00:32:32–00:33:11]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

> Really interesting periods. For example, maybe the most interesting ones were like this Gan–Gross–Prasad period. Yeah. No, I'm going to be, no, I'm just going to be taking this period for this subgroup. No, I mean, yeah, it's a particular class. So yeah, so that's maybe I think what's, I think maybe the magic of the subject from what I understand it is.

非常有趣的周期。例如，也许最有趣的是像这个 Gan–Gross–Prasad 周期。对。不，我将会，不，我只是取这个子群的这个周期。不，我是说，对，它是一个特定的类。所以对，所以这也许是我认为的，我想也许从我的理解来看，这门学科的神奇之处。

**[00:33:11–00:33:40]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

> You know, in the case of SL(2), maybe there's not so many things I could do, but in higher rank, the things that really will come from the theory of periods is a very, very small special class of measurements. So there are many measurements you could do. The measurements that are going to come from these subgroups is a very specific class of measurements of forms. And those are the ones that tend to correspond to special values of L-functions. So there's a great literature of

你知道，在 SL(2) 的情形下，也许我能做的事情不多，但在更高秩时，真正会来自周期理论的东西是一类非常、非常小的特殊测量。所以你可以做很多测量。将要来自这些子群的测量，是一类非常特定的形式的测量。而那些往往对应于 L 函数的特殊值。所以有大量的文献关于

**[00:33:40–00:34:06]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

> Many constructions where we can realize L-functions of an L-function of an automorphic form being realized by an integral representation. And that integral tends to be around in many of the examples given in this form. So that's a special, so I'm not doing anything more general than that. So the Gan–Gross–Prasad, and this has to do with kind of restriction problems.

许多构造，其中我们可以实现 L 函数——一个自守形式的 L 函数由一个积分表示来实现。而在这种形式给出的许多例子中，那个积分往往就属于这种类型。所以那是一个特殊的，所以我不做任何比那更一般的事情。所以 Gan–Gross–Prasad，这与某种限制问题有关。

**[00:34:06–00:34:37]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

> Kind of branching problems. If you'd like to, you can think about branching from GL(N) to GL(N) plus 1. So how do representations of GL(N) plus 1 restrict under GL(N)? Or for the orthogonal groups, we can look at, say, SO(2N) sitting in SO(2N) cross SO(2N) plus 1. And this gives the interesting H's that I should, and that has to do with, as Sol explained, the Gan–Gross–Prasad theory, trying to describe these periods.

某种分支问题。如果你愿意，你可以考虑从 GL(N) 到 GL(N+1) 的分支。所以 GL(N+1) 的表示在 GL(N) 下如何限制？或者对于正交群，我们可以看，比如说，SO(2N) 位于 SO(2N) × SO(2N+1) 中。这给出我应该——有趣的 H，这与，正如 Sol 所解释的，Gan–Gross–Prasad 理论有关，试图描述这些周期。

**[00:34:38–00:35:08]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

> And the kind of corresponding local representation theoretic problem and describe when are things appearing? How do you solve this restriction problems? Which things in SO come from SO ? Okay, so, and there's many other cases. There's also, I could take K inside of G, any symmetric subgroup, fixed points of an involution. So this is the case where G mod K is a symmetric space.

以及相应的局部表示论问题，描述什么时候这些东西出现？你如何解决这些限制问题？SO 中的哪些东西来自 SO？好，所以，还有很多其他情形。还有，我可以取 G 内部的 K，任何对称子群，对合的不动点。所以这是 G mod K 是对称空间的情形。

**[00:35:09–00:36:10]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

> So there's this family of examples. Or I might do a theory of Eisenstein series. I might take something like a Borel or parabolic inside of G, or maybe it's unipotent radical. So these are all examples of this general notion of a spherical subgroup. So in these cases, this family of theories, and I think Yiannis Sakellaridis was one of the people who first started to really emphasize the importance of this condition, if I understand correctly. That really, in all these cases, H inside of G is not a random subgroup, but this is a spherical subgroup. Spherical subgroup, and that's a subgroup for which the, if you like, the algebraic functions on G are multiplicity one as representations of H. So H is pretty big. Okay. So,

所以有这样一族例子。或者我可以做 Eisenstein 级数的理论。我可以取 G 内部类似 Borel 或抛物子群的东西，或者也许是幺幂根。所以这些都是这个一般的球子群概念的例子。所以在这些情形下，这一族理论，而且我想 Yiannis Sakellaridis 是最早开始真正强调这个条件重要性的人之一，如果我理解正确的话。确实，在所有这些情形中，G 内部的 H 不是一个随机的子群，而是一个球子群。球子群，就是这样的子群：如果你愿意，G 上的代数函数作为 H 的表示具有重数一。所以 H 相当大。好。所以，

**[00:36:10–00:36:34]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

> Now, and in all of these examples, we have this kind of global problem, this problem of understanding periods of automorphic forms, and it's also the distinction problem. When is this non-zero? How do you tell if this period should be non-zero? And there's also a corresponding local problem. There's a kind of, for any of these cases, there's kind of a local problem you could do. And what is the local problem?

现在，在所有这些例子中，我们有这种整体问题，即理解自守形式周期的问题，它也是区分问题。它什么时候非零？你怎么判断这个周期是否应该非零？并且还有对应的局部问题。对于这些情形中的任何一个，都有一种你可以做的局部问题。那么局部问题是什么？

**[00:36:34–00:37:00]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

> Now I'm not thinking about automorphic forms, I'm thinking about representations of groups over local fields, and each of these spaces has an actual representation. Say, let's do the L2 functions on G mod H. That's an interesting representation of G, and you can ask the local problem is which representations of G appear here, or how do you decompose this big representation of G, which things appear with, you know...

现在我不是在考虑自守形式，我在考虑局部域上群的表示，而这些空间中的每一个都有一个实际的表示。比如说，让我们做 G mod H 上的 L^2 函数。那是 G 的一个有趣表示，你可以问，局部问题是 G 的哪些表示出现在这里，或者你如何分解 G 的这个大表示，哪些东西出现，你知道……

**[00:37:01–00:37:32]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

> If you like, you could describe the Plancherel theory for this, or there are many, many kinds of ways of putting that. But the local problem is, a subgroup H defines a representation, and you might try to describe that representation. Okay, so these are a lot of examples of period problems, and I guess, again, I want to think, I'm going to try to think about all of these as defining boundary conditions for this automorphic theory.

如果你愿意，你可以描述这个的 Plancherel 理论，或者有很多很多种表达方式。但局部问题是，一个子群 H 定义一个表示，你可能试着描述那个表示。好，所以这些是周期问题的大量例子，而且我想，再次，我想，我要试着把所有这些看作定义这个自守理论的边界条件。

**[00:37:32–00:38:03]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

> But these are not the full class that I want. And I think somehow expanding the class of periods, you start to see the kind of symmetry I want to propose. It's hard to see just thinking about these subgroups. You don't see where there should be a dual side. In particular, I had a space M, and M is not evident yet. To get to M, let's do one more step. So in fact, the first period, I don't know if this is the first period, but maybe one of the first.

但这些不是我想要的完整类。我想，不知怎么地，扩大周期的类，你就开始看到我想提议的那种对称性。只考虑这些子群的话很难看到。你看不到对偶侧应该在哪里。特别是，我有一个空间 M，而 M 还没有显现出来。为了得到 M，让我们再走一步。所以事实上，第一个周期——我不知道这是不是第一个周期，但也许是第一批之一。


## §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难

**[00:38:03–00:38:32]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

> The first example of a period is Riemann. One of the first examples. Riemann described the zeta function. He said that the zeta function up to some gamma factor and some power of pi, so this completed version of the zeta function, is given by some integral of some theta series. Riemann said that the Mellin transform of theta is the zeta function up to these factors.

周期的第一个例子是 Riemann。最早的例子之一。Riemann 描述了 ζ 函数。他说，ζ 函数差一些 gamma 因子和 π 的某个幂，也就是 ζ 函数的这个完备化版本，由某个 theta 级数的积分给出。Riemann 说，theta 的 Mellin 变换就是 ζ 函数差这些因子。

**[00:38:32–00:38:58]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

> This is, again, how you access analytic continuation functional equations for the Riemann zeta function. And so, and it's an example of the same flavor. We're getting an integral representation of the zeta function. It's given as some integral. But it doesn't come from a subgroup. So the group G here, this is the, you like classical electric-magnetic duality, G is the multiplicative group. And GL1 are the multiplicative group.

这又是你如何获得 Riemann ζ 函数的解析延拓函数方程。所以，这是同一种风味的例子。我们得到 ζ 函数的一个积分表示。它由某个积分给出。但它不是来自一个子群。所以这里的群 G——这是，你像经典电磁对偶那样——G 是乘法群。而 GL1 是乘法群。

**[00:38:59–00:39:29]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

> But Riemann's, the zeta function, as seen in the kind of Tate's thesis and work of Iwasawa, the interpretation we want to give of this is the zeta function comes from harmonic analysis of the multiplicative group acting on the affine line. So if you study functions on the affine line and do the kind of Fourier theory for them with respect to the multiplicative group, this is where the Riemann zeta function comes in. So this is going to be an example of a space that's not a homogeneous space.

但 Riemann 的，ζ 函数，正如在 Tate 论文和 Iwasawa 的工作中所看到的，我们想给出的解释是，ζ 函数来自乘法群作用在仿射直线上的调和分析。所以如果你研究仿射直线上的函数，并相对于乘法群对它们做那种 Fourier 理论，这就是 Riemann ζ 函数出现的地方。所以这将是一个不是齐性空间的空间的例子。

**[00:39:30–00:39:56]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

> So let me call this X. Before I had space X, like the same notation as in Sol's talk, we had the spherical variety. So before we had these spherical varieties, which was a homogeneous space, G mod H, and that spherical variety, if you like, was responsible for those periods, but it was easy to just write it down in terms of the subgroup. To get the Riemann or the Tate thesis,

所以让我把这个叫做 X。以前我有空间 X，就像 Sol 的演讲中一样的记号，我们有球簇。所以之前我们有这些球簇，它是一个齐性空间，G mod H，而那个球簇，如果你愿意，负责那些周期，但它很容易用子群写下来。为了得到 Riemann 或 Tate 论文，

**[00:39:56–00:40:20]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

> Tate's thesis gives us here any abelian L-functions like the Dedekind-Zeta functions or Dirichlet L-functions. They all have this kind of period description. To get them, you can't restrict to homogeneous spaces. You need A^1. A^1 is a very nice space with a G_m action. It's just not homogeneous. So if you like, it's an example of a toric variety. It has an open orbit of the multiplicative group.

Tate 论文在这里给我们任何阿贝尔的 L 函数，像 Dedekind ζ 函数或 Dirichlet L 函数。它们都有这种周期描述。为了得到它们，你不能限制在齐性空间。你需要 A^1。A^1 是一个非常好的带 G_m 作用的空间。它只是不是齐性的。所以如果你愿意，它是一个环面簇的例子。它有一个乘法群的开的轨道。

**[00:40:21–00:40:50]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

> And that's kind of an analog of the sphericity condition. The bigness of H is captured here in the fact that this has an open orbit. So toric varieties are a nice abelian setting, which you can imagine extending this to. So the point is, it's not important that X had a transitive action of G, but it had to be small in some sense with the G action. And you can write down the period.

而这某种程度上是球性条件的一个类比。H 的大在这里被这个事实捕获：它有一个开的轨道。所以环面簇是一个很好的阿贝尔背景，你可以想象把它延拓到这个。所以重点是，X 有 G 的传递作用并不重要，但在某种意义上它对于 G 作用必须小。而且你可以写下周期。

**[00:40:50–00:41:20]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

> You know, before I just integrated over H sitting inside of G, I can't write the same thing down, but if you, you can write down something. So let me just to write, have a formula, you know, you can take the, say for example, the adelic points of A, and again, you don't need the adelic points if you want, just take some finite collection of primes, and you can write down some integral, and now it's not integrating on a subset, it's an integral transform. You can take the rational points of G, you take G of A times rational points of X,

你知道，之前我只是在 G 内部的 H 上积分，我不能写下同样的东西，但如果你——你可以写下某种东西。所以让我写下一个公式，你知道，你可以取，比方说，A 的阿代尔点，而且如果你愿意，你不需要阿代尔点，只需取一些有限个素数的集合，然后你可以写下某个积分，现在它不是在一个子集上积分，而是一个积分变换。你可以取 G 的有理点，你取 G(A) 乘以 X 的有理点，

**[00:41:20–00:41:51]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

> And you can integrate to the automorphic space. The details here are maybe not crucial. What I'm trying to say is, given a G-space, you could still figure out a mechanism to relate harmonic analysis on the automorphic space. Or if you like, you could mod out by putting some congruence subgroup everywhere, put a level everywhere. But there's a natural integral transform that relates functions on your favorite space X with automorphic forms.

然后你可以积分到自守空间。这里的细节也许不重要。我想说的是，给定一个 G-空间，你仍然可以找出一个机制，把它与自守空间上的调和分析联系起来。或者如果你愿意，你可以通过在各处加入某个同余子群来取商，在各处放一个级。但有一个自然的积分变换，把你自己喜欢的空间 X 上的函数与自守形式联系起来。

**[00:41:52–00:42:18]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

> Okay, so that's what's appearing in this Riemann. This is the theta series that appears in the Riemann. And this again should remind you of what appeared in Steve Kudla's talk for the theta correspondence. Okay, so anyway, my point is you didn't need X to be, you didn't need a homogeneous space, you just needed a space with a G action, but it had to have some strong finiteness conditions.

好，所以这就是 Riemann 中出现的东西。这是 Riemann 中出现的 theta 级数。而这又应该让你想起 Steve Kudla 的演讲中为 theta 对应出现的东西。好，所以不管怎样，我的点是，你不需要 X 是——你不需要一个齐性空间，你只需要一个带 G 作用的空间，但它必须有一些强的有限性条件。

**[00:42:18–00:42:50]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

> Great. So we've expanded our range of periods. We shouldn't just take spherical subgroups, but we might take spherical varieties. X should be a spherical variety. And again, spherical variety, so I'll explain it. You can describe it geometrically in terms of having an open Borel orbit. You can describe it in terms of algebraic functions. But that's a natural condition rather than the subgroup. But that's not it. There are more examples.

太好了。所以我们已经扩大了周期的范围。我们不应该只取球子群，而可以取球簇。X 应该是一个球簇。而再次，球簇，所以我会解释它。你可以几何地描述它，说它有一个开的 Borel 轨道。你可以用代数函数来描述它。但那是一个自然条件，而不是子群的条件。但还不止这些。还有更多例子。

**[00:42:50–00:43:19]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

> And in fact, again, thankfully, more examples we've seen this week. There's more natural periods that you might want to allow that are still not captured by this. Maybe the first one, I think Akshay asked the question, I mean, a natural thing you could ask for a modular form, rather than taking a constant term, you could take its first, you know, first term. Take a Fourier coefficient, so you could take just the Q, the linear term in Q. So this is called the Whittaker period.

而事实上，再次，谢天谢地，我们这周看到了更多例子。有更多你可能想允许的自然周期，它们仍然没有被这个捕获。也许第一个，我想 Akshay 问过这个问题，我是说，对于模形式你可以问的一件自然的事是，与其取常数项，你可以取它的第一项，你知道，第一项。取一个 Fourier 系数，所以你可以只取 q 的线性项。所以这叫做 Whittaker 周期。

**[00:43:20–00:43:46]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

> So the Whittaker period for a modular form is, you know, just take the, this is kind of the first Fourier coefficient. Fourier coefficient, and this, from the point of view of the integral, we're still integrating around this N orbit, but now we're integrating against some character, some non-degenerate character of N. And that's not captured directly in the definition of period, as I said.

所以模形式的 Whittaker 周期就是，你知道，只是取，这大概是第一个 Fourier 系数。Fourier 系数，而且，从积分的观点看，我们仍然绕着这个 N-轨道积分，但现在我们对照某个特征，N 的某个非退化特征来积分。而正如我所说，这并没有直接被周期的定义捕获。

**[00:43:48–00:44:17]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

> Maybe, but it's close enough. You're just putting a character, so you can ignore it if you like. But a more interesting one is the theta correspondence. And in the case of the theta correspondence, we had this, you know, symplectic vector space W. We had the symplectic vector space that appeared in Steve Kudla's talk. Maybe later we decomposed it as a tensor product of some symplectic and orthogonal.

也许，但它足够接近。你只是加入一个特征，所以如果你愿意可以忽略它。但更有趣的是 theta 对应。在 theta 对应的情形下，我们有过这个，你知道，辛向量空间 W。我们有 Steve Kudla 的演讲中出现的辛向量空间。也许后来我们把它分解为某个辛的和正交的

**[00:44:17–00:44:46]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

> Vector space, but you can start just here before decomposing. And what you want to attach to this is the Weil representation. And the Weil representation is not something, what is the Weil representation? It looks like L2 on half the variables. I take a symplectic vector space, I'm supposed to take a polarization of it. I take half the variables and I take functions on half the variables. Now that is not a space with an action of a symplectic group.

向量空间的张量积，但你可以就在分解之前从这里开始。而你想附加到这个上的，是 Weil 表示。而 Weil 表示不是——什么是 Weil 表示？它看起来像一半变量上的 L^2。我取一个辛向量空间，我应该取它的一个极化。我取一半变量，并取一半变量上的函数。现在那不是一个有辛群作用的空间。

**[00:44:47–00:45:18]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

> If you wanted to fit the theta correspondence into this dictionary, the x you would want to choose would be half the variables. You take function and half the variables, and then you can get a theory of periods, and if you believed in that, you would get exactly, this diagram would exactly give you the theta operator as appeared in Steve Kudla's talk, some adelic version of the Weil representation mapping to a space of automorphic forms. Except that there's no x there, or more precisely, that x is not enacted by the symplectic group. The symplectic group doesn't preserve

如果你想把 theta 对应放进这个字典，你想选择的 x 将是一半变量。你取一半变量上的函数，然后你可以得到一个周期的理论，而如果你相信它，你会得到恰好——这个图会恰好给你 Steve Kudla 的演讲中出现的 theta 算子，一个 Weil 表示的阿代尔版本，映到自守形式空间。只不过那里没有 x，或者更确切地说，那个 x 不是由辛群作用得到的。辛群不保持

**[00:45:18–00:45:48]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

> This Lagrangian, that's why the whole issue of the metaplectic representation, it's not obvious that you have this symplectic action. So, we want an example that covers these two as well, a setting that covers these two as well, and it turns out there's a natural thing to do, and this is suggested, I think, for lots of different considerations in the theory of automorphic forms. So, you know, we started with an H, we replaced it with an X, which maybe started its life as G mod H,

这个 Lagrangian，这就是为什么整个 metaplectic 表示的问题——显然你并没有这个辛作用。所以，我们想要一个也覆盖这两个例子的例子，一个也覆盖这两个例子的背景，而结果表明有一件自然的事情可以做，我认为这在自守形式理论中的许多不同考虑中都暗示了这一点。所以，你知道，我们从一个 H 开始，我们把它换成一个 X，它也许最初是 G mod H，


## §6 从球簇到 Hamilton G-空间 M；超球簇猜想

**[00:45:48–00:46:20]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

> But then we said it didn't need to be homogeneous. Now I'm going to replace it with an M. Now what is M going to be? M, if I start with an X, I'm just going to take its cotangent bundle. That could be my process. M is going to be, so here H was a subgroup. X was a G space, not necessarily homogeneous. And this will be a Hamiltonian G space. Hamiltonian G space. So that's the setting I want to work in.

但然后我们说它不必是齐性的。现在我要把它换成一个 M。现在 M 会是什么？M，如果我从一个 X 开始，我就取它的余切丛。那可能是我的过程。M 将会是——所以这里 H 是一个子群。X 是一个 G-空间，不一定是齐性的。而这将是一个 Hamilton G-空间。Hamilton G-空间。所以这是我想工作的背景。

**[00:46:20–00:46:41]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

> I'm going to replace, if I have a G space, I could just take its cotangent bundle. That has a symplectic form. That symplectic form is invariant under the group. But moreover, I have a moment map. This has a map to the dual of the Lie algebra, which is encoding the infinitesimal action of the group via Poisson brackets.

我要替换——如果我有一个 G-空间，我可以只取它的余切丛。它有一个辛形式。那个辛形式在群下不变。但此外，我有一个矩映射。它有一个到 Lie 代数对偶的映射，通过 Poisson 括号编码群的无穷小作用。

**[00:46:42–00:47:11]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

> So, given a G-space, its cotangent has a natural moment map to the dual, which encodes the infinitesimal action, and you can just forget about the fact that it came as a cotangent bundle. A Hamiltonian G-space is a symplectic G-space, together with a map to the dual g^*, with some compatibility between the infinitesimal action and the symplectic form. Examples we've seen are, for example, coadjoint orbits.

所以，给定一个 G-空间，它的余切丛有一个到对偶的自然矩映射，它编码无穷小作用，而你可以忘掉它来自余切丛这个事实。一个 Hamilton G-空间是一个辛 G-空间，连同到一个对偶 g^* 的映射，以及无穷小作用与辛形式之间的某种相容性。我们见过的例子是，例如，余伴随轨道。

**[00:47:12–00:47:40]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

> Where the moment map is just inclusion. The role of coadjoint orbit now is being replaced. So you can think of M as playing the role of coadjoint orbit, except it's bigger in general. But it's a space with a Hamiltonian G-action. And these are going to be the data we want to label, period. So the claim is that all of these examples are naturally fitting. In the case of a theta correspondence, this is my M. I already have a symplectic vector space.

其中矩映射就是包含映射。余伴随轨道的角色现在被取代了。所以你可以把 M 看作扮演余伴随轨道的角色，只是它一般更大。但它是一个带 Hamilton G-作用的空间。这些将是我们想标记周期所需的数据。所以断言是，所有这些例子都自然地适合。在 theta 对应的情形下，这是我的 M。我已经有一个辛向量空间。

**[00:47:40–00:48:09]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

> With a G action, being a symplectic representation of a group means it's Hamiltonian. So in the case of the Theta Correspondence, I already gave you the M. It is this W. The Whittaker case is a little maybe weird when you first see it. There's a space where I take the cotangent bundle of G, but I do a Hamiltonian reduction under upper triangular matrices with a non-degenerate character. This is not supposed to make you happy if you're not seeing Whittaker things. It's just to say there's a natural M here for which the Whittaker one sits.

带一个 G 作用——群的辛表示意味着它是 Hamilton 的。所以在 theta 对应的情形下，我已经给了你 M。它就是 W。Whittaker 的情形第一次看到时也许有点奇怪。有一个空间，我取 G 的余切丛，但我对上三角矩阵用非退化特征做 Hamilton 约化。如果你看不到 Whittaker 的东西，这不该让你高兴。这只是说这里有一个自然的 M，Whittaker 的情形位于其中。

**[00:48:09–00:48:37]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

> So you get a bigger class of examples by thinking about M's. And so the first picture I want to propose is that given M a Hamiltonian G-space, so again here M is going to be an algebraic variety. G was an algebraic group. M is going to be an algebraic variety. All this is happening in the world of algebraic geometry. There's a process of automorphic quantization.

所以通过思考 M，你得到一个更大的例子类。所以我想提出的第一幅图是：给定一个 Hamilton G-空间 M，再次，这里 M 将是一个代数簇。G 是一个代数群。M 将是一个代数簇。这一切都在代数几何的世界中发生。有一个自守量子化的过程。

**[00:48:39–00:49:09]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

> And like with other quantization processes, it's very easy if you're already polarized, if you're a cotangent bundle. If you're not, you know, in the case, in this case, it's a theory of the Weil representation. So there's definitely something to do there. There's a process of automorphic quantization, and that defines a boundary condition, which I'm going to call P_M, for the automorphic theory. So in particular, such a space M will index a period. It will index local representations at every place.

而像其他量子化过程一样，如果你已经被极化，如果你是一个余切丛，那就非常容易。如果你不是，你知道，在这个情形下，它是 Weil 表示的理论。所以那里肯定有事情要做。有一个自守量子化的过程，它定义一个边界条件，我将把它叫做 P_M，是这个自守理论的边界条件。所以特别是，这样的空间 M 将标记一个周期。它将在每个位标记局部表示。

**[00:49:10–00:50:03]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

> And it'll index all kinds of relations between these. There's also a version in the geometrical angle setting. You can do this in the setting of Riemann surfaces. You can do this in all the settings. So a single space M gives you this whole web of structures that are all very tightly related. Okay, so that's one side. Any questions? Yeah. Yeah. Yeah. Right. I mean, I guess, you know, if I'm working kind of split cases, I'm going to be able to ignore the appearance.

它将标记这些之间各种类型的关系。在几何 Langlands 的背景下也有一个版本。你可以在 Riemann 曲面的背景下做这个。你可以在所有背景下做这个。所以单个空间 M 给你这整个结构之网，它们都紧密相关。好，所以那是一侧。有问题吗？对。对。对。对。我是说，我想，你知道，如果我在做某种分裂情形，我就能忽略外观。

**[00:50:03–00:50:32]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

> Yeah, so we haven't, to be honest, we haven't thought very deeply about, I mean, there's places where you can see where it should be, but, you know, so there's a very broad kind of proposal that we are making in the actual paper, the things that we try to make to focus on places where we can make sort of falsifiable assertions. So those assertions tend to be in a much simpler setting. They tend to be over function fields. So the actual things we work out in detail are over function fields. They're unramified at this point.

对，所以坦白说，我们还没有非常深入地思考过——我是说，有些地方你能看出它应该在哪里，但你知道，所以我们在实际论文中提出了一个非常宽泛的提议，我们试图聚焦于那些我们能做出某种可证伪断言的地方。所以那些断言往往是在一个简单得多的背景中。它们往往是在函数域上。所以我们详细做出来的实际东西是在函数域上。它们在这一点上是非分歧的。

**[00:50:33–00:51:03]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

> Everyone ramified. So a lot of assumptions that from the point of view of number theory are maybe not very satisfying, but the picture we believe should hold in kind of full generality. Yes? Yes and no. Morally, definitely yes. Technically, the class of M's we're going to look at, maybe I should put some adjectives, the class of M's we look at in detail is a very special class.

处处分歧。所以从数论的观点看，很多假设也许不太令人满意，但我们相信这幅图景应该在相当一般的情形下成立。是吗？是也不是。在道义上，肯定是。在技术上，我们将要看的 M 的类，也许我应该加一些形容词，我们详细看的 M 的类是一个非常特殊的类。

**[00:51:04–00:51:31]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

> I include some of them, but not all of them. So the class of M's that we, so we focus on, so in this work, we focus on a class, on a class with various adjectives which shouldn't be necessary. The physics will tell you you shouldn't have to have all these adjectives. We know spherical condition is important in number theory, so we want some version of the spherical condition, but we have to put even more.

我包括了其中一些，但不是全部。所以我们关注的 M 的类，所以在这项工作中，我们聚焦于一个类，一个带有各种形容词的类，这些形容词本来应该是不必要的。物理会告诉你，你不应该需要所有这些形容词。我们知道球性条件在数论中很重要，所以我们想要球性条件的某个版本，但我们甚至必须加上更多。

**[00:51:31–00:51:57]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

> So in order to make a precise prediction. So we make a precise prediction on a smaller class, which we call hyperspherical varieties. That's supposed to be kind of a nonabelian analog of hypertoric varieties, which are like roughly cotangents to toric varieties. But so this word we want to leave a little loose depending on, but in our paper, what we actually use is we need N to be affine and smooth. So that already,

所以为了做出精确的预测。所以我们在一类更小的类上做出精确预测，我们把它叫做超球簇。这应该是 hypertoric 簇的一种非阿贝尔类比，hypertoric 簇大致像是环面簇的余切丛。所以这个词我们想留得稍微宽松一些，但在我们的论文中，我们实际用的是我们需要 M 是仿射且光滑。所以那已经

**[00:51:58–00:52:25]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

> So that kills, for example, G mod U, even though that morally fits in perfectly well. It kills all kinds of examples, G mod U bar. But this is an important example. So it's an affine smooth variety. It has to have an action of the multiplicative group on M that's kind of rescaling the symplectic form. That's something that you have in all the examples. For example, just rescaling on the cotangent bundle.

所以这杀掉了，例如，G mod U，尽管它在道义上完全适合。它杀掉各种例子，G mod U bar。但这是一个重要的例子。所以它是一个仿射光滑簇。它必须在 M 上有一个乘法群的作用，以某种方式缩放辛形式。这是你在所有例子中都有的东西。例如，只需在余切丛上缩放。

**[00:52:25–00:53:04]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

> The most interesting condition, the spherical condition, is that if you look at algebraic functions on M, so M is symplectic. So functions on M have a non-degenerate Poisson bracket. They look symplectic. But if I look at invariant functions, this should be Poisson commutative. And this is an analog of the spherical condition. This kind of cuts out like cotangents of spherical varieties satisfy this. It can be, like for example, in the, you know, the Godement–Jacquet case, like, you know, n by n matrices. Yeah, right.

最有趣的条件，球性条件，是：如果你看 M 上的代数函数，M 是辛的。所以 M 上的函数有一个非退化的 Poisson 括号。它们看起来像辛的。但如果我看不变函数，这应该是 Poisson 交换的。而这是球性条件的一个类比。这筛选出的东西，像是球簇的余切丛满足这个。它可以，例如，在——你知道，Godement–Jacquet 的情形，像 n×n 矩阵。对，对。

**[00:53:04–00:53:34]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

> Right, yeah, so this is why I think it doesn't really have some small intersection, or A^1. Yeah, so eventually smooth should, the reason we propose this class, and there's two more technical, there's a connectivity on centralizers condition. But what we conjecture is that this class is self-dual. So I haven't told you what the dual side is, but our conjecture is that the dual of one of these is another one of these.

对，对，所以这就是为什么我认为它并没有真正有一些小的交，或者 A^1。对，所以最终光滑应该——我们提出这个类的原因，还有两个更技术性的条件，有一个中心化子的连通性条件。但我们猜想的是，这个类是自对偶的。所以我还没有告诉你们对偶侧是什么，但我们的猜想是，这类东西中一个的对偶是这类东西中的另一个。

**[00:53:35–00:54:01]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

> And that won't be true when you weaken these hypotheses. The dual will be something a little more interesting. So it's interesting to find what are the next big classes that are closed under duality, like what are the duals to these monoids in general. OK, so I'm kind of running out of time. Let me get to the Galois side. So maybe the more interesting part is the claim that

而当你弱化这些假设时，这就不成立了。对偶将是某种稍微更有趣的东西。所以找到下一批在对偶下封闭的大类是有趣的，比如这些 M 一般的对偶是什么。好，所以我有点没时间了。让我进入 Galois 侧。所以也许更有趣的部分是这样一个断言：


## §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换

**[00:54:01–00:54:33]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

> This theory of periods has a perfect shadow on the B side. And that the theory of L-functions is organized by the same kind of data, by the same kind of M's, which is not the way it's usually presented. So maybe just to connect with Sol's stuff, Sol explained that in this Sakellaridis and Venkatesh work on periods, they started with, maybe it wasn't an M, it was an X, spherical variety,

这个周期理论在 B 侧有一个完美的影子。而 L 函数理论由同一类数据、同样的 M 来组织，这不是通常呈现的方式。所以也许只是为了与 Sol 的东西联系起来，Sol 解释了在 Sakellaridis 和 Venkatesh 关于周期的工作中，他们从一个——也许不是 M，而是一个 X，球簇——开始，

**[00:54:33–00:54:59]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

> And you attach here a bunch of data like this Nadler–Gaitsgory subgroup of the dual group. Maybe there's also a commuting SL(2), an Arthur SL(2) appearing. And you also attach some data which is, you can expect there's some symplectic representation of this group around. So this is kind of defining a somewhat combinatorial way from the theory of local L-factors. But there's some

你在这里附加一堆数据，像这个对偶群的 Nadler–Gaitsgory 子群。也许还有一个交换的 SL(2)，一个 Arthur SL(2) 出现。你还附加一些数据，你可以预期有一个这个群的辛表示围着。所以这从局部 L 因子的理论定义了一种有点组合式的方式。但有一些

**[00:54:59–00:55:29]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

> Some kind of data like this. And, you know, so I'll explain how this data in Sakellaridis and Venkatesh is used to try to understand the relative Langlands program, try to understand these distinction problems. What we are proposing is to repackage this. Rather than thinking about a subgroup and a representation, really there's going to be a space M^∨ here, which is going to be a Hamiltonian G^∨ space that secretly in this picture is hiding a Hamiltonian action for the dual group.

像这样的某种数据。而且，你知道，所以我会解释 Sakellaridis 和 Venkatesh 中的这些数据如何被用来试图理解相对 Langlands 纲领，试图理解这些区分问题。我们提议的是重新打包这个。与其考虑一个子群和一个表示，实际上这里将有一个空间 M^∨，它将是一个 Hamilton G^∨ 空间，在这个图景中暗地里隐藏着对偶群的一个 Hamilton 作用。

**[00:55:29–00:55:58]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

> Which, if there's no SL(2), is going to be, well, let me just write it, it's some kind of Hamiltonian induction, let me not spell it out, it's an induction from this subgroup to the whole group of this symplectic representation. So you can write, you can assemble the data, and you can do a twisted, a Whittaker twisted version when there's an SL(2). But the claim is that you can repackage this data

如果没有 SL(2)，这将是——好吧，让我写下来，它是某种 Hamilton 诱导，我不详细说，它是从这个子群到整个群的这个辛表示的诱导。所以你可以写，你可以组装这些数据，而当有 SL(2) 时，你可以做一个扭化的、一个 Whittaker 扭化的版本。但断言是，你可以重新打包这些数据

**[00:55:58–00:56:26]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

> And I think this is something that is really suggested by the physics. The physics says that the dual side should have the same kind of structure. So you look for the same construction, and you look around and you realize that there is a Hamiltonian G^∨ space around. And that's another way of encoding the dual data. And now you can ask, what does this have anything to do with the theory of L-functions? So the proposal is, and we work this out in various settings,

而我认为这是物理真正暗示的东西。物理说，对偶侧应该具有同类的结构。所以你寻找同样的构造，你环顾四周，你意识到附近有一个 Hamilton G^∨ 空间。而那是编码对偶数据的另一种方式。现在你可以问，这与 L 函数理论有什么关系？所以提议是，而我们在各种背景中把它做出来，

**[00:56:26–00:56:59]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

> But again, given such an M^∨, you can define a version of an L-function, or really again, L-function, I only mean special value, for Galois representations. And that's going to be a special case of more generally a whole boundary condition. L-M-check is going to be a boundary condition for the spectral theory. The L-function will be its value on a number field.

但再次，给定这样的 M^∨，你可以定义一个 L 函数的版本，或者真的再次，L 函数，我只指特殊值，对 Galois 表示。而这将是一般的一整个边界条件的特例。L_{M^∨} 将是谱理论的一个边界条件。L 函数将是它在一个数域上的值。

**[00:57:00–00:57:23]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

> So let me just kind of schematically say what's going on. How do you classically think of L-functions? In the classical theory of L-functions, you're not thinking of any Hamiltonian space. What are you thinking about? You have a Galois group, and you have some Galois representation into some complex group.

所以让我只是示意性地说明发生了什么。你如何经典地思考 L 函数？在经典 L 函数理论中，你不在想任何 Hamilton 空间。你在想什么？你有一个 Galois 群，并且你有某个到某个复群的 Galois 表示。

**[00:57:23–00:57:50]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

> And then maybe this maps into GL of some vector space. You pick a representation of your group. And to this data, you attach an L-function. This appeared at something like 1 over the determinant of identity, minus p to the minus s, rho v of a Frobenius in the unramified. And you'd make a product of these.

然后也许这映射到某个向量空间的 GL。你选你的群的一个表示。而对这份数据，你附加一个 L 函数。这看起来像 $1/\det(1-p^{-s}\rho_v(\mathrm{Fr}))$，其中 $\mathrm{Fr}$ 是未分歧处的 Frobenius。然后你对这些取乘积。

**[00:57:50–00:58:20]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

> Okay, now I'm trying to unpack this in short time to something that might relate to this picture. Let me just point out the first thing, right, that this, and I think this also appeared in Sol's talk, you can write one over determinant by geometric series is just a trace, maybe it's a kind of a graded trace, of the symmetric algebra of V. So in other words, you take this one over determinant of one minus something, the geometric series formula,

好，现在我想在短时间内把它展开成可能与这幅图景相关的东西。让我只指出第一件事，对吧，这个，而且我想这也出现在 Sol 的演讲中，你可以把 1/det 用几何级数写成只是一个迹，也许是某种分次迹，在 V 的对称代数上。换句话说，你取这个 1 除以 1 减某物的行列式，几何级数公式，

**[00:58:20–00:58:51]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

> So that this is a sum of traces on where I weight the, so I take trace of this Frobenius element on this representation and I weight by the grading with powers of p to the minus s. Okay, so now this interpretation, this is certainly classical. So what I want to think about here is that really symmetric algebra V, this is a commutative algebra, right? And this I think of as functions on some variety.

所以这是一个迹的和，其中我加权，所以我在这个表示上取这个 Frobenius 元素的迹，并用分次以 p^{-s} 的幂加权。好，所以现在这个解释，这当然是经典的。所以我这里想思考的是，实际上对称代数 V，它是一个交换代数，对吧？而我把它看作某个簇上的函数。

**[00:58:51–00:59:21]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

> Some variety, let's call it V^∨. So there's secretly a variety here. This variety is going to be my, if you'd like, my X^∨. So there's secretly a variety in the theory of L-functions. And so what you want to do is you can extend the definition of this L-function in two directions. You can extend it in two directions, where you take this classical notion of L-function. The first thing you extend it is you replace, here you have this b.

某个簇，让我把它叫做 V^∨。所以这里暗地里有一个簇。这个簇将是我的，如果你愿意，我的 X^∨。所以在 L 函数理论中暗地里有一个簇。所以你想做的是，你可以朝两个方向延拓这个 L 函数的定义。你可以朝两个方向延拓它，其中你取这个经典的 L 函数概念。你延拓它的第一件事是，你替换，这里你有这个 V。

**[00:59:22–00:59:55]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

> You replace V by a variety. G^∨ acting on some variety. That's one direction you can do. And I can write down a formula if there's time. Another thing you can do is you can realize, just as in the theory of the Weil representation, like the functional equation of the L-function is encoding some extra symmetry, that this is really a function of V plus V-dual.

你把 V 替换成一个簇。G^∨ 作用在某个簇上。这是你可以做的一个方向。如果有时间我可以写下一个公式。你可以做的另一件事是，你可以认识到，就像在 Weil 表示理论中一样，L 函数的函数方程编码了某种额外的对称性，它实际上是 V 加上 V 的对偶的函数。

**[00:59:56–01:00:24]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

> You can think of the L-functions, the symmetry between V and V dual, which is related to the functional equation. It's really saying that L-function, you don't need to think about it as a function of V, it's really a function of V plus V dual, invariant under kind of symplectic symmetries. And so now you take the fiber product of these two directions, you can take an M^∨, which could have appeared as, say, the cotangent bundle of my X^∨, and you can attach that kind of an L-function to a Hamiltonian G^∨ space.

你可以思考 L 函数，V 和 V 对偶之间的对称性，这与函数方程有关。它真正说的是，L 函数，你不需要把它想成 V 的函数，它实际上是 V 加上 V 对偶的函数，在某种辛对称性下不变。所以现在你取这两个方向的纤维积，你可以取一个 M^∨，它也许可以出现为，比如说，我的 X^∨ 的余切丛，并且你可以把那种 L 函数附加到一个 Hamilton G^∨ 空间上。

**[01:00:25–01:00:56]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

> In practice, generically what this means is just a sum of standard L-functions associated to tangent spaces at some fixed points. It's not a very exotic object from the point of view of L-functions, but it's a different way of organizing. And so maybe I guess I'm out of time. So let me, so maybe I, okay, I don't know. Just to try to summarize, the proposal is that you have

在实践中，一般地这意味着只是与某些不动点处的切空间相关联的标准 L 函数的和。从 L 函数的观点看，这不是一个非常奇异的对象，但它是一种不同的组织方式。所以也许我想我没时间了。所以让我，所以也许我，好吧，我不知道。只是为了试着总结，提议是，你有

**[01:00:56–01:01:21]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

> To each of these hyperspherical varieties, you can attach a dual. You can attach it kind of by reassembling the kind of data that was already known. And you can make this conjecture that this period, the boundary condition given by M corresponds to the boundary condition given by the M^∨ for B, G^∨. And this gives a huge collection of compatibilities.

对每个这些超球簇，你可以附加一个对偶。你可以通过重新组装已经知道的那类数据来附加它。你可以做这个猜想：这个周期，由 M 给出的边界条件，对应于 B_{G^∨} 一侧由 M^∨ 给出的边界条件。而这给出大量相容性。

**[01:01:21–01:01:51]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

> For example, if you evaluate this for a geometric local field, you can really get a formula for what M^∨ is. You can reconstruct M^∨ out of here by kind of reinterpreting the theory of the Plancherel decomposition for spherical functions. So you can read off what M^∨ is. That's part of the compatibility from this. But if you evaluate it on a global field, this gives you a bunch of equations that tell you L-functions are, so here, L values correspond to periods. And this has some really nice

例如，如果你对一个几何局部域计算这个，你就能真正得到 M^∨ 是什么的公式。你可以通过重新解释球函数的 Plancherel 分解理论，从这里重构 M^∨。所以你可以读出 M^∨ 是什么。那是这个的相容性的一部分。但如果你在一个整体域上计算它，这给你一堆方程，告诉你 L 函数是——所以这里，L 值对应于周期。而这有一些非常好的

**[01:01:51–01:02:10]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

> Okay, so let me just read with one cool feature of this. I think the first place where Akshay got excited was the idea that if you study the data that corresponds to the Gan–Gross–Prasad setup, I'll get my groups wrong, but let's, you know, say SO(2N) cross SO(2N) plus 1.

好，所以让我就来说一个这个的很酷的特征。我想 Akshay 第一次兴奋的地方是这样一个想法：如果你研究所对应于 Gan–Gross–Prasad 设定的数据，我会把我的群搞错，但让我们，你知道，说 SO(2N) × SO(2N+1)。

**[01:02:12–01:02:42]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

> Let's see if I get my groups. I'll probably mess up my groups. Let me just write letters instead of groups. Under this duality, the data that indexes the Gan–Gross–Prasad theory and the data that indexes the theta correspondence are exchanged. So if you look at the theta correspondence for Sp(2n) cross SO(2N), and you Langlands dualize this, you get these groups. And so you can interpret both the theory and the theta correspondence like the Rallis inner product formula.

让我们看看我是否把群搞对。我大概会把我的群搞错。让我只写字母而不是群。在这个对偶下，标记 Gan–Gross–Prasad 理论的数据和标记 theta 对应的数据被交换了。所以如果你看 Sp(2n) × SO(2n) 的 theta 对应，并把它取 Langlands 对偶，你就得到这些群。所以你可以把该理论以及 theta 对应解释成像 Rallis 内积公式那样。


## §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形

**[01:02:42–01:04:06]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

> Thank you very much for your series of talks. Are there any questions? Yeah, that's a great question. It depends what you put there. So in fact, there is one 1-manifold which is playing a very crucial role in our story. The only kind of 1-manifold I really understand in this story is if I just take a speck of, so a punctured disk. So punctured disk over the complex numbers. So that's playing the role of a 1-manifold. That's some version of the circle in this story.

非常感谢你的系列演讲。有问题吗？对，那是个好问题。这取决于你在那里放什么。所以事实上，有一个 1-流形在我们的故事中扮演非常关键的角色。在这个故事中我真正理解的唯一一种 1-流形是，如果我只取一点——所以一个穿孔圆盘。所以复数的穿孔圆盘。所以那个在扮演 1-流形的角色。那是这个故事中圆周的某个版本。

**[01:04:07–01:04:32]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

> Okay, I know you were going to go there. Let me just say, in the case of this, in this setting you have what's called the Local Geometric Langlands Correspondence. And if you think about what the Local Geometric Langlands Correspondence does with a boundary condition, you get a conjecture which is a generalization of the Geometric Satake Correspondence. So you get an equivalence of two categories associated to dual hyperspherical varieties, which in the group case is Geometric Satake.

好，我知道你要往那去。让我只说，在这个情形下，在这个背景中，你有所谓的局部几何 Langlands 对应。如果你思考局部几何 Langlands 对应如何处理边界条件，你得到一个猜想，它是几何 Satake 对应的推广。所以你得到与对偶超球簇相关联的两个范畴的一个等价，在群的情形下就是几何 Satake。

**[01:04:32–01:05:01]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

> And that's somehow at the core of all our work because that's where you can really extract M^∨ from M using that kind of story. So that's a very important part. Now, of course, you're right that for finite fields also play the role of one manifold. And this should correspond to some kind of duality in the case, you know, you can study. So here, in the case of one, again, we're doing one manifold. So we should be doing two categories. So given a finite group, what's the two category?

而这某种程度上是我们所有工作的核心，因为那是你可以真正用那种故事从 M 中提取 M^∨ 的地方。所以那是一个非常重要的部分。现在，当然，你说得对，有限域也扮演 1-流形的角色。而这应该对应于某种对偶，在——你知道，你可以研究的情形中。所以这里，在一的情形下，再次，我们在做 1-流形。所以我们应该做两个范畴。所以给定一个有限群，那个两范畴是什么？

**[01:05:01–01:05:29]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

> You can look at all categorical representations of that finite group. So this is related to Lusztig's theory of character sheaves. You can study the actions of that group on categories. And so you can make some predictions. We haven't thought them through or even written them down. But you can make predictions about certain categorical representations of Langlands dual finite groups. And this should relate to things in Lusztig's theory of character sheaves. But that's not a study.

你可以看那个有限群的所有范畴化表示。所以这与 Lusztig 的特征层理论有关。你可以研究那个群在范畴上的作用。所以你可以做一些预测。我们还没有把它们想透，甚至没有写下来。但你可以对 Langlands 对偶有限群的某些范畴化表示做预测。而这应该与 Lusztig 的特征层理论中的东西有关。但那还不是一项研究。

**[01:05:29–01:06:01]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

> Another setting we haven't really spelled out very carefully is the real setting, our comedian setting. This also makes some predictions there, that there's some kind of orbit method-ish kind of prediction, but we haven't spelled them out very carefully. So again, in our paper, the parts that we're trying to do carefully are global unramified and local unramified, geometric. More questions?

另一个我们没有非常仔细地阐述的背景是实数背景，即我们的阿基米德（archimedean）背景。这也做出一些预测，有某种类似轨道方法的预测，但我们还没有非常仔细地阐述它们。所以再次，在我们的论文中，我们试图仔细做的部分是整体非分歧和局部非分歧、几何。还有问题吗？

**[01:06:01–01:06:34]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

> Yeah, so we have a paper, maybe a book, I don't know. We have a long manuscript that's... No. We've been saying it's almost done for some time now, I guess. It's almost done. So I don't know. We had some plans of starting to distribute it this summer. That's not... Summer's almost done, so... But it's... There is a manuscript, but it's not available yet. And hopefully... Absolutely. Any more questions?

对，所以我们有一篇论文，也许一本书，我不知道。我们有一份很长的手稿，它……不。我们现在说它快完成了已经有一段时间了，我想。它快完成了。所以我不知道。我们有一些计划在今年夏天开始分发它。那不是……夏天快结束了，所以……但它……有一份手稿，但还不可获得。希望……当然。还有更多问题吗？

**[01:06:37–01:08:28]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

> Hello, can you hear me? I have a quick comment I was asked by the organizer. Thank you again for the beautiful talk. This is not directly related to David's talk, but it could be. So the question is, how many of you know that you have received This is a non-public discussion Set of threads. Now, many of you senior people like me might say, why do we need this? I'm very informal. People can send me email, question, no problem. And my experience is, ask younger people. I have. I did this week. There's an obstacle to doing that. People, it is not informal to them. So this is an informal communication channel equivalent to just asking a question informally.

你好，能听到我吗？我有一个简短的评论，我被组织者要求说。再次感谢你精彩的演讲。这与 David 的演讲不直接相关，但可能相关。所以问题是，你们中有多少人知道你收到了——这是一组非公开的讨论串。现在，你们中许多像我这样的资深人士可能会说，我们为什么需要这个？我非常随意。人们可以给我发邮件，提问，没问题。而我的经验是，问年轻人。我问过。这周我问过。这样做有一个障碍。人们，对他们来说这不随意。所以这是一个非正式的交流渠道，等价于只是非正式地问一个问题。

**[01:08:28–01:08:55]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

> And I'm saying this because a lot of people are leaving now, right? And we have these beautiful talks and a lot of questions remaining. I have a bunch of questions and some people are leaving. So what you could do is you could just go in here and ask a question, but then if you don't even know, if the speakers here this week don't even know they're in Slack, then they will never be able to answer, right? So I propose when you receive the Slack link today,

我说这个是因为现在很多人要离开了，对吧？而且我们有这些精彩的演讲和很多遗留的问题。我有一堆问题，而有些人要离开。所以你能做的是，你可以就在这里进去问一个问题，但如果你甚至不知道——如果这周的讲者甚至不知道他们在 Slack 上，那么他们永远无法回答，对吧？所以我提议，当你今天收到 Slack 链接时，

**[01:08:55–01:09:27]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

> Any speakers this week who are interested in considering this even, click on the link and type. You just enter into this program and you type any questions for me. If you type questions, then people can come in and ask you questions, and you receive a message, an email, when you have questions in your Slack space. So there's nothing fancy, you know, pretty simple. This has been used successfully in some physics conferences I've been to.

这周任何有兴趣考虑这个的讲者，点击链接并输入。你只需进入这个程序，然后输入任何给我的问题。如果你输入问题，那么人们可以进来问你问题，而当你的 Slack 空间里有问题时，你会收到一条消息、一封电子邮件。所以没什么花哨的，你知道，非常简单。这在我去过的一些物理会议上已经被成功使用。

**[01:09:27–01:09:55]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

> And other conferences apparently use it. Some people here do not. How many people here are familiar with Slack from other places? Please raise your hand. Yeah, so about half. All right, so it's nothing fancy. It's a non-public set of discussion threads. And it would be great if more people than me would. I will get in there. If I'm the only one, fine. Yes?

其他会议显然也用它。这里有些人不知道。你们中有多少人从其他地方熟悉 Slack？请举手。对，所以大约一半。好，所以没什么花哨的。它是一组非公开的讨论串。如果比我更多的人愿意参与，那就太好了。我会进去的。如果只有我一个，那也行。是吗？

**[01:09:58–01:10:29]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

> There was some concern that not everybody has in fact received it. That's why I said that the organizers, meaning actually Dong, I kind of promised that the other organizers would make sure by asking, I guess here, that people would receive another email just to make sure that you have received it. That was my understanding. So if you have not received it, it may be that you actually not received it. But you might also want to check your spam folder. But yeah. Yes.

有人担心事实上不是每个人都收到了。这就是为什么我说组织者——其实意思是 Dong——我有点承诺其他组织者会确保，通过在这里问，我想，人们会收到另一封邮件，以确保你收到了。那是我的理解。所以如果你没有收到，那可能是你确实没收到。但你可能也应该检查你的垃圾邮件文件夹。但是对。是的。

**[01:10:40–01:11:09]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

> Yeah, I think the safest is to go in and look periodically. So I think there's a setting in it whether you receive notifications or not. But yeah, I encourage people to try. Of course, I guess it's up to everybody if they want to make this work or not. For those of you who care about pedagogics, I like the word asynchronous teaching. So here we're doing synchronous. And in a hybrid format, asynchronous is very useful. Now we've been very busy.

对，我认为最安全的做法是进去定期看看。所以我想里面有一个设置，决定你是否收到通知。但是对，我鼓励人们试试。当然，我想这取决于每个人是否愿意让它运转起来。对于那些关心教育学的人，我喜欢“异步教学”这个词。所以这里我们在做同步。而在混合形式中，异步非常有用。现在我们一直很忙。

**[01:11:09–01:11:26]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

> But next week, maybe you have a moment, you know, you can go in and check if there's a question that popped up, and so on. So this is a way to continue the conversation at low speed for maybe a couple weeks at least, or maybe two months, who knows. All right, that was all. Yes.

但下周，也许你有时间，你知道，你可以进去看看是否有一个冒出来的问题，等等。所以这是一种以低速继续对话的方式，至少几周，或者也许两个月，谁知道。好，就这些。是的。

**[01:11:28–01:11:58]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

> So as one of the members of the organizational team, I'd like to thank everybody very much for being here, for being part of this event. Here we're making the bridge and three weeks from now we'll be doing crossing the bridge at another workshop. We hope you'll be able to be a part of that and if you aren't able to be here in person to watch it online or stream it or watch the Zoom talks, the talks that are on YouTube. So thank you very much and safe travels.

所以作为组织团队的一员，我想非常感谢大家来到这里，成为这个活动的一部分。这里我们在造桥，三周后我们将在另一个工作坊做“过桥”。我们希望你能参与；如果你不能亲自到场，也可以在线观看、流媒体观看或看 Zoom 报告，那些报告也在 YouTube 上。所以非常感谢，旅途平安。

**[01:12:53–01:15:40]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

> Thank you. Thank you. Thank you. Thank you. I hope the PCR is negative. Thank you. Thank you.

谢谢。谢谢。谢谢。谢谢。我希望 PCR 是阴性。谢谢。谢谢。
