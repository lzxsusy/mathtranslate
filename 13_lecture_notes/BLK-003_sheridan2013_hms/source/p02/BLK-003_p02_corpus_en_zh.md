# Nick Sheridan, IAS 2013, Lectures on Homological Mirror Symmetry · 第 2 讲（2/11）— 英中对照

英文＝转写纠错稿，中文＝对照本专栏 HMS 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。
本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。


## §1 开场与课程安排

**[00:00:16–00:01:42]** §1 开场与课程安排 · 题外

> okay so thank you so today I'm going to start talking about what the closed string invariants are before we get on to the the open string invariants that are the main subject of the course but I'll probably spend at least well at least one and a half talks maybe two on on this so you know If I don't, when we finally meet them later, it will seem like we've put the cart before the horse, so it's best to do it now. Okay, so first let me tell you what structure we're going to try to see in the closed string invariants part of the structure. So Gerstenhaber algebra is a graded vector space together with, yes,

好，谢谢。那么今天我要先讲闭弦不变量是什么，在我们进入开弦不变量之前，而开弦不变量才是这门课的主要课题；不过我很可能至少要花——嗯，至少一个半讲座，也许两个——来讲这个。你们知道，如果我不这样做，等我们后面终于遇到它们时，看起来就会像是我们本末倒置了，所以最好现在就做。好，那么首先让我告诉你们，我们打算在闭弦不变量中看到什么样的结构，也就是这个结构的一部分。那么 Gerstenhaber 代数是一个分次向量空间，连同，对，


## §2 闭弦不变量的 Gerstenhaber 代数结构

**[00:01:42–00:02:35]** §2 闭弦不变量的 Gerstenhaber 代数结构 · 正文

> Well, actually, in some versions it will have different grading groups. Let me leave it just as graded. We'll have different ground fields. We'll see the ground field later in this talk, and we'll see why we're forced to use that ground field. So we'll have a graded associative algebra structure, which is supercommutative.

嗯，其实，在某些版本中它会有不同的分次群。我就把它当作只是分次的吧。我们会有不同的基域。我们这个讲座后面会看到这个基域，也会看到我们为什么被迫使用那个基域。所以我们会有一个分次的结合代数结构，它是超交换的。

**[00:02:35–00:04:27]** §2 闭弦不变量的 Gerstenhaber 代数结构 · 正文

> with respect to the grading. It's also going to have a super Lie algebra structure, so a Lie bracket, and actually for that, it turns out you need to shift the grading by one, and these are compatible in the sense that bracket with any element A is a derivation of the product, the algebra structure for NEA. Sorry? Here? It means the, so the usual anti-commutativity of Lie bracket is actually up to some Koszul type signs, similarly with the Jacobi identity. Yes. It's, there's like one sign difference, yes. Yeah. It's...

关于这个分次。它还会有超 Lie 代数结构，也就是一个 Lie 括号，而实际上为此结果你需要把分次平移 1，并且它们是相容的，意思是，与任意元素 A 的括号是乘积的导子，是代数结构的〔?〕。抱歉？这里？它的意思是，那么通常的 Lie 括号的反交换性实际上差一些 Koszul 型的符号，Jacobi 恒等式也类似。对。它是，好像有一个符号的差别，对。对。它是……

**[00:04:29–00:05:07]** §2 闭弦不变量的 Gerstenhaber 代数结构 · 正文

> No, you don't have a Z mod 7 gradient. There are, but basically, okay, the grading, as far as we'll be concerned, is Z or Z mod 2n, although other things come up in this context. Okay, so this is the algebraic structure that the part of the closed string invariants we will be looking at will have.

不，你没有 Z mod 7 分次。有的，但是基本上，好，就我们关心的而言，分次是 Z 或 Z mod 2n，尽管在这个语境中还会出现别的东西。好，所以这就是我们接下来要看的闭弦不变量那部分所具有的代数结构。

**[00:05:07–00:05:54]** §2 闭弦不变量的 Gerstenhaber 代数结构 · 正文

> So I just wanted to say that at the start so that, you know, if you're not so into looking at complicated moduli spaces of holomorphic curves, you know, you have faith that something interesting will come out at the end of it. But today we will probably only see the associative algebra part of this structure. Okay. Oh, and, yeah, so I put this here to advertise Tim Perutz's talk on Friday because...

所以我想一开始就说这些，这样，你们知道，如果你不太喜欢看复杂的全纯曲线模空间，你知道，你可以相信最后会出来有趣的东西。不过今天很可能我们只会看到这个结构中的结合代数部分。好。哦，还有，对，我把这个放这里是为了宣传 Tim Perutz 周五的讲座，因为……


## §3 闭弦 A 模型与 J-全纯曲线模空间

**[00:05:55–00:06:30]** §3 闭弦 A 模型与 J-全纯曲线模空间 · 正文

> So part of the subject matter of that talk will be our joint work about this process of getting the closed string A model out of the open string A model. So, you know, if you're interested you can go have a look at that. Okay, but now let me tell you what the closed string A model is. And I'm going to follow this really excellent set of lecture notes from Denis Auroux's graduate course on

所以那场讲座的部分内容会是我们关于从开弦 A 模型得到闭弦 A 模型这一过程的合作工作。所以，你们知道，如果感兴趣可以去看一看。好，但现在让我告诉你们闭弦 A 模型是什么。我要按照 Denis Auroux 的研究生课程的一套非常出色的讲义来讲，这门课是关于

**[00:06:30–00:07:22]** §3 闭弦 A 模型与 J-全纯曲线模空间 · 正文

> mirror symmetry, which are available on his website. Okay, so recall that A models had to do with symplectic invariance. So let M omega be a symplectic manifold. So this meant omega was a two-form closed non-degenerate. Let J be an almost complex structure on M.

镜像对称的，这些讲义可以在他的网站上找到。好，那么回忆一下，A 模型与辛不变性有关。所以设 M omega 是一个辛流形。所以这意味着 omega 是一个闭的、非退化的 2-形式。设 J 是 M 上的一个殆复结构。

**[00:07:32–00:08:19]** §3 闭弦 A 模型与 J-全纯曲线模空间 · 正文

> So the almost is because it's only a complex structure on the tangent bundle, it's not integrable, so we don't have local holomorphic coordinates. We say J is compatible with our symplectic form if when we combine them we get a Riemannian metric. And so to define our closed string A model, we're going to need to make a choice of such J, but space of such...

所以说“殆”是因为它只是切丛上的一个复结构，它不是可积的，所以我们没有局部的全纯坐标。我们说 J 与我们的辛形式相容，如果把它们结合起来我们得到一个 Riemann 度量。所以，为了定义我们的闭弦 A 模型，我们需要作这样一个 J 的选择，但是这样的 J 的空间……

**[00:08:21–00:10:25]** §3 闭弦 A 模型与 J-全纯曲线模空间 · 正文

