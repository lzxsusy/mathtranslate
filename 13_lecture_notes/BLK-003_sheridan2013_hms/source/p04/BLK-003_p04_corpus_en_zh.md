# Nick Sheridan, IAS 2013, Lectures on Homological Mirror Symmetry · 第 4 讲（4/11）— 英中对照

英文＝转写纠错稿，中文＝对照本专栏 HMS 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。
本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。


## §1 运算子回顾与小量子上同调

**[00:00:17–00:01:58]** §1 运算子回顾与小量子上同调 · 正文

> So I'm going to continue talking about closed strings and operads. So last time we saw operads, for example, and so we had these qualifiers, non-unital, non-symmetric. For example, the associative operad, and the one we were particularly interested in, which was the homology of our Deligne-Mumford compactifications of moduli spaces of genus zero Riemann surfaces. So in fact this latter is symmetric, or it makes sense to regard it as a symmetric operad.

那么我要继续讲闭弦和 operad。所以上次我们见到了 operad，比如说，然后我们有这些限定词：非单位的、非对称的。例如结合 operad，还有我们特别感兴趣的那个，也就是亏格为零的 Riemann 曲面的模空间的 Deligne–Mumford 紧化的同调。那么事实上，后一个是对称的，或者说把它看成一个对称 operad 是说得通的。

**[00:02:03–00:04:35]** §1 运算子回顾与小量子上同调 · 正文

> which means there's an action of the symmetric group on this space which is permuting the n marked points which are not regarded as the output and algebras over this operad respect this symmetry so you saw this genus zero gromov with an invariance equip what they respect yes is it it should be a definition that an algebra over a if we're working with symmetric operads okay okay are required to okay so we're introducing this qualifier symmetric which changes what we mean by an operad and by an algebra over the operad um the genus zero

意思是这个空间上有一个对称群的作用，它置换那 n 个不被当作输出的标记点，而这个 operad 上的代数尊重这个对称性，所以你们看到了这个亏格为零的 Gromov〔?〕带有某种不变性〔?〕它们所尊重的东西，是的，是它，它应该是一个定义：一个〔?〕上的代数，如果我们是在处理对称 operad 的话，好，好，是被要求〔?〕的，好，那么我们引入这个限定词对称，它改变了我们所说的 operad 以及 operad 上的代数的含义，嗯，这个亏格为零的

**[00:04:37–00:06:33]** §1 运算子回顾与小量子上同调 · 正文

> Gromov-Witten invariants equip the cohomology of our manifold coefficients in this Novikov ring that we defined previously with the structure of an algebra over this operad. So we recall that this meant we have maps from these spaces into Hom from cohomology n times to itself. And this, we recall that the way you get this map is by taking a homology class in here, counting J-holomorphic curves with constraints prescribed by classes in cohomology, and with the domain constrained by the homology class that one takes here.

Gromov–Witten 不变量赋予我们的流形（以上述这个 Novikov 环为系数）的上同调以这个 operad 上的代数的结构。所以我们回忆一下，这意味着我们有从这些空间到从 n 个上同调到自身的 Hom 的映射。还有这个，我们回忆一下，得到这个映射的方式是：在这里取一个同调类，计数带有由上同调中的类所规定的约束的 J-全纯曲线，并且其定义域受到这里所取的同调类的约束。

**[00:06:34–00:08:07]** §1 运算子回顾与小量子上同调 · 正文

> the fact that this does give rise to the structure of an algebra over this operad was merely an expression of the fact that counting nodal curves like this is with some constraints on the homology class in the two components is the same thing as counting guys like this together with guys like this together with a point constraint that these The marked points here coincide at that node. So that's all this was really saying. We then saw, oh, and, sorry, there was this symmetry requirement which basically says if you permute the marked points in here, then these maps are equivariant with respect to that action and permuting the inputs.

这件事确实给出了这个 operad 上的代数的结构，而这仅仅表达了这样一个事实：像这样计数节点曲线，在给定这两个分支中的同调类的某些约束下，与计数像这样的东西连同像这样的东西，再加上一个点约束——即这里的这些标记点在那个节点处重合——是同一回事。所以这就是它真正要说的全部内容。然后我们看到，哦，还有，抱歉，有一个对称性要求，它基本上是说，如果你置换这里的标记点，那么这些映射关于那个作用以及输入的置换是等变的。

**[00:08:08–00:09:04]** §1 运算子回顾与小量子上同调 · 正文

> over this side. So there's morphism of operads. The associative operad is the same thing, the degree zero part of homology of these spaces. It's the point classes, which of course sits inside this whole space of this whole operad, including higher degree homology groups. So in the same way that...

在这一边。那么有 operad 的态射。结合 operad 是同一个东西，是这些空间的同调的零次部分。它是点类，当然它坐落在这个整个空间、这个整个 operad 里面，后者包含更高次的同调群。所以以同样的方式……

**[00:09:04–00:10:01]** §1 运算子回顾与小量子上同调 · 正文

> homomorphism of algebras from R to S means you can regard any S module as an R module via that map homomorphism of operads means an algebra over this operad can be regarded as an algebra over this operad via this map so this equips cohomology of a manifold with the structure of an associative algebra and this was called the small quantum cohomology okay

从 R 到 S 的代数同态意味着你可以通过那个映射把任何 S 模看作 R 模；operad 的同态意味着这个 operad 上的代数可以通过这个映射被看成那个 operad 上的代数。所以这赋予了流形的上同调以结合代数的结构，这被称为小量子上同调，好。


