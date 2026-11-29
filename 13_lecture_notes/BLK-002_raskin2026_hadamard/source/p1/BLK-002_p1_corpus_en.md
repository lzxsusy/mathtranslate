# Sam Raskin, 2025-07-11, 射影曲线上的几何 Langlands（第 5 讲）— 英文转写

时长 84:08（5048 s）。英文为 faster-whisper large-v3 转写 + `asr/asr_fixes.tsv` 纠错后的结果，
口语未做书面化改写；黑板上写出的公式在文中按纯文本记号出现（`Bun_G`、`coeff_D`、`Rep(G∨)_Ran`…）。
逐块元数据（页码、节、锚点、资料卡）见 `alignment.jsonl`。


## 1.1

**[00:00:00–00:01:36]** p3 · §1.1 · `sec:1.1` · 引子

Thank you so much for the invitation it's a big subject and it's not possible to say everything and so I guess the overall thing is I would kind of like to go from I would like to describe generally what's been happening in the area over the last five-ish years and I also would like to kind of get to more recent topics of interest and but I don't have a I would say I'm not super committed to any agenda. There's different possible choices to make about which way to go. And so getting feedback from people is great. If you want to ask questions, questions are wonderful. And if there are things people want to hear, then tell me after the lecture and I'll try to do them this week. Well, these weeks. Okay, so I guess today I want to start with a kind of general,

**[00:01:36–00:02:41]** p3 · §1.1 · `sec:1.1` · 引子

So the setup is the following. So, yeah, and I guess also, you know, people... If I say things, and again, questions are great, so if I say things that don't make sense, just ask. So the setup is X, a smooth projective curve over some kind of field K, and G, a reductive group. So let's say for me, reductive always means split and connected.

**[00:02:41–00:03:52]** p3 · §1.1 · `ex:dr` · 例

and then I'm going to take G∨ to be the Langlands dual group I guess I'll say more about this in just a second and the other thing I fix is a theory of sheaves so I can write sheaves on let's say sheaves for for varieties and schemes and stacks over this field K. And these are always going to take values with coefficients in some kind of field that I'm always going to call E, and this is going to be a field of characteristic zero. So just to have examples in mind for what I mean by sheaves, so concretely, so the

**[00:03:52–00:04:50]** p3 · §1.1 · `ex:betti` · 例

So there's the sort of de Rham setting. So here, my K is a field of characteristic zero. My E is equal to K. And by sheaves on some space Y, I mean the category of D modules on Y. So essentially, in the case when Y is, let's say, smooth affine variety, this is just... smooth variety, this is just a quasi-coherent sheaf on Y with a connection, algebraic flat connection. Another example is when K is equal to C and E is any field containing Q, for example Q, then I can take sheaves on Y to be for example

**[00:04:50–00:06:02]** p3 · §1.1 · `ex:etale` · 例

constructible sort of Betti sheaves. So I take the complex points of Y, I give it the kind of analytic topology, like the I'm just writing that because it's some transcendental thing, but just like the usual topology, and I consider constructible sheaves on the space. And sometimes it's convenient to say that this is contained inside of sheaves all of Y, which is all Betti sheaves, not necessarily constructible. And let's say, yeah, okay, by constructible, I really mean weakly constructible, and I also allow colimits of these things, so. Okay, that was more technical than I wanted to be, just some words for specialists.

**[00:06:02–00:06:34]** p3 · §1.1 · `sec:1.1` · 定义

And then the last example that I will want to care about is K is arbitrary, E is going to be Qℓ-bar for L, invertible in K, prime, well, L is prime, and I co-prime to the characteristic. And then I take sheaves to be étale sheaves.

**[00:06:41–00:07:12]** p3 · §1.1 · `sec:1.1` · 定义

Okay, so these are the kind of three sheaf theoretic settings that I have in mind generally. And geometric Langlands sort of plays out in different ways depending on which one you take. And the relationships between the different versions of geometric Langlands is one of the sort of, I think, really... Yeah, I would say the relationships between these different forms of geometric Langlands is sort of a big, important, recent theme.

**[00:07:12–00:08:28]** p3 · §1.1 · 题外

So then in this case, so what we form is bun G. So this is the stack of G bundles on X. And then the main object of study is sheaves on bun G, maybe certain sheaves on bun G in practice, but let's say at first approximation it's sheaves on bun G. and then inside of and then so I don't just want to study this category I want to study well let me just I get want to say what the basic kind of objects of study in this category are and what kinds of things we're looking at here and and that will be discussed more over the series of lectures so the first thing is that this has what are called Hecke symmetries and

**[00:08:28–00:09:37]** p4 · §1.1 · 引子

and then the next thing is that there are sort of various classes of objects and it's not as weird as I thought and okay the objects have different names so so they're sort of Whitaker kind of style objects there are Eisenstein style objects and then the third is Kac-Moody sort of localisation, localised objects, and this is special to the DRAM setting. And so generally speaking, what geometric language is about is about kind of understanding this category of sheaves with its Hecke symmetries and the relationships between these Whitaker, Eisenstein, and Katz-Moody localized objects. And the relationships between each of these three classes with the Hecke symmetries. So this is kind of

**[00:09:38–00:11:05]** p4 · §1.1 · 引子

The package, and what I want to do is be unwinding this package. Okay, any questions at this point? I don't, so yeah, I don't, I don't. Other questions? I mean, yeah. There are certain extra structures you could consider, like Hodge module structures and so on, but kind of... It's usually difficult to find interesting phenomena somehow when you do that. Hard for me. Okay, so, other questions? Okay, so now I guess I just want to get the various versions of the geometric Langlands conjecture on the board. So the first is the sort of most classical one, which is due to Galenson and Drinfeld.

**[00:11:05–00:12:14]** p4 · §1.1 · 引子

This sort of correction by, this refinement by, well, maybe let me say, first a little, just let me say some slight words about motivation. So what the Langlands philosophy says, it says that there's a connection between some kind of automorphic forms and some kind of And this is automorphic forms, so this sort of depends on G. And automorphic forms, let me say, they also depend on, for example, a choice of global field, and the global field is encoded by the curve X here. And then these are supposed to be corresponding to some kind of representations of something like a Galois group of your global field into this group G∨.

**[00:12:15–00:13:20]** p4 · §1.1 · 引子

There are many challenges in turning this into something more precise. So for me, there are various mysteries here. So one of them is, what kind of Galois group? what sort of correspondence exactly do you expect and then there are also sort of maybe some kind of technical points which is that there's sort of if you try to think too naively about a correspondence here in different formulations then you run into things like kind of there's this Arthur multiplicity formula

**[00:13:20–00:14:34]** p4 · §1.1 · 引子

that sort of corrects maybe some kind of naive expectations that you might have. And yeah, so I just sort of want to have that as kind of a general framework. And then I want to advertise that sort of one nice feature of the geometric Langlands theory is that you have sort of, we sort of really have kind of best hope conjectures, well, theorems, in the global setting. And there are many, many deficiencies also, and it's a technical subject in a lot of ways, but I sort of want to just maybe highlight this as sort of one piece of motivation. So the idea here is that, which probably many people have seen, so


## §5.2 范畴化的几何 Langlands 等价

**[00:14:35–00:16:11]** p18 · §5.2 · `thm:LG` · 定理

well, let me just say it very briefly and then I can say more if you want so the idea is that this category of sheaves on Bun_G plays the role of unramified automorphic functions and this is some kind of via some standard analogies in geometric representation theory and so the goal and then this sort of The role of this Galois group is going to be played by some kind of suitable fundamental group. And let me put Galois a little bit in quotes because there's this approximately symbol and there's sort of a long story about what kind of expectations you should have for this sort of object that goes here. Yeah, so now let me just get on the board various forms of

**[00:16:11–00:17:21]** p18 · §5.2 · `thm:LG` · 定理