> almost complex structures, is contractible. So somehow this choice doesn't matter very much. So of course this is very different from making a choice of integrable complex structure on our manifold. Somehow very flexible and doesn't really matter. Now let sigma G, the Riemann surface, genus G, J is the complex structure on our Riemann surface, and it's equipped with K-marked points, Z1 through ZK, to find the moduli space of such things, up to bi-holomorphism, preserving marked points, and it's a complex orbifold of dimension equal to, over complex numbers, 3G minus 3 plus K.

殆复结构，是可缩的。所以不知怎的，这个选择并不太重要。所以当然，这与在我们的流形上选取一个可积复结构非常不同。不知怎的非常灵活，而且实际上不太重要。现在令 sigma G，这个 Riemann 曲面，亏格 G，J 是我们 Riemann 曲面上的复结构，并且它带有 K 个标记点，Z1 到 ZK，来定义这种东西的模空间，模掉保持标记点的双全纯映射，它是一个复轨形（orbifold），维数在复数上等于 3G 减 3 加 K。

**[00:10:25–00:11:15]** §3 闭弦 A 模型与 J-全纯曲线模空间 · 正文

> orbifold because some of these curves have automorphisms. This has a nice compactification, the Deligne-Mumford compactification. So this is a compact, complex orbifold of the same dimension. And what this basically means is we include nodal Riemann surfaces. So for example, I might have some genus 2 curve with a bunch of marked points.

之所以是轨形，是因为其中一些曲线有自同构。它有一个很好的紧化，即 Deligne–Mumford 紧化。所以这是一个紧的、复的轨形，维数相同。而这基本上意味着我们把节点 Riemann 曲面也包括进来。所以例如，我可能有一个亏格 2 曲线，带有一堆标记点。


## §4 J-全纯曲线的模空间与 del bar 方程

**[00:11:15–00:12:32]** §4 J-全纯曲线的模空间与 del bar 方程 · 正文

> and then another sphere bubbling off and a node at this point here, something like that. Okay, so if we have a map from our Riemann surface into M, we call it J-holomorphic if its differential respects the complex structures. So for any homology class, I'm going to define the moduli space of J-holomorphic curves

然后另一个球面冒泡析出，在这个点这里有一个节点，诸如此类。好，那么如果我们有一个从 Riemann 曲面到 M 的映射，若其微分保持复结构，我们就称它为 J-全纯的。那么对任意同调类，我要定义 J-全纯曲线的模空间

**[00:12:39–00:14:38]** §4 J-全纯曲线的模空间与 del bar 方程 · 正文

> with this homology class, modulo, holomorphic re-parameterization of the domain. Okay, that's what this one means. Now, these moduli spaces come in finite dimensional families, so basically to see why that is, we set up our functional analytic framework for dealing with these guys. Let me look at some, well, I should start down here. Yes. Yes. Only in words. Tilde means holomorphic reparameterization of the domain. Okay? So maybe more explicitly I can say it here. We have two maps like this.

具有这个同调类，模掉定义域的全纯重参数化。好，这个符号就是这个意思。现在，这些模空间以有限维族的形式出现，所以基本上为了看清原因，我们建立处理这些对象的泛函分析框架。让我看看一些，嗯，我应该从这里开始。对。对。只用语言来说。波浪号表示定义域的全纯重参数化。好吗？所以也许我可以在这里更明确地说。我们有两个这样的映射。

**[00:14:39–00:15:35]** §4 J-全纯曲线的模空间与 del bar 方程 · 正文

> They are equivalent if there exists a bi-holomorphism like this, preserving all the marked points such that this commutes. So we're going to look at maps from sigma into M of Sobolev class L plus 1 comma P, together with a choice of complex structure on the domain of sigma, which is parameterized by this space here.

如果存在一个这样的双全纯映射，保持所有标记点，使得这个图交换，那么它们是等价的。所以我们要看从 sigma 到 M 的 Sobolev 类 L plus 1 comma P 的映射，连同 sigma 的定义域上一个复结构的选择，它由这里的这个空间参数化。

**[00:15:35–00:16:44]** §4 J-全纯曲线的模空间与 del bar 方程 · 正文

> and then we're going to look at the, sorry, it's a, it's a, it's a class of maps with a certain regularity. Okay, so it's, you look at smooth maps from sigma into m, you put a certain norm on that, the WLP norm, so it's the sum of all LP norms of L. derivatives up to order L plus 1 of the map, and then you take the Banach space completion. All I'm trying to explain is in what, you know, how we show that these moduli spaces come in finite dimensional families. And it has... Yes. Yes. That's right. I mean...

然后我们要看这个，抱歉，这是，这是，这是一类具有某种正则性的映射。好，所以是，你看从 sigma 到 m 的光滑映射，你在那上面放一个范数，WLP 范数，所以它是映射的直到 L plus 1 阶导数的所有 LP 范数之和，然后你取 Banach 空间完备化。我想解释的只是，以何种方式，你知道，我们如何证明这些模空间以有限维族的形式出现。而且它有……对。对。没错。我是说……

**[00:16:45–00:17:32]** §4 J-全纯曲线的模空间与 del bar 方程 · 正文

> Yeah, the components are somehow indexed by the homology classes. Ah, okay. Yeah, yeah. So maybe I should, yeah, you're right, I should just say that. You're right. So these moduli spaces are generically finite dimensional families, finite dimensional manifolds. Yes. Well, yeah, so we will, this is of course a...

对，各个分支不知怎的由同调类来索引。啊，好。对对。所以也许我应该，对，你说得对，我应该直接这么说。你说得对。所以这些模空间一般而言是有限维族，有限维流形。对。嗯，对，所以我们会，这当然是一个……

**[00:17:33–00:18:12]** §4 J-全纯曲线的模空间与 del bar 方程 · 正文

> Not strictly speaking true. This is a big technical aspect of the subject that we won't really touch on. I mean, for generic choice of J in the space, the big infinite dimensional space of all almost complex structures compatible with the symplectic form in this sense, for generic such J, this holds. This space is a finite dimensional manifold. Yeah, okay.

严格来说并不成立。这是这个学科的一个很大的技术层面，我们不会真正涉及。我是说，对于空间中的 J 的一般选择，即在这种意义下与辛形式相容的所有殆复结构构成的那个巨大的无限维空间，对于这样的 J 的一般选择，这成立。这个空间是一个有限维流形。对，好。

**[00:18:13–00:19:13]** §4 J-全纯曲线的模空间与 del bar 方程 · 正文

> Okay, orbifold, yes. Someone? Okay. Right, right, yeah. Okay, so. Yes. Yeah, there are, so. Yeah, let's just say there are serious technical issues in making this hold in general. But for the purposes of what we're talking about, the kinds of manifolds we're talking about, one can do it.

好，轨形，对。有人吗？好。对，对，是的。好，那么。是的。对，有，那么。对，我们这么说吧，要让这一点普遍成立存在严重的技术问题。但就我们这里谈论的目的而言，就我们谈论的这类流形而言，是可以做到的。

