# Sam Raskin，Hadamard 讲座 2026（2026-03），几何 Langlands 的若干方面 · 第 3 讲（3/6）— 英中对照

英文＝转写纠错稿，中文＝对照讲义术语表（`glossary.tsv`，185 条冻结）译出，每块一行元数据。
听不清处以 `〔?〕` 标出。


## §2.1 尖点性

**[00:00:11–00:01:17]** p7 · §2.1 · `def:ct` · 定义

> Well, any questions before we get into it? Okay. Okay, so last time we introduced this Langlands functor, for example, in the de Rham setting, and also in the Betti and étale settings. Maybe I should say restricted. And so I guess I want to start today

那么，在开始之前有什么问题吗？好。好，那么上次我们介绍了这个 Langlands 函子，比如说在 de Rham 情形下，也在 Betti 和 étale 情形下。也许我该说，是限制过的。那么，我想今天就从

**[00:01:23–00:02:59]** p7 · §2.1 · `def:ct` · 定义

> by adding more structure into the story, general features of the story. And so this is the theory of Eisenstein series, which we've seen mentioned a couple times already. So let me just do it briefly. So there's a functor we call Eisenstein. Okay, so the setting is I'm going to take M, a Levi subgroup, of G, and I'm going to take a parabolic P, parabolic, of course with Levi equation M, and then the definition is that the functor of Eisenstein series from sheaves on Bun_M to sheaves on Bun_G is given by the formula P lower shriek, Q upper star,

往这个故事里加入更多结构、加入这个故事的一般特征开始。那么这就是 Eisenstein 级数的理论，我们已经见它被提到过好几次了。那我就简短地说一下。有一个函子我们称作 Eisenstein。好，那么设定是：我取 G 的一个 Levi 子群 M，再取一个抛物子群 P，抛物，当然以 M 为其 Levi〔?〕，然后定义是：Eisenstein 级数函子，从 Bun_M 上的层到 Bun_G 上的层，由公式 P lower shriek、Q upper star 给出，

**[00:03:00–00:04:58]** p7 · §2.1 · `def:ct` · 构造

> where the notation is given by the diagram takes Bun_P down to Bun_M, so this is Q, this is P, and this goes down to Bun_G. And let me just make one remark. Well, let me make two remarks. So the first remark is that this functor of Eisenstein series is left adjoint to the functor of constant term, which by definition goes the other way. And so I do P lower shriek and Q upper star. And then remark two is that in the de Rham setting, which You know, people... Okay, in the de Rham setting, this constant term star is sort of obviously defined in the sense that in the world of V-modules, you love upper shriek and lower star functors. Those are always sort of... Those are the functors you have in the formalism. And part of the analysis of Eisenstein series, just sort of the initial analysis of Eisenstein series,

其中记号由这个图表给出：它把 Bun_P 打到 Bun_M，所以这是 Q，这是 P，而这个打到 Bun_G。让我说一条注记。好吧，让我说两条注记。第一条注记是：这个 Eisenstein 级数函子是常数项函子的左伴随，而常数项按定义是往另一个方向去的。于是我取 P lower shriek 和 Q upper star。第二条注记是：在 de Rham 情形下——你知道，人们……好，在 de Rham 情形下，这个 constant term star 算是显然有定义的，意思是说，在 V-模〔?〕的世界里，你会喜欢 upper shriek 和 lower star 函子。那些总是……那些就是你在形式化里本来就有的函子。而对 Eisenstein 级数的分析的一部分，就算是对 Eisenstein 级数最初的分析，

**[00:04:58–00:05:45]** p7 · §2.1 · `thm:second-adjoint` · 引子

> by Braverman and Gaitsgory implies that the left adjoint actually is defined here. So, in other words, that the left adjoint to this functor exists. That's a yes or no question. You're not claiming that individually the p lower street in the q upper star exists? Right. You're claiming that the composition exists? The composition exists. Okay. Yeah, it's like a slightly subtle statement. Yeah. Yeah.

由 Braverman 和 Gaitsgory 的工作，就推出左伴随在这里其实是有定义的。换句话说，这个函子的左伴随是存在的。这是个是或否的问题。你并不是在声称 P lower shriek〔?〕和 Q upper star 各自单独存在？对。你是在声称复合是存在的？复合存在。好。对，这有点像是个稍微微妙的陈述。对。对。

**[00:05:45–00:06:16]** p7 · §2.1 · `thm:second-adjoint` · 引子

> And the other... Yeah, I guess if you... Okay, if you think what the mechanism for it is, just to say a couple of words, I don't know, in case it's helpful. So, okay, what are the issues? So first of all, you want this P lower shriek to exist. That doesn't, but that's one of the enemies. Right, exactly, you want it to. And so in the D-module world, basically...

而另一个……对，我想如果你……好，如果你想一想它的机制是什么，就说几句，我不知道，万一有用。那么，好，问题在哪儿？首先，你希望这个 P lower shriek 存在。它并不〔?〕，但那是敌人之一。对，正是，你就是希望它存在。所以在 D-模的世界里，基本上……

**[00:06:16–00:06:45]** p7 · §2.1 · `thm:second-adjoint` · 引子

> So this is like a representable morphism. Basically, P-lower shriek only really exists as a well-behaved functor if this morphism is proper. And so what you want to do is compactify this morphism, and there's a known way how to do that. It's the Drinfeld compactification. And so that gives you sort of control over the P-lower shriek part. And then if you think what's happening, what you'll do is you'll take the constant sheaf on the Bun_P.

所以这像是可表示的态射。基本上，P lower shriek 只有在这个态射是紧合（proper）的时候，才真正作为性态良好的函子存在。所以你要做的是把这个态射紧化，而这是有已知做法的。就是 Drinfeld 紧化。这样你就对 P lower shriek 那部分有了某种控制。然后如果你想这里面在发生什么，你要做的是取 Bun_P 上的常层，

**[00:06:45–00:07:42]** p7 · §2.1 · `thm:second-adjoint` · 引子

> and you'll push it forward to the Drinfeld compactification, which maps to both of these and the assertion is that the resulting sheaf, so you shriek, push it forward, that's a good holonomic blah blah blah operation and then the real content is that that object is ULA over the Bun_M and so that's going to tell you that if you sort of do a shriek, pullback, tensor with that object and then a star pushforward, it's going to be the same as star pullback tensor with it, and then shriek pushforward. In particular, the latter is defined. The latter is the thing we wanted. So it's computed by this other formula that kind of manifestly makes sense. Absolutely, yeah. Exactly, yep. Yep, that's exactly the kind of thing that, that's exactly the kind of anxiety that's...

然后把它前推到 Drinfeld 紧化上，后者同时映到这两边，而论断是：所得的层——你做一下 shriek 前推，那是个好的 holonomic 诸如此类的操作——而真正的内容是，那个对象在 Bun_M 上是 ULA（泛局部无环）的，于是这就告诉你：如果你做一下 shriek 拉回、与那个对象张量、再做 star 前推，那会和 star 拉回、与它张量、再做 shriek 前推是一样的。特别地，后者是有定义的。后者就是我们想要的东西。所以它由另一个公式算出，而那个公式看上去是显然说得通的。绝对如此，对。正是，对。对，那正是那种东西——那正是那种焦虑——

**[00:07:42–00:08:39]** p7 · §2.1 · `thm:second-adjoint` · 引子

> behind this comment. Yep. And that's why this isn't some kind of general, well, the general axioms for this in the d-module world will have to do with like, if you want to say when does this kind of thing happen, I kind of just gave an answer out loud. So you can give some sort of general axiomatics, but I would say it's really, the existence of this functor here is really sort of a feature of geometric representation theory in some sense, and not a feature of the general theory of D-modules. You can't just say this and have it exist. Yeah, and for what it's worth, this is actually really also reflected in the setting of Etal-Shieves and Betty-Shieves. So, I mean, there are these formalisms of sort of

就在这条评论背后。对。这就是为什么这不是某种一般的……好，在 D-模世界里这件事的一般公理，得去牵扯到比如说，如果你想说出这类事情什么时候发生，我刚才差不多是大声给出了一个答案。所以你可以给出某种一般公理化，但我要说，这真的——这里这个函子的存在，在某种意义上真的是几何表示论的特征，而不是 D-模一般理论的特征。你不能光这么一说它就存在了。对，而且顺带说一句，这其实也反映在 étale 层和 Betti 层的设定里。所以，我是说，有这些形式化，关于某种

**[00:08:39–00:09:39]** p7 · §2.1 · `thm:second-adjoint` · 引子

> functors given by kernels, and there's two different notions of functors given by kernels, and this functor is sort of obviously an upper star, lower shriek kind of kernel, but the theorem is saying it's also an upper shriek, lower star kind of kernel functor, so it sort of exists simultaneously in both worlds, I feel like. So it's just to say that these sort of funny features of the d-module setting, you can actually kind of imitate them in the Betti and étale settings, and this kind of assertion has already serious meaning if you kind of set up the formalism in a certain way. Okay, so what is the job of this functor in geometric Langlands? So this is kind of parabolic induction is what you're supposed to think. So it's like

由核给出的函子，而由核给出的函子有两种不同的概念，这个函子显然是 upper star、lower shriek 那种核，但定理说的是它同样是 upper shriek、lower star 那种核函子，所以它感觉上是同时存在于两个世界里的。所以这只是想说，D-模设定的这些古怪特征，你其实可以在 Betti 和 étale 设定里模仿，而且这种论断，如果你把形式化按某种方式搭起来，已经有很严肃的含义了。好，那么这个函子在几何 Langlands 里的任务是什么？你该想的就是某种抛物诱导。所以它就像

**[00:09:39–00:10:07]** p7 · §2.1 · `def:cuspidal` · 定义

> We're trying to understand this category. And one of the things you're supposed to do in representation theory all the time is to understand something about G. You want to just get as much as you possibly can by parabolically inducing from M. And then the mystery always is kind of, so to say, the cuspital part, which is the stuff that doesn't come by this kind of induction procedure. And so the...

我们试图理解这个范畴。而表示论里你一直该做的事情之一，就是理解关于 G 的某些东西。你想尽量通过从 M 抛物诱导来得到尽可能多的东西。然后那个谜团总是，可以说是，尖点部分，也就是不通过这类诱导程序来到的东西。所以……

**[00:10:08–00:11:14]** p7 · §2.1 · `thm:second-adjoint` · 定理

> The theorem, which I want to at least outline the proof of, is that the following diagram commutes... Well, okay, let me maybe hold off on that for just a moment. So there's a spectral counterpart, which is the following procedure. So I take... So we did this already in some sense, but I just want to repeat it in a slightly different way. I said that it was provisional, and now I'm going to say it in a graveyard of chalk down there. So there's a sort of parallel version here. Let me call this the Q∨ and P∨ for the moment.

那个定理——我至少想概述一下它的证明——说的是下面这个图表交换……唉，好吧，也许我先把那件事搁一搁。这里有一个谱对偶的对应物，就是下面这个程序。所以我取……某种程度上我们已经做过这个了，但我只是想用稍微不同的方式重复一遍。我说过它是暂定的，现在我要把它写在下面那片粉笔的坟场里。所以这里有一个平行的版本。我暂时把这个叫做 Q∨ 和 P∨。

**[00:11:14–00:11:49]** p7 · §2.1 · `thm:second-adjoint` · 定理

> So, well, okay, I guess, let me just give a feeling for the, okay, there are these two pictures which look formally very similar, and I want to say that the geometry is quite different. So, for example, every vector bundle admits many, many, many flags for a curve, on a curve. So if there, you can just find, for example, in the case of GL2, you can find lines, you can find flags, like, where the degree of the sub-bundle is as negative as you want it to be.

那么，好吧，我想，让我就给大家一个感觉，关于这个……好，有这两幅图，它们在形式上看起来非常相似，而我想说几何其实相当不同。所以，比如说，在一条曲线上，每个向量丛都容许许多许多多的旗。所以如果那里，你就能找到，比如在 GL2 的情形下，你能找到线，能找到旗，比如使得子丛的度数可以负到你想要多负就多负。

**[00:11:49–00:13:04]** p7 · §2.1 · `thm:second-adjoint` · 定理

> and so there's sort of this map is sort of highly surjective in this case this map is not at all surjective so anything that's in the image is going to be a reducible local system so the picture is formally the same but the actual geometry I just sort of want to highlight is quite different but so then we define so I said this formula before but I want to just repeated now in the IndCoh setting because we did it in the QCoh setting before and I said it was provisional so there's a functor I spec from here to here and the formula is just more or less the same so you pull back and then you push forward and let me kind of just

所以某种意义上这个映射是高度满的，而在这个情形下这个映射根本不是满的，所以任何在像里的东西都会是可约局部系统，所以这幅图形式上一样，但实际的几何——我只想强调——是相当不同的。但那么之后我们来定义，所以我之前说过这个公式，但现在我想在 IndCoh 设定里再说一遍，因为我们之前是在 QCoh 设定里做的，而我当时说它是暂定的。所以有一个函子，Eis〔?〕，从这里到这里，而公式差不多一样，就是你拉回然后前推，让我就


## §5.2 范畴化的几何 Langlands 等价

**[00:13:04–00:14:14]** p18 · §5.2 · `rem:cohnilp` · 定义

> Mark here that this Q∨ is what's called quasi-smooth. So that implies that this Q∨ upper star exists in the IndCoh world. So let me just say that the existence of upper star functors in the IndCoh world, it works when you have finite torrid amplitude. So I mentioned that during the first lecture. We saw that. To sort of pull back coherent sheaves along the setting, I needed some finite tor amplitude. And maybe let me comment here that the fibers are sort of twisted versions of locus NP, where NP is equal to the radical.

在这里标记一下：这个 Q∨ 就是所谓的拟光滑（quasi-smooth）。所以这就推出这个 Q∨ upper star 在 IndCoh 世界里存在。那我就说一下，IndCoh 世界里 upper star 函子的存在，在你具有有限 tor 振幅的时候是成立的。这个我在第一讲里提到过。我们见过。要沿着这个设定拉回凝聚层，我需要某种有限的 tor 振幅。也许我在这里评论一句：这些纤维是 locus NP 的某种扭曲版本，其中 NP 等于 radical。

**[00:14:15–00:16:02]** p18 · §5.2 · `rem:cohnilp` · 定义

> the unipotent radical of P. Check, apparently. And basically, all I want to say is that by design, by the definition of this Nilp on both sides, this functor really sends IndCoh_Nilp here to IndCoh_Nilp here. And so I remind that this map is proper, and this map is quasi-smooth. have the geometry on the board. Yeah, which is parallel to the fact that this map is smooth and this map is not proper. And so what the theorem says that I'll try to say a couple of words about is the following diagram commutes. So I can take, let me be in the demodule setting for a second. The following diagram commutes.

P 的单幂根。好像是，验证一下。那么基本上，我想说的全部就是：按设计、按两边这个 Nilp 的定义，这个函子确实把这里的 IndCoh_Nilp 送到这里的 IndCoh_Nilp。所以我提醒一下，这个映射是紧合的，而这个映射是拟光滑的。黑板上有这个几何。对，这与“这个映射是光滑的、而这个映射不是紧合的”这一事实是平行的。那么这个定理所说的、我要试着讲几句的，是下面这个图表交换。那么我可以取——让我先在 D-模的设定里待一会儿。下面这个图表交换。


