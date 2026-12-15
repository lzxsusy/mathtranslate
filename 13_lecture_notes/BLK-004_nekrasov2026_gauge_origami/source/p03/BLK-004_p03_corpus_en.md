# Nikita Nekrasov, Pre-Strings 2026, Supersymmetric Gauge Theories, Localization, and Gauge Origami · 第 3 讲（3/5）— 英文转写

全讲时长 01:45:02（6302 s）；本文件覆盖 00:00:00–01:44:39。
英文为 faster-whisper large-v3 转写 + `BLK-004_p03_fixes.tsv` 纠错后的结果，
口语未做书面化改写。本课程为黑板讲座，无讲义页，故源码 `page`/`anchor` 留空，
`section` 指向 `notes_map.md` 的课程大纲；逐块元数据见 `alignment.jsonl`。


## §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量

**[00:00:00–00:00:52]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

Fall off the stage. I see some students that have already fallen off. So my lectures are doing a good job. Okay, so today we're talking about the moduli spaces of instantons. And so today I'm going to be talking about the specific gauge group, which will be the group U(N). And the number K will be the second Chern class we talked about yesterday. So it's an integer.

**[00:00:59–00:01:38]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

So this space, yesterday I defined it as the space of solutions to the anti-self-duality equations. So remember this is the projection of the curvature of a connection on the principal bundle P over spacetime manifold X. The space of self-dual forms defined using the metric.

**[00:01:38–00:02:54]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

on X. So for the purposes of, so there are different purposes. You can study this moduli space. So mathematicians started to produce invariants of four manifolds. And so for them, it's interesting to study them on compact four manifolds. But for physicists, we're interested, as physicists, we're interested in non-perturbative effects in quantum field theory and so the most interesting for manifold in that respect is actually the Euclidean space R4 so today x is going to be R4 and the metric is going to be just flat metric or it's a Weyl rescaled version so so the trick here is that the

**[00:02:54–00:04:23]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

The Hodge star, which acts on two forms, so when acting on two forms, this operation only depends on the conformal class of the metric. So there are other structures which are sensitive to the choice of sigma, and so there are slightly different versions of this definition depending on what sigma we choose. So in particular, One can study conformal compactification. So there is a four-dimensional sphere, the round sphere, as a topological space, it is just the space R4 with one point at it. So just like the two-dimensional sphere, you can imagine a two-dimensional sphere, and it's so put it on a plane, then there is a

**[00:04:23–00:04:55]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

stereographic projection, so to every point of the sphere except for the north pole, you associate a point on the plane by shooting a ray out of the northern pole through the point on the sphere, and it will hit your plane at some point. So every point on the plane will be mapped to a point on the sphere, one-to-one correspondence, except for the north pole. So this is the point which is added.

**[00:04:56–00:05:33]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

So if you take the flat metric on the plane and pull it back to the sphere, you'll get something singular, but you can repair that by using the rescale metric. So this formula works in any dimension, in 2 and in 4 in particular. So this is a smooth metric on the 4-sphere, and it's a conformal to the actually round sphere metric.

**[00:05:33–00:06:00]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

So if I'm just looking at this equation as a partial differential equation on the components of the gauge field connection A, locally I will not be able to tell you whether I'm sitting on R4 or on S4 because the conformal classes of the metrics are the same.

**[00:06:00–00:07:12]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

There is a way of course to tell up the space apart because this moduli space has a metric which descends from the metric on the space of all gauge fields so remember this was the space of connections on the bundle P and so this has a L2 metric which does depend on the scaling factor so that's the metric which so I'll just give you the norm the norm of the infinitesimal variation of a connection. So remember yesterday we discussed that connections were one forms defined on the total space of a principal bundle, and they had some invariance or equivalence properties with respect to the group action. So the variation of the connection, which is a kind of difference of two connections, so that was a, it's a one form which is horizontal.

**[00:07:12–00:08:18]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

So it's almost the basic form, so almost comes from X itself, but it still transforms in that adjoint representation as you move points around on the bundle. But if you take the, if you build something invariant, so something which is invariant under that adjoint action, for example, you can take the So the variation, act on it with the Hodge star, take a trace. So trace here means just the Killing form, and for the U(N), you can just take a trace in the natural representation. So this is something which is actually defined on x itself. So it's a well-defined full form, which you can integrate over x. And so now if you write this in components, this notation, the indices are i, j. So this is just...

**[00:08:18–00:09:01]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

So if you count the powers of sigma in this expression, so you have something like e to the, so e to the 2 sigma, so G is the determinant, so that will have e to the 8 sigma, square root will take it, make it into the 4 sigma, and inverse G has e to the minus 2 sigma, so there is e to the 2 sigma, integral g for x. So this is for the metric.

**[00:09:02–00:09:33]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

which I chose here. And so now you see that the metric on the space of gauge fields is really sensitive to the conformal scaling of the, the value scaling of the space-time metric. So certain modes which are normalizable on S4 will not be normalizable on R4 and vice versa. Now, so this was the metric, so this is kind of a flat metric, but it's a flat metric on the

**[00:09:33–00:10:07]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

On the infinite dimensional space of all connections, we want to do two things. We want to restrict it onto the space of connections solving the vanishing self-dual part of the curvature equation, and then we want to project it onto the quotient space. So all this, so once you, so this is kind of a nonlinear surface sitting inside the flat space.

**[00:10:07–00:10:38]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

So when you have something curved like a sphere, for example, sitting inside the Euclidean space, even though the ambient metric is flat, the induced metric is not. And so then there is also projection with respect to the group action. So this further complicates things. So the resulting space, M sub k, in general, has a highly non-trivial, highly curved metric.

**[00:10:38–00:11:11]** §1 瞬子模空间：反自对偶方程、R⁴/S⁴ 与 L² 度量 · 引子

And it would be impossible, I guess, to study it. I mean, to study it, you need to solve some nonlinear equations involving the projection. You needed to do the gauge fixing here, and so on and so forth. But sometimes there are shortcuts having to do with the additional symmetries of the problem.


## §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源

**[00:11:11–00:12:42]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

is nice because it has a complex structure. In fact, it has several complex structures. The technical term is hyperkähler. So it has a triplet of complex structures. So these are all operators. on R4 as on the vector space, but it's also, and having this, so if I take the flat metric, so let me just denote by G, G naught, the flat metric, so if I now substitute any of these complex structures into the flat metric, I will get something antisymmetric, so these are

