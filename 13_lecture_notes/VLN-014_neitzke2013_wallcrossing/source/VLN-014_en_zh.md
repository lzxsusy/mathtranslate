# VLN-014 · 英中对照（自动转写草稿 + 中译）

> Andrew Neitzke, *Introduction to wall-crossing, in physics and differential equations*，IHES，2013-11-07。
> 英文为 faster-whisper large-v3 自动听写（保留错听，未逐句人工校订）；中文为据上下文翻译的语料稿。
> 时间锚点指向 Bilibili 转载 BV18Ka1eEEcN p1。B 级待校；正式论断以录像与 `notes/` 中译讲记为准。

### [00:00:00–00:00:49] B0000-B0007

**EN (ASR draft).** All right, so it's a great pleasure to have the opportunity to be here to talk about the subject, so I thank very much the organizers. OK, so my title, it should have said Introduction to, so wall crossing in physics and some application to differential equations. So in the last few years, maybe the last five years or so, there's been a big resurgence of interest in this problem of wall crossing. I'll tell you what it is in just a moment.

**中译.** 好，非常高兴有机会来到这里谈论这个课题，所以非常感谢组织者。好，我的标题本来应该说成“引论：”，也就是“物理学中的穿墙，及其在微分方程中的一些应用”。在过去几年里，也许大约是最近五年，人们对穿墙这个问题重新产生了浓厚的兴趣。我马上就会告诉你们它到底是什么。

### [00:00:49–00:01:14] B0008-B0018

**EN (ASR draft).** But the funny thing is, when you first hear about it, This wall crossing sounds like something that you would really rather not think about. It's kind of an annoying detail that's messing up whatever you were trying to do. You had some quantity, which you were trying to count something. You were trying to count volume-minimizing cycles in Calabi-Yau threefolds. Or in physics, you were trying to count some supersymmetric particles. And you thought it was going to be invariant.

**中译.** 但有意思的是，当你第一次听说它时，穿墙听起来像是那种你宁愿不去想的事情。它像是一个恼人的细节，把你原本想做的事情搅乱。你本来有某个量，想用它来数点什么。你是在试图数 Calabi–Yau 三维流形中体积最小的闭链。或者在物理学中，你是在试图数某些超对称粒子。而且你以为这个量会是不变的。

### [00:01:14–00:01:41] B0019-B0029

**EN (ASR draft).** You thought it wasn't going to depend on parameters at all. And then when you look closely, when you try to get all the details right, you discover that, ah, there's a little problem. the thing is not quite invariant. When you vary the parameters of your system, the thing is kind of piecewise constant. But there's some critical moments where it might jump. So rather than having a thing that's just globally invariant, you wind up with a thing that has this kind of piecewise constant dependence on parameters.

**中译.** 你以为它根本不会依赖参数。可是当你仔细看、当你想把所有细节都弄对时，你会发现：啊，有个小问题。这个东西并不完全不变。当你改变系统的参数时，它有点像是分段常数。但会有一些临界时刻，它可能发生跳跃。所以，你最终得到的并不是一个整体不变的东西，而是一个以这种分段常数的方式依赖于参数的东西。

### [00:01:41–00:02:08] B0030-B0035

**EN (ASR draft).** And so it sounds like something that you would rather ignore. You hope that someone else will come up with a better invariant that doesn't have this problem. But it seems that that's kind of the wrong point of view So this phenomenon, this phenomenon of the jumping of invariants, which shows up in a lot of contexts, turned out to have a kind of rich sort of inner structure to it, which turned out to be connected to a lot of subjects.

**中译.** 所以这听起来像是那种你宁愿忽略的事情。你会希望别人能提出一个更好的不变量，没有这个问题。但看起来，这种想法有点不对头。所以，这种不变量跳跃的现象——它在很多情境中都出现过——原来具有一种相当丰富的内在结构，而这种结构又与许多领域联系了起来。

### [00:02:09–00:02:49] B0036-B0050

**EN (ASR draft).** So it showed up in quantum field theory. But on the other hand, it somehow shows up also in neurosymmetry, in hypercaler geometry, theory, integral systems, cluster algebras, and important for us today, the theory of differential equations. And in Donaldson's theory. In Donaldson theory, OK, yes. In Donaldson theory, there's also the general phenomenon of wall crossing. But here I'm talking about a particular kind of wall crossing. So here I'm talking about this particular BPS wall crossing, which is somehow not the same as the wall crossing in Donaldson theory, at least I haven't heard of any connection between the two.

**中译.** 所以它出现在量子场论中。但另一方面，它又以某种方式出现在镜像对称、超 Kähler 几何、可积系统、簇代数中；而对我们今天来说重要的是微分方程理论。还有 Donaldson 理论。Donaldson 理论，对，是的。在 Donaldson 理论中，也有一般的穿墙现象。但这里我谈的是一种特殊类型的穿墙。所以这里我说的是这种特殊的 BPS 穿墙，它在某种意义上与 Donaldson 理论中的穿墙不同——至少我没听说过两者之间有任何联系。

### [00:02:49–00:03:20] B0051-B0060

**EN (ASR draft).** So that's why I don't put that here. OK, so my main goal today is to talk about some relatively simple examples of the wall-crossing phenomenon, the ones that are somehow connected to the Hitchin system, and to explain how they're related in particular to differential equations. So this is part of, to the extent that I say anything original in this talk, part of a long-running joint work with Davide Gatto and Greg Moore.

**中译.** 所以这就是为什么我没有把它放在这里。好，我今天的主要目标是讲穿墙现象的一些相对简单的例子，也就是那些以某种方式与 Hitchin 系统相联系的例子，并解释它们特别是如何与微分方程联系起来的。因此，这项工作属于——如果我今天的报告里有什么原创内容的话——属于我与 Davide Gaiotto 和 Greg Moore 的一项长期合作工作的一部分。

### [00:03:20–00:03:42] B0061-B0070

**EN (ASR draft).** So that'll be ultimately a pure mathematics story. But let me start by describing what the problem of wall crossing is, actually, from the point of view of physics. So suppose we have some physical system. And suppose that it's something which, if you look at it from a long way away, it would look like just a particle. So maybe it's like an atomic nucleus. But when you look a long way away, you don't see the inner structure.

**中译.** 所以最终这会是一个纯数学的故事。但让我先从物理学的角度来描述穿墙问题究竟是什么。假设我们有某个物理系统。再假设它是这样一种东西：如果你从很远的地方观察它，它看起来就只是一个粒子。所以也许它像一个原子核。但当你从很远的地方看时，你并不能看到内部结构。

### [00:03:42–00:04:13] B0071-B0080

**EN (ASR draft).** particle. So one of the basic questions you might ask about that thing is, is it stable or unstable? Will it live forever, or will it eventually decay into some more basic constituents? Well, the answer might depend on the parameters of the system. So for example, you could imagine taking this particle and putting it in a box full of other particles, and then you could change the density of other particles in that box.

**中译.** 粒子。所以你可能会问的关于这个东西的一个基本问题是：它是稳定的还是不稳定的？它会永远存在下去，还是最终会衰变成一些更基本的组成成分？嗯，答案可能取决于系统的参数。比如，你可以设想把这个粒子放进一个装满其他粒子的盒子里，然后你可以改变盒子里其他粒子的密度。

### [00:04:13–00:04:40] B0081-B0091

**EN (ASR draft).** Or if you're more ambitious, if you're a high energy theorist, you might imagine that you can even vary the kind of fundamental constants of the universe. You could change the quark masses or the coupling of all the interactions. And maybe the question of whether some particular atomic nucleus is stable will depend on the answer to that question. So as you vary the parameters, there might be some locus in the parameter space where the particle changes.

**中译.** 或者，如果你更有雄心——如果你是一位高能理论物理学家——你甚至可以设想改变宇宙的各种基本常数。你可以改变夸克质量，或者所有相互作用的耦合强度。而某个特定原子核是否稳定，也许就取决于这个问题的答案。所以，当你改变参数时，参数空间中可能存在某个轨迹，粒子在那里发生变化。

### [00:04:40–00:05:08] B0092-B0103

**EN (ASR draft).** changes from being stable to unstable, or the other way. And so those loci, evidently, they're real co-dimension one in the whole parameter space. And so let me call them the walls. So on one side of the wall, the thing's stable. I mean, if it's anything times scale, nobody's stable, right? Well, no. There are some things that are really absolutely stable. For example, if you have the lightest particle that's carrying a given charge, that particle really cannot decay, even in infinite time.

**中译.** 从稳定变为不稳定，或者反过来。显然，这些轨迹在整个参数空间中的实余维数为一。所以就让我们称它们为墙。在墙的一侧，这个东西是稳定的。我是说，如果时间尺度是任意的，那就没有什么是稳定的，对吧？嗯，不。有些东西是真正绝对稳定的。例如，如果你有携带某个给定电荷的最轻粒子，那个粒子确实无法衰变，即使在无限长的时间里也是如此。

### [00:05:10–00:05:42] B0104-B0116

**EN (ASR draft).** Electron. Yeah, for example, an electron. But that's actually a good example. So the electron is stable, but if we would change the parameters so that some other particle carrying the same charge as the electron became lighter than the electron, then it would become possible for the electron to decay into that other particle. So that's a quite good example of this kind of phenomenon. And we'll be studying some very special field theories for which there really is a notion of absolutely stable particle.

**中译.** 电子。对，比如说，电子。不过这其实是个很好的例子。电子是稳定的，但如果我们改变参数，使得某个其他粒子——一个携带与电子相同电荷的粒子——变得比电子更轻，那么电子就有可能衰变成那个其他粒子。所以这是这类现象一个相当好的例子。而且我们将研究一些非常特殊的场论，在这些场论中确实存在绝对稳定粒子这一概念。

### [00:05:48–00:06:13] B0117-B0127

**EN (ASR draft).** So in general, we might be interested in a. Is this yes or no function? It's not a real value function. Of course, yes, no function. Everywhere there are crosses. Answer yes or no. The point is real value function is definite values. This is not an example. Real world question, I'm going to have a function, function and each jumps. If the function is yes or no, it's always like that. Well, take the function to be 1 if the...

**中译.** 所以一般来说，我们可能感兴趣的是……这是一个“是或否”的函数吗？它不是实值函数。当然是“是／否”函数。处处都有交叉。回答“是”或“否”。关键在于，实值函数取确定的值。这不是一个例子。现实世界的问题是：我要有一个函数，一个每次都会跳跃的函数。如果函数是“是或否”的，它总是这样的。那好，把这个函数取为：如果……就取 1……

### [00:06:13–00:06:36] B0128-B0139

**EN (ASR draft).** No, no, but this is cheating, yeah? You should discuss the actual function. Discuss the function. It's not really a function, I mean, just language, our language has no language. It's cheating, yeah? The language has wall crossing, not the physical system. You call it yes or no, you call it 1, 0. It's the mathematical physical system, not the actual physical system. No, no, no, it's still notation. It's just a matter of notation.

**中译.** 不，不，但这是作弊，对吧？你应该讨论实际的函数。讨论函数本身。它其实并不是一个函数，我是说，这只是语言，我们的语言没有〔听不清〕。这是作弊，对吧？是语言中有穿墙，而不是物理系统中有穿墙。你把它叫作“是”或“否”，你把它叫作 1、0。这是数学物理的系统，而不是实际的物理系统。不，不，不，这仍然是记号。这只是一个记号问题。

### [00:06:36–00:06:57] B0140-B0152

**EN (ASR draft).** It's not mathematics. When you call this number, yes, you call 1, or no, call 0. But this notation is just language. It's not mathematics. But there could be some questions where the answer changes. Well, they gave a show, an example, I guess, for black. Black was not an example. Yesterday, they didn't research what you call black or white. What do you call it? Parallel or not a parallel? Let's use the example.

**中译.** 这不是数学。当你把这个数叫作“是”时，你叫的是 1；或者叫作“否”时，你叫的是 0。但这种记号只是语言。这不是数学。不过，有些问题的答案可能会变。嗯，他们给了一个展示，我猜是个例子，来〔听不清〕黑。黑并不是例子。昨天，他们没有研究所说的黑或白。你管这个叫什么？平行还是不平行？我们还是用这个例子吧。

### [00:06:57–00:07:31] B0153-B0164

**EN (ASR draft).** Let's use it. Yeah, maybe the sort of mathematical instantiation of this you'll like better. But so in general, we may have a single physical system. We might have many different species of particle. And we'd like to study all of them simultaneously. And so correspondingly, there might be many different walls in our parameter space across which something happens. So here one particle decays. Here another particle decays, and so on. And so the kind of question you'd like to understand is, first of all, where in your parameter space are the walls?

**中译.** 对，我们就用它吧。对，也许你们会更喜欢它在数学上的某种具体实现。但一般来说，我们可能有一个单一的物理系统。其中可能有多种不同种类的粒子。我们希望同时研究它们全部。相应地，我们的参数空间中可能有许多不同的墙，越过它们时会发生某些变化。这里一种粒子会衰变，那里另一种粒子会衰变，如此等等。所以你想弄清楚的问题首先是：在你的参数空间中，这些墙位于哪里？

### [00:07:31–00:07:52] B0165-B0172

**EN (ASR draft).** And second, imagine I look at the set of all absolutely stable particles, and you could ask how that set changes when you move from one side of the wall to the other side. So concretely, imagine that you knew all the stable particles on one side of a wall, and you try to determine what are going to be all the stable particles on the other side. That's the question we'd like to understand.

**中译.** 其次，设想我来考察所有绝对稳定粒子构成的集合，你可以问：当我从墙的一侧移动到另一侧时，这个集合会怎样变化？所以具体地说，设想你知道墙一侧的所有稳定粒子，然后你设法确定墙另一侧的所有稳定粒子会是什么。这就是我们想要弄明白的问题。

### [00:07:52–00:08:14] B0173-B0183

**EN (ASR draft).** Now, today, this problem is really too hard to solve exactly. But can you give a really convincing example? Because after this, it's like what you call any man, what is an ape, you know? And it is, people say there is no limit. No, it's not biology. It's here, it's here, the notion of limit. It's kind of a question about large volume limit, and. No, but it's yes, no, . No, no, no, it's a mathematical approximation.

**中译.** 现在，今天，这个问题实在太难精确求解了。但你能给出一个真正有说服力的例子吗？因为在此之后，这就像你说的，什么是人，什么是猿，你知道吗？而且，人们说没有极限。不，这不是生物学。是这里，是这里，极限这个概念。这多少是一个关于大体积极限的问题，而且……不，可这是……对，不……不，不，不，这是一种数学近似。

### [00:08:14–00:08:45] B0184-B0194

**EN (ASR draft).** It goes to infinity. No, no, but what's a number, you say? You say it is an invariant. I'm going to make a number momentarily. I'll make a number momentarily, and then tell me if that number is satisfactory. So the problem, as I formulated it so far, is actually too hard to solve exactly for most physically realistic systems. On the other hand, there are some kind of toy examples where it has been possible to do much better.

**中译.** 它会趋于无穷。不，不，但你说的“数”是什么？你说它是一个不变量。我马上构造一个数。我马上给出一个数，然后告诉我这个数是否令人满意。所以，像我到目前为止所表述的，这个问题对于大多数物理上现实的系统来说，实际上都太难精确求解了。另一方面，有一些有点像玩具的例子，在那些例子里，人们能够取得好得多的结果。

### [00:08:45–00:09:16] B0195-B0206

**EN (ASR draft).** And those are systems where the underlying laws of nature are somehow very special. They're so-called supersymmetric. And these supersymmetric models, superficially, you first think they're more complicated. take your particles and add, roughly speaking, one new particle for every old particle. They're sort of superficially more complicated, but actually they turn out to be much, much more nicely behaved than a sort of random arbitrary system. So you should think of the differences somehow like the difference between real analysis and complex analysis.

**中译.** 而那是些其底层自然规律在某种意义上非常特殊的系统。它们就是所谓的超对称系统。而这些超对称模型，表面上看，你首先会觉得它们更复杂：拿来你的粒子，粗略地说，给每一个旧粒子添加一个新粒子。它们表面上多少更复杂一些，但实际上，事实证明它们的表现比某种随机而任意的系统要好得多得多。所以你应该把这些区别大致想成实分析与复分析之间的区别。

### [00:09:16–00:09:54] B0207-B0219

**EN (ASR draft).** So in complex analysis, you throw in, you sort of double everything. You make all your numbers complex, but that actually makes the story much, much simpler. And in these kind of systems, there's a kind of privileged class of absolutely stable particles, the so-called BPS particles. And by restricting our attention to those, we get a problem that we have a chance of actually solving. So a little more precisely, suppose I have any quantum system, say a quantum field theory that describes the physics in our universe or some other fictional universe.

**中译.** 所以在复分析中，你引入……你差不多把一切都加倍了。你让你所有的数都变成复数，但这实际上让整个图景变得简单得多得多。而在这些系统中，有一类享有某种特殊地位的绝对稳定粒子，即所谓的 BPS 粒子。通过把注意力限制在这些粒子上，我们得到的这个问题，我们是有机会真正解决的。再稍微精确一点说，假设我有任意一个量子系统，比如说一个描述我们宇宙或某个其他虚构宇宙中物理的量子场论。

### [00:09:54–00:10:21] B0220-B0229

**EN (ASR draft).** So then this quantum system should have a Hilbert space. And in particular, we could focus on the Hilbert space of just the subspace inside that Hilbert space consisting of just the one-particle states. And so it's graded by some lattice, the lattice of global charges in the theory. So you can think of, for example, electromagnetism. Then this gamma will be literally a rank two lattice, just parameterizing the electric and magnetic charge of any given particle.

**中译.** 那么这个量子系统应该有一个 Hilbert 空间。特别是，我们可以把注意力集中在那个 Hilbert 空间内部仅由单粒子态构成的子空间上。于是它按某个格分次，也就是该理论中整体荷所构成的格。例如，你可以想想电磁学。那么这个 Γ 就是一个秩为二的格，正好用来参数化任意给定粒子的电荷和磁荷。

### [00:10:21–00:10:55] B0230-B0242

**EN (ASR draft).** So we have a Hilbert space, and it's divided up into these pieces. And so for a sort of random physical system, each of these things would be a representation of just the Poincare algebra, just the isometries of spacetime. If it's supersymmetric, it's a representation of something a little bigger, what we call super Poincare algebra. And then what one defines, one defines an integer number. So for every one of these Hilbert spaces, one defines an integer number, which you can think of roughly as being just a graded version of the dimension.

**中译.** 所以我们有一个 Hilbert 空间，它被划分成这些部分。那么对于某种随机选取的物理系统，其中每一部分都只是 Poincaré 代数——也就是时空的等距变换代数——的一个表示。如果它是超对称的，那么每一部分就是某个稍大一点的代数的表示，我们称之为超 Poincaré 代数。接下来，人们所定义的是一个整数。因此，对于每一个这样的 Hilbert 空间，人们都定义一个整数，你可以粗略地把它看成维数的一个分次版本。

### [00:10:55–00:11:20] B0243-B0255

**EN (ASR draft).** But a little more precisely, it's not exactly the dimension. But rather, you have this H gamma. You decompose it under the super-Planck algebra. And you keep track of the number of times that some special small representations occur. Roughly, it's the dimension. But it's not precisely the dimension. It's something a little fancier. So then we can formulate a question. So now the question becomes, so all the particles which sit in these small representations, they have, in particular, the property of being absolutely stable.

**中译.** 但更精确一点说，它并不恰好是维数。更确切地说，你有这个 H_γ。你按照超 Poincaré 代数把它分解。然后你记录某些特殊的小表示出现了多少次。粗略地说，它就是维数。但它并不精确地是维数。它是某种稍微更精巧一点的东西。这样我们就可以提出一个问题。现在问题变成：所有处于这些小表示中的粒子，尤其具有绝对稳定这一性质。

### [00:11:20–00:11:50] B0256-B0267

**EN (ASR draft).** And so now you can ask, suppose now that I vary the parameters of my supersymmetric system, how does this collection of integers change? OK. So that's the kind of problem that arises in physics that we would like to be able to solve. So what exactly is the mean in a mathematical language here? You'll see. Yeah, I think maybe you won't be satisfied until I translate to the, until I show you the actual mathematical example.

**中译.** 所以现在你可以问了：假设我现在改变我的超对称系统的参数，这一组整数会怎样变化？好。这就是在物理学中出现的、我们希望有能力解决的那类问题。那么这在数学语言里究竟是什么意思呢？你们会看到的。对，我想，也许直到我把它转译成——直到我给你们展示那个真正的数学例子，你们才会满意。

### [00:11:50–00:12:27] B0268-B0278

**EN (ASR draft).** So I'll come on to that. So the first cases where this problem was solved were systems in just two spacetime dimensions. They were studied in the early 1990s by Chakotay and Vafa. And in that case, they gave sort of the most perfect possible solution of the problem. They had a formula which tells you if you know all the particles on one side, what will be the particles on the other side. In four dimensions, which is somehow the more physically interesting case, the problem also is much, much harder.

**中译.** 所以我会接着谈到那一点。这个问题最先得到解决的情形，是一些恰好只有两个时空维度的系统。它们在 20 世纪 90 年代初由 Cecotti 和 Vafa 研究过。在那种情形下，他们给出了这个问题可以说是尽可能最完美的解。他们有一个公式：如果你知道一侧的所有粒子，它就会告诉你另一侧的粒子会是什么。在四维情形下——这算是物理上更有趣的情形——问题也要难得多得多。

### [00:12:27–00:13:03] B0279-B0289

**EN (ASR draft).** So it was solved in a few isolated examples. In particular, in 1995, Seiberg and Witten solved this problem in the case of one very specific gauge theory, this so-called pure n equals 2 super Yang-Mills theory. And what they found was that in this theory of a parameter space, which is just a one-dimensional, one complex dimensional space, there was one wall. Inside of the wall, there were exactly two distinct stable particles. Outside of the wall, there was this infinite family of them.

**中译.** 所以它只在少数几个孤立的例子中得到了解决。特别地，1995 年，Seiberg 和 Witten 在一个非常具体的规范理论情形中解决了这个问题，即所谓的纯 N=2 超 Yang–Mills 理论。他们发现，在这个理论中，参数空间只是一个一维的、也就是一复维的空间，而其中有一道墙。在墙的内侧，恰好有两个不同的稳定粒子。在墙的外侧，则有一族无穷多个这样的粒子。

### [00:13:03–00:13:48] B0290-B0302

**EN (ASR draft).** And so after that, further progress was made just in some specific examples. But to solve the problem in complete generality seemed just hopelessly out of reach. So fortunately, the inspiration for all the new progress in this subject is that mathematicians came to the rescue here. So they formulated the theory of generalized Donaldson-Thomas invariance. They're defined in a totally geometric way. And in many particular physical systems, you can formulate their generalized Donaldson-Thomas invariance, and they seem to be exactly these omega of gamma.

**中译.** 因此在那之后，进一步的进展也只是在一些具体例子中取得的。但要完全一般地解决这个问题，看起来完全没有希望做到。所以幸运的是，数学家们来解围了；这个课题中所有新进展的灵感正是由此而来。于是他们建立了广义 Donaldson–Thomas 不变量的理论。它们是以完全几何的方式定义的。在许多特定的物理系统中，你可以定义它们对应的广义 Donaldson–Thomas 不变量，而这些不变量似乎恰好就是这些 Ω(γ)。

### [00:13:48–00:14:27] B0303-B0312

**EN (ASR draft).** So exactly the quantities which we wanted to study in physics, the same quantities were studied by mathematicians. Particularly in the work of Kinsevich-Seibelman and Joyce and Song, they found a totally general solution to this problem of wall crossing. OK, so now I want to switch, essentially, from physics to mathematics. So I want to show you a few actual concrete examples of this wall-crossing phenomenon and of the wall-crossing formula that Kansevich and Soibleman wrote down.

**中译.** 所以我们想在物理学中研究的那些量，正是数学家们所研究的那些量。特别是在 Kontsevich–Soibelman 以及 Joyce 和 Song 的工作中，他们找到了这个穿墙问题的一个完全一般的解。好，那么现在我想基本上从物理学转向数学。所以我想给你们展示几个实际而具体的例子，既涉及这种穿墙现象，也涉及 Kontsevich 和 Soibelman 写下的穿墙公式。

### [00:14:31–00:15:07] B0313-B0325

**EN (ASR draft).** So let's fix some data. So let's fix a Lie algebra of ADE type. And let's fix a compact Riemann surface, let me draw there, with a bunch of marked points on it. So for every such choice, for every choice of an Ad-Li algebra and a curve with marked points, there is actually a corresponding four-dimensional quantum field theory. And in that particular quantum field theory, the questions which I so far described to you in a kind of airy, physical way, the questions, particularly questions about these quantities omega of gamma, become now completely concrete and geometric questions.

**中译.** 好，我们先固定一些数据。我们固定一个 ADE 型的李代数。再固定一个紧致 Riemann 曲面，我在这里画一下，上面带有若干标记点。所以，对每一种这样的选择，也就是对每一种 ADE 型李代数以及带标记点的曲线的选择，实际上都存在一个相应的四维量子场论。而在那个特定的量子场论中，我迄今为止向你们描述的那些问题——是以一种颇为空泛的、物理的方式来描述的——尤其是关于这些量 Ω(γ) 的问题，现在就变成了完全具体、几何化的问题。

