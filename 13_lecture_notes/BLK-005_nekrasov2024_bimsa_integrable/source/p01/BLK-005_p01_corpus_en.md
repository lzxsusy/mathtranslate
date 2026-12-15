# Nikita Nekrasov, BIMSA 2024, Integrable Many-Body Systems and Gauge Theories · 第 1 讲（1/5）— 英文转写

全讲时长 01:40:02（6002 s）；本文件覆盖 00:00:00–01:39:59。
英文为 faster-whisper large-v3 转写 + `BLK-005_p01_fixes.tsv` 纠错后的结果，
口语未做书面化改写。本课程为黑板讲座，无讲义页，故源码 `page`/`anchor` 留空，
`section` 指向 `notes_map.md` 的课程大纲；逐块元数据见 `alignment.jsonl`。


## §1 开场：规范理论与可积多体系统的直接与间接对应

**[00:00:00–00:02:23]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

Okay. So, let us continue with the second talk of this morning session, and it would be by Professor Nikita Nekrasov, who will give a course on the gauge theories and many-body systems. So, I'm done. Okay, so this is going to be a course on the relation between integrable systems...

**[00:02:24–00:02:53]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

which I loosely call many-body systems because quantum and classical many-body systems would be probably main examples of this class of integrable systems and the connections to classical and quantum gauge theories. So gauge theories are interesting for physicists because they describe most of the known interactions of elementary particles.

**[00:02:54–00:03:56]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

and the interesting mathematically because among other things in recent 40 years a lot of lots of interesting ideas in topology in particular and in differential topology came from thinking about solutions of equations, partial differential equations, which are motivated by gauge theory and by studying the moduli spaces of these solutions and studying homology theory, some intersection numbers and enumerative geometry of these moduli spaces. And that led to the advances in understanding the invariance of four manifolds, also the related story.

**[00:03:56–00:05:04]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

concerns the invariance of knots and the categorification. So all these mathematical theories were motivated and kind of developed in parallel with physics developments of gauge theories. Now, so I want to present this relation In two ways, because I want to illustrate one of the ideas which is not that old, which is probably is in active development in the last 30 years, and that's the idea of duality. Again, I'm talking about the duality in the physics context, of course, duality in mathematics is a very old notion.

**[00:05:04–00:06:27]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

It has lots of incarnations from Fourier transform, from Legendre transform, all the way to Langlands duality. So one of the simpler versions of Langlands duality is what I want to present. We will have two types of connections between these two subjects. So one would be the so-called direct, so to speak, direct relation of sort that gauge theory is equivalent to an integrable system.

**[00:06:27–00:06:58]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

So this is a rare situation when you can analyze the Lagrangian of gauge theory and solve all the constraints represented in proper variables and see with your naked eye that this is just the dynamics of some particle system, many-body system. So this is interesting, but it's sometimes useful, actually.

**[00:06:59–00:08:35]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

We'll see examples of that, how is it useful. And another relation which is kind of indirect is that correlation functions of quantum gauge theory obey classical or maybe quantum equations of some integrable system. So what's the main difference between direct and indirect relation is the relation between the quantization parameters. So in the first case, the Planck constant of gauge theory is the same thing as the Planck constant of the integrable system. So you have literally equivalence of two systems, and so its equivalence is a classical level, and it persists at...

**[00:08:35–00:09:08]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

as a result of quantization. In the second case, the quantization of one theory is not directly related to quantization of another. So what plays the role of Planck constant is not... So they have different meaning. And so this is why it's interesting because you can maybe...

**[00:09:11–00:09:43]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

Say something about the quantum system, quantum gauge theory by solving classical equations of motion of some integrable system, which is simpler and maybe vice versa. So now why is it interesting to physicists is that it could be sometimes this integrable system is the same on both blackboards, but gauge theories are different. And so this relation means that there is duality between gauge theories. And that's what's interesting for physicists because this relates.

**[00:09:44–00:10:17]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

simple questions on one gauge theory to complicated questions on another gauge theory and vice versa. So this is why it's beneficial to study that. All right. Now, this morning, when I just got off the plane, I got an email from Parshasingov, who told me that he had already covered all the topics I was about to talk about in this lecture course. None of the ones he advertised to us.

**[00:10:17–00:10:50]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

So I should probably do the same, right? But we have this saying that repetition is a matter of knowledge. So maybe if I repeat Pasha, that will be... At least I'm sure that my notations will be different. So I apologize if you heard this before.

**[00:10:51–00:11:27]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

And I'm sure you can read it in many textbooks. All right. So if what I'm talking about at the lecture is already known, then we can go over maybe examples which I'm sure Pasha didn't cover in the exercise session. Okay, so now my goal today is to give examples of

**[00:11:31–00:12:26]** §1 开场：规范理论与可积多体系统的直接与间接对应 · `ChN §1 p.3` · 引子

integrable systems and give you a notion of Lax presentation for some of them. And Lax presentation, which we will review, is sometimes the best hint that the integrable system has some connection to gauge theory. So this is the path to... Okay. And so my favorite integrable system is the Calogero–Moser.


## §2 Calogero–Moser 系统、Lax 对与运动积分

**[00:12:27–00:13:30]** §2 Calogero–Moser 系统、Lax 对与运动积分 · `ChN §2.1–2.2 p.4–6` · 定义

Sutherland, many-body system, so it describes particles which move in one dimensions, so one dimensional, so let's denote the coordinates x1, xn, they are indistinguishable, they are non-relativistic, meaning that, so the Hamiltonian will be the sum of the kinetic term