**[00:12:45–00:14:17]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

I guess these are not just the operators which square to minus 1, they're also compatible with them. So this is actually a condition that I want them to be compatible with the metric in the sense that the so-defined bilinear forms are actually anti-symmetric. So what we did on the first lecture when we organized the coordinates of the Euclidean space into the 2x2 matrix, which I think was something like that. Maybe this is not the most, it's not the way which I want. So today I want to organize them slightly differently. Bear with me. I'll just change some signs. Yeah, I guess that will do. So imagine that I took these linear combinations of coordinates, so x1 plus ix2 and x3 plus ix4, I call them Z1.

**[00:14:17–00:16:14]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

Z2, so this is then Z2, Z1, minus Z1 bar, Z2 bar, so the first row would be the row of, the first column would be the column of coordinates which are holomorphic in the I complex structure, so now if I act on my vector so on my matrix with operator like I0-I so then this is not what I want to do so the exercise which I want to make is to say that the form Omega-I defined in this way will come out to be the standard Kähler form on C2

**[00:16:14–00:16:46]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

And instead of computing omega j and omega k themselves, just doing the rearrangement, so some SU rotation which will change my Z1, Z2 into the holomorphic coordinates and other complex structures, I will just tell you what will be the result of this computation if I combine them in this way. So from that, we can compute what omega j and omega k will be by taking real and imaginary parts of that.

**[00:16:47–00:17:47]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

So this structure on R4 induces this triplet of symplectic structures on the space of gauge fields. So now I can write. So here I'm not using Hodge star, just using the wedge product of forms. And so all this, so this triplet of forms is all, so these are, they are invariant.

**[00:17:49–00:18:42]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

So the triplet is invariant, and each form itself is invariant under the action of the gauge group, so the group of gauge transformations. So in classical mechanics, so recall something from classical mechanics. If you have a symplectic manifold, so the space with the closed 2-form, these are all closed 2-forms, obviously, because these are just those kind of constant forms on the

**[00:18:42–00:19:35]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

on the fine spaces. So if you have a symplectic manifold with an action of the group preserving the symplectic form, under small technical additional assumptions, this would imply that this action is generated by Hamiltonians, which can be arranged into a map of your manifold to the space dual to the Lie algebra of the symmetry group.

**[00:19:36–00:20:27]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

What it means is that in our notations from yesterday, so for every element of the Lie algebra, we have the vector field, and so remember these vector fields were supposed to commute like so, so the contraction of each vector field with the symplectic form is closed. So we use the, we use Cartan formula, and we use the fact that the two-form closed is closed.

**[00:20:29–00:21:11]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

And so the technical assumption is that it is actually exact. So assume knot homology at this stage. So mu sub psi is a function. It's a Hamiltonian which generates this particular vector field v sub psi. And this function is linear in psi. So we can combine them together into a single vector valued function on M.

**[00:21:11–00:22:19]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

so it's valued in the space of linear functions on Lie algebra so the construction in classical mechanics or is also known as symplectic geometry is to produce another manifold which is usually denoted as M double slash G by taking the zero level of this moment map and dividing it by the group action so there is another assumption which is called the lack of classical, the absence of classical anomaly, which I will also make, so it's another cohomology computation. So the second assumption, which is important, is that this property, which is the part of the symmetry structure, carries over to the Poisson brackets of the moment maps, namely, so if you compute

**[00:22:20–00:23:11]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

The Poisson brackets, it's just omega inverse, which is also the value of the symplectic form on the pair of the corresponding vector fields. So this is something which should be a Hamiltonian generating the vector field corresponding to the commutator of the algebra element xi1, xi2. So it is equal to the moment map evaluated on the commutator.

**[00:23:12–00:24:40]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

but there might be a constant-constant term because the Hamiltonians are defined up to constants and so my assumption is that you can change the definitions of your muse in such a way that this constant is absent so it's not always possible so it's also absence of certain cohomology so it's an assumption if this assumption is satisfied then the zero level of mu is invariant under the group action and you can take the quotient so the great fact about the instanton equations is that this space is a kind of a triple trifecta it's a triple version of of this construction where we take the moment maps and divide by the action of the group so what I

**[00:24:40–00:25:57]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

really set here was that I actually did what I did I actually computed for you the self-dual part of the curvature in those coordinates and identified identified with the moment maps for the gauge group action for for all these three symplectic forms so it's it was a little bit too fast but We don't have too much time, so let me just quote the results. So if you take the curvature, which, as we discussed in local trivialization, is a two-form, valued in the algebra, and now rewrite it, instead of using the real coordinates, x1, x2, x3, x4, use the holomorphic coordinates, z1, z2, then the self-dual part of the

**[00:25:57–00:26:31]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

of the curvature will organize into three components, which I can further organize into the, sometimes it's called the real component, and this is called the complex component. So being anti-self-dual, being an instanton, means that your curvature has these remarkable properties that it's, so F plus is equal to zero, means that F02, which is this guy,

**[00:26:38–00:28:09]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

is equal to zero, and F11, which has a priori, well, there are four components of one-one type, so this notation means how many dzs and how many dz bars your two-form has, so this is the part which is proportional to the Kähler form, so maybe I should write it like that, so solving undisturbed duality equations is the same thing as doing this triple symplectic quotient and there is a theorem proven by Hitchin, Roček, Lindström, and Karlhede saying that this quotient space also has a hyperkähler structure so that means that it has a triplet of of symplectic forms

**[00:28:10–00:28:40]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

and the triplet of complex structures such that they all come from one metric. So there is a metric and there is a triplet of complex structures, the same for J and K, and they are all compatible. And they are also covariantly constant. So in flat space, it was not needed, but for the general...

**[00:28:40–00:29:46]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

Manifold is what we want to impose. We want to impose that the complex structures are covariantly constant. So in dimension 4, real dimension 4, being hyperkähler means that you are Einstein. So it means that your metric actually solves Einstein equations. So it means that your manifold is a Calabi-Yau 2. So this can only happen when your manifold has dimension which is divisible by 4. So R4 was the simplest case. The space of gauge fields is a kind of infinite dimensional case, but also, as we discussed many times, the space of gauge fields has a functional dimension 4 because the gauge field has four components. Now, these spaces, which we want to explore, they are finite dimensional when things are, well,

