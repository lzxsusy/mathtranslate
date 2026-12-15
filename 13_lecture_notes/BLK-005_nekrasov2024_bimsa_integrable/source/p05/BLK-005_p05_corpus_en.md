# Nikita Nekrasov, BIMSA 2024, Integrable Many-Body Systems and Gauge Theories · 第 5 讲（5/5）— 英文转写

全讲时长 01:39:19（5959 s）；本文件覆盖 00:00:00–01:39:16。
英文为 faster-whisper large-v3 转写 + `BLK-005_p05_fixes.tsv` 纠错后的结果，
口语未做书面化改写。本课程为黑板讲座，无讲义页，故源码 `page`/`anchor` 留空，
`section` 指向 `notes_map.md` 的课程大纲；逐块元数据见 `alignment.jsonl`。


## §1 开场：瞬子计数与可积系统的会合，以及 qq-character 的“特征标”之名

**[00:00:00–00:01:07]** §1 开场：瞬子计数与可积系统的会合，以及 qq-character 的“特征标”之名 · `ChN §8.1 p.40` · 正文

Okay, few very quick organizational announcements. First one is we put closing remarks on the schedule and I suspect that probably not very many people will show up for closing remarks so we will stay for maybe two extra minutes after Nikita's lecture to officially say thank you and the closing remarks after lunch or after whenever after exercises yeah we'll just extend the exercises problem-solving and informal discussions part okay and we have the last lecture of the workshop and the last lecture of Nikita's course so our goal in this lecture course is to connect the two stories the story of enumeration

**[00:01:08–00:02:07]** §1 开场：瞬子计数与可积系统的会合，以及 qq-character 的“特征标”之名 · `ChN §8.1 p.40` · 正文

of instantons or integration of moduli spaces of shapes, and the story of integrable systems, quantum integral systems, classical integral systems. Both stories are very rich and vast, so I only touched on maybe some aspects of those, but I want to connect them today, and my goal would be to arrive at this blackboard with at least with understanding of the origin of Lax operators of integral systems from the geometry of moduli spaces of instantons and their generalizations. Before we do that, I want to comment and maybe explain why these observables which we introduced yesterday, or the day before yesterday, why they were called qq-characters and so why they are characters.

**[00:02:07–00:02:36]** §1 开场：瞬子计数与可积系统的会合，以及 qq-character 的“特征标”之名 · `ChN §8.1 p.40` · 正文

So one way to illustrate it is to generalize the problem and these observables in such a way that the classical Lie algebras and the root systems associated with simple Lie algebras will appear and then these observables will be indeed related to the characters of the mental representations of the Lie algebras.


## §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数

**[00:02:36–00:03:06]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

in particular, Koli asked me at some point how does it work for other root systems so I just want to sketch the construction and it will be useful also in understanding some aspects of this relation so okay so what were we doing yesterday so yesterday we said that we were studying some kind of enumerative problem which by localization became a statistical mechanical problem for

**[00:03:06–00:04:14]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

and the problem originally was computing some integrals over the moduli space of sheaves and the sheaves were living on a two-dimensional, complex two-dimensional plane which I call C^2_{12} and I mentioned several times in Andrei's lecture you heard today that it is actually, we should think of this C^2 as sitting inside 4-dimensional complex manifold, in fact, Calabi-Yau fourfold, which is locally a four-plane with coordinates 1, 2, 3, 4. And so there is a transverse, there's some transverse space which intersects with our plane only at one point. And so that plane was C^2_{34}. So then yesterday we started playing

**[00:04:14–00:05:35]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

with this problem I introduced the defect which was so the defect was obtained by performing an orbifold which was acting inside a two-dimensional plane which was and so we had an orbifold in this space so that when you observe it from the blue point of view you only see that something is happening along a line, along a complex curve, or along a two-dimensional surface, and so that looks like a surface defect to the observer who lives, who is attached to that plane, so he sees just a surface defect. But, of course, to the observer who sees, who looks at it from, you know, from beyond, U, right?

**[00:05:35–00:07:15]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

Who sees it as a two-compact dimensional object? I want to be gender neutral. But now when you look at it, you can ask, but why did we do this? Why only C^2_{34} plane? Why couldn't we do some kind of 4-befold in, let's say, 3-4 plane? And what will, again, the Earth observer living on this plane of reality, We'll see. And so let's do that. So let me redraw that picture. Again, this is C^2_{12}. And so we have some rank N sheaves, or for physicists, U(N) instantons. And now I have the transverse complex dimensional plane. And I want to...

**[00:07:15–00:08:20]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

and so on and so forth. So, we can modify this geometry in such a way that the observer who lives here doesn't see anything at all. So, for this observer, the world is flat and carried on three turtles and so everything is nice and quiet, but the transfer space is modified. So, let me modify it by Introducing some group, gamma, which will act here and introduce some kind of four-befall structure. And so what are the natural groups? Well, because of various considerations of supersymmetry or maybe symplectic structure for algebraic geometry, it is natural to take the group gamma to be a subgroup of SU(2), or SL(2) for the price.

**[00:08:28–00:09:06]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

And there is an ADE choice of these subgroups. But let me not kill you with the... No, there is no... So I see. So this guy sees the world is flat. No defects. No, here the world was not flat because it was a surface defect. So something was going on along the two-dimensional surface. There was some, you know, there is some bump on the road. But here nothing is happening.

**[00:09:31–00:10:14]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

No, no, of course not. You look at all rank N torsion-free sheaves. It's just localization. Because you have the framing at infinity, you localize with respect to the maximal torus of the framing. So it's a product of, so your sheaf will split as a direct sum of rank 1 torsion-free sheaves. No, you integrate over all, but the fixed points of the framing group action would be the split sheaves.

**[00:10:18–00:11:44]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

