# Nick Sheridan, IAS 2013, Lectures on Homological Mirror Symmetry · 第 2 讲（2/11）— 英文转写

全讲时长 01:31:25（5485 s）；本文件覆盖 00:00:16–01:31:21。
英文为 faster-whisper large-v3 转写 + `BLK-003_p02_fixes.tsv` 纠错后的结果，
口语未做书面化改写。本课程为黑板讲座，无讲义页，故源码 `page`/`anchor` 留空，
`section` 指向 `notes_map.md` 的课程大纲；逐块元数据见 `alignment.jsonl`。


## §1 开场与课程安排

**[00:00:16–00:01:42]** §1 开场与课程安排 · 题外

okay so thank you so today I'm going to start talking about what the closed string invariants are before we get on to the the open string invariants that are the main subject of the course but I'll probably spend at least well at least one and a half talks maybe two on on this so you know If I don't, when we finally meet them later, it will seem like we've put the cart before the horse, so it's best to do it now. Okay, so first let me tell you what structure we're going to try to see in the closed string invariants part of the structure. So Gerstenhaber algebra is a graded vector space together with, yes,


## §2 闭弦不变量的 Gerstenhaber 代数结构

**[00:01:42–00:02:35]** §2 闭弦不变量的 Gerstenhaber 代数结构 · 正文

Well, actually, in some versions it will have different grading groups. Let me leave it just as graded. We'll have different ground fields. We'll see the ground field later in this talk, and we'll see why we're forced to use that ground field. So we'll have a graded associative algebra structure, which is supercommutative.

**[00:02:35–00:04:27]** §2 闭弦不变量的 Gerstenhaber 代数结构 · 正文

with respect to the grading. It's also going to have a super Lie algebra structure, so a Lie bracket, and actually for that, it turns out you need to shift the grading by one, and these are compatible in the sense that bracket with any element A is a derivation of the product, the algebra structure for NEA. Sorry? Here? It means the, so the usual anti-commutativity of Lie bracket is actually up to some Koszul type signs, similarly with the Jacobi identity. Yes. It's, there's like one sign difference, yes. Yeah. It's...

**[00:04:29–00:05:07]** §2 闭弦不变量的 Gerstenhaber 代数结构 · 正文

No, you don't have a Z mod 7 gradient. There are, but basically, okay, the grading, as far as we'll be concerned, is Z or Z mod 2n, although other things come up in this context. Okay, so this is the algebraic structure that the part of the closed string invariants we will be looking at will have.

**[00:05:07–00:05:54]** §2 闭弦不变量的 Gerstenhaber 代数结构 · 正文

So I just wanted to say that at the start so that, you know, if you're not so into looking at complicated moduli spaces of holomorphic curves, you know, you have faith that something interesting will come out at the end of it. But today we will probably only see the associative algebra part of this structure. Okay. Oh, and, yeah, so I put this here to advertise Tim Perutz's talk on Friday because...


## §3 闭弦 A 模型与 J-全纯曲线模空间

**[00:05:55–00:06:30]** §3 闭弦 A 模型与 J-全纯曲线模空间 · 正文

So part of the subject matter of that talk will be our joint work about this process of getting the closed string A model out of the open string A model. So, you know, if you're interested you can go have a look at that. Okay, but now let me tell you what the closed string A model is. And I'm going to follow this really excellent set of lecture notes from Denis Auroux's graduate course on

**[00:06:30–00:07:22]** §3 闭弦 A 模型与 J-全纯曲线模空间 · 正文

mirror symmetry, which are available on his website. Okay, so recall that A models had to do with symplectic invariance. So let M omega be a symplectic manifold. So this meant omega was a two-form closed non-degenerate. Let J be an almost complex structure on M.

**[00:07:32–00:08:19]** §3 闭弦 A 模型与 J-全纯曲线模空间 · 正文

So the almost is because it's only a complex structure on the tangent bundle, it's not integrable, so we don't have local holomorphic coordinates. We say J is compatible with our symplectic form if when we combine them we get a Riemannian metric. And so to define our closed string A model, we're going to need to make a choice of such J, but space of such...

**[00:08:21–00:10:25]** §3 闭弦 A 模型与 J-全纯曲线模空间 · 正文