### [00:15:12–00:15:44] B0326-B0335

**EN (ASR draft).** So OK, and let me specialize a little further. Let me specialize to the case where the Lie algebra g is a1, in other words, SU . And so we're going to do a construction, and the construction is going to involve meromorphic quadratic differentials on the curve. So what's a meromorphic quadratic differential? So thing phi 2 of z, which locally, in terms of some local coordinate z on the curve, is represented just as f of z dz squared.

**中译.** 好，让我再稍微特殊化一点。让我特殊化到李代数 g 是 a₁ 的情形，换句话说，就是 SU(2)。接下来我们要做一个构造，这个构造会涉及曲线上的亚纯二次微分。那么什么是亚纯二次微分呢？就是 φ₂(z) 这样一个东西：局部地，用曲线上某个局部坐标 z 来表示，它可以写成 f(z) dz²。

### [00:15:44–00:16:15] B0336-B0346

**EN (ASR draft).** So some meromorphic function times dz squared. So if I fix the singularities, so they're meromorphic. They're going to have singularities exactly at the points zi that I marked. And if I fix the order of the singularity at each of those marked points, then there's some finite dimensional space of these meromorphic quadratic differentials. And that's going to be my parameter space. OK. So what are we going to do with these quadratic differentials?

**中译.** 也就是某个亚纯函数乘以 dz²。那么，如果我固定奇点——这些二次微分是亚纯的——它们将恰好在我所标记的那些点 z_i 处出现奇点。而且，如果我固定每个标记点处奇点的阶数，那么这些亚纯二次微分就构成一个有限维空间。这将成为我的参数空间。好。那么我们要拿这些二次微分做什么呢？

### [00:16:15–00:16:47] B0347-B0359

**EN (ASR draft).** Well, OK, so given one of these quadratic differentials, and given also a phase, there's an induced foliation of the curve. So what is that foliation? So I take it. It's easiest to describe it just to describe what it looks like in local coordinates. So we had our thing, which was f of z dz squared. Locally, at least away from the zeros of this quadratic differential, sorry, away from the zeros and the poles, I could find a local coordinate, w, where I just absorb this f of z into the definition of w.

**中译.** 好，给定这些二次微分中的一个，并且再给定一个相位，曲线上就有一个由它们诱导出的叶状结构。那么这个叶状结构是什么呢？那么我取它。描述它最简单的办法，就是描述它在局部坐标中的样子。我们之前的东西是 f(z) dz²。局部地，至少在这个二次微分的零点之外——抱歉，是在零点和极点之外——我可以找到一个局部坐标 w，在这个坐标里，我只是把这里的 f(z) 吸收到 w 的定义中去。

### [00:16:47–00:17:17] B0360-B0370

**EN (ASR draft).** So w is like the integral of square root of f of z. So find a local coordinate in which your quadratic differential just looks like dw squared. And then in that local coordinate, it's easy to say what this foliation is. You just take the foliation by straight lines. Well, which straight lines? There's a choice of what angle to take the straight lines. So that's this parameter theta. So the leaves will be just straight lines whose inclination is theta in the w-coordinate.

**中译.** 所以 w 就像是 f(z) 的平方根的积分。也就是说，去找一个局部坐标，使得你的二次微分在其中看起来就是 dw²。然后在那个局部坐标里，这个叶状结构是什么就很容易说了。你只要取由直线构成的叶状结构。那么，是哪些直线呢？取哪个角度的直线是有选择的。这就是参数 θ。于是，叶就是一些直线，它们在 w 坐标中的倾角为 θ。

### [00:17:17–00:18:13] B0371-B0382

**EN (ASR draft).** OK. Theta or theta over 2? Because theta plus pi or theta plus pi, it's a. I think I want really theta. So indeed, so very good. So indeed, the foliation, I guess the way that I've written it here is slightly ambiguous, because I could always change w to minus w without changing this. So yeah, we could write it a little more precisely to deal even with that ambiguity. But for now, let me just say this.

**中译.** 好。是 θ，还是 θ/2？因为 θ+π，或者 θ+π，它是一个〔听不清〕。我想我真正想要的是 θ。确实如此，很好。的确，这个叶状结构——我想我在这里写下的方式稍微有些含糊——因为我总可以把 w 换成 −w，而不改变它。所以，是的，我们可以把它写得更精确一些，以便连这种歧义也一并处理掉。不过目前，我就先这样说。

### [00:18:13–00:18:50] B0383-B0393

**EN (ASR draft).** All right. So what does this foliation look like? Well, as I said, away from the zeros and the poles is just a regular foliation. At the zeros and the poles of this quadratic differential, So the fullation has some singularities. So let me describe, for example, what happens at a double pole, which is somehow the most basic case to understand. At a double pole, if you just work out the local behavior of the trajectories around that pole, what you find is that the trajectories tend to spiral in.

**中译.** 好。那么这个叶状结构是什么样子的呢？嗯，正如我所说，在零点和极点之外，它只是一个正则的叶状结构。在这个二次微分的零点处和极点处，叶状结构会有一些奇点。那么让我举例描述一下二阶极点处会发生什么，这在某种意义上是最基本、最容易理解的情形。在二阶极点处，如果你直接计算出极点附近轨线的局部行为，你会发现，这些轨线往往会螺旋式地盘旋进入极点。

### [00:18:50–00:19:23] B0394-B0402

**EN (ASR draft).** And the exact way that they spiral in depends on the relationship between this parameter m, which is the residue, and the parameter theta, which was defining the foliation. But anyway, except in some exceptional case, the trajectories are always kind of spiraling into these poles. And for a sort of technical convenience from now on, I'm always going to assume that my quadratic differentials have at least one pole, which is double or maybe higher order.

**中译.** 而它们螺旋进入极点的确切方式，取决于参数 m——也就是留数——与之前用来定义叶状结构的参数 θ 之间的关系。不过无论如何，除了某些例外情形之外，这些轨线总是会以某种方式盘旋进入这些极点。从现在起，为了某种技术上的方便，我将始终假定我的二次微分至少有一个极点，它是二阶极点，或者也可能是更高阶的极点。

### [00:19:23–00:19:47] B0403-B0411

**EN (ASR draft).** If it's higher order, it still attracts the trajectories, just in a slightly different way. So what's useful about that is that it kind of controls the global behavior of this foliation. So if you think of the way I define this foliation, in general, you might think that the trajectories behave in a very crazy way, that they move like ergotically around the surface. And in the case where we have these poles, that won't happen.

**中译.** 如果它的阶数更高，它仍然会吸引轨线，只是方式稍有不同。这件事的有用之处在于，它在一定程度上控制了整个叶状结构的全局行为。所以，如果你想想我定义这个叶状结构的方式，你也许会以为，一般而言轨线的行为会非常疯狂，会以遍历的方式在曲面上运动。而在我们有这些极点的情形下，这种情况不会发生。

### [00:19:47–00:20:18] B0412-B0421

**EN (ASR draft).** As long as this parameter theta is generic, what will happen is that every trajectory has at least one end on a pole. is eventually attracted, roughly when it comes close enough to one of these poles, it'll be attracted and fallen. And so for that, we use some, fortunately, Strebel studied in great detail the trajectories of quadratic differentials. And from his results, you get this nice fact. So that's what happens at the poles.

**中译.** 只要参数 θ 是一般的，那么会发生的是，每条轨线至少有一端落在某个极点上。它最终会被吸引过去——粗略地说，当它离这些极点中的一个足够近时，它就会被吸引并落进去。所以，为了这一点，我们要用到一些……幸运的是，Strebel 已经非常详细地研究过二次微分的轨线。而从他的结果中，你就可以得到这个很好的事实。所以，这就是极点处发生的情形。

### [00:20:18–00:20:46] B0422-B0430

**EN (ASR draft).** On the other hand, you also have singularities at the zeroes of the quadratic differential. And at the simple zeroes, if you work out the local behavior around a simple zero, you find a singularity, which is just a three-pronged singularity. So I'll mark the simple zeroes always with this cross. And so let me assume for now, in fact, actually, I think throughout this talk, let me assume that the zeroes are only simple zeroes.

**中译.** 另一方面，在二次微分的零点处，你同样也会遇到奇点。而在单零点处，如果你计算出单零点附近的局部行为，你会得到一个奇点，它恰好是一个三叉奇点。所以，我总是用这个叉号来标记单零点。那么，让我目前先假定——事实上，实际上，我想在整个报告中都这样假定——零点全都是单零点。

### [00:20:46–00:21:14] B0431-B0440

**EN (ASR draft).** So for the generic quadratic differential, of simple zeros. And so then we have, for every simple zero, we have these three distinguished trajectories, the ones which go right into the zero. And so I'm going to focus in the construction. I'm going to tell you we actually essentially don't use the generic trajectories at all. We only use the trajectories that are coming out of the zeros. And so for every zero, we have these three things coming out.

**中译.** 所以，对于一般的二次微分，零点都是单零点。于是，对每个单零点，我们都有这三条特殊的轨线，也就是径直进入零点的那几条。所以在构造中，我要重点关注……我要告诉你们，我们实际上基本上完全不用一般的轨线。我们只用从零点出来的轨线。因此，对每个零点，都有这三样东西出来。

### [00:21:14–00:21:51] B0441-B0452

**EN (ASR draft).** The union of all those trajectories, I'll call that the spectral network. In this case, it also has another name. It's called the critical graph of the quadratic differential. So I'll write it w of phi 2 and theta. OK. And so for a generic value of theta, what happens? So we have these zeros. And each zero is emitting three trajectories. And each of those trajectories travels around the surface in some complicated way, and eventually ends up on one of the poles.

**中译.** 所有这些轨线的并集，我把它称为谱网络。在当前情形下，它还有另一个名字：叫作这个二次微分的临界图。所以我把它记作 W(φ₂, θ)。好。那么，当 θ 取一般值时，会发生什么呢？我们有这些零点，每个零点发出三条轨线。而其中每一条轨线都以某种复杂的方式在曲面上行进，最终落到其中一个极点上。

### [00:21:51–00:22:34] B0453-B0464

**EN (ASR draft).** So the picture you get is something like this. The surface gets divided up into these cells. So at least this is what happens for a generic value of the face. So now what we're going to want to understand is how does this thing vary as we vary the parameters, as we vary the quadratic differential and as we vary this phase parameter, which we're calling theta. So well, from the way it's constructed, it's reasonably clear that for a small variation of phi 2 and theta, this network is just going to change by an isotopy.

**中译.** 那么你得到的图景大致是这样的：曲面被划分成这些胞腔。至少，对于相位取一般值的情形，情况就是如此。那么现在，我们接下来想要理解的是：当我们改变参数，当我们改变二次微分，以及当我们改变这个我们称为 θ 的相位参数时，这个东西会如何变化。嗯，从它的构造方式来看，相当清楚的是，当 φ₂ 和 θ 发生微小变化时，这个网络只会发生同痕形变。

### [00:22:34–00:23:00] B0465-B0474

**EN (ASR draft).** But as we make a larger variation, we may reach some critical place where the topology of the network actually suddenly jumps. So let's see a picture of that. So this is kind of the simplest example of such a jump. So here I'm taking the curve to be cp1, and I'm taking my quadratic differential. So here's a quadratic differential which has a singularity at infinity, but nowhere else. And it has two zeros, one at plus 1 and one at minus 1.

**中译.** 但是，随着我们作更大的变动，我们可能会到达某个临界位置，在那里网络的拓扑实际上会突然跳变。那我们来看一张这方面的图。这算是这种跳变最简单的一个例子。这里我把曲线取为 CP^1，并取定我的二次微分。这个二次微分在无穷远处有一个奇点，除此之外别处没有奇点。它还有两个零点，一个在 +1，一个在 −1。

### [00:23:00–00:23:38] B0475-B0485

**EN (ASR draft).** And what you see is that as you vary this parameter theta, so now I'm showing you holding phi 2 fixed and just varying the parameter theta. As you vary that parameter, this picture, this critical graph, or spectral network, just varies by isotopy except at one critical moment. So here, there's one critical moment where right there, the topology suddenly changes. So we had two trajectories that were going out here. They suddenly jumped, and then we had two trajectories here instead.

**中译.** 大家看到的是，随着改变参数 θ——现在我演示的是保持 φ₂ 不变，只让参数 θ 变化——这幅图，也就是这个临界图，或者叫谱网络，除了在一个临界时刻之外，只是在作同痕形变。这里有一个临界时刻，就在那个地方，拓扑突然改变了。原先我们有两条轨线从这里向外延伸；它们突然跳变，然后这个位置就换成另外两条轨线了。

### [00:23:38–00:24:22] B0486-B0495

**EN (ASR draft).** And if you look at the moment where the jump happens, what you see is that the jump happens exactly at the moment when something non-generic happens. It's when you have a trajectory which comes out of one zero and goes just straight into the other zero. So that's a special trajectory which occurs just at this critical value of the phase. So what are these special trajectories? So I told you that for a generic value of the phase, every trajectory has at least one end on a pole.

**中译.** 如果观察跳变发生的那一刻，你会看到，跳变恰好发生在出现某种非一般情形的时刻。这个时候有一条轨线从一个零点出发，径直进入另一个零点。所以这是一条仅在这个临界相位值处才出现的特殊轨线。那么，这些特殊轨线是什么呢？我之前说过，对于一般的相位值，每条轨线至少有一端落在极点上。

### [00:24:22–00:24:49] B0496-B0506

**EN (ASR draft).** It might start at a 0, but it travels around the surface and eventually ends up on a pole. But that's only the generic statement. So for some special value of the phase, it might happen that you have a trajectory which has both ends on a 0. So I'm calling that a special trajectory. And those things come in two flavors. You could have either what we call a saddle connection, which is what we saw in the last picture, just one which begins at one zero and ends on another one.

**中译.** 它可能从一个零点出发，在曲面上绕行，最终落到一个极点上。但这只是一般情形下的说法。所以对于某些特殊的相位值，可能会出现一条两端都落在零点上的轨线。我就把这样的轨线称为特殊轨线。而这类轨线有两类。你可以有我们所说的鞍连接，也就是上一张图中看到的那一种：从某一个零点开始，到另一个零点结束。

### [00:24:49–00:25:35] B0507-B0519

**EN (ASR draft).** Or you could have a closed trajectory. So that's a trajectory which begins at a zero, travels around, and comes back to the same zero. So the moments when this critical graph suddenly jumps are exactly the moments when one of these special trajectories appears. OK, so now we can formulate a question. So let's consider the following question. Suppose I now fix my quadratic differential, and I allow this phase parameter to vary. Then you could ask, well, the sort of course question you could ask is, how many special trajectories will we see?

**中译.** 或者，你也可以有一条闭轨。闭轨就是从某个零点出发，绕行一圈，再回到同一个零点的轨线。因此，这个临界图突然跳变的时刻，恰好就是这些特殊轨线之一出现的时刻。好，现在我们可以提出一个问题了。我们来考虑下面这个问题。假设我现在固定我的二次微分，让这个相位参数变化。那么你可以问，嗯，你可以问的一类粗略的问题是：我们会看到多少条特殊轨线？

### [00:25:36–00:26:12] B0520-B0532

**EN (ASR draft).** So I vary theta just from 0 to pi. How many times will this picture jump? How many times will I see a special trajectory appear? OK. Well, OK. So let's start thinking about this question. So a first very preliminary comment about it is that these special trajectories, they can't occur too much. They can only occur at most at countably many phases. Well, why is that? It's because, as I'll explain in a second, they only have countably many possible topologies.

**中译.** 所以我就只让 θ 从 0 变到 π。这幅图会跳变多少次？我会看到特殊轨线出现多少次？好。嗯，好。那我们开始思考这个问题。对此，首先一个非常初步的评论是：这些特殊轨线不可能出现得太多。它们至多只能在可数多个相位上出现。嗯，这是为什么呢？这是因为，正如我马上要解释的，它们只有可数多种可能的拓扑。

### [00:26:13–00:26:42] B0533-B0544

**EN (ASR draft).** And the parameter theta where the thing occurs is actually determined by its topology. Well, in the following sense. What do you mean, position and the surface? I'm about to say what the apology means. But yeah, roughly it means exactly the position on the surface. But let me measure that a little more precisely. So we have this quadratic differential. Given a quadratic differential, in particular, there's a sort of canonical double cover of the curve attached to it.

**中译.** 而这些东西出现的参数 θ，实际上是由它的拓扑决定的。嗯，是下面这个意义下的。〔听众插话：您说的“在曲面上的位置”是什么意思？〕我马上就会解释这个“拓扑”指的是什么。不过，对，粗略地说，它指的恰好就是曲面上的位置。不过，让我把这个说法度量得更精确一些。我们有这样一个二次微分。特别地，给定一个二次微分，就有一个与它相联系的、曲线的某种典范二重覆盖。

### [00:26:42–00:27:09] B0545-B0554

**EN (ASR draft).** Namely, you just take the two square roots of the quadratic differential. So as you move around on the curve, phi 2 of z, you look at the square roots of phi 2 of z. Because the thing was a quadratic differential, its square roots are naturally valued in the cotangent bundle. And so this spectral cover is living inside the cotangent bundle of the curve. So there's a sort of obvious 2 to 1 projection that just forgets the square root.

**中译.** 也就是说，你只需取这个二次微分的两个平方根。当你在曲线上移动时，对 φ₂(z)，你考察的是 φ₂(z) 的平方根。因为这个东西是一个二次微分，它的平方根自然地取值于余切丛。因此，这个谱覆盖就位于曲线的余切丛之中。于是有一个挺明显的 2 对 1 投影，它所做的就是把平方根忘掉。

### [00:27:09–00:27:37] B0555-B0562

**EN (ASR draft).** And that covering is, of course, branched at the zeros of phi 2. Those are the places where the two square roots come together. So OK, so we have this branch covering, well, really over the complement of the poles. Never mind the poles for a second. The important thing is that this thing is branched at the zeros. So now, let's define our lattice gamma to be the first homology of the spectral curve.

**中译.** 当然，这个覆盖在 φ₂ 的零点处分歧。那些地方正是两个平方根汇合之处。好，我们有这样一个分歧覆盖——嗯，真正说来，是定义在极点补集上的分歧覆盖。先暂时不管极点。重要的是，这个东西在零点处分歧。现在，让我们把我们的格 Γ 定义为谱曲线的第一同调群。

### [00:27:37–00:27:59] B0563-B0572

**EN (ASR draft).** So before, in the abstract physics part of the talk, I defined some lattice which was going to be the lattice of charges, so the thing which kept track of the charges of all the particles in the theory. In this particular theory, the thing that keeps track of the charges is just the first homology of this spectral curve. And now in particular, each one of these special trajectories canonically can be lifted to a one cycle on the spectral cover.

**中译.** 之前，在报告比较抽象的物理部分里，我定义了一个格，它将成为电荷格，也就是用来记录理论中所有粒子的电荷的那个东西。在这个特定的理论中，记录电荷的东西正好就是这条谱曲线的第一同调群。而现在，特别地，这些特殊轨线中的每一条，都可以典范地提升为谱覆盖上的一个 1-闭链。

### [00:27:59–00:28:27] B0573-B0583

**EN (ASR draft).** So here's the picture of it for a saddle connection. So if I have a saddle connection here, it's something which exactly runs between two zeros, which are two branch points. So if I just take the union of its two lifts up to the cover, that becomes actually a closed path on the cover. And there's a way of even determining the orientation. So we get a corresponding homology class. So that homology class is what I'm going to say is measuring the topology of my special trajectory.

**中译.** 那么，这是鞍连接情形的图景。如果我这里有鞍连接，它就是恰好连接着两个零点的一段轨线，而这两个零点都是分歧点。所以，只要把它的两个提升到覆盖上的像并起来，那实际上就成为覆盖上的一条闭路。而且，甚至有一种方法可以确定它的定向。于是我们得到一个相应的同调类。所以我要说，正是这个同调类在度量我的特殊轨线的拓扑。

### [00:28:27–00:29:09] B0584-B0595

**EN (ASR draft).** OK. So then, OK, so to every one of these things I have an associated homology class, or what I'll call a charge. And now, OK, so now I come back to this question of at what phase will the thing appear? Well, once we have a homology class on the cover, we can define the most obvious thing to consider. We have a cover which is sitting inside of the cotangent bundle. The cotangent bundle has this tautological or Leville one form, and you could just take the integral of that one form around the one cycle.

**中译.** 好。那么，好，这些东西中的每一个都伴随有一个同调类，或者说，一个我要称之为“电荷”的东西。现在，好，我回到这个问题：这个东西会在什么相位出现？那么，一旦我们在覆盖上有了一个同调类，我们就可以定义最显然值得考虑的东西。我们有一个位于余切丛内部的覆盖。余切丛有这个重言 1-形式，或者叫 Liouville 1-形式，你完全可以沿着这个 1-闭链对这个 1-形式积分。

### [00:29:09–00:29:46] B0596-B0614

**EN (ASR draft).** Well, what is this one form? Concretely, when you evaluate it on the spectral cover, that one form literally is the square root of the quadratic differential. So for paths which lie on this spectral cover, you would think of this integral as being you're integrating the square root of the quadratic differential. Or said yet another way, you're integrating, you're looking at the variation of this coordinate, which I called W. And so in particular, if this gamma is not a random homology class, but if it comes as the charge of one of these special trajectories, when I lift that spectral trajectory up and compute this integral, what I get is guaranteed to be, It's not a random number, but rather, its phase is theta.

**中译.** 那么，这个 1-形式是什么呢？具体来说，当你在谱覆盖上对它求值时，这个 1-形式就是二次微分的平方根。所以对于位于这个谱覆盖上的路径，你会把这个积分理解为：你在积分二次微分的平方根。或者再换一种说法：你在积分——你是在看这个坐标的变化量，我把它叫作 W。所以特别地，如果这个 γ 不是一个随便的同调类，而是作为这些特殊轨线之一的电荷出现，那么当我把那条谱轨线提升上去并计算这个积分时，所得的结果保证是——它不是一个随机的数，而是它的相位为 θ。

### [00:29:51–00:30:01] B0615-B0616

**EN (ASR draft).** OK, so the periods for a special trajectory to occur in a particular phase, its period has to have

**中译.** 好，那么，一条特殊轨线要在某个特定相位出现，它的周期必须具有……

### [00:30:00–00:30:55] B180000-B185166

**EN (ASR draft).** It's period has to have exactly that phase. And now, since there's only countably many homology classes, this equation can be solved only for countably many phases. And also, if you know what charge you're looking for, then the corresponding phase is just determined. So we know where to look for a special trajectory with any particular topology. So now I can formulate, finally, what exactly are the sort of Donaldson-Thomas invariants or the BPS counting invariants in this particular problem. Namely, we're going to do the following thing. So we fix a particular quadratic differential, phi 2. And we fix a homology class in the spectral cover, call it gamma. And then we ask, well, we form what first looks like a of funny combination so we take the number of saddle connections which appear with that

**中译.** 它的周期必须恰好具有那个相位。而且，由于同调类只有可数多个，这个方程只能对可数多个相位有解。此外，如果你知道你要找的是什么电荷，那么相应的相位也就确定了。因此，对于任何特定的拓扑，我们都知道该到哪里去找相应的特殊轨线。所以现在，我终于可以表述：在这个特定问题里，所谓 Donaldson–Thomas 不变量——或者 BPS 计数不变量——究竟是什么。也就是说，我们要做下面这件事。我们固定一个特定的二次微分 φ₂。我们在谱覆盖中固定一个同调类，把它称为 γ。然后我们问，嗯，我们构造一个乍看之下有些奇怪的组合：我们取这些鞍连接的数量，它们出现时带有

### [00:30:55–00:31:40] B185534-B189878

**EN (ASR draft).** particular homology class um and then we subtract two times the number of closed loops uh um which occur actually i wrote closed loop pairs here that's because um as it turns out these these closed loops um where's the chalk um these closed loops when they occur they generally don't occur in isolation, so rather if you have one closed loop in your foliation then if you ask what are the neighboring leaves of the foliation like it turns out that they also have to be closed loops and so on until you reach a second branch point. So you get a picture like this.

**中译.** 某个特定的同调类。嗯，然后我们减去出现的闭轨数量的两倍……嗯，实际上我在这里写的是闭轨对，这是因为，嗯，结果发现，这些闭轨——嗯，粉笔在哪儿——这些闭轨一旦出现，通常不会孤立地出现。所以，更确切地说，如果你的叶状结构中有一条闭轨，然后你问，这个叶状结构的相邻叶是什么样的，结果会发现，它们也必须是闭轨，如此继续下去，直到到达第二个分歧点。于是你得到这样一幅图。

### [00:31:41–00:32:13] B190194-B193186

**EN (ASR draft).** In other words, they sweep out just an annulus. So in particular, you have these two closed loops on the boundary of the annulus. And I'm calling that a closed-loop pair. So this whole structure, when it occurs, we'll count that with this funny number. We'll count that as minus 2. OK. So we're counting these saddle connections in closed trajectories, but we're counting them in this very particular way. And these coefficients are really crucial.