## §2.1 尖点性

**[00:16:02–00:16:49]** p7 · §2.1 · `thm:second-adjoint` · 注

> Okay, it's a construction, so we really have to produce the data of a natural isomorphism. So this is a slightly sloppy way to say it, but okay, and then similarly, and this is our Langlands functor for M, this is our Langlands functor for G. Similarly for the Betti and restricted settings. Yeah, so...

好，这是一个构造，所以我们确实必须给出一个自然同构的数据。所以这是一种稍微马虎的说法，但好——然后类似地，这是我们关于 M 的 Langlands 函子，这是我们关于 G 的 Langlands 函子。对 Betti 和受限设定也类似。对，那么……

**[00:16:57–00:17:25]** p7 · §2.1 · `thm:second-adjoint` · 注

> Okay, so, yeah, I want to comment on the meaning of this. So what is the saying? So, like, I guess, like, what does this spectral Eisenstein operation do? So you take an M∨ local system, so think of, like, a semi-simple local system. I guess, yeah. So it's some semi-simple local system, so think of some just, like, block diagonal matrices.

好，那么，对，我想评论一下这其中的含义。那么它在说什么呢？那么，就像，我猜，这个谱 Eisenstein 运算到底做什么？那么你取一个 M∨ 局部系统，那么把它想成，比如说，一个半单局部系统。我猜，对。所以它是某个半单局部系统，那么就想成某个，比如说，分块对角矩阵。

**[00:17:26–00:17:56]** p7 · §2.1 · `thm:second-adjoint` · 注

> And then you consider all the possible ways of lifting that semi-simple local system to a local system for the parabolic. So sort of all the possible, so to say, extensions, all the ways of filling that into upper triangular matrices that reproduce what you were looking at along the diagonal. And then you take the corresponding G∨ local systems.

然后你考虑把这个半单局部系统提升为抛物（子群）的一个局部系统的所有可能方式。所以可以说是所有可能的扩张，所有把它填成上三角矩阵、并且在对角线上重现你刚才所看之物的方式。然后你取相应的 G∨ 局部系统。

**[00:17:56–00:18:55]** p7 · §2.1 · `thm:second-adjoint` · 注

> kind of a quite natural operation, I would say. It's also maybe exactly the kind of thing which is invisible in the classical laying lens program. So, like, in usual spectral theory, like, how should I say it, you only see, like, sort of Hecke eigenvalues are not able to distinguish like general local systems, general Galois parameters from their semi-simplifications. And so, yeah. So these two are sort of the same at the level of semi-simplifications by definition. So, just a comment. Okay.

可以说是一个相当自然的运算。这也可能恰恰是在经典的 Langlands 纲领中看不见的那类东西。那么，就像，在通常的谱理论里，怎么说呢，你只看到，比如说 Hecke 特征值无法把一般的局部系统、一般的 Galois 参数与它们的半单化区分开来。而所以，对。所以按定义，这两者在半单化的层面上算是同一的。所以，只是一个评论。好。


## §5.2 范畴化的几何 Langlands 等价

**[00:18:55–00:19:39]** p18 · §5.2 · `thm:action-factors` · 注

> Yeah, and so this is saying that operation of kind of, again, considering all the lifts to the parabolic and then integrating over those, saying that that's what corresponds, that's what this geometric Eisenstein series is doing, is it's, you know, it's affecting that on the automorphic side. Okay, questions? There's no comparison between the P side and the local system.

对，那么这就是说，那个运算——再次地，考虑所有到抛物的提升，然后对它们积分——是说那就是对应的东西，那就是这个几何 Eisenstein 级数在做的事，就是说，你知道，它在自守这一侧实现那件事。好，有问题吗？（问：）P 这一侧和局部系统之间没有比较吗？


## §2.1 尖点性

**[00:19:39–00:20:43]** p7 · §2.1 · 题外

> That's right. That's the... Yeah, yeah, yeah. That's the misleading thing that everyone always... It's extremely tempting to say that, and it's not how it works. You can just... There's a functor also independent of the force of the parabola? The functor is not independent of the force of the parabola. There's... So there's another operation you can do, which is called compactified Eisenstein series. Maybe I'll fumble some words about it at some point. And a wrong but almost correct statement is that the compactified Eisenstein series functor corresponds to pushforward from here to here. So that's just sort of like taking a semi-simple local system for the Levi and considering it as a local system for GCHUK.

没错。这是那个……对对对。这就是大家总是……那个误导人的东西。说成那样是极其诱人的，但事情不是那样运作的。你可以就……（问：）还有一个函子，它也不依赖于抛物（子群）的选择吗？（讲者：）这个函子并非不依赖于抛物（子群）的选择。有……所以还有另一个你可以做的运算，叫做紧化 Eisenstein 级数。也许我什么时候会就它胡乱说几句。而一个错误但几乎正确的陈述是：紧化 Eisenstein 级数函子对应于从这里到这里的前推。那么那大致就相当于，取 Levi 的一个半单局部系统，并把它看作 GCHUK〔?〕的一个局部系统。

**[00:20:43–00:21:52]** p7 · §2.1 · 题外

> Can you also use intertwined operators to construct maybe natural transformations between their inductions from those parabolics? Yes. That's kind of exactly one of the key points of this original Braverman-Gaitsgory paper. I do know exactly that. I have the principal case in my head, but I think they... I forget whether they, in general, treat associated parabolics or only conjugate parabolics.

你也能用交错算子来构造它们从那些抛物（子群）的诱导之间的自然变换吗？能。这差不多正是原始的 Braverman–Gaitsgory 论文的关键点之一。我确实确切地知道那个。我脑子里有主情形，但我想他们……我忘了他们一般处理的是相伴抛物（子群）还是只处理共轭抛物（子群）。

**[00:21:54–00:22:45]** p7 · §2.1 · 题外

> But I think probably that... Okay, I'm not sure. But anyway, yeah, a posteriori, all of those things are true. But there's, yeah, again, they're true for that other form. Other questions? Okay, so Dustin asked me to say a couple words about how the proof of this diagram goes, so I'll kind of... No, I didn't. You did. It was at lunch, like two days ago. Yeah, but I didn't ask you to do it. I thought you did. Oh.

但我想大概……好，我不确定。但无论如何，对，事后看来，所有那些东西都是对的。但还有，对，再次地，它们对那个另外的形式是对的。还有其他问题吗？好，那么 Dustin 让我就这个图表的证明讲几句，所以我大概会……——不，我没有。——你说了。——那是在午饭时，大概两天前。——对，但我没有让你这么做。——我以为你让了。——哦。

**[00:22:45–00:24:00]** p7 · §2.1 · 题外

> Okay, well, no, but in the first talk, you're right, you weren't at the first talk, but I told everyone, just tell me wish lists, and I'll try to do the things. I don't have to do it. How does it, like, compatible with the Spectre site? You need to use a compatible ISSA counter to have this diagram compute? Um, uh, no? Wait, okay, sorry, maybe I should... Okay, first of all, I should say it commutes up to cohomological shifts and tensoring by line bundles. So there are slight subtleties there, so I'll just always, once and for all...

好，嗯，不，但在第一场报告里——你说得对，你不在第一场报告——但我跟大家说了，就把愿望清单告诉我，我会试着做那些事。我不必做它。（问：）它怎么，比如说，跟谱侧相容？你需要用一个相容的 ISSA〔?〕才能使这个图表可算吗？嗯，呃，不是？等等，好，抱歉，也许我应该……好，首先，我应该说它在上同调平移和张量线丛的意义下交换。所以那里有些细微之处，所以我干脆总是，一劳永逸地……

**[00:24:00–00:24:33]** p7 · §2.1 · 题外

> Yeah, but at the top you don't, you need the Drinfeld compactification. To do what? To do the, to define that, you know, shrink. Well, I don't, so I would say you need the Drinfeld compactification to prove it exists, this functor. But, but see, I wrote down this constant term functor, so it's some functor from here to here, no Drinfeld compactification, and then it's a yes or no question, does it have a left adjoint?

对，但在顶部你不需要，你需要 Drinfeld 紧化。（问：）做什么用？（讲者：）做那个，定义那个，你知道，收缩〔?〕。嗯，我不，所以我会说，你需要 Drinfeld 紧化来证明它存在，这个函子。但是，但是你看，我写下了这个常数项函子，所以它是从这里到这里的某个函子，没有 Drinfeld 紧化，然后问题就是一个是或否的问题：它有没有左伴随？

**[00:24:33–00:25:04]** p7 · §2.1 · 题外

> general categorical assertion. And then there's a question, how do you prove it has a left adjoint? So, I mean, the theorem is, yes, it has a left adjoint, and the proof goes through the Drinfeld compactification, absolutely. And all the sort of proofs in this world go through the Drinfeld compactification in many ways. But in order to state the diagram, I don't need the Drinfeld compactification if you just accept that the left adjoint exists. Yeah. Does that answer your question?

一般的范畴断言。然后有一个问题：你怎么证明它有左伴随？所以，我是说，定理是：是的，它有左伴随，而证明要经过 Drinfeld 紧化，绝对如此。而这个世界里所有那类证明都以许多方式经过 Drinfeld 紧化。但为了陈述这个图表，只要你接受左伴随存在，我就不需要 Drinfeld 紧化。对。这回答了你的问题吗？

**[00:25:04–00:26:51]** p7 · §2.1 · `thm:second-adjoint` · proof

> OK, let me just say a couple words about how you prove something like this, but less than maybe I'd planned. OK, so let me do the outline. And let me just assume for simplicity that p is equal to b. and M is equal to T, convenience. It doesn't really make a serious difference. Well, it makes a serious difference at some points, but. OK, so first you reduce to showing the following diagram commute. So it's sheaves on G, oops, on M, on T, T-modules on G, and then here is QCoh(LocSys) T∨, but so far it's exactly the same diagram, but then I'm going to put QCoh(LocSys) G∨ here, and I'm going to do this coarse functor, and you're basically reduced to this by definition of LG. I mean, you have to unwind a little bit the homological algebra and make sure certain things are bounded from below, but that's...

好，我就讲几句怎么证明这类东西，但也许比我原计划的少。好，那么我来做这个提纲。为了方便，我就假设 p 等于 b，并且 M 等于 T。这其实不会造成实质差别。嗯，在某些点上它会造成实质差别，但。好，那么首先你归约到证明下面这个图表交换。那么它是 G 上的层——哎呀，是 M 上的、T 上的，G 上的 T-模，然后这里是 QCoh(LocSys) T∨，但到目前为止图表完全一样，但接着我要把 QCoh(LocSys) G∨ 放在这里，并且我要做这个粗糙的函子，而按 LG 的定义你基本上就归约到这个。我是说，你得稍微展开一点同调代数，并确保某些东西有下界，但那是……

**[00:26:52–00:27:50]** p7 · §2.1 · `thm:second-adjoint` · proof

> Okay. But I thought your motivation for IndCoh and Nilp was the bottom functor. The bottom what? The bottom functor was not going to work at the QCoh level. I mean, like, I'm just, like, I'm literally just, so to say, like, applying this functor psi. Okay, the diagram does not commute if you, sorry, so, okay, what I'm trying to say is there's, disfunctor, psi, that goes to QCoh, Luxus, G∨. This is generally for a proper map. Oh, okay. For arbitrary pushforwards, pushforwards are intertwined by this thing. Okay, so yeah, the pushforward still exists, but it's just not, doesn't commute with colimits anymore.

好。但我以为你对 IndCoh 和 Nilp 的动机是最底下那个函子。（问：）最底下那个什么？（讲者：）最底下那个函子在 QCoh 层面上是行不通的。我是说，就像，我就是，字面意义上就是，这么说吧，应用这个函子 psi。好，这个图表不交换，如果你——抱歉，那么，好，我想说的是，有一个函子，psi，它到 QCoh(LocSys) G∨。这一般是对于紧合映射。哦，好。对于任意的前推，前推都被这个东西联系起来。好，那么，对，前推仍然存在，只是它不再，不再与余极限交换。

**[00:27:50–00:28:15]** p7 · §2.1 · `thm:second-adjoint` · 注

> It does commute with colimits, it doesn't have a right adjoint that commutes with colimits. It doesn't have a right adjoint that commutes with colimits, so you can still talk about it. You can still talk about it, and the diagram's still supposed to commute. But let me say, you could have done a parallel thing here with constant terms. So like, if you went... So if you took... What I want to say is, the parallel thing for constant terms...

它确实与余极限交换，它没有一个与余极限交换的右伴随。它没有与余极限交换的右伴随，所以你仍然可以谈论它。你仍然可以谈论它，而且图表按说仍然应该交换。但让我说，你本可以在这里对常数项做一件平行的事。那么就像，如果你走……那么如果你取……我想说的是，常数项的平行版本……

**[00:28:15–00:28:51]** p7 · §2.1 · `thm:second-adjoint` · 注

> You can't be as naive about it, because if you take the constant chief here, you'll get non-zero constant terms when you go down to Bun_T, but if you apply the course Langlands functor, it goes to zero. That's like a serious... The commutation with constant terms doesn't just reduce to this sort of picture, but the commutation with Eisenstein series does.

你不能对这件事那么天真，因为如果你在这里取常数项，那么当你下降到 Bun_T 时就会得到非零的常数项，但如果你应用那个〔?〕Langlands 函子，它就变成零了。这就像一个严重的……与常数项的交换性并不只是归结为这种图景，但与 Eisenstein 级数的交换性确实如此。

**[00:29:00–00:29:57]** p7 · §2.1 · `thm:second-adjoint` · 注

> Okay, so first we're just showing this. Okay, now... Okay, so the... Okay, what would I sort of... Okay, let me mention something kind of... Okay, so then you can sort of pass to right adjoints everywhere. Oh, I'm saying it wrong. Okay, let me say... What am I trying to say?

好，那么首先我们只是在展示这个。好，现在……好，那么……好，我大概会怎么……好，让我提一件有点……好，那么接着你大概可以到处过渡到右伴随。哦，我说错了。好，让我说……我想说的是什么？

**[00:30:35–00:32:32]** p7 · §2.1 · `thm:second-adjoint` · 注

> Sorry, just one second. I want to not screw this up too badly. So you pass to what's called the dual categories, and then you have to maybe have a little bit more input. But let me just ask you to believe me the plausible assertion that then what you're reduced to showing is that the following diagram commutes. So I sort of just want to move the QCoh, locus, G∨ up to the left here. So this is going to be this constant term spectral, which is given by the right adjoint formula here. So this is Q∨, lower star, P∨, upper star, or the sort of quasi-coherent version of it. Sometimes you write this.

抱歉，就一秒钟。我不想把这件事弄得太糟。那么你过渡到所谓的对偶范畴，然后你也许需要再多一点输入。但让我就请你们相信我这个看似合理的断言：那么你被归结为要证明的是下面这个图表交换。所以我只是想把这里的 QCoh, locus, G∨ 往左移。那么这将是这个谱常数项，它由这里的右伴随公式给出。所以这就是 Q∨ 下星号、P∨ 上星号，或者它的某种拟凝聚版本。有时候你会这样写。


