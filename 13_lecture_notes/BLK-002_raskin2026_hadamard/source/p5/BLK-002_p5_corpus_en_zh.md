# Sam Raskin，Hadamard 讲座 2026（2026-03），几何 Langlands 的若干方面 · 第 5 讲（5/6）— 英中对照

英文＝转写纠错稿，中文＝对照讲义术语表（`glossary.tsv`，185 条冻结）译出，每块一行元数据。
听不清处以 `〔?〕` 标出。


## §5.2 范畴化的几何 Langlands 等价

**[00:00:00–00:01:19]** p18 · §5.2 · 题外

> How's it going, everyone? Any questions before we get into it? Could you tell more about the part where you said the derived Satake? Like how that's been seen with the derived Satake in the derived setting is encoded in the isomorphism, in AG, is that what you mentioned? Okay, what it's encoded in is the connection on AG. Okay. No, I won't say more about that, but I can give you references after the talk if you want. I can tell you what's available in the literature about that. Yeah, other questions? Okay. So today I want to start discussing the story in characteristic p.

大家怎么样？开始之前有什么问题吗？你能不能多讲讲你提到 derived Satake 的那部分？就是 derived Satake 在导出设定里是怎么被编码进同构里的，在 AG 里，你说的是这个吗？好。它被编码进的是 AG 上的那个联络。好。不，这个我不再多说了，不过如果你愿意，讲完之后我可以给你参考文献。我可以告诉你文献里关于这个都有什么。对，还有别的问题吗？好。那么今天我想开始讲正特征 p 里的这个故事。

**[00:01:25–00:02:47]** p18 · §5.2 · `thm:categorical-ultimate` · 引子

> So in other words, my ground field K is going to be, well I guess over F_p, an algebraically closed field of characteristic p, and sheaves is going to essentially always mean Q̄ℓ sheaves, and maybe sometimes I'll write E for Q̄ℓ, like on the first day. It's not recursive, it's just that my notation's bad. My handwriting's bad. Okay, so maybe the main background piece of knowledge to have here is the following theorem. I guess I need some generalities on categories for a second.

换句话说，我的基域 K 将会是——嗯，我猜是在 F_p 上、特征 p 的代数闭域，而「层」基本上永远指 Q̄ℓ 层，有时候我可能用 E 来表示 Q̄ℓ，就像第一天那样。这不是递归，只是我的记号不好。我的字也丑。好，那么这里需要的主要背景知识大概是下面这个定理。我猜我得先讲一会儿关于范畴的一般性东西。

**[00:02:48–00:04:02]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

> So my derived categories are DG categories over this field E. So they're enriched over chain complexes over E that admit all small colimits. So they're, so to say, big DG categories. As you've noticed, I work with all modules, not just some of them. And these are presentable. and here there's this convenient tensor product due to Lurie I guess building on the earlier works of Dillon in this setup and so this makes this world of DG categories into a symmetric monoidal category and you can do lots and lots of sort of slightly funny looking games

那么我的导出范畴是这个域 E 上的 DG 范畴。也就是说，它们富化于 E 上的链复形，并且容许所有小余极限。所以它们是，可以这么说，大的 DG 范畴。你们已经注意到，我用的是所有的模，不只是其中一部分。而且这些范畴是可表现的。这里有一个很方便的张量积，我猜是 Lurie 的，建立在此前 Dillon 的工作之上，就是在这个设定里；于是这就使 DG 范畴的这个世界变成一个对称幺半范畴，然后你就可以玩很多很多看起来有点古怪的把戏。

**[00:04:02–00:04:29]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

> The first time you see them, just based on the idea that this is a symmetric monoidal category. Sorry, Sam, a Q̄ℓ sheath is for you, by definition, a compactly generated category where the compact objects are the usual bounded wrapped category of constructible Q̄ℓ sheaths, or what is? Yes. Okay. So, let's say on affines. Yeah. On affines. Yeah. Okay, and then it's defined by descent.

第一次见到它们的时候，就凭着「这是一个对称幺半范畴」这个想法。抱歉，Sam，一个 Q̄ℓ 层对你来说，按定义就是一个紧生成范畴，其中的紧对象是通常的有界 wrapped 可构造 Q̄ℓ 层范畴，还是什么？对。好。那么，就说在仿射概形上。对。在仿射概形上。对。好，然后它由下降来定义。

**[00:04:29–00:05:09]** p18 · §5.2 · 题外

> descent in general. For stacks, okay. Yeah. star descent. It doesn't matter. It doesn't matter. Yeah, because they're smooth stacks. No, because they're smooth covers. Okay. Yeah, that's right. Maybe I'll... It's possible I'll sort of repeat that later in the talk, depending on how the day goes. But yeah, that's right, so... Like, for example, the category of sheaves on the point is Q̄ℓ vector spaces. The category of Zℓ sheaves for me on the point is like Zℓ modules.

一般的下降。对叠，好。对。star 下降。无所谓。无所谓。对，因为它们是光滑叠。不，因为它们是光滑覆盖。好。对，是这样。也许我会……我可能在讲座后面重复一下这个，取决于今天进行得怎么样。不过对，是这样，所以……比如，点上的层范畴就是 Q̄ℓ 向量空间。对我来说，点上的 Zℓ 层范畴就像是 Zℓ 模。

**[00:05:11–00:05:35]** p18 · §5.2 · `rem:proof` · 注

> I've given one example, but in some sense it's already a non-trivial example because there's a question of would it be quasi-coh of Spec Zℓ or quasi-coh of spoof Zℓ, and I'm saying it's quasi-coh of Spec Zℓ. Essentially that answers all such possible questions. Qℓ sheaves are contained in the Zℓ sheaves and it's the only reasonable thing you can do that has that property.

我举了一个例子，但某种意义上它已经是个非平凡的例子，因为这里有个问题：它是 Spec Zℓ 上的拟凝聚层，还是 Spf Zℓ 上的拟凝聚层？而我说的是 Spec Zℓ 上的拟凝聚层。这基本上回答了这一类所有可能的问题。Qℓ 层包含在 Zℓ 层里面，而这是你能做的唯一合理、并且具有那个性质的事情。

**[00:05:35–00:06:04]** p18 · §5.2 · `rem:proof` · 构造

> So things like ind-schemes, it should matter, right? Whether you use star or shriek. Yeah, and then of course I use shriek. Yeah, that's the whole motto in this business. But I'm not doing ind-schemes, I'm doing stacks. Okay, so like many people here know, you can discuss things like dualizability in the setup.

所以像 ind-概形这样的东西，那就有关系了，对吧？你究竟用 star 还是 shriek。对，当然我用 shriek。对，这就是这一行的全部格言。但我不做 ind-概形，我做叠。好，那么正如这里很多人知道的，在这个设定里你可以讨论对偶化性之类的东西。

**[00:06:14–00:07:20]** p18 · §5.2 · `rem:proof` · 构造

> Like in any monoidal category, I'm writing symmetric, but it doesn't matter. Well, it matters a little bit. It simplifies many things. You can just discuss dualizability here, and one of the main examples is that if C is compactly generated, so there's a corresponding kind of small category, then the corresponding dual category is the end category of the opposite category. So in the world of small categories, there's this nice operation of taking the opposite category, and in the world of big categories, the corresponding construction is called taking the dual category. So one good example of that to keep in mind is that if C is the category of A modules, then C dual, what this is telling you is it's the category of

就像在任何幺半范畴里一样——我写的是对称的，不过这不要紧。嗯，还是稍微有点要紧。它简化了很多东西。你在这里就可以讨论对偶化性，而主要的例子之一是：如果 C 是紧生成的，于是有相应的一种小范畴，那么相应的对偶范畴就是相反范畴的 Ind 范畴。所以在小范畴的世界里，有取相反范畴这个漂亮的操作；而在大范畴的世界里，相应的构造就叫做取对偶范畴。一个值得记住的好例子是：如果 C 是 A-模的范畴，那么 C 的对偶，这告诉你的就是它是……的范畴

**[00:07:20–00:08:31]** p18 · §5.2 · `rem:proof` · 构造

> If it's the category of left modules over a ring, then the C-dual is the category of right modules over the ring. And, for example, in this setup, there's sort of a unit object, a.k.a. an A-bimodule, and this unit object is just given by the object A, thought of as a bimodule, so that's, so to say, the coevaluation for the pairing, and then there's this other operation going to vect. And so this sends a bimodule M to M tensor over A tensor AOP with A, which is also generally called Hochschild homology, Hochschild's chains of A with coefficients in this bimodule M.

如果它是某个环上左模的范畴，那么 C 的对偶就是这个环上右模的范畴。而且，比如说，在这个设定里，有一种单位对象，又叫 A-双模，而这个单位对象就由对象 A 给出，把它看成双模；所以这可以说是这个配对的余赋值。然后还有另一个打到 vect 的操作。于是它把双模 M 送到 M ⊗_{A⊗A^OP} A，这也一般叫做 Hochschild 同调，就是 A 的 Hochschild 链，系数取在这个双模 M 中。

**[00:08:34–00:09:40]** p18 · §5.2 · `rem:proof` · 构造

> and so what this means is that given C which is dualisable and an endofunctor T from C to C you can form the trace of T which is a complex of vector spaces and explicitly you compute this just by sort of So this is what we call the coevaluation, the canonical, the sort of transpose of the identity. So to speak, you can think about things here as kind of like the difference between an endomorphism and just a matrix. This is kind of maybe the matrix.

所以这意味着：给定一个可对偶的 C，以及一个自函子 T: C → C，你可以构造 T 的迹，它是一个向量空间的复形；显式地算，你就是靠……那么这就是我们所谓的余赋值，那个典范的、可以说是恒等映射的转置。可以说，你可以把这里的东西想成自同态与单纯一个矩阵之间的差别。这大概就是那个矩阵。

**[00:09:40–00:10:22]** p18 · §5.2 · `rem:proof` · 注

> So this was the matrix of the identity. This is the matrix of t. And then you apply this evaluation, which is just sort of summing along the diagonal to get down to vect. And now you have a functor from vect to vect, which is, by definition, it has to be tensoring with some vector space. And the one it is is tensoring with the trace of t.

所以这个是恒等映射的矩阵。这个是 t 的矩阵。然后你作用这个求值，也就是沿着对角线求和，落到 vect 上。现在你就有一个从 vect 到 vect 的函子，而按定义，它必须是与某个向量空间作张量。而它所张量的那个，就是 t 的迹。

**[00:10:25–00:11:42]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

> In our setup, so we show the following. So this AGK RRV shows the following result. So the first thing is, so it's kind of an understanding of the duality theory for this Shv_Nilp. So Shv_Nilp, Bun_G. First of all, it satisfies a tensor product formula. So, in other words, if you tensor the category for G and for G, you get the category for G times G. Of course, you could do that for G and H, but I didn't. That's already a little bit surprising, right? Yeah, it's quite surprising. In general, for varieties like this, it would be far from being true. Yeah. Yeah. So, maybe...

在我们的设定里，我们证明下面这些。AGK RRV 证明了下面这个结果。那么第一件事是，这算是理解了 Shv_Nilp 的对偶理论。也就是 Shv_Nilp(Bun_G)。首先，它满足一个张量积公式。换句话说，如果你把 G 的范畴和 G 的范畴作张量，你就得到 G×G 的范畴。当然，你本可以对 G 和 H 这么做，但我没做。这已经有点令人惊讶了，对吧？对，相当令人惊讶。一般来说，对这样的簇，这会差得远。对。对。所以，也许……

**[00:11:44–00:12:52]** p18 · §5.2 · `thm:categorical-ultimate` · 注

> A general motto I can put on the side here is that structurally, in some sense, Shv_Nilp behaves like these sheaves on a maybe smooth, proper variety. So that kind of has obvious meaning in the case of GM. like I don't know a um there there are many there there are many uh results in this category but I don't know like some uniform I mean they all they all have kind of similar proofs um uh uh but but it can be a I don't know um a significant point um but for example Shv_Nilp satisfies uh invariance under

我可以在旁边放一条一般性的格言：从结构上说，某种意义上 Shv_Nilp 的行为就像某个或许是光滑、真簇上的那些层。所以这在 GM〔?〕的情形里有显然的意义。就像我不知道，呃，这个范畴里有很多很多结果，但我不知道有没有某种统一的……我是说它们的证明都多少类似，嗯，呃，呃，但这可能是个，我不知道，嗯，重要的一点。嗯，但比如说 Shv_Nilp 满足在……之下的不变性

**[00:12:52–00:13:48]** p18 · §5.2 · 题外

> extension of the algebraically closed field. That's also not something which is kind of typical for any sort of elliptic. Nothing is obvious. Yeah. So you're saying not even wild ramification of any kind interferes. Yeah, that's, I mean, that's what the theorem says. So there's also, there's, Well, again, in the platonic ideal of this talk, we could get to a place where wild ramification does interfere, but not with these sorts of results. There's a theorem in characteristic zero, which is that every object of Shv_Nilp has regular singularities, so that's also consistent with what you're saying. It's also proved in this AGK-RRV series, again, using the same circle of ideas. Is that a series or a single long paper?

代数闭域的扩张。这也不是随便哪类椭圆〔?〕都典型会有的性质。没有什么东西是显然的。对。所以你是说，连任何形式的野分歧都不会干扰。对，那是……我是说，定理就是这么说的。所以还有，还有……嗯，再说一次，在这场讲座的柏拉图式理想里，我们本可以走到野分歧确实会干扰的地方，但不是在这些结果上。特征零有一个定理，说的是 Shv_Nilp 的每个对象都有正则奇点，所以这也和你说的一致。它也是在这个 AGK-RRV 系列里证明的，同样用了同一圈想法。那是一个系列，还是一篇单独的长论文？

**[00:13:48–00:14:49]** p18 · §5.2 · `thm:categorical-ultimate` · 注

> there's a single long paper and then there's two more papers which are maybe like yeah reasonable length by yeah the second thing but yeah that's exactly right so like what is this theorem saying concretely it's saying that If you take an object on the sheaves of Bun_G times Bun_G with the prescribed singular... Okay, what's the difference between these sorts of categories? So these are basically sheaves that can be resolved by box products of sheaves on the product. That's what this looks like explicitly. And so this is saying concretely that every sheaf on Bun_G times Bun_G with nilpotent times nilpotent singular support can be resolved by box products. That's like...

有一篇单独的长论文，然后还有两篇论文，大概是，对，长度合理，嗯，第二样东西。不过对，完全正确。那么，这个定理具体在说什么？它在说：如果你在 Bun_G×Bun_G 的层上取一个对象，带有指定的奇异……好，这些范畴之间的差别是什么？所以这些基本上就是能被积上的层的箱积（box product）消解的层。这就是它显式看起来的样子。所以这具体是在说：Bun_G×Bun_G 上每个带有幂零×幂零奇异支撑的层都可以由箱积来消解。那就像是……

**[00:14:50–00:16:06]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

> It's a subtle statement, and if you think seriously about these things, it fails in many analogous situations, but the theorem is that miraculously it works here. The second thing is that there exists a canonical self-duality of this category, Shv_Nilp, with coevaluation given by the formula Shv_Nilp and Bun_G, tensor, Shv_Nilp. By the way, maybe I can make one comment, at least for Dustin, about what kind of thing goes into this theorem. So one of the main structural results about this category, this is sort of the one place where we really, really, really use the description in terms of singular support and not this like Hecke kind of property that I said.

