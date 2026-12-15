# Nikita Nekrasov, Pre-Strings 2026, Supersymmetric Gauge Theories, Localization, and Gauge Origami · 第 5 讲（5/5）— 英文转写

全讲时长 01:36:21（5781 s）；本文件覆盖 00:00:00–01:36:19。
英文为 faster-whisper large-v3 转写 + `BLK-004_p05_fixes.tsv` 纠错后的结果，
口语未做书面化改写。本课程为黑板讲座，无讲义页，故源码 `page`/`anchor` 留空，
`section` 指向 `notes_map.md` 的课程大纲；逐块元数据见 `alignment.jsonl`。


## §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化

**[00:00:00–00:00:33]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

And so what I want to start with is type IIB string in 10 dimensions. So the spacetime would be the natural spacetime for type IIB string, which is just 10-dimensional Minkowski space. I will cheat a little, so I will work. Well, maybe I'll cheat later. So let's pretend I'm going to say something honest about it.

**[00:00:33–00:01:41]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

And so as you know, type IIB string has a host of D-branes. It has D-instantons, D1 strings, D3-branes, D5s, D7s, and D9s, but which I will not put because adding D9s modifies the theory, makes it something else. And so if you have a stack of, let's say, N, parallel Dp-branes, then at low energy, the open strings which end on those branes, the dynamics will be described by the maximal super Yang-Mills theory in appropriate number of space time dimensions. So it's a maximal super Yang-Mills in P plus 1 dimensions. In particular, if you do it in for D(-1)-instantons,

**[00:01:42–00:02:56]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

So D(-1)-branes are objects whose world volume is zero-dimensional, P plus 1. So they are like points in spacetime, the instantons in that sense. So they're instants. And so their behavior would be described by something like a zero-dimensional gauge theory, which is a matrix model. And so this matrix model will have OK, so if I do it in less exotic circumstances in p plus 1 dimensions with p is greater than 0, then the theory, so the maximal super Yang-Mills theory has the gauge field, so the gauge field has exactly p plus 1 component, and it has scalars, so this number of components of the scalars will be

**[00:02:56–00:04:10]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

The number you need to complement p plus 1 to 10. And so the bosonic part of the Yang-Mills action would have the Yang-Mills term, the kinetic terms for the scalars, and the potential term. And in addition, there are fermions. The total number of components of those fermions will be 16. So this is all in the adjoint of U(N).

**[00:04:11–00:04:40]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

Now, if I compactify some of these dimensions, so for example, it will be convenient for me to work on the product of R^8 and the two-dimensional torus, and so I can try to remain honest, and for my purposes, the torus would have to be Minkowski torus, so that the remaining compact dimensions could be still Euclidean.

**[00:04:41–00:05:30]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

So if some of these dimensions of the branes correspond to compactified dimensions, then there is an interesting relation between those theories. So I can change. So compactifying the T^2 means replacing R1 P by R P minus 3. Sorry. P minus 1.

**[00:05:30–00:06:39]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

times T^2. And so very naively, what you can see, so if you write this, if you study this theory on the partially compactified space-time and do Kaluza–Klein reduction, so think of T^2 as being small, then the components of the gauge field along the torus direction will become the additional scalars in the lower dimensional theory. So if this torus has dimensions, the directions P, P plus 1, then the components of the gauge field A sub P and A sub P plus 1 will become the new scalars, so 10 minus P, of the lower dimensional theory.

**[00:06:40–00:07:21]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

Now, in string theory, there is a duality which relates the theory on the small torus to the theory on the large torus. This is called T-duality. If you were at Nati's lecture yesterday, so he was studying quantum mechanics of a particle on a circle. So in quantum mechanics of a particle on a circle, we see a remnant of that duality, not as a symmetry of the theory, but as a symmetry of partition function.

**[00:07:21–00:07:56]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

So that was the duality which Nati didn't talk about, which exchanged the inverse temperature and the mass. But, so if you add an additional circle for the world sheet, so study maps of the two-dimensional surfaces into a circle, then you actually get a duality which will make the theories on the circle of radius R.

**[00:07:56–00:08:32]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

circumference 2πr, and the circle of radius inverse are equivalent. So that duality will exchange the momentum and winding modes. So for quantum mechanical problem, we only saw the momentum yesterday, so that was the quantum number J. And the winding, it was the winding of the instanton trajectories, but that was not a quantum number.

**[00:08:32–00:09:08]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

for the particle theory. But if you have a string, then the string can both wind around the target circle and also have a momentum around it. And so this, in two descriptions, the exchange of the momentum quantum number and volume quantum number is part of the symmetry underlying this equivalence. So this is the duality for closed strings. Now, for superstrings,

**[00:09:08–00:09:49]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

things a little bit more subtle because you also have fermions on propagating on string worldsheet and so this duality actually changes the types of worldsheet chirality those fermions have and so it doesn't, so a single T duality doesn't map the type IIB theory to itself, it maps type IIA to type IIB but doing two T dualities, because I have two torus, will map type IIB

**[00:09:51–00:10:28]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

to type IIB, but on the geometries of completely different type. So if I start with the torus, for simplicity, if I start with the torus, which is just rectangular torus of sizes R1 and R2, then the dual description will have the rectangular torus of the inverse sizes. By the way, are there any questions about this?

**[00:10:30–00:11:02]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

Well, it's too bad, because, you know, the sizes are usually measured in centimeters, so what do you measure one over the size in? That should have been the question. So there is a string scale, which is important for these transformations. So if my first torus is getting smaller and smaller, then the dual torus will be getting larger and larger. And so on the dual side,

**[00:11:02–00:11:40]** §1 从 IIB 型 D-膜到四维 N=4 超 Yang–Mills：T 对偶与紧化 · 引子

If I start, for example, with the theory on the stack of D5-branes, so that would look like a six-dimensional super Yang-Mills theory, then in the limit when R1 and R2 go to zero, I will end up with a theory on the stack of D3-branes on non-compact space. So that's the conventional story, and so there is this relation between those theories in different dimensions.


## §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造

**[00:11:40–00:12:22]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

So what I want to do today, I want to make a little tweak to this story so that this duality becomes less trivial and becomes something useful. So the first step was that start with NG5 branes wrapping T^2, so more precisely they wrap T^2 cross R^{1,3} inside T^2 cross R^8.

**[00:12:24–00:13:12]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

