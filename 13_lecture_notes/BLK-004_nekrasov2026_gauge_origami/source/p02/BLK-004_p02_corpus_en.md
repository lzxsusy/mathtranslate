# Nikita Nekrasov, Pre-Strings 2026, Supersymmetric Gauge Theories, Localization, and Gauge Origami · 第 2 讲（2/5）— 英文转写

全讲时长 01:49:12（6552 s）；本文件覆盖 00:00:04–01:41:19。
英文为 faster-whisper large-v3 转写 + `BLK-004_p02_fixes.tsv` 纠错后的结果，
口语未做书面化改写。本课程为黑板讲座，无讲义页，故源码 `page`/`anchor` 留空，
`section` 指向 `notes_map.md` 的课程大纲；逐块元数据见 `alignment.jsonl`。


## §1 开场与回顾：扭转 N=2 超 Yang–Mills 的拓扑荷项

**[00:00:04–00:02:48]** §1 开场与回顾：扭转 N=2 超 Yang–Mills 的拓扑荷项 · 正文

Can you hear me? Yes. Yeah, it's on. Yeah, I think it should be on. Okay. Okay, welcome back. Okay, so... Now we will have the second session of Professor Nekrasov's lecture. Take it away. Thank you. So yesterday we started exploring your N=2 super Yang-Mills theory in twisted formulation. So let's finish that calculation. So I saw that the action of the theory had two parts. So one was the integral of the four-form observable associated to some invariant polynomial on the Lie algebra. And this polynomial was chosen to be a quadratic function. So essentially quadratic Casimir on the Lie algebra times some complex constant, which today we'll denote as tau_0.

**[00:02:48–00:03:24]** §1 开场与回顾：扭转 N=2 超 Yang–Mills 的拓扑荷项 · 正文

so this four-form observable which we were supposed to calculate as an exercise actually turns out to be pretty simple in this case it is just the the density of a topological charge so it's some expression which we can construct out of the curvature of the gauge field I apologize yesterday I didn't write the formula for the curvature so remember we were so our basic field

**[00:03:24–00:04:59]** §1 开场与回顾：扭转 N=2 超 Yang–Mills 的拓扑荷项 · 正文

is a gauge field, which is a connection on some principal bundle. So X is our spacetime. Maybe I should call it M. Let's call it X. So X is a four-dimensional spacetime manifold. But for the duration of today's lecture, unlike the conventional spacetime manifold, which has the Lorentzian signature pseudo-Riemannian metric, We will endow X with the Riemannian metric for the reasons which I will probably have little time to explain, but so let's just bear with me. So this is unlike the real spacetime. And so one way to understand gauge theory is that it's a truncated version of general relativity in higher dimensions, which works, which lives on special spaces.

**[00:04:59–00:05:38]** §1 开场与回顾：扭转 N=2 超 Yang–Mills 的拓扑荷项 · 正文

So the space is P, which are the, well, P is a manifold, which has an action of the group G. The action is supposed to be free, so no stabilizers. Every point moves freely under the action of the group. And so the space of orbits of this action is precisely our space-time manifold X. So we don't experience P directly. We only see X.

**[00:05:39–00:06:53]** §1 开场与回顾：扭转 N=2 超 Yang–Mills 的拓扑荷项 · 正文

fields of quantum field theories which we explore on X typically are actually defined on P and enjoy some equivalence properties so in particular the connection A is not a field on X so A is a one form on P valued in the Lie algebra of the group so it's a So if you choose a basis in G, then you've got just a bunch of one forms on P. But of course, so if I gave you a generic one form on P, that would be a field with many, many degrees of freedom, many more degrees of freedom that we want.

**[00:06:53–00:07:23]** §1 开场与回顾：扭转 N=2 超 Yang–Mills 的拓扑荷项 · 正文

invariance and equivariance conditions on A. So that locally, the only degree of freedom you have is a choice of a Lie algebra variable function on X. But the trick is that it is so locally and there is some non-trivial gluing going on. And so that's the origin of the fact that certain expressions which we write, which seem to be exact, actually not exact. So let's continue with this.


## §2 群作用、超流形上的微分形式与 Lie 导数

**[00:07:23–00:08:37]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

So what does it mean to have a G action? So G action, so this is something which we need to discuss anyway because we will be exploring various options, various versions of the story, so let me just tell you a few geometric facts about that. So general setup, manifold M and the Lie group, G which So in our case, in the present case, M is P, but imagine that M could be space of fields, and the Lie group, in this case, it's a finite-dimensional Lie group, but in general, it could be maybe an infinite-dimensional group of maps or something like that. So one thing which comes with the action, so what is action? Action is the smooth map, right? So to every element of the group and to every point.

**[00:08:37–00:09:51]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

on your manifold, you associate a new point on the manifold G.M. And so this map should have some properties which are compatible with the fact that G is a group. So G itself has a map, multiplication, G1, G2 goes to G1.G2, and that map has many properties, which is what makes it a group, like associativity, The existence of a unit element and so on and so forth. And so then when you replace the second factor G by the manifold M, you also want some properties to hold. For example, that if you compose two elements of G and act on them, it's the same thing as you first act on them with G and then act a second time. So there are certain compositions you can do. And so you want this

**[00:09:51–00:10:30]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

various compositions to be compatible just to the side of course people try to generalize everything and so you can generalize the notion of the group where the associativity which is the fact that two ways of making these compositions agree is replaced by something more general and so this the group action can also be generalized to something more general like homotopy group action but let's let's not be more general let's just do

**[00:10:30–00:11:23]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

This standard case. And now having a Lie group means that you have some smoothness properties. So we want all these maps to be smooth. And it means that you can also go to the infinitesimal version. So the infinitesimal version means to have a map from the Lie algebra to the space of vector fields. I will denote this map by letter V. So this, the element of the Lie algebra.

