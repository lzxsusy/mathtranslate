# David Ben-Zvi, INI 2022, The Langlands Program as Electric-Magnetic Duality · 第 2 讲（2/4）— 英中对照

英文＝转写纠错稿，中文＝对照本系列 BLK-007 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。
本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。


## §1 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism

**[00:00:01–00:00:37]** §1 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism · 正文

> Great, thanks again. So we got the time, there's some time reversal issue, but Sol Friedberg's talk, I think, hopefully will resonate very well with some of the things I want to say, and Steve Kudla's talk might resonate with where I want to get to eventually. But now let me continue where I was last time. So what were we talking about?

好，再次感谢。时间我们拿到了，有一点时间反演的问题，不过 Sol Friedberg 的报告，我想，希望能和我想说的一些东西很好地共鸣，而 Steve Kudla 的报告可能也会和我想最终达到的地方产生共鸣。但现在让我接着上次的地方继续。我们刚才在讲什么？

**[00:00:37–00:01:06]** §1 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism · 正文

> We were talking about the notion of this idea of an n-dimensional topological field theory. And I'll just remind you that we are going to use this very soon as a metaphor for the study of the Langlands Program. And I said roughly an n-dimensional topological field theory has all kinds of data assigned to it. The kind of things you have is if you have a closed n-manifold, you attach to it a number.

我们在讲 n 维拓扑场论这个概念。我提醒大家，我们很快就会把它当作研究 Langlands 纲领的一个比喻。我说过，粗略地讲，一个 n 维拓扑场论被赋予各种各样的数据。具体来说，如果你有一个闭的 n 维流形，你就给它配一个数。

**[00:01:06–00:01:37]** §1 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism · 正文

> To an N-1 manifold, you might attach a complex vector space. And if you're ambitious, you might keep going, try to think for an N-2 manifold, P. You might attach some kind of category. And so there's some kind of direction structure. And then there's relations between all of these given by bordisms or by pictures of manifolds with boundaries. Is that resonating? Should I say a little more?

给一个 N-1 维流形，你可能配一个复向量空间。如果你更有野心，还可以继续，试着对 N-2 维流形，P，配某种范畴。于是这里有一种方向性结构。然后所有这些之间还有由配边或带边流形的图像给出的关系。这样讲能对上吗？我是不是该再多说一点？

**[00:01:37–00:02:05]** §1 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism · 正文

> Before I... Yes, please. No, please. Fantastic, thank you. Yeah, so bordism is just, what to say, topologies speak for time evolution. So in topological field, yeah, actually that's a great thing to stop at. What do I mean by topological field theory? I've been a little loose in saying that. So first of all...

在我……请讲。不，请讲。太好了，谢谢。对，所以配边就是，怎么说呢，拓扑在替时间演化说话。那么在拓扑场论里，对，其实在这里停下来很好。我所说的拓扑场论是什么意思？我之前说得有点随意。所以首先……

**[00:02:05–00:02:32]** §1 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism · 正文

> I'm thinking about these as being topological manifolds, smooth manifolds, rather than Riemannian manifolds, like in an honest quantum field theory, or maybe honest Euclidean quantum field theory, you have a metric. So here, everything I'm going to measure is going to be independent of metrics. Now, in particular, time evolution, what is time evolution given by? I have a space, so an N-1 manifold, and I can cross with an interval of some length,

我把这些看成拓扑流形、光滑流形，而不是黎曼流形——在真正的量子场论里，或者真正的欧几里得量子场论里，你是有度规的。所以在这里，我要度量的一切都将与度规无关。特别是，时间演化是由什么给出的？我有一个空间，也就是一个 N-1 维流形，我可以拿它和一个某长度的区间作乘积，

**[00:02:33–00:03:03]** §1 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism · 正文

> And that picture is now supposed to be defining an operator, which is the time evolution operator for some time. In a topological field theory, the Hamiltonian has been killed. So time evolution, this, in physics you would have to, you know, exponential Hamiltonian. Here, in topological field theory, this picture defines the identity operator on Z of n-1. So that's just saying that time evolution is trivial. There's no dynamics on a cylinder.

而这幅图现在应该定义一个算子，也就是某个时间的时间演化算子。在拓扑场论里，哈密顿量被杀掉了。所以时间演化，这个，在物理里你得，你知道，指数化哈密顿量。而这里，在拓扑场论里，这幅图定义的是 Z(n-1) 上的恒等算子。所以这只是说时间演化是平凡的。圆柱上没有动力学。

**[00:03:04–00:03:33]** §1 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism · 正文

> On the other hand, there is interesting dynamics if you allow more interesting evolution operators. So geometrically, I can start with N, and I can, even if I'm going from N to N, I can go through all kinds of topological pictures in the middle. So that's a bordism from N to N, or of course, I don't need to end where I was. So this is a bordism from N1 to N2. So I think of that just as a time evolution in topology.

另一方面，如果你允许更有趣的演化算子，就会有有趣的动力学。所以从几何上说，我可以从 N 出发，即使从 N 到 N，中间也可以经历各种拓扑图像。所以这是一个从 N 到 N 的配边，当然，我也不必在原来的地方结束。所以这是一个从 N1 到 N2 的配边。我就把它看作拓扑意义下的时间演化。

**[00:03:33–00:04:02]** §1 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism · 正文

> And the time evolution operator defines a morphism from the Hilbert space associated to the incoming time, beginning initial time to final time. And that's the main structure in the field theory. And the category of bordisms is just saying that I can compose these. So bordisms form a category, meaning I can glue the incoming, you know, if the boundaries are identified, I can glue these bordisms, and these should correspond to composing morphisms.

时间演化算子定义了一个态射，从入射时刻——初始时刻到最终时刻——所伴随的 Hilbert 空间出发。这就是场论里的主要结构。而配边范畴说的是，我可以把这些复合起来。所以配边构成一个范畴，意思是，如果边界被识别，我就可以把入射的，你知道，把这些配边粘起来，而这应该对应于复合态射。

**[00:04:03–00:04:32]** §1 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism · 正文

> So it's just a way of encoding time evolution where you've made things boring by killing the Hamiltonian, made things interesting by remembering arbitrary topologies. It's actually going to be very important for a point I made at the end last time is when I say I have such a map, you might say, what exactly do you mean? How does this map depend on the input data? Suppose I change the manifold. And the main hypothesis in the word topological is implicit for me.

所以这只是一种编码时间演化的方式：你通过杀掉哈密顿量让事情变得无聊，又通过记住任意拓扑让事情变得有趣。这其实对我上次最后说的一个点非常重要，那就是当我说我有这样一个映射时，你可能会问：你到底是什么意思？这个映射如何依赖于输入数据？假设我改变流形。而“拓扑”这个词里的主要假设，对我来说是隐含的。

**[00:04:32–00:05:03]** §1 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism · 正文

> That everything I assign is Z is locally constant on all parameters. So it's locally constant, for example, over configuration spaces. So if I have a family of manifolds, a nice family of manifolds, the invariance I get, well, on the level of numbers, the numbers will be constant on any connected component. Morphisms will depend in a locally constant way. Every structure I get will depend in a locally constant way on the input data.

也就是我赋予的一切，即 Z，对所有参数都是局部常值的。所以它是局部常值的，比如在构形空间上。所以如果我有一族流形，一族很好的流形，我得到的这种不变性——在数的层面上，数会在任何连通分支上为常数。态射将以局部常值的方式依赖。我得到的每一种结构都将以局部常值的方式依赖于输入数据。

**[00:05:03–00:05:31]** §1 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism · 正文

> That's part of what it means to be topological. And that's going to have some powerful consequences. Okay, does that address this? Okay, great. So part of the structure in the topological field theory, the way it's usually formalized in this Atiyah-Segal framework is this kind of functorial aspect. There's another aspect that I was starting to talk about that I think is extremely interesting from the physics point of view.

这就是“拓扑”的部分含义。而这将产生一些强有力的后果。好，这回答了这个问题吗？好，很好。所以拓扑场论的结构中，按通常在这个 Atiyah–Segal 框架里形式化的方式，是这种函子性的方面。还有另一个方面，我开始谈到它，我觉得从物理的角度看极其有趣。


## §2 缺陷、局部算子的对易性与态—算子对应

**[00:05:31–00:05:59]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> Less commonly discussed in math, which is this notion of defects. And so I was talking about the notion of a defect operator, or a defect, and really I should, it's better for defects to index them by codimension. I like to think about dimension, but it's sort of, things work better if I somehow think about codimension. So what does it mean to have a defect of codimension K in a topological field theory? Is I'm going to extend the field theory.

数学里讨论得较少的是缺陷这个观念。我之前在讲缺陷算子或者说缺陷的概念，其实我应该，用余维来给缺陷编号更好。我喜欢用维数来想，但怎么说呢，如果我用余维来想，事情会运转得更好。那么，在一个拓扑场论里，有一条余维为 K 的缺陷是什么意思？它的意思是我要扩张这个场论。

**[00:05:59–00:06:28]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> Instead of just having pictures like this of topological manifolds, a defect, let's say a defect called red, is that red? Okay, let's call it red. Yes, exactly. This will be defined to be red. Now, a defect here, I guess I'm drawing two-dimensional pictures and this is one-dimensional, so it'll be a co-dimension one defect. Co-dimension one defect is the data of extending my field theory

而不只是像这样有拓扑流形的图像，一个缺陷，比如一个叫红色的缺陷，那是红色吗？好，就叫它红色。对，正是。这个将被定义为红色。现在，这里的缺陷——我想我画的是二维的图像，而这是一维的，所以它会是一条余维一的缺陷。余维一的缺陷就是扩张我的场论的数据，

**[00:06:28–00:06:56]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> From kind of naked manifolds to manifolds with a red submanifold. So I'm going to look at it embedding. I have a submanifold here. It's co-dimension one. And it's going to, I don't know what it's going to do. Like I said, it needs to be embedding, so I don't have a lot of room. But anyway, so the picture of a defect operator. I take a field theory with a defect as an extension of this data that now I'm allowed to assign the same kind of invariance, not just to ordinary manifolds.

从那种裸流形到带有一个红色子流形的流形。所以我要看它的嵌入。我这里有一个子流形，它余维一。而它会，我不知道它会做什么。就像我说的，它必须是嵌入，所以我没有太多空间。但不管怎样，这就是缺陷算子的图像。我把带缺陷的场论看作这些数据的扩张，现在我被允许把同一种不变性不只赋给普通流形，

**[00:06:56–00:07:22]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> But manifolds with an embedded red submanifold. And what I started to draw last time, and this is kind of a crucial, maybe the crucial picture for relating to number theory, is that defects tend to give you commuting operators. And that's sort of, you know, where the beginning of the Langlands Program is the fact that you have a big family of commuting operators, these Hecke operators.

还赋给带有嵌入红色子流形的流形。我上次开始画的，这是与数论相联系的一个关键的、也许是关键的图像：缺陷往往会给你对易的算子。而这差不多就是，你知道，Langlands 纲领的起点，也就是你有一大族对易的算子，这些 Hecke 算子。

**[00:07:22–00:07:46]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> That's kind of a crucial feature. So how do you encode that in topology? And this is a picture that I think was said first by Kapustin and Witten, this interpretation. I want to try to convince you that, say, local operators define commuting operators. So this is the same thing I said at the end of last time. Suppose I have my topological field theory, and suppose my topological field theory has two

这是一个关键特征。那么你如何用拓扑来编码它？而我认为这个解释最早是 Kapustin 和 Witten 说的。我想试着让你们相信，比如说，局部算子定义对易的算子。这就是我上次结尾说过的同一件事。假设我有一个拓扑场论，再假设我的拓扑场论有两个

**[00:07:46–00:08:15]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> Local operators. So local operators means it's a point, oh, is this visible at all? No. Okay. So, okay. So here, suppose I have two defects, red and green. So two zero-dimensional defects, local operators. Now, first of all, you might say, why are they called local operators? What do they operate on? And so here's my manifold N. I'm drawing again, this is a picture for N times an interval.