and take the limit R1, R2 to 0 and these D3-branes on R^{1,3} inside R^{1,9}. Okay, so the dual torus got decompactified and so it's now part of the R^{1,9}. So that's the usual story and so at lower energies this gives me N=4 U(N) super Yang-Mills theory.

**[00:13:14–00:14:21]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

and N=4 if you follow this description has gauge field and six scalars which I will denote now by phi and there is a Spin(6) symmetry acting on fields of that theory so if I'm being more precise so you don't see Spin(6) by acting on bosonic fields on bosonic fields you only see SO(6) So in order to see Spin(6), you need to be more precise, explicit about the fermions. But since we have fermions, I will be talking about the spin groups. So there is a Spin(6) symmetry, and there is a Spin(4) of Euclidean rotations acting on the vector field.

**[00:14:23–00:15:00]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

Compared to the theory we were studying, so far we were studying pure N=2 super Yang-Mills. So N=4 super Yang-Mills, it is N=2 super Yang-Mills with matter. So the two scalars out of six could be joined with a mu, so I call them 5, 5, 5 and 5, 6.

**[00:15:01–00:16:14]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

so this is the vector multiplet we've been studying so this we can combine into the field sigma and its conjugate and then the additional four scalars so this form the bosonic part of the hypermultiplet which we did not have time to discuss Now, if I wanted to study the theory on curved manifolds, so replace the Minkowski space by a Riemannian 4-manifold, then I need to somewhat, I need to be more careful with the way my fields transform under the Lorentz symmetry, because normally it would just break all supersymmetry. In string theory context, I cannot simply replace

**[00:16:14–00:17:16]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

and so on. And so on. And so on. And so on. require the metric to be Einstein in particular but since I also want to have some supersymmetry preserved we have further constraints so the Calabi-Yau constraints are an example of those so we're actually somewhat limited with the choices of geometry we can play with but so one thing which we can do is to study SU

**[00:17:16–00:18:02]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

k-holonomy manifolds. Say it again? Yeah, you could put a conformal theory on the curved manifold. A conformal theory you could put on a curved manifold. That's not a problem. There are several conformal theories one can be talking about, so I don't know which conformal theory... Yeah, yeah, there are many things which can go wrong. But you could do that. The problem is that we want to...

**[00:18:02–00:18:30]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

We want string theory to make sense on this manifold, and that's not just conformal theory. There are other things to be worried about, for example, the supersymmetry. And so I want to constrain my 10-dimensional geometry to have a special holonomy so that I can hope to have a nice supersymmetric string background.

**[00:18:30–00:19:53]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

So K could be 4. So K could be 2, 3, or 4. And the simplest thing to do that is to treat R^8 as C^4 and work on the twisted bundle. So what I want to do now, I want to replace the direct product of the two torus. and the eight-dimensional Euclidean space by fibration. So the fibers are still flat spaces, but now I want the metric on the total space to be no longer a direct product metric, but still be flat so that I'm still okay with Einstein equations, but have a holonomy. So my space X would be, mathematically, it's a quotient.

**[00:19:54–00:20:43]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

So it's a quotient of R^{10} by the action of the two-dimensional lattice, so Z cross Z, but the lattice acts by affine linear transformations. So let me split the vector in R^{10}. So I want to think of it as a sum. So let me call the vectors in R2.

**[00:20:44–00:22:23]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

is y's and vectors in R^8 is x and so my lattice action will be shifting y by so I will be translating y's for fixed and at the same time I will be rotating R^8 so for two integers in 1 and in 2 where G1 and G2 are some elements of Spin(8), the group of rotations of 8-dimensional space, which I will assume to be commuting, so that way it actually doesn't matter how I wrote the product. Is it clear what I'm doing? So I'm doing twist and shift at the same time. So now I want to glue, so I want to identify

**[00:22:23–00:23:40]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

the points obtained by those combinations of translations and rotations so since these transformations preserve the metric I'm not changing the fact that the metric on my space is flat but now the causal structure is a little bit tricky because if I make a loop so this is the base It's two torus, which is just the space of y vectors. I'm just forgetting about the x part. And then over each point in the y space sits the vector space of x's. So now if you try to make a loop here and take a point here and carry it around,

**[00:23:40–00:24:18]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

Then it will not come back, but it will come back to, so if this was the point X, then down here it will be the point, let's say it's a cycle to E1, so it's a point obtained by some rotation. So there is a distinguished section of this bundle, the zero section, so that's a copy of the torus itself, but everything else gets rotated.

**[00:24:18–00:25:02]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

If you try to find the closed loop in this geometry, closed geodesic loop, you have much fewer loops than you have in the ordinary space because only the loops which sit at the origin in R^8 close up in this geometry. So bottom line, fewer closed geodesics than on R^{10} or on the direct product.

**[00:25:06–00:25:37]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

So if you take a direct product metric, so trivial G1 or G2, then you can take any loop on the torus, place it over any point on R^8 and translate, it will be equally good geodesics in this metric. But with a twist, the boundary conditions are such that as you go around, you have to rotate, and so that's for irrational angles, for generic angles, no matter how many times you come, you make

**[00:25:37–00:26:25]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

The loop on the base, you will not come back on the fiber. So it's an interesting small deformation but quite useful. So the parameters of this deformation are the eigenvalues of G1 and G2. So since these are commuting matrices, we can simultaneously diagonalize them. Of course, these are rotation matrices, so diagonalization should be understood in the sense of

**[00:26:26–00:27:34]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

The normal form of rotation matrices. But since I mentioned, I want to impose further restrictions. And so the space being SU(4) manifold means that even though the geometric objects like vectors get transported non-trivially under the parallel transport, the SU(4) means that there is a spinor non-zero spinor, which is covariantly constant. So spinors also get rotated by the action of my twist parameters, but they get rotated in the spin representation. So this is where the fact that it's a spin group is important. Spin group has, so Spin(8) is also known as D4, has a vector 8-dimensional representation.

**[00:27:34–00:28:03]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

and has two spin representations. And so I want this twist G1 and G2 be such that they preserve a vector in one of the spin representations. And that means that, in fact, these rotations belong to a subgroup SU(4) sitting inside the spin group.

**[00:28:06–00:28:30]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

So short, long story short, if these rotations, if both of them preserve a spinor, then maybe up to a change of the orientation, which will flip the two types of spinor representations, that will define the distinguished complex structure on R^8. So R^8 will become C^4. And then...

