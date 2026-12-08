# Sam Raskin，Hadamard 讲座 2026（2026-03），几何 Langlands 的若干方面 · 第 6 讲（6/6）— 英文转写

全讲时长 02:11:41（7901 s）；本文件覆盖 00:00:00–02:11:34。
英文为 faster-whisper large-v3 转写 + `BLK-002_p6_fixes.tsv` 纠错后的结果，
口语未做书面化改写；黑板上写出的公式在文中按纯文本记号出现（`Bun_G`、`coeff_D`、`Rep(G∨)_Ran`…）。
逐块元数据（页码、节、锚点、资料卡）见 `alignment.jsonl`。


## §5.2 范畴化的几何 Langlands 等价

**[00:00:00–00:02:16]** p18 · §5.2 · `thm:categorical-ultimate` · 引子

Okay, let's get started. Okay, so last time I said that for x over a field of characteristic p, smooth and projective, there exists some union of components, LocSys_{G∨}^{restricted} prime. such that this category of sheaves with nilpotent singular support on Bun_G was equivalent by some Langlands functor to this IndCoh_Nilp of LocSys_{G∨} restricted prime and I said that this implies that the space of compactly supported automorphic forms is then isomorphic to global sections of LocSys_{G∨}^{arith} with coefficients in its dualising sheaf where this LocSys_{G∨}^{arith} is the base change. Okay, so I guess I'm going to give a

**[00:02:16–00:02:46]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

It's sort of convention. Well, I'm going to try to mostly ignore the primes because it's not going to matter for anything in the discussion today. Also, we're going to be mostly on the spectral side today anyway, so it doesn't really matter. At some point, I'm going to... Well, we're going to keep automorphic forms in the back of our minds, and you can just add the primes as needed.

**[00:02:49–00:04:01]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

expected to be. It should be everything. Yeah, exactly. It should be that you can ignore the prime. You definitely can ignore the prime for GL_n. And, yeah. So this, the difference is just sort of like, in some sense it's the question of given a Langlands parameter, does there exist a corresponding automorphic form? Okay, so there's a few, a couple motivations for it. I want to, So next, but the overall goal is to make the right-hand side more explicit. This global sections with coefficients in the dualising sheaf. And so there's a couple motivations. So one was that yesterday, Mitchie asked the following. So we have this QCoh of LocSys_{G∨}.

**[00:04:01–00:05:36]** p18 · §5.2 · `thm:categorical-ultimate` · 注

restricted, so that means the geometric thing, this maps to IndCoh, this is a functor that preserves compact objects, and you can put Nilp if you like, and this gives rise, via a trace of Frobenius, to a map from functions on LocSys^{arith} to sections of the dualising sheaf, and the question was, sort of like, what does this map look like in practice? So that was one just sort of question that was, I don't know, staring us in the face and the other motivation is that in pretty large generality Arthur formulated multiplicity conjectures that should describe the space of automorphic forms

**[00:05:50–00:06:52]** p18 · §5.2 · 题外

And it's not clear where these are on the right-hand side. And so what I want to do is analyze the right-hand side to death in order to understand what's really happening for what this isomorphism is really saying. Questions? No, because you need the map to preserve compact objects in order to get a map on traces. So the trace formalism, what it said is that if you have this functor from C to D and it has a right adjoint, so it...

**[00:06:52–00:08:00]** p18 · §5.2 · `thm:categorical-ultimate` · 引子

it's supposed to have a continuous right adjoint which is in practice the same as this functor preserving compact objects and you have this endofunctor T and this endofunctor S and you're given a natural transformation what was it? probably FT to SF yes then this gives rise to a map of traces some sort of canonical map like this. That's the general formalism. And so the point is, when you map QCoh to IndCoh, it satisfies that hypothesis of having this right adjoint, which is very essential for getting the map, even though it's not in the setup for this intertwining part, well, it's not in this part of the setup. The right adjoint is absolutely necessary to get the map of traces, and yeah, so you don't, that works for this functor, but not for the other functor.

**[00:08:03–00:10:04]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

other questions but yeah we'll see that as an important subtle point okay so so what I'm going to do is define so yeah so we're just sort of purely on the spectral side I'll keep with the G∨ mostly to keep things motivated but yeah so maybe the first theorem is the following so yeah and I should say maybe everything today is is joint with Dennis and Vincent okay so first let me sort of formally answer let's use question see he's not here okay And then we'll get into a little bit finer structures, but this theorem already gets you pretty far, so I can reference it with a number. So the first thing is that, okay, this isomorphism kind of miraculously tells you that the right-hand side is concentrated purely in cohomological degree zero, which isn't an obvious feature, and it's an extremely roundabout proof of that fact.

**[00:10:05–00:11:01]** p18 · §5.2 · `thm:categorical-ultimate` · 引子

but let me say following you can also work directly with functions and the statement is that this is in cohomological degree zero is a actually reduced commutative algebra so just it's in it's in degree zero there's no cohomology it's a usual algebra and I'm saying it has no nilpotent elements The next thing is that this basic map from O to omega is actually injective. Sorry, but do you know that without the prime independently of everything that...

**[00:11:01–00:12:22]** p18 · §5.2 · `thm:categorical-ultimate` · 引子

We need to do global sections of omega that it's constituted in degrees zero? Okay, we're going to do finer statements and those imply that. Okay, but just purely formally the statement. Purely formally I'm cheating, absolutely, yeah, but it's, I follow it, it's, yeah, but also it's, I'm in my convention of ignoring the primes and so, yeah, purely formally that you're correct, yep. And then the third statement is that Under this Langlands equivalence, this element 1 inside of global sections of LocSys with coefficients in O corresponds to the Poincaré function, which is equal to the function of the Poincaré sheaf. And let me remind that this global sections of LocSys with coefficients in O

**[00:12:22–00:13:37]** p18 · §5.2 · 题外

was called the excursion algebra. And so what this says is that we get the following sort of picture. So there's this space of compactly supported functions on Bun_G(F_q), these automorphic forms. It's the same as global sections of LocSys_{G∨}^{arith}. There's a prime if you want, but I'm going to stick hard to my conventions. And then here there's the subspace. And over here, what are you getting? So you're getting the excursion submodule generated by the Poincaré function. And it turns out that this is actually a free module of rank one, is kind of what this picture is saying. Questions? Is it possible to give some kind of...

**[00:13:37–00:15:12]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

description of the non-compactly supported functions on the Langlands dual side. That's... That seems to make... Really? Yes, well, we did say something about... We said something about pseudo-Eisenstein series, which is as good as saying something about Eisenstein series. Let me come back to both of these questions soon. Okay, so... a little bit more generally the so I'm going to define a filtration on this category IndCoh_Nilp so in other words just a sequence of a nested sequence of subcategories indexed by dual nilpotent elements nilpotent orbits

**[00:15:13–00:16:13]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

So namely, the filtration term for E on this IndCoh_Nilp is going to be, by definition, I think, no surprise, is that this... I'm sorry, there's restricted everywhere. Do anything that makes sense. Why do we have to write it? I know, I agree. I mean, if it's prime, it's easier to write than the R, yes. No, no, no, I mean, it's... Of course you're correct. It's because there's somehow people can genuinely get confused about the difference between the LocSys^{restricted} and the LocSys^{arith}, so I sort of want to be systematic about the difference. Of course,

**[00:16:13–00:16:48]** p18 · §5.2 · 题外

I only talk about, when I talk about IndCoh, I'm talking about the geometric theory, when I'm talking about functions and things like that, I'm talking about the arithmetic theory. Except for a couple days ago when we talked about functions on the de Rham stack, on the de Rham version of LocSys. But that's not what we're doing today. It's just, the difference between the two things is very essential. Whereas the difference between the prime and the not prime is not essential today.

**[00:16:50–00:18:06]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

Okay, so I have this filtration by a series of subcategories. So what is this? So the way the Arinkin-Gaitsgory theory works is that you get a category IndCoh_λ of a stack y inside of IndCoh y whenever y is quasi-smooth. and lambda is contained inside of what's called the minus one shifted cotangent space to y and so when y is equal to any version of local systems but on a curve then this minus one shifted cotangent space is the data of a local system plus a section phi inside of the cohomology of the adjoint local system

