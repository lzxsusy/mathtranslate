# Sam Raskin，Hadamard 讲座 2026（2026-03），几何 Langlands 的若干方面 · 第 4 讲（4/6）— 英中对照

英文＝转写纠错稿，中文＝对照讲义术语表（`glossary.tsv`，185 条冻结）译出，每块一行元数据。
听不清处以 `〔?〕` 标出。


## §5.2 范畴化的几何 Langlands 等价

**[00:00:00–00:01:32]** p18 · §5.2 · `rem:proof` · 引子

> All right, should we start? Okay, so what I want to do is just sort of outline the proof of the geometric Langlands conjecture in the de Rham setting. And so this uses some input from the theory of Kac–Moody localisation at critical level and so I don't think I'm going to say very much about how that all works during the talk maybe I'll say a little bit if there's time permitting but let's say I won't say much during the talk but I will have office hours today

好，我们可以开始了吗？好，那么我想做的事情，就是大致勾勒一下 de Rham 情形下几何 Langlands 猜想的证明。这里用到了一些来自临界水平 Kac–Moody 局部化理论的输入，所以我想我在报告里不会讲太多这套东西到底是怎么运作的——也许时间允许的话我会稍微讲一点，但就说吧，我在报告里不会讲太多，不过我今天有答疑时间

**[00:01:33–00:02:33]** p18 · §5.2 · 题外

> 330 in my office upstairs. I don't know the room number for my office, but it has my name on it, and it's a small building. But what I want to do is, I think that I have sort of the impression that, okay, this theory was really sort of initiated by Beilinson and Drinfeld, and they explained that You can give interesting constructions of Hecke eigensheaves and a variety of things. And I want to say, yeah, and then there were several decades, a few decades, and people, I think, advertised this work in a lot of ways. And the way it actually gets used in the proof of the geometric Langlands conjecture is more idiosyncratic than that.

楼上我办公室，330。我不知道我办公室的房间号，但门上写着我的名字，而且这是栋小楼。不过我想做的是——我觉得我有个印象，就是，好吧，这套理论确实可以说是由 Beilinson 和 Drinfeld 开创的，他们解释了你可以对 Hecke 特征层以及各种各样的东西给出有趣的构造。我想说，对，然后过了几十年，几十年吧，人们，我觉得，以很多方式宣传了这项工作。而它在几何 Langlands 猜想的证明里实际被使用的方式，比那要更特异一些。

**[00:02:33–00:03:38]** p18 · §5.2 · `rem:proof` · 注

> kind of orthogonal to I think a lot of the wisdom about how Kac–Moody localisation might be used and so I guess I want to just sort of highlight that so that's part of my objective here is to say how is Kac–Moody localisation like what do we actually get out of Kac–Moody localisation and yeah so people will say things a lot like you need Kac–Moody localisation to study irreducible local systems and it's kind of true we use a little bit of information in order to study irreducible local systems but it's kind of fairly coarse stuff okay so okay so last time I mean it's essential it's like very very essential but it's not it's not just like

……在某种意义上与我认为的许多关于 Kac–Moody 局部化可以怎样使用的经验之谈是正交的。所以我想我就想强调这一点，这也是我在这里的目标的一部分，就是说 Kac–Moody 局部化到底是怎么回事——我们从 Kac–Moody 局部化里实际得到了什么。对，人们会经常说这样的话：你需要 Kac–Moody 局部化来研究不可约局部系统；这某种程度是对的，我们确实用了一点点信息来研究不可约局部系统，但那是相当粗糙的东西。好，那么，好，上次——我是说，它是本质的，非常非常本质，但它并不是那种……

**[00:03:38–00:04:48]** p18 · §5.2 · `rem:proof` · 注

> you construct a Hecke eigensheaf using using Kac–Moody localisation and then prove a bunch of stuff about it that's not really exactly the way it goes. Okay, so last time we introduced so or maybe recap overall so let me just be in the de Rham setting and I won't always put the de Rham superscript but we said that there was this spectral action of QCoh(LocSys) G∨ on the category of d-modules on Bun_G and then I guess we did two things so one was that we used this to give a functor from d-modules on Bun_G to this IndCoh nilp

……你用 Kac–Moody 局部化构造出一个 Hecke 特征层，然后证明一堆关于它的东西——事情并不完全是那样进行的。好，那么上次我们介绍了，那么，或者整体回顾一下：就让我待在 de Rham 情形里，我不会总是写上 de Rham 上标，但我们说过，有这样一个谱作用，即 QCoh(LocSys) G∨ 作用在 Bun_G 上的 D-模范畴上；然后我想我们做了两件事，其中一件是我们用它给出了一个从 Bun_G 上的 D-模到 IndCoh nilp 的函子

**[00:04:48–00:05:49]** p18 · §5.2 · `thm:action-factors` · 引子

> of LocSys G∨, and this is something which surjects onto the category of quasi-coherent sheaves, and this was the functor we called LG-course, coarse Langlands functor, and this is some kind of internal endomorphism, internal hom, out of the Poincaré sheaf. So I think of this quasi-co-locusis G∨ acting on this category, and if you have a, like, let's say, monoidal category, acting on some module category, you can talk about internal endomorphisms. If you have two objects here, you can form an object here, which is their endomorphisms, and so that's what I'm doing in this case. And this Poincaré sheaf was also called Whittaker sheaf, or whatever, it was some distinguished object, which ultimately is supposed to correspond to O under this under this equivalence.

……的 LocSys G∨ 上；这个范畴满射到拟凝聚层范畴，这就是我们称为 LG-course 的那个函子，粗 Langlands 函子；它是某种内部自同态、内部 hom，以 Poincaré 层为对象。所以我把这个看成 QCoh(LocSys) G∨ 作用在这个范畴上；如果你有一个，比如说，幺半范畴作用在某个模范畴上，你就可以谈论内部自同态。如果你在这里有两个对象，你就能在这里构造一个对象，也就是它们的自同态，这就是我在这个情形里做的事。而这个 Poincaré 层也被叫作 Whittaker 层，或者随便什么，它是某个特殊的对象，最终应该在这个等价下对应于 O。

**[00:05:49–00:07:13]** p18 · §5.2 · `thm:LG` · 构造

> And so then we took AG to be this Langlands functor applied to the Poincaré sheaf, which you can also think of as internal endomorphisms of this Poincaré sheaf. LG course? Either way. Yeah, it doesn't make a big difference. Maybe LG course is a better... better name for it but if you do it otherwise it's going to lie in the image like there's a left adjoint here and it'll lie in the image um so a better way to say it um Dennis is currently trying to call me and so let me um stop him um okay so this is um uh the internal endomorphisms of this Poincaré sheaf and so this was a um we said that this was an associative algebra in um

然后我们把 AG 取作这个 Langlands 函子作用到 Poincaré 层上，你也可以把它想成这个 Poincaré 层的内部自同态。LG-course？都行。对，这没有太大差别。也许 LG-course 是更好的……更好的名字，但如果你用另一种方式做，它会落在像里面——这里有个左伴随——它会落在像里。嗯，所以更好的说法是，嗯，Dennis 现在正想给我打电话，所以让我，嗯，把他拦掉。嗯，好，那么这就是，嗯，呃，这个 Poincaré 层的内部自同态，所以这是一个，嗯，我们说过，这是一个结合代数，在，嗯

**[00:07:13–00:08:29]** p18 · §5.2 · `thm:LG` · 构造

> quasico of LocSys_{G∨}, just manifestly, and last time we reduced the geometric Langlands conjecture in the Duran setting, well, in any setting, to the statement that O of LocSys_{G∨} maps isomorphically via the unit map to this AG, the unit for the algebra structure. And then Okay, so I guess I'm going to impose some simplifying assumptions. So I'm going to add a little bit more later. But my first simplifying assumption is going to be that G is adjoint. And my second one is that the genus of the curve is greater than or equal to 2. It's the same as G check being simply connected. So my genus will be at least 2.

……QCoh(LocSys_{G∨}) 中，这从定义上就看得出来；上次我们把 de Rham 情形下的几何 Langlands 猜想，好吧，任何情形下都一样，归约成了这样一个陈述：LocSys_{G∨} 上的 O 通过单位映射同构地映到这个 AG 上，即代数结构的单位。然后——好，那么我想我要加一些简化假设。我稍后会再加一点东西。但我的第一个简化假设是 G 是伴随的。我的第二个假设是曲线的亏格大于等于 2。这与 G∨ 是单连通的是一回事。所以我的亏格至少是 2。

**[00:08:29–00:09:12]** p18 · §5.2 · `rem:proof` · 注

> Then last time, we showed and said that this was sort of a special feature of the de Rham setting, that the global sections of this AG was actually just scalars. Okay, any questions? Yes. Did you ever think about generalising the statement that geometric length is a proof to the case where G is a reductive group scheme over the curve? I haven't.

然后上次我们证明并说明了，这是 de Rham 情形的一个特殊特征：这个 AG 的整体截面实际上只是标量。好，有问题吗？请讲。你有没有想过把「几何 Langlands 是一个定理」这个陈述推广到 G 是曲线上的约化群概形的情形？我没想过。

**[00:09:12–00:09:54]** p18 · §5.2 · 题外

> It's a great question, so I haven't thought very seriously about it. Because kind of, in arithmetic Langlands, that's sort of a situation. Yeah, sort of. I mean, as I say, in arithmetic Langlands there are lots of interesting features that come up when you do that, and there are some confusing things that come up when you do that also that are maybe a little misleading. But you can, like,

这是个很好的问题，所以我没有很认真地想过。因为某种程度上，在算术 Langlands 里，那大概就是那样的情形。对，某种程度上。我是说，就像我说的，在算术 Langlands 里，你那样做的时候会出现很多有趣的特征，而且你那样做的时候也会出现一些让人困惑的东西，也许还有点误导性。但你可以，比如说，

**[00:10:03–00:10:34]** p18 · §5.2 · 题外

> but like for example like one of the things people really like to do in that context to study like anisotropic groups right but like here over a curve like over an algebraically closed field every like reductive group scheme is quasi-split so there's something somehow yeah yeah yeah it's fine it probably means that there's not so many new phenomena actually is more what I would anticipate

但比如说，人们在这种语境下特别喜欢做的一件事，就是研究各向异性的群，对吧；但在这里，在一条曲线上，在代数闭域上，每个约化群概形都是拟分裂的，所以不知怎么地——对，对，对，没问题，这大概意味着其实没有那么多新现象，这更是我会预期的。

**[00:10:38–00:11:05]** p18 · §5.2 · 题外

> Yeah, I think it would be a great project for any person who wanted to learn that stuff. You just have to rewrite 2,000 pages in more general context. Exactly, yeah. No problem. No, okay, so, yeah, actually, in this paper, to get beyond the adjoint case, we actually had to consider sort of, like, twisted... Yeah, I saw that. Yeah, versions of the thing. And so it's kind of a simplified version of the...

对，我想对任何想学这些东西的人来说，这会是个很棒的项目。你只需要把 2,000 页在更一般的语境下重写一遍。完全正确，对。没问题。不，好，那么，对，其实在这篇文章里，为了超出伴随的情形，我们实际上不得不考虑某种扭曲的……对，我看到了。对，那东西的某些版本。所以它是那个……的一个简化版本

**[00:11:05–00:11:54]** p18 · §5.2 · 题外

> of the question here. It's like, it's a little bit orthogonal, but it's it's not exactly simplified, it's sort of moving in a slightly different direction, but yeah. I think there is interesting stuff to think about there. Okay, so last time we showed this and yeah, and I I remarked that a posteriori, this corresponds to the fact that global sections of locus with coefficients in O is just scalars. And I was saying that that's a very special feature to the de Rham setting. Of course, it can't possibly be true in the Betti world. So do you have to prove that then?

……这里的问题的简化版本。它有点像，稍微正交，但它并不完全是简化，它是朝着稍微不同的方向走，但对。我觉得那里有有趣的东西可以想。好，那么上次我们证明了这一点，对，而且我提到，事后看来，这对应于 LocSys 上以 O 为系数的整体截面只是标量这一事实。我说过，这是 de Rham 情形一个非常特殊的特征。当然，在 Betti 世界里这不可能成立。那么这是你必须证明的吗？

**[00:11:54–00:12:32]** p18 · §5.2 · 题外

> No. Oh, okay. So it's a corollary. But do you know how to prove it a priori? There's a paper of Frankel and Telemann that comes very, very close to doing this. So I think you can... Yeah. Other questions? Okay, so...

不。哦，好。所以它是个推论。但你知道怎么先验地证明它吗？Frankel 和 Telemann 有一篇文章，非常非常接近做到这一点。所以我想你可以……对。还有别的问题吗？好，那么……

**[00:12:37–00:13:59]** p18 · §5.2 · `rem:proof` · 定理

> Okay, so here's going to be my input. So I had this map, yeah, I guess I called this eta last time. So the first is that eta restricted to the locus of reducible, the closed substack of reducible local systems is a nice morphism. Comment on each of these in a second. The second thing is that if I take this AG irreducible, which is by definition this AG restricted to locus irreducible, this is a perfect complex, so it satisfies some finiteness conditions. And the third thing is that this AG irreducible,

好，那么下面是我的输入。我有这个映射，对，我想我上次叫它 eta。第一点是，eta 限制到可约的 locus 上，也就是可约局部系统的闭子叠上，是一个好态射。每一条我稍后会评论一下。第二点是，如果我取这个 AG 不可约，按定义就是把这个 AG 限制到不可约 locus 上，那么它是一个完美复形，所以它满足一些有限性条件。第三点是，这个 AG 不可约，

**[00:14:00–00:15:16]** p18 · §5.2 · `rem:proof` · 定理

> admits a flat connection with regular singularities. Okay, so this is my input, all of which is proved by Kac–Moody localisation. And from here we'll get the geometric length under one additional assumption. Okay, so... So what's the nature of these statements? So this first one, this is really sort of the full theory of Eisenstein series. So last time I sort of indicated why the Langlands functor should be compatible with Eisenstein series, but what I didn't discuss at all is why the Langlands functor should be compatible with constant terms. And so...

容许带有正则奇点的平坦联络。好，那么这就是我的输入，所有这些都由 Kac–Moody 局部化证明。从这里出发，在一个额外的假设下我们就能得到几何 Langlands。好，那么……那么这些陈述的性质是什么呢？先说第一条，这实际上是 Eisenstein 级数的整套理论。上次我大致说明了为什么 Langlands 函子应该与 Eisenstein 级数相容，但我完全没有讨论的是，为什么 Langlands 函子应该与常数项相容。所以……

