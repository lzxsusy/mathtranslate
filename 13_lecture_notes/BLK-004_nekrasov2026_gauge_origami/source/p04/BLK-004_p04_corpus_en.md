# Nikita Nekrasov, Pre-Strings 2026, Supersymmetric Gauge Theories, Localization, and Gauge Origami · 第 4 讲（4/5）— 英文转写

全讲时长 01:40:38（6038 s）；本文件覆盖 00:00:02–01:40:37。
英文为 faster-whisper large-v3 转写 + `BLK-004_p04_fixes.tsv` 纠错后的结果，
口语未做书面化改写。本课程为黑板讲座，无讲义页，故源码 `page`/`anchor` 留空，
`section` 指向 `notes_map.md` 的课程大纲；逐块元数据见 `alignment.jsonl`。


## §1 开场：Gieseker–Nakajima 模空间与待算的等变积分

**[00:00:02–00:01:14]** §1 开场：Gieseker–Nakajima 模空间与待算的等变积分 · 引子

Is it on now? I think it's now. Okay, good. Good. So, yesterday we learned about the ADHM construction of the moduli space of instantons, and I told you that there is a way to slightly deform the space-time in such a way that the moduli space becomes smooth and so we are we can reduce the problem of computing the complicated infinite dimensional path integral to something which is mathematically manageable namely we need to compute the sum of integrals over there this nicely so this is Gieseker–Nakajima

**[00:01:17–00:02:26]** §1 开场：Gieseker–Nakajima 模空间与待算的等变积分 · 引子

moduli space, I will not tell you what is this moduli space of in mathematical language, in physics language it is the moduli space of instantons, of U(N) instantons, so here it's important that the gauge group is actually U(N), not SU(N), because you cannot define SU(N) gauge fields on noncommutative space, and so what we want to integrate is the exponential of the negative of the equivariant differential applied to the connection form, pre-connection form lambda A bar and the equivariant differential depends on the parameter A so A lives in the Lie algebra of the gauge group and the way I set up things so actually we can think that we can view A as a complex parameter

**[00:02:26–00:03:01]** §1 开场：Gieseker–Nakajima 模空间与待算的等变积分 · 引子

and A-bar as its conjugate, but really the integral will be A-bar independent. So it's going to be a function of A only. And so here lambda, so I said about the real normalization which defines lambda. I didn't spell it out in detail. For now, you can just think of lambda as a fugacity. So like exponential of chemical potential for the instanton charge.


## §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB

**[00:03:01–00:03:41]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

Now, I alluded to, I didn't explain it in detail, but such integrals have a way of being computable by simpler means than just integrating over the whole space. And that's the subject of localization. So let me spend a few moments reviewing that. So localization in equivariant cohomology. So the setup.

**[00:03:43–00:04:20]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

abstractly, so abstract setup is a manifold with group action, something we've been talking about a lot, and so the space we want to study is a space of equivariant differential forms, which is just a space of functions on the supermanifold obtained by taking the tangent bundle to M, reversing the parity, multiplying by the Lie algebra, and dividing by the group.

**[00:04:20–00:05:31]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

action simultaneously on the manifold, its tangent model, and on the Lie group by, on the Lie algebra by a joint action. So the way I wanted to represent this space, so the elements of this space are functions on Lie algebra valued in ordinary differential forms on your manifold M with the requirement that This map from xi to alpha xi is G-equivariant. So for any G and G, alpha of G inverse xi G is equal to G star alpha xi of xi. Okay, so that's the setting. And now imagine that I want to suppose that alpha is an equivariant form. And so fix phi, an element of the Lie algebra.

**[00:05:33–00:06:03]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

so then alpha evaluated on phi is the differential form and so as a differential form if it has a top degree component I could integrate it over the manifold so the question is what can we say about the small partition function which is a function so it's a function on the Lie algebra and just from the fact that alpha was equivariant form it follows that this function

**[00:06:04–00:06:42]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

depends only on the conjugacy class of phi. So it's because, so I'm of course, I'm assuming here that there are no boundary terms. So in the simple case, let me just assume that the manifold has no boundary or that if there is a boundary, then alpha of phi decays sufficiently fast. This is actually more the case for our problem. So then there is a remarkable fact.

**[00:06:44–00:07:11]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

First observed by Dutch mathematicians Duistermaat and Heckman in a completely different form. So Duistermaat and Heckman were interested in the study of symplectic quotients and they were following the homology class of the symplectic form on the reduced, on the symplectic quotient, so something which I talked a little bit about.

**[00:07:11–00:07:39]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

And so they were interested in how this cohomology class depends on the parameter like zeta in the level of the moment map. So if you change the level of the moment map for the abelian reduction, you get symplectic manifolds with varying symplectic form. And so what Duistermaat and Heckman observed was that the cohomology class was linear in this parameter from that.

**[00:07:39–00:08:22]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

you could derive the following remarkable fact that for the symplectic manifold with the U(1) action or the torus action so now if V is the vector field which generates this action and the Hamiltonian because it comes with the Hamiltonian H then Duistermaat–Heckman the observation about the cohomology class of the reduced symplectic form led to the following

**[00:08:22–00:09:46]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

remarkable formula that the integral over the manifold with respect to the symplectic volume form of the exponential of the negative of the Hamiltonian is equal to the sum over the critical points so the fixed points of the of the U(1) action e to the negative the value of the Hamiltonian at such point divided by beta to the power m so M is the half of the dimension of my symplectic manifold and here you have a product of integers which you compute by linearizing the U(1) action on the tangent space to your manifold M at the fixed point P and so this so if you have a

**[00:09:48–00:10:20]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