**[00:18:07–00:18:47]** p18 · §5.2 · `thm:categorical-ultimate` · 注

with a shift by two. And if you're being really careful, then there's sort of, in some sense, a Tate twist by one also. There's some duality, which you can ignore because it's talking about the geometric theory. And so what I'm saying is, in this case, this IndCoh_Nilp, it's this thing for lambda being, oh, I should have said lambda here is closed and conical.

**[00:18:50–00:19:53]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

And it's this thing in the case when lambda is the locus of sigmas and phis such that phi is nilpotent. So that's an equivalent description. And then I can say more generally that phi, I guess for me, Nilp_E is, or let me put a less than or equal to E just for my own sanity for a second. This Nilp_{≤E}. By definition, a local system, sigma, like a G∨ local system, is a functor from representations of G∨ into local systems on X, like lisse sheaves on X. And so I just take the adjoint representation, and I get some honest local system. So I can't talk about the cohomology of a G∨ local system. To do that, I need a representation and addition.

**[00:19:53–00:20:51]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

but if we're talking about GL_n what this means is this is a rank N local system on X and this is the just endomorphisms of that local system that's what G check sigma is in that case so okay so there's so this is some version of like the moduli space of Higgs bundles but in in a which is the cotangent space to Bun_G but it's it's in some local systems analog instead okay so Nilp_{≤E} is the data it's the pairs sigma and phi such that phi restricted to any point x is in the orbit closure of e so so the zeroth term of my filtration this is just when

**[00:20:51–00:21:51]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

so that corresponds to the zero nilpotent element that's asking for IndCoh sheaves whose singular support is zero and part of the Arinkin-Gaitsgory theory is that that's just this QCoh of LocSys to check restricted fill of the sort of principal nilpotent is exactly IndCoh_Nilp and in general I have some kind of nested sequence of subcategories, I'm not going to try and draw the diagram, indexed by these nilpotent orbits and their natural poset structure. One thing you can try to do is to take several nilpotent orbits such that neither of them contain the closure of the others, and define and take a category of local systems such that the restrictions contain the closure of all of them, although it's

**[00:21:51–00:23:29]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

I don't totally... Okay, this is true, this is true. So, so really, um... I should say this a little bit better, you're correct, that what my stratification is really indexed by is sort of like downwardly closed subsets of the nilpotent cone mod t-check. That's a better formulation of what this is getting at. But what I'm really going to care about is say similarly for Nilp_{<E}, so I ask that it be in the orbit closure minus the orbit. And so now by trace of Frobenius this gives a filtration on global sections of LocSys_{G∨}, Omega and so on these compactly supported functions of

**[00:23:29–00:24:55]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

on G(F_q) as well. So let me just give a couple orienting comments about that. So first of all, an example is when G is, I guess, SL_2, then this Fil^0 of compactly supported functions is going to map to compactly supported functions on G(F_q). And now this maps to my field E, Q̄_ℓ, which turns out to be the associated graded piece for the principal nilpotent element. What is this map? This map is just integrate the compactly supported function. And so these are the set of functions whose integral is zero.

**[00:24:56–00:25:49]** p18 · §5.2 · `thm:categorical-ultimate` · 构造

Well, integral is integration. And integration, the Bun_G(F_q) is really a groupoid, so every point carries some automorphism group. And so you should weight the point by one over the order of the automorphism group. So you weight against the natural measure on this space when you do the integration. The Poincaré function, can you explain how it sits with respect to this filtration?

**[00:25:49–00:26:22]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

Yeah, it's in the zeroth term. That was basically, so, yeah. So is the zeroth term equal to the orbit of the excursion algebra under there? That's right. So what this is saying is that this is isomorphic to the excursion algebra for G∨ in this case. That's sort of this general thing for vill0, where the element 1 inside of here corresponds to this Poincaré function. Yeah.

**[00:26:22–00:27:28]** p18 · §5.2 · `rem:concrete` · 构造

conveniently does have the property that its sum is zero. Does that answer the question? Okay. So that's the picture. amazing question yeah okay first of all yeah so that the filtration basically like this filtration at the categorical level was preserved under the action of QCoh of LocSys G∨ everywhere if you tensor by a perfect complex you stay in this subcategory and so therefore this filtration is a filtration by modules over the excursion algebra and you can ask what do you get and so let me tell you

**[00:27:28–00:29:15]** p18 · §5.2 · `rem:concrete` · 定义

So let me take IE to go from SL_2 to G∨, the Jacobson-Morozov SL_2. It's not wrong to write an S, is it? Is it Z? Associated. And I'm going to always let HE be, by definition, the centraliser of this homomorphism inside of G∨. He is, we'll call it, a linearly reductive group. So, in other words, it's possibly disconnected. Maybe disconnected, but its connected component is reductive in the sense we've been discussing. So, and I guess I'm always going to consider LocSys_{H_E}

**[00:29:15–00:29:59]** p18 · §5.2 · 题外

arithmetic, mapping to LocSys_{G∨} arithmetic via a certain slightly funny map due to Arthur. So there's an obvious map in this direction because HE maps to G∨. And that's not the map I'm going to use. So what I do is I take sigma and HE local system. So let me say this a little bit. lazily, so this is the same thing as a representation from W_X, from the Weil group for X, to HE of Q̄_ℓ.

**[00:30:01–00:31:11]** p18 · §5.2 · `rem:concrete` · 注

And I can think about that as the same thing as a representation from the Weil group times SL_2 into G∨, which gives rise to, so this is sort of my sigma, and this is my sigma times this IE. And then What I'm going to do is then, so I restrict this map along the map from the Weil group times SL_2, no, the Weil group into the Weil group, give myself a mistake yesterday, did that, times SL_2, which sends an element G to itself, and then the matrix, which is the absolute value of G to the one-half.

**[00:31:11–00:31:41]** p18 · §5.2 · `rem:concrete` · 构造

and then this is the absolute value of G to the minus one-half where absolute value means I take the Weil group it maps to Z and then I map this to let's say E^× by sending 1 to Q and this is my absolute value map and I can also make sense of absolute value to the one-half because secretly I chose a square root of Q

**[00:31:48–00:32:25]** p18 · §5.2 · `rem:concrete` · 构造

Do you have a conceptual explanation for this funny map? Yeah. Ultimately, it comes from this Tate twist. But I haven't said anything about the funny map. It's just that when I think about LocSys^{arith}, that's always going to be the map that I want to think about. And so what we're going to do is we will construct... But that Tate twist, you didn't really, I mean...

**[00:32:25–00:33:05]** p18 · §5.2 · `rem:concrete` · 注

The way you define LocSys_{G∨}^{arith}, the Tate twist shouldn't actually appear, right? I haven't, I haven't said anything, right? So it doesn't... Like, yeah, you have to kind of twist more, or, yeah, or what's it say? I mean, there's this notion that the Langlands parameter needs a cyclotomic twist as well, that you have to kind of put into the definition in principle.

**[00:33:07–00:33:44]** p18 · §5.2 · `rem:concrete` · 构造

This is the cyclotomic twist. Yeah, you're putting it in there. But when you say cyclotomic twist, are you thinking of the local picture? I think there's something kind of confusing there about, there's like, in that situation there's kind of two SL_2's in some sense, and here there's just one SL_2. Yeah, but still, I mean, if you literally calculate the cotangent space to your stack, then you don't see any Tate twist just because you didn't put any, I mean, at no point did you put any Tate twist in anything.

**[00:33:44–00:34:44]** p18 · §5.2 · `thm:LG` · 定义

Oh, it's because of Tate duality, or sorry, local, it's because of duality on the... Yeah, it's because of duality on the curve, yeah. So what I'm saying is, the precise statement is like, Frobenius acts on this y, and if you want to describe the cotangent space Frobenius equivariantly, then you need the Tate twist. right okay i understand that thanks yeah i retract my comment but but it has but we haven't we haven't used that cotangent space in any serious way so it hasn't occurred in any construction we've done so far well i mean well i hope we'll um no no i'm i'm exactly hoping that we'll get there yeah um uh okay so what we'll do is we'll construct

**[00:34:44–00:36:07]** p18 · §5.2 · `thm:LG` · 注