## §5.2 范畴化的几何 Langlands 等价

**[00:32:32–00:33:13]** p18 · §5.2 · `thm:action-factors` · 构造

> And then here this is going down to G modules on G, this is my constant term star, and this is G modules on T, and so what is this functor doing? So this is acting on this Poincaré object, and let me just, I think it's,

然后这里这个下降到 Bun_G 上的 D-模，这是我的常数项星号，而这个是 Bun_T 上的 D-模，那么这个函子在做什么？那么它作用在这个 Poincaré 对象上，而让我就，我想它是，

**[00:33:18–00:34:02]** p18 · §5.2 · `thm:action-factors` · 构造

> I feel like I'm skipping some steps, but I just want to say that this is kind of clearly the same level of difficulty as the statement over there. And so I would say maybe the main step, well, there's sort of two main steps in this argument. So the first is calculate where O goes. And so what is this? So if you do the sort of upper circuit, or maybe I'll do the lower circuit first.

我觉得我跳过了一些步骤，但我只想说，这和那边的陈述显然是同一级别的难度。所以我会说，也许主要的一步，嗯，这个论证里大概有两个主要步骤。那么第一步是计算 O 去了哪里。那么这是什么？那么如果你走上面这条回路，或者也许我先走下面这条回路。

**[00:34:03–00:35:17]** p18 · §5.2 · `thm:action-factors` · 构造

> This circuit, so this is this part of my diagram, it sends it to constant term star of Poincaré sheaf. Clear? And then if you run this circuit, so what do we end up with? So we get this object, q-star of O-loxus B∨, well, but kind of like the Langlands dual to that. So if you like, this is what you get by acting on kind of the skyscraper sheaf at the trivial at like the trivial t-bundle. So this is sort of unwinding what LT is. Well, or maybe a better way to say this is this kind of Q∨ lower star of O Oxy's P∨.

这条回路，那么这是我图表中的这一部分，它把它送到 Poincaré 层的常数项星号。清楚吗？然后如果你走这条回路，那么我们最终得到什么？那么我们得到这个对象，q 星号下的 O-loxus B∨，嗯，不过大致上是它的 Langlands 对偶。所以如果你愿意，这就是通过作用在某种摩天层上得到的，即在平凡处、就像在平凡 T-丛处的摩天层。所以这有点像把 LT 是什么展开来看。嗯，或者也许更好的说法是，这就是这种 Q∨ 下星号下的 O Oxy's P∨。

**[00:35:18–00:36:43]** p18 · §5.2 · `thm:action-factors` · 构造

> and then this is the Hecke action on the Poincare sheath for T and so what we want to do is produce an isomorphism between these two objects and so this needs sort of various geometric inputs and I'll just try to give a little bit of a feeling for it so okay so what's happening here so we have this geometric expression and this is some kind of sheaf that we want to understand and the problem with it is that this Poincaré sheaf is sort of defined with upper stars and lower shrieks and this constant term is defined with upper shrieks and lower stars and when you compose those kinds of functors it's like it's a it's a theorem how you calculate it it's not it's not just for you can't just do like naive base change and so um uh so there's a um

然后这是对 T 的 Poincaré 层的 Hecke 作用，所以我们想要做的是在这两个对象之间构造一个同构，而这需要各种几何输入，我只想试着给它一点感觉。那么好，这里发生了什么？那么我们有了这个几何表达式，这是某种我们想理解的层，而它的问题在于，这个 Poincaré 层是用上星号和下叹号定义的，而这个常数项是用上叹号和下星号定义的，当你复合这类函子时，这就像——这是一个定理，关于怎么计算它，它不是……你不能只是做那种朴素的基变换。所以嗯、呃，所以有一个嗯

**[00:36:43–00:38:02]** p18 · §5.2 · `thm:action-factors` · 构造

> a theorem due to Drinfeld and Gaitsgory, and it's this kind of second adjointness in this world, Bernstein-style second adjointness, and it says that this constant term functor is equal to the sort of shriek version of the constant term functor, but for the opposite parabolic. So here I take Bun_M, I take bun P-minus, I take Bun_G, and I apply this Q-minus, P-minus, and the constant term shriek is equal to this P-minus upper star, Q-minus lower shriek. Well, and again, in particular, this functor is well-defined in the demodule world, and kind of for different reasons than happened for the Eisenstein series. And so now you can calculate

一个由 Drinfeld 和 Gaitsgory 得到的定理，它就是这个世界里的这种第二伴随性，Bernstein 式的第二伴随性，它说这个常数项函子等于常数项函子的叹号版本，但是是对相反抛物子群的。那么这里我取 Bun_M，我取 Bun_{P-}，我取 Bun_G，然后我应用这个 Q-、P-，而常数项叹号等于这个 P- 上星号、Q- 下叹号。嗯，再说一次，特别地，这个函子在 D-模世界里是良定义的，而且其原因与 Eisenstein 级数那里发生的情况不同。所以现在你可以计算

**[00:38:03–00:39:11]** p18 · §5.2 · `thm:action-factors` · 构造

> This constant term Schriek, well, you can calculate this constant term star, Poincaré sheaf, as constant term Schriek minus Poincaré sheaf. And now this is something that can be calculated by base change. So I take this Bun_N with the omega, this map down to A1 by the exponential, and then I have this map with the omega. down to a Bun_G. And then I have this P going to Bun_B minus, and this Q going down to Bun_T. And I'm just doing sort of upper stars and lower shrieks along this diagram. And so I can calculate this by base change. And so what is this kind of Bun_B minus?

这个常数项叹号，嗯，你可以把这个常数项星号下的 Poincaré 层，计算成常数项叹号下的减号 Poincaré 层。而现在这是可以用基变换来计算的东西。那么我取这个带 Ω 的 Bun_N，这个通过指数映射下降到 A^1 的映射，然后我有这个带 Ω 的映射，下降到 Bun_G。然后我有这个 P 到 Bun_{B-}，以及这个 Q 下降到 Bun_T。而我只是沿着这个图表做上星号和下叹号。于是我可以由基变换来计算这个。那么什么是这个 Bun_{B-}？


## §2.1 尖点性

**[00:39:12–00:41:10]** p7 · §2.1 · `thm:second-adjoint` · proof

> So what is this fiber product? So this fiber product, let's say for SL2, parametrizes the following sorts of data. So I have a point in this Bun_N^Ω, and then I also have a point in ban B. and I should say that these both give isomorphisms between the determinant of E and O and those should give you the same isomorphism so there are sort of these transverse maps that are kind of measuring how far apart these flags are from each other let me just make that remark and and again sort of by the setup these are actually dual maps but yeah up to this twist by omega this is sort of a map to g mod this is a map from the curve to g mod b minus mod n so it's sort of a twisted notion of a map like that so there's an open inside of here where the two flags are

那么这个纤维积是什么？这个纤维积，比如说对 SL_2 而言，参数化下面这类数据。我在这个 Bun_N^Ω 里有一个点，然后我在 Bun_B 里也有一个点，而我应该说，这两者都给出 E 的行列式与 O 之间的同构，而那些应该给你同一个同构。所以有这种横截的映射，它们某种程度上在度量这些旗彼此相距多远。让我就作这个说明。而且，再说一次，按这个设定，这些其实是对偶的映射。但是对，在由 Ω 作这种扭转的意义下，这有点像到 g mod 的映射，这是从曲线到 g mod b minus mod n 的映射，所以它是那种映射的一种扭转概念。所以这里内部有一个开集，其中两个旗是

**[00:41:10–00:42:25]** p7 · §2.1 · `thm:second-adjoint` · proof

> and generic relative are generically on x transverse to each other so this is sort of like saying there's this map from x to g mod b mod n kind of twisted by some omega maybe that's the kind of data of a map here and then I'm saying that this is supposed to end there's a minus and then here there's sort of this open point which is n omega b minus mod b minus mod n omega and I want there to be some open u instead of x where this factors through this open point and so this is called Zastava space as far as I understand Zastava is Croatian for flag and it was named by Mirković who's Croatian and

而且一般位置下它们是在 x 上一般地彼此横截的。所以这有点像在说，有这样一个从 x 到 g mod b mod n 的映射，它某种程度上被某个 Ω 扭转。也许那就是这里一个映射的这类数据。然后我在说，这应该结束……有一个减号，然后这里有这样这个开点，即 n omega b minus mod b minus mod n omega，而我想要存在某个代替 x 的开集 u，使得它通过这个开点分解。所以这被称为 Zastava 空间。据我所知，Zastava 在克罗地亚语里是旗的意思，它是由 Mirković 命名的，他是克罗地亚人，而且

**[00:42:27–00:44:01]** p7 · §2.1 · `thm:second-adjoint` · 注

> And it's sort of a very nice geometric setup. So in the example, this corresponds to the diagonal maps being non-zero, explicit open condition. And so you end up with this Zastava inside of this space. And so you do the following check. basically, what am I doing? So I'm taking this exponential sheaf here, I'm pulling it back to this fiber product, and then I'm pushing forward to Bun_T, and you check that the sort of pull push for this fiber product is the same as for Zastava. So this is somehow, let me just say, this is sort of a, it's part of

而且这是一个非常好的几何设定。所以在例子里，这对应着对角映射非零，一个显式的开条件。于是你最终得到这个空间内部的这个 Zastava。然后你做下面这个检查。基本上，我在做什么？那么我在这里取这个 exp 层，我把它拉回到这个纤维积，然后我把它前推到 Bun_T，而你验证这个纤维积上的这种拉回-前推与 Zastava 上的相同。所以这在某种意义上，让我就说，这是一种，它是……的一部分

**[00:44:02–00:44:36]** p7 · §2.1 · `thm:second-adjoint` · 注

> This is a familiar pattern in geometric representation theory where when you deal with some kind of Whittaker object and you try to compute some kind of, something like a constant term for it, I mean just when you're playing with Whittaker things on kind of the flag variety, they really kind of only can see the open brew hot cell. So for example, you can talk about Whittaker sheaves on the flag variety and those are all supported on the open brew hot cell.

这是几何表示论中一种熟悉的模式：当你处理某种 Whittaker 对象，并试图为它计算某种东西，比如常数项时，我是说，当你在旗簇上摆弄 Whittaker 的东西时，它们实际上某种程度上只能看到开的 Bruhat 胞腔。所以例如，你可以谈论旗簇上的 Whittaker 层，而它们都支撑在开的 Bruhat 胞腔上。

**[00:44:36–00:45:55]** p7 · §2.1 · `thm:second-adjoint` · 注

> And this is kind of modeled on that sort of idea. And so then there's a little bit more geometry, which is that this Zastava space actually maps to some kind of space of divisors. So let me say div x for lambda check pause. So these are divisors. on x, valued in positive co-weights, where positive co-weights means divisors of the form sum ni alpha check i, so these are the simple co-roots, and of course all the ni's are greater than or equal to zero. So in other words, this is just a product over the nodes in the Dynkin diagram of symmetric powers of the, it's a disjoint union of products of symmetric powers with the indexes labeled by nodes of the Dynkin diagram. And then this is mapping down to Bun_T, and the, sorry, the statement is that, nope, other way.

而这是照着那类想法做的模型。那么接下来还有一点几何，就是：这个 Zastava 空间其实映到某种除子空间。所以我把它写作 div x，对应 lambda check〔?〕。那么这些是 x 上的除子，取值在正余权中，所谓正余权是指形如 sum ni alpha check i 的除子，其中这些是单余根，当然所有 ni 都是大于等于零的。换句话说，这不过是 Dynkin 图上各节点处对称幂的乘积，它是若干对称幂乘积的不交并，指标由 Dynkin 图的节点标记。然后它映到 Bun_T，而，呃，抱歉，陈述是这样的，不对，反过来了。

**[00:45:55–00:46:45]** p7 · §2.1 · `thm:second-adjoint` · proof

> The statement is that the Zastava space actually maps to this space of divisors. Again, the idea being you get a divisor from this cross map. It's the divisor of zeros of the map. And that's what your divisor will be. And you can kind of clearly read off the data of this L from the data of that divisor. because this L dual, for example, will be omega of one half twisted by the divisor. And then it turns out that this picture of Zastava over the space of divisors, this is actually all local on the curve.

陈述是：Zastava 空间其实映到这个除子空间。同样地，想法是：你从这个 cross〔?〕映射得到一个除子。它是这个映射的零点除子。那就是你得到的除子。而你差不多能清楚地从这个除子的数据读出这个 L 的数据。因为比如说这个 L 的对偶，就是 omega 的 1/2 次幂再扭上这个除子。然后结果是，Zastava 空间到除子空间的这幅图景，其实全都是曲线上的局部的东西。

**[00:46:48–00:47:16]** p7 · §2.1 · `thm:second-adjoint` · proof

> So it's not really a global statement anymore. So this is something which makes sense for, like, I can talk about the space of divisors for an affine curve. I can talk about the Zastava space for an affine curve. Sort of because everything for the Zastava space is trivialized on some ompen, nothing really, sort of, there's just some, like, bubbles around some finite set of points where all of the action happens. And so the...

所以它其实不再是整体性的陈述了。所以这是对……说得通的东西，比如我可以在仿射曲线上谈论除子空间。我可以在仿射曲线上谈论 Zastava 空间。多多少少是因为 Zastava 空间的一切都在某个开集上平凡化了，其实没什么，只是某些有限点集周围的几个泡泡，所有的作用都发生在那里。于是这个……

**[00:47:17–00:48:30]** p7 · §2.1 · `thm:second-adjoint` · proof

> so all of a sudden this sort of problem of global nature becomes a problem of local nature and and then you're really kind of that's the sort of thing that I guess we're good at doing in geometric representation theory and let me just comment that the so the explicit calculation in this case sort of on the Zastava space was actually done in my thesis. Yeah, again, the methods very much are using compactified Eisenstein series and all these kinds of things, but that's what the answer is. What is a compactified Eisenstein? Let me not do it. Yeah, we can talk about it afterwards. Yeah, again, it's... Okay, do you know this Drinfeld compactification?

于是突然间这种整体性质的问题就变成了局部性质的问题，然后你就真的……这大概就是我们在几何表示论里擅长做的那类事。而且我只想评论一句：这个情形下，也就是 Zastava 空间上的这个显式计算，其实是在我的博士论文里做的。对，同样地，方法很大程度上是用紧化 Eisenstein 级数以及诸如此类的东西，但答案就是这样。什么是紧化的 Eisenstein？这个我就不讲了。对，我们可以之后再谈。对，同样地，它是……好，你知道这个 Drinfeld 紧化吗？

**[00:48:33–00:48:52]** p7 · §2.1 · `thm:second-adjoint` · 注

> You heard the definition. Okay, it gives you a correspondence between Bun_G and Bun_M, let's say. You just pull back, tensor by the IC sheaf up there, and then push forward. So that's the definition. Turns out this IC sheaf is pretty manageable, and kind of, on the spectral side, this is much more like just, again, sort of restriction from...

