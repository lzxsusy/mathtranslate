# David Ben-Zvi, INI 2022, The Langlands Program as Electric-Magnetic Duality · 第 3 讲（3/4）— 英中对照

英文＝转写纠错稿，中文＝对照本系列 BLK-007 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。
本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。


## §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场

**[00:00:08–00:00:59]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

> Right, so the last lecture of this morning session is the third lecture of David, and there will be a fourth one, all right, on the Langlands Program, and more specifically, the electromagnetic duality. So thank you. Thank you very much. So I went on a walking tour of Cambridge yesterday in the afternoon. And so we're very well aware of Newton looking down at us here. But I forgot the fact that Maxwell was here too. And so this story that I'm telling you starts, I guess, in Cambridge. It starts with Maxwell writing down Maxwell's equations, which have this beautiful symmetry between electricity and magnetism.

好，那么上午这一场报告的最后一场是 David 的第三讲；还有第四讲，对，讲的也是 Langlands 纲领，更具体地说是电磁对偶。谢谢。非常感谢。昨天下午我在剑桥散步，走了一圈。所以我们很清楚，Newton 正从这里俯视着我们。但我忘了 Maxwell 也曾在这里。所以我要讲的这个故事，我想是从剑桥开始的。它从 Maxwell 写下 Maxwell 方程开始，这些方程在电与磁之间有美妙的对称性。

**[00:00:59–00:01:27]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

> A few decades later, in a totally unrelated set of developments, in number theory, there's development of class field theory, which is a kind of this grand version of Fourier theory that describes kind of abelian versions, abelian quotients of Galois groups. And in this kind of analogy, I want to draw that kind of class field theory and Maxwell's theory are somehow playing the same role. They're kind of, both are coming at some point from the Fourier transform. They're both kind of

几十年后，在一组完全无关的进展中，数论里发展出了类域论；它像是 Fourier 理论的一个宏大版本，描述的是 Galois 群的阿贝尔版本、阿贝尔商。在这种类比下，我想指出，类域论和 Maxwell 理论以某种方式扮演着相同的角色。它们某种程度上都来自 Fourier 变换。它们都某种程度上是

**[00:01:27–00:01:52]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

> Generalizations of the Fourier transform or applications of the Fourier transform, that became clear in Tate's thesis that Sol talked about. But they kind of lived very independent lives. And then, you know, the Langlands Program gets developed in the 60s and 70s. Basic ideas are formulated and it has this very deep connection that Sol beautifully told us about.

Fourier 变换的推广，或者 Fourier 变换的应用——这一点在 Sol 讲过的 Tate 的论文里变得清楚了。但它们一直过着非常独立的生活。然后，Langlands 纲领在 60、70 年代发展起来。基本想法被表述出来，它有着 Sol 精彩地给我们讲过的那种非常深刻的联系。

**[00:01:52–00:02:15]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

> But also in the 70s, and I think probably also partly in Cambridge, something happened in physics, which is this Montonen–Olive S-duality. So Montonen–Olive and Goddard developed this non-abelian version of Maxwell's, of the duality for Maxwell's equations. So Maxwell's equations have a non-abelian generalization, which is the gauge theories that describe our universe.

但同样在 70 年代，而且我想可能也部分发生在剑桥，物理学里出现了一件事，就是 Montonen–Olive S 对偶。Montonen–Olive 和 Goddard 发展了 Maxwell 方程对偶性的非阿贝尔版本。Maxwell 方程有一个非阿贝尔推广，就是描述我们宇宙的规范理论。

**[00:02:15–00:02:43]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

> But they show that in some supersymmetric setting, there is a version of the symmetry of electricity and magnetism lives on into these non-abelian theories. And that's what I've been referring to as electromagnetic duality is kind of some non-abelian analog. So you can think of their work as some kind of non-abelian version of the Fourier transform, which is also what the Langlands Program was. But again, these have two separate lives, and I think the history of this goes back to the

但他们证明，在某种超对称设定中，电与磁的对称性有一种版本延续到了这些非阿贝尔理论里。这就是我一直所说的电磁对偶，它算是某种非阿贝尔的类比。所以你可以把他们的工作看成 Fourier 变换的某种非阿贝尔版本，而 Langlands 纲领也正是如此。但同样，这两者有各自独立的生活，而我认为这段历史可以追溯到

**[00:02:43–00:03:11]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

> chart Sol said that we're supposed to always that every talk about automorphic forms has this chart where you write down GL_n and GL_n, SL_n and PGL_n and I don't know that's maybe the first place you see that something funky is going on is where you write these groups and you write a bunch more and what happened is that I think Atiyah went to a talk about this Montonen–Olive S-duality and they had this exact chart appeared on the board

那张图——Sol 说过，我们大概总是应该……每一场关于自守形式的报告都有这张图，你在上面写下 GL_n 和 GL_n、SL_n 和 PGL_n，我也不知道；也许那就是你第一次看到有什么古怪事情发生的地方：你写下这些群，还写下一大堆。后来发生的事是，我认为 Atiyah 去听了一场关于这个 Montonen–Olive S 对偶的报告，而黑板上恰好出现了这张一模一样的图

**[00:03:11–00:03:39]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

> And he was saying, well, you guys should talk, you know, maybe it was, maybe it was talking to Witten, he said, you guys should talk to Langlands. So this exact chart appears in the physics, and I think they tried to talk to Langlands, they tried to talk to people in the Langlands Program, and I think Witten describes, you know, from the late 70s, when he first heard this observation, he was always sort of obsessed about seeing, you know, to what extent there's any relation between this Montonen–Olive S-duality and the Langlands Program, the same list of groups. If you didn't see this row, maybe you would think, okay, you know.

然后他说，呃，你们应该聊聊，你们知道；也许是在跟 Witten 说话，也许他说，你们应该去和 Langlands 聊聊。所以这张一模一样的图出现在物理学里，而且我认为他们试着去和 Langlands 谈过，试着去和 Langlands 纲领里的人谈过；而 Witten 描述过，从 70 年代末他第一次听到这个观察起，他就总是有点痴迷地想弄清楚，这个 Montonen–Olive S 对偶和 Langlands 纲领之间到底有多大关系，因为出现的是同一份群的清单。要是没看到这一行，你也许会想，好，你知道

**[00:03:39–00:04:07]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

> Some stuff about the center that I'm not... But you're seeing something really weird here, but in different groups. And the same thing appeared. And I think it wasn't until, at least from my understanding, until 2008, when Kapustin and Witten wrote their beautiful paper, that there really was a beginning of an understanding that these are part of the same story. That the Langlands correspondence, in that setting with the geometric Langlands correspondence, and S-duality are really part of the same story.

一些关于中心的东西，我不……但你在这里看到一些真的很古怪的东西，不过是在不同的群里。同样的事出现了。而且我认为，至少据我的理解，直到 2008 年 Kapustin 和 Witten 写出他们那篇漂亮的论文，才开始真正对“这些属于同一个故事”有所理解：在那个设定里，Langlands 对应，也就是几何 Langlands 对应，和 S 对偶确实是同一个故事的一部分。

**[00:04:07–00:04:34]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

> So that's kind of the theme of my talk. I'm trying to convince you that this analogy is not just the same set of groups that are appearing, but really the same structure. And I'm trying to convince you it's the same theory, just being evaluated in different domains. So I'm going to push this up there. I know I'm not supposed to use this board, but I had this kind of chart I had last time about manifolds of different dimensions.

所以这就是我报告的主题。我试图说服你们，这个类比不只是出现同一组群，而是真正同一套结构。我试图说服你们，这是同一个理论，只是在不同领域里被求值。所以我要把这个推上去。我知道我不应该用这块黑板，但我上次有这么一张图表，讲的是不同维数的流形。

**[00:04:34–00:04:57]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

> I had kind of dimension three and I had what you might say are honest three-manifolds and honest two-manifolds. And I guess I missed the obvious thing to call the rest of these. The rest of these are going to be mock three-manifolds and two-manifolds. So kind of a mock three-manifold is a number field, a finite extension.

我当时有维数三，也有你可能会说的真正的三维流形和真正的二维流形。我想我漏掉了称呼其余这些东西的显然说法。其余的将是拟三维流形和拟二维流形。所谓拟三维流形，就是数域，一个有限扩张。

**[00:04:57–00:05:55]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

> Now, another example was if I have algebraic curve, so C is a smooth projective curve over a finite field. That's another example of a kind of a mock three-manifold. And now when you go to the world of two-manifolds, there's a couple more things. There's honest two-manifolds, which for me, I'm going to think about them with a complex structure. I'm going to think about Riemann surfaces. That's going to be my two-manifolds. And one analog of this might be to take a curve, but now not over the finite field over its algebraic closure. That's one kind of example.

那么，另一个例子是：如果有一条代数曲线，也就是 C 是有限域上的光滑射影曲线。那是拟三维流形的另一个例子。而当你进入二维流形的世界时，还有几样东西。有真正的二维流形，对我来说，我会带复结构去想它们。我会去想 Riemann 曲面。那将是我们的二维流形。一个类比可能是取一条曲线，但这次不是有限域上，而是在其代数闭包上。这是一种例子。

**[00:05:55–00:06:18]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

> But another, sorry, maybe I'll put this over here, curve over the algebraic closure of a finite field behaves like a two-manifold, but now we have other kind of two-manifolds, which are very important, and again appeared in Sol's talks, which are local fields. So if I have something like a finite extension of Q_p, so the completion, maybe I should call it F_v, I don't know.

但另一个，抱歉，也许我把这个放在这边：有限域的代数闭包上的曲线表现得像一个二维流形；但现在还有另一类二维流形，它们非常重要，而且同样出现在 Sol 的报告里，那就是局部域。所以如果我有类似 Q_p 的有限扩张，也就是完备化，也许我该叫它 F_v，我不知道。

**[00:06:18–00:06:40]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

> It's not the same F. A finite extension of Q_p, a p-adic field, plays the role of a two-manifold, or something like the kind of positive characteristic version of that is a local field of positive characteristic, like Laurent series over F_q. So these now give us more two-manifolds.

这不是同一个 F。Q_p 的有限扩张，也就是 p-进域，扮演二维流形的角色；或者某种正特征版本，就是正特征的局部域，比如 F_q 上的 Laurent 级数。所以这些现在给了我们更多二维流形。

**[00:06:40–00:07:10]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

> And so what we're going to try to understand is to understand, on one hand, we have this honest setting of topology where Kapustin-Witten are going to relate us to physics. On the other hand, we have this kind of setting, this mock setting, and we're going to try to evaluate our theories here and relate directly to the Langlands Program, but try to think of this as one big happy package. So I want to leave that up there just so we know where we are. So I'm going to try to tell you about...

所以我们要试图理解的是：一方面，我们有拓扑的这个真正设定，Kapustin–Witten 会把我们与物理学联系起来。另一方面，我们有这种设定，这种模拟设定，我们要试着在这里求值我们的理论，并直接与 Langlands 纲领联系起来，但要试着把这看成一个大而完整的包裹。所以我想把那留在这上面，好让我们知道自己在哪。所以我接下来要试着给你们讲……


## §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴

**[00:07:11–00:07:40]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

> So again, let me remind you what we had last time. We had our groups, like before, we had a group G and its Langlands dual group. And what I was proposing, some version of this electric-magnetic duality, is an equivalence of two beasts that I kind of just called A_G and B_{G^∨}, which I said were arithmetic 3 plus 1 dimensional TQFTs.

那么再提醒一下我们上次有什么。像之前一样，我们有群，有一个群 G 和它的 Langlands 对偶群。我当时所提议的某种版本的电磁对偶，是两头怪兽的等价，我简称为 A_G 和 B_{G^∨}，我说过它们是算术的 3+1 维拓扑量子场论。

**[00:07:41–00:08:12]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

> And one of them comes from the group G and one comes from the dual group. And this one roughly has to do with topology. This one has to do with topology of either these kind of arithmetic locally symmetric spaces or of moduli spaces of bundles when these words make sense. That's the kind of questions you see on this side that have to do with topology. On this side, this is going to have to do with algebraic geometry of

其中一个来自群 G，另一个来自对偶群。这一个大致与拓扑有关。它与拓扑有关，要么是这类算术局部对称空间的拓扑，要么是丛的模空间的拓扑——在说这些词有意义的时候。这就是你在这边看到的、与拓扑有关的那类问题。而在这一边，它将与代数几何有关，涉及

**[00:08:12–00:08:43]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

> Spaces of Galois, of spaces, which I was calling kind of LocSys_{G^∨}, which I can think of them as moduli, so spaces of Galois representations, or you can think about them as character varieties for Galois groups, or of flat connections, flat connections, local systems. And again, this is kind of supposed to be the same way you're supposed to think of these as being the same idea, just realized in different settings.

