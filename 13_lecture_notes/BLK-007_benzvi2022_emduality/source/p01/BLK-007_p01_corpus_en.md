# David Ben-Zvi, INI 2022, The Langlands Program as Electric-Magnetic Duality · 第 1 讲（1/4）— 英文转写

全讲时长 01:03:29（3809 s）；本文件覆盖 00:00:00–01:02:46。
英文为 faster-whisper large-v3 转写 + `BLK-007_p01_fixes.tsv` 纠错后的结果，
口语未做书面化改写。本课程为黑板讲座，无讲义页，故源码 `page`/`anchor` 留空，
`section` 指向 `notes_map.md` 的课程大纲；逐块元数据见 `alignment.jsonl`。


## §1 开场：把 Langlands 纲领写成 TQFT 的纲领

**[00:00:00–00:00:28]** §1 开场：把 Langlands 纲领写成 TQFT 的纲领 · 引子

So then let's start the last session of the day. So we're very happy to have David Ben-Zvi here, who will teach us everything about Langlands Program and connections to physics and geometry and everything else. So please go ahead. David Ben-Zvi Thank you. Thank you very much for the invitation. Yeah, so it's a great pleasure to be here. And so I'm giving a series of four talks. And my goal is to, my kind of agenda is, I guess, two-part.

**[00:00:28–00:01:00]** §1 开场：把 Langlands 纲领写成 TQFT 的纲领 · 引子

I want to kind of present a picture. Maybe picture is kind of a kind word for it. It's maybe a kind of a rough caricature. But some kind of picture of the Langlands Program. I guess I'm wearing the t-shirt. We had a three-week workshop on the Langlands Program in IHES that I'm coming from. And maybe I'll report some pictures from there. I want to present some kind of nontraditional caricature of the Langlands Program.

**[00:01:00–00:01:28]** §1 开场：把 Langlands 纲领写成 TQFT 的纲领 · 引子

That's phrased in the language or the intuition of topological quantum field theory. So it's kind of a different way in which automorphic forms and quantum field theory interact. Here it's really not going to be a precise statement. It's going to be more of an analogy and a whole series of analogies. And I'll try to convince you that it's a good way of thinking about what the Langlands Program is about. It's really going to be a topological quantum field theory.

**[00:01:28–00:01:59]** §1 开场：把 Langlands 纲领写成 TQFT 的纲领 · 引子

And maybe kind of as to, as a kind of evidence for this picture, what I'd like to do, it might get there in the last two lectures, maybe things will stretch out, I'll get there in the last lecture, but I want to give a, explain an application of this point of view to something in the Langlands Program called the Relative Langlands Program. And roughly I think of this as a framework for the relation

**[00:01:59–00:02:59]** §1 开场：把 Langlands 纲领写成 TQFT 的纲领 · 引子

Where this is a framework for many things, but in particular, the relations between periods of automorphic forms and special values of L-functions. And this application is part of a joint work with Yiannis Sakellaridis and Akshay Venkatesh. And that's kind of what I'd like to To get to it towards the end. But my goal is to not to rush there, but I'd like to kind of spend some time just on this kind of general point of view. So in terms of notes, I have this sort of, I've given a few lectures on this topic, and there's kind of different scaled versions of the notes, depending on how far you want to zoom in. If you look online, there's a one-hour version with notes. You can see a video on notes in this western hemisphere.

**[00:02:59–00:03:26]** §1 开场：把 Langlands 纲领写成 TQFT 的纲领 · 引子

Colloquium on geometry and physics online. So if you want, there's notes there. That gives a condensed version of notes for my talk. And then there's, that's a one-hour version. And then there's a one-semester version, which is there's some kind of lecture notes from a class I taught on this by Jackson Van Dyke, who's here, back there. And I think if you just Google his name, you find his web page and it's on there. So there's...

**[00:03:26–00:03:55]** §1 开场：把 Langlands 纲领写成 TQFT 的纲领 · 引子

This is kind of a whole semester, like a couple hundred pages version of notes. So the lectures I want to give are going to be somewhere in between. And of course, lectures should be dictated by the audience. So I don't want to just sort of throw on you some things. And there's various places that you can note. And there's also videos at both scales here. I'd like to be interrupted a lot and try to just explain to the people who are here the things that are interesting to the people here.

**[00:03:55–00:04:25]** §1 开场：把 Langlands 纲领写成 TQFT 的纲领 · 引子

But you can find more description. This paper is not out yet, but hopefully soon. Actually, if you look at Jackson's notes, the cover page illustration by one of my other students of me kind of as Odysseus between the monster of Scylla symbolizing number theory and the whirlpool of physics, of Charybdis symbolizing physics. And that's kind of the way I feel. I'm not completely at home either in the number theory or in the physics, but I like to try to

**[00:04:25–00:04:50]** §1 开场：把 Langlands 纲领写成 TQFT 的纲领 · 引子

Go in between very delicately. So the pictures I'm going to give, both of the physics and the number theory, are going to be somewhat impressionistic, and I hope you excuse a lot of simplifications and impressions. About the automorphic forms, Sol Friedberg's giving a series of lectures starting tomorrow, which will cover, will have some, I think, interesting resonances with various parts of the material that I'm talking here.

**[00:04:50–00:05:51]** §1 开场：把 Langlands 纲领写成 TQFT 的纲领 · 引子

If something sounds interesting, I think, anyway, hopefully these work well together. Okay, so that's the kind of agenda. And so let's get started. Let me start with a kind of fairly traditional picture of the theory of automorphic forms. Certainly an old idea to think about the theory of automorphic forms as a problem In quantum mechanics. And so what's the, it's going to be a very specific problem in quantum mechanics, and we'd like to spell out some of the features in this. So here's my quantum mechanics. We draw the picture from Miranda's talk this morning, maybe not as nicely. So here's my, I want to do quantum mechanics on here. So what is this thing? This, or maybe we can, you know, draw it, kind of fold it up. It's this, I don't know, something like this.


## §2 自守形式的量子力学版本：从 L² 函数到上同调

**[00:05:51–00:06:20]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

So what is this space? This is the space we're going to do quantum mechanics on. It's, let me call it X. And I'm going to have a notation for it later. I'll call it PSL(2,R) in parentheses. But this is just the familiar quotient. We're going to look at the upper half space, quotient out by, let's say, PSL(2,Z). So that's the usual home for the theory of modular forms.

**[00:06:20–00:06:48]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

