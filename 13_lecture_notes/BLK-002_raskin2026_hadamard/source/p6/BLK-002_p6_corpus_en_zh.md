# Sam Raskin，Hadamard 讲座 2026（2026-03），几何 Langlands 的若干方面 · 第 6 讲（6/6）— 英中对照

英文＝转写纠错稿，中文＝对照讲义术语表（`glossary.tsv`，185 条冻结）译出，每块一行元数据。
听不清处以 `〔?〕` 标出。


## §5.2 范畴化的几何 Langlands 等价

**[00:00:00–00:02:16]** p18 · §5.2 · `thm:categorical-ultimate` · 引子

> Okay, let's get started. Okay, so last time I said that for x over a field of characteristic p, smooth and projective, there exists some union of components, LocSys_{G∨}^{restricted} prime. such that this category of sheaves with nilpotent singular support on Bun_G was equivalent by some Langlands functor to this IndCoh_Nilp of LocSys_{G∨} restricted prime and I said that this implies that the space of compactly supported automorphic forms is then isomorphic to global sections of LocSys_{G∨}^{arith} with coefficients in its dualising sheaf where this LocSys_{G∨}^{arith} is the base change. Okay, so I guess I'm going to give a

好，我们开始。好，那么上次我说过，对于特征 p 的域上的 x，光滑且射影，存在某个分支的并 LocSys_{G∨}^{restricted}'，使得 Bun_G 上带幂零奇异支撑的层范畴经由某个 Langlands 函子等价于 LocSys_{G∨}^{restricted} 的 IndCoh_Nilp；并且我说这推出：紧支撑自守形式的空间同构于 LocSys_{G∨}^{arith} 的整体截面、系数取在它的对偶层里，其中这个 LocSys_{G∨}^{arith} 是基变换。好，那么我想我要给出一个

**[00:02:16–00:02:46]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

> It's sort of convention. Well, I'm going to try to mostly ignore the primes because it's not going to matter for anything in the discussion today. Also, we're going to be mostly on the spectral side today anyway, so it doesn't really matter. At some point, I'm going to... Well, we're going to keep automorphic forms in the back of our minds, and you can just add the primes as needed.

这算是一种约定。嗯，我会尽量忽略这些撇号，因为它在今天的讨论里不会影响任何东西。再说，今天反正我们基本上都在谱侧，所以并不真的重要。某个时候我会……嗯，我们会把自守形式放在心里，你需要的时候把撇号加上就行了。

**[00:02:49–00:04:01]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

> expected to be. It should be everything. Yeah, exactly. It should be that you can ignore the prime. You definitely can ignore the prime for GL_n. And, yeah. So this, the difference is just sort of like, in some sense it's the question of given a Langlands parameter, does there exist a corresponding automorphic form? Okay, so there's a few, a couple motivations for it. I want to, So next, but the overall goal is to make the right-hand side more explicit. This global sections with coefficients in the dualising sheaf. And so there's a couple motivations. So one was that yesterday, Mitchie asked the following. So we have this QCoh of LocSys_{G∨}.

正如所预期的。它应该是全部。对，正是。应该是你可以忽略撇号。对 GL_n 你肯定可以忽略撇号。对。所以这里的区别大概就是，某种意义上这是个问题：给定一个 Langlands 参数，是否存在一个对应的自守形式？好，那么动机有几个。我想……那么接下来，不过总的目标是把右边变得更显式。就是这个带对偶层系数的整体截面。所以有几个动机。其中一个是，昨天 Mitchie 问了下面这个问题。我们有这个 LocSys_{G∨} 的 QCoh。

**[00:04:01–00:05:36]** p18 · §5.2 · `thm:categorical-ultimate` · 注

> restricted, so that means the geometric thing, this maps to IndCoh, this is a functor that preserves compact objects, and you can put Nilp if you like, and this gives rise, via a trace of Frobenius, to a map from functions on LocSys^{arith} to sections of the dualising sheaf, and the question was, sort of like, what does this map look like in practice? So that was one just sort of question that was, I don't know, staring us in the face and the other motivation is that in pretty large generality Arthur formulated multiplicity conjectures that should describe the space of automorphic forms

restricted，也就是说几何的那一边，它映射到 IndCoh，这是一个保持紧对象的函子，你愿意的话可以加上 Nilp，而它经由 Frobenius 迹给出一个从 LocSys^{arith} 上的函数到对偶层的截面的映射，问题是：这个映射在实际中长什么样？这是那个，怎么说呢，就那么摆在眼前的问题；另一个动机是，Arthur 在相当大的普遍性下表述了重数猜想，这些猜想应该描述自守形式的空间

**[00:05:50–00:06:52]** p18 · §5.2 · 题外

> And it's not clear where these are on the right-hand side. And so what I want to do is analyze the right-hand side to death in order to understand what's really happening for what this isomorphism is really saying. Questions? No, because you need the map to preserve compact objects in order to get a map on traces. So the trace formalism, what it said is that if you have this functor from C to D and it has a right adjoint, so it...

而这些东西在右边处于什么位置并不清楚。所以我想做的是把右边彻底分析透，以便理解到底发生了什么、这个同构到底在说什么。有问题吗？没有，因为要让映射诱导出迹上的映射，你需要它保持紧对象。所以迹的形式化说的是：如果你有这个从 C 到 D 的函子，并且它有右伴随，那么它……

**[00:06:52–00:08:00]** p18 · §5.2 · `thm:categorical-ultimate` · 引子

> it's supposed to have a continuous right adjoint which is in practice the same as this functor preserving compact objects and you have this endofunctor T and this endofunctor S and you're given a natural transformation what was it? probably FT to SF yes then this gives rise to a map of traces some sort of canonical map like this. That's the general formalism. And so the point is, when you map QCoh to IndCoh, it satisfies that hypothesis of having this right adjoint, which is very essential for getting the map, even though it's not in the setup for this intertwining part, well, it's not in this part of the setup. The right adjoint is absolutely necessary to get the map of traces, and yeah, so you don't, that works for this functor, but not for the other functor.

它应该有连续的右伴随，而在实践中这等同于这个函子保持紧对象；然后你有这个自函子 T 和这个自函子 S，并给出一个自然变换，是什么来着？大概是 FT 到 SF，对，于是这诱导出一个迹的映射，某种像这样的典范映射。这就是一般的形式化。所以要点是，当你把 QCoh 映到 IndCoh 时，它满足有右伴随这个假设，这对得到那个映射极为关键，尽管它不在这个缠结部分的设定里，嗯，它不在设定的这一部分里。右伴随对于得到迹的映射是绝对必要的，对，所以你不……这对这个函子成立，但对另一个函子不成立。

**[00:08:03–00:10:04]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

> other questions but yeah we'll see that as an important subtle point okay so so what I'm going to do is define so yeah so we're just sort of purely on the spectral side I'll keep with the G∨ mostly to keep things motivated but yeah so maybe the first theorem is the following so yeah and I should say maybe everything today is is joint with Dennis and Vincent okay so first let me sort of formally answer let's use question see he's not here okay And then we'll get into a little bit finer structures, but this theorem already gets you pretty far, so I can reference it with a number. So the first thing is that, okay, this isomorphism kind of miraculously tells you that the right-hand side is concentrated purely in cohomological degree zero, which isn't an obvious feature, and it's an extremely roundabout proof of that fact.

别的问题，不过对，我们会看到那是一个重要的微妙之处。好，那么我要做的是定义，对，我们就纯粹在谱侧，我大体上会保留 G∨，主要是为了保持动机，不过对，那么也许第一个定理是这样的，对，我应该说今天的一切也许都是和 Dennis、Vincent 合作的，好，那么首先让我形式上回答一下，用一下那个问题……看，他不在。好。然后我们再进入稍微精细一点的结构，但这个定理已经能让你走得相当远，所以我可以给它一个编号来引用。第一件事是，好，这个同构有点奇迹般地告诉你右边纯粹集中在同调次数零，这不是一个显然的特征，而这是对该事实的一个极其绕远的证明。

**[00:10:05–00:11:01]** p18 · §5.2 · `thm:categorical-ultimate` · 引子

> but let me say following you can also work directly with functions and the statement is that this is in cohomological degree zero is a actually reduced commutative algebra so just it's in it's in degree zero there's no cohomology it's a usual algebra and I'm saying it has no nilpotent elements The next thing is that this basic map from O to omega is actually injective. Sorry, but do you know that without the prime independently of everything that...

但让我说，顺着这个你也可以直接用函数来工作，陈述是：这个位于同调次数零的东西实际上是一个约化的交换代数，所以它就是……它在次数零，没有上同调，是一个通常的代数，而我说它没有幂零元。下一件事是，这个从 O 到 ω 的基本映射实际上是单射。抱歉，但你不带撇号也知道这个吗，独立于所有那些……

**[00:11:01–00:12:22]** p18 · §5.2 · `thm:categorical-ultimate` · 引子

> We need to do global sections of omega that it's constituted in degrees zero? Okay, we're going to do finer statements and those imply that. Okay, but just purely formally the statement. Purely formally I'm cheating, absolutely, yeah, but it's, I follow it, it's, yeah, but also it's, I'm in my convention of ignoring the primes and so, yeah, purely formally that you're correct, yep. And then the third statement is that Under this Langlands equivalence, this element 1 inside of global sections of LocSys with coefficients in O corresponds to the Poincaré function, which is equal to the function of the Poincaré sheaf. And let me remind that this global sections of LocSys with coefficients in O

我们需要做 ω 的整体截面，它集中在次数零？好，我们会做更精细的陈述，那些会推出这一点。好，但纯粹形式上地说这个陈述。纯粹形式上我是在作弊，绝对是，对，但它……我跟得上，它是……对，而且，我是在忽略撇号的约定下，所以，对，纯粹形式上你是对的，是的。然后第三个陈述是：在这个 Langlands 等价下，LocSys 的整体截面里、系数在 O 中的这个元素 1 对应于 Poincaré 函数，它等于 Poincaré 层的函数。让我提醒一下，这个 LocSys 的整体截面、系数在 O 中

**[00:12:22–00:13:37]** p18 · §5.2 · 题外

> was called the excursion algebra. And so what this says is that we get the following sort of picture. So there's this space of compactly supported functions on Bun_G(F_q), these automorphic forms. It's the same as global sections of LocSys_{G∨}^{arith}. There's a prime if you want, but I'm going to stick hard to my conventions. And then here there's the subspace. And over here, what are you getting? So you're getting the excursion submodule generated by the Poincaré function. And it turns out that this is actually a free module of rank one, is kind of what this picture is saying. Questions? Is it possible to give some kind of...

被称为 excursion 代数。所以这就是说我们得到下面这样一幅图景。有 Bun_G(F_q) 上紧支撑函数的这个空间，这些自守形式。它等于 LocSys_{G∨}^{arith} 的整体截面。你想要的话可以加撇号，但我会死死守住我的约定。然后这边有一个子空间。而在这边，你得到什么？你得到由 Poincaré 函数生成的 excursion 子模。结果表明这实际上是一个秩一的自由模，这幅图景大概就是在说这个。有问题吗？能不能给出某种……

**[00:13:37–00:15:12]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

> description of the non-compactly supported functions on the Langlands dual side. That's... That seems to make... Really? Yes, well, we did say something about... We said something about pseudo-Eisenstein series, which is as good as saying something about Eisenstein series. Let me come back to both of these questions soon. Okay, so... a little bit more generally the so I'm going to define a filtration on this category IndCoh_Nilp so in other words just a sequence of a nested sequence of subcategories indexed by dual nilpotent elements nilpotent orbits

对 Langlands 对偶侧的非紧支撑函数的描述。那……那似乎让……真的吗？是的，嗯，我们确实说过一些关于……我们说过一些关于伪 Eisenstein 级数的东西，那和说 Eisenstein 级数差不多。我很快会回到这两个问题。好，那么……更一般一点，我要在这个范畴 IndCoh_Nilp 上定义一个过滤，换句话说就是一列，一个嵌套的子范畴序列，以示对偶幂零元素、幂零轨道为指标

**[00:15:13–00:16:13]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

> So namely, the filtration term for E on this IndCoh_Nilp is going to be, by definition, I think, no surprise, is that this... I'm sorry, there's restricted everywhere. Do anything that makes sense. Why do we have to write it? I know, I agree. I mean, if it's prime, it's easier to write than the R, yes. No, no, no, I mean, it's... Of course you're correct. It's because there's somehow people can genuinely get confused about the difference between the LocSys^{restricted} and the LocSys^{arith}, so I sort of want to be systematic about the difference. Of course,

也就是，在这个 IndCoh_Nilp 上，关于 E 的过滤项按定义将会是，我想，不意外，就是这个……抱歉，到处都有 restricted。怎么都行。我们为什么非得写它？我知道，我同意。我是说，如果写撇号，比写 R 更容易，对。不不不，我是说，它是……你当然是对的。是因为不知怎么，人们真的会搞混 LocSys^{restricted} 和 LocSys^{arith} 的区别，所以我有点想对这个区别保持系统化。当然，

**[00:16:13–00:16:48]** p18 · §5.2 · 题外

> I only talk about, when I talk about IndCoh, I'm talking about the geometric theory, when I'm talking about functions and things like that, I'm talking about the arithmetic theory. Except for a couple days ago when we talked about functions on the de Rham stack, on the de Rham version of LocSys. But that's not what we're doing today. It's just, the difference between the two things is very essential. Whereas the difference between the prime and the not prime is not essential today.

我只谈……当我谈 IndCoh 时，我谈的是几何理论；当我谈函数之类时，我谈的是算术理论。除了几天前我们谈 de Rham 叠上的函数，也就是 LocSys 的 de Rham 版本上。但今天我们不干那个。只是，这两者的区别非常本质。而撇号和不加撇号的区别今天并不本质。

**[00:16:50–00:18:06]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

> Okay, so I have this filtration by a series of subcategories. So what is this? So the way the Arinkin-Gaitsgory theory works is that you get a category IndCoh_λ of a stack y inside of IndCoh y whenever y is quasi-smooth. and lambda is contained inside of what's called the minus one shifted cotangent space to y and so when y is equal to any version of local systems but on a curve then this minus one shifted cotangent space is the data of a local system plus a section phi inside of the cohomology of the adjoint local system

好，所以我有这个由一列子范畴给出的过滤。那么这是什么？Arinkin–Gaitsgory 理论的做法是：只要 y 是拟光滑的，你就得到叠 y 的一个范畴 IndCoh_λ，它位于 IndCoh y 里面。而 λ 包含在所谓的 y 的负一平移余切空间里；所以当 y 等于曲线上的任意版本的局部系统时，这个负一平移余切空间就是这样一个数据：一个局部系统，加上伴随局部系统的上同调里的一个截面 φ

**[00:18:07–00:18:47]** p18 · §5.2 · `thm:categorical-ultimate` · 注

> with a shift by two. And if you're being really careful, then there's sort of, in some sense, a Tate twist by one also. There's some duality, which you can ignore because it's talking about the geometric theory. And so what I'm saying is, in this case, this IndCoh_Nilp, it's this thing for lambda being, oh, I should have said lambda here is closed and conical.

带一个二度的平移。如果你非常小心的话，那么某种意义上还有一个一的 Tate 扭转。有某种对偶，你可以忽略它，因为它谈的是几何理论。所以我说的是，在这个情形下，这个 IndCoh_Nilp，它就是 λ 取……哦，我本该说这里的 λ 是闭的且锥形的。

**[00:18:50–00:19:53]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