I mean, it's just, alright, so this is what we want to do, and the, in fact, there is not much, okay, let me take as an example, so this example, and this is a special example, but it's connected directly to what we are doing here. So let me take the group to be Z_{r+2}, I apologize for the strange notation, so it acts, by Z3, Z4 going to omegas, omega is the primitive root of unity. And now we just, okay, so now I also need to explain some live framing space. So what you probably have also inferred from Andrei's talk was that this rank N sheaves

**[00:11:44–00:12:54]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

They sort of correspond to doing something on the kind of fattening of this plane, and this fattening is of kind of length N. So if you try to think geometrically about what this Rancanshi describes, they describe kind of surfaces with multiplicity, and this multiplicity is sort of spread out in this transfer direction. So these N guys So this N, and guys, they actually look like, so what I'm trying to say is that you should think of this rank N as sort of corresponding to N points, N points dancing on this transverse plane. And now that I have the group action, and the group acts on this plane, well, it might act on those points somehow.

**[00:12:54–00:14:07]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

and so we want to so there are different ways of different group actions depending on how this group acts on the collection of those points and so one kind of again the simplest way to to let the group act is to say that these points actually form orbits of this group and so in the sense that you say that this is the space of N functions on N So this is bold face N. This is the number N on N copies of gamma orbits. In other words, I'm trying to represent something which on the quotient space, and the quotient is actually, well, it's a singular space. So this is the C^2_{34} divided by gamma. We discussed those quotients for R equals to 0.

**[00:14:07–00:14:47]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

at one of the previous lectures, but, so again, we can, so if you introduce the invariants, I'll change notations, that as an algebraic manifold, this is just a surface described by the equations AB equals C to the power r+2. Wait, wait, wait, wait, wait, wait. So I just want to say that on this quotient space, I have endpoints, okay? So endpoints here.

**[00:14:51–00:16:14]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

and each point on the quotient space, unless it sits at the singularity itself, will leave to an orbit. So this is one orbit, this is another orbit, and so on. So on the covering space, it means that I have N times (r+2) rank, N times (r+2), sheaves with gamma action. Yes, what's the question? So, you see, okay, these are sheaves on C^2, but what I'm trying to describe, I'm trying to describe, you know, kind of a fiber. The fiber of this sheaf should be viewed as a space of complex functions on the zero-dimensional scheme on the transfer space. Yes.

**[00:16:18–00:17:20]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

Right, right. So somewhere, somewhere, somewhere in the sky, there is the rank one sheaf, and we push it forward down. Well, yeah, so because of n copies, but, you know. It's a torsion sheaf on this four-dimensional space. Yes, yes. No, no, of course, this is kind of, this is all infinitesimal picture. I'm just trying, yeah. We have...

**[00:17:20–00:17:51]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

Well, I mean, this is getting inside the meat of the problem. Of course, there are, I mean, we're not just counting sheaves. We have sheaves and we have sections of adjoint bundle twisted by this normal bundle. So in principle, there is room for actually going, you know, finite distance in this space. That's just a question whether you have solutions where the Higgs field has non-trivial values.

**[00:17:52–00:18:59]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

Since we work equivalently with respect to many symmetries, including the torus which acts on that space, we actually cannot move anywhere outside this point because of the torus symmetry. But if you remove this symmetry, then you can go all the way. Okay, so all this is to say that The space N and its character will now split as a sum over both the colors which we had before and the new object which is the irreducible representation of the group gamma. So the group gamma, being cyclic group,

**[00:19:00–00:20:15]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

has a ring of representations which is generated by one-dimensional reducible representations. So let me just call it E0 R1. So these are EREPs where the generator of the cyclic group acts by its S power. So s goes from 0 to r+1. And so I just, for each representation, for each reduced representation, I have an n-dimensional shape. So I have an n-dimensional vector space which will be the fiber of the trivialization of my shape at infinity in that space. And these are now equivariant parameters for the framing group acting there. So the framing group is now GL(N).

**[00:20:15–00:21:44]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

to the power r+2. So for each irreducible representation of my group gamma, I have its own frame. And so if you formulated the problem of doing instanton counting as an integral of, is it a Rief product? Maybe it is a Rief product, yes. These are actually invariants. These are the, so for me this is the, So this is the subgroup of the huge framing group which commutes with the group Z_{r+2}. It's not a real product. Okay. And so the moduli space of how we call them, let's call them quiver instantons, is just the, well, it's the Z_{r+2} invariant locus in the

**[00:21:45–00:23:12]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

derived moduli space of framed rank N(r+2) sheaves on P^2 with trivialization over P^1 at infinity and now this trivialization involves, so the trivialization is now includes the group, the decomposition of the fiber at infinity as a representation in irreducible representations of the group gamma. And my requirement here is that the ranks of the isotypical components are all equal to N. So that's what it means to be a regular sheaf. Now, the new phenomenon is that, well, basically it means that

**[00:23:14–00:24:35]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

It's just a collection of torsion-free sheaves. So E_i is torsion-free on P^2. It is trivialized over P^1 with infinity. So they all have ranks equal to N, but they can have different return classes. disjoint union over now the vectors of instanton charges. And so in doing the counting, we will be summing over these charges with new parameters. And that's the proliferation of the coupling constants, which we also saw in this example. So it means that what used to be the single Q will now become a collection, q_0, ..., q_{r+1}.

**[00:24:38–00:25:45]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

So we'll be, we'll have the z function and other functions which are now collections of, so the arguments are all of these two varying parameters, the vector of q couplings, but we still have the three parameters epsilon 1, epsilon 2, epsilon 3, because the symmetry, we still have the symmetry of rotations of this plane and We also have a symmetry of rotation of that plane. What's so special about the cyclic group is that the, well, it commutes with the torus action, so we don't lose any parameters. If you take the dihedral or icosahedral, or I forgot what they called, so the groups which are, the Kleinian groups which correspond to the exceptional,

