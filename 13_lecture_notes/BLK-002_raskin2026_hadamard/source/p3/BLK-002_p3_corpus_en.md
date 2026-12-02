# Sam Raskin，Hadamard 讲座 2026（2026-03），几何 Langlands 的若干方面 · 第 3 讲（3/6）— 英文转写

全讲时长 02:06:59（7619 s）；本文件覆盖 00:00:11–02:06:53。
英文为 faster-whisper large-v3 转写 + `BLK-002_p3_fixes.tsv` 纠错后的结果，
口语未做书面化改写；黑板上写出的公式在文中按纯文本记号出现（`Bun_G`、`coeff_D`、`Rep(G∨)_Ran`…）。
逐块元数据（页码、节、锚点、资料卡）见 `alignment.jsonl`。


## §2.1 尖点性

**[00:00:11–00:01:17]** p7 · §2.1 · `def:ct` · 定义

Well, any questions before we get into it? Okay. Okay, so last time we introduced this Langlands functor, for example, in the de Rham setting, and also in the Betti and étale settings. Maybe I should say restricted. And so I guess I want to start today

**[00:01:23–00:02:59]** p7 · §2.1 · `def:ct` · 定义

by adding more structure into the story, general features of the story. And so this is the theory of Eisenstein series, which we've seen mentioned a couple times already. So let me just do it briefly. So there's a functor we call Eisenstein. Okay, so the setting is I'm going to take M, a Levi subgroup, of G, and I'm going to take a parabolic P, parabolic, of course with Levi equation M, and then the definition is that the functor of Eisenstein series from sheaves on Bun_M to sheaves on Bun_G is given by the formula P lower shriek, Q upper star,

**[00:03:00–00:04:58]** p7 · §2.1 · `def:ct` · 构造

where the notation is given by the diagram takes Bun_P down to Bun_M, so this is Q, this is P, and this goes down to Bun_G. And let me just make one remark. Well, let me make two remarks. So the first remark is that this functor of Eisenstein series is left adjoint to the functor of constant term, which by definition goes the other way. And so I do P lower shriek and Q upper star. And then remark two is that in the de Rham setting, which You know, people... Okay, in the de Rham setting, this constant term star is sort of obviously defined in the sense that in the world of V-modules, you love upper shriek and lower star functors. Those are always sort of... Those are the functors you have in the formalism. And part of the analysis of Eisenstein series, just sort of the initial analysis of Eisenstein series,

**[00:04:58–00:05:45]** p7 · §2.1 · `thm:second-adjoint` · 引子

by Braverman and Gaitsgory implies that the left adjoint actually is defined here. So, in other words, that the left adjoint to this functor exists. That's a yes or no question. You're not claiming that individually the p lower street in the q upper star exists? Right. You're claiming that the composition exists? The composition exists. Okay. Yeah, it's like a slightly subtle statement. Yeah. Yeah.

**[00:05:45–00:06:16]** p7 · §2.1 · `thm:second-adjoint` · 引子

And the other... Yeah, I guess if you... Okay, if you think what the mechanism for it is, just to say a couple of words, I don't know, in case it's helpful. So, okay, what are the issues? So first of all, you want this P lower shriek to exist. That doesn't, but that's one of the enemies. Right, exactly, you want it to. And so in the D-module world, basically...

**[00:06:16–00:06:45]** p7 · §2.1 · `thm:second-adjoint` · 引子

So this is like a representable morphism. Basically, P-lower shriek only really exists as a well-behaved functor if this morphism is proper. And so what you want to do is compactify this morphism, and there's a known way how to do that. It's the Drinfeld compactification. And so that gives you sort of control over the P-lower shriek part. And then if you think what's happening, what you'll do is you'll take the constant sheaf on the Bun_P.

**[00:06:45–00:07:42]** p7 · §2.1 · `thm:second-adjoint` · 引子

and you'll push it forward to the Drinfeld compactification, which maps to both of these and the assertion is that the resulting sheaf, so you shriek, push it forward, that's a good holonomic blah blah blah operation and then the real content is that that object is ULA over the Bun_M and so that's going to tell you that if you sort of do a shriek, pullback, tensor with that object and then a star pushforward, it's going to be the same as star pullback tensor with it, and then shriek pushforward. In particular, the latter is defined. The latter is the thing we wanted. So it's computed by this other formula that kind of manifestly makes sense. Absolutely, yeah. Exactly, yep. Yep, that's exactly the kind of thing that, that's exactly the kind of anxiety that's...

**[00:07:42–00:08:39]** p7 · §2.1 · `thm:second-adjoint` · 引子

behind this comment. Yep. And that's why this isn't some kind of general, well, the general axioms for this in the d-module world will have to do with like, if you want to say when does this kind of thing happen, I kind of just gave an answer out loud. So you can give some sort of general axiomatics, but I would say it's really, the existence of this functor here is really sort of a feature of geometric representation theory in some sense, and not a feature of the general theory of D-modules. You can't just say this and have it exist. Yeah, and for what it's worth, this is actually really also reflected in the setting of Etal-Shieves and Betty-Shieves. So, I mean, there are these formalisms of sort of

**[00:08:39–00:09:39]** p7 · §2.1 · `thm:second-adjoint` · 引子

functors given by kernels, and there's two different notions of functors given by kernels, and this functor is sort of obviously an upper star, lower shriek kind of kernel, but the theorem is saying it's also an upper shriek, lower star kind of kernel functor, so it sort of exists simultaneously in both worlds, I feel like. So it's just to say that these sort of funny features of the d-module setting, you can actually kind of imitate them in the Betti and étale settings, and this kind of assertion has already serious meaning if you kind of set up the formalism in a certain way. Okay, so what is the job of this functor in geometric Langlands? So this is kind of parabolic induction is what you're supposed to think. So it's like

**[00:09:39–00:10:07]** p7 · §2.1 · `def:cuspidal` · 定义

We're trying to understand this category. And one of the things you're supposed to do in representation theory all the time is to understand something about G. You want to just get as much as you possibly can by parabolically inducing from M. And then the mystery always is kind of, so to say, the cuspital part, which is the stuff that doesn't come by this kind of induction procedure. And so the...

**[00:10:08–00:11:14]** p7 · §2.1 · `thm:second-adjoint` · 定理

The theorem, which I want to at least outline the proof of, is that the following diagram commutes... Well, okay, let me maybe hold off on that for just a moment. So there's a spectral counterpart, which is the following procedure. So I take... So we did this already in some sense, but I just want to repeat it in a slightly different way. I said that it was provisional, and now I'm going to say it in a graveyard of chalk down there. So there's a sort of parallel version here. Let me call this the Q∨ and P∨ for the moment.

**[00:11:14–00:11:49]** p7 · §2.1 · `thm:second-adjoint` · 定理

So, well, okay, I guess, let me just give a feeling for the, okay, there are these two pictures which look formally very similar, and I want to say that the geometry is quite different. So, for example, every vector bundle admits many, many, many flags for a curve, on a curve. So if there, you can just find, for example, in the case of GL2, you can find lines, you can find flags, like, where the degree of the sub-bundle is as negative as you want it to be.

**[00:11:49–00:13:04]** p7 · §2.1 · `thm:second-adjoint` · 定理

and so there's sort of this map is sort of highly surjective in this case this map is not at all surjective so anything that's in the image is going to be a reducible local system so the picture is formally the same but the actual geometry I just sort of want to highlight is quite different but so then we define so I said this formula before but I want to just repeated now in the IndCoh setting because we did it in the QCoh setting before and I said it was provisional so there's a functor I spec from here to here and the formula is just more or less the same so you pull back and then you push forward and let me kind of just


## §5.2 范畴化的几何 Langlands 等价

**[00:13:04–00:14:14]** p18 · §5.2 · `rem:cohnilp` · 定义

Mark here that this Q∨ is what's called quasi-smooth. So that implies that this Q∨ upper star exists in the IndCoh world. So let me just say that the existence of upper star functors in the IndCoh world, it works when you have finite torrid amplitude. So I mentioned that during the first lecture. We saw that. To sort of pull back coherent sheaves along the setting, I needed some finite tor amplitude. And maybe let me comment here that the fibers are sort of twisted versions of locus NP, where NP is equal to the radical.