局部算子。局部算子的意思是一个点，哦，这个看得见吗？看不见。好。所以，好。这里假设我有两个缺陷，红色和绿色。也就是两个零维缺陷，局部算子。现在，你首先可能会说，为什么它们叫局部算子？它们作用在什么上？那么这是我的流形 N。我又在画了，这是 N 乘一个区间的图像。

**[00:08:15–00:08:43]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> And what I just said is that time evolution, if I don't do anything, this is given by the identity operator. This picture corresponds to the identity operator. But now I have extended my theory. It has two different kinds of defects, point defects. So I can draw the picture where I do a green dot. Now let's say at time 1 half. Now the great thing is I didn't actually need to tell you it was time 1 half because I said everything is locally constant.

我刚才说的是，时间演化，如果我什么都不做，它由恒等算子给出。这幅图对应于恒等算子。但现在我扩张了我的理论。它有两种不同种类的缺陷，点缺陷。所以我可以画出这样一幅图：我放一个绿点。现在假设在时间 1/2。现在妙的是，我其实不需要告诉你这是在时间 1/2，因为我说过一切都是局部常值的。

**[00:08:43–00:09:09]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> Being in topological field theory means as I move this point around, the operator I get is locally constant. So since this is connected, there's only one operator I get. So this picture is unambiguous. It doesn't matter where you think of this dot being. So now this defines a new operator, which you could call Z of green dot. That's a new operator. Another operator I could do is I could do Z of red dot.

身处拓扑场论意味着，当我移动这个点时，我得到的算子是局部常值的。所以由于这里是连通的，我只会得到一个算子。所以这幅图是无歧义的。你认为这个点在哪里都无所谓。所以现在这定义了一个新算子，你可以叫它 Z（绿点）。那是一个新算子。我还可以做的另一个算子是 Z（红点）。

**[00:09:09–00:09:34]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> So I have two different operators, Z of green dot, Z of red dot. These are both operators on the same Hilbert space. These are the red local operator and the green local operator. And the claim is these operators commute. Because why do they commute? The composition of green and red. You can think of it this way. I do green and then do red. That's the composition of green and red. On the other hand,

所以我有两个不同的算子，Z（绿点）、Z（红点）。它们都是同一个 Hilbert 空间上的算子。这就是红色局部算子和绿色局部算子。而断言是这些算子对易。为什么它们对易？绿与红的复合。你可以这样想：我先做绿，再做红。这就是绿与红的复合。另一方面，

**[00:09:35–00:10:07]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> I have a configuration space now of two points in this cylinder. I can just move continuously where these points draw a path. Let's just, I only need to move one of them, say. Just move the red to what happened before the green. So this is one parameter path of this configuration. And everything is locally constant over that path. That's what needs to be topological here. So that tells me that the composition of these two operators, let's call this A and B, I get that AB equals BA.

我现在有这个圆柱中两个点的构形空间。我可以连续地移动，让这些点画出一条路径。我就只要移动其中一个，比如说。只要把红移到绿之前的位置。所以这是这个构形的一参数路径。而沿着那条路径一切都是局部常值的。这就是这里需要的拓扑性。所以这告诉我，这两个算子的复合，让我们叫它们 A 和 B，我得到 AB = BA。

**[00:10:07–00:10:38]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> So this is a fundamental picture that local operators in topological field theory commute. Unlike local operators in quantum mechanics, if I'm doing one-dimensional field theory, then order of green and red really matters. I can't move from this configuration to the other configuration. But once I have enough dimensions, I have room enough to move. Now, it's not very special to point operators. I just need to have enough room to move my defects. So if I draw sort of a higher dimensional picture, here's my N.

所以这是一个基本的图像：拓扑场论中的局部算子对易。不像量子力学中的局部算子，如果我在做一维场论，那么绿和红的顺序就真的很重要。我无法从这个构形移动到另一个构形。但一旦我有足够多的维数，我就有足够的空间来移动。现在，这并不只对点算子特殊。我只需要有足够空间来移动我的缺陷。所以如果我画一个更高维的图像，这是我的 N。

**[00:10:38–00:11:06]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> Here's my n cross an interval and I can imagine higher dimensional defects. So here's, I don't know, suppose you have two defects like this. Here I'm doing three-dimensional field theory and I'm doing co-dimension two defects or line operators in 3D. Does the picture make sense what I'm trying to draw? Trying to draw a box with two lines on it. So these again define two operators from Z of n to Z of n and again you have enough room for them to commute.

这是我的 n 乘一个区间，我可以想象更高维的缺陷。所以这里，我不知道，假设你有两个像这样的缺陷。这里我在做三维场论，我在做余维二的缺陷，也就是 3D 中的线算子。我想画的这幅图讲得通吗？我试着画一个上面有两条线的盒子。所以这些又定义了两个从 Z(n) 到 Z(n) 的算子，而且同样你有足够的空间让它们对易。

**[00:11:06–00:11:42]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> So that's a wonderful feature of topological field theory is that operator products tend to be commutative once you have enough room. And that's going to be crucial to the Langlands program. Okay. Any questions about this? Yeah. I'm sorry? It's extra structure. Right. So the question was, did I define how do your dots give operators? And the answer is, no, I didn't define it. I defined the notion. The notion of a local operator or notion of a zero-dimensional defect is an extension of my theory.

所以拓扑场论的一个美妙特征是，一旦你有足够的空间，算子的乘积往往是对易的。而这将对 Langlands 纲领至关重要。好。关于这个有什么问题吗？对。抱歉？这是额外结构。对。所以问题是，我有没有定义你的点如何给出算子？答案是，不，我没有定义。我定义的是这个概念。局部算子的概念，或者说零维缺陷的概念，是对我的理论的一种扩张。

**[00:11:42–00:12:13]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> To allow a green dot. So I'm saying, suppose I have two such things. I have a green operator and a red operator. I can then compose them. And it claims they commute. Now, I didn't tell you what the collection of all possible operators is. And that's, I think, what you're asking. Where did I get these operators from? Who told me that I can extend this theory? And the point is, there's actually a very simple, very nice connection between this defect story and that extended field theory story. They're not unrelated things. Namely,

允许一个绿点。所以我说，假设我有两个这样的东西。我有一个绿算子和一个红算子。然后我可以复合它们。而且它声称它们对易。现在，我没有告诉你所有可能算子的集合是什么。我想这就是你在问的。我从哪里得到这些算子？谁告诉我可以扩张这个理论？而要点是，其实这个缺陷故事和那个扩张场论故事之间有非常简单、非常好的联系。它们不是不相关的东西。也就是说，

**[00:12:13–00:12:44]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> This is some version of what's called the state operator correspondence. And so the state operator correspondence tells me that I can label defects as states of the theory. This is something that's true in topological field theory. It's also true in conformal field theory. It's not something you have in a random quantum field theory so cleanly. And that's to say, suppose I wanted to think of what, here's my manifold N, and again, I'm supposed to, I'm trying to define

这是某种所谓态—算子对应的版本。而态—算子对应告诉我，我可以把缺陷标记为理论的态。这在拓扑场论里是真的。它在共形场论里也是真的。这不是你在随便一个量子场论里能那么干净地得到的东西。也就是说，假设我想考虑，这是我的流形 N，而我又应该，我试着定义

**[00:12:44–00:13:12]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> A local operator that's going to live at this point. So you say, what are all the possible things I can put at this point? And there's a nice picture as well. All you need to do, so here's n times an interval. All I need to do is I can excise a little disc, a little ball around this point. If I excise a small enough ball, and again, that's a nice thing of topology. The size of the ball doesn't matter. I just pick ball. This is a well-defined thing. Topologically, these are all the same. If I remove this ball, now I have a bordism.

一个将居于这个点的局部算子。所以你说，我能放在这个点的所有可能的东西是什么？这里也有一幅很好的图。你只需要做，这是 n 乘一个区间。我只需要挖掉一个小圆盘，这个点周围的一个小球。如果我挖掉一个足够小的球，而且这又是拓扑的一件好事。球的大小无所谓。我随便挑个球。这是良定义的东西。在拓扑上，这些都是同一个东西。如果我移除这个球，现在我就有了一个配边。

**[00:13:12–00:13:43]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> From N union some sphere, here was an N-1 sphere, to N. So that's a map from, if I'd like, maybe I should write them in the other order, Z of S N-1, tensor Z of N to Z of N. So, in other words, elements of this vector space give me operators. If I take an element of this, the Hilbert space, to a small sphere, it gives me an operator. And so you could think of the possible labels, what does it mean to be green or red or whatever,

从 N 并上某个球面——这里是一个 N-1 维球面——到 N。所以这是一个映射，如果我想的话，也许我该把顺序写成另一个，从 Z(S^{N-1}) ⊗ Z(N) 到 Z(N)。所以换句话说，这个向量空间的元素给我算子。如果我取这个小球面 Hilbert 空间的一个元素，它给我一个算子。所以你可以想这些可能的标记，是绿还是红还是什么，

**[00:13:43–00:14:12]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> Those are just labels for states in this small ball. And in fact, you can prove a theorem. In the fanciest generality of extended field theory, this is known as Lurie's cobordism hypothesis with singularities. I mean, again, it's a very fancy version of just state operator correspondence. And what that theorem will tell you in the case of local operators is the data of a local operator is equivalent to giving a state

那些只是这个小球中态的标记。而事实上，你可以证明一个定理。在扩张场论最花哨的一般情形下，这被称为 Lurie 带奇点的配边假设。我的意思是，它又是一个非常花哨版本的态—算子对应。而这个定理在局部算子的情形会告诉你的是，局部算子的数据等价于给出一个态

**[00:14:12–00:14:41]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> In this vector space attached to a small sphere. So the set of all of these possible operators I could do is Z labels local operators. Local operators by which, you know, synonymous for me with zero-dimensional defects. Okay, does that picture make sense? I cut out a ball and then put a label in there and then I get new operators.

在这个附着于小球面的向量空间里。所以我所能做的所有这些可能算子的集合，就是 Z 给局部算子的标记。局部算子，你知道，对我来说与零维缺陷是同义词。好，这幅图讲得通吗？我挖掉一个球，然后在那里放一个标记，然后我就得到新的算子。

**[00:14:42–00:15:13]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> And again, this picture is not spent, I'm focusing on local operators because they're easy to draw. But the same picture holds in for higher dimensions. Suppose I wanted to think about a line defect. So I wanted to think about a line, so here I'm drawing a line defect in 3D. So co-dimension two operator. Again, it's better often to index by the co-dimension. So I want to do something that would be like a red line. Oh, that's green.

而且再次，这幅图并没有耗尽，我关注局部算子是因为它们容易画。但同样的图对更高维数也成立。假设我想考虑一个线缺陷。所以我想考虑一条线，这里我在 3D 中画一个线缺陷。所以是余维二算子。同样，常常用余维来编号更好。所以我想做点像红线那样的东西。哦，那是绿色。

**[00:15:13–00:16:20]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> So he said, what can I do around the green line? You excise a little tubular neighborhood. And I look at the link. So here's the link, the link of the defect. So now that's here. It's an S3 minus 2. I guess it's a circle. That circle is the link of the defect. And I need to give you a state in this circle. So the claim is that co-dimension Two defects correspond to what I attach to the link of a co-dimension 2, which is a circle. In general, co-dimension k defects will be labeled by what I attach to, I always get confused, what is this, n minus k, is it plus 1? Is that the right, is it plus or minus 1? So co-dimension n should give me 0.

所以他说，我在这条绿线周围能做什么？你挖掉一个小管状邻域。然后我看链环。所以这是链环，缺陷的链环。现在它在这里。它是一个 S^3 减去 2。我想它是一个圆。那个圆就是缺陷的链环。我需要给你这个圆上的一个态。所以断言是，余维二的缺陷对应于我附着在余维二对象的链环上的东西，也就是一个圆。一般地，余维 k 的缺陷将由我附着在什么上的东西来标记，我总是搞混，这是什么，n 减 k，是加 1 吗？对不对，是加 1 还是减 1？所以余维 n 应该给我 0。