**中译.** 换句话说，它们扫出的恰好就是一个环带。所以特别地，在环带的边界上有这两条闭轨。我把这个称为闭轨对。因此，当这个整体结构出现时，我们就用这个有趣的数来计数。我们把它计为 −2。好。所以，我们是在对鞍连接和闭轨计数，但采用这种非常特殊的方式。而这些系数确实至关重要。

### [00:32:13–00:32:39] B193340-B195856

**EN (ASR draft).** So for the whole wall-crossing story that I'm going to tell, It's essential that you count the things in exactly this way. OK. Excuse me. What do you call the number of saddle connections? The number of saddle connections. So literally, right at this critical phase. So we've got this gamma here. And so we take theta to be the argument of z gamma. And then you look at the foliation at exactly that moment.

**中译.** 因此，对于我接下来要讲的整个穿墙故事来说，你必须恰好以这种方式来计数这些东西，这一点至关重要。好。〔听众插话：不好意思。你把鞍连接的数目称作什么？〕就是鞍连接的数目。就是字面意义上，恰好在这个临界相位处。我们这里有这个 γ。于是我们取 θ 为 Z_γ 的辐角。然后你就在恰好那个时刻观察叶状结构。

### [00:32:41–00:33:15] B196128-B199384

**EN (ASR draft).** And so what you would, of course, usually expect is that you get either 0 or 1. And in every example I've ever actually looked at, you always get either 0 or 1. But in principle, so I asked the quadratic differential people whether it's possible to have more than 1 if you have a complicated enough surface. And they told me, yeah, they think there are examples. So where you have two things that occur simultaneously and they're actually in the same homology class.

**中译.** 所以，当然，你通常会预期得到的数目要么是 0，要么是 1。而在我实际看过的每一个例子里，你得到的始终是 0 或 1。但原则上，我曾问过研究二次微分的同行：如果曲面足够复杂，有没有可能得到多于 1 条？他们告诉我，是的，他们认为存在这样的例子。也就是说，有两条鞍连接同时出现，而且它们实际上处在同一个同调类里。

### [00:33:15–00:34:06] B199536-B204544

**EN (ASR draft).** so in that case if there are really two of them that occur simultaneously then I would count that as two but in general in every example I'll show you the number will always be just zero or one so you're free to think it's zero if there's none and one if there is one okay okay great so now these are our invariants so let's see an example so let's take again the curve to be just cp1 and now we're studying a quadratic differential with a slightly worse singularity in infinity, before I took z squared minus 1 now I'm taking z cubed minus z so it has three zeros in here, okay here's one bang, one saddle connection which connecting the leftmost two zeros

**中译.** 所以，在这种情形下，如果确实有两条同时出现，那么我会把它计为 2。但一般来说，在我将要给你们展示的每个例子中，这个数目总是 0 或者 1。所以，你尽可以把它想成：没有就是 0，有一条就是 1。好，好，很好。那么这些就是我们的不变量了。我们来看一个例子。我们再次把曲线取为 CP¹。现在我们研究的是一个在无穷远处奇点稍微更糟糕一些的二次微分：之前我取的是 z²−1，现在我取的是 z³−z。所以它在这里有三个零点。好，这里有一条——砰——一条鞍连接，它连接着最左边的两个零点。

### [00:34:06–00:34:46] B204690-B208410

**EN (ASR draft).** and then in a moment we're going to see a second saddle connection appear So in this case, as we vary this parameter theta from 0 to pi, we found just exactly two saddle connections. So I could call the lift of this cycle, say, gamma 1, and the lift of this other cycle, say, gamma 2. So those are two little loops on the spectral cover. And so our invariants are omega of gamma 1 equals 1, omega of gamma 2 equals 1.

**中译.** 然后过一会儿，我们就会看到第二条鞍连接出现。所以在这个例子里，当我们让参数 θ 从 0 变化到 π 时，我们恰好只发现两条鞍连接。所以我不妨把这个闭路的提升称为 γ₁，把另一个闭路的提升称为 γ₂。它们就是谱覆盖上的两个小回路。于是我们的不变量是 Ω(γ₁)=1，Ω(γ₂)=1。

### [00:34:46–00:35:09] B208619-B210540

**EN (ASR draft).** And in fact, if I vary theta from pi to 2 pi, I'll see the same picture again repeated. But then if you keep track of the orientations carefully, you get minus gamma 1 and minus gamma 2. So according to the definition of these invariants, we have omega of plus or minus gamma 1 equals 1, omega of plus or minus gamma 2 equals 1, and all the other invariants are just equal to 0.

**中译.** 而事实上，如果我让 θ 从 π 变化到 2π，我会再次看到同一幅图重复出现。不过，如果你仔细追踪定向，得到的就是 −γ₁ 和 −γ₂。所以按照这些不变量的定义，我们有 Ω(±γ₁)=1，Ω(±γ₂)=1，而所有其他的不变量都等于 0。

### [00:35:09–00:35:55] B210938-B215052

**EN (ASR draft).** OK, that's simple enough. OK, so now this is a very similar picture where I've changed my parameters just a little bit. So before I had z cubed minus z. Now we've changed the quadratic differential to be just z cubed minus 1. So we've moved a little bit in the parameter space of quadratic differentials. And now we see, instead of just two, we see three of these saddle connections. And there's a corresponding family of spectral curves.

**中译.** 好，这足够简单了。好，那么现在这是一幅非常相似的图，只是我把参数稍微改动了一点。之前我取的是 z³−z。现在我们把这个二次微分改成了 z³−1。所以我们在二次微分的参数空间里移动了一小段。而现在我们看到的不再只是两条，而是三条这样的鞍连接。并且相应地还有一族谱曲线。

### [00:35:55–00:36:23] B215544-B218269

**EN (ASR draft).** We vary the quadratic differential correspondingly. We vary the spectral curve. It moves in a family. And if you compare the homologies, so now we have this cycle here is the cycle that I used to call gamma 2. This one is the new one, which didn't occur before. That one has charged gamma 1 plus gamma 2. And then finally, there's this one, which has charged gamma 1. So after we've changed our parameters a little bit, now we have three of these saddle connections instead of two.

**中译.** 我们相应地改变二次微分。我们改变谱曲线。它在一个族中变动。而如果你比较同调类，那么现在这里的这个闭路，就是我过去称为 γ₂ 的那个闭路。这一个则是新出现的，之前没有出现过。那一条的电荷是 γ₁+γ₂。最后还有这一条，它的电荷是 γ₁。所以，我们把参数稍微改了一点之后，现在这样的鞍连接不再是两条，而是三条了。

### [00:36:24–00:37:03] B218448-B222017

**EN (ASR draft).** And so concretely, one of these invariants has jumped. The invariant which has jumped is this third one, omega gamma 1 plus gamma 2, which used to be 0, and now it's 1. So what did we just see? So as we deform the quadratic differential from this one into this one, this is what I just said, the invariant changed from 0 to 1. And so this is sort of the most basic example of this wall-crossing phenomenon.

**中译.** 所以具体来说，这些不变量中有一个发生了跃变。发生跃变的是第三个，也就是 Ω(γ₁+γ₂)：它以前是 0，现在是 1。那么我们刚才看到了什么？当我们把这个二次微分从这一个形变到那一个时，这正是我刚才所说的，这个不变量从 0 变成了 1。所以这可以说是这种穿墙现象最基本的一个例子。

### [00:37:03–00:37:38] B222352-B225390

**EN (ASR draft).** So our parameter space, and what's our parameter space? It's the space of meromorphic quadratic differentials with some fixed singular behavior. And on one side, we had this saddle connection. On the other side, we don't have it. Okay. Okay, now here's a slightly fancier example. So here, again, I'm taking the curve to be CP1, but now we're studying quadratic differentials which have singularities both at 0 and at infinity, a singularity of order 3 in both places.

**中译.** 那么我们的参数空间——我们的参数空间是什么呢？它是具有某种固定奇异行为的亚纯二次微分所构成的空间。在一边，我们有这条鞍连接。在另一边，我们没有它。好。好，现在来看一个稍微复杂一点的例子。这里我同样把曲线取为 CP¹，但现在我们研究的是在 0 和无穷远处都有奇点的二次微分，而且这两处的奇点都是 3 阶的。

### [00:37:38–00:38:14] B225832-B229200

**EN (ASR draft).** And so I represent it as a cylinder. So 0 and infinity play kind of symmetrical roles. So here in this picture, once again, there are two saddle connections as theta varies from 0 to pi. And fortunately, they occur at the very beginning and very end of this animation. So here are the two branch points. And here at this moment, you see two trajectories coming together, bang, right there. The second one will be at the end.

**中译.** 所以我把它表示成一个柱面。于是 0 和无穷远扮演着某种对称的角色。因此在这幅图里，当 θ 从 0 变化到 π 时，同样有两条鞍连接。幸运的是，它们恰好分别出现在这段动画的最开头和最末尾。这里是两个分歧点。而在这里的这一刻，你可以看到两条轨线汇合到一起——砰——就在那里。第二条会在末尾出现。

### [00:38:14–00:38:45] B229436-B232404

**EN (ASR draft).** So just trajectories which are going around the cylinder in both directions, one that goes around this way and one that goes around the other way. And so correspondingly, here we have just two invariants, two non-zero invariants. they're equal to 1, all the rest are equal to 0. But now suppose I deform that one. So now I'm, again, on the same parameter space. I've just deformed this quadratic differential just by adding a constant term.

**中译.** 所以只有绕圆柱沿两个方向环绕的轨道：一条这样绕，另一条朝相反方向绕。相应地，这里我们只有两个不变量，两个非零不变量。它们等于 1，其余的都等于 0。但现在假设我对那个二次微分作一个形变。所以现在我又处在同一个参数空间中。我只是通过加上一个常数项，把这个二次微分作了形变。

### [00:38:48–00:39:23] B232884-B235856

**EN (ASR draft).** And after making that deformation, well, maybe you already saw it. So the picture has become much, much more complicated. So now, as I vary the phase, I encounter actually infinitely many saddle connections, infinitely many saddle connections which are winding more and more times around this cylinder. So let's see it again. So here's the first one, the second one, the third one, and so on. There's an infinite tower of them winding more and more times.

**中译.** 作完这个形变之后，嗯，也许你们已经看到了。图像变得复杂得多得多了。现在，当我改变相位时，我实际上会遇到无穷多条鞍连接，无穷多条绕这个圆柱越来越多圈的鞍连接。我们再来看一遍。这是第一条，第二条，第三条，依此类推。它们构成一座无穷的塔，绕的圈数越来越多。

### [00:39:23–00:39:57] B236382-B239676

**EN (ASR draft).** And then right at the very middle of that picture, there's a critical moment where you actually have closed trajectories, where there's a trajectory that just begins at, say, this zero, winds around the cylinder, and comes back to the same zero, and similarly down here. So right at that moment, right at that moment, we have these closed trajectories, and so correspondingly here, the invariants have become seemingly much, much more complicated. So here, we have this infinite collection of non-zero invariants. So for any value of n, this is equal to 1 corresponding to the saddle connection.

**中译.** 而就在那幅图的正中间，有一个临界时刻，在那里你实际上有闭轨：有一条轨道，比如说从这个零点出发，绕圆柱转，然后回到同一个零点；下面这里也类似。所以就在那个时刻，就在那个时刻，我们有了这些闭轨。相应地，这里的不变量看起来变得复杂得多得多了。所以在这里，我们有这一族无穷多个非零不变量。因此对任意 n 值，这个量等于 1，对应着那条鞍连接。

### [00:39:58–00:40:40] B239871-B242676

**EN (ASR draft).** And then we have also this one critical moment where we had the closed trajectories. And so there's one omega, which actually equals minus 2, according to this definition that I wrote down. And again, all the others are equal to 0. So OK, so here we had just two non-zero invariants. Here we had this infinite collection of non-zero invariants. OK. So now, the sort of amazing thing, for us it was amazing, at least when we first learned about it, is that these wall-crossing phenomena that we just observed are completely determined by this single kind of universal formula, which was written down.

**中译.** 然后我们还有这一个临界时刻，在那里有闭轨。于是有一个 Ω，按照我写下的那个定义，它实际上等于 −2。同样，所有其他的 Ω 都等于 0。那么，好，这里我们只有两个非零不变量。这里我们有这一族无穷多个非零不变量。好。那么现在，有点奇妙的是——对我们来说这确实很奇妙，至少在我们刚了解到它的时候——我们刚才观察到的这些穿墙现象，完全由这一种被写下来的普适公式所决定。

### [00:40:40–00:41:24] B244084-B248167

**EN (ASR draft).** I mean, in the form that I'm going to describe it, it was written down by Kinsevich-Soybelman. I think an analogous thing was written down also by Joyce and Song. so the claim is that just knowing the spectrum of trajectories on one side, in other words, just knowing about these two trajectories here using this wall crossing formula we can actually determine what will be this complicated infinite spectrum of trajectories on the other side so let me now tell you how this formula works and to formulate this formula, you need an ingredient which at first looks kind of strange So, so far I've been talking about quadratic differentials, and now we're going to introduce something which, at first, seems to have nothing to do with the quadratic differentials.

**中译.** 我的意思是，按我要描述的形式，它是 Kontsevich–Soibelman 写下的。我想 Joyce 和 Song 也写下了类似的东西。其主张是：只要知道一侧的轨道谱——换句话说，只要知道这里这两条轨道——利用这个穿墙公式，我们实际上就能确定另一侧那复杂的无穷轨道谱会是什么。所以现在我来告诉你们这个公式如何运作。而为了表述这个公式，你需要一样乍看起来有点奇怪的东西。到目前为止，我一直在谈论二次微分，而现在我们要引入某个乍一看似乎与二次微分毫无关系的东西。

### [00:41:26–00:41:50] B248692-B250948

**EN (ASR draft).** So let's consider just a torus. So this is just c-star to the n, but I'll write it as the hom from the lattice gamma into c-star. So this is a torus who's sort of... Yeah, what is your gamma here? Oh, gamma was this lattice. It was the first homology of the spectral curve. So another way of thinking of this is that it's representations of pi of, well, okay, I'll come to it later.

**中译.** 那么我们就只考虑一个环面。这只是 (ℂ^*)^n，不过我会把它写成从格 Γ 到 ℂ^* 的同态。所以这是一个环面，它有点……对，你这里的 Γ 是什么？哦，Γ 就是这个格。它是谱曲线的第一同调。所以另一种理解方式是，把它看成 π₁ 的表示。嗯，好吧，这个我稍后再讲。

### [00:41:50–00:42:37] B251080-B255544

**EN (ASR draft).** Gamma is the first homology of the spectral curve. So this torus, it's C-star to the n, but the way we present it here, it's sort of canonical coordinate functions are labeled by choices of gamma. So for every gamma, we get a kind of Fourier mode along this torus, a C-star valued function. You just get by evaluation. Okay, so we're supposed to think about this torus. and now Kinsevich and Soibleman invite you to consider a certain automorphism of this torus so to give you the automorphism I just have to tell you what happens to the coordinates of the torus so for each gamma we'll define this automorphism, call it k-gamma and the way this automorphism acts, it takes a coordinate well let me call it x-gamma prime

**中译.** Γ 是谱曲线的第一同调。那么这个环面，它是 (ℂ^*)^n；不过按我们这里呈现它的方式，它的那些典范坐标函数是由 γ 的选取来标记的。因此对每个 γ，我们得到一个沿这个环面的傅里叶模，一个 ℂ^* 值函数。你只需通过求值就能得到它。好，所以我们应该考虑这个环面。现在，Kontsevich–Soibelman 邀请你考虑这个环面的某个自同构。为了把这个自同构告诉你们，我只需要告诉你们环面的坐标会发生什么。所以对每个 γ，我们定义一个自同构，称为 K_γ。这个自同构的作用方式是：它取一个坐标——嗯，让我把它叫作 x_{γ′}。

### [00:42:37–00:43:26] B255738-B259846

**EN (ASR draft).** it maps the coordinate x-gamma prime to again x-gamma prime but multiplied by some factor the sigma of gamma is a kind of tricky sign that enters into this story so it would be better if we ignore it for now just imagine that no no we're not using the group structure no that's right this is a very non-linear automorphism so it's an automorphism of the torus just considered as a complex you know oh automorphism no no not an automorphism of the group no no that's right a birational map of the torus to itself just given just given by this formula so here the Sigma of Gamma is some tricky sign and this pairing here is just the intersection pairing on the homology of the of the torus okay so so

**中译.** 它把坐标 x_{γ′} 映到 x_{γ′}，但要乘上某个因子。σ(γ) 是一个有点棘手的符号，会进入这个故事。所以最好暂时忽略它，就当……不，不，我们并没有使用群结构。对，没错，这是一个非常非线性的自同构，所以它是把环面只当作一个复流形来看时的自同构。你知道……哦，自同构——不，不，不是群的自同构，不，不，对，没错，是环面到自身的一个双有理映射，就是由这个公式给出的，就是由这个公式给出的。这里 σ(γ) 是某个有点棘手的符号，而这个配对就是环面的同调上的相交配对。好，那么……

### [00:43:26–00:43:58] B260602-B263710

**EN (ASR draft).** can save it and so I will then say consider that automorphism okay and now what do we do okay so So now we're going to draw a picture. So each curve on this picture corresponds to one of the saddle connections or closed trajectories that I showed you in the pictures before. So concretely, so here is the axis where we're varying the quadratic differential. So let me use b for the space of these quadratic differentials, the parameter space.

**中译.** 〔听不清〕，那么我就说：考虑那个自同构，好吧。现在我们要做什么呢？好，那么现在我们要画一幅图。这幅图上的每条曲线，都对应于我之前在图片里给你们展示过的某条鞍连接或闭轨。具体地说，这里是坐标轴，我们沿着它来改变二次微分。让我用 B 来表示这些二次微分的空间，也就是参数空间。

### [00:43:58–00:44:24] B263838-B265996

**EN (ASR draft).** And theta, well, theta is the parameter theta that we had before. And then for some quadratic differential, We have a saddle connection that appears at some particular theta. Then I put a dot here. So that's what this picture is. It's all phi 2's and the phases at which the saddle connections or closed trajectories occur. So I just plot the ones for which omega is not equal to 0. So just the ones for which you actually have one of these things.

**中译.** 至于 θ，嗯，θ 就是我们之前有过的那个参数 θ。然后对某个二次微分，我们有一条鞍连接在某个特定的 θ 出现。于是我在这个位置画一个点。这幅图就是这样来的：图上标出的就是各种 φ₂，以及鞍连接或闭轨出现时的相位。所以我只画出那些 Ω 不等于 0 的，也就是那些你确实有这类东西的。

### [00:44:24–00:44:57] B266462-B269298

**EN (ASR draft).** And now the fact that these lines are kind of branching like this reflects exactly this phenomenon of wall crossing. So the moment when you reach the wall is actually, well, it's a consequence of this formula, or you can also see it directly. The places where you reach the walls are exactly the moments when the phases of two objects become aligned. So here we have two objects. So these could be the guys with charge gamma 1 and gamma 2.

**中译.** 而现在，这些线像这样分叉，恰好反映了穿墙这一现象。所以你碰到墙的那一刻实际上——嗯，这是这个公式的一个推论，或者你也可以直接看出来——你碰到墙的地方，恰好就是两个对象的相位变得对齐的时刻。这里我们有两个对象；它们可以是荷为 γ₁ 和 γ₂ 的那两个对象。

### [00:44:57–00:45:23] B269754-B272008

**EN (ASR draft).** And on the other side of the wall, I have gamma 1, Gamma 2, and also a new one has been born with charge, say, gamma 1 plus gamma 2. So this picture typically looks something like this. OK, so Katsevich and Soibleman tell us to draw this picture. And now the wall crossing formula says now to do the following thing. So look at this picture and consider just any closed path on the picture, any contractible closed path.

**中译.** 而在墙的另一侧，我有 γ₁、γ₂，而且还诞生了一个新的对象，其荷比如说为 γ₁+γ₂。所以这幅图通常看起来是这样的。好，Kontsevich–Soibelman 告诉我们要画这幅图。现在，穿墙公式说要这样做：看着这幅图，考虑图上任意一条闭合路径，任意一条可缩的闭合路径。

### [00:45:23–00:45:52] B272392-B274932

**EN (ASR draft).** And then as you go around this path, And every time you cross one of these walls, in other words, every time you meet one of the saddle connections or closed trajectories, you take a factor of this automorphism, k gamma, raised to the power omega of gamma, or more exactly, plus omega of gamma if you're going up, and minus omega of gamma if you're going down. So for example, on this path, here I would have a k gamma.

**中译.** 然后，当你沿着这条路径绕行时，每次你穿过其中一堵墙——换句话说，每次你遇到其中一条鞍连接或闭轨——你就取这个自同构的一个因子 K_γ 的 Ω(γ) 次幂；更确切地说，如果你是向上走，就是 +Ω(γ) 次幂，如果你是向下走，就是 −Ω(γ) 次幂。所以举例来说，在这条路径上，这里我会有一个 K_γ。

### [00:45:52–00:46:16] B275212-B277392

**EN (ASR draft).** OK, what is k? What is object in this k? So k gamma was the automorphism that we considered just a moment ago. Sorry, the birational transformation. So what we're building up is some very complicated looking transformation of the torus into itself. These are noncommuting, and so we have to take the product in a particular order, indeed. And so the order we take is just the order going around the path. So start somewhere, go around the path.

**中译.** 好，K 是什么？这个 K 里的对象是什么？那么 K_γ 就是我们刚才考虑的那个自同构。抱歉，是那个双有理变换。所以我们正在构造的，是环面到自身的一个看起来非常复杂的变换。这些变换彼此不可交换，因此我们确实必须按某个特定的顺序取乘积。而我们取乘积的顺序，就是沿着路径绕行的顺序。所以，从某处出发，沿着这条路径走一圈。

### [00:46:16–00:46:36] B277624-B279512

**EN (ASR draft).** Here you have a transformation. It's on the same equation, but in the order. That's right. Well, OK. For a minute, just imagine that the path begins somewhere and ends somewhere. I mean, it depends where you start. Well, as it turns out, it'll turn out that it doesn't depend. But the equation for this one doesn't depend on the base. It depends on the base fluid. It doesn't depend. It's equations. It's a kind of .

**中译.** 这里有一个变换。它〔听不清〕同一个方程，但〔听不清〕次序。对。好吧。先暂时想象这条路径从某处开始，到某处结束。我是说，这取决于你从哪里开始。嗯，结果会表明，它并不依赖〔起点〕。不过，这一项的方程并不依赖于基点。基点？不依赖。这是一个方程。这是某种……〔听不清〕。

### [00:46:36–00:47:10] B279616-B281712

**EN (ASR draft).** It's just a way of checking it. No, no. It's equation doesn't depend on . Right. OK, so for a minute, let's just suppose that the path begins somewhere and ends somewhere. And so we go around this path, and we multiply together these transformations of the torus. And now what the wall crossing formula says is that whenever you do this, for any contractible path whatsoever, when you come around back to the star, this is not a path on the curve.

**中译.** 这只是一个检验它的方法。不，不。它的方程并不依赖于基点。对。好，那么先暂时假设这条路径从某处开始，到某处结束。于是我们沿着这条路径走一圈，把这些环面变换乘在一起。而穿墙公式说的是：无论你取哪一条可缩路径来这样做，当你绕回起点时，这并不是曲线上的路径。

### [00:47:11–00:47:49] B283138-B286668

**EN (ASR draft).** This is not a path on the curve. This is a path in the parameter space of quadratic differentials and crossed with a circle. but you're not allowed to hit the point where the I'm not allowed to go right through this point well I mean in a sense the formula will say that you are allowed to do that but a priori let's not allow that because exactly at that moment these omega of gammas maybe are not quite well defined so let's avoid that singular situation I won't go straight through here so then what the wall crossing formula says is that whenever you do this you multiply together all these transformations of the torus and what you get when you come around the loop is

**中译.** 这不是曲线上的路径。这是二次微分的参数空间与圆周的乘积中的路径。但你不能碰到那个……〔听不清〕的点。我不能直接穿过这个点吗？嗯，我是说，在某种意义上，公式会说明你是可以那样做的；但先验地，我们最好不要允许这样做，因为恰好在那一刻，这些 Ω(γ) 也许还没有完全定义好。所以我们要避开那个奇异情形。我不会径直穿过这里。那么，穿墙公式说的是：每当你这样做时，你把所有这些环面变换乘在一起，而当你绕回路一周时，得到的结果是：

### [00:47:49–00:48:16] B286900-B289560

**EN (ASR draft).** you should actually get the trivial. But isn't it true if you put a contractible curve, this thing will depend on the homotopy class? Yes, then there's... But so this is better for me, just from the fundamental group somewhere, right? Yeah, I mean, let me formulate it for now, only for contractible. So, okay, so... It's a homotopy, right? If you form it locally, you know it happens locally, probably. Yeah, it's a little bit divergent.

**中译.** 你实际上应当得到平凡〔变换〕。但难道不是这样吗：如果它不是可缩曲线，这个东西就会依赖于同伦类？是的，那么就有……不过这样对我来说更好，就是从某个基本群出发，对吧？对，我是说，我暂时只对可缩的情形来表述它。那么，好吧，那么……这是一个同伦，对吧？如果你局部地形变它，你知道，这大概是局部发生的。是的，它有点发散。