这是一个微妙的陈述，如果你认真思考这些事情，它在许多类似的情形下都不成立，但定理说，它在这里奇迹般地成立。第二件事是，这个范畴 `Shv_Nilp` 存在一个典范的自对偶性，其余赋值由公式 `Shv_Nilp`、`Bun_G`、张量、`Shv_Nilp` 给出。顺便说一句，也许我可以至少为 Dustin 作一点评论，讲讲是什么类型的东西进入了这个定理。那么，关于这个范畴的主要结构结果之一是——这大概是唯一一处我们真的、真的、真的用到按奇异支撑给出的描述、而不是我说的那种 Hecke 性质的地方。

**[00:16:06–00:16:40]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

> is the statement that this category is generated by taking skyscraper sheaves at K points in Bun_G, let's say shriek skyscraper sheaves, if you like those things, and then applying spectral projectors to them. What's that? So acting that is categorized? That generates, and so this kind of, in some sense, makes this theorem obvious, because if you take the K points here, those really are box products, and then you apply spectral projectors and you'll end inside of this.

就是这样的陈述：这个范畴由以下方式生成——取 `Bun_G` 中 K 点处的摩天楼层，不妨说是 shriek 摩天楼层，如果你喜欢那种东西的话，然后对它们施加谱投影子。那是什么？那么，对那个作用就是范畴化了吗？这生成，所以这在某种意义上让这个定理变得显然，因为如果你取这里的这些 K 点，它们真的是 box 积，然后你施加谱投影子，你就会落到这个东西的内部。

**[00:16:40–00:18:24]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

> the subcategory. Yeah. Sorry, can you replace bulk G by bulk H? Then it's still true, yeah. Then it works, yeah. Yeah, in fact, you can replace... Yeah, okay. So in addition, yeah, so the coevaluation is given as follows. You map this to sheaves on Bun_G, no control on the singular support, just by the usual tensor product of sheaves, which I write as tensor star because of my evaluation. Thank you. With evaluation given by tensor product, followed by compactly supported cohomology of Bun_G. In other words, the shriek pushed forward to the point. But we can also say what the evaluation is.

这个子范畴。对。抱歉，你能把 `Bun_G` 换成 `Bun_H` 吗？那么它仍然成立，对。那么它就行得通，对。对，事实上，你可以换……对，好。所以此外，对，所以余赋值是这样给出的。你把这个映到 `Bun_G` 上的层，对奇异支撑不加控制，就是通过通常的层的张量积，我把它写成 tensor star，因为我这里的求值。谢谢。求值由张量积给出，接着取 `Bun_G` 的紧支撑上同调。换句话说，就是 shriek 前推到点上。但我们也可以说明求值是什么。

**[00:18:24–00:19:04]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

> The coevaluation is I apply, I take delta shriek of the constant sheaf in sheaves on bun G times bun G. Here there's an embedding, and I said before that there's an embedding with a right adjoint, which is given by, or the embedding has a right adjoint, and this is given by an explicit Hecke functor.

余赋值是：我取——我取 `Bun_G × Bun_G` 上的层里常层的 delta shriek。这里有一个嵌入，我之前说过有一个带右伴随的嵌入，它由……或者说这个嵌入有右伴随，而这由一个显式的 Hecke 函子给出。

**[00:19:11–00:20:30]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

> and this goes into this sheaves nilp times nilp on Bun_G and then I'm going to send that to this object which is embedding take the right adjoint of the embedding and apply it to this constant sheaf so in other words it's kind of you confused me but this sheaves nilp cross nilp Bun_G yeah um Again, part of the point being that this really lies inside of the tensor product. And let me just say out loud that there's an important point here, which is that when you do this right adjoint to the embedding, so that's some kind of spectral projector, that's some sort of explicit Hecke functor for Bun_G times Bun_G, but you're also free to do the corresponding Hecke functor along either factor, and you'll get the same object. So this is...

然后这进入 `Bun_G` 上的这个 `Shv_Nilp × Nilp`，接着我要把它送到这个对象：取嵌入的右伴随并把它作用到这个常层上。换句话说，这有点像——你把我搞糊涂了——但这个 `Shv_Nilp × Nilp` 在 `Bun_G` 上，对，嗯。再说一次，要点的一部分是，这确实落在张量积里面。让我大声说一句，这里有一个重要的点，就是当你做这个嵌入的右伴随时，那是某种谱投影子，是 `Bun_G × Bun_G` 的某种显式 Hecke 函子，但你也可以沿着任一个因子做相应的 Hecke 函子，而你会得到同一个对象。所以这是……

**[00:20:33–00:21:07]** p18 · §5.2 · 题外

> For some purposes, a not cost-effective description of the object. Yeah, so let me just also kind of make a remark. Did you say a not cost-effective description or a cost-effective description? Not completely cost-effective. I could have put Nilp along one factor and not the other, applied the right adjoint, and I would actually get the same object. Oh, okay, so that's a more cost-effective description.

对某些目的来说，这是该对象的一个不经济的描述。对，那么我也稍微作一点评论。你是说一个不经济的描述，还是一个经济的描述？不完全是经济的。我本可以只沿一个因子放 Nilp、另一个不放，取右伴随，而我其实会得到同一个对象。哦，好，那么那是一个更经济的描述。

**[00:21:07–00:22:08]** p18 · §5.2 · `rem:proof` · 注

> that's more cost effective, yeah so usually sheaves on some kind of reasonable stack or sheaves with some singular support on Y is a, so to say, Verdier self-dual with pairing which is very similar but it sends a pair of sheaves F and G to the cohomology of Y with coefficients in the Shriek tensor product of these two sheaves. So here, let me just remind that this is the diagonal pullback of the box product, whereas the star tensor product is the usual tensor product of sheaves. And so here, so this is sort of, this is, if you think,

那是更经济的，对。那么通常，在某种合理的叠上的层，或者 `Y` 上带某种奇异支撑的层，是所谓的 Verdier 自对偶的，配对这些非常相似，但它把一对层 `F` 和 `G` 送到 `Y` 的上同调，系数取这两个层的 shriek 张量积。所以这里，让我提醒一下，这是 box 积的对角拉回，而 star 张量积是通常的层的张量积。所以这里，这是有点像，这是，如果你想一想，

**[00:22:08–00:22:58]** p18 · §5.2 · `rem:proof` · 注

> So I was saying that this duality for categories exchanges kind of, at the level of small categories, it's just some contravariant, well, a self-duality is a contravariant equivalence between the small category and its opposite, well, that's a, okay, it's an equivalence between the small category and its opposite, instead of double negative, and That's what Verdier duality is, and if you unwind the way Verdier duality works, it's given by this pairing, which is star cohomology and the Schriek tensor product. And then there's this sort of funny feature of Shv_Nilp, which is that you can also take the star tensor product and the Schriek cohomology, and that actually is a well-behaved operation here, and yields the...

所以我说过，这个范畴层面的对偶性交换了某种——在小范畴的层面，它只是某个反变，嗯，一个自对偶性是小范畴与其相反范畴之间的反变等价，嗯，那是一个，好，它是小范畴与其相反范畴之间的等价，而不是双重否定。而这就是 Verdier 对偶性，如果你展开 Verdier 对偶性的运作方式，它由这个配对给出，也就是 star 上同调与 shriek 张量积。然后 `Shv_Nilp` 有这种有趣的特征，就是你也可以取 star 张量积与 shriek 上同调，而那在这里其实是一个性态良好的操作，并且给出……

**[00:22:58–00:23:30]** p18 · §5.2 · 题外

> actually yields a self-duality, which again is related to this model on top. I would have thought that usually also that is a self-duality. No. Well, I don't know. She's on a locally compact house for a space, that's true. Yeah. Okay. So what context exactly are you talking about here? I'm talking about a tall sheaves. A tall sheaves. Yeah. So you're saying in a tall sheaves it's not true that variability is implemented by the shriek pushforward of the star tensor product?

实际上给出一个自对偶性，这再次与顶上这个模型有关。我本来以为通常那也是自对偶性。不。嗯，我不知道。在局部紧 Hausdorff 空间上，那是对的。对。好。那么你这里说的究竟是什么语境？我说的是 étale 层。étale 层。对。那么你是说，在 étale 层里，〔?〕不是由 star 张量积的 shriek 前推来实现的？

**[00:23:30–00:24:31]** p18 · §5.2 · 题外

> That's correct. Yeah, it's implemented by the star pushforward of the Shriek tensor product. I mean... In principle, two things should be equivalent, but I've already dwelled. I mean, okay, this is just a side comment, but concretely I'm just saying the following, like, what's the Verdier dual? It's sort of the universal thing that receives a map like this. This is sort of the characterising.

对，是这样。对，它是由 shriek 张量积的 star 前推来实现的。我是说……原则上，两件事应该是等价的，但我已经在这上面停留过了。我是说，好，这只是一句旁注，但具体地说，我只是在说下面这件事：Verdier 对偶是什么？它是某种泛的东西，接收这样一个映射。这是它某种刻画性的

**[00:24:31–00:26:02]** p18 · §5.2 · `rem:proof` · 构造

> feature of it, which by duality is the same as kind of having a characterising map like this. And in general, if you have some DG category and it's dual, and you have some kind of compact object in C, and there's kind of some kind of abstract notion of D, the abstract notion of Verdier duality, let me just put this here, where I convert my compact object into an object here, And if you sort of think the way this works, this maps to the unit object inside of C tensor C check. The coevaluation maybe is what we've been calling it. That's the direction it goes in. So this is the coevaluation in the context of Verdier duality specifically. It's just, I don't know, somehow, like for me in the Betty context, the fact that you're saying it's closely related to the fact that it's like not a compactly generated category that you're talking about for that duality.

特征，而对偶地，这等同于有这样一个刻画性的映射。而一般来说，如果你有一个 DG 范畴，它是对偶的，你在 `C` 里有某种紧对象，并且有某种抽象的 D 的概念，即 Verdier 对偶的抽象概念，让我把这个写在这里，我把我的紧对象转换成这里的一个对象，而如果你想一想它是怎么运作的，这映到 `C ⊗ C^∨` 里的单位对象。余赋值也许就是我们一直叫的那个东西。它走的就是这个方向。所以这就是特别在 Verdier 对偶语境下的余赋值。这只是，我不知道，不知怎么的，对我来说在 Betti 语境里，你说它与这样一个事实密切相关：你为那个对偶所谈论的并不是一个紧生成的范畴。

**[00:26:02–00:27:29]** p18 · §5.2 · `rem:proof` · 注

> So it's a little... Dualizability will preserve sheaves that are constructible with respect to a reasonable stratification. Okay, let's just... Okay. Okay, so... So then there's a sort of, I think, important theorem from this business, which is that... Oh, I need to say slightly more words. Now let's suppose that my field is... F̄_q, and my x is defined over F_q. So in this case, let me recall that if you have some kind of stack over F_q, this carries a Frobenius endomorphism, just like all stacks over F_q do, and then this gives rise by base change.

所以这有点……对偶化性会保持那些相对于一个合理分层可构造的层。好，我们就……好。好，那么……那么从这件事情里有一个我认为重要的定理，就是……哦，我需要多说几句。现在假设我的域是……`F̄_q`，而我的 `X` 定义在 `F_q` 上。那么在这种情况下，让我回忆一下，如果你有 `F_q` 上的某种叠，它带有一个 Frobenius 自同态，就像所有 `F_q` 上的叠那样，然后这通过基变换给出

**[00:27:31–00:29:04]** p18 · §5.2 · `rem:concrete` · 构造

> to the geometric Frobenius from Y, which is by definition Y0 base change from F_q to F_q bar to itself. So this is the map which looks like raising to the Qth power in terms of raising each coordinate to the Qth power in coordinates. And this Y of F_q is going to be the fixed points under Frobenius. Let me just put phi. There's a theorem which is that there exists a canonical isomorphism from the trace of this Frobenius map, so you can normalise it however you like, for Bun_G, acting on this category of sheaves with nilpotent singular support. I wrote it differently over there. I wrote trace sub c.

从 `Y` 出发的几何 Frobenius，它按定义就是 `Y_0` 从 `F_q` 到 `F̄_q` 的基变换再回到自身。所以这是那个映射，它在坐标上看起来就像把每个坐标提升到 q 次幂。而这个 `Y(F_q)` 将是 Frobenius 下的不动点。让我写下 phi。有一个定理说，存在一个典范同构，从这个 Frobenius 映射的迹——所以你可以随便怎么归一化——对 `Bun_G`，作用在这个带幂零奇异支撑的层范畴上。我在那边写法不同。我写成了 trace 下标 c。

**[00:29:16–00:30:00]** p18 · §5.2 · `rem:concrete` · 定理

> There's just a canonical equivalence between this trace and the space of functions with finite support on G of F_q. So here I'm cheating slightly and writing the F_q-points. Well, this descends over F_q, and that's what I mean. And these are Q̄ℓ-valued functions.

这个迹与 `G(F_q)` 上具有有限支撑的函数空间之间只是一个典范等价。所以这里我稍微作弊，写成了 `F_q` 点。嗯，这个东西在 `F_q` 上下降，这就是我的意思。而这些是取值在 `Q̄ℓ` 的函数。

**[00:30:05–00:31:09]** p18 · §5.2 · 题外

> What's the story with the, this is a stack, so there are state levels or groups, but can you remind me of the structure of the F_q-points? Yeah, if you take BG, for example, then the Lang's isogeny says that the F_q-points of that are B of G of F_q. Okay, so that's why the Hochschild homology, there's no Hochschild homology in this statement because you've got characteristic zero coefficients. That's correct. I mean, in principle, you should, I mean, I didn't say anything about no Hochschild homology, but in fact, in particular, yeah, you've anticipated a remark I didn't make yet, which is, in particular, there's no

那……的故事是什么？这是一个叠，所以有稳定化子群，但你能提醒我 `F_q` 点的结构吗？对，比如你取 `BG`，那么 Lang 同源说它的 `F_q` 点是 `B(G(F_q))`。好，所以这就是为什么 Hochschild 同调——在这个陈述里没有 Hochschild 同调，因为你取的是特征零的系数。对，是这样。我是说，原则上你应该，我是说，我并没有说任何关于没有 Hochschild 同调的话，但事实上，特别地，对，你预判了一个我还没作的评论，就是，特别地，没有

**[00:31:10–00:32:15]** p18 · §5.2 · `rem:concrete` · 注

> Or you could say it was absorbed here. Did I say that? Yeah, yeah. OK. So if you worked with modular coefficients, I would expect this to work by just, I hope, more or less the same argument with some suitable refinements and dealing with many significant issues along the way, but that here you would have compactly supported cohomology. set. I mean, that's sort of what actually this whole thing naturally produces. The basic idea... Okay, so there's maybe, let me comment about two things about this. So, in the general trace formalism, if you're given some object F inside of C, which is compact, plus a self-map

或者你可以说它在这里被吸收掉了。我说过那个吗？对，对。好。那么如果你用 modular 系数来工作，我会期望这件事能行，就靠——我希望——大致相同的论证，只是要加上一些合适的细化，并且一路上还要处理许多重要问题，但在这里你会有紧支撑上同调。集合〔?〕。我是说，这差不多就是整个这套东西自然会产生出来的。基本想法……好，那么也许，让我就这件事评论两点。那么，在一般的迹形式化里，如果你给定 C 里的某个对象 F，它是紧的，再加上一个自映射

