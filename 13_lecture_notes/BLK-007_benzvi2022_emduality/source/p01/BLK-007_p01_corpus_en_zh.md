# David Ben-Zvi, INI 2022, The Langlands Program as Electric-Magnetic Duality · 第 1 讲（1/4）— 英中对照

英文＝转写纠错稿，中文＝对照本系列 BLK-007 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。
本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。


## §1 开场：把 Langlands 纲领写成 TQFT 的纲领

**[00:00:00–00:00:28]** §1 开场：把 Langlands 纲领写成 TQFT 的纲领 · 引子

> So then let's start the last session of the day. So we're very happy to have David Ben-Zvi here, who will teach us everything about Langlands Program and connections to physics and geometry and everything else. So please go ahead. David Ben-Zvi Thank you. Thank you very much for the invitation. Yeah, so it's a great pleasure to be here. And so I'm giving a series of four talks. And my goal is to, my kind of agenda is, I guess, two-part.

那么，让我们开始今天最后一场。我们非常高兴 David Ben-Zvi 来到这里，他会教我们关于 Langlands 纲领以及它与物理、几何和一切其他东西的联系的一切。那么请开始吧。David Ben-Zvi：谢谢。非常感谢邀请。是，能来这里非常荣幸。我要做一个四讲系列。我的目标，或者说我的议程，我想大概分成两部分。

**[00:00:28–00:01:00]** §1 开场：把 Langlands 纲领写成 TQFT 的纲领 · 引子

> I want to kind of present a picture. Maybe picture is kind of a kind word for it. It's maybe a kind of a rough caricature. But some kind of picture of the Langlands Program. I guess I'm wearing the t-shirt. We had a three-week workshop on the Langlands Program in IHES that I'm coming from. And maybe I'll report some pictures from there. I want to present some kind of nontraditional caricature of the Langlands Program.

我想呈现一幅图景。也许“图景”这个词说得有点客气了。它也许更像一幅粗糙的漫画。但不管怎样，是 Langlands 纲领的某种图景。我想我身上还穿着那件 T 恤。我刚从 IHES 结束一个三周的 Langlands 纲领工作坊过来。也许我会汇报一些那里的图景。我想呈现某种非传统的 Langlands 纲领漫画。

**[00:01:00–00:01:28]** §1 开场：把 Langlands 纲领写成 TQFT 的纲领 · 引子

> That's phrased in the language or the intuition of topological quantum field theory. So it's kind of a different way in which automorphic forms and quantum field theory interact. Here it's really not going to be a precise statement. It's going to be more of an analogy and a whole series of analogies. And I'll try to convince you that it's a good way of thinking about what the Langlands Program is about. It's really going to be a topological quantum field theory.

这是用拓扑量子场论的语言，或者说直觉来表述的。所以这是自守形式与量子场论相互作用的一种不同方式。这里真的不会是一个精确的陈述。它更多是一种类比，以及一整套类比。我会试着让你们相信，这是思考 Langlands 纲领究竟是关于什么的一个好方式。它真的将是一个拓扑量子场论。

**[00:01:28–00:01:59]** §1 开场：把 Langlands 纲领写成 TQFT 的纲领 · 引子

> And maybe kind of as to, as a kind of evidence for this picture, what I'd like to do, it might get there in the last two lectures, maybe things will stretch out, I'll get there in the last lecture, but I want to give a, explain an application of this point of view to something in the Langlands Program called the Relative Langlands Program. And roughly I think of this as a framework for the relation

也许，作为对这种图景的一个证据，我想做的是——可能最后两讲会讲到，也许事情会拖长，我会在最后一讲讲——但我想给出、解释这个观点对 Langlands 纲领中某个叫相对 Langlands 纲领的东西的一个应用。粗略地说，我把它看作一个处理……关系的框架

**[00:01:59–00:02:59]** §1 开场：把 Langlands 纲领写成 TQFT 的纲领 · 引子

> Where this is a framework for many things, but in particular, the relations between periods of automorphic forms and special values of L-functions. And this application is part of a joint work with Yiannis Sakellaridis and Akshay Venkatesh. And that's kind of what I'd like to To get to it towards the end. But my goal is to not to rush there, but I'd like to kind of spend some time just on this kind of general point of view. So in terms of notes, I have this sort of, I've given a few lectures on this topic, and there's kind of different scaled versions of the notes, depending on how far you want to zoom in. If you look online, there's a one-hour version with notes. You can see a video on notes in this western hemisphere.

这是一个可用于许多事情的框架，但尤其是自守形式的周期与 L 函数特殊值之间的关系。这个应用是我与 Yiannis Sakellaridis、Akshay Venkatesh 合作工作的一部分。这大致就是我最后想讲到的东西。但我的目标不是急着赶到那里，而是想先花些时间在这种一般观点上。至于笔记，我有这么一种情况：这个题目我讲过几次讲座，有不同规模的笔记版本，取决于你想放多大来看。如果你上网看，有一个带笔记的一小时版本。你可以在〔?〕看到一段关于笔记的视频。

**[00:02:59–00:03:26]** §1 开场：把 Langlands 纲领写成 TQFT 的纲领 · 引子

> Colloquium on geometry and physics online. So if you want, there's notes there. That gives a condensed version of notes for my talk. And then there's, that's a one-hour version. And then there's a one-semester version, which is there's some kind of lecture notes from a class I taught on this by Jackson Van Dyke, who's here, back there. And I think if you just Google his name, you find his web page and it's on there. So there's...

在线 Geometry and Physics Colloquium。所以如果你想要，那里有笔记。那是我这个报告的一个浓缩版笔记。然后还有，那是一个一小时版本。然后还有一个一学期版本，也就是我给这门课讲过的一门课的某种讲义，由 Jackson Van Dyke 整理，他就在这里，后面那里。我想你只要 Google 他的名字，就能找到他的网页，笔记就在上面。所以还有……

**[00:03:26–00:03:55]** §1 开场：把 Langlands 纲领写成 TQFT 的纲领 · 引子

> This is kind of a whole semester, like a couple hundred pages version of notes. So the lectures I want to give are going to be somewhere in between. And of course, lectures should be dictated by the audience. So I don't want to just sort of throw on you some things. And there's various places that you can note. And there's also videos at both scales here. I'd like to be interrupted a lot and try to just explain to the people who are here the things that are interesting to the people here.

这是一种整整一学期、大概几百页的笔记版本。所以我想讲的讲座会介于两者之间。当然，讲座应该由听众决定。所以我不想只是把一些东西扔给你们。有各种地方你可以记。而且这里两种规模的视频也都有。我希望被频繁打断，试着只向在座的人解释在座的人感兴趣的东西。

**[00:03:55–00:04:25]** §1 开场：把 Langlands 纲领写成 TQFT 的纲领 · 引子

> But you can find more description. This paper is not out yet, but hopefully soon. Actually, if you look at Jackson's notes, the cover page illustration by one of my other students of me kind of as Odysseus between the monster of Scylla symbolizing number theory and the whirlpool of physics, of Charybdis symbolizing physics. And that's kind of the way I feel. I'm not completely at home either in the number theory or in the physics, but I like to try to

但你可以找到更多描述。这篇论文还没出来，但希望很快。其实，如果你看 Jackson 的笔记，封面插图是我另一个学生画的，画的是我有点像 Odyssey 中的 Odysseus，夹在象征数论的怪物 Scylla 与象征物理的 Charybdis 旋涡之间。我大概就是这种感觉。我在数论里和在物理里都不能完全自在，但我喜欢试着……

**[00:04:25–00:04:50]** §1 开场：把 Langlands 纲领写成 TQFT 的纲领 · 引子

> Go in between very delicately. So the pictures I'm going to give, both of the physics and the number theory, are going to be somewhat impressionistic, and I hope you excuse a lot of simplifications and impressions. About the automorphic forms, Sol Friedberg's giving a series of lectures starting tomorrow, which will cover, will have some, I think, interesting resonances with various parts of the material that I'm talking here.

非常小心地走在两者之间。所以我将要给出的图景，无论物理的还是数论的，都会有些印象派，希望你们原谅很多简化和印象。关于自守形式，Sol Friedberg 从明天开始会做一个系列讲座，它会涵盖、会有一些，我想，与这里讲的材料各部分有趣共鸣的东西。

**[00:04:50–00:05:51]** §1 开场：把 Langlands 纲领写成 TQFT 的纲领 · 引子

> If something sounds interesting, I think, anyway, hopefully these work well together. Okay, so that's the kind of agenda. And so let's get started. Let me start with a kind of fairly traditional picture of the theory of automorphic forms. Certainly an old idea to think about the theory of automorphic forms as a problem In quantum mechanics. And so what's the, it's going to be a very specific problem in quantum mechanics, and we'd like to spell out some of the features in this. So here's my quantum mechanics. We draw the picture from Miranda's talk this morning, maybe not as nicely. So here's my, I want to do quantum mechanics on here. So what is this thing? This, or maybe we can, you know, draw it, kind of fold it up. It's this, I don't know, something like this.

如果有什么听起来有趣，我想，无论如何，希望它们能很好地配合。好，这就是大致的议程。那我们开始吧。让我从自守形式理论的一个相当传统的图景开始。把自守形式理论看作量子力学中的一个问题，这当然是一个旧想法。所以这是——它将是量子力学中一个非常具体的问题，我们想讲清楚其中一些特征。这就是我的量子力学。我们画 Miranda 今天上午报告里的图，可能画得不如她好。这就是我——我想在这里做量子力学。那么这是什么东西？这，或者也许我们可以，你知道，把它画出来，把它折起来。是这个，我不知道，大致是这样。


## §2 自守形式的量子力学版本：从 L² 函数到上同调

**[00:05:51–00:06:20]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

> So what is this space? This is the space we're going to do quantum mechanics on. It's, let me call it X. And I'm going to have a notation for it later. I'll call it PSL(2,R) in parentheses. But this is just the familiar quotient. We're going to look at the upper half space, quotient out by, let's say, PSL(2,Z). So that's the usual home for the theory of modular forms.

那么这个空间是什么？这就是我们要在上面做量子力学的空间。它，让我叫它 X。我后面会给它一个记号。我会在括号里写 PSL(2,R)。但这只是一个熟悉的商。我们要看上半个空间，除以，比方说，PSL(2,Z)。所以这就是模形式理论的通常家园。

**[00:06:20–00:06:48]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

> And, or maybe just to spell it out a little more, I can think of the upper half space. I'm not sure really why I'm putting these P's there, but, you know, if you're, you can just ignore the P's and just put SL(2). Anyway, so you can think of the upper half space as PSL(2,R) modulo maximal compact rotation group modulo PSL(2,Z). So this is an example of an arithmetic

或者也许再稍微讲清楚一点，可以把上半空间想成——我不太确定为什么要在那里加这些 P，不过，你知道，如果你愿意，可以忽略这些 P，只写 SL(2)。总之，你可以把上半空间想成 PSL(2,R) 模掉极大紧旋转群，再模掉 PSL(2,Z)。所以这是一个算术……的例子

**[00:06:49–00:07:17]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

> Locally symmetric space. Well, arithmetic locally, I guess, is here, and this is symmetric space. And what we're going to do in this classical theory of automorphic forms for SL(2), we can study quantum mechanics on this space. So what do I mean by studying quantum mechanics? We can study, well, I'm going to have, you know, there's kind of several different variants of this.

局部对称空间。嗯，算术性大概在这里，而这是对称空间。我们在这套 SL(2) 的经典自守形式理论里要做的，就是可以在这个空间上研究量子力学。那么我说的研究量子力学是什么意思？我们可以研究，嗯，我会有，你知道，这方面有几种不同的变体。

**[00:07:17–00:07:46]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