of the geometric Langlands correspondence. So the first is due to, like I was saying before, Beilinson and Drinfeld, with this correction due to Arinkin and Gaitsgory. And it says that the category of D modules on, so this is the de Rham version, category of D modules on Van G is equivalent to some kind of and coherent sheaves with nilpotent singular support. So it's a whole mouthful. I'll say what these words mean in a little bit. On Loxus-G-Check-Durham, so here, Loxus-G-Check-Durham is equal to the moduli of G∨ bundles with connection on X. I don't know, for people who like a lot of formalism, this is

**[00:17:21–00:18:31]** p18 · §5.2 · `thm:LG` · 定理

the stack of maps from X to ROM into BG check. It's like one way to write it for people who like those kinds of formulas. Just put it in parentheses. So let me just say one word about this, about the geometry of the stack for a moment. So this moduli space of local systems, so this maps down to this the spun G, and then there are various fibres here, just to give a feeling. So if you have a G bundle, then the fibre is going to be the space of connections on PG, which is equal to either an empty set or a torsor for global sections of the corresponding adjoint bundle, tensor with one forms.


## 1.1

**[00:18:31–00:19:27]** p3 · §1.1 · 题外

And as a technical comment, this stack, so it's just to give a little bit of a feeling, like this is some kind of very nicely behaved moduli stack. And in fact, it's even more nicely behaved than Bun_G in the sense that it's quasi-compact. the spongy is somehow a very large object it has this sort of big it's a union of many many opens this sort of Harder–Narasimhan stratification and for sort of most terms in that Harder–Narasimhan stratification they don't admit any connections and so this doesn't talk to somehow many of the bad things about this space

**[00:19:30–00:20:30]** p3 · §1.1 · 题外

And then there's this mouthful of IndCoh and Nilp, and let me just kind of hold off on that for just a moment. Maybe let me... I meant to say one other thing about it. Okay, I'll put it up here. So this has a quotient functor onto LocSysGCheck, and this quotient functor, it's not an equivalence, but it's sort of... Let me say it's not super far from an equivalence. And the kind of general idea here is that if you took the Langlands philosophy a little bit naively, then you would say that these two categories are supposed to be equivalent to each other, and this is supposed to be kind of like an Arthur multiplicity formula style correction. And I guess I would like to ideally say more about that by the end of these lectures. Okay, questions at this stage?

**[00:20:32–00:21:51]** p3 · §1.1 · 题外

I think this example is kind of seamless. Very big categories of equivalents. You don't think about all of them. Right. Yeah. Yeah. So that's right. And that motivates the next thing I'm going to say. OK. So there are sort of these other variants. The next one is due to Ben-Zvi and Nadler, and this is what we call Betti geometric Langlands. And it says the following, so what we'll do is we'll take Luxus, G∨, Betti to be just sort of the character stack. So this is, if you like, it's like a stack of Betti local systems on X.

**[00:21:51–00:23:11]** p3 · §1.1 · 题外

X of C analytic, maybe. And so, suitably understood, this is the stack of maps from the just sort of usual fundamental group of X into G∨, modular, the conjugation action of G∨. And let me just say, you need more care in the case when X is equal to P1, just somehow there's like a lot of derived structures that go on here and let me just kind of comment that all other curves are K(π,1)s so the fundamental group is a good object and yeah there's still a derived structure for any genus that's right but for me that's sort of built into the definitions always and I guess I just sort of want to say like when I so like

**[00:23:11–00:23:44]** p3 · §1.1 · 题外

If you want, you could say, like, X-BETI equals, like, the homotopy type of X of C with the analytic topology, and then this loxys G∨ BETI, it's given just like over here, it's sort of the space of maps from this, like, this homotopy type into BG-check. It's given by the same sort of formula, and I'm just sort of saying, if you kind of...

**[00:23:44–00:24:18]** p3 · §1.1 · 题外

If you treat this like the classifying space of a group, which it is outside of the case when x is equal to p1, then you would interpret the formula in this way. And otherwise, you sort of need to account for π₂. So the derived structure is always there, but if you interpret these things in the derived way, well, first of all, the derived structure is not always there, so if the group is semi-simple and the genus is at least 2, you don't have to worry about the derived structures.

**[00:24:19–00:25:38]** p3 · §1.1 · 题外

and um uh well in theory you don't have to worry about them and um uh but that's that's not that's not the issue I'm worried about it's more like if you interpret this in the language of derived algebraic geometry you'll get a slightly wrong answer um so you should sort of replace this more by like a fundamental groupoid in the case of p1 specifically okay so so that's that's kind of the um uh the spectral side of the equivalence in this case and what they say is that um uh you take the category of um you take some category of sheaves um and well i guess i i normalized my notation before a little bit and then they say that this is going to be equivalent to the same sort of uh formula um uh so what is this category so

**[00:25:38–00:26:59]** p3 · §1.1 · 题外

I'll say more about this category later in sort of simple terms later but the official definition is that these are these are again sort of weakly constructible sheaves with Kashiwara–Schapira singular support contained inside of what's called the global nilpotent cone inside of the cotangent space to Bun_G so there's sort of this Nilp and this Nilp and this is kind of some sort of Nilp in a Higgs bundle sense and this is some sort of Nilp in a kind of local system sense and they're a little bit different flavours but this conjecture has the sort of at the level of symbols it's sort of there's something very pleasant about it and so these objects are all at least like weakly constructible objects and

**[00:26:59–00:27:29]** p3 · §1.1 · `rem:rh` · 注

you run into kind of like you could I think different people have very different mindsets about these things so when I talk about weakly constructible things like like maybe this Bun_G is something like the Jacobian and I can sort of push forward the constant sheaf from the universal cover of the Jacobian down to the Jacobian so that's like that's an infinite rank local system and I think some algebraic geometers find that kind of object to be kind of pathological because it doesn't have

**[00:27:29–00:27:57]** p3 · §1.1 · `rem:rh` · 注

a corresponding object inside of these D modules on Bun_G. So Riemann-Hilbert compares vector bundles with connection to finite rank local systems. And infinite rank local systems are kind of out of reach for algebraic geometry. And so this category allows those kinds, those are the sort of corresponding pathological objects, so to say, if non-holonomic things are the pathological objects here.

**[00:27:57–00:29:05]** p3 · §1.1 · 题外

This is kind of like mirror symmetry statement. Yeah, I mean, I think the sort of picture that people are supposed to have is that there's sort of like two four-dimensional theories here, and there's sort of an A model, which is sort of equivalent to some B model in the four-dimensional theories. and that when you compactify this along along like this Riemann surface then you get two two-dimensional theories and the the equivalence between the two-dimensional theories is sort of mirror symmetry for cotangent spaces of Bun_G and Bun_G chuck and and so yeah it's kind of like the the just bare equivalence of categories in this form or this form you can think of as mirror symmetry but you can like

**[00:29:05–00:29:33]** p3 · §1.1 · 题外

Let me just say that that sort of misses some amount of structure that's not present in general, I would say, in the general mirror symmetry formalism, which is that both of these categories really talk to the curve X, and that's related to this theory of Hecke symmetries. So this general theory of Hecke symmetries would be sort of invisible, and that's sort of remembering that it came from 4D in some sense.

**[00:29:34–00:30:29]** p3 · §1.1 · 题外

other questions comments could you talk later about how considering the different shifts theory you learn something more geometric lines because it seems like you guys are always working in the de Rham setting and like what is interesting by considering also Betti or edal what is what you say in the beginning that considering all the different shifts theory So could you talk more about this? Yes, I would very much like to do this. Yep, absolutely. Thank you.

**[00:30:29–00:31:36]** p3 · §1.1 · 题外

