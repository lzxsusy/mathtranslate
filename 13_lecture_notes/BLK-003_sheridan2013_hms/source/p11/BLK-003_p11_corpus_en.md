# Nick Sheridan, IAS 2013, Lectures on Homological Mirror Symmetry · 第 11 讲（11/11）— 英文转写

全讲时长 01:32:27（5547 s）；本文件覆盖 00:00:18–01:32:20。
英文为 faster-whisper large-v3 转写 + `BLK-003_p11_fixes.tsv` 纠错后的结果，
口语未做书面化改写。本课程为黑板讲座，无讲义页，故源码 `page`/`anchor` 留空，
`section` 指向 `notes_map.md` 的课程大纲；逐块元数据见 `alignment.jsonl`。


## §1 回顾：闭弦与开弦不变量

**[00:00:18–00:02:22]** §1 回顾：闭弦与开弦不变量 · 引子

okay so finally at homological mirror symmetry so recall we had we had some closed string invariants which were Gerstenhaber or BV algebras which were quantum cohomology and symplectic cohomology where this the difference was this one counted spheres like that and this one counted surfaces like that and we had an extra line in here open string invariants which was an A-infinity category and that here was the Fukaya category of M which counts disks with boundary punctures or if you want to make it look more like this it counts surfaces like this so

**[00:02:22–00:03:11]** §1 回顾：闭弦与开弦不变量 · 引子

These are the closed strings, these loops, and these are the open strings, these kind of chords. That's where the name comes from. And we had the B model was the tangential cohomology, sheaf cohomology of the sheaf of multivectors or polyvectors. Or if we had a Landau-Ginzburg model, a variety is equipped with a potential, then it was this.


## §2 今日主题：凝聚层的导出范畴

**[00:03:17–00:04:53]** §2 今日主题：凝聚层的导出范畴 · 正文

but the there was a differential on this complex of sheaves which was bracket with the potential w and now what we're going to talk about today is what goes down here which was which is the bounded derived category of coherent sheaves and also the category of singularities which is defined by Orlov it's an analog of this category of coherent sheaves where you have this potential on your variety. And the relationship between these was that there was this map, a closed open string map, going from quantum cohomology to the Hochschild cohomology of the Fukaya category. Or, in contexts where the symplectic cohomology is the appropriate closed string invariant, then it's a map from symplectic cohomology to Hochschild cohomology of the Fukaya category.

**[00:04:54–00:07:01]** §2 今日主题：凝聚层的导出范畴 · 正文

and we expect these guys to be isomorphisms of Gerstenhaber or BV algebras or whatever the correct algebraic structure is on these closed string guys and analogously over here there is going to be a map from our closed string sector, our tangential cohomology, to the Hochschild cohomology of our open string A-infinity category. And the reason I've written tildes here, I'll explain today that the point is that this notation is usually referred to a category, but for this to work we really need to look at some enhancement to a DG category, which is a special example of an A-infinity category. So the Fukaya category was an A-infinity category, so if we write hom spaces,

**[00:07:02–00:10:04]** §2 今日主题：凝聚层的导出范畴 · 正文

as F of L0, L1, as the hom space from L0 to L1 in this category. There are structure maps, mu S, looking like that, satisfying the A infinity relations. In the end, we're, well, maybe I can just, how far ahead? No, no. So homological mirror symmetry says if M and M check mirror varieties or varieties with potential or whatever the case may be, homological mirror symmetry is going to say that if we have varieties which are mirror to each other, then there are quasi-equivalences of A infinity categories


## §3 同调镜像对称的陈述与闭弦推论

**[00:10:04–00:11:24]** §3 同调镜像对称的陈述与闭弦推论 · 定理

between some derived version of the Fukaya category and the bounded derived category of coherent sheaves and vice versa the other way around. And one of the things you would like to say but is maybe not completely understood. in the literature at the moment, is how you go from this statement to say, well, these categories are equivalent, therefore their Hochschild cohomologies are isomorphic, and therefore these closed string invariants are isomorphic. Did that make sense, or did I say it too quickly? Maybe I can say intended corollary. HMS says there are lots of examples of varieties M and M check.

