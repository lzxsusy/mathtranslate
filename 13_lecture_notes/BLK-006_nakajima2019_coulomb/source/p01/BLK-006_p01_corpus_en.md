# Hiraku Nakajima, ICTP 2019, Coulomb Branches of 3d N=4 Gauge Theories · 第 1 讲（1/3）— 英文转写

全讲时长 01:07:14（4034 s）；本文件覆盖 00:00:09–01:07:00。
英文为 faster-whisper large-v3 转写 + `BLK-006_p01_fixes.tsv` 纠错后的结果，
口语未做书面化改写。本课程为黑板讲座，无讲义页，故 `page`/`anchor` 留空，
`section` 指向 `notes_map.md` 的课程大纲；逐块元数据见 `alignment.jsonl`。


## §1 开场、输入数据与物理动机

**[00:00:09–00:00:43]** §1 开场、输入数据与物理动机 · 引子

Okay, so I'd like to thank other organizers for invitation and give me a chance to talk here. So I will talk on Coulomb branch of supersymmetric gauge theory, which I'm working on with Braverman and Finkelberg for several years. So we write, we wrote several papers on the subject, sometimes with other colleagues.

**[00:00:46–00:01:17]** §1 开场、输入数据与物理动机 · 引子

So in these works, we try to give a mathematical rigorous definitions on what physicists call Coulomb branch of the gauge theory. So the first talk is about the motivation and some basic idea of the definition of our, basic idea behind our definition, mathematical definition of the Coulomb branch. So the input data is the following. So G is a complex reductive group.

**[00:01:23–00:01:59]** §1 开场、输入数据与物理动机 · 引子

it's a general linear group and sometimes we also consider a maximal compact subgroup so for GLN it's a unitary group and I take M so this is a symplectic representation of G so when you consider a maximal compact subgroup this is a cotangent group.

**[00:02:09–00:03:17]** §1 开场、输入数据与物理动机 · 引子

representation of the maximal compact subgroup. So symplectic representation mean that, so this is a usual representation and also M is a symplectic vector space which is preserved by the group G. So this particular example which, in fact later I will assume this assumption. So if N is a complex representation of G, then you just take direct sum with its dual representation, it has a natural symplectic form and this is a particular example of a symplectic representation. Then, a physicist assigns to the the data a 4d N=2 supersymmetric gauge theory and then by, also by, compactification by S^1, so you get 3d N=4.


## §2 Higgs/Coulomb 分支、超 Kähler 商与量子化

**[00:03:25–00:04:29]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

so this is a quantum field theory and so mathematically it's not clear what it is about there is no rigorous definition but anyway so given G and M you consider connections on the principal G_C bundles and so this is basically a connection, G_C connection, plus spinors with values in M. So since M is a representation of G or G_C, so you can consider the associated vector bundle for the given G_C bundle and take tensor product with spinner bundle and you consider the section.

**[00:04:29–00:06:00]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

of the quantum fields, and you introduce certain Lagrangian, take a path integral, and you consider a quantum field theory. Those are the quantum field theory which physicists consider. Then, from them, they assign the so-called Higgs branch, and also Coulomb branches. So this is a hyper-Kähler manifold, C-star action, SO(3) action, preserving the Riemannian metric, but rotating, in fact, with SU2 action. So in my lecture, we only see the S^1 action in SU(2) action, possibly with singularities. And Higgs branch is easy to do.

**[00:06:00–00:06:44]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

define, so Higgs branch is, this is hyper Kähler quotient of M by G, G or G_C, so I use the following notation, M triple slash G, so this is a symplectic reduction, so you have moment map and take affine algebraic geometric quotient, mu inverse zero is affine variety and take.

**[00:06:44–00:07:38]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

GIT quotient, or it is also different, so if you consider hyper-Kähler moment map, so this is this funny, fancy mu is hyper-Kähler moment map, take zero. And the Coulomb branch is more difficult to define, and at least, so we define the Coulomb branch as a affine algebraic variety, symplectic structure, holomorphic symplectic, on regular locus.

**[00:07:41–00:08:40]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

together with, oh, by the way, so I should say that this SU2 action is induced from SU2 action on M given by the cotangent magnetic field. SU2 is considered as pure. It's going to number with absolute value one. So you have multiplication and descent to the quotient space. So I drag to explain this. Yeah, blackboard is too small, so I need to erase. I hope this is readable. Is this readable from the back? Ah, I even don't have eraser somewhere.