**[00:32:15–00:33:26]** p18 · §5.2 · `rem:concrete` · 构造

> from F to T of F, you, maybe slightly more convenient to put, you obtain a point which is called the class of F, or the trace, let me call it, the trace of alpha, which is the point inside of the trace of T. So here, this is a complex of vector spaces, but any complex of vector spaces has kind of an underlying, so to say, set, which only involves the truncation to degrees less than or equal to zero, the connective part of the complex. Or you could say this is a map from E into the trace.

从 F 到 T(F)，你——也许摆成一个稍微更方便的形式——你得到一个点，它叫做 F 的类，或者叫迹，让我这么叫吧，alpha 的迹，它是 T 的迹里的那个点。那么在这里，这是一个向量空间的复形，但任何向量空间复形都有一种底层的、可以这么说，集合，它只涉及截断到次数小于等于零的部分，也就是复形的连通部分。或者你可以说这是从 E 到迹的一个映射。

**[00:33:27–00:34:40]** p18 · §5.2 · `rem:concrete` · 定理

> So this is sort of the way these traces are designed, and so in our setup, you should think that this is given the sense of a sheaf on Bun_G, and this is with nilpotent singular support, to the corresponding function. So there's this idea of Grothendieck, that if you have a Wey sheaf on a variety that's a sheaf with an isomorphism to its Frobenius pullback, then there's a corresponding function which is obtained by taking traces of Frobenius, and this is supposed to be a kind of categorical enhancement of that, except it's not some general geometry. It's very particular to this situation of sheaves with nilpotent singular support. I think it would be very interesting to find.

所以这差不多就是这些迹被设计出来的方式。那么在我们的设定里，你应该认为这是把 Bun_G 上的一个层——并且是带幂零奇异支撑的层——送到相应的函数。那么有 Grothendieck 的这个想法：如果你在一个簇上有一个 Weil 层，也就是一个带有到它的 Frobenius 拉回的同构的层，那么就有一个相应的函数，它是通过取 Frobenius 的迹得到的；而这里应该是那件事的一种范畴化增强，只不过它不是某种一般的几何。它非常特定于带幂零奇异支撑的层这种情形。我觉得会非常有意思的是去找……

**[00:34:40–00:35:49]** p18 · §5.2 · `rem:concrete` · 注

> other situations in which this phenomenon holds, but so far I don't know any. Second remark is that basically if you sort of ignored this sort of right adjoint to the embedding above, the statement would be kind of obvious. So I'm saying if you just kind of Try to compute the trace by this diagram. So here you'd get delta shriek of the constant sheaf, then you'd be pulling it back along Frobenius, so you would get the pushforward of the constant sheaf along the graph of Frobenius, and then you would do this evaluation, and that would, by base change, exactly be producing the compactly supported cohomology of the F_q-points, which, as Dustin says, is just another name for the compactly supported functions.

其他这种现像成立的情形，但到目前为止我一个都不知道。第二点评论是：基本上，如果你差不多忽略掉上面那个嵌入的右伴随，那么这个陈述就会有点显然。我是说，如果你只是试着用这个图表去算迹。那么这里你会得到常值层的 δ_!，然后你会沿着 Frobenius 把它拉回，于是你就得到常值层沿 Frobenius 图像的推前，然后你会做这个求值，而那通过基变换，恰好会给出 F_q-点的紧支撑上同调，正如 Dustin 所说，那只是紧支撑函数的另一个名字。

**[00:35:49–00:37:04]** p18 · §5.2 · `rem:concrete` · 注

> and the problem is that that wasn't the coevaluation. There's this right adjoint to the embedding and so kind of the gap between this naive calculation or maybe let's say manipulation and the true one is handled using a theorem of Kang-Zhui, that the cohomology of Shtukas are locally constant, which are locally constant sheaves along the curve, which is itself proved kind of ultimately using manipulations with Lafforgue's excursion operators. So in other words, there's arithmetic input in some form that goes into the proof of this theorem. And what is the nature of the arithmetic input?

而问题在于，那不是余赋值。有嵌入的这个右伴随，所以这个朴素计算——或者也许让我们说，朴素操作——和真正的那一个之间的差距，是用 Kang-Zhui 的一个定理来处理的，即 Shtuka 的上同调是局部常值的，也就是沿曲线是局部常值层；而这个定理本身在根本上是通过对 Lafforgue 的 excursion 算子做操作来证明的。所以换句话说，有某种形式的算术输入进入了这个定理的证明。那么这种算术输入的本性是什么？

**[00:37:04–00:37:34]** p18 · §5.2 · 题外

> Is it weights, or is it... It's not weights, it was kind of the statement I just said, which is that... So the thing we need is that if you take... Okay, if you're given a bunch of representations of the group, there's something which is called the cohomology of Shtuka's attached to this data, so that's some sheaf on x to the i, where i was the indexing set, and the input that we need is that those sheaves are locally concentrated. Yeah, I got it, but what's the...

是权重吗，还是……不是权重，它差不多就是我刚才说的那个陈述，也就是……那么我们需要的事情是，如果你取……好，如果你给定这个群的一堆表示，就有某个东西叫做附着于这组数据的 Shtuka 的上同调，所以那是 x^i 上的某个层，其中 i 是指标集；而我们需要的那条输入是：这些层是局部集中（locally concentrated）的。对，我懂了，但那个是……

**[00:37:34–00:38:21]** p18 · §5.2 · `rem:proof` · 注

> How do you prove that? I mean, I guess there's a question of what's arithmetic or not arithmetic, but kind of... And also I think that there's an interesting question about whether one could rearrange the order of things, but what you're supposed to think is that those... Those Shtuka cohomologies themselves, for what it's worth, are the traces of Hecke operators, indexed by the same data, composed with Frobenius. So I would have thought it was a geometric thing, the fact that it kind of corresponds to the fact that the Hecke operators are locally constantly varied at points. Yeah, I don't know how to... You don't know a formal argument like that. I don't know a formal argument like that, that's right, yeah.

你怎么证明那个？我是说，我猜这里有个关于什么算算术、什么不算算术的问题，但差不多……而且我觉得还有一个有意思的问题，是能不能重新安排这些东西的顺序。但你应该认为的是，那些……那些 Shtuka 上同调本身，说起来，是 Hecke 算子的迹，由同样的数据指标化，再复合上 Frobenius。所以我本来会以为这是一件几何的事情，也就是说它差不多对应于这样一个事实：Hecke 算子在各个点是局部常值地变化的。对，我不知道怎么……你不知道那样的形式论证。我不知道那样的形式论证，没错，对。

**[00:38:21–00:39:16]** p18 · §5.2 · `rem:proof` · 注

> But you share the same field? I share the same field. Okay. I think, I mean, this was sort of conjectured for a while before that. But the input is kind of about the combinatorial structure of these Shtuka cohomologies. Well, like, Vincent Lafforgue and then... Song Jue managed to prove many things that you would kind of expect from those sorts of naive heuristics, but they take some work with these excursion operators, like finiteness properties of these cohomologies and different things. And you can't yet recover their workplace entries and provenience. So a posteriori, we recover all of their work, but it goes through this theorem. So if you blackbox this theorem, then there's a nice telling of the entire story.

但你们共享同一个域吗？我共享同一个域。好。我觉得——我是说，这件事在此之前有那么一阵子是被猜想过的。但那条输入差不多是关于这些 Shtuka 上同调的组合结构的。嗯，比如说，Vincent Lafforgue 然后……Song Jue 设法证明了许多你从那些朴素启发式里差不多会预期的东西，但它们要用这些 excursion 算子花点功夫，比如这些上同调的有限性性质之类的东西。而你还没法恢复出他们那些〔?〕条目和出处。所以事后（a posteriori）我们恢复了他们的全部工作，但它是通过这个定理走的。所以如果你把这个定理黑箱化，那么整个故事就有一个很漂亮的讲法。

**[00:39:16–00:40:19]** p18 · §5.2 · 题外

> but it's not actually from first principles because of that input. Other questions? Can you recall me how to get the element trace alpha? Sure! Let me do it on sideboard just for psychological reasons. So the first thing is that if you're given two functors, not necessarily adjoint, or it could just sort of be a bunch of functors indexed on a circle, then the trace of, if I get this right, as T is actually canonically isomorphic to the trace on TS, and like one way, just for what it's worth, what you can calculate is that

但它实际上并不是从第一性原理来的，因为有那条输入。还有别的问题吗？你能提醒我一下，怎么得到元素 alpha 的迹吗？当然！让我在黑板的边上做，纯粹出于心理上的理由。那么第一件事是：如果你给定两个函子，不一定伴随，或者也可以只是圆上指标化的一堆函子，那么——如果我记对了的话——ST 的迹实际上典范同构于 TS 的迹，而且，说起来，其中一种方式，你能计算的是……

**[00:40:22–00:40:52]** p18 · §5.2 · `rem:proof` · 构造

> Okay, is it a believable statement? Yeah. Okay, great. So then, once you have that, the general setup goes as follows. So suppose you have a functor, let me call it F now, from C to D, and suppose it has a right adjoint, but it's a right adjoint in sort of the world I'm working in, which is categories with colimits, so I assume the right adjoint commutes with colimits also.

好，这个陈述可信吗？对。好，很好。那么，一旦你有了那个，一般的设定是这样的。那么假设你有一个函子，现在我把它叫做 F，从 C 到 D，并假设它有一个右伴随；但这是在我所工作的那种世界里的右伴随，也就是带余极限的范畴，所以我假设这个右伴随也与余极限交换。

**[00:40:53–00:41:23]** p18 · §5.2 · `rem:proof` · 构造

> And suppose that C carries an endofunctor T and D carries an endofunctor S. Sorry for the inconsistent notation. And let me just suppose that these are intertwined by F and G, although I'll get the direction correct. OK, let's imagine for a second they're intertwined, and then I'll get the direction correct as we go along. So in this case, I claim that there's an induced map from the trace of T.

并且假设 C 带有一个自函子 T，D 带有一个自函子 S。抱歉记号不一致。然后让我先假设它们被 F 和 G 交织，尽管我会把方向弄对。好，我们先想象一下它们被交织，然后我们边走边把方向弄对。那么在这种情况下，我断言有一个诱导映射，从 T 的迹……

**[00:41:23–00:42:28]** p18 · §5.2 · `rem:proof` · 构造

> to the trace of S. So this is a construction. I'll give this map. And what is it? So just by functoriality, this maps to the trace of T, and then I first do F, and then do G. Let me just... Yeah, that seems like it'll work. And now this is... the same as the trace if I do FTG by this cyclicity of traces and so yeah now I'll get my data right so I want FT to map to what S should go here and then F goes here so I want this to map to the trace of SFG so that's my that's my intertwining property and and now this maps

到 S 的迹。那么这是一个构造。我会给出这个映射。它是什么呢？那么仅仅由函子性，这映到 T 的迹，然后我先做 F，再做 G。让我……对，那样看起来能行。而现在这是……如果我做 FTG，由迹的这种循环性，它和迹是一样的；于是对，现在我要把我的数据弄对，所以我想要 FT 映到——S 应该在这里，然后 F 在这里——所以我想要这个映到 SFG 的迹，那就是我的、那就是我的交织性质；然后现在这映到……

**[00:42:28–00:43:01]** p18 · §5.2 · `rem:proof` · 注

> because FG maps to the unit, to the trace of S. So this is the sort of basic functoriality of traces. And let's see, who knows which, this is probably an endofunctor of, yeah, of D. This is the basic functoriality of traces. And now the idea is that if you have a compact object, and so you're mapping from fact into, okay, let me call it D just to be slightly consistent. No, C.

因为 FG 映到单位，到 S 的迹。所以这就是迹的那种基本函子性。然后让我们看看，谁知道是哪个，这大概是……的一个自函子，对，是 D 的自函子。这是迹的基本函子性。那么现在的想法是，如果你有一个紧对象，于是你从 F 映射到……好，让我把它叫作 D，只是为了稍微一致一点。不，C。

**[00:43:01–00:44:20]** p18 · §5.2 · `rem:proof` · 构造

> so if this object is compact that's the same as this functor admitting a right adjoint and then what I'm going to do is equip this with the endofunctor that's the identity in this case the trace I get is E in this case I have this endofunctor T and this theta of the lax natural transformation so this was my functor F and I had F and then the identity so that's just So I don't know if this is maybe eta. No, it was alpha before. Then this map alpha just amounts to a map like this. That's the sort of natural transformation that I want, up to the hugely inconsistent notation. Sorry. But yeah. So yeah. Trace of identity for fact to the trace of over here. So how about non-compact objects? For example, non-compact ratio.

所以如果这个对象是紧的，那就等同于这个函子承认一个右伴随；然后我要做的是给它配上那个是恒等的自函子，在这种情况下我得到的迹是 E，在这种情况下我有这个自函子 T，以及这个 lax 自然变换的 theta，所以这是我的函子 F，我有 F 然后是恒等，所以那就只是……所以我不知道这个是不是也许是 eta。不，之前它是 alpha。那么这个映射 alpha 就只是相当于这样一个映射。那就是我想要的那种自然变换，尽管记号极度不一致。抱歉。但对。所以对。从 F 的恒等的迹，到这边这个的迹。那么非紧的对象呢？比如非紧的〔?〕。

**[00:44:21–00:45:17]** p18 · §5.2 · 题外

> They don't, yeah, they don't, well, so for example, if you took the constant sheaf, it doesn't give you a function with finite support. So, yeah, there's something, it doesn't fall into the formalism. So, it's very, very related to what we were discussing yesterday, just privately. I mean, you know, this is a theorem. The trace of the endofunctor is compactly supported functions, specifically. And that, if you think about what compact objects on Bun_G are, they're all shriek extended from some quasi-compact open. And when you do this shriek extension, that tells you that the corresponding function has support only in that quasi-compact open, which corresponds to a finite set.

它们不，对，它们不，嗯，那么比如说，如果你取常值层，它不会给你一个具有有限支撑的函数。所以，对，有点问题，它落不进这个形式化里。所以，这与我们昨天私下里讨论的东西非常非常相关。我是说，你知道，这是一个定理。这个自函子的迹是紧支撑函数，具体来说。而那——如果你想想 Bun_G 上的紧对象是什么，它们全都是从某个拟紧开集做上叹号扩张得来的。而当你做这个上叹号扩张时，那就告诉你相应的函数只在那个拟紧开集里有支撑，而它对应一个有限集。

**[00:45:18–00:46:55]** p18 · §5.2 · `thm:LG` · 引子

> So there's some parallel between that compact support and the actual compact objects on Bun_G, which I think is kind of cool. Other questions? Okay, so I guess I want to discuss the sort of spectral counterpart now, which is more straightforward. So... Okay, so this... So... For X defined over F_q as before, again, I have this Frobenius map from X to X, and this gives rise to a Frobenius map, I don't know, call it FROB, from LocSys_restricted of X to LocSys_restricted of X, which is actually an isomorphism.

所以那个紧支撑和 Bun_G 上真正的紧对象之间有那么点平行之处，我觉得这挺酷的。还有别的问题吗？好，那我想现在来讨论谱的那一侧对应物，那个更直接一些。那么……好，那么这个……那么……对于像之前那样定义在 F_q 上的 X，同样，我有这个从 X 到 X 的 Frobenius 映射，它给出一个 Frobenius 映射——我不知道，就叫它 FROB——从 X 的 LocSys_restricted 到 X 的 LocSys_restricted，而它其实是个同构。

