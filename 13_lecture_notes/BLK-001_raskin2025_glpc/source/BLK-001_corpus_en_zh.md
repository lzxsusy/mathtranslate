# Sam Raskin, 2025-07-11, 射影曲线上的几何 Langlands（第 5 讲）— 英中对照

英文＝转写纠错稿，中文＝对照讲义术语表（`glossary.tsv`，185 条冻结）译出，每块一行元数据。
听不清处以 `〔?〕` 标出。


## §5.1 Whittaker 系数

**[00:00:01–00:01:28]** p16 · §5.1 · `sec:5.1` · 引子

> Let me just say, okay, so the goal I want to, okay, the motto I want to explain right now is that this Rep(G∨)_Ran lets us glue all the Whittaker coefficients of a g-module, not d-module, of a sheaf on Bun_G, an automorphic sheaf. So here's the so the assertion that goes into this is called the Casselman–Shalika formula so okay so first let me just say briefly how Whittaker coefficients work for reductive groups so we explained the case of PGL2 before let me just very briefly say what what you should keep in mind so Whittaker I should say this is sort of the same thing as like Fourier in the setup it's just somehow sometimes we use Whittaker

我就说一下，好，那么我想——好，我现在想解释的这句口号是：这个 Rep(G∨)_Ran 让我们能把一个 g-模——不是 d-模——也就是 Bun_G 上的一个层、一个自守层的所有 Whittaker 系数粘在一起。那么这里的——那么进到这里的这个断言叫做 Casselman–Shalika 公式，好，所以首先我简单说一下，对约化群来说 Whittaker 系数是怎么运作的；之前我们解释过 PGL2 的情形，我就非常简短地说一下你该记住什么。那么这个 Whittaker——我应该说，在这个设置里它大致就相当于 Fourier 变换，只是不知怎么的，有时候我们用 Whittaker

**[00:01:29–00:02:35]** p16 · §5.1 · `def:whittaker0` · 定义

> maybe to emphasize that it's for higher rank groups or but also people use it for GL2. So let me just very briefly say what the setup is. So first let me explain this basic functor. It's just completely imitating what we did before for PGL2. So okay so before we had this Bun^Ω_N so I'm going to do exactly the same kind of thing here so I'll take bundles for the Borel and then I'm going to fiber product over bundles with the torus with a certain point which is a rho-check of omega the one forms on the curve and by definition this is rho-check which is an honest co-character of omega to the one half so this is just a certain point so I just

也许是为了强调它是给高阶群的，或者——但人们也把它用在 GL2 上。那么我就非常简短地说一下这个设置是什么。首先我解释这个基本的函子。它完全是在模仿我们之前对 PGL2 所做的。好，那么之前我们有这个 Bun^Ω_N，所以我要在这里做完全一样的事情：我取 Borel 的丛，然后在丛上作纤维积——用环面，带一个特定的点，也就是 ω 的 ρ∨；ω 是曲线上的一次形式，而按定义这是 ρ∨，它是 ω^{1/2} 的一个货真价实的余特征，所以这只是一个特定的点，所以我只是

**[00:02:35–00:03:51]** p16 · §5.1 · `def:whittaker0` · 定义

> remark that if I, okay, so here, first of all, rho-check is equal to the sum of the positive co-roots, like usual, and if I take the fiber instead over the trivial bundle, then I get Bun_T by definition, Bun_N by definition in the above formula. So this is, you can think of it as a twisted version of Bun_N, and then for each simple root, or each simple, I don't know, root or co-root, each node of the Dynkin diagram, I have a map from N to G_a, and if you think about how I normalise things here,

说明一下，如果我——好，那么这里，首先，ρ∨ 等于正余根之和，和通常一样；而如果我改为取平凡丛上的纤维，那么按定义我得到 Bun_T，在上面的公式里按定义得到 Bun_N。所以这个，你可以把它想成 Bun_N 的扭曲版本；然后对每个单根，或者每个单的——我也不知道是根还是余根——Dynkin 图的每个节点，我有一个从 N 到 G_a 的映射，而如果你想想我这里是怎么归一化的，

**[00:03:51–00:05:04]** p16 · §5.1 · `def:whittaker0` · 定义

> this is going to give rise to a map from Bun^Ω_N for n to a Bun^Ω_{G_a} as we defined it before so this is this sort of say like R gamma of omega with a shift by one and now this maps to h1 of omega so let's say each simple root alpha i which we again identify by Serre duality with A1. Let me call this map psi i and then I'm going to define a map psi which is by definition the sum of the maps psi i over the the nodes of the Dynkin diagram. So then I use the same picture as before so this Bun_G mapping to Bun^Ω_N

这就会给出一个从 Bun^Ω_N（对 N 而言）到 Bun^Ω_{G_a} 的映射，就像我们之前定义的那样，所以这就是，比如说，RΓ(ω) 再作一个平移 1，然后它映射到 H^1(ω)。那么设每个单根 α_i，我们再一次用 Serre 对偶把它与 A1 等同。我把这个映射叫做 ψ_i，然后我要定义一个映射 ψ，按定义它是在 Dynkin 图的节点上这些映射 ψ_i 的和。那么我就用和之前一样的图景，Bun_G 映射到 Bun^Ω_N

**[00:05:04–00:06:20]** p16 · §5.1 · `def:whittaker0` · 定义

> by a canonical projection and mapping to A1 by this character psi. This gives rise to this functor coeff_0 as in the PGL2 case. And then we have a variant from like before. So if I take D, a divisor on X with values in lambda check plus, these are the dominant co-weights of G, then I can define rho check of omega of minus D and so this is going to be a certain bundle for the torus and then I get this Bun_N

通过一个典范投影，并通过这个特征 ψ 映射到 A1。这就给出这个函子 coeff_0，和 PGL2 的情形一样。然后我们有一个和之前类似的变体。那么如果我取 D，X 上的一个取值在 λ∨+ 中的除子——这些是 G 的支配余权——那么我可以定义 ρ∨(ω(-D))，于是这会是环面的某个丛，然后我得到这个 Bun_N

**[00:06:20–00:07:19]** p16 · §5.1 · `ex:pgl2-whittaker` · 例

> omega of minus D, and this will have some character, psi D to A1, and a map to Bun_G, and then again, this whole picture, so this whole picture gives rise to a functor that I'm going to call coefficients of D. So let me just give some examples briefly so just to make contact with what we were saying before so in the case of PGL2 D is just a so it's a you're supposed to think of it as a divisor with values and dominant co-weights so let me emphasize what this means it's a maybe a formal sum like this where these are dominant co-weights and these are points on the curve so in this case my D is just a

ω(-D)，而它会有某个特征 ψ_D 到 A1，以及一个到 Bun_G 的映射，然后同样，这整个图景——这整个图景给出一个函子，我要把它叫做 D 的系数，也就是 coeff_D。那么我简短地给几个例子，好和之前我们说的对上。那么在 PGL2 的情形，D 只是一个——所以它是一个——你应该把它想成一个取值在支配余权中的除子，那么我强调一下这是什么意思：它也许是像这样的形式和，其中这些是支配余权，而这些是曲线上的点，所以在这个情形我的 D 只是一个

**[00:07:19–00:08:43]** p16 · §5.1 · `ex:gm-whittaker` · 例

> Z greater than or equal to zero value divisor and in other words it's just an effective divisor and we get the same coeff_D as before and as another example even more trivial is that if G is equal to GM then all of a sudden D is an arbitrary divisor and our resulting functor of D-th coefficient from these sheaves on bun-GM to vector spaces takes the fiber at the point O of D. So this is supposed to make contact with that first lecture about class field theory. So in some sense, when I was characterizing my automorphic sheaf for you, I told you what its values were at every O of D.

取值在 Z≥0 中的除子，换句话说它只是一个有效除子，而我们得到和之前一样的 coeff_D。再举一个更平凡的例子：如果 G 等于 G_m，那么突然间 D 就是任意除子，而我们得到的第 D 个系数的函子，从 Bun_{G_m} 上的这些层到向量空间，取的就是在点 O(D) 处的纤维。这应该是要和第一讲关于类域论的内容对上。所以在某种意义上，当我给你们刻画我的自守层时，我告诉了你们它在每个 O(D) 处的取值。

**[00:08:45–00:09:43]** p16 · §5.1 · 题外

> and then we proved the existence. Questions about this before I go on? So this is supposed to be just like, here's the same thing we did before but now generalized to reductive groups. That hasn't happened yet. Yeah. In the long arc, I'm explaining that. Other questions? Okay, so the... Okay, so the...

然后我们证明了存在性。在我继续之前，关于这个有问题吗？这应该是就像——这就是我们之前做过的同一件事，只是现在推广到了约化群。那还没有发生。对。在长远的脉络里，我正是在解释那一点。其他问题？好，那么这个……好，那么这个……

**[00:09:46–00:11:08]** p16 · §5.1 · `thm:casselman-shalika` · 定理

> OK, so now there's a formula, which is called the Casselman–Shalika formula, which is due to Frenkel, Gaitsgory, and Vilonen. And it says the following. OK, all of this is modulo cohomological shifts and signs that I can't get right. So if D is equal to a divisor, where, again, these are all dominant co-weights, and let me emphasize that I write the divisor in sort of reduced form in this formula. Then it gives a formula for the d-th coefficient of a sheaf F and then it says that this is computed as follows. So it says that it's equal to the zeroth coefficient of another sheaf

好，那么现在有一个公式，叫做 Casselman–Shalika 公式，它是 Frenkel、Gaitsgory 和 Vilonen 的。它说的是下面这样。好，所有这些都是模掉上同调平移和符号的——那些我搞不对。那么如果 D 等于一个除子——这里再一次，这些都是支配余权——并且我要强调，在这个公式里我把除子写成一种约化形式。那么它给出一个层 F 的第 D 个系数的公式，然后它说这个是这样算出来的。它说它等于另一个层的第零个系数

**[00:11:08–00:13:04]** p16 · §5.1 · `thm:casselman-shalika` · 定理

> okay let me think if I have better notation maybe not so so what this means is the following so the sort of so in other words what you do is the following so you take these representations so I so for each one of these dominant cohates I can form an irreducible representation now given the point xi I can sort of form the following object. So this is some kind of object of this representation's tensor with just a sheaf on x, where the sheaf on x is just the skyscraper sheaf at the point. Then I can tensor these over all indices i, and that's going to give rise to an object of

