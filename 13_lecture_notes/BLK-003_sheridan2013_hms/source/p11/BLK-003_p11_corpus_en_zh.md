# Nick Sheridan, IAS 2013, Lectures on Homological Mirror Symmetry · 第 11 讲（11/11）— 英中对照

英文＝转写纠错稿，中文＝对照本专栏 HMS 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。
本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。


## §1 回顾：闭弦与开弦不变量

**[00:00:18–00:02:22]** §1 回顾：闭弦与开弦不变量 · 引子

> okay so finally at homological mirror symmetry so recall we had we had some closed string invariants which were Gerstenhaber or BV algebras which were quantum cohomology and symplectic cohomology where this the difference was this one counted spheres like that and this one counted surfaces like that and we had an extra line in here open string invariants which was an A-infinity category and that here was the Fukaya category of M which counts disks with boundary punctures or if you want to make it look more like this it counts surfaces like this so

好，那么最后讲到同调镜像对称。回想一下，我们有一些闭弦不变量，它们是 Gerstenhaber 代数或 BV 代数，也就是量子上同调和辛上同调，区别在于这个数的是这样的球面，而这个数的是这样的曲面；然后我们这里还多出一行开弦不变量，它是一个 A∞ 范畴，这里就是 M 的 Fukaya 范畴，它数的是带边界穿孔的圆盘，或者如果你想让它看起来更像这个，它数的是这样的曲面，所以

**[00:02:22–00:03:11]** §1 回顾：闭弦与开弦不变量 · 引子

> These are the closed strings, these loops, and these are the open strings, these kind of chords. That's where the name comes from. And we had the B model was the tangential cohomology, sheaf cohomology of the sheaf of multivectors or polyvectors. Or if we had a Landau-Ginzburg model, a variety is equipped with a potential, then it was this.

这些是闭弦，这些圈，而这些是开弦，这种弦。名字就是这么来的。然后 B 模型是切向上同调，也就是多向量层或多向量场的层上同调。或者如果我们有一个 Landau–Ginzburg 模型，一个簇带有一个势，那么就是这一个。


## §2 今日主题：凝聚层的导出范畴

**[00:03:17–00:04:53]** §2 今日主题：凝聚层的导出范畴 · 正文

> but the there was a differential on this complex of sheaves which was bracket with the potential w and now what we're going to talk about today is what goes down here which was which is the bounded derived category of coherent sheaves and also the category of singularities which is defined by Orlov it's an analog of this category of coherent sheaves where you have this potential on your variety. And the relationship between these was that there was this map, a closed open string map, going from quantum cohomology to the Hochschild cohomology of the Fukaya category. Or, in contexts where the symplectic cohomology is the appropriate closed string invariant, then it's a map from symplectic cohomology to Hochschild cohomology of the Fukaya category.

但是这个层复形上有一个微分，它是与势 w 取括号；而今天我们要讨论的是这里向下的东西，也就是凝聚层的有界导出范畴，还有 Orlov 定义的奇点范畴，它是在你的簇上有这个势时，对凝聚层范畴的一个类比。它们之间的关系是存在这样一个映射，一个闭弦—开弦映射，从量子上同调到 Fukaya 范畴的 Hochschild 上同调。或者，在辛上同调是合适的闭弦不变量的情形下，那就是从辛上同调到 Fukaya 范畴的 Hochschild 上同调的映射。

**[00:04:54–00:07:01]** §2 今日主题：凝聚层的导出范畴 · 正文

> and we expect these guys to be isomorphisms of Gerstenhaber or BV algebras or whatever the correct algebraic structure is on these closed string guys and analogously over here there is going to be a map from our closed string sector, our tangential cohomology, to the Hochschild cohomology of our open string A-infinity category. And the reason I've written tildes here, I'll explain today that the point is that this notation is usually referred to a category, but for this to work we really need to look at some enhancement to a DG category, which is a special example of an A-infinity category. So the Fukaya category was an A-infinity category, so if we write hom spaces,

而且我们希望这些是 Gerstenhaber 代数或 BV 代数的同构，或者这些闭弦对象上正确的代数结构的同构；类似地，在这里会有一个从我们的闭弦部分，即切向上同调，到我们的开弦 A∞ 范畴的 Hochschild 上同调的映射。我在这里写上波浪号的原因是——今天我会解释——关键在于这个记号通常指的是一个范畴，但为了让这套东西成立，我们确实需要看某个 DG 范畴的增强，它是 A∞ 范畴的一个特例。所以 Fukaya 范畴是一个 A∞ 范畴，那么如果我们写 hom 空间，

**[00:07:02–00:10:04]** §2 今日主题：凝聚层的导出范畴 · 正文

> as F of L0, L1, as the hom space from L0 to L1 in this category. There are structure maps, mu S, looking like that, satisfying the A infinity relations. In the end, we're, well, maybe I can just, how far ahead? No, no. So homological mirror symmetry says if M and M check mirror varieties or varieties with potential or whatever the case may be, homological mirror symmetry is going to say that if we have varieties which are mirror to each other, then there are quasi-equivalences of A infinity categories

记作从 L0 到 L1 的 F，即这个范畴中从 L0 到 L1 的 hom 空间。有结构映射 mu S，看起来像那样，满足 A∞ 关系。最后，我们，嗯，也许我可以，先讲多远？不，不。所以同调镜像对称说的是，如果 M 和 M check 是镜像簇或带势的簇或任何情形，同调镜像对称说的是，如果我们有彼此互为镜像的簇，那么存在 A∞ 范畴之间的拟等价


## §3 同调镜像对称的陈述与闭弦推论

**[00:10:04–00:11:24]** §3 同调镜像对称的陈述与闭弦推论 · 定理

> between some derived version of the Fukaya category and the bounded derived category of coherent sheaves and vice versa the other way around. And one of the things you would like to say but is maybe not completely understood. in the literature at the moment, is how you go from this statement to say, well, these categories are equivalent, therefore their Hochschild cohomologies are isomorphic, and therefore these closed string invariants are isomorphic. Did that make sense, or did I say it too quickly? Maybe I can say intended corollary. HMS says there are lots of examples of varieties M and M check.

介于 Fukaya 范畴的某个导出版本与凝聚层的有界导出范畴之间，反过来也一样。还有一件你想说、但目前在文献中也许还没有完全理解的事情，就是如何从这个陈述走到这一步：好，这些范畴等价，因此它们的 Hochschild 上同调同构，因此这些闭弦不变量同构。这样说清楚了吗，还是我说得太快了？也许我可以说是预期的推论。HMS 说的是，有很多簇 M 和 M check 的例子