**[00:15:16–00:16:27]** p18 · §5.2 · `rem:proof` · 注

> This is a sort of, it's a pretty subtle assertion, and we do it in these papers by computing what both sides do on Kac–Moody localized objects, and then building from there. And so, yeah, and this is, I mean, this is somehow one of the most, okay, all of these statements are sort of... important, but this is some kind of serious business. It's probably the case that one can avoid using Kac–Moody localisation here, so there's, I think, an ongoing project of Dennis Gaitsgory, Lin Chen, and Kevin Lin to do this kind of thing without using Kac–Moody localisation. Questions? Comments?

这一条算是，它是一个相当微妙的断言，我们在那些论文里是通过计算两边在 Kac–Moody 局部化对象上做什么、再由此搭建起来做的。那么，对，这个……我的意思是，这多多少少是最……好吧，所有这些陈述都算……重要，但这一条是某种严肃的事情。很可能一个人可以在这里避开 Kac–Moody 局部化，所以我想 Dennis Gaitsgory、Lin Chen 和 Kevin Lin 有一个进行中的项目，想在不使用 Kac–Moody 局部化的情况下做这类事情。有问题吗？评论？

**[00:16:27–00:16:58]** p18 · §5.2 · 题外

> You've never quoted from last time. In order to prove that the Landers correspondence plays well with other time series, you spoke then another statement for the constant terms, instead that by formal junctions or something like this is similar. But now you're saying that it actually centers, so which one is it? Oh no, okay, so let me try to answer this with a little bit of a picture.

你上次一直没有引用。为了证明 Langlands 对应与 Eisenstein 级数相处得好，你当时为常数项讲了另一条陈述，而不是靠形式伴随或者类似的东西。但你现在又说它实际上是〔?〕，那么到底是哪一个？噢不，好，那我试着用一小幅图来回答这个。

**[00:16:58–00:18:12]** p18 · §5.2 · `thm:action-factors` · 注

> So, well, okay, it's a picture I sort of drew on the first day. So I would say this a little bit coarsely. So there's kind of these three classes of objects, and then there's these Hecke symmetries. So when I think about the general theory, I find the following principle very, very useful. The general theory, kind of idiosyncratically, like I don't really have a conceptual explanation for this fact, it's good at, at, um, uh, basically, whenever you, okay, it's good at understanding the way the Hecke symmetries interact with each of these, um, three constructions, and in addition, it's good at, um, uh, kind of computing

那么，好吧，这是我第一天大致画过的一幅图。我要说得粗一点。那么大概有这么三类对象，然后还有这些 Hecke 对称性。那么当我思考一般理论时，我发现下面这个原则非常非常有用。一般理论，说起来有点个人化，就像我对这个事实其实并没有真正的概念性解释，它擅长，擅长，嗯，呃，基本上，每当你，好吧，它擅长理解 Hecke 对称性与这三类构造中的每一个如何相互作用，此外，它还擅长，嗯，呃，计算

**[00:18:12–00:18:39]** p18 · §5.2 · 题外

> Homs between any two objects here that are distinct. So as long as the two things are not equal, there's some kind of empirical observation, which is that in those cases, you can sort of reduce the calculation that you're trying to do to something that has the following flavour, like a local calculation plus some kind of local to global construction.

这里任意两个不同对象之间的 Hom。所以只要这两样东西不相等，就有某种经验性的观察，那就是在这些情形下，你可以把你想要做的计算大致归约成具有下面这种味道的东西，比如一个局部计算加上某种从局部到整体的构造。

**[00:18:39–00:19:28]** p18 · §5.2 · 题外

> Am I not equal? You mean they don't both live in the same class of things? Yeah, exactly. Yep. So what happened last time was we did this... Actually, let's do it for LM. And again, that's a heuristic. I don't have any... I really don't have any kind of conceptual explanation of it. But so what happened last time? So we said that there was...

不相等？你是说它们并非都生活在同一类东西里？对，正是。对。那么上次发生的是我们做了这个……其实，我们就对 LM 来做吧。再说一次，那是启发式的。我没有任何……我对它真的没有任何概念性解释。但上次到底发生了什么？我们说存在……

**[00:19:28–00:19:54]** p18 · §5.2 · `rem:proof` · proof

> sort of commutative diagram like this. We played some games. So what were the games we played? So basically, what is this diagram expressing? So this functor of LG, it's basically about extracting the Whittaker coefficients of a given object. And so what we're doing here is kind of computing Homs from Poincare into Eisenstein. That's a great construction to do. That's A not equals.

这样一个交换图。我们玩了一些游戏。那么我们玩了哪些游戏？基本上，这个图在表达什么？这个 LG 的函子，它基本上是关于提取一个给定对象的 Whittaker 系数。所以我们在这里做的是计算从 Poincaré 到 Eisenstein 的 Hom。那是一个很好的构造去做。那是 A 不等于

**[00:19:54–00:21:01]** p18 · §5.2 · `rem:proof` · proof

> B, or whatever. What I was saying about formal adjunctions last time was that you could reduce this calculation instead to computing constant terms of the Poincaré sheaf. That was what the formal manipulations were. And that's the same as computing Ham from Eisenstein to Poincare. So, that's fine. Now, if you try to think, okay, what sort of diagram we're talking about when we do this with constant terms, then actually you get somehow much more Let me not do this. Let me be more efficient. So now, if you try to think about what's happening when you do this dual diagram, well, first of all, you run into the issue that you have to take seriously that this is IndCoh_Nilp. Because if you take the constant sheaf here, and you...

B，或者随便什么。我上次讲形式伴随时说的是，你可以把这个计算改为计算 Poincaré 层的常数项。那些形式操作就是这个。而这等同于计算从 Eisenstein 到 Poincaré 的 Hom。所以，那没问题。现在，如果你试着去想，好，当我们用常数项做这件事时，我们谈的是什么样的图，那么实际上你会得到某种多得多的……让我别这么做。让我更高效一点。那么现在，如果你试着去想当你做这个对偶图时发生了什么，首先，你会碰到这个问题：你必须认真对待这是 IndCoh_Nilp。因为如果你取这里的常值层，然后你……


## §5.1 Whittaker 系数

**[00:21:01–00:21:57]** p16 · §5.1 · `def:whittaker0` · 注

> map it into the quasi-coherent category you're going to get zero because it has no non-vanishing Whittaker coefficients and in particular it'll be zero if you go sort of down to quasi-co and then apply some version of constant term but you get something non-zero when you apply this constant term and then this is an equivalence and so somehow like like for example for a torus there's no difference between IndCoh, Nilp, and quasi-co here So you really have to take seriously the IndCoh_Nilp, but also if you just think about what this diagram's expressing, it's kind of like you take a D-module on Bun_G, you take its constant terms to get down to Bun-M, and then you take the Whittaker coefficients for Bun-M. And so that's something about the degenerate Whittaker coefficients of an automorphic sheaf, and that doesn't fall into the regime I said before. So, yeah.

把它映到拟凝聚范畴里，你会得到零，因为它没有非平凡的 Whittaker 系数；特别是，如果你先下到拟凝聚、然后应用某个版本的常数项，它就会是零；但当你应用这个常数项时，你会得到非零的东西，然后这是一个等价。所以多多少少，像，比如对环面来说，这里 IndCoh、Nilp 与拟凝聚之间没有区别。所以你真的必须认真对待 IndCoh_Nilp。但同时，如果你只是想这个图在表达什么，它大致像是：你取 Bun_G 上的一个 D-模，取它的常数项下到 Bun-M，然后取 Bun-M 的 Whittaker 系数。所以那是关于一个自守层的退化 Whittaker 系数的东西，而它不落在我之前说的那个范围里。所以，对。


## §5.2 范畴化的几何 Langlands 等价

**[00:21:57–00:22:28]** p18 · §5.2 · `rem:cohnilp` · 注

> So that's why there's somehow a serious difference. Does that answer your question? Yes. This also explains, kind of, for me, what the idea of the argument is here. So what we do instead is we basically say, okay, there are these objects which are Kac–Moody localized, and you're able to compute Ham from this Poincaré sheaf into the Kac–Moody localized guys. So that's telling you essentially what their image is under this functor LG.

所以这就是为什么多多少少有一个严肃的差别。这回答了你的问题吗？是的。这也多多少少为我解释了这里论证的想法是什么。所以我们取而代之做的是，我们基本上说，好，存在这些被 Kac–Moody 局部化的对象，而你能够计算从这个 Poincaré 层到那些 Kac–Moody 局部化东西的 Hom。所以这本质上告诉你它们在函子 LG 下的像是什么。

**[00:22:29–00:22:57]** p18 · §5.2 · `rem:cohnilp` · 注

> And also you're able to compute the constant terms of these Kac–Moody localized things. And so that's telling you that you can compute what happens along the horizontal arrows. And then, roughly speaking, you just check that the diagram commutes on Kac–Moody localized objects explicitly, and then argue that that is sufficient in order to get the full compatibility with constant terms. There's a lot.

而且你还能够计算这些 Kac–Moody 局部化东西的常数项。所以这告诉你，你可以计算沿水平箭头发生了什么。然后，粗略地说，你只需显式地验证这个图在 Kac–Moody 局部化对象上交换，然后再论证这就足以得到与常数项的完全相容性。这里有很多

**[00:22:57–00:24:06]** p18 · §5.2 · `rem:proof` · 注

> to unpack in those sentences, but that's the structure of the argument. Is it okay? Other questions for the moment? Yeah, so I was saying full theory of Eisenstein series. So it's really like, another, I mean, another way to say this is that if you kind of unwind what's going on, it really amounts to computing constant terms of Eisenstein series in this case. And so it's like, it's like, because the place where you really have to compute This, like, the commutativity of this diagram, like, this constant term functor is going to annihilate everything that's cuspidal, by definition, and so you really care about the commutativity of this diagram on objects that are themselves Eisenstein. And so then the only thing you can think to do is really compute constant term of Eisenstein, which is sufficient to do it, but is hard because it's A equals A. A equals B. Maybe I should say it that way.

需要展开的东西，但这就是论证的结构。这样可以吗？目前还有别的问题吗？对，所以我刚在说 Eisenstein 级数的整套理论。所以它真的像，另一个，我是说，换一种说法就是，如果你把正在发生的事情展开，在这个情形下它实际上归结为计算 Eisenstein 级数的常数项。所以它就像，就像，因为真正必须计算的地方，这个，这个图的交换性，这个常数项函子按定义会消灭一切尖点的东西，所以你真正关心的是这个图在那些本身就是 Eisenstein 的对象上的交换性。那么接下来你唯一能想到要做的就是真正计算 Eisenstein 的常数项，这足以做到它，但很难，因为它是 A 等于 A。A 等于 B。也许我该那样说。

**[00:24:06–00:25:04]** p18 · §5.2 · 题外

> for constant term Eisenstein. Yes, that's what, I mean, that's what this commutativity of this diagram is ultimately telling you. Yeah. But it's much harder to prove that at the level of functions. Yeah, so for me, for me it's the following phenomenon. So when you compute this constant term of Eisenstein series, there's some, like let's say in the principal case, so there's some, like, BUN-T and Bun_G, and there's some push-pull involving BUN-B. And so you end up looking at BUN-B times BUN-B over Bun_G. And this has a stratification by the vial group, which is looking at the generic relative position of the two reductions. And so in the world of functions, you basically split up into the different vial group pieces and do a certain calculation there. That makes sense here.

也就是常数项 Eisenstein。对，这就是，我是说，这就是这个图的交换性最终告诉你的。对。但在函数层面证明这一点要难得多。对，所以对我来说，对我来说是下面这个现象。那么当你计算 Eisenstein 级数的这个常数项时，会有一些，比如说在主情形下，那么会有一些，像是 BUN-T 和 Bun_G，还有一些涉及 BUN-B 的推拉。于是你最终会看 Bun_G 上的 BUN-B 乘 BUN-B。而这个东西有一个按 Weyl 群的分层，也就是看两个约化的一般相对位置。所以在函数的世界里，你基本上就拆成不同的 Weyl 群片段，在那里做某个计算。这在这里说得通。

**[00:25:04–00:25:42]** p18 · §5.2 · 题外

> Also, it works, but then you really have to worry about now the difference between a filtration and a direct sum. That's the problem. That's the problem. That's the nature of the problem. And that you didn't have to worry about at the level of functions. It didn't, yeah. Yeah, but somehow you're able to get around understanding the extension problem by just computing it on the Kac–Moody localized things where they don't really even...

而且，它行得通，但那时你就真的必须担心滤过与直和之间的差别了。那就是问题所在。那就是问题所在。那就是这个问题的本质。而这一点在函数层面你是不必担心的。它没有，对。对，但不知怎么的，你能够绕过对扩张问题的理解，办法就是只在那些 Kac–Moody 局部化的东西上计算它，而在那里它们甚至并不真的……

**[00:25:42–00:27:14]** p18 · §5.2 · 题外

> care about that extension problem. It's like a totally different way of approaching things. And maybe it's like, from a purist point of view, kind of like the wrong way of fixing the problem, but it gets the job done. So, yeah. But you do understand the filtration in the end? Okay, absolutely the answer is yes. induction on the rank, right?

关心那个扩张问题。这像是完全不同的处理方式。也许，从纯粹主义的角度看，这有点像解决问题的不正确方式，但它能把活干完。所以，对。不过你最后确实理解这个滤过了吧？好，答案绝对是肯定的。对秩做归纳，对吧？

**[00:27:14–00:28:50]** p18 · §5.2 · `thm:action-factors` · 构造

> Yep, yeah, sorry, so yeah, at this point I assume all. Other questions? Okay, so I'll comment briefly on 2 and 3. So for me, the idea is for 2... Okay, let me leave 2 and 3 to office hours. Is there some sense in which 3 implies 2? I don't think so. I mean, classically, if you have a vector bundle, you know. If you have a vector bundle, then you have a vector bundle. Yeah, yeah, yeah, but if you have like a D-module with regular singularities, it doesn't have to be a vector bundle. So, yeah, it's this kind of thing. And like, the, yeah, I mean, this looks as irreducible as like smooth, so I'm not even, like at the level of complexes, I don't care about the difference between coherences. Yeah, yeah. So, so the,

对，对，抱歉，那么，对，到这一步我就全都当作成立了。还有其他问题吗？好，那我简单评论一下 2 和 3。对我来说，想法是针对 2……好，我把 2 和 3 留到答疑时间吧。有没有某种意义下 3 蕴含 2？我不这么认为。我是说，经典地讲，如果你有一个向量丛，你知道。如果你有一个向量丛，那你就有个向量丛。对，对，对，但如果你有一个带正则奇点的 D-模，它不必是向量丛。所以，对，就是这类事情。而且，这个，对，我是说，这看起来和光滑一样不可约，所以我甚至，在复形的层面上，我不在乎各种凝聚层之间的差别。对，对。所以，所以那个，