涉及 Galois 的空间，我称之为 LocSys_{G^∨} 的某种东西；我可以把它们想成模空间，也就是 Galois 表示的空间；或者你可以把它们想成 Galois 群的特征簇，或者平坦联络的空间，平坦联络、局部系统。同样，这大概应该以同样的方式理解——你应该把它们看成同一个想法，只是在不同的设定中实现。

**[00:08:44–00:09:17]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

> So that's the kind of general setup. And what I started to say last time is that when we put in a number field, this is what I said at the end of last time, for a number in the setting of these kind of mock 3-manifold, so we have a four-dimensional field theory. So the idea of four-dimensional field theory is supposed to spit out numbers.

所以这就是这种一般设定。而我上次开头说的是，当我们代入一个数域——这是我上次结束时说的——对于这种拟三维流形设定里的一个数，我们有一个四维场论。所以四维场论的想法应该吐出数。

**[00:09:17–00:09:48]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

> For four-manifolds, supposed to spit out vector spaces for three-manifolds and maybe categories for two-manifolds. That's what I promised, that's what I said a four-dimensional field theory is supposed to do. So I started last time over here with what we're supposed to say. This is supposed to be some version of the space of automorphic forms, more precisely these kind of cohomological automorphic forms. And on this side, so this is automorphic forms, and on this side, this

对四维流形，它应该吐出数；对三维流形，吐出向量空间；对二维流形，也许是范畴。这就是我承诺的，这就是我说四维场论应该做的事。所以我上次从这里开始，讲我们应该说什么。这应该是自守形式空间的某种版本，更确切地说是这类上同调自守形式。而在这边，所以这是自守形式；而在这边，这个

**[00:09:48–00:10:17]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

> This B_{G^∨} is trying to be in the same setting. It's supposed to be algebraic functions or really distributions on something like holomorphic functions on the spaces of Galois representations. Why do I keep saying distributions? For example, you can think of a delta function that's labeled just by a single Galois representation. And under that dictionary, that's supposed to go to the corresponding automorphic form.

这个 B_{G^∨} 试图处在这种同样的设定里。它应该是代数函数，或者实际上是分布——类似于 Galois 表示空间上的全纯函数。为什么我一直说分布？例如，你可以想一个 delta 函数，它只由单个 Galois 表示来标记。而在这个字典下，它应该对应到相应的自守形式。

**[00:10:17–00:10:52]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

> So the basic relation between automorphic forms and Galois representation is supposed to be realized inside of this kind of linearized version. Okay, so that's the kind of the crash review of last time. And I have a question before I go on. Okay, so what I would like to do today is kind of maybe try to, you know, see if I can like, to what extent we can line up kind of the greatest hits of the Langlands Program with this picture.

所以自守形式和 Galois 表示之间的基本关系，应该在这种线性化的版本里面实现。好，那么这就是上次的速成复习。在我继续之前我有一个问题。好，那么我今天想做的是，也许试着看看，我能在多大程度上把 Langlands 纲领的“金曲精选”与这幅图景对齐。

**[00:10:52–00:11:15]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

> So we have this structure of four-dimensional field theory that I talked a little about axiomatically, what kind of thing a field theory does. And what I, maybe somewhat facetiously, but I would like to try to sort of say all the main players in the Langlands Program and a lot of the structures up here in Sol's talk and Steve Kudla's talk, and how we just want to see where they appear in this picture. In particular, the main thing I'd like to talk about

我们有这个四维场论的结构，我稍微公理化地讲过，场论是做什么的那类东西。而我，也许有点开玩笑，但我想试着把 Langlands 纲领的所有主要角色，以及这上面 Sol 的报告和 Steve Kudla 的报告里的许多结构都说一遍，看看它们在这幅图景里出现在哪里。特别是，我主要想谈的是

**[00:11:15–00:11:45]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

> Tomorrow will be how the relative Langlands program and the series of periods and L-functions, how that fits into this picture. So that'll be tomorrow, but I'm going to start today just basically trying to go through the chart. So what do I mean by going through the chart? I gave you two ways of getting structure out of a topological field theory. One was this kind of hierarchical thing. You're supposed to get numbers, vector spaces, maybe categories.

明天会讲相对 Langlands 纲领，以及周期和 L 函数这一系列东西，如何融入这幅图景。那是明天的事，但今天开头我基本上就是试着过一遍这张图表。所谓过一遍图表是什么意思？我给了你们从拓扑场论中提取结构的两种方式。一种是这种层级式的东西：你应该得到数、向量空间，也许还有范畴。

**[00:11:45–00:12:22]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

> And then I wanted to emphasize this kind of richer world of thinking about defects of various kinds. So let me go through these two kind of main lists and try to line them up with things in the Langlands Program. Okay, so the first complaint you might... Yes, great. Yes, please. What's the importance for this? So you're asking why am I making... Why do I want to make a topological version? Yeah, that's a great question. So...

然后我想强调另一种更丰富的世界，就是考虑各种缺陷。所以让我过一遍这两份主要清单，试着把它们与 Langlands 纲领里的东西对齐。好，那么你可能会提出的第一个抱怨……对，很好。请讲。这对这有什么重要性？所以你是在问，为什么我要做……为什么我要做一个拓扑版本？对，这是个好问题。那么……

**[00:12:23–00:12:53]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

> Now, why do you make a quantum field theory topological? Why do you, what is doing, making a field theory, it's passing through some cohomology. That table is valid for all, yeah, that's right. There's something that's, there's this glorious rich thing, which is this N=4 supersymmetric Yang-Mills, this duality of honest quantum field theories. What we're doing out of it is kind of extracting a very, very small part, this topological field theory part. And why are we doing that? Partly because mathematicians,

那么，为什么你要把一个量子场论拓扑化？为什么你……把一个场论这么做，是在过某种上同调。那张表对所有情况都成立，对，没错。有某种东西，有这种辉煌而丰富的东西，就是这个 N=4 超对称 Yang–Mills，这种真正的量子场论之间的对偶。我们从它里面做的，是提取非常非常小的一部分，也就是这个拓扑场论的部分。我们为什么这么做？部分是因为数学家们，

**[00:12:53–00:13:20]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

> Have much more confidence with topological field theories. It's a much more finite amount of structure that we can understand, instead of the full glory of the quantum field theory. It's a small piece that we can understand. It's a piece that we have enough structure that we can relate to things that we've seen in algebraic geometry. So this is very similar, I think, to development of mirror symmetry. Two of the founders are sitting here.

对拓扑场论有更多的信心。那是我们能理解的多得多的有限结构，而不是量子场论的全部辉煌。它是我们能理解的一小块。它是我们有足够结构、可以与我们在代数几何中见过的东西联系起来的一块。所以我认为，这与镜像对称的发展非常相似。两位创始人正坐在这里。

**[00:13:20–00:13:49]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

> Mirror symmetry starts as a statement about superconformal field theories, but a lot of the math that's come out of it has come by not thinking of that in its full glory, but extracting this A-side version and the B-side version, these two topological field theories, and getting their equivalents. So, where it's simplifying and it's, you know, not to avoid. Now, that's one answer. That's an answer I can give on this axis. Here, I could have tried to think about the full and probably should think about the full theory.

镜像对称一开始是关于超共形场论的陈述，但由它产生的许多数学，并不是通过想它的全部辉煌得来的，而是提取这边的 A 侧版本和 B 侧版本，这两个拓扑场论，并得到它们的等价。所以，这是简化了，而且，你知道，并不是要回避。现在，这是一个答案。这是我在这个轴向上能给出的答案。在这里，我本可以试着想完整的理论，而且大概应该去想完整的理论。

**[00:13:49–00:14:22]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

> In this setting, I have absolutely no reason to think, I mean, it would be cool if there's something that's analog of the non-topological. I'm making analogy for this topologically twisted theory in the setting. I have no idea if, say, like the L2 theory of automorphic forms, for example, should have something to do with the physical theory. I mean, that's no evidence at all to that. So I have just no idea how to think about the full quantum field theory in this setting. Thank you. Okay, so...

在这个设定里，我完全没有任何理由认为……我是说，如果有某种非拓扑版本的类比，那会很酷。我是在这个设定里为这个拓扑扭化理论做类比。我完全不知道，比方说，自守形式的 L2 理论是否应该与物理理论有什么关系。我是说，完全没有任何证据支持这一点。所以我完全不知道在这个设定里该如何思考完整的量子场论。谢谢。好，那么……

**[00:14:22–00:14:52]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

> So an obvious complaint you might make, or maybe you're already thinking, like, I jumped to vector spaces, and I keep saying four, and I have this blank row here. So, you know, I should probably have started with a number. Like, you know, we like numbers. It would be nice to have a number. And now, here in the arithmetic setting, what kind of arithmetic version of four-manifolds? Well, this is what I kept saying. I'm thinking about three plus one. I'm thinking of time as being an ordinary one-manifold.

那么你可能会提出的一个明显抱怨，或者你已经在想了，比如，我跳到了向量空间，我一直说四，而这里有一行是空的。所以，你知道，我大概应该从数开始。就像，我们喜欢数。有一个数会很好。而在这里，在算术设定里，四维流形会有什么样的算术版本？嗯，这就是我一直说的。我在想三加一。我把时间想成普通的一维流形。

**[00:14:52–00:15:24]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

> So, but I could imagine taking one of these guys and, you know, crossing it with a circle. That's an example of what I should imagine there. So I can imagine trying to get a number associated to a four-manifold. Well, here I might have honest four-manifolds. Here I can have this mock four-manifold crossing with a circle. But we already said what it means to cross with a circle. Crossing with a circle means you take this vector space and take its dimension. Okay, great. So you should just take the dimensions of spaces of automorphic forms.

那么，我可以想象取其中一个东西，然后，你知道，与一个圆作交叉积。那是我应该在那里想象的例子。所以我可以想象试着得到一个与四维流形相关的数。嗯，这里我可能有真正的四维流形。这里我可以有这个拟四维流形与一个圆作交叉积。但我们已经说过与圆作交叉积是什么意思。与圆作交叉积意味着你取这个向量空间并取它的维数。好，很好。所以你应该直接取自守形式空间的维数。

**[00:15:24–00:15:54]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

> Unfortunately, they're infinite dimensional. But as Sol said, that's not, you know, it doesn't mean you stop, that's just the beginning. So that means you have to start studying what would you actually do there. You have to, you know, regularize things. And I think this regularization, like in this whole thing, is very similar to regularization that happens in physics. The partition function of a quantum field theory, these four-manifold, in general, is not something, this number that comes to you in an easy way. You have to think about it in a hard way. The vector spaces are much easier. You have to do analysis to get here.

不幸的是，它们是无限维的。但正如 Sol 所说，那并不……你知道，这不意味着你停下来，那只是开始。所以这意味着你必须开始研究你实际该在那里做什么。你必须，你知道，把东西正则化。而我认为这种正则化，就像整个这件事里一样，与物理学中发生的正则化非常相似。一个量子场论的配分函数，这些四维流形，一般来说并不是那种轻易来到你面前的数。你必须以困难的方式去想它。向量空间要容易得多。你必须做分析才能到这里。

**[00:15:54–00:16:24]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

> And this analysis as a perfect analog in the Langlands program, this is the theory of the Arthur trace formula. So what happens here at the top is the theory of the Arthur trace formula. And you can really line up a lot of the bells and whistles in the trace formula with studying this duality on the level of four-manifold. In some sense, you want to say, you know, the dimension of this, and instead of saying dimension, you say trace of some natural operators, which again will fit in in terms of defects. This is roughly the statement you'd get on a four-manifold.

而这种分析在 Langlands 纲领中有一个完美的类比，就是 Arthur 迹公式的理论。所以这里在顶部发生的是 Arthur 迹公式的理论。而且你确实可以把迹公式里的许多花哨部件与在四维流形层面研究这个对偶对应起来。在某种意义上，你想说，你知道，这个的维数，而与其说维数，你会说某些自然算子的迹，这又会以缺陷的语言嵌进来。这大致就是你在四维流形上会得到的陈述。

**[00:16:24–00:16:54]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

> But you have to interpret this in some deep way. And this is a major part of the Langlands Program. So that's what happens on the top. So we talked about this here. So I guess what I could do next is talk about this here. So what we want to do is think about categories. Now, you might say, why do I want to think about categories if I'm a physicist?

但你必须以某种深刻的方式来解释这个。而这是 Langlands 纲领的一大部分。所以这就是顶部发生的事。我们谈过这里。那么我接下来大概可以谈这里。我们想做的是思考范畴。现在，你可能会说，如果我是物理学家，我为什么要思考范畴？

**[00:16:55–00:17:26]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

> There's many ways to answer that, but I think I indicated, for me, I think the clearest answer is if I take a four-dimensional theory, here I'm thinking of topological field theory, and then I compactify on a two-manifold, I get a two-dimensional field theory. Two-dimensional topological field theories have been studied in depth since early days of string theory, I guess, and to such a thing, you attach a category,