**[00:11:24–00:13:01]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

is mapped to the vector field V sub xi, so xi goes to V sub xi, and the consequence of all these compatibility conditions is that if you take, so on the one hand I can expand this in some basis, and moreover I can write the vector field in some coordinates on M, so what we want, we want the commutator of these vector fields as vector fields on M, so which in coordinates, that means doing some computation involving derivatives, so we want that to be equal to the vector field which corresponds to the commutator in the Lie algebra. So this is V of psi 1, psi 2, and so if I use my generators of the Lie algebra,

**[00:13:03–00:13:37]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

So the generators have some... So to the choice of a basis on the algebra, you have the choice of the structure constants. And so this is going to be equal F ABC, Xi1A, Xi2B, VC, mu. So having the action of the group, it means to have a collection of vector fields such that they obey...

**[00:13:37–00:15:07]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

algebraic differential relations. So these are derivatives on M, and these are the structure constants on the Lie algebra. So you have some non-trivial conditions on the vector fields, implying that they represent the action of the group, the infinitesimal action of the group on the manifold. So having that, we can construct certain operations on the space of differential forms on M. So this is space of forms. And so anticipating going back to gauge theory, I want to tell you that the space of differential forms, so this is something which you locally represent as a collection of functions, right? So the I form, it's an assignment of the

**[00:15:07–00:15:49]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

of a collection of functions labeled by an anti-symmetric choice of i-tuple of indices, compatible, of course, with the coordinate transformations. So you can also view this as a function on the supermanifold, which is the tangent bundle to your manifold M with reverse parity of fibers.

**[00:15:50–00:16:23]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

So it's the same object, but I just want to interpret it differently. So dx, which are locally defined 1-forms, well, they carry the upper index, so under the coordinate transformations, they transform as the components of a tangent vector, but they anti-commute. And so you can kind of axiomatize that by calling them new type of coordinates. So the coordinates which...

**[00:16:26–00:17:33]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

So this is the language which is convenient for generalizations to the infinite dimensional setting which we will be doing in field theory. So this is the space on which we want to play. So this is space of differential forms. And now having a collection of vector fields gives us a collection of operators so first of all we have always the de Rham differential which we can now write in this language so if I write it in this language what you see is actually a vector field it's because there is a different differentiation right so it's a vector field on M but its coefficients are the coordinates on the fibers of this super manifold

**[00:17:33–00:18:26]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

So it's a vector field, but it has odd coefficients. So it's odd. And it has a property that its commutator with itself, which is also the same thing as a square, so it's a super commutator, is equal to 0, which in this language is a triviality because, so x does not differentiate psi because psi is a different coordinate, right? So you have a space with coordinates x and psi. And so my vector field differentiates x, but does not differentiate psi.

**[00:18:26–00:19:02]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

So if I try to apply it twice, I will get the product of psi mu, psi nu, the second derivative with respect to X. But this expression is symmetric in mu nu, while this expression is antisymmetric because of the commutation. So this is 0. So let's try to find maybe other vector fields where we can make use, make...

**[00:19:03–00:20:25]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

and so these vector fields, so let's try to construct an odd vector field which differentiates along Psi direction as opposed to D which differentiates along X direction and let me, but I want it to be odd just as this one so the coefficients would be even and so let me choose as coefficient functions the components of the vector fields which I got from the group action. So that way, I get an, well, it's a vector field, but I can also view it as an operator acting on differential forms, which I will denote as Iota V sub psi. Yes, it's the equality of spaces. This actually, in fact, it's the equality of algebras. So right now, you can multiply those guys.

**[00:20:25–00:21:18]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

and so this multiplication of differential forms is equivalent to multiplication of functions so you see the space of functions is actually it's a ring the difference between the ordinary functions on ordinary spaces and functions on super spaces is that the ring of functions on ordinary space is a commutative ring you can multiply functions in any order. Well, multiplication of functions in the supermanifold is a supercommutative ring. So there is a Z2 grading. And so this grading is precisely the parity of the number of psi in this decomposition. This space is actually not just Z2 grade, it's actually Z graded. So it's a more, has an additional structure, which is the

**[00:21:19–00:22:19]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

The counting of number of psi, but the word super only cares about the Z2 part. These are differential forms, it's not a function. Yes, yes, or maybe complex, yeah, I didn't specify the values. Yes, yes, okay, so this is an odd vector field of ΠTM, but also

**[00:22:26–00:23:01]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

So it's also an operator on differential forms, on de Rham complex of M, which sends an I form to I-1 form. So in this language, it's obvious because it differentiates with respect to psi, so it takes in a function with I psi's and produces a function with I-1 psi's, so it lowers the number of psi's. Whereas the D operator increases the number of psi's.

**[00:23:03–00:23:44]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

It raises the degree of the form. So there is an interesting operation you can do by taking the commutator or super commutator of D and I and Iota, and that's the Lie derivative. So the Lie derivative is actually, I mean, it's an interesting operation. So it's an anti-commutator.

**[00:23:51–00:24:29]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

So if we compute it using the formulas I gave you, now it's a purely bosonic operation, but it has two parts. So there is a part where it would differentiate the coefficient functions, and then there is a part where it would act on size. And so you can understand this operation as being the infinitesimal version of the action of diffeomorphisms on differential forms.

**[00:24:29–00:25:33]** §2 群作用、超流形上的微分形式与 Lie 导数 · 构造

So if you go from X mu, so substitute into the expression of a differential form, so when you substitute, you substitute here and also substitute here, and then take the epsilon to the first power term in the expansion, so that will give you the action of the Lie derivative. So now we can explain what is the condition on the Lie algebra valid one form.


## §3 联络、曲率与基本形式：示性类如何落到 X 上

**[00:25:35–00:26:40]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