**[00:14:15–00:16:02]** p18 · §5.2 · `rem:cohnilp` · 定义

the unipotent radical of P. Check, apparently. And basically, all I want to say is that by design, by the definition of this Nilp on both sides, this functor really sends IndCoh_Nilp here to IndCoh_Nilp here. And so I remind that this map is proper, and this map is quasi-smooth. have the geometry on the board. Yeah, which is parallel to the fact that this map is smooth and this map is not proper. And so what the theorem says that I'll try to say a couple of words about is the following diagram commutes. So I can take, let me be in the demodule setting for a second. The following diagram commutes.


## §2.1 尖点性

**[00:16:02–00:16:49]** p7 · §2.1 · `thm:second-adjoint` · 注

Okay, it's a construction, so we really have to produce the data of a natural isomorphism. So this is a slightly sloppy way to say it, but okay, and then similarly, and this is our Langlands functor for M, this is our Langlands functor for G. Similarly for the Betti and restricted settings. Yeah, so...

**[00:16:57–00:17:25]** p7 · §2.1 · `thm:second-adjoint` · 注

Okay, so, yeah, I want to comment on the meaning of this. So what is the saying? So, like, I guess, like, what does this spectral Eisenstein operation do? So you take an M∨ local system, so think of, like, a semi-simple local system. I guess, yeah. So it's some semi-simple local system, so think of some just, like, block diagonal matrices.

**[00:17:26–00:17:56]** p7 · §2.1 · `thm:second-adjoint` · 注

And then you consider all the possible ways of lifting that semi-simple local system to a local system for the parabolic. So sort of all the possible, so to say, extensions, all the ways of filling that into upper triangular matrices that reproduce what you were looking at along the diagonal. And then you take the corresponding G∨ local systems.

**[00:17:56–00:18:55]** p7 · §2.1 · `thm:second-adjoint` · 注

kind of a quite natural operation, I would say. It's also maybe exactly the kind of thing which is invisible in the classical laying lens program. So, like, in usual spectral theory, like, how should I say it, you only see, like, sort of Hecke eigenvalues are not able to distinguish like general local systems, general Galois parameters from their semi-simplifications. And so, yeah. So these two are sort of the same at the level of semi-simplifications by definition. So, just a comment. Okay.


## §5.2 范畴化的几何 Langlands 等价

**[00:18:55–00:19:39]** p18 · §5.2 · `thm:action-factors` · 注

Yeah, and so this is saying that operation of kind of, again, considering all the lifts to the parabolic and then integrating over those, saying that that's what corresponds, that's what this geometric Eisenstein series is doing, is it's, you know, it's affecting that on the automorphic side. Okay, questions? There's no comparison between the P side and the local system.


## §2.1 尖点性

**[00:19:39–00:20:43]** p7 · §2.1 · 题外

That's right. That's the... Yeah, yeah, yeah. That's the misleading thing that everyone always... It's extremely tempting to say that, and it's not how it works. You can just... There's a functor also independent of the force of the parabola? The functor is not independent of the force of the parabola. There's... So there's another operation you can do, which is called compactified Eisenstein series. Maybe I'll fumble some words about it at some point. And a wrong but almost correct statement is that the compactified Eisenstein series functor corresponds to pushforward from here to here. So that's just sort of like taking a semi-simple local system for the Levi and considering it as a local system for GCHUK.

**[00:20:43–00:21:52]** p7 · §2.1 · 题外

Can you also use intertwined operators to construct maybe natural transformations between their inductions from those parabolics? Yes. That's kind of exactly one of the key points of this original Braverman-Gaitsgory paper. I do know exactly that. I have the principal case in my head, but I think they... I forget whether they, in general, treat associated parabolics or only conjugate parabolics.

**[00:21:54–00:22:45]** p7 · §2.1 · 题外

But I think probably that... Okay, I'm not sure. But anyway, yeah, a posteriori, all of those things are true. But there's, yeah, again, they're true for that other form. Other questions? Okay, so Dustin asked me to say a couple words about how the proof of this diagram goes, so I'll kind of... No, I didn't. You did. It was at lunch, like two days ago. Yeah, but I didn't ask you to do it. I thought you did. Oh.

**[00:22:45–00:24:00]** p7 · §2.1 · 题外

Okay, well, no, but in the first talk, you're right, you weren't at the first talk, but I told everyone, just tell me wish lists, and I'll try to do the things. I don't have to do it. How does it, like, compatible with the Spectre site? You need to use a compatible ISSA counter to have this diagram compute? Um, uh, no? Wait, okay, sorry, maybe I should... Okay, first of all, I should say it commutes up to cohomological shifts and tensoring by line bundles. So there are slight subtleties there, so I'll just always, once and for all...

**[00:24:00–00:24:33]** p7 · §2.1 · 题外

Yeah, but at the top you don't, you need the Drinfeld compactification. To do what? To do the, to define that, you know, shrink. Well, I don't, so I would say you need the Drinfeld compactification to prove it exists, this functor. But, but see, I wrote down this constant term functor, so it's some functor from here to here, no Drinfeld compactification, and then it's a yes or no question, does it have a left adjoint?

**[00:24:33–00:25:04]** p7 · §2.1 · 题外

general categorical assertion. And then there's a question, how do you prove it has a left adjoint? So, I mean, the theorem is, yes, it has a left adjoint, and the proof goes through the Drinfeld compactification, absolutely. And all the sort of proofs in this world go through the Drinfeld compactification in many ways. But in order to state the diagram, I don't need the Drinfeld compactification if you just accept that the left adjoint exists. Yeah. Does that answer your question?

**[00:25:04–00:26:51]** p7 · §2.1 · `thm:second-adjoint` · proof

OK, let me just say a couple words about how you prove something like this, but less than maybe I'd planned. OK, so let me do the outline. And let me just assume for simplicity that p is equal to b. and M is equal to T, convenience. It doesn't really make a serious difference. Well, it makes a serious difference at some points, but. OK, so first you reduce to showing the following diagram commute. So it's sheaves on G, oops, on M, on T, T-modules on G, and then here is QCoh(LocSys) T∨, but so far it's exactly the same diagram, but then I'm going to put QCoh(LocSys) G∨ here, and I'm going to do this coarse functor, and you're basically reduced to this by definition of LG. I mean, you have to unwind a little bit the homological algebra and make sure certain things are bounded from below, but that's...

**[00:26:52–00:27:50]** p7 · §2.1 · `thm:second-adjoint` · proof

Okay. But I thought your motivation for IndCoh and Nilp was the bottom functor. The bottom what? The bottom functor was not going to work at the QCoh level. I mean, like, I'm just, like, I'm literally just, so to say, like, applying this functor psi. Okay, the diagram does not commute if you, sorry, so, okay, what I'm trying to say is there's, disfunctor, psi, that goes to QCoh, Luxus, G∨. This is generally for a proper map. Oh, okay. For arbitrary pushforwards, pushforwards are intertwined by this thing. Okay, so yeah, the pushforward still exists, but it's just not, doesn't commute with colimits anymore.

**[00:27:50–00:28:15]** p7 · §2.1 · `thm:second-adjoint` · 注

It does commute with colimits, it doesn't have a right adjoint that commutes with colimits. It doesn't have a right adjoint that commutes with colimits, so you can still talk about it. You can still talk about it, and the diagram's still supposed to commute. But let me say, you could have done a parallel thing here with constant terms. So like, if you went... So if you took... What I want to say is, the parallel thing for constant terms...

**[00:28:15–00:28:51]** p7 · §2.1 · `thm:second-adjoint` · 注

You can't be as naive about it, because if you take the constant chief here, you'll get non-zero constant terms when you go down to Bun_T, but if you apply the course Langlands functor, it goes to zero. That's like a serious... The commutation with constant terms doesn't just reduce to this sort of picture, but the commutation with Eisenstein series does.

**[00:29:00–00:29:57]** p7 · §2.1 · `thm:second-adjoint` · 注

Okay, so first we're just showing this. Okay, now... Okay, so the... Okay, what would I sort of... Okay, let me mention something kind of... Okay, so then you can sort of pass to right adjoints everywhere. Oh, I'm saying it wrong. Okay, let me say... What am I trying to say?

