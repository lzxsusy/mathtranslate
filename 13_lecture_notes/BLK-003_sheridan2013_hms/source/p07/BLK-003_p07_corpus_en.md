# Nick Sheridan, IAS 2013, Lectures on Homological Mirror Symmetry · 第 7 讲（7/11）— 英文转写

全讲时长 01:32:58（5578 s）；本文件覆盖 00:00:16–01:32:50。
英文为 faster-whisper large-v3 转写 + `BLK-003_p07_fixes.tsv` 纠错后的结果，
口语未做书面化改写。本课程为黑板讲座，无讲义页，故源码 `page`/`anchor` 留空，
`section` 指向 `notes_map.md` 的课程大纲；逐块元数据见 `alignment.jsonl`。


## §1 闭弦不变量与操作子回顾

**[00:00:16–00:01:49]** §1 闭弦不变量与操作子回顾 · 引子

Okay, so, all right, reminder. We saw the closed string invariants, and we saw that they're best described using the language of operads. So let me make a chart of the things we had seen. So we had kinds of operads, and...

**[00:01:59–00:03:42]** §1 闭弦不变量与操作子回顾 · 引子

The first kind we saw was the homology of the Deligne-Mumford compactification, the moduli space of genus zero curves with k plus one marked points. Algebras over that operad are called cohomological field theories, and we saw an example on the A model side was the Gromov-Witten invariants, we saw that this can be phrased as, so there was, there's this kind of whole suite of algebraic operations satisfying certain compatibilities coming from these moduli spaces. These naturally act on the Gromov-Witten invariants, well, the Gromov-Witten invariants provide an action algebra structure of this operad on the

**[00:03:42–00:05:42]** §1 闭弦不变量与操作子回顾 · 引子

cohomology of our manifold. And then we saw that actually all those higher operations can be, and their compatibilities can be expressed as saying the big quantum cup product is associative. Okay, this was for k greater than or equal to 2. Yes, for this one, yes. Yes, exactly. Sorry? Right. Okay, on the B model, We did not see how you construct the structure of a cohomological field theory out of algebraic geometry, and I seriously doubt we will get time to see that, because we want to focus on other things, but this is explained in a paper by Barannikov-Kontsevich. But what we did see was algebra, the structure of an algebra...

**[00:05:42–00:06:28]** §1 闭弦不变量与操作子回顾 · 引子

over this operad coming from the homology of configuration space of k points in the complex plane. This is called the Gerstenhaber algebra, and we saw that, forgetting about all the, okay, the big quantum cup product, just the small quantum cup product equips the cohomology of our manifold M.

**[00:06:28–00:06:58]** §1 闭弦不变量与操作子回顾 · 引子

with the structure of a Gerstenhaber algebra just because there's a map of operads in this direction because if you have C, K points, you can regard that as CP1 with infinity removed and K marked points and therefore get a map from this space to this space and hence a map on homology. So quantum cohomology is already an algebra over this guy, therefore it becomes an algebra over this guy.

**[00:07:05–00:08:12]** §1 闭弦不变量与操作子回顾 · 引子

and over here on the algebraic geometry side what we put here was the tangential cohomology of our algebraic variety where this tangential cohomology was the sheaf cohomology of our manifold coefficients in the exterior algebra on the tangent sheaf.

**[00:08:24–00:09:43]** §1 闭弦不变量与操作子回顾 · 引子

This had the wedge product and Schouten-Nijenhuis bracket, where, if you recall, Gerstenhaber algebra has two operations, an associative product and a Lie bracket, which are compatible in the sense that bracket with A is a derivation. There are some signs here coming from the gradings, which I'm...

**[00:09:43–00:11:05]** §1 闭弦不变量与操作子回顾 · 引子

skating over, is a derivation for the product for all A. So we saw that this tangential cohomology of our manifold had that structure of a Gerstenhaber algebra. And if we had a Landau-Ginzburg model, which was a variety equipped with a regular function, we could also cook up this structure. But then we saw something confusing, which was that This map from here, from configuration space to compactified moduli space of curves kills the Lie bracket. The Lie bracket comes from a class in H1 of configuration space with two points corresponding to the two points rotating around each other and that homology class dies under this map.