And, or maybe just to spell it out a little more, I can think of the upper half space. I'm not sure really why I'm putting these P's there, but, you know, if you're, you can just ignore the P's and just put SL(2). Anyway, so you can think of the upper half space as PSL(2,R) modulo maximal compact rotation group modulo PSL(2,Z). So this is an example of an arithmetic

**[00:06:49–00:07:17]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

Locally symmetric space. Well, arithmetic locally, I guess, is here, and this is symmetric space. And what we're going to do in this classical theory of automorphic forms for SL(2), we can study quantum mechanics on this space. So what do I mean by studying quantum mechanics? We can study, well, I'm going to have, you know, there's kind of several different variants of this.

**[00:07:17–00:07:46]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

Most, uh, traditionally I'll just study L2 functions on X. So I think of X as my, as my kind of phase space. I'll study the Hilbert space of some kind of L2 functions on X acted on with a Hamiltonian, which is a hyperbolic Laplacian. So in other words, I'm going to start studying with functions on X and understand their spectral decomposition into eigenfunctions of the Laplacian and understand the kind of the, what, what appears inside of this space. So that's,

**[00:07:47–00:08:12]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

That's really a traditional quantum mechanics problem, maybe on a non-traditional space. There's variants of this setup. So this is what you might call ordinary quantum mechanics. You might do what's called supersymmetric quantum mechanics. By supersymmetric quantum mechanics, as in Witten's paper on Morse theory, I just mean essentially you're going to replace L2 functions by L2 differential forms.

**[00:08:13–00:08:44]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

So look at L2 differential forms on X. So I have not just functions, but I add forms of different degrees. Okay, it's maybe not so many degrees here. And with its de Rham differential, so think of that as part of the supersymmetry. The supersymmetry here is that means I'm adding more fields, and I'm also adding some new differentials, fermionic symmetries. And so I can study this space. And again, it has a version of the Laplace operator. It's acting on here. And so this is some kind of extension of this.

**[00:08:44–00:09:14]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

Or I could do what Witten then did in his Morse theory paper, is go to topological quantum mechanics. So it's kind of, if you like, a three-step process. I add these new fields, giving differential forms with a differential, and then I can decide to take the differential seriously. In other words, pass the cohomology. So I might study the cohomology of this modular curve, the cohomology of the de Rham complex of this modular curve, as my subject of study.

**[00:09:14–00:09:43]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

To make things a little more interesting, you might not just want complex coefficient cohomology, you might ask, you know, the analog of vector value of modular forms, you might ask some different coefficient systems to make the problem kind of rich enough. And it's well known, this Eichler-Shimura theory, that if you're interested in classical holomorphic modular forms, you can still capture them. Maybe they're not functions, but you can capture them here in cohomology with suitable coefficients. So the classical theory of modular forms

**[00:09:43–00:10:44]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

Can be captured in a suitable version of quantum mechanics on this space. So that's the kind of caricature I want to have of where I'm going to look for modular forms inside of a kind of a physics type setup. Now, there's various variants of this. If instead of looking at this quotient as a vector space with its action of the Laplace operator, Hamiltonian, you might instead do representation theory. So a slight variant of this, which you could also think of physically, would be to, an alternate take, would be to take L2 functions not on the upper half plane mod the modular group, but say just on PSL(2,R) on the group itself. So I'm not modding out by the circle on this side.

**[00:10:44–00:11:12]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

And the advantage of this picture is that now you don't just have the Laplace operator, you have an entire unitary representation of this group acting here. So rather than studying the special theory of the Laplacian, you can now study the representation theory of PSL(2,R) on this. And there's nice ways of going back and forth between these kind of problems. Physically, I might think of this as doing some kind of quantum mechanics with some symmetry, quantum mechanics coupled to some gauge fields.

**[00:11:12–00:12:05]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

But that'll come up later. For now, this is just another way of encoding the information in modulus theory. OK. Is that OK so far, just as a setup? Everyone with me? OK. Great. So now we can do the same thing for other Lie groups. I'm not going to spend a lot of time on the group theory, but you can replace. By Lie group, I'm going to mean like a Connected, maybe split, reductive group, basically the things that we have letters for, you know, GLN, and I don't know, SON, I don't know, E7. So take one of these guys, and for each of these, G, G is going to be one of these guys, and the important thing about these guys is that know how to make sense of putting the letter Z in front of them, and putting the letter R in front of them.

**[00:12:05–00:12:32]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

So it's not just a Lie group, it's not GLNR. I want to have GLNR and GLNZ, or S-O-N-N over R and Z and so on. So there's various versions of those groups. But anyway, given any such beast, you can attach to it an arithmetic locally symmetric space. So this will be the same kind of space, if you can think of a space with a nice metric, which is a quotient of a symmetric space by a lattice.

**[00:12:32–00:12:58]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

And, you know, I could just write down a formula. Maybe this is not the best formula, but one way to write such a space. I look at the real group. I have some real Lie group. I mod out by some maximal compact. That's analog of the circle group. And then I mod out by a lattice. So here the letters let me give you a lattice. I like the integral points of this. So that's an example of an arithmetic locally symmetric space. And I can repeat all that discussion.

**[00:13:00–00:13:36]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

So this is sort of the setup, one way to get the setup of the theory of automorphic forms. I'm going to think of, say, quantum mechanics, or maybe some topological quantum mechanics, on this arithmetic local symmetric space for group G, and try to understand this problem. Try to do my quantum mechanics, and I'm going to try to decompose the space and see what appears. Yes? You can, but this, I don't know that I...

**[00:13:36–00:14:06]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

This is already going to be an extremely complicated problem. So here, there's just this free system, but the space is, it's not a free system on Rn. It's a free system on a complicated singular space. So what to say? The Langlands Program is already stuck enough in this setup. So I'm not sure. There's probably a natural answer to your question, but I don't know it. Yeah, I mean, we could have coefficient systems that we would do. We could do the coefficients in some bundle, like this vector-valued version.

**[00:14:06–00:14:32]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

But I don't think I would like to put any interactions on this. I mean, if you'd like, all of the structure that I'm going to, a lot of the, well, a lot of the structure is going to come from this group symmetry. Okay, well, okay, let me try to spell out, what do I mean by a lot of the structure? You can think of this as, you know, as you said, as a free quantum mechanics problem, but it's an extremely special problem in quantum mechanics. It has a whole series of very special features.

**[00:14:33–00:14:54]** §2 自守形式的量子力学版本：从 L² 函数到上同调 · 构造