for it to qualify as a connection. So it has to obey the following properties, that the contraction of the vector fields representing the G action on P with A is equal to the corresponding Lie algebra element, so two conditions. So that means that in some sense, along the orbits of the group action, This connection one form looks like the left invariant differential form on the group So the orbit is a copy of the group It's a copy of the group, but it is not exactly the group because there is no preferred point on this group So there's no obvious identification of where is the unit element is, where is the initial point And so the only condition you can impose

**[00:26:40–00:27:12]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

may use the invariant forms. And so this is what this condition is, algebraically. And the second condition is that the Lie derivative, so the infinitesimal version of the transport of this one form along the orbit, so that up to a sign, it is just the commutator of xi with the value of this one form.

**[00:27:12–00:27:42]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

So let's just check the degrees that this is meaningful. See, xi is the element of the Lie algebra. So it's just a constant parameter of this formulation. So to this xi, I have a vector field. Vector field is kind of a changing object. So I contract this vector field with the one form, and I get a scalar function. So the condition is that this function is a constant, and it's equal to xi itself.

**[00:27:43–00:28:17]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

So here I'm doing the Lie derivative. Lie derivative doesn't change the degree of the form, right, because it's an anti-commutator of the operation which raises the degree and lowers the degree. And so it maps one forms to one forms, and this is the condition I want it to obey. So I want it, so it is not invariant under the action of the group, but it transforms in adjoint representation. So as I carry it along the orbit,

**[00:28:17–00:29:03]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

I transform the values of this one form by the adjoint action, which is the commutator infinitesimally. And so these two conditions imply that locally you can always, so if you trivialize the bundle, so locally U alpha is kind of a small domain, then over this domain, so the restriction of the manifold P is just the product.

**[00:29:03–00:29:49]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

G cross this domain. So then on this restriction, the one form on this product is essentially the sum of something, so G is a coordinate, so G is now, it's a coordinate on the fiber, on G, and A alpha is the one form.

**[00:30:06–00:30:47]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

So A alpha is one form now on this small domain in the base valued in the Lie algebra. So what's hidden here is that I had this manifold P, which had some maybe complicated topology. So these were the orbits of my group. So this is the small domain in the base. And in order to identify the portion, so this is P.

**[00:30:50–00:31:24]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

And the general, the whole piece is complicated. So there is some section which I had to choose. That way, so I've embedded X alpha, which was the domain in the base. I've embedded it inside the total space. And so that, I use that to say that, okay, now the points of intersection of my section with the fiber would be the points one on the group. So everything else.

**[00:31:28–00:32:31]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

can be parameterized by choice of the group element and the choice on the base. And so in this parameterization, that's the expression for a connection form. And so the arbitrariness is a choice of the one form on this section or on the base. But then these things have to be done carefully on different patches. And so then you have some business of relating This locally defined one-forms on different coordinate patches. You have transition functions, so on and so forth. I will not get there. So the bottom line is that intrinsically the one-form A is defined not on spacetime X, but on the covering space, on the total space P. And that means that not everything you write in terms of A actually makes sense as a function on spacetime.

**[00:32:31–00:33:06]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

And so in particular, this object here, so the curvature, it is a two-form, again, it is defined on P, valued in the algebra, but this complicated expression, the reason why it is complicated, why it is not just the derivative of A, is that now, if you go through my conditions here, if I didn't make a mistake, you will see that it has now this remarkable property that the curvature

**[00:33:08–00:33:42]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

is actually a horizontal form. So even though it's a two-form on the covering space, but if you try to substitute into it vectors along the fiber, you get zero. So it only knows about the base directions, but it is not invariant. It is still not invariant under the action of the group. It transforms in the adjoint representation just like the connection had.

**[00:33:43–00:34:22]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

So it means that the curvature itself still does not live on X, but anything built out of the invariant polynomials on the Lie algebra, where you substitute F, lives on X. So this is a well-defined four-form on X. Because now, this object, if I define it on P, so there is one question you can ask, how to characterize the space of differential forms on X?

**[00:34:25–00:35:47]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

inside the space of differential forms on P. So there's a projection, the fiber, again, being a copy of the group. So this space is bigger, of course, because, well, there's a whole group over every point of X. So there are more differential forms on P than differential forms on X. But this projection allows you to take pullbacks, and so you can embed differential forms on the base into the differential forms on the total space. So inside this space, there are differential forms on X. And so what are they? So they are identified as basic differential forms. So they actually solve, so these are differential forms which obey the following condition, that the vector fields representing the group action contract with them to zero, and the Lie derivative

**[00:35:49–00:37:05]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

also acts on them by zero so these are invariant so this this condition is called invariance and this condition is called horizontality I mean in one direction it is easy to check that if the form alpha is a pullback of something from X then it doesn't have legs to contract with vector fields which are acting along which are along the fiber and the same goes for the invariance. But there is a reverse statement as well. So if you have something which is basic, then it comes from differential form of X. So it means that this object here O_4(P) is a basic differential form on P. Therefore, it's a form on X.

**[00:37:06–00:37:36]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

And it is closed. So why is it closed? Well, that's because the curvature, well, curvature here is built out of two things, the commutator and the differential. If I compute the differential of the curvature, the first term will be killed because d squared is zero, as we check here. But there is something non-trivial coming from the commutator.

**[00:37:42–00:38:31]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

But now you can replace dA by the curvature itself because the last term to some coefficient is equal to zero and that's the Jacobi identity. So there is a mental thing here that the Jacobi identity on the Lie algebra, which is a remnant of the associativity on the group, which is the remnant of a commutativity of a certain diagram, remember the two types of multiplications, and so that

**[00:38:31–00:39:09]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

that is part of the fact that the certain differential squares to zero which is actually also hidden commutativity of a diagram also boundary of boundaries equal to zero so all this conspires together and it leads to the so-called Bianchi identity which is that D_A F equals to zero and that you use to show that this this form is closed okay yes

