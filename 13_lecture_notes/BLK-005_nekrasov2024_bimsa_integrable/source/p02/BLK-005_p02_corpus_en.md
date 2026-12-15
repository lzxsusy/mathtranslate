# Nikita Nekrasov, BIMSA 2024, Integrable Many-Body Systems and Gauge Theories · 第 2 讲（2/5）— 英文转写

全讲时长 01:40:37（6037 s）；本文件覆盖 00:00:02–01:40:32。
英文为 faster-whisper large-v3 转写 + `BLK-005_p02_fixes.tsv` 纠错后的结果，
口语未做书面化改写。本课程为黑板讲座，无讲义页，故源码 `page`/`anchor` 留空，
`section` 指向 `notes_map.md` 的课程大纲；逐块元数据见 `alignment.jsonl`。


## §1 复化作为一种方法：从实相空间路径到全纯辛相空间

**[00:00:02–00:00:34]** §1 复化作为一种方法：从实相空间路径到全纯辛相空间 · 引子

And we now have the second lecture by Nikita Nekrasov. So yesterday we were talking about simple classical things. Today we'll go to more complex things. And then the day after tomorrow we'll start quantizing and dualizing and do other things. So today we'll complexify.

**[00:00:39–00:01:51]** §1 复化作为一种方法：从实相空间路径到全纯辛相空间 · 引子

So complexification is a process, it's an art, it's a mindset. So R becomes C, Z2 becomes, well, depending on how complex you are, could be U1, could be C star. So what happens to classical mechanics? Here we have options. because so last yesterday remember at some point we were discussing that we're discussing paths spaces of paths in phase space and you would like we would like to complexify the space of paths in phase space and so one way to do it is to

**[00:01:51–00:03:31]** §1 复化作为一种方法：从实相空间路径到全纯辛相空间 · 引子

complexify the phase space but keep the paths keep the paths real so if I denote my phase space by p I'll make them into paths in the in the in some in the complexification of the phase space and so what's the complexification of phase space that's a complex manifold with holomorphic symplectic structure so this is So it's a 2-0 form, which is closed and non-degenerate. So why do that? There's various reasons to at least think about it. One is to make use of complex analysis. So even if your original problem is very real,

**[00:03:31–00:04:00]** §1 复化作为一种方法：从实相空间路径到全纯辛相空间 · 引子

involves dynamics in real phase space. You might want to do statistical mechanics when you integrate over the phase space some measure. Probability measure may be induced from Liouville form, Liouville measure, and the Hamiltonian. But you're interested in integral quantities, in averages. Now, to compute an integral, you don't have to integrate over the space you are given.

**[00:04:00–00:04:37]** §1 复化作为一种方法：从实相空间路径到全纯辛相空间 · 引子

You can use Stokes' theorem and deform your integration contour, and so then, more often than not, you end up integrating all the contours in the complexification of regional space. Yes, you see, that's good, yes, that's the thing, so real pass, real pass, real pass. So, because, what is time? Time is a way of, okay, I'm not going to talk about what is time, but time is just a label.

**[00:04:37–00:05:11]** §1 复化作为一种方法：从实相空间路径到全纯辛相空间 · 引子

Time is just a label. And so I label points in my phase space. Now I want to make this space of this path a complex space. It just means that I make my target complex. It's a literal complexification of the space of paths. Now there is another approach. So this is a bifurcation. Take complex paths in the original space.

**[00:05:11–00:06:03]** §1 复化作为一种方法：从实相空间路径到全纯辛相空间 · 引子

This is where string theory starts. So you replace word lines by world sheets, and that gives you another way of kind of complexification, complexifying the problem. We will find eventually, maybe if time permits, that these things are actually related. That if you really try to, when you really start approaching, especially the approach in quantization as a study of periods, you will end up studying not just paths, but maps of high-dimensional objects into the face. But we'll get there in due time. So now that this simple process


## §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化

**[00:06:03–00:06:47]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

kind of allows to freely talk about things which otherwise are hard to discuss in full generality. And that is, so let me continue now with my example of the many-body system, which I will now take to be elliptic. So I will write the Hamiltonian as I did yesterday. Again, maybe with the same mistake I did yesterday.

**[00:06:48–00:07:33]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

But now I will generalize the potential which was the rational or trigonometric function with the second order pole at the diagonal to an elliptic function. So this is a Weierstrass function on some elliptic curve. So it's a function which has two dimensional lattice of periods.

**[00:07:33–00:08:58]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

and the parameter which characterizes this lattice tau is a complex number with a positive imaginary part and unless you make tau very special, like purely imaginary, this function is not real on real axis and so it would make the dynamics formally defined by this Hamiltonian look awkward unless you allow P and X to be complex. So, I mean, just thinking about this problem makes it natural to allow, I wish I knew, okay, so it's natural to allow P and X to be complex, but then an interesting phenomenon happens. Now, it turns out that

**[00:09:01–00:10:09]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

The fact which on real axis, so when P and X were real, and you studied the configurations of finite energy, and so it was obvious that for the real function, you cannot let points collide, because that would require infinite energy. Once P and X become complex, you can actually keep the energy finite by allowing particles to approach each other by making the momenta very large and complex in such a way that the potential compensates the kinetic energy so the phase space is actually more interesting and so we can take the cotangent bundle to this elliptic curve to the power N

**[00:10:10–00:11:34]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

I will not delete diagonals. I will divide by the symmetric group, and then I will resolve the singularities of this symmetric product. So it is actually a smooth hyperkähler manifold. Hyperkähler in this context means that, I mean, I did not introduce enough data to really appreciate What it is, it means that in addition to the symplectic form, which is in these coordinates, which are not the global coordinates, it's just dp, dx, it also has a metric. Say it again? Sorry, what is n is 1 to n? Yeah, well, if n is equal to 1, then you just take t star of e.