**[00:16:21–00:16:50]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> Okay, I'll leave you to an exercise to line up these two examples to write the formula. Okay, so I just need the link, the sphere, that's a link of an embedded submanifold of that dimension. So this tells you all the kind of local line operators I can put along a Green defect. So now you might say, where did this, I was claiming before that Z of S1 in a three-dimensional topological field theory

好，我把它留作练习，让你排好这两个例子来写出公式。好，所以我只需要链环，那个球面，那是一个该维数的嵌入子流形的链环。所以这告诉你我沿着一个绿色缺陷能放的所有局部线算子。现在你可能会说，这从哪里来，我之前声称在三维拓扑场论中 Z(S^1)

**[00:16:51–00:17:24]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> What's supposed to be a category? Now it's quarter-dimensional. What does category have anything to do with these defects? And this is, again, something that's very common in physics, is that that happens once you look at higher-dimensional defects. If I have a green defect and a red defect, I could talk about interfaces between them. Let's draw yellow for convenience. We could talk about pictures like this. I could try to extend my field theory to pictures like this. This is an interface between a green defect and a red defect.

应该是范畴。现在它是〔?〕维的。范畴和这些缺陷有什么关系？而这也再次是物理里非常常见的情况，那就是一旦你考察更高维的缺陷，这种事就会发生。如果我有一个绿色缺陷和一个红色缺陷，我可以谈它们之间的界面。为了方便，我们画黄色。我们可以谈像这样的图。我可以试着把我的场论扩张到像这样的图。这是一个绿色缺陷和一个红色缺陷之间的界面。

**[00:17:25–00:17:54]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> And that means that defects form a category. These line defects form a category, you can talk about maps between them. So this is going to correspond to a morphism, Hom between two objects, between the green object, going to correspond to elements of Hom between green and red. Okay, so the picture is that defects of higher dimension, the more and more complicated your defects are, there's more kind of geometry of how they can interact together.

而这意味着缺陷构成一个范畴。这些线缺陷构成一个范畴，你可以谈它们之间的映射。所以这将对应于一个态射，两个对象之间的 Hom，在绿色对象之间，将对应于绿色和红色之间 Hom 的元素。好，所以图像是，更高维的缺陷，你的缺陷越复杂，它们能如何相互作用就有更多的几何。

**[00:17:54–00:18:24]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> And you get higher categories. And this is, I think, a more physical way of saying why higher categories come up in field theory, from the structure of defects. Okay, so this is a lot of structure when you first see it. It's a lot of structure later, too. So what I'd like to do is try to convince you that I'm not just throwing this all out there, that this structure is going to line up kind of beautifully with the structures in the Langlands Program.

而你就得到高阶范畴。而我认为，这是从缺陷的结构出发，说明为什么场论里会出现高阶范畴的一种更物理的说法。好，所以你第一次看到时，这是很多结构。之后也还是很多结构。所以我想做的是试着让你们相信，我不只是把这些都扔在这里，这个结构将会和 Langlands 纲领中的结构相当美妙地对齐。

**[00:18:24–00:19:01]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

> Before I transition, any questions before I kind of leave these pictures? Hopefully, believe me, there's a well-defined mathematical formula. It's what I mean by field theory with defects of different kinds. And I have all kinds of beasts that live in a quantum field theory, beasts of different dimensions. And they give me a lot of the kind of the structure. It's another way to probe the structure without this bordism stuff. The bordism stuff is not so natural in some sense, a lot of times in the physics, but the defects really are. Okay? All right. So, yes, please.

在我转换话题之前，在我离开这些图之前，有什么问题吗？希望，相信我，有一个良定义的数学公式。这就是我所说的带不同种类缺陷的场论。而我有各种生活在一个量子场论里的野兽，不同维数的野兽。它们给了我很多这种结构。这是另一种探测结构的方式，不用那些配边的东西。配边的东西在某种意义上，很多时候在物理里不那么自然，但缺陷真的很自然。好吗？好。那么，请讲。


## §3 分类问题、有限性条件与转向 Langlands 纲领

**[00:19:04–00:19:34]** §3 分类问题、有限性条件与转向 Langlands 纲领 · 注

> Is there any idea of how large the space of topological field theories is? I mean, how many non-trivial, non-equivalent objects of this type exist? How many such extended field theories? Yeah, so the cobordism hypothesis of Lurie gives a kind of classification theorem. It's a precise kind of, if you like, generators and relations descriptions of the bordism category, which gives a classification of all possible field theories. Now, the honest answer is the answer is pretty small.

有没有什么想法，拓扑场论的空间有多大？我是说，这种类型的非平凡、不等价的对象有多少？这样的扩张场论有多少？对，所以 Lurie 的配边假设给出了一种分类定理。它是一种精确的、如果你愿意，配边范畴的生成元与关系描述，从而给出所有可能场论的分类。现在，诚实的答案是，答案相当小。

**[00:19:34–00:19:58]** §3 分类问题、有限性条件与转向 Langlands 纲领 · 注

> So to get a field theory that makes it all the way up to define numbers for n-manifolds, has this full amount of structure, requires an incredible amount of finiteness conditions. So Lurie says basically you take whatever target you want your field theory to be valued in, you take an object there, and then the more of the field theory you want, he actually starts from a point, the more higher dimensional things you want to be able to evaluate this on, you need more and more and more finiteness conditions.

所以要得到一个一直走到能为 n 维流形定义数的场论，具有这种完整数量的结构，需要多得难以置信的有限性条件。所以 Lurie 说，基本上你取场论要取值的任意靶，在那里取一个对象，然后你想要场论的越多，其实他从一个点开始，你想要能在更多高维的东西上求值这个场论，你就需要越来越多的有限性条件。

**[00:19:58–00:20:27]** §3 分类问题、有限性条件与转向 Langlands 纲领 · 注

> So in particular, I explained last time that in this formalism for field theory, the Hilbert space on an N-1 manifold has to be finite dimensional. Because you cross with a circle, you get its dimension. That essentially never happens in the examples of actual physical interest. So you can say, Lucid, okay, then I don't want to get all the way to the top. I don't need numbers. Then it's much, much easier. And there are lots, I mean, I don't, I mean, maybe I'm talking a lot since I don't have an answer to your question. I don't have a sense. There's a classification. You're looking for sufficiently finite objects of some category.

所以特别是，我上次解释过，在这种场论的形式体系中，一个 N-1 维流形上的 Hilbert 空间必须是有限维的。因为你与一个圆作乘积，你得到它的维数。而在真正物理兴趣的例子中，这基本上从不发生。所以你可以说，〔?〕，好，那我不想一直走到顶。我不需要数。那么这就容易得多。而且有很多，我是说，我不知道，我是说，也许我说了很多，因为我对你的问题没有答案。我没有感觉。有一个分类。你在找某个范畴里足够有限的对象。

**[00:20:27–00:20:58]** §3 分类问题、有限性条件与转向 Langlands 纲领 · 注

> And in various examples, we know how to construct them. In 3D, there's lots and lots of 3D field theories that are fully extended this way. In 4D, the things of interest that they can essentially never make it all the way up to numbers. That's just sort of the 0, 1, 2, 3 part. There's lots of those. In higher dimensions, I think there's almost none, which matches the physics, because physics doesn't really predict interesting topological field theories in higher dimensions. OK.

在各种例子中，我们知道如何构造它们。在 3D 中，有很多很多以这种方式完全扩张的 3D 场论。在 4D 中，感兴趣的东西基本上永远走不到数。那只是 0、1、2、3 的部分。那种有很多。在更高维，我想几乎没有，这与物理相符，因为物理并没有真正预言更高维的有趣拓扑场论。好。

**[00:20:58–00:21:29]** §3 分类问题、有限性条件与转向 Langlands 纲领 · 注

> So now I'm going to transition back, a little whiplash, back to the Langlands program. So what does all of this story have to do with the Langlands program? And the kind of paradigm that I wanted to, that I guess I already stated last time, I want to think about the Langlands correspondence as an equivalent of field theories. But, you know, the basic problem here is that, you know, there's manifolds here, and the Langlands correspondence, there's no manifolds around. So we have to deal with that before we can get any further.

那么现在我转换回去，有点急转弯，回到 Langlands 纲领。所以这一整套故事和 Langlands 纲领有什么关系？而我想要的那种范式，我想我上次已经说过了，我想把 Langlands 对应看作场论的等价。但是，你知道，这里的基本问题是，你知道，这里有流形，而 Langlands 对应那里没有流形。所以在继续之前，我们得处理这个问题。


## §4 算术拓扑字典：数域、函数域与结—素数类比

**[00:21:29–00:21:59]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> Luckily, there's a beautiful analogy that goes by the name of arithmetic topology. Arithmetic topology is kind of a dictionary. It's not a definition. It's a dictionary. It's a way of thinking. But it has some big names associated to it. So it really starts with Mazur and Mumford in the 60s. And then I think there's a bunch of other names that we're supposed to write down. Morishita, Kapranov.

幸运的是，有一个美丽的类比，名叫算术拓扑。算术拓扑算是一种字典。它不是定义。它是字典。它是一种思维方式。但它有一些大名字与之相关。所以它真正开始于 60 年代的 Mazur 和 Mumford。然后我想还有一堆其他名字我们应该写下来。Morishita、Kapranov。

**[00:21:59–00:23:00]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> Now, what is this analogy? People also refer to this in popular literature as the knots and primes analogy. It's another name for the same picture. And this is an analogy that the basic dictionary says that when you study a number field, So we had a finite extension of Q. And really, I'm thinking not really about the number field itself, but maybe about its ring of integers. And maybe not by the ring of integers, but its spectrum. So a Spec of a ring of integers of a number field, but just think of this as labeled by number field. Number field, I'm supposed to think of as analogous to a three-manifold. So that's the basic. So let me just call it N sub F.

好，这个类比是什么？人们也在通俗文献里把它叫作结—素数类比。这是同一幅图的另一个名字。而这个类比，基本字典说的是，当你研究一个数域时，所以我们有一个 Q 的有限扩张。而其实，我想的并不真的是数域本身，而也许是它的整数环。也许不是用整数环来想，而是它的谱。所以是一个数域的整数环的 Spec，但就把它看作以数域为标记。数域，我应该把它想成类似于一个三维流形。所以这是基本的。那就叫我 N_F。

**[00:23:01–00:23:27]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> Now, M sub F does not actually, this is a confusing thing here, I'm not claiming, one shouldn't try to think about this as a map that defines a number field in honest three-manifold. We should just think that a number field, maybe I should write M sub F here. There's not an honest three-manifold here. I think of the number field as defining a beast that behaves like a three-manifold in many ways. So Mumford and Mazur were interpreting this

现在，M_F 其实并不，这里有个容易混淆的地方，我不是在声称，人们不该试着把它想成一个定义在真正三维流形里的数域的映射。我们应该只是想，一个数域，也许我该在这里写 M_F。这里并没有一个真正的三维流形。我把数域看作定义了一个在许多方面表现得像三维流形的怪物。所以 Mumford 和 Mazur 当时在解释

**[00:23:27–00:23:57]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> Artin–Verdier duality for étale cohomology, and realize that it has, so there's a kind of duality for étale cohomology, for cohomology of number rings, which looks a lot like Poincaré duality. It behaves like Poincaré duality for three-manifolds in dimension three. So there's a relation between, you know, H^1 and H^2 of a number field.

对 étale 上同调的 Artin–Verdier 对偶，并意识到它有一种，所以对 étale 上同调，对数环的上同调有一种对偶，看起来很像 Poincaré 对偶。它的行为像三维流形的 Poincaré 对偶，在维数三的情形。所以你知道，数域的 H^1 和 H^2 之间有关系。

