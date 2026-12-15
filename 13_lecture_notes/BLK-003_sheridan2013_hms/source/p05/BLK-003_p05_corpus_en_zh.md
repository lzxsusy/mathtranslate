# Nick Sheridan, IAS 2013, Lectures on Homological Mirror Symmetry · 第 5 讲（5/11）— 英中对照

英文＝转写纠错稿，中文＝对照本专栏 HMS 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。
本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。


## §1 配置空间运算子与复合映射

**[00:00:17–00:01:01]** §1 配置空间运算子与复合映射 · 引子

> So the last few times we're talking about the algebraic structure of the Gromov-Witten invariants which turned out to be an algebra over a certain operad which we interpreted in certain ways. So now we're going to see some different operads which also arise as the algebraic structure of some closed string A models but in different contexts which we'll see soon. So let this be the configuration space of

所以前几次我们一直在讲 Gromov–Witten 不变量的代数结构，结果发现它是某个 operad 上的代数，并且我们以某些方式解释了这一点。那么现在我们将会看到一些不同的 operad，它们也会作为某些闭弦 A 模型的代数结构而出现，不过是在不同的背景下，我们很快就会看到。那么，设这是……的配置空间

**[00:01:01–00:03:13]** §1 配置空间运算子与复合映射 · 引子

> K distinct points in the complex plane. Okay, so we define an operad, which is the homology of this space, homology of the space with K points, K ordered points. It's going to depend on the, sorry, well, it's going to depend on the context. We can start over C, but, for example, we saw previously that in the case of Gromov-Witten invariants, the way we were defining algebras over this operad required us to choose coefficients in this Novikov field. But we will see algebras over this operad just defined over C coefficients. I'm trying to think about if the definition of the...

复平面中 K 个不同的点。好，那么我们定义一个 operad，它是这个空间的同调，也就是有 K 个点、K 个有序点的空间的同调。它将依赖于这个，抱歉，嗯，它将依赖于具体背景。我们可以从 C 上开始，但是，例如，我们之前看到，在 Gromov–Witten 不变量的情况下，我们定义这个 operad 上的代数的方式要求我们在这个 Novikov 域中选择系数。但我们将会看到，在这个刚刚定义的 operad 上的代数，其系数只是在 C 上。我在想这个定义是否……

**[00:03:15–00:04:19]** §1 配置空间运算子与复合映射 · 引子

> I think sometimes, I think in the specific geometric example we're going to look at, which is symplectic cohomology, that one could define it over the integers, yes. So recall that we had these composition operators, which had to map like this, satisfy certain compatibilities between them, and this is induced by taking a configuration of points,

我想有时候，我想在我们将要考察的具体几何例子中，也就是辛上同调，人们可以在整数上定义它，对。那么回忆一下，我们有过这些复合算子，它们必须像这样映射，并且彼此之间满足某些相容性，而这是由取一个点的配置所诱导的，

**[00:04:23–00:05:16]** §1 配置空间运算子与复合映射 · 引子

> where the i-th point is distinguished, and another configuration of points, this time n points, and mapping this to the configuration where we take the configuration of n points, then we take the i-th point and insert that configuration into the middle. So this is going to end up being i through to i plus n minus 1.

其中第 i 个点被标记出来，以及另一个点的配置，这次是 n 个点，把它映射到这样的配置：我们取这个 n 个点的配置，然后取第 i 个点，把那个配置插入到中间。所以最终会变成从 i 到 i + n − 1。

**[00:05:17–00:06:45]** §1 配置空间运算子与复合映射 · 引子

> and by relabeling we'll end up with M plus N minus 1 down here. This whole thing was inserted in the I spot. Well, this point that was labeled I has been removed and replaced by this whole thing. Yes. Instead of the I-th point, we now have this configuration glued in there. Yes. That's why I defined it as on the homology level. It doesn't give a map on spaces. That's what Ralph was just saying.

通过重新标号，我们下面会得到 M + N − 1。这整个东西被插到了编号为 I 的位置。嗯，这个标号为 I 的点已经被移除，并被这整个东西替代了。对。我们现在用粘进去的这个配置代替了第 I 个点。对。这就是为什么我把它定义在同调层次上。它并不给出空间上的映射。这正是 Ralph 刚才所说的。

**[00:06:45–00:07:20]** §1 配置空间运算子与复合映射 · 引子

> but we're only talking about the map on the level of homology of these spaces and on the level of homology it doesn't matter how exactly one chose to shrink okay well it's it's all right it is induced by a map on on spaces but that map depends on some extra choices of exactly how much to shrink this configuration and then glue it in

但我们只是在谈论这些空间的同调层次上的映射，而在同调层次上，究竟如何选择收缩方式并不重要，好，嗯，这，这没关系，它确实是由空间上——空间上的一个映射诱导的，但那个映射依赖于一些额外的选择，即究竟把这个配置收缩多少，然后再把它粘进去，

**[00:07:30–00:08:06]** §1 配置空间运算子与复合映射 · 引子

> No, that is not a problem. We're starting off with some distinct points here. Some distinct points here. You shrink this guy down very small so that you choose a neighborhood of the i-th point and shrink this guy down to be the size of that neighborhood where this neighborhood doesn't contain any of the other points.

不，这不是问题。我们这里从一些不同的点出发。这里是一些不同的点。你把这个东西收缩得很小，于是你选取第 i 个点的一个邻域，并把这个东西收缩到那个邻域的大小，而该邻域不包含其他任何点。

**[00:08:06–00:08:58]** §1 配置空间运算子与复合映射 · 引子

> and glue it in there. On the level of homology, it's possible to define, to juice up the definition of these configuration spaces in such a way that these maps can be defined on the level of spaces and one gets an operad in the category of topological spaces, satisfies all the necessary compatibilities, but the homology you get will be the same.