**[00:11:34–00:12:22]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

If N is equal to 1, there is no potential. It's just one part. So N equals 1 is also true, but it's kind of trivial. So your phase space is just T star of E, and the Hamiltonian is just 1 half P squared. Okay? Yes. No, no, no, it's a parameter. So tau is a parameter, just like nu.

**[00:12:25–00:12:59]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

So nu is a couple of constants, it's a parameter, and tau is also a parameter. The model has some parameter. So there are different physical contexts in which this arises. You can say that your particles still live on the real axis, on the circle. So there is a... Okay, now I can use the... I get to use the color chalk. So inside this elliptic curve, there is an actual real S1.

**[00:13:01–00:13:32]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

And, of course, classically, if I put initial... So if I start with the configuration of points which are real, which all belong to this circle, and put some initial conditions for momenta, let's say, also real, then for tau complex, the Hamiltonian will...

**[00:13:34–00:14:04]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

will force these particles to move around, so they will not be confined to the circle. But you can still restrict your motion by forcing, by somehow adjusting the momenta so that the coordinates continue to be real. And so you can, so when you quantize, you can look for, so if we write,

**[00:14:15–00:14:44]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

So in quantum problem, we would make out of this function a differential operator. So the operator will be acting on functions, some kind of functions of x. And even though the functions will have some, they're analytic, so they're defined on, in some neighborhood of the circle.

**[00:14:44–00:15:34]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

You can restrict your functions by requiring that they're normalizable only when x is on the circle. Nevertheless, you don't have to restrict tau to be purely imaginary, so that the Hamiltonian will have in general, so this operator H2 hat, which is H2, will have in general complex eigenvalues as functions of nu and tau.

**[00:15:34–00:16:04]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

So you can make both parameters nu and tau complex. So what is not quite trivial and interesting is that on this true phase space, the symplectic form omega, despite this formula, despite the appearance that it looks like an exact form, is actually not exact. So these coordinates p and x are not the global coordinates. They don't cover everything.

**[00:16:04–00:16:47]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

This form has a non-trivial cohomology class. No, it's not exact. It's not exact. It's not exact. It's not trivial in cohomology. And so there is a two-dimensional, real two-dimensional sphere inside the space such that the period of this form is proportional to nu. And so the coupling constant, the coefficient in front of the potential term, actually measures the

**[00:16:47–00:17:29]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

topological non-triviality of the symplectic form. So there is this tool which arises because of this resolution of singularities. Maybe we can discuss the case N equals to 2 to see how it comes about. So let's take N equals to 2 case. And let me, for simplicity, just restrict to the so-called center of mass.

**[00:17:34–00:18:20]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

frame. So it just means that we, in the language of yesterday, we performed the symplectic quotient. So this phase space is acted by the group. The group is actually the elliptic curve itself. So this group acts by shifting all coordinates by the same amount. So this transformation doesn't change there.

**[00:18:20–00:18:54]** §2 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化 · `ChN §4 p.13` · 定义

Hamiltonian, and the moment map for this, the momentum map in this case is precisely the momentum. It's just the sum of all coordinates. So we can, as an exercise, we can perform the reduction by saying, by fixing the moment, momentum to be zero, and identifying configurations of points related by the overall shift. Yes. Yes.


## §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期

**[00:19:03–00:19:36]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

That's why we're going through this example. You see, the point is that, okay, we will go through the example, but I just want to repeat what I said. What I said was that the coordinates P and X don't cover the whole phase space. You add something to the phase space while keeping the fact that the Hamiltonian is well-defined. So you can allow X1 approach X2.

**[00:19:36–00:20:57]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

At the same time, P goes to infinity in some way, yet the Hamiltonian is fine. Yes, nu is relatively unique. What do you mean uniquely? I just wrote nu. Oh, nu goes to minus nu. That's the question. Okay. The fact, the way I resolve the singularities of this symmetric product, produces a manifold which has a complex structure which depends on mu. So, okay, so the phase space, this reduced phase space, the reduced phase space in this case is the quotient of the cotangent bundle to elliptic curve. The elliptic curve here is just being, let's say, x1 minus x2.

**[00:20:57–00:22:24]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

this is the coordinate on this elliptic curve this is the invariant on these transformations and Z2 exchanges X1 and X2 and so it maps X2-X but it also acts on the momenta because it exchanges momentum P1 and P2 so this is how my group acts so there is a naive phase space which is just a quotient of the cotangent bundle to the elliptic curve by the involution which changes the sign so that involution has fixed points and now each fixed point locally first of all, do we know how many fixed points does it have? because I said so let me erase that oh, I'm supposed to go from left to right

**[00:22:33–00:23:11]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

Four, good, good, very good. Indeed, it has four fixed points. So, okay, so this is my picture. So the elliptic curve has four points on which the evolution x to minus x, which are fixed under this evolution, so these are the points x equals to 0, 1 half, tau over 2, 1 plus tau over 2, and then we have a fiber.

**[00:23:11–00:24:08]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

of the cotangent bundle, and so we just, so in this fiber, the evolution also acts by changing signs, so the zero in the fiber times this point are the fixed points. So let me look at this fixed point, and then it will be easier to, it will be analogous at other fixed points. Four, four. P, so P goes to minus P minus X.

**[00:24:09–00:25:25]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

So we have, so X is defined up to the shifts by integers and integer multiples of tau, but P is defined as it is. So the only way to be fixed is to set P equals to zero. Yes? You heard what? Sorry. So, so the, right, but... Okay, as Senya would say, this is not a question. Yeah, it's more subtle than that. Of course, 16 is the number of fixed points of the evolution acting on the four-dimensional torus. So if you try to make elliptic both coordinates and momenta, this whole phase space now is built out of the abelian varieties of dimension 2, and so then 16 is important because that's how you make K3.