**[00:11:25–00:12:31]** §3 同调镜像对称的陈述与闭弦推论 · 定理

> for which this is true. That's correct, yes. Yes, so mirror symmetry is about saying there are pairs of varieties where all the symplectic invariants on one side are equivalent to all of the algebraic geometry invariants on the other side, and vice versa. That, I mean that this is not hoped for, yes, hoped for corollary.

使得这一点成立。对，没错。是的，所以镜像对称说的是存在簇对，其中一边的所有辛不变量等价于另一边的所有代数几何不变量，反之亦然。那个，我是说这不是所希望得到的，对，是希望得到的推论。

**[00:12:43–00:14:01]** §3 同调镜像对称的陈述与闭弦推论 · 定理

> is closed string mirror symmetry. So if these categories are equivalent, well, quasi-infinity, quasi-equivalent, then you get equivalences of their Hochschild cohomologies. Well, I mean, this is a corollary, but, you know, and now you have an isomorphism between quantum cohomology in this guy and tangential cohomology in this guy.

就是闭弦镜像对称。所以如果这些范畴等价，嗯，拟无穷——拟等价，那么你就得到它们的 Hochschild 上同调的等价。嗯，我是说，这是一个推论，但是，你知道，现在你就有了这个对象上的量子上同调与这个对象上的切向上同调之间的同构。

**[00:14:03–00:15:09]** §3 同调镜像对称的陈述与闭弦推论 · 定理

> where this comes from HKR, this one comes from the closed open string map, and the other way round too. What I say is intended or is only partial is, for example, checking that this guy is an isomorphism and checking exactly how much structure this isomorphism preserves so that we can extract all of the invariants such as curve counts that we want to out of this statement because it's certainly not automatic that if this quantum cohomology is abstractly isomorphic to a tangential cohomology as Gerstenhaber algebras that you can extract from that all of the Gromov-Witten invariants that you would like to extract from mirror symmetry. Yes, that's right.

这个来自 HKR，这一个来自闭-开弦映射，反过来也一样。我所说的哪些是想要表达的、或者只是部分的，例如检查这个家伙是一个同构，并且精确检查这个同构保留了多少结构，以便我们能从这个陈述中提取出我们想要的所有不变量，比如曲线计数，因为如果这个量子上同调作为 Gerstenhaber 代数抽象同构于一个切向上同调，就能从中提取出你想要从镜像对称中提取的所有 Gromov–Witten 不变量，这当然绝不是自动的。对，就是这样。

**[00:15:09–00:16:02]** §3 同调镜像对称的陈述与闭弦推论 · 定理

> The hope is that once you've proven this thing for the categories, that everything else will follow by a general machinery. I mean, yeah, one needs, it's a little bit more than an equivalence of A-infinity categories, but A-infinity categories with a little bit of, a little bit more structure and so on, but that's the idea, that one reconstructs these Gromov-Witten invariants and things. Okay, okay, so...

希望是，一旦你在范畴层面证明了这件事，其他一切都会通过一般机制随之而来。我的意思是，对，需要的东西比 A∞ 范畴的等价要多一点，而是带有一点更多结构等等的 A∞ 范畴，但这就是想法，即重构这些 Gromov–Witten 不变量之类的东西。好，好，那么……


## §4 B 模型开弦范畴与 DG 增强

**[00:16:03–00:18:14]** §4 B 模型开弦范畴与 DG 增强 · 定义

> examples of A-infinity relations included mu1 is a differential on each morphism space mu2 satisfied the Leibniz rule with respect to this differential the next one said mu2 was associative on the level of cohomology and so on so this allowed us to define the cohomology of this category which is an actual category, nothing A-infinity about it. Okay, sorry, this is called the Donaldson-Fukaya category. So the open string B model has objects, coherent sheaves on M, or maybe I should say bounded complexes of coherent sheaves, which...

A∞ 关系的例子包括：mu1 是每个态射空间上的微分，mu2 满足关于这个微分的 Leibniz 法则，下一个是说 mu2 在上同调层面是结合的，等等。所以这让我们可以定义这个范畴的上同调，它是一个真正的范畴，里面没有任何 A∞ 的东西。好，抱歉，这个叫做 Donaldson-Fukaya 范畴。那么，开弦 B 模型的对象是 M 上的凝聚层，或者也许我应该说凝聚层的有界复形，这些……

**[00:18:15–00:20:24]** §4 B 模型开弦范畴与 DG 增强 · 定义

> for example you can think of as holomorphic vector bundles on complex sub-manifolds of M morphisms are the ext groups between two coherent sheaves these are some graded morphism spaces and composition is composition of exts which to fit with the notation I was using for the Fukaya category, we'll write like this. Okay, so this category is called db co of m. Well, if you only take the subcategory of degree zero x, i.e. Homs, then it's the bounded derived category of the abelian category.

例如你可以把它们想成 M 的复子流形上的全纯向量丛，态射是两个凝聚层之间的 ext 群，这些是一些分次的态射空间，而复合就是 ext 的复合，为了和我之前给 Fukaya 范畴用的记号一致，我们会这样写。好，那么这个范畴叫做 db co of m。嗯，如果你只取零次 x，也就是 Hom 的子范畴，那么它就是凝聚层阿贝尔范畴的有界导出范畴。

**[00:20:26–00:21:48]** §4 B 模型开弦范畴与 DG 增强 · 定义

> of coherent sheaves on M. This is the analog of the cohomology category of the Fukaya category, this Donaldson-Foucault category. The analog of the Fukaya category itself, which is an A-infinity category, is some enhancement of this bounded derived category of coherent sheaves, which we'll write with a tilde to remember that it's not just the same as DBCo.

……即 M 上凝聚层的。这是 Fukaya 范畴的上同调范畴的类比，这个 Donaldson-Foucault 范畴。Fukaya 范畴本身——它是一个 A∞ 范畴——的类比，是凝聚层有界导出范畴的某种增强，我们会用一个波浪号来记它，以记住它并不就等于 DBCo。

**[00:21:48–00:24:30]** §4 B 模型开弦范畴与 DG 增强 · 定义

> has more structure to it. The objects are the same, but the morphisms now are going to be the complex underlying your calculation of your Ext groups. For example, you could fix injective resolutions for each object in your category and then define your hom space to be just ordinary hom of complexes between these resolutions. Then we have A-infinity maps, mu1 is the map from a hom space to itself, that's the differential which you would use to compute

它有更多结构。对象是一样的，但态射现在将是你计算 Ext 群所依据的那个复形。例如，你可以为范畴中的每个对象固定内射分解，然后把你的 hom 空间定义为这些分解之间的普通复形同态。然后我们有 A∞ 映射，mu1 是从一个 hom 空间到它自身的映射，那就是你用来计算的微分

