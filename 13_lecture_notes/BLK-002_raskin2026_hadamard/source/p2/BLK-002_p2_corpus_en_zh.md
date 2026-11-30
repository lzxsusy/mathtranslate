# Sam Raskin，Hadamard 讲座 2026（2026-03），几何 Langlands 的若干方面 · 第 2 讲（2/6）— 英中对照

英文＝转写纠错稿，中文＝对照讲义术语表（`glossary.tsv`，185 条冻结）译出，每块一行元数据。
听不清处以 `〔?〕` 标出。


## §1.1 层论

**[00:00:00–00:01:12]** p3 · §1.1 · `sec:1.1` · 引子

> Thanks everyone for coming back. So yeah, I wanted to continue with the discussion of sort of the setup of the Geometric Langlands program. First, any questions before I start in on it? Do you recall what we talked about yesterday? Yes, because some people weren't here. I will recall some of what we talked about yesterday. But some of what we talked about yesterday was kind of technical, and I'm not going to recall it. Okay, so what happened last time, so we sort of discussed the three settings I want to discuss in these lectures for a global unramified geometric Langlands correspondence.

感谢大家回来。那么，对，我想继续讨论几何 Langlands 纲领的框架。开始之前先有什么问题吗？你们还记得我们昨天讲了什么吗？对，因为有些人当时不在。我会回顾一下昨天讲的一部分内容。但昨天讲的东西有些比较技术性，那部分我就不回顾了。好，那么上次讲的是——我们大致讨论了我想在这几讲里讨论的、关于整体非分歧几何 Langlands 对应的三种设定。

**[00:01:12–00:02:19]** p3 · §1.1 · `sec:1.1` · 引子

> D-modules is our category of sheaves. Next was the Betti world, where sort of, sometimes I write this as all sheaves, or maybe all sheaves with nilpotent singular support, is the category of sheaves. So these are just sort of sheaves for the complex topology. And the last was the Aytal world, where just... I don't know. étale sheaves are sheaves, but usually I just call them sheaves. And then we introduced the Hecke symmetries at the end of the talk. And so again, briefly, the sort of naive setup would be that you say that for every x and x and every

D-模是我们的层范畴。接下来是 Betti 世界，那里——有时我把它写成「所有层」，或者也许是「带幂零奇异支撑的所有层」，就是层范畴。所以这些大致就是复拓扑下的层。最后是 étale 世界，那里就……我不知道。étale 层就是层，但通常我就直接叫它们层。然后在上次讲座末尾我们引入了 Hecke 对称性。那么再简短地说，朴素的框架大致是：你说对每个 x、每个 x，以及每个


## §4.1 Hecke 函子

**[00:02:19–00:03:20]** p12 · §4.1 · `def:hecke-functor` · 引子

> representation of G∨, then you get this corresponding Hecke functor from sheaves on bun G to sheaves on bun G, so to say, in any of the settings above. And if you have an n-tuple of points and representations indexed by the same points, then you get sort of some kind of thing you can compose. So this is sort of the composition and the order doesn't matter. So this is some kind of endofunctor. And these kind of compose in a certain way where if the points are distinct, there's nothing you can say. But if the points are together, then you can sort of collapse two representations into their tensor product.

G∨ 的表示，那么你就得到相应的 Hecke 函子，从 Bun_G 上的层到 Bun_G 上的层——可以这么说——在上面任何一种设定里。而如果你拿到一组 n 个点，以及由这同一组点标号的表示，那么你就得到某种可以复合的东西。所以这大致就是复合，而且次序无关紧要。所以这是某种自函子。而它们以某种方式复合：如果这些点互不相同，那你就没什么可说的。但如果这些点凑在一起，那你就可以把两个表示坍缩进它们的张量积。

**[00:03:20–00:03:51]** p12 · §4.1 · `def:hecke-functor` · 引子

> And I also said that you can sort of take a construction like this, you could weight it by a constructable sheaf, so to say, in the variables x1 up to xn, or just any sheaf in the variables x1 up to xn, and then kind of integrate that out. And so there's this sort of souped-up version, which was that there was some kind of source category, which we called RepGCheckRun, and this acted on sheaves on G.

我还说过，你可以把这样一个构造——你可以用一个可构造层给它加权，可以这么说，在变量 x1 到 xn 上，或者就是变量 x1 到 xn 上的任意一个层，然后大致把它积掉。于是就有了这种加强版：存在某种来源范畴，我们把它叫做 Rep(G∨)_Ran，而它作用在 Bun_G 上的层上。


## §5.2 范畴化的几何 Langlands 等价

**[00:03:54–00:05:27]** p18 · §5.2 · 题外

> And so this is the place I wanted to start the discussion today. So, questions? Was that a sufficient recap? Okay, so now I want to start discussing spectral actions. Okay, so in any of these contexts, so remember I had spaces of local systems for each of these. I have a symmetric monoidal functor that plays an important role, which we call locspec. And this, just because the notation in the subject has to be really off-putting all the time.

所以这就是我今天想开始讨论的地方。那么，有问题吗？这个回顾够了吗？好，那现在我想开始讨论谱作用。好，所以在这些语境中的任何一个里——记得我为每一种都准备了局部系统的空间。我有一个起重要作用的对称幺半函子，我们把它叫做 LocSys。而这个——就因为这门学科的记号必须时时刻刻都让人望而生畏。

**[00:05:28–00:06:47]** p18 · §5.2 · `sec:5.2` · 定义

> And so this look spec goes from rep gcheck run into this category of quasi-coherent sheaves on look sys, well, gcheck. So far, it's not really anything about the dual group. And this is sort of question mark. So we had these various symbols that go here, and this is appropriate to our setting. And let me first state the intuitive idea. So kind of like on that board over there, if you have x1 up to xn, some kind of points of x and you have some representations then this gives rise to some kind of object I'll write a little bit formally like this inside of this I'll write it as the sort of convolution product the tensor product so this is the so there's some sort of associated object inside of this

那么这个 LocSys 从 Rep(G∨)_Ran 出发，进入拟凝聚层的范畴——在 LocSys_{G∨} 上，嗯，是 G∨。到目前为止，这其实还没真正涉及对偶群。而这里大致是个问号。所以我们要把这些各种各样的符号填到这里，而这对我们的设定是合适的。让我先陈述直观的想法。那么，就像那边黑板上那样，如果你有 x1 到 xn，X 的某些点，并且你有一些表示，那么这就产生某种对象——我会稍微形式化一点地这样写——在这个里面，我会把它写成那种卷积积、张量积——所以这就是——所以在这个里面有着某种相伴的对象

**[00:06:47–00:07:14]** p18 · §5.2 · `sec:5.2` · 定义

> Rep(G∨)_Ran, namely, if you think just, I have an object for each one of these points labeled by a representation, and then I can tensor them in Rep(G∨)_Ran, which is a symmetric monoidal category. And so this is sort of the object that gives rise to the Hecke functor I wrote over there. Not sort of, this is the object that gives rise to that Hecke functor.

Rep(G∨)_Ran，也就是，如果你就这么想：对其中每一个点，我有一个由表示标号的对象，然后我可以在 Rep(G∨)_Ran 里把它们张量起来，而这是一个对称幺半范畴。所以这大致就是产生我在那边写的那个 Hecke 函子的对象。不是「大致」——这就是产生那个 Hecke 函子的对象。

**[00:07:14–00:08:09]** p18 · §5.2 · `ex:ev-loc` · 构造

> And so I can take this object and I can ask what's the corresponding quasi-coherent she-fun, locusis, G∨. And then the point is each xi is going to give rise to a map from local systems on x to local systems kind of at this point. What are local systems on a point? They're all trivial, right? That's what we learn in algebraic topology. It's just a point, right? No, but they're not canonically trivial. And so this is actually a copy of the classifying stack. BG check. So I'm saying just...

那么我可以取这个对象，然后问：对应的拟凝聚层是什么——在 LocSys_{G∨} 上。然后关键在于，每个 xi 都会产生一个映射，从 X 上的局部系统，到大致在这个点处的局部系统。一个点上的局部系统是什么？它们全是平凡的，对吧？这就是我们在代数拓扑里学到的东西。它就只是一个点，对吧？不，但它们并不是典范平凡的。所以这其实是一份分类叠。B G∨。所以我是说，就……

**[00:08:09–00:08:38]** p18 · §5.2 · `ex:ev-loc` · 构造

> kind of like, imagine the group is GLN, so if you have like a locally constant, so a point of B GLN is just a vector space of the given dimension, and I'm saying that if you have a local system on X of rank N, then you get, for each point, an N-dimensional vector space, and it's just taking the fibre at that point. Very simple-minded construction. And so then that's going to give rise to a functor from Rep(G∨) to QCoh of LocSys_{G∨}.

就好比，想象这个群是 GL_N，那么如果你有一个局部常值的——B GL_N 的一个点就只是一个给定维数的向量空间，而我是说，如果你有 X 上一个秩为 N 的局部系统，那么对每个点你就得到一个 N 维向量空间，而这无非就是取该点处的纤维。非常朴素的构造。于是这就产生一个函子，从 Rep(G∨) 到 LocSys_{G∨} 的 QCoh。

**[00:08:38–00:09:23]** p18 · §5.2 · `ex:ev-loc` · 构造

> of X, and this is called sending V to the corresponding evaluation bundle, I guess VI, which we sometimes write EVIXI, this is the evaluation bundle, so then of course I just answer these. Okay, I feel like if I were giving this talk in America I would just stop here, but in France I always feel like I have to write all the formulas very...

——X 的，这叫做把 V 送到相应的求值丛，我猜是 V_i，我们有时写成 Ev_{X,i}，这是求值丛，那么当然，我就只是回答这些。好，我觉得如果我在美国讲这个报告，我到这里就停了，但在法国我总觉得我必须把所有公式都写得非常……

**[00:09:23–00:10:39]** p18 · §5.2 · `ex:ev-loc` · 定义

> rigorously. So more formally, so let me remind that RepGCheck run was designed to receive functors from RepGCheck tensor i, tensor sheaves, on x to the j. Let me just put i. for every finite set i. So some kind of colimit so that there were sort of definitional functors like this, and really there's for every map, but they're all designed... These ones are sort of generating. So you have to think about the i to j's when you say the compatibilities between the functors, but let me not do that level of rigour in a lecture. Okay, so what I need to tell you...

严格。那么更形式化地说，让我提醒一下，Rep(G∨)_Ran 的设计是为了接收从 Rep(G∨)^{⊗I} ⊗（X 上的层）到〔?〕的函子。我就先把它写成 I。对每个有限集 I。所以是某种余极限，使得有这种定义性的函子，而实际上对每个映射都有，但它们都是被设计出来的……这些大致是生成元。所以当你说函子之间的相容性时，你得考虑那些从 I 到 J 的东西，但讲座里我就不做这种程度的严格性了。好，那么我需要告诉你们的是……

**[00:10:45–00:12:04]** p18 · §5.2 · `ex:ev-loc` · 定义

> OK, so I need to provide functors from here to this QCoh of LS G∨. So the input is that there exists a tautological functor from this QCoh of LS G∨. From rep G∨, there exists a tautological, let's say, symmetric monoidal functor into these. sheaves on x. And this is basically, so let me just kind of explain how this works. So in example one, LS, gcheck, okay, so this is the duram setting. So this LS, gcheck, duram, well, it was the space of maps from this x duram into bgcheck.

好，那么我需要提供从这里到 LocSys_{G∨} 的 QCoh 的函子。所以输入是：存在一个典范的函子，从 LocSys_{G∨} 的 QCoh——从 Rep(G∨) 出发，存在一个典范的、不妨说是对称幺半的函子，进入这些——X 上的层。而这基本上就是——让我就解释一下这是怎么运作的。那么在例一里，LocSys_{G∨}，好，所以这是 de Rham 设定。那么这个 LocSys_{G∨} 的 de Rham 版本，嗯，它是从这个 X_dR 到 B G∨ 的映射空间。

**[00:12:04–00:13:21]** p18 · §5.2 · `ex:ev-loc` · 构造

> so this is this sort of space where you take x and you identify infinitesimally close points and it's designed so quasi-coherent sheaves on here are d-modules on x and so that tells you that there's a canonical map to here and then by pullback you get a map from representations of G∨ to QCoh of this x-derom times LS G∨-de Rham which is the same thing as Oh, I'm supposed to write it in the other direction. And so just intuitively, what's happening here? So I'm starting with a representation of G∨. And then I'm forming some kind of sheaf on kind of locus G∨ times x. So that means every time you give me a local system and a point, I'm supposed to form some vector space out of that data. And so what I do is I take my representation. I take my local system.