**[00:28:50–00:29:48]** p18 · §5.2 · `thm:action-factors` · 构造

> uh yeah a little bit the the nature of this is like like what do you really do so what you show is that at the level like for two it's something like it amounts to showing that this functor if you go from like here and then um to QCoh of locus irreducible you want to say that that preserves compact objects and it turns out that you can just compute it on on Kac–Moody localized things, and then you get a formula for the result, and the formula involves these sort of opers, and it turns out that opers are kind of, they're proper over LocSys irreducible. So that's kind of where the two comes from. And the three is like, you know, in some sense you get from this whole Kac–Moody localisation theory some kind of

呃，对，稍微有一点，这个的本性就像是，你到底在做什么。所以你要说明的是，在层面上，对于 2，它大致相当于说明这个函子，如果你从这边出发，然后到 locus irreducible 的 QCoh，你想说它保持紧对象，而结果是你可以直接在 Kac–Moody 局部化的东西上算它，然后你得到结果的一个公式，这个公式涉及这些 oper，而结果发现 oper 是那种，它们在 LocSys irreducible 上是 proper 的。所以 2 大致就是从这儿来的。而 3 就像是，你知道，在某种意义下，你从这整套 Kac–Moody 局部化理论得到某种

**[00:29:48–00:30:26]** p18 · §5.2 · `thm:action-factors` · 构造

> formula for what this AG is and and you can like stare at this formula and what you hope is that it just tells you that AG is equal to O That was sort of basically the way people always wanted the argument to go. Unfortunately, it doesn't tell you this. It tells you that it's some kind of cohomology of some giant space of opers on the generic point of the curve with coefficients in its dualising sheaf. And it turns out that because the geometry of these spaces is so weird, that kind of pushforward is actually the same as the de Rham pushforward.

关于这个 AG 是什么的公式，然后你可以盯着这个公式看，你希望它就直接告诉你 AG 等于 O。那差不多就是人们一直希望论证走的那条路。不幸的是，它并不告诉你这一点。它告诉你的是，它是某种上同调，来自曲线上一般点处某个巨大的 oper 空间，系数取在它的对偶化层里。而结果发现，因为这些空间的几何太奇怪了，那种推前实际上和 de Rham 推前是一样的。

**[00:30:26–00:30:56]** p18 · §5.2 · `thm:action-factors` · 构造

> What was the pushforward you were actually looking at? Yeah, the pushforward was omega, like in the world of coherent sheaves, and it turns out that it's also the same as the like de Rham pushforward, and so in other words it's basically just the relative homology of the space of, this giant space of opers over LocSys, well, irreducible, and in particular it admits a flat connection with regular singularities, this kind of thing. That's the, those are the words I can say more about during office hours.

你实际在看的是哪个推前？对，推前是 omega，就像在凝聚层的世界里，而结果发现它也和 de Rham 推前一样，所以换句话说，它基本上就是那个巨大的 oper 空间在 LocSys 上——呃，不可约的——的相对同调，特别地它带有一个有正则奇点的平坦联络，这类东西。那就是，那些话我可以在答疑时间多讲一些。

**[00:30:56–00:32:10]** p18 · §5.2 · `rem:proof` · 注

> Okay, so let me take these three things as the input. But in particular, I'm never saying like, oh, well, you can just, okay, people who know the mottos around this Kac–Moody localisation will see that this is all very different from I think what you kind of might have imagined doing with that theory. Okay, so So let's proceed from here. So first is I'm going to claim that this AG irreducible is actually a vector bundle. So remember, a perfect complex is essentially a complex of vector bundles, at least locally. And so here I'm saying it's really just like it's a vector bundle, no cohomological shifts allowed, nothing like this.

好，那我把这三件事当作输入。但特别地，我从没说，哦，好吧，你直接就可以，好，那些了解这套 Kac–Moody 局部化口号的人会看到，这一切和我认为你可能想象的对那套理论的做法非常不同。好，那么我们就从这里继续。首先是，我要断言这个 AG irreducible 实际上是一个向量丛。所以记住，完美复形本质上就是向量丛的复形，至少局部上是这样。所以这里我说的是它真的就是一个向量丛，不允许上同调移位，诸如此类都不行。


## §5.1 Whittaker 系数

**[00:32:11–00:33:33]** p16 · §5.1 · `def:whittaker0` · 构造

> And so here's the... Well, there's various ways you can do this. You can do this actually directly with this theory of opers and Kac–Moody localisation, but I sort of like to do it a different way. So I need some quality of chalk at this point. OK. So it's enough to show that for every sigma, a local system... Let's say I take a... a local system really over the ground field that if I pull back and let's say this is irreducible if I take the fiber of this AG I want to show that this is in cohomological degree zero let's say I call this AG sigma and you can do this via some geometric representation theory

那么这里是……嗯，做这件事有各种办法。你其实可以直接用这套 oper 和 Kac–Moody 局部化的理论来做，但我比较喜欢用另一种方式做。所以这时候我需要一支质量好点的粉笔。好。那么只需说明，对每个 sigma，一个局部系统……假设我取一个……真的定义在基域上的局部系统，如果我拉回，并且假设这是不可约的，如果我取这个 AG 的纤维，我想说明它处在上同调次数零，假设我把这个叫作 AG sigma，而你可以通过某种几何表示论来做这件事

**[00:33:34–00:35:02]** p16 · §5.1 · `def:whittaker0` · 构造

> which is sort of fun. Okay, so what am I going to say? So if I take D modules on Bun_G and I kind of tensor over this category with fact, where this is like I sigma the pullback, so let me say that by definition this is my category of Hecke eigensheaves. and what we discussed last time was that basically because we're in this irreducible world and we can forget about Eisenstein objects because of that this category of Hecke eigensheaves is just isomorphic to the category of modules over this algebra where if I apply the forgetful functor here

这挺有意思。好，那我要说什么？所以如果我取 Bun_G 上的 D-模，然后在这个范畴上做张量〔?〕，这里这个就像是 I sigma，拉回，那么我说明，按定义这就是我的 Hecke 特征层范畴。而我们上次讨论过的是，基本上因为我们处在这个不可约的世界里，并且因此可以忘掉 Eisenstein 对象，这个 Hecke 特征层范畴就同构于这个代数上的模范畴，其中如果我把这里的遗忘函子

**[00:35:02–00:36:31]** p16 · §5.1 · `thm:coeff-ff` · 构造

> to vector spaces. This is the same as this functor of Whittaker coefficient. And I guess I don't need the eraser yet. I'll hide this also. OK, so now we'll get basically confused things a little bit. So this functor of, OK, so if I define this Hecke sigma, by our previous discussion, Hecke sigma, sort of I should say, it factors through Shv_Nilp because we said any Hecke-Eigen sheaf for sort of an actual for an actual local system, an actual K-point, really goes through this category of D-modules with nilpotent singular support. And so this

到向量空间，这就和 Whittaker 系数这个函子一样。我猜我还不需要板擦。我把这个也遮住。好，那么现在我们会把事情稍微搞混一点。所以这个函子，好，那么如果我定义这个 Hecke sigma，按我们之前的讨论，Hecke sigma，我该说，它穿过 Shv_Nilp 分解，因为我们说过任何 Hecke 特征层，对于一个真正的局部系统、一个真正的 K-点，确实穿过这个带幂零奇异支撑的 D-模范畴。所以这个

**[00:36:32–00:37:38]** p16 · §5.1 · `thm:coeff-ff` · 定理

> function of Whittaker coefficients is going to actually factor through here. And it turns out, so I guess at this point I'm going to use sort of repeatedly in various forms a result of Kevin Lin. So it turns out that this function of Whittaker coefficient actually is exact. on Shv_Nilp. There's some normalising cohomological shift to put here, but let's say I put the cohomological shift. So this is this idea that Whittaker coefficients are microstocks. So this is, I guess, due to me and Joachim, and then there's another proof due to Nadler and Taylor, and our approach

Whittaker 系数的函子实际上会从这里穿过分解。而结果发现，我猜在这一点上我要以各种形式反复使用 Kevin Lin 的一个结果。所以结果发现这个 Whittaker 系数函子实际上是正合的，在 Shv_Nilp 上。这里要放某个归一化的上同调移位，但就说我把这个上同调移位放上。所以这就是 Whittaker 系数是微茎这个想法。这个，我猜是我和 Joachim 的，然后还有 Nadler 和 Taylor 的另一个证明，而我们的方法

**[00:37:38–00:38:56]** p16 · §5.1 · `thm:coeff-ff` · 定理

> It's kind of a quick argument using some of this AGK-RRV theory plus Kevin's thesis. And moreover, it equals the functor I would call coefficient shriek. So this is using upper stars and lower shrieks. Okay, so what does that tell you now in terms of this AG? So this is sort of the geometric. Does this mean that there's some, sorry, does this mean that there's some kind of, like, something halfway between lower star and lower street for which you change the definition of Whittaker coefficient to that, then you wouldn't have any cohomological shifts? I definitely don't know how to say that, yeah. But you say it's equal, that equal is also up to cohomological shifts, yeah? That equal is also up to cohomological shifts. Okay, but you don't know if there's something halfway between where...

它是一个很快的论证，用到一些这种 AGK-RRV 理论加上 Kevin 的论文。而且，它等于我会叫作 coefficient shriek 的函子。所以这里用的是上星和下叹。好，那么在这个 AG 方面，这现在告诉你什么？所以这大致是几何的那部分。这是否意味着存在某个，抱歉，这是否意味着存在某种，像是下星和下叹之间的中间物，你把 Whittaker 系数的定义换成那个，然后你就不会有任何上同调移位了？我肯定不知道怎么说这个，对。但你说它相等，那个相等也是差上同调移位的，对吧？那个相等也是差上同调移位的。好，但你不知道是否存在某个介于之间的东西，在那里……

**[00:38:56–00:40:17]** p16 · §5.1 · `thm:coeff-ff` · 构造

> everything is just naturally in degree zero for me it is not easy to construct a natural transformation exactly between these two things but are the shifts in even degrees? the shifts are by even amounts, yeah well, I mean, again, it's one of these things you can normalise the shifts so that they disappear like, that doesn't The shifts don't bother me at all, it's just that you have to get the normalisations right once and for all. I don't know if that addresses your... Yeah, I think I just need to understand the details. But I'm not asking you to explain the details necessarily. Okay, so again, it's like the following sort of nature. So when you deal with this Poincaré sheaf, I think I gave an official definition, which is that you do like...

一切就都自然处在次数零。对我来说，恰好在两者之间构造一个自然变换并不容易。但这些移位是在偶数次数吗？移位是偶数量，对。嗯，我是说，又是这样，这是那种你可以把移位归一化掉、让它们消失的事情，那并不……移位完全不困扰我，只是你必须一劳永逸地把归一化搞对。我不知道这是否回答了你的……对，我想我只是需要理解细节。但我并不是要你一定解释细节。好，那么又是，它就像是下面这种性质。所以当你处理这个 Poincaré 层时，我想我给过一个正式定义，就是你要做像……

**[00:40:17–00:41:04]** p16 · §5.1 · `thm:coeff-ff` · 构造

> You take this exponential sheaf on A1, you star, pull it back to bun-n omega, and then you shriek, push it forward. So you can also take the IC sheaf here. So that gives you one possible room for cohomological shift. And I think in this business you also need an additional cohomological shift by the dimension of Bun_G. Those are the shifts. Okay, so you end up with this sort of picture.

你在 A1 上取这个指数层，做星，拉回到 bun-n omega，然后做叹，推前。所以你这里也可以取 IC 层。这样你就得到一个可能的上同调移位的余地。而且我觉得在这件事里你还需要额外按 Bun_G 的维数做一次上同调移位。这些就是那些移位。好，那么你最终得到这样一幅图景。


## §5.2 范畴化的几何 Langlands 等价

**[00:41:04–00:41:34]** p18 · §5.2 · `thm:action-factors` · 构造

> And so what does that tell us about this A-sigma now? So the first thing is that this category, so I have this forgetful functor down to vector spaces, and then it has this sort of left adjoint, which is given ultimately by kind of this object, this Poincare shriek, but kind of with, you force it to be a Hecke eigensheaf. That's what it kind of...

那么现在这关于这个 A-sigma 告诉我们什么？首先是，这个范畴，我有一个遗忘函子下去到向量空间，然后它有这个左伴随，最终是由这种对象给出的，这个 Poincare shriek，但带着，你强制它成为 Hecke 特征层。这就是它那种……

**[00:41:34–00:42:46]** p18 · §5.2 · `thm:action-factors` · 构造

> I guess, maybe I should say it a little bit more like this, but I'm saying that this is the same as this category of Hecke eigensheaves, which you can define using this Shv_Nilp, and then here's some kind of functor of Whittaker coefficient, and here's some Poincaré sheaf, but you should force it to actually be a Hecke eigensheaf by this sort of tensoring up procedure. And so, now this functor is t-exact, and so that's telling me that there's a t-structure on this category so that the forgetful functor is t-exact and so that implies that this I have a t-structure on this a g sigma modules so the forgetful functor is t-exact and so that automatically implies that this a g sigma is in degrees less than or equal to zero

我猜，也许我应该把它说得更像这样一点，但我要说的是，这和这个 Hecke 特征层的范畴是同一个东西，你可以用这个 Shv_Nilp 来定义它，然后这里是某种 Whittaker 系数的函子，这里是某个 Poincaré 层，但你应该通过这种「张上去」的操作强迫它实际上成为一个 Hecke 特征层。于是，现在这个函子是 t-正合的，所以这告诉我这个范畴上有一个 t-结构，使得遗忘函子是 t-正合的，于是这就蕴涵着，我这个 AG_σ-模上有一个 t-结构，遗忘函子是 t-正合的，于是这自动蕴涵着这个 AG_σ 处于小于等于零的次数。

**[00:42:46–00:43:53]** p18 · §5.2 · `thm:action-factors` · proof

> just, for example, if this is exact, then the left adjoint is right exact, and then you just, so that's, you run the composition and that has to be right exact. Then in addition, Kevin also shows that this Poincaré sheaf sheaf is equal to the sheaf Poincare star, again, up to some shifts, I'm not going to write it, but up to to Eisenstein error. So in other words, if you work in the cuspidal world, then this shriek-poncret sheaf, again defined using upper stars and lower shrieks, is the same as the star-poncret sheaf defined using upper shrieks and lower stars. And so if you think what this is saying in this case, this is going to say that