## §2 大数量子杯积与收敛性

**[00:10:05–00:12:48]** §2 大数量子杯积与收敛性 · 正文

> which we denoted like that but somehow this is not seeing all the higher or all of the structure of an algebra over this operad so we want to see more of the algebraic structure that we get out of this so we denote just using round bracket sub k the map I'm going to stop writing lambda naught coefficients we're going to denote This bracket symbol, the map, corresponding to the fundamental class. So that's the top degree class, the fundamental class of this guy. So now for any V in the cohomology of M, define, and in classes alpha and beta, we're going to define a new product. This is going to be called the big quantum cup product, and it's parametrized by this V.

我们把它记成这样，但不知怎么地，这并没有看到这个 operad 上的代数的全部更高结构或全部结构，所以我们想要更多地看到我们从这里得到的代数结构，所以我们记，只用圆括号下标 k 的那个映射——我不再写 lambda naught 系数了——我们要把这个括号符号记为对应于基本类的映射。所以那是最顶次的类，这个家伙的基本类。那么现在对 M 的上同调中的任意 V，定义，以及在类 alpha 和 beta 中，我们定义一个乘积。这将被称作大量子上积，并且它由这个 V 参数化。

**[00:12:48–00:15:11]** §2 大数量子杯积与收敛性 · 正文

> and it's this sum, all k greater than or equal to zero, of this bracket operation where we start with alpha and beta and then put as many v's in as we need and we divide by k factorial. Now, of course, we need a reason why this sum should converge. In general, it won't, so, well, reformulate things slightly, but leaving that for the next board, Let me say a theorem modulo convergence that this star V is an associative product as well. And the proof goes in exactly the same way that the proof that this small quantum cohomology algebra product was associative. Associativity. Sorry, what's the difference?

并且它是这个求和，对所有 k 大于或等于零，对这个括号运算求和，其中我们从 alpha 和 beta 开始，然后按需要放入尽可能多的 v，再除以 k 的阶乘。现在，当然，我们需要一个理由来说明这个和为什么收敛。一般来说它不会收敛，所以，嗯，稍微重新表述一下，但这个留到下一块黑板，让我陈述一个模去收敛性问题的定理：这个 star V 也是一个结合乘积。而证明的方式与证明这个小量子上同调代数乘积是结合的完全一样。结合性。抱歉，区别是什么？

**[00:15:11–00:16:16]** §2 大数量子杯积与收敛性 · 正文

> What do you mean? I'm saying that this is not yet defined. In a sec I'll give the proper definition and that will make this a theorem. I mean there are various assumptions you can make on your manifold, for example making it monotone, which means this actually converges honestly and then you don't need to worry about it. But we want to do a general proof and I don't want to get into those technicalities. So we saw that associativity,

你是什么意思？我是说这个还没有定义。过一会儿我会给出恰当的定义，那会把这个变成一条定理。我的意思是，你可以对流形作各种假设，比如把它变成单调的，这意味着它实际上真正收敛，然后你就不必担心这件事了。但是我们想做一个一般性的证明，我不想陷入那些技术细节。所以我们看到了结合性，


## §3 结合律的几何图像与忘记映射

**[00:16:16–00:17:00]** §3 结合律的几何图像与忘记映射 · 正文

> The small quantum cup product was really saying that these two points in degree zero chains on m bar zero four are homologous. So this was sort of like alpha, this was alpha and beta, the first two inputs, and then this was gamma and the last output, and then this one over here was alpha cup.

小量子杯积实际上说的是，m bar zero four 上次数为零的链中的这两个点是同调的。所以这有点像 alpha，这是 alpha 和 beta，前两个输入，然后这是 gamma，最后一个输出，然后这里这个就是 alpha 杯积。

**[00:17:00–00:18:27]** §3 结合律的几何图像与忘记映射 · 正文

> Sorry, alpha quantum cup product, beta cup gamma, the second and third inputs came in here. So this is what we saw was the geometric way of understanding associativity of the small quantum cup product. So we want to pull this relation back to via the forgetful map, which just forgets all of the, sorry, m bar zero four, via the forgetful map, which forgets all of the marked points but four.

抱歉，alpha 量子杯积，beta 杯 gamma，第二和第三个输入从这里进来。所以我们看到的就是理解小量子杯积结合性的几何方式。所以我们想通过遗忘映射把这个关系拉回，这个遗忘映射忘掉所有——抱歉，m bar zero four——通过遗忘映射拉回，这个遗忘映射忘掉除四个以外的所有标记点。

**[00:18:27–00:19:28]** §3 结合律的几何图像与忘记映射 · 正文

> then we have, okay, morally the fibers over these two points are then also homologous and we get a relation in this homology space. So you need to Poincaré-dualize and then pull back and then Poincaré-dualize again. Does that make sense? You take whatever cycle you have, whatever chain.

然后我们有，好，原则上这两个点上的纤维也是同调的，于是我们在这个同调空间中得到一个关系。所以你需要取 Poincaré 对偶，然后拉回，然后再取一次 Poincaré 对偶。这讲得通吗？你取你有的任何闭链，任何链。

**[00:19:28–00:20:14]** §3 结合律的几何图像与忘记映射 · 正文

