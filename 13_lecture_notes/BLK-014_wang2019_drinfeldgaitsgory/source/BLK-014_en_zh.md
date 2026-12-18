# BLK-014 · 英中对照语料（三层：raw / en / zh）

> 讲者：Jonathan Wang；题名：The Drinfeld-Gaitsgory operator on automorphic functions。质量等级 B（可用待校）：`en_raw` 是未改的 Whisper large-v3 输出；`en` 是据上下文与公开材料的透明轻校，不是逐句回听稿；`zh` 是逐块中译。

> 机器可读唯一底稿：`BLK-014_en_zh.jsonl`。

## b001 · [t=00:00:00]–[t=00:01:20]

**ASR 原始（未校）**  Thank the organizers for inviting me to speak and also inviting me to this workshop. I've been learning a lot so far. So the goal of this talk is really to ask a specific question. And so there's many questions in life. And so the content of this talk is going to try to formulate this question and explain why it's interesting. So the question lives in the world of classical automorphic forms. So over a number field or right larger? Okay, so automorphic forms, I mean functions on the automorphic space, which I want to be denoting by bracket G of G of A mod G of F.

**English（轻校）**  Thank the organizers for inviting me to speak and also inviting me to this workshop. I've been learning a lot so far. So the goal of this talk is really to ask a specific question. And so there's many questions in life. And so the content of this talk is going to try to formulate this question and explain why it's interesting. So the question lives in the world of classical automorphic forms. So over a number field or a function field, right? Okay, so automorphic forms, I mean functions on the automorphic space, which I want to be denoting by bracket G, of G of A mod G of F.

**中文**  感谢组织者邀请我来作报告，也感谢邀请我参加这次研讨会。到目前为止我学到了很多。所以，这次报告的目标其实是要提出一个具体的问题。生活中有很多问题，而这次报告的内容就是试图把这个问题表述清楚，并解释它为什么有意思。这个问题属于经典自守形式的领域。是在数域上，还是在函数域上？对。这里说的自守形式，我指的是自守空间上的函数，我想把这个空间记作 [G]，也就是 G(A) 模 G(F)。

## b002 · [t=00:01:22]–[t=00:02:40]

**ASR 原始（未校）**  But so the motivation is going to be coming from this more evolved geometric theory of automorphic forms, which Tony kind of mentioned in a previous talk, but I'll review it again here. So firstly, you have an analogy between number fields and function fields. So here you have, so a function field means the field of rational functions on Some smooth projective curve over a finite field. And now if you restrict to only the unramified functions, so that means you look at this bracket G, but now you consider the orbits over this maximal compact. So here, all the V is going over all the close points of your curve, and O means the completed local ring at that place. So,

**English（轻校）**  But so the motivation is going to be coming from this more evolved geometric theory of automorphic forms, which Tony kind of mentioned in a previous talk, but I'll review it again here. So firstly, you have an analogy between number fields and function fields. So here you have, so a function field means the field of rational functions on some smooth projective curve over a finite field. And now if you restrict to only the unramified functions, so that means you look at this bracket G, but now you consider the invariants under this maximal compact. So here, all the v is going over all the closed points of your curve, and O means the completed local ring at that place. So,

**中文**  不过，动机来自更几何的自守形式理论；Tony 在之前的报告中多少提到过，但我这里再回顾一遍。首先，数域与函数域之间有类比。这里，函数域是指某个有限域上光滑射影曲线的有理函数域。现在，如果你只限制到非分歧函数，也就是说你仍看这个 [G]，但现在是考虑对这个极大紧子群取不变〔ASR: orbits over；按数学语境疑为 invariants under〕。这里 v 遍历曲线的所有闭点〔ASR: close points〕，而 O 表示该处的完备局部环。

## b003 · [t=00:02:41]–[t=00:04:15]

**ASR 原始（未校）**  They observed that this is the same as the rational points on this moduli stack Bun G. So Bun G denotes the moduli stack of G bundles on this particular curve X. So this is some geometric object. And for the purposes of this talk, basically, we can think about Bun G really just as this automorphic space. But so now that we have this geometric object, so over a finite field, we can use the function sheaves dictionary. So this is Grothendieck's function sheaves dictionary. So from a sheaf, you can look at trace of Rovenius, and you can get a function. So the dictionary now lets us go from functions to elatic sheaves. And so here,

**English（轻校）**  They observed that this is the same as the rational points on this moduli stack Bun_G. So Bun_G denotes the moduli stack of G-bundles on this particular curve X. So this is some geometric object. And for the purposes of this talk, basically, we can think about Bun_G really just as this automorphic space. But so now that we have this geometric object, so over a finite field, we can use the functions-sheaves dictionary. So this is Grothendieck's functions-sheaves dictionary. So from a sheaf, you can look at trace of Frobenius, and you can get a function. So the dictionary now lets us go from functions to l-adic sheaves. And so here,

**中文**  他们观察到，这与这个模叠 Bun_G 上的有理点是同一个东西。这里 Bun_G 表示这条特定曲线 X 上 G-丛的模叠。所以这是一个几何对象。就本次报告而言，我们基本上就可以把 Bun_G 真的只看成这个自守空间。但现在我们有了这个几何对象，于是在有限域上可以使用函数—层字典。这就是 Grothendieck 的函数—层字典。从一个层出发，取 Frobenius 的迹，就能得到一个函数。因此这个字典现在让我们从函数走向 l-adic 层。那么在这里，

## b004 · [t=00:04:16]–[t=00:05:28]

**ASR 原始（未校）**  Our curve is still over a finite field. And now, so one last step in this process is that from adele-adic sheaves, you have, so tilde will mean analogy. So you have an analogy between adele-adic sheaves and d-modules. So if you stuck with finite field, then if you restricted to perverse sheaves, then the analogy is an actual equivalence by Riemann-Hilbert. So for certain reasons, you may want to consider kind of not just perverse sheaves or like some larger category, but also, so in the setting of d-modules, we really want to be working with kind of curves over the complex numbers. And so now this kind of tilde becomes an actual analogy. And so we went from automorphic forms on a number field to d-modules just

**English（轻校）**  Our curve is still over a finite field. And now, so one last step in this process is that from l-adic sheaves, you have, so tilde will mean analogy. So you have an analogy between l-adic sheaves and D-modules. So if you stuck with finite field, then if you restricted to perverse sheaves, then the analogy is an actual equivalence by Riemann-Hilbert. So for certain reasons, you may want to consider kind of not just perverse sheaves or like some larger category, but also, so in the setting of D-modules, we really want to be working with kind of curves over the complex numbers. And so now this kind of tilde becomes an actual analogy. And so we went from automorphic forms on a number field to D-modules just

**中文**  我们的曲线仍然定义在有限域上。现在，这个过程中的最后一步是：从 l-adic 层出发〔ASR: adele-adic〕，有——波浪号将表示类比——l-adic 层与 D-模之间有类比。如果你停留在有限域上，并只限制到反常层（perverse sheaves），那么由 Riemann–Hilbert，这个类比是真正的等价。出于某些原因，你可能不想只考虑反常层，或者某个更大的范畴；而在 D-模的设定下，我们真正想处理的是复曲线上的情形。于是现在这个波浪号变成了实际的类比。这样我们就从数域上的自守形式走到了 D-模，只是……

## b005 · [t=00:05:28]–[t=00:06:48]

**ASR 原始（未校）**  Because here, this is where kind of the geometric Langlands program lies. And so this was originally championed by Drinfeld and Lamont, and now is worked on by many other people. So we won't really need to talk about the specifics of this, but the idea is that In the geometric Langlands, because you have sheaves and all these geometric objects, you should be able to see more than at the level of functions. And so the overview of kind of where this question I want to describe comes from is that, so in the setting of geometric Langlands, so Drinfeld and Gaitsgory defined, or firstly defined a particular functor,

**English（轻校）**  Because here, this is where kind of the geometric Langlands program lies. And so this was originally championed by Drinfeld and Langlands, and now is worked on by many other people. So we won't really need to talk about the specifics of this, but the idea is that in the geometric Langlands, because you have sheaves and all these geometric objects, you should be able to see more than at the level of functions. And so the overview of kind of where this question I want to describe comes from is that, so in the setting of geometric Langlands, so Drinfeld and Gaitsgory defined, or firstly defined a particular functor,

**中文**  因为这里正是几何 Langlands 纲领所在之处。这一纲领最初由 Drinfeld 和 Langlands 倡导〔ASR: Lamont〕，现在有许多其他人在研究。我们其实不需要谈它的具体内容，但想法是：在几何 Langlands 中，由于你拥有层和所有这些几何对象，你应该能看到比函数层面更多的东西。那么，我想描述的问题从何而来，其概览是这样的：在几何 Langlands 的设定下，Drinfeld 和 Gaitsgory 定义——或者说首先定义了一个特定的函子，

## b006 · [t=00:06:50]–[t=00:08:06]