就比如说，如果这个是正合的，那么左伴随是右正合的，然后你就，于是那就是，你跑一遍复合，那必须是右正合的。然后另外，Kevin 还证明了这个 Poincaré 层——层——等于 Poincaré star 层，同样，是在差一些平移的意义下，我不打算把它写出来，但总之差一个 Eisenstein 误差。所以换句话说，如果你在尖点世界里工作，那么这个 shriek-Poincaré 层——同样是用上 * 下 ! 定义的——和用上 ! 下 * 定义的 star-Poincaré 层是同一个东西。那么如果你想想这在当前情形下说的是什么，它要说的是

**[00:43:53–00:45:15]** p18 · §5.2 · `thm:action-factors` · proof

> This forgetful functor actually has a right adjoint, which is given by its left adjoint. So sort of unwinding what all this is, what I'm going to say is this coefficient star is equal to this coefficient shriek, and this has a right adjoint, which is given by this star version of the Poincaré sheaf. and then this Poincare star is equal to this Poincare shriek for these irreducible sigmas. And so that tells you that this functor also has a right adjoint and then by exactly the same sort of logic that's, well, it's the right adjoint to the forgetful functor now and therefore it's left exact and so that gives you that this AG sigma has to be in degree zero.

这个遗忘函子实际上有右伴随，由它的左伴随给出。所以，把这一切展开来说，我要说的是：这个 coeff_* 等于这个 coeff_!，而它有一个右伴随，由 Poincaré 层的 star 版本给出。然后对于这些不可约的 σ，这个 Poincaré_* 等于这个 Poincaré_!。于是这就告诉你这个函子也有右伴随，然后按照完全同样的逻辑，嗯，它现在是遗忘函子的右伴随，因此是左正合的，于是这就给出这个 AG_σ 必须处在次数零。

**[00:45:16–00:46:03]** p18 · §5.2 · 题外

> Yes? Yep. Yeah, that's completely consistent. So, like, you can use Kac–Moody, you can use a bunch of things in the literature at this stage if you wanted to, to deduce that it was non-zero. So for me that's not like a big concern, but absolutely, for the way I'm presenting the discussion, it could be zero. Yeah. Oops. Okay. So now I want to...

是？对。对，这完全一致。所以，你可以用 Kac–Moody，在这个阶段如果你想的话，可以用文献里的一堆东西，来推出它是非零的。所以对我来说那不算什么大问题，但绝对地，按照我呈现这个讨论的方式，它可能是零。对。哎哟。好。那么现在我想……

**[00:46:04–00:47:13]** p18 · §5.2 · `rem:proof` · 注

> start using this so I'm going to use some kind of additional geometry of this moduli space of local systems so first I'm going to make one more assumption which is that if the genus of my curve is equal to 2 then I want G∨ to have has no SL2 factors In other words, we're basically reduced in the beginning to G being a simple group. That's not super hard to... Well, it's an adjoint group, so it's just a product of simple groups. And then I'm just saying that I want the group to not literally be PGL2 in the special case when the genus is equal to 2. I always think that this is really funny.

开始用这个，所以我要用到这个局部系统模空间的一些额外的几何。那么首先我要再作一个假设，就是：如果我的曲线的亏格等于 2，那么我希望 G∨ 没有 SL2 因子。换句话说，我们基本上在一开始就归约到 G 是单群的情形。那并不是特别难……嗯，它是一个伴随群，所以它只是单群的乘积。然后我只是说，我希望这个群在亏格等于 2 这个特殊情形下不要真的是 PGL2。我一直觉得这特别好笑。

**[00:47:13–00:48:41]** p18 · §5.2 · 题外

> argument doesn't work in this specific case um i mean basically in type a all the hard things were known already and i mean yeah so there are many possible arguments you can give but yeah like that's the way that we do it in in the paper yeah but like you could have done it using this um basically the ideas that were present in this like Frankl-Gaitsgory-Volinin project from many years ago. So those ideas are sufficient. I mean, like, what am I... I guess another way to think about what sort of problem... Another way to think about what we're struggling against here is the problem of showing that extracting Whittaker coefficients is fully faithful on the cuspidal category.

论证在这个特殊情形下不成立。嗯，我的意思是，基本上在 A 型里所有难的东西都已经知道了，而且，嗯，对，所以你可以给出很多种可能的论证，但，对，我们在论文里就是这么做的，对，但你本来也可以用这个，嗯，基本上就是很多年前那个 Frankl–Gaitsgory–Vilonen 项目里已有的那些想法。所以那些想法是够用的。我的意思是，我在……我猜，另一种看待这是哪类问题的……另一种看待我们在这里与之搏斗的东西的方式，就是把它看成证明「提取 Whittaker 系数」在尖点范畴上是全忠实的问题。

**[00:48:41–00:49:16]** p18 · §5.2 · 题外

> That was sort of known just since prehistory in the case of GL_n. So you can... Is this related? There's an approach to that problem without using Kac–Moody localisation. That's just the fully faithfulness of the Whittaker model. So due more or less to Piatetski-Shapiro, Shapiro, and Shalika. But you can... Frenkel, Gaitsgory, and Valona, and part of what they did was explain how to run those kinds of arguments in the geometric setup. And then...

在 GL_n 的情形，那可以说是自史前时代起就已知了。所以你可以……这相关吗？那个问题有一种不用 Kac–Moody 局部化的进路。那其实就是 Whittaker 模型的全忠实性。所以这或多或少归功于 Piatetski-Shapiro、Shapiro 和 Shalika。但你可以……Frenkel、Gaitsgory 和 Vilonen，他们所做的其中一部分，就是解释如何在几何设定里跑那类论证。然后……

**[00:49:16–00:50:27]** p18 · §5.2 · 题外

> Beraldo gave a sort of more souped-up modern treatment of that kind of problem that's less ad hoc and more related to these kinds of methods. Other questions? So in this case, the irreducible locus is not destroying any of the points, or is it? Correct, exactly. So that's, yeah, it's like connected, yeah. Okay. Okay, just I wonder, because here, the Hec category is defined in some way as a quotient, but there it's like a subcategory. So, the natural map is from D-module. You mean here? Yes. Yeah, okay, but this has a regular term, which is a similar style. But then the composition from Hec into D-module and then back to Hec is not an identity. That is correct. Yeah.

Beraldo 对那类问题给了一个更像是升级版的现代处理，没那么 ad hoc，跟这类方法关系更近。还有别的问题吗？那么在现在这个情形，不可约轨迹没有破坏掉任何点，还是说会？对，正是如此。所以那是，对，它是连通的，对。好。好，我只是想知道，因为在这里，Hecke 范畴在某种意义上被定义成一个商，但在那里它像是一个子范畴。那么，自然映射是从 D-模出发的。你是说这里？是。对，好，但这有一个正则项，是类似的风格。但从 Hecke 进入 D-模再回到 Hecke 的复合不是恒等。这是对的。对。

**[00:50:27–00:51:15]** p18 · §5.2 · 题外

> But I guess when I write this, this is what I first did with this operation. Yeah. It's not literally a quotient either. I want to be slightly careful about that. But it's just that there's these directions with the arrows. I mean... It's not a very gay quotient. Is that what you mean? That's not any kind of quotient. Well, isn't it a quotient in the same sense that, like, R going to R mod I is a quotient?

但我猜当我写下这个的时候，这就是我最初对这个操作所做的。对。它也不字面地是一个商。这一点我想稍微谨慎些。但只是说有这些带箭头的方向。我的意思是……它不是那种很〔?〕的商。你是这个意思吗？那不是任何一种商。嗯，难道它不是一个商吗，在比如说 R 到 R mod I 是商这个意义上？

**[00:51:15–00:51:47]** p18 · §5.2 · 题外

> Which, okay. Or is it? Yeah, that's a good picture for what it looks like, yeah. Like, I would picture it as sort of like, there's this category of D-modules on Bun_G, it's some kind of category that like lives over this moduli space of local systems, and these Hecke eigensheaves are like the fibre at the point. And so, you can sort of both restrict, and you can also induce in this setup.

这，好。还是说它是？对，这是对它看起来是什么样的一幅好图景，对。比如说，我会把它想象成这样：有 Bun_G 上 D-模的这个范畴，它是某种生活在这个局部系统模空间之上的范畴，而这些 Hecke 特征层就像是那个点上的纤维。于是，在这个设定里你既可以作限制，也可以作诱导。

**[00:51:51–00:53:31]** p18 · §5.2 · `rem:proof` · 定理

> Okay, so then the inputs are the following. Well, okay, I didn't need this assumption for the first thing. This space of this LocSys_{G∨} is a classical LCI, which is equivalent to classical in quasi-smooth. So this phrase classical means that O is in cohomological degree zero. And this is due, I think, to Beilinson and Drinfeld. It uses flatness of the Hitchin map plus, what did I want to say? Y plus anything. Oh, plus the generation. No. The generation. It's very different from saying that the tangent complex is in one degree. That's not what I'm saying.

好，那么输入是下面这些。嗯，好，第一件事我并不需要这个假设。这个 LocSys_{G∨} 空间是一个经典 LCI，它等价于 quasi-smooth 意义下的经典。所以「经典」这个说法意思是 O 处于上同调次数零。而我认为这归功于 Beilinson 和 Drinfeld。它用到 Hitchin 映射的平坦性，再加上，我想说什么来着？Y 加任何东西〔?〕。哦，再加上生成。不。是生成。这和说切复形处于一个次数是非常不同的。我不是在说那个。

**[00:53:36–00:54:14]** p18 · §5.2 · `rem:proof` · 定理

> Like, locus itself, just by deformation theory, in the case of, again, a semi-simple group, locus irreducible is just smooth. That's what the deformation theory gives you. But, yeah, but, I mean, it's a funny situation, actually. So this, like, this implies the corresponding Betti assertion, and I really don't know a direct argument for the Betti assertion.

比如，这个轨迹本身，仅凭形变理论，在——同样地——半单群的情形，不可约轨迹就是光滑的。这就是形变理论给你的东西。但，对，但，我的意思是，其实这是个好笑的情形。所以这个，它蕴涵相应的 Betti 断言，而我真的不知道 Betti 断言有什么直接的论证。

**[00:54:16–00:54:46]** p18 · §5.2 · `rem:proof` · proof

> This argument really uses this degeneration from de Rham to Higgs in an essential way. Excuse me, what's the claim here? Is the claim equivalence itself, or are you claiming that... Okay, so let me say, this quasi-smooth is some deformation theoretic condition that's extremely easy to check, and it just falls out in this case. It's basically the fact...

这个论证本质性地用到了从 de Rham 到 Higgs 的这个退化。抱歉，这里的论断是什么？论断是等价本身，还是你在断言……好，那我说一下，这个 quasi-smooth 是某种形变理论的条件，极其容易验证，在这个情形里它就直接掉出来了。它基本上就是那个事实……

**[00:54:46–00:55:16]** p18 · §5.2 · `rem:proof` · proof

> In this case, it amounts to the fact that if you take like de Rham cohomology on a curve, it lives in degrees 0, 1, and 2. So that's what the quasi-smoothness amounts to in this case. Very, very easy to check condition in derived algebraic geometry. And then there's this much more subtle assertion, which is related to a kind of like flatness. Like you could say it's that locus is flat over a point as a kind of equivalent formulation. And that's the statement that it's classical, that the structure sheath lives in cohomological degree 0.

在这个情形里，它归结为这样一个事实：如果你取曲线上比如说 de Rham 上同调，它处在次数 0、1、2。这就是 quasi-smooth 性在这个情形里所归结的东西。在导出代数几何里极其、极其容易验证的条件。然后还有这个微妙得多的断言，它和某种平坦性有关。你可以说，「这个轨迹在一点上是平坦的」作为一种等价的说法。而那正是「它是经典的」这个陈述，即结构层处在上同调次数 0。

**[00:55:21–00:56:03]** p18 · §5.2 · 题外

> And, yeah. Other questions? I guess I'm... And that uses this hypothesis that if G equals 2, then G checkers... No, no, it doesn't use this, yeah. Not used so far. But it does use that G is greater than or equal to 2? It does use that the genus is at least 2. Yep, that's right. One kind of picture you can have is the following. Well, I guess...

而且，对。还有别的问题吗？我猜我……这里用到了这个假设：如果 G 等于 2，那么 G 的〔?〕……不，不，它没用这个，对。到目前为止没用。但它确实用到 G 大于等于 2？它确实用到亏格至少是 2。对，没错。你可以有的一种图景是这样的。嗯，我猜……

**[00:56:04–00:57:04]** p18 · §5.2 · `rem:proof` · proof

> maybe let me come back slightly to this but what you should think is that there's sort of the cotangent space to Bun_G in general and then there's the Hitchin base in general and this moduli of Higgs bundles is always flat over the Hitchin base but under this assumption that the genus is at least two and that the group is semi-simple that's exactly the hypothesis for the Hitchin base to be classical The Hitchin base involves some kind of R-gamma of, like, some differentials, and you want to make sure you don't see R-gamma of O, and you want to make sure that omega is ample, so that the cohomology finishes. Just in full generality, yeah, and then the sort of obvious fact is that the Hitchin... There's a subtle assertion, which is the flatness, and then there's an obvious assertion, which is that genus at least two and semi-simple means that the Hitchin base is...

也许让我稍微回到这一点上，但你应该想的是：一般地有 Bun_G 的余切空间，然后一般地有 Hitchin 基，而这个 Higgs 丛的模叠总是平坦于 Hitchin 基之上；但在亏格至少为 2 且群半单这个假设下，这恰好就是 Hitchin 基成为经典对象的假设。Hitchin 基涉及某种 R-gamma，比如某些微分的 R-gamma，而你要确保看不到 O 的 R-gamma，还要确保 omega 是丰沛的，这样上同调才会终止。就是在完全一般的情形下，对。然后那个比较显然的事实是，Hitchin……有一个微妙的断言，就是平坦性；然后有一个显然的断言，就是亏格至少为 2 加上半单意味着 Hitchin 基是……

**[00:57:04–00:58:42]** p18 · §5.2 · `rem:proof` · proof

> classical, which is just staring at the formulas. Oh, I still have this board. The next assertion is that if I take these reducible local systems instead of LocSys G∨, this has codimension greater than or equal to 2. So this really uses our new hypothesis. And I'll explain the proof of this later if there's time. It's kind of fun. The third thing is that locus irreducible is simply connected. So this gets to your question about whether this is just a whole bunch of points. It's not. In particular, it's connected. And even more, it's simply connected. And let's see, I mean, for example, in the Betti sense, which is why that's where the regular singularities enters in.