**[00:11:05–00:11:40]** §1 闭弦不变量与操作子回顾 · 引子

The guys we find here from quantum cohomology always have trivial Lie bracket. So, since tangential cohomology, this Schouten-Nijenhuis bracket need not always be trivial. We wondered what structure it is on M that makes it be trivial. And that is, although we didn't phrase it that way last time, that is exactly, has to do with...


## §2 BV代数与Calabi-Yau情形

**[00:11:42–00:14:08]** §2 BV代数与Calabi-Yau情形 · 定义

the Batalin-Vilkovisky algebras, which is the last kind of operad I'll talk about. Okay, so what we saw last time, actually, let me give you the definition of a BV algebra and then explain how we saw that this has that structure last time. So, a Gerstenhaber algebra, sorry, a BV algebra is a Gerstenhaber algebra with one extra bit of structure called the BV operator denoted delta usually from our algebra to itself it's a unary operator it's got degree minus one this vertical line notation is what I was using for degree even homogeneous element it squares to zero and it relates the Lie bracket

**[00:14:12–00:17:03]** §2 BV代数与Calabi-Yau情形 · 定义

to the associative product via this equation. And now, what we saw last time, that if we have capital omega, oops, sorry, nowhere vanishing N0 form on M, i.e. a holomorphic volume form, then contraction with omega maps from well let me say a co-chain level so smooth complex valued PQ forms on M to what's this going to be N minus contraction with omega maps us from so this script A conventional notation for oh I'm sorry no it's not so M forms with values in the

**[00:17:11–00:18:49]** §2 BV代数与Calabi-Yau情形 · 定义

in the exterior algebra on tangent vector fields into n minus p forms on, oh my goodness, okay, p forms, okay, I'm sorry, do you know what I mean? I've got confused with the notation, but p forms valued in q polyvector fields to p forms valued in n minus q differential forms. Sorry for the messing up the notation. And then, of course, we have the del bar differential on here. We also have the del differential, holomorphic differential on here. The pullback of del via contraction with our holomorphic volume form is called delta.

**[00:18:58–00:21:22]** §2 BV代数与Calabi-Yau情形 · 定义

and on the level of cohomology equips this tangential cohomology with the structure of a BV algebra and this so first del squared equals zero because this del squared equals zero and then this formula is known as the Tian-Todorov lemma. It's a computation you can Okay, you can just do it locally in local coordinates. Okay, yes, this is exactly, in this situation, the statement of the Tian-Todorov lemma. Okay, so if M is equipped with a holomorphic volume form, then we have this BV algebra structure, and furthermore, if M is compact, furthermore, then the holomorphic differential,

**[00:21:22–00:22:57]** §2 BV代数与Calabi-Yau情形 · 定义

on cohomology of differential forms vanishes because, well, by Hodge theory, because the Hodge-to-de Rham spectral sequence degenerates. Okay? So this was our explanation of the origin of vanishing of the Lie bracket over on the algebraic geometry side. If we had a compact Calabi-Yau manifold. Calabi-Yau means comes equipped with a holomorphic volume form. Then we have this BV algebra structure in which this BV operator vanishes, being the pullback of something that vanishes by an isomorphism, and in particular the bracket vanishes by that relation star up there. Okay, but now...


## §3 C*上的BV结构

**[00:22:57–00:23:41]** §3 C*上的BV结构 · 例

Now we have another question going back in the other direction that what should correspond to a BV algebra on the algebraic geometry side in which this BV operator doesn't vanish. So for example a non-compact variety can very easily have this BV operator non-trivial. So there is still a question about what that should...

**[00:23:42–00:25:39]** §3 C*上的BV结构 · 例

correspond to on the symplectic geometry side. So, for example, we might take our algebraic variety to be C star and our holomorphic volume form to be Z inverse DZ. Then we have our function ring, C of Z, Z inverse, our regular functions on C star, and to get polyvector fields, we just need to adjoin a single anti-commuting variable, Del-Del-Z, the holomorphic vector field, Del-Del-Z, on this, on C-star. And we have natural, sort of obvious product, and you can compute the BV operator, just mapping this complex via contraction with this volume form to holomorphic differential, sorry, differential forms, and then applying

