# Nikita Nekrasov, BIMSA 2024, Integrable Many-Body Systems and Gauge Theories · 第 1 讲（1/5）— 英中对照

英文＝转写纠错稿，中文＝对照本课程 BLK-005 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。
本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。


## §1 开场：规范理论与可积多体系统的直接与间接对应

**[00:00:00–00:02:23]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

> Okay. So, let us continue with the second talk of this morning session, and it would be by Professor Nikita Nekrasov, who will give a course on the gauge theories and many-body systems. So, I'm done. Okay, so this is going to be a course on the relation between integrable systems...

好。那么，让我们继续今天上午这场报告的第二讲，主讲人是 Nikita Nekrasov 教授，他将讲授一门关于规范理论和多体系统的课程。好，我说完了。好，那么这将是一门关于可积系统……之间关系的课程。

**[00:02:24–00:02:53]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

> which I loosely call many-body systems because quantum and classical many-body systems would be probably main examples of this class of integrable systems and the connections to classical and quantum gauge theories. So gauge theories are interesting for physicists because they describe most of the known interactions of elementary particles.

我大致把它们称为多体系统，因为量子和经典多体系统大概会是这类可积系统的主要例子，还有与经典和量子规范理论的联系。那么，规范理论对物理学家来说很有趣，因为它们描述了基本粒子已知的大部分相互作用。

**[00:02:54–00:03:56]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

> and the interesting mathematically because among other things in recent 40 years a lot of lots of interesting ideas in topology in particular and in differential topology came from thinking about solutions of equations, partial differential equations, which are motivated by gauge theory and by studying the moduli spaces of these solutions and studying homology theory, some intersection numbers and enumerative geometry of these moduli spaces. And that led to the advances in understanding the invariance of four manifolds, also the related story.

而且在数学上也很有趣，因为除其他方面之外，在最近 40 年里，拓扑学特别是微分拓扑学中许多许多有趣的想法都来自思考方程、偏微分方程的解，这些方程受到规范理论的推动，也来自研究这些解的模空间，研究同调论、一些交数以及这些模空间的枚举几何。这引领了理解四维流形不变性的进展，还有相关的故事。

**[00:03:56–00:05:04]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

> concerns the invariance of knots and the categorification. So all these mathematical theories were motivated and kind of developed in parallel with physics developments of gauge theories. Now, so I want to present this relation In two ways, because I want to illustrate one of the ideas which is not that old, which is probably is in active development in the last 30 years, and that's the idea of duality. Again, I'm talking about the duality in the physics context, of course, duality in mathematics is a very old notion.

涉及纽结的不变量和范畴化。所以所有这些数学理论都受到推动，并且可以说与规范理论的物理发展平行地发展起来。那么，我想用两种方式来呈现这种关系，因为我想阐明其中一个并不算太旧的想法，这个想法很可能在过去 30 年里一直在积极发展，那就是对偶的想法。再说一遍，我当然是在物理语境下谈论对偶，数学中的对偶是一个非常古老的概念。

**[00:05:04–00:06:27]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

> It has lots of incarnations from Fourier transform, from Legendre transform, all the way to Langlands duality. So one of the simpler versions of Langlands duality is what I want to present. We will have two types of connections between these two subjects. So one would be the so-called direct, so to speak, direct relation of sort that gauge theory is equivalent to an integrable system.

它有许多化身，从 Fourier 变换、Legendre 变换，一直到 Langlands 对偶。所以我想呈现的是 Langlands 对偶中较简单的版本之一。这两个主题之间会有两类联系。其中一类是所谓的直接联系，可以说，是那种规范理论等价于一个可积系统的直接关系。

**[00:06:27–00:06:58]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

> So this is a rare situation when you can analyze the Lagrangian of gauge theory and solve all the constraints represented in proper variables and see with your naked eye that this is just the dynamics of some particle system, many-body system. So this is interesting, but it's sometimes useful, actually.

所以这是一种罕见的情形：你能够分析规范理论的拉格朗日量，解出所有以恰当变量表示出来的约束，并且用肉眼看出这就只是某个粒子系统、多体系统的动力学。所以这很有趣，但有时候它其实很有用。

**[00:06:59–00:08:35]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

> We'll see examples of that, how is it useful. And another relation which is kind of indirect is that correlation functions of quantum gauge theory obey classical or maybe quantum equations of some integrable system. So what's the main difference between direct and indirect relation is the relation between the quantization parameters. So in the first case, the Planck constant of gauge theory is the same thing as the Planck constant of the integrable system. So you have literally equivalence of two systems, and so its equivalence is a classical level, and it persists at...

我们会看到这方面的例子，看看它怎样有用。而另一种可以说是间接的关系是，量子规范理论的关联函数服从某个可积系统的经典方程，或者也许是量子方程。那么，直接关系与间接关系的主要区别在于量子化参数之间的关系。所以，在第一种情形下，规范理论的 Planck 常数与可积系统的 Planck 常数是同一个东西。所以你确实拥有两个系统的等价性，而这种等价性是在经典层面的，并且它在……处依然持续。

**[00:08:35–00:09:08]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

> as a result of quantization. In the second case, the quantization of one theory is not directly related to quantization of another. So what plays the role of Planck constant is not... So they have different meaning. And so this is why it's interesting because you can maybe...

作为量子化的结果。在第二种情形下，一个理论的量子化并不直接与另一个理论的量子化相联系。所以扮演 Planck 常数角色的是不……所以它们有不同的含义。所以这就是为什么它很有趣，因为你也许可以……

**[00:09:11–00:09:43]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

> Say something about the quantum system, quantum gauge theory by solving classical equations of motion of some integrable system, which is simpler and maybe vice versa. So now why is it interesting to physicists is that it could be sometimes this integrable system is the same on both blackboards, but gauge theories are different. And so this relation means that there is duality between gauge theories. And that's what's interesting for physicists because this relates.

通过求解某个可积系统的经典运动方程来说出关于量子系统、量子规范理论的某些东西，这更简单，也许反过来也一样。那么，为什么这对物理学家有趣呢？因为有时这个可积系统在两块黑板上是同一个，但规范理论不同。所以这种关系意味着规范理论之间存在对偶。而这就是物理学家觉得有趣的地方，因为这把

**[00:09:44–00:10:17]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

> simple questions on one gauge theory to complicated questions on another gauge theory and vice versa. So this is why it's beneficial to study that. All right. Now, this morning, when I just got off the plane, I got an email from Parshasingov, who told me that he had already covered all the topics I was about to talk about in this lecture course. None of the ones he advertised to us.

一个规范理论上的简单问题与另一个规范理论上的复杂问题联系起来，反过来也一样。所以这就是为什么研究这个是有益的。好。那么，今天早上我刚下飞机时，收到 Parshasingov 的一封电子邮件，他告诉我，他已经讲过了我打算在这门课程中要讲的所有主题。他向我们预告的那些，一个都没有。

**[00:10:17–00:10:50]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

> So I should probably do the same, right? But we have this saying that repetition is a matter of knowledge. So maybe if I repeat Pasha, that will be... At least I'm sure that my notations will be different. So I apologize if you heard this before.

所以我大概也应该做同样的事，对吧？但我们有句俗话说，重复是知识的关键。所以也许如果我重复 Pasha 讲过的，那会是……至少我确信我的记号会不一样。所以如果你之前听过，我道歉。

**[00:10:51–00:11:27]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

> And I'm sure you can read it in many textbooks. All right. So if what I'm talking about at the lecture is already known, then we can go over maybe examples which I'm sure Pasha didn't cover in the exercise session. Okay, so now my goal today is to give examples of

而且我确信你可以在许多教科书里读到它。好。那么，如果我在讲座上讲的已经为人所知，那么我们可以过一遍一些例子，我确信 Pasha 在习题课上没有讲过的那些例子。好，那么我今天的目标是给出……的例子

**[00:11:31–00:12:26]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

> integrable systems and give you a notion of Lax presentation for some of them. And Lax presentation, which we will review, is sometimes the best hint that the integrable system has some connection to gauge theory. So this is the path to... Okay. And so my favorite integrable system is the Calogero–Moser.

可积系统的例子，并且给你们讲其中一些的 Lax 表述的概念。我们将要回顾的 Lax 表述，有时是可积系统与规范理论有某种联系的最佳线索。所以这是通向……的路径。好。那么我最喜欢的可积系统是 Calogero–Moser。


## §2 Calogero–Moser 系统、Lax 对与运动积分

**[00:12:27–00:13:30]** §2 Calogero–Moser 系统、Lax 对与运动积分 · `ChN §2.1–2.2 p.4–6` · 定义

> Sutherland, many-body system, so it describes particles which move in one dimensions, so one dimensional, so let's denote the coordinates x1, xn, they are indistinguishable, they are non-relativistic, meaning that, so the Hamiltonian will be the sum of the kinetic term

Sutherland，多体系统，所以它描述在一维中运动的粒子，所以是一维的，让我们把坐标记作 x1, xn，它们是不可区分的，它们是非相对论的，意思是，那么哈密顿量将是动能项之和

**[00:13:36–00:14:11]** §2 Calogero–Moser 系统、Lax 对与运动积分 · `ChN §2.1–2.2 p.4–6` · 定义

> And so the kinetic term is quadratic in momenta. So I have coordinates x and momenta p. And so there is a symplectic form on the phase space of this system, which is the canonical. So I just give you the system in double coordinates, x and p. Now, what is the phase space of the system is a bit tricky.

所以动能项关于动量是二次的。我有坐标 x 和动量 p。这个系统的相空间上有一个辛形式，也就是正则的辛形式。所以我只是用 Darboux 坐标〔?〕x 和 p 给你们这个系统。那么，这个系统的相空间是什么，有点微妙。

**[00:14:11–00:14:46]** §2 Calogero–Moser 系统、Lax 对与运动积分 · `ChN §2.1–2.2 p.4–6` · 定义

> So let's start by, let's take R to the N without diagonals and take the cotangent bundle to it. And now I said that my particles are indistinguishable, so it means that I, so the configuration space is not really the set of positions of my particles, but the set of modulo permutations.