**[00:13:36–00:14:11]** §2 Calogero–Moser 系统、Lax 对与运动积分 · `ChN §2.1–2.2 p.4–6` · 定义

And so the kinetic term is quadratic in momenta. So I have coordinates x and momenta p. And so there is a symplectic form on the phase space of this system, which is the canonical. So I just give you the system in double coordinates, x and p. Now, what is the phase space of the system is a bit tricky.

**[00:14:11–00:14:46]** §2 Calogero–Moser 系统、Lax 对与运动积分 · `ChN §2.1–2.2 p.4–6` · 定义

So let's start by, let's take R to the N without diagonals and take the cotangent bundle to it. And now I said that my particles are indistinguishable, so it means that I, so the configuration space is not really the set of positions of my particles, but the set of modulo permutations.

**[00:14:46–00:15:26]** §2 Calogero–Moser 系统、Lax 对与运动积分 · `ChN §2.1–2.2 p.4–6` · 定义

But it's better to make the symmetric group act both on coordinates and momentum. And so we'll take the quotient of that by the action of symmetric group. And so the Hamiltonian, the classical Hamiltonian, has a parameter U squared. And so there is a potential which...

**[00:15:26–00:15:59]** §2 Calogero–Moser 系统、Lax 对与运动积分 · `ChN §2.1–2.2 p.4–6` · 定义

describes repulsion between the particles if nu squared is positive, so if nu is real. So because of this repulsion, the configurations of finite energy don't allow particles to touch each other, to sit on top of each other, and that's why I deleted the diagonals. Now, so this is, so it's a Hamiltonian, we can write equations of motion.

**[00:16:10–00:17:53]** §2 Calogero–Moser 系统、Lax 对与运动积分 · `ChN §2.1–2.2 p.4–6` · 定义

And remarkably, these equations can be packaged in the Lax equation, where L is going to be an n by n Hermitian matrix with momenta sitting on the diagonal and nu times of diagonal. So this is anti-symmetric, but I multiply it by I and make it . And so the claim is that there is a matrix A, which depends on P and X, such that the time derivative of this operator, according to these equations, is actually a commutator of L with that matrix A. It's a good exercise, actually. It's not difficult to find it.

**[00:17:53–00:19:18]** §2 Calogero–Moser 系统、Lax 对与运动积分 · `ChN §2.1–2.2 p.4–6` · 定义

explicitly. Now, what it means, it means that it implies that eigenvalues of L are constants of motion. Now, what are these eigenvalues? Well, if you imagine that, so your particles, since they repel, so they When you wait sufficiently long time, they'll probably end up being very far from each other. And so in the limit when time goes to plus or minus infinity, up to some permutation, so the representatives of my particles will be very far apart, and so this off-diagonal term can be neglected.

**[00:19:18–00:20:09]** §2 Calogero–Moser 系统、Lax 对与运动积分 · `ChN §2.1–2.2 p.4–6` · 定义

And so these eigenvalues are essentially the momenta, the asymptotic momenta. Plus minus stands for time going to plus or minus infinity. So the way, how you order this momenta, it depends on your, you know, the way you do your accounting. You can order them according to the positions of particles. So the eigenvalues, of course, are defined after permutations. So the individual eigenvalues,

**[00:20:09–00:21:24]** §2 Calogero–Moser 系统、Lax 对与运动积分 · `ChN §2.1–2.2 p.4–6` · 定义

and so on. And so on. And so on. And so on. polynomial functions of momenta and rational functions of coordinates by taking the powers of the operator L and taking the trace. And so these will be also, these are integrals of motion. Now, I claim that this is the simplest example, maybe the simplest would be the free particles when mu equals equal to zero, but it's one of the simplest examples of gauge theory. So let me explain that.


## §3 投影方法：大相空间、U(N) 作用与矩映射

**[00:21:28–00:22:49]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

So this is going to be the simplest example of direct relation between gauge theory and integrable system. So what I'm going to review is known under different names. One of the names is the projection method of Olshanetsky and Perelomov. And so in this method, one interprets the seemingly non-trivial motion of or seemingly non-trivial evolution. If I divide by K, this Hamiltonian actually turns out to be just H2. So the seemingly non-trivial evolution of the system is actually a projection of something very simple from a larger phase space. So there is a large phase space hidden in this problem, which is the cotangent bundle.

**[00:22:50–00:23:46]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

It's a various vector space to the Lie algebra of group U(N). So this is the Lie algebra times the projective space of dimensionality and minus 1. Actually, we can do it even... Sorry, we can make it even... Let's do it even simpler. So let's just, for fun, consider the following simple symplectic manifold. It's just a vector space. It's a vector space of...

**[00:23:46–00:24:29]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

of dimension, sorry, what I meant here was Rn, of course. Later we will complexify certain things, so that's why I'm slightly confused here. Okay, so it's a vector space, symplectic vector space of dimension 2, because it's a symplectic manifold, and then N squared plus N, okay?

**[00:24:30–00:25:04]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

Let's parameterize it somehow. Let's call the elements of the Lie algebra of U(N), let me call them I square root of minus 1x, so x will be an n-by-n Hermitian matrix, and the conjugate momenta I will call square root of minus 1p, so p is also Hermitian matrix, so these are n-by-n Hermitian matrices, and

**[00:25:15–00:26:04]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

Well, I have a vector, let me call it vector V, and the covector W. So V is a vector, is a covector. So that's my space. And on this space, I want to study two things. So first, I want to introduce very, very simple dynamics. So the way I represent things, these are conjugate variables. So P is conjugate to X, and W is conjugate to N. I hope it's clear.