回答这个问题有很多方式，但我想我已经表明，对我来说最清楚的回答是：如果我取一个四维理论——这里我想的是拓扑场论——然后在二维流形上紧化，我就得到一个二维场论。二维拓扑场论，我想，从弦论的早期起就被深入研究过，而对于这样的东西，你会附上一个范畴，

**[00:17:26–00:17:53]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

> of D-branes or boundary conditions. So these come from D-branes in string theory, but here I'm just doing topological field theory. These are boundary conditions, and boundary conditions in theory have a structure of a category because they can interface. Or in physics, you would draw two D-branes and you could have strings stretching from one to another. And the quantization of those strings, that's the Hom spaces in a category. So that's why categories are appearing from a physics point of view.

属于 D 膜或边界条件的范畴。所以在弦论中这些来自 D 膜，但这里我只是做拓扑场论。这些是边界条件，而理论中的边界条件具有范畴的结构，因为它们可以相接。或者在物理学里，你会画两个 D 膜，然后可以有从一个伸到另一个的弦。而这些弦的量子化，就是范畴中的 Hom 空间。所以这就是为什么从物理学家的角度看会出现范畴。

**[00:17:53–00:18:21]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

> But anyway, so what are you supposed to do? Okay, that's somehow trying to motivate why categories, you don't think categories, think I'm just trying to describe a 2D TFT. If you don't like the word category, just replace category means two-dimensional topological field theory. These notions are really equivalent. Okay, so what am I supposed to do in geometry, in the geometric Langlands correspondence?

但不管怎样，那你应该做什么？好，这多少是在试图说明为什么需要范畴——你不要想范畴，就想我只是在描述一个二维拓扑场论。如果你不喜欢“范畴”这个词，就直接把范畴替换成二维拓扑场论。这些概念实际上等价。好，那么在几何中，在几何 Langlands 对应中，我应该做什么？


## §3 几何 Langlands 即镜像对称：Hitchin 模空间上的 A 模型与 B 模型

**[00:18:22–00:18:46]** §3 几何 Langlands 即镜像对称：Hitchin 模空间上的 A 模型与 B 模型 · 构造

> So what is geometric Langlands correspondence from the point of view of this table? Geometric Langlands correspondence is just the same story I'm telling in this slot. Geometric Langlands is this duality I'm talking about in the setting of two manifolds. And in that setting, this is what Kapustin and Witten did, is they explained how geometric Langlands came out of this study.

那么从这张表的角度看，几何 Langlands 对应是什么？几何 Langlands 对应就是我在这个格子里讲的同一个故事。几何 Langlands 就是我在二维流形设定里谈的这个对偶。而在那个设定里，这正是 Kapustin 和 Witten 所做的：他们解释了几何 Langlands 是如何从这项研究中出来的。

**[00:18:46–00:19:16]** §3 几何 Langlands 即镜像对称：Hitchin 模空间上的 A 模型与 B 模型 · 构造

> And they said, while we're supposed to study, you get a version of mirror symmetry. You're supposed to get some A model. These 2D field theories, there's an A model and a B model that are supposed to be identified. So it's a case of mirror symmetry. A model and B model were on these Hitchin moduli spaces. So maybe I'm not going to spend a lot of time with that. Let me just kind of give the highlight of what this looks like. I have a Riemann surface. If C is a Riemann surface, then I'm going to look at this automorphic theory on C.

他们说，我们应该研究的，会得到一种镜像对称的版本。你应该得到某个 A 模型。这些二维场论中，有一个 A 模型和一个 B 模型，它们应该被等同起来。所以这是镜像对称的一个例子。A 模型和 B 模型是在这些 Hitchin 模空间上。所以也许我不会在这上面花太多时间。让我只大致给出它长什么样的要点。我有一个 Riemann 曲面。如果 C 是 Riemann 曲面，那么我要看 C 上的这个自守理论。

**[00:19:17–00:19:46]** §3 几何 Langlands 即镜像对称：Hitchin 模空间上的 A 模型与 B 模型 · 构造

> This is going to be, let me write some letters and then we can try to parse them. I look at some space of holomorphic G bundles on my Riemann surface. That's the moduli space. And I'm supposed to study roughly the A model on its cotangent bundle. But what that means to mathematicians is I'm going to looking at some version of sheaves. So sheaves here means something like I'm studying. So I said I'm supposed to do topology on the A side.

这将是——让我写一些字母，然后我们可以试着解析它们。我看我的 Riemann 曲面上全纯 G 丛的某个空间。那就是模空间。而我大致应该研究它的余切丛上的 A 模型。但对数学家来说，这意味着我要看某种版本的层。所以这里的层意味着类似我在研究……所以我说过，我应该在 A 侧做拓扑。

**[00:19:47–00:20:15]** §3 几何 Langlands 即镜像对称：Hitchin 模空间上的 A 模型与 B 模型 · 构造

> So the thing you should have in mind for a sheaf is like a local system of coefficients, a locally constant coefficient system or a flat connection. So I'm doing some kind of topological coefficient system here. And there's lots of ways of parsing this word in different settings. In fact, there's three different versions. There's something called the de Rham version and the Betti version. And now there's something called the restricted version. There's three versions of them, but roughly you should think of these as constructible sheaves or D-modules.

所以对层，你心里该想的是像局部系数系统、局部常值系数系统或平坦联络。所以我在这里做某种拓扑的系数系统。而在不同设定里解析这个词有很多方式。实际上有三种不同的版本。有一种叫 de Rham 版本，还有 Betti 版本。现在还有一种叫 restricted 版本。它们有三个版本，但大致你应该把这些想成可构造层或 D-模。

**[00:20:15–00:20:42]** §3 几何 Langlands 即镜像对称：Hitchin 模空间上的 A 模型与 B 模型 · 构造

> Okay, and maybe those words don't mean much for people, but this is some version of what the A model on this cotangent bundle is. Okay, so that's some category, and the geometric Langlands correspondence tells you that that category is supposed to be identified by a kind of a mirror symmetry with some B model. And what is the B model? I'm supposed to look at this, now it's somehow, that B side here tends to be much easier to think about.

好，也许这些词对大家没什么意义，但这就是这个余切丛上 A 模型的某种版本。好，所以这是某个范畴；而几何 Langlands 对应告诉你，那个范畴应该通过某种镜像对称与某个 B 模型等同起来。那么 B 模型是什么？我应该看这个；现在它不知怎么——这边的 B 侧往往要好想得多。

**[00:20:42–00:21:11]** §3 几何 Langlands 即镜像对称：Hitchin 模空间上的 A 模型与 B 模型 · 构造

> And the B-side just means I look at the space of flat connections. I look at local systems, G^∨, local systems, C, which at least in one model you can think of as just representations of π_1 of the Riemann surface into G^∨ up to conjugation. It's a very nice concrete algebraic variety, model group. You could just write it down. And what am I supposed to do with it? I'm supposed to look at coherent sheaves on this space.

而 B 侧就是说我看着平坦联络的空间。我看局部系统，G^∨ 局部系统，C 上的局部系统；至少在一种模型里，你可以把它们想成只是 Riemann 曲面的 π_1 到 G^∨ 的表示，模掉共轭。这是一个非常好的、具体的代数簇，模群〔?〕。你可以直接把它写下来。那我该拿它做什么？我应该看这个空间上的凝聚层。

**[00:21:12–00:21:50]** §3 几何 Langlands 即镜像对称：Hitchin 模空间上的 A 模型与 B 模型 · 构造

> So what does coherent sheaves mean? It means families of vector spaces varying holomorphically. Yeah, maybe I should have just said what sheaves mean here. This is locally constant, in some sense, families of vector spaces, of vector spaces, and this is holomorphic families of vector spaces. All right, so this is what the geometric Langlands conjecture says. And I'm not, it's this kind of mirror symmetry statement relating these two spaces.

那么凝聚层是什么意思？它意味着全纯变化的向量空间族。对，也许我本该直接说这里的层是什么意思。这在某种意义上是局部常值的向量空间族、向量空间族，而这个则是全纯的向量空间族。好，所以这就是几何 Langlands 猜想所说的。而我不是……它是这种把这两个空间联系起来的镜像对称陈述。


## §4 局部 Langlands 的范畴形式与阿代尔语言

**[00:21:50–00:22:21]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

> I don't want to spend a lot of time with that. What I want to do is try to relate that to something that number theorists would relate to. And for a long time, that was, again, kind of obscure. Why does this kind of statement, which might resonate, it took some time also to resonate with physics, but eventually resonated with Kapustin-Witten, why should this resonate with what number theorists would say in this setting? You can kind of convince yourself, okay, if I'm doing a curve over a finite field, I can try to say the same words. But what about these two manifolds? These are the two manifolds I care about most in number theory.

我不想在这上面花很多时间。我想做的是试着把它与数论学家会联系到的东西联系起来。而在很长时间里，那同样是有点晦涩的。为什么这种陈述——它可能会引起共鸣，它也花了一些时间才与物理学产生共鸣，但最终与 Kapustin–Witten 产生了共鸣——为什么它应该与数论学家在这个设定里会说的东西产生共鸣？你大概能说服自己，好，如果我在做有限域上的曲线，我可以试着说同样的话。但这些二维流形呢？这些是我在数论中最关心的二维流形。

**[00:22:22–00:22:54]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

> So why is that the same? And, okay, so now, okay, maybe I should go over here. So you might say, like, in number theory, who is even talking about categories and equivalents? And the short answer is, I think, until the last five years, very few people in number theory thought there were any categories and equivalences around. So it was, again, didn't look at all like this. But in the last five years, things have changed very radically. So let me tell you what happens in this local arithmetic setting.

那么为什么这是同一回事？而且，好，那么现在，也许我该到这边来。你可能会说，比如，在数论里，到底有谁在谈范畴和等价？简短的回答是，我想，直到最近五年，数论里很少有人觉得周围存在什么范畴和等价。所以它又是，看起来完全不像这样。但最近五年，事情非常剧烈地变了。所以让我讲讲在这个局部算术设定里发生了什么。

**[00:22:54–00:23:18]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

> So here I have F, say, let's say I have a number field, finite extension of Q_p. So what are we supposed to do here? And you could ask, where did the categories come from? So there is a category that's been there all around, all along in the Langlands Program. I took, I take this, find this p-adic field and I take my group G.

所以这里我有 F，比如说，假设我有一个数域，Q_p 的有限扩张。那我们在这里应该做什么？你可能会问，这些范畴从哪里来？所以有一个范畴一直都存在于 Langlands 纲领中。我取这个 p-进域，然后取我的群 G。

**[00:23:18–00:23:49]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

> And again, this appeared in Sol's talks. I take G and I look at the p-adic points of G. So look at G of my field F. By the way, I guess I'm being unfair to the Archimedean fields. So really, I should also have a slot here for somewhere. There's yet another two manifolds, which is something like R. Archimedean local fields sit in here too. But let me just continue to be unfair to them. So what the local Langlands correspondence is about is about representation theory of

而且这同样出现在 Sol 的报告里。我取 G，然后看 G 的p-进点。也就是看我的域 F 上的 G。顺便说一句，我想我对 Archimedes 域不公平了。所以实际上，我这里也应该为某个东西留一个格子。还有另一类二维流形，大概是 R 之类的。Archimedes 局部域也坐在这里。但让我继续对它们不公平吧。那么局部 Langlands 对应所关于的，是关于……的表示论

**[00:23:49–00:24:19]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

> P-adic groups. And, okay, what representations? There's an adjective I could look at, smooth representations. This is basically a notion of continuity, even though it's called smoothness. So kind of the relevant notion of continuity. So there's a category of representations. These are typically infinite-dimensional representations, and these are the things that appear locally. Now, in the way the Langlands Program is usually phrased, it's about irreducible representations there. But if I have a group, and I set a representation, I can form a category.

p-进群的表示论。而且，好，什么表示？有一个形容词我可以看，光滑表示。这基本上是一种连续性的概念，尽管它被称为光滑性。所以是相关的那种连续性概念。于是有一个表示的范畴。这些通常是无限维表示，而这些是局部出现的东西。现在，按照 Langlands 纲领通常的表述方式，它关心的是那里的不可约表示。但如果我有一个群，并且设一个表示，我就能构成一个范畴。

**[00:24:19–00:24:51]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

> I don't look just at the irreducibles. I look at all representations, all continuous representations. And they have interesting maps between them. There's interesting extensions between them. There's interesting families of them. I can try to do harmonic analysis. Again, like Sol was saying, you can look at some G-space and look at some big representations coming from functions under G-space. Those are very far from irreducible. So you want to think of harmonic analysis. Big families of representations. That all sits inside of here. So in the Langlands correspondence, you really want to understand not just irreducibles, but this whole category.

我不只看不可约表示。我看所有表示，所有连续表示。它们之间有有趣的映射。它们之间有有趣的扩张。它们有有趣的族。我可以试着做调和分析。同样，像 Sol 说的，你可以看某个 G-空间，看从 G-空间上的函数来的某些大表示。那些离不可约非常远。所以你想的是调和分析。表示的大家族。所有这些都坐在这里面。所以在 Langlands 对应中，你真正想理解的不仅不可约表示，而是整个范畴。