让我们从，先取去掉对角线的 R to the N，并取它的余切丛。现在我说过我的粒子是不可区分的，所以这意味着，构型空间其实不是我的粒子位置构成的集合，而是模去置换的集合。

**[00:14:46–00:15:26]** §2 Calogero–Moser 系统、Lax 对与运动积分 · `ChN §2.1–2.2 p.4–6` · 定义

> But it's better to make the symmetric group act both on coordinates and momentum. And so we'll take the quotient of that by the action of symmetric group. And so the Hamiltonian, the classical Hamiltonian, has a parameter U squared. And so there is a potential which...

但更好的做法是让对称群同时作用在坐标和动量上。所以我们会取它模去对称群作用的商。那么这个哈密顿量，经典哈密顿量，有一个参数 U squared。所以有一个势……

**[00:15:26–00:15:59]** §2 Calogero–Moser 系统、Lax 对与运动积分 · `ChN §2.1–2.2 p.4–6` · 定义

> describes repulsion between the particles if nu squared is positive, so if nu is real. So because of this repulsion, the configurations of finite energy don't allow particles to touch each other, to sit on top of each other, and that's why I deleted the diagonals. Now, so this is, so it's a Hamiltonian, we can write equations of motion.

如果 nu squared 是正的，也就是 nu 是实数，它描述粒子之间的排斥。所以由于这种排斥，有限能量的构型不允许粒子彼此接触、叠在一起，这就是我删去对角线的原因。那么，这是，所以这是个哈密顿量，我们可以写出运动方程。

**[00:16:10–00:17:53]** §2 Calogero–Moser 系统、Lax 对与运动积分 · `ChN §2.1–2.2 p.4–6` · 定义

> And remarkably, these equations can be packaged in the Lax equation, where L is going to be an n by n Hermitian matrix with momenta sitting on the diagonal and nu times of diagonal. So this is anti-symmetric, but I multiply it by I and make it . And so the claim is that there is a matrix A, which depends on P and X, such that the time derivative of this operator, according to these equations, is actually a commutator of L with that matrix A. It's a good exercise, actually. It's not difficult to find it.

而且引人注目的是，这些方程可以打包进 Lax 方程，其中 L 将是一个 n by n 的 Hermitian 矩阵，对角线上放着动量，还有 nu 乘以非对角项〔?〕。所以这是反对称的，但我用 I 去乘它，把它变成……。那么断言是，存在一个矩阵 A，依赖于 P 和 X，使得这个算符按照这些方程得到的时间导数，实际上是 L 与那个矩阵 A 的对易子。其实这是一个很好的练习。找出它并不难。

**[00:17:53–00:19:18]** §2 Calogero–Moser 系统、Lax 对与运动积分 · `ChN §2.1–2.2 p.4–6` · 定义

> explicitly. Now, what it means, it means that it implies that eigenvalues of L are constants of motion. Now, what are these eigenvalues? Well, if you imagine that, so your particles, since they repel, so they When you wait sufficiently long time, they'll probably end up being very far from each other. And so in the limit when time goes to plus or minus infinity, up to some permutation, so the representatives of my particles will be very far apart, and so this off-diagonal term can be neglected.

显式地。那么，它意味着什么？它意味着 L 的本征值是运动常数。那么，这些本征值是什么？嗯，如果你想象，你的粒子，由于它们相互排斥，所以它们……当你等待足够长的时间，它们大概最终会彼此相距很远。所以在时间趋于正负无穷的极限下，在差一个置换的意义下，我的粒子的代表会彼此相距很远，于是这个非对角项可以被忽略。

**[00:19:18–00:20:09]** §2 Calogero–Moser 系统、Lax 对与运动积分 · `ChN §2.1–2.2 p.4–6` · 定义

> And so these eigenvalues are essentially the momenta, the asymptotic momenta. Plus minus stands for time going to plus or minus infinity. So the way, how you order this momenta, it depends on your, you know, the way you do your accounting. You can order them according to the positions of particles. So the eigenvalues, of course, are defined after permutations. So the individual eigenvalues,

所以这些本征值本质上就是动量，渐近动量。正负号代表时间趋于正负无穷。那么你如何排列这些动量，取决于你，你知道，你记账的方式。你可以按照粒子的位置来排列它们。当然，本征值是在置换之后定义的。所以单个的本征值，

**[00:20:09–00:21:24]** §2 Calogero–Moser 系统、Lax 对与运动积分 · `ChN §2.1–2.2 p.4–6` · 定义

> and so on. And so on. And so on. And so on. polynomial functions of momenta and rational functions of coordinates by taking the powers of the operator L and taking the trace. And so these will be also, these are integrals of motion. Now, I claim that this is the simplest example, maybe the simplest would be the free particles when mu equals equal to zero, but it's one of the simplest examples of gauge theory. So let me explain that.

等等。等等。等等。等等。通过取算符 L 的幂并取迹，可以得到动量的多项式函数和坐标的有理函数。所以这些也将是，这些是运动积分。那么，我断言这是最简单的例子，也许最简单的会是 mu 等于等于零时的自由粒子，但它是规范理论最简单的例子之一。让我来解释一下。


## §3 投影方法：大相空间、U(N) 作用与矩映射

**[00:21:28–00:22:49]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

> So this is going to be the simplest example of direct relation between gauge theory and integrable system. So what I'm going to review is known under different names. One of the names is the projection method of Olshanetsky and Perelomov. And so in this method, one interprets the seemingly non-trivial motion of or seemingly non-trivial evolution. If I divide by K, this Hamiltonian actually turns out to be just H2. So the seemingly non-trivial evolution of the system is actually a projection of something very simple from a larger phase space. So there is a large phase space hidden in this problem, which is the cotangent bundle.

所以这将是规范理论与可积系统之间直接关系的最简单例子。我要回顾的内容有不同的名字。其中一个名字是 Olshanetsky 和 Perelomov 的投影方法。那么，在这种方法中，人们把看似非平凡的运动，或者说看似非平凡的演化。如果我除以 K，这个哈密顿量实际上就变成只是 H2。所以这个系统看似非平凡的演化，实际上是来自一个更大相空间的非常简单的某种东西的投影。所以这个问题里隐藏着一个大的相空间，它是余切丛。

**[00:22:50–00:23:46]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

> It's a various vector space to the Lie algebra of group U(N). So this is the Lie algebra times the projective space of dimensionality and minus 1. Actually, we can do it even... Sorry, we can make it even... Let's do it even simpler. So let's just, for fun, consider the following simple symplectic manifold. It's just a vector space. It's a vector space of...

它是某个〔?〕向量空间到群 U(N) 的李代数。所以这就是该李代数乘以维数为 N 减 1 的射影空间。其实，我们可以做得甚至……抱歉，我们可以让它甚至……让我们把它做得更简单。那么，就当作好玩，我们来考虑下面这个简单的辛流形。它就是一个向量空间。它是一个……的向量空间

**[00:23:46–00:24:29]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

> of dimension, sorry, what I meant here was Rn, of course. Later we will complexify certain things, so that's why I'm slightly confused here. Okay, so it's a vector space, symplectic vector space of dimension 2, because it's a symplectic manifold, and then N squared plus N, okay?

维数为，抱歉，我这里想说的当然是 Rn。稍后我们会把某些东西复化，所以这就是我在这里有点混乱的原因。好，所以它是一个向量空间，是维数为 2 的辛向量空间，因为它是辛流形，然后还有 N squared 加 N，好吗？

**[00:24:30–00:25:04]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

> Let's parameterize it somehow. Let's call the elements of the Lie algebra of U(N), let me call them I square root of minus 1x, so x will be an n-by-n Hermitian matrix, and the conjugate momenta I will call square root of minus 1p, so p is also Hermitian matrix, so these are n-by-n Hermitian matrices, and

让我们用某种方式给它参数化。让我们把 U(N) 李代数的元素，让我把它们叫做 I square root of minus 1x，所以 x 将是一个 n by n 的 Hermitian 矩阵，而共轭动量我会叫做 square root of minus 1p，所以 p 也是 Hermitian 矩阵，所以这些是 n by n 的 Hermitian 矩阵，并且

**[00:25:15–00:26:04]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

> Well, I have a vector, let me call it vector V, and the covector W. So V is a vector, is a covector. So that's my space. And on this space, I want to study two things. So first, I want to introduce very, very simple dynamics. So the way I represent things, these are conjugate variables. So P is conjugate to X, and W is conjugate to N. I hope it's clear.

嗯，我有一个向量，让我叫它向量 V，还有余向量 W。所以 V 是向量，是余向量。所以这就是我的空间。在这个空间上，我想研究两件事。首先，我想引入非常非常简单的动力学。所以我表示这些东西的方式是，这些是共轭变量。所以 P 与 X 共轭，W 与 N〔?〕共轭。我希望这很清楚。

**[00:26:04–00:26:39]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

> conjugate in the sense of a symplectic form. Trace dp dx plus dw dv, where I understand that you contract w with v as covector with vector, and here's a trace. And so let me define the Hamiltonian to be simply trace of p squared. So it's a very simple Hamiltonian.

在辛形式的意义下共轭。Trace dp dx 加上 dw dv，这里我理解你是把 w 与 v 作为余向量与向量来缩并，然后这里取迹。那么让我把哈密顿量定义为简单的 p squared 的迹。所以这是一个非常简单的哈密顿量。

**[00:26:39–00:27:40]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

> And the time evolution it generates is that... So at this point, it's not clear why do I need this vector and conector. They just go for the right. Nothing is going on with that. So this part, we can actually generalize. We can take any Casimir built out of P and consider simultaneous revolution with respect to different times.

而它生成的时间演化是……所以到这里，还不清楚我为什么需要这个向量和余向量。它们就跟着走就是了。这没什么事发生。所以这部分，我们其实可以推广。我们可以取由 P 构造的任意 Casimir，并考虑关于不同时间的同时演化。

**[00:27:42–00:28:09]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

> In principle, we can take K to be arbitrary, but the evolutions which will be generated by HK when K is greater than N can be reduced to the evolution which is already covered here. All right, so this is very simple. It's a trivial, just free motion, but in a large space. So, matrix is just changing. Now, I want to, the second ingredient.