你听过这个定义了。好，它给你一个 Bun_G 与 Bun_M 之间的对应，就这么说吧。你只要拉回，张上那里的 IC 层，然后前推。这就是定义。结果这个 IC 层相当好处理，而且多多少少，在谱侧，这更像是，再说一次，像是从……的限制。

**[00:48:52–00:49:15]** p7 · §2.1 · `thm:second-adjoint` · 注

> It's just sort of like the pushforward from LocSys_{M∨} to LocSys_{G∨}. That's like a slightly lie. You have to be a little bit careful about it. But that idea tends to make a lot of these calculations much simpler. And then you can re-express you. So how is it used in practice? It's compactified. So you can re-express one through another? Well...

它就差不多是从 LocSys_{M∨} 到 LocSys_{G∨} 的前推。这稍微有点说谎。你得小心一点。但这个想法往往能让很多这类计算简单得多。然后你能重新表达〔?〕。那么它实际上怎么用？它是紧化的。所以你能用一个来重新表达另一个？嗯……

**[00:49:17–00:49:51]** p7 · §2.1 · `thm:second-adjoint` · 注

> Okay, it's kind of the following thing. So I guess I said the calculation was done, but here's some kind of object, which is like not completely trivial. If you sort of do the compactified Eisenstein series version instead, you basically get just O of locus T check. In other words, you just get the skyscraper sheaf at the origin. And so it's kind of a simpler object. And so you play those two things off of each other in order to... Okay, so you can do these things to kind of compactify things.

好，是这样的。我猜我说过这个计算已经做完了，但这里有某种对象，它并不是完全平凡的。如果你改做紧化 Eisenstein 级数那个版本，你基本上就只得到 locus T check 上的 O。换句话说，你只得到原点处的摩天大楼层。所以它是某种更简单的对象。于是你把这两样东西互相权衡，为的是……好，所以你可以用这些来把东西紧化。

**[00:49:51–00:50:18]** p7 · §2.1 · `thm:second-adjoint` · 注

> Yeah, that's a reasonable way to think about it. So it's just like the thing you have to calculate is sort of, like, there's some ways of moving between this Eisenstein series and this compactified Eisenstein series. It's sort of what you should think. There are some procedures. And again, it's sort of like, there's some sort of amount of conservation of difficulty that happens in converting.

对，这是个合理的理解方式。所以就是这样：你要计算的东西，多多少少……在这个 Eisenstein 级数和这个紧化 Eisenstein 级数之间有一些来回移动的方式。你大概应该这样想。有一些程序。而且再说一次，转换的时候有某种难度守恒。

**[00:50:18–00:50:49]** p7 · §2.1 · `thm:second-adjoint` · 注

> If you have a problem about Eisenstein series, there's probably a corresponding problem about compactified Eisenstein series, which are roughly equivalent. Take that with a grain of salt, but it's roughly equivalent. And the problem about compactified Eisenstein series, the thing you have to calculate might just be easier. It might just be this Poincare instead of... Yeah. Is there an analogue of this second adjointness for other elements of the file group? I do not...

如果你有一个关于 Eisenstein 级数的问题，大概就有一个相应的关于紧化 Eisenstein 级数的问题，两者大致等价。这话你得打个折扣听，但大致是等价的。而关于紧化 Eisenstein 级数的问题，你要算的东西可能恰好更容易。可能就只是这个 Poincare，而不是……对。对于 file group〔?〕的其他元素，这个第二伴随性有类比吗？我不……


## §5.2 范畴化的几何 Langlands 等价

**[00:50:50–00:51:48]** p18 · §5.2 · 题外

> I would say no. Yeah. Yeah. Of course, I would be happy to hear I was wrong in some sense, but yeah. Can I also ask you to just say a couple of words about what these shifts and twists you were talking about are? Or how they come in? Sure. So let me just say one word about that. Oh, I lost it. Okay. So when I did this spectral Eisenstein series, there's like there's LocSys P∨ mapping down to LocSys M∨ and that's this quasi-smooth morphism and so you have like upper star functor but you also have an upper shriek functor which is the same up to tensoring by a line bundle it's like that that kind of issue is so is it like do you have to at some point extract the square root of this twist or is it

我会说没有。对。对。当然，如果听到我在某种意义上错了，我会很高兴，但是，对。我能不能也请你稍微说几句，你讲的这些平移和扭转是什么？或者它们怎么进来的？当然。那我就说一句。噢，我忘了。好。那么当我做这个谱 Eisenstein 级数时，有 LocSys P∨ 映下来到 LocSys M∨，这就是那个拟光滑态射，于是你有上星号函子，但你也有上感叹号函子，后者在张上一个线丛之后是同一个，就是这类问题，所以，是不是你得在某个时刻取这个扭转的平方根，还是说

**[00:51:48–00:52:28]** p18 · §5.2 · `thm:action-factors` · 注

> I want to be careful because I didn't prepare the normalizations.

我想谨慎一点，因为我没有准备归一化。

**[00:52:33–00:53:37]** p18 · §5.2 · `thm:action-factors` · 注

> let's see if I can say I would kind of say the following so I like my experience with this stuff is that like there are various diagrams you want to have commute in this whole story so like yeah you would like that one just to commute but but also like you would you would also like like this Poincaré sheaf to just correspond to to um O, for example. But already there are sort of choices about what this Poincaré sheaf is. So you push forward the constant sheaf, I said, in some global setting, but there's also a natural functor from the local Whittaker category to D of Bun_G, which is also a version of Poincaré series. And this version of the functor, it's going to...

我们看看我能不能说。我大概会这么说：我对这堆东西的经验是，在整个故事里，有各种各样的图你想让它们交换。所以，对，你会希望那一张就交换，但你也希望，比如说，这个 Poincaré 层就对应到，呃，O。但关于这个 Poincaré 层是什么，已经有了一堆选择。所以，我说过，你在某种整体设定下前推常值层，但也有一个从局部 Whittaker 范畴到 D of Bun_G 的自然函子，它也是 Poincaré 级数的一个版本。而这个版本的函子，它会……

**[00:53:37–00:54:06]** p18 · §5.2 · `thm:action-factors` · 构造

> send the unit object in like RepG-Check or in the Whittaker category for the FN gross money to basically the same Poincaré sheaf, but there's a cohomological shift because it's not sensitive to the dimension of Bun_N, which has the genus of the curve entering in, which is kind of the constant sheaf did. So you're going to see something about like maybe omega on Bun_N versus the constant sheaf on Bun_N entering in in that setting. And so already kind of for what the Poincaré sheaf is, it's a little bit defined up to cohomological shifts itself.

把 RepG-Check 里的单位对象，或者〔?〕的 Whittaker 范畴里的单位对象，送到基本上同一个 Poincaré 层，但有一个上同调平移，因为它对 Bun_N 的维数不敏感，而那里有曲线的亏格进来，常值层则多多少少是这样。所以你会看到，或许 Bun_N 上的 omega 与 Bun_N 上的常值层，在那个设定里进来。所以已经，就 Poincaré 层是什么而言，它本身在某种程度上只定义到上同调平移为止。

**[00:54:06–00:54:36]** p18 · §5.2 · `thm:action-factors` · 构造

> But then, anyway, I would just say there are sort of these commuting diagrams you want about like Whittaker coefficients, about like Eisenstein series, about Kac-Moody localisation, and each of them, like, it's hard to make the cohomological shifts and twists, like, consistent across all three of them. And so when you simplify one of them, the other two pick up some kind of annoyances. That's the general problem.

但然后，不管怎样，我只会说，有这些你想让它们交换的图，关于 Whittaker 系数、关于 Eisenstein 级数、关于 Kac–Moody 局部化，而每一张里，都很难让上同调平移和扭转在这三者之间保持一致。所以当你把其中一个简化时，另外两个就会沾上某种麻烦。这就是那个普遍的问题。

**[00:54:38–00:55:23]** p18 · §5.2 · `thm:action-factors` · 构造

> That's the technical point. So all of them have their little room for ambiguities, and it's a little bit, a little bit, yeah, I mean, you see this also in this Ben-Zvi, Sakellaridis, Venkatesh stuff, where they're sort of, I think, they have a little bit of a science for, around these, again, line bundles and cohomological shifts, sort of like for each.

这就是技术上的那个要点。所以它们每一个都有自己那点模棱两可的余地，而且有一点、有一点，对，我是说，你在 Ben-Zvi、Sakellaridis、Venkatesh 那些东西里也能看到这一点，他们差不多，我觉得，他们围绕着这些——又是线丛和上同调平移——多少有点讲究，差不多是每一个都这样。

**[00:55:24–00:56:27]** p18 · §5.2 · `thm:action-factors` · 构造

> each one of these like relative Langland settings or something I think you you kind of always see it it has its own little obstructions in some way that's my at least that's what's in my I am worried about this stuff um uh okay so that was step one I guess I don't completely want to um uh spell out step two but let me just kind of give a feeling for it so what's the issue so the issue is okay What you want to do is upgrade this diagram to be acted on everywhere by QCoh of LocSys_{G∨} so that just computing the diagram on the single object works. That's not quite sufficient here. So let me just say step two is

这些东西每一个，比如相对的 Langlands 设定之类的，我觉得你总是能看到，它在某种程度上都有自己那点障碍，这是我的——至少是我心里的东西，我担心这类东西。嗯、呃，好，那算是第一步吧，我想我并不完全想，嗯、呃，把第二步讲清楚，但我先稍微给个感觉。那么问题在哪？问题是——好，你想做的是把这张图升级，让它处处被 QCoh of LocSys_{G∨} 作用，这样只在单个对象上算这张图就行得通。在这里这还不够。那么我就说，第二步是

**[00:56:31–00:57:43]** p18 · §5.2 · `thm:action-factors` · 注

> So you refine the diagram above. So what you try and do is something kind of strictly harder than prove this diagram. Call it partially enhanced. So it turns out that there's a canonical way to upgrade the Eisenstein series functor to actually... So this was done by Braverman and Gaitsgory.

所以你把上面的图精细化。你想做的是一件比证明这张图严格来说更难的东西。叫它部分增强。结果是，有一种典范的方式把 Eisenstein 级数函子升级成实际上……这件事是 Braverman 和 Gaitsgory 做的。

**[00:57:49–00:58:47]** p18 · §5.2 · `thm:action-factors` · 注

> And so what they did is, so to say they computed like the Hecke action on this Eisenstein. So what you can do is you can run this i's and sine constant term. Oh, it's kind of, you can do it dually in both directions. But what they sort of did is you can say, okay, suppose I apply a Hecke functor on Bun_G and then take the constant term of that. What's the result going to be in terms of Bun_T? And kind of the diagram I was saying before, it doesn't like, kind of means the question doesn't quite make sense well, anyway because the answer is not expressible purely in terms of maybe I should say it the other way so if you do this Eisenstein series operation from here to here you can do a Hecke operator for

他们做的呢，可以说是算出了这个 Eisenstein 上的 Hecke 作用。你能做的是，跑这个 Eisenstein〔?〕和常数项。哦，差不多，你可以往两个方向对偶地做。但他们大概做的是：你可以说，好，假设我在 Bun_G 上作用一个 Hecke 函子，然后取它的常数项。结果用 Bun_T 来说会是什么？而我之前说的那张图，它并不像——某种程度上意味着这个问题并不太说得通，好吧，总之因为答案不能纯粹用……也许我该反过来讲，所以如果你做这个从这儿到这儿的 Eisenstein 级数操作，你可以对一个做 Hecke 算子

**[00:58:53–00:59:23]** p18 · §5.2 · `thm:action-factors` · 注

> Also, also, okay, so you can try to ask, let me say it the way I was saying it. So you say this constant term operation, and you want to sort of formulate the question of what happens if you apply a Hecke functor on Bun_G and then take the constant term down to Bun_T. And there's a classical answer for this in automorphic forms, but, well, if you believe the philosophy, it doesn't quite, okay, like, part of where the philosophy came from was exactly this analysis, and

还有，还有，好，所以你可以试着问——让我按我原来的说法讲。你说这个常数项操作，你想大致把这个问题表述出来：如果在 Bun_G 上作用一个 Hecke 函子，然后把常数项取到 Bun_T 上，会发生什么？在自守形式里这有一个经典的答案，但是，嗯，如果你相信那套哲学的话，它并不太——好，就是说，那套哲学有一部分正是从这套分析来的，而且

**[00:59:23–01:00:59]** p18 · §5.2 · `thm:action-factors` · 注

> and what they said is that there's somehow some extra symmetries that actually any object of any object of whenever you apply constant terms it carries some sort of extra symmetries it has an action basically of the object I erased of sort of functions on this locus B check and and so that's sufficient to give an upgrade to this functor and this this is sort of by design QCoh of locus G∨, linear. And so then you try to prove that this diagram can be mutes, but to do that, you just need to know where O goes. So, because now it's a diagram of quasi-cohobloxus G∨ module categories. Okay, so that was the sort of outline of the argument. Questions? Okay. Oh, it was like, I didn't ever really need it. Well, okay, I guess there's a couple points. So one is, what's done in my thesis is for B. It was just,

他们说，不知怎么有一些额外的对称性，实际上任何对象、任何——每当你取常数项，它就带有某种额外的对称性，它基本上有这个对象的作用，我擦掉的那个对象，差不多是这个 locus B check 上的函数的作用，所以那就足以给这个函子一个升级，而这、这差不多是按设计来的 QCoh of locus G∨，线性的。于是你试着证明这张图可以交换〔?〕，但要做到这点，你只需要知道 O 到哪里去。因为现在它是拟凝聚〔?〕G∨-模范畴的一张图。好，那大概就是论证的梗概。有问题吗？好。哦，就好像，我其实从来不需要它。嗯，好吧，我想有几点。一是，我论文里做的是 B 的情形。那只是，

**[01:00:59–01:01:26]** p18 · §5.2 · `thm:action-factors` · 注

> So, and the corresponding calculation in the case of general parabolics was done in a recent paper of Hayash and Feyergman. I guess, yeah, even, in some sense, all of this theory was really only done by Braverman and Gaitsgory originally. Like, that's the sort of original sin. They did it in the case of the Beral. And Feyergman and Hayash, very nice paper.

那么，一般抛物情形的相应计算，是 Hayash 和 Feyergman 最近一篇论文里做的。我想，对，甚至从某种意义上说，这整套理论最初真的只有 Braverman 和 Gaitsgory 做过。可以说是原罪吧。他们在 Borel 的情形做了。而 Feyergman 和 Hayash，非常好的论文。


## §2.1 尖点性

**[01:01:27–01:02:17]** p7 · §2.1 · `thm:second-adjoint` · 注

> sort of reinterpreting a lot of these things but also extending to the general parabolic setting and so yeah and they have an alternative way of doing this calculation but they also reduce the corresponding calculation for parabolics to the Borel case I have both things in there in that paper but also it's just to slightly simplify the discussion so like Where the Zastava space lives, it's a little bit more complicated. It's some sort of positive Hecke modifications for M instead of... Like the space of divisors, of effective divisors, is kind of like... Like for GM, it's like two line bundles. One's embedded into the... It's like, okay, maybe O is embedded into some other...