**[00:25:39–00:26:38]** §3 C*上的BV结构 · 例

The del operator, as opposed to del bar, pulling that back, and you will find that the BV operator applied to z to the k, del del z, is equal to z to the k minus 1, k minus 1 times that, from the differentiation. Okay? Because contraction with omega sends this guy to...

**[00:26:38–00:28:06]** §3 C*上的BV结构 · 例

Z to the K-1, Del sends it to K-1, Z to the K-1, DZ, which that, yeah, oh, yes, sorry, yes, excellent, okay, now it commutes, great, thank you. Okay, so this BV operator is non-zero, therefore, and you can also see the Lie bracket, for example, The simplest Lie bracket is Del Del Z, bracketed with Z, is by definition Del Z Del Z is 1. So clearly the BV operator is not 0, the Lie bracket is not 0. So if we're going to have a mirror to C star, then we really can't have something like quantum cohomology, we need something new here. And what that's going to be...


## §4 框架构形空间与操作子结构

**[00:28:06–00:28:54]** §4 框架构形空间与操作子结构 · 正文

is symplectic cohomology. And that's going to be the main subject of today's talk, invented by Helmut among others, by the way. So, from what we've seen so far, usually on the B model side, we kind of, you know, we cook up, you know, we take a description of an operad that kind of looks like this, in terms of all the operations that we need on it, and then just construct them.

**[00:28:54–00:29:36]** §4 框架构形空间与操作子结构 · 正文

on this tangential cohomology. On the A-model side, for the Gromov-Witten invariants, they kind of emerged naturally from the kinds of moduli spaces of holomorphic curves that we use to define algebraic operations. So we kind of need a description like this of this operad. And such a description exists. It's reduced homology of framed configuration space. So let me tell you...

**[00:29:36–00:29:39]** §4 框架构形空间与操作子结构 · 正文

how that works.

**[00:30:04–00:32:50]** §4 框架构形空间与操作子结构 · 正文

Yeah, I mean, presumably, I mean, I'm much hotter on the symplectic side of the story than the algebraic, sorry, but presumably yes. Yes. C star. It's dual to itself, yes. Okay. So let me, so this is framed. The capital F stands for framed. Configuration space. This is fibration over the usual configuration space that we've already seen, and the fiber over some configuration of k points is the space of choices of unit tangent vectors at those k points. And to define our operad structure, we define, let me do an example, almost the same as the

**[00:32:50–00:35:01]** §4 框架构形空间与操作子结构 · 正文

composition rules for configuration space oh sorry let me let me write out so composition in the second position from frame configuration space of three points so this composition looks like this we take so we take two configurations one of three points one of two points and we want to insert the first one into the second one in position two. And the only difference is this thing has to respect framings in that we insert it in position two, rotated in accordance with the framing at that second marked point. So number one stays the same. Number two is going to look like this. So it's this first configuration, rotated.

**[00:35:01–00:35:52]** §4 框架构形空间与操作子结构 · 正文

in accordance with this framing. Yes, so to get this on the level of spaces, you would really need to think about these as disks with some marked point on the boundary. But for our purposes, we're really only interested in the homology of these spaces. And this is enough to give a well-defined operation on the level of homology. A section of which...

**[00:35:53–00:36:26]** §4 框架构形空间与操作子结构 · 正文

I mean, you're kind of saying by convention... Yes, yes, precisely, yeah. There's a vertical line sort of at infinity. You're thinking about things on CP1 with framings, including the framing at infinity, and then you're using that framing at infinity to define how you define the isomorphism with C, CP1 minus infinity.


## §5 Getzler定理

**[00:36:28–00:38:56]** §5 Getzler定理 · 定理

Okay, and now the theorem, due to Getzler, is that algebras over the operad, okay, you need to be a little bit careful in flow degrees, you need to take reduced homology for one input, and for the others you take just usual homology. Algebras over this operad, are equivalent to BV algebras. Okay? And the... Oh, no. So, idea of the proof. Do the what? No, not on the level of homology. Because if... Yeah. I mean, for these structures, there are...