something I'll call LE, which is a line bundle on this LocSys_{H_E} arithmetic. Actually, it has the property that its tensor square is equal to O. LE is actually equal to O if E is even. And then the theorem is the following. So there exists an isomorphism between the square E of global sections of LocSys_{G∨} arithmetic with coefficients in omega. So this is isomorphic to global sections of locus of HE with coefficients in LE. And this is isomorphism of modules over the excursion algebra. And I say there exists an isomorphism, there exists a canonical isomorphism, and I'll...

**[00:36:07–00:37:39]** p18 · §5.2 · `rem:concrete` · 构造

hopefully tell you how to construct it before the day is over and then the second thing is that this so you can ask what is this like like make this more explicit and then the second thing is that there exists a decomposition of LocSys_{H_E} arithmetic into two pieces. And so it's a two connected components. And the statement is that this is equal to 0. And this is equal to a, well, finite.

**[00:37:40–00:38:41]** p18 · §5.2 · `rem:concrete` · 注

It's isomorphic to global sections of LocSys_{H_E^+} arithmetic with coefficients in O, maybe a little non-canonically. So is everything we're ever going to discuss here concentrated in degree zero? Oh, yeah, that's a great third point. So this filtration is actually by sub-objects, et cetera, et cetera. Right, and so the maybe really important third point, is that this global sections of LocSys_{H_E} coefficients in L is, well, okay, corollary, this is concentrated in degree zero. So basically, I told you before, I mean, there's this stuff about like linearly reductive, but really the theorem I stated before about being concentrated in degree zero works for linearly reductive groups.

**[00:38:43–00:39:58]** p18 · §5.2 · `rem:concrete` · 构造

So then from this and some kind of induction you also deduce that all of these less than or equal to E guys also live in degree zero. Right, exactly. So the corollary is that this filtration on the filtration on global sections of G∨ arithmetic coefficients in omega we constructed was a filtration in the usual sense So, okay, this filtration we constructed on this in the derived category was a filtration in the usual sense, which means all terms are in degree zero, and all maps are injective. This is a filtration indexed by a poset. This is a filtration indexed by a poset. Yep. So other than that part, yeah, but if you talked about...

**[00:39:58–00:41:46]** p18 · §5.2 · 题外

A filtration indexed by a poset in like 1950, it would be the same notion. Filtrations indexed by posets must be in Bourbaki, right? Yeah. Let me make a remark, which is that very, very a posteriori, it seems there exists a roundabout proof that, I mean, okay, I'll just put one very just to be, there exists an argument that I learned from Daniel Lee Huerta, but I guess it's an obvious thing to well-educated people. Okay, there exists an argument that in this everywhere unramified situation, this LocSys_{H_E} arithmetic plus is actually equal to LocSys_{H_E} arithmetic, meaning that you kind of could ignore that whole business about pluses and minuses, but I'm...

**[00:41:50–00:42:55]** p18 · §5.2 · `rem:concrete` · 注

I sort of want to forget this fact because philosophically the story doesn't need it and I think that it's a little bit more. If you're trying to extract knowledge from this situation about how Langlands is supposed to work or something, I think that it's better to forget that fact. Oh, it can't be in those cases. Yeah. This is something... Yeah, it just...

**[00:42:56–00:43:50]** p18 · §5.2 · `rem:concrete` · 构造

I can tell you very briefly the recipe. So let me say a little bit more about this decomposition, which will make your question more obvious. So you ask yourself, are you in the even component or the odd component? What should you do in order to check this question? So first, I'm going to tell you, pass to your semi-simplification. So you take a local system and just, maybe it wasn't semi-simple, semi-simplify it before running the algorithm. So now you have a semi-simple, that's in the same connected component, so it was fine. So now take your semi-simple local system and run the following game. So take this LE and restrict it to the classifying stack associated to that point. So that's a copy of the classifying stack of the automorphism group of your local system.

**[00:43:50–00:44:28]** p18 · §5.2 · `rem:concrete` · 构造

your semi-simple local system. And so in that way, this is actually really like a μ_2 torsor. So what you're going to get is a map from the automorphism group of sigma to Z/2. Now what you need to do is check, is that homomorphism trivial or non-trivial? If it's trivial, then you're in the even component, and if it's non-trivial, you're in the odd component. And so in particular, when LE is equal to O, that local system was, that μ_2 torsor was trivial, and so there was nothing to do.

**[00:44:28–00:44:57]** p18 · §5.2 · `rem:concrete` · 构造

So everything was even in that case. Yeah? For the underlying field for the local system, it must have a non-positive characteristic, right? It must have a zero characteristic. Yes. Because otherwise, for Venus, we have a twist, right? So there's an assumption everywhere that my field has characteristic. I'm working with Q̄_ℓ sheaves everywhere. Yeah, in the story. And Q̄_ℓ-valued functions. So we restrict that basically to Betti and de Rham, right? No, this is a Natal.

**[00:44:57–00:45:26]** p18 · §5.2 · `rem:concrete` · 构造

story, so that I can work in positive characteristics. So my field K has positive characteristic. What I was saying in the beginning of the talk, which was continuing from last time, is that we have fully faithfulness of the automorphic to Galois direction and characteristic P for étale sheaves. And so... If we have a positive characteristic, won't the Frobenius automorphism have a twist? But positive...

**[00:45:26–00:45:56]** p18 · §5.2 · 题外

Maybe we can discuss afterwards. So there's two fields here. One is the field my curve lives over, my group G lives over, and that's for me an algebraic closure of F_q in this case. And I need that in order just to talk about Frobenius at all. And then the second field is kind of my coefficient field. So like all of my sheaves, all of my local systems, they all live over that second field, and that's Q̄_ℓ.

**[00:45:56–00:47:56]** p18 · §5.2 · 题外

That's the situation. And there are various twists involving Frobenius, like the one I maybe just erased, but yeah. Yeah. Okay. So, other questions? Okay, so now I guess I want to discuss the application to automorphic forms. So the first thing is, I guess, let me So I have this filtration, and let me consider the associated graded of this space of compactly supported functions. And this I'm going to call fake automorphic forms. I haven't constructed LE, so it's... I just claimed that it exists, yeah. We blackboxed it for now, and also...

**[00:47:56–00:49:06]** p18 · §5.2 · 题外

There exists an isomorphism as such a weak statement. So yeah, I should, before the end of the talk, fill in those kinds of details. I agree. There is an argument that LocSys_{H_E^+} is equal to LocSys_{H_E}. This is a statement, right? Yeah, this is a statement. Yeah. So it means this minus one is unbeatable. It means... the minus the minus yeah the minus part is empty yeah the the basic idea is like so here we have some character that that um uh um uh here we have some character kind of of of the stabilizer groups like i was saying before and that character is um uh is what controls the plus and minus part of the story i haven't told you the construction of the character yet but i will

**[00:49:06–00:50:06]** p18 · §5.2 · `rem:concrete` · 构造

and also Arthur constructed a similar character and I would say I mean using epsilon factors and so like and so the way the argument goes is like first you compare our character to Arthur's character which is not a I mean it's like a routine calculation They're not obviously the same, and they have different flavours, and then second, use this formula for epsilon factors as products of local terms, tells you that actually, if you have a symplectic local system on a global curve, it's sort of clear to see that you get some kind of epsilon factor, which will be either 1 or minus 1, but in fact it's always 1 by this factorisation formula. That's the phenomenon that's happening here.

**[00:50:06–00:51:11]** p18 · §5.2 · `rem:concrete` · 定义

So it's ultimately like comparing what we do to what Arthur does with epsilon factors and then second using this funny factorization formula for the epsilon factors. I'm confused with the logic. So this corollary, like this thing is concentrated in degree zero. How did you get it? How did I get that? Well, so... Okay, so what I... The first corollary. Yeah, by the isomorphism there. By the isomorphism. So what I'm saying is the associated graded term is first of all global... Is it somewhere? Okay, from the first corollary to the second corollary is fine, like the first corollary. So what I said earlier in the talk, part of theorem one, was that these local systems, global sections with coefficients in O, is concentrated in degree zero. That works for general linearly reductive groups. Yep.

**[00:51:11–00:52:13]** p18 · §5.2 · `rem:concrete` · 构造