**[00:39:15–00:39:56]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

Sorry. I mentioned pullback in one place and sections in a different place. Yes. Right. Thank you. So, sorry. So, this differential is differential on P. Yes. But then, I mean, when you put it down to... So, maybe the question was about this object A alpha? Yeah. So, A alpha was the pullback of A with respect to the section. Yes.

**[00:39:58–00:40:31]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

Right. And if you want the curvature on X, you can take the exterior derivative of that A alpha, right? Yeah, so you can take the pullback of the curvature. Yeah. Get this. Okay. And so you can, so because the pullbacks, so right, so maybe one thing to mention is that pullbacks commute with the exterior derivatives. So the similar formula for the curvature you can write locally.

**[00:40:37–00:41:07]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

Is that what you're asking? No. Yeah, that's fine. But what I'm getting at is I don't understand why you have a four-form on X because I thought in order to get that, you need to pull back the F from a global section. And I don't understand why we're allowed to do that. I can understand why you have it. So this guy, as it stands, it was defined on P. Yes.

**[00:41:07–00:41:37]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

Sorry, this P is a different P. It's called P_2. So this is a differential four-form on P as it's defined. So F is a two-form on P, valued on the algebra. I multiply two copies of that and then use the invariant polynomial on the algebra to make this into a scalar. And so this becomes a four-form valued, just the number-valued four-form.

**[00:41:37–00:42:15]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

But then I said that it's not an arbitrary form, it's a basic form. So you check two things, so using the horizontality of the curvature, it's easy to verify the horizontality, but there's also a second condition that the fact that the curvature is not invariant but transforms on the adjoint action, and this polynomial which I used is invariant on the adjoint action, implies that the Lie derivative is equal to zero.

**[00:42:17–00:42:50]** §3 联络、曲率与基本形式：示性类如何落到 X 上 · 构造

So that makes this object a basic differential form, and then I quoted the theorem saying that the basic forms are the forms on the base. Oh, okay, thank you. So F is globally defined on X, but the connection might not be globally defined on X. So F is defined on P, but trace of F squared is defined on X. Okay, yeah, that's great, thank you. And this is called the characteristic class, second Chern class, so the first Pontryagin class. And so it represents, well, okay, so the fact that it's a class means that


## §4 示性类的拓扑不变性、规范群与商空间路径积分

**[00:42:50–00:43:28]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

It is actually something which is associated to the bundle itself, not necessarily to the choice of the curvature, connection. So this is the beginning of the story of topological invariance, which is quite important on its own. So I defined O_4 of P_2 by using connection on the bundle.

**[00:43:29–00:45:25]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

but you can ask what happens if I change the connection so if I go from one connection to another so both connections on P well the claim is that the difference it is actually a d of some of some three form which depends on all three ingredients but it's a wealth so this is well-defined on X so so the interesting fact is that the differential form O_4 depends on A, period. But its cohomology class depends only on the bundle. And this is what is usually called c_2. So the 2 here is the 2 here. So if you have a polynomial of higher degree, you can try to construct a high-dimensional characteristic class. They will be relevant for the high-dimensional base X. Okay.

**[00:45:25–00:46:05]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

So let me leave this as an exercise. Let's continue with this. So there was the most important term, kind of the, not important, but the non-trivial term was the term which was Q-exact. You see, the thing is that this guy, it measures, it's the integral of O_4 over X. If X has no boundary, it's just a number.

**[00:46:05–00:47:05]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

So it's just a number which depends on P. So in quantum gauge theory, sum over P's and then integrate over A's on a given P. So the space of A's, the space of connections on a given bundle, I will call, denote by A sub P. This space, A sub P itself, is actually also acted on by a group.

**[00:47:06–00:47:55]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

So there is actually a group. And so we actually want to integrate over the quotient space where the group G_P is a tricky bastard to define. It's called the group of gauge transformations. It's a subgroup of the group of diffeomorphisms of P. But of course, the general diffeomorphisms will completely break the structure of the symmetry G.

**[00:47:55–00:49:39]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

commutes with the G action but in addition they have to preserve the fibration structure so what they do so G_P is a group of maps of P to itself such that G commutes with G action and covers the identity map of the base so so in other words Let me actually call this F. So for any element of my group, so F of G dot P and any point P. So this property has to be satisfied. But that itself is not enough because that would still allow you to have some transformations which will map a fiber over one point on spacetime to another point on spacetime.

**[00:49:39–00:51:07]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

and so we don't want that we also we only want the um so it means that the projection so this is the second condition this is what it means to cover the identity map so in other words my diffeomorphism can only act along the fibers so for so it preserves the fibers so f so it's a tricky group uh in textbooks we I don't spend much time discussing it actually. It can be described as a group of sections of the bundle associated with the bundle P using the adjoint action. So it's a bundle whose fiber is a group, but the transition functions, which I start talking about, involve the adjoint versions of transition functions of the original bundle P.

**[00:51:07–00:51:41]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

If you sit on the chart, so on X alpha, F looks like a map, X alpha to the group. So locally, of course, the gauge transformations are just functions on the base valued in the group, and so that's what you usually see as a description of how the gauge transformations act. So usually...

**[00:51:48–00:52:40]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

So in other words, an element of the gauge group, I can represent it as a collection of the group valued locally defined maps with some conditions on overlaps. And so the pullback of a connection, it is also a connection. So if A is a connection, then this is also a connection. And its local representation,

**[00:52:57–00:53:39]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

differs from the local presentation of the original connection by the familiar formulas. Except that maybe I can't use left and right action. So in quantum gauge theory, we want to integrate over the space of gauge equivalence classes of connections on the given bundle, and we also want to sum over the bundles themselves, all topological types of the bundles.

**[00:53:40–00:54:47]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