**[00:28:30–00:30:00]** §2 扭转紧化：Spin(8) 元素、SU(4) 和乐与 R^10/(Z×Z) 商构造 · 构造

and then these rotations will be just the SU transformations of that C^4 and so they can be simultaneously diagonalized so they will have four eigenvalues each the fact that they are in the SU(4) means that the product of those eigenvalues is equal to 1 so the sum of the phases is equal to 0 and it is convenient to organize these parameters into two quadruples of complex parameters so I'm slightly simplifying messages is correct that


## §3 Calabi–Yau 五维流形 Z_ε 与包裹其上的 D5-膜

**[00:30:00–00:30:29]** §3 Calabi–Yau 五维流形 Z_ε 与包裹其上的 D5-膜 · 构造

So once I performed this procedure, so I obtained a 10-dimensional, in fact, 5-complex dimensional manifold, which depends on epsilon. So it's a Calabi-Yau 5, which is appropriate for the fifth lecture, which is the fiber bundle over an elliptic curve, so it's a T^2.

**[00:30:29–00:31:14]** §3 Calabi–Yau 五维流形 Z_ε 与包裹其上的 D5-膜 · 构造

with the complex structure which I will not talk about. So it's a bundle over T^2 with the fiber C^4 and the twist specified by the parameters epsilon. Mathematically, so this Z epsilon is the total space of a direct sum of four line bundles over the elliptic curve whose tensor product is trivial.

**[00:31:14–00:32:01]** §3 Calabi–Yau 五维流形 Z_ε 与包裹其上的 D5-膜 · 构造

So this parameter is epsilon. They should be thought of as points on the elliptic curve, which is the Jacobian of this elliptic curve. So that's the space-time. And now we want to add D-brains. So we add... Sure. The spinors are defined on the 10-dimensional space here. So, I mean, that's part of the construction. So this, I'm defining for you the...

**[00:32:01–00:32:31]** §3 Calabi–Yau 五维流形 Z_ε 与包裹其上的 D5-膜 · 构造

The space as a quotient of Euclidean space. So pick a trivial bundle, pick a flat metric here, trivial connection, and just lift these translations to the spin group. So that will define for you the transport. So this is how I am just saying that take G1 and G2 literally the image in the, so I need to, this is why the twist is specified not by the rotation.

**[00:32:31–00:33:02]** §3 Calabi–Yau 五维流形 Z_ε 与包裹其上的 D5-膜 · 构造

matrices, but the elements of the spin group. So here I'm embedding Spin(8) into Spin(1,9), which is the whole group of the whole thing. So if you're watchful, you would realize that my base torus, actually this y had to be Minkowski. But then I'm talking about complex parameters. So a little bit of fishy business going on here.

**[00:33:05–00:33:45]** §3 Calabi–Yau 五维流形 Z_ε 与包裹其上的 D5-膜 · 构造

What can I say? It's still a work in progress. So it's a better understanding of what is the complex geometry. I mean, okay, sorry. This is the good solid mathematical outcome of the little bit shaky string construction. So now we add N D5-branes, which will wrap a submanifold. So what they will wrap? They will wrap W epsilon 1 epsilon 2 over...

**[00:33:46–00:34:26]** §3 Calabi–Yau 五维流形 Z_ε 与包裹其上的 D5-膜 · 构造

So this will be a fiber. So let me split this four-dimensional space C^4. I will write it as C^4, 1, 2, 3, 4. So I'm just trying to denote the coordinates on the space adapted to the eigenbasis of my rotation matrices. So the matrices G, basically, so I can...

**[00:34:26–00:35:00]** §3 Calabi–Yau 五维流形 Z_ε 与包裹其上的 D5-膜 · 构造

So I will write it without indices. So G acting on z_i multiplies it by e^{ε_i} z_i. So G is a kind of combined rotation. And so I can split this as a sum of C^2_{1,2} and C^2_{3,4}. So this summed by rotation matrices will act by multiplying z_1 and z_2 by epsilon 1 and epsilon 2, and then this will be something transverse.

**[00:35:00–00:35:35]** §3 Calabi–Yau 五维流形 Z_ε 与包裹其上的 D5-膜 · 构造

So, I'm going to... So, inside this 10-dimensional space, there is a 6-dimensional submanifold, which is the sub-bundle over E, whose fibers are the 2-complex dimensional planes inside the 4-complex dimensional planes. And so, my D5-branes will be wrapping this 6-dimensional... So, this is 6-real or 3-complex dimensional, and this was...

**[00:35:38–00:36:43]** §3 Calabi–Yau 五维流形 Z_ε 与包裹其上的 D5-膜 · 构造

10 real 5 complex dimensional. So I said that it's a Calabi-Yau 5-fold. I didn't explain why. The point is that the holomorphic form DZ1, DZ2, DZ3, DZ4 is invariant under the SU action. This is actually what makes it an SU . And then I can multiply it by holomorphic differential on T^2 built out of these y vectors. And so that gives me holomorphic 5-form, so that's what makes this geometry Calabi-Yau 5, it's a non-compact version of the Calabi-Yau manifold, so inside I have a 3-fold which is not a Calabi-Yau in the sense that the 3-form, dz1, dz2, times dzy is not well defined.

**[00:36:46–00:37:17]** §3 Calabi–Yau 五维流形 Z_ε 与包裹其上的 D5-膜 · 构造

because under the holonomy on E, this will pick up a factor into the epsilon 1 plus into the epsilon 2. So the submanifold is not the Calabi-Yau submanifold, but the ambient space is Calabi-Yau, therefore, at least some aspects of string theory should be good. And now I'm wrapping the D5-branes over the submanifold. The crucial thing is that the normal bundle to the submanifold is such that the whole thing is Calabi-Yau. So that would effectively make the...


## §4 Ω-形变的 N=2* 理论：质量形变、参数与对称性

**[00:37:18–00:38:05]** §4 Ω-形变的 N=2* 理论：质量形变、参数与对称性 · 定义

N=4, super Yang-Mills theory, which lives on this submanifold twisted and preserve a fraction of supersymmetry. But what kind of theory is that? So now the low energy on the stack of N D5-branes on this W submanifold, so inside Z5, epsilon 1, epsilon 2, epsilon 3.