exactly and this also is supposed to answer Dustin's question from a long time ago how do I know global sections with coefficients and omega is n degree zero oh oh I see because it's filtered in terms of things which are in global sections of O yeah yeah um yeah and I should say maybe that all of this stuff about being concentrated in degree zero and the structure of these global sections, it all heavily uses Deligne's theory of weights and Laurent Lafforgue's theorem that sort of every local system is ι-mixed, which I guess hopefully we'll get to discuss more soon. But I want to say that there's sort of, that's a heavy theorem. Okay, so I called these fake automorphic forms.

**[00:52:13–00:53:33]** p18 · §5.2 · `rem:concrete` · 构造

Let me just kind of comment about this naively for a second. So remark one is I want to say that the constant function one is an element of this sort of thing here. So this is the constant function. That's not really a meaningful statement. But what I can say is, for example, look, the associated graded was like the top associated graded term for a simply connected group anyway. It's always going to be just this one-dimensional vector space. The map is always going to be given by summing. And so I can sort of pretend that this is some incarnation of the constant function itself. And on the GUR〔?〕, it makes sense. Yep, exactly.

**[00:53:33–00:54:48]** p18 · §5.2 · `rem:concrete` · 构造

and remark two is if you imagine working in L2 L²-completions where you should sort of really descend everything to Q maybe using the standard conjectures or something and then complete of course the filtration splits and so I would say that sort of for Dustin's question about can you work with some or is it possible to do some version of this theory with non-compactly supported functions. I would say that's a confusing question. Definitely lots of us were confused about it for a while, and now I would say that the right thing to consider isn't the space of non-compactly supported functions. The right thing to consider is the associated graded, and then to sort of pretend that these fake automorphic forms are honest functions, which is something that should be...

**[00:54:50–00:56:03]** p18 · §5.2 · `rem:concrete` · 构造

No, it doesn't, yeah, that, yeah. Well, what I'm saying is that what I expect is that you can descend this filtration over Q. Actually, I guess now that's a theorem. Sorry, I have to be careful in saying that. No, sorry, it's a theorem that the excursion algebra descends over Q. It's very reasonable to expect that this filtration itself descends over Q. So we're talking about vector spaces defined over Q̄_ℓ. Maybe Q adjoined the square root of Q is necessary. Let me just say Q adjoined the square root of Q. I'd rather have it descend to a totally real field, basically.

**[00:56:06–00:57:11]** p18 · §5.2 · `rem:concrete` · 构造

because then then I mean we're talking about like well at that point we're talking about functions that maybe maybe Q bar versus totally real fields not necessary no yeah I want to keep it okay so so then we're talking about like that's telling you that then you can pass to the real numbers or to C there's some obvious inner product on this space just sort of summing F times G bar you can take L²-completions and I'm saying I expect that to be a well-behaved operation in this situation, and that would then split the filtration. Well-behaved operation, for example, in the sense that if you pass to the closure of... So you take the L2 completion of these compactly supported functions, then pass to the closure of each of the terms in the filtration, and then intersect back down.

**[00:57:11–00:57:48]** p18 · §5.2 · `rem:proof` · 注

with the compactly supported functions, I think you should get back the original filtration you started with. There's still a well-defined question of whether these extensions split modules over the excursion algebra. Yeah, but it doesn't. It doesn't. Yeah, you can't, like just this, in this case of SL_2, you can't split this filtration. But what would your L2 story be doing?

**[00:57:49–00:58:46]** p18 · §5.2 · `rem:proof` · 注

Well, then you split it by taking the function 1, which is in the L2 completion of compactly supported functions. And that would still be... Then you expect that to be linear over the excursion algebra? Yeah. I mean, I'm just saying it's like you're passing to some orthogonal piece, so it's completely functorial. It's a splitting of modules over the excursion algebra, yeah, but only once you do the completion. Okay, yeah, yeah, yep, yep, that's, yeah, sorry, maybe I misunderstood. Oh, yeah, okay, I understand your point, yeah, yeah, yeah, but it doesn't split as much, yeah.

**[00:58:50–00:59:46]** p18 · §5.2 · `rem:proof` · 注

Yeah, so, like, maybe let me comment about this for a second. So, I mean, you can talk about, like, what are the eigenvalues of the excursion operators on this one-dimensional vector space. They're going to be the same as for the constant function 1. No surprise. So that's, like, this feeling that it is the constant function. I mean, of course, it's like inner product against the constant function in this case. And then, in addition, what do I want to say? There's a, so if you split this, obviously, in an excursion equivariant way, the resulting, like, function in here would be a Hecke eigen function. And there's a lemma due to Vincent Lafforgue that actually every Hecke eigen function is, that's compactly supported.

**[00:59:47–01:01:22]** p18 · §5.2 · `rem:proof` · 注

is cuspidal, that just sort of for free being an eigenfunction forces cuspidality. And so, yeah, I would have to correspond to it. honest eigenfunction. All the eigenfunctions in the L2 story will show up as eigenfunctions in the fake automorphic forms. Yeah, exactly. Okay. So similarly, define YI. Let's define the fake discrete automorphic functions as those with as those fake automorphic forms that are locally finite under the excursion algebra action. So that means that if you take this

**[01:01:22–01:02:41]** p18 · §5.2 · 题外

take your function and take the span, this should be finite dimensional. And let me maybe make one remark here. So if this F is in Ger_E, then you can see that, so there's sort of an action of this excursion algebra for H also on F, and you can see that this is finite dimensional as well. The map from these H local systems to G local systems is finite.

**[01:02:47–01:03:52]** p18 · §5.2 · `rem:concrete` · 定义

okay so now there's a well okay first of all I guess I should say at some point the remark that this is all supposed to just be kind of you know encoding exactly Arthur's ideas about what automorphic forms look like so so what you should say at this point is that kind of maybe like at first approximation what you might think the Langlands conjecture says is something like there's a bijection between automorphic forms of some flavour and some kind of Galois parameters of some flavour and we would sort of enhance that to the statement that compactly supported automorphic forms is just the same as functions on LocSys and what Arthur's supposed to tell you is that first there's a correction involving this Arthur SL_2 so this is telling you that

**[01:03:52–01:04:20]** p18 · §5.2 · `rem:concrete` · 构造

Well, and second, there's a correction involving these epsilon factors, these sorts of signs. And that's exactly what this is supposed to be telling you. Up to this version, up to this thing that you have to get confused about the filtration versus its associated graded. So it's really sort of describing fake automorphic forms, which are as good as automorphic forms for these purposes.

**[01:04:20–01:05:41]** p18 · §5.2 · `rem:concrete` · 构造

Well, it's... I mean, sort of most... Everything here is locally unramified, so if you just... If you see what the formula is saying in that case, he says that there's this character of the automorphism group into μ_2, the automorphism group of your Langlands parameter, or of your Arthur parameter, and... and the multiplicity formula is telling you that the multiplicity is either 1 or 0 depending on the sign. So that's sort of exactly what was written here. And that's just literally unwinding what the formula says when all of the local terms are kind of trivial. Other questions? Okay, and I guess when I write what I said on the board above, so Vincent Lafforgue,

**[01:05:41–01:07:12]** p18 · §5.2 · `rem:concrete` · 定理

That's this nice Lemma, his work on the stuff that if you take cuspidal forms on Bun_G(F_q), so this is functions defined just like in the global situation so there are these constant term maps and these are the compactly supported functions whose constant terms are all zero or not compactly supported. These cuspidal functions are exactly the locally finite vectors and maybe here I should assume G is semi-simple at various points for convenience just otherwise you have to say some extra words about the centre. Okay and sort of one of the

**[01:07:12–01:08:29]** p18 · §5.2 · `rem:concrete` · 定理

big applications of this stuff is that so suppose you have a point in this Ger_E of LocSys H-E arithmetic which is this sort of fake well let's say that this is an eigenfunction yeah well let me even think of it as a compactly supported function an eigenfunction for this, or even better, for the excursion algebra for this HE. So in this case, we obtain a semi-simple homomorphism from this Weil group into this HE of Q̄_ℓ as the corresponding eigenfunction.

**[01:08:30–01:09:06]** p18 · §5.2 · `rem:concrete` · 定理

or what's the same, we get this map from SL_2 times the Weil group into a G∨ of Q̄_ℓ, so to say. This is really SL_2 of Q̄_ℓ. And with the property that this is the sort of Langlands parameter defined by Vincent Lafforgue.