**[00:38:56–00:40:33]** §5 Getzler定理 · 定理

For some of these structures there are more sophisticated things you could talk about on sort of things on the chain level, but things we're talking about on homology level are really less technicalities in how you set them up. Okay, so the idea of the proof is that the BV operator in our BV algebra corresponds to the class in first homology of frame configuration space of a single point just given by single point rotating the framing around. That's a one cycle in this space of framed configurations because it's a unit tangent vector. This space is S1, isomorphic to S1 because we're taking things up to translations and so on.

**[00:40:37–00:42:29]** §5 Getzler定理 · 定理

and then, so if that's the BV operator, so frame configuration space on two points is isomorphic to a torus. You've got two points which up to scaling and translation can just rotate around each other and then you've got, so that gives one S1 and then you've got these two guys who can The framings can rotate around, and that gives you two more S1 factors. And then the Lie bracket, so if this is a picture of the torus, there's a cube with opposite sides identified, the Lie bracket corresponds to the one cycle that kind of goes diagonally, and the terms in equation star, which has now been erased, basically they corresponded to

**[00:42:29–00:43:09]** §5 Getzler定理 · 定理

applying the BV operator to the product which corresponds to taking this configuration and rotating it through 360 degrees applying the BV operator to one input then taking the product with the other or taking applying the BV operator to the other input and taking the product those three terms correspond to these three sides of the the torus but i'm not going to say more about the

**[00:43:09–00:43:53]** §5 Getzler定理 · 定理

the proof so the obviously the the serious work in the proof is showing that these the the BV operator the bracket and the product generate everything and that the Gerstenhaber relations and BV relations generate all the relations between them that's the the serious work of the theorem okay but now so now I want to say now I want to start talking about this symplectic cohomology


## §6 Liouville流形与完成

**[00:43:53–00:45:49]** §6 Liouville流形与完成 · 定义

and show you how it, for example, gives us the mirror to this C star. Okay, maybe I can get rid of it. Okay, so symplectic cohomology is an invariant of certain non-compact symplectic manifolds, which, well, the definition is more general than this, but we'll look at it for Liouville manifolds.

**[00:45:52–00:46:54]** §6 Liouville流形与完成 · 定义

In order to define what a Liouville manifold is, I first need to say what a Liouville domain is. So a Liouville domain is a symplectic manifold M with boundary del M. So a domain is going to be something with boundary. A Liouville manifold is going to be kind of a completion where you add an infinite end onto the boundary. Let me introduce it like this.

**[00:47:18–00:48:26]** §6 Liouville流形与完成 · 定义

So, Liouville one form is just primitive for the symplectic form. So, in particular, the cohomology class of the symplectic form in these Liouville manifolds is zero. And we have an extra piece condition, which is the Liouville vector field Z, which is defined by contraction.

**[00:48:26–00:50:55]** §6 Liouville流形与完成 · 定义

of Z with omega is this Liouville one-form theta, and this Z should point outwards at infinity, or outwards at the boundary. Okay. This, no. Like I was saying, you should think about this as, this is a preliminary stage in defining a Liouville manifold, which will be something where we add some infinite cone having infinite symplectic volume on kind of at infinity to the boundary of M. This makes the boundary of M into a contact manifold, which this is something lots of people study. Yeah, it's some kind of convexity condition. So any such M, any Liouville domain M, can be completed to a non-compact symplectic manifold M hat by attaching

**[00:50:58–00:53:55]** §6 Liouville流形与完成 · 定义

a copy of the boundary crossed zero to infinity along the boundary of this M with the symplectic form D of E to the R times theta restricted to, sorry, boundary of M where R is the parameter on this zero to infinity. Okay, so we've seen okay so the completion of a Liouville domain is a Liouville manifold okay and all of the Liouville manifolds we will consider will be completions of Liouville domains in this sense so we don't need any more general definition okay

**[00:53:57–00:54:33]** §6 Liouville流形与完成 · 定义