**[00:25:25–00:26:01]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

So what I'm presenting to you is a baby version of K3 manifold. But the special feature of this story is that the local geometry near each of these fixed points is identical. In general, this space has more complex deformations than are available to us. So at each of these fixed points, so this is the local picture.

**[00:26:01–00:27:08]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

I will explain why I draw them this way. So you can resolve singularities by gluing in a two-dimensional sphere at each of these points. And in general, you can make the spheres completely independent of each other. So you would have four-dimensional space of parameters, but this will not be related to the integrable system which we are discussing. So for K3, for example, each of these 16 fixed points on the four-dimensional torus comes with its own parameter, and that's why K3 eventually has lots of complex deformations. In our case, we have more symmetry, and so we have only one deformation accessible to us, available to us.

**[00:27:08–00:27:47]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

So let me just discuss what's going on locally. So locally, we can model this on C^2. So C^2 is also a complex symplectic manifold with symplectic form dz1, dz2. And so I want to consider the orbifold of C^2 by the cyclic group of order 2, which changes the sign of both coordinates.

**[00:27:51–00:28:55]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

The quotient is the spectrum of the ring of invariant functions. So what are the invariant functions? The invariant functions are the product z1, z2, z1 squared, and z2 squared. So any polynomial in z1 and z2, which is invariant under the simultaneous changes of coordinates, can be expressed as a polynomial in these three variables, but they are not independent. So there is a relation, namely if I take the product of YZ, I get X squared. And so this equation describes a cone in C^3, and that's why I drew this quotient as a cone. So this cone is X squared equals YZ in C^3.

**[00:28:56–00:29:34]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

Now, you can, essentially you can blow up the singularity and describe it as, so we can blow up and make it into the total space of O(-2) bundle over CP^1. And so there is a, there will be a non-contractible two-dimensional sphere inserted in place of the singular.

**[00:29:34–00:30:48]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

point of the cone, but you can also do a complex deformation. And so complex deformation, just one second, is the same thing, but if you look at it from the side, so to speak. So complex deformation is just adding a constant here. So this is now a constant, a parameter. Yes, what's the question? So this is where... So for the moment I'm just looking at the geometry of this space. I'm not paying attention to the function itself. The Weierstrass function actually behaves differently at this point. So it is singular at one of these points and it's non-singular at other points. So indeed that's going to be...

**[00:30:48–00:31:24]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

important, but I just want to discuss how is it, you know, how is it this local geometry changes when we resolve the singularities. So this is not resolution, this is deformation. Now, if you think about this complex surface as a real four-dimensional manifold, you can actually, it has many complex structures.

**[00:31:24–00:33:05]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

and so what looks like a blow-up in one complex structure will look like a complex deformation in another complex structure and so from the real geometric point of view these are all equivalent procedures and so what this procedure does it replaces this space by a new space so now it's a non-singular quadric so now we can look at this two-form which in these coordinates would be expressed as dy, for example, dz, divided by 4x, right? And now I keep this form, but I deform the relation between x, y, and z. So now it happens, it turns out that this form has a non-trivial period because, so...

**[00:33:05–00:34:02]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

Let me rewrite this equation as follows. Let me say x is zeta times little x, y is zeta times y plus square root of minus 1z, and z is negative zeta y minus square root of minus 1z. This is just a parameterization. So now this equation becomes simply that x squared plus y squared plus z squared is equal to 1. So it's the equation of the sphere, but it's actually, it's a complexification of the sphere. So it's, so there is a, sorry, there is a real sphere when x, y, and z are real. And so that's the non-contractible S2, which I promised.

**[00:34:02–00:34:50]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

Since I'm just changing, making a change of variables, x, y, and z have both real and imaginary parts. So what this place, the differential of omega is zero. Differential of omega is zero because, because x, y, and z have a relation. So this is, okay. So, so this form is, okay, I will not leave.

**[00:34:50–00:35:28]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

Very specific, but it would look like dx, dy, dz over x. Maybe there are some square root of minus 1, maybe over 2. So now I claim that if I restrict this form on the real sphere, so this restricted on S2, which is defined by the equation that x, y, and z are real, this is just a volume form.

**[00:35:28–00:36:39]** §3 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期 · `ChN §4.2 p.14` · 构造

just volume form on a two-dimensional sphere. Just write it. So x is cosine theta, y is sine theta, cosine phi, z is sine theta, sine phi. So this will be just the standard volume form. And so it has a non-trivial, you know, famous non-trivial period, which is 4pi, I guess. So this form, therefore, has a non-trivial period proportional to zeta. Okay, so Going back to this case, to this example, N equals to 2, I want to do the similar analysis with this invariance, but now directly in the elliptic case. So if I have two variables, p and x, but now x is an elliptic variable, so it's defined after the periods, and I want to make a quotient with respect to the symmetry,


## §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化

**[00:36:39–00:38:06]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

What are the invariant functions on this space? I'm allowing functions which have poles in X, otherwise we would be without functions because the elliptic curve is compact. So one function which is famously invariant under X going to minus X is the Weierstrass function. I should have written the formula, by the way, for P. If we start with Simplicial complexes that maybe we need a formula for the function. Yes, because that's a symmetry. It's a symmetry of the Hamiltonian and it's a symmetry of the symplectic form. So there's also a constant, which I don't remember, plus a constant, which is usually chosen so that the expansion of this function near zero starts at the x squared term. So there's no constant term.

**[00:38:07–00:38:40]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

So my Hamiltonian in this notation, the Hamiltonian is essentially p squared plus nu squared, the function of x. And so it has a symmetry which changes the sign. The Hamiltonian itself, of course, has a symmetry which changes separately the sign of p and x. But it's not the symmetry of the symplectic form. We have a symplectic form. So if I change the sign of x, I want to change the sign of p.

**[00:38:41–00:39:15]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

