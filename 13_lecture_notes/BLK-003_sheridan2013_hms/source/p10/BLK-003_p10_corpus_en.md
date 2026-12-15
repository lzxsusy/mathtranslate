# Nick Sheridan, IAS 2013, Lectures on Homological Mirror Symmetry · 第 10 讲（10/11）— 英文转写

全讲时长 01:24:43（5083 s）；本文件覆盖 00:00:15–01:24:39。
英文为 faster-whisper large-v3 转写 + `BLK-003_p10_fixes.tsv` 纠错后的结果，
口语未做书面化改写。本课程为黑板讲座，无讲义页，故源码 `page`/`anchor` 留空，
`section` 指向 `notes_map.md` 的课程大纲；逐块元数据见 `alignment.jsonl`。


## §1 开场与课程安排

**[00:00:15–00:00:55]** §1 开场与课程安排 · 题外

Yes, 11. Yes, so I guess this is the second last for this semester because I'm away next week, you're away the week after, and then I'm away the week after, and then there's one, and then I'm away the week after that, so I guess we only have two. In three weeks. Yes, I guess...


## §2 A∞ 态射与拟等价

**[00:00:55–00:03:01]** §2 A∞ 态射与拟等价 · 正文

I only have today and the next one, so today I'm going to talk about getting closed string out of open string. Next time, I guess I'll talk about the derived category and some simple examples of homological mirror symmetry. Right, okay. Okay, so today, closed open maps. So first I want to say what this notion of equivalence between A-infinity algebras or categories that I didn't make explicit last time, what that actually is. So if we've got A-infinity algebras, A and B, then an A-infinity morphism is a collection of maps from A tensor S to B for all S greater than or equal to 1, satisfying this equation.

**[00:03:28–00:04:35]** §2 A∞ 态射与拟等价 · 正文

So the sum over all ways of inserting a mu, this is a mu A, inside an F, F is our part of the morphism, and that's equal to the sum over all ways of putting Fs everywhere inside a mu B, and there are no signs on that side. Okay, in particular...

**[00:04:44–00:06:11]** §2 A∞ 态射与拟等价 · 正文

We have this equation for F1, which means we have a well-defined, we have a chain map from cohomology of A to cohomology of B. I should say the degree of these maps is 1 minus S. So that's the first part of this equation for S equals 1 in that equation. S equals 2 in that equation gives us this.

**[00:06:11–00:07:44]** §2 A∞ 态射与拟等价 · 正文

which implies that F1 is an algebra homomorphism. So from our A-infinity structure, we remember one part of the data we get from it is that the cohomology of the differential mu1 is an associative algebra, but that's not everything. and an A-infinity morphism is a souped-up version of an algebra homomorphism but it keeps track of all these higher associativities. There exists a notion of composition of A-infinity morphisms and if this cohomology level map is an isomorphism

**[00:07:51–00:08:44]** §2 A∞ 态射与拟等价 · 正文

we call F a quasi-isomorphism and this is the correct notion of equivalence between A-infinity algebras we always want to determine them up to quasi-isomorphism so basically using exactly the same formulae we define the notion of an A-infinity functor

**[00:08:50–00:10:29]** §2 A∞ 态射与拟等价 · 正文

between A infinity categories, and if the cohomology level functor F1 is an equivalence of categories, we call F a quasi-equivalence. Okay, one of the, just an aside, one of the nice things about A infinity morphisms and A infinity A-infinity quasi-isomorphisms and A-infinity quasi-equivalences is that they can always be inverted up to homotopy. So this makes the theory of these things very convenient because we don't have any of this kind of formally inverting quasi-isomorphisms that makes working with...


## §3 Fukaya 范畴与 DG 增强

**[00:10:29–00:13:09]** §3 Fukaya 范畴与 DG 增强 · 正文

derived categories sometimes difficult when in the A-infinity world this is more convenient. So last time we introduced the Fukaya category of a symplectic manifold M under certain assumptions. It's an A-infinity category and at least for the versions that that make sense to talk about the it is independent of all choices made in its construction up to this notion of A-infinity quasi-equivalence. So that's the sense in which it's independent of choices. Indeed, we work with a, when we, in algebraic geometry, we don't work with a triangulated category, we work with a DG enhancement of it.