**[00:38:05–00:39:17]** §4 Ω-形变的 N=2* 理论：质量形变、参数与对称性 · 定义

Epsilon-4 is a deformed version of N=4 super Yang-Mills. So there are three parameters of deformation. And so what is this deformation does? Well, it makes it costly for things to move around along the fiber. So you can move freely along the base torus. It doesn't cost you anything, but only if you do it close to the point x equals to zero in C^4. So the moment you try to separate yourself, if you make a whole rotation, remember you'll get distorted, and so that costs some energy to the open strings, for example, because they get stretched, it costs energy. So this becomes a mass deformation. So you cannot give mass to vector fields, to gauge fields.

**[00:39:17–00:39:53]** §4 Ω-形变的 N=2* 理论：质量形变、参数与对称性 · 定义

that would be incompatible with gauge invariance. So the only thing you can give mass to is this matter hypermultiplet. So you get mass to the hypermultiplet. And remember, so we had this six, we had this four field, phi 1, phi 2, phi 3, phi 4. So in principle, you could have four different masses for four different scalars. That would be incompatible with supersymmetry.

**[00:39:53–00:40:18]** §4 Ω-形变的 N=2* 理论：质量形变、参数与对称性 · 定义

So if you want to preserve N=2 supersymmetry, you have to give the same mass to all four guys. This mass actually can be called complex, and this mass is actually equal to the parameter epsilon 3 or epsilon 4. So here you can catch me because... So these are two twist parameters for the transverse directions.

**[00:40:18–00:40:58]** §4 Ω-形变的 N=2* 理论：质量形变、参数与对称性 · 定义

So the transfer directions to the brane are described by the fluctuations of the scalar fields. So these directions are precisely normal. Well, the thing is that this theory has additional deformations, epsilon 1 and epsilon 2. So it is not the conventional super Yang-Mills theory, which has a supersymmetry closing onto the Poincaré generators, which translate spacetime.

**[00:40:58–00:41:34]** §4 Ω-形变的 N=2* 理论：质量形变、参数与对称性 · 定义

Here the translational invariance is broken because I had the origin of rotation chosen here. So it is what is called the Ω-deformed N=2 theory. The technical name for this theory is Ω-deformed N=2* super Yang-Mills. So N=2* means N=4 broken to N=2.

**[00:41:34–00:42:46]** §4 Ω-形变的 N=2* 理论：质量形变、参数与对称性 · 定义

by the mass term for the hypermultiplet. So this is what makes it N=2*. And this additional rotational deformation deforms it further to the Ω-deformed theory. So this additional deformation is precisely what was responsible for the nice localization formula we had yesterday for the for the partition function. So going over a few subtleties, from that you can actually write quite explicitly the partition function of the theory. So now it depends on the same Coulomb parameters, A1, AN. So these are the eigenvalues of the sigma field.

**[00:42:46–00:43:25]** §4 Ω-形变的 N=2* 理论：质量形变、参数与对称性 · 定义

is the scalar in the vector multiplet. So it depends now on, so instead of the parameter lambda, I will now go back to the microscopic gauge coupling tau. I will use the notation which is convenient for comparison with elliptic formulas. So usually we denote the instanton counting parameter by the letter Q.

**[00:43:25–00:44:08]** §4 Ω-形变的 N=2* 理论：质量形变、参数与对称性 · 定义

But because of the other letters Q which are used in the counting of weights, I'm using the Q slash as the notation for instanton counting parameter. So this is the instanton counting parameter. And now I have four epsilon parameters, actually only three. The sum is equal to zero. But why do I write it as four parameters? Because there is a symmetry.

**[00:44:08–00:44:40]** §4 Ω-形变的 N=2* 理论：质量形变、参数与对称性 · 定义

The whole setup had a symmetry of permutations of four parameters. So that symmetry was partly broken by my choice of the space time for the brane. So before I introduced d-brains and open strings, there was a complete symmetry permuting all four coordinates. So it was S4. But now I chose...

**[00:44:41–00:45:19]** §4 Ω-形变的 N=2* 理论：质量形变、参数与对称性 · 定义

The splitting 1, 2, 3, 4, and so this symmetry is broken down to the product of Z_2 × Z_2, so they exchange epsilon 1, epsilon 2, and they exchange epsilon 3, epsilon 4. So you could have written the argument as just three epsilons, but then the symmetry would be acting in a slightly complicated way. Okay, so this is going to be the generalization of the formula I wrote yesterday.


## §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限

**[00:45:23–00:46:51]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

but the advantage of the notation which I introduced is that the generalization can be written very simply so it's the same sum over n-tuples of Young diagrams so now I want to raise Q to the power A squared over so K is the sum over the sizes and here we just write this plethystic exponential applied to 1-Q3 over 1-Q1 inverse, 1-Q2 inverse, S lambda, S lambda, star. So this is lambda, which in practical terms means that, so this can be unpacked. This is still actually manageable, relatively manageable formula. So let me give you a taste of what this measure factor looks like.

**[00:46:58–00:48:51]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

so it's a product over the pairs of colors alpha beta and it's actually only for terms so I will use the shorthand notation a alpha beta is a alpha minus a beta and then the product over the boxes i j ah sorry I don't have enough space I will be so it's boxes remember the boxes we parameterize by a pair of pair of indices so i goes down and j goes horizontally so the first pair of factors will be a alpha beta plus epsilon 1 lambda alpha i minus j plus 1 plus epsilon 2 sorry incorrect yeah it's not okay actually so it's lambda beta i

**[00:48:52–00:49:44]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

minus j plus lambda transposed j minus i and then in numerator I write the same thing plus epsilon 3 and then here you write the similar product with the when you take a product over the boxes in the beta partition so similar thing so the geometric meaning of this of these numbers I just want to point out two things so first of all these are integers integers integers

**[00:49:44–00:50:19]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

So this expression is, as promised, it's an integer linear combination of the parameters A and epsilon, and the numerator is almost the same linear combination except that there is epsilon 3 added. So geometrically, it's easier to explain, the simplest case to interpret these numbers is when alpha is equal to beta, then what these expressions measure, they measure

**[00:50:19–00:51:11]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

the number of boxes to the right of the given box ij and the number of boxes below it so this is called the arm this is called the leg so the leg the leg goes here the arm goes here but Actually, so here we have a pair of Young diagrams, pair of partitions for the index alpha and the index beta. And so it could be that, so actually I need to measure the arm of one box relative to another Young diagram. So sometimes these numbers are negative, sometimes they're positive. So this is why these are integers, not positive integers.