Okay, so let me call this function capital X. So this would be the analog of, I think, what I called Y. Now, there's another function. So if I take the derivative of the Weierstrass function, it is, so if ℘ is, since ℘ is an even function, the derivative is an odd function. So I can multiply it by P and produce another invariant function.

**[00:39:16–00:40:29]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

So I apologize, it will be slightly different. Let me call this x1. That I will call capital Y. And then there is another function, p squared. So we'll call it, let me call it x2. So here I, so I got myself another three invariant functions. And every invariant function of p and x, which is meromorphic with respect to x, It will be a polynomial in these three functions. But again, as before, they are not independent. And so, what is the relation between them? Well, let's try, let's compute y squared. So y squared is p squared times the square of the Weierstrass function, so p squared is x2, and the square of the Weierstrass function is a cubic polynomial in x1. So this is

**[00:40:30–00:41:53]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

for x1 cubed minus g2, x1 minus g3. So this function solves the KdV equation, which is when g2 and g3 can be explicitly computed. So the way to prove it, you... Expand left-hand side and right-hand side and x near 0. You make sure that all singular terms agree. And then the left-hand side minus the right-hand side has no more singularities on x. Therefore, it's a constant. And if you adjust constant so that this constant will be 0. So G2 and G3 are expressed in terms of the fourth and the sixth Eisenstein series.

**[00:41:55–00:42:20]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

All right, so this is the equation which replaces this quadratic which we had in the local picture. Now, if you expand this cubic polynomial in terms of its roots, well, near each of the roots, you'll have the same story, and there is a fourth, so the fourth point, the fourth singularity.

**[00:42:20–00:43:30]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

which is actually an interesting one for this system is when x1 goes to infinity. So now, so my phase space, if you like, so my phase space is a complex surface which, whose affine part, so there is a part of it which is described by this equation to the extent that This equation is not all of the elliptic curve. So the elliptic curve is compact, and this equation describes the complement to a point. So this is the algebraic curve. So I need to either projectivize this equation, make a homogeneous equation of degree 3.

**[00:43:30–00:44:17]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

or just say that I'm adding a point. And so when I'm adding some points, I will partially compactify the surface and the net result, and this is where I'm actually heading, is that, right, so this is a complex surface, right, so this is a surface. It's a two-dimensional, two complex-dimensional manifold. And now I want to represent this two-dimensional manifold as a fibration.

**[00:44:18–00:44:57]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

over one complex dimensional base, so it's a base of complex dimension 1, fibers which will be also of complex dimension 1, and the fibers being elliptic curves, but now the complex structure of these elliptic curves will vary, will depend on the point on the base. And so let me just, I will just massage this equation so that you will see how it goes.

**[00:44:57–00:45:29]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

Remember that we had the Hamiltonian. So the Hamiltonian H expressed in terms of my invariants is simply X2 plus nu squared X1. So now I substitute this into the equation. So I say that Y squared is equal to H minus nu squared X1. I put 4.

**[00:45:33–00:46:22]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

I'm tired of writing x1, so let me erase index 1. So now x is x1. So e1, e2, e3 are the roots of this polynomial. So just like g2 and g3 are Eisenstein series, e1, e2, e3 are some theta constants. They sum up to 0. So now think of this equation as follows. Let me rescale h and call it nu squared times u.

**[00:46:24–00:47:22]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

So then, this will look like 4 nu squared U minus X, and then this thing. And so, when I fix the value of my Hamiltonian, of the energy function, the fiber, so this set of all points in the phase space which have the same energy, is a solution of this equation. And now this deformation slash resolution consist of adding a point at infinity. So I'm just adding a point x going to infinity and y going to infinity as x squared separately for different use. So I'm doing this, I'm doing the opposite to the, I forgot what it's called, reduced suspension, right?

**[00:47:24–00:47:53]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

No, not, I'm not, okay, not that opposite, not that opposite, I'm just, I'm doing, I'm making a refined suspension, refined suspension, so I'm making a suspension, different suspension over different points on the brain. So I'm coming back to, okay, in other words, if I just take the affine curve given by this equation, well, so this is, so y squared equals polynomial of degree 4.

**[00:47:53–00:48:38]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

You know that this is also an elliptic curve, but it's a fine curve, so it's an elliptic curve missing two points now. So I'm adding back in those two points, compactifying the fibers. So now the complex structure of this elliptic curve depends on U. It depends on the cross ratio of U, E1, E2, E3, and so it will degenerate.

**[00:48:39–00:49:15]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

four points on the base. If I compactify, I can compactify the base by adding the point of infinity, so that way I will make it CP1, and there are points E1, E2, E3, where my fibers degenerate. So all this we see once we complexify the problem.

**[00:49:15–00:49:44]** §4 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化 · `ChN §4.3 p.15` · 构造

because over different points, the fibers degenerate in different ways, and you cannot see that if you only look at the real slice. Elliptic curves behave in a kind of irregular way if you try to slice them on the real, if you look only on the real points, but once you complexify, everything becomes regular and beautiful.


## §5 Krichever Lax 表示与复化 2d Yang–Mills 的回顾

**[00:49:44–00:50:57]** §5 Krichever Lax 表示与复化 2d Yang–Mills 的回顾 · `ChN §5 p.15` · 构造

persists for all Ns, not just N equals to 2. But to see that, we need to describe the Lax presentation for elliptic Calogero-Moser system, and it was found by Igor Krichever in 1980. Maybe earlier, but that's when it was published. By doing, by finding this Lax presentation, Krichever actually discovered what later became known as Hitchin systems. And now, in the framework of these lectures, when things are related to gauge theories, I will present this construction as the analog of the construction we had yesterday for two-dimensional Yang-Mills theory, but after we've complexified something.

**[00:50:57–00:51:48]** §5 Krichever Lax 表示与复化 2d Yang–Mills 的回顾 · `ChN §5 p.15` · 构造