**[00:19:13–00:20:24]** §4 J-全纯曲线的模空间与 del bar 方程 · 正文

> without serious, I mean, okay, well not in all genus, yeah. There are serious technical issues, but let's ignore them for the purposes. Yeah, that's, yes, that's my understanding too. One can define it like that. So, yeah, there are easier definitions of these moduli spaces in algebraic geometry world. The reason I'm...

不是没有严重的，我是说，好，嗯，至少在并非所有亏格下，对。有严重的技术问题，但为了现在的目的我们先忽略它们。对，那是，是的，那也是我的理解。可以那样来定义它。所以，对，在代数几何的世界里，这些模空间有更容易的定义。我之所以……

**[00:20:24–00:21:23]** §4 J-全纯曲线的模空间与 del bar 方程 · 正文

> Framing it like this is that later on we want to talk about the Fukaya category, which does not have an algebro-geometric construction along those lines, and we want to relate that to these kinds of invariants, which requires us to be using the same kind of setup. Okay, so we have this space of maps from sigma into our manifold, together with some bundle over it.

这样来表述，是因为之后我们想谈 Fukaya 范畴，而它并没有沿那种思路的代数几何构造，我们想把它与这类不变量联系起来，这就要求我们使用同一种设置。好，于是我们有从 sigma 到我们流形的映射组成的这个空间，以及它上面的某个丛。

**[00:21:23–00:22:07]** §4 J-全纯曲线的模空间与 del bar 方程 · 正文

> which is the bundle of one forms on sigma with values in the pullback of the tangent bundle and there is a section of this bundle called del bar J where del bar J at U equals a factor of a half, okay? So you can check this lies in this bundle up here.

这个丛就是 sigma 上取值于切丛拉回的 1-形式丛，而且这个丛有一个截面叫做 del bar J，其中 del bar J 在 U 处的值等于一个二分之一因子，好吗？所以你可以验证它确实落在上面这个丛里。

**[00:22:14–00:22:55]** §4 J-全纯曲线的模空间与 del bar 方程 · 正文

> and when this section vanishes is exactly when this map is J-holomorphic in the sense I defined up there. Yep. Right, so that is, so in our Delbar equation we have this little j appearing and that little j is parametrized by points in here. MGK parametrizes complex structures on our genus G Riemann surface with K marked points.

而这个截面消失，恰好就是该映射在上面我定义的意义下是 J-全纯的时候。对。好，那么，就是，在我们的 Delbar 方程中出现了这个小小的 j，这个小 j 由此处的点来参数化。MGK 参数化我们的带 K 个标记点的亏格 G Riemann 曲面上的复结构。


## §5 线性化、Fredholm 指标与横截性

**[00:23:02–00:24:01]** §5 线性化、Fredholm 指标与横截性 · 正文

> So, this is an extremely rapid introduction to a very large subject, which we're going to skate over. The linearization of this section up here is Fredholm, which means it has closed image and finite dimensional kernel and cokernel, and its index is the dimension of the kernel minus the dimension of the cokernel.

所以，这是对一个非常庞大的主题的极快速介绍，我们只是要草草掠过。上面这个截面的线性化是 Fredholm 的，意思是它有闭的像以及有限维的核与余核，它的指标等于核的维数减去余核的维数。

**[00:24:02–00:26:14]** §5 线性化、Fredholm 指标与横截性 · 正文

> can be computed topologically, so we'll call it 2D, and it's equal to twice the first Chern class of M, of the tangent bundle of M, evaluated on beta, plus these two terms. As it turns out, M is the manifold that, oh, N, N, the real dimension of our manifold is 2N. Okay, so if this section del bar J, is transverse to the zero section, which, as we were discussing, can sometimes be ensured for generic J. And, of course, sometimes this cannot be ensured, and this is a subject that Helmut is a world expert on, how to deal with that. So if this is not true, sorry, if this is true, then the vanishing locus of this section

可以拓扑地计算出来，所以我们把它记作 2D，它等于 M 的第一 Chern 类，也就是 M 的切丛的第一 Chern 类，在 beta 上的取值，再加上这两项。结果我们发现，M 是这样的流形，哦，N，N，我们流形的实维数是 2N。好，那么如果这个截面 del bar J 与零截面横截，正如我们刚才讨论的，对一般的 J 有时可以保证这一点。当然，有时这无法保证，而如何处理这种情况，正是 Helmut 作为世界专家的领域。所以如果这不成立，抱歉，如果这成立，那么这个截面的零点集

**[00:26:17–00:26:55]** §5 线性化、Fredholm 指标与横截性 · 正文

> So if it's transverse, that means this cokernel should be trivial and the index of our operator is just equal to the dimension of the kernel, which is locally the tangent space to the vanishing locus of this section. So in generic situations we get this manifold of dimension equal to 2D, this index here. Yes, this is exactly the definition. Yes, sorry.

所以如果它是横截的，那就意味着这个余核应该是平凡的，而我们这个算子的指标就恰好等于核的维数，而核在局部正是这个截面零点集的切空间。所以在一般情形下，我们得到这个维数等于 2D 的流形，也就是这里的这个指标。对，这正是定义。对，抱歉。


## §6 模空间紧性、J 的独立性与技术讨论

**[00:27:06–00:28:22]** §6 模空间紧性、J 的独立性与技术讨论 · 正文

> So, we would like to use these manifolds, orbifolds, to define invariants of our symplectic manifold. So, for example, if it's zero-dimensional, we can count the number of points it has. Yes, assuming it's compact. So, to do this, we need the moduli space to be compact.

那么，我们想用这些流形、轨形来定义我们辛流形的不变量。所以，比如说，如果它是零维的，我们就可以数它上面点的个数。对，前提是它紧。所以，要做到这一点，我们需要模空间是紧的。

**[00:28:27–00:30:35]** §6 模空间紧性、J 的独立性与技术讨论 · 正文

> okay this is for two reasons actually so the count is finite two so it's independent of J which we chose as an auxiliary choice to define these moduli spaces so so if we have two different almost complex structures then to compare this count of points in two moduli spaces for different almost complex structures we can look at a one parameter family and this might look So over here with J0 we have a bunch of J holomorphic curves with respect to J0. Over here we have another bunch and then we have some one-dimensional family that looks like this. And so the signed count of J0 holomorphic curves should be the same as the signed count of J1 holomorphic curves.

好，这其实是出于两个原因：一是这个计数是有限的，二是它不依赖于 J，而 J 只是我们为了定义这些模空间而作的一个辅助选择。所以，如果我们有两个不同的殆复结构，那么要比较不同殆复结构下这两个模空间中点的计数，我们可以看一个单参数族，它可能看起来像这样。所以在这边，对于 J0，我们有一堆 J 全纯曲线，是关于 J0 的全纯曲线。在这边，我们有另一堆，然后我们有某个一维的族，看起来像这样。于是，J0 全纯曲线的带符号计数应该等于 J1 全纯曲线的带符号计数。

