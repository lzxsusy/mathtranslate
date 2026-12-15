# Nikita Nekrasov, BIMSA 2024, Integrable Many-Body Systems and Gauge Theories · 第 4 讲（4/5）— 英中对照

英文＝转写纠错稿，中文＝对照本课程 BLK-005 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。
本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。


## §1 开场回顾与两类可观测量的提出

**[00:00:05–00:00:42]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

> Okay, Nikita Nekrasov with kitchen systems. Okay, so I would like to start by thanking the previous lecture for explaining that what we discussed yesterday was the equivariant genus, in fact the generating function of the equivariant genus or of equivariant genera.

好，Nikita Nekrasov，讲 kitchen systems〔?〕。好，我想先感谢上一讲解释了：我们昨天讨论的是等变亏格，实际上是等变亏格的生成函数，或者等变亏格族的生成函数。

**[00:00:48–00:02:10]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

> of the moduli spaces of rank-N charge-K instantons, which are mathematically torsion-free sheaves, rank-N torsion-free sheaves on P2, trivial over fixed line at infinity, and so this was This is a function, so this values, it takes values in whatever cohomology theory you prefer of a point, equivariant cohomology with respect to the group of change of trivialization of the sheaf at infinity cross GL2, which acts on P2, preserving the line at infinity.

……秩 N、电荷 K 的瞬子模空间，它们在数学上是无挠层，P2 上秩 N 的无挠层，在无穷远处的固定直线上平凡。所以这是一个函数，它的取值，它取值于你偏好的任意一点的上同调理论，关于层在无穷远处平凡化变换群 cross GL2 的等变上同调，GL2 作用在 P2 上并保持无穷远处的直线。

**[00:02:11–00:03:16]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

> And so I had parameters Q1 and Q2, which sort of live in the maximal torus of GL2, and K is the, yeah. Now this is somehow a change in notation, so this was Q3, which was e to the epsilon 3 in my lecture yesterday. And so this is a useful point of view except that it sort of treats the parameters Q1, Q2, and Q3 in a very different manner. So Q1 and Q2 are sort of very important because they rotate the space on which the sheaves live, and Q3 is just this strange parameter which you use to weight the exterior.

所以我有参数 Q1 和 Q2，它们大致生活在 GL2 的最大环面中，而 K 是那个，对。现在这是某种记号上的改变，所以这曾是 Q3，它在我昨天的讲座中是 e 的 epsilon 3 次方。所以这是一个有用的观点，只不过它有点以非常不同的方式对待参数 Q1、Q2 和 Q3。所以 Q1 和 Q2 相当重要，因为它们旋转层所生活的空间，而 Q3 只是这个奇怪的参数，你用它来给外……

**[00:03:16–00:04:41]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

> exterior powers of the tangent bundle so today we will remedy this and restore the democracy so but of course to go to the next level you have to you have to suffer a little bit and sometimes it means sorry for cultural references you have to hang on the cross so And so this is done by crossed instantons. So this is to be discussed. I want to continue the logic of the presentation. So the logic was the following, that the localization gives you a way to present this genera as sums over fixed points.

切丛的外幂。所以今天我们要纠正这一点，恢复民主。当然，要进入下一层次，你不得不受一点苦，有时这意味着——抱歉插一句文化典故——你得被钉在十字架上。所以这是通过交叉瞬子（crossed instantons）来完成的。所以这个待会儿讨论。我想继续这个讲述的逻辑。逻辑是这样的：局域化给出一种把这种亏格表示成不动点求和的方法。

**[00:04:41–00:05:22]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

> And I, without explanation, I just presented to you the fixed points as collections of partitions. And so this whole thing became just the partition function of some stat mech model. But we are not interested in partition function per se. We want to study correlation functions. And so the main question is, what are the good observables?

而且我没有解释，就只是把不动点呈现为分拆的集合。于是整个东西就变成了某个统计力学模型的配分函数。但我们对配分函数本身不感兴趣。我们想研究关联函数。所以主要问题是：哪些是好观测量？

**[00:05:22–00:06:05]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

> And as you have probably learned from the lecture by Stas Smirnov, there are two types of interesting observables. There are order operators and disorder operators. And so we will study the order and disorder operators for this model. Well, it depends. Order. Yes, yes. Over N Young diagrams.

正如你们可能从 Stas Smirnov 的讲座中学到的，有两类有趣的观测量：序算符和无序算符。所以我们将研究这个模型的序算符和无序算符。嗯，这取决于……序。对，对。在 N 个杨图之上。

**[00:06:23–00:07:01]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

> I was, I was, of course, of course, of course, yes, because they were talking to each other, they were talking to each other. In fact, somebody asked me, maybe Vanya asked me, so each of, so they had labels, alpha and beta, so alpha was talking to beta. Oh, Senya asked, sorry, sorry, sorry, sorry, that was a very important question. Okay, so border and disorder operators.

我是在，我是在，当然，当然，当然，对，因为它们彼此在对话，它们彼此在对话。事实上，有人问我，也许是 Vanya 问我，所以每个，所以它们有标签 alpha 和 beta，所以 alpha 在和 beta 对话。哦，是 Senya 问的，抱歉，抱歉，抱歉，抱歉，那是一个非常重要的问题。好，那么序算符和无序算符。

**[00:07:02–00:07:28]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

> Well, the word operator here doesn't mean much yet because I did not present this as a kind of Hamiltonian problem when you have some operators acting on some space of states, but it is also possible, and if you're interested in details, you can ask Professor Connor, who represents the same thing as a matrix element or maybe as a trace of some product of vertex operators for some.

嗯，这里『算符』这个词还没有太大意义，因为我还没有把它呈现为一种哈密顿量问题，即有一些算符作用在某个态空间上；但这也是可能的，如果你对细节感兴趣，可以问 Professor Connor，他把同样的东西表示成矩阵元，或者也许表示成某些顶点算子乘积的迹，对于某些……

**[00:07:28–00:08:02]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

> multiple toroidal algebra. And so then everything indeed has interpretation in terms of operators, but here I'm talking about operators in kind of physical sense. They should really be called observables in the sense of probability theory, complexified probability theory. Okay, so what's the difference between order and disorder? Well, order is just something, order operators are something which can be defined kind of simply.

多重环面代数。所以那时一切确实都有用算符给出的解释，但这里我说的算符是某种物理意义上的。它们其实应该被称为概率论、复化概率论意义上的观测量。好，那么序和无序的区别是什么？嗯，序就是某种东西，序算符是那种可以相当简单地定义的东西。

**[00:08:02–00:08:30]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

> Your original problem is some measure on some measurable set, maybe complexified measure, and the order operator just functions on this measurable set, so something which you can easily define to be, whose expectation value you define simply as an integral against the measure. So, well, it turns out that there are kind of smarter ways of organizing.

你原来的问题是某个可测集上的某个测度，也许是复化测度，而序算符只是这个可测集上的函数，所以是某种你可以很容易定义的东西，其期望值你简单地定义为关于该测度的积分。所以，嗯，事实证明有某种更聪明的组织方式。

**[00:08:30–00:09:42]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

> These functions, so we want to have some way of assigning an interesting quality to the collection of Young diagrams using essentially the characters which we presented last time. So let me first start by introducing the Y-observable. So Y-observable, and just anticipating Vanya's question, So the letter Y was invented for its own reasons, but indeed there is some relation to the Y functions of the Y systems. And there will be also Q functions. This is not a question, this is a name. No, the question Y was in Smirnov's talk, so I'm only talking about how.

这些函数，所以我们想有某种方式，利用我们上次呈现的特征标，给杨图的集合赋予某种有趣的性质。所以让我先引入 Y-观测量。所以 Y-观测量，先预先回答 Vanya 的问题：字母 Y 是为了它自己的理由发明的，但确实与 Y 系统的 Y 函数有某种关系。还会有 Q 函数。这不是一个问题，这是一个名字。不，那个问题 Y 在 Smirnov 的讲座里出现过，所以我只是在说如何……

**[00:09:46–00:10:14]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

> Of course, of course, of course, we will be doing exactly that. The smart thing to do is to introduce order operators, disorder operators, stare at them, you have no idea what to do with them, but then you bring them together and then life starts. Just like in the book of creation, of course. Okay, so the observable carries the letter X. X is a part of observable.

当然，当然，当然，我们会正是这么做。聪明的做法是引入序算符、无序算符，盯着它们看，你完全不知道拿它们怎么办，但然后你把它们放到一起，然后生命就开始了。当然，就像《创世记》里那样。好，所以这个观测量带有字母 X。X 是观测量的一部分。

**[00:10:14–00:11:17]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

> It's a parameter, but it is evaluated on my random variable, which is a collection of Young diagrams. And so what's the evaluation? Well, it's a product over this indices alpha from 1 to N. And then you need to remember this picture we had with blue and red boxes. So let me specify.

它是一个参数，但它是在我的随机变量上求值的，我的随机变量是杨图的一个集合。那么求值是什么？嗯，是对这些指标 alpha 从 1 到 N 的乘积。然后你需要记得我们之前那张带蓝框和红框的图。让我具体说明。


## §2 Y 可观测量的定义、有理展开、椭圆上同调与极点

**[00:11:37–00:13:00]** §2 Y 可观测量的定义、有理展开、椭圆上同调与极点 · `ChN §7.8 p.36` · 定义

> So this is, so the content with index 1, 2 of a box, which is, remember collection i and j, is just epsilon 1 times i minus 1 plus epsilon 2 times j minus 1. And this is written for the cohomological theory and for the elliptic, you just put the theta function. So what is it? So it's a rational function, so this observable takes values in the rational functions of X, so valued in, well, rational or meromorphic, depending on, again, which of X for cohomological theory, or this would be degree N line bundles on elliptic curve in the elliptic theory. And so what it does, so it's...

那么这是，一个格子的指标为 1、2 的内容，它是，记得是集合 i 和 j，就是 epsilon 1 乘以 i 减 1 加上 epsilon 2 乘以 j 减 1。这是为上同调理论写的，而对于椭圆情形，你只需放上 theta 函数。那么它是什么？它是一个有理函数，所以这个观测量取值于 X 的有理函数中，也就是说取值于，嗯，有理的或亚纯的，再次取决于，对于上同调理论是 X 的什么，或者对于椭圆理论，这会是椭圆曲线上次数 N 的线丛。那么它做什么，所以它……

**[00:13:00–00:13:32]** §2 Y 可观测量的定义、有理展开、椭圆上同调与极点 · `ChN §7.8 p.36` · 定义

> It gives you a section of a degree and line bundle whose zeros tell you the positions of the boxes which can be added to the corresponding Young diagrams, and the poles give you the positions of the boxes which can be added. So it's just a useful thing to have, and why is it useful?

它给你一个次数 N 的线丛的截面，其零点告诉你可以添加到相应杨图中的格子的位置，而极点告诉你……可以添加的格子的位置。所以这只是一个有用的东西，那它为什么有用呢？

**[00:13:33–00:15:13]** §2 Y 可观测量的定义、有理展开、椭圆上同调与极点 · `ChN §7.8 p.36` · 定义

> In the rational case, if you expand it at infinity, it gives you the Chern characters of universal sheaf evaluated at the point. Why is what? Oh, okay. Not quite. No, no. It's an accidental fact for... for A1 type theories. Yeah, for A1. It's more complicated for other theories. No, no. Y, of course, is very important in describing Seiberg–Witten curve, but it's a complicated object, actually. So we'll... I hope we'll get to the Seiberg–Witten curve. So for the N equals to 2 star theory, the...