> chain you have, Poincaré dualize it, pull it back to cohomology of this space via the forgetful map, then you get some relation between two cohomology classes to then Poincaré dualize. Yes, but I mean you can still get a relation in this way. I mean up to homotopy is okay because we're, what we finally want to get is a relation in homology of this moduli space. I mean,

你有的链，取它的 Poincaré 对偶，通过遗忘映射把它拉回到这个空间的上同调，然后你就得到两个上同调类之间的某个关系，再取 Poincaré 对偶。对，但我的意思是你仍然可以用这种方式得到一个关系。我的意思是，差一个同伦是可以的，因为我们最终想要得到的是这个模空间的同调中的一个关系。我是说，

**[00:20:19–00:21:19]** §3 结合律的几何图像与忘记映射 · 正文

> okay yeah oh all right yeah sorry sorry okay yeah I had no need to to say anything about chains I should have just said homology the whole way through sorry about that or draw exactly the same pictures now just put arbitrarily many marked points labeled by v in here and look at the same moduli space of curves but where now you're inserting a whole bunch of these in here

好，对，哦，好吧，对，抱歉抱歉，好，对，我根本没必要去谈论链，我本应从头到尾都说同调，很抱歉；或者画完全相同的图，现在只需在这里放入任意多个标为 v 的标记点，然后看同样的曲线模空间，只不过现在你要在这里插入一大堆这些东西


## §4 形式邻域与完备化

**[00:21:27–00:23:00]** §4 形式邻域与完备化 · 正文

> and it's the same as this argument here except you're just putting these in wherever you wherever you can so to deal with to deal with non-convergence we have to work in a formal neighborhood of the origin okay so rather than saying you can actually choose some v and get an honest product like this you say instead star v equips this space

这和这里的论证一样，只不过你只是能放在哪里就把它们放在哪里，所以为了处理，为了处理不收敛问题，我们必须在原点的形式邻域中工作，好，所以与其说你可以实际选择某个 v 并得到像这样的真正乘积，你不如说 star v 赋予这个空间

**[00:23:08–00:24:04]** §4 形式邻域与完备化 · 正文

> cohomology of M, coefficients of lambda naught, formal power series in cohomology of M, equips this, yes, yes. So we could also write lambda naught here, and this would be tensor over lambda naught. So this product equips cohomology of M with coefficients in this formal power series ring over lambda naught.

M 的上同调，lambda naught 的系数，M 的上同调中的形式幂级数，赋予这个，对，对。所以我们也可以在这里写 lambda naught，这就会是在 lambda naught 上作张量积。所以这个乘积赋予 M 的上同调以这个 lambda naught 上的形式幂级数环中的系数。

**[00:24:04–00:26:58]** §4 形式邻域与完备化 · 正文

> with the structure of an associative, yep, still lambda naught, yes, I mean we're just, everything is working over lambda naught. So now we find a formulation in which since we're working with formal power series, this sum here actually makes sense and that theorem modulo convergence becomes an actual theorem that this space becomes and associative algebra over this coefficient ring. Yes, exactly, a completed group ring where, I mean, if... This would be the same thing as adjoining one formal variable, which is this one here. Yes, yes, with lambda zero. Well, I mean...

带有结合的结构，对，仍然是 lambda naught，是的，我是说我们只是，一切都在 lambda naught 上工作。那么现在我们找到了一个表述，其中由于我们在形式幂级数下工作，这里的这个和实际上是有意义的，而那个模去收敛性的定理变成了一个真正的定理：这个空间成为这个系数环上的结合代数。是的，正是，一个完备化的群环，其中，我是说，如果……这将等同于添入一个形式变量，就是这里的这个。是的，是的，用 lambda zero。嗯，我是说……

**[00:27:00–00:28:01]** §4 形式邻域与完备化 · 正文

> I mean, if we were... If we're just working over... No, I mean, cohomology with coefficients in lambda zero is... I mean, this is not so horrible. I mean, this is... I hope I'm not... Since this is a finite dimensional vector space, and then we're just tensoring over C with this ring to get... Right, yes.

我是说，如果我们……如果我们只是工作在……不，我是说，系数在 lambda zero 中的上同调是……我是说，这没那么可怕。我是说，这是……我希望我不是……因为这是一个有限维向量空间，然后我们只是在 C 上与这个环作张量积来得到……对，是的。

**[00:28:01–00:29:57]** §4 形式邻域与完备化 · 正文

> So it's a free module over this thing. Yes, I am saying that. Okay, sorry. That's true, but I would rather keep it like that. Okay, I mean... Is that the confusion? I mean, what Ralph is saying is that somehow the formal variable in lambda naught in some sense corresponded to the symplectic form, which also appears in here, so we're seeing it twice. And this is true, but that's how I want it to be. So, double brackets, a free lambda naught module. Okay.

所以它是这个东西上的自由模。是的，我就是在这么说。好，抱歉。那是真的，但我更愿意保持那样。好，我是说……这就是困惑所在吗？我是说，Ralph 说的是，lambda naught 中的形式变量在某种意义上对应于辛形式，辛形式也出现在这里，所以我们看到它两次。这是真的，但我就想让它这样。那么，双括号，一个自由的 lambda naught 模。好。

**[00:30:05–00:31:56]** §4 形式邻域与完备化 · 正文

> I mean, okay, well, the definition I would like is if you choose alpha, beta as a lambda-naught basis for, say, this. No, this is not a good definition, sorry. All it's saying is we're adjoining as many variables as there are lambda-naught generators of this guy. All, all, you know.