**[00:51:11–00:52:31]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

case of the Plancherel measure, which is N=1 case, which somebody asked me about yesterday. So if N is equal to 1, then there is only one index, and then these numbers are always positive. Right. Very good question. So it's an exercise. So it is not obvious from the way I wrote, but it is actually equal to. And so it uses a very important feature of this weights that, in fact, I could have written this as follows. I could have kept it as a single product and then put here epsilon 4 instead of epsilon 3 and down here I would have written epsilon 1 plus epsilon 2 minus this expression. So this follows from the remarkable fact about the

**[00:52:31–00:53:01]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

I mean, mathematically, it follows from the remarkable fact about this moduli space which we, moduli space of instantons and its deformation. Remember I said it was a hyperkähler manifold. In particular, it means it's a holomorphic symplectic manifold. And so when you have a holomorphic symplectic structure, the weights which you compute for the torus action come in pairs. So for every weight, there is a weight.

**[00:53:05–00:54:07]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

of this form, because that's the weight of the symplectic form. This is what I have here. This is the same weight. So this formula, localization formula will organize itself into something like that. W plus epsilon 3 over W, epsilon 1 plus epsilon 2 minus W, and then epsilon 1 plus epsilon 2 plus epsilon 3 minus W, but this is equal to So this is equal to negative epsilon 4 because of this SU(4) constraint. So this is W plus epsilon 3, W plus epsilon 4, W, W minus epsilon 1 minus epsilon 2. So this is manifestly invariant under the exchange of epsilon 3, epsilon 4, and epsilon 1, epsilon 2.

**[00:54:07–00:54:37]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

Sorry, it is manifest invariant on the exchange of epsilon 3, epsilon 4. It is not yet manifest invariant on the exchange of epsilon 1, epsilon 2 because that could change W. And that exchange has to do with the fact that for every partition, there is a transposed partition. So that symmetry is restored by summing over different fixed points. But the tricky symmetry is the one which I've broken here by choosing to write

**[00:54:37–00:55:06]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

Q3 and not Q4. I could have written Q4. It's actually restored at the level of the instanton contributions. It is a bit trickier actually to maintain it at the level of the perturbative contribution, so it has to do with interesting anomalies of, but I will not, I don't have time to discuss that. Yes, question?

**[00:55:09–00:55:44]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

Well, it depends on how you take the limit. So the conventional larger limit eliminates instantons. So the conventional larger limit for gauge theory is to scale the gauge coupling to zero and to infinity while keeping the 't Hooft coupling fixed. So that means that this Q parameter goes to zero.

**[00:55:44–00:56:46]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

just plain goes to zero. So all the non-perturbative effects disappear and you are left with just the one loop contribution. So when people use this formalism to test holography or, I don't know, some resurgence in ankles for super Yang-Mills, what they're actually doing, they're taking this trivial one loop effect and Explore the properties of the single counterintegral which converts it to, let's say, sphere partition function. So they are not learning anything about the real nonperturbative physics of N=4 in that way. But PR is PR. But there are other limits one can do. And so you can ask how to get the pure super Yang–Mills. So the theory we start with, how to get that theory from this formalism.

**[00:56:46–00:57:11]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

And that can be done in a different limit. So there are other limits one can take. And so one limit is to take epsilon 3 to infinity, Q to 0. But now, so Q, remember, Q is exponential. And in terms of the couplings, it's the minus 8π²/g² plus i theta.

**[00:57:12–00:57:47]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

This theta is the same theta Nati had yesterday but adapted to a different dimensionality of the problem. So I can take a limit when Q to the power times epsilon 3 to the power 2N is kept finite. So why such a limit? Well, you can see from this expression, if epsilon 3 is very large, then it will dominate each term in the numerator.

**[00:57:47–00:58:51]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

All these complications will be irrelevant, so this whole thing will go to epsilon 3 to the power, just the number of factors in this product, and the number of factors in this product is exactly 2Nk, because I have the size of lambda alpha, the size of lambda beta, and then the sum over alpha and beta, so it's that number, times the times Q to the K. So this is the pre-factor from here. So Q goes to 0, but this goes to infinity, and so this combines to 2NK finite. So this is the flow to the pure super Yang-Mills theory. And so in that description, there's no cutoff. Everything was finite. We just generated the low energy scale by starting with the ultraviolet.

**[00:58:51–00:59:21]** §5 瞬子配分函数的推广：杨图求和、测度因子与纯 SYM 极限 · 定理

asymptotically conformal theory, and perturbating, giving a mass, large mass to some of the fields so that they essentially decouple, but the way we keep scaling the mass and the microscopic gauge coupling left us with a finite lower energy scale and non-perturbative physics, which is still here. So effectively what it will do, it will replace Q by lambda here and just eliminate Q3 in this numerator.


## §6 qq-特征标、相交膜与规范折纸

**[00:59:23–00:59:58]** §6 qq-特征标、相交膜与规范折纸 · 构造

Okay, so now I want to speed up a little bit and explain about the observables, which I introduced yesterday. So the question is, can we interpret the local observables in gauge theory in the language of branes, which we were discussing here? And so it turns out that this observable, Y, X plus epsilon 1 plus epsilon 2, plus, so...

**[00:59:59–01:01:12]** §6 qq-特征标、相交膜与规范折纸 · 构造

Ah. so let's do now theory with epsilon 3 finite then it turns out that this combination y plus lambda over y which I wrote yesterday gets an nontrivial generalization so now it becomes it actually becomes an infinite series and it took me some time to compute it with enough accuracy to recognize a certain structure so originally I was working in the theory in the limit when epsilon goes to 0, epsilon 1, epsilon 2. And so you don't see such a factor. Again, it's a... So here you can ask, how about the symmetry exchanging epsilon 1 and epsilon 2? Well, this combination is actually is symmetric, again, because of the fact that the sum of four guys is equal to 0.

**[01:01:13–01:01:52]** §6 qq-特征标、相交膜与规范折纸 · 构造

So this is negative epsilon 2 plus epsilon 3, and this is negative epsilon 2 plus epsilon 4. So you can exchange epsilon 2, epsilon 1. It's actually an infinite sum. So the nice observable, which is called the qq-character for N=2* theory, it's an infinite sum. So it's a sum, and so when you recognize what is this sum over, it's a sum over a single partition, and then there is some ratio of things.