> Most, uh, traditionally I'll just study L2 functions on X. So I think of X as my, as my kind of phase space. I'll study the Hilbert space of some kind of L2 functions on X acted on with a Hamiltonian, which is a hyperbolic Laplacian. So in other words, I'm going to start studying with functions on X and understand their spectral decomposition into eigenfunctions of the Laplacian and understand the kind of the, what, what appears inside of this space. So that's,

最传统地，呃，我就研究 X 上的 L² 函数。所以我把 X 看作我的某种相空间。我研究 X 上某种 L² 函数的 Hilbert 空间，其上作用着一个 Hamilton 量，也就是双曲 Laplacian。换句话说，我要从 X 上的函数入手研究，理解它们按 Laplacian 的本征函数所作的谱分解，并理解这个空间内部出现了什么。所以这是……

**[00:07:47–00:08:12]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

> That's really a traditional quantum mechanics problem, maybe on a non-traditional space. There's variants of this setup. So this is what you might call ordinary quantum mechanics. You might do what's called supersymmetric quantum mechanics. By supersymmetric quantum mechanics, as in Witten's paper on Morse theory, I just mean essentially you're going to replace L2 functions by L2 differential forms.

这确实是一个传统的量子力学问题，也许是在一个非传统的空间上。这个设置还有变体。所以这是你可以称为普通量子力学的东西。你可能做所谓的超对称量子力学。我说的超对称量子力学，就像 Witten 关于 Morse 理论的那篇论文里那样，本质上只是说你要把 L² 函数换成 L² 微分形式。

**[00:08:13–00:08:44]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

> So look at L2 differential forms on X. So I have not just functions, but I add forms of different degrees. Okay, it's maybe not so many degrees here. And with its de Rham differential, so think of that as part of the supersymmetry. The supersymmetry here is that means I'm adding more fields, and I'm also adding some new differentials, fermionic symmetries. And so I can study this space. And again, it has a version of the Laplace operator. It's acting on here. And so this is some kind of extension of this.

所以看 X 上的 L² 微分形式。于是我不只有函数，还加入不同次数的形式。好，这里也许没有那么多次数。它带有 de Rham 微分，把这看作是超对称的一部分。这里的超对称意味着我在加入更多场，同时也在加入一些新的微分、费米对称性。于是我可以研究这个空间。它同样有一个版本的 Laplace 算子。它作用在这里。所以这是对此的某种扩张。

**[00:08:44–00:09:14]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

> Or I could do what Witten then did in his Morse theory paper, is go to topological quantum mechanics. So it's kind of, if you like, a three-step process. I add these new fields, giving differential forms with a differential, and then I can decide to take the differential seriously. In other words, pass the cohomology. So I might study the cohomology of this modular curve, the cohomology of the de Rham complex of this modular curve, as my subject of study.

或者我可以做 Witten 后来在他的 Morse 理论论文里做的事，进入拓扑量子力学。所以如果你愿意，这有点像三步过程。我加入这些新场，得到带微分的微分形式，然后我可以决定认真对待这个微分。换句话说，取上同调。于是我可能把这条模曲线的上同调、这条模曲线的 de Rham 复形的上同调，作为我的研究对象。

**[00:09:14–00:09:43]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

> To make things a little more interesting, you might not just want complex coefficient cohomology, you might ask, you know, the analog of vector value of modular forms, you might ask some different coefficient systems to make the problem kind of rich enough. And it's well known, this Eichler-Shimura theory, that if you're interested in classical holomorphic modular forms, you can still capture them. Maybe they're not functions, but you can capture them here in cohomology with suitable coefficients. So the classical theory of modular forms

为了让事情更有趣一点，你可能不只是想要常系数上同调，你可能会问，你知道，向量值模形式的类似物，你可能会问一些不同的系数系统，让这个问题足够丰富。而且众所周知，Eichler–Shimura 理论表明，如果你对经典全纯模形式感兴趣，你仍然可以捕获它们。也许它们不是函数，但你可以在带适当系数的上同调里捕获它们。所以经典模形式理论

**[00:09:43–00:10:44]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

> Can be captured in a suitable version of quantum mechanics on this space. So that's the kind of caricature I want to have of where I'm going to look for modular forms inside of a kind of a physics type setup. Now, there's various variants of this. If instead of looking at this quotient as a vector space with its action of the Laplace operator, Hamiltonian, you might instead do representation theory. So a slight variant of this, which you could also think of physically, would be to, an alternate take, would be to take L2 functions not on the upper half plane mod the modular group, but say just on PSL(2,R) on the group itself. So I'm not modding out by the circle on this side.

可以在这种空间上的一个合适的量子力学版本中被捕获。这就是我想要的那种漫画：在某种物理式的设置里寻找模形式。现在，这方面有各种变体。如果你不去把这个商看作带有 Laplace 算子作用的向量空间——Hamilton 量——而是去做表示论。那么这方面的一个轻微变体，你也可以从物理上想，一个替代做法，是取 L² 函数，不是在上半平面模模群上，而是就说在 PSL(2,R) 这个群本身上。所以我这一边不模掉那个圆。

**[00:10:44–00:11:12]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

> And the advantage of this picture is that now you don't just have the Laplace operator, you have an entire unitary representation of this group acting here. So rather than studying the special theory of the Laplacian, you can now study the representation theory of PSL(2,R) on this. And there's nice ways of going back and forth between these kind of problems. Physically, I might think of this as doing some kind of quantum mechanics with some symmetry, quantum mechanics coupled to some gauge fields.

这幅图景的好处是，现在你不只有 Laplace 算子，你还让这个群的整个酉表示作用在这里。所以与其研究 Laplacian 的特殊理论，你现在可以研究 PSL(2,R) 在这上面的表示论。而这些类型的问题之间有很好的来回切换方法。从物理上，我可能会把这想成做某种带对称性的量子力学，耦合到某些规范场的量子力学。

**[00:11:12–00:12:05]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

> But that'll come up later. For now, this is just another way of encoding the information in modulus theory. OK. Is that OK so far, just as a setup? Everyone with me? OK. Great. So now we can do the same thing for other Lie groups. I'm not going to spend a lot of time on the group theory, but you can replace. By Lie group, I'm going to mean like a Connected, maybe split, reductive group, basically the things that we have letters for, you know, GLN, and I don't know, SON, I don't know, E7. So take one of these guys, and for each of these, G, G is going to be one of these guys, and the important thing about these guys is that know how to make sense of putting the letter Z in front of them, and putting the letter R in front of them.

但那个后面再讲。眼下，这只是编码模理论中信息的另一种方式。好。到目前为止作为设置还可以吗？大家都跟上了吗？好。很好。那么现在我们可以对其他 Lie 群做同样的事。我不打算在群论上花很多时间，但你可以替换……我这里的 Lie 群，指的是一个连通、也许分裂的约化群，基本上就是我们有字母的那些东西，你知道，GL_N，还有，我不知道，SO_N，我不知道，E_7。所以取这样一类东西，对其中每一个，G，G 就是这类东西之一，而这些家伙的关键在于，我们知道如何理解在它们前面放字母 Z，以及放字母 R。

**[00:12:05–00:12:32]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

> So it's not just a Lie group, it's not GLNR. I want to have GLNR and GLNZ, or S-O-N-N over R and Z and so on. So there's various versions of those groups. But anyway, given any such beast, you can attach to it an arithmetic locally symmetric space. So this will be the same kind of space, if you can think of a space with a nice metric, which is a quotient of a symmetric space by a lattice.

所以它不只是一个 Lie 群，它不是 GL_N(R)。我想要有 GL_N(R) 和 GL_N(Z)，或者 SO_N 在 R 上和 Z 上，等等。所以这些群有各种版本。但无论如何，给定任何这样的东西，你都可以给它附上一个算术局部对称空间。所以这将是同一种空间，如果你能把它想成一个带好度量的空间，也就是对称空间除以格。

**[00:12:32–00:12:58]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

> And, you know, I could just write down a formula. Maybe this is not the best formula, but one way to write such a space. I look at the real group. I have some real Lie group. I mod out by some maximal compact. That's analog of the circle group. And then I mod out by a lattice. So here the letters let me give you a lattice. I like the integral points of this. So that's an example of an arithmetic locally symmetric space. And I can repeat all that discussion.

而且，你知道，我可以直接写下一个公式。也许这不是最好的公式，但这是写这种空间的一种方式。我看实群。我有一个实 Lie 群。我模掉某个极大紧子群。那是圆群的类似物。然后我再模掉一个格。所以这里，字母——让我给你一个格。我喜欢它的整点。所以这就是一个算术局部对称空间的例子。我可以重复所有这些讨论。

**[00:13:00–00:13:36]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

> So this is sort of the setup, one way to get the setup of the theory of automorphic forms. I'm going to think of, say, quantum mechanics, or maybe some topological quantum mechanics, on this arithmetic local symmetric space for group G, and try to understand this problem. Try to do my quantum mechanics, and I'm going to try to decompose the space and see what appears. Yes? You can, but this, I don't know that I...

所以这大致就是那个设置，得到自守形式理论之设置的一种方式。我要考虑，比方说，在群 G 的这个算术局部对称空间上的量子力学，或者某种拓扑量子力学，并试着理解这个问题。试着做我的量子力学，我要试着分解这个空间，看看会出现什么。请讲？你可以，但这，我不知道我……

**[00:13:36–00:14:06]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

> This is already going to be an extremely complicated problem. So here, there's just this free system, but the space is, it's not a free system on Rn. It's a free system on a complicated singular space. So what to say? The Langlands Program is already stuck enough in this setup. So I'm not sure. There's probably a natural answer to your question, but I don't know it. Yeah, I mean, we could have coefficient systems that we would do. We could do the coefficients in some bundle, like this vector-valued version.

这已经会是一个极其复杂的问题。所以这里只是一个自由系统，但空间是——它不是 R^n 上的自由系统。它是复杂奇异空间上的自由系统。所以怎么说呢？Langlands 纲领在这个设置里已经够难了。所以我不确定。你的问题可能有一个自然的答案，但我不知道。是，我是说，我们可以有系数系统来做。我们可以取某个丛中的系数，像这个向量值版本。

**[00:14:06–00:14:32]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

> But I don't think I would like to put any interactions on this. I mean, if you'd like, all of the structure that I'm going to, a lot of the, well, a lot of the structure is going to come from this group symmetry. Okay, well, okay, let me try to spell out, what do I mean by a lot of the structure? You can think of this as, you know, as you said, as a free quantum mechanics problem, but it's an extremely special problem in quantum mechanics. It has a whole series of very special features.

但我认为我不想在这上面加任何相互作用。我是说，如果你愿意，我即将……所有这些结构，很多，嗯，很多结构将来自这个群对称性。好，那么好，让我试着讲清楚，我说的很多结构是什么意思？你可以把这想成，你知道，就像你说的，一个自由量子力学问题，但它是量子力学中一个极其特殊的问题。它有一系列非常特殊的特征。

**[00:14:33–00:14:54]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

> And let me spell out some of these special features, and then I'll try to convince you that we need a better paradigm than just saying this is some kind of quantum mechanics, maybe free quantum mechanics system, as you say. So there's a lot more structure. So this is a very special problem. What's so special about it? So I'm going to give you several different things that are special here.

让我讲清楚其中一些特殊特征，然后我会试着让你们相信，我们需要一个比仅仅说这是某种量子力学、也许像你说的自由量子力学系统更好的范式。所以还有多得多的结构。所以这是一个非常特殊的问题。它特殊在哪里？我要给你们几点这里特殊的地方。


## §3 算术变量：数域、Bun_G 与 level structure

**[00:14:54–00:15:23]** §3 算术变量：数域、Bun_G 与 level structure · 构造