**ASR 原始（未校）**  Which can be thought of as a renormalized Verdié duality. So REN stands for renormalized. So they've showed that D here means the category of D modules, but we can just think about it also as some derived category of elatic sheaves. So the check means some kind of dual category. So it just means it's slightly different. It's between a category and it's dual. But just really the idea is that somehow on a sheaves you have Vertier duality, but this is not exactly Vertier duality, but something close. So first they show that you can define this thing, but more importantly, it's an equivalence of categories. And so they also show that from the perspective of geometric Langlands, this is kind of a really fundamental equivalence to consider.

**English（轻校）**  Which can be thought of as a renormalized Verdier duality. So REN stands for renormalized. So they've showed that D here means the category of D-modules, but we can just think about it also as some derived category of l-adic sheaves. So the check means some kind of dual category. So it just means it's slightly different. It's between a category and its dual. But just really the idea is that somehow on sheaves you have Verdier duality, but this is not exactly Verdier duality, but something close. So first they show that you can define this thing, but more importantly, it's an equivalence of categories. And so they also show that from the perspective of geometric Langlands, this is kind of a really fundamental equivalence to consider.

**中文**  它可以被看作一种重整化的 Verdier 对偶。这里 REN 表示重整化（renormalized）。他们证明了：这里的 D 表示 D-模范畴，但我们也可以把它看成某个 l-adic 层的导出范畴。上标 check 表示某种对偶范畴〔听写不清：疑为 hat/∨ 记号的口述〕，只是说它略有不同，是在一个范畴与它的对偶之间。但真正的想法是，在层上你本来有 Verdier 对偶，而这个东西并不恰好是 Verdier 对偶，而是某种接近的东西。首先他们说明可以定义这个东西，但更重要的是，它是范畴的等价。他们还说明，从几何 Langlands 的角度看，这是一个真正值得考虑的基本等价。

## b007 · [t=00:08:08]–[t=00:09:20]

**ASR 原始（未校）**  And so basically somehow like it's unavoidable to consider this equivalence, even though like the definition is maybe a little surprising. So now if we kind of work in this box of ellatic sheaves, so now if you use function-sheaves dictionary, this means that, so I said, Bun-G, you really just think about as the automorphic space. Then just using the dictionary, we're going to get like an actual operator that goes from unramified compactly supported functions on bracket G to just all smooth functions. And so for the slightly surprising thing that I'm going to be talking about in this talk is that, so right now this is over a function field, but it turns out that

**English（轻校）**  And so basically somehow like it's unavoidable to consider this equivalence, even though like the definition is maybe a little surprising. So now if we kind of work in this box of l-adic sheaves, so now if you use functions-sheaves dictionary, this means that, so I said, Bun_G, you really just think about as the automorphic space. Then just using the dictionary, we're going to get like an actual operator that goes from unramified compactly supported functions on bracket G to just all smooth functions. And so the slightly surprising thing that I'm going to be talking about in this talk is that, so right now this is over a function field, but it turns out that

**中文**  所以基本上，考虑这个等价多少是不可避免的，尽管它的定义可能有点出人意料。现在，如果我们在这个 l-adic 层的框框里工作，并使用函数—层字典，这意味着——我刚才说了，可以把 Bun_G 就当作自守空间——仅仅用字典，我们就会得到一个真正的算子，它从 [G] 上非分歧的紧支函数，送到所有光滑函数。而这次报告我要讲的稍微令人惊讶的事情是：眼下这是在一个函数域上，但结果表明……

## b008 · [t=00:09:20]–[t=00:10:33]

**ASR 原始（未校）**  Like, you can generalize this definition in a way so that it makes sense to define as an operator that goes from the short space of automorphic functions over any global field to the space of automorphic forms. Yeah. So, this is over any... So the choice of the letter L is totally arbitrary. At some point I ran out of letters and you look around and that was the only one left. So kind of this side. So kind of this is, this would be, you can think of it as some kind of completion of this. Yeah, so there's some kind of, this is like,

**English（轻校）**  Like, you can generalize this definition in a way so that it makes sense to define as an operator that goes from the Schwartz space of automorphic functions over any global field to the space of automorphic forms. Yeah. So, this is over any... So the choice of the letter L is totally arbitrary. At some point I ran out of letters and you look around and that was the only one left. So kind of this side. So kind of this is, this would be, you can think of it as some kind of completion of this. Yeah, so there's some kind of, this is like,

**中文**  也就是说，你可以推广这个定义，使得把任意整体域上自守函数的 Schwartz 空间〔ASR: short space〕送到自守形式空间的一个算子，定义起来是有意义的。对。所以，这是对任意……字母 L 的选取完全是随意的。某天我用光了字母，你环顾四周，就只剩这一个了。所以这一边……所以这大概是，你可以把它看成这个东西的某种完备化。对，所以存在某种……这就像是，

## b009 · [t=00:10:33]–[t=00:11:42]

**ASR 原始（未校）**  A smaller subset of the big guy, but the check kind of changes support conditions. So yeah, the right should be the analog of automorphic form. So well, it's not smaller, but you can always define it on a smaller category. It's just that these two things are generated by different, have different generators. Right, but I was like, if you define an operator on something smaller, you can kind of, Completed to some larger space. That's kind of the idea here is that to get the equivalence you complete it so that both sides, but somehow in this world it's hardest, like you can't really describe the completed guys classically, but just, we'll see later, like, so.

**English（轻校）**  A smaller subset of the big guy, but the check kind of changes support conditions. So yeah, the right should be the analog of automorphic forms. So well, it's not smaller, but you can always define it on a smaller category. It's just that these two things are generated by different, have different generators. Right, but I was like, if you define an operator on something smaller, you can kind of, completed to some larger space. That's kind of the idea here is that to get the equivalence you complete it so that both sides, but somehow in this world it's hardest, like you can't really describe the completed guys classically, but just, we'll see later, like, so.

**中文**  大东西的一个更小的子集，不过上标 check 有点像在改变支集条件。对，所以右边应该是自守形式的对应物。嗯，其实它并不更小，你总可以在更小的范畴上定义；只是这两边由不同的东西生成，有不同的生成元。对，但我当时想的是，如果你在一个更小的东西上定义了算子，你多少可以……把它完备化到某个更大的空间。这里的想法大概就是：为了得到等价，你把它完备化，使两边……但不知怎么，在这个世界里最难的是，你没法经典地描述完备化后的那些东西，不过，我们之后会看到……

## b010 · [t=00:11:43]–[t=00:13:05]

**ASR 原始（未校）**  Later we'll see that this is kind of an injection, and then you can explicitly describe what the image is, which is smaller than the entire space. So you can think of this as, this line is really saying you're going from some kind of smaller generating subspace of the left to a smaller generating subspace of the right, but these are not the same. And the check is kind of specifying that these two things aren't generated by the same functions. The question really is, what role does this operator L play in the classical theory? So I still don't know the answer to this question. So it's an actual question. But so, before I even define it, let me just note that if you restrict to just the cusp forms, then this operator is just identity. So it's not so

**English（轻校）**  Later we'll see that this is kind of an injection, and then you can explicitly describe what the image is, which is smaller than the entire space. So you can think of this as, this line is really saying you're going from some kind of smaller generating subspace of the left to a smaller generating subspace of the right, but these are not the same. And the check is kind of specifying that these two things aren't generated by the same functions. The question really is, what role does this operator L play in the classical theory? So I still don't know the answer to this question. So it's an actual question. But so, before I even define it, let me just note that if you restrict to just the cusp forms, then this operator is just identity. So it's not so

**中文**  之后我们会看到，这有点像是一个单射，然后你可以显式描述它的像是什么，它比整个空间要小。所以你可以这样理解：这条线其实是在说，你从左边某个较小的生成子空间，走到右边一个较小的生成子空间，但它们并不是同一个。而上标 check 有点像在指明，这两样东西并不是由同样的函数生成的。真正的问题是：这个算子 L 在经典理论中扮演什么角色？我仍然不知道这个问题的答案。所以这是一个真正的问题。不过，在我给出定义之前，请先注意：如果你只限制到尖点形式（cusp forms），那么这个算子就是恒等。所以它并不是那么……

## b011 · [t=00:13:05]–[t=00:14:14]

**ASR 原始（未校）**  Like, you're not going to get anything interesting on cusp forms, so really this is just something dealing with Eisenstein series in a particular way. Okay, so even though kind of the origins are from this geometric Langlands fixture, so in geometric Langlands there's like lots of categories and technical complications, so instead I'm going to start by just defining this operator L from the classical side. And kind of the point is that a lot of these things, we can see it just in the classical picture anyways. So I would define, starting by defining this operator L, and it's just, it'll maybe seem a little like I'm arbitrarily pulling out this definition out of nowhere, but just remember that it did come from some geometric idea that I will explain afterwards.

**English（轻校）**  Like, you're not going to get anything interesting on cusp forms, so really this is just something dealing with Eisenstein series in a particular way. Okay, so even though kind of the origins are from this geometric Langlands picture, so in geometric Langlands there's like lots of categories and technical complications, so instead I'm going to start by just defining this operator L from the classical side. And kind of the point is that a lot of these things, we can see it just in the classical picture anyways. So I would define, starting by defining this operator L, and it's just, it'll maybe seem a little like I'm arbitrarily pulling out this definition out of nowhere, but just remember that it did come from some geometric idea that I will explain afterwards.