**[00:25:45–00:26:16]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

exceptional series, then they actually, they will rotate Z3 into Z4, and so you will not, we will not have the independent symmetry of, with epsilon 3 and epsilon 4 parameters, so we will have to impose an additional relation on epsilon 1 and epsilon 2. So that theory is slightly more complicated because of that, because you have fewer parameters to play with.

**[00:26:16–00:27:37]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

But for now, let's stay within A-series. And so, okay, instanton here. And then we have this huge product over, oh, sorry, sorry, sorry, sorry. Of course, we'll have now the sum over the collections of partitions, which now will be labeled by two integers, alpha and S, So for each sheaf, it will split into sum of rank one sheaves, and they all are monomial ideal sheaves, so they're labeled by their own partition. So it's now N times (r+2) tuple of Young diagrams, and so the number k_s is just the sum over alpha from 1 to N of the size of diagram on the S.

**[00:27:38–00:28:10]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

But then the measure which you put here can be obtained simply from the formulas which we had already by the simple rule. So you write the formula for the theory with the gauge group of that rank, and then you just keep terms of Z_{r+2} charge equal to 0. So what is the charge?

**[00:28:10–00:29:30]** §2 横截平面上的 Z_{r+2} 轨形与 Â_{r+1} 瞬子计数 · `ChN §7.11 p.38–39; §8.1 p.40–41` · 构造

So again, we will assign the charges to this parameter, so this guy will have charge S, just read it off the index, epsilon 1 and epsilon 2 have charge 0, epsilon 3 has charge 1, and epsilon 4 has charge minus 1. So you take the expression from Wednesday, so these expressions were some linear functions of A, epsilon, and epsilons, and then you just compute the charge of the linear combination of this expression to be simply the sum alpha s times s, plus m3 minus m4, modulo r+2. So if this is 0, then you keep this factor, and if it's not, you just throw it away.


## §3 McKay 图、线性 A_r 理论退化与 A_1 测度

**[00:29:36–00:30:00]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

So the big gauge, so that's the, this is the thing which is hard to understand in quantum field theory, but this is what you learn in string theory course. So this is, the big gauge group doesn't exist, actually. It was, yes, yes. I mean, maybe it exists in some, you know, in this.

**[00:30:00–00:30:31]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

If you add back all string excitations, so this becomes D-brains, we're doing some kind of open strings, but this orbifold projection, it's a projection, it does not exist. So the gauge group is what survives the projection. Yes. Maybe, sorry, sorry, sorry, no. Of course...

**[00:30:31–00:30:54]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

I'm speaking from the perspective of quantum field theory. But these days, one should speak from the perspective of condensed matter theory. And in condensed matter, you know, gauge symmetries and all kinds of projections, they are all effective things. These are things which exist at low energy. So, for example, there is famous Kitaev toric code, which is a kind of a gauge theory.

**[00:30:54–00:31:47]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

In his approach, all gauge constraints are just low energy approximations. So maybe there is some bigger theory in which... So the instantons will be with this gauge group. So these are the instantons which I'm counting. Of course. Yes, yes. So it's a collection of...

**[00:31:47–00:32:18]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

r+2 U(N) instantons, but the whole story is that these are now instantons with matter. So this word derived means that from a conventional field's point of view, it's a theory with bifundamental hypermultiplets. So they talk to each other. So they solve different equations. They solve these non-Abelian Seiberg–Witten equations with matter fields.

**[00:32:20–00:33:13]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

Well, on the localization locus, they are actually instantons. The metric fields vanish on the solutions of the equations. But the fluctuations contribute to the integral, and that's what we are discussing. Yes, yes, that's what I'm doing. I'm just explaining quiver gauge theory in this geometric way. Yes. So when you do it carefully, so when you do it carefully, and that's, maybe that's, let me...

**[00:33:13–00:33:50]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

Draw the picture which Andrei alluded to. So let me just draw the picture, maybe it will answer a thousand questions. So the picture is the following. So we organize the representations of the group Z_{r+2} into McKay graph. So what is this graph? So the vertices are representations, R0, R1, and so on, and this is R, r+1.

**[00:33:50–00:34:29]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

and the edges are decompositions of the tensor product of each representation with a two-dimensional representation which I have defined for you but there, this is my two-dimensional representation so this is, so it decomposes with some multiplicities and so these multiplicities are encoded by this graph so of course it's a two-dimensional representation which is actually a sum of two one-dimensional representations and so

**[00:34:29–00:35:11]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

So if you multiply this guy, you'll get the sum of these two. If you multiply this guy, you'll get the sum of these two. And now, in doing what I did, you promote these vertices into vector spaces. And in fact, you promote them into sheaves. So they become sheaves of rank N. And so we study the moduli spaces of those sheaves. But on top of those sheaves, so we should think of

**[00:35:11–00:35:52]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

These moduli spaces of abstracted space with abstractions coming from derived homs between sheaves connected by the edges. And so that's what we're doing. So we integrate over the product of the usual moduli spaces of framed sheaves. The equivariant, I mean, again, well, some kind of elliptic class of those things.

**[00:35:52–00:36:37]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

So, sum, and then epsilon 3 is the argument of this, of this elliptic class. Yes, so this is called A_{r+1}-hat theory. r equals minus 1 is the, r equals minus 1 is the minimum one. It's when I do nothing. And so that's A_0-hat which we started with. Okay, so it looks like I'm...

**[00:36:37–00:38:00]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

complicated things, but I actually want to simplify things. And all this is done for the sake of illustration. So to arrive there, let me now take the limit. The example continued. So now I set q_0 and q_{r+1} to 0. So what that means, it means that of this chain of sheaves, these guys, and now just fixed vector spaces. Just trivial sheets. Just vector spaces. No, no, no, no. So, okay, for the experts, for the experts, the mass of the bifundamental which connects the nodes S and S plus 1, the fundamental field, is computed as follows. It is epsilon 3 over r+2.

