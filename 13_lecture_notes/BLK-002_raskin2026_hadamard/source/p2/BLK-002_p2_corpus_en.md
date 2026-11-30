# Sam Raskin，Hadamard 讲座 2026（2026-03），几何 Langlands 的若干方面 · 第 2 讲（2/6）— 英文转写

全讲时长 01:47:46（6466 s）；本文件覆盖 00:00:00–01:47:38。
英文为 faster-whisper large-v3 转写 + `BLK-002_p2_fixes.tsv` 纠错后的结果，
口语未做书面化改写；黑板上写出的公式在文中按纯文本记号出现（`Bun_G`、`coeff_D`、`Rep(G∨)_Ran`…）。
逐块元数据（页码、节、锚点、资料卡）见 `alignment.jsonl`。


## §1.1 层论

**[00:00:00–00:01:12]** p3 · §1.1 · `sec:1.1` · 引子

Thanks everyone for coming back. So yeah, I wanted to continue with the discussion of sort of the setup of the Geometric Langlands program. First, any questions before I start in on it? Do you recall what we talked about yesterday? Yes, because some people weren't here. I will recall some of what we talked about yesterday. But some of what we talked about yesterday was kind of technical, and I'm not going to recall it. Okay, so what happened last time, so we sort of discussed the three settings I want to discuss in these lectures for a global unramified geometric Langlands correspondence.

**[00:01:12–00:02:19]** p3 · §1.1 · `sec:1.1` · 引子

D-modules is our category of sheaves. Next was the Betti world, where sort of, sometimes I write this as all sheaves, or maybe all sheaves with nilpotent singular support, is the category of sheaves. So these are just sort of sheaves for the complex topology. And the last was the Aytal world, where just... I don't know. étale sheaves are sheaves, but usually I just call them sheaves. And then we introduced the Hecke symmetries at the end of the talk. And so again, briefly, the sort of naive setup would be that you say that for every x and x and every


## §4.1 Hecke 函子

**[00:02:19–00:03:20]** p12 · §4.1 · `def:hecke-functor` · 引子

representation of G∨, then you get this corresponding Hecke functor from sheaves on bun G to sheaves on bun G, so to say, in any of the settings above. And if you have an n-tuple of points and representations indexed by the same points, then you get sort of some kind of thing you can compose. So this is sort of the composition and the order doesn't matter. So this is some kind of endofunctor. And these kind of compose in a certain way where if the points are distinct, there's nothing you can say. But if the points are together, then you can sort of collapse two representations into their tensor product.

**[00:03:20–00:03:51]** p12 · §4.1 · `def:hecke-functor` · 引子

And I also said that you can sort of take a construction like this, you could weight it by a constructable sheaf, so to say, in the variables x1 up to xn, or just any sheaf in the variables x1 up to xn, and then kind of integrate that out. And so there's this sort of souped-up version, which was that there was some kind of source category, which we called RepGCheckRun, and this acted on sheaves on G.


## §5.2 范畴化的几何 Langlands 等价

**[00:03:54–00:05:27]** p18 · §5.2 · 题外

And so this is the place I wanted to start the discussion today. So, questions? Was that a sufficient recap? Okay, so now I want to start discussing spectral actions. Okay, so in any of these contexts, so remember I had spaces of local systems for each of these. I have a symmetric monoidal functor that plays an important role, which we call locspec. And this, just because the notation in the subject has to be really off-putting all the time.

**[00:05:28–00:06:47]** p18 · §5.2 · `sec:5.2` · 定义

And so this look spec goes from rep gcheck run into this category of quasi-coherent sheaves on look sys, well, gcheck. So far, it's not really anything about the dual group. And this is sort of question mark. So we had these various symbols that go here, and this is appropriate to our setting. And let me first state the intuitive idea. So kind of like on that board over there, if you have x1 up to xn, some kind of points of x and you have some representations then this gives rise to some kind of object I'll write a little bit formally like this inside of this I'll write it as the sort of convolution product the tensor product so this is the so there's some sort of associated object inside of this

**[00:06:47–00:07:14]** p18 · §5.2 · `sec:5.2` · 定义

Rep(G∨)_Ran, namely, if you think just, I have an object for each one of these points labeled by a representation, and then I can tensor them in Rep(G∨)_Ran, which is a symmetric monoidal category. And so this is sort of the object that gives rise to the Hecke functor I wrote over there. Not sort of, this is the object that gives rise to that Hecke functor.

**[00:07:14–00:08:09]** p18 · §5.2 · `ex:ev-loc` · 构造

And so I can take this object and I can ask what's the corresponding quasi-coherent she-fun, locusis, G∨. And then the point is each xi is going to give rise to a map from local systems on x to local systems kind of at this point. What are local systems on a point? They're all trivial, right? That's what we learn in algebraic topology. It's just a point, right? No, but they're not canonically trivial. And so this is actually a copy of the classifying stack. BG check. So I'm saying just...

**[00:08:09–00:08:38]** p18 · §5.2 · `ex:ev-loc` · 构造

kind of like, imagine the group is GLN, so if you have like a locally constant, so a point of B GLN is just a vector space of the given dimension, and I'm saying that if you have a local system on X of rank N, then you get, for each point, an N-dimensional vector space, and it's just taking the fibre at that point. Very simple-minded construction. And so then that's going to give rise to a functor from Rep(G∨) to QCoh of LocSys_{G∨}.

**[00:08:38–00:09:23]** p18 · §5.2 · `ex:ev-loc` · 构造

of X, and this is called sending V to the corresponding evaluation bundle, I guess VI, which we sometimes write EVIXI, this is the evaluation bundle, so then of course I just answer these. Okay, I feel like if I were giving this talk in America I would just stop here, but in France I always feel like I have to write all the formulas very...

**[00:09:23–00:10:39]** p18 · §5.2 · `ex:ev-loc` · 定义

rigorously. So more formally, so let me remind that RepGCheck run was designed to receive functors from RepGCheck tensor i, tensor sheaves, on x to the j. Let me just put i. for every finite set i. So some kind of colimit so that there were sort of definitional functors like this, and really there's for every map, but they're all designed... These ones are sort of generating. So you have to think about the i to j's when you say the compatibilities between the functors, but let me not do that level of rigour in a lecture. Okay, so what I need to tell you...

**[00:10:45–00:12:04]** p18 · §5.2 · `ex:ev-loc` · 定义

OK, so I need to provide functors from here to this QCoh of LS G∨. So the input is that there exists a tautological functor from this QCoh of LS G∨. From rep G∨, there exists a tautological, let's say, symmetric monoidal functor into these. sheaves on x. And this is basically, so let me just kind of explain how this works. So in example one, LS, gcheck, okay, so this is the duram setting. So this LS, gcheck, duram, well, it was the space of maps from this x duram into bgcheck.