And let me spell out some of these special features, and then I'll try to convince you that we need a better paradigm than just saying this is some kind of quantum mechanics, maybe free quantum mechanics system, as you say. So there's a lot more structure. So this is a very special problem. What's so special about it? So I'm going to give you several different things that are special here.


## §3 算术变量：数域、Bun_G 与 level structure

**[00:14:54–00:15:23]** §3 算术变量：数域、Bun_G 与 level structure · 构造

And then I'm going to take all these ingredients later and kind of give them QFT interpretations. So what are these things? So first of all, there's kind of the choice of spacetime. Or really, it's going to be space. So what do I mean by this? There is the choice that's dependent on z. I can replace z by something else. So what do I mean by something else? Suppose that I have f is a number field.

**[00:15:25–00:15:53]** §3 算术变量：数域、Bun_G 与 level structure · 构造

Number field. So in other words, it's a finite. So f is a finite extension of the rational numbers. So I'll start with the finite extension of the rational numbers. And really, if you'd like, what I'm really interested in here is the ring of integers of. So I can just maybe set number ring. So number ring is going to be a generalization of the integers, while f is going to be a generalization of q. So given such an f, there's a variant of this entire setup.

**[00:15:53–00:16:24]** §3 算术变量：数域、Bun_G 与 level structure · 构造

So there was a variable, there was an obvious variable G, but there's a more hidden variable, namely this field F. So then I can define a locally symmetric space, let's call it G, F, and basically writing the same thing. So I take my real Lie group, okay, so to have the natural Lie group, I want to get, well, I need to somehow use F, so I take F and make it real. F has an action of Q, so this is going to be a bunch of copies of R and C.

**[00:16:24–00:16:55]** §3 算术变量：数域、Bun_G 与 level structure · 构造

So there's a field with some number of copies of the real numbers, some number of copies of the complex numbers. Again, I map out by maximal compact subgroup. And now I have a cool lattice, which is g of this ring of integers. So this is, again, here it's a symmetric space. And here it's some lattice. So I have a family of arithmetic. These are called arithmetic locally symmetric spaces. Now I've labeled not just by g, but by g and f. So there's lots of cool examples.

**[00:16:57–00:17:28]** §3 算术变量：数域、Bun_G 与 level structure · 构造

So maybe a, you know, famous class of examples is if f is an imaginary quadratic field, I join the square root of some positive number, then, and I do, I don't mess with the group, I take PSL(2), but now I do this f, then I get a, what's called Bianchi manifold, I get a hyperbolic, this is some hyperbolic three-manifold, or manifold. So maybe just to convince you that these things are not complex manifolds in general.

**[00:17:28–00:17:58]** §3 算术变量：数域、Bun_G 与 level structure · 构造

It was cool that I got a complex manifold before. That's not a general feature. So that's another thing I can vary. So this is one variable I can vary. I really come maybe for more from algebraic geometry. And there are kind of an example that makes me a little more comfortable than this is our function field. But maybe, I don't know how people here will feel about this, but I could take the field of rational functions on a curve where C is a smooth,

**[00:17:58–00:18:28]** §3 算术变量：数域、Bun_G 与 level structure · 构造

Projective curve, projective curve over a finite field. So that's another field that somehow looks in many ways like this. And so there's a version of this setup. In that case, what I might call the space for G, this is not traditional notation. This would be just the set of principal bundles for the group G on the curve C.

**[00:18:29–00:18:57]** §3 算术变量：数域、Bun_G 与 level structure · 构造

And it's a set of F_q-points. Okay, so this is kind of a geometric example. Maybe in physics we're not used to thinking about curves over finite fields, but we're certainly happy to think of a curve over a finite field as some version of an analog of a Riemann surface. And then we're doing something that's related to gauge theory. We're studying analog of holomorphic bundles on a Riemann surface. And the space of holomorphic bundles on a Riemann surface is, it turns out, exactly the analog of this.

**[00:18:57–00:19:24]** §3 算术变量：数域、Bun_G 与 level structure · 构造

So maybe I like the word Bun_G. It gives me some feeling that I'm doing some geometry, some space of bundles. Maybe I'm doing some gauge theory. So in some sense, you could have thought that these arithmetic locally symmetric spaces are trying to be something like a space of bundles of some kind on some kind of mysterious curve. These words make no sense at all. But in some sense, these arithmetic locally symmetric spaces are trying to be some analog of a moduli space of bundles.

**[00:19:25–00:19:51]** §3 算术变量：数域、Bun_G 与 level structure · 构造

Okay, so this is going to be important in the physics interpretation later. We're going to try to relate this to something about gauge theory. This is somehow an indication that there's something that has to do with gauge theory. Okay, so this is a variable that's behind this picture that you can vary. You can vary this choice of field. So far so good? Okay.

**[00:19:51–00:20:18]** §3 算术变量：数域、Bun_G 与 level structure · 构造

Another variable that's maybe more common to do first, you might have complained that, you know, if I'm studying modular forms for the whole module group PSL(2,Z), that's not that rich a theory, I want to look at a, this already appeared in the talks today, I want to look at some congruence subgroup instead. So another kind of choice, and this will appear also in the physics naturally, will be the, I want to do a choice, I get the choice of ramification data, choice of a level structure.

**[00:20:19–00:20:49]** §3 算术变量：数域、Bun_G 与 level structure · 构造

So here, this is going to appear as ramification. Now, what is choice of level structure? I think of, I have a, let me just, I'm back in PSL(2) and the integers. We'll forget about these generalizations. I can think of a positive integer, or really I can just think of this as a product of a bunch of primes. So I have a bunch of primes, and at each prime I can do,

**[00:20:49–00:21:45]** §3 算术变量：数域、Bun_G 与 level structure · 构造

I can put a congruence condition. I can replace PSL by some congruence subgroup. So I look at a subgroup that's defined by looking at matrices that satisfy some particular conditions on their reduction mod N. So for example, we have this famous Gamma_0(N). I can look at all matrices that look like Upper triangular matrices mod N. That's a kind of condition. So I replace my lattice PSL by one of these congruence subgroups. That's another natural variable. And I want you not to think about that as a separate problem, but I think it's important in the theory of modular forms to think about this for a fixed group and a fixed field, the collection of all these different problems with different levels are really, it's really something you should consider altogether.

**[00:21:45–00:22:16]** §3 算术变量：数域、Bun_G 与 level structure · 构造