> And then I'm going to take all these ingredients later and kind of give them QFT interpretations. So what are these things? So first of all, there's kind of the choice of spacetime. Or really, it's going to be space. So what do I mean by this? There is the choice that's dependent on z. I can replace z by something else. So what do I mean by something else? Suppose that I have f is a number field.

然后我后面会把所有这些要素拿来，给它们量子场论的解释。所以这些东西是什么？首先，有一种时空的选择。或者其实，它会是一个空间。那么我这是什么意思？有一个依赖于 z 的选择。我可以把 z 换成别的东西。那么我说的别的东西是什么？假设我有一个 f 是数域。

**[00:15:25–00:15:53]** §3 算术变量：数域、Bun_G 与 level structure · 构造

> Number field. So in other words, it's a finite. So f is a finite extension of the rational numbers. So I'll start with the finite extension of the rational numbers. And really, if you'd like, what I'm really interested in here is the ring of integers of. So I can just maybe set number ring. So number ring is going to be a generalization of the integers, while f is going to be a generalization of q. So given such an f, there's a variant of this entire setup.

数域。换句话说，它是一个有限的。所以 f 是有理数的有限扩张。所以我会从有理数的有限扩张开始。而且真的，如果你愿意，我在这里真正感兴趣的是……的整数环。所以我也许可以直接设数环。数环将是整数的一个推广，而 f 将是 Q 的一个推广。所以给定这样一个 f，整个这套设置有一个变体。

**[00:15:53–00:16:24]** §3 算术变量：数域、Bun_G 与 level structure · 构造

> So there was a variable, there was an obvious variable G, but there's a more hidden variable, namely this field F. So then I can define a locally symmetric space, let's call it G, F, and basically writing the same thing. So I take my real Lie group, okay, so to have the natural Lie group, I want to get, well, I need to somehow use F, so I take F and make it real. F has an action of Q, so this is going to be a bunch of copies of R and C.

所以曾经有一个变量，有一个显而易见的变量 G，但还有一个更隐蔽的变量，即这个域 F。那么我可以定义一个局部对称空间，叫它 G、F，基本上写同样的东西。所以我取我的实 Lie 群，好，为了得到自然的 Lie 群，我想得到——嗯，我需要以某种方式用 F，所以我取 F 并把它实数化。F 有 Q 的作用，所以这将是若干份 R 和若干份 C 的乘积。

**[00:16:24–00:16:55]** §3 算术变量：数域、Bun_G 与 level structure · 构造

> So there's a field with some number of copies of the real numbers, some number of copies of the complex numbers. Again, I map out by maximal compact subgroup. And now I have a cool lattice, which is g of this ring of integers. So this is, again, here it's a symmetric space. And here it's some lattice. So I have a family of arithmetic. These are called arithmetic locally symmetric spaces. Now I've labeled not just by g, but by g and f. So there's lots of cool examples.

所以有一个域，带有若干份实数、若干份复数。又一次，我模掉极大紧子群。现在我有格，是这个整数环的 G-点组成的格。所以这又是，这里是某个对称空间。这里是某个格。所以我有一个算术……的族。这些叫作算术局部对称空间。现在我不只用 G 标记，还用 G 和 F 标记。所以有很多很酷的例子。

**[00:16:57–00:17:28]** §3 算术变量：数域、Bun_G 与 level structure · 构造

> So maybe a, you know, famous class of examples is if f is an imaginary quadratic field, I join the square root of some positive number, then, and I do, I don't mess with the group, I take PSL(2), but now I do this f, then I get a, what's called Bianchi manifold, I get a hyperbolic, this is some hyperbolic three-manifold, or manifold. So maybe just to convince you that these things are not complex manifolds in general.

所以也许一个，你知道，著名的例子类是，如果 f 是一个虚二次域，我加入某个正数的平方根，然后，我不动这个群，我取 PSL(2)，但现在我用这个 f，那么我得到一个，叫作 Bianchi 流形，我得到一个双曲的，这是某个双曲三维流形，或者流形。所以也许只是为了让你们相信，这些东西一般不是复流形。

**[00:17:28–00:17:58]** §3 算术变量：数域、Bun_G 与 level structure · 构造

> It was cool that I got a complex manifold before. That's not a general feature. So that's another thing I can vary. So this is one variable I can vary. I really come maybe for more from algebraic geometry. And there are kind of an example that makes me a little more comfortable than this is our function field. But maybe, I don't know how people here will feel about this, but I could take the field of rational functions on a curve where C is a smooth,

之前我得到一个复流形，那很酷。那不是一般特征。所以这是我还可以变化的另一件事。这是我可以变化的一个变量。我其实也许更多来自代数几何。而且有一类让我比这个稍微自在一点的例子，就是我们的函数域。但也许，我不知道这里的人会怎么看这个，但我可以取一条曲线上的有理函数域，其中 C 是一条光滑的……

**[00:17:58–00:18:28]** §3 算术变量：数域、Bun_G 与 level structure · 构造

> Projective curve, projective curve over a finite field. So that's another field that somehow looks in many ways like this. And so there's a version of this setup. In that case, what I might call the space for G, this is not traditional notation. This would be just the set of principal bundles for the group G on the curve C.

射影曲线，有限域上的射影曲线。所以这是另一个在很多方面看起来像这样的域。于是这个设置有一个版本。在那个情形下，我可能称之为 G 的空间，这不是传统记号。这将只是曲线 C 上群 G 的主丛的集合。

**[00:18:29–00:18:57]** §3 算术变量：数域、Bun_G 与 level structure · 构造

> And it's a set of F_q-points. Okay, so this is kind of a geometric example. Maybe in physics we're not used to thinking about curves over finite fields, but we're certainly happy to think of a curve over a finite field as some version of an analog of a Riemann surface. And then we're doing something that's related to gauge theory. We're studying analog of holomorphic bundles on a Riemann surface. And the space of holomorphic bundles on a Riemann surface is, it turns out, exactly the analog of this.

而且它是 F_q-点的一个集合。好，所以这是一个几何的例子。也许在物理里我们不太习惯想有限域上的曲线，但我们当然乐于把有限域上的曲线想成 Riemann 曲面的某种类似物。这样我们做的是与规范理论有关的事情。我们在研究 Riemann 曲面上全纯丛的类似物。而 Riemann 曲面上全纯丛的空间，结果恰好就是这的类似物。

**[00:18:57–00:19:24]** §3 算术变量：数域、Bun_G 与 level structure · 构造

> So maybe I like the word Bun_G. It gives me some feeling that I'm doing some geometry, some space of bundles. Maybe I'm doing some gauge theory. So in some sense, you could have thought that these arithmetic locally symmetric spaces are trying to be something like a space of bundles of some kind on some kind of mysterious curve. These words make no sense at all. But in some sense, these arithmetic locally symmetric spaces are trying to be some analog of a moduli space of bundles.

所以我喜欢 Bun_G 这个词。它给我某种感觉，我在做某种几何，某种丛的空间。也许我在做某种规范理论。所以在某种意义上，你本来可以认为这些算术局部对称空间试图成为某种神秘曲线上某种丛的空间。这些词完全说不通。但在某种意义上，这些算术局部对称空间试图成为丛的模空间的某种类似物。

**[00:19:25–00:19:51]** §3 算术变量：数域、Bun_G 与 level structure · 构造

> Okay, so this is going to be important in the physics interpretation later. We're going to try to relate this to something about gauge theory. This is somehow an indication that there's something that has to do with gauge theory. Okay, so this is a variable that's behind this picture that you can vary. You can vary this choice of field. So far so good? Okay.

好，所以这在后面的物理解释中会很重要。我们会试着把它与规范理论的某些东西联系起来。这以某种方式表明，有某种与规范理论有关的东西。好，所以这是这幅图景背后你可以变化的一个变量。你可以变化这个域的选择。到目前为止还好吗？好。

**[00:19:51–00:20:18]** §3 算术变量：数域、Bun_G 与 level structure · 构造

> Another variable that's maybe more common to do first, you might have complained that, you know, if I'm studying modular forms for the whole module group PSL(2,Z), that's not that rich a theory, I want to look at a, this already appeared in the talks today, I want to look at some congruence subgroup instead. So another kind of choice, and this will appear also in the physics naturally, will be the, I want to do a choice, I get the choice of ramification data, choice of a level structure.

另一个也许更常先做的变量，你可能会抱怨，你知道，如果我研究整个模群 PSL(2,Z) 的模形式，那理论没那么丰富，我想看一个——这个在今天的报告里已经出现了——我想看某个同余子群。所以另一种选择，这在物理里也会自然地出现，会是——我想做一个选择，我得到分歧数据的选择、层级结构的选择。

**[00:20:19–00:20:49]** §3 算术变量：数域、Bun_G 与 level structure · 构造

> So here, this is going to appear as ramification. Now, what is choice of level structure? I think of, I have a, let me just, I'm back in PSL(2) and the integers. We'll forget about these generalizations. I can think of a positive integer, or really I can just think of this as a product of a bunch of primes. So I have a bunch of primes, and at each prime I can do,

所以这里，这将以分歧的形式出现。那么，层级结构的选择是什么？我想，我有一个，让我就——我回到 PSL(2) 和整数。我们忘掉这些推广。我可以想一个正整数，或者其实我可以只把它想成一堆素数的乘积。所以我有一堆素数，在每个素数处我可以做……

**[00:20:49–00:21:45]** §3 算术变量：数域、Bun_G 与 level structure · 构造

> I can put a congruence condition. I can replace PSL by some congruence subgroup. So I look at a subgroup that's defined by looking at matrices that satisfy some particular conditions on their reduction mod N. So for example, we have this famous Gamma_0(N). I can look at all matrices that look like Upper triangular matrices mod N. That's a kind of condition. So I replace my lattice PSL by one of these congruence subgroups. That's another natural variable. And I want you not to think about that as a separate problem, but I think it's important in the theory of modular forms to think about this for a fixed group and a fixed field, the collection of all these different problems with different levels are really, it's really something you should consider altogether.

我可以放一个同余条件。我可以把 PSL 换成某个同余子群。所以我看一个子群，它由看那些模 N 约化后满足某些特定条件的矩阵来定义。比如，我们有这个著名的 Gamma_0(N)。我可以看所有模 N 看起来像上三角矩阵的矩阵。那是一种条件。所以我把我的格 PSL 换成这些同余子群之一。那是另一个自然的变量。而且我想让你们不要把它看作一个单独的问题，我认为在模形式理论中重要的是，对一个固定的群和一个固定的域，把所有不同层级的这些问题放在一起，你真的应该把它们合起来考虑。

**[00:21:45–00:22:16]** §3 算术变量：数域、Bun_G 与 level structure · 构造

> So it's a natural input. It's a natural variable on which this problem depends. So if you'd like, and this will come in the physics interpretation, I can think of it as some kind of operator, some kind of a disorder operator, defect, that I'm inserting at some primes and I'm changing my problem. I'm creating some kind of singularities at this clarification at the primes dividing N. So think of it more dynamically. There's an operator that's getting you from there to here. So that's another variable that appears.

所以它是一个自然的输入。它是这个问题所依赖的一个自然变量。所以如果你愿意，这在物理解释里会派上用场，我可以把它想成某种算子，某种无序算子、缺陷，我在某些素数处插入它，改变我的问题。我在整除 N 的素数处制造某种奇点。所以更动态地想它。有一个算子把你从那里带到这儿。所以这是出现的另一个变量。


## §4 量子可积性、Hecke 算子与 Satake 同构

**[00:22:16–00:22:47]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

> Now, the most important thing that's really special about this quantum mechanics problem. Okay, pause mid-sentence questions so far. Continue the sentence. The most important thing, this is not an ordinary quantum mechanics problem. It's really something that you might call some version of a quantum integrable system. Now, you have to be a little careful how exactly you use this word and find this word, but...