然后把它粘进去。在同调层次上，可以定义——可以给这些配置空间的定义加点料，使得这些映射可以在空间层次上定义，并且得到拓扑空间范畴中的一个 operad，满足所有必要的相容性，但得到的同调是相同的。

**[00:09:01–00:09:42]** §1 配置空间运算子与复合映射 · 引子

> So I'm choosing to work with this simpler version. Okay. And there were some axioms to check, to check that something defines an operad, which basically in this case says if you take the operation of shrinking and inserting, sort of if you've got three configurations and you insert one inside the other inside the other, it doesn't matter which order you inserted those three into each other. It's on the level of homology, it's not going to matter.

所以我选择用这个更简单的版本。好。还有一些公理需要检查，检查某样东西是否定义了一个操作子（operad）；在这种情况下，它基本上说的是，如果你取收缩和插入的运算，比方说你有三个构形，把一个插进另一个，再插进另一个，那么把这三个相互插入的顺序就无所谓了。这是在同调的层次上，不会有影响。


## §2 H0 与 H1 生成元：乘积与李括号

**[00:09:44–00:10:56]** §2 H0 与 H1 生成元：乘积与李括号 · 正文

> So let's see what this operad looks, algebras over this operad look like. So we chose to work with C coefficients. So of course, zeroth homology is just a one-dimensional vector space. First homology is also one-dimensional, generated by the one cycle in this configuration space where the two points rotate around each other.

那么让我们看看这个操作子是什么样子，这个操作子上的代数是什么样子。我们选择用 C 系数。那么当然，第零同调就只是一个一维向量空间。第一同调也是一维的，由这个构形空间中两个点相互绕转的那一个闭链生成。

**[00:10:57–00:13:47]** §2 H0 与 H1 生成元：乘积与李括号 · 正文

> or explicitly Z1 is at 0, Z2 equals e to the i theta, theta between 0 and 2 pi. These two operations generate the operad P. The class in H0 corresponds to an associative product by the same argument as before. The associative operad which is just a one-dimensional vector space in all degrees with identity maps as composition maps and this maps isomorphically to the degree zero homology of our configuration spaces. So what this is saying is any algebra over this operad P has an associative product induced by this class, the class,

或者明确地说，Z1 在 0 处，Z2 等于 e 的 i theta 次方，theta 在 0 和 2 pi 之间。这两个运算生成操作子 P。H0 中的那个类对应一个结合积，论证和之前一样。结合操作子就是在所有次数上都是一维向量空间、以恒等映射为合成映射的那个，它同构地映射到我们构形空间的零次同调上。所以这说明的是，这个操作子 P 上的任何代数都有一个由这个类诱导出的结合积，这个类，

**[00:13:47–00:14:56]** §2 H0 与 H1 生成元：乘积与李括号 · 正文

> the identity class in H0 of this configuration space. Okay. But now we have another operation with two inputs coming from first homology of this configuration space corresponding to rotating one point around the other. So we have more than just an associative algebra. And this corresponds to a Lie bracket. So if we're going...

也就是这个构形空间的 H0 中的恒等类。好。但现在我们有另一个带两个输入的运算，它来自这个构形空间的第一同调，对应于让一个点绕着另一个点转。所以我们拥有的不止是一个结合代数。而这对应于一个 Lie 括号。所以如果我们正在……


## §3 Jacobi 恒等式的链构造

**[00:14:56–00:16:40]** §3 Jacobi 恒等式的链构造 · 正文

> for saying it's a Lie bracket it has to satisfy the Jacobi identity so we need to see that let's write out the Jacobi identity so this corresponds to a homology class in H2 of configuration space with three points which corresponds to taking the first and second point rotating around each other like this, and then putting those inside a little bubble which is rotating around the third point in the space. So that's what happens when we take this class in H1 and apply it to the first two guys. That's this Lie bracket in A and B, in the first and second inputs.

要说它是一个 Lie 括号，它就必须满足 Jacobi 恒等式，所以我们需要看出这一点。让我们把 Jacobi 恒等式写出来。它对应于三个点的构形空间的 H2 中的一个同调类，这个同调类对应于：让第一个点和第二个点像这样相互绕转，然后把它们放进一个小泡泡里，这个小泡泡绕着空间中的第三个点转。所以这就是当我们取 H1 中的这个类并把它作用到前两个家伙上时发生的事。这就是 A 和 B 上的这个 Lie 括号，也就是在第一个和第二个输入上。

**[00:16:40–00:17:30]** §3 Jacobi 恒等式的链构造 · 正文

> and then apply the same thing again to the result of that bracket taking the Lie bracket with C. Okay, so this gives us a two cycle. Now we want a similar thing. Now we have the second and third guys rotating around the first guy and the third and first guys rotating around the second guy. So let's call these cycles C1, C2, C3.

然后再对那个括号的结果做同样的事，也就是与 C 取 Lie 括号。好，这样就给了我们一个 2-闭链。现在我们想要类似的东西。现在我们有第二个和第三个家伙绕着第一个家伙转，以及第三个和第一个家伙绕着第二个家伙转。那么让我们把这些闭链叫作 C1、C2、C3。

**[00:17:50–00:19:04]** §3 Jacobi 恒等式的链构造 · 正文

> So explicitly, we can write out what this two cycle looks like. This is homologous to the picture I drew there, if we just decide to keep Z3 fixed. Epsilon is much less than 1. Now, and similarly for C2 and C3. Now we're going to try, yes, again, we're going to try to define a three chain.

所以明确地说，我们可以把这个 2-闭链的样子写出来。如果我们决定保持 Z3 不动，它就同调于我在那里画的那个图。Epsilon 远小于 1。现在，C2 和 C3 也类似。现在我们试着，对，再一次，我们试着定义一个 3-链。

**[00:19:05–00:20:54]** §3 Jacobi 恒等式的链构造 · 正文