almost complex structures, is contractible. So somehow this choice doesn't matter very much. So of course this is very different from making a choice of integrable complex structure on our manifold. Somehow very flexible and doesn't really matter. Now let sigma G, the Riemann surface, genus G, J is the complex structure on our Riemann surface, and it's equipped with K-marked points, Z1 through ZK, to find the moduli space of such things, up to bi-holomorphism, preserving marked points, and it's a complex orbifold of dimension equal to, over complex numbers, 3G minus 3 plus K.

**[00:10:25–00:11:15]** §3 闭弦 A 模型与 J-全纯曲线模空间 · 正文

orbifold because some of these curves have automorphisms. This has a nice compactification, the Deligne-Mumford compactification. So this is a compact, complex orbifold of the same dimension. And what this basically means is we include nodal Riemann surfaces. So for example, I might have some genus 2 curve with a bunch of marked points.


## §4 J-全纯曲线的模空间与 del bar 方程

**[00:11:15–00:12:32]** §4 J-全纯曲线的模空间与 del bar 方程 · 正文

and then another sphere bubbling off and a node at this point here, something like that. Okay, so if we have a map from our Riemann surface into M, we call it J-holomorphic if its differential respects the complex structures. So for any homology class, I'm going to define the moduli space of J-holomorphic curves

**[00:12:39–00:14:38]** §4 J-全纯曲线的模空间与 del bar 方程 · 正文

with this homology class, modulo, holomorphic re-parameterization of the domain. Okay, that's what this one means. Now, these moduli spaces come in finite dimensional families, so basically to see why that is, we set up our functional analytic framework for dealing with these guys. Let me look at some, well, I should start down here. Yes. Yes. Only in words. Tilde means holomorphic reparameterization of the domain. Okay? So maybe more explicitly I can say it here. We have two maps like this.

**[00:14:39–00:15:35]** §4 J-全纯曲线的模空间与 del bar 方程 · 正文

They are equivalent if there exists a bi-holomorphism like this, preserving all the marked points such that this commutes. So we're going to look at maps from sigma into M of Sobolev class L plus 1 comma P, together with a choice of complex structure on the domain of sigma, which is parameterized by this space here.

**[00:15:35–00:16:44]** §4 J-全纯曲线的模空间与 del bar 方程 · 正文

and then we're going to look at the, sorry, it's a, it's a, it's a class of maps with a certain regularity. Okay, so it's, you look at smooth maps from sigma into m, you put a certain norm on that, the WLP norm, so it's the sum of all LP norms of L. derivatives up to order L plus 1 of the map, and then you take the Banach space completion. All I'm trying to explain is in what, you know, how we show that these moduli spaces come in finite dimensional families. And it has... Yes. Yes. That's right. I mean...

**[00:16:45–00:17:32]** §4 J-全纯曲线的模空间与 del bar 方程 · 正文

Yeah, the components are somehow indexed by the homology classes. Ah, okay. Yeah, yeah. So maybe I should, yeah, you're right, I should just say that. You're right. So these moduli spaces are generically finite dimensional families, finite dimensional manifolds. Yes. Well, yeah, so we will, this is of course a...

**[00:17:33–00:18:12]** §4 J-全纯曲线的模空间与 del bar 方程 · 正文

Not strictly speaking true. This is a big technical aspect of the subject that we won't really touch on. I mean, for generic choice of J in the space, the big infinite dimensional space of all almost complex structures compatible with the symplectic form in this sense, for generic such J, this holds. This space is a finite dimensional manifold. Yeah, okay.

**[00:18:13–00:19:13]** §4 J-全纯曲线的模空间与 del bar 方程 · 正文

Okay, orbifold, yes. Someone? Okay. Right, right, yeah. Okay, so. Yes. Yeah, there are, so. Yeah, let's just say there are serious technical issues in making this hold in general. But for the purposes of what we're talking about, the kinds of manifolds we're talking about, one can do it.

**[00:19:13–00:20:24]** §4 J-全纯曲线的模空间与 del bar 方程 · 正文

without serious, I mean, okay, well not in all genus, yeah. There are serious technical issues, but let's ignore them for the purposes. Yeah, that's, yes, that's my understanding too. One can define it like that. So, yeah, there are easier definitions of these moduli spaces in algebraic geometry world. The reason I'm...

**[00:20:24–00:21:23]** §4 J-全纯曲线的模空间与 del bar 方程 · 正文

Framing it like this is that later on we want to talk about the Fukaya category, which does not have an algebro-geometric construction along those lines, and we want to relate that to these kinds of invariants, which requires us to be using the same kind of setup. Okay, so we have this space of maps from sigma into our manifold, together with some bundle over it.