> And it's this thing in the case when lambda is the locus of sigmas and phis such that phi is nilpotent. So that's an equivalent description. And then I can say more generally that phi, I guess for me, Nilp_E is, or let me put a less than or equal to E just for my own sanity for a second. This Nilp_{≤E}. By definition, a local system, sigma, like a G∨ local system, is a functor from representations of G∨ into local systems on X, like lisse sheaves on X. And so I just take the adjoint representation, and I get some honest local system. So I can't talk about the cohomology of a G∨ local system. To do that, I need a representation and addition.

而在 lambda 是那些使得 phi 幂零的 sigma 与 phi 构成的轨迹（locus）的情形下，就是这东西。所以那是一个等价的描述。然后我可以更一般地说 phi……我想对我来说，Nilp_E 是——或者为了我自己心里踏实，先写成小于等于 E 吧。就是这个 Nilp_{≤E}。按定义，一个局部系统 sigma，比如一个 G∨ 局部系统，是从 G∨ 的表示到 X 上的局部系统的函子，也就是 X 上的 lisse 层。于是我只取伴随表示，就得到某个实实在在的局部系统。所以我没法谈论一个 G∨ 局部系统的上同调。要做到这一点，我需要一个表示，再加上〔?〕。

**[00:19:53–00:20:51]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

> but if we're talking about GL_n what this means is this is a rank N local system on X and this is the just endomorphisms of that local system that's what G check sigma is in that case so okay so there's so this is some version of like the moduli space of Higgs bundles but in in a which is the cotangent space to Bun_G but it's it's in some local systems analog instead okay so Nilp_{≤E} is the data it's the pairs sigma and phi such that phi restricted to any point x is in the orbit closure of e so so the zeroth term of my filtration this is just when

但如果我们说的是 GL_n，那么这意味着这是 X 上一个秩 N 的局部系统，而这只是那个局部系统的自同态——在那种情形下，G∨ 的 sigma 就是这个意思。所以，好，那么这是某种版本的 Higgs 丛的模空间，但它是……它是 Bun_G 的余切空间，只不过换成了某种局部系统的类比，对吧。所以 Nilp_{≤E} 就是这样的数据：它是 sigma 与 phi 的配对，使得 phi 限制到任意一点 x 都落在 e 的轨道闭包里。所以我这个过滤的第零项，就是当……

**[00:20:51–00:21:51]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

> so that corresponds to the zero nilpotent element that's asking for IndCoh sheaves whose singular support is zero and part of the Arinkin-Gaitsgory theory is that that's just this QCoh of LocSys to check restricted fill of the sort of principal nilpotent is exactly IndCoh_Nilp and in general I have some kind of nested sequence of subcategories, I'm not going to try and draw the diagram, indexed by these nilpotent orbits and their natural poset structure. One thing you can try to do is to take several nilpotent orbits such that neither of them contain the closure of the others, and define and take a category of local systems such that the restrictions contain the closure of all of them, although it's

所以那对应零幂零元，也就是要求奇异支撑为零的 IndCoh 层；而 Arinkin–Gaitsgory 理论的一部分就是说，那正好就是 LocSys 的 QCoh。把过滤限制到主幂零元上，就恰好是 IndCoh_Nilp；而一般地，我有一串嵌套的子范畴——我不打算去画那个图——它们由这些幂零轨道及其自然的偏序结构来标引。你可以尝试做的一件事是：取若干个幂零轨道，使得其中任何一个都不包含其他轨道的闭包，然后定义并取一个局部系统的范畴，使得限制条件包含它们全体的闭包，虽然这……

**[00:21:51–00:23:29]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

> I don't totally... Okay, this is true, this is true. So, so really, um... I should say this a little bit better, you're correct, that what my stratification is really indexed by is sort of like downwardly closed subsets of the nilpotent cone mod t-check. That's a better formulation of what this is getting at. But what I'm really going to care about is say similarly for Nilp_{<E}, so I ask that it be in the orbit closure minus the orbit. And so now by trace of Frobenius this gives a filtration on global sections of LocSys_{G∨}, Omega and so on these compactly supported functions of

我不完全……好，这是对的，这是对的。所以，真的，嗯……我应该把这个说得更好一点，你说得对：我的分层真正是由幂零锥模掉 t∨ 的、某种向下封闭的子集来标引的。这是对这里所指向的东西更好的表述。但我真正关心的，是比方说类似地对于 Nilp_{<E}，也就是我要求它落在轨道闭包减去轨道里面。于是现在，通过 Frobenius 迹，这给出 LocSys_{G∨} 的整体截面上的一个过滤，还有 ω 等等，以及这些紧支撑函数上的……

**[00:23:29–00:24:55]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

> on G(F_q) as well. So let me just give a couple orienting comments about that. So first of all, an example is when G is, I guess, SL_2, then this Fil^0 of compactly supported functions is going to map to compactly supported functions on G(F_q). And now this maps to my field E, Q̄_ℓ, which turns out to be the associated graded piece for the principal nilpotent element. What is this map? This map is just integrate the compactly supported function. And so these are the set of functions whose integral is zero.

在 G(F_q) 上的紧支撑函数上也一样。那么我就对此给几点定位性的评论。首先，一个例子是当 G 是……我想是 SL_2，那么这个紧支撑函数的 Fil^0 会映射到 G(F_q) 上的紧支撑函数。而现在这映射到我的域 E，Q̄_ℓ，结果它正是主幂零元对应的相伴分次片。这个映射是什么？这个映射就是把紧支撑函数积分。所以这些就是积分为零的那些函数。

**[00:24:56–00:25:49]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

> Well, integral is integration. And integration, the Bun_G(F_q) is really a groupoid, so every point carries some automorphism group. And so you should weight the point by one over the order of the automorphism group. So you weight against the natural measure on this space when you do the integration. The Poincaré function, can you explain how it sits with respect to this filtration?

嗯，积分就是积分。而做积分的话，Bun_G(F_q) 实际上是个群胚（groupoid），所以每个点都带着自同构群。于是你应该按自同构群阶数的倒数来给这个点加权。所以你积分的时候，是相对于这个空间上的自然测度来加权的。那个 Poincaré 函数，你能不能解释一下它相对于这个过滤处在什么位置？

**[00:25:49–00:26:22]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

> Yeah, it's in the zeroth term. That was basically, so, yeah. So is the zeroth term equal to the orbit of the excursion algebra under there? That's right. So what this is saying is that this is isomorphic to the excursion algebra for G∨ in this case. That's sort of this general thing for vill0, where the element 1 inside of here corresponds to this Poincaré function. Yeah.

对，它在第零项里。那基本上就是……对，是这样。那么第零项是不是就等于 excursion 代数在那里的轨道？对，没错。所以这就是说，在这种情形下它同构于 G∨ 的 excursion 代数。这是 Fil^0 的一种一般现象，其中这里的元素 1 对应这个 Poincaré 函数。对。

**[00:26:22–00:27:28]** p18 · §5.2 · `rem:concrete` · 构造

> conveniently does have the property that its sum is zero. Does that answer the question? Okay. So that's the picture. amazing question yeah okay first of all yeah so that the filtration basically like this filtration at the categorical level was preserved under the action of QCoh of LocSys G∨ everywhere if you tensor by a perfect complex you stay in this subcategory and so therefore this filtration is a filtration by modules over the excursion algebra and you can ask what do you get and so let me tell you

它恰好具有它的和为零这个性质。这回答了你的问题吗？好。那么这就是那幅图景。很好的问题。对，好，首先，对，所以这个过滤基本上就是——在范畴层面上，这个过滤在 LocSys G∨ 的 QCoh 的作用下处处被保持：如果你用完美复形做张量，你仍留在这个子范畴里；因此这个过滤是一个由 excursion 代数上的模构成的过滤，于是你可以问你会得到什么，那让我来讲讲。

**[00:27:28–00:29:15]** p18 · §5.2 · `rem:concrete` · 定义

> So let me take IE to go from SL_2 to G∨, the Jacobson-Morozov SL_2. It's not wrong to write an S, is it? Is it Z? Associated. And I'm going to always let HE be, by definition, the centraliser of this homomorphism inside of G∨. He is, we'll call it, a linearly reductive group. So, in other words, it's possibly disconnected. Maybe disconnected, but its connected component is reductive in the sense we've been discussing. So, and I guess I'm always going to consider LocSys_{H_E}

那么让我取 I_E，从 SL_2 到 G∨，也就是 Jacobson–Morozov 的 SL_2。写个 S 也不算错，是吧？是 Z 吗？伴随的。然后我总是令 H_E 按定义是这个同态在 G∨ 里的中心化子。H_E 是——我们这么叫它——一个线性约化群。所以换句话说，它可能不连通。也许不连通，但它的连通分支在我们一直讨论的意义上是约化的。那么，我想我总是会考虑 LocSys_{H_E}

**[00:29:15–00:29:59]** p18 · §5.2 · 题外

> arithmetic, mapping to LocSys_{G∨} arithmetic via a certain slightly funny map due to Arthur. So there's an obvious map in this direction because HE maps to G∨. And that's not the map I'm going to use. So what I do is I take sigma and HE local system. So let me say this a little bit. lazily, so this is the same thing as a representation from W_X, from the Weil group for X, to HE of Q̄_ℓ.

……的算术版本，通过 Arthur 的一个稍显古怪的映射，映到 LocSys_{G∨} 的算术版本。所以这个方向有一个显然的映射，因为 H_E 映到 G∨。但那不是我打算用的映射。我所做的是取 sigma 和一个 H_E 局部系统。让我稍微偷懒地说一下：这同一个东西就是从 W_X——从 X 的 Weil 群——到 H_E(Q̄_ℓ) 的一个表示。

**[00:30:01–00:31:11]** p18 · §5.2 · `rem:concrete` · 注

> And I can think about that as the same thing as a representation from the Weil group times SL_2 into G∨, which gives rise to, so this is sort of my sigma, and this is my sigma times this IE. And then What I'm going to do is then, so I restrict this map along the map from the Weil group times SL_2, no, the Weil group into the Weil group, give myself a mistake yesterday, did that, times SL_2, which sends an element G to itself, and then the matrix, which is the absolute value of G to the one-half.

而我可以把这看成同一回事：一个从 Weil 群乘以 SL_2 到 G∨ 的表示，它给出——这部分算是我的 sigma，而这部分是 sigma 乘以这个 I_E。然后我要做的是，我把这个映射沿着从 Weil 群乘 SL_2——不，是从 Weil 群到 Weil 群——我昨天给自己犯了个错，就是那么干的——再乘以 SL_2 的映射来拉回；这个映射把一个元素 G 送到它自身，然后矩阵部分取 G 的绝对值的二分之一次方。

**[00:31:11–00:31:41]** p18 · §5.2 · `rem:concrete` · 构造

> and then this is the absolute value of G to the minus one-half where absolute value means I take the Weil group it maps to Z and then I map this to let's say E^× by sending 1 to Q and this is my absolute value map and I can also make sense of absolute value to the one-half because secretly I chose a square root of Q

然后这是 G 的绝对值的负二分之一次方；这里的绝对值是指，我把 Weil 群映到 Z，然后再把它映到——比如说——E^×，把 1 送到 Q，这就是我的绝对值映射；而我也能说清楚绝对值的 1/2 次方，因为暗地里我选好了 Q 的一个平方根。

**[00:31:48–00:32:25]** p18 · §5.2 · `rem:concrete` · 构造

> Do you have a conceptual explanation for this funny map? Yeah. Ultimately, it comes from this Tate twist. But I haven't said anything about the funny map. It's just that when I think about LocSys^{arith}, that's always going to be the map that I want to think about. And so what we're going to do is we will construct... But that Tate twist, you didn't really, I mean...

你对这个古怪的映射有没有概念性的解释？有。归根到底，它来自这个 Tate 扭转。但我还没讲任何关于这个古怪映射的东西。只是当我考虑 LocSys^{arith} 的时候，那永远是我想要考虑的那个映射。所以我们要做的是，我们会构造……但那个 Tate 扭转，你其实并没有，我是说……

**[00:32:25–00:33:05]** p18 · §5.2 · `rem:concrete` · 注

> The way you define LocSys_{G∨}^{arith}, the Tate twist shouldn't actually appear, right? I haven't, I haven't said anything, right? So it doesn't... Like, yeah, you have to kind of twist more, or, yeah, or what's it say? I mean, there's this notion that the Langlands parameter needs a cyclotomic twist as well, that you have to kind of put into the definition in principle.

在你定义 LocSys_{G∨}^{arith} 的方式里，Tate 扭转其实不应该出现，对吧？我还没，我还没讲任何东西，对吧？所以它并不……就比如，对，你得扭得更多一些，或者，对，或者它怎么说的？我是说，有这么一种说法：Langlands 参数也需要一个分圆扭转（cyclotomic twist），原则上你得把它放进定义里。

**[00:33:07–00:33:44]** p18 · §5.2 · `rem:concrete` · 构造

> This is the cyclotomic twist. Yeah, you're putting it in there. But when you say cyclotomic twist, are you thinking of the local picture? I think there's something kind of confusing there about, there's like, in that situation there's kind of two SL_2's in some sense, and here there's just one SL_2. Yeah, but still, I mean, if you literally calculate the cotangent space to your stack, then you don't see any Tate twist just because you didn't put any, I mean, at no point did you put any Tate twist in anything.

这就是分圆扭转。对，你是把它放进去了。但当你说分圆扭转时，你想的是局部图景吗？我觉得那里有点让人糊涂，因为那种情形下某种意义上好像有两个 SL_2，而这里只有一个 SL_2。对，但即便如此，我是说，如果你真的去算你的叠的余切空间，那你就看不到任何 Tate 扭转，因为你就没放进去，我是说，你在任何地方都没往任何东西里放过 Tate 扭转。

**[00:33:44–00:34:44]** p18 · §5.2 · `thm:LG` · 定义

> Oh, it's because of Tate duality, or sorry, local, it's because of duality on the... Yeah, it's because of duality on the curve, yeah. So what I'm saying is, the precise statement is like, Frobenius acts on this y, and if you want to describe the cotangent space Frobenius equivariantly, then you need the Tate twist. right okay i understand that thanks yeah i retract my comment but but it has but we haven't we haven't used that cotangent space in any serious way so it hasn't occurred in any construction we've done so far well i mean well i hope we'll um no no i'm i'm exactly hoping that we'll get there yeah um uh okay so what we'll do is we'll construct

哦，这是因为 Tate 对偶，或者说抱歉，局部……这是因为……上的对偶。对，这是因为曲线上的对偶，对。所以我想说的是，准确的陈述是：Frobenius 作用在这个 y 上，而如果你想以 Frobenius 等变的方式描述余切空间，那你就需要 Tate 扭转。对，好，我明白了，谢谢，对，我收回我的评论。但……但我们还没有以任何实质的方式用到那个余切空间，所以它还没有出现在我们迄今做过的任何构造里。呃，我是说，呃，我希望我们……不，不，我正是希望我们会走到那一步，对。呃，好，那我们要做的是，我们来构造

**[00:34:44–00:36:07]** p18 · §5.2 · `thm:LG` · 注

> something I'll call LE, which is a line bundle on this LocSys_{H_E} arithmetic. Actually, it has the property that its tensor square is equal to O. LE is actually equal to O if E is even. And then the theorem is the following. So there exists an isomorphism between the square E of global sections of LocSys_{G∨} arithmetic with coefficients in omega. So this is isomorphic to global sections of locus of HE with coefficients in LE. And this is isomorphism of modules over the excursion algebra. And I say there exists an isomorphism, there exists a canonical isomorphism, and I'll...