所以这就是那种空间：你取 X，然后把无穷接近的点等同起来，而它的设计使得这里的拟凝聚层就是 X 上的 D-模，于是这告诉你存在一个典范的映射到这里，然后通过拉回你就得到一个映射，从 G∨ 的表示，到 X_dR × LocSys_{G∨}^{dR} 的 QCoh——这跟……是同一回事。哦，我应该把它写在相反的方向上。那么直觉上，这里发生了什么？我从 G∨ 的一个表示出发。然后我在 LocSys_{G∨} × X 上构造某种层。所以这意味着，每当你给我一个局部系统和一个点，我就应该由这些数据构造出某个向量空间。所以我做的就是：取我的表示，取我的局部系统。

**[00:13:21–00:14:50]** p18 · §5.2 · `ex:ev-loc` · 构造

> I twist it to get a local system on X, and then I take the fibre at the marked point. So that's what this is expressing. Questions about that? So examples two and three are in the Betti and étale worlds. Actually, I have a functor here from Repticheck to Quasico of locus G∨, tensor local systems on X, and locus G∨ was actually essentially defined, well, it was defined in the étale world to be universal for receiving such a functor. So this is kind of a Tanakian picture on what locus is, is it's sort of the thing that receives a symmetric monoidal functor like this. It's always, I should say, right t-exact functor.

我把它扭转，得到 X 上的一个局部系统，然后我在标记点处取纤维。所以这就是这里所表达的东西。关于这个有问题吗？那么例二和例三是 Betti 世界和 étale 世界里的。实际上，我这里有一个函子，从 Rep(G∨) 到 LocSys_{G∨} 的 QCoh ⊗（X 上的局部系统），而 LocSys_{G∨} 其实本质上就是被定义的——嗯，它是在 étale 世界里被定义为接收这类函子的万有对象。所以这大致是一种 Tannakian 图景：LocSys 是什么？它就是那种接收这样的对称幺半函子的东西。它总是——我应该说——右 t-正合函子。

**[00:14:55–00:16:03]** p18 · §5.2 · 题外

> Okay, questions so far? So, is there any problem to replace QCoh with IndCoh for this? For this construction? There's no problem exactly, but... So, QCoh lives inside of IndCoh, and if you do this in the IndCoh world, then you'll land in QCoh. Yeah, in some sense this is one of the difficulties of the subject, actually, is that it's... which, just to be clear why that is, so, like, what we're doing here is we're sort of, I mean, how should I say it? Yeah, that's kind of intuitively what's happening here. At least when you take the fibre at any point here you get something perfect. Yeah, so it really, it's like,

好，到目前为止有问题吗？那么，把这个构造里的 QCoh 换成 IndCoh，会有什么问题吗？严格说没有问题，但是……QCoh 是住在 IndCoh 里面的，如果你在 IndCoh 的世界里做这件事，那你落到的还是 QCoh。对，某种意义上这其实是这个主题的困难之一，就是它……为了说清楚为什么会这样，那么，比如我们这里做的事情是，我是说，该怎么说呢？对，这大概就是直观上正在发生的事情。至少你在这里任意一点取纤维，得到的东西是完美的。对，所以它真的，就像是，

**[00:16:06–00:17:00]** p18 · §5.2 · `thm:categorical-1` · 注

> Yeah, so you can think that we're sort of, I guess what we're kind of trying to do with this construction in some ways is take this thing, which is not sensitive to like really the global issues with X, it's, I mean, like, it was a construction that made sense for any curve, it didn't have to be a global curve by any means, it's somehow, it knows stuff about the, sort of say the topology of X, but but it's you should think of it as kind of something of local nature and you should think of this space as something of global nature and we're kind of trying to in some sense like integrate I don't know how to say it right so this is some kind of local to global procedure this localisation that we're doing I guess that's the way we think about it

对，所以你可以认为，我们大致上，我想，我们想用这个构造做的，某种程度上是把这个东西拿过来，而它对 X 的整体问题其实并不敏感，我是说，这本来就是个对任何曲线都说得通的构造，它完全不必是一条整体曲线，它多多少少知道一些 X 的、比如说拓扑方面的东西，但是但是你应该把它想成某种局部性的东西，而你应该把这个空间想成整体性的东西，然后我们某种程度上是在试着做积分——我不知道该怎么说才准确——所以这是某种从局部到整体的过程，就是我们正在做的这个局部化，我想我们就是这么理解它的。

**[00:17:00–00:18:17]** p18 · §5.2 · `thm:categorical-1` · 注

> and one of you can say one of the difficulties in the subject is actually it's very kind of hard to get to IndCoh of locus by local means we can get to QCoh by local means and this is somehow one of the repeated issues um okay so yeah so I have these functors and then uh what do I do if I'm being uh uh very rigorous about everything so then um uh then I okay So I can take, if you give me an i-tuple of representations and a sheaf on x to the i, so now what I can do is I can map this, let's see, what do I want to call this? How about I'll call this the evaluation map, sort of some way of forming universal, like some evaluation bundles, maybe evaluation star. So I can sort of run this.

而你们中有人会说，这个主题的困难之一其实是，用局部的手段很难到达 locus 那边的 IndCoh〔?〕；用局部手段我们可以到达 QCoh，而这多多少少是反复出现的麻烦之一。嗯，好的，对，所以我有这些函子，然后呢，如果我要对一切都非常严谨的话，我该怎么办呢？然后嗯，然后我，好，所以我可以取——如果你给我一个 i-元组表示以及 X^i 上的一个层，那么现在我能做的是，我可以把这个映过去，让我看看，我想叫它什么？不如就叫它求值映射吧，某种构造通用——比如通用求值丛的方式，也许是 eval_*〔?〕。这样我就能把这个跑一遍。

**[00:18:17–00:19:03]** p18 · §5.2 · `thm:categorical-1` · 注

> This functor I many times. In fact, even here. It doesn't make a huge difference. Then what I can do, so this is sort of, again, forming like, I think of, like, I did nothing along this factor, which, again, was sort of encoding the measure that I integrate along. And then along this factor, I just form sort of the I-tuple of universal evaluation bundles.

这个函子我用了很多次。其实，甚至在这里也是。这没有太大差别。那么我能做的是，这又是，我想，比如，沿着这个因子我什么都没做，而这个因子又是用来编码我积分所沿的测度的。然后沿着这个因子，我只是构造出那个 I-元组的通用求值丛。

**[00:19:03–00:20:29]** p18 · §5.2 · `thm:categorical-1` · 注

> Now what I'll do is I'll tensor along the first factor to get down to just a single copy of QCoh of LS, G∨, tensor these sheaves on x to the i, tensor with these sheaves on x to the i, and then I'll do the identity, and here I'm going to pair these, so that means that I take sort of cohomology of x to the i with coefficients in the tensor product between these two sheaves. And that'll take me down to quasi-coherent to check. And so that's like, why did I do the tensoring? That was because I tensored all of these evaluation bundles together. So if you just sort of unwind the intuition, then you get the commutative diagrams out. Questions? Okay, so the first spectral problem is the following question. So does the action

现在我要做的是，沿着第一个因子做张量，降到只剩一份 QCoh(LS, G∨)，把这些 X^i 上的层张起来，和这些 X^i 上的层张起来，然后我做恒等，在这里我要把它们配对，也就是说我取 X^i 的上同调，系数取在这两个层的张量积里。这样就把我降到拟凝聚层〔?〕。那么，我为什么要做张量？那是因为我把所有这些求值丛都张在一起了。所以你只要把直观稍微展开一下，交换图表就出来了。有问题吗？好，那么第一个谱问题就是下面这个问题。那么，这个作用

**[00:20:36–00:21:40]** p18 · §5.2 · `thm:action-factors` · 定理

> of this Rep(G∨)_Ran on sheaves on Bun_G factor through an action of QCoh of LocSys_{G∨} in the various settings. I guess I should also say... Okay, I'll make a remark about this in just a moment. QCoh Great question. I'll come back to that in just a second. Yeah, yeah. It's a satisfying answer. Let's imagine for a moment that it's a well-posed question, which it actually is. That's what I'll say. So what's the intuition behind this? The intuition is sort of that...

这个 Rep(G∨)_Ran 在 Bun_G 上的层上的作用，在各种设定下，是否通过 QCoh(LocSys_{G∨}) 的一个作用来分解。我想我还应该说……好，我过一会儿会对这个作一个注记。QCoh——好问题。我马上就回到那个问题。对对。这是个令人满意的答案。我们暂且假设它是个提得好的问题，而它实际上确实是。这就是我要说的。那么这背后的直观是什么？直观大致是……

**[00:21:40–00:24:04]** p18 · §5.2 · `thm:action-factors` · 定理

> If you imagine trying to kind of diagonalize this action in some sense, that's like trying to diagonalize all of the Hecke operators in automorphic theory, and so this is saying that kind of any Hecke eigenvalue should really kind of come from a point of LS G∨, which is the sort of thing that the Linglands philosophy tells you. There's no eraser. Oh, here's one. Here's a better one. Okay, so first is a remark, which is that This loke spec is actually a quotient functor. In the Betti and de Rham worlds, it even admits a fully faithful adjoint. So the spectral problem is well posed. Okay, the hard part about it is that I find it difficult to express the proof without

如果你想象在某种意义下把这个作用对角化，那就像是把自守理论里所有的 Hecke 算子都对角化，所以这就是说，任何 Hecke 特征值其实都应该来自 LS_{G∨} 的一个点，而这正是 Langlands 哲学告诉你的那类事情。没有板擦。哦，这里有一个。这个更好。好，那么首先是一个注记，就是：这个 loke spec〔?〕其实是个商函子。在 Betti 和 de Rham 的世界里，它甚至承认一个全忠实伴随。所以谱问题是提得好的。好，难的部分在于，我发现很难不用

**[00:24:04–00:25:19]** p18 · §5.2 · `thm:action-factors` · 定理

> the language of chiral algebras. This is like the kind of thing that chiral algebras are very good at. It's quite explicit. Yeah, and you don't have to say it in terms of chiral algebras. I would not say that the proof is... easier. It's not that it's an especially sophisticated proof or something, but it's, I mean, you just, you can just sort of mimic certain constructions that were first done in the, you know, in the demodule setting, but it's, so it's to say, it's not that it's a super deep proof or something, right? There's no Langlands duality in this assertion. So, yeah.

手性代数的语言来表述。这差不多就是手性代数非常擅长的那类事情。它相当显式。对，而且你不必用手性代数来说。我不会说这个证明……更容易。并不是说它是个特别精巧的证明之类的，而是，我是说，你只要，你可以模仿某些最早在，你知道，在 D-模的设定里做过的构造，但是，所以说，并不是说它是个超级深刻的证明，对吧？这个断言里没有 Langlands 对偶。所以，对。

**[00:25:29–00:26:16]** p18 · §5.2 · `thm:loc-adjoint` · 注

> Explicit generators for this QCoh(LocSys) to check? Yeah, absolutely. You just take a bunch of representations. So fix the finite set I, fix a bunch of representations, then do this localisation procedure to sort of take your I-tuple of representations to this Xi-fun-loxis, tensor by some like least Xi-fun next to the I. And then you tensor by some constructable sheaf on x to the i, or some d-module maybe on x to the i, and then integrate out along the x to the i factor. Those will all be compact objects if the sheaf on x to the i you started with was compact. And so those give you compact generators that are reasonably explicit.

这个 QCoh(LocSys)〔?〕有显式的生成元吗？对，绝对有。你只要取一堆表示。所以固定有限集 I，固定一堆表示，然后做这个局部化过程，把你的 I-元组表示送到这个 X^I 与 LocSys 相关的那个东西〔?〕，再张上某个……靠近 X^I 的某个东西〔?〕。然后你再张上 X^i 上的某个可构造层，或者 X^i 上的某个 D-模，然后沿着 X^i 这个因子积掉。只要你先前的 X^i 上的层是紧的，这些就都是紧对象。于是它们就给你相当显式的紧生成元。

**[00:26:16–00:27:27]** p18 · §5.2 · `thm:loc-adjoint` · 注

> for this. Yeah, so the idea is that they're all obtained by sort of suitable integrations of these evaluation bundles. And you don't really need chiral algebras. I mean, everything that's coming up is like a commutative chiral algebra, so it's not really a deep problem. It's just like that's where it's in my brain. I do not... no offhand, a shorter proof that those objects generate than the proof that it's actually a quotient, I think. Other questions? How about the étale setting? In the étale setting, it's a quotient functor, but it's not, it doesn't have an adjoint. So sort of the best situation for a quotient functor is when it has a fully faithful left or right adjoint.