**[00:08:45–00:09:27]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

What? Ah, this one? So eraser depends on the country, so each country have different eraser, so I believe Japan has most advanced eraser, so if you have a chance to visit us, just you will see, and we have eraser cleaner that is really good industry in Japan. So anyway, this is what I want to say. Ah, another assumption, maybe, when, when...

**[00:09:28–00:10:58]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

M, as I said, M is N plus N. And also, in fact, it is interesting that, so byproduct of our construction, so which seems to be not recognized in physics. until recently also. So this is quantization. So in general, if X is affine algebraic variety with four-dimensional symplectic structure or maybe Poisson structure in more general. So it means, in particular, the coordinate ring of X has Poisson bracket with the usual properties of the Poisson bracket ripening through.

**[00:10:59–00:12:00]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

then we say H-bar, so this is algebra over polynomial in one variable with variable H-bar is a quantization of X by definition, so if you make H-bar to be zero, so which, I mean, you just take this quotient, so this is isomorphic coordinate ring of the variety, and the second, so if you take function F, take F and G, then the Poisson bracket FG is recovered by the following formula, so you take leaf,

**[00:12:00–00:12:50]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

of F and G, and take commutator, then at H bar equals zero, this becomes commutative ring, so if you take commutator, this is divisible by H bar, so this is equal to Poisson bracket, up to maybe this, module, module, module H bar. So this is a usual way to define Poisson bracket.

**[00:12:50–00:13:20]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

if you have a non-commutative deformation of a commutative algebra, then you define Poisson blockade in this formula. So you get Poisson algebra. And conversely, if you have Poisson algebra, then you ask whether this kind of non-commutative deformation exists or not. And when you find such non-commutative, it is called that it is a quantization mix.

**[00:13:21–00:13:53]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

and for Higgs branch, at least when m is n, so example, maybe I can write it here, so if m is N ⊕ N^*, then you consider differential operator, h bar, more precise, h bar differential operator, ring of h bar differential operator.

**[00:14:00–00:14:31]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

on N, so you take a half Lagrangian subspace and you consider a differential. H-bar differential operator is something like H-bar times differential. Then you have the commutation relation with variable X, and if you specialize H-bar equal to zero, then you get symplectic form like this.

**[00:14:31–00:15:56]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

and so this is a quantization, this is a quantization of just the C of N ⊕ N^* or maybe just variety and Higgs branch is a reduction and there's, so reduction is a basically algebraic procedure so first you take the level set of the moment and then take invariant part so So you have, maybe, yeah, this is a little too small, maybe I'll just erase this Then you have the so-called quantum Hamiltonian reduction It's not so difficult, but I, for the sake of time, I don't recall it So basically you take the levels at the moment, but take the variance Then you get quantization So this is for Higgs branch And so our definition

**[00:15:56–00:17:47]** §2 Higgs/Coulomb 分支、超 Kähler 商与量子化 · 引子

it automatically gives also the quantization. in this sense. In fact, that is the way how we define the symplectic structure. So we introduce quantization of the Coulomb simultaneous and define the formula which I just erased gives a symplectic form of this Coulomb branch. So I hope this is somehow from it becomes a little bit clear how we approach this problem. So I'm just trying to define the variety itself. So we think that the ring of function on the variety is more fundamental. Maybe I forget to mention that I denote the Coulomb branch by MC, coordinate ring of MC.


## §3 Coulomb 分支的坐标环、monopole 算符与二维 TQFT

**[00:17:49–00:18:38]** §3 Coulomb 分支的坐标环、monopole 算符与二维 TQFT · 构造

So this is a MC, as I said, MC is alpha and algebraic variety and we consider polynomial functions on MC So this is of MC, and in fact MC will be recovered, so if you use the construction, standard construction, geometric geometry, so once you have the commutative ring with several nice properties, then you can recover the variety as its spectrum, so you consider space of medials and put some topologians, consider.

**[00:18:39–00:19:19]** §3 Coulomb 分支的坐标环、monopole 算符与二维 TQFT · 构造