The group action on the manifold, and this group preserves a point, then you can linearize this group action, and so you will get the representation of your group on the tangent space, and so that would mean that this tangent space will split as a sum of irreducible representations of U(1), so you know the group of rotations has, its irreducible representations are two real dimensional, and so they look like rotations of a two-dimensional plane,

**[00:10:20–00:11:05]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

The only difference between different representations is the rate of rotation. And so the representations are classified by a choice of an integer. So this integer tells you how many times you make the rotation of the plane as you make the whole rotation on the group. And so there are these local integers, which, let me call them Ws. They're called weights.

**[00:11:14–00:11:44]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

So something which is, okay, we'll actually skip it. So there is some issue with this choice of the sign of those weights. It has to do with the choice of orientation. So the symplectic form gives you a way of arranging things. So you could say that one vector is first and the second vector is the second if the value of the symplectic form on the pair of vectors is positive. So that gives you a way for arranging things. And so the claim is that

**[00:11:44–00:12:20]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

All you need to do, you just need to sum over all fixed points. And at each fixed point, you need to do some local computation involving these weights. So this, of course, assumes that the points are isolated. So if your group acts with them, so in general, it might have fixed submanifolds, then the formula is slightly more complicated.

**[00:12:21–00:12:50]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

So what was interesting from the physics point of view was that this was an example of a WKB formula, because you can view, you can look at this, so if you think of beta as being the, maybe if you make beta imaginary, this formula is completely analytical beta, so if I make it imaginary, it looks like you're computing an oscillating integral, and on the right-hand side, what you see are exactly the points where the phase of this oscillating integral is stationary.

**[00:12:50–00:13:30]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

In usual, in this typical situation, when you evaluate the oscillating integrals, you'll get, so this is the sum over stationary points, but then, so then indeed there is a contribution of the stationary point, and there is the square root of the determinant of the matrix of second derivatives, 1 over h-bar, this sum.

**[00:13:31–00:14:34]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

question about the choice of the branch of the square root but then there is an infinite series of corrections in h-bar and this series is usually is not convergent so it's in a asymptotic series so next week you will hear yet another review about how to resum the series if possible but so the fact So what is observed by Duistermaat and Heckman is that there are situations where you have an integral of exactly this form, but there are no corrections beyond this one loop term. So this is called one loop, and these are high loop corrections. So Duistermaat and Heckman observed this fact. They actually had a more general claim. So the more general claim is you can have the action of not a single circle, but a torus.

**[00:14:34–00:15:05]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

So then you have not one vector field, but a bunch of vector fields. So then here you would have not one temperature, but many temperatures or fugacities or chemical potentials. And so this formula will become even more interesting, but it will still have this exact WKB flavor.

**[00:15:12–00:16:13]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

So the point is that this denominator is built out of integers multiplied by the chemical potential. So the denominator is not always an integer, but it's an integral linear function of the parameters in exponential. So then came Sir Michael Atiyah and Bott, I think, and they recognized that what the was an example of localization and equivariant cohomology. And so this is what, so this is how to reformulate the claim. The formulation is the following, that the object that Duistermaat and Heckman are integrating is actually exponential. So you see this omega to the power m divided by m factorial, it's a term in the expansion of the exponential of omega.

**[00:16:13–00:17:28]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

the only term which you need to integrate because that you need to integrate the top degree form so this whole thing can be repackaged in this form and then you can interpret the vector beta 1 beta r as the element of the Lie algebra of the torus U(1) to the r so this is my phi and so what we want to So the observation is that this combination of the symplectic form, which is a form plus something linear in phi times the Hamiltonians, is actually the equivariantly closed form. So it's U(1) to the R. The only thing maybe is I need to change the sign. So remember, the equivariant differential is the sum of d plus i_V.

**[00:17:28–00:18:15]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

But what is V sub phi? This is precisely the sum beta. So these are my elementary, so these are vector fields which generate the individual circle actions. So if I apply this operator to this inhomogeneous differential form, which is just an example of an equivariant form of degree 2, so there are several things.

**[00:18:21–00:18:54]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

And there is minus beta. So in the first line, D kills omega because we're on the symplectic manifold. So it acts on the Hamiltonians, produces differentials of Hamiltonians. On the second line, there is a term linear in beta, which is the contraction of vector field with the symplectic form.

**[00:18:54–00:19:36]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

And then the last term is zero because the contraction of vector fields with the function is zero. So you cannot lower a degree below zero. And this is zero because this is the definition of the Hamiltonian. So this is my line here. So Duistermaat–Heckman formula is an example of such an integral. And so what I see here in both proof is that this formula holds for general equivariantly closed forms. And in fact,

**[00:19:37–00:20:47]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

In the case where a group which doesn't have to be a compact group or doesn't have to be a nonabelian group acts on your manifold, you choose maximal torus, so this choice of phi, so phi defines a maximal torus inside the group. How does it define it? It defines it using Hermann Weyl's argument, namely if you take the The one parametric subgroup, which is generated by phi, so this, so when s belongs to r, this actually densely fills a torus inside the group. Just think about, take a general anti-Hermitian matrix of size 2x2 with zero trace, and think about its exponential with an arbitrary coefficient, so there is a specific

**[00:20:47–00:21:26]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

a abelian subgroup of the group SU , namely the subgroup of matrices which are diagonal in the basis where you diagonalize your original matrix. And so that's a specific torus which this element defines. Generically, of course, I'm assuming that this is a generic element. And so, so I T and both, Duistermaat–Heckman, I think double N.

**[00:21:26–00:22:01]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