So let me proceed in this way. So I would claim that this is actually kind of a complexification of 2d Yang-Mills construction from yesterday. So let me very, very briefly review what we did yesterday, especially for those who arrived later, and I will avoid unnecessary details.

**[00:51:48–00:53:02]** §5 Krichever Lax 表示与复化 2d Yang–Mills 的回顾 · `ChN §5 p.15` · 构造

We looked at the following infinite-dimensional symplectic manifold. So let me just call it P-infinity. It was the space of pairs E and A, where E was the function on the circle valued in this simple Lie algebra, or maybe simple Lie algebra, and A was the one form, the circle valued in the, also valued in Lie algebra, and multiplied by a finite dimensional orbit. So, okay, so the algebra was actually SU(N). The orbit was the N-1 dimensional projective space. And we were performing a symplectic reduction by the action of the group, by the loop, of the action of the loop group. So G is SU(N). And loops here are

**[00:53:02–00:54:47]** §5 Krichever Lax 表示与复化 2d Yang–Mills 的回顾 · `ChN §5 p.15` · 构造

Again, so these are arbitrary maps of a circle into the group. These are not marked loops. There's no base point here. But the base point appears once I define the action of loop group. Okay, let me just review the action of loop group on this data. So G, which is G of X, so X is point on the circle, acts on the pair E, So this is just a pointwise conjugation, and this is the gauge transformation of a connection, and now the point Z of the orbit is acted on by evaluation at the marked point. So now we need to mark a point. Maybe I was using inverse. So my circle

**[00:54:47–00:56:03]** §5 Krichever Lax 表示与复化 2d Yang–Mills 的回顾 · `ChN §5 p.15` · 构造

now has a base point which I call zero and so the moment map for this combined action on the cotangent to the phase space and this finite dimensional orbit is the covariant derivative of electric field E plus delta function so it's a distribution supported at this base point and J is the finite dimensional moment map describing the embedding of CP^{N-1} into the dual space of the Lie algebra. And this is where the coupling constant appears. So let me write explicitly what is J. So if I represent this point by a sequence of complex numbers whose norm is fixed to be 1,

**[00:56:03–00:57:13]** §5 Krichever Lax 表示与复化 2d Yang–Mills 的回顾 · `ChN §5 p.15` · 构造

Then, so this J is nu times ZI ZJ bar minus delta IJ. So this is the, it's a traceless square root of minus 1. So this is traceless anti-Hermitian N by N matrix, which is what an element of the algebra of SU(N) should be. So nu is gives you the scale of things. So that's the parameter. And so yesterday what we found was that if you solve this equation and then compute the Hamiltonian, which is the integral of a circle trace E squared, this becomes the trigonometric Calogero-Moser-Hamiltonian. So today we'll complexify.

**[00:57:13–00:57:48]** §5 Krichever Lax 表示与复化 2d Yang–Mills 的回顾 · `ChN §5 p.15` · 构造

So I did not explain what was, so I said that Z2 complexifies into a circle, but I didn't say what the circle complexifies to. And so one way to complexify a circle is to make it an elliptic curve. Yes, it's a point on the projection space. You see, O is CP^{N-1}. So it's a collection, these are N complex numbers, this is the equation they obey, and they're defined up to their overall phase.

**[00:57:48–00:58:30]** §5 Krichever Lax 表示与复化 2d Yang–Mills 的回顾 · `ChN §5 p.15` · 构造

So this matrix is invariant under the isobarol phase rotation. So this is a well-defined embedding of CP^{N-1} into the space of fine-bind Hunter-Humishian matrices. So this is all you need to know. We derived it yesterday from a longer discussion, but this is all you need to know for the procedure. So we just solve this equation, U equals to 0.

**[00:58:30–00:59:10]** §5 Krichever Lax 表示与复化 2d Yang–Mills 的回顾 · `ChN §5 p.15` · 构造

Substitute here, and you'll get the Hamiltonian. I want to generalize this now, okay? Yes. Yes. So you can, okay, very good point. So you can ask what will happen if you move this point in here. Nothing will change. But what will change things is that if you add two points, three points, so you can have many points, that will change the system. So this is what I said yesterday when you said it could have many lines.


## §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数

**[00:59:11–00:59:47]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

We can go there, but I want to briefly explain how this is generalized in this case. So I want to replace the circle by an elliptic curve. So I'm fattening the circle. And you have options how to view the analog of this phase space. So new phase space.

**[00:59:47–00:59:52]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

is now going to be the space of pairs.

**[01:00:02–01:00:32]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

Okay, I call it E, even though usually it's called phi, so E will be now, it's a bit silly to, you know, to be, okay, so this is still just a function on, so this is a two-dimensional torus, which is, which has a complex structure, but I will, I'm allowing just arbitrary functions.

**[01:00:33–01:01:05]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

functions of Z and Z bar. So these are not meromorphic functions. Sorry, X, yeah, Z and Z bar. Let me distinguish. So the coordinate on the elliptic curve, the holomorphic coordinate will be Z, will be denoted by Z. So it's a function of Z and Z bar, function on T2, valued in complexification of my Lie algebra. So it's now valued in sl(N,C), Lie algebra. And A bar,

**[01:01:05–01:02:14]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

will be the 0-1 connection. So really, this function is actually, it's a 1-0 form, and A-bar is 0-1 connection. This becomes important when you generalize this to arbitrary Riemann surface. On elliptic curve, you have global coordinates. global one differential so you can trivialize everything. But what's important is that the gauge group will act in a way which depends on the choice of a complex structure. So now I will explain what this means. So I'm just complexifying ingredients and kind of making it much more expensive in terms of the number of degrees of freedom.

**[01:02:14–01:02:46]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