大致上重新解释了这里面很多东西，但也推广到一般抛物情形，所以对，而且他们有一种做这个计算的替代方法，但他们也把抛物情形的相应计算归约到 Borel 情形，那篇论文里我两样都写了，但也只是为了稍微简化讨论，比如 Zastava 空间所在的地方，它要稍微复杂一点。它是 M 的某种正 Hecke 修改，而不是……比如除子空间、有效除子空间，差不多是……比如对 GM 来说，它就像两个线丛。一个嵌入到……就是说，好，也许 O 嵌入到另外某个……

**[01:02:17–01:03:21]** p7 · §2.1 · `thm:second-adjoint` · 注

> line bundle. That's one way to think about the space of divisors. And what appears as the base for this Zastava space is some sort of Hecke modifications for the Levi, so it's just a slightly more complicated story. But yeah, no serious, super serious points. Are there any questions? So what's your life from quasi-coherent to Betti? It seems to me that, well, tensor should be like some push forward. Here it's kind of like on the...

线丛。那是看除子空间的一种方式。而作为这个 Zastava 空间的底出现的，是 Levi 的某种 Hecke 修改，所以只是稍微更复杂的一个故事。不过，对，没有什么严肃的、特别严肃的要点。有什么问题吗？那么从拟凝聚到 Betti 的提升〔?〕是什么？在我看来，嗯，张量应该像是某种前推。这里它差不多是在……

**[01:03:21–01:04:29]** p7 · §2.1 · `thm:second-adjoint` · 注

> Okay, so what this is explicitly is you can take this... Okay, so maybe I should have said that LocSys B∨ over LocSys T∨... Okay, so I said the fibers are sort of like LocSys N∨, yeah? And that's kind of a quasi-affine stack, so it has... Quasi-coherent sheaves are the same as modules over its global functions. So this is... Actually, it turns out to be modules over this object inside of QCoh of, well, inside of D of Bun_T. So, like, this category is modules over this inside of here. That's kind of the relative version of what I was just mumbling. And so, what this is really saying is, like, this algebra acts on anything coming as, anything arising as constant terms. And so, yeah, so you kind of, I guess I...

好，那么这明确地是什么呢，你可以取这个……好，也许我该说 LocSys B∨ 在 LocSys T∨ 上……好，我说过纤维大致是 LocSys N∨，对吧？而它差不多是个拟仿射叠，所以它有……拟凝聚层等同于它的整体函数上的模。所以这是……实际上，结果它是 QCoh of——嗯，是 D of Bun_T 里面——这个对象上的模。所以这个范畴就是这里面的、这个对象上的模。这差不多就是我刚才嘟囔的那个相对版本。那么这真正说的是，这个代数作用在任何作为、任何作为常数项出现的东西上。于是，对，你差不多，我想我……


## §5.2 范畴化的几何 Langlands 等价

**[01:04:29–01:05:29]** p18 · §5.2 · `rem:proof` · 注

> There's also a notion of advanced constant term that's purely used, like their IGP stuff. Yeah. Yeah, that's why there's this P here instead. So this is partially enhanced. Yeah, so you can sort of imagine trying to factor this Eisenstein series. Okay, what the enhanced Eisenstein series? Okay, that whole story is about kind of changing the target of what sort of constant terms you take. So here I was saying this partially enhanced thing goes through locus B check instead of locus T check.

还有一种进阶常数项的概念，纯粹是、像是他们的 IGP 那套东西里用的。对。对，这就是为什么这里换成这个 P。所以这是部分增强。对，所以你可以想象试着把这个 Eisenstein 级数分解。好，那增强的 Eisenstein 级数是什么？好，整个这个故事是关于改变你取的常数项的目标。所以这里我说的是，这个部分增强的东西经过 locus B check 而不是 locus T check。

**[01:05:29–01:06:07]** p18 · §5.2 · `rem:proof` · 注

> The fully enhanced one goes through the formal completion of LocSys_{B∨}, well, the formal completion of LocSys_{G∨} along LocSys_{B∨}. So the sort of space which is physically the same as LocSys_{B∨}, but infinitesimally the same as LocSys_{G∨}. So that's what it does. Yeah, I think the general philosophy is that this partially enhanced thing can be slightly more elementary to set up.

完全增强的那个经过 LocSys_{B∨} 的形式完备化，嗯，是 LocSys_{G∨} 沿 LocSys_{B∨} 的形式完备化。所以是那种在底层上与 LocSys_{B∨} 相同、但在无穷小意义下与 LocSys_{G∨} 相同的空间。这就是它做的事。对，我想总的哲学是，这个部分增强的东西在搭建上可以稍微更初等一些。

**[01:06:07–01:06:34]** p18 · §5.2 · `rem:proof` · 注

> At least in the global setting, it's somehow more elementary and it's a little bit easier to wrap your head around. And it's also sufficient for all applications. However, to really kind of have...

至少整体情形下，它不知怎么更初等，也稍微更容易想明白。而且它对所有应用都够用。然而，要真正多少拥有……

**[01:06:42–01:07:13]** p18 · §5.2 · `rem:proof` · 注

> At various points in the theory, it's convenient to really have local analogues of all of these objects. And the local analogues are kind of, they're like simpler in some regards and more complex in other regards. And when you're dealing with them, it's basically as hard to do the partially enhanced version as to do the fully enhanced version. There's not like actually major simplifications that come there. So we dealt with all of this IGB stuff in the paper.

在理论的各个地方，真正拥有所有这些对象的局部类比是方便的。而局部类比呢，它们在某些方面更简单，在另一些方面更复杂。而当你处理它们时，做部分增强版本和做完全增强版本基本上一样难。那里其实没有带来什么重大的简化。所以我们在那篇论文里处理了所有这些 IGB 的东西。

**[01:07:17–01:08:28]** p18 · §5.2 · `rem:proof` · 注

> Other questions? No, I would say what they do is they construct this functor, and then I'm kind of explaining how to... So step two is kind of to first say that you're allowed to talk about this object. And now, you get a simpler problem than the one that's above, a formally simpler problem, which is to show the commutativity of this diagram. So this diagram is automatically commuted? Sorry, linear. All functions are linear. And you just need to check it? You just need to check it commutes on one object, and then you sort of refine slightly that calculation. Other questions? Okay, so I want to...

还有别的问题吗？没有。我想说的是，他们所做的就是构造这个函子，然后我大致在解释如何……所以第二步大致是先说你可以谈论这个对象。那么现在你就得到一个比上面那个更简单的问题，一个形式上更简单的问题，即去证明这个图表交换。那么这个图表是自动交换的吗？抱歉，是线性的。所有函子都是线性的。你只需要验证它？你只需要在一个对象上验证它交换，然后把这个计算稍微细化一下。还有别的问题吗？好，那么我想……

**[01:08:29–01:09:41]** p18 · §5.2 · `rem:proof` · 注

> maybe make one comment on what I think of as what I see as the simplest point of view on geometric Langlands conjectures problems in terms of like what kind of thing are you supposed to do so this is it's not exactly the way the argument's given I don't know that like Dennis would cosign onto this point of view, so take that with a... That's why I'm putting my name here. But I just sort of want to say a little bit how I think these things should go. So I want to give a little bit of development just to give you a sense for what kinds of things do you need to prove.

也许就我的看法做一点评论，我把它看成是理解几何 Langlands 猜想问题的最简单的视角，也就是：你究竟应该做什么样的事情。所以这并不完全是论证被给出的方式，我不知道 Dennis 会不会认同这个观点，所以这个观点你得打个折扣〔?〕。这就是为什么我把我的名字放在这里。但我只是有点想说一说我认为这些事情应该怎么走。所以我想稍微展开一点，好让你感觉到你需要证明的是哪些东西。

**[01:09:41–01:10:45]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

> The kinds of things we end up proving are often more sophisticated than what I'm saying and maybe eradicate certain points, but I still want to maybe just share this. So there's a sort of basic definition. Let me first give a theorem, which is due to myself and Joachim. And let me comment that this is a little bit the coarse version. And I'll say something about a more refined version later. And so it says that this category of D modules on G is compactly generated by two classes of objects.

我们最终证明的那类东西往往比我现在说的更精细，也许会抹掉某些要点，但我还是想分享一下。所以有一个基本的定义。让我先给一个定理，它是我和 Joachim 的。我先说明这是稍微粗糙的版本。稍后我会讲更精细的版本。它说的是：G 上 D-模的这个范畴由两类对象紧生成。

**[01:10:45–01:12:27]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

> Okay, so you take this Poincaré sheaf and then you apply Hecke functors to it. And then you can take a compact object here. And the second thing is you apply compactified Eisenstein series to the same sorts of objects. Or you can just say Eisenstein Maybe in practice it's just as easy to say you take Eisenstein series applied to a compact object for a proper parabolic. So this is a more refined statement than this maybe. But it's basically applying one. You just get this from this by induction. But I want to say in practice you sort of can view everything as coming either from Eisenstein series or from this Poincaré sheaf. And yeah, this is a theorem I talked about in Paris a few years ago, and so I'm not going to do it again.

好，那么你取这个 Poincaré 层，然后对它施加 Hecke 函子。然后你可以在这里取一个紧对象。第二件事是，你把紧化的 Eisenstein 级数作用到同类对象上。或者你干脆说 Eisenstein…… 也许在实践中同样方便的说法是：取 Eisenstein 级数作用在真抛物子群的一个紧对象上。所以这个陈述也许比这个更精细。但它基本上就是作用其中一个。你从这一个通过归纳就得到这个。但我想说，实践中你大致可以把一切都看成或者来自 Eisenstein 级数，或者来自这个 Poincaré 层。对，这是我几年前在巴黎讲过的定理，所以我不再重复了。

**[01:12:27–01:13:38]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

> but yeah so it's again we've sort of discussed two classes of objects inside of sheaves on Bun_G so far and this is saying that these two classes together suffice and it's a let me let me say that this is a somewhat like subtle theorem so for example like it's really sort of more naturally proved for this Shv_Nilp category in a lot of ways and then you use this kind of equivalence principle to deduce this version of the assertion. Well, the hard thing isn't that these are compact, the hard thing is that they generate. Absolutely, so this is like, so this is like saying, take a perfect complex on LocSys_{G∨}, tensor with O,

不过对，所以这又是……到目前为止我们大致讨论了 Bun_G 上的层里的两类对象，而这里说的是这两类合起来就足够了。而且这是……让我说，这是一个有点微妙的定理，比如它在很多方面其实更自然地对这个 Shv_Nilp 范畴证明，然后你用这种等价原理推出这个版本的断言。难点不是它们是紧的，难点是它们生成。完全正确，所以这就像是说，取 LocSys_{G∨} 上的一个完美复形，与 O 张量，

**[01:13:38–01:14:52]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

> That's like perfect complexes. Is it okay? And then this is like I's spec of perfect complexes. Okay, the singularities are concentrated at the boundary. So in my first talk, the way I defined IndCoh_Nilp was just to say apply I's spec to perfect complexes for all Levis. Yeah, yeah, okay, let me just finish the statement. So, just for context or whatever, so there's this kind of maybe general subtle notion due to Arinkin and Gaitsgory of coherent singular support, very lovely theory, lots of amazing ideas there, but one of the real upshots, one of the main theorems from their first paper about this stuff is that, like, I mean it's a very geometric theorem, but what it says in this example is that

这就像是完美复形。可以吗？然后这就像是 I's spec 作用于完美复形。好，奇点集中在边界上。所以在我第一次讲座里，我定义 IndCoh_Nilp 的方式就是：对所有 Levi 子群，把 I's spec 作用到完美复形上。对，对，好，让我把这个陈述讲完。所以，就算是背景什么的，有这样一个也许很一般的、微妙的、属于 Arinkin 和 Gaitsgory 的概念：凝聚奇异支撑，非常漂亮的理论，里面有很多了不起的想法，但其中一个真正的收获、他们关于这套东西的第一篇文章的主要定理之一是：我的意思是，这是一个非常几何的定理，但在这个例子里它说的是

**[01:14:52–01:16:39]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

> IndCoh_Nilp is compactly generated by I-spec of perfect complexes. Sort of the idea is that, yeah. If you have like a nilpotent endomorphism that sort of always gives a flag. Exactly. Yep. Yeah. I wanted to ask, what is the basic element in a loop? Give the reason. Okay, I mean, it's a digression. So for me, like, there's this Hitchin fibration, yeah, and so generically over the Hitchin base, Okay, there's the Hitchin fibration, and it has a section, and sort of the structure sheaf of that section is what corresponds to this Poincaré sheaf. At least generically, the fibres are like abelian varieties, and sort of translations by those abelian varieties, and then this Poincaré sheaf corresponds to sort of like the unit section of those abelian varieties, and these Hecke operators correspond to translations along the abelian variety using the group structure, and so...

IndCoh_Nilp 由 I's spec 作用到完美复形上紧生成。大致想法是，对。如果你有一个幂零自同态，它总会给出一个旗。正是。对。对。我想问，圈里的基本元素是什么？给个理由。好，我是说，跑题了。所以对我来说，有这个 Hitchin 纤维化，对，那么在 Hitchin 底空间的一般位置上，好，有 Hitchin 纤维化，它有一个截面，而这个截面的结构层对应的就是那个 Poincaré 层。至少一般地，纤维是阿贝尔簇，以及由这些阿贝尔簇给出的平移，然后这个 Poincaré 层对应这些阿贝尔簇的单位截面，而这些 Hecke 算子对应于沿着阿贝尔簇用群结构做的平移，所以……

**[01:16:39–01:17:12]** p18 · §5.2 · `rem:proof` · 注

> on the fiber. And so this is sort of roughly saying that, you know, you get everything just by starting with delta at one and then translating using convolutions on a group and completely ignores the Eisenstein part of it. But that's because, I don't know, we were working away from the bad locus, but also, I don't... So you mean that's how I should think about this result rather? This kind of picture doesn't have a version?

在纤维上。所以这大致是说，你知道，你从 1 处的 delta 出发，然后用群上的卷积做平移，就得到一切，而完全忽略了它的 Eisenstein 部分。但那是因为，我不知道，我们是在远离坏位置的地方做的，而且我也不……所以你的意思是，我该这样理解这个结果？这种图像没有一个对应版本吗？

**[01:17:12–01:18:06]** p18 · §5.2 · `rem:proof` · 注

> I don't know exactly what category to take. On the level of functions, there isn't a lot of statement. Okay, so for GLN, there's a corresponding statement, which is that if you have a cuspidal automorphic form, then it has some non-zero Whittaker coefficients. Oh, okay. So that's what the corresponding statement is. That statement is false for general reductive groups, but in the geometric setting it still holds. But you can say that any generic L-packet, as its conjunction, contains a generic representation. And any classical L-packet, I assume, should be generic, right?

我不知道该取哪个范畴。在函数层面，其实没有太多陈述。好，所以对 GLN，有一个对应的陈述：如果你有一个尖点自守形式，那么它有一些非零的 Whittaker 系数。哦，好。所以对应的陈述就是这个。那个陈述对一般的约化群是错的，但在几何情形里它仍然成立。但你可以说任何泛 L-包，就整体而言，都含有一个泛表示。而任何经典的 L-包，我猜，都应该是泛的，对吧？

