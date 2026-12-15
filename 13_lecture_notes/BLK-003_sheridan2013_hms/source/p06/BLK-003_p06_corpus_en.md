# Nick Sheridan, IAS 2013, Lectures on Homological Mirror Symmetry · 第 6 讲（6/11）— 英文转写

全讲时长 01:27:23（5243 s）；本文件覆盖 00:00:16–01:27:18。
英文为 faster-whisper large-v3 转写 + `BLK-003_p06_fixes.tsv` 纠错后的结果，
口语未做书面化改写。本课程为黑板讲座，无讲义页，故源码 `page`/`anchor` 留空，
`section` 指向 `notes_map.md` 的课程大纲；逐块元数据见 `alignment.jsonl`。


## §1 闭弦B模型与超上同调

**[00:00:16–00:00:52]** §1 闭弦B模型与超上同调 · 正文

All right, so get started. So I thought since I didn't give a completely precise definition of the Gerstenhaber algebra last time, and since we saw that the signs are actually important when we're defining the closed string B model, I've just written it up there with all correct signs. So last time we saw...

**[00:00:58–00:01:53]** §1 闭弦B模型与超上同调 · 正文

Gromov-Witten invariants make cohomology of a symplectic manifold M into a Gerstenhaber algebra over this Novikov ring that we required because of the non-compactness of our moduli spaces of J-holomorphic curves. But these guys had trivial Lie bracket, so they're just the same as graded commutative associative algebras.

**[00:01:53–00:02:48]** §1 闭弦B模型与超上同调 · 正文

So in fact all this structure is, you know, is not same. So this was the symplectic side of things. If M on the algebraic geometry side, if M is a complex manifold or a non-singular variety over some algebraically closed field K, then we defined the tangential cohomology of M.

**[00:02:51–00:03:52]** §1 闭弦B模型与超上同调 · 正文

is the cohomology of the exterior algebra on the holomorphic tangent bundle of M, and this was a Z-graded Gerstenhaber algebra, where the product was exterior product on this exterior algebra on tangent vectors, and this bracket was the Schouten-Nijenhuis. Okay, now we also had another kind of B model.

**[00:03:52–00:04:47]** §1 闭弦B模型与超上同调 · 正文

closed string B model, a Landau-Ginzburg model, which means M is, as before, either a complex manifold or a non-singular variety, but equipped with a regular function W, so either a regular function on our non-singular variety or a holomorphic function to C on a complex manifold.

**[00:04:53–00:06:57]** §1 闭弦B模型与超上同调 · 正文

then this exterior algebra on the holomorphic tangent vectors equipped with the differential bracket with W is a complex of sheaves, complex of vector bundles and this is a correction because I said the wrong thing last time which Chris Brav pointed out we define the tangential cohomology, closed string B model of this guy, to be the hyper-cohomology of this complex of sheaves, or the right derived global section functor applied to this complex. So what I said last time was that this was cohomology of, cohomology of these exterior algebra on tangent, holomorphic tangent bundle,

**[00:06:57–00:08:44]** §1 闭弦B模型与超上同调 · 正文

together with this differential and then you take cohomology so that is a page in a spectral sequence computing this guy but not the actual, not the correct thing. Okay, so for example how one might write down a complex computing this hyper-cohomology M as a non-singular variety over C we could analytically define this to be a complex of zero-q forms, smooth zero-q forms with values in holomorphic polyvector fields with the differential del bar plus bracket with w and in fact this bracket with w turns out to be the same thing as contraction with dw just from the definition of the Schouten-Nijenhuis bracket

**[00:08:57–00:09:36]** §1 闭弦B模型与超上同调 · 正文

So the correct way to regard this, or the way I want to regard this, is as a Z mod 2 graded Gerstenhaber algebra. Because bracket with W actually decreases the natural grading on our exterior algebra, so somehow it's going opposite to what you would usually expect to be the way the differential would go on a complex of sheaves.