我是说，好，嗯，我想要的表述是，如果你选择 alpha、beta 作为，比如说，这个的 lambda-naught 基。不，这不是一个好的定义，抱歉。它要说的只是，我们添入的变量数与这个东西的 lambda-naught 生成元一样多。全，全都，你知道的。

**[00:31:58–00:37:07]** §4 形式邻域与完备化 · 正文

> everything is being done over lambda naught that sounds right but I mean yes that would have been a better way of saying the formal neighborhood of the origin in cohomology of M where this is really of course not a scheme over a field but over this ring lambda naught and we're taking the ideal in here, corresponding to, yeah, I mean, corresponding to the origin, completing about that. Has this made things better, or? Yes, it's corrupted out. It was, yeah, yeah, I'm writing it again. Ah, did I write that? There's some statement about these elements. What statement is it? In other words, how do I see this as being lambda zero double bracket? That's what I'm supposed to say. So, you should,

一切都在 lambda naught 上进行，这听起来是对的，但我是说，是的，那会是一种更好的说法：M 的上同调中原点的形式邻域，其中这当然真的不是域上的概形，而是这个环 lambda naught 上的概形，我们取这里的理想，对应于，对，我是说，对应于原点，围绕它作完备化。这有没有让事情变好，还是？是的，它被〔?〕了。它曾是，对，对，我正在重新写。啊，我写了那个吗？关于这些元素有一些陈述。是什么陈述？换句话说，我怎么看这个东西是 lambda zero 双括号？这就是我应该说的。所以，你应该，


## §5 对偶表述与收敛性处理

**[00:37:08–00:39:20]** §5 对偶表述与收敛性处理 · 正文

> regard this as, given alpha and beta, I think what I've done here may be dual, sorry, but given alpha and beta, okay, so we're changing from this star V to some new product that's going to be associative, okay, and this, where, okay, so we,

把这一点视为，给定 alpha 和 beta，我想我在这里所做的可能是对偶的，抱歉，但给定 alpha 和 beta，好，所以我们正从这里的 star V 变到某个新的乘积，它将是结合的，好，而这个，其中，好，所以我们，

**[00:39:48–00:40:31]** §5 对偶表述与收敛性处理 · 正文

> So this should be the product S, all S greater than or equal to zero, this lambda naught, free lambda naught module, cohomology then with coefficients in this guy, S, symmetric power, on from that into lambda naught. So where I wrote up here, really, these should have been dual. I'm sorry about that.

所以这应该是乘积 S，所有 S 大于等于零，这个 lambda naught，自由 lambda naught 模，然后系数在这个东西中的上同调，S，对称幂，从那里到 lambda naught 的映射。所以我在上面写的地方，实际上，这些本来应该是对偶的。对此很抱歉。

**[00:40:33–00:43:18]** §5 对偶表述与收敛性处理 · 正文

> This should have been alpha, alpha dual, beta dual. This is the dual basis of the dual module to n. Hom from n, hom over lambda naught from n into lambda naught. So this is, by definition, what this guy is here. And we're defining this by its action on a v. Okay, so how should I write this? Sorry. I'm sorry.

这里本来应该是 alpha、alpha dual、beta dual。这是 n 的对偶模的对偶基。是 Hom，是 lambda naught 上从 n 到 lambda naught 的 Hom。所以根据定义，这就是这里的这个东西。我们通过它对 a v 的作用来定义这个。好，那我应该怎么写这个？抱歉。我很抱歉。

**[00:43:19–00:44:50]** §5 对偶表述与收敛性处理 · 正文

> How do we want to identify these? So this guy here is some infinite sum fixing alpha and beta. This is isomorphic to that because this is a finite lambda naught module. So that commutes with this infinite direct product. So it doesn't interfere with the completion we're taking.

我们想怎么把这些等同起来？那么这里这个东西是某个固定 alpha 和 beta 的无穷和。这个与那个同构，因为这是一个有限的 lambda naught 模。所以它与这个无穷直积交换。所以它不会干扰我们正在取的完备化。

**[00:45:00–00:46:06]** §5 对偶表述与收敛性处理 · 正文

> This is defined by its value on, for example, V1 tensor through tensor VS is equal to this S plus 2 Gromov-Witten invariant, which is symmetric in the inputs by the property I talked about at the start, that these Gromov-Witten invariants are symmetric in the inputs in that way. So what I'm really using is...

这是由它在比如 V1 tensor 到 tensor VS 上的值定义的，等于这个 S plus 2 Gromov–Witten 不变量，它关于输入是对称的，这是因为我一开始谈到的性质，这些 Gromov–Witten 不变量以那种方式关于输入对称。所以我真正用的是……

**[00:46:15–00:48:46]** §5 对偶表述与收敛性处理 · 正文

> So we should forget alpha star theta over V? A new product parameterized by V by this formula, but we have this problem that it might not converge. Some manifolds it does, but I don't want to restrict to only those manifolds. So rather than being parameterized by V in all of cohomology of M, we instead look at a product parameterized by V in a formal neighborhood of the origin.

所以我们是不是该忘掉 V 上的 alpha star theta？一个由这个公式以 V 为参数的新乘积，但我们有它可能不收敛这个问题。对某些流形它确实收敛，但我不想只局限于那些流形。所以与其以 M 的整个上同调中的 V 为参数，我们不如考虑以原点形式邻域中的 V 为参数的乘积。