**[00:26:04–00:26:39]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

conjugate in the sense of a symplectic form. Trace dp dx plus dw dv, where I understand that you contract w with v as covector with vector, and here's a trace. And so let me define the Hamiltonian to be simply trace of p squared. So it's a very simple Hamiltonian.

**[00:26:39–00:27:40]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

And the time evolution it generates is that... So at this point, it's not clear why do I need this vector and conector. They just go for the right. Nothing is going on with that. So this part, we can actually generalize. We can take any Casimir built out of P and consider simultaneous revolution with respect to different times.

**[00:27:42–00:28:09]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

In principle, we can take K to be arbitrary, but the evolutions which will be generated by HK when K is greater than N can be reduced to the evolution which is already covered here. All right, so this is very simple. It's a trivial, just free motion, but in a large space. So, matrix is just changing. Now, I want to, the second ingredient.

**[00:28:09–00:29:53]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

which I want to introduce, and that's essentially what gauge symmetry is about. I want to say that my problem has a symmetry, and I want to perform the so-called symplectic quotient with respect to its symmetry. So symmetry. The symmetry will be generated by the group U(N), and in order to see how it acts, well, so P, so G, and G will send, so let me, Combine my vector and covector into a complex vector. And so P, X, and Z go to X. So the only thing which Z does, it transforms under the action of the unitary group. So a purist would have said that there is a little bit more structure, which I used here.

**[00:29:53–00:30:30]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

and so T star of Rn was actually C to the N and so that's The first to the end is the space with Hermitian structure, which is what my unitary group preserves. The second, I said that I'm talking about UN, it means that there is a space with a Hermitian structure, so that's the start to the end. Okay, so it's a symmetry, and it's a symmetry which preserves the symplectic form, which is an exercise, by the way.

**[00:30:30–00:32:10]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

Of course, it commutes, it preserves my Hamiltonians, and so it means that if I take a motion, take a simple motion in my large phase space, so this is large phase space, so here I have a basically straight line motion, but then I have the action of the group, so this is the, these are G orbits, so the small phase space, So this is P large, and this is P small, which is P large, symplectic quotient with respect to G. I will in a second remind you what it means. So on the small phase space, this triple motion may now look complicated because I'm performing identifications with respect to the group action. You all know this. This is what you experience when you try to

**[00:32:10–00:32:51]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

stand on rotating table. In other words, I mean, the simplest example of this construction with N equals to 2, we can actually discuss. So just take a free motion of a particle in a three-dimensional space. So R3 is essentially, it's a algebra of SU2. So we remove center of mass. And then, so this is a free motion.

**[00:32:55–00:33:34]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

and then try to project it onto the quotient of R3 by the action of the group of rotations. So it means that your invariant is the radius, the distance from the origin. So now, if you look at the time dependence of this object, well, it looks like if time goes by, this is R which is...

**[00:33:34–00:34:37]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

strictly positive. Well, we'll have some shape. So it looks like now the particle which is represented by the radial coordinate of my free particle in three dimensions experiences some force which repels it from the origin. So that's the centripetal force which you... Yes. Yes, yes. So we'll get there. So you see, In the ordinary world of spaces with symmetry, the normal thing to do is to take a quotient. So you just go from the space to the equivalence classes where you just contract the whole orbit to a point. But we are now in the world of classical mechanics where we deal with symplectic spaces, symplectic manifolds, and if you just take a quotient,

**[00:34:37–00:35:04]** §3 投影方法：大相空间、U(N) 作用与矩映射 · `ChN §2.3–2.5 p.6–9` · 构造

of a symplectic manifold by the action of the group, the quotient is not a symplectic manifold. So there is something, there is a procedure which remedies that. And so let's review this procedure. So there is something called the moment map. In fact, I recently checked because Pasha Wiegmann, who is probably here.


## §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量

**[00:35:04–00:35:34]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

was telling me that it should be a momentum map, and I was arguing with him, and then it turns out that he was correct. So in English, it should be called a momentum map. It was moment in French, because in French, the momentum is impulsion, just like in Russian. But somehow, in translating between languages, things got confused. So the moment comes from angular momentum.

**[00:35:34–00:36:03]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

And so it should be a momentum map. And so this map is the map from this large phase space to the space dual to the Lie algebra of the group, which acts on this space, which acts by preserving symplectic form. And so what this map is, it's sort of a collection of all Hamiltonians.

**[00:36:03–00:36:39]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

which generate the symmetry in question. And so let's just, instead of explaining what it is in general, let's just compute it. Let's just compute it in this example. Maybe I can remind you first what it is in this example of a particle moving in three-dimensional space. So the particle moving in three-dimensional space has the six-dimensional space as a phase space. So there's that coordinate and momentum.

**[00:36:40–00:37:12]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

So these are there. And the symmetry in question is the group SO which rotates P and R. And what are the generators of that symmetry? Well, these are, in this case, precisely the angular momentum components. And that's the example of the moment map. So this is the map from the six-dimensional space to the three-dimensional space, which is due to the algebra of SO .

**[00:37:12–00:38:38]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

So this is an example of momentum. So what it is here, so we need to, first of all, compute the infinitesimal version of this symmetry transformation, and then ask what generates this, what generates these transformations. And then, so if I take G to be close to identity, so xi is now in the Lie algebra, of U(N), then the kind of a vector field which corresponds to this element of the Lie algebra Xi evaluated as, well, it's just the commutator of P with Xi, commutator of X with Xi, and it's minus Xi. So I said that this vector field preserves the symplectic form.

**[00:38:38–00:39:17]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