对这个而言，对，所以想法是，它们全都是通过对这些求值丛做适当的积分得到的。你其实并不需要手性代数。我是说，出现的一切都像是交换手性代数，所以这并不真的是个深刻的问题。只是在我脑子里它长在那儿。我不……没有现成的——我想，没有比“它实际上是个商”这个证明更短的、证明这些对象生成整个范畴的证明。还有别的问题吗？étale 设定怎么样？在 étale 设定里，它是个商函子，但它不是，它没有伴随。所以对商函子来说，最好的情形是它有一个全忠实的左伴随或右伴随。

**[00:27:27–00:28:28]** p18 · §5.2 · `thm:loc-adjoint` · 注

> but that's not always the case. It's related to the fact that, like, see if I, like, if I take the unit object in here, that's a compact object and it goes to O inside of this locus S-G check and O is compact for any kind of reasonable algebraic stack and characteristic zero, which I am, and on the other hand, This locus in the restricted world, I said it had some formal directions, and O is not compact on formal schemes. So it's this kind of thing. That's how you see the difference, I guess. Other questions? Okay, so now I want to state the answer to the spectral problem. So example one is the Dirham setting. So here, there's a theorem of...

但并非总是如此。这与下面这件事有关：比如，我看看，如果我取这里的单位对象，那是个紧对象，它映到这个 LocSys_G〔?〕里的 O，而 O 对任何合理一点的代数叠、特征零——我就是特征零——都是紧的；另一方面，这个 locus〔?〕在受限的世界里，我说过它有一些形式方向，而 O 在形式概形上不是紧的。所以就是这类事情。我想，你就是这样看出差别的。还有别的问题吗？好，那么现在我想陈述谱问题的答案。那么例一就是 de Rham 设定。那么这里，有一个……的定理

**[00:28:28–00:29:29]** p18 · §5.2 · `thm:action-factors` · 定理

> Drinfeld-Gaitsgory that says the answer is yes. So just the spectral problem is a yes or no question, the answer is yes. So Rep(G∨)_Ran action factors through an action of QCoh of LocSys_{G∨}^{dR}. This is kind of reciprocity for Hecke eigenvalues.

Drinfeld–Gaitsgory 的定理说答案是肯定的。就是说，谱问题是个是或否的问题，答案是是。那么 Rep(G∨)_Ran 的作用通过 QCoh(LocSys_{G∨}^{dR}) 的作用来分解。这算是 Hecke 特征值的互反律。

**[00:29:42–00:31:52]** p18 · §5.2 · `thm:action-factors` · 注

> Okay, so in examples two and three, there's a theorem which is due to Nadler-Yun in one direction, and then maybe this DGK-RRV, or maybe some parts of it are kind of a subset of, okay. But the theorem says that in the Betti–étale worlds, this Shv_Nilp(Bun_G), inside of Shv(Bun_G), is first of all stable under the Rep(G∨)_Ran action, and is is the maximal subcategory on which the spectral problem holds, on which X through QCoh of this LS G∨. So in other words, you can take this ref G∨ run, mapping to this QCoh LS G∨, you can take the kernel, that's some kind of ideal inside of here, and you can take the subcategory annihilated by that kernel, and that'll be exactly as she used Nilp.

好，那么在例二和例三里，有一个定理，一个方向归功于 Nadler–Yun，然后也许这个 DGK–RRV，或者其中有些部分算是它的子集，好。但这个定理说，在 Betti–étale 的世界里，这个 Shv_Nilp(Bun_G)，在 Shv(Bun_G) 里面，首先是：在 Rep(G∨)_Ran 作用下稳定，并且是谱问题成立的最大子范畴，也就是〔其作用〕通过 QCoh(LS_{G∨}) 分解成立的最大子范畴。换句话说，你可以取这个 Rep(G∨)_Ran，映到这个 QCoh(LS_{G∨})，你可以取核，那是这里面某种理想，然后你可以取被这个核零化的子范畴，而那恰好就是 Shv_Nilp。

**[00:31:52–00:32:42]** p18 · §5.2 · `rem:cohnilp` · 定义

> And so, you can take this as a definition. So, I said that I would give a better definition of this Shv_Nilp at some point, and for, like, many of the arguments in the theory, this is the most convenient description of Shv_Nilp. It's not always the case, it's great to have this useful, so to say, topological description of the category also, but...

于是，你可以把这个当作定义。那么，我说过某个时候我会给 Shv_Nilp 一个更好的定义，而对于这个理论里很多论证来说，这是 Shv_Nilp 最方便的描述。并不总是这样，能有这个有用的、可以说是范畴的拓扑描述也很好，但是……

**[00:32:42–00:33:11]** p18 · §5.2 · `rem:cohnilp` · 定义

> Well, not everyone likes singular support, and then this is telling you which category I'm actually talking about. But the proof that using the singular support condition that she's NILP is invariant under the red check run, that's supposedly not so hard, is it? Not so hard, yeah. You just kind of have to... Compatibility of Hecke operator and singular support. Yeah, yeah, right. That's one of those things.

好吧，不是每个人都喜欢奇异支撑，而这就告诉你我实际上在讲哪个范畴。但那个证明——用奇异支撑这个条件，说明 Shv_Nilp 在〔?〕下不变——据说并不太难，对吧？不太难，对。你基本上只需要……Hecke 算子与奇异支撑的相容性。对，对，没错。就是那类事情之一。

**[00:33:11–00:34:11]** p18 · §5.2 · `rem:cohnilp` · 定义

> I just wrote this not because it's like the essence, but just kind of so that what follows makes sense. But you can think of that as, there's sort of three statements here, really, if you unwind what's really going on. And one of them is the statement you just made. Another one is that if you start with something in sheaves Nilp, as defined by singular support, and you apply this Hecke functor to go to Bun_G times X, then you get something which is built from sheaves on Bun_G times local systems on X, like box products. And so that's basically what Nadler and Yun prove, and what's proved here is essentially the converse, that if you have that property under the Hecke functor, then you actually were in...

我写这个不是因为它是本质性的东西，只是为了让后面的内容讲得通。但你可以把它看成：如果你把真正在发生的事情展开，这里其实有三个陈述。其中一个是刚才你提到的那个陈述。另一个是，如果你从 Shv_Nilp 里的东西出发（用奇异支撑来定义），然后作用这个 Hecke 函子，去到 Bun_G × X，那么你得到的东西是由 Bun_G 上的层与 X 上的局部系统搭起来的，像盒积那样。所以这基本上就是 Nadler 和 Yun 证明的东西，而这里证明的实质上是逆命题：如果你在 Hecke 函子下具有那个性质，那么你实际上就在……

**[00:34:11–00:34:41]** p18 · §5.2 · `rem:cohnilp` · 注

> Shv_Nilp. And so, yeah. And maybe let me comment that also when I'm in the étale setting, it's just occurring to me, my p is sufficiently large. It's a very small bound on what p actually is. Like, for GLN, p is bigger than n most of the time, but... Okay. Is that bound exclusive? Yes. But why is the bound there? The bound is there because...

Shv_Nilp 里。那么，对。也许让我说一句：当我在 étale 情形下时——我刚想到——我的 p 是足够大的。就 p 到底是什么而言，这是一个非常小的界。比如对 GL_N，大多数时候 p 大于 n，但是……好。那个界是排他的吗？是的。但为什么要有这个界？这个界在那里是因为……

**[00:34:41–00:35:48]** p18 · §5.2 · 题外

> Like, I think that, for example, for SL2 in... Okay, I hope no one comes after me. But I think for SL2 in characteristic 2, it's not known that the nilpotent cone is, like, Lagrangian. It's like... I think it's... Yeah. This kind of thing. Nilpotent elements are really badly behaved in very small characteristics. In the Lie algebra, but also in T-star Bun_G. That's the one that I don't know if it has the right dimension, if I ever knew. Even the dimension bound is not known. Even the dimension bound of the... It's just that I didn't prepare it for the talk.

比如，我认为，举例来说，对 SL_2 在……好，我希望没人来找我麻烦。但我认为对特征 2 的 SL_2，人们不知道幂零锥是不是 Lagrangian。就像……我认为它……对。这类事情。幂零元在非常小的特征下表现得很糟。在李代数里如此，在 T-star Bun_G 里也如此。就是那个东西，我不知道它的维数对不对，如果我曾经知道过的话。连维数界都不知道。连……的维数界都不知道。只是我没为这次报告准备这些。

**[00:35:50–00:36:24]** p18 · §5.2 · 题外

> I don't, it's not literally known to me at this moment, yeah, even the dimension bound. It's probably known to science, but it's just... There's a paper by Faltings where he thinks about sort of very small primes in exactly this context, and I don't remember if... I think he might, for example, for SL2, say that for P at least 3, it definitely has the right dimension.

我不，此时此刻这并不字面意义上为我所知，对，连维数界也是。科学上大概是知道的，只是……有一篇 Faltings 的文章，他在其中考虑的正是这个语境下非常小的素数，我不记得是不是……我想他也许，比如对 SL_2，会说当 p 至少为 3 时，它肯定有正确的维数。

**[00:36:24–00:38:06]** p18 · §5.2 · 题外

> My memory is he doesn't answer the question in that paper, but... Yeah. Other questions? I'm not saying that, I'm not saying that, yeah. And I'm also not, yeah. The proof works in the setting it works in, it's just that there's, like, the first thing that falls apart is that nilpotent Cohen is not as well-behaved. Okay, so... Okay, so this is some sort of characterization, and let me sort of say, actually, moreover, in the DRAM setting, this category of D-modules with nilpotent singular support on bun G is the maximal subcategory on which this QCoh of LS G∨ DRAM

我的记忆是，他在那篇文章里并没有回答这个问题，但是……对。还有别的问题吗？我不是说那个，我不是说那个，对。我也不是，对。这个证明在它能成立的设定里成立，只是有——比如，最先垮掉的就是幂零锥不再那么规整。好，那么……好，所以这是某种刻画，而且让我说，实际上，更进一步，在 de Rham 情形下，Bun_G 上带幂零奇异支撑的 D-模这个范畴，是极大子范畴，使得 LS_{G∨} 的 de Rham 的这个 QCoh

**[00:38:07–00:39:42]** p18 · §5.2 · `rem:cohnilp` · 构造

> acts through this QCoh of locus of G∨ restricted. And so this has funny consequences. So for example, I want to claim the following. A corollary is the following. So the category of D modules on bun G is generated by the following categories. take D modules with nilpotent singular support. So again, this is a category that allows all non-holonomic D modules. This nilpotent cone is, again, some Lagrangian, as we're discussing. It's some Lagrangian. So these are all holonomic. In fact, they have regular singularities and things. I'm going to take Bun_G. But then I'm going to write K prime for all.

通过这个 QCoh——G∨ 的 locus 的限制——来作用。所以这有一些有趣的推论。比如，我想断言下面这件事。一个推论是这样的。Bun_G 上的 D-模范畴由下面这些范畴生成。取带幂零奇异支撑的 D-模。再说一次，这是一个容许所有非 holonomic D-模的范畴。这个幂零锥同样是某个 Lagrangian，正如我们正在讨论的。它是某个 Lagrangian。所以这些都是 holonomic 的。事实上，它们有正则奇点之类的性质。我要取 Bun_G。但然后我要把 K′ 取遍所有

**[00:39:42–00:40:19]** p18 · §5.2 · `rem:cohnilp` · 构造

> field extensions, K' over K, so maybe transcendental. Are you going to explain how this statement makes sense? How it parses? Yeah. Well, okay, first, how it parses. What's a D-module? It's something like a module over the Weyl algebra. So if you have a module over the Weyl algebra for C, you can restrict it to a module for the Weyl algebra over Q. So there is a restriction functor.

域扩张，K′ 在 K 之上，所以也许是超越的。你打算解释这个陈述怎么有意义吗？它怎么解析？对。好吧，好，首先，怎么解析。什么是 D-模？它差不多就是 Weyl 代数上的模。所以如果你有一个 C 上 Weyl 代数的模，你可以把它限制成 Q 上 Weyl 代数的模。所以存在一个限制函子。

**[00:40:19–00:41:30]** p18 · §5.2 · `rem:cohnilp` · 构造

> from D modules on bun G K prime to D modules on bun G. Does it make sense? Yeah. So for any Y over this field K and any K prime over K, so if I take this category of D modules on a Y base change to K prime, this is going to be the same thing as taking the category of vector spaces over K prime. tensor over vector spaces on K with D modules on Y. This is just a fancy way of saying, like, take basically the category of D modules on Y. This is enriched over K vector spaces. Now just start tensoring those HOMs up to K prime to force it to be enriched over K prime vector spaces instead. So this is some kind of tautology, like I was just saying about the Weyl algebra. And so then there's, you know, kind of functors of tensoring up.

