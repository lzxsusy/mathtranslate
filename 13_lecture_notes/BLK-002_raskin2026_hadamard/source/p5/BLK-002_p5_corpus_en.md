# Sam Raskin，Hadamard 讲座 2026（2026-03），几何 Langlands 的若干方面 · 第 5 讲（5/6）— 英文转写

全讲时长 02:14:04（8044 s）；本文件覆盖 00:00:00–01:30:44（第一段，90 分钟处切分；余下 01:30:44–02:14:04 次日续做）。
英文为 faster-whisper large-v3 转写 + `BLK-002_p5_fixes.tsv` 纠错后的结果，
口语未做书面化改写；黑板上写出的公式在文中按纯文本记号出现（`Bun_G`、`coeff_D`、`Rep(G∨)_Ran`…）。
逐块元数据（页码、节、锚点、资料卡）见 `alignment.jsonl`。


## §5.2 范畴化的几何 Langlands 等价

**[00:00:00–00:01:19]** p18 · §5.2 · 题外

How's it going, everyone? Any questions before we get into it? Could you tell more about the part where you said the derived Satake? Like how that's been seen with the derived Satake in the derived setting is encoded in the isomorphism, in AG, is that what you mentioned? Okay, what it's encoded in is the connection on AG. Okay. No, I won't say more about that, but I can give you references after the talk if you want. I can tell you what's available in the literature about that. Yeah, other questions? Okay. So today I want to start discussing the story in characteristic p.

**[00:01:25–00:02:47]** p18 · §5.2 · `thm:categorical-ultimate` · 引子

So in other words, my ground field K is going to be, well I guess over F_p, an algebraically closed field of characteristic p, and sheaves is going to essentially always mean Q̄ℓ sheaves, and maybe sometimes I'll write E for Q̄ℓ, like on the first day. It's not recursive, it's just that my notation's bad. My handwriting's bad. Okay, so maybe the main background piece of knowledge to have here is the following theorem. I guess I need some generalities on categories for a second.

**[00:02:48–00:04:02]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

So my derived categories are DG categories over this field E. So they're enriched over chain complexes over E that admit all small colimits. So they're, so to say, big DG categories. As you've noticed, I work with all modules, not just some of them. And these are presentable. and here there's this convenient tensor product due to Lurie I guess building on the earlier works of Dillon in this setup and so this makes this world of DG categories into a symmetric monoidal category and you can do lots and lots of sort of slightly funny looking games

**[00:04:02–00:04:29]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

The first time you see them, just based on the idea that this is a symmetric monoidal category. Sorry, Sam, a Q̄ℓ sheath is for you, by definition, a compactly generated category where the compact objects are the usual bounded wrapped category of constructible Q̄ℓ sheaths, or what is? Yes. Okay. So, let's say on affines. Yeah. On affines. Yeah. Okay, and then it's defined by descent.

**[00:04:29–00:05:09]** p18 · §5.2 · 题外

descent in general. For stacks, okay. Yeah. star descent. It doesn't matter. It doesn't matter. Yeah, because they're smooth stacks. No, because they're smooth covers. Okay. Yeah, that's right. Maybe I'll... It's possible I'll sort of repeat that later in the talk, depending on how the day goes. But yeah, that's right, so... Like, for example, the category of sheaves on the point is Q̄ℓ vector spaces. The category of Zℓ sheaves for me on the point is like Zℓ modules.

**[00:05:11–00:05:35]** p18 · §5.2 · `rem:proof` · 注

I've given one example, but in some sense it's already a non-trivial example because there's a question of would it be quasi-coh of Spec Zℓ or quasi-coh of spoof Zℓ, and I'm saying it's quasi-coh of Spec Zℓ. Essentially that answers all such possible questions. Qℓ sheaves are contained in the Zℓ sheaves and it's the only reasonable thing you can do that has that property.

**[00:05:35–00:06:04]** p18 · §5.2 · `rem:proof` · 构造

So things like ind-schemes, it should matter, right? Whether you use star or shriek. Yeah, and then of course I use shriek. Yeah, that's the whole motto in this business. But I'm not doing ind-schemes, I'm doing stacks. Okay, so like many people here know, you can discuss things like dualizability in the setup.

**[00:06:14–00:07:20]** p18 · §5.2 · `rem:proof` · 构造

Like in any monoidal category, I'm writing symmetric, but it doesn't matter. Well, it matters a little bit. It simplifies many things. You can just discuss dualizability here, and one of the main examples is that if C is compactly generated, so there's a corresponding kind of small category, then the corresponding dual category is the end category of the opposite category. So in the world of small categories, there's this nice operation of taking the opposite category, and in the world of big categories, the corresponding construction is called taking the dual category. So one good example of that to keep in mind is that if C is the category of A modules, then C dual, what this is telling you is it's the category of

**[00:07:20–00:08:31]** p18 · §5.2 · `rem:proof` · 构造

If it's the category of left modules over a ring, then the C-dual is the category of right modules over the ring. And, for example, in this setup, there's sort of a unit object, a.k.a. an A-bimodule, and this unit object is just given by the object A, thought of as a bimodule, so that's, so to say, the coevaluation for the pairing, and then there's this other operation going to vect. And so this sends a bimodule M to M tensor over A tensor AOP with A, which is also generally called Hochschild homology, Hochschild's chains of A with coefficients in this bimodule M.

**[00:08:34–00:09:40]** p18 · §5.2 · `rem:proof` · 构造