**[00:24:37–00:27:04]** §4 B 模型开弦范畴与 DG 增强 · 定义

> ext. For example, if you have two complexes of injective sheaves, then hom between them has a natural differential on it, and that's exactly the one we take. And then we have a composition map, mu2, defined at the chain level, and then all the higher ones are zero. Okay? So, is this visible? This is a special kind of A-infinity category called a DG or differential graded category. So there's this slightly funny looking asymmetry between the A model and B model that the A model has all these A-infinity maps whereas on the B model you certainly can have differentials and you can have composition maps when you're computing x's between coherent sheaves but

ext。例如，如果你有两个内射层的复形，那么它们之间的 hom 上有一个自然的微分，而那正是我们所取的微分。然后我们有一个复合映射 mu2，是在链层面定义的，而所有更高阶的都是零。好吗？那么，这个看得出来吗？这是一种特殊的 A∞ 范畴，叫做 DG 范畴，也就是微分分次范畴。所以 A 模型和 B 模型之间有这种看起来有点好笑的不对称性：A 模型有所有这些 A∞ 映射，而在 B 模型上，当你在计算凝聚层之间的 x 时，你当然可以有微分，也可以有复合映射，但

**[00:27:04–00:28:08]** §4 B 模型开弦范畴与 DG 增强 · 定义

> There's just mu greater than or equal to 3 doesn't fit into the story. Nevertheless, we're going to regard this as an A-infinity category. So it's compatible with what we're doing on the A-model side. And I should say that there are general theorems by Lunts and Orlov that basically say that this sort of There are many ways of choosing a DG category underlying your bounded derived category of coherent sheaves. But as long as the cohomological category you get is the bounded derived category of coherent sheaves, basically these choices are all...

只是 mu 大于等于 3 的并不符合这个故事。尽管如此，我们要把它当作一个 A∞ 范畴。这样就和我们在 A 模型那一边做的事情相容了。而且我应该指出，Lunts 和 Orlov 有一些一般性定理，基本上是说，这类……对于你的凝聚层有界导出范畴，有许多方式选择一个底层的 DG 范畴。但只要你们得到的上同调范畴是凝聚层的有界导出范畴，基本上这些选择都是……


## §5 DG 模型的唯一性与扭复形

**[00:28:08–00:28:40]** §5 DG 模型的唯一性与扭复形 · 正文

> quasi-equivalent, A-infinity, well, DG, quasi-equivalent. Yes. But you could also, for example, choose to use a Čech model for your Ext groups and just have the Čech differential and the shuffle product between co-chain level Čech complexes computing Ext groups.

拟等价，A-infinity，嗯，DG，拟等价。对。但你也可以，比如说，选择用 Čech 模型来计算你的 Ext 群，只用 Čech 微分和上链层面计算 Ext 群的 Čech 复形之间的 shuffle 积。

**[00:28:42–00:29:32]** §5 DG 模型的唯一性与扭复形 · 正文

> I would, yes, yes, in the complex analytic case, I think that, I mean, anything that computes the right category should be quasi-equivalent, no matter how you come up with it. So, yeah, I think there should be no problem setting up a DG version of all your Ext groups and composition maps. Okay, so now this is...

我会，对，对，在复解析情形下，我觉得，我是说，任何能算出正确范畴的东西都应该是拟等价的，不管你是怎么弄出来的。所以，对，我觉得为你的所有 Ext 群和复合映射建立 DG 版本应该没有问题。好，那么现在这是……

**[00:29:32–00:30:00]** §5 DG 模型的唯一性与扭复形 · 正文

> where I would have said this thing that the statement of homological mirror symmetry then if M and M check are mirror varieties is that some kind of derived version of the Fukaya category is A infinity quasi-equivalent to the A infinity category of bounded derived category of coherent.

我本来要说的是，同调镜像对称的陈述是：如果 M 和 M check 是镜像簇，那么 Fukaya 范畴的某种导出版本 A∞ 拟等价于有界导出范畴的 A∞ 范畴，也就是凝聚

**[00:30:00–00:31:46]** §5 DG 模型的唯一性与扭复形 · 正文

> sheaves on M check, where this one turns out to be, to have all the mu greater than or equal to three equal to zero, but that doesn't play any role in the statement. We just act as if they could be there. So maybe I should say there's a general procedure called taking twisted complexes. There's a general procedure called taking twisted complexes, forming the derived category of an A infinity category.

M check 上的层，其中后者结果会是所有 mu 大于等于三都等于零，但这在陈述中不起任何作用。我们只是假装它们可能存在。所以也许我应该提到，有一个一般过程叫做取扭曲复形。有一个一般过程叫做取扭曲复形，构造 A∞ 范畴的导出范畴。

**[00:31:46–00:33:10]** §5 DG 模型的唯一性与扭复形 · 正文

> So that's what we've done here. I defined the Fukaya category, but to have a hope of homological mirror symmetry being true, you need to take some derived version of it. But there's a very sensible way of doing that. That's called taking twisted complexes. And if you take the cohomological category of this A-infinity derived version, This has a natural triangulated structure. So if you've heard of this problem of cones being non-functorial in triangulated categories, these A-infinity categories, or, I mean, many people also just stay to the world of DG categories, these are a way of fixing that problem, basically. So, for example,

所以这就是我们这里所做的。我定义了 Fukaya 范畴，但要想让同调镜像对称有成立的可能，你需要取它的某种导出版本。但做这件事有一个非常合理的方式。那就叫做取扭曲复形。而如果你取这个 A-infinity 导出版本的上同调范畴，它具有自然的三角结构。所以如果你听说过三角范畴中锥不是函子性的这个问题，这些 A-infinity 范畴，或者说，我是说，很多人也只是待在 DG 范畴的世界里，这些基本上就是解决那个问题的一种方式。所以，比如说，

**[00:33:10–00:33:43]** §5 DG 模型的唯一性与扭复形 · 正文

> An efficient way of computing the Fukaya category is finding some subcategory so that when you take the derived category of that subcategory you get everything so it somehow generates and this is not something you can do it's not you don't have enough sort of information in some small subcategory to do this if you're only working with ordinary abelian and triangulated categories and so on so this A infinity

计算 Fukaya 范畴的一个有效方式是找到某个子范畴，使得当你取那个子范畴的导出范畴时能得到全部东西，所以它在某种意义上是生成整个范畴，而这不是你能做到的事，不是——如果你只在通常的阿贝尔范畴和三角范畴等等中工作，你在某个小子范畴里没有得到足够的信息来做这件事，所以这个 A∞