## §6 运算子生成定理

**[00:48:46–00:51:18]** §6 运算子生成定理 · 定理

> in cohomology of M. And the proper way to formulate that is as an algebra over this ring. So if we had polynomial brackets here, then an algebra over this ring would just be the same as an algebra structure parameterized by points in here. Because we don't have convergence, we have to take this completion which corresponds to only allowing ourselves to work with v in a formal neighborhood of the origin. Other questions? So theorem, these operations generate the operad homology of m bar zero k plus one and associativity of this product star v is the only relation between them. In other words, yes.

在 M 的上同调中。把它恰当地表述出来，就是作为一个在这个环上的代数。所以如果我们这里有多项式括号，那么这个环上的代数就正好等价于由这里面的点参数化的代数结构。因为我们没有收敛性，我们必须取这个完备化，这对应于只允许我们处理原点形式邻域中的 v。还有其他问题吗？那么定理：这些运算生成 m bar zero k plus one 的 operad 同调，而这个乘积 star v 的结合性（结合律）是它们之间唯一的关系。换句话说，是的。


## §7 系数环的模空间解释

**[00:51:19–00:52:27]** §7 系数环的模空间解释 · 引子

> which I really only introduced for the purpose of explaining that. Okay? So, this is due to Kiel and Kinsevich-Manin. Okay? So... Exactly. star V contains all the information of all these operations parameterized by all the homology classes on these spaces here.

我引入它真的只是为了解释那一点。好吗？所以，这归功于 Kiel 和 Kinsevich-Manin。好吗？所以……正是如此。star V 包含了所有这些运算的全部信息，这些运算由这里这些空间上的所有同调类参数化。

**[00:52:34–00:54:22]** §7 系数环的模空间解释 · 引子

> Were you asking about this theorem or about that formulation there? Yes. Yes. Yes, that's correct. Okay. Maybe I should put an aside. You should think about this coefficient ring for our algebra where the product is star v. You should think about elements of this as parameters.

你问的是这个定理，还是那里那个表述？对。对。对，没错。好。也许我应该插一句旁白。你应该把我们的代数的这个系数环——其中乘积是 star v——想清楚。你应该把这个环的元素看作参数。

**[00:54:24–00:56:05]** §7 系数环的模空间解释 · 引子

> on this extended symplectic moduli space that I spoke about in the first lecture. So recall tangent space to this moduli space was supposed to be cohomology of M containing H2 of M, which was the tangent space to the classical moduli space. which was by Moser's theorem, the tangent space to the moduli space of symplectic forms is identified with second cohomology of our manifold. But it's not quite that nice. We need to work over this lambda naught everywhere. If here we could put C, then this would really be, and if here we could put, if we didn't have to worry about convergence, we could just put C here, polynomials in here.

在这个我在第一讲中谈到的扩充的辛模空间上。回忆一下，这个模空间的切空间本来应该是 M 的上同调，包含 M 的 H2，也就是经典模空间的切空间。根据 Moser 定理，辛形式模空间的切空间被认同为我们流形的二阶上同调。但事情并没有那么美好。我们处处都需要在这个 lambda naught 上工作。如果这里我们可以放 C，那么这就会真的是……，并且如果这里我们可以放……，如果我们不必担心收敛性，我们完全可以在这里放 C，在这里放多项式。


## §8 CP² 的大数量子上同调与乘法表

**[00:56:05–00:56:37]** §8 CP² 的大数量子上同调与乘法表 · 正文

> and spec of this thing would just be cohomology of M and that would be what's parameterizing our product star V. So this would be, this moral story would really make sense. But we do need to worry about convergence and therefore we need to work over this Novikov ring and with this formal completion, this formal power series. So...

而这个东西的 spec 就会正好是 M 的上同调，那就会是参数化我们的乘积 star V 的东西。所以这将……，这个道理上的叙述就真的说得通了。但我们确实需要担心收敛性，因此我们需要在这个 Novikov 环上工作，并使用这个形式完备化，这个形式幂级数。所以……

**[00:56:37–00:57:22]** §8 CP² 的大数量子上同调与乘法表 · 正文

> this moral story gets a bit obscured by that but that's the idea okay so now I want to do show you something which maybe doesn't have applications later on for what we're going to talk about but it's at least an explicit computation which is very nice using this idea and that is the Kontsevich recursion formula

这个寓意故事被那点弄得有点模糊了，但这就是那个想法，好，那么现在我想给你们展示一个东西，它也许对后面我们要讲的内容没有应用，但至少是一个使用这个想法的非常漂亮的显式计算，那就是 Kontsevich 递推公式。

**[00:57:36–00:58:37]** §8 CP² 的大数量子上同调与乘法表 · 正文

> for genus zero Gromov-Witten invariants in CP2. So, cohomology of M just has three generators, the identity, hyperplane class, and the Poincaré dual to the point class, and in particular this coefficient ring for our quantum product star V. I should have said the...

关于 CP2 中亏格零的 Gromov–Witten 不变量。所以，M 的上同调只有三个生成元，单位元、超平面类，以及点类的 Poincaré 对偶，特别是我们的量子乘积 ∗ V 的系数环。我本该说……

**[00:58:37–01:00:00]** §8 CP² 的大数量子上同调与乘法表 · 正文