**中文**  所以，在尖点形式上你不会得到任何有趣的东西；它其实只是以某种特定方式处理 Eisenstein 级数。好，虽然它的起源来自几何 Langlands 的图景〔ASR: fixture〕，而几何 Langlands 里有许多范畴和技术上的复杂之处，所以我反而要从经典一侧直接定义算子 L。关键点在于，这里很多东西我们其实在经典图景里就能看到。因此我会先定义这个算子 L；它可能看起来有点像我从虚空中任意拽出一个定义，但请记住，它确实来自某个几何想法，我之后会解释。

## b012 · [t=00:14:22]–[t=00:15:10]

**ASR 原始（未校）**  So F will be a global field and A denotes the adeles. And so for the purposes of this talk, G is just going to be SL2. And so in general, so G is split, connected, reductive. But so there is the caveat that, so there is some analytic result for the general G that I haven't checked in the number field case.

**English（轻校）**  So F will be a global field and A denotes the adeles. And so for the purposes of this talk, G is just going to be SL_2. And so in general, so G is split, connected, reductive. But so there is the caveat that, so there is some analytic result for the general G that I haven't checked in the number field case.

**中文**  设 F 是一个整体域，A 表示阿代尔环。就本次报告而言，G 就取 SL_2。一般在一般情形，G 是分裂、连通、约化的。但有一个提醒：对于一般的 G，有一些解析结果，我还没有在数域情形下核查过。

## b013 · [t=00:15:26]–[t=00:16:59]

**ASR 原始（未校）**  So like for function fields, there is no analysis going on and everything is kind of combinatorics and kind of questions about different cones and lattices. So basically everything has been checked for function fields, which means that all of the combinatorial issues have been settled. But I'll point out there's some like analysis that needs to be done in the number field case. So I'll use curly A to denote the space, or for me, a particular space of automorphic forms, but I'll mean smooth k-finite, k is the standard maximal compact. So for SL2 and the rationals, it's SL2 times SLO for all the places. So smooth k-finite functions with uniform moderate growth.

**English（轻校）**  So like for function fields, there is no analysis going on and everything is kind of combinatorics and kind of questions about different cones and lattices. So basically everything has been checked for function fields, which means that all of the combinatorial issues have been settled. But I'll point out there's some like analysis that needs to be done in the number field case. So I'll use curly A to denote the space, or for me, a particular space of automorphic forms, but I'll mean smooth K-finite, K is the standard maximal compact. So for SL_2 and the rationals, it's SL2 times SLO for all the places. So smooth K-finite functions with uniform moderate growth.

**中文**  在函数域情形没有解析上的麻烦，一切多少是组合的，以及关于不同锥和格的问题。所以基本上在函数域情形一切都已被核查，意味着所有组合问题都已解决。但我要指出，在数域情形还有一些分析工作需要做。我会用花体 A 来表示这个空间，或者说我所指的一个特定的自守形式空间；我说的是光滑 K-有限函数，其中 K 是标准的极大紧子群。对于 SL_2 和有理数域，它是所有位点上 SL_2 与 SLO 的乘积〔听写不清；按数学应为 SO(2) 与 SL_2(O_v)，未核实〕。也就是具有一致适度增长的光滑 K-有限函数。

## b014 · [t=00:17:07]–[t=00:18:00]

**ASR 原始（未校）**  On bracket G. So uniform moderate growth means that all of the derivatives are bounded by kind of the same polynomial. And so inside here, we have the short space. So this will be smooth k-finite functions, and now with all derivatives rapidly decreasing. Well, so at the cusp.

**English（轻校）**  On bracket G. So uniform moderate growth means that all of the derivatives are bounded by kind of the same polynomial. And so inside here, we have the Schwartz space. So this will be smooth K-finite functions, and now with all derivatives rapidly decreasing. Well, so at the cusp.

**中文**  也就是在 [G] 上。所谓一致适度增长，是指所有的导数都被同一个多项式所界住。在这个空间里面，我们有 Schwartz 空间〔ASR: short space〕。它将由光滑 K-有限函数组成，不过现在要求所有导数都速降——嗯，也就是在尖点处速降。

## b015 · [t=00:18:02]–[t=00:19:14]

**ASR 原始（未校）**  In the usual picture, there's kind of only one direction, and you want your functions so that, well, when you take all derivatives, it's roughly decreasing as you're going in this y goes to infinity direction. So now this operator L is going to be taking Schwarz functions to the space of onomorphic forms, and so there is already a candidate for such an operator. And that candidate is just the identity, so L is not the identity. So by identity, I mean this natural inclusion of Schwarz functions into all automorphic functions. But it's also not so far from the identity, meaning that this operator, you modify the identity by boundary contributions.

**English（轻校）**  In the usual picture, there's kind of only one direction, and you want your functions so that, well, when you take all derivatives, it's rapidly decreasing as you're going in this y goes to infinity direction. So now this operator L is going to be taking Schwartz functions to the space of automorphic forms, and so there is already a candidate for such an operator. And that candidate is just the identity, so L is not the identity. So by identity, I mean this natural inclusion of Schwartz functions into all automorphic functions. But it's also not so far from the identity, meaning that this operator, you modify the identity by boundary contributions.

**中文**  在通常的图景里，大致只有一个方向；你希望你的函数使得：取所有导数后，沿着 y→∞ 的方向它们是速降的〔ASR: roughly decreasing，按上下文应为 rapidly〕。那么现在这个算子 L 将把 Schwartz 函数送到自守形式空间，所以这样的算子已经有一个候选者了。那个候选者就是恒等映射，不过 L 并不是恒等。我说的恒等，是指把 Schwartz 函数自然包含到所有自守函数中的这个包含映射。但它离恒等也并不远，意思是这个算子是在恒等上加上边界贡献作修正。

## b016 · [t=00:19:26]–[t=00:21:26]

**ASR 原始（未校）**  And so boundaries terms here means you take the constant term of some function and well then you use pseudo-Eisenstein series to get back to automorphic forms. So to define these boundary contributions, let me briefly review constant terms and pseudo-Eisenstein series. So probably everyone knows the definitions but since I'm working in this slightly different setting where I'm not fixing or I'm not working with eigenforms and also there's like the important thing is there will be some kind of strange support conditions so like the review will be more to highlight those aspects and so I'm just going to do it for SL2. But again, relevant combinatorics can be worked out or have been worked out for general G. So constant term operator takes some automorphic function and sends it to what I'll be denoting C sub B, which is smooth k-finite functions on G of A mod T of F.

**English（轻校）**  And so boundary terms here means you take the constant term of some function and well then you use pseudo-Eisenstein series to get back to automorphic forms. So to define these boundary contributions, let me briefly review constant terms and pseudo-Eisenstein series. So probably everyone knows the definitions but since I'm working in this slightly different setting where I'm not fixing or I'm not working with eigenforms and also there's like the important thing is there will be some kind of strange support conditions so like the review will be more to highlight those aspects and so I'm just going to do it for SL_2. But again, relevant combinatorics can be worked out or have been worked out for general G. So constant term operator takes some automorphic function and sends it to what I'll be denoting C sub B, which is smooth K-finite functions on G of A mod T of F.

**中文**  那么这里说的边界项，意思是取某个函数的常数项，然后用伪 Eisenstein 级数回到自守形式。为了定义这些边界贡献，让我简要复习常数项与伪 Eisenstein 级数。大概所有人都知道这些定义，但由于我在一个稍有不同的设定下工作——我不固定特征形式，或者说我不在特征形式（eigenforms）中工作——而且重要的是会有某种奇特的支集条件，所以这个复习更多是为了强调这些方面。我下面就针对 SL_2 来讲。但同样，相关的组合学可以算出来，或者对一般 G 已经算出来了。常数项算子取某个自守函数，把它送到我将记作 C_B 的东西，也就是 G(A) 模 T(F) 上的光滑 K-有限函数。

## b017 · [t=00:21:28]–[t=00:23:00]

**ASR 原始（未校）**  U of A. So the definition is that you're just integrating over U of A, U of F, but I find it helpful to think about it as in this more geometric way where, so you start with some function on the automorphic space, so this is like G of A mod G of F, and then you pull it back to a function considered as just G of A mod N of F, so only modding the Translations, horizontal translations. And then you push forward, or in other words, integrate along the horocycles. So now you just get just the vertical line. So this picture is just for F equals rational numbers. So the idea is that constant term is really some kind of pull-push of functions. And so from this picture, what you want to note is that if you started with some function that's kind of compactly supported,

**English（轻校）**  U of A. So the definition is that you're just integrating over U of A, U of F, but I find it helpful to think about it as in this more geometric way where, so you start with some function on the automorphic space, so this is like G of A mod G of F, and then you pull it back to a function considered as just G of A mod N of F, so only modding the translations, horizontal translations. And then you push forward, or in other words, integrate along the horocycles. So now you just get just the vertical line. So this picture is just for F equals rational numbers. So the idea is that constant term is really some kind of pull-push of functions. And so from this picture, what you want to note is that if you started with some function that's kind of compactly supported,