**[00:33:43–00:34:28]** §5 DG 模型的唯一性与扭复形 · 正文

> formalism actually makes things a lot nicer. I haven't talked about that at all. This is, yeah, I mean, so it looks like a sort of vacuous statement because it says, you know, the hypothesis is that, you know, sometimes this is true and of course, you know, sometimes might include never.

形式体系实际上让事情变得好得多。我完全没有谈到那个。这是，对，我是说，所以它看起来像是一种空洞的陈述，因为它说的是，你知道，假设是，你知道，有时候这是真的，而当然，你知道，有时候可能包括从不。

**[00:34:28–00:37:40]** §5 DG 模型的唯一性与扭复形 · 正文

> it's really saying there are lots of interesting examples of this and there are some procedures for constructing manifolds that ought to be mirror to each other which have dual Lagrangian torus fibrations but I'm not going to get to talk about that so we saw this closed open map from quantum cohomology of M to Hochschild cohomology of the Fukaya category. This was how we related the open and closed string invariants there. The analog of this in the B model is the Hochschild-Kostant-Rosenberg isomorphism, shortened to HKR. So where does that come from? So there's a DG category, a DG functor from

它实际上说的是这方面有很多有趣的例子，而且有一些构造流形的方法，这些流形应该互为镜像，它们具有对偶的拉格朗日环面纤维化，但我不会讲到那个。所以我们看到了这个从 M 的量子上同调到 Fukaya 范畴的 Hochschild 上同调的闭-开映射。这就是我们那里把开弦和闭弦不变量联系起来的方式。这在 B 模型中的类比是 Hochschild–Kostant–Rosenberg 同构，简称 HKR。那么它是从哪里来的呢？所以有一个 DG 范畴，一个 DG 函子从……


## §6 HKR 同构与切向上同调

**[00:37:40–00:41:27]** §6 HKR 同构与切向上同调 · 定理

> the DG category of coherent sheaves on X cross Y to the DG category of DG functors between DBCo of X and DBCo of Y via viewing this, viewing an element in here as a Fourier Mukai kernel. All of these need to be the appropriate well, DG version, you always need to stay in the world of complexes and on the co-chain level and the structure sheaf of the diagonal corresponds to the identity functor under this correspondence. Now, the Hochschild cohomology of our DG category is the endomorphism algebra

从 X cross Y 上的凝聚层的 DG 范畴，到 DBCo of X 与 DBCo of Y 之间的 DG 函子的 DG 范畴，方式是把这个，把这里的元素看作一个 Fourier Mukai 核。所有这些都需要是恰当的，嗯，DG 版本，你总是要待在复形的世界里、并且待在上链层面，而在这一对应下，对角线的结构层对应于恒等函子。现在，我们 DG 范畴的 Hochschild 上同调是自同态代数

**[00:41:27–00:42:12]** §6 HKR 同构与切向上同调 · 定理

> in the category of DG functors from DB co of X to DB co of X of the identity functor to itself. This, yeah, I mean, I guess, I guess I have to basically say this is more or less by sort of by unwinding the definitions. And I mean, I gave you an explicit co-chain level.

也就是从 DB co of X 到 DB co of X 的 DG 函子范畴中，恒等函子到自身的自同态代数。这个，对，我是说，我想，我想我基本上得说，这或多或少是通过，通过展开定义得到的。我是说，我给了你一个显式的上链层面的

**[00:42:12–00:43:23]** §6 HKR 同构与切向上同调 · 定理

> model for this Hochschild cohomology, but that can be sort of tautologously related to endomorphisms of the diagonal bimodule of this category, and that basically turns automatically into this thing. The actual theorem we need is a theorem of Toën, which says that this DG functor here under mild conditions on X and Y is actually a quasi-equivalence, which means that endomorphisms of the identity in this category are isomorphic to endomorphisms of the structure sheaf of the diagonal, which corresponds to the identity in this category here, which, okay, I feel like a bit of a fraud because I'm just...

模型。但这可以以某种同义反复的方式关联到这个范畴的对角双模的自同态，而这基本上就自动变成了这个东西。我们实际需要的定理是 Toën 的定理，它说在关于 X 和 Y 的温和条件下，这里这个 DG 函子实际上是一个拟等价，这意味着这个范畴中恒等函子的自同态同构于对角线的结构层的自同态，而后者对应于这里这个范畴中的恒等函子，这，好吧，我觉得自己有点像在行骗，因为我只是……

**[00:43:24–00:45:33]** §6 HKR 同构与切向上同调 · 定理

> copying this from from a paper but this turns into and now this is the this is essentially the Hochschild-Kostant-Rosenberg isomorphism that this sheaf is isomorphic to this complex of sheaves with trivial differential just the algebraic differential forms of degree i in cohomological degree I, with no differential between them. This is what, essentially what Hochschild-Kostant-Rosenberg proved in the affine case, and then I think it's due to Iacotelli that this is also true in the non, it can be sheafified, and it's also true in the non-affine case. So, that means that it's equivalent to cohomology of

从一篇论文里抄来的，但这变成，而现在这是，这本质上就是 Hochschild-Kostant-Rosenberg 同构，即这个层同构于这个具有平凡微分的层的复形，也就是处于上同调次数 I 的 i 次代数微分形式，它们之间没有微分。这正是，本质上正是 Hochschild-Kostant-Rosenberg 在仿射情形下证明的内容，然后我想这要归功于 Iacotelli，说明这在非，它可以被层化，而且在非仿射情形下也成立。所以，这意味着它等价于

**[00:45:34–00:46:11]** §6 HKR 同构与切向上同调 · 定理

> polyvector fields, since this is just taking the dual of these sheaves here, which is exactly what we defined our tangential cohomology to be. So from general results, this Hochschild cohomology of our category is isomorphic to tangential cohomology of the underlying variety. So that's the analog of this closed-open string map that we had on the A model. Okay, so...

多重向量场的上同调，因为这不过是在取这里这些层的对偶，而这正是我们定义的切向上同调。所以由一般结果，我们范畴的这个 Hochschild 上同调同构于底代数簇的切向上同调。所以这就是我们之前在 A 模型上那个闭弦-开弦映射的类似物。好，那么……

**[00:46:14–00:46:58]** §6 HKR 同构与切向上同调 · 定理

> Now that we've kind of seen a very, I don't know, sort of high-level picture of what homological mirror symmetry is and how it's meant to imply closed-string mirror symmetry, I want to spend the rest of the time doing a bunch of examples. Yes, it's, I mean, this theorem of Toën that this functor is actually an equivalence requires...