**[01:09:10–01:10:43]** p18 · §5.2 · `rem:concrete` · 构造

but let me call this up top the Arthur parameter or I'll also call this the Arthur parameter and the nice thing is that this this Arthur parameter is automatically is actually irreducible meaning it does not factor through through a parabolic subgroup there's like a like let's say I take that in this meaning otherwise you have to slight there's a slightly more restricted class of parabolics which is appropriate for disconnected groups namely the contracting loci of characters into the maximal torus and so yeah so I'm making a claim now which is that from the picture I've said so far you can get that this Arthur parameter is irreducible and here's basically the proof so just

**[01:10:43–01:12:02]** p18 · §5.2 · `rem:concrete` · 注

take A to be this excursion algebra for HE but take it, it's really sort of any reduced ring over commutative ring over some algebraically closed field and then suppose you're given M inside of A some one-dimensional sub-module then really So M, of course, is isomorphic to E, and A is isomorphic to A0 times E as algebras. So you have to be careful to really use the reduced rings. You have to use the hypothesis that the ring is reduced, because you can have associated maximal ideals that cause you trouble in general.

**[01:12:02–01:13:07]** p18 · §5.2 · `rem:concrete` · 注

like counter example so to say to be aware of and this is as you take e of x y mod x y and y squared inside of here there's the sub-module generated by I guess y and so that's really a sub-module because if you multiply by by x you get zero and if you multiply by y you get zero and so but this doesn't split as algebras and of course it's not reduced and so what that's telling us now is that we have sort of the following picture so like so roughly here's our all our LocSys_{H_E} arithmetic but now here's my isolated point this is my sigma Arthur and and so what we got was that this

**[01:13:07–01:14:39]** p18 · §5.2 · 题外

This point, well, and how should I say, this is really, I should say it slightly better. It's the spectrum of the excursion algebra, is what I'm drawing here. And so our point has to be just really a zero-dimensional point, an isolated point inside of this moduli space. And now the claim is that if you have, a semi-simple map, let's say from the Weil group into this HE of Q̄_ℓ that is not irreducible, then the corresponding point is not Well, I think we kind of confused the sigma-Arthur, it lies in the spectrum-extortion algebra for HE or GG? For HE, because I said it was really even better, it was a eigenfunction for this excursion algebra for HE. But why is it unrelated? I thought we... did we assume it's also irreducible for HE?

**[01:14:40–01:15:09]** p18 · §5.2 · `rem:concrete` · 注

So what I'm trying to do is prove that it's irreducible. Ah, okay, I see. Sorry, you used this lemma to... Yeah, so there's something kind of non-canonical that's happening here. So what's happening is, like, I'm starting with something which is an eigenfunction for the excursion algebra for G, G∨, and then I'm saying, by hook or by crook, I don't really care, a little bit non-canonical, maybe upgrade it to...

**[01:15:09–01:16:18]** p18 · §5.2 · 题外

find some Arthur parameter that enhances that. Here's the procedure for doing it. Just namely, you were an eigenfunction for the excursion algebra for G∨, but then there's sort of this finite, this thing finite over the excursion algebra for G∨ acting, and so you can make it an eigenfunction for that as well. And then you get an Arthur parameter. But now my point is, once you are an eigenfunction for that excursion algebra, then actually well there it splits as a product so it's really an isolated point here and so yeah so then what I'm claiming is okay so it corresponds to some point in the spectrum now we have to be a little bit careful about our GIT so points in the spectrum are semi-simple local systems that's what the e points are the Q̄_ℓ points and so I'm claiming that

**[01:16:18–01:17:30]** p18 · §5.2 · `rem:concrete` · 构造

that that's this isolatedness is actually just enough to force it to be irreducible and the idea is the following so so I'll do the amazing trick of proving the contrapositive or whatever so if you start with some semi-simple parameter and suppose it's not irreducible so if it's not irreducible, that implies that there's some co-character from G_m into this HE so sigma factors through its centraliser and so now what I want to do is I want to try and flow my point to get some other points in order to see that it was not irreducible and the way I do that is I modify sigma by only changing what Frobenius does

**[01:17:30–01:18:40]** p18 · §5.2 · `rem:concrete` · 构造

and then exactly using this lambda check. So for every element of GM, so I guess this gives rise to a map from G_m to this LocSys, well, to the spectrum of the excursion algebra, let's say, LocSys_{H_E} arithmetic, which then maps to the spectrum of this excursion algebra. I'm saying this map is, you can easily see that this is non-constant and it sends one, to the sigma Arthur. And so that gives the contradiction. Is it OK? So it's just, yeah, it's just the simple thing about the structure of the Weil group, which is that if you have a local system, because there's the z-quotient of the Weil group,

**[01:18:41–01:19:33]** p18 · §5.2 · `rem:concrete` · 构造

like anytime you have something which centralises your given local system you can use that to just vary the local system by just changing the value of Frobenius using that element and so this was also I guess this was one of Arthur's really key ideas was that somehow there are many annoyances in the Langlands program beyond GL_n so for GL_n if you have a cuspidal automorphic form there's supposed to be this corresponding Langlands parameter and that corresponding Langlands parameter should be irreducible in the cuspidal case and one of the you could say one of the like original sins of groups beyond GL_n is that their Langlands parameters don't have to be irreducible like you can have a cusp form and the corresponding Langlands parameter might not be irreducible and

**[01:19:33–01:20:04]** p18 · §5.2 · 题外

And one of Arthur's ideas was that, first of all, you shouldn't really think about the class of cuspidal functions. It's not really the right notion. The right notion is sort of these discrete functions, these discrete automorphic forms. And the second thing is that the notion of Langland's parameter isn't quite a right notion. The correct notion involves this SL_2 also. And then the same is, once you fix these two things, then everything kind of works.

**[01:20:04–01:20:30]** p18 · §5.2 · `rem:concrete` · 注

For these discrete parameters, you'll end up with a Langlands parameter of SL_2 times the Weil group, which is irreducible. And so that's what I'm explaining here. So corollaries, in particular, for every cusp form, there's just an irreducible Arthur parameter.

**[01:20:42–01:22:31]** p18 · §5.2 · 题外

but even for cusp forms for general reductive groups it may be non-trivial along this SL_2 factor and then I want to make a remark also which is that Laurent Lafforgue proved that every irreducible like lisse sheaf on X is pure, let me just call it pure, of some weight, you know, people who know, of some weight, and this is in Deligne's sense, and so this implies a similar statement for general This just implies by Tannakian formalism, however you want to say it, a similar statement for every group, actually. And so this implies that our sigma-arth is pure, really kind of of weight zero under these hypotheses.

**[01:22:41–01:23:33]** p18 · §5.2 · 题外

And so this implies Arthur's form of the Ramanujan conjecture for people who know. So the usual Ramanujan conjecture says that in a suitable sense, the Hecke eigenvalues of a cuspidal automorphic form should look something like traces of unitary matrices, suitably generalized to arbitrary reductive groups. It was known to be false for Sp_4 since maybe work of Saito and Kurokawa.

**[01:23:33–01:24:12]** p18 · §5.2 · `rem:concrete` · 构造

And Arthur suggested that sort of by incorporating this SL_2, then you could correct this failure of the Ramanujan conjecture. And so that's what we're explaining here. Yeah, okay, let's... In this statement, you're using the interpretation of the Arthur parameter as a homomorphism from the V-group to H-L... H-E? H-E, yeah, sorry. Yeah, or...

**[01:24:12–01:24:41]** p18 · §5.2 · `rem:concrete` · 定理

Yeah, I mean, you can say it that way, or you can also just say, yeah. There's always these two ways to think, so you can, I mean, okay, I said it implies a similar statement for Weil group mapping to H, or you could also say it implies a similar statement for the Weil group times SL_2 mapping to a connected reductive group. And I'm supposed to know what weights mean in that context? Yeah. Okay.

**[01:24:42–01:25:47]** p18 · §5.2 · 题外

For example, being pure of weight zero essentially means that... Sorry, what am I trying to say? Okay, being pure of weight zero means that whenever you take a representation of your group H, then you get something pure of weight zero. Being pure of some weight, so here the weights are indexed by, let's say I choose my iota. oh yeah but okay but then if it was the Weil group times SL_2 it means if you just restrict along the Weil group factor you get something pure of weight zero that's all you forget the SL_2 yeah but then you start with the representation of G yeah okay um but but the the the really key point is that when you do like in practice when you do that restriction you're not getting