> whose boundary is C1 plus C2 plus C3. So we're going to define it by this formula. So we're starting at T equals zero. We have exactly this chain C1. Z3 is zero. Z1 is e to the i theta 1. Z2 is e to the i theta 1 plus epsilon e to the i theta 2. That's this chain here. And now we...

其边界是 C1 加 C2 加 C3。所以我们用这个公式来定义它。我们从 T 等于零开始。我们正好有这条链 C1。Z3 是零。Z1 是 e 的 i theta 1 次方。Z2 是 e 的 i theta 1 次方加上 epsilon 乘 e 的 i theta 2 次方。就是这里的这条链。现在我们……

**[00:20:54–00:22:14]** §3 Jacobi 恒等式的链构造 · 正文

> smoothly change the radii where we're putting this Z1 and Z2 in such a way that we end up at T equals 1. So at T equals 0 we get Z1. At T equals 1 we have Z3 equals 0. Z1 is epsilon e to the i theta 1. So Z1 is going around Z3 in a little circle. Z2 is epsilon e to the i theta 1 plus e to the i theta 2. So this Z2 is effectively going in a big circle around these little guys going in a little circle here. So one can turn this into a proof that the T equals 1 boundary of this cycle we've defined is homologous to C3. So we've defined a cycle with boundaries C1 and C3.

光滑地改变我们放入 Z1 和 Z2 的半径，使我们最终到达 T 等于 1。于是在 T 等于 0 时我们得到 Z1。在 T 等于 1 时我们有 Z3 等于 0。Z1 是 epsilon e to the i theta 1。所以 Z1 是在绕 Z3 走一个小圆圈。Z2 是 epsilon e to the i theta 1 plus e to the i theta 2。所以这个 Z2 实际上是在绕一个大圆圈，绕着这些在这里走小圆圈的小家伙们。于是可以把这变成一个证明：我们定义的这条闭链在 T 等于 1 处的边界同调于 C3。所以我们定义了一条边界为 C1 和 C3 的闭链。

**[00:22:14–00:24:31]** §3 Jacobi 恒等式的链构造 · 正文

> but it doesn't always lie in our configuration space. When these two auxiliary functions f and g cross, we may have z1 equal to z3. So remove a neighborhood of these points, the boundary of this neighborhood is homologous to c2. No, so we recall that algebra over P is vector space V with maps P of K to hom V tensor K into V. So A, B and C represent elements of whichever vector space we've chosen to define our P algebra structure on.

但它并不总是落在我们的配置空间里。当这两个辅助函数 f 和 g 交叉时，我们可能会有 z1 等于 z3。所以去掉这些点的一个邻域，这个邻域的边界同调于 c2。不，所以我们回忆一下：P 上的代数是一个向量空间 V，带有映射 P of K to hom V tensor K into V。所以 A、B、C 表示我们选择用来定义我们的 P 代数结构的那个向量空间中的元素。

**[00:24:33–00:25:05]** §3 Jacobi 恒等式的链构造 · 正文

> And what we're proving is that any time we define such a structure, the Lie bracket we define by taking the class in H1, CONF C2, that gives us some class in homology here. We map that to here, so that gives us a map V tensor V into V, which is our Lie bracket. And we're proving that...

而我们要证明的是，每当我们定义这样一个结构时，我们通过取 H1, CONF C2 中的类所定义的 Lie 括号，会给出这里同调中的某个类。我们把它映射到这边，于是给出一个 V tensor V 到 V 的映射，这就是我们的 Lie 括号。而我们正在证明……

**[00:25:05–00:25:46]** §3 Jacobi 恒等式的链构造 · 正文

> that that bracket automatically satisfies the Jacobi identity just coming from the structure of the homology of these spaces. Sorry? A, B, and C are elements of V. But somehow what we're proving is you should really imagine A, B, and C as being blanks and what we're proving is really about the operation bracket rather than about any particular algebra.

这个括号自动满足 Jacobi 恒等式，而这仅仅来自于这些空间同调的结构。抱歉？A、B、C 是 V 的元素。但不管怎样，我们要证明的是：你其实应该把 A、B、C 想象成空白，我们真正要证明的是关于括号这个运算，而不是关于任何特定的代数。

**[00:26:00–00:27:07]** §3 Jacobi 恒等式的链构造 · 正文

> Right. So we remove a neighborhood of the points where Z1 equals Z3. Yes. In the image of this map here. Inside the domain here. Yeah. So that after we remove that guy, it actually maps inside configuration space. Yes. But these also satisfy an extra compatibility between them. Yes. Yes. That's right.

对。所以我们去掉 Z1 等于 Z3 的那些点的一个邻域。是的。在这里这个映射的像中。在这里的定义域内。对。所以在我们去掉那个家伙之后，它实际上就映入配置空间内部了。是的。但这些之间还满足一个额外的相容性。是的。是的。没错。


## §4 分次、Poisson 恒等式与 Gerstenhaber 代数

**[00:27:11–00:28:55]** §4 分次、Poisson 恒等式与 Gerstenhaber 代数 · 正文

> Right, so that's correct. It's the bracket. Okay, comment on gradings. So if we equip V with a grading such that these maps, giving the structure maps of our P algebra, Z graded maps, then the algebra, the associative algebra product,

对，所以这是正确的。这就是括号。好，谈谈分次。所以如果我们给 V 装备一个分次，使得这些映射，也就是给出我们 P 代数结构映射的这些映射，是分次的映射，那么这个代数，这个结合代数乘积，

**[00:29:05–00:31:37]** §4 分次、Poisson 恒等式与 Gerstenhaber 代数 · 正文

> is going to be graded because it comes from a class in H0, so this will turn into a degree-preserving map from V tensor V into V, and super-graded commutative. The Lie bracket gives a... graded Lie bracket on the shift rather than on the vector space with the original grading. That's because... No, not always by definition. I mean, it's possible to have other notions. But in this case, all the cases we'll look at will be at least Z mod 2N graded. Yes. It makes the Lie bracket have degree zero. Okay.