**[01:01:55–01:02:39]** §6 qq-特征标、相交膜与规范折纸 · 构造

taken over, again, the product over there, addable and removable boxes, but now the contents of those boxes are counted with different coefficients, with coefficients epsilon 1, epsilon 2, similar things, and then some rational function epsilon 1, epsilon 3, and epsilon 4. So what's so special about this crazy combination of observables?

**[01:02:39–01:03:15]** §6 qq-特征标、相交膜与规范折纸 · 构造

The special fact about it is that it has access to non-trivial relations between the instanton contributions of different instanton charge. So the main claim is that if I call this the observable X of X, the expectation value in N=2* theory with epsilons has no poles in x.

**[01:03:16–01:03:49]** §6 qq-特征标、相交膜与规范折纸 · 构造

So each term, the expectation value of each contribution, of each summand here, in a particular instanton sector, given by a particular set of partitions, has a complicated structure of poles and zeros, but they cancel in the whole sum. And so you can ask, but what does it come from? So where do I get such an expression from? And the hint is that these contents are measured using epsilon 3 and epsilon 4.

**[01:03:49–01:04:35]** §6 qq-特征标、相交膜与规范折纸 · 构造

And when you look carefully about this pre-factor, so I gave you one example of that, you realize this is actually an integral over an auxiliary moduli space of instantons. So this X of X is actually the sum over the moduli space of instantons of charge K of rank 1, but these instantons now are living on the plane C^2_{34}.

**[01:04:36–01:05:14]** §6 qq-特征标、相交膜与规范折纸 · 构造

and then some class. So then you ask yourself, okay, how do I engineer such an observable? So where could it come from? So there is an auxiliary gauge theory, four-dimensional gauge theory. So these are the instantons in that gauge theory. And now this epsilon-1 dependence is such that it looks like N=2* gauge theory with mass epsilon-1. So playing the role of the mass.

**[01:05:21–01:05:57]** §6 qq-特征标、相交膜与规范折纸 · 构造

So where is it in this construction which I sketched? So I had N D5-branes macroscopically spanning the complex plane C^2_{12}, and somewhere here there is another theory living on the transverse plane C^2_{34}. And so here the rank is 1. I'm summing over a single partition.

**[01:05:57–01:06:40]** §6 qq-特征标、相交膜与规范折纸 · 构造

And what's miraculous is that, so I have, here I have a summation of instantons, and here I have a summation of instantons, and I'm weighting the instantons with the same parameter Q. So it means that these are kind of, these instantons are shared between the two components of the spacetime. So long story short, you just need to study the configuration of intersecting branes. So add D5-brane.

**[01:06:45–01:07:28]** §6 qq-特征标、相交膜与规范折纸 · 构造

C^2_{34}. So it's a different sub-bundle. So it intersects the plane on which the four-dimensional space on which the rank-N theory lives at one point. And so to the low-energy observer who lives here, this additional theory just looks like a local operator coming from something very heavy. So it's something which sits here. And so that's the observable.

**[01:07:28–01:08:10]** §6 qq-特征标、相交膜与规范折纸 · 构造

that we are computing here. But really, fundamentally, this is just a partition function of a combined system, combined theory consisting of n branes stretched in this direction and one brane stretched in that direction. And the parameter x is nothing but the Coulomb parameter, Coulomb modulus of that theory.

**[01:08:11–01:08:36]** §6 qq-特征标、相交膜与规范折纸 · 构造

String theoretically. So now if you have a combined system of branes stretching this way and that way, you have different types of open strings. So you have open strings which end with both ends on the horizontal brane. So those will furnish the degrees of freedom of U(N) gauge theory. You have open strings which with both ends on that brane, those furnish the fields of U(N) gauge theory. But there is a new sector.

**[01:08:41–01:09:12]** §6 qq-特征标、相交膜与规范折纸 · 构造

coming from the branes which with one end, coming from strings with one end on horizontal brane and one end on the vertical brane. So it is integrating out those strings that I produce these couplings. So this is from the H strings. So those products, those ratios of Y-observables are precisely the contributions of those off-diagonal modes. Whereas...

**[01:09:14–01:09:45]** §6 qq-特征标、相交膜与规范折纸 · 构造

This pre-factor comes from the vertical-vertical strings. So these are the weights for the instanton integration on the vertical brane. And so that's the beginning of a beautiful story where after some trials and errors you realize that you can study more general configurations. You don't have to study only transversal brane intersections. You can study more sophisticated arrangements.

**[01:09:56–01:11:17]** §6 qq-特征标、相交膜与规范折纸 · 构造

So you can have N_{AB} branes wrapping C^2_{AB} inside C^4, and you can study the combined system. So viewed from the point of view of the observer living on one of these sheets, those would correspond to local, so point-like, and surface-like observables. So you get surface observables when you have things which intersect along a complex line. For example, you can have C^2_{12} theory coupled to C^2_{13} theory. So these two four-dimensional theories share a two-dimensional space, so there are some degrees of freedom which propagate along a two-dimensional kind of cosmic string inside the four-dimensional space-time.

**[01:11:17–01:12:03]** §6 qq-特征标、相交膜与规范折纸 · 构造

and so this can be analyzed using this formalism producing interesting formulas and in particular you can get so this whole thing is called gauge origami because if you try to draw this you see a lot of folded pieces of paper hence the name so you can have six stacks of branes in addition and that's probably the most interesting part of the story you can do orbifolds


## §7 轨道流形、ADE 箭图与 BPS/CFT 对应

**[01:12:03–01:12:39]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

So you can make these spaces, so these spaces so far were locally flat, so there were some singularities coming from intersections of those branes, but you can make things even more interesting by performing orbifolds by some discrete subgroups of the group SU(4), and so that way we can get, let me sketch two important outcomes.

**[01:12:39–01:14:04]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

so additional orbit faults so let's let's go back to the theory so let's let's study the setup which we start with with the so I had the rank n theory on C^2_{12} and maybe rank p theory on C^2_{34} so this is this setup is sometimes called the crossed instantons so this configuration is like a cross except it's a quaternionic cross and my instantons are living on that so what one can do, one can pick a subgroup finite dimensional, finite subgroup of SU so there is an ADE classification of these subgroups and adapt the setup to the string construction where you place your original string theory on the orbifold so the orbifold will be so the group gamma will be acting on the SU(4) part