So it has to come from some Hamiltonian. So there is a Hamiltonian which generates this vector field. And the vector field is linear in psi. So the Hamiltonian will also be linear in psi. So this will be the part which generates these transformations. So what I mean by that is that if I differentiate H with respect to X, I should get minus this quantity.

**[00:39:17–00:40:01]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

And if I differentiate with respect to P, I should get this quantity. So if I do make a mistake, that's what I should get. And then this part is generated by a rank one matrix, Z tensor Z dagger. So if Z is a vector with components Z1, Zn, this matrix is components Zi times Zj bar.

**[00:40:02–00:40:38]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

So this guy is linear in xi. Therefore, it comes from some... So it means that it's a pairing of some covector on the Lie algebra, which depends maybe in a nonlinear way on p, x, and z with xi. So this part is the moment map. This is mu p, x, and z. So mu...

**[00:40:52–00:41:22]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

Now, there is one important correction, which is that this map, of course, this map is defined not uniquely because the Hamiltonian, so the relation between the vector field and the Hamiltonian is not one-to-one. So the vector field associated with the Hamiltonian is the derivative.

**[00:41:22–00:41:52]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

The differential of the function, the derivative of the Hamiltonian, to which we apply the inverse of the symplectic form, the Poisson bivector. I don't know how you want to put it. I'll just apply. Now, you see there is a derivative here. So if H, if my H and your H differ by a constant, we'll get the same vector field. But if I know the vector field and I want to reconstruct the H,

**[00:41:52–00:42:26]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

I can only do it up to a constant. So this definition that will reconstruct mu of xi up to a constant, which is linear in xi. And in general, so there is this little bit of homology problem, whether one can adjust these constants in a nice way. A nice way is where the Poisson brackets

**[00:42:32–00:43:32]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

of the moments evaluated at different elements of the Lie algebra agree with the moment evaluated on the commutator. So this is the equivalence, G equivalence, of moment map, which is usually required. restricts the freedom in choosing the constants, but still leaves some room for this constant if your group is not simple, particularly if it contains a center. And so here, in this precisely, in our case, U(N) contains a center, and this center allows me to add a constant, which I will call U, times the unit matrix.

**[00:43:35–00:44:15]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

Is there a question? Okay. Okay. I was hoping that you will point a mistake because I already tricked you. I made a mistake. Well, this is Hermitian. This is anti-Hermitian. So there is an I somewhere missing. Now, this vector product of P with R in the three-dimensional case is the commutator of two 3x3.

**[00:44:15–00:44:48]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

anti-symmetric matrices expressed as a vector. Okay, so now we're almost ready to project. So what do we project? So this symplectic quotient would take the preimage of zero of the moment map, and because of the equivariance, so this is why I made this speech about equivariance, this is a G invariant submanifold. And so we divide it by G.

**[00:44:48–00:45:35]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

And we claim that this is symplectic. Well, it's a manifold if the zero is a regular value of moment map, which is the case when U is non-zero and positive. So, the projection. So now we can discuss what's going on with projection. So let's solve the equation. So let's solve the equation U equals to zero. In other words, P commutator X.

**[00:45:35–00:46:16]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

is equal to square root of minus 1, nu times unit matrix, minus Z dagger, modulo G symmetry. So modular least transformations. Well, since P and X are Hermitian matrices and my G acts by conjugating, I can find the representative in the G orbit of the triple PXZ where X is diagonal.

**[00:46:16–00:47:09]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

example. So there is a representative. So let's fix that representative. It still leaves us with a little bit of symmetry because there are still transformations of this form which preserve the fact that x is diagonal. So this reduces G to the product of U1 to the N, so diagonal matrices.

**[00:47:15–00:47:59]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

and there are also permutations. So there are transformations which will permute the eigenvalues of X. So we'll deal with them later. Now let's solve the... So let's solve this equation. In this basis when X is diagonal, let's look at the... Well, we can just write this matrix now. PXij is Pij times Xi-6j.

**[00:48:04–00:49:25]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

And this matrix, so this is, should be equal to square root of minus 1, nu delta ij minus zi zj power. Now, if i equals to j, the left-hand side vanishes. Therefore, nu should be equal to absolute value of zi squared for any i. So now our vector z has entries which all have equal absolute value, square root of nu. So I'm assuming that nu is positive. It's obvious, like if you take the trace of left and right hand side, that if nu is negative, then you have no solutions in this equation. So nu is positive. Now I'm using those remaining transformations,

**[00:49:26–00:50:47]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

So G of the form, so G which is just a diagonal matrix of phases, which allows me to make Z to be square root of nu, so make them all real positive. So that now reduces, so that reduces the group of remaining the summations, reduces them to just permutations because they will not change this vector Z, they will not change the The fact that X is diagonal, but they will still act, we will permute eigenvalues and we'll do something with P. But now we can solve for P. So P, from this equation, so when I equals to J, the diagonal part of P is not defined, it's not determined because it's multiplied by zero. So P can have an arbitrary diagonal part. And for the, when I is not equal to J, then just divide.

**[00:50:47–00:51:51]** §4 矩映射的计算、辛商与 Calogero–Moser 哈密顿量 · `ChN §2.5–2.6 p.8–10` · 构造

The right-hand side by xi-6j, and we've got the solution. So root of minus 1, new delta ij-1, xi-6j. So maybe I, well, I erased the formula, so it's okay. Maybe I made a sign mistake. Okay, so what's the conclusion? The conclusion is that now If I parametrize my space of conjugacy classes, if I parametrize the orbits of the group action by diagonal x, or by values of x if you like, in this basis when x is diagonal, p has this form, and now the motion looks non-trivial because now, so x1 of t