So they tell you that this integral is equal to the sum over the fixed points of the torus action on the manifold, assuming these are points, not submanifolds. So what you need to do, you just evaluate. So you take the zero degree component of alpha. The tricky thing is that I'm integrating the top degree component of alpha, like here on the left-hand side.

**[00:22:01–00:22:35]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

So I had to expand the exponential to get a degree 2M differential form, but on the right-hand side in the numerator, I only see the zero degree component of alpha. So they talk to each other. And then here I have the similar product. Now it's the value of the weight of the ith weight of the linearization of the torus action on the tangent space. So again,

**[00:22:42–00:23:11]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

So here, these are the representations, the irreducible representations of the torus. They're also two-dimensional. So if you have a U(1) or U(1) to some power, the irreps of that group are always two-dimensional. The difference is that between U(1) or U(1) to the R is that the weights will be just R-dimensional vectors now.

**[00:23:12–00:24:20]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

And so they compare them with this element of the Lie algebra, phi, and get something linear on the Lie algebra with integral. So this is our component integral vector. That's it. So the thing to keep in mind is that this expression has signs. So it's unlike the steepest descent approximation where you keep the, when you only look at the value at the critical point with the minimal value of your function and exponential, here you keep all contributions, and some of them will come with positive and some of them will come with negative signs. So I will invite you to do this computation for the two-dimensional sphere, which has a U(1) action, just rotation around the vertical axis. The Hamiltonian will be just the function, the projection to the vertical axis.

**[00:24:21–00:25:17]** §2 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB · 正文

and you will see that the integral will be the sum of two terms, in fact the difference, something like that. So that gives you a way of computing integrals if you're lucky enough that your integrand is in equivariant form. But the job now is to classify the fixed points and to understand how the group action linearizes near those fixed points.


## §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点

**[00:25:19–00:26:16]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

So this is the equivariant form. So we could expect localization in the same material fashion. The trouble is that if I take the maximal torus, the T-fixed locus is not zero-dimensional. So roughly speaking, this locus of fixed points consists of the configurations

**[00:26:25–00:27:21]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

So it's roughly the k-th symmetric product of R4. So it's a space of configurations of k points. It is slightly more complicated than just symmetric product. It's the so-called Hilbert scheme of points. But this is a minor detail. The point is that it's a space with dimensionality and with complicated normal bundle. So the direct use of the fixed point formula is not possible. You need to have a version of the formula with the invariant sub-manifolds. And so that's a messy business. But the trick is that maybe you can find a larger group which acts on this space with isolated points.

**[00:27:21–00:28:50]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

compute this integral as a function of phi for the larger group and then if you'd like you can take a limit so trick so if M so if there are maybe two groups acting on your manifold so compute compute the the integral by fixed points of larger torus and then try to take a limit when the the parameter for the additional group is sent to zero. So try to compute Z of phi in this way. So find the larger group with isolated fixed points, and then if you don't need this larger group, just send the corresponding parameter to zero. In this example, the analogous trick would be to say that if you want to compute the volume of the sphere,

**[00:28:50–00:29:36]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

First compute its equivariant volume with its exponential factor and then send beta to zero. Then the contribution of each term will be singular, but in the sum, the singularities will cancel. And you'll get an interesting relation between the volume of the sphere and its heights, the heights of its north and south poles. So, yes. This is what I said. It's a space. Yes, yes. It's a submanifold, yes. It's a space of point-like instantons.

**[00:29:45–00:30:33]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

Not R4, not. It's a submanifold of this moduli space of instantons. So it's a point, a particular point of that space is a configuration of K points on R4, the centers of the instantons. So, in the language of the matrices B1, B2, I, and J, roughly speaking, J is 0 for this locus, I is almost 0, and B1 and B2 are essentially, so B1 and B2 commute, so if you could diagonalize them, then the joint eigenvalues would be a collection of K points on C2, and that's roughly what this space parameterizes.

**[00:30:41–00:31:14]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

I mean, it's a bit, okay, it's a bit, I mean, I simplified. So actually, this fixed locus splits into the branches labeled by the partitions of K as a sum of N integers, and then this is actually the disjoint union of all partitions of K into sum of K parts, N parts.

**[00:31:14–00:31:54]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

and then you have the product of Hilbert schemes of K1, K2, KN points on C2. So this is the exact mathematical statement. So this is the fixed point locus. This is always... Well, if K equals to zero, it's zero-dimensional. So some of these parts could be zero. I mean, K1 could be zero. But the sum has to be K. So, yeah, it is always... The dimension is 2K. Complex dimension is 2K.

**[00:32:04–00:33:16]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

No, there is no canonical way to design H. It's the art to find such an H. So we will find such an H for our problem. So we are lucky to be working on the space R4, which has a lot of interesting symmetries. And so the symmetry which we want to use, which is preserved by the deformation taking the The original instantons to this Gieseker–Nakajima moduli space is the group U(2) of rotations. So this is going to be my group H. So this is the group which preserves a particular complex structure. So you see I had to fix the complex structure on R4. So what is the choice? What selected this complex structure is actually the choice of the deformation parameter.

**[00:33:16–00:33:57]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

So in general, you can deform these ADHM equations by vector in R3. That's the equations you can study. But you can always rotate this vector by the ordinary rotation of R4 to make it point in one particular direction. Let's say it points in the third direction. So that gives a specific complex structure.

**[00:33:57–00:34:47]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

So the choice of this complex structure breaks the general rotation group to the group U(2). So this is the group which acts on Z1 and Z2 by general transformations. So it's a matrix alpha, beta, gamma, delta, which is in U(2). So it's a unitary, but not necessarily with the unit determinant. And so that's the group which we'll be using for the further reduction of the set of fixed points.

**[00:34:47–00:35:23]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