**[01:14:06–01:14:53]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

So let me just state the result. The result is that instead of the U(N) theory, we'll now get the Quiver theory. So Quiver will be one of the affine Dynkin diagrams of ADE type. So here this classification, depending on the type of the group gamma you choose. So these are A type, these are D type, and then there are E6 hat.

**[01:15:02–01:16:25]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

So there are two series and three exceptional cases. So the gauge groups which you get will be the factors will be labeled by the vertices of the diagram, and the ranks will be given by the Dynkin labels. So these are the dimensions of irreducible representations of the group gamma. So for the A-type, you'll get the circular quiver with all ranks equal to N. For D-type, you will have N and then 2N, 2N. And for 6 will be N, 2N, 3N, 2N, 2N, N, N.

**[01:16:25–01:17:06]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

and so on. So these numbers, what they do, they solve the equation. So you can check that for each node, twice the rank of the group at the node is equal to the sum of the ranks of the groups at the neighboring nodes. And so this is the gauge group, and the bifundamental content is also depicted by the diagram. These are the hypermultiplets and the bifundamental representation corresponding to the edges.

**[01:17:06–01:17:36]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

In particular, so this theory has many more couplings, so there are coupling constants, Q, I, for each node, so the string theory origin is that they come from the twisted sectors, in the closed strings in the twisted sector, so you can play with those parameters and, for example, you can send some of these couplings to zero, that way...

**[01:17:36–01:18:54]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

you can decouple some of the nodes and make, create theories with fundamental hypermultiplets as opposed to bifundamental so in that way you can simplify some of these formulas and so people explore this main property that the expectation value of such observable has no poles in X and from that one can derive various differential equations on correlation functions, and discovers that these equations were written many, many years ago in a completely different context, in the context of two-dimensional conformal field theories, and so that's the strength, this is the strengthening of the BPS CFT correspondence. One derives in particular BPZ and KZ and KZB equations.

**[01:18:58–01:19:42]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

So this is in four dimensions, right? So these are the equations on BPS correlators in four dimensions, but the equations happen to be the equations from two-dimensional CFT. So that's the correspondence. The second type of orbifolds, which is useful to study, are the orbifolds which involve spacetime itself. Yes? Yes, yes. In fact...

**[01:19:42–01:20:12]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

If you do it properly, the technical term is that we're studying regular branes, not fractional, but regular branes at orbifold singularity. That theory is not only N=2 supersymmetric, it is N=2 superconformal in the UV. We studied mass-deformed version. This orbifolding can be carried over and write a more sophisticated formula of that type.

**[01:20:13–01:20:50]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

But what's interesting is that since this orbifolding does something non-trivial to this transfer space, which happens to be the space on which this auxiliary theory lives. So now these qq-characters are obtained by integrating over the moduli space of instantons on the ALE spaces. So you see this space, if you resolve singularities, becomes the asymptotically local Euclidean space.

**[01:20:50–01:22:04]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

and the instanton moduli space, so that space was studied by Nakajima in particular who found long time ago that the cohomology of those spaces realize their representations of Kac–Moody algebras and so now we have a kind of new use for those spaces so they furnish their observables in quiver gauge theories whose expectation values are you have this nice regularity property from which the equations follow and so the second type of observables is obtained by taking the orbifold let's say I will take the Z_N orbifold acting on the visible part of spacetime by rotations in the plane in the two-dimensional real plane and compensating so by saying let's say

**[01:22:10–01:23:18]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

so this group has to be embedded into the group SU(4) in order to preserve spacetime supersymmetry so one way to embed it is to make it act on let's say the fourth coordinate in the opposite weight compared to the weight of z_2 so this is not always compatible with the gamma group so it is compatible so works for Gamma of A type. And so this type of orbifolding leads to surface defects in 4d gauge theory. The idea being that as a complex manifold, so if I take C^2_{12}, and mod out by Z_N acting in this space, as a complex manifold, it is isomorphic to C^2. You simply use the coordinates z_2^N as the new coordinate.

**[01:23:19–01:23:50]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

but of course this map has some singularity at z_2 = 0 and this is where this defect is sitting so you can model the theory with defect by a theory without defect living on the covering space and so it's a very useful trick and so this has been studied and this is where you get the KZ and KZB equations from but if you, so this is, but it's, it works only for the A-type theories

**[01:23:50–01:25:01]** §7 轨道流形、ADE 箭图与 BPS/CFT 对应 · 定理

And for the D and E type theories, this group has to be extended, again, similar to what Nati was talking about yesterday. So Z_N actually gets extended to Z_{2n}, and you make it act on z_3, z_4 by the simultaneous rotation. And so that gives you different type of defects for which one can also write equations, but not yet been identified with equations in CFT. So this is what Norton Lee, for example, is working on. So I hope I've kind of painted with the, you know, white strokes some picture of an interesting class of theories and computations one can do with them. We, of course, we're very far from the original goal of understanding the transition from the ultraviolet


## §8 总结、未完成问题与问答

**[01:25:02–01:25:31]** §8 总结、未完成问题与问答 · 题外

description of gauge theory to its infrared effective description, but we've gained some mileage, and I'm hopeful that we can progress further, and in particular, the difficult question of finding the right degrees of freedom for describing low energy gauge theory, I think, might be found.

**[01:25:31–01:26:06]** §8 总结、未完成问题与问答 · 题外

continuing along the slides. Thank you for your attention. Thank you. Thank you so much, Nikita. So, you want to take some questions? Yes, sure. Yeah, there are some questions, maybe, yeah. Professor, here, when we're computing the partition function, we're considering the gauge theory of U(N). Is that N the same N as the N D5-branes wrapping? Yes, yes. Okay, so how is that, like...

**[01:26:07–01:26:34]** §8 总结、未完成问题与问答 · 题外

So I can actually, maybe I should explain, comment on something. So remember in the setup, which I was explaining, so we are in 10 dimensions. And so here I used four dimensions and another four dimensions, but there is this additional two dimensions, which if you follow the logic carefully, this was the torus, the dual.

**[01:26:35–01:27:08]** §8 总结、未完成问题与问答 · 题外