从 Bun_G 在 K′ 上的 D-模到 Bun_G 上的 D-模。这有意义吗？对。所以对任何这个域 K 上的 Y，以及任何 K′ 在 K 之上，那么如果我取 Y 基变换到 K′ 上的 D-模范畴，这将等同于取 K′ 上的向量空间范畴，与 Y 上的 D-模在 K 的向量空间范畴上作张量。这只是用一种花哨的方式说，基本上就是取 Y 上的 D-模范畴。它在 K 向量空间上是富化的。现在把这些 Hom 都张量到 K′ 上，强行让它改为在 K′ 向量空间上富化。所以这有点像是同义反复，就像我刚才关于 Weyl 代数说的那样。然后就有，你知道的，那种张量上去的函子。

**[00:41:31–00:42:09]** p18 · §5.2 · `thm:categorical-1` · 注

> and forgetting, which in this business we call oblivion, after Dennis. And so what I'm saying now, but let me just say that this obliv does not at all preserve things like holonomicity. In fact, if you've looked at D-module theory before, then one of the first things you learn is this B-function lemma, and this is part of the mechanism of the proof of the B-function lemma, actually.

以及遗忘，在这个行当里我们按 Dennis 的叫法称之为 oblivion。那么我现在说的是，但让我只说一句：这个 obliv 完全不保持 holonomic 性之类的东西。事实上，如果你以前看过 D-模理论，你最早学到的东西之一就是 B-函数引理，而这实际上是 B-函数引理证明机制的一部分。

**[00:42:09–00:43:22]** p18 · §5.2 · `thm:categorical-1` · 注

> You go to this transcendental extension of your ground field and play some games up there that kind of don't make sense downstairs because of exactly this sort of thing. Yeah? If you took a smooth variety, would you have a similar statement about D-modules on that variety, but where instead of, of course you don't have nilp, but you could say holonomic or something? Let me think for a second. So, I don't...

你走到基域的超越扩张上去，在那儿玩一些把戏，而这些把戏在下面是不成立的，原因正是这类事情。对吧？如果你取一个光滑代数簇，关于那个簇上的 D-模，你会有类似的陈述吗？只不过那里没有幂零，当然，但你可以说 holonomic 之类的？让我想一下。那么，我不……

**[00:43:22–00:44:30]** p18 · §5.2 · `thm:categorical-1` · 注

> personally know that statement so like d modules on GM it's okay and you can take these guys but I know that for funny reasons I think for like is it easy to see how to get like d exits yeah it's probably true by reduction to the case of GM it's not easy to see how to get dx itself yep um uh uh yeah So here's the proof. So this QCoh of locus G∨-de Rham, you can see is some sort of general thing with Cousin complexes. It's generated by skyscraper sheaves at points, but maybe, let's say, at field value points.

个人并不知道那个陈述，所以像是 G_m 上的 D-模，好吧，而且你可以取这些东西，但我知道由于一些有趣的原因，我觉得像是——容易看出怎么得到像 D_X〔?〕那样的东西吗？——对，大概通过归约到 G_m 的情形是真的；但不容易看出怎么得到 D_X 本身。对，嗯，呃，呃，对。那么下面是证明。所以这个 QCoh，即 G∨-de Rham 的 locus 的 QCoh，你可以看出它是某种带 Cousin 复形的一般东西。它由点上的摩天楼层生成，不过也许是，比如说，域值点上的摩天楼层。

**[00:44:34–00:46:15]** p18 · §5.2 · `thm:categorical-1` · 注

> but allowing possibly transcendental extensions like the delta sheaf at the skyscraper sheaf at the generic point I count as one such thing so say I have a local system sigma let's suppose that I take this as a K' point so I take the corresponding skyscraper sheaf let me call it delta sigma and then I act on Well, let me give a definition. So I write P-sigma for the Hecke operator. Well, I do this in all settings, which is the action of the skyscraper sheave. So because this category is generated by skyscraper sheaves, D-mod of Bun_G is generated by the images of all P-sigmas.

但允许可能是超越的扩张，比如 δ 层——一般点处的摩天楼层——我算作这样一种东西。那么假设我有一个局部系统 σ，假定我把它当作一个 K′ 点，那么我取相应的摩天楼层，我把它叫做 δ_σ，然后我作用……嗯，让我给个定义。我把 P_σ 记作 Hecke 算子——嗯，我在所有设定里都这么做——它就是那个摩天楼层的作用。所以因为这个范畴由摩天楼层生成，Bun_G 上的 D-模由所有 P_σ 的像生成。

**[00:46:16–00:47:31]** p18 · §5.2 · `thm:categorical-1` · 注

> By design, it was really happening over this K prime. So this is my P sigma. This is my D modules on fun G over this K prime. So, nope, the forgetful functor. This is the lift. And moreover, by design, it maps. into Hecke eigensheaves for sigma. I didn't exactly say what Hecke eigensheaves are, but let me know. Okay, well, let me say it this way. Now, the point is that sigma is a point of the Slokes-Sisch-Czech restricted of x over k prime, but it's not a point necessarily inside of the Slokes-Sisch-Czech restricted.

按设计，它真的是在这个 K′ 上发生的。所以这是我的 P_σ。这是我在这个 K′ 上 Bun_G 的 D-模。所以，不——遗忘函子。这是提升。而且，按设计，它映到 σ 的 Hecke 特征层里。我并没有确切说 Hecke 特征层是什么，但让我现在说。好吧，那么让我这样说。现在，关键是 σ 是 X 在 k′ 上的 LocSys〔?〕限制中的一个点，但它未必是 LocSys 限制内部的一个点。

**[00:47:31–00:48:56]** p18 · §5.2 · `thm:categorical-1` · 注

> of X. So it's, again, this sigma, again, think of it as what it is. Let's say the group is GLN. It's just a vector bundle with connection on X, but defined over K prime. And that's exactly the kind of thing that gives you a point of this locus G∨ restricted. But then when I restrict that vector bundle with connection, I might get some huge non-holonomic kind of thing on X. And so it doesn't It just, it doesn't count here. And so, then I'm saying that actually, sort of like by that theorem, it's going to factor through this D-mod-Nilp. No, unfortunately these guys are not at all compact. So it's sort of like, like if you just think this, the kind of thing I'm doing here is taking like the skyscraper sheaf at the generic point, which isn't a compact object, and quasi-colo exists, so no reason to think it.

在 X 上。所以这又是这个 sigma，再把它当成它本来的东西来看。比方说群是 GLN。那它就是 X 上带联络的向量丛，只不过定义在 K′ 上。而这恰恰就是能给你这个 locus G∨ 的受限版本中一个点的那类东西。但接下来，当我把这个带联络的向量丛限制过来，我可能得到 X 上某种巨大的非完整（non-holonomic）类型的东西。所以它不……它只是，它在这里不算数。于是我就是在说，实际上按那个定理，它会穿过这个 D-mod-Nilp 分解。不，不幸的是这些东西根本不是紧的。所以就像，如果你就这么想，我在这里做的事就是取通用点处的摩天大楼层，而那不是紧对象，而 quasi-colo〔?〕存在，所以没理由认为它。

**[00:48:56–00:50:06]** p18 · §5.2 · `thm:categorical-1` · 注

> yeah yeah sad um yeah so it's a sort of bizarre procedure a little bit um let me just uh make a couple remarks here so um uh uh so the same works in the Betti setting so namely um sheaves nilp all so you allow these uh uh um so let me emphasize for a second, I'll deal with E coefficients, so I allow infinite rank local systems with nilpotent singular support, not, I mean, I allow weakly constructible sheaves with nilpotent singular support, and this is generated by sheaves nilp, not weakly constructible, but honestly constructible on bun G, but I allow E prime, and this is for all E primes over E.

对，对，唉，嗯，对，所以这算是个有点古怪的程序，嗯，让我在这里，呃，说几句备注。那么，嗯，呃，同样的东西在 Betti 框架下也成立，也就是说，嗯，sheaves nilp 全部……所以你允许这些，呃，呃，让我强调一下，我要处理 E 系数，所以我允许带有幂零奇异支撑的无限秩局部系统，不，我是说，我允许带有幂零奇异支撑的弱可构造层，而这是由 sheaves nilp 生成的——不是弱可构造，而是老实说在 Bun_G 上可构造的——但我允许 E′，而且这对 E 上所有的 E′ 都成立。

**[00:50:08–00:51:03]** p18 · §5.2 · `rem:proof` · 注

> with, again, the same property that if you start with, let's say, just in topology, if you have a local system of E prime vector spaces, maybe it's a finite rank local system, but then you consider it as a local system of E vector spaces, it doesn't have to stay constructible. It may just be weakly constructible. So the philosophy here is that if you're working over a field of characteristic zero, then you have...

同样具有这样的性质：如果你从……比方说，就拓扑而言，如果你有一个 E′ 向量空间的局部系统，也许它是有限秩局部系统，但接着你把它看成 E 向量空间的局部系统，它不必保持可构造。它可能只是弱可构造的。所以这里的哲学是：如果你在特征零的域上工作，那么你就有……

**[00:51:04–00:51:38]** p18 · §5.2 · `rem:proof` · 注

> the equivalence principle that this de Rham geometric Langlands conjecture is sort of roughly as hard as this restricted geometric Langlands conjecture which is just as hard as this Betti geometric Langlands conjecture. So this is sort of

这个等价原理：de Rham 几何 Langlands 猜想大致上和这个受限几何 Langlands 猜想一样难，而后者又和这个 Betti 几何 Langlands 猜想一样难。所以这算是……

**[00:51:43–00:52:13]** p18 · §5.2 · `rem:proof` · 注

> I'm extrapolating a little bit more than what I said here. Here I formulated some precise statement, but actually you can sort of apply this sort of logic to really extract this kind of thing. So the idea is that you can really kind of just, if your goal is to understand this category of D modules on Bun_G, it's really enough to understand D modules Nilp, Bun_G, K' for every K'. For example, in the context of the geometric Langlands conjecture.

我在这里外推得比刚才说的多了一点。这里我陈述了某个精确的命题，但实际上你可以把这种逻辑用起来，真正把这类东西提取出来。所以想法是，你其实可以就……如果你的目标是理解 Bun_G 上 D-模这个范畴，那么真正只要理解对每个 K′ 的 D modules Nilp, Bun_G, K′ 就够了。例如，在几何 Langlands 猜想的语境里。

**[00:52:13–00:53:25]** p18 · §5.2 · `rem:proof` · 注

> And so this is one of the, yeah, so it's sort of like if you're, if there are like three elevators for the three kinds of geometric Langlands, then you don't know which one you're in or something. And I want to point out that, you know, yesterday we were talking about kind of these strange objects that come up in the de Rham world or in the Betti world. And one perspective a person could have on the subject is that, Those strange objects, you don't necessarily need to take them as essential in this object. You can view them as coming just by restriction of scalars from this restricted geometric Langlands conjecture. What's the question? So, okay, so I'm... With this...

所以这是其中一个，对，所以这就像是，如果你——如果这三种几何 Langlands 各有一部电梯，那你就不知道自己身处哪一部里面，之类的。我想指出，你知道，昨天我们谈到了在 de Rham 世界或 Betti 世界里冒出来的这些奇怪对象。而一个人对这个主题可以有的一种视角是：那些奇怪对象，你不一定非要把它们当成这个对象里的本质部分。你可以把它们看作只是从受限几何 Langlands 猜想做标量限制而来的。问题是什么？那么，好，所以我……带着这个……

**[00:53:25–00:53:55]** p18 · §5.2 · `rem:proof` · 注

> What this means to me, okay, it's not a precise mathematical statement, but what it means to me, it turns into a precise mathematical statement, which is that if you know, with a certain level of knowledge, any one of these three conjectures, then you know the other two. Ah, okay. So for example, if you, yeah. So like, a priori, this de Rham world and this Betti world feel like very different stories, but actually you can...

这对我意味着什么——好，这不是一个精确的数学命题，但它对我的含义会变成一个精确的数学命题，那就是：如果你以某种程度的知识掌握这三个猜想中的任意一个，那你就掌握另外两个。啊，好。所以比方说，如果你，对。所以就像，先验地看，这个 de Rham 世界和这个 Betti 世界感觉像是非常不同的故事，但实际上你可以……

**[00:53:55–00:54:29]** p18 · §5.2 · `rem:proof` · 注