So this is for the torus of the gauge group, and now inside this space there is a smaller subspace, which now is zero-dimensional, which are the fixed points of the combined action of the group of constant gauge transformations, in fact the maximal torus of that group, and the group of rotations preserving complex structure, in fact the maximal torus of that group.

**[00:35:23–00:36:20]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

So the maximal torus, so once again, in our case, G is U(N), H is U(2), so these are rotations, and so the maximal torus of this group acts by just phase rotations of the two coordinate functions. So geometrically, just take R4, split it as an orthogonal sum of two planes, and just do independent rotations in those planes.

**[00:36:20–00:37:57]** §3 从 Hilbert 概形固定点到扩大环面：N 个 Young 图作为不动点 · 构造

So what are the fixed points? The fixed points are now, so instead of the union over a single partition of K into N parts, now we will have a more sophisticated set of N partitions, N Young diagrams, such that the sizes sum up to K. And so these guys are points, so this is for mathematically oriented part of the audience, so these are points, so these are just points, they are isolated points, so these are special, so the picture I drew yesterday was that, so the modulus space of instantons looks like a cone from the outside, but then this deformation replaces the conical singularity by kind of a smooth part,


## §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学

**[00:37:57–00:38:44]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

and then on the smooth part you have a bunch of special points and so each of these points is something like that now to maybe remove the veil of mystery let me give you a little bit more information about those fixed points so after all so remember what we are doing so we need to solve the ADHM equations so find the matrices

**[00:39:02–00:40:16]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

So the solutions of those equations would give you the whole moduli space, but now we want special solutions. Special solutions are such that given an element A, which is the element of the Lie algebra of the group So the maximal torus of the group U(N) is a group of diagonal matrices. Its Lie algebra is n-dimensional vector space. I complexify, so I get n-dimensional complex vector space. And so the parameter, an element of this Lie algebra is just an n-tuple of complex numbers. And so the second argument, so this is my additional trick. So something which I introduced to

**[00:40:16–00:40:49]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

regularize maybe or simplify the fact that instead of integrating over those complicated spaces, I want to sum over the isolated points. And so since this is something I introduced as a kind of regularization parameter, I chose to call it epsilon. And this epsilon is actually two numbers. So this comes from the maximal torus of the group of rotations of four-dimensional Euclidean space.

**[00:40:49–00:42:19]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

the quadruple b1, b2, i, and j such that the infinitesimal or actually finite transformation with those parameters can be undone by compensating group element and I'm so I'm going to cheat a little bit and just I will not be solving this equation it's hard to solve it I will replace it by the stability condition. So you will quote some result which is not too difficult to understand if you like gradient flows, but let me just quote it. So solving this equation, this is equivalent to saying that for any subspace K prime inside K such that the image

**[00:42:20–00:43:46]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

of I. Remember, I was the map from N to K, and J was the opposite map, and B1 and B2 were operators in K. So if the subspace is such that the image of N is contained in it, and it is invariant under the action of B1 and B2, then it follows that K' is either equals to 0 or No, it is, okay, so it's properly, so it follows a key, prime is equal to k. So this is called stability, and so instead of solving this equation with positive parameters zeta, you can just try to check that this stability condition is satisfied, so it's equivalent. And so I will be now only concerned with solving the first equation, imposing stability and imposing the invariance under the

**[00:43:46–00:44:14]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

transformations generated by A and epsilon. The payoff is now my conditions do not involve daggers. So everything is formulated in terms of complex holomorphic data. So now what about I? So I, so this is where I usually make a mistake.

**[00:44:29–00:45:42]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

So the left-hand side shows how my matrices B1, B2, I, and J transform under the exponentiation, under the action of the exponent of the algebra elements. So under the general group transformation from my global group. And the right-hand side says that the result can be undone by symmetry transformation. So it means that if you can find such G, for every A and epsilon, then your quadruple B1, B2, I, J corresponds to a fixed point, a fixed point of the maximal torus, which is the product of TG and TH. And so it means that at the fixed point, you have a representation. So you see, for every A and epsilon, I have an assignment of the group element, and this assignment is kind of...

**[00:45:42–00:46:57]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

is a homomorphism, so if I multiply it by a number, well, if I rescale my epsilon and A, the corresponding Gs will multiply, so it means that the K-space, remember I had this K-dimensional space, is a representation of the torus. It's a general story. So if you work on the space, which itself is a quotient of something by a symmetry group, and you have a group action on this quotient, then the fixed points of the group action on the quotient correspond to the representations of the symmetry group into the group you're quotient by. So I have a homomorphism from T to GL(K).

**[00:46:57–00:48:23]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

and since it's a abelian group it means that this space will split as a sum of irreps which are one complex dimensional and so that means that K splits first of all as a sum of N subspaces which are eigenspaces for individual U(1) to the N so K So I will say that each of the A acts on Ki by a multiplication by each of the Ai. And then further, so usually I use this, call this the index alpha. And this K alpha further splits, so this is one-dimensional now. So this subspace K alpha ij, it is acted on by the epsilon by, so this is the eigenvalue.

**[00:48:23–00:49:17]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

So these are the eigenvalues. And the question is, so the only, what remains is to figure out what are the allowed values of I and J in this decomposition. And so this is a little bit of work, but which I don't have time to go through here. I'll just state the answer. So the answer is that the fixed points are in one-to-one correspondence with the collections of N Young diagrams.

**[00:49:18–00:50:41]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

lambda alpha is a picture like that and so let's introduce let's use coordinates on the diagram so each so little squares now it's a good time to use the chalk so each yellow square gives rise to a vector so it's a vector and this is the vector which So if I spend, if I multiply it by C, this is my subspace K alpha IJ. So this is the alpha here, I is the row number, so I is the row number, so it goes from 1 and continues, and J is a column number. So the way this space K is arranged and the way the operators B1 and B2 act,