**[00:09:36–00:10:29]** §1 闭弦B模型与超上同调 · 正文

but we want to take the grading to be the sum of these two gradings so we want to regard it as Z mod 2 graded so another important case which will cover many cases that we'll do today W has isolated critical points then the singular set of W is zero dimensional

**[00:10:37–00:12:38]** §1 闭弦B模型与超上同调 · 正文

then this complex of sheaves looks like this and we have a quasi-isomorphism between this complex which locally just looks like a Koszul complex for the derivatives, partial derivatives of W and since W has isolated critical points that means all the higher cohomology sheaves in this complex vanish except for the one here and here you just get O mod the image of DW which is this sheaf I of ideals so this gives a quasi-isomorphism and that means you just get global sections of O mod I which is the coordinate ring of the singular set of W which is direct sum over all points

**[00:12:47–00:13:25]** §1 闭弦B模型与超上同调 · 正文

of the local rings, the coordinate rings of the singular points of W. So a sheaf of ideals defines a subscheme. That subscheme is exactly, by definition, the singular set of W, and our closed string B model is the direct sum over all singular points of the coordinate ring of that singularity there.

**[00:13:26–00:15:12]** §1 闭弦B模型与超上同调 · 正文

that zero-dimensional scheme. Another example which will come up at some stage in future, not necessarily in this talk, but I'll just record it. If we just have an affine scheme, so some smooth sub-variety of some affine space, C to the N, then these sheaves don't have any higher cohomology on, because it's an affine affine space. So you just get basically what I said yesterday was the general definition, which was incorrect. Sorry, not yesterday, last time. Global tangent vectors, derivations, k-derivations of R, contraction with DW. So this is just a complex of R modules now. So this is something we can really...


## §2 Kodaira-Spencer 类

**[00:15:12–00:15:44]** §2 Kodaira-Spencer 类 · 正文

There's no sheaf cohomology involved here. So now I want to give some examples of these kinds of things and where we see mirror symmetry coming up and giving us interesting equivalences between Gerstenhaber algebras or, as it will turn out, just graded commutative associative algebras because so far we don't know anything with a non-trivial Lie bracket.

**[00:15:45–00:17:38]** §2 Kodaira-Spencer 类 · 正文

but to see something non-trivial I need to tell you a little bit about Kodaira-Spencer classes so these arise when rather than having a single variety or single Landau-Ginzburg model we have a family of such so if we have some family of smooth complex varieties so I'm going to work analytically here although later we will actually explicitly use the algebraic version of this but I'm going to explain them in analytic terms so this is just a complex manifold together with a holomorphic map down to another complex manifold all of whose fibers fit together into a family of smooth complex manifolds or varieties and for each point in the base

**[00:17:38–00:18:27]** §2 Kodaira-Spencer 类 · 正文

Sorry, for each point in the base, let's call MB to be the fiber over that point. And there's a map, the Kodaira-Spencer map, from the tangent space to be at that point, mapping into the first sheaf cohomology, the holomorphic tangent vectors, to the fiber MB over that point, which sits inside our...

**[00:18:30–00:20:24]** §2 Kodaira-Spencer 类 · 正文

tangential cohomology of the fiber. So to define this, take V in the tangent space of the base, lift it upstairs to some V tilde, which is in, I'm going to phrase it like this, A00 of Tm, which is just the same thing as smooth sections of the holomorphic tangent bundle, and we take del bar of this lift, that's a zero-one form with values in tm, it's in the image of a zero-one of tm b, essentially because del bar v equals zero, and then you define the Kodaira-Spencer map of v to be the pre-image of del bar v tilde.

**[00:20:29–00:22:59]** §2 Kodaira-Spencer 类 · 正文

This defines a class in the Dolbeault cohomology of the holomorphic tangent bundle, which, of course, is identified with the usual cohomology of that holomorphic tangent bundle. And, in fact, because it's 0, 1, in fact, lies in H1 of Tn. So another way of saying this is we have a short exact sequence of holomorphic vector bundles and the Kodaira-Spencer class from H0 of TB to H1 of TMB is a connecting homomorphism in the corresponding long exact sequence in sheaf cohomology.