Not as, no, yeah, yeah, exactly. You're asking about the Higgs moduli space. I would not, not, not say that that's, you know, I'm not even sure what, exactly what kind of object it should be because, yeah. Other questions, comments? Also, you said that If it's not stable enough, related to Harder–Narasimhan, you have a characterization of when your G-bundle has a flat connection. What is it precisely? Like when does a G-bundle have a connection? Let me say it for GLN, just because it's... Okay, I can probably say it for G also. So the statement for GLN is that if you have a vector bundle and you write it as a direct sum of

**[00:31:36–00:32:37]** p3 · §1.1 · 题外

of other vector bundles, then you want each of the sum, or maybe you write it as a direct sum of indecomposable bundles, you want each of those indecomposable bundles to have degree zero. I think the general statement is that whenever you have a, if you have this G bundle and you have a reduction down to a Levi, then, like, What do I want to say? So you can take the degree of that sort of reduced bundle, that's going to be an element inside of pi1 of the Levi, which is some abelian group, and I want that class to be torsion. So in other words, if you go to pi1 of the Levi, tensor Q, you have to be a little bit careful about that, then it's zero.

**[00:32:45–00:33:45]** p3 · §1.1 · 题外

Actually, this example again, very big categories, not maybe like what you will see afterwards, but it's kind of like half of, functional half of what we've got in the first example. It's a pretty huge category, this is. Before you get, in a sense, the Fourier–Mukai variety of dimension, you get, in that case, representation, sort of. three abelian book-centre generations, the same as models of choral renannals, stuff like this, and we have a very big model set, and I think about actual construction. Correct. And once again, you've given me... And in practice, the rest will be much smaller categories. Yep, that's exactly right. So the third example is much smaller categories.


## §5.2 范畴化的几何 Langlands 等价

**[00:33:48–00:35:05]** p18 · §5.2 · `thm:LG` · 注

Yeah, and again, I'm blackboxing what this IndCoh_Nilp is, but it's exactly the same sort of structure here, where this quotient has this quotient, which is quasi-coherent sheaves, and this functor is not an equivalence, but not too far from an equivalence. And I'll, like I said, I promised I would say more about that later. And then the third example, so it's due to to us, I guess, which is this. So this is the étale geometric Langlands correspondence. And this is due to me, which, okay, henceforth is AGK-RRV. So it's a series of works with Arinkin, Gaitsgory, Kazhdan, Rozenblyum, and Varshavsky. And, and,


## 1.1

**[00:35:05–00:36:19]** p3 · §1.1 · 题外

I'm going to say more about what these works do as I go along. Somehow the ideas from this project I think are something I want to talk about a lot. But let me just give the flavour. So here I work with étale sheaves. I can also work with holonomic demodules or constructible so this is sort of like not weakly constructible Betti Sheaves so the point is I work with some kind of like small objects some sort of honestly constructible objects let me just make a technical comment for people who haven't like spent a lot of time in the Betti world that weakly constructible

**[00:36:19–00:37:21]** p3 · §1.1 · 题外

like sheaves they include these infinite rank local systems so if you think about a local system as like as a representation of the fundamental group or as a maybe a module over the group algebra of the fundamental group it's the question of do you allow finite dimensional modules only or do you allow infinite dimensional modules for example does the group algebra itself count as a local system so that So weakly constructible allows the group algebra. Constructible means finite dimensional fibers. And always here, I really mean end. I allow end in all of my categories, but these are like the sort of generating objects. So in this case, we defined a space

**[00:37:22–00:38:37]** p3 · §1.1 · 题外

I mean, it makes sense for any group H. A space that we call locus restricted. And this is the moduli space of... So it has a simple description, actually. This is the moduli space of... Okay, there's sort of this right t-exactness, just... this is something that normal people would ignore but it's just because I really work with derived categories my brain's a little rotten but I want to say this so the moduli space of right t-exact symmetric monoidal functors from this rep H into these sheaves on X and let me just make some kind of comment here so if you take so

**[00:38:42–00:39:51]** p3 · §1.1 · 题外

more precisely so you're just sort of filling in some of those details so when I write these sheaves on X this is going to be the subcategory of sheaves of X consisting of all objects usually I'll call it sigma with the property that each of the cohomology let's say each of the perverse or constructible cohomology sheaves of sigma is a colimit of necessarily finite rank these sheaves. These sheaves, meaning these are also known as local systems. I use the words local system and lisse sheaf more or less interchangeably. I don't really use them interchangeably, but I can't really explain how I use them differently. It's a thing about context. The words mean the same thing.

**[00:39:51–00:41:09]** p3 · §1.1 · 题外

Okay, so this is the category of lisse sheaves, and then, by definition, a map from S into this category, this space of H local systems, so this S is spec A, then a map from S into this moduli space is by definition a map a symmetric monoidal functor, okay, I guess I'm going over here, F from rep H into this category of lisse sheaves on X, and then tensor this category of A modules, okay, quasi-coherent sheaves on S, and this is just the category of A modules inside of these lisse sheaves on X. I should say, right, t-exact. So what do these things look like?

**[00:41:09–00:41:56]** p3 · §1.1 · 题外

I have some kind of big category here because I allow, for example, a direct sum of infinitely many copies of the constant chief. That does count as an object here, but it's not the kind of bad objects I was talking about over there. So I can't see something like in the case of X being GM or something like that. I don't allow, like, the sort of, the group algebra of Z doesn't correspond to an object here. So what's the assumption on the base field K and the coefficient field B? Okay, so what I really have in mind here is the world of Etal-Shivs. And so in the case of Etal-Shivs, the field K should be algebraically closed. Maybe I didn't write that.

**[00:41:56–00:42:37]** p3 · §1.1 · 题外

before, and then the coefficient field is Qℓ-bar, L's invariable in K. Does that answer your question? Yeah. But I also allow this world of D modules where K doesn't have to be algebraically closed, or I allow this Betti world, but sort of constructible in both cases. In the L case, K is any characteristic. K is any characteristic, so I allow positive characteristic in particular.

**[00:42:37–00:43:25]** p3 · §1.1 · 题外

yeah so okay so i i just sort of want to say i allow i allow certain sorts of big objects so there are some kind of tautological objects in here for example if you just take like a usual least sheaf like Qℓ-bar like the constant sheaf then you're allowed to just tensor that with a that's a direct sum of infinitely many copies of of that constant sheaf and it counts as an object inside of here so like I sort of have these objects which are free in the A direction, but I don't have objects which are like free in the fundamental group direction. I only have things which are kind of, well, finite dimensional representations in the fundamental group direction. But kind of here, this is some nice symmetric monoidal category. Basically, it mixes tensoring A modules and tensoring lisse sheaves in the sense you know both of them. So it's really not like...

**[00:43:26–00:44:30]** p3 · §1.1 · 题外

I guess in the papers we always write these formulas with tensor products and I just sort of want to emphasise that this tensor product of categories is really essential for working with this stuff but just to make sense of this definition you really don't there's nothing like really that sophisticated that's going into it and what do I want to say so I guess I sort of want to just say very brief comments about the geometry. So this LS H restricted is a disjoint union of some components, infinitely many components. And here this sigma is going to be, so I'm going to write the words a little bit, like for general groups you should spell out what you mean by this, but this is,

**[00:44:30–00:45:43]** p3 · §1.1 · 题外

an equivalence class under conjugacy of semi-simple H local systems so for example every irreducible local system sits in its own connected component the connected component is like this connected component is essentially a formal moduli problem that's not that's not exactly right but it's basically a formal moduli problem and the only sort of physical directions are are nilpotent but there are some sort of stacky directions as well well in principle and and so it's basically just this is sort of the

**[00:45:45–00:46:14]** p3 · §1.1 · 题外

This is basically a stacky version of the deformation space of the irreducible local system. And so it's something pretty familiar to some people. And the other components, I'm allowed to just sort of do very simple operations. Like if you give me a non-semi-simple local system, maybe it's an extension of one local system by another, then I can sort of bare scale it down to the semi-simple local system. And that's a sort of genuine physical direction inside of this.