**[00:24:52–00:25:24]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

> So what I'm trying to convince you is this category is essentially what this A_G is supposed to be. So this A_G of my mock 2-manifold is going to contain this as a full subcategory. So I can tell you some words, this again also appears at the end of Sol's talk, that the kind of things that appear here are like these pure inner forms and pure inner forms of Levi subgroups. It's kind of a bigger, the thing you need to put here turns out to be bigger. It's still a representation theory category, but it involves a whole family of groups at once.

所以我想说服你们的是，这个范畴基本上就是 A_G 应该是的东西。所以我的这个拟二维流形的 A_G 将把这个作为一个全子范畴包含进去。所以我可以给你们一些词——这也出现在 Sol 报告的末尾——这里出现的那类东西像是这些纯内形式，以及 Levi 子群的纯内形式。它有点大，你需要放在这里的东西事实证明更大。它仍然是一个表示论范畴，但它同时涉及一整个群的族。

**[00:25:24–00:25:55]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

> But I think we can ignore that for this purpose. So basically, the category you're studying in local language is this category, and that's essentially what you should think of A_G. Okay? Great. So now, suppose you're doing representation theory. Someone tells you that irreducible representations corresponds to points of some space. So maybe we should think of graduate school. I never learned this in grad school, but, you know, just think of the spectral theorem. You have just the representation of the group R of an operator.

但我想为了这个目的我们可以忽略它。所以基本上，你在局部语言中研究的范畴就是这个范畴，那基本上就是你该想成 A_G 的东西。好吗？很好。那么现在，假设你在做表示论。有人告诉你，不可约表示对应于某个空间的点。所以也许我们该想想研究生院。我在研究生院从没学过这个，但，你知道，就想谱定理。你有一个群 R 的表示，或者一个算子。

**[00:25:55–00:26:19]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

> Representations of R, maybe self-adjoined operator, you know, spectrally decompose over a dual R. You can write down, okay, I'm trying to state the spectral theorem without success, but you can take big representations of an R, big self-adjoined operators, and you can decompose them into some kind of generalized eigenspaces. So what is a generalized eigenspaces? It's a family of vector spaces labeled by the characters of your group.

R 的表示，也许是自伴算子，你知道，在 R 的对偶上作谱分解。你可以写下——好，我正试图陈述谱定理但没成功——但你可以取 R 的大表示，大的自伴算子，然后可以把它们分解成某种广义特征空间。那么广义特征空间是什么？它是一族由你的群的特征标来标记的向量空间。

**[00:26:20–00:26:52]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

> That's kind of what harmonical analysis does. You take big representations and you decompose them into families of vector spaces labeled by irreducibles. So now I just want you to change the terminology. When someone tells you family of vector spaces parametrized by space, use the word sheaf. It's the same thing that appears in the spectral theorem, but now I'm doing sheaves in the setting of algebraic geometry. We're told that these guys are supposed to correspond to Galois representation. Irreducibles in here correspond to points in some space.

这就是调和分析大概做的事。你取大表示，把它们分解成由不可约表示标记的向量空间族。所以现在我只想让你们改变术语。当有人告诉你由空间参数化的一族向量空间时，就用“层”这个词。这与谱定理中出现的是同一个东西，但现在我是在代数几何的设定里做层。我们被告知，这些东西应该对应于 Galois 表示。这里的不可约表示对应于某个空间中的点。

**[00:26:52–00:27:17]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

> Big things in here should correspond to big things in here. So what are big things here? So here, I said I'm supposed to look at the space of Galois representations. So LocSys_{G^∨} here is just my, this is just a stand-in for the space of representations of the local Galois group. That's where the Langlands parameters live.

这里的大东西应该对应于这里的大东西。那么这里的大东西是什么？这里，我说过我应该看 Galois 表示的空间。所以这里的 LocSys_{G^∨} 只是我的，这只是局部 Galois 群的表示空间的一个替身。那就是 Langlands 参数生活的地方。

**[00:27:19–00:27:51]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

> And now, rather than thinking of them point by point, I want you to think about multiplicity spaces, families of vector spaces over this space. But I'm on the algebraic geometry side. I'm on the B side. So I'm looking at coherent sheaves on this space, which is the same thing I have over here. So it's kind of amazing. This has only appeared, I think, in the last maybe three, five years. But if you went to the IHES workshop on the Langlands that's kind of Corvallis 2 or 3,

而现在，不要一点一点地想它们，我要你们想重数空间，这个空间上的向量空间族。但我在代数几何这一侧。我在 B 侧。所以我看这个空间上的凝聚层，这与我在这边有的是同一个东西。所以这有点惊人。我认为这只是最近也许三、五年才出现的。但如果你去参加那个关于 Langlands 的 IHES 工作坊，那有点像 Corvallis 2 或 3，

**[00:27:51–00:28:23]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

> Then, all of a sudden, all the local Langlands correspondents in all the settings, the p-adic one, the l-adic one, the geometric one, they're all basically said as of this form. They're an equivalence of categories, or maybe a full embedding of categories. So this is kind of how local Langlands stands as of, you know, this summer. It's supposed to be this thing, and, you know, think of it as a victory for this picture, because that topological field theory picture was trying to say that all along. It just took a while for the number theory to come to that language.

然后，突然间，所有设定里的局部 Langlands 对应——p-进的、ℓ-进的、几何的——基本上都是以这种形式来陈述的。它们是范畴的等价，或者也许是范畴的全嵌入。所以这就是截至这个夏天局部 Langlands 所处的大致状态。它应该是这个东西，而且你知道，把它看成这幅图景的一次胜利，因为那个拓扑场论图景一直想说的就是这个。只是数论花了一阵子才走到那种语言。

**[00:28:23–00:28:56]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

> The most famous thing, let me just say, is there's an amazing paper, I should just give one reference, which is this amazing paper of Fargues and Scholze. And they really formulate the local Langlands conjecture in this way. Okay, so now I've given you something about four-manifolds, something about three-manifolds, something about two-manifolds. And so the claim is that the local global Langlands correspondences can all be phrased as the two sides of this table.

最有名的一件事，让我只说，有一篇惊人的论文——我应该只给一个参考文献——就是 Fargues 和 Scholze 这篇惊人的论文。他们真的以这种方式表述了局部 Langlands 猜想。好，那么现在我已经给你们讲了四维流形的一些东西、三维流形的一些东西、二维流形的一些东西。所以主张是，局部和整体的 Langlands 对应全都可以表述为这张表的两侧。

**[00:28:56–00:29:31]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

> Yeah, yeah, I'll explain the adelic part. The adelic part is not a different part of the table. It's the same table. Yeah, maybe I'll say a little later. It's just the adelic, yeah, I think there's a fundamental difficulty for people like me who didn't grow up with adells when you first hear this. When number theory says adells, you shouldn't really hear it too loudly. You should hear, I pick a finite collection of primes and I do something cool there, but then I allow that finite collection to vary.

对，对，我会解释阿代尔的部分。阿代尔部分不是表的另一个部分。它是同一张表。对，也许我过一会儿再说。它就是阿代尔——对，我认为对像我这样不是伴随阿代尔长大的人来说，第一次听到这个会有一种根本的困难。当数论说阿代尔时，你真不该把它听得太响。你应该听成：我挑有限多个素数，在那里做某种很酷的事，但然后我允许这个有限集合变化。

**[00:29:33–00:30:00]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

> I don't fix which primes I'm doing something interesting yet, I'm allowing them to vary. And that's something that's extremely, maybe I should, I was going to say this later, Witten noticed in 1988, if not before, he has this beautiful paper on quantum field theory, Grassmannians and algebraic curves, and he points out that the structure that people do in conformal field theory is adelic, and it's very parallel to things you do in class field theory. You have a Riemann surface, you have, you study correlation functions, you put a bunch of operators at some finite collection of points,

我还没有固定要在哪些素数上做有趣的事，我允许它们变化。这是某种极其——也许我应该——我本来想晚点说这个：Witten 在 1988 年，如果不是更早，就注意到了；他有一篇漂亮的论文，关于量子场论、Grassmann 流形和代数曲线，他指出人们在共形场论里做的结构是阿代尔的，而且它与你在类域论里做的事非常平行。你有一个 Riemann 曲面，你研究关联函数，在一些有限多个点上放一堆算子，

**[00:30:01–00:30:25]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

> Secretly, you could think at all other points I'm putting the vacuum, putting the identity operator. So you might think I'm doing something at every single point, but at only finitely many points am I doing something interesting. And that's what correlation functions are about. So the basic things one does in quantum field theory already have an adelic flavor if you choose to say them that way. The adelic just means I'm not going to tell you which finitely many points, can basically take the union over all of them.

暗地里，你可以想成在所有其他点我都放着真空，放着恒等算子。所以你可能会想我在每一个点都做了些什么，但我只在有限多个点上做有趣的事。这就是关联函数所关于的。所以量子场论里做的基本事情，如果你选择那样说，已经带有阿代尔的味道。阿代尔只是说我不会告诉你哪些有限多个点，基本上可以取遍所有有限集合的并。

**[00:30:26–00:31:11]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

> So that's kind of fundamentally where adelic things live. It's not a different story. It's the same story, but I haven't given you local operators yet. That's why it's not appearing yet because I haven't given you, and that's going to be the next thing. I'm going to give you defects. Once you put a bunch of defects, you will see that adelic things come up. Other questions? All right. So let me now change gears. And instead of trying to go, you know, you could, if you're very ambitious, you can try to go down to one manifold and

所以这大致就是阿代尔的东西从根本上生活的地方。它不是另一个故事。它是同一个故事，但我还没有给你们局部算子。这就是为什么它还没有出现，因为我还没有给你们——那将是下一件事。我要给你们缺陷。一旦你放上一堆缺陷，你就会看到阿代尔的东西冒出来。还有其他问题吗？好。那么让我现在换挡。与其试图往下——你知道，如果你非常有雄心，你可以试着下到一维流形，并且


## §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构

**[00:31:11–00:31:40]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

> That's one direction. This chart is mostly empty in that case. There's something called the local geometric Langlands correspondence, which happens down here. But that's sort of off the beaten path, so to speak. What I'd like to do instead is not add to more, ignore the categories, go back in the level of vector spaces, but I'm going to make life interesting by introducing defects. So that's the main structure in the quantum field theory from some point of view.

那是一个方向。在这种情况下这张表大部分是空的。有一种叫局部几何 Langlands 对应的东西，发生在下面这里。但那可以说是有点偏离主路。我反而想做的是不再往上加更多，忽略范畴，回到向量空间的层次，但我要通过引入缺陷让事情变得有趣。所以从某种角度看，这就是量子场论中的主要结构。

**[00:31:40–00:32:10]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

> In fact, I can study defects. So I'm going to add defects or study defects in this theory. And what options do I have? I have a four-dimensional theory. I could talk about dimensions 0, 1, 2, and 3. So these would be called local operators or point defects. And these would be called line operators, surface operators. And these are things that are called boundary conditions or domain walls, depending on the setup. So this will be tomorrow.

事实上，我可以研究缺陷。所以我要在这个理论里加缺陷，或者研究缺陷。我有什么选项？我有一个四维理论。我可以谈维数 0、1、2 和 3。所以这些会被称为局部算子或点缺陷。而这些会被称为线算子、曲面算子。还有这些根据设定不同，被称为边界条件或畴壁。所以这将是明天的事。

**[00:32:11–00:32:42]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

> I want to focus on this one. And which are the most interesting in a structural sense? You can actually recover. There's a nice way of going up this ladder. If you understand defects of one dimension, you can recover the previous one. But let me start here and try to work my way up. So what are the structure, what kind of things appear as defects in this theory, and what do they have to do with things that appear in the Langlands Program? When am I supposed to stop?

我想集中讲这一个。而从结构的意义上说，哪些是最有趣的？你实际上可以恢复。沿着这个梯子往上走有一种很好的方式。如果你理解一维的缺陷，你就能恢复前一个。但让我从这里开始，试着一步步往上走。那么结构是什么，这个理论里有什么样的东西作为缺陷出现，它们与 Langlands 纲领里出现的东西有什么关系？我该在什么时候停？

**[00:32:48–00:33:21]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

> Oh, brilliant. Thank you. Okay, so let's start at the bottom, dimension zero, or local operators. And you can ask, what are the local operators in this field here? What are the defects I can think about adding at points of spacetime? So there's names to put here in physics language. This has to do with things like Coulomb branch operators.

哦，太好了。谢谢。好，那么让我们从底部开始，维数零，也就是局部算子。你可以问，这里的这个场里局部算子是什么？我可以在时空的点上加什么样的缺陷？所以在物理学的语言里有一些名字可以放在这里。这与 Coulomb 分支算子之类的东西有关。

**[00:33:21–00:33:51]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