**[00:12:04–00:13:21]** p18 · §5.2 · `ex:ev-loc` · 构造

so this is this sort of space where you take x and you identify infinitesimally close points and it's designed so quasi-coherent sheaves on here are d-modules on x and so that tells you that there's a canonical map to here and then by pullback you get a map from representations of G∨ to QCoh of this x-derom times LS G∨-de Rham which is the same thing as Oh, I'm supposed to write it in the other direction. And so just intuitively, what's happening here? So I'm starting with a representation of G∨. And then I'm forming some kind of sheaf on kind of locus G∨ times x. So that means every time you give me a local system and a point, I'm supposed to form some vector space out of that data. And so what I do is I take my representation. I take my local system.

**[00:13:21–00:14:50]** p18 · §5.2 · `ex:ev-loc` · 构造

I twist it to get a local system on X, and then I take the fibre at the marked point. So that's what this is expressing. Questions about that? So examples two and three are in the Betti and étale worlds. Actually, I have a functor here from Repticheck to Quasico of locus G∨, tensor local systems on X, and locus G∨ was actually essentially defined, well, it was defined in the étale world to be universal for receiving such a functor. So this is kind of a Tanakian picture on what locus is, is it's sort of the thing that receives a symmetric monoidal functor like this. It's always, I should say, right t-exact functor.

**[00:14:55–00:16:03]** p18 · §5.2 · 题外

Okay, questions so far? So, is there any problem to replace QCoh with IndCoh for this? For this construction? There's no problem exactly, but... So, QCoh lives inside of IndCoh, and if you do this in the IndCoh world, then you'll land in QCoh. Yeah, in some sense this is one of the difficulties of the subject, actually, is that it's... which, just to be clear why that is, so, like, what we're doing here is we're sort of, I mean, how should I say it? Yeah, that's kind of intuitively what's happening here. At least when you take the fibre at any point here you get something perfect. Yeah, so it really, it's like,

**[00:16:06–00:17:00]** p18 · §5.2 · `thm:categorical-1` · 注

Yeah, so you can think that we're sort of, I guess what we're kind of trying to do with this construction in some ways is take this thing, which is not sensitive to like really the global issues with X, it's, I mean, like, it was a construction that made sense for any curve, it didn't have to be a global curve by any means, it's somehow, it knows stuff about the, sort of say the topology of X, but but it's you should think of it as kind of something of local nature and you should think of this space as something of global nature and we're kind of trying to in some sense like integrate I don't know how to say it right so this is some kind of local to global procedure this localisation that we're doing I guess that's the way we think about it

**[00:17:00–00:18:17]** p18 · §5.2 · `thm:categorical-1` · 注

and one of you can say one of the difficulties in the subject is actually it's very kind of hard to get to IndCoh of locus by local means we can get to QCoh by local means and this is somehow one of the repeated issues um okay so yeah so I have these functors and then uh what do I do if I'm being uh uh very rigorous about everything so then um uh then I okay So I can take, if you give me an i-tuple of representations and a sheaf on x to the i, so now what I can do is I can map this, let's see, what do I want to call this? How about I'll call this the evaluation map, sort of some way of forming universal, like some evaluation bundles, maybe evaluation star. So I can sort of run this.

**[00:18:17–00:19:03]** p18 · §5.2 · `thm:categorical-1` · 注

This functor I many times. In fact, even here. It doesn't make a huge difference. Then what I can do, so this is sort of, again, forming like, I think of, like, I did nothing along this factor, which, again, was sort of encoding the measure that I integrate along. And then along this factor, I just form sort of the I-tuple of universal evaluation bundles.

**[00:19:03–00:20:29]** p18 · §5.2 · `thm:categorical-1` · 注

Now what I'll do is I'll tensor along the first factor to get down to just a single copy of QCoh of LS, G∨, tensor these sheaves on x to the i, tensor with these sheaves on x to the i, and then I'll do the identity, and here I'm going to pair these, so that means that I take sort of cohomology of x to the i with coefficients in the tensor product between these two sheaves. And that'll take me down to quasi-coherent to check. And so that's like, why did I do the tensoring? That was because I tensored all of these evaluation bundles together. So if you just sort of unwind the intuition, then you get the commutative diagrams out. Questions? Okay, so the first spectral problem is the following question. So does the action

**[00:20:36–00:21:40]** p18 · §5.2 · `thm:action-factors` · 定理

of this Rep(G∨)_Ran on sheaves on Bun_G factor through an action of QCoh of LocSys_{G∨} in the various settings. I guess I should also say... Okay, I'll make a remark about this in just a moment. QCoh Great question. I'll come back to that in just a second. Yeah, yeah. It's a satisfying answer. Let's imagine for a moment that it's a well-posed question, which it actually is. That's what I'll say. So what's the intuition behind this? The intuition is sort of that...

**[00:21:40–00:24:04]** p18 · §5.2 · `thm:action-factors` · 定理

If you imagine trying to kind of diagonalize this action in some sense, that's like trying to diagonalize all of the Hecke operators in automorphic theory, and so this is saying that kind of any Hecke eigenvalue should really kind of come from a point of LS G∨, which is the sort of thing that the Linglands philosophy tells you. There's no eraser. Oh, here's one. Here's a better one. Okay, so first is a remark, which is that This loke spec is actually a quotient functor. In the Betti and de Rham worlds, it even admits a fully faithful adjoint. So the spectral problem is well posed. Okay, the hard part about it is that I find it difficult to express the proof without

**[00:24:04–00:25:19]** p18 · §5.2 · `thm:action-factors` · 定理

the language of chiral algebras. This is like the kind of thing that chiral algebras are very good at. It's quite explicit. Yeah, and you don't have to say it in terms of chiral algebras. I would not say that the proof is... easier. It's not that it's an especially sophisticated proof or something, but it's, I mean, you just, you can just sort of mimic certain constructions that were first done in the, you know, in the demodule setting, but it's, so it's to say, it's not that it's a super deep proof or something, right? There's no Langlands duality in this assertion. So, yeah.

**[00:25:29–00:26:16]** p18 · §5.2 · `thm:loc-adjoint` · 注

Explicit generators for this QCoh(LocSys) to check? Yeah, absolutely. You just take a bunch of representations. So fix the finite set I, fix a bunch of representations, then do this localisation procedure to sort of take your I-tuple of representations to this Xi-fun-loxis, tensor by some like least Xi-fun next to the I. And then you tensor by some constructable sheaf on x to the i, or some d-module maybe on x to the i, and then integrate out along the x to the i factor. Those will all be compact objects if the sheaf on x to the i you started with was compact. And so those give you compact generators that are reasonably explicit.