**[00:46:57–00:48:12]** p18 · §5.2 · `thm:LG` · 构造

> because pullback along this map is an isomorphism for the category of étale sheaves. Yes, I defined it in the first lecture. No, it's all good. Okay, let me say one more word. You should think of it as just the stack of local systems on this geometric curve X. But it has many connected components. That's the only thing. Ah, this thing. Yeah, yeah, yeah. But you didn't say which components. But there's nothing other than restricted in this context, right? Right. If you were over C, there would be another option. But here you can only do restricted. Right. Yeah. But what was the definition of Alice?

因为沿着这个映射的拉回对 étale 层的范畴来说是个同构。对，我在第一讲里定义过它。不，都没问题。好，我再说一句。你该把它就想成这个几何曲线 X 上的局部系统叠。但它有很多连通分支。就这么一点。啊，这个东西。对，对，对。但你没说是哪些分支。但在这个语境里除了 restricted 没别的可选，对吧？对。如果你在 C 上，那会有另一个选项。但在这里你只能做 restricted。对。是。但 lisse 的定义是什么来着？

**[00:48:12–00:49:21]** p18 · §5.2 · `thm:LG` · 定义

> Let me answer that in just one moment, okay? Yeah. I'll just finish the thought. So in this context, we define the stack of arithmetic local systems to be the Frobenius fixed points inside of this LocSys_restricted. And so this is equal to the stack of restricted local systems plus an isomorphism with their Frobenius twist. And this is also sort of, you can roughly think of this as the stack of representations of the Weil group of x into this G∨ of Q̄ℓ. Yeah, it's exactly that. But I guess maybe this is a difference between the two of us. For me, this isn't quite a formula S-points points.

我马上就回答那个，好吗？对。我先把思路讲完。那么在这个语境里，我们把算术局部系统的叠定义为这个 LocSys_restricted 里面的 Frobenius 不动点。于是它就等于受限局部系统的叠，再加上一个与它们的 Frobenius 扭转同构的数据。而且这大概也——你可以粗略地把它想成 X 的 Weil 群到 Q̄ℓ 的这个 G∨ 里的表示叠。对，正是那个。但我想也许这是我们俩之间的一个分歧。对我来说，这并不完全是一个关于 S-点的公式〔?〕。

**[00:49:22–00:50:32]** p18 · §5.2 · 题外

> Oh, because you don't buy condensed stuff? It's not that I don't buy condensed stuff. It's just in this particular context, it's not the language I use for it. Yeah, so just a quick reminder is that if you have S mapping to spec A, Then the definition was that a map from S, well, maybe let me just say it in general, if S is a test scheme, then a map from S into this LocSys_{G∨} restricted was by definition the same thing as a functor from rep G∨ into this category called lisse sheaves on X, tensor, quasi-coh of S.

哦，是因为你不买凝聚态那套东西吗？不是我不买凝聚态那套东西。只是在这个特定的语境里，那不是我用的语言。对，那么快速提醒一下：如果你有 S 映射到 Spec A，那么定义是，从 S 出发的映射——嗯，也许我就一般地说吧，如果 S 是一个测试概形，那么从 S 到这个 LocSys_{G∨} restricted 的映射，按定义就等于一个从 rep G∨ 到「X 上的 lisse 层 ⊗ S 的 quasi-coh」这个范畴的函子。

**[00:50:32–00:52:24]** p18 · §5.2 · `thm:LG` · 定义

> So this was supposed to be symmetric monoidal, and then there was this just silly condition that it should be right, t-exact. And this LocSys_arith is similar, but you should use these sort of lisse sheaves on x instead, which are the data of lisse sheaves plus the data of an isomorphism with the Frobenius pullbacks, which is the category of continuous representations of a group of X. Did that answer your question? Yep. So there are some general formulas here that are sort of easy. So if Y is a sufficiently nice stack with an endomorphism

所以这本来应该是对称幺半的，然后还有这个——就是个傻乎乎的条件——它应该是，对，t-正合的。而这个 LocSys_arith 类似，但你得改用 X 上这类 lisse 层，也就是 lisse 层的数据加上一个与 Frobenius 拉回同构的数据，这也就是 X 的某个群的连续表示的范畴。这回答你的问题了吗？对。那么这里有一些一般性的公式，算是比较容易的。所以如果 Y 是一个足够好的叠，带一个自同态

**[00:52:25–00:53:28]** p18 · §5.2 · `thm:LG` · 定理

> and let's say this is over my field E then the trace of phi upper star acting on the category of quasi-coherent sheaves on Y turns out to be the space of functions on the fixed points of Y maybe it looks a little bit intimidating or something but you just do the manipulation I guess this quasi-co of Y Actually, we wrote it before. The quasi-coh of Y is self-dual, where the evaluation is tensoring two sheaves and taking global sections, and then delta lower star of O is the coh unit, and so if you just kind of run the commutative diagram and do base change, you get this statement. And similarly, if you compute the trace on IndCoh, and here the natural functor is upper shriek, then this is actually global sections of the fixed points with coefficients in its dualising sheaf.

并且设这是在域 E 上，那么 φ^* 作用在 Y 上拟凝聚层范畴上的迹，结果就是 Y 的不动点上的函数空间——也许看起来有点吓人什么的，但你只要做那个操作就行了，我猜。这个 Y 的 quasi-co……其实我们之前写过。Y 的 quasi-coh 是自对偶的，其中求值是把两个层张量起来再取整体截面，然后 O 的 δ_* 是余单位，所以你只要跑一下交换图、做基变换，就得到这个陈述。类似地，如果你在 IndCoh 上算这个迹，而这里自然的函子是上叹号（upper shriek），那么这其实是不动点上以其对偶化层为系数的整体截面。

**[00:53:29–00:55:09]** p18 · §5.2 · `thm:LG` · 定理

> So it turns out, so this is due to Beraldo, Lin, and Reeves, that if you take this functor from IndCoh-Nilp on LocSys_restricted to itself, this gives rise to an isomorphism on Frobenius traces. You end up with the following, so restricted geometric Langlands over F̄_q then implies that the space of unramified automorphic forms is actually isomorphic to global sections of the stack of arithmetic local systems with coefficients in its dualising sheaf.

结果是这样——这归功于 Beraldo、Lin 和 Reeves——如果你取从 LocSys_restricted 上的 IndCoh_Nilp 到它自身的这个函子，它在 Frobenius 迹上给出一个同构。你最终得到下面这个：F̄_q 上的受限几何 Langlands 于是蕴含无分歧自守形式的空间其实同构于算术局部系统叠以其对偶化层为系数的整体截面。

**[00:55:10–00:56:14]** p18 · §5.2 · `thm:LG` · 注

> Let me make a remark. So if you take, I mean, this is just a weird way of thinking about it, but this embedding gives rise under these Frobenius traces to a map, really O, let me just say it at the level of sheaves, from this stack O to omega, which you should think of as almost an isomorphism. And then what you're supposed to think is that kind of like the naive statement of arithmetic Langlands might say that some sort of space of automorphic functions is the same as as I mean if you thought like eigenfunctions are the same as some kinds of local systems maybe semi-simple local systems then you might think that

让我做个评注。那么如果你取——我的意思是，这只是一种古怪的思考方式——但这个嵌入在这些 Frobenius 迹下给出一个映射，其实是 O，我就直接在层的层面说吧，从这个叠上的 O 到 omega，你该把它想成几乎是个同构。然后你该想的是，有点像算术 Langlands 的天真陈述可能会说，某种自守函数空间等同于——我的意思是，如果你以为本征函数等同于某种局部系统，也许是半单局部系统，那你可能会想

**[00:56:14–00:57:01]** p18 · §5.2 · `rem:concrete` · 注

> that actual automorphic forms are something like functions on the space of arithmetic local systems, on the space of Langlands parameters. And those kinds of things, always there's a little bit of devil in the details, and you should think that the difference between O and omega is expressing the subtleties of the Langlands program, which I'm hoping we'll discuss more tomorrow.

真正的自守形式有点像算术局部系统空间上的函数、Langlands 参数空间上的函数。而这类东西，细节里总是藏着点魔鬼，你该认为 O 与 omega 之间的差别正是在表达 Langlands 纲领的那些微妙之处，我盼着明天我们能多讨论一些。

**[00:57:01–00:58:19]** p18 · §5.2 · `rem:concrete` · 注

> Dennis always likes to say that if you ask a caveman what the Langlands program says, it would say, the caveman would say that automorphic forms are the same as functions on LocSys_arith. Yeah, and I guess I also, okay, I want to mention a couple things. So first of all, I think that Xinwen Zhu conjectured this independently and by related but different reasoning came up with the same thing but I think that this assertion that the isomorphism comes from is secondary to geometric Langlands is you know something in our work and the other thing I want to say is that

Dennis 总喜欢说，如果你问一个穴居人 Langlands 纲领说的是什么，他会说——那个穴居人会说，自守形式等同于 LocSys_arith 上的函数。对，还有我想我也——好，我想提几点。首先，我认为 Xinwen Zhu 独立地猜到了这个，并且通过相关但不同的推理得出了同样的东西；但我认为，说这个同构来自……这个断言相对于几何 Langlands 是次要的〔?〕，你知道，这是我们工作里的某个东西；另外我想说的是

**[00:58:20–00:59:18]** p18 · §5.2 · `rem:concrete` · 注

> For me, there's always kind of a big mystery of what does Global Langlands actually say? Maybe it's like a heretical thing to say on camera. But the usual assertions of Global Langlands, especially for general reductive groups, are You have the feeling that something's missing, always. There should be a statement which works one group at a time, for example, rather than working with functoriality, and also what you really want to be describing is not an abstract automorphic representation, which is the kind of thing, like an abstract representation of the adele group that is automorphic. That's somehow the only thing that you can probe.

对我来说，一直有个很大的谜：整体 Langlands 到底说了什么？也许在镜头前说这话有点像异端。但整体 Langlands 的通常断言，尤其是对一般约化群，是——你总觉得少了点什么，总是如此。应该有一个一次只对一个群起作用的陈述，比如说，而不是跟函子性打交道；而且你真正想描述的不是一个抽象的自守表示——那种东西，像是 adele 群的某个抽象表示，而它是自守的。那不知怎么地是唯一你能探测的东西

**[00:59:18–01:00:31]** p18 · §5.2 · `rem:concrete` · 注

> using local Langlands, but it's not what you want. What you want is an actual sub-representation of automorphic forms or even better is just to describe the space of automorphic forms itself. And so this is a conjecture that has that virtue. Okay, and so now I want to discuss Okay, questions? So now, from this point of view, given a closed Q̄ℓ point of the LS algorithm, you get, thanks to this dualising sheaf, you get a map of Q̄ℓ to that little space, and that was, that gives you the corresponding automorphic form. So, you have to be a little, yeah, there's many, many subtleties, right?

用局部 Langlands 来探测，但那不是你要的。你要的是自守形式的一个真正的子表示，或者更好，就是直接描述自守形式的空间本身。所以这是一个有这个优点的猜想。好，那么现在我想讨论——好，有问题是吗？那么现在，从这个观点看，给定 LS_arith〔?〕的一个闭 Q̄ℓ 点，你得到——多亏了这个对偶化层——你得到一个从 Q̄ℓ 到那个小空间的映射，而那曾——那就给出相应的自守形式。所以，你得稍微——对，有非常非常多的微妙之处，对吧？

**[01:00:32–01:01:49]** p18 · §5.2 · `rem:concrete` · 注

> So the place that that kind of logic works really well is if you have an isolated point of locus where this holds, which is kind of automatic at those sorts of isolated points. But the point is there's some covariance, contravariance stuff that's happening. So usually if you just have a point of locus, or if you have a point of a stack you don't get like a you're trying to take the delta function at that point right which doesn't really make good sense in algebraic geometry if you have a one-dimensional variety or higher dimensional it's not a point but but that's sort of related to the idea again that if you have like a reducible local system if you have a reducible local system like let's say you have a semi-simple local system you would expect that

所以那种逻辑真正好用的地方，是当你有一个 locus 的孤立点、在那里这成立——在那类孤立点上这算是自动的。但关键是这里有某种协变、反变的玩意儿在起作用。所以通常如果你只有一个 locus 的点，或者你有一个叠的点，你得不到一个——你是想在那个点取 δ 函数，对吧，而这在代数几何里其实没什么好意义：如果你有一条一维簇或更高维的，它不是一个点；但这又跟那个想法有关：如果你有一个可约的局部系统，比如假设你有一个半单的局部系统，你会期望

**[01:01:49–01:02:20]** p18 · §5.2 · 题外

> The corresponding, like, maybe function, if there were such a thing, to be given by some kind of Eisenstein series, which wouldn't have compact support. Ah. Ah. I see, I see, I see. So let's say we take an isolated point in this. Yeah. So then it still might have a stabiliser. So then you're getting that... So then you have some... Okay, the stock of your omega at that point is just...

对应的，比如说，函数——如果有这么个东西的话——会由某种 Eisenstein 级数给出，而它不会有紧支撑。啊。啊。我明白了，我明白了，我明白了。那么假设我们在这取一个孤立点。对。那么它可能仍然有一个稳定化子。那么你就得到……那么你就有某个……好，你的 omega 在那个点的茎就只是……

**[01:02:20–01:02:50]** p18 · §5.2 · `rem:concrete` · 注

> scalars. But then there is some action of a big group action that has to be trivial or what? Am I confusing myself? You're confusing yourself. I mean, again, I have characteristic zero coefficients here, so that stabiliser is going to be like a finite group. It's not going to change anything. Stabiliser is a finite group. So you're taking functions on the classifying stack of a finite group. Right. Am I taking that? Yeah.

纯量。但那样的话有某个大群的群作用，它必须平凡还是怎么的？我是不是把自己搞糊涂了？你把自己搞糊涂了。我的意思是，再说一次，我这里系数是特征零的，所以那个稳定化子会是个有限群。它不会改变任何东西。稳定化子是有限群。所以你是在取一个有限群分类叠上的函数。对。我是在取那个吗？对。

**[01:02:50–01:03:53]** p18 · §5.2 · `rem:concrete` · 注

> Okay, right, so the action is trivial and you're not really seeing, the group isn't really playing any role. It's not playing any role here. Right, okay. Irreducible local systems are isolated. Sorry, but then for every such isolated point you are getting a canonical direct sum and one-dimensional direct sum and a... On the right-hand side, and therefore the left-hand side. Yes. Okay. And this is the Hecke eigensheaf. No, eigensheaf, eigen-function. Yeah. Yeah, exactly. Right. Yeah. Is there a local-global compatibility statement? Steeper to raise big ones. Absolutely. So this has an action.

好，对，那么这个作用是平凡的，你其实并没有看到什么，这个群并没有真正起任何作用。它在这里不起作用。对，好。不可约局部系统是孤立的。抱歉，但那么对每个这样的孤立点，你都会得到一个标准的直和，以及一维的直和，还有一个……在右边，因此也在左边。是的。好。而这就是 Hecke 特征层。不，特征层，特征函数。对。对，正是这样。对。对。有没有一个局部—整体相容性的陈述？〔?〕绝对有。所以这上面带一个作用。

**[01:03:53–01:04:23]** p18 · §5.2 · `rem:concrete` · 构造