就会是分次的，因为它来自 H0 中的一个类，所以这会变成一个从 V tensor V 到 V 的保次数映射，并且是超分次交换的。这个 Lie 括号给出一个……分次 Lie 括号，是在平移后的空间上，而不是在带原始分次的向量空间上。那是因为……不，按定义并不总是这样。我是说，可能有别的概念。但在这个情形下，我们要看的所有情形都至少是 Z mod 2N 分次的。是的。它使得 Lie 括号的次数为零。好。

**[00:31:40–00:33:06]** §4 分次、Poisson 恒等式与 Gerstenhaber 代数 · 正文

> So there's one other compatibility between this associative algebra and this Lie bracket. It's called a Poisson-type identity. So here I'm really writing the algebra product when I'm writing things next to each other. And then proposition, this is a complete set of generators and relations for this operad.

所以这个结合代数与这个 Lie 括号之间还有一个其他相容性。它叫做 Poisson 型恒等式。所以这里当我把东西并排写时，我真正写的是代数乘积。然后命题是：这是这个 operad 的一套完整的生成元与关系。

**[00:33:09–00:34:12]** §4 分次、Poisson 恒等式与 Gerstenhaber 代数 · 正文

> Sorry? Sorry. This is for homogeneous elements of degree. That means the degree of A. So the grading... Yes. At least Z mod 2 graded. Yes. I mean, one can also work with Z mod 2 coefficients. In some contexts, that's all you can do, and sometimes that's useful as well.

抱歉？抱歉。这是针对次数为……的齐次元。也就是 A 的次数。那么分次……对。至少是 Z mod 2 分次的。对。我是说，也可以用 Z mod 2 系数来工作。在某些语境下，你只能这么做，而有时这也很有用。

**[00:34:16–00:35:04]** §4 分次、Poisson 恒等式与 Gerstenhaber 代数 · 正文

> Okay, well, it just means one doesn't have to worry about this sign. It's the same whether it's plus or minus. No, what I was trying to say is that if here one took homology with Z mod 2 coefficients and worked everywhere with V, sorry, all our algebras are algebras over Z mod 2, then signs don't matter.

好，嗯，这只是意味着不必担心这个符号。不管是加号还是减号都一样。不，我想说的是，如果这里取 Z mod 2 系数的同调，并且处处都用 V 来工作，抱歉，我们所有的代数都是 Z mod 2 上的代数，那么符号就无关紧要了。

**[00:35:04–00:36:40]** §4 分次、Poisson 恒等式与 Gerstenhaber 代数 · 正文

> and this identity will hold where we don't care if each term is plus or minus, so we just forget about it. So the proposition is that this is a complete set of generators and relations for this operad, i.e. to give a P algebra is equivalent to giving a product and bracket satisfying these relations.

而这个恒等式在每一项是加还是减都无所谓的意义下成立，所以我们干脆不去管它。那么，这个命题是：这是这个 operad 的一组完整的生成元与关系，也就是说，给出一个 P 代数等价于给出一个满足这些关系的乘积和括号。

**[00:36:44–00:38:33]** §4 分次、Poisson 恒等式与 Gerstenhaber 代数 · 正文

> where by these relations I mean the Jacobi identity and associativity of the algebra and this Poisson type identity as well as the required commutativity of the product and bracket under reversing the order of inputs. The fact that the algebra The algebra product should be graded commutative. That was part of the equivariance of these maps with respect to permuting the inputs. And similarly, the Lie bracket should have some graded anti-symmetry. Okay. This is one operad. Well, up to all our choices of coefficients, yes. It's the operad, which is configurations based on...

这里所说的这些关系，我指的是 Jacobi 恒等式、代数的结合性，以及这个 Poisson 型恒等式，还有在交换输入顺序时乘积和括号应有的交换性。也就是代数……这个代数乘积应当是分次交换的。这是这些映射关于输入置换的等变性的一部分。同样，李括号应当具有某种分次反对称性。好。这是一个 operad。嗯，在我们对系数的所有选择之下，是的。它就是那个 operad，基于……构型的。

**[00:38:34–00:41:15]** §4 分次、Poisson 恒等式与 Gerstenhaber 代数 · 正文

> It's one specific operad, yes. Algebras over this operad are called Gerstenhaber algebras. Yes, that'll be the very next thing we'll do. So first, there's an obvious map of operads from this. homology of configuration space to homology of m bar zero k plus one, which we saw the Gromov-Witten invariants were in algebra over this operad. So in particular, Gromov-Witten invariants automatically give, yes, cohomology of m coefficients in lambda naught, the structure of a Gerstenhaber algebra, but

它是一个特定的 operad，对。这个 operad 上的代数叫作 Gerstenhaber 代数。对，那将是我们接下来马上要做的。那么首先，有一个明显的 operad 映射，从这个……构型空间同调到 m bar zero k plus one 的同调，我们之前看到 Gromov–Witten 不变量位于这个 operad 上的代数中。所以特别地，Gromov–Witten 不变量自动给出，对，以 lambda naught 为系数的 m 的上同调，一个 Gerstenhaber 代数的结构，但是


## §5 到 Gromov-Witten 运算子的映射

**[00:41:18–00:43:20]** §5 到 Gromov-Witten 运算子的映射 · 正文

> Sorry, so this map is defined by regarding C as CP1 minus infinity. So we have K marked points on C, therefore K plus 1 marked points on CP1, therefore an element in here, but one that avoids all the boundary divisors. But this is somehow not very interesting because first homology of configuration space maps to first homology of this space which is trivial in particular the Lie bracket that we get on the cohomology of our manifold from this construction is always trivial so we only see from this construction we only see the associative product which is the small quantum cup product okay but we will see my plan is next lecture to talk about