> So this is called the big quantum cohomology. Contrast to the small quantum cohomology that we talked about previously. So here's our coefficient ring for our big quantum cohomology. So this one is dual to P, dual to U, dual to 1. And we suppose that the multiplication in our algebra.

所以这被称为大量子上同调。与我们之前谈过的小量子上同调相对。那么这是我们的大量子上同调的系数环。所以这个与 P 对偶，与 U 对偶，与 1 对偶。我们假设我们代数中的乘法。

**[01:00:00–01:01:43]** §8 CP² 的大数量子上同调与乘法表 · 正文

> So there's our coefficient ring. There are our generators of the cohomology of M. Suppose our multiplication table, partial multiplication table, looks like this. I'm going to mess this up if I don't follow my notes, but I should. So I'm going to explain why this coefficient is 1 in a second. So I'm just going to use these three.

所以这是我们的系数环。这是 M 的上同调的生成元。假设我们的乘法表，部分乘法表，看起来是这样。如果我不照我的笔记来，我会把它弄乱，但我应该照做。我马上会解释为什么这个系数是 1。所以我只用这三个。

**[01:01:43–01:02:46]** §8 CP² 的大数量子上同调与乘法表 · 正文

> big quantum multiplications. And so I should explain right away why this point class doesn't appear in these two multiplications and only appears with a one in this quantum multiplication. Sure, I can write. Oh, yes, it is, so this is always true. One can prove that by looking at, by an explicit geometric argument using holomorphic curves.

大量子乘法。所以我应该马上解释为什么这个点类不在这两个乘法中出现，而只在这个量子乘法中以 1 出现。当然，我可以写。哦，对，是这样的，所以这总是成立的。可以通过观察，通过一个使用全纯曲线的显式几何论证来证明。

**[01:03:16–01:03:58]** §8 CP² 的大数量子上同调与乘法表 · 正文

> So for P to be an output of a quantum multiplication, we would have to have alpha and beta, then a bunch of these, and then this remaining point would have to sweep out the point class. However, this point can move around all over this sphere, and in particular, whenever the sphere is non-constant, it is always going to sweep out something of dimension at least two.

所以要让 P 成为量子乘法的输出，我们就得有 alpha 和 beta，然后一堆这些，然后这个剩下的点必须扫出点类。然而，这个点可以在整个球面上到处移动，特别是，只要球面是非恒定的，它总会扫出至少二维的东西。


## §9 结合律关系与 CP² 计数不变量

**[01:04:13–01:05:30]** §9 结合律关系与 CP² 计数不变量 · 正文

> This can only happen if the sphere is constant. But now we know what constant spheres give rise to. They just give rise to the classical product, or intersection product, in which, of course, U cup U is P, U cup P is zero, P cup P is zero. Okay, so that explains this first column in the multiplication table.

这只有在球面是常值的时候才可能发生。但现在我们知道常值球面会产生什么。它们只会产生经典乘积，或者说交乘积，其中当然 U cup U 是 P，U cup P 是零，P cup P 是零。好，这样解释了乘法表中的第一列。

**[01:05:49–01:08:23]** §9 结合律关系与 CP² 计数不变量 · 正文

> associativity says if we cup u cup u then with p it's the same as u quantum cup product u quantum cup product p which means p plus a u plus b quantum cup product p it's the same as c u plus d which gives us e u plus f for p cup p a times u cup e and then b it's a multiple of the identity that just gives us B times P and on this side we get that so extracting the identity coefficients we get this relation F equals BC minus AD okay so what does this tell us about Gromov-Witten invariants so we're going to extract the well sorry first let me say

结合律说，如果我们将 u cup u 再与 p 做 cup，它跟 u 量子 cup 积 u 量子 cup 积 p 是一样的，也就是说 p 加 a u 加 b 量子 cup 积 p 跟 c u 加 d 是一样的，这给出 e u 加 f，对 p cup p，a 乘 u cup e，然后 b 是单位元的倍数，那只是给我们 B 乘 P，而这边我们得到那个，所以提取单位元系数我们得到这个关系 F 等于 BC 减 AD，好，那么这告诉我们关于 Gromov–Witten 不变量的什么，我们要提取，嗯抱歉，先让我说。

**[01:08:36–01:10:27]** §9 结合律关系与 CP² 计数不变量 · 正文

> Which Gromov-Witten invariants are we actually interested in on CP2? So the dimension of the moduli space is degree D genus 0 curves. One can compute it to be 6D minus 2. So if we're going to get a moduli space of curves which we can actually count, we need to put some point constraints, and we need 3D minus one point constraints to get a dimension zero moduli space which we can actually count. So we let ND be the number of genus zero curves with 3D minus one.

在 CP2 上，我们实际上对哪些 Gromov–Witten 不变量感兴趣呢？那么，模空间的维数，是次数为 D、亏格为 0 的曲线的……可以算出它是 6D 减 2。所以，如果我们想得到一个真能数出来的曲线模空间，就需要加一些点约束，而且需要 3D 减一个点约束，才能得到一个维数为零、我们真能数出来的模空间。所以我们令 ND 为带有 3D 减一个


## §10 系数提取与多项式展开

**[01:10:27–01:12:29]** §10 系数提取与多项式展开 · 正文

> marked points, constrained to lie on the point class, P, in degree D. Just to remind you of the notation, that's what these three things mean. So we're going to extract the T to the D, P to the 3D minus 1, minus 1, of this F equals BC minus AD. so recall this is this T is a Novikov parameter that keeps track of the symplectic area of our curves and this P corresponds to the point class P in our sort of extended coefficient ring here so F was the coefficient of the identity in quantum cup product of P with P so