**[00:13:10–00:13:42]** §3 Fukaya 范畴与 DG 增强 · 正文

So a particular example of an A-infinity category is one that only has mu1 and mu2, and that's a DG category by definition. And there are many ways of cooking up a DG category underlying your category of coherent sheaves, and working with those DG categories indeed has much nicer properties, which we'll talk about in the next lecture.


## §4 Hochschild 上同调与 Morita 不变性

**[00:13:42–00:14:42]** §4 Hochschild 上同调与 Morita 不变性 · 正文

It's the right thing to work with for mirror symmetry. When we set up an equivalence between the Fukaya category and the category of coherent sheaves, it will be an A-infinity quasi-equivalence in this sense, where on the category of coherent sheaves we're working with the DG structure underlying it. Yes, that's the idea. I mean, we'll replace everything by an injective resolution. Exactly. So we defined the Hochschild cohomology.

**[00:14:43–00:15:24]** §4 Hochschild 上同调与 Morita 不变性 · 正文

of an A-infinity category C. It is the cohomology of the Hochschild co-chain complex with the differential that is Gerstenhaber bracket by the structure maps mu regarded as an element of the Hochschild co-chain complex. This was how we defined what it means to be an A-infinity category was mu is an element of the Hochschild co-chain complex.

**[00:15:26–00:17:07]** §4 Hochschild 上同调与 Morita 不变性 · 正文

it's naturally a Gerstenhaber algebra and it's a theorem which can refer to as Morita invariance suggests there's a more general version of the theorem but the version we'll be concerned with is if C and D are quasi-equivalent A-infinity categories then they have isomorphic Hochschild cohomologies but note

**[00:17:11–00:17:44]** §4 Hochschild 上同调与 Morita 不变性 · 正文

But it's not true that, for example, if you replace your A-infinity category C by its cohomology category, so that's a perfectly good A-infinity category, it just only has mu2 in it, it doesn't have any other A-infinity operations. And that one is, the cohomology category of this one is, by definition, the same as the cohomology category of that one.

**[00:17:44–00:20:25]** §4 Hochschild 上同调与 Morita 不变性 · 正文

but their Hochschild cohomologies are not the same. So it's very important that you take this A-infinity version. That is the right one to work with. So that's the last example I'm going to do. But yes, there is. So there is a natural homomorphism of Gerstenhaber algebras from the quantum cohomology or if M is non-compact then the symplectic cohomology and this is called the closed open string map for obvious reasons so here we have our closed string invariants that I so belabored these are the quantum cohomology or the symplectic cohomology here this Fukaya category is what we


## §5 闭-开弦映射的动机与预期

**[00:20:25–00:21:31]** §5 闭-开弦映射的动机与预期 · 正文

called the open string invariants. And this is how you relate the two. There's a map from the closed string invariants to Hochschild cohomology of the open string invariants. And this has a bunch of useful properties. So I'm going to summarize a bit of philosophy about it before explaining the definition. It's expected to be an isomorphism for nice M.

**[00:21:35–00:22:49]** §5 闭-开弦映射的动机与预期 · 正文

No, for Weinstein manifolds, this should be, for Weinstein manifolds, symplectic cohomology to Hochschild cohomology of the wrapped Fukaya category, if Bourgeois, Ekholm, Mandela, Eliashberg's work, you know, is brought to completion and brought into this, the appropriate framework, then this will be true for Weinstein manifolds. For compact M, There are criteria which guarantee this is an isomorphism, which are weaker than it's an isomorphism. But, yeah, this is not worked out in detail. I mean, there are examples. For example, if one works with a non-compact manifold and one puts here the compact Fukaya category, if one doesn't enlarge it to the wrapped in this one, if M is compact,

**[00:22:54–00:24:08]** §5 闭-开弦映射的动机与预期 · 正文