**[00:38:00–00:39:31]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

plus the difference of the Yuan parts of the Coulomb parameters. So it's the sum over alpha from 1 to N of S plus 1 minus A alpha S. All right. Okay, let's spend more time. So why is this a simplification? Well, because then actually things start looking much, much, much simpler than they looked before. And in particular, If, let's say, r is equal to... So this gives me A_r type theory. So as you can see, this is now... This part is a Dynkin diagram of A-A-R type. And these are just some decorations. So in particular for the A1, let me just tell you what is the measure which we will get for A_1 theory. So now...

**[00:39:31–00:40:06]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

A_1 means that I only have, so now s goes from 1 to r. This is why it was some strange choice of the group 0 plus 1. So now we have only r times N partitions to sum over. And for A1, we'll have our old, good old set of N partitions. And this measure will be now...

**[00:40:06–00:40:56]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

The product over alpha, alpha prime. We'll have the denominator, which are the products over the partitions as before, with legs and arms. But the numerator will be now a different type of object built out of Yang diagram, which follows by this projection. So this is an interesting fact about the...

**[00:40:56–00:42:25]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

Okay, so what it will be, it will be A alpha minus M, so now I will introduce notation, so a_{0,s}, which we still have, I will call m^-_s, and AR plus, so notation, a_{0,s} will be called m^-_s, and a_{r+1,s}. plus epsilon 1 plus epsilon 2 will be called m^+_s. So, yeah, so you have bifundamentals for the middle nodes and fundamentals for the two. And for A1, there will be only two fundamentals. Yeah, but this is general. So, okay, yes, that's what I want to say. So this will be the content polynomial times, and then the product over S from 1 to N.

**[00:42:27–00:43:44]** §3 McKay 图、线性 A_r 理论退化与 A_1 测度 · `ChN §6.5 p.27; §8.2 p.42` · 构造

So these are contents of boxes. So in denominator you have arms and legs, and numerator you have contents. And you got it just by doing this general procedure. But it's a much simpler theory to analyze. And now to this whole picture of this beautiful world, we'll now add the qq-character, qq-character. So now I will add one-dimensional objects, so rank one sheaf extending in that direction. So this guy is no longer happy. What? Something happens at one point. Well, for the general theory, we'll have to take the formula which I wrote, which was the sum over one partition.


## §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character

**[00:43:44–00:44:15]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

and do the orbifold projection. But now in this simplified case, the qq-character... So first of all, sorry, I should explain one thing. When I say rank one sheaf, now because of the orbifold structure, because of the orbifold group acting on the space, I need to specify also how does it transform under the group action.

**[00:44:15–00:45:23]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

and so we have even for rank one we now have r+2 choices because the fibers infinity can transform in one of these useful representations of the group and so we have that's why we'll have not a character but characters so they will be labeled by so fundamental qq-characters they will be labeled by the letter S It will be the functions of X. And, oh my God, I need to start with the definition of the Y-observable. So the Y-observables also get their orbifold dress. But that's kind of easy, and that's almost, so now we'll just have, yes, yes, yes, you see I have laxa print.

**[00:45:25–00:46:01]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

No, I said that we'll go back to the complicated case of A_0-hat, but we need to first grow some muscles. And so we will deal with simple linear quiver type theories first, and then we'll go back to this. Yeah, of course, these theories also correspond to quantum integral systems. They're just not Calogero. They're Calogero with spin degrees of freedom. Okay, so first...

**[00:46:01–00:46:31]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

So if I have a, so the Y-observable, which was, remember it was a sheaf, which was essentially fiber of the tautological sheaf at this point. So now this tautological sheaf has, well, this point has an orbifold action. And so I need to specify which one, which representation I'm taking. So let me just write the formula for you.

**[00:46:32–00:47:22]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

It's the same formula we had before, but now it's just a little bit refined because it has now this additional index. It is the same formula. I'm just using, so just put the index S at appropriate places. It is a little bit misleading that it is so simple. Maybe in the exercise session we'll compute the y-observables in the presence of the surface defect, which is different from default.

**[00:47:22–00:48:01]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

There you will see that it is a little bit different. It was less simple, but still straightforward. So basically I'm just introducing the Y-observables for each of these gauge groups. Very natural thing. So this should go like... You could repeat the same story. We start with this observable. Its expectation values will have poles. We'll try to cancel them. Now the cancellations will depend on which instanton...

**[00:48:01–00:49:08]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

so in which gauge group the instantons are sitting and something interesting will start happening because now the nodes of the quiver will start talking to each other so you see I again I cancelled the poles in the summation of a Yang diagram corresponding to the node ES but then I introduced the poles from s-1 and s+1. And so we'll need to close it up. Yes, yes, right. So all this, so this formula is just the same summation over the single Yang diagram we had before, but now this Yang diagram is colored. And now it is colored according to the Z_{r+2} action.

**[00:49:09–00:49:40]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

So now if I draw it carefully, or try to draw it carefully, if this is Z3 and this is Z4 direction, so now the colors are according to the distance to the diagonal. So these guys, so my diagram, so the rule is the following, that you give this box color S, so this is Z_{r+2}.

**[00:49:41–00:50:20]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

charge S. And so all these boxes have charge S. And now in this direction Z3 grows, so this box will have charge S plus 1. So the color is blue. And this box will have charge S plus 2. And so the weight of the diagram, so the weight of that diagram will be q_s to the power 3, and then q_{s+1}.

**[00:50:20–00:51:31]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

to the power 2, and then q_{s+2} to the power 2, but in fact, because of the periodicity, if the diagram grows sufficiently far away, you may get additional contributions, but now, if I'm in the AR situation, where q_0 is equal to 0, and q_{r+1} is equal to 0, If my diagram grows too far to the right or too far to the left, its weight will be killed. Its weight will be zero. So only lambdas for which every box, so every box lambda has Z_{r+2} parity charge equals to S plus I minus J, they should be strictly