**[00:11:25–00:12:31]** §3 同调镜像对称的陈述与闭弦推论 · 定理

for which this is true. That's correct, yes. Yes, so mirror symmetry is about saying there are pairs of varieties where all the symplectic invariants on one side are equivalent to all of the algebraic geometry invariants on the other side, and vice versa. That, I mean that this is not hoped for, yes, hoped for corollary.

**[00:12:43–00:14:01]** §3 同调镜像对称的陈述与闭弦推论 · 定理

is closed string mirror symmetry. So if these categories are equivalent, well, quasi-infinity, quasi-equivalent, then you get equivalences of their Hochschild cohomologies. Well, I mean, this is a corollary, but, you know, and now you have an isomorphism between quantum cohomology in this guy and tangential cohomology in this guy.

**[00:14:03–00:15:09]** §3 同调镜像对称的陈述与闭弦推论 · 定理

where this comes from HKR, this one comes from the closed open string map, and the other way round too. What I say is intended or is only partial is, for example, checking that this guy is an isomorphism and checking exactly how much structure this isomorphism preserves so that we can extract all of the invariants such as curve counts that we want to out of this statement because it's certainly not automatic that if this quantum cohomology is abstractly isomorphic to a tangential cohomology as Gerstenhaber algebras that you can extract from that all of the Gromov-Witten invariants that you would like to extract from mirror symmetry. Yes, that's right.

**[00:15:09–00:16:02]** §3 同调镜像对称的陈述与闭弦推论 · 定理

The hope is that once you've proven this thing for the categories, that everything else will follow by a general machinery. I mean, yeah, one needs, it's a little bit more than an equivalence of A-infinity categories, but A-infinity categories with a little bit of, a little bit more structure and so on, but that's the idea, that one reconstructs these Gromov-Witten invariants and things. Okay, okay, so...


## §4 B 模型开弦范畴与 DG 增强

**[00:16:03–00:18:14]** §4 B 模型开弦范畴与 DG 增强 · 定义

examples of A-infinity relations included mu1 is a differential on each morphism space mu2 satisfied the Leibniz rule with respect to this differential the next one said mu2 was associative on the level of cohomology and so on so this allowed us to define the cohomology of this category which is an actual category, nothing A-infinity about it. Okay, sorry, this is called the Donaldson-Fukaya category. So the open string B model has objects, coherent sheaves on M, or maybe I should say bounded complexes of coherent sheaves, which...

**[00:18:15–00:20:24]** §4 B 模型开弦范畴与 DG 增强 · 定义

for example you can think of as holomorphic vector bundles on complex sub-manifolds of M morphisms are the ext groups between two coherent sheaves these are some graded morphism spaces and composition is composition of exts which to fit with the notation I was using for the Fukaya category, we'll write like this. Okay, so this category is called db co of m. Well, if you only take the subcategory of degree zero x, i.e. Homs, then it's the bounded derived category of the abelian category.

**[00:20:26–00:21:48]** §4 B 模型开弦范畴与 DG 增强 · 定义

of coherent sheaves on M. This is the analog of the cohomology category of the Fukaya category, this Donaldson-Foucault category. The analog of the Fukaya category itself, which is an A-infinity category, is some enhancement of this bounded derived category of coherent sheaves, which we'll write with a tilde to remember that it's not just the same as DBCo.

**[00:21:48–00:24:30]** §4 B 模型开弦范畴与 DG 增强 · 定义

has more structure to it. The objects are the same, but the morphisms now are going to be the complex underlying your calculation of your Ext groups. For example, you could fix injective resolutions for each object in your category and then define your hom space to be just ordinary hom of complexes between these resolutions. Then we have A-infinity maps, mu1 is the map from a hom space to itself, that's the differential which you would use to compute

**[00:24:37–00:27:04]** §4 B 模型开弦范畴与 DG 增强 · 定义