好，让我想想我有没有更好的记号，也许没有，那么——那么这意味着下面这样。那么，换句话说，你要做的是下面这些：你取这些表示，那么我——对每个这些支配余权，我可以构造一个不可约表示；现在，给定点 x_i，我可以构造下面这个对象。这是这个表示与 X 上一个层作张量得到的某种对象，其中 X 上的层就是该点处的摩天层（skyscraper sheaf）。然后我可以对所有指标 i 作张量，那会给出一个……的对象

**[00:13:04–00:13:53]** p16 · §5.1 · `thm:casselman-shalika` · 定理

> you know uh uh rep g check I mean like it's an i-tuple of representations tensor she-fun x to the i or I can even uh send these to this Rep(G∨)_Ran um so I act by the corresponding Hecke functor and then I extracted zeroth Whittaker coefficient and then uh uh and and then I um I get coeff_D

你知道，呃呃，Rep(G∨)——我是说，它是表示的 i-元组张上 X^i 上的层，或者我甚至可以，呃，把这些送到这个 Rep(G∨)_Ran，嗯，于是我让相应的 Hecke 函子作用，然后我取出第零个 Whittaker 系数，然后，呃呃，然后，然后我，嗯，就得到 coeff_D

**[00:13:58–00:14:35]** p16 · §5.1 · `thm:casselman-shalika` · 注

> and let me say this really this really has some some content to it so what you should picture is like this isn't like In some sense, it's a kind of natural theorem to imagine, because, at least at this point in the discussion, because we have these two kinds of objects. We have these Whittaker coefficients, which are kind of indexed by points and by dominant co-weights. We also have these Hecke functors, which are indexed by the same sort of data. And so the question is, like, what's the relationship between the two of them? And that's what this is expressing. Let me just, I'm worried that looks too much like a D. It's really a zero.

让我说一句，这个……这确实是有一些内容的。所以你应该想象的图景是这样的：这并不像……在某种意义上，这是一个很自然会想到的定理，因为至少讨论到这一步，因为我们有这两类对象。我们有这些 Whittaker 系数，它们大致是由点和由支配余权来指标的。我们还有这些 Hecke 函子，它们由同一类数据来指标。所以问题就是：这两者之间的关系是什么？而这正是这里所表达的东西。让我……我担心那个看起来太像 D 了。它其实是一个零。

**[00:14:36–00:15:50]** p16 · §5.1 · `thm:casselman-shalika` · 注

> And yeah, maybe I should say this was the composition of the Hecke functors. Arbitrary sheaf, yeah. Yeah, no assumptions. Yeah, so somehow. What was that? I didn't technically say divisor. I never wrote that word divisor when we talked about it. Overrun space, yeah, exactly. We did some Hecke action like that, and it's just exactly that object. So yeah, that's what I'm trying to express here, is like, if you kind of draw this picture, I was trying to say like, this is sort of how I think about

然后，对，也许我应该说，这是 Hecke 函子的复合。任意层，对。对，没有任何假设。对，所以不知怎么地。那是什么？我严格来说并没有说除子。我们讨论它的时候，我从来没有写过“除子”这个词。在 Ran 空间上，对，正是如此。我们做了那样的某种 Hecke 作用，而它就恰好是那个对象。对，所以这就是我在这里试图表达的东西，就是说，如果你把这张图画出来，我想说的是，这大致就是我对……的思考方式

**[00:15:50–00:17:10]** p16 · §5.1 · `thm:casselman-shalika` · 注

> let me do it x1 and x2 this is the sort of thing I think of as like defining an object of this Rep(G∨)_Ran and I take this particular object and then I do that particular Hecke functor and then I extract the zeroth Fourier coefficient that's the same as the Fourier coefficient defined by this divisor that's the assertion right, Casselman–Shalika didn't work in geometric language yeah so this is this is something which is absolutely true in in the classical world and yeah let me just make a remark so just to make connections with what we were saying before so imagine that f-sigma is our normalized eigenschief so so just let me just imagine this for a second so

让我把它写成 x1 和 x2，这就是我理解为定义了 Rep(G∨)_Ran 中一个对象的那类东西，然后我取这个特定的对象，再做那个特定的 Hecke 函子，然后我提取第零个 Fourier 系数，这与由这个除子所定义的 Fourier 系数是同一个，这就是那个断言，对吧。Casselman–Shalika 并不是用几何语言工作的，对。所以这是……这是在经典世界里绝对成立的事情。对，让我就说一句，为了和我们之前所说的建立联系。所以想象 F-sigma 是我们的归一化特征层，那么……让我就想象一下这个，先这样。

**[00:17:10–00:17:47]** p17 · §5.1 · `def:normalized` · 定义

> So this coefficient, so normalized here means that I've fixed an isomorphism with this one-dimensional vector space. Then we know the following. So this H, if you check x, maybe it's tuple of representations and tuple of points. Let me maybe put it this way. I don't know.

所以这个系数，这里“归一化”的意思是我固定了与这个一维向量空间的一个同构。那么我们知道下面这件事。所以这个 H，如果你核对一下 x，也许它是表示的元组和点的元组。让我也许这样说吧。我不知道。

**[00:17:47–00:18:51]** p17 · §5.1 · `def:normalized` · 定义

> of F-sigma, so then this is supposed to be isomorphic to the, to F-sigma, and then by the Hecke property, this is tensoring with these representations, so, okay, tensor, but then tensor product over I, with a, I take my local system sigma, I take my representations, I twist the representation V lambda check by sigma, and then I take its fibre at the point XI, So this is what the Hecke property says. And so now, what the Casselman–Shalika formula then implies is that the coefficient for this D, so let me take D here, let's be in the same regime, this coeff_D of F sigma is equal to this coeff_0,

……属于 F-sigma，那么这应该同构于……同构于 F-sigma，然后由 Hecke 性质，这就是与这些表示做张量积，所以，好，张量，但接着是在 I 上做张量积，用……我取我的局部系统 sigma，我取我的表示，我把表示 V lambda check 用 sigma 扭一下，然后我取它在点 XI 处的纤维。这就是 Hecke 性质所说的。那么现在，Casselman–Shalika 公式所蕴含的就是，对这个 D 的系数，所以让我把 D 取在这里，让我们处在同一个情形里，这个 F sigma 的 coeff_D 等于这个 coeff_0，

**[00:18:52–00:19:55]** p17 · §5.1 · `def:normalized` · 定义

> of F-sigma tensor with this same tensor product. But of course, by the normalisation, this is just the same thing as this V lambda check i sigma i. And so this is the sort of formula we wrote on Wednesday. It was supposed to be... characterizing this automorphic sheaf for PGL2. And yeah, we extracted this sort of formula, I said, from the theory of modular forms. So I said, in the theory of modular forms, they tell you this is the formula for the Hecke eigenfunction that Langlands theory predicts. And that, well, at that moment, we hadn't talked about Hecke functions yet. And I just said, this is a formula. It's a formula you can understand. It's very concrete.

……F-sigma 与同一个张量积的张量积。但当然，由归一化，这只不过是和这个 V lambda check i sigma i 同一个东西。所以这就是我们周三写下的那类公式。它本来是要……刻画 PGL2 的这个自守层。对，我们提取出了这类公式，我说过，是从模形式理论中来的。所以我说过，在模形式理论中，他们告诉你这就是 Langlands 理论所预言的 Hecke 特征函数的公式。而那，嗯，那个时候我们还没有讲过 Hecke 函数。我只是说，这是一个公式。这是一个你能理解的公式。它非常具体。

**[00:19:55–00:20:14]** p17 · §5.1 · `rem:q-expansion` · 注

> for what the q-expansion of the modular form is. And, but there was no, there was no Hecke operators yet. And so if you actually want to, like, where does that formula come from? So it comes from basically the Casselman–Shalika formula in the simplest setting of modular forms for GL2. So already there, it has some...

……关于模形式的 q-展开是什么。而且，但那时还没有，还没有 Hecke 算子。所以如果你真想知道，比如说，那个公式是从哪里来的？它基本上来自 GL2 模形式这个最简单情形下的 Casselman–Shalika 公式。所以已经在那里，它就有一些……

**[00:20:14–00:20:43]** p17 · §5.1 · `rem:q-expansion` · 注

> some content. Yeah, I'm just trying to make contact with Roman's comment. So this, in some sense, not only is the formula a categorification of something that's, you know, classical, I don't know, 1981 or something like this for general reductive groups, but that even just this whole discussion is completely parallel to the discussion that I sort of blackboxed about modular forms. It's completely imitating some story about where you get the Q series for the...

……一些内容。对，我只是想和 Roman 的评论对接一下。所以这个，在某种意义上，不仅这个公式是某个东西的范畴化——你知道，经典的，我不知道，1981 年左右，对一般约化群的——而且甚至整个这番讨论都完全平行于我前面当作黑箱处理的那套关于模形式的讨论。它完全是在模仿某个故事，关于你从哪里得到……的 Q-级数。

**[00:20:43–00:21:21]** p17 · §5.1 · `rem:q-expansion` · 注

> automorphic form from, right, which, yeah, Andre made a comment earlier also that That for GLN, this sort of formula is due to Shalika and Piotetsky-Shapiro, and that's absolutely true. In fact, the discussion goes through for any reductive group, but the point of GLN is that they could show that you can recover automorphic forms from their Fourier expansions, which isn't true for automorphic forms for SP4. Okay, so...

……自守形式，对吧，那个，对，Andre 之前也评论说，对 GLN，这类公式归功于 Shalika 和 Piatetski-Shapiro，这完全正确。事实上，这套讨论对任何约化群都行得通，但 GLN 的重点在于他们能证明你可以从自守形式的 Fourier 展开恢复出自守形式，而这对 SP4 的自守形式并不成立。好，那么……

**[00:21:22–00:23:11]** p17 · §5.1 · `eq:5.1` · 构造

> also by Piatetski-Shapiro so the so yeah so okay so now now how do we glue so I'm going to give a construction so okay so let me give this sort of a name so I have some kind of fundamental pairing which is I take this Rep(G∨)_Ran I tensor with these sheaves on Bun_G, I do the Hecke action, and then I map to vector spaces using this coeff_0. And so what Casselman–Shalika is saying is that this fundamental pairing, in some sense, it exactly has the knowledge, well, this fundamental pairing has the knowledge of all Fourier coefficients in it, or all Whittaker coefficients in it.