**[00:30:35–00:31:15]** §6 模空间紧性、J 的独立性与技术讨论 · 正文

> unless we had something like this. So that's clearly not going to give rise to the same count on both sides. So we need some argument why this moduli space we're defining here is compact for both of these reasons. Well, we use the symplectic structure in our choice of which almost complex structures to look at, crucially.

除非我们有像这样的情况。那么，这显然不会在两边给出相同的计数。所以我们需要某种论证，说明我们在这里定义的模空间是紧的，正是为了这两个原因。嗯，关键的是，我们在选择要看哪些殆复结构时用到了辛结构。

**[00:31:19–00:32:04]** §6 模空间紧性、J 的独立性与技术讨论 · 正文

> Yeah, that's true. So yeah, we could, I guess we could define this without this condition. That would be completely fine. But yeah, when we try to prove this, we will not be able to prove any form of compactness if we don't have such a restriction on J. Right, so one has to choose this path generically as well.

对，确实如此。所以，嗯，我想我们可以不加上这个条件来定义这个。那完全没问题。但是，对，当我们试图证明这个的时候，如果对 J 没有这样的限制，我们就无法证明任何形式的紧性。对，所以这条路径也必须一般地选取。

**[00:32:04–00:33:22]** §6 模空间紧性、J 的独立性与技术讨论 · 正文

> Up to the same qualifications we had over there. No, not necessarily, no. But, yeah, I mean, but in situations where it works, you need to choose the path generically in the space of... Okay, that's an open set. Right. Yeah, so, I guess I'm hoping not to...

在上次那里我们所加的那些限制之下。不，不一定，不。但是，对，我的意思是，在它行得通的情形里，你需要在……的空间中一般地选取这条路径。好，那是一个开集。对。对，所以，我想我希望不要……

**[00:33:53–00:34:55]** §6 模空间紧性、J 的独立性与技术讨论 · 正文

> any favor of data connected and then you just have to abstract that dimension you have to be able to go beyond this dimension it's a larger class of objects I think I'm coming to that ah, no problem it's really non-transverse but if you have a local notion of a dimension you can argue that that dimension can't get too large I can make a finite dimension of that so you can present it as a zero set of finite dimensions and finite dimensions you need

〔?〕数据的任何〔?〕连通，然后你就得把那个维数抽象出来，你必须能够超出这个维数，那是一个更大的对象类，我想我正说到那儿，啊，没问题，它确实不横截，但如果你有一个局部的维数概念，你就可以论证那个维数不会变得太大，我可以把它做成有限维的，这样你就可以把它表示成一个有限维的零点集，而你需要有限维。

**[00:34:59–00:36:47]** §6 模空间紧性、J 的独立性与技术讨论 · 正文

> But maybe for the purposes of this class, you know, we want to skate over this stuff. But this class, these lectures, whatever. Okay. Right. Okay, so maybe we'll keep going with Gromov compactness. So if we've got a J-holomorphic curve, define its energy to be its symplectic area, which is also equal to the integral of the pullback of the symplectic form over this curve.

但也许就这门课的目的来说，你知道，我们想把这些东西一带而过。不过这门课、这些讲座，随便吧。好。对。好，那么我们也许继续讲 Gromov 紧性。所以，如果我们有一条 J 全纯曲线，把它的能量定义为它的辛面积，这也等于辛形式的拉回在这条曲线上的积分。


## §7 能量与 Gromov 紧性

**[00:37:00–00:38:43]** §7 能量与 Gromov 紧性 · 正文

> by our J-holomorphic equation that by definition when we evaluate this pullback of the symplectic form on a tangent vector together with its rotation by the oh okay so maybe I originally had it this way around I guess okay the all I'm all I'm saying is that this uh the the J-holomorphic condition on our on our map means that when we pull the symplectic form back, it's something positive. So this energy is always greater than or equal to zero with equality if and only if the tangent, this du of v, vanishes for all, you know, over the whole of sigma, so this map u is constant. Okay? Gromov's compactness theorem says...

根据我们的 J 全纯方程，按定义，当我们把这个辛形式的拉回作用在一个切向量以及它与它的旋转〔?〕上——啊，好，所以也许我原本把它理解反了，我想，好，我所说的全部就是，这个，嗯，对我们的映射的这个 J 全纯条件意味着，当我们把辛形式拉回时，它是某种正的东西。所以这个能量总是大于等于零，取等号当且仅当切向量，这个 du 的 v，对所有〔?〕都消失，你知道，在整个 sigma 上，所以这个映射 u 是常值的。好吗？Gromov 紧性定理说的是……

**[00:38:54–00:40:25]** §7 能量与 Gromov 紧性 · 正文

> We have some sequence of J-holomorphic curves. Let's just say genus zero. No, no, sigma i also can vary. I mean, sure, let's think of sigma i as always having the same genus, but the complex structure on sigma i could also be changing in this family. So what these stable maps look like, very similar to what's in the Deligne-Mumford compactification.

我们有一列 J-全纯曲线。就假设是亏格零吧。不，不，sigma i 也可以变化。我是说，当然，我们可以认为 sigma i 始终有相同的亏格，但 sigma i 上的复结构在这个族中也可以发生变化。所以这些稳定映射长什么样，和 Deligne–Mumford 紧化里的东西非常相似。

**[00:40:25–00:41:42]** §7 能量与 Gromov 紧性 · 正文

> we have a bunch of J-holomorphic spheres so I said genus 0 to keep things simple J-holomorphic spheres together with nodes connecting them and then your marked points that were part of your definition of your moduli space get carried along as well but note you can have components of this thing that Don't have any marked points on them. They're not stable in the usual sense of the word for the Deligne-Mumford compactification. I guess this is... Alright, now it's not a linear tree. Yes. Oh my goodness, yes, that is... Okay. Yeah, that's a very important... Okay. This is a sequence of J-holomorphic maps with bounded energy. Then there's a subsequence that converges in this sense.

我们有一堆 J-全纯球面，所以我说亏格 0 来把问题简化，这些 J-全纯球面连同连接它们的节点，然后你那作为模空间定义一部分的标记点也一起被带着走，但注意这个对象可以有没有任何标记点的分支。它们在 Deligne–Mumford 紧化的通常意义下不是稳定的。我猜这是……好，现在它不是一棵线性的树。对。哦我的天，对，那是……好。对，那是一个非常重要的……好。这是一列能量有界的 J-全纯映射。那么存在一个子列在这种意义下收敛。

**[00:41:50–00:44:11]** §7 能量与 Gromov 紧性 · 正文

> No, it's... Yeah, it's... What's the... What's the definition of the... So here's an example. You can think about... Think about this example of... this is a quadric so this for epsilon not equal to zero this is just a CP1 sitting inside CP2 holomorphically and in in the limit as epsilon goes to zero this thing converges to some two copies of CP1 with a node connecting them so I mean you can also in a toric picture it looks like this so if you tried to so what you know