functions only. I will not record it, this is standard. So for affine algebraic variety it is the same as defining the affine variety and also this commutative. So I rather construct this commutatively. And in fact this is called chiral ring in physics or sometimes called ring of, ring of monopolar operators.

**[00:19:26–00:20:00]** §3 Coulomb 分支的坐标环、monopole 算符与二维 TQFT · 构造

So the element of this ring is called the monopole operator So this is the operator acting on the Hilbert space in quantum field theory So how you should consider these monopole operators So take a point and its neighborhood, small neighborhood in R^3

**[00:20:05–00:21:06]** §3 Coulomb 分支的坐标环、monopole 算符与二维 TQFT · 构造

So I cannot write the three-dimensional picture, but this is a picture in 3D, and I have a point. And the boundary, boundary is minus two sphere. Then, so if you have quantum field theory, then quantum field theory gives a partition function, which is a number assigned for three manifolds given by path integral over the space of all fields. And if you have this kind of boundary, three manifold with boundary, then you consider the space of boundary conditions. And this function, partition function depends on the boundary condition. So it gives element in the space of function on this boundary condition.

**[00:21:06–00:21:51]** §3 Coulomb 分支的坐标环、monopole 算符与二维 TQFT · 构造

So from this, for physics to assign the quantum Hilbert space So I hope you, so you are familiar with Atiyah Segal's axiomatic approach to topological quantum field theory So for three manifolds you assign numbers and for two manifolds you assign the Hilbert space So this is a boundary condition

**[00:22:03–00:22:47]** §3 Coulomb 分支的坐标环、monopole 算符与二维 TQFT · 构造

then you observe that this should be commutative ring and this is chiral ring and element in here, H, is monopole operator. So why it is commutative ring and how you consider the multiplication? So this is, I mean if you are familiar with TKFT then maybe you have heard about two-dimensional TKFT, the one-dimensional smaller version.

**[00:22:47–00:24:00]** §3 Coulomb 分支的坐标环、monopole 算符与二维 TQFT · 构造

so if you consider the pair of points, so you get multiplication and in fact the TQFT, two-dimensional TQFT is nothing but Frobenius algebra. We have the same for here. So instead of pair of points, I consider the following picture. So I have two points and I consider two spheres surrounding these two points and this is a, three manifold with boundary, so I denote this by X, so boundary of X is S^2 and S^2 and S^2, we have three boundaries, two are in, orientations are different for inner two spheres and outer two, so then, so partition function for X should give homomorphism from Z of S^2, tensor of Z of S^2,

**[00:24:00–00:24:49]** §3 Coulomb 分支的坐标环、monopole 算符与二维 TQFT · 构造

So, as I said, this is H, right? So, this is multiplication. And I hope it is clear that this is commutative because, so I take, I write two points and I take two surrounding, two spheres, but, so this is a three-dimensional picture, so there is no particular ordering for this point and this point, among this point and this point.

**[00:24:49–00:25:22]** §3 Coulomb 分支的坐标环、monopole 算符与二维 TQFT · 构造

so you can continuously change these two points and somehow this multiplication should be invariant under this kind of change so it is commutative and also associativity is also clear if you consider the picture at one more point. So from this consideration, this H should be a commutative ring.

**[00:25:22–00:25:47]** §3 Coulomb 分支的坐标环、monopole 算符与二维 TQFT · 构造

and this is Kähler. So in order to define the Coulombs, as I said, Coulombs branch can be recovered from this chiral ring by spectrum. So it is enough to define.


## §4 90 年代的尝试：Seiberg–Witten 方程与 Casson 不变量

**[00:26:03–00:26:53]** §4 90 年代的尝试：Seiberg–Witten 方程与 Casson 不变量 · 构造

Yeah, in fact, in the 90s, people studied this kind of problem, at least in specific situations, conventionally. Somehow, this approach sometimes worked well, but sometimes not, because of some technical issues, which I will mention afterwards. So this is the nanosensor, for example, or maybe it's...

**[00:26:53–00:27:38]** §4 90 年代的尝试：Seiberg–Witten 方程与 Casson 不变量 · 构造

three-dimensional version is . So first people consider, so I return back the original input. So you maybe, but for here, you better to consider the maximal complex subgroup. So you have compact regroup and its cotangent representation. Then, so you can consider the generalized Seiberg-Wittgen equation.