So it's a natural input. It's a natural variable on which this problem depends. So if you'd like, and this will come in the physics interpretation, I can think of it as some kind of operator, some kind of a disorder operator, defect, that I'm inserting at some primes and I'm changing my problem. I'm creating some kind of singularities at this clarification at the primes dividing N. So think of it more dynamically. There's an operator that's getting you from there to here. So that's another variable that appears.


## §4 量子可积性、Hecke 算子与 Satake 同构

**[00:22:16–00:22:47]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

Now, the most important thing that's really special about this quantum mechanics problem. Okay, pause mid-sentence questions so far. Continue the sentence. The most important thing, this is not an ordinary quantum mechanics problem. It's really something that you might call some version of a quantum integrable system. Now, you have to be a little careful how exactly you use this word and find this word, but...

**[00:22:47–00:23:17]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

But in some sense, this problem is not an ordinary quantum mechanics problem, it's a quantum integrable system. So what is it, what I mean by a quantum integrable system, so when you first look at the problem, you look at the degeneracies, you look at the eigenspaces of the Laplacian, let's say, look at the eigenstates, and you find that they're very degenerate. Eigenspaces of Laplacian are big, but there is a lot of symmetry that helps you resolve these degeneracies. What that means is this, there's a large commutative algebra

**[00:23:19–00:23:45]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

Large, including the Laplace operator, so your Laplacian is part of a big commuting algebra of operators that are acting on my fixed, say, Hilbert space, you know, say my L2, or there's a version in all these different setups. So the vector spaces I was studying before, they come with the action of a big commuting algebra of operators.

**[00:23:45–00:24:16]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

And so what I should be doing is not just trying to find eigen functions of Laplacian, I should be trying to simultaneously diagonalize all of these operators. And there we roughly have something like a multiplicity one. So that's the kind of idea that this is not a single operator, but there's a whole bunch of operators commuting with Laplacian that help you kind of in some sense solve the system. That's what I mean by a quantum integrable system. These are the Hecke operators. So maybe I won't write down the precise definition of the Hecke operators.

**[00:24:16–00:24:46]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

But let's say in my case of, in my PSL case, then I get an operator t sub p for every prime p, or maybe every prime that doesn't divide my ramification condition. So I get a bunch of operators. So if you like, at each prime, I get one operator. Or maybe once you have an operator, you might as well make a family of them. You can look at polynomials in this operator. We have a collection of operators.

**[00:24:46–00:25:37]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

For every prime. And this Hecke operator is some kind of analog of, if you'd like, of something like a graph Laplace operation. A graph Laplacian. You can take your function on an elliptic curve and you can kind of average it over p-isogenies. You can average it over kind of nearest neighbors in some natural graph relation. So there's a natural Operation that you could do that's something very special to these axes. These arithmetic locally symmetric spaces have a whole bunch of natural correspondences acting them, natural relations I can ask between points that give me a bunch of operators that kind of magically commute and also commute with the Laplacian. So this gives me a huge amount of structure. And this is kind of the most important structure, I want to say, from the point of view of the Langlands Program. That's something that's really special in these

**[00:25:37–00:26:04]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

In this family of quantum mechanics problems is it has this huge family of commuting operators. Now, in order to know what to do, well, what you do, someone gives you a bunch of commuting operators, you know what to do. You should try to simultaneously diagonalize them. So we should try to figure out what the joint spectrum of these operators is. What kind of eigenvalues appear for all of them. And in order to do that, I might really need

**[00:26:05–00:26:35]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

To give some kind of a name for this algebra of operators, in order to kind of try to get some inspiration of where these come from, let me just add one more side comment about the Hecke operators. One way to think about them, if you like, is I can think of taking my original problem, I can introduce ramification at a prime p, and then take it away. That sounds like a harmless operation. I get back to the space I wanted, but the fact that I can do this operation, I end up seeing more symmetries of it.

**[00:26:35–00:27:07]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

That's a natural way of understanding where the symmetries come from. They come from the relation between the ramified and unramified problems. So if you like, it's going to kind of shadow of having ramification. Okay, so there's something called the Satake isomorphism. And so the Satake isomorphism lets me name these Hecke algebra. It gives me a name to what the structure is. So for a general G as before, the Hecke operators,

**[00:27:07–00:27:42]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

The Hecke operators at a fixed prime correspond with representations of a complex Lie group, which is called the Langlands dual group, dual group ^L G. So it's a little hard to see in the case of PSL(2). Maybe that's why I insisted on PSL(2) rather than SL(2). In the case of PSL(2), the Langlands dual of PSL(2) is SL(2).

**[00:27:42–00:28:14]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

And representations of SL(2) are determined by the fundamental representation. So this is polynomials in the two-dimensional representations of SL(2). This is secretly the representation ring of the group SL(2,C). So that's what this polynomial is. But in general, we get representations of a complex group. If you're like, what is the representation ring of a group? I can think of it as functions on conjugacy classes. They're invariant functions on the group.

**[00:28:14–00:28:45]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

Which I can also think of as functions on the maximal torus of the dual group. So this is one description of this space. So if you like, it's really, more concretely, if you like, it's functions on eigenvalues. Semi-simple conjugacy classes, in other words, collection of eigenvalues, collections of eigenvalues in this Langlands dual group.

**[00:28:46–00:29:16]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

So I'm not going to tell you much about the Langlands dual group, except maybe if you started with GLN, you go to GLN. As I said, SLN and PGLN are dual. But it's a weird operation in that, for example, it switches the type of your group. And so it's not something very simple in some sense. But combinatorially, it is something simple.

**[00:29:16–00:29:49]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

It just means you take your Cartan and dualize it. You have the dual Cartan and the same Weyl group as your group. Okay, so this is just a name and what's going to happen is all of a sudden we see that, what is this trying to say? This is saying that joint, possible joint eigenvalues of these Hecke operators, why am I telling you all this information?

**[00:29:49–00:30:33]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

I have this commutative ring of Hecke operators. I've described it as a ring of functions on a space. So if I want to give you a joint eigenvalue, If I want to send them to the complex numbers, that's the same as the point of this space. I have a function on a space, I want to send them all to a complex number, well, you just evaluate somewhere. So these joint eigenvalues correspond to semi-simple conjugacy classes in this dual group. So now I have a label for what, I have a big family of commuting operators, and I know how to call their eigenvalues. If you like, you can call them the Satake parameters or Langlands parameters for them.

**[00:30:33–00:31:06]** §4 量子可积性、Hecke 算子与 Satake 同构 · 定理