……也是 Piatetski-Shapiro 的。所以，对，好，那么现在，现在我们怎么粘合？所以我要给出一个构造。好，那么让我给这个起个名字。所以我有某种基本配对，就是：我取这个 Rep(G∨)_Ran，我把它与 Bun_G 上的这些层做张量积，我做 Hecke 作用，然后用这个 coeff_0 映到向量空间。那么 Casselman–Shalika 所讲的就是，这个基本配对，在某种意义上，它恰好含有……嗯，这个基本配对包含了所有 Fourier 系数的信息，或者说所有 Whittaker 系数的信息在里面。

**[00:23:12–00:23:50]** p17 · §5.1 · `eq:5.1` · 构造

> I'm using those two terms synonymously. And in some sense, exactly this information. At least if you think at kind of a pointwise level, it's sort of exactly this information. Sort of at a pointwise level, it has exactly this information. But categorically, this is a better assertion. So yeah. So I'll say more about this in just a moment.

我把这两个术语当作同义词使用。而在某种意义上，恰好就是这些信息。至少如果你在逐点层面上想，它大致就恰好是这些信息。在逐点层面上，它恰好有这些信息。但在范畴层面，这是一个更好的断言。对。那么我过一会儿会多讲一点这个。

**[00:23:50–00:24:45]** p17 · §5.1 · `eq:5.1` · 构造

> I'm going to say that it broke this problem of gluing. OK, so there's a sort of a couple of general constructions, I want to say. OK, so first, there's a functor from this Rep(G∨)_Ran to vector spaces, which I'm going to call gamma. And it's just like gamma is equal to hom out of the trivial object.

我打算说，它攻破了这个粘接的问题。好，所以我想说，有那么几个一般的构造。好，那么首先，有一个从这个 Rep(G∨)_Ran 到向量空间的函子，我把它叫做 gamma。它其实就是 gamma 等于从平凡对象出发的 hom。

**[00:24:45–00:25:12]** p17 · §5.1 · `eq:5.1` · 构造

> So I haven't completely emphasized this, but maybe, okay, I was saying, like, pictures kind of like this with representations and points are kind of what objects, maybe sheaves, are what objects of Rep(G∨)_Ran are. And let me make an assertion that you get the same picture if you stick the trivial representation at another point. That's the idea that the trivial representation acts by the identity. It gives you the identity Hecke-Funkter, so this was absorbed into the kind of relations. And so this...

所以我还没有完全强调这一点，不过也许，好，我刚才在说，像这样的图景——表示和点——差不多就是对象，也许是层，就是 Rep(G∨)_Ran 的对象是什么。让我做一个断言：如果你把平凡表示放到另一个点上，你会得到同样的图景。这就是平凡表示按恒等作用的想法。它给你恒等的 Hecke 函子，所以这已经被吸收进那些关系里了。于是这……

**[00:25:12–00:26:02]** p17 · §5.1 · `eq:5.1` · 构造

> this unit object it's sort of like the trivial representation sitting at some point or any point or maybe no points and it's a little bit of a of a funny thing but but this this is triv so this is like the the unit object in our symmetric monoidal structure and then there's some general construction which goes under the name of like categorical duality and it's confusing the first time you see it which says that if you're given some C

这个单位对象，它差不多就像是平凡表示坐在某个点上，或者任意一个点上，或者也许没有点，这有点、有点古怪，但、但这、这就是 triv，所以这就像是我们的对称幺半结构里的单位对象，然后有某个一般构造，名字叫做范畴对偶，第一次见到它会让人困惑，它说的是：如果你给定某个 C

**[00:26:03–00:27:08]** p17 · §5.1 · `eq:5.1` · 构造

> a category, then, and you're given a pairing between this Rep(G∨)_Ran with C into vector spaces, or actually any category D, that this is the same thing, so let me call this pairing B, for sort of bilinear pairing, that this is equivalent to a functor from C into Rep(G∨)_Ran. And so if you like squint and think think about vector spaces and like duality and vector spaces you might think I'm missing a dual here and there's an implicit claim that this thing is self-dual but so here's going to be the the dictionary so if I want to take my functor f and okay so

一个范畴，那么，并且给定这个 Rep(G∨)_Ran 与 C 之间的一个配对，取值到向量空间，或者其实到任意范畴 D 都一样，那么这等价于一个从 C 到 Rep(G∨)_Ran 的函子。所以如果你眯着眼想，想想向量空间和类似的对偶、向量空间，你可能会觉得我这里漏了一个对偶，这里有一个隐含的断言：这个东西是自对偶的。但那么接下来就是那本字典，所以如果我想取我的函子 f，好那么

**[00:27:12–00:27:34]** p17 · §5.1 · `eq:5.1` · 构造

> OK, so here's what I'll do. So I'm trying to tell you what my functor f is. And the functor f associated with this b. And I can't exactly, I can write a formula that characterizes what this object is. And I'll do that by taking the inner product against any object. Maybe I called it convolution yesterday with the star.

好，那么我这样做。我想告诉你们我的函子 f 是什么。与这个 b 相伴的函子 f。我没法精确地——我可以写一个公式来刻画这个对象是什么。我通过取与任意对象的内积来做到这一点。也许我昨天把它叫做与星号的卷积。

**[00:27:35–00:28:03]** p17 · §5.1 · `eq:5.1` · 构造

> with inner product against them, G is, and so this is going to be this pairing applied to F box times G, no, G box times F, and this formula is true for every F in C and for every G in a Rep(G∨)_Ran, and this is, so to say, like on the left board. It's, I'm out of the unit object.

取与它们的内积，G 是，所以这将把这个配对作用到 F box 乘 G，不，G box 乘 F，这个公式对 C 里的每个 F 和 Rep(G∨)_Ran 里的每个 G 都成立，而这，可以说是，就像在左边黑板上那样。这是，单位对象我讲完了。

**[00:28:05–00:28:53]** p17 · §5.1 · `eq:5.1` · 构造

> And the assertion here, which again, it's not a deep assertion by any means, states that, at least once you have the categorical machinery set up, but it's not the kind of categorical machinery that you learn from Saunders-McLean's book or something. but the assertion is that once you have a pairing like this there's an exact there's a unique functor f characterized by this formula and moreover if you have this functor f then you get a bilinear pairing well according to this formula but that's a that's a bijection or it's an equivalence of categories if you like so

这里的断言，再说一次，它绝不是什么深刻的断言，它说的是，至少在你把范畴机器搭好之后，但这可不是你从 Saunders-McLean 的书里学到的那种范畴机器。但断言是：一旦你有这样一个配对，就存在一个精确的——存在唯一的函子 f 由这个公式刻画，而且，如果你有这个函子 f，那么你就得到一个双线性配对，嗯，按这个公式，而这是一个双射，或者如果你愿意，是范畴的等价，所以

**[00:28:57–00:29:20]** p17 · §5.1 · `eq:5.1` · 构造

> Yeah, that's exactly right. So what I'm really implicitly saying is that this category, Rep(G∨)_Ran, is self-dual. And what does it mean to show a vector space is self-dual? You have to construct an inner product. And this is what my inner product is, is you take two objects of this Rep(G∨)_Ran, you tensor them, and then you take com from the unit. So this shouldn't be such a huge shock, because if you think about, well, OK.

对，完全正确。所以我真正在隐含地说的就是，这个范畴 Rep(G∨)_Ran 是自对偶的。而要证明一个向量空间是自对偶的，这意味着什么？你得构造一个内积。而我的内积就是这个：你取 Rep(G∨)_Ran 的两个对象，把它们张量起来，然后从单位取 com。所以这不应该那么令人震惊，因为如果你想想，嗯，好。

**[00:29:20–00:29:58]** p17 · §5.1 · `eq:5.1` · 构造

> This kind of thing works for RepG, for instance. If you want to know a representation, it's enough to know how to tensor it against any other representation and then take invariance. You can figure out what your representation is based off of that arbitrary group. Other questions? Okay, so what we'll do is we'll reinterpret our pairing. Now, as a functor...

比方说，这类事情对 RepG 也成立。如果你想知道一个表示，只要知道如何把它与任何其他表示张量，然后取不变量就够了。你可以根据那个任意的群弄清楚你的表示是什么。还有其他问题吗？好，那么我们要做的是重新解释我们的配对。现在，作为一个函子……

**[00:30:03–00:31:41]** p17 · §5.1 · `thm:coeff-ff` · 定理

> from the sheaves on Bun_G to this Rep(G∨)_Ran using this formal procedure. And let me call this coefficient ultimate or something. So this is the sort of best version of q-expansion for reductive groups. And so now the, okay, so first let me just state a theorem, which is like, the, yeah, how should I say this? So this theorem, okay, you can find it in some mix of papers by like Dario Beraldo, but then it's sort of following ideas from this Frenkel-Gaitsgory-Volonin states that this functor of ultimate Whittaker coefficients, that this is fully faithful on the cuspidal category.

从 Bun_G 上的层到这个 Rep(G∨)_Ran，用这个形式化的程序。我把它叫做终极系数之类的。所以这是对约化群而言 q-展开的某种最佳版本。那么现在，好，首先让我陈述一个定理，它像是，那个，对，我该怎么说呢？这个定理，好，你可以在 Dario Beraldo 等人的一些论文混合中找到，但它其实是遵循 Frenkel–Gaitsgory–Vilonen 的想法，它说的是：这个终极 Whittaker 系数的函子，它在尖点范畴上是全忠实的。

**[00:31:48–00:32:25]** p17 · §5.1 · `thm:coeff-ff` · 注

> in the case of GLN. And let me just say, somehow for PGL2 at least, you actually can just imitate the proof of Fourier inversion. You need a little bit more ingredients than I've said so far, but you can do this. And in the case of GLN, then you imitate the work that came up before by Piatetski-Shapiro.

在 GLN 的情形。让我只说，不知怎么地，至少在 PGL2 的情形，你其实可以直接模仿 Fourier 反演的证明。你需要比我到目前为止说的多一点点原料，但你可以做到。而在 GLN 的情形，你就模仿 Piatetski-Shapiro 之前提出的工作。

**[00:32:25–00:33:32]** p17 · §5.1 · `thm:coeff-ff` · 注