So maybe there is a better language, which I haven't yet found, where we have a unified object, a connection on the bundle as a single object, and then we just divide by the group of symmetries of those pairs. My suspicion is that this is not going to be defined in the language of usual spaces with group actions, So there is a branch of mathematics which is being developed, which involves category theory, where these things are probably better placed. And so that uses the language of groupoids and algebroids, things like that. But let's not get too depressed too early. The point is that this leading term in the action which I wrote

**[00:54:47–00:55:33]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

only knows about this guy. So this is what this leading term is measured. And the second term, this Q-exact term, is what's needed to integrate over the space of connections. Now, the finite dimensional story, which I started to develop, might be a little bit misleading in the sense that in finite dimensions, you can sometimes develop the theory of integrations over P, and then

**[00:55:33–00:56:03]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

The integration over X, like a quotient space, would be just a subfield. In the infinite dimensional setting, at least the way we know how to define things now, it looks like it doesn't make sense to integrate over A sub P, but it probably makes sense to integrate over the quotient space. So this has to do with the property of quantum field theory called renormalizability, which I will not be able to...

**[00:56:04–00:57:30]** §4 示性类的拓扑不变性、规范群与商空间路径积分 · 注

So the slogan is that this is well-defined by QFT standards. I mean, integration over that is well-defined by QFT standards. But in order to kind of motivate my construction, I need to tell you something about the old-fashioned approach, something which works in finite dimensions, where we develop some theory of integrations over quotients by first working on the covering space. And so the finite dimensional model of path integral over this quotient space, so this is the so-called paradigm of cohomological field theory in the old-fashioned way. So this is Witten of late 80s, I would say.


## §5 一般范式：场、方程、对称性与反对称瞬子模空间

**[00:57:30–00:58:51]** §5 一般范式：场、方程、对称性与反对称瞬子模空间 · 定义

paradigm of fields, equations, symmetries. So in our case, the fields are basically the connections. The symmetry is the group of gauge transformations. There is a third ingredient, which I call equations, which is hidden inside psi. Psi is this Q exact term there. And so in our case, the pure N=2 super Yang-Mills theory in twisted formulation is this story of integration over the space of fields solving the equations, the equations being the anti-self-duality equation. But in general, so this is an instance, but the general story is the following. And I need to tell you about the general story because I will practically use various versions of this general story. So in general,

**[00:58:51–00:59:37]** §5 一般范式：场、方程、对称性与反对称瞬子模空间 · 定义

I assume I have some space, which I will call manifold F, F for fields. There is a group action. It doesn't have to be free. So in the case of principal bundles is where the G action is free, but not all actions are free. And the action of the gauge group, for example, is not free. And I will assume there is a vector bundle over my space of fields.

**[00:59:38–00:59:58]** §5 一般范式：场、方程、对称性与反对称瞬子模空间 · 定义

bundle of equations, hence it's called E. And so I assume that the group acts both on the base and on the bundle.

**[01:00:05–01:00:52]** §5 一般范式：场、方程、对称性与反对称瞬子模空间 · 定义

Both have G actions and they're compatible. So again, there is a commutative diagram. Okay, so now suppose there is a section. So solving the equations means looking for the zeros of that section. So what I want to learn how to do is to be able to integrate over the zero locus of this section divided by the action of the group.

**[01:00:53–01:01:22]** §5 一般范式：场、方程、对称性与反对称瞬子模空间 · 定义

So I should have added that, of course, so E is a vector bundle. It means that the fibers have a structure of vector spaces, and the group action has to preserve this vector space structure. Therefore, zero, so zero is a distinguished point in the vector space, is preserved by the group action. So this is, that's why it's a meaningful definition. So this set of zeros of the

**[01:01:22–01:02:05]** §5 一般范式：场、方程、对称性与反对称瞬子模空间 · 定义

In other words, it's a G-equivariant section. G acting on S of F is equal to S on G of F. This is what it means to be a G-equivariant, where this G action is on the total space and this G action is on the base. So this is, we call this the moduli space, the moduli space of solutions of S. And what we want to do, we want to have an integral representation for

**[01:02:06–01:03:25]** §5 一般范式：场、方程、对称性与反对称瞬子模空间 · 定义

for integrals over M. I want to learn how to integrate over M some differential forms. I want to do this in terms of the integrals over F, maybe something else. So in the present context, saying that I want to integrate something over the moduli space of solutions of self-duality or anti-self-duality equations, so it means that for every choice of P, I'm looking for a space of connections whose curvature is anti-self-dual, so remember F+, so here star depends on the choice of the metric on X, so remember X had the metric, and so two forms are mapped to two forms by the Hodge star in four dimensions.

**[01:03:25–01:04:09]** §5 一般范式：场、方程、对称性与反对称瞬子模空间 · 定义

And this is where the signature of the metric is important for the Riemannian metric, star squares to 1. And so you can decompose the space of two forms into self-dual and anti-self-dual forms. This is what we used yesterday at the level of vector spaces. So remember there were the space of two forms on R4 or two vectors splits as the sum of three-dimensional

**[01:04:09–01:05:21]** §5 一般范式：场、方程、对称性与反对称瞬子模空间 · 定义

self-dual and anti-self-dual forms. So I want to impose the restriction now on my gauge field, saying that this curvature is anti-self-dual, and I will identify the gauge fields related by gauge transformations. So why is this a reasonable problem to begin with? Mathematically, at least in terms of the number of equations and symmetries, so the gauge field A, remember it's a one form, locally it's a one form on X, so it has locally four, four Lie algebra valued components, this equation takes values here, which is a three-dimensional space, so that's a three, so this is three equations, and we identify, we divide by the action of the group, which is generated by functions, so this is

**[01:05:22–01:05:55]** §5 一般范式：场、方程、对称性与反对称瞬子模空间 · 定义