It's a property. Yeah. Right. Yeah, yeah. Yes. I mean, so Mark McLean, who was here last year, also considered what he called infinite-type Liouville manifolds, which are ones that kind of have some filtration by Liouville domains, but it need not necessarily terminate, and constructed interesting examples of these as well. So, yeah.

**[00:54:34–00:55:34]** §6 Liouville流形与完成 · 定义

The symplectic cohomology we'll define for these things will somehow only depend on the completion, not on the Liouville domain in the way that we define it. So examples, smooth, complex, affine varieties can be equipped with a canonical Liouville manifold structure. So they may admit others.

**[00:55:34–00:56:26]** §6 Liouville流形与完成 · 定义

but there is a canonical one that's particularly nicely tied to the complex geometry of the affine variety. Another example is the cotangent bundle of any smooth compact manifold can be given a canonical Liouville manifold structure. Yes, also, yeah. Yes, well.

**[00:56:26–00:57:33]** §6 Liouville流形与完成 · 定义

If you compactify your affine variety, then I think it is actually important that you make sure the compactification is nice enough so that you have some smooth normal crossings divisor compactification. And then you choose... ample line bundle with a metric with positive curvature and the, I mean, you know, that means the symplectic form has some kind of form that looks like this, where this row, I think, is minus log of the norm of some section of your line bundle, holomorphic section, and then

**[00:57:34–00:58:05]** §6 Liouville流形与完成 · 定义

DC of this Kähler potential is going to be your primitive for your symplectic form. And then you can show that this admits some kind of compact, some Liouville domain of which this thing is the... Well, I mean, this thing is going to have finite volume, so you kind of need to say that there exists a Liouville domain and it's...


## §7 辛上同调的生成元与BV结构

**[00:58:05–01:00:48]** §7 辛上同调的生成元与BV结构 · 定义

completion is independent of all the choices that you make. Yes, up to symplectomorphism. Well, up to Liouville isomorphism, which is more complicated than I'm saying. Okay. Right. So, recall that for any contact one form, there's an associated Reeb vector field, R, defined by the following two properties at contraction of R with the D of our contact one form equals zero, whereas when we evaluate the one form on our vector field R, the outcome is one. So the easiest way to give you an idea for what the symplectic cohomology of a Liouville manifold is, is that if you have some Liouville domain of which it is the completion, then the symplectic cohomology is

**[01:00:49–01:03:47]** §7 辛上同调的生成元与BV结构 · 定义

the cohomology of a certain chain complex whose generators we can identify explicitly. The cohomology of the generators are of two types. There are generators, is generated by the cohomology of the interior of our manifold and then for each orbit, gamma of the Reeb vector field R, you have two generators, yes, periodic orbit, sorry, yes, that would be a pretty crazy chain complex, yes, multiple covers of the same orbit are okay, yeah, okay, yeah, the one orbit and the double cover of the same orbit are different for this purpose, and this is assuming the orbits of R are isolated,

**[01:03:51–01:04:58]** §7 辛上同调的生成元与BV结构 · 定义

which is a generic condition on the contact form. Sorry? Okay, sure. Yes, sure. Okay. Okay. So, looks like I'm probably not going to get to tell you in detail why this is, how to motivate this definition, but co-chains, Morse co-chains is best.

**[01:05:07–01:08:25]** §7 辛上同调的生成元与BV结构 · 定义

Yes. Yeah, that's... Okay. One could imagine doing things with other kind models for co-chain complex, but... Right. I'll... Because they're... Oh, no. Go. And then there are only one. They're parameterized orbits, so there's an S1 family for each orbit, and you need to break the symmetry. And that is important. Yes, absolutely. And that is precisely this loop coming up for the BV orbit. Okay, so theorem is that this symplectic cohomology is naturally a BV algebra. So I'm going to...

**[01:08:25–01:09:04]** §7 辛上同调的生成元与BV结构 · 定义

quickly show you an example of how this gives you the mirror to C star and then super quickly try and explain roughly why this is true. Okay, so no, not yet. Oh yes, I haven't defined anything at all. Yeah, yeah. There is a D and there exist operations and so on, yeah.


## §8 C*的镜像对应

**[01:09:23–01:10:13]** §8 C*的镜像对应 · 例