现在我们算是对同调镜像对称是什么，以及它如何意在蕴含闭弦镜像对称，有了一个非常，我不知道，算是高层次的图景，我想把剩下的时间用来做一堆例子。对，这是，我是说，Toën 的这个定理，即这个函子实际上是一个等价，需要……


## §7 例：C* 的镜像对称

**[00:46:58–00:48:30]** §7 例：C* 的镜像对称 · 例

> quasi-projective, non-singular, I think. But, you know, okay, here I also feel like a fraud. I don't know the theorem very well. So, one of our simplest examples of homological mirror symmetry was, or of mirror symmetry was that C star is mirror to itself. So, we can take this Lagrangian inside C star, just the circle,

拟射影、非奇异，我想。但是，你知道，好吧，在这里我也觉得自己像在行骗。我对这个定理不太熟悉。那么，我们同调镜像对称最简单的例子之一，或者说镜像对称的最简单的例子之一，是 C star 的镜像就是它自己。所以，我们可以取 C star 里的这个拉格朗日子流形，就是那个圆，

**[00:48:40–00:50:31]** §7 例：C* 的镜像对称 · 例

> its Floer cohomology is just isomorphic to polynomials in one anti-commuting variable theta and in fact one of the things that makes this a particularly simple example is that there's no higher A-infinity structure in this case. On this side we have C-star which we'll draw like that and the mirror to L here is the structure sheaf of a point, OP, or skyscraper sheaf at a point. So this is an affine scheme, so x's of sheaves are just x's of modules over the, you know, the thing it's spec of, the coordinate ring. And the module corresponding to the skyscraper sheaf at a point is S mod Z minus P, where P is the...

它的 Floer 上同调就同构于一个反交换变量 theta 的多项式，而且事实上，使这个例子特别简单的原因之一是，在这种情况下没有更高的 A-infinity 结构。这一边我们有 C-star，我们把它画成这样，而这里 L 的镜像是某一点的结构层，OP，或者某一点的摩天大楼层。所以这是一个仿射概形，所以层的〔?〕就只是模的〔?〕，这些模定义在，你知道，它是其 Spec 的那个东西，也就是坐标环上。而对应于某一点的摩天大楼层的模是 S mod Z minus P，其中 P 是……

**[00:50:31–00:52:10]** §7 例：C* 的镜像对称 · 例

> the point so we can take a projective resolution of this guy and then we get something with two one-dimensional summands and no differential between them this one in degree zero this one in degree one and you can check well it's and it's obvious I mean this is so you're always going to have that in the endomorphism algebra of a sheaf with itself you're going to have an identity element which is going to multiply to everything you know like an identity and then the non-identity one is in degree one so when you multiply that with itself it would live in degree two but there's no degree two so theta squared must be zero

关键就在这里，所以我们可以对这个东西取一个投射分解，然后我们得到某个东西，它有两个一维直和项，并且它们之间没有微分；这个在 0 次，这个在 1 次。你可以验证，嗯，这是，而且这很明显，我是说，这是，所以你总是会在一个层与它自身的自同态代数中得到这个：你会有一个恒等元，它会乘到所有东西上，你知道，就像一个恒等元；然后那个非恒等元在 1 次，所以当它和自己相乘时，它会落在 2 次，但没有 2 次，所以 theta 的平方必须是零。

**[00:52:12–00:53:10]** §7 例：C* 的镜像对称 · 例

> and again there's no higher A-infinity structure hiding in there. Okay, here's another example. So it's using something I haven't said very formally, well, haven't said at all, but when you have a non-compact Lagrangian, one way of taking its Floer cohomology is to apply some Hamiltonian flow that wraps it infinitely many times around and then intersects it.

而且同样，这里面没有隐藏着更高阶的 A∞ 结构。好，这是另一个例子。所以它用到了一些我还没有很正式讲过的东西，嗯，其实根本还没讲过，但当你有一个非紧的 Lagrange 子流形时，取它的 Floer 上同调的一种方式是施加某个 Hamilton 流，把它绕无限多次地卷绕，然后与它相交。

**[00:53:11–00:56:07]** §7 例：C* 的镜像对称 · 例

> So this is called wrapped Floer cohomology and is the right thing to do in this case. And it turns out that this endomorphism algebra of this Lagrangian is isomorphic to C of Z, Z inverse, as an algebra. So this would be like 1, this would be Z, this would be Z inverse, and so on. And this corresponds on this side to the structure sheaf O, self-exts are just S itself, which is C of Z, Z inverse. So again, they match up. And again, there's no higher A infinity structure. So there is more to check than what I've just said. Maybe I should have made this one L prime. So, I mean, I'm not claiming to have given a complete proof that these categories are...

所以这叫做 wrapped Floer 上同调，在这种情况下这是正确的做法。而且结果是，这个 Lagrange 子流形的这个自同态代数作为代数是同构于 C of Z, Z inverse。所以这个就像是 1，这个是 Z，这个是 Z inverse，等等。而这在另一边对应于结构层 O，自扩张就是 S 本身，也就是 C of Z, Z inverse。所以同样，它们对上了。而且同样，没有更高阶的 A∞ 结构。所以要检查的东西比刚才我说的要多。也许我应该把这一个记作 L prime。所以，我是说，我并没有声称已经给出了这些范畴是……的完整证明

**[00:56:07–00:57:42]** §7 例：C* 的镜像对称 · 例

> infinity quasi-equivalent, but in this case, this is a theorem. And this Lagrangian L I drew here maps to the coherent sheaf OP under the quasi-equivalence, and L prime maps to the structure sheaf O. No, I'm saying that there's a model for the I mean, these categories have a lot more objects in them. I'm just giving you an example of how some small parts of the categories match up. Okay, so one of the first, well, in Kontsevich's original talk or article where he outlined homological mirror symmetry, he already suggested looking at the case of the elliptic curve.

A∞ 拟等价的，但在这个情形下，这是一个定理。我在这里画的这个 Lagrange 子流形 L 在拟等价下映到凝聚层 OP，而 L prime 映到结构层 O。不，我是说，存在一个模型，对，我是说，这些范畴里面有更多的对象。我只是给你举一个例子，说明范畴的某些小部分是如何对应起来的。好，那么，最早的那些，嗯，在 Kontsevich 最初的演讲或文章里，他概述了同调镜像对称，他已经建议考察椭圆曲线的情形。


## §8 例：椭圆曲线与 Novikov 域

**[00:57:42–00:59:16]** §8 例：椭圆曲线与 Novikov 域 · 例