经典的，这就是盯着公式看。哦，我还在用这块黑板。下一个断言是：如果我取这些可约局部系统而不是 LocSys G∨，那它的余维大于等于 2。所以这真的用到了我们的新假设。如果有时间，我稍后会解释这个的证明。还挺好玩的。第三件事是：不可约轨迹是单连通的。所以这就回答了你那个问题：这是不是就一堆点。不是的。特别地，它是连通的。而且更进一步，它是单连通的。然后让我想想，我是说，比如在 Betti 意义下，这也正是正则奇点进来的地方。

**[00:58:45–01:00:00]** p18 · §5.2 · `rem:proof` · proof

> And this also uses our hypothesis. LocSys itself? LocSys is, no, it actually has multiple connected components. So for example, for, well, for PGL2, for example, like if you have a PGL2 bundle, the moduli space breaks up into two components, just like... But beyond this? Beyond this, then it, outside of the case of elliptic curves, yes. So this was shown by Beilinson and Drinfeld that they computed the irreducible components, which are also the same as the connected components of LocSys, and are also the same as the connected components of Bun_G for a semi-simple group. In the case of semi-simple groups, yeah.

而这也用到我们的假设。LocSys 本身呢？LocSys 是，不，它实际上有多个连通分支。所以比如，嗯，对 PGL2 来说，比如如果你有一个 PGL2 丛，这个模空间会分裂成两个分支，就像……但在这之外呢？在这之外，那么它，除了椭圆曲线的情形，是的。这是 Beilinson 和 Drinfeld 证明的：他们算出了不可约分支，而这些不可约分支同时也等于 LocSys 的连通分支，也等于半单群的 Bun_G 的连通分支。在半单群的情形下，对。

**[01:00:01–01:01:06]** p18 · §5.2 · 题外

> But does that match up under Langlands, or does Langlands do something funny? But that doesn't parse, because under Langlands it's G versus G∨, whereas now I'm doing this crazy thing of mapping LocSys to Bun_G, which is not something you want to necessarily think about in Langlands. G∨ and G∨. G∨ and G∨, yep, that's right, yeah. Instead, the decomposition into connected components on one side is about the action of the centre on the other side, so like BZ, X on BG, and it's, yeah. Okay, so with these things in mind, the argument's pretty easy, so let me take J to be the embedding of irreducible local systems into all local systems, and let me take I

但这在 Langlands 下对得上吗，还是 Langlands 会搞出什么古怪的东西？但这句话说不通，因为在 Langlands 下是 G 对 G∨，而我现在在做这件疯狂的事：把 LocSys 映射到 Bun_G，这不是你在 Langlands 里必然会去想的东西。G∨ 和 G∨。G∨ 和 G∨，对，没错，对。相反，一边的连通分支分解对应的是另一边的中心的作用，比如 BZ, X 作用在 BG 上，而且，对。好，那么有了这些，论证就相当容易了。所以让我把 J 取成不可约局部系统到所有局部系统的嵌入，再让我取 I

**[01:01:06–01:02:23]** p18 · §5.2 · `rem:cohnilp` · 构造

> to be the complement of reducible local systems. So what I'm going to do is consider AG mapping to this J lower star of AG irreducible. And then this has a kernel just, I don't know, I would write it like this, but this is like local cohomology of AG along this closed. And what we're going to do is just sort of, and this is an exact triangle, and we're just going to stare at this diagram a little bit. So the first thing is that this AG irreducible is a vector bundle with a flat connection with regular singularities.

取成可约局部系统的补。所以我要做的是考虑 AG 映射到 J 下星作用在 AG 的不可约部分（AG irreducible）上。然后这个有一个核，就是，我不知道，我会这样写，但这差不多是 AG 沿着这个闭子概形的局部上同调。而我们要做的就是稍微，这是一个正合三角，我们就盯着这个图看一会儿。所以第一件事是：这个 AG 的不可约部分是一个带正则奇点平坦联络的向量丛。

**[01:02:24–01:02:55]** p18 · §5.2 · `rem:proof` · 定理

> Our assumption C plus Riemann-Hilbert implies that AG irreducible is now isomorphic to O on this moduli space of irreducible local systems direct some number of times. Of course, we hope to prove that this integer n is equal to 1. And let's say this is an isomorphism as quasi-coherent sheaves. So I don't really care where the flat connection with regular singularities came from. I'm not including it in the assertion, but that's the...

我们的假设 C 加上 Riemann–Hilbert 对应，意味着 AG 的不可约部分现在同构于这个不可约局部系统模空间上的 O 直和若干次。当然，我们希望证明这个整数 n 等于 1。就设这是作为拟凝聚层的同构。所以我其实不太在乎那个带正则奇点的平坦联络是从哪来的。我没有把它放进断言里，但那正是……

**[01:02:55–01:04:47]** p18 · §5.2 · 题外

> thing I need. Questions there? Yeah, I guess maybe let me make one additional comment about the C, but it's sort of like the, what was it? From C? Oh, okay, so if you have a vector bundle with flat connection and regular singularities, so that on any complex algebraic variety, for example, that That corresponds to a representation of the fundamental group. In this case, the fundamental group I'm saying is trivial. Let's say on any smooth variety or smooth stack. In this case, the fundamental group is trivial. Therefore, this vector bundle with connection had to just be isomorphic to O, direct some number of times with itself, and the connection has to be trivial. Does that answer your question?

我需要的东西。那里有问题吗？对，我猜也许让我就 C 再补一句评论，但它有点像那个，是什么呢？来自 C？哦，好。那么如果你有一个带平坦联络和正则奇点的向量丛，那么例如在任何复代数簇上，它对应基本群的一个表示。在这个情形里，我说的基本群是平凡的。就说在任何光滑簇或光滑叠上。在这个情形里，基本群是平凡的。因此，这个带联络的向量丛就只能同构于 O 直和自身若干次，而联络必须是平凡的。这回答了你的问题吗？

**[01:04:48–01:05:56]** p18 · §5.2 · `rem:proof` · 注

> I think that there's so there's a perspective on it due to Dario Beraldo I guess and this is also something which isn't necessarily I think when he was Okay, so the statement is that if you, okay, there's this derived geometric Satake isomorphism, and in a suitable sense, this Langlands functor you can prove is compatible with derived geometric Satake, and you can ask kind of like what extra structure does that tell you on this AG, like if you interpret that statement in terms of this AG, and it turns out some combination of

我觉得，这里有一个关于它的视角，我想是归功于 Dario Beraldo 的；而这也是某种未必，我觉得当他……好，那么陈述是这样的：如果你，好，有这个导出的几何 Satake 同构，而在适当的意义下，你可以证明这个 Langlands 函子是兼容于导出几何 Satake 的；那么你可以问，这告诉你这个 AG 上有什么额外的结构，比如如果你把这个陈述用这个 AG 来解释的话。结果发现是某种组合，来自

**[01:05:56–01:06:57]** p18 · §5.2 · `rem:proof` · 注

> results due to Dario and Nick Rozenblyum. And then probably you need a little bit of extra work that's not in the literature, but that all would tell you that there is a connection on this. That would give you the flat connection. So you can think of that flat connection as encoding the equivariance with respect to this derived Satake. Yeah, and there's this funny situation where the formulation of derived Satake actually sort of took a long time to manifest in the de Rham setting, and so Dario proved this kind of principle in the Bedi setting, but now there is a definition in the de Rham setting, and so someone should do a little bit of work to really make sure that it does the things that we say it does. But, yeah.

来自 Dario 和 Nick Rozenblyum 的结果。然后大概还需要一点文献里没有的额外工作，但这些都会告诉你这上面有一个联络。那就会给你这个平坦联络。所以你可以把这个平坦联络看作是在编码关于这个导出 Satake 的等变性。对，而且这里有个有趣的情况：导出 Satake 的表述实际上过了很久才在 de Rham 情形里显现出来，所以 Dario 是在 Betti 情形里证明这类原理的，但现在 de Rham 情形里有了定义，所以应该有人做一点工作，真正确保它确实做了我们所说它该做的事。但是，对。

**[01:06:58–01:07:31]** p18 · §5.2 · `rem:proof` · 注

> Yeah, but from that point of view, it's not obvious, for example, that it has regular singularities. Yeah. Yeah. In fact, it's... I'm not... The proof we have of this result uses the fact that affine spaces are simply connected. Yeah, but that's not true in the de Rham world, but it might... I just, I don't know. It might be the space of local systems is actually simply connected in the de Rham sense also. And then you don't need to worry about the regular singularities.

对，但从这个视角看，比如它是否有正则奇点，并不是显然的。对。对。事实上，它是……我不……我们对这个结果的证明用到了仿射空间是单连通的这个事实。对，但那个在 de Rham 世界里不成立，不过它可能……我只是，我不知道。可能局部系统的空间在 de Rham 意义下实际上也是单连通的。那样的话你就不必操心正则奇点了。

**[01:07:32–01:08:52]** p18 · §5.2 · `rem:proof` · 注

> that's like something I should maybe be more cautious before saying in a talk but it might be false for trivial reasons but I don't I don't see see it okay other questions comments okay so that's the sort of structure of this AG irreducible now we see that it has this very very simple structure and now okay so Now, using this theory of Eisenstein series, this is isomorphic to this. This local cohomology of AG is the same as the local cohomology of O, because these two are isomorphic when you restrict to the locus of reducible local systems, let's say, by the Eisenstein theory.

这差不多是我在报告里说之前也许该更谨慎一点的东西，但它可能因为平凡的理由就是错的，但我不，我看不出来。好，其他问题、评论？好，那么这就是这个 AG 的不可约部分的结构，现在我们看到它有这个非常非常简单的结构，现在好，那么现在，用这个 Eisenstein 级数的理论，它同构于这个。AG 的这个局部上同调与 O 的局部上同调相同，因为当你限制到可约局部系统的轨迹上时，这两个是同构的，就说，靠 Eisenstein 理论。

**[01:08:52–01:09:26]** p18 · §5.2 · `rem:cohnilp` · 构造

> We call the following, so on any Cohen-Macaulay variety, say Y, with I from Z into Y closed, if you do the local cohomology of OY, this is in cohomological degrees greater than or equal to the codimension of Z.

我们记下下面这个：在任何 Cohen–Macaulay 簇，比如 Y 上，设 I 是从 Z 到 Y 的闭嵌入所对应的理想，如果你做 O_Y 的局部上同调，那么它位于上同调次数大于等于 Z 的余维的那些次数里。

**[01:09:33–01:11:22]** p18 · §5.2 · `rem:cohnilp` · 构造

> So now, for us, what's happening is the local cohomology of O of LocSys_{G∨} is in degrees greater than or equal to 2, and I guess that's by B, is that right? Well, by A and B. So B gives me the codimension, A says that locus is Cohen-McAuley. That's like the definition of Cohen-McAuley. But I just emphasise that at this point, in some sense, you're really using some honest commutative algebra. So this is something, some kind of general derived algebraic geometry stuff, but the fact that LCI implies Cohen-Macaulay, well, I mean, I would say it's outside the, I mean, I don't know, it depends how you interpret it, but for me it's outside the world of derived algebraic geometry. It's kind of just in classical algebraic geometry.

所以现在，对我们来说，发生的是：LocSys_{G∨} 的 O 的局部上同调位于次数大于等于 2 的部分，我猜这是靠 B，对吧？嗯，靠 A 和 B。所以 B 给我余维，A 说那个轨迹是 Cohen–Macaulay 的。这差不多就是 Cohen–Macaulay 的定义。但我要强调，到这一步，某种意义上你确实在用一些实打实的交换代数。所以这是某种一般的导出代数几何的东西，但 LCI 蕴含 Cohen–Macaulay 这个事实，嗯，我是说，我会说它在……之外，我是说，我不知道，这取决于你怎么理解，但对我来说它在导出代数几何的世界之外。它差不多就在经典代数几何里。

**[01:11:23–01:12:23]** p18 · §5.2 · `rem:proof` · proof

> Okay, so then we're done. So what does that imply? So that implies that this map from AG into this J lower star of AG irreducible is an isomorphism on H0. I guess H0 of this AG is isomorphic to H0 of this J-lower star of AG irreducible. Or just the same, if I take H0 of global sections of AG, now this is isomorphic to H0 of global sections of this AG irreducible. This we computed was K last time, and this now is just H0 of global sections of O direct sum.

好，那么我们就做完了。那么这蕴含什么？那么这蕴含：从这个 AG 到这个 J 下星作用在 AG 的不可约部分上的映射，在 H0 上是同构。我猜这个 AG 的 H0 同构于这个 J 下星作用在 AG 的不可约部分上的对象的 H0。或者干脆一样地说，如果我取 AG 的整体截面的 H0，现在这同构于这个 AG 的不可约部分的整体截面的 H0。这个我们上次算过是 K，而现在这就只是 O 直和

**[01:12:23–01:13:30]** p18 · §5.2 · `rem:proof` · proof

> n many times. And, well, the only way that this can, how should I say, this contains a copy of K direct sum n, and so that implies that n is equal to 1, first of all. I lost my eraser. What did I do with it? I keep putting it in all these weird places. Okay. So that implies that n is equal to 1. and that implies that this AG irreducible is isomorphic to O irreducible and now what we need to show is that our actual map eta from O irreducible to AG irreducible which is isomorphic sort of abstractly to O

n 次。而且，嗯，这唯一可能的方式，该怎么说呢，这个包含 K 直和 n 的一个拷贝，所以这就蕴含 n 等于 1，首先。我橡皮丢了。我把它放哪儿了？我老是把它塞在这些奇怪的地方。好。所以这就蕴含 n 等于 1。而这就蕴含这个 AG 的不可约部分同构于 O 的不可约部分，而现在我们需要证明的是，我们从 O 的不可约部分到 AG 的不可约部分的这个实际的映射 eta——后者抽象地同构于 O——

**[01:13:33–01:14:04]** p18 · §5.2 · `rem:proof` · proof

> isomorphic as quasi-coherent sheaves we need to show that this map is an isomorphism and for example you can restrict to any sigma in locus this you check irreducible and then we have a map of algebras from K to a one-dimensional algebra this AG sigma and so that implies it's an isomorphism

作为拟凝聚层同构——我们需要证明这个映射是同构。比如你可以限制到 locus 里的任意一个 sigma，这个你检查一下，是不可约的，然后我们有一个从 K 到一维代数的代数映射，这个 AG sigma，所以这就蕴含它是同构。

**[01:14:12–01:14:49]** p18 · §5.2 · `rem:proof` · proof