**[00:26:16–00:27:27]** p18 · §5.2 · `thm:loc-adjoint` · 注

for this. Yeah, so the idea is that they're all obtained by sort of suitable integrations of these evaluation bundles. And you don't really need chiral algebras. I mean, everything that's coming up is like a commutative chiral algebra, so it's not really a deep problem. It's just like that's where it's in my brain. I do not... no offhand, a shorter proof that those objects generate than the proof that it's actually a quotient, I think. Other questions? How about the étale setting? In the étale setting, it's a quotient functor, but it's not, it doesn't have an adjoint. So sort of the best situation for a quotient functor is when it has a fully faithful left or right adjoint.

**[00:27:27–00:28:28]** p18 · §5.2 · `thm:loc-adjoint` · 注

but that's not always the case. It's related to the fact that, like, see if I, like, if I take the unit object in here, that's a compact object and it goes to O inside of this locus S-G check and O is compact for any kind of reasonable algebraic stack and characteristic zero, which I am, and on the other hand, This locus in the restricted world, I said it had some formal directions, and O is not compact on formal schemes. So it's this kind of thing. That's how you see the difference, I guess. Other questions? Okay, so now I want to state the answer to the spectral problem. So example one is the Dirham setting. So here, there's a theorem of...

**[00:28:28–00:29:29]** p18 · §5.2 · `thm:action-factors` · 定理

Drinfeld-Gaitsgory that says the answer is yes. So just the spectral problem is a yes or no question, the answer is yes. So Rep(G∨)_Ran action factors through an action of QCoh of LocSys_{G∨}^{dR}. This is kind of reciprocity for Hecke eigenvalues.

**[00:29:42–00:31:52]** p18 · §5.2 · `thm:action-factors` · 注

Okay, so in examples two and three, there's a theorem which is due to Nadler-Yun in one direction, and then maybe this DGK-RRV, or maybe some parts of it are kind of a subset of, okay. But the theorem says that in the Betti–étale worlds, this Shv_Nilp(Bun_G), inside of Shv(Bun_G), is first of all stable under the Rep(G∨)_Ran action, and is is the maximal subcategory on which the spectral problem holds, on which X through QCoh of this LS G∨. So in other words, you can take this ref G∨ run, mapping to this QCoh LS G∨, you can take the kernel, that's some kind of ideal inside of here, and you can take the subcategory annihilated by that kernel, and that'll be exactly as she used Nilp.

**[00:31:52–00:32:42]** p18 · §5.2 · `rem:cohnilp` · 定义

And so, you can take this as a definition. So, I said that I would give a better definition of this Shv_Nilp at some point, and for, like, many of the arguments in the theory, this is the most convenient description of Shv_Nilp. It's not always the case, it's great to have this useful, so to say, topological description of the category also, but...

**[00:32:42–00:33:11]** p18 · §5.2 · `rem:cohnilp` · 定义

Well, not everyone likes singular support, and then this is telling you which category I'm actually talking about. But the proof that using the singular support condition that she's NILP is invariant under the red check run, that's supposedly not so hard, is it? Not so hard, yeah. You just kind of have to... Compatibility of Hecke operator and singular support. Yeah, yeah, right. That's one of those things.

**[00:33:11–00:34:11]** p18 · §5.2 · `rem:cohnilp` · 定义

I just wrote this not because it's like the essence, but just kind of so that what follows makes sense. But you can think of that as, there's sort of three statements here, really, if you unwind what's really going on. And one of them is the statement you just made. Another one is that if you start with something in sheaves Nilp, as defined by singular support, and you apply this Hecke functor to go to Bun_G times X, then you get something which is built from sheaves on Bun_G times local systems on X, like box products. And so that's basically what Nadler and Yun prove, and what's proved here is essentially the converse, that if you have that property under the Hecke functor, then you actually were in...

**[00:34:11–00:34:41]** p18 · §5.2 · `rem:cohnilp` · 注

Shv_Nilp. And so, yeah. And maybe let me comment that also when I'm in the étale setting, it's just occurring to me, my p is sufficiently large. It's a very small bound on what p actually is. Like, for GLN, p is bigger than n most of the time, but... Okay. Is that bound exclusive? Yes. But why is the bound there? The bound is there because...

**[00:34:41–00:35:48]** p18 · §5.2 · 题外

Like, I think that, for example, for SL2 in... Okay, I hope no one comes after me. But I think for SL2 in characteristic 2, it's not known that the nilpotent cone is, like, Lagrangian. It's like... I think it's... Yeah. This kind of thing. Nilpotent elements are really badly behaved in very small characteristics. In the Lie algebra, but also in T-star Bun_G. That's the one that I don't know if it has the right dimension, if I ever knew. Even the dimension bound is not known. Even the dimension bound of the... It's just that I didn't prepare it for the talk.

**[00:35:50–00:36:24]** p18 · §5.2 · 题外

I don't, it's not literally known to me at this moment, yeah, even the dimension bound. It's probably known to science, but it's just... There's a paper by Faltings where he thinks about sort of very small primes in exactly this context, and I don't remember if... I think he might, for example, for SL2, say that for P at least 3, it definitely has the right dimension.

**[00:36:24–00:38:06]** p18 · §5.2 · 题外

My memory is he doesn't answer the question in that paper, but... Yeah. Other questions? I'm not saying that, I'm not saying that, yeah. And I'm also not, yeah. The proof works in the setting it works in, it's just that there's, like, the first thing that falls apart is that nilpotent Cohen is not as well-behaved. Okay, so... Okay, so this is some sort of characterization, and let me sort of say, actually, moreover, in the DRAM setting, this category of D-modules with nilpotent singular support on bun G is the maximal subcategory on which this QCoh of LS G∨ DRAM

**[00:38:07–00:39:42]** p18 · §5.2 · `rem:cohnilp` · 构造

acts through this QCoh of locus of G∨ restricted. And so this has funny consequences. So for example, I want to claim the following. A corollary is the following. So the category of D modules on bun G is generated by the following categories. take D modules with nilpotent singular support. So again, this is a category that allows all non-holonomic D modules. This nilpotent cone is, again, some Lagrangian, as we're discussing. It's some Lagrangian. So these are all holonomic. In fact, they have regular singularities and things. I'm going to take Bun_G. But then I'm going to write K prime for all.

**[00:39:42–00:40:19]** p18 · §5.2 · `rem:cohnilp` · 构造

field extensions, K' over K, so maybe transcendental. Are you going to explain how this statement makes sense? How it parses? Yeah. Well, okay, first, how it parses. What's a D-module? It's something like a module over the Weyl algebra. So if you have a module over the Weyl algebra for C, you can restrict it to a module for the Weyl algebra over Q. So there is a restriction functor.