and so what this means is that given C which is dualisable and an endofunctor T from C to C you can form the trace of T which is a complex of vector spaces and explicitly you compute this just by sort of So this is what we call the coevaluation, the canonical, the sort of transpose of the identity. So to speak, you can think about things here as kind of like the difference between an endomorphism and just a matrix. This is kind of maybe the matrix.

**[00:09:40–00:10:22]** p18 · §5.2 · `rem:proof` · 注

So this was the matrix of the identity. This is the matrix of t. And then you apply this evaluation, which is just sort of summing along the diagonal to get down to vect. And now you have a functor from vect to vect, which is, by definition, it has to be tensoring with some vector space. And the one it is is tensoring with the trace of t.

**[00:10:25–00:11:42]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

In our setup, so we show the following. So this AGK RRV shows the following result. So the first thing is, so it's kind of an understanding of the duality theory for this Shv_Nilp. So Shv_Nilp, Bun_G. First of all, it satisfies a tensor product formula. So, in other words, if you tensor the category for G and for G, you get the category for G times G. Of course, you could do that for G and H, but I didn't. That's already a little bit surprising, right? Yeah, it's quite surprising. In general, for varieties like this, it would be far from being true. Yeah. Yeah. So, maybe...

**[00:11:44–00:12:52]** p18 · §5.2 · `thm:categorical-ultimate` · 注

A general motto I can put on the side here is that structurally, in some sense, Shv_Nilp behaves like these sheaves on a maybe smooth, proper variety. So that kind of has obvious meaning in the case of GM. like I don't know a um there there are many there there are many uh results in this category but I don't know like some uniform I mean they all they all have kind of similar proofs um uh uh but but it can be a I don't know um a significant point um but for example Shv_Nilp satisfies uh invariance under

**[00:12:52–00:13:48]** p18 · §5.2 · 题外

extension of the algebraically closed field. That's also not something which is kind of typical for any sort of elliptic. Nothing is obvious. Yeah. So you're saying not even wild ramification of any kind interferes. Yeah, that's, I mean, that's what the theorem says. So there's also, there's, Well, again, in the platonic ideal of this talk, we could get to a place where wild ramification does interfere, but not with these sorts of results. There's a theorem in characteristic zero, which is that every object of Shv_Nilp has regular singularities, so that's also consistent with what you're saying. It's also proved in this AGK-RRV series, again, using the same circle of ideas. Is that a series or a single long paper?

**[00:13:48–00:14:49]** p18 · §5.2 · `thm:categorical-ultimate` · 注

there's a single long paper and then there's two more papers which are maybe like yeah reasonable length by yeah the second thing but yeah that's exactly right so like what is this theorem saying concretely it's saying that If you take an object on the sheaves of Bun_G times Bun_G with the prescribed singular... Okay, what's the difference between these sorts of categories? So these are basically sheaves that can be resolved by box products of sheaves on the product. That's what this looks like explicitly. And so this is saying concretely that every sheaf on Bun_G times Bun_G with nilpotent times nilpotent singular support can be resolved by box products. That's like...

**[00:14:50–00:16:06]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

It's a subtle statement, and if you think seriously about these things, it fails in many analogous situations, but the theorem is that miraculously it works here. The second thing is that there exists a canonical self-duality of this category, Shv_Nilp, with coevaluation given by the formula Shv_Nilp and Bun_G, tensor, Shv_Nilp. By the way, maybe I can make one comment, at least for Dustin, about what kind of thing goes into this theorem. So one of the main structural results about this category, this is sort of the one place where we really, really, really use the description in terms of singular support and not this like Hecke kind of property that I said.

**[00:16:06–00:16:40]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

is the statement that this category is generated by taking skyscraper sheaves at K points in Bun_G, let's say shriek skyscraper sheaves, if you like those things, and then applying spectral projectors to them. What's that? So acting that is categorized? That generates, and so this kind of, in some sense, makes this theorem obvious, because if you take the K points here, those really are box products, and then you apply spectral projectors and you'll end inside of this.

**[00:16:40–00:18:24]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

the subcategory. Yeah. Sorry, can you replace bulk G by bulk H? Then it's still true, yeah. Then it works, yeah. Yeah, in fact, you can replace... Yeah, okay. So in addition, yeah, so the coevaluation is given as follows. You map this to sheaves on Bun_G, no control on the singular support, just by the usual tensor product of sheaves, which I write as tensor star because of my evaluation. Thank you. With evaluation given by tensor product, followed by compactly supported cohomology of Bun_G. In other words, the shriek pushed forward to the point. But we can also say what the evaluation is.

**[00:18:24–00:19:04]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

The coevaluation is I apply, I take delta shriek of the constant sheaf in sheaves on bun G times bun G. Here there's an embedding, and I said before that there's an embedding with a right adjoint, which is given by, or the embedding has a right adjoint, and this is given by an explicit Hecke functor.

**[00:19:11–00:20:30]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

and this goes into this sheaves nilp times nilp on Bun_G and then I'm going to send that to this object which is embedding take the right adjoint of the embedding and apply it to this constant sheaf so in other words it's kind of you confused me but this sheaves nilp cross nilp Bun_G yeah um Again, part of the point being that this really lies inside of the tensor product. And let me just say out loud that there's an important point here, which is that when you do this right adjoint to the embedding, so that's some kind of spectral projector, that's some sort of explicit Hecke functor for Bun_G times Bun_G, but you're also free to do the corresponding Hecke functor along either factor, and you'll get the same object. So this is...

**[00:20:33–00:21:07]** p18 · §5.2 · 题外

