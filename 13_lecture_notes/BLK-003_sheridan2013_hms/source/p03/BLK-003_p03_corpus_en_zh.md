# Nick Sheridan, IAS 2013, Lectures on Homological Mirror Symmetry · 第 3 讲（3/11）— 英中对照

英文＝转写纠错稿，中文＝对照本专栏 HMS 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。
本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。


## §1 开场：闭弦不变量与 operad

**[00:00:16–00:02:08]** §1 开场：闭弦不变量与 operad · 引子

> So today I'm going to talk about still these closed string invariants and operads. Okay, so last time we set up Gromov-Witten invariants. So we had one of these symplectic manifolds and given a choice of almost complex structure J, we defined moduli spaces of pseudo-holomorphic curves in homology class beta with K marked points on them, genus G. There was an evaluation map at those K marked points into the Kth product of M and there was also a map S down to M bar GK which remembers

那么今天我要讲的仍然是这些闭弦不变量和 operads。好，那么上次我们建立了 Gromov–Witten 不变量。我们有一个这样的辛流形，并且在给定一个殆复结构 J 的选择之后，我们定义了同调类 beta 中、带有 K 个标记点、亏格为 G 的伪全纯曲线的模空间。有一个在这些 K 个标记点处的取值映射，映入 M 的 K 次乘积；还有一个映射 S 到 M bar GK，它记住了

**[00:02:08–00:03:47]** §1 开场：闭弦不变量与 operad · 引子

> what the complex structure on our genus G Riemann surface was. Forgets about the map. Given these, so this is a moduli space of maps from a Riemann surface into M. This one here forgets the map. It only remembers, this is M bar GK is complex. So genus G Riemann surfaces, so this is a genus G surface together with a complex structure and K marked points up to equivalence. Sorry, the what? Yes. Yeah, exactly. And we use these spaces of maps into M to define Gromov-Witten invariants.

就是我们亏格 G 的 Riemann 曲面上的复结构是什么。它忘掉映射。给定这些——那么这是一个从 Riemann 曲面到 M 的映射的模空间。这里的这一位忘掉映射。它只记住——这是 M bar GK，是复的。那么亏格 G 的 Riemann 曲面，也就是一个亏格 G 的曲面连同复结构和 K 个标记点，模去等价。抱歉，什么？是的。对，正是这样。然后我们用这些映入 M 的映射空间来定义 Gromov–Witten 不变量。


## §2 Gromov-Witten 不变量的上同调定义

**[00:03:48–00:06:04]** §2 Gromov-Witten 不变量的上同调定义 · 正文

> which are maps from cohomology of m bar g k tensor k copies of the cohomology of our manifold with coefficients yes sorry k copies the cohomology of our manifold with coefficients in this Novikov ring which was designed to take into account the energies of our holomorphic curves into this Novikov ring. So these were morally defined by integrating over this moduli space. Pullback of the class psi, coming from here, together with the pullback by the evaluation map of our cohomology classes on M. And we should think about these if...

它们是从 m bar g k 的上同调张量上 k 份我们这个流形的上同调——是的，抱歉，是 k 份我们这个流形的上同调——到 Novikov 环的映射，系数在这个 Novikov 环中，这个环是为了把我们的全纯曲线的能量考虑进去而设计的，进入这个 Novikov 环。所以这些在直观意义上是通过在这个模空间上积分来定义的。来自这里的类 psi 的拉回，连同我们 M 上的上同调类沿取值映射的拉回。而我们应该思考这些，如果……

**[00:06:06–00:08:13]** §2 Gromov-Witten 不变量的上同调定义 · 正文

> Psi is Poincaré dual to some class capital S, so this is some cycle in m bar g k, and these alpha i Poincaré dual to cycles c i, then i g k of this Gromov-Witten invariant should be thought of the number of J-holomorphic curves mapping into M, sending the K-marked points onto these cycles C, I, and with domain constrained to line S. Okay? So, right, is it, so is that clear? So this, in words, is

Psi 是某个类大写 S 的 Poincaré 对偶，所以这是 m bar g k 中的某个闭链；而这些 alpha i 是闭链 c i 的 Poincaré 对偶，那么这个 Gromov–Witten 不变量的 i g k 就应该被看成是把 K 个标记点送到这些闭链 C, I 上的、映入 M 的 J-全纯曲线的数目，并且定义域被约束为落在 S 中。好吗？那么，对吧，是不是，那么这样清楚吗？那么这个，用话说，就是

**[00:08:14–00:08:42]** §2 Gromov-Witten 不变量的上同调定义 · 正文

> sort of the Poincaré dual picture to this idea of pulling things back to the moduli space and integrating them. If you work with cycles and instead of wedging you have intersection, then you're looking at J-holomorphic curves, I should say with K-marked points, and you restrict each of those K-marked points, Z1 through ZK, to lie on the cycle.

可以说是把东西拉回到模空间再积分这个想法的 Poincaré 对偶图景。如果你用闭链来做，那么不是楔积，而是交，于是你看到的是 J-全纯曲线——我应该说带有 K 个标记点——并且你限制这 K 个标记点中的每一个，Z1 到 ZK，落在闭链上。

**[00:08:42–00:10:41]** §2 Gromov-Witten 不变量的上同调定义 · 正文

> the cycles C1 through CK, and then you have an additional restriction that the domain, the complex structure and arrangement of K-marked points on sigma G, has to lie in this cycle S, which is a cycle in M-bar GK. So these maps, IGK, are compatible with the recursive structure of the Deligne-Mumford compactification of MGK which is to say if you have for example a map like let's give them both genus you have a map MG1 K1 plus 1 MG2 K2 plus 1 into M bar

也就是闭链 C1 到 CK，然后你还有一个额外的限制：定义域，也就是 sigma G 上的复结构和 K 个标记点的配置，必须落在这个闭链 S 中，而 S 是 M-bar GK 中的一个闭链。所以这些映射 IGK 与 MGK 的 Deligne–Mumford 紧化的递归结构相容，也就是说，举例来说，如果你有一个映射，比如——让我们给它们两个都赋予亏格——你有一个映射 MG1 K1 加 1 MG2 K2 加 1 到 M bar