**[00:23:57–00:24:27]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> Or H0 and H3. That looks like you're doing Poincaré duality for a three-manifold. It's a little confusing in a couple of ways because the three-manifolds you get, first of all, are unoriented. So the Poincaré duality twists by a version of the orientation sheaf, which is a cyclotomic character. So it's unoriented and it's non-compact. Because whenever you think about a number field, even if you say Spec of the ring of integers, I'm missing the prime at infinity.

或者 H0 和 H3。那看起来就像你在对一个三维流形做 Poincaré 对偶。这里有几个地方有点让人困惑，因为你得到的三维流形，首先是无定向的。所以 Poincaré 对偶要由一个定向层的版本扭化，那是一个分圆特征。所以它是无定向的，而且是非紧的。因为每当你考虑一个数域，即使你说整数环的 Spec，我也漏掉了无穷处的素数。

**[00:24:27–00:25:22]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> So I always have to remember that there's stuff I need to complete at infinity that I've kind of been ignoring. And so this is really some analog of a manifold with boundary. So this is a picture. So the claim is this picture is very robust, and it lets you see a lot of patterns. So this is going to be the dictionary I want to take. So how does this picture Sorry, maybe I should just jump to the point. My idea is I'm going to think about topological field theories like a 3D topological field theory and try to extend it to be defined on these new kinds of 3-manifolds. You can think of this picture as you're enlarging the world of 3-manifolds by, there's new beasts in the world of 3-manifolds given by number fields. Now, there's actually more beasts there, so if you'd like this, I'd like to say there's somehow three kinds of 3-manifolds that I'm going to appear.

所以我总得记得，有些东西我需要无穷处完备化，而我大体上一直忽略了它。所以这实际上是某种带边流形的类似物。所以这是一幅图。而断言是这幅图非常稳健，它让你看到很多模式。所以这就是我想采用的字典。那么这幅图，抱歉，也许我该直接跳到要点。我的想法是，我将把拓扑场论想成一种三维拓扑场论，并试着扩张它，使其定义在这些新型的三维流形上。你可以把这幅图看作你在扩大三维流形的世界，三维流形的世界里出现了由数域给出的新怪物。其实那里还有更多怪物，所以如果你喜欢，我想说，这里将出现三种三维流形。

**[00:25:22–00:25:48]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> So maybe I want to maybe just like a little chart here. We have three manifolds, and then we have two manifolds, maybe one manifold. I don't know if I'll get, so mostly I'll talk in three and two. So what kinds of three manifolds are there? There's, I don't know, honest three manifolds. Those are still allowed. There's number fields.

所以也许我想在这里画个小表格。我们有三维流形，然后我们有二维流形，也许一维流形。我不知道我能不能讲到，所以主要我会在三维和二维里讲。那么有哪些种类的三维流形？有，我不知道，真正的三维流形。那些仍然允许。有数域。

**[00:25:49–00:26:46]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> Number fields I should think of as defining three-manifolds, and then there's function fields. So if I have a curve, if C is a smooth projective curve over a finite field, then this is also a three-manifold. So this again has the same cohomological properties. And you might say, wait a second, I thought projective curves are supposed to look like Riemann surfaces. But the crucial thing here is that the finite field is something you should take seriously. In étale cohomology, a finite field doesn't behave like a point. So Spec of a finite field is the analog of a circle. So this thing has fundamental group of integers.

数域我应该想成定义三维流形，然后还有函数域。所以如果我有一条曲线，如果 C 是有限域上的光滑射影曲线，那么这也是一个三维流形。所以这又有同样的上同调性质。你可能会说，等一下，我以为射影曲线应该看起来像 Riemann 曲面。但这里关键的是，有限域是你要认真对待的东西。在 étale 上同调里，一个有限域的行为不像一个点。所以有限域的 Spec 是圆的类似物。所以这个东西的基本群是整数。

**[00:26:46–00:27:17]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> This thing has as its Galois group the integers. Its modified version of the Galois group is the integers. So roughly this thing has some version of pi 1 is Z, and it kind of looks like a K(π,1), so it behaves as the circle. So when I tell you a curve over a finite field, the picture you're supposed to have is not of a Riemann surface, I'm going to draw it vertically, it's something like, here's my circle, that's playing the role of Spec F_q,

这个东西的 Galois 群是整数。它的 Galois 群的修改版本是整数。所以粗略地说，这个东西有某个版本的 π1 是 Z，它有点像 K(π,1)，所以它的行为像圆。所以当我告诉你有限域上的一条曲线时，你应该有的图像不是 Riemann 曲面，我要竖直地画它，它有点像，这是我的圆，它扮演 Spec F_q 的角色，

**[00:27:17–00:27:46]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> But I have a surface bundle over the circle. So here it's a three-manifold that's fibered over the circle. The fiber, that's the curve over the algebraic closure. Algebraic closure of a finite field is a good point. That I can think of as a point. But here it's, if you like, it's a mapping cylinder of the diffeomorphism. You have a Riemann surface with a diffeomorphism, you can take its mapping cylinder, you get a three-manifold fibered over the circle.

但我有一个圆上的曲面丛。所以这里是一个在圆上纤维化的三维流形。纤维是代数闭包上的曲线。有限域的代数闭包是一个好点。那个我可以想成一个点。但这里，如果你喜欢，它是这个微分同胚的映射柱。你有一个 Riemann 曲面带着一个微分同胚，你可以取它的映射柱，你就得到一个在圆上纤维化的三维流形。

**[00:27:46–00:28:21]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> And that's how you should think. These three-manifolds are fibered over the circle. These ones aren't. So that's this part of this analogy. Now, the analogy keeps going. So I just tried to convince you that a finite field you should think of as an analog of a circle. Great. But now we have lots of finite fields. Like, you know, if I look at if P, say, and Z is a prime number,

而这就是你应该怎样想。这些三维流形是在圆上纤维化的。这些则不是。所以这就是这个类比的这一部分。现在，类比继续下去。所以我刚试着让你们相信，有限域你应该想成一个圆的类似物。很好。但现在我们有很多有限域。比如，你知道，如果我看如果 P，比如说，而 Z 是素数，

**[00:28:21–00:28:58]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> That means I have a map from Z onto Z mod p. And so geometrically, I think of this as giving me a map from Spec of Z mod p to Spec Z. This is my three-manifold. This is a circle. So I should think of this as a knot. So prime number, you should think of as a knot in this particular three-manifold Spec Z. Some people, when you first learn this, you're tempted to say, oh, is Spec Z supposed to be like a three-sphere

那意味着我有一个从 Z 到 Z mod p 的满射。所以从几何上，我把它想成给我一个从 Spec(Z mod p) 到 Spec Z 的映射。这是我的三维流形。这是一个圆。所以我应该把它想成一个结。所以素数，你应该想成这个特定三维流形 Spec Z 中的一个结。有些人第一次学这个时，会忍不住说，哦，Spec Z 应该像一个三维球面吗

**[00:28:58–00:29:29]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> Maybe, sort of, but it's wrong, I think, to try to make this too literal. It's not an honest three-manifold, it's a three-manifold. But the idea is that every time I give you a prime number, you should think of it as a knot. So if I give you, here's my picture for stack of a, for a number of ring, and every time I give you a prime for this, a prime for this ring, I should picture it as some kind of knot in here. So if I have a bunch of primes, this gives me a bunch of different knots.

也许，有点像，但我觉得，试图把它弄得太字面是错的。这不是一个真正的三维流形，它是一个三维流形。但这个想法是，每次我给你一个素数，你应该把它想成一个结。所以如果我给你，这是我的关于一个数环的〔?〕的图，每次我给你这个的一个素数，这个环的一个素数，我应该把它画成这里面的某种结。所以如果我有一堆素数，这就给我一堆不同的结。

**[00:29:30–00:30:00]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> Kind of disjoint knots, if you like, in this three-manifold. So that's what's called the knots and primes dictionary. You can look it up online. There's kind of a lot of beautiful expository talks about why it's cool to think about knots and primes as being analogous. So far, so good. Okay, let's take this a little further. So if I have a knot, one thing I could do with a knot,

在这个三维流形里，如果你喜欢，是某种互不相交的结。所以这就是所谓结—素数字典。你可以在网上查。关于为什么把结和素数想成类似的这件事很酷，有很多漂亮的科普报告。到目前为止，不错。好，让我们把这个再推进一步。所以如果我有一个结，我能对一个结做的一件事，

**[00:30:00–00:30:30]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> is I can look at its tubular neighborhood and excise it. So if you like, boundary of the tubular neighborhood of my knot, so that's a two-torus. So here's my, again, I apologize to, you know, you're supposed to really draw knots like knots, and my knots are always unknots, but sorry. Right, so this picture is supposed to be like, this picture is supposed to be standing in for F_q,

就是我可以看它的管状邻域并把它挖掉。所以如果你喜欢，我的结的管状邻域的边界，那是一个二维环面。所以这里我的，再次，我向你们道歉，你知道，真正的结应该画得像结，而我的结总是平凡结，但抱歉。对，所以这幅图应该像，这幅图应该代表 F_q，

**[00:30:30–00:31:02]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> Sitting in, say, in Spec Z or some other numbering. Now, what else could you take the tubular neighborhood and take its boundary? So here, the boundary of the tubular neighborhood, in this dictionary, the boundary of the tubular neighborhood corresponds to Q_p, corresponds to the local field. Or if you'd like the tubular neighborhood, the tubular neighborhood corresponds to the ring, the complete local ring, Z_p. So I take Z_p and I remove from it F_p.

坐在，比如说，Spec Z 或某个其他数环里。现在，你还能对管状邻域做什么，取它的边界？所以这里，管状邻域的边界，在这个字典里，管状邻域的边界对应于 Q_p，对应于局部域。或者如果你喜欢管状邻域，管状邻域对应于环，完备局部环 Z_p。所以我取 Z_p 并从中去掉 F_p。

**[00:31:02–00:31:34]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> Let's take this tubal neighborhood and remove the, just take its boundary. So in other words, in this dictionary, local fields give you two manifolds. And again, this is something that comes from Galois cohomology. The Galois group of a local field has this behavior that looks a lot like a fundamental group of a two manifold. In fact, it looks a lot like a torus. In this case, you know,

让我们拿这个管状邻域，去掉，只取它的边界。所以换句话说，在这个字典里，局部域给你二维流形。而这也再次是来自 Galois 上同调的东西。一个局部域的 Galois 群有这种行为，看起来很像一个二维流形的基本群。事实上，它很像一个环面。在这个情形下，你知道，

**[00:31:34–00:32:06]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> Longitude is the Frobenius element, and the kind of meridian is called the generator of T-monodromy. They don't commute, but they commute up to some power, and indeed the local Galois group of a local field surjects onto a group generated by these two elements, Frobenius and monodromy, satisfying some nice relation that, what is it, sigma U, sigma inverse is U to the q.

经度是 Frobenius 元，而那种经线叫作 T-单值性的生成元。它们不对易，但它们对易到某个幂次，而且事实上，一个局部域的局部 Galois 群满射到由这两个元素、Frobenius 和单值性生成的群，满足某个漂亮的关系，是什么来着，σ U，σ 的逆是 U 的 q 次方。

**[00:32:06–00:32:38]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> So they don't commute, but they have a simple relation. So that's a way of saying that a local field really looks like a two-torus, or at least has a quotient. This group is much more complicated, but it has at least a quotient that looks a lot like that. If you like, a Klein bottle would be this if q is minus one. That's the kind of thing, picture. Okay, so again in this dictionary, we have a bunch of two-manifolds. There's honest, if you like, Riemann surfaces. Define two-manifolds.

所以它们不对易，但它们有一个简单的关系。所以这是一种说法，说明一个局部域真的很像一个二维环面，或者至少有一个商。这个群复杂得多，但它至少有一个很像那样的商。如果你喜欢，如果 q 是负一，Klein 瓶就会是这个。大概就是这种图像。好，所以再次，在这个字典里，我们有一堆二维流形。有真正的，如果你喜欢，Riemann 曲面。Riemann 曲面定义了二维流形。