> and Shalika. And so in this sense, this is me giving an answer by way of theorem to Roman's question. So in what sense does this Rep(G∨)_Ran solve the problem of gluing? So what it does is it gives us this sort of home. It's not as elementary an object as sheaves on a configuration space of points by any means, but it does solve the job of of gluing together all the Whittaker coefficients, kind of giving nothing more, nothing less, and at least at the sort of point-wise level. And it has the property that it doesn't break up as a product over infinitely many factors anymore. So in particular, the functor can be fully faithful. And so this kind of answers this question from earlier in the week of like, how do you,

还有 Shalika。所以在这个意义上，这就是我以定理的方式对 Roman 的问题给出的一个回答。那么 Rep(G∨)_Ran 在什么意义上解决了粘合的问题呢？它所做的是给了我们这样一个家。它绝不是像点构型空间上的层那样初等的对象，但它确实完成了把所有 Whittaker 系数粘到一起这件事，可以说不多不少，至少是在逐点的层面上。而且它具有这样的性质：它不再分解为无穷多个因子的乘积。所以特别地，这个函子可以是全忠实的。那么这就在某种程度上回答了本周早些时候的那个问题，就是，你怎么，

**[00:33:32–00:34:10]** p17 · §5.1 · `thm:coeff-ff` · 注

> How do you, in the geometric setting, get this sort of assertion, totally naive in the world of modular forms, that you can recover a, let's say, cuspidal modular form from its q-expansion? And the answer that scientists come up with, and, okay, there's different versions of this answer at different times, but they kind of all eventually lead to this road. Yeah. I would say it's this one on this board.

你怎么在几何设定下得到这样一个断言——在模形式的世界里这完全是朴素的——也就是你可以从一个尖点模形式，比如说，从它的 q-展开把它恢复出来？而科学家们给出的答案，好，这个答案在不同时期有不同的版本，但它们最终都大致通向这条路。对。我会说就是这块黑板上的这一个。

**[00:34:19–00:34:50]** p17 · §5.1 · `thm:coeff-ff` · 注

> Yeah. I'm just being a little bit cautious, I should say. But yeah, we'll get there for other groups. But yeah, I mean, maybe a more precise assertion, but no one's really worked this out. But it should be that if you do this for the group SL2, let's say, suppose G is PGL2, G-check is SL2, then this Rep(G∨)_Ran has some sort of stratification where all of its subquotients are exactly sheaves on these symmetric powers of the curve.

对。我得说，我只是有点谨慎。不过对，对其他群我们也会走到那一步。不过对，我是说，也许有一个更精确的断言，但还没有人真正把它做出来。但应该是这样的：如果你对群 SL2 做这件事，比如说，假设 G 是 PGL2，G-check 是 SL2，那么这个 Rep(G∨)_Ran 有某种分层，它的所有子商恰好都是这条曲线的这些对称幂上的层。

**[00:34:50–00:35:31]** p17 · §5.1 · 题外

> so that's it I'm sure that's a correct statement no one's really like done the work to sort of formally prove that but so so that would be my that would be the for me the that's the picture I have about how it how it glues together all of these these data that means ultimate yeah it's like okay so now I want to start talking about this categorical geometric Langlands equivalence

就是这样。我确信那是一个正确的陈述，只是还没有人真正去做那种形式化的证明。所以，那会是我的——那对我来说就是——这就是我关于它如何把所有这些数据粘合起来的图景，也就是说，最终……对，就像这样，好，那么现在我想开始讲这个范畴化的几何 Langlands 等价，


## §5.2 范畴化的几何 Langlands 等价

**[00:35:31–00:36:42]** p17 · §5.2 · `sec:5.2` · 引子

> with these sort of preliminaries out of the way okay so so there's a new okay so I'm gonna now switch to the de Rham setting just to make my life easier okay so so we're kind of okay in the okay you can say other things in in other other settings but they take extra words and so I'm just going to to work in the setting of d-modules for definiteness. And so now there's going to be a new player, which is the space loxis-gcheck, also called loxis-gcheck with a de Rham sometimes to emphasize this. And so if gcheck is equal to gln, then this is the moduli space of rank n vector bundles on x

这些准备工作都做完了。好，那么，有一个新的——好，那么我现在要换到 de Rham 设定，只是为了让我自己省点事。好，所以我们差不多——好，在——当然你在别的设定里也可以说别的东西，但那要多费些话。所以为了确定起见，我就只在 D-模的设定里工作。那么现在会出现一个新的角色，也就是空间 LS_{G∨}，有时也叫带 de Rham 的 LS_{G∨}，以强调这一点。那么如果 G-check 等于 GL_n，这就是 X 上秩 n 向量丛的模空间，

**[00:36:43–00:38:09]** p17 · §5.2 · `sec:5.2` · 构造

> with a connection and okay all my connections are flat but especially all connections on curves are flat and so okay so let me just make a remark so so in other words this is some like one of the really nice things about the de Rham setting is that you have this really lovely moduli space so it maps down to so there's sort of a forgetful map which is going to play no role down to bun G-check and modulo space of G-check bundles. And the fibers are just sort of affine. They're either empty or they're affine spaces. They're kind of all the connections on a given bundle. So there exists a canonical functor, which is called localisation from this G-check run to

带有联络。好，我所有的联络都是平坦的，尤其是曲线上的所有联络都是平坦的。所以，好，让我就说一句。换句话说，这是——de Rham 设定的一个真正的好处就是你有这个非常漂亮的模空间。所以它向下映射到——有一个遗忘映射，它不会起任何作用——向下到 Bun_{G-check}，也就是 G-check 丛的模空间。而纤维就只是仿射的。它们要么是空的，要么是仿射空间。它们大致就是给定丛上的所有联络。所以存在一个典范函子，叫做局部化，从这个 Rep(G∨)_Ran 到

**[00:38:09–00:39:22]** p17 · §5.2 · `ex:ev-loc` · 练习

> quasi-coh on this, LS_{G∨}, g-check, duram. And so let me just tell you how this works. So first, suppose I take a representation v in rep g-check, and I take a point in my curve. So this is going to give rise to this object inside of Rep(G∨)_Ran. Now, this point x, And my curve also gives rise to a map from local systems for a G-check de Rham to a, so this is sort of of x, so to say, to local systems on the, maybe the formal neighbourhood of this point, but of course this formal neighbourhood of the point is contractible, and so this is just, like all bundles are trivial but non-canonically, so this is a copy of the classifying stack.

也就是 LS_{G∨} 上的拟凝聚层，G-check 的 de Rham 版本。那么让我告诉你们这是怎么运作的。首先，假设我在 Rep(G∨) 里取一个表示 V，再取我曲线上的一点。那么这会给出 Rep(G∨)_Ran 里面的这个对象。现在，这个点 x——而我的曲线也给出一个映射，从 G-check de Rham 的局部系统到——这算是 x 的——可以说是到这个点的形式邻域上的局部系统，但当然这个点的形式邻域是可缩的，所以这就只是，比如所有丛都是平凡的，但不是典范地平凡，所以这就是分类叠的一个拷贝。

**[00:39:22–00:39:59]** p17 · §5.2 · `ex:ev-loc` · 练习

> Now I can interpret my representation as a quasi-coherent sheaf on this classifying stack. And I pull back to get a vector bundle. It's kind of called a valuation vector bundle sometimes for this V. So this is a vector bundle on locSys. I should drop it. And this is the image of this loc.

现在我可以把我的表示解释成这个分类叠上的一个拟凝聚层。然后我拉回，得到一个向量丛。它有时候被称作这个 V 的关联向量丛。所以这是 locSys 上的一个向量丛。我该把这个略去。而这就是这个 loc 的像。

**[00:39:59–00:40:40]** p17 · §5.2 · `ex:ev-loc` · 练习

> V tensor delta x. And the general construction is similar, but it's the same idea. So you should just think what this Rep(G∨)_Ran actually was. It was some kind of colimit of some stuff. And then you stare at the terms in the colimit, and you just run a version of this construction, remembering it to be symmetric monoidal. So to say, it's uniquely characterised by the formula I just wrote and a little bit of common sense.

V ⊗ δ_x。而一般的构造是类似的，但想法是一样的。所以你就该想一想这个 Rep(G∨)_Ran 到底是什么。它是某些东西的某种余极限。然后你盯着这个余极限里的那些项，就跑一遍这个构造的某个版本，同时记住它是对称幺半的。也就是说，它由我刚写下的那个公式再加一点常识唯一刻画。

**[00:40:47–00:42:13]** p17 · §5.2 · `thm:loc-adjoint` · 定理

> and then there's a theorem that I don't don't totally know how to how to attribute it's definitely due to Gaitsgory and maybe it's due to other people too like like Nick Rozenblyum and but exactly like which papers it occurs in it's a little bit complicated to track but but the assertion is the following so this this functor lobe has a fully faithful right adjoint. So this is another sense in which this Rep(G∨)_Ran is a good object. So in other words, so this right adjoint, okay, well, in other words, we get a fully faithful embedding of quasi-coherent sheaves on the space of local systems into this category Rep(G∨)_Ran.

然后有一个定理，我不太知道该怎么把它归到谁头上——它肯定是 Gaitsgory 的，也许也归功于其他人，比如 Nick Rozenblyum——但确切地说它出现在哪些论文里，追踪起来有点复杂——但这个断言是这样的：这个函子 loc 有一个全忠实的右伴随。所以这是 Rep(G∨)_Ran 是一个好对象的另一个意义。换句话说，这个右伴随，好，换句话说，我们得到一个从局部系统空间上的拟凝聚层到这个范畴 Rep(G∨)_Ran 的全忠实嵌入。

**[00:42:13–00:43:29]** p17 · §5.2 · 题外

> So now there's a theorem so yeah so like what am I trying to say so so um uh well you're okay you should have the following picture for these things so this Rep(G∨)_Ran it's something of kind of purely local nature like it I drew these pictures, and when I draw these pictures, I don't need to draw a genus-2 surface or something to emphasise what's happening. In other words, you can construct this Rep(G∨)_Ran sort of purely for any curve. It wasn't really important that it was a projective curve. Maybe take that with a slight grain of salt, but basically it doesn't really matter that it's a projective curve. And so it's something of, you should think of purely local nature. And so this is...