This is a way of saying the eigenvalue. And so this is kind of the key identification behind the Langlands program in some sense. What is the Langlands program trying to say? This is now one of the many, many caricatures that's going to appear here. But what the Langlands program is trying to do, now this picture has now been maybe overused, but I still like it. There's the Dark Side of the Moon cover picture.


## §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G

**[00:31:06–00:31:37]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

A picture of a prism. And I want to think of this as the picture for the Langlands program. So the Langlands program is some kind of a prism which is doing a spectral decomposition for automorphic forms. So my light here is my automorphic forms. And I apply to them this theory of Hecke operators. And I simultaneously diagonalize them. And it breaks up into colors. And these colors that I get, that's, in other words, the spectral decomposition of this light, are given by

**[00:31:37–00:32:09]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

Galois representations. So this is the kind of caricature of the Langlands program. So what is this? What am I trying to convey by this? That the joint spectrum, the joint eigenvalues of the Hecke operators, Hecke operators on my automorphic forms, and now here I should put some key adjectives. And so this is some of the technical things that I'm sweeping under the rug. I'm not going to be looking at all automorphic forms.

**[00:32:09–00:32:42]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

When you study all automorphic forms, you get all kinds of cool stuff here. That's not going to play my role. But notice that I put this topological quantum mechanics. I can study which things appear in this cohomology with various coefficients here. So these are called cohomological automorphic forms. Or there's a slight extension of them called algebraic automorphic forms. So if you look at algebraic or in some sense, cohomological automorphic forms,

**[00:32:42–00:33:14]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

Cohomological are the ones that appear in cohomology, algebraic is a slightly bigger family. When you study this part of the theory of automorphic forms, it breaks up beautifully, and the answer is given by Galois representation. You look at the Galois group of your number field, and you look at representations of it into this complex group. Experts in the audience will know I'm also going to be very sloppy about coefficients, about looking at complex versus ℓ-adic, and I'm not going to try to be careful about those kind of issues.

**[00:33:15–00:33:34]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

Yeah, well, all right, I'm not going to try to distinguish, you know, if I'm talking about Galois group versus Weil group versus Weil–Deligne group, and so, you know, so there, and which kind of coefficients, but so, so let me just call these, these, these Galois representations, and...

**[00:33:34–00:34:03]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

And in Sol's talk, a more precise, more correct statement will be, no. Okay, so this is the rough idea that there's, you're kind of decomposing automorphic forms and the colors you see are labeled by something arithmetic of a completely different nature. They're representations of this Galois group. So for example, if you fix a finite dimensional representation of complex Klee groups and n-dimensional representation, these are n-dimensional representations of your Galois group.

**[00:34:03–00:34:33]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

So those are the kind of nuggets of truth and beauty that control the theory of automorphic forms. So in other words, what it's saying is that this random collection of numbers, these eigenvalues of Hecke operators, all somehow magically coherent to this global beautiful object of representation of the Galois group. The way they appear is as the eigenvalues of Frobenius. So you have this and you have the Frobenius conjugacy class at P. This is going to give my semi-simple conjugacy class.

**[00:34:33–00:35:05]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

Okay, so that's on some detail that, not detail, that's the mechanism. But let's just try to look at this from a distance. This is trying to relate my cohomology of these arithmetic locally symmetric spaces to some spaces of Galois representations. Okay, so let's...

**[00:35:05–00:35:42]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

Let me try to kind of paraphrase that a little more. Any questions so far? The rough flavor of this correspondence? Yes? Right, so I'm going to be looking at some, so they're going to have to do with what's happening at the real place, so not a archimedean place that I'm not kind of being very careful about. So I have to treat our archimedean place a little separately, but yeah.

**[00:35:44–00:36:15]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

Okay, so, but really, I mean, maybe I'd like to think, I'm not going to pay very close attention to that. I'm going to think of all this collection of automorphic forms that happen to appear in some cohomology group, and I'm going to label them in terms of Galois representations. Now, maybe a way to phrase this, now, you might say I've gone, I seem to have gone very far from some of my quantum mechanics analogy, so let me kind of paraphrase the Galois side in a way that sounds a little more quantum mechanics-y.

**[00:36:16–00:36:48]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

And so roughly what I'd like to say, so what am I doing is I'm saying that automorphic forms, and again, the automorphic forms from now on will always mean these algebraic ones. I'm not going to ever talk about anything else. So roughly speaking, this vector space is of automorphic forms. So for example, the cohomology of my local symmetric space, the vector space built out of these, what I'm doing is roughly identifying it

**[00:36:48–00:37:19]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

With holomorphic functions, or algebraic functions, of Galois representations. So what I'm trying to get at is some kind of picture. Roughly, I'm saying some kind of Dirac cohomology of my space G is getting related to, if you'd like, something that you might call like a Dolbeault cohomology, or if you'd like a 0q0 star cohomology.

**[00:37:19–00:37:51]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

Of some space, and let me call it, just give it notation, let me call Loc_G, this is going to be my space of Galois representations. So loc is standing in for local system. This is also called the space of Langlands parameters. So I want here to get an isomorphism of vector spaces, rather than just a collection of basis elements matching. And so here I'm going to think about this as

**[00:37:51–00:38:18]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

If you like some kind of de Rham quantum mechanics and some kind of Dolbeault quantum mechanics, this is kind of an A-type supersymmetric quantum mechanics, and this is kind of a B-type supersymmetric quantum mechanics, are getting identified. And just the use of the letters A and B is somehow vaguely supposed to recall mirror symmetry. Okay, so that's not a, this is very, very, I don't know, maybe gone beyond the realm of being useful as a way of trying to encode things.

**[00:38:18–00:38:47]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

But where do I want to go with this? I want to say that thinking about theory of automorphic forms as just the quantum mechanics on this space is missing kind of much of the story. What I'd like to propose is a richer paradigm for the theory of automorphic forms. I'd like to think about all of the structures that we've seen as encoded in physics, but I'm going to have to leave the world of quantum mechanics and I'm going to have to go into a world of higher dimensional quantum field theory.

**[00:38:47–00:39:18]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

And so the kind of idea is I'm going to replace the theory of automorphic forms. I'm going to think about this as having to do with something I'll call A sub G, which will be some version of, I'll try to explain what I mean by these words roughly, three plus one dimensional topological quantum field theory, arithmetic topological quantum field theory, whatever that means. The theory of Galois representations will be some,

**[00:39:18–00:39:38]** §5 Langlands 棱镜：Galois 表示、Loc_G 与 A_G/B_G · 定理