**[00:23:00–00:23:42]** §2 Kodaira-Spencer 类 · 正文

Okay, so that's what a Kodaira-Spencer class is just for a, in a family of varieties. If we have a family of Landau-Ginzburg models, that means we have a family of varieties as before, together with a holomorphic function on the total space, whose restriction to each fiber gives the Landau-Ginzburg model in that family, of that fiber.

**[00:23:49–00:25:51]** §2 Kodaira-Spencer 类 · 正文

and I'm going to insert affine because that's the only case I found in the literature although there's an obvious guess for what the Kodaira-Spencer class should be if it's not affine. So in this case we again choose a lift v tilde of v so there's not a very unified presentation here rather than choosing a smooth lift we're actually choosing locally a holomorphic lift of v and then evaluating it on the superpotential W that defines some function which includes inside the tangential cohomology of that fiber MB with the restricted superpotential W. And you can show this as independent of the choice of lift V tilde. Okay, so now let's write some examples of mirror closed string guys.


## §3 镜像对称猜想

**[00:26:09–00:27:41]** §3 镜像对称猜想 · 正文

So first I want to say our A and B models will be defined over lambda naught in general, but it's easier to prove their equivalent, indeed to define them properly, if we work over lambda naught with an inverse to the generator T adjoined. So to write this out...

**[00:27:59–00:28:45]** §3 镜像对称猜想 · 正文

lambda naught was the same definition, something like formal power series except with real powers, and these lambda j were restricted to be non-negative. Now we invert t, so we allow all real powers. And now this is a field. In fact, it's algebraically closed. Okay. So mirror symmetry predicts if m is mirror to m check.

**[00:28:47–00:30:00]** §3 镜像对称猜想 · 正文

which is some variety over lambda, this field. Then we have this lambda algebra quantum cohomology. So we're just taking the original quantum cohomology which was defined over lambda naught and tensoring it with lambda. Now we have this tangential cohomology of the mirror M-check. We have some automorphism of lambda.

**[00:30:00–00:31:51]** §3 镜像对称猜想 · 正文

lambda, between these base fields over which our two algebras are defined, and this map between quantum cohomology, the thing on one side, and tangential cohomology, the thing on the other side, is an isomorphism of lambda algebras, but where you somehow have to change the, this one's a lambda algebra via this map, this one's a lambda algebra via this map so or in another way if you want to think of these as families of guys living over spec of this guy they only they only match up after you do some formal change of variables in the base so this is what's called the mirror map yes although well a priori M could just be a symplectic manifold M check should be an algebraic variety

**[00:31:57–00:33:34]** §3 镜像对称猜想 · 正文

This is, I guess, the best way to phrase mirror symmetry would be for certain pairs of varieties which we've identified should be mirror, the conjecture is that this should be true. Not necessarily, no. Yes. Well, since, okay, so maybe I should, there are, I mean, so there are mirrors, for example, to all Calabi-Yau and Fano hypersurfaces in toric varieties, which is a pretty large class of things. There's a big list which physicists compiled of things that maybe aren't quite hypersurfaces or...

**[00:33:34–00:34:39]** §3 镜像对称猜想 · 正文

sub-varieties of toric varieties but maybe a quotient followed by blow-ups and things. There are many directions in which it generalizes. This is also not the most general formulation even of closed string mirror symmetry as we'll see hopefully next lecture. If M is, rather than a compact manifold, is a non-compact symplectic manifold, a Liouville manifold, then here one has to put symplectic cohomology, and here one still has tangential cohomology. So, I mean, there are very many conjectural examples and directions in which it can be generalized. No, not in complete generality, no. I don't know if it's, so for example,

**[00:34:39–00:35:09]** §3 镜像对称猜想 · 正文