**中文**  U(A)。定义就是你在 U(A) 模去 U(F) 上积分〔ASR: U of A, U of F；按白板 ∫_{[U]} 理解〕；但我觉得把它想成更几何的方式很有帮助：你从自守空间上的某个函数出发，也就是 G(A) 模 G(F)，然后把它拉回到一个只模 N(F) 的 G(A) 上的函数，也就是只模掉平移——水平方向的平移。然后你再前推，换句话说，沿着 horocycle（极限圆）积分。于是现在你只得到那条竖直线。这幅图只针对 F 是有理数域。所以想法是，常数项其实就是某种函数的拉回—前推。而从这幅图你想注意到的是：如果你从某个紧支函数出发，

## b018 · [t=00:23:01]–[t=00:25:10]

**ASR 原始（未校）**  So then that means that the support is going to be below some x-axis. So then when you do this pull-push, the resulting function, the constant term, is going to only be supported in the downward direction, so near zero. And it's not supported near infinity. And so an analogous statement holds if you replace compactly supported by short functions. So the fact is that if you restrict the constant term to the short space, then it will land inside like this subspace I'll call C minus. So this means functions in C that are rapidly decreasing, or all derivatives rapidly decreasing,

**English（轻校）**  So then that means that the support is going to be below some x-axis. So then when you do this pull-push, the resulting function, the constant term, is going to only be supported in the downward direction, so near zero. And it's not supported near infinity. And so an analogous statement holds if you replace compactly supported by Schwartz functions. So the fact is that if you restrict the constant term to the Schwartz space, then it will land inside like this subspace I'll call C minus. So this means functions in C that are rapidly decreasing, or all derivatives rapidly decreasing,

**中文**  那么这意味着支集将位于某条 x 轴的下方。于是当你做这个拉回—前推时，所得的函数，即常数项，其支集只在向下的方向，也就是靠近零的地方；它在无穷远处没有支集。如果你把紧支函数换成 Schwartz 函数，也有类似的陈述。事实是：如果你把常数项限制到 Schwartz 空间上，它就会落在这个我将称为 C_- 的子空间里。也就是说，C 中那些速降的函数，或者所有导数都速降的函数，

## b019 · [t=00:25:12]–[t=00:27:11]

**ASR 原始（未校）**  In the y goes to infinity direction. So kind of functions in C have two directions, y goes to infinity and y goes to zero. And if you consider Schwarz functions inside here, you would want rapidly decreasing in both directions, but I'm going to separate those two conditions into two subspaces. And so on the other hand, so this is the constant term, which kind of is thought of as some kind of boundary contribution for your function. And then we have the adjoint operator, which goes from, I'll call it, just compactly supported functions or shorts functions inside C sub B to the entire space of automorphic functions. So this, Moglen-Walsperge, All this pseudo-Eisenstein series. So kind of the definition you can think of as just now we're starting from here and you do like a pull push in the opposite direction to get something back on the automorphic space. But this is equivalent to the usual definition where you just sum over lattices. So similarly to how a constant term really lands in this C minus guy, you can check that

**English（轻校）**  In the y goes to infinity direction. So kind of functions in C have two directions, y goes to infinity and y goes to zero. And if you consider Schwartz functions inside here, you would want rapidly decreasing in both directions, but I'm going to separate those two conditions into two subspaces. And so on the other hand, so this is the constant term, which kind of is thought of as some kind of boundary contribution for your function. And then we have the adjoint operator, which goes from, I'll call it, just compactly supported functions or Schwartz functions inside C sub B to the entire space of automorphic functions. So this, Moglen-Walsperge [?], all this pseudo-Eisenstein series. So kind of the definition you can think of as just now we're starting from here and you do like a pull push in the opposite direction to get something back on the automorphic space. But this is equivalent to the usual definition where you just sum over lattices. So similarly to how a constant term really lands in this C minus guy, you can check that

**中文**  是在 y→∞ 的方向上。所以 C 中的函数有两个方向：y→∞ 和 y→0。如果你考虑的是这里的 Schwartz 函数，你会希望它在两个方向都速降，但我要把这两个条件分到两个子空间里。另一方面，这是常数项，它多少被看成你函数的一种边界贡献。然后我们有伴随算子，它从——我将称之为 C_B 中紧支函数或 Schwartz 函数——送到整个自守函数空间。所以这个，Moglen–Walsperge〔严重听写不清：疑为人名/术语，或与白板 [MW] 有关，不能确认〕，所有这些伪 Eisenstein 级数。这个定义你可以这样想：现在我们从这里出发，朝相反方向做一次拉回—前推，回到自守空间上。但这等价于通常的定义，也就是对格求和。同样地，就像常数项确实落在 C_- 这个家伙里，你可以验证……

## b020 · [t=00:27:11]–[t=00:28:36]

**ASR 原始（未校）**  Like Eisenstein, the pseudo-Eisenstein series, it'll converge not only for these compactly supported guys, but as long as you start with something in C+. So this means, you know, the rapidly decreasing as y goes to zero direction. Sorry, I think, well, I think, did I not say... So I guess C should always be moderate growth everywhere. I don't think I wrote that. But other than that, I don't think you need any other condition. Mainly because, so kind of these two are adjoining operators, so kind of you can, whenever you can, as long as you can pair, integrate this guy with this C minus, then you're okay. So yeah, Eisenstein series, you can define it on this opposite subspace.

**English（轻校）**  Like Eisenstein, the pseudo-Eisenstein series, it'll converge not only for these compactly supported guys, but as long as you start with something in C plus. So this means, you know, the rapidly decreasing as y goes to zero direction. Sorry, I think, well, I think, did I not say... So I guess C should always be moderate growth everywhere. I don't think I wrote that. But other than that, I don't think you need any other condition. Mainly because, so kind of these two are adjoint operators, so kind of you can, whenever you can, as long as you can pair, integrate this guy with this C minus, then you're okay. So yeah, Eisenstein series, you can define it on this opposite subspace.

**中文**  和 Eisenstein 级数一样，伪 Eisenstein 级数不仅在那些紧支函数上收敛，而且只要从 C_+ 中的东西出发就会收敛。这里 C_+ 指的是在 y→0 方向速降。抱歉，我想……我是不是没说过……我猜 C 应该处处都是适度增长的。我想我没写这一点。但除此之外，我认为不需要别的条件。主要是因为这两个是伴随算子：只要你能把这边的函数与 C_- 配对、积分，就可以了。所以对，Eisenstein 级数可以在对侧的这个子空间上定义。

## b021 · [t=00:28:54]–[t=00:30:18]

**ASR 原始（未校）**  So now the picture is that we started with some Schwartz function, and then you can take constant term and it'll land in some kind of C minus. And on the other hand, so let me use the opposite Borel, but that's not so important. If you have C plus, you can take Eisenstein operator and get back to automorphic functions. Yeah. And so we said that L is something that goes from here to here. So really we just want some operator that goes between these minus and plus spaces. And so when you have some kind of, or this space that depends on the Borel and an opposite Borel, like there is this, the standard intertwining operator, but so as we'll discuss now, so the standard intertwining operator goes in the opposite direction.

**English（轻校）**  So now the picture is that we started with some Schwartz function, and then you can take constant term and it'll land in some kind of C minus. And on the other hand, so let me use the opposite Borel, but that's not so important. If you have C plus, you can take Eisenstein operator and get back to automorphic functions. Yeah. And so we said that L is something that goes from here to here. So really we just want some operator that goes between these minus and plus spaces. And so when you have some kind of, or this space that depends on the Borel and an opposite Borel, like there is this, the standard intertwining operator, but so as we'll discuss now, so the standard intertwining operator goes in the opposite direction.

**中文**  那么现在的图景是：我们从某个 Schwartz 函数出发，取常数项，它会落到 C_- 里。另一方面——让我用相反的 Borel，不过这不太重要——如果你有 C_+ 中的东西，就可以取 Eisenstein 算子回到自守函数。对。我们说过 L 是从这里到这里的某个东西。所以我们真正想要的是一个在减号与加号空间之间走的算子。而当你拥有这种……或者说这个依赖于 Borel 与相反 Borel 的空间，就有这个标准交织算子；但正如我们马上要讨论的，标准交织算子的方向是相反的。

## b022 · [t=00:30:23]–[t=00:31:19]

**ASR 原始（未校）**  Yeah, so this is a minus, meaning this is the opposite Borel. Yeah, so this is to get the... So intertwining goes from Borel to its opposite, which is why it's needed. So I'll just skip the... So the fact is that the operator is really defined between these two spaces. So the definition is you have something kind of that was...

**English（轻校）**  Yeah, so this is a minus, meaning this is the opposite Borel. Yeah, so this is to get the... So intertwining goes from Borel to its opposite, which is why it's needed. So I'll just skip the... So the fact is that the operator is really defined between these two spaces. So the definition is you have something kind of that was...

**中文**  对，这里有个负号，意思是这是相反的 Borel。对，这是为了得到……所以交织从 Borel 走向它的对侧 Borel，这正是为什么需要它。那我就跳过……事实是，这个算子真正是定义在这两个空间之间的。定义就是：你有某种……