one extra degree of freedom going away so this is at least looks like a balanced problem mathematically the real check is whether the linearization of the equation is the elliptic operator and physically this will translate to the condition that the kinetic term which we will define from the action which we are going to write again gives a well-defined propagator to


## §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化

**[01:05:56–01:07:19]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

to our fields. So now let me recall the expression which I had yesterday, and then we'll try to interpret it in this paradigm. So the expression I had yesterday had four terms, or three terms, depending on how you count. So one was linear in the field chi. So chi, remember, was a self-dual two-form valued in the Lie algebra, and I will, today we'll write pi for fermions, so it's a fermionic form, plus, so psi is one form valued in the Lie algebra. Actually, when I write Lie algebra, what I really mean is the bundle associated with the principal bundle whose fiber is the Lie algebra. And this is actually sections of those bundles twisted by one form or two forms, so sigma bar

**[01:07:20–01:09:27]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

is just the algebra valued scalar so this is a Hodge star sending one forms to three forms this is one form so all this is a four-form and then the last term involves scalars only times the volume form so I want to explain the meaning of these two terms maybe okay first let me compute the action of the Q operator and then we'll so that we'll see that it can be mapped to a conventional quantum field theory so let's compute HOMFLY so that will give me if I'm not mistaken H was the auxiliary field and I don't have to write plus plus trace d A sigma so this is the bosonic part and then there is a fermionic part which is equally important so there is minus so I will organize things

**[01:09:28–01:10:16]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

in degree of the nonlinear out here, so minus, sorry, psi, I will write it like that, so I will change, integrate by parts, plus higher-order terms. So the higher-order terms involve Yukawa couplings, meaning two fermions and one boson, and what else? So let me first, they're actually important, but let me not talk about them right now.

**[01:10:16–01:10:51]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

So let's just focus on this part. So this part is the kinetic term for fermions. And so what it looks like, it looks like a pairing of a two-component, sorry, of a four-component object built out of a scalar and a self-dual two-form with a Dirac-like operator acting on another four-component object built out of psi. So this Dirac operator

**[01:10:57–01:12:29]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

This Dirac-like operator, I mean, it is a twisted version of Dirac operator, but it's the nice one because it's defined in terms of the differential forms. So it acts from the space of one forms to the space of zero forms plus two forms, all twisted by the algebra. And this is a collapsed form of the, so there's an associated Atiyah-Hitchin Singer complex, which is obtained by moving certain things around. So what you can do, you can act on the Lie algebra valued functions with the operation of covariant derivative, so dA is d plus, and then you can again act with the operation of covariant derivative from one forms to two forms, but we'll

**[01:12:29–01:12:59]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

Compose it with a projection from two forms to self-dual two forms. And so what this operator d slash is, it's the sum of the second operator plus the conjugate of the first one. It's a standard kind of operation you can do with a complex. So a complex of vector spaces is a Z-graded space, and you can collapse it into a Z2-graded space by taking the sum of all odd components and all even components.

**[01:12:59–01:13:29]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

And then by dualizing the differential, so you map this to a Dirac-like operator. And so this is the operator which defines the kinetic term for the fermions. And so your theory, our theory would be nice, would be well-behaved if this operator paired most of the fermionic modes. And so in particular, if it had at most a finite number of zero modes.

**[01:13:29–01:14:20]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

And that's what it means to be elliptic. Elliptic means that this operator and its conjugate have finite dimensional kernels. So nice problem. Actually not elliptic, but Fredholm, but also elliptic kernel. So it means that from the point of view of path integral, so the zero modes of this operator are the modes of the fields which you need to supply.

**[01:14:20–01:14:56]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

or you need to extract from the higher order terms in order for the integral to be non-zero. Because one thing I should remind you about the supermanifolds is how we integrate over them. So there is this canonical measure of ΠTM such that the integral of a function of this canonical measure is just the integral over M of the top degree form.

**[01:15:09–01:15:36]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

So by this rule, any component of alpha which has less psi than the maximal number will give zero, drops out of this integral. So in other words, for every d psi you have in the measure, you have to have psi from the integrand to be non-zero. So here, if you imagine that you have an infinite dimensional integral.

**[01:15:36–01:16:37]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

over the space of all Psi's, all Eta's, and all Chi's, then the part of the kinetic term for the fermions where this operator acts non-trivially on Psi and Chi Eta, so it will give you something quadratic in the exponent, which you can formally speaking expand and produce the top degree form, but if Some modes of psi are annihilated by this slash, so they are not present in the action, or at least not in the quadratic part of the action, and so without additional work, the integral will be simply zero. So that's one thing to keep in mind. Now, let's go, let's look at the first term. So what does the first term tell us about the dynamics of the gauge sector of the theory?

**[01:16:37–01:17:18]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

Well, as promised, this field H is the auxiliary field. It enters the Lagrangian without derivatives. So we can eliminate it just by doing the Gaussian integral or by equations of motion. So if I integrate H out, my bosonic part of the action involving A will now have two terms. So it will be the term 1 half tau_0 trace F wedge F.

**[01:17:18–01:18:09]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

integral over X, plus 1 over e_0 squared of 4, trace F plus F plus. Because remember, H is a self-dual form, so it only couples with the self-dual part of F. So that looks a bit odd, but you can rewrite this as a sum of the topological term.

**[01:18:11–01:19:30]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

multiplied by another coefficient, what we call i theta, plus, so here the full curvature is present, so the difference of this term with that, of that, so the difference between this term and that term is that this is F plus squared plus F minus squared, and this guy is F plus squared minus F minus squared, so if my tau_0 was something like theta_0 over 2 pi plus 4πi over e_0 squared, then this crazy way of writing my action with tau multiplying the topological term and then e_0 squared multiplying the norm of F plus squared is equivalent to the standard way of writing the Yang-Mills action with the theta term. So this is the standard. Now, ordinarily, we would like the path integral

**[01:19:33–01:20:13]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