**[00:32:39–00:33:42]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> If I have a curve, so here maybe instead of function fields, I should have said like, you know, curve over F_q, a curve over F_q bar, curve of an algebraically closed field, I should think of as a two-manifold, but then I have local fields, I can have local fields of any characteristic, of characteristic P, and local fields of characteristic zero, field of, Characteristic zero, like Q_p. So this is the example Q_p, and this is like F_p, Laurent series T. So these are a bunch of two-manifolds. And you can keep going if you want, just to say, you know, finite fields give me one-manifold, and so do, so does the circle. Okay. So this is the picture. Now, if people have heard lectures on geometric langlands, or on this vase Rosetta stone, there's an analogy that's usually made.

如果我有一条曲线，所以这里也许我不该说函数域，我该说，你知道，F_q 上的曲线，F_q 的代数闭包上的曲线，代数闭域上的曲线，我应该想成二维流形，但然后我还有局部域，我可以有任意特征的局部域，特征 P 的，以及特征零的局部域，域，特征零，像 Q_p。所以这是例子 Q_p，这像 F_p，Laurent 级数 T。所以这些是一堆二维流形。如果你想，你还可以继续，就是说，你知道，有限域给我一维流形，圆也是这样。好。所以这就是图像。现在，如果人们听过几何 Langlands 的讲座，或者听过这个〔?〕罗塞塔石碑，通常会有这样一个类比。

**[00:33:42–00:34:07]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> And I guess I want to say that the Rosetta Stone was sort of like, you know, distorted when it was uncovered or something. Something was mistranslated in that the analogy somehow is supposed to tell us that number fields and curves over finite fields are supposed to be analogous to Riemann surfaces. But you see they're kind of, it's off. It's off in that a Riemann surface somehow really is a two-manifold. Well, these guys are really trying to be three-manifolds.

而我想说，罗塞塔石碑在它被发掘出来的时候有点像是，你知道，被歪曲了之类的。有东西被误译了，因为这个类比不知怎么本应告诉我们，数域和有限域上的曲线应该类似于 Riemann 曲面。但你看到，它们有点，这偏了。偏的地方在于，Riemann 曲面说到底真的是二维流形。而这些家伙真的在努力成为三维流形。

**[00:34:07–00:34:40]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> And that, off by one, is why people say that Geometric Langlands is like a categorified or whatever version of the Langlands Program. Geometric Langlands takes place here, or here. It's in the two-manifold world, not where the usual Langlands Program takes place here. I want to present the point of view that they're all part of the same story, and if you just keep track of what dimension you're in, you won't get confused. The structures are the same, you're just evaluating on manifolds of different dimensions. Okay, questions about this story?

而这个差一维，就是为什么人们说几何 Langlands 像是 Langlands 纲领的范畴化或诸如此类的版本。几何 Langlands 发生在里，或里。它在二维流形的世界里，而不是通常 Langlands 纲领发生的地方。我想提出这样一个观点：它们都是同一个故事的一部分，你只要记住自己在哪个维数里，就不会搞混。结构是一样的，你只是在不同维数的流形上求值。好，关于这个故事有什么问题吗？

**[00:34:40–00:35:14]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> Yeah. So in what sense is Q_p a boundary of Z_p? Well, I mean, if I remove, if I take Spec of Q_p and I remove Spec of F_p, I get, sorry, I'm saying it the wrong way, right? I'm saying if I take Spec of Z_p and I invert P, I get Spec of Q_p. So it's really, if you like, it's not a boundary, it's an analog of a punctured disk, right? We usually think of Spec of Q_p as some version of a punctured disk.

对。那么 Q_p 在什么意义上是 Z_p 的边界？嗯，我是说，如果我移除，如果我取 Spec(Q_p) 并移除 Spec(F_p)，我得到，抱歉，我说反了，对吧？我是说，如果我取 Spec(Z_p) 并把 P 可逆化，我得到 Spec(Q_p)。所以它其实，如果你喜欢，它不是边界，它是穿孔圆盘的类似物，对吧？我们通常把 Spec(Q_p) 想成某种穿孔圆盘的版本。

**[00:35:14–00:35:44]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> So here, in the Geometric Langlands Program, for example, rather than a topological circle, you might think of some kind of punctured disc. A punctured disc is playing the role of a one-manifold. So I don't really take the boundary in any precise sense, but when I study things over a punctured disc over an algebraically close field, that's living in the world of one-manifolds. If I have a punctured disc over a finite field, that's a two-manifold. Spec Q_p is something like some version of a punctured disc in mixed characteristics.

所以这里，在几何 Langlands 纲领里，比如，不是拓扑的圆，你可能会想成某种穿孔圆盘。一个穿孔圆盘扮演一维流形的角色。所以我其实并没有在任何精确意义上取边界，但当我研究代数闭域上穿孔圆盘上的东西时，那是生活在一维流形的世界里。如果我有一个有限域上的穿孔圆盘，那是二维流形。Spec Q_p 有点像混合特征中穿孔圆盘的某个版本。

**[00:35:45–00:36:20]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> Then why Spec Z_p is a tubular neighborhood? Because it comes by completing, right? A tubular neighborhood is a thickened version of a completion, right? I take Spec Z and I complete it at p. So again, by tubular neighborhood, I mean very small one, formal completion. So that's what Spec Z_p is. Thank you very much. Okay. Yeah. So, David, so according to your table there, right, so for the local field, for Q_p,

那么为什么 Spec Z_p 是管状邻域？因为它来自完备化，对吧？管状邻域是完备化的加厚版本，对吧？我取 Spec Z 并在 p 处完备化。所以再次，管状邻域，我指的是非常小的一个，形式完备化。所以这就是 Spec Z_p 是什么。非常感谢。好。对。那么，David，根据你那里的表格，对吧，所以对于局部域，对于 Q_p，

**[00:36:21–00:36:51]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

> Since Q_p is in the two-manifold row, so you expect a categorical version of, say, local Langlands, which is, I guess, we've seen a lot of last three weeks. So you're suggesting that they should not expect any categorical global Langlands, right? That's right. Thank you. Yeah, so that will be addressed now in my next topic. So the picture that I'm trying to present

既然 Q_p 在二维流形这一行，那么你会期待一个比如说局部 Langlands 的范畴化版本，我想，我们过去三周见了很多。所以你是在暗示，我们不该期待任何范畴化的整体 Langlands，对吧？对。谢谢。对，那么这个现在将在我下一个主题里处理。所以我要呈现的图像


## §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广

**[00:36:51–00:37:22]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

> is the idea that I want to think about the Langlands correspondence, Langlands correspondence as an equivalence, an equivalence of two, so an equivalence of, let me call them three plus one dimensional arithmetic field theories, so arithmetic topological field theories.

是这样的想法：我想把 Langlands 对应，Langlands 对应，看作一种等价，两个的等价，所以是，让我把它们叫作三加一维算术场论，也就是算术拓扑场论的等价。

**[00:37:22–00:37:51]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

> So what does this mean? So first of all, rather than saying four, I'm saying three plus one. Just to say, because you might complain, wait, there are no four-manifolds in this story. For me, time is still going to be an R. Time is still going to play the role of an ordinary manifold. So I'm going to think about these kind of three-manifolds and cross them with a time. Time is still going to play the role of just this topological. So time is going to be the same as we had in the topological field theory point of view. So they're not going to be like...

那么这是什么意思？首先，不是四维，我说的是三加一。只是为了说明，因为你可能会抱怨，等等，这个故事里没有四维流形。对我来说，时间仍然是一个 R。时间仍然扮演普通流形的角色。所以我要考虑这类三维流形，并把它们与时间作乘积。时间仍然只扮演这个拓扑的角色。所以时间会和我们拓扑场论观点里的一样。所以它们不会像……

**[00:37:51–00:38:20]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

> Funky new four-manifolds. I'm not proposing to extend this dictionary to honest four-manifolds. And the idea of arithmetic topological field theory is I'm going to think about an ordinary topological field theory that's a functor on this right-hand column, and I'm thinking of extending it to this entire picture. So what I want to say is that there's kind of features of the Langlands Program are captured by thinking that there's a four-dimensional field theory that's defined on any of these kind of manifolds.

新奇的新的四维流形。我不建议把这个字典扩张到真正的四维流形。而算术拓扑场论的想法是，我将考虑一个普通的拓扑场论，它是这一右列上的函子，并且我想把它扩张到整幅图。所以我想说的是，Langlands 纲领的某些特征被这样一件事捕捉：有一个四维场论，它定义在任何这些种类的流形上。

**[00:38:20–00:38:49]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

> That when you restrict to honest manifolds, restrict to the honest manifolds, manifolds, this recovers the Kapustin and Witten interpretation of the Geometric Langlands Program, which I'm not assuming that you've seen. I'll try to say something about it. But this is an extension of the Kapustin-Witten picture of Geometric Langlands to this arithmetic setting. And what are the two sides? The two sides are called A and B for a reason.

当你限制到真正的流形，限制到真正的流形，流形，这就恢复了 Kapustin 和 Witten 对几何 Langlands 纲领的解释，我不假设你们见过。我会试着说点什么。但这是 Kapustin–Witten 的几何 Langlands 图像到这个算术情境的扩张。而两侧是什么？两侧叫作 A 和 B 是有原因的。

**[00:38:49–00:39:17]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

> As Dennis, I think, has said, it's supposed to be the arithmetic side and the Galois side. This is A and B are coming from mirror symmetry. So it's supposed to match with the A and B sides of mirror symmetry, except that A also happens to stand for automorphic, so that works out nicely. The B side will be the kind of spectral side or the Galois side, depending on how you call it in the Langlands correspondence. And roughly speaking,

我想 Dennis 说过，它应该是算术侧和 Galois 侧。这里的 A 和 B 来自镜像对称。所以它应该与镜像对称的 A 侧和 B 侧相匹配，只不过 A 又恰好代表自守，所以这就很好地对应上了。B 侧将是所谓的谱侧或 Galois 侧，取决于你在 Langlands 对应里怎么叫它。而粗略地说，

**[00:39:17–00:39:43]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

> What the B-side is going to study, it's going to study algebraic geometry of spaces of Langlands parameters, which I'm just going to call local systems. I have a complex group G^∨, I have a reductive group G^∨, and I'm looking at local systems, which are something like representations of fundamental group of whatever I'm studying into G^∨ up to conjugation.

B 侧要研究的是，它将研究 Langlands 参数空间的代数几何，我就把它叫作局部系统。我有一个复群 G^∨，我有一个约化群 G^∨，而我看局部系统，它们有点像我所研究对象的基本群到 G^∨ 的表示，模去共轭。

**[00:39:44–00:40:13]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

> So the spectral side is going to study these spaces, or if you like, character varieties of three-manifolds, representation varieties of these groups, study them and do algebraic geometry on them. The automorphic side is going to study, roughly speaking, topology, instead of algebraic geometry, it's going to call topology of spaces, of moduli spaces, of bundles. Think of moduli spaces as something like holomorphic bundles or algebraic bundles for the group G.

所以谱侧将研究这些空间，或者如果你喜欢，三维流形的特征簇，这些群的表示簇，研究它们并在它们上面做代数几何。自守侧将研究，粗略地说，拓扑——不是代数几何，而是空间、模空间、丛的拓扑。把模空间想成某种全纯丛或群 G 的代数丛。

**[00:40:13–00:40:43]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

> I already kind of cheated by saying that I'm thinking about this for a number field. These arithmetic locally symmetric spaces I'm thinking about as Bun_G of the number field. But in any case, I'm studying the topology of these spaces of bundles, and the electric-magnetic duality of the Langlands correspondence is supposed to be the equivalence between these two pictures. Okay. Questions? Yes.

我已经有点作弊了，因为我说我是为一个数域考虑这个。这些算术局部对称空间，我想成数域的 Bun_G。但无论如何，我研究这些丛空间的拓扑，而 Langlands 对应的电磁对偶应该就是这两种图像之间的等价。好。问题？请讲。