ext. For example, if you have two complexes of injective sheaves, then hom between them has a natural differential on it, and that's exactly the one we take. And then we have a composition map, mu2, defined at the chain level, and then all the higher ones are zero. Okay? So, is this visible? This is a special kind of A-infinity category called a DG or differential graded category. So there's this slightly funny looking asymmetry between the A model and B model that the A model has all these A-infinity maps whereas on the B model you certainly can have differentials and you can have composition maps when you're computing x's between coherent sheaves but

**[00:27:04–00:28:08]** §4 B 模型开弦范畴与 DG 增强 · 定义

There's just mu greater than or equal to 3 doesn't fit into the story. Nevertheless, we're going to regard this as an A-infinity category. So it's compatible with what we're doing on the A-model side. And I should say that there are general theorems by Lunts and Orlov that basically say that this sort of There are many ways of choosing a DG category underlying your bounded derived category of coherent sheaves. But as long as the cohomological category you get is the bounded derived category of coherent sheaves, basically these choices are all...


## §5 DG 模型的唯一性与扭复形

**[00:28:08–00:28:40]** §5 DG 模型的唯一性与扭复形 · 正文

quasi-equivalent, A-infinity, well, DG, quasi-equivalent. Yes. But you could also, for example, choose to use a Čech model for your Ext groups and just have the Čech differential and the shuffle product between co-chain level Čech complexes computing Ext groups.

**[00:28:42–00:29:32]** §5 DG 模型的唯一性与扭复形 · 正文

I would, yes, yes, in the complex analytic case, I think that, I mean, anything that computes the right category should be quasi-equivalent, no matter how you come up with it. So, yeah, I think there should be no problem setting up a DG version of all your Ext groups and composition maps. Okay, so now this is...

**[00:29:32–00:30:00]** §5 DG 模型的唯一性与扭复形 · 正文

where I would have said this thing that the statement of homological mirror symmetry then if M and M check are mirror varieties is that some kind of derived version of the Fukaya category is A infinity quasi-equivalent to the A infinity category of bounded derived category of coherent.

**[00:30:00–00:31:46]** §5 DG 模型的唯一性与扭复形 · 正文

sheaves on M check, where this one turns out to be, to have all the mu greater than or equal to three equal to zero, but that doesn't play any role in the statement. We just act as if they could be there. So maybe I should say there's a general procedure called taking twisted complexes. There's a general procedure called taking twisted complexes, forming the derived category of an A infinity category.

**[00:31:46–00:33:10]** §5 DG 模型的唯一性与扭复形 · 正文

So that's what we've done here. I defined the Fukaya category, but to have a hope of homological mirror symmetry being true, you need to take some derived version of it. But there's a very sensible way of doing that. That's called taking twisted complexes. And if you take the cohomological category of this A-infinity derived version, This has a natural triangulated structure. So if you've heard of this problem of cones being non-functorial in triangulated categories, these A-infinity categories, or, I mean, many people also just stay to the world of DG categories, these are a way of fixing that problem, basically. So, for example,

**[00:33:10–00:33:43]** §5 DG 模型的唯一性与扭复形 · 正文

An efficient way of computing the Fukaya category is finding some subcategory so that when you take the derived category of that subcategory you get everything so it somehow generates and this is not something you can do it's not you don't have enough sort of information in some small subcategory to do this if you're only working with ordinary abelian and triangulated categories and so on so this A infinity

**[00:33:43–00:34:28]** §5 DG 模型的唯一性与扭复形 · 正文

formalism actually makes things a lot nicer. I haven't talked about that at all. This is, yeah, I mean, so it looks like a sort of vacuous statement because it says, you know, the hypothesis is that, you know, sometimes this is true and of course, you know, sometimes might include never.

**[00:34:28–00:37:40]** §5 DG 模型的唯一性与扭复形 · 正文

it's really saying there are lots of interesting examples of this and there are some procedures for constructing manifolds that ought to be mirror to each other which have dual Lagrangian torus fibrations but I'm not going to get to talk about that so we saw this closed open map from quantum cohomology of M to Hochschild cohomology of the Fukaya category. This was how we related the open and closed string invariants there. The analog of this in the B model is the Hochschild-Kostant-Rosenberg isomorphism, shortened to HKR. So where does that come from? So there's a DG category, a DG functor from


## §6 HKR 同构与切向上同调