### [00:48:17–00:49:03] B289728-B293738

**EN (ASR draft).** Yeah. Typical thirds will be divergent. So, okay, so here's at least a formula. It's not clear yet why this is a wall-crossing formula, but here's a condition which you could put. It's not a condition. It's a fact. It follows from the previous definition. Yes. Here's a formula, which indeed follows from the previous definitions, but in a very non-obvious way. so okay so let's see why is this why is this actually a wall crossing formula so it's a wall crossing formula because suppose i take my path p to be actually a kind of rectangular path like this so here i'm focusing on one particular sort of wall crossing event where i have some some non-zero invariance on one side and some other non-zero invariance on the

**中译.** 是的。典型的项会发散。那么，好吧，至少这里有一个公式。目前还不清楚为什么这是一个穿墙公式，但这里有一个你可以提出的条件。不，这不是条件，而是事实。它由先前的定义推出。对。这里有一个公式，它确实由先前的定义推出，但方式非常不显然。那么，好吧，让我们看看为什么——为什么这实际上是一个穿墙公式。它是穿墙公式，是因为：假设我把路径 p 取成实际上是这样一条矩形路径，那么我在这里关注某一类特定的穿墙事件，其中一侧有某个非零不变量，而另一侧有另一个非零不变量。

### [00:49:03–00:49:37] B294342-B297468

**EN (ASR draft).** other side so suppose i go around this path um i don't cross anything here here i cross some non-zero invariance at the quadratic differential phi 2. Now I go around this path, and here I cross some lines corresponding to the non-zero invariance at the quadratic differential phi 2 prime, different from phi 2. So what the wall-crossing formula says in this case is that the composite transformation that I meet by crossing these guys should be just equal to the composite transformation that I meet by crossing these guys.

**中译.** 那么假设我沿着这条路径走一圈。嗯，我在这里什么也没有穿过；在这里，我在二次微分 φ₂ 处穿过某个非零不变量。现在我再沿着这条路径走，在这里穿过若干条线，它们对应于二次微分 φ₂′ 处的非零不变量，而 φ₂′ 不同于 φ₂。因此，穿墙公式在这个情形下说的是：我穿过这些对象所遇到的复合变换，应当恰好等于我穿过这些对象所遇到的复合变换。

### [00:49:37–00:50:00] B297722-B299902

**EN (ASR draft).** Because in going around this path, I'm going to meet the transformation here, times, if I keep track of the orientation, the inverse of the transformation that I got here. So in other words, if I define a product, if I define the product just going from theta 1 to theta 2, sorry, here I called them theta and theta prime, if I take the product of the transformations that I meet here, it should be equal to the product of the transformations that I meet on this side.

**中译.** 因为在绕这条路径时，我会遇到这里的变换，再乘以——如果我把定向记清楚的话——我在这里得到的变换的逆。换句话说，如果我来定义一个乘积，如果我只取从 θ₁ 到 θ₂ 的乘积——抱歉，这里我把它们叫作 θ 和 θ′——那么，把我在这一侧遇到的变换乘起来，应当等于我在这一侧遇到的变换的乘积。

### [00:50:00–00:50:42] B300032-B304126

**EN (ASR draft).** So the wall-crossing formula just says that these two are literally equal. And now the miracle about this is that this formula, this condition, is actually strong enough to determine all of the omegas on this side in terms of the omegas on this side. So in that sense, this thing is a wall-crossing formula. By the way, you might ask, why does it not simply determine them to be equal? Why doesn't this formula just say that the omegas on this side are equal to the omegas on that side?

**中译.** 所以穿墙公式说的就是这两个东西字面相等。而这里的奇迹在于，这个公式——这个条件——实际上强到足以用一侧的 Ω(γ) 来确定另一侧的全部 Ω(γ)。所以在这个意义上，这个东西就是一个穿墙公式。顺便问一下，你可能会问：为什么它不干脆断定它们相等？为什么这个公式不就直接说，这一侧的 Ω(γ) 等于那一侧的 Ω(γ) 呢？

### [00:50:43–00:51:04] B304300-B306252

**EN (ASR draft).** And the reason is exactly that the product that I take on this side is occurring in a different order from the product that I'm taking on this side. So here, for example, if this is gamma 1 and this is gamma 2, here I would be taking gamma 1 before gamma 2. Here, I'm taking gamma 2 first, then gamma 1. And to compensate the fact that they don't commute, I have to insert some new things in the middle to make those two products be equal.

**中译.** 原因恰恰在于：我在这一侧取的乘积，其次序与我在那一侧取的乘积不同。举例来说，如果这是 γ₁，这是 γ₂，那么在这一侧，我会先取 γ₁，再取 γ₂；而在那一侧，我先取 γ₂，再取 γ₁。为了补偿它们不对易这一事实，我必须在中间插入一些新的东西，使这两个乘积相等。

### [00:51:04–00:51:36] B306420-B309142

**EN (ASR draft).** yeah it is that's right it is a kind of zero curvature condition for some for some connection but let me not try to formulate it now um uh okay so so um uh so now let me say so um these two wall crossing phenomena that we've that we already observed are really just governed by instances of exactly this formula so So first, suppose I have two charges whose intersection product is just one.

**中译.** 是的，是这样，没错。它是某种联络的零曲率条件，不过我现在先不打算把它表述出来。嗯，呃，好吧，那么……那么，呃，让我说，嗯，我们已经观察到的这两种穿墙现象，实际上恰好受这个公式的各个实例支配。那么首先，假设我有两个电荷，它们的相交积正好是 1。

### [00:51:37–00:52:07] B309724-B312738

**EN (ASR draft).** That was what happened in the first example. Andy, why don't you want to answer that question? I mean, is not this a flat connection that you study in a kitchen? No, no, no. It's a different subject. No, this is not a connection over the curve, exactly. This is a connection which lives over the parameter space of quadratic differentials. And so, no, it's something a little bit, it's a little bit trickier. But formally, it is a connection with the structure group, the automorphous group of returns.

**中译.** 那正是第一个例子中发生的情况。安迪，你为什么不愿意回答那个问题呢？我的意思是，这不就是你在〔听不清〕研究的那种平坦联络吗？不，不，不。这是另一门学科。不，确切地说，这并不是曲线上的联络。这是一个定义在二次微分参数空间之上的联络。所以，不，它有点、稍微棘手一些。但形式上，它确实是一个联络，其结构群是环面的自同构群。

### [00:52:07–00:52:40] B312790-B315642

**EN (ASR draft).** That's right. We have formally, it is a connection. That's right. So there is such a connection in the story, but. It's formally just that. Yeah. Okay, so, but I'm trying to say something sort of much simpler. So suppose, for example, that I have just two charges whose intersection product is 1. So then if I look at these two automorphisms, I look at their composition, just k gamma 1, k gamma 2. So that's what I'll have on one side of a wall.

**中译.** 对。形式上，它是一个联络。对。所以这个故事里确实存在这样一个联络，不过……形式上仅此而已。对。好吧，不过我想说的是一种简单得多的东西。那么举例来说，假设我只有两个电荷，它们的相交积是 1。于是我来看这两个自同构，我来考察它们的复合，也就是 K_{γ₁}K_{γ₂}。这就是我在墙的一侧会得到的东西。

### [00:52:40–00:53:06] B316080-B318518

**EN (ASR draft).** And then I look at a wall where the central charge at z gamma 1 becomes aligned with z gamma 2. On the other side of the wall, I'll meet these things in the opposite order. I'll meet k gamma 2 first, k gamma 1 last. And then k gamma 1 and k gamma 2 don't commute. But in order to fix up that non-commutation, you just have to insert one more transformation, k gamma 1 plus gamma 2.

**中译.** 接着，我考察一堵墙，在这堵墙上，中心荷 Z_{γ₁} 与 Z_{γ₂} 变得对齐。在这堵墙的另一侧，我会以相反的次序遇到这些东西：我会先遇到 K_{γ₂}，最后遇到 K_{γ₁}。而 K_{γ₁} 和 K_{γ₂} 不对易。但为了修正这种不对易，你只需再插入一个变换，即 K_{γ₁+γ₂}。

### [00:53:07–00:53:31] B318738-B320814

**EN (ASR draft).** So this is an identity. Once you know it, you can easily check it by hand just with the definitions of these transformations. And so what it says is exactly that if I have two saddle connections on one side of a wall, whose inner product is one, then on the other side of the wall I'll have exactly three saddle connections, the two original ones and one more. And that's exactly what we saw in this example that I showed you.

**中译.** 所以这是一个恒等式。一旦知道了它，你只需利用这些变换的定义，就能很容易地手工验证它。因此，它所表达的意思正是：如果我在墙的一侧有两个鞍连接，它们的相交积为 1，那么在墙的另一侧，我将恰好有三个鞍连接：原来的两个，再加上一个。这正是我给大家展示的这个例子中所看到的情况。

### [00:53:31–00:54:07] B321174-B324356

**EN (ASR draft).** I'm not seeing intuitively why it has to be in the middle and not one of the sides. Oh, because, so you have a linear map, so you have, sorry. so you know the ordering is controlled by the phases of these z gammas right so you have a linear map z from gamma to c and so i'm just saying the ordering just comes from the fact that if z gamma 1 is say here and z gamma 2 is say here then because it's linear z gamma 1 plus gamma 2 will be sitting, say, here.

**中译.** 〔听众：我直观上不明白，为什么它必须在中间，而不是在两侧中的某一侧。〕哦，因为……你有一个线性映射，所以你有，抱歉。你知道，顺序是由这些 Z_γ 的相位控制的，对吧？你有一个从 Γ 到 ℂ 的线性映射 Z，所以我只是在说，顺序来自这样一个事实：如果 Z_{γ1} 比如说在这儿，Z_{γ2} 比如说在这儿，那么由于是线性的，Z_{γ1+γ2} 就会位于，比如说，这儿。

### [00:54:08–00:54:28] B324806-B326690

**EN (ASR draft).** And so the ordering is controlled by the phase of Z gamma. So you see the phases come in this particular order. Gamma 1 plus gamma 2 always comes between gamma 1 and gamma 2. So that's all that's going on here. And that's what controls the ordering of all of these products. No, but phase is circular. What do you mean between and a circle? Sorry? Phase is circle. There is no between there.

**中译.** 所以顺序是由 Z_γ 的相位控制的。于是你看到，这些相位按照这个特定的次序排列。γ1+γ2 总是处在 γ1 与 γ2 之间。这里发生的全部就是这些。正是这一点控制着所有这些乘积的顺序。〔听众：不对，但相位是在圆周上的。〕在圆周上，你说的“之间”是什么意思？〔听众：什么？〕〔听众：相位是一个圆。那里没有“之间”。〕

### [00:54:28–00:54:50] B326838-B328820

**EN (ASR draft).** Well, there's no between. But here, when I drew this path, that path kind of breaks the symmetry of the circle. That's a small interval. Yeah, I mean, you're just looking at a little interval where you're taking this contractible path. So on that little interval, there's a definite ordering. And the ordering is, as I said. Yeah? If you don't know in advance that you have to find this on the next page, please.

**中译.** 嗯，圆周上确实没有“之间”。但这里，当我画这条路径时，那条路径在某种程度上打破了圆的对称性。那是一个小区间。对，我是说，你只是在看一个很小的区间，在其中你取的是这条可缩路径。所以在这个小区间上，有一个确定的顺序。而这个顺序就是我说过的那样。是吧？〔听众：如果你事先并不知道必须要在右边找到这个，请问〔听不清〕。〕

### [00:54:50–00:55:21] B329084-B331634

**EN (ASR draft).** If you don't know what to have in the right-hand side, can you deduce it? Right, so that's the amazing thing, is that, yes, you can deduce it. Yeah? So it's indeed uniquely determined by this formula. And here's a more complicated example of the same thing. Suppose I have, again, two invariants which are equal to 1. So here, this is k gamma to the power 1, k gamma 2 to the power 1.

**中译.** 〔听众：如果你不知道右边应该有什么，能把它推导出来吗？〕对，所以奇妙的地方就在于：是的，你可以把它推导出来。是吧？所以它确实是由这个公式唯一确定的。这里还有一个同类但更复杂的例子。再次假设我有两个等于 1 的不变量。所以这里，这一项是 K_{γ1} 的 1 次方，这一项是 K_{γ2} 的 1 次方。

### [00:55:21–00:55:54] B332134-B335124

**EN (ASR draft).** And the only thing you change is that the intersection between the two charges should be 2 instead of 1. And in that case, you try to do the same thing. You take this product, and you try to rewrite it as a product of things in the opposite order. You find, again, that it can be done, but the formula that you have to write is somehow much more complicated. It now has infinitely many of these transformations, an infinite tower of them in x by n, another infinite tower multiplied in the opposite order.

**中译.** 而你唯一改变的是，这两个荷之间的相交积应为 2，而不是 1。在这种情况下，你尝试做同样的事情。你取这个乘积，然后试着把它改写成按相反顺序排列的那些东西的乘积。你再次发现这是可以做到的，但你必须写出的公式在某种程度上要复杂得多。它现在有无限多个这样的变换：一座以 n 为指标的无限塔，以及另一座按相反顺序相乘的无限塔。

### [00:55:54–00:56:25] B335452-B338350

**EN (ASR draft).** And then in the middle, you have to put one. So all these occurred with the exponent 1. And then in the middle, you have to put one special thing, which occurs with the exponent of minus 2. So this formula is exactly governing what happened in our second example, where we had, on one side, just two saddle connections. On the other side, we had this infinite tower of saddle connections plus one annulus of closed trajectories, which we counted with this vector minus 2.

**中译.** 然后在中间，你必须放进去一个。所以所有这些的指数都是 1。接着，在中间你还必须放一个特殊的东西，它以 −2 为指数出现。因此，这个公式恰好支配了我们第二个例子中发生的情况：在一边，我们只有两条鞍连接；在另一边，我们有这座由鞍连接构成的无限塔，再加上一个由闭轨构成的环带，我们把它计为 −2。

### [00:56:25–00:57:03] B338536-B342220

**EN (ASR draft).** so okay and the claim is that in fact this is completely general it doesn't just happen in these two examples but it happens in every example so everything was hidden in that formula what is k right in that definition of k there has to be some deep thought that we can understand and you can tell us the definition is given then suppose I know nothing but the definition. I come, I multiply left-hand side, and I have to know why I will have this thing on the right-hand side.

**中译.** 好。而这里的论断是，实际上这完全是普遍成立的。它不只是发生在这两个例子里，而是发生在每一个例子里。所以一切都藏在那条公式里。K 是什么，对吧？在 K 的那个定义里，必定有某种我们可以理解的深刻思想。〔听众：那你能告诉我们吗？定义已经给出了。那么假设除了定义以外我一无所知。我来把左边乘起来，我得知道为什么右边会有这个东西。〕

### [00:57:03–00:57:25] B342344-B344438

**EN (ASR draft).** The transformation includes this there. So how do you know? You mean, how did we know to make this particular definition of... I mean, there was a question before, for example. On the right-hand side, you have gamma 2, gamma 1 plus gamma 2, and gamma 1. So writing left-hand side with that homology, you already know that right-hand side will be like that. That's right. it follows from the definition. So how do I feel it?

**中译.** 〔听众：这个变换本身在那里已经包含了这一项。那你怎么知道？〕你的意思是，我们怎么知道要作出这个特定的定义……〔听众：我是说，比如之前就有过一个问题。在右边，你有 γ2、γ1+γ2 和 γ1。所以把左边用那个同调类写出来，你就已经知道右边会是那样了。〕对，这是从定义推出来的。〔听众：那我该怎么直观地感受它呢？〕

### [00:57:25–00:58:10] B344590-B348966

**EN (ASR draft).** Why? And on the second example, you have gamma over gamma equals two. You already know that right-hand side will be like that. Well, okay. Oh, so how does one know, you mean how does one derive this formula? Just as a purely algebraic question, how do you derive this formula? Feel it somehow. How do you feel it? Yeah, I don't know. so these formulas I mean maybe I should say you can you can check these formulas on a computer so if you want to determine this formula up to any finite order just as a purely algebraic question how to find the thing on the right side from the thing on the left side but this infinite formula says it's not but this

**中译.** 〔听众：为什么？而且在第二个例子里，你的 γ1 与 γ2 的相交积等于 2。你已经知道右边会是那样了。〕好吧。哦，所以一个人怎么知道——你的意思是，这个公式是怎么推导出来的？纯粹作为一个代数问题，你怎么推导出这个公式？〔听众：总得有点直观感受吧。你是怎么体会它的？〕是啊，我不知道。所以这些公式——我的意思是，也许我该说，你可以在计算机上核对这些公式。所以如果你想确定这个公式到任意有限的阶数——仅把它当作一个纯代数问题，即如何从左边的东西找出右边的东西——但这个无穷公式表明并非如此——但这个……

### [00:58:10–00:58:49] B349020-B352780

**EN (ASR draft).** this formula looks a little bit like a composition depending on which No, it's not that they're positive. It's not that they're positive and negative. They're all positive. They're all positive. I mean, it's more like the following thing. No, but that's not what it is. They're all upper triangular. That's exactly what I'm saying. So, I mean, the sort of finite dimensional analog of this, so this is taking place in some infinite dimensional group, which is the group of symplectomorphisms.

**中译.** 这个公式看起来有点像一种复合，取决于哪些……——不，并不是说它们是正的。——也不是说它们有正有负。它们全都是正的。它们全都是正的。我的意思是，它更像是下面这样的东西。——不，但事情并不是那样。它们全都是上三角的。——这正是我要说的。所以，我的意思是，它的那种有限维类似物——这里是在某个无穷维群中进行的，也就是辛同胚群。

### [00:58:49–00:59:16] B352938-B355452

**EN (ASR draft).** But if you wanted the kind of finite dimensional analog of what it is... No, no, no. I mean, here's the sort of analogous thing. Sorry, just the group of... They're automorphisms of the torus, but they also preserve some symplectic structure, which I haven't mentioned. But say, yes, but I can information the source, and it's a more than group, right? Yeah, no, no, no, but here it has a completion because I think it's important to consider things in formal power series.

**中译.** 但如果你想找到这件事的那种有限维类似物……不，不，不。我的意思是，下面就是某种类似的东西。抱歉，只是……那个群……它们是环面的自同构，但它们还保持某种辛结构，这一点我之前没有提到。〔听众：但是，呃，是的，不过我可以〔听不清〕，而且它是一个〔听不清〕群，对吧？〕对，不，不，不，但在这里它有一个完备化，因为我认为以形式幂级数来考虑这些东西很重要。

### [00:59:16–00:59:47] B355684-B358016

**EN (ASR draft).** Yeah. There's some completion. It's not just all barration. No, no, no, no. It's a special one. Yeah, it's... So what's the speciality? They're complex, they're symplectic. They're symplectic. They're complex, they're symplectic. Yeah, that's right. Yeah, I mean, if you want the sort of finite dimensional analog of this, it's really the following kind of thing. So suppose that I consider this product where here I took the 1, 2 thing before the 2, 3 thing.

**中译.** 对。这里有一种完备化。它并不只是所有〔听不清〕。不，不，不，不。它是一种特殊的完备化。对，它是……〔听众：那么特别之处是什么？〕它们是复辛的。它们是辛的。它们是复辛的。对，没错。对，我的意思是，如果你想要这件事的那种有限维类似物，那它实际上就是下面这类东西。那么假设我考虑这个乘积，在这里我把 (1,2) 那个东西放在了 (2,3) 那个东西前面。

### [00:59:47–00:59:58] B358754-B359774

**EN (ASR draft).** And if I try to write them in the opposite order, it'll have the following shape. And then in the middle,

**中译.** 如果我试着把它们按相反的顺序写出来，它就会具有下面这样的形状。然后，在中间……

### [01:00:00–01:00:32] B360000-B362542

**EN (ASR draft).** So, these two things don't quite commute, but they, sorry, I guess minus here. These two things don't quite commute, and to correct the failure to commute, you have to insert this extra guy that's given by, you know, the sum of these two roots. So that's the, that's the kind of finite dimensional analog of what we're doing here. Yeah, you can order positive roots, order in different ways. Excuse me, you said that on the right-hand side you have k gamma 2 and k gamma 1 in the opposite order.

**中译.** 这两样东西并不完全交换，但它们——抱歉，我想这里应该是负号。这两样东西并不完全交换，为了修正这种不交换性，你必须额外插入这个多出来的项，它由……你知道的，这两个根之和给出。所以，这就是我们这里所做的事情的一种有限维类比。是的，你可以给正根排序，用不同的方式排序。打扰一下，你是说右边是 K_{γ_2} 和 K_{γ_1}，顺序反过来了？

### [01:00:33–01:01:09] B363308-B366808

**EN (ASR draft).** That's right. But in the last line, I don't see them at all. Oh, sorry. Excuse me. This should be, the product should be from 0 to infinity, not from 1 to infinity. Thank you. Sorry. Could you explain why k is defined by the formula? You mean why k is given by this particular formula? So that's what I'm going to describe in the second part of the talk. So far, I've just told you this formula, and I've told you that what looks like a miracle, that this formula, this totally algebraic game, actually correctly captures the wall-crossing behavior of these trajectories of quadratic differentials.

**中译.** 对。不过最后一行里，我完全看不到它们。哦，抱歉。对不起。这里应该是——乘积的下标应该从 0 到无穷大，而不是从 1 到无穷大。谢谢。抱歉。你能解释一下为什么 K 是由这个公式定义的吗？你是说为什么 K 是由这个特定公式给出的吗？这正是我打算在报告第二部分描述的内容。到目前为止，我只是告诉大家这个公式，并且告诉大家一件看起来像奇迹的事：这个公式，这个完全代数化的游戏，实际上正确刻画了二次微分的这些轨道的穿墙行为。

### [01:01:10–01:01:48] B367028-B370588

**EN (ASR draft).** Is there some connection with braid groups? Let's say I'm not aware of a connection with braid groups. So, okay, so now you can ask, you know, why is it, right? Why does this totally algebraic thing, just moving transformations of a torus, why does that have anything to do with the special trajectories of quadratic differentials? Okay, so, okay. So there's by now a few different ways of understanding this, but let me choose one particular way of describing it here.

**中译.** 这与辫群有某种联系吗？这么说吧，我并不清楚与辫群有什么联系。好，那么现在大家可以问：为什么会这样，对吧？这个完全代数化的东西，仅仅是在环面上作一些变换，它究竟为什么与二次微分的特殊轨道有任何关系呢？好，那么，好吧。到目前为止，已经有几种不同的方式来理解这一点，但这里让我选择一种特定的方式来描述它。

### [01:01:49–01:02:12] B370924-B373192

**EN (ASR draft).** And so we'll take what at first seems like a big detour. So we're going to use the quadratic differentials now in a totally different way. So we're going to think of them as having something to do with the asymptotics of solutions of one parameter families of differential equations. So it'll take us a little while to get there. So for a while, you won't see these k gammas appear. We're just going to do something else with quadratic differentials.

**中译.** 所以，我们要走的是一段乍看之下像是很大弯路的路径。现在，我们要以一种完全不同的方式来使用二次微分。我们要把它们看成与单参数微分方程族的解的渐近行为有关的东西。所以要花上一会儿才能讲到那里。有一阵子，大家不会看到这些 K_γ 出现。我们只是要用二次微分来做点别的事情。

### [01:02:13–01:02:50] B373376-B376854

**EN (ASR draft).** OK. So first of all, actually, we're not to quite just use the quadratic differentials we're going to rather use higgs bundles so it's just a slightly fancier object so suppose i have again i have this curve c and i'm going to fix some rank 2 holomorphic vector bundle let me call it e and then let's consider a meromorphic section of the endomorphisms of e tensor with the canonical bundle the cotangent bundle of c and we'll take it to be we'll take it to be traceless so if you like we're it's not just It's a vector bundle with a volume form.

**中译.** 好。那么首先，实际上我们并不完全只是使用二次微分，而是要使用 Higgs 丛，所以它只是一个稍微高级一点的对象。那么假设我仍然有这条曲线 C，并且我要固定某个秩为 2 的全纯向量丛，让我把它叫作 E。然后我们考虑 E 的自同态丛与典范丛——也就是 C 的余切丛——的张量积的一个亚纯截面。我们要求它是无迹的。所以如果你愿意，可以这么看：它不只是一个向量丛，而是一个带有体积形式的向量丛。

### [01:02:50–01:03:28] B377042-B380724

**EN (ASR draft).** And we're taking the thing to be valued in SL2. So locally, what does it concretely mean? It just means we're making a matrix of one form, so a matrix of meromorphic functions like this. So that's what it looks like in every local patch where I choose a trivialization of this vector bundle. So a pair like that, we call a Higgs bundle. So OK, so the pair of a holomorphic vector bundle plus this one-form value of endomorphism, that pair is called a Higgs bundle.

**中译.** 我们要求这个对象取值于 sl2。那么在局部，这具体意味着什么？它只意味着我们是在构造一个由 1-形式构成的矩阵，也就是像这样一个由亚纯函数构成的矩阵。所以，在我为这个向量丛选取平凡化的每一个局部区域上，它看起来就是这样。像这样的一对，我们称为一个 Higgs 丛。好，那么，一个全纯向量丛，加上这个以 1-形式为值的自同态，这样的一个对，就称为 Higgs 丛。