在有理情形，如果你在无穷远处展开它，它给出在一点处求值的万有层的陈特征。为什么是什么？哦，好。不完全是。不，不。这是一个偶然的事实，对于……对于 A1 型理论。对，对于 A1。对其他理论就更复杂。不，不。Y 当然在描述 Seiberg–Witten 曲线时非常重要，但它实际上是一个复杂的对象。所以我们会……我希望我们会讲到 Seiberg–Witten 曲线。所以对于 N 等于 2 star 理论，那个……

**[00:15:13–00:15:48]** §2 Y 可观测量的定义、有理展开、椭圆上同调与极点 · `ChN §7.8 p.36` · 定义

> W, which you mentioned, which would be a point on elliptic curve, would be the ratio of Y over Y of X plus the mass. So Y itself is a very complicated object, actually. Trigonometric, well, but it's okay. So once you have this, it's kind of easy. Yeah. No, it's, okay, so both rational and trigonometric cases are special in the sense that there is a special point where you can expand things.

你提到过的 W，它会是椭圆曲线上的一个点，会是 Y 除以 Y(X 加质量) 的比值。所以 Y 本身其实是一个非常复杂的对象。三角的，嗯，但没关系。所以一旦你有了这个，就相当容易了。对。不，它是，好，所以有理情形和三角情形都是特殊的，意义上存在一个特殊点，你可以在那里展开东西。

**[00:15:48–00:16:22]** §2 Y 可观测量的定义、有理展开、椭圆上同调与极点 · `ChN §7.8 p.36` · 定义

> And on elliptic curve, you lose this property. So you have to think slightly differently globally. You just have to think about the object of elliptic cohomology this thing represents. And I just said what it is. This is the universal sheaf localized to the point.

而在椭圆曲线上，你失去这个性质。所以你必须全局地稍微不同地思考。你只需要思考这个东西所代表的椭圆上同调的对象。我刚才说了它是什么。这是局域化到该点的万有层。

**[00:16:23–00:16:52]** §2 Y 可观测量的定义、有理展开、椭圆上同调与极点 · `ChN §7.8 p.36` · 定义

> 0 inside C2, which is P2 minus P1 infinity. So it's a point which is fixed by the action of the torus. And this rank N sheaf, which, so we have rank N sheaves, which are parameterized by the moduli space. And you take the universal sheaf over the product of the moduli space at P2. And then you homologically, you know, take the homological fiber over the point at 0. And so that gives you an object.

C2 内部的 0，也就是 P2 减去无穷远处的 P1。所以这是一个被环面作用固定的点。而这个秩 N 的层，这个，所以我们有秩 N 的层，它们由模空间参数化。然后你取模空间与 P2 的乘积上的万有层。然后你同调地，你知道，取 0 处点上的同调纤维。这样就给你一个对象。

**[00:16:52–00:17:23]** §2 Y 可观测量的定义、有理展开、椭圆上同调与极点 · `ChN §7.8 p.36` · 定义

> elliptic cohomology of the moduli space, which is represented by this y-function. So of course, there is just, Andrew would have said the whole thing just in one word, without any formulas, but I mean, I'm trying to present it as a stat-mech problem, so I have to write lots of formulas. Yes, Kono. No, no, no, no, just minus one. I think so, yeah, yeah, because it's, so what this thing is, it's like the determinant

模空间的椭圆上同调，它由这个 y 函数表示。所以当然，只是，Andrew 可能会用一个词就把整个东西说完，不用任何公式，但我的意思是，我试图把它呈现成一个统计力学问题，所以我得写很多公式。是，Kono。不，不，不，不，就是负一。我想是的，对，对，因为它，所以这个东西是什么，它就像行列式

**[00:17:24–00:17:56]** §2 Y 可观测量的定义、有理展开、椭圆上同调与极点 · `ChN §7.8 p.36` · 定义

> of X minus matrix phi if this were a finite matrix. So when you expand log of something minus, you get just a single minus 1. If you had plus, then it would be minus 1 to the alternating. Unfortunately, Sasha Veselov has left, and this is the matrix phi from his lecture. Matrix M from his lecture.

X 减去矩阵 phi 的行列式，如果这是一个有限矩阵的话。所以当你展开某个带负号的东西的 log 时，你只得到一个单独的负 1。如果你有加号，那就会是交错的负 1。不幸的是，Sasha Veselov 已经离开了，这是他的讲座中的矩阵 phi。他的讲座中的矩阵 M。

**[00:17:57–00:18:30]** §2 Y 可观测量的定义、有理展开、椭圆上同调与极点 · `ChN §7.8 p.36` · 定义

> Right, right. That's why it's in quote marks. Well, this theory is not that pathological, actually. But it's just, I mean, we can discuss that. It's just that the fact that once you go to six dimensions, the parameter x becomes the choice of flat connection on torus.

对，对。这就是为什么它在引号里。嗯，这个理论其实没那么病态。只是，我的意思是，我们可以讨论那个。只是事实是，一旦你进入六维，参数 x 就变成了环面上平坦联络的选择。

**[00:18:30–00:19:08]** §2 Y 可观测量的定义、有理展开、椭圆上同调与极点 · `ChN §7.8 p.36` · 定义

> and there is no well there are special points maybe when it's trivial but there is no analog of infinity so well there are several well the perturbative regime is when Q goes to zero so this is where the whole thing just disappears okay so this is so it's this is the observable and it's kind of defined locally in terms of my random variables so I give you lambdas and we just compute this

而且没有……嗯，也许当它平凡时有一些特殊点，但没有无穷远的类比。所以嗯，有几个……嗯，微扰区间是当 Q 趋于零时，所以这是整个东西消失的地方。好，所以这就是这个观测量，它以我的随机变量局部地定义，所以我给你 lambda，我们就计算这个……

**[00:19:08–00:19:39]** §2 Y 可观测量的定义、有理展开、椭圆上同调与极点 · `ChN §7.8 p.36` · 定义

> nothing terrible happens. The only thing which is kind of unpleasant is that it is a meromorphic function, so it has poles. And as I hinted here, this expression is meant to represent something like the Chern polynomial. So if E were a vector bundle, not a sheaf, this actually would have summed up to indeed a polynomial in X.

没有发生什么可怕的事。唯一有点令人不快的是它是一个亚纯函数，所以它有极点。正如我在这里暗示的，这个表达式意在大致表示陈多项式之类的东西。所以如果 E 是一个向量丛而不是层，这实际上会加起来确实是 X 的多项式。

**[00:19:39–00:20:08]** §2 Y 可观测量的定义、有理展开、椭圆上同调与极点 · `ChN §7.8 p.36` · 定义

> And even in elliptic cohomology, it would have meant that you would have just a holomorphic section of some line bundle over E, not a meromorphic one. So it means that this, which kind of reflects the fact that it's not a good thing to restrict the sheaf at a point. It's not a very good object.

即使在椭圆上同调中，它也意味着你会只有某个线丛在 E 上的全纯截面，而不是亚纯截面。所以这意味着这反映了这样一个事实：把层限制在一点并不是一件好事。这不是一个很好的对象。


## §3 消极点与 qq-character 级数的诞生

**[00:20:09–00:20:53]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

> It turns out that there is a way to fix that problem. E to the epsilon 1, e to the epsilon 2, yeah. I'm just, so, in Andrew's lecture, he was always using multiplicative notations, and I'm kind of used to additive notations, so I'm, so epsilon is for additive, Q is for multiplicative, and the generating parameters, they have a slash, so they will not get...

事实证明有一种方法可以解决这个问题。e 的 epsilon 1 次方，e 的 epsilon 2 次方，对。我只是，所以在 Andrew 的讲座中，他总是使用乘法记号，而我有点习惯加法记号，所以我，所以 epsilon 是给加法的，Q 是给乘法的，而那些生成参数，它们带一个斜杠，所以它们不会……

**[00:21:00–00:21:39]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

> Okay, so what do I mean by remedying this problem? So let's suppose that I'm evaluating the expectation value of Y. And for convenience, let me shift the argument of Y by epsilon 1 and epsilon 2. So by definition, this means that I'm taking 1 over Z, and then take the sum over all lambdas, the measure which we had yesterday.

好，那么我说的解决这个问题是什么意思？假设我在计算 Y 的期望值。为了方便，让我把 Y 的变元平移 epsilon 1 和 epsilon 2。所以按照定义，这意味着我取 1 除以 Z，然后对所有 lambda 求和，用我们昨天有的测度。

**[00:21:40–00:22:29]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

> and then just evaluate y of x, sorry, y of, evaluate it at lambda 1. So, okay, so it will be some function, depends on epsilon here. By the way, I'm not sure we know what does it mean to study one over equivariant genus. Maybe, anyway, it might have some meaning. No, no, maybe it has a meaning.

然后只需计算 y of x——抱歉，y of——在 lambda 1 处求值。所以，好，它会是一个函数，这里依赖于 epsilon。顺便说一句，我不确定我们知道研究 1 除以等变亏格是什么意思。也许，无论如何，它可能有某种意义。不，不，也许它有意义。

**[00:22:30–00:23:04]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

> Okay, thank you. We should be careful in algebraic geometry, normalization means something completely different. So, okay, but let's just look at it. So this is my definition of expectation value, and let's just see where are the poles, so there are poles. So this expression has poles in X. So where are they? Well, let's...

好，谢谢。我们在代数几何中要小心，正规化（normalization）的意思完全不同。所以，好，但我们只管看看它。这是我关于期望值的定义，我们来看看极点在哪里，所以有极点。所以这个表达式在 X 中有极点。那它们在哪里？嗯，让我们……

**[00:23:10–00:23:49]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

> Yeah, because it cancels out. So the perturbative part is here and there, so it just cancels. For this purpose, check your notes from yesterday. Okay, so by this definition, the poles come from... So the poles happen at points of the form A alpha plus...

对，因为它抵消了。所以微扰部分在这里和那里，它就抵消了。为此，请查看你们昨天的笔记。好，所以按照这个定义，极点来自……极点出现在形如 A alpha 加……的点处。

**[00:23:50–00:25:22]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

> some linear combination for some i, j so poles and they come from the sum of all Young diagrams all collections of Young diagrams for which from configurations where the inner boundary of lambda alpha contains the box i, j so So in the ensemble of all Young diagrams, the ones in which the diagram associated to the color alpha has the box ij in here, they will contribute to the poles of this expectation value. Okay, but now let's do the following. Let's remove ij from lambda alpha.

对某些 i、j 的某个线性组合，所以是极点，它们来自对所有杨图、所有杨图集合的求和，来自那些配置，其中 lambda alpha 的内边界包含格子 i、j。所以在所有杨图的系综中，那些与颜色 alpha 相关联的图在这里含有格子 ij 的杨图，会贡献这个期望值的极点。好，但现在我们来做下面这件事。让我们从 lambda alpha 中移除 ij。

**[00:25:22–00:26:12]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

> Great if we could just copy and paste. So that way, so this is where it was, this is where it was, this is where it was. So I performed a little bit of surgery. So I removed the red box. Sorry, it's not, okay. Enjoy it a little bit more carefully. And now, now it became the blue box. And two red boxes appeared. So let me call this lambda.

太好了，如果我们能直接复制粘贴就好了。所以那样，所以这是它原来在的地方，这是它原来在的地方，这是它原来在的地方。所以我做了一点小手术。所以我移除了红框。抱歉，它不是，好。稍微更仔细地看它一下。而现在，现在它变成了蓝框。并且出现了两个红框。所以让我把这个叫做 lambda。

**[00:26:12–00:27:32]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