Now, what is OC? So OC is a complexification of CP^{N-1}. So here we had Z, the vector, Z vector, so Z was DC to the N, and as in Andrei's lecture, so Z was non-zero, considered up to the overall scaling, which I fixed partially by requiring that the norm was equal to 1.

**[01:02:46–01:04:03]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

So now, complexifying this means making Z and Z-bar independent. So O is now the space of pairs Z in C to the N, W in C to the N dual, in the dual space, such that the value of W on Z, so this is the analog of this norm, is equal to 1. up to the scaling. So here we had U1 and U1 becomes C star. One way to complexify U1 is to make it C star. So C star acts simply by scaling Z and W in the opposite way. Okay, so now we can define the analog of J. So make it into a matrix of the form ZIWJ.

**[01:04:03–01:05:26]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

minus W delta ij times nu, maybe square root of minus 1, but it doesn't matter. So this is simply a traceless n by n matrix, element of the Lie algebra of SL(N). And so now I want to make a group of maps of T2 to the complexification of my group, so the group SL(N) acts on this phase space, and it acts as follows. So I need to mark a point, let me call it point Z equals to zero, and so now G of Z and Z bar acts on the quadruple E A bar equivalence class of ZW by, again, pointwise conjugation of E

**[01:05:32–01:06:16]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

So here is where we use the complex structure. So we put here the Dolbeault operator. So I'm only differentiating with respect to Z bar. I'm not touching Z coordinate here. And I evaluate G at its mark point zero. And this is how I act on Z and W. So the action at orbit is by evaluation at this point. So now we need to compute the momentum map.

**[01:06:16–01:07:12]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

and perform the reduction. I will do it here. By the way, we don't have a clock today. What is the timing? Perfect. Okay, so the moment map is, we will compute it maybe in the exercise session. So this is the complexification version of the covariant derivative or divergence of the electric field plus the same delta function, but now it's a two-dimensional delta function.

**[01:07:16–01:08:22]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

And so we want to solve this equation and divide by the action of the group. So how to solve this equation? Well, as yesterday, the trick is to find the representative normal form for A bar. So what is the canonical form you can make the 0-1 connection on a trivial bundle look like by performing the complex gauge transformation. So there is a theory by Atiyah, so it's a kind of complexified version of the Floquet-Lyapunov theory, which says that the generic A bar, generic, can be brought to the diagonal constant form, where alpha i's are now complex parameters and they are constants, as z bar, z, z bar are concerned. So there is a gauge.

**[01:08:26–01:09:29]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

It's only true for generic A-bars, so it means that if you pick one with probability 1, this is true. But of course, you might be unlucky, and if you're unlucky, then something interesting happens. You could always diagonalize it, but the diagonal components need not be connections on the trivial U-1 bundles. So they could have non-trivial first Chern classes. So this is interesting for applications in condensed matter physics, particularly related to the physics of graphene. But I will not talk about this today. I just wanted to make Pasha wake up. Diagonalize means diagonalize. It means direct sum. Yes, direct sum of line bundles.

**[01:09:29–01:10:46]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

So it means that the rank N vector bundle of trivial degree which A-bar represented generically splits as a sum of line bundles of degree 0. And these alphas are, so the alphas represent those line bundles. These are the stable bundles. These are ITM bundles. I don't exclude them. I'm taking them. I exclude not ITM bundles. What I said, it's not always true, but this is what I'm going to work with. What, sorry? Semi-stable. No, semi-stable. These are semi-stable bundles. Because they have sub-bundles, obviously. And they slope zero. So they all slope. This is slope zero, and the sub-bundles are slope zero.

**[01:10:46–01:11:58]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

Okay, in practical terms, all I'm saying is that by complex gauge transformation, I can make almost every A-bar diagonal matrix with constant coefficients. And as yesterday, there are remaining gauge transformations of the form, so these are diagonal matrices whose diagonal entries are now periodic functions of z and z bar. So how do you construct a periodic function? So you can either make a combination z minus z bar divided by tau minus tau bar times 2 pi i an integer. So this is invariant under the shifts of z. Remember, we have shifts of z by integer or tau times an integer. So the shifts by integer don't change z minus z bar.

**[01:11:58–01:12:30]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

shifts by tau times an integer will shift this whole combination by an integer. So e to the 2 pi i is that, or z tau bar minus z bar tau divided by tau minus tau bar. Question? No question. Okay, so these transformations will shift alphas by the z bar derivative of that.

**[01:12:30–01:13:54]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

So it will be 2 pi i tau minus tau bar, ni plus mi tau. So it is convenient to introduce variables xi, which are tau2, remember tau2 is the imaginary part of tau, divided by pi alpha i. So these variables will be defined up to the shifts. by an integer or integer times tau. Okay, so that's just, so that partially uses almost all of my gauge symmetry. Now we need to solve this equation with a bar of this form. So we do it analogously to the way we were doing it on the circle. So in the braces where a bar is diagonal, we look at the equations for

**[01:13:54–01:14:58]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

The associated matrix elements of E. So when I is equal to J, the equation is simply that. So it says that the diagonal matrix element of E is holomorphic outside zero and has only a pole of the first order. So the equation d bar equals delta function is solved by a meromorphic function of the first order pole.

**[01:15:11–01:15:49]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

Now, this is the complexification of requirement that you have a, of a, so this is, it's a complex analog of the equation we solved, but maybe without paying much attention to it. So if you do it on a circle, the same thing. So you have the, so this is for comparison. You see, to have a pole in complex world is analogous to have a jump in the real world.

**[01:15:50–01:16:28]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

So in the real world, this equation says that EII is constant outside x equals to 0, and it has a jump, so the value, let's say, minus 0 and plus 0 is equal to JII. So if your function is a constant and has a jump, it means that the jump should vanish.

**[01:16:30–01:16:59]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