### [01:03:31–01:03:58] B381156-B383526

**EN (ASR draft).** Now, so given one of these Higgs bundles, we can recover a quadratic differential. How do we do it? We just take the trace of the square of this field that we called phi. So phi was a one-form valued thing, and so its square will be a quadratic differential. We take the trace of that, then that's a globally defined thing that doesn't depend on any trivializations. Okay, so instead of the quadratic differential, we'll think about these Higgs bundles.

**中译.** 现在，给定一个这样的 Higgs 丛，我们就能恢复出一个二次微分。怎么做呢？我们只要取我们称为 φ 的这个场的平方的迹。φ 原本是一个以 1-形式为值的东西，所以它的平方会是一个二次微分。我们取它的迹，得到的就是一个整体定义的对象，不依赖于任何平凡化。好，所以接下来我们不去考虑二次微分，而是考虑这些 Higgs 丛。

### [01:03:59–01:04:23] B383926-B386152

**EN (ASR draft).** And now the spectral curve, which we used before, so before I was looking at this double cover that just came by taking the two square roots of the quadratic differential. So now another way of thinking about that is that those two sheets, those two square roots of the quadratic differential, are just the two eigenvalues of my Higgs field. So the point of the spectral curve are the eigenvalues of the Higgs field.

**中译.** 现在再来说我们之前用过的谱曲线。之前我考察的是那个二重覆叠，它是直接通过对二次微分取两个平方根得到的。所以现在，对它的另一种理解方式是：那两层，也就是二次微分的两个平方根，恰好就是我的 Higgs 场的两个特征值。因此，谱曲线上的点就是 Higgs 场的特征值。

### [01:04:27–01:04:59] B386732-B389860

**EN (ASR draft).** So the Higgs bundle has a little bit more information than the quadratic differential. Morally speaking, the quadratic differential only knew about the eigenvalues. And now we're also introducing this phi. So it not only has eigenvalues, but it has eigenspaces. And so the space of Higgs bundles is not just equal to the space of quadratic differentials, but rather it's a fibration over the space of quadratic differentials. So by passing from phi to its trace squared, I forget a little bit of information.

**中译.** 所以，Higgs 丛比二次微分多带了一点信息。从道理上讲，二次微分只知道特征值。而现在我们又引入了这个 φ。所以它不仅有特征值，还有特征空间。因此，Higgs 丛的空间并不简单地等于二次微分的空间，而是二次微分空间上的一个纤维化。所以，从 φ 过渡到它的平方的迹时，我忘记了一小部分信息。

### [01:05:00–01:05:22] B390078-B392132

**EN (ASR draft).** One way of saying the information that I forget is I forget the eigenspaces. is the eigenspaces form a line bundle over the spectral curve. And so what we get here is really a complex integrable system. Roughly, what you have is the Jacobians of the spectral curves, which are some torii. But today, we're basically only interested in this phenomenon that takes place just over the base, just over the space of quadratic differentials.

**中译.** 对于我所忘记的信息，一种表述方式是：我忘记了特征空间。也可以说，这些特征空间在谱曲线上构成一个线丛。所以，我们在这里得到的实际上是一个复可积系统。粗略地说，你拥有的是谱曲线的 Jacobian，它们是一些环面。但今天，我们基本上只关心发生在底空间之上、也就是二次微分空间之上的这一现象。

### [01:05:23–01:06:03] B392350-B396204

**EN (ASR draft).** And so I won't care much about exactly where I am on the torus fibers. I'll just take any Higgs field to correspond to that quadratic differential. OK. OK, so I just reminded you what's a Higgs field. We're going to be interested not just in Higgs fields, but also in flat connections over the curve. So maybe it's unnecessary for this audience, but I remind you what is a flat connection. So again, locally, a connection is something that allows you to differentiate sections of your bundle.

**中译.** 所以，我并不太关心自己究竟位于环面纤维上的哪个确切位置。我只需任取一个 Higgs 场，让它对应于那个二次微分。好。好，我刚才只是提醒了大家 Higgs 场是什么。我们感兴趣的不只是 Higgs 场，还有曲线上的平坦联络。对在座各位来说，这也许没有必要，但我还是提醒一下大家什么是平坦联络。再说一遍，局部地看，联络就是能让你对丛的截面求导的东西。

### [01:06:03–01:06:38] B396380-B399504

**EN (ASR draft).** So locally, again, if I've locally trivialized my bundle, so then its sections are just some little 2 by 2 vectors of functions. And to differentiate one of them according to this section, well, I take its derivative, its partial derivative in the usual sense, and I add to that some traceless matrix acting on my section. So locally, the connection is just represented by this pair of traceless matrices, a, z, and a, z bar.

**中译.** 那么再说一次，局部地看，如果我把丛局部平凡化了，它的截面就不过是由函数组成的小小 2 维向量。而要按照这个联络对其中一个求导，我取它通常意义下的导数，也就是偏导数，然后再加上一个作用在我的截面上的无迹矩阵。所以局部地看，联络就由这一对无迹矩阵表示：A_z 和 A_{\bar z}。

### [01:06:38–01:07:24] B399834-B404178

**EN (ASR draft).** And then we say that the connection is flat exactly if there exists, you know, if locally I can find a basis for my bundle E, which is annihilated by the connection. So you know, a flat connection, in other words, giving a flat connection is equivalent to giving some system of linear differential equations, which are just these equations, some compatible system of linear differential equations. OK. And so if I'm given a flat SL2C connection, one of the things I can do is I can take its parallel transport, by which I mean, sorry, I said parallel transport, but I should really say the monodromy operation.

**中译.** 然后我们说，这个联络是平坦的，当且仅当存在——你知道——局部地，我能为我的丛 E 找到一组基，使得它被该联络湮灭。所以，你知道，一个平坦联络，换句话说，给出一个平坦联络等价于给出某个线性微分方程组，也就是这些方程，某个相容的线性微分方程组。好。那么，如果给我一个平坦的 SL₂C 联络，我能做的一件事就是取它的平行移动——我的意思是，抱歉，我刚才说“平行移动”，但我其实应该说是单值性操作。

### [01:07:24–01:07:57] B404436-B407460

**EN (ASR draft).** So I started in some neighborhood. I have the local solutions of this equation, nabla s equals 0. Then I continue them using this equation nabla s equals 0, continue them along some path on the curve, come back to the original point, and I'll come back to potentially some different solutions. But they differ from the original solutions just by an element of SL2. So what we get is a representation of the fundamental group of the curve into SL2C, up to equivalence.

**中译.** 所以，我从某个邻域出发。我有这个方程 ∇s=0 的局部解。然后我利用方程 ∇s=0 延拓这些解，沿曲线上的某条路径把它们延拓下去，再回到原来的点，而我回来后可能会得到一些不同的解。但它们与原解只相差 SL₂ 中的一个元素。于是我们得到的是曲线的基本群到 SL₂C 的一个表示，在等价意义下。

### [01:07:57–01:08:36] B407712-B411108

**EN (ASR draft).** And conversely, you can recover the connection from this representation up to gauge transformation. Up to isomorphism. Right? So you cover gauge transformation makes no sense. Up to isomorphism. Yeah, up to equivalence of connections. But on the other hand, the map, you know, concretely, if I'm given these matrices representing the connection locally, if I'm given these matrices and I want to construct the corresponding representation, it's in some sense a sort of complicated map to go from the explicit matrices to the corresponding monodromy representation.

**中译.** 反过来，从表示出发，你可以恢复出联络，只差一个规范变换。在同构意义下。对吧？所以……说“相差一个规范变换”讲不通。应说是在同构意义下。对，是在联络等价的意义下。但另一方面，这个映射，你知道，具体地说，如果给我用矩阵局部表示的这个联络——如果给我这些矩阵，而我想构造相应的表示——那么从显式的矩阵得到相应的单值性表示，在某种意义上是一个颇为复杂的映射。

### [01:08:37–01:09:08] B411776-B414674

**EN (ASR draft).** Okay, so I was talking on the one hand about Higgs bundles, on the other hand about flat connections. Now, there's this miraculous fact, which is, I guess, is due to Hitchin, Donaldson, Corlett, And then in the cases with singularities, which we'll come to in a moment, it's Simpson and Decor and Bolch. So the remarkable fact is the following. So suppose someone gives you one of these Higgs bundles. So we've got a quadratic differential.

**中译.** 好，所以我一方面讲的是 Higgs 丛，另一方面讲的是平坦联络。现在，有这样一个奇迹般的事实，我想它归功于 Hitchin、Donaldson、Corlette；而到了带奇点的情况——我们一会儿就会讲到——则归功于 Simpson、Biquard 和 Boalch。这个非凡的事实如下。假设有人给了你这些 Higgs 丛中的一个。所以我们有一个二次微分。

### [01:09:08–01:09:45] B414816-B418047

**EN (ASR draft).** We've chosen a Higgs bundle. Suppose someone gives you one of those, then there's a corresponding totally canonical one parameter family of flat connections in that bundle. So it's parameterized by a parameter zeta. So this is going to be a C-star family. And what that family looks like, well, it looks like this. It's of this simple kind of three-term form. So here we have the original Higgs field. Here we have some connection which is actually unitary relative to a metric in the bundle.

**中译.** 我们选好了一个 Higgs 丛。假设有人给了你其中一个，那么在该丛中就有一个相应的、完全典范的单参数平坦联络族。它由一个参数 ζ 参数化。所以这将是一个 C* 族。那么这个族是什么样子的呢？嗯，它看起来是这样的。它具有这种简单的三项形式。这里是我们原来的 Higgs 场。这里是我们有的某个联络，它相对于丛中的某个度量实际上是酉的。

### [01:09:46–01:10:18] B418685-B421842

**EN (ASR draft).** And then here we have the adjoint of the Higgs field. um so so this is this is uh um this is not a simple thing because if you look at this if you look at this family of connections um uh to require that that connection is flat and to require that it's flat for every value of the parameter zeta uh that requires some equations um you know roughly the to be flat says the bracket of nabla with nabla is zero and so that imposes some equations on this phi phi dagger um and d um and those equations are some complicated partial differential equations.

**中译.** 然后这里是 Higgs 场的伴随。呃，所以这——这并不是一件简单的事，因为如果你看这个联络族，要求该联络是平坦的，并且要求它对参数 ζ 的每一个值都是平坦的，那就会要求一些方程。你知道，粗略地说，平坦就是说 ∇ 与 ∇ 的括号为零，因此这会对 φ、φ† 以及 d 施加一些方程，而那些方程是一些复杂的偏微分方程。

### [01:10:18–01:11:00] B421892-B425982

**EN (ASR draft).** They're Hitchens equations. So the theorem that this deformation exists is kind of a hard PDE theorem. But nevertheless, it's true. So given a Higgs bundle, there's this associated one parameter family of flat connections. OK. And to understand this wall-crossing phenomenon, we're going to understand it as some property of this family of flat connections. OK, well, actually, here we're considering the Higgs field that we consider is not going to be holomorphic, but rather meromorphic, because the quadratic differential had some singularities.

**中译.** 它们是 Hitchin 方程。所以，这个形变存在的定理算是一个有难度的偏微分方程定理。但尽管如此，它是成立的。所以，给定一个 Higgs 丛，就有一个与它相伴的单参数平坦联络族。好。为了理解这种穿墙现象，我们要把它理解为这个平坦联络族的某种性质。好，不过实际上，这里我们所考虑的 Higgs 场将不是全纯的，而是亚纯的，因为那个二次微分有一些奇点。

### [01:11:00–01:11:34] B426074-B429196

**EN (ASR draft).** And so correspondingly, the Higgs fields that we consider will have some singularities. And so corresponding to that, we don't get connections on the whole curve, but we get connections with singularities at the same points. So if the Higgs bundle that we consider, if the Higgs field has just simple poles, then this family of connections, each member of that family will be a connection with regular singularities. And so in that case, we just encounter a representation not of pi 1 of the original curve, but rather pi 1 of the curve with these points deleted.

**中译.** 相应地，我们所考虑的 Higgs 场将会有一些奇点。因此，相应地，我们得到的不是整个曲线上的联络，而是在同样这些点处具有奇点的联络。所以，如果我们所考虑的 Higgs 丛——如果 Higgs 场只有单极点，那么这个联络族的每一个成员都将是具有正则奇点的联络。所以在那种情况下，我们遇到的不是原曲线的 π₁ 的表示，而是把这些点删去后的曲线的 π₁ 的表示。

### [01:11:34–01:12:11] B429485-B433066

**EN (ASR draft).** So they just monodromy around those singularities. And if the Higgs field has higher order poles, then the connection has some more complicated singularities, so-called irregular singularity. And in that case, the representation, well, you still have a monodromy representation, but the monodromy representation doesn't capture all the information about the connection, not even all the gauge invariant information. So it's replaced by something a little more complicated, the so-called Stokes data. I don't want to try to say anything in detail about this Stokes phenomenon.

**中译.** 所以，所涉及的只是绕这些奇点的单值性。而如果 Higgs 场有高阶极点，那么这个联络就有一些更复杂的奇点，即所谓的不规则奇点。在那种情况下，这个表示——嗯，你仍然有一个单值性表示，但单值性表示并不能捕捉关于该联络的全部信息，甚至捕捉不了全部的规范不变信息。所以它被某种稍微更复杂的东西所取代，也就是所谓的 Stokes 数据。关于这种 Stokes 现象，我不想尝试详细讲什么。

### [01:12:12–01:12:37] B433242-B435578

**EN (ASR draft).** We're going to talk a lot about a different Stokes phenomenon, which occurs in the asymptotics of this family of connections as zeta goes to zero. But independent of that, there's also this other Stokes phenomenon that occurs here. So this kind of example sounds harder. But actually, it turns out that the most tractable examples are this kind of example. Because here, you can get something non-trivial, even if you take the curve to be CP1.

**中译.** 我们将要大量讨论另一种 Stokes 现象，它出现在这个联络族当 ζ 趋于零时的渐近行为中。但与此无关，这里还出现另一种 Stokes 现象。所以这类例子听起来更难。但实际上，最容易处理的例子恰恰是这一类例子。因为在这里，即使你把曲线取为 CP¹，也能得到非平凡的东西。

### [01:12:37–01:13:15] B435789-B438747

**EN (ASR draft).** The monodrome may represent, well, in fact, You can take CP1, even CP1, with just a single singularity. So then the monodromy representation would be absolutely trivial. But nevertheless, you can get something interesting here. OK. So OK. So now we can formulate a question. So we have a Higgs bundle. We're given a Higgs bundle. And we have a corresponding family of connections, according to this non-Abelian Hodge correspondence. And for each one of them, we have a corresponding representation of the fundamental group.

**中译.** 单值性表示嘛——嗯，事实上，你可以取 CP¹，甚至可以取只带一个奇点的 CP¹。那么单值性表示将会是完全平凡的。但尽管如此，你在这里仍然可以得到一些有趣的东西。好。所以，好。那么现在我们可以提出一个问题。我们有一个 Higgs 丛。有人给了我们一个 Higgs 丛。根据这个非阿贝尔 Hodge 对应，我们有相应的一个联络族。而对于其中每一个联络，我们都有基本群的一个相应表示。

### [01:13:15–01:13:43] B439508-B442156

**EN (ASR draft).** So we have a family of representations of the fundamental group. And they're varying holomorphically with zeta for zeta and c star. And we can ask the question, how does this family behave as the parameter zeta goes to zero or infinity? In some sense, if we want to understand this family completely, because it's holomorphic for zeta and c star, Understanding it completely boils down to just understanding what happens as zeta goes to 0 or as zeta goes to infinity, but there's a symmetry exchanging 0 and infinity.

**中译.** 所以我们有基本群的一个表示族。并且当 ζ∈C* 时，它们随 ζ 全纯地变化。我们可以问这样一个问题：当参数 ζ 趋于零或无穷时，这个族的行为如何？在某种意义上，如果我们想完全理解这个族——因为它在 ζ∈C* 上全纯——那么完全理解它就归结为理解当 ζ 趋于 0 或 ζ 趋于无穷时会发生什么；但有一个交换 0 与无穷的对称性。所以研究 0 的情形基本上就够了。

### [01:13:43–01:14:19] B442338-B445693

**EN (ASR draft).** So doing 0 is essentially enough. So understanding this is like, well, OK. We want to understand this. OK, so what's the idea? Well, the idea is, so this family of connections comes to you in this explicit form. And so in particular, in the limit as zeta goes to 0, what would you think? So you look at this connection, and what it looks like is it's dominated by the first term. So very naively, you would think that to find a solution, it might be enough just to deal with this first term.

**中译.** 所以理解这个，就像——嗯，好吧。我们想理解这个。好，那么思路是什么？嗯，思路是这样的：这个联络族以这种显式的形式呈现在你面前。因此特别地，在 ζ 趋于 0 的极限下，你会怎么想？你看着这个联络，它看起来由第一项主导。所以非常天真地说，你可能会认为，为了找到一个解，也许只需处理这第一项就够了。

### [01:14:22–01:15:14] B446278-B451106

**EN (ASR draft).** So what does it suggest? Whoops. Oh, yeah, sorry. So what it suggests is that in order to try to build a solution of this equation, what should you do? the key thing would be to just diagonalize this Higgs field because if you want to solve the equation is there an eraser? So if you want to solve the equation, the derivative of s equals some function times s, that's essentially easy. You just get that s is the integral of this function dz.

**中译.** 那么，这提示了什么呢？哎呀。哦，对，抱歉。所以它提示的是：为了尝试构造这个方程的一个解，应当怎么做？关键在于把这个 Higgs 场对角化，因为如果你想解这个方程——有板擦吗？所以，如果你想解这个方程，s 的导数等于某个函数乘以 s，那本质上很容易。你只会得到 s 是这个函数关于 dz 的积分的指数。

### [01:15:17–01:15:47] B451702-B454693

**EN (ASR draft).** So if we forget the difference between that d there and the partial derivative operator for just a second, and if we diagonalize the leading term, so if I have f over zeta here, then correspondingly I'll have the integral of f over zeta here. So if we forget that d is not the partial derivative, and if we diagonalize the leading term, then you might look at least for a basis of solutions of this form.

**中译.** 所以，如果我们暂且忘掉这里的那个 d 与偏导数算子的区别，并且把首项对角化，那么，如果这里写的是 f/ζ，相应地，这里就会得到 f/ζ 的积分。所以，如果我们暂且忘掉 d 并不是偏导数，并且把首项对角化，那么你也许至少会去寻找由这种形式的解构成的一组基。

### [01:15:47–01:16:21] B454793-B457843

**EN (ASR draft).** So I just take the various eigenvalues and just integrate each eigenvalue. So this is what you might try. So the first thing you say is, well, let's find a solution which looks at least asymptotically like this. Let's try to do that. Well, a little more precisely, if you take a solution like that, whose leading term is what I wrote, and you plug it back into the equation, of course, the solution will not exactly be given by that.

**中译.** 所以我只需取各个特征值，并分别对每个特征值积分。所以这就是你可以尝试的做法。首先你会说：好吧，让我们找一个至少在渐近意义下看起来像这样的解。咱们试着这样做。稍微更精确地说，如果你取一个那样的解——它的首项就是我写下的东西——并把它代回方程，那么当然，解不会恰好由那个表达式给出。

### [01:16:21–01:16:54] B458162-B461189

**EN (ASR draft).** But what you might try is to make a series in zeta whose leading term is given by the thing that I wrote. So let's try it. So suppose you try that. So we're going to have a basis of candidate solutions parameterized by the eigenvalues of the Higgs field. And each solution is going to look like just a series like this. Well, OK, so indeed, you write this series. You substitute this series back into the equation.

**中译.** 但你可能会尝试构造一个关于 ζ 的级数，其首项由我写下的东西给出。那我们来试试。假设你就这样做。这样，我们将得到一组候选解构成的基，它由 Higgs 场的特征值来参数化。而每个解看起来都只是一个这样的级数。好，确实，你写下这个级数。再把这个级数代回方程。

### [01:16:54–01:17:27] B461400-B464450

**EN (ASR draft).** and you get equations which sort of iteratively determine all the higher terms. So that's great. So it looks like you've managed to solve the equation, at least locally. You diagonalize the Higgs field locally. You get this basis of solutions. And now you've completely solved it. So in particular, what it would mean is that all the dependence on a base point is only here, only in this integral. And so it would say that in order to evolve the equation, in order to work out its monodromy, All you have to do is evaluate some integrals of these forms.

**中译.** 你会得到一些方程，它们会以某种迭代的方式确定所有更高阶的项。所以这太好了。所以看起来你已经设法解出了这个方程，至少是局部地。你在局部把 Higgs 场对角化。你得到了这组解构成的基。现在你就已经完全解出它了。因此特别地，这意味着对基点的全部依赖只在这里，只在这个积分中。所以这就意味着，为了演化这个方程，为了求出它的单值性，你所要做的只是计算这些形式的一些积分。

### [01:17:29–01:17:59] B464982-B467730

**EN (ASR draft).** All right, so that would be pretty good. So it would be great. It would be great if this were true. But actually, it cannot be true. Why it cannot be true? Well, OK, so suppose that there existed actual solutions of this form. So we have them locally on every domain where you can diagonalize the Higgs field. So then you could study the parallel transport indeed just by patching these solutions together. And the little overlaps here would just be given by some integrals of this kind.

**中译.** 好，那会相当不错。那就太好了。如果这是真的，那就太好了。但实际上，这不可能是真的。为什么它不可能是真的呢？好吧，假设这种形式的实际解确实存在。那么，在每个能够对角化 Higgs 场的区域上，我们局部地都有这样的解。这样一来，你确实只需把这些解拼接起来，就可以研究平行移动。而这里的小重叠区域，就只会由某些这类积分给出。

### [01:18:02–01:18:34] B468214-B471332

**EN (ASR draft).** OK, so that would be nice. Now, the local solutions, as we just said, they're labeled by the eigenvalues of this Higgs field. And so imagine that we move around on the curve. We move around one of the branch points of this covering. So concretely, these are the zeros of the quadratic differential. So as you move around one of these points, the two eigenvalues, what I'm calling here lambda 1 and lambda 2, those two eigenvalues are being exchanged.

**中译.** 好，那会很好。现在，正如我们刚才所说，这些局部解由这个 Higgs 场的特征值来标记。那么设想我们在曲线上移动。我们绕着这个覆盖的一个分支点移动。具体来说，这些点就是二次微分的零点。所以，当你绕着其中一个点移动时，这两个特征值——我这里称为 λ_1 和 λ_2 的两个特征值——会彼此交换。

### [01:18:34–01:19:32] B471446-B476138

**EN (ASR draft).** That's true for the leading term of this series, but it's also true for all the sub-leading terms, because they're determined algebraically by the leading term. So if you had literal actual solutions of this form, then the parallel transport around a branch point would exchange them well okay so that says that the the parallel transport operator here exchanges these these two solutions but that contradicts the fact that that this this connection was supposed to be a flat connection not only on the region where we can diagonalize the thing but a flat connection on the whole on the whole curve so here we're finding in this approximation, which by the way is usually called the WKB approximation, in this approximation we find a monodromy, but that monodromy cannot be there. It cannot be there for the actual

**中译.** 这对这个级数的首项成立，但对所有次领头项也成立，因为它们由首项通过代数方式确定。所以，如果你真的有这种形式的实际解，那么绕分支点一周的平行移动就会把它们互换。好，那么这就是说，这里的平行移动算子会把这两个解互换。但这与以下事实相矛盾：这个联络本应是一个平坦联络，不仅在我们能够对角化它的区域上是平坦的，而且在整条曲线上也是平坦的。所以在这里，在这一近似下——顺便说一句，这通常称为 WKB 近似——在这一近似下，我们发现了一个单值性，但这个单值性不可能存在。对于实际的

### [01:19:32–01:20:00] B477210-B479926

**EN (ASR draft).** solutions. So what went wrong? We wrote these formal series solutions, and we've just seen that they sort of can't be real. They can't actually exist. They can't exist because of this obstruction from the monodromy. But they're defined by a totally reasonable procedure. The only thing that can go wrong is that this series that we wrote is really only a formal series. So the series has zero radius of conversions. So formally, it's fine.

**中译.** 解来说，它不可能存在。那么，究竟是哪里出了问题？我们写出了这些形式级数解，而刚刚看到，它们可以说不可能成真。它们不可能真正存在。它们之所以不能存在，是因为来自单值性的这个障碍。但它们是按一个完全合理的过程定义出来的。唯一可能出问题的地方在于，我们写出的这个级数其实只是一个形式级数。所以这个级数的收敛半径为零。因此，从形式上看，它是没有问题的。

### [01:20:00–01:20:33] B480052-B483135

**EN (ASR draft).** But actually, it is not fine. It has this problem. OK. Well, so then you might say, OK, well, this is only a formal thing, and it's useless in the actual world. But on the other hand, this WKB approximation, this is something that people use all the time, and it does seem to have some use. So how do we make sense of it? Well, we can try to make sense of these series not as an actual formula for an actual solution, but only as an asymptotic expansion of a solution.