of a theory defined on the spacetime manifold X to have the following property. That if you change the orientation of X, you want the path integral to be replaced by its complex conjugate. So this is a kind of Euclidean version of the time reversal symmetry in quantum mechanics. Time reversal has to do with complex conjugation. And presently, the way things are arranged, usually,

**[01:20:13–01:20:48]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

This term doesn't change sign when you change the orientation of the manifold, but this term being defined as an integral of a differential form changes sign. So if theta is real, then this is the same thing as complex conjugation. So the standard approach to quantum field theory would take the theta to be real, e_0 to be real, and so that would be the definition.

**[01:20:48–01:22:10]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

The way things were arranged yesterday with this Q operator, the actual quantity my path integral depends on is not theta_0 or e_0 squared separately, but it is this combination which I call tau. So my theory depends on tau_0, and it does not have the property that the change of orientation changes my theory to its complex conjugate because tau_0 bar does not appear at all as in Q cohomology. And partly it has to do with the fact that if I change orientation, I change the self-duality to anti-self-duality and vice versa, and so I'm changing the problem to a conjugate problem. Okay, but now, so now I want to exploit the fact that I'm interested in correlators of Q closed observables.

**[01:22:11–01:22:49]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

Therefore, I can change e_0 while keeping τ0 intact. So if I start changing e_0, which enters this part of Lagrangian, ellipsoid, but don't touch τ0, which is outside, which multiplies trace f, wedge f, then my correlation functions don't change. So what will happen if I send e_0 to 0?

**[01:22:52–01:24:32]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

Well, then, so then, so then this term disappears, and then the integral over H becomes a delta function. In other words, having E to the minus 1 over e_0 squared, F plus squared in the action, so this measure has, so this becomes localized at the locus F plus equals to zero. And if I neglect these higher order terms, Then my path integral over eta and chi is a fermionic delta function. So it tells me that psi should solve these equations. And so what is the meaning of those equations? Well, this equation tells me that psi is annihilated by the differential from omega 1 to omega 2+. And this equation tells me that psi is orthogonal to the image of the differential from omega 0.

**[01:24:32–01:25:58]** §6 Q-恰当作用量、Atiyah–Hitchin–Singer 复形与 e_0→0 局域化 · 构造

Psi is now, it's a harmonic representative of the first cohomology of Atiyah–Hitchin–Singer complex. What does this complex compute? It computes the tangent bundle or tangent space to the moduli space of instantons. So let me say it slowly. So if I take the limit e_0 squared to zero, whatever correlation function of Q-exact observables I was computing It's path-integral representation becomes localized, squished onto the locus of anti-self-dual connections in this field space divided by the group of gauge transformations because we're only dealing with gauge invariant observables. So if I try to draw a cartoon of that, so the original problem was to integrate over the still infinite dimensional space of


## §7 局域化到瞬子模空间：费米零模、稳定子与 R^4 预告

**[01:25:59–01:26:35]** §7 局域化到瞬子模空间：费米零模、稳定子与 R^4 预告 · 定理

equations of the space of gauge fields by the group of gauge transformations. So these are the G_P orbits. But now, by playing with the parameter of my family of Lagrangians, I've managed to find the finite dimensional kind of tiniest subspace. So this is this moduli space of instantons on P. Sorry, I will not repeat it. Instantons.

**[01:26:46–01:27:20]** §7 局域化到瞬子模空间：费米零模、稳定子与 R^4 预告 · 定理

So this is the A part of the story. So A is localized onto this space M. The fermions, well, so I said that I integrate out eta and chi and produce the equations of psi. And so psi essentially belongs now to the parity odd version of the tangent bundle to the moduli space of instantons. So A belongs here, psi.

**[01:27:20–01:28:35]** §7 局域化到瞬子模空间：费米零模、稳定子与 R^4 预告 · 定理

belongs here. What about sigma and sigma bar? Well, I could introduce another coefficient here, let me call it e_1 squared. And so e_1 squared will enter here. So if I send e_1 squared to infinity, that forces the scalar both sigma and sigma bar to become covariantly constant. And so it means that sigma belongs to the Lie algebra of the stabilizer of my gauge field A or its gauge equivalence class. And so if this point on my moduli space of instantons belongs to the regular orbit of the group, gauge group, so the orbit where the group was acting freely without fixed points, then the stabilizer is trivial.

**[01:28:36–01:29:20]** §7 局域化到瞬子模空间：费米零模、稳定子与 R^4 预告 · 定理

And so sigma would be zero for the smooth part of M_P. But if the moduli space develops a singularity, then the sigma direction opens up, and then my path integral needs to be, I mean, it's no longer easy to define it because I need to find some measure coming from nonlinear terms. So what we are going to do tomorrow, we're going to face these problems.

**[01:29:20–01:29:56]** §7 局域化到瞬子模空间：费米零模、稳定子与 R^4 预告 · 定理

So we're going to discuss, so tomorrow I will take X to be R4, and R4 is non-compact, so some of the things which I said so far would not be valid, and so when you work with non-compact space, the proper replacement of the gauge group will be the group of gauge transformations approaching

**[01:30:01–01:30:33]** §7 局域化到瞬子模空间：费米零模、稳定子与 R^4 预告 · 定理

Unity at infinity, sufficiently fast. So this is the group of framed gauge transformations. You see, over R4, the bundle is trivial. But so it is also not clear, this topology I was talking about, the different topological types of principal bundles, how do I classify them on R4? So one way to do this would be to embed this into some compactification.

**[01:30:33–01:31:22]** §7 局域化到瞬子模空间：费米零模、稳定子与 R^4 预告 · 定理

S4 or CP2 or other spaces, and then study gauge theory and the compactification of R4 with some boundary conditions. Well, it turns out you don't, well, it turns out there is something you can extract from that, and we will define the framed moduli space of instantons. So it will be singular, and so we will find a way of deforming the problem.