**[00:46:14–00:47:18]** p3 · §1.1 · 题外

the stack, or I could move within the space of extensions. And those are some genuinely physical directions, but that's the only sort of physical directions that I have here. So this is somehow like sort of for what Maxime was saying, this is like I'm sort of making the well, let me write the oh, no, okay, I guess I can erase this. So in this case, what the conjecture says is that the category of sheaves with nilpotent singular support on bound G is going to be equivalent to, again, this IndCoh, nilpotent, LS, G∨ restricted in a way that, of course, satisfies many compatibilities. And here, this is...


## §5.2 范畴化的几何 Langlands 等价

**[00:47:18–00:48:27]** p18 · §5.2 · `thm:LG` · 定理

singular support as defined by Beilinson and let me say again I'll give a different notion well for a tall sheaves I'll give a different description of this category like I said later on and just sort of want the symbols on the board for now so here sort of to get to Maxine's point so here the objects are kind of much simpler I don't really have non-pathological objects in this category anymore, in the sense that there's nothing which is sort of genuinely infinite rank, there's nothing that's genuinely non-holonomic. In fact, in the world of D-modules, everything that's here is regular singular. So it's kind of a very conventional kind of sheaves. These are like the most conventional sorts of sheaves you can consider, but it comes at the expense, the confusing thing about it, and the reason maybe it happened third, is that

**[00:48:27–00:49:22]** p18 · §5.2 · `thm:LG` · 定理

This moduli space is more pathological, and so, you know, there's always sort of this problem that if you have an étale local system, well, that there's kind of clearly no, no, like, less, like, you can, you can sort of dream of a moduli space of étale local systems, and it just, it doesn't, you run into issues if you try to, like, run it at all unless like if you wanted to be for example connected or not so far from connected and so kind of the job of this space is just like the idea of this space the thing that was psychologically difficult is just to say it's fine if all these local systems are in different components it doesn't you actually just can kind of proceed so you don't need to be able to deform one irreducible local system into another irreducible local system in order to get the theory off the ground


## 1.1

**[00:49:22–00:50:22]** p3 · §1.1 · 题外

So for instance, if G is GLM, is it possible to describe each of these connected components using some quivers, the X quivers? These connected components? I wouldn't say quivers, I would just say you take the fundamental, like the étale fundamental group of your curve, again, this is over algebraically closed fields, so it's basically a surface group, maybe some kind of pro-finite completion of it's a quotient of a pro-finite completion of a surface group and then you look at representations into GLN and then I just I take all of those and then I I impose an equivalence relation where first of all for every representation I identify it under this equivalence relation with its semi-simplification and yeah and I just I mean I and I also work up to conjugacy of course and and that's that's what the components are indexed by so yeah it's not it's

**[00:50:22–00:51:17]** p3 · §1.1 · 题外

it's not like there's no like combinatorics or something so when you once you fix each simple factor then you're looking at all the possible extensions within these yeah exactly yep and yeah and so kind of like the i would say that like the general idea here is that like if you have sort of sigma one and sigma two which are like irreducible then then it's just it's not really you might kind of want to draw a path from sigma 1 to sigma 2 and this is like a bad idea don't try and do this but the sorts of things that you might do are that like you might have various extensions like this and so this is sort of some x1 of like this which is some kind of h1 of sorry x1 of sigma 2 into sigma 1 which is h1 of

**[00:51:17–00:51:48]** p3 · §1.1 · 题外

sigma two dual, tensor sigma one, and maybe this is like some kind of étale cohomology, and so this is like a perfectly good vector space over Qℓ-bar, and so that really does have some kind of physical directions, and that's the sort of, those are the only sorts of physical directions that we see in a sort of precise sense. So that's all that's going on. So it's something which is like, it seems like it should be really complicated, and it's not, it's just, yeah.

**[00:51:49–00:53:39]** p3 · §1.1 · 题外

Yeah, and maybe I should say that all of these components are sort of end-affine, they're formal schemes, mod, mod A group. So, I'm going to say this better. Each component is a formal scheme, modulo H. So, that's the sort of course geometry of this space. So, formal scheme, basically it looks like the formal completion inside of like the true moduli space of local systems is kind of what you should think but there's no true moduli space in the étale world that's a precise statement in the de Rham world so other questions okay so those are sort of the those are the statements and now I sort of want to I guess start digging in on them a little bit more well I okay so I want to fill in some of the gaps of what I said so so one question is


## §5.2 范畴化的几何 Langlands 等价

**[00:53:40–00:54:39]** p18 · §5.2 · `rem:cohnilp` · 定义

What is this IndCoh_Nilp? And let me just, I want to give a working description of it. Okay, so here, I want to keep this discussion pretty brief, and so I'll try to say everything as efficiently as possible, and it's going to make the notation seem weird, but it's a definition. So, okay, so, how should I say it? So classically, if you take, Like, say like A is a Noetherian ring, for example. If I take the Abelian category of A modules, then this is Ind of Co of, let me just say A, so this is finitely generated A modules.

**[00:54:40–00:55:43]** p18 · §5.2 · `rem:cohnilp` · 定义

So this Ind means the Ind category. So there's some general construction that kind of takes a small category and produces a big category. And sort of, you think of objects here as kind of formal co-limits of objects in the small category. And I'm saying every A module, just like, so this, sorry, this heart means the abelian category of A modules. So the abelian, every like, Like, just when you take commutative algebra, every module over a Noetherian ring is a union of, well, over any ring is the union of the finite dimensional, the finitely generated sub-modules inside of it. But here, this is sort of a nice abelian category. And then, derivately, there's a sort of slightly different statement, which is that the derived category of A modules

**[00:55:43–00:57:07]** p18 · §5.2 · `rem:cohnilp` · 定义

is end of perfect A modules. So these are perfect complexes of A modules. So basically you take the ring A itself, you just do all the finitary operations you know inside of the derived category, and then you get this class of perfect modules. And this category of A modules is the end completion of that category. So this is sort of, it's like a very parallel statement. These coherent modules are kind of, it's again the same thing where you take like finitely generated you take A as a module and you start doing things like taking direct sums or maybe taking co-kernels and that gives you the class of finitely generated A modules so these are sort of very parallel statements but there's a different thing you can consider there's somehow this confusing point which is that this isn't really the derived analogue of this statement

**[00:57:07–00:58:24]** p18 · §5.2 · `rem:cohnilp` · 定义

so you can also consider co of A and so this is going to be the set of complexes let's say bounded complexes with finitely generated cohomologies and you can also consider Ind of co of A and usually we just abbreviate this to Ind co of A and if you stare at this category or usually A is commutative and we say spec A instead and so this is kind of what should be on the derived side of this statement I hope that's kind of clear and there's kind of a subtle difference between these two things so this this co of A always contains perf of A and so well

**[00:58:26–00:59:43]** p18 · §5.2 · `rem:cohnilp` · 定义

if you work with DG rings you have to be slightly it's not exactly true necessarily but let me for the discussion we're having I don't need to do that so this perf of A is contained inside of co of A and so this implies that sort of A mod is always going to be contained inside of this end of co of A and then also co of A is contained inside of A mod. So that implies that I get a functor. Yeah, I should say this is contained inside of here, and Serre says that this is an equivalence if and only if A is regular. In other words, spec A is sort of smooth. I guess now I'm maybe assuming A is commutative. And so

**[00:59:44–01:00:32]** p18 · §5.2 · `rem:cohnilp` · 定义

Okay, so now I have this end of co of A, well I guess I'm going to write this, and I obtain an induced function from here to here that I might think was an equivalence based on what's happening over there, especially because this is contained inside of this, and so what's really the difference? And so the fact, which is sort of just proved by almost staring at this equivalence of a billion categories, is that what's happening here is the following. So I'll call this functor C and this functor C. So what's happening is that this end of co of A,