抱歉，那么这个映射是把 C 看作 CP1 减去无穷远点来定义的。所以我们在 C 上有 K 个标记点，因此在 CP1 上有 K 加 1 个标记点，因此得到这里的一个元素，但它避开所有边界除子。不过这多少有点没意思，因为构型空间的第一同调映射到这个空间的第一同调，而后者是平凡的；特别地，我们从这一构造在流形的上同调上得到的李括号总是平凡的，所以我们从这一构造中只能看到结合乘积，也就是小量子上杯积，好，但我们会看到，我的计划是下一讲讲

**[00:43:20–00:44:01]** §5 到 Gromov-Witten 运算子的映射 · 正文

> some examples of closed string A models in which we naturally obtain a Gerstenhaber algebra structure on our theory in which the Lie bracket is non-trivial. And that will be symplectic cohomology. So that will be something different from Gromov-Witten invariants. Okay, so now let me tell you finally about...

闭弦 A 模型的一些例子，在其中我们自然地在我们理论中得到一个 Gerstenhaber 代数结构，其中李括号非平凡。而那将是辛上同调。所以那将是不同于 Gromov–Witten 不变量的东西。好，那么现在让我最后讲讲……


## §6 B 型模型的切向上同调与 Schouten–Nijenhuis 括号

**[00:44:01–00:47:10]** §6 B 型模型的切向上同调与 Schouten–Nijenhuis 括号 · 正文

> what appears on the other side of mirror symmetry the closed string B model and we'll see that this naturally has a Gerstenhaber algebra structure so let M be a complex manifold or alternatively some algebraic variety one part of the closed string B model is the tangential cohomology which is our name for this object the cohomology in the sense of sheaf cohomology of the exterior algebra on the sheaf of holomorphic tangent vectors, tangent vector fields to our manifold. So we call this exterior algebra on the tangent vector, sheaf of tangent vectors, sheaf of polyvector fields. Yes, holomorphic, yes. So this sheaf of polyvector fields is naturally

镜像对称另一侧出现的东西，闭弦 B 模型，我们会看到它自然地具有 Gerstenhaber 代数结构。那么设 M 是一个复流形，或者也可以说是某个代数簇。闭弦 B 模型的一部分是切向上同调，这是我们给这个对象的名称：全纯切向量层、也就是流形的切向量场层上的外代数、在层上同调意义下的上同调。所以我们把这叫作切向量上的外代数，切向量层，多向量场层。对，全纯的，对。那么这个多向量场层自然地

**[00:47:11–00:48:08]** §6 B 型模型的切向上同调与 Schouten–Nijenhuis 括号 · 正文

> a sheaf of Gerstenhaber algebras. So the product, associative algebra product, is the exterior or wedge product on the exterior algebra. So that's, I mean, this is, clearly has an algebra structure and this is, that's what that is. And the bracket is less trivial. It's what's called the

Gerstenhaber 代数的一个层。那么乘积，结合代数乘积，就是外代数上的外积或楔积。所以这就是，我是说，这显然具有代数结构，这就是，那就是它。而括号则没那么平凡。它就是所谓的

**[00:48:14–00:49:17]** §6 B 型模型的切向上同调与 Schouten–Nijenhuis 括号 · 正文

> Schouten-Nijenhuis bracket. So the bracket of two vector fields under the Schouten-Nijenhuis bracket is the same as their Lie bracket, and the bracket of a function, just a holomorphic function with a vector field is just evaluating the vector field on the function, differentiating in the direction. Sorry. Yes.

Schouten–Nijenhuis 括号。所以两个向量场在 Schouten–Nijenhuis 括号下的括号与它们的 Lie 括号相同，而一个函数，就是一个全纯函数与一个向量场的括号，不过就是将向量场作用在函数上，沿那个方向求导。抱歉。对。

**[00:49:19–00:50:11]** §6 B 型模型的切向上同调与 Schouten–Nijenhuis 括号 · 正文

> That's right, it's a vector field. No, no, I was just meaning to indicate, I don't know, maybe I should put a bullet instead. It's just to indicate a... Oh, okay, sure. Do you want me to do that? No? That's right, it's, yes, exactly. Let me leave it like that. Yes, that's what I'm...

对，它是一个向量场。不，不，我只是想表示，我也不知道，也许我应该改放一个项目符号。这只是在表示一个……哦，好，当然。你要我那样做吗？不要？对，就是这么，对，正是。就让它这样吧。对，那就是我……

**[00:50:12–00:52:55]** §6 B 型模型的切向上同调与 Schouten–Nijenhuis 括号 · 正文

> explain it, that's what I, all right, so giving these two conditions on the Schouten-Nijenhuis bracket is on low degree polyvector fields, determinate uniquely via the Poisson identity, which we recall, well, is this one here. So once we know what, The bracket looks like on the lowest degree things. We can upgrade it to knowing what it looks like on products of those things together using this relation here, zero. So one can write this out explicitly. So if we have a bunch of vector fields that we're wedging together, then the Schouten-Nijenhuis bracket is sum of minus one to the i plus j.

解释它，那就是我……好吧，那么在 Schouten–Nijenhuis 括号上给出这两个条件，也就是在低次多向量场上，通过 Poisson 恒等式唯一确定，我们记得，就是这里的这个。所以一旦我们知道，这个括号在最低次的东西上是什么样子。我们就能利用这里的这个关系，零，把它提升到知道它在那些东西的乘积上是什么样子。所以可以把它明确写出来。所以如果我们有一堆向量场，把它们楔在一起，那么 Schouten–Nijenhuis 括号就是 -1 的 i+j 次方之和。

**[00:52:55–00:55:16]** §6 B 型模型的切向上同调与 Schouten–Nijenhuis 括号 · 正文

> I think that's the correct sign. So, by working inductively from these guys together with this relation, one can define the bracket of any two polyvector fields which are a wedge of holomorphic vector fields, one through M and one through N. And it looks like this. And then, from this formula one has to check that that this relation is really satisfied and the Jacobi relation is satisfied. That's, well, the only way I did that was by plugging it into this formula. But, okay, all right, so maybe I didn't have to do it. Okay, so maybe I did the stupid verification then. Okay, all right, so we have this exterior product, this Schouten-Nijenhuis bracket, and these together make the,