**[01:31:43–01:32:14]** §7 局域化到瞬子模空间：费米零模、稳定子与 R^4 预告 · 定理

So, we will be dealing with those issues, and in the end, we will be able to, for the unitary group, in the gauge group, we'll be able to finally come up with an expression for the integral of the moduli space of instantons of a class of observables, which will become a sum, a finite sum for a given topological type. And so, and then the remaining two lectures will be exploring the properties of this sum.


## §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类

**[01:32:14–01:32:55]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

and its connections to string theory and conformal field theory. Okay. Question. Hi. My question is that if you want to find the moduli space by quotienting it, can you find a moment map for that? It's louder. Please speak louder. Oh, sorry. When you try to find the moduli space by quotienting, can you find a moment map for such? Moment maps? Yeah. Yeah, so for R4, this equation

**[01:32:57–01:33:24]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

can be interpreted as a hyperkähler moment map for the action of the gauge group. So it's not one, it's three moment maps at the same time. Because remember, F plus is valued in the space of self dual two forms, it's a three-dimensional space. And that corresponds to the fact that on R4 you can define triplet, in fact the whole sphere, but there are three independent symplectic forms.

**[01:33:25–01:34:09]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

The symplectic forms on R4 define the symplectic form on the space of gauge fields, and the gauge group action preserves all of them, so each of them comes with the moment map, and their totality is F+. So this moduli space is actually a hyperkähler quotient. When you were performing localization at the end, and you set e_0 squared to 0, you have a term of the action trace HF. I don't understand how, in the middle board.

**[01:34:10–01:34:37]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

Trace HF, right? And I don't understand how when you integrate out H, you get the self-dual part. So you, well, I told you how, so I told you that if you know how to integrate out H when e_0 is non-zero, you'll get that. Yeah, that's the step I don't really understand how you do it. Oh, you don't understand it? Because, like, why do you get the self-dual part of F if the remaining part... Oh, because H is self-dual. Oh, okay. So this pairing, it pairs self-dual with self-dual forms.

**[01:34:37–01:35:14]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

So H is self-dual, so only self-dual part of F enters this product. That's great, thanks. So H is self-dual, see, 2+, 2 comma plus. Maybe I should say that most of what I said is completely general in this paradigm. It doesn't really matter. So let me just reinterpret the first two terms in the general setting.

**[01:35:14–01:35:52]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

So the guy is, this is H times the section, minus e_0 squared, H squared. Well, trace is replaced by some pairing, but it's... And the second term is the pairing of the vector field generated by the parameter sigma with the vector field generated by sigma bar. So V here is the vector field on the space of fields.

**[01:36:03–01:37:21]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

So that type of formulas, so that type of this action is completely general. And what this whole thing does, it gives me what's called a Mathai-Quillen, Mathai-Quillen representative of the Euler class of this bundle. So if you remember your Euler characteristics in two dimensions, so you can compute Euler characteristics of Riemann surface by counting handles, or if you do triangulation, counting vertices, edges, and faces. But you can also take a generic vector field and look for its zeros. And for each zero, you can attach a local invariant, the degree of the zero, or index of the critical point. And all your characteristics will be given by the sum of the indices of the critical points. So this is a completely general phenomenon. If you have a vector bundle,

**[01:37:21–01:37:51]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

over a manifold, it comes with a certain characteristic class, so it's a generalization of the c_2 we discussed there, it's a different type of characteristic class, which you can define in terms of differential forms, curvatures, similar to that formula, or you can define it using the generic section, and so if you take the generic section of this bundle, take the locus of zeros of that section,

**[01:37:51–01:38:20]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

assuming transversality. This locus is a cycle, and the cycle defines the cohomology class by Poincaré duality. That's the Euler class of the bundle. And so this formalism is just a way to write the integral representation for that class. So what supersymmetric gauge theory does, actually, in twisted formulation, it just gives an infinite dimensional representative of the Euler class

**[01:38:21–01:38:52]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

of some bundle over the space of connections. And the moduli space of instantons is just the cycle of zeros of that bundle, of the section of the bundle. And so it's really just representative of the Euler class of that bundle. And so my main trick in this lecture course is to use other representatives for the Euler class and to use other symmetries maybe to localize it further. Yes.

**[01:38:55–01:39:24]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

For our vector bundles or sheaves in general, do we have any stability conditions? Do we assume any stability conditions? So we'll get to that maybe tomorrow when we'll discuss this space in detail. So it will turn out that precisely the deformation of gauge theory, which makes this moduli space smooth, is the change in stability condition of the appropriate

**[01:39:25–01:40:09]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

quotient problem. So the gauge theory as it is given comes with a borderline stability condition which leads to singular spaces. But if you slightly deform it, then things become simpler. I'm sorry, could you remind me of the G_P over there? What is that and how is that acting? G_P was the gauge group of the bundle. It's this group of bundle automorphisms which commute with the group action on the bundle and cover the identity map on the base. So that group acts on the space of connections.

**[01:40:10–01:40:38]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

and the space we're interested in is the quotient space of the space of connections, modulo the gauge group. So that's an infinite dimensional space. It has functional dimension 3 because connection, remember, has functional dimension 4 and the gauge group has functional dimension 1. And so we impose, we intersect this quotient space with the zero locus of the section. So the section is kind of goes like that.

**[01:40:38–01:41:19]** §8 问答：超凯勒矩映射、Mathai–Quillen 代表元与 Euler 类 · 注

Outside is locus and here it just vanishes. So the section is the self-dual part of the curvature. And it has three components. Therefore, on the three-dimensional space, functional space, I impose three functional equations. So I'm getting something finite-dimensional in return. Okay. So further questions can be postponed to the coffee break. Let's thank Nikita again. Thank you. We'll be back 3 p.m., 3 p.m.