**[01:25:47–01:26:51]** p18 · §5.2 · `rem:concrete` · 注

Other questions? Do you want to make sure I'm in the sense that cuspidal forms are those whose eigenvalues are isolated forms? No, for me the cuspidal forms are, okay, there's this constant term operation from sheaves, but also there's constant term operation for functions, and cuspidal forms are the ones whose constant terms vanish for every proper parabolic. That's what a cuspidal form is.

**[01:26:51–01:27:22]** p18 · §5.2 · `rem:concrete` · 注

or function. There's a different characterization of them, which is that you can just take the space of compactly supported functions and take the vectors that are... Again, let me just assume the group is semi-simple. Take the vectors that, when you act on them by the Hecke algebra and take the span of all possible things that you obtain in that way, that...

**[01:27:22–01:27:58]** p18 · §5.2 · `rem:concrete` · 注

So if that's finite dimensional, then you're cuspidal, if and only if. So in other words, the cuspidal functions are the span of the honest Hecke eigen functions. But honest Hecke eigen functions include the compact support condition. Sorry, can you repeat again the argument that why you can get this also parameterized isolated point? Why it's an isolated point? Yes.

**[01:27:59–01:29:01]** p18 · §5.2 · `rem:concrete` · 定理

So I'm saying that that's something very general. Just if you have any commutative ring, let's say, yeah, so you have to wrap your head around the setup a little bit, which is the duality makes it slightly hard. So let's think about what's actually happening here. Do I have space? So the situation was I have basically this. submodule under the excursion algebra.

**[01:29:02–01:29:32]** p18 · §5.2 · `rem:concrete` · 注

And so what that corresponds to in the excursion algebra is just a one-dimensional submodule of the excursion algebra. I'm saying this is just some commutative ring, and it's confusing. We don't usually have one-dimensional submodules of commutative rings. They have lots of one-dimensional quotients, not lots of one-dimensional submodules. And if you ask yourself, how can one-dimensional submodules occur, there's an interesting way, which is as associated maximal ideals inside of the ring, and that's what this example is saying.

**[01:29:32–01:30:00]** p18 · §5.2 · `rem:concrete` · 注

and there's a boring way which is that your ring can just be a product of these two factors and then you take this and that'll be a submodule and geometrically what that's corresponding to is saying like okay you can have some kind of like a little like here the geometric picture is like there's some little infinitesimal thing sticking up in this affine line but I'm saying that if you're actually reduced then your affine scheme will be a disjoint union of two pieces one of which is

**[01:30:00–01:30:57]** p18 · §5.2 · 题外

whatever it is, and the other of which is just a point. So, yeah. And so just to complement, if at the very beginning O was omega on the stack of parameters, that would imply that it's only isolated points by exactly this. That is not correct. But you would have the same duality, I mean, no, it's not correct? well because you could argue in this I mean that any eigen I mean each time you have an eigen function it would arise as a sub I mean if O is omega yes and you can't argue as you just did in that case well but the point is that you can't just diagonalize the operators on compactly supported functions

**[01:30:57–01:32:01]** p18 · §5.2 · 题外

because because um so to say like if you try to diagonalize something that's like eisenstein then you've got an actual eisenstein series which isn't compactly supported yeah um yeah um yeah yeah and i guess um what i was explaining before is that you can check this is also sort of one of the known phenomenon in the business is that You're supposed to be able to ignore the SL_2 exactly in the case that you have a Whittaker model, and that follows from what I was explaining before, that this zeroth term in the filtration, the nilpotent being zero, is exactly the span of the Poincaré function. So, yeah, so what this is saying is like, if you, yeah. Could you explain what Eisenstein series would look like in this case of SL_2? Sense. In any sense you care to.

**[01:32:01–01:33:18]** p18 · §5.2 · `thm:LG` · 定义

To take it. I feel like I'll just write down the definition of what X and Y series are. I'll try to find a better sense for my question. You can move on in the meantime if you like. Let me, let me, I'll just... Or how about this? Oh no, you're just going to... No. Yeah, I'll probably just say nothing, but it's quick enough. So what I call Eisenstein series here, sometimes maybe it's better to call pseudo-Eisenstein series. So there's this operator where you do sort of pullback and pushforward, so it means that you start with a function on this space of, well, maybe it's all of F_q. So if you start with a function on line bundles on your curve,

**[01:33:18–01:34:06]** p18 · §5.2 · `thm:LG` · 定义

but a function with finite support so it lives only on finitely at zero away from finitely many degrees then you form a function here by saying for my given vector bundle E I look at all possible extensions like this and then I sum over the values of my initial function from there that's called pseudo-Eisenstein series that's always sort of a A very easy operation, so it's like a finite sum, because for a fixed degree, there's only finitely many such extensions. There's a more serious thing you can do. So what that forbids is taking an honest character of the G_m(F_q), because those don't have finite support. Characters don't take the value zero, famously.

**[01:34:06–01:35:13]** p18 · §5.2 · `thm:LG` · 注

that's what the sort of like true theory of Eisenstein series is about is like if you start with something that doesn't have compact support then you're going to form an infinite sum when you do this and there are ways to manage that that were more or less invented by but let's on the dual side let's say you have a SL_2 parameter that's maybe semi-simple but not irreducible so It's kind of similar to this picture where there's going to be some kind of quotient of the space of compactly supported functions, which is like tensoring over the excursion algebra with your point. And that's... And then it's... It's sort of...

**[01:35:14–01:35:55]** p18 · §5.2 · `thm:LG` · 注

I guess that projection onto that space is going to be given by something like a dot product with the honest Eisenstein series. So it's again sort of giving you a way to make sense of some... It's like there's some object that doesn't quite exist, but it exists in the quotient. I understand. Okay, so in particular you're seeing those Hecke eigen values.

**[01:35:56–01:37:11]** p18 · §5.2 · `thm:LG` · 注

in some quotient of your space of automorphic forms. Yeah, I mean, yep, yep. Because you see it, like, you know, when we talk about, like, we're talking about, like, some character from here to, see, it's a quotient, it's not a sub, you know, usually. Other questions? Maybe it's kind of similar to what you just said, but... but Eisenstein series themselves typically have trivial constant terms so they should be seen as something inside the function there was this frustration on compactly supported functions which were essentially given by the constant term but the constant term of Eisenstein series in those concatenals is trivial so shouldn't they sit inside the function of compact support even though they don't have compact support?

**[01:37:12–01:38:28]** p18 · §5.2 · 题外

Can you usually set inside of the tempered functions, the 0-th term? Yes, they are tempered, but maybe what he said of the attacks is... Never mind, I'm good kids. Okay. I mean, like, you get the constant function as a residue of Eisenstein series, so Eisenstein series do produce non-tempered parts of the spectrum also. Yeah, okay, so... So I guess what I want to I probably have time to explain one thing and the two things I would ideally like to explain are kind of where these line bundles come from and the construction of the map between the associated graded and the sections of the line bundle but the other thing I could explain is why

**[01:38:28–01:39:11]** p18 · §5.2 · 题外

global sections of LocSys^{arith}. Looks the way I say it does. I think I'll do the first thing. There's no major... If anyone has a major objection, speak up. So, where LE comes from and the construction of an app from this Ger_E to sections of LE. And this is a slightly...

**[01:39:16–01:40:01]** p18 · §5.2 · 题外

funny construction. So what I'll do is... Sorry, Sam, can I just make sure I understand the definition of this Ger_E? So let's imagine, so E, we have our poset, we have E, we have the things that are less than it. Yeah. And we take the homotopy-colimit of all the things that are global. So when I say that it's... Okay, so what happened was...

**[01:40:01–01:40:32]** p18 · §5.2 · 题外

I wrote just less than or equal to E, and then I also wrote less than E, but really, okay, it's for every downwardly closed thing. So the fact that this is a filtration is, I think, what you're... That doesn't just mean that the maps are injective. That means something more. It means something more. It means that when you collate all of the things that are less than E, that collation lives in degree zero and is a sub-object of the... Yeah, I would say just the fact that it was a filtration in the...