mirror symmetry seems to be mostly about something happening in families. So here we have some family of varieties over this lambda, spec of lambda. You can think of it as a family of complex varieties over spec of lambda. And this family should have some very nice degeneration at sort of the...

**[00:35:09–00:36:18]** §3 镜像对称猜想 · 正文

when you work over lambda naught you should be able to plug a singular fiber back into the middle of this family and that fiber should have a certain nice form maximally unipotent monodromy and not all varieties have degenerations that look like that so those for example one shouldn't expect to have mirrors although there are some Some cases in the physics literature where it's conjectured that nevertheless some version of mirror symmetry holds for some that don't have degenerations like that. So there's a big unknown landscape. Yes. That's right. And for example, we'll very soon see examples where M is mirror to a Landau-Ginzburg model.

**[00:36:21–00:36:51]** §3 镜像对称猜想 · 正文

So rather than just a variety, it's one of these things with a function on it. So here one had, you know, quantum cohomology of M should be tangential cohomology of M check, quantum cohomology of M check should be tangential cohomology of M. It should be somehow transitive. And here one also expects a statement like that, but the way one defines the A model here and the A model here is completely different.


## §4 镜像映射与形变

**[00:36:53–00:37:46]** §4 镜像映射与形变 · 正文

So yeah, there are many strange things. Yeah, I mean... Yeah, I mean, I guess most examples one talks about mirror symmetry for are algebraic Kähler varieties. I'm not sure if... Well, I guess there probably are some examples of symplectic tori that maybe have mirrors that aren't necessarily...

**[00:37:46–00:39:20]** §4 镜像映射与形变 · 正文

algebraic, but yeah, there are very few examples going outside the world of just algebraic varieties with their Kähler forms, where much is known. Okay, and so, by the way, since the question was asked about this automorphism of lambda, in the cases that I know, often the mirror map comes from an automorphism of formal power series sitting inside lambda, which is then lifted to an automorphism of lambda, and there is some ambiguity in the choice of that lift. But the automorphism of formal power series is well defined, or something in that vein. Just in case that helps it seem less...

**[00:39:21–00:40:03]** §4 镜像映射与形变 · 正文

less massive, this sort of choice of this automorphism. No, because this, I mean, an automorphism here just has to send, well, there has to be some kind of continuity with respect to the filtration by powers of t. It's essentially determined by sending t to some formal power series whose leading order term is some multiple of t.

**[00:40:09–00:42:07]** §4 镜像映射与形变 · 正文

Yes, so this, the point is that this, it comes from the same line of reasoning as showing that this lambda is algebraically closed, that T has arbitrary, you know, roots in a, I can explain that more. I guess that's a vague way to start a sentence. Compare what I was talking about in the first lecture. We have this moduli space of symplectic structures, which you should think of as spec of this coefficient field lambda. This moduli space of... Sorry, I should really be saying that this map's inside here. So we have this automorphism of our ground field lambda down here, and then this is...

**[00:42:07–00:43:52]** §4 镜像映射与形变 · 正文

giving us some family of symplectic structures. In fact, this is whatever our caliform is and then scalings of it. And here this is giving us some family of complex structures somehow because our variety is defined over lambda. One can think of this as giving a map from spec lambda into complex moduli space. And in this picture, so another thing I said in the first lecture was in some sense there's this extended symplectic moduli space which is isomorphic to quantum cohomology and the tangent space to our base maps into here from this map here similarly there's an extended complex moduli space and the tangent vector in here maps to the class of the symplectic form

**[00:43:56–00:44:31]** §4 镜像映射与形变 · 正文

in degree two quantum cohomology, and here, this is the algebraic analog of the Kodaira-Spencer map. So somehow this, our theory itself, our quantum cohomology, or tangential cohomology, contains informations about deformations of itself, of the symplectic structure, or of the complex structure.

**[00:44:31–00:45:06]** §4 镜像映射与形变 · 正文