## §5 一维规范理论、拉格朗日形式与推广表

**[00:51:52–00:53:24]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

xn of t are eigenvalues of x1 diagonal matrix xi of 0 delta j plus let's say I do only the flow for the quadratic Hamiltonian and so then this is pi so Well, it looks non-trivial. So now we, I mean, even that is not exact. So, I'm not sure what I was trying to say. So what looked simple, once again, so what looked simple, x goes to x plus t, p, p goes to p, now is complicated because now I keep performing

**[00:53:24–00:54:53]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

the compensating transformation so now I accompany my simple motion with transformation G which depends on T in such a way that this matrix is diagonal all the time and so now it looks like a very non-trivial dynamics now where is the gauge theory and gauge symmetry well this is the gauge symmetry so this is This is gauge transformation. So it's a symmetry transformation which depends on time. And the way to represent it by Lagrangian from which we will derive these transformations by variational principle is to start with the usual Lagrangian associated with the symplectic structure and the Hamiltonian.

**[00:54:59–00:55:41]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

So dot means derivative with respect to time. And then I can write similarly z dagger z dot minus trace p squared plus. So if I stopped here, that would be just a Lagrangian describing the free motion which we discussed before. So here, the gauge symmetry is not implemented. Here, this Lagrangian describes the system which has a symmetry.

**[00:55:41–00:56:14]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

But that symmetry maps one solution to another solution. If I want to declare the symmetry as a gauge symmetry, so I want to reduce the number of degrees of freedom, I introduce Lagrange multiplier, and it is traditionally denoted as A sub t times mu. In fact, more canonically, I could define this as mu times A sub t.

**[00:56:14–00:57:27]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

So A sub T, it's a new field, new variable if you like, it's actually one form valued in the Lie algebra, it's one form on time, so on T. T is my parameter on its time. So it's one form in time direction, and... Right, so A sub T is the... 1 form valid in the Lie algebra of G, and mu, remember, was the map from the phase space to the dual space of the Lie algebra. So they pair naturally. So it's mu of p, x, z evaluated on A17. Now, there's a little bit of adding oranges and apples here because, so this term

**[00:57:27–00:58:39]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

is naturally, it's a one form on time, so you can write it as PDX, and so this is also one form, and the only term which requires, which actually depends on parameterization of the trajectory is Hamiltonian, so we put DT here, and instead of writing Lagrangian, we will write an action. So the point is that now, if I take this functional on the space of time-dependent fields, so P depends on time, X depends on time, Z, Z dagger, all depend on time, so S is functional on maps of R, or maybe an interval, valued in a large phase space, times one forms on R, valued in the algebra of my gauge group.

**[00:58:43–01:00:00]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

But now, oh miracle, this functional actually has a symmetry. And so we can actually divide it by the action of the group of maps R to group. And what is the symmetry? Well, it's the symmetry which I wrote here. So it acts on the variables P, X, Z in this way. But now, so if I, this is now a trajectory. So G is also So G is now allowed to depend on time. So if you take this action and perform this transformation, you will find that it is not invariant under these transformations. It is only invariant under transformations when G is time independent, it's constant. However, the point of

**[01:00:00–01:00:50]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

adding this term is to make the whole thing invariant provided now that A sub T transforms in this way. And so this is the first glimpse of gauge invariance. So A sub T is actually a connection on the trivial G bundle over the line, the timeline.

**[01:00:50–01:01:47]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

many-body system is actually the simplest one-dimensional gauge theory. It's a gauge theory whose space-time is just time, there's no space, but the variables have, the original variables have some metric structure, and so that, it's sort of the hint that maybe You see, A sub T, so it is valued in the Lie algebra of the unity group. So it's one form of, these are just end-by-end matrices, like end-by-end commission matrices or under-commission matrices. And so are P and X. So it sort of suggests that maybe in the better world, P and X, or maybe X, or maybe both P and X, also become components of some gauge field. Maybe now it will be the gauge field,

**[01:01:47–01:02:18]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

on the higher dimensional space. And then that would mean that this system has some generalization or deformation in which these extra dimensions will be visible. And so that suggests that one should study not just... one should study deformations, maybe integrable deformations of the...

**[01:02:18–01:03:02]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

of this Calogero–Moser system. When I say this Calogero–Moser system, I mean the rational Calogero–Moser system because this potential is given by a rational function. And indeed, so OK, so let's write it down. So maybe P and or X are also one forms, also components of a gauge field, of a connection.

**[01:03:09–01:03:51]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

So we have time, so this is A sub t, that's Lagrange multiplier for the moment map, and maybe there are additional space directions, so that maybe A sub x is going to be x, and A sub y is going to be p. And so that would suggest that the Calogero–Moser system, rational Calogero–Moser system, has deformations, maybe integrable deformations.

**[01:03:53–01:04:36]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

Well, the answer is yes. So, all these scenarios are realized, and they correspond to a plethora of generalizations and deformations of this model, which we'll encounter. So, three generalizations. So, there is rational Calogero–Moser, and there is trigonometric Calogero–Moser.

**[01:04:36–01:05:43]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

also known as Sutherland, and then there is relativistic, actually there are four generalizations, elliptic, relativistic rational, rational Ruijsenaars, trigonometric Ruijsenaars–Schneider, and then there is actually elliptic Ruijsenaars–Schneider, and I'm out of space and it's a good thing because below are conjectures and still unexplored.

**[01:05:43–01:06:21]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