原则上，我们可以取 K 为任意的，但当 K 大于 N 时，由 HK 生成的演化可以归约到已经在这里涵盖的演化。好，所以这非常简单。它是平凡的，只是自由运动，但是在一个大空间里。所以，矩阵只是在变化。现在，我想……第二个要素。

**[00:28:09–00:29:53]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

> which I want to introduce, and that's essentially what gauge symmetry is about. I want to say that my problem has a symmetry, and I want to perform the so-called symplectic quotient with respect to its symmetry. So symmetry. The symmetry will be generated by the group U(N), and in order to see how it acts, well, so P, so G, and G will send, so let me, Combine my vector and covector into a complex vector. And so P, X, and Z go to X. So the only thing which Z does, it transforms under the action of the unitary group. So a purist would have said that there is a little bit more structure, which I used here.

这是我想引入的，而这本质上就是规范对称性所涉及的。我想说我的问题有一个对称性，并且我想关于这个对称性做所谓的辛商。所以是对称性。这个对称性将由群 U(N) 生成，为了看出它如何作用，那么，所以 P，所以 G，而 G 将把……让我把我的向量和余向量组合成一个复向量。所以 P、X 和 Z 变到 X〔?〕。所以 Z 唯一做的事情，就是它在酉群作用下变换。所以一个纯粹主义者会说，这里还有一点我用到过的额外结构。

**[00:29:53–00:30:30]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

> and so T star of Rn was actually C to the N and so that's The first to the end is the space with Hermitian structure, which is what my unitary group preserves. The second, I said that I'm talking about UN, it means that there is a space with a Hermitian structure, so that's the start to the end. Okay, so it's a symmetry, and it's a symmetry which preserves the symplectic form, which is an exercise, by the way.

所以 T star of Rn 实际上是 C to the N，所以那是……C to the N〔?〕是带 Hermitian 结构的空间，而我的酉群保持的正是这个结构。第二个，我说过我在谈论 UN，这意味着有一个带 Hermitian 结构的空间，所以那是 C to the N〔?〕。好，所以这是一个对称性，而且是一个保持辛形式的对称性，顺便说一句，这是一个练习。

**[00:30:30–00:32:10]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

> Of course, it commutes, it preserves my Hamiltonians, and so it means that if I take a motion, take a simple motion in my large phase space, so this is large phase space, so here I have a basically straight line motion, but then I have the action of the group, so this is the, these are G orbits, so the small phase space, So this is P large, and this is P small, which is P large, symplectic quotient with respect to G. I will in a second remind you what it means. So on the small phase space, this triple motion may now look complicated because I'm performing identifications with respect to the group action. You all know this. This is what you experience when you try to

当然，它与哈密顿量对易，它保持我的哈密顿量，所以这意味着，如果我取一个运动，在我的大相空间中取一个简单运动，所以这是大相空间，这里我基本上有一个直线运动，但接着我有群的作用，所以这是，这些是 G 轨道，所以小相空间，所以这是 P large，而这是 P small，也就是 P large 关于 G 的辛商。我过一会儿会提醒你们它是什么意思。所以在这个小相空间上，这个平凡运动〔?〕现在可能看起来很复杂，因为我在关于群作用做等同。你们都了解这个。这就是当你试图……时经历的东西

**[00:32:10–00:32:51]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

> stand on rotating table. In other words, I mean, the simplest example of this construction with N equals to 2, we can actually discuss. So just take a free motion of a particle in a three-dimensional space. So R3 is essentially, it's a algebra of SU2. So we remove center of mass. And then, so this is a free motion.

站在旋转的桌子上。换句话说，我的意思是，N 等于 2 时这个构造的最简单例子，我们其实可以讨论一下。所以只需取一个粒子在三维空间中的自由运动。所以 R3 本质上，它是 SU2 的代数。所以我们去掉质心。然后，所以这是一个自由运动。

**[00:32:55–00:33:34]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

> and then try to project it onto the quotient of R3 by the action of the group of rotations. So it means that your invariant is the radius, the distance from the origin. So now, if you look at the time dependence of this object, well, it looks like if time goes by, this is R which is...

然后试着把它投影到 R3 模去旋转群作用的商上。所以这意味着你的不变量是半径，到原点的距离。那么，如果你观察这个对象的时间依赖，嗯，它看起来像是随着时间流逝，这个 R 是……

**[00:33:34–00:34:37]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

> strictly positive. Well, we'll have some shape. So it looks like now the particle which is represented by the radial coordinate of my free particle in three dimensions experiences some force which repels it from the origin. So that's the centripetal force which you... Yes. Yes, yes. So we'll get there. So you see, In the ordinary world of spaces with symmetry, the normal thing to do is to take a quotient. So you just go from the space to the equivalence classes where you just contract the whole orbit to a point. But we are now in the world of classical mechanics where we deal with symplectic spaces, symplectic manifolds, and if you just take a quotient,

严格为正的。嗯，它会有某种形状。所以现在看起来，由我在三维中的自由粒子的径向坐标所代表的粒子，会感受到某种把它从原点推开的力。所以那就是向心力，你……对。对，对。我们会讲到那里。所以你看，在带对称性的空间的普通世界里，正常的做法是取商。所以你就从空间走到等价类，把整个轨道收缩成一个点。但我们现在处于经典力学的世界，处理的是辛空间、辛流形，而如果你只是取一个商，

**[00:34:37–00:35:04]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

> of a symplectic manifold by the action of the group, the quotient is not a symplectic manifold. So there is something, there is a procedure which remedies that. And so let's review this procedure. So there is something called the moment map. In fact, I recently checked because Pasha Wiegmann, who is probably here.

辛流形模去群作用，商并不是辛流形。所以有某种东西，有一个补救它的程序。让我们回顾这个程序。有一个东西叫做矩映射（moment map）。其实我最近查过，因为 Pasha Wiegmann，他可能就在这里，


## §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量

**[00:35:04–00:35:34]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

> was telling me that it should be a momentum map, and I was arguing with him, and then it turns out that he was correct. So in English, it should be called a momentum map. It was moment in French, because in French, the momentum is impulsion, just like in Russian. But somehow, in translating between languages, things got confused. So the moment comes from angular momentum.

他告诉我它应该叫动量映射（momentum map），我与他争论，结果证明他是对的。所以在英语中，它应该叫 momentum map。在法语里它曾是 moment，因为在法语里，动量是 impulsion，就像在俄语里一样。但不知怎么，在语言之间翻译时，事情搞混了。所以 moment 来自角动量。

**[00:35:34–00:36:03]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

> And so it should be a momentum map. And so this map is the map from this large phase space to the space dual to the Lie algebra of the group, which acts on this space, which acts by preserving symplectic form. And so what this map is, it's sort of a collection of all Hamiltonians.

所以它应该叫动量映射。这个映射是从这个大相空间到群李代数的对偶空间的映射，这个群作用在这个空间上，并且以保持辛形式的方式作用。那么这个映射是什么，它差不多是所有哈密顿量的一个汇集。

**[00:36:03–00:36:39]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

> which generate the symmetry in question. And so let's just, instead of explaining what it is in general, let's just compute it. Let's just compute it in this example. Maybe I can remind you first what it is in this example of a particle moving in three-dimensional space. So the particle moving in three-dimensional space has the six-dimensional space as a phase space. So there's that coordinate and momentum.

这些哈密顿量生成所说的对称性。所以我们还是，与其一般地解释它是什么，不如直接计算它。就在这个例子里计算它。也许我可以先提醒你们，在粒子于三维空间中运动这个例子里它是什么。在三维空间中运动的粒子，其相空间是六维空间。所以有坐标和动量。

**[00:36:40–00:37:12]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

> So these are there. And the symmetry in question is the group SO which rotates P and R. And what are the generators of that symmetry? Well, these are, in this case, precisely the angular momentum components. And that's the example of the moment map. So this is the map from the six-dimensional space to the three-dimensional space, which is due to the algebra of SO .

所以这些都在那里。所说的对称性是旋转 P 和 R 的群 SO。那么这个对称性的生成元是什么？在这个情形下，它们恰好是角动量分量。这就是矩映射的例子。所以这是从六维空间到三维空间的映射，它来自 SO 的代数。

**[00:37:12–00:38:38]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

> So this is an example of momentum. So what it is here, so we need to, first of all, compute the infinitesimal version of this symmetry transformation, and then ask what generates this, what generates these transformations. And then, so if I take G to be close to identity, so xi is now in the Lie algebra, of U(N), then the kind of a vector field which corresponds to this element of the Lie algebra Xi evaluated as, well, it's just the commutator of P with Xi, commutator of X with Xi, and it's minus Xi. So I said that this vector field preserves the symplectic form.

所以这是动量的一个例子。那么这里是什么，我们首先需要计算这个对称变换的无穷小版本，然后问什么生成这个，什么生成这些变换。然后，如果我取 G 接近恒等元，那么 xi 现在在 U(N) 的李代数中，那么对应于这个李代数元素 Xi 的向量场，把它作用出来，嗯，它就只是 P 与 Xi 的对易子、X 与 Xi 的对易子，以及……负 Xi。所以我说过这个向量场保持辛形式。

**[00:38:38–00:39:17]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

> So it has to come from some Hamiltonian. So there is a Hamiltonian which generates this vector field. And the vector field is linear in psi. So the Hamiltonian will also be linear in psi. So this will be the part which generates these transformations. So what I mean by that is that if I differentiate H with respect to X, I should get minus this quantity.

所以它必须来自某个哈密顿量。存在一个生成这个向量场的哈密顿量。而这个向量场关于 psi 是线性的。所以哈密顿量也将关于 psi 是线性的。所以这将是生成这些变换的那部分。我的意思是，如果我对 H 关于 X 求导，我应该得到负的这个量。

**[00:39:17–00:40:01]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

> And if I differentiate with respect to P, I should get this quantity. So if I do make a mistake, that's what I should get. And then this part is generated by a rank one matrix, Z tensor Z dagger. So if Z is a vector with components Z1, Zn, this matrix is components Zi times Zj bar.