> Let me just give you some indication. Last time when we talked about the Maxwell theory, in quantum Maxwell theory, I talked about it on a three-manifold, and I had some space of connections, U(1) connections on a three-manifold, which looked like some space of connections, some honest space of connections, some honest space, modulo, or maybe I could think of it as cross, the classifying space of U(1).

让我只给你们一点提示。上次我们谈 Maxwell 理论时，在量子 Maxwell 理论中，我在一个三维流形上谈它，我有某个联络空间，三维流形上的 U(1) 联络，它看起来像某个联络空间、某个真正的联络空间、某个真正的空间，模掉，或者也许我可以把它想成与 U(1) 的分类空间的乘积。

**[00:33:51–00:34:19]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

> The space, this is just an annoying way of saying that a U(1) connection always has automorphisms, just U(1) symmetry, because U(1) is abelian, every connection always has some automorphisms of a U(1). So when I pass the cohomology of this space, it has a factor, it has some cohomology of the honest, this part, but it also has the cohomology of U(1), which is also known as CP∞,

这个空间，这只是用一种烦人的方式说：一个 U(1) 联络总是有自同构，就是 U(1) 对称性，因为 U(1) 是阿贝尔的，每个联络总是有 U(1) 的某种自同构。所以当我取这个空间的上同调时，它有一个因子，它有真正的这个部分的一些上同调，但它也有 U(1) 的上同调，也就是大家知道的 CP∞，

**[00:34:19–00:34:50]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

> And this part looks like polynomials in one variable of degree two. So this is the ring of local operators in this topological Maxwell theory. There's a polynomials in one variable that appear. For a general group, for G non-abelian, you see the cohomology of the classifying space of the group, which looks like functions, instead of polynomials in one variable, it looks like functions on the Cartan mod of the Weyl group invariant.

而这个部分看起来像一元、生成元为二次的多项式。所以这就是这个拓扑 Maxwell 理论中局部算子的环。出现了一些一元多项式。对于一般的群，对于非阿贝尔的 G，你看到群分类空间的上同调，它看起来像函数；不是一元多项式，它看起来像 Cartan 上、对 Weyl 群取不变量的函数。

**[00:34:50–00:35:16]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

> So functions in rank many variables. So there's a polynomial ring that appears in this thing. That's the ring of the physicists who are engaged here and know these as the Coulomb branch operators. This space appears as the Coulomb branch of this 4D theory. Now, so there are some operators in this theory that act in this way. They're kind of subtler to see on the spectral side, on the B side.

所以是秩那么多个变量的函数。于是这个东西里出现一个多项式环。那是在这里工作的物理学家所知道的环，他们把这些称为 Coulomb 分支算子。这个空间作为这个四维理论的 Coulomb 分支出现。现在，这个理论里有一些算子以这种方式作用。它们在谱侧、在 B 侧要微妙一些才能看到。

**[00:35:17–00:35:45]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

> They require some derived thinking in order to see them. Let me not try to say them. Let me just, in fact, I want to pass out of local operators pretty quickly. Let me just say some places in the literature where these guys play a role in the Langlands Program. I think the most, the first place where these kind of operators played a role in the Langlands Program is in work of Arinkin and Gaitsgory.

要看到它们需要一些导出性的思考。让我不要试着说它们。让我只，事实上，我想相当快地离开局部算子。让我只说文献里这些家伙在 Langlands 纲领中扮演角色的几个地方。我想，这类算子在 Langlands 纲领中第一个扮演角色的地方，是 Arinkin 和 Gaitsgory 的工作。

**[00:35:45–00:36:13]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

> They looked exactly at the study of these polynomial rings, and maybe their main observation, maybe it sounds kind of disappointing, is that this ring acts by zero on the kind of spaces you study in Geometric Langlands on a Riemann surface. It turns out to be a deep observation, that these operators all act by zero.

他们恰恰研究这些多项式环，而也许他们的主要观察——也许听起来有点令人失望——是这个环以零作用在你在 Riemann 曲面上的几何 Langlands 中研究的那类空间上。事实证明这是一个深刻的观察：这些算子全都以零作用。

**[00:36:13–00:36:38]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

> Because if you think about what is H mod W, that's where the characteristic polynomial of an element lies. So secretly there's an endomorphism lying around, and you're saying its characteristic polynomial is zero. So that means that there's some nilpotent symmetries, some nilpotent endomorphism, some nilpotent operator around. I can explain it out of this talk if people want.

因为如果你想想 H 模 W 是什么，那是元素特征多项式所在的地方。所以暗地里有一个自同态躺在那里，而你说它的特征多项式是零。所以这意味着存在某种幂零对称性、某个幂零自同态、某个幂零算子。如果大家想听，我可以在本报告之外解释。

**[00:36:38–00:37:09]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

> And this is exactly related to what's known as the Arthur nilpotent. This is part of the Arthur SL_2, which is kind of one of the deeper things in the Langlands Program, the appearance of this Arthur SL_2 as something detecting having to do with more refined structures in the Langlands Correspondence. So this was somehow, the fact that there's nilpotent was the fact that the operator acted by zero. In the arithmetic Langlands Program, this has appeared in an even more subtle way. There's something known as the Venkatesh conjectures.

而这恰恰与所谓的 Arthur 幂零元有关。这是 Arthur SL_2 的一部分，它算是 Langlands 纲领里较深的东西之一：这个 Arthur SL_2 的出现，作为某种探测 Langlands 对应中更精细结构的东西。所以这在某种意义上——存在幂零元，就是算子以零作用这件事。在算术 Langlands 纲领中，这以更微妙的方式出现过。有一种东西叫 Venkatesh 猜想。

**[00:37:09–00:37:37]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

> Venkatesh conjectures having to do with kind of derived structure, derived structures in the Langlands correspondence, and he found some exterior algebra that acted on these cohomology of locally symmetric spaces. He found some interesting exterior algebra, and that exterior algebra is part of this ring of local operators.

Venkatesh 猜想涉及 Langlands 对应中的导出结构，而他找到了某个作用在这些局部对称空间的上同调上的外代数。他找到了一些有趣的外代数，而那个外代数是这个局部算子环的一部分。

**[00:37:37–00:38:02]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

> You know, this is just kind of supposed to be a roadmap, I don't have time to explain what these are, but just to say that even this ring of local operators is something that's played a role, it's a very subtle role, that's only again been discovered in the last decade, where DC is. But these are things that are known in the arithmetic situation, both the Arthur SL_2 and this Venkatesh exterior algebra, and they come from, in some sense, from these local operators. Okay.

你知道，这大概只是一张路线图，我没有时间解释这些是什么，但只是说，即使这个局部算子环也是某种扮演过角色的东西，一个非常微妙的角色，又是最近十年才被发现的，〔?〕。但这些是在算术情形中已知的东西，既有 Arthur SL_2，也有这个 Venkatesh 外代数，它们在某种意义上来自这些局部算子。好。


## §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈

**[00:38:02–00:38:28]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> So let me try to get to things that are more recognizable without having to be all derived and crazy. The main source of wisdom in this whole subject, the way the whole subject started from, has to do with line operators. That's the key structure both in the physics and in the number theory. So what are the line operators?

所以让我试着走向更容易辨认的东西，而不必全都是导出而疯狂的。整个这门学科中智慧的主要来源、整个学科开始的方式，与线算子有关。那是在物理学和数论两边都关键的结构。那么线算子是什么？

**[00:38:29–00:38:58]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> So what I want to say is that in the A_G, so we have these two sides, in this A theory and the B theory, and what corresponds to the line defects, so these one-dimensional defects, in the A theory these will exactly be the Hecke operators, un-ramified Hecke operators, that Sol is explaining, so the main mechanism you relate the two sides.

所以我想说的是，在 A_G 中，我们有这两侧，在这个 A 理论和 B 理论中，对应于线缺陷——也就是这些一维缺陷——的东西，在 A 理论中恰恰是 Hecke 算子，非分歧的 Hecke 算子，也就是 Sol 在解释的，那是你把两侧联系起来的主要机制。

**[00:38:58–00:39:31]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> And on the spectral side, there will be something. So the Hecke operators in the physics go by the name of 't Hooft loops. And these guys correspond to what are known in physics as Wilson loops. And this electromagnetic duality exchanges Wilson loop and 't Hooft loops. And these are trace functions, trace functions of representations. So let me try to say a little bit what these words are.

而在谱侧，会有某个东西。所以物理学中的 Hecke 算子以 't Hooft 圈的名字出现。而这些家伙对应于物理学中称为 Wilson 圈的东西。而电磁对偶交换 Wilson 圈和 't Hooft 圈。而这些是迹函数，表示的迹函数。所以让我试着讲一点这些词是什么。

**[00:39:32–00:40:00]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> So what is an 't Hooft operator in physics? And again, physics, let me just talk about abelian, the Maxwell theory. In the U(1) theory, you have something you can do, which is one of the first examples of a defect. It's the 't Hooft loop. In that case, it should really be called the Dirac loop. You can change your physics by creating an electric magnetic monopole.

那么物理学中 't Hooft 算子是什么？同样，物理学，让我只谈阿贝尔理论，Maxwell 理论。在 U(1) 理论里，你可以做一件事，它是缺陷的最早例子之一。就是 't Hooft 圈。在那种情况下，它真的应该叫 Dirac 圈。你可以通过制造一个电磁单极子来改变你的物理。

**[00:40:01–00:40:31]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> So you can imagine that you're studying physics on some space-time, so I have, say, here's my space cross time, and I'll write some loop, study some loop in here, and I imagine that this is, maybe this is not, so imagine that this is like the world line of a magnetic monopole. Maybe I should just draw a straight line so it looks less confusing.

所以你可以想象你在某个时空上研究物理，比如说，这里是我的空间乘时间，然后我画某个圈，在这里研究某个圈，我想象这是——也许这不是——所以想象这像磁单极子的世界线。也许我该直接画一条直线，看起来没那么令人困惑。

**[00:40:32–00:41:00]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> So you can imagine this is an example of a defect is having a magnetic monopole. Now, what does that mean that magnetic monopole? It means in particular that this description, you know, we don't see them in nature and these are exactly places where this description via the electromagnetic potential breaks down. So it means that you have a U(1) bundle with connection on the complement of this. You don't, it's, you have a singularity along this loop. It's really a defect in the sense that

所以你可以想象，这是一个缺陷的例子：有一个磁单极子。现在，磁单极子意味着什么？它尤其意味着这个描述——你知道，我们在自然界看不到它们——而这些正是通过电磁势来描述失效的地方。所以它意味着你在这个的补集上有一个带联络的 U(1) 丛。你没有——它是——你沿着这个圈有一个奇点。它真的是一个缺陷，意义在于

**[00:41:00–00:41:29]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> Along the world line of a monopole, my U(1) connection kind of becomes singular. So my U(1) bundle is only defined on the complement of this loop, and the way I can detect that there's something going on there is by Gauss's law. I can kind of take this magnetic monopole and take a little two-sphere around it, and I'm in four dimensions, so the link of a line is a two-sphere, and you integrate your F on this two-sphere, and that tells you how many monopoles are inside of there.

沿着单极子的世界线，我的 U(1) 联络变得奇异。所以我的 U(1) 丛只在这个圈的补集上有定义，而我能探测到那里有事情发生的方式是 Gauss 定律。我可以把这个磁单极子拿来，在它周围取一个小二维球面，而我在四维里，所以一条线的链环是一个二维球面，你在这个二维球面上积分你的 F，那会告诉你里面有多少个单极子。

**[00:41:30–00:42:00]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> That's a magnetic flux through there. So, you, um, the, the, the, a 't Hooft loop is the non-abelian version of creating a monopole. And, um, so, how are you, how does this look like an operator? Okay, no, sorry, maybe I should, before I go too often. So, so the idea is that I'm going to introduce singularities in my fields, that's this defect, I'm going to measure them by some integral, like a Chern class thing, by an unlinking sphere.

那是穿过那里的磁通量。所以，呃，这个，'t Hooft 圈是制造单极子的非阿贝尔版本。那么，它看起来怎么像一个算子？好，不，抱歉，也许我应该，在我走得太频繁之前。所以，想法是：我要在我的场里引入奇点，这就是这个缺陷，我要用某个积分来测量它们，像是 Chern 类的东西，用环绕球面来测。

**[00:42:00–00:42:32]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> So that's the monopole number. In the non-abelian case, the analog of monopole number, this analog of the monopole number ends up being given, labeled by an irreducible representation of the Langlands dual group. I mean, you can really think about it as really given by some conjugacy class in your, in your, okay, maybe let me not spell this out, but you just see what the label, this has to do with solving Yang-Mills equations on this sphere.

所以那就是单极子数。在非阿贝尔情形，单极子数的类比，这个单极子数的类比最终是由 Langlands 对偶群的一个不可约表示来标记的。我是说，你真的可以把它想成由你的某个共轭类给出的，在你的——好，也许让我不要把这讲清楚，但你只看到这个标记是什么，这与在这个球面上解 Yang–Mills 方程有关。