**[00:21:23–00:22:07]** §4 J-全纯曲线的模空间与 del bar 方程 · 正文

which is the bundle of one forms on sigma with values in the pullback of the tangent bundle and there is a section of this bundle called del bar J where del bar J at U equals a factor of a half, okay? So you can check this lies in this bundle up here.

**[00:22:14–00:22:55]** §4 J-全纯曲线的模空间与 del bar 方程 · 正文

and when this section vanishes is exactly when this map is J-holomorphic in the sense I defined up there. Yep. Right, so that is, so in our Delbar equation we have this little j appearing and that little j is parametrized by points in here. MGK parametrizes complex structures on our genus G Riemann surface with K marked points.


## §5 线性化、Fredholm 指标与横截性

**[00:23:02–00:24:01]** §5 线性化、Fredholm 指标与横截性 · 正文

So, this is an extremely rapid introduction to a very large subject, which we're going to skate over. The linearization of this section up here is Fredholm, which means it has closed image and finite dimensional kernel and cokernel, and its index is the dimension of the kernel minus the dimension of the cokernel.

**[00:24:02–00:26:14]** §5 线性化、Fredholm 指标与横截性 · 正文

can be computed topologically, so we'll call it 2D, and it's equal to twice the first Chern class of M, of the tangent bundle of M, evaluated on beta, plus these two terms. As it turns out, M is the manifold that, oh, N, N, the real dimension of our manifold is 2N. Okay, so if this section del bar J, is transverse to the zero section, which, as we were discussing, can sometimes be ensured for generic J. And, of course, sometimes this cannot be ensured, and this is a subject that Helmut is a world expert on, how to deal with that. So if this is not true, sorry, if this is true, then the vanishing locus of this section

**[00:26:17–00:26:55]** §5 线性化、Fredholm 指标与横截性 · 正文

So if it's transverse, that means this cokernel should be trivial and the index of our operator is just equal to the dimension of the kernel, which is locally the tangent space to the vanishing locus of this section. So in generic situations we get this manifold of dimension equal to 2D, this index here. Yes, this is exactly the definition. Yes, sorry.


## §6 模空间紧性、J 的独立性与技术讨论

**[00:27:06–00:28:22]** §6 模空间紧性、J 的独立性与技术讨论 · 正文

So, we would like to use these manifolds, orbifolds, to define invariants of our symplectic manifold. So, for example, if it's zero-dimensional, we can count the number of points it has. Yes, assuming it's compact. So, to do this, we need the moduli space to be compact.

**[00:28:27–00:30:35]** §6 模空间紧性、J 的独立性与技术讨论 · 正文

okay this is for two reasons actually so the count is finite two so it's independent of J which we chose as an auxiliary choice to define these moduli spaces so so if we have two different almost complex structures then to compare this count of points in two moduli spaces for different almost complex structures we can look at a one parameter family and this might look So over here with J0 we have a bunch of J holomorphic curves with respect to J0. Over here we have another bunch and then we have some one-dimensional family that looks like this. And so the signed count of J0 holomorphic curves should be the same as the signed count of J1 holomorphic curves.

**[00:30:35–00:31:15]** §6 模空间紧性、J 的独立性与技术讨论 · 正文

unless we had something like this. So that's clearly not going to give rise to the same count on both sides. So we need some argument why this moduli space we're defining here is compact for both of these reasons. Well, we use the symplectic structure in our choice of which almost complex structures to look at, crucially.

**[00:31:19–00:32:04]** §6 模空间紧性、J 的独立性与技术讨论 · 正文

Yeah, that's true. So yeah, we could, I guess we could define this without this condition. That would be completely fine. But yeah, when we try to prove this, we will not be able to prove any form of compactness if we don't have such a restriction on J. Right, so one has to choose this path generically as well.

**[00:32:04–00:33:22]** §6 模空间紧性、J 的独立性与技术讨论 · 正文

Up to the same qualifications we had over there. No, not necessarily, no. But, yeah, I mean, but in situations where it works, you need to choose the path generically in the space of... Okay, that's an open set. Right. Yeah, so, I guess I'm hoping not to...

**[00:33:53–00:34:55]** §6 模空间紧性、J 的独立性与技术讨论 · 正文