**[01:00:32–01:01:44]** p18 · §5.2 · `rem:cohnilp` · 定义

mapping via C, and it goes down to this category of A modules. It has this fully faithful left adjoint, which then forces the right adjoint to be a quotient functor. And there exists a unique t-structure, so C is t-exact, and an equivalence on plus categories. kind of the claim is that that explains all of the features that we were seeing so these two have the same underlying abelian category in fact they have the same underlying bounded below derived category this one is a little bit bigger than this one but it's bigger in a way that's sort of only happening at the level of unbounded derived categories and so that's like the sort of brief summary of mind bending

**[01:01:44–01:02:41]** p18 · §5.2 · `rem:cohnilp` · 定义

commutative algebra. But I just sort of want to say that the passing from one of these to another, it's sort of like, it's a serious point. They're different categories. And also, it's not, like, there's sort of this choice about working with big categories and with small categories. And so there's sort of this world where, like, if I think about about, like, A-Mod and IndCoh, then I'm thinking about perf versus co, but so I mean so this is something that feels more concrete to many people but also this co is contained back inside of a mod so I sort of could have reconstructed the entire story from this category of a modules just maybe thinking about the t-structure a little bit and so there's sort of this circle where like I guess I'm trying to say that that

**[01:02:41–01:03:47]** p18 · §5.2 · `rem:cohnilp` · 定义

like IndCoh is bigger than A-Mod and Co is bigger than Perf but actually also A-Mod is bigger than Co and that's then sufficient to sort of reconstruct this IndCoh and so there's these sorts of homological algebra games that we'll also get into at some point. Questions about that in a moment? And I guess I want to say for people who think about like like um you know like automorphic forms and things for me this is this this kind of like particular like sort of functional analysis um like the these this brand of subtlety in homological algebra it's like it's something which is uh unique to the categorical world it doesn't really have an analog and just pure function theory and it's something which i think is very like powerful in the geometric theory i hope to explain

**[01:03:51–01:05:00]** p18 · §5.2 · `rem:cohnilp` · 构造

It's one of the real advantages of, so to say, geometrization. Okay, so now, so this IndCoh_Nilp, well, I guess I should say IndCoh on some kind of space of local systems, so this kind of can have any superscript you want here. So this is going to be contained inside of this IndCoh on Lokesys-G-Check. now cheating slightly but it just all of the words made sense in the non-affine situation as well and it's something which is sort of wedged between quasi-coherent sheaves and incoherent sheaves and so let me just say what the description is so I'm going to define so for every parabolic with a Levi quotient and check

**[01:05:04–01:05:34]** p18 · §5.2 · `rem:cohnilp` · 构造

So what I do is form the following sort of basic diagram. So I take this locus P check, and it maps to locus G check, and it maps to locus M check, and this I'll call P, and this I'll call Q. And so what is this diagram expressing? This is saying, like, you might consider sort of reducible local systems, say for GLN. So those are sort of representations that go into some parabolic.

**[01:05:34–01:06:03]** p18 · §5.2 · `rem:cohnilp` · 构造

So, yeah, it's sort of some block matrices with some stuff up in the upper right. And that's what a local system for the parabolic is. And then I can take the induced, you know, maybe semi-simple M∨ local system, or I can take the induced G∨ local system. And so that's like the kind of construction we were talking about before, about sort of thinking about reducible local systems. So reducible local systems are just ones that lift to locus for some parabolic.

**[01:06:04–01:07:08]** p18 · §5.2 · `rem:cohnilp` · 构造

And so then we, and maybe I should say, this map is proper. So all of the fibers you can see will be contained inside of the corresponding flag variety, or at least twisted forms of the flag variety G∨, mod P∨. And this map, let me say, has finite tor amplitude. are careful about those things. So then what we do is we define the functor of spectral Eisenstein series. Well, I could write other descriptions, but well, okay, there are various choices here that don't really make a difference, but let's say for now as

**[01:07:08–01:08:24]** p18 · §5.2 · `rem:cohnilp` · 构造

the functor Q upper star, P lower star, from a quasi-coh of locus M check to a quasi-coh of locus G check. And so now if you have a perfect complex on this locus M check, and I apply this, this operation, so Q star of F is an element of this perf of LS P∨. And that's by this finite tor amplitude. So sometimes you do pullbacks and you get things which are unbounded from below, but not in this case. And then I can form this p lower star of q upper star of f. And just what algebraic geometry tells you is that this is a coherent sheaf on LS G∨, but

**[01:08:24–01:09:07]** p18 · §5.2 · `rem:cohnilp` · 构造

It's not necessarily here in general. And so then I'm going to take Coh_Nilp of this locus G∨ to equal the subcategory generated by the sort of spectral Eisenstein series of perf of locus M∨ for every, well, P∨.

**[01:09:13–01:09:40]** p18 · §5.2 · `rem:cohnilp` · 构造

Can I just say... Even though this pushforward is just coherent shape, coherent complex, this Q-resulting, I think, step-to-step, from the lines into the cat, quasi-coherent categories? Yeah, so this Coh_Nilp, I'm saying, so this is the subcategory, let's say, of Co on Lokesis G∨, which is generated by these objects.

**[01:09:45–01:10:50]** p18 · §5.2 · `rem:cohnilp` · 构造

It lands into QCoh, but I'm saying the following. So if you have a pushforward along a proper map, it sends coherent sheaves to coherent complexes, right? So it sends coherent complexes to coherent complexes. And so what happens here is I take this F, I pull it back to here, I get a perfect complex, so basically O, and then I do this pushforward down here, and yeah, a priori I get a quasi-coherent sheaf, but just what algebra, like again, it's because this P is proper. So it sends, so like, this is contained inside of coherent sheafs on LS P-chuck. Does it answer your question?

**[01:10:51–01:11:46]** p18 · §5.2 · `rem:cohnilp` · 构造

No, no, no, it's good. I appreciate it. It's confusing stuff. So let me just say, when G∨ is equal to P∨, this is just saying that, by design, perf of locus of G∨ is contained inside of this Coh_Nilp locus of G∨, which now is some subcategory here. And so, yeah, so again, the statement is, There's this IndCoh_Nilp, which is a mouthful, but what it really means is I take perfect complexes on Lokesis-G-Check, and I also take perfect complexes on every Levi, and then I parabolically induce those perfect complexes, and the sad fact of life is that I get things which are not necessarily...

**[01:11:46–01:12:11]** p18 · §5.2 · `rem:cohnilp` · 构造

They weren't exactly perfect complexes. They were something marginally worse in the way that coherent sheaves are marginally worse than perfect complexes. And I don't get all coherent sheaves in that way. That's why I need the mouthful. I just get those that have what's called nilpotent singular support. And why is this called nilpotent singular support? There's a long paper by Arinkin and Gaitsgory about it that I would point you to, but I don't want to get into that.

**[01:12:11–01:12:51]** p18 · §5.2 · 题外

So, basically, there's a more geometric description of this construction that's not particular to local systems, and I don't need it. Yeah. Okay. Other questions? So, okay, now I've stated most of the versions of geometric lens.

**[01:12:56–01:14:13]** p18 · §5.2 · `thm:LG` · 注

Let me just make a sort of remark on the status. So, de Rham, Betti are both known. This étale version for when the ground field has characteristic zero and is sort of almost known for characteristic of K equals P or maybe you could say it's 50% known or it depends how you want to say it but what we can prove is that if you replace this locus G∨ restricted by a disjoint union of some of its components so there's this more technical statement in this last case and I just sort of don't want anybody to have come away from this discussion thinking that


## §4.3 几何 Langlands 对应（本讲中以回顾形式出现）