**[00:42:32–00:43:00]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> And you see there's representations of a dual group appearing. So that's a label. So here in the case of U(1), the dual group is again U(1), and I'm seeing an integer. My monopole number is just an integer. So why is this an operator? Why am I thinking about this as an operator? Again, I'm thinking about here, here's my kind of picture. I'm doing topological field here, so I'm not being careful at which direction of time, you know, Lorentzian versus, you know.

然后你看到对偶群的表示出现。所以那是一个标记。所以这里在 U(1) 的情形，对偶群还是 U(1)，而我看到的是一个整数。我的单极子数只是一个整数。那为什么这是一个算子？为什么我把它想成一个算子？同样，我在这里想，这是我的图景。我在这里做拓扑场论，所以我不在乎时间的方向，你知道，Lorentzian 对，你知道。

**[00:43:00–00:43:32]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> I'm thinking of this manifold going here. Maybe here's some kind of funky loop it's on. Here, if I have a three-manifold cross time, and I can imagine taking a loop inside of the three-manifold cross time, I have a cool bordism now. On the two ends, I have just my plain old three-manifold. So this gives me some operator from the Hilbert space associated to the three-manifold to itself, considering the quantum field theory on this picture. That's just a 't Hooft loop operator.

我想象这个流形这样延伸。也许这里有什么奇异的圈，它在这个流形上。这里，如果我有一个三维流形乘时间，我可以想象在三维流形乘时间里取一个圈，我现在有一个很酷的配边。在两个端点，我只有我那普通的三维流形。所以这给了我某个从与三维流形关联的 Hilbert 空间到它自身的算子，考虑这幅图景上的量子场论。那只是一个 't Hooft 圈算子。

**[00:43:32–00:44:00]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> So that's kind of formally where we're getting operators from. Now, what does this have anything to do with a Hecke operator? And this, again, was a beautiful observation of Kapustin-Witten, that 't Hooft loops exactly correspond to Hecke operators. So in order to draw that, let me just drop a dimension. Well, I guess I keep drawing it the same way. So what Kapustin-Witten essentially says, not quite say it this way, but

所以这大致就是我们形式上得到算子的地方。那么，这与 Hecke 算子有什么关系？而这同样是 Kapustin–Witten 一个漂亮的观察：'t Hooft 圈恰好对应于 Hecke 算子。所以为了画出这一点，让我降一维。嗯，我想我还是用同样的方式画。那么 Kapustin–Witten 本质上说的是——不完全是这种说法，但

**[00:44:00–00:44:30]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> I imagine taking my M across time, and if I'm doing the topological theory, you can imagine, here I'm drawing a sphere, I'm kind of working, my picture is now, if you like, I'm dropping a dimension, the line is coming out of the board. Now, in a topological field theory, we said time evolution is trivial. So instead of writing this big old cylinder, imagine just shrinking it, collapsing it. Because nothing is happening, nothing is happening, nothing is happening, nothing is happening.

我想象取我的 M 乘时间，如果我在做拓扑理论，你可以想象，这里我画一个球面，我在某种程度上工作，我的图景现在是，如果你愿意，我降了一维，线正从黑板上穿出来。现在，在拓扑场论中，我们说过时间演化是平凡的。所以与其画这个大大的旧圆柱，不如想象直接把它缩掉、塌缩掉。因为什么都没发生，什么都没发生，什么都没发生，什么都没发生。

**[00:44:30–00:45:01]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> Something happened, nothing's happening, nothing's happening. So let's just collapse time. So if you collapse time, you get something a little funny. You get this kind of funny thing called the UFO, or the ravioli, or it has different names. I basically take this M, and I have a point where something happened. This is M glued to M on the complement of this point. I've just collapsed, I've taken, shrunk all the air out of this picture. Does that make any sense to you?

有事发生了，什么都没发生，什么都没发生。所以我们把时间塌缩掉。那么，如果你塌缩时间，你会得到有点好笑的东西。你得到这种有趣的东西，叫 UFO，或者意大利饺子（ravioli），或者它有不同名字。我基本上取这个 M，我有一个事情发生了的点。这是 M 在这一点之外与 M 粘合。我刚刚塌缩了、取掉了、把这幅图里的所有空气都抽干了。这你们能理解吗？

**[00:45:02–00:45:28]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> Where I get this space? Just take this picture of m cross an interval minus a sphere, and now just shrink time until these two collapse, and then I still have a little bubble that I've cut out here. And so what does it mean to study theory on this? You're studying a bundle on this, or connection on this, is a pair of connections on m that are the same away from one point.

我在哪里得到这个空间？只需取这幅 M 乘区间再减掉一个球面的图，现在只要缩小时间直到这两者塌缩，然后我这里还是有一个挖出来的小泡泡。那么在这个上面研究理论意味着什么？你在这上面研究一个丛，或者在这上面一个联络，就是 M 上的一对联络，它们在离开一点的之外是相同的。

**[00:45:30–00:46:02]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> So the fundamental geometry is pairs of bundles that are identified away from one point, and that's exactly where Hecke correspondents come from. This is analog of an isogeny of an elliptic curve, p-isogeny. You're identifying two things away from one point. So Kapustin-Witten explained that this is, that Hecke operators really have this interpretation, if you like, there's a dynamic version. Physics adds time, kind of inflates this into a nicer picture, where you think of there's something dynamic opening on, as opposed to Hecke operators, which are classically kind of static things you just do in number theory.

所以基本几何是一对在一点之外被等同起来的丛，而 Hecke 对应正是从这里来的。这是椭圆曲线的同源的类比，p-同源。你在一点之外把两个东西等同起来。所以 Kapustin–Witten 解释了这个，Hecke 算子确实有这个解释，如果你愿意，有一个动力学的版本。物理学加上时间，把这吹胀成一幅更好的图景，其中你想某种动力学的东西正在打开，相对于 Hecke 算子——它们在经典上是你在数论里做的某种静态的东西。

**[00:46:02–00:46:30]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> So, okay, that's very schematic, but that's the idea of where Hecke operators are going to correspond from. And now what do they correspond to on the dual side? Wilson loops are much simpler things. What are Wilson loops in physics? If I have a loop and I have some gauge field, so if I have some G dual gauge field, so I have a connection on some G dual bundle,

所以，好，这非常示意，但这就是 Hecke 算子将从哪里对应过来的想法。那么它们在 Galois 侧对应什么？Wilson 圈是简单得多的东西。物理学中 Wilson 圈是什么？如果我有一个圈，我有某个规范场，所以如果我有某个 G 对偶规范场，那么我在某个 G 对偶丛上有一个联络，

**[00:46:30–00:46:58]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> And I pick V, a representation of this dual group. Then I can take the associated bundle. This gives me just a V bundle, a connection with just an ordinary vector bundle with connection. So maybe you were already thinking already vector bundles, so ignore the group if you want. If I have a vector bundle with connection and I have a loop, I can do something very nice. I could take trace of the holonomy.

然后我取 V，这个对偶群的一个表示。那么我可以取伴随丛。这给了我一个 V 丛，一个联络，就是一个普通的带联络的向量丛。所以也许你已经在想向量丛了，那如果你想，就忽略群。如果我有一个带联络的向量丛，我有一个圈，我可以做一件非常好的事。我可以取和乐的迹。

**[00:46:59–00:47:29]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> Trace of the holonomy of the connection on this vector bundle. So I could just integrate as I go around my connection. I go all the way around, I get an operator, an endomorphism of a single fiber that could take its trace. That's a measurement of a loop in space. And these are Wilson loop operators. So they're very simple and exactly correspond to natural things you could do on the Galois side. Given a Galois representation, you could take a trace of an operator in a given representation.

这个向量丛上联络的和乐的迹。所以我可以沿着我的联络绕一圈积分。我绕一整圈，得到一个算子，单个纤维的一个自同态，我可以取它的迹。那是对空间中一个圈的测量。而这些就是 Wilson 圈算子。所以它们非常简单，恰好在 Galois 侧对应于你可以做的自然事情。给定一个 Galois 表示，你可以取在给定表示中一个算子的迹。

**[00:47:30–00:48:00]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> And what Kapustin-Witten said is that this exactly, if you like, explains, in the geometric Langlands setting at least, where the Langlands correspondence is coming from. Because the whole way we detect, as Sol explained, the way we see the dual side appearing is through these trace functions, through these Galois representations. That's how you see that there's Galois representations coming on. So you can really build a lot of the duality just by thinking about the action of these loop operators.

而 Kapustin–Witten 说的是，这恰好——如果你愿意——解释了，至少在几何 Langlands 设定中，Langlands 对应从哪里来。因为我们探测的整个方式，正如 Sol 解释的，我们看到对偶侧出现的方式，是通过这些迹函数，通过这些 Galois 表示。这就是你看到 Galois 表示出现的方式。所以你确实可以只通过思考这些圈算子的作用，就构建出这个对偶的一大部分。

**[00:48:02–00:48:58]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> Okay. Any questions about this? Maybe this question doesn't make any sense. I'm sorry, but I'm a physicist. I will ask it as best I can. So there's a beautiful paper by Bachas from a long time ago where he decided that the instantons in string theory are constructed by Hecke operators.

好。关于这个有任何问题吗？也许这个问题根本没什么意义。抱歉，但我是物理学家。我会尽力提问。所以很久以前有一篇 Bachas 的漂亮论文，他认定弦论中的瞬子是由 Hecke 算子构造的。

**[00:48:58–00:49:16]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> And there's a connection between instantons and these 't Hooft loops, but is that something that you ever came across? No, that sounds very interesting. I'm not aware of that. We can talk about it a little bit and see if it actually makes any sense in this context at all.

而瞬子与这些 't Hooft 圈之间有联系，但你遇到过这个吗？不，这听起来非常有趣。我不知道这个。我们可以稍微谈一谈，看看它在这个语境里到底是否说得通。

**[00:49:16–00:49:46]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> Yeah, I mean, you know, one of the things that's confusing here in this is that, you know, the kind of what to say, the difference between how I'm treating the relation of automorphic forms in physics and this workshop that's mostly treating is somehow very, my relation is, that I'm using here is very indirect, right? So Hecke operators and automorphic forms are appearing through this dictionary on this, from this kind of mock geometry, while the kind of more direct appearances where you might see an automorphic form appearing for something, yeah, so the appearance of Hecke operators here,

对，我是说，你知道，这里令人困惑的事情之一是，你知道，怎么说，我处理自守形式与物理学之关系的方式，和这个工作坊主要处理的方式之间的差别，在某种程度上非常——我在这里使用的关系非常间接，对吧？所以 Hecke 算子和自守形式是通过这个字典出现的，从这个拟几何出发；而更直接的出现方式，你可能会看到自守形式为某个东西出现，对，所以这里 Hecke 算子的出现，

**[00:49:47–00:50:14]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> Well, okay, I'm not sure, I don't know if I have a great answer, but somehow the reason you see Hecke operators here is I think it was only in this mock setting, in this interpretation. So it would be really interesting to see other ways where they appear more directly. But here it's really just as kind of analogs of the 't Hooft loops. Yeah, sorry. Okay.

嗯，好，我不确定，我不知道我有没有一个好答案，但不知怎么，你在这里看到 Hecke 算子的原因，我想只是在这个拟设定里、在这个解释里。所以如果能看看它们以更直接的方式出现的其他途径，那会非常有趣。但在这里它们真的只是作为 't Hooft 圈的类比。对，抱歉。好。

**[00:50:16–00:50:46]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> Maybe I should just spell this out in one example, because I wrote something concrete last time, relatively concrete, in quantum Maxwell theory. I said that if you had the Hilbert space associated to three-manifold, it was supposed to be some cohomology of some space of connections, and whatever that is, I said one factor of it at least, what looks like the group algebra of a lattice, you have this H2 of your manifold with integer coefficients, and you take kind of

也许我应该就举一个例子把这个讲清楚，因为我上次在量子 Maxwell 理论里写了某个具体的东西，相对具体。我说过，如果你有与三维流形关联的 Hilbert 空间，它应该是某个联络空间的某个上同调；而不管那是什么，我说过它至少有一个因子，看起来像某个格的群代数，你有你的流形的整系数 H2，然后你取某种

**[00:50:46–00:51:17]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> The C-span of these. So that's the group algebra of some lattice. And what I said is that this lattice is the lattice of magnetic fluxes. So on this lattice, there's a natural, if you take your three-manifold cross at interval and create a monopole, those operators really just correspond to translation on this lattice. So these 't Hooft operators I'm talking about are just really acting by translating on this lattice, just shifting your magnetic flux. That's what happens by introducing this monopole.

这些的 C-线性组合。所以那是某个格的群代数。而我说过，这个格是磁通量的格。所以在这个格上，有一个自然的——如果你取你的三维流形乘一个区间，然后制造一个单极子，那些算子其实就对应于这个格上的平移。所以我谈的这些 't Hooft 算子其实只是通过在这个格上平移来作用，只是移动你的磁通量。那就是引入这个单极子时发生的事。