## §3 模空间的递归结构与粘合映射

**[00:10:41–00:12:26]** §3 模空间的递归结构与粘合映射 · 正文

> G1 plus G2, K1 plus K2, just K1 plus K2. So these induce maps between the cohomologies of these spaces and these maps are compatible with that. There's also the map which takes two marked points and identifies them. So this is a map from... M-bar G, K plus 2, to M-bar G plus 1, K, and similarly these maps should be compatible with these. These two marked points got glued together. K1 plus 1, K2 plus 1, and then you lose these two guys. Okay, no problem. Sorry. There are four.

G1 加 G2，K1 加 K2，只是 K1 加 K2。所以这些在这些空间的上同调之间诱导出映射，并且这些映射与那个相容。还有一个把两个标记点取出来并把它们等同起来的映射。所以这是一个从……M-bar G, K 加 2 到 M-bar G 加 1, K 的映射，类似地，这些映射应该与这些相容。这两个标记点被粘在了一起。K1 加 1，K2 加 1，然后你就失去了这两个家伙。好，没问题。抱歉。有四个。

**[00:12:27–00:13:28]** §3 模空间的递归结构与粘合映射 · 正文

> Well, this is not a marked point on our moduli space. This is a node in our nodal Riemann curve. Yes, that's the point where these two guys are connected now. Yes. In both pictures, you have two marked points, and they turn into a node, and they're not marked points anymore.

嗯，这不是我们模空间上的一个标记点。这是我们带结点的 Riemann 曲线中的一个结点。是的，那就是这两个家伙现在连接起来的点。是的。在两幅图里，你都有两个标记点，它们变成一个结点，而它们不再是标记点了。

**[00:13:32–00:14:30]** §3 模空间的递归结构与粘合映射 · 正文

> these conditions I called okay the rest of the talk is going to be about restricting to genus zero where things are simpler and then I'm going to write them out explicitly what more explicitly you want me to write up I mean okay so let's call this one okay like this so so there's a map F star

这些条件我称之为……好。讲座剩下的部分将围绕限制到亏格为零展开，那里事情更简单，然后我要把它们明确写出来——你希望我写得更明确到什么程度，我是说……好，那么我们就叫这个……好，像这样，那么，那么有一个映射 F star


## §4 亏格零限制与 I~ 运算的引入

**[00:15:00–00:18:39]** §4 亏格零限制与 I~ 运算的引入 · 正文

> like this, just defined from this map here, pulled back by that map, and we require that, this is going to turn a little bit ugly, sorry, actually, I think it's really going to be more transparent what the formula means if I do it in the genus zero case in the formulation I'm going to do later, so let me do that immediately. This one requires choosing a basis for your space to write it out correctly. So let me instead say, so restricting to G equals zero and using Poincaré duality to turn one of the K marked points into an output, we define, so let's call these I tilde. Yes, sorry.

像这样，就是由这里的这个映射定义的，被那个映射拉回，并且我们要求……这会变得有点难看，抱歉，其实我觉得，如果我用后面要采用的表述在亏格为零的情形下来做，这个公式的含义会清楚得多，所以我马上就来这么做。这个需要为你的空间选一组基才能正确写出来。那么我改说，限制到 G 等于零，并用 Poincaré 对偶把 K 个标记点中的一个变成输出，我们定义，那么把这些叫做 I tilde。对，抱歉。

**[00:19:03–00:20:52]** §4 亏格零限制与 I~ 运算的引入 · 正文

> So, in these maps, I, G, K, we're Poincaré dualizing in the cohomology of this space. We're also Poincaré dualizing one of these copies and moving it to the other side. And in this formulation, this compatibility becomes easier to say what it means. So... explicitly yes okay I'm going to write out the relationship between I tilde and IGK so we define the Poincaré pairing of this map I tilde K to be the previous I zero K plus one of Poincaré dual

那么，在这些映射 I、G、K 中，我们是在这个空间的上同调中做 Poincaré 对偶。我们也在对其中一份拷贝做 Poincaré 对偶，并把它移到另一边。而在这种表述下，这个相容性条件的含义就更容易说清楚了。所以……明确地说，对，好，我要把 I tilde 和 IGK 之间的关系写出来，于是我们把映射 I tilde K 的 Poincaré 配对定义为先前那个 I zero K plus one 的 Poincaré 对偶……

**[00:20:53–00:22:18]** §4 亏格零限制与 I~ 运算的引入 · 正文

> cohomology class to this S and then this one goes back inside as an input okay possibly I should have just introduced these and forgot about higher genus from the start of this talk because these are the main things we're going to be talking about from now on these maps and you're asking this extra condition that your target space is so nice and moduli spaces are so nice that they actually generate all these cycles I. Well, if you had these cycles I or the motives I, you could write down these operations on cohomology anyway. And I guess you're saying that usually you would get these operations in cohomology and you want to have cycles underlying. But that's really just... Right.

上同调类到这个 S，然后这一份再作为输入回到里面。好，也许我一开始就该引入这些而忘掉更高亏格，因为从现在开始我们要讲的主要就是这些映射，而你要求的是这样一个额外条件：你的目标空间足够好，模空间也足够好，以至于它们确实生成了所有这些闭链 I。嗯，如果你有了这些闭链 I，或者说这些母题 I，你反正总能在上同调上写下这些运算。我想你的意思是，通常你会在上同调中得到这些运算，而你还希望底下有闭链作为支撑。但这其实只是……对。


## §5 I~ 运算的相容性公式

**[00:22:26–00:23:17]** §5 I~ 运算的相容性公式 · 正文

> Yeah, I mean, I guess I am writing it as, I mean, you know, writing this stuff as motivation and, I mean, but perhaps it was more confusing than motivating. Well, okay, so, sorry if this ended up being more confusing than it should have been. Yep, yep, the coarse moduli space. Yes, the underlying, the...