**[00:37:40–00:41:27]** §6 HKR 同构与切向上同调 · 定理

the DG category of coherent sheaves on X cross Y to the DG category of DG functors between DBCo of X and DBCo of Y via viewing this, viewing an element in here as a Fourier Mukai kernel. All of these need to be the appropriate well, DG version, you always need to stay in the world of complexes and on the co-chain level and the structure sheaf of the diagonal corresponds to the identity functor under this correspondence. Now, the Hochschild cohomology of our DG category is the endomorphism algebra

**[00:41:27–00:42:12]** §6 HKR 同构与切向上同调 · 定理

in the category of DG functors from DB co of X to DB co of X of the identity functor to itself. This, yeah, I mean, I guess, I guess I have to basically say this is more or less by sort of by unwinding the definitions. And I mean, I gave you an explicit co-chain level.

**[00:42:12–00:43:23]** §6 HKR 同构与切向上同调 · 定理

model for this Hochschild cohomology, but that can be sort of tautologously related to endomorphisms of the diagonal bimodule of this category, and that basically turns automatically into this thing. The actual theorem we need is a theorem of Toën, which says that this DG functor here under mild conditions on X and Y is actually a quasi-equivalence, which means that endomorphisms of the identity in this category are isomorphic to endomorphisms of the structure sheaf of the diagonal, which corresponds to the identity in this category here, which, okay, I feel like a bit of a fraud because I'm just...

**[00:43:24–00:45:33]** §6 HKR 同构与切向上同调 · 定理

copying this from from a paper but this turns into and now this is the this is essentially the Hochschild-Kostant-Rosenberg isomorphism that this sheaf is isomorphic to this complex of sheaves with trivial differential just the algebraic differential forms of degree i in cohomological degree I, with no differential between them. This is what, essentially what Hochschild-Kostant-Rosenberg proved in the affine case, and then I think it's due to Iacotelli that this is also true in the non, it can be sheafified, and it's also true in the non-affine case. So, that means that it's equivalent to cohomology of

**[00:45:34–00:46:11]** §6 HKR 同构与切向上同调 · 定理

polyvector fields, since this is just taking the dual of these sheaves here, which is exactly what we defined our tangential cohomology to be. So from general results, this Hochschild cohomology of our category is isomorphic to tangential cohomology of the underlying variety. So that's the analog of this closed-open string map that we had on the A model. Okay, so...

**[00:46:14–00:46:58]** §6 HKR 同构与切向上同调 · 定理

Now that we've kind of seen a very, I don't know, sort of high-level picture of what homological mirror symmetry is and how it's meant to imply closed-string mirror symmetry, I want to spend the rest of the time doing a bunch of examples. Yes, it's, I mean, this theorem of Toën that this functor is actually an equivalence requires...


## §7 例：C* 的镜像对称

**[00:46:58–00:48:30]** §7 例：C* 的镜像对称 · 例

quasi-projective, non-singular, I think. But, you know, okay, here I also feel like a fraud. I don't know the theorem very well. So, one of our simplest examples of homological mirror symmetry was, or of mirror symmetry was that C star is mirror to itself. So, we can take this Lagrangian inside C star, just the circle,

**[00:48:40–00:50:31]** §7 例：C* 的镜像对称 · 例

its Floer cohomology is just isomorphic to polynomials in one anti-commuting variable theta and in fact one of the things that makes this a particularly simple example is that there's no higher A-infinity structure in this case. On this side we have C-star which we'll draw like that and the mirror to L here is the structure sheaf of a point, OP, or skyscraper sheaf at a point. So this is an affine scheme, so x's of sheaves are just x's of modules over the, you know, the thing it's spec of, the coordinate ring. And the module corresponding to the skyscraper sheaf at a point is S mod Z minus P, where P is the...

**[00:50:31–00:52:10]** §7 例：C* 的镜像对称 · 例

the point so we can take a projective resolution of this guy and then we get something with two one-dimensional summands and no differential between them this one in degree zero this one in degree one and you can check well it's and it's obvious I mean this is so you're always going to have that in the endomorphism algebra of a sheaf with itself you're going to have an identity element which is going to multiply to everything you know like an identity and then the non-identity one is in degree one so when you multiply that with itself it would live in degree two but there's no degree two so theta squared must be zero