我想那是正确的符号。所以，从这些东西出发并结合这个关系归纳地做，就可以定义任意两个多向量场的括号，它们是全纯向量场的楔积，一个从 1 到 M，一个从 1 到 N。它看起来是这样的。然后，从这个公式出发，必须验证这个关系确实满足，并且 Jacobi 关系也满足。那，好吧，我那样做的唯一方式就是把它代入这个公式。但是，好，好吧，所以也许我本来不必做它。好，那么也许我当时做了那个愚蠢的验证。好，好吧，所以我们有这个外积、这个 Schouten–Nijenhuis 括号，它们合在一起构成

**[00:55:16–00:56:52]** §6 B 型模型的切向上同调与 Schouten–Nijenhuis 括号 · 正文

> structure of a Gerstenhaber algebra on this sheaf. And it follows that the sheaf cohomology of this sheaf is also a Gerstenhaber algebra. Okay. Yes. I can't, no. Sorry. I guess I've always, well, I would like it if there were, but I've never seen anyone give any explanation like that in the literature.

这个层上的 Gerstenhaber 代数结构。由此可知这个层的层上同调也是一个 Gerstenhaber 代数。好。对。我不能，不。抱歉。我想我一直，好吧，如果真有的话我会喜欢，但我在文献中从未见过有人给出过那样的解释。


## §7 Landau–Ginzburg 模型与超势

**[00:57:06–00:59:20]** §7 Landau–Ginzburg 模型与超势 · 定义

> Good question. It's, yes, it's the sum of the, it's P plus Q, yes. Okay, and now we're going to define a slightly different, a slight twist on this. So a name that we've inherited from physics, a Landau-Ginzburg model, M comma W, is an algebraic variety, I believe it's In all cases, I know it's smooth. In all cases, I know mirror symmetry applies to it smooth. M with a holomorphic function on it, which is this W. And this W is called the superpotential. Again, coming from the physics literature. No. Right, well, never. Never, presumably. No, the...

好问题。它是，对，它是那个的和，就是 P 加 Q，对。好，现在我们要定义一个稍有不同的，对此做一点小改动。所以一个我们从物理学继承来的名字，Landau–Ginzburg 模型，M 逗号 W，是一个代数簇，我相信它是 在所有情形下，我知道它是光滑的。在所有情形下，我知道镜像对称对它成立，光滑的。M 上带一个全纯函数，就是这个 W。而这个 W 被称为超势。同样，来自物理学文献。不。对，好吧，从不。从不，大概吧。不，那个……

**[00:59:20–00:59:54]** §7 Landau–Ginzburg 模型与超势 · 定义

> The, well, I can, no, the point of the B model on a Landau-Ginzburg model, it's meant to be about the singularities of W. So in both closed and open strings, there is some theorem along the lines that whatever version of the B model you define, it only depends on a formal neighborhood of the singular.

那个，好吧，我可以，不，Landau–Ginzburg 模型上 B 模型的要点在于，它本意是关于 W 的奇点。所以在闭弦和开弦中，都有某种大致这样的定理：无论你定义 B 模型的哪个版本，它只依赖于奇点的形式邻域。

**[00:59:54–00:59:55]** §7 Landau–Ginzburg 模型与超势 · 定义

> points of W.

W 的点。

**[01:00:05–01:02:13]** §7 Landau–Ginzburg 模型与超势 · 定义

> So if we've got one of these guys, which frequently come up as mirrors to honest, smooth, symplectic manifolds, we have to define what the analog of this sheaf of polyvector fields is. And it's the cohomology of the same thing, sheaf cohomology of polyvector fields, but with the differential, Schouten-Nijenhuis bracket, with the superpotential W. All right, so because of this fact that functions when bracketed together with the Schouten-Nijenhuis bracket give zero, bracket with W is a differential, and, okay, because that and the Jacobi identity, okay, right, so maybe I should just write it out. I'll get some signs here.

那么，如果我们有这样一个东西——它们经常作为诚实的、光滑的辛流形的镜像出现——我们就得定义这个多向量场层的类似物是什么。它是同一个东西的上同调，即多向量场层的层上同调，但带有微分，也就是与超势 W 作 Schouten-Nijenhuis 括号。好，那么因为这样一个事实：函数相互用 Schouten-Nijenhuis 括号括起来会得到零，所以与 W 作括号是一个微分，而且，好，因为这一点再加上 Jacobi 恒等式，好，对吧，所以也许我应该直接把它写出来。我这里会碰上一些符号。

**[01:02:28–01:05:18]** §7 Landau–Ginzburg 模型与超势 · 定义

> so all other terms in the Jacobi identity will involve w bracketed with w which is zero so this is a differential furthermore the Jacobi identity says that okay so i'm sorry i'm not writing signs here so this can be written as a version of the the Leibniz rule which means the bracket descends to this cohomology i'm oh I'm sorry, the two goes on the other side, right? Yes. Two of these guys gives this guy. Okay. It's because... Alright, the reason it doesn't come out the way you would expect is because W is in degree zero, but as we saw earlier in the definition of the Gerstenhaber algebra, the Lie bracket is on...

所以 Jacobi 恒等式中的所有其他项都会涉及 w 与 w 作括号，而那是零，所以这是一个微分。此外，Jacobi 恒等式说明，好，所以——抱歉，我这里没写符号——所以这可以写成某种 Leibniz 法则的形式，这意味着括号下降到上同调上。我——哦，抱歉，那个 2 应该放在另一边，对吧？对。两个这样的东西给出这个。好。这是因为……好吧，它之所以不像你预期的那样出来，是因为 W 位于 0 次，但正如我们之前在那个 Gerstenhaber 代数的定义中看到的，Lie 括号是作用在……