For some purposes, a not cost-effective description of the object. Yeah, so let me just also kind of make a remark. Did you say a not cost-effective description or a cost-effective description? Not completely cost-effective. I could have put Nilp along one factor and not the other, applied the right adjoint, and I would actually get the same object. Oh, okay, so that's a more cost-effective description.

**[00:21:07–00:22:08]** p18 · §5.2 · `rem:proof` · 注

that's more cost effective, yeah so usually sheaves on some kind of reasonable stack or sheaves with some singular support on Y is a, so to say, Verdier self-dual with pairing which is very similar but it sends a pair of sheaves F and G to the cohomology of Y with coefficients in the Shriek tensor product of these two sheaves. So here, let me just remind that this is the diagonal pullback of the box product, whereas the star tensor product is the usual tensor product of sheaves. And so here, so this is sort of, this is, if you think,

**[00:22:08–00:22:58]** p18 · §5.2 · `rem:proof` · 注

So I was saying that this duality for categories exchanges kind of, at the level of small categories, it's just some contravariant, well, a self-duality is a contravariant equivalence between the small category and its opposite, well, that's a, okay, it's an equivalence between the small category and its opposite, instead of double negative, and That's what Verdier duality is, and if you unwind the way Verdier duality works, it's given by this pairing, which is star cohomology and the Schriek tensor product. And then there's this sort of funny feature of Shv_Nilp, which is that you can also take the star tensor product and the Schriek cohomology, and that actually is a well-behaved operation here, and yields the...

**[00:22:58–00:23:30]** p18 · §5.2 · 题外

actually yields a self-duality, which again is related to this model on top. I would have thought that usually also that is a self-duality. No. Well, I don't know. She's on a locally compact house for a space, that's true. Yeah. Okay. So what context exactly are you talking about here? I'm talking about a tall sheaves. A tall sheaves. Yeah. So you're saying in a tall sheaves it's not true that variability is implemented by the shriek pushforward of the star tensor product?

**[00:23:30–00:24:31]** p18 · §5.2 · 题外

That's correct. Yeah, it's implemented by the star pushforward of the Shriek tensor product. I mean... In principle, two things should be equivalent, but I've already dwelled. I mean, okay, this is just a side comment, but concretely I'm just saying the following, like, what's the Verdier dual? It's sort of the universal thing that receives a map like this. This is sort of the characterising.

**[00:24:31–00:26:02]** p18 · §5.2 · `rem:proof` · 构造

feature of it, which by duality is the same as kind of having a characterising map like this. And in general, if you have some DG category and it's dual, and you have some kind of compact object in C, and there's kind of some kind of abstract notion of D, the abstract notion of Verdier duality, let me just put this here, where I convert my compact object into an object here, And if you sort of think the way this works, this maps to the unit object inside of C tensor C check. The coevaluation maybe is what we've been calling it. That's the direction it goes in. So this is the coevaluation in the context of Verdier duality specifically. It's just, I don't know, somehow, like for me in the Betty context, the fact that you're saying it's closely related to the fact that it's like not a compactly generated category that you're talking about for that duality.

**[00:26:02–00:27:29]** p18 · §5.2 · `rem:proof` · 注

So it's a little... Dualizability will preserve sheaves that are constructible with respect to a reasonable stratification. Okay, let's just... Okay. Okay, so... So then there's a sort of, I think, important theorem from this business, which is that... Oh, I need to say slightly more words. Now let's suppose that my field is... F̄_q, and my x is defined over F_q. So in this case, let me recall that if you have some kind of stack over F_q, this carries a Frobenius endomorphism, just like all stacks over F_q do, and then this gives rise by base change.

**[00:27:31–00:29:04]** p18 · §5.2 · `rem:concrete` · 构造

to the geometric Frobenius from Y, which is by definition Y0 base change from F_q to F_q bar to itself. So this is the map which looks like raising to the Qth power in terms of raising each coordinate to the Qth power in coordinates. And this Y of F_q is going to be the fixed points under Frobenius. Let me just put phi. There's a theorem which is that there exists a canonical isomorphism from the trace of this Frobenius map, so you can normalise it however you like, for Bun_G, acting on this category of sheaves with nilpotent singular support. I wrote it differently over there. I wrote trace sub c.

**[00:29:16–00:30:00]** p18 · §5.2 · `rem:concrete` · 定理

There's just a canonical equivalence between this trace and the space of functions with finite support on G of F_q. So here I'm cheating slightly and writing the F_q-points. Well, this descends over F_q, and that's what I mean. And these are Q̄ℓ-valued functions.

**[00:30:05–00:31:09]** p18 · §5.2 · 题外

What's the story with the, this is a stack, so there are state levels or groups, but can you remind me of the structure of the F_q-points? Yeah, if you take BG, for example, then the Lang's isogeny says that the F_q-points of that are B of G of F_q. Okay, so that's why the Hochschild homology, there's no Hochschild homology in this statement because you've got characteristic zero coefficients. That's correct. I mean, in principle, you should, I mean, I didn't say anything about no Hochschild homology, but in fact, in particular, yeah, you've anticipated a remark I didn't make yet, which is, in particular, there's no

**[00:31:10–00:32:15]** p18 · §5.2 · `rem:concrete` · 注

Or you could say it was absorbed here. Did I say that? Yeah, yeah. OK. So if you worked with modular coefficients, I would expect this to work by just, I hope, more or less the same argument with some suitable refinements and dealing with many significant issues along the way, but that here you would have compactly supported cohomology. set. I mean, that's sort of what actually this whole thing naturally produces. The basic idea... Okay, so there's maybe, let me comment about two things about this. So, in the general trace formalism, if you're given some object F inside of C, which is compact, plus a self-map