对，我是说，我想我是把它写成，我是说，你知道，把这些东西写成引子，我是说，但也许它更多是让人困惑而不是起到引子的作用。好吧，那么，如果结果比它本应有的更让人困惑，抱歉。对，对，粗模空间。对，底层的，那个……

**[00:23:17–00:25:27]** §5 I~ 运算的相容性公式 · 正文

> the easiest underlying logical space yes so the compatibility means so because I'm restricting to genus zero I don't have to say about this one just say what this one means so compatibility means I tilde so alright maybe I should write in more things here so you have alright let me finish writing

最简单的底层逻辑空间，对，那么相容性的意思是，那么因为我是限制到亏格为零，我不需要说这一条，只要说这一条是什么意思，所以相容性的意思是 I tilde，那么好吧，也许我应该在这里多写些东西，那么你有……好吧，让我把要写的写完

**[00:25:44–00:27:15]** §5 I~ 运算的相容性公式 · 正文

> So we have homology classes S1 and S2. These live in homology of m bar 0, k1 plus 1. S2 in the homology of m bar 0, k2 plus 1. So S2 is what we need to define one of the I tilde k2 operations. S1 is what we need to define an I tilde K1 operation. And now we have K1 plus K2 minus 1 cohomology classes in here. And in here we have the same, but I here, sorry, that should be I plus 1 up to alpha I plus K2. So we have these.

所以我们有同调类 S1 和 S2。它们位于 m bar 0, k1 plus 1 的同调中。S2 位于 m bar 0, k2 plus 1 的同调中。所以 S2 是我们定义其中一个 I tilde k2 运算所需的东西。S1 是我们定义 I tilde K1 运算所需的东西。现在这里有 K1 plus K2 minus 1 个上同调类。而在这里我们有同样的东西，但是这里的 I，抱歉，那应该是 I plus 1 一直到 alpha I plus K2。所以我们有这些。

**[00:27:17–00:28:01]** §5 I~ 运算的相容性公式 · 正文

> Yes, there's a comma here. So we have k1 plus k2 minus 1, total things here, and starting at some i, the middle k2 have been input inside this i tilde k2. So there's one of these equations for every i, and i tells you where to glue on your, where to make your node.

对，这里有一个逗号。所以我们一共有 k1 plus k2 minus 1 个东西，从某个 i 开始，中间的 k2 个已经作为输入放进这个 i tilde k2 里了。所以对每个 i 都有一个这样的方程，而 i 告诉你把节点粘在哪里、在哪里造节点。

**[00:28:01–00:29:21]** §5 I~ 运算的相容性公式 · 正文

> in that operation that I called F over there. So, say you've got some, so this would be K2, K2 marked points, and then one outgoing marked point, which is the one we Poincaré dualized up there. This is the one with K1 marked points, of which the i-th is the one that we're going to glue on here. Okay, so...

在那个我在那边称为 F 的运算里。那么，假设你有一些，那么这将是 K2，K2 个标记点，然后还有一个出射标记点，就是我们在上面做了 Poincaré 对偶的那个。这个是有 K1 个标记点的那个，其中第 i 个就是我们要在这里粘上去的那个。好，那么……

**[00:29:22–00:29:58]** §5 I~ 运算的相容性公式 · 正文

> So there is an equation like this for every I, where I tells you at which of these marked points on the guy with K1 marked points, you glue on this sphere with K2 marked points. So we now made this choice of one marked point on each Riemann surface, which is designated as the output for this operation I tilde.

所以对每个 I 都有这样一个方程，其中 I 告诉你，在有 K1 个标记点的这个家伙上的这些标记点中，你要把那个有 K2 个标记点的球面粘到哪一个上。所以我们现在已经在每个 Riemann 面上选好了一个标记点，它被指定为这个运算 I tilde 的输出。

**[00:30:02–00:31:00]** §5 I~ 运算的相容性公式 · 正文

> So that is, this is, it's going to turn into an operad type operation, but it's, well, really it should be the homology of this map between moduli spaces. Very unsymmetrical. Yes, yes, it's not symmetrical between S1 and S2. Yes, that's right. Does anyone need to ask questions? I feel like that's...

也就是说，这，这将变成一个 operad 型的运算，但它，嗯，实际上它应该是这些模空间之间这个映射的同调。非常不对称。对，对，它在 S1 和 S2 之间不对称。对，没错。有人需要提问吗？我感觉这……


## §6 相容性的几何理解与向 operad 过渡

**[00:31:01–00:31:40]** §6 相容性的几何理解与向 operad 过渡 · 正文

> I feel like I've confused people. The only thing is that you can formulate compatibility conditions like that in higher genus, but you'll also have to do this one. It'll just get a bit more combinatorially complicated. But there's no reason you have to do genus zero. It's just algebraically simpler to package the structure you get out.

我感觉我把大家弄糊涂了。唯一的一点是，你可以在更高亏格中表述那样的相容性条件，但你也还得处理这一个。它只是在组合上会变得更复杂一点。但没有理由说你非得做亏格零。只是把得到的那套结构打包起来，在代数上更简单。

**[00:31:59–00:33:19]** §6 相容性的几何理解与向 operad 过渡 · 正文

> okay so this it's supposed to be well I mean as we talked about last time it's you know there are many technical details that go into defining this but if everything works if you can honestly make sense of this picture then it's meant to be obvious and the reason is is basically that If you have some cycle S1 in the space of possible domains on this guy, some cycle S2 on the space of possible domains on this guy, you push forward to get some possible cycle domains on this guy, and counting these guys individually together with this Poincaré duality

好，那么这个，它本该是，嗯，我的意思是，就像我们上次讲的，你知道，定义这个要牵扯很多技术细节，但如果一切都奏效，如果你真能把这张图弄明白，那么它本该是显然的，理由基本上就是：如果你在这个家伙上的可能定义域空间里有一个闭链 S1，在这个家伙上的可能定义域空间里有一个闭链 S2，你向前推得到这个家伙上的一些可能的闭链定义域，然后把这些家伙逐个计数，再加上这个 Poincaré 对偶