and on the complex side this is identified with the Kodaira-Spencer map which is well known to describe first order deformations of complex structure and on the symplectic side it takes this vector T del del T and sends it to the class of the symplectic form omega. So with this additional bit of information we can start getting, writing down some interesting examples.

**[00:45:30–00:46:08]** §4 镜像映射与形变 · 正文

Sorry, yes, that was very imprecise. I should have said of M, of M check, that, yeah, it is on the M side, we're talking about a moduli space of symplectic structures parameterized by spec of lambda. This corresponds to some fixed symplectic form and its scale, scales, by just multiplying it by a constant.

**[00:46:09–00:47:31]** §4 镜像映射与形变 · 正文

and over on this side we have some moduli space of complex structures on M check and we have some which is the same as a family of well we're given a family of varieties over this lambda which one can think of as a map from spec of lambda into the moduli space of complex structures on this variety but this is somehow maybe a bit of motivation The main point here is that the class of the symplectic form in quantum cohomology corresponds to the Kodaira-Spencer class of T del del T in tangential cohomology under this map here. And this will allow us to get more control on what it means for these guys to be equivalent and write down some...


## §5 环面与椭圆曲线

**[00:47:31–00:49:14]** §5 环面与椭圆曲线 · 例

explicit consequences so here's a not very interesting example M is the torus in this case quantum cohomology is just an exterior algebra on two generators over this so this is exterior algebra this is Novikov field which is just the same thing as the usual cohomology of the torus that's because There are no J-holomorphic spheres, no non-constant J-holomorphic spheres mapping into the torus. Therefore, the quantum cup product doesn't get deformed from the classical cup product. The mirror to this is a smooth elliptic curve over the Novikov field lambda, and one can compute that actually

**[00:49:15–00:50:06]** §5 环面与椭圆曲线 · 例

Again, this tangential cohomology doesn't contain very much information about which particular elliptic curve we're taking. It also is isomorphic to an exterior algebra on two generators. So for example, you could think, so in analytic language, for a smooth elliptic curve over C, well, the holomorphic tangent bundle to the elliptic curve is trivial.

**[00:50:13–00:50:47]** §5 环面与椭圆曲线 · 例

with a global section del del z and the cohomology of the structure sheaf has rank 2 and we get an exterior algebra on the generators dz bar del del z if we work with Dolbeault cohomology for example or one can work with whatever other version of sheaf cohomology in this case. Okay.

**[00:50:48–00:52:03]** §5 环面与椭圆曲线 · 例

so that didn't actually contain very much interesting information which so over for the elliptic curve the open string invariants are much more interesting also the higher genus Gromov-Witten invariants higher genus version of mirror symmetry is also much more interesting but I'm not going to talk about that as far as closed string invariants are concerned go, it's pretty boring. So next example, M is CP1, and we saw earlier that the quantum cohomology of CP1, rather than being lambda of Z mod Z squared, as the classical cohomology of CP1 is, here the quantum cup product of two point classes is a fundamental class because of the J-holomorphic sphere, which is just the...


## §6 CP1 的镜像 Landau-Ginzburg 模型

**[00:52:04–00:52:49]** §6 CP1 的镜像 Landau-Ginzburg 模型 · 例

the fundamental class of CP1. And that gives z squared equals t times the identity, rather than zero. So the mirror here is a Landau-Ginzburg model. It's spec of lambda of z, z inverse, with w check, tz plus tz inverse. So this is an affine guy. It also has isolated singularities.

**[00:52:52–00:53:39]** §6 CP1 的镜像 Landau-Ginzburg 模型 · 例

So we get the Jacobian ring of W check, which you can check is, so dwt minus tz to the minus 2, t is invertible, which is why it was nice that we work over lambda rather than lambda naught, so this is just lambda of z mod z squared equals 1.

**[00:53:49–00:54:26]** §6 CP1 的镜像 Landau-Ginzburg 模型 · 例

and the identification with quantum cohomology of CP1 is, well, Kodaira-Spencer class of T del del T equals T del del T W check, which is TZ plus TZ inverse, which Z inverse equals Z in this tangential cohomology.