现在，这个量子力学问题真正特殊的最重要的事情。好，在句子中间暂停，到目前为止有问题吗？继续句子。最重要的是，这不是一个普通的量子力学问题。它真的是你可以称为某种版本的量子可积系统的东西。当然，你得稍微小心你究竟怎么用这个词、怎么定义这个词，但……

**[00:22:47–00:23:17]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

> But in some sense, this problem is not an ordinary quantum mechanics problem, it's a quantum integrable system. So what is it, what I mean by a quantum integrable system, so when you first look at the problem, you look at the degeneracies, you look at the eigenspaces of the Laplacian, let's say, look at the eigenstates, and you find that they're very degenerate. Eigenspaces of Laplacian are big, but there is a lot of symmetry that helps you resolve these degeneracies. What that means is this, there's a large commutative algebra

但在某种意义上，这个问题不是普通的量子力学问题，它是量子可积系统。那么我所说的量子可积系统是什么，当你第一次看这个问题时，你看简并度，你看 Laplacian 的本征空间，比方说，看本征态，你会发现它们非常简并。Laplacian 的本征空间很大，但有很多对称性帮你解决这些简并。这意味着这样一件事：有一个大的交换代数

**[00:23:19–00:23:45]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

> Large, including the Laplace operator, so your Laplacian is part of a big commuting algebra of operators that are acting on my fixed, say, Hilbert space, you know, say my L2, or there's a version in all these different setups. So the vector spaces I was studying before, they come with the action of a big commuting algebra of operators.

大的，包含 Laplace 算子，所以你的 Laplacian 是一个大的算子交换代数的一部分，这些算子作用在我固定的，比方说，Hilbert 空间上，你知道，比方说我的 L²，或者所有这些不同设置里都有一个版本。所以我之前研究的向量空间，它们带有大的算子交换代数的作用。

**[00:23:45–00:24:16]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

> And so what I should be doing is not just trying to find eigen functions of Laplacian, I should be trying to simultaneously diagonalize all of these operators. And there we roughly have something like a multiplicity one. So that's the kind of idea that this is not a single operator, but there's a whole bunch of operators commuting with Laplacian that help you kind of in some sense solve the system. That's what I mean by a quantum integrable system. These are the Hecke operators. So maybe I won't write down the precise definition of the Hecke operators.

所以我应该做的，不只是试图找 Laplacian 的本征函数，我应该试着把这些算子同时对角化。而且在那里我们大致有如重数为一之类的东西。所以这就是那种想法：这不是一个单独的算子，而是一大堆与 Laplacian 对易的算子，帮你以某种方式解这个系统。这就是我说的量子可积系统。这些就是 Hecke 算子。所以也许我不会写下 Hecke 算子的精确定义。

**[00:24:16–00:24:46]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

> But let's say in my case of, in my PSL case, then I get an operator t sub p for every prime p, or maybe every prime that doesn't divide my ramification condition. So I get a bunch of operators. So if you like, at each prime, I get one operator. Or maybe once you have an operator, you might as well make a family of them. You can look at polynomials in this operator. We have a collection of operators.

但比方说在我的情形里，在我的 PSL 情形里，那么对每个素数 p 我有一个算子 t_p，或者也许对每个不整除我的分歧条件的素数。所以我得到一堆算子。所以如果你愿意，在每个素数处，我得到一个算子。或者也许一旦你有一个算子，你不妨把它们做成一个族。你可以看这个算子的多项式。我们有一个算子族。

**[00:24:46–00:25:37]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

> For every prime. And this Hecke operator is some kind of analog of, if you'd like, of something like a graph Laplace operation. A graph Laplacian. You can take your function on an elliptic curve and you can kind of average it over p-isogenies. You can average it over kind of nearest neighbors in some natural graph relation. So there's a natural Operation that you could do that's something very special to these axes. These arithmetic locally symmetric spaces have a whole bunch of natural correspondences acting them, natural relations I can ask between points that give me a bunch of operators that kind of magically commute and also commute with the Laplacian. So this gives me a huge amount of structure. And this is kind of the most important structure, I want to say, from the point of view of the Langlands Program. That's something that's really special in these

对每个素数。这个 Hecke 算子是某种类似物，如果你愿意，类似图上的 Laplace 运算。图 Laplacian。你可以取椭圆曲线上的函数，把它在 p-同源上平均。你可以在某种自然的图关系中在最近邻上平均。所以有一个自然的运算你可以做，这是这些算术空间非常特殊的地方。这些算术局部对称空间有一大堆自然的对应作用在它们上面，我可以在点之间问自然的关联，这些给我一堆算子，它们神奇地对易，而且也与 Laplacian 对易。所以这给我巨大的结构。而且我想说，从 Langlands 纲领的角度看，这是最重要的结构。这是在这些……中真正特殊的东西

**[00:25:37–00:26:04]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

> In this family of quantum mechanics problems is it has this huge family of commuting operators. Now, in order to know what to do, well, what you do, someone gives you a bunch of commuting operators, you know what to do. You should try to simultaneously diagonalize them. So we should try to figure out what the joint spectrum of these operators is. What kind of eigenvalues appear for all of them. And in order to do that, I might really need

在这一族量子力学问题中，它有这个巨大的对易算子族。现在，为了知道该怎么做，嗯，你会怎么做，如果有人给你一堆对易算子，你知道该怎么做。你应该试着把它们同时对角化。所以我们应该试着弄清楚这些算子的联合谱是什么。对所有这些算子会出现什么样的本征值。而为了做到那个，我可能真的需要

**[00:26:05–00:26:35]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

> To give some kind of a name for this algebra of operators, in order to kind of try to get some inspiration of where these come from, let me just add one more side comment about the Hecke operators. One way to think about them, if you like, is I can think of taking my original problem, I can introduce ramification at a prime p, and then take it away. That sounds like a harmless operation. I get back to the space I wanted, but the fact that I can do this operation, I end up seeing more symmetries of it.

给这个算子代数某种名字，为了试着从中得到这些算子从何而来的灵感，让我再补充一个关于 Hecke 算子的旁注。如果你想，一种思考它们的方式是，我可以想取我原来的问题，我可以在一个素数 p 处引入分歧，然后把它拿走。那听起来像是一个无害的操作。我回到我想要的那个空间，但我能做这个操作这一事实，最终让我看到它更多的对称性。

**[00:26:35–00:27:07]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

> That's a natural way of understanding where the symmetries come from. They come from the relation between the ramified and unramified problems. So if you like, it's going to kind of shadow of having ramification. Okay, so there's something called the Satake isomorphism. And so the Satake isomorphism lets me name these Hecke algebra. It gives me a name to what the structure is. So for a general G as before, the Hecke operators,

这是理解这些对称性从何而来的一种自然方式。它们来自分歧问题与非分歧问题之间的关系。所以如果你愿意，它有点是有分歧的影子。好，那么有一个东西叫作 Satake 同构。于是 Satake 同构让我能给这些 Hecke 代数命名。它给这个结构一个名字。所以对于像之前一样的任意 G，这些 Hecke 算子，

**[00:27:07–00:27:42]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

> The Hecke operators at a fixed prime correspond with representations of a complex Lie group, which is called the Langlands dual group, dual group ^L G. So it's a little hard to see in the case of PSL(2). Maybe that's why I insisted on PSL(2) rather than SL(2). In the case of PSL(2), the Langlands dual of PSL(2) is SL(2).

固定素数处的 Hecke 算子对应于一个复 Lie 群的表示，这个群叫作 Langlands 对偶群，对偶群 ^L G。所以在 PSL(2) 的情形下有点难看出。也许这就是为什么我坚持用 PSL(2) 而不是 SL(2)。在 PSL(2) 的情形下，PSL(2) 的 Langlands 对偶是 SL(2)。

**[00:27:42–00:28:14]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

> And representations of SL(2) are determined by the fundamental representation. So this is polynomials in the two-dimensional representations of SL(2). This is secretly the representation ring of the group SL(2,C). So that's what this polynomial is. But in general, we get representations of a complex group. If you're like, what is the representation ring of a group? I can think of it as functions on conjugacy classes. They're invariant functions on the group.

而 SL(2) 的表示由基本表示决定。所以这是 SL(2) 的二维表示的多项式。这暗地里是群 SL(2,C) 的表示环。所以这个多项式就是这个。但一般地，我们得到复群的表示。如果你问，一个群的表示环是什么？我可以把它想成共轭类上的函数。它们是群上的不变函数。

**[00:28:14–00:28:45]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

> Which I can also think of as functions on the maximal torus of the dual group. So this is one description of this space. So if you like, it's really, more concretely, if you like, it's functions on eigenvalues. Semi-simple conjugacy classes, in other words, collection of eigenvalues, collections of eigenvalues in this Langlands dual group.

我也可以把它想成对偶群的极大环面上的函数。所以这是这个空间的一种描述。所以如果你愿意，它真的，更具体地，如果你愿意，它是本征值上的函数。半单共轭类，换句话说，本征值的集合，这个 Langlands 对偶群中的本征值集合。

**[00:28:46–00:29:16]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

> So I'm not going to tell you much about the Langlands dual group, except maybe if you started with GLN, you go to GLN. As I said, SLN and PGLN are dual. But it's a weird operation in that, for example, it switches the type of your group. And so it's not something very simple in some sense. But combinatorially, it is something simple.

所以我不打算告诉你们太多关于 Langlands 对偶群的东西，除了也许如果你从 GL_N 出发，你到 GL_N。正如我所说，SL_N 和 PGL_N 是对偶的。但这是一个奇怪的运算，因为例如，它交换你的群的类型。所以它在某种意义上不是非常简单的东西。但在组合上，它是简单的东西。

**[00:29:16–00:29:49]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

> It just means you take your Cartan and dualize it. You have the dual Cartan and the same Weyl group as your group. Okay, so this is just a name and what's going to happen is all of a sudden we see that, what is this trying to say? This is saying that joint, possible joint eigenvalues of these Hecke operators, why am I telling you all this information?

它只是说，你取你的 Cartan 并把它对偶化。你得到对偶 Cartan 和与你的群相同的 Weyl 群。好，所以这只是一个名字，接下来会发生的是，突然间我们看到，这想说什么？这是说这些 Hecke 算子的联合的可能本征值，我为什么告诉你们所有这些信息？

**[00:29:49–00:30:33]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

> I have this commutative ring of Hecke operators. I've described it as a ring of functions on a space. So if I want to give you a joint eigenvalue, If I want to send them to the complex numbers, that's the same as the point of this space. I have a function on a space, I want to send them all to a complex number, well, you just evaluate somewhere. So these joint eigenvalues correspond to semi-simple conjugacy classes in this dual group. So now I have a label for what, I have a big family of commuting operators, and I know how to call their eigenvalues. If you like, you can call them the Satake parameters or Langlands parameters for them.

我有这个 Hecke 算子的交换环。我把它描述成一个空间上的函数环。所以如果我想给你一个联合本征值，如果我想把它们送到复数，那等同于这个空间的一个点。我有一个空间上的函数，我想把它们都送到一个复数，嗯，你只需在某处取值。所以这些联合本征值对应于这个对偶群中的半单共轭类。所以现在我有对……的标签，我有一个大的对易算子族，而且我知道怎么称呼它们的本征值。如果你愿意，你可以叫它们 Satake 参数，或者它们的 Langlands 参数。

**[00:30:33–00:31:06]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

> This is a way of saying the eigenvalue. And so this is kind of the key identification behind the Langlands program in some sense. What is the Langlands program trying to say? This is now one of the many, many caricatures that's going to appear here. But what the Langlands program is trying to do, now this picture has now been maybe overused, but I still like it. There's the Dark Side of the Moon cover picture.