**中译.** 但实际上，并非如此。它存在这个问题。好。那么你可能会说：好吧，这只是一个形式上的东西，在现实世界中毫无用处。但另一方面，这个 WKB 近似是人们一直在使用的东西，而且它似乎确实有些用处。那么我们该怎么理解它呢？好吧，我们可以试着这样理解这些级数：不是把它们当作某个实际解的实际公式，而只是当作一个解的渐近展开。

### [01:20:33–01:21:03] B483396-B486089

**EN (ASR draft).** So this is a series which doesn't have to converge. It doesn't converge for any fixed value of zeta, but it gives the asymptotics of some actual solution. Well, OK, so as it turns out, you can make sense of it as an asymptotic expansion. But as usual with asymptotic expansions, this asymptotic expansion is not going to be valid globally. So we're not going to find solutions that have these asymptotics kind of uniformly as zeta goes to 0 in any direction.

**中译.** 所以，这是一个不一定要收敛的级数。它对任何固定的 ζ 值都不收敛，但它给出了某个实际解的渐近行为。好，事实证明，你可以把它理解为一个渐近展开。不过，就像渐近展开通常的情形那样，这个渐近展开不会全局有效。因此，我们不会找到这样的解：当 ζ 沿任意方向趋于 0 时，这些解都大致一致地具有这种渐近行为。

### [01:21:03–01:21:35] B486376-B489252

**EN (ASR draft).** But suppose we ask for something a little bit less. we ask for solutions which have these asymptotics only in some sector. In fact, it seems that the right thing to do is to take a half space. So let's fix some angle theta, which is the same theta that appeared before, as we'll see. Fix some angle theta, and let's ask for solutions which have these asymptotics as zeta goes to zero just in the half space h theta.

**中译.** 但假设我们要求的东西稍微少一点。我们要求这些解只在某个扇区中具有这种渐近行为。事实上，正确的做法似乎是取一个半平面。那么让我们固定某个角度 θ；正如我们将看到的，这个 θ 就是之前出现过的那个 θ。固定某个角度 θ，然后我们要求这些解在 ζ 趋于零时具有这种渐近行为，但只限于在半平面 H_θ 中。

### [01:21:35–01:22:06] B489582-B492482

**EN (ASR draft).** So then, I make the following claim. So this is part of the joint work with Giotto and Moore. The claim is that around the generic point of this curve, there are genuine actual solutions. So now, again, depending on an eigenvalue of the Higgs field and depending on a phase theta, there are genuine actual solutions which do have this kind of asymptotic expansion as data goes to zero, but only in the half plane, only in some half plane.

**中译.** 那么，我提出以下断言。这是我与 Gaiotto 和 Moore 合作工作的一部分。这个断言是：在这条曲线的一般点附近，存在真正实际的解。所以现在，同样地，取决于 Higgs 场的一个特征值，并取决于一个相位 θ，存在真正实际的解；当 ζ 趋于零时，它们确实具有这种渐近展开，但只在半平面中，只在某个半平面中。

### [01:22:08–01:22:49] B492882-B496410

**EN (ASR draft).** OK. So let me explore a little bit the consequences of this claim. So I said we have these local solutions. But these local solutions can't patch together smoothly. If they did, we would have the same monodromy problem that we had before. Saying that the asymptotics are only in some half space doesn't get rid of that problem. So rather, these local solutions are going to jump. And they jump at some kind of codimension 1 loci in the curve, which are the so-called Stokes lines.

**中译.** 好。那么让我稍微探讨一下这个断言的一些推论。我说过，我们有这些局部解。但这些局部解无法光滑地拼接在一起。如果能够做到，我们就会遇到之前有过的同一个单值性问题。说渐近行为只在某个半空间内成立，并不能消除这个问题。所以，更确切地说，这些局部解会发生跳跃。它们在曲线上某类余维 1 的轨迹处跳跃，这些轨迹就是所谓的 Stokes 线。

### [01:22:49–01:23:23] B496908-B499997

**EN (ASR draft).** So here, the Stokes lines for the zeta goes to 0 asymptotics. And the Stokes lines for these local solutions of the equation, we've actually seen already in this talk. So if we go back again to look at this quadratic differential, the Stokes lines for these local solutions are exactly the lines of what I called before the spectral network. So the claim is now that we're studying this family of differential equations. We're looking for solutions with good asymptotics in a half space.

**中译.** 所以，这里说的是 ζ→0 时渐近行为所对应的 Stokes 线。而方程这些局部解所对应的 Stokes 线，我们其实在本次报告中已经见过了。如果回过头再看这个二次微分，这些局部解的 Stokes 线，恰好就是我之前称为谱网络的那些线。因此，现在的断言是这样的：我们正在研究这族微分方程，并寻找在某个半空间中具有良好渐近行为的解。

### [01:23:24–01:23:58] B500400-B503285

**EN (ASR draft).** And the claim is that you can find such solutions, but you can find them only in the complement of the walls of this spectral network and then there's some jumping so there will be some matrix that tells you when you cross any one of these walls there will be some matrix that tells you how the solutions in this domain are related to the solutions in this domain and so on and those are the so called Stokes factors okay so okay so now So now you can come back to the original question.

**中译.** 那么断言是：你能找到这样的解，但只能在这个谱网络的墙的补集中找到它们；随后会发生某种跳跃。所以，当你越过其中任意一堵墙时，会有一个矩阵告诉你，这个区域中的解与那个区域中的解是如何关联的，如此等等。这些就是所谓的 Stokes 因子。好。好，那么……那么现在你可以回到最初的问题了。

### [01:23:58–01:24:29] B503896-B506758

**EN (ASR draft).** The question that we started with was, well, sorry, not yet the original question of wall crossing, but the question of studying the asymptotics of the monodromy. So suppose now that we have any closed loop on our curve, and we look at the monodromy around that loop. So now we're studying a family of connections. So we studied that monodromy in a family. So we're getting some element of SL2C for every choice of this parameter zeta.

**中译.** 我们一开始的问题是——嗯，抱歉，还不是穿墙的那个原问题，而是研究单值性的渐近行为。那么现在假设，在我们的曲线上有任意一条闭路，我们来看绕这条闭路的单值性。现在研究的是一个联络族，所以是在一族中研究该单值性。于是，对于这个参数 ζ 的每一种选择，我们都会得到 SL(2,C) 中的某个元素。

### [01:24:31–01:25:24] B507162-B511820

**EN (ASR draft).** And now you concretely try to compute that monodromy by the same strategy I was doing before. You just patch together. You have these local solutions, and you patch them together. But now you take account of the fact that you have jumps along the walls of this spectral network. so if you do that you find the following picture you find that the you find that the trace the trace that you're interested in so it it by itself its asymptotics are somehow well you find that the trace can be it can be expanded in this form so you have a sum over pieces which which are labeled by the homology classes of this spectral cover.

**中译.** 现在，你试着用我之前采用过的同一策略来具体计算那个单值性。你只需做拼接：有这些局部解，把它们拼在一起。但现在要考虑到这个事实：沿着这个谱网络的墙会发生跳跃。这样做之后，你会看到下面这幅图景：会发现你感兴趣的那个迹——就它本身而言，它的渐近行为在某种程度上……嗯，你会发现这个迹可以展开成如下形式：一个对若干项的求和，而这些项由这个谱覆盖的同调类来标记。

### [01:25:27–01:25:59] B512700-B515854

**EN (ASR draft).** So for each piece, we have some function of zeta standing here, and they appear with some coefficients, actually integer coefficients. And so the picture is that as zeta goes to zero in this half space, the asymptotics of these functions, So these are the functions which you would get by sort of just naively doing the WKB procedure that I told you at the beginning. So you just take the one form, the tautological one form on the spectral curve, and just integrate it around some cycles.

**中译.** 因此，对每一项，这里都出现 ζ 的某个函数，而它们带着一些系数出现，实际上是整数系数。所以图景是：当 ζ 在这个半空间中趋于零时，就要看这些函数的渐近行为。这些函数就是你按我开头讲的那样，仅仅朴素地执行 WKB 步骤便会得到的函数。你只需取谱曲线上的那个一形式，即典范一形式，然后沿某些闭路对它积分。

### [01:26:00–01:26:42] B516084-B520142

**EN (ASR draft).** And what you're getting here is that the actual trace is given not just by a single thing like that, not just by a single integral around some cycle, and not even the sum of two, which is what you might think if you have two solutions corresponding to the two eigenvalues. but rather it's given by some sum of pieces each of which has each of the pieces has the kind of naive asymptotics that you would expect from WKB and they come to you in some they come to you in some complicated combination and these coefficients the coefficients that appear here are just are determined just by taking your path and looking at how it intersects with the with the spectral network

**中译.** 而这里得到的结果是：实际的迹不只是由那样单独一项给出的，不只是由绕某个闭路的单次积分给出的，甚至不只是两项之和——如果你有两个对应于两个特征值的解，你也许会以为是那样；相反，它由若干项之和给出，其中每一项都具有你会从 WKB 预期的那种朴素渐近行为，而这些项以某种复杂的组合呈现出来。这里出现的系数，只需取你的路径，看看它如何与谱网络相交，就可以确定。

### [01:26:43–01:27:17] B520338-B523708

**EN (ASR draft).** So you start out trying to study the asymptotics of this whole-anomaly function, and you find that the sort of good way of studying the asymptotics is indeed to do this WKB procedure. You just relate it to integrals over the spectral curve, but those integrals are a little bit more complicated than you might have thought because you have to keep track of how your path intersects with this spectral network. Okay. So in particular, now, once you've got this far, now you can recover the zeta goes to zero asymptotics that you were interested in, they're just dominated by whichever term has the largest coefficient of this exponential.

**中译.** 所以，你一开始是想研究这个和乐函数的渐近行为，结果发现，研究渐近行为的一个好办法确实就是执行这套 WKB 步骤。你只需把它与谱曲线上的积分联系起来，但这些积分比你原先可能以为的要稍微复杂一些，因为你必须追踪你的路径如何与这个谱网络相交。好。特别地，现在既然已经走到这一步，你就能恢复你感兴趣的那个 ζ→0 渐近行为：它只是由指数中系数最大的那一项主导。

### [01:27:19–01:28:04] B523943-B528062

**EN (ASR draft).** OK. So there's another way of thinking about this construction. So for a moment, let me not think about asymptotics and just look at this formula as it stands. So what we're saying is that if you have an SL2 connection over a curve, there's a sort of useful way of organizing its invariance, so organizing the holonomies around some path. Namely, the trace of the holonomy around some path gets expanded in terms of some simpler objects.

**中译.** 好。对构造还有另一种思考方式。那么暂时先不考虑渐近，就把这个公式原样看一看。我们说的是：如果你在一条曲线上有一个 SL(2,C) 联络，那么有一种颇为有用的方式来组织它的不变量，也就是组织沿某条路径的和乐。也就是说，沿某条路径的和乐的迹可以展开成一些更简单的对象。

### [01:28:04–01:28:38] B528460-B531456

**EN (ASR draft).** So these things here are the holonomies of some flat connection which lives over the spectral cover. So that's exactly what the WKB naively said that you could do, right? It said that you could relate the holonomy of the parallel transport of your connection to just some integrals that you do over the spectral cover. And here we have a sharp version of that. The only trick is that given any path here, here, you may have to expand it in terms of a bunch of different paths over the spectral cover.

**中译.** 这里这些对象，是某个平坦联络的和乐，而这个联络定义在谱覆盖上。这正是朴素的 WKB 所说的你可以做的事情，对吧？它说，你可以把你联络的平行移动的和乐，仅仅与你在谱覆盖上做的一些积分联系起来。而在这里，我们有了这种说法的一个精确版本。唯一的窍门是：给定这里的任意一条路径，你可能必须把它按谱覆盖上的一组不同路径来展开。

### [01:28:38–01:29:06] B531896-B534388

**EN (ASR draft).** So the slogan for this is that it's kind of a bullionization. So you're interested in studying SL connections over the curve, and you relate them to something simpler. You relate them to C star connections over this covering. Now, of course, it's not literally like push forward. It's not like you have a diagonal connection and you push it forward. That would give you something diagonal downstairs. But the statement is that you take the push forward, and then you do some cutting and gluing along the walls.

**中译.** 所以，这件事的口号是：它算是一种阿贝尔化。你感兴趣的是研究曲线上的 SL(2,C) 联络，而你把它们联系到某种更简单的东西：你把它们联系到这个覆盖上的 C^× 联络。当然，这并非字面意义上的前推。并不是说你有一个对角联络，然后把它前推——那样在下面会得到一个对角的对象。这里说的是：你先取前推，然后沿墙做一些切开再粘合。

### [01:29:06–01:29:37] B534650-B537426

**EN (ASR draft).** And this cutting and gluing is exactly taking care of the Stokes phenomenon, the fact that the local solutions couldn't be extended globally. So this cutting and gluing, just concretely speaking, what it involves is just sticking in some unipotent matrices for the parallel transport. Every time you cross a wall, you have to stick in some unipotent matrix, and everything else is diagonal. So in particular, what this says is that if you have an SL2C connection, and this is supposed to be actually a one-to-one map.

**中译.** 而这种切开再粘合，恰好是在处理 Stokes 现象，也就是局部解无法整体延拓这一事实。那么，具体说来，这种切开再粘合所涉及的，只是在平行移动中插入一些幂幺矩阵。每当你穿过一堵墙，就得插入一个幂幺矩阵，而其余一切都是对角的。特别地，这说明：如果你有一个 SL(2,C) 联络——实际上这应当是一个一一映射。

### [01:29:37–01:30:00] B537708-B539456

**EN (ASR draft).** So the datum of the SL2C connection over the curve is just equivalent up to it. The data of this connection up to equivalence is equivalent to the data of the C star connection up to equivalence over the covering. And so what that says is that there's some coordinate system on the moduli of flat SL2C connections just identified with the moduli of C star connections over this.

**中译.** 因此，在模去等价之后，曲线上 SL(2,C) 联络的数据恰好等价于这个覆盖上 C^× 联络的数据。所以这意味着，在平坦 SL(2,C) 联络的模空间上有某个坐标系，它恰好与这个覆盖上 C^× 联络的模空间上的坐标系等同起来。

### [01:30:00–01:30:29] B540000-B542644

**EN (ASR draft).** And all I want to say is that in this way, what you recover are some known interesting coordinate systems. They're so-called cluster coordinate systems on the moduli. Here it's just for SL2C connections, and so those are also called complexified shear coordinates. But for the higher rank, which I'll hopefully get to at the end, for the higher rank you get in this way some really new and exotic-looking coordinate systems, some of which have been studied by Fock-Goncharov.

**中译.** 我想说的只是，通过这种方式，你恢复出的是某些已知的、有趣的坐标系。它们就是模空间上所谓的簇坐标系。这里只针对 SL2C 联络，所以它们也称为复化剪切坐标。但对于更高秩——希望我最后能讲到——对于更高秩，你用这种方式会得到一些真正新颖、看起来相当奇特的坐标系，其中一些已经被 Fock–Goncharov 研究过。

### [01:30:30–01:30:58] B543000-B545492

**EN (ASR draft).** OK, so this abelianization is a thing which you can talk about without talking about WKB, without talking about these asymptotics. But what I've said here is that it arises very naturally. If you think about the asymptotics, you're sort of forced to think about this abelianization. OK, so now we can come back to the question, we're studying these asymptotics. And what happens now if I try to vary the parameters? So I move a little bit in the HN base, or I move my phase theta.

**中译.** 好，那么这个阿贝尔化是你可以脱离 WKB、脱离这些渐近来谈论的东西。但我在这里所说的是，它非常自然地出现。如果你考虑这些渐近，你多少就会被迫考虑这个阿贝尔化。好，那么现在我们可以回到这个问题上来：我们正在研究这些渐近。那么现在，如果我尝试改变参数，会发生什么？我在 Hitchin 基中稍微移动一点，或者我移动我的相位 θ。

### [01:30:58–01:31:28] B545884-B548642

**EN (ASR draft).** So we're studying asymptotics just in some half space, and theta is controlling which half space we're looking at. So let me remind you of what happens. So if we vary the parameters phi2 and theta just a little bit, then the spectral network just changes by an isotopy. And a variation like that doesn't affect anything about how, if I consider a closed path, say this closed path, a closed path that goes around just two of these things.

**中译.** 所以我们只是在某个半空间中研究渐近，而 θ 控制着我们所看的半空间。那么让我提醒你们会发生什么。如果我们把参数 φ₂ 和 θ 只改变一点点，那么谱网络就只通过同痕变形而改变。而这样的变化不会带来任何影响。比方说，如果我考虑一条闭路，比如这条闭路，一条只绕过其中两个对象的闭路。

### [01:31:28–01:32:25] B548852-B554364

**EN (ASR draft).** This WKB analysis is all about how the path intersects this spectral network. And if I just change the network by a little isotopy, I won't change this WKB analysis. In particular, these coefficients don't vary if I just vary the spectral network a little bit. All right, fine. but on the other hand so as I vary these parameters further I might cross one of these critical phases where a special trajectory appears so these were exactly the things that we wanted to count and at that moment the WKB analysis of these closed paths changes or in other words the abelianization I have kind of two different ways of abelianizing a connection one involving the spectral network before this crossing and one involving the spectral network after this crossing.

**中译.** 这套 WKB 分析完全在于路径如何与这个谱网络相交。而如果我只是通过一个很小的同痕变形来改变网络，我就不会改变这套 WKB 分析。特别地，如果我只是把谱网络稍微变动一下，这些系数不会变化。好，没问题。但另一方面，随着我进一步改变这些参数，我可能会越过这些临界相位中的一个，此时出现一条特殊轨线。而这些恰恰是我们想计数的东西。在那一刻，这些闭路的 WKB 分析就改变了；换句话说，阿贝尔化也改变了：可以说，我有两种不同的方式把一个联络阿贝尔化，一种涉及这次穿越之前的谱网络，另一种涉及这次穿越之后的谱网络。

### [01:32:26–01:33:12] B554630-B558956

**EN (ASR draft).** And those two structures are a little bit different. And so correspondingly, I get two different ways of expanding the holonomy in terms of abelian holonomies. So two different expansions. So these coefficients omega are changing. But on the other hand, the original SL2C connection, the original SL2C connection that you were studying doesn't jump. it just varies if I change theta I don't change this connection at all if I move in the H and base then I move this connection but I move it in a continuous way so if these coefficients are jumping in order for the whole story to be consistent these abelian holonomies, the holonomies on the cover have to also jump and we can calculate that jump so the way that these omegas

**中译.** 而这两种结构有一点不同。因此相应地，我得到两种不同的方式，用阿贝尔和乐来展开和乐。所以是两种不同的展开。于是这些 Ω 系数正在变化。但另一方面，原来的 SL2C 联络——你一直在研究的那个原来的 SL2C 联络——并不会跳跃。它只是在变化：如果我改变 θ，这个联络根本不变；如果我在 Hitchin 基中移动，那么这个联络会移动，但我是以连续的方式移动它。所以，如果这些系数在跳跃，为了让整个论述自洽，这些阿贝尔和乐，也就是覆盖上的和乐，也必须跳跃。而我们可以计算这个跳跃。所以这些 Ω 变化的方式……

### [01:33:12–01:34:01] B559216-B563576

**EN (ASR draft).** change is just determined by the topology of how the the spectral network degenerates. And so you can really calculate that jump. You can calculate it directly from the topology of the degeneration. And so now what you get, and so what do you get? Well, so first, suppose that the spectral network degenerates in a way that just includes one of these saddle connections. So the picture is that we have something like this, and then after the degeneration, we have something like this.

**中译.** 这种变化恰恰由谱网络如何退化的拓扑决定。因此你确实可以计算这个跃变。你可以直接从退化的拓扑把它算出来。那么现在你得到什么，究竟得到什么？好吧，首先，假设谱网络以只包含这些鞍连接中的一个的方式退化。所以图景是：我们有某种像这样的东西，然后在退化之后，我们有某种像这样的东西。

### [01:34:01–01:34:31] B564172-B566878

**EN (ASR draft).** So here's two different spectral networks with two different corresponding ways of abelianizing your connection. You can ask, how do those two abelianizations differ? So here, I'm getting some functions x gamma. Here, I'm getting some functions x prime gamma, which are the whole anomalies of this abelian connection upstairs. And the statement is that those two are different, but they're different in a computable way. And the way that they differ, they differ exactly by this map which appeared in the wall crossing formula, so this transformation.

**中译.** 所以这里是两套不同的谱网络，对应两种不同的把你的联络阿贝尔化的方式。你可以问：这两种阿贝尔化有什么不同？所以在这里，我得到一些函数 X_γ。在这里，我得到一些函数 X′_γ，它们就是上层这个阿贝尔联络的和乐。而结论是，这两者是不同的，但它们以可计算的方式不同。至于它们不同的方式，它们恰好相差这个曾出现在穿墙公式中的映射，也就是这个变换。

### [01:34:31–01:35:12] B567104-B571100

**EN (ASR draft).** So in this case, x prime gamma equals x gamma times 1 minus x gamma 0, where gamma 0 is the homology class of the thing that appeared in the middle. So the jump of the abelianized connection is exactly given by this k gamma. So here's the moment where we're explaining or re-encountering the same formula that appeared there. So that's a relatively easy computation. What's a little bit harder is what happens if you have this annulus of closed trajectories.

**中译.** 所以在这种情况下，X′_γ 等于 X_γ 乘以 (1 − X_{γ_0})〔整理者注：讲者此处口述把指数略去；精确式为 X′_γ=X_γ(1−σ(γ_0)X_{γ_0})^{⟨γ,γ_0⟩}，见中译讲记式 (6.9)〕，其中 γ_0 是出现在中间的那个东西的同调类。所以阿贝尔化后的联络的跃变恰好由这个 K_γ 给出。所以这里正是我们解释——或者说再次遇到——曾经在那里出现的同一个公式的时刻。所以那是相对容易的计算。稍微难一点的是，如果你有这个由闭轨构成的环带，会发生什么。

### [01:35:14–01:35:56] B571466-B575598

**EN (ASR draft).** But there, so there's a scheme for working it out. And when you work it out, you find that the jump there is exactly this k gamma now raised to the power of minus 2. so in general as we deform as we move around in parameter space the spectral network deforms and the jump of these functions these x gamma which before they were formal coordinates on some torus now they have a concrete meaning as the whole in the means of an abelian connection the statement is that that torus should be thought of as the torus of abelian connections and these transformations k gamma are just the jumps that occur when you try to abelianize a single fixed SL2C connection using different spectral networks.

**中译.** 但在那里，有一套把它算出来的方案。而当你把它算出来时，你会发现那里的跃变恰好是这个 K_γ 提升到 −2 次幂，也就是 K_γ^{−2}。所以一般地，当我们形变、当我们在参数空间里移动时，谱网络发生形变，而这些函数、这些 X_γ 的跃变——它们以前是某个环面上的形式坐标，现在则具有了具体含义，是阿贝尔联络的和乐——这里的陈述是：那个环面应当被看成阿贝尔联络的环面，而这些 K_γ 变换，不过是你尝试用不同的谱网络来阿贝尔化同一个固定的 SL(2,C) 联络时所发生的跃变。

### [01:35:59–01:36:44] B575922-B580178

**EN (ASR draft).** OK. So in particular, now, if I come back to the, so in each domain of this picture now, I have a particular spectral network up to isotopy and a particular way of abelianizing the connection. And so in each one of these domains, if I let my non-abelian connection vary continuously, these x-gammas parametrizing this abelian connection have to jump. And they jump by exactly this k-gamma. On the other hand, if we go around a closed loop, if we travel around a closed loop and come back to the original point, the x-gammas are defined by just a univalent procedure. So we have to return to the original function's x-gamma.

**中译.** 好。那么具体来说，现在如果我回到——在这幅图的每个区域里，我现在都有一个在同痕意义下特定的谱网络，以及一种特定的阿贝尔化该联络的方式。所以在这每一个区域里，如果我让我的非阿贝尔联络连续变化，这些用来参数化这个阿贝尔联络的 X_γ 就必须跃变。而它们恰好按照这个 K_γ 跃变。另一方面，如果我们绕一个闭合回路走一圈，如果我们沿着一个闭合回路走一圈并回到原来的点，X_γ 是由一个单值的过程定义的。所以我们必须回到原来那个函数的 X_γ。

### [01:36:45–01:37:29] B580590-B583542

**EN (ASR draft).** And that's exactly the wall-crossing formula which we wanted to explain. So the way we explained it is to find some concrete objects which actually transform by this funny-looking transformation, x-gamma. And then because those objects are univalently defined, when I go around a loop, I have to come back to the original objects. That's it. Okay. Okay, so... So the whole point was to explain this And the explanation is that if you lift it to the spread connection, it is just a statement that nothing changes.

**中译.** 这正是我们想要解释的穿墙公式。我们解释它的方式是去找到一些具体的对象，它们确实会按照这个看上去很古怪的变换 X_γ 来变换。然后，由于这些对象是单值地定义的，当我绕一条闭路走一圈时，就必须回到原来的那些对象。就是这样。好。好，那么……所以全部要点就是为了解释这一点。而解释在于：如果把它提升到〔听不清〕联络上，这只不过是在说，没有任何东西发生变化。

### [01:37:30–01:37:59] B585034-B587808