那么现在有一个定理，对，所以，我想说什么呢，所以，嗯，呃，好，你——对这些东西你应该有下面这幅图景：这个 Rep(G∨)_Ran，它是某种纯局部性的东西，比如我画了这些图，当我画这些图的时候，我不需要画一个亏格 2 的曲面之类的东西来强调正在发生什么。换句话说，你可以就纯粹地对任意曲线构造这个 Rep(G∨)_Ran。它是一条射影曲线并不真的重要。也许这话得稍稍打点折扣，但基本上它是不是射影曲线并不真的重要。所以它是某种——你应该把它想成纯局部性的。所以这就是……

**[00:43:29–00:43:55]** p17 · §5.2 · 题外

> kind of like the possible home for Fourier expansions of these automorphic sheaves. Now, in the Langlands philosophy, like, again, thinking about the case of modular forms, what's supposed to happen is that the q-expansions of modular forms are not supposed to be just like arbitrary q-expansions. They're supposed to have important arithmetic meaning. So if you have, for example, an eigenform, they're supposed to...

可以说是这些自守层的 Fourier 展开的可能归宿。那么，在 Langlands 哲学里，还是拿模形式的情形来想，应该发生的是：模形式的 q-展开不该只是随便什么 q-展开。它们应该带有重要的算术意义。所以比如你有一个特征形式（eigenform），它们应该……

**[00:43:55–00:44:24]** p17 · §5.2 · 题外

> connect to these kind of Galois representations, like the Fourier expansions should come from some kind of Galois representations. And maybe in general, if you have something that's not an eigenform, its q-expansion is still constrained by the q-expansions of eigenforms. And so this is kind of, you should think of these as kind of the possible q-series that are of this kind of, you know, global arithmetic flavour.

跟这类 Galois 表示联系起来，也就是说 Fourier 展开应该来自某种 Galois 表示。也许一般地，如果你手上的东西不是特征形式，它的 q-展开仍然受特征形式的 q-展开约束。所以这可以说是——你应该把这些看成具有这种整体算术意味的可能的 q-级数。

**[00:44:31–00:45:05]** p17 · §5.2 · 题外

> on a surface. Well, there's, yeah, there's no connection between G and G check. Oh, this kind of statement? Okay, I would think it absolutely works in higher dimensions. Yeah, there's nothing, yeah, I would want to be a little bit careful because there are certain things that behave more nicely for curves than for other things, but morally this is a correct statement in higher dimensions as well.

在一个曲面上。嗯，这个，对，G 和 G check 之间没有联系。哦，这类陈述？好，我会认为它在更高维绝对成立。对，没有什么，对，不过我想稍微小心一点，因为有些东西在曲线上比在别的东西上表现更好；但从精神上说，这在更高维也同样是正确的陈述。

**[00:45:06–00:45:37]** p17 · §5.2 · 题外

> like I know very well these sorts of statements also in topology where they're kind of easier to prove and there yeah absolutely the dimension of the manifold doesn't enter in at all so yeah it's not something about geometry of curves and if it happens to be curves it's for weird reasons but yeah I think it should be true yes let me just go ahead and say it is true in higher dimensions okay so so then there's a theorem which is due to

我在拓扑里也很熟悉这类陈述，那里它们比较容易证明，而且在那里，对，流形的维数完全不参与。所以对，这不是关于曲线几何的事，如果它恰好对曲线成立，那是出于奇怪的原因。但对，我认为它应该是对的——对，那我就干脆说它在更高维成立。好，那么接下来有一个定理，它属于

**[00:45:39–00:46:41]** p18 · §5.2 · `cor:coeff-factors` · 推论

> Drinfeld and Gaitsgory and it says the following so so you can think of it as as follows so well okay let me first write the corollary so the corollary is that if I take this this functor then this factors according to the following commutative diagram so we had these well sheaves which are now D modules on Bun_G. I had this mapping via this q-expansion principle to this Rep(G∨)_Ran. Inside of here is this quasi-coh of LS_{G∨} g-check and what they say is that the functor factors like this and we call this

Drinfeld 和 Gaitsgory，它说的是下面这个。所以你可以这样来理解。那么，好，让我先写下推论。推论是：如果我取这个——这个函子，那么它按照下面这个交换图来分解。所以我们有这些——嗯，层，它们现在是 Bun_G 上的 D-模。我通过这个 q-展开原则把它映到这个 Rep(G∨)_Ran。这里面是 LS_{G∨} 的拟凝聚层，g-check，而他们说这个函子这样分解，我们把这个

**[00:46:41–00:47:45]** p18 · §5.2 · `thm:action-factors` · 定理

> this functor, the coarse version of the Langlands functor. So I'll comment more on this in just a second. But the actual theorem of Drinfeld-Gaitsgory that implies this says that the action of Rep(G∨)_Ran on D of Bun_G factors over this localisation functor. In other words, what that means is there's this sort of quotient functor of symmetric monoidal, and the statement is that there exists a unique action of this quasi-co of LS_{G∨} G-check on D modules on Bun_G, inducing the Hecke action. And so a formal corollary of that statement is that you get that, so to say, the Q expansions, the Fourier expansions of automorphic sheaves automatically satisfy this sort of global

这个函子称为 Langlands 函子的粗糙版本。这一点我待会儿再多说几句。但真正蕴含这一点的 Drinfeld–Gaitsgory 定理说的是：Rep(G∨)_Ran 在 Bun_G 的 D-模上的作用，越过这个局部化函子分解。换句话说，这意味着存在这样一个对称幺半的商函子，而陈述是：存在 LS_{G∨} 的拟凝聚层、g-check 在 Bun_G 上的 D-模上的唯一作用，诱导出 Hecke 作用。于是这个陈述的一个形式推论就是：你会得到，可以说，自守层的 Q-展开、Fourier 展开自动满足这种整体的

**[00:47:45–00:49:24]** p18 · §5.2 · `thm:categorical-1` · 注

> restriction. Like, you're saying that's a good name? If I write it like this? Yeah, I agree. Yeah. Wasn't thinking at that level of sophistication. Yeah, so the... So now the... The idea of categorical geometric Langlands is that LG course is almost an equivalence. So there is this sort of obstruction, Lin explained, which is that if G is non-abelian, just put this for...

限制。你是说这是个好名字？如果我这样写？对，我同意。对。我没往那么精细的层次上想。对，那么……所以现在……范畴化几何 Langlands 的想法是：LG course 几乎是一个等价。所以存在这样一种障碍，Lin 解释过，就是如果 G 非交换，就把这个放在……

**[00:49:25–00:50:16]** p18 · §5.2 · `thm:categorical-1` · 注

> to be careful. Then if I take the constant sheaf, E on Bun_G, so this is the constant sheaf, then this LG course of E is equal to zero, even though this object is not equal to zero. So this is like, this is something just extremely elementary. So like in the theory of modular forms, I'm saying if you take like this, this, this functor we're taking it remembers exactly the the again the sort of the Fourier coefficients of our modular form but only a1 a2 a3 a4 and it forgets a0 and so in the case of the constant function 1 which is a modular form perfectly good good one it's

谨慎起见。那么如果我取常数层 E，在 Bun_G 上，所以这是常数层，那么这个 LG course 作用在 E 上等于零，尽管这个对象不等于零。所以这就像——这是极其初等的东西。就像在模形式理论里，我是说，如果你取这个、这个、这个函子，我们取它，它恰好记住——又是——我们模形式的那些 Fourier 系数，但只记住 a1 a2 a3 a4，它把 a0 忘掉了。于是在常数函数 1 的情形，它是一个模形式，完全没问题的一个，它是

**[00:50:16–00:51:39]** p18 · §5.2 · `thm:categorical-1` · 注

> That part of the q-expansion is zero. This positive part of the q-expansion is zero. And so this is the analog of that in geometry is that if you take this constant sheaf and for kind of trivial reasons all its Fourier coefficients are zero and so in particular this object is zero. Okay, but so let me say the theorem kind of maybe a little bit version one is going to say the following so it's getting at what Roman was saying so if you take this functor lg course then this induces an equivalence between the category of D modules on Bun_G that are cuspidal and the category of quasi-coherent sheaves on the space of g-check local systems that are irreducible.

q-展开的那部分是零。q-展开的正的部分是零。所以这就是它在几何里的类比：如果你取这个常数层，那么出于某种平凡的原因，它所有的 Fourier 系数都是零，特别地这个对象是零。好，那么让我说说定理，也许稍微是版本一，它要说的如下——它是在讲 Roman 说的东西——所以如果你取这个函子 lg course，那么它诱导出一个等价，在 Bun_G 上尖点的 D-模范畴与 g-check 局部系统的空间上的不可约拟凝聚层范畴之间。

**[00:51:43–00:52:16]** p18 · §5.2 · `cor:coeff-ff-cusp` · 推论

> So it'll happen that whenever you apply this coarse Langlands functor to something cuspidal, you'll get something which is extended from the irreducible locus. So star extended. I mean, it's quasi-coherent. And so in particular, let me just say, a corollary is that this, you know, if you want to say it this way, then this functor of Whittaker coefficients is fully faithful.

所以会出现的情况是：每当你把这个粗糙的 Langlands 函子作用到某个尖点对象上，你得到的东西都是从不可约轨迹扩张来的——star extended。我是说，它是拟凝聚的。于是特别地，我就说，一个推论是：这个，你知道，如果你想这么说的话，那么这个 Whittaker 系数的函数是全忠实的。

**[00:52:17–00:53:33]** p18 · §5.2 · `thm:categorical-1` · 定理

> on the cuspidal category. And let me emphasize that this is in the setting of d-modules. So we know many things at this point, and this sort of assertion, actually we only really know for d-modules. We know variance in other shape theories, but they kind of take extra hypotheses, I'd say. And yeah, this is, of course, for general reductive groups. This is a, like, maybe number theorists will say that this is like too naive to possibly work but it's it's true and and it's a reflection of a general principle which is that kind of like sometimes things that that are false for subtle reasons in number theory turn out to be to be true in the setting of of geometry and then it takes kind of like but it's that the then you have to do work to pass from the geometric statements to the arithmetic statements

在尖点范畴上。让我强调一下，这是在 D-模的设定里。所以到此为止我们知道很多东西，而这类断言，其实我们真正知道的只在 D-模的情形。我们在别的层论（shape theories）里知道一些变体，但它们多少需要额外的假设，我会这么说。而且对，这当然是对一般约化群的。这是个，也许数论学家会说这太天真了，不可能是对的，但它是真的，而且它反映了一个一般原则，就是：有时候在数论里因为微妙的原因而为假的东西，在几何的设定里却是真的，然后——但那之后你必须做工作，才能从几何陈述过渡到算术陈述。