**[00:40:46–00:41:13]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

> So as far as I remember in this Kapustin-Witten story, there's this hyper-Kähler structure that is important when you go from one side to the other, right? How does that appear in this story here? That's a fantastic question. And I think that's one from my point of view and the work that I'm going to try to ground this with some recent work that I'm talking about in the last day or two. And for that picture, one of the crucial lessons from thinking about the physics

就我记忆所及，在这个 Kapustin–Witten 的故事里，有一种超凯勒结构，当你从一侧走到另一侧时它很重要，对吧？它在这里的故事里如何出现？那是个极好的问题。我想，从我的观点看这是一个，而且我试图用我过去一两天谈到的一些近期工作来给这个奠定基础。而对于那幅图，从思考物理中得到的一个关键教训

**[00:41:13–00:41:42]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

> Or the geometric lagons for response for that matter, is that the two sides are much more symmetric than you think. When you start in number theory, you're studying about automorphic forms, there's no duality. The two sides have completely different flavors. The theory of automorphic forms, the theory of Galois representation has very different flavors. You, of course, have extremely deep connections between them, but they don't seem unequal footing. In the physical setting, you have a symmetry, and as you said, you have extra parameters, like coming from rotating this hyper-Kähler structure and so on, you have extra parameters,

或者，就此而言，几何 Langlands，是两侧比你想象的对称得多。当你在数论里开始时，你在研究自守形式，没有对偶。两侧的风味完全不同。自守形式的理论、Galois 表示的理论，有着非常不同的风味。你当然在它们之间有极其深刻的联系，但它们似乎不在平等的立足点上。在物理情境里，你有一种对称，而且如你所说，你有额外参数，比如来自旋转这个超凯勒结构等等，你有额外参数，

**[00:41:42–00:42:11]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

> That really let you make this into a symmetric statement. This is one particular, maybe I'll say more, this is one particular member of a family of theories, and those families are symmetric on the two sides. To make this particular choice of twist, I've made a choice. This is the same thing that happens in classical mirror symmetry. In physics, there's a purely symmetric statement. 2,2 superconformal field theories are equivalent. You make this A twist on one side, it corresponds to a B twist on the other.

这些参数真的让你能把它变成一个对称的陈述。这是一个特定的，也许我会多说一点，这是一个理论族的特定成员，而那些族在两侧是对称的。要做出这个特定的扭化选择，我作了一个选择。这和经典镜像对称里发生的事一样。在物理里，有一个纯粹对称的陈述。2,2 超共形场论是等价的。你在一侧做这个 A 扭化，它对应于另一侧的 B 扭化。

**[00:42:11–00:42:45]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

> They're very different flavors. So all of a sudden you're doing symplectic topology on one side, you're doing algebraic geometry on the other. But it started from something symmetric. And the same kind of lesson I'd like, so the short answer to you is no, there's no, I mean, there isn't as far as I know, or as far as I know, there isn't like a hyper-Kähler kind of more symmetric version of this. But that's kind of part of the point. We're going to try to use this to make, to think about the symmetry of the two sides and try to see patterns that we didn't see before. Okay, thank you. Questions? Okay, so,

它们有非常不同的风味。所以一下子你在做辛拓扑，你在另一边做代数几何。但它从某个对称的东西开始。而我想得到的同类教训，所以对你的简短回答是，不，没有，我是说，据我所知没有，或者据我所知，没有一个超凯勒式的更对称版本的这个。但这差不多正是要点的一部分。我们将试着利用这个去，去思考两侧的对称性，并试着看到我们以前没看到的模式。好，谢谢。问题？好，那么，

**[00:42:45–00:43:13]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

> Alright, so what I want to do now is just try to fill this in. So I want to tell you what this field theory does, and I guess I have two axes for filling it in. I want to tell you the values on various manifolds, and how they should fit, so I'm going to try to keep that up there. Try to fill it in, and then I'm going to try to tell you about defects. And that's going to be my main theme, is somehow the story of defects really lets, you can see a lot of the phenomena in the Langlands Program by thinking about this field theory with defects. And maybe I should just say ahead of time,

好，那么我现在想做的是填这个表。我想告诉你们这个场论做什么，我想我有两个轴来填它。我想告诉你们在各种流形上的取值，以及它们该如何契合，所以我会试着把它留在那里。试着填它，然后我会试着跟你们讲缺陷。那将是我的主要主题，不知怎么，缺陷的故事真的让你，通过思考带缺陷的这个场论，你可以看到 Langlands 纲领中的很多现象。也许我该预先说明，


## §6 整体算术两侧：自守形式、Galois 表示与函数域情形

**[00:43:13–00:43:43]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

> In the arithmetic setting, I have no idea of what bordisms are. That's a very natural question. Like, there aren't a lot of bordisms here. I can talk about this kind of picture of the boundary of a tubular neighborhood of a knot. I can talk about boundaries. But I don't know of, like, cool bordisms between these arithmetic manifolds. So that's one reason I'm going to emphasize the defect point of view, because that's where I'll see most of the structure. Okay, so let's start. So let's start, for example, in this global arithmetic setting.

在算术情境里，我不知道配边是什么。这是一个很自然的问题。比如，这里没有很多配边。我可以谈这种结的管状邻域边界的图像。我可以谈边界。但我不知道这些算术流形之间有什么酷的配边。所以这是我要强调缺陷观点的原因之一，因为那是我会看到大部分结构的地方。好，那我们开始。比如说，我们在这个整体算术情境里开始。

**[00:43:43–00:44:12]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

> Okay, maybe I should just give these guys names. You know, so I think of this, so this direction, this is kind of the global, so this is global, and I think of this, so this, okay, there's kind of a two-by-two grid here. I don't know exactly how to make this, I guess. It's supposed to be roughly a two-by-two grid. There's kind of global versus local, and there's geometric versus arithmetic.

好，也许我该给这些家伙起名字。你知道，所以我想这个，这个方向，这是整体的，所以这是整体，然后我想这个，所以这个，好，这里有点像一个二乘二的网格。我不太知道怎么做这个，我想。它应该大致是一个二乘二的网格。有整体对局部，还有几何对算术。

**[00:44:13–00:44:41]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

> Maybe I'll draw that as we come along. So global arithmetic setup. So I start with a number field. F is a number field or a function field over a finite field. Then what am I supposed to attach to it? This A theory, this A side. And again, this is just my label for the number field. There's no honest manifold there.

也许我们边走边画那个。所以整体算术设置。所以我从一个数域开始。F 是一个数域，或者有限域上的函数域。那么我该给它附着什么？这个 A 理论，这个 A 侧。而再次，这只是我给这个数域的标记。那里没有一个真正的流形。

**[00:44:41–00:45:06]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

> But I think about that as being roughly this space of cohomological automorphic forms. So there, it really had this cohomology of this arithmetic locally symmetric space. This is where, this is placed as a character of what this automorphic side is. The theory of cohomological automorphic forms. And again, this is, in the number field situation, I really can think about

但我想它大致是这个上同调自守形式的空间。所以在那里，它真的有这个算术局部对称空间的上同调。这就是，这被放在这个自守侧是什么的特征里。上同调自守形式的理论。而再次，这是，在数域情形，我真的可以考虑

**[00:45:07–00:45:36]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

> Co-homology of spaces of bundles. So I can talk about co-homology of spaces of bundles over my curve. I look at this. I feel like I have to execute points of this. That's what this vector space is. This is a long-winded way of saying this A-side is standing for automorphic forms, except we're not going to see all automorphic forms. We're only going to see co-homological or maybe algebraic automorphic forms. These are the ones that are playing a role in this story.

丛空间的上同调。所以我可以谈我的曲线上丛空间的上同调。我看这个。我觉得我不得不执行这个的点。那就是这个向量空间。这是一个冗长的说法，说这个 A 侧代表自守形式，只不过我们不会看到所有自守形式。我们只会看到上同调的，或者也许代数的自守形式。这些是在这个故事里起作用的那些。

**[00:45:36–00:46:05]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

> What is the B side? The B side, I need to attach a vector space. So again, I kind of said this last time. On the B side, I want to attach a vector space, which is studying the algebraic geometry of Galois representations. So you can look at the space of Galois representations. So this is going to be my space of Langlands parameters, or space of Galois.

B 侧是什么？B 侧，我需要附着向量空间。所以再次，我上次大体说了这个。在 B 侧，我想附着向量空间，它在研究 Galois 表示的代数几何。所以你可以看 Galois 表示的空间。所以这将是我的 Langlands 参数空间，或者 Galois 的空间。

**[00:46:06–00:46:35]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

> These are all representations over my global field. The sense in which this is a space is something that's still under active investigation. You have to think carefully what exactly kind of space it is. But you can think of this, in particular, as the deformation theory of Galois representations. And in particular, it contains this theory of deformations of Galois representations. And what you could take is you can think about taking holomorphic functions on this space, algebraic functions on this space.

这些都是我的整体域上的表示。它在何种意义上是一个空间，这仍然是一个正在积极研究的问题。你必须仔细想它到底是什么样的空间。但你可以把它，特别是，想成 Galois 表示的形变理论。特别是，它包含这个 Galois 表示形变的理论。而你能取的是，你可以想取这个空间上的全纯函数，这个空间上的代数函数。

**[00:46:35–00:47:07]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

> A maybe slightly better thing is to think about algebraic distributions. So the dual of those, so maybe sections of the dualizing bundle over this space. So this is something like algebraic distributions. Distributions on this space, the dual functions, and that's what I'm going to take as this B side for my manifold. And so the Langlands correspondence, in particular, will make a statement that is identifying these vector spaces.

也许稍好一点的东西是想代数分布。所以是那些的对偶，也许是这个空间上对偶化丛的截面。所以这有点像代数分布。这个空间上的分布，对偶的函数，而这就是我要作为我的流形的这个 B 侧来取的东西。所以 Langlands 对应，特别是，将作出一个论断，即识别这些向量空间。

**[00:47:07–00:47:36]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

> Such a strong statement hasn't been formulated precisely in the number field situation. In the function field situation, this is exactly a conjecture recently made in this series of works, amazing works by Arinkin, Gaitsgory, Kazhdan, Raskin, Rozenblyum, and Varshavsky. So there's a series of beautiful work where they exactly formulate the Langlands correspondence for function fields as an isomorphism of these vector spaces.

这样一个强的陈述在数域情形还没有被精确地表述。在函数域情形，这正是一个最近在一系列工作中提出的猜想，Arinkin、Gaitsgory、Kazhdan、Raskin、Rozenblyum 和 Varshavsky 的惊人工作。所以有一系列漂亮的工作，他们正好把函数域的 Langlands 对应表述为这些向量空间的同构。

**[00:47:36–00:48:05]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

> That's how this is supposed to relate to what I said last time, but the title of my talk was electric-magnetic duality. And at this point, there's been no electricity and no magnetism. So let me take an example of this that we can write down explicitly, which really will be about electric-magnetic duality. So what I want to do, let me tell you an honest three-manifold.

这就是这应该如何与上次我说的东西联系起来，但我报告的主题是电磁对偶。而到现在为止，既没有电也没有磁。所以让我举一个我们可以显式写下的例子，它真的会是关于电磁对偶的。所以我想做的是，让我告诉你们一个真正的三维流形。

**[00:48:05–00:48:32]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

> Rather than one of these would be three-manifolds. What is this theory supposed to do on the two sides? And I'm going to take, to get to electric-magnetic duality, let's just do Maxwell theory. So in other words, I'm going to take my group G, instead of some crazy G, take group G to be, well, I guess a physicist would say U(1). I'm kind of labeling things by the complex group. So I'm thinking about C^×. Yes, yeah.

而不是这些勉强算三维流形的东西之一。这个理论在两侧应该做什么？而我要取，为了到达电磁对偶，我们就做 Maxwell 理论。所以换句话说，我要把我的群 G，而不是某个疯狂的 G，取群 G 为，嗯，我想物理学家会说 U(1)。我有点按复群来标记东西。所以我在想 C^×。对，对。