**EN (ASR draft).** That's right. That's right. So the statement is that if you study a single non-abelian connection or an SL2C connection, which varies continuously, that there's a procedure for relating it to an abelian connection. And that procedure is kind of forced on you if you try to study the WKB asymptotics. But even if you don't study the WKB asymptotics, there is this procedure. Now, that procedure depends on a choice of spectral network. And as you move around in the parameter space, the corresponding spectral network jumps.

**中译.** 对，没错。对，没错。所以，论断是这样的：如果你研究单个非阿贝尔联络，或者说 SL(2,C) 联络，并让它连续变化，那么有一种程序可以将它与一个阿贝尔联络联系起来。而如果你试图研究 WKB 渐近行为，这套程序在某种程度上是你不得不采用的。但即使你不研究 WKB 渐近行为，也存在这套程序。不过，这套程序依赖于谱网络的选择。而当你在参数空间中移动时，相应的谱网络会发生跳跃。

### [01:38:01–01:38:44] B588178-B592288

**EN (ASR draft).** And the jumps of the spectral network are exactly these k gammas that appeared in the wall-crossing formula. Yeah, that's the statement. so okay so what have I said so we were considering some counting problem that had to do with these special trajectories of quadratic differentials and what we found is that first of all they obey this this kind of universal wall crossing formula and moreover that if you want to explain that formula or if you want to see it arise in some natural way one way that it arises naturally is when you try to study the asymptotics of these families of SL2C connections that come from Hitchin equations.

**中译.** 而谱网络的跳跃，正是穿墙公式中出现过的那些 K_γ。对，这就是那个论断。好。那么，我刚才说了些什么呢？我们当时在考虑某个计数问题，它涉及二次微分的这些特殊轨线。而我们发现，首先，它们服从这种普适的穿墙公式；此外，如果你想解释这个公式，或者想看到它以某种自然的方式出现，那么它自然出现的一种途径，就是当你试图研究这些来自 Hitchin 方程的 SL(2,C) 联络族的渐近行为的时候。

### [01:38:46–01:39:12] B592626-B595102

**EN (ASR draft).** So that's just a kind of natural problem, which is, what if I wasn't just interested in SL2, but what if I was interested in SLk? Or more generally, it could be any lead group, but let's just start with SLk for k bigger than 2. And so here, following the exact same kind of strategy, you meet a new kind of counting problem, which so far hasn't been much explored. So these objects here, these special trajectories, are a kind of classically studied thing.

**中译.** 所以这只是一个颇为自然的问题：如果我不只对 SL(2) 感兴趣，而是对 SL(K) 感兴趣，会怎样？或者更一般地，它可以是任意李群，不过我们还是先从 K > 2 的 SL(K) 开始吧。于是在这里，遵循完全相同的策略，你会遇到一种新的计数问题，而这个问题迄今为止还没有被多少探讨过。那么，这里的这些对象，也就是这些特殊轨线，算是经典上已被研究过的一类东西。

### [01:39:12–01:39:42] B595234-B598072

**EN (ASR draft).** People in Teichmuller theory have studied them a lot. But the higher rank analog, which I'm now going to briefly tell you about, has been relatively little explored. So I think it's an interesting problem. OK, so let's just start again. So now I'm going to start with the Higgs field. And now make it SLK valued, so just a rank K matrix instead of rank 2. So now I'll define the spectral curve to be, again, just parametrized by the eigenvalues.

**中译.** 研究 Teichmüller 理论的学者们对它们已经研究得很多了。但高秩的类似情形——我现在要向各位简要介绍的——相对来说还很少有人探讨。所以我认为这是一个有趣的问题。好，那我们重新开始吧。现在我要从 Higgs 场讲起。这次让它取值于 SL(K)，也就是一个秩 K 矩阵，而不是秩 2 的矩阵。那么现在我要再次把谱曲线定义为仅由特征值来参数化的曲线。

### [01:39:42–01:40:21] B598290-B601950

**EN (ASR draft).** It's just parametrizing the eigenvalues of this Higgs field. So locally, one way of thinking about it is that giving the covering is the same as giving k just holomorphic 1-forms. Or more concretely, the Higgs field. Just take the eigenvalues of the Higgs field. That gives you k 1-forms, which vary holomorphically. Now globally, they have monodromy, so we don't get k global things. But locally, you have K1 forms. And now, so it seems, so in this work with Giotto and Moore, we've tried to generalize the whole WKB story that I just told you to this situation.

**中译.** 它参数化的就是这个 Higgs 场的特征值。因此，在局部，看待这件事的一种方式是：给出这个覆盖，等同于给出 K 个全纯一形式。或者更具体地说，就是给出 Higgs 场：只需取这个 Higgs 场的特征值。这就会给出 K 个一形式，它们全纯地变化。而在整体上，它们具有单值性，所以我们得不到 K 个整体的对象。但在局部，你有 K 个一形式。那么现在——看来——在与 Gaiotto 和 Moore 的这项工作中，我们尝试把我刚刚向各位讲述的整个 WKB 图景推广到这种情形。

### [01:40:22–01:41:02] B602270-B605968

**EN (ASR draft).** And it seems that it works. But the structure of the Stokes lines, so the structure of the analog of this spectral network will be more complicated than it was in the case K equals 2. so let me tell you let me give you now the definition analogous to this definition of the trajectories of quadratic differentials I'm going to give you the higher ranked version of those trajectories so as before we're going to fix a phase and now we'll define a network so the network is going to be made up of Stokes lines and let me first tell you what's the local structure of those Stokes lines so before they were the leaves of this foliation now I'll describe them by a differential equation

**中译.** 而看来这确实行得通。不过，Stokes 线的结构——也就是这个谱网络的类似物的结构——将会比 K = 2 的情形更复杂。所以让我告诉大家，让我现在就给出那个与二次微分的轨线定义类似的定义。我要给大家讲这些轨线的高秩版本。因此，和以前一样，我们将固定一个相位；现在我们来定义一个网络。这个网络将由 Stokes 线组成。首先让我告诉大家这些 Stokes 线的局部结构是怎样的。以前，它们是这个叶状结构的叶；现在我改用微分方程来描述它们。

### [01:41:02–01:41:30] B606236-B608774

**EN (ASR draft).** and they're not anymore leaves of a global foliation. Now they're going to be carrying some label labeled by two sheets, i and j. So in other words, two eigenvalues of this Higgs field. So you choose out any two eigenvalues and then you can write this differential equation. So it says that, well, it says this. So you take lambda i minus lambda j. That gives you some one form. And you have that one form when evaluated on your tangent vector, tangent vectors to your lines.

**中译.** 而它们不再是某个整体叶状结构的叶了。现在它们将带有某种标签，由 i 和 j 两层来标记。换句话说，就是这个 Higgs 场的两个特征值。所以你任取两个特征值，就可以写出这个微分方程。那么它说的是——嗯，是这样说的：你取 λ_i − λ_j。这就给出某个一形式。而你把这一形式作用在你的切向量上，也就是这些线的切向量上。

### [01:41:30–01:42:07] B609070-B612634

**EN (ASR draft).** should have phase theta. So that equation, that's a first-order equation, it defines for you, again, locally a foliation. You're taking the leaves of this foliation. But now globally, the different kinds of line can mix. And then, so now, the local structure around the branch points is going to be much the same as it was before. At each branch point, now the branch points are labeled by two sheets of the covering. So again, let me assume that I'm in the situation of simple ramification.

**中译.** 所得的值应当具有相位 θ。所以这个方程是一个一阶方程，它同样在局部为你定义了一个叶状结构。你取的是这个叶状结构的叶。但在整体上，不同类型的线可以相互混合。于是现在，分歧点附近的局部结构将与以前大致相同。在每一个分歧点处，这些分歧点现在都由覆盖的两层来标记。所以，还是让我假定自己处于简单分歧的情形。

### [01:42:07–01:42:41] B612754-B615924

**EN (ASR draft).** So we only have places where two sheets collide. Sorry, you have foliation on the spectral curve? No, there's no foliation on the spectral curve. Because here, the leaves of this foliation depend on a choice of two sheets. So if you like, it could be on some symmetric product. But I prefer to think of it just directly on this curve itself. so each of the branch points is a branch point labeled by two sheets, and the foliation with label i, j around this branch point is going to be much the same as it was before.

**中译.** 所以我们只会遇到两层相撞的位置。〔听众：抱歉，谱曲线上有叶状结构吗？〕不，谱曲线上没有叶状结构。因为在这里，这个叶状结构的叶依赖于对两层的选取。所以如果你愿意，也可以把它看作是在某个对称积上。但我更愿意直接把它想成就在这条曲线本身上。因此，每一个分歧点都是一个由两层标记的分歧点，而在这个分歧点附近，带有标签 i、j 的叶状结构将与以前大致相同。

### [01:42:41–01:43:08] B616138-B618732

**EN (ASR draft).** It has a kind of three-pronged singularity, and in particular, it has three distinguished trajectories which are going to be among our Stokes lines. So these Stokes lines are going to be solutions of this equation where i and j are the particular i and j that met at this branch point. And now, of course, globally, I would have a problem of trivializing this cover. So I'll write explicitly, in drawing this picture, I'll put an actual branch cut.

**中译.** 它具有一种三叉型奇点；特别地，它有三条特殊的轨线，它们将属于我们的 Stokes 线。所以，这些 Stokes 线将是这个方程的解，其中 i 和 j 就是在这个分歧点处相遇的那两个特定的 i 和 j。现在，当然，在整体上我会遇到如何把这个覆盖平凡化的问题。所以我要明确说明：在画这幅图时，我会实际画出一条分支割线。

### [01:43:08–01:43:32] B618874-B621064

**EN (ASR draft).** Then the Stokes lines, this one is labeled by i, j, this one is j, i, and this one is i, j again. So they alternate. And if you go through here, you cross a cut. So that's going to be the local picture. Each branch point is going to emit three of these Stokes lines. And then there's one further thing. The further thing, which is at first surprising, is so now you emit these lines, and just like before, you let them just travel around the curve, do whatever they want to do.

**中译.** 接着是 Stokes 线：这一条的标签是 i、j，这一条的标签是 j、i，这一条的标签又是 i、j。所以它们是交替的。而如果你从这里穿过去，就会跨过一条割线。这就是局部图像。每个分歧点都会发出三条这样的 Stokes 线。然后还有一点。这一点乍看之下令人惊讶：现在你发出这些线，然后就像以前一样，让它们沿曲线自由行进，想怎么走就怎么走。

### [01:43:32–01:43:55] B621262-B623424

**EN (ASR draft).** But sometimes, they're not anymore leaves of a global foliation. So it may happen that they would actually cross each other. And if they cross each other, if I have an i, j one and a j, k one that intersect, then the rule is going to be that they should give birth to a new one. So here I have i, j. Here I have j, k. And they cross each other. And in addition, we're going to generate a new line, a line of type IK.

**中译.** 但有时，它们不再是一个全局叶状结构的叶。因此可能出现这样的情况：它们实际上会彼此相交。而如果它们彼此相交——如果我有一条 (ij) 线和一条 (jk) 线相交——那么诞生规则就是：它们应当诞生出一条新线。这里我有一条 (ij) 线，这里我有一条 (jk) 线，它们彼此相交。此外，我们还要生成一条新线，一条类型为 (ik) 的线。

### [01:43:58–01:44:21] B623810-B626104

**EN (ASR draft).** So this is, in a sense, this is kind of an echo of something that occurred in the story of two-dimensional wall crossing a long time ago. It is essentially by that formula, exactly. So, yeah, somehow in the abelianization procedure, it's exactly this formula which is forcing you to give birth to these lines. But this had actually, recently we learned that this had actually been studied before. So people in WKB had noticed this phenomenon.

**中译.** 所以，在某种意义上，这是很久以前二维穿墙的故事中出现过的某种东西的回声。本质上正是那个公式在起作用，确实如此。因此，可以说，在阿贝尔化过程中，正是这个公式在迫使你诞生出这些线。不过，最近我们才了解到，这一点其实以前就已经被研究过。所以，做 WKB 的人已经注意到了这个现象。

### [01:44:24–01:44:52] B626424-B628744

**EN (ASR draft).** OK, so that's the definition of the spectral network. The spectral network is you just shoot these three lines out of each branch point, and then you let them do whatever they want to do. But when they cross, so you let them evolve according to this differential equation. But when they cross, you have to give birth to new ones. And now, so here's an example of what this procedure might look like. So here I took the case of just a threefold cover.

**中译.** 好，这就是谱网络的定义。谱网络就是：你从每个分歧点射出这三条线，然后任由它们自行发展。你让它们按照这个微分方程演化；而当它们相交时，你就必须诞生出新的线。现在，这里有一个例子，展示这一过程可能是什么样子。这里我取的是三重覆叠的情形。

### [01:44:52–01:45:14] B629234-B631126

**EN (ASR draft).** So this is a Higgs field on a rank 3 bundle. And I took the curve to be, again, the only things I can plot really are, take CP1. So here it's stereographic coordinates, but all this, and we put all the singularities. So it's a Higgs field with singularities, and the singularities are at those three blue dots. And I chose it so that the covering has a total of six branch points. Those are the six Xs that you see here.

**中译.** 这是一个秩 3 丛上的 Higgs 场。我再次把曲线取为——毕竟我真正能画出来的只有——就取 CP¹。这里用的是球极投影坐标，大致是这样，然后我们把所有奇点都放进去。所以这是一个带奇点的 Higgs 场，奇点位于那三个蓝点处。而且我做的选取使得这个覆叠总共有六个分歧点。也就是你们在这里看到的六个叉号。

### [01:45:15–01:46:10] B631530-B636968

**EN (ASR draft).** And what you see is that the thing, at least in this particular example, the behavior is it's defined by a priori it's a totally crazy procedure but at least here the behavior is actually reasonably well under control so the trajectories travel around when they collide they can give birth to new trajectories but eventually all the trajectories get attracted down to these singularities this would be what fetching system the sphere with three mark points yeah right exactly it's SL3 a sphere with three mark points and with singularities of the most generic kind at those three points so first order poles with generic eigenvalues at the three points so so okay so so this at least in this particular example the behavior is a lot

**中译.** 你们看到的是，至少在这个具体例子中，这个程序先验地看完全是疯狂的，但其行为至少在这里实际上相当可控：轨线到处行进，碰撞时可以诞生出新的轨线，但最终所有轨线都会被吸引到这些奇点。〔听众：〕这会是那个 Hitchin 系统吗——带有三个标记点的球面？〔讲者：〕对，没错。这是 SL(3,C) 的情形：一个带有三个标记点的球面，其三个点处的奇点都属于最一般的类型，也就是一阶极点，并且在这三个点处具有泛型特征值。所以……好……那么，至少在这个具体例子中，其行为在很大程度上……

### [01:46:10–01:46:49] B637094-B640450

**EN (ASR draft).** like what we had for the trajectories of quadratic differentials now it's an unfortunate fact that not every example is is uh um is so well behaved but at least there are some in so in general it may be that this procedure defines for you actually a dense set of trajectories um and in that case we just have to we just have to live with that um but at least there are there are many good examples in which it's really like what we had for the quadratic differentials um so this is the object that we this is the object that you study, this is the object that gives rise to the Stokes phenomenon in these higher-rank examples.

**中译.** ……类似于我们之前处理二次微分轨线时的情形。不过，遗憾的是，并非每个例子都表现得这么好，但至少有一些例子确实如此。一般而言，这一过程实际上可能为你定义出一组稠密的轨线，而在那种情况下，我们也只能接受这一点。但至少有许多好的例子，其情形确实就像我们处理二次微分时那样。所以，这就是我们——也是你——所要研究的对象；正是这个对象在高秩的这些例子中引发了 Stokes 现象。

### [01:46:50–01:47:16] B641074-B643492

**EN (ASR draft).** OK. So is it true that any trajectory is going to a pole? I believe it is true. So as I say, there are really no theorems about this. Experimentally, I believe that it's true that if you have the poles, that every trajectory will wind up at a pole. The problem is that they may collide many, many times with other guys on the way. They may give birth to new things, and you have sort of an infinite regress of these new things being created.

**中译.** 好。〔听众：〕那么，是否每条轨线都会趋向一个极点？〔讲者：〕我相信是这样。正如我所说，关于这一点其实并没有真正的定理。从实验上看，我相信如果你有这些极点，每条轨线最终都会到达一个极点。问题在于，它们在途中可能会与其他轨线碰撞很多很多次。它们可能会诞生出新东西，于是这些新东西的不断产生就形成了一种无穷倒退。

### [01:47:16–01:47:46] B643656-B646502

**EN (ASR draft).** We first thought that this can't happen, but it now seems that it actually does happen. It does happen, but still, there's sort of open sets in parameter space where it doesn't. And so you may just consider those open sets as a way of getting started. And there are some examples in which it never happens. There are some parameter spaces where it doesn't happen anywhere. OK, so now, as before, just as before, we could study the solutions of Hitchin equations and the corresponding families of flat connections. And just as before, the asymptotics are going to be controlled by a kind of abelianization.

**中译.** 我们起初以为这不会发生，但现在看来它确实会发生。它确实会发生；不过，参数空间中仍然存在某些开集，在其中它不会发生。所以，你也不妨把这些开集当作着手研究的起点。有些例子中它从不发生；有些参数空间中，它则处处都不发生。好，那么现在，和以前一样，就像以前一样，我们可以研究 Hitchin 方程的解以及相应的平坦联络族。而且和以前一样，其渐近行为将由一种阿贝尔化来控制。

### [01:47:46–01:48:16] B646696-B649454

**EN (ASR draft).** So you express the monodromes of an SLK connection downstairs in terms of some simpler quantities, which are holonomies of an abelian connection upstairs over the spectral cover. The point is we're solving now the same equation of the nabla S equals 0. The connection is SL3. SL3 or SLK, yeah. That's OK. That's OK. We look in WKB. We're not solving exactly. We want to look in WKB. Well, we are solving it exactly.

**中译.** 于是，你把底曲线 C 上 SL(K,C) 联络的单值性，用谱覆叠上某些更简单的量来表达，也就是谱覆叠上一个阿贝尔联络的和乐。关键在于，我们现在解的是同一个方程 ∇S = 0。这个联络是 SL(3,C) 的。SL(3,C) 还是 SL(K,C)，对。这没问题。这没问题。我们在 WKB 下看。我们不是在精确求解。我们想在 WKB 下看。嗯，我们是在精确地解它。

### [01:48:16–01:48:50] B649654-B652924

**EN (ASR draft).** The statements that we derive from this are exact statements. The statement, this formula that expresses the monodromy in terms of the monodromies of an abelian connection, that's an exact formula. You derive that formula. What leads you to consider that particular construction, the motivation is that you're interested in studying WKB asymptotics. But no, the point is that there really exist actual solutions that have those asymptotics. So the formula is an exact, this relation between the monodromy downstairs and the monodromy upstairs is an exact relation.

**中译.** 我们从这些推出的命题都是精确的命题。这个命题——这个用阿贝尔联络的单值性来表达单值性的公式——是一个精确的公式。你推导出那个公式。是什么促使你考虑那个特定的构造？其动机是你有兴趣研究 WKB 渐近行为。但不对，关键在于确实存在具有那些渐近行为的实际解。所以这个公式是精确的——底层的单值性与上层的单值性之间的这一关系是一个精确的关系。

### [01:48:54–01:49:19] B653446-B655670

**EN (ASR draft).** And then again, we have the same kind of story that we had in the rank 2 case. When this network, so you have this network that gives you this network of Stokes lines controlling the zeta goes to zero asymptotics. And when this network jumps, so now, again, we can ask, suppose I vary parameters, how does the network change? And the network's topology may jump. And at that moment, these x gammas also jump.

**中译.** 于是同样，我们又有了与秩 2 情形中相同的那类叙述。这个网络——也就是说，你拥有这个网络，它给了你一个由 Stokes 线构成的网络，控制着 ζ→0 时的渐近行为。而当这个网络跳跃时，我们现在又可以问：假设我改变参数，网络会怎样变化？网络的拓扑可能会跳跃。而在那一刻，这些 X_γ 也会跳跃。

### [01:49:20–01:49:47] B656004-B658640

**EN (ASR draft).** But as before, the cool thing is you can study very generally what will be the form of the jump. And you find, just as in the rank 2 case, that they're always controlled by these kind of transformations that appeared in the Kinsevich-Seubleman formula. It is the same K. It is the same K. Because, I mean, after all, this K, as it was defined by Kinsevich and Seubleman, was just an automorphism of a torus.

**中译.** 但和以前一样，很妙的一点在于，你可以非常一般地研究跳跃将采取什么形式。你会发现，正如在秩 2 情形中一样，这些跳跃总是由出现在 Kontsevich–Soibelman 公式中的那类变换所控制。是同一个 K。是同一个 K。因为我的意思是，毕竟，这个 K 按照 Kontsevich 和 Soibelman 的定义，只不过是一个环面的自同构。

### [01:49:48–01:50:34] B658850-B663170

**EN (ASR draft).** So, you know, a birational transformation of a torus. Right, now we have a K-fold cover. But again, we're just studying C-star connections over that K-fold cover. So that's still a torus, just a torus of larger dimension. and so no it's really exactly the same formal structure as there was in the case of rank 2 connections is there a way to understand this procedure I mean I believe the addition is a very rough procedure I mean I would say that you would go from sln to sln-1 sln-1-2 no yeah so I'm sorry that I didn't include sort of more about exactly how you do this I've said it in a slightly rough way, but it's an absolutely precise thing.

**中译.** 所以，你知道，就是一个环面的双有理变换。对，现在我们有一个 K 重覆叠。但同样，我们只是研究那个 K 重覆叠上的 C^× 联络。所以那仍然是一个环面，只是一个维数更大的环面。因此，不——它确实与秩 2 联络的情形中的形式结构完全相同。〔听众：〕有没有办法理解这个过程？我的意思是，我认为〔听不清〕是一个非常粗糙的过程。我是说，我会说你会从 sl_n 到 sl_{n-1}，从 sl_{n-1} 再到 sl_{n-2}……不，嗯。〔讲者：〕所以，很抱歉，我没有多讲一点究竟怎样做到这一点。我讲得有点粗糙，但这是一件绝对精确的事情。

### [01:50:34–01:50:58] B663450-B665508

**EN (ASR draft).** I mean, it's a... I mean, is there a way just to simplify first? I mean, you have your SLK connection, so is there a way to construct a cover where you have SLK minus one connection? I mean, all the levies of all the parabolic... Okay, so there's something like that that'll happen if you consider a point of the Hitchin base, which is very special. So, like, imagine that you consider, like, the case of GL N1, N2.

**中译.** 我的意思是，它是一个……我的意思是，有没有办法先简化一下？我的意思是，你有一个 SL_K 联络，那么有没有办法构造一个覆叠，使你在它上面有一个 SL_{K-1} 联络？我的意思是，所有抛物子群的所有 Levi 子群……〔讲者：〕好，所以如果你考虑 Hitchin 底的某个非常特殊的点，就会有某种类似那样的情况发生。比方说，想象你考虑的是 GL(N_1,N_2) 的情形。

### [01:50:59–01:51:28] B665908-B668616

**EN (ASR draft).** Then you can reduce the thing to GL N1, What you have to do is consider some very special points of the Hitchin base, where the spectral cover has kind of N1 sheets together, where it's a non-reduced thing that's like N1 copies. So then there is a kind of stepwise version of the thing. OK, so now the formal story is just exactly the same as it was before, except, so now the jumps that you get, before I can totally classify what happened.

**中译.** 然后你可以把这件事化约到 GL(N_1)。你要做的是考虑 Hitchin 底的某些非常特殊的点；在那些点上，谱覆叠有某种 N_1 个叶层聚在一起，那里是一个非约化的对象，就好比是 N_1 个副本。于是，这件事就有了一种逐步推进的版本。好，那么现在，形式层面的叙述与以前完全一样，只不过——现在你得到的这些跳跃——以前我是能够对发生的情况作出完全分类的。

### [01:51:28–01:52:01] B668824-B671610

**EN (ASR draft).** The classification was you could have these saddle connections are these closed loops and nothing else. Now, in this higher rank situation, the classification of possible typologies is somehow much, much more complicated. So let me show you the first new thing. So here's a situation. This is, again, in rank k equals 3. And I'm just saying this little cluster of three branch points. And here we see the following thing happen. So right now, the topology jumps.

**中译.** 分类的结果是：你只可能有这些鞍连接或这些闭环，别的什么都没有。而现在，在高秩情形下，可能的拓扑类型的分类不知怎么地要复杂得多得多。那么让我给你们展示第一个新东西。这里有这样一种情形。这又是在秩 k=3 的情形中。我这里只给出由三个分支点组成的一小簇。这里我们看到如下现象发生：就在此刻，拓扑发生了跳跃。

### [01:52:01–01:52:29] B672100-B674822

**EN (ASR draft).** And so the new object that appeared at that critical moment was an object that looks like this. So we've got these three branch points. At each of these branch points, some pair of sheets is coming together. So here, it's the pair 1, 2, and it's emitting a 1, 2 trajectory. At the next one, it's a pair 1, 2, 3. At the last one, it's the pair 3, 1. And there's some critical moment.