**[00:52:12–00:53:10]** §7 例：C* 的镜像对称 · 例

and again there's no higher A-infinity structure hiding in there. Okay, here's another example. So it's using something I haven't said very formally, well, haven't said at all, but when you have a non-compact Lagrangian, one way of taking its Floer cohomology is to apply some Hamiltonian flow that wraps it infinitely many times around and then intersects it.

**[00:53:11–00:56:07]** §7 例：C* 的镜像对称 · 例

So this is called wrapped Floer cohomology and is the right thing to do in this case. And it turns out that this endomorphism algebra of this Lagrangian is isomorphic to C of Z, Z inverse, as an algebra. So this would be like 1, this would be Z, this would be Z inverse, and so on. And this corresponds on this side to the structure sheaf O, self-exts are just S itself, which is C of Z, Z inverse. So again, they match up. And again, there's no higher A infinity structure. So there is more to check than what I've just said. Maybe I should have made this one L prime. So, I mean, I'm not claiming to have given a complete proof that these categories are...

**[00:56:07–00:57:42]** §7 例：C* 的镜像对称 · 例

infinity quasi-equivalent, but in this case, this is a theorem. And this Lagrangian L I drew here maps to the coherent sheaf OP under the quasi-equivalence, and L prime maps to the structure sheaf O. No, I'm saying that there's a model for the I mean, these categories have a lot more objects in them. I'm just giving you an example of how some small parts of the categories match up. Okay, so one of the first, well, in Kontsevich's original talk or article where he outlined homological mirror symmetry, he already suggested looking at the case of the elliptic curve.


## §8 例：椭圆曲线与 Novikov 域

**[00:57:42–00:59:16]** §8 例：椭圆曲线与 Novikov 域 · 例

and indeed things work out really nicely there so and and this was worked out in in a lot of detail in the paper in a paper by Polishchuk and Zaslow so in this case we want to take our symplectic manifold to be just a torus of area one and we want to take our dual manifold to be this family of elliptic curves. So I know this looks a little strange but in fact what this really looks like is that we should be doing rigid analytic geometry and indeed that seems to be sort of the somehow the correct framework for doing mirror symmetry because this doesn't look sort of like a standard way of describing an algebraic variety.

**[00:59:17–00:59:31]** §8 例：椭圆曲线与 Novikov 域 · 例

but it's the right one for mirror symmetry but maybe I could just explain that the reason we want to have a family of varieties here is that we want this

**[01:00:00–01:01:47]** §8 例：椭圆曲线与 Novikov 域 · 例

We want to think of this as a variety defined over the Novikov field lambda, which was formal sums of real powers of a single variable R. So you want to think of this family of varieties as being defined over this Novikov field. Well, really it's most naturally defined over formal power series, and then you want to tensor it, I mean, to a base change to this Novikov field. And the reason we want this mirror variety to be defined over this Novikov field is because on the Fukaya category side, we've seen that it's very difficult to

**[01:01:47–01:02:16]** §8 例：椭圆曲线与 Novikov 域 · 例

to avoid defining the Fukaya category over the Novikov field. So this is some lambda linear category. So if over here our variety M-check were just some complex variety, then its category of coherent sheaves would be some complex linear category. It wouldn't be the same kind of thing. We wouldn't be able to compare it. So it makes sense that it's defined over lambda, and indeed...

**[01:02:17–01:03:24]** §8 例：椭圆曲线与 Novikov 域 · 例

mirror symmetry is really about families of varieties when we're in the closed case like this no it should be about more parameters you should be able to so on this side you should be able to think about a you know a family of symplectic forms you know if H2 of your of your manifold has some, you know, is 10-dimensional, then the moduli space of symplectic structures is 10-dimensional, and the Fukaya category should somehow live over that moduli space of symplectic structures. And then on this side, you should take some sort of the, it's not the universal family, but

**[01:03:24–01:04:04]** §8 例：椭圆曲线与 Novikov 域 · 例