So here is a Liouville domain whose completion is C star, but it's a domain, it's the compact version with boundary. And now we have, yes, it has two components. Yes, exactly. So in this case, the differential will be zero, and the generators, well, there's generators for the...

**[01:10:13–01:10:48]** §8 C*的镜像对应 · 例

cohomology of the interior, like I said the differential turns out to be zero in this case, cohomology of the interior, then the Reeb vector field rotates this way around that boundary, that way around the other boundary, so there's one loop that contributes gamma hat, gamma check, there's two loops,

**[01:10:55–01:11:36]** §8 C*的镜像对应 · 例

that contributes gamma 2, let's call this gamma 1 hat, gamma 1 check, and so on and so on. Then over here we've got gamma minus 1 hat, gamma minus 1 check. Over here we've got gamma minus 2 hat, gamma minus 2 check. And when we write the correspondence between this and...

**[01:11:36–01:13:32]** §8 C*的镜像对应 · 例

The tangential cohomology of C star, the generators here of cohomology of C star correspond to Z del del Z and the identity. Generators here correspond to Z squared del del Z and Z, Z cubed del del Z and Z squared del del Z, Z to the negative one. Z inverse del del Z and Z to the negative 2 and so on and so on and one can check if I fully define symplectic cohomology so that this statement made sense one can check that the symplectic cohomology of C star is isomorphic via this correspondence I just wrote down with C of Z, Z inverse, del del Z

**[01:13:32–01:14:17]** §8 C*的镜像对应 · 例

where this one anti-commutes, isomorphic to tangential cohomology of C-star as BV algebras. So we say C-star is mirror to itself because here we have the A model on C-star, here we have the B model on C-star. Usually mirror symmetry switches on the two sides of mirror symmetry. The A model on one side is the B model on the other side. So it makes sense to...

**[01:14:17–01:16:00]** §8 C*的镜像对应 · 例

So this is one side, this is the other side, they just happen to be the same. There ought to be, but all of the constructions of the BV structure and so on are really kind of done on the homology level. but I would expect that you can make some co-chain level statement about homotopy BV algebras and that it should still be true, yes. But it's harder to construct those kinds of structures. Okay. Alright, and now if you want a fun exercise, you can do the next case. The symplectic cohomology of a pair of pants is isomorphic to the


## §9 裤子与Landau-Ginzburg模型

**[01:16:03–01:17:19]** §9 裤子与Landau-Ginzburg模型 · 例

tangential cohomology of the Landau-Ginzburg model whose variety is C3 with the function XYZ on it which we showed because this is an affine variety that this is isomorphic to the Jacobian, well I shouldn't really say Jacobian, it's the cohomology of polyvector fields on C3 which is, exactly looks like this, with the differential bracket, Schouten-Nijenhuis bracket, with x, y, z, the function x, y, z. So, something kind of suggestive, I mean, the singular, I mean, so if this function had isolated critical points, this would look like the Jacobian ring of this function, which picks up information about the singularities.

**[01:17:19–01:18:09]** §9 裤子与Landau-Ginzburg模型 · 例

In this case, it doesn't have isolated critical points. It has critical points, the union of the three coordinate lines, the x-axis, the y-axis, and the z-axis. So it looks like three complex lines meeting in a single point. So you can kind of see why these spaces would have something to do with each other. But we'll see more about this example in the future.


## §10 辛上同调的环路空间描述

**[01:18:09–01:18:45]** §10 辛上同调的环路空间描述 · 正文

Okay, now let me finally tell you a tiny bit about the definition of symplectic cohomology. But I'm not going to come back to it next time because, I mean, it's already been seven lectures and we haven't got on to any categories yet, which is kind of what the main point is of homological mirror symmetry is meant to be about.

**[01:18:46–01:19:58]** §10 辛上同调的环路空间描述 · 正文

morally, look at the loop space of your manifold M-hat that we're trying to take symplectic cohomology of, the map space of C-infinity maps from S1 into there, into M-hat, in here, yes. On the target, no. Just C-infinity maps from S1 into the target. Oh, okay. Okay. Alright. Okay.

**[01:19:58–01:22:24]** §10 辛上同调的环路空间描述 · 正文