**[00:30:35–00:32:32]** p7 · §2.1 · `thm:second-adjoint` · 注

Sorry, just one second. I want to not screw this up too badly. So you pass to what's called the dual categories, and then you have to maybe have a little bit more input. But let me just ask you to believe me the plausible assertion that then what you're reduced to showing is that the following diagram commutes. So I sort of just want to move the QCoh, locus, G∨ up to the left here. So this is going to be this constant term spectral, which is given by the right adjoint formula here. So this is Q∨, lower star, P∨, upper star, or the sort of quasi-coherent version of it. Sometimes you write this.


## §5.2 范畴化的几何 Langlands 等价

**[00:32:32–00:33:13]** p18 · §5.2 · `thm:action-factors` · 构造

And then here this is going down to G modules on G, this is my constant term star, and this is G modules on T, and so what is this functor doing? So this is acting on this Poincaré object, and let me just, I think it's,

**[00:33:18–00:34:02]** p18 · §5.2 · `thm:action-factors` · 构造

I feel like I'm skipping some steps, but I just want to say that this is kind of clearly the same level of difficulty as the statement over there. And so I would say maybe the main step, well, there's sort of two main steps in this argument. So the first is calculate where O goes. And so what is this? So if you do the sort of upper circuit, or maybe I'll do the lower circuit first.

**[00:34:03–00:35:17]** p18 · §5.2 · `thm:action-factors` · 构造

This circuit, so this is this part of my diagram, it sends it to constant term star of Poincaré sheaf. Clear? And then if you run this circuit, so what do we end up with? So we get this object, q-star of O-loxus B∨, well, but kind of like the Langlands dual to that. So if you like, this is what you get by acting on kind of the skyscraper sheaf at the trivial at like the trivial t-bundle. So this is sort of unwinding what LT is. Well, or maybe a better way to say this is this kind of Q∨ lower star of O Oxy's P∨.

**[00:35:18–00:36:43]** p18 · §5.2 · `thm:action-factors` · 构造

and then this is the Hecke action on the Poincare sheath for T and so what we want to do is produce an isomorphism between these two objects and so this needs sort of various geometric inputs and I'll just try to give a little bit of a feeling for it so okay so what's happening here so we have this geometric expression and this is some kind of sheaf that we want to understand and the problem with it is that this Poincaré sheaf is sort of defined with upper stars and lower shrieks and this constant term is defined with upper shrieks and lower stars and when you compose those kinds of functors it's like it's a it's a theorem how you calculate it it's not it's not just for you can't just do like naive base change and so um uh so there's a um

**[00:36:43–00:38:02]** p18 · §5.2 · `thm:action-factors` · 构造

a theorem due to Drinfeld and Gaitsgory, and it's this kind of second adjointness in this world, Bernstein-style second adjointness, and it says that this constant term functor is equal to the sort of shriek version of the constant term functor, but for the opposite parabolic. So here I take Bun_M, I take bun P-minus, I take Bun_G, and I apply this Q-minus, P-minus, and the constant term shriek is equal to this P-minus upper star, Q-minus lower shriek. Well, and again, in particular, this functor is well-defined in the demodule world, and kind of for different reasons than happened for the Eisenstein series. And so now you can calculate

**[00:38:03–00:39:11]** p18 · §5.2 · `thm:action-factors` · 构造

This constant term Schriek, well, you can calculate this constant term star, Poincaré sheaf, as constant term Schriek minus Poincaré sheaf. And now this is something that can be calculated by base change. So I take this Bun_N with the omega, this map down to A1 by the exponential, and then I have this map with the omega. down to a Bun_G. And then I have this P going to Bun_B minus, and this Q going down to Bun_T. And I'm just doing sort of upper stars and lower shrieks along this diagram. And so I can calculate this by base change. And so what is this kind of Bun_B minus?


## §2.1 尖点性

**[00:39:12–00:41:10]** p7 · §2.1 · `thm:second-adjoint` · proof

So what is this fiber product? So this fiber product, let's say for SL2, parametrizes the following sorts of data. So I have a point in this Bun_N^Ω, and then I also have a point in ban B. and I should say that these both give isomorphisms between the determinant of E and O and those should give you the same isomorphism so there are sort of these transverse maps that are kind of measuring how far apart these flags are from each other let me just make that remark and and again sort of by the setup these are actually dual maps but yeah up to this twist by omega this is sort of a map to g mod this is a map from the curve to g mod b minus mod n so it's sort of a twisted notion of a map like that so there's an open inside of here where the two flags are

**[00:41:10–00:42:25]** p7 · §2.1 · `thm:second-adjoint` · proof

and generic relative are generically on x transverse to each other so this is sort of like saying there's this map from x to g mod b mod n kind of twisted by some omega maybe that's the kind of data of a map here and then I'm saying that this is supposed to end there's a minus and then here there's sort of this open point which is n omega b minus mod b minus mod n omega and I want there to be some open u instead of x where this factors through this open point and so this is called Zastava space as far as I understand Zastava is Croatian for flag and it was named by Mirković who's Croatian and

**[00:42:27–00:44:01]** p7 · §2.1 · `thm:second-adjoint` · 注

And it's sort of a very nice geometric setup. So in the example, this corresponds to the diagonal maps being non-zero, explicit open condition. And so you end up with this Zastava inside of this space. And so you do the following check. basically, what am I doing? So I'm taking this exponential sheaf here, I'm pulling it back to this fiber product, and then I'm pushing forward to Bun_T, and you check that the sort of pull push for this fiber product is the same as for Zastava. So this is somehow, let me just say, this is sort of a, it's part of

**[00:44:02–00:44:36]** p7 · §2.1 · `thm:second-adjoint` · 注

This is a familiar pattern in geometric representation theory where when you deal with some kind of Whittaker object and you try to compute some kind of, something like a constant term for it, I mean just when you're playing with Whittaker things on kind of the flag variety, they really kind of only can see the open brew hot cell. So for example, you can talk about Whittaker sheaves on the flag variety and those are all supported on the open brew hot cell.

**[00:44:36–00:45:55]** p7 · §2.1 · `thm:second-adjoint` · 注

And this is kind of modeled on that sort of idea. And so then there's a little bit more geometry, which is that this Zastava space actually maps to some kind of space of divisors. So let me say div x for lambda check pause. So these are divisors. on x, valued in positive co-weights, where positive co-weights means divisors of the form sum ni alpha check i, so these are the simple co-roots, and of course all the ni's are greater than or equal to zero. So in other words, this is just a product over the nodes in the Dynkin diagram of symmetric powers of the, it's a disjoint union of products of symmetric powers with the indexes labeled by nodes of the Dynkin diagram. And then this is mapping down to Bun_T, and the, sorry, the statement is that, nope, other way.

**[00:45:55–00:46:45]** p7 · §2.1 · `thm:second-adjoint` · proof

The statement is that the Zastava space actually maps to this space of divisors. Again, the idea being you get a divisor from this cross map. It's the divisor of zeros of the map. And that's what your divisor will be. And you can kind of clearly read off the data of this L from the data of that divisor. because this L dual, for example, will be omega of one half twisted by the divisor. And then it turns out that this picture of Zastava over the space of divisors, this is actually all local on the curve.

**[00:46:48–00:47:16]** p7 · §2.1 · `thm:second-adjoint` · proof

So it's not really a global statement anymore. So this is something which makes sense for, like, I can talk about the space of divisors for an affine curve. I can talk about the Zastava space for an affine curve. Sort of because everything for the Zastava space is trivialized on some ompen, nothing really, sort of, there's just some, like, bubbles around some finite set of points where all of the action happens. And so the...

**[00:47:17–00:48:30]** p7 · §2.1 · `thm:second-adjoint` · proof

so all of a sudden this sort of problem of global nature becomes a problem of local nature and and then you're really kind of that's the sort of thing that I guess we're good at doing in geometric representation theory and let me just comment that the so the explicit calculation in this case sort of on the Zastava space was actually done in my thesis. Yeah, again, the methods very much are using compactified Eisenstein series and all these kinds of things, but that's what the answer is. What is a compactified Eisenstein? Let me not do it. Yeah, we can talk about it afterwards. Yeah, again, it's... Okay, do you know this Drinfeld compactification?