**[00:54:32–00:56:59]** §6 CP1 的镜像 Landau-Ginzburg 模型 · 例

So we get 2TZ. And so we get the two rings are isomorphic, where this map sends Z to 2TZ. So this corresponds to the point class in our quantum cohomology, which is cohomologous to the symplectic form. and this corresponds to the Kodaira-Spencer class on this side and then we also have an automorphism of the base ring, lambda, which sends T to 4T squared and one can check that this diagram of algebra is commutes. So now, a more non-trivial example. So, yeah, so we also need to know where T goes.

**[00:56:59–00:58:21]** §6 CP1 的镜像 Landau-Ginzburg 模型 · 例

and T maps to 2T squared, 4T squared, thank you, which then maps into here by the obvious inclusion map and Z maps to 2TZ here and in particular Z squared maps to 4T squared times Z squared which gets identified with 4T squared, and on this side, T mapped to 4T squared. I mean, so, this looks very, very trivial. We'll see later why these identifications should be made in this way. This one, yes. This one down here, I just told you what the mirror map was that made this way. Yes, this one is, yes. That's because this is the Kodaira-Spencer class on this side.


## §7 Fano 超曲面与商构造

**[00:58:21–01:00:00]** §7 Fano 超曲面与商构造 · 定义

and this is the class of the symplectic form on this side. So now let's look at the case of a smooth degree A hypersurface in CPN plus one with the standard symplectic form. And we're going to look at the monotone Fano case that the degree is less than or equal to N plus one. Then the mirror, first I need to tell you M check twiddle is, oops, n plus two dimensional affine space over our coefficient field lambda and we'll call the coordinate functions u1 through un plus two w check

**[01:00:00–01:00:57]** §7 Fano 超曲面与商构造 · 定义

bundle, so again we have an affine thing, W check twiddle looks like that, so this is a Landau-Ginzburg model as I've defined it, but it's not exactly the mirror to a smooth degree A hypersurface. To do that we have to quotient it by a certain group, which we call gamma, and it's the kernel of the sum map from Z mod A to the N plus 2.

**[01:00:57–01:03:06]** §7 Fano 超曲面与商构造 · 定义

mapping to Z mod A, which acts on M tilde check via the A-th roots of unity, multiplying the coordinate functions UI. So note that W tilde check is gamma invariant. that's because since we're multiplying by a-th roots of unity these guys don't change when we multiply ui by an a-th roots of unity and since we're taking the kernel of the sum map here this product of all n plus two of them also doesn't change when we multiply them by a-th roots of unity as long as their sum is zero so we define m check

**[01:03:11–01:04:52]** §7 Fano 超曲面与商构造 · 定义

to be the quotient of m tilde check by this group gamma, w check to be the induced superpotential from w check, w tilde check. No, that's correct. This is overkill in the case of... Yeah, this is... Yeah. There are even different dimensions. That's correct. Yes. Yes. And I guess later, I guess this will become clearer when we talk about the open string things, homological mirror symmetry. There we'll say, you know, two things are equivalent.

**[01:04:52–01:05:30]** §7 Fano 超曲面与商构造 · 定义

two varieties, for example, should be equivalent if they have the same category of coherent sheaves on them. And then they will give rise to the same theory. Alright, so I need to tell you what we do about this taking a quotient. Somehow that's not the point of the computation I want to do because it turns out to only involve the very simple part of that guy. So I'll just tell you that


## §8 雅可比环与 Kodaira-Spencer 类

**[01:05:30–01:06:29]** §8 雅可比环与 Kodaira-Spencer 类 · 正文

The correct tangential cohomology of this guy contains a copy of tangential cohomology of this guy, which is much easier to define the gamma-equivariant part of it, which is the Jacobian ring of this. Gamma-equivariant part of the Jacobian ring of this guy. W tilde, check. And what is the Jacobian ring? It's this guy, gamma-equivariant part mod gamma-equivariant part of that, ideal.