**[00:48:40–00:49:09]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

> Okay, David, just going back to that board. So is that just supposed to be an isomorphism of vector space and no more? I mean, what I mean is on the left side, I guess you have, it's a Hecke module, right? How is this structure reflected on the other side? So that's sort of, of course, that's a great, great question. No, the point about this picture is it's supposed to capture most of the salient structures you see. And the Hecke operators will come from the action of line defects. So I'm clearly not going to get to that today.

好，David，回到那块黑板。那么这只是向量空间的同构，仅此而已吗？我是说，我的意思是，在左边，我想你有一个，它是一个 Hecke 模，对吧？这个结构如何在另一侧反映出来？所以这算是，当然，这是一个非常好、非常好的问题。不，这幅图的要点是，它应该捕捉你看到的大部分显著结构。而 Hecke 算子将来自线缺陷的作用。所以我今天显然讲不到那个。

**[00:49:09–00:49:39]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

> But the claim is once you put in all the structure of defects, you can recognize a lot of the things you see in the Langlands program here. It's not just kind of a naked isomorphism. But for now, let's just start there. I've only evaluated my theory. I've not looked at any of the rest of the structure of theory. I've just evaluated my theory on this three-manifold. But now let me kind of tie this to something more concrete. Let's think about the U(1) case, which we'll think of Maxwell theory.

但断言是，一旦你把所有缺陷结构放进去，你就能在这里认出你在 Langlands 纲领里看到的很多东西。这不只是一个赤裸的同构。但现在，我们就从那里开始。我只求值了我的理论。我还没看理论的其他任何结构。我只在这个三维流形上求值了我的理论。但现在让我把这个联系到更具体的东西上。让我们考虑 U(1) 情形，我们会把它想成 Maxwell 理论。


## §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化

**[00:49:40–00:50:13]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

> And this is where electric-magnetic duality will appear. So what is in Maxwell theory? We have in classical Maxwell theory, we have this electron in this field F. That's a combination of the electric and magnetic fields. And the classical Maxwell equations in a vacuum says that, you know, what? Okay. All right. Something like that. Am I stuck? Sorry, what?

而这就是电磁对偶会出现的地方。所以 Maxwell 理论里有什么？在经典 Maxwell 理论里，我们有这个，这个场 F 里的电子。那是电场和磁场的组合。而真空中的经典 Maxwell 方程说，你知道，什么？好。好吧。像那样。我卡住了吗？抱歉，什么？

**[00:50:13–00:50:43]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

> Yeah, okay, sorry, the brain not working. Okay, so classical Maxwell equations in a vacuum have this very nice symmetry under F goes to *F. I guess I should have, next sentence would pin that down. There's a natural symmetry of this when you exchange F with *F, which when you write down what F means, corresponds to changing the electric and magnetic fields. So this is what we mean very classically by electromagnetic duality. Maxwell equations have this cool symmetry.

对，好，抱歉，脑子不转了。好，所以真空中的经典 Maxwell 方程在 F 变为 *F 下有这个非常好的对称性。我想我本该，下一句会把它确定下来。当把 F 与 *F 交换时，这里有一个自然的对称性，而当你写出 F 意味着什么时，这对应于交换电场和磁场。所以这就是我们在非常经典的意义上所说的电磁对偶。Maxwell 方程有这个很酷的对称性。

**[00:50:43–00:51:10]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

> That symmetry breaks once you leave the vacuum, because you have kind of sources for one and not for the other. And it also breaks down when you go, at least naively, when you go to the quantum theory. To quantize Maxwell equations, you have to add this electromagnetic potential. You write F as dA, and this again breaks the symmetry. So the electromagnetic potential breaks the symmetry of F and *F.

一旦你离开真空，这个对称性就破坏了，因为你有某种源，对一个有源而对另一个没有。而且当你，至少朴素地，当你走到量子理论时，它也破坏。要量子化 Maxwell 方程，你必须加上这个电磁势。你把 F 写成 dA，而这又破坏了对称性。所以电磁势破坏了 F 和 *F 的对称性。

**[00:51:10–00:51:41]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

> So, namely, quantum Maxwell theory, when you formulate it in terms of A, doesn't have the symmetry, but it does. So what is quantum, what is the electromagnetic duality for quantum Maxwell theory? Well, okay, let's evaluate this on M3. M3 is now an honest three-manifold. I have to just remind you that we're not doing something crazy. I have a three-manifold, and I'll say, what do you do, well, think of that as space.

所以，也就是说，量子 Maxwell 理论，当你用 A 来表述它时，它没有这个对称性，但它有。那么量子 Maxwell 理论的电磁对偶是什么？嗯，好，让我们在 M3 上求值这个。M3 现在是一个真正的三维流形。我只需提醒你们，我们没在做什么疯狂的事。我有一个三维流形，而我会说，你做什么，嗯，把它想成空间。

**[00:51:41–00:52:10]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

> Fixed space slice. So quantum Maxwell theory is supposed to attach a Hilbert space to this fixed space slice, which is going to be something like L^2 functions on the space of, how did I want to call them? Let me call this space, let me call it connections U(1) of M. So look at the space of all connections. So these are things of the form Nabla is locally looks like D plus A.

固定的空间切片。所以量子 Maxwell 理论应该给这个固定的空间切片附着一个 Hilbert 空间，它将有点像，在什么的空间上的 L^2 函数，我想叫它们什么来着？让我把这个空间叫作，让我叫它 M 的 U(1) 联络空间。所以看所有联络的空间。所以这些是形如，Nabla 局部看起来像 D 加 A 的东西。

**[00:52:10–00:52:42]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

> So it's all connection. You want bundles on M with a connection. That's the space of fields on a fixed M, and my quantization is roughly supposed to be L^2 functions on this. I have to define exactly what that means. But, all right, so let's unpack that. What is the space of connections on M look like? Space of connections on M, there's two pieces that I can, well, it has a natural decomposition into three pieces. By the way, what I'm saying now is explained much more nicely in this article of

所以全是联络。你要 M 上带联络的丛。那是在一个固定 M 上的场空间，而我的量子化大致应该是在这上面的 L^2 函数。我得精确地定义那是什么意思。但，好，让我们把它展开。M 上的联络空间长什么样？M 上的联络空间，我能分成两块，嗯，它有一个自然的三块分解。顺便说一下，我现在说的在这篇文章里解释得好得多，

**[00:52:42–00:53:11]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

> Freed, Moore, and Segal called The uncertainty of fluxes, where they say this very nicely. So what do they say? So the space of connections kind of has three parts. The space of connections, or maybe even four parts. There's one thing, which is H^2 of M with integer coefficients. This is where, if you'd like, the first Chern class lives, of your bundle. Or if you'd like, physically, this is the magnetic flux.

Freed、Moore 和 Segal 的《The uncertainty of fluxes》，他们在那里说得非常漂亮。他们说什么？联络空间大概有三部分。联络空间，或者也许甚至四部分。有一个东西，是 M 的整系数 H^2。这就是，如果你喜欢，你的丛的第一 Chern 类所在的地方。或者如果你喜欢，物理上，这是磁通量。

**[00:53:11–00:53:39]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

> Given such a connection, you get a characteristic class here. So there's a lattice. So part of this space is a lattice. There's some infinite dimensional vector space given by some space of differential forms that I'm going to essentially ignore. And then there's another part, which is a space which you can write as H^1 of M with U(1) coefficients. But I'm thinking of U(1) kind of as locally constant version of U(1). This is the space of flat connections.

给定这样一个联络，你在这里得到一个特征类。所以有一个格。所以这个空间的一部分是一个格。有某个无限维向量空间，由某个微分形式空间给出，我基本上会忽略它。然后还有另一部分，是一个你可以写成 M 的 U(1) 系数 H^1 的空间。但我是把 U(1) 想成 U(1) 的局部常值版本。这是平坦联络的空间。

**[00:53:41–00:54:07]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

> So among the connections, I have the supply of connections, I have the magnetic flux, and I have this space V. So I also have some gauge symmetry, so there's really an extra factor in some sense of V of the classifying space of U(1), if I keep track of the gauge symmetry. Okay, so this is the space I'm supposed to do L^2 of it, and the observation to make here is that this space is symmetric

所以在联络之中，我有联络的空间，我有磁通量，我有这个空间 V。所以我还有一些规范对称性，所以如果我把规范对称性记在心上，某种意义上真的有一个 U(1) 的分类空间的 V 的额外因子。好，所以这就是我要对它做 L^2 的空间，而这里要做的观察是，这个空间是对称的

**[00:54:07–00:54:35]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

> Under exchanging E and B, or exchanging F and *F, really what that symmetry does, this space has a natural symmetry, which is given by the theory of just Fourier series. This, there's a duality exchanging, this is a product of circles, this is just a bunch of circles, a finite dimensional torus, this is the lattice. And classical Fourier series tells you that, you know, L^2 on this is identified with L^2 on that.

在交换 E 和 B，或者交换 F 和 *F 之下，那个对称性真正做的是，这个空间有一个自然的对称性，它由 Fourier 级数的理论给出。这个，有一个对偶在交换，这是一个圆的乘积，这只是一堆圆，一个有限维环面，这是格。而经典 Fourier 级数告诉你，你知道，这上面的 L^2 与那上面的 L^2 被等同起来。

**[00:54:36–00:55:05]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

> That exactly exchanges magnetic flux with electric flux, which are winding modes around this torus. There's also some self-symmetry, some Fourier transform part of this, but let me ignore that. So what I'm trying to convey very briefly is that when you study Maxwell theory, classical Maxwellian theory, you have a symmetry. When you quantize Maxwell theory, you still have a symmetry. Quantum Maxwell theory valued on a three-manifold has this very nice symmetry exchanging electricity and magnetism.

那正好交换磁通量和电通量，它们是绕这个环面的绕行模式。这里还有一些自对称性，其中一些 Fourier 变换的部分，但让我忽略它。所以我试着非常简短地传达的是，当你研究 Maxwell 理论，经典 Maxwell 理论时，你有一个对称性。当你量子化 Maxwell 理论时，你仍有一个对称性。取值在三维流形上的量子 Maxwell 理论有这个非常好的对称性，交换电与磁。

**[00:55:05–00:55:33]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

> Now, what does that have anything to do with the kind of stuff I'm saying? Because now we're going to go to topological Maxwell theory. So what am I going to do? I'm going to take this Maxwell theory and I'm going to replace it by what's called N equals 4 supersymmetric Maxwell theory. That effectively means exactly the thing I was writing before. It basically means I'm replacing U(1) connections with C^× connections.

那么，这和我说的这类东西有什么关系？因为现在我们要走到拓扑 Maxwell 理论。所以我要做什么？我要拿这个 Maxwell 理论，把它替换成所谓的 N = 4 超对称 Maxwell 理论。那有效地意味着我前面写的东西。它基本上意味着我把 U(1) 联络换成 C^× 联络。

**[00:55:33–00:56:03]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

> Kind of complexifies your space. You really study a serious C^× connection. It also has some fermionic fields. So there's some supersymmetric version, which we then are going to do this mechanism. We're going to pass it some cohomology. When we pass the cohomology, that's when the symmetry breaks. This story is completely symmetric between electricity and magnetism. But once we pass through this topological version, the two sides will all of a sudden look very different. And what is the two sides? So now, on one side,

有点把你的空间复化。你真的研究一个正经的 C^× 联络。它还有一些费米子场。所以有某个超对称版本，然后我们要做这个机制。我们要对它取某个上同调。当我们取上同调时，那就是对称性破坏的时候。这个故事在电与磁之间是完全对称的。但一旦我们通过这个拓扑版本，两侧会突然看起来非常不同。而两侧是什么？所以现在，在一侧，

**[00:56:03–00:56:35]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