## b023 · [t=00:31:19]–[t=00:32:36]

**ASR 原始（未校）**  G of A mod U minus of A mod T of F. And so if you want something that's invariant under U of A, you just integrate over the unipotent radical. But so note that unlike the constant term and everything we talked about before, this is just integrating over the adelic points of U, so it's really a product of local integrals. So the quality is in quotes because the local integral is

**English（轻校）**  G of A mod U minus of A mod T of F. And so if you want something that's invariant under U of A, you just integrate over the unipotent radical. But so note that unlike the constant term and everything we talked about before, this is just integrating over the adelic points of U, so it's really a product of local integrals. So the equality is in quotes because the local integral is

**中文**  G(A) 模 U^-(A) 模 T(F)。所以如果你想要在 U(A) 下不变的东西，你只需对幂幺根基积分。但请注意，与常数项以及我们之前谈的一切不同，这里只是在 U 的阿代尔点上积分，所以它真正是局部积分的乘积。所以这个等号是加了引号的〔ASR: quality，按上下文校为 equality〕，因为局部积分是……

## b024 · [t=00:32:36]–[t=00:34:08]

**ASR 原始（未校）**  Well, it's over g mod u minus of f, so there's no, like, the global space had a, like, invariance under t of f, so the spaces are slightly different, but essentially, like, this global intertwining operator is just a product of the local ones. And so, so this is, usually when you see intertwining operator, it's once you've fixed the character, but here, kind of, I'm considering these slightly different spaces where I'm not fixing the character. And the relation between the two is kind of by Mellon transform. So the R here stands for radon transform. So because in this particular case where G is just SL2, then SL2, my mod unipotent radical, just identifies with the affine plane with the origin removed.

**English（轻校）**  Well, it's over g mod u minus of f, so there's no, like, the global space had a, like, invariance under T of F, so the spaces are slightly different, but essentially, like, this global intertwining operator is just a product of the local ones. And so, so this is, usually when you see intertwining operator, it's once you've fixed the character, but here, kind of, I'm considering these slightly different spaces where I'm not fixing the character. And the relation between the two is kind of by Mellin transform. So the R here stands for Radon transform. So because in this particular case where G is just SL_2, then SL_2 mod unipotent radical, just identifies with the affine plane with the origin removed.

**中文**  嗯，它是在 g 模 u^-（F 上？）〔ASR: g mod u minus of f，不清楚〕，所以不是——整体空间有对 T(F) 的不变性，因此这些空间稍微不同；但本质上，这个整体交织算子就是局部算子的乘积。通常你见到交织算子时，是已经固定了特征（character）；但这里我考虑的是这些稍有不同的空间，我不固定特征。这两者之间的关系由 Mellin 变换给出。这里的 R 代表 Radon 变换。因为在这个特殊情形，G 就是 SL_2，而 SL_2 模掉幂幺根基，就等同于去掉原点的仿射平面。

## b025 · [t=00:34:09]–[t=00:35:05]

**ASR 原始（未校）**  And so now if you look at the local intertwining operator, what it's doing is you're just taking some function on the affine plane, and this operator is really just integrating along hyperplanes. So hyperplanes of an affine plane also identifies with just the affine plane. But so it's slightly non-standard because we don't consider hyperplanes. So in usual radon transform, you consider any hyperplane, but here we don't consider the ones that go through zero. So the point is kind of this, well, this formulation is both non-standard kind of from number theory because we don't fix a character, and it's also slightly non-standard from geometric analysis because we have this, because we're considering G mod U, we have this kind of punctured condition.

**English（轻校）**  And so now if you look at the local intertwining operator, what it's doing is you're just taking some function on the affine plane, and this operator is really just integrating along hyperplanes. So hyperplanes of an affine plane also identify with just the affine plane. But so it's slightly non-standard because we don't consider hyperplanes. So in usual Radon transform, you consider any hyperplane, but here we don't consider the ones that go through zero. So the point is kind of this, well, this formulation is both non-standard kind of from number theory because we don't fix a character, and it's also slightly non-standard from geometric analysis because we have this, because we're considering G mod U, we have this kind of punctured condition.

**中文**  现在，如果你看局部交织算子，它所做的就是：你取仿射平面上的某个函数，这个算子实际上只是沿着超平面积分。而仿射平面的超平面本身也等同于仿射平面。但这稍微有点非标准，因为我们不考虑某些超平面。在通常的 Radon 变换中，你考虑任意超平面；但这里不考虑过原点的那些。要点是：这个表述从数论角度看有点非标准，因为我们不固定特征；从几何分析角度看也稍微非标准，因为我们考虑的是 G 模 U，所以带有这种穿孔的条件。

## b026 · [t=00:35:05]–[t=00:36:11]

**ASR 原始（未校）**  And so the analytic result is that for G equals SL2, this global operator, once you define it between these two particular spaces, is an isomorphism. And also, so because it's SL2, you can give explicit formulas for each of the local. So the way it's proved is you really first prove that all of the local operators are also isomorphisms.

**English（轻校）**  And so the analytic result is that for G equals SL_2, this global operator, once you define it between these two particular spaces, is an isomorphism. And also, so because it's SL_2, you can give explicit formulas for each of the local. So the way it's proved is you really first prove that all of the local operators are also isomorphisms.

**中文**  解析结果是：当 G 等于 SL_2 时，这个整体算子一旦定义在这两个特定空间之间，就是同构。而且因为它是 SL_2，你可以对每个局部算子给出显式公式。证明的方式是：你实际上先证明所有局部算子也都是同构。

## b027 · [t=00:36:11]–[t=00:38:06]

**ASR 原始（未校）**  Each place you can show that the given explicit formula for the inverse. Yeah, so those were because if you take all of these spaces and you tensor them over all the Vs, you don't get this guy. So the quotation is in this sense that you can't, I guess, you tensor and then you kind of restrict to this global space. Right, yeah. I guess that's like, Also something like I guess part of the, oh yeah, I guess in this case, yeah, there's just no convergence issues. And then here, that's kind of part of the information about the local inverses is that when you put them together, there's no convergence issue. Right, no, not, yeah. Yeah, so that's, the quote is really like a quote. Maybe.

**English（轻校）**  Each place you can show that the given explicit formula for the inverse. Yeah, so those were because if you take all of these spaces and you tensor them over all the v's, you don't get this guy. So the quotation is in this sense that you can't, I guess, you tensor and then you kind of restrict to this global space. Right, yeah. I guess that's like, also something like I guess part of the, oh yeah, I guess in this case, yeah, there's just no convergence issues. And then here, that's kind of part of the information about the local inverses is that when you put them together, there's no convergence issue. Right, no, not, yeah. Yeah, so that's, the quote is really like a quote. Maybe.

**中文**  在每个位点你可以证明给定的逆的显式公式。对，那些是因为：如果你取所有这些空间并在所有 v 上张量，你得不到这个整体空间。所以这里的引号（quotation）是在这个意义上：你不能——我猜你张量之后，还要限制到这个整体空间。对，对。我猜这就像……还有某种，我猜一部分是……哦对，我猜在这个情形下，对，就是没有收敛性问题。而这里，那大概是关于局部逆的部分信息：当你把它们放在一起时，没有收敛性问题。对，不，不是，对。对，所以那就是——那个引号真的就只是个引号。也许吧。

## b028 · [t=00:38:06]–[t=00:39:27]

**ASR 原始（未校）**  Yeah, I always think about that. Yeah, I will talk about something else that might be related to this. Yeah, there's something local that looks similar, but I hadn't thought about just defining this operator locally. So let me just give some remarks, not really about, well, sort of about the proof, but more about kind of the things that this inverse intertwining operator is related to. So firstly, if... So in the Archimedean case, so this, I guess, even before that, let me say that here, k-finiteness is very important. So both at the non-Archimedean and at the Archimedean places, you really need the k-finiteness, otherwise this isomorphism is not true. And so at the Archimedean places, the kind of technique for proof is you basically use

**English（轻校）**  Yeah, I always think about that. Yeah, I will talk about something else that might be related to this. Yeah, there's something local that looks similar, but I hadn't thought about just defining this operator locally. So let me just give some remarks, not really about, well, sort of about the proof, but more about kind of the things that this inverse intertwining operator is related to. So firstly, if... So in the Archimedean case, so this, I guess, even before that, let me say that here, K-finiteness is very important. So both at the non-Archimedean and at the Archimedean places, you really need the K-finiteness, otherwise this isomorphism is not true. And so at the Archimedean places, the kind of technique for proof is you basically use

**中文**  对，我一直在想那个。对，我要讲一些可能与此相关的别的东西。对，有某种局部的、看起来类似的东西，但我之前没想过直接局部地定义这个算子。所以让我给几点注记，不完全是关于——嗯，算是关于证明，但更多是关于这个逆交织算子与哪些东西相关。首先，如果……在阿基米德素位的情形，这个——我猜甚至在这之前，让我说：这里 K-有限性非常重要。无论在非阿基米德还是阿基米德素位，你都确实需要 K-有限性，否则这个同构不成立。而在阿基米德素位，证明的技术基本上是使用……