**[00:40:19–00:41:30]** p18 · §5.2 · `rem:cohnilp` · 构造

from D modules on bun G K prime to D modules on bun G. Does it make sense? Yeah. So for any Y over this field K and any K prime over K, so if I take this category of D modules on a Y base change to K prime, this is going to be the same thing as taking the category of vector spaces over K prime. tensor over vector spaces on K with D modules on Y. This is just a fancy way of saying, like, take basically the category of D modules on Y. This is enriched over K vector spaces. Now just start tensoring those HOMs up to K prime to force it to be enriched over K prime vector spaces instead. So this is some kind of tautology, like I was just saying about the Weyl algebra. And so then there's, you know, kind of functors of tensoring up.

**[00:41:31–00:42:09]** p18 · §5.2 · `thm:categorical-1` · 注

and forgetting, which in this business we call oblivion, after Dennis. And so what I'm saying now, but let me just say that this obliv does not at all preserve things like holonomicity. In fact, if you've looked at D-module theory before, then one of the first things you learn is this B-function lemma, and this is part of the mechanism of the proof of the B-function lemma, actually.

**[00:42:09–00:43:22]** p18 · §5.2 · `thm:categorical-1` · 注

You go to this transcendental extension of your ground field and play some games up there that kind of don't make sense downstairs because of exactly this sort of thing. Yeah? If you took a smooth variety, would you have a similar statement about D-modules on that variety, but where instead of, of course you don't have nilp, but you could say holonomic or something? Let me think for a second. So, I don't...

**[00:43:22–00:44:30]** p18 · §5.2 · `thm:categorical-1` · 注

personally know that statement so like d modules on GM it's okay and you can take these guys but I know that for funny reasons I think for like is it easy to see how to get like d exits yeah it's probably true by reduction to the case of GM it's not easy to see how to get dx itself yep um uh uh yeah So here's the proof. So this QCoh of locus G∨-de Rham, you can see is some sort of general thing with Cousin complexes. It's generated by skyscraper sheaves at points, but maybe, let's say, at field value points.

**[00:44:34–00:46:15]** p18 · §5.2 · `thm:categorical-1` · 注

but allowing possibly transcendental extensions like the delta sheaf at the skyscraper sheaf at the generic point I count as one such thing so say I have a local system sigma let's suppose that I take this as a K' point so I take the corresponding skyscraper sheaf let me call it delta sigma and then I act on Well, let me give a definition. So I write P-sigma for the Hecke operator. Well, I do this in all settings, which is the action of the skyscraper sheave. So because this category is generated by skyscraper sheaves, D-mod of Bun_G is generated by the images of all P-sigmas.

**[00:46:16–00:47:31]** p18 · §5.2 · `thm:categorical-1` · 注

By design, it was really happening over this K prime. So this is my P sigma. This is my D modules on fun G over this K prime. So, nope, the forgetful functor. This is the lift. And moreover, by design, it maps. into Hecke eigensheaves for sigma. I didn't exactly say what Hecke eigensheaves are, but let me know. Okay, well, let me say it this way. Now, the point is that sigma is a point of the Slokes-Sisch-Czech restricted of x over k prime, but it's not a point necessarily inside of the Slokes-Sisch-Czech restricted.

**[00:47:31–00:48:56]** p18 · §5.2 · `thm:categorical-1` · 注

of X. So it's, again, this sigma, again, think of it as what it is. Let's say the group is GLN. It's just a vector bundle with connection on X, but defined over K prime. And that's exactly the kind of thing that gives you a point of this locus G∨ restricted. But then when I restrict that vector bundle with connection, I might get some huge non-holonomic kind of thing on X. And so it doesn't It just, it doesn't count here. And so, then I'm saying that actually, sort of like by that theorem, it's going to factor through this D-mod-Nilp. No, unfortunately these guys are not at all compact. So it's sort of like, like if you just think this, the kind of thing I'm doing here is taking like the skyscraper sheaf at the generic point, which isn't a compact object, and quasi-colo exists, so no reason to think it.

**[00:48:56–00:50:06]** p18 · §5.2 · `thm:categorical-1` · 注

yeah yeah sad um yeah so it's a sort of bizarre procedure a little bit um let me just uh make a couple remarks here so um uh uh so the same works in the Betti setting so namely um sheaves nilp all so you allow these uh uh um so let me emphasize for a second, I'll deal with E coefficients, so I allow infinite rank local systems with nilpotent singular support, not, I mean, I allow weakly constructible sheaves with nilpotent singular support, and this is generated by sheaves nilp, not weakly constructible, but honestly constructible on bun G, but I allow E prime, and this is for all E primes over E.

**[00:50:08–00:51:03]** p18 · §5.2 · `rem:proof` · 注

with, again, the same property that if you start with, let's say, just in topology, if you have a local system of E prime vector spaces, maybe it's a finite rank local system, but then you consider it as a local system of E vector spaces, it doesn't have to stay constructible. It may just be weakly constructible. So the philosophy here is that if you're working over a field of characteristic zero, then you have...

**[00:51:04–00:51:38]** p18 · §5.2 · `rem:proof` · 注

the equivalence principle that this de Rham geometric Langlands conjecture is sort of roughly as hard as this restricted geometric Langlands conjecture which is just as hard as this Betti geometric Langlands conjecture. So this is sort of

**[00:51:43–00:52:13]** p18 · §5.2 · `rem:proof` · 注

I'm extrapolating a little bit more than what I said here. Here I formulated some precise statement, but actually you can sort of apply this sort of logic to really extract this kind of thing. So the idea is that you can really kind of just, if your goal is to understand this category of D modules on Bun_G, it's really enough to understand D modules Nilp, Bun_G, K' for every K'. For example, in the context of the geometric Langlands conjecture.

**[00:52:13–00:53:25]** p18 · §5.2 · `rem:proof` · 注

And so this is one of the, yeah, so it's sort of like if you're, if there are like three elevators for the three kinds of geometric Langlands, then you don't know which one you're in or something. And I want to point out that, you know, yesterday we were talking about kind of these strange objects that come up in the de Rham world or in the Betti world. And one perspective a person could have on the subject is that, Those strange objects, you don't necessarily need to take them as essential in this object. You can view them as coming just by restriction of scalars from this restricted geometric Langlands conjecture. What's the question? So, okay, so I'm... With this...

**[00:53:25–00:53:55]** p18 · §5.2 · `rem:proof` · 注

What this means to me, okay, it's not a precise mathematical statement, but what it means to me, it turns into a precise mathematical statement, which is that if you know, with a certain level of knowledge, any one of these three conjectures, then you know the other two. Ah, okay. So for example, if you, yeah. So like, a priori, this de Rham world and this Betti world feel like very different stories, but actually you can...