**[00:50:42–00:52:00]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

simply, actually it's kind of simple, so in terms of the actual matrices, so J actually is zero for these solutions, I takes the vector, so it takes the vector, the basis vector in the n-dimensional space in the basis where A is diagonal and sends it to the the box number 1 1 inside the partition lambda alpha so that's the way the operator i acts so i just sends the basis vector alpha into this box and then b1 takes the box so this is the alpha so takes this box alpha ij

**[00:52:00–00:53:33]** §4 ADHM 不动点方程、稳定性条件与 Young 图的组合学 · 构造

and sends it to the box alpha i plus 1 j if this box is present or to zero. So for example, if my partition has this form, then B1, then the operator B1 will have the Jordan block form. So it maps this vector to this vector, this vector to this vector, this vector to this vector, this vector to this vector here and this is to zero. So this is the way B1 acts, and B2 sends the box with coordinates alpha ij to the box with coordinates alpha ij plus 1, if lambda alpha contains it, and to 0 otherwise. So in this example, B2 sends everything to 0. So B2 is simply 0, B1 is non-zero, it's a Jordan block of length


## §5 瞬子配分函数：切空间特征标与 plethystic 指数

**[00:53:35–00:55:05]** §5 瞬子配分函数：切空间特征标与 plethystic 指数 · 定理

6. Okay, so this is the combinatorics of the space of fixed points, and so that leads to the formula, so the final formula for this part of the story, for the instanton partition function, which is a function of A, epsilon, and lambda, which is the sum over simply all So, n-tuples of partitions. I just remind you that Young diagram is a picture for partition of an integer, which is called the size of the partition, which is a total number, the number of squares. And the partition is by the, so usually we write it as the sum over i, lambda i, so i is the

**[00:55:05–00:55:37]** §5 瞬子配分函数：切空间特征标与 plethystic 指数 · 定理

row number, and lambda i is the number of squares in the row. So this is what we partition. We're partitioning the total number of squares into the sum of the numbers which represent the number of squares in the row. Of course, there is a symmetry between the rows and columns, so there is a transposed partition when you count columns, not the rows. And then, according to the

**[00:55:38–00:56:55]** §5 瞬子配分函数：切空间特征标与 plethystic 指数 · 定理

so okay so with this lambda factor to the power the size of the partition lambda alpha so this is just the factor lambda to the power 2k N rewritten in this way so that's an easy part the difficult part is the product of weights so what we need to write here is the The product of those, so this is some linear function of A alphas, epsilon 1 and epsilon 2, and the total number of these linear functions is the dimension of the moduli space, it's a complex dimension of the moduli space, which is 2k N. So I explained to you what is the fixed point,

**[00:56:55–00:58:21]** §5 瞬子配分函数：切空间特征标与 plethystic 指数 · 定理

in terms of the matrices B1, B2, I, and J. But then the further work is to compute the linearization of the story section on the tangent space. So we need to linearize on the tangent space to the moduli space. And this is the space of the kind of variations of my matrices, which solve The linearized version of the equations, right, so delta B1B2 plus B1 delta B2 plus delta IJ, well, this is fortunately zero, plus I delta J, which is not zero, equals to zero, modulo symmetries. So among the variations, there are such that can be obtained by a local gauge transformation, so modular

**[00:58:21–00:59:32]** §5 瞬子配分函数：切空间特征标与 plethystic 指数 · 定理

solutions of this equation of the form psi v1, psi v2, minus psi i for any k by k matrix psi. So this is the vector space. This is the tangent space. So it's a kernel. of the linearization of the equations, modulo the image of the linearization of the symmetries. And what we need to do, we need to know how the torus acts on that quotient space. And then, so that will give us the linear functions, the weights, which we'll put in denominator. So this can be done. And the result is most...

**[00:59:32–00:59:59]** §5 瞬子配分函数：切空间特征标与 plethystic 指数 · 定理

So the convenient way of packaging the result uses the language of plethystic exponents. So this is something which you might use anyway. So these linear functions, remember I called them the weights.

**[01:00:07–01:02:07]** §5 瞬子配分函数：切空间特征标与 plethystic 指数 · 定理

So here I need to compute the product of some linear functions. But I first compute the sum of exponentials of those linear functions. And so this will be called wi of n epsilon. So it's some character. So this is called the character. And well, it turns out it has a pretty complex expression where K, where N is just the sum of exponentials of A's, and K is the character, so K, it's a character form of what I just described in terms of the way the operators B act. So K is the sum, so Q1 is e to the epsilon 1, Q2 is epsilon 2, and the rule is that

**[01:02:07–01:02:36]** §5 瞬子配分函数：切空间特征标与 plethystic 指数 · 定理

So I gave you the formula for N and K, and star means A goes to negative A, epsilon goes to negative epsilon. So K star is the same expression with all these guys' negatives. So the remarkable thing is that when you open the brackets, there are lots of cancellations. So the way it's written, this is an expression which has pluses and minuses.

**[01:02:37–01:03:20]** §5 瞬子配分函数：切空间特征标与 plethystic 指数 · 定理

But when you open brackets and do the cancellations, you'll get only pluses. And that's a reflection of the smoothness of this moduli space. And so now, if you have an expression for the sum of exponentials, how to get it to the product of those things? Well, this is what the plethystic exponent does for you. So let me just use it as a definition. Now, if you play this game,


## §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT

**[01:03:21–01:04:02]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