torus, which in the limit, we work in the compactified. So there is additional two dimensions. And so when I draw this picture, I have to specify where on that transverse plane my branes are sitting. So they feel this space, but they are point-like on that space. And so those points are precisely the parameters A1, A2, AN, and the parameter X. So these are...

**[01:27:08–01:28:20]** §8 总结、未完成问题与问答 · 题外

complex parameters. So that's maybe one way to see that that N is that N. So I have N A's, one X, and then one way to interpret this instanton contributions is to say that I had, so the instantons in string theory picture came from D1 strings wrapping the base. So they're all here, but They're also somewhere here. And so those points which I drew yesterday when I was taking A1, A2, and so on, and then was stepping distance epsilon 1 or epsilon 2 out, these are precisely the positions of those dual districts. And so some of them in that formula, so we have now additional shadow of the point X, which is now measured in steps of epsilon 3 and epsilon 4.

**[01:28:20–01:28:48]** §8 总结、未完成问题与问答 · 题外

These are epsilon 1, epsilon 2. So this is maybe a few more details which clarify the picture. Any more questions? Yeah. Oh, when you gauge the Z_N symmetry on the string at the end and you get your surface defects, which... Don't gauge, so it's all before. Yeah, but isn't all before being the same as gauging on the worldsheet? Are they different? On the worldsheet, yes, yes, but we are...

**[01:28:48–01:29:17]** §8 总结、未完成问题与问答 · 题外

But I'm not describing it in worldsheet terms. Oh, yeah, that's fair. This is the space-time description. Yeah, sure, sure. So when you do the Z_N orbifold and you get these surface operators in your Yang–Mills, do we know what these surface defects are? So we have some, yeah. So we engage theory terms. These are singularities where the curvature...

**[01:29:18–01:29:50]** §8 总结、未完成问题与问答 · 题外

The fundamental curvature has a delta function singularity. Okay. So it will be singularity localized at z_2 = 0 point. The coefficient of this delta function singularity can depend on z_1 and z_2, z_1 and ar z_1. And so what it describes, it describes a map from the line, complex line, the plane, C1.

**[01:29:50–01:30:27]** §8 总结、未完成问题与问答 · 题外

to an orbit of this residue under the group So the generic residue would define the flag variety. So this is the complete flag variety, U(N) over (U(1))^N. And so the surface defects, they are kind of two-dimensional sigma models valued in the flag varieties or in some vector bundles of flag varieties coupled to the supersymmetric gauge theory in the bulk. Is that the same as a 't 't Hooft monopole?

**[01:30:27–01:31:10]** §8 总结、未完成问题与问答 · 题外

because you're drilling out... No, no, 't Hooft monopoles are line defects. Oh, okay, okay. So these are surface defects. These are, yeah, they don't correspond to a particle in theory. So these are really something which you bring into the theory as an observer. Okay, thank you. Yes, yes, so that's a good, good, good question, point. See, so what this observer sees...

**[01:31:10–01:31:42]** §8 总结、未完成问题与问答 · 题外

So she sees N=2* theory with gauge group U(N) with a mass epsilon 3. But there is another observer who sits here. So she sees U(1) theory with also N=2*, but with a mass epsilon 1. So there are different theories on different spaces interacting through a local defect. So they share, there is a kind of junction, if you like.

**[01:31:43–01:32:10]** §8 总结、未完成问题与问答 · 题外

It's like in Josephson junctions, you have two wires, one wire carries one theory, another wire carries another theory, but then you bring them in contact, and you can probe one theory by another. So the reason why this mass is epsilon-1 is that this rotation, the setup used some twist, and so the twist, the mass is the way the twist acts on the normal direction to the brane.

**[01:32:11–01:32:43]** §8 总结、未完成问题与问答 · 题外

For these branes, the tangent directions are 1 and 2, and 3 and 4 are normal directions. But for this brane, the tangent directions are 1 and 2, sorry, the tangent directions are 3 and 4, and normal directions are 1 and 2. So here is 3, 4, and this is 1, 2. So the mass of the matter field is the twist of the transverse direction. So in this more general origami story,

**[01:32:43–01:33:23]** §8 总结、未完成问题与问答 · 题外

You will have, you know, theories living on the A-B brane, and then the masses will be epsilon C and epsilon D for the complement. Any more questions? So what kind of guess theories we can extend this localization beyond U(N)? Very good question. So, well, first of all, these are quiver theories, but of course they're all products of U(N)s. So the method which I'm using...

**[01:33:23–01:34:23]** §8 总结、未完成问题与问答 · 题外

So far, I used the compactification of the moduli space of instantons by the torsion-free sheaves or the noncommutativity of instantons. So that only works for U(N). For classical gauge groups, orthogonal or symplectic, there is an ADHM construction for the singular moduli space. So for some theories, which are asymptotically free, You can use other cohomology theories to compute things. You cannot do it by localization the way I did it, because then you really have a singular locus. But there are some cohomology theories which deal with singular spaces, like intersection cohomology of Goresky and MacPherson. But it doesn't cover the interesting cases of asymptotically conformal theory, so it's not satisfactory. So there is a program which I've been trying to explore for...

**[01:34:24–01:34:52]** §8 总结、未完成问题与问答 · 题外

The program uses very large compactification of the moduli space of instantons, which works for any gauge group, which uses the idea of Michael Atiyah from a long time ago that gauge instantons in four dimensions can be mapped to the sigma model instantons in two dimensions.

**[01:34:52–01:35:23]** §8 总结、未完成问题与问答 · 题外

for the target space being the affine Grassmannian, so the loop space of the group. So you can use Kontsevich stable map compactification to get a space, smooth space on which you can do localization like I did so far. The price, unfortunately, at the moment is still too high because you have many, many, many fixed points. You have much more.

**[01:35:23–01:35:52]** §8 总结、未完成问题与问答 · 题外

combinatorics to deal with then just enumeration of partitions. So this is just, it's technically complicated, but conceptually it is possible. So in that way, we can do any gauge group, any matter representation, sky's the limit. Maybe with the advancement of AI, it could become automated or something. Thanks.

**[01:35:55–01:36:19]** §8 总结、未完成问题与问答 · 题外

Okay, then maybe if we have no more questions. Let us thank Nikita. Nikita, we are grateful to have you at CIMIS and lecturer at our school. Thank you so much. Thank you. And we'll be back in 20 minutes for Nathan Seiberg's lecture.