> you can sort of pass through this intermediary which talks to both of them and it's just so this is about infinite rank local systems this is sort of about finite rank local systems this is about possibly non-holonomic d-modules and in fact you can sort of reduce the non-holonomic guys to these finite rank local systems which you can also stick into this world and this world these infinite rank guys you can reduce to finite rank guys over extension fields yeah so yeah just by this simple procedure that kind of

你可以穿过这个中间物，它同时与两边对话，而它就是……所以这个讲的是无限秩局部系统，这个讲的是有限秩局部系统，这个讲的是可能非完整的 D-模；而事实上你可以把那些非完整的东西归约到这些有限秩局部系统，而后者你也可以塞进这个世界；而这个世界里这些无限秩的东西，你可以归约到扩域上的有限秩东西。对，所以对，就靠这个简单的程序，那种……

**[00:54:29–00:56:04]** p18 · §5.2 · `rem:proof` · 注

> the generic point or any k-prime point is really a closed point over when you base change. It's this kind of mechanism. Other questions? Okay. How does the étale relate to this? So the étale relates to it because... Okay. So étale in characteristic zero... Yeah, it's also... like so I guess I'm being like a little bit sloppy here so when I say this restricted thing I guess I want to say when I talk about restricted I I'm sort of dealing with some notion of constructible sheaves or something right so this restricted de Rham geometric Langlands conjecture may be a better way to say this is that this is somehow equal in the special case when K is equal to C and I guess my coefficient field is also equal to C to this

通用点，或者任何 k′ 点，在你作基变换之后，其实都是闭点。就是这种机制。其他问题？好。étale 怎么和这个联系起来？étale 和它联系是因为……好。那么特征零下的 étale……对，它也是……就像，我猜我在这里说得有点马虎，所以当我说这个受限的东西时，我猜我想说的是，当我谈受限时，我大致是在处理某种可构造层的概念，对吧。所以这个受限的 de Rham 几何 Langlands 猜想，也许更好的说法是：在 K 等于 C、并且我猜我的系数域也等于 C 的特殊情形下，它在某种意义上等于这个

**[00:56:04–00:56:44]** p18 · §5.2 · `rem:proof` · 注

> restricted Betti conjecture, which then is sort of equivalent to this big Betti geometric Langlands conjecture. And in some sense, you can sort of think that the étale-restricted geometric Langlands conjecture is contained inside the fewer. So, a few. Because there's strictly fewer étale local systems than Betti local systems. So, it reduces to that.

受限 Betti 猜想，而后者又大致等价于这个大的 Betti 几何 Langlands 猜想。而在某种意义上，你大致可以认为 étale 受限几何 Langlands 猜想包含在较少的那一类〔?〕里面。所以，就是较少的那个〔?〕。因为 étale 局部系统严格地比 Betti 局部系统少。所以，它就归约到那个。

**[00:56:45–00:58:17]** p18 · §5.2 · `rem:proof` · 注

> in that case. All of that needs a little bit of checking and explanation that's slightly beyond the level of what we've said so far, but that's the message. Okay, other questions? So I need to say one sort of brief word about Whittaker coefficients. Let me be in the de Rham setting. Okay, so the statement is that there exists a certain, okay, it's a construction of a certain functor, which I call coef, from these sheaves on Bun_G to the category of vector spaces. And what you should think is that this is the analogue of sending, it's the analogue of the map from sort of modular forms.

在那种情形下。所有这些都需要一点检查和解释，略微超出我们迄今所说的水平，但这就是要点。好，其他问题？那么我需要就 Whittaker 系数简短说一句。让我处在 de Rham 框架里。好，所以命题是：存在某个——好，这是某个函子的构造，我把它叫作 coef，从 Bun_G 上的这些层到向量空间的范畴。而你应该把它想成是这样一个映射的类比：从某种模形式……


## §5.1 Whittaker 系数

**[00:58:18–00:59:49]** p16 · §5.1 · `def:whittaker0` · 定义

> holomorphic modular forms. To C, sending some f, which is maybe a sum of a n q to the n, I'm just going to send it to its first Fourier coefficient, which itself is some kind of integral of f of tau e to the minus 2 pi i tau from 0 to 1. That seems right. So that's just to say, you take the function and you integrate it against some exponential. So in the geometric setup, if this is the upper half plane, I'm just integrating my function against the exponential character from here to here. So in the geometric setup, what I do is the following.

全纯模形式。到 C，把某个 f——也许是 ∑ a_n q^n 这样的和——我就把它送到它的第一个 Fourier 系数，而它本身是某种积分：∫_0^1 f(τ) e^{-2πiτ} dτ。这看起来对。所以这只是说，你取这个函数，然后拿它对着某个指数做积分。所以在几何设定里，如果这是上半平面，我就是把我的函数对着指数特征从这儿到这儿积分。那么在几何设定里，我要做的是下面这些。

**[00:59:50–01:00:27]** p16 · §5.1 · `def:whittaker0` · 定义

> Okay, so I form Bun_G. So this is kind of the analogue of the upper half plane in this picture. And then I form... BUNN, and there's going to be a slight twist that comes up in the BUNN. Let me call this map PN. And then there's going to be a character, sort of exponential character, here. And this BUNN, like, I guess one thing you can sort of...

好，那么我构造 Bun_G。所以在这个图景里，这大致就是上半平面的类比物。然后我构造……Bun_N，而在 Bun_N 里会出现一点小的扭转。我把这个映射叫作 P_N。然后这里会有一个特征，某种指数特征。而这个 Bun_N，就像，我猜你可以……

**[01:00:27–01:01:26]** p16 · §5.1 · `def:whittaker0` · 定义

> If n is GA, then sort of in the comparison with modular forms or something, then the adelic quotient here is something like R mod Z. So that's sort of our circle that we're integrating along, just for what it's worth. It's not essential knowledge, I'm just sort of mumbling things to myself. So what I'm going to do is then I'm going to take this Whittaker coefficient of a sheaf F, and this is going to be the cohomology of the spun-in omega with coefficients in this pullback of F tensor by the pullback of the exponential that's going to be a formula but then I have to explain the meaning but the idea is that here I'm sort of integrating this is sort of my analogue of the circle this is my analogue of the exponential character and this is sort of just restricting my function to the circle so to say

如果 N 是 G_a，那么在与模形式等等的对照里，这里的阿代尔商大致就是 R/Z。所以那大致就是我们积分所沿的那个圆，随便说说而已。这不是什么必要的知识，我只是在对自己嘟囔。那么我要做的是：取一个层 F 的这个 Whittaker 系数，而这将是 Bun_N^Ω 的上同调，系数取在这个 F 的拉回与指数的拉回张量起来的东西里——这会是一个公式，但接着我得解释它的含义——但想法是，我在这里做的是某种积分，这个是我的圆的类比物，这个是我的指数特征的类比物，而这个就只是把我的函数限制到圆上，可以这么说。

**[01:01:27–01:02:32]** p16 · §5.1 · `def:whittaker0` · 定义

> And so, what's the setup? So, okay, so let me tell you what the various symbols are. So this bun N with no twist, you can think of it as a B bundle whose induced T bundle is trivial. I guess maybe I should say at some point that N, this is a Borel. and this is the, it's radical, unipotent radical, and t is b mod n. And then this bond n omega, it's basically the same thing, but you realize that you're supposed to include a twist, which is by ρ∨ of omega. So here, ρ∨ is,

那么，设定是什么？好，那么让我告诉你们这些符号都是什么。这个没带 twist 的 Bun_N，你可以把它想成一个 B 丛，它诱导出的 T 丛是平凡的。我想也许我该在某个时候说明一下，N，这是一个 Borel；而这个是它的根，单幂根；而 t 是 b mod n。然后这个 Bun_N^Ω，基本上是一回事，但你要意识到这里应该带一个 twist，也就是用 ρ∨(ω) 来 twist。所以这里，ρ∨ 是，

**[01:02:33–01:03:49]** p16 · §5.1 · `def:whittaker0` · 定义

> 2ρ∨ is the map from GM into T-check which corresponds to the sum of the positive co-roots and then ρ∨ of omega by definition means 2ρ∨ of the square root of omega where one of the secrets is that because omega has even degree I'm allowed to choose a square root of it and I secretly chose one before the discussion started. So as an example, if G is SL2, then this bun-n omega is, well, bun-n will be the set of extensions, the stack of extensions like this, and bun-n omega is going to be the stack of extensions like this, and this is sort of

2ρ∨ 是从 G_m 到 T^∨ 的映射，它对应正余根之和；而 ρ∨(ω) 按定义指的是 2ρ∨(√ω)，这里的一个秘密是：因为 ω 的次数是偶数，我允许自己选它的一个平方根，而我在讨论开始之前就偷偷选好了一个。所以举个例子，如果 G 是 SL_2，那么这个 Bun_N^Ω 是——嗯，Bun_N 会是扩张的集合，这类扩张的叠，而 Bun_N^Ω 会是这类扩张的叠，而这差不多

**[01:03:49–01:05:14]** p16 · §5.1 · `def:whittaker0` · 定义

> isomorphic to you want to say H1 with coefficients in omega 1 but it's kind of that I take this this complex so normally if I have a let's say finite dimensional vector space I can turn it into a scheme in some very simple way and if you have a complex in degrees minus 1 and 0 you can think of it as a stack and so I'm just going to do that and this is the same stack and now let me tell you what the character is in this case so the character psi is going to map to H1 because the complex maps to its top cohomology and this is equal to A1 by Serre duality so in general each simple root which is known as the Dynkin diagram gives rise to a map from N to GA and therefore to a map

同构于你会想说的 H^1，系数在 Ω^1 中；但事情有点像是，我取这个复形——所以通常，如果我有一个，比如说有限维向量空间，我可以用某种非常简单的方式把它变成一个概形；而如果你有一个位于 -1 次和 0 次的复形，你可以把它想成一个叠。所以我就这么做，这就是同一个叠。现在让我告诉你们在这个情形下特征标是什么。所以特征标 ψ 会映射到 H^1，因为这个复形映射到它的最高上同调，而这按 Serre 对偶等于 A^1。所以一般地，每个单根——也就是在 Dynkin 图上标出的那些——给出一个从 N 到 G_a 的映射，从而给出一个映射

**[01:05:14–01:06:16]** p16 · §5.1 · `def:whittaker0` · 定义

> from this bun N with the omega twist to actually bun GA with some twist, and if you think what this twist is, it's going to be sort of, what should I say, it's like this kind of, I do like alpha I composed with ρ∨ applied to omega, which is exactly this bun GA omega, which is the same R gamma, omega 1 with the shift by 1, which then has this character, psi i down to a1, maybe let me call this psi i, and then psi is equal to the sum of the psi i's, where I sum over all of the simple roots. So this is the standard kind of construction called the Whittaker construction, and

从这个带 ω twist 的 Bun_N，到实际上带某个 twist 的 Bun_{G_a}；而如果你想一想这个 twist 是什么，它会是，该怎么说呢，像是这种，我确实喜欢 α_i 与 ρ∨ 复合再作用到 ω 上，那正好就是这个 Bun_{G_a}^Ω，也就是同样的 RΓ(X, Ω^1) 再平移 1，然后它带有这个特征标，ψ_i 打到 A^1，也许我该把这个叫作 ψ_i；然后 ψ 等于这些 ψ_i 的和，其中我对所有单根求和。所以这就是标准的那种构造，叫做 Whittaker 构造，而

**[01:06:17–01:07:21]** p16 · §5.1 · `def:whittaker0` · 定义

> if you've looked at reductive groups a lot you've surely seen this many times and if you haven't then it looks a little bit strange but it's basically this is what people say is kind of the right analog of a Fourier theory for non-abelian groups a Fourier coefficients is in the case of GA you can sort of convince yourself that this is like the right right notion of like first Fourier coefficient and in a and in general what people say is that you should sort of take this maximally non-degenerate thing okay and then most of the formula up there is explained so I guess this this PN is sort of clear so there's a there's a always a vector bundle in the middle of the extension that's my SL2 bundle or said a little bit better this bun and omega maps to bun B which maps to bun G

如果你经常看约化群，你肯定见过这个很多次；如果你没看过，那它看起来就有点奇怪。但这基本上就是人们说的、非交换群的一种 Fourier 理论的正确类比——Fourier 系数就是——在 G_a 的情形，你多少能说服自己，这就是正确的那种东西，像是第一个 Fourier 系数；而一般地，人们说的是，你应该取这个极大非退化的东西，好，然后上面那个公式的大部分就都解释清楚了。所以我猜这个 P_N 算是清楚的，所以中间总有一个向量丛，在扩张的中间，那就是我的 SL_2 丛；或者说得更好一点，Bun_N^Ω 映射到 Bun_B，Bun_B 映射到 Bun_G。