**[00:51:31–00:52:10]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

above zero and strictly less than r+1. So once again, the weight of the diagram is the product over all boxes in the diagram Q with the index S plus I minus J. So this is what replaces what we had previously as Q to the size lambda. So this is the weight. And now, so I don't want Q zero or Q r+1 appearing in this product because that would kill the contribution.

**[00:52:10–00:53:06]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

So that restricts my choice of lambdas. And so there is only finite number of lambdas. And in fact, this finite number is equal to r+1 choose S. In fact, these are fixed points in the Grassmannian, Schubert cells, or vectors in S fundamental representation. Say it again? Yes?

**[00:53:11–00:53:45]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

No, no, no. So those homes, they were in the measure which I raised. So this is now something new. So this is counting in your length. So this is counting homs between this rank 1 sheaf and that, and those. Yes, so these are these things. Right, right, right. Okay, so the qq-character in this case.

**[00:53:46–00:55:18]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

ends up being a rather simple thing. So let me write the formula. So, okay, remember, so by this rule, Y naught of X is just a polynomial, just a product of, I should have, sorry, this is wrong notation. This is zero, this is alpha, so alpha, alpha, I apologize. And similarly, Y r+1 of X plus epsilon 1 minus epsilon 1 minus epsilon 2 is product simply because for the nodes 0 and r+1, the partitions are empty. So the boundary consists of just single box with the trivial contents of this. So now I can write the formula.

**[00:55:18–00:56:36]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

Let me introduce a shorthand notation. Epsilon without index is just epsilon 1 plus epsilon 2. And then it's a sum over all L-element subsets of the set containing 0 to nr plus 1. And this is the product of B from 1 to L, Z, I, lambda, IB. Where I introduced, again, so I apologize, I have to introduce a little bit of notation. So Lambda_i(x) is z_i times Y_{i+1} over Y_i, i from 0 to r, and ZI is z_0 times q_1...q_i.

**[00:56:36–00:57:45]** §4 带轨形指标的 Y 观测量、着色杨图与基本 qq-character · `ChN §7.8–7.9 p.36–38; §8.2 p.42` · 构造

So this is some excessive notation, but it is convenient for calculations. So if you ever looked at Frenkel–Reshetikhin paper on Q-characters, you would start recognizing something. So lambdas are kind of quantum eigenvalues of something. Okay, made a mistake, minus L. So it looks like you're doing some kind of symmetric functions of these eigenvalues, but the arguments are shifted from time to time. So this is a little bit of non-commutativity going on here. So now let me do a very, very fast forward. How much time do I have? Okay, super fast forward. Say some keywords.


## §5 ε1,ε2→0 极限形状、生成函数与谱曲线

**[00:57:45–00:58:30]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

Let's take epsilon 1, epsilon 2 going to zero limit. So then it turns out that in this limit, the expectation values, which we were computing, which we were discussing, and so on, they factorize. So I'm talking about properly normalized expectation values. So this is 1 over, in this limit, this is in this limit. So this is called the limit shape.

**[00:58:33–00:59:07]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

phenomenon, and so it goes back to Vershik and Kerov, Logan and Shepp from the 70s. And the main importance of this limit for us is that on the one hand, I told you that the expectation values of the qq-characters, before they can limit, they were analytic functions of x, have no poles in x.

**[00:59:07–00:59:41]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

Yet, by inspection of this expression, you can see that, let's say, in cohomological theory, well, in any theory actually, so it has no pulse, so it's a holomorphic section of some line bundle, and these expressions, they are sums of terms which are all sections of line bundles of the same degree. So this whole thing is a holomorphic section of some line bundle.

**[00:59:42–00:59:55]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

which is good. On the other hand, we can now, in this limit, we can relate this expectation value, let me call it Ts of x.

**[01:00:01–01:00:42]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

of degree N, line bundle over elliptic curve. This is the elliptic curve of elliptic cohomology theory. On the other hand, by this factorization property, this is equal to the expectation value of the product of expectation values. And so we can sums and products of expectation values. This was before taking limit.

**[01:00:43–01:01:23]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

And now we have that TS is just the sum, so it's Y0 times the elementary symmetric, so divide by the product Z0 times the S elementary symmetric function of this quantity lambda, so lambda 0 lambda r+1. So now lambda, these are actually expectation values.

**[01:01:23–01:02:36]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

of ZI, so now lambda I is the expectation value in the limit. Okay, so we now have a system of algebraic equations. So you have, you need to start by, you fix some polynomials, or polynomials of some theta functions of degree N, and you want to recover lambdas by inverting this relation. So how to do that? Well, the simple way to do this is to compute the introduce a generative function. So let's multiply it by this product. Multiply ATS of X and multiply by variable Z inverse to the power S. And let's take the sum from 0 to r+1. So then this is going to be just the product Y0 of X from 0 to r+1, 1 minus Z inverse.

**[01:02:36–01:03:10]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

ZI, YI plus 1, divided by YI. So the left-hand side, we note it as R(x,z). So it's a holomorphic section of line bundle of degree N with respect to X, and it's a polynomial of degree r+1 with respect to Z inverse. So there's some finite dimensional set of parameters which control this thing. So this is kind of algebraic object.

**[01:03:15–01:03:54]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

And the set of zeros, so if I set this to zero, I'll get an algebraic curve in elliptic curve cross P^1. So the elliptic curve is where X lives, and P^1 is where Z lives. And what does this curve describe? It describes the sheets of this function. So ZI, that's very...

**[01:03:55–01:04:32]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