**[01:40:52–01:41:22]** p18 · §5.2 · 题外

Let me just make sure that... Like, if this were even, we just had two things less than it, then we'd be saying that the map from the direct sun into this is an injection, right? Correct. Yeah. Okay. And if it were three, like this and a diamond, then we'd be saying that the pushout sits inside. That's correct. Okay. And you're also saying that the homotopy pushout is the same as the pushout, or are you? I am. Okay, good. So, it's absolutely the strongest thing.

**[01:41:22–01:42:02]** p18 · §5.2 · 题外

It is absolutely the strongest thing possible, yeah, that all is correct. And what I'm, what I'm, how should I say, fumbling at the moment is, is that, in fact, that's part of my definition of a filtration indexed by a poset, is like, for this, like if it were like a square, I'm saying the term for this downwardly closed set is the push out of.

**[01:42:02–01:43:21]** p18 · §5.2 · 题外

The things that you're saying. Yeah, okay. So, other questions? Okay, so what we'll do is we'll construct the following data. So first, a gerbe on this LocSys HE restricted. So we're going to do everything kind of at the geometric level. So GE is a gerbe. In other words, it's the data of kind of a, well, it's a point to B²G_m, or if you like, it's a twisted version of quasi-coherent sheaves. And in fact, this GE is going to have the property that its square is trivial. So this is kind of categorification of this line bundle LE.

**[01:43:21–01:44:28]** p18 · §5.2 · `rem:proof` · 构造

And then I'll also have a functor from this IndCoh of LocSys_{G∨}. And the restricted doesn't matter anymore. What I'm saying now makes sense in any context. So let me just be a little bit ambivalent. I'm going to have a functor from here to the gerbe-twisted version of this IndCoh. And if I take this IndCoh, Nilp, less than or equal to E, then the map from here to here is going to factor through the category QCoh inside of here. And in fact, it's going to give rise to a functor from IndCoh, Nilp, less than or equal to E, mod,

**[01:44:29–01:45:17]** p18 · §5.2 · `rem:proof` · 构造

IndCoh_Nilp, less than E, into this quasi-coherent, twisted version of this LocSys_{H_E}, and then the last step of the program is you take the trace of Frobenius. Oh, and it'll give rise to a functor like this, and you'll prove that this preserves compact objects, and so therefore it makes sense to take the trace of Frobenius, and that's exactly going to give me a map from this Ger_E of global sections of locus.

**[01:45:17–01:46:43]** p18 · §5.2 · `rem:proof` · 构造

G∨ arithmetic with coefficients in omega to global sections of this LocSys_{H_E} arithmetic with coefficients in some line bundle, which is itself the trace of this gerbe, some slightly enhanced sense. And so in order to do this, I have to tell you some general Lie theory around nilpotent elements. So remember I have this Jacobson-Morozov of SL_2. So this gives rise to a grading on the Lie algebra. I'm going to take, for example, g∨_{≥i}. I'll just use notation like this to be the direct sum of j greater than or equal to i.

**[01:46:43–01:47:21]** p18 · §5.2 · `rem:proof` · 构造

j-th graded piece. So this g∨_{≥1} is nilpotent for every i greater than 0. So this integrates to some group. I should say, maybe a good way to think about what this construction that I'm going to explain is doing is that it's extracting some kind of Whittaker coefficient in some sense, but on the spectral side and for general nilpotent elements.

**[01:47:21–01:48:52]** p18 · §5.2 · `rem:proof` · 构造

So, that's the kind of thing I'm trying to articulate here. And, yeah, so this integrates to this g∨_{≥1}. And so, here's what people say. So, okay, I guess I have this SL_2. I'm going to write E, yeah. That's right, yeah. Let me explain explicitly what the line bundle is, maybe after giving the discussion. I mean, I can explain it very abstractly. What am I trying to say? So if you take this thing restricted, so what are...

**[01:48:52–01:50:04]** p18 · §5.2 · `rem:proof` · 构造

gerbe gives us is a map like this and this gerbe you can see is actually Frobenius equivariant so on Frobenius fixed points this is going to give rise to a map to the fixed points here under the identity which is Bμ_2 × B²μ_2 that's like sort of usually the is it okay it's like usually you get g mod g if you take the fixed points under the identity of on BG. And so this maps canonically to B μ_2, and in particular to BGM. So that's the construction. OK, so what people say is you try to consider the homomorphism

**[01:50:04–01:51:06]** p18 · §5.2 · `rem:proof` · 构造

So I choose kappa to be the killing form, let's say, in this simple case. So you can consider this homomorphism from g∨_{≥1} to k, but this is sort of a bad idea unless the grading is only by even numbers, because this is in degree minus 2, and so there's something a little bit off about it, and so what you're supposed to do instead is, the following game. So there's this character, first of all, pairing with F. And then you also have the actual space g∨_1, which is greater than or equal to 1 mod greater than or equal to 2. And this is a symplectic vector space with the pairing between two elements given by

**[01:51:06–01:52:07]** p18 · §5.2 · `rem:proof` · 构造

kappa of F against the bracket between C1 and C2 and a good picture to have in mind for the sort of and the fact that this is symplectic that's non-degenerate follows from the representation theory of SL_2 and sort of a good picture to have in mind here is that you have this g∨_{≥2}. This is mapping via the character I just defined, size of f, to this one-dimensional vector space. Here's this g∨_{≥1}. Here's this G∨ 1. And I guess maybe from now on I'm going to call this v, because that's just the notation I use. Here's the pushout.

**[01:52:07–01:53:33]** p18 · §5.2 · `rem:proof` · 构造

and in fact this is a Heisenberg extension of V by K. This is a Heisenberg extension. And so this is sort of what replaces, this Heisenberg extension in some sense is kind of what might replace the character in the case of the principal nilpotent element. So now, so what's the gerbe? So I guess let me give some, So, over this LocSys_{H_E}, I have a sort of symplectic bundle, whose fibre at a given local system is going to be the cohomology of X with coefficients in this V sigma, and I shift by one. And this has an obvious, oh sorry, it's an orthogonal bundle.

**[01:53:35–01:54:05]** p18 · §5.2 · `rem:proof` · 构造

This has an obvious... So this formula with the shift by one, you're supposed to think of as kind of the derived version of H¹(X) with coefficients in this V twisted by sigma. V is the same one as above. So this V has a symplectic inner product. So this is the symplectic local system on X. And then when I try to cup the two classes together, I get minus one times minus one is an even.

**[01:54:05–01:55:04]** p18 · §5.2 · `rem:proof` · 构造

interproduct on this bundle. Good so far? And so you can form the corresponding Clifford algebra, and that gives rise to a gerbe, essentially modules over the Clifford algebra. So that's what the gerbe is. So there's a nice interpretation of this gerbe.

**[01:55:14–01:56:34]** p18 · §5.2 · `rem:proof` · 构造

Yeah, maybe let me call this orthogonal bundle E. There's a nice interpretation of this gerbe due to Preygel. Well, probably building on earlier works of Kapustin. Well, I don't know exactly the history. I learned it from a paper of Preygel. And so what is it? So basically it's you do the following game. So you take this space of local systems. It has this orthogonal bundle, so this is some quadratic bundle, if you like. In particular, there's a canonical map down to A¹ from here, so this is the quadratic form. Then you take IndCoh on the fibre over zero. Basically, because this is the fibre over zero of something, there's some quotients you can form. I guess I'll take this in a moment.

**[01:56:35–01:57:53]** p18 · §5.2 · `rem:proof` · 构造

There's some quotient. It's called matrix factorizations of Q, which is just a name. It's some kind of notation. And if you pass to the G_m-equivariant category on both sides, then it turns out that this is this IndCoh twisted by the gerbe on the space. I mean, this is something which works for any Y. And what's this MF of Q? This is the following thing. So if you take IndCoh on 0 times 0 over A1, this acts on anything that has the form F, I can't call it F, phi inverse of 0 for any function phi. And this has this quotient category.

**[01:57:54–01:59:20]** p18 · §5.2 · `rem:proof` · 构造