**[01:06:41–01:07:34]** §8 雅可比环与 Kodaira-Spencer 类 · 正文

So what is the equivariant part of this polynomial ring? It's exactly generated by the monomials that make up this function W tilde check, which we saw were invariant under gamma. And then, what is this ideal? Well, so del del ui of the leading term gives that, del del ui of the next term gives...

**[01:07:35–01:09:22]** §8 雅可比环与 Kodaira-Spencer 类 · 正文

this so when we quotient out by these guys multiplying this by ui gives us that these two generators of this ring here are proportional and taking the product of all these guys over all i from 1 to n plus 2 we get taking the product of all these guys we get each term n plus one times, because there's exactly one of these guys that it's left out of, and then taking the product of all these guys, we get a to the n plus two, t to the n plus two, u one, u n plus two, to the a minus one. Okay? So, and this is another relation in this ideal.

**[01:09:22–01:10:23]** §8 雅可比环与 Kodaira-Spencer 类 · 正文

the part that's gamma equivariant, the part involving just these monomials. So the Jacobian ring of this guy, well, since all these generators are some multiple of this guy, multiplying by some invertible element, we can just forget about all these generators, and then we have this one relation on the remaining generator that generates everything. So we get this ring.

**[01:10:25–01:11:20]** §8 雅可比环与 Kodaira-Spencer 类 · 正文

and what's Kodaira-Spencer of this vector field T del del T, sorry, it's sum from i equals 1 to n plus 2, T ui to the a, which in the Jacobian ring is equal to n plus 2 divided by a u. Alright, so I should have said this, this capital u is the generator u1 through un plus 2.

**[01:11:20–01:13:20]** §8 雅可比环与 Kodaira-Spencer 类 · 正文

multiplied together. Okay? So we get this Jacobian ring with this presentation and this special element in it that's the Kodaira-Spencer class. So on the symplectic side, we have this quantum cohomology of this M. So we take Fermat representative of this degree A hypersurface. And now note that the dual of gamma, which is Z mod A to the N plus 2, mod the diagonal element, the diagonal embedding of Z mod A, acts on this guy again by multiplying coordinates by AF roots of unity. Quantum cohomology of M, one can check, sorry, the gamma star equivariant part of quantum cohomology of M is generated by


## §9 量子上同调与 27 条直线

**[01:13:21–01:13:59]** §9 量子上同调与 27 条直线 · 例

the hyperplane class so the cohomology of M has extra generators in it in middle dimension by the Lefschetz hyperplane theorem but none of those are equivariant and all that all that remains in the gamma star equivariant part is things that got restricted from the ambient projective space the hyperplane class D and

**[01:14:06–01:14:54]** §9 量子上同调与 27 条直线 · 例

I just need to tell you that the symplectic form we want to choose here is n plus 2 times the hyperplane class. You can think about it as Poincaré dual to the union of all the coordinate hyperplanes, of which there are n plus 2. And now we have an algebra isomorphism between this quantum cohomology, that's part of it, and the tangential cohomology, that's the equivariant part of it, which sends...

**[01:15:00–01:16:34]** §9 量子上同调与 27 条直线 · 例

the class of the symplectic form to the Kodaira-Spencer class of T del del T. In particular it sends a hyperplane class to 1 on n plus 2 times this Kodaira-Spencer class. And now we know from this presentation of our algebra up there and this form of the Kodaira-Spencer class what relation this guy satisfies in here and therefore what relation this guy must satisfy in quantum cohomology and that contains interesting information so I'll just tell you that this is the relation we get for the hyperplane class in quantum cohomology using these ideas so this is an interesting relation that

**[01:16:34–01:17:52]** §9 量子上同调与 27 条直线 · 例