> of what's called the excursion algebra. So this was defined by Vincent Lafforgue. So it's some kind of... It receives a map from the Hecke algebra, the tensor product of all the spherical Hecke algebras. One convenient way to think about what it is, you can take this as a definition, is it's just the space of global functions on LocSys_arith with coefficients in O. And this side obviously has an action of that excursion algebra of global functions.

这就是所谓的 excursion 代数。这是 Vincent Lafforgue 定义的。所以它是某种……它接收一个来自 Hecke 代数的映射，也就是所有球 Hecke 代数的张量积。一个方便的理解方式——你可以把这当作定义——就是：它就是 LocSys_arith 上以 O 为系数的整体函数空间。而这一边显然带有那个整体函数的 excursion 代数的作用。

**[01:04:23–01:05:23]** p18 · §5.2 · `rem:concrete` · 构造

> And this isomorphism is equivariant for that action, kind of just by the way, like here, this action ultimately comes from the fact that QCoh(LocSys_restricted) acts on Shv_Nilp on Bun_G. So you can sort of extract this all from the trace formalism very directly. So that's some incarnation of the idea of like Hecke functors acting on sheaves on Bun_G, and the way Vincent Lafforgue constructed the excursion algebra was using this geometric Satake and things. Does that answer your question? Yeah, but here everything's unramified.

而这个同构关于该作用是等变的，差不多就是顺便这样，比如这里，这个作用归根到底来自 QCoh(LocSys_restricted) 作用在 Bun_G 上的 Shv_Nilp 这一事实。所以你可以非常直接地从迹形式化里把这一切提取出来。所以这就是 Hecke 函子作用在 Bun_G 上的层这一想法的某种体现，而 Vincent Lafforgue 构造 excursion 代数的方式，正是用了这个几何 Satake 之类的东西。这回答了你的问题吗？对，但这里一切都是非分歧的。

**[01:05:25–01:05:54]** p18 · §5.2 · `rem:concrete` · 注

> So there should be a more sophisticated setup, and it should be that local global compatibility is built in to the way things are ultimately done, one hopes, but that's all. But here, the only local global compatibility you can really say is about just the spherical Hecke algebra at every point, or this refinement to the excursion algebra.

所以应该有一个更精细的框架，而且人们希望，局部—整体相容性最终会被内建进事情的处理方式里，但也就是这些了。但在这里，你真正能说的局部—整体相容性，只是关于每个点处的球 Hecke 代数，或者关于 excursion 代数的这个精细化。

**[01:05:57–01:07:05]** p18 · §5.2 · 题外

> No, the only local global compatibility you can say is about the spherical Hecke algebra at a point. Other questions? Okay, so now I want some partial progress on GLC in the restricted, well, in characteristic p. So this is all with Dennis. I guess I'm supposed to write his last name.

不，你唯一能说的局部—整体相容性，是关于一个点处的球 Hecke 代数。其他问题？好，那么现在我想谈谈 GLC 的一些部分进展，在受限的情形下，嗯，在特征 p 下。所以这都是和 Dennis 一起的工作。我想我应该写出他的姓。

**[01:07:11–01:08:33]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

> And so the idea is that, well, so let me say a little bit what the idea is. So suppose K is a field, is an algebraically closed field of characteristic p. So in this case, you can deform to a characteristic 0. Let me say the ring of Witt vectors I'll call R0. So I'll just remind that Witt vectors for F_p is Z_p and in general it's the ring of Witt vectors for an algebraically closed field plays a similar role as Z_p plays to F_p. And let me take K_0 to be the field of fractions of R_0 and then I'll take K to equal the algebraic closure.

那么想法是这样的，嗯，我先稍微说一下这个想法是什么。假设 K 是一个域，是一个特征 p 的代数闭域。那么在这种情况下，你可以形变到特征 0。我把 Witt 向量环叫做 R_0。我提醒一下，F_p 的 Witt 向量就是 Z_p，而一般来说，代数闭域的 Witt 向量环所扮演的角色，类似于 Z_p 对 F_p 所扮演的角色。然后我取 K_0 是 R_0 的分式域，接着我取 K 等于它的代数闭包。

**[01:08:33–01:10:10]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

> of K0. And let's say I take R to equal the ring of integers. So general theory, well, so deformation theory, there's a standard lovely fact in deformation theory, which says that this X, which we all write as XK sometimes, deforms. to a smooth projective curve over R, or R0, or you could just apply the same argument to R. So this is sort of just a, if you think about this in terms of moduli spaces, this is just the fact that the moduli space of curves is smooth. It's that same plus formal smoothness.

也就是 K_0 的代数闭包。然后我取 R 等于整数环。那么一般理论，嗯，形变理论，形变理论里有一个标准的漂亮事实，说的是这个 X——我们有时都把它写成 X_K——会形变到 R 上的一条光滑射影曲线，或者 R_0 上，或者你干脆对 R 用同样的论证。所以这基本上就是，如果你从模空间的角度来看，这不过是曲线模空间是光滑的这个事实。就是同一个事实再加上形式光滑性。

**[01:10:10–01:11:20]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

> and then there's this category of lisse sheaves you can form on XR and this has a restriction functor to lisse sheaves on XK and it also has a restriction functor to lisse sheaves on this curve in characteristic zero yeah, maybe I should emphasise that this is a characteristic zero field. And the theory, so Grothendieck's theory of specialisation tells you that there's actually an equivalence, that this restriction functor here is an equivalence of categories. So in particular, we yeah, and okay, it tells you that this is

然后你可以在 X_R 上构造 lisse 层这个范畴，它有一个到 X_K 上 lisse 层的限制函子，还有一个到特征 0 的这条曲线上的 lisse 层的限制函子。对，也许我该强调一下这是个特征 0 的域。而这个理论，Grothendieck 的 specialization（特化）理论告诉你，其实存在一个等价，这里的这个限制函子是范畴的等价。特别地，我们，对，然后好，它告诉你这是

**[01:11:20–01:12:52]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

> restriction, and it tells you that this is fully faithful. So just more naively, this is basically telling you that the étale fundamental group of the curve and characteristic zero surjects onto the étale fundamental group of the curve and characteristic p, and moreover, it's saying that if you take a local system What this fully faithfulness is telling you is that if you take a local system in characteristic p, you can send it off into characteristic 0, and then you can compare the cohomology of both of those local systems, and you get the same answer. That's what the fully faithfulness amounts to. Questions about that? And I guess let me even comment that the

限制，而且它告诉你这是满忠实的。那么更朴素地说，这基本上是在告诉你，特征 0 的这条曲线的 étale 基本群满射到特征 p 的这条曲线的 étale 基本群；而且，它说的是，如果你取一个局部系统〔?〕。满忠实性告诉你的是：如果你在特征 p 里取一个局部系统，你可以把它送到特征 0 里去，然后你可以比较这两个局部系统的上同调，你会得到同样的答案。这就是满忠实性的含义。关于这个有问题吗？我想我甚至还可以说一句，这个

**[01:12:53–01:14:09]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

> like the essential image of this functor is is even just like a summand of this category it's basically you see like you get exactly I don't know what to say so the corollary actually this discussion is that if you take this stack of local systems for x in in characteristic p, this sits inside of the stack of local systems in characteristic zero, and moreover, the left-hand side is equal to a disjoint union, it's a clopen, it's a disjoint union of connected components of the right-hand side.

比如这个函子的本质像甚至只是这个范畴的一个直和项，基本上你看到的就是你恰好得到，我不知道该怎么说。所以其实这段讨论的推论是：如果你取特征 p 下 x 的这个局部系统叠，它坐在特征 0 的局部系统叠里面，而且左边等于一个不交并，它是开闭的，它是右边的一些连通分支的不交并。

**[01:14:14–01:15:46]** p18 · §5.2 · `thm:categorical-ultimate` · 注

> yeah and maybe just for people who haven't thought about this before there is like a sort of significant difference between these two things you see it like well at the level of wild ramification for example so sort of if you think about the homology with like F_p coefficients for example perfectly allowed in this setup that definitely gives you different ℓ-adic local systems then Then this will give you the p-torsion in the Jacobian, which has rank 2g in this case, and this will give you the p-torsion in the Jacobian also, and that will not give you a group of dimension 2g. Yeah, so all of this suggests that the characteristic p-theory ought to all be contained inside of the characteristic zero theory.

对，也许只是为了那些以前没想过这件事的人说一下，这两者之间有一种显著的差别，你大概能看出来，嗯，比如说在野分歧的层面上。所以，如果你考虑比如带 F_p 系数的同调——在这个框架里完全是允许的——那肯定会给你不同的 ℓ-adic 局部系统。那么，这会给你雅可比簇里的 p-挠部分，在这个情形下它的秩是 2g，而这个也会给你雅可比簇里的 p-挠部分，而那个不会给你一个 2g 维的群。对，所以这一切都暗示，特征 p 的理论应该全都包含在特征 0 的理论里面。

**[01:15:51–01:16:27]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

> So now let's suppose that Y is a stack that lives over this ring R0. I'll write this. So there's a construction of a certain functor, so we call it specialisation. Let's write it like this. And so this goes from sheaves on this Yk to sheaves on Y little k. And this is essentially nearby cycles.

那么现在假设 Y 是一个生活在这个环 R_0 上的叠。我把它写出来。那么有某个函子的构造，我们把它叫做 specialization（特化）。这样写吧。它从这个 Y_K 上的层，到 Y_k 上的层。而这本质上就是 nearby cycles（邻近闭链）。

**[01:16:39–01:17:15]** p18 · §5.2 · 题外

> Dustin, how much detail would you like on the construction of this functor? Me? Yeah. You're just a test. You speak enough that you get to... Okay, how much detail would people like about the construction of this? I just trust you to actually give an answer to that. Okay, but I'm just one person. I'm loud now. I know, that's the great thing. Okay, let me say the words out loud, and then we'll...

Dustin，关于这个函子的构造，你想要多少细节？我？对。你只是个测试。你说得够多，所以轮到你了……好，大家想要关于这个构造的多少细节？我就相信你真的会给出一个答案。好，但我只是一个人。我现在声音很大。我知道，这正是最棒的地方。好，让我把这些词大声说出来，然后我们就……

**[01:17:15–01:17:46]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

> Let's see what the problem is. Okay, so if I were working, so this K is in sort of infinite order extension, right? It's something like, so to say, F̄_p, right? So over any individual finite extension, I would say it's really just nearby cycles. That's the functor I'm talking about. If I replace K by any finite extension of K_0, then what I would want to talk about is the functor of nearby cycles.

我们看看问题出在哪。好，那么如果我是在，嗯，这个 K 是某种无穷阶的扩张，对吧？它大致就是，可以这么说，F̄_p，对吧？那么在任何一个单独的有限扩张上，我会说它就只是 nearby cycles（邻近闭链）。那就是我在说的函子。如果我把 K 换成 K_0 的任意有限扩张，那么我想谈的就是 nearby cycles 函子。

**[01:17:46–01:18:13]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

> The slightly wrong statement would be that this functor is built directly from the nearby cycles functors for each of the finite extensions. That's not exactly true, but slightly for the reason that Dustin was asking earlier about... Oh, it's also because you were asking about the definition of ℓ-adic sheaves. That's what I also had in mind.

稍微不太对的说法会是：这个函子是由各个有限扩张的 nearby cycles 函子直接搭起来的。这不完全对，但稍微有点是因为 Dustin 之前问的那个关于……哦，也是因为你在问 ℓ-adic 层的定义。那也是我心里想的。

**[01:18:13–01:18:43]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

> That's not exactly true. So what's exactly true is that at the level of sheaves with finite coefficients, this category is really the direct limit over all of the finite extensions of K0 inside of K. And so then you get a functor directly via nearby cycles, and then you play the usual game of building from finite coefficients into characteristic zero coefficients from there. That's the construction.

这并不完全对。那么完全正确的是：在有限系数的层这个层面上，这个范畴实际上就是取遍 K 内 K_0 的所有有限扩张的直接极限。于是你就直接通过 nearby cycles（邻近闭链）得到一个函子，然后从那里起，玩通常那套游戏，从有限系数一路搭到特征零系数。构造就是这样。

**[01:18:43–01:20:08]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

> So, um... But in that finite coefficient case, you can't just say that it's push and pull. Push to y, r, and pull back to y, k. That's not quite what nearby cycles is, right? But k is algebraically closed, so it's... Yeah, yeah, that's right. So, yeah, you could construct this directly by doing j lower star to this y, r. and then doing I upper star. Okay, and in the finite coefficient case, that's just that? Yeah, in fact, in the infinite, yeah. Even in the Q of R case? Even in the Q of R case, yeah. I'm basically just trying to avoid... Okay, okay. But that's much simpler than what you usually have to do with nearby cycles. Yeah. So why not just say it? Yeah.

那么，呃……但在那个有限系数的情况下，你不能就说它是推前拉回。推到 Y_R，再拉回到 Y_k。nearby cycles 并不完全是这么回事，对吧？但 k 是代数闭的，所以它是……对，对，是这样。所以，对，你可以直接这样构造：先对这个 Y_R 做 j 的下星号（j_!），然后再做 i 的上星号（i^*）。好，那么有限系数的情况下，就是这样？对，其实在无穷系数的情况下，也是，对。哪怕在 Q̄ℓ 的情形？哪怕在 Q̄ℓ 的情形，对。我基本上只是想避开……好，好。但这比你通常处理 nearby cycles 时要做的简单多了。对。那为什么不直接这么说呢？对。

**[01:20:08–01:21:18]** p18 · §5.2 · `thm:categorical-ultimate` · 注

> I mean, the reason nearby cycles is usually so complicated is because you basically do go up to the algebraic closure and then go back down. Yeah. But you're starting with the algebraic closure. Yeah, yeah, yeah. No, I mean, it's fair. Basically, I'm much more prone to make mistakes in the world of, like, this YR over R dealing with sheaves there and so like what I know very well is the theory of constructible sheaves in the in the new étale setting and so on so you like to reduce to that yeah where there's more literature yeah there's okay literature here it's just like you know have more familiarity with it so the

我是说，nearby cycles 通常之所以那么复杂，是因为你基本上确实要先上到代数闭包，然后再下来。对。但你是从代数闭包出发的。对，对，对。不，我是说，这话说得中肯。基本上，在像这个 Y_R 在 R 上、要在那里处理层这样的世界里，我更容易犯错误，所以我很熟悉的是新 étale 设定下的可构造层理论等等，因此你愿意归约到那边，对，那边文献更多，对，这边文献也还行，只是就像你知道的，对那边更熟一些，所以

**[01:21:19–01:23:09]** p18 · §5.2 · `thm:categorical-ultimate` · 注

> Yeah, so this specialisation functor behaves just like nearby cycles. So it's t-exact. It commutes with a Verdier duality. It has various natural transformations. Yeah, like if you pull back and then do nearby cycles, that receives a map from nearby cycles of the pullback. Well, depending on what you mean by pullback. So in this setup, we can consider this specialisation functor from sheaves on Bun_G over this field K to sheaves on Bun_G over the small field K. And so this has

对，那么这个 specialization（特化）函子的行为就跟 nearby cycles 完全一样。所以它是 t-正合的。它与 Verdier 对偶交换。它带有各种自然变换。对，比如说，如果你先拉回、再做 nearby cycles，那么它会收到一个从拉回的 nearby cycles 过来的映射。嗯，这取决于你说的拉回是什么意思。那么在这个设定里，我们可以考虑这个 specialization 函子，从域 K 上的 Bun_G 上的层，到小域 k 上的 Bun_G 上的层。于是这就具有