**[01:14:13–01:15:16]** p15 · §4.3 · `thm:gl-general` · 注

thinking otherwise. Does it include what? For GLN, it's okay for everyone. What I said was that these components are indexed by semi-simple local systems. In particular, there's some Levi around. That semi-simple local system, you can think of it as an irreducible local system into the Levi. And then it's a yes or no question. Basically, does there exist a Hecke eigensheaf for that irreducible local system? And the ones where it's yes, those are the components you see. So in particular, the trivial local system or anything where the semi-simplification is, where it's reduced to the Borel, you're okay. Or if the corresponding Levi is GLN, you're also okay. You're a product of GLNs, type A.

**[01:15:16–01:16:21]** p15 · §4.3 · `thm:gl-general` · 注

Some of its components. No, no. So we have full control over like the sort of automorphic Tamagawa direction. So, yeah. So what it means is like this she's nilp. and Bun_G is equivalent to this IndCoh_Nilp, this loxus-restricted G∨ prime is sort of the name. And conjecturally, this is the whole LS. Conjecturally, this is the whole LS. Yep, exactly. Yeah. But that's not known at the moment. And what's not known, the specific thing we don't know is if you give me an irreducible G∨ local system, I don't know that there exists a Hecke eigensheaf in general. I'm characteristic of you.

**[01:16:27–01:17:03]** p15 · §4.3 · `thm:gl-general` · 注

There are like many explicit constructions of what it should be, and it's hard to show for any of those explicit constructions that what you get is non-zero. At least, I don't know how to do it. Okay, so that's the sort of big picture version of what these various versions of geometric Langlands say. For the most part. I haven't told you what Sheev's Nilp is. I just sort of wrote it on the board, and I will tell you what it means, but I'll tell you later.


## §5.2 范畴化的几何 Langlands 等价

**[01:17:03–01:18:14]** p18 · §5.2 · 题外

Okay, so then what I want to do is start kind of getting more into the actual structures of these automorphic sheaves. I guess I want to comment one thing, which is that maybe a piece of conventional wisdom in the subject is that kind of understanding the space of local systems is usually sort of easy. I mean, like, take that with a grain of salt, there are various things you can, like, that's not always 100% true, but mostly it's kind of true, and that conventionally what we think is that this category of sheaves on Bun_G is the most difficult part and so what I again what I explained is sort of how do we start probing it okay questions before I go on yeah and well maybe I should have also said the words that one reason I really care about this version for characteristic p of course is that this is where we can really talk about relationships to honest automorphic forms and the sort of actual Langlands program

**[01:18:14–01:18:51]** p18 · §5.2 · 题外

Actually, your K is algebraically closed. My K is algebraically closed in the étale setting. But you cannot get Frobenius in characteristic P. Right. You can get statements for... Yeah, we can get statements with the Frobenius also. Yep, and so that's one of the things that will happen over the course of the six lectures, for sure. It's that process of decategorification, so to say, which involves adding the Frobenius on the spectral side. Other statements? Other questions?


## 4.1

**[01:18:52–01:20:20]** p12 · §4.1 · `def:hecke-functor` · 引子

also statements are great okay so now I want to start talking about the Hecke symmetries okay so so okay so I guess well many people will have seen this before so the the there may be two things to know offhand so what is this about so the most basic a version of these Hecke symmetries states that whenever you have a point in the curve, which for number theorists is the analogue of a prime number, and you have a representation of this Langlands dual group, then there's a corresponding Hecke functor from Shv(Bun_G) to Shv(Bun_G), and this involves

**[01:20:20–01:21:15]** p12 · §4.1 · `def:hecke-functor` · 引子

modifying G bundles at a point. So in the case of, not just at a point, but at x. So this is supposed to be the kind of basic geometric picture you're supposed to have in mind. And so let me just comment that very, very, very classically, when you think about line bundles on curves, you always want to write them as O of a divisor and then kind of maybe prove the independence of that choice for some given problem and writing it as O of a divisor you can sort of think of that as doing some like iterated simple modifications of O at different points and so this idea of sort of Hecke symmetries in general it's just it's in some sense

**[01:21:15–01:22:27]** p12 · §4.1 · `def:hecke-functor` · 例

it's just a more sophisticated version of that most elementary thing that you do when studying line bundles in the theory of Riemann surfaces and so let me first give an example so when G is GLN and V is equal to the standard representation so then what you do is you form the following moduli space so there's bun GLN or spongial N. And what you do is you take the set of embeddings, the set of pairs of bundles of rank N, I take E embedded into E prime, and then I ask that that also be embedded inside of, well, let me just even say this, E prime mod E is a length one torsion sheaf supported at X.

**[01:22:30–01:23:18]** p12 · §4.1 · `def:hecke-functor` · 例

so in other words it's isomorphic to the skyscraper sheaf at x and so here so let me just just to give a little bit of a feeling so people who haven't thought about these things before so like that's going to force that e prime is contained inside of e of x and the data of of e prime is then equivalent to the data of a line inside of the projective space for E of X mod E, where this line is going to be E prime mod E. So this quotient is...

**[01:23:18–01:23:49]** p12 · §4.1 · `def:hecke-functor` · 例

So the fibers of this map look like projective spaces, and the fibers of this map also look like projective spaces. And projective spaces of dimension n-1. So in the case of GL1, both these maps are isomorphisms, but in the case of higher GLn, then there's sort of this space of possible lines that you can choose. So EX is a portion by OX? EX is a portion of E by OX?

**[01:23:49–01:24:21]** p12 · §4.1 · `def:hecke-functor` · 例

Wait, say it again? E-x, E-bomber. Yeah, E-x is, yeah, E, sorry. E of x is E tensor with O of x. Yeah. And so the point is like, okay, think of like O plus O, then this is O of x plus O of x, and when you do the quotient, you get a two-dimensional space. That's all I'm, this one-dimensional space of possible modifications. This P1 of possible modifications. Other questions?

**[01:24:24–01:25:36]** p12 · §4.1 · `def:hecke-functor` · 例

So then the corresponding Hecke functor is just given by doing, oh, so, okay, there are these two projections corresponding to E and E prime, and wait, I did this wrong, left and right, so this is somehow the notation, and the corresponding Hecke functor is that I do the pullback along the left projection, and I write upper shriek, but it doesn't make a difference because of, um, uh, uh, it's basically a vibration, so, um, so I just, um, so this is the standard representation, so my point X, I have a sheaf F, so here F is some kind of sheaf unbungee, um, and I just, I, I have the habit of liking upper shriek and lower star functors, and so I'm going to write it in those terms, but

**[01:25:36–01:26:32]** p12 · §4.1 · `def:hecke-functor` · 例

and there's a shift that goes here that I'm going to ignore but just what this is saying is you just kind of well if you imagine this automorphic sheaf so this is something it's sort of like an automorphic function so an automorphic function would assign numbers to vector bundles what I do instead is I assign vector spaces to vector bundles and now what I would want to say in automorphic form language is I just create a new automorphic function by sending sort of E prime to the sum of my automorphic function over all possible modifications like this that's what the Hecke functor is doing but instead I say I consider instead of saying sum I do cohomology so that's what this lower star is doing so I consider kind of the fiber of my

**[01:26:32–01:27:51]** p12 · §4.1 · `def:hecke-functor` · 例

My Hecke modified F is the cohomology over the space of all such modifications taking the fiber at this point instead. Questions about that? So in general, here's what I do. So I'm going to take what I call the global Hecke stack, and it's going to be a little bit more pathological. Okay, what's... What's the problem? So the problem is that here I said like take an embedding of vector bundles, but I don't know what an embedding of G bundles is. And so I'm going to say just kind of the thing I can say. So I'll take two G bundles plus an isomorphism when I puncture at this point.

**[01:27:53–01:28:22]** p12 · §4.1 · `def:hecke-functor` · 定义