而如果我对 P 求导，我应该得到这个量。所以如果我犯了错，那就是我应该得到的。然后这部分由一个秩一矩阵生成，Z tensor Z dagger。所以如果 Z 是一个分量为 Z1, Zn 的向量，这个矩阵的分量就是 Zi 乘以 Zj bar。

**[00:40:02–00:40:38]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

> So this guy is linear in xi. Therefore, it comes from some... So it means that it's a pairing of some covector on the Lie algebra, which depends maybe in a nonlinear way on p, x, and z with xi. So this part is the moment map. This is mu p, x, and z. So mu...

所以这个东西关于 xi 是线性的。因此，它来自某个……所以这意味着，它是李代数上某个余向量与 xi 的配对，这个余向量可能以非线性方式依赖于 p、x 和 z。所以这部分就是矩映射。这就是 mu p、x 和 z。所以 mu……

**[00:40:52–00:41:22]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

> Now, there is one important correction, which is that this map, of course, this map is defined not uniquely because the Hamiltonian, so the relation between the vector field and the Hamiltonian is not one-to-one. So the vector field associated with the Hamiltonian is the derivative.

现在，有一个重要的更正，就是这个映射，当然，这个映射不是唯一地定义的，因为哈密顿量，所以向量场与哈密顿量之间的关系不是一一的。与哈密顿量相关联的向量场是导数。

**[00:41:22–00:41:52]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

> The differential of the function, the derivative of the Hamiltonian, to which we apply the inverse of the symplectic form, the Poisson bivector. I don't know how you want to put it. I'll just apply. Now, you see there is a derivative here. So if H, if my H and your H differ by a constant, we'll get the same vector field. But if I know the vector field and I want to reconstruct the H,

函数的微分，哈密顿量的导数，我们对其作用辛形式的逆，也就是 Poisson 双向量。我不知道你想怎么表述。我就直接作用。现在你看到这里有一个导数。所以如果 H，如果我的 H 和你的 H 相差一个常数，我们会得到同一个向量场。但如果我知道向量场并且想重构 H，

**[00:41:52–00:42:26]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

> I can only do it up to a constant. So this definition that will reconstruct mu of xi up to a constant, which is linear in xi. And in general, so there is this little bit of homology problem, whether one can adjust these constants in a nice way. A nice way is where the Poisson brackets

我只能做到差一个常数的程度。所以这个定义将把 mu of xi 重构到差一个常数，而这个常数关于 xi 是线性的。一般来说，所以这里有一点同调问题，也就是能否以漂亮的方式调整这些常数。所谓漂亮的方式，就是让 Poisson 括号

**[00:42:32–00:43:32]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

> of the moments evaluated at different elements of the Lie algebra agree with the moment evaluated on the commutator. So this is the equivalence, G equivalence, of moment map, which is usually required. restricts the freedom in choosing the constants, but still leaves some room for this constant if your group is not simple, particularly if it contains a center. And so here, in this precisely, in our case, U(N) contains a center, and this center allows me to add a constant, which I will call U, times the unit matrix.

对不同李代数元素求值的矩的 Poisson 括号，与对易子上求值的矩一致。所以这就是矩映射的等变性，即 G 等变性，这通常是要求的。这限制了选择常数的自由，但如果你的群不是单群，特别是如果它包含中心，仍然会给这个常数留下一些余地。所以在这里，恰恰在我们的情形中，U(N) 包含一个中心，这个中心允许我加上一个常数，我会把它叫做 U，乘以单位矩阵。

**[00:43:35–00:44:15]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

> Is there a question? Okay. Okay. I was hoping that you will point a mistake because I already tricked you. I made a mistake. Well, this is Hermitian. This is anti-Hermitian. So there is an I somewhere missing. Now, this vector product of P with R in the three-dimensional case is the commutator of two 3x3.

有问题吗？好。好。我本希望你们会指出一个错误，因为我已经骗了你们。我犯了一个错误。这是 Hermitian 的。这是反 Hermitian 的。所以某个地方少了一个 I。现在，在三维情形中，P 与 R 的这个向量积是两个 3x3 的

**[00:44:15–00:44:48]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

> anti-symmetric matrices expressed as a vector. Okay, so now we're almost ready to project. So what do we project? So this symplectic quotient would take the preimage of zero of the moment map, and because of the equivariance, so this is why I made this speech about equivariance, this is a G invariant submanifold. And so we divide it by G.

反对称矩阵，被表示为一个向量。好，所以现在我们差不多准备好做投影了。那么我们投影什么？这个辛商将取矩映射零点的原像，而且由于等变性，这就是为什么我讲了那段关于等变性的话，这是一个 G 不变子流形。然后我们把它除以 G。

**[00:44:48–00:45:35]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

> And we claim that this is symplectic. Well, it's a manifold if the zero is a regular value of moment map, which is the case when U is non-zero and positive. So, the projection. So now we can discuss what's going on with projection. So let's solve the equation. So let's solve the equation U equals to zero. In other words, P commutator X.

我们断言这是辛的。嗯，如果零是矩映射的正则值，它确实是一个流形，而当 U 非零且为正时就是这样。那么，投影。现在我们可以讨论投影是怎么回事了。让我们解方程。让我们解 U 等于零这个方程。换句话说，P 对易 X。

**[00:45:35–00:46:16]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

> is equal to square root of minus 1, nu times unit matrix, minus Z dagger, modulo G symmetry. So modular least transformations. Well, since P and X are Hermitian matrices and my G acts by conjugating, I can find the representative in the G orbit of the triple PXZ where X is diagonal.

等于 square root of minus 1, nu 乘以单位矩阵，减去 Z dagger，模去 G 对称性。所以模去这些变换。嗯，由于 P 和 X 是 Hermitian 矩阵，而我的 G 通过共轭作用，我可以在三元组 PXZ 的 G 轨道中找到 X 为对角的代表。

**[00:46:16–00:47:09]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

> example. So there is a representative. So let's fix that representative. It still leaves us with a little bit of symmetry because there are still transformations of this form which preserve the fact that x is diagonal. So this reduces G to the product of U1 to the N, so diagonal matrices.

例子。所以存在一个代表。让我们固定那个代表。它仍然给我们留下一点对称性，因为仍然有这种形式的变换保持 x 是对角的这一事实。所以这把 G 约化为 U1 的 N 重乘积，也就是对角矩阵。

**[00:47:15–00:47:59]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

> and there are also permutations. So there are transformations which will permute the eigenvalues of X. So we'll deal with them later. Now let's solve the... So let's solve this equation. In this basis when X is diagonal, let's look at the... Well, we can just write this matrix now. PXij is Pij times Xi-6j.

而且还有置换。所以有一些变换会置换 X 的本征值。我们稍后再处理它们。现在让我们解……所以让我们解这个方程。在这个基下，当 X 是对角的，让我们看……嗯，我们现在可以直接写下这个矩阵。PXij 是 Pij 乘以 Xi-6j。

**[00:48:04–00:49:25]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

> And this matrix, so this is, should be equal to square root of minus 1, nu delta ij minus zi zj power. Now, if i equals to j, the left-hand side vanishes. Therefore, nu should be equal to absolute value of zi squared for any i. So now our vector z has entries which all have equal absolute value, square root of nu. So I'm assuming that nu is positive. It's obvious, like if you take the trace of left and right hand side, that if nu is negative, then you have no solutions in this equation. So nu is positive. Now I'm using those remaining transformations,

而这个矩阵，所以这是，应该等于 square root of minus 1, nu delta ij 减去 zi zj power。现在，如果 i 等于 j，左边为零。因此，对任意 i，nu 应该等于 zi 的绝对值的平方。所以现在我们的向量 z 的分量全都具有相等的绝对值，也就是 square root of nu。所以我假设 nu 是正的。这很明显，比如如果你对左右两边取迹，那么如果 nu 是负的，这个方程就没有解。所以 nu 是正的。现在我使用那些剩余的变换，

**[00:49:26–00:50:47]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

> So G of the form, so G which is just a diagonal matrix of phases, which allows me to make Z to be square root of nu, so make them all real positive. So that now reduces, so that reduces the group of remaining the summations, reduces them to just permutations because they will not change this vector Z, they will not change the The fact that X is diagonal, but they will still act, we will permute eigenvalues and we'll do something with P. But now we can solve for P. So P, from this equation, so when I equals to J, the diagonal part of P is not defined, it's not determined because it's multiplied by zero. So P can have an arbitrary diagonal part. And for the, when I is not equal to J, then just divide.

所以 G 具有这样的形式，所以 G 只是一个相位的对角矩阵，它允许我把 Z 变成 square root of nu，也就是让它们全都成为正实数。所以现在这约化了，这把剩余变换的群约化，把它们约化为只是置换，因为它们不会改变这个向量 Z，它们不会改变 X 是对角的这一事实，但它们仍然会作用，我们会置换本征值，并且对 P 做点什么。但现在我们可以解出 P。所以 P，从这个方程，当 I 等于 J 时，P 的对角部分没有定义，它没有被确定，因为它乘以了零。所以 P 可以有一个任意的对角部分。而至于，当 I 不等于 J 时，那就直接除

**[00:50:47–00:51:51]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

> The right-hand side by xi-6j, and we've got the solution. So root of minus 1, new delta ij-1, xi-6j. So maybe I, well, I erased the formula, so it's okay. Maybe I made a sign mistake. Okay, so what's the conclusion? The conclusion is that now If I parametrize my space of conjugacy classes, if I parametrize the orbits of the group action by diagonal x, or by values of x if you like, in this basis when x is diagonal, p has this form, and now the motion looks non-trivial because now, so x1 of t

把右边除以 xi-6j，我们就得到了解。所以 root of minus 1, new delta ij-1, xi-6j。所以也许我，嗯，我把公式擦掉了，所以没关系。也许我犯了一个符号错误。好，那么结论是什么？结论是，现在，如果我参数化我的共轭类空间，如果我通过对角 x，或者如果你愿意，通过 x 的值来参数化群作用的轨道，那么在这个基下，当 x 是对角的，p 具有这种形式，而现在运动看起来非平凡，因为现在，所以 x1 of t