> alpha tilde so this is just saying it's when I say that I'm removing I'm just saying that to the collection of this type I can associate another collection where at the place alpha I replaced lambda alpha by lambda alpha tilde and so of course the contribution of that diagram So this expectation values is something finite, it has no pole at this point, but now we want to, I want to point out that the evaluation of Y, of Y of X now, without a shift, at this guy, and when X is equal to what we had before, is equal to zero. So precisely because now this box became the blue box.

alpha tilde。所以这只是说，当我说我在移除时，我只是说对于这种类型的集合，我可以关联另一个集合，在其中 alpha 位置我把 lambda alpha 替换成了 lambda alpha tilde。所以当然那个图的贡献……所以这个期望值是有穷的东西，它在这个点没有极点，但现在我们想，我想指出 Y 的求值，现在是不带平移的 Y of X，在这个东西上，并且当 X 等于我们之前的值时，等于零。正是因为现在这个格子变成了蓝框。

**[00:27:32–00:28:39]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

> and the blue boxes are in the numerator and if there is no shift then that's exactly where the zero will be. So it means that there is a chance that if I add to this observable something proportional to inverse of Y then maybe the pole will cancel if we adjust the numerator properly.

而蓝框在分子中，如果没有平移，那正好就是零点所在的地方。所以这意味着有可能，如果我给这个观测量加上某个正比于 Y 的逆的东西，那么也许如果我们适当地调整分子，极点会抵消。

**[00:28:46–00:29:17]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

> The first thing which we should do is to introduce the instanton counting parameter Q here because the weight of that diagram, the size of that diagram is one less than the size of that diagram. So since we weight diagrams with the weight Q to their size, we need to account for that. So there will be a Q in front of it, so we can think of this as a small correction because Q is small.

我们应该做的第一件事是在这里引入瞬子计数参数 Q，因为那个图的权重，那个图的大小比那个图的大小少一。所以既然我们以 Q 的图大小次方来加权图，我们需要把这个考虑进去。所以它前面会有一个 Q，所以我们可以把它看作一个小修正，因为 Q 很小。

**[00:29:18–00:30:00]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

> and then the question is what should we put in the numerator and a little bit of computation shows that according to the rules of Krich-Virginus more or less everything which is downstairs should be accompanied by the same thing upstairs shifted by x, by epsilon 3 and then there is some symmetry here which I guess it should be epsilon, maybe it should be minus epsilon

然后问题是我们应该在分子里放什么，一点计算表明，按照 Krich-Virginus〔?〕的规则，楼下的一切几乎都应该伴随楼上的同样的东西，平移 x、平移 epsilon 3，然后这里有一些对称性，我猜它应该是 epsilon，也许应该是负 epsilon。

**[00:30:00–00:31:01]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

> Okay, I will write a general formula now. Sorry, I apologize. I don't remember details of that type. And so if you're not careful, you think that's the end of it. But it turns out there is a... Yeah. So now... So we've cancelled the poles of this expression using the zeros of that expression, but the price we paid was that we had a numerator, and this has now new sets of poles, and those poles have positions which are shifted by epsilon-3 and epsilon-4. And that's the voice of the oppressed, so the epsilon-3 and epsilon-4 which we didn't use before, we didn't take them seriously, now they want to be taken seriously.

好，我现在写一个一般公式。抱歉，我道歉。我不记得那种类型的细节。所以如果你不小心，你会以为就到此为止了。但事实证明有一个……对。所以现在……所以我们用那个表达式的零点抵消了这个表达式的极点，但我们付出的代价是我们有一个分子，而现在这个分子有新的极点集合，那些极点的位置被 epsilon-3 和 epsilon-4 平移了。这就是被压迫者的声音，所以我们之前没有使用的 epsilon-3 和 epsilon-4，我们没有认真对待它们，现在它们希望被认真对待。

**[00:31:01–00:31:46]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

> And so we need to add more terms to cancel poles at A alpha plus epsilon 3 plus and also epsilon 4. And so begins the story where you kind of see proliferation of poles. You keep adding terms. They are multiplied by smaller and smaller coefficients. And then you cross your fingers and then you end up writing the whole formula for the whole series.

所以我们需要添加更多的项来抵消在 A alpha 加 epsilon 3 加以及 epsilon 4 处的极点。于是故事开始了，你有点看到极点的增殖。你不断添加项。它们乘以越来越小的系数。然后你交叉手指祈祷，最后你写出了整个级数的整个公式。

**[00:31:46–00:32:37]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

> which happens to be convergent. And that's actually a fortunate thing which was not guaranteed. And we will maybe mention some generalizations of this model where this series only makes sense as a formal power series. All right, so now I want to write the formula. So, okay, let's do it slowly. So there is a limit in the rational and trigonometric case.

它碰巧是收敛的。这其实是件幸运的事，并不保证。我们也许会提到这个模型的一些推广，在那里这个级数只作为形式幂级数才有意义。好，现在我想写这个公式。好，我们慢慢来。在有理和三角情形有一个极限。

**[00:32:37–00:33:07]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

> where you can send epsilon 3 or epsilon 4 to infinity and Q to 0 simultaneously. And that would kill some of this term, some of those terms, and make it simpler, make it look simpler. But I want to, first I want to present this formula and then we'll do certain manipulation to the whole model and we'll get to the models you want to discuss by other routes, so by the orbital procedure.

在那里你可以同时把 epsilon 3 或 epsilon 4 送到无穷大，并把 Q 送到 0。这会杀掉一些项、一些那些项，使它更简单，使它看起来更简单。但我想，首先我想呈现这个公式，然后我们会整个模型做一些操作，我们会通过其他途径，也就是通过 orbital procedure〔?〕到达你们想讨论的模型。

**[00:33:07–00:33:41]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

> But it's true that, okay, maybe I should say that if in the original measure, mu, instead of the numerator being exactly the denominator with arguments shifted by epsilon 3, my numerator was something else, like the content polynomial, then this procedure would have stopped at the...

但确实，好，也许我应该说，如果在原来的测度 mu 中，分子不是恰好将分母的变元平移 epsilon 3，我的分子是别的东西，比如内容多项式，那么这个程序会停在……

**[00:33:41–00:34:53]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

> second step numerator would be some polynomials or fixed holomorphic sections of a line bundle of appropriate degree and so they would not we would not have generated extra poles by adding this term so there are simpler models which are limits of what we discussed so the whole thing is now called the X-observable actually it's chi so this is and this observable is called the qq-character and by I think it actually has a term already at this order so this tiny correction which you would not have observed if epsilon 1 or epsilon 2 was equal to 0

第二步，分子会是一些多项式，或者适当次数线丛的固定全纯截面，所以我们不会通过添加这一项产生额外的极点。所以有一些更简单的模型是我们所讨论内容的极限。所以整个东西现在叫做 X-观测量——实际上它是 chi——所以这是，而这个观测量叫做 qq-特征标。而且我认为它在这一阶其实已经有一项，所以这个微小的修正，如果 epsilon 1 或 epsilon 2 等于 0，你就不会观察到它。

**[00:34:53–00:35:23]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

> This is what makes this, it just, it opens the window into the whole new world, actually. So this is a very important, easily overlooked factor. So this qq-character is a generalization of Q characters introduced by Frenkel and Reshetikhin. And the reason it's called QQ is not because of the one flew over the QQ nest.

这正是让这个，它只是，它实际上打开了一扇通向整个新世界的窗户。所以这是一个非常重要、容易被忽视的因素。所以这个 qq-特征标是 Frenkel 和 Reshetikhin 引入的 Q 特征标的推广。它被称为 QQ 的原因不是因为『一只飞过 QQ 巢的鸟』。


## §4 基本 qq-character 公式：全纯性和 A 参数

**[00:35:23–00:36:01]** §4 基本 qq-character 公式：全纯性和 A 参数 · `ChN §7.9 p.37` · 定理

> But because of the Q1 and Q2 parameters in this equivariant K-theory. So these are for equivariant parameters. Maybe we should call Q1, Q2. All right, so let me write the formula. Again, I apologize. So the formula is the following. So chi of x is a sum over a single Young diagram. So this actually should be called the fundamental.

而是因为这个等变 K-理论中的 Q1 和 Q2 参数。所以这些是等变参数。也许我们应该叫它们 Q1、Q2。好，让我写这个公式。再次抱歉。公式如下。chi of x 是对单个杨图的求和。所以这实际上应该叫做基本……

**[00:36:09–00:37:18]** §4 基本 qq-character 公式：全纯性和 A 参数 · `ChN §7.9 p.37` · 定理

> So there is Q to the power, the size of Young diagram. So you should think of these terms. So this corresponds to the empty diagram, and this corresponds to the single box Young diagram. And then we, yes, yes, yes. No, no, but you cannot remove a point because the rest of the ideal is there. If you remove the point, you, right.

所以有 Q 的杨图大小次方。所以你应该想想这些项。这对应空图，而这对应单框杨图。然后我们，对，对，对。不，不，但你不能移除一个点，因为理想的其余部分还在那里。如果你移除这个点，你，对吧。

**[00:37:31–00:38:19]** §4 基本 qq-character 公式：全纯性和 A 参数 · `ChN §7.9 p.37` · 定理

> Very good. Very, very good question. Oh, I erased. I already wrote it. It was a partition function of crossed instanton. No, okay. I'm joking. No, I wrote it, but I didn't explain what it is. No, we're guessing there. We're guessing there by meditating on the formula. So first we need the formula, and then we'll understand where it comes from. No, no, no, no. I did not. I did not. Okay. Times. So the ingredients are familiar to you by now.

非常好。非常、非常好的问题。哦，我擦掉了。我已经写过了。它是交叉瞬子的配分函数。不，好。我开玩笑的。不，我写过了，但没解释它是什么。不，我们是在猜。我们是通过冥思公式在那里猜。所以首先我们需要公式，然后我们会理解它从哪来。不，不，不，不。我没有。我没有。好。乘以。所以这些成分你们到现在已经熟悉了。

**[00:38:20–00:39:36]** §4 基本 qq-character 公式：全纯性和 A 参数 · `ChN §7.9 p.37` · 定理

> but the coefficients are now different so now what are we doing with them so this is x plus epsilon plus epsilon 2 plus the 3, 4 content this is x plus so I should again use the column chalk to make it more accessible so now I'm using the another version of the content where The content of the box is measured using epsilon 3 and epsilon 4. So what do you see here? So, okay, so this is some expression build out of the Y functions. It is built according to the shape of the Young diagram we are summing over. So we just, so we use the contents of the boxes of that Young diagram to shift the arguments of the Y-absorbable, which was the observable on the ensemble of N Young diagrams.

但系数现在不同了，所以现在我们用它们做什么？所以这是 x 加 epsilon 加 epsilon 2 加 3、4 内容，这是 x 加，所以我应该再次用彩色粉笔让它更容易理解。所以现在我在用另一个版本的内容，其中格子的内容是用 epsilon 3 和 epsilon 4 来度量的。你在这里看到什么？所以，好，这是由 Y 函数构建的某个表达式。它是按照我们所求和的杨图的形状构建的。所以我们只是，我们用那个杨图的格子的内容来平移 Y-观测量的变元，它曾是 N 个杨图系综上的观测量。

**[00:39:36–00:40:11]** §4 基本 qq-character 公式：全纯性和 A 参数 · `ChN §7.9 p.37` · 定理

> Those guys. And then there is a prefactor which is precisely the prefactor of Krisch-Varginas of the Hilbert scheme of points of k points where k is the size of this diagram on C2, but now the z parameter is e to the epsilon 1, so it's q1. And it is equivariant with respect to the torus which acts on this guy