any favor of data connected and then you just have to abstract that dimension you have to be able to go beyond this dimension it's a larger class of objects I think I'm coming to that ah, no problem it's really non-transverse but if you have a local notion of a dimension you can argue that that dimension can't get too large I can make a finite dimension of that so you can present it as a zero set of finite dimensions and finite dimensions you need

**[00:34:59–00:36:47]** §6 模空间紧性、J 的独立性与技术讨论 · 正文

But maybe for the purposes of this class, you know, we want to skate over this stuff. But this class, these lectures, whatever. Okay. Right. Okay, so maybe we'll keep going with Gromov compactness. So if we've got a J-holomorphic curve, define its energy to be its symplectic area, which is also equal to the integral of the pullback of the symplectic form over this curve.


## §7 能量与 Gromov 紧性

**[00:37:00–00:38:43]** §7 能量与 Gromov 紧性 · 正文

by our J-holomorphic equation that by definition when we evaluate this pullback of the symplectic form on a tangent vector together with its rotation by the oh okay so maybe I originally had it this way around I guess okay the all I'm all I'm saying is that this uh the the J-holomorphic condition on our on our map means that when we pull the symplectic form back, it's something positive. So this energy is always greater than or equal to zero with equality if and only if the tangent, this du of v, vanishes for all, you know, over the whole of sigma, so this map u is constant. Okay? Gromov's compactness theorem says...

**[00:38:54–00:40:25]** §7 能量与 Gromov 紧性 · 正文

We have some sequence of J-holomorphic curves. Let's just say genus zero. No, no, sigma i also can vary. I mean, sure, let's think of sigma i as always having the same genus, but the complex structure on sigma i could also be changing in this family. So what these stable maps look like, very similar to what's in the Deligne-Mumford compactification.

**[00:40:25–00:41:42]** §7 能量与 Gromov 紧性 · 正文

we have a bunch of J-holomorphic spheres so I said genus 0 to keep things simple J-holomorphic spheres together with nodes connecting them and then your marked points that were part of your definition of your moduli space get carried along as well but note you can have components of this thing that Don't have any marked points on them. They're not stable in the usual sense of the word for the Deligne-Mumford compactification. I guess this is... Alright, now it's not a linear tree. Yes. Oh my goodness, yes, that is... Okay. Yeah, that's a very important... Okay. This is a sequence of J-holomorphic maps with bounded energy. Then there's a subsequence that converges in this sense.

**[00:41:50–00:44:11]** §7 能量与 Gromov 紧性 · 正文

No, it's... Yeah, it's... What's the... What's the definition of the... So here's an example. You can think about... Think about this example of... this is a quadric so this for epsilon not equal to zero this is just a CP1 sitting inside CP2 holomorphically and in in the limit as epsilon goes to zero this thing converges to some two copies of CP1 with a node connecting them so I mean you can also in a toric picture it looks like this so if you tried to so what you know

**[00:44:11–00:44:41]** §7 能量与 Gromov 紧性 · 正文

What Helmut was saying is if you remove this point, I guess, and look at map from C, so CP1 minus with that point punctured, then on some compact subsets including the origin, it's just going to converge to this guy here with this point punctured. And then you need to sort of zoom in and look at...

**[00:44:41–00:46:15]** §7 能量与 Gromov 紧性 · 正文

where this bubble came from by puncturing that point and show that things meet up like this. But basically, think of this as the prototypical example of that kind of Gromov convergence. Yes, yes, yes. Now we define the Gromov compactification. So it's somewhat related to the Deligne-Mumford compactification. Okay, so now we...


## §8 Gromov 紧化与 Gromov-Witten 不变量

**[00:46:15–00:47:04]** §8 Gromov 紧化与 Gromov-Witten 不变量 · 正文

define a new space which includes all these things that we saw as limits in the sense of Gromov compactness, guys from our original moduli space. And now you hope, maybe I should say, that this thing is a compact, complex orbifold. So we've seen this compactness, that's this result.

**[00:47:04–00:49:30]** §8 Gromov 紧化与 Gromov-Witten 不变量 · 正文

and then you know of course there's a there's a mess showing you know you really do have nice neighborhoods of points like this in your moduli space but morally that's what you should think of this thing as as looking like you know you know honestly it's not always true yeah but you know okay so yeah yeah you're absolutely right this is not uh That's too much to ask for, really. Let's just say compact real orbifold. Sorry? No, no. That's not true. Sorry? Yes. It is oriented. So it's got evaluation maps. So our curves came with these K marked points sitting on them. So we defined the i-th evaluation map of our curve.