> In other words, kind of clearly, once we were here, we're basically done, but just to say, you could worry about whether your initial, I mean, you should worry about whether your initial map was an isomorphism, but I'm just saying, actually, that was forced on you. Yeah. So, okay, that's the way the argument goes. Any questions? Would there be a way to prove that n is equal to 1 by using information from the reducible?

换句话说，挺清楚的，一旦走到这里，我们基本上就做完了，不过只是说一下，你可能会担心你一开始那个——我是说，你确实该担心你一开始那个映射是不是同构，但我要说的是，其实那是被逼出来的。对。所以，好，论证就是这么走的。有问题吗？有没有办法利用来自可约的……的信息来证明 n 等于 1？

**[01:14:50–01:16:15]** p18 · §5.2 · `rem:proof` · proof

> local systems, or do you really need to compute the global sections? I would say we did just prove it using information on the reducible local systems. Yeah, that's exactly the picture I have in mind for this. Yeah, I mean, like in terms of kind of, I have the following picture in terms of sort of vague. analogies with like spectral theory or something. So what are we trying to do? So we're trying to compute this AG. And I explained last time that that amounts to computing Homs from this Poincaré sheaf to some Hecke functor applied to the Poincaré sheaf. That's like the information that's in here. And then I'm saying the following. So there's this sort of statement that global sections of AG is equal to scalars. So this is kind of the idea that we can compute that.

局部系统的——还是说你真的需要算整体截面？我会说，我们刚刚正是用可约局部系统上的信息证明了它。对，那正是我心里为这个设想的那幅图景。对，我是说，就那种，我有一个下面这样的图景，靠的是跟谱理论之类东西的某种模糊类比。那么我们在试图做什么？我们在试图算这个 AG。我上次解释过，那归结为算从这个 Poincaré 层到某个 Hecke 函子作用在 Poincaré 层上所得的 Hom。那就是这里头包含的信息。然后我说的是下面这个。有这么个陈述：AG 的整体截面等于标量。所以这大致就是我们可以把它算出来的那个想法。

**[01:16:15–01:16:41]** p18 · §5.2 · `rem:proof` · proof

> So maybe you think of that as an inner product between Poincare and Hecke applied to Poincare. Then I'm saying that we can, that's hard to access directly, but if you integrate over all the possible Hecke functors, that's easy to calculate. You just get sort of one as the result. And now, integrate over all the possible Hecke functors, that's sort of integrating over this moduli space of local systems. So then I have this.

所以也许你可以把它想成 Poincaré 与 Hecke 作用在 Poincaré 上之间的一个内积。然后我说的是，我们可以——那很难直接触及，但如果你对所有可能的 Hecke 函子积分，那就容易算了。你得到的结果差不多就是 1。而现在，对所有可能的 Hecke 函子积分，那差不多就是在这个局部系统的模空间上积分。于是我就有了这个。

**[01:16:41–01:18:21]** p18 · §5.2 · `rem:proof` · proof

> That's the sort of vague picture I have. In reality, you need all of this kind of extra stuff about like a connection and blah blah blah in order to make the argument go through. Other questions? I'm using that throughout, so I guess last time, basically in order to say that O being the same as this AG was sufficient for geometric Langlands, that it's really essential that the Poincaré sheaf essentially generates the category under the Hecke action. Okay, my question is how do you show this map is not zero? This map? Yes. So I'm saying it's because it's a map of algebras. Ah, okay.

这就是我有的那幅模糊图景。实际上，你需要所有这些关于联络之类的额外东西，等等等等，才能让论证走通。还有别的问题吗？我自始至终都在用这一点，所以我猜上次，基本上，为了说 O 和这个 AG 相同对几何 Langlands 是充分的，Poincaré 层在 Hecke 作用下本质上生成这个范畴这一点是真正关键的。好，我的问题是，你怎么证明这个映射不是零？这个映射？对。我说是因为它是代数的映射。啊，好。

**[01:18:21–01:19:42]** p18 · §5.2 · 题外

> If you have a one-dimensional associative algebra, the unit map was an isomorphism. Do you plan to talk about Kac–Moody localisation? I am going to do office hours at 3.30 today about it. Yeah, so what I do want to say is just, I don't know, I think that this calculation of B is sort of fun. It's very similar to the calculation for C, and so I just sort of want to explain B, so that we'll...

如果你有一个一维结合代数，单位映射就是同构。你打算讲 Kac–Moody 局部化吗？我今天 3:30 会就这个开答疑时间。对，所以我确实想说的只是，我不知道，我觉得这个 B 的计算挺有意思的。它跟 C 的计算非常像，所以我就想讲讲 B，这样我们就能……

**[01:19:42–01:21:12]** p18 · §5.2 · `rem:concrete` · 注

> Maybe get a feeling for where some of the hypotheses come from. So first I want to give some kind of generalities and some kind of part of commutative algebra. So let me say a derived scheme is quasi-smooth. First of all, derived scheme of finite type over a field. really lots of people know this but if the tangent complex of S is kind of in degrees zero and one and what I really mean is well it has tor amplitude zero one and maybe the the so this is tangent complex another way to say it is that the the

……也许能对某些假设是从哪来的有点感觉。那么首先我想讲一些一般性的东西，还有交换代数里的某部分。那么让我说，一个导出概形是拟光滑的。首先，域上的有限型导出概形。真的，很多人都知道这个，但如果 S 的切复形差不多在 0 次和 1 次——我真正的意思是，嗯，它的 tor 振幅是 0、1，也许那个——所以这就是切复形，另一种说法是，那个——

**[01:21:13–01:21:46]** p18 · §5.2 · `rem:concrete` · 注

> So, I guess I'll put almost finite type. Another way to say it is that the fibres of this tangent complex are just in degrees 0 and 1. So you said you don't know a direct proof in the Betti setting for this fact that LSG check is classical. Is it? So it's not just a consequence of the k-pi-1 property for the curve? For the curve? Yeah. No. Because wouldn't that say that if you took the...

所以，我猜我会写「几乎有限型」。另一种说法是，这个切复形的纤维就只在 0 次和 1 次。所以你说你在 Betti 设定下不知道这个事实——LSG check 是经典的——的直接证明。是吗？所以它不只是曲线的那条 k-pi-1 性质的推论？对曲线？对。不是。因为那难道不会说明，如果你取那个……

**[01:21:46–01:23:08]** p18 · §5.2 · `rem:concrete` · 注

> Yeah. For example, it's not true for G_m. Like, for the group G_a, this moduli space of local systems is kind of just the cohomology of the variety with a shift. So in particular, there's a contribution in degree one. G_m kind of just looks like an exponentiated version of this. and then SL2 looks like a kind of non-abelian version of this picture but miraculously it's kind of in some sense it's in purely in degrees minus one and zero um so um uh I called it S uh god I regret that okay for S um quasi-smooth um there's two invariants I can attach so I'm going to talk about um uh

对。比如，对 G_m 它就不成立。就像，对群 G_a 来说，这个局部系统的模空间差不多就只是这个簇的上同调带一个平移。所以特别地，在 1 次有一个贡献。G_m 差不多看起来就是这个的指数化版本。然后 SL2 看起来像是这幅图景的某种非阿贝尔版本，但奇迹般地，它在某种意义上纯粹处在 -1 次和 0 次。嗯，所以，嗯，呃，我把它叫 S，呃，天哪，我后悔了，好，对 S，嗯，拟光滑，嗯，有两个不变量我可以附上去，所以我要讲的是，嗯，呃

**[01:23:11–01:24:33]** p18 · §5.2 · `rem:concrete` · 注

> The Krull dimension of S, which is just, it's like Krull dimension as you know it. It's the largest sequence of irreducible, nested sequence of irreducible subschemes that you can find. It doesn't have anything to do with derived algebraic geometry, it's just this like coarse measure of size. And then there's also the virtual dimension of S, and this is by definition the Euler characteristic of the tangent complex. And... Sorry, but is S here a stack or a scheme? It's not going to make a difference. Okay, but maybe I don't know what S red and stuff means for stack. So the Krull dimension of a stack is like you choose a smooth cover of it, and then it's just the difference of the dimension of the fibers and the dimension of stacks. Okay, thanks.

S 的 Krull 维数，这个就是，它就像你们所知道的那种 Krull 维数。它是你能找到的最长的不可约——嵌套的不可约子概形序列。它跟导出代数几何没有任何关系，它只是这种粗糙的大小度量。然后还有 S 的虚拟维数，按定义这就是切复形的 Euler 特征。还有……抱歉，但这里 S 是一个叠还是一个概形？这不会有区别。好，但也许我不知道 S red 之类的东西对叠来说是什么意思。所以叠的 Krull 维数是这样的：你选它的一个光滑覆盖，然后它就只是纤维的维数跟叠的维数之差。好，谢谢。

**[01:24:36–01:25:48]** p18 · §5.2 · `rem:concrete` · 注

> So all of the properties I'm going to say reduce immediately to the situation of varieties. So that's why I'm not... I would say cohomological. So, yeah. I mean, if you take the fibers of the tangent complex... Okay, so what commutative algebra tells you... is that you can think about that this S is classical if and only if the Krull dimension of S is equal to the virtual dimension of S. So I think of it as, so let's, I mean, first of all, under this hypothesis that S is, okay, so if S is quasi-smooth, then that implies that you have this

所以我要说的所有性质都直接归约到簇的情形。所以这就是为什么我不……我会说是上同调的。所以，对。我是说，如果你取切复形的纤维……好，那么交换代数告诉你的是……你可以认为这个 S 是经典的，当且仅当 S 的 Krull 维数等于 S 的虚拟维数。所以我把它想成，那么让我们，我是说，首先，在 S 是——这个假设下，好，所以如果 S 是拟光滑的，那么这就蕴含你有这个

**[01:25:48–01:26:17]** p18 · §5.2 · `rem:concrete` · 注

> this condition. So I think of this virtual dimension as something which is kind of easy to calculate for moduli spaces, for example. So imagine your s came up as some kind of moduli space, then of course you can compute the virtual dimension. I mean, that's just, it's like, of course it's a joke. I'm sure someone's going to come and tell me that there are many examples where that's not true. But for the kinds of things that come up in this business, this number is usually very easy to calculate. On the other hand, knowing the Krull dimension of a moduli space is like,

这个条件。所以我把这个虚拟维数想成那种，比如说，对模空间来说挺容易算的东西。所以想象你的 S 是作为某种模空间出现的，那你当然可以算虚拟维数。我是说，那只是，就像，当然这是个笑话。我肯定有人会跑来告诉我，有很多例子这并不成立。但在这套行当里出现的那类东西中，这个数通常非常容易算。另一方面，知道一个模空间的 Krull 维数就像，

**[01:26:17–01:26:52]** p18 · §5.2 · `rem:concrete` · 注

> A very, very significant thing. It really tells you something about kind of like how big that moduli space just physically is. It's like about constructing actual objects and not just about the deformation theory of those objects. No? Could you have some derived structure on the boundary on some closed subsec? No. If it's quasi-smooth, then that can't... That's what this is saying.

非常非常重要的一件事。它真的告诉了你一些东西：那个模空间实际上到底有多大。它关乎的是构造真正的对象，而不只是这些对象的形变理论。不是吗？能不能在边界的某个闭子概形上带有导出结构？不能。如果它是拟光滑的，那就不可能……这就是这句话在说的。

**[01:26:56–01:27:53]** p18 · §5.2 · `rem:concrete` · 注

> So, I mean, if, like, okay, if you think about it, a local model for this quasi-smooth kind of derived algebraic variety, derived algebraic scheme, derived scheme, let's say, is that you take, like, an affine space mapping to an affine space by a polynomial map, and you take the fibre over zero. And I'm saying that, so being classical is essentially that that map is flat near zero. I'm saying that you can check flatness of a map between smooth varieties just using the Krull dimension of the fibre. This can be flat, that map, if only if the Krull dimension of the fibre was the expected dimension. So this is like familiar commutative algebra, I claim. This is just kind of an intrinsic way of expressing that idea. They didn't mention the coordinates themselves.

所以，我是说，如果，那个，好，你想想看，这种拟光滑的导出代数簇、导出代数概形、导出概形——就说导出概形吧——的一个局部模型就是：你取一个仿射空间，用多项式映射把它映到另一个仿射空间，然后取零上的纤维。而我要说的是，所以“是经典的”这件事，本质上就是那个映射在零附近平坦。我是说，要检查光滑簇之间一个映射是否平坦，你只用纤维的 Krull 维数就够了。那个映射可以是平坦的，当且仅当纤维的 Krull 维数是预期维数。所以我断言，这其实就是大家熟悉的交换代数。这只是一种把这个想法内蕴地表达出来的方式。他们没有提到坐标本身。

**[01:27:53–01:29:23]** p18 · §5.2 · `rem:concrete` · 注

> So you can think of the virtual dimension as the expected dimension. In general, you also have the estimates that the virtual dimension is going to be less than or equal to the Krull dimension, which is less than or equal to the virtual dimension plus an error term, which is the maximum overall points in S. of the dimension of this H1 of TSS. And maybe just a toy local model for this is to take S to be 0 times 0 over this affine space. So in this case, the Krull dimension is equal to 0. The virtual dimension is actually negative. And the dimension of

所以你可以把虚拟维数看成预期维数。一般来说，你还有这样的估计：虚拟维数小于等于 Krull 维数，而 Krull 维数小于等于虚拟维数加上一个误差项，这个误差项是 $H^1(T_S S)$ 的维数在 S 的所有点上取的最大值。也许一个玩具式的局部模型就是取 S 为这个仿射空间上的 $0\times 0$。那么在这个情形，Krull 维数等于 0。虚拟维数实际上是负的。而……的维数

**[01:29:23–01:29:35]** p18 · §5.2 · `rem:concrete` · 注

> the tangent of, well, say the tangent complex to S at zero is going to equal K to the n, but living purely in cohomological degree one.

在零点的切，呃，就说 S 在零点的切复形吧，会等于 $k^n$，但它只活在上同调次数 1 这一档里。

**[01:30:00–01:31:08]** p18 · §5.2 · `rem:concrete` · 注

> OK, so now let's go back to our problem. So what we're doing is we're taking, well, let me switch from G to G check. G check to G, just for simplicity. And so now I'm taking all parabolics inside of G other than G itself. And what I want to show is that the The, let's say, Krull dimension of this locus P is less than or equal to the Krull dimension of this locus G minus 2, where let me comment that this equals the virtual dimension by this Balanson-Drinfeld result. So again, I have this running assumption that the group is adjoint, well, that part doesn't matter here, and that it should be semi-simple though.