**[01:23:09–01:24:50]** p18 · §5.2 · `thm:action-factors` · 定理

> various nice properties so for example it commutes with Hecke functors in a suitable sense so this is just the idea that Satake sheaves are sort of going to be well there's this phrase universally locally acyclic aka ULA so just the picture is well you can think about Hecke functors essentially pullback along some kind of vibration followed by a proper pushforward and so each of those are going to commute with nearby cycles and then along these lines well, or sort of actually just not even along these lines, let me say as a consequence this specialisation functor sends Shv_Nilp characteristic zero to the subcategory

各种好的性质，比如说，它在适当的意义下与 Hecke 函子交换。所以这其实就是这么个想法：Satake 层大致会……嗯，有这么一个说法，泛局部无环（universally locally acyclic），简称 ULA。所以图景就是，嗯，你基本上可以把 Hecke 函子想成沿着某种 vibration 做拉回，再做一个紧合推前，而这两者都会与 nearby cycles 交换。然后沿着这些思路——嗯，或者其实甚至不沿着这些思路，让我说，作为一个推论，这个 specialization 函子把特征零的 Shv_Nilp 送到子范畴

**[01:24:50–01:26:12]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

> sheaves, nilp, characteristic p. And then, let me make maybe one, just, yeah, so, why is it a consequence? So there was a, I think I didn't, write this formula on the board but there I said before that there's this sort of characterization of sheaves nilp using Hecke functors and so one version of that is that I forget if I wrote the formula on the board or not but sheaves nilp it's exactly the category of sheaves on Bun_G with the property that if you apply this Hecke functor then this lies

Shv_Nilp、特征 p。然后，让我也许做一个，就，对，那么，为什么它是一个推论呢？之前有一个——我想我没有把这个公式写在黑板上——但我之前说过，有这样一种用 Hecke 函子对 Shv_Nilp 的刻画，其中一个版本是，我忘了到底有没有把这个公式写在黑板上，但 Shv_Nilp 恰好就是 Bun_G 上的层范畴里满足下面这条性质的那些：如果你作用这个 Hecke 函子，那么它就落在

**[01:26:12–01:27:07]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

> in this category of sheaves on Bun_G, tensor these sheaves on X inside of sheaves on Bun_G times X. Let me make maybe... Yeah, of little k. There's always this mild condition on it. So it's bigger than n for GL_N. And you're using this theory of singular support for LLX using characters to P? Yes. Well, yeah. I mean, I sort of made this remark that you mostly should, like, we put it primary in the definition, but this characterization covers most of the theorems, but it's hard to prove things like that Künneth formula I wrote before, except using the actual theory of singular support.

落在 Bun_G 上层的这个范畴里，把这些 X 上的层张进去，放到 Bun_G × X 上的层里面。让我也许……对，小 k 的。这里总归有这么一个温和的条件。所以对 GL_N 来说它比 N 大。而你是在用 LLX 的奇异支撑理论，用特征到 P？是的。嗯，对。我是说，我多少做过这个评论：你大体上应该，比如，我们把它放在定义里作为首要的，但这个刻画覆盖了大多数定理，可是要证明像我先写下的那个 Künneth 公式之类的东西很难，除非用真正的奇异支撑理论。

**[01:27:07–01:28:05]** p18 · §5.2 · `rem:concrete` · 注

> but for but like if you're trying to to learn the the stuff uh for real i would say it's it's very help like 99 of the proofs in the subject go by like first translating into this formulation of the proofs of like serious things go by um translating into this formulation and then proceeding so this formula this equality it does it does it hold for all times or just Mildly large primes Mildly large primes, yeah Yep Otherwise, I'm sure that for small primes this is the better category to be considering I just don't know things like that it's invariant under extension of the algebraically closed field, for example Those are the kinds of things you would want to be able to answer

但是，但是，比如说，如果你真想把这套东西学会，呃，我会说它非常有用，这个领域里 99% 的证明都是这么走的：先把东西翻译成这个表述，那些严肃东西的证明都是这样，呃，翻译成这个表述，然后再往下做。所以这个公式、这个等式，它对所有素数都成立，还是只对温和地大的素数成立？温和地大的素数，对。对。否则的话，我确信对小的素数来说，这个才是更该考虑的范畴。我只是不知道这类事情，比如说它在代数闭域的扩张下不变。这些就是你会想要能回答的那类问题。

**[01:28:10–01:29:10]** p18 · §5.2 · `thm:categorical-ultimate` · 注

> So, but in general, like, there are more of these sheaves over K than small k. Yeah. Is that what you mean? It's compatible with Hecke functors? Well, the Hecke functors, so what I mean is, like, suppose you fix a representation, for example, so that you can map sheaves on Bun_G, so I'm not saying anything about the local systems right now, but I map the sheave on Bun_G in characteristic zero to to a Bun_G times the curve in characteristic zero. Then I can apply specialisation to get down to characteristic p, and that's the same as if I first apply specialisation and then the Hecke functor. Okay, but now if I know it has nilpotent support over K, then I know it's given by tensor with a lisse sheaf over X_K, but then it's not clear where it comes from, small k, lisse sheaf over.

那么，但一般来说，比如，K 上的这种层比小 k 上的要多。对。这是你说的意思吗？它与 Hecke 函子相容？嗯，Hecke 函子，我是说，比如，假设你固定一个表示，这样你就能把 Bun_G 上的层映过去，我现在不是在说局部系统，而是把特征零里 Bun_G 上的层映到特征零里 Bun_G 乘曲线上的层。然后我可以作用 specialization，下降到特征 p，而这跟先作用 specialization 再作用 Hecke 函子是同一回事。好，但现在如果我知道它在 K 上有幂零支撑，那么我就知道它是由与 X_K 上的一个 lisse 层作张量给出的，但然后就不清楚它是从哪儿来的了，小 k、……上的 lisse 层。

**[01:29:13–01:30:44]** p18 · §5.2 · `thm:categorical-ultimate` · 注

> So let me, yeah, let me, I was about to say this, so let me address this for a second. So let me put an additional little variable here. But then I'm going to restrict it from locus in characteristic 0 to locus in characteristic p. So yeah. So let's... Let's say I just only want to work with the category of sheaves whose Satake eigenvalues come from characteristic p. That's the only thing that's relevant. And so now what the theorem says is a few things. So the first is that this specialisation functor that I wrote there maps as a quotient into the

那么让我，对，让我，我正要讲这个，那么让我先把这一点处理一下。那么让我在这里加一个额外的小变量。但之后我要把它从特征 0 的 locus 限制到特征 p 的 locus。对。那么让我们……就说我只想跟这样的层范畴打交道：它们的 Satake 特征值来自特征 p。只有这件事是相关的。于是现在定理所说的有几件事。第一件是，我在那里写的这个 specialization 函子，作为一个商映到

**[01:30:44–01:32:26]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

> version and characteristic p. So this, let me just remark that this should be an equivalence. The next thing is that this category of sheaves with nilpotent singular support on this guy. Spectrocyte, it's like that? So like IndCoh tensor, quasi-coherent, quasi-coherent, that thing is just IndCoh with that special fiber thing? Yeah, exactly. Yeah, I guess I'm like the, I think it's exactly the same, right? Let me draw one more diagram and then we'll see if you agree. So here there's a specialisation to go to Shv_Nilp on Bun_G with little k coefficients. Here there's this Langlands functor, this IndCoh, Nilp,

版本，以及特征 p。那么，这个，我只需说明一下，这应该是一个等价。接下来是，这个带幂零奇异支撑的层范畴，在这个东西上。〔?〕，是这样吗？所以就像 IndCoh 张量、拟凝聚、拟凝聚，那个东西就是带那个特殊纤维的 IndCoh？对，正是。对，我想我就是那个——我觉得这完全一样，对吧？让我再画一个图，然后我们看看你同不同意。那么这里有一个特殊化，到 Bun_G 上的 Shv_Nilp，带小 k 的系数。这里有一个 Langlands 函子，这个 IndCoh, Nilp，

**[01:32:26–01:33:25]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

> of locus, G∨, xk. On the other hand, basically I have, let me put a little k here, from geometric Langlands and characteristic zero, I do have an equivalence between these two categories, and the statement is that this diagram commutes, or this is the specialisation functor. Wait, sorry, sorry, sorry, I'm probably saying this wrong. Sorry, this is the other diagram.

轨迹的，G∨，xk。另一方面，基本上我有——让我在这里放一个小 k——从几何 Langlands 和特征零出发，我确实有这两个范畴之间的一个等价，而断言是这个图交换，或者说这就是那个特殊化函子。等等，抱歉，抱歉，抱歉，我大概说错了。抱歉，这是另一个图。

**[01:33:46–01:36:33]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

> so this is the left adjoint and then the third assertion is that the specialisation intertwines Eisenstein functors like this so the corollary is that so I guess there's a few corollaries here so in characteristic 0 you get that this left adjoint which you have to argue that it exists but or you can pass to the dual functor but this left adjoint is a quotient functor or what's the same is that the original functor is fully faithful and slightly more refined analysis not very serious given what I was just saying is that the essential image

所以这是左伴随，然后第三个断言是，特殊化像这样与 Eisenstein 函子相容，所以推论是——我想这里有几个推论——所以在特征 0 里你得到这个左伴随，你得论证它存在，或者你可以转到对偶函子，但这个左伴随是一个商函子，或者等价地说，原来的函子是完全忠实的，而稍微更精细的分析——鉴于我刚才说的，并不很严肃——是说本质像

**[01:36:36–01:38:16]** p18 · §5.2 · `thm:categorical-ultimate` · 注

> of this LG restricted and characteristic p is IndCoh-Nilp on this LocSys_{G∨,restricted} with a prime, where LocSys_{G∨,restricted}' is some union of components. For example, if you restrict to irreducible local systems, then these are the local systems where a Hecke eigensheaf exists. That's what this is telling you. Okay, I want to explain a little bit the mathematical content of these assertions and just give a feeling for them. But, any questions at the moment? So, what this philosophy says to do, just as a comment, I feel like people are catching up. What this philosophy says to do is that if you want to try to consider one of the many ways you could try to construct a Hecke eigensheaf here is you can take the Hecke eigensheaf and characteristic zero and apply nearby cycles to it.

这个 LG restricted 的，以及特征 p，是 IndCoh-Nilp，在这个 LocSys_{G∨,restricted} 上，带一撇，其中 LocSys_{G∨,restricted}' 是若干分支的并。例如，如果你限制到不可约局部系统，那么这些就是存在 Hecke 特征层的那些局部系统。这就是它告诉你的。好，我想稍微解释一下这些断言的数学内容，并给大家一点感觉。不过，眼下有什么问题吗？那么，这套哲学说要做的——作为一句评论，我感觉大家正在跟上。这套哲学说要做的就是：如果你想尝试考虑在这里构造 Hecke 特征层的众多方式之一，你可以取特征 0 里的 Hecke 特征层，然后对它应用邻近循环。

**[01:38:16–01:38:45]** p18 · §5.2 · 题外

> And the hard part is to show that that's non-zero. And that for me is the place where there's some serious wild ramification that enters in. In a dream world, maybe where we had complete control over singular support and mixed characteristic, you might imagine being able to show that directly.

而困难的部分是证明它非零。而对我来说，这正是某种严重的野分歧进入的地方。在一个理想世界里，也许是我们完全掌控了奇异支撑与混合特征的时候，你也许能想象直接证明这一点。

**[01:38:49–01:39:42]** p18 · §5.2 · 题外

> When you say the theory of singular support and mixed characteristics, you don't have to care about ramification along the special fiber pattern. That's primarily for the ramification along the special fiber. That's right. However... I haven't ever written any formulas on the board that involve singular support and mixed characteristic. There's very few R's and R-naughts in my formula. They're just the specialisation. So what I was saying is that you might use that theory about ramification specifically along p = 0 to try to imagine proving that if you have a Hecke eigensheaf here, then it's...

当你说奇异支撑和混合特征的理论时，你不需要关心沿特殊纤维的那种模式的分歧。那主要是针对沿特殊纤维的分歧而言的。对。不过……我在黑板上还从没写过任何涉及奇异支撑与混合特征的公式。我的公式里几乎没有 R 和 R₀。它们只是特殊化。所以我想说的是，你也许可以利用那套专门关于沿 p = 0 的分歧的理论，来试着设想证明：如果你在这里有一个 Hecke 特征层，那么它是……

**[01:39:42–01:40:46]** p18 · §5.2 · 题外

> Then in specialisation, you could try to show that it was non-zero, and a very dreamy, extremely powerful theory of mixed characteristic singular support may be able to show that eventually. And you think we need to care about this ramification alone, p = 0? Yeah, yeah, you do. So, like, so, like, Yeah, okay, what you have to do is, for a given irreducible local system, you have to be able to construct some kind of Hecke eigensheaf. So what you're, I guess, so what I would say is like, if you have this local system, it's just kind of a little comment, but if you have this local system in in characteristic p, God, can I draw a picture of this? Maybe, so here's

那么在特殊化中，你可以试着证明它是非零的，而一套非常理想化、极其强大的混合特征奇异支撑理论，或许最终能证明这一点。而你觉得我们需要关心的只有这个分歧，p = 0？对，对，你确实需要。那么，就像，那么，就像，对，好，你要做的是，对于一个给定的不可约局部系统，你必须能够构造某种 Hecke 特征层。所以你，我想，所以我会说的是，如果你有这个局部系统——这只是一句小小的评论——但如果你在特征 p 里有这个局部系统，天啊，我能画个图吗？也许，那么这里是

**[01:40:46–01:41:41]** p18 · §5.2 · 题外

> like Z_p, so this is p = 0, here's like p ≠ 0, and maybe here is kind of Bun_G and over K, and here's Bun_G over K, and so you can form some kind of F sigma that lives over this ring R or R naught, which is ULA over R naught, so in some sense it's like locally constant, It's fiber in characteristic zero is like the Hecke eigensheaf, as you know and love it. And then your worry is that it's, so to say, cleanly extended from characteristic p, so that it's fiber over zero in the star-strict sense is both zero. And that's something which can't really happen in just like topology. So if you're...

像 Z_p，那么这是 p = 0，这里是 p ≠ 0，也许这里是某种 Bun_G，K 上的，而这里是 K 上的 Bun_G，于是你可以构造某种 F sigma，它生活在这个环 R 或 R₀ 上，关于 R₀ 是 ULA，所以某种意义上它像是局部常值的，它在特征零里的纤维就是你熟悉并喜爱的那个 Hecke 特征层。然后你的担心是，可以说，它是从特征 p 干净地延拓出来的，使得它在〔?〕意义下零处的纤维也是零。而这种事在拓扑里是不会真正发生的。所以如果你是……

**[01:41:41–01:42:11]** p18 · §5.2 · 题外

> In an unramified situation, if you have a sheaf which is ULA over some kind of DVR, then it can't be cleanly extended along zero. It can't be cleanly extended along the special point, like, away from the special point. And so your enemy is some kind of wild ramification. Like, again, just imagine, you can restrict to some locus where this is like a local system, and you sort of...