This is precisely analogous to the fact that if you have a function on elliptic curve, it has only first order pole at one point, this pole has to be zero, the residue is zero, and function is actually constant everywhere. So this is the complexification of that theory. So JII is equal to zero, and EII, which I will call PI, is a constant.

**[01:17:01–01:18:14]** §6 复规范固定：Ā 对角化、剩余规范变换与 theta 函数 · `ChN §5.1 p.16` · 构造

Okay, now let's analyze what is JII. So this is my matrix J, and so JII is square root of minus 1 nu times ZiWi minus 1. And so this equation, saying that this is equal to 0, implies that ZiWi is equal to 1 for all i. And now just like on the circle, We have one more remaining, not one more, but we have other remaining transformations when G is diagonal T1, Tn, when Ti's are in C star, of course product is equal to 1. And so by those transformations, I can make Z equals 1 and W equals 1. So now, let's solve this equation when I is not equal to J.


## §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维

**[01:18:15–01:19:31]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

so now things are interesting because now outside the origin the solution for EIJ is simply the exponent so it's minus Z bar alpha I minus alpha J I can make it to make my life slightly easier I can put it Z minus Z bar here times some function let me call it L LIJ, which is only allowed to depend on Z. Now, this function should have a pole of first order at zero, so LIJ should have the pole J and J close to zero, and it should also have now some automorphic properties that, well, it should be periodic with the shift of Z by 1, and the shift of Z by tau

**[01:19:34–01:20:46]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

should precisely compensate the non-invariance of this exponential prefactor. So it should be e to the tau bar minus tau times alpha minus alpha j. Now what is jij? jij, now we simplified z, is simply square root of minus 1 nu 1 divided by z. So it's times 1 minus delta ij. Okay, so these three properties Fix L uniquely, and that's the Krichever-Lax matrix. So Lij of Z up to, so it's the theta, it's the odd theta function. Okay, so just like Andrei, I will not write the argument. I will not write the subscript. It's the odd one of Z plus Xi minus Xj.

**[01:20:46–01:22:02]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

when x is introduced here, divided by theta of z, theta of xi minus xj, square root of minus 1 mu, theta prime of 0, to make sure that the residue is the right one. Okay, so the new phenomenon is now that unlike the trigonometric case when We had the analog, so this electric field E, which when you solve for it, it has the analog of this exponential dependence, but the prefactor, which was responsible for the Lax operator, essentially had no interesting dependence on the position of the circle. Now this function has an interesting z-dependence, which leads to the following beautiful fact.

**[01:22:02–01:22:36]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

that, okay, so first of all, so if I now look at E, the electric field, and compute its Casimir, well, okay, so the electric field itself has both Z and Z-bar dependence, but the invariant, so if I compute the Casimir, actually has no Z-bar dependence, it depends only on Z, and of course it follows from this equation.

**[01:22:36–01:23:23]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

But it has a, it has a pole. So it's a meromorphic function of Z with now second order pole at Z equals to zero. Now the space of meromorphic functions which have a pole of second order at one point on the elliptic curve is two-dimensional. So they, so such functions, all such functions can perform the Weierstrass function.

**[01:23:23–01:24:37]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

function, times some constant, plus another constant. And so this other constant, so this first constant is computable, and it's proportional to nu squared, and the other constant is precisely the Hamiltonian, precisely this Hamiltonian H. So now, if we go back to the large phase space, which was the space of E, A bar, and so on, and start the classical evolution generated by the Hamiltonian, which is the regularized, kind of averaged version of Tr E^2. So essentially the second order pole, because it is meromorphic, allows the integral, the principal value integral of Tr E^2 to be well defined. You see the function.

**[01:24:38–01:25:16]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

So dz, dz bar over z squared. So the principal value means that I'm integrating over the complement of a small disk, small round disk. So actually it doesn't have to be round. So the fact that it has a pole is compensated by the fact that this, if I first integrate over the angles, I get zero. So a singular part disappears.

**[01:25:16–01:26:35]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

and so this is a well-defined Hamiltonian which defines a simple evolution on this infinite dimensional space of E, A bar, etc. and then we project by the action of the of the of the gauge group and produce the highly non-trivial evolution of the of the elliptic Calogero-Moser particles so we can now exhibit The algebraic integrable structure of this phase space of the system using what we've learned. Namely, this phase space now has the structure of a fibration over n-dimensional base with fibers being abelian varieties. So these are the complexified, again, one of the possible complexifications

**[01:26:37–01:27:17]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

of Liouville-Toray or Friel integrable systems. So what are these abelian varieties and what is this fibration? The fibration is defined as follows. We want to extract as much as possible from this electric field or from this Lax operator. And so the spectral invariance of this Lax operator will be conserved quantities.

**[01:27:17–01:27:52]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

because on this infinite dimensional space, any flow generated by suitably regularized Casimir of the electric field will produce a flow which commutes with the flow generated by Tr E^2 because anything which is built out of electric field, Poisson commute.

**[01:27:52–01:28:24]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

with each other. So these are commuting flows, and because we're reducing by the gauge transformations which don't touch the spectral invariants of E, that's the source of conserved quantities and the integrals of motion. But now, because we got something which depends on the point on the elliptic curve, the spectral invariants vary from point to point.

**[01:28:25–01:29:40]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

is, which is convenient to study, is the spectral curve. So this is the set, the vanishing locus of the characteristic polynomial of L of Z. So it's a curve which leaves in, so where does it leave? It leaves, so we have elliptic curve P, we have a back point Z equals to zero when L has a pole, so that means that So, over generic point of elliptic curve, this equation has N solutions. It's time, okay. But over point Z equals to zero, something happens because L has a pole. And so, but the residue at this pole is the matrix of a special form. So it's a matrix which has, it's a difference of the scalar matrix and the matrix of rank 1.

**[01:29:43–01:30:33]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