a family of complex manifolds over the moduli space of complex structures on your manifold. A family of coherent sheaves defined over the space of complex structures on your manifold. The reason we only defined it over lambda with a single variable is for technical reasons that defining the Fukaya category with more parameters like that gets technically complicated.

**[01:04:04–01:04:39]** §8 例：椭圆曲线与 Novikov 域 · 例

No, I did it because it's a technical complexity that I'm not sure what exactly the correct way to work around it is. I mean, one can do versions of the Fukaya category with more parameters, but they're conceptually a little bit different from just a family defined over the moduli space of complex structures.


## §9 椭圆曲线上的对象与 μ2 计算

**[01:04:39–01:06:42]** §9 椭圆曲线上的对象与 μ2 计算 · 正文

So I've left that stuff out. Okay, so now on our elliptic curve, we're going to have L0, L1, and LP, where P equals A plus IB, and A is... or maybe I should say P equals E to the A plus IB is our complex number sort of parameterizing this choice of this Lagrangian here. So A is this distance of LP from the origin in this direction and E to the IB gives us a local system, a U1 local system.

**[01:07:01–01:07:33]** §9 椭圆曲线上的对象与 μ2 计算 · 正文

with monodromy E to the IB. So I mentioned this only very briefly in a previous lecture that you can enhance objects in your Fukaya category by putting local systems on them and then every time you count disks with boundary on that you weight the count of disks by the monodromy of the local system around the boundary. So here L0 and L1 just have trivial local systems.

**[01:07:33–01:09:52]** §9 椭圆曲线上的对象与 μ2 计算 · 正文

but for every disc we count it will be weighted by the monodromy of this local system with monodromy e to the ib along the part of the boundary the disc passes along. So we have a generator E0 for Floer cohomology of L0 with Lp and we have a generator S for Floer cohomology of L0 with L1 and a generator I'll call EP for... Wait, have I got this the right way around? Yes. And we're going to be interested in calculating the coefficient of E0 in mu2 of S with EP. Okay, and what's the mirror to all this? We have this family of elliptic curves. We're going to take...

**[01:09:52–01:10:43]** §9 椭圆曲线上的对象与 μ2 计算 · 正文

three coherent sheaves that are going to be mirror to these three Lagrangians L0, L1, and LP. So mirror to L0 is the structure sheaf O, mirror to L1 is a line bundle L, which has first Chern class equal to 1, and mirror to LP is the skyscraper sheaf at

**[01:10:49–01:13:54]** §9 椭圆曲线上的对象与 μ2 计算 · 正文

R to the A, I'll call this Q, R to the A, E to the IB in this elliptic curve M check sub R and mirror to this composition mu2 of S with EP so is the composition of some section S of the line bundle L with evaluation at Q of in some chosen trivialization of L at the point P. And the composition of these guys is the value of the section at Q in whatever local trivialization you've chosen. So to work out all of the holomorphic triangles which will contribute to this product mu2, the best thing to do is to draw the universal cover of our elliptic curve.

**[01:13:55–01:16:42]** §9 椭圆曲线上的对象与 μ2 计算 · 正文

So we can see all the immersed triangles. So here's S, and here are our copies of E0. Here are our copies of EP. So you can see you're going to get an integer's worth of holomorphic triangles contributing to this A-infinity product, mu2 of S with EP. So here we get an A-infinity product with S, then EP, giving some contribution to E0. Here we get one giving a contribution with S, then EP, then E0, and so on, bigger and bigger, which tells us that mu2 of S with EP is the sum of all integers of R to the symplectic area of the triangle UK times monodromy

**[01:16:44–01:17:15]** §9 椭圆曲线上的对象与 μ2 计算 · 正文

of this local system, which has monodromy E to the IB around the whole thing, but we'll only be looking at the monodromy around one part of the boundary, times E0. So this bit I haven't said before, but I'll just write down the term that goes in there, but this one we're familiar with, that you have to weight all your counts of holomorphic disks by R to the symplectic area.

**[01:17:24–01:17:58]** §9 椭圆曲线上的对象与 μ2 计算 · 正文