**[01:07:22–01:07:57]** p16 · §5.1 · `def:whittaker0` · 定义

> And then this guy exp is the following D-module, so it's O on A1, and then I give it the connection, which is D minus DT, and this is the algebraic differential equation, prime equals F. So if you think about D-modules as algebraic differential equations, this is the equation for the exponential function, which requires anything analytic in order to say.

然后这个 exp 是如下的 D-模：它是 A^1 上的 O，然后我给它配上联络，就是 d − dT；这就是那个代数微分方程，f′ = f。所以如果你把 D-模想成代数微分方程，这就是指数函数的方程，而要谈论它，就需要某种解析的东西才行。

**[01:07:58–01:08:42]** p16 · §5.1 · `def:whittaker0` · 定义

> Okay, so that's a construction. Questions about it? So it has a micro-local, I remember last year you talked about another way to define this. Yes, in the sheaves and nilp world. Yeah, it has a, yeah, it's some kind of micro-stock. Yeah, there's a lot that's fun to say about it, and I sort of gave that talk here in Paris, so I think I'm not going to, I thought about whether to do it again.

好，那是一个构造。关于它有问题吗？那么它有一个微局部的——我记得去年你讲过另一种定义它的方法。对，是在 Shv_Nilp 的世界里。对，它有一个，对，它是某种微茎。对，关于它有很多好玩的东西可说，我其实在巴黎这里讲过那个报告，所以我想我就不讲了，我想过要不要再讲一遍。

**[01:08:43–01:10:04]** p16 · §5.1 · `def:whittaker0` · 定义

> Okay, and so let me just kind of comment that in the Betti and étale worlds, you can also make sense of this. So basically the way it'll work is that you'll take this bun and omega, then I'll quotient by some kind of GM which is acting, essentially through ρ∨. This now maps to bun G, and this now maps to A1, my GM, and so What I'm going to do is I'll do pull and then push to this A1 mod GM and then I take hum from J lower shriek of the constant sheaf on sort of GM mod GM on the point.

好，那么我就稍微评论一下：在 Betti 和 étale 的世界里，你也可以理解这个。所以基本上运作方式会是，你取这个 Bun_N^Ω，然后我对某个 G_m 取商，它本质上通过 ρ∨ 作用。这个现在映射到 Bun_G，而这个现在映射到 A^1，我的 G_m；所以我要做的是先拉回、再推到 A^1/G_m 上，然后我取〔?〕j 的下叹号（j_!），作用在常值层上，差不多就是 G_m/G_m 在点上的常值层。

**[01:10:07–01:12:14]** p16 · §5.1 · 题外

> It's a very fair question. Maybe it's not appropriate for the level of the lecture. No, no, no, no, it's just, it's just, it's completely appropriate. I just, let me sort it out again and get back to you. I've been confused about this before, but also there's a bigger issue, which is that it's like this. And so this is sometimes called the Kirillov model for for Whittaker coefficients. So it's a way of getting around the non-existence of the exponential sheaf in general. OK. OK, so the role of this Whittaker coefficient, OK, so one of the basic expectations in the subject is that, for example, in any setting,

这是个非常公道的问题。也许它不适合这个讲座的水平。不不不不，它就是，它就是，它完全合适。我只是，让我再理一理，然后回复你。我以前在这个问题上也困惑过，但还有一个更大的问题，就是它是这样的。所以这个有时被称为 Whittaker 系数的 Kirillov 模型。所以这是一种绕开指数层一般而言不存在这件事的办法。好。好，那么这个 Whittaker 系数的作用，好，这个学科里的一个基本预期是，比如说，在任何设定下，

**[01:12:14–01:12:51]** p16 · §5.1 · `def:normalized` · 定义

> When you do the sheaves, maybe with some decorations on Bun_G, and you say that this is equivalent to some kind of coherent sheaves on this locus, then I have this coefficient functor to vector spaces, and this is supposed to correspond to the global sections of locus over here. And this is what people call the sort of Whittaker normalisation of geometric Langlands.

当你做层的时候，也许在 Bun_G 上加一些装饰，然后你说这等价于这个 locus 上某种凝聚层，那么我有这个到向量空间的系数函子，而它应该对应于这边 locus 的整体截面。这就是人们所说的几何 Langlands 的某种 Whittaker 规范化。

**[01:12:51–01:13:50]** p16 · §5.1 · `def:normalized` · 定义

> So the idea is that, like in the classical theory of modular forms, if you think about what the Hecke-Eigen forms are for a given, well, if you take a Hecke-Eigen form, it's clearly only normalised up to multiples by scalars a priori, but the usual normalisation people take is they force a1 to equal 1. So it turns out that... essentially always works you should you know besides for like the constant function that uniquely pins down a representative in each eigenspace and and so that's that's sort of what this diagram is expressing is that a priori the the Langlands equivalence is well we'll see that this coefficient plays an essential role in in characterizing it and you should think that

所以想法是，就像在经典的模形式理论里，如果你想想 Hecke 特征形式是什么，对于给定的——嗯，如果你取一个 Hecke 特征形式，先验地它显然只在相差标量倍数的意义下被规范化，但人们通常取的规范化是强制 a_1 等于 1。所以结果是，这……基本上总是有效，你知道，除了像常数函数那样的，它唯一地确定每个特征空间里的一个代表。而这差不多就是这个图表所表达的东西：先验地，Langlands 等价是——嗯，我们会看到这个系数在刻画它时起本质作用，而你应该认为

**[01:13:50–01:15:35]** p16 · §5.1 · `def:normalized` · 定义

> So abstractly, So either side is like a canonical module over this QCoh on locus, G∨, but is it known that abstractly that the endomorphisms of either side as a module over that category is the same as line bundles, or even verbal objects in that category? Automorphisms, sorry. Okay, so you're saying, are automorphisms of IndCoh, Nilp, Luxus, G∨, which are, okay, you're saying, take automorphisms of this category that are linear over QCoh, then, yeah, it'll send coh to coh, and it'll send perf to perf, and so then it's given by tensoring by some line bundle. Yeah. Yep. Which is pretty mild in the Dorama and Betti worlds, and somehow pretty serious in the restricted world, yeah.

那么抽象地说，两边都像是 QCoh(LocSys_{G∨}) 上的一个典范模，但抽象地，是否已知两边作为那个范畴上的模，其自同态等同于线丛，或者甚至是那个范畴里的〔?〕对象？是自同构，抱歉。好，那么你是说，IndCoh_Nilp(LocSys_{G∨}) 的自同构，也就是，好，你是说，取这个范畴的、在 QCoh 上线性的自同构，那么，对，它会把 coh 送到 coh，把 perf 送到 perf，于是它由张量上某个线丛给出。对。是的。这在 de Rham 和 Betti 的世界里相当温和，而在那个受限的世界里不知怎么相当严肃，对。

**[01:15:35–01:16:37]** p16 · §5.1 · `ex:gm-whittaker` · 例

> yeah but maybe just to have kind of a toy example I think for what this sort of Whittaker normalisation is saying is a nice one is when when G is equal to GM so in this case we're talking about some kind of sheaves on on bun GM and then this is supposed to be equivalent to some kind of quasi-coherent sheaves on some sort of local systems for GM and this In practice, it's always given by a Fourier transform, sort of categorified Fourier transform. And then what this coefficient functor is, is you take the fibre at the trivial local system. So if you just run this algorithm, then you'll see everything was trivial in what I said. So this bun N is just a point in that case, so I pull back and then I kind of do nothing. The character is just mapping down to zero, it doesn't change anything.

对，但也许就为了有个玩具例子——我觉得说明这个 Whittaker 规范化在说什么的一个好例子，是当 G 等于 G_m 的时候。那么在这个情形，我们谈的是 Bun_{G_m} 上的某种层，而它应该等价于 G_m 的某种局部系统上的某种拟凝聚层。而在实践中，它总是由 Fourier 变换给出，某种范畴化的 Fourier 变换。而这个系数函子是什么呢，就是你取在平凡局部系统处的纤维。所以如果你就跑这个算法，你会看到我说的每样东西都变平凡了。所以这个 Bun_N 在那个情形就只是一个点，于是我拉回，然后我基本上什么也没做。特征标只是映射到零，它不改变任何东西。

**[01:16:37–01:17:34]** p16 · §5.1 · `ex:gm-whittaker` · 例

> So that's mapping down to VECT. And over here I'm taking global sections. And so this is sort of saying, if you think about the Fourier transform as a spectral problem about diagonalising some operators, then basically the fact that evaluation at the unit is Fourier dual to summing over the dual group, that's That's the thing that normalises the spectral problem. And then there's a, I would say, you know, in some sense a serious point, which is that this actually generalises to non-abelian groups.

所以那是映射到 Vect。而在这边我取整体截面。所以这差不多是说，如果你把 Fourier 变换想成一个关于对角化某些算子的谱问题，那么基本上，在单位处求值在 Fourier 意义下对偶于在对偶群上求和，这就是那个规范化谱问题的事情。然后还有一点，我会说，你知道，在某种意义上是严肃的一点，就是这实际上推广到非交换群。

**[01:17:34–01:18:41]** p16 · §5.1 · `def:normalized` · 注

> The automorphisms of the pair, then, consisting of the QCoh linear category, together with the vector linear global sections functor, without an automorphism group is trivial. Yeah. Okay. And it's even contractible. Yeah, sort of. Because then you get a linear functor to linear functors from QCoh to vector. Yeah. and that's basically, okay. Yep, yep, yeah, so I mean this functor is like dual to an object here and that object is O and so I'm saying that if you had this ambiguity of tensoring by a line bundle knowing who O is, it removes that ambiguity. Yep, yep. Other questions? Possibly also from Dustin? Okay, so now I want to talk about the construction

那么这个二元组的自同构——由 QCoh 线性范畴连同向量线性的整体截面函子构成——在没有自同构群的时候是平凡的。对。好。而且它甚至是可缩的。对，差不多吧。因为那样你就得到一个线性函子，到从 QCoh 到向量空间的线性函子。对，那基本上就是，好。对对，对，所以我是说，这个函子相当于这边某个对象的对偶，而那个对象就是 O，所以我是说，如果你原本有“用线丛作张量积”的那种不确定性，知道谁是 O 就把这种不确定性消掉了。对对。还有别的问题吗？可能 Dustin 那边也有？好，那么现在我想讲这个构造

**[01:18:42–01:20:28]** p16 · §5.1 · `eq:5.1` · 构造

> of the geometric Langlands functor. Is that what I want to say next? I guess it is. Okay, so, no, I want to make one other remark and then I'll come back to this, just psychologically. So, in the Dirham setting, I'm going to define the Poincaré sheaf. to be kind of given by the dual operation here, psi, upper star, exponential, and so this co-represents this coefficient functor. So Ham out of this Poincare sheaf is the coefficient operator. So sometimes this gets called the Whittaker sheaf, also, I don't know, there's a choice of normalisation in the terminology. In the Betti world,

……几何 Langlands 函子的。我接下来要讲的是这个吗？我想是吧。好，那么，不，我还想再说一句，然后回到这个，就是心理上的。那么在 de Rham 情形里，我要定义 Poincaré 层，它大致由这里的对偶操作给出，psi、上星、指数，于是它余表示这个系数函子。所以从这个 Poincaré 层出来的 Hom 就是系数算子。所以有时候它也被叫作 Whittaker 层，我也不知道，术语上有规范化方式的选择。在 Betti 世界里，

**[01:20:28–01:22:02]** p16 · §5.1 · `eq:5.1` · 构造

> Then I take Shv_Nilp of Bun_G, sort of this all object, and so this embeds into Shv on Bun_G, and sort of just like in that game I can make sense of the Poincaré sheaf here, maybe let me call it the big Poincaré sheaf for a second, and then it turns out that this embedding actually admits a left adjoint. And so I can apply my left adjoint to this Poincaré-Schriek big, and I'll get an object. Let me not call it big. Let me do this, and then I'll call this Nilp. And you can do something similar in the étale world. The adjoint, actually, it's a right adjoint instead. It's confusing, but I don't make the rules. So, yeah.

然后我取 Bun_G 上的 Shv_Nilp，大致就是这个整体对象，于是它嵌入到 Bun_G 上的 Shv 里，然后就像在那个游戏里一样，我可以在这里理解 Poincaré 层——也许我先暂时叫它大 Poincaré 层——结果这个嵌入实际上有左伴随。于是我可以把左伴随作用到这个大的 Poincaré-Schriek 上，就得到一个对象。我不叫它“大”了。我这样做，然后把这个叫作 Nilp。在 étale 世界里你也可以做类似的事。那里的伴随，实际上反而是右伴随。这很让人困惑，但规则不是我定的。对，就是这样。