**[00:51:17–00:51:47]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> And on the Galois side, I said this matched with algebraic functions on a product, on a torus, C^*. So this is the torus of flat C^* connections, C^* connections on your three-manifold. And polynomial functions, here you have Fourier modes, you have these polynomial functions, and they exactly arise as these trace functions that correspond to representations of C^*. So you can see this dictionary, this relation between

而在 Galois 侧，我说这匹配上一个环面上的代数函数，一个环面，C^*。所以这是平坦 C^* 联络的环面，你三维流形上的 C^* 联络。而多项式函数——这里有 Fourier 模式，你有这些多项式函数，它们恰恰作为这些与 C^* 的表示对应的迹函数出现。所以你可以看到这个字典，这个关系，介于

**[00:51:47–00:52:18]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

> These shifting operators, these shifting magnetic flux and just much simpler operators, these trace functions, just multiplication. So here it's multiplication. So again, it's a Fourier transform. Translation here corresponds to multiplication operators here. These are multiplication operators. These are translation operators. And this is also a very fancy Fourier transform based on kind of diagonalizing these translation operators. Okay, so that's everything I want to say about

这些移动算子、这些移动磁通量的算子，与简单得多的算子、这些迹函数，只是乘法。所以这里是乘法。所以这又是一个 Fourier 变换。这里的平移对应于这里的乘法算子。这些是乘法算子。这些是平移算子。而这也是一个非常花哨的 Fourier 变换，基于把平移算子对角化。好，这就是我想说的关于


## §7 二维缺陷：水平结构、链接与局部–整体相容性

**[00:52:20–00:53:28]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

> Line operators, and so maybe let me just say a few words about surface operators, about two-dimensional defects, and then quit, and so next time we're going to talk about boundary conditions. So what is the, how should I think about two-dimensional surface defects, and this is now, So you could ask, where do I get, what kind of surfaces am I going to study? Well, here, the kind of surfaces I want to think about is, here's my three-manifold, either an honest three-manifold or a mock three-manifold. I can imagine taking a surface, for example, think of the three-manifold cross time, and there's natural surfaces to consider here, namely, I can take a knot cross time. So here's my,

线算子。那么也许让我只说几句关于曲面算子、关于二维缺陷，然后就结束；下一次我们要谈边界条件。那么二维曲面缺陷是什么，我该怎么想它，而现在这是——你可能会问，我从哪里得到、我要研究什么样的曲面？嗯，这里我想的那种曲面是：这里是我的三维流形，要么是真正的三维流形，要么是拟三维流形。我可以想象取一个曲面，例如，想想三维流形乘时间，这里有自然的曲面可以考虑，也就是我可以取一个纽结乘时间。所以这是我的，

**[00:53:29–00:54:00]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

> Okay, maybe it's invisible, but my picture of a knot is not very good anyway, so maybe that's okay. So you can imagine taking a knot cross time, that's a two-dimensional sub-manifold of your three-manifold cross time. Or instead of a knot, you can do a link. So you can take a bunch of knots, and maybe disjoint knots, and I can cross them with time, and this gives me a two-dimensional sub-manifold of my space-time.

好，也许它看不见，但我的纽结图本来也不太好，所以也许没关系。所以你可以想象取一个纽结乘时间，那是你的三维流形乘时间的一个二维子流形。或者不做纽结，你可以做链接。所以你可以取一堆纽结，也许是互不相交的纽结，然后我可以与时间作交叉积，这给了我时空的一个二维子流形。

**[00:54:00–00:54:32]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

> Really, when I say dimension, it's more important to think about co-dimension too. Rather than dimension, it's better to count by co-dimension. If I'm just studying a fixed three-manifold, co-dimension too would be just a link. So the kind of defect would be I take a link in my three-manifold and I want to do something cool along that link, introduce some colors. What does that mean in number theory? This three-manifold is supposed to be my number field.

其实，当我说维数时，思考余维数更重要。与其按维数，不如按余维数来数。如果我只研究一个固定的三维流形，余维数二就只是一个链接。所以缺陷会是：我在三维流形里取一个链接，我想沿着那个链接做某种很酷的事，引入一些颜色。这在数论里意味着什么？这个三维流形应该是我的数域。

**[00:54:32–00:55:04]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

> And a link, what is a link? Well, it's a union of knots. Knots are primes. A union of knots is a product of primes. So this just means I have a positive integer N. So I have an integer N, which is some product of some primes with some multiplicities. And what I'm going to do is I'm going to insert, I'm going to do something with respect to N. And this N is exactly the N that's usually called N. It's the level structure or the congruence subgroup.

而链接，什么是链接？嗯，它是纽结的并。纽结是素数。纽结的并是素数的乘积。所以这只意味着我有一个正整数 N。所以我有一个整数 N，它是某些素数带某些重数的乘积。而我要做的是，我要插入、我要相对于 N 做某件事。而这个 N 恰恰就是通常被称为 N 的那个 N。它是水平结构或同余子群。

**[00:55:04–00:55:34]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

> So the point is that what surface defects, what these co-dimension two operators are in this dictionary, they exactly mean that I should allow level structure. So before I was kind of pretending that I'm studying automorphic forms for the whole G of Q, but really I should be studying some congruence subgroups. Even in the case of SL_2, I really want to add some level

所以要点是，在这个字典里，曲面缺陷、这些余维数二的算子意味着什么：它们恰恰意味着我应该允许水平结构。所以之前我有点假装我在为整个 Q 上的 G 研究自守形式，但实际上我应该研究某些同余子群。即使在 SL_2 的情形，我也真的想加一些水平

**[00:55:34–00:56:36]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

> Study like things like Γ_0(N) for some N. And this is how one inserts this, is exactly by studying, allowing some defects in the theory. OK. So on the Galois side, I might study. So on the automorphic side, I study automorphic forms for some congruence subgroup, I put some level condition. On the Galois side, this corresponds to looking at, you look at local systems, local systems on the complement of your link. Or you look at Galois representations, representations that are allowed to be ramified, allowed to have singularities at some collection of primes.

研究像对某个 N 的 Γ_0(N) 这样的东西。而这就是插入它的方式，恰恰是通过研究、允许理论中的一些缺陷。好。那么在 Galois 侧，我也许研究。所以在自守侧，我为某个同余子群研究自守形式，我加上某个水平条件。在 Galois 侧，这对应于看，你看局部系统，你的链接的补集上的局部系统。或者你看 Galois 表示，允许分歧的表示，允许在某些素数集合上有奇点的表示。

**[00:56:38–00:57:06]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

> And so you just modify your theory by adding, you're now allowed to add all these different cool colors, these cool singularities. Now you might say, well, where did they all come from? I mean, I say, okay, you can track colors. How do I know what I'm allowed to do? What labels the things I'm allowed to do? And this is what Sol was explaining as local global compatibility. So what we said last time is that you can understand what labels defects by looking at their link.

所以你只是通过添加来修改你的理论，你现在被允许加上所有这些不同的很酷的颜色、这些很酷的奇点。现在你可能会说，嗯，它们都从哪里来？我是说，我说，好，你可以追踪颜色。我怎么知道我被允许做什么？是什么标记我被允许做的事？而这就是 Sol 解释的局部–整体相容性。所以我们上次说的是，你可以通过看缺陷的链接来理解是什么标记了缺陷。

**[00:57:08–00:57:38]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

> So I can understand what, if I want to know what I'm allowed to put along a submanifold, I can think of what are the kind of states on the kind of link of that submanifold. So let me just, let's draw a picture here. Let me just drop a dimension so it's easier to draw. So if I want to understand, so here I'm drawing my three manifold, but now maybe I'm drawing it as if it's a two manifold. Here's my

所以我能理解，如果我想知道我可以在一个子流形上放什么，我可以想那个子流形的链接上有什么样的态。那么让我——我们在这里画幅图。让我降一维，这样好画一些。所以如果我想理解，这里我画我的子流形，但现在也许我把它画得像一个二维流形。这是我的

**[00:57:38–00:58:03]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

> Two-manifolds, and instead of drawing knots, I'll just draw some points. So I suppose I want to understand what it means to introduce some level structure at a bunch of points. So I have a bunch of, maybe I have a red point, and I have, okay, I won't spend time getting all my colors to line up. But anyway, you have a bunch of points, and you want to introduce some level structure at all these points. So what does the topological field theory picture tell you?

二维流形，然后不是画纽结，我就画一些点。那么假设我想理解在一堆点上引入某种水平结构意味着什么。所以我有一堆——也许我有一个红点，我还有——好，我不会花时间把所有颜色都对齐。但不管怎样，你有一堆点，你想在所有这些点上引入某种水平结构。那么拓扑场论的图景告诉你什么？

**[00:58:03–00:58:32]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

> This is related to what I was talking with Daniel about, this kind of adelic picture. So this is going to be an idea of putting a bunch of insertions of local operations. Well, it's not local now because there's some dimensions I'm not drawing, but it's local from this point of view. So I'm going to do some insertions and basically do correlation functions. So what field theory tells you is I should cut out little disks around these, and I should think that what's going on is I have the data that's labeling, so now I can just cut out a little disk.

这与我刚才和 Daniel 谈的有关，这种阿代尔图景。所以这将是放一堆局部算子的插入的想法。嗯，它现在不是局部的，因为有些维数我没有画，但从这个角度看它是局部的。所以我要做一些插入，基本上做关联函数。所以场论告诉你的是，我应该在这些周围挖出小圆盘，而且我应该想正在发生的是我有标记的数据，所以现在我可以直接挖出一个小圆盘。

**[00:58:32–00:58:59]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

> And what's happening at this disk is the red dot defines, just by thinking about the field theory on this circle, this disk with the singularity, defines an object in what the field theory attaches to this bounding circle, so this boundary of this disk, which is this circle.

而在这个圆盘上发生的是，红点定义了——仅仅通过想这个圆上的场论——这个带奇点的圆盘定义了场论附着在这个包围圆盘上的东西中的一个对象，也就是这个圆盘的边界，也就是这个圆。

**[00:59:00–00:59:30]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

> So the data that label defects is given by a state. That's a state operator correspondence. It's given by a state on this little circle. And the thing you attach to the whole surface is given by gluing together. There's the picture of the punctured surface. This is a manifold with boundary. The field theory on this gives you an element in Z of its boundary, which is just now the tensor product of Z of all of these little circles.

所以标记缺陷的数据是由一个态给出的。那是态–算子对应。它由这个小圆上的一个态给出。而你附着在整个曲面上的东西是通过粘合给出的。有带穿孔曲面的图景。这是一个带边流形。它上面的场论给你一个属于它的边界的 Z 中的元素，现在这就是所有这些小圆的 Z 的张量积。

**[00:59:32–01:00:00]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

> And what you attach to the closed surface is given by pairing these local data with the global data. So I guess I'm out of time. What I want to explain is that this is exactly the local global compatibility. The link of the circle here, this is now my local field. That's what I explained in this analogy. If you have a prime, you think of it as a knot. The boundary of the tubular neighborhood of the knot, that's exactly the local field.

而你附着到闭曲面上的东西，是通过把这些局部数据与整体数据配对给出的。所以我想我没时间了。我想解释的是，这恰恰就是局部–整体相容性。这里圆的链环，现在这就是我的局部域。这就是我在这个类比里解释的。如果你有一个素数，你把它想成一个纽结。纽结的管状邻域的边界，那恰恰就是局部域。

**[01:00:01–01:00:30]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

> If I have a prime p, I have Q_p here. I'm looking at this, so this is exactly the category given by a local Langlands. It's the category of representations of the p-adic group. And this is telling you that what you're going to attach to a surface with decorations is given by taking the fully ramified story, you just totally cut out all those points, and pairing it with some local data. In other words, I tell you which representations to put at which points.

如果我有一个素数 p，我这里就有 Q_p。我看着这个，所以这恰恰是局部 Langlands 给出的范畴。它是 p-进群的表示的范畴。而这告诉你，你附着到带装饰的曲面上的东西，是通过取完全分歧的故事——你直接把所有这些点都挖掉——然后与某些局部数据配对给出的。换句话说，我告诉你哪些表示放在哪些点上。

**[01:00:30–01:01:07]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

> And that becomes the local global formulation, the adelic formulation of what the Langlands Program does with ramification. So I'm out of time. I'm happy to discuss that more in person, but tomorrow I'm going to do a change of gears and kind of forget all of this. And I'll start with kind of a seemingly unrelated story about periods and L-functions, which I'll try to explain in terms of the boundary conditions part. Thank you. Thank you.

而这就变成局部–整体表述，也就是 Langlands 纲领处理分歧的阿代尔表述。所以我没时间了。我很乐意当面进一步讨论，但明天我要换个挡，某种程度上忘掉所有这些。我会从一种看起来无关的、关于周期和 L 函数的故事开始，我会试着用边界条件那部分来解释它。谢谢。谢谢。