那些东西。然后有一个前因子，它正是 Krisch-Varginas〔?〕的 C2 上 k 点的希尔伯特概形的前因子，其中 k 是这个图的大小，但现在 z 参数是 e 的 epsilon 1 次方，所以它是 q1。它关于作用在这个东西上的环面是等变的

**[00:40:16–00:41:17]** §4 基本 qq-character 公式：全纯性和 A 参数 · `ChN §7.9 p.37` · 定理

> with weights Q3 and Q4. So this whole thing is really just a push forward in the K-theory, in the elliptic cohomology of K-theory of the Hilbert scheme of points on C2, but this is not the C2 on which our original instantons were living. And so it's a C2 on which the torus, some torus, acts with weights Q3 and Q4. So while you were gone, I changed the argument of crucial arguments. And so now we're kind of trying to make lines slip with lamps because so they're all soft. So the guys who were just kind of silent observers for the original problem, this epsilon 3.

权为 Q3 和 Q4。所以这整个东西其实就是在 K-理论中的前推，在 C2 上点希尔伯特概形的 K-理论的椭圆上同调中，但这不是我们原来瞬子所生活的 C2。所以它是一个 C2，某个环面以权 Q3 和 Q4 作用在其上。所以趁你不在的时候，我改变了那些关键变元的变元。所以现在我们有点试图〔?〕，因为所以它们都很软。所以那些对原问题只是某种沉默观察者的家伙，这个 epsilon 3。

**[00:41:17–00:42:26]** §4 基本 qq-character 公式：全纯性和 A 参数 · `ChN §7.9 p.37` · 定理

> which was just sitting in a numerator, didn't do much, wasn't doing much, now became quite important because now they're all over the denominator of this localization formula. But, okay, you can ask why bother, why all this trouble? Well, it's worth doing that because the main theorem says that, the theorem which is elementary in this case, says that The expectation value of this observable is holomorphic in X. So all poles have been cancelled. So, in fact, it means that you can write it as a product over alpha from 1 to N of theta function X minus capital A alpha, where capital A alpha are some line bundles on the elliptic curve, which

它之前只是坐在分子里，没做多少事，没做什么事，现在变得相当重要，因为它们现在遍及这个局域化公式的分母。但，好，你可以问为什么要费这个劲，为什么要这么麻烦？嗯，值得这么做，因为主要定理说，在这个情形下是初等的定理说，这个观测量的期望值在 X 中是全纯的。所以所有极点都被抵消了。所以实际上，这意味着你可以把它写成 alpha 从 1 到 N 的乘积，每项是 theta 函数 X 减去大写 A alpha，其中大写 A alpha 是椭圆曲线上的某些线丛，它们……

**[00:42:26–00:43:34]** §4 基本 qq-character 公式：全纯性和 A 参数 · `ChN §7.9 p.37` · 定理

> encompass all the information, well, not all information, but they encompass the information about the, so they depend on Q, so capital A alpha depend on Q. We know that has exactly N zeros because, and I should have stressed that more, so the Y observable was degree N line bundle on X, because there is always one blue box more than red boxes, and I had N factors. So Y is... And you can check that my definition that these are good line bundles. And so this is degree N line bundle. So this is degree N squared, 2N minus N. So it's degree N and so on and so forth. And so again, because there are also one number of blue boxes here is also one higher than the number of red boxes.

包含所有信息，嗯，不是所有信息，但它们包含关于……的信息，所以它们依赖于 Q，所以大写 A alpha 依赖于 Q。我们知道它恰好有 N 个零点，因为——我本应更强调这一点——Y 观测量是 X 上次数 N 的线丛，因为总是蓝框比红框多一个，而我有 N 个因子。所以 Y 是……而且你可以检查我的定义，这些是好线丛。所以这是次数 N 的线丛。所以这是次数 N 的平方，2N 减 N。所以它是次数 N，等等。所以再次，因为这里蓝框的数量也比红框数量高一。

**[00:43:34–00:44:58]** §4 基本 qq-character 公式：全纯性和 A 参数 · `ChN §7.9 p.37` · 定理

> The degree of the line bundle is always, all terms contribute to the same degree. Yes, yes, sorry, it's not what I'm, yeah. Ah, okay, so you want to, okay, so are you talking about packaging N partitions into one big partition? Yes, yes, okay, so it's like, then there's something like, something like, sorry, my drawing is this, okay. I mean, we could, okay.

线丛的次数总是，所有项都贡献相同的次数。对，对，抱歉，这不是我……对。啊，好，所以你想，好，所以你是说把 N 个分拆打包成一个大的分拆吗？对，对，好，所以就像，然后有某种像，某种像，抱歉，我的图是这样，好。我的意思是，我们可以，好。

**[00:44:59–00:45:48]** §4 基本 qq-character 公式：全纯性和 A 参数 · `ChN §7.9 p.37` · 定理

> Are you asking whether there are relations where you add and remove not just boxes but partitions? Yes. No, but you see, we're getting the pole constellation in the sum over N-tuples by a single sum over a single Young diagram here. It's one diagram takes care of all. All right.

你是在问是否存在这样的关系，其中你添加和移除的不只是格子，而是分拆？对。不，但你看，我们通过对单个杨图的单个求和在这里得到了 N 元组求和中的极点星座。一个图搞定了所有。好。

**[00:45:50–00:46:20]** §4 基本 qq-character 公式：全纯性和 A 参数 · `ChN §7.9 p.37` · 定理

> As Artan was asking, what the hell is this formula? What is this formula for? So if the original partition function was just a, this normalization constant was just a push forward of one in the appropriate, in equivariant genus, it's, okay, not one, it's a push forward of the exterior tangent bundle, exterior algebra of a tangent bundle over the moduli space of torsion-free sheaves.

正如 Artan 所问的，这个公式到底是什么鬼？这个公式是干什么的？所以如果原来的配分函数只是，这个归一化常数只是 1 的适当前推，在等变亏格中，它是，好，不是 1，它是外切丛的前推，无挠层模空间上切丛的外代数。


## §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数

**[00:46:20–00:47:17]** §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数 · `ChN §7.10 p.38` · 注

> What is this formula? So to understand what this formula is, it's actually better to reformulate the definition of equivariant genus as a push-forward of one, not as a push-forward of the exterior algebra of the contagion bundle, as a push-forward of one for the abstracted manifold. So if you take the moduli space of torsion-free sheaves, but view it as accidentally sitting as a zero section in its quotient bundle. And in reality, you want to have a kind of a generic section of this quotient bundle, so you just want to have some points. So there is some, if we were in the conference on symplectic geometry, when everything is flexible and complex structures are not integrable, we would have deformed everything and just be recounting points.

这个公式是什么？所以要理解这个公式是什么，其实最好把等变亏格的定义重新表述为 1 的前推，而不是切丛的外代数〔?〕的前推，作为抽象流形〔?〕的 1 的前推。所以如果你取无挠层的模空间，但把它看作偶然地作为零截面坐在它的商丛中。而实际上，你想有这种商丛的一个一般截面，所以你只是想有一些点。所以有一些，如果我们在一个辛几何会议上，当一切都是柔性的时候，复结构不可积，我们会形变一切，然后就只是在重新数点。

**[00:47:17–00:47:47]** §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数 · `ChN §7.10 p.38` · 注

> But luckily here we are in a compact rigid situation, and so we're not allowed to count points as points, we should compute the equivariant integrals. But the message here is that there is a zero-dimensional space, zero-dimensional virtual cycle, which is represented by an integral of 1 over the cycle is represented by Kirchhoff-Virginius. So now we're going to generalize. We just generalize this problem.

但幸运的是这里我们处于紧、刚性的情形，所以我们不被允许把点当作点数，我们应该计算等变积分。但这里的信息是有一个零维空间、零维虚拟循环，它由 1 在循环上的积分表示，由 Kirchhoff-Virginius〔?〕表示。所以现在我们要推广。我们只是推广这个问题。

**[00:47:47–00:48:55]** §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数 · `ChN §7.10 p.38` · 注

> and make it look like a problem which now describes something like sheaves which live now on the cross, the promised cross, but it's a cross in the, like in quaternionic sense, so it's a cross of two complex planes which are transfers and so there is one plane where we study rank N sheaves and then somehow We bring a tunnel microscope. We bring just one. I mean, we have transverse plane, transverse inside the ambient four-dimensional space. And somehow, there is a problem of simultaneous counting of rank N sheaves on the horizontal plane and rank one sheaves on the vertical plane. And these sheaves talk to each other.

并让它看起来像一个现在描述某种层的问题，这些层现在生活在十字上，那个承诺的十字，但这是一个……有点像四元数意义上的十字，所以它是两个复平面的十字，它们是横向的，所以有一个平面我们在那里研究秩 N 的层，然后不知怎么我们带来一个隧道显微镜。我们只带来一个。我的意思是，我们有横向平面，在四维环境空间内部的横向。并且不知怎么，有一个同时计数水平平面上的秩 N 层和垂直平面上的秩一的层的问题。而这些层彼此对话。

**[00:48:57–00:50:00]** §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数 · `ChN §7.10 p.38` · 注

> So what I'm drawing here is a picture from string theory with strings, open strings connected to stacks of brains. But somehow the, so this factor is precisely the new measure. It's a usual new measure for a single Young diagram except that now the parameters are epsilon 3 and epsilon 4. So this is just the factor responsible for the ordinary integration of a Hilbert scheme of points on C2, and this is C2 with coordinates 3 and 4, which explains why we have current weights 3 and 4. And that measure, that measure here, is the measure for integration over the modulus place of rank N sheaves over the horizontal C2. And then there are some cross factors, somehow having to do with sheaves talking to each other.

所以我在这里画的是弦理论中的一幅图，弦，开弦连接到一叠膜〔?〕。但不知怎么，这个，所以这个因子正是新的测度。它是单个杨图的通常的新测度，只不过现在参数是 epsilon 3 和 epsilon 4。所以这只是负责普通积分 C2 上点希尔伯特概形的因子，而这是坐标为 3 和 4 的 C2，这解释了为什么我们有当前的权 3 和 4。而那个测度，这里的那个测度，是在水平 C2 上秩 N 层的模空间上积分的测度。然后有一些交叉因子，不知怎么与层彼此对话有关。

**[00:50:00–00:51:18]** §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数 · `ChN §7.10 p.38` · 注

> and these cross factors are these ratios of y-functions and if you, you know, go back to the definition of y-function we can make it look much more symmetric and so partially restore the democracy so the vertical guy is Yuan, vertical guy is the Yuan gauge theory and it's a Yuan gauge theory which interacts with Yuan gauge theory And so if you integrate out the degrees of freedom of this yuan gauge theory, you get an observable in yuan gauge theory. And that's this observable chi. So the eigenvalues of transformations are Q-characters. These are Q-Q-characters. These are quantum objects. If one of the Q-parameters goes to 1,

而这些交叉因子是 y 函数的这些比值，如果你，你知道，回到 y 函数的定义，我们可以让它看起来对称得多，从而部分恢复民主。所以垂直的家伙是 U(1)，垂直的家伙是 U(1) 规范理论，而它是一个与 U(1) 规范理论相互作用的 U(1) 规范理论。所以如果你积掉这个 U(1) 规范理论的自由度，你就得到一个 U(1) 规范理论中的观测量。这就是这个观测量 chi。所以转移矩阵的本征值是 Q-特征标。这些是 Q-Q-特征标。这些是量子对象。如果其中一个 Q 参数趋于 1，