Y is observation. So ZI's are fixed parameters. They were my Kaplan constants. Notice it's just one equation. It just has, this equation has many branches. So these are branches. So I'll start using this blackboard because we are getting too close and closer to where we want to get. And this is what we were working on with Igor Krichever, I mean, the last months when he was with us. So this is,

**[01:04:32–01:05:04]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

very much in the spirit of his view of many things. So if I draw this in this way, so this is x, very good, very good. No, no, no, z0 and z, etc. are fixed variables. Wait, wait, wait, wait, wait, let me draw this. Okay, so I'm drawing this now for the...

**[01:05:05–01:05:45]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

Let me go to the rational limit so that I can draw things. Well, there are no good formulas in any case. Okay, let's not slow me down for the moment. Let me say something and then we can discuss. So over this point, my curve, so this is X plane, so this is infinity on the X line, and then these guys will be the points.

**[01:05:45–01:06:26]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

which Vanya is talking about, z0, z1, zr plus 1, and now the curve is a set of zeros of this equation, so then it will, you know, do something, and over, okay, maybe I should have written it in another direction, okay, what did you want to ask? There are no good formulas for y's in any case, so the formulas for y's are the solutions of an algebraic equation.

**[01:06:26–01:07:06]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

Go to Galois, you know, good formulas for Ys. Yeah, but it's as good as it gets. But the point is, so which I should have said, was that nevertheless the original parameters, the original variables A, which we had to fix, so they will be related to the periods. Yes, yes, yes, so the genus...

**[01:07:07–01:07:52]** §5 ε1,ε2→0 极限形状、生成函数与谱曲线 · `ChN §8.3 p.43` · 定理

The genus is what you want. So the genus, this curve, is the product of r times N. Well, it's a curve of, so we're just accounting degree and using a junction formula. Okay, so you get the curve. So this is the curve. So this is the curve, and we want to say that this is a spectral curve. But it's a spectral curve for what? So we need to produce an operator.


## §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式

**[01:07:52–01:09:20]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

So my claim is that there is an operator also, such that the determinant of that operator, which depends on two variables x and z, is equal to this object here. So let's build that, and then we'll discuss the details. So to get the operator, we need to now do both things. So we combine this orbit folding, which we had before, and we introduce the orbifold in the 2-4 plane. So now add surface defect. So we add surface defect by introducing also the Z_N-orbifold. And so in a sense, we are dealing with an orbifold structure with respect to a bigger group. And so the representations of this bigger group are labeled now by two integers.

**[01:09:20–01:10:00]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

circular or linear quiver structure will get an extra dimension so now each each thing will become so this is now is Z_N cyclic structure and so on so that starts approaching so that becomes so the whole thing starts looking like a lattice model on the two-dimensional torus but it's pretty concretely very concretely what will happen was will be that now each

**[01:10:00–01:10:56]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

Y-observable S YS will become now a bunch of Y-observables. So now Omega, so S labels representations of Z_{r+2} group and Omega labels representations of the Z_N group. So this guy is now, so I'm writing this, okay, so this is, and then, so this is going to be the product over all partitions of a given type.

**[01:10:56–01:12:57]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

S, and here, so here the condition, so this is if beta plus J-1 is equal to S modulo N, so this is an example of the projection, so this is delta beta plus, it means what? It means what? Sorry. Who is not zero. Oh, yeah, yeah, so back to the general case. Yeah, back to the general case. So I'm writing the formula for, I'm writing the microscopic formula first, and then we'll go to limit epsilon. There will be what? Wait, wait a second, okay. So now, basically, I can organize this rectangular collection of observables into a collection of diagonal matrices. So I will...

**[01:12:58–01:13:44]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

It turns out that you can package everything into matrices. So I keep the index S, which is the quiver index, and organize N-1. So it's a diagonal N by N matrix. Why is it a matrix? Well, because of this shift. So if you have good eyes, you will see that I have one condition in one factor and another condition which has a shift by one.

**[01:13:44–01:14:14]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

another factor so it turns out that the way to organize these quantities into fractional qq-character which is now which is what we'll encode encode the limit shape of the system you write the product of matrices and the matrices will have the form C hat Z hat

**[01:14:23–01:14:58]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

y0 of x. So this is in the limit epsilon 1, epsilon 2 to 0, but the thing is that this is the similar sum, so it's a sum of the matrix product now, 0, z hat, s minus 1, and then it's a matrix of the Q2 characters, x, and then there is a, let's see, z.

**[01:15:02–01:15:36]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

So where is C? So HATS stands for matrices. Not everything is diagonal. So far, Y is a diagonal, but there is one non-diagonal matrix in this business, and it generates the rest. So there is this matrix C, which is a cyclic shift with the multiplication by z inverse at the end. So it's a matrix nth root of z inverse.

**[01:15:36–01:16:08]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

So this little shift which you have in these formulas can be packaged in the following statement that this matrix product, so it's a product which is ordered in some way, I think it's in that direction. So it has r+1 factors. The claim is that if you open brackets and decompose and reorder things, so here you have this shift matrix.

**[01:16:08–01:17:25]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

raised to the power S. The coefficient of this object will be the collection of the qq-characters, so fractional qq-characters. So this is again a diagonal matrix whose entries are now the fractional qq-characters. And the main theory about fractional qq-characters is that the expectation values are also regular. So Z matrix It's a diagonal matrix again, so its entries are z i omega, and so z i omega plus 1 over z i omega is q i omega. So now that we have both quiver and the surface defect, we have these fractional couplings in abundance, so we can parameterize them in this way. So this is regular, and so it's a holomorphic section.

**[01:17:26–01:18:36]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

of degree 1 bundle. And so that's the whole excitement, that it's just degree 1. So it has only one, it's degree 1 because of that. You see, by doing this, Z_N-orbifold, I've managed to factorize my Y-observable into products of something of rank 1. So more geometrically, so previously, so the Y-observable, without surface defect was the it was a kind of fiber of the rank n-sheaf and now with the surface defect I'm splitting into into one-dimensional components just splitting it with the surface and so this is a homomorphic section of degree 1 bundle and now I'm organizing them in this diagonal matrix and so now this is an operator so let me call it