So I just look at all the possible ways of modifying my bundle at this point. So I don't say that it has to be a simple modification. I just say that there are some more. So I could, like in this world of vector bundles, I allow things where E is contained inside of E prime is contained inside of E of like maybe 100 times X. I allow pulls of order 100. Or maybe the inclusion goes the other way. I just ask that they're isomorphic.

**[01:28:23–01:28:59]** p12 · §4.1 · `def:hecke-functor` · 定义

Basically, E' should be contained inside of some sufficiently large twist of E, and E should be contained inside of some sufficiently large twist of E'. And so this is something which is like an end algebraic stack, it's a little bit worse. And now this has a map down to what we call the local Hecke stack, and so that's just sort of looking at the type of the modification. So here, I produce something which is much too big in order to recover this earlier construction, so I have to be able to recover this earlier construction.

**[01:28:59–01:29:52]** p12 · §4.1 · `def:hecke-functor` · 定义

and sort of note that what I did here was I sort of picked out some family of modifications in some way and that sort of the sorts of modifications I was saying only involved what was happening near the point and so I want to be able to express like what are the types of possible modifications so what I'll do is I'll look at the local Hecke stack and these are going to be G bundles on the formal disk well, spec of I take another G-bundle on the disk and then plus an isomorphism on a puncture disk which is this spec of K-Laurent series T-x so T-x is a uniformizer at the point

**[01:30:01–01:31:11]** p12 · §4.1 · `thm:satake` · 定理

And now this geometric Satake equivalence, it gives rise to a very nice functor from representations of this dual group onto these sheaves on this local Hecke stack. Maybe I should put the point. Namely, an irreducible representation of highest weight lambda check. Well, maybe let me just say that the points of this Hecke stack The K points of this local Hecke stack correspond to dominant co-weights. And under this equivalence, or under this functor, this V lambda check is going to map to the IC sheaf of the closure of the corresponding point. So because this is a stack, points are not closed.

**[01:31:14–01:31:44]** p12 · §4.1 · `thm:satake` · 定理

But basically, maybe I should say, the closed points correspond to what are called minuscule co-weights, and so the standard representation for GLN is a minuscule co-weight, and so that tells you that this, you didn't really run into anything serious about IC sheaves, it was just, it was a closed point already, so you didn't, the difficulties of the IC sheave have to do with the boundary of the point. And so then, the corresponding Hecke functor,

**[01:31:49–01:32:50]** p12 · §4.1 · `def:hecke-functor` · 构造

and yeah I should give this some kind of name so I'll say V maps to SV so S for Satake yeah the corresponding Hecke functor is okay it'll be this TVX of F again and it's given by the same sort of formula so I push forward okay first I pull back my F along the left leg Then I tensor with some kind of weight. So I didn't have to write this formula, I didn't have to write this term before because I sort of had already pinned down a smaller space. So here I'm going to call this R, sort of restriction to the disk. And so what I do is I take this Satake sheaf, so it's probably supported on some finite dimensional piece inside of this local Hecke stack.

**[01:32:50–01:33:49]** p12 · §4.1 · `def:hecke-functor` · 构造

and then I just pull it back onto this global Hecke stack to pick out some piece inside of here and the piece I pick out has some weights on it or it has some stratification it's like the stratification of the closure of the point and each of those strata have their different weights and that's encoded by the fibers of the IC sheaf at those points, but whatever, all I do is just pullback, tensor by that, basically IC sheaf, and then pushforward. So. How does this work in the Betti setting, since you have IC? Like, which sheaf theory are you using here? Well, let's first find the sheaf theory. But for Satake and... But...

**[01:33:50–01:34:23]** p12 · §4.1 · 题外

Well, but, I mean, Satake, okay, so this space, all of your sheaf theories produce the same answer for it. Because... But can you take IC sheafs in the Betti setting? Okay, are you worried about, like, real constructible versus complex constructible? Okay, so on, like, a real manifold, you can't generally say what the IC sheaf is, but that's not my situation here. Like, I'm just saying, like, this...

**[01:34:24–01:35:25]** p12 · §4.1 · 题外

I'm also worried, like, from what I've seen, like, you use derived Satake, in general, like, the infinity version of a basically canonical thing as well, but is this defined for all your achieve votes? Okay, so I didn't say anything about derived Satake right now, this is specifically underived Satake, but let me just say, like, this category, like, if you work in the Betti setting, You might have like big sheaves or something. You could consider sheaves all on this Hecke stack. It's some formally defined thing. It's the same as the constructible category, which is also the same as the demodule category, which is also the same as... So it's a little bit hard to screw up that part of it. Is it okay?

**[01:35:25–01:36:13]** p12 · §4.1 · 题外

Yeah, so at the level of abelian categories, this functor is an equivalence, but at the level of derived categories, it's not an equivalence, and that's the subject of this derived Satake, is sort of refining this side in order to make this an equivalence, but yeah, I don't need that at this stage. Alright, good so far? Other questions? I do want to, amazing, great transition, yep. But you have factorizable Satake for other cheaper...

**[01:36:13–01:37:40]** p12 · §4.1 · 题外

For what? For all the shift theories? Yes. Like étale, factorizable, Satake, derived, well, okay, no, not derived, but just, it doesn't change anything? No, no. Okay. Yeah. Yeah, I mean, in some sense it simplifies things. There's fewer pathologies you might worry about. Okay, yeah, so now what I want to do is, as everyone's saying, okay, so, well, maybe the first, so, okay, so geometric Satake is a rich theory, and I want to tell you what it produces. Okay, so the first thing is that, after you check, it really acts on this category of sheaves and Bun_G when I chose the point. So this is a monoidal category.

**[01:37:41–01:39:35]** p13 · §4.1 · `ex:hecke-compose` · 构造

and here this is the Hecke action of X. So the next thing is that I can move points. So this point X is something of geometric nature and it makes sense to vary it. And so what's the output in this case? So if I have this representation, in this case I'm going to get a Hecke functor, maybe I'll TV, let me emphasise the capital X, and what this is going to do is go from sheaves on bun G to sheaves on bun G times X and it's going to have the property that if I take the identity times the inclusion of this point and then pull back to this sheaves on bun G that this is given by this Hecke functor just for the fixed point and the construction is just repeat everything with a moving point is it okay?

**[01:39:36–01:40:52]** p13 · §4.1 · `ex:hecke-compose` · 构造

no is an acceptable answer but okay so the correspondences I wrote down before all made sense and geometric Satake thing it didn't really depend on the choice of point in any essential way and so okay so kind of now I can try to combine one and two a little bit and and so what happened here so what I told you here really was that like If you take this Tvx and you compose it with Twx, that this is equal to T of v tensor w at this point x. And so let me try to consider, well, in particular that I should highlight that the Hecke functors for different representations commute. So now what happens if you...

**[01:40:52–01:43:34]** p13 · §4.1 · `ex:hecke-compose` · 例

So the composition... Now of Tv and Tw, now it really maps to sheaves on Bun_G times x times x. Is it clear? So basically I apply this Tv, really I would say this is apply Tw and then kind of do this Tv but times the identity along x. So I'll sort of first go from sheaves on bun G to sheaves on bun G times X and then I apply the Hecke function for W just along this bun G to get to X times X. So what features are there here? So the features are, first, If I understand this in these terms, this is isomorphic to TW composed with TV, I guess composed with swapping the two factors on the x squared. So up to this mild isomorphism between the two things, these two functors are isomorphic. The next feature of the Satake functors

**[01:43:34–01:45:23]** p13 · §4.1 · `ex:hecke-compose` · 例

is that, how should I say, if I take this, no, that's really, well, this is true, and what's happening is that if you restrict to the diagonal copy of x inside of x squared, this gives rise to the usual commutativity constraint, and if you restrict away from the diagonal, this is the obvious isomorphism. Okay. so those are some constructions and let me also just say briefly that there's a more general version of this where you allow n-tuples also and there's sort of various coherences that you can sort of start to play with and I'm going to encode them all in sort of the following summary so there's something which is convenient to do here which is to only discuss actual endofunctors