**[00:51:18–00:51:55]** §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数 · `ChN §7.10 p.38` · 注

> They become Q-characters, and they become eigenvalues of transfer matrix. Ask Professor Kono. So these are, I'm told by different people, including Professor Kono, that you can describe them using toroidal algebras. So Q-characters is what you get for quantum affine, quantum loop, right? And you need to go to toroidal. Well, they actually, so actually these guys...

它们变成 Q-特征标，它们变成转移矩阵的本征值。问 Kono 教授。所以这些是，我从不同的人那里听说，包括 Kono 教授，你可以用环面代数来描述它们。所以 Q-特征标是你从量子仿射、量子 loop 得到的东西，对吧？而你需要去到环面。嗯，它们其实，所以其实这些家伙……

**[00:51:56–00:52:26]** §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数 · `ChN §7.10 p.38` · 注

> In the K-theoretic case, for K-theoretic case, Pestun and Kimura showed that these guys just generate what you call the qqW-algebra. It's W-algebra, so they are not quite commuting, so you don't want to view them as eigenvalues, but they are as close to commuting operators or eigenvalues as they could. From W-algebra.

在 K-理论情形，对于 K-理论情形，Pestun 和 Kimura 证明了这些家伙恰好生成你所谓的 qqW-代数。它是 W-代数，所以它们不完全对易，所以你不希望把它们看作本征值，但它们已经尽可能接近于对易的算符或本征值。来自 W-代数。

**[00:52:26–00:53:05]** §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数 · `ChN §7.10 p.38` · 注

> What do you call it? Now they should be called qqW-algebra, because Q1 and Q2 are unequal footing. Historically, people had Q parameter and then T parameter, and they were kind of awkward, the relation was kind of awkward. It should be just Q1 and Q2, and they're completely symmetric. qqW. So these guys, the numerator and denominator, the meaning is the following, that you can try to deform

你们叫它什么？现在它们应该叫做 qqW-代数，因为 Q1 和 Q2 处于不平等的地位。历史上，人们有 Q 参数，然后有 T 参数，它们有点别扭，关系有点别扭。应该就只有 Q1 和 Q2，它们完全对称。qqW。所以这些家伙，分子和分母，含义如下，你可以尝试形变

**[00:53:05–00:53:32]** §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数 · `ChN §7.10 p.38` · 注

> A shift in here by removing a box, I mean, removing a box means going to the ideal of lower core dimension or high dimension and moving it all down over here. So they want to shift, they deform by each other. So this guy deforms to here and this guy deforms to here. So when you open up the definition, you will have four types of terms.

这里通过移除一个格子来平移，我的意思是，移除一个格子意味着去到低余维数或高维数的理想，并把它全部向下移到这边。所以它们想要平移，它们彼此形变。所以这个家伙形变到这里，而这个家伙形变到这里。所以当你展开定义时，你会有四类项。

**[00:53:32–00:54:19]** §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数 · `ChN §7.10 p.38` · 注

> 1 plus interacts with plus, minus with minus, plus minus... Right. Yes. So, in fact, the way this formula can be understood is by... Well, the way I understand this formula is using one community of geometry, but it probably is equivalent. So, indeed, I reformulate the whole thing as a story living on C4.

1 加与加相互作用，减与减，加减……对。是。所以，实际上，这个公式可以被理解的方式是……嗯，我理解这个公式的方式是使用某种几何共同体〔?〕，但它可能是等价的。所以，确实，我把整个东西重新表述为一个生活在 C4 上的故事。

**[00:54:19–00:55:13]** §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数 · `ChN §7.10 p.38` · 注

> and so you just you have a huge so the sheaves which are supported on C2 they are when you present them as cohomology of some of essentially causal complex in the transverse direction and so you have one guy from here, one guy from here and then you just compute the homes or X so that's all there is I don't know whether this can be understood in two-dimensional terms because it's a singular surface. But that's basically it. And there is a kind of finite dimensional model for this moduli space of crossed instantons from which this can be derived by usual integration.

所以你只是，你有一个巨大的，所以那些支撑在 C2 上的层，当你把它们表示成某个横向上本质上因果的复形〔?〕的上同调时，它们是这样的，所以你有一个从这个方向来的家伙，一个从这个方向来的家伙，然后你只需计算 X 的同调〔?〕，就这些。我不知道这是否能用二维语言来理解，因为这是一个奇异的曲面。但基本上就是这样。对于这个交叉瞬子模空间，有一种有限维模型，从它可以通过通常的积分推导出这个。

**[00:55:19–00:55:46]** §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数 · `ChN §7.10 p.38` · 注

> So that's all I want to say for the moment about the order operator. And now I want to introduce disorder operator. Why is it? Because it's just a function of lambdas. Complicated, but it's an explicit function of lambdas. I'm not modifying lambdas. So disorder operator is when you give an instruction to the path integral.

所以关于序算符，我目前想说的就是这些。现在我想引入无序算符。为什么？因为它只是 lambda 的函数。复杂，但它是 lambda 的显式函数。我没有修改 lambda。所以无序算符是当你给路径积分一个指令时。


## §6 无序算符与两正交栈：X 作为 framing 等变参数

**[00:55:46–00:56:27]** §6 无序算符与两正交栈：X 作为 framing 等变参数 · `ChN §7.11 p.38` · 定义

> so that it's being computed over some kind of single configurations or it's configurations which are modified maybe in some non-local way. Yes, that's the democracy. Okay, that's full, of course, of course, of course. So there is a formula for, so there is rank N here, rank M here. Here we had the parameters A1, AN.

所以它是在某类单一组态上计算的，或者是在可能以某种非局部方式被修改过的组态上计算的。对，这就是民主。好，那就是全部，当然，当然，当然。所以有一个公式，这里秩是 N，这里秩是 M。这里我们有参数 A1、AN。

**[00:56:28–00:57:05]** §6 无序算符与两正交栈：X 作为 framing 等变参数 · `ChN §7.11 p.38` · 定义

> Here we'll have the parameters B1, BM, and an axis kind of relative, it's a distance between the centers of mass, of A's and B's. And so these, you think of them as evaluation parameters for the fundamental representations of the Yang-Yen, some kind of Yang-Yen. So I could write the formula, but maybe...

这里我们会有参数 B1、BM，还有一个 X〔?〕之类的相对量，它是 A 与 B 的质心之间的距离。所以这些，你把它们看作 Yangian 的基本表示的赋值参数，某种 Yangian。所以我可以写出公式，但也许……

**[00:57:06–00:57:56]** §6 无序算符与两正交栈：X 作为 framing 等变参数 · `ChN §7.11 p.38` · 定义

> I mean, we don't, we will not learn much more from, it's just the generalization of this form. Yes, yes. Where, where the, what K? Where do you, where do you see it appearing? Sorry. Why, why do you need to see the instanton number K? Well, because I gave you the formula for K. No, the message here is that the instanton number is shared between blue and red. So Democrats and Republicans have the same...

我是说，我们不会，我们从这里不会学到更多，这只是这个形式的推广。对，对。哪里，哪里，什么 K？你在哪里，你在哪里看到它出现？抱歉。为什么，为什么你需要看到瞬子数 K？嗯，因为我给你的就是 K 的公式。不，这里的信息是，瞬子数是在蓝色和红色之间共享的。所以民主党人和共和党人有同样的……

**[00:57:57–00:58:47]** §6 无序算符与两正交栈：X 作为 framing 等变参数 · `ChN §7.11 p.38` · 定义

> pot of money to deal with. And we just go from one to another. That's the whole story. From canceling poles to other poles. So, okay, if you like, so the, there is a slightly redundant, there is a redundancy which changes the, so we can normalize, for example, I can normalize A's.

一锅钱来支配。我们只是从一个转到另一个。这就是整个故事。从消去极点转到其他极点。好，如果你愿意，那么有一个稍微冗余，有一个冗余会改变……所以我们可以归一化，例如，我可以把 A 归一化。

**[00:58:47–00:59:20]** §6 无序算符与两正交栈：X 作为 framing 等变参数 · `ChN §7.11 p.38` · 定义

> So the center of mass is equal to zero, B is the center of mass is zero, and then you have one degree of freedom left, which is, so UM cross UN over U1, which is diagonal. This still has a center. The center of that is U1, which is where X belongs.

所以质心等于零，B 的质心等于零，然后你还剩下一个自由度，也就是，UM 叉乘 UN 除以对角的 U1。这个仍然有一个中心。它的中心是 U1，X 就属于那里。

**[00:59:21–01:00:00]** §6 无序算符与两正交栈：X 作为 framing 等变参数 · `ChN §7.11 p.38` · 定义

> So the meaning of the parameter X, the spectral parameter of the transform matrix or the Q operator or also the qq-character is that it is also kind of a framing equivariant parameter, but it's a framing which you will not see unless you have two orthogonal stacks of brains. You see, when we study sheaves on P2, And we say that the framing group is GLN. It's actually, it's not quite true. The framing group is PGLN. It's GLN modular.

所以参数 X 的意义，也就是转移矩阵、Q 算符，或者也是 qq-特征标的谱参数的意义，在于它也是一种框架等变参数，但这是一个除非你有两叠正交的膜，否则你不会看到的框架。你看，当我们研究 P2 上的层时，我们说框架群是 GLN。其实，这并不完全正确。框架群是 PGLN。它是 GLN 模去

**[01:00:00–01:01:27]** §6 无序算符与两正交栈：X 作为 framing 等变参数 · `ChN §7.11 p.38` · 定义

> in the center. Now if I do two stacks, so then the kind of framing group will be GLM cross GLN, modular C-star, and now one C-star appears, and that's why X becomes, that's how X comes to life. Okay, so disorder operators are also known as surface defects, and there are many of them, and these are, obtained by a procedure which which also comes in several flavors so maybe I will I will explain but let me explain first of all what what I'm trying what is it that I'm trying to do in maybe geometrically so geometrically we were studying we were studying sheaves on P2

中心。现在如果我用两叠，那么框架群之类的就会是 GLM 叉乘 GLN，模去 C-star，现在出现了一个 C-star，这就是为什么 X 变成，这就是 X 活起来的方式。好，所以无序算符也称为面缺陷，它们有很多，而这些是通过一个也有好几种类型的程序得到的，所以也许我会，我会解释，但首先让我解释我，我在尝试做什么，也许从几何上，所以几何上我们在研究，我们在研究 P2 上的层


## §7 从 Wilson loop 到余维二曲面缺陷：抛物 sheaf 与旗

**[01:01:28–01:02:01]** §7 从 Wilson loop 到余维二曲面缺陷：抛物 sheaf 与旗 · `ChN §7.7 p.36; §7.11 p.38` · 构造

> which were trivialized, which were trivial on line of infinity. And so that was related to doing gauge theory, UN gauge theory on R4, which is C2, which is P2 minus this line. Now in gauge theory, gauge theory means there is some kind of path integral over gauge fields, some Yang-Mills section.

它们在无穷远线上是平凡的。所以这与做规范理论有关，在 R4 上做 UN 规范理论，R4 就是 C2，是 P2 减去这条线。那么在规范理论中，规范理论意味着对规范场做某种路径积分，某个 Yang–Mills 作用量。

**[01:02:08–01:02:36]** §7 从 Wilson loop 到余维二曲面缺陷：抛物 sheaf 与旗 · `ChN §7.7 p.36; §7.11 p.38` · 构造

> Now, in gauge theory, you can study observables also. So this is also meant to be a limit of stat-mechanical problem. And typical observables which people study in gauge theory are the holonomies of Wilson lines, Wilson loops. So you take a contour. So this is the real contour. You take a holonomy.