**[00:33:19–00:34:05]** §6 相容性的几何理解与向 operad 过渡 · 正文

> that kind of means, you know, the Poincaré duality we're doing means, you know, we dualize this one, so it's equivalent to taking the moduli space of these two separately such that these two points coincide, which is the same as this moduli space. All right, well, okay, I guess I... Sorry if this has not been a illuminating way. I was trying to skate over this...

这差不多意味着，你知道，我们做的这个 Poincaré 对偶意味着，你知道，我们把这个对偶化，所以它等价于分别取这两者的模空间，使得这两个点重合，而这就和这个模空间是一样的。好吧，那么，好，我想我……如果这种讲法不够有启发性，抱歉。我是想把这个一带而过……

**[00:34:05–00:36:43]** §6 相容性的几何理解与向 operad 过渡 · 正文

> closed string stuff to give you an idea of what structures you get before we move on to the open string stuff. Sorry if it's not working very well. So this fits nicely into the algebraic framework of operads. So a non-unital, non-symmetric operad of vector spaces consists of a collection of vector spaces which we'll call P of M, all M greater than or equal to zero, together with composition maps which are maps O, circle I, from Pn, Pn to P,

闭弦那部分内容，是为了在我们转到开弦那部分之前，让你对会得到什么样的结构有个大概的概念。抱歉如果讲得不太好。那么这恰好可以放进 operad 的代数框架里。一个向量空间上的非单位、非对称 operad 由一族向量空间组成，我们把它记作 P of M，对所有 M 大于等于零，再加上复合映射，也就是映射 O, circle I，从 Pn, Pn 到 P，


## §7 非对称非幺 operad 的定义

**[00:36:43–00:41:03]** §7 非对称非幺 operad 的定义 · 定义

> M plus N minus 1. Sorry? Yes. So for I equals 1 up to M. Yes. Okay. I'm putting the conditions on these. Yeah. Okay. So you should think about these maps as somehow P of M sort of being a... a space of factories with M inputs and one output and OI as putting the output of the factory with N inputs into the i-th position, the i-th input of P of M and then this compatibility should be saying that this insertion operation is associative so this is

M 加 N 减 1。抱歉？对。所以对 I 等于 1 到 M。对。好。我在给这些加条件。对。好。那么你应该把这些映射想成某种 P of M，它大致是一个……一个有 M 个输入和一个输出的工厂的空间，而 OI 是把有 N 个输入的工厂的输出放进 P of M 的第 i 个位置、第 i 个输入，然后这个相容性应该是在说这个插入运算是结合的，所以这是

**[00:41:05–00:44:00]** §7 非对称非幺 operad 的定义 · 定义

> insertion in which position? i-th position and this must be insertion in the i plus a position so the okay okay okay you should think this one is so you should think of these Okay, so as Ralph said, there's, right, I was originally just going to draw a picture like this, but then since I tried to draw a picture there, I thought I should write this out more, but there's a series of these ones, yes, and this one, there are various cases, yes, but what the various versions of these compatibility conditions say is that

插入到哪个位置？第 i 个位置，而这必须是插入到第 i 加 a 个位置，所以，好，好，好，你应该认为这个是，所以你应该考虑这些，好，那么正如 Ralph 所说，有，对吧，我原本只想这样画个图，但后来既然我在那里试着画了个图，我想我应该把这个写得更详细一些，但有一系列的这些，对，还有这个，有各种情况，对，但这些相容性条件的各种版本所说的是

**[00:44:01–00:44:49]** §7 非对称非幺 operad 的定义 · 定义

> There's only one operation that looks like this. If you first insert P into N, then into M, then it's the same as if you first insert N into M, and then insert P somewhere in these inputs. Then there are no operations and no compatibility to check. Yeah, so I'm doing the simplest case where we don't have extra conditions about what...

看起来像这样的运算只有一个。如果你先把 P 插入 N，再插入 M，那么这跟你先将 N 插入 M、再把 P 插入到这些输入中的某个位置是一样的。那么没有运算，也没有需要检查的相容性。对，所以我做的是最简单的情形，其中我们没有关于……的额外条件

**[00:44:49–00:45:55]** §7 非对称非幺 operad 的定义 · 定义

> P of zero is and other compatibilities between these operations. This is the simplest. So you're inserting P of n into the i-th input of P of m. So I guess when we, for me at least, when we try to make the connection with geometry and with these maps that we've defined here.

P of zero 是，以及这些运算之间的其他相容性。这是最简单的。所以你正在把 P of n 插入到 P of m 的第 i 个输入中。所以我想当我们，至少对我来说，当我们试图与几何以及与我们在这里定义的那些映射建立联系时。

**[00:45:56–00:47:30]** §7 非对称非幺 operad 的定义 · 定义

> Yeah, it's easier to see, okay, you're only doing one gluing at a time. Yes, so the next... Oh, this one up here, yes, that should be a J-1. Yes, sorry. So, what are operads for?

对，这样更容易看，好，你一次只做一个粘合。对，那么下一个……哦，上面这个，对，那应该是 J-1。对，抱歉。那么，操作子（operad）是用来做什么的？

**[00:47:45–00:48:57]** §7 非对称非幺 operad 的定义 · 定义

> So an algebra, yeah, I guess it's I plus J, but it's I plus J. Yes, the, okay. So this one, yes, there are three possible diagrams. This one could come to the left, it could come to the right, and all of those three diagrams that you would get like this have to commute.

那么一个代数，对，我想是 I 加 J，但它是 I 加 J。对，那个，好。所以这个，对，有三种可能的图表。这个可以往左来，可以往右来，而像这样得到的这三种图表全都必须交换。

**[00:48:59–00:53:31]** §7 非对称非幺 operad 的定义 · 定义