Similar such beast. And the Langlands program will be a duality in the physics sense, an equivalence of two different field theories. So I want to try to explain that all the structure we saw up until now, and a lot more, can be encoded in this paradigm. Yes?


## §6 Kapustin–Witten 与电磁对偶：这条路线与几何 Langlands 的关系

**[00:39:38–00:40:08]** §6 Kapustin–Witten 与电磁对偶：这条路线与几何 Langlands 的关系 · 引子

So this is then completely different from the Kapustin-Witten approach, which also has very similar types of duality using mirror symmetry? That's a great question. In fact, I want to claim it's the same. This is the topic I'd like to explain. Kapustin-Witten famously beautifully explained in 2008 how to think of the Geometric Langlands Program, which is a story about Riemann surfaces with no number theory.

**[00:40:08–00:40:31]** §6 Kapustin–Witten 与电磁对偶：这条路线与几何 Langlands 的关系 · 引子

They explain how the structures in the Geometric Langlands Program fit in very beautifully in studying four-dimensional gauge theory. What I'd like to do is basically I'm going to take the point of view that there's the same exact four-dimensional grade theory, but I'm going to be feeding into it new inputs. Instead of feeding into it two-manifolds, three-manifolds, four-manifolds, I'm going to be feeding it into new beasts like number fields.

**[00:40:31–00:41:03]** §6 Kapustin–Witten 与电磁对偶：这条路线与几何 Langlands 的关系 · 引子

Why that's a reasonable thing to do, I'll try to convince you a little bit. But the idea is that this is really the Kapustin-Witten picture, extended from honest manifolds to mythical arithmetic beasts. Do I have a rigorous mathematical definition of this? No. The idea is going to be, I'm going to use the Kapustin-Witten picture for Geometric Langlands as a paradigm for the entire Langlands Program. So if you like this distinction people make between Geometric Langlands and Arithmetic Langlands, I think it sort of should be crossed out. It's a single subject, evaluated in different regimes.

**[00:41:03–00:41:31]** §6 Kapustin–Witten 与电磁对偶：这条路线与几何 Langlands 的关系 · 引子

That's the message. Okay, thank you. Okay. And this duality, as Kapustin-Witten explained, this is a version of electric-magnetic duality for four-dimensional gauge theories. So that's the title of my talk. Maybe this is the wrong picture for electric-magnetic duality. This is just a prism. But we're going to have two sides. This is kind of going to have magnetic phenomena. This is going to have electric phenomena.

**[00:41:32–00:41:52]** §6 Kapustin–Witten 与电磁对偶：这条路线与几何 Langlands 的关系 · 引子

We've kind of broken the symmetry in some sense. So this side will only have magnetic type questions that you can ask. This side will only have electric type questions. But we kind of use that as a kind of a structure for how we're going to think about this language correspondence. Yes?

**[00:41:56–00:42:26]** §6 Kapustin–Witten 与电磁对偶：这条路线与几何 Langlands 的关系 · 引子

Well, there definitely is a connection with, well, let's put it, you know, a precise statement is if I'm studying, there's an, I'll try to say a little bit what I mean by these A sub G and B sub G in the classical, classical is the wrong word, say in the Kapustin-Witten setting. And they're studying a super, super max, I mean, super Yang-Mills theory. If my group G is U(1), it'll be a supersymmetric extension of Maxwell theory. So the electric-magnetic duality, the kind of, if you like, symmetry of

**[00:42:26–00:42:54]** §6 Kapustin–Witten 与电磁对偶：这条路线与几何 Langlands 的关系 · 引子

Classical Maxwell theory and also quantum Maxwell theory is going to be on this board. What I'm, but except that I'm going to, rather than studying electricity and magnetism on ordinary space-time, we're going to kind of imagine that we can study electricity and magnetism on like the spectrum of the integers. And so that, and that should be class field theory. That's this interpretation. So class field theory becomes the theory of electric magnetic duality over the, over a number field.

**[00:42:55–00:43:35]** §6 Kapustin–Witten 与电磁对偶：这条路线与几何 Langlands 的关系 · 引子

And the Langlands Program becomes a theory of non-abelian S-duality, again, in the setting of a number field. So again, it's a caricature. I'm not claiming, again, that I can define a gauge theory, supersymmetric gauge theory, on arithmetic manifold. But it's going to be a way of thinking, which I'm trying to convince you is a useful way of thinking. OK, other questions? OK, so what I'd like to do next is figure out,

**[00:43:35–00:44:08]** §6 Kapustin–Witten 与电磁对偶：这条路线与几何 Langlands 的关系 · 引子

530? 520? Oh, oh, okay. That was optimistic. Yeah, no, no, I don't want to get in the way of wine. So I go to five. That might help. Yeah. Okay, so I'll go to five. Okay, so let's do a change of gear. And I want to give you a rough, well, you probably can tell by now that everything's going to be rough. Rough sketch.


## §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT

**[00:44:08–00:44:38]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

What do I mean by a topological quantum field theory? What is the structure of the topological quantum field theory that I'm going to use, that I'm going to try to get inspired by? So this is a version of the kind of a Atiyah–Segal formalism for quantum field theory. So the quantum field theory, I'm not going to give the full definition of the structure. This is something that has a very well-defined mathematical theory.

**[00:44:38–00:45:10]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

So it's a representation, a topological quantum field theory Z is going to be a representation of a bordism category. Of a bordism category, and maybe there's some words like higher that we'll skip. I'm going to study manifolds made out of manifolds of dimension at most N.

**[00:45:11–00:45:33]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

So what do I mean by representation? I just mean we're going to attach invariants to manifolds and we're going to have structure coming from bordisms, morphisms coming from bordisms. So the first ingredient you might get out of this is that if given N-manifolds, so let's have a compact N-manifold.

**[00:45:33–00:46:05]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

I might attach to a compact manifold a complex number. That'll be the partition function. So I think of the partition function of a topological field theory and dimensions as attaching numbers to manifolds in a way that's multiplicative. This joint union goes to product. So that's the first piece of data. In fact, this piece of data will not appear again in my talks. These, well, until the end.

**[00:46:05–00:46:35]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

These partition functions are very notoriously hard to define mathematically. Algebraically, these essentially will never be defined in algebraic formalism I use. These will require some kind of analysis to define in the cases where they exist. In some cases, they just won't exist. So all the structure that I'm going to talk about will be really the structure that lives in lower dimensions. This is extremely interesting, but this is going to be hard and not part of algebra. So what can I do? Well, if I could look at N-1 manifolds,