**[00:29:48–00:30:30]** §2 超凯勒结构、三重辛商与 ADHM 定理的几何来源 · 构造

The boundary conditions are properly set. And so they will have dimension 4. Long and beautiful story about how people studied the spaces. I will have to cut many, many corners. So I will just explain to you what do we know about the space today for R4. And so today, so since R4 is non-compact, for this problem to be well-posed, we need to impose some boundary conditions. So we want to say that we want the gauge field to


## §3 无穷远处边界条件、瞬子数与扭量球

**[00:30:30–00:31:44]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

approach, flat connection, so it means, so practically just means that, so it approaches a gauge field which has the form G inverse DG for some function defined, so this is different G, let me call it H, so DH, for some function defined in the neighborhood of infinity, and then this number K, then can be traced to the topological properties of this function H. So if I'm sitting on R4, so my observation point goes to infinity, then the neighborhood of infinity, especially if I look at it from the point of view of the one-point compactification, from S4 point of view, so there is a three-sphere, so let's say large sphere,

**[00:31:49–00:32:18]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

And so what I want, I want my gauge field approach, so as X goes to infinity, approach something which is essentially R-independent, and as far as the X-dependence is concerned, it has this form, so where H is essentially the map from the 3-sphere to the group.

**[00:32:19–00:33:28]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

and so the so as a map from a three sphere to the group it has a topological characterization so a class a class it realizes in the third homotopy group of the group G so I think so if you now imagine that G itself is a group SU so if G were SU(2)(2) topologically SU is a three sphere so SU(2) is actually the space of all those axes whose norm is equal to 1. So remember, we had this identity. So if R is equal to 1, that means that I'm sitting on a 3-sphere, but that means from the point of view of this matrix that it's a unitary matrix. And so if G is SU , then you just have a map of a 3-sphere into 3-sphere, and this map has a winding number. So it turns out that for the simple Lie groups, you can embed an SU(2) into G.

**[00:33:28–00:34:36]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

by some homomorphism and that will exhaust essentially topology relevant for this at this level so this group is Z and so this winding number of the map of three-sphere to SU(2) which is also three sphere generalizes to the to any simple group and can be computed as an integral of a three sphere of properly normalized 3-form, so this is a left-right invariant 3-form on the group, so trace here, it's, I mean you can always take a trace in adjoint representation, this is not the minimal normalization, for the SU(N) you can just take a trace in the n-dimensional representation, so that would be the way to measure this number.

**[00:34:36–00:35:30]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

So we're studying the space of connections whose asymptotics at infinity is fixed to have that particular winding number of the pure gauge which the gauge field approaches and so that becomes the label K in my notation. This number So remember I said that on R4, because R4 is contractible, every G bundle is trivial, it could be trivialized, but once we impose this condition, you can actually extend your bundle to the bundle over the one-point compactification over S4, and over S4, not every bundle is trivial. So then this winding number becomes precisely there.

**[00:35:30–00:36:04]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

This pure gauge, this gauge of summation of infinity becomes precisely the transition function, the clutching function defining the bundle over S4. And so that's why this number will be the second Chern class of the extension of our bundle to the four-sphere. All right. Okay. So we have K and we have N in the gauge group. So what do we know about the space?

**[00:36:04–00:37:09]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

So the construction which I will present is a distillation of the construction which was built by many people starting with I think Mikhailov and Shabat and Mikhailov and Zakharov representation of these equations, so this being zero means that if you only look on your connection in antiholomorphic directions of spacetime, then you see that the curvature in those directions vanishes. So it looks like some zero curvature equation. And it turns out that this can be extended to not just the antiholomorphic directions in one complex structure, but you can use the fact that you have this triplet of complex structures. In fact, we have the whole two sphere.

**[00:37:09–00:37:55]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

which is now called the twistor sphere. Mainly, if you have a triplet of numbers ABC which define the point on the unit sphere in three dimensions, then this combination of the operators I, J, and K will define the complex structure because of the relations which are erased. In fact, so you can deduce the relations from this requirement.

**[00:37:55–00:38:35]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

So you have the whole two sphere worth of complex structures representative of the, so representative, so let me fix complex number U, maybe non-zero complex, well, actually complex number U. So instead of the coordinates Z1 and Z2, I will now define some combination like Z1 plus U Z2 bar.

**[00:38:36–00:39:21]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

and Z2 minus U1, U inverse Z1 bar. So you can maybe normalize it. Well, let me not, let me stay within holomorphic parameterization. So this complex U is in one-to-one correspondence with maybe U and if you allow U to go to infinity. So U parameterizes the sphere of complex structures.

**[00:39:22–00:40:14]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

And so if I call this Z1U, Z2U, then the claim is that the totality of these equations is equivalent to one equation, namely that the curvature in the directions Z1, U bar, Z2 bar vanishes for every U. And so this is the beginning of an integrability story, which led to the twistor program of Penrose.

**[00:40:14–00:41:37]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

and word, which led to the Atiyah–Drinfeld–Hitchin–Manin construction, which I'm going to present now. So the final construction is very simple. It's basically linear algebra. But it's nice to know there is some interesting algebraic geometry behind it and also some history. Yes. So rewrite this component of the curvature in terms of the some fixed complex structure and so this will eventually I mean I might be wrong with some coefficients but it's something like U FZ1 bar Z2 bar inverse sorry yeah maybe inverse plus FZ1 Z1 bar plus FZ2 Z2 bar plus U FZ1 Z2 so so the point is that

**[00:41:38–00:42:34]** §3 无穷远处边界条件、瞬子数与扭量球 · 定义

The 0-2 component of the curvature in the varying complex structure, if you expand it in this sphere, as you vary the point on the sphere, it will sweep a three-dimensional subspace, which is the space of all self-dual 2-forms. So roughly in organizing my coordinates into the running complex holomorphic coordinates, I use U and U inverse. So when you expand the curvature in powers of U, you'll see three structures, degree 1, degree minus 1, and degree 0. And the claim is that these are the three components which you have there, is the conjugate one, of course. So the construction which everything boils down to is the...


## §4 ADHM 构造：四元组、方程与 U(K) 商

**[00:42:35–00:43:13]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