**[00:49:30–00:50:58]** §8 Gromov 紧化与 Gromov-Witten 不变量 · 正文

to be evaluating the curve at this k-th marked point. We also have a map which just remembers the domain of our curve. Yes, I mean, so some of these guys here might not be stable spheres and if that's the case you have to collapse them in this map here. Okay, and now finally...

**[00:51:08–00:53:08]** §8 Gromov 紧化与 Gromov-Witten 不变量 · 正文

Define the Gromov-Witten invariants. So given K classes in the cohomology of our manifold and a class in the cohomology of M bar GK. I'm going to define this class. Sorry. Sorry for running out of room. So we take this class Psi in the cohomology of M bar GK. and we pull it back to our moduli space via this map S which just remembers the domain and we take all these classes alpha1 through alpha k we pull them back to our moduli space using these evaluation maps we get some form on this moduli space and we integrate it and of course this depends on having a nice structure on this manifold and

**[00:53:08–00:54:02]** §8 Gromov 紧化与 Gromov-Witten 不变量 · 正文

You know, in general we don't, but this is the moral of what Gromov-Witten invariants are meant to be. So let me tell you another way of thinking about them. Yes, I mean you certainly need to do a virtual fundamental class type construction here. I'm writing things that are, you know, that are not true because I want to try to explain what they're meant to be. But, you know, well, don't.

**[00:54:03–00:55:17]** §8 Gromov 紧化与 Gromov-Witten 不变量 · 正文

No one should go writing a paper saying that all this is true. Okay, morally equivalent.

**[00:55:31–00:58:11]** §8 Gromov 紧化与 Gromov-Witten 不变量 · 正文

If our classes are Poincaré dual to some cycles, do a capital S to indicate it's not the same as the one from before. So if we choose cycles Poincaré dual to all these guys, then what we're really counting with this invariant is the number of genus G J-holomorphic curves in M meeting these cycles at the marked points and with domain in this subset of our space of possible domains. Okay? So that's kind of a yes in class beta. No, not necessarily. What we do know about the degrees is it's zero unless the sum of these degrees is equal to this 2D that we defined a few boards ago. It was equal to


## §9 Novikov 环与能量赋值

**[00:58:12–00:59:35]** §9 Novikov 环与能量赋值 · 正文

this thing involving first Chern class of beta, n-3 times 2-2g, and k, right. The gradings of the cohomology classes. Degree, yes. Okay. So now we're going to try to combine all of these invariants over different homology classes beta into one invariant. So we're going to add them all up.

**[00:59:35–00:59:57]** §9 Novikov 环与能量赋值 · 正文

multiplying by T to the omega of beta. So this is an element in a certain ring which we call the Novikov ring. Let me tell you what it is.

**[01:00:44–01:01:33]** §9 Novikov 环与能量赋值 · 正文

So that is the definition, the Novikov ring. And so you should think about it as being sort of like formal power series in T, except that we have to allow non-integer powers for these lambda J to account for this omega of beta, this symplectic area of our class, which a priori might not be an integer.

**[01:01:34–01:02:21]** §9 Novikov 环与能量赋值 · 正文

Although, of course, if the cohomology class of our symplectic form is integral, then we can actually work over this one. Sorry? Yes. I think so. I mean, there's a valuation given by the lowest non-vanishing power of lambda. Non-vanishing lambda. Yes. Yes. So that is this thing here.

**[01:02:21–01:03:01]** §9 Novikov 环与能量赋值 · 正文

The energy is omega of beta, and this thing here says that this is the space of J-holomorphic curves with omega of beta bounded above is compact. So in particular, if it's a bunch of points, then it's finite over all homology classes. Integer coefficients. I mean, this is the homology class of our curve.

**[01:03:01–01:04:27]** §9 Novikov 环与能量赋值 · 正文

So it's the homology class of some... Okay, so, and note here this, we're only looking at non-negative powers, and that's because J-holomorphic curves have non-negative energy. That was this argument here. That's why we can use this, this analog of this, rather than the analog of formal Laurent series. So, yeah, so this...

**[01:04:27–01:04:53]** §9 Novikov 环与能量赋值 · 正文

This Gromov compactness result is really crucial for us to be able to define our Gromov-Witten invariants over this ring by the argument I just said. If we tried to, for example, substitute in some actual value of t, then there would be no reason for this sum to converge.