You'll notice that even this expression, which I said was compact, can be further compactified if you use the following object. So this is the so-called virtual character. So to compute it, you need to multiply k by exponential of epsilon 1, 1 minus exponential epsilon 1, y minus exponential epsilon 2. So what does this thing does?

**[01:04:02–01:05:10]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

So for every, so remember K is the, it's the sum over all boxes of the type alpha ij, and there is something which is, so this thing exponential is called the content of the box. So C of the box is just A alpha plus epsilon 1 i minus 1 plus epsilon 2 j minus 1. So it just counts, so it's just some, if you like, I have the total number K of little squares, which I have organized into N-Yang diagrams. But now if I apply this content function, so content, then they become spread as points on the complex plane. So I have a point, let's say A1, and maybe A1 plus epsilon 1.

**[01:05:10–01:06:37]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

A1 plus epsilon 2, and maybe here A2, and maybe here AN. So this is an example of the configuration of points I will get by taking the totality of my squares in my Young diagrams and just mapping them on the complex plane by evaluating the contents. So now if I apply this functor, I'll get many cancellations and the result is that this is going to give me a difference of two things. So what are these things? So these are the things which the yellow guys are the guys which can be added to my two Young diagrams. So here I try to draw Young diagrams at some angle.

**[01:06:39–01:07:11]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

And so for a given Young diagram, there is a certain number of boxes I can add at the corners to make it grow so that the new object will again be a Young diagram. How many such boxes your diagram has depends on its shape. So some diagrams have many boxes which can be added, like this one with many wiggles, or others have very few, like this one, a single row.

**[01:07:12–01:07:59]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

There's only two boxes which can be added, single column, a single row as well. And then there's a dual object, the boxes which can be removed, the corner boxes which can be removed from the diagram. I will draw them as pink. So this combination is a kind of a more economical way of enclosing the shape of the configuration of Young diagrams.

**[01:08:00–01:08:33]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

by keeping only the things which can be added or can be removed. And so there is an exactly difference of, for each Young diagram, the number of boxes which you can add is one greater than the number of boxes you can remove. So there are exactly N terms, like net, the net difference is N, and that's this N here. So it turns out that the most economical way of writing this partition function

**[01:08:33–01:09:44]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

is by saying that you just evaluate the plethystic exponential of S S^*. So S depends on the configuration. So N is, in a sense, S corresponding to the empty set. So when nothing is here, S is just N. And so here I have some numerator. Well, you need to multiply this by its conjugate. Conjugate means, again, that you change the sign of these contents. And then you divide by denominator, and you're supposed to expand in the power series. So this is, in general, it's an infinite series. And so I didn't give you the rule for

**[01:09:44–01:10:27]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

Converting infinite sums of exponentials into products. But here, actually, the series will be finite because this term will cancel the infinite part. So this is exactly what I wrote there. But here is where my story, again, I'm kind of using the fact that I don't have much time to explain. This is actually a very interesting aspect of the story that the full partition function

**[01:10:28–01:10:58]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

So if you carefully set up the computation of gauge theory path integral for over fields living on R4, and you are careful about boundary conditions of infinity, there is a perturbative contribution which I mentioned yesterday. So coming from the actual doing the Feynman diagram computation, one loop Feynman diagram computation, which is present even for zero instanton sector.

**[01:10:59–01:11:50]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

and that contribution will exactly cancel this term so the full partition function is equal to the product of Z perturbative times Z instanton and it has a simpler form than the instanton partition function so it is just where this now involves lambda to the power which contains the so k is the sum

**[01:11:55–01:12:25]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

So it is a classical prefactor, which let's just view it as added by hand. In fact, it's not added by hand, it's derived. So what do I mean by the plethystic exponential applied to a general expression of build out of exponents of As and Epsilons? Well, this is given by Zeta.

**[01:12:26–01:13:44]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

regularized, it's actually some kind of determinant, infinite dimension determinant, and it's easiest to define using zeta regularization, so E of this expression, exponential, together with this prefactor, let me just define this whole thing, so it's lambda to the power minus s, gamma function of s, integral from 0 to infinity, dt over t, t to the s, e to the minus minus t epsilon 1, e to the minus minus t epsilon 2, so you see what I did here, I replaced the denominator by, so I replaced e to the minus

**[01:13:45–01:14:33]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

epsilon 1 in one of these terms in denominator by e to minus t epsilon 1 so I'm just rescaling I'm just rescaling all my parameters so s when a goes to t a epsilon goes to t epsilon times another s when a goes to negative t a and epsilon goes to negative t epsilon so you write this as a bunch of exponentials some difference of exponentials for each exponential you need to find the contour so it could be from zero to infinity it could be from zero to negative infinity so depending on on the sign and then you just have this denominator so this the game is the usual game when

**[01:14:33–01:15:06]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

for S, which has the real part large enough, this integral will be convergent, it will define an analytic function of S, maybe with meromorphic function, and so then you analytically continue to 0 and compute its derivative at 0, so the gamma function has a pole, 1 over gamma function has a 0, but there might be a pole coming from this integral, and so the whole thing, so this

**[01:15:06–01:16:11]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

becomes a ratio product or ratio of the so-called double gamma functions or Barnes gamma functions so the ordinary gamma function so ordinary gamma solves the functional equation and can be sometimes computed as an integral right when x is

**[01:16:15–01:17:27]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

So if real part of X is positive, then there is a convergent integral which defines it, but this formula defines it everywhere. It can also be viewed as a regularized product over all non-negative integers. And so typically, gamma functions show up in localization formulas in two-dimensional theories where you're The weights, the tangent spaces to the fixed points of the spaces you integrate over correspond to holomorphic functions in one complex dimension, so holomorphic functions on the disk. Now, here we are in, so this is typical in two dimensions. Here we are in four dimensions, so here typically we have to take