**[00:53:55–00:54:29]** p18 · §5.2 · `rem:proof` · 注

you can sort of pass through this intermediary which talks to both of them and it's just so this is about infinite rank local systems this is sort of about finite rank local systems this is about possibly non-holonomic d-modules and in fact you can sort of reduce the non-holonomic guys to these finite rank local systems which you can also stick into this world and this world these infinite rank guys you can reduce to finite rank guys over extension fields yeah so yeah just by this simple procedure that kind of

**[00:54:29–00:56:04]** p18 · §5.2 · `rem:proof` · 注

the generic point or any k-prime point is really a closed point over when you base change. It's this kind of mechanism. Other questions? Okay. How does the étale relate to this? So the étale relates to it because... Okay. So étale in characteristic zero... Yeah, it's also... like so I guess I'm being like a little bit sloppy here so when I say this restricted thing I guess I want to say when I talk about restricted I I'm sort of dealing with some notion of constructible sheaves or something right so this restricted de Rham geometric Langlands conjecture may be a better way to say this is that this is somehow equal in the special case when K is equal to C and I guess my coefficient field is also equal to C to this

**[00:56:04–00:56:44]** p18 · §5.2 · `rem:proof` · 注

restricted Betti conjecture, which then is sort of equivalent to this big Betti geometric Langlands conjecture. And in some sense, you can sort of think that the étale-restricted geometric Langlands conjecture is contained inside the fewer. So, a few. Because there's strictly fewer étale local systems than Betti local systems. So, it reduces to that.

**[00:56:45–00:58:17]** p18 · §5.2 · `rem:proof` · 注

in that case. All of that needs a little bit of checking and explanation that's slightly beyond the level of what we've said so far, but that's the message. Okay, other questions? So I need to say one sort of brief word about Whittaker coefficients. Let me be in the de Rham setting. Okay, so the statement is that there exists a certain, okay, it's a construction of a certain functor, which I call coef, from these sheaves on Bun_G to the category of vector spaces. And what you should think is that this is the analogue of sending, it's the analogue of the map from sort of modular forms.


## §5.1 Whittaker 系数

**[00:58:18–00:59:49]** p16 · §5.1 · `def:whittaker0` · 定义

holomorphic modular forms. To C, sending some f, which is maybe a sum of a n q to the n, I'm just going to send it to its first Fourier coefficient, which itself is some kind of integral of f of tau e to the minus 2 pi i tau from 0 to 1. That seems right. So that's just to say, you take the function and you integrate it against some exponential. So in the geometric setup, if this is the upper half plane, I'm just integrating my function against the exponential character from here to here. So in the geometric setup, what I do is the following.

**[00:59:50–01:00:27]** p16 · §5.1 · `def:whittaker0` · 定义

Okay, so I form Bun_G. So this is kind of the analogue of the upper half plane in this picture. And then I form... BUNN, and there's going to be a slight twist that comes up in the BUNN. Let me call this map PN. And then there's going to be a character, sort of exponential character, here. And this BUNN, like, I guess one thing you can sort of...

**[01:00:27–01:01:26]** p16 · §5.1 · `def:whittaker0` · 定义

If n is GA, then sort of in the comparison with modular forms or something, then the adelic quotient here is something like R mod Z. So that's sort of our circle that we're integrating along, just for what it's worth. It's not essential knowledge, I'm just sort of mumbling things to myself. So what I'm going to do is then I'm going to take this Whittaker coefficient of a sheaf F, and this is going to be the cohomology of the spun-in omega with coefficients in this pullback of F tensor by the pullback of the exponential that's going to be a formula but then I have to explain the meaning but the idea is that here I'm sort of integrating this is sort of my analogue of the circle this is my analogue of the exponential character and this is sort of just restricting my function to the circle so to say

**[01:01:27–01:02:32]** p16 · §5.1 · `def:whittaker0` · 定义

And so, what's the setup? So, okay, so let me tell you what the various symbols are. So this bun N with no twist, you can think of it as a B bundle whose induced T bundle is trivial. I guess maybe I should say at some point that N, this is a Borel. and this is the, it's radical, unipotent radical, and t is b mod n. And then this bond n omega, it's basically the same thing, but you realize that you're supposed to include a twist, which is by ρ∨ of omega. So here, ρ∨ is,

**[01:02:33–01:03:49]** p16 · §5.1 · `def:whittaker0` · 定义

2ρ∨ is the map from GM into T-check which corresponds to the sum of the positive co-roots and then ρ∨ of omega by definition means 2ρ∨ of the square root of omega where one of the secrets is that because omega has even degree I'm allowed to choose a square root of it and I secretly chose one before the discussion started. So as an example, if G is SL2, then this bun-n omega is, well, bun-n will be the set of extensions, the stack of extensions like this, and bun-n omega is going to be the stack of extensions like this, and this is sort of

**[01:03:49–01:05:14]** p16 · §5.1 · `def:whittaker0` · 定义

isomorphic to you want to say H1 with coefficients in omega 1 but it's kind of that I take this this complex so normally if I have a let's say finite dimensional vector space I can turn it into a scheme in some very simple way and if you have a complex in degrees minus 1 and 0 you can think of it as a stack and so I'm just going to do that and this is the same stack and now let me tell you what the character is in this case so the character psi is going to map to H1 because the complex maps to its top cohomology and this is equal to A1 by Serre duality so in general each simple root which is known as the Dynkin diagram gives rise to a map from N to GA and therefore to a map

**[01:05:14–01:06:16]** p16 · §5.1 · `def:whittaker0` · 定义

from this bun N with the omega twist to actually bun GA with some twist, and if you think what this twist is, it's going to be sort of, what should I say, it's like this kind of, I do like alpha I composed with ρ∨ applied to omega, which is exactly this bun GA omega, which is the same R gamma, omega 1 with the shift by 1, which then has this character, psi i down to a1, maybe let me call this psi i, and then psi is equal to the sum of the psi i's, where I sum over all of the simple roots. So this is the standard kind of construction called the Whittaker construction, and

**[01:06:17–01:07:21]** p16 · §5.1 · `def:whittaker0` · 定义

if you've looked at reductive groups a lot you've surely seen this many times and if you haven't then it looks a little bit strange but it's basically this is what people say is kind of the right analog of a Fourier theory for non-abelian groups a Fourier coefficients is in the case of GA you can sort of convince yourself that this is like the right right notion of like first Fourier coefficient and in a and in general what people say is that you should sort of take this maximally non-degenerate thing okay and then most of the formula up there is explained so I guess this this PN is sort of clear so there's a there's a always a vector bundle in the middle of the extension that's my SL2 bundle or said a little bit better this bun and omega maps to bun B which maps to bun G