**[00:27:46–00:28:33]** §4 90 年代的尝试：Seiberg–Witten 方程与 Casson 不变量 · 构造

so you can consider partial differential equation in four-dimensional or three-dimensional, but I just considered a three-dimensional case. So it is a equation for here is A, so this is a G connection, G-C connection. Yeah, you must be a little bit more careful for what makes sense of this. To write down the equation, if you are familiar with Seiberg-Witten equations, it will be clear how I should correct it, but somehow I just give you a schematic way to understand the equation. So S is m-valued.

**[00:28:35–00:29:18]** §4 90 年代的尝试：Seiberg–Witten 方程与 Casson 不变量 · 构造

value spinner, then you consider the equation that S is cubed by data cooperator and also, so you consider the hyper-Kähler moment map for S is equal to F of A. So mu of S is roughly half value, valued in, so hyper-Kähler moment map is map from M to the algebra of G.

**[00:29:18–00:30:00]** §4 90 年代的尝试：Seiberg–Witten 方程与 Casson 不变量 · 构造

dual, more precisely, tensor with R^3. But R^3 is an imaginary part of the cotonium and that is identified with V-algebra for SP1. And this, for this, you must replace this by, replace by one-forms. So once S is appropriately understood, then mu of S has values in one form with values in the dual.

**[00:30:00–00:30:30]** §4 90 年代的尝试：Seiberg–Witten 方程与 Casson 不变量 · 构造

of the real algebra. So maybe this is what this time. So curvature lives in the same space. Curvature is G star violet, one form. So this equation doesn't make sense. As I said, I cheated a little bit, but schematically the equation is correct. At least if all the bundles are trivial locally, this is, my explanation is correct. So anyway, this is some partial differential equation, and if you take

**[00:30:31–00:31:11]** §4 90 年代的尝试：Seiberg–Witten 方程与 Casson 不变量 · 构造

quotient by gauge group, this is elliptic, and you just count the number, so, so, so, so, partition function, g, g for m, x3, is number, number of solutions, so, for example, the, the, the simplest case, Casson's theory is a case when G_C is SU2 and m is equal to zero, so, in this case, there's no first equation, and the second equation just means the curvature is zero, so you consider,

**[00:31:11–00:31:55]** §4 90 年代的尝试：Seiberg–Witten 方程与 Casson 不变量 · 构造

flat connection and you just count flat, flat connection. That is basically definition of Casson invariant. Then for three manifold, so this is closed case. And if G of, if you have two manifold, G of S^2 is roughly homology of moduli space solutions of 2D version, 2D reduction.

**[00:32:01–00:32:23]** §4 90 年代的尝试：Seiberg–Witten 方程与 Casson 不变量 · 构造

of this equation. For the case of Casson invariant, so, as I said, the equation is just the flat, mean the flat connections. Solution of the equation just mean the flat connections. And the 2D version is just the same, the flat connection of two minus fours.

**[00:32:24–00:33:44]** §4 90 年代的尝试：Seiberg–Witten 方程与 Casson 不变量 · 构造

and it is the famous space, I mean it has similarities but this is also identified with moduli space of rank two, C1, 0, stable bundles and it is a projective variety and you consider this homology and if you have X with, so three manifold with boundary, sigma, then you have GX3 in G of sigma 2, so this is a sum, cycle, cycle in moduli space, given by boundary condition. So you consider the, maybe, so it depends on the equation, but, so basically, you consider sum, sum, sigma.


## §5 S^2 上的可约解与奇点障碍

**[00:33:44–00:35:40]** §5 S^2 上的可约解与奇点障碍 · 注

so you consider the moduli space varying all the boundary conditions and take boundary value gives some cycle so this is a heuristic approach and under some assumption of X and Sigma people succeeded to realize this idea. So basically, basically, to avoid singularities of modular spaces. But somehow, so this assumption is too restrictive and because of this, I mean, this is partial, only partial success, not full success and somehow,

**[00:35:40–00:36:39]** §5 S^2 上的可约解与奇点障碍 · 注

this approach is not so much studied afterwards. And also, in this approach, usually you get, and also as I said, so we should take sigma to be S^2, so in fact S^2 is somehow because of this issue, so people don't consider this case, then the solution, all solutions of star are basically reducible, so if you are familiar with Seiberg-Witten theory, then S^2 has positive scalar curvature.