Sorry, all right. Sorry, okay, yeah, maybe I forgot to check which one is convention, sorry. So this is, okay. So we're taking this action functional on our space of maps from S1 into our manifold, which is the integral of the primitive of our symplectic form plus some perturbing term H.

**[01:22:24–01:22:55]** §10 辛上同调的环路空间描述 · 正文

where H depends on S1 and position in the manifold M-hat and H is required to have a certain very nice form out towards infinity in this non-compact thing that we added on to the boundary of our Liouville domain. It's supposed to only be a function of distance out from the boundary where this H

**[01:23:02–01:24:09]** §10 辛上同调的环路空间描述 · 正文

So its derivative at zero should be small, should have positive second derivative, and its derivative should go to plus infinity as r goes to plus infinity. Right, this is the important one.

**[01:24:15–01:25:50]** §10 辛上同调的环路空间描述 · 正文

so critical points of this function AH are loops which are one periodic orbits of the Hamiltonian vector field associated to our function H which has this extra S1 parameter which is why I wrote T on both sides and from the way that we set up this function H at infinity. This XH, this Hamiltonian vector field, is going to be some multiple of the Reeb vector field. And then if you have some orbit of the Reeb vector field which had period 7, then that is going to appear as an orbit of this Hamiltonian vector field at the height such that H prime of R equals 7, which is...

**[01:25:50–01:27:39]** §10 辛上同调的环路空间描述 · 正文

unique from this this property and then this this final property here means you pick up all possible periods of Reeb orbits okay and then okay so so you get those those kind of periodic orbits coming from you know way out at infinity coming from Reeb orbits you also get things coming from the interior where you kind of require this H be almost like a Morse function and then loops correspond to critical points of that function which is how you get the Morse cohomology of the interior of the manifold. And then finally, so our previous picture of the kinds of objects we were counting to define Gromov-Witten invariants was some kind of

**[01:27:40–01:28:45]** §10 辛上同调的环路空间描述 · 正文

curve with some marked points on it and those marked points had to lie on some cycles. Now we have our chain complex is not generated by cycles, it's generated by these loops. And these loops are parametrized. They have some marked point on them that, you know, that wasn't there before in the Gromov-Witten theory picture. And these marked points correspond to those framings that we saw in the moduli spaces we used to define the BV operad. So the fact that we're now looking at parameterized loops as generators is the reason why we need these framings and why we get this BV structure. But you'll see that actually the...


## §11 结语与问答

**[01:28:46–01:29:41]** §11 结语与问答 · 题外

This stuff about the BV operator being non-zero, that's something that really happens only because we have these big loops. On the small loops coming from the cohomology of the interior, that thing vanishes, like for a compact manifold. Okay, I think that's time. Well, that's the... That's mechanics. It's the action function. Right. I mean, he means string theory.

**[01:29:50–01:30:30]** §11 结语与问答 · 题外

I'm just wondering if anything is a mathematical construction. Yeah, I don't know if any... I mean, I haven't heard, I haven't seen or heard of any physicists talking about these, like, I mean, as we'll see in the open string picture as well, when we're talking about categories, when we have an open variety, one of the things you want to do is not just kind of look at intersections of things, but look at intersections of things after you, you know, wrap them lots of times around the boundary using this Reeb vector field. And I haven't seen that in physics papers, but, you know, that doesn't mean it's...

**[01:30:31–01:31:01]** §11 结语与问答 · 题外

I can say one more thing, like why this, you know, why a physicist might care, like, okay, if you care about compact Lagrangians in an open symplectic manifold, then the symplectic cohomology is what corresponds to Hochschild cohomology of that category of compact things, even though it kind of looks like compact things have nothing to do with dynamics at the boundary, they tell you about deformations and stuff of compact.

**[01:31:02–01:32:25]** §11 结语与问答 · 题外

compact objects. That's right. Because Morse... I mean, it's an infinite dimensional thing, there's no...

**[01:32:41–01:32:50]** §11 结语与问答 · 题外

There's a little more detail in my notes, but I didn't have time to say it. But they're going online. And there's lots of other references. I'll put references too.