contains non-trivial information about Gromov-Witten invariants of this guy. So you might, for example, take M to be the cubic surface in CP3. Then, of course, we want to know how many, that there are 27 lines on it, and we can compute that from this guy here. In fact, there's a modification that happens only in exactly this this degree which is that this guy actually has an extra term if a equals n plus one if a is in the highest Fano degree there's this extra term that has to be included there and what that influences doesn't influence the Jacobian ring since this is just a constant term but it does influence what the Kodaira-Spencer class is

**[01:17:53–01:19:56]** §9 量子上同调与 27 条直线 · 例

it adds a term minus a factorial n plus two t to the n plus two if a equals n plus one and the result over here is that you actually replace d by d plus a factorial t in this relation because d doesn't map to the Kodaira-Spencer class d plus a factorial times t does and maybe I'll maybe I'll just say that from this one can extract that the number of lines on the cubic surface is 27. I mean, not trivially. I mean, I can write it out, the proof. That might be nicer. So the quantum cohomology is a symplectic invariant and all cubic surfaces,


## §10 问答与结语

**[01:19:56–01:20:51]** §10 问答与结语 · 题外

are symplectomorphic. There's an argument called Moser's theorem that, I mean, certainly they're all diffeomorphic, right? You can find a family connecting one to another and then there's a way of carrying the symplectic form along with that to any hypersurface in a variety. It's so...

**[01:20:54–01:21:24]** §10 问答与结语 · 题外

In Givental's work on mirror symmetry, he had some really great way of counting holomorphic spheres, and he found that exactly in this A equals N plus 1 case, you have an extra kind of way that spheres can break up that gives you an extra term in the recursion relation you have.

**[01:21:24–01:22:33]** §10 问答与结语 · 题外

that means you exactly have to add this guy. Then you would, your Kodaira-Spencer, so, since this is just a constant term, that would not change the computation of the Jacobian ring at all. But, when we compute this Kodaira-Spencer class, this deformation class, it gives us an extra non-trivial term in there. And if we don't include that, then the Kodaira-Spencer class does not match up to the symplectic class under this isomorphism here. So we would not get the right relation in quantum cohomology that this guy satisfies. So, right, I mean, it arose naturally in the proof for when Givental was addressing this case of

**[01:22:33–01:23:53]** §10 问答与结语 · 题外

closed string mirror symmetry. It also arises very naturally in the proof of open string mirror symmetry, that there exactly in this case, there exactly has to be a term like this, which we'll see later. You calculate both sides, yes. Although you can also, I mean, I'm doing this example because it turns out that you can also Yes. Yes. I don't think so, no.

**[01:23:53–01:24:58]** §10 问答与结语 · 题外

Right, but to prove it mathematically, it is an independent computation on both sides. Right, yeah, I mean, in that sense, I mean, it doesn't, it tells you what you're shooting for. I mean, mirror symmetry also inspired the, you know, the whole set of algebraic structures on the Gromov-Witten invariants that I've...

**[01:24:58–01:26:12]** §10 问答与结语 · 题外

that I've been talking about in previous lectures as well. I don't think they were ever expected remotely before mirror symmetry came along. And that is exactly how one calculates Gromov-Witten invariants in the end. So somehow the... Yes, correct. Yes. I mean, I'm not sure I've got a very good general answer for you except to say that...

**[01:26:13–01:26:41]** §10 问答与结语 · 题外

Well, this is even more manifest when we do open string mirror symmetry, but on this side, M, if we quotiented M out by this symmetry gamma star, we would get some orbifold guy, and that guy would be equivalent to this M tilde check, W tilde check guy, without any quotienting by gamma.

**[01:26:41–01:27:15]** §10 问答与结语 · 题外

and so there's always taking a cover is mirrored to taking a quotient. They're kind of reverse. And this is quite manifest when we do the open string world and then in the closed string world there's some, you check what is the correct, well, decategorification of the open string thing. Okay, I guess my time's up. I can explain this if anyone wants but maybe that's best left for...

**[01:27:15–01:27:18]** §10 问答与结语 · 题外

for afterwards. Okay, thank you.