**[00:36:39–00:37:26]** §5 S^2 上的可约解与奇点障碍 · 注

then from this equation you derive Seiberg–Witten. So it is a reducible solution. That means that this is, the moduli space is completely singular. usually people study the moduli space which has mild singularity so you have irreducible, generically you have irreducible connections, irreducible solutions and in some smaller dimension you might have reducible but somehow by dimension counting argument for homology or something you just avoid those singularities. That is the way people justify this approach. So in this approach

**[00:37:26–00:38:55]** §5 S^2 上的可约解与奇点障碍 · 注

this sigma is the worst case, you cannot apply this kind of, and also, so in this approach, I mean, if this moduli space is some reasonable space, maybe reasonable is not a good word, but some usual variety, so this is mostly smooth and might have some some smaller singularities for smaller dimensions, then the homology group is finite dimensional, Z of S^2 would be finite dimensional, then also you must define a co-multiplication on this, so that this is commutative, but then anyway, so this, because this is finite, this is zero-dimensional, zero-dimensional variety.

**[00:38:56–00:39:35]** §5 S^2 上的可约解与奇点障碍 · 注

I mean still algebraic geometries can still study some non-trivial zero-dimensional variety but this is not correct, not correct, Coulomb branch. Coulomb branch is, maybe I didn't say, the Coulomb branch, the dimension of the Coulomb branch is twice of the length of the group. So this is completely wrong if this would be a zero-dimensional.

**[00:39:35–00:39:41]** §5 S^2 上的可约解与奇点障碍 · 注

So somehow it means that you must really work on the singularities on the moduli space


## §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理

**[00:40:14–00:41:11]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

the equation, so our approach, so we use, we replace S^2 by Ravioli, maybe I, so here in Italy I should, I must remember what is the right correct word, so this is a singular version of Ravioli, so you, right, we are in this way, so this is the union of, so these are formal disks.

**[00:41:15–00:41:41]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

and we check the times, it's the punctured form of this, D minus zero. So in fact, as I initiated in the motivation, I mentioned that these two balls are very small. So you consider the point singularities. So you really don't consider the S^2. So this, I wrote this picture.

**[00:41:41–00:42:49]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

But in fact, I don't really consider the fuse which is defined over the outside of these balls. So in fact, I consider the fuse which has singularity at this point. This is more correct intuition for monopole operator. S^2 is not completely correct, so this, I should consider this S^2 is very, very small, otherwise it's not, and this is more complete, more correct picture, and use more algebra, geometric language, so in fact this, fortunately, people, language, people has developed corresponding things in geometric representation, this is the affine Grassmannian, so this is a correct moduli space, so I will,

**[00:42:50–00:43:55]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

tomorrow I will give some more detailed discussion for D and D^*. So, there are several ways to understand it. One is, so you consider K, K is a ring of formal row and power, field of row and power series, and consider O, so this is formal power series, so spec of K is D times, spec of O is D, and affine Grassmannian is defined as G of K divided by G of O. This is one way, but also this is space of polynomial maps. There's a topological approach to affine Grassmannian. Polynomial map from S^1 to maximum compact group and divided by, by, a conjugate, no, no, no.

**[00:43:57–00:45:14]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

the action from the light market. this is polynomial map from S^1 to G_C which sends F of 1 to time, unit, unit element in the group. So this is the kind of space which topologist has been studied for many years. So this is the case when you don't have the matters, so maybe I didn't mention that what is matters, so there's spinors with various in the representation, M is called matters, and this is the case when there is no matters, so we should consider that, instead of the generic moduli space on S^2, we should consider affine Grassmannian as moduli space of the equation on S^2, so with M equals zero, should be replaced.

**[00:45:40–00:46:00]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

So this is an infinite dimensional variety. So the moduli space is usually finite dimensional because of the local nature. This is infinite dimensional. So that is, this is good because we really want a very big commutative ring as homology of some space.

**[00:46:00–00:46:43]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

so finite dimensional space is not good space to work, to have this infinite dimensional vector space as a homological. And for when m is N ⊕ N^*, we consider the space R. So this is the space which we introduced in our definition. So R is, or maybe R with G.

**[00:46:44–00:47:47]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