> So you would also get a diagram that would look like this, like this. And this one also should be well-defined. No, you're not permuting the factors at all. They always stay in the same order. Yes, yes, you are. I mean, for... Right. The second diagram. So I was going to say what an algebra is and what an algebra over an operad is and give the example of associative algebras because I think that shows you what they're for. So what operads are for is therefore defining...

所以你也会得到一个看起来像这样、这样的图表。而这个也应该是良定义的。不，你根本没有置换因子。它们总是保持相同的顺序。是的，是的，你确实在。我是说，对于……对。第二个图表。所以我原本要讲什么是代数、什么是操作子上的代数，并给出结合代数的例子，因为我认为那能让你看出它们是用来做什么的。所以操作子的用途因此就是定义……


## §8 operad 上的代数：结合与 Lie 例子

**[00:53:31–00:54:44]** §8 operad 上的代数：结合与 Lie 例子 · 正文

> In the same way that you can define a module over a ring, you can define an algebra over an operad. So examples, so one example of an operad is the associative operad, which just has a one-dimensional vector space for every m, and these composition by i guys are all just identity maps.

就像你可以定义一个环上的模一样，你可以定义一个操作子上的代数。那么例子，操作子的一个例子是结合操作子，它对每个 m 都只有一个一维向量空间，而这些按 i 复合的家伙全都只是恒等映射。

**[00:54:46–00:56:50]** §8 operad 上的代数：结合与 Lie 例子 · 正文

> Sorry? No. Okay, but with the definition that I've given for non-unital, non-symmetric, exactly, it's non-symmetric, so it's, okay, this is correct. Yes, this is, this is what associative algebras are. So, so what this, so, you know, okay, all right, maybe, so maybe, Yeah, non-unital, non-sigma version, non-symmetric version, the associative operad. So what this is, I mean, what operads are for, I mean, what you should think of an operad as is as an algebraic structure. So there's also a version of the, you know, there's also an operad which does now really have to be symmetric.

抱歉？不。好，但按我给出的定义，是非单位的、非对称的，没错，它是非对称的，所以它是，好，这是正确的。对，这是，这就是结合代数。所以，所以这个，所以，你知道，好，好吧，也许，所以也许，对，非单位、非 sigma 版本、非对称版本，结合操作子。所以这是什么，我是说，操作子的用途，我是说，你应该把一个操作子看作一个代数结构。所以还有一个版本的，你知道，还有一个操作子现在确实必须是对称的。

**[00:56:50–00:57:32]** §8 operad 上的代数：结合与 Lie 例子 · 正文

> which is the Lie operad, and algebras over the Lie operad are the same thing as Lie algebras. So, all these... That's right, but if you want to define an algebraic structure, I mean, you know, for the, you know, what's a Lie algebra? It has this bracket, satisfies one relation, which is the Jacobi relation, and then there's...

也就是 Lie operad，而 Lie operad 上的代数与 Lie 代数是同一回事。那么，所有这些……没错，但是如果你想定义一个代数结构，我是说，你知道，对于那个，你知道，什么是 Lie 代数？它有这个括号，满足一个关系，也就是 Jacobi 关系，然后还有……

**[00:57:32–00:59:00]** §8 operad 上的代数：结合与 Lie 例子 · 正文

> You know, one could imagine, you know, because we're, I don't know what the definition is, sorry, I don't know, I mean, exactly what it, you know, I don't know if there's a notion of no theory in operad, but for example with, I mean, we're going to see, we're going to be seeing that the algebraic structures we get out of things like Gromov-Witten invariants, naturally have the structure of operads over algebras over you know various operads but I guess in all cases that we'll look at there'll be a few low order operations that you need to worry about for this one there are there are going to be higher order infinitely many higher order things

你知道，人们可以想象，你知道，因为我们……我不知道定义是什么，抱歉，我不知道，我是说，它到底……你知道，我不知道 operad 里是否有〔?〕这一概念，但比如说，我是说，我们将会看到，我们将会看到，我们从像 Gromov–Witten 不变量这样的东西中得到的代数结构，自然具有 operad 的结构——也就是你知道的各种 operad 上的代数的结构；不过我猜想，在我们将要考察的所有情形中，都会有一些低阶运算需要你操心，而对于这一个，会有，会有更高阶的，会有无穷多个更高阶的东西


## §9 为何需要 operad：高阶运算与自由代数

**[00:59:00–00:59:31]** §9 为何需要 operad：高阶运算与自由代数 · 正文

> still satisfying some compatibility, we'll be able to condense that down into a manageable amount of structure as well. But, I mean, when we get on to open string homological mirror symmetry, then the operad we'll be looking at, very crucially, you have to keep track of all the higher order operations, all these spaces, P of M, and their compatibilities. So it's not that you can just condense it down into something.

仍然满足某些相容性，我们就能够把它压缩成可掌控的一定量的结构。但是，我是说，当我们进入开弦同调镜像对称时，那么我们要考察的 operad，非常关键的是，你必须追踪所有高阶运算，所有这些空间，P of M，以及它们的相容性。所以并不是说你就能把它压缩成某个东西。

**[00:59:31–00:59:56]** §9 为何需要 operad：高阶运算与自由代数 · 正文

> finite. Sorry, you had a question? Okay, so, well, one has to...

有限。抱歉，你有个问题？好，那么，嗯，必须……

**[01:00:04–01:00:31]** §9 为何需要 operad：高阶运算与自由代数 · 正文

> that can't be what operates before because I mean this is one thing that you don't want to frame it like this but if you have this operad so say you have a type of algebra like the associative algebra you ask what's the structure but you say you have a multiplication and it satisfies one equation right and so this is that's all there is to it and he's basically saying that you have one multiplication that's the thing in P2 and it satisfies one equation you get that in P3 by taking P2 times P2 and one in two variables

那不可能是 operad 的用意，因为我是说，这是你不愿这样来表述的一件事；不过如果你有这个 operad，那么，比方说你有一类代数，像结合代数，你问结构是什么，但你说你有一个乘法，它满足一个方程，对吧，所以这就是全部了；他基本上是在说，你有一个乘法，那就是 P2 里的那个东西，它满足一个方程，你在 P3 里通过取 P2 乘 P2 得到它，以及一个关于两个变量的。