territory. But these arrows, they correspond to actually uncovering additional dimensions of space. And so these models correspond to different gauge theories living in different space-time dimensions. So this thing corresponds to two-dimensional Yang-Mills theory. This thing corresponds to three-dimensional Chern–Simons theory.

**[01:06:28–01:07:16]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

This is some kind of hybrid topological holomorphic 2d Yang-Mills theory, and this is a so-called four-dimensional hybrid topological holomorphic Chern–Simons theory. Okay, so these are words. What do I mean by them? Where do we go from here? So let me explain.

**[01:07:17–01:08:14]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

Let me explain something simple. So to be in a metric, Calogero, Moser, Sutherland. This is the system where your particles now live on the circle. So R becomes R mod Z. So we replace the rational function. For some reason, it's better to write it this way.

**[01:08:20–01:09:10]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

So you can think of this as, of the system where the symmetric group, which was permuting particles, got promoted to affine, affine Weyl group. So in addition to permutations, you also have shifts by the, by the period. Period being 2 pi, yes, 2 pi, so 2 pi z. Yes. Yes.

**[01:09:10–01:09:40]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

I mean, the word should has kind of too much of imperative for this time of the day. I mean, I haven't even, I didn't even start talking about representation theory, which is behind this story. Because, you see, this is, for the moment, this is classical mechanics.

**[01:09:40–01:10:19]** §5 一维规范理论、拉格朗日形式与推广表 · `ChN §3.1–3.2 p.10–11` · 构造

So the presentation theory usually is associated with quantum systems. So in quantum systems, we would promote maybe P to an operator of d by dx, and we'll be looking for the eigenfunctions of the corresponding operator. Yes. Yes. It was not, right? So where was it? Oh, sorry.


## §6 环代数、K-联络与高斯定律

**[01:10:20–01:11:00]** §6 环代数、K-联络与高斯定律 · 构造

Okay, so this is... Just look at this term, PDX. So D means time derivative. So if you apply the transformation, I mean, students should do it at exercise session. So if G depends on time, so DX on G, and so we will get the correction term. And this correction term will be precisely mu, like commutator P with X, and so that's why you need this inhomogeneous part.

**[01:11:02–01:11:41]** §6 环代数、K-联络与高斯定律 · 构造

So that's kind of the simplest way in classical mechanics to understand where the origin of the long transformation property of gauge fields, of connections. They're not just one form of connection. All right. So there is an old construction of Kazhdan, Kostant, and Sternberg.

**[01:11:42–01:12:53]** §6 环代数、K-联络与高斯定律 · 构造

which explains how to get this system by a projection method. In their construction, you replace the Lie algebra of U(N) in this large phase space by the group and repeat the whole story. This is not the way to see the emergence of additional dimensions. In order to see additional dimensions, you promote You promote everything to loop space. So promote U(N) to loop algebra of U(N), or precisely to the central extension of the loop algebra. So these are now functions of an additional variable. We call it X. So X belongs to the circle. This is different font. This is not that X.

**[01:12:54–01:13:48]** §6 环代数、K-联络与高斯定律 · 构造

And so these are, okay, so this is, so E of X lives in the Lie algebra, and C is just a number, and they, so it's a, so there is a structure of Lie algebra on the space, so you take a point, you take a pointwise commutator of Lie algebra valued functions, so that would be just what's called loop algebra.

**[01:13:52–01:14:38]** §6 环代数、K-联络与高斯定律 · 构造

And then, but the center, so the C1, C2, they disappear from the commutator, but something appears instead. That's the integral over the circle, trace E1, D, E2. So again, a very useful exercise for students is to check that this formula satisfies Jacobi identity. And so now the dual space, the dual space.

**[01:14:41–01:15:17]** §6 环代数、K-联络与高斯定律 · 构造

actually consists of interesting bits. So there are, so E, X, C, and the vector space which is dual to the Lie algebra of the Kac–Moody algebra, of the current algebra, is actually the space of differential operators of first order, sometimes called lambda connections, but this is called K-connections because there is a K.

**[01:15:17–01:16:26]** §6 环代数、K-联络与高斯定律 · 构造

where K, so K and C are real numbers. So E and AX are G-valued functions on S1. And the reason I wrote this, I combined A sub X and K into the first-order differential operator is that You verify that the coadjoint action, so the action on, so a sub x pairs with e, so the pairing is integral over swan trace e a sub x dx plus kc. So the claim is that if you act on the Lie algebra, by the Lie algebra in adjoint representation.

**[01:16:26–01:17:11]** §6 环代数、K-联络与高斯定律 · 构造

and compute the coadjoint action so that the pairing is preserved. And this coadjoint action will act on A as on the differential operator. And so when you integrate it to the level of the group, the loop group action on this quadruple is, so it's pointwise conjugation of E and

**[01:17:20–01:18:34]** §6 环代数、K-联络与高斯定律 · 构造

gauge transformation of A. So K is invariant, and C actually transforms in a way which I will not write. But it's computable. So from that, so this is, so we should think of this E is analog of P, and X, and A sub X is analog of X. So now the commutator P of X gets promoted to the covariant derivative of E. So there is one step here which is not very motivated, but I will just do it. K is kind of an inconstant of motion, so I will fix it to be 1 once and for all.

**[01:18:34–01:19:16]** §6 环代数、K-联络与高斯定律 · 构造

The commutator will become the covariant derivative of E, which is the derivative plus the commutator. Now, what happens to this term ZZ dagger, or nu times 1 minus ZZ dagger? This is part of it, sorry. So this is the moment map for the action of the group on the cotangent bundle to the Lie algebra.