**[00:53:33–00:54:22]** p18 · §5.2 · 题外

> even for function fields. What was that? Yeah, yeah, exactly, right. That's only over Q, but here I mean over function. Well, first of all, they do correspond to something. It's just like they correspond to represent, you mean if the eigenvalue is not a quarter? Is that what you have in mind? Yeah, but they're really supposed to be representations of this Langlands group that hasn't really been defined. Well...

即使在函数域上也是如此。那是什么？对，对，正是这样，对吧。那只是在 Q 上，但这里我说的是在函数……嗯，首先，它们确实对应到某个东西。就像它们对应到表示……你的意思是，如果特征值不是四分之一？这是你想到的吗？对，但它们本来真的应该是这个 Langlands 群的表示，而这个群还没有真正被定义出来。嗯……

**[00:54:22–00:55:08]** p18 · §5.2 · 题外

> It's not even defined. It's not defined in terms of mass forms. So let's discuss afterwards. I mean, yeah, it's sort of just, yeah. Yeah. I mean, yeah, the thing with the Langlands group is, like, if you define it in terms of mass forms, then there's no content to the thing. So that's kind of a bad, it's like the best picture people have, but maybe it's... Anyway, okay, different discussion, but yeah, just imagine you're working over function fields. The sort of statement is still false. Like, you can have cuspidal automorphic forms whose Langlands parameters are reducible.

它甚至都没有被定义。它不是用 Maass 形式来定义的。所以我们之后再讨论。我是说，对，它就只是，对。对。我是说，对，Langlands 群这事儿是这样的：如果你用 Maass 形式来定义它，那这个东西就没有内容了。所以那有点糟糕，它是人们拥有的最好的图景，但也许它……不管怎样，好，这是另一个讨论了，不过对，你就想象你是在函数域上工作。那类陈述仍然是错的。比如，你可以有尖点自守形式，其 Langlands 参数是可约的。


## §4.3 几何 Langlands 对应（本讲中以回顾形式出现）

**[00:55:08–00:55:40]** p16 · §4.3 · `thm:gl-general` · 注

> So that's just sort of a fact of life. Okay, and so to go further, so then there's a correction to the geometric Langlands correspondence, which is due to, or geometric Langlands conjecture, which is due to Arinkin and Gaitsgory. Oh, and maybe let me just make one comment, which is that kind of like...

所以这就是无可奈何的事实。好，那么要更进一步，于是对这个几何 Langlands 对应有一个修正——或者说几何 Langlands 猜想——这是 Arinkin 和 Gaitsgory 的。哦，也许让我就说一句评论，那就是那种像是……

**[00:55:42–00:56:37]** p16 · §4.3 · `thm:gl-general` · 注

> Well, in the development of the theory, this is the sort of very, very last assertion that gets proved. So you can kind of think of this as like the hardest assertion in the business. And in general, I think of them somehow, I mean... There's many things that go into the proof of geometric Langlands but one of the the things you can think of as like a big big theme or a big obstacle that you keep running into is exactly the fact that like you're trying to do some kind of Fourier theory for general reductive groups and there's not really so much of a Roadmap for how that's supposed to happen and there's not so many Yeah, okay, so There's a correction to this geometric Langlands due to Arinkin and Gaitsgory and so it works as follows. So, okay, unfortunately it takes

嗯，在这个理论的发展中，这是最后、最后才被证明的那个断言。所以你可以把它看成是这个行当里最难的断言。而总的来说，我不知怎么地认为它们……我是说……几何 Langlands 的证明里有很多东西，但你可以把其中一件事看成是一个很大很大的主题，或者一个你不断撞上的巨大障碍，那恰恰就是这个事实：你想对一般约化群做某种 Fourier 理论，而关于这该怎么发生，其实并没有太多路线图，也没有那么多……对，好，那么，这个几何 Langlands 有一个修正，是 Arinkin 和 Gaitsgory 的，它如下运作。那么，好，不幸的是这需要


## §5.2 范畴化的几何 Langlands 等价

**[00:56:37–00:57:39]** p18 · §5.2 · `rem:cohnilp` · 注

> take some uh okay it's a very beautiful story but it also takes some kind of technical homological algebra so um uh okay so how should I say so so if you okay if you're in the setting of of um rings like a modules just like a billion category of a modules over some reasonable sort of ring no any ring then every every module is the union of its finitely generated sub-modules but you have to be more careful in the setting of algebraic geometry so if you have some kind of reasonable space Y like spec A or something then the derived category of quasi-coherent sheaths if you want to build it formally from small objects what you're supposed to do is you're supposed to take perfect complexes so these are complexes that are locally bounded

需要一些，呃，好，这是一个非常漂亮的故事，但它也需要一些技术性的同调代数，所以，嗯，呃，好，那么我该怎么说呢，那么，那么如果你，好，如果你处在环的情形，比如模——就像某个合理类型的环上的模的〔?〕范畴，不，任意环——那么每个模都是其有限生成子模的并。但在代数几何的情形里你得更小心。所以如果你有某种合理的空间 Y，比如 spec A 之类的，那么拟凝聚层的导出范畴——如果你想从小对象出发形式地构造它——你该做的是取完美复形，也就是局部有界的复形。

**[00:57:39–00:58:53]** p18 · §5.2 · `rem:cohnilp` · 注

> complexes of a vector of like projective modules, finite rank projective modules. So you take these these perfect complexes and these are sort of the right small objects for this category. So the assertion is that this is what's called the end category of these perfect complexes which means you start with this sort of category of small objects and then you formally adjoin infinite direct sums by some procedure or infinite or direct limits in general and and then it turns out that you recover all quasi-coherent chiefs in this way and this is a sort of subtle point which is due to Thomason–Trobaugh I mean I'm not exactly saying all the hypotheses here will be satisfied for us in examples but let me just say it like this now

向量丛——也就是投射模、有限秩投射模——的复形。所以你取这些完美复形，而这些大致就是这个范畴里正确的小对象。于是断言是：这就是所谓的这些完美复形的 Ind 范畴，意思是，你从小对象这个范畴出发，然后通过某种程序形式地添加上无穷直和，或者一般的无穷直极限，然后结果就是，你用这种方式恢复了所有拟凝聚层。而这是一个有点微妙的地方，它归功于 Thomason–Trobaugh。我是说，我并不确切地说这里的所有假设在我们的例子里都会满足，但现在就让我这样讲。

**[00:58:53–00:59:50]** p18 · §5.2 · `rem:cohnilp` · 定义

> there's another category you can work with and this is so there's another okay I already started writing it so there's another sort of small category you can work with which is you take the coherent complexes so these are locally bounded complexes of finitely generated modules and so perfect complexes are contained inside of coherent complexes but they're they're not generally equal so this is a strict inequality if or strict inclusion if y has singularities so that's this

还有另一个你可以打交道的范畴，这就是——所以还有另一个，好，我已经开始写它了——所以还有另一类你可以打交道的小范畴，那就是取凝聚复形，也就是有限生成模的局部有界复形。于是完美复形包含在凝聚复形里面，但它们一般并不相等，所以如果 Y 有奇点，这就是严格不等式，或者说严格包含。所以这就是这个。

**[01:00:00–01:00:35]** p18 · §5.2 · `rem:cohnilp` · 注

> How is it a limit of vector bundles? It's not exactly a limit. So you take a free resolution and, yeah, right. But also, yes, it's not just sub-objects, but also, yeah, when I allow direct limits, I'm also allowed to kind of like quotient along the way. So, yeah. But you're correct. So, yeah, so if you work in the abelian category, when you take end of vector bundles, you get flat modules.

它怎么是向量丛的极限呢？它并不确切地是极限。所以你取一个自由消解，而且，对，没错。但另外，对，它不只是子对象，而且，对，当我允许直极限时，我也被允许在过程中做商。所以，对。但你说得对。所以，对，如果你在阿贝尔范畴里工作，当你取向量丛的 Ind 时，你得到平坦模。

**[01:00:35–01:01:48]** p18 · §5.2 · `rem:cohnilp` · 注

> Yeah, but when you do this with complexes, then, yeah. Why are they locally bounded complexes? Because, okay, they're bounded, yeah. Yeah, I don't know. It's a fair question. You're complaining I'm writing this definition kind of very correctly for a large class of things and I'm writing this definition kind of only correctly for a small class of things is the kind of objection and why not just be consistent and okay it's a technical point so I'm trying to imitate what's written above so I want to say on every spec A it's just a bounded complex of finitely generated modules so

对，但当你对复形做这件事时，那么，对。为什么它们是局部有界的复形？因为，好，它们是有界的，对。对，我不知道。这是个合理的问题。你的抱怨是：这个定义我对一大类东西写得很正确，而那个定义我只对一小类东西写得正确——差不多就是这种反对意见——那为什么不干脆保持一致呢？好，这是个技术点，所以我在试图模仿上面写的东西，所以我想说，在每个 spec A 上，它就只是一个有限生成模的有界复形。所以

**[01:01:48–01:02:36]** p18 · §5.2 · `rem:cohnilp` · 注

> okay so yeah so there's the slight slight difference here so let me say these are the objects with finite tor amplitude so So, like, if you remember your commutative algebra super well, and, like, Serre's theorem, and, I don't know, it's going to say that if you have a regular local ring, then every finitely generated module has finite tor amplitude, but also conversely, if every finitely generated module has finite tor amplitude, then your ring is regular, under Noetherian hypotheses. So this difference between these two things is a measurement of...

好，那么对，所以这里有个小小的差别，所以让我说这些是具有有限 Tor 幅度的对象。所以，就像，如果你把交换代数记得特别牢，还有，比如，Serre 定理，还有，我不知道，它会说：如果你有一个正则局部环，那么每个有限生成模都有有限的 Tor 幅度；但反过来也成立：如果每个有限生成模都有有限 Tor 幅度，那么在 Noether 假设下，你的环就是正则的。所以这两者之间的差别是对……的一种度量

**[01:02:36–01:04:12]** p18 · §5.2 · `rem:cohnilp` · 定义