现在，在规范理论中，你也可以研究可观测量。所以这也应该是一个统计力学问题的极限。人们在规范理论中研究的典型可观测量是 Wilson 线的和乐、Wilson 圈。所以你取一条围道。所以这就是真正的围道。你取一个和乐。

**[01:02:36–01:03:09]** §7 从 Wilson loop 到余维二曲面缺陷：抛物 sheaf 与旗 · `ChN §7.7 p.36; §7.11 p.38` · 构造

> You take its trace and some representation, and then you study the averages. These are quite respectable things to do, and people in the largest QCD study them on supercomputers. Unfortunately, in our world, when everything is formulated in terms of holomorphic bundles or sheaves, we don't have access to those observables. Now, fortunately, if you do knot invariants using Chern–Simons theory,

你取它在某个表示下的迹，然后研究平均值。这些都是相当体面的事情，格点 QCD 里的人们在超级计算机上研究它们。不幸的是，在我们的世界里，当一切都用全纯丛或层来表述时，我们无法接触这些可观测量。现在，幸运的是，如果你用 Chern–Simons 理论研究纽结不变量，

**[01:03:09–01:04:19]** §7 从 Wilson loop 到余维二曲面缺陷：抛物 sheaf 与旗 · `ChN §7.7 p.36; §7.11 p.38` · 构造

> You know that in three-dimensional, so in three dimensions, such observable can also be understood as a disorder operator because in Chern–Simons theory, having a knot or a link, we need to ask Vanya to draw us a picture of a knot. So if I have an observable like that associated with some contour, the gauge field on which we perform the path integral has a singularity, and the singularity is such that the curvature of the gauge field now has a delta function source support on this curve, and the actual magnitude of the curvature singularity is related to the representation which evaluates the Wilson line. So we can generalize that aspect of the Wilson line

你知道在三维中，所以在三维中，这样的可观测量也可以被理解为一个无序算符，因为在 Chern–Simons 理论中，有了一个纽结或链环，我们需要请 Vanya 给我们画一张纽结的图。所以如果我有一个与某条围道关联的这样的可观测量，我们做路径积分所依据的规范场有一个奇点，这个奇点是这样的：规范场的曲率现在在这条曲线上有一个 delta 函数源支撑，而曲率奇点的实际大小与计算 Wilson 线的表示有关。所以我们可以把 Wilson 线的这个方面推广

**[01:04:19–01:05:09]** §7 从 Wilson loop 到余维二曲面缺陷：抛物 sheaf 与旗 · `ChN §7.7 p.36; §7.11 p.38` · 构造

> to four dimensions and define the observables which will be a co-dimension two defects. Now, in the language, so this co-dimension two defects can be defined in many, many ways. One of them, so in the language of algebraic geometry, if you have a complex surface and now C is complex curve, and I was interested in studying sheaves over S, I can now impose the condition that

到四维，并定义那些将是余维二缺陷的可观测量。现在，用……的语言，所以这些余维二缺陷可以用很多很多方式定义。其中之一，用代数几何的语言，如果你有一个复曲面，而 C 是复曲线，我感兴趣的是研究 S 上的层，现在我可以强加条件：

**[01:05:09–01:06:20]** §7 从 Wilson loop 到余维二曲面缺陷：抛物 sheaf 与旗 · `ChN §7.7 p.36; §7.11 p.38` · 构造

> The restriction of my sheaf on the curve comes with the flag of subsheaves. And I could define a new moduli space which parameterizes not just the sheaves on the whole surface, but the flags of subsheaves of the restriction of the sheaf on the curve. And we can also do it in a more logical sense that If your curve, for example, is defined by some equation locally, so suppose the curve is defined by the equation Z2 equals to zero, equation of C, then we can study the flag of subsheaves of my sheaf defined globally, requiring that they fit into the sequence where the last term is the sheaf multiplied by the equation.

我的层在曲线上的限制带有一个子层的旗。我可以定义一个新的模空间，它不仅参数化整个曲面上的层，还参数化层在曲线上的限制的子层的旗。我们也可以从更局部的意义上来做：如果你的曲线，例如，局部地由某个方程定义，那么假设曲线由方程 Z2 等于零定义，即 C 的方程，那么我们可以研究全局定义的我的层的子层的旗，要求它们构成一个序列，其中最后一项是该层乘以这个方程。

**[01:06:20–01:06:47]** §7 从 Wilson loop 到余维二曲面缺陷：抛物 sheaf 与旗 · `ChN §7.7 p.36; §7.11 p.38` · 构造

> The sections of that sheaf are the ones which are divisible by Z2, so they have to vanish on this curve. And so that's morally the story which we are going to follow. So this is analogous to the well-studied problem in the world of holomorphic bundles of curves, where you fix a parabolic structure at points.

那个层的截面就是那些能被 Z2 整除的截面，所以它们必须在这条曲线上消失。所以大致上这就是我们要遵循的故事。这类似于曲线上的全纯丛领域中一个被充分研究的问题，在那里你在一些点上固定抛物结构。

**[01:06:47–01:07:27]** §7 从 Wilson loop 到余维二曲面缺陷：抛物 sheaf 与旗 · `ChN §7.7 p.36; §7.11 p.38` · 构造

> So just think of curves as divisors, so you now fix parabolic structure divisors. So that can be defined in any dimension. E is torsion-free on S. Okay, so now, there's no Hilbert, I did not talk about Hilbert, I didn't say word Hilbert scheme, where did you get it? Okay, it was... No, no, we have the modulus place of ships. Okay, if the ships were of rank 1,

所以只要把曲线想成除子，那么你现在固定抛物结构除子。所以这可以在任何维数中定义。E 是 S 上的无挠层。好，那么现在，没有 Hilbert，我没有谈 Hilbert，我没有说 Hilbert 概形这个词，你从哪里得来的？好，那是……不，不，我们有层的模空间。好，如果这些层是秩 1 的，

**[01:07:27–01:08:04]** §7 从 Wilson loop 到余维二曲面缺陷：抛物 sheaf 与旗 · `ChN §7.7 p.36; §7.11 p.38` · 构造

> And S were P2, there could be Hilbert scheme of points on C2, and then we would be studying, I forgot what it's called. This condition tells you what type of singularity the curvature has. So it's the eigenvalues of this matrix J which multiplies. So now it's a two-dimensional delta function which is supported on this curve C. And the eigenvalues of J tell you that there is a flag.

而 S 是 P2，那可能有 C2 上点的 Hilbert 概形，然后我们会研究，我忘了它叫什么了。这个条件告诉你曲率具有什么类型的奇点。所以就是相乘的那个矩阵 J 的特征值。所以现在它是一个二维 delta 函数，支撑在曲线 C 上。而 J 的特征值告诉你存在一个旗。

**[01:08:04–01:08:40]** §7 从 Wilson loop 到余维二曲面缺陷：抛物 sheaf 与旗 · `ChN §7.7 p.36; §7.11 p.38` · 构造

> of subspaces. So this is a non-Abelian gauge field. It's a non-Abelian curvature, but close to the... So this is a transverse picture. This is my curve C. So this is some... So locally, I'm kind of embedding a bunch of Abelian vortices into the non-Abelian gauge group.

子空间的旗。所以这是一个非阿贝尔规范场。这是非阿贝尔曲率，但靠近……所以这是一张横截面的图。这是我的曲线 C。所以这是某个……所以在局部，我有点像是在把一堆阿贝尔涡旋嵌入非阿贝尔规范群中。

**[01:08:40–01:09:24]** §7 从 Wilson loop 到余维二曲面缺陷：抛物 sheaf 与旗 · `ChN §7.7 p.36; §7.11 p.38` · 构造

> And so how I embed is determined by this matrix J. But now you can order your vertices by the strength, and so that tells you what is the flag of subspaces. So this is the delta function of Z2, Z2 bar. So this is Z2 plane. It doesn't have to be Z2, it's just that, again, traditionally we place the surface defect along Z1. Okay, so it turns out there is a very convenient construction which...

我如何嵌入由这个矩阵 J 决定。但现在你可以按强度给你的顶点〔?〕排序，这就告诉你子空间的旗是什么。所以这是 Z2、Z2 bar 的 delta 函数。所以这是 Z2 平面。它不必是 Z2，只是，还是那样，传统上我们把面缺陷沿着 Z1 放置。好，所以事实证明有一种非常方便的构造，它……


## §8 orbifold 构造、Z_N 染色与投影到普通 sheaf

**[01:09:24–01:10:42]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

> realizes this parabolic structure via kind of an orbifold story. And so imagine that we were doing gauge theory not on Z1-Z2 plane, but on Z1-Z2 tilde plane, where Z2 tilde to the N is equal to Z2. This N happens to coincide with the rank of gauge group. It doesn't have to, but for my applications, it will be. So imagine that I'm doing something simple on the covering space, Z1, Z2 tilde, but then I try to project. I project on Z1, Z2 planes. Now, as a complex manifold, the quotient of C, so what I'm doing,

通过某种轨形故事实现这个抛物结构。所以想象我们不是在做 Z1-Z2 平面上的规范理论，而是在 Z1-Z2 tilde 平面上，其中 Z2 tilde 的 N 次方等于 Z2。这个 N 恰好与规范群的秩相同。它不一定要相同，但就我的应用而言，会相同。所以想象我在覆盖空间 Z1、Z2 tilde 上做某种简单的事情，但然后我尝试投影。我投影到 Z1、Z2 平面上。现在，作为一个复流形，C 的商，所以我在做的是，

**[01:10:42–01:11:21]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

> quotient of C cross C by ZN. There is no land space yet, and there will not be in this part of the talk, because I'm not, I'm quotienting C by ZN, not C cross C by ZN, just C. And I'm using the fact that unlike C cross C, C mod ZN is just C. And that's the proof. But there is something, something happens at the origin, so...

把 C 叉乘 C 除以 ZN。目前还没有 land 空间〔?〕，而且在这部分讲座中也不会有，因为我不是，我是把 C 除以 ZN，不是把 C 叉乘 C 除以 ZN，只是 C。我利用的是这样一个事实：与 C 叉乘 C 不同，C mod ZN 就是 C。这就是证明。但有一个东西，在原点发生了一些事情，所以……

**[01:11:21–01:12:07]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

> So, of course, if you just think about what I did, I did some kind of cone. I took the space, I cut out the cone, and then I identified the point. So, there is something happens, something happens at the origin, some kind of defect. So, let me now give you the definition, which is rigorous, and then we can see whether it is illustrated by those pictures. So, the definition is the following.

当然，如果你只想一下我做了什么，我做了一种锥〔?〕。我取了这个空间，切掉了锥〔?〕，然后把点等同起来。所以，有某个东西发生，在原点有某种事情发生，某种缺陷。所以，现在让我给你们定义，这是严格的，然后我们可以看它是否被那些图所说明。所以，定义如下。

**[01:12:13–01:13:47]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

> We define new measure on the same set, on the set of n-tuples. So I'm taking the same set, but I'm now defining new measure which is more refined. It is refined in the following sense. In addition to the characters with respect to the torus with parameters q1, q2, q3, we will now keep track of the representations, representation content of the secret group Zn. And so this group gamma, we should think of this group gamma as acting in a four-dimensional space C4 by rotating Z2 and Z4 coordinates in opposite directions. So it's actually part of the Calabi-Yau 4 structure.