study of linear operators acting between a couple of vector spaces. So we've, imagine, so we have, so we fixed numbers little k and n, and now I want to fix vector spaces. So fix, so these are complex vector spaces, and I will, so imagine that they have a Hermitian, Hermitian structure. So there is a Hermitian form on either of them.

**[00:43:14–00:43:48]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

So the modern way of denoting things is that this k-space will be denoted with a circle, and the n-space will be denoted with a square. And now we start drawing arrows. There are different schools of how you draw arrows, what picture do you get, but that's basically what we want to study. So these are vector spaces, but our goal is to study operators. So there is an operator I.

**[00:43:48–00:44:42]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

nothing to do with the complex structure I but unfortunately there are not so many letters so we are bound to have some redundancy so there are operators I and J which are just linear operators between the spaces and there are two operators which are called B1 and B2 well so they act so these are operators in K so there is some so in this way we can define kind of a finer dimensional model

**[00:44:43–00:45:23]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

of the space of gauge fields. So it's the space of quadruples, B1, B2, I, J, which is the cotangent bundle to the space of Hom, maybe from K to K plus N would be the most economical way of describing this space. It has complex dimension, so it's twice because of the cotangent bundle, K times (K+N).

**[00:45:25–00:46:29]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

So I and J are rectangular matrices of size K times N, and B1 and B2 are square matrices of the size K by K. So then Atiyah, Drinfeld, Hitchin, and Manin tell you you need to solve So not all operators are good, so we want to impose some constraints now. So these constraints organize into something similar to mu i and mu j and mu k. So I will write, this is going to be the commutator of V1 with V2 plus ij. So roughly speaking, what this sum is, you're trying to...

**[00:46:29–00:47:00]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

Explore all possible ways of getting from the space K following the arrows and coming back in just two steps. So one option is to enter, so leave K by J, you end up in N, then return by I. So this is this term, IJ. Another option is to leave by B2, return by B1, and the last option is leave by 1, return by B2.

**[00:47:00–00:47:31]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

For some reason, which of course is not justified just by the counting of paths, these routes are taken with the opposite signs. So if you like Pahammer symbols, maybe you can Pahammer contours. Sorry, not symbols. That might remind you of the Pahammer contour. But really, the reason to write things like that is that this is the Hamiltonian.

**[00:47:40–00:49:02]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

generating the action of the group GL(K) which is the natural symmetry of the space so it acts by sending B1, B2, I, J so G is just any invertible matrix acting in the k-space and so it's a Hamiltonian written with respect to the holomorphic symplectic form Omega J plus Omega K which is trace delta B1 delta B2 plus trace delta I delta J. So this commutator, the minus sign between B1, B2 and B2, B1 is because of the symplectic form here. So I chose some ordering who is 1, who is 2. So, okay, so what we want, we want to impose this condition and then we want...

**[00:49:02–00:49:38]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

either to divide by the action of the group GL(K), which is a complex group. And again, I'm cutting some corners. It's a bit trickier. So instead of dividing by that group, we impose one more condition, which uses the Hermitian form. In other words, uses the real symplectic form, Omega I, which is trace delta B1, delta B1 dagger, delta B2 dagger.

**[00:49:55–00:50:33]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

So this form, omega i, is not invariant under the general linear transformations because I have here dagger, and dagger is not respected by this formula, but it is invariant under the subgroup of unitary operators. So they will preserve this form, and the action of this subgroup is generated by the real moment map, which is the final

**[00:50:39–00:51:37]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

ADHM equation. So the claim of this gentleman is that by solving these equations up to the action of the group U(K), we'll get the moduli space of framed instantons, which is the same space except that we divide by the reduced version of the gauge group.

**[00:51:38–00:52:54]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

So these are the gauge transformations which approach one at infinity. So one reason why one should impose this condition that the gauge transformations when we use are trivial at infinity, approach the unity at infinity sufficiently fast, is the fact that we want to use the flat metric on on X in defining the metric on the space of gauge fields. And so for that, so if you have a gauge transformation which does not approach, which is not trivial to infinity, then the norm of the corresponding change of the gauge field will diverge. So we want to restrict that. So there is one trouble, problem with this. Of course, mathematicians are

**[00:52:54–00:54:04]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

more precise and so the statement is that not every point, not every solution to these equations this and this equals to zero actually corresponds to a non-singular instanton gauge field so one so you need to delete some bad solutions for example the zero matrices, so when everything is equal to zero, B and I and J equals to zero, obviously solves these equations, and so these are bad solutions, they don't correspond to non-singular gauge fields, so I forgot the proper term, let me just call it proper, so proper means trivial stabilizer, you see I'm going to divide by U(K), right, so I'm

**[00:54:04–00:55:09]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

dividing by those transformations, and I only want to keep those solutions of the ADHM equations, B1, B2, I, J, for which there is no, so the stabilizer is what preserves this, so G is an stabilizer if this is equal to B1, B2, I, and J, so stabilizer is 0 means stabilizer is equal to 1, identity, so this The solution which I quoted when b1 and b2 and i and j equal to 0 has a very large stabilizer. The whole group is a stabilizer of the solution, so it's not good. There are other solutions where, for example, if you take i and j equals to 0, then you can have solutions with b1, b2 non-zero. For example, when b1 and b2 are normal matrices,

**[00:55:09–00:55:33]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

and which commute with each other, so they can be all simultaneously diagonalized. Then, so this will define an interesting locus in the space of solutions of this equation, but that locus will have a stabilizer, namely the group of diagonal matrices which commute with diagonal matrices. And so it's, again, not...

**[00:55:35–00:56:15]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

So again, we're supposed not to take those. So it means that the proper space is obtained by solving equations and then deleting some bad solutions and then taking the quotient. And so that's the moduli space of solutions of anti-self-duality equations. And this is, in principle, what the path integral we were discussing localizes onto.

**[00:56:16–00:57:40]** §4 ADHM 构造：四元组、方程与 U(K) 商 · 构造

the integral over all fields A, Psi, Chi, Eta, Sigma, Sigma bar, e to the minus S, with gauge fixing, understood, and so this will become the sum over the instanton charges, some parameter, so some version of the, so remember this S, So the action we had was a sum of two terms. So there was an integral of a four observable constructed out of the quadratic Casimir and something Q-exact. So the Q-exact part we play with, so the answer does not depend on the details on the parameters hidden inside the Q-exact part, but the four observable


## §5 瞬子展开、单圈行列式与重整化标度