这是说本征值的一种方式。所以在某种意义上，这是 Langlands 纲领背后关键的识别。Langlands 纲领想说什么？现在这是将要出现的许许多多漫画之一。但 Langlands 纲领想做的，现在这幅图也许已经被用滥了，但我仍然喜欢它。有 Dark Side of the Moon 的封面图。


## §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G

**[00:31:06–00:31:37]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

> A picture of a prism. And I want to think of this as the picture for the Langlands program. So the Langlands program is some kind of a prism which is doing a spectral decomposition for automorphic forms. So my light here is my automorphic forms. And I apply to them this theory of Hecke operators. And I simultaneously diagonalize them. And it breaks up into colors. And these colors that I get, that's, in other words, the spectral decomposition of this light, are given by

一幅棱镜的图。我想把它当作 Langlands 纲领的图。所以 Langlands 纲领是某种棱镜，它在对自守形式做谱分解。所以我这里的光是我的自守形式。我对它们应用这套 Hecke 算子理论。我把它们同时对角化。它分解成颜色。而我得到的这些颜色，换句话说，这束光的谱分解，由……给出

**[00:31:37–00:32:09]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

> Galois representations. So this is the kind of caricature of the Langlands program. So what is this? What am I trying to convey by this? That the joint spectrum, the joint eigenvalues of the Hecke operators, Hecke operators on my automorphic forms, and now here I should put some key adjectives. And so this is some of the technical things that I'm sweeping under the rug. I'm not going to be looking at all automorphic forms.

Galois 表示给出。所以这是 Langlands 纲领的那种漫画。那么这是什么？我想通过这个传达什么？Hecke 算子的联合谱、联合本征值，我自守形式上的 Hecke 算子，现在这里我应该加一些关键形容词。所以这些是我扫到地毯下的一些技术细节。我不会看所有的自守形式。

**[00:32:09–00:32:42]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

> When you study all automorphic forms, you get all kinds of cool stuff here. That's not going to play my role. But notice that I put this topological quantum mechanics. I can study which things appear in this cohomology with various coefficients here. So these are called cohomological automorphic forms. Or there's a slight extension of them called algebraic automorphic forms. So if you look at algebraic or in some sense, cohomological automorphic forms,

当你研究所有自守形式时，你会在这里得到各种各样很酷的东西。那不会起我的作用。但注意我把这个拓扑量子力学放进来。我可以研究哪些东西出现在这里带各种系数的上同调中。所以这些叫作上同调自守形式。或者它们有一个稍微的扩张，叫作代数自守形式。所以如果你看上同调的、或者某种意义上，代数自守形式，

**[00:32:42–00:33:14]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

> Cohomological are the ones that appear in cohomology, algebraic is a slightly bigger family. When you study this part of the theory of automorphic forms, it breaks up beautifully, and the answer is given by Galois representation. You look at the Galois group of your number field, and you look at representations of it into this complex group. Experts in the audience will know I'm also going to be very sloppy about coefficients, about looking at complex versus ℓ-adic, and I'm not going to try to be careful about those kind of issues.

上同调的是出现在上同调中的那些，代数的是一个稍微大一点的族。当你研究自守形式理论的这一部分时，它漂亮地分解，答案由 Galois 表示给出。你看你的数域的 Galois 群，然后你看它到这个复群的表示。听众中的专家会知道，我还会在系数方面非常马虎，在复系数还是 ℓ-adic 系数之间，我不打算对这些类问题很小心。

**[00:33:15–00:33:34]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

> Yeah, well, all right, I'm not going to try to distinguish, you know, if I'm talking about Galois group versus Weil group versus Weil–Deligne group, and so, you know, so there, and which kind of coefficients, but so, so let me just call these, these, these Galois representations, and...

是，好吧，我不打算试着区分，你知道，如果我说的是 Galois 群还是 Weil 群还是 Weil–Deligne 群，所以，你知道，那么，还有哪种系数，但是，那么，就让我把这些就叫作，这些，这些 Galois 表示，还有……

**[00:33:34–00:34:03]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

> And in Sol's talk, a more precise, more correct statement will be, no. Okay, so this is the rough idea that there's, you're kind of decomposing automorphic forms and the colors you see are labeled by something arithmetic of a completely different nature. They're representations of this Galois group. So for example, if you fix a finite dimensional representation of complex Klee groups and n-dimensional representation, these are n-dimensional representations of your Galois group.

而在 Sol 的报告里，一个更精确、更正确的陈述会是，不。好，所以这是大致的想法：你在分解自守形式，而你看到的颜色由完全不同的性质的某种算术东西标记。它们是这个 Galois 群的表示。所以例如，如果你固定一个复〔?〕群的有限维表示，一个 n 维表示，这些就是你的 Galois 群的 n 维表示。

**[00:34:03–00:34:33]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

> So those are the kind of nuggets of truth and beauty that control the theory of automorphic forms. So in other words, what it's saying is that this random collection of numbers, these eigenvalues of Hecke operators, all somehow magically coherent to this global beautiful object of representation of the Galois group. The way they appear is as the eigenvalues of Frobenius. So you have this and you have the Frobenius conjugacy class at P. This is going to give my semi-simple conjugacy class.

所以这些就是控制自守形式理论的真理与美的金块。换句话说，它说的是，这堆随机的数，这些 Hecke 算子的本征值，全都以某种方式神奇地凝聚成这个全局的、美丽的对象：Galois 群的表示。它们出现的方式是 Frobenius 的本征值。所以你有这个，你有 p 处的 Frobenius 共轭类。这将给出我的半单共轭类。

**[00:34:33–00:35:05]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

> Okay, so that's on some detail that, not detail, that's the mechanism. But let's just try to look at this from a distance. This is trying to relate my cohomology of these arithmetic locally symmetric spaces to some spaces of Galois representations. Okay, so let's...

好，所以那是关于一些细节，不，不是细节，那是机制。但让我们试着从远处看这个。这是试图把我这些算术局部对称空间的上同调与 Galois 表示的某些空间联系起来。好，那么让我们……

**[00:35:05–00:35:42]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

> Let me try to kind of paraphrase that a little more. Any questions so far? The rough flavor of this correspondence? Yes? Right, so I'm going to be looking at some, so they're going to have to do with what's happening at the real place, so not a archimedean place that I'm not kind of being very careful about. So I have to treat our archimedean place a little separately, but yeah.

让我试着把这再意译一下。到目前为止有问题吗？这个对应的大致味道？请讲？对，所以我会看某些……它们将与实处境发生的事情有关，也就是 archimedean 处，对此我不打算很小心。所以我得把 archimedean 处稍微分开处理，但是，是。

**[00:35:44–00:36:15]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

> Okay, so, but really, I mean, maybe I'd like to think, I'm not going to pay very close attention to that. I'm going to think of all this collection of automorphic forms that happen to appear in some cohomology group, and I'm going to label them in terms of Galois representations. Now, maybe a way to phrase this, now, you might say I've gone, I seem to have gone very far from some of my quantum mechanics analogy, so let me kind of paraphrase the Galois side in a way that sounds a little more quantum mechanics-y.

好，但是真的，我是说，也许我想，我不会太仔细关注那个。我会想所有这些恰好出现在某个上同调群中的自守形式的集合，我会用 Galois 表示来标记它们。现在，也许一种表述方式，现在，你可能会说我已经走得很远，我似乎已经离我的某些量子力学类比很远了，所以让我以听起来更像是量子力学的方式，把 Galois 侧意译一下。

**[00:36:16–00:36:48]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

> And so roughly what I'd like to say, so what am I doing is I'm saying that automorphic forms, and again, the automorphic forms from now on will always mean these algebraic ones. I'm not going to ever talk about anything else. So roughly speaking, this vector space is of automorphic forms. So for example, the cohomology of my local symmetric space, the vector space built out of these, what I'm doing is roughly identifying it

所以大致我想说的是，我在做什么呢，我是说自守形式，再说一次，从现在起自守形式永远指这些代数的。我不会再讲别的。所以粗略地说，这个向量空间是自守形式的。所以例如，我的局部对称空间的上同调，由这些构造出的向量空间，我在做的是大致把它识别为

**[00:36:48–00:37:19]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

> With holomorphic functions, or algebraic functions, of Galois representations. So what I'm trying to get at is some kind of picture. Roughly, I'm saying some kind of Dirac cohomology of my space G is getting related to, if you'd like, something that you might call like a Dolbeault cohomology, or if you'd like a 0q0 star cohomology.

Galois 表示的纯函数，或者代数函数。所以我想得到的是某种图景。粗略地说，我说我空间 G 的某种 Dirac 上同调正在被与，如果你愿意，你可以称为 Dolbeault 上同调的东西联系起来，或者如果你愿意，一个〔?〕上同调。

**[00:37:19–00:37:51]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

> Of some space, and let me call it, just give it notation, let me call Loc_G, this is going to be my space of Galois representations. So loc is standing in for local system. This is also called the space of Langlands parameters. So I want here to get an isomorphism of vector spaces, rather than just a collection of basis elements matching. And so here I'm going to think about this as

某个空间的。让我叫它，给它个记号，让我叫它 Loc_G，这将是我的 Galois 表示的空间。所以 loc 代表局部系统。这也叫作 Langlands 参数的空间。所以这里我想得到向量空间的同构，而不只是一组基元素相匹配。所以这里我要把这想成

**[00:37:51–00:38:18]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

> If you like some kind of de Rham quantum mechanics and some kind of Dolbeault quantum mechanics, this is kind of an A-type supersymmetric quantum mechanics, and this is kind of a B-type supersymmetric quantum mechanics, are getting identified. And just the use of the letters A and B is somehow vaguely supposed to recall mirror symmetry. Okay, so that's not a, this is very, very, I don't know, maybe gone beyond the realm of being useful as a way of trying to encode things.

如果你愿意，某种 de Rham 量子力学和某种 Dolbeault 量子力学，这是某种 A 型超对称量子力学，而这是某种 B 型超对称量子力学，它们正在被等同起来。而仅仅用字母 A 和 B，就模糊地意在让人想起镜像对称。好，所以那不是——这非常非常，我不知道，也许已经超出了作为编码事物方式的有用范围。

**[00:38:18–00:38:47]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

> But where do I want to go with this? I want to say that thinking about theory of automorphic forms as just the quantum mechanics on this space is missing kind of much of the story. What I'd like to propose is a richer paradigm for the theory of automorphic forms. I'd like to think about all of the structures that we've seen as encoded in physics, but I'm going to have to leave the world of quantum mechanics and I'm going to have to go into a world of higher dimensional quantum field theory.

但这要走向哪里？我想说，把自守形式理论仅仅想成这个空间上的量子力学，漏掉了故事的一大部分。我想提出的是一个更丰富的自守形式理论范式。我想把所有我们见过的结构想成编码在物理中的，但我将不得不离开量子力学的世界，进入更高维量子场论的世界。

**[00:38:47–00:39:18]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

> And so the kind of idea is I'm going to replace the theory of automorphic forms. I'm going to think about this as having to do with something I'll call A sub G, which will be some version of, I'll try to explain what I mean by these words roughly, three plus one dimensional topological quantum field theory, arithmetic topological quantum field theory, whatever that means. The theory of Galois representations will be some,

所以这类想法是，我要替换自守形式理论。我要把这想成与某个我将称为 A_G 的东西有关，它将是某种版本的，我会试着粗略解释这些词的意思，三维加一维拓扑量子场论、算术拓扑量子场论，不管那是什么意思。Galois 表示的理论将是某种……

**[00:39:18–00:39:38]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

> Similar such beast. And the Langlands program will be a duality in the physics sense, an equivalence of two different field theories. So I want to try to explain that all the structure we saw up until now, and a lot more, can be encoded in this paradigm. Yes?