## b029 · [t=00:39:27]–[t=00:40:44]

**ASR 原始（未校）**  There's known formulas for intertwining operator once you do fix the character and for a particular k-type. I think they were known earlier, but the references are Wallach's article in Corvallis. And also, so in the complex case, there's an article of Duflo. But I think, so both were, it was not the first place it was known, but I just, these were the most available references. But so now, let me say for, so you can, this, the statement kind of is general for any parabolic. You just do a parabolic and it's opposite, and

**English（轻校）**  There's known formulas for intertwining operator once you do fix the character and for a particular K-type. I think they were known earlier, but the references are Wallach's article in Corvallis. And also, so in the complex case, there's an article of Duflo. But I think, so both were, it was not the first place it was known, but I just, these were the most available references. But so now, let me say for, so you can, this, the statement kind of is general for any parabolic. You just do a parabolic and its opposite, and

**中文**  一旦固定特征并对特定的 K-型，交织算子有已知的公式。我想它们更早就被人们知道了，但参考文献是 Wallach 在 Corvallis 的文章。另外，在复情形下，有 Duflo 的一篇文章。不过我想，这两者——这并不是它最早为人所知的地方，只是这些是我最容易找到的参考文献。现在让我说，对于……这个陈述大致对任意抛物子群都成立。你只要取一个抛物子群和它的对侧抛物，然后……

## b030 · [t=00:40:44]–[t=00:42:07]

**ASR 原始（未校）**  You can say it for, so for any G, this is where, like I haven't checked it in the Archimedean case, but so it's checked if you restrict to unramified functions, sorry, arbitrary P. So it's okay on unramified functions, so this is, I don't think it'll be clear from what I've said, but it follows from The Gendrikin-Karpelovitch formula. And here you can use Harish Chandra transform. So the kind of the specialness of unramified is that you have the Harish Chandra transform. And like I have an idea or like a way to generalize the method because so there are formulas. So for more general and not just unramified functions, there are formulas of

**English（轻校）**  You can say it for, so for any G, this is where, like I haven't checked it in the Archimedean case, but so it's checked if you restrict to unramified functions, sorry, arbitrary P. So it's okay on unramified functions, so this is, I don't think it'll be clear from what I've said, but it follows from the Gindikin-Karpelevich formula. And here you can use Harish-Chandra transform. So the kind of the specialness of unramified is that you have the Harish-Chandra transform. And like I have an idea or like a way to generalize the method because so there are formulas. So for more general and not just unramified functions, there are formulas of

**中文**  你可以对任意 G 陈述它；这里我没有在阿基米德情形核查过，但如果你限制到非分歧函数——抱歉，任意 P——它是经过核查的。所以在非分歧函数上没有问题。我不认为从我刚才说的能看出这一点，但它由 Gindikin–Karpelevich 公式推出。这里你可以使用 Harish-Chandra 变换。非分歧情形的特别之处就在于你有 Harish-Chandra 变换。我有个想法，或者说一种推广这个方法的方式，因为确实有公式。对更一般的情形、不只是非分歧函数，有……的公式：

## b031 · [t=00:42:07]–[t=00:43:39]

**ASR 原始（未校）**  Knapp and Zuckerman. So there are, but there's like some analytic, or you need to be careful about like how to state the analytic things. But so now if the field is non-Archimedean, one like this, everything is proof, but also it's related to some interesting other work. So in this case, let me just say that here, If you consider, if you're looking for like a way to describe the inverse, then the integration kernel of this inverse, so this as an object is just a distribution on, so you want to go from g mod u minus to g mod u, so it's just some distribution on the product, but the intertwining operator is kind of a twisted equivariant with respect to

**English（轻校）**  Knapp and Zuckerman. So there are, but there's like some analytic, or you need to be careful about like how to state the analytic things. But so now if the field is non-Archimedean, one like this, everything is proof, but also it's related to some interesting other work. So in this case, let me just say that here, if you consider, if you're looking for like a way to describe the inverse, then the integration kernel of this inverse, so this as an object is just a distribution on, so you want to go from g mod u minus to g mod u, so it's just some distribution on the product, but the intertwining operator is kind of a twisted equivariant with respect to

**中文**  Knapp 和 Zuckerman。所以确实有公式，但这里有些解析上的东西，或者说你在如何陈述这些解析结果时要小心。而如果域是非阿基米德域，像这样的东西——'everything is proof'〔ASR 如此，语义不确定〕——但它也与某些有趣的其他工作有关。在这个情形，让我只说：如果你考虑，如果你想找一种描述逆的方式，那么这个逆的积分核——作为对象，它只是……上的一个分布：你想从 g 模 u^- 走到 g 模 u，所以它只是乘积上的某个分布，但这个交织算子算是相对于……的某种扭曲等变对象〔句子被截断〕。

## b032 · [t=00:43:41]–[t=00:45:25]

**ASR 原始（未校）**  The levy, so m here denotes the levy of parabolic p. So you're kind of looking for some distribution here. And so the relation is that, kind of, so in the group case, Bezirkovnikov and Kazhdans, and so also in a more general spherical variety case, Saklaridis and Venkatesh, so they study some kind of asymptotics They studied an operator that just goes from distributions on G to distributions on this boundary guy. This is F. Geometrically, you can think of this as this is some kind of boundary degeneration of G, or you can think of G as a symmetric space.

**English（轻校）**  The Levi, so M here denotes the Levi of parabolic P. So you're kind of looking for some distribution here. And so the relation is that, kind of, so in the group case, Bezrukavnikov and Kazhdan, and so also in a more general spherical variety case, Sakellaridis and Venkatesh, so they study some kind of asymptotics. They studied an operator that just goes from distributions on G to distributions on this boundary guy. This is F. Geometrically, you can think of this as this is some kind of boundary degeneration of G, or you can think of G as a symmetric space.

**中文**  Levi，这里 M 表示抛物子群 P 的 Levi。所以你要找的分布就在这里。它们之间的关系是：在群的情形，Bezrukavnikov 和 Kazhdan，以及在更一般的球簇（spherical variety）情形，Sakellaridis 和 Venkatesh，他们研究某种渐近（asymptotics）。他们研究了一个算子，直接从 G 上的分布走到这个边界对象上的分布。这是 F。〔原话如此，指代不明〕几何上，你可以把它看成 G 的某种边界退化；或者你可以把 G 看成一个对称空间。

## b033 · [t=00:45:25]–[t=00:47:03]

**ASR 原始（未校）**  And so asymptotics is some kind of nearby cycles type operation. And so the relation between this intertwining operator and this asymptotics is that if you take the asymptotics as just the delta function at the identity in your group, this is the integration kernel for the inverse. So this kind of inverse radon business There's really something about degenerating functions like on a symmetric space. Okay, so now with this result, we can finally come to the definition of L. So it's just defined as, this is in the case of SL2, but as I said, you start with identity, but now you modify it by taking a constant term, and then you compose with this inverse intertwining operator.

**English（轻校）**  And so asymptotics is some kind of nearby cycles type operation. And so the relation between this intertwining operator and this asymptotics is that if you take the asymptotics as just the delta function at the identity in your group, this is the integration kernel for the inverse. So this kind of inverse Radon business, there's really something about degenerating functions like on a symmetric space. Okay, so now with this result, we can finally come to the definition of L. So it's just defined as, this is in the case of SL_2, but as I said, you start with identity, but now you modify it by taking a constant term, and then you compose with this inverse intertwining operator.

**中文**  所以渐近是某种邻近循环（nearby cycles）型的操作。这个交织算子与这个渐近之间的关系是：如果你取的渐近只是群中单位元处的 delta 函数，那么它就是这个逆的积分核。所以这种逆 Radon 的东西，其实真正是关于对称空间上函数的退化。好，有了这个结果，我们终于可以来到 L 的定义。它就定义为——这是在 SL_2 的情形，但正如我所说，你从恒等出发，然后取常数项来修改它，再复合这个逆交织算子。

## b034 · [t=00:47:04]–[t=00:48:46]

**ASR 原始（未校）**  And you send it back to automorphic forms by taking pseudo-Eisenstein series. So this is going from Schwartz functions to automorphic functions. And so in general, this will be an alternating sum over all the standard parabolics. But you can characterize it as follows. So for a cusp form, since the constant term vanishes, it's just identity. And now, so, For SL2, besides the cusps, you just look at the image of the pseudo-Eisenstein operator. So L is just going to switch this Eisenstein operator with some kind of opposite Eisenstein operator if phi is, for example, compactly supported. Sorry, there's a minus. And so this Eisenstein n

**English（轻校）**  And you send it back to automorphic forms by taking pseudo-Eisenstein series. So this is going from Schwartz functions to automorphic functions. And so in general, this will be an alternating sum over all the standard parabolics. But you can characterize it as follows. So for a cusp form, since the constant term vanishes, it's just identity. And now, so, for SL_2, besides the cusps, you just look at the image of the pseudo-Eisenstein operator. So L is just going to switch this Eisenstein operator with some kind of opposite Eisenstein operator if phi is, for example, compactly supported. Sorry, there's a minus. And so this Eisenstein n