**[00:57:40–00:58:50]** §5 瞬子展开、单圈行列式与重整化标度 · 构造

persists, and so what it will give us, it will give us some expression which, if I normalize things properly, will be e to the 2 pi i τ_0 k, where τ_0 was the parameter of the ultraviolet Lagrangian, the complexified gauge coupling, and then there is an integral over the, over these moduli spaces which we just described, so it's a framed moduli space which inherits. So there are two things which come with this evaluation. So remember I said that when I play with the parameters of psi, so one of the parameters was e_0 squared. So when I send this parameter e_0 to 0, the measure was highly peaked near the locus of anti-self-dual connections.

**[00:58:50–00:59:25]** §5 瞬子展开、单圈行列式与重整化标度 · 构造

Well, there is still an integral over the kind of fluctuations around this locus. So this is the moduli space of instantons, but there are also fluctuations. And so the fact that I could take the limit where this coupling constant goes to zero without changing the answer still leaves us with some one-loop contributions.

**[00:59:27–00:59:59]** §5 瞬子展开、单圈行列式与重整化标度 · 构造

So they, formally speaking, they're independent of the coupling, so that's why we cannot rule them out. And because of the problem is still infinite dimensional, in principle, there is some regularization to be done. So there is some divergence, actually, coming from the fact that, well, we're dealing with infinite dimensional integrals, and this divergence is regularized. So if we're doing...

**[00:59:59–01:01:11]** §5 瞬子展开、单圈行列式与重整化标度 · 构造

things in the N=2 super Yang-Mills. This divergence will lead to the renormalization of the parameter τ_0, which I put in the original Lagrangian by the powers of the ultraviolet cutoff parameter, which comes from evaluating this integral. And the result is that, so for pure N=2 super Yang-Mills, The power of the ultraviolet cutoff will be not, well, it will be a specific number, which depends on the gauge group, which for SU(N) will be 2N. And so then, the more or less standard renormalization procedure tells us that we need to adjust this bare parameter tau in such a way that as we remove the cutoff, this combination of the cutoff and the bare coupling remain constant.

**[01:01:11–01:02:17]** §5 瞬子展开、单圈行列式与重整化标度 · 构造

remain finite. And so this defines the actual parameter of the theory, the infrared scale, which conventionally is called lambda, so lambda has dimension of mass. So this discussion can be made maybe more rigorous and at least nicer looking if instead of the pure N=2 theory, which is, as gauge theory is asymptotically free, I start with an N=4 theory which has a vanishing beta function for the gauge coupling in the ultraviolet. So if I start with N=2 theory, sorry, with N=4 theory or N=2 theory with additional matter, then

**[01:02:17–01:03:16]** §5 瞬子展开、单圈行列式与重整化标度 · 构造

Those fluctuations, the determinants, the computation of the determinants of fluctuations will have no cut-off dependence. It will give rise to finite contribution and then this effective mass scale of the N=2 theory will be generated by playing with the well-defined parameters of the perturbation from N=4 theory down to N=2, like mass terms or Yeah, mass terms and the gauge couplings. But at this point, so let's just trust me, so this is what the whole mystery of quantum field theory will essentially combine to, just one scale which multiplies the contributions of different instanton charges. The only interesting fact is that this scale

**[01:03:16–01:04:40]** §5 瞬子展开、单圈行列式与重整化标度 · 构造

So the degree, the power of the scale depends on the instanton charge. And this number is nothing but the dimension of the space. Sorry, probably I want to have 4K here. No, 2K, sorry. Yeah, that's right. This is the complex dimension of the space. So remember, A had dimension 2K times K plus N. So I've imposed 3 times K squared real equations, and I'm dividing by the K square real dimensional group, so this is in complex units, this is 2K times K plus N minus one half 3K squared plus K squared, so this counting, so what this says is that I have a power of cutoff for every complex dimension

**[01:04:40–01:05:11]** §5 瞬子展开、单圈行列式与重整化标度 · 构造

of this moduli space. So in some sense, this cutoff contribution or this effective scale contribution comes from the comparing the normalizations of the zero modes on the moduli space and the original normalizations of the field modes in my path integral using the metric which I start with. Okay, but now what is it that we integrate over this frame moduli space of instantons?


## §6 等变微分形式、等变上同调与局域化测度

**[01:05:11–01:06:06]** §6 等变微分形式、等变上同调与局域化测度 · 定义

it is an untrivial differential form which we in principle can extract from the action which I wrote and I will write it for you now in the following way so D so I need to explain two ingredients what is this letter D and what is this lambda so D is equivariant

**[01:06:11–01:06:50]** §6 等变微分形式、等变上同调与局域化测度 · 定义

de Rham differential. So it's a covariant respect to certain symmetry group. So what is the symmetry group? It's the copy of the gauge group, just finite dimensional group, acting on my space M. So G, which is U(N), in fact, SU(N), acts. Why does it act? Well, because, see, my space was defined in terms of the operators acting between vector spaces.

**[01:06:50–01:07:36]** §6 等变微分形式、等变上同调与局域化测度 · 定义

and I use the symmetry of one vector space to define my space so I perform some quotient with respect to it but that space I put in square because I didn't want to quotient by the symmetry acting on that node but it still acts and so and so this so my equations the equations which I'm solving are invariant under the under those transformations so they generate some non-trivial

**[01:07:37–01:08:45]** §6 等变微分形式、等变上同调与局域化测度 · 定义

Now if you have a space with a group action, remember we had this, so we have the operator D which acts on the space of differential forms, and we also have the operator of contraction with the vector field for every vector field, but now Since I have a group action, so I have the vector field for every element of the Lie algebra, so I could try to combine them into a linear combination. Of course, it will depend on xi, so now I will explain how to make this xi dependence meaningful. But before I do that, so let's just explore what this operator does.

**[01:08:45–01:09:59]** §6 等变微分形式、等变上同调与局域化测度 · 定义

It does something crazy to the degree of the differential forms it acts on because this guy raises the degree, this guy lowers the degree, but at least it changes the parity, so both terms have the same parity, and then it doesn't square to zero. Square is the Lie derivative with respect to V sub xi. So there is a way to fix both issues by changing the space on which this operator acts so let's be a little bit more abstract for just one blackboard so go back to the general case of the manifold and the G action so we have a homomorphism from the Lie algebra to vector fields so what we want to do, we want to define now a new space which will be called the space of equivariant