I don't know examples where it just doesn't work, but if you put here for M the Kodaira-Thurston manifold, for which it's very difficult to find any nice Lagrangians, you know, it's not clear that there will be, I mean, you could imagine having a manifold here which doesn't have any nice objects of its Fukaya category at all, and then You know, maybe the Fukaya category is empty. If one enlarges it in some sort of way that we don't know how to define, then yes, maybe this is true, but that's the style of things where this doesn't work, when M doesn't have enough nice Lagrangians in it. This one is right. Yeah, and it's really that the Fukaya category is wrong because somehow geometric Lagrangians are not enough to see the right open string theory or something.

**[00:24:08–00:24:45]** §5 闭-开弦映射的动机与预期 · 正文

something along those lines. Physicists have various ideas on what other things should be in the Fukaya category. They think the Fukaya category should have the fundamental class of M in it, not Lagrangian things, co-isotropic branes. But there one has some kind of very non-local effects running around, trying to do things with boundary conditions on that.

**[00:25:32–00:26:53]** §5 闭-开弦映射的动机与预期 · 正文

but I mean there's some interesting examples I mean I've seen some talks by Sergei Gukov where he talks about the fundamental class of the manifold as if it were an object of the Fukaya category and uses it to get some interesting knot invariants out that's so somehow physicists know how to play with this and we don't but anyway okay so that's one remark So, okay, and here's another one that also I don't believe is fully worked out in all the detail that it should be true in. It's expected to respect more operadic structure than just the Gerstenhaber algebra structure that sort of always exists on the Hochschild cohomology of an A-infinity category.


## §6 高阶结构与生成性

**[00:26:54–00:28:10]** §6 高阶结构与生成性 · 正文

and the exact nature of this, I mean, it's understood in many cases, I mean, what this is, but it really depends on what kind of symplectic manifold M is. If it's Calabi-Yau, Fano, non-compact, a Landau-Ginzburg model, all these things involve different different additional algebraic structures that exist on the Fukaya category and therefore different operadic structures that exist on its Hochschild cohomology which are respected I mean for example you know we saw that quantum cohomology is not just a Gerstenhaber algebra it's a cohomological field theory it has a whole lot of extra interesting structure and it's expected that there should be some

**[00:28:11–00:29:50]** §6 高阶结构与生成性 · 正文

algebraic structure on the Fukaya category that allows you to construct the same structure on its Hochschild cohomology so that this map respects that structure. But if it's in the literature then I'm hopelessly confused about it. There are meant to be statements like this. Finally, there also exist results along the lines of if C is a full subcategory of the Fukaya category and when we

**[00:29:50–00:30:56]** §6 高阶结构与生成性 · 正文

to find the closed open string map from quantum cohomology just to the Hochschild cohomology of this subcategory. So this might be like only looking at some finite collection of Lagrangians or something. If this is an isomorphism, then C generates the Fukaya category in an appropriate sense. Sorry for running out of space. Well, it certainly has too many. I mean, so you mean too few in this sense? Yes. But in the cases, so, I mean, like I was saying,

**[00:30:57–00:31:24]** §6 高阶结构与生成性 · 正文

One can imagine cooking up examples where this is not an isomorphism, but they're pretty strange. I mean, we don't want to rule them out from mirror symmetry consideration, but certainly we want to look at examples of mirror symmetry first where we have nice generating sets for the Fukaya category. Those are, I think, almost everything that mirror symmetry has been studied for. You expect this to be an isomorphism.


## §7 闭-开映射的定义与性质

**[00:31:25–00:33:56]** §7 闭-开映射的定义与性质 · 正文

and then, yes, definitely the Fukaya category has too many objects because, I mean, there are many, many Lagrangian submanifolds, of course. Okay, so how does one define this closed open map? So if we have some element alpha, a class in quantum cohomology, we want to define CO of alpha to be a Hochschild cochain, which means if we take in some generators of the morphism spaces in the Fukaya category, we should have a rule for spitting out their product under this Hochschild co-chain. And the rule is, using our visual notation for moduli spaces of J-holomorphic disks from last time, this is the rule. One counts J-holomorphic disks

**[00:33:56–00:34:52]** §7 闭-开映射的定义与性质 · 正文