**[01:07:22–01:07:57]** p16 · §5.1 · `def:whittaker0` · 定义

And then this guy exp is the following D-module, so it's O on A1, and then I give it the connection, which is D minus DT, and this is the algebraic differential equation, prime equals F. So if you think about D-modules as algebraic differential equations, this is the equation for the exponential function, which requires anything analytic in order to say.

**[01:07:58–01:08:42]** p16 · §5.1 · `def:whittaker0` · 定义

Okay, so that's a construction. Questions about it? So it has a micro-local, I remember last year you talked about another way to define this. Yes, in the sheaves and nilp world. Yeah, it has a, yeah, it's some kind of micro-stock. Yeah, there's a lot that's fun to say about it, and I sort of gave that talk here in Paris, so I think I'm not going to, I thought about whether to do it again.

**[01:08:43–01:10:04]** p16 · §5.1 · `def:whittaker0` · 定义

Okay, and so let me just kind of comment that in the Betti and étale worlds, you can also make sense of this. So basically the way it'll work is that you'll take this bun and omega, then I'll quotient by some kind of GM which is acting, essentially through ρ∨. This now maps to bun G, and this now maps to A1, my GM, and so What I'm going to do is I'll do pull and then push to this A1 mod GM and then I take hum from J lower shriek of the constant sheaf on sort of GM mod GM on the point.

**[01:10:07–01:12:14]** p16 · §5.1 · 题外

It's a very fair question. Maybe it's not appropriate for the level of the lecture. No, no, no, no, it's just, it's just, it's completely appropriate. I just, let me sort it out again and get back to you. I've been confused about this before, but also there's a bigger issue, which is that it's like this. And so this is sometimes called the Kirillov model for for Whittaker coefficients. So it's a way of getting around the non-existence of the exponential sheaf in general. OK. OK, so the role of this Whittaker coefficient, OK, so one of the basic expectations in the subject is that, for example, in any setting,

**[01:12:14–01:12:51]** p16 · §5.1 · `def:normalized` · 定义

When you do the sheaves, maybe with some decorations on Bun_G, and you say that this is equivalent to some kind of coherent sheaves on this locus, then I have this coefficient functor to vector spaces, and this is supposed to correspond to the global sections of locus over here. And this is what people call the sort of Whittaker normalisation of geometric Langlands.

**[01:12:51–01:13:50]** p16 · §5.1 · `def:normalized` · 定义

So the idea is that, like in the classical theory of modular forms, if you think about what the Hecke-Eigen forms are for a given, well, if you take a Hecke-Eigen form, it's clearly only normalised up to multiples by scalars a priori, but the usual normalisation people take is they force a1 to equal 1. So it turns out that... essentially always works you should you know besides for like the constant function that uniquely pins down a representative in each eigenspace and and so that's that's sort of what this diagram is expressing is that a priori the the Langlands equivalence is well we'll see that this coefficient plays an essential role in in characterizing it and you should think that

**[01:13:50–01:15:35]** p16 · §5.1 · `def:normalized` · 定义

So abstractly, So either side is like a canonical module over this QCoh on locus, G∨, but is it known that abstractly that the endomorphisms of either side as a module over that category is the same as line bundles, or even verbal objects in that category? Automorphisms, sorry. Okay, so you're saying, are automorphisms of IndCoh, Nilp, Luxus, G∨, which are, okay, you're saying, take automorphisms of this category that are linear over QCoh, then, yeah, it'll send coh to coh, and it'll send perf to perf, and so then it's given by tensoring by some line bundle. Yeah. Yep. Which is pretty mild in the Dorama and Betti worlds, and somehow pretty serious in the restricted world, yeah.

**[01:15:35–01:16:37]** p16 · §5.1 · `ex:gm-whittaker` · 例

yeah but maybe just to have kind of a toy example I think for what this sort of Whittaker normalisation is saying is a nice one is when when G is equal to GM so in this case we're talking about some kind of sheaves on on bun GM and then this is supposed to be equivalent to some kind of quasi-coherent sheaves on some sort of local systems for GM and this In practice, it's always given by a Fourier transform, sort of categorified Fourier transform. And then what this coefficient functor is, is you take the fibre at the trivial local system. So if you just run this algorithm, then you'll see everything was trivial in what I said. So this bun N is just a point in that case, so I pull back and then I kind of do nothing. The character is just mapping down to zero, it doesn't change anything.

**[01:16:37–01:17:34]** p16 · §5.1 · `ex:gm-whittaker` · 例

So that's mapping down to VECT. And over here I'm taking global sections. And so this is sort of saying, if you think about the Fourier transform as a spectral problem about diagonalising some operators, then basically the fact that evaluation at the unit is Fourier dual to summing over the dual group, that's That's the thing that normalises the spectral problem. And then there's a, I would say, you know, in some sense a serious point, which is that this actually generalises to non-abelian groups.

**[01:17:34–01:18:41]** p16 · §5.1 · `def:normalized` · 注

The automorphisms of the pair, then, consisting of the QCoh linear category, together with the vector linear global sections functor, without an automorphism group is trivial. Yeah. Okay. And it's even contractible. Yeah, sort of. Because then you get a linear functor to linear functors from QCoh to vector. Yeah. and that's basically, okay. Yep, yep, yeah, so I mean this functor is like dual to an object here and that object is O and so I'm saying that if you had this ambiguity of tensoring by a line bundle knowing who O is, it removes that ambiguity. Yep, yep. Other questions? Possibly also from Dustin? Okay, so now I want to talk about the construction

**[01:18:42–01:20:28]** p16 · §5.1 · `eq:5.1` · 构造

of the geometric Langlands functor. Is that what I want to say next? I guess it is. Okay, so, no, I want to make one other remark and then I'll come back to this, just psychologically. So, in the Dirham setting, I'm going to define the Poincaré sheaf. to be kind of given by the dual operation here, psi, upper star, exponential, and so this co-represents this coefficient functor. So Ham out of this Poincare sheaf is the coefficient operator. So sometimes this gets called the Whittaker sheaf, also, I don't know, there's a choice of normalisation in the terminology. In the Betti world,

**[01:20:28–01:22:02]** p16 · §5.1 · `eq:5.1` · 构造

Then I take Shv_Nilp of Bun_G, sort of this all object, and so this embeds into Shv on Bun_G, and sort of just like in that game I can make sense of the Poincaré sheaf here, maybe let me call it the big Poincaré sheaf for a second, and then it turns out that this embedding actually admits a left adjoint. And so I can apply my left adjoint to this Poincaré-Schriek big, and I'll get an object. Let me not call it big. Let me do this, and then I'll call this Nilp. And you can do something similar in the étale world. The adjoint, actually, it's a right adjoint instead. It's confusing, but I don't make the rules. So, yeah.