and so if you shift well there is a way to okay I will not say it in full detail today so there is a way to So this curve sits in the partial complexification of T star of E minus the point. So there is some, a little bit of blow up you need to do to resolve the structure near Z equals to zero. And the point is that this is, so the claim is that this is genus N-1 curve, which covers

**[01:30:33–01:31:14]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

essentially covers the elliptic curve. And so the Jacobian of, yes, sorry, and so it depends, so this polynomial, so this is a polynomial of lambda and the meromorphic function of z. So as a polynomial, it has, you know, n-1 non-trivial coefficients. Each coefficient is a meromorphic function of z. There are only so many functions with the singularity at the point z equals to zero.

**[01:31:14–01:31:47]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

So you can count how many parameters you actually have, and you get precisely N parameters. And so let me call them collectively U. So these are the coefficients, the free coefficients in this polynomial. And so for any value of U, you have a specific curve, and this Jacobian is essentially the fiber of this fibration.

**[01:31:48–01:32:19]** §7 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维 · `ChN §5.2 p.17` · 构造

So this Jacobian, it already has a genus N-1. So there is one more degree of freedom missing, which is elliptic curve itself, which corresponds to the center of mass, which we discussed earlier. Okay, so this is only one of the many, many examples of critical systems which have a lax representation.


## §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价

**[01:32:19–01:33:22]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

with the spectral parameter. And so I gave, in this case, I gave a gauge theory description of that. The other systems, which, for example, the base curve, instead of being elliptic curve with one point, is genus zero curve with many points, are also possible, and they are the complexification of the of the system, which you will get by marking several points on the circle. So, starting the day after tomorrow, we will be describing a completely different story, which will, I mean, look like, start as a different story, which, with origin and gauge theory, but the endpoint will be exactly that structure. So, we will recover these integral systems, both classical and quantum.

**[01:33:22–01:34:20]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

from doing something like probability theory on some finite, I mean infinite, but filtered sets, and the asymptotics of the expectation values in this probability problem will be described by this system. So, questions? Yes. Yeah, let's try to ask this question on Thursday.

**[01:34:21–01:34:51]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

I mean, sorry, so the story which I will present will recover this as a result of doing some limit-shaped computation in ordinary cohomology theory. So this is not related to the elliptic genus, at least in the story which I know. So that story which I know has the elliptic version.

**[01:34:51–01:35:14]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

But that ellipticity goes into the direction of the double elliptic system that Kolya mentioned. So you see here, the fact that the P dependence is rational has to do with the fact that this is related to the cohomology theory. If I go to K theory, the P dependence will become trigonometric. And if I go to elliptic, the P dependence will become elliptic.

**[01:35:15–01:35:41]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

But actually, calling this double elliptic is actually the wrong name. So people, I mean, I'm partially responsible for that. The truth of the matter is that once you start making both the fiber and the base elliptic, it's very hard to keep track of who is fibered over who. So in the simplest case, already there's the system of one degree of freedom, N equals to 2.

**[01:35:42–01:36:06]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

It turns out that the total space is the abelian variety which is the Jacobian of a curve of genus 2. And so you can locally think of it as describing the fibration of one elliptic curve over another elliptic curve. So it has the moduli of both elliptic curves and the point on one of the curves which describes how you shift over one curve and going around another.

**[01:36:06–01:37:13]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

It's not a global description. Globally, it's just the period matrix of the genus 2 curve, which kind of emerges out of this structure. And that is to be expected for high N as well. Could you please repeat why a diagonal part of E should be constant? Okay, just try to find the meromorphic function of the elliptic curve with with a single first order pole. Yes? So is this moduli space exactly the Hitchin moduli space on an elliptic curve with puncture? With one puncture. With one puncture. With one puncture, with one minimal puncture. Technically it's a minimal puncture. So the fact that the fact that the residue of L at this point is the scalar minus the rank one matrix, that's what makes it minimal. For GLN, right?

**[01:37:18–01:37:48]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

Practically, Hitchin system is for any L over not elliptic curve, or curve of genus 2 and higher. Not practically, but technically. That's what Hitchin invented. If you think, you know, if you understand that Hitchin systems live in families over there, the moduli stack of curves, once you start degenerating curves, you will get curves with punctures of lower genus. And that's what, that's just...

**[01:37:58–01:38:28]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

Okay, interesting things happen when you impose restrictions, right? So if you make J a generic orbit, then you will get L, which will have this factor, but it will also have a dynamical pre-factor. So you will get what is called a spin Calogero-Moser system.

**[01:38:28–01:39:31]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

and I mean there is still some mystery here which is what that Olshanetsky and Perelomov discovered that the systems make sense for any root systems and of course you you explain this using you know kind of sophisticated algebraic structures but there is no Hitchin system which will so if you try to generalize this to other simple Lie groups There are no orbits which will explain the Lax operator for other root systems. So, Hitchin system is not the end of the world. I put it this way. Okay, more questions? I have a very short question. So, there are these special connections that you threw away. When you add, when you modify this face space, just as you did at the beginning, does it mean that you add them back?

**[01:39:31–01:39:59]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

You add some of them. Yes, yes, precisely. So in order to make the fiber compact, you need to allow for the situations where in the language, in the usual physics language, some of the particles run away to infinity or they run through each other with infinite speed. And that is described by allowing for unstable bundles. So then what happens is what plays the role of the coordinate, this coordinate, actually

**[01:39:59–01:40:30]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

Loses its meaning because the associated component of the gauge field A-bar now becomes a constant magnetic field, gauge field. So when you have a magnetic field, it means that this alpha actually now has a Z-dependence. It has a linear Z and Z-bar dependence. The zero mode, which alpha is, no longer makes, has a meaning. So, I mean, I don't have the complete story there, but it's just the beginning.

**[01:40:30–01:40:32]** §8 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价 · 注

Thank you. Thank you