**[01:00:31–01:00:57]** §9 为何需要 operad：高阶运算与自由代数 · 正文

> Now, it could happen in any algebra that's sort of similar, you also only have one operation. These are the simple ones you were asking about, where basically you have just finitely many operations and finitely many equations. And here, it gets very complicated because you have infinitely many operations. They're parametrized by G and N from the M-G-N bar. Actually, they're parametrized by the whole homology or cohomology of these moduli. So each cohomology class will get one operation. So this is a lot of operations.

现在，在任何类似的代数里都可能会出现这种情况：你也只有一个运算。这些就是你之前问的那些简单情形，基本上你只有有限多个运算和有限多个方程。而这里就变得非常复杂，因为你有无穷多个运算。它们由 M-G-N bar 中的 G 和 N 来参数化。实际上，它们由这些模空间的整个同调或整个上同调来参数化。所以每个上同调类都会得到一个运算。所以这是很多运算。

**[01:00:57–01:01:20]** §9 为何需要 operad：高阶运算与自由代数 · 正文

> and how they fit together in all these operations and all the relations they satisfy. This is encoded in this operadic gadget. Okay, and then you can ask, well, do I have something, like, before I said you have a multiplication, so what's associated with algebra is something that has this multiplication, that has this operation. And here an algebra or an operad is saying, well, I have all these operations and I want to implement them on some object.

以及它们在所有这些运算中、在它们满足的所有关系中是怎样的拼接在一起的。这被编码在这个 operad 的小装置里。好，然后你可以问，那么，我有没有某个东西，就像之前我说你有一个乘法，所以与代数相关联的是某个具有这个乘法、具有这个运算的东西。而在这里，一个代数或一个 operad 是在说，嗯，我有所有这些运算，并且我想把它们实现在某个对象上。

**[01:01:20–01:01:48]** §9 为何需要 operad：高阶运算与自由代数 · 正文

> So that's why it's called an algebra of an operad. So you have all of these correlations, all these higher Gromov-Witten invariants, they give you one for each homology class, you'll get one of these operations, and they have to fit together according to the equations you wrote down there, the pullback equations. And it's really hard to keep track of all of these things, and then it becomes natural actually to have the operad around. The associative algebra, of course, you just write down the definition, you don't want to say...

所以这就是为什么它被称为 operad 的代数。那么你有所有这些关联，所有这些更高阶的 Gromov–Witten 不变量，它们对每个同调类给你一个，你会得到这些运算中的一个，而它们必须按照你在那里写下的方程——拉回方程——拼合在一起。而要追踪所有这些事情真的很难，于是实际上把 operad 留在手边就变得很自然了。结合代数，当然，你只要写下定义，你不会想说……

**[01:01:48–01:02:16]** §9 为何需要 operad：高阶运算与自由代数 · 正文

> It's a... Actually, you sometimes want to do that. If you want to say what the associates of the algebra have to do with the algebra, for instance, that's hard to say unless you use operads. But, in general, you can just write down the definition. But here you can write down the definition as well, but it's much more natural, actually, to go one step back and separate out what type of operations they have and what kind of equations these operations satisfy. Because that's independent of the target space then, right?

这是一个……其实，你有时候确实想那样做。如果你想说明这个代数的 associates〔?〕跟这个代数有什么关系，比如说，那很难讲清楚，除非你用 operad。不过一般说来，你直接把定义写下来就行。但这里你也可以把定义直接写下来，不过其实更自然的做法是退后一步，把代数有哪一类运算、以及这些运算满足什么样的方程分离开来。因为这样一来它就与目标空间无关了，对吧？

**[01:02:16–01:02:45]** §9 为何需要 operad：高阶运算与自由代数 · 正文

> That's the joke. This is independent of that. So these operations depend on the structure of moduli spaces. They don't depend on the n yet. And so if this algebra comes in when you put in n, then you get all these realizations. And so they'll have to satisfy all these equations to make this actually easier if you put in the specific n, but to know all the equations you just put in moduli spaces. I don't know if that helps. Okay, not after that. Maybe just a little time. Sorry. If you take the free algebra on n elements, that's pn for the algebra.

这就是那个笑话。这个与那个无关。所以这些运算依赖于模空间的结构。它们还不依赖于 n。所以如果这个代数是在你代入 n 的时候才出现的，那么你就得到所有这些实现。它们必须满足所有这些方程，这样如果你代入具体的 n，实际上会更容易，但要知道所有方程，你只需代入模空间。我不知道这是否有帮助。好，不是在那之后。也许只要一点时间。抱歉。如果你取 n 个元素上的自由代数，那就是这个代数的 pn。

**[01:02:45–01:03:47]** §9 为何需要 operad：高阶运算与自由代数 · 正文

> right so I guess I wanted to you know do explain why algebra is over this operad associative algebras I mean Ralph just explained it in words but so so so why is this

对，所以我想我本来想，你知道，解释一下为什么这个代数是在这个 operad 上的结合代数，我是说 Ralph 刚才用语言解释了一遍，但那么那么那么，为什么这是……

**[01:03:53–01:06:10]** §9 为何需要 operad：高阶运算与自由代数 · 正文

> we have this Phi 2 from P2 which is just K to Hom from V tensor 2 into V Phi 2 of the identity is the algebra product and we have Phi 2 of 1 so this is the same thing as this by our rule about this compatibility of these circle I operations with insertion of things inside operations and then this is the same as insertion in the second place just because you know we we defined the P of three to be one dimensional so the two

我们有这个从 P2 出发的 Phi 2，它就是 K 到 Hom，从 V tensor 2 到 V，Phi 2 在恒等元上的值就是代数乘法，我们还有 Phi 2 在 1 上的值，所以根据我们关于这些 circle I〔?〕运算与在运算内部插入东西的相容性的规则，这个东西与这个东西相同，然后这就等于插入到第二个位置，只是因为你知道我们我们把 P of three 定义成一维的，所以那两