**[00:48:33–00:48:52]** p7 · §2.1 · `thm:second-adjoint` · 注

You heard the definition. Okay, it gives you a correspondence between Bun_G and Bun_M, let's say. You just pull back, tensor by the IC sheaf up there, and then push forward. So that's the definition. Turns out this IC sheaf is pretty manageable, and kind of, on the spectral side, this is much more like just, again, sort of restriction from...

**[00:48:52–00:49:15]** p7 · §2.1 · `thm:second-adjoint` · 注

It's just sort of like the pushforward from LocSys_{M∨} to LocSys_{G∨}. That's like a slightly lie. You have to be a little bit careful about it. But that idea tends to make a lot of these calculations much simpler. And then you can re-express you. So how is it used in practice? It's compactified. So you can re-express one through another? Well...

**[00:49:17–00:49:51]** p7 · §2.1 · `thm:second-adjoint` · 注

Okay, it's kind of the following thing. So I guess I said the calculation was done, but here's some kind of object, which is like not completely trivial. If you sort of do the compactified Eisenstein series version instead, you basically get just O of locus T check. In other words, you just get the skyscraper sheaf at the origin. And so it's kind of a simpler object. And so you play those two things off of each other in order to... Okay, so you can do these things to kind of compactify things.

**[00:49:51–00:50:18]** p7 · §2.1 · `thm:second-adjoint` · 注

Yeah, that's a reasonable way to think about it. So it's just like the thing you have to calculate is sort of, like, there's some ways of moving between this Eisenstein series and this compactified Eisenstein series. It's sort of what you should think. There are some procedures. And again, it's sort of like, there's some sort of amount of conservation of difficulty that happens in converting.

**[00:50:18–00:50:49]** p7 · §2.1 · `thm:second-adjoint` · 注

If you have a problem about Eisenstein series, there's probably a corresponding problem about compactified Eisenstein series, which are roughly equivalent. Take that with a grain of salt, but it's roughly equivalent. And the problem about compactified Eisenstein series, the thing you have to calculate might just be easier. It might just be this Poincare instead of... Yeah. Is there an analogue of this second adjointness for other elements of the file group? I do not...


## §5.2 范畴化的几何 Langlands 等价

**[00:50:50–00:51:48]** p18 · §5.2 · 题外

I would say no. Yeah. Yeah. Of course, I would be happy to hear I was wrong in some sense, but yeah. Can I also ask you to just say a couple of words about what these shifts and twists you were talking about are? Or how they come in? Sure. So let me just say one word about that. Oh, I lost it. Okay. So when I did this spectral Eisenstein series, there's like there's LocSys P∨ mapping down to LocSys M∨ and that's this quasi-smooth morphism and so you have like upper star functor but you also have an upper shriek functor which is the same up to tensoring by a line bundle it's like that that kind of issue is so is it like do you have to at some point extract the square root of this twist or is it

**[00:51:48–00:52:28]** p18 · §5.2 · `thm:action-factors` · 注

I want to be careful because I didn't prepare the normalizations.

**[00:52:33–00:53:37]** p18 · §5.2 · `thm:action-factors` · 注

let's see if I can say I would kind of say the following so I like my experience with this stuff is that like there are various diagrams you want to have commute in this whole story so like yeah you would like that one just to commute but but also like you would you would also like like this Poincaré sheaf to just correspond to to um O, for example. But already there are sort of choices about what this Poincaré sheaf is. So you push forward the constant sheaf, I said, in some global setting, but there's also a natural functor from the local Whittaker category to D of Bun_G, which is also a version of Poincaré series. And this version of the functor, it's going to...

**[00:53:37–00:54:06]** p18 · §5.2 · `thm:action-factors` · 构造

send the unit object in like RepG-Check or in the Whittaker category for the FN gross money to basically the same Poincaré sheaf, but there's a cohomological shift because it's not sensitive to the dimension of Bun_N, which has the genus of the curve entering in, which is kind of the constant sheaf did. So you're going to see something about like maybe omega on Bun_N versus the constant sheaf on Bun_N entering in in that setting. And so already kind of for what the Poincaré sheaf is, it's a little bit defined up to cohomological shifts itself.

**[00:54:06–00:54:36]** p18 · §5.2 · `thm:action-factors` · 构造

But then, anyway, I would just say there are sort of these commuting diagrams you want about like Whittaker coefficients, about like Eisenstein series, about Kac-Moody localisation, and each of them, like, it's hard to make the cohomological shifts and twists, like, consistent across all three of them. And so when you simplify one of them, the other two pick up some kind of annoyances. That's the general problem.

**[00:54:38–00:55:23]** p18 · §5.2 · `thm:action-factors` · 构造

That's the technical point. So all of them have their little room for ambiguities, and it's a little bit, a little bit, yeah, I mean, you see this also in this Ben-Zvi, Sakellaridis, Venkatesh stuff, where they're sort of, I think, they have a little bit of a science for, around these, again, line bundles and cohomological shifts, sort of like for each.

**[00:55:24–00:56:27]** p18 · §5.2 · `thm:action-factors` · 构造

each one of these like relative Langland settings or something I think you you kind of always see it it has its own little obstructions in some way that's my at least that's what's in my I am worried about this stuff um uh okay so that was step one I guess I don't completely want to um uh spell out step two but let me just kind of give a feeling for it so what's the issue so the issue is okay What you want to do is upgrade this diagram to be acted on everywhere by QCoh of LocSys_{G∨} so that just computing the diagram on the single object works. That's not quite sufficient here. So let me just say step two is

**[00:56:31–00:57:43]** p18 · §5.2 · `thm:action-factors` · 注

So you refine the diagram above. So what you try and do is something kind of strictly harder than prove this diagram. Call it partially enhanced. So it turns out that there's a canonical way to upgrade the Eisenstein series functor to actually... So this was done by Braverman and Gaitsgory.

**[00:57:49–00:58:47]** p18 · §5.2 · `thm:action-factors` · 注

And so what they did is, so to say they computed like the Hecke action on this Eisenstein. So what you can do is you can run this i's and sine constant term. Oh, it's kind of, you can do it dually in both directions. But what they sort of did is you can say, okay, suppose I apply a Hecke functor on Bun_G and then take the constant term of that. What's the result going to be in terms of Bun_T? And kind of the diagram I was saying before, it doesn't like, kind of means the question doesn't quite make sense well, anyway because the answer is not expressible purely in terms of maybe I should say it the other way so if you do this Eisenstein series operation from here to here you can do a Hecke operator for

**[00:58:53–00:59:23]** p18 · §5.2 · `thm:action-factors` · 注

Also, also, okay, so you can try to ask, let me say it the way I was saying it. So you say this constant term operation, and you want to sort of formulate the question of what happens if you apply a Hecke functor on Bun_G and then take the constant term down to Bun_T. And there's a classical answer for this in automorphic forms, but, well, if you believe the philosophy, it doesn't quite, okay, like, part of where the philosophy came from was exactly this analysis, and

**[00:59:23–01:00:59]** p18 · §5.2 · `thm:action-factors` · 注

and what they said is that there's somehow some extra symmetries that actually any object of any object of whenever you apply constant terms it carries some sort of extra symmetries it has an action basically of the object I erased of sort of functions on this locus B check and and so that's sufficient to give an upgrade to this functor and this this is sort of by design QCoh of locus G∨, linear. And so then you try to prove that this diagram can be mutes, but to do that, you just need to know where O goes. So, because now it's a diagram of quasi-cohobloxus G∨ module categories. Okay, so that was the sort of outline of the argument. Questions? Okay. Oh, it was like, I didn't ever really need it. Well, okay, I guess there's a couple points. So one is, what's done in my thesis is for B. It was just,

**[01:00:59–01:01:26]** p18 · §5.2 · `thm:action-factors` · 注

So, and the corresponding calculation in the case of general parabolics was done in a recent paper of Hayash and Feyergman. I guess, yeah, even, in some sense, all of this theory was really only done by Braverman and Gaitsgory originally. Like, that's the sort of original sin. They did it in the case of the Beral. And Feyergman and Hayash, very nice paper.