## §8 问答：相对 Langlands、Fargues–Scholze 与学科难度

**[01:01:07–01:01:44]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

> Any questions before? Absolutely. How do I parse the question? Am I going to tell you about new results coming out of this picture? That's what tomorrow is about. So the work with Sakellaridis and Venkatesh on the Relative Langlands Program, we make some progress in understanding what the Relative Langlands Program is about by identifying it as just what this field theory does for boundary conditions. And when you interpret that,

之前有任何问题吗？当然有。我怎么解析这个问题？我会不会告诉你们从这个图景出来的新结果？那是明天要讲的。那么与 Sakellaridis 和 Venkatesh 关于相对 Langlands 纲领的合作，我们取得了一些进展，理解了相对 Langlands 纲领是关于什么，方式是把它认定恰好就是这个场论对边界条件所做的事。而当你解释那个时，

**[01:01:44–01:02:09]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

> Understand what that tells you? It predicts some structures that you didn't know were there or, you know, in the Relative Langlands Program. So the Relative Langlands Program will be the study of this theory with boundary conditions and that's somehow, that's if you like my justification for being here and telling you all these crazy things. That's a place where you can use this. Now I think there's many other places you can use this kind of intuition to get to make progress. For example, just the idea that local Langlands

理解那告诉了你什么？它在相对 Langlands 纲领中预测了你不知道存在的某些结构。所以相对 Langlands 纲领将是研究这个带边界条件的理论，而这在某种意义上，如果你愿意，是我在这里给你们讲这些疯狂东西的理由。那是一个你可以用这个的地方。现在我认为还有许多其他地方你可以用这种直觉来取得进展。例如，仅仅局部 Langlands

**[01:02:10–01:02:34]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

> Should look like a geometric Langlands conjecture, which is, you know, what this Fargues–Scholze work and so on does. That's, you know, that's not how Fargues was maybe thinking about it, but it's extremely natural from this point of view. And you can see a lot of structures here that you might not have thought. And in fact, some of Scholze's main contributions there, the structure of, I mean, out of many, many, many, but the structure, there's an idea coming out of this kind of picture.

应该看起来像几何 Langlands 猜想，你知道，这就是 Fargues–Scholze 工作等等所做的。你知道，那也许不是 Fargues 思考它的方式，但从这个角度看它极其自然。而你可以在这里看到许多你也许没想到的结构。事实上，Scholze 在那里的某些主要贡献，那个结构，我是说，在许许多多贡献之中，但这个结构，有一个想法是从这种图景里出来的。

**[01:02:34–01:02:59]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

> This factorization structure, which is an idea that's really coming directly out of OPE in physics. So in the Fargues–Scholze, even though there's no mention of physics, this idea of OPE in two-dimensional conformal field theory is really there. So these ideas really do propagate, and it filters through the work of Beilinson and Drinfeld, and the physics gets removed, and by the time Scholze's doing it, it's not mentioned anymore.

这个因子化结构，这个想法是直接从物理学中的 OPE 来的。所以在 Fargues–Scholze 里，尽管没有提到物理学，二维共形场论中 OPE 的这个想法确实在那里。所以这些想法确实在传播，它渗透过 Beilinson 和 Drinfeld 的工作，物理学被去掉了，到 Scholze 做它的时候，已经不再提了。

**[01:02:59–01:03:29]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

> But these ideas, there are many places, I think, this way of thinking about it, and it's kind of remarkably robust. A lot of the very subtle things, like, you know, Arthur parameters or whatever, a lot of subtle things that you think the number theory is very hard, which it is, but a lot of the phenomenology, you can line up here, and it gives you a kind of a caricature way of thinking about it, which might be helpful. So in Sol's lectures, he was emphasizing that it's extremely difficult to go from local

但这些想法——我认为有很多地方，这种思考方式，而且它相当稳健。许多非常微妙的东西，比如，你知道，Arthur 参数之类，许多你认为是数论中非常困难的微妙东西——它确实困难——但很多现象学，你可以在这里对齐，它给你一种漫画式的思考方式，这可能会有帮助。所以在 Sol 的讲演里，他强调从局部走到……是极其困难的

**[01:03:29–01:04:22]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

> Thank you very much for your time. You know, you have this local, you know, so what was Sol saying, you have these local Langlands correspondences. Suppose you understand, we understand totally well at unramified places, if you like, where we put the vacuum. Unramified here means I have no insertions, right? So I understand completely what to do there. And he said maybe we don't even need to understand, don't worry too much about all the, but suppose you even understand all the ramified places. So, but I still need to understand.

非常感谢你们的时间。你知道，你有这个局部，你知道，那么 Sol 说了什么，你有这些局部 Langlands 对应。假设你理解——在非分歧的地方我们完全理解，如果你愿意，那里我们放真空。这里的非分歧意味着我没有插入，对吧？所以我完全理解那里该做什么。而他说也许我们甚至不需要理解，不用太担心所有的，但即使你理解所有分歧的地方。可是，我仍然需要理解

**[01:04:22–01:04:51]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

> This very, very specific global state, there's this particular, if you like, correlator coming from the global surface. So I understand what happens at each point at a time, but if you like, in this tensor product of these vector spaces or whatever it is attached to each of the prime, there's a very particular state, the one coming from the surface with boundary. So this is what I was saying about this gluing. There's this, this is the automorphic part. There's a purely local stuff, you put whatever labels you want, but inside of there, if you like, this is the partition function.

这个非常非常特殊的整体态，有这样一个特别的、如果你愿意，来自整体曲面的关联函数。所以我理解每个点、每个时刻发生什么，但如果你愿意，在这些向量空间的张量积里，或者附着在每个素数上的无论什么东西里，有一个非常特别的态，那个来自带边曲面的态。所以这就是我关于这个粘合所说的。有这个——这是自守的部分。有纯局部的东西，你放你想要的任何标记，但在那里面，如果你愿意，这是配分函数。

**[01:04:51–01:05:22]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

> On the closed manifold. You might, you can decide what local operators, so if you like, the issue, so I was saying is, suppose I know what local operators I want to insert at a bunch of points, do you know the partition function? Well, you know, certainly not. So there's something very deep about, you know, when all these local data come from, relate to the global thing. There's a particular global thing you want, and that's what he was saying, something is automorphic, and it's very hard to know, when is something automorphic? That's extremely deep. This is just putting it in a different, in kind of a, now you can draw pictures for it,

在闭流形上。你可以决定放什么局部算子，所以如果你愿意，问题是——所以我刚才说，假设我知道我想在一堆点上插入什么局部算子，你知道配分函数吗？嗯，你知道，当然不知道。所以有某种非常深刻的东西：所有这些局部数据从哪里来、如何与整体东西相关。有一个你想要的特殊整体东西，而这就是他说的，某个东西是自守的，而很难知道，什么时候某个东西是自守的？那极其深刻。这只是把它放到另一种、某种——现在你可以为它画图，

**[01:05:22–01:06:05]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

> I like drawing pictures, but thanks. That you've been describing is really interesting, and it seems like you're really trying to build a bridge, so I think that's really cool. I have a question maybe in relation to what Daniel just asked. Maybe I'm getting ahead of tomorrow's lecture. So when you say that you can encode objects in field theory in primes and just a natural number, it seems like field theory is really complicated, but just encoding it in a natural number is great, because natural numbers are not that complicated. But then again, number theory is hard.

我喜欢画图，但谢谢。你一直在描述的东西真的很有趣，看起来你真的在试图建一座桥，所以我觉得那真的很酷。我有一个问题，也许与 Daniel 刚问的有关。也许我提前到明天的课了。所以当你说你可以把场论中的对象编码进素数、编码进一个自然数时，看起来场论真的很复杂，但仅仅把它编码进一个自然数就很棒，因为自然数没那么复杂。不过话说回来，数论很难。

**[01:06:05–01:06:34]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

> Relation, is there a preferred way which we can go to take a hard problem and rewrite it in a different way and then study it? Or is it just, is it hard on both sides? I guess I would say the, you know, certainly the way the history of the subjects always seems to work is that the geometric setting, the function field setting or the Riemann surface setting is just significantly easier. So if you like, the physics setting here is the honest gauge theory.

关系——有没有一种首选的方式，让我们可以拿一个困难的问题，用不同的方式重写它，然后研究它？还是说，只是两边都难？我想我会说，你知道，当然，这门学科的历史似乎总是这样：几何设定、函数域设定或者 Riemann 曲面设定明显更容易。所以如果你愿意，这里的物理设定是真正的规范理论。

**[01:06:35–01:06:59]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

> It's still very hard. This electric-magnetic duality for N=4 supersymmetric Yang-Mills is not a theorem in a physics sense. It's a physical conjecture. You can deduce it from M-theory, but there isn't like a quantum field theory proof of it. So it's hard. It's very hard and deep already there. But the questions that tend to happen, like the Geometric Langlands Program, for example, that's happening on this side, is, I think, much easier.

它仍然非常困难。这个 N=4 超对称 Yang–Mills 的电磁对偶在物理学意义上不是一个定理。它是一个物理猜想。你可以从 M-理论推出它，但没有像量子场论证明那样的东西。所以它很难。它已经非常困难而深刻。但那些倾向于发生的问题，比如几何 Langlands 纲领，它发生在这一侧，我认为容易得多。

**[01:07:00–01:07:30]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

> It was confusing for, it's happening on this level, not on this level. So, you know, there's complexities because you're doing it on the level of categories rather than the level of vector spaces. But I think that's a lot easier because, for example, you know, when I draw this picture, maybe the worst thing about this caricature, right, is that all my points look the same. I mean, you know, I decide to put different defects, but all these circles are all circles. They're all disks. Everywhere it's disks. Well, in number theory, every prime, you know, or every zp is a whole different, has its own life.

它令人困惑，因为它发生在这一层，而不在那一层。所以，你知道，有复杂性，因为你在范畴的层次做它，而不是向量空间的层次。但我认为那容易得多，因为，例如，你知道，当我画这幅图时，也许这个漫画最糟糕的地方是，我所有的点看起来都一样。我是说，你知道，我决定放不同的缺陷，但所有这些圆都是圆。它们都是圆盘。到处都是圆盘。嗯，在数论里，每一个素数，你知道，或者每一个 Z_p，都是完全不同的，有自己的生命。

**[01:07:30–01:07:54]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

> Not to mention the Archimedean ones that I'm not even drawing. So that's, you know, it's a much, much harder geometric, you can think about it geometrically this way, but the geometry is very, very weird, like, you know, so it's much, much harder. So I think, I don't think this, it's very clear, I think, where the hardest and deepest things are, but the idea is that you try to draw inspiration, and that's been, you know.

更不用说那些我甚至没有画出来的 Archimedes 的。所以，你知道，这是一个困难得多的几何——你可以用这种方式从几何上想它，但几何非常非常怪异，像，你知道，所以它困难得多。所以我认为——我不认为这个——我认为哪里是最难最深的东西非常清楚，但想法是你试着汲取灵感，而这一直是，你知道

**[01:07:55–01:08:35]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

> One of the motivations to try to draw inspirations from the geometry and give you ways of thinking. And hopefully tomorrow I'll give you an example of that kind of where that gets you, something that gets you. Thanks. Question at this stage? Right. Okay. So this concludes the morning session and thank again to David. The lunch break is a bit shrunk, I suppose, because we have been running late.

试图从几何中汲取灵感并给你们思考方式的动机之一。希望明天我会给你们一个例子，说明那能把你带到哪里，某种能把你带到的东西。谢谢。这个阶段有问题吗？对。好。那么上午这一场结束了，再次感谢 David。我想午休有点缩短了，因为我们一直在拖堂。

**[01:08:35–01:09:01]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

> So do we have to stick to half past one? It's an online lecture, isn't it? Okay, all right. So lunch break is shorter than usual. We are back here at half past one for the first lecture of the afternoon.

那么我们必须坚持一点半吗？那是一场线上报告，不是吗？好，好吧。所以午休比平常短。我们一点半回到这里，听下午的第一场报告。

**[01:09:39–01:10:07]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

> Very interesting. I wanted to ask you about this Grassmannian, quantum field theory and Grassmannian. I was a little wondering where that fits into the scheme of things. Yeah, I mean, you know, he's talked about this in interviews that he really, for a long time, he really wanted to understand what the Langlands, like what does physics, ever since he saw that chart, and that paper is a beautiful one where he really sees this kind of adelic structure of, and then he has a companion one about just free fermions.

非常有趣。我想问你这个 Grassmann 流形、量子场论和 Grassmann 流形。我有点想知道那在这个格局里适合放在哪里。对，我是说，你知道，他在采访里谈过这个，他真的很，很长时间以来，他真的很想理解 Langlands 是什么，比如物理学是什么，自从他看到那张图之后；而那篇论文是一篇漂亮的论文，在那里他真的看到了这种阿代尔结构，然后他还有一篇配套的，讲的就是自由费米子。