不，这是……对，这是……什么是……什么是……的定义……那么这里有个例子。你可以想一想……想想这个例子……这是一个二次曲面，所以这个，当 epsilon 不等于零时，这不过是一个全纯地坐在 CP2 里的 CP1，而在极限 epsilon 趋于零时，这个东西收敛到两个 CP1 的拷贝，中间由一个节点连接，所以在环面图像里它看起来是这样的，所以如果你试着……那么你知道……

**[00:44:11–00:44:41]** §7 能量与 Gromov 紧性 · 正文

> What Helmut was saying is if you remove this point, I guess, and look at map from C, so CP1 minus with that point punctured, then on some compact subsets including the origin, it's just going to converge to this guy here with this point punctured. And then you need to sort of zoom in and look at...

Helmut 说的是，如果你把这一点去掉，我猜，然后看从 C 出发的映射，也就是 CP1 去掉那个被刺穿的点，那么在包含原点的某些紧子集上，它就会收敛到这里这个对象，把这个点刺穿。然后你需要稍微放大来看……

**[00:44:41–00:46:15]** §7 能量与 Gromov 紧性 · 正文

> where this bubble came from by puncturing that point and show that things meet up like this. But basically, think of this as the prototypical example of that kind of Gromov convergence. Yes, yes, yes. Now we define the Gromov compactification. So it's somewhat related to the Deligne-Mumford compactification. Okay, so now we...

看看这个泡泡是通过刺穿那个点从哪里来的，并证明它们像这样接起来。但基本上，把这看作那种 Gromov 收敛的典型例子。对，对，对。现在我们定义 Gromov 紧化。所以它和 Deligne–Mumford 紧化有些关系。好，那么现在我们……


## §8 Gromov 紧化与 Gromov-Witten 不变量

**[00:46:15–00:47:04]** §8 Gromov 紧化与 Gromov-Witten 不变量 · 正文

> define a new space which includes all these things that we saw as limits in the sense of Gromov compactness, guys from our original moduli space. And now you hope, maybe I should say, that this thing is a compact, complex orbifold. So we've seen this compactness, that's this result.

定义一个新的空间，它包含所有这些我们在 Gromov 紧致性意义下看到的极限，来自我们原来模空间的东西。现在你希望，也许我该说，这个东西是一个紧的复 orbifold。所以我们已经看到这个紧致性，就是这个结果。

**[00:47:04–00:49:30]** §8 Gromov 紧化与 Gromov-Witten 不变量 · 正文

> and then you know of course there's a there's a mess showing you know you really do have nice neighborhoods of points like this in your moduli space but morally that's what you should think of this thing as as looking like you know you know honestly it's not always true yeah but you know okay so yeah yeah you're absolutely right this is not uh That's too much to ask for, really. Let's just say compact real orbifold. Sorry? No, no. That's not true. Sorry? Yes. It is oriented. So it's got evaluation maps. So our curves came with these K marked points sitting on them. So we defined the i-th evaluation map of our curve.

然后你知道，当然有一个，有一个麻烦，要证明你确实在模空间中有这样的点的好邻域，但道德上这就是你应该把这东西想成的样子，像……你知道，你知道，老实说这并不总是对的，对，但你知道，好吧，所以对，对，你完全正确，这不是，呃，那要求太高了，真的。就说紧的实 orbifold 吧。什么？不，不。那不对。什么？对。它是有向的。所以它有赋值映射。所以我们的曲线带着这些 K 个标记点。所以我们定义了曲线的第 i 个赋值映射。

**[00:49:30–00:50:58]** §8 Gromov 紧化与 Gromov-Witten 不变量 · 正文

> to be evaluating the curve at this k-th marked point. We also have a map which just remembers the domain of our curve. Yes, I mean, so some of these guys here might not be stable spheres and if that's the case you have to collapse them in this map here. Okay, and now finally...

为在第 k 个标记点处求值这条曲线。我们还有一个映射，它只记住我们曲线的定义域。对，我是说，所以这里有些东西可能不是稳定球面，如果是那样，你就得在这个映射里把它们坍缩掉。好，那么最后……

**[00:51:08–00:53:08]** §8 Gromov 紧化与 Gromov-Witten 不变量 · 正文

> Define the Gromov-Witten invariants. So given K classes in the cohomology of our manifold and a class in the cohomology of M bar GK. I'm going to define this class. Sorry. Sorry for running out of room. So we take this class Psi in the cohomology of M bar GK. and we pull it back to our moduli space via this map S which just remembers the domain and we take all these classes alpha1 through alpha k we pull them back to our moduli space using these evaluation maps we get some form on this moduli space and we integrate it and of course this depends on having a nice structure on this manifold and

定义 Gromov–Witten 不变量。那么给定我们流形的上同调中的 K 个类，以及 M bar GK 的上同调中的一个类。我要定义这个类。抱歉，抱歉写不下了。那么我们取 M bar GK 的上同调中的这个类 Psi，我们通过这个只记住定义域的映射 S 把它拉回到我们的模空间，然后我们取所有这些类 alpha1 到 alpha k，用这些求值映射把它们拉回到我们的模空间，我们得到这个模空间上的某个形式，然后我们积分它，当然这依赖于这个流形上有良好的结构，并且

**[00:53:08–00:54:02]** §8 Gromov 紧化与 Gromov-Witten 不变量 · 正文

> You know, in general we don't, but this is the moral of what Gromov-Witten invariants are meant to be. So let me tell you another way of thinking about them. Yes, I mean you certainly need to do a virtual fundamental class type construction here. I'm writing things that are, you know, that are not true because I want to try to explain what they're meant to be. But, you know, well, don't.

你知道，一般来说我们并没有，但这就是 Gromov–Witten 不变量本应是什么的要旨。那么让我告诉你另一种理解它们的方式。是的，我的意思是，这里你确实需要做某种虚拟基本类类型的构造。我写的东西是，你知道，是不对的，因为我想试着解释它们本应是什么。但是，你知道，嗯，别。

**[00:54:03–00:55:17]** §8 Gromov 紧化与 Gromov-Witten 不变量 · 正文

> No one should go writing a paper saying that all this is true. Okay, morally equivalent.

谁都不应该写篇论文说这一切都是真的。好，在要旨上等价。

**[00:55:31–00:58:11]** §8 Gromov 紧化与 Gromov-Witten 不变量 · 正文

> If our classes are Poincaré dual to some cycles, do a capital S to indicate it's not the same as the one from before. So if we choose cycles Poincaré dual to all these guys, then what we're really counting with this invariant is the number of genus G J-holomorphic curves in M meeting these cycles at the marked points and with domain in this subset of our space of possible domains. Okay? So that's kind of a yes in class beta. No, not necessarily. What we do know about the degrees is it's zero unless the sum of these degrees is equal to this 2D that we defined a few boards ago. It was equal to