好，那么现在我们回到我们的问题。我们在做的是，我们取，嗯，让我把 G 换成 G check。为了简单起见，从 G check 换到 G。那么现在我取 G 里面除 G 本身之外的所有抛物子群。我想说明的是，这个，这个，这么说吧，这个轨迹 P 的 Krull 维数小于或等于这个轨迹 G 的 Krull 维数减 2，这里我要说明一下，由 Balanson–Drinfeld 的这个结果，它等于虚拟维数。那么再说一次，我一直带着这个运行中的假设：群是伴随群，嗯，这一部分在这里不重要，不过它应当是半单的。

**[01:31:08–01:31:33]** p18 · §5.2 · `rem:proof` · proof

> and that the genus is at least two and eventually we'll run into that one funny exception. But is it, so in the Bales and Drinfeld result, the H, sorry, the H1 there, is it zero or not? No, no, it's not, yeah. Okay, so that's why it's very subtle. That's why it's subtle, yeah. So, I mean, for example, you can run this for the dual numbers. The dual numbers are not.

并且亏格至少是 2，最终我们会撞上那个有趣的例外。但它是，那么在 Bales 和 Drinfeld 的结果里，那个 H，抱歉，那里的 H^1，它是不是零？不，不，它不是，对。好，所以这就是为什么它非常微妙。这就是为什么它微妙，对。所以，我是说，比方说，你可以对偶数跑这个。对偶数不是……

**[01:31:33–01:32:35]** p18 · §5.2 · `rem:proof` · proof

> derived, they're classical algebraic variety but you I mean you do have this non-trivial error term and so yeah so it's kind of like I guess what I'm saying is like if you're but if you punctured your surface just once then you would get for kind of so to speak trivial reasons then it's true for trivial reasons exactly so it's kind of yeah you can think of You can think of, I think, that's exactly what Nitu was saying, was that you can think of like LocSys Betti as kind of G to the 2G, well, the group to the 2G many copies, but then with this single relation imposed, and so it's about the flatness of that morphism, at least in year one, but I think it must be flat in general. But again, flatness is kind of subtle. Yeah, so what this is saying is like, being classical is about

导出的，它们是经典代数簇，但你，我是说，你确实有这个非平凡的误差项，所以，对，所以这有点像，我猜我想说的是，如果你，但如果你把曲面只挖掉一个点，那么你就会因为，可以说是平凡的理由，那么它因为平凡的理由成立，完全正确，所以这有点像，对，你可以把它想成，你可以把它想成，我觉得，这正是 Nitu 在说的，就是你可以把 LocSys Betti 想成差不多是 G 的 2g 次方，嗯，就是这个群取 2g 那么多个副本，但然后加上了这单个关系，所以问题在于那个态射的平坦性，至少在亏格为 1 时是这样，但我觉得一般情形下它必须是平坦的。不过再说一次，平坦性有点微妙。对，所以这里说的是，成为经典的这件事关乎

**[01:32:35–01:33:02]** p18 · §5.2 · `rem:proof` · proof

> This sort of equality, but in general, there's, like, you can say how badly can this fail for a general quasi-smooth thing, and I'm saying there's an inequality in one direction, a priori, and there's, there's kind of, it can't, like, the gap between these two things can't be too, too large. Like, in principle, this is something very computable, and so...

这种等式，但一般地，有，就比如，你可以说对于一个一般的拟光滑的东西，这能坏到什么程度，而我说的是，先验地有一个方向的不等式，而且，而且有点像，它不可能，就这两者之间的差距不可能太、太大。就原则上，这是非常可计算的东西，所以……

**[01:33:02–01:33:48]** p18 · §5.2 · `rem:proof` · proof

> This tells you something about how badly it can fail for a given quasi-smooth variety. Let me just give a piece of notation, which is convenient for me. So I'm going to just write absolute value of H to mean the dimension of H for a group H. And why do I only write this for groups? There's no reason. It's just I think that probably Beilinson and Drinfeld did that in their book at some point, and I just...

这告诉了你，对于一个给定的拟光滑簇，它能坏到什么程度。我给出一个记号，这对我很方便。我就写 |H| 来表示群 H 的维数。为什么我只对群这么写？没有理由。只是我觉得 Beilinson 和 Drinfeld 大概在他们的书里某处就是这么做的，而我只是……

**[01:33:48–01:34:59]** p18 · §5.2 · `rem:proof` · proof

> stored in my brain as convenient notation. So, okay, so in that case, what the virtual dimension is, is, let me just emphasize, it's 2G minus 2 times the dimension of the group. That's what the deformation theory tells you. Okay, so my job is kind of to estimate this Krull dimension of locus P and make sure it's not too big. So, so first, if H is reductive, then that implies, Well, I guess let me give some examples. So if H is semi-simple, then let me just emphasize again, Beilinson and Drinfeld say that the dimension of this noxus H in either sense is equal to the order of H, so to speak, the dimension of H times 2G minus 2. If H is equal to G_m,

把它作为方便的记号存在我脑子里。所以，好，那么在那种情况下，虚拟维数是，我强调一下，是 2g−2 乘以群的维数。这是形变理论告诉你的。好，那么我的工作有点像去估计这个轨迹 P 的 Krull 维数，并确保它不太大。所以，所以首先，如果 H 是约化群，那么这意味着，嗯，我猜我举些例子吧。那么如果 H 是半单的，那么我再强调一次，Beilinson 和 Drinfeld 说这个 LocSys_H 的维数，在两种意义下都等于 H 的阶，这么说吧，就是 H 的维数乘以 2g−2。如果 H 等于 G_m，

**[01:35:00–01:35:31]** p18 · §5.2 · `rem:proof` · proof

> Then you can see the following. So this LocSys_{G_m} is going to map down to the moduli space of line bundles, which is smooth. It's essentially the Jacobian. Yeah, maybe I should have emphasised that being smooth is about the vanishing of this space. So in particular, this is telling you that if you're smooth, then your virtual dimension equals your full dimension, which of course is very standard.

那么你可以看到下面这些。这个 LocSys_{G_m} 会映下来到线丛的模空间，那是光滑的。它本质上就是雅可比簇。对，也许我本该强调，光滑性是关于这个空间的消没。所以特别地，这告诉你，如果你是光滑的，那么你的虚拟维数等于你的完整维数，这当然非常标准。

**[01:35:31–01:36:38]** p18 · §5.2 · `rem:proof` · proof

> So this is smooth, so easy to estimate. And then the fiber over the trivial bundle is, so to say, the derived scheme R-gamma of omega-1. And so this is something which is isomorphic to H0 of omega-1 times the derived scheme, which is 0 times 0 over H1 of omega-1. and this is a copy of, let me just say, 0 times 0 over A1 and so this is telling me that LocSys^{dR}, it's essentially classical up to this one factor that it has, this 0 times 0 over A1 and so what's happening in this case is that I get that the virtual dimension is equal to the Krull dimension exactly minus 1 and if you combine these two

所以这是光滑的，因此容易估计。然后平凡丛上的纤维，可以说是导出概形 RΓ(Ω^1)。所以这个东西同构于 H^0(Ω^1) 乘以那个导出概形，也就是 0 ×_{H^1(Ω^1)} 0。而这是一份，我就这么说吧，0 ×_{A^1} 0，所以这告诉我 LocSys^{dR} 本质上是经典的，只差它有的这一个因子，这个 0 ×_{A^1} 0，所以在这个情形里发生的是，我得到虚拟维数等于 Krull 维数正好减 1，而如果你把这两个结合起来

**[01:36:41–01:38:37]** p18 · §5.2 · `rem:proof` · proof

> Then I get that for H reductive, which I swear will be important, the virtual dimension is equal to the Krull dimension plus the dimension of the centre of H. And this virtual dimension is the thing which is always 2G minus 2 times H. Minus, you're saying. Yeah, so this... So let me just emphasize again that this is really a non-classical stack, but it's kind of only, it looks like a classical stack times this 0 times 0 over omega 1, which means its virtual dimension is too small, exactly. OK, so now what I'm going to do is take this locus P and map it down to locus M, where M is equal to P mod

那么我得到，对于约化群 H——我发誓这会很重要——虚拟维数等于 Krull 维数加上 H 的中心维数。而这个虚拟维数永远是 2g−2 乘以 dim H。『减』，你是说。对，所以这个……所以我再强调一次，这真的是一个非经典的叠，但它有点只是，它看起来像一个经典叠乘以这个 Ω^1 上的 0 × 0，也就是说它的虚拟维数太小了，完全正确。好，那么现在我要做的是，把这个轨迹 P 映下来到轨迹 M，其中 M 等于 P 模

**[01:38:37–01:40:05]** p18 · §5.2 · `rem:proof` · proof

> NP, so NP is equal to the unipotent radical of P. And so, and this M is the Levi quotient, so that's why I was saying all this stuff about general reductive groups, is that this is some reductive group. Let me just think for one second what I want to say. Yeah. Okay, so now... I'll make a couple claims about this situation. So the first claim is that for every sigma in this locus M, the Krull dimension of the fibre at sigma is less than or equal to 2G minus 1, I think, times the dimension of this NP. Yeah.

NP，那么 NP 等于 P 的幂幺根。所以，而这个 M 是 Levi 商，所以这就是为什么我之前说了那么多关于一般约化群的东西，因为这是一个约化群。让我想一秒钟我要说什么。对。好，那么现在……我会就这个情形作几条断言。那么第一条断言是，对这个轨迹 M 里的每个 σ，σ 处纤维的 Krull 维数小于或等于 2g−1，我觉得，乘以这个 NP 的维数。对。

**[01:40:06–01:41:29]** p18 · §5.2 · `rem:proof` · proof

> and so the reason for this is that this locus this fiber is equal to a twisted version of locus NP itself and then you if you look at the tangent so this Krull dimension of locus NP or its sigma twisted version is going to be less than or equal to the virtual dimension plus this dimension of H1 of the tangent complex and this is equal to the order of this group times 2G minus 2 plus some H2 de Rham, well the dimension of some H2 de Rham of a local system of rank equal to the dimension

所以这样做的理由是，这个 locus、这条纤维等于 locus NP 本身的一个扭曲版本；然后你，如果你看切空间，那么这个 locus NP，或者说它的 sigma 扭曲版本的 Krull 维数，会小于等于虚拟维数加上切复形的 $H^1$ 的这个维数，而这等于这个群的阶乘以 $2g-2$，再加上某个 H2 de Rham，嗯，某个 H2 de Rham 的维数，那是一个秩等于这个维数的

**[01:41:29–01:42:03]** p18 · §5.2 · `rem:proof` · proof

> of NP. So in other words, I just have some honest local system, vector bundle with connection, of this rank, and I'm just computing its top cohomology on the curve. That's Poincare dual to the zeroth cohomology, and the dimension of zeroth cohomology is bounded by the rank of the local system. And so that's less than or equal to this, plus this.

NP 的。换句话说，我不过就是有一个老老实实的局部系统，一个带联络的向量丛，秩就是这个秩，而我只是在算它在曲线上的最高次上同调。它 Poincaré 对偶于零次上同调，而零次上同调的维数被局部系统的秩界住。所以这就小于等于这个，加上这个。

**[01:42:03–01:43:47]** p18 · §5.2 · `rem:proof` · proof

> and so that gives the argument that gives this term and so now the next thing is that the so that was claim one claim two is that this locus P mapping down to locus M is actually generically smooth and here the proof is the following so So for sigma in this locus M, the obstruction to smoothness of the map at this point is again some H2-Durham, I mean by duality essentially H0-Durham, of the Lie algebra, this NP, twisted by sigma.

于是这就给出了得到这一项的那个论证，那么现在下一件事是，那个……那是第一个断言。第二个断言是：这个 locus P 向下映到 locus M，实际上是通用光滑的，而这里的证明是这样的。那么，对于这个 locus M 里的 sigma，映射在这一点处光滑性的障碍，又是一些 H2 de Rham，我是说，本质上由对偶，是 H0 de Rham，是这个 Lie 代数的，是这个 NP 的，被 sigma 扭曲。

**[01:43:47–01:44:52]** p18 · §5.2 · `rem:proof` · proof

> A cocharacter, 2ρ∨ of G minus 2ρ∨ of M. So 2ρ∨ is the sum of the positive coroots for G. So taking all the coroots for G and then subtracting the ones that come from M. This is a map from G_m into the torus, but actually it factors through the connected component of the centre for M. and so this gives rise to an action of LocSys G_m which is connected on LocSys M and it's easy to see that you can modify sigma by some rank 1 local system in this precise sense of using this character to make the H2 vanish so what I'm saying is if you think about this in the case of

一个余特征标，G 的 $2ρ∨$ 减去 M 的 $2ρ∨$。所以 $2ρ∨$ 是 G 的正余根之和。也就是取 G 的所有余根，然后再减去那些来自 M 的。这是从 $G_m$ 到环面的一个映射，但实际上它穿过 M 的中心的连通分支。于是这就给出了 LocSys G_m 在 LocSys M 上的一个作用，而 LocSys G_m 是连通的；而且很容易看出，你可以用某个秩 1 的局部系统去修改 sigma，就在用这个特征标来让 H2 消失的这个确切意义上。所以我说的是，如果你把这件事放在……的情形里想

**[01:44:52–01:45:41]** p18 · §5.2 · `rem:proof` · proof

> So what I need to ensure is that this local system has no subquotients that are trivial local systems. And this sort of tensoring by some character is going to change all of the, it acts sort of non-trivially on all of the possible subquotients. So it always, there's a filtration on this N sub P. So that on each of the subquotients, this looks like just tensoring by the given local system raised to some positive power. That's the important thing. So you can always force any of the local systems that came up here to be non-trivial after this flowing.

所以我需要保证的是，这个局部系统没有任何子商是平凡局部系统。而这种用某个特征标做张量积的做法，会把所有的……它差不多是非平凡地作用在所有可能的子商上。所以它总是，这个 N 下标 P 上有一个滤过。于是在每个子商上，这看起来就只是用给定的局部系统取某个正幂来做张量积。这一点很重要。所以在这一〔?〕之后，你总能让这里出现的任何一个局部系统变成非平凡的。

**[01:45:41–01:46:59]** p18 · §5.2 · `rem:proof` · proof

> like let me say this more simply in the case of what's happening in the case of the Borel so this has some filtration on it indexed by the positive roots and what I want to say is that you can just you can you can modify this in a way that the alpha root space changes by tensoring by this local system raised to the height of alpha and of course you can force any given subquotients to become non-trivial by doing that operation okay so now What does this give us? So this gives us that the... Let's put these two things together. So what I claim is that this tells us that the virtual dimension of this locus P is going to be... Sorry, the Krull dimension of this locus P is going to be less than or equal to the Krull dimension of this...