某个我会称作 L_E 的东西，它是这个 LocSys_{H_E} arithmetic 上的一个线丛。其实，它有这样的性质：它的张量平方等于 O。如果 E 是偶数，L_E 实际上就等于 O。然后定理如下：存在一个同构，把 LocSys_{G∨} arithmetic 的、系数在 ω 中的整体截面的 square E，同构于 LocSys_{H_E} 的整体截面、系数在 L_E 中。而这是 excursion 代数上的模的同构。我说存在一个同构，存在一个典范同构，而且我会……

**[00:36:07–00:37:39]** p18 · §5.2 · `rem:concrete` · 构造

> hopefully tell you how to construct it before the day is over and then the second thing is that this so you can ask what is this like like make this more explicit and then the second thing is that there exists a decomposition of LocSys_{H_E} arithmetic into two pieces. And so it's a two connected components. And the statement is that this is equal to 0. And this is equal to a, well, finite.

希望今天结束之前能告诉你怎么构造它。然后第二件事是——你可以问，这具体是什么，能不能把它写得更明确些——然后第二件事是，LocSys_{H_E} arithmetic 存在一个分解，分成两块。所以它是两个连通分支。而陈述是：这个等于 0，而这个等于一个……呃，有限的。

**[00:37:40–00:38:41]** p18 · §5.2 · `rem:concrete` · 注

> It's isomorphic to global sections of LocSys_{H_E^+} arithmetic with coefficients in O, maybe a little non-canonically. So is everything we're ever going to discuss here concentrated in degree zero? Oh, yeah, that's a great third point. So this filtration is actually by sub-objects, et cetera, et cetera. Right, and so the maybe really important third point, is that this global sections of LocSys_{H_E} coefficients in L is, well, okay, corollary, this is concentrated in degree zero. So basically, I told you before, I mean, there's this stuff about like linearly reductive, but really the theorem I stated before about being concentrated in degree zero works for linearly reductive groups.

它同构于 LocSys_{H_E^+} arithmetic 的整体截面、系数在 O 中，也许稍微不那么典范一点。那么，我们在这里要讨论的一切都集中在次数零吗？哦，对，这是个很好的第三点。所以这个过滤其实是由子对象给出的，等等等等。对，所以也许真正重要的第三点是：这个 LocSys_{H_E} 的、系数在 L 中的整体截面，呃，好，推论：它集中在次数零。所以基本上，我之前跟你们说过，我是说，有那些关于线性约化的东西，但我之前陈述的关于集中在次数零的定理，对线性约化群是成立的。

**[00:38:43–00:39:58]** p18 · §5.2 · `rem:concrete` · 构造

> So then from this and some kind of induction you also deduce that all of these less than or equal to E guys also live in degree zero. Right, exactly. So the corollary is that this filtration on the filtration on global sections of G∨ arithmetic coefficients in omega we constructed was a filtration in the usual sense So, okay, this filtration we constructed on this in the derived category was a filtration in the usual sense, which means all terms are in degree zero, and all maps are injective. This is a filtration indexed by a poset. This is a filtration indexed by a poset. Yep. So other than that part, yeah, but if you talked about...

那么从这里，再加上某种归纳，你也能推出所有这些不超过 E 的家伙也都住在次数零。对，正是这样。所以推论是：我们构造的这个过滤——LocSys_{G∨} arithmetic 的、系数在 ω 中的整体截面上的过滤——是一个通常意义下的过滤。所以，好，我们在导出范畴里构造的这个过滤是一个通常意义下的过滤，也就是说所有项都在次数零，所有映射都是单射。这是一个以偏序集为指标的过滤。这是一个以偏序集为指标的过滤。对。所以除了那部分之外，对，但如果你谈到……

**[00:39:58–00:41:46]** p18 · §5.2 · 题外

> A filtration indexed by a poset in like 1950, it would be the same notion. Filtrations indexed by posets must be in Bourbaki, right? Yeah. Let me make a remark, which is that very, very a posteriori, it seems there exists a roundabout proof that, I mean, okay, I'll just put one very just to be, there exists an argument that I learned from Daniel Lee Huerta, but I guess it's an obvious thing to well-educated people. Okay, there exists an argument that in this everywhere unramified situation, this LocSys_{H_E} arithmetic plus is actually equal to LocSys_{H_E} arithmetic, meaning that you kind of could ignore that whole business about pluses and minuses, but I'm...

一个以偏序集为指标的过滤，放在 1950 年，也会是同一个概念。以偏序集为指标的过滤肯定在 Bourbaki 里，对吧？对。让我说一句评注：非常非常事后地看，似乎存在一个绕弯的证明——我是说，好，我就放一个，只是想说——有一个我从 Daniel Lee Huerta 那里学来的论证，不过我想这对受过良好教育的人来说是显然的事。好，存在一个论证：在这个处处非分歧的情形下，LocSys_{H_E^+} arithmetic 实际上等于 LocSys_{H_E} arithmetic，也就是说你多少可以忽略掉整个加号和减号的事情，但我……

**[00:41:50–00:42:55]** p18 · §5.2 · `rem:concrete` · 注

> I sort of want to forget this fact because philosophically the story doesn't need it and I think that it's a little bit more. If you're trying to extract knowledge from this situation about how Langlands is supposed to work or something, I think that it's better to forget that fact. Oh, it can't be in those cases. Yeah. This is something... Yeah, it just...

我有点想忘掉这个事实，因为从哲学上讲这个故事不需要它，而且我觉得那样会稍微更……如果你想从这个情形里提取关于 Langlands 应该怎么运作的知识之类的东西，我觉得最好忘掉这个事实。哦，在那些情形里它不可能是。对。这是某种……对，它只是……

**[00:42:56–00:43:50]** p18 · §5.2 · `rem:concrete` · 构造

> I can tell you very briefly the recipe. So let me say a little bit more about this decomposition, which will make your question more obvious. So you ask yourself, are you in the even component or the odd component? What should you do in order to check this question? So first, I'm going to tell you, pass to your semi-simplification. So you take a local system and just, maybe it wasn't semi-simple, semi-simplify it before running the algorithm. So now you have a semi-simple, that's in the same connected component, so it was fine. So now take your semi-simple local system and run the following game. So take this LE and restrict it to the classifying stack associated to that point. So that's a copy of the classifying stack of the automorphism group of your local system.

我可以非常简短地告诉你这个配方。让我就这个分解再多说一点，这样你的问题会更明显。所以你问自己：你在偶分支还是奇分支？为了检查这个问题你应该做什么？那么首先，我要告诉你：先取半单化。所以你取一个局部系统，先——也许它不是半单的——先把它半单化，再跑这个算法。那么现在你有了一个半单的，它在同一个连通分支里，所以没问题。那么现在取你的半单局部系统，玩下面这个游戏。取这个 L_E，把它限制到与那个点相应的分类叠上。所以那是你的局部系统的自同构群的分类叠的一个副本。

**[00:43:50–00:44:28]** p18 · §5.2 · `rem:concrete` · 构造

> your semi-simple local system. And so in that way, this is actually really like a μ_2 torsor. So what you're going to get is a map from the automorphism group of sigma to Z/2. Now what you need to do is check, is that homomorphism trivial or non-trivial? If it's trivial, then you're in the even component, and if it's non-trivial, you're in the odd component. And so in particular, when LE is equal to O, that local system was, that μ_2 torsor was trivial, and so there was nothing to do.

你的半单局部系统。这样一来，这其实真的就像是一个 μ_2 torsor。所以你会得到的是从 σ 的自同构群到 Z/2 的一个映射。那么你现在需要检查的是：这个同态是平凡还是非平凡？如果它是平凡的，你就在偶分支；如果它是非平凡的，你就在奇分支。特别地，当 L_E 等于 O 时，那个局部系统，那个 μ_2 torsor 是平凡的，所以就没啥可做的了。

**[00:44:28–00:44:57]** p18 · §5.2 · `rem:concrete` · 构造

> So everything was even in that case. Yeah? For the underlying field for the local system, it must have a non-positive characteristic, right? It must have a zero characteristic. Yes. Because otherwise, for Venus, we have a twist, right? So there's an assumption everywhere that my field has characteristic. I'm working with Q̄_ℓ sheaves everywhere. Yeah, in the story. And Q̄_ℓ-valued functions. So we restrict that basically to Betti and de Rham, right? No, this is a Natal.

所以那种情况下一切都是偶的。对吧？局部系统的底域，它的特征必须是非正的，对吧？它必须是零特征。对。因为否则的话，〔?〕我们就会有一个扭转，对吧？所以到处都有一个假设：我的域是有特征的。我处处在 Q̄_ℓ 层里工作。对，在这个故事里。Q̄_ℓ 值函数。所以我们基本上把它限制到 Betti 和 de Rham，对吧？不，这是一个〔?〕

**[00:44:57–00:45:26]** p18 · §5.2 · `rem:concrete` · 构造

> story, so that I can work in positive characteristics. So my field K has positive characteristic. What I was saying in the beginning of the talk, which was continuing from last time, is that we have fully faithfulness of the automorphic to Galois direction and characteristic P for étale sheaves. And so... If we have a positive characteristic, won't the Frobenius automorphism have a twist? But positive...

故事，这样我就能在正特征下工作。所以我的域 K 有正特征。我在讲座开头说的、也是上次讲座的延续，是：对于 étale 层，我们有自守到 Galois 方向在特征 p 下的全忠实性。所以……如果我们有正特征，Frobenius 自同构不会有一个扭转吗？但正……

**[00:45:26–00:45:56]** p18 · §5.2 · 题外

> Maybe we can discuss afterwards. So there's two fields here. One is the field my curve lives over, my group G lives over, and that's for me an algebraic closure of F_q in this case. And I need that in order just to talk about Frobenius at all. And then the second field is kind of my coefficient field. So like all of my sheaves, all of my local systems, they all live over that second field, and that's Q̄_ℓ.

也许我们可以之后再讨论。所以这里有两个域。一个是我的曲线所生活的域，我的群 G 所生活的域，在这个情形下对我来说是 F_q 的代数闭包。而我需要它，只是为了能谈论 Frobenius。然后第二个域是我的系数域。所以我所有的层、我所有的局部系统，它们都生活在第二个域上，那就是 Q̄_ℓ。

**[00:45:56–00:47:56]** p18 · §5.2 · 题外

> That's the situation. And there are various twists involving Frobenius, like the one I maybe just erased, but yeah. Yeah. Okay. So, other questions? Okay, so now I guess I want to discuss the application to automorphic forms. So the first thing is, I guess, let me So I have this filtration, and let me consider the associated graded of this space of compactly supported functions. And this I'm going to call fake automorphic forms. I haven't constructed LE, so it's... I just claimed that it exists, yeah. We blackboxed it for now, and also...

情况就是这样。而且有各种各样的涉及 Frobenius 的扭转，比如我刚刚可能擦掉的那个，不过对。对。好。那么，还有别的问题吗？好，那么现在我想讨论对自守形式的应用。所以第一件事是——我猜，让我——所以我有这个过滤，让我考虑这个紧支撑函数空间的相伴分次。这个我要叫作伪自守形式。我还没构造 L_E，所以它……我只是声称它存在，对。我们暂时把它当黑箱，而且……

**[00:47:56–00:49:06]** p18 · §5.2 · 题外

> There exists an isomorphism as such a weak statement. So yeah, I should, before the end of the talk, fill in those kinds of details. I agree. There is an argument that LocSys_{H_E^+} is equal to LocSys_{H_E}. This is a statement, right? Yeah, this is a statement. Yeah. So it means this minus one is unbeatable. It means... the minus the minus yeah the minus part is empty yeah the the basic idea is like so here we have some character that that um uh um uh here we have some character kind of of of the stabilizer groups like i was saying before and that character is um uh is what controls the plus and minus part of the story i haven't told you the construction of the character yet but i will

作为这样一个弱的陈述，存在一个同构。所以对，我应该在讲座结束之前把这些细节补上。我同意。有一个论证说 LocSys_{H_E^+} 等于 LocSys_{H_E}。这是一个陈述，对吧？对，这是一个陈述。对。所以它意味着这个减号那一块是〔?〕。它意味着……减号，减号，对，减号部分是空的，对。基本想法是这样的：这里我们有某个特征，呃，呃，呃，这里我们有某种稳定化群的特征，就像我之前说的，那个特征，呃，正是它控制着故事里的加号和减号部分。我还没告诉你们这个特征的构造，但我会……

**[00:49:06–00:50:06]** p18 · §5.2 · `rem:concrete` · 构造

> and also Arthur constructed a similar character and I would say I mean using epsilon factors and so like and so the way the argument goes is like first you compare our character to Arthur's character which is not a I mean it's like a routine calculation They're not obviously the same, and they have different flavours, and then second, use this formula for epsilon factors as products of local terms, tells you that actually, if you have a symplectic local system on a global curve, it's sort of clear to see that you get some kind of epsilon factor, which will be either 1 or minus 1, but in fact it's always 1 by this factorisation formula. That's the phenomenon that's happening here.

而且 Arthur 也构造了一个类似的特征，我会说，用的是 ε 因子之类。所以论证的思路是这样的：首先，把我们的特征与 Arthur 的特征作比较，这不是一个——我是说，这就像一个例行计算。它们并不显然相同，而且风味不同；然后第二，用这个把 ε 因子写成局部项乘积的公式，就告诉你：其实，如果你在整体曲线上有一个辛的局部系统，那就多少能看出来你会得到某种 ε 因子，它要么是 1 要么是 -1，但事实上由这个分解公式它总是 1。这就是这里正在发生的现象。

**[00:50:06–00:51:11]** p18 · §5.2 · `rem:concrete` · 定义

> So it's ultimately like comparing what we do to what Arthur does with epsilon factors and then second using this funny factorization formula for the epsilon factors. I'm confused with the logic. So this corollary, like this thing is concentrated in degree zero. How did you get it? How did I get that? Well, so... Okay, so what I... The first corollary. Yeah, by the isomorphism there. By the isomorphism. So what I'm saying is the associated graded term is first of all global... Is it somewhere? Okay, from the first corollary to the second corollary is fine, like the first corollary. So what I said earlier in the talk, part of theorem one, was that these local systems, global sections with coefficients in O, is concentrated in degree zero. That works for general linearly reductive groups. Yep.

所以归根到底，就是拿我们做的事跟 Arthur 用 epsilon 因子做的事作比较，然后第二点是使用 epsilon 因子这个古怪的分解公式。我对这个逻辑有点糊涂。那么这条推论，就是说这个东西集中在次数零。你是怎么得到的？我是怎么得到的？嗯，那么……好，那么我……第一条推论。对，靠那里的同构。靠同构。我想说的是，相伴分次那一项首先是整体的……它在哪儿吗？好，从第一条推论到第二条推论是没问题的，就像第一条推论那样。所以我前面在报告里说过的，定理一的一部分，是这些局部系统、以 O 为系数的整体截面，集中在次数零。这对一般的线性约化群都成立。对。

**[00:51:11–00:52:13]** p18 · §5.2 · `rem:concrete` · 构造

> exactly and this also is supposed to answer Dustin's question from a long time ago how do I know global sections with coefficients and omega is n degree zero oh oh I see because it's filtered in terms of things which are in global sections of O yeah yeah um yeah and I should say maybe that all of this stuff about being concentrated in degree zero and the structure of these global sections, it all heavily uses Deligne's theory of weights and Laurent Lafforgue's theorem that sort of every local system is ι-mixed, which I guess hopefully we'll get to discuss more soon. But I want to say that there's sort of, that's a heavy theorem. Okay, so I called these fake automorphic forms.