**中文**  然后你取伪 Eisenstein 级数把它送回自守形式。所以这是从 Schwartz 函数走向自守函数。一般地，这将是遍及所有标准抛物子群的一个交错和。但你可以这样刻画它：对尖点形式，由于常数项为零，它就只是恒等。现在，对 SL_2，除了尖点情形之外，你只需看伪 Eisenstein 算子的像。所以如果 φ 例如是紧支的，L 就会把这个 Eisenstein 算子换成某种相反的 Eisenstein 算子。抱歉，这里有一个负号。而所以这个 Eisenstein……〔ASR 截断于 n〕

## b035 · [t=00:48:46]–[t=00:50:37]

**ASR 原始（未校）**  Eisenstein minus with this intertwining, so by the usual functional equation for Eisenstein series, it actually tells you that these two operators that I put in brackets have the same, or analytically continue to the same, Mellon transform. So they almost look the same, but since this is not actually defined on pure Eisenstein series, the difference is some kind of, Shifting contours. Yeah, I keep forgetting to say this. Yeah, so it's compatible with Hecke operators. Yeah, I was just going to, yeah, so that's what I, so this is only an analogy, and yeah, it would be interesting if there was a direct relation. Yeah, and also, so you can, this result makes the analogy a little more precise. So firstly, as I mentioned earlier, so L is an injection.

**English（轻校）**  Eisenstein minus with this intertwining, so by the usual functional equation for Eisenstein series, it actually tells you that these two operators that I put in brackets have the same, or analytically continue to the same, Mellin transform. So they almost look the same, but since this is not actually defined on pure Eisenstein series, the difference is some kind of, shifting contours. Yeah, I keep forgetting to say this. Yeah, so it's compatible with Hecke operators. Yeah, I was just going to, yeah, so that's what I, so this is only an analogy, and yeah, it would be interesting if there was a direct relation. Yeah, and also, so you can, this result makes the analogy a little more precise. So firstly, as I mentioned earlier, so L is an injection.

**中文**  Eisenstein^- 与这个交织——所以由 Eisenstein 级数的通常函数方程，它实际告诉你，我括号里的这两个算子具有相同的 Mellin 变换，或者解析延拓到相同的 Mellin 变换。所以它们看起来几乎一样；但由于这在纯 Eisenstein 级数上其实没有定义，差别在于某种移动积分路径（shifting contours）。对，我老忘记说这一点。对，所以它与 Hecke 算子相容。对，我刚才正要说——对，这就是我……所以这只是一种类比，对，如果存在直接的关系那会很有意思。对，另外，你可以……这个结果让这个类比稍微精确了一些。首先，正如我之前提到的，L 是一个单射。

## b036 · [t=00:50:49]–[t=00:51:59]

**ASR 原始（未校）**  And so if you let the image, so this is PSC, which stands for pseudo-compactly supported, but this is more notation from function fields since nothing is compactly supported over a number field. But so if you let this denote the image, then you can explicitly describe it as the functions in A where the constant term actually lands in the space C+. So recall that, well, so recall slash fact is that, well, for SL2, the short space can be described as just the functions in A where the constant term lands inside C minus. So somehow A is this subspace where you actually want the constant terms to have behavior near the boundary, but you don't want it to have behavior somehow like...

**English（轻校）**  And so if you let the image, so this is PSC, which stands for pseudo-compactly supported, but this is more notation from function fields since nothing is compactly supported over a number field. But so if you let this denote the image, then you can explicitly describe it as the functions in A where the constant term actually lands in the space C plus. So recall that, well, so recall slash fact is that, well, for SL_2, the Schwartz space can be described as just the functions in A where the constant term lands inside C minus. So somehow A is this subspace where you actually want the constant terms to have behavior near the boundary, but you don't want it to have behavior somehow like...

**中文**  那么如果你取像——这是 PSC，代表 pseudo-compactly supported（伪紧支），不过这更多是来自函数域的记号，因为在数域上没有任何东西是紧支的。如果你用这个记号来表示像，那么你可以显式地把它描述为 A 中那些常数项实际落在 C_+ 空间里的函数。回忆一下——事实是，对 SL_2，Schwartz 空间〔ASR: short space〕可以被描述为 A 中常数项落在 C_- 里的那些函数。所以不知怎么，A 是这个子空间，在其中你实际上希望常数项在边界附近有某种行为，但你又不想让它有某种像……

## b037 · [t=00:51:59]–[t=00:53:51]

**ASR 原始（未校）**  In the more normal part. Okay, so this is part of it, but now also, so if you started with some function inside the image, there's actually a very simple formula for the inverse. And so this is like the more direct analog of Aubert evolution. So when you look at the inverse, there's actually no intertwining going on because it lands in the part where Eisenstein series does converge. So you just literally take constant term and then apply Eisenstein. Let me, for reasons of time, actually explain where this L guy comes from. So we established, so this operator is an equivalent

**English（轻校）**  In the more normal part. Okay, so this is part of it, but now also, so if you started with some function inside the image, there's actually a very simple formula for the inverse. And so this is like the more direct analog of Aubert involution. So when you look at the inverse, there's actually no intertwining going on because it lands in the part where Eisenstein series does converge. So you just literally take constant term and then apply Eisenstein. Let me, for reasons of time, actually explain where this L guy comes from. So we established, so this operator is an equivalent

**中文**  在更正常的部分里。好，这是其中一部分；但现在还有，如果你从像中的某个函数出发，其逆实际上有一个非常简单的公式。所以这有点像 Aubert 对合（Aubert involution）〔ASR: evolution〕更直接的类比。当你看逆时，其实没有交织在进行，因为它落在 Eisenstein 级数确实收敛的那一部分。所以你只需字面上地取常数项，再应用 Eisenstein。为了时间关系，让我实际解释一下 L 这个家伙从何而来。我们已经确立，这个算子是一个等价……

## b038 · [t=00:53:52]–[t=00:54:50]

**ASR 原始（未校）**  Between two kind of different subspaces of automorphic forms. And so again, you can ask what the integration kernel for L. So this is just the distribution on two copies of bracket G. But if we restrict to just unramified functions, so then the kernel is a distribution, well, because it's unramified, it'll actually identify with a smooth function.

**English（轻校）**  Between two kind of different subspaces of automorphic forms. And so again, you can ask what the integration kernel for L is. So this is just the distribution on two copies of bracket G. But if we restrict to just unramified functions, so then the kernel is a distribution, well, because it's unramified, it'll actually identify with a smooth function.

**中文**  是在两个不同种类的自守形式子空间之间的等价。同样地，你可以问 L 的积分核是什么。它就是 [G] 的两份拷贝上的分布。但如果我们只限制到非分歧函数，那么这个核是一个分布——嗯，由于非分歧，它其实会等同于一个光滑函数。

## b039 · [t=00:54:55]–[t=00:56:52]

**ASR 原始（未校）**  So the kernel is just some element which I'll denote little b inside C infinity of G times G, that's K times K invariant. And so now by, again by they, like functions on this guy are the same as just functions on two copies of rational points of moduli stack of G bundles. So the result joint with Drinfeld For the SL case, and then in a separate paper for general split G, is that this integration kernel really just comes by function sheaves dictionary. So it's the trace of geometric Frobenius of this elatic complex on two copies of Bun G. So here delta denotes the diagonal map from one copy of Bun G.

**English（轻校）**  So the kernel is just some element which I'll denote little b inside C infinity of G times G, that's K times K invariant. And so now by, again by they, like functions on this guy are the same as just functions on two copies of rational points of moduli stack of G bundles. So the result joint with Drinfeld, for the SL_2 case, and then in a separate paper for general split G, is that this integration kernel really just comes by functions-sheaves dictionary. So it's the trace of geometric Frobenius of this l-adic complex on two copies of Bun_G. So here delta denotes the diagonal map from one copy of Bun_G.

**中文**  所以核就是某个元素，我将把它记作小 b，属于 C^∞(G×G)——这里应理解为 [G]×[G]？——它是 K×K-不变的。现在，再次由〔函数—层字典？ASR: by they〕，这个对象上的函数就等同于 G-丛模叠的有理点两份拷贝上的函数。所以与 Drinfeld 合作的结果——对 SL_2 情形，然后对一般分裂 G 是在另一篇单独的文章里——是：这个积分核真正是通过函数—层字典得到的。它是两份 Bun_G 上这个 l-adic 复形的几何 Frobenius 的迹。这里 delta 表示从 Bun_G 的一份拷贝出发的对角映射。

## b040 · [t=00:56:55]–[t=00:58:18]

**ASR 原始（未校）**  So two copies. And Kyo bar just means the constant sheaf on one copy of Bun-G. But, okay, so this still seems kind of random because you just pick some random sheaf and then took the trace of Frobenius. But one note is that if you considered, so kind of in geometry you do, you see more in that you have more functors. So if you considered like delta lower streak, then By Grothendieck-Lefschetz trace formula. So this will also define some kind of integration kernel. And the operator you get is just the identity from the short space to, so the identity inclusion to automorphic functions. So like somehow this is only slightly different from the identity as we kind of already established at the level of functions. But so why do you want to consider