**[01:19:18–01:19:50]** §6 环代数、K-联络与高斯定律 · 构造

So this is the moment map. So mu was that. So this is the part of mu which came from T star of the Lie algebra. And now the same part becomes that. So the new term is the derivative acting on E. Now this strange notation is that in physics this is called electric field. That's why it's called E.

**[01:19:52–01:21:02]** §6 环代数、K-联络与高斯定律 · 构造

and this is called, I mean, vector potential. And this particular combination, so this derivative, the covariant derivative of electric field is sometimes is called the Gauss law. This is Gauss law in one space dimension, so it's maybe not that recognizable. We normally discuss Gauss law in three dimensions and we measure it by the number of flux lines, force lines of electric field piercing some surface. So we measure it by divergence of the electric field. So this is the one-dimensional divergence of electric field in a non-Abelian case. Now, this term comes from, remember, we had this copy, this n-dimensional representation of the unitary group, which we used for one thing.

**[01:21:02–01:21:32]** §6 环代数、K-联络与高斯定律 · 构造

The use of that was when we went to the gauge, when we found the representative where diagonal representative of x, so fixing the gauge when x was diagonal did not completely use all the symmetry we had. So there was a little bit of symmetry left, and that was of diagonal transformations. And so we needed...

**[01:21:32–01:23:06]** §6 环代数、K-联络与高斯定律 · 构造

This vector in CN to absorb this remaining symmetry. So something similar happens now in this infinite dimensional case. So the analog of X being diagonal is now A sub X is diagonal and constant. So these are constants with respect to X. Let me say a few words about this representation. This is known as Floquet–Lyapunov theory. So the question is, if you have a function, if you have a matrix-valued function, so N by N matrix-valued function on circle, so A sub X, and I studied up to


## §7 和乐、Floquet–Lyapunov 与 Sutherland 哈密顿量

**[01:23:06–01:23:48]** §7 和乐、Floquet–Lyapunov 与 Sutherland 哈密顿量 · `ChN §3.4 p.12–13` · 定理

transformations of this form when G is a map, it's a periodic function, periodic group-valued function. So what is the normal form, I mean, to which form can I bring this function a sub x? So what is the canonical normal form? And so I say that, I claim that you can make a sub x diagonal and constant.

**[01:23:48–01:24:27]** §7 和乐、Floquet–Lyapunov 与 Sutherland 哈密顿量 · `ChN §3.4 p.12–13` · 定理

non, non, I mean, all the X dependence can be absorbed in the, in G. And so this is, like in a point of theory, well, basically, you try to solve the equation, so you, you try to make A 0, so you try to make A vanish completely by this information. Well, that would require solving an equation A equals DGG inverse.

**[01:24:27–01:25:08]** §7 和乐、Floquet–Lyapunov 与 Sutherland 哈密顿量 · `ChN §3.4 p.12–13` · 定理

I mean, I want to kill A. That means that, it means find G such that A can be written in this form, right? Because, yes. Well, N by N matrix. It's a Hermitian matrix. Just divide by I. Anti-Hermitian matrix. Anti. Okay, well, how to solve this equation? Well, just use that. I need to solve the...

**[01:25:08–01:25:40]** §7 和乐、Floquet–Lyapunov 与 Sutherland 哈密顿量 · `ChN §3.4 p.12–13` · 定理

equation DXG equals AX times G. So it's a first order, ordinary differential equation. You give yourself some initial condition, then you just solve. What's the problem? The problem is that by the time you come back, you are in a circle. So you start with G, let's say 0, you can choose anything you want, and then you...

**[01:25:40–01:26:11]** §7 和乐、Floquet–Lyapunov 与 Sutherland 哈密顿量 · `ChN §3.4 p.12–13` · 定理

You solve, so g of x will be path-ordered exponential from 0 to x integral a sub x. So this notation means Dyson series. So it's 1 plus the integral plus iterated integral. So by the time you came back, you need not arrive at the same g you started with.

**[01:26:11–01:27:52]** §7 和乐、Floquet–Lyapunov 与 Sutherland 哈密顿量 · `ChN §3.4 p.12–13` · 定理

and so that's the abstraction to finding such G so the abstraction to kill A is holonomy monodromy so it's a path of exponential so this is some so if I start at point zero so it's some group element which has eigenvalues so the eigenvalues of G essentially the logarithms of eigenvalues of G is what enters here. So the e to the 2 pi i x1. Actually, maybe, so if 2 pi's are there, then there's no 2 pi here, and there's 2 pi here. So sine squared pi xi minus xj. Okay, so you can make, you can find g such that

**[01:27:56–01:29:11]** §7 和乐、Floquet–Lyapunov 与 Sutherland 哈密顿量 · `ChN §3.4 p.12–13` · 定理

So you cannot find G such that DG will be equal to A times G, but you can always find G such that DG equals A times G minus G times the constant diagonal matrix. So that way you will undo this holonomy. So, okay, three minutes left. Right, so if I find the gauge, so if I make a representative for A, to be constant diagonal, there are still transformations, there are still transformations of this form which will preserve the fact that A is diagonal, but they will change diagonal values. So if you take now the G of the form e to the 2 pi i and 1, sorry, i, 1x, so remember x changes between 0 and 2 pi.

**[01:29:11–01:29:53]** §7 和乐、Floquet–Lyapunov 与 Sutherland 哈密顿量 · `ChN §3.4 p.12–13` · 定理