This is K of beta module. Why am I saying, am I wrong to say quotient? Yeah, quotient category. And this has this quotient, which is K of beta plus or minus one modules. And so you, MF is obtained by tensoring up. There's a weird thing with two-fold co-modular shifts here. Like that, if you're saying that is in code twisted by the gerbe. But doesn't that depend on exactly what you mean by how you twist a category by a gerbe? Because this thing is a two-periodic category. But the G_m-invariance eats up the two-periodicity. So, like for me, what a gerbe is is basically a category with an action of QCoh, that's sort of invertible. Yeah, even better is, the actual definition is it's locally trivial, yeah. And so, yeah, here I defined a category with an action, and then it's a yes or no question, is it a gerbe, and yeah.

**[01:59:20–01:59:45]** p18 · §5.2 · `rem:proof` · 构造

But so the G_m-invariance here is like saying, if I take these sorts of modules in the Z-graded world, that's a category which is a little non-canonically equivalent to fact, maybe. Or different, reasonable people might make different choices about the isomorphism they chose there.

**[02:00:02–02:01:03]** p18 · §5.2 · `rem:proof` · 构造

And then, how does the construction go? So what I'm going to do is take LocSys, and then I'll take HE, semi-direct product, this g∨_{≥1}. So this HE, remember, was the centraliser of the full SL_2, and so it really acts on everything coming from the Jacobson-Morozov theory. of course I should quotient by some GM and you need a little bit of care about that but let me not do it right now and then what do I want to say so now this is going to map down to LocSys_{H_E} semi-direct product with this Heisenberg for V and then further it'll map down to this LocSys_{H_E} semi-direct V

**[02:01:03–02:02:16]** p18 · §5.2 · `rem:proof` · 构造

and this is our quadratic bundle in this case and then further it'll map down to LocSys_{H_E} and everywhere it's mod G_m, mod G_m and let me just make a remark so okay so this had this quadratic form Q that went down to A¹ and so what I'd like to say is that this maps to Q inverse of zero. Because then what I can do is I can take a coherent sheaf, pull it back, push it forward, push it forward, and then by design, IndCoh on this space maps down to this, my category, twisted by the gerbe. And in order to do that, there's just a very beautiful, I mean, it's a very nice exercise somehow with Heisenberg groups, which is that if you think

**[02:02:16–02:03:10]** p18 · §5.2 · `rem:proof` · 构造

sort of what's happening okay so here there's a V so just sort of ignore the HE everywhere so this is basically LocSys_V this is basically locus of the Heisenberg group and what I'm doing is I'm saying V maps to BG_a that's that's sort of what the Heisenberg group is doing for you so this is a homomorphism of stacks and And that lets me map from local systems for V to local systems for BG_a. This is itself the cohomology of X with a shift by 2. And in particular, it maps down to just actual H²(X). And that's my copy of this A1. And the statement is that this diagram commutes.

**[02:03:12–02:04:13]** p18 · §5.2 · `rem:proof` · 构造

So that quadratic, if you unwind what the quadratic form is on this bundle, you can interpret it as mapping to LocSys_{BG_a} and then going down to this H², which makes sense because of kind of what I explained the inner product on this space was, it was wedging and then sort of working with the H2 itself. It lands in H². And maybe a small comment is that in the situation in which Frobenius is around, the restricted setting with Frobenius, you shouldn't really think of this as an A1, you should think of it, well, if you want to make this all Frobenius equivariant, you should remember that Frobenius is acting on here by multiplication by Q, and that's ultimately where the Qs come from in the story I was saying before. So, anyway, okay, that was just some outline of the construction. So, okay, thanks everyone.

**[02:04:13–02:05:00]** p18 · §5.2 · 题外

Is there some connection of this story we're here with, like, the representation? Yeah. Yeah. Yeah. I think that's how, yeah, maybe I should have said that this construction of the functor is really joint with Ben-Zvi and Venkatesh. And I think that they think about this all as some spectral relative Langlands. The construction of the functor is joint with them. So basically the construction I was just explaining. Oh, the functor from, I would say from here to here.

**[02:05:00–02:05:32]** p18 · §5.2 · 题外

and then the various properties maybe are, I don't know, some complicated. So we're actually doing a spectral analogue of generalised Whittaker coefficients? Correct. Yeah, this is a spectral analogue of generalised Whittaker coefficients. So it's, yeah, I don't know exactly in what sense to say it's like the spectral analogue of the fate representation, but that's kind of...

**[02:05:33–02:06:02]** p18 · §5.2 · 题外

So I believe there's a, in the geometric setting, that there's an understanding of the Weil representation before passing the Frobenius fixed points. I mean, you know, the Weil representation has some meaning in geometric Langlands. On the, on the automorphic side. Yeah, on the automorphic side. Yeah. So then maybe there's, then it becomes purely a question in geometric Langlands to relate the two, right?

**[02:06:03–02:06:35]** p18 · §5.2 · 题外

I wouldn't, but I'm not saying that this is Langland's dual to anything. Okay, I'm asking though. Oh, that's, that's not, yeah, I don't want to say that at all. Yeah, in general, I don't know at all. There's a sort of very interesting question, which is like, yeah, there's these like generalized Whitaker models for arbitrary nilpotent elements, and what do they correspond to under Langland's duality? No idea. And so, and for me, this is kind of the spectral slipping A and B or something side of.

**[02:06:35–02:07:24]** p18 · §5.2 · 题外

of that question we're asking now. Yeah, I don't know the interpretation of these in terms of geometric things, and maybe if I did, this whole story would be a lot simpler in some sense, but... Maybe I can say, at least if you do everything geometrically, on the spectral side, the... Yeah, I mean, that's essentially what's happening in this story. It's just that I'm not talking about... Yeah, I don't know what the, like... Yeah, anyway.

**[02:07:28–02:07:55]** p18 · §5.2 · 题外

Alright, which paper of Tony's is this? The big one about matrix factorization, I forget what it was called, do you know the name? His thesis, yeah. There's one about, there's one that probably has the word matrix factorizations in it, and in the title, and if you search Clifford algebras and Tony Preygel, I think it's the only one that comes up on Google. It's the one that comes up first on Google, yeah, but his thesis, yeah.

**[02:08:01–02:09:00]** p18 · §5.2 · 题外

But, you know, it's a nice exercise to try to prove also. Yeah, that's the interpretation of these. I can try it. I can tell you after the... I can tell you after the... Also, this Ger_E can be related to some filtration just on automorphic side. Yeah. like we can do filtration on the singular support like for example in SL_2 case that's Ger_E principle should have trivial singular support and how this Ger_E is related to another filtration okay so the most direct construction I know of this filtration goes through derived geometric Satake

**[02:09:00–02:09:26]** p18 · §5.2 · 题外

So you can extract the filtration from staring at derived Satake, essentially, and it'll give you the right filtration on the automorphic side. There's another filtration, which is the filtration by singular support, and that's a filtration by nilpotent elements in G, whereas this is a filtration by nilpotent elements in G-Chak. So we expect some, like, other reversion.

**[02:09:26–02:10:11]** p18 · §5.2 · 题外

You might expect some order-reversing thing, but yeah, there's this, I forget, it's called maybe Lusztig-Spaltenstein duality, other names get attached to it. There's a map, a duality map, which is not a isomorphism, it's an isomorphism for GL_n, and it's not an isomorphism in general, between nilpotent elements and G and G∨. It's a duality on what are called special nilpotent elements. And so there's a nice paper by Sergey Lysenko which is contemplating exactly these kinds of questions in general. So it is known that sort of at the lowest and highest levels, like the zero and principal behave the way you're suggesting.

**[02:10:11–02:11:02]** p18 · §5.2 · 题外

That's known due to, I guess, my work with Joachim and then also a paper, a solo paper of Joachim's. And, yeah. That's basically my full knowledge of the question. In the classical theory, there is a conjecture that the maximal orbit in the wavefront set of any chromatic representation should be special. Do we have a geometric analogue, please? That's what Sergei is suggesting in his paper. So it could be that if you deal with the singular support of an automorphic sheaf, you can ask for what's the largest nilpotent where the singular support is non-zero, and it could be that's always a special nilpotent. Definitely I don't know any counterexample to that fact.

**[02:11:02–02:11:34]** p18 · §5.2 · 题外

But that's the kind of thing that Sergei is suggesting in his paper. So instead of wavefront set, you say singular support. But I just, I have no, yeah, I have no way of testing that question. Alright, well, thanks.