正是如此，而且这应该也回答了 Dustin 很久以前提的那个问题：我怎么知道以 ω 为系数的整体截面集中在次数零？哦哦，我明白了，因为它是按那些落在 O 的整体截面里的东西来过滤的。对对，嗯，对。另外我应该说，所有这些关于集中在次数零的说法，以及这些整体截面的结构，都严重依赖 Deligne 的权理论，以及 Laurent Lafforgue 的定理——大致说每个局部系统都是 ι-mixed 的，这个我们希望能很快多讨论一些。但我想说，那是个很重的定理。好，所以我把这些叫做伪自守形式。

**[00:52:13–00:53:33]** p18 · §5.2 · `rem:concrete` · 构造

> Let me just kind of comment about this naively for a second. So remark one is I want to say that the constant function one is an element of this sort of thing here. So this is the constant function. That's not really a meaningful statement. But what I can say is, for example, look, the associated graded was like the top associated graded term for a simply connected group anyway. It's always going to be just this one-dimensional vector space. The map is always going to be given by summing. And so I can sort of pretend that this is some incarnation of the constant function itself. And on the GUR〔?〕, it makes sense. Yep, exactly.

让我就这个先朴素地评论两句。那么注一是：我想说常函数 1 是这里这个东西的一个元素。所以这就是常函数。这其实不算一个有意义的陈述。但我能说的是，比如说，看，对一个单连通群来说，相伴分次本来就是最上面的那个相伴分次项。它永远就只是这个一维向量空间。映射永远是由求和给出的。于是我可以就把这个假装成常函数本身的某种化身。而在 GUR〔?〕 上，这是说得通的。对，正是。

**[00:53:33–00:54:48]** p18 · §5.2 · `rem:concrete` · 构造

> and remark two is if you imagine working in L2 L²-completions where you should sort of really descend everything to Q maybe using the standard conjectures or something and then complete of course the filtration splits and so I would say that sort of for Dustin's question about can you work with some or is it possible to do some version of this theory with non-compactly supported functions. I would say that's a confusing question. Definitely lots of us were confused about it for a while, and now I would say that the right thing to consider isn't the space of non-compactly supported functions. The right thing to consider is the associated graded, and then to sort of pretend that these fake automorphic forms are honest functions, which is something that should be...

注二是：如果你设想在 L² 完备化里工作——在那里你大概应该真的把所有东西都下降 Q 上，也许用标准猜想之类——然后再完备化，那么过滤当然是分裂的。所以对于 Dustin 那个问题——你能不能就用某种……或者有没有可能用非紧支撑的函数做这套理论的某个版本——我会说那是个让人糊涂的问题。肯定我们很多人有一阵子都被它搞糊涂了。而现在我会说，正确该考虑的不是非紧支撑函数构成的空间。正确该考虑的是相伴分次，然后把这些伪自守形式假装成诚实的函数——这件事应该是……

**[00:54:50–00:56:03]** p18 · §5.2 · `rem:concrete` · 构造

> No, it doesn't, yeah, that, yeah. Well, what I'm saying is that what I expect is that you can descend this filtration over Q. Actually, I guess now that's a theorem. Sorry, I have to be careful in saying that. No, sorry, it's a theorem that the excursion algebra descends over Q. It's very reasonable to expect that this filtration itself descends over Q. So we're talking about vector spaces defined over Q̄_ℓ. Maybe Q adjoined the square root of Q is necessary. Let me just say Q adjoined the square root of Q. I'd rather have it descend to a totally real field, basically.

不，它不分裂，对，那个，对。嗯，我想说的是，我预期的是你可以把这个过滤下降 Q 上。其实，我想现在那已经是个定理了。抱歉，我措辞得小心点。不，抱歉，excursion 代数下降 Q 上是个定理。而很合理地可以预期这个过滤本身也下降 Q 上。所以我们说的是定义在 Q̄_ℓ 上的向量空间。也许需要把 Q 添加上 Q 的平方根。我就说 Q 添加上 Q 的平方根吧。基本上我更希望它下降到一个全实域上。

**[00:56:06–00:57:11]** p18 · §5.2 · `rem:concrete` · 构造

> because then then I mean we're talking about like well at that point we're talking about functions that maybe maybe Q bar versus totally real fields not necessary no yeah I want to keep it okay so so then we're talking about like that's telling you that then you can pass to the real numbers or to C there's some obvious inner product on this space just sort of summing F times G bar you can take L²-completions and I'm saying I expect that to be a well-behaved operation in this situation, and that would then split the filtration. Well-behaved operation, for example, in the sense that if you pass to the closure of... So you take the L2 completion of these compactly supported functions, then pass to the closure of each of the terms in the filtration, and then intersect back down.

因为那样的话……我是说我们讨论的是……嗯，到那个份上我们讨论的是函数，也许吧，也许 Q̄ 还是全实域并不必须，不，对，我想保留它。好，那么接着我们说的是：这就告诉你之后你可以过渡到实数或者到 C。这个空间上有某个显然的内积，就是把 F 乘 G 的共轭求和。你可以取 L² 完备化，我说我预期在这个情形下这是个性质良好的操作，而那就会把过滤分裂。性质良好，比如说，是在这个意义上：如果你取闭包……你先取这些紧支撑函数的 L² 完备化，然后取过滤里每一项的闭包，再交回来。

**[00:57:11–00:57:48]** p18 · §5.2 · `rem:proof` · 注

> with the compactly supported functions, I think you should get back the original filtration you started with. There's still a well-defined question of whether these extensions split modules over the excursion algebra. Yeah, but it doesn't. It doesn't. Yeah, you can't, like just this, in this case of SL_2, you can't split this filtration. But what would your L2 story be doing?

与紧支撑函数相交，我想你应该能回到你一开始的那个过滤。但仍然有个定义清楚的问题：这些扩张作为 excursion 代数上的模是否分裂。对，但它不分裂。它不分裂。对，你没法，就这个，在 SL_2 这个情形，你没法分裂这个过滤。可你的 L² 故事又在做什么呢？

**[00:57:49–00:58:46]** p18 · §5.2 · `rem:proof` · 注

> Well, then you split it by taking the function 1, which is in the L2 completion of compactly supported functions. And that would still be... Then you expect that to be linear over the excursion algebra? Yeah. I mean, I'm just saying it's like you're passing to some orthogonal piece, so it's completely functorial. It's a splitting of modules over the excursion algebra, yeah, but only once you do the completion. Okay, yeah, yeah, yep, yep, that's, yeah, sorry, maybe I misunderstood. Oh, yeah, okay, I understand your point, yeah, yeah, yeah, but it doesn't split as much, yeah.

嗯，那你就靠取函数 1 来分裂它，而 1 在紧支撑函数的 L² 完备化里。那仍然会是……那你预期它对 excursion 代数是线性的？对。我是说，我讲的无非是你过渡到了某个正交的片，所以它完全是函子性的。这是 excursion 代数上模的分裂，对，但只在你做完完备化之后。好，对对，对对，那就，对，抱歉，也许我误解了。哦，对，好，我明白你的意思了，对对对，但它并没有分裂那么多，对。

**[00:58:50–00:59:46]** p18 · §5.2 · `rem:proof` · 注

> Yeah, so, like, maybe let me comment about this for a second. So, I mean, you can talk about, like, what are the eigenvalues of the excursion operators on this one-dimensional vector space. They're going to be the same as for the constant function 1. No surprise. So that's, like, this feeling that it is the constant function. I mean, of course, it's like inner product against the constant function in this case. And then, in addition, what do I want to say? There's a, so if you split this, obviously, in an excursion equivariant way, the resulting, like, function in here would be a Hecke eigen function. And there's a lemma due to Vincent Lafforgue that actually every Hecke eigen function is, that's compactly supported.

对，那么，也许让我就这个评论两句。我是说，你可以问，excursion 算子在这个一维向量空间上的特征值是什么。它们会跟常函数 1 的一样。不奇怪。所以这就是那种「它就是常函数」的感觉。我是说，当然，在这个情形它就是跟常函数作内积。然后，另外，我还想说什么？有一个——那么如果你以 excursion 等变的方式分裂它，显然，这里得到的函数就会是一个 Hecke 特征函数。而有一个 Vincent Lafforgue 的引理说，其实每个 Hecke 特征函数都是——是紧支撑的。

**[00:59:47–01:01:22]** p18 · §5.2 · `rem:proof` · 注

> is cuspidal, that just sort of for free being an eigenfunction forces cuspidality. And so, yeah, I would have to correspond to it. honest eigenfunction. All the eigenfunctions in the L2 story will show up as eigenfunctions in the fake automorphic forms. Yeah, exactly. Okay. So similarly, define YI. Let's define the fake discrete automorphic functions as those with as those fake automorphic forms that are locally finite under the excursion algebra action. So that means that if you take this

是尖点的——就是说，光是作为特征函数这一点，就白送你尖点性。于是，对，我就得对应到它。〔?〕特征函数。L² 故事里所有的特征函数都会作为伪自守形式里的特征函数出现。对，正是。好。那么类似地，定义 YI。我们把伪离散自守函数定义为那些——在 excursion 代数作用下局部有限的那些伪自守形式。所以这意味着，如果你取这个……

**[01:01:22–01:02:41]** p18 · §5.2 · 题外

> take your function and take the span, this should be finite dimensional. And let me maybe make one remark here. So if this F is in Ger_E, then you can see that, so there's sort of an action of this excursion algebra for H also on F, and you can see that this is finite dimensional as well. The map from these H local systems to G local systems is finite.

取你的函数并取张成，这应该是有限维的。让我在这里也许作一个注记。那么如果这个 F 在 Ger_E 里，你就能看出——那么有个 H 的 excursion 代数也在 F 上的作用，你就能看出这也是有限维的。从这些 H 局部系统到 G 局部系统的映射是有限的。

**[01:02:47–01:03:52]** p18 · §5.2 · `rem:concrete` · 定义

> okay so now there's a well okay first of all I guess I should say at some point the remark that this is all supposed to just be kind of you know encoding exactly Arthur's ideas about what automorphic forms look like so so what you should say at this point is that kind of maybe like at first approximation what you might think the Langlands conjecture says is something like there's a bijection between automorphic forms of some flavour and some kind of Galois parameters of some flavour and we would sort of enhance that to the statement that compactly supported automorphic forms is just the same as functions on LocSys and what Arthur's supposed to tell you is that first there's a correction involving this Arthur SL_2 so this is telling you that

好，那么现在有个……好，首先我想我该在某个时候说一句：这一切本来就只是要准确地编码 Arthur 关于自守形式长什么样的想法。那么在这个点上你该说的是，大概在最初近似下，你可能以为 Langlands 猜想说的是：某种风味的自守形式与某种风味的 Galois 参数之间存在双射；而我们会把它强化成：紧支撑自守形式就等同于 LocSys 上的函数。而 Arthur 要告诉你的是，首先有一个涉及这个 Arthur SL_2 的修正——所以这就告诉你……

**[01:03:52–01:04:20]** p18 · §5.2 · `rem:concrete` · 构造

> Well, and second, there's a correction involving these epsilon factors, these sorts of signs. And that's exactly what this is supposed to be telling you. Up to this version, up to this thing that you have to get confused about the filtration versus its associated graded. So it's really sort of describing fake automorphic forms, which are as good as automorphic forms for these purposes.

嗯，其次，有一个涉及这些 epsilon 因子、这类符号的修正。而这正是这个东西要告诉你的。只差这个版本，只差这个你必须对过滤与它的相伴分次搞混一下的东西。所以它其实是在描述伪自守形式，而在这些目的上，伪自守形式跟自守形式一样好用。

**[01:04:20–01:05:41]** p18 · §5.2 · `rem:concrete` · 构造

> Well, it's... I mean, sort of most... Everything here is locally unramified, so if you just... If you see what the formula is saying in that case, he says that there's this character of the automorphism group into μ_2, the automorphism group of your Langlands parameter, or of your Arthur parameter, and... and the multiplicity formula is telling you that the multiplicity is either 1 or 0 depending on the sign. So that's sort of exactly what was written here. And that's just literally unwinding what the formula says when all of the local terms are kind of trivial. Other questions? Okay, and I guess when I write what I said on the board above, so Vincent Lafforgue,

嗯，这是……我是说，大概大多数……这里一切都是局部非分歧的，所以如果你就……如果你看公式在那个情形下说的是什么，他说存在从自同构群到 μ_2 的这个特征——你的 Langlands 参数的自同构群，或者你的 Arthur 参数的自同构群——而且……而且重数公式告诉你，重数是 1 还是 0 取决于这个符号。所以这大致正是这里写的东西。而这字面上就是把公式在所有局部项都平凡时说的东西展开一遍。还有别的问题吗？好，我想当我把上面黑板上说的写出来时，那么 Vincent Lafforgue，

**[01:05:41–01:07:12]** p18 · §5.2 · `rem:concrete` · 定理

> That's this nice Lemma, his work on the stuff that if you take cuspidal forms on Bun_G(F_q), so this is functions defined just like in the global situation so there are these constant term maps and these are the compactly supported functions whose constant terms are all zero or not compactly supported. These cuspidal functions are exactly the locally finite vectors and maybe here I should assume G is semi-simple at various points for convenience just otherwise you have to say some extra words about the centre. Okay and sort of one of the

就是这个漂亮的引理，他在那上面的工作：如果你取 Bun_G(F_q) 上的尖点形式，那么这就是像整体情形里那样定义的函数，所以有这些常数项映射，而这些就是常数项全为零的紧支撑函数——或者说不是紧支撑的。这些尖点函数恰好就是局部有限的向量。也许这里为了方便，我应该在若干处假设 G 是半单的，否则你就得多说几句关于中心的话。好，那么其中一个……

**[01:07:12–01:08:29]** p18 · §5.2 · `rem:concrete` · 定理

> big applications of this stuff is that so suppose you have a point in this Ger_E of LocSys H-E arithmetic which is this sort of fake well let's say that this is an eigenfunction yeah well let me even think of it as a compactly supported function an eigenfunction for this, or even better, for the excursion algebra for this HE. So in this case, we obtain a semi-simple homomorphism from this Weil group into this HE of Q̄_ℓ as the corresponding eigenfunction.

这套东西的一大应用就是：那么假设你在这个 LocSys H-E 算术的 Ger_E 里有一个点，它是某种伪的——好吧，我们就说它是一个特征函数，对，我甚至把它想成一个紧支撑函数，是它的特征函数，或者更好，是这个 HE 的 excursion 代数的特征函数。那么在这种情况下，我们就得到一个从这个 Weil 群到这个 Q̄_ℓ 的 HE 的半单同态，作为相应的特征函数。

**[01:08:30–01:09:06]** p18 · §5.2 · `rem:concrete` · 定理

> or what's the same, we get this map from SL_2 times the Weil group into a G∨ of Q̄_ℓ, so to say. This is really SL_2 of Q̄_ℓ. And with the property that this is the sort of Langlands parameter defined by Vincent Lafforgue.

或者说同样地，我们得到这个从 SL_2 乘以 Weil 群到 Q̄_ℓ 的 G∨ 的映射，可以这么说。这其实是 Q̄_ℓ 的 SL_2。并且具有这样的性质：这就是 Vincent Lafforgue 所定义的那种 Langlands 参数。

**[01:09:10–01:10:43]** p18 · §5.2 · `rem:concrete` · 构造

> but let me call this up top the Arthur parameter or I'll also call this the Arthur parameter and the nice thing is that this this Arthur parameter is automatically is actually irreducible meaning it does not factor through through a parabolic subgroup there's like a like let's say I take that in this meaning otherwise you have to slight there's a slightly more restricted class of parabolics which is appropriate for disconnected groups namely the contracting loci of characters into the maximal torus and so yeah so I'm making a claim now which is that from the picture I've said so far you can get that this Arthur parameter is irreducible and here's basically the proof so just