> and indeed things work out really nicely there so and and this was worked out in in a lot of detail in the paper in a paper by Polishchuk and Zaslow so in this case we want to take our symplectic manifold to be just a torus of area one and we want to take our dual manifold to be this family of elliptic curves. So I know this looks a little strange but in fact what this really looks like is that we should be doing rigid analytic geometry and indeed that seems to be sort of the somehow the correct framework for doing mirror symmetry because this doesn't look sort of like a standard way of describing an algebraic variety.

而且确实，那里的事情进行得非常漂亮，而且，而且这在 Polishchuk 和 Zaslow 的一篇论文里得到了很多细节上的阐述。所以在这个情形下，我们想把我们的辛流形就取为面积为 1 的环面，而我们想把我们的对偶流形取为这一族椭圆曲线。所以我知道这看起来有点奇怪，但事实上，这真正看起来像是我们应该做刚性解析几何，而且确实，这似乎在某种程度上是做镜像对称的正确框架，因为这看起来不太像描述代数簇的标准方式。

**[00:59:17–00:59:31]** §8 例：椭圆曲线与 Novikov 域 · 例

> but it's the right one for mirror symmetry but maybe I could just explain that the reason we want to have a family of varieties here is that we want this

但它是适合镜像对称的那个。不过也许我可以解释一下，我们这里之所以想要一族代数簇，是因为我们想要这个

**[01:00:00–01:01:47]** §8 例：椭圆曲线与 Novikov 域 · 例

> We want to think of this as a variety defined over the Novikov field lambda, which was formal sums of real powers of a single variable R. So you want to think of this family of varieties as being defined over this Novikov field. Well, really it's most naturally defined over formal power series, and then you want to tensor it, I mean, to a base change to this Novikov field. And the reason we want this mirror variety to be defined over this Novikov field is because on the Fukaya category side, we've seen that it's very difficult to

我们想把它看作一个定义在 Novikov 域 lambda 上的簇，lambda 是一个变量 R 的实数次幂的形式和。所以你想把这一族簇看作定义在这个 Novikov 域上。嗯，实际上它最自然的是定义在形式幂级数上，然后你想对它作张量，我是说，作基变换到这个 Novikov 域。而我们之所以想让这个镜像簇定义在这个 Novikov 域上，是因为在 Fukaya 范畴这一边，我们已经看到，很难

**[01:01:47–01:02:16]** §8 例：椭圆曲线与 Novikov 域 · 例

> to avoid defining the Fukaya category over the Novikov field. So this is some lambda linear category. So if over here our variety M-check were just some complex variety, then its category of coherent sheaves would be some complex linear category. It wouldn't be the same kind of thing. We wouldn't be able to compare it. So it makes sense that it's defined over lambda, and indeed...

避免在 Novikov 域上定义 Fukaya 范畴。所以这是一个 lambda 线性的范畴。所以如果这边我们的簇 M-check 只是一个复簇，那么它的凝聚层范畴就会是一个复线性范畴。它就不会是同一种东西了。我们就无法比较它们。所以把它定义在 lambda 上是合理的，而且确实……

**[01:02:17–01:03:24]** §8 例：椭圆曲线与 Novikov 域 · 例

> mirror symmetry is really about families of varieties when we're in the closed case like this no it should be about more parameters you should be able to so on this side you should be able to think about a you know a family of symplectic forms you know if H2 of your of your manifold has some, you know, is 10-dimensional, then the moduli space of symplectic structures is 10-dimensional, and the Fukaya category should somehow live over that moduli space of symplectic structures. And then on this side, you should take some sort of the, it's not the universal family, but

镜像对称真正关乎的是簇的族，当我们处在像这样的闭情形时——不，它应该关乎更多的参数，你应该能够——所以在这一边，你应该能够考虑一个，你知道，辛形式的族，你知道，如果你的流形的 H2 有一些，你知道，是 10 维的，那么辛结构的模空间就是 10 维的，而 Fukaya 范畴应该以某种方式生活在这个辛结构的模空间之上。然后在这一边，你应该取某种，它不是万有族，而是

**[01:03:24–01:04:04]** §8 例：椭圆曲线与 Novikov 域 · 例

> a family of complex manifolds over the moduli space of complex structures on your manifold. A family of coherent sheaves defined over the space of complex structures on your manifold. The reason we only defined it over lambda with a single variable is for technical reasons that defining the Fukaya category with more parameters like that gets technically complicated.

在你的流形的复结构的模空间上的一族复流形。定义在你的流形的复结构空间上的一族凝聚层。我们只在单变量的 lambda 上定义它的原因，是出于技术上的理由：用那样更多的参数来定义 Fukaya 范畴会在技术上变得很复杂。

**[01:04:04–01:04:39]** §8 例：椭圆曲线与 Novikov 域 · 例

> No, I did it because it's a technical complexity that I'm not sure what exactly the correct way to work around it is. I mean, one can do versions of the Fukaya category with more parameters, but they're conceptually a little bit different from just a family defined over the moduli space of complex structures.

不，我这样做是因为这是一个技术上的复杂性，我不确定绕过它的正确方式究竟应该是什么。我是说，人们可以做出带更多参数的 Fukaya 范畴的各种版本，但它们在概念上跟仅仅定义在复结构的模空间上的一族有些不同。


## §9 椭圆曲线上的对象与 μ2 计算

**[01:04:39–01:06:42]** §9 椭圆曲线上的对象与 μ2 计算 · 正文

> So I've left that stuff out. Okay, so now on our elliptic curve, we're going to have L0, L1, and LP, where P equals A plus IB, and A is... or maybe I should say P equals E to the A plus IB is our complex number sort of parameterizing this choice of this Lagrangian here. So A is this distance of LP from the origin in this direction and E to the IB gives us a local system, a U1 local system.

所以我把那些东西略去了。好，那么现在在我们的椭圆曲线上，我们将有 L0、L1 和 LP，其中 P 等于 A 加 IB，而 A 是……或者也许我应该说，P 等于 E 的 A 加 IB 次方，是我们的复数，它某种程度上参数化了这里这个 Lagrange 子流形的选取。所以 A 是 LP 沿这个方向到原点的距离，而 E 的 IB 次方给我们一个局部系统，一个 U1 局部系统。

**[01:07:01–01:07:33]** §9 椭圆曲线上的对象与 μ2 计算 · 正文

> with monodromy E to the IB. So I mentioned this only very briefly in a previous lecture that you can enhance objects in your Fukaya category by putting local systems on them and then every time you count disks with boundary on that you weight the count of disks by the monodromy of the local system around the boundary. So here L0 and L1 just have trivial local systems.

其单值化为 E 的 IB 次方。所以我在之前的一讲里只是非常简略地提到过，你可以通过给 Fukaya 范畴中的对象装上局部系统来增强它们，然后每次你数边界落在其上的圆盘时，你都用局部系统绕边界的单值化来给圆盘的计数加权。所以这里 L0 和 L1 就只有平凡局部系统。