类似的这样的东西。而 Langlands 纲领将是物理意义上的对偶，两个不同场论的等价。所以我想试着解释，我们到目前为止看到的所有结构，以及更多，都能编码在这个范式中。请讲？


## §6 Kapustin–Witten 与电磁对偶：这条路线与几何 Langlands 的关系

**[00:39:38–00:40:08]** §6 Kapustin–Witten 与电磁对偶：这条路线与几何 Langlands 的关系 · 引子

> So this is then completely different from the Kapustin-Witten approach, which also has very similar types of duality using mirror symmetry? That's a great question. In fact, I want to claim it's the same. This is the topic I'd like to explain. Kapustin-Witten famously beautifully explained in 2008 how to think of the Geometric Langlands Program, which is a story about Riemann surfaces with no number theory.

那么这个就和 Kapustin–Witten 的方法完全不同吗？后者也有非常类似的利用镜像对称的对偶？这是个好问题。事实上，我想声称这是同一回事。这就是我想解释的题目。Kapustin–Witten 在 2008 年著名而漂亮地解释了如何把几何 Langlands 纲领想成——那是一个关于 Riemann 曲面、没有数论的故事。

**[00:40:08–00:40:31]** §6 Kapustin–Witten 与电磁对偶：这条路线与几何 Langlands 的关系 · 引子

> They explain how the structures in the Geometric Langlands Program fit in very beautifully in studying four-dimensional gauge theory. What I'd like to do is basically I'm going to take the point of view that there's the same exact four-dimensional grade theory, but I'm going to be feeding into it new inputs. Instead of feeding into it two-manifolds, three-manifolds, four-manifolds, I'm going to be feeding it into new beasts like number fields.

他们解释了几何 Langlands 纲领中的结构如何极其漂亮地嵌入四维规范理论的研究中。我想做的基本上是，我采取这样的观点：有同一个完全相同的四维规范理论，但我要向它输入新的输入。不是输入二维流形、三维流形、四维流形，我给它输入像数域这样的新东西。

**[00:40:31–00:41:03]** §6 Kapustin–Witten 与电磁对偶：这条路线与几何 Langlands 的关系 · 引子

> Why that's a reasonable thing to do, I'll try to convince you a little bit. But the idea is that this is really the Kapustin-Witten picture, extended from honest manifolds to mythical arithmetic beasts. Do I have a rigorous mathematical definition of this? No. The idea is going to be, I'm going to use the Kapustin-Witten picture for Geometric Langlands as a paradigm for the entire Langlands Program. So if you like this distinction people make between Geometric Langlands and Arithmetic Langlands, I think it sort of should be crossed out. It's a single subject, evaluated in different regimes.

为什么这是合理的事，我会试着说服你们一点。但这个想法是，这真的是 Kapustin–Witten 的图景，从真正的流形扩张到神话般的算术怪兽。我对此有严格的数学定义吗？没有。这个想法将是，我把用于几何 Langlands 的 Kapustin–Witten 图景当作整个 Langlands 纲领的范式。所以如果你喜欢人们做的几何 Langlands 和算术 Langlands 之间的区分，我认为它多少应该被划掉。它是一个单一的主题，在不同体制下求值。

**[00:41:03–00:41:31]** §6 Kapustin–Witten 与电磁对偶：这条路线与几何 Langlands 的关系 · 引子

> That's the message. Okay, thank you. Okay. And this duality, as Kapustin-Witten explained, this is a version of electric-magnetic duality for four-dimensional gauge theories. So that's the title of my talk. Maybe this is the wrong picture for electric-magnetic duality. This is just a prism. But we're going to have two sides. This is kind of going to have magnetic phenomena. This is going to have electric phenomena.

这就是信息。好，谢谢。好。而这个对偶，正如 Kapustin–Witten 解释的，是四维规范理论的电磁对偶的一个版本。所以这就是我报告的标题。也许这对电磁对偶来说是错误的图。这只是一个棱镜。但我们会有两侧。这一侧大概会有磁现象。这一侧会有电现象。

**[00:41:32–00:41:52]** §6 Kapustin–Witten 与电磁对偶：这条路线与几何 Langlands 的关系 · 引子

> We've kind of broken the symmetry in some sense. So this side will only have magnetic type questions that you can ask. This side will only have electric type questions. But we kind of use that as a kind of a structure for how we're going to think about this language correspondence. Yes?

某种意义上，我们已经打破了对称。所以这一侧只会有你可以问的磁类型的问题。这一侧只会有电类型的问题。但我们就把它用作我们思考这个 Langlands 对应的一种结构。请讲？

**[00:41:56–00:42:26]** §6 Kapustin–Witten 与电磁对偶：这条路线与几何 Langlands 的关系 · 引子

> Well, there definitely is a connection with, well, let's put it, you know, a precise statement is if I'm studying, there's an, I'll try to say a little bit what I mean by these A sub G and B sub G in the classical, classical is the wrong word, say in the Kapustin-Witten setting. And they're studying a super, super max, I mean, super Yang-Mills theory. If my group G is U(1), it'll be a supersymmetric extension of Maxwell theory. So the electric-magnetic duality, the kind of, if you like, symmetry of

嗯，肯定有联系，嗯，这么说吧，你知道，一个精确的陈述是，如果我在研究，有一个，我会试着说一点我所说的这些 A_G 和 B_G 在经典——经典是错的词——比方说在 Kapustin–Witten 设置里是什么意思。他们在研究一个超，超 max，我是说，超 Yang–Mills 理论。如果我的群 G 是 U(1)，它将是 Maxwell 理论的超对称扩张。所以电磁对偶，那种，如果你愿意，对称性，

**[00:42:26–00:42:54]** §6 Kapustin–Witten 与电磁对偶：这条路线与几何 Langlands 的关系 · 引子

> Classical Maxwell theory and also quantum Maxwell theory is going to be on this board. What I'm, but except that I'm going to, rather than studying electricity and magnetism on ordinary space-time, we're going to kind of imagine that we can study electricity and magnetism on like the spectrum of the integers. And so that, and that should be class field theory. That's this interpretation. So class field theory becomes the theory of electric magnetic duality over the, over a number field.

经典 Maxwell 理论和量子 Maxwell 理论，将会在这块黑板上。我要，但除了我要，与其在普通时空上研究电和磁，我们将想象我们可以在类似整数的谱上研究电和磁。所以那，那应该是类域论。这就是这个解释。所以类域论变成数域上的电磁对偶理论。

**[00:42:55–00:43:35]** §6 Kapustin–Witten 与电磁对偶：这条路线与几何 Langlands 的关系 · 引子

> And the Langlands Program becomes a theory of non-abelian S-duality, again, in the setting of a number field. So again, it's a caricature. I'm not claiming, again, that I can define a gauge theory, supersymmetric gauge theory, on arithmetic manifold. But it's going to be a way of thinking, which I'm trying to convince you is a useful way of thinking. OK, other questions? OK, so what I'd like to do next is figure out,

而 Langlands 纲领变成非 Abel S 对偶的理论，同样是在数域的设置中。所以这又是一个漫画。我并不声称，同样，我能在算术流形上定义一个规范理论、超对称规范理论。但这将是一种思考方式，我正试图让你们相信这是一种有用的思考方式。好，其他问题？好，那么我接下来想做的是弄清楚，

**[00:43:35–00:44:08]** §6 Kapustin–Witten 与电磁对偶：这条路线与几何 Langlands 的关系 · 引子

> 530? 520? Oh, oh, okay. That was optimistic. Yeah, no, no, I don't want to get in the way of wine. So I go to five. That might help. Yeah. Okay, so I'll go to five. Okay, so let's do a change of gear. And I want to give you a rough, well, you probably can tell by now that everything's going to be rough. Rough sketch.

530？520？哦，哦，好。那太乐观了。是，不，不，我不想挡了喝酒的路。那我讲到五点。那可能有帮助。是。好，那我讲到五点。好，那我们换个挡。我想给你们一个粗略的，嗯，你们现在大概能看出来，一切都会是粗略的。粗略的草图。


## §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT

**[00:44:08–00:44:38]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

> What do I mean by a topological quantum field theory? What is the structure of the topological quantum field theory that I'm going to use, that I'm going to try to get inspired by? So this is a version of the kind of a Atiyah–Segal formalism for quantum field theory. So the quantum field theory, I'm not going to give the full definition of the structure. This is something that has a very well-defined mathematical theory.

我说的拓扑量子场论是什么意思？我将使用、我将试图从中获得灵感的拓扑量子场论的结构是什么？所以这是量子场论的某种 Atiyah–Segal 形式主义的一个版本。所以这个量子场论，我不打算给出结构的完整定义。这是一个有非常明确数学理论的东西。

**[00:44:38–00:45:10]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

> So it's a representation, a topological quantum field theory Z is going to be a representation of a bordism category. Of a bordism category, and maybe there's some words like higher that we'll skip. I'm going to study manifolds made out of manifolds of dimension at most N.

所以它是一个表示，一个拓扑量子场论 Z 将是某个配边范畴的一个表示。某个配边范畴的，也许还有一些像“高阶”这样的词我们会跳过。我要研究由维数至多 N 的流形组成的流形。

**[00:45:11–00:45:33]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

> So what do I mean by representation? I just mean we're going to attach invariants to manifolds and we're going to have structure coming from bordisms, morphisms coming from bordisms. So the first ingredient you might get out of this is that if given N-manifolds, so let's have a compact N-manifold.

那么我说的表示是什么意思？我只是说我们要给流形附上不变量，并且我们会从配边得到结构，从配边得到态射。那么你可能从中得到的第一样东西是，如果给定 N 维流形，那么设有一个紧 N 维流形。

**[00:45:33–00:46:05]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

> I might attach to a compact manifold a complex number. That'll be the partition function. So I think of the partition function of a topological field theory and dimensions as attaching numbers to manifolds in a way that's multiplicative. This joint union goes to product. So that's the first piece of data. In fact, this piece of data will not appear again in my talks. These, well, until the end.

我可以给一个紧流形附上一个复数。那将是配分函数。所以我把拓扑场论的配分函数、在顶维，想成以乘法的方式给流形附上数。这个不交并映到乘积。所以这是第一份数据。事实上，这份数据在我的报告里不会再出现。这些，嗯，直到最后。

**[00:46:05–00:46:35]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

> These partition functions are very notoriously hard to define mathematically. Algebraically, these essentially will never be defined in algebraic formalism I use. These will require some kind of analysis to define in the cases where they exist. In some cases, they just won't exist. So all the structure that I'm going to talk about will be really the structure that lives in lower dimensions. This is extremely interesting, but this is going to be hard and not part of algebra. So what can I do? Well, if I could look at N-1 manifolds,

这些配分函数出了名地在数学上很难定义。在代数上，这些在我使用的代数形式主义里基本上永远不会被定义。在它们存在的情形下，需要某种分析来定义它们。在某些情形下，它们根本不存在。所以我将要讲的所有结构，真的将是生活在更低维的结构。这极其有趣，但这将很难，而且不属于代数的一部分。那我能做什么？那么，如果我能看 N−1 维流形，

**[00:46:36–00:47:05]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

> So here I had manifold M and I had a number Z of M. That was a complex number. Given an N-1 manifold, again under disjoint union, we're going to attach them now a vector space under tensor product. So there's going to be, if you'd like, this is some version of the Hilbert space, but we're doing topological field theory, so we're not really going to have Hilbert spaces, just vector spaces.

所以这里我有流形 M，我有 M 的一个数 Z(M)。那是一个复数。给定一个 N−1 维流形，同样在不交并下，我们现在给它附上一个向量空间，在张量积下。所以会有，如果你愿意，这是 Hilbert 空间的某种版本，但我们在做拓扑场论，所以我们不会真的有 Hilbert 空间，只是向量空间。