但让我把这个上面这个叫做 Arthur 参数，或者我也把它叫做 Arthur 参数；好的一点是，这个 Arthur 参数自动地、实际上是不可约的，意思是它不通过抛物子群分解。这里有这么个——比如说我在这个意义下取它；否则你得稍微——对于非连通群，有一类稍微更受限的抛物子群是合适的，也就是从特征到极大环面的收缩轨迹。对，所以我现在提出一个断言：从目前我讲的这幅图景，你可以得到这个 Arthur 参数是不可约的；证明基本上是这样的，那么

**[01:10:43–01:12:02]** p18 · §5.2 · `rem:concrete` · 注

> take A to be this excursion algebra for HE but take it, it's really sort of any reduced ring over commutative ring over some algebraically closed field and then suppose you're given M inside of A some one-dimensional sub-module then really So M, of course, is isomorphic to E, and A is isomorphic to A0 times E as algebras. So you have to be careful to really use the reduced rings. You have to use the hypothesis that the ring is reduced, because you can have associated maximal ideals that cause you trouble in general.

取 A 为这个 HE 的 excursion 代数，但取它——它其实可以是某个代数闭域上的交换环上的任意既约环，然后假设在 A 里面给你一个 M，某个一维子模，那么其实……当然，M 同构于 E，而 A 作为代数同构于 A0 乘以 E。所以你得小心，要真的用既约环。你得用环是既约的这个假设，因为一般来说你会有相伴的极大理想给你带来麻烦。

**[01:12:02–01:13:07]** p18 · §5.2 · `rem:concrete` · 注

> like counter example so to say to be aware of and this is as you take e of x y mod x y and y squared inside of here there's the sub-module generated by I guess y and so that's really a sub-module because if you multiply by by x you get zero and if you multiply by y you get zero and so but this doesn't split as algebras and of course it's not reduced and so what that's telling us now is that we have sort of the following picture so like so roughly here's our all our LocSys_{H_E} arithmetic but now here's my isolated point this is my sigma Arthur and and so what we got was that this

比如说一个要留意的反例：你取 x、y 模掉 x y 和 y^2，在它里面有一个由——我猜是 y 生成的子模，那确实是个子模，因为乘以 x 得零，乘以 y 也得零；但它作为代数不可分裂，而且当然它不是既约的。所以这告诉我们的是这样一幅图景：大致上，这里是我们所有的 LocSys_{H_E} 算术，但现在这里是我的孤立点，这是我的 sigma Arthur，那么我们得到的是这个

**[01:13:07–01:14:39]** p18 · §5.2 · 题外

> This point, well, and how should I say, this is really, I should say it slightly better. It's the spectrum of the excursion algebra, is what I'm drawing here. And so our point has to be just really a zero-dimensional point, an isolated point inside of this moduli space. And now the claim is that if you have, a semi-simple map, let's say from the Weil group into this HE of Q̄_ℓ that is not irreducible, then the corresponding point is not Well, I think we kind of confused the sigma-Arthur, it lies in the spectrum-extortion algebra for HE or GG? For HE, because I said it was really even better, it was a eigenfunction for this excursion algebra for HE. But why is it unrelated? I thought we... did we assume it's also irreducible for HE?

这个点，嗯，怎么说呢，这其实是——我应该说得更好一点。我在这里画的是 excursion 代数的谱。所以我们的点必须真的是一个零维的点，这个模空间里的一个孤立点。而现在的断言是：如果你有一个半单映射，比如说从 Weil 群到这个 Q̄_ℓ 的 HE 的，而它不可约——那么相应的点就不是——嗯，我觉得我们有点把 sigma-Arthur 搞混了，它到底位于 HE 的谱里，还是 GG 的 excursion 代数的谱里？是 HE 的，因为我说过它更好，它是 HE 的这个 excursion 代数的特征函数。但它为什么是不可约的？我以为我们……我们假设过它对 HE 也是不可约的吗？

**[01:14:40–01:15:09]** p18 · §5.2 · `rem:concrete` · 注

> So what I'm trying to do is prove that it's irreducible. Ah, okay, I see. Sorry, you used this lemma to... Yeah, so there's something kind of non-canonical that's happening here. So what's happening is, like, I'm starting with something which is an eigenfunction for the excursion algebra for G, G∨, and then I'm saying, by hook or by crook, I don't really care, a little bit non-canonical, maybe upgrade it to...

所以我想做的是证明它是不可约的。啊，好，我明白了。抱歉，你用这个引理来……对，所以这里发生了某种非典范的事情。发生的事情是，我从某个东西出发，它是 G、G∨ 的 excursion 代数的特征函数，然后我说，不管用什么办法，我不太在乎，稍微非典范一点，也许把它升级成……

**[01:15:09–01:16:18]** p18 · §5.2 · 题外

> find some Arthur parameter that enhances that. Here's the procedure for doing it. Just namely, you were an eigenfunction for the excursion algebra for G∨, but then there's sort of this finite, this thing finite over the excursion algebra for G∨ acting, and so you can make it an eigenfunction for that as well. And then you get an Arthur parameter. But now my point is, once you are an eigenfunction for that excursion algebra, then actually well there it splits as a product so it's really an isolated point here and so yeah so then what I'm claiming is okay so it corresponds to some point in the spectrum now we have to be a little bit careful about our GIT so points in the spectrum are semi-simple local systems that's what the e points are the Q̄_ℓ points and so I'm claiming that

找到某个 Arthur 参数来增强它。做法是这样的。也就是，你原本是 G∨ 的 excursion 代数的特征函数，但随后有这样一个有限的——这个东西在 G∨ 的 excursion 代数上有有限的作用，于是你可以让它也成为那个的特征函数。然后你就得到一个 Arthur 参数。但现在我的要点是，一旦你是那个 excursion 代数的特征函数，那么实际上——在那里它作为乘积分解，所以它真的是这里的一个孤立点；对，所以我断言的是，好，它对应谱里的某个点，现在我们得对 GIT 小心一点，谱里的点是半单局部系统，Q̄_ℓ 点就是这个，所以我断言

**[01:16:18–01:17:30]** p18 · §5.2 · `rem:concrete` · 构造

> that that's this isolatedness is actually just enough to force it to be irreducible and the idea is the following so so I'll do the amazing trick of proving the contrapositive or whatever so if you start with some semi-simple parameter and suppose it's not irreducible so if it's not irreducible, that implies that there's some co-character from G_m into this HE so sigma factors through its centraliser and so now what I want to do is I want to try and flow my point to get some other points in order to see that it was not irreducible and the way I do that is I modify sigma by only changing what Frobenius does

这种孤立性其实就足以迫使它是不可约的，想法如下。那么我就用那个了不起的技巧，去证逆否命题还是什么。所以如果你从某个半单参数出发，假设它不是不可约的。如果它不是不可约的，那就意味着存在某个从 G_m 到这个 HE 的余特征，使得 sigma 通过它的中心化子分解。那么现在我要做的是，我想试着把我的点流动一下，得到一些别的点，以便看出它不是不可约的；我这样做的方式是修改 sigma，只改变 Frobenius 所做的事情

**[01:17:30–01:18:40]** p18 · §5.2 · `rem:concrete` · 构造

> and then exactly using this lambda check. So for every element of GM, so I guess this gives rise to a map from G_m to this LocSys, well, to the spectrum of the excursion algebra, let's say, LocSys_{H_E} arithmetic, which then maps to the spectrum of this excursion algebra. I'm saying this map is, you can easily see that this is non-constant and it sends one, to the sigma Arthur. And so that gives the contradiction. Is it OK? So it's just, yeah, it's just the simple thing about the structure of the Weil group, which is that if you have a local system, because there's the z-quotient of the Weil group,

然后正好用这个 lambda 校验。那么对 GM 的每个元素——我想这给出一个从 G_m 到这个 LocSys 的映射，嗯，到 excursion 代数的谱，就说 LocSys_{H_E} 算术，它再映射到这个 excursion 代数的谱。我说这个映射——你可以很容易看出它是非常值的，而且它把 1 送到 sigma Arthur。于是就给出矛盾。可以吗？所以这其实，对，这只是关于 Weil 群结构的一个简单事实：如果你有一个局部系统，因为 Weil 群有 z-商，

**[01:18:41–01:19:33]** p18 · §5.2 · `rem:concrete` · 构造

> like anytime you have something which centralises your given local system you can use that to just vary the local system by just changing the value of Frobenius using that element and so this was also I guess this was one of Arthur's really key ideas was that somehow there are many annoyances in the Langlands program beyond GL_n so for GL_n if you have a cuspidal automorphic form there's supposed to be this corresponding Langlands parameter and that corresponding Langlands parameter should be irreducible in the cuspidal case and one of the you could say one of the like original sins of groups beyond GL_n is that their Langlands parameters don't have to be irreducible like you can have a cusp form and the corresponding Langlands parameter might not be irreducible and

就像任何时候你有一个东西中心化了给定的局部系统，你就可以用它来变动这个局部系统，办法就是用那个元素改变 Frobenius 的取值。所以这也是——我想这是 Arthur 的一个非常关键的想法：在 GL_n 之外的 Langlands 纲领里，不知怎么地有很多恼人的地方。所以对 GL_n，如果你有一个尖点自守形式，就应该有对应的 Langlands 参数，而在尖点情形下，那个对应的 Langlands 参数应该是不可约的。而 GL_n 之外的群，你可以说，其中一个原罪就是它们的 Langlands 参数不必不可约——比如你可以有一个尖点形式，而对应的 Langlands 参数可能不是不可约的，并且

**[01:19:33–01:20:04]** p18 · §5.2 · 题外

> And one of Arthur's ideas was that, first of all, you shouldn't really think about the class of cuspidal functions. It's not really the right notion. The right notion is sort of these discrete functions, these discrete automorphic forms. And the second thing is that the notion of Langland's parameter isn't quite a right notion. The correct notion involves this SL_2 also. And then the same is, once you fix these two things, then everything kind of works.

而 Arthur 的想法之一是：首先，你不该真的去考虑尖点函数这个类。它不是真正对的概念。对的概念是这些离散函数，这些离散自守形式。第二点是，Langlands 参数这个概念也不太对。正确的概念还要把这个 SL_2 包含进来。然后同样是，一旦你把这两件事固定下来，那么一切就都运转起来了。

**[01:20:04–01:20:30]** p18 · §5.2 · `rem:concrete` · 注

> For these discrete parameters, you'll end up with a Langlands parameter of SL_2 times the Weil group, which is irreducible. And so that's what I'm explaining here. So corollaries, in particular, for every cusp form, there's just an irreducible Arthur parameter.

对于这些离散参数，你最终会得到一个 SL_2 乘以 Weil 群的 Langlands 参数，它是不可约的。这就是我在这里解释的东西。所以推论是，特别地，对每个尖点形式，就只有一个不可约的 Arthur 参数。

**[01:20:42–01:22:31]** p18 · §5.2 · 题外

> but even for cusp forms for general reductive groups it may be non-trivial along this SL_2 factor and then I want to make a remark also which is that Laurent Lafforgue proved that every irreducible like lisse sheaf on X is pure, let me just call it pure, of some weight, you know, people who know, of some weight, and this is in Deligne's sense, and so this implies a similar statement for general This just implies by Tannakian formalism, however you want to say it, a similar statement for every group, actually. And so this implies that our sigma-arth is pure, really kind of of weight zero under these hypotheses.

但即使对一般约化群的尖点形式，它沿这个 SL_2 因子也可能是非平凡的。然后我还想作一个说明，就是 Laurent Lafforgue 证明了 X 上每个不可约的 lisse 层都是纯的（pure），我就叫它纯的，某个权的，你知道，懂的人知道，某个权的，这是在 Deligne 的意义下的；所以这意味着对一般的——这只是通过 Tannakian 形式化，随你怎么说，实际上对每个群都意味着类似的陈述。所以这意味着我们的 sigma-arth 是纯的，在这些假设下真的是权零的那种。

**[01:22:41–01:23:33]** p18 · §5.2 · 题外

> And so this implies Arthur's form of the Ramanujan conjecture for people who know. So the usual Ramanujan conjecture says that in a suitable sense, the Hecke eigenvalues of a cuspidal automorphic form should look something like traces of unitary matrices, suitably generalized to arbitrary reductive groups. It was known to be false for Sp_4 since maybe work of Saito and Kurokawa.

所以这意味着 Arthur 形式的 Ramanujan 猜想，懂的人知道。通常的 Ramanujan 猜想说的是，在适当的意义下，一个尖点自守形式的 Hecke 特征值应该看起来像酉矩阵的迹，适当地推广到任意约化群。但人们早就知道它对 Sp_4 是错的，也许是 Saito 和 Kurokawa 的工作。

**[01:23:33–01:24:12]** p18 · §5.2 · `rem:concrete` · 构造

> And Arthur suggested that sort of by incorporating this SL_2, then you could correct this failure of the Ramanujan conjecture. And so that's what we're explaining here. Yeah, okay, let's... In this statement, you're using the interpretation of the Arthur parameter as a homomorphism from the V-group to H-L... H-E? H-E, yeah, sorry. Yeah, or...

而 Arthur 建议，大致上说，通过把这个 SL_2 纳入进来，你就能修正 Ramanujan 猜想的这个失效。所以这就是我们在这里解释的东西。对，好，那我们……在这个陈述里，你把 Arthur 参数解释成从 V-群到 H-L……H-E 的同态？H-E，对，抱歉。对，或者……

**[01:24:12–01:24:41]** p18 · §5.2 · `rem:concrete` · 定理

> Yeah, I mean, you can say it that way, or you can also just say, yeah. There's always these two ways to think, so you can, I mean, okay, I said it implies a similar statement for Weil group mapping to H, or you could also say it implies a similar statement for the Weil group times SL_2 mapping to a connected reductive group. And I'm supposed to know what weights mean in that context? Yeah. Okay.

对，我是说，你可以那样说，或者你也可以就直接说，对。总是有这两种思考方式，所以你可以，我是说，好吧，我说过它蕴含 Weil 群到 H 的类似陈述，或者你也可以说它蕴含 Weil 群乘以 SL_2 到某个连通约化群的类似陈述。而我在那个语境下应该知道权重是什么意思吗？对。好。

**[01:24:42–01:25:47]** p18 · §5.2 · 题外

> For example, being pure of weight zero essentially means that... Sorry, what am I trying to say? Okay, being pure of weight zero means that whenever you take a representation of your group H, then you get something pure of weight zero. Being pure of some weight, so here the weights are indexed by, let's say I choose my iota. oh yeah but okay but then if it was the Weil group times SL_2 it means if you just restrict along the Weil group factor you get something pure of weight zero that's all you forget the SL_2 yeah but then you start with the representation of G yeah okay um but but the the the really key point is that when you do like in practice when you do that restriction you're not getting

比如说，纯权零本质上意味着……抱歉，我想说的是什么来着？好，纯权零意味着，每当你取群 H 的一个表示，你就会得到某个纯权零的东西。是纯某个权，那么这里权是由……比方说我选定我的 iota 来编号。哦对，但是好吧，但如果它是 Weil 群乘以 SL_2，那意味着如果你只沿 Weil 群这个因子做限制，你得到的是纯权零的东西，就这样，你把 SL_2 忘掉，对，但那样你就从 G 的表示出发，对，好，嗯，但但但真正关键的一点是，当你做，就像在实践中，当你做那个限制的时候，你得到的并不是