**[01:10:00–01:10:38]** §6 等变微分形式、等变上同调与局域化测度 · 定义

G-equivariant differential forms. So this will be the functions on the Lie algebra valued in differential forms which are G-equivariant. So the group G acts here in the adjoint representation. It acts here by pullbacks. And so I want to look at all functions, so all maps from the Lie algebra.

**[01:10:38–01:11:28]** §6 等变微分形式、等变上同调与局域化测度 · 定义

the space of differential forms which commute with the group action. So the objects here are the functions on the Lie algebra so that for every element of the Lie algebra you have an ordinary differential form and the requirement is that if I apply my adjoint transformation to my Lie algebra element this is the same thing as to apply pullback with respect to the group element

**[01:11:28–01:13:00]** §6 等变微分形式、等变上同调与局域化测度 · 定义

So take a pullback of the differential form on M. In other words, if you remember the identification of the space of differential forms with functions on the super manifold ΠTM, then this is just the space of the functions on ΠTM cross the Lie algebra divided by the group. So in other words, this is the space of G invariant functions on this product supermanifold. So this is a finite dimensional model for something that topologists study, which is the ordinary differential forms on the product of the manifold times the total space of a classifying bundle, but we don't need that, so it's too international. Okay, so now on that space, my operation D becomes more meaningful if I, sorry, if I extend the grading. So now I want to define the grading on that space.

**[01:13:00–01:14:00]** §6 等变微分形式、等变上同调与局域化测度 · 定义

So you want action. So the grading will be now a combination of the action on G by scaling and the usual degree of the form on M. So it's a sum. So the rule is that the dependence on G is worth twice as much as degree on M. So let me give you an example. So let's take as an example.

**[01:14:00–01:14:45]** §6 等变微分形式、等变上同调与局域化测度 · 定义

the group U(1) and as a space let's take R^2 with coordinates x and y and so that's U(1) acting by just usual rotation so dx dy is U(1) invariant thank you yes so it is U(1) invariant therefore it belongs to this space xi so xi is the linear function

**[01:14:51–01:15:24]** §6 等变微分形式、等变上同调与局域化测度 · 定义

on the Lie algebra of U is adjoint invariant, well because the adjoint action is trivial, the group is abelian, so it's also, so they are both equivariant forms of degree 2, so this is because it's an ordinary 2 form, and this is because it's a linear function, so linear function is worth 2 degrees, the quadratic function will be worth 4 degrees.

**[01:15:29–01:16:34]** §6 等变微分形式、等变上同调与局域化测度 · 定义

So now D is understood as follows. So D acting on alpha evaluated on the Lie algebra element xi is the ordinary D applied to the evaluation of alpha on xi, is an ordinary differential form, plus the contraction of V corresponding to xi with alpha evaluated on xi. So now both terms raise the degree by one because this just raises the differential form degree and this term lowers the differential form degree by one because it's a contraction but there is an extra power of xi coming from V which is worth two so that's why so that's why this operator raises degree by one and so it has a chance of being the analog of Dirac differential now what about the square so the square is the Lie derivative with respect to xi

**[01:16:34–01:17:14]** §6 等变微分形式、等变上同调与局域化测度 · 定义

But because of this condition, if you look at the infinitesimal version of this condition, you will see that actually the Lie derivative with respect to V with xi as a parameter annihilates every alpha of xi. So if you take Lie derivative with respect to another Lie algebra element, this is not zero, but the same xi gives you zero, therefore d squares to zero.

**[01:17:21–01:18:01]** §6 等变微分形式、等变上同调与局域化测度 · 定义

and so one can define the new version of cohomology theory so the so-called equivariant cohomology and that's an interesting extension of the ordinary cohomology which in the case where the group G acts on the manifold freely so without stabilizers will just compute for you the cohomology of the quotient space but if the group action is not free then it gives you more information

**[01:18:03–01:18:57]** §6 等变微分形式、等变上同调与局域化测度 · 定义

So you can ask, where does this come from? Okay, yeah, sorry, I should say what is lambda. So what is lambda? Remember that this moduli space MKN came with a dowry, came with a metric, comes with metric, which in the original presentation came from this flat metric on the space of gauge fields, then there was restriction and quotient.

**[01:18:57–01:20:05]** §6 等变微分形式、等变上同调与局域化测度 · 定义

it turns out remarkably that the same metric you can get by starting with the flat metric on the space of matrices and also restrict and take a quotient so it is closer to you know to being computable but still rather complicated in general but nevertheless it exists and so given the metric and the group action you can define 1 form, which is almost a connection form, but it is not quite. So let me fix an element of the Lie algebra of the group U(N), which I will call sigma bar, for the reason which will be clear later. I'd call it A bar, actually. And from now on, I will assume, I will call psi, from psi I will go to the parameter A, also in the Lie algebra of U(N), change of notation.

**[01:20:13–01:20:42]** §6 等变微分形式、等变上同调与局域化测度 · 定义

So my D differential is the usual de Rham plus the contraction with the vector field generated by the parameter A in the Lie algebra of U(N). And lambda is the one form which is obtained by taking the metric, substituting into the metric the vector field corresponding to the parameter A bar to different from A. So this is the metric G on the moduli space.

**[01:20:44–01:21:21]** §6 等变微分形式、等变上同调与局域化测度 · 定义

and so this lambda for given a bar is just the one form on the moduli space just differential one form remember when we were discussing the principal bundles so principal bundles are manifolds where the group acts freely and on principal bundles we are looking for connection forms so connection forms was a one form varied in the Lie algebra such that the contraction of the vector field generating the group action

**[01:21:21–01:22:23]** §6 等变微分形式、等变上同调与局域化测度 · 定义

returns the Lie algebra with the connection form returns the Lie algebra element this vector will correspond to well this one form lambda is close to that but it's not quite because it's not normalized in this way so lambda can be called the pre-connection so in order to qualify for so sometimes you can produce connection out of the pre-connection if the If the group action is free, so then you can normalize this one from lambda by dividing it by the multiplying by the metric, induced metric, so that will give you a connection. But that will be singular if the vector fields have zero somewhere. So this is well defined in general situation. And this is what we find when we do the careful analysis

**[01:22:23–01:23:42]** §6 等变微分形式、等变上同调与局域化测度 · 定义