that look exactly like the ones we used to define the structure maps in the Fukaya category, except we put an additional marked point in the interior of the disk and constrain it to lie on a cycle Poincare dual to the cohomology class alpha. So I guess I'm using closed cycles to represent my...

**[00:34:52–00:36:03]** §7 闭-开映射的定义与性质 · 正文

my cohomology classes, so really I'm acting as if the differential in quantum cohomology is zero. You're not losing much by that. So what I'm claiming is that this rule for defining C-O defines a chain map from quantum cohomology to our Hochschild cochain complex. And the proof looks like this. We look at the boundary points.

**[00:36:04–00:38:16]** §7 闭-开映射的定义与性质 · 正文

of the Gromov compactification of the one-dimensional component of this moduli space. There are two kinds of boundary points one needs to add to get a compact moduli space. These things are going to bubble off like this, and then this looks like CO of alpha, this looks like our A-infinity structure mu, So this can be written as mu, Gerstenhaber bracket, CO of alpha. And the other possibility is that P0 stays inside the same component as this interior marked point. Then this looks like CO of alpha, this looks like mu, and this gives us Gerstenhaber product of CO of alpha with mu.

**[00:38:17–00:39:33]** §7 闭-开映射的定义与性质 · 正文

So we get this plus this equals zero, or in other words, Gerstenhaber bracket of mu with CO of alpha equals zero, which of course is the same as saying the differential of CO of alpha equals zero. If instead one... if instead one had a chain complex here and when we're working with cycles then also this point could run into the boundary of our cycle and we would get DCO plus COD equals zero and when one works with symplectic cohomology for example that's more important to keep track of but this proves that this map is well defined as a map to

**[00:39:33–00:42:13]** §7 闭-开映射的定义与性质 · 正文

Hochschild cohomology and basically again by looking at some modulized spaces of holomorphic disks in a slightly more clever way one proves that it respects both the algebra and Lie algebra structures that constitute the Gerstenhaber algebra I did the case of the algebra structure in my notes, but I think in the interests of seeing explicit examples, maybe it's more fun if we skip that and see some examples. So we might have M being the cylinder, L being just a circle going once around the cylinder. In this case,


## §8 圆柱上的闭-开映射

**[00:42:25–00:43:10]** §8 圆柱上的闭-开映射 · 正文

As we've seen, the Floer cohomology of a Lagrangian with itself is isomorphic to the Morse cohomology, the Morse cochain complex of the underlying Lagrangian, which in this case has one generator theta modulo the relation theta squared, cohomology of a circle. Actually, we don't need the Novikov ring here.

**[00:43:14–00:45:07]** §8 圆柱上的闭-开映射 · 正文

because M is an exact symplectic manifold and L is an exact Lagrangian which means omega equals d theta, omega is exact and this primitive when restricted to L is also exact. So the reason we need the Novikov ring in general is to keep track of the fact that holomorphic disks might have larger and larger areas but in this exact case all holomorphic disks in a given moduli space have the same area by Stokes theorem using the exactness so it's better to write this as being defined over C rather than over the Novikov field okay so we have this underlying co-chain complex

**[00:45:07–00:45:39]** §8 圆柱上的闭-开映射 · 正文

we saw that in fact this isomorphism respects the algebra structure and in fact for the circle there's no higher A-infinity structure involved this is actually an isomorphism as A-infinity algebras just just for grading reasons there's no it's not not true for grading reasons but there but it's true that there are there is no higher A-infinity structure on the cohomology of the circle

**[00:45:40–00:46:38]** §8 圆柱上的闭-开映射 · 正文

So, it's easy to compute, well, it's standard to compute what the Hochschild cohomology of this is, we only have to deal with the algebra structure. There's a theorem called the HKR isomorphism, Hochschild-Kostant-Rosenberg. It's actually a much more general result, but one very special case of it says we have some anti-commuting variables theta i, then the algebra they generate

**[00:46:44–00:49:26]** §8 圆柱上的闭-开映射 · 正文