**[01:18:06–01:18:35]** p18 · §5.2 · `rem:proof` · 注

> Yes. So, in other words, this one series is all the particular things, all the particular parabolic inductions, and all that remains, as always, is the Eisenstein series and the residuals. Is it a classical interpretation of this theorem? That is a good classical interpretation of the theorem, and you can sort of imagine... Yeah, and I guess part of that interpretation is that what we say is that in geometric Langlands there are no L-packets, so...

是的。所以换句话说，这一个级数就是所有那些具体的东西，所有具体的抛物诱导，而剩下的，一如既往，就是 Eisenstein 级数和残项。这是这个定理的经典解释吗？这是这个定理的一个很好的经典解释，你可以想象……对，而且我猜这个解释的一部分是：我们说在几何 Langlands 中没有 L-包，所以……

**[01:18:35–01:20:12]** p18 · §5.2 · `rem:proof` · 注

> That's one of the mottos which is reflected here, so that extra bit of analysis. which means that this conjecture in general, one theorem out of the L-packets is generic in the Hopi-Satake. In some sense, the category of representations of the p-adic group affects something larger. And these let you move within the L-packet. And so this is kind of, you can also think of it as reflecting that idea that L-packets were really just a manifestation of a symmetry that we didn't know how to articulate before. Oh, I'm allowed to do this one. What was that?

这是这里体现出来的口号之一，所以那一点额外的分析。也就是说，这个猜想一般来讲，L-包中的一个定理在〔?〕-Satake 中是泛的。某种意义上，p 进群的表示范畴影响某个更大的东西。而这些让你能在 L-包内部移动。所以这也可以看作反映了那个想法：L-包其实只是一种对称性的表现，一种我们之前不知道怎么表述的对称性。哦，这个我可以做。你刚才说什么？

**[01:20:15–01:21:19]** p18 · §5.2 · `rem:proof` · 注

> Oh, it's exactly the same, just you put the nilp. But the proof is that basically, like, again, we did all of these things for like, let's see. So at least the way we did it, we really worked in this Shv_Nilp setting and used input from topology and also used input from Lie algebras, so like sort of de Rham theory. And so... I would say we sort of worked in this setting that touches both de Rham and Betti of Shv_Nilp, and then used this kind of equivalence principle I said yesterday to deduce theorems about arbitrary D-modules, but just as well about arbitrary Shv_Nilp. Did this paper of Nadler and, was it Taylor? Did they prove this directly in the Betti setting, or was that a different aspect of your work that they would prove? Different aspects.

哦，完全一样，只是你要把 nilp 放进去。但证明基本上是，再说一次，我们为……让我想想。至少我们做的方式，是真正在这个 Shv_Nilp 的设定里工作，用了来自拓扑的输入，也用了来自李代数的输入，也就是有点像 de Rham 理论。所以……我会说我们大致是在这个同时触及 Shv_Nilp 的 de Rham 和 Betti 的设定中工作，然后用我昨天说的那种等价原理，推出关于任意 D-模的定理，但同样也推出关于任意 Shv_Nilp 的定理。Nadler 和——是 Taylor 吗？——的那篇文章，是他们在 Betti 设定里直接证明了这个，还是那属于你们工作中他们会去证明的另一个方面？不同的方面。

**[01:21:19–01:22:22]** p18 · §5.2 · `rem:proof` · 注

> So I guess one of the features is that if you take this Whittaker coefficient functor from sheaves and nilp to vect, then there's kind of a few statements. So on this sheaves and nilp category, it's t-exact, and it commutes with Verdier duality, and moreover, if you start with a concrete perverse sheaf or something, Now you get like a vector space. It has some dimension. And that dimension turns out to be the order of the characteristic cycle at some point. And so we sort of gave a little bit ad hoc proof of that. And they gave a very nice geometric proof of it. So this is the idea that these Whittaker coefficients on Sheev's nilp are like a microsupport. And that was sort of essential.

所以我想其中一个特征是：如果你取这个从 Shv_Nilp 到 Vect 的 Whittaker 系数函子，那么有几点陈述。所以在这个 Shv_Nilp 范畴上，它是 t-正合的，并且它与 Verdier 对偶交换，而且，如果你从一个具体的反常层之类的东西出发，现在你得到一个向量空间。它有一个维数。而这个维数恰好是特征圈在某一点处的阶。我们当时给了它一个有点临时凑合的证明。而他们给了它一个非常好的几何证明。所以这就是这个想法：Shv_Nilp 上的这些 Whittaker 系数就像微支撑。而这一点大致是本质的。


## §5.1 Whittaker 系数

**[01:22:22–01:22:54]** p16 · §5.1 · `def:whittaker0` · 注

> to this argument because, you know, this gives you kind of a different way of thinking. Like, the hard part here is, like, suppose you have, like, a cuspidal sheaf, then you want to show that it has some non-zero Whittaker coefficients, and this really translates that into a problem in geometry. So it's like, you need to say that up to dealing with Hecke functors, you can make a certain character, like, the characteristic cycle at some point non-zero, essentially. And that was what the rest of the argument was about, if that makes sense.

对这个论证而言，因为，你知道，这给你一种不同的思考方式。比如这里的困难部分是：假设你有一个尖点层，然后你想证明它有一些非零的 Whittaker 系数，而这真正把它转化成一个几何问题。所以这就像是，你需要说：除开处理 Hecke 函子之外，你基本上可以让某个特征标，也就是特征圈在某一点处，非零。而这就是论证剩下部分所做的事，如果这说得通的话。

**[01:22:55–01:23:35]** p16 · §5.1 · `def:whittaker0` · 注

> Yeah, but Jeremy Taylor has some improvements to this now also that work. Like the part where we did the algebras, I think he can do with modular coefficients now and things like that. So they've been a nice development since then. Yeah. Okay, so these are kind of the generators. And then our goal is to understand what happens to these generators. So let me give a...

对，不过 Jeremy Taylor 现在对这套东西也有一些改进，而且能行得通。比如我们做代数的那个部分，我想他现在用模系数也能做了，诸如此类。所以从那以后这是个不错的发展。对。好，那么这些大致就是生成元。接着我们的目标是理解这些生成元会变成什么。那么我先给一个……


## §5.2 范畴化的几何 Langlands 等价

**[01:23:35–01:24:42]** p18 · §5.2 · `thm:categorical-ultimate` · 定义

> A quick definition. So I'm going to call it AG. So it's a certain quasi-coherent sheaf in LocSys_{G∨}. And this is, by definition, LG of this Poincaré sheaf, or LG course. And this is an important object in the theory, so let me sort of unwind this. So I can think about this QCoh of locus G check, again, this acting, and this category of D modules on G. Well, I guess now I'm in the DRAM setting. And if you think what this A, so in particular, that implies that D modules on Bun_G is actually enriched over QCoh of locus G check. So whenever you have a monoidal category and a module category,

一个简短的定义。我把它记作 AG。它是 LocSys_{G∨} 中某个拟凝聚层。按定义，它就是 Poincaré 层的 LG，或者说，LG，当然。这是理论中一个重要的对象，所以我把它稍微展开一下。那么我可以考虑 LocSys_{G∨} 的 QCoh，还是这个作用，以及 G 上 D-模的这个范畴。嗯，我想我现在是在 de Rham 的情形里。如果你想想这个 A 是什么，那么特别地，这意味着 Bun_G 上的 D-模其实是富化在 LocSys_{G∨} 的 QCoh 上的。所以每当你有一个幺半范畴和一个模范畴，

**[01:24:42–01:26:16]** p18 · §5.2 · `thm:categorical-ultimate` · 定义

> assuming certain, you know, representability that's always true by adjoint functor theorem here, this category becomes enriched over this category. And so I can form the internal endomorphisms, well, basically this LG course was more or less designed to be the sort of internal endomorphisms from the Poincaré sheaf. And so what that tells you is that this AG is the kind of internal endomorphisms of this Poincaré sheaf. And so what we see, first of all, is that this AG is really an associative algebra in this symmetric monoidal category. It receives a map from epsilon, from oloxys, let's go with eta.

在假设某种——你知道的——可表性的情况下，这里由伴随函子定理总是成立，这个范畴就富化在这个范畴之上。于是我可以取内自同态；嗯，基本上这个 LG 多多少少就是被设计成 Poincaré 层的内自同态的。所以这告诉你的是，这个 AG 就是 Poincaré 层的某种内自同态。于是我们首先看到的是，这个 AG 确实是这个对称幺半范畴中的一个结合代数。它收到一个从 ε 出发的映射，从 O_{LocSys_{G∨}} 出发的，那我们用 η 吧。

**[01:26:16–01:27:41]** p18 · §5.2 · `thm:categorical-ultimate` · 定义

> to this AG. So this is the unit map for the algebra structure. And if I want to think concretely about what this AG is, so first, if I want to compute, let's say, the global sections of AG as a sheaf, so this is Ham from O-Loxus-G-Czech. into these internal endomorphisms of the Poincaré sheaf. And so what is that? That's just POM from, it's just endomorphisms of the Poincaré sheaf itself. Or if I wanted to compute maybe global sections of like, let's say one of those evaluation bundles, the kind of thing I might want to compute, oops,

到这个 AG。所以这是代数结构的单位映射。如果我想具体地看这个 AG 是什么，那么首先，如果我算，比如说，AG 作为层的整体截面，那么这就是从 O_{LocSys_{G∨}} 到 Poincaré 层的这些内自同态的 Hom。那这是什么？那不过是从……的 hom，它就是 Poincaré 层本身的自同态。或者如果我想算，比如说，那些求值丛里某一个的整体截面，那种我可能想算的东西，哎哟，

**[01:27:42–01:29:03]** p18 · §5.2 · `thm:categorical-ultimate` · 定义

> So sort of by that duality game, I'm led to consider objects like this, or again, maybe sort of integrals of objects like this. And this I can compute in more or less the same way. So this is going to be, what do I want to say, like, hom from O into this EVX tensor with these internal endomorphisms, and then that's just Ham from the Poincaré sheaf into this like TVX acting on the Poincaré sheaf itself. Sorry Sam, I'm I guess a bit confused. So this, any, so LG of Poinc shriek.

那么通过那套对偶的把戏，我被引导去考虑这样的对象，或者，仍然是这类对象的积分。而这个我可以用差不多一样的方法算出来。这将是，我想怎么说呢，比如从 O 到这个 EV_X 张上这些内自同态的 hom，然后那不过是从 Poincaré 层到 TV_X 作用在 Poincaré 层本身所得之物的 hom。抱歉 Sam，我想我有点糊涂了。所以这个，嗯，所以带 shriek 的 Poincaré 层的 LG。

**[01:29:03–01:29:33]** p18 · §5.2 · `thm:LG` · 定理

> It's supposed to be LG, not coarse, it's supposed to be the structure sheaf, right? Yeah. Okay, so then this is something that maps to this weight. So I feel like this unit map should be pretty close to an isomorphism. Yeah, okay. Expect Ada is an isomorphism. Yep. Yeah. Okay, so I want to say the main work is to show that Ada is an isomorphism. Yeah, maybe it buried the lead. That's right.

它应该是 LG，不是『粗糙』的那个，应该是结构层，对吧？对。好，那么这就是映射到这个权上的东西。所以我觉得这个单位映射应该相当接近同构。对，好。期待 Ada 是同构。对。对。好，那么我想说，主要工作就是证明 Ada 是同构。对，也许我把重点埋得太深了。没错。

**[01:29:33–01:30:24]** p18 · §5.2 · `thm:LG` · 定理

> but yeah so you're saying always it's a really important algebra object yeah it's funny not to say this this is the main work you have to do let's compute this and i'm trying to say like what like what kinds of things are you um uh trying to do when like what data is is here in this ag, if you want to unwind it, yeah? Like, so, just to give a sense for it, trying to say, like, what is this object concretely? It's sort of something that, like, okay, I should think about by this duality game, where I tensor by sheaves, and then...

不过，对，所以你是说它始终是个非常重要的代数对象。对，挺有意思的，别说这个——这才是你得做的主要工作——我们来算这个；我想说的是，比如你在试图做哪一类事情，比如这个 AG 里到底有什么数据，如果你想把它展开的话，对吧？那么，只是为了给个感觉，我是想说，这个对象具体是什么？它大致是那种，好吧，我应该用这套对偶把戏去想的东西，就是我用层去张它，然后……


## §5.1 Whittaker 系数

**[01:30:26–01:30:57]** p16 · §5.1 · `thm:casselman-shalika` · 注

> and then take global sections. That's what determines a sheaf on quasi-coloxis and I'm saying what that really does is compute Whittaker coefficients of Hecke operators applied to the Poincaré sheaf. Some people know there's this Casselman–Shalika formula that tells you pretty explicitly what this object is. It's some other kind of Poincaré sheaf but actually what you see on the spectral side is a little inexplicit here and what you see on the geometric side is also pretty inexplicit.

然后取整体截面。这决定了 quasi-co 上的一个层；我想说的是，它真正做的事情是计算 Hecke 算子作用在 Poincaré 层上所得的 Whittaker 系数。有些人知道有个 Casselman–Shalika 公式，相当明确地告诉你这个对象是什么。它是另一种 Poincaré 层，但其实你在谱侧看到的东西在这里有点不明确，在几何侧看到的也相当不明确。


## §5.2 范畴化的几何 Langlands 等价

**[01:30:57–01:33:06]** p18 · §5.2 · `rem:proof` · 注

> And so it's not a priori super easy to compare the two things. Yeah, and so I want to indicate the following claim. So suppose you know that eta is an isomorphism. So then the geometric Langlands conjecture follows. Okay, so this uses some ingredients we didn't give yet, but maybe I'll still just try to indicate. So let's take this category of d-modules on Bun_G, and then I'm going to write temp here, and this is going to be the category of d-modules on Bun_G, modulo

所以先验地比较这两样东西并不是特别容易。对，于是我想指出下面这个断言。假设你知道 eta 是同构，那么几何 Langlands 猜想就随之成立。好，这用到了我们还没讲的一些配料，不过也许我还是先试着说明一下。那么我们取 Bun_G 上 D-模的这个范畴，然后我在这里写下 temp，这就是 Bun_G 上 D-模的范畴，模去

**[01:33:06–01:34:35]** p18 · §5.2 · `thm:categorical-ultimate` · 注

> the kernel of LG course. And the sort of more refined version of our theorem says that this category has a local description in terms of the sort of Hecke action on a dimaran Bun_G. or this is now the derived Hecke category and this is for any choice of point so you just so a priori this is some huge very subtle business about like global Whittaker coefficients of some automorphic sheaves but I'm saying actually you can just choose a point consider the Hecke action based at that point do some homological algebra considerations and that's going to

LG_coarse 的核。而我们的定理有个更精细的版本，说的是这个范畴有一个局部描述，用作用在 Bun_G〔?〕上的那种 Hecke 作用来写——也就是现在的导出 Hecke 范畴——而且对任意选择的点都成立。所以先验地看，这是关于某些自守层的整体 Whittaker 系数的、庞大而非常微妙的事情；但我要说的是，其实你只要选一个点，考虑以该点为基础的 Hecke 作用，做些同调代数的考量，那就会