**[01:18:36–01:19:38]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

D hat of X and Z. And as a function of X, now we take a limit and do everything on the expectation values. So this is now expectation values, expectation values, expectation values. And look at what have we achieved. This is an operator-valued function of X and Z. As a function of X, it's a linear function. It's a section of degree one line bundle. As a function of Z, well, it's still a polynomial of some degree, but it's built out of very simple things. So if I want to reconstruct these entries, I need to learn how to factorize the matrix into the product of matrices of the form one minus a shift operator.

**[01:19:39–01:20:40]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

and Anton Dzhamay here is one of the experts on that in this business but if you are a very simple minded person we just look at the solutions of the equation this is equal to zero so if you solve this equation well it's a matrix product so one of the factors will have to annihilate this guy so you can actually recover the entries from the eigenfunction So if you know the kernel of this operator, you will recover eventually these guys. There's a bit of a story of how to deal with the multivariateness and so on, and I will not get into that. So what's the relation of that? I'm almost finished with this part of the story. What's the relation of this matrix relation equation with this equation? That's the relation.

**[01:20:46–01:21:24]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

Okay, let's, let's, now let's get, no, no, no, we get Lax operator without, this is the relation, so the relation is this one, this is the relation. If you take the determinant of this operator, the right-hand side or left-hand side, the left-hand side will be the product of determinants, and then a simple fact about the products of shift matrix and diagonal matrix. If A is a diagonal matrix,

**[01:21:25–01:21:58]** §6 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式 · `ChN §8.4 p.43` · 构造

Then the determinant of this guy is simply 1-Z inverse determinant of A. We can do it in exercises. So the determinant will factorize, and lo and behold, these Ys without heads are just the products of the fraction of Ys. So these are just determinants of the Ys with heads. And also ZIs are determinants of capital ZI heads, and so on and so forth.


## §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统

**[01:21:59–01:22:28]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

So, if my determinant vanishes, which is where my spectral curve sits, then this operator has a kernel, and so then I can play this game of solving for this Y. Now, where is the Lax operator? This is not yet the Lax operator of the form we understand. Let me do it in the rational case.

**[01:22:28–01:23:02]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

And I'll leave it to you as an exercise to do it in the elliptic case. It should not be that difficult. In the rational case, because D is a degree 1 polynomial in X, there's a general formula for degree 1 polynomials, right? So this is X times D0 of Z plus D1 of Z.

**[01:23:05–01:23:35]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

Now, d0 of z is actually a very simple thing. In order to extract d0, we just need to take a limit when x goes to infinity. And the only way we can get something linear in x is that we extract x from here, and here we just replace them by unity. So d0 is simply the product of 1 minus c hat zi hat.

**[01:23:40–01:25:22]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

So we can write this as d0 of z times x minus l hat of z, where l hat of z will be now the Lax operator, which is d0 z inverse d1 of z. So now this object has singularities in z variable, because by this formula, the determinant of d0 of z is simply 1 minus z inverse zi. So singularities, so the poles, so poles of L of z are at z equals z0, z1, zr plus 1, and therefore, so we can rewrite it as a sum with some residues.

**[01:25:23–01:25:58]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

And because of the nature of this operator, the residues would be rank 1 matrices. Simply, why they're rank 1? That's simply because, well, when you invert an operator, which is a polynomial in Z, the residues, so the poles are at the zeros of the determinant, and the residues are essentially the projections of the kernel of the dual operator.

**[01:25:58–01:26:26]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

depend on everything. L hat depend on Z hat. And if you like, yeah, maybe you can organize them into A's. So they contain information both about the theory without surface defect, which from the point of view of integral system are integrals of motion.

**[01:26:26–01:27:43]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

but they have twice as much information in there because the surface defect brings the data of these ZI's which are not visible in the bulk theory and so these are actually degrees of freedom which actually change in the lax flow ZI's are the parameters of the surface defect The product, so the product of omega, okay, so z i hat is, for each i, it's n numbers. The product is fixed by their gauge coupling constant, which leaves you with n-1 parameters. So these are dynamical parameters. So that way you have n-1 dynamical parameters times r. And the total dimension of the phase space would be twice that.

**[01:27:45–01:28:24]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

because that also includes the integrals of motion. Okay, so now this is Lax operator and no, A's are just integrals of motion. Yes, okay, so okay, so okay, once again, so we have A alpha S, so A alpha S, right, so these were our parameters, so we don't get more parameters by orbifolding.

**[01:28:24–01:28:57]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

So how many parameters we have here? So we have N and we have R plus, originally we had r+2, but of these R are parameters which are corresponding to the dynamic gauge group plus 2 which are masses. Now out of these N parameters, because of this relation, the centers of masses are sent to masses.

**[01:28:59–01:30:00]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

So these are dynamical, plus 1, which is the external parameter, which is the mass parameter. So you have N-1 times R times R coulomb modulus. So these are the parameters of your theorem. In fact, that should be the genus of the curve. Yes, yes. So they count, so for each of these rank N sheaves, the parabolic structure of the sheaf along the curve requires additional parameters because now the quotients can have no trivial first Chern class. So I'm counting all of those and these are the counting parameters. Right. Okay, so this is called, so this is going to be the Lax operator of Gaudin.

**[01:30:00–01:30:35]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

Garnier system on genus 0 curve with r plus 3 punctures, additional punctures being at 0 and infinity. So in order to make from this Lax operator an holomorphic Higgs field, we multiply by dz. And so maybe divide by 0. Multiply by, so the Higgs field.

**[01:30:35–01:31:10]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