## §5 一维规范理论、拉格朗日形式与推广表

**[00:51:52–00:53:24]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

> xn of t are eigenvalues of x1 diagonal matrix xi of 0 delta j plus let's say I do only the flow for the quadratic Hamiltonian and so then this is pi so Well, it looks non-trivial. So now we, I mean, even that is not exact. So, I'm not sure what I was trying to say. So what looked simple, once again, so what looked simple, x goes to x plus t, p, p goes to p, now is complicated because now I keep performing

xn of t 是 x1 对角矩阵 xi of 0 delta j 加上，比如说，我只对二次哈密顿量做流，那么这是 pi，所以……嗯，它看起来非平凡。所以现在我们，我是说，就连这也并不精确。所以，我不确定我本来想说什么。所以看起来简单的东西，再说一遍，所以看起来简单的东西，x 变到 x 加 t，p，p 变到 p，现在变复杂了，因为现在我一直进行

**[00:53:24–00:54:53]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

> the compensating transformation so now I accompany my simple motion with transformation G which depends on T in such a way that this matrix is diagonal all the time and so now it looks like a very non-trivial dynamics now where is the gauge theory and gauge symmetry well this is the gauge symmetry so this is This is gauge transformation. So it's a symmetry transformation which depends on time. And the way to represent it by Lagrangian from which we will derive these transformations by variational principle is to start with the usual Lagrangian associated with the symplectic structure and the Hamiltonian.

补偿变换，所以现在我用依赖于 T 的变换 G 来伴随我的简单运动，以使得这个矩阵始终是对角的，所以现在它看起来像是一个非常非平凡的动力学。那么规范理论在哪里，规范对称性——嗯，这就是规范对称性，所以这是，这是规范变换。所以它是一个依赖于时间的对称变换。用拉格朗日量来表述它——我们将通过变分原理从中导出这些变换——的方式，是从与辛结构和哈密顿量相关联的通常的拉格朗日量开始。

**[00:54:59–00:55:41]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

> So dot means derivative with respect to time. And then I can write similarly z dagger z dot minus trace p squared plus. So if I stopped here, that would be just a Lagrangian describing the free motion which we discussed before. So here, the gauge symmetry is not implemented. Here, this Lagrangian describes the system which has a symmetry.

所以点表示对时间的导数。然后我可以类似地写 z dagger z dot 减去 trace p squared 加上。所以如果我停在这里，那就只是一个拉格朗日量，描述我们之前讨论过的自由运动。所以在这里，规范对称性没有被实现。在这里，这个拉格朗日量描述的是一个具有对称性的系统。

**[00:55:41–00:56:14]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

> But that symmetry maps one solution to another solution. If I want to declare the symmetry as a gauge symmetry, so I want to reduce the number of degrees of freedom, I introduce Lagrange multiplier, and it is traditionally denoted as A sub t times mu. In fact, more canonically, I could define this as mu times A sub t.

但这个对称性把一个解映到另一个解。如果我想把这个对称性宣布为规范对称性，也就是我想减少自由度的数目，我就引入拉格朗日乘子，传统上它记作 A sub t 乘以 mu。其实更规范地，我可以把它定义为 mu 乘以 A sub t。

**[00:56:14–00:57:27]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

> So A sub T, it's a new field, new variable if you like, it's actually one form valued in the Lie algebra, it's one form on time, so on T. T is my parameter on its time. So it's one form in time direction, and... Right, so A sub T is the... 1 form valid in the Lie algebra of G, and mu, remember, was the map from the phase space to the dual space of the Lie algebra. So they pair naturally. So it's mu of p, x, z evaluated on A17. Now, there's a little bit of adding oranges and apples here because, so this term

所以 A sub T，它是一个新场，如果你愿意可以说是新变量，它其实是一个取值于李代数的 1-形式，它是时间上的 1-形式，所以是在 T 上。T 是我的时间参数。所以它是时间方向上的 1-形式，而且……对，所以 A sub T 是……取值于 G 的李代数的 1-形式，而 mu，记住，是从相空间到李代数对偶空间的映射。所以它们自然地配对。所以它就是 mu of p, x, z 在 A17 上求值。现在这里有一点把橘子和苹果加在一起的问题，因为，所以这一项

**[00:57:27–00:58:39]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

> is naturally, it's a one form on time, so you can write it as PDX, and so this is also one form, and the only term which requires, which actually depends on parameterization of the trajectory is Hamiltonian, so we put DT here, and instead of writing Lagrangian, we will write an action. So the point is that now, if I take this functional on the space of time-dependent fields, so P depends on time, X depends on time, Z, Z dagger, all depend on time, so S is functional on maps of R, or maybe an interval, valued in a large phase space, times one forms on R, valued in the algebra of my gauge group.

自然地，它是时间上的 1-形式，所以你可以把它写成 PDX，所以这也是 1-形式，而唯一需要，唯一真正依赖于轨迹参数化的项是哈密顿量，所以我们在这里放 DT，而且不是写拉格朗日量，我们将写一个作用量。所以要点是，现在，如果我取这个定义在随时间变化的场上的泛函，所以 P 依赖于时间，X 依赖于时间，Z、Z dagger 全都依赖于时间，所以 S 是这样一个泛函：它的自变量是从 R（或者也许是一个区间）到大相空间的映射，以及 R 上取值于我的规范群代数的 1-形式。

**[00:58:43–01:00:00]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

> But now, oh miracle, this functional actually has a symmetry. And so we can actually divide it by the action of the group of maps R to group. And what is the symmetry? Well, it's the symmetry which I wrote here. So it acts on the variables P, X, Z in this way. But now, so if I, this is now a trajectory. So G is also So G is now allowed to depend on time. So if you take this action and perform this transformation, you will find that it is not invariant under these transformations. It is only invariant under transformations when G is time independent, it's constant. However, the point of

但现在，哦奇迹，这个泛函实际上有一个对称性。所以我们其实可以除以从 R 到群的映射所组成的群的作用。那么这个对称性是什么？嗯，就是我在这里写下的对称性。所以它这样作用在变量 P、X、Z 上。但现在，所以如果我，现在这是一条轨迹。所以 G 也，所以 G 现在被允许依赖于时间。所以如果你取这个作用量并执行这个变换，你会发现它并不在这些变换下不变。它只有在 G 与时间无关、是常数时，才在这些变换下不变。然而，这里的要点在于

**[01:00:00–01:00:50]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

> adding this term is to make the whole thing invariant provided now that A sub T transforms in this way. And so this is the first glimpse of gauge invariance. So A sub T is actually a connection on the trivial G bundle over the line, the timeline.

添加这一项，是为了在现在 A sub T 按这种方式变换的前提下，使整个东西不变。所以这是规范不变性的第一瞥。所以 A sub T 实际上是直线——时间线——上平凡 G 丛上的一个联络。

**[01:00:50–01:01:47]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

> many-body system is actually the simplest one-dimensional gauge theory. It's a gauge theory whose space-time is just time, there's no space, but the variables have, the original variables have some metric structure, and so that, it's sort of the hint that maybe You see, A sub T, so it is valued in the Lie algebra of the unity group. So it's one form of, these are just end-by-end matrices, like end-by-end commission matrices or under-commission matrices. And so are P and X. So it sort of suggests that maybe in the better world, P and X, or maybe X, or maybe both P and X, also become components of some gauge field. Maybe now it will be the gauge field,

多体系统实际上是最简单的一维规范理论。它是一个时空只有时间的规范理论，没有空间，但变量有、原本的变量有一些度量结构，所以这算是一个提示，也许——你看，A sub T，它取值于酉群的李代数中。所以它是一形式，这些就是 N 乘 N 的矩阵，像 N 乘 N 的〔?〕矩阵或者〔?〕矩阵。P 和 X 也是这样。所以这似乎在提示，也许在更好的世界里，P 和 X，或者也许 X，或者也许 P 和 X 两者，也会成为某个规范场的分量。也许现在它会成为规范场，

**[01:01:47–01:02:18]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

> on the higher dimensional space. And then that would mean that this system has some generalization or deformation in which these extra dimensions will be visible. And so that suggests that one should study not just... one should study deformations, maybe integrable deformations of the...

在高维空间上。那样就意味着这个系统有某种推广或形变，在其中这些额外维度会变得可见。所以这就提示我们应该研究的不只是……我们应该研究形变，也许是可积形变，属于……

**[01:02:18–01:03:02]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

> of this Calogero–Moser system. When I say this Calogero–Moser system, I mean the rational Calogero–Moser system because this potential is given by a rational function. And indeed, so OK, so let's write it down. So maybe P and or X are also one forms, also components of a gauge field, of a connection.

这个 Calogero–Moser 系统的。当我说这个 Calogero–Moser 系统时，我指的是有理 Calogero–Moser 系统，因为这个势由有理函数给出。确实，好，那么让我们把它写下来。所以也许 P 和/或 X 也是一形式，也是规范场的分量、一个联络的分量。

**[01:03:09–01:03:51]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

> So we have time, so this is A sub t, that's Lagrange multiplier for the moment map, and maybe there are additional space directions, so that maybe A sub x is going to be x, and A sub y is going to be p. And so that would suggest that the Calogero–Moser system, rational Calogero–Moser system, has deformations, maybe integrable deformations.

所以我们有时间，这是 A sub t，它是矩映射的 Lagrange 乘子，也许还有额外的空间方向，所以也许 A sub x 会变成 x，A sub y 会变成 p。那样就提示 Calogero–Moser 系统、有理 Calogero–Moser 系统有形变，也许是可积形变。

**[01:03:53–01:04:36]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

> Well, the answer is yes. So, all these scenarios are realized, and they correspond to a plethora of generalizations and deformations of this model, which we'll encounter. So, three generalizations. So, there is rational Calogero–Moser, and there is trigonometric Calogero–Moser.

嗯，答案是肯定的。所有这些情景都会实现，它们对应这个模型的一大堆推广和形变，我们之后会碰到。那么，有三种推广。有有理 Calogero–Moser，还有三角 Calogero–Moser。