## §2.1 尖点性

**[01:01:27–01:02:17]** p7 · §2.1 · `thm:second-adjoint` · 注

sort of reinterpreting a lot of these things but also extending to the general parabolic setting and so yeah and they have an alternative way of doing this calculation but they also reduce the corresponding calculation for parabolics to the Borel case I have both things in there in that paper but also it's just to slightly simplify the discussion so like Where the Zastava space lives, it's a little bit more complicated. It's some sort of positive Hecke modifications for M instead of... Like the space of divisors, of effective divisors, is kind of like... Like for GM, it's like two line bundles. One's embedded into the... It's like, okay, maybe O is embedded into some other...

**[01:02:17–01:03:21]** p7 · §2.1 · `thm:second-adjoint` · 注

line bundle. That's one way to think about the space of divisors. And what appears as the base for this Zastava space is some sort of Hecke modifications for the Levi, so it's just a slightly more complicated story. But yeah, no serious, super serious points. Are there any questions? So what's your life from quasi-coherent to Betti? It seems to me that, well, tensor should be like some push forward. Here it's kind of like on the...

**[01:03:21–01:04:29]** p7 · §2.1 · `thm:second-adjoint` · 注

Okay, so what this is explicitly is you can take this... Okay, so maybe I should have said that LocSys B∨ over LocSys T∨... Okay, so I said the fibers are sort of like LocSys N∨, yeah? And that's kind of a quasi-affine stack, so it has... Quasi-coherent sheaves are the same as modules over its global functions. So this is... Actually, it turns out to be modules over this object inside of QCoh of, well, inside of D of Bun_T. So, like, this category is modules over this inside of here. That's kind of the relative version of what I was just mumbling. And so, what this is really saying is, like, this algebra acts on anything coming as, anything arising as constant terms. And so, yeah, so you kind of, I guess I...


## §5.2 范畴化的几何 Langlands 等价

**[01:04:29–01:05:29]** p18 · §5.2 · `rem:proof` · 注

There's also a notion of advanced constant term that's purely used, like their IGP stuff. Yeah. Yeah, that's why there's this P here instead. So this is partially enhanced. Yeah, so you can sort of imagine trying to factor this Eisenstein series. Okay, what the enhanced Eisenstein series? Okay, that whole story is about kind of changing the target of what sort of constant terms you take. So here I was saying this partially enhanced thing goes through locus B check instead of locus T check.

**[01:05:29–01:06:07]** p18 · §5.2 · `rem:proof` · 注

The fully enhanced one goes through the formal completion of LocSys_{B∨}, well, the formal completion of LocSys_{G∨} along LocSys_{B∨}. So the sort of space which is physically the same as LocSys_{B∨}, but infinitesimally the same as LocSys_{G∨}. So that's what it does. Yeah, I think the general philosophy is that this partially enhanced thing can be slightly more elementary to set up.

**[01:06:07–01:06:34]** p18 · §5.2 · `rem:proof` · 注

At least in the global setting, it's somehow more elementary and it's a little bit easier to wrap your head around. And it's also sufficient for all applications. However, to really kind of have...

**[01:06:42–01:07:13]** p18 · §5.2 · `rem:proof` · 注

At various points in the theory, it's convenient to really have local analogues of all of these objects. And the local analogues are kind of, they're like simpler in some regards and more complex in other regards. And when you're dealing with them, it's basically as hard to do the partially enhanced version as to do the fully enhanced version. There's not like actually major simplifications that come there. So we dealt with all of this IGB stuff in the paper.

**[01:07:17–01:08:28]** p18 · §5.2 · `rem:proof` · 注

Other questions? No, I would say what they do is they construct this functor, and then I'm kind of explaining how to... So step two is kind of to first say that you're allowed to talk about this object. And now, you get a simpler problem than the one that's above, a formally simpler problem, which is to show the commutativity of this diagram. So this diagram is automatically commuted? Sorry, linear. All functions are linear. And you just need to check it? You just need to check it commutes on one object, and then you sort of refine slightly that calculation. Other questions? Okay, so I want to...

**[01:08:29–01:09:41]** p18 · §5.2 · `rem:proof` · 注

maybe make one comment on what I think of as what I see as the simplest point of view on geometric Langlands conjectures problems in terms of like what kind of thing are you supposed to do so this is it's not exactly the way the argument's given I don't know that like Dennis would cosign onto this point of view, so take that with a... That's why I'm putting my name here. But I just sort of want to say a little bit how I think these things should go. So I want to give a little bit of development just to give you a sense for what kinds of things do you need to prove.

**[01:09:41–01:10:45]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

The kinds of things we end up proving are often more sophisticated than what I'm saying and maybe eradicate certain points, but I still want to maybe just share this. So there's a sort of basic definition. Let me first give a theorem, which is due to myself and Joachim. And let me comment that this is a little bit the coarse version. And I'll say something about a more refined version later. And so it says that this category of D modules on G is compactly generated by two classes of objects.

**[01:10:45–01:12:27]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

Okay, so you take this Poincaré sheaf and then you apply Hecke functors to it. And then you can take a compact object here. And the second thing is you apply compactified Eisenstein series to the same sorts of objects. Or you can just say Eisenstein Maybe in practice it's just as easy to say you take Eisenstein series applied to a compact object for a proper parabolic. So this is a more refined statement than this maybe. But it's basically applying one. You just get this from this by induction. But I want to say in practice you sort of can view everything as coming either from Eisenstein series or from this Poincaré sheaf. And yeah, this is a theorem I talked about in Paris a few years ago, and so I'm not going to do it again.

**[01:12:27–01:13:38]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

but yeah so it's again we've sort of discussed two classes of objects inside of sheaves on Bun_G so far and this is saying that these two classes together suffice and it's a let me let me say that this is a somewhat like subtle theorem so for example like it's really sort of more naturally proved for this Shv_Nilp category in a lot of ways and then you use this kind of equivalence principle to deduce this version of the assertion. Well, the hard thing isn't that these are compact, the hard thing is that they generate. Absolutely, so this is like, so this is like saying, take a perfect complex on LocSys_{G∨}, tensor with O,

**[01:13:38–01:14:52]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

That's like perfect complexes. Is it okay? And then this is like I's spec of perfect complexes. Okay, the singularities are concentrated at the boundary. So in my first talk, the way I defined IndCoh_Nilp was just to say apply I's spec to perfect complexes for all Levis. Yeah, yeah, okay, let me just finish the statement. So, just for context or whatever, so there's this kind of maybe general subtle notion due to Arinkin and Gaitsgory of coherent singular support, very lovely theory, lots of amazing ideas there, but one of the real upshots, one of the main theorems from their first paper about this stuff is that, like, I mean it's a very geometric theorem, but what it says in this example is that

**[01:14:52–01:16:39]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

IndCoh_Nilp is compactly generated by I-spec of perfect complexes. Sort of the idea is that, yeah. If you have like a nilpotent endomorphism that sort of always gives a flag. Exactly. Yep. Yeah. I wanted to ask, what is the basic element in a loop? Give the reason. Okay, I mean, it's a digression. So for me, like, there's this Hitchin fibration, yeah, and so generically over the Hitchin base, Okay, there's the Hitchin fibration, and it has a section, and sort of the structure sheaf of that section is what corresponds to this Poincaré sheaf. At least generically, the fibres are like abelian varieties, and sort of translations by those abelian varieties, and then this Poincaré sheaf corresponds to sort of like the unit section of those abelian varieties, and these Hecke operators correspond to translations along the abelian variety using the group structure, and so...

**[01:16:39–01:17:12]** p18 · §5.2 · `rem:proof` · 注

on the fiber. And so this is sort of roughly saying that, you know, you get everything just by starting with delta at one and then translating using convolutions on a group and completely ignores the Eisenstein part of it. But that's because, I don't know, we were working away from the bad locus, but also, I don't... So you mean that's how I should think about this result rather? This kind of picture doesn't have a version?

**[01:17:12–01:18:06]** p18 · §5.2 · `rem:proof` · 注