**[01:22:02–01:22:33]** p16 · §5.1 · `eq:5.1` · 构造

> So this object is going to be, again, what corresponds to O under the geometric Langlands equivalence. That's sort of just a dual statement here. It's like the thing that co-represents global sections is O. And it's convenient to think about. And let me just say one of the, maybe for future reference, one technical point that, one point that's kind of trivial and also...

所以这个对象，同样地，将是几何 Langlands 等价下对应于 O 的那个东西。这大致只是这里的一个对偶陈述。就像余表示整体截面的那个东西是 O。这样想很方便。然后我顺便说一个，也许留着以后参考，一个技术上的点，一个有点平凡的点，而且……

**[01:22:33–01:23:25]** p16 · §5.1 · `eq:5.1` · 构造

> Why? Why what? Why is one easy to understand? I mean, can you... Yeah, yeah, I mean, okay, sorry. So like this object is just as easy to understand as that object. They're kind of the same. But, but... Because of this left adjoint? It's because of the left adjoint, yeah. So, so like in the case of like GM or something, it's like talking about the skyscraper sheath at the origin.

为什么？为什么什么？为什么其中一个容易理解？我是说，你能……对对，我是说，好吧，抱歉。所以就像这个对象和那个对象一样容易理解。它们差不多是同一个东西。但是，但是……因为这个左伴随？是因为左伴随，对。所以，所以就像在 GM 或者别的什么的情形里，这就像在谈论原点处的摩天楼层。

**[01:23:25–01:23:57]** p16 · §5.1 · `eq:5.1` · 构造

> And then you convert it into a local system. Then you convert it into a local system by some procedure, which is okay, like I can wrap my head around that because it's a billion, yeah, but then you turn it into a sheaf with nilpotent singular support, and already the Poincare sheaf itself is a little complicated, and so, yeah, then it's just, like, I don't know how to, like, compute with the result anymore or something, yeah. Even in GL2, SL2, something like that, for small rank groups?

然后你把它转成一个局部系统。然后你通过某个程序把它转成一个局部系统，这还好，这个我能想明白，因为它是〔?〕，对，但接着你把它变成一个具有幂零奇异支撑的层，而这时 Poincaré 层本身就已经有点复杂了，所以，对，那之后就只是，好比，我不知道怎么再对这个结果做计算之类的了，对。即使在 GL2、SL2 这种小秩群的情形里？

**[01:23:57–01:24:24]** p16 · §5.1 · `eq:5.1` · 构造

> For small rank groups, I mean, it's not a well-posed... I mean, I'm saying something, I'm making a complaint which is not exactly well-posed. It's just like, I don't know how to directly compute something. But for me, it really means I don't know how to prove some particular statement that A equals B directly. Even for GL2 and SL2. I can formulate a statement I don't know a direct proof on.

对小秩群，我是说，这个提法不太站得住……我是说，我在说一件事，我在抱怨，而这个抱怨本身并不完全提得恰当。就只是，我不知道怎么直接算某个东西。但对我来说，它真正的意思是，我不知道怎么直接证明某个“A 等于 B”的特定陈述。即使对 GL2 和 SL2 也是这样。我可以写出一个陈述，但我不知道它的直接证明。

**[01:24:25–01:26:07]** p16 · §5.1 · `eq:5.1` · 构造

> So, I mean, there's no easy characterization of this object, even for these groups. I don't, yeah, I don't know what easy is, or explicit, or something. I mean, there are reasonably explicit, there are reasonably explicit descriptions, but for me they're not, they're still quite complicated. Yeah. Like, yeah, so, Okay, so now I want to talk about this construction of the geometric Langlands functor. So here's the sort of the theorem. So first, maybe let me do it in the, let me say it for D modules. So there exists a unique, well, okay, the construction. So first, we're going to give a functor.

所以，我是说，这个对象没有简单的刻画，即使对这些群也没有。我不，对，我不知道什么叫简单，或者显式，或者之类的。我是说，确实有相当显式的、有相当显式的描述，但对我来说它们不算，它们仍然相当复杂。对。就像，对，所以，好，那么现在我想讲几何 Langlands 函子的这个构造。那么大致就是这样一个定理。那么首先，也许让我在……让我就 D-模来说。那么存在唯一的，呃，好，这个构造。那么首先，我们要给出一个函子。


## §5.2 范畴化的几何 Langlands 等价

**[01:26:07–01:26:40]** p18 · §5.2 · `cor:coeff-factors` · 构造

> let's say in the D-module world from D-modules on bun G to a QCoh of locus G∨ and we call this the coarse Langlands functor coarse because it's not supposed to be an equivalence it's supposed to have some kernel this is this QCoh versus IndCoh business and so here's the the idea so in this categorical world

比如说在 D-模世界里，从 Bun_G 上的 D-模到 LocSys_{G∨} 的 QCoh，我们把它叫作粗 Langlands 函子，“粗”是因为它本来就不该是等价，它应该带有某个核，这就是 QCoh 对 IndCoh 的那套事。那么思路是这样的：在这个范畴化的世界里

**[01:26:45–01:27:56]** p18 · §5.2 · `cor:coeff-factors` · 构造

> you can talk about duality you can talk about duals for categories so I've been writing this tensor product sometimes and just as soon as I have a symmetric monoidal structure I can talk about duality and for reasonable stacks y QCoh of y is self-dual which sounds like an abstract statement but it's quite explicit well if you haven't seen this stuff before it sounds abstract, let me just pretty quickly say how it works so so if you want to go from so like a duality means I should give you an inner product and so this is going to send a pair of sheaves to global sections of Y coefficients in F tensor G and

你可以谈对偶，可以谈范畴的对偶。所以我有时候会写这个张量积，而只要我有一个对称幺半结构，我就可以谈对偶。而对合理的叠 y，QCoh(y) 是自对偶的。这听起来像个抽象陈述，但其实相当显式——好吧，如果你以前没见过这些东西，它听起来是抽象的，让我很快地说一下它是怎么运作的。那么，如果你想从……那么，对偶意味着我应该给你一个内积，于是这会把一对层送到 Y 上以 F 张量 G 为系数的整体截面，然后

**[01:27:56–01:28:30]** p18 · §5.2 · `cor:coeff-factors` · 构造

> And in order to check that the duality is not degenerate, it's usually good to give a co-unit also, sort of co-evaluation. And then the observation is that, again, for sort of reasonable y's, this category is just the same as quasi-coherent sheaves on the product. So it's enough to give you just some object of QCoh of y times y. And this is going to be delta star of y, delta star of o.

而为了检验这个对偶是非退化的，通常最好也给出一个余单位，某种余求值。然后观察是：同样地，对合理的 y，这个范畴就和乘积上的拟凝聚层范畴一样。所以只要给你 QCoh(y × y) 里的某个对象就够了。而这将是 y 的 delta 星、O 的 delta 星。

**[01:28:30–01:29:09]** p18 · §5.2 · `cor:coeff-factors` · 构造

> like if you imagine y was a finite set and you replace QCoh with functions then this is exactly these sorts of formulas are exactly the just like this is this is just somehow the formula for the dot product and and so it just works and so what that means is that giving a functor LG course

就像你想象 y 是个有限集，把 QCoh 换成函数，那么这些公式就恰好是，就好比这正是点积的公式，所以它就这么成立了。那么这意味着，给出一个函子 LG_coarse

**[01:29:14–01:31:15]** p18 · §5.2 · `cor:coeff-factors` · 构造

> is equivalent to giving a functor actually from QCoh of LS, G∨ de Rham, tensor D-modules on bun G, to vect. And so the one I'm going to choose is the following. So I take the spectral action, and then I take this first Whittaker. coefficient. And so that gives me a pairing from here to here, and therefore a functor like LG course. So if you unwind a little, this LG course is really the unique quasico of locusis, duram, linear functor, so that the following diagram commutes. So basically the diagram that I wrote up there.

等价于给出一个函子，实际上是从 QCoh(LocSys_{G∨}^{dR}) 张量 Bun_G 上的 D-模，到 Vect 的函子。那么我要选的是下面这个。我取谱作用，然后取这个第一 Whittaker 系数。于是这就给我一个从这里到这里的配对，从而给我一个像 LG_coarse 这样的函子。所以如果你展开一点看，这个 LG_coarse 实际上是唯一的 QCoh(LocSys_{G∨}^{dR})-线性函子，使得下面的图表交换。基本上就是我上面写的那个图表。

**[01:31:23–01:31:54]** p18 · §5.2 · `thm:LG` · 定理

> So in other words, there's just some kind of general formalism. It's like very concrete mathematics that maybe comes out sounding a little bit abstract, but it's really just saying the two ingredients I've told you so far about geometric Langlands are enough to characterize this coarse functor. It's somehow exactly the data of a coarse functor like this. So there was this spectral action, and then there was this functor, and then it uniquely lifts.

换句话说，这里只是某种一般的形式框架。它其实是非常具体的数学，只不过说出来可能听着有点抽象；但它真正说的只是：我目前为止讲过的几何 Langlands 的两个要素，就足以刻画这个粗函子。它某种意义上恰好就是一个这样的粗函子的数据。所以先有这个谱作用，然后有这个函子，接着它唯一地提升。

**[01:31:58–01:33:13]** p18 · §5.2 · `thm:LG` · 定理

> And if you think about quasi-co is not that different from IndCoh, which I encourage you generally to do, then we're almost there. And the more precise statement is that there's a sort of theorem which is pretty mild when you're wrapping your head around these things. There exists a unique functor to IndCoh. I'm going to put Nilp, but it doesn't matter. It could have been IndCoh also. The same statement would work. It's just not really the Langlands functor. I just want to give a feeling for what's happening. There exists a unique lift like this. So this is this projection down to QCoh of Luxus.

如果你把拟凝聚层想成和 IndCoh 差不太多——我一般鼓励你们这么想——那我们就差不多到位了。更精确的陈述是：有一个定理，在你把这些东西理顺之后，它其实相当温和。存在唯一的函子，到 IndCoh。我打算在这儿写上 Nilp，但这不重要。本来写 IndCoh 也行。同样的陈述照样成立。它只是并不是真正的那个 Langlands 函子。我只是想给你们一点感觉，看看这里发生了什么。存在这样一个唯一的提升。所以这就是这个投影，投到 QCoh(LocSys)。

**[01:33:13–01:34:49]** p18 · §5.2 · `thm:LG` · 定理

> G∨ that we discussed last time. And this is this LG course. And this is supposed to have the property that compact objects, so to say small objects in D-modules on 1G, map to bounded below objects. QCoh, LSG check linear, or is that going to be automatic? That's going to be automatic. Yeah. Because, like, the linearity is just about perfect complexes here. Can't fail. Yep. But if you said that linearity, would you then be able to remove your subset? No, no, no. No? Okay. Well, I mean, maybe, like, super a posteriori. Okay, so, but, okay, here's what I'm saying. So, suppose you had an equivalence. Just, someone hands it to you.

……G∨，也就是我们上次讨论过的那个。而这就是这个 LG_coarse。它应该具有这样的性质：紧对象，也就是 Bun_G 上 D-模里所谓的小对象，会映到有下界的对象。是 QCoh(LocSys_{G∨})-线性的，还是说这会自动成立？这会自动成立。对。因为这里的线性只涉及完美复形。不可能失败。对。但如果你说了那个线性，你是不是就能把你的假设去掉？不行，不行，不行。不行？好。我是说，也许，怎么说呢，纯粹事后（a posteriori）地看可以。好，那么，但，好吧，我这样说。假设你已经有了一个等价。就是别人直接塞给你一个。

**[01:34:49–01:35:15]** p18 · §5.2 · `thm:LG` · 定理

> So you can take compact objects in, like, D modules on bun G. Those are going to map to compact objects here. In particular, they're like just some coherent sheaves. They are bounded from below. So that's the way I think about this assertion, is it's just saying, like, if you want a functor that sends compacts to compacts, then there's only a unique possible way to fill in the diagram. But I'm saying something more...

所以你可以取 Bun_G 上 D-模里的紧对象。它们会映到这边的紧对象。特别地，它们就只是一些凝聚层。它们有下界。这就是我理解这个断言的方式：它只是说，如果你想要一个把紧对象送到紧对象的函子，那么把这个图表填满的方式只有唯一一种。但我要说的是更……

**[01:35:15–01:35:53]** p18 · §5.2 · `thm:LG` · 注