**[01:34:35–01:35:44]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

> that's going to tell you exactly which sheaves were in the kernel of this functor and and moreover let me just say there's sort of a lot that's known about dealing with this spherical Hecke category and so this kind of makes checking properties about things in this It makes this kernel feel much more explicit. It gives you a number of tools for proving things about it. For example, that's where this theorem comes from. You check that this sort of local condition is incompatible with being cuspidal. Just one point. You choose any point at all. Yeah, it's a purely local property. Yes. Yep. Yeah, so again, maybe...

那就会确切告诉你哪些层在这个函子的核里。而且，让我说一句，关于怎么处理这个球 Hecke 范畴，已知的东西相当多；所以这就让检查其中对象的性质……这让这个核感觉明确多了。它给了你一堆工具去证明关于它的事情。比如，那个定理就是从这儿来的：你验证这种局部条件与「是尖点的」不相容。只要一个点。你随便选哪一个点都行。对，它是纯粹的局部性质。对。对。对，那么再一次，也许……

**[01:35:45–01:37:19]** p18 · §5.2 · `thm:categorical-ultimate` · 注

> not a priori obvious from the definition but it's a it's a quotient but the quotient has a left adjoint just fully faithful exactly yep yep and so then using this local description plus properties of what's called miraculous duality this is something which is due to to Drinfeld and Gaitsgory. You prove the following. With these D modules on Bun_G, and then I take the compact ones, and then I embed this into D modules on Bun_G, and then project onto this tempered category, prove that this is fully faithful. Yeah, maybe also for your question, it's worth saying that the...

这从定义上看不是先验显然的，因为它是……它是一个商，但这个商有左伴随，恰好是全忠实的。对，对。所以接下来，用这个局部描述，再加上所谓「奇迹对偶」的性质——这是 Drinfeld 和 Gaitsgory 的——你证明下面这件事。有 Bun_G 上这些 D-模，然后我取紧的那些，把这个嵌入到 Bun_G 上的 D-模里，再投影到这个缓增范畴上，证明这是全忠实的。对，也许针对你的问题，还值得一提的是……

**[01:37:19–01:37:54]** p18 · §5.2 · `thm:action-factors` · 构造

> If I think of this as a subcategory, then the Poincaré sheaf is in there. The Poincaré sheaf is tempered. Just not a surprise. But again, it follows from this. Basically, I want to say this definition is like the worst possible definition for checking anything, and the explicit description is the good one, and what the theorem should really be thought of as saying is you define this locally, and then we say that it has this description, that it corresponds to this global Whittaker coefficients thing.

如果把它想成一个子范畴，那么 Poincaré 层就在里面。Poincaré 层是缓增的。这并不奇怪。但再一次，它是从这儿推出来的。基本上我想说，这个定义大概是用来检查任何事情时最糟糕的定义，而那个显式描述才是好用的那个；而这个定理真正应该被理解成说的是：你局部地定义它，然后我们说它有这个描述，它对应这个整体 Whittaker 系数的东西。

**[01:37:56–01:39:35]** p18 · §5.2 · `thm:LG` · 注

> Yeah, but if you think of it as a subcategory, it's exactly the subcategory you get from these kinds of objects. So that's maybe the, again, another equivalent picture. Nope. Okay, so then you get the following picture. So there's this sort of category of sheaves on Van G that's tempered. This has some version of this LG sort of tempered, so this, like, This functor, well, is rigged. This goes to QCoh of locus G check. This is my coarse functor. So I have this functor from here to here. And what do I want to say? So this LG temp has left adjoint, which is sort of, again, acting on this

对，但如果你把它想成一个子范畴，它恰好就是从这类对象得到的子范畴。所以那也许又是另一幅等价的图景。不是。好，那么你就得到下面这幅图景。有 Bun_G 上层的这个缓增范畴。它带有 LG 的某个缓增版本，所以这……这个函子，嗯，是 rigged 的〔?〕。它打到 LocSys_{G∨} 的 QCoh。这是我的粗函子。所以我有一个从这里到这里的函子。我想说什么呢？这个 LG_temp 有左伴随，大致还是作用在这个

**[01:39:40–01:40:44]** p18 · §5.2 · `thm:LG` · 构造

> acting on this Poincaré sheaf again, which, yeah, I should emphasise, is, like, the reason this works is because the Poincaré sheaf is tempered, if I think of this as a subcategory. And, and also this LGTemp is a conservative by the, so it sends, the only objects it sends to zero are zero. And so this is by FR result. And so the op shot is that this category of tempered D modules, the sort of job of this AG was that this is equivalent to these AG modules inside of QCoh of OXSG check. So this is what Barbeck gives you.

再次作用在这个 Poincaré 层上——对，我应该强调，这件事之所以成立，是因为 Poincaré 层是缓增的，如果把它想成一个子范畴的话。而且这个 LG_temp 还是保守的，也就是说，它送到零的对象只有零。这是由 FR 的结果得到的。于是结论是：这个缓增 D-模的范畴——这个 AG 的任务就是证明它等价于 QCoh(LocSys_{G∨}) 里的这些 AG 模。这就是 Beraldo 给你的东西。

**[01:40:44–01:42:17]** p18 · §5.2 · `thm:LG` · 注

> simplified version of bar back in the setting tells you this exact theorem and so that implies that if eta is an equivalence then that implies that LG temp is an equivalence and so then you get the following picture so you take this B modules on Bun_G which is compact this now embeds into this wait did I say this? yeah This embeds into this category of demodules on Bun_G, tempered. This is now equivalent to QCoh of LocSys G∨. And so we end up with an embedding here. And you can ask, what's the essential image? And the essential image, basically by design, is LG, well, take a little more space. So in fact, we already,

Beraldo 的简化版本，在这个情形里，告诉我们的正是这个定理。于是那蕴含：如果 eta 是等价，那么 LG_temp 就是等价。于是你得到下面这幅图景：你取 Bun_G 上 D-模的这个紧子范畴，现在它嵌入到——等等，我讲过这个吗？对——它嵌入到 Bun_G 上 D-模的缓增范畴。这个现在等价于 QCoh(LocSys_{G∨})。于是我们得到一个嵌入。你可以问，它的本质像是什么？而本质像，基本上按设计，就是 LG，嗯，多占一点地方。所以事实上，我们已经……

**[01:42:17–01:43:33]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

> kind of no, so it's, let me say, Karubi-generated, don't even really need to say Karubi here, it's fully faithful, or generated, so it's just basically Karubi-generated by the following objects, so there's this LG course of these objects, Poincaré sheaf, and so this is the same as this spectral localisation of V, tensor with O, because I'm assuming that AG is equal to O. Let me put it as AG, and then this is loke spec of V. So in other words, these are objects which are just sort of in perf of loke cis G check. It's exactly the class of objects I get in this way. And then I have these Eisenstein series.

差不多不是，所以它是，嗯，让我说，Karoubi 生成的——其实这里都不必说 Karoubi——它是全忠实的，或者说生成的，所以基本上就是由下面这些对象 Karoubi 生成：有这些对象的 LG_coarse，Poincaré 层，它等同于 V 的谱局部化张上 O，因为我假设 AG 等于 O。让我写成 AG，那么它就是 V 的 LocSys。换句话说，这些就是那种落在 Perf(LocSys_{G∨}) 里的对象。它恰好是我用这种方式得到的对象类。然后我还有这些 Eisenstein 级数。

**[01:43:33–01:44:52]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

> of compacts, and I apply this functor here, but I said that this is some kind of spectral Eisenstein series of compacts, well, LG for M, nah, LM, of these compacts, and so, well, this is just sort of I-spec of this Coh_Nilp of Luxus M∨. And so all of these together imply that the image is exactly this Coh_Nilp. And so kind of, so one way you can imagine this story is that I would say like, I think historically what happened is that Valenson and Drinfeld said that D modules on Bun_G should be pretty close to quasi-coherent sheaves on LocSys_{G∨}. They understood that it was true for a torus, and I think that they

这些紧对象上的，然后我在这里作用这个函子，但我说过这是紧对象的某种谱 Eisenstein 级数，嗯，M 的 LG——不对，L_M——这些紧对象的；那么这就只是 LocSys_{M∨} 的这个 Coh_Nilp 的 IndCoh〔?〕。所以所有这些合起来蕴含：像恰好就是这个 Coh_Nilp。于是，想象这段故事的一种方式是——我想说，按历史，实际发生的是，Vilonen 和 Drinfeld 说 Bun_G 上的 D-模应该相当接近 LocSys_{G∨} 上的拟凝聚层。他们明白对环面这是对的，而且我想他们

**[01:44:52–01:45:45]** p18 · §5.2 · `rem:cohnilp` · 注

> Understood at some point that if you try to start thinking about natural compatibilities of this diagram, it starts looking a little bit weird away from irreducible local systems. And then Arinkin and Gaitsgory explained that you can make this, you can replace this QCoh(LocSys) G∨ by this bigger category, IndCoh_Nilp. I guess I want to say that you could have also imagined an alternative history where instead they said that you should, well, they kind of did say this also, but that you could shrink the category on the left to these tempered objects and then say that that's equivalent on the nose to QCoh of locus Sg check. That's tempered geometric Langlands. And the tempered geometric Langlands, there's sort of, at least like in order to prove it, you don't need to say any words about Eisenstein series.

在某个时候明白了：如果你开始考虑这幅图的自然相容性，那么在远离不可约局部系统的地方，它就开始显得有点怪。然后 Arinkin 和 Gaitsgory 解释说，你可以……你可以把 QCoh(LocSys_{G∨}) 换成这个更大的范畴 IndCoh_Nilp。我想说的是，你本来也可以想象另一种历史：他们不说这个，而是说——嗯，他们其实也多少说了——你可以把左边的范畴缩小到这些缓增对象，然后说它恰好等价于 LocSys_{G∨} 的 QCoh。那就是缓增几何 Langlands。而缓增几何 Langlands，至少为了证明它，你不需要对 Eisenstein 级数说任何话。

**[01:45:45–01:47:08]** p18 · §5.2 · `rem:cohnilp` · 注

> But then the kind of first hour of the talk about Eisenstein series was explaining that you can reconstruct the thing we call the geometric Langlands conjecture from the tempered version plus compatibility with Eisenstein series. Okay, so I wanted to explain that stuff. Questions? Yeah. It's not visible in what I've told you today. I think if I had 20 minutes, I would be able to explain that, but maybe I'll put it off until Monday. I want to explain the miracles of the de Rham situation. But so far, this outline...

但前面讲 Eisenstein 级数的那头一个小时，是在解释你可以从缓增版本加上与 Eisenstein 级数的相容性，重构我们所谓的几何 Langlands 猜想。好，所以我想解释那些东西。有问题吗？对。从我今天讲的这些里看不出来。我想如果我有 20 分钟，我就能解释它，不过也许我把它推到周一。我想解释 de Rham 情形的奇迹。但到目前为止，这个纲要……

**[01:47:08–01:48:15]** p18 · §5.2 · `rem:proof` · 注

> You can take it to the bank or whatever. Anytime you want to prove geometric Langlands, like, this is, in any given form, I kind of claim that this is more or less what the sort of problem is, is that the most important thing is to prove that this O is equal to this AG. That's the main content of the equivalence, and then, you know, there's compatibilities with various operations you might do which are sort of additional wrinkles you can put on it but you should think of that as like as the content and yeah I guess I want to okay maybe let me make one comment about that so I was saying like in order to probe this AG again the content is computing these sorts of endomorphisms right

你可以把这当作可靠的结论之类的。任何时候你想证明几何 Langlands，无论哪种形式，我大致断言问题差不多就是这个：最重要的事情是证明这个 O 等于这个 AG。那是等价的主要内容；然后，你知道，还有与你可能做的各种运算的相容性，那些是你可以给它加的额外皱褶，但你应该把那个当成内容。对，我想……好，也许让我对此作一个评论。我前面说，为了探测这个 AG，内容就是计算这类自同态，对吧。

**[01:48:15–01:49:42]** p18 · §5.2 · `thm:LG` · 注

> Okay, I'll leverage that into a discussion which will be useful for later. Yeah, sorry, I'm just thinking what I want to say. So let me do a kind of sample calculation. So what I want to claim, and this is going to be really in the DRAM setting, and then we'll discuss that. is that the global sections of this AG are just scalars. So for me, global sections is always R-gamma. And let me say that this is if the genus of the curve is at least 2 and the group G is adjoint. It simplifies. You can do the calculation in the non-adjoint case also, but yeah.

好，我要利用这一点引出一段对后面有用的讨论。对，抱歉，我正在想我要说什么。那么让我做一个示范性的计算。我想断言的是——这真的要在 de Rham 情形里——然后我们再讨论它——就是这个 AG 的整体截面只是标量。对我来说，整体截面永远是 RΓ。让我声明：这是在曲线亏格至少为 2、群 G 是伴随群的时候。这样会简化。非伴随的情形你也可以做这个计算，不过，对。

**[01:49:44–01:50:59]** p18 · §5.2 · `rem:proof` · 注

> And so this is saying something about like, yeah, probing this AG. So, OK, I guess I want to make a, yeah. So here's the, so here's basically what happens. So let me give the outline. So, OK, so this group T acts on this Bun_N^Ω. That was just built into the. The definition, so any twisted version of Bun_N carries an action of t. And this Poincaré sheaf actually has a description, which follows from some standard properties of exponential sheaves, related to a formula I wrote yesterday, this Kirillov model.

所以这说的正是关于……对，探测这个 AG 的事情。好，我想……对。那么这就是，基本上会发生的事情。让我给出纲要。好，群 T 作用在这个 Bun_N^Ω 上。那只是内置在……在定义里的，所以 Bun_N 的任何扭曲版本都带有 T 的作用。而这个 Poincaré 层其实有一个描述，它来自指数层的一些标准性质，和我昨天写的一个公式有关，就是那个 Kirillov 模型。


## §5.1 Whittaker 系数

**[01:50:59–01:51:52]** p16 · §5.1 · `def:whittaker0` · 构造

> So, let me say this, um, this Bun_N^Ω with the circle on top is the locus where the character is non-zero. So, remember, I have this character psi, which maps down to A1, and I just take the locus where it's non-zero. And then the statement is that this Poincaré sheaf is actually always equal to the following thing. So it's J1 lower shriek of the constant, chief, oops, J1 lower star of the constant chief, followed by J2 lower shriek. This is just a, so if you think what's happening, you should take

那么，让我说，嗯，这个头顶带圈的 Bun_N^Ω 就是特征非零的那个轨迹。记住，我有这个特征 psi，它打到 A1，我就取它非零的轨迹。然后陈述是：这个 Poincaré 层其实总等于下面这个东西。它是常层的 j_1 下叹号——哎，不对，是常层的 j_1 下星号，后面接 j_2 下叹号。这只是一个……所以如果你想想发生了什么，你应该取

**[01:51:53–01:52:24]** p16 · §5.1 · `def:whittaker0` · 构造