**[01:17:28–01:18:56]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

products over all homomorphic functions on complex plane. And so product over ij greater than equal to 1 of expressions of that form, this is what the double gamma function does. And so it solves the, so if you think of this as a first order difference equation, then the Barnes function solves the second order difference equation with two steps. So this is what the partition functions of gauge theories, of supersymmetric gauge theories in four dimensions will give rise to, typically. Remarkably, these functions were used by Dorn, Otto, Zamolodchikov, and Zamolodchikov in expressing the three-point function of Liouville.

**[01:18:59–01:19:30]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

theory in two dimensions. And so for the reason which is still mysterious for two-dimensional conformal field theories, these Barnes' gamma functions show up in more or less in every computation in non-rational conformal field theory in two dimensions, even though the natural home is four-dimensional holomorphic theories.

**[01:19:31–01:20:41]** §6 内容函数、S_± 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT · 定理

and so this is the beginning of the BPS CFT correspondence so it's an observation which is now 22 years old that certain computations in supersymmetric theories in four dimensions and sometimes lifted to five and six dimensions so computations involving the so-called BPS sector so operators which are annihilated by some supercharge turned out to be equal to correlation functions of conformal blocks of two-dimensional conformal field theories or maybe the Q-deformations. And so this is the one illustration of this principle. Okay, so in the remaining time, now that I have this compact way of writing formulas, I want to tell you quickly how we can generalize it. So this was done for the...


## §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线

**[01:20:41–01:22:10]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

pure Yang-Mills theory, so pure U(N) N=2 theory, but I promised you to have a class of theories in which, so the whole playground where many things can be computed and derived, actually maybe not, sorry, I actually need to define for you an observable, so something which we can, so this was an expression for the partition function, but My goal was to compute some correlation functions, not just the partition function. And so what are the observables that we can explore? S depends on lambda, right? Yeah, yeah. So let me just repeat that S star of lambda is S lambda when A is replaced to minus A epsilon replaced by minus epsilon. So observables. So we want to study the observables.

**[01:22:10–01:23:34]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

When we discussed the Q operator, we discussed that there were local observables associated with invariant polynomials into which we substitute the scalar sigma. Now, well, I snuck up on you this rotational symmetry. So what I did to my gauge theory was actually deform it in such a way that the Q differential became the So this was before epsilon was introduced. So now when epsilon is non-zero, what it means is that my Q supercharge is now deformed. And so the way it acts, it slightly changes things. So introduce the vector field in spacetime now, which corresponds to the rotation with parameters epsilon 1 and epsilon 2. So this epsilon 1 times Z1.

**[01:23:50–01:24:14]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

So I want to deform my theory in such a way that the supercharge, which it is invariant under, takes into account the equivariance with respect to the rotations. And so that's what the changes, it changes the way my fields are acted upon.

**[01:24:26–01:25:03]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

So if you look closely, you will see that now this Q epsilon operator is the equivariant differential, de Rham differential with respect to both gauge transformations and space-time rotations. So now the novelty is now that the gauge invariant functions of sigma are no longer Q invariant unless they are inserted at the fixed point of rotation.

**[01:25:10–01:25:41]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

So it is 0 only at x equals to 0. So once I introduced my parameter epsilon, I gained the computational power, so I managed to compute the integral without doing integration by reducing it to summation, but now the class of observables I can study is slightly reduced. It is actually not reduced because remember we said that in the first lecture we observed that

**[01:25:41–01:26:09]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

Yes, you can insert this local observable at every point, but it doesn't matter at which point you insert because the change in the position doesn't change the expectation value. So you might as well insert them all at the origin, at the fixed point of rotation. So this is allowed. So we should be able to compute the expectation values of observables associated with invariant functions inserted at the origin.

**[01:26:09–01:26:46]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

The question is, is there an effective way to do that? So it turns out that the nice observable to work with is a kind of a generating function of all invariant polynomials. So I will call it y of x. So this x has now a different meaning. So this x will be complex number. And so this is, I will put it in quote marks, it's a determinant of x minus sigma.

**[01:26:46–01:27:26]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

is a field in adjoint representation, so it's just the n-by-n matrix. So what do you do with n-by-n matrix? You compute its characteristic polynomial, and x is the argument of that polynomial. I will put it in quote marks, so I will define it actually as the generated function of the single trace operators.

**[01:27:26–01:28:21]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

For the ordinary matrix, so if sigma were an ordinary n-by-n matrix, then you could, you, it's an easy exercise to resum the series, you will actually get the polynomial, so the determinant which I just erased. But as a local operator, In gauge theory, so trace of sigma to the L is now, it's an operator, so there's some randomness there. And so the products of those traces do not obey the same relations the ordinary products of ordinary matrices obey. And so the expectation value of Y of X need not be a polynomial of X.

**[01:28:21–01:29:11]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

and what it is, so I will just quote the answer, so expectation value of Y of X, a normalized expectation value, so it's a sum over the same lambdas as the partition function, so the same weight, let me call this whole thing Z lambda of A epsilon lambda, so it's Z lambda A epsilon lambda, and here it's a product over white guys,

**[01:29:19–01:30:46]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

in S plus of lambda and the product over the pink guys in denominator x minus epsilon 1 minus epsilon 2 minus the content of the pink guy so it's a rational function of degree n but it's a rational function so it has poles at the locations of at the contents of the removable corners of the diagram. So the higher instanton charge, the more poles this expression will develop. So it is kind of an amazing fact that you can cancel those poles by finding a clever combination of those observables. So for the pure, so again for pure N=2 U(N) super Yang–Mills, the expectation value