## 4.2

**[01:45:26–01:46:35]** p15 · §4.2 · `ques:ran` · 构造

of sheaves on Bun_G, like I sort of did initially, right? So I had those Hecke functors that went from Bun_G to Bun_G, now I have these functors which go from Bun_G to somewhere else, but I want to remember that these more sophisticated objects exist, and so let me say the construction. So if I'm given I, a finite set, and I'm given the following two data so I'm going to take an I-tuple of representations and I'm going to take let's say G a sheaf on X to the I so this is, you should think of this as sort of like a measure on this power on these powers of the curve so it's going to tell me sort of how I weight the Hecke functor that I'm going to perform so I sort of want to do so

**[01:46:35–01:47:10]** p15 · §4.2 · `ques:ran` · 构造

Yeah, what I'm going to do is form a Hecke functor like this, from sheaves on bun G to sheaves on bun G. The idea being that I'm going to sort of do Hecke functors at all of these points, indexed by these representations, weighted by this G, and then I integrate over that data. And formally, what I'll do is the following. So this V is going to give rise first to the sort of universal TV.

**[01:47:10–01:48:32]** p15 · §4.2 · `ques:ran` · 构造

which goes from sheaves on bun G to sheaves on bun G times X to the I and this basically makes sense for this finite set of representations because of a souped up version of what I was saying about the commutativity there and so then I pull back G to this TVG of a sheaf F is going to be by definition the following, so take the projection onto the first factor of the pullback, no, this TV of F, tensor with the pullback along the second factor, this G. So for example, if G is like a, okay, so if I is like a set one up to N, and G is equal to the skyscraper sheaf at some point,

**[01:48:33–01:49:55]** p15 · §4.2 · `ques:ran` · 构造

then this T-V-G so this V in this case is sort of a tuple of representations V1 up to Vn and this is the composition in any order of T-V1-X1 composed with T-Vn-Xn so in general it's an integral quote unquote of such operators. Operators just meaning endofunctors. That's kind of what I'm... Basically, when I just say it only depends on the finite set, I've essentially quotiented by... You could do that, and it's not the thing I'm... Okay, you want to... It's different, and it's not what I'm... It's a slightly inconvenient way to do things. It's done in some literature on the subject, but it's...

**[01:49:55–01:51:13]** p15 · §4.2 · `ques:ran` · 构造

No, it's just literally, yeah, x to the i for me is just like the, it's just the product indexed by points of i. Yep. It's like, yeah. Okay, so what relations are there between these Hecke functors? So I was kind of pointing to some relations before, like, for example, well, this is This sort of tautology is kind of clear, and let me state this a little bit more in terms of commutative diagrams. So suppose I have a map from i to j, just a map of finite sats. So basically the following diagram will commute.

**[01:51:20–01:53:00]** p15 · §4.2 · `ques:ran` · 构造

It's not really following. I'm going to go back to the start of the typewriter. OK, so see, I'm saying it more formally than I said it here in my notes. OK, so if I take, so suppose, like, OK, what should you picture here? So what you should picture is the set 1, 2 mapping to 1, mapping to, like, a single plane, for example. so what you can do is you can take two representations and then sort of a sheaf just like on a single copy of X which I'm going to think of as diagonally embedded and so I can do two things out of this kind of construction so one is I can form a sheaf on X to the I and so here this is some kind of diagonal pushforward so

**[01:53:00–01:54:03]** p15 · §4.2 · `ques:ran` · 构造

So here this f was a map from i to j, and that gives rise to a map from x to the j to x to the i. Yeah, like x to the j is all the maps from j into x. Maybe I should call it delta f. So in the case over there, this is just like literally the diagonal copy of x sitting inside of x squared. so I can sort of take these two representations and maybe this sheaf at the diagonal and then I can create a sheaf on this x to the i by a diagonal pushforward so it's sort of like taking multiplicities of the points here or the other thing I can do is I can do so this is like identity tensor like this and the other thing I can do is I can apply the tensor structure along these factors

**[01:54:10–01:55:39]** p15 · §4.2 · `ques:ran` · 构造

and now both of these map to endofunctors on um sheaves on Bun_G and so this this diagram commutes and this sort of expresses the idea that that i was saying before that like if like if you do uh maybe i didn't express it before if you do the Hecke functor for v and then for w and then you restrict to the diagonal then you get the Hecke functor for v tensor w so this expresses the idea that if you do this Tv composed with Tw, put the x's here, and then you restrict along the diagonal, and this is going to equal T of the tensor W is x. So now a definition is that, say, Rep(G∨)_Ran is the following category. So basically what I want to do is say, like,

**[01:55:39–01:56:58]** p15 · §4.2 · `ques:ran` · 定义

take a category which is kind of generated by these sorts of terms over various finite sets with these sorts of relations and so the way we say that is with a colimit of sheaves on the other way around representations so there's some very formal thing you're supposed to say here I take colimits like this where the data runs over maps of this sort and this is, so formally, how am I on time? Ooh, three minutes, okay. Formally, the index set, index category is what's called the twisted arrow category of finite sets and so here, this means that objects are just maps of finite sets and morphisms, okay,

**[01:56:58–01:57:58]** p15 · §4.2 · `ques:ran` · 定义

I can never get the direction of the morphisms right, so I wrote it down. So morphisms, so if you have a map F1 to a J1, and you want to map this to a set from I2 to J2, these are the same things as commutative diagrams go from I1 to I2, J1, J2. where the map goes covariantly in the i's and it goes contravariantly in the j's which is the sort of behaviour we were sort of seeing here so there was some kind of like well this sort of felt contravariant because the direction changed that's the so you can imagine that as the j's and this is sort of covariant in the i's maybe I've just expressed to myself how to remember the direction okay so so that's

**[01:58:00–01:59:13]** p15 · §4.2 · `ques:ran` · 定义

So that's what we have. And so basically that's a category. So I guess, yeah, like, OK, this is some sort of monoidal category. And let me just briefly, I'll leave that diagram up. Yes, exactly. So this Rep(G∨)_Ran is symmetric monoidal in some naive sense. or by some naive construction and the sort of true Hecke symmetries state that this Rep(G∨)_Ran acts on this Sheaves-on-Bungie. So this is what I really have in mind by the Hecke action. This is the thing which recovers every other possible construction you could possibly give me. And it encodes sort of

**[01:59:13–01:59:49]** p15 · §4.2 · `ques:ran` · 定义

things like the way the commutativity constraint was constructed encodes many, many things. So if you ask me, if you give me something that might be a Hecke symmetry, it's encoded here, I claim. And this object, the way it's more refined than my more naive notions is really important for the discussion that will follow. Okay, let me leave it there. Thanks.

**[01:59:49–02:00:30]** p15 · §4.2 · 题外

I mean, it looks like too much. There are a lot of things which have trivial functions. Because you actually just desaturate it in a number of places. You put the boundary and then... energy. Say that? No, you don't need these very big powers, of course. You get essentially all functors component, all the height. Yes. Yeah, yeah, yeah. So, any, let me say it this way. There are very interesting Hecke functors that don't come from finite I's. There are, so, like, the great example is what's called the Beilinson spectral projector.

**[02:00:31–02:01:35]** p15 · §4.2 · 题外

This is sort of something which, like, anyway, we can talk about it after. There are interesting Hecke functors that don't come from any finite I and come from this whole category, but yeah, everything's built out of finite dimensional things. There exist such objects, but they have very global nature. I think this will be addressed by the very next thing I'll say, but we'll do it tomorrow, I guess. So it's again a very nice transition, but unfortunately my time's out.