> The exponential sheaf here, and then you sort of first shriek push it forward down to this space, and then shriek push it forward down to this space, and I'm saying when you do that shriek push forward, you're averaging with respect to the torus here, but what you'll end up with is actually the star extension of the constant sheaf. Yep, yeah, and it's just as true in the Betti setting.

这里的指数层，然后你先用下叹号前推到这个空间，再用下叹号前推到那个空间；我说的是，当你做那个下叹号前推时，你是在对这里的环面取平均，但你最终得到的其实是常层的星号延拓。对，对，而且这在 Betti 情形里同样成立。

**[01:52:30–01:54:03]** p16 · §5.1 · `def:whittaker0` · 构造

> Yeah, I mean, this is kind of the definition. I mean, this would almost be the definition. If the group is not adjoint, then you also see some other local systems with finite order monodromy. OK, so now when the genus is at least 2, this Bun_N^Ω mod t, well, it's contained inside of Bun_B with some sort of fixed degree. I guess the degree is what? ρ∨ times 2G minus 2, which is contained inside of Bun_G. And this turns out to be actually a locally closed embedding. So it's a harder-to-understand strata. No, when, okay, so this is kind of closed.

对，我的意思是，这差不多就是定义。我是说，这几乎可以是定义。如果群不是伴随的，那你还会看到一些别的、具有有限阶单值性的局部系统。好，那么现在当亏格至少为 2 时，这个 Bun_N^Ω mod T，嗯，它包含在某个固定次数的 Bun_B 里。我猜次数是多少？ρ∨ 乘以 2g 减 2，然后它又包含在 Bun_G 里。而结果这其实是一个局部闭嵌入。所以它是更难理解的 strata。不是，当……好，所以这差不多是闭的。

**[01:54:03–01:55:15]** p16 · §5.1 · `def:whittaker0` · 注

> So the way this is working is like this maps down to point mod t, which embeds into Bun_T, and this is closed, and there's a point here, and this Bun_N^Ω goes here. This is kind of why t acts in some senses because of this square. B is n, t is semi-direct product n. Yeah, so this part is just a closed embedding, and so When I need to compute the endomorphisms of this Poincaré sheaf, so that's going to imply that the endomorphisms of this Poincaré sheaf are just the endomorphisms kind of of the first step, the J1 lower star of the constant sheaf, which itself, that was an open embedding, so this is just endomorphisms of the constant sheaf on this Bun_N^Ω mod T. Oh, I think...

这幅图就是这样运作的：它打到 pt/T，而 pt/T 嵌入 Bun_T，这是闭的；这里有一个点，而这个 Bun_N^Ω 打到这里。这差不多就是 T 在某种意义下起作用的原因，因为这幅方形：B 是 N 与 T 的半直积。对，所以这一部分只是一个闭嵌入。于是，当我需要计算这个 Poincaré 层的自同态时，那将蕴含这个 Poincaré 层的自同态就只是第一步的自同态，也就是常层的 j_1 下星号；而它本身——那是一个开嵌入——所以这就只是这个 Bun_N^Ω mod T 上常层的自同态。哦，我想……

**[01:55:15–01:56:46]** p16 · §5.1 · `def:whittaker0` · 构造

> closed, but of course it's locally closed. No. Sorry, that step is closed. That's locally closed. Phew. OK, so now let's unwind what this is. So I guess let me do an example for a second. So suppose that my group is PGL2. So then this bun and omega I explained was kind of R-gamma of x with coefficients in omega with a shift by 1. And so this is some A1. So that's sort of my H1 omega times some unipotent gerb, so some copy of BGA. And then inside of here, I have my product of BGAs.

闭的，但当然它是局部闭的。不是。抱歉，那一步是闭的。那个是局部闭的。呼。好，那么现在让我们展开这是什么。我想先做一会儿例子。假设我的群是 PGL_2。那么这个 Bun_N^Ω，我解释过，大致是 X 上系数在 Ω 里的 RΓ，再作一个平移 1。所以这是某个 A1。也就是我的 H^1(Ω) 乘上某个单幂 gerbe，也就是某个 BGA 的拷贝。然后在这里面，我有我的 BGA 的乘积。

**[01:56:50–01:58:00]** p16 · §5.1 · `def:whittaker0` · 例

> Inside of here, so that's coming from the H0 of the curve, but it doesn't affect the endomorphisms of sheaves in any way. It doesn't affect the sort of topology. So this Bun_N^Ω with the circle, so I'll just kind of contract that gerb and just imagine I was working with this space instead. Now this Bun_N^Ω circ, this corresponds exactly to A1 minus 0, and my torus X, so this is just a copy of GM, in this case, and this acts simply transitively. In general, up to BGAs, the way this bun-n omega is going to look is that it's just a product of copies of H1 of the curve, product of copies of

在这里面，那来自曲线的 H^0，但它以任何方式都不影响层的自同态。它不影响拓扑之类的东西。所以这个头顶带圈的 Bun_N^Ω，我就把这个 gerbe 缩掉，就想象我改在这个空间上工作。现在这个 Bun_N^{Ω,∘} 恰好对应 A1 减去 0，而我的环面 T——所以在这个情形里它就是一个 G_m 的拷贝——它单可迁地作用。一般地，在差一个 BGA 的意义下，这个 Bun_N^Ω 的样子就是：它只是曲线 H^1 的一些拷贝的乘积、是一些拷贝的乘积……

**[01:58:02–01:59:25]** p16 · §5.1 · `def:whittaker0` · 例

> product of copies of A1 up to BGAs. Oops, that's what I wrote. So this is just product over the nodes of the Dynkin diagram. Oh, god, I made a mistake here. Did I? Sorry. Sorry, I should have said, this is actually the locus where each of the psi i's are non-zero. And so now this Bun_N^Ω, it corresponds just to the product of copies of A1 minus 0, and again, it's exactly the same picture. There's this torus which acts simply transitively here.

……A1 的一些拷贝的乘积，在差一个 BGA 的意义下。哎，那就是我写下的。所以这只是对 Dynkin 图的节点取乘积。哦天，我这里犯了个错误。我犯了吗？抱歉。抱歉，我本该说，这其实是每个 psi_i 都非零的那个轨迹。于是现在这个 Bun_N^Ω 就对应 A1 减去 0 的一些拷贝的乘积，再一次，是完全同一幅图景。有这个环面在这里单可迁地作用。

**[01:59:28–01:59:55]** p16 · §5.1 · `def:whittaker0` · 构造

> And so what I see is that when I compute the endomorphisms of this Poincaré sheaf, I just actually get scalars. That was it. It was like the cohomology of a point is all that entered in. And so you can just do this calculation. Of course, you can see I'm using many special features. I'm using that the group is adjoint, which is not a serious point here. I'm using that the genus is at least two, which is, I would say, a serious point here.

于是我看到的景象是：当我计算这个 Poincaré 层的自同态时，我其实只得到标量。就是这样。进到里面的差不多只是一个点的上同调。所以你就能做这个计算。当然，你能看出我用到了许多特殊性质。我用到了群是伴随的，这一点在这里并不严重。我用到了亏格至少为二，这一点我应该说相当严重。

**[01:59:55–02:01:07]** p16 · §5.1 · `def:whittaker0` · 注

> For example, it's not true in low genus. And, um, uh, but you know, it's like, okay, that's exactly the point I want to make. I didn't use that I was in the de Rham setting, but this calculation is irrelevant in the Betti setting, because what you needed to compute was actually, like, really this AG is going to be this Poincaré sheaf_Nilp. And so that object, what I would expect, so, um, uh, so like, at least, um, a posteriori, After geometric Langlands, this corresponds to saying that, you know, like, well, it's again R-gamma of LocSys G∨, so this is some simply connected group, and the genus is still at least two, coefficients in O is just scalars. I'm saying that there are no non-constant functions on the moduli space of de Rham local systems.

比如，在低亏格时这不成立。而且，嗯，呃，但你知道，就是，好吧，那正是我想说明的点。我并没有用到我在 de Rham 情形，但这个计算在 Betti 情形里无关紧要，因为你真正需要算的其实是——这个 AG 将会是某个 Poincaré sheaf_Nilp。而那个对象，我预期，嗯，呃，至少，嗯，事后看，在几何 Langlands 之后，这对应说的是：你知道，它又是 LocSys_{G∨} 的 RΓ，这里群是某个单连通群，亏格仍然至少为二，系数在 O 里就只是标量。我是在说，de Rham 局部系统的模空间上没有非常值函数。


## §5.2 范畴化的几何 Langlands 等价

**[02:01:07–02:01:33]** p18 · §5.2 · `rem:proof` · 注

> And that's very, very special to the de Rham setting, because normally you just take a loop, take an element of the fundamental group, and you take traces and some representations, you get many, many functions. So the Betti moduli space is sort of, it's almost affine, it's affine moda reductive group. And so it has many, many, many functions. Well, I just told you a bunch of them.

而这非常非常特别地属于 de Rham 情形，因为通常你只要取一个环、取基本群里的一个元素，再取一些表示的迹，你就得到很多很多函数。所以 Betti 模空间大致是……它几乎是仿射的，它是仿射的再模掉一个约化群。于是它有很多很多很多函数。嗯，我刚才就告诉了你一堆。

**[02:01:33–02:02:47]** p18 · §5.2 · `rem:proof` · 注

> And so the simplicity of this calculation, it's sort of, it's really, really a genuine feature of the de Rham setting. And so for me, this is one of the places where the de Rham setting is really essential. It's kind of, it's like, in my mind, it's kind of like, trying to do Fourier inversion or something. So you kind of want to say that when you integrate all the characters, you get the Dirac delta at one. And this is like some very baby version of that kind of assertion. This is the baby version? Okay, in this setting, you need more complicated assertions, but yeah. Well, it's some... See, this AG, it's something like...

所以这个计算的简单性，它真的真的是 de Rham 情形的一个固有特征。对我来说，这是 de Rham 情形真正不可或缺的地方之一。它差不多——在我心里——差不多像在做 Fourier 反演之类的事。你大致想说，当你把所有特征积分起来，你会在一处得到 Dirac delta。而这差不多是那类断言的一个非常婴儿的版本。这是婴儿版本？好，在这个情形里，你需要更复杂的断言，不过，对。嗯，它是某种……你看，这个 AG，它有点像……

**[02:02:51–02:03:11]** p18 · §5.2 · `thm:LG` · 注

> It's some sheaf over this modulized space of local systems, and you're trying to probe its size, right? And so at every local system, it has some fiber, and that fiber is very hard to control. That fiber is sort of like the algebra that controls the Hecke-Eigen sheaves for the given local system. And so, like, what are you going to do with that?

它是局部系统的这个模空间上的某个层，而你在试图探测它的大小，对吧？于是在每个局部系统处，它有一个纤维，而这个纤维非常难以控制。那个纤维大致就是控制给定局部系统的 Hecke 特征层的那个代数。那么，你拿它怎么办呢？

**[02:03:11–02:04:35]** p18 · §5.2 · `thm:LG` · 题外

> There's nothing you can say about it, but I'm saying that there is something you can say, which is that if you sort of integrate over all of those fibers, then you just get a one-dimensional vector space. And so that's useful. It's so small, but yeah. And so it lets you kind of probe these multiplicity problems. Ultimately, this is responsible for the fact that the fiber at every point is non-zero, and also that the fiber at every point is one-dimensional, which is the thing you're trying to show. Well, one-dimensional implies non-zero, but that's for your question. It's kind of, yeah. So, we'll talk more about it next time. Oh, I went over. Sorry about that, but yeah, thank you. How to understand this tempered description, local description, why it doesn't depend on the point? Why doesn't it depend on the point?

对它你什么也说不了，但我说的是，有一件事你可以说：如果你对所有那些纤维做某种积分，你就得到一个一维向量空间。这很有用。它这么小，不过，对。于是它让你能够探测这些重数问题。最终，这要负责解释：每个点处的纤维非零，而且每个点处的纤维是一维的——而那正是你想证明的事情。嗯，一维蕴含非零，不过那是回答你的问题。差不多，对。所以我们下次再更多地谈它。哦，我超时了。抱歉，不过，对，谢谢。怎么理解这个缓增描述、这个局部描述，为什么它不依赖于点？为什么它不依赖于点？

**[02:04:36–02:05:17]** p18 · §5.2 · `thm:categorical-ultimate` · 注

> Okay, so you can... I mean, here for me is like the most intuitive explanation. So there's some Hecke functor you can define at the point that checks are you tempered at the point or not. So it's some Hecke functor, but it's in the derived... So the local condition is something like the action of derived Hecke category factors will quasi... Yes.

好，那么你可以……我是说，对我来说这里有一个最直观的解释。你可以在点处定义某个 Hecke 函子，它检查你在该点处是否缓增。所以它是某个 Hecke 函子，但它在导出……所以这个局部条件大致是说，导出 Hecke 范畴的作用分解过拟凝聚的……对。

**[02:05:17–02:06:11]** p18 · §5.2 · `thm:categorical-ultimate` · 注

> take the unit object project it down to quasi-co and then project it back or embed it back into IndCoh That'll map to the unit object, and then you take the kernel of that map, something like that. And so if that kernel acts by zero, then the other map was an isomorphism, and that's the same as the condition you said. So in other words, there's some stupid object you can write down in the derived Hecke category. I think it's... Okay, let's... Yeah. But it's something. It has some description. It doesn't matter what it is. It's some Hecke operator, some object of the derived Hecke category.

取单位对象，把它投影到拟凝聚里，再把它投影回来，或者嵌回到 IndCoh 里，那会打到单位对象；然后你取那个映射的核，大致就是这样。所以如果那个核作用为零，那么另一个映射就是同构，而这和你说的条件一样。换句话说，在导出 Hecke 范畴里有一个你写得下来的蠢对象。我觉得它是……好，我们……对。但它是某个东西。它有一些描述。它是什么无所谓。它是某个 Hecke 算子，导出 Hecke 范畴的某个对象。

**[02:06:11–02:06:42]** p18 · §5.2 · `thm:categorical-ultimate` · 注

> that determines whether or not you are, like, it's vanishing on your object is the same as temperedness of the object. And moreover, this description of this object is sort of manifestly independent of the point. Yeah, it sort of fits into some family of Hecke operators over X, which is locally constant in X, locally constant in the point. And then you, for example, on the Schief-Nilp category, it's going to map you into Schief-Nilp tensor, this lease on X thing.

它决定你是否……它在你对象上消失，等价于该对象是缓增的。而且，这个对象的这个描述明显不依赖于点。对，它大致落在 X 上的某个 Hecke 算子族里，这个族在 X 上局部常值、在点上局部常值。然后你，比如在 Shv_Nilp 范畴上，它会把你打到 Shv_Nilp 张上 X 上 lisse 的那些东西里。

**[02:06:43–02:06:53]** p18 · §5.2 · `thm:categorical-ultimate` · 注

> But therefore, if it vanished at one point, it vanished everywhere. So, that's basically the argument. And then you can reduce to the Shv_Nilp setting.

但因此，如果它在一个点处消失，它在所有点处都消失。所以，这基本上就是论证。然后你可以归约到 Shv_Nilp 的情形。