**[00:47:05–00:48:07]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

> Complex vector spaces. And the disjoint union will go to the tensor product. So I think of this as the quantizing the theory for fixed time. It's a Hilbert space of states for fixed time. Now, how do these two pieces of data interact? One way to put them together is that if I give you, if m is n minus, If M is an N-manifold, and here I have an N-1 manifold with boundary, these two pieces should track the partition function on a manifold with boundary, rather than being a number, it's going to be a vector in the vector space that I attach to its boundary. So it's kind of a relative version of the partition function. So if I have a manifold with boundary, I don't get a number out of it, I get some kind of functional, if you'd like, on boundary fields, which is an element of the vector space attached to the boundary.

复向量空间。而不交并将映到张量积。所以我把它想成为固定时间量子化理论。它是固定时间状态的 Hilbert 空间。现在，这两份数据如何相互作用？把它们放在一起的一种方式是，如果我给你，如果 m 是 n 减……如果 M 是一个 N 维流形，而这里我有一个带边界的 N−1 维流形，这两份数据应该追踪带边界流形上的配分函数，不是一个数，而是我给其边界附上的向量空间里的一个向量。所以它是配分函数的一种相对版本。所以如果我有一个带边界的流形，我从中得不到一个数，我得到某种，如果你愿意，边界场上的泛函，它是附在边界上的向量空间的一个元素。

**[00:48:07–00:49:07]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

> Now I'm not being very careful about orientations. If I'm doing an oriented field theory, maybe the better way to phrase this structure is just to say functoriality for bordisms. So what does that mean? That means that rather than draw that picture, I could draw the picture of an N-manifold M Which is a bordism between kind of ingoing and outgoing parts of the boundary. Then I can think of the partition function of M is now in general going to be a map from the vector space attached to the incoming part of the boundary to the map to the vector space attached to the outgoing boundary. And these should compose under bordisms. So it's really a functor out of a bordism category.

现在我不太小心定向。如果我在做一个定向场论，也许表述这个结构的更好方式就是配边的函子性。那是什么意思？意思是，与其画那幅图，我可以画一个 N 维流形 M 的图，它是边界入射部分和出射部分之间的配边。那么我可以想，M 的配分函数一般将是从边界入射部分所附向量空间到边界出射部分所附向量空间的映射。而这些应该在配边下复合。所以它真的是一个从配边范畴出发的函子。

**[00:49:08–00:49:39]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

> And I guess you're not allowed to talk about TFT without drawing a pair of pants, so here's a pair of pants. So here, this kind of defines a multiplication. You can think of this as defining multiplication of the vector space attached to this circle. OK, so in particular, now physically, what is this about? This is expressing locality of the partition function. It's saying that I can calculate the partition function by cutting my space into pieces. So in other words, if I want to evaluate the partition function

我想，不谈 TFT 就不许不画一条裤子，所以这里是一条裤子。那么这里，这大致定义了一个乘法。你可以把这想成定义了附在这个圆上的向量空间的乘法。好，所以特别是，从物理上，这是关于什么？这是在表达配分函数的局域性。它说的是，我可以通过把空间切成碎片来计算配分函数。换句话说，如果我想计算配分函数

**[00:49:39–00:50:09]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

> Of a manifold M, I can cut it up along some N here into two pieces, M1 and M2, and then I can evaluate the partition function of M as a kind of a pairing between two vectors, or a vector and a covector. Again, I'm not being careful about orientations. I can think about a pairing that's happening inside of the vector space attached to this common boundary.

一个流形 M 的，我可以沿着这里的某个 N−1 把它切成两块，M1 和 M2，然后我可以把 M 的配分函数计算为两个向量之间的一种配对，或者一个向量和一个余向量之间的配对。同样，我不太小心定向。我可以想这是发生在附在这个公共边界上的向量空间内部的一种配对。

**[00:50:09–00:50:33]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

> So it's a way of cutting up these numbers, kind of a relative version of these numbers. I have two vectors here. I take an inner product of those vectors, and I get the number associated with the manifold. So that's a strong version of locality. If you think about these axioms a little bit, you get various formulas. So for example, if you take a manifold and cross it with a circle,

所以这是切开这些数的一种方式，这些数的某种相对版本。我这里有两个向量。我取这些向量的内积，就得到与流形关联的数。所以这是一种强版本的局域性。如果你稍微想想这些公理，你会得到各种公式。所以例如，如果你取一个流形，把它与一个圆作笛卡尔积，

**[00:50:34–00:51:07]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

> Think about cutting up N across a circle, then you'll find that this number is actually the dimension of the vector space associated to N. So in particular, if my field theory really gives me numbers on top-dimensional manifolds, then the vector spaces I get all have to be finite-dimensional. Unfortunately, in essentially all the examples of interest in four dimensions, you don't get finite-dimensional vector spaces of states. Like in gauge theory, essentially this never happens, so you're not really going to get numbers in this kind of, into, attached to top-dimensional manifolds satisfying this formalism.

想想把这个 N 沿一个圆切开，那么你会发现这个数其实是与 N 关联的向量空间的维数。所以特别是，如果我的场论真的在顶维流形上给我数，那么我得到的向量空间都必须是有限维的。不幸的是，在四维中几乎所有有趣的例子里，你都得不到有限维的状态向量空间。比如在规范理论里，这基本上从不发生，所以在这种满足这套形式主义的顶维流形上，你真的不会得到数。

**[00:51:08–00:51:43]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

> OK, but that's the rough Atiyah–Segal picture. Everyone's OK with that? So where does it get richer? This still doesn't feel like enough to capture all the story I was telling you before. So where am I going to get more structure out of this? And there's kind of two related ways of extending this, to extend this TFT formalism to get more structure.

好，但这是大致的 Atiyah–Segal 图景。大家都没问题吗？那么它在哪里变得更丰富？这仍然感觉不足以捕获我之前给你们讲的全部故事。那么我要从哪里从这个中得到更多结构？有两种相关的扩展方式，扩展这个 TFT 形式主义以得到更多结构。

**[00:51:43–00:52:15]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

> There are two ways, one that I guess the algebraists like more and one that I think the physicists should probably like more. So the more algebraic way is what goes by the name of extended topological field theory. And the extension here means I'm going to look at lower dimensional manifolds. I'm going to keep the same picture here, the same cut and paste idea, but if you'd like, change all my M's to N's. I don't know, change my letters.

有两种方式，一种我想代数学家更喜欢，另一种我认为物理学家大概更应该喜欢。更代数的方式就是所谓扩张拓扑场论。这里的扩张意味着我要看更低维的流形。我在这里保留同样的图景，同样的剪贴想法，但如果你愿意，把我所有的 M 换成 N。我不知道，换我的字母。

**[00:52:15–00:52:45]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

> So what do I mean by changing my letters? So suppose that we have an N-1 manifold. You might want a locality rule that lets you figure out the Hilbert space on an N-1 manifold for more local pieces. So a quantum field theory should be sort of fully local. It should be able to cut down to arbitrary small chunks of spacetime. And that means I should have a rule to figure this vector space associated with this whole manifold by two contributions associated with the two parts.

那么我说的换字母是什么意思？假设我们有一个 N−1 维流形。你可能想要一个局域性规则，让你能从更局部的片断弄清楚 N−1 维流形上的 Hilbert 空间。所以一个量子场论应该是某种完全局域的。它应该能切到任意小的时空块。那意味着我应该有一个规则，用与两部分关联的两个贡献来弄清楚与整个流形关联的这个向量空间。

**[00:52:45–00:53:14]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

> Evaluated in something that I attach to an N-2 manifold. So the same kind of formula. So I need Z of PN-2, something that can spit out vector spaces from two things. That's what a category is. A category is a machine that gives you, you know, given a bunch of labels, it spits out vector space, namely the Hom spaces. So what you're really doing in extended TFT, this is an idea due to...

在某个我附在 N−2 维流形上的东西里取值。所以是同一种公式。所以我需要 Z(P_{N-2})，某种能从两样东西里吐出向量空间的东西。范畴就是这样的东西。范畴是一台机器，你知道，给定一堆标签，它吐出向量空间，也就是 Hom 空间。所以你在扩张 TFT 里真正做的，这是一个 idea，归功于……

**[00:53:14–00:53:46]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

> Many people, including Ruth Lawrence and Dan Freed, Baez and Dolan and others, is that you can formalize this as a saying that I should go from N-2 manifolds, I should keep going. I can take N-2 manifolds and attach to them, now before I had Hilbert spaces, now I should attach to them categories, maybe with some kind of multiplicativity rule. So I keep going, and this is a way of expressing the cut and paste of the theory.

许多人，包括 Ruth Lawrence 和 Dan Freed、Baez 和 Dolan 等人，说的是你可以把它形式化为：我从 N−2 维流形出发，我应该继续下去。我可以取 N−2 维流形并把它们附上——之前我有 Hilbert 空间，现在我应该给它们附上范畴，也许带有某种乘法规则。所以我继续下去，这是表达理论剪贴的一种方式。

**[00:53:46–00:54:17]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

> So, for example, if I have an N-1 manifold with boundary, rather than getting a vector space for it, I should get an object in the category attached to the boundary. This is now a category, this is now an object. So that's the relative version of the vector space. And you can imagine going, you know, keep going, maybe you, I don't know if you want to or not, but you can imagine this formalism. This is what goes by the name of extended TFT.

所以例如，如果我有一个带边界的 N−1 维流形，与其得到它的一个向量空间，我应该得到附在边界上的范畴中的一个对象。现在这是一个范畴，现在这是一个对象。所以这是向量空间的相对版本。你可以想象继续，你知道，继续下去，也许你，我不知道你想不想，但你可以想象这个形式主义。这就是扩张 TFT 的名字所指的是什么。

**[00:54:17–00:54:47]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

> This, I think, doesn't tend to be the natural thing, the way physicists think about this. You can phrase this in a physics language. These are like, this category is the category of boundary conditions and the dimensional reduction of your n-dimensional theory on your n-2 manifold. But let me not try to convince people that this is a physically meaningful notion, but let me rather give you one other thing that is extremely natural from physics, and I'll end with that. Another very closely related structure

这个，我想，往往不是物理学家思考这件事的自然方式。你可以用物理语言来表述这个。这些东西像是，这个范畴是边界条件的范畴，以及你的 n 维理论在你的 n−2 维流形上的维数约化。但让我不要试图说服人们这是一个物理上有意义的概念，而让我给你们另一个从物理上极其自然的东西，我以那个结尾。另一个非常密切相关的结构


## §8 缺陷、局部算子的对易性与问答

**[00:54:47–00:55:19]** §8 缺陷、局部算子的对易性与问答 · 正文

> Now, one thing that is extremely important in physics is the study of defects. So in some, I think I heard a talk of Seiberg, where he tried to say that the main thing you do with the quantum field theory in some sense is the collection of, he says he doesn't know what a quantum field theory is, but to the extent he does, the study of defects of various dimensions is kind of a lot of what gives the field theory its structure. And so we're going to take this quantum field theory, Z, an n-dimensional quantum field theory,

现在，物理中极其重要的一件事是对缺陷的研究。所以某种程度上，我想我听过 Seiberg 的一个报告，他试图说，你用量子场论做的主要事情在某种意义上是一族……他说他不知道量子场论是什么，但就他所知，研究各种维度的缺陷，大致是给场论赋予结构的一大部分。所以我们要取这个量子场论，Z，一个 n 维量子场论，

**[00:55:19–00:55:48]** §8 缺陷、局部算子的对易性与问答 · 正文