**[01:25:47–01:26:51]** p18 · §5.2 · `rem:concrete` · 注

> Other questions? Do you want to make sure I'm in the sense that cuspidal forms are those whose eigenvalues are isolated forms? No, for me the cuspidal forms are, okay, there's this constant term operation from sheaves, but also there's constant term operation for functions, and cuspidal forms are the ones whose constant terms vanish for every proper parabolic. That's what a cuspidal form is.

还有别的问题吗？你是想确认我的意思，即尖点形式是那些其特征值是孤立形式的？不是，对我来说尖点形式是，好，层这边有这个常数项操作，但函数这边也有常数项操作，而尖点形式就是那些对每个真抛物子群其常数项都消失的形式。尖点形式就是这样。

**[01:26:51–01:27:22]** p18 · §5.2 · `rem:concrete` · 注

> or function. There's a different characterization of them, which is that you can just take the space of compactly supported functions and take the vectors that are... Again, let me just assume the group is semi-simple. Take the vectors that, when you act on them by the Hecke algebra and take the span of all possible things that you obtain in that way, that...

或者函数。它们还有另一种刻画，就是你可以直接取紧支撑函数的空间，然后取那些向量……再说一次，我就假设群是半单的。取那些向量，使得当你用 Hecke 代数作用在它们上面，并取你用这种方式得到的所有东西的张成，那个……

**[01:27:22–01:27:58]** p18 · §5.2 · `rem:concrete` · 注

> So if that's finite dimensional, then you're cuspidal, if and only if. So in other words, the cuspidal functions are the span of the honest Hecke eigen functions. But honest Hecke eigen functions include the compact support condition. Sorry, can you repeat again the argument that why you can get this also parameterized isolated point? Why it's an isolated point? Yes.

所以如果那是有限维的，那么你就是尖点的，当且仅当。换句话说，尖点函数就是真正的 Hecke 特征函数的张成。但真正的 Hecke 特征函数包含紧支撑条件。抱歉，你能再重复一下那个论证吗，为什么这也可以被参数化成孤立点？为什么它是孤立点？好。

**[01:27:59–01:29:01]** p18 · §5.2 · `rem:concrete` · 定理

> So I'm saying that that's something very general. Just if you have any commutative ring, let's say, yeah, so you have to wrap your head around the setup a little bit, which is the duality makes it slightly hard. So let's think about what's actually happening here. Do I have space? So the situation was I have basically this. submodule under the excursion algebra.

所以我是说，那是一件非常一般的事情。就如果你有任意一个交换环，比方说，对，所以你得先把这套设定想明白一点，因为对偶性让它稍微有点难。那我们来想想这里实际上在发生什么。我还有地方吗？所以情况是，我基本上有这个。在 excursion 代数下的子模。

**[01:29:02–01:29:32]** p18 · §5.2 · `rem:concrete` · 注

> And so what that corresponds to in the excursion algebra is just a one-dimensional submodule of the excursion algebra. I'm saying this is just some commutative ring, and it's confusing. We don't usually have one-dimensional submodules of commutative rings. They have lots of one-dimensional quotients, not lots of one-dimensional submodules. And if you ask yourself, how can one-dimensional submodules occur, there's an interesting way, which is as associated maximal ideals inside of the ring, and that's what this example is saying.

所以那在 excursion 代数里对应的，只不过是 excursion 代数的一个一维子模。我是说，这只是一个交换环，而这件事让人困惑。我们通常没有交换环的一维子模。它们有很多一维商，而不是很多一维子模。而如果你问自己，一维子模怎么可能出现，有一种有趣的方式，就是作为环内的相伴极大理想，而这就是这个例子在说的。

**[01:29:32–01:30:00]** p18 · §5.2 · `rem:concrete` · 注

> and there's a boring way which is that your ring can just be a product of these two factors and then you take this and that'll be a submodule and geometrically what that's corresponding to is saying like okay you can have some kind of like a little like here the geometric picture is like there's some little infinitesimal thing sticking up in this affine line but I'm saying that if you're actually reduced then your affine scheme will be a disjoint union of two pieces one of which is

还有一种无聊的方式，就是你的环可以只是这两个因子的乘积，然后你取这个，那就会是一个子模，而几何上这对应的是说，好吧，你可以有某种像，这里几何图像就像是，在这条仿射直线里有某个小小的无穷小东西竖起来，但我是说，如果你实际上是约化的，那么你的仿射概形会是两片的无交并，其中一片是

**[01:30:00–01:30:57]** p18 · §5.2 · 题外

> whatever it is, and the other of which is just a point. So, yeah. And so just to complement, if at the very beginning O was omega on the stack of parameters, that would imply that it's only isolated points by exactly this. That is not correct. But you would have the same duality, I mean, no, it's not correct? well because you could argue in this I mean that any eigen I mean each time you have an eigen function it would arise as a sub I mean if O is omega yes and you can't argue as you just did in that case well but the point is that you can't just diagonalize the operators on compactly supported functions

不管那是什么，而另一个只是一个点。对，就是这样。那么补充一句，如果一开始 O 就是参数叠上的 omega，那么正好由这一点就会推出它只有孤立点。这不对。但你会得到同样的对偶性，我是说，不，这不对吗？嗯，因为你可以在这上面论证，我是说，任何特征——我是说，每当你有一个特征函数，它都会作为一个子〔?〕出现，我是说，如果 O 是 omega，对——而在那种情况下你不能像刚才那样论证，嗯，但关键是，你不能只是在紧支函数上把这些算子对角化。

**[01:30:57–01:32:01]** p18 · §5.2 · 题外

> because because um so to say like if you try to diagonalize something that's like eisenstein then you've got an actual eisenstein series which isn't compactly supported yeah um yeah um yeah yeah and i guess um what i was explaining before is that you can check this is also sort of one of the known phenomenon in the business is that You're supposed to be able to ignore the SL_2 exactly in the case that you have a Whittaker model, and that follows from what I was explaining before, that this zeroth term in the filtration, the nilpotent being zero, is exactly the span of the Poincaré function. So, yeah, so what this is saying is like, if you, yeah. Could you explain what Eisenstein series would look like in this case of SL_2? Sense. In any sense you care to.

因为，因为，嗯，这么说吧，如果你试图对角化某个像 Eisenstein 那样的东西，那你就得到了一个真正的 Eisenstein 级数，而它不是紧支的，对，嗯，对，嗯，对对。我猜，嗯，我之前解释过的是，你可以验证这一点，这也算是这一行里已知的现象之一，就是：在你拥有 Whittaker 模型的情形下，你应当能够正好忽略掉 SL_2，而这可以从我之前解释的东西推出，即滤过中的第零项、也就是幂零元取零的那一项，正好是 Poincaré 函数的张成。所以，对，那么这里说的是，如果你，对。你能不能解释一下在 SL_2 这种情形下 Eisenstein 级数会是什么样子？意义。在任何你愿意的意义上。

**[01:32:01–01:33:18]** p18 · §5.2 · `thm:LG` · 定义

> To take it. I feel like I'll just write down the definition of what X and Y series are. I'll try to find a better sense for my question. You can move on in the meantime if you like. Let me, let me, I'll just... Or how about this? Oh no, you're just going to... No. Yeah, I'll probably just say nothing, but it's quick enough. So what I call Eisenstein series here, sometimes maybe it's better to call pseudo-Eisenstein series. So there's this operator where you do sort of pullback and pushforward, so it means that you start with a function on this space of, well, maybe it's all of F_q. So if you start with a function on line bundles on your curve,

接着来。我觉得我就直接把 X 和 Y 级数〔?〕是什么的定义写下来。我会试着为我的问题找到更好的感觉。你如果愿意，可以同时继续往下讲。让我、让我，我就……或者这样如何？哦不，你只是要……不。对，我大概就什么都不说，不过这够快的。那么我在这里所说的 Eisenstein 级数，有时也许叫伪 Eisenstein 级数更好。所以有这么一个算子，你做某种拉回和推前，也就是说，你从这么一个空间上的函数出发，嗯，也许它就是整个 F_q。所以如果你从曲线上线丛上的一个函数出发，

**[01:33:18–01:34:06]** p18 · §5.2 · `thm:LG` · 定义

> but a function with finite support so it lives only on finitely at zero away from finitely many degrees then you form a function here by saying for my given vector bundle E I look at all possible extensions like this and then I sum over the values of my initial function from there that's called pseudo-Eisenstein series that's always sort of a A very easy operation, so it's like a finite sum, because for a fixed degree, there's only finitely many such extensions. There's a more serious thing you can do. So what that forbids is taking an honest character of the G_m(F_q), because those don't have finite support. Characters don't take the value zero, famously.

……但是是一个有限支撑的函数，也就是它只在有限多个次数上非零，然后你通过下面这样在这里构造一个函数：对我给定的向量丛 E，我考察所有像这样的扩张，然后我把初始函数在那些地方的值加起来，这就叫伪 Eisenstein 级数。这总是某种很容易的操作，所以它像个有限和，因为对固定的次数，这样的扩张只有有限多个。还有一件更严肃的事情可以做。那么它所禁止的，就是取 G_m(F_q) 的一个真正的特征，因为那些没有有限支撑。众所周知，特征不取零值。

**[01:34:06–01:35:13]** p18 · §5.2 · `thm:LG` · 注

> that's what the sort of like true theory of Eisenstein series is about is like if you start with something that doesn't have compact support then you're going to form an infinite sum when you do this and there are ways to manage that that were more or less invented by but let's on the dual side let's say you have a SL_2 parameter that's maybe semi-simple but not irreducible so It's kind of similar to this picture where there's going to be some kind of quotient of the space of compactly supported functions, which is like tensoring over the excursion algebra with your point. And that's... And then it's... It's sort of...

所谓真正的 Eisenstein 级数理论讲的就是这个：如果你从某个没有紧支的东西出发，那么你做这一步时会得到一个无穷和，而有办法去处理它，这些办法或多或少是由〔?〕发明的。不过我们到对偶那一边，假设你有一个 SL_2 参数，它也许是半单的但不可约，那么它有点像这幅图景，会出现紧支函数空间的某种商，它就像是在 excursion algebra 上把你的点做张量积。而那是……然后它……它有点……

**[01:35:14–01:35:55]** p18 · §5.2 · `thm:LG` · 注

> I guess that projection onto that space is going to be given by something like a dot product with the honest Eisenstein series. So it's again sort of giving you a way to make sense of some... It's like there's some object that doesn't quite exist, but it exists in the quotient. I understand. Okay, so in particular you're seeing those Hecke eigen values.

我猜投影到那个空间上会由类似与真正的 Eisenstein 级数做点积的东西给出。所以这又是给你某种方式，去理解某个……就像有某个对象并不完全存在，但它在商里存在。我明白了。好，那么特别地，你看到了那些 Hecke 特征值。

**[01:35:56–01:37:11]** p18 · §5.2 · `thm:LG` · 注

> in some quotient of your space of automorphic forms. Yeah, I mean, yep, yep. Because you see it, like, you know, when we talk about, like, we're talking about, like, some character from here to, see, it's a quotient, it's not a sub, you know, usually. Other questions? Maybe it's kind of similar to what you just said, but... but Eisenstein series themselves typically have trivial constant terms so they should be seen as something inside the function there was this frustration on compactly supported functions which were essentially given by the constant term but the constant term of Eisenstein series in those concatenals is trivial so shouldn't they sit inside the function of compact support even though they don't have compact support?

……在自守形式空间的某个商里。对，我是说，对，对。因为你看到了它，就像，你知道，当我们谈论，就像，我们在谈论从这里到某处的某个特征，你看，它是商，不是子，你知道，通常如此。还有别的问题吗？也许这跟你刚说的有点像，但是……但是 Eisenstein 级数本身通常有平凡的常数项，所以它们应该被看成函数里的某种东西，这里有一个在紧支函数上的滤过〔?〕，它本质上是由常数项给出的，但在那些〔?〕里 Eisenstein 级数的常数项是平凡的，所以它们难道不应该落在紧支函数里面吗，尽管它们并没有紧支？

**[01:37:12–01:38:28]** p18 · §5.2 · 题外

> Can you usually set inside of the tempered functions, the 0-th term? Yes, they are tempered, but maybe what he said of the attacks is... Never mind, I'm good kids. Okay. I mean, like, you get the constant function as a residue of Eisenstein series, so Eisenstein series do produce non-tempered parts of the spectrum also. Yeah, okay, so... So I guess what I want to I probably have time to explain one thing and the two things I would ideally like to explain are kind of where these line bundles come from and the construction of the map between the associated graded and the sections of the line bundle but the other thing I could explain is why

它们通常落在缓增函数里面吗，第 0 项？是的，它们是缓增的，但也许他说的那些攻击〔?〕是……算了，我没事，孩子们〔?〕。好。我是说，你会把常数函数作为 Eisenstein 级数的留数得到，所以 Eisenstein 级数也确实产生谱的非缓增部分。对，好，那么……所以我猜我想——我大概有时间解释一件事，而我理想上想解释的两件事，大致是这些线丛从哪来，以及从相伴分次到线丛截面的映射的构造，但我还能解释的另一件事是为什么

**[01:38:28–01:39:11]** p18 · §5.2 · 题外

> global sections of LocSys^{arith}. Looks the way I say it does. I think I'll do the first thing. There's no major... If anyone has a major objection, speak up. So, where LE comes from and the construction of an app from this Ger_E to sections of LE. And this is a slightly...

LocSys^{arith} 的整体截面。看起来就跟我说的那样。我想我就做第一件事。没有大的……如果谁有重大异议，就说出来。那么，L_E 从哪来，以及从 Ger_E 到 L_E 的截面的一个映射的构造。而这有点……

**[01:39:16–01:40:01]** p18 · §5.2 · 题外

> funny construction. So what I'll do is... Sorry, Sam, can I just make sure I understand the definition of this Ger_E? So let's imagine, so E, we have our poset, we have E, we have the things that are less than it. Yeah. And we take the homotopy-colimit of all the things that are global. So when I say that it's... Okay, so what happened was...

……古怪的构造。那么我要做的是……抱歉，Sam，我能不能先确认一下我对这个 Ger_E 的定义的理解？那么我们设想，E，我们有我们的偏序集，我们有 E，我们有小于它的那些东西。对。然后我们取所有整体的东西的同伦余极限。所以当我说它是……好，那么情况是这样……

**[01:40:01–01:40:32]** p18 · §5.2 · 题外

> I wrote just less than or equal to E, and then I also wrote less than E, but really, okay, it's for every downwardly closed thing. So the fact that this is a filtration is, I think, what you're... That doesn't just mean that the maps are injective. That means something more. It means something more. It means that when you collate all of the things that are less than E, that collation lives in degree zero and is a sub-object of the... Yeah, I would say just the fact that it was a filtration in the...

我写的是小于等于 E，然后我又写了小于 E，但实际上，好，它是对每个下闭的东西。所以它是一个滤过这件事，我想就是你所……那不只是说这些映射是单射。那意味着更多的东西。它意味着更多的东西。它意味着，当你把所有小于 E 的东西归拢起来时，那个归拢落在零次，并且是……的子对象。对，我会说，仅仅它是滤过这件事，在……

**[01:40:52–01:41:22]** p18 · §5.2 · 题外

> Let me just make sure that... Like, if this were even, we just had two things less than it, then we'd be saying that the map from the direct sun into this is an injection, right? Correct. Yeah. Okay. And if it were three, like this and a diamond, then we'd be saying that the pushout sits inside. That's correct. Okay. And you're also saying that the homotopy pushout is the same as the pushout, or are you? I am. Okay, good. So, it's absolutely the strongest thing.