**中译.** 所以，在那个关键时刻出现的新对象，是一个看起来像这样的对象。我们有这三个分支点。在每个分支点上，都有一对叶层汇合在一起。比如这里，是 (1,2) 这一对，它正射出一条 (1,2) 轨线。在下一个分支点上，是 (2,3) 这一对。在最后一个分支点上，是 (3,1) 这一对。并且存在某个关键时刻。

### [01:52:30–01:52:52] B675016-B677092

**EN (ASR draft).** The critical moment is the moment when these three trajectories come together at a common point, and they make this kind of three-string network. And that three-string network is the object that's kind of responsible for this jump in the topology. So now we're finding a new kind of invariance. The invariance that count these jumps, this isn't the kind of object that contributes. This is a new kind of object that contributes to these invariants.

**中译.** 关键时刻就是这三条轨线汇聚于同一点的那一刻，它们构成了这样一种三叉树状网络。而这一三叉树状网络，可以说是造成这次拓扑跳跃的对象。所以现在，我们发现了一种新的不变量。用来计数这些跳跃的不变量——正是这类对象会作出贡献。这是一种会为这些不变量作出贡献的新型对象。

### [01:52:53–01:53:38] B677376-B681354

**EN (ASR draft).** But that's not the only new kind of object. So once you allow that topology, you have to allow much more general. Well, you just study this thing and you see what you get. But it doesn't include just that. It includes, certainly you could have a more general kind of tree. You could have something like this. You could have something with five vertices. You could have something where you attach a loop to it um at this moment i can't remember how to oh yeah so you can have something where you attach a loop to it like this um there's there's sort of arbitrarily complicated structure in this problem um but it seems to be just forced on you i mean if you want to study

**中译.** 但这并不是唯一的新对象类型。因此，一旦你允许那种拓扑，你就必须允许一般得多的情况。嗯，你只要研究这个东西，就会看到会得到什么。但它并不只包含那一种情形。它当然还包括：你可以有更一般的一类树。你可以有像这样的东西。你可以有带五个顶点的东西。你可以有在它上面粘一个环的东西——嗯，这会儿我想不起该怎么——哦，对，所以你可以有像这样在它上面粘一个环的东西。嗯，在这个问题里，有某种任意复杂的结构。但它似乎就是强加于你的。我的意思是，如果你想研究……

### [01:53:38–01:54:07] B681816-B684496

**EN (ASR draft).** the slk version of this story that's what the story is um uh and so in particular let me show you one particularly sort of crazy thing. Oh, yeah. So this is the picture that I just drew. So this is the sort of before and after picture of this spectral network. And so this one, if you work it out, by the way, this one contributes just one. And invariant only equals one. So it's really just like the saddle connections.

**中译.** ……这个故事在 sl_k 情形下的版本，事情就是这个样子。嗯，呃，所以特别地，让我给你们看一个特别疯狂的东西。哦，对。这就是我刚才画的那幅图。那么这是这个谱网络大致的“之前”和“之后”的图景。顺便说一下，如果你把它算出来，这一个只贡献 1。而不变量也仅仅等于 1。所以它真的就和鞍连接一样。

### [01:54:10–01:54:31] B685054-B686892

**EN (ASR draft).** So in general, you get sort of much, much more crazy things. So here's a sort of exotic thing which happens already for k equals, in the SL3 story. So this picture is drawn on the cylinder, so you should identify the left and right sides. You can have a combination of trajectories, which looks like this. So this is the locus along which the trajectories are kind of hitting each other head to head.

**中译.** 所以一般来说，你会得到复杂得多、也疯狂得多的东西。所以这里有一种颇为奇特的现象，在 SL(3,C) 的情形（即 K=3）里就已经出现了。这幅图画在一个柱面上，因此应当把左右两边等同起来。你可以有某种轨线的组合，看起来就像这样。所以这是这样一条轨迹：沿着它，各条轨线有点像是迎头撞上彼此。

### [01:54:31–01:54:59] B687192-B689832

**EN (ASR draft).** And in this case, you go away and you calculate the procedure for calculating the jump of the abelianization map. And you just calculate it in this case. And what you find is that it is indeed given in this same formula, k gamma to the power omega of gamma. But now it contributes not just to omega of gamma. So here, corresponding to this picture, there's some homology class, which you get, again, by lifting these trajectories to the spectral curve.

**中译.** 在这种情况下，你回过头去，按计算阿贝尔化映射跃变的步骤来算。然后你只需在这个情形里实际算一算。你会发现，它确实由同一个公式给出，即 K_γ^{Ω(γ)}。但如今它贡献的不只是 Ω(γ)。所以在这里，对应于这幅图，存在某个同调类；你同样可以通过把这些轨线提升到谱曲线上来得到它。

### [01:54:59–01:55:34] B689976-B693088

**EN (ASR draft).** And what you get here is invariance not just for that homology class, but also for all the multiples of that homology class, which are exponentially growing. So the story in this higher rank case seems to be somehow much more intricate and much less explored. Nevertheless, the same sort of formal story that I told you for proving the wall-crossing formula works equally well in this situation. And so this thing, in fact, that's how we extract these invariants.

**中译.** 而这里你得到的不变量，不仅针对那个同调类，也针对该同调类的所有倍数，而这些倍数呈指数增长。因此，在高秩情形下，这套故事似乎更为错综复杂，而且远未被充分探索。尽管如此，我之前讲过的、用来证明穿墙公式的那套形式上的论证，在这种情形下同样适用。所以事实上，我们正是用这套东西来提取这些不变量。

### [01:55:34–01:56:09] B693456-B696752

**EN (ASR draft).** And so the wall-crossing behavior of these new numbers is still completely captured by this wall-crossing formula. So in particular, this sort of complicated sequence of invariants that I just showed you a slide ago also could have been derived, in principle, just from the wall-crossing formula. So here, it's wall-crossing between two things that have inner product 3. So you have two things, column gamma 1 and gamma 2. You consider this simple product of transformations, And now you try to rewrite it as a product in the opposite order.

**中译.** 因此，这些新数的穿墙行为仍然完全由这个穿墙公式所刻画。特别地，我前一页幻灯片刚给你们看的那类复杂的不变量序列，原则上也本可以仅从穿墙公式推导出来。所以这里讨论的是两个内积为 3 的对象之间的穿墙。这里有两个对象，不妨称之为 γ₁ 和 γ₂。你考虑这个简单的变换乘积，现在试着把它改写为按相反次序排列的乘积。

### [01:56:09–01:56:46] B696908-B700510

**EN (ASR draft).** And you find an incredibly complicated thing. But in particular, in the middle of that thing, so there's a bunch of dots here for things that I'm not writing. But in the middle of that thing, you find this product of transformations with exactly these coefficients. So there's some new counting problem here, which is still part of this whole Donaldson-Thomas invariant structure, but which is able to give you fairly complicated stuff. OK. OK, so let me just sum up.

**中译.** 你会发现一个极其复杂的东西。但特别地，在那个东西的中间——这里有一串点，代表我没有写出来的各项——你会找到这个变换乘积，它的系数恰好就是这些。所以这里存在某个新的计数问题，它仍然属于整个 Donaldson–Thomas 不变量的结构，却能够给你相当复杂的东西。好。好，那让我来总结一下。

### [01:56:46–01:57:21] B700634-B703840

**EN (ASR draft).** So I told you in the beginning what this wall-crossing phenomenon is, where it came from in physics. I didn't tell you much. And then I described some particular examples. For a particular physical theory, the whole story becomes very geometric. And so we studied wall crossing for the special trajectories of quadratic differentials, and then more generally for the generations of these new objects, which we're calling spectral networks. So they both come sort of equally naturally from quantum field theory.

**中译.** 所以我一开始告诉过你们穿墙现象是什么，它在物理中从哪里来。我没有讲太多。然后我描述了一些具体的例子。对于一个特定的物理理论，整个故事变得非常几何化。于是我们研究了二次微分的特殊轨线的穿墙，然后更一般地，研究了这些新对象的推广——我们称之为谱网络。因此，可以说它们两者都同样自然地源于量子场论。

### [01:57:21–01:57:46] B704110-B706362

**EN (ASR draft).** And so in each case, one way to think about the objects which you're trying to count is they have something to do with the asymptotics of the monodromy for this system of linear differential equations with a small parameter. And from that point of view, the wall-crossing formula, you know, once you sort of absorb this way of thinking about the story, the wall-crossing formula becomes something which is actually just automatic. It's sort of a consistency condition for the whole story to work.

**中译.** 因此，在每一种情形里，看待你想要计数的那些对象的一种方式，是认识到它们与某个带小参数的线性微分方程组的单值性的渐近行为有关。而从这一观点看，你知道，一旦你吸收了这种思考整个故事的方式，穿墙公式就变成了某种实际上自动成立的东西。它算是让整个故事得以成立的一个相容性条件。

### [01:57:46–01:58:14] B706652-B709292

**EN (ASR draft).** So as I said, the special trajectories of quadratic differentials are a kind of well-studied subject, although I think the statement that they have this wall-crossing phenomena, the statement that they obey the wall-crossing formula hadn't been noticed before. So now that story is somehow connected to this theory of Donaldson-Thomas invariance. And then there's this new theory for higher rank about which essentially almost nothing is known so far, which I sort of hope to advertise a little bit as an interesting thing.

**中译.** 所以正如我所说，二次微分的特殊轨线算是一个研究得相当充分的课题，不过我认为，它们具有这种穿墙现象这一陈述，以及它们服从穿墙公式这一陈述，以前并没有被人注意到。所以如今，这套故事以某种方式与 Donaldson–Thomas 不变量的理论联系了起来。接着还有这门关于高秩的新理论，迄今为止对它的了解基本上几乎为零；我多少希望把它作为一个有趣的东西稍作宣传。

### [01:58:14–01:59:26] B709440-B716418

**EN (ASR draft).** OK. That's it. So thank you. I would have many comments, but let me just begin with the last one. In fact, the Japanese school of exact WKB theory have studied this higher K problem quite a lot. Oh, okay, great. So I knew that they... Okay, so... Great, so... I don't understand completely what they get, but there exists voluminous literature. Great, so then correct this. So I, so far, don't know very much, and by connecting with these guys perhaps I learned something yeah, thank you I think more about other questions any clue what is this omega in the question of quantization of fiction so far I don't understand the relation between this story but it's very similar what you're doing, you're almost quantizing the fiction

**中译.** 好。就到这里。谢谢。听众：我本来有很多话要说，不过就先从最后一点讲起吧。事实上，日本的精确 WKB 学派对高秩问题已经研究得相当多了。讲者：哦，好，太好了。这个我知道他们……好，那么……太好了，那么……我并不完全理解他们得到了什么，但相关文献确实很多。太好了，那我在此更正一下：到目前为止，我懂的并不多；通过与这些人建立联系，或许我能学到一些东西。听众：好，谢谢。〔串话，听不清〕我想就其他问题再多谈一点。提问者：在 Hitchin〔听不清〕量子化的问题里，这个 Ω 是什么，有什么线索吗？讲者：到目前为止，我还不知道这个故事与它有什么关系。提问者：但这与您正在做的事情非常相似——您几乎是在把 Hitchin〔听不清〕量子化。

### [01:59:26–01:59:52] B716604-B719100

**EN (ASR draft).** Yeah, yeah, so I mean, so yeah, no doubt these things have some role to play in the story of the quantization, but so far I don't know what it is. Okay, I have another question then. In WKB theory you have a small parameter, but it's not clear, you have a symmetry between zero and infinity and this eta, and it's not clear how it connects to general WKB. Right, OK, that is a great question.

**中译.** 是，是，我的意思是，是，这些东西无疑要在量子化的故事中扮演某种角色，但到目前为止，我还不知道那是什么。好，那么我还有一个问题。在 WKB 理论中你有一个小参数，但这里并不清楚：你在 0 与无穷远之间有一种对称性，还有这个 η〔听不清〕，而且不清楚它如何与一般的 WKB 理论联系起来。对，好，这确实是个很好的问题。

### [01:59:52–02:00:01] B719266-B719914

**EN (ASR draft).** So I mean, the things that arose for us in physics kind of automatically came in this very particular form, these very particular families that have the symmetry between 0 and infinity.

**中译.** 所以我的意思是，那些在物理中出现在我们面前的东西，多少是自动地以这种非常特殊的形式出现的，也就是这些非常特殊的族，它们具有 0 与无穷远之间的对称性。

### [02:00:00–02:00:45] B720000-B724426

**EN (ASR draft).** Now, of course, the structures that we find look a lot like the structures that people in WKB have studied before, and there they study it without that restriction. So I don't know whether, I mean, here I was describing a pretty detailed thing about precise formulas for the asymptotics of the monodromy. I don't know, so the proof that the, so we gave an argument for why these local solutions exist. and in that argument we use the fact that the thing has this symmetry so it's a priori possible that the results that I told you really only hold for the special class of things that come from Hitchin systems or it might be that it works for every family I just don't know

**中译.** 〔讲者〕当然，我们发现的这些结构看起来与 WKB 领域的人过去研究过的结构非常相似，只是他们在那里研究时没有那个限制。所以我不知道——我的意思是，我在这里一直在讲相当细致的内容，涉及单值性渐近行为的精确公式。我不知道那个证明……我们给出了一个论证，说明这些局部解为什么存在；而在那个论证中，我们用到了这个对象具有这种对称性这一事实。所以先验地看，有可能我告诉你们的这些结果真的只对那类来自 Hitchin 系统的特殊对象成立，也可能它对每一个族都成立。我就是不知道。

### [02:00:45–02:01:21] B724518-B727942

**EN (ASR draft).** Does the abelianization map depend on the fact that it has this special form? Well no, the abelianization thing is a totally general thing which you can do as soon as someone gives you a spectral network and as soon as someone gives you a... Would that be the same? Would you get the same thing if you used any complex that we could be a problem with the same? Yeah, I think you could formulate that whole procedure. You could indeed formulate that whole procedure without the structure in infinity.

**中译.** 〔听众〕阿贝尔化映射是否依赖于它具有这种特殊形式这一事实？〔讲者〕嗯，不。阿贝尔化这件事完全是普遍适用的：只要有人给你一个谱网络，只要有人给你一个……〔听众〕那会是一样的吗？如果使用任意复〔听不清〕，得到的会是同样的东西吗？〔听不清〕〔讲者〕是的，我想你可以把整套程序表述出来。你确实可以完全不需要无穷远处的那个结构，就表述整套程序。

### [02:01:22–02:01:57] B728296-B731586

**EN (ASR draft).** But would you get the same dealing with this map, would it be the same map? It would be the same map, yeah. But you have the sign sigma, which was minus in your case, and in general it is not, no? The sign, no, we've worked out that sign. So that, I mean, that sign ultimately has to do with a tricky thing in WKB, so I told you that when you have a flat connection, you abelianize it by a flat connection over the spectral cover. But actually, yeah, I should have said, so the most canonical thing to get is not exactly a flat connection over the spectral cover.

**中译.** 〔听众〕但处理这个映射时，得到的结果会是一样的吗？它会是同一个映射吗？〔讲者〕会是同一个映射，是的。〔听众〕但你们有一个符号 σ，在你们的情形中它是负号，而一般情况下并非如此，不是吗？〔讲者〕这个符号——不，我们已经算出了那个符号。所以，我的意思是，那个符号最终与 WKB 中一件棘手的事情有关。所以我告诉过你们：当你有一个平坦联络时，你通过谱覆叠上的一个平坦联络来把它阿贝尔化。但事实上——对，我本该说明——能得到的最典范的对象，并不恰好是谱覆叠上的一个平坦联络。

### [02:01:57–02:02:25] B731716-B734398

**EN (ASR draft).** What it rather is is a flat connection which has holonomy minus one around the branch points. So the set of those things is a torsor over the set of flat connections, but it has this little minus one. Now, in many examples, you're able to avoid that. You're able to get rid of that sign. But the process of getting rid of that sign introduces this sigma gamma somewhere else. So you can either work with these twisted flat connections, flat connections which have this minus one everywhere, and then everything is totally canonical.

**中译.** 〔讲者〕更确切地说，它是一个绕分歧点的和乐为 −1 的平坦联络。所以这类对象构成的集合，是平坦联络集合上的一个扭子（torsor），只不过它带有这个小小的负一。现在，在许多例子中，你能够避开这一点，能够把这个符号消掉。但消掉这个符号的过程会在别处引入这个 σ(γ)。所以你可以选择使用这些扭曲平坦联络——也就是处处带有这个 −1 的平坦联络——这样一来，一切就完全是典范的了。

### [02:02:25–02:03:15] B734526-B739322

**EN (ASR draft).** yeah exactly so in WKB this is known this is a well-known thing but it occurs generally in this abelianization process even if you don't think about it as WKB that sign is just in there if you want to get rid of that sign and just deal with ordinary flat connections you can do it but the price you pay is this little sigma of gamma yeah one more comment please you started by saying that all of this was a sort of annoying detail ah yes in a way I completely agree with you that for second order differential equations indeed it can be bypassed so there's a more efficient way of completely avoiding this whole scheme so I wonder perhaps in your problem

**中译.** 〔归属不明〕是的，完全正确。〔讲者〕所以在 WKB 中，这是已知的，是一件众所周知的事情；但即使你不把它看作 WKB，它也会普遍地出现在这个阿贝尔化过程中。那个符号就在其中。如果你想消掉那个符号，只和普通的平坦联络打交道，你可以这么做，但你要付出的代价就是这个小小的 σ(γ)。〔归属不明〕是的。〔听众〕请允许我再提一点。您一开始说，所有这一切在某种程度上都像是恼人的细节。〔讲者〕啊，是的。在某种意义上，我完全同意你的看法：对于二阶微分方程，确实可以绕过这一点。所以有一种更高效的办法，可以完全避开这整套方案。〔归属不明〕所以我在想，也许在你的问题里……

### [02:03:15–02:03:45] B739526-B742504

**EN (ASR draft).** it might also help yeah I don't know our interest in these structures was of course partly motivated by WKBU but partly not, uh, um, uh, so yeah. If it turns out that this stuff is not necessary for WKB, I mean, that, that's okay with me, uh, uh, but, uh, uh, yeah. If you do the higher genus in CP1, let's say it takes the torus. Yeah. With one marked point or something. Yeah.

**中译.** 〔归属不明〕它或许也会有所帮助。〔讲者〕是啊，我不知道。当然，我们之所以对这些结构感兴趣，部分动机来自 WKB，但部分并不是，呃……所以，是的。如果最终发现 WKB 并不需要这套东西，我是说，那……那我也觉得没关系，呃……不过，呃……是的。〔听众〕如果考虑更高亏格的情形，而不是 CP1——比方说取环面，〔讲者〕是的。〔听众〕再带一个标记点之类的？〔讲者〕是的。

### [02:03:45–02:04:10] B742520-B744932

**EN (ASR draft).** People know that there are relations. I mean, in some other quantization of features, there is a relation between torus with one marked point in a sphere with four, four, four. Do you see those things here? Or you don't study the higher genus case? The higher genus case, we've done a little bit. I mean, we certainly did study that particular case of a torus with one puncture for SL2. Do you see that somehow the problem is the same as a sphere with four marked points?

**中译.** 〔听众〕大家知道，这些对象之间是有关系的。我的意思是，在另一种〔听不清〕的量子化中，带一个标记点的环面与一个四……四……四……的球面之间存在关系。你在这里看到这些了吗？还是说，你们不研究高亏格情形？〔讲者〕高亏格情形我们做过一点。我的意思是，对于 SL(2)，带一个穿孔的环面这个特例我们当然研究过。〔听众〕你是否看出，这个问题在某种意义上与带四个标记点的球面是同一回事？

### [02:04:12–02:04:41] B745238-B747890

**EN (ASR draft).** Well, there's some relation. I mean, in the limit where you take the residues to be some specific residues for the sphere with four punctures. I mean, just regular singularities. Yeah, you take regular singularities for both, but then I think you have to impose some further relation before they become the same. I mean, there's one thing that I know, which is that the moduli of SL2C flat connections on the four punctured sphere is, if you write it concretely, it's like an affine cubic surface.

**中译.** 〔讲者〕嗯，是有某种关系。我的意思是，在某个极限下，对四穿孔球面，把留数取成某些特定值。〔听众〕我的意思是，只是正则奇点。〔讲者〕对，两边都取正则奇点，但我觉得，还得再施加某种进一步的关系，二者才会变成同一个东西。我的意思是，有一件事我是知道的：四穿孔球面上 SL(2,C) 平坦联络的模空间，如果你把它具体写出来，它就像一个仿射三次曲面。

### [02:04:41–02:05:06] B748156-B750560

**EN (ASR draft).** But more precisely, if you fix the eigenvalues of monodromy around the four points, you get a- You have to fix the friction not there, but you can recalculate. So this is a relation where n equals 2 star n f equals 4. Yes. Right, if you put some restriction on the... So then the affine cubic surface, I mean, for the torus with one puncture, there's also an affine cubic surface with some special parameter.

**中译.** 〔讲者〕更准确地说，如果你固定住绕这四个点的单值性的特征值，就会得到一个——〔归属不明〕你得把〔听不清〕固定住，不是在那儿，不过你可以重新计算。所以这里的关系是 N=2*、N_f=4（四味）？〔归属不明〕对。如果对……施加某种限制……〔讲者〕那么这个仿射三次曲面，我的意思是，对于一孔环面，也有一个带某个特殊参数的仿射三次曲面。

### [02:05:07–02:05:52] B750714-B755052

**EN (ASR draft).** So in that sense, the moduli spaces are the same. I haven't thought about whether the abelianization procedure is also the same, although I guess it probably is. sometimes it is possible to refine WKB by some non-perturbative corrections can you comment? I mean I think in a sense in a sense the Stokes lines that we're drawing are exactly the kind of non-perturbative corrections that you need I don't have a direct comment but But I mean, the formulas that we write ultimately are sort of non-perturbative formulas.

**中译.** 〔讲者〕所以在这个意义上，这些模空间是相同的。我还没有想过阿贝尔化过程是否也相同，不过我猜大概相同。〔听众〕有时候，可以用某些非微扰修正来改进 WKB。你能谈谈这一点吗？〔讲者〕我的意思是，我觉得在某种意义上，我们正在画的这些 Stokes 线，恰好就是你所需要的那类非微扰修正。我对此没有直接的评论，但我的意思是，我们最终写下的公式可以说是某种非微扰公式。

### [02:05:52–02:06:27] B755250-B758588

**EN (ASR draft).** So maybe one thing to say is that, for example, here's an example of a kind of non-perturbative correction. So we're writing here a formula for the trace of the whole anomaly around some loop. Now, this formula is actually an exact formula. So it's an expansion of the trace in terms of these simpler objects, which are the whole anomalies of this abelian connection. Now, if you like, you might say the leading term in that, so for any particular quadratic differential, or for any particular point of the Hitchin base, there's going to be the leading term, which is the one where the real part of this is the biggest.

**中译.** 〔讲者〕所以也许可以说的一点是，举例来说，这里就有一个关于某类非微扰修正的例子。我们在这里写出的是绕某个闭路的和乐的迹的公式。这个公式实际上是一个精确公式。所以，它把这个迹按一些更简单的对象展开，而这些对象就是这个阿贝尔联络的和乐。如果你愿意，可以说其中的领头项——所以，对任意一个给定的二次微分，或者对 Hitchin 基中的任意一个给定点，都会有一个领头项，也就是这个量的实部最大的那一项。

### [02:06:29–02:06:58] B758906-B761668

**EN (ASR draft).** And then, if you like, you might say that the other terms, the subleading terms, which are coming from other loops on the spectral curve, are kind of non-perturbative corrections to that one. So maybe that's sort of morally the, yeah. In this case, you don't have divergent series. No, no, even in this case. I mean, well, the WKB series for the sections, or even for these functions x, gamma, of zeta, I mean, those functions x, gamma, of zeta, if you expand them around zero, they have, no, no, they're not given by convergent series.

**中译.** 〔讲者〕然后，如果你愿意，也可以说其余的项，也就是次领头项——它们来自谱曲线上的其他闭路——在某种意义上是对那个领头项的非微扰修正。所以也许大体上就是这么回事，对。〔听众〕在这种情况下，你们就没有发散级数了吧？〔讲者〕不，不，即使在这种情况下也有发散级数。我的意思是，嗯，截面的 WKB 级数，甚至对于这些函数 x_γ(ζ) 也是如此。我是说，那些函数 x_γ(ζ)，如果你在零附近展开它们，它们会有……不，不，它们并不是由收敛级数给出的。

### [02:06:58–02:07:23] B761830-B764266

**EN (ASR draft).** This is really asymptotics. It's not a, yeah. I think this is just an unfortunate point of history that WKB theory started as asymptotics with divergent series. In fact, it's an exact theory. OK, so I fully sympathize with that point of view. These are certainly supposed to be exact formulas. But it's true that if you expand them around z equals 0, which is an interesting thing to do, you do find this divergent series.

**中译.** 〔讲者〕这其实是渐近展开。它不是……对。我觉得这只是历史上的一个不幸：WKB 理论最初是以带有发散级数的渐近理论的形式出现的。事实上，它是一个精确理论。好，所以我完全认同这个观点。这些当然应该是精确公式。但确实，如果你在 ζ=0 附近展开它们——这是一件很有意思的事——你确实会发现这个发散级数。