so this is an exterior algebra on n generators and this is isomorphic to formal power series ring in n generators commuting together with the original n anti-commuting generators and this is via a very explicit map we send a Hochschild co-chain Phi to Phi of ZZZ all the way through all Z's where Z is the sum of ZI times theta I. So is it clear what that formula means? How that gives a map from here to here? So phi might be, so the Hochschild co-chain complex consists of maps like this. This might be phi S.

**[00:49:27–00:51:21]** §8 圆柱上的闭-开映射 · 正文

takes in s elements of our underlying algebra spits out another element of the algebra so we define that this maps to this element here where you think of the z i's as just being numbers which you can commute out the front by linearity but the theta rise are really elements of this algebra that you know we have to know what phi s does to them it's some kind of symmetrization of phi s and the result will be something in here oh yes which so the z i's will come out the front by linearity and the final result of this phi will be some element of this algebra which gives us the dependence on theta i like this okay anyway we'll

**[00:51:21–00:53:44]** §8 圆柱上的闭-开映射 · 正文

We'll see an example in a little bit. So in this case, the actual cohomology of a circle is just this. Now we saw earlier that the symplectic cohomology of C star was isomorphic to the tangential cohomology of C star. which is the mirror to itself. This map sends z to the n to e to the nz and del del z maps to theta. Okay, and I'm really confident this is the right answer but yesterday when I was trying to write it out I got a bit confused so maybe I should put a bit of a warning symbol here because I couldn't work it out but I'm 95% sure this is correct.


## §9 三叶结拉格朗日量与低阶 A∞ 结构

**[00:53:46–00:54:19]** §9 三叶结拉格朗日量与低阶 A∞ 结构 · 正文

Okay, but then there's the next example we're going to do. So in this example, we saw that there was no higher A-infinity structure to deal with here. We could just compute Hochschild cohomology of the algebra. That gave us all the information we needed to deal with. Now I'm going to look at the next simplest case I know where there is a non-trivial A-infinity structure.

**[00:54:19–00:56:27]** §9 三叶结拉格朗日量与低阶 A∞ 结构 · 正文

and it's crucial that we take it into account to even for this closed open map to be well defined and that is my favorite example which is a pair of pants together with a trefoil Lagrangian so An unfortunate thing about this one is that it's immersed, which introduces some philosophical difficulties and some technical difficulties, but they're okay for this one. So what does... Sorry? I don't know. I guess so, yeah. If it's the smallest geodesic, I guess... Yes, I can't think of any other. Yeah.

**[00:56:29–00:57:11]** §9 三叶结拉格朗日量与低阶 A∞ 结构 · 正文

I'm not sure if that has any significance. So we want to know what the Floer cohomology of this Lagrangian is. Well, as usual, we have the underlying cohomology of our Lagrangian, which in this case we're going to label as having generators 1 and theta1 wedge theta2 wedge theta3.

**[00:57:11–00:57:45]** §9 三叶结拉格朗日量与低阶 A∞ 结构 · 正文

for reasons which will become apparent. However, because it's immersed, it also has self-intersection points that arise not because we perturbed it off itself by some Hamiltonian, but because they were there in the first place. And each of those gives rise to two generators of its endomorphism algebra. So we're going to call this one theta1 and theta2 wedge theta3. This one theta2.

**[00:57:46–00:59:55]** §9 三叶结拉格朗日量与低阶 A∞ 结构 · 正文

theta one wedge theta three this one theta three and theta one wedge theta two so the whole thing is isomorphic to an exterior algebra on three generators just as a vector space so far okay so maybe I can explain a little bit why there are two generators for each intersection point in case that's not clear so remember this was The way we motivate our definition of Floer cohomology of the Lagrangian with itself is Floer cohomology of the Lagrangian with a little Hamiltonian push-off of itself. So there's, in blue, phi of L. So it has these two generators, 1 and theta 1 wedge theta 2 wedge theta 3, coming from the Morse cohomology of the circle. That's these two guys.

**[00:59:55–01:01:44]** §9 三叶结拉格朗日量与低阶 A∞ 结构 · 正文