I don't know exactly what category to take. On the level of functions, there isn't a lot of statement. Okay, so for GLN, there's a corresponding statement, which is that if you have a cuspidal automorphic form, then it has some non-zero Whittaker coefficients. Oh, okay. So that's what the corresponding statement is. That statement is false for general reductive groups, but in the geometric setting it still holds. But you can say that any generic L-packet, as its conjunction, contains a generic representation. And any classical L-packet, I assume, should be generic, right?

**[01:18:06–01:18:35]** p18 · §5.2 · `rem:proof` · 注

Yes. So, in other words, this one series is all the particular things, all the particular parabolic inductions, and all that remains, as always, is the Eisenstein series and the residuals. Is it a classical interpretation of this theorem? That is a good classical interpretation of the theorem, and you can sort of imagine... Yeah, and I guess part of that interpretation is that what we say is that in geometric Langlands there are no L-packets, so...

**[01:18:35–01:20:12]** p18 · §5.2 · `rem:proof` · 注

That's one of the mottos which is reflected here, so that extra bit of analysis. which means that this conjecture in general, one theorem out of the L-packets is generic in the Hopi-Satake. In some sense, the category of representations of the p-adic group affects something larger. And these let you move within the L-packet. And so this is kind of, you can also think of it as reflecting that idea that L-packets were really just a manifestation of a symmetry that we didn't know how to articulate before. Oh, I'm allowed to do this one. What was that?

**[01:20:15–01:21:19]** p18 · §5.2 · `rem:proof` · 注

Oh, it's exactly the same, just you put the nilp. But the proof is that basically, like, again, we did all of these things for like, let's see. So at least the way we did it, we really worked in this Shv_Nilp setting and used input from topology and also used input from Lie algebras, so like sort of de Rham theory. And so... I would say we sort of worked in this setting that touches both de Rham and Betti of Shv_Nilp, and then used this kind of equivalence principle I said yesterday to deduce theorems about arbitrary D-modules, but just as well about arbitrary Shv_Nilp. Did this paper of Nadler and, was it Taylor? Did they prove this directly in the Betti setting, or was that a different aspect of your work that they would prove? Different aspects.

**[01:21:19–01:22:22]** p18 · §5.2 · `rem:proof` · 注

So I guess one of the features is that if you take this Whittaker coefficient functor from sheaves and nilp to vect, then there's kind of a few statements. So on this sheaves and nilp category, it's t-exact, and it commutes with Verdier duality, and moreover, if you start with a concrete perverse sheaf or something, Now you get like a vector space. It has some dimension. And that dimension turns out to be the order of the characteristic cycle at some point. And so we sort of gave a little bit ad hoc proof of that. And they gave a very nice geometric proof of it. So this is the idea that these Whittaker coefficients on Sheev's nilp are like a microsupport. And that was sort of essential.


## §5.1 Whittaker 系数

**[01:22:22–01:22:54]** p16 · §5.1 · `def:whittaker0` · 注

to this argument because, you know, this gives you kind of a different way of thinking. Like, the hard part here is, like, suppose you have, like, a cuspidal sheaf, then you want to show that it has some non-zero Whittaker coefficients, and this really translates that into a problem in geometry. So it's like, you need to say that up to dealing with Hecke functors, you can make a certain character, like, the characteristic cycle at some point non-zero, essentially. And that was what the rest of the argument was about, if that makes sense.

**[01:22:55–01:23:35]** p16 · §5.1 · `def:whittaker0` · 注

Yeah, but Jeremy Taylor has some improvements to this now also that work. Like the part where we did the algebras, I think he can do with modular coefficients now and things like that. So they've been a nice development since then. Yeah. Okay, so these are kind of the generators. And then our goal is to understand what happens to these generators. So let me give a...


## §5.2 范畴化的几何 Langlands 等价

**[01:23:35–01:24:42]** p18 · §5.2 · `thm:categorical-ultimate` · 定义

A quick definition. So I'm going to call it AG. So it's a certain quasi-coherent sheaf in LocSys_{G∨}. And this is, by definition, LG of this Poincaré sheaf, or LG course. And this is an important object in the theory, so let me sort of unwind this. So I can think about this QCoh of locus G check, again, this acting, and this category of D modules on G. Well, I guess now I'm in the DRAM setting. And if you think what this A, so in particular, that implies that D modules on Bun_G is actually enriched over QCoh of locus G check. So whenever you have a monoidal category and a module category,

**[01:24:42–01:26:16]** p18 · §5.2 · `thm:categorical-ultimate` · 定义

assuming certain, you know, representability that's always true by adjoint functor theorem here, this category becomes enriched over this category. And so I can form the internal endomorphisms, well, basically this LG course was more or less designed to be the sort of internal endomorphisms from the Poincaré sheaf. And so what that tells you is that this AG is the kind of internal endomorphisms of this Poincaré sheaf. And so what we see, first of all, is that this AG is really an associative algebra in this symmetric monoidal category. It receives a map from epsilon, from oloxys, let's go with eta.

**[01:26:16–01:27:41]** p18 · §5.2 · `thm:categorical-ultimate` · 定义

to this AG. So this is the unit map for the algebra structure. And if I want to think concretely about what this AG is, so first, if I want to compute, let's say, the global sections of AG as a sheaf, so this is Ham from O-Loxus-G-Czech. into these internal endomorphisms of the Poincaré sheaf. And so what is that? That's just POM from, it's just endomorphisms of the Poincaré sheaf itself. Or if I wanted to compute maybe global sections of like, let's say one of those evaluation bundles, the kind of thing I might want to compute, oops,

**[01:27:42–01:29:03]** p18 · §5.2 · `thm:categorical-ultimate` · 定义

So sort of by that duality game, I'm led to consider objects like this, or again, maybe sort of integrals of objects like this. And this I can compute in more or less the same way. So this is going to be, what do I want to say, like, hom from O into this EVX tensor with these internal endomorphisms, and then that's just Ham from the Poincaré sheaf into this like TVX acting on the Poincaré sheaf itself. Sorry Sam, I'm I guess a bit confused. So this, any, so LG of Poinc shriek.

**[01:29:03–01:29:33]** p18 · §5.2 · `thm:LG` · 定理

It's supposed to be LG, not coarse, it's supposed to be the structure sheaf, right? Yeah. Okay, so then this is something that maps to this weight. So I feel like this unit map should be pretty close to an isomorphism. Yeah, okay. Expect Ada is an isomorphism. Yep. Yeah. Okay, so I want to say the main work is to show that Ada is an isomorphism. Yeah, maybe it buried the lead. That's right.

**[01:29:33–01:30:24]** p18 · §5.2 · `thm:LG` · 定理

but yeah so you're saying always it's a really important algebra object yeah it's funny not to say this this is the main work you have to do let's compute this and i'm trying to say like what like what kinds of things are you um uh trying to do when like what data is is here in this ag, if you want to unwind it, yeah? Like, so, just to give a sense for it, trying to say, like, what is this object concretely? It's sort of something that, like, okay, I should think about by this duality game, where I tensor by sheaves, and then...


## §5.1 Whittaker 系数

**[01:30:26–01:30:57]** p16 · §5.1 · `thm:casselman-shalika` · 注

and then take global sections. That's what determines a sheaf on quasi-coloxis and I'm saying what that really does is compute Whittaker coefficients of Hecke operators applied to the Poincaré sheaf. Some people know there's this Casselman–Shalika formula that tells you pretty explicitly what this object is. It's some other kind of Poincaré sheaf but actually what you see on the spectral side is a little inexplicit here and what you see on the geometric side is also pretty inexplicit.


## §5.2 范畴化的几何 Langlands 等价

**[01:30:57–01:33:06]** p18 · §5.2 · `rem:proof` · 注

And so it's not a priori super easy to compare the two things. Yeah, and so I want to indicate the following claim. So suppose you know that eta is an isomorphism. So then the geometric Langlands conjecture follows. Okay, so this uses some ingredients we didn't give yet, but maybe I'll still just try to indicate. So let's take this category of d-modules on Bun_G, and then I'm going to write temp here, and this is going to be the category of d-modules on Bun_G, modulo

**[01:33:06–01:34:35]** p18 · §5.2 · `thm:categorical-ultimate` · 注