> And we're going to allow, if you like, I'd say it has, or we're going to allow it to have, various extended objects, as also has appeared today. Extended objects living in, there are kind of various beasts that live on this quantum field theory of different dimensions. So you can think about this as taking a field theory and allowing special stuff to happen at special places. These are going to be my defects. So I'm going to think of, you know, really a material and there's some kind of,

我们要允许，如果你愿意，我会说它拥有，或者说我们要允许它拥有各种延展对象，就像今天也出现过的。这些延展对象生活在这个量子场论中，有各种不同维度的东西生活在上面。所以你可以把这想成取一个场论，并允许特殊的东西在特殊的地方发生。这些将是我的缺陷。所以我要想，你知道，真的是一种材料，有某种……

**[00:55:48–00:56:18]** §8 缺陷、局部算子的对易性与问答 · 正文

> Physical defects, something weird and different and interesting that happens at some locus. So mathematically that means that I'm going to study my quantum field theory, I'm going to study my manifolds, but I'm going to extend the picture. You can still formalize it in the same axiomatic language, but instead of attaching an invariant just to a manifold M, I can attach, I just found green chalk, which is probably a bad idea, but...

物理缺陷，某种在某个轨迹上发生的怪异、不同且有趣的东西。所以数学上这意味着我要研究我的量子场论，我要研究我的流形，但我要扩展这个图景。你仍然可以用同样的公理语言把它形式化，但与其只给一个流形 M 附上一个不变量，我可以附上——我刚找到绿粉笔，这大概是个坏主意，但……

**[00:56:18–00:56:47]** §8 缺陷、局部算子的对易性与问答 · 正文

> Suppose I have, and I also don't know how to draw a knot, which is one of those terrible things that you know I'm not a topologist, but anyway, you can attach a picture, an invariant, not just to a manifold, but to a manifold together with an embedded manifold of some lower dimension. So this is an example of a line defect. So green is here, my green is going to be the name of a line defect.

假设我有，而且我也不会画纽结，这是那些糟糕的事情之一，你知道我不是拓扑学家，但无论如何，你可以附上一幅图、一个不变量，不只是给一个流形，而是给一个流形连同某个低维的嵌入流形。所以这是线缺陷的一个例子。所以这里是绿色，我的绿色将是一个线缺陷的名字。

**[00:56:47–00:57:17]** §8 缺陷、局部算子的对易性与问答 · 正文

> It's a label of something that can happen on a one-manifold in M. So I can take this formalism and extend it from just plain old manifolds to manifolds equipped with an embedded submanifold marked by the letter green. I guess it's not a letter. The color green. And that defines a defect. So a function like this together with, for manifolds with an embedded one-manifold, that's the data of a defect. And you can have a defect of every single dimension. So the most important in physics are

它是在 M 中的一维流形上可以发生的某事的标记。所以我可以取这个形式主义，把它从普通流形扩展到装备了一个被标记为字母 green 的嵌入子流形的流形。我想它不是字母。绿色这个颜色。那就定义了一个缺陷。所以像这样的一个函数，连同对于带有嵌入一维流形的流形，那就是一个缺陷的数据。而且你可以有每一个维度的缺陷。所以物理中最重要的

**[00:57:17–00:57:49]** §8 缺陷、局部算子的对易性与问答 · 正文

> Local operators. So for example, I could study a manifold M, and I could study a local operator, which is some defect that happens at a point. It's a zero-dimensional defect. I could study a manifold with a distinguished point and ask, what measurements are you allowed to do in your quantum field theory at a point of spacetime? So those are local operators. Or if your manifold was closed, you could think of this as an expectation value of a local operator. Rather than getting a number for just plain M,

局域算子。所以例如，我可以研究一个流形 M，我可以研究一个局域算子，它是某件在一个点发生的缺陷。它是一个零维缺陷。我可以研究一个带有一个被标记点的流形，问，在你的量子场论里，你在时空的一个点可以做什么测量？所以这些就是局域算子。或者如果你的流形是闭的，你可以把这想成一个局域算子的期望值。与其只对普通的 M 得到一个数，

**[00:57:49–00:58:21]** §8 缺陷、局部算子的对易性与问答 · 正文

> I get a number for M together with green at a particular point. That's expectation value of this operator. So that's going to be an extension of a structure on the field theory. And let me just draw one picture just to explain one. So one of the nice things about these defects is that they define algebras and they tend to define commutative algebras. So let me just draw, let's just draw, for example, the case of local operators.

我得到对带有某个特定点处绿色的 M 的一个数。那是这个算子的期望值。所以这将是对场论上一个结构的扩展。让我画一幅图来解释一个。所以这些缺陷的一件好事是，它们定义代数，而且它们往往是定义交换代数的。所以让我画，就画，例如，局域算子的情形。

**[00:58:21–00:58:49]** §8 缺陷、局部算子的对易性与问答 · 正文

> If I have, here's my N-1 manifold, and I'm drawing N cross time interval. And suppose someone gave you, I need more colors, someone gave you a bunch of local operators. I have one called green and one called yellow. And I want you to apply those operators. So here I have the Hilbert space. So before drawing anything, I have the map from Z of N to Z of N, which is the identity map.

如果我有，这里是我的 N−1 维流形，我画 N 叉乘时间区间。假设有人给你，我需要更多颜色，有人给你一堆局域算子。我有一个叫绿色，一个叫黄色。我想让你应用这些算子。所以这里我有 Hilbert 空间。所以在画任何东西之前，我有从 Z(N) 到 Z(N) 的映射，它是恒等映射。

**[00:58:49–00:59:20]** §8 缺陷、局部算子的对易性与问答 · 正文

> The cylinder just gives identity. There's no time evolution in topological quantum field theory. Okay, so that's identity. But now, suppose I give you a green at some particular point x. That's a new map. There's a map given by the operator green. That's what the field theory spits out. On the other hand, someone else could give you the map of the operator yellow. So I put green at this point, yellow at this point, and this gives me what you might call the composition of the operator green and yellow.

柱体只给出恒等映射。在拓扑量子场论里没有时间演化。好，所以那是恒等。但现在，假设我在某个特定点 x 给你一个绿色。那是一个新的映射。有一个由算子绿色给出的映射。那就是场论吐出来的东西。另一方面，另一个人可以给你算子黄色的映射。所以我把绿色放在这个点，黄色放在这个点，这给我你可以称为算子绿色和黄色的复合。

**[00:59:22–00:59:51]** §8 缺陷、局部算子的对易性与问答 · 正文

> But what's cool is that as long as this picture is more than one-dimensional, because everything is topological, I can continuously vary these operators and just move them around each other. So I didn't really ever say exactly what I meant by topological. Topological will mean that everything I calculate will be locally constant as I vary over configuration spaces. As I move around the configuration space of these two points,

但酷的是，只要这幅图超过一维，因为一切都是拓扑的，我可以连续地变化这些算子，把它们互相绕着移动。所以我其实从没确切说过我所说的拓扑是什么意思。拓扑将意味着，当我在位形空间上变化时，我计算的一切都是局部常值的。当我在这些两个点的位形空间上移动时，

**[00:59:51–01:00:32]** §8 缺陷、局部算子的对易性与问答 · 正文

> The number I get, or the operator I get, will vary in a locally constant way. Because I can just rotate these operators around each other, green times yellow is going to be equal Equal to yellow times green. So that's the magic of field theory. In quantum field theory, you have lots of defect operators, but once you have enough room from them to move around each other, they give you commuting operators. And so that's going to be, if you'd like, where the commutativity of Hecke operators comes from at some level. So my time is up. What I'd like to do next time, I'd like to try to, and probably the next two times, try to go through a particular idea of a field theory, these A and B theories, try to tell you roughly what they are.

我得到的数，或者我得到的算子，将以局部常值的方式变化。因为我可以就把这些算子互相绕着转，绿色乘黄色将等于等于黄色乘绿色。所以这就是场论的魔法。在量子场论中，你有很多缺陷算子，但一旦你有足够的空间让它们互相绕行，它们给你对易的算子。所以如果你愿意，这就是 Hecke 算子的对易性在某个层面的来源。我的时间到了。我下次想做的是，我想试着，大概接下来两次，试着过一遍一种特定的场论想法，这些 A 理论和 B 理论，试着粗略告诉你们它们是什么。

**[01:00:32–01:01:13]** §8 缺陷、局部算子的对易性与问答 · 正文

> What I'd like to go through the rest of the week, in fact, go through operators of dimensions 0, 1, 2, and 3, and explain how they correspond to known phenomena and less known phenomena in the Langlands Program. Thank you. Thanks a lot, David. Do we have any questions? Maybe I have a short question. So, okay, so we have this connection to Kapustin-Witten and so on, but there is this other, like in 2D CFT, Frenkel has a picture of geometric Langlands. Is that somehow...

我想在接下来这周过一遍的，其实，是过一遍维数 0、1、2、3 的算子，并解释它们如何对应于 Langlands 纲领中已知的现象和不太知名的现象。谢谢。非常感谢，David。我们有提问吗？也许我有一个短问题。那么，好，我们有这个与 Kapustin–Witten 等等的联系，但还有另一个，比如在二维 CFT 中，Frenkel 有一个几何 Langlands 的图景。那在某种意义上是……

**[01:01:13–01:01:56]** §8 缺陷、局部算子的对易性与问答 · 正文

> Part of this, or is that a completely different story? No, it's related. I mean, it's somehow they, that, those aspects, I mean, somehow, what to say, physically, you, the story that appears in the work of Feigin–Frenkel and Beilinson–Drinfeld and so on, About critical level, it fits a little more naturally, not in 4D super Yang-Mills, but in the 6D superconformal, this (2,0) superconformal field theory, which is closely related. It fits a little more naturally there. You can express the things that they're doing inside of the Kapustin-Witten picture, but the Kapustin-Witten picture doesn't kind of pick them out. It doesn't tell you this is a cool thing to do. The 6D theory...

这是它的一部分，还是一个完全不同的故事？不，它是相关的。我是说，它某种程度上它们，那个，那些方面，我是说，某种程度上，怎么说，从物理上，你，出现在 Feigin–Frenkel 和 Beilinson–Drinfeld 等人工作中的故事，关于临界 level，它更自然地契合于，不是在四维超 Yang–Mills 中，而是在六维超共形的，这个 (2,0) 超共形场论中，它是密切相关的。它在那里更自然地契合。你可以在 Kapustin–Witten 图景内部表达他们正在做的事情，但 Kapustin–Witten 图景并没有把它们挑出来。它不会告诉你这是一件很酷的事。六维理论……

**[01:01:56–01:02:27]** §8 缺陷、局部算子的对易性与问答 · 正文

> That's content of things like the AGT conjecture. The structure of the 6D theory does tell you, you should study W-algebra, you should study the critical level. All this cool stuff will interact. So it can be fit in there in the sense that this is a language where you can express all the structure of the geometric correspondence. But why those things are good things to do don't pop up naturally in 4D, they pop up naturally in 6D. Thanks. Any other questions, physical or virtual?

那正是 AGT 猜想之类东西的内容。六维理论的结构确实告诉你，你应该研究 W-代数，你应该研究临界 level。所有这些很酷的东西都会相互作用。所以它可以被放进去，在某种意义上，这是一种你可以表达几何对应的所有结构的语言。但为什么那些事情是值得做的，在四维中不会自然地冒出来，它们在六维中自然地冒出来。谢谢。还有其他问题吗，现场的或者线上的？

**[01:02:28–01:02:46]** §8 缺陷、局部算子的对易性与问答 · 正文

> Okay, then let's thank the speaker again. And that was the last talk for today. And somewhere in the building, there should be wine, maybe outside here or upstairs. We just have to find it.

好，那么我们再次感谢讲者。这是今天的最后一场报告。在这栋楼的某个地方，应该有酒，也许在外面这里或者楼上。我们只需要找到它。