then for each of the original self-intersection points we get two intersection points of L with phi of L, which we label theta1, theta2, and theta3, as I've done there. So we have mu1, the differential, is just equal to the Morse differential, which equals zero, purely for topological reasons. It's just simply saying if you pick any two of these generators, and look for just a topological strip between them. There's just no topological possibility for a strip like that. So the only ones you get are the Morse differential which kind of corresponds to this long strip going all the way along here and ending up there or going the other direction and ending up there and those two cancel. So mu1 is zero. We also have mu2 of theta1

**[01:01:44–01:04:52]** §9 三叶结拉格朗日量与低阶 A∞ 结构 · 正文

theta2 is theta1 wedge theta2 this comes from so we have a disc like this which has input theta1 input theta2 output theta1 wedge theta2 we also have the triangle on the other side the one opposite the purple one on the back of the pair of pants That gives us the product in the opposite direction. This gives that our endomorphism algebra is an exterior algebra just on the level of mu2. So far we've only done the associative algebra part of the structure. Okay, any questions? Is it clear how this is working? I mean, they're these intersection points.

**[01:04:58–01:05:32]** §9 三叶结拉格朗日量与低阶 A∞ 结构 · 正文

but then, I mean, theta 1 wedge theta 2 is somehow the same intersection point as theta 3 but regarded as sort of going in the opposite direction. You should think about a generator of your Floer cohomology as being a constant path from L0 to L1. So in this case you have a constant path from one sheet of L to the other sheet of L.

**[01:05:33–01:06:31]** §9 三叶结拉格朗日量与低阶 A∞ 结构 · 正文

or a constant path going in the reverse direction, and they're different. And one of them is theta 1, one of them is theta 3, one of them is theta 1, which is theta 2. We also have a higher A-infinity product, which looks like this. And this one comes essentially from looking at the same triangle, but we look at it differently.


## §10 高阶积 μ3 与非紧拉格朗日量

**[01:06:31–01:08:01]** §10 高阶积 μ3 与非紧拉格朗日量 · 正文

degenerate vertex corresponding to one up here so it has inputs theta one theta two theta three and output the identity using uh i don't think so no uh oh um probably it's possible to represent it using some by taking some non-compact and but embedded lagrangians ones that might run out to infinity here, and putting them together and taking the analog of a complex, like in the same way that in the category of coherent sheaves, your objects aren't, in the derived category, your objects aren't just coherent sheaves, they're complexes.

**[01:08:02–01:09:15]** §10 高阶积 μ3 与非紧拉格朗日量 · 正文

I think you can, yes, no, I'm sure that you can, in fact you can make it out of just one, two, three, these three non-compact Lagrangians, yes, because those generate the wrapped category. The nice thing about this one is that there's a very, very finite amount of information you need to check, and just from these, counting these holomorphic triangles and this degenerate, holomorphic, forgone, you can, this actually more or less tells you about the whole structure of the wrapped Fukaya category and symplectic cohomology as well, even though we're only dealing with this compact thing. I didn't get time to tell you that there exists a version with non-compact Lagrangians. Yes. Here's an example for, so what you, the way you define

**[01:09:15–01:11:02]** §10 高阶积 μ3 与非紧拉格朗日量 · 正文

So if you have a Lagrangian like this, L is just a line going along your cylinder, you define the Hom space in this category to be generated by intersection points, I mean in fact this is true for any L0, L1, where Phi is not a small Hamiltonian perturbation. phi wraps your Lagrangian around infinitely many times at infinity. Yes, so in fact this one is isomorphic to this. No, no, the Novikov ring is only important for keeping track of areas of holomorphic disks. Okay, I erased it, but in fact still, even though you have infinitely many generators,

**[01:11:02–01:11:36]** §10 高阶积 μ3 与非紧拉格朗日量 · 正文

For each moduli space of holomorphic disks you have to look at, the area will be fixed. It will just topologically. In particular, for this non-compact Lagrangian, you get C of Z, Z inverse, where the generators correspond to Z to the N going up this way and Z to the minus N going down this way. And this is an example of mirror symmetry.

**[01:11:49–01:13:46]** §10 高阶积 μ3 与非紧拉格朗日量 · 正文