如果我们的类与某些闭链 Poincaré 对偶，用一个大写的 S 来表示这和之前的那个不一样。那么如果我们选取与所有这些家伙 Poincaré 对偶的闭链，那么这个不变量真正计数的是 M 中亏格 G 的 J-全纯曲线数，这些曲线在标记点处与这些闭链相交，并且定义域位于我们可能定义域空间的这个子集中。好吗？所以这算是对类 beta 的一个“是”？不，不一定。关于次数我们确实知道的是，除非这些次数之和等于我们几块黑板之前定义的这个 2D，否则它为零。它等于


## §9 Novikov 环与能量赋值

**[00:58:12–00:59:35]** §9 Novikov 环与能量赋值 · 正文

> this thing involving first Chern class of beta, n-3 times 2-2g, and k, right. The gradings of the cohomology classes. Degree, yes. Okay. So now we're going to try to combine all of these invariants over different homology classes beta into one invariant. So we're going to add them all up.

这个涉及 beta 的第一陈类、n-3 乘以 2-2g 以及 k 的东西，对吧。上同调类的分次。次数，是的。好。那么现在我们要试着把不同同调类 beta 上的所有这些不变量合并成一个不变量。所以我们要把它们全部加起来。

**[00:59:35–00:59:57]** §9 Novikov 环与能量赋值 · 正文

> multiplying by T to the omega of beta. So this is an element in a certain ring which we call the Novikov ring. Let me tell you what it is.

乘以 T 的 omega of beta 次幂。所以这是某个环中的一个元素，我们称之为 Novikov 环。让我告诉你它是什么。

**[01:00:44–01:01:33]** §9 Novikov 环与能量赋值 · 正文

> So that is the definition, the Novikov ring. And so you should think about it as being sort of like formal power series in T, except that we have to allow non-integer powers for these lambda J to account for this omega of beta, this symplectic area of our class, which a priori might not be an integer.

那么这就是定义，Novikov 环。所以你应该把它想成有点像 T 的形式幂级数，只不过我们必须允许这些 lambda J 的非整数次幂，以计入这个 omega of beta，也就是我们这个类的辛面积，它先验地可能不是整数。

**[01:01:34–01:02:21]** §9 Novikov 环与能量赋值 · 正文

> Although, of course, if the cohomology class of our symplectic form is integral, then we can actually work over this one. Sorry? Yes. I think so. I mean, there's a valuation given by the lowest non-vanishing power of lambda. Non-vanishing lambda. Yes. Yes. So that is this thing here.

尽管当然，如果我们辛形式的上同调类是整的，那么实际上我们可以在这一个上工作。什么？是的。我想是这样。我是说，有一个赋值，由 lambda 的最低非零次幂给出。非零的 lambda。是的。是的。那么就是这里的这个东西。

**[01:02:21–01:03:01]** §9 Novikov 环与能量赋值 · 正文

> The energy is omega of beta, and this thing here says that this is the space of J-holomorphic curves with omega of beta bounded above is compact. So in particular, if it's a bunch of points, then it's finite over all homology classes. Integer coefficients. I mean, this is the homology class of our curve.

能量是 omega(beta)，而这里的这个东西说的是：那些 omega(beta) 有上界的 J-全纯曲线构成的空间是紧的。所以特别地，如果它是一堆点，那么它在所有同调类上都是有限的。整数系数。我是说，这是我们曲线的同调类。

**[01:03:01–01:04:27]** §9 Novikov 环与能量赋值 · 正文

> So it's the homology class of some... Okay, so, and note here this, we're only looking at non-negative powers, and that's because J-holomorphic curves have non-negative energy. That was this argument here. That's why we can use this, this analog of this, rather than the analog of formal Laurent series. So, yeah, so this...

所以它是某个……的同调类。好，那么，注意这里，我们只看非负幂次，这是因为 J-全纯曲线具有非负能量。就是这里的这个论证。这就是为什么我们可以用这个、这个类似物，而不是形式 Laurent 级数的类似物。对，那么，所以这个……

**[01:04:27–01:04:53]** §9 Novikov 环与能量赋值 · 正文

> This Gromov compactness result is really crucial for us to be able to define our Gromov-Witten invariants over this ring by the argument I just said. If we tried to, for example, substitute in some actual value of t, then there would be no reason for this sum to converge.

这个 Gromov 紧性结果对于我们能够用刚才说的论证在这个环上定义 Gromov–Witten 不变量来说，确实至关重要。如果我们试着，比如代入某个具体的 t 值，那么就没有理由认为这个和会收敛。

**[01:04:53–01:06:15]** §9 Novikov 环与能量赋值 · 正文

> I think it's expected to converge for very small values of t but you know this is this is actually a really difficult problem because it says exactly how quickly these Gromov-Witten invariants grow and that's difficult to work out but yes well okay I guess you you can you can also define versions over more complicated coefficient rings you know such as you know Q of H2 of M. You can just as easily do that. And then you need to... Wait, what's the actual correct? Yet. And then you need to take some completion of this to allow infinite sums where the energy is growing arbitrarily. But you can define versions like this that keep track of the homology class of the curves that you're counting.

我想人们预期它对非常小的 t 值会收敛，但你知道这其实是一个非常困难的问题，因为它恰好说明了这些 Gromov–Witten 不变量增长得有多快，而这很难算出来。不过对，好吧，我猜你你可以在更复杂的系数环上定义版本，你知道，比如 Q(H2(M))。你完全可以同样容易地做到。然后你需要……等等，实际正确的到底是什么？〔?〕然后你需要取它的某种完备化，以允许能量任意增长的那些无穷和。但你可以定义这样的版本，它们记录你所计数的曲线的同调类。


## §10 Fukaya 范畴预告与大体积极限

**[01:06:15–01:07:40]** §10 Fukaya 范畴预告与大体积极限 · 正文

> better I guess multiply yes yes yes yes sure oh that was Richard's question I guess as far as Gromov-Witten invariants are concerned there's no reason why you should lose that information later on I'm going to talk about The Fukaya category, a structure that these guys fit into, and for those we will not have such well-defined homology classes. Instead of counting closed surfaces, we'll be looking at arbitrary kind of sub-manifolds of our thing, and we'll be counting holomorphic disks with boundary on these Lagrangians, and we'll be weighting those by their...

我猜最好是乘上去，对 对 对 对，当然。哦，那是 Richard 的问题。我想就 Gromov–Witten 不变量而言，没有理由你之后会丢失那个信息。我要讲 Fukaya 范畴，一个这些东西所归属的结构，而对它我们不会有那么良定义的同调类。我们不再计数闭曲面，而是会考察我们这个东西的任意类型的子流形，并且我们会计数以这些 Lagrange 的子流形为边界的全纯圆盘，然后用它们的……来加权

**[01:07:40–01:09:07]** §10 Fukaya 范畴预告与大体积极限 · 正文

> symplectic area. And there it becomes harder to separate things out into homology classes. You kind of only have this symplectic area that kind of makes sense to use. But for the moment you could just as easily keep more information like that. Yes, that is this result here. So omega of beta is the energy and this result says that the The set of all J-holomorphic curves with energy bounded above by something is compact. In this case, we would be looking at a compact zero manifold, so there's just a finite number of points that we're counting corresponding to curves with bounded energy. Yes, exactly. This Gromov compactness is the reason why that makes some make sense.