**[01:04:53–01:06:15]** §9 Novikov 环与能量赋值 · 正文

I think it's expected to converge for very small values of t but you know this is this is actually a really difficult problem because it says exactly how quickly these Gromov-Witten invariants grow and that's difficult to work out but yes well okay I guess you you can you can also define versions over more complicated coefficient rings you know such as you know Q of H2 of M. You can just as easily do that. And then you need to... Wait, what's the actual correct? Yet. And then you need to take some completion of this to allow infinite sums where the energy is growing arbitrarily. But you can define versions like this that keep track of the homology class of the curves that you're counting.


## §10 Fukaya 范畴预告与大体积极限

**[01:06:15–01:07:40]** §10 Fukaya 范畴预告与大体积极限 · 正文

better I guess multiply yes yes yes yes sure oh that was Richard's question I guess as far as Gromov-Witten invariants are concerned there's no reason why you should lose that information later on I'm going to talk about The Fukaya category, a structure that these guys fit into, and for those we will not have such well-defined homology classes. Instead of counting closed surfaces, we'll be looking at arbitrary kind of sub-manifolds of our thing, and we'll be counting holomorphic disks with boundary on these Lagrangians, and we'll be weighting those by their...

**[01:07:40–01:09:07]** §10 Fukaya 范畴预告与大体积极限 · 正文

symplectic area. And there it becomes harder to separate things out into homology classes. You kind of only have this symplectic area that kind of makes sense to use. But for the moment you could just as easily keep more information like that. Yes, that is this result here. So omega of beta is the energy and this result says that the The set of all J-holomorphic curves with energy bounded above by something is compact. In this case, we would be looking at a compact zero manifold, so there's just a finite number of points that we're counting corresponding to curves with bounded energy. Yes, exactly. This Gromov compactness is the reason why that makes some make sense.

**[01:09:11–01:11:19]** §10 Fukaya 范畴预告与大体积极限 · 正文

okay so yes yes yeah okay right I'm I'm not I'm not summing over genus in that in that thing okay so you should think of this T that appears in this Novikov ring as a coordinate on the moduli space of symplectic structures okay which I spoke about last time Okay, so maybe this is obvious, but I said last time that in our A model we wanted to sum over classes beta the number of curves in class beta, e to the minus omega of beta, which, as I just explained, is very difficult to see if it's well defined, but, of course, t to the omega of beta is e to the minus log t omega of beta,

**[01:11:19–01:13:34]** §10 Fukaya 范畴预告与大体积极限 · 正文

so sorry e to the log t omega of beta so we think of this as the large volume so we think about this as somehow parametrizing a family of symplectic forms which are kind of just the same two form but getting scaled up to infinity by this minus log t so somehow this so you should think about this t as a coordinate on this moduli space of symplectic structures. Okay, now I want to use these Gromov-Witten invariants to actually define some algebraic structure which I advertised on the very first board today. So we're going to define what's called the quantum cup product on cohomology of their manifold with coefficients in lambda naught.


## §11 量子杯积的定义

**[01:13:49–01:16:17]** §11 量子杯积的定义 · 正文

So we define the coefficient of gamma in alpha star beta, and it's equal to gromov with an invariant, this is zero. So M03 is just a point, and so psi is the only thing it could be, the only non-trivial thing it could be. So we leave that out of the notation, and then this, three-point Gromov-Witten invariant defines the coefficient of gamma in the quantum cup product of alpha with beta. So let me, if these alpha and beta are Poincaré dual to A and B cycles, we look at the moduli space of J holomorphic spheres at three marked points, looking like this. Okay, so this is a J holomorphic sphere. This marked point

**[01:16:20–01:18:19]** §11 量子杯积的定义 · 正文

is constrained to lie on the cycle, the cycle B, similarly this one here, and this remaining marked point sweeps out a cycle in our moduli space, which we call C, and we weight it by the symplectic area of our sphere, U is the sphere, just trying to avoid using beta again, and the Poincaré dual to the resulting homology class we get by summing over all these guys is the quantum cup product of alpha with beta so note that the T to the zero component counts spheres with zero energy which are therefore constant so we get here this looks like

**[01:18:19–01:20:30]** §11 量子杯积的定义 · 正文