**[01:04:36–01:05:43]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

> also known as Sutherland, and then there is relativistic, actually there are four generalizations, elliptic, relativistic rational, rational Ruijsenaars, trigonometric Ruijsenaars–Schneider, and then there is actually elliptic Ruijsenaars–Schneider, and I'm out of space and it's a good thing because below are conjectures and still unexplored.

也叫 Sutherland，然后还有相对论的，实际上有四种推广，椭圆的、相对论有理的、有理 Ruijsenaars、三角 Ruijsenaars–Schneider，然后实际上还有椭圆 Ruijsenaars–Schneider，我快没地方写了，这倒是好事，因为下面是猜想，还是未探索的

**[01:05:43–01:06:21]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

> territory. But these arrows, they correspond to actually uncovering additional dimensions of space. And so these models correspond to different gauge theories living in different space-time dimensions. So this thing corresponds to two-dimensional Yang-Mills theory. This thing corresponds to three-dimensional Chern–Simons theory.

领域。但这些箭头实际上对应揭示额外的空间维度。所以这些模型对应生活在不同时空维数中的不同规范理论。所以这个东西对应二维 Yang–Mills 理论。这个东西对应三维 Chern–Simons 理论。

**[01:06:28–01:07:16]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

> This is some kind of hybrid topological holomorphic 2d Yang-Mills theory, and this is a so-called four-dimensional hybrid topological holomorphic Chern–Simons theory. Okay, so these are words. What do I mean by them? Where do we go from here? So let me explain.

这是某种混合的拓扑全纯二维 Yang–Mills 理论，而这是所谓的四维混合拓扑全纯 Chern–Simons 理论。好，这些只是些名词。我说它们是什么意思？从这里我们要往哪里去？让我来解释。

**[01:07:17–01:08:14]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

> Let me explain something simple. So to be in a metric, Calogero, Moser, Sutherland. This is the system where your particles now live on the circle. So R becomes R mod Z. So we replace the rational function. For some reason, it's better to write it this way.

让我解释一个简单的东西。那么，三角的 Calogero、Moser、Sutherland。这是粒子现在生活在圆周上的系统。所以 R 变成 R mod Z。所以我们替换有理函数。出于某种原因，这样写更好。

**[01:08:20–01:09:10]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

> So you can think of this as, of the system where the symmetric group, which was permuting particles, got promoted to affine, affine Weyl group. So in addition to permutations, you also have shifts by the, by the period. Period being 2 pi, yes, 2 pi, so 2 pi z. Yes. Yes.

你可以把这看成这样一个系统：原来置换粒子的对称群，提升成了仿射、仿射 Weyl 群。所以除了置换之外，你还有按周期的平移。周期是 2 pi，对，2 pi，所以是 2 pi z。对。对。

**[01:09:10–01:09:40]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

> I mean, the word should has kind of too much of imperative for this time of the day. I mean, I haven't even, I didn't even start talking about representation theory, which is behind this story. Because, you see, this is, for the moment, this is classical mechanics.

我的意思是，should 这个词在今天这个时候听起来有点太命令式了。我的意思是，我甚至还没有、我甚至还没开始讲这个故事背后的表示论。因为你看，目前这还是经典力学。

**[01:09:40–01:10:19]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

> So the presentation theory usually is associated with quantum systems. So in quantum systems, we would promote maybe P to an operator of d by dx, and we'll be looking for the eigenfunctions of the corresponding operator. Yes. Yes. It was not, right? So where was it? Oh, sorry.

表示论通常与量子系统联系在一起。在量子系统中，我们也许会把 P 提升为 d by dx 的算子，然后寻找相应算子的本征函数。对。对。不对，对吧？那么刚才说到哪儿了？哦，抱歉。


## §6 环代数、K-联络与高斯定律

**[01:10:20–01:11:00]** §6 环代数、K-联络与高斯定律 · 构造

> Okay, so this is... Just look at this term, PDX. So D means time derivative. So if you apply the transformation, I mean, students should do it at exercise session. So if G depends on time, so DX on G, and so we will get the correction term. And this correction term will be precisely mu, like commutator P with X, and so that's why you need this inhomogeneous part.

好，所以这是……就看这一项，PDX。这里的 D 指时间导数。所以如果你作这个变换——我的意思是，学生应该在习题课上做这个。如果 G 依赖时间，那么对 G 作用 D X，我们就会得到修正项。这个修正项正好就是 mu，像 P 与 X 的对易子，这就是为什么需要这个非齐次部分。

**[01:11:02–01:11:41]** §6 环代数、K-联络与高斯定律 · 构造

> So that's kind of the simplest way in classical mechanics to understand where the origin of the long transformation property of gauge fields, of connections. They're not just one form of connection. All right. So there is an old construction of Kazhdan, Kostant, and Sternberg.

所以这算是经典力学中理解规范场、联络的那种〔?〕变换性质的来源的最简单方式。它们并不只是一个联络的一形式。好。那么有一个老的构造，是 Kazhdan、Kostant 和 Sternberg 的。

**[01:11:42–01:12:53]** §6 环代数、K-联络与高斯定律 · 构造

> which explains how to get this system by a projection method. In their construction, you replace the Lie algebra of U(N) in this large phase space by the group and repeat the whole story. This is not the way to see the emergence of additional dimensions. In order to see additional dimensions, you promote You promote everything to loop space. So promote U(N) to loop algebra of U(N), or precisely to the central extension of the loop algebra. So these are now functions of an additional variable. We call it X. So X belongs to the circle. This is different font. This is not that X.

它解释了如何通过投影方法得到这个系统。在他们的构造中，你在这个大相空间中把 U(N) 的李代数替换成群，然后重复整个故事。这不是看到额外维度出现的方式。为了看到额外维度，你要提升——你把所有东西都提升到 loop 空间。也就是把 U(N) 提升到 U(N) 的 loop 代数，或者更准确地说，提升到 loop 代数的中心扩张。所以现在这些是额外变量的函数。我们把它叫做 X。这个 X 属于圆周。这是不同的字体。这不是那个 X。

**[01:12:54–01:13:48]** §6 环代数、K-联络与高斯定律 · 构造

> And so these are, okay, so this is, so E of X lives in the Lie algebra, and C is just a number, and they, so it's a, so there is a structure of Lie algebra on the space, so you take a point, you take a pointwise commutator of Lie algebra valued functions, so that would be just what's called loop algebra.

所以这些是，好，这是，E of X 取值于李代数，而 C 只是一个数，它们……所以这是一个，这个空间上有李代数结构，你取一个点，取李代数值函数的逐点对易子，这就叫做 loop 代数。

**[01:13:52–01:14:38]** §6 环代数、K-联络与高斯定律 · 构造

> And then, but the center, so the C1, C2, they disappear from the commutator, but something appears instead. That's the integral over the circle, trace E1, D, E2. So again, a very useful exercise for students is to check that this formula satisfies Jacobi identity. And so now the dual space, the dual space.

然后，但是中心，C1、C2 它们从对易子中消失了，但别的东西出现了。那就是圆周上的积分，trace E1，D，E2。所以再说一次，对学生来说一个非常有用的练习是检查这个公式满足 Jacobi 恒等式。那么现在对偶空间，对偶空间。

**[01:14:41–01:15:17]** §6 环代数、K-联络与高斯定律 · 构造

> actually consists of interesting bits. So there are, so E, X, C, and the vector space which is dual to the Lie algebra of the Kac–Moody algebra, of the current algebra, is actually the space of differential operators of first order, sometimes called lambda connections, but this is called K-connections because there is a K.

实际上由一些有趣的东西组成。有，E、X、C，而与 Kac–Moody 代数、流代数的李代数对偶的向量空间，实际上是一阶微分算子的空间，有时叫做 lambda 联络，但这里叫做 K-联络，因为有一个 K。

**[01:15:17–01:16:26]** §6 环代数、K-联络与高斯定律 · 构造

> where K, so K and C are real numbers. So E and AX are G-valued functions on S1. And the reason I wrote this, I combined A sub X and K into the first-order differential operator is that You verify that the coadjoint action, so the action on, so a sub x pairs with e, so the pairing is integral over swan trace e a sub x dx plus kc. So the claim is that if you act on the Lie algebra, by the Lie algebra in adjoint representation.

其中 K，K 和 C 是实数。E 和 AX 是 S1 上的 G 值函数。我把 A sub X 和 K 组合成一阶微分算子，原因是：你可以验证余伴随作用，也就是作用在……A sub x 与 e 配对，配对方式是圆周上的积分，trace e a sub x dx 加上 kc。所以断言是，如果你用李代数以伴随表示作用在李代数上，

**[01:16:26–01:17:11]** §6 环代数、K-联络与高斯定律 · 构造

> and compute the coadjoint action so that the pairing is preserved. And this coadjoint action will act on A as on the differential operator. And so when you integrate it to the level of the group, the loop group action on this quadruple is, so it's pointwise conjugation of E and

并计算余伴随作用，使得配对保持不变。这个余伴随作用会作用在 A 上，就像作用在微分算子上一样。所以当你把它积分到群的层级时，loop 群在这个四元组上的作用是，对 E 的逐点共轭以及

**[01:17:20–01:18:34]** §6 环代数、K-联络与高斯定律 · 构造

> gauge transformation of A. So K is invariant, and C actually transforms in a way which I will not write. But it's computable. So from that, so this is, so we should think of this E is analog of P, and X, and A sub X is analog of X. So now the commutator P of X gets promoted to the covariant derivative of E. So there is one step here which is not very motivated, but I will just do it. K is kind of an inconstant of motion, so I will fix it to be 1 once and for all.

对 A 的规范变换。K 是不变的，而 C 实际上会以某种方式变换，我就不写出来了。但它是可计算的。所以由此，这是——我们应该把 E 看成 P 的类比，还有 X，而 A sub X 是 X 的类比。所以现在 P 与 X 的对易子被提升为 E 的协变导数。这里有一个步骤动机不太充分，但我还是会这么做。K 有点像运动常数，所以我就一次性地把它固定为 1。

**[01:18:34–01:19:16]** §6 环代数、K-联络与高斯定律 · 构造