辛面积。而那里要把东西分到同调类里就变得更难了。你大致上只有这个辛面积是说得通、可以用的。但眼下你完全可以同样容易地保留更多那样的信息。是的，就是这里的这个结果。所以 omega(beta) 是能量，而这个结果说：所有能量被某个东西从上界住的 J-全纯曲线的集合是紧的。在这个情形下，我们会考察一个紧的零维流形，所以只有有限个点是我们所计数的、对应于有界能量的曲线。对，正是如此。这个 Gromov 紧性正是这件事说得通的原因。

**[01:09:11–01:11:19]** §10 Fukaya 范畴预告与大体积极限 · 正文

> okay so yes yes yeah okay right I'm I'm not I'm not summing over genus in that in that thing okay so you should think of this T that appears in this Novikov ring as a coordinate on the moduli space of symplectic structures okay which I spoke about last time Okay, so maybe this is obvious, but I said last time that in our A model we wanted to sum over classes beta the number of curves in class beta, e to the minus omega of beta, which, as I just explained, is very difficult to see if it's well defined, but, of course, t to the omega of beta is e to the minus log t omega of beta,

好，那么 对 对 对 好 对，我我在这件事里并没有对亏格求和，好吧。所以你应该把出现在这个 Novikov 环里的这个 T 想成辛结构的模空间上的一个坐标，好吧，我上次讲过这个。好，那么也许这是显然的，但我上次说过，在我们的 A 模型里，我们想对类 beta 求和：类 beta 中曲线的数目，乘以 e 的负 omega(beta) 次方；正如我刚才解释的，这很难看出它是否良定义，不过当然，t 的 omega(beta) 次方等于 e 的负 log t 乘 omega(beta) 次方，

**[01:11:19–01:13:34]** §10 Fukaya 范畴预告与大体积极限 · 正文

> so sorry e to the log t omega of beta so we think of this as the large volume so we think about this as somehow parametrizing a family of symplectic forms which are kind of just the same two form but getting scaled up to infinity by this minus log t so somehow this so you should think about this t as a coordinate on this moduli space of symplectic structures. Okay, now I want to use these Gromov-Witten invariants to actually define some algebraic structure which I advertised on the very first board today. So we're going to define what's called the quantum cup product on cohomology of their manifold with coefficients in lambda naught.

所以抱歉，是 e 的 log t 乘 omega(beta) 次方，所以我们把它想成是大体积，所以我们把它想成在某种意义上参数化一族辛形式，这些辛形式差不多就是同一个 2-形式，只是被这个负 log t 放大到无穷；所以某种意义上这个……所以你应该把这个 t 想成这个辛结构模空间上的一个坐标。好，现在我想用这些 Gromov–Witten 不变量来实际定义某种代数结构，就是我今天第一块黑板上预告过的。所以我们要定义所谓的流形上同调上的量子杯积，系数取在 lambda_0 中。


## §11 量子杯积的定义

**[01:13:49–01:16:17]** §11 量子杯积的定义 · 正文

> So we define the coefficient of gamma in alpha star beta, and it's equal to gromov with an invariant, this is zero. So M03 is just a point, and so psi is the only thing it could be, the only non-trivial thing it could be. So we leave that out of the notation, and then this, three-point Gromov-Witten invariant defines the coefficient of gamma in the quantum cup product of alpha with beta. So let me, if these alpha and beta are Poincaré dual to A and B cycles, we look at the moduli space of J holomorphic spheres at three marked points, looking like this. Okay, so this is a J holomorphic sphere. This marked point

那么我们定义 alpha star beta 中 gamma 的系数，它等于某个 Gromov–Witten 不变量〔?〕，这个是零。所以 M03 就只是一个点，因此 psi 是它唯一能是的东西，也是唯一非平凡的东西。所以我们把它从记号中略去，然后这个三点 Gromov–Witten 不变量定义了 alpha 与 beta 的量子杯积中 gamma 的系数。那么让我，如果这些 alpha 和 beta 是 A 和 B 闭链的 Poincaré 对偶，我们看带三个标记点的 J 全纯球面的模空间，看起来像这样。好，所以这是一个 J 全纯球面。这个标记点

**[01:16:20–01:18:19]** §11 量子杯积的定义 · 正文

> is constrained to lie on the cycle, the cycle B, similarly this one here, and this remaining marked point sweeps out a cycle in our moduli space, which we call C, and we weight it by the symplectic area of our sphere, U is the sphere, just trying to avoid using beta again, and the Poincaré dual to the resulting homology class we get by summing over all these guys is the quantum cup product of alpha with beta so note that the T to the zero component counts spheres with zero energy which are therefore constant so we get here this looks like

被约束在闭链上，即闭链 B 上，这里这个也类似，而这个剩余的标记点在我们的模空间中扫出一个闭链，我们称之为 C，然后我们用球面的辛面积给它加权，U 就是球面，只是想避免再次用 beta，而我们通过对所有这些对象求和得到的同调类的 Poincaré 对偶，就是 alpha 与 beta 的量子杯积。所以注意，T 的零次分量计数的是能量为零的球面，因此它们是常值的，所以我们在这里得到看起来像

**[01:18:19–01:20:30]** §11 量子杯积的定义 · 正文

> just this whole thing is a point, so we get points which lie on the intersection of cycles A and B, and then whatever that intersection sweeps out, so that's the intersection product on homology, which is Poincaré dual to the usual cup product on cohomology. Okay, so we can say that the quantum cup product is a deformation of the usual cup product over this ring lambda zero. And hence the name quantum cup product because somehow morally you think of it as being the intersection product just smeared out by some quantum effects.

整个这个东西就只是一个点，因此我们得到位于闭链 A 和 B 的交上的点，然后那个交扫出的东西，所以那就是同调上的交积，也就是上同调上通常杯积的 Poincaré 对偶。好，所以我们可以说，量子杯积是在这个环 lambda zero 上对通常杯积的一个形变。因此有了量子杯积这个名字，因为不知怎的，在道德上你会把它想成交积只是被某些量子效应抹开了。

**[01:20:33–01:21:20]** §11 量子杯积的定义 · 正文

> of usual cohomology classes on M. So, elements alpha and beta reach this series with cohomological coefficients. Yes. And can you tell me in those terms what the cup... Because I have summation AJT to the left. That's right. BJT to the... UJ. Yes. Then there are some other series. Can you tell me what that's... Yes. I mean, what I've told you here...

M 上的通常上同调类。那么，元素 alpha 和 beta 达到这个带有上同调系数的级数。对。还有，你能用那些项告诉我杯积…… 因为我左边有求和 AJT。没错。BJT 到…… UJ。对。然后还有一些别的级数。你能告诉我那是什么…… 对。我是说，我在这里告诉你的……