of this action expanded around the instanton configuration. So now what is this exponential of d? So d is applied to lambda, gives me an equivariant form of degree 2, but as a differential form, it is actually a homogeneous object. So d lambda, so it is the usual d, which is a 2 form, plus now a function, which is the metric norm, metric scalar product of the vector field VA with the vector field VA bar. So this is a function, and this is the two-form. So this exponential is essentially e to the minus the norm squared of the vector field times the two-form raised to the maximal power, which is 2 times KN.

**[01:23:42–01:24:18]** §6 等变微分形式、等变上同调与局域化测度 · 定义

And so this is power, it's the same power as the power of the infrared scale or the ultraviolet cutoff. So you can kind of guess that this power of cutoff came from the normalization of this two-form lambda. Okay, so this starts looking like something which can be now analyzed maybe in using five-dimensional mathematics.

**[01:24:18–01:24:52]** §6 等变微分形式、等变上同调与局域化测度 · 定义

because it's a five-dimensional space, it's a usual differential form, we just need to integrate, compute the integral. And one nice thing is that we have two parameters, this integral depends on A and A bar, but the structure of the, so there is a differential here, actually shows that if I vary A bar, at least if I vary A bar without spoiling the convergence of this integral,

**[01:24:52–01:25:20]** §6 等变微分形式、等变上同调与局域化测度 · 定义

The answer doesn't change. So this answer should be holomorphic, or maybe meromorphic, but at least it's analytic in A. Depends on A, but does not depend on A bar. So A enters the structure of the differential, A bar is just an auxiliary parameter which enters the structure of the stress net lambda, depends on A bar of this one form.


## §7 无穷远不动点、Uhlenbeck 与 Gieseker–Nakajima 紧化

**[01:25:20–01:25:49]** §7 无穷远不动点、Uhlenbeck 与 Gieseker–Nakajima 紧化 · 定理

So this is like a five dimensional analog of this general, of this infinite dimensional construction when there was this operator Q and something called gauge fermion. So it is needed to make things well defined, but the details of that are not that important, as long as things are convergent. So you can try to ask, okay, what will happen if I send a bar to infinity? Then again, I might expect the same localization.

**[01:25:49–01:26:52]** §7 无穷远不动点、Uhlenbeck 与 Gieseker–Nakajima 紧化 · 定理

as we had before, but now it's localization on this five-dimensional space. So maybe I will further simplify my life by exploring where this measure will be picked at. And so this measure will be picked at the fixed points of this global symmetry action. But these fixed points are precisely outside my moduli space because you see what what does it mean to be fixed point it means roughly speaking that if I rotate i and j by h this guy is equivalent up to the transformations we are dividing by so well you can guess that basically it will amount to i and j being zero

**[01:26:53–01:27:58]** §7 无穷远不动点、Uhlenbeck 与 Gieseker–Nakajima 紧化 · 定理

which is exactly what we had to delete from the moduli space according per ADHM instruction so it's a so it's an interesting situation where you have an integral over some space the space is non-compact so there is a corner or the apex of a cone so you can see it's a kind of a conical space there is a group action so this is my my group action and The fixed point or fixed points, plural, are at infinity, so somewhere outside the actual space. So the measure of integration is kind of picked near these points which are not in our moduli space. So it's very tempting to add them and so to say that, okay, let's just forget about what

**[01:27:58–01:28:32]** §7 无穷远不动点、Uhlenbeck 与 Gieseker–Nakajima 紧化 · 定理

Wise man told us, let's just take all solutions of those equations and integrate this form over this whole space of solutions. And in fact, there were wise people, men and women, who said that, well, there is actually some meaning to relaxing this condition and adding extra points to the moduli space. And this actually can be done on any form manifold.

**[01:28:33–01:29:35]** §7 无穷远不动点、Uhlenbeck 与 Gieseker–Nakajima 紧化 · 定理

And nowadays this goes under the name of Uhlenbeck compactification. And so what it does, it does, it adds, defines the moduli space MKN. So X is just R4 in our case. So it just means that take all solutions of moment map equations and divide by the action of the group U(K). So forget about this proper, proper condition.

**[01:29:35–01:29:57]** §7 无穷远不动点、Uhlenbeck 与 Gieseker–Nakajima 紧化 · 定理

Physically, what it means is that a sequence of instanton solutions may construct a sequence of instanton solutions for which the density of action density

**[01:30:03–01:31:27]** §7 无穷远不动点、Uhlenbeck 与 Gieseker–Nakajima 紧化 · 定理

will converge to a delta function, or maybe to a collection of delta functions. And so the Uhlenbeck's theorem says that you can perform local gauge transformations around those points so that the gauge field outside will converge to a smooth gauge field of a lower instanton charge. And so there is a meaning in which, so you can adjoin such configurations which remember about the positions of those delta functions to the moduli space and so this is what you will get. So the result is that our integral will be localized to the vicinity of this, the lowest dimension stratum which consists of the point-like instantons only, so these are the, so this should be the integral over the

**[01:31:27–01:32:40]** §7 无穷远不动点、Uhlenbeck 与 Gieseker–Nakajima 紧化 · 定理

case symmetric power of R4 of some determinants of something. Unfortunately, this is not a reliable formula because the neighborhood of this strut, so this is not a smooth locus. So first of all, this space is not smooth. It has singularities. And the neighborhood of this locus is not smooth. So you cannot linearize the the group action and to reduce everything to determinants which would be the one loop computation and so this is why I invented the trick which uses yet another compactification which is bigger, larger and with this smoother compactification you actually get a collection of isolated smooth fixed points so this compactification is called Gieseker

**[01:32:44–01:33:27]** §7 无穷远不动点、Uhlenbeck 与 Gieseker–Nakajima 紧化 · 定理

Nakajima compactification, and the way it's defined is by modifying these equations. So instead of solving the equations that moment maps are equal to zero, you introduce a real number, let's say positive real number, and solve, instead of this equation, you now solve this equation. So now, the matrices simply cannot vanish. See, if they wanted to vanish, then

**[01:33:27–01:33:55]** §7 无穷远不动点、Uhlenbeck 与 Gieseker–Nakajima 紧化 · 定理

The right-hand side would be zero, but it is not zero. And so it kind of resolves some of the issues which I've been alluding to. It took some time to, so of course, it did not invent this compactification because the names suggest that, so Gieseker introduced this compactification for the general.