> The commutator will become the covariant derivative of E, which is the derivative plus the commutator. Now, what happens to this term ZZ dagger, or nu times 1 minus ZZ dagger? This is part of it, sorry. So this is the moment map for the action of the group on the cotangent bundle to the Lie algebra.

对易子会变成 E 的协变导数，也就是导数加对易子。那么，这一项 ZZ dagger，或者说 nu 乘以 1 减 ZZ dagger，会变成什么？这是它的一部分，抱歉。所以这是群作用在李代数的余切丛上的矩映射。

**[01:19:18–01:19:50]** §6 环代数、K-联络与高斯定律 · 构造

> So this is the moment map. So mu was that. So this is the part of mu which came from T star of the Lie algebra. And now the same part becomes that. So the new term is the derivative acting on E. Now this strange notation is that in physics this is called electric field. That's why it's called E.

所以这就是矩映射。mu 原来是那个。所以这是 mu 中来自李代数的 T star 的那部分。现在同一部分变成了那个。所以新的项是作用在 E 上的导数。这个奇怪的记号是因为在物理中它叫做电场。这就是为什么它叫 E。

**[01:19:52–01:21:02]** §6 环代数、K-联络与高斯定律 · 构造

> and this is called, I mean, vector potential. And this particular combination, so this derivative, the covariant derivative of electric field is sometimes is called the Gauss law. This is Gauss law in one space dimension, so it's maybe not that recognizable. We normally discuss Gauss law in three dimensions and we measure it by the number of flux lines, force lines of electric field piercing some surface. So we measure it by divergence of the electric field. So this is the one-dimensional divergence of electric field in a non-Abelian case. Now, this term comes from, remember, we had this copy, this n-dimensional representation of the unitary group, which we used for one thing.

而这是，我指的是，矢势。这个特定的组合，这个导数，电场的协变导数，有时叫做 Gauss 定律。这是一维空间中的 Gauss 定律，所以可能不太容易认出来。我们通常讨论三维中的 Gauss 定律，用穿过某个曲面的通量线、电力线的数目来度量它。所以我们用电场的散度来度量它。这是非阿贝尔情形下电场的一维散度。现在，这一项来自——还记得吗，我们有这个副本，这个酉群的 n 维表示，我们把它用于一件事。

**[01:21:02–01:21:32]** §6 环代数、K-联络与高斯定律 · 构造

> The use of that was when we went to the gauge, when we found the representative where diagonal representative of x, so fixing the gauge when x was diagonal did not completely use all the symmetry we had. So there was a little bit of symmetry left, and that was of diagonal transformations. And so we needed...

它的用处是在我们进入规范，在我们找到那个代表元、x 的对角代表元的时候，所以当 x 是对角的时候固定规范并没有完全用尽我们拥有的全部对称性。所以还剩下一点点对称性，就是对角变换的对称性。所以我们需要……

**[01:21:32–01:23:06]** §6 环代数、K-联络与高斯定律 · 构造

> This vector in CN to absorb this remaining symmetry. So something similar happens now in this infinite dimensional case. So the analog of X being diagonal is now A sub X is diagonal and constant. So these are constants with respect to X. Let me say a few words about this representation. This is known as Floquet–Lyapunov theory. So the question is, if you have a function, if you have a matrix-valued function, so N by N matrix-valued function on circle, so A sub X, and I studied up to

这个 CN 中的向量来吸收剩下的对称性。现在在这个无限维情形中也发生类似的事情。X 是对角的类比现在是 A sub X 是对角且常数。所以它们是关于 X 的常数。让我就这个表示说几句。这叫做 Floquet–Lyapunov 理论。问题是，如果你有一个函数，如果你有一个矩阵值函数，圆周上的 N 乘 N 矩阵值函数，也就是 A sub X，并且我研究它直到


## §7 和乐、Floquet–Lyapunov 与 Sutherland 哈密顿量

**[01:23:06–01:23:48]** §7 和乐、Floquet–Lyapunov 与 Sutherland 哈密顿量 · `ChN §3.4 p.12–13` · 定理

> transformations of this form when G is a map, it's a periodic function, periodic group-valued function. So what is the normal form, I mean, to which form can I bring this function a sub x? So what is the canonical normal form? And so I say that, I claim that you can make a sub x diagonal and constant.

通过这种形式的变换，其中 G 是一个映射，是周期函数、周期的群值函数。那么标准形式是什么，我是说，我能把这个函数 a sub x 变成什么形式？所以典范的标准形式是什么？我说，我断言你可以让 a sub x 对角且为常数。

**[01:23:48–01:24:27]** §7 和乐、Floquet–Lyapunov 与 Sutherland 哈密顿量 · `ChN §3.4 p.12–13` · 定理

> non, non, I mean, all the X dependence can be absorbed in the, in G. And so this is, like in a point of theory, well, basically, you try to solve the equation, so you, you try to make A 0, so you try to make A vanish completely by this information. Well, that would require solving an equation A equals DGG inverse.

不，不，我是说，所有对 X 的依赖都可以被吸收进 G 里。所以这就像在〔?〕理论中，基本上，你试图解方程，你试图让 A 等于 0，也就是试图通过这个变换让 A 完全消失。嗯，那需要解方程 A 等于 DGG 逆。

**[01:24:27–01:25:08]** §7 和乐、Floquet–Lyapunov 与 Sutherland 哈密顿量 · `ChN §3.4 p.12–13` · 定理

> I mean, I want to kill A. That means that, it means find G such that A can be written in this form, right? Because, yes. Well, N by N matrix. It's a Hermitian matrix. Just divide by I. Anti-Hermitian matrix. Anti. Okay, well, how to solve this equation? Well, just use that. I need to solve the...

我是说，我想把 A 干掉。那意味着，意味着找到 G 使得 A 能写成这种形式，对吧？因为，对。嗯，N 乘 N 矩阵。它是 Hermitian 矩阵。除以 I。反 Hermitian 矩阵。反的。好，那怎么解这个方程？就用那个。我需要解……

**[01:25:08–01:25:40]** §7 和乐、Floquet–Lyapunov 与 Sutherland 哈密顿量 · `ChN §3.4 p.12–13` · 定理

> equation DXG equals AX times G. So it's a first order, ordinary differential equation. You give yourself some initial condition, then you just solve. What's the problem? The problem is that by the time you come back, you are in a circle. So you start with G, let's say 0, you can choose anything you want, and then you...

方程 DXG 等于 AX 乘以 G。所以这是一阶常微分方程。你给自己一些初始条件，然后解就行了。问题是什么？问题在于，当你绕回来的时候，你是在圆周上。所以你从 G 出发，比如在 0 处，你可以随便选，然后你……

**[01:25:40–01:26:11]** §7 和乐、Floquet–Lyapunov 与 Sutherland 哈密顿量 · `ChN §3.4 p.12–13` · 定理

> You solve, so g of x will be path-ordered exponential from 0 to x integral a sub x. So this notation means Dyson series. So it's 1 plus the integral plus iterated integral. So by the time you came back, you need not arrive at the same g you started with.

你解出来，那么 g of x 会是从 0 到 x 对 a sub x 积分的路径有序指数。这个记号指的是 Dyson 级数。所以它是 1 加积分加迭代积分。所以你绕回来的时候，不一定会回到开始时的同一个 g。

**[01:26:11–01:27:52]** §7 和乐、Floquet–Lyapunov 与 Sutherland 哈密顿量 · `ChN §3.4 p.12–13` · 定理

> and so that's the abstraction to finding such G so the abstraction to kill A is holonomy monodromy so it's a path of exponential so this is some so if I start at point zero so it's some group element which has eigenvalues so the eigenvalues of G essentially the logarithms of eigenvalues of G is what enters here. So the e to the 2 pi i x1. Actually, maybe, so if 2 pi's are there, then there's no 2 pi here, and there's 2 pi here. So sine squared pi xi minus xj. Okay, so you can make, you can find g such that

所以这就是找到这样的 G 的障碍，要干掉 A 的障碍就是 holonomy、单值性，所以它是一个路径有序指数，这是某个——如果我从 0 点出发，那么它是某个群元素，它有本征值，所以进入这里的是 G 的本征值，本质上是 G 的本征值的对数。所以是 e 的 2 pi i x1 次方。实际上，也许，如果这里有 2 pi，那么这里没有 2 pi，而这里有 2 pi。所以是 sin 平方 pi xi 减 xj。好，那么你可以让、你可以找到 g 使得

**[01:27:56–01:29:11]** §7 和乐、Floquet–Lyapunov 与 Sutherland 哈密顿量 · `ChN §3.4 p.12–13` · 定理

> So you cannot find G such that DG will be equal to A times G, but you can always find G such that DG equals A times G minus G times the constant diagonal matrix. So that way you will undo this holonomy. So, okay, three minutes left. Right, so if I find the gauge, so if I make a representative for A, to be constant diagonal, there are still transformations, there are still transformations of this form which will preserve the fact that A is diagonal, but they will change diagonal values. So if you take now the G of the form e to the 2 pi i and 1, sorry, i, 1x, so remember x changes between 0 and 2 pi.

所以你找不到 G 使得 DG 等于 A 乘以 G，但你总能找到 G 使得 DG 等于 A 乘以 G 减去 G 乘以常对角矩阵。这样你就能消去这个和乐。好，还剩三分钟。对，那么如果我找到规范，也就是如果我把 A 的一个代表元取成常对角的，仍然有变换，仍然有这种形式的变换会保持 A 是对角的这个事实，但它们会改变对角值。那么如果你现在取 G 的形式为 e 的 2 pi i 和 1，抱歉，i，1x，记住 x 在 0 到 2 pi 之间变化。

**[01:29:11–01:29:53]** §7 和乐、Floquet–Lyapunov 与 Sutherland 哈密顿量 · `ChN §3.4 p.12–13` · 定理

> And my G should be periodic. So that forces numbers N to be integers. And so that will shift. So such transformation applied to A, which is diagonal, will shift Xi by an integer. So this is the affinization of the Y group, which I was talking about. And so it, and it, okay. Now, if you...