just this whole thing is a point, so we get points which lie on the intersection of cycles A and B, and then whatever that intersection sweeps out, so that's the intersection product on homology, which is Poincaré dual to the usual cup product on cohomology. Okay, so we can say that the quantum cup product is a deformation of the usual cup product over this ring lambda zero. And hence the name quantum cup product because somehow morally you think of it as being the intersection product just smeared out by some quantum effects.

**[01:20:33–01:21:20]** §11 量子杯积的定义 · 正文

of usual cohomology classes on M. So, elements alpha and beta reach this series with cohomological coefficients. Yes. And can you tell me in those terms what the cup... Because I have summation AJT to the left. That's right. BJT to the... UJ. Yes. Then there are some other series. Can you tell me what that's... Yes. I mean, what I've told you here...

**[01:21:20–01:22:16]** §11 量子杯积的定义 · 正文

is the quantum cup product on generators over lambda naught. I mean, yes, yeah, I mean it's, what I've told you is the quantum cup product of classes, alpha and beta are in cohomology of M with rational coefficients. Yes, yes.

**[01:22:22–01:25:01]** §11 量子杯积的定义 · 正文

We extend lambda naught linearly. Yes, yes, yes, absolutely. No, no, no. Yes, it's... Right, but I mean, the cohomology of M is a finite dimensional Q vector space, so... Yes? Yes. Yes. Yes. Yes. T to the lambda coefficient is take the moduli space of all spheres, U, with omega of U equals lambda. Yeah, that's this weighting by T to the symplectic area. Oh, there was another question. Sure, I was, let me state a proposition or theorem or this.


## §12 CP^1 的量子上同调与 CP^N 推广

**[01:25:01–01:26:40]** §12 CP^1 的量子上同调与 CP^N 推广 · 正文

product we've defined as associative, but so that I can, so let me leave the proof of that for next time, and just for this time let's look at quantum cohomology of CP1, so this has got rank 2, one generator is the identity, and one generator is the Poincaré dual to a point class, so I should stay, that's another lemma E is still an identity for the quantum cup product so that's always true yes so that tells us all of the quantum cut products except P cup product with P two point classes quantum cut producted together so we know that the zeroth order term vanishes

**[01:26:40–01:27:36]** §12 CP^1 的量子上同调与 CP^N 推广 · 正文

What about the next order term? So it should count things that look like this, where these are cycles which are actually our point classes. This is a holomorphic sphere, and we need to see what this thing sweeps out. And of course, I mean, there's one obvious holomorphic CP1 sitting inside CP1, which is the thing itself.

**[01:27:39–01:28:43]** §12 CP^1 的量子上同调与 CP^N 推广 · 正文

so no matter where we choose these two point classes there you know we can choose our marked points our first and second marked points to lie wherever those guys are and then we have to look at the space of the space swept out by the possible choices of the third marked point and of course the third marked point can go anywhere because you know all CP1s with three marked points are bi-holomorphic, that's where we put it. So what is the space swept out by this remaining marked point? It's the fundamental class of the manifold. So we get, is T to the symplectic area of CP1, so let's say we've scaled it, so that's 1, times Poincaré dual to the fundamental class, which is the identity. So we have quantum cohomology of CP1.

**[01:28:45–01:30:00]** §12 CP^1 的量子上同调与 CP^N 推广 · 正文

is lambda naught, polynomials in P, mod P squared equals T. Sorry if that's more generally, if we take CPN, it turns out that the only homology class of holomorphic spheres that matters for this version of the quantum cup product is lines, and we know there's a unique line through any two points. What that ends up giving us is polynomials over lambda naught in P, mod P to the n plus one equals T. P is in degree two, right? Yeah. So usually if we put T equals zero, we get...

**[01:30:00–01:30:35]** §12 CP^1 的量子上同调与 CP^N 推广 · 正文

cohomology of CPN, just lambda naught of P, mod P to the N plus one. Quantum cohomology adds this extra term T in the fundamental relation in the cohomology of CPN. Sorry? Is there a reason why twisted cubics or other... Yeah, so certainly there are other holomorphic curves in CPN.

**[01:30:35–01:31:21]** §12 CP^1 的量子上同调与 CP^N 推广 · 正文

but you can check basically for degree reasons, do I still have it? You can check that all higher cohomology classes of curves than just a line would have to contribute to the quantum cup product. in a degree, in a negative degree, basically. Even if you multiplied the two top degree classes together, you would get something in negative degree. So only the lines can contribute. So I think that's the end of my time. So I'll stop there.