让我先确认一下……就是说，如果这是偶数的情况，我们只有比它小的两样东西，那我们就是在说从直和到这个的映射是单射，对吧？对。是的。好。如果它是三个，比如说这个和一个方块，那我们就是在说推出落在里面。这是对的。好。而且你也是在说同伦推出跟推出是一回事，还是不是？我是在这么说。好，很好。所以，这绝对是最强的那种说法。

**[01:41:22–01:42:02]** p18 · §5.2 · 题外

> It is absolutely the strongest thing possible, yeah, that all is correct. And what I'm, what I'm, how should I say, fumbling at the moment is, is that, in fact, that's part of my definition of a filtration indexed by a poset, is like, for this, like if it were like a square, I'm saying the term for this downwardly closed set is the push out of.

这绝对是最强的那种可能，对，这些全都对。而我此刻——我此刻，该怎么说呢——在磕磕巴巴想说的是，事实上，那是我对一个以偏序集为指标的滤过的定义的一部分，就是说，对这个来说，比如说如果它是一个方块，我是在说这个下闭集对应的那一项是……的推出。

**[01:42:02–01:43:21]** p18 · §5.2 · 题外

> The things that you're saying. Yeah, okay. So, other questions? Okay, so what we'll do is we'll construct the following data. So first, a gerbe on this LocSys HE restricted. So we're going to do everything kind of at the geometric level. So GE is a gerbe. In other words, it's the data of kind of a, well, it's a point to B²G_m, or if you like, it's a twisted version of quasi-coherent sheaves. And in fact, this GE is going to have the property that its square is trivial. So this is kind of categorification of this line bundle LE.

你们说的那些。对，好。那么，还有别的问题吗？好，那我们要做的是，我们将构造下面这些数据。首先，是这个 LocSys_{H_E} 的限制上的一个 gerbe。所以我们基本上一切都在几何层面做。那么 G_E 是一个 gerbe。换句话说，它是这样一个数据，嗯，它是到 B²G_m 的一个点，或者如果你愿意，它是拟凝聚层的一个扭曲版本。而事实上，这个 G_E 会有这样的性质：它的平方是平凡的。所以这算是这个线丛 L_E 的一种范畴化。

**[01:43:21–01:44:28]** p18 · §5.2 · `rem:proof` · 构造

> And then I'll also have a functor from this IndCoh of LocSys_{G∨}. And the restricted doesn't matter anymore. What I'm saying now makes sense in any context. So let me just be a little bit ambivalent. I'm going to have a functor from here to the gerbe-twisted version of this IndCoh. And if I take this IndCoh, Nilp, less than or equal to E, then the map from here to here is going to factor through the category QCoh inside of here. And in fact, it's going to give rise to a functor from IndCoh, Nilp, less than or equal to E, mod,

然后我还会有一个从这个 LocSys_{G∨} 的 IndCoh 出发的函子。加不加限制已经不重要了。我现在说的东西在任何语境下都说得通。所以我干脆说得含糊一点。我会有一个从这里到这个 IndCoh 的 gerbe 扭曲版本的函子。而如果我取这个 IndCoh, Nilp, 小于等于 E，那么从这里到这里的映射会穿过这里面的 QCoh 范畴。而事实上，它会产生一个从 IndCoh, Nilp, 小于等于 E, mod，

**[01:44:29–01:45:17]** p18 · §5.2 · `rem:proof` · 构造

> IndCoh_Nilp, less than E, into this quasi-coherent, twisted version of this LocSys_{H_E}, and then the last step of the program is you take the trace of Frobenius. Oh, and it'll give rise to a functor like this, and you'll prove that this preserves compact objects, and so therefore it makes sense to take the trace of Frobenius, and that's exactly going to give me a map from this Ger_E of global sections of locus.

IndCoh_Nilp, 小于 E，到这个 LocSys_{H_E} 的拟凝聚的、扭曲版本的函子，而整个程序的最后一步是取 Frobenius 的迹。哦，它会给出一个这样的函子，而你会证明它保持紧对象，因此取 Frobenius 的迹是有意义的，而那恰好会给我一个从这个 Ger_E 到 LocSys 的整体截面的映射。

**[01:45:17–01:46:43]** p18 · §5.2 · `rem:proof` · 构造

> G∨ arithmetic with coefficients in omega to global sections of this LocSys_{H_E} arithmetic with coefficients in some line bundle, which is itself the trace of this gerbe, some slightly enhanced sense. And so in order to do this, I have to tell you some general Lie theory around nilpotent elements. So remember I have this Jacobson-Morozov of SL_2. So this gives rise to a grading on the Lie algebra. I'm going to take, for example, g∨_{≥i}. I'll just use notation like this to be the direct sum of j greater than or equal to i.

从 LocSys_{G∨} 的算术版本、系数取在 omega 中的整体截面，到 LocSys_{H_E} 的算术版本、系数取在某个线丛中的整体截面，而这个线丛本身是这个 gerbe 的迹，在某种略微加强的意义上。那么，为了做这件事，我得给你们讲一些关于幂零元的普遍 Lie 理论。还记得我有这个 SL_2 的 Jacobson–Morozov。所以这给出 Lie 代数上的一个分次。我准备取，比如说，g∨_{≥i}。我就用这样的记号，表示 j 大于等于 i 的直和。

**[01:46:43–01:47:21]** p18 · §5.2 · `rem:proof` · 构造

> j-th graded piece. So this g∨_{≥1} is nilpotent for every i greater than 0. So this integrates to some group. I should say, maybe a good way to think about what this construction that I'm going to explain is doing is that it's extracting some kind of Whittaker coefficient in some sense, but on the spectral side and for general nilpotent elements.

第 j 个分次片。所以这个 g∨_{≥1} 对每个大于 0 的 i 都是幂零的。所以它可以积分成某个群。我应该说，也许思考我接下来要解释的这个构造在做什么的一个好方式是：它在某种意义上是在提取某种 Whittaker 系数，但是在谱侧，而且是对一般的幂零元。

**[01:47:21–01:48:52]** p18 · §5.2 · `rem:proof` · 构造

> So, that's the kind of thing I'm trying to articulate here. And, yeah, so this integrates to this g∨_{≥1}. And so, here's what people say. So, okay, I guess I have this SL_2. I'm going to write E, yeah. That's right, yeah. Let me explain explicitly what the line bundle is, maybe after giving the discussion. I mean, I can explain it very abstractly. What am I trying to say? So if you take this thing restricted, so what are...

所以，这就是我在这里想努力说清楚的那类东西。然后，对，所以这个可积到这个 g∨_{≥1}。那么，人们是这么说的。那么，好，我猜我有这个 SL_2。我准备写 E，对。是这样，对。让我明确地解释这个线丛是什么，也许放在讲完这段讨论之后。我是说，我可以非常抽象地解释它。我想说的是什么呢？那么，如果你取这个东西的限制，那么……

**[01:48:52–01:50:04]** p18 · §5.2 · `rem:proof` · 构造

> gerbe gives us is a map like this and this gerbe you can see is actually Frobenius equivariant so on Frobenius fixed points this is going to give rise to a map to the fixed points here under the identity which is Bμ_2 × B²μ_2 that's like sort of usually the is it okay it's like usually you get g mod g if you take the fixed points under the identity of on BG. And so this maps canonically to B μ_2, and in particular to BGM. So that's the construction. OK, so what people say is you try to consider the homomorphism

gerbe 给我们的就是这样一个映射，而这个 gerbe 你能看出它实际上是 Frobenius 等变的，所以在 Frobenius 不动点上，这会给出一个到这里的恒等映射下的不动点的映射，也就是 Bμ_2 × B²μ_2，那有点像是通常——这样可以吗——就像通常如果你取 BG 上恒等映射下的不动点，你会得到 G/G。所以这个典范地映射到 Bμ_2，特别地映射到 BG_m。这就是那个构造。好，那么人们说的是，你试着考虑这个同态

**[01:50:04–01:51:06]** p18 · §5.2 · `rem:proof` · 构造

> So I choose kappa to be the killing form, let's say, in this simple case. So you can consider this homomorphism from g∨_{≥1} to k, but this is sort of a bad idea unless the grading is only by even numbers, because this is in degree minus 2, and so there's something a little bit off about it, and so what you're supposed to do instead is, the following game. So there's this character, first of all, pairing with F. And then you also have the actual space g∨_1, which is greater than or equal to 1 mod greater than or equal to 2. And this is a symplectic vector space with the pairing between two elements given by

所以我取 kappa 是 Killing 型，就说在这个单的情形里。那么你可以考虑这个从 g∨_{≥1} 到 k 的同态，但这是个坏主意，除非分次只在偶数上，因为这东西在次数 −2 上，所以它有点不太对，所以你该做的是下面这个游戏。首先，有这个特征，与 F 配对。然后你还有实际的空间 g∨_1，也就是大于等于 1 模大于等于 2。而这是一个辛向量空间，两个元素之间的配对由下式给出：

**[01:51:06–01:52:07]** p18 · §5.2 · `rem:proof` · 构造

> kappa of F against the bracket between C1 and C2 and a good picture to have in mind for the sort of and the fact that this is symplectic that's non-degenerate follows from the representation theory of SL_2 and sort of a good picture to have in mind here is that you have this g∨_{≥2}. This is mapping via the character I just defined, size of f, to this one-dimensional vector space. Here's this g∨_{≥1}. Here's this G∨ 1. And I guess maybe from now on I'm going to call this v, because that's just the notation I use. Here's the pushout.

κ 把 F 与 C1 和 C2 的括号配起来，而一个好用的图像是——以及它是辛的、也就是非退化这件事，都是从 SL_2 的表示论推出来的——而这里一个好用的图像是：你有这个 g∨_{≥2}。它通过我刚才定义的那个特征，也就是与 f 配对，映射到这个一维向量空间。这里是这个 g∨_{≥1}。这里是这个 g∨_1。而我猜也许从现在起我就把它叫做 v，因为这就是我用的记号。这里是推出。

**[01:52:07–01:53:33]** p18 · §5.2 · `rem:proof` · 构造

> and in fact this is a Heisenberg extension of V by K. This is a Heisenberg extension. And so this is sort of what replaces, this Heisenberg extension in some sense is kind of what might replace the character in the case of the principal nilpotent element. So now, so what's the gerbe? So I guess let me give some, So, over this LocSys_{H_E}, I have a sort of symplectic bundle, whose fibre at a given local system is going to be the cohomology of X with coefficients in this V sigma, and I shift by one. And this has an obvious, oh sorry, it's an orthogonal bundle.

而事实上这是 V 被 K 的一个 Heisenberg 扩张。这是一个 Heisenberg 扩张。所以这在某种意义上就是替代物，这个 Heisenberg 扩张在某种意义上就是主幂零元情形下可能替代特征（character）的那个东西。那么现在，这个 gerbe 是什么？那我猜让我给一些……那么，在这个 LocSys_{H_E} 上，我有一个某种辛丛，它在给定局部系统处的纤维将是 X 的、系数在这个 V sigma 里的上同调，然后我移位一。而它有一个显然的——哦抱歉，它是一个正交丛。

**[01:53:35–01:54:05]** p18 · §5.2 · `rem:proof` · 构造

> This has an obvious... So this formula with the shift by one, you're supposed to think of as kind of the derived version of H¹(X) with coefficients in this V twisted by sigma. V is the same one as above. So this V has a symplectic inner product. So this is the symplectic local system on X. And then when I try to cup the two classes together, I get minus one times minus one is an even.

这有一个显然的……那么这个带移位一的公式，你应该把它想成 H¹(X) 系数在这个被 sigma 扭过的 V 里的某种导出版本。V 就是上面那同一个 V。所以这个 V 有一个辛内积。所以这是 X 上的辛局部系统。然后当我把两个类杯积在一起时，我得到负一乘负一是一个偶数。

**[01:54:05–01:55:04]** p18 · §5.2 · `rem:proof` · 构造

> interproduct on this bundle. Good so far? And so you can form the corresponding Clifford algebra, and that gives rise to a gerbe, essentially modules over the Clifford algebra. So that's what the gerbe is. So there's a nice interpretation of this gerbe.

……在这个丛上的内积。到这里还好吧？于是你可以构造相应的 Clifford 代数，而这就给出一个 gerbe，本质上就是 Clifford 代数上的模。所以 gerbe 就是这个东西。那么这个 gerbe 有一个很好的解释。

**[01:55:14–01:56:34]** p18 · §5.2 · `rem:proof` · 构造

> Yeah, maybe let me call this orthogonal bundle E. There's a nice interpretation of this gerbe due to Preygel. Well, probably building on earlier works of Kapustin. Well, I don't know exactly the history. I learned it from a paper of Preygel. And so what is it? So basically it's you do the following game. So you take this space of local systems. It has this orthogonal bundle, so this is some quadratic bundle, if you like. In particular, there's a canonical map down to A¹ from here, so this is the quadratic form. Then you take IndCoh on the fibre over zero. Basically, because this is the fibre over zero of something, there's some quotients you can form. I guess I'll take this in a moment.

对，也许让我把这个正交丛叫作 E。这个 gerbe 有一个很好的解释，是 Preygel 的。嗯，大概是建立在 Kapustin 更早的一些工作之上。嗯，我不太清楚确切的历史。我是从 Preygel 的一篇论文里学到的。那么它是什么呢？基本上就是，你玩下面这个游戏。你取这个局部系统的空间。它带有这个正交丛，所以如果你愿意，这是某个二次丛。特别地，从这里有一个典范的映射向下到 A¹，所以这就是那个二次形式。然后你在零上的纤维取 IndCoh。基本上，因为这是某个东西在零上的纤维，你可以构造一些商。我想我过一会儿再讲这个。

**[01:56:35–01:57:53]** p18 · §5.2 · `rem:proof` · 构造

> There's some quotient. It's called matrix factorizations of Q, which is just a name. It's some kind of notation. And if you pass to the G_m-equivariant category on both sides, then it turns out that this is this IndCoh twisted by the gerbe on the space. I mean, this is something which works for any Y. And what's this MF of Q? This is the following thing. So if you take IndCoh on 0 times 0 over A1, this acts on anything that has the form F, I can't call it F, phi inverse of 0 for any function phi. And this has this quotient category.

有一个商。它叫作 Q 的矩阵分解（matrix factorizations of Q），这只是一个名字。它是某种记号。而如果你在两边都过到 G_m-等变范畴，那么结果就是，这是该空间上被 gerbe 扭过的 IndCoh。我是说，这是对任何 Y 都成立的东西。那么这个 MF of Q 是什么？是这样的东西。如果你在 A1 上的 0 乘 0 上取 IndCoh，它作用在任何形如 F——我不能叫它 F——φ 逆零的东西上，对任意函数 φ。而它有这个商范畴。

**[01:57:54–01:59:20]** p18 · §5.2 · `rem:proof` · 构造

> This is K of beta module. Why am I saying, am I wrong to say quotient? Yeah, quotient category. And this has this quotient, which is K of beta plus or minus one modules. And so you, MF is obtained by tensoring up. There's a weird thing with two-fold co-modular shifts here. Like that, if you're saying that is in code twisted by the gerbe. But doesn't that depend on exactly what you mean by how you twist a category by a gerbe? Because this thing is a two-periodic category. But the G_m-invariance eats up the two-periodicity. So, like for me, what a gerbe is is basically a category with an action of QCoh, that's sort of invertible. Yeah, even better is, the actual definition is it's locally trivial, yeah. And so, yeah, here I defined a category with an action, and then it's a yes or no question, is it a gerbe, and yeah.