**[00:32:15–00:33:26]** p18 · §5.2 · `rem:concrete` · 构造

from F to T of F, you, maybe slightly more convenient to put, you obtain a point which is called the class of F, or the trace, let me call it, the trace of alpha, which is the point inside of the trace of T. So here, this is a complex of vector spaces, but any complex of vector spaces has kind of an underlying, so to say, set, which only involves the truncation to degrees less than or equal to zero, the connective part of the complex. Or you could say this is a map from E into the trace.

**[00:33:27–00:34:40]** p18 · §5.2 · `rem:concrete` · 定理

So this is sort of the way these traces are designed, and so in our setup, you should think that this is given the sense of a sheaf on Bun_G, and this is with nilpotent singular support, to the corresponding function. So there's this idea of Grothendieck, that if you have a Wey sheaf on a variety that's a sheaf with an isomorphism to its Frobenius pullback, then there's a corresponding function which is obtained by taking traces of Frobenius, and this is supposed to be a kind of categorical enhancement of that, except it's not some general geometry. It's very particular to this situation of sheaves with nilpotent singular support. I think it would be very interesting to find.

**[00:34:40–00:35:49]** p18 · §5.2 · `rem:concrete` · 注

other situations in which this phenomenon holds, but so far I don't know any. Second remark is that basically if you sort of ignored this sort of right adjoint to the embedding above, the statement would be kind of obvious. So I'm saying if you just kind of Try to compute the trace by this diagram. So here you'd get delta shriek of the constant sheaf, then you'd be pulling it back along Frobenius, so you would get the pushforward of the constant sheaf along the graph of Frobenius, and then you would do this evaluation, and that would, by base change, exactly be producing the compactly supported cohomology of the F_q-points, which, as Dustin says, is just another name for the compactly supported functions.

**[00:35:49–00:37:04]** p18 · §5.2 · `rem:concrete` · 注

and the problem is that that wasn't the coevaluation. There's this right adjoint to the embedding and so kind of the gap between this naive calculation or maybe let's say manipulation and the true one is handled using a theorem of Kang-Zhui, that the cohomology of Shtukas are locally constant, which are locally constant sheaves along the curve, which is itself proved kind of ultimately using manipulations with Lafforgue's excursion operators. So in other words, there's arithmetic input in some form that goes into the proof of this theorem. And what is the nature of the arithmetic input?

**[00:37:04–00:37:34]** p18 · §5.2 · 题外

Is it weights, or is it... It's not weights, it was kind of the statement I just said, which is that... So the thing we need is that if you take... Okay, if you're given a bunch of representations of the group, there's something which is called the cohomology of Shtuka's attached to this data, so that's some sheaf on x to the i, where i was the indexing set, and the input that we need is that those sheaves are locally concentrated. Yeah, I got it, but what's the...

**[00:37:34–00:38:21]** p18 · §5.2 · `rem:proof` · 注

How do you prove that? I mean, I guess there's a question of what's arithmetic or not arithmetic, but kind of... And also I think that there's an interesting question about whether one could rearrange the order of things, but what you're supposed to think is that those... Those Shtuka cohomologies themselves, for what it's worth, are the traces of Hecke operators, indexed by the same data, composed with Frobenius. So I would have thought it was a geometric thing, the fact that it kind of corresponds to the fact that the Hecke operators are locally constantly varied at points. Yeah, I don't know how to... You don't know a formal argument like that. I don't know a formal argument like that, that's right, yeah.

**[00:38:21–00:39:16]** p18 · §5.2 · `rem:proof` · 注

But you share the same field? I share the same field. Okay. I think, I mean, this was sort of conjectured for a while before that. But the input is kind of about the combinatorial structure of these Shtuka cohomologies. Well, like, Vincent Lafforgue and then... Song Jue managed to prove many things that you would kind of expect from those sorts of naive heuristics, but they take some work with these excursion operators, like finiteness properties of these cohomologies and different things. And you can't yet recover their workplace entries and provenience. So a posteriori, we recover all of their work, but it goes through this theorem. So if you blackbox this theorem, then there's a nice telling of the entire story.

**[00:39:16–00:40:19]** p18 · §5.2 · 题外

but it's not actually from first principles because of that input. Other questions? Can you recall me how to get the element trace alpha? Sure! Let me do it on sideboard just for psychological reasons. So the first thing is that if you're given two functors, not necessarily adjoint, or it could just sort of be a bunch of functors indexed on a circle, then the trace of, if I get this right, as T is actually canonically isomorphic to the trace on TS, and like one way, just for what it's worth, what you can calculate is that

**[00:40:22–00:40:52]** p18 · §5.2 · `rem:proof` · 构造

Okay, is it a believable statement? Yeah. Okay, great. So then, once you have that, the general setup goes as follows. So suppose you have a functor, let me call it F now, from C to D, and suppose it has a right adjoint, but it's a right adjoint in sort of the world I'm working in, which is categories with colimits, so I assume the right adjoint commutes with colimits also.

**[00:40:53–00:41:23]** p18 · §5.2 · `rem:proof` · 构造

And suppose that C carries an endofunctor T and D carries an endofunctor S. Sorry for the inconsistent notation. And let me just suppose that these are intertwined by F and G, although I'll get the direction correct. OK, let's imagine for a second they're intertwined, and then I'll get the direction correct as we go along. So in this case, I claim that there's an induced map from the trace of T.

**[00:41:23–00:42:28]** p18 · §5.2 · `rem:proof` · 构造