比如说，让我把这件事说得更简单一点，就 Borel 的情形、就看实际发生的情形来说，这个东西上面带着一个由正根标号的滤过，而我想说的是，你可以就，你可以，你可以用一种方式来修改它，使得 α 根空间变成用这个局部系统取 α 的高度次幂来做张量，当然，用那个操作你就能迫使任意给定的子商变成非平凡的。好，那么现在这给了我们什么？所以这给了我们……把这两件事放在一起。我断言的是，这告诉我们这个 locus P 的虚拟维数是……抱歉，是这个 locus P 的 Krull 维数，会小于等于这个……的 Krull 维数

**[01:46:59–01:47:45]** p18 · §5.2 · `rem:proof` · proof

> locus M, plus, okay, plus what? The contribution coming from these fibres, but actually I only have to worry about these fibres at the points where this map was not smooth. Plus the Krull dimension of these fibres minus one. And so now,

locus M，加上，好，加上什么？来自这些纤维的贡献，但实际上我只用担心那些映射不光滑的点处的这些纤维。加上这些纤维的 Krull 维数减一。那么现在，

**[01:48:04–01:49:10]** p18 · §5.2 · `rem:proof` · proof

> Okay, let me, I'm slightly, I'm saying it a little bit, okay, let me, okay, I'm going to keep it here, but the inequality is coming from the following place, which, like, exactly, I should organize my way of saying this a little bit better. okay so it's coming from the following place of course the Krull dimension of this locus P is less than or equal to the Krull dimension of locus M plus the dimension of the fibers everywhere yeah that's that's what yeah that's what dimension theory and algebraic geometry gives you okay so now what are these what are the dimensions of the fibers possibly look like so okay there's this like locus where the morphism is smooth

好，让我，我有点，我说得有点，好，让我，好，我就把它留在这儿，但这个不等式是从下面这个地方来的，这个，就，确切地说，我该把我说这件事的方式稍微理一理。好，所以它是从下面这个地方来的：当然，这个 locus P 的 Krull 维数小于等于 locus M 的 Krull 维数加上各处的纤维的维数，对，这就是，对，这就是维数理论和代数几何给你的东西。好，那么现在这些，这些纤维的维数可能长什么样？那么，好，有这么个 locus，映射在上面是光滑的

**[01:49:10–01:50:31]** p18 · §5.2 · `rem:proof` · proof

> And in this case, I know what the dimension of the fibers is. The dimension of the fibers is at most 2G minus 2 times the order of this NP. Sorry, I said 2G minus 2 out loud, and I pointed to 2G minus 1. It's better. Over this open, where it's smooth, Krull dimension of the fibers is less than or equal to 2G minus 2. times the order of this NP, which is less than or equal to 2G minus 1 NP minus 1. And then I have this maybe codimension 1 bad locus. And here I use the estimate 2G minus 1 times the order of this group. But because I'm over a codimension 1 locus, that's telling me that

而在这种情况下，我知道纤维的维数是什么。纤维的维数至多是 $2g-2$ 乘以这个 NP 的阶。抱歉，我嘴上说的是 $2g-2$，手指的却是 $2g-1$。这个更好。在这个开集上、在它光滑的地方，纤维的 Krull 维数小于等于 $2g-2$ 乘以这个 NP 的阶，而这小于等于 $2g-1$ 乘 NP 再减 1。然后我还有这个也许是余维 1 的坏 locus。而这里我用估计 $2g-1$ 乘以这个群的阶。但因为我是在一个余维 1 的 locus 上，这就告诉我

**[01:50:31–01:51:02]** p18 · §5.2 · `rem:proof` · proof

> The dimension here is less than or equal to the estimate I set here. By the way, this LSM has potentially several components? Yeah. But when I was doing this, it does have potentially several components, but when I... It works in every component. It works because, yeah, what I was saying is, so this space is connected. I think I said that out loud. So it really does keep me within a given component when I do this construction.

这里的维数小于等于我在这里给出的估计。顺便问一下，这个 LSM 可能有几个连通分支？对。但我在做这件事的时候，它确实可能有几个分支，但当我……它在每个分支里都成立。它成立是因为，对，我说的是，这个空间是连通的。我想我把这句话说出口了。所以在我做这个构造的时候，它确实把我留在给定的一个分支里。

**[01:51:17–01:52:26]** p18 · §5.2 · `rem:proof` · proof

> Sorry, you're claiming rather the equality with the cool dimension of fibers replaced by 2G minus one times? Okay, so yeah, so let me just turn this into like algebra for a second. And then say, yeah, so this is my claim. And the point is sort of like what, well, it's almost, I would say, into algebra. The point is that what claim 1 alone gives you is an estimate without this minus 1, but this claim 2 got me down to minus 1. Because of the co-dimension? Yeah, I mean, because the map's generically smooth, so I can do an estimate away from co-dimension 1 that's a little bit better, and then I only really need to apply that claim 1 in its coarsest form over that co-dimension 1 locus. Okay, so now this is...

抱歉，你是说，这个等式里纤维的余维数被换成了 2G 减 1 倍？好，那么，对，让我先把这个变成代数一点。然后说，对，这就是我的断言。关键在于，怎么说呢，它几乎——我会说——就是变成代数。关键在于，单是断言 1 给你的，是一个没有这个减 1 的估计，但断言 2 让我降到了减 1。因为余维数？对，我是说，因为这个映射是一般光滑的，所以我可以在离开余维 1 的地方做一个稍微好一点的估计，然后我其实只需要在那个余维 1 的轨迹上，以它最粗的形式应用断言 1。好，那么现在这是……

**[01:52:26–01:54:05]** p18 · §5.2 · `rem:proof` · proof

> We said 2G minus 2 times the dimension of this group M plus the term, which is the dimension of the centre of M plus this term. And let's simplify it, well, better. Without loss of generality, P is a maximal parabolic, which implies that the dimension of the center of M is equal to 1. Well, it's equivalent. It's over here. OK, so now what I want to show is that this expression over here is less than or equal to the dimension of locus G minus 2, which is 2G minus 2 times the order of the group G, or dimension of the group G, which is

我们说过 2G 减 2 乘以这个群 $M$ 的维数，再加上那一项，也就是 $M$ 的中心的维数，再加上这一项。让我们把它化简，嗯，更好一点。不失一般性，$P$ 是极大抛物子群，这就蕴含 $M$ 的中心的维数等于 1。嗯，这是等价的。它在这边。好，那么现在我想说明的是，这边这个表达式小于或等于 locus $G$ 的维数减 2，也就是 2G 减 2 乘以群 $G$ 的阶——或者说群 $G$ 的维数，也就是

**[01:54:05–01:55:34]** p18 · §5.2 · `rem:proof` · proof

> 2g-2 times the dimension of m, plus 2g-2 times two copies of the dimension of this np, what, minus 2. Okay, so the inequality we want, what was that? Okay, great. So now it's algebra, which, god, it's so much, harder to do at the board than in real life give me one second um when i move the terms around so what i'm looking for is um it's both like harder to do and yeah i'm i want this to be less than or equal to wait i'm off by sorry this was um 2g minus one okay so this was a one this is a minus one so these two terms cancel

2g-2 乘以 $m$ 的维数，加上 2g-2 乘以这个 np 维数的两份，什么，减 2。好，那么我们想要的那个不等式，那是什么来着？好，很好。那么现在这就是代数了，天哪，在黑板上做比在现实里难太多了，给我一秒钟，嗯，当我把这些项移来移去的时候，所以我要找的是，嗯，它既像是更难做，而且，对，我，我想让这个小于或等于，等等，我差了一点，抱歉，这是，嗯，2g 减 1，好，所以这是一个 1，这是一个减 1，所以这两项就抵消了

**[01:55:34–01:56:33]** p18 · §5.2 · `rem:proof` · proof

> Now I'm going to cancel this term from the corresponding term over here, and then I have, so I'm going to take this 2 from over here on the right-hand side, and this is going to be less than or equal to, there's a 4G minus 4 coming from this term, minus 2G minus 1 times the dimension of this NP, and so this is 2G minus 3. times the order of this group Np. And so this group is always, as I mentioned, greater than or equal to 1. And 2g minus 3 is greater than or equal to 2, well, if and only if the genus is not 2. Well, for genus greater than or equal to 2. But if the order of this Np is equal to 1,

现在我要把这一项从这边对应的项里消掉，然后我就得到，所以我要把这个 2 从右边这里拿过来，然后这个会小于或等于，从这一项来一个 4G 减 4，减去 2G 减 1 乘以这个 NP 的维数，所以这就是 2G 减 3，乘以这个群 Np 的阶。而这个群总是，就像我提到的，大于或等于 1。而 2g 减 3 大于或等于 2，嗯，当且仅当亏格不是 2。嗯，对于亏格大于或等于 2。但如果这个 Np 的阶等于 1，

**[01:56:33–01:57:06]** p18 · §5.2 · `rem:proof` · proof

> that can only happen if she has an SL2 vector. Yeah, basically, this is a maximal parabolic. It corresponds to some node in the Dynkin diagram. So that gives you sort of one vector inside of this NP. But if you take any neighbouring vector inside of the Dynkin diagram, then the sum will give you another vector inside of this NP, which is distinct. So as soon as you have a neighbouring vector in the Dynkin diagram, then you see that this has to be at least two. OK, so that gave the estimate on the dimension.

那只可能发生在它有一个 SL2 向量的情形。对，基本上，这是一个极大抛物子群。它对应 Dynkin 图里的某个节点。这样你就得到了这个 NP 里面的一个向量。但如果你在 Dynkin 图里取任何相邻的向量，那么相加就会给你这个 NP 里的另一个向量，而且是不一样的。所以一旦你在 Dynkin 图里有一个相邻的向量，你就会看出这个至少得是 2。好，那就给出了关于维数的估计。

**[01:57:06–01:58:09]** p18 · §5.2 · `rem:proof` · proof

> And let me just make a remark about C from before, the simply connectedness. So there the input is the following. So there's this notion of stable bundles inside of Bun_G. And this has codimension 2 outside the case of interest, outside the SL2 genus equals 2 case. and you prove that estimate using exactly the same sorts of arguments that I said before so you just kind of you think what a stable bundle is it's like you don't admit reductions to parabolics of a certain type you just compute the dimensions of all those moduli spaces do a pretty similar so it's a much simpler manipulation because you don't have to worry about this derived algebraic geometry stuff you can just compute the dimensions of the moduli space and directly and

让我就之前说的 C，也就是单连通性，作个评论。那里的输入是这样的。在 Bun_G 里面有稳定丛这个概念。而它在我们关心的情形之外，也就是 SL2、亏格等于 2 的情形之外，余维数是 2。而你证明那个估计用的正是我之前说的那类论证，所以你就想，稳定丛是什么，就是你不允许约化到某类抛物子群，你只需计算所有这些模空间的维数，做一个很类似的……所以这是简单得多的操作，因为你不用担心这些导出代数几何的东西，你可以直接计算模空间的维数，直接地，然后

**[01:58:09–01:59:07]** p18 · §5.2 · `rem:proof` · proof

> and you get you get this you get a similar manipulation that tells you that this has co-dimension at least two outside of that one case and then the point is that locus G times so if you take all the G bundles all the G local systems whose underlying bundle is stable first of all this is contained inside of locus irreducible it's going to map down to Bun_G stable and this is a vibration with ANs as fibers. So the point is any stable bundle really does admit a connection. So locus mapping to Bun_G, the fibers are affine spaces, but they're potentially a little bit, they might be empty. So they're always sort of torsers for one forms, but they're like pseudo torsers. They might be empty sets. So this map,

然后你得到，你得到这个，你得到一个类似的运算，它告诉你这个在那一个情形之外余维至少是 2，然后关键在于 locus $G$ 乘上——所以如果你取所有 $G$-丛，所有底丛稳定的 $G$-局部系统，首先，这个包含在不可约轨迹里面，它会往下映到 Bun_G 的稳定部分，而这是一个以 $A^n$ 为纤维的纤维化。所以关键在于，任何稳定丛确实都容许一个联络。所以映到 Bun_G 的 locus，纤维是仿射空间，但它们可能有点……它们可能是空的。所以它们总是某种 1-形式的 torsor，但像是伪 torsor。它们可能是空集。所以这个映射，

**[01:59:07–01:59:35]** p18 · §5.2 · `rem:proof` · proof

> gives an isomorphism on the fundamental groups. The embedding of Bun_G stable into Bun_G gives an isomorphism on fundamental groups because of this co-dimension 2 thing, and it's known that Bun_G is simply connected for G simply connected. And so that tells you that LocSys irreducible is now some smooth Dillon-Mumford stack. It has this open, which is dense and simply connected, and therefore it is itself simply connected. It is some standard.

在基本群上给出同构。Bun_G 的稳定部分嵌入 Bun_G 在基本群上给出同构，因为余维 2 这件事，而且已知当 $G$ 单连通时 Bun_G 是单连通的。所以就告诉你 LocSys 的不可约部分现在是一个光滑的 Deligne–Mumford 叠。它有这个开集，是稠密的并且单连通，因此它本身也是单连通的。这是某种标准的

**[01:59:35–02:00:00]** p18 · §5.2 · `rem:proof` · proof

> algebraic geometry. The fundamental group of a dense open for a smooth variety, a normal variety, it always surjects onto the fundamental group of the variety itself. So that's sufficient for C. So again, it's just to say it's a similar sort of manipulation. So anyway, that's the argument. So yeah, thanks for... It's still in Mumford, so it's like... The irreducible local systems and the...

代数几何。对于光滑簇——正规簇——的稠密开集，它的基本群总是满射到簇本身的基本群上。所以这对 C 就足够了。所以再说一次，这只是说它是类似的一类运算。所以总之，这就是论证。那么，对，谢谢……它还在 Mumford 里，所以就像……不可约局部系统以及……

**[02:00:00–02:00:23]** p18 · §5.2 · 题外

> yeah in this case there's finite automorphism groups yeah so yeah um yeah nothing to to worry about there um okay yeah thanks for indulging me in the in that so yeah okay see you guys next time we'll start talking about uh arithmetic the arithmetic story um and applications to automorphic functions next time so all right thanks

对，在这个情形下自同构群是有限的，对，所以，对，嗯，对，那里没什么可担心的，嗯，好，对，谢谢你们容忍我讲那个，所以，对，好，下次见，我们下次开始讲，呃，算术，算术那部分，嗯，以及下次讲对自守函数的应用。好，谢谢。