**[00:46:36–00:47:05]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

So here I had manifold M and I had a number Z of M. That was a complex number. Given an N-1 manifold, again under disjoint union, we're going to attach them now a vector space under tensor product. So there's going to be, if you'd like, this is some version of the Hilbert space, but we're doing topological field theory, so we're not really going to have Hilbert spaces, just vector spaces.

**[00:47:05–00:48:07]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

Complex vector spaces. And the disjoint union will go to the tensor product. So I think of this as the quantizing the theory for fixed time. It's a Hilbert space of states for fixed time. Now, how do these two pieces of data interact? One way to put them together is that if I give you, if m is n minus, If M is an N-manifold, and here I have an N-1 manifold with boundary, these two pieces should track the partition function on a manifold with boundary, rather than being a number, it's going to be a vector in the vector space that I attach to its boundary. So it's kind of a relative version of the partition function. So if I have a manifold with boundary, I don't get a number out of it, I get some kind of functional, if you'd like, on boundary fields, which is an element of the vector space attached to the boundary.

**[00:48:07–00:49:07]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

Now I'm not being very careful about orientations. If I'm doing an oriented field theory, maybe the better way to phrase this structure is just to say functoriality for bordisms. So what does that mean? That means that rather than draw that picture, I could draw the picture of an N-manifold M Which is a bordism between kind of ingoing and outgoing parts of the boundary. Then I can think of the partition function of M is now in general going to be a map from the vector space attached to the incoming part of the boundary to the map to the vector space attached to the outgoing boundary. And these should compose under bordisms. So it's really a functor out of a bordism category.

**[00:49:08–00:49:39]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

And I guess you're not allowed to talk about TFT without drawing a pair of pants, so here's a pair of pants. So here, this kind of defines a multiplication. You can think of this as defining multiplication of the vector space attached to this circle. OK, so in particular, now physically, what is this about? This is expressing locality of the partition function. It's saying that I can calculate the partition function by cutting my space into pieces. So in other words, if I want to evaluate the partition function

**[00:49:39–00:50:09]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

Of a manifold M, I can cut it up along some N here into two pieces, M1 and M2, and then I can evaluate the partition function of M as a kind of a pairing between two vectors, or a vector and a covector. Again, I'm not being careful about orientations. I can think about a pairing that's happening inside of the vector space attached to this common boundary.

**[00:50:09–00:50:33]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

So it's a way of cutting up these numbers, kind of a relative version of these numbers. I have two vectors here. I take an inner product of those vectors, and I get the number associated with the manifold. So that's a strong version of locality. If you think about these axioms a little bit, you get various formulas. So for example, if you take a manifold and cross it with a circle,

**[00:50:34–00:51:07]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

Think about cutting up N across a circle, then you'll find that this number is actually the dimension of the vector space associated to N. So in particular, if my field theory really gives me numbers on top-dimensional manifolds, then the vector spaces I get all have to be finite-dimensional. Unfortunately, in essentially all the examples of interest in four dimensions, you don't get finite-dimensional vector spaces of states. Like in gauge theory, essentially this never happens, so you're not really going to get numbers in this kind of, into, attached to top-dimensional manifolds satisfying this formalism.

**[00:51:08–00:51:43]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

OK, but that's the rough Atiyah–Segal picture. Everyone's OK with that? So where does it get richer? This still doesn't feel like enough to capture all the story I was telling you before. So where am I going to get more structure out of this? And there's kind of two related ways of extending this, to extend this TFT formalism to get more structure.

**[00:51:43–00:52:15]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

There are two ways, one that I guess the algebraists like more and one that I think the physicists should probably like more. So the more algebraic way is what goes by the name of extended topological field theory. And the extension here means I'm going to look at lower dimensional manifolds. I'm going to keep the same picture here, the same cut and paste idea, but if you'd like, change all my M's to N's. I don't know, change my letters.

**[00:52:15–00:52:45]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

So what do I mean by changing my letters? So suppose that we have an N-1 manifold. You might want a locality rule that lets you figure out the Hilbert space on an N-1 manifold for more local pieces. So a quantum field theory should be sort of fully local. It should be able to cut down to arbitrary small chunks of spacetime. And that means I should have a rule to figure this vector space associated with this whole manifold by two contributions associated with the two parts.

**[00:52:45–00:53:14]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

Evaluated in something that I attach to an N-2 manifold. So the same kind of formula. So I need Z of PN-2, something that can spit out vector spaces from two things. That's what a category is. A category is a machine that gives you, you know, given a bunch of labels, it spits out vector space, namely the Hom spaces. So what you're really doing in extended TFT, this is an idea due to...

**[00:53:14–00:53:46]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

Many people, including Ruth Lawrence and Dan Freed, Baez and Dolan and others, is that you can formalize this as a saying that I should go from N-2 manifolds, I should keep going. I can take N-2 manifolds and attach to them, now before I had Hilbert spaces, now I should attach to them categories, maybe with some kind of multiplicativity rule. So I keep going, and this is a way of expressing the cut and paste of the theory.

**[00:53:46–00:54:17]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

So, for example, if I have an N-1 manifold with boundary, rather than getting a vector space for it, I should get an object in the category attached to the boundary. This is now a category, this is now an object. So that's the relative version of the vector space. And you can imagine going, you know, keep going, maybe you, I don't know if you want to or not, but you can imagine this formalism. This is what goes by the name of extended TFT.

**[00:54:17–00:54:47]** §7 TQFT 的形式：Atiyah–Segal、bordism 函子与扩张 TQFT · 定义

This, I think, doesn't tend to be the natural thing, the way physicists think about this. You can phrase this in a physics language. These are like, this category is the category of boundary conditions and the dimensional reduction of your n-dimensional theory on your n-2 manifold. But let me not try to convince people that this is a physically meaningful notion, but let me rather give you one other thing that is extremely natural from physics, and I'll end with that. Another very closely related structure


## §8 缺陷、局部算子的对易性与问答

**[00:54:47–00:55:19]** §8 缺陷、局部算子的对易性与问答 · 正文

Now, one thing that is extremely important in physics is the study of defects. So in some, I think I heard a talk of Seiberg, where he tried to say that the main thing you do with the quantum field theory in some sense is the collection of, he says he doesn't know what a quantum field theory is, but to the extent he does, the study of defects of various dimensions is kind of a lot of what gives the field theory its structure. And so we're going to take this quantum field theory, Z, an n-dimensional quantum field theory,