the kernel of LG course. And the sort of more refined version of our theorem says that this category has a local description in terms of the sort of Hecke action on a dimaran Bun_G. or this is now the derived Hecke category and this is for any choice of point so you just so a priori this is some huge very subtle business about like global Whittaker coefficients of some automorphic sheaves but I'm saying actually you can just choose a point consider the Hecke action based at that point do some homological algebra considerations and that's going to

**[01:34:35–01:35:44]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

that's going to tell you exactly which sheaves were in the kernel of this functor and and moreover let me just say there's sort of a lot that's known about dealing with this spherical Hecke category and so this kind of makes checking properties about things in this It makes this kernel feel much more explicit. It gives you a number of tools for proving things about it. For example, that's where this theorem comes from. You check that this sort of local condition is incompatible with being cuspidal. Just one point. You choose any point at all. Yeah, it's a purely local property. Yes. Yep. Yeah, so again, maybe...

**[01:35:45–01:37:19]** p18 · §5.2 · `thm:categorical-ultimate` · 注

not a priori obvious from the definition but it's a it's a quotient but the quotient has a left adjoint just fully faithful exactly yep yep and so then using this local description plus properties of what's called miraculous duality this is something which is due to to Drinfeld and Gaitsgory. You prove the following. With these D modules on Bun_G, and then I take the compact ones, and then I embed this into D modules on Bun_G, and then project onto this tempered category, prove that this is fully faithful. Yeah, maybe also for your question, it's worth saying that the...

**[01:37:19–01:37:54]** p18 · §5.2 · `thm:action-factors` · 构造

If I think of this as a subcategory, then the Poincaré sheaf is in there. The Poincaré sheaf is tempered. Just not a surprise. But again, it follows from this. Basically, I want to say this definition is like the worst possible definition for checking anything, and the explicit description is the good one, and what the theorem should really be thought of as saying is you define this locally, and then we say that it has this description, that it corresponds to this global Whittaker coefficients thing.

**[01:37:56–01:39:35]** p18 · §5.2 · `thm:LG` · 注

Yeah, but if you think of it as a subcategory, it's exactly the subcategory you get from these kinds of objects. So that's maybe the, again, another equivalent picture. Nope. Okay, so then you get the following picture. So there's this sort of category of sheaves on Van G that's tempered. This has some version of this LG sort of tempered, so this, like, This functor, well, is rigged. This goes to QCoh of locus G check. This is my coarse functor. So I have this functor from here to here. And what do I want to say? So this LG temp has left adjoint, which is sort of, again, acting on this

**[01:39:40–01:40:44]** p18 · §5.2 · `thm:LG` · 构造

acting on this Poincaré sheaf again, which, yeah, I should emphasise, is, like, the reason this works is because the Poincaré sheaf is tempered, if I think of this as a subcategory. And, and also this LGTemp is a conservative by the, so it sends, the only objects it sends to zero are zero. And so this is by FR result. And so the op shot is that this category of tempered D modules, the sort of job of this AG was that this is equivalent to these AG modules inside of QCoh of OXSG check. So this is what Barbeck gives you.

**[01:40:44–01:42:17]** p18 · §5.2 · `thm:LG` · 注

simplified version of bar back in the setting tells you this exact theorem and so that implies that if eta is an equivalence then that implies that LG temp is an equivalence and so then you get the following picture so you take this B modules on Bun_G which is compact this now embeds into this wait did I say this? yeah This embeds into this category of demodules on Bun_G, tempered. This is now equivalent to QCoh of LocSys G∨. And so we end up with an embedding here. And you can ask, what's the essential image? And the essential image, basically by design, is LG, well, take a little more space. So in fact, we already,

**[01:42:17–01:43:33]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

kind of no, so it's, let me say, Karubi-generated, don't even really need to say Karubi here, it's fully faithful, or generated, so it's just basically Karubi-generated by the following objects, so there's this LG course of these objects, Poincaré sheaf, and so this is the same as this spectral localisation of V, tensor with O, because I'm assuming that AG is equal to O. Let me put it as AG, and then this is loke spec of V. So in other words, these are objects which are just sort of in perf of loke cis G check. It's exactly the class of objects I get in this way. And then I have these Eisenstein series.

**[01:43:33–01:44:52]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

of compacts, and I apply this functor here, but I said that this is some kind of spectral Eisenstein series of compacts, well, LG for M, nah, LM, of these compacts, and so, well, this is just sort of I-spec of this Coh_Nilp of Luxus M∨. And so all of these together imply that the image is exactly this Coh_Nilp. And so kind of, so one way you can imagine this story is that I would say like, I think historically what happened is that Valenson and Drinfeld said that D modules on Bun_G should be pretty close to quasi-coherent sheaves on LocSys_{G∨}. They understood that it was true for a torus, and I think that they

**[01:44:52–01:45:45]** p18 · §5.2 · `rem:cohnilp` · 注

Understood at some point that if you try to start thinking about natural compatibilities of this diagram, it starts looking a little bit weird away from irreducible local systems. And then Arinkin and Gaitsgory explained that you can make this, you can replace this QCoh(LocSys) G∨ by this bigger category, IndCoh_Nilp. I guess I want to say that you could have also imagined an alternative history where instead they said that you should, well, they kind of did say this also, but that you could shrink the category on the left to these tempered objects and then say that that's equivalent on the nose to QCoh of locus Sg check. That's tempered geometric Langlands. And the tempered geometric Langlands, there's sort of, at least like in order to prove it, you don't need to say any words about Eisenstein series.

**[01:45:45–01:47:08]** p18 · §5.2 · `rem:cohnilp` · 注

But then the kind of first hour of the talk about Eisenstein series was explaining that you can reconstruct the thing we call the geometric Langlands conjecture from the tempered version plus compatibility with Eisenstein series. Okay, so I wanted to explain that stuff. Questions? Yeah. It's not visible in what I've told you today. I think if I had 20 minutes, I would be able to explain that, but maybe I'll put it off until Monday. I want to explain the miracles of the de Rham situation. But so far, this outline...

**[01:47:08–01:48:15]** p18 · §5.2 · `rem:proof` · 注

You can take it to the bank or whatever. Anytime you want to prove geometric Langlands, like, this is, in any given form, I kind of claim that this is more or less what the sort of problem is, is that the most important thing is to prove that this O is equal to this AG. That's the main content of the equivalence, and then, you know, there's compatibilities with various operations you might do which are sort of additional wrinkles you can put on it but you should think of that as like as the content and yeah I guess I want to okay maybe let me make one comment about that so I was saying like in order to probe this AG again the content is computing these sorts of endomorphisms right

**[01:48:15–01:49:42]** p18 · §5.2 · `thm:LG` · 注

Okay, I'll leverage that into a discussion which will be useful for later. Yeah, sorry, I'm just thinking what I want to say. So let me do a kind of sample calculation. So what I want to claim, and this is going to be really in the DRAM setting, and then we'll discuss that. is that the global sections of this AG are just scalars. So for me, global sections is always R-gamma. And let me say that this is if the genus of the curve is at least 2 and the group G is adjoint. It simplifies. You can do the calculation in the non-adjoint case also, but yeah.

**[01:49:44–01:50:59]** p18 · §5.2 · `rem:proof` · 注

And so this is saying something about like, yeah, probing this AG. So, OK, I guess I want to make a, yeah. So here's the, so here's basically what happens. So let me give the outline. So, OK, so this group T acts on this Bun_N^Ω. That was just built into the. The definition, so any twisted version of Bun_N carries an action of t. And this Poincaré sheaf actually has a description, which follows from some standard properties of exponential sheaves, related to a formula I wrote yesterday, this Kirillov model.


## §5.1 Whittaker 系数

**[01:50:59–01:51:52]** p16 · §5.1 · `def:whittaker0` · 构造

So, let me say this, um, this Bun_N^Ω with the circle on top is the locus where the character is non-zero. So, remember, I have this character psi, which maps down to A1, and I just take the locus where it's non-zero. And then the statement is that this Poincaré sheaf is actually always equal to the following thing. So it's J1 lower shriek of the constant, chief, oops, J1 lower star of the constant chief, followed by J2 lower shriek. This is just a, so if you think what's happening, you should take

**[01:51:53–01:52:24]** p16 · §5.1 · `def:whittaker0` · 构造