> of Serre's theorem. So now, in the case when y is equal to the space of local systems, what Arinkin and Gaitsgory did is they defined a certain subcategory, which they call Coh_Nilp. All of this looks as g-check. And they do this as follows. So Coh_Nilp is the subcategory of Co obtained by taking a perfect complex P inside of a Levy subgroup. So you take a perfect complex for a Levy, and then you take a parabolic inducing that Levy. So like always, this will be Q.

……对 Serre 定理的一种度量。那么现在，在 Y 等于局部系统空间的情形下，Arinkin 和 Gaitsgory 所做的就是，他们定义了某个子范畴，他们称之为 Coh_Nilp。这一切看起来都像是 g-check〔?〕。而他们是如下做的。所以 Coh_Nilp 是 Co 的子范畴，它是通过取一个 Levi 子群中的完美复形 P 得到的。所以你取一个 Levi 的完美复形，然后你取一个诱导出那个 Levi 的抛物。那么像通常一样，这个会是 Q。

**[01:04:12–01:04:56]** p18 · §5.2 · `rem:cohnilp` · 定义

> and this will be p and then you you're going to take q upper star of this perfect complex and then p lower star and there's a claim which is that this is always a coherent object and let me just say this because this map it's essentially flat and this map is proper so so you might have lost that boundedness when you did a pullback but I'm saying that doesn't really happen in this example and then when you do a proper push forward if you pay attention to again these sorts of homological algebra subtleties

这将是 p，然后你要取这个完美复形的 q 的上星号，然后取 p 的下星号；有一个断言是：这总是一个凝聚对象。让我就这么说吧，因为这个映射本质上是平坦的，而这个映射是紧合的，所以你在做拉回的时候可能已经丢掉了那个有界性，但我说在这个例子里这其实不会发生；然后当你做紧合前推的时候，如果你注意一下——又是这类同调代数的微妙之处——

**[01:04:56–01:05:25]** p18 · §5.2 · `rem:cohnilp` · 注

> So if you just take O on some variety and you push it forward along a proper map, you typically will get something which is coherent but doesn't have finite tor amplitude. For example, a skyscraper sheaf at a singular point has this flavour. So you push this complex forward, it's not perfect anymore, it's coherent, and that's what I do. So in other words, I do this and I form complexes of these.

所以如果你只是取某个簇上的 O，然后沿着一个紧合映射把它前推，你通常会得到某个凝聚、但没有有限 tor 振幅的东西。例如，奇异点处的摩天楼层就有这种味道。所以你把这个复形前推，它就不再是完美的了，它是凝聚的，而这就是我做的事。换句话说，我做这个，然后我取这些东西的复形。

**[01:05:25–01:06:00]** p18 · §5.2 · `rem:cohnilp` · 定义

> let me not emphasis but I I do this for all for all parabolics including a g-check so I so what that means is I take perfect complexes on on this local systems and then I take a few more complexes too namely those sort of obtained by parabolic induction from sorry I take a few more coherent complexes those obtained by sort of parabolic induction from levies

让我不强调这一点，但我对所有的、对所有的抛物都做这件事，包括 G-check。所以这意味着：我取这个局部系统上的完美复形，然后我也再取几个复形，也就是那种由抛物诱导得到的——抱歉，我取再多几个凝聚复形，那些由 Levi 子群做某种抛物诱导得到的。

**[01:06:12–01:06:50]** p18 · §5.2 · 题外

> Okay, questions about that? Yeah. What are the assumptions? It's a very subtle question. So, okay, it's true for any quasi-compact, quasi-separated stack. It's true, or not stack, quasi-compact, quasi-separated scheme. It's also true for what are called, like, perfect algebraic stacks. So, for example, like, if you have, like, some X mod G, and X has, like, a G-invariant ample line bundle, then you're okay.

好，关于这个有问题吗？对。假设是什么？这是个很微妙的问题。那么，好，它对任何拟紧、拟分离的叠都成立。它成立——不对，不是叠，是拟紧、拟分离的概形。它对所谓的完美代数叠也成立。所以，比方说，如果你有某个 X mod G，而 X 有一个 G-不变的丰沛线丛，那你就没问题。

**[01:06:50–01:07:29]** p18 · §5.2 · 题外

> This is another favorite example. It's true for locus. Not exactly, I don't know. If you asked me to prove it, I would give a different proof than general things, but it's also true there. Do you have a comment here? No, yeah. M-check. So here, this is a parabolic of G-check, and M-check is the Levy subgroup, Levy quotient.

这是另一个我最喜欢的例子。它对 LocSys 也成立。也不完全对，我不知道。如果你让我证明它，我会给出一个与一般情形不同的证明，但它在那里也成立。你这里有什么评论吗？没有，对。M-check。那么这里，这是 G-check 的一个抛物，而 M-check 是 Levi 子群，Levi 商。

**[01:07:29–01:09:28]** p18 · §5.2 · `thm:LG` · 定理

> So this is a levy and this is parabolic. So now there's a kind of small theorem which says the following. So if you take this category of D modules on Bun_G, so we had this coarse functor to quasi-coherent sheaves and this locus G check and the statement is that there exists a unique lift oh and yeah sorry I should I should add one more um phrase here yeah okay forget I said anything we'll come back to it in a second no you know what I can do it on this board okay and then this this uh exists unique is subject to some small conditions

所以这是一个 Levi，而这是抛物。那么现在有一个算是小的定理，它说的是下面这件事。所以如果你取 Bun_G 上 D-模这个范畴——我们有一个到拟凝聚层的粗糙函子，还有这个 LS_{G∨}——陈述是：存在唯一的提升——哦，对，抱歉，我应该在这里再加一句话——对，好，当我没说，我们过一会儿再回到它——不，你知道吗，我可以在这块黑板上做——好，然后这个、这个「存在唯一」要服从一些小条件

**[01:09:31–01:10:30]** p18 · §5.2 · `thm:LG` · 定理

> that are a little bit technical to state, but let's just, but they're technical for category theory reasons, not for any major reasons. So, yeah, so what I want you to be picturing is the following. So the statement is, first of all, that there exists a unique way to recover this Langlands functor from the functor, from the sort of q-expansion thing. And it's kind of, well, okay, let me just say the technical words. So just to give a feeling. So LG is supposed to send compact objects

这些条件陈述起来有点技术性，但我们先——不过它们技术性是因为范畴论的原因，不是因为任何重大的原因。对，所以我希望你脑中构想的图景是这样的。陈述首先是：存在唯一的方式，从这个函子、从这种 q-展开的东西，恢复出这个 Langlands 函子。而这有点……好吧，我就把技术性的词说出来。就给大家一个感觉。所以 LG 应该把紧对象——

**[01:10:30–01:11:08]** p18 · §5.2 · `thm:LG` · 定理

> So to say small objects, something like coherent sheaves or perfect complexes to objects bounded from below in the t-structure, or just bounded in the t-structure on the right-hand side. So in other words, I just want to say that it's supposed to send small objects here to objects that only kind of have finitely many cohomology groups. So not a very, very mild assumption. But then there's this kind of

也就是说，把小对象——诸如凝聚层或完美复形之类——送到 t-结构中下有界的对象，或者就是在右手边的 t-结构中有界的对象。换句话说，我只是想说，它应该把这里的紧对象送到只有有限多个上同调群的那种对象。所以这不是一个非常非常温和的假设。但然后就有这种——

**[01:11:08–01:11:53]** p18 · §5.2 · `thm:LG` · 注

> Miracle, it's repeated many times. For me, the origin of it is like Roman's work on the equivalence for the Affenhecke category. But there's this sort of amazing principle, which is like, you might think that like... like this sort of thing of taking Whittaker coefficients it just it loses information it kills the constant chief but then there's this this miracle which is that just by doing kind of like categorical games that are about paying close attention to the difference to these sort of like homological algebra subtleties and then really just like category theory magic okay well I'm going to say it in a second that this function is an equivalence you get something which no longer kills the constant chief it no longer loses information

奇迹，它被重复过很多次。对我来说，它的源头是 Roman 关于仿射 Hecke 范畴的等价的工作。但有这样一个惊人的原理，就是——你可能会以为……比如取 Whittaker 系数这种事，它就是丢失信息，它杀掉常数项。但然后有这样一个奇迹：仅仅靠做那种范畴层面的游戏——就是密切关注这些同调代数微妙之处之间的差别——然后真的就是范畴论魔法——好，我马上就要说了——这个函子是等价，你得到的东西不再杀掉常数项，它不再丢失信息。

**[01:11:55–01:12:46]** p18 · §5.2 · `thm:LG` · 构造

> and yeah okay so what what is this picture again it was sort of complicated I wrote on the board here that there's some functor from this IndCoh_Nilp to this Quasi-Coh and let me just say formally what it is so these objects are formally direct limits of coherent complexes but but what what this is is like or of certain coherent complexes and what this is is you just sort of form the co-limit in quasi-co so if you think of this as a formal diagram of coherent sheaves I can just take its co-limit and I get some quasi-coherent sheaves the funny thing that again is about these subtleties in homological algebra is that you might get zero even if you start with something which is non-zero as an object in this category and if people are super interested I can give examples after the talk

对，好，那么这个图景又是什么？它有点复杂。我在黑板上写了，有某个从 IndCoh_Nilp 到 Quasi-Coh 的函子，让我正式地说它是什么。所以这些对象是凝聚复形的形式直极限——或者说某些凝聚复形的形式直极限——而这个东西就是：你只是在拟凝聚层里取余极限。所以如果你把它想成凝聚层的形式图表，我就可以直接取它的余极限，得到一些拟凝聚层。有趣的事——又是关于同调代数里这些微妙之处——是：即使你从在这个范畴里非零的东西出发，你也可能得到零。如果大家特别感兴趣，我可以在报告之后给例子。

**[01:12:50–01:14:02]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

> but it's it might sound exotic but it's like actually just like a another way of saying very familiar phenomena from homological algebra yeah so actually maybe let me just take this board I'll just say the theorem in version 2 says that once you do this correction that this induces an equivalence between all D modules on Bun_G and and oops and this category of ind-coherent sheaves with this correction or this corrected version of quasi-coherent sheaves on this space of local systems and yeah and that's that's pretty much the theorem and let me just maybe add a few remarks so I'm not going to fill 13 minutes but so the proof uses