G-O action, so R divided by G of O, so this is some stack, infinite dimensional stack, is a moduli stack, bundles, G bundles, and valued sections. So more precisely, what does it mean? So we have moduli of P1, S^1, so this is a bundle and a section on upper disk, and also P2, S^2.

**[00:47:48–00:49:18]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

on D, and gluing, FI, P1, restrict to puncture, this to P2. respecting S^1 and S^2. So this is a moduli space we will consider. So then we claim that H_* of G of O, in fact, so because this is global quotient stack, so this is nothing but the equivariant homology of this space R. So R is defined by, so R is, assuming that P2, P, P, P2, P2 is a trivial one. In fact, because of this, this, this identification, so once S^1 is given, then S^2 is automatically defined, automatically introduced by this isomorphism. So you don't need to specialize it. So anyway, I will send the detail, more, more detail tomorrow.

**[00:49:19–00:50:56]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

So, anyways, so I have considered this equivariant homology and this has convolution product So basically by the same rule which, same way as intuition So instead of balls, two balls surrounding two singularities So we consider three copiers of disks glued over about the puncture disk. Then you have projection, Pij, and you define P1, 3, so the convolution product is defined in the usual way. So this defines the product. So this is a little bit, I cheat a little bit because in order to pull back homology class, you must have the Poincare duality, but...

**[00:50:56–00:51:36]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

R is not smooth, so you must be a little bit careful, but still, nevertheless, you can define a convolution product the rigorous way. So I will not explain that part. So anyway, so you can define commutative multiplication on here, and main theorem says that H_* GOR with star is a commutative ring.

**[00:51:37–00:51:55]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

finite regenerate, et cetera, et cetera, it has several good properties. Hence, we can define the Coulomb branch as spectral H_*.

**[00:52:09–00:52:51]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

and quantization. This is automatic. So you consider C^* acting on disk or D and also R acting by loop rotation. So you have disk and origin and you consider that loop rotation. So it acts on the everything, all the space which we consider. So you consider S, S^1-equivariant.

**[00:52:51–00:53:47]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

sister equivalent, so this is A over H bar, and this is the quantization, so this is our, basically our definition, and so far we checked, so this is somehow a little bit abstract definition, but somehow we have some tool to define, to describe MC more concretely, in particular for Kuiber, the so-called Kuiber gas theory, we explicitly determine what MC is.

**[00:53:47–00:54:52]** §6 新构造：仿射 Grassmannian、R 空间、卷积代数与主定理 · 定理

in some cases at least. Then it is the same as for what physicists computed in very different way. So because so far no... no counter example that this definition is not correct are found. So we believe this is really correct definition. And in fact I hope that our intuition is motivated from physics so it must, it should be correct really. So let me see. I hope I still have some time to discuss example. So I start with a very trivial example. So I take G to be C^*.


## §7 例一：G=C^× 与无物质情形

**[00:54:53–00:55:31]** §7 例一：G=C^× 与无物质情形 · 例

and N is zero, M equals also zero. Ah, maybe I should emphasize that my representation could be zero, zero representation. And in that case, the affine Grassmann, I only consider the affine Grassmann, not the space R. Then, affine Grassmann of G, so as I said, this is, there are several ways, G of K divided by G of O, but it is also mapped.

**[00:55:34–00:55:48]** §7 例一：G=C^× 与无物质情形 · 例

S^1 to G of C, divided by G of C, polynomial, but there is no, I mean, polynomial map, this is...

**[00:56:09–00:57:40]** §7 例一：G=C^× 与无物质情形 · 例

before S^1, but there is no, how to say, this is also S^1, so if you want to have polynomial S^1 to S^1 with this, then it is just Z of n, so n is integers, so this is bunch of points, so you consider corresponding homology group of this. But as I said, this is a quotient stack, so we should consider G(O)-equivariant homology. At each point, of course, this group acts trivially, this is the point. So this is just the equivariant homology of a point, and also you just replace G(O) by a parabolic subgroup, so you can ignore this O part.

**[00:57:41–00:57:49]** §7 例一：G=C^× 与无物质情形 · 例

So this is a kind of parabolic subgroup, so you can ignore this all part.

**[00:58:01–00:59:30]** §7 例一：G=C^× 与无物质情形 · 例