to the trace of S. So this is a construction. I'll give this map. And what is it? So just by functoriality, this maps to the trace of T, and then I first do F, and then do G. Let me just... Yeah, that seems like it'll work. And now this is... the same as the trace if I do FTG by this cyclicity of traces and so yeah now I'll get my data right so I want FT to map to what S should go here and then F goes here so I want this to map to the trace of SFG so that's my that's my intertwining property and and now this maps

**[00:42:28–00:43:01]** p18 · §5.2 · `rem:proof` · 注

because FG maps to the unit, to the trace of S. So this is the sort of basic functoriality of traces. And let's see, who knows which, this is probably an endofunctor of, yeah, of D. This is the basic functoriality of traces. And now the idea is that if you have a compact object, and so you're mapping from fact into, okay, let me call it D just to be slightly consistent. No, C.

**[00:43:01–00:44:20]** p18 · §5.2 · `rem:proof` · 构造

so if this object is compact that's the same as this functor admitting a right adjoint and then what I'm going to do is equip this with the endofunctor that's the identity in this case the trace I get is E in this case I have this endofunctor T and this theta of the lax natural transformation so this was my functor F and I had F and then the identity so that's just So I don't know if this is maybe eta. No, it was alpha before. Then this map alpha just amounts to a map like this. That's the sort of natural transformation that I want, up to the hugely inconsistent notation. Sorry. But yeah. So yeah. Trace of identity for fact to the trace of over here. So how about non-compact objects? For example, non-compact ratio.

**[00:44:21–00:45:17]** p18 · §5.2 · 题外

They don't, yeah, they don't, well, so for example, if you took the constant sheaf, it doesn't give you a function with finite support. So, yeah, there's something, it doesn't fall into the formalism. So, it's very, very related to what we were discussing yesterday, just privately. I mean, you know, this is a theorem. The trace of the endofunctor is compactly supported functions, specifically. And that, if you think about what compact objects on Bun_G are, they're all shriek extended from some quasi-compact open. And when you do this shriek extension, that tells you that the corresponding function has support only in that quasi-compact open, which corresponds to a finite set.

**[00:45:18–00:46:55]** p18 · §5.2 · `thm:LG` · 引子

So there's some parallel between that compact support and the actual compact objects on Bun_G, which I think is kind of cool. Other questions? Okay, so I guess I want to discuss the sort of spectral counterpart now, which is more straightforward. So... Okay, so this... So... For X defined over F_q as before, again, I have this Frobenius map from X to X, and this gives rise to a Frobenius map, I don't know, call it FROB, from LocSys_restricted of X to LocSys_restricted of X, which is actually an isomorphism.

**[00:46:57–00:48:12]** p18 · §5.2 · `thm:LG` · 构造

because pullback along this map is an isomorphism for the category of étale sheaves. Yes, I defined it in the first lecture. No, it's all good. Okay, let me say one more word. You should think of it as just the stack of local systems on this geometric curve X. But it has many connected components. That's the only thing. Ah, this thing. Yeah, yeah, yeah. But you didn't say which components. But there's nothing other than restricted in this context, right? Right. If you were over C, there would be another option. But here you can only do restricted. Right. Yeah. But what was the definition of Alice?

**[00:48:12–00:49:21]** p18 · §5.2 · `thm:LG` · 定义

Let me answer that in just one moment, okay? Yeah. I'll just finish the thought. So in this context, we define the stack of arithmetic local systems to be the Frobenius fixed points inside of this LocSys_restricted. And so this is equal to the stack of restricted local systems plus an isomorphism with their Frobenius twist. And this is also sort of, you can roughly think of this as the stack of representations of the Weil group of x into this G∨ of Q̄ℓ. Yeah, it's exactly that. But I guess maybe this is a difference between the two of us. For me, this isn't quite a formula S-points points.

**[00:49:22–00:50:32]** p18 · §5.2 · 题外

Oh, because you don't buy condensed stuff? It's not that I don't buy condensed stuff. It's just in this particular context, it's not the language I use for it. Yeah, so just a quick reminder is that if you have S mapping to spec A, Then the definition was that a map from S, well, maybe let me just say it in general, if S is a test scheme, then a map from S into this LocSys_{G∨} restricted was by definition the same thing as a functor from rep G∨ into this category called lisse sheaves on X, tensor, quasi-coh of S.

**[00:50:32–00:52:24]** p18 · §5.2 · `thm:LG` · 定义

So this was supposed to be symmetric monoidal, and then there was this just silly condition that it should be right, t-exact. And this LocSys_arith is similar, but you should use these sort of lisse sheaves on x instead, which are the data of lisse sheaves plus the data of an isomorphism with the Frobenius pullbacks, which is the category of continuous representations of a group of X. Did that answer your question? Yep. So there are some general formulas here that are sort of easy. So if Y is a sufficiently nice stack with an endomorphism

**[00:52:25–00:53:28]** p18 · §5.2 · `thm:LG` · 定理

and let's say this is over my field E then the trace of phi upper star acting on the category of quasi-coherent sheaves on Y turns out to be the space of functions on the fixed points of Y maybe it looks a little bit intimidating or something but you just do the manipulation I guess this quasi-co of Y Actually, we wrote it before. The quasi-coh of Y is self-dual, where the evaluation is tensoring two sheaves and taking global sections, and then delta lower star of O is the coh unit, and so if you just kind of run the commutative diagram and do base change, you get this statement. And similarly, if you compute the trace on IndCoh, and here the natural functor is upper shriek, then this is actually global sections of the fixed points with coefficients in its dualising sheaf.