> like stupider which is I don't need to know it sends compacts to compacts which kind of saying like it's now a well-posed question so it Basically, just knowing this LG course, I want to say, it's a well-posed question. So you take compact objects and D-modules on Bun_G, those map to some objects here, I want it to map isomorphically onto this Coh_Nilp that we talked about yesterday. That's what geometric Langland says at this point, and I'm just sort of rephrasing that in terms of big categories. And I'm saying that in order to get the functor at the level of big categories, I need to know somehow very little. I need to know something like... So...

……更笨的说法，也就是我不需要知道它把紧对象送到紧对象；而只是说，现在这个问题是提得恰当的。所以，基本上，只要知道这个 LG_coarse，我就想说，这个问题提得恰当。你取 Bun_G 上 D-模的紧对象，它们映到这边的一些对象；我要它们同构地映到我们昨天谈到的这个 Coh_Nilp 上。这就是几何 Langlands 在这一点上所说的，我只是用大范畴的语言把它重述一遍。而我说的是：为了得到大范畴层面的那个函子，我需要的知识其实很少。我只需要知道类似……那么……

**[01:35:53–01:37:47]** p18 · §5.2 · `thm:LG` · 注

> Proving the existence, you really do have to do some kind of actual cohomological estimates with these Whittaker coefficients of sheaves on Bun_G. So there is something to prove here. That's what the content is. Yeah. Yeah. I definitely don't know any such assertions and I don't think that's the right I don't think that's... There are questions to ask in that sort of direction. I know the kind of thing you're saying, but I don't think that's exactly the right setup for those kinds of problems. So for each class of steps, Qo can be described as bound with the whole object in particular? Yes. Oh, it's not. I thought that's what you were using here. Oh, sorry, I mean as a sub... Sorry, what did I want to say?

要证明存在性，你确实得对 Bun_G 上层的这些 Whittaker 系数做某种真正的上同调估计。所以这里确实有东西要证。内容就在这儿。对。对。我绝对不知道任何这样的断言，而且我不认为那是对的，我不认为那是……在那个方向上是有问题可以问的。我知道你说的那类东西，但我不认为那恰好是处理那类问题的正确框架。那么，对每一类步骤〔?〕，Qo〔?〕可以特别地连同整个对象一起被描述成有界的？对。哦，不是。我以为你这里用的就是这个。哦，抱歉，我是说作为一个子……抱歉，我刚才想说什么来着？

**[01:37:47–01:38:54]** p18 · §5.2 · `thm:LG` · 注

> I need that eventually, but, yeah. So, in other words, my argument that... Okay, so, okay, maybe I... Okay, so there were two things. So one was, I was kind of trying to say that if you think about geometric Langlands as an equivalence on small objects, then we're done just with this LG course, we didn't need anything else. So this LG course was enough to characterize the geometric Langlands equivalence just by itself. Now what geometric Langlands should say is compact objects here map to this code Nilp isomorphically.

我最终会需要那个，不过，对。所以，换句话说，我的论证是……好，那么，好，也许我……好，那么有两件事。一件是，我有点想说：如果你把几何 Langlands 看成小对象上的等价，那么光凭这个 LG_coarse 就做完了，我们不需要别的东西。所以这个 LG_coarse 本身就足以刻画几何 Langlands 等价。而几何 Langlands 应该说的是：这里的紧对象同构地映到这个 Coh_Nilp 上。

**[01:38:54–01:40:11]** p18 · §5.2 · `thm:LG` · 注

> but I don't want to just deal with small objects because then I can't do all my functors and I can't prove all my theorems so I'm rephrasing it this way instead and it does have some content but so here's so yeah so let me give the the a little bit more discussion so let me say that first that this that Drinfeld and Gaitsgory prove that d-modules on Bun_G is compactly generated which is a more serious theorem than it maybe sounds like. And so now what I'm saying is the following. So giving this functor lg to this IndCoh_Nilp, this is equivalent to giving a functor from d-modules on Bun_G compact to an IndCoh_Nilp. So these are the compact objects for me. Just by ind-extending, that's the universal property of

但我不想只跟小对象打交道，因为那样我就做不了我所有的函子，也证不了我所有的定理。所以我改用这种方式重述，而它确实是有内容的。那么，这样，对，让我再多讨论一点。先让我说，Drinfeld 和 Gaitsgory 证明了 Bun_G 上的 D-模是紧生成的，这比它听起来可能更严肃一些。那么现在我所说的是下面这个。给出这个函子 LG_coarse 到 IndCoh_Nilp，等价于给出一个从 Bun_G 上 D-模的紧对象到 IndCoh_Nilp 的函子。所以这些就是对我而言的紧对象。只靠 ind-扩张，这就是……的泛性质

**[01:40:11–01:40:53]** p18 · §5.2 · `thm:LG` · 注

> That's how compactly generated categories work. So this is the restriction. God, I'm going to... My restriction of LG. But now what I've... My hypothesis is that... Oh, sorry. I understand the question I wanted to ask. So when is it true that unbounded below objects in core is the same as category? What is that? So each step is true that bounded below objects in IndCoh...

紧生成范畴就是这样运作的。所以这就是限制。天哪，我要……我的 LG_coarse 的限制。但现在我……我的假设是……哦，抱歉。我明白我想问的问题了。那么，什么时候「Coh 里无下界的对象」会和范畴本身一样？那是什么？那么，是不是每一步都成立：IndCoh 中有下界的对象……

**[01:40:53–01:41:24]** p18 · §5.2 · `thm:LG` · 注

> are the same as bounded double objects with quasi-coherent? Oh, that's true for any like algebraic stack. Okay. So nothing specific about Luxus? No, no. Yeah. The only thing where I would use something specific about Luxus is I really know quasi-coherent is compactly generated using this like spectral localisation functor we wrote down earlier. That's one place where every so often I don't want to lean on general theory and just say I really know that there are enough perfect complexes. It's probably...

……和拟凝聚层里有下界的对象一样吗？哦，这对任何代数叠都成立。好。所以这跟 LocSys 没有特别的关系？没有，没有。对。我唯一会用到 LocSys 特殊性质的地方，是我真的知道拟凝聚层是紧生成的，用的就是我们前面写下的这个谱局部化函子。这是偶尔我不愿依赖一般理论、而要说我真的知道有足够多完美复形的地方。这大概……

**[01:41:25–01:42:26]** p18 · §5.2 · `rem:proof` · 注

> probably there are more efficient arguments but yeah and so I do want to highlight for like arithmetically minded people that that somehow for me this is like a big miracle it's a real point of departure versus like the classical theory of automorphic forms so if you think what this functor is doing it's recording the data of all the Whittaker coefficients of a d-module like that's some sort of Kesselman-Schlake thing but like this basically knows the data of like acting like if you think what the ingredients are is like acting by a sheaf which is basically the same as acting by some Hecke functor and then taking the basic Whittaker coefficient and that's what Kesselman-Schleicher tells you is how to interpret that in terms of some other Whittaker coefficients of your automorphic sheaf in particular things like the constant sheaf are sent to zero under this functor in the case of non-abelian groups and so

……大概还有更高效的论证，不过，对。所以我确实想向偏算术的人强调：这对我来说某种意义上是一个大奇迹，是相对于经典自守形式理论的一个真正的出发点。如果你想想这个函子在做什么，它在记录一个 D-模的全部 Whittaker 系数的数据——那像是某种 Casselman–Shalika〔?〕式的东西。但这基本上就知道了这样的数据：作用，好比说，如果你想想其中的要素，就是用层去作用，而这基本上等同于用某个 Hecke 函子作用，然后取基本的 Whittaker 系数；Casselman–Shalika 告诉你的，正是如何用你的自守层的另一些 Whittaker 系数来解读它。特别地，在非交换群的情形，像常值层这样的东西在这个函子下被送到零。所以……

**[01:42:26–01:43:53]** p18 · §5.2 · `rem:proof` · 注

> But... What I'm saying is that just by some sort of categorical nonsense, this playing with small objects and big objects and t-structures, you actually don't really need that problem, because just using the Whittaker models, you can actually reconstruct the functor itself. And that's, for me, it's a very serious point. It's a serious point. For example, in the Fargues–Scholze setting, what this is saying is that there's a Whittaker Just using Whittaker models, you can uniquely characterize the local Langlands correspondence, which is sort of a surprising statement if you think about things in terms of their classical formulations. Sam, I'm sorry, could you remind me what the plus means? Eventually co-connective. Eventually co-connective, thank you. Yeah, so cohomologically bounded from below, finitely many homology.

但是……我要说的是，只靠某种范畴上的废话，这种在小对象与大对象、以及 t-结构之间的摆弄，你其实并不真的需要那个问题；因为只用 Whittaker 模型，你就能真正重构出函子本身。而这对我来说是一个非常严肃的点。是个严肃的点。例如，在 Fargues–Scholze 的框架里，这说明存在一个 Whittaker……只用 Whittaker 模型，你就能唯一地刻画局部 Langlands 对应；如果你从经典表述的角度想事情，这算是有点令人惊讶的陈述。Sam，抱歉，你能提醒我一下那个加号是什么意思吗？最终余连通。最终余连通，谢谢。对，就是上同调意义下有下界，只有有限多个同调。

**[01:43:53–01:44:41]** p18 · §5.2 · `rem:proof` · 注

> I know, it's just, yeah. Yeah. Yeah, I guess the content of the existence statement is that compact objects here map into the plus category down here. Other questions?

我知道，只是，对。对。对。我猜这个存在性陈述的内容就是：这里的紧对象映到下面这个带 + 的范畴里。还有别的问题吗？

**[01:44:56–01:45:37]** p18 · §5.2 · `rem:proof` · 注

> I mean, I can comment that, in fact, the argument that shows that this maps into D+, actually also shows it maps into the bounded derived category, so you don't really need to worry. Okay, great. No, but the, yeah, the, like, the difference between these two things are infinitely connective objects, and so, yeah. Okay, other questions? Yeah, so...

我的意思是，我可以评论一句：事实上，表明它映到 D+ 里的那个论证，其实也表明它映到有界导出范畴里，所以你不必太担心。好，太好了。不，但是，对，这两者之间的区别是无穷连通（infinitely connective）的对象，所以，对。好，还有别的问题吗？对，那么……

**[01:45:40–01:46:11]** p18 · §5.2 · `rem:proof` · 注

> Yeah, I guess, again, I want to say this, I really want to emphasise this point that, like, you know, for people who work in p-adic groups, like, there's sort of a big role which is played by, like, the work of Kazhdan–Lusztig on affine Hecke algebras, and then that really got reinterpreted by Bezrukavnikov, who went much, much further, with collaborators also, and one of the real starting points for that subject is, again, that you can really reconstruct everything

对，我猜，再说一次，我想说这一点，我真的很想强调这一点：你知道，对于做 p-进群的人来说，Kazhdan–Lusztig 关于仿射 Hecke 代数的工作扮演了某种很大的角色，然后这一点又被 Bezrukavnikov 重新解释，他和合作者们走得远得多；而那个主题真正的出发点之一，同样就是：你确实可以重构一切

**[01:46:11–01:46:42]** p18 · §5.2 · `rem:proof` · 注

> from the Whittaker model. And you can think of that, like maybe it's not exactly written in that way, but you can think of that as kind of essentially the same mechanism of playing with t-structures and big objects versus small objects and tells you that geometrically, that categorically, really the Whittaker model somehow has within it a lot more information than it does classically. Suitably understood.

……从 Whittaker 模型出发。你可以这样看——也许它不是那么写的，但你可以把它看成本质上同一种机制：摆弄 t-结构、大对象对小对象；它告诉你，在几何上、在范畴上，Whittaker 模型本身某种意义上比经典情形包含了多得多的信息。在适当理解的意义下。

**[01:46:43–01:47:38]** p18 · §5.2 · 题外

> Okay, and so now I guess I also want to say just ditto étale and Betti settings. So we obtain these Langlands functors. And now what the geometric Langlands conjecture says is that, you know, well, it says that these various functors are in equivalence. Let me not write it on the board. Okay, I think I think that's probably a good stopping point for today so maybe we should stop 10 minutes early and yeah let's leave it there and we'll kind of go on next time so okay thanks everyone

好，那么现在我想我也要说，étale 和 Betti 的情形也同样（ditto）。于是我们得到这些 Langlands 函子。而几何 Langlands 猜想现在说的是：你知道，嗯，它说的是这些各种各样的函子是相互等价的。我就不把它写到黑板上了。好，我觉得，我觉得今天大概可以在这里打住了，也许我们该提前十分钟结束；对，就到这里，我们下次接着讲。好，谢谢大家。