**[01:22:02–01:22:33]** p16 · §5.1 · `eq:5.1` · 构造

So this object is going to be, again, what corresponds to O under the geometric Langlands equivalence. That's sort of just a dual statement here. It's like the thing that co-represents global sections is O. And it's convenient to think about. And let me just say one of the, maybe for future reference, one technical point that, one point that's kind of trivial and also...

**[01:22:33–01:23:25]** p16 · §5.1 · `eq:5.1` · 构造

Why? Why what? Why is one easy to understand? I mean, can you... Yeah, yeah, I mean, okay, sorry. So like this object is just as easy to understand as that object. They're kind of the same. But, but... Because of this left adjoint? It's because of the left adjoint, yeah. So, so like in the case of like GM or something, it's like talking about the skyscraper sheath at the origin.

**[01:23:25–01:23:57]** p16 · §5.1 · `eq:5.1` · 构造

And then you convert it into a local system. Then you convert it into a local system by some procedure, which is okay, like I can wrap my head around that because it's a billion, yeah, but then you turn it into a sheaf with nilpotent singular support, and already the Poincare sheaf itself is a little complicated, and so, yeah, then it's just, like, I don't know how to, like, compute with the result anymore or something, yeah. Even in GL2, SL2, something like that, for small rank groups?

**[01:23:57–01:24:24]** p16 · §5.1 · `eq:5.1` · 构造

For small rank groups, I mean, it's not a well-posed... I mean, I'm saying something, I'm making a complaint which is not exactly well-posed. It's just like, I don't know how to directly compute something. But for me, it really means I don't know how to prove some particular statement that A equals B directly. Even for GL2 and SL2. I can formulate a statement I don't know a direct proof on.

**[01:24:25–01:26:07]** p16 · §5.1 · `eq:5.1` · 构造

So, I mean, there's no easy characterization of this object, even for these groups. I don't, yeah, I don't know what easy is, or explicit, or something. I mean, there are reasonably explicit, there are reasonably explicit descriptions, but for me they're not, they're still quite complicated. Yeah. Like, yeah, so, Okay, so now I want to talk about this construction of the geometric Langlands functor. So here's the sort of the theorem. So first, maybe let me do it in the, let me say it for D modules. So there exists a unique, well, okay, the construction. So first, we're going to give a functor.


## §5.2 范畴化的几何 Langlands 等价

**[01:26:07–01:26:40]** p18 · §5.2 · `cor:coeff-factors` · 构造

let's say in the D-module world from D-modules on bun G to a QCoh of locus G∨ and we call this the coarse Langlands functor coarse because it's not supposed to be an equivalence it's supposed to have some kernel this is this QCoh versus IndCoh business and so here's the the idea so in this categorical world

**[01:26:45–01:27:56]** p18 · §5.2 · `cor:coeff-factors` · 构造

you can talk about duality you can talk about duals for categories so I've been writing this tensor product sometimes and just as soon as I have a symmetric monoidal structure I can talk about duality and for reasonable stacks y QCoh of y is self-dual which sounds like an abstract statement but it's quite explicit well if you haven't seen this stuff before it sounds abstract, let me just pretty quickly say how it works so so if you want to go from so like a duality means I should give you an inner product and so this is going to send a pair of sheaves to global sections of Y coefficients in F tensor G and

**[01:27:56–01:28:30]** p18 · §5.2 · `cor:coeff-factors` · 构造

And in order to check that the duality is not degenerate, it's usually good to give a co-unit also, sort of co-evaluation. And then the observation is that, again, for sort of reasonable y's, this category is just the same as quasi-coherent sheaves on the product. So it's enough to give you just some object of QCoh of y times y. And this is going to be delta star of y, delta star of o.

**[01:28:30–01:29:09]** p18 · §5.2 · `cor:coeff-factors` · 构造

like if you imagine y was a finite set and you replace QCoh with functions then this is exactly these sorts of formulas are exactly the just like this is this is just somehow the formula for the dot product and and so it just works and so what that means is that giving a functor LG course

**[01:29:14–01:31:15]** p18 · §5.2 · `cor:coeff-factors` · 构造

is equivalent to giving a functor actually from QCoh of LS, G∨ de Rham, tensor D-modules on bun G, to vect. And so the one I'm going to choose is the following. So I take the spectral action, and then I take this first Whittaker. coefficient. And so that gives me a pairing from here to here, and therefore a functor like LG course. So if you unwind a little, this LG course is really the unique quasico of locusis, duram, linear functor, so that the following diagram commutes. So basically the diagram that I wrote up there.

**[01:31:23–01:31:54]** p18 · §5.2 · `thm:LG` · 定理

So in other words, there's just some kind of general formalism. It's like very concrete mathematics that maybe comes out sounding a little bit abstract, but it's really just saying the two ingredients I've told you so far about geometric Langlands are enough to characterize this coarse functor. It's somehow exactly the data of a coarse functor like this. So there was this spectral action, and then there was this functor, and then it uniquely lifts.

**[01:31:58–01:33:13]** p18 · §5.2 · `thm:LG` · 定理

And if you think about quasi-co is not that different from IndCoh, which I encourage you generally to do, then we're almost there. And the more precise statement is that there's a sort of theorem which is pretty mild when you're wrapping your head around these things. There exists a unique functor to IndCoh. I'm going to put Nilp, but it doesn't matter. It could have been IndCoh also. The same statement would work. It's just not really the Langlands functor. I just want to give a feeling for what's happening. There exists a unique lift like this. So this is this projection down to QCoh of Luxus.

**[01:33:13–01:34:49]** p18 · §5.2 · `thm:LG` · 定理

G∨ that we discussed last time. And this is this LG course. And this is supposed to have the property that compact objects, so to say small objects in D-modules on 1G, map to bounded below objects. QCoh, LSG check linear, or is that going to be automatic? That's going to be automatic. Yeah. Because, like, the linearity is just about perfect complexes here. Can't fail. Yep. But if you said that linearity, would you then be able to remove your subset? No, no, no. No? Okay. Well, I mean, maybe, like, super a posteriori. Okay, so, but, okay, here's what I'm saying. So, suppose you had an equivalence. Just, someone hands it to you.

**[01:34:49–01:35:15]** p18 · §5.2 · `thm:LG` · 定理

So you can take compact objects in, like, D modules on bun G. Those are going to map to compact objects here. In particular, they're like just some coherent sheaves. They are bounded from below. So that's the way I think about this assertion, is it's just saying, like, if you want a functor that sends compacts to compacts, then there's only a unique possible way to fill in the diagram. But I'm saying something more...