我们在同一个集合上定义新测度，在 n 元组的集合上。所以我取同一个集合，但现在我定义更精细的新测度。它在以下意义上更精细。除了关于参数为 q1、q2、q3 的环面的特征标之外，我们现在还要追踪表示，追踪循环群 Zn 的表示内容。而这个群 gamma，我们应该把这个群 gamma 看作在四维空间 C4 中通过沿相反方向旋转 Z2 和 Z4 坐标来作用。所以它实际上是 Calabi–Yau 4 结构的一部分。

**[01:13:48–01:15:14]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

> So there is Z4 tilde, and so the action is Z1, Z2 tilde, Z3, Z4 tilde goes to omega roots of unity. So this is the gamma action. In addition, and that's the tricky thing, which is, so in addition this group gamma acts in the framing space. So what that means, it means that The n-dimensional vector space C to the n, which is the fiber of my torsion-free sheaves at infinity, the space n becomes, so I'm taking it to be the regular representation of gamma. So that way, this has to do with the fact that I'm taking the maximal flag of subsheaves. If you choose other representations, and if gamma is not of this

所以有 Z4 tilde，那么作用是 Z1、Z2 tilde、Z3、Z4 tilde 变成 omega 的单位根。所以这是 gamma 作用。此外，棘手的地方在于，这个群 gamma 还作用在框架空间上。那意味着，n 维向量空间 C 的 n 次方，也就是我的无挠层在无穷远处的纤维，空间 n 变成，我把它取为 gamma 的正则表示。这样，这与我在取子层的极大旗有关。如果你选择别的表示，并且如果 gamma 不是这个

**[01:15:14–01:15:50]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

> Then it would correspond to more general flux, which I don't want to start here. So, different eigenvalues and, right, precisely, precisely. No, no, because by description I don't see this matrix. My description is not in terms of solving, I'm not solving equations, instanton equations with a singularity. I'm doing something else. I'm just saying that I'm doing an algebraic geometric construction which

那它就对应更一般的通量，我不想在这里开始讨论。所以，不同的本征值，而且，对，正是，正是。不，不，因为按我的描述我看不到这个矩阵。我的描述不是用求解，我不是在求解方程、带奇点的瞬子方程。我在做别的事情。我只是说我在做一个代数几何构造，它

**[01:15:50–01:16:33]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

> which is meant to correspond to differential geometric construction involving those delta functions. That's the thing. You see, we are doing gauge theory here. So for us, this doesn't seem to, I mean, we don't see those directions. But we will see them when we will write the formulas for qq-characters. So that's something to keep in mind. Okay, so now the rule is the following. So we now assign

它意在对应涉及那些 delta 函数的微分几何构造。就是这样。你看，我们在这里做的是规范理论。所以对我们来说，这似乎并不，我是说，我们看不到那些方向。但当我们写出 qq-特征标的公式时，我们就会看到它们。所以这是要记住的事情。好，那么现在规则如下。我们现在来赋值

**[01:16:36–01:17:10]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

> I mean, I want to assign some quantity, some quality, actually, to the parameters A alpha, epsilon 1, epsilon 2, epsilon 3, epsilon 4. And I don't want to call it color because I already said that we have N colors. I don't want to call it N-ality because it's kind of an ugly word. So I just call it...

我是说，我想给参数 A alpha、epsilon 1、epsilon 2、epsilon 3、epsilon 4 赋予某个量，其实是某种性质。我不想叫它颜色，因为我已经说过我们有 N 种颜色。我不想叫它 N-ality，因为这词有点丑。所以我就叫它……

**[01:17:10–01:17:40]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

> brackets of the legend. And so let's call this, so we call it C of alpha. So these guys, these things are valued in, they're valued in the N, which is not the group, but it's a group of representations, of irreducible representations of my group gamma, which happens to coincide with the N, but it's kind of an accident.

legend 的括号〔?〕。所以让我们叫它，我们叫它 C of alpha。所以这些家伙，这些东西取值于，它们取值于 N，这不是那个群，而是一个表示群，是我的群 gamma 的不可约表示的群，它恰好与 N 一致，但有点偶然。

**[01:17:42–01:18:16]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

> So C, so for the regular representation, the function C should be a one-to-one, kind of one-to-one correspondence between the sets of, between set 1 to N and the sets of irreps of gamma. So let me label irreps of gamma by integers from 0 to N-1.

所以 C，那么对于正则表示，函数 C 应该是一一对应，一种从集合 1 到 N 与 gamma 的不可约表示集合之间的一一对应。所以让我用 0 到 N-1 的整数标记 gamma 的不可约表示。

**[01:18:16–01:18:48]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

> r index gamma, it's a representation in which the generator omega acts by multiplication by e to the 2 pi square root of minus 1 omega over n. So this is the definition of r omega. And so C is some way of coloring by assigning to all my colors, which were originally numbers for 1 to n, an additional label.

r 下标 gamma〔?〕，它是一个表示，其中生成元 omega 通过乘以 e 的 2 pi 根号负 1 omega 除以 n 次方来作用。所以这是 r omega 的定义。而 C 是某种着色方式，给我所有的颜色——它们原本是从 1 到 n 的数字——赋予一个额外的标签。

**[01:18:48–01:19:44]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

> And if you like, we can just take C alpha to be alpha minus 1, with one possible column. Now, 0 means trivial representation, so R0 is a trivial representation. So epsilon 2 is assigned 1, and that's meant to represent this fact. Epsilon 3 is 0, and epsilon 4 is minus 1. And now the definition of the measure is simply, so new measure of lambda 1.

如果你愿意，我们可以直接取 C alpha 为 alpha 减 1，带一个可能的列〔?〕。现在，0 意味着平凡表示，所以 R0 是平凡表示。于是 epsilon 2 被赋予 1，这是为了表示这个事实。Epsilon 3 是 0，而 epsilon 4 是负 1。现在测度的定义很简单，那么 lambda 1 的新测度。

**[01:19:45–01:20:59]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

> lambda N is the product over the same, I don't know, alpha, beta, boxes, the same set we had before, but now we only keep those terms for which the combined quality of the expression, so if I write it generically as a linear combination N alpha A alpha plus K1 epsilon 1 plus K2 epsilon 2 plus K3 epsilon 3. So we only keep those factors in this product for which the sum N alpha times C alpha plus K2 is equal to 0 modulo N. So I'm doing less work. I had a complicated formula which was a product

lambda N 是在同样的，我不知道，alpha、beta、盒子，我们之前有的同一个集合上的乘积，但现在我们只保留那些项，这些项的表达式组合荷，所以如果我把它一般地写成一个线性组合 N alpha A alpha 加 K1 epsilon 1 加 K2 epsilon 2 加 K3 epsilon 3。我们只保留这个乘积中那些满足 N alpha 乘以 C alpha 加 K2 的和等于 0 模 N 的因子。所以我做的工作更少了。我原本有一个复杂的公式，是一个乘积

**[01:20:59–01:21:36]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

> There was a bunch of factors, factors being theta functions, numerator and denominator, and just crossing those terms which don't obey this selection rule. And the same set of Young diagrams. Young diagrams, the same. The measure is new. And one more addition, which makes it more interesting, is that now I have more instanton weights.

有一堆因子，因子是 theta 函数，分子和分母，只需划掉那些不服从这个选择规则的项。而且杨图是同一组。杨图，一样。测度是新的。还有一个补充，使它更有趣，就是现在我有更多的瞬子权。

**[01:21:36–01:22:06]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

> So these instanton weights have to do with the fact that my parabolic sheaves had topology along the curve. And so to keep track of all the first Chern classes of the quotient sheaves, I have new numbers. And so I have new fugacities. So what are these k omegas? So k omega is the number, it's the sum, over alpha from 1 to N.

所以这些瞬子权与我的抛物层沿着曲线具有拓扑这件事有关。所以为了追踪商层的所有第一陈类，我有一些新的数。所以我有新的逸度。那么这些 k omega 是什么？所以 k omega 是那个数，它是对 alpha 从 1 到 N 的求和。

**[01:22:06–01:23:02]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

> It's the number of boxes in the Young diagram lambda alpha such that C alpha plus J minus 1 is equal to omega modulo N. So literally what I'm doing, I'm coloring my Young diagrams in N colors. I'm coloring them vertically. So for example, so this is alpha equals to 1.

它是杨图 lambda alpha 中满足 C alpha 加 J 减 1 等于 omega 模 N 的盒子数。所以字面上我在做的，是用 N 种颜色给我的杨图着色。我竖直地给它们着色。所以例如，这是 alpha 等于 1。

**[01:23:03–01:23:37]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

> alpha equals to 5, let's say, and alpha equals to N. So the color of the first column of the first diagram, this is color 0. And so the next, so this is 1. And then if I have a column number N plus 1, in the first diagram it will also have color 1, 2N plus 1, and so on.

假设 alpha 等于 5，还有 alpha 等于 N。那么第一个图的第一列的颜色，这是颜色 0。接下来，这是 1。然后如果我有编号为 N 加 1 的列，在第一个图中它也会有颜色 1，2N 加 1，等等。

**[01:23:37–01:24:25]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

> On diagram number 5, the color 0 will start at the column number 5. And then, yes. Yes, yes, yes, yes, we'll get there. I did not explain to you how to reconstruct the original sheaf from this collection of Young diagrams. I mean, these Young diagrams enumerate the fixed points on the new moduli space. So you just...

在第 5 号图上，颜色 0 会从列号 5 开始。然后，对。对，对，对，对，我们会讲到的。我还没有向你们解释如何从这族杨图重建原来的层。我是说，这些杨图枚举了新模空间上的不动点。所以你只要……

**[01:24:26–01:24:59]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

> But as I promised, I mean, this should be disorder operator. It should be an observable. So there should be a way of saying that this whole thing is associated to a configuration we start with. And so now I will apologize to Vanya and explain that this N-tuple of Young diagrams is not the N-tuple of Young diagrams over which we are sitting on the moduli space of torsion of the sheaves.

但正如我承诺的，我是说，这应该是一个无序算符。它应该是一个可观测量。所以应该有一种方式说明这整个东西与我们开始时的某个组态相关联。所以现在我要向 Vanya 道歉并解释，这个 N 元组的杨图并不是我们在无挠层模空间上所依据的那个 N 元组杨图。

**[01:25:02–01:25:40]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

> So there's a map, and this is, I mean, combinatorist. So there's a map from the collection, from the set of n-tuples of Young diagrams to the set of n-tuples of Young diagrams. So this is kind of a projection. It's a projection which corresponds to the projection from the moduli space of parabolic sheaves to the moduli space of sheaves. So forgetting about the parabolic structure.

所以有一个映射，而且这是，我是说，组合的。所以有一个从这族，从 n 元组杨图的集合到 n 元组杨图的集合的映射。所以这有点像投影。这个投影对应于从抛物层模空间到层模空间的投影。也就是忘掉抛物结构。


## §9 纤维的 quasi-map 结构与 KZB 方程

**[01:25:40–01:26:16]** §9 纤维的 quasi-map 结构与 KZB 方程 · `ChN §7.11 p.39–40` · 定理

> And so what is this map? This map, I don't want to make a silly mistake, I want to make a smart mistake. The map is the following, that the dual, so the part, the jth part of the dual partition to the partition capital lambda alpha is equal to the alpha plus n times j minus 1 part of the partition lambda alpha.

那么这个映射是什么？这个映射，我不想犯一个愚蠢的错误，我想犯一个聪明的错误。映射如下：对偶，所以分拆大写 lambda alpha 的对偶分拆的第 j 部分，等于分拆 lambda alpha 的第 alpha 加 n 乘以 j 减 1 部分。

**[01:26:17–01:27:21]** §9 纤维的 quasi-map 结构与 KZB 方程 · `ChN §7.11 p.39–40` · 定理