标记点的、被约束落在次数 D 的点类 P 上的亏格零曲线数目。只是提醒一下记号，这三样东西就是这个意思。所以我们要提取 F 等于 BC 减 AD 里 T 的 D 次幂、P 的 3D 减 1 减 1 次幂的系数。那么回想一下，这里这个 T 是一个 Novikov 参数，用来记录我们曲线的辛面积，而这个 P 对应我们这里某种扩充系数环中的点类 P，所以 F 是 P 与 P 的量子杯积中单位元的系数，所以

**[01:12:30–01:13:26]** §10 系数提取与多项式展开 · 正文

> On the left-hand side, we get P, P. These are the inputs. These are little p's. This is a big P. This one here. I'll try and make them more different. I'll revert to Australian. That's how we write them. Maybe that'll help for this. So this is coefficient, and it should be zero.

在左边，我们得到 P，P。这些是输入。这些是小写 p。这是大写 P。这里这个。我会试着把它们写得更不一样些。我换回澳大利亚人的写法。我们就是这么写的。也许这对这个会有点帮助。所以这是系数，而且它应该等于零。

**[01:13:26–01:15:16]** §10 系数提取与多项式展开 · 正文

> 3D-1D. And the bars I'm putting to help you keep track of which ones in... Alright, we've lost the formula, so I'm putting the bars to remind you which ones are inputs and which are coming from the sort of Vs as parameters in this big quantum cup product. and now there's a difference between the angle brackets and these round bracket ones which is that this one was a Gromov-Witten invariant which lands in the coefficient field so maybe I should write that as a reminder so these angle brackets were the ones we originally defined as our Gromov-Witten invariants

3D-1D。我加的这些竖线，是帮你们看清楚哪些是……好了，我们把公式弄丢了，所以我加这些竖线来提醒你们，哪些是输入，哪些是作为参数从那些 V 来的——在这个大的量子杯积中。而现在，尖括号和这些圆括号之间有一个区别，就是这一个原来是一个取值在系数域中的 Gromov–Witten 不变量，所以也许我应该把它写下来作为提醒，那么这些尖括号就是我们最初定义为 Gromov–Witten 不变量的那些。

**[01:15:16–01:15:56]** §10 系数提取与多项式展开 · 正文

> The output is just a weighted count of curves. These were the ones where we dualized one of the guys in here and made it an output. And these gave us our operations which had this nice operadic structure to them. So this corresponds to the coefficient of t to the d, p to the that, 3d minus 1 plus 1.

输出只是一个对曲线的加权计数。这些是那种我们把这里面的其中一个对偶化、把它变成输出的情形。而这些给了我们那些具有漂亮 operad 结构的运算。所以这对应 t 的 d 次幂、p 的 3d 减 1 加 1 次幂的系数。

**[01:15:57–01:16:43]** §10 系数提取与多项式展开 · 正文

> times the identity in the big quantum cup product of P with P. We wanted the part that gave us the identity, so because we need to Poincare dualize to turn one of these guys in, this final guy into an output, we make it the point class, because that's dual to the identity, which we want to be our output here. So that's the coefficient of T to the D, P to the 3, D minus 1 plus 1.

乘以 P 与 P 的大量子杯积中的单位元。我们想要的是给出单位元的那部分，所以因为我们需要做 Poincaré 对偶，把这里其中一个、这最后一个，变成输出，我们就把它取成点类，因为它对偶于单位元，而这正是我们这里想要的输出。所以这就是 T 的 D 次幂、P 的 3D 减 1 加 1 次幂的系数。

**[01:16:43–01:17:41]** §10 系数提取与多项式展开 · 正文

> times the identity in this guy. That's this F. And that's equal to these two guys here, which are... So we're going to have to expand these two guys in powers of T and P and then do the formula for multiplying polynomials together. So we need to add up over D1 plus D2 equal to D. And what it's going to give us is zero...

乘以这个里面的单位元。那就是这个 F。而它等于这里这两个东西，它们是……所以我们得把这两个东西按 T 和 P 的幂展开，然后套用多项式相乘的公式。所以我们需要对 D1 加 D2 等于 D 求和。而它给我们的是零……

**[01:17:41–01:19:48]** §10 系数提取与多项式展开 · 正文

> 3d1 plus 1d1, and then this is going to be, I'll have to leave the thing with d2, over 3d2 minus 2 factorial. So that's bc, those coefficients there, and then minus, now we want a, which is the coefficient of u in u cup u. So we put u cup u as the input, and we want the p to the whatever power, so we put all these little p's in here, and then the output, Poincare dual to u is itself, so we put another u here, d1, and this guy corresponding to d over 3d2 minus 3 factorial. So that's what it means to extract this coefficient.

3d1 加 1d1，然后这会是，我得把带 d2 的那个东西留着，除以 3d2 减 2 的阶乘。所以那就是 bc，那里那些系数，然后减去，现在我们要 a，它是 u 与 u 的杯积中 u 的系数。所以我们把 u 与 u 的杯积作为输入，而我们要 p 的某次幂，所以把这些小 p 全都放进来，然后输出，u 的 Poincaré 对偶是它自己，所以我们在这里再放一个 u，d1，而这个东西对应 d 除以 3d2 减 3 的阶乘。所以这就是提取这个系数的意思。