**[00:55:19–00:55:48]** §8 缺陷、局部算子的对易性与问答 · 正文

And we're going to allow, if you like, I'd say it has, or we're going to allow it to have, various extended objects, as also has appeared today. Extended objects living in, there are kind of various beasts that live on this quantum field theory of different dimensions. So you can think about this as taking a field theory and allowing special stuff to happen at special places. These are going to be my defects. So I'm going to think of, you know, really a material and there's some kind of,

**[00:55:48–00:56:18]** §8 缺陷、局部算子的对易性与问答 · 正文

Physical defects, something weird and different and interesting that happens at some locus. So mathematically that means that I'm going to study my quantum field theory, I'm going to study my manifolds, but I'm going to extend the picture. You can still formalize it in the same axiomatic language, but instead of attaching an invariant just to a manifold M, I can attach, I just found green chalk, which is probably a bad idea, but...

**[00:56:18–00:56:47]** §8 缺陷、局部算子的对易性与问答 · 正文

Suppose I have, and I also don't know how to draw a knot, which is one of those terrible things that you know I'm not a topologist, but anyway, you can attach a picture, an invariant, not just to a manifold, but to a manifold together with an embedded manifold of some lower dimension. So this is an example of a line defect. So green is here, my green is going to be the name of a line defect.

**[00:56:47–00:57:17]** §8 缺陷、局部算子的对易性与问答 · 正文

It's a label of something that can happen on a one-manifold in M. So I can take this formalism and extend it from just plain old manifolds to manifolds equipped with an embedded submanifold marked by the letter green. I guess it's not a letter. The color green. And that defines a defect. So a function like this together with, for manifolds with an embedded one-manifold, that's the data of a defect. And you can have a defect of every single dimension. So the most important in physics are

**[00:57:17–00:57:49]** §8 缺陷、局部算子的对易性与问答 · 正文

Local operators. So for example, I could study a manifold M, and I could study a local operator, which is some defect that happens at a point. It's a zero-dimensional defect. I could study a manifold with a distinguished point and ask, what measurements are you allowed to do in your quantum field theory at a point of spacetime? So those are local operators. Or if your manifold was closed, you could think of this as an expectation value of a local operator. Rather than getting a number for just plain M,

**[00:57:49–00:58:21]** §8 缺陷、局部算子的对易性与问答 · 正文

I get a number for M together with green at a particular point. That's expectation value of this operator. So that's going to be an extension of a structure on the field theory. And let me just draw one picture just to explain one. So one of the nice things about these defects is that they define algebras and they tend to define commutative algebras. So let me just draw, let's just draw, for example, the case of local operators.

**[00:58:21–00:58:49]** §8 缺陷、局部算子的对易性与问答 · 正文

If I have, here's my N-1 manifold, and I'm drawing N cross time interval. And suppose someone gave you, I need more colors, someone gave you a bunch of local operators. I have one called green and one called yellow. And I want you to apply those operators. So here I have the Hilbert space. So before drawing anything, I have the map from Z of N to Z of N, which is the identity map.

**[00:58:49–00:59:20]** §8 缺陷、局部算子的对易性与问答 · 正文

The cylinder just gives identity. There's no time evolution in topological quantum field theory. Okay, so that's identity. But now, suppose I give you a green at some particular point x. That's a new map. There's a map given by the operator green. That's what the field theory spits out. On the other hand, someone else could give you the map of the operator yellow. So I put green at this point, yellow at this point, and this gives me what you might call the composition of the operator green and yellow.

**[00:59:22–00:59:51]** §8 缺陷、局部算子的对易性与问答 · 正文

But what's cool is that as long as this picture is more than one-dimensional, because everything is topological, I can continuously vary these operators and just move them around each other. So I didn't really ever say exactly what I meant by topological. Topological will mean that everything I calculate will be locally constant as I vary over configuration spaces. As I move around the configuration space of these two points,

**[00:59:51–01:00:32]** §8 缺陷、局部算子的对易性与问答 · 正文

The number I get, or the operator I get, will vary in a locally constant way. Because I can just rotate these operators around each other, green times yellow is going to be equal Equal to yellow times green. So that's the magic of field theory. In quantum field theory, you have lots of defect operators, but once you have enough room from them to move around each other, they give you commuting operators. And so that's going to be, if you'd like, where the commutativity of Hecke operators comes from at some level. So my time is up. What I'd like to do next time, I'd like to try to, and probably the next two times, try to go through a particular idea of a field theory, these A and B theories, try to tell you roughly what they are.

**[01:00:32–01:01:13]** §8 缺陷、局部算子的对易性与问答 · 正文

What I'd like to go through the rest of the week, in fact, go through operators of dimensions 0, 1, 2, and 3, and explain how they correspond to known phenomena and less known phenomena in the Langlands Program. Thank you. Thanks a lot, David. Do we have any questions? Maybe I have a short question. So, okay, so we have this connection to Kapustin-Witten and so on, but there is this other, like in 2D CFT, Frenkel has a picture of geometric Langlands. Is that somehow...

**[01:01:13–01:01:56]** §8 缺陷、局部算子的对易性与问答 · 正文

Part of this, or is that a completely different story? No, it's related. I mean, it's somehow they, that, those aspects, I mean, somehow, what to say, physically, you, the story that appears in the work of Feigin–Frenkel and Beilinson–Drinfeld and so on, About critical level, it fits a little more naturally, not in 4D super Yang-Mills, but in the 6D superconformal, this (2,0) superconformal field theory, which is closely related. It fits a little more naturally there. You can express the things that they're doing inside of the Kapustin-Witten picture, but the Kapustin-Witten picture doesn't kind of pick them out. It doesn't tell you this is a cool thing to do. The 6D theory...

**[01:01:56–01:02:27]** §8 缺陷、局部算子的对易性与问答 · 正文

That's content of things like the AGT conjecture. The structure of the 6D theory does tell you, you should study W-algebra, you should study the critical level. All this cool stuff will interact. So it can be fit in there in the sense that this is a language where you can express all the structure of the geometric correspondence. But why those things are good things to do don't pop up naturally in 4D, they pop up naturally in 6D. Thanks. Any other questions, physical or virtual?

**[01:02:28–01:02:46]** §8 缺陷、局部算子的对易性与问答 · 正文

Okay, then let's thank the speaker again. And that was the last talk for today. And somewhere in the building, there should be wine, maybe outside here or upstairs. We just have to find it.