**[00:53:29–00:55:09]** p18 · §5.2 · `thm:LG` · 定理

So it turns out, so this is due to Beraldo, Lin, and Reeves, that if you take this functor from IndCoh-Nilp on LocSys_restricted to itself, this gives rise to an isomorphism on Frobenius traces. You end up with the following, so restricted geometric Langlands over F̄_q then implies that the space of unramified automorphic forms is actually isomorphic to global sections of the stack of arithmetic local systems with coefficients in its dualising sheaf.

**[00:55:10–00:56:14]** p18 · §5.2 · `thm:LG` · 注

Let me make a remark. So if you take, I mean, this is just a weird way of thinking about it, but this embedding gives rise under these Frobenius traces to a map, really O, let me just say it at the level of sheaves, from this stack O to omega, which you should think of as almost an isomorphism. And then what you're supposed to think is that kind of like the naive statement of arithmetic Langlands might say that some sort of space of automorphic functions is the same as as I mean if you thought like eigenfunctions are the same as some kinds of local systems maybe semi-simple local systems then you might think that

**[00:56:14–00:57:01]** p18 · §5.2 · `rem:concrete` · 注

that actual automorphic forms are something like functions on the space of arithmetic local systems, on the space of Langlands parameters. And those kinds of things, always there's a little bit of devil in the details, and you should think that the difference between O and omega is expressing the subtleties of the Langlands program, which I'm hoping we'll discuss more tomorrow.

**[00:57:01–00:58:19]** p18 · §5.2 · `rem:concrete` · 注

Dennis always likes to say that if you ask a caveman what the Langlands program says, it would say, the caveman would say that automorphic forms are the same as functions on LocSys_arith. Yeah, and I guess I also, okay, I want to mention a couple things. So first of all, I think that Xinwen Zhu conjectured this independently and by related but different reasoning came up with the same thing but I think that this assertion that the isomorphism comes from is secondary to geometric Langlands is you know something in our work and the other thing I want to say is that

**[00:58:20–00:59:18]** p18 · §5.2 · `rem:concrete` · 注

For me, there's always kind of a big mystery of what does Global Langlands actually say? Maybe it's like a heretical thing to say on camera. But the usual assertions of Global Langlands, especially for general reductive groups, are You have the feeling that something's missing, always. There should be a statement which works one group at a time, for example, rather than working with functoriality, and also what you really want to be describing is not an abstract automorphic representation, which is the kind of thing, like an abstract representation of the adele group that is automorphic. That's somehow the only thing that you can probe.

**[00:59:18–01:00:31]** p18 · §5.2 · `rem:concrete` · 注

using local Langlands, but it's not what you want. What you want is an actual sub-representation of automorphic forms or even better is just to describe the space of automorphic forms itself. And so this is a conjecture that has that virtue. Okay, and so now I want to discuss Okay, questions? So now, from this point of view, given a closed Q̄ℓ point of the LS algorithm, you get, thanks to this dualising sheaf, you get a map of Q̄ℓ to that little space, and that was, that gives you the corresponding automorphic form. So, you have to be a little, yeah, there's many, many subtleties, right?

**[01:00:32–01:01:49]** p18 · §5.2 · `rem:concrete` · 注

So the place that that kind of logic works really well is if you have an isolated point of locus where this holds, which is kind of automatic at those sorts of isolated points. But the point is there's some covariance, contravariance stuff that's happening. So usually if you just have a point of locus, or if you have a point of a stack you don't get like a you're trying to take the delta function at that point right which doesn't really make good sense in algebraic geometry if you have a one-dimensional variety or higher dimensional it's not a point but but that's sort of related to the idea again that if you have like a reducible local system if you have a reducible local system like let's say you have a semi-simple local system you would expect that

**[01:01:49–01:02:20]** p18 · §5.2 · 题外

The corresponding, like, maybe function, if there were such a thing, to be given by some kind of Eisenstein series, which wouldn't have compact support. Ah. Ah. I see, I see, I see. So let's say we take an isolated point in this. Yeah. So then it still might have a stabiliser. So then you're getting that... So then you have some... Okay, the stock of your omega at that point is just...

**[01:02:20–01:02:50]** p18 · §5.2 · `rem:concrete` · 注

scalars. But then there is some action of a big group action that has to be trivial or what? Am I confusing myself? You're confusing yourself. I mean, again, I have characteristic zero coefficients here, so that stabiliser is going to be like a finite group. It's not going to change anything. Stabiliser is a finite group. So you're taking functions on the classifying stack of a finite group. Right. Am I taking that? Yeah.

**[01:02:50–01:03:53]** p18 · §5.2 · `rem:concrete` · 注

Okay, right, so the action is trivial and you're not really seeing, the group isn't really playing any role. It's not playing any role here. Right, okay. Irreducible local systems are isolated. Sorry, but then for every such isolated point you are getting a canonical direct sum and one-dimensional direct sum and a... On the right-hand side, and therefore the left-hand side. Yes. Okay. And this is the Hecke eigensheaf. No, eigensheaf, eigen-function. Yeah. Yeah, exactly. Right. Yeah. Is there a local-global compatibility statement? Steeper to raise big ones. Absolutely. So this has an action.

**[01:03:53–01:04:23]** p18 · §5.2 · `rem:concrete` · 构造

of what's called the excursion algebra. So this was defined by Vincent Lafforgue. So it's some kind of... It receives a map from the Hecke algebra, the tensor product of all the spherical Hecke algebras. One convenient way to think about what it is, you can take this as a definition, is it's just the space of global functions on LocSys_arith with coefficients in O. And this side obviously has an action of that excursion algebra of global functions.