So it is well known that the homology of point is polynomial in one variable So this I denote by C of W So W is generator for this equivariant homology But I need to distinguish, so this is N, so for each N I have this one So I denote this by R times RN So RN is fundamental class, this point, Z of N So this is the description of this homology group as a vector space. So then I need to describe the multiplication. And in fact, for this, it is well-known multiplication. This is a group. So you have Pontryagin product on this homology group. So more concretely, so if you consider Zn and Zm,

**[00:59:31–01:00:47]** §7 例一：G=C^× 与无物质情形 · 例

so this is mapped to the G of n plus m. Point one is multiplication on the target. So it means Rn multiplied Rm is just equal to Rn plus m. So combine these H... star of G of O divided by GL G is C of W and R of 1 and R of minus 1 so these are generated by those three elements and R of 1 times R minus 1 is equal to R of 0 so this is the unit so this is a commutative ring and if you take a spectrum so this is a sequence system

**[01:00:50–01:01:22]** §7 例一：G=C^× 与无物质情形 · 例

C corresponds to the first variable, and C^* corresponds to those two variables. And this is R^3 cross S^1, and this is a flat hyper-Kähler manifold that you have. And in fact, this, I mean, people finished already, so this is too trivial case, so physicists don't consider this example seriously, but, so in this case, physicists said, this is a free theory, so you get Coulomb branch is something trivial, and indeed...


## §8 例二：M 为 1 维表示与 QCD 的 Coulomb 分支

**[01:01:22–01:02:48]** §8 例二：M 为 1 维表示与 QCD 的 Coulomb 分支 · 例

Coulomb branch is flat, flat, flat space. Okay, maybe I finish by saying the second example. So second example is you just take N to be one-dimensional vector space. So then the space is almost the same. So R, R, R, R, so R is the pairs. of the affine Grassmannian and together with sections. So you have P1, S^1, and P2, S^2. So in this case, P2 is trivial. And S^1 is, so anyways, this is a trivial bundle. So S^1 is just, just, just formal power C. And the phi, this, in this setting, phi is given by Z to the phi. So R is triple.

**[01:02:48–01:03:20]** §8 例二：M 为 1 维表示与 QCD 的 Coulomb 分支 · 例

so G of N and S of 1, not a triple pairs. So P1 is a trivial bundle, FI is this one. And the condition is G to the N of S^1 is still in C of G. So because I assume S^1, S^2 are both a section defined over the disk and FI is a identification outside the origin.

**[01:03:20–01:04:35]** §8 例二：M 为 1 维表示与 QCD 的 Coulomb 分支 · 例

So S^1 and S^2 must coincide outside origin by FI That means if I multiply Z of N to S^1, then I get S^2 But S^2 is defined over the whole disk, that is the condition So it means that S^1, if N is positive, then this is automatic S^1 is polynomial, and if you multiply Z of N, this is polynomial n is, but if n is negative, then it means S^1 is, in fact, originally must be, original S^1 must be divisible by minus of n. So somehow, maybe I do a picture. So the picture is, so you have points and n equals zero. We have O and we have O. For positive part, we have O, but for negative part, n equals minus one, we have G.

**[01:04:35–01:05:14]** §8 例二：M 为 1 维表示与 QCD 的 Coulomb 分支 · 例

O and we have Z2, square of O. So the picture is different for positive part and negative part. So because of this, multiplication is different. So if R prime N is fundamental class of the fiber over Z of N, then prime R of 1 times prime R of minus 1.

**[01:05:16–01:05:55]** §8 例二：M 为 1 维表示与 QCD 的 Coulomb 分支 · 例

So if you multiply the positive one and negative one, then nothing will change. But if you multiply the positive one and the negative one, then it is no longer a unit. So this is equal to that. So this is a generator form. So I get H_* of G of O divided by R.

**[01:06:01–01:07:00]** §8 例二：M 为 1 维表示与 QCD 的 Coulomb 分支 · 例

X and Y, so X is equal to prime of R1, Y equal to plus of R1, and the equation is XY is equal to W, but W is just given by XY, so this is polynomial in two variables, XY, so its spectrum is C2, and this again has a flat metric, and in fact this is, in this case, physicists say, the Coulomb branch of this, this is called QCD in physics literature, and this is a flat, flat R^4, so this is physicist answer, and it matches this. Sorry for over time, I stopped now, today.