And my G should be periodic. So that forces numbers N to be integers. And so that will shift. So such transformation applied to A, which is diagonal, will shift Xi by an integer. So this is the affinization of the Y group, which I was talking about. And so it, and it, okay. Now, if you...

**[01:29:53–01:30:39]** §7 和乐、Floquet–Lyapunov 与 Sutherland 哈密顿量 · `ChN §3.4 p.12–13` · 定理

Sorry. Yes, I forgot. So, I needed to explain this thing. So these are transformations which change eigenvalues, but there are also transformations, so G of the form when thetas are constant, so these transformations will not change A at all. And so we need the analog of the Z vector to absorb this remaining symmetry coming from those vectors. And we need just one vector space C to the N, we don't need fields, we don't need X-dependent functions valid in C to the N.

**[01:30:40–01:31:50]** §7 和乐、Floquet–Lyapunov 与 Sutherland 哈密顿量 · `ChN §3.4 p.12–13` · 定理

And so that's why, in the end, it turns out that the contribution of this, so the analog, the loop analog of this momentum, this term in the moment map becomes delta function times nu times 1 minus z, z dagger. So now I've said everything, so if you combine this plus that, set it to zero, Solve the moment map equations and then compute the Hamiltonian, which is the integral of the quadratic Casimir applied to the electric field, you will get that Hamiltonian of Sutherland. So this is how, okay, so in a few examples, I told you, I showed how one can see directly how gauge theory, simple gauge theory,


## §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程

**[01:31:50–01:32:23]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

is actually equivalent to a classical mechanical system of interacting particles. So next we'll discuss various ramifications of this story. We'll go from two-dimensional Yang-Mills theory living on smooth manifolds, maybe on cylinders or on pairs of pants. We'll generalize this story to...

**[01:32:23–01:33:06]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

Yang-Mills theory on forms, and we'll get lots of integrable systems. I don't know what the spine of any manifold is, so I'll explain what I mean by form. Again, maybe it's not what other people knew. I actually, sorry, form is something, it's a word that somebody put in my mouth. I call them origamis, actually.

**[01:33:11–01:34:18]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

So these are spaces with corners, junctions, and all kinds of similarities. Okay, my time is up, so see you all in the afternoon. Any questions? Yes. Okay, so maybe the impression that it was heuristic was because I was doing it in a... I mean, this is completely rigorous.

**[01:34:18–01:34:50]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

and, and, well, it's, what can I say? So there are two ways of, of, of, of thinking about it. So one way is just, just straightforward generalization of the analysis from fine-dimensional algebra to Christmoudi algebra. And another way starts by saying that let's take the standard action of Yang-Mills theory, which I didn't, didn't introduce, write it in the canonical.

**[01:34:50–01:35:21]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

formalism, so write it as a pass from Lagrangian to Hamiltonian, Yang-Mills theory in the presence of sources. So there is a new element here which corresponds to this delta function. It means that you have what's called the Wilson line in some representation. So this is the straightforward...

**[01:35:21–01:35:49]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

analysis of the Gauss law in two-dimensional Yang-Mills theory in the presence of a single Wilson line. And so tomorrow I plan to discuss what happens when you have several Wilson lines and maybe junctions and more general things. Now, the secret of this is, of course, that in two dimensions, Yang-Mills theory has no propagating degrees of freedom. So it is not very surprising that...

**[01:35:49–01:36:19]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

What is called two-dimensional gauge theory is actually equivalent to something which is actually one-dimensional. One-dimensional meaning it's just, you know, classical mechanical system. There is no time and there is no space as such. These degrees of freedom, these coordinates of these particles are precisely the eigenvalues of the holonomy of the dynamical gauge field around the circle.

**[01:36:19–01:36:51]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

And so these other examples which I mentioned in this table are similar in that way. So these are all theories which have no, essentially no local degrees of freedom. But they have global degrees of freedom. So depending on what space-time manifold you put them, you will get quite non-trivial mechanical system, classical mechanical, quantum mechanical system, when you study classical theory or quantum.

**[01:36:53–01:37:22]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

The last three lectures we will be discussing much more sophisticated relations between integrable systems and gauge theories, where the theories will actually live on high-dimensional spacetimes. They will have local degrees of freedom, but there will be an additional structure. There will be a new potent operator acting in the space of states of the theory.

**[01:37:22–01:38:40]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

and the homology of this operator will turn out to be the space of states of something finite dimensional. And so that's this indirect relation. Okay. More questions? Yes. Yes, they will appear in Lagrangian, but they will only live at the point x equals to zero. So the variable z and z dagger So, Wilson line, it's a, so Wilson line, it's a, if you imagine a very heavy charged particle, so heavy quark, like top quark, top quark is very heavy, you can actually make it follow classical trajectory.

**[01:38:40–01:39:09]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

as opposed to light particles, light quarks, which are all over. You cannot squeeze them to... You cannot pinpoint them at that point in space. But heavy objects can be localized in space, and so that's what this represents. Of course, there is a bigger, better world where we sum over all Wilson lines, so we make them dynamical. So that's why we'll consider...

**[01:39:10–01:39:40]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

You know, more general situations when they have dynamics of their own. And so then the sum over all lines can be represented by another field. So that would be now a non-trivial theory, two-dimensional QCD, for example. So Yang-Mills plus charged matter. So that theory in itself is not solvable, but if you expand it in the number of particles in each sector,

**[01:39:40–01:39:59]** §8 总结与问答：二维 Yang–Mills、Wilson 线与后续课程 · `ChN §1 p.3` · 正文

It can be approximated at least by an integrable system which is of that kind or some generalization. Okay, I think we should probably thank Nikita again and take a lunch break.