**[01:04:23–01:05:23]** p18 · §5.2 · `rem:concrete` · 构造

And this isomorphism is equivariant for that action, kind of just by the way, like here, this action ultimately comes from the fact that QCoh(LocSys_restricted) acts on Shv_Nilp on Bun_G. So you can sort of extract this all from the trace formalism very directly. So that's some incarnation of the idea of like Hecke functors acting on sheaves on Bun_G, and the way Vincent Lafforgue constructed the excursion algebra was using this geometric Satake and things. Does that answer your question? Yeah, but here everything's unramified.

**[01:05:25–01:05:54]** p18 · §5.2 · `rem:concrete` · 注

So there should be a more sophisticated setup, and it should be that local global compatibility is built in to the way things are ultimately done, one hopes, but that's all. But here, the only local global compatibility you can really say is about just the spherical Hecke algebra at every point, or this refinement to the excursion algebra.

**[01:05:57–01:07:05]** p18 · §5.2 · 题外

No, the only local global compatibility you can say is about the spherical Hecke algebra at a point. Other questions? Okay, so now I want some partial progress on GLC in the restricted, well, in characteristic p. So this is all with Dennis. I guess I'm supposed to write his last name.

**[01:07:11–01:08:33]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

And so the idea is that, well, so let me say a little bit what the idea is. So suppose K is a field, is an algebraically closed field of characteristic p. So in this case, you can deform to a characteristic 0. Let me say the ring of Witt vectors I'll call R0. So I'll just remind that Witt vectors for F_p is Z_p and in general it's the ring of Witt vectors for an algebraically closed field plays a similar role as Z_p plays to F_p. And let me take K_0 to be the field of fractions of R_0 and then I'll take K to equal the algebraic closure.

**[01:08:33–01:10:10]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

of K0. And let's say I take R to equal the ring of integers. So general theory, well, so deformation theory, there's a standard lovely fact in deformation theory, which says that this X, which we all write as XK sometimes, deforms. to a smooth projective curve over R, or R0, or you could just apply the same argument to R. So this is sort of just a, if you think about this in terms of moduli spaces, this is just the fact that the moduli space of curves is smooth. It's that same plus formal smoothness.

**[01:10:10–01:11:20]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

and then there's this category of lisse sheaves you can form on XR and this has a restriction functor to lisse sheaves on XK and it also has a restriction functor to lisse sheaves on this curve in characteristic zero yeah, maybe I should emphasise that this is a characteristic zero field. And the theory, so Grothendieck's theory of specialisation tells you that there's actually an equivalence, that this restriction functor here is an equivalence of categories. So in particular, we yeah, and okay, it tells you that this is

**[01:11:20–01:12:52]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

restriction, and it tells you that this is fully faithful. So just more naively, this is basically telling you that the étale fundamental group of the curve and characteristic zero surjects onto the étale fundamental group of the curve and characteristic p, and moreover, it's saying that if you take a local system What this fully faithfulness is telling you is that if you take a local system in characteristic p, you can send it off into characteristic 0, and then you can compare the cohomology of both of those local systems, and you get the same answer. That's what the fully faithfulness amounts to. Questions about that? And I guess let me even comment that the

**[01:12:53–01:14:09]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

like the essential image of this functor is is even just like a summand of this category it's basically you see like you get exactly I don't know what to say so the corollary actually this discussion is that if you take this stack of local systems for x in in characteristic p, this sits inside of the stack of local systems in characteristic zero, and moreover, the left-hand side is equal to a disjoint union, it's a clopen, it's a disjoint union of connected components of the right-hand side.

**[01:14:14–01:15:46]** p18 · §5.2 · `thm:categorical-ultimate` · 注

yeah and maybe just for people who haven't thought about this before there is like a sort of significant difference between these two things you see it like well at the level of wild ramification for example so sort of if you think about the homology with like F_p coefficients for example perfectly allowed in this setup that definitely gives you different ℓ-adic local systems then Then this will give you the p-torsion in the Jacobian, which has rank 2g in this case, and this will give you the p-torsion in the Jacobian also, and that will not give you a group of dimension 2g. Yeah, so all of this suggests that the characteristic p-theory ought to all be contained inside of the characteristic zero theory.

**[01:15:51–01:16:27]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

So now let's suppose that Y is a stack that lives over this ring R0. I'll write this. So there's a construction of a certain functor, so we call it specialisation. Let's write it like this. And so this goes from sheaves on this Yk to sheaves on Y little k. And this is essentially nearby cycles.

**[01:16:39–01:17:15]** p18 · §5.2 · 题外

Dustin, how much detail would you like on the construction of this functor? Me? Yeah. You're just a test. You speak enough that you get to... Okay, how much detail would people like about the construction of this? I just trust you to actually give an answer to that. Okay, but I'm just one person. I'm loud now. I know, that's the great thing. Okay, let me say the words out loud, and then we'll...

**[01:17:15–01:17:46]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

Let's see what the problem is. Okay, so if I were working, so this K is in sort of infinite order extension, right? It's something like, so to say, F̄_p, right? So over any individual finite extension, I would say it's really just nearby cycles. That's the functor I'm talking about. If I replace K by any finite extension of K_0, then what I would want to talk about is the functor of nearby cycles.

**[01:17:46–01:18:13]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

The slightly wrong statement would be that this functor is built directly from the nearby cycles functors for each of the finite extensions. That's not exactly true, but slightly for the reason that Dustin was asking earlier about... Oh, it's also because you were asking about the definition of ℓ-adic sheaves. That's what I also had in mind.