where O is the structure sheaf of C star. So it's important that these non-compact Lagrangians wrapping around infinitely many times are really the right thing to put in here. But I didn't introduce that and I'm sticking with compact Lagrangians in this example. So this mu3 defines a class in the Hochschild cohomology of this algebra which by the Hochschild-Kostant-Rosenberg isomorphism was this formal power series ring tensored with our exterior algebra and the class is by this formula for the HKR isomorphism that I wrote down for you before is


## §11 μ3 与 Hochschild 上同调计算

**[01:13:46–01:15:14]** §11 μ3 与 Hochschild 上同调计算 · 正文

This mu3 only has theta1 first, then theta2 second, then theta3 third. So it's going to pick out this one from this first term, then it's going to pick out z2 theta2 from the second term, and z3 theta3 from the third term. And we're going to get this as our class in Hochschild cohomology coming from this higher A-infinity product. And one can show using some kind of order by order deformation theory style argument that because we know what this is as an algebra and then we know this kind of lowest non-trivial A-infinity structure map you can

**[01:15:15–01:15:45]** §11 μ3 与 Hochschild 上同调计算 · 正文

You can fix the coefficients of an A-infinity quasi-isomorphism between this and any other A-infinity algebra with these properties. So it certainly doesn't determine all of the A-infinity structure maps here, but it determines them up to quasi-isomorphism, because you have a lot of flexibility to play with this A-infinity morphism.

**[01:15:45–01:17:06]** §11 μ3 与 Hochschild 上同调计算 · 正文

I mean, there's A-infinity morphism. I mean, its coefficients exactly kind of come from Hochschild cohomology. All your deformation theory is happening in there. We can also use this to compute the Hochschild cohomology of this A-infinity algebra. This was Hochschild cohomology of the underlying algebra. Now we want to get the A-infinity version. Hochschild cohomology of the A-infinity version. So, okay, let me call this...

**[01:17:06–01:18:40]** §11 μ3 与 Hochschild 上同调计算 · 正文

So we have, this is the definition of our Hochschild-Cochain complex. We define a filtration by this S, this length, how many inputs this guy has. That's the S part of the filtration. The differential can be expanded in terms of how much it lowers the length filtration.

**[01:18:44–01:20:40]** §11 μ3 与 Hochschild 上同调计算 · 正文

So the E2 page is just the Hochschild cohomology of A as an algebra, not as an A-infinity algebra, which we've computed. This is by the Hochschild-Kostant-Rosenberg isomorphism. And then the differential on the next page of the spectral sequence is going to be given by bracket with mu3, where mu3 corresponds exactly to this class.

**[01:20:40–01:21:32]** §11 μ3 与 Hochschild 上同调计算 · 正文

Gerstenhaber bracket on our Hochschild co-chain complex corresponds to the Schouten-Nijenhuis bracket that we introduced a few lectures ago. Then you can prove for grading reasons that all other differentials vanish. So the Hochschild cohomology of this A-infinity algebra

**[01:21:40–01:23:48]** §11 μ3 与 Hochschild 上同调计算 · 正文

is the Hochschild cohomology of these formal polyvector fields, formal polyvector fields with the differential being Schouten-Nijenhuis bracket with Z1, Z2, Z3. And in fact, I claimed a little, a few lectures ago, that this is actually, the symplectic cohomology is the same thing, only with polynomial rather than formal power series, which was the correct tangential cohomology to associate to the Landau-Ginzburg model, which is mirror to this, mirror to the pair of pants. So if you didn't put this bracket with Z1, Z2, Z3, you know, that...

**[01:23:48–01:24:18]** §11 μ3 与 Hochschild 上同调计算 · 正文

I mean clearly this would be a completely different chain complex and if you if you put the bracket then there's a very natural one-to-one correspondence between generators of this and generators of the symplectic cohomology of the pair of pants if you don't put the bracket there there isn't such a relationship so having this bracket is you know crucial to getting the right answer and it really comes from this

**[01:24:18–01:24:39]** §11 μ3 与 Hochschild 上同调计算 · 正文

this higher A-infinity product, this Mu3. It's almost five, so it should probably stop there.