> So this is the map. So the claim is that this crazy measure, which is obtained by crossing out lots of terms, when you sum over, so you sum over, call this map pi, pi inverse of lambda 1 lambda n of mu nu is equal to the old measure evaluated on this capital lambdas.

所以这就是那个映射。断言是，这个通过划掉很多项得到的疯狂测度，当你对……求和时，所以你对，把这个映射叫 pi，pi 逆的 lambda 1、lambda n 的 mu nu〔?〕等于在那些大写 lambda 上取值的旧测度。

**[01:27:21–01:28:51]** §9 纤维的 quasi-map 结构与 KZB 方程 · `ChN §7.11 p.39–40` · 定理

> times an observable. An observable can be understood as the sum or integral over the space of parabolic sheaves, parabolic structures on the given shift. On the given shift associated with these things, it's essentially, again, the integral of 1, but now it's weighted with these weights where case are related to the first Chern classes of the quotient sheaves. So the Q, the old Q is the product. So here we, very good, so there is of course capital Q to the size of this big partitions and then there is a, so it is better to reorganize the sum in terms of the

乘以一个可观测量。可观测量可以理解为对抛物层空间、对给定 shift〔?〕上的抛物结构的求和或积分。在与这些东西关联的给定 shift〔?〕上，它本质上还是对 1 的积分，但现在用这些权加权，其中这些 k〔?〕与商层的第一陈类有关。所以 Q，旧的 Q 是乘积。所以这里我们，很好，所以当然有大写 Q 的这个大分拆的大小次方，然后还有一个，所以最好用……来重新组织这个求和

**[01:28:52–01:30:00]** §9 纤维的 quasi-map 结构与 KZB 方程 · `ChN §7.11 p.39–40` · 定理

> Variables Q-Omega defined in this way, where Z-1, where Z-Omega plus N is equal to Q-Z-Omega. And that's the beginning of the elliptic curve. So you see that you have a collection of particles, which you have an infinite collection of particles, but If you translate the label of a particle by N, you just get another copy of the particle on the symplectic curve, if you mod out by multiplication by capital Q. And so this thing becomes actually precisely the omega times the first Chern class of the associated quotient. But this is, anyway, this is explicit, despite the appearances, it's an explicit formula, explicit combinatorial formula.

以这种方式定义的变量 Q-Omega，其中 Z 减 1，其中 Z-Omega 加 N 等于 Q-Z-Omega。而这就是椭圆曲线的开端。所以你看，你有一族粒子，你有一个无限的粒子族，但如果把粒子的标签平移 N，只要模去乘以大写 Q，你就在辛曲线上得到粒子的另一个副本。所以这个东西实际上正好变成 omega 乘以相关商的第一陈类。但无论如何，尽管表面上如此，这是显式的，它显式地是一个公式，显式的组合公式。

**[01:30:00–01:31:10]** §9 纤维的 quasi-map 结构与 KZB 方程 · `ChN §7.11 p.39–40` · 定理

> and and now we can so we just need to understand maybe how how big how big how large are the fibers of this map so this map it's actually infinity to one the pre-image of each collection of partitions is an infinite set but this set has an interesting structure which Again, should remind you the, well, it has to do with maps, with quasi-maps to flag variety. So let me just explain maybe a few simple things. So if I look at the formula for lambda 1, so if alpha equals to 1, well, when J equals to 1, then by this formula this is equal to lambda 1.

而且现在我们可以，所以我们只需要理解也许这个映射的纤维有多大，这个映射实际上是无穷对一的，每个分拆族的原像是一个无限集合，但这个集合有一个有趣的结构，它再次应该让你想起〔?〕，嗯，它与映射有关，与到旗簇的拟映射有关。所以让我也许解释几件简单的事情。所以如果我看看 lambda 1 的公式，如果 alpha 等于 1，那么当 J 等于 1 时，按这个公式这等于 lambda 1。

**[01:31:10–01:32:32]** §9 纤维的 quasi-map 结构与 KZB 方程 · `ChN §7.11 p.39–40` · 定理

> 1 transposed. Okay, so if I know capital lambda, I know the first column of my little lambda partition. Now if I look at lambda 1, 2, this is, so by this formula, 2, 2, sorry. So it gives me the second row, second column. And so lambda 1, 2 transposed, could be any integer number greater than or equal than this one. So that gives me one integer, freedom. If I go to lambda 1, 3, so that will give me lambda 3. And so I have now two integers which are ordered. And so if I go all the way to lambda N,

1 的转置。好，所以如果我知道大写 lambda，我就知道我的小 lambda 分拆的第一列。现在如果我看 lambda 1、2，这是，所以按这个公式，2，2，抱歉。所以它给我第二行、第二列。而 lambda 1、2 的转置，可以是任何大于或等于这个的整数。所以这给了我一个整数的自由度。如果走到 lambda 1、3，那会给我 lambda 3。所以我现在有两个有序的整数。所以如果我一路走到 lambda N，

**[01:32:33–01:33:12]** §9 纤维的 quasi-map 结构与 KZB 方程 · `ChN §7.11 p.39–40` · 定理

> I'm transposed, so that's lambda N, and so I have now N-1 integers. So there is some triangular structure, which is the beginning of Gelfand-Zeitlin table of numbers, which are actually degrees of quasi-maps of P1, P1 being the line with coordinate Z1.

我转置，所以那是 lambda N，所以我现在有 N-1 个整数。所以有某种三角形结构，它是 Gelfand–Zeitlin 数表的开端，这些数实际上是 P1 的拟映射的度数，P1 是坐标为 Z1 的直线。

**[01:33:12–01:34:22]** §9 纤维的 quasi-map 结构与 KZB 方程 · `ChN §7.11 p.39–40` · 定理

> which are mapped, so quasi-maps to the cotangent to the complete flag variety. So in order to understand why you have this triangle of numbers, you might want to use, one way to see that is to use the quiver variety representation of the cotangent to flag variety. So it's a quotient of a vector space with respect to the product of Unitary groups of raising rungs, growing rungs. So that takes care of most of the fiber, but not all. There are also finite pieces having to do with the possibility of inserting columns between N successive steps. I'm out of time. Okay. All right. So I think at the exercise session we might...

它们被映射，所以拟映射到完全旗簇的余切丛。所以为了理解为什么你有这个数三角形，你可能想用，看出这一点的一种方式是使用旗簇余切的箭图簇表示。所以它是向量空间关于酉群的乘积的商，这些酉群的秩递增、增长〔?〕。所以这处理了纤维的大部分，但不是全部。还有一些有限的部分，与在 N 个相继步骤之间插入列的可能性有关。我没时间了。好。好吧。所以我想在习题课上我们可能……

**[01:34:22–01:35:07]** §9 纤维的 quasi-map 结构与 KZB 方程 · `ChN §7.11 p.39–40` · 定理

> We'll discuss the relation, so the relation to parabolic sheaves. And the main claim, but the main claim is that the partition function of that object, so the expectation value of this surface defect, this disorder operator, is a solution to Knizhnik–Zamolodchikov–Bernard equation, which is the non-stationary version of quantum elliptical geomotor.

我们将讨论这个关系，与抛物层的关系。而主要断言，主要断言是那个对象的配分函数，也就是这个面缺陷、这个无序算符的期望值，是 Knizhnik–Zamolodchikov–Bernard 方程的解，该方程是量子椭圆 Calogero–Moser〔?〕的非定常版本。


## §10 收尾问答：基本 qq-character 的乘积、OPE 与融合

**[01:35:07–01:36:15]** §10 收尾问答：基本 qq-character 的乘积、OPE 与融合 · `ChN §8.1 p.40` · 正文

> equation. And so in here, all the eigenfunctions of elliptical algebra model are contained. Okay. Any quick questions? Yes. Fundamental qq-character, yes. Yes, so when I said that I could have M of them, so there is a... There is a formula for the product of M fundamental, for the representation, which is a product of M fundamental representations. And unlike Q characters, which would be just a product of those expressions, these guys have non-trivial OPE. So the prefactors will now involve the same measure for the moduli space of

方程。所以在这里，椭圆代数模型〔?〕的所有本征函数都包含在内。好。有什么快问题吗？请讲。基本 qq-特征标，对。对，所以当我说我可能有 M 个它们时，所以有一个……有一个关于 M 个基本表示乘积的公式，对于表示，也就是 M 个基本表示的乘积。而且不像 Q-特征标，那只是那些表达式的乘积，这些家伙有非平凡的 OPE。所以前因子现在会涉及同一个测度：

**[01:36:15–01:37:01]** §10 收尾问答：基本 qq-character 的乘积、OPE 与融合 · `ChN §8.1 p.40` · 正文

> rank-M torsion-free sheaves on C2. And so what Pestun and Kimura did, they interpreted those prefactors through OPE of vertex operators. So you can compute them not by doing geometry, but by doing algebra, which is the fusion procedure. Yes. So the Y operator, I'm sorry, Y operator is a vertex operator. It's like exponential of a free field. That's in that language. And then, yes. So you see,

C2 上秩 M 的无挠层。Pestun 和 Kimura 所做的，是通过顶点算子的 OPE 来解释这些前因子。所以你可以不用做几何来计算它们，而是做代数，也就是融合程序。对。那么 Y 算符，抱歉，Y 算符是一个顶点算子。它是自由场的指数。用那套语言来说就是这样。然后，对。所以你看，

**[01:37:01–01:37:31]** §10 收尾问答：基本 qq-character 的乘积、OPE 与融合 · `ChN §8.1 p.40` · 正文

> I explained what happens when I, so the curve in question is the Z1 curve. It is defined by the equation Z2 equals to 0. So I said that when I approach Z2 equals to 0 at one point on this curve, I see the delta function, the curvature has a delta function singularity with some J. But this J varies along the curve. So what does, this J belongs to the orbit.

我解释了我……时会发生什么，所以所讨论的曲线是 Z1 曲线。它由方程 Z2 等于 0 定义。所以我说过，当我在曲线上某点趋近 Z2 等于 0 时，我看到 delta 函数，曲率有某个 J 的 delta 函数奇点。但这个 J 沿着曲线变化。所以，这个 J 属于……

**[01:37:31–01:38:02]** §10 收尾问答：基本 qq-character 的乘积、OPE 与融合 · `ChN §8.1 p.40` · 正文

> to the coadjoint orbit. And so there is a, the part of the data is a holomorphic map of Z1 curve into this coadjoint orbit, which is a flag variety, which is actually a quotient to the flag variety. And so that's what we're counting. But we're not starting from that problem, which is hard. Why is the curve, so P1 is just a Z1 compactified by point of view. Oh, absolutely, absolutely.

也就是余伴随轨道。所以有一部分数据是 Z1 曲线到这个余伴随轨道的全纯映射，这个轨道是一个旗簇，实际上是旗簇的一个商。所以这就是我们在计数的东西。但我们不是从那个问题开始的，那个问题很难。为什么这条曲线，P1 只是 Z1 加上一个点紧化〔?〕，从这个视角看。哦，绝对，绝对。

**[01:38:04–01:38:24]** §10 收尾问答：基本 qq-character 的乘积、OPE 与融合 · `ChN §8.1 p.40` · 正文

> Absolutely, just that, of course, we are bound here by the sacred equivalence, because we only deal with things which are invariant on the torus section. Okay, I think remaining questions can be delegated towards exercises and discussions. Lunch.

绝对，就是这样，当然，我们在这里受神圣等价性的约束，因为我们只处理在环面作用下不变的东西。好，我认为剩下的问题可以留到习题和讨论。午饭。