**[01:30:46–01:31:34]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

of the following observable has no poles in X. Therefore, it is a degree N polynomial. And so this is the beginning of the story which explains and drives the so-called Seiberg–Witten geometry. So this is quantum Seiberg–Witten geometry. So it's double quantum.

**[01:31:40–01:32:19]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

So what one can do, one can take carefully the limit epsilon to zero, which I promised we should be doing, and in that limit, one argues that this sum is dominated by one very large instanton charge, very large Young diagram, and then this expectation value becomes just an algebraic relation, and so this is the curve, this is the Seiberg–Witten curve.

**[01:32:21–01:32:41]** §7 可观测量的量子形变：Y(x)、qq-character 与 Seiberg–Witten 曲线 · 构造

which encodes the low energy effects of theory for the pure Yang-Mills. Okay, so I think I gave out too much for today, so let's take a break for tomorrow. Questions?


## §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状

**[01:32:47–01:33:18]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

Okay, so when you define this, the full partition function, you mentioned that there's a perturbative part. Yes. But I would imagine that the partition function for A equals to 2 super Yang–Mills is just the sum of the instanton sectors. So where does this perturbative part come from? So it's the overall factor, if you like. So it's already, you see it for the trivial instanton sector.

**[01:33:18–01:33:53]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

If lambda is empty, k equals to 0. So this is the integral over the fluctuations around the trivial gauge field, a equals to 0. So that's a ratio of determinants. It's a non-trivial ratio. And it depends on the value of the scalar in the vector multiplet, and it depends on the parameters epsilon. So this one way to see it in the language which I was trying to describe is the following.

**[01:33:54–01:34:33]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

So the trivial, so consider the space of all gauge fields, so for let's say P is trivial, so trivial instanton sector, so this is just the space of G-valued one forms on R4. Now think of them as kind of analytic one forms defined locally near the origin, so near X equals to 0.

**[01:34:35–01:35:09]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

So you can expand them in power series. So you have A mu, so A, yeah, A mu of X, but now let's just keep expanding. So I, I bar, J, J bar. Z1, I1, Z1 bar, I bar, Y1. So you have that, so you have fields which are labeled by many, many indices, right? So mu runs from 1 to 4, but I, I bar, J.

**[01:35:09–01:35:35]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

j-bar, go from 1 to infinity, so you have a, so it's like a 4-dimensional lattice times 4. So this is the space of fields. We still have the supersymmetry which tells us that we want to solve the equations F^+ = 0, so you can expand those equations also in power series.

**[01:35:35–01:36:50]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

and subtract the equations so subtract the number of components from the components subtract the equations also subtract gauge transformations and so what you will find that there is a difference so not everything is cancelled what is not cancelled are holomorphic gauge transformations so what remains holomorphic gauge transformations And so we need to, in this localization formula, we need to account for them, they will, they have weights. So a holomorphic gauge transformation generated by a function, which is a matrix-valued function with components alpha and beta, which depend on, depends on Z1 and Z2 holomorphically, so that would come with the weight A alpha minus A beta plus epsilon 1, let's say it's Z1. And so you need to take a product over all these guys.

**[01:36:54–01:37:28]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

And this is exactly the perturbative partition function. So if you look at that, so you can define this using the Barnes function. This is why gamma 2 shows up because it's this double product. And it will behave as exponential of 1 over epsilon 1 epsilon 2, the sum A alpha minus A beta squared, log A alpha minus A beta lambda minus 3 halves.

**[01:37:28–01:38:08]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

So here it's lambda UV, so it's a cut-off, there is a cut-off, which you need to, it's a divergent series, I mean divergent product, but then together with the bare coupling, which enters in this way, in this fashion, so tau naught with lambda UV will combine into the finite scale lambda, which I alluded to. So this is something which people have computed in the 80s, this is called the perturbative prepotential.

**[01:38:09–01:38:38]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

and so this log reflects the asymptotic freedom and if the physics the physical meaning of this log is that if you take U(N) gauge theory and expand it around an abelian background where the scalar in the vector multiplet breaks the gauge symmetry down to a maximal torus then you have a bunch of charged massive fields like W bosons so you have W bosons with indices alpha and beta

**[01:38:38–01:39:06]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

And since they are charged under the U(1) alpha and U(1) beta, the loops in which they can run, they will renormalize the gauge coupling. But they will do that until the energy level at which you measure things goes below the mass of W boson. So this is where the running stops. And so what you see here is the stopping point of the RG flow.

**[01:39:06–01:39:26]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

in the sector for the U(1) alpha and U(1) beta. Sorry, it's a complicated story. I mean, I just, I realize that I'm not giving you all the details. I'm just giving you glimpses of the story. Yes. Okay. Due to the time limit, one more question.

**[01:39:27–01:39:55]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

Yeah. At the end, you mentioned that there is some large, large Young diagram behind the story. So, does it relate it to the some limit shape theory of Young diagrams, for example, Vershik-Kerov or something like that? Yeah. So, this is a generalization. So, if, so, Vershik-Kerov limit shape is the case of N=1 of that theory, of that story.

**[01:39:56–01:40:26]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

and so it's a particular case when epsilon 1 is equal to negative epsilon 2 and N=1 then this is this 1970s story of Vershik–Kerov and Logan–Shepp so that then it's precisely the limit shape and this is this and so this Seiberg-Witten curve in this case is the algebraic curve behind the arc sine law of Vershik–Kerov so it's a kind of quick way of deriving the result

**[01:40:28–01:40:37]** §8 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状 · 题外

Okay, further questions can be posted during the coffee break. Let's thank Nikita again.