**[01:07:33–01:09:52]** §9 椭圆曲线上的对象与 μ2 计算 · 正文

> but for every disc we count it will be weighted by the monodromy of this local system with monodromy e to the ib along the part of the boundary the disc passes along. So we have a generator E0 for Floer cohomology of L0 with Lp and we have a generator S for Floer cohomology of L0 with L1 and a generator I'll call EP for... Wait, have I got this the right way around? Yes. And we're going to be interested in calculating the coefficient of E0 in mu2 of S with EP. Okay, and what's the mirror to all this? We have this family of elliptic curves. We're going to take...

但我们数的每一个圆盘都会用这个局部系统的单值化来加权，其单值化为 e 的 ib 次方，沿着圆盘经过的那部分边界。所以我们有 L0 与 Lp 的 Floer 上同调的一个生成元 E0，我们有 L0 与 L1 的 Floer 上同调的一个生成元 S，还有一个生成元，我会叫它 EP，对于……等等，我是不是把它弄反了？对。我们将会对计算 S 与 EP 的 mu2 中 E0 的系数感兴趣。好，那么这一切的镜像是什么？我们有这一族椭圆曲线。我们将取……

**[01:09:52–01:10:43]** §9 椭圆曲线上的对象与 μ2 计算 · 正文

> three coherent sheaves that are going to be mirror to these three Lagrangians L0, L1, and LP. So mirror to L0 is the structure sheaf O, mirror to L1 is a line bundle L, which has first Chern class equal to 1, and mirror to LP is the skyscraper sheaf at

三个将镜像于这三个 Lagrange 子流形 L0、L1 和 LP 的凝聚层。所以 L0 的镜像是结构层 O，L1 的镜像是线丛 L，它的第一陈类等于 1，而 LP 的镜像是位于

**[01:10:49–01:13:54]** §9 椭圆曲线上的对象与 μ2 计算 · 正文

> R to the A, I'll call this Q, R to the A, E to the IB in this elliptic curve M check sub R and mirror to this composition mu2 of S with EP so is the composition of some section S of the line bundle L with evaluation at Q of in some chosen trivialization of L at the point P. And the composition of these guys is the value of the section at Q in whatever local trivialization you've chosen. So to work out all of the holomorphic triangles which will contribute to this product mu2, the best thing to do is to draw the universal cover of our elliptic curve.

R 的 A 次方，我会叫它 Q，R 的 A 次方、E 的 IB 次方，在这条椭圆曲线 M check sub R 中；而对应于这个复合——S 与 EP 的 mu2——的镜像，所以是线丛 L 的某个截面 S 与在 Q 处的求值的复合，在某一个选定的 L 在点 P 处的平凡化下。而这些家伙的复合就是该截面在 Q 处的值，在你所选定的任何局部平凡化下。所以要算出所有将对乘积 mu2 有贡献的全纯三角形，最好的做法是画出我们椭圆曲线的万有覆盖。

**[01:13:55–01:16:42]** §9 椭圆曲线上的对象与 μ2 计算 · 正文

> So we can see all the immersed triangles. So here's S, and here are our copies of E0. Here are our copies of EP. So you can see you're going to get an integer's worth of holomorphic triangles contributing to this A-infinity product, mu2 of S with EP. So here we get an A-infinity product with S, then EP, giving some contribution to E0. Here we get one giving a contribution with S, then EP, then E0, and so on, bigger and bigger, which tells us that mu2 of S with EP is the sum of all integers of R to the symplectic area of the triangle UK times monodromy

所以我们可以看到所有浸入三角形。这里是 S，这里是我们的 E0 的副本。这里是我们的 EP 的副本。所以你可以看到，你会得到整数份的全纯三角形，对这个 A∞ 乘积、即 S 与 EP 的 μ2 有贡献。这里我们得到一个 A∞ 乘积，先 S 后 EP，对 E0 给出一些贡献。这里我们得到一个贡献，先 S、再 EP、再 E0，以此类推，越来越大，这告诉我们 S 与 EP 的 μ2 是对所有整数求和得到的：R 的三角形 UK 的辛面积次幂乘单值性

**[01:16:44–01:17:15]** §9 椭圆曲线上的对象与 μ2 计算 · 正文

> of this local system, which has monodromy E to the IB around the whole thing, but we'll only be looking at the monodromy around one part of the boundary, times E0. So this bit I haven't said before, but I'll just write down the term that goes in there, but this one we're familiar with, that you have to weight all your counts of holomorphic disks by R to the symplectic area.

乘这个局部系统的单值性，它绕整体一周的单值性是 E 的 IB 次幂，但我们只会看绕边界其中一部分的单值性，再乘 E0。所以这一点我之前没说过，但我先把要填进去的项写下来；不过这一项我们很熟悉，就是必须对你所有的全纯圆盘计数都用 R 的辛面积次幂来加权。

**[01:17:24–01:17:58]** §9 椭圆曲线上的对象与 μ2 计算 · 正文

> So what is the symplectic area of this guy? Well, the side length of this triangle is always going to be a plus k, so its area is going to be half a plus k squared. The monodromy, well, the monodromy going around length 1 is e to the i b, so the monodromy going around a side length of length...

那么这个家伙的辛面积是多少？嗯，这个三角形的边长总是 a 加 k，所以它的面积是二分之一乘以 (a 加 k) 的平方。单值性，嗯，绕长度 1 的单值性是 e 的 i b 次幂，所以绕边长为……的单值性……

**[01:17:58–01:19:29]** §9 椭圆曲线上的对象与 μ2 计算 · 正文

> a plus k is e to the i a plus k b this all times e naught so we can take some of the constants out the front so we see this uh this q appearing again r to the a e to the i b and this f of q is now a recognizable function

a 加 k 是 e 的 i 乘以 (a 加 k) 再乘以 b 次幂，这整个再乘 e_0，所以我们可以把一些常数提到前面，于是我们看到这个，呃，这个 q 又出现了，就是 r 的 a 次幂乘 e 的 i b 次幂，而这个 f(q) 现在是一个能认出来的函数


## §10 theta 函数与线丛截面

**[01:20:07–01:22:19]** §10 theta 函数与线丛截面 · 正文

> so it's the sum of r to the half k squared q to the k and we note that f of r times q is equal to which is equal to so f of r times q is r to the minus a half q to the minus one times f of q so this is the the kind of functional equation that theta functions which are sections of line bundles on elliptic curves satisfy So we set L, the mirror to L1, to be the line bundle whose total space is this, where the monodromy of this line bundle is acting on this C factor under this multiplication by R, which is one of the directions