**[01:33:55–01:35:02]** §7 无穷远不动点、Uhlenbeck 与 Gieseker–Nakajima 紧化 · 定理

for the four manifolds which are complex surfaces, so it comes from complex structure, and Nakajima understood that this compactification works in the case of R4 in this way, so what we found with Albert Schwarz almost 30 years ago, that this compactification can be interpreted as parameterizing the honest solutions of instanton equations except that an underlying space time is no longer a commutative manifold. So this is, this will parameterize instantons on non-commutative R4. So this parameter Zeta measures how the coordinates on space are non-commutative. Okay, so let's, we'll continue tomorrow with the, so given this nice compactification, this integral will now actually become a sum over


## §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义

**[01:35:02–01:35:34]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

of local contributions. And so tomorrow we'll compute them and do the analysis. Thank you. Questions? I have two questions. So one is when you write your path integral in terms of instanton sectors, is it clear how this generalizes when you have observables like quantum lines?

**[01:35:34–01:36:00]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

Magnetic lines and so on. Sorry, I couldn't hear you. Sorry, I'll say it again. When you have Wilson line observables in your path integral. When I have, sorry, what? Wilson lines. Wilson lines, ah. Is it clear how that splits into instanton sectors and generalizes exponential minus d lambda? So unfortunately, Wilson lines are not Q-closed. So I will not be able to tell you anything about Wilson lines.

**[01:36:00–01:36:35]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

The only Q-closed observables we could construct so far, so they are built out of the field sigma, so we can study gauge invariant functions, things like trace sigma to the k, the expectation values, or something which is built out of the curvature and the fermion psi, so this is what we can work with.

**[01:36:35–01:37:00]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

Okay, thank you. So Wilson lines, I mean, of course, they are interesting observables, but with this method, I wouldn't be able to tell you anything. Thanks. And the second question I had was, you mentioned you need a lack of classical anomalies so that you can quotient the space of connections.

**[01:37:00–01:37:24]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

Unrelated to that, if you want to put like spin structures on, there's cohomological obstructions to things like that. So is there any kind of obstruction theory on X that tells you you can't have a classical anomaly? Or how do you know if there's a classical anomaly? So this classical anomaly has more to do with boundaries than with...

**[01:37:24–01:38:23]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

The bulk structure of the manifold. So those will show up if x has a boundary. So then there are boundary corrections, boundary terms in the moment map, and those are abstracted. So then, so usually you want to, I mean, part of the reason why we divide by the group of gauge is to avoid that, but you can relax this condition, you can study things on manifolds with boundary, but then not all gauge transformations would be allowed to act on the boundary. Thank you. Is there a small question? So, can you remind me what's the physical, like, meaning of the IJ and B1, B2?

**[01:38:25–01:38:56]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

So I, J, and K are the complex structures. I mean the B1, B2, and I. Oh, in the HM construction. Oh, okay. I mean, so as I said, Wilson lines are hard to study, but there is something maybe related to that. So namely, imagine that you look at the Dirac operator, like Weyl-Dirac operator, in the instanton background. So we are...

**[01:38:56–01:40:09]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

looking at the sections of the spin bundle coupled to the to some vector bundle associated with the bundle P so it could be choose a representation of the group so for our group SU(N) I'll just choose the defining n-dimensional representation so then there is a Dirac operator which is defined pretty much using this X trick. So we just organize now the derivatives. So the covariant, so the covariant derivative, I'm maybe inventing things slightly, but you will get the picture. So I organized the covariant derivatives in the 2x2 matrix. And so this 2x2 will be the S plus and S minus.

**[01:40:12–01:40:43]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

Remember two-dimensional spin representations we talked about in the first and second lecture. So if A is an instanton gauge field, then, well, if this bundle comes from a bundle with non-trivial topology, then this operator has an index. There is a difference between the dimension of its kernel and the kernel of the conjugate operator, which acts in the other way.

**[01:40:43–01:41:15]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

And for instanton gauge fields, actually, it has only kernel, but no cokernel. So then the space K actually is just the space of L2 zero modes of this operator. So I'm looking not at all sections, but L2 sections. L2 is important because I'm working on non-compact space. And so then, so if psi is a spinor which solves this equation,

**[01:41:19–01:41:48]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

Then, remember that A was supposed to go to a pure gauge at infinity. So that means that at infinity, this equation would look like, up to a gauge summation, it will look like an ordinary Dirac equation, when x goes to infinity. And Dirac equation, of course, implies Laplace equation, so each component of the spinor will have to be harmonic at infinity.

**[01:41:48–01:43:02]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

Now harmonic functions start as, so there is a harmonic function 1 over R squared, but it's not L2, because it's square is 1 over R to the 4th, the integral diverges. So for this to be L2, it has to be a dipole, has to be a dipole moment, so something like X divided by R cubed, and so there is a, so this is X slash, and so there will be a So I and J essentially show up as the asymptotics of this spinor at infinity. X goes to, R goes to infinity at the fourth. This is, so that's the meaning of these I and J matrices. And the B1 and B2 are simply the projected space-time coordinates. So B1, B2.

**[01:43:02–01:43:38]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

I'll write them schematically. So you take the space of solutions, you choose, so you can act on this space by multiplication by coordinates. Once you multiply a spinor by a coordinate function, it will no longer solve Dirac equation, but you can project, you can do orthogonal projection onto the space of solutions of Dirac equations. So this is what this side diagram means. And so that way you get an operation.

**[01:43:38–01:44:03]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

on the space K. So the multiplications by coordinates commute when you work on the big space of all spinors, but once you project on the subspace, they no longer commute. The remarkable thing is that the failure to commute comes from this asymptotic behavior. And so this is what the ADHM equations say. They say that...

**[01:44:03–01:44:36]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

The commutator will be 1 and be 2. It's almost zero. It's just IJ. And the same for these guys. Thank you. This was done by Corrigan and Goddard. Okay, we can postpone further questions to the coffee break. Let's thank Nikita. If you haven't registered yet, there is a name tag and a signing sheet, so please do that. And we will come back at 3, 15 minutes break, 3 p.m.

**[01:44:37–01:44:39]** §8 问答：Wilson 圈、经典反常与 ADHM 数据的物理意义 · 题外

for synonyms of action.