**[01:06:10–01:07:29]** §9 为何需要 operad：高阶运算与自由代数 · 正文

> with all identity maps. So, insertion in the first place is the same as insertion in the second place is the same as just one. And then, of course, this is the same as, the same as, okay? So, that's what it means, you know, that's how you see that the structure of the operad tells you how all the higher, all the ways of composing your algebra operations are compatible.

连同所有的恒等映射。所以，插入到第一个位置和插入到第二个位置是一样的，也和只插入 1 是一样的。然后当然，这就等于，等于，好吧？所以，这就是它的意思，你知道，这样你就看出，operad 的结构告诉了你，所有更高层的、所有复合你的代数运算的方式是如何相容的。

**[01:07:29–01:08:05]** §9 为何需要 operad：高阶运算与自由代数 · 正文

> I mean, yes, what it's really saying, since it's one-dimensional in all variables, what it's saying is if you start with a string of M elements of your algebra and multiply them in whatever order you like, you always end up with the same answer. So, this is familiar for me. There's only one way of composing M things in an associative algebra.

我是说，对，它真正说的是，因为它在所有变量上都是一维的，它说的就是：如果你从你的代数中取一串 M 个元素，不管按什么顺序把它们乘起来，你最后总是得到同一个答案。所以，这个对我来说很熟悉。在一个结合代数里，复合 M 个东西只有一种方式。

**[01:08:05–01:08:47]** §9 为何需要 operad：高阶运算与自由代数 · 正文

> given their order. So you also have the Lie operad, which is less trivial, but maybe I should make sure I get to saying what relation this has to Gromov-Witten invariants. Sorry? No, well, I was saying I was going to do it. No, I'm not, because I'm worried I won't finish the...

给定它们的顺序。所以你还有 Lie operad，它没那么平凡，不过也许我应该确保我讲到这个与 Gromov–Witten 不变量有什么关系。抱歉？不，嗯，我是说我要做那件事。不，我不做了，因为我担心我讲不完……

**[01:08:47–01:10:31]** §9 为何需要 operad：高阶运算与自由代数 · 正文

> The interesting Ralph's left. But, I mean, well, there's certainly a kind of Peter May is a big exponent of them. I don't know if he invented them. Yes? Lambda zero coefficient? Yeah, we should work with lambda zero coefficients. Yeah. I mean, but it's, I mean, it's...

有趣的 Ralph 走了。不过，我是说，嗯，当然有一种……Peter May 是它们的一位大倡导者。我不知道是不是他发明的。是吗？lambda 0 系数？对，我们应该用 lambda 0 系数来做。对。我是说，不过它，我是说，它……

**[01:10:31–01:12:31]** §9 为何需要 operad：高阶运算与自由代数 · 正文

> It doesn't change drastically what it means to be. One can also define this operad over Q or whatever coefficient ring or field you want to define homology over. It would still have a definition like this. So we're going to do exactly what we had in the second definition of the, algebraic packaging of genus zero Gromov-Witten invariants, where we have this map taking two possibly nodal genus zero curves with K plus one marked points and L plus one marked points, one of which is distinguished as an output, together with a choice of I, and then we glue this guy on at that point I.

这不会从根本上改变它意味着什么。你也可以在 Q 上、或者在你想用来定义同调的任何系数环或域上定义这个 operad。它仍然会有像这样的定义。所以我们要做的正好就是我们在第二个定义里、也就是亏格零 Gromov–Witten 不变量的代数包装那个定义里所做的：我们有一个映射，取两条可能带节点的亏格零曲线，分别有 K+1 个标点和 L+1 个标点，其中有一个被指定为输出，再连同 I 的一个选取，然后我们把这一条在那个点 I 处粘上去。


## §10 亏格零 GW 不变量构成 operad 代数

**[01:12:31–01:15:32]** §10 亏格零 GW 不变量构成 operad 代数 · 定理

> and we get a new nodal genus zero curve in this guy here. Yeah, I think it's K plus L minus one. So we've lost this marked point. No, wait. Yes. Yeah, K plus L. Does that make sense? We've lost two marked points, which were the input I and the output marked point here, which got glued together to make a node. Okay. So, here we are so people can see. Okay. So finally, that original statement we had about genus zero, Gromov-Witten invariants giving us various algebraic maps on the cohomology of our manifold M can be said concisely as

然后我们在这里面得到一条新的带节点的亏格零曲线。对，我想是 K+L-1。所以我们失去了这个标点。不，等等。对。嗯，K+L。这说得通吗？我们失去了两个标点，就是输入 I 和这里的输出标点，它们被粘在一起形成一个节点。好。那么，我们就在这里，好让大家能看到。好。那么最后，我们之前关于亏格零 Gromov–Witten 不变量在我们流形 M 的上同调上给出各种代数映射的那个陈述，可以简洁地表述为

**[01:15:32–01:16:13]** §10 亏格零 GW 不变量构成 operad 代数 · 定理

> giving the structure of an algebra over the operad, which is the homology of the Deligne-Mumford compactification of genus zero Riemann surfaces with K plus one marked points, where these composition maps are defined like this, that go into the definition of the operad. So here's one corollary.

给出一个 operad 上的代数结构，这个 operad 就是带 K+1 个标点的亏格零 Riemann 面的 Deligne–Mumford 紧化的同调，其中这些复合映射就像这样定义，它们进入了 operad 的定义。那么这里有一个推论。

**[01:16:17–01:17:32]** §10 亏格零 GW 不变量构成 operad 代数 · 定理

> Note, there's a morphism of operads like this, from the associative operad that we defined above, which is just the ground field or ground ring in each degree, greater than or equal to two, and we just take this to send each of those guys into the point class in the homology of m bar zero k plus one.

注意，有一个像这样的 operad 态射，从我们上面定义过的结合 operad 出发，它在每个大于等于二的次数上就是基域或基环，我们只需让它把每一个这样的东西送到 m bar zero k plus one 的同调中的点类。