**[01:21:20–01:22:16]** §11 量子杯积的定义 · 正文

> is the quantum cup product on generators over lambda naught. I mean, yes, yeah, I mean it's, what I've told you is the quantum cup product of classes, alpha and beta are in cohomology of M with rational coefficients. Yes, yes.

是在 lambda naught 上生成元的量子杯积。我是说，对，是的，我是说，它是，我告诉你的东西是类的量子杯积，alpha 和 beta 在 M 的带有理系数的上同调中。对，对。

**[01:22:22–01:25:01]** §11 量子杯积的定义 · 正文

> We extend lambda naught linearly. Yes, yes, yes, absolutely. No, no, no. Yes, it's... Right, but I mean, the cohomology of M is a finite dimensional Q vector space, so... Yes? Yes. Yes. Yes. Yes. T to the lambda coefficient is take the moduli space of all spheres, U, with omega of U equals lambda. Yeah, that's this weighting by T to the symplectic area. Oh, there was another question. Sure, I was, let me state a proposition or theorem or this.

我们线性地延拓 lambda naught。对，对，对，绝对正确。不，不，不。对，它是…… 好，但我是说，M 的上同调是一个有限维 Q 向量空间，所以…… 对吧？对。对。对。对。T 的 lambda 次幂的系数是取所有球面 U 的模空间，其中 omega(U) 等于 lambda。对，就是按 T 的辛面积来加权。哦，还有一个问题。当然，我正要，让我陈述一个命题或定理或这个。


## §12 CP^1 的量子上同调与 CP^N 推广

**[01:25:01–01:26:40]** §12 CP^1 的量子上同调与 CP^N 推广 · 正文

> product we've defined as associative, but so that I can, so let me leave the proof of that for next time, and just for this time let's look at quantum cohomology of CP1, so this has got rank 2, one generator is the identity, and one generator is the Poincaré dual to a point class, so I should stay, that's another lemma E is still an identity for the quantum cup product so that's always true yes so that tells us all of the quantum cut products except P cup product with P two point classes quantum cut producted together so we know that the zeroth order term vanishes

我们定义的这个积是结合的，但这样我才能，所以我把那个证明留到下次，就这次，我们来看 CP1 的量子上同调，所以它的秩是 2，一个生成元是恒等元，一个生成元是点类的 Poincaré 对偶，所以我应该〔?〕，这是另一个引理，E 对量子杯积仍然是恒等元，所以这总是对的，对，所以这告诉我们所有的量子杯积，除了 P 与 P 的杯积，即两个点类的量子杯积，所以我们知道零阶项消失

**[01:26:40–01:27:36]** §12 CP^1 的量子上同调与 CP^N 推广 · 正文

> What about the next order term? So it should count things that look like this, where these are cycles which are actually our point classes. This is a holomorphic sphere, and we need to see what this thing sweeps out. And of course, I mean, there's one obvious holomorphic CP1 sitting inside CP1, which is the thing itself.

那么下一阶项呢？所以它应该计数看起来像这样的东西，其中这些是闭链，实际上就是我们的点类。这是一个全纯球面，我们需要看看这个东西扫出什么。当然，我是说，有一个明显的全纯 CP1 坐在 CP1 里面，就是它本身。

**[01:27:39–01:28:43]** §12 CP^1 的量子上同调与 CP^N 推广 · 正文

> so no matter where we choose these two point classes there you know we can choose our marked points our first and second marked points to lie wherever those guys are and then we have to look at the space of the space swept out by the possible choices of the third marked point and of course the third marked point can go anywhere because you know all CP1s with three marked points are bi-holomorphic, that's where we put it. So what is the space swept out by this remaining marked point? It's the fundamental class of the manifold. So we get, is T to the symplectic area of CP1, so let's say we've scaled it, so that's 1, times Poincaré dual to the fundamental class, which is the identity. So we have quantum cohomology of CP1.

所以不管我们在哪里选取这两个点类，你知道，我们可以让我们的标记点——我们的第一个和第二个标记点——落在那些点所在的任何位置，然后我们必须看由第三个标记点的可能取法扫出的空间，当然，第三个标记点可以去任何地方，因为你知道，所有带三个标记点的 CP1 都双全纯等价，我们就把点放在那里。那么这个剩下的标记点扫出的空间是什么？它是这个流形的基本类。于是我们得到，是 T 的 CP1 辛面积次幂——就设我们已经把它缩放过，所以那个是 1——乘以基本类的 Poincaré 对偶，也就是恒等元。这样我们就得到 CP1 的量子上同调。

**[01:28:45–01:30:00]** §12 CP^1 的量子上同调与 CP^N 推广 · 正文

> is lambda naught, polynomials in P, mod P squared equals T. Sorry if that's more generally, if we take CPN, it turns out that the only homology class of holomorphic spheres that matters for this version of the quantum cup product is lines, and we know there's a unique line through any two points. What that ends up giving us is polynomials over lambda naught in P, mod P to the n plus one equals T. P is in degree two, right? Yeah. So usually if we put T equals zero, we get...

是 lambda naught，关于 P 的多项式，再模去关系 P 平方等于 T。抱歉，如果更一般地，如果我们取 CPN，那么对这种版本的量子杯积来说，唯一起作用的球面全纯同调类就是直线，而且我们知道过任意两点有唯一一条直线。最后得到的是 lambda naught 上关于 P 的多项式，模掉 P 的 n 加一次方等于 T。P 是二次的，对吧？对。所以通常如果我们令 T 等于零，我们就得到……

**[01:30:00–01:30:35]** §12 CP^1 的量子上同调与 CP^N 推广 · 正文

> cohomology of CPN, just lambda naught of P, mod P to the N plus one. Quantum cohomology adds this extra term T in the fundamental relation in the cohomology of CPN. Sorry? Is there a reason why twisted cubics or other... Yeah, so certainly there are other holomorphic curves in CPN.

CPN 的上同调，就是 lambda naught 上关于 P 的多项式，模掉 P 的 N 加一次方。量子上同调在 CPN 上同调的基本关系里加上这个额外的项 T。什么？有没有原因说明为什么扭曲三次曲线或者其他……对，所以显然 CPN 中还有其他全纯曲线。

**[01:30:35–01:31:21]** §12 CP^1 的量子上同调与 CP^N 推广 · 正文

> but you can check basically for degree reasons, do I still have it? You can check that all higher cohomology classes of curves than just a line would have to contribute to the quantum cup product. in a degree, in a negative degree, basically. Even if you multiplied the two top degree classes together, you would get something in negative degree. So only the lines can contribute. So I think that's the end of my time. So I'll stop there.

但你可以检查，基本上靠次数的理由——我还有时间吗？你可以检查，所有比直线更高级别的曲线上同调类若要贡献到量子杯积中，基本上都会落在负的次数里。即使你把两个最高次数的类乘在一起，你也会得到负次数的东西。所以只有直线能贡献。那么我想我的时间到了。我就讲到这里。