is dz over z times this Lax operator. And I don't have time to verify that when z goes to zero, when z goes to infinity, this operator approaches the diagonal matrix whose eigenvalues are determined by the masses, by these masses. So these are the eigenvalues. So these eigenvalues of the residue of phi at zero or infinity.

**[01:31:12–01:31:39]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

So it's a Hitchin system, a kind of meromorphic Hitchin system, where the Higgs field has generic eigenvalues over 0 and infinity, but has rank 1 residue over the points Z0, Zr plus 1. Maybe I overdid it, so maybe... I don't know, it's okay.

**[01:31:40–01:32:22]** §7 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统 · `ChN §8.4 p.44` · 定理

We can scale, I mean, so these guys, Z, were defined up to overall scheme, so I can set one of them to be 1, and so then you'll be left with r parameters. All right. No, no, no, no, the symmetry has been completely, there's no symmetry. The symmetry was used in constructing this, but it can totally disappear. It's interesting. Who has what? Ah, okay, so since LIs are...


## §8 面缺陷期望值、Hamilton–Jacobi 关系与 Lagrange 子簇

**[01:32:22–01:33:05]** §8 面缺陷期望值、Hamilton–Jacobi 关系与 Lagrange 子簇 · 定理

rank 1, so these are rank 1, so we can do witness products, U, I, when U is a vector and V is a covector, there is a symplectic structure, so these are, okay, okay, very good question, very good question, so why is, how come, where is the Poisson structure? So we need to think about the following, that if we take the expectation value of the surface defect, so this is the

**[01:33:05–01:34:24]** §8 面缺陷期望值、Hamilton–Jacobi 关系与 Lagrange 子簇 · 定理

expectation, so this is the, okay, let me just write it, so it's a surface defect expectation value, if I compute its derivative with respect to ZIS example, okay, almost by definition, so first of all, if I compute the derivative with respect to q_{s,ω}, if you normalize it properly, so that will give you the expectation value of the maybe multiplied by epsilon-1. So this is going to give me something like A S omega plus epsilon-1 S omega. So this is the expectation value of the fractional instanton charge, which you can extract from the expansion of the Y-observable of infinity. And in the limit, in the classical limit epsilon-1, epsilon-2 to 0, so this psi will behave

**[01:34:24–01:34:59]** §8 面缺陷期望值、Hamilton–Jacobi 关系与 Lagrange 子簇 · 定理

In the quasi-classical way, when S depends on whatever parameters we had, so Z, I, Z, S, Omega, A, S, Omega, and so on. And so this relation will become the relation that the derivative of S with respect to Z will give you the actual entries of U.

**[01:34:59–01:35:32]** §8 面缺陷期望值、Hamilton–Jacobi 关系与 Lagrange 子簇 · 定理

and V vectors. Now, the way to understand this relation is that this is the Hamilton-Jacobi potential which expresses the momenta through coordinates. And so this is where you can derive the symplectic structure on the residues of this Lax operator. So this enumerative geometry produces for you kind of a Lagrangian subvariety.

**[01:35:32–01:36:39]** §8 面缺陷期望值、Hamilton–Jacobi 关系与 Lagrange 子簇 · 定理

in the phase space of this integrable system, which is generic. So we describe this phase space not point by point, but Lagrangian sub-variety by Lagrangian sub-variety. So that moduli relation, which is the product is equal to the positions of these points, are the dynamical variables. So the coordinates on the phase space and momenta are derived from this Lagrangian subvariety. Okay, so after we've grown the muscle with the linear, with the finite A-type theory, there is a similar but slightly more complicated formula for the original A_0-hat theory, which involves the infinite product in both directions, which is the kind of the matrix version of the product formula for the Jacobi theta function.


## §9 仿射 Â_0 情形、Jacobi 三重积与 Krichever 的椭圆 Calogero–Moser Lax 算子

**[01:36:39–01:37:50]** §9 仿射 Â_0 情形、Jacobi 三重积与 Krichever 的椭圆 Calogero–Moser Lax 算子 · `ChN §8.4 p.44` · 注

and the formula for Jacobian theta function has a left-hand side and a right-hand side and so the left-hand side will have the product of these guys where the role of yi will be played by y hat without i because there is only one gate group but it's shifted by epsilon 3 and so i now becomes an integer valued and the right hand side will have the qq-characters which again are shifted so and but these interesting products will contain so they will become like Q to the quadratic function and so this is the right hand side of Jacobi identity except that it's now dressed with qq-characters and matrices infinite product here it's finite because it's a finite

**[01:37:50–01:38:31]** §9 仿射 Â_0 情形、Jacobi 三重积与 Krichever 的椭圆 Calogero–Moser Lax 算子 · `ChN §8.4 p.44` · 注

Dynkin diagram. And for the affine case, the product will be infinite as in Jacobi triple product identity, which, okay, we should, so we now call it like it's a boson-fermion correspondence, right? So it's a correspondence between Fock space built on fermions and Fock space built on bosons. That's the way we prove it. Right, which, and you can, so there are different, so in this,

**[01:38:31–01:39:01]** §9 仿射 Â_0 情形、Jacobi 三重积与 Krichever 的椭圆 Calogero–Moser Lax 算子 · `ChN §8.4 p.44` · 注

approach. Jacobi is actually A_0-hat. It's not SO2. And then out of that, by, again, this song and dance with projections, you can get any algebra. And so the analog of this D hat will be the yet another representation of the Lax operator of elliptic Calogero–Moser system found by Krichever, but which keeps showing up new faces. And so...

**[01:39:01–01:39:16]** §9 仿射 Â_0 情形、Jacobi 三重积与 Krichever 的椭圆 Calogero–Moser Lax 算子 · `ChN §8.4 p.44` · 注

As this problem, Igor's legacy keeps going on. I apologize for going over time. Let's thank Nikita. Wonderful.