**[01:17:32–01:18:40]** §10 亏格零 GW 不变量构成 operad 代数 · 定理

> so of course this is just one-dimensional vector space so there's an obvious map like this so corollary from this structure of an algebra over this operad homology of m bar zero k plus one cohomology of m is equipped with the structure of an associative algebra and this is

所以当然这只是一维向量空间，所以有这样一个明显的映射，于是推论是：由这个 operad 上的代数结构，即 m bar zero k plus one 的同调，m 的上同调被赋予了结合代数的结构，而这就是

**[01:18:47–01:20:04]** §10 亏格零 GW 不变量构成 operad 代数 · 定理

> quantum cohomology algebra that we saw right at the end last time so you know this looks like it's a sort of some sort of easy consequence but this this statement that you know the statement that this quantum cohomology algebra is actually associative but the I mean we didn't prove that last time and it has geometric content so so the proof of associativity so this

我们上次最后看到的量子上同调代数。所以你知道，这看起来像是某种容易的推论，但是这个这个陈述，你知道，这个量子上同调代数实际上是结合的——但我是说，我们上次并没有证明它，而且它有几何内容，所以所以结合性的证明，那么这


## §11 量子上同调结合性的几何证明

**[01:20:14–01:21:35]** §11 量子上同调结合性的几何证明 · 正文

> So using this description of the quantum cohomology algebra that I gave last time as quantum cup product of alpha and beta is the cycle swept out by the third marked point on a holomorphic sphere when two of them are constrained to lie on cycles, Poincaré dual to alpha and beta. That means quantum cup product of alpha with beta, quantum cup product with gamma is The cycle swept out by this point down here, where these three points are constrained to lie on cycles, Poincaré dual to alpha, beta, and gamma. Whereas the other order we could do the quantum cup product, we're trying to prove associativity, would look like this. And, you know, these are different configurations to count.

那么，使用我上次给出的对量子上同调代数的这个描述：alpha 和 beta 的量子杯积是当其中两个标点被约束在 Poincaré 对偶于 alpha 和 beta 的闭链上时，全纯球面上第三个标点扫出的闭链。这意味着 alpha 与 beta 的量子杯积，再与 gamma 的量子杯积，是这里这个点扫出的闭链，其中这三个点被约束在 Poincaré 对偶于 alpha、beta 和 gamma 的闭链上。而另一种顺序，也就是我们为证明结合性可以做的量子杯积，会看起来像这样。而且，你知道，这些是要计数的不同构型。

**[01:21:35–01:22:31]** §11 量子上同调结合性的几何证明 · 正文

> So it's non-trivial that they end up being the same. And the reason is because M bar zero four is isomorphic to just CP1. And these two configurations correspond to two of the nodal curves in this CP1. So it's CP1 with three divisors on it. And what we're saying is...

所以它们最终相同是非平凡的。原因是因为 M bar zero four 同构于就是 CP1。而这两个构型对应于这个 CP1 中两条带节点的曲线。所以它是带有三个除子的 CP1。而我们说的是……

**[01:22:31–01:23:01]** §11 量子上同调结合性的几何证明 · 正文

> This part of the, this side of the equation corresponds to the Gromov-Witten invariant you get by looking at this nodal curve in m bar zero four, that point class. Whereas this one here corresponds to that point class. And they're homologous, so they define the same operation on quantum cohomology. Or even more explicitly,

方程的这部分，这一边对应的是 Gromov–Witten 不变量，你通过观察 $\overline{M}_{0,4}$ 中的这条节点曲线得到它，那个点类。而这里的这一项对应那个点类。它们同调，所以它们在量子上同调上定义了同一个运算。或者更明确地说，

**[01:23:13–01:23:52]** §11 量子上同调结合性的几何证明 · 正文

> you can define a moduli space which interpolates between them by choosing a path between these two points in m bar zero four and then looking at the moduli space of genus zero j-holomorphic curves that look like that where beta moves on this path connecting this marked point with this marked point so this is a this sweeps out some cycle

你可以定义一个在它们之间插值的模空间：在 $\overline{M}_{0,4}$ 中这两个点之间选一条路径，然后考虑看起来像那样的亏格零 $J$-全纯曲线的模空间，其中 $\beta$ 沿着连接这个标记点和这个标记点的这条路径移动，所以这——这会扫出某个闭链，

**[01:23:59–01:24:44]** §11 量子上同调结合性的几何证明 · 正文

> whose boundary is the difference between the two terms in the associativity equation. Okay? So, saying that genus zero Gromov-Witten invariants equip the cohomology with the structure of an algebra over this operad, you know, really has geometric content. It's expressing a bunch of things that are not obvious about moduli spaces.

它的边界是结合律方程中两个项之差。好吗？所以，说亏格零 Gromov–Witten 不变量让上同调具有了这个 operad（操作子）上的代数结构，你知道，这真的有几何内容。它在表达一堆关于模空间的不显而易见的事情。


## §12 补充结构定理与致谢

**[01:24:45–01:25:14]** §12 补充结构定理与致谢 · 题外

> We also have various theorems about exactly how much structure is contained in the statement that something is an algebra over this operad. It's actually equivalent to giving all the operations corresponding to fundamental classes of these guys. So that's some theorem about what the homology of Deligne-Mumford compactifications of genus zero Riemann surfaces look like.

我们也有一些定理，确切说明了“某个东西是这个操作子上的代数”这一陈述中究竟包含了多少结构。它实际上等价于给出与这些东西的基本类对应的所有运算。所以这是关于亏格零 Riemann 曲面的 Deligne–Mumford 紧化的同调长什么样的某个定理。

**[01:25:14–01:25:21]** §12 补充结构定理与致谢 · 题外

> but I guess I'm out of time and I should let people go to Ralph's after-hours conversation, so thank you.

但我想我时间到了，应该让大家去参加 Ralph 的课后对话了，谢谢。