所以它是 r 的 (1/2)k^2 次幂乘 q 的 k 次幂之和，并且我们注意到 f(r 乘 q) 等于——也就是等于——所以 f(r 乘 q) 等于 r 的负二分之一次幂乘 q 的负一次幂，再乘 f(q)。所以这就是那种函数方程，即 theta 函数——它们是椭圆曲线上线丛的截面——所满足的函数方程。于是我们把 L，也就是 L1 的镜像，定义为这样一个线丛：它的全空间是这里这个，其中这个线丛的单值性作用在这个 C 因子上，通过乘以 R，而这是其中一个方向

**[01:22:19–01:23:17]** §10 theta 函数与线丛截面 · 正文

> We can go, you know, one of the generators of first homology of the elliptic curve is r to the minus a half, z to the minus one. That gives the monodromy of this line bundle. And it's well known that, I mean, you can always make the monodromy in the other direction trivial, which is why I've written it in this way. So in particular, sections of this line bundle, written in a local trivialization,

我们可以，你知道，椭圆曲线第一同调的一个生成元是 r 的负二分之一次幂、z 的负一次幂。这给出了这个线丛的单值性。而且众所周知，我是说，你总可以让另一个方向的单值性变成平凡的，这就是我为什么把它写成这种形式。所以特别地，这个线丛的截面，写在局部平凡化下，

**[01:23:23–01:24:29]** §10 theta 函数与线丛截面 · 正文

> have the form S of Z, some infinite sum of powers of Z satisfying some periodicity property, but not just periodicity, periodicity twisted by the monodromy of the line bundle. So we get exactly this functional equation that we saw was satisfied on the mirror side.

具有 S(Z) 的形式，是 Z 的幂的某个无穷和，满足某种周期性，但不仅仅是周期性，而是被这个线丛的单值性扭曲的周期性。于是我们正好得到这个函数方程，也就是我们之前看到在镜像一侧所满足的那个函数方程。

**[01:24:31–01:27:44]** §10 theta 函数与线丛截面 · 正文

> and in particular this this this functional equation gives gives a recursion for the a k in terms of a k minus one so there's exactly one section there's exactly one function like this up to scaling so the the space no that's yeah okay that's true yeah so so there's there's The space of sections of this line bundle, well, there's no higher x's because it's ample, so x is just the same as sections of the line bundle L, and the space of sections is one-dimensional, just like the space of Homs in the Fukaya category between L0 and L1 is one-dimensional, given by this intersection point. So more generally, if you have a Lagrangian of slope K,

并且特别地，这个、这个、这个函数方程给出了一个递推，用 a_{k-1} 表示 a_k，所以恰好有一个截面，恰好有一个这样的函数，差一个缩放；所以这个空间——不，对，好，这是真的，对——所以、所以有、有……这个线丛的截面空间，嗯，没有更高阶的〔?〕，因为它是丰沛的，所以 x 就等同于线丛 L 的截面，而这个截面空间是一维的，就像 Fukaya 范畴中 L0 与 L1 之间的 Hom 空间是一维的那样，由这个交点给出。所以更一般地，如果你有一个斜率为 K 的拉格朗日子流形，

**[01:27:50–01:29:41]** §10 theta 函数与线丛截面 · 正文

> Here's one of slope 3. So L0 is up here. Well, not C. Then you have a three-dimensional space of Homs between L0 and L3 in the Fukaya category. And similarly, yes, K is an integer here. But the space of Homs... So the space of Homs, or of X... is, again, just the space of sections. There are no higher x's because this line bundle is ample. So it's the space of functions S of z, sum of a k z to the k, where S of r dot z equals r to the minus k onto z to the minus k S of z. So now you're going to get a recursion for the coefficients a, oh, sorry, I've used k twice.

这里有一个斜率为 3 的。那么 L0 在这上面。嗯，不是 C。那么在 Fukaya 范畴里，L0 和 L3 之间就有一个三维的 Homs 空间。类似地，对，这里 K 是一个整数。但 Homs 的空间……那么 Homs 的空间，或者说 X 的空间……同样地，就是截面的空间。没有更高阶的 x，因为这个线丛是 ample 的。所以它就是函数 S(z) 的空间，即 sum a_k z^k，其中 S(r·z) 等于 r^{-k}〔?〕z^{-k} S(z)。那么现在你会得到系数 a 的一个递推，哦，抱歉，我把 k 用了两次。

**[01:29:41–01:30:38]** §10 theta 函数与线丛截面 · 正文

> Let me use J. Oh, okay. Actually, maybe it's more efficient the other way. Alright, so now you get, from this functional equation, you'll get a recursion for AJ in terms of AJ minus K. So as soon as you specify the first K coefficients, everything else is determined uniquely. So this is a K-dimensional space of sections, just like this.

让我用 J。哦，好的。其实，也许反过来更有效率。好了，那么现在从这条函数方程，你会得到 A_J 关于 A_{J-K} 的递推。所以只要你指定了前 K 个系数，其余的一切就都唯一确定了。所以这是一个 K 维的截面空间，就像这样。

**[01:30:38–01:32:12]** §10 theta 函数与线丛截面 · 正文

> this space is k-dimensional, there are k intersection points of your Lagrangians and again these sections are called theta functions and are well known in algebraic geometry and now you can start asking what happens when you multiply these theta functions together so for example if you have, so you might take some theta function in here and want to multiply it with a theta function in here to get a theta function in this space and there are all sorts of classical formulae for how to do this and of course in the symplectic geometry world this corresponds to taking some intersection between these Lagrangians and counting triangles weighted by their areas and you can check that everything matches up so there's something kind of non-trivial that actually matches up on the two sides.

这个空间是 k 维的，你的拉格朗日子流形有 k 个交点，而这些截面叫作 theta 函数，它们在代数几何中很有名。现在你可以开始问，把这些 theta 函数乘在一起会发生什么。所以比如说，如果你有一个……你可能会取这里的一个 theta 函数，想把它和这里的某个 theta 函数相乘，得到这个空间里的一个 theta 函数，而关于怎么做这件事，有各种各样的经典公式。当然，在辛几何的世界里，这对应于取这些拉格朗日子流形之间的某个交，并按它们的面积加权来计算三角形。你可以验证一切都对得上，所以确实有某种非平凡的东西在两边真的对上了。


## §11 结束语

**[01:32:12–01:32:20]** §11 结束语 · 题外

> What's all these identities for multiplying theta functions? Okay, I guess it's five, so I'll stop there.

这些用于相乘 theta 函数的恒等式都是什么？好，我想是五条，那我就停在这里。