这是 β-模的 K。我为什么说——我说商说错了吗？对，是商范畴。而它有这个商，就是 β 加一或减一模的 K。于是你，MF 是通过往上张出来的。这里有个奇怪之处，是关于二重的上同调移位的〔?〕。就像那样，如果你说那是被 gerbe 扭过的 IndCoh。但这不就取决于你说的「用一个 gerbe 去扭一个范畴」到底是什么意思吗？因为这东西是一个二周期的范畴。但 G_m-不变性把这二周期性吃掉了。所以，对我来说，gerbe 基本上就是一个带 QCoh 作用的范畴，而这个作用在某种意义上是可逆的。对，更好的说法是，真正的定义是它局部平凡，对。所以，对，这里我定义了一个带作用的范畴，然后问题就变成是或否：它是不是 gerbe，对。

**[01:59:20–01:59:45]** p18 · §5.2 · `rem:proof` · 构造

> But so the G_m-invariance here is like saying, if I take these sorts of modules in the Z-graded world, that's a category which is a little non-canonically equivalent to fact, maybe. Or different, reasonable people might make different choices about the isomorphism they chose there.

但这里 G_m-不变性相当于说，如果我在 Z-分次的世界里取这类模，那是一个多少非典范地等价的范畴〔?〕，也许吧。或者说，不同的人对他们在那里选的同构可能做出不同的、合理的选择。

**[02:00:02–02:01:03]** p18 · §5.2 · `rem:proof` · 构造

> And then, how does the construction go? So what I'm going to do is take LocSys, and then I'll take HE, semi-direct product, this g∨_{≥1}. So this HE, remember, was the centraliser of the full SL_2, and so it really acts on everything coming from the Jacobson-Morozov theory. of course I should quotient by some GM and you need a little bit of care about that but let me not do it right now and then what do I want to say so now this is going to map down to LocSys_{H_E} semi-direct product with this Heisenberg for V and then further it'll map down to this LocSys_{H_E} semi-direct V

然后，这个构造是怎么走的？那么我要做的是取 LocSys，然后我取 H_E，半直积，这个 g∨_{≥1}。所以这个 H_E，记得，是整个 SL_2 的中心化子，所以它确实作用在来自 Jacobson–Morozov 理论的一切东西上。当然我应该对某个 G_m 取商，这上面需要小心一点，但我现在先不做。然后我想说什么？那么现在这将映射向下到 LocSys_{H_E} 与这个 V 的 Heisenberg 的半直积，然后再往下它会映射到 LocSys_{H_E} 半直积 V

**[02:01:03–02:02:16]** p18 · §5.2 · `rem:proof` · 构造

> and this is our quadratic bundle in this case and then further it'll map down to LocSys_{H_E} and everywhere it's mod G_m, mod G_m and let me just make a remark so okay so this had this quadratic form Q that went down to A¹ and so what I'd like to say is that this maps to Q inverse of zero. Because then what I can do is I can take a coherent sheaf, pull it back, push it forward, push it forward, and then by design, IndCoh on this space maps down to this, my category, twisted by the gerbe. And in order to do that, there's just a very beautiful, I mean, it's a very nice exercise somehow with Heisenberg groups, which is that if you think

而在这个情形里这是我们的二次丛，然后再往下它会映射到 LocSys_{H_E}，而且到处都要 mod G_m、mod G_m。让我就说一句评注。好，那么这个东西有这二次形式 Q，它向下走到 A¹，所以我想说的是，这映射到 Q 逆零。因为那样我就可以做的是：取一个凝聚层，拉回、前推、前推，然后按设计，这个空间上的 IndCoh 映射向下到我的这个范畴，被 gerbe 扭过的那个。而为了做到这一点，有一个非常漂亮——我是说，这某种意义上是一个关于 Heisenberg 群的很好的练习——就是，如果你考虑

**[02:02:16–02:03:10]** p18 · §5.2 · `rem:proof` · 构造

> sort of what's happening okay so here there's a V so just sort of ignore the HE everywhere so this is basically LocSys_V this is basically locus of the Heisenberg group and what I'm doing is I'm saying V maps to BG_a that's that's sort of what the Heisenberg group is doing for you so this is a homomorphism of stacks and And that lets me map from local systems for V to local systems for BG_a. This is itself the cohomology of X with a shift by 2. And in particular, it maps down to just actual H²(X). And that's my copy of this A1. And the statement is that this diagram commutes.

大概发生了什么。好，这里有一个 V，所以到处都把 H_E 忽略掉，那么这基本上就是 LocSys_V，这基本上就是那个 Heisenberg 群所在的地方，而我在做的是说 V 映射到 BG_a，这就是 Heisenberg 群为你做的事，所以这是叠的同态。而这就让我可以从 V 的局部系统映射到 BG_a 的局部系统。这本身是 X 的上同调，移位 2。特别地，它映射向下到真正的 H²(X)。那就是我这个 A¹ 的副本。而断言是，这个图表交换。

**[02:03:12–02:04:13]** p18 · §5.2 · `rem:proof` · 构造

> So that quadratic, if you unwind what the quadratic form is on this bundle, you can interpret it as mapping to LocSys_{BG_a} and then going down to this H², which makes sense because of kind of what I explained the inner product on this space was, it was wedging and then sort of working with the H2 itself. It lands in H². And maybe a small comment is that in the situation in which Frobenius is around, the restricted setting with Frobenius, you shouldn't really think of this as an A1, you should think of it, well, if you want to make this all Frobenius equivariant, you should remember that Frobenius is acting on here by multiplication by Q, and that's ultimately where the Qs come from in the story I was saying before. So, anyway, okay, that was just some outline of the construction. So, okay, thanks everyone.

所以那个二次的，如果你把这个丛上的二次形式展开，你可以把它解释为映射到 LocSys_{BG_a}，然后再向下到这个 H²，这是合理的，因为我解释过这个空间上的内积是什么：它是楔积，然后某种意义上是拿 H2 本身来做事。它落在 H² 里。也许一个小评论是：在 Frobenius 在场的情形里，也就是带 Frobenius 的限制设定里，你其实不应该把它想成 A1，你应该把它想成——嗯，如果你想把这整套都做成 Frobenius 等变的，你应该记得 Frobenius 在这里是按 Q 相乘来作用的，而那最终就是我之前讲的那个故事里这些 Q 的来源。那么，不管怎样，好，那只是构造的一个概要。好，谢谢大家。

**[02:04:13–02:05:00]** p18 · §5.2 · 题外

> Is there some connection of this story we're here with, like, the representation? Yeah. Yeah. Yeah. I think that's how, yeah, maybe I should have said that this construction of the functor is really joint with Ben-Zvi and Venkatesh. And I think that they think about this all as some spectral relative Langlands. The construction of the functor is joint with them. So basically the construction I was just explaining. Oh, the functor from, I would say from here to here.

这个故事跟我们这儿讲的——比如表示——之间有什么联系吗？对。对。对。我觉得是这样的，对，也许我该说一下，这个函子的构造其实是跟 Ben-Zvi 和 Venkatesh 合作的。而且我觉得他们把这整套东西看成某种谱相对 Langlands。函子的构造是跟他们合作的。所以基本上就是我刚才在解释的那个构造。哦，是从——我会说是从这里到这里的函子。

**[02:05:00–02:05:32]** p18 · §5.2 · 题外

> and then the various properties maybe are, I don't know, some complicated. So we're actually doing a spectral analogue of generalised Whittaker coefficients? Correct. Yeah, this is a spectral analogue of generalised Whittaker coefficients. So it's, yeah, I don't know exactly in what sense to say it's like the spectral analogue of the fate representation, but that's kind of...

然后各种性质也许是，我不知道，有点复杂。所以我们实际上是在做广义 Whittaker 系数的谱类比？对。对，这是广义 Whittaker 系数的谱类比。所以它，对，我不知道该在什么意义上说它像是 fate 表示〔?〕的谱类比，但那差不多是……

**[02:05:33–02:06:02]** p18 · §5.2 · 题外

> So I believe there's a, in the geometric setting, that there's an understanding of the Weil representation before passing the Frobenius fixed points. I mean, you know, the Weil representation has some meaning in geometric Langlands. On the, on the automorphic side. Yeah, on the automorphic side. Yeah. So then maybe there's, then it becomes purely a question in geometric Langlands to relate the two, right?

所以我相信，在几何设定里，在取 Frobenius 不动点之前，对 Weil 表示是有某种理解的。我是说，你知道，Weil 表示在几何 Langlands 里是有某种含义的。在——在自守侧。对，在自守侧。对。那么也许就有——那么把这两者联系起来就纯然成了几何 Langlands 里的一个问题，对吧？

**[02:06:03–02:06:35]** p18 · §5.2 · 题外

> I wouldn't, but I'm not saying that this is Langland's dual to anything. Okay, I'm asking though. Oh, that's, that's not, yeah, I don't want to say that at all. Yeah, in general, I don't know at all. There's a sort of very interesting question, which is like, yeah, there's these like generalized Whitaker models for arbitrary nilpotent elements, and what do they correspond to under Langland's duality? No idea. And so, and for me, this is kind of the spectral slipping A and B or something side of.

我不会，但我不是在说这个是什么东西的 Langlands 对偶。好，可我是在问啊。哦，那不是，那不是，对，我完全不想那么说。对，一般情形下，我完全不知道。有一个很有意思的问题，就是，对，对任意幂零元素有这些所谓的广义 Whittaker 模型，它们在 Langlands 对偶下对应什么？毫无头绪。所以，对我来说，这差不多就是谱的、那个……A 和 B 之类的〔?〕那一侧。

**[02:06:35–02:07:24]** p18 · §5.2 · 题外

> of that question we're asking now. Yeah, I don't know the interpretation of these in terms of geometric things, and maybe if I did, this whole story would be a lot simpler in some sense, but... Maybe I can say, at least if you do everything geometrically, on the spectral side, the... Yeah, I mean, that's essentially what's happening in this story. It's just that I'm not talking about... Yeah, I don't know what the, like... Yeah, anyway.

就是我们此刻在问的那个问题的。对，我不知道怎么用几何的东西来解读这些，也许如果我知道的话，这整个故事在某种意义上会简单得多，但是……也许我可以说，至少如果你一切都几何地做，在谱侧……对，我是说，这本质上就是这个故事里正在发生的事。只是我不在讲……对，我不知道那个，就像……对，不管怎样。

**[02:07:28–02:07:55]** p18 · §5.2 · 题外

> Alright, which paper of Tony's is this? The big one about matrix factorization, I forget what it was called, do you know the name? His thesis, yeah. There's one about, there's one that probably has the word matrix factorizations in it, and in the title, and if you search Clifford algebras and Tony Preygel, I think it's the only one that comes up on Google. It's the one that comes up first on Google, yeah, but his thesis, yeah.

好，这是 Tony 的哪篇论文？关于矩阵分解的那篇大的，我忘了它叫什么了，你知道名字吗？他的学位论文，对。有一篇关于——有一篇标题里多半有矩阵分解这个词，如果你搜 Clifford algebras 和 Tony Preygel，我觉得谷歌上只会出来那一篇。就是谷歌上第一个出来的那篇，对，不过那是他的学位论文，对。

**[02:08:01–02:09:00]** p18 · §5.2 · 题外

> But, you know, it's a nice exercise to try to prove also. Yeah, that's the interpretation of these. I can try it. I can tell you after the... I can tell you after the... Also, this Ger_E can be related to some filtration just on automorphic side. Yeah. like we can do filtration on the singular support like for example in SL_2 case that's Ger_E principle should have trivial singular support and how this Ger_E is related to another filtration okay so the most direct construction I know of this filtration goes through derived geometric Satake

不过，你知道，试着把它也证出来是个不错的练习。对，那就是对这些东西的解读。我可以试试。我可以在……之后告诉你。我可以在……之后告诉你。另外，这个 Ger_E 可以跟自守侧上的某个滤过联系起来。对。比如我们可以对奇异支撑做滤过，比如在 SL_2 的情形，那个 Ger_E 原则上应该有平凡的奇异支撑；还有这个 Ger_E 跟另一个滤过是怎么联系起来的——好，所以我知道的这个滤过，最直接的构造要经过导出几何 Satake。

**[02:09:00–02:09:26]** p18 · §5.2 · 题外

> So you can extract the filtration from staring at derived Satake, essentially, and it'll give you the right filtration on the automorphic side. There's another filtration, which is the filtration by singular support, and that's a filtration by nilpotent elements in G, whereas this is a filtration by nilpotent elements in G-Chak. So we expect some, like, other reversion.

所以本质上你盯着导出 Satake 就能把这个滤过抽出来，它会在自守侧给你正确的滤过。还有另一个滤过，就是按奇异支撑的滤过，那是按 G 里的幂零元素的滤过，而这个是按 G∨ 里的幂零元素的滤过。所以我们期待某种，比如，反过来的东西。

**[02:09:26–02:10:11]** p18 · §5.2 · 题外

> You might expect some order-reversing thing, but yeah, there's this, I forget, it's called maybe Lusztig-Spaltenstein duality, other names get attached to it. There's a map, a duality map, which is not a isomorphism, it's an isomorphism for GL_n, and it's not an isomorphism in general, between nilpotent elements and G and G∨. It's a duality on what are called special nilpotent elements. And so there's a nice paper by Sergey Lysenko which is contemplating exactly these kinds of questions in general. So it is known that sort of at the lowest and highest levels, like the zero and principal behave the way you're suggesting.

你也许会期待某种反序的东西，但是对，有这个——我忘了，也许叫 Lusztig-Spaltenstein 对偶，还有别的名字被挂上去。有一个映射，一个对偶映射，它不是同构——对 GL_n 它是同构，一般情形它不是同构——是在 G 和 G∨ 的幂零元素之间。它是所谓特殊幂零元素上的对偶。所以有一篇 Sergey Lysenko 的很好的论文，一般地正是在考虑这类问题。所以已知的是，在最底层和最顶层，比如零和主幂零，行为正如你所说的那样。

**[02:10:11–02:11:02]** p18 · §5.2 · 题外

> That's known due to, I guess, my work with Joachim and then also a paper, a solo paper of Joachim's. And, yeah. That's basically my full knowledge of the question. In the classical theory, there is a conjecture that the maximal orbit in the wavefront set of any chromatic representation should be special. Do we have a geometric analogue, please? That's what Sergei is suggesting in his paper. So it could be that if you deal with the singular support of an automorphic sheaf, you can ask for what's the largest nilpotent where the singular support is non-zero, and it could be that's always a special nilpotent. Definitely I don't know any counterexample to that fact.

那是已知的，我想是出自我跟 Joachim 的工作，然后还有一篇论文，Joachim 单独的一篇论文。对。这基本上就是我对这个问题的全部了解。在经典理论里有一个猜想：任何 chromatic 表示的波前集里的极大轨道都应该是特殊的。请问我们有几何的类比吗？那就是 Sergei 在他论文里提议的东西。所以可能是这样：如果你考虑一个自守层的奇异支撑，你可以问奇异支撑非零的最大的幂零元素是什么，而那可能总是特殊幂零。我肯定不知道这个事实的任何反例。

**[02:11:02–02:11:34]** p18 · §5.2 · 题外

> But that's the kind of thing that Sergei is suggesting in his paper. So instead of wavefront set, you say singular support. But I just, I have no, yeah, I have no way of testing that question. Alright, well, thanks.

但那就是 Sergei 在他论文里提议的那类东西。所以不是波前集，而是说奇异支撑。但我只是，我没有——对，我没有办法检验那个问题。好，那么，谢谢。