The exponential sheaf here, and then you sort of first shriek push it forward down to this space, and then shriek push it forward down to this space, and I'm saying when you do that shriek push forward, you're averaging with respect to the torus here, but what you'll end up with is actually the star extension of the constant sheaf. Yep, yeah, and it's just as true in the Betti setting.

**[01:52:30–01:54:03]** p16 · §5.1 · `def:whittaker0` · 构造

Yeah, I mean, this is kind of the definition. I mean, this would almost be the definition. If the group is not adjoint, then you also see some other local systems with finite order monodromy. OK, so now when the genus is at least 2, this Bun_N^Ω mod t, well, it's contained inside of Bun_B with some sort of fixed degree. I guess the degree is what? ρ∨ times 2G minus 2, which is contained inside of Bun_G. And this turns out to be actually a locally closed embedding. So it's a harder-to-understand strata. No, when, okay, so this is kind of closed.

**[01:54:03–01:55:15]** p16 · §5.1 · `def:whittaker0` · 注

So the way this is working is like this maps down to point mod t, which embeds into Bun_T, and this is closed, and there's a point here, and this Bun_N^Ω goes here. This is kind of why t acts in some senses because of this square. B is n, t is semi-direct product n. Yeah, so this part is just a closed embedding, and so When I need to compute the endomorphisms of this Poincaré sheaf, so that's going to imply that the endomorphisms of this Poincaré sheaf are just the endomorphisms kind of of the first step, the J1 lower star of the constant sheaf, which itself, that was an open embedding, so this is just endomorphisms of the constant sheaf on this Bun_N^Ω mod T. Oh, I think...

**[01:55:15–01:56:46]** p16 · §5.1 · `def:whittaker0` · 构造

closed, but of course it's locally closed. No. Sorry, that step is closed. That's locally closed. Phew. OK, so now let's unwind what this is. So I guess let me do an example for a second. So suppose that my group is PGL2. So then this bun and omega I explained was kind of R-gamma of x with coefficients in omega with a shift by 1. And so this is some A1. So that's sort of my H1 omega times some unipotent gerb, so some copy of BGA. And then inside of here, I have my product of BGAs.

**[01:56:50–01:58:00]** p16 · §5.1 · `def:whittaker0` · 例

Inside of here, so that's coming from the H0 of the curve, but it doesn't affect the endomorphisms of sheaves in any way. It doesn't affect the sort of topology. So this Bun_N^Ω with the circle, so I'll just kind of contract that gerb and just imagine I was working with this space instead. Now this Bun_N^Ω circ, this corresponds exactly to A1 minus 0, and my torus X, so this is just a copy of GM, in this case, and this acts simply transitively. In general, up to BGAs, the way this bun-n omega is going to look is that it's just a product of copies of H1 of the curve, product of copies of

**[01:58:02–01:59:25]** p16 · §5.1 · `def:whittaker0` · 例

product of copies of A1 up to BGAs. Oops, that's what I wrote. So this is just product over the nodes of the Dynkin diagram. Oh, god, I made a mistake here. Did I? Sorry. Sorry, I should have said, this is actually the locus where each of the psi i's are non-zero. And so now this Bun_N^Ω, it corresponds just to the product of copies of A1 minus 0, and again, it's exactly the same picture. There's this torus which acts simply transitively here.

**[01:59:28–01:59:55]** p16 · §5.1 · `def:whittaker0` · 构造

And so what I see is that when I compute the endomorphisms of this Poincaré sheaf, I just actually get scalars. That was it. It was like the cohomology of a point is all that entered in. And so you can just do this calculation. Of course, you can see I'm using many special features. I'm using that the group is adjoint, which is not a serious point here. I'm using that the genus is at least two, which is, I would say, a serious point here.

**[01:59:55–02:01:07]** p16 · §5.1 · `def:whittaker0` · 注

For example, it's not true in low genus. And, um, uh, but you know, it's like, okay, that's exactly the point I want to make. I didn't use that I was in the de Rham setting, but this calculation is irrelevant in the Betti setting, because what you needed to compute was actually, like, really this AG is going to be this Poincaré sheaf_Nilp. And so that object, what I would expect, so, um, uh, so like, at least, um, a posteriori, After geometric Langlands, this corresponds to saying that, you know, like, well, it's again R-gamma of LocSys G∨, so this is some simply connected group, and the genus is still at least two, coefficients in O is just scalars. I'm saying that there are no non-constant functions on the moduli space of de Rham local systems.


## §5.2 范畴化的几何 Langlands 等价

**[02:01:07–02:01:33]** p18 · §5.2 · `rem:proof` · 注

And that's very, very special to the de Rham setting, because normally you just take a loop, take an element of the fundamental group, and you take traces and some representations, you get many, many functions. So the Betti moduli space is sort of, it's almost affine, it's affine moda reductive group. And so it has many, many, many functions. Well, I just told you a bunch of them.

**[02:01:33–02:02:47]** p18 · §5.2 · `rem:proof` · 注

And so the simplicity of this calculation, it's sort of, it's really, really a genuine feature of the de Rham setting. And so for me, this is one of the places where the de Rham setting is really essential. It's kind of, it's like, in my mind, it's kind of like, trying to do Fourier inversion or something. So you kind of want to say that when you integrate all the characters, you get the Dirac delta at one. And this is like some very baby version of that kind of assertion. This is the baby version? Okay, in this setting, you need more complicated assertions, but yeah. Well, it's some... See, this AG, it's something like...

**[02:02:51–02:03:11]** p18 · §5.2 · `thm:LG` · 注

It's some sheaf over this modulized space of local systems, and you're trying to probe its size, right? And so at every local system, it has some fiber, and that fiber is very hard to control. That fiber is sort of like the algebra that controls the Hecke-Eigen sheaves for the given local system. And so, like, what are you going to do with that?

**[02:03:11–02:04:35]** p18 · §5.2 · `thm:LG` · 题外

There's nothing you can say about it, but I'm saying that there is something you can say, which is that if you sort of integrate over all of those fibers, then you just get a one-dimensional vector space. And so that's useful. It's so small, but yeah. And so it lets you kind of probe these multiplicity problems. Ultimately, this is responsible for the fact that the fiber at every point is non-zero, and also that the fiber at every point is one-dimensional, which is the thing you're trying to show. Well, one-dimensional implies non-zero, but that's for your question. It's kind of, yeah. So, we'll talk more about it next time. Oh, I went over. Sorry about that, but yeah, thank you. How to understand this tempered description, local description, why it doesn't depend on the point? Why doesn't it depend on the point?

**[02:04:36–02:05:17]** p18 · §5.2 · `thm:categorical-ultimate` · 注

Okay, so you can... I mean, here for me is like the most intuitive explanation. So there's some Hecke functor you can define at the point that checks are you tempered at the point or not. So it's some Hecke functor, but it's in the derived... So the local condition is something like the action of derived Hecke category factors will quasi... Yes.

**[02:05:17–02:06:11]** p18 · §5.2 · `thm:categorical-ultimate` · 注

take the unit object project it down to quasi-co and then project it back or embed it back into IndCoh That'll map to the unit object, and then you take the kernel of that map, something like that. And so if that kernel acts by zero, then the other map was an isomorphism, and that's the same as the condition you said. So in other words, there's some stupid object you can write down in the derived Hecke category. I think it's... Okay, let's... Yeah. But it's something. It has some description. It doesn't matter what it is. It's some Hecke operator, some object of the derived Hecke category.

**[02:06:11–02:06:42]** p18 · §5.2 · `thm:categorical-ultimate` · 注

that determines whether or not you are, like, it's vanishing on your object is the same as temperedness of the object. And moreover, this description of this object is sort of manifestly independent of the point. Yeah, it sort of fits into some family of Hecke operators over X, which is locally constant in X, locally constant in the point. And then you, for example, on the Schief-Nilp category, it's going to map you into Schief-Nilp tensor, this lease on X thing.

**[02:06:43–02:06:53]** p18 · §5.2 · `thm:categorical-ultimate` · 注

But therefore, if it vanished at one point, it vanished everywhere. So, that's basically the argument. And then you can reduce to the Shv_Nilp setting.