而我的 G 应该是周期的。这就迫使 N 这些数必须是整数。所以这会产生平移。这样的变换作用在对角的 A 上，会把 Xi 平移一个整数。所以这就是我刚才讲的那个〔?〕群的仿射化。它，它，好。现在，如果你……

**[01:29:53–01:30:39]** §7 和乐、Floquet–Lyapunov 与 Sutherland 哈密顿量 · `ChN §3.4 p.12–13` · 定理

> Sorry. Yes, I forgot. So, I needed to explain this thing. So these are transformations which change eigenvalues, but there are also transformations, so G of the form when thetas are constant, so these transformations will not change A at all. And so we need the analog of the Z vector to absorb this remaining symmetry coming from those vectors. And we need just one vector space C to the N, we don't need fields, we don't need X-dependent functions valid in C to the N.

抱歉。对，我忘了。我需要解释这个东西。这些是改变本征值的变换，但还有另一些变换，当 theta 为常数时的 G 的形式，这些变换根本不会改变 A。所以我们需要 Z 向量的类比来吸收来自这些向量的剩余对称性。我们只需要一个向量空间 C to the N，我们不需要场，不需要取值在 C to the N 中的、依赖 X 的函数。

**[01:30:40–01:31:50]** §7 和乐、Floquet–Lyapunov 与 Sutherland 哈密顿量 · `ChN §3.4 p.12–13` · 定理

> And so that's why, in the end, it turns out that the contribution of this, so the analog, the loop analog of this momentum, this term in the moment map becomes delta function times nu times 1 minus z, z dagger. So now I've said everything, so if you combine this plus that, set it to zero, Solve the moment map equations and then compute the Hamiltonian, which is the integral of the quadratic Casimir applied to the electric field, you will get that Hamiltonian of Sutherland. So this is how, okay, so in a few examples, I told you, I showed how one can see directly how gauge theory, simple gauge theory,

所以这就是为什么，最终结果是，这一项的贡献，也就是这个动量的类比、loop 类比，矩映射中的这一项变成 delta 函数乘以 nu 乘以 1 减 z, z dagger。好，现在我都讲完了，如果你把这个加那个组合起来，令它为零，解矩映射方程，然后计算哈密顿量，也就是把二次 Casimir 作用在电场上再积分，你就会得到 Sutherland 的那个哈密顿量。好，所以就是这样，通过几个例子，我告诉过你，我展示过如何直接看到规范理论、简单的规范理论，


## §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程

**[01:31:50–01:32:23]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

> is actually equivalent to a classical mechanical system of interacting particles. So next we'll discuss various ramifications of this story. We'll go from two-dimensional Yang-Mills theory living on smooth manifolds, maybe on cylinders or on pairs of pants. We'll generalize this story to...

实际上等价于一个相互作用粒子的经典力学系统。接下来我们会讨论这个故事的种种推论。我们会从生活在光滑流形上的二维 Yang–Mills 理论出发，也许是在圆柱面上或者裤子上。我们会把这个故事推广到……

**[01:32:23–01:33:06]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

> Yang-Mills theory on forms, and we'll get lots of integrable systems. I don't know what the spine of any manifold is, so I'll explain what I mean by form. Again, maybe it's not what other people knew. I actually, sorry, form is something, it's a word that somebody put in my mouth. I call them origamis, actually.

形式上的 Yang–Mills 理论，我们会得到很多可积系统。我不知道任何流形的脊（spine）是什么，所以我会解释我说的形式是什么意思。再说一遍，也许这不是别人所知道的。实际上，抱歉，形式是某种东西，是别人塞进我嘴里的一个词。我实际上把它们叫做折纸。

**[01:33:11–01:34:18]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

> So these are spaces with corners, junctions, and all kinds of similarities. Okay, my time is up, so see you all in the afternoon. Any questions? Yes. Okay, so maybe the impression that it was heuristic was because I was doing it in a... I mean, this is completely rigorous.

所以这些是带角、带结点以及各种类似结构的空间。好，我的时间到了，下午见。有问题吗？请讲。好，也许给人留下启发式的印象是因为我是在一个……我是说，这完全是严格的。

**[01:34:18–01:34:50]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

> and, and, well, it's, what can I say? So there are two ways of, of, of, of thinking about it. So one way is just, just straightforward generalization of the analysis from fine-dimensional algebra to Christmoudi algebra. And another way starts by saying that let's take the standard action of Yang-Mills theory, which I didn't, didn't introduce, write it in the canonical.

而且，而且，嗯，这是，我能说什么呢？所以有两种、两种、两种、两种思考方式。一种方式就是直接把分析从有限维代数推广到〔?〕代数。另一种方式一开始是说，让我们取 Yang–Mills 理论的标准作用量，我之前没有、没有引入它，把它写成正则

**[01:34:50–01:35:21]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

> formalism, so write it as a pass from Lagrangian to Hamiltonian, Yang-Mills theory in the presence of sources. So there is a new element here which corresponds to this delta function. It means that you have what's called the Wilson line in some representation. So this is the straightforward...

形式，也就是把它写成从拉格朗日量到哈密顿量的过渡，有源时的 Yang–Mills 理论。这里有一个新元素，对应这个 delta 函数。它意味着你有某个表示中的 Wilson 线。所以这是直接的……

**[01:35:21–01:35:49]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

> analysis of the Gauss law in two-dimensional Yang-Mills theory in the presence of a single Wilson line. And so tomorrow I plan to discuss what happens when you have several Wilson lines and maybe junctions and more general things. Now, the secret of this is, of course, that in two dimensions, Yang-Mills theory has no propagating degrees of freedom. So it is not very surprising that...

对存在单个 Wilson 线的二维 Yang–Mills 理论中 Gauss 定律的分析。明天我打算讨论当你有多条 Wilson 线、也许还有结点以及更一般的东西时会发生什么。当然，这里的秘密在于，在二维中，Yang–Mills 理论没有传播自由度。所以这并不太令人惊讶……

**[01:35:49–01:36:19]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

> What is called two-dimensional gauge theory is actually equivalent to something which is actually one-dimensional. One-dimensional meaning it's just, you know, classical mechanical system. There is no time and there is no space as such. These degrees of freedom, these coordinates of these particles are precisely the eigenvalues of the holonomy of the dynamical gauge field around the circle.

所谓的二维规范理论实际上等价于某个实际上是一维的东西。一维意味着它只是，你知道，经典力学系统。没有时间，也没有通常意义上的空间。这些自由度、这些粒子的坐标，正是动力学规范场绕圆周的和乐的本征值。

**[01:36:19–01:36:51]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

> And so these other examples which I mentioned in this table are similar in that way. So these are all theories which have no, essentially no local degrees of freedom. But they have global degrees of freedom. So depending on what space-time manifold you put them, you will get quite non-trivial mechanical system, classical mechanical, quantum mechanical system, when you study classical theory or quantum.

所以我在这个表里提到的其他例子在这方面也类似。这些都是本质上没有局部自由度的理论。但它们有整体自由度。所以取决于你把它们放在什么时空流形上，你会得到相当非平凡的力学系统、经典力学系统、量子力学系统，取决于你研究经典理论还是量子理论。

**[01:36:53–01:37:22]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

> The last three lectures we will be discussing much more sophisticated relations between integrable systems and gauge theories, where the theories will actually live on high-dimensional spacetimes. They will have local degrees of freedom, but there will be an additional structure. There will be a new potent operator acting in the space of states of the theory.

最后三讲我们会讨论可积系统与规范理论之间更复杂得多的关系，其中的理论实际上会生活在高维时空中。它们会有局部自由度，但会有额外的结构。会有一个新的、强有力的算子在理论的状态空间中作用。

**[01:37:22–01:38:40]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

> and the homology of this operator will turn out to be the space of states of something finite dimensional. And so that's this indirect relation. Okay. More questions? Yes. Yes, they will appear in Lagrangian, but they will only live at the point x equals to zero. So the variable z and z dagger So, Wilson line, it's a, so Wilson line, it's a, if you imagine a very heavy charged particle, so heavy quark, like top quark, top quark is very heavy, you can actually make it follow classical trajectory.

而这个算子的同调最终会变成某个有限维东西的状态空间。所以这就是这种间接的关系。好。还有问题吗？请讲。对。对，它们会出现在 Lagrangian 中，但它们只会生活在 x 等于 0 的那个点上。所以变量 z 和 z dagger，那么，Wilson 线，它是，Wilson 线，它是，如果你想象一个非常重的带电粒子，也就是重夸克，像顶夸克，顶夸克非常重，你实际上可以让它沿经典轨道运动。

**[01:38:40–01:39:09]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

> as opposed to light particles, light quarks, which are all over. You cannot squeeze them to... You cannot pinpoint them at that point in space. But heavy objects can be localized in space, and so that's what this represents. Of course, there is a bigger, better world where we sum over all Wilson lines, so we make them dynamical. So that's why we'll consider...

而轻粒子、轻夸克则到处都是。你无法把它们挤到……你无法把它们精确定位在空间中那个点上。但重的物体可以在空间中被局域化，这就是它所表示的。当然，还有一个更大、更好的世界，在那里我们对所有 Wilson 线求和，所以我们让它们成为动力学的。这就是为什么我们会考虑……

**[01:39:10–01:39:40]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

> You know, more general situations when they have dynamics of their own. And so then the sum over all lines can be represented by another field. So that would be now a non-trivial theory, two-dimensional QCD, for example. So Yang-Mills plus charged matter. So that theory in itself is not solvable, but if you expand it in the number of particles in each sector,

你知道，更一般的情形，当它们有自己的动力学时。那么对所有线求和可以用另一个场来表示。那现在就会是一个非平凡的理论，例如二维 QCD。也就是 Yang–Mills 加带电物质。所以那个理论本身不可解，但如果你按每个扇区中的粒子数展开，

**[01:39:40–01:39:59]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

> It can be approximated at least by an integrable system which is of that kind or some generalization. Okay, I think we should probably thank Nikita again and take a lunch break.

它至少可以用一个那种类型的可积系统或某种推广来近似。好，我想我们应该再次感谢 Nikita，然后去吃午饭。