**[01:18:13–01:18:43]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

That's not exactly true. So what's exactly true is that at the level of sheaves with finite coefficients, this category is really the direct limit over all of the finite extensions of K0 inside of K. And so then you get a functor directly via nearby cycles, and then you play the usual game of building from finite coefficients into characteristic zero coefficients from there. That's the construction.

**[01:18:43–01:20:08]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

So, um... But in that finite coefficient case, you can't just say that it's push and pull. Push to y, r, and pull back to y, k. That's not quite what nearby cycles is, right? But k is algebraically closed, so it's... Yeah, yeah, that's right. So, yeah, you could construct this directly by doing j lower star to this y, r. and then doing I upper star. Okay, and in the finite coefficient case, that's just that? Yeah, in fact, in the infinite, yeah. Even in the Q of R case? Even in the Q of R case, yeah. I'm basically just trying to avoid... Okay, okay. But that's much simpler than what you usually have to do with nearby cycles. Yeah. So why not just say it? Yeah.

**[01:20:08–01:21:18]** p18 · §5.2 · `thm:categorical-ultimate` · 注

I mean, the reason nearby cycles is usually so complicated is because you basically do go up to the algebraic closure and then go back down. Yeah. But you're starting with the algebraic closure. Yeah, yeah, yeah. No, I mean, it's fair. Basically, I'm much more prone to make mistakes in the world of, like, this YR over R dealing with sheaves there and so like what I know very well is the theory of constructible sheaves in the in the new étale setting and so on so you like to reduce to that yeah where there's more literature yeah there's okay literature here it's just like you know have more familiarity with it so the

**[01:21:19–01:23:09]** p18 · §5.2 · `thm:categorical-ultimate` · 注

Yeah, so this specialisation functor behaves just like nearby cycles. So it's t-exact. It commutes with a Verdier duality. It has various natural transformations. Yeah, like if you pull back and then do nearby cycles, that receives a map from nearby cycles of the pullback. Well, depending on what you mean by pullback. So in this setup, we can consider this specialisation functor from sheaves on Bun_G over this field K to sheaves on Bun_G over the small field K. And so this has

**[01:23:09–01:24:50]** p18 · §5.2 · `thm:action-factors` · 定理

various nice properties so for example it commutes with Hecke functors in a suitable sense so this is just the idea that Satake sheaves are sort of going to be well there's this phrase universally locally acyclic aka ULA so just the picture is well you can think about Hecke functors essentially pullback along some kind of vibration followed by a proper pushforward and so each of those are going to commute with nearby cycles and then along these lines well, or sort of actually just not even along these lines, let me say as a consequence this specialisation functor sends Shv_Nilp characteristic zero to the subcategory

**[01:24:50–01:26:12]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

sheaves, nilp, characteristic p. And then, let me make maybe one, just, yeah, so, why is it a consequence? So there was a, I think I didn't, write this formula on the board but there I said before that there's this sort of characterization of sheaves nilp using Hecke functors and so one version of that is that I forget if I wrote the formula on the board or not but sheaves nilp it's exactly the category of sheaves on Bun_G with the property that if you apply this Hecke functor then this lies

**[01:26:12–01:27:07]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

in this category of sheaves on Bun_G, tensor these sheaves on X inside of sheaves on Bun_G times X. Let me make maybe... Yeah, of little k. There's always this mild condition on it. So it's bigger than n for GL_N. And you're using this theory of singular support for LLX using characters to P? Yes. Well, yeah. I mean, I sort of made this remark that you mostly should, like, we put it primary in the definition, but this characterization covers most of the theorems, but it's hard to prove things like that Künneth formula I wrote before, except using the actual theory of singular support.

**[01:27:07–01:28:05]** p18 · §5.2 · `rem:concrete` · 注

but for but like if you're trying to to learn the the stuff uh for real i would say it's it's very help like 99 of the proofs in the subject go by like first translating into this formulation of the proofs of like serious things go by um translating into this formulation and then proceeding so this formula this equality it does it does it hold for all times or just Mildly large primes Mildly large primes, yeah Yep Otherwise, I'm sure that for small primes this is the better category to be considering I just don't know things like that it's invariant under extension of the algebraically closed field, for example Those are the kinds of things you would want to be able to answer

**[01:28:10–01:29:10]** p18 · §5.2 · `thm:categorical-ultimate` · 注

So, but in general, like, there are more of these sheaves over K than small k. Yeah. Is that what you mean? It's compatible with Hecke functors? Well, the Hecke functors, so what I mean is, like, suppose you fix a representation, for example, so that you can map sheaves on Bun_G, so I'm not saying anything about the local systems right now, but I map the sheave on Bun_G in characteristic zero to to a Bun_G times the curve in characteristic zero. Then I can apply specialisation to get down to characteristic p, and that's the same as if I first apply specialisation and then the Hecke functor. Okay, but now if I know it has nilpotent support over K, then I know it's given by tensor with a lisse sheaf over X_K, but then it's not clear where it comes from, small k, lisse sheaf over.

**[01:29:13–01:30:44]** p18 · §5.2 · `thm:categorical-ultimate` · 注

So let me, yeah, let me, I was about to say this, so let me address this for a second. So let me put an additional little variable here. But then I'm going to restrict it from locus in characteristic 0 to locus in characteristic p. So yeah. So let's... Let's say I just only want to work with the category of sheaves whose Satake eigenvalues come from characteristic p. That's the only thing that's relevant. And so now what the theorem says is a few things. So the first is that this specialisation functor that I wrote there maps as a quotient into the