在非分歧的情形下，如果你有一个关于某个 DVR 是 ULA 的层，那么它不可能沿零干净地延拓。它不可能沿特殊点干净地延拓，就像，离开特殊点。所以你的敌人是某种野分歧。又比如，就想象一下，你可以限制到某个轨迹上，在那里这像是一个局部系统，而你有点……

**[01:42:11–01:42:42]** p18 · §5.2 · 题外

> So you've got essentially a local system which is cleanly extended along special fiber at zero. The only way that can really happen is if the fundamental group's changing in some radical way, and it's exactly the phenomenon of wild ramification, dropping the amount of p-torsion or something like that. But this p-1 changing is not about wild ramification, right? It's about some core.

所以你本质上得到了一个局部系统，它沿零处的特殊纤维干净地延拓。这能真正发生的唯一方式，是基本群以某种剧烈的方式改变，而那正是野分歧的现象——p-挠的量下降之类的事情。但这个 p-1 的改变不是关于野分歧的，对吧？它是关于某个核心的。

**[01:42:43–01:43:27]** p18 · §5.2 · 题外

> but that's not you're not dealing with a proper smooth curve anymore you're dealing with some sort of wild open inside of Bun_G so it's as bad as as anything yeah so so maybe one like in my heart what should be happening is that what you want to say is take this object of like that lives in mixed characteristic and this is definitely it satisfies this Hecke eigensheaf property it's a Hecke eigensheaf in the strong sense and all these things and you want to show the fact that

但那不是——你不再是在处理一条紧合光滑曲线了，你是在处理 Bun_G 里面某种野的开集，所以它和任何东西一样糟。对，所以，也许，有一件事，在我心里，应该发生的是：你想说的是，取这个生活在混合特征里的对象，而这肯定——它满足这个 Hecke 特征层性质，它在强的意义下是一个 Hecke 特征层，诸如此类，而你想证明的事实是

**[01:43:27–01:43:53]** p18 · §5.2 · 题外

> It then has nilpotent singular support in some kind of relative sense. And what that would imply is that its restriction to the locus of very stable bundles is a local system. And in particular, its restriction to characteristic p is non-zero. If you find some big open inside of here where it's a local system, then of course its restriction is non-zero. And unfortunately...

那么它在某种相对的意义下具有幂零奇异支撑。而这将蕴含：它到非常稳定丛的轨迹上的限制是一个局部系统。特别地，它在特征 p 上的限制非零。如果你在这里面找到某个大的开集，在那里它是局部系统，那么当然它的限制非零。而遗憾的是……

**[01:43:53–01:44:22]** p18 · §5.2 · 题外

> The proof that this Hecke eigensheaf property implies the nilpotence of singular support uses a lot, a lot, a lot of stuff that, a lot of theory of singular support due to Saito in, well, in building on valence in characteristic p, and also it uses like nearby and vanishing cycles in a way that it's hard to, hard for me to make sense of in mixed characteristic. So it's a...

这个 Hecke 特征层性质蕴含奇异支撑幂零性的证明，用了很多很多很多东西——很多由 Saito 建立的奇异支撑理论，嗯，在特征 p 中建立在〔?〕之上的——而且它使用邻近循环和消失循环的方式，让我很难在混合特征中说得通。所以这是一个……

**[01:44:23–01:45:42]** p18 · §5.2 · `rem:proof` · 构造

> I guess it's a little hard for me to even axiomatize what I would like out of the mixed characteristic theory. Okay, so that's the setup. So here's the overall idea of the proof. So let me first make a comment about two, because maybe it's the simplest one where these ideas play out. So you kind of essentially, the main content is that this specialisation sends the Poincare sheaf in characteristic zero to the Poincare sheaf in characteristic p. And yeah, because if you sort of imagine just by kind of using the Hecke linearity,

我想，我甚至有点难以把我在混合特征理论中想要的东西公理化。好，那么这就是设定。下面是证明的整体想法。那么让我先就第 2 点做个评论，因为也许它是这些想法展开起来最简单的一个。所以你本质上，主要内容是：这个特殊化把特征零中的 Poincaré 层送到特征 p 中的 Poincaré 层。对，因为如果你有点想象一下，通过使用 Hecke 线性性，

**[01:45:42–01:46:58]** p18 · §5.2 · `rem:proof` · 构造

> all of this is very linear you replace this with quasi-co and then this is along this map it sends it to the Poincare sheaf and along this map up above it also sends it to the Poincare sheaf and so the commutativity of the diagram is exactly that the Poincare sheaf goes to the Poincare sheaf and what you really show is that if you deal with this Poincare sheaf over R0 that this is ULA over string, R0. So ULA is some kind of, I've mentioned it a few times in this talk, it's one of the big themes, it's sort of expressing the idea that it's locally constant in some form, and this is not such a far-fetched assertion. 3 similarly reduces to a ULA assertion, so this time what you do is you take J from

这一切都非常线性，你把这个换成拟凝聚的，然后这是沿着这个映射，它把它送到 Poincaré 层，而沿着上面这个映射，它同样把它送到 Poincaré 层，于是图的交换性恰好就是 Poincaré 层送到 Poincaré 层，而你真正证明的是，如果你处理这个 R₀ 上的 Poincaré 层，那么它关于〔?〕R₀ 是 ULA。所以 ULA 是某种——我在这次演讲里已经提过几次了，它是大主题之一——它表达的想法是，它在某种形式下是局部常值的，而这并不是一个太牵强的断言。3 同样归约为一个 ULA 断言，所以这一次你要做的是，你取 J 从

**[01:46:58–01:48:06]** p18 · §5.2 · `rem:proof` · 构造

> bun B into its compactification, and the content is that if you take this J-lower shriek of the constant sheaf on bun B, working over this R_0, that this is ULA over R_0, not just B, but P, and then you're supposed to write a tilde here instead of B. The kind of rough idea is this is a highly studied object, and the main point of that theory is that the geometry of the space, it looks global in terms of the curve, but there are actually local expressions on the curve that describe it all. This is part of that theory of Zastava spaces that I mentioned a couple of days ago.

bun B 到它的紧化里，而内容是：如果你取 bun B 上常值层的这个 J-lower shriek，在 R_0 上做，那么它在 R_0 上是 ULA 的——不只是 B，而是 P，然后这里你应该写一个波浪号而不是 B。大致的想法是：这是一个被研究得极多的对象，而那套理论的要点是，这个空间的几何从曲线上看是整体的，但曲线上其实有局部表达式能把它整个描述出来。这属于我前几天提到的 Zastava 空间那套理论的一部分。

**[01:48:06–01:49:11]** p18 · §5.2 · `rem:proof` · 定理

> and so it turns out that there are sort of these purely local models on the curve that describe this geometry and in some sense by staring at those models you can sort of deduce this theorem and then let me make one comment about one which is for me the most interesting of these assertions so what we show is that if you take the constant sheaf on bun G over this ring R0, we show that this is ULA over R0. So that's the geometric input. And so this is using Zastava spaces.

于是结果是，曲线上有这类纯局部的模型来描述这个几何，某种意义上你盯着这些模型看，就能把这个定理推出来，然后让我就其中一条——对我来说这是这些断言里最有意思的一条——说一句。我们证明的是：如果你取 bun G 上的常值层，在这个环 R0 上，我们证明它在 R0 上是 ULA 的。所以这就是那个几何输入。而这是用 Zastava 空间做的。

**[01:49:11–01:51:01]** p18 · §5.2 · `rem:proof` · 构造

> uses Simon Sheeter's sort of variant of, well, maybe I should just call them local models. So it's a, for Bun_G, so there's a, turns out there's essentially a, I mean, mild lies, there's a compactification of the diagonal map. This is delta bar, this is some j. There's a compactification of the diagonal map, and the geometry of this pair can be studied using local models, and you can use that to run an argument formally similar to this one in order to get the Euler-Nus property. Oh, I'm not supposed to erase that, am I? So let me sort of say why does this work. So it's related to the discussion from the beginning of the lecture.

用的是 Simon Sheeter 的那种变体，嗯，也许我就干脆叫它们局部模型吧。所以它是……对 Bun_G 来说，有一个……结果发现本质上有一个——我是说，稍微撒个谎——有一个对角映射的紧化。这是 delta bar，这是某个 j。有一个对角映射的紧化，而这个对的几何可以用局部模型来研究，你可以用那个去跑一个形式上跟这个类似的论证，从而得到 Euler-Nus 性质。哦，这块我不该擦掉，是吧？那么让我说一下这为什么行得通。这跟讲座开头那段讨论有关。

**[01:51:01–01:52:45]** p18 · §5.2 · `rem:proof` · 构造

> so basically suppose you have adjoint functors like this and you're trying to show that G is fully faithful which is the same as showing that F is a quotient so the standard category theory tells you that G is fully faithful if and only if The map from the co-unit map through the identity of C is an isomorphism. Yeah, do I have it wrong? I thought I had it wrong. Yep, identity for D. Thank you. Phew. And so there's a way to kind of just repeat this all in terms of these funny categorical dualities.

所以基本上，假设你有这样一对伴随函子，你想证明 G 是全忠实的，这也等同于证明 F 是一个商。那么标准的范畴论告诉你，G 全忠实当且仅当从余单位出发、通过 C 的恒等所得到的那个映射是同构。对，我是不是弄错了？我本来就觉得我弄错了。对，D 的恒等。谢谢。呼。于是有一种办法，把这些统统用这些古怪的范畴对偶重说一遍。

**[01:52:45–01:54:41]** p18 · §5.2 · `rem:proof` · 构造

> so I can take the dual functor to G and it turns out that that has a no, no, sorry I just take the dual functor to G yeah and I take the identity for C here and then I can form this F tensor G dual of the identity for C this is some object inside of here and this corresponds, if you think at all reasonably, to the endofunctor FG and in particular there's a canonical map from here to here and we want to show that this is an isomorphism. So in our setup, so I have this category, she's nilp on Bun_G KK and then I'm tensoring it and then I'm trying to map this down to here.

所以我可以取 G 的对偶函子，然后发现那有一个——不，不，抱歉，我就是取 G 的对偶函子，对，然后我在这里取 C 的恒等，然后我可以构造这个 F 张 G 的对偶作用在 C 的恒等上，这是这里面某个对象，而如果你还算合理地想，它对应自函子 FG，特别地，从这里到那里有一个典范映射，我们想证明它是同构。所以在我们的设定里，我有这个范畴，Bun_G KK 上的 Shv_Nilp，然后我把它张起来，然后我试图把这个往下映射到这里。

**[01:55:00–01:56:13]** p18 · §5.2 · `rem:proof` · 构造

> and here I have a certain object let me just call it coevaluation for now and I'm asking if it maps to the coevaluation down here so right because I'm I have a functor over there so I guess this is specialization tensor the right adjoint to specialization dual and let's say I have to do more than just showing this I have to make sure a certain canonical map is a nice morphism and that's an extra level of precision that I'm not going to do at the board but I'll try to explain how to get this sort of statement just at the level of like I'm not paying attention to the structure morphism from what I explained so far so so the idea is the following so this specialization

而这里我有一个特定的对象，暂时就叫它 coevaluation 好了，我在问它是否映到下面这个 coevaluation，对吧，因为我那边有一个函子，所以我猜这是特殊化张上特殊化对偶的右伴随。而且我得说，我要做的比只证明这一点更多，我要确保某个典范映射是一个不错的态射，那是额外一层精度，我不打算在黑板上做，但我会试着解释怎么得到这类陈述——就停留在我不管结构态射的那个层面上。所以想法是这样的，那么这个特殊化……

**[01:56:13–01:57:34]** p18 · §5.2 · `rem:proof` · 构造

> commutes with a Verdier duality and that implies that it also commutes with what's called this miraculous duality and then and that's going to imply that this weird and explicit functor I wrote above is just specialisation and then Gabber's Künneth formula for nearby cycles tells you that the tensor product of two specialization functors, which is what's appearing up above, is the specialization functor for the product. And then the, okay, so now I have to remember that this coevaluation was equal to some Hecke functor, this Beilinson projector, applied to this delta lower shriek of the constant sheaf for Bun_G.

与 Verdier 对偶交换，而这意味着它也跟所谓的这个 miraculous duality 交换，然后这又会推出我上面写的那个古怪而显式的函子其实就是特殊化，然后 Gabber 的 nearby cycles 的 Künneth 公式告诉你，两个特殊化函子的张量积——也就是上面出现的那个——是乘积的特殊化函子。然后，好，那么现在我得记住，这个 coevaluation 等于某个 Hecke 函子，这个 Beilinson projector，作用在 bun G 上常值层的这个 delta lower shriek 上。

**[01:57:34–01:59:11]** p18 · §5.2 · `rem:proof` · 构造

> with the, well, for K or, big K or little K, and now the ULA-ness implies that the specialisation of this delta shriek of E on G in characteristic zero is the same as this delta shriek of E on G in characteristic p. Yeah, so. That's the outline of the argument. Any questions? Okay, miraculous duality is the self-duality I wrote down before. I just kind of... In fact, I mean... That wasn't Verdier duality on Shv_Nilp. I never said it was. I said a different pairing. I think it was different. It looks a lot like Verdier duality to me. It looks a lot like Verdier duality... Okay, but Verdier duality on Bun_G doesn't work because of the non-quasi-compactness.

……带，嗯，对 K 而言，大 K 还是小 K，而现在这个 ULA 性推出：特征零下 G 上 E 的这个 delta shriek 的特殊化，跟特征 p 下 G 上 E 的这个 delta shriek 是一样的。对，那么。这就是论证的轮廓。有问题吗？好，miraculous duality 就是我之前写下的那个自对偶。我只是……事实上，我是说……那不是 Shv_Nilp 上的 Verdier 对偶。我从没说过它是。我说的是另一个配对。我想它是不一样的。在我看来它非常像 Verdier 对偶。它看起来非常像 Verdier 对偶……好，但是 Bun_G 上的 Verdier 对偶行不通，因为非拟紧。

**[01:59:11–02:00:00]** p18 · §5.2 · 题外

> as a duality of categories. Because the compact objects are shriek extensions from quasi-compact opens. Under Verdier duality, those go to star extensions. And so it's just not a... You'll see this like sheaves on Bun_G co coming up a lot in this category. And that's the thing which is sort of tautologically Verdier dual to sheaves on Bun_G. All right. If there are no...

作为范畴的对偶。因为紧对象是从拟紧开集出发的 shriek 扩张。在 Verdier 对偶下，那些变成 star 扩张。所以它就不是一个……你会看到，Bun_G co 上的层在这个范畴里经常冒出来。而那东西可以说是同义反复地 Verdier 对偶于 Bun_G 上的层。好。如果没有……

**[02:00:00–02:01:30]** p18 · §5.2 · 题外

> other questions. And I think we can call it a day. global sections of the omega in the global systems. So how does this map from O to omega looks in practice? Okay, so this... So how should I think of this? So, okay, this stack of arithmetic local systems... Yeah, I mean, it's a bunch of basically formal affine schemes, right? No, that's restricted. So this kind of structure... Yeah, what happens to this? I think if you take, like, I mean, maybe there is some direct structure also, but doesn't it still have similar structure when you take Frobenius fixed points? No, because if you take BG and you take the fixed points under Frobenius, you get G mod G, adjoint, quotient. And so this thing actually turns out to be a quasi-compact algebraic stack. It takes serious input from the theory of weights in order to prove this fact.