## §11 除子公理与递归关系

**[01:19:48–01:21:53]** §11 除子公理与递归关系 · 正文

> from this equation okay so this is an equation in this coefficient ring of our big quantum cup product and equation equality of two elements and we're extracting this coefficient from that equation and now now we observe that if we put well maybe i can just draw a picture if we count some number of spheres with some number of marked points constrained to lie on a point class, and one of them constrained to lie on a divisor, it's the same as the degree times if you forgot this point U. So why is that? Because if you've got some holomorphic curve, it's always going to intersect your divisor in D points, where D is its degree.

从这个方程，好，这是我们的 大量子上杯积 的系数环中的一个方程，是两个元素相等的方程，我们从那个方程中提取这个系数，现在，现在我们注意到，如果我们放……嗯，也许我可以直接画一张图：如果我们数若干个球面，带有若干个标记点，其中一些被约束落在某个点类上，而其中一个被约束落在某个除子上，那就等于度数乘以——如果你忘掉这个点 U 的话。那么为什么是这样呢？因为如果你有一条全纯曲线，它总是会与你的除子相交于 D 个点，其中 D 是它的度数。

**[01:21:53–01:22:24]** §11 除子公理与递归关系 · 正文

> So it's the same as counting these guys together with a choice of whatever marked point lies on the divisor. And there are D choices where D is the degree. So the reason that's useful is because it means that these guys in here can be turned into things of this form with only P's as inputs. We just have to multiply by the degree every time we take a U outside.

所以这就等同于数这些家伙，并附带选择哪个标记点落在除子上。一共有 D 种选择，其中 D 是度数。所以这之所以有用，是因为它意味着这里的这些家伙可以转化为这种形式的东西，只以 P 作为输入。我们每次把一个 U 拿出来放到外面，只需要乘以度数就行。

**[01:22:25–01:23:39]** §11 除子公理与递归关系 · 正文

> This is called the divisor axiom, Gromov-Witten theory. So extracting what it means, the number of degree D curves through 3D minus 1 points is equal to the sum of these guys. So where did this come from? This was because over here, these two guys have two U's in them that we need to bring out the front. And each time we bring a U out the front here, we pick up the degree D1.

这在 Gromov–Witten 理论中被称为除子公理。那么提取它的含义，过 3D - 1 个点的度数为 D 的曲线数目等于这些家伙的和。那么这是从哪里来的呢？这是因为在这里，这两个家伙里面有两个 U，我们需要把它们拿到前面来。而我们每次把一个 U 拿到前面，就会得到度数 D1。


## §12 Kontsevich 递推与总结

**[01:23:39–01:24:21]** §12 Kontsevich 递推与总结 · 正文

> Here we've got two u's to bring out the front, so we get these two copies of d2. And then we have the second term there, which is minus 3d minus 4, 3d1 minus 1, d1 cubed, d2, nd1, nd2. So this is really nice because now we've got a recursion for nd in terms of lower degree curve counts.

这里我们有两个 u 要拿到前面，于是我们得到这两份 d2。然后我们有那里的第二项，是负的 3d 减 4，3d1 减 1，d1 的立方，d2，nd1，nd2。所以这真的很好，因为现在我们得到了 nd 用较低次数的曲线计数表示的递推关系。

**[01:24:25–01:25:42]** §12 Kontsevich 递推与总结 · 正文

> n1 equals one because that's the number of degree one curves through three times one minus one is two points that's exactly one line through any two points in the plane so this allows us to compute n2 equals one so that's number of degree two curves through five points in the plane there's one conic through any five generic points n3 equals 12, N4 equals 620, and so on. So this was due to Kontsevich, the Kontsevich recursion formula, and these numbers also, as I understand it, weren't known to arbitrarily high degree before he came up with this recursion. So the moral is that in these kinds of...

n1 等于 1，因为那是过三乘一减一等于两个点的次数为一的曲线数目，那恰好就是平面上通过任意两点的唯一一条直线，所以这让我们能计算出 n2 等于 1，也就是平面上过五个点的次数为二的曲线数目，通过任意五个一般位置的点的圆锥曲线有一条，n3 等于 12，N4 等于 620，依此类推。所以这是 Kontsevich 的功劳，是 Kontsevich 递推公式，而且据我所知，在他提出这个递推之前，这些数也不知道到任意高的次数。所以教训是，在这类……

**[01:25:43–01:26:13]** §12 Kontsevich 递推与总结 · 正文

> algebraic structures that come up in Gromov-Witten theory and in other places in mirror symmetry. Very often you have this big complicated algebraic structure but a lot of it can be reconstructed from a small part. So this is kind of the extreme case where just knowing one curve count in one degree gave you them in all degrees and it's also a theme of the rest of mirror symmetry.

……出现在 Gromov–Witten 理论以及镜像对称中其他地方的那些代数结构。很多时候你有一个庞大而复杂的代数结构，但其中很大一部分可以从一小部分重构出来。所以这算是某种极端情形：仅仅知道一个次数下的一个曲线计数，就能给出所有次数下的计数；这也是镜像对称其余部分的一个主题。

**[01:26:13–01:26:20]** §12 Kontsevich 递推与总结 · 正文

> we'll talk about later on. Okay, that's the end of my time so I'll stop there. Sure.

我们之后会讲到。好，我的时间到了，我就讲到这里。好的。