## §8 W 括号微分、Leibniz 法则与仿射情形

**[01:05:18–01:07:49]** §8 W 括号微分、Leibniz 法则与仿射情形 · 正文

> respects degrees in the shift by one of the grading. So W is odd as far as the Lie bracket is concerned. And I think, well, okay, I really should have written out the Jacobi identity with its signs in my notes, but sorry I didn't. Yeah, should have prepared that. So I guess, yeah, I guess...

……在分次平移一位的意义下保持次数。所以对 Lie 括号而言，W 是奇次的。而且我想，嗯，好，我确实应该在我的笔记里把带符号的 Jacobi 恒等式写出来，但抱歉我没写。对，本该准备好这个的。所以我想，对，我想……

**[01:07:49–01:08:26]** §8 W 括号微分、Leibniz 法则与仿射情形 · 正文

> In all the cases I know M is affine, which probably means these two things, at least there's a spectral sequence in which the E2 page is this guy leading to the thing you were talking about, probably. But I haven't seen that definition. I don't know why it should be this rather than that.

我知道的所有情形里，M 都是仿射的，这大概意味着这两件事，至少存在一个谱序列，其 E2 页是这个东西，并收敛到你刚才说的那个东西，大概是吧。但我没见过那个定义。我不知道为什么应该是这个而不是那个。

**[01:08:31–01:10:46]** §8 W 括号微分、Leibniz 法则与仿射情形 · 正文

> perhaps in the affine case they're the same thing anyway which is I think all that I all the examples, no it's not all the examples but yeah I'm not sure of the answer to the question sorry what is so also Poisson identity implies that this differential we've defined is a derivation with respect to the algebra structure, the associative algebra structure. So that also, what it means is for all U and V in here, DW, this is bracket with W, of U times V is DWU times V plus, again a sign, U times DWV.

也许在仿射情形下它们无论如何是同一个东西，我想这是——我所——所有例子都是这样，不，不是所有例子，但，对，我不确定这个问题的答案，抱歉，嗯，所以另外，Poisson 恒等式意味着我们定义的这个微分关于代数结构、即结合代数结构是一个导子。所以这也意味着，对于这里面的所有 U 和 V，DW 也就是与 W 作括号，作用于 U 乘 V 的结果是 DWU 乘 V 加上——又是一个符号——U 乘以 DWV。

**[01:11:15–01:12:21]** §8 W 括号微分、Leibniz 法则与仿射情形 · 正文

> So this algebra also descends to the cohomology. So we really do obtain a Gerstenhaber algebra structure on the cohomology of this. So an example that's particularly nice, if we're working over some field and our variety is just affine space, n-dimensional affine space over our base field, W will be some...

所以这个代数也下降到上同调上。所以我们确实在这个东西的上同调上得到了一个 Gerstenhaber 代数结构。那么一个特别好的例子是，如果我们在某个域上工作，而我们的簇只是仿射空间，即基域上的 n 维仿射空间，那么 W 将是某个……

**[01:12:21–01:14:59]** §8 W 括号微分、Leibniz 法则与仿射情形 · 正文

> polynomial and n variables, then this cohomology is just, well, this is affine, so we just get exterior algebra over our ring to the nth power, so we, or, can I write this a different way, where it's also a polynomial ring in n commuting variables and n anti-commuting variables, and the Schouten-Nijenhuis bracket, with W is the same, turns out to be the same thing as contraction with the differential of W. So we get a Koszul complex for the differential, the partial derivatives of W. So that's a particularly nice case.

……多项式，n 个变量，那么这个上同调就是，嗯，这是仿射的，所以我们只是得到我们环上的外代数，到 n 次幂，所以我们，或者，我能不能换一种写法，把它也写成 n 个交换变量和 n 个反交换变量的多项式环，而与 W 的 Schouten-Nijenhuis 括号，是一样的，结果等同于与 W 的微分作缩并。所以我们得到关于微分的 Koszul 复形，也就是 W 的偏导数。所以这是一个特别好的情形。

**[01:14:59–01:16:14]** §8 W 括号微分、Leibniz 法则与仿射情形 · 正文

> Which of the two is one you just said? What I'm saying here is that in this case, this complex of which we are taking the cohomology is a Koszul complex for the... No, if W has some singularities, then we actually get non-trivial. Right, it's just global sections, yes. Yes, so if...

这两个当中哪一个是你刚才说的那个？我在这里说的是，在这种情况下，我们取上同调的这个复形是……的一个 Koszul 复形……不，如果 W 有一些奇点，那么我们实际上会得到非平凡的。对，它就是整体截面，是的。是的，所以如果……


## §9 镜像对称预言与全纯体积形式

**[01:16:14–01:17:15]** §9 镜像对称预言与全纯体积形式 · 正文

> M, some symplectic manifold, is mirror to M-check, some algebraic variety, respectively M-check, W-check, some Landau-Ginzburg model. Then the small quantum cohomology should be isomorphic to this tangential cohomology, respectively the tangential cohomology of the Landau-Ginzburg model, if the mirror is one of those. As algebras,

M，某个辛流形，与 M-check，某个代数簇，镜像；相应地，M-check、W-check，某个 Landau–Ginzburg 模型。那么小量子上同调应该同构于这个切向上同调，相应地，同构于 Landau–Ginzburg 模型的切向上同调，如果镜像属于其中一种的话。作为代数，

**[01:17:41–01:18:13]** §9 镜像对称预言与全纯体积形式 · 正文

> In fact, as Gerstenhaber algebras, we saw earlier that on the quantum cohomology side, the Lie bracket we naturally got was trivial. So in fact, mirror symmetry predicts when we have quantum cohomology as our A model, the Lie bracket on this tangential cohomology is trivial. We only have the algebra structure as the relevant in this part of mirror symmetry, in this context.