但它可能听起来很奇特，其实它只是把同调代数里非常熟悉的现象换一种说法。对，所以其实也许让我就用这块黑板。我就说一下定理的第 2 个版本：一旦你做了这个修正，这就诱导出一个等价，介于 Bun_G 上所有 D-模——还有，哎哟——和这个带有这个修正的归纳凝聚层范畴，或者说这个局部系统空间上拟凝聚层的修正版本之间。对，这差不多就是定理了。让我也许再补充几点注记——我不会把 13 分钟填满——那么证明用到了——

**[01:14:02–01:15:21]** p18 · §5.2 · `rem:proof` · 注

> many ingredients. So it uses some particularities of the de Rham setting. So for example, we kind of abuse Kac–Moody localisation a little bit to prove some geometric statements about d-modules on Bun_G. sometimes people think that we're using Kac–Moody localisation to construct eigensheaves because that's what Beilinson and Drinfeld did and that's not an incorrect assertion exactly but it's not really a correct assertion either that construction like we like absolutely use everything that goes into their theory and

很多要素。所以它用到了 de Rham 情形的一些特殊性。比如说，我们有点滥用 Kac–Moody 局部化，用它来证明关于 Bun_G 上 D-模的一些几何命题。有时候人们以为我们在用 Kac–Moody 局部化构造特征层，因为 Beilinson 和 Drinfeld 就是这么做的——这个说法严格来讲不算错，但也不真的算对。那个构造……我们确实绝对用到了他们理论里的一切东西，而且

**[01:15:21–01:16:30]** p18 · §5.2 · `rem:proof` · 注

> many points we're generalising things that they set up but for us the emphasis actually isn't on constructing eigensheaves by Kac-Moody localisation. Yeah and maybe let me emphasise just this is a critical level. So sort of I would say a little bit more seriously we use like funny properties like that the space of local systems in the de Rham setting, has very few global functions. So essentially the only global functions on the... Okay, if you consider Betti local systems on a surface, that's basically representation variety, it's essentially affine. So there's many functions on there, like you can take a loop and then you can take, I don't know, the trace of the monodromy around that loop, but that doesn't work for vector bundles with connection if you want, you know, let me emphasise, algebraic functions.

很多地方我们是在推广他们建立起来的东西，但对我们来说，重点其实并不在用 Kac–Moody 局部化构造特征层。对，也许让我强调一下，这里就是临界水平。那么，我想稍微更认真地说，我们用到的是一些古怪的性质，比如 de Rham 情形下的局部系统空间，它的整体函数非常少。所以基本上唯一的整体函数……好，如果你考虑曲面上的 Betti 局部系统，那基本上就是表示簇，本质上是仿射的。所以那上面有很多函数，比如你可以取一个圈，然后取，我不知道，绕那个圈的单值性的迹，但对带联络的向量丛这就不成立了——你知道，让我强调一下，代数函数。

**[01:16:32–01:17:50]** p18 · §5.2 · `rem:proof` · 注

> and so this kind of thing it's like like there are various tricks that we use at different points and and this trick kind of plays a central role in the in the development and it's something a little very idiosyncratic we still get get sort of Betty versions and and maybe ellatic over characteristic zero base let me put that in parentheses because No one really cares about analytic sheaves and characteristic zero. So to say, like, by Riemann-Hilbert, in some sense. Why is it important that there are no global functions? So there's kind of like a... Why are there no global functions?

所以这类东西……就是说，我们在不同地方会用到各种技巧，而这个技巧在整个发展过程中扮演着中心角色，它是相当奇特的东西。我们仍然能得到某种 Betti 版本，也许还有特征零基上的 ℓ-adic——让我把它放在括号里，因为其实没人在乎特征零上的解析层。可以说，某种意义上是通过 Riemann–Hilbert。为什么没有整体函数这件事很重要？所以这里有点像是……为什么没有整体函数？

**[01:17:52–01:18:55]** p18 · §5.2 · `rem:proof` · 注

> essentially none so like if the genus is sufficiently large and the group is semi the dual group is simply connected then then there are no global functions no cohomology besides besides scalars scalar multiples of the identity and you can sort of say it as follows so like let me answer it yeah later basically at some point you have to compare two things and it happens that in this setup both things are like one-dimensional vector spaces and in fact they have algebra structures so any map you wrote down was an isomorphism just like very very trivial thing but but they're hugely infinite dimensional objects if you were thinking in the betty context for example or the ellatic context that's essentially what happens and one of the sides of those things will be global functions on local systems so

基本上没有。所以，如果亏格足够大，并且群是半……对偶群是单连通的，那么就没有整体函数，没有上同调，除了……除了标量，恒等映射的标量倍。你可以这样来说：让我以后再回答这个问题。基本上在某个时刻你得比较两个东西，而在这个设定下恰好这两样东西都是一维向量空间，而且实际上它们有代数结构，所以你写下的任何映射都是同构——就是非常非常平凡的事。但它们其实是巨大的无穷维对象，如果你比如在 Betti 语境或 ℓ-adic 语境里想的话，基本上就是这么回事。而其中一边就是局部系统上的整体函数，所以

**[01:18:55–01:20:28]** p18 · §5.2 · `rem:concrete` · 注

> so it's just it gives you lots of rigidity um uh so the um uh okay so so that's um uh what happens um and then I yeah actually I wanted to make um uh another remark too which is that um uh another funny remark which is that um the uh the concrete theorems I explained yesterday really use all this categorical machinery so I mean maybe it like I could imagine some simplifications in some parts of the development but basically like you really kind of need these these you really sort of need to work at the level of these big categories in order to prove those theorems just at the level of objects so I really

所以它就给了你很多刚性。嗯……所以，好，情况就是这样。然后我……对，其实我还想再说一点，就是……另一个有趣的评论是，嗯，我昨天解释的那些具体定理真的用到了所有这些范畴机器。所以我是说，也许……我能想象在发展过程的某些部分可以有一些简化，但基本上你确实有点需要这些……你确实需要在那些大范畴的层面工作，才能证明那些定理，而不只是在对象的层面。所以我真的

**[01:20:28–01:21:07]** p18 · §5.2 · `rem:concrete` · 注

> I have no idea at all how to prove those theorems without going through an assertion exactly like this. Sure. So the concrete things I said yesterday is that if you have an irreducible local system and a curve over a characteristic zero field, then there exists a unique F sigma, which is a sheaf on Bun_G, which is an eigensheaf for sigma.

我完全不知道怎样才能不经过一个恰好这样的断言来证明那些定理。当然。所以我昨天说的具体内容是：如果你有一个不可约局部系统，以及特征零域上的一条曲线，那么存在唯一的 F sigma，它是 Bun_G 上的一个层，是 sigma 的特征层。

**[01:21:08–01:22:02]** p18 · §5.2 · `rem:concrete` · 注

> with the extra sort of normalisation of you fix this isomorphism between its Whittaker coefficients and this field. And then the statement, okay, first of all, it exists, but then the statements were that this F sigma is perverse, its characteristic cycle is equal to the cycle of the global nilpotent cone and this F-sigma is actually semi-simple and it breaks up in this kind of form so this is this you would say endoscopic phenomenon so this F-sigma is the automorphism group of this F-sigma and all these guys are

再加上额外的某种归一化：你固定它的 Whittaker 系数与这个域之间的同构。然后陈述是——好，首先，它存在，但接下来的陈述是：这个 F sigma 是反常的，它的特征圈等于整体幂零锥的圈，而且这个 F-sigma 实际上是半单的，并且按这种形式分解。所以这就是你会说的 endoscopic 现象。所以这个 F-sigma 是这个 F-sigma 的自同构群，而这些家伙都是

**[01:22:02–01:22:34]** p18 · §5.2 · `rem:concrete` · 注

> or simple perverse sheaves. And so these are statements, there's no, so I would say a lot of times, you know, like, okay, like, when I was first learning geometric representation theory, everything I learned was about studying certain particular perverse sheaves, and then my advisor told me that I shouldn't just study certain perverse sheaves, but I should also kind of study, like,

或者是单的反常层。所以这些是陈述，没有……所以我想说，很多时候，你知道，就像，好，我最开始学几何表示论的时候，我学到的一切都是关于研究某些特定的反常层，然后我的导师告诉我，我不应该只研究某些反常层，还应该去研究，那个，

**[01:22:34–01:23:11]** p18 · §5.2 · `rem:concrete` · 注

> categorical phenomena, like equivalences of categories in geometric representation theory. And that's been sort of a big, big trend since then. And oftentimes what happens is you kind of understand the perverse things first, and then you kind of pass to kind of what look like more complicated statements about categories. I'm trying to just say that this at least you know in current understanding the here the the thing goes the opposite direction so you kind of first have to understand the statement about big categories which has like lots of extra structure that you can that you can use and at the end of the day by using you know

范畴现象，比如几何表示论里范畴的等价。从那时起这就成了一种很大很大的潮流。而且经常发生的是，你先理解了那些反常的东西，然后再过渡到看起来更复杂的关于范畴的陈述。我只是想说，这个至少……你知道，在目前的理解下，这里事情是反过来的：你得先理解关于大范畴的陈述，那上面有很多额外的结构你可以用，而到头来通过使用，你知道，

**[01:23:11–01:23:38]** p18 · §5.2 · `rem:concrete` · 注

> tricks, and yeah, clearly a big gap between this kind of statement and like this kind of statement, but you can still, or this kind of statement, but you can still get these kinds of assertions using, you know, using all the stuff that we kind of, the many tricks that have been developed over the years. So, that answer your question? Yeah, and I wrote down a formula for what the generic rank of this.

技巧——对，显然这类陈述和那类陈述之间有很大鸿沟，但你仍然可以……或者说这类陈述，但你仍然可以用，你知道，用我们这些年发展出来的所有东西、许多技巧，得到这类断言。那么，这回答了你的问题吗？对，另外我写下了这个的通用秩的公式。

**[01:23:38–01:23:50]** p18 · §5.2 · `rem:concrete` · 注

> perverse G-phys also. I mean, it's embedded in this formula, but it's quite explicit. So yeah, that's what I've got. So, yeah.

还有那个反常的 G-phys。我是说，它包含在这个公式里，但相当显式。所以，对，我手上就是这些。那么，对。

**[01:23:50–01:24:02]** p18 · §5.2 · 题外

> Thanks so much, everyone. And by the way, maybe we can also take the moment to thank the organisers for a wonderful two-week conference.

非常感谢大家。顺便说一句，也许我们可以借这个机会也感谢组织者，感谢这场精彩的为期两周的会议。