**[01:35:15–01:35:53]** p18 · §5.2 · `thm:LG` · 注

like stupider which is I don't need to know it sends compacts to compacts which kind of saying like it's now a well-posed question so it Basically, just knowing this LG course, I want to say, it's a well-posed question. So you take compact objects and D-modules on Bun_G, those map to some objects here, I want it to map isomorphically onto this Coh_Nilp that we talked about yesterday. That's what geometric Langland says at this point, and I'm just sort of rephrasing that in terms of big categories. And I'm saying that in order to get the functor at the level of big categories, I need to know somehow very little. I need to know something like... So...

**[01:35:53–01:37:47]** p18 · §5.2 · `thm:LG` · 注

Proving the existence, you really do have to do some kind of actual cohomological estimates with these Whittaker coefficients of sheaves on Bun_G. So there is something to prove here. That's what the content is. Yeah. Yeah. I definitely don't know any such assertions and I don't think that's the right I don't think that's... There are questions to ask in that sort of direction. I know the kind of thing you're saying, but I don't think that's exactly the right setup for those kinds of problems. So for each class of steps, Qo can be described as bound with the whole object in particular? Yes. Oh, it's not. I thought that's what you were using here. Oh, sorry, I mean as a sub... Sorry, what did I want to say?

**[01:37:47–01:38:54]** p18 · §5.2 · `thm:LG` · 注

I need that eventually, but, yeah. So, in other words, my argument that... Okay, so, okay, maybe I... Okay, so there were two things. So one was, I was kind of trying to say that if you think about geometric Langlands as an equivalence on small objects, then we're done just with this LG course, we didn't need anything else. So this LG course was enough to characterize the geometric Langlands equivalence just by itself. Now what geometric Langlands should say is compact objects here map to this code Nilp isomorphically.

**[01:38:54–01:40:11]** p18 · §5.2 · `thm:LG` · 注

but I don't want to just deal with small objects because then I can't do all my functors and I can't prove all my theorems so I'm rephrasing it this way instead and it does have some content but so here's so yeah so let me give the the a little bit more discussion so let me say that first that this that Drinfeld and Gaitsgory prove that d-modules on Bun_G is compactly generated which is a more serious theorem than it maybe sounds like. And so now what I'm saying is the following. So giving this functor lg to this IndCoh_Nilp, this is equivalent to giving a functor from d-modules on Bun_G compact to an IndCoh_Nilp. So these are the compact objects for me. Just by ind-extending, that's the universal property of

**[01:40:11–01:40:53]** p18 · §5.2 · `thm:LG` · 注

That's how compactly generated categories work. So this is the restriction. God, I'm going to... My restriction of LG. But now what I've... My hypothesis is that... Oh, sorry. I understand the question I wanted to ask. So when is it true that unbounded below objects in core is the same as category? What is that? So each step is true that bounded below objects in IndCoh...

**[01:40:53–01:41:24]** p18 · §5.2 · `thm:LG` · 注

are the same as bounded double objects with quasi-coherent? Oh, that's true for any like algebraic stack. Okay. So nothing specific about Luxus? No, no. Yeah. The only thing where I would use something specific about Luxus is I really know quasi-coherent is compactly generated using this like spectral localisation functor we wrote down earlier. That's one place where every so often I don't want to lean on general theory and just say I really know that there are enough perfect complexes. It's probably...

**[01:41:25–01:42:26]** p18 · §5.2 · `rem:proof` · 注

probably there are more efficient arguments but yeah and so I do want to highlight for like arithmetically minded people that that somehow for me this is like a big miracle it's a real point of departure versus like the classical theory of automorphic forms so if you think what this functor is doing it's recording the data of all the Whittaker coefficients of a d-module like that's some sort of Kesselman-Schlake thing but like this basically knows the data of like acting like if you think what the ingredients are is like acting by a sheaf which is basically the same as acting by some Hecke functor and then taking the basic Whittaker coefficient and that's what Kesselman-Schleicher tells you is how to interpret that in terms of some other Whittaker coefficients of your automorphic sheaf in particular things like the constant sheaf are sent to zero under this functor in the case of non-abelian groups and so

**[01:42:26–01:43:53]** p18 · §5.2 · `rem:proof` · 注

But... What I'm saying is that just by some sort of categorical nonsense, this playing with small objects and big objects and t-structures, you actually don't really need that problem, because just using the Whittaker models, you can actually reconstruct the functor itself. And that's, for me, it's a very serious point. It's a serious point. For example, in the Fargues–Scholze setting, what this is saying is that there's a Whittaker Just using Whittaker models, you can uniquely characterize the local Langlands correspondence, which is sort of a surprising statement if you think about things in terms of their classical formulations. Sam, I'm sorry, could you remind me what the plus means? Eventually co-connective. Eventually co-connective, thank you. Yeah, so cohomologically bounded from below, finitely many homology.

**[01:43:53–01:44:41]** p18 · §5.2 · `rem:proof` · 注

I know, it's just, yeah. Yeah. Yeah, I guess the content of the existence statement is that compact objects here map into the plus category down here. Other questions?

**[01:44:56–01:45:37]** p18 · §5.2 · `rem:proof` · 注

I mean, I can comment that, in fact, the argument that shows that this maps into D+, actually also shows it maps into the bounded derived category, so you don't really need to worry. Okay, great. No, but the, yeah, the, like, the difference between these two things are infinitely connective objects, and so, yeah. Okay, other questions? Yeah, so...

**[01:45:40–01:46:11]** p18 · §5.2 · `rem:proof` · 注

Yeah, I guess, again, I want to say this, I really want to emphasise this point that, like, you know, for people who work in p-adic groups, like, there's sort of a big role which is played by, like, the work of Kazhdan–Lusztig on affine Hecke algebras, and then that really got reinterpreted by Bezrukavnikov, who went much, much further, with collaborators also, and one of the real starting points for that subject is, again, that you can really reconstruct everything

**[01:46:11–01:46:42]** p18 · §5.2 · `rem:proof` · 注

from the Whittaker model. And you can think of that, like maybe it's not exactly written in that way, but you can think of that as kind of essentially the same mechanism of playing with t-structures and big objects versus small objects and tells you that geometrically, that categorically, really the Whittaker model somehow has within it a lot more information than it does classically. Suitably understood.

**[01:46:43–01:47:38]** p18 · §5.2 · 题外

Okay, and so now I guess I also want to say just ditto étale and Betti settings. So we obtain these Langlands functors. And now what the geometric Langlands conjecture says is that, you know, well, it says that these various functors are in equivalence. Let me not write it on the board. Okay, I think I think that's probably a good stopping point for today so maybe we should stop 10 minutes early and yeah let's leave it there and we'll kind of go on next time so okay thanks everyone