事实上，作为 Gerstenhaber 代数，我们之前看到在量子上同调这一边，我们自然得到的 Lie 括号是平凡的。所以事实上，镜像对称预言，当我们把量子上同调作为 A 模型时，这个切向上同调上的 Lie 括号是平凡的。在这部分镜像对称中、在这个语境下，相关的只有代数结构。

**[01:18:17–01:21:10]** §9 镜像对称预言与全纯体积形式 · 正文

> Yes, so why would this Schouten-Nijenhuis bracket turn out to be trivial? Well, if we have some holomorphic volume form, this is some N0, non-vanishing N0 form, then contraction, so we write M to be consistent with OU. So if we have a holomorphic volume form, capital Omega, We can define a map from tangential cohomology, this is polyvector fields, to cohomology of holomorphic differential forms, that's omega star of m, and this map is defined by taking alpha in here and contracting it with our n-zero form living in the top degree part here. And in fact this is going to be an isomorphism.

是的，那么这个 Schouten–Nijenhuis 括号为什么会是平凡的？嗯，如果我们有某个全纯体积形式，这是某个 N0，非零的 N0 形式，那么缩并，所以我们写 M 以便与 OU 保持一致。所以如果我们有一个全纯体积形式，大写的 Omega，我们可以定义一个映射，从切向上同调到全纯微分形式的上同调，也就是 omega star of M，而这个映射的定义是取这里的 alpha，把它与我们位于这里最高次部分的 n-zero 形式缩并。而事实上这会是一个同构。


## §10 Dolbeault 分解、Tian–Todorov 引理与 BV 代数

**[01:21:10–01:23:36]** §10 Dolbeault 分解、Tian–Todorov 引理与 BV 代数 · 定理

> so let's say smooth complex manifold okay so let delta which is a map from this one so we take the Dolbeault resolution of holomorphic differential forms on M so the the differential here will be the the del bar operator on forms cohomology of this gives us cohomology of our holomorphic differential forms. But then we also have another operator, which is the del operator. And on identifying this cohomology with our tangential cohomology via this map, we pull this del back to delta on tangential cohomology. Then we have a lemma due to Tian and Todorov that, in fact,

那么假设是光滑复流形，好，那么设 delta 是一个从这个东西出发的映射，所以我们取 M 上全纯微分形式的 Dolbeault 预解，那么这里的微分将是形式上的 del bar 算子，这个东西的上同调给出我们的全纯微分形式的上同调。但接着我们还有另一个算子，也就是 del 算子。而通过这个映射把这个上同调与我们的切向上同调等同起来时，我们把这个 del 拉回到切向上同调上的 delta。然后我们有一个 Tian 和 Todorov 的引理，它实际上，

**[01:23:36–01:24:40]** §10 Dolbeault 分解、Tian–Todorov 引理与 BV 代数 · 定理

> The bracket satisfies an identity that looks like this. Okay? Yes. Well, I won't have time to say that this time. But yes, an operator delta like this, which satisfies this relation relating the product and the bracket, and furthermore, delta squared equals zero. This equips our...

这个括号满足一个看起来像这样的恒等式。好吗？是的。嗯，我这次没时间讲那个了。但是，是的，一个像这样的算子 delta，它满足这个把乘积与括号联系起来的关系，而且还有 delta 的平方等于零。这就把我们的……

**[01:24:40–01:27:23]** §10 Dolbeault 分解、Tian–Todorov 引理与 BV 代数 · 定理

> algebra with the structure of a BV algebra on top of the Gerstenhaber algebra structure, some extra structure that exists. Okay, so we can get the bracket in terms of the product and this delta that is pulled back from the holomorphic differential on PQ forms. This is something that can just be proved locally. So if M is Compact Kähler, then the Hodge to de Rham spectral sequence, also called Frölicher, degenerates at the E1 page, which is another way of saying that the differential on the E1 page, which is the holomorphic, this vanishes. And in particular we get this Hodge decomposition of the...

代数以 BV 代数的结构，叠加在 Gerstenhaber 代数结构之上，某种额外存在的结构。好，所以我们可以用乘积和这个从 PQ 形式上的全纯微分拉回的 delta 来表示这个括号。这是可以局部证明的东西。所以如果 M 是紧 Kähler 的，那么 Hodge 到 de Rham 谱序列，也叫 Frölicher 谱序列，在 E1 页退化，这也就是说 E1 页上的微分，也就是那个全纯的微分，它为零。于是特别地，我们得到 Hodge 分解，对……的


## §11 紧 Kähler 流形上李括号的消失

**[01:27:23–01:28:39]** §11 紧 Kähler 流形上李括号的消失 · 定理

> de Rham cohomology of our manifold M. But now this delta that we defined here is the pullback of del under an isomorphism between tangential cohomology and cohomology of differential forms. So that also vanishes, which means that the Schouten-Nijenhuis bracket vanishes by the Tian-Todorov lemma that I just put up there. So in fact, If M is a compact Kähler manifold admitting a holomorphic volume form, then automatically this Lie bracket vanishes, which mirrors what we saw on the quantum cohomology side, that the Gerstenhaber algebra structure naturally defined on here had vanishing Lie bracket.

我们流形 M 的 de Rham 上同调。但是现在我们在这里定义的 delta 是 del 在切向上同调与微分形式的上同调之间的一个同构下的拉回。所以那个也消失，这意味着根据我刚才写在上面那里的 Tian–Todorov 引理，Schouten–Nijenhuis 括号消失。所以事实上，如果 M 是一个紧 Kähler 流形并带有一个全纯体积形式，那么这个 Lie 括号自动消失，这正对应我们在量子上同调那一边看到的情况：那里自然定义的 Gerstenhaber 代数结构具有消失的 Lie 括号。


## §12 结束与提问

**[01:28:39–01:28:45]** §12 结束与提问 · 题外

> I think that's the end of my time, so any questions?

我想我的时间到了，那么有什么问题吗？