**English（轻校）**  So two copies. And Q-bar just means the constant sheaf on one copy of Bun_G. But, okay, so this still seems kind of random because you just pick some random sheaf and then took the trace of Frobenius. But one note is that if you considered, so kind of in geometry you do, you see more in that you have more functors. So if you considered like delta lower shriek, then by Grothendieck-Lefschetz trace formula. So this will also define some kind of integration kernel. And the operator you get is just the identity from the Schwartz space to, so the identity inclusion to automorphic functions. So like somehow this is only slightly different from the identity as we kind of already established at the level of functions. But so why do you want to consider

**中文**  到两份拷贝。而 Q-bar〔ASR: Kyo bar；按白板应为 \overline{\mathbb Q}_\ell〕只是指 Bun_G 的一份拷贝上的常数层。不过，好，这仍然看起来有点随机，因为你只是随便挑了一个层，然后取了 Frobenius 的迹。但有一点：如果你考虑——在几何里你确实会看到更多，因为你有更多函子——所以如果你考虑 delta 下惊叹（Δ_!，即 delta lower shriek，ASR: lower streak），那么由 Grothendieck–Lefschetz 迹公式，这也会定义某种积分核。而你得到的算子不过是恒等——从 Schwartz 空间〔ASR: short space〕到自守函数的恒等包含。所以不知怎么，这真的只与恒等相差一点点，正如我们在函数层面已经确立的。但那你为什么要考虑……

## b041 · [t=00:58:18]–[t=00:59:32]

**ASR 原始（未校）**  delta lower star. So essentially what Drinfeld and Gaitsgory do kind of basically in a categorical setting is you just like use delta lower star like really as the integration kernel but at the level of like derived categories to define this functor which I denoted by kind of renormalized Verdier duality. And so they show, so they, one, they show that this is well-defined because for delta lower star, you basically show things that amount to convergence issues, but then they show that it's an equivalence. And so the remark is that if you do the same thing with delta lower streak, so what you get is just the usual Verdiere duality, but so the very surprising thing that kind of amounts to

**English（轻校）**  delta lower star. So essentially what Drinfeld and Gaitsgory do kind of basically in a categorical setting is you just like use delta lower star like really as the integration kernel but at the level of like derived categories to define this functor which I denote by kind of renormalized Verdier duality. And so they show, so they, one, they show that this is well-defined because for delta lower star, you basically show things that amount to convergence issues, but then they show that it's an equivalence. And so the remark is that if you do the same thing with delta lower shriek, so what you get is just the usual Verdier duality, but so the very surprising thing that kind of amounts to

**中文**  delta 下星（Δ_*）。所以本质上 Drinfeld 和 Gaitsgory 在范畴设定下所做的基本上是：你真的把 delta 下星当作积分核来用，不过是在导出范畴的层面上，以此定义这个函子，我把它称为重整化的 Verdier 对偶。他们证明——首先，他们证明这是良定义的，因为对 delta 下星，你基本上要证明一些相当于收敛性问题的东西；然后他们证明它是一个等价。评注是：如果你对 delta 下惊叹（Δ_!，ASR: lower streak＝lower shriek）做同样的事情，那么你得到的只是通常的 Verdier 对偶；但非常令人惊讶的事情相当于……

## b042 · [t=00:59:32]–[t=01:01:03]

**ASR 原始（未校）**  So this was kind of one of the origins of why this operator came up is that, well, you expect Verde duality kind of to be an equivalence of categories, but also so... But also, so, this is kind of just the automorphic side. Let me just draw some arrows. But so, it's kind of believed, like, you have geometric Langlands which says that the automorphic side is supposed to correspond to some kind of spectral side. So, Luxus is like the characteristic zero analog of Galois representations. And then, Well, q-co is somehow you arrange them in continuous families, but the, so the prime means that this is not really the right space for something much nastier, but the content here is just, so on the spectral side, like for any quasi-coherent sheaf, you expect, or there is a Serre duality, and so on this side, you have just Serre duality, and there's no problems, and it does give you an equivalence.

**English（轻校）**  So this was kind of one of the origins of why this operator came up is that, well, you expect Verdier duality kind of to be an equivalence of categories, but also so... But also, so, this is kind of just the automorphic side. Let me just draw some arrows. But so, it's kind of believed, like, you have geometric Langlands which says that the automorphic side is supposed to correspond to some kind of spectral side. So, LocSys is like the characteristic zero analog of Galois representations. And then, well, QCoh is somehow you arrange them in continuous families, but the, so the prime means that this is not really the right space for something much nastier, but the content here is just, so on the spectral side, like for any quasi-coherent sheaf, you expect, or there is a Serre duality, and so on this side, you have just Serre duality, and there's no problems, and it does give you an equivalence.

**中文**  所以这多少是这个算子出现的来源之一：你期望 Verdier 对偶是一种范畴等价，但也……而且，这只是自守一侧。让我画一些箭头。不过，人们多少相信——几何 Langlands 说自守一侧应当对应于某种谱一侧。LocSys 有点像 Galois 表示的示性零（characteristic zero）类比。然后，QCoh 是把它们组织成连续族的方式；但是那个撇号（prime）意味着这并不是真正合适的空间，对某种更麻烦的东西而言。但这里的内容只是：在谱一侧，对任意拟凝聚层，你期望——或者说存在 Serre 对偶——在这一侧你只有 Serre 对偶，没有任何问题，而且它确实给出一个等价。

## b043 · [t=01:01:03]–[t=01:02:00]

**ASR 原始（未校）**  And then you'd expect that Verdi duality kind of matches by geometric Langlands, Serre duality on the automorphic side, but like equivalences should match equivalences. And so they show that instead you need to renormalize this slightly. And then like, well, based on compatibility conjectures for geometric Langlands, this should give you a commutative diagram. Yeah, so. Yeah, so the idea is somehow like this, you're forced to consider it because even though this side is very hard to see at the level of classically, it's hard to see duality classically. I guess in the geometric picture, it should be something very fundamental, and then it turns out you can at least define what this thing is at the level of functions.

**English（轻校）**  And then you'd expect that Verdier duality kind of matches by geometric Langlands, Serre duality on the automorphic side, but like equivalences should match equivalences. And so they show that instead you need to renormalize this slightly. And then like, well, based on compatibility conjectures for geometric Langlands, this should give you a commutative diagram. Yeah, so. Yeah, so the idea is somehow like this, you're forced to consider it because even though this side is very hard to see at the level of classically, it's hard to see duality classically. I guess in the geometric picture, it should be something very fundamental, and then it turns out you can at least define what this thing is at the level of functions.

**中文**  然后你期望，由几何 Langlands，Verdier 对偶与 Serre 对偶相匹配〔ASR: Serre duality on the automorphic side；按上一块与白板图，Serre 对偶在谱侧，此处疑为口误或误听，未改 en 原词〕，因为等价应该与等价相匹配。但他们表明，相反你必须把它稍微重整化。然后，基于几何 Langlands 的相容性猜想，这应该给你一个交换图。对。所以想法大概是这样：你被迫考虑它，因为即使这一侧在经典的层面非常难以看清——经典上很难看到对偶——我想在几何图景里它应该是某种非常基本的东西；而结果表明你至少可以在函数层面定义这个东西是什么。

## b044 · [t=01:02:00]–[t=01:03:17]

**ASR 原始（未校）**  And so I would still be interested in figuring out what role this plays. Yeah, so I'll stop there. Sorry for going over. I mentioned at some earlier point, currently there is no reason, just that I used a lot of other letters, and then L was the next one in the alphabet. In some sense, L is, with respect to the Peterson inner product, it's self-adjoint, although as an operator itself, it's not.

**English（轻校）**  And so I would still be interested in figuring out what role this plays. Yeah, so I'll stop there. Sorry for going over. I mentioned at some earlier point, currently there is no reason, just that I used a lot of other letters, and then L was the next one in the alphabet. In some sense, L is, with respect to the Petersson inner product, it's self-adjoint, although as an operator itself, it's not.

**中文**  所以我仍然有兴趣弄清楚它起什么作用。对，我就停在这里。抱歉超时了。我在前面某个时候提到过，目前没有什么理由，只是我用了很多别的字母，而 L 是字母表里的下一个。某种意义上，L 关于 Petersson 内积是自伴的，尽管作为算子本身它并不是。

## b045 · [t=01:03:17]–[t=01:03:34]

**ASR 原始（未校）**  It's not self-adjoint as an operator, but kind of formally it has that property. But yeah, I guess, yeah, there is probably some, there's like a question of what like the actual like function analytic adjoint is.

**English（轻校）**  It's not self-adjoint as an operator, but kind of formally it has that property. But yeah, I guess, yeah, there is probably some, there's like a question of what like the actual like function analytic adjoint is.

**中文**  作为算子它并不是自伴的，但形式上它具有那个性质。不过，对，我猜，大概有某种——有一个问题：真正的函数论意义上的伴随是什么。