> So I take this story, and on one side I do this A-twist, and on one side I'm going to do a B-twist. What does the A-twist mean? I'm going to replace L^2 of the space of flat connections with just the cohomology, maybe I'd be careful, maybe it should be homology, but let me, cohomology of this space of connections. So I'm keeping the space the same, or if you'd like you can think of C^× connections, that won't change the topology. I look at the space of U(1) connections on M, and now I take its cohomology.

所以我拿这个故事，在一侧我做这个 A 扭化，在一侧我要做一个 B 扭化。A 扭化是什么意思？我要把平坦联络空间的 L^2 替换成只是上同调，也许我该小心，也许它应该是同调，但让我，这个联络空间的上同调。所以我保持空间不变，或者如果你喜欢，你可以想成 C^× 联络，那不会改变拓扑。我看 M 上的 U(1) 联络空间，现在我取它的上同调。

**[00:56:36–00:57:11]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

> So first of all, that kills off this vector. This vector space goes away. And what do I have? I have cohomology of a torus. That's some little exterior algebra. Then I have cohomology of this lattice. Lattice is discrete, so it's just functions on the lattice. Looks like Fourier series. What does the B-twist do? The B-twist does, I look at now, holomorphic functions, or if you call it Dolbeault cohomology, it's holomorphic functions.

所以首先，那杀掉了这个向量。这个向量空间消失了。而我有什么？我有环面的上同调。那是某个小小的外代数。然后我有这个格的上同调。格是离散的，所以它只是格上的函数。看起来像 Fourier 级数。B 扭化做什么？B 扭化做的是，我现在看全纯函数，或者如果你叫它 Dolbeault 上同调，它是全纯函数。

**[00:57:11–00:57:41]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

> On the space of flat C^× connections. So I've replaced my U(1) by C^×, and now I'm only looking at flat connections, but instead of looking at L^2, I'm looking at holomorphic functions on it, or Dolbeault cohomology. Now you say, how does that possibly lie up here? The main, let's not worry about all the details, the main contribution was functions on a lattice. I had like a group algebra of this lattice. This guy, flat C^× connections,

在平坦 C^× 联络的空间上。所以我把我的 U(1) 换成了 C^×，现在我只看向平坦联络，但不是看 L^2，我看它上面的全纯函数，或者 Dolbeault 上同调。现在你说，那怎么可能与这里对齐？主要的，我们不要担心所有细节，主要贡献是格上的函数。我有这个格的某种群代数。这个家伙，平坦 C^× 联络，

**[00:57:41–00:58:11]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

> That's, you know, H^1 of M C^×. That looks like C^× to, what is it, the first Betti number. So it's a torus. It's a complex torus. And holomorphic functions on a complex torus are given by the Laurent polynomial. This is a bunch of copies. This looks like C of ZZ inverse to some power, the first Betti number. And so does this thing.

那是，你知道，M 的 H^1 取值 C^×。它看起来像 C^× 的，什么来着，第一 Betti 数次方。所以它是一个环面。它是一个复环面。而复环面上的全纯函数由 Laurent 多项式给出。这是一堆副本。这看起来像 C 的 ZZ 逆某个幂次，第一 Betti 数。而这个东西也是这样。

**[00:58:13–00:58:42]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

> Again, I have Poincaré duality, b_2 equals b_1. So functions on a lattice look like polynomial functions on a torus. So that's my A side, that's my A theory, that's my B theory. So, you know, the topology of space of connections matches the algebraic geometry of space of flat connections. So that's why this is called electric-magnetic duality. In the Abelian case, in ordinary manifolds, this really is the symmetry of Maxwell theory.

再次，我有 Poincaré 对偶，b_2 = b_1。所以格上的函数看起来像环面上的多项式函数。所以那是我的 A 侧，那是我的 A 理论，那是我的 B 理论。所以，你知道，联络空间的拓扑与平坦联络空间的代数几何相匹配。所以这就是为什么它叫电磁对偶。在 Abel 情形，在普通流形上，这真的是 Maxwell 理论的对称性。

**[00:58:42–00:59:13]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

> But it's kind of been twisted in a way where it's less recognizable. So on one side, you're only going to see magnetic phenomena. This is the magnetic flux. On one side, you're only going to see electric phenomena. So it's like a piece of the full puzzle. So that's the thing we're trying to generalize. So first of all, there's a generalization of these two non-abelian groups. That's the Kapustin-Witten S duality. And then we're studying it for other what would be three-manifolds.

但它以某种方式被扭化了，变得不那么可辨认。所以在一侧，你只会看到磁现象。这是磁通量。在一侧，你只会看到电现象。所以它就像完整谜题的一个碎片。所以这就是我们试图推广的东西。所以首先，有一个到这两个非阿贝尔群的推广。那就是 Kapustin–Witten S 对偶。然后我们正在为其他“算是”三维流形研究它。


## §8 收尾与提问：一般群、超凯勒对称性与后续课程

**[00:59:14–00:59:44]** §8 收尾与提问：一般群、超凯勒对称性与后续课程 · qa

> I'm not sure when, I'm supposed to stop soon, right? Two minutes, yeah. So, okay, so what I want to do next, I obviously don't have time to start a new topic, so I've just basically been focusing on what the vector spaces attached to three-manifolds are. What I want to do next is talk about the categories attached to two-manifolds. This is going to be the local Langlands correspondence, and I'll explain the structure of the defects of every dimension, and they'll line up with things like Hecke operators and ramification.

我不确定什么时候，我快该停了，对吧？两分钟，对。所以，好，我接下来想做的是，我显然没时间开始新主题，所以我基本上一直聚焦于附着在三维流形上的向量空间是什么。我接下来想谈的是附着在二维流形上的范畴。这将是局部 Langlands 对应，我会解释每个维数缺陷的结构，它们将与 Hecke 算子和分歧之类的东西对齐。

**[00:59:44–00:59:56]** §8 收尾与提问：一般群、超凯勒对称性与后续课程 · qa

> And all kinds of other things. And then the final lecture on Friday is going to be about boundary conditions in this four-dimensional field theory, which is going to relate to the relative Langlands programs. So I'll stop there.

以及各种其他东西。然后周五的最后一讲将是关于这个四维场论中的边界条件，它将与相对 Langlands 纲领有关。所以我就停在这里。

**[01:00:04–01:00:37]** §8 收尾与提问：一般群、超凯勒对称性与后续课程 · qa

> Are there more questions? Sorry, David. So just to reconcile this U(1) picture with the case of general G. So I guess the question was whether in the general case you expect some universal objects sitting above those A and B side for which they are like obtained by some symmetry breaking or something like that. Okay, so there definitely is in the Geometric Langlands, what to say, in the setting of Honest Manifolds, or if you like, forget about that, in the Geometric Langlands Program,

还有更多问题吗？抱歉，David。所以只是为了把 U(1) 图像与一般 G 情形协调起来。所以我想问题是，在一般情形，你是否预期某些普遍对象坐落在那些 A 和 B 侧之上，它们像是通过某种对称性破缺之类的得到的。好，所以在几何 Langlands 里肯定有，怎么说呢，在真正流形的设置里，或者如果你喜欢，忘掉那个，在几何 Langlands 纲领里，

**[01:00:37–01:01:06]** §8 收尾与提问：一般群、超凯勒对称性与后续课程 · qa

> The Geometric Langlands Program is originally formulated as non-symmetric, but it has an extra parameter that you can add, as Daniel was asking about. It has a version which is completely symmetric. So there you have a completely symmetric story, and both of them study, so to speak, the same hyper-Kähler manifold, which is roughly the cotangent bundle of the space of G bundles, and roughly the cotangent bundle of the space of G dual bundles, and it relates sort of the same questions in a symmetric way.

几何 Langlands 纲领最初被表述为非对称的，但它有一个你可以添加的额外参数，正如 Daniel 所问的。它有一个完全对称的版本。所以在那里你有一个完全对称的故事，而两者，可以说，研究同一个超凯勒流形，它大致是 G 丛空间的余切丛，也大致是 G 对偶丛空间的余切丛，并且它以对称的方式联系着某种相同的问题。

**[01:01:06–01:01:37]** §8 收尾与提问：一般群、超凯勒对称性与后续课程 · qa

> So the Kapustin-Witten picture, one of the great things about it is it's completely symmetric on the two sides, except that I've done one measurement on one side and another measurement on the other side, but I can flip them around or I can add some parameters where it becomes completely the same. In the arithmetic situation, I don't have any reason to think that there's any symmetric version.

所以 Kapustin–Witten 的图像，它的一个伟大之处是它在两侧完全对称，除了我在一侧做了一个测量，在另一侧做了另一个测量，但我可以把它们翻转，或者我可以添加一些使它们变得完全相同的参数。在算术情形，我没有任何理由认为存在任何对称版本。

**[01:01:37–01:02:05]** §8 收尾与提问：一般群、超凯勒对称性与后续课程 · qa

> You know, they have some common origin at the top, right? So you're saying in the Kapustin-Witten theory that there is also a guy sitting on top. Kapustin-Witten studied a single quantum field theory, which is four-dimensional N equals four super Yang-Mills field theory. So the particular four-dimensional quantum field theory, and I guess I want to think, again, this is very, very loose, but the full quantum field theory is like studying all of L^2. I mean, well, in this case, it literally is.

你知道，它们在顶部有某种共同的起源，对吧？所以你是说在 Kapustin–Witten 理论里也有一个家伙坐在顶部。Kapustin–Witten 研究的是单个量子场论，也就是四维 N = 4 超 Yang–Mills 场论。所以是那个特定的四维量子场论，我想，再次，这是非常非常松散的，但完整的量子场论就像研究全部的 L^2。我是说，嗯，在这个情形，它字面上就是。

**[01:02:05–01:02:30]** §8 收尾与提问：一般群、超凯勒对称性与后续课程 · qa

> So then they, and there's a very famous conjecture in physics, which is electric-magnetic S-duality. It's really a conjecture in the non-abelian setting. In the abelian setting, you could just write it down. Non-abelian setting, you can deduce it from M-theory or, you know, there's, you can bring, deduce it from other things, but it's not something you can really directly verify. But there's this S-duality conjecture on the level of the full physical theory. But now being supersymmetric means there's a whole lot of differentials floating around.

所以他们，而物理里有一个非常著名的猜想，就是电磁 S 对偶。它在非阿贝尔情形真的是一个猜想。在阿贝尔情形，你直接就能写下来。非阿贝尔情形，你可以从 M 理论推导，或者，你知道，你可以从其他东西推导，但这不是你能真正直接验证的东西。但在完整的物理理论层面上有这个 S 对偶猜想。但现在，是超对称意味着有一大堆微分在四处飘浮。

**[01:02:30–01:03:09]** §8 收尾与提问：一般群、超凯勒对称性与后续课程 · qa

> There's some super algebra acting, has some odd elements squaring to zero. So you can turn one of them on, pass the cohomology of one of them. That corresponds to turning on another one on the other side. But the one that corresponds to this A, this topological measurement, corresponds to one that's a kind of double, like a de Rham-type differential and a Dolbeault-type differential get exchanged. So you've broken the symmetry by doing this topological twist. So in that story, everything is completely symmetric. Yeah, I mean, in arithmetic, all, you know, absolutely no reason to think that, but. Zoom audience.

有某个超代数作用，它有一些奇元素其平方为零。所以你可以打开其中一个，取其中一个的上同调。那对应于在另一侧打开另一个。但对应于这个 A，这个拓扑测量的那个，对应于一个，它有点双重，像是 de Rham 型微分和 Dolbeault 型微分被交换。所以你通过做这个拓扑扭化破坏了对称性。所以在那个故事里，一切都是完全对称的。对，我是说，在算术里，所有，你知道，绝对没有理由那样想，但是。Zoom 听众。

**[01:03:09–01:03:13]** §8 收尾与提问：一般群、超凯勒对称性与后续课程 · qa

> No questions from you. So let's thank David again.

你们没有问题。那我们再次感谢 David。