……其他问题。我想今天可以到这儿了。……ω 在整体系统里的整体截面。那么这个从 O 到 ω 的映射实际中是什么样子？好，那么这……那我该怎么想这件事？那么，好，这个算术局部系统的叠……对，我是说，它就是一堆基本上形式的仿射概型，对吧？不，那是 restricted 的情形。所以这类结构……对，这个会怎么样？我想如果你取，比如，我是说，也许也存在某种直接的结构，但你取 Frobenius 不动点的时候，它不还是有类似的结构吗？不，因为如果你取 BG，然后取 Frobenius 下的不动点，你得到 G mod G，伴随的商。所以这个东西实际上结果是一个拟紧代数叠。证明这个事实需要来自权重理论的重要输入。

**[02:01:30–02:02:00]** p18 · §5.2 · 题外

> So it has finitely many connected components, and each connected component is not formal. So in some sense, this Frobenius is kind of contracting along the formal directions, and they disappear at the arithmetic level. And so that's the first thing. And then... So it actually looks like this joint union of usual kind of Artin stack. I would even just say it's a usual Artin stack. Full stop.

所以它只有有限多个连通分支，而每个连通分支都不是形式的。所以某种意义上，这个 Frobenius 沿着形式方向在收缩，那些东西在算术层面就消失了。所以这是第一点。然后……所以它实际上看起来像通常那种 Artin 叠的不交并。我甚至就干脆说它是一个通常的 Artin 叠。句号。

**[02:02:00–02:02:41]** p18 · §5.2 · 题外

> It's just a completely... It's not an infinite disjoint union. It's a... No, it is quasi-compact. There are finitely many connected components. Yep, yep. So somehow the representations of the Weil group are hugely different from the representations of just the Galois group of the geometric fundamental group. Is it the determinant of the cotangent complex as expected? No. So that would be trivial, right? Okay, so it would be trivial, yep, absolutely. So what you should...

它就是一个完全的……它不是无穷不交并。它是一个……不，它是拟紧的。只有有限多个连通分支。对，对。所以不知怎么的，Weil 群的表示跟几何基本群的 Galois 群的表示差别巨大。它是余切复形的行列式吗，像预期的那样？不。因为那会是平凡的，对吧？好，那会是平凡的，对，绝对。所以你应该……

**[02:02:42–02:03:05]** p18 · §5.2 · 题外

> Okay, what you should picture is the following. So this local systems in the restricted setting or in characteristic zero and whatever setting, it's quasi-smooth, yeah? So you have this cohomological amplitude of like two on the curve, and so tangent complexes in degrees minus one, zero, one. So this looks as arithmetic, it's somehow more like a three manifold, so it's minus one, zero, one, and two.

好，你应该这样想象。这些局部系统，在 restricted 的设定里，或者特征零，或者随便什么设定里，它是拟光滑的，对吧？所以你在曲线上有这个大概是 2 的 cohomological amplitude，于是切复形处在次数 -1、0、1 上。而作为算术对象，它看起来更像一个三维流形，所以是 -1、0、1 还有 2。

**[02:03:05–02:03:34]** p18 · §5.2 · 题外

> And so there are certain points where you pick up extra singularities from the tangent complex in degree 2, so to say from H3 of the third Galois cohomology of the Weil group with coefficients in the adjoint representation. So those are what you should think of as the absolute worst points of this geometry. That map from O to omega is an isomorphism away from that locus.

于是有些点，你会从次数 2 的切复形那儿得到额外的奇异性，可以说是从 Weil 群的第三个 Galois 上同调、系数在伴随表示里的 H3 得到的。那些就是你应该看成这个几何里最糟糕的点。从 O 到 ω 的那个映射，在这个轨迹之外是同构。

**[02:03:34–02:04:47]** p18 · §5.2 · 题外

> complex, which looks like... infinite Jordan block goes up in the positive direction so it's not a line bundle at all it's very non-Gorenstein and so that's that's kind of you should think of it sort of roughly the same same here so there's kind of some so but again if you were to puncture just once Then it would actually be LCI. It would be LCI, but you should... But then the omega wouldn't be the quite right thing to do. You'd have to do a relative dualising complex relative to the local picture. Exactly. Yeah. Okay. Everything's relative to the base, and then it's relative to the local picture. Right. Okay. So then it would look the same. Relative to the base? What is the base? The base is local systems on the punctured curve. On the punctured disk. Arithmetic local systems on the punctured disk. Oh.

……复形，它看起来像……无穷的 Jordan 块朝正方向往上走，所以它根本不是线丛，它非常非 Gorenstein，所以那是……你应该大致上同样地看待它，这里也一样，所以有某种……但再说一遍，如果你只打一个洞，那么它实际上会是 LCI。它会是 LCI，但你应该……但那样 ω 就不是完全正确的做法了。你得做一个相对于局部图景的相对对偶复形。正是。对。好，一切都相对于底，然后它相对于局部图景。对。好。那么它看起来就一样了。相对于底？底是什么？底是去心曲线上的局部系统。在去心圆盘上。去心圆盘上的算术局部系统。哦。

**[02:04:47–02:05:14]** p18 · §5.2 · 题外

> Yeah. Sorry, like disk meaning formal? Yeah, formal punctured disk. So if you wanted to do the punctured curve, you should sort of imagine that situation as relative to the punctured disk. Ah, okay, okay, sorry, you wanted, okay. Sorry, so the answer was if I have this all looking to omega, so the difference is actually, at this point, the difference is very huge. It's like some complex switches.

对。抱歉，disk 是指形式的意思吗？对，去心形式圆盘。所以如果你想做去心曲线，你大概应该把那种情形想象成相对于去心圆盘的情形。啊，好，好，抱歉，你想要，好。抱歉，所以答案本来是，如果我把这一切都看成朝向 ω，那么差别实际上，在这个阶段，差别非常巨大。它像是某种复形的切换。

**[02:05:14–02:05:40]** p18 · §5.2 · 题外

> to the left. Yeah, the cone is going to be kind of unbounded in both directions, I guess, at this point. Ah, because you can, okay, you would need also to take some sort of determinants. Well, at this point, I would say like O is kind of going off to the left infinitely far, but is unbounded from, but is bounded from above, and omega is going to be in some sense bounded from...

往左。对，这个锥，我猜在这个阶段，它会往两个方向都无界。啊，因为你可以，好，你还得取某种行列式。嗯，在这个阶段，我会说 O 有点往左无限远地伸出去，但是从……无界，不过从上有界，而 ω 在某种意义上会从……

**[02:05:40–02:06:59]** p18 · §5.2 · 题外

> from below, but unbounded to the right. So the cone is some kind of... And how to think about this kind of thing reflecting on the level of functions? I don't know. Let's agree. We'll leave that into tomorrow's talk. Yep. One. Yeah. Yeah. Yeah. Yeah. Yeah. Yes. So what we proved, again for p, mild restrictions on p, what we get as a formal consequence of this is a weak version of that statement. So in this LocSys_arith, you have to restrict to those components, which geometrically lie here.

从下有界，但往右无界。所以这个锥是某种……那么，这种东西在函数层面上的反映该怎么想呢？我不知道。我们就这么说定吧。这个留到明天的报告里。对。一。对。对。对。对。对。是。所以我们证明了的，还是对 p，对 p 有温和的限制，由这个作为形式推论我们得到的，是那个陈述的一个弱版本。于是在这个 LocSys_arith 里，你必须限制到那些分支上，它们在几何上位于这里。

**[02:06:59–02:07:27]** p18 · §5.2 · `thm:LG` · 注

> compactly supported functions, and global sections of the eigensheaf. That's correct. So what we have is sort of, it's an injection. It's a direct sum and under the action of the Hecke algebra. In fact, the image you can characterise in various ways, like the image only depends on what's happening at the level of the geometric fundamental group, for example. Yeah, maybe I should have emphasised this all harder.

紧支撑函数，以及特征层的整体截面。对，没错。所以我们得到的东西算是，它是一个单射。它是直和，并且在 Hecke 代数的作用下。事实上，像可以用各种方式来刻画，比如像只依赖于几何基本群层面上发生的事情。对，也许我本该把这一切强调得更用力些。

**[02:07:27–02:07:56]** p18 · §5.2 · 题外

> In my talk, but yeah, so in some sense it gives a complete automorphic to Galois direction, but not Galois to automorphic. If you hand me a representation of the Weil group valued in like G∨ of Q̄ℓ, number one, I'm like already pretty impressed, but also, yeah, I don't, let's say it's an irreducible representation, geometrically irreducible representation, then I don't know that there's a corresponding automorphic function.

在我的报告里，但，对，所以某种意义上它给出了完整的自守到 Galois 方向，但不是 Galois 到自守方向。如果你递给我一个 Weil 群的表示，取值在比如 Q̄ℓ 的 G∨ 里，第一，我已经相当佩服了，但另外，对，我不，比如说它是不可约表示，几何不可约表示，那么我不知道是否存在一个对应的自守函数。

**[02:07:56–02:09:09]** p18 · §5.2 · 题外

> Yeah, so... For GL_N it's okay, yeah, for GL_N... There's lots of ways to say it, so you can say it by Lafforgue, you can say by Frenkel–Gaitsgory–Vilonen... because they tell you my enemy is that I don't know that eigensheaves exist in characteristic p and they're known to exist in characteristic p by Frenkel–Gaitsgory–Vilonen so that gives you the full restricted geometric Langlands in characteristic p not just the reflection at the level of functions Do you need that statement for your group or do you need it for your group plus all the Levi factors? Yeah, plus all the Levis. That's fine, I know for GL_M it's not much different. Yeah, yeah, yeah. The Levis are always somehow much simpler. I don't know. You need it for the group plus the Levis, sure. What was I going to say?

对，那么……对 GL_N 是可以的，对，对 GL_N……说法有很多，你可以用 Lafforgue 来说，也可以用 Frenkel–Gaitsgory–Vilonen 来说……因为他们在告诉你，我的死穴是我不知道特征 p 下特征层存在，而它们由 Frenkel–Gaitsgory–Vilonen 已知在特征 p 下存在，所以那给了你特征 p 下完整的限制几何 Langlands，而不只是函数层面上的反映。你需要那个陈述是对你的群，还是对你的群加上所有 Levi 因子？对，加上所有 Levi。那没问题，我知道对 GL_M 差别不大。对，对，对。Levi 总是以某种方式简单得多。我不知道。你需要它对群加上 Levi，当然。我刚才想说什么来着？

**[02:09:09–02:10:04]** p18 · §5.2 · `thm:LG` · 注

> Yeah, but we get, I guess I sort of want to highlight that there's already nice consequences of this. Like, if you have an unramified cusp form, for example, then it's determined up to scalars by the corresponding eigenvalues for the excursion algebra, which is the kind of thing that was only ever known for GL_N. And the difference between the excursion algebra and the Hecke algebra is important for that statement outside GL_M? Yes. It's important for that statement, but in some regime it's not important for that statement, and it's still extremely inaccessible for general reductive groups.

对，但我们得到，我想我有点想强调，这已经有很好的推论了。比如，如果你有一个非分歧尖点形式，那么它由 excursion 代数的相应特征值决定到相差一个标量，而这种事以前只在 GL_N 情形被知道。那么 excursion 代数与 Hecke 代数之间的差别，对 GL_M 之外的那个陈述重要吗？重要。对那个陈述重要，但在某个范围内它对那个陈述并不重要，而且对一般的约化群它仍然极其难以触及。

**[02:10:05–02:10:43]** p18 · §5.2 · 题外

> It's sort of bounding. So we bound, you could say we bound the multiplicities of automorphic forms from above and not from below. Yeah. Returning to this question about this is the omega versus the O. So if I put O on the right-hand side, there is something I can do on one G, which would match it? Yes. Okay. And you're going to say what tomorrow? I guess I'll say tomorrow. Okay.

这算是给出上界。所以我们可以说，我们从上方界定自守形式的重数，而不是从下方。对。回到这个问题，就是这个 ω 与 O 的问题。所以如果我把 O 放在右边，那么有没有什么我能在 G 上做的、可以与之匹配的东西？有。好。那你明天要讲的是什么呢？大概明天讲吧。好。

**[02:10:43–02:11:23]** p18 · §5.2 · 题外

> But, I mean, the answer is you could trace some category of tempered. You do know the answer from that. So you can't say some functions, like, I don't know, maybe some more complicated, some completion of this? I don't know. It's not a completion. Ah, too bad. But can you say in classical automorphic terms? Yes, this would be the subject of the discussion tomorrow. Other questions?

但是，我是说，答案是你可以取某种缓增范畴的迹。你知道由此得到的答案。所以你不能说成就是某些函数，比如，我不知道，也许某种更复杂的，这个东西的某种完备化？我不知道。它不是完备化。啊，太可惜了。但你能用经典自守的说法讲出来吗？能，这会是我们明天讨论的主题。还有别的问题吗？

**[02:11:24–02:12:04]** p18 · §5.2 · 题外

> Compatibility for Kac-Moody localizations? Do we have compatibility? No, because we don't know what opers are in the étale world. They don't make sense. No, because these are étale sheaves. So you can't really... Like when you localize the vacuum representation, you get the sheaf of differential operators in the world of D-modules. So this Kac-Moody story has absolutely no analogues in classical automorphic forms, is that right? That's right.

Kac–Moody 局部化有相容性吗？我们有相容性吗？没有，因为我们不知道 étale 世界里 oper 是什么。它们在那里没有意义。对，因为这些是 étale 层。所以你不能真的……比如当你局部化真空表示时，你在 D-模的世界里得到微分算子层。所以这个 Kac–Moody 的故事在经典自守形式里绝对没有类似物，是这样吗？是这样。

**[02:12:07–02:12:56]** p18 · §5.2 · 题外

> And it's not supposed to. But, you know, the story I'm telling is that, you know, you can do your crazy stuff for D-modules and then you can apply a bunch of comparison theorems and then get consequences for classical automorphic forms, which is just, you know, mayhem. Will I talk more about it? No, I mean, this is pretty much everything I know. Yeah. Tomorrow you're going to talk more about it, right?

而且它本来也不该有。但是，你知道，我在讲的这个故事是，你知道，你可以在 D-模上搞你那些疯狂的东西，然后你可以用一堆比较定理，然后就得到对经典自守形式的推论，这简直就是，你知道，一片混乱。我会多讲一些吗？不，我是说，这基本就是我知道的全部了。对。明天你会多讲一些，对吧？

**[02:12:56–02:13:25]** p18 · §5.2 · 题外

> Tomorrow night, maybe I'll talk more about it. Yeah, I don't know. Mostly about the local systems, I guess. Oh, I see. We'll see. We'll find out what the problem is tomorrow. I'm as eager to know as you are. I said, what should we do if you take the curve over F_p and sheets with F_p positions? Like a tab, sheets with one Bun_G. Is it understandable? It's probably...

明天晚上，也许我会多讲一些。对，我不知道。大概主要是关于局部系统的，我猜。哦，我明白了。看吧。明天我们就会发现问题是什么了。我跟你一样急于知道。我说的是，如果把曲线取在 F_p 上，再取带有 F_p 位置〔?〕的层，那该怎么办？像是〔?〕，在 Bun_G 上的层。这能理解吗？大概……

**[02:13:25–02:13:58]** p18 · §5.2 · 题外

> All right, let's let everyone go. It's been a 15-minute question session. All right, thanks. product.

好了，我们放大家走吧。问题环节已经 15 分钟了。好，谢谢。product〔?〕