So what is the symplectic area of this guy? Well, the side length of this triangle is always going to be a plus k, so its area is going to be half a plus k squared. The monodromy, well, the monodromy going around length 1 is e to the i b, so the monodromy going around a side length of length...

**[01:17:58–01:19:29]** §9 椭圆曲线上的对象与 μ2 计算 · 正文

a plus k is e to the i a plus k b this all times e naught so we can take some of the constants out the front so we see this uh this q appearing again r to the a e to the i b and this f of q is now a recognizable function


## §10 theta 函数与线丛截面

**[01:20:07–01:22:19]** §10 theta 函数与线丛截面 · 正文

so it's the sum of r to the half k squared q to the k and we note that f of r times q is equal to which is equal to so f of r times q is r to the minus a half q to the minus one times f of q so this is the the kind of functional equation that theta functions which are sections of line bundles on elliptic curves satisfy So we set L, the mirror to L1, to be the line bundle whose total space is this, where the monodromy of this line bundle is acting on this C factor under this multiplication by R, which is one of the directions

**[01:22:19–01:23:17]** §10 theta 函数与线丛截面 · 正文

We can go, you know, one of the generators of first homology of the elliptic curve is r to the minus a half, z to the minus one. That gives the monodromy of this line bundle. And it's well known that, I mean, you can always make the monodromy in the other direction trivial, which is why I've written it in this way. So in particular, sections of this line bundle, written in a local trivialization,

**[01:23:23–01:24:29]** §10 theta 函数与线丛截面 · 正文

have the form S of Z, some infinite sum of powers of Z satisfying some periodicity property, but not just periodicity, periodicity twisted by the monodromy of the line bundle. So we get exactly this functional equation that we saw was satisfied on the mirror side.

**[01:24:31–01:27:44]** §10 theta 函数与线丛截面 · 正文

and in particular this this this functional equation gives gives a recursion for the a k in terms of a k minus one so there's exactly one section there's exactly one function like this up to scaling so the the space no that's yeah okay that's true yeah so so there's there's The space of sections of this line bundle, well, there's no higher x's because it's ample, so x is just the same as sections of the line bundle L, and the space of sections is one-dimensional, just like the space of Homs in the Fukaya category between L0 and L1 is one-dimensional, given by this intersection point. So more generally, if you have a Lagrangian of slope K,

**[01:27:50–01:29:41]** §10 theta 函数与线丛截面 · 正文

Here's one of slope 3. So L0 is up here. Well, not C. Then you have a three-dimensional space of Homs between L0 and L3 in the Fukaya category. And similarly, yes, K is an integer here. But the space of Homs... So the space of Homs, or of X... is, again, just the space of sections. There are no higher x's because this line bundle is ample. So it's the space of functions S of z, sum of a k z to the k, where S of r dot z equals r to the minus k onto z to the minus k S of z. So now you're going to get a recursion for the coefficients a, oh, sorry, I've used k twice.

**[01:29:41–01:30:38]** §10 theta 函数与线丛截面 · 正文

Let me use J. Oh, okay. Actually, maybe it's more efficient the other way. Alright, so now you get, from this functional equation, you'll get a recursion for AJ in terms of AJ minus K. So as soon as you specify the first K coefficients, everything else is determined uniquely. So this is a K-dimensional space of sections, just like this.

**[01:30:38–01:32:12]** §10 theta 函数与线丛截面 · 正文

this space is k-dimensional, there are k intersection points of your Lagrangians and again these sections are called theta functions and are well known in algebraic geometry and now you can start asking what happens when you multiply these theta functions together so for example if you have, so you might take some theta function in here and want to multiply it with a theta function in here to get a theta function in this space and there are all sorts of classical formulae for how to do this and of course in the symplectic geometry world this corresponds to taking some intersection between these Lagrangians and counting triangles weighted by their areas and you can check that everything matches up so there's something kind of non-trivial that actually matches up on the two sides.


## §11 结束语

**[01:32:12–01:32:20]** §11 结束语 · 题外

What's all these identities for multiplying theta functions? Okay, I guess it's five, so I'll stop there.
