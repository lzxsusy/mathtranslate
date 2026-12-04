# Sam Raskin，Hadamard 讲座 2026（2026-03），几何 Langlands 的若干方面 · 第 4 讲（4/6）— 英文转写

全讲时长 02:00:33（7233 s）；本文件覆盖 00:00:00–02:00:23。
英文为 faster-whisper large-v3 转写 + `BLK-002_p4_fixes.tsv` 纠错后的结果，
口语未做书面化改写；黑板上写出的公式在文中按纯文本记号出现（`Bun_G`、`coeff_D`、`Rep(G∨)_Ran`…）。
逐块元数据（页码、节、锚点、资料卡）见 `alignment.jsonl`。


## §5.2 范畴化的几何 Langlands 等价

**[00:00:00–00:01:32]** p18 · §5.2 · `rem:proof` · 引子

All right, should we start? Okay, so what I want to do is just sort of outline the proof of the geometric Langlands conjecture in the de Rham setting. And so this uses some input from the theory of Kac–Moody localisation at critical level and so I don't think I'm going to say very much about how that all works during the talk maybe I'll say a little bit if there's time permitting but let's say I won't say much during the talk but I will have office hours today

**[00:01:33–00:02:33]** p18 · §5.2 · 题外

330 in my office upstairs. I don't know the room number for my office, but it has my name on it, and it's a small building. But what I want to do is, I think that I have sort of the impression that, okay, this theory was really sort of initiated by Beilinson and Drinfeld, and they explained that You can give interesting constructions of Hecke eigensheaves and a variety of things. And I want to say, yeah, and then there were several decades, a few decades, and people, I think, advertised this work in a lot of ways. And the way it actually gets used in the proof of the geometric Langlands conjecture is more idiosyncratic than that.

**[00:02:33–00:03:38]** p18 · §5.2 · `rem:proof` · 注

kind of orthogonal to I think a lot of the wisdom about how Kac–Moody localisation might be used and so I guess I want to just sort of highlight that so that's part of my objective here is to say how is Kac–Moody localisation like what do we actually get out of Kac–Moody localisation and yeah so people will say things a lot like you need Kac–Moody localisation to study irreducible local systems and it's kind of true we use a little bit of information in order to study irreducible local systems but it's kind of fairly coarse stuff okay so okay so last time I mean it's essential it's like very very essential but it's not it's not just like

**[00:03:38–00:04:48]** p18 · §5.2 · `rem:proof` · 注

you construct a Hecke eigensheaf using using Kac–Moody localisation and then prove a bunch of stuff about it that's not really exactly the way it goes. Okay, so last time we introduced so or maybe recap overall so let me just be in the de Rham setting and I won't always put the de Rham superscript but we said that there was this spectral action of QCoh(LocSys) G∨ on the category of d-modules on Bun_G and then I guess we did two things so one was that we used this to give a functor from d-modules on Bun_G to this IndCoh nilp

**[00:04:48–00:05:49]** p18 · §5.2 · `thm:action-factors` · 引子

of LocSys G∨, and this is something which surjects onto the category of quasi-coherent sheaves, and this was the functor we called LG-course, coarse Langlands functor, and this is some kind of internal endomorphism, internal hom, out of the Poincaré sheaf. So I think of this quasi-co-locusis G∨ acting on this category, and if you have a, like, let's say, monoidal category, acting on some module category, you can talk about internal endomorphisms. If you have two objects here, you can form an object here, which is their endomorphisms, and so that's what I'm doing in this case. And this Poincaré sheaf was also called Whittaker sheaf, or whatever, it was some distinguished object, which ultimately is supposed to correspond to O under this under this equivalence.

**[00:05:49–00:07:13]** p18 · §5.2 · `thm:LG` · 构造

And so then we took AG to be this Langlands functor applied to the Poincaré sheaf, which you can also think of as internal endomorphisms of this Poincaré sheaf. LG course? Either way. Yeah, it doesn't make a big difference. Maybe LG course is a better... better name for it but if you do it otherwise it's going to lie in the image like there's a left adjoint here and it'll lie in the image um so a better way to say it um Dennis is currently trying to call me and so let me um stop him um okay so this is um uh the internal endomorphisms of this Poincaré sheaf and so this was a um we said that this was an associative algebra in um

**[00:07:13–00:08:29]** p18 · §5.2 · `thm:LG` · 构造

quasico of LocSys_{G∨}, just manifestly, and last time we reduced the geometric Langlands conjecture in the Duran setting, well, in any setting, to the statement that O of LocSys_{G∨} maps isomorphically via the unit map to this AG, the unit for the algebra structure. And then Okay, so I guess I'm going to impose some simplifying assumptions. So I'm going to add a little bit more later. But my first simplifying assumption is going to be that G is adjoint. And my second one is that the genus of the curve is greater than or equal to 2. It's the same as G check being simply connected. So my genus will be at least 2.

**[00:08:29–00:09:12]** p18 · §5.2 · `rem:proof` · 注

Then last time, we showed and said that this was sort of a special feature of the de Rham setting, that the global sections of this AG was actually just scalars. Okay, any questions? Yes. Did you ever think about generalising the statement that geometric length is a proof to the case where G is a reductive group scheme over the curve? I haven't.

**[00:09:12–00:09:54]** p18 · §5.2 · 题外

It's a great question, so I haven't thought very seriously about it. Because kind of, in arithmetic Langlands, that's sort of a situation. Yeah, sort of. I mean, as I say, in arithmetic Langlands there are lots of interesting features that come up when you do that, and there are some confusing things that come up when you do that also that are maybe a little misleading. But you can, like,

**[00:10:03–00:10:34]** p18 · §5.2 · 题外

but like for example like one of the things people really like to do in that context to study like anisotropic groups right but like here over a curve like over an algebraically closed field every like reductive group scheme is quasi-split so there's something somehow yeah yeah yeah it's fine it probably means that there's not so many new phenomena actually is more what I would anticipate

**[00:10:38–00:11:05]** p18 · §5.2 · 题外

Yeah, I think it would be a great project for any person who wanted to learn that stuff. You just have to rewrite 2,000 pages in more general context. Exactly, yeah. No problem. No, okay, so, yeah, actually, in this paper, to get beyond the adjoint case, we actually had to consider sort of, like, twisted... Yeah, I saw that. Yeah, versions of the thing. And so it's kind of a simplified version of the...

**[00:11:05–00:11:54]** p18 · §5.2 · 题外

of the question here. It's like, it's a little bit orthogonal, but it's it's not exactly simplified, it's sort of moving in a slightly different direction, but yeah. I think there is interesting stuff to think about there. Okay, so last time we showed this and yeah, and I I remarked that a posteriori, this corresponds to the fact that global sections of locus with coefficients in O is just scalars. And I was saying that that's a very special feature to the de Rham setting. Of course, it can't possibly be true in the Betti world. So do you have to prove that then?

**[00:11:54–00:12:32]** p18 · §5.2 · 题外

No. Oh, okay. So it's a corollary. But do you know how to prove it a priori? There's a paper of Frankel and Telemann that comes very, very close to doing this. So I think you can... Yeah. Other questions? Okay, so...

**[00:12:37–00:13:59]** p18 · §5.2 · `rem:proof` · 定理

Okay, so here's going to be my input. So I had this map, yeah, I guess I called this eta last time. So the first is that eta restricted to the locus of reducible, the closed substack of reducible local systems is a nice morphism. Comment on each of these in a second. The second thing is that if I take this AG irreducible, which is by definition this AG restricted to locus irreducible, this is a perfect complex, so it satisfies some finiteness conditions. And the third thing is that this AG irreducible,

**[00:14:00–00:15:16]** p18 · §5.2 · `rem:proof` · 定理

admits a flat connection with regular singularities. Okay, so this is my input, all of which is proved by Kac–Moody localisation. And from here we'll get the geometric length under one additional assumption. Okay, so... So what's the nature of these statements? So this first one, this is really sort of the full theory of Eisenstein series. So last time I sort of indicated why the Langlands functor should be compatible with Eisenstein series, but what I didn't discuss at all is why the Langlands functor should be compatible with constant terms. And so...

**[00:15:16–00:16:27]** p18 · §5.2 · `rem:proof` · 注

This is a sort of, it's a pretty subtle assertion, and we do it in these papers by computing what both sides do on Kac–Moody localized objects, and then building from there. And so, yeah, and this is, I mean, this is somehow one of the most, okay, all of these statements are sort of... important, but this is some kind of serious business. It's probably the case that one can avoid using Kac–Moody localisation here, so there's, I think, an ongoing project of Dennis Gaitsgory, Lin Chen, and Kevin Lin to do this kind of thing without using Kac–Moody localisation. Questions? Comments?

**[00:16:27–00:16:58]** p18 · §5.2 · 题外

You've never quoted from last time. In order to prove that the Landers correspondence plays well with other time series, you spoke then another statement for the constant terms, instead that by formal junctions or something like this is similar. But now you're saying that it actually centers, so which one is it? Oh no, okay, so let me try to answer this with a little bit of a picture.

**[00:16:58–00:18:12]** p18 · §5.2 · `thm:action-factors` · 注

So, well, okay, it's a picture I sort of drew on the first day. So I would say this a little bit coarsely. So there's kind of these three classes of objects, and then there's these Hecke symmetries. So when I think about the general theory, I find the following principle very, very useful. The general theory, kind of idiosyncratically, like I don't really have a conceptual explanation for this fact, it's good at, at, um, uh, basically, whenever you, okay, it's good at understanding the way the Hecke symmetries interact with each of these, um, three constructions, and in addition, it's good at, um, uh, kind of computing

**[00:18:12–00:18:39]** p18 · §5.2 · 题外

Homs between any two objects here that are distinct. So as long as the two things are not equal, there's some kind of empirical observation, which is that in those cases, you can sort of reduce the calculation that you're trying to do to something that has the following flavour, like a local calculation plus some kind of local to global construction.

**[00:18:39–00:19:28]** p18 · §5.2 · 题外

Am I not equal? You mean they don't both live in the same class of things? Yeah, exactly. Yep. So what happened last time was we did this... Actually, let's do it for LM. And again, that's a heuristic. I don't have any... I really don't have any kind of conceptual explanation of it. But so what happened last time? So we said that there was...

**[00:19:28–00:19:54]** p18 · §5.2 · `rem:proof` · proof

sort of commutative diagram like this. We played some games. So what were the games we played? So basically, what is this diagram expressing? So this functor of LG, it's basically about extracting the Whittaker coefficients of a given object. And so what we're doing here is kind of computing Homs from Poincare into Eisenstein. That's a great construction to do. That's A not equals.

**[00:19:54–00:21:01]** p18 · §5.2 · `rem:proof` · proof

B, or whatever. What I was saying about formal adjunctions last time was that you could reduce this calculation instead to computing constant terms of the Poincaré sheaf. That was what the formal manipulations were. And that's the same as computing Ham from Eisenstein to Poincare. So, that's fine. Now, if you try to think, okay, what sort of diagram we're talking about when we do this with constant terms, then actually you get somehow much more Let me not do this. Let me be more efficient. So now, if you try to think about what's happening when you do this dual diagram, well, first of all, you run into the issue that you have to take seriously that this is IndCoh_Nilp. Because if you take the constant sheaf here, and you...


## §5.1 Whittaker 系数

**[00:21:01–00:21:57]** p16 · §5.1 · `def:whittaker0` · 注

map it into the quasi-coherent category you're going to get zero because it has no non-vanishing Whittaker coefficients and in particular it'll be zero if you go sort of down to quasi-co and then apply some version of constant term but you get something non-zero when you apply this constant term and then this is an equivalence and so somehow like like for example for a torus there's no difference between IndCoh, Nilp, and quasi-co here So you really have to take seriously the IndCoh_Nilp, but also if you just think about what this diagram's expressing, it's kind of like you take a D-module on Bun_G, you take its constant terms to get down to Bun-M, and then you take the Whittaker coefficients for Bun-M. And so that's something about the degenerate Whittaker coefficients of an automorphic sheaf, and that doesn't fall into the regime I said before. So, yeah.


## §5.2 范畴化的几何 Langlands 等价

**[00:21:57–00:22:28]** p18 · §5.2 · `rem:cohnilp` · 注

So that's why there's somehow a serious difference. Does that answer your question? Yes. This also explains, kind of, for me, what the idea of the argument is here. So what we do instead is we basically say, okay, there are these objects which are Kac–Moody localized, and you're able to compute Ham from this Poincaré sheaf into the Kac–Moody localized guys. So that's telling you essentially what their image is under this functor LG.

**[00:22:29–00:22:57]** p18 · §5.2 · `rem:cohnilp` · 注

And also you're able to compute the constant terms of these Kac–Moody localized things. And so that's telling you that you can compute what happens along the horizontal arrows. And then, roughly speaking, you just check that the diagram commutes on Kac–Moody localized objects explicitly, and then argue that that is sufficient in order to get the full compatibility with constant terms. There's a lot.

**[00:22:57–00:24:06]** p18 · §5.2 · `rem:proof` · 注

to unpack in those sentences, but that's the structure of the argument. Is it okay? Other questions for the moment? Yeah, so I was saying full theory of Eisenstein series. So it's really like, another, I mean, another way to say this is that if you kind of unwind what's going on, it really amounts to computing constant terms of Eisenstein series in this case. And so it's like, it's like, because the place where you really have to compute This, like, the commutativity of this diagram, like, this constant term functor is going to annihilate everything that's cuspidal, by definition, and so you really care about the commutativity of this diagram on objects that are themselves Eisenstein. And so then the only thing you can think to do is really compute constant term of Eisenstein, which is sufficient to do it, but is hard because it's A equals A. A equals B. Maybe I should say it that way.

**[00:24:06–00:25:04]** p18 · §5.2 · 题外

for constant term Eisenstein. Yes, that's what, I mean, that's what this commutativity of this diagram is ultimately telling you. Yeah. But it's much harder to prove that at the level of functions. Yeah, so for me, for me it's the following phenomenon. So when you compute this constant term of Eisenstein series, there's some, like let's say in the principal case, so there's some, like, BUN-T and Bun_G, and there's some push-pull involving BUN-B. And so you end up looking at BUN-B times BUN-B over Bun_G. And this has a stratification by the vial group, which is looking at the generic relative position of the two reductions. And so in the world of functions, you basically split up into the different vial group pieces and do a certain calculation there. That makes sense here.

**[00:25:04–00:25:42]** p18 · §5.2 · 题外

Also, it works, but then you really have to worry about now the difference between a filtration and a direct sum. That's the problem. That's the problem. That's the nature of the problem. And that you didn't have to worry about at the level of functions. It didn't, yeah. Yeah, but somehow you're able to get around understanding the extension problem by just computing it on the Kac–Moody localized things where they don't really even...

**[00:25:42–00:27:14]** p18 · §5.2 · 题外

care about that extension problem. It's like a totally different way of approaching things. And maybe it's like, from a purist point of view, kind of like the wrong way of fixing the problem, but it gets the job done. So, yeah. But you do understand the filtration in the end? Okay, absolutely the answer is yes. induction on the rank, right?

**[00:27:14–00:28:50]** p18 · §5.2 · `thm:action-factors` · 构造

Yep, yeah, sorry, so yeah, at this point I assume all. Other questions? Okay, so I'll comment briefly on 2 and 3. So for me, the idea is for 2... Okay, let me leave 2 and 3 to office hours. Is there some sense in which 3 implies 2? I don't think so. I mean, classically, if you have a vector bundle, you know. If you have a vector bundle, then you have a vector bundle. Yeah, yeah, yeah, but if you have like a D-module with regular singularities, it doesn't have to be a vector bundle. So, yeah, it's this kind of thing. And like, the, yeah, I mean, this looks as irreducible as like smooth, so I'm not even, like at the level of complexes, I don't care about the difference between coherences. Yeah, yeah. So, so the,

**[00:28:50–00:29:48]** p18 · §5.2 · `thm:action-factors` · 构造

uh yeah a little bit the the nature of this is like like what do you really do so what you show is that at the level like for two it's something like it amounts to showing that this functor if you go from like here and then um to QCoh of locus irreducible you want to say that that preserves compact objects and it turns out that you can just compute it on on Kac–Moody localized things, and then you get a formula for the result, and the formula involves these sort of opers, and it turns out that opers are kind of, they're proper over LocSys irreducible. So that's kind of where the two comes from. And the three is like, you know, in some sense you get from this whole Kac–Moody localisation theory some kind of

**[00:29:48–00:30:26]** p18 · §5.2 · `thm:action-factors` · 构造

formula for what this AG is and and you can like stare at this formula and what you hope is that it just tells you that AG is equal to O That was sort of basically the way people always wanted the argument to go. Unfortunately, it doesn't tell you this. It tells you that it's some kind of cohomology of some giant space of opers on the generic point of the curve with coefficients in its dualising sheaf. And it turns out that because the geometry of these spaces is so weird, that kind of pushforward is actually the same as the de Rham pushforward.

**[00:30:26–00:30:56]** p18 · §5.2 · `thm:action-factors` · 构造

What was the pushforward you were actually looking at? Yeah, the pushforward was omega, like in the world of coherent sheaves, and it turns out that it's also the same as the like de Rham pushforward, and so in other words it's basically just the relative homology of the space of, this giant space of opers over LocSys, well, irreducible, and in particular it admits a flat connection with regular singularities, this kind of thing. That's the, those are the words I can say more about during office hours.

**[00:30:56–00:32:10]** p18 · §5.2 · `rem:proof` · 注

Okay, so let me take these three things as the input. But in particular, I'm never saying like, oh, well, you can just, okay, people who know the mottos around this Kac–Moody localisation will see that this is all very different from I think what you kind of might have imagined doing with that theory. Okay, so So let's proceed from here. So first is I'm going to claim that this AG irreducible is actually a vector bundle. So remember, a perfect complex is essentially a complex of vector bundles, at least locally. And so here I'm saying it's really just like it's a vector bundle, no cohomological shifts allowed, nothing like this.


## §5.1 Whittaker 系数

**[00:32:11–00:33:33]** p16 · §5.1 · `def:whittaker0` · 构造

And so here's the... Well, there's various ways you can do this. You can do this actually directly with this theory of opers and Kac–Moody localisation, but I sort of like to do it a different way. So I need some quality of chalk at this point. OK. So it's enough to show that for every sigma, a local system... Let's say I take a... a local system really over the ground field that if I pull back and let's say this is irreducible if I take the fiber of this AG I want to show that this is in cohomological degree zero let's say I call this AG sigma and you can do this via some geometric representation theory

**[00:33:34–00:35:02]** p16 · §5.1 · `def:whittaker0` · 构造

which is sort of fun. Okay, so what am I going to say? So if I take D modules on Bun_G and I kind of tensor over this category with fact, where this is like I sigma the pullback, so let me say that by definition this is my category of Hecke eigensheaves. and what we discussed last time was that basically because we're in this irreducible world and we can forget about Eisenstein objects because of that this category of Hecke eigensheaves is just isomorphic to the category of modules over this algebra where if I apply the forgetful functor here

**[00:35:02–00:36:31]** p16 · §5.1 · `thm:coeff-ff` · 构造

to vector spaces. This is the same as this functor of Whittaker coefficient. And I guess I don't need the eraser yet. I'll hide this also. OK, so now we'll get basically confused things a little bit. So this functor of, OK, so if I define this Hecke sigma, by our previous discussion, Hecke sigma, sort of I should say, it factors through Shv_Nilp because we said any Hecke-Eigen sheaf for sort of an actual for an actual local system, an actual K-point, really goes through this category of D-modules with nilpotent singular support. And so this

**[00:36:32–00:37:38]** p16 · §5.1 · `thm:coeff-ff` · 定理

function of Whittaker coefficients is going to actually factor through here. And it turns out, so I guess at this point I'm going to use sort of repeatedly in various forms a result of Kevin Lin. So it turns out that this function of Whittaker coefficient actually is exact. on Shv_Nilp. There's some normalising cohomological shift to put here, but let's say I put the cohomological shift. So this is this idea that Whittaker coefficients are microstocks. So this is, I guess, due to me and Joachim, and then there's another proof due to Nadler and Taylor, and our approach

**[00:37:38–00:38:56]** p16 · §5.1 · `thm:coeff-ff` · 定理

It's kind of a quick argument using some of this AGK-RRV theory plus Kevin's thesis. And moreover, it equals the functor I would call coefficient shriek. So this is using upper stars and lower shrieks. Okay, so what does that tell you now in terms of this AG? So this is sort of the geometric. Does this mean that there's some, sorry, does this mean that there's some kind of, like, something halfway between lower star and lower street for which you change the definition of Whittaker coefficient to that, then you wouldn't have any cohomological shifts? I definitely don't know how to say that, yeah. But you say it's equal, that equal is also up to cohomological shifts, yeah? That equal is also up to cohomological shifts. Okay, but you don't know if there's something halfway between where...

**[00:38:56–00:40:17]** p16 · §5.1 · `thm:coeff-ff` · 构造

everything is just naturally in degree zero for me it is not easy to construct a natural transformation exactly between these two things but are the shifts in even degrees? the shifts are by even amounts, yeah well, I mean, again, it's one of these things you can normalise the shifts so that they disappear like, that doesn't The shifts don't bother me at all, it's just that you have to get the normalisations right once and for all. I don't know if that addresses your... Yeah, I think I just need to understand the details. But I'm not asking you to explain the details necessarily. Okay, so again, it's like the following sort of nature. So when you deal with this Poincaré sheaf, I think I gave an official definition, which is that you do like...

**[00:40:17–00:41:04]** p16 · §5.1 · `thm:coeff-ff` · 构造

You take this exponential sheaf on A1, you star, pull it back to bun-n omega, and then you shriek, push it forward. So you can also take the IC sheaf here. So that gives you one possible room for cohomological shift. And I think in this business you also need an additional cohomological shift by the dimension of Bun_G. Those are the shifts. Okay, so you end up with this sort of picture.


## §5.2 范畴化的几何 Langlands 等价

**[00:41:04–00:41:34]** p18 · §5.2 · `thm:action-factors` · 构造

And so what does that tell us about this A-sigma now? So the first thing is that this category, so I have this forgetful functor down to vector spaces, and then it has this sort of left adjoint, which is given ultimately by kind of this object, this Poincare shriek, but kind of with, you force it to be a Hecke eigensheaf. That's what it kind of...

**[00:41:34–00:42:46]** p18 · §5.2 · `thm:action-factors` · 构造

I guess, maybe I should say it a little bit more like this, but I'm saying that this is the same as this category of Hecke eigensheaves, which you can define using this Shv_Nilp, and then here's some kind of functor of Whittaker coefficient, and here's some Poincaré sheaf, but you should force it to actually be a Hecke eigensheaf by this sort of tensoring up procedure. And so, now this functor is t-exact, and so that's telling me that there's a t-structure on this category so that the forgetful functor is t-exact and so that implies that this I have a t-structure on this a g sigma modules so the forgetful functor is t-exact and so that automatically implies that this a g sigma is in degrees less than or equal to zero

**[00:42:46–00:43:53]** p18 · §5.2 · `thm:action-factors` · proof

just, for example, if this is exact, then the left adjoint is right exact, and then you just, so that's, you run the composition and that has to be right exact. Then in addition, Kevin also shows that this Poincaré sheaf sheaf is equal to the sheaf Poincare star, again, up to some shifts, I'm not going to write it, but up to to Eisenstein error. So in other words, if you work in the cuspidal world, then this shriek-poncret sheaf, again defined using upper stars and lower shrieks, is the same as the star-poncret sheaf defined using upper shrieks and lower stars. And so if you think what this is saying in this case, this is going to say that

**[00:43:53–00:45:15]** p18 · §5.2 · `thm:action-factors` · proof

This forgetful functor actually has a right adjoint, which is given by its left adjoint. So sort of unwinding what all this is, what I'm going to say is this coefficient star is equal to this coefficient shriek, and this has a right adjoint, which is given by this star version of the Poincaré sheaf. and then this Poincare star is equal to this Poincare shriek for these irreducible sigmas. And so that tells you that this functor also has a right adjoint and then by exactly the same sort of logic that's, well, it's the right adjoint to the forgetful functor now and therefore it's left exact and so that gives you that this AG sigma has to be in degree zero.

**[00:45:16–00:46:03]** p18 · §5.2 · 题外

Yes? Yep. Yeah, that's completely consistent. So, like, you can use Kac–Moody, you can use a bunch of things in the literature at this stage if you wanted to, to deduce that it was non-zero. So for me that's not like a big concern, but absolutely, for the way I'm presenting the discussion, it could be zero. Yeah. Oops. Okay. So now I want to...

**[00:46:04–00:47:13]** p18 · §5.2 · `rem:proof` · 注

start using this so I'm going to use some kind of additional geometry of this moduli space of local systems so first I'm going to make one more assumption which is that if the genus of my curve is equal to 2 then I want G∨ to have has no SL2 factors In other words, we're basically reduced in the beginning to G being a simple group. That's not super hard to... Well, it's an adjoint group, so it's just a product of simple groups. And then I'm just saying that I want the group to not literally be PGL2 in the special case when the genus is equal to 2. I always think that this is really funny.

**[00:47:13–00:48:41]** p18 · §5.2 · 题外

argument doesn't work in this specific case um i mean basically in type a all the hard things were known already and i mean yeah so there are many possible arguments you can give but yeah like that's the way that we do it in in the paper yeah but like you could have done it using this um basically the ideas that were present in this like Frankl-Gaitsgory-Volinin project from many years ago. So those ideas are sufficient. I mean, like, what am I... I guess another way to think about what sort of problem... Another way to think about what we're struggling against here is the problem of showing that extracting Whittaker coefficients is fully faithful on the cuspidal category.

**[00:48:41–00:49:16]** p18 · §5.2 · 题外

That was sort of known just since prehistory in the case of GL_n. So you can... Is this related? There's an approach to that problem without using Kac–Moody localisation. That's just the fully faithfulness of the Whittaker model. So due more or less to Piatetski-Shapiro, Shapiro, and Shalika. But you can... Frenkel, Gaitsgory, and Valona, and part of what they did was explain how to run those kinds of arguments in the geometric setup. And then...

**[00:49:16–00:50:27]** p18 · §5.2 · 题外

Beraldo gave a sort of more souped-up modern treatment of that kind of problem that's less ad hoc and more related to these kinds of methods. Other questions? So in this case, the irreducible locus is not destroying any of the points, or is it? Correct, exactly. So that's, yeah, it's like connected, yeah. Okay. Okay, just I wonder, because here, the Hec category is defined in some way as a quotient, but there it's like a subcategory. So, the natural map is from D-module. You mean here? Yes. Yeah, okay, but this has a regular term, which is a similar style. But then the composition from Hec into D-module and then back to Hec is not an identity. That is correct. Yeah.

**[00:50:27–00:51:15]** p18 · §5.2 · 题外

But I guess when I write this, this is what I first did with this operation. Yeah. It's not literally a quotient either. I want to be slightly careful about that. But it's just that there's these directions with the arrows. I mean... It's not a very gay quotient. Is that what you mean? That's not any kind of quotient. Well, isn't it a quotient in the same sense that, like, R going to R mod I is a quotient?

**[00:51:15–00:51:47]** p18 · §5.2 · 题外

Which, okay. Or is it? Yeah, that's a good picture for what it looks like, yeah. Like, I would picture it as sort of like, there's this category of D-modules on Bun_G, it's some kind of category that like lives over this moduli space of local systems, and these Hecke eigensheaves are like the fibre at the point. And so, you can sort of both restrict, and you can also induce in this setup.

**[00:51:51–00:53:31]** p18 · §5.2 · `rem:proof` · 定理

Okay, so then the inputs are the following. Well, okay, I didn't need this assumption for the first thing. This space of this LocSys_{G∨} is a classical LCI, which is equivalent to classical in quasi-smooth. So this phrase classical means that O is in cohomological degree zero. And this is due, I think, to Beilinson and Drinfeld. It uses flatness of the Hitchin map plus, what did I want to say? Y plus anything. Oh, plus the generation. No. The generation. It's very different from saying that the tangent complex is in one degree. That's not what I'm saying.

**[00:53:36–00:54:14]** p18 · §5.2 · `rem:proof` · 定理

Like, locus itself, just by deformation theory, in the case of, again, a semi-simple group, locus irreducible is just smooth. That's what the deformation theory gives you. But, yeah, but, I mean, it's a funny situation, actually. So this, like, this implies the corresponding Betti assertion, and I really don't know a direct argument for the Betti assertion.

**[00:54:16–00:54:46]** p18 · §5.2 · `rem:proof` · proof

This argument really uses this degeneration from de Rham to Higgs in an essential way. Excuse me, what's the claim here? Is the claim equivalence itself, or are you claiming that... Okay, so let me say, this quasi-smooth is some deformation theoretic condition that's extremely easy to check, and it just falls out in this case. It's basically the fact...

**[00:54:46–00:55:16]** p18 · §5.2 · `rem:proof` · proof

In this case, it amounts to the fact that if you take like de Rham cohomology on a curve, it lives in degrees 0, 1, and 2. So that's what the quasi-smoothness amounts to in this case. Very, very easy to check condition in derived algebraic geometry. And then there's this much more subtle assertion, which is related to a kind of like flatness. Like you could say it's that locus is flat over a point as a kind of equivalent formulation. And that's the statement that it's classical, that the structure sheath lives in cohomological degree 0.

**[00:55:21–00:56:03]** p18 · §5.2 · 题外

And, yeah. Other questions? I guess I'm... And that uses this hypothesis that if G equals 2, then G checkers... No, no, it doesn't use this, yeah. Not used so far. But it does use that G is greater than or equal to 2? It does use that the genus is at least 2. Yep, that's right. One kind of picture you can have is the following. Well, I guess...

**[00:56:04–00:57:04]** p18 · §5.2 · `rem:proof` · proof

maybe let me come back slightly to this but what you should think is that there's sort of the cotangent space to Bun_G in general and then there's the Hitchin base in general and this moduli of Higgs bundles is always flat over the Hitchin base but under this assumption that the genus is at least two and that the group is semi-simple that's exactly the hypothesis for the Hitchin base to be classical The Hitchin base involves some kind of R-gamma of, like, some differentials, and you want to make sure you don't see R-gamma of O, and you want to make sure that omega is ample, so that the cohomology finishes. Just in full generality, yeah, and then the sort of obvious fact is that the Hitchin... There's a subtle assertion, which is the flatness, and then there's an obvious assertion, which is that genus at least two and semi-simple means that the Hitchin base is...

**[00:57:04–00:58:42]** p18 · §5.2 · `rem:proof` · proof

classical, which is just staring at the formulas. Oh, I still have this board. The next assertion is that if I take these reducible local systems instead of LocSys G∨, this has codimension greater than or equal to 2. So this really uses our new hypothesis. And I'll explain the proof of this later if there's time. It's kind of fun. The third thing is that locus irreducible is simply connected. So this gets to your question about whether this is just a whole bunch of points. It's not. In particular, it's connected. And even more, it's simply connected. And let's see, I mean, for example, in the Betti sense, which is why that's where the regular singularities enters in.

**[00:58:45–01:00:00]** p18 · §5.2 · `rem:proof` · proof

And this also uses our hypothesis. LocSys itself? LocSys is, no, it actually has multiple connected components. So for example, for, well, for PGL2, for example, like if you have a PGL2 bundle, the moduli space breaks up into two components, just like... But beyond this? Beyond this, then it, outside of the case of elliptic curves, yes. So this was shown by Beilinson and Drinfeld that they computed the irreducible components, which are also the same as the connected components of LocSys, and are also the same as the connected components of Bun_G for a semi-simple group. In the case of semi-simple groups, yeah.

**[01:00:01–01:01:06]** p18 · §5.2 · 题外

But does that match up under Langlands, or does Langlands do something funny? But that doesn't parse, because under Langlands it's G versus G∨, whereas now I'm doing this crazy thing of mapping LocSys to Bun_G, which is not something you want to necessarily think about in Langlands. G∨ and G∨. G∨ and G∨, yep, that's right, yeah. Instead, the decomposition into connected components on one side is about the action of the centre on the other side, so like BZ, X on BG, and it's, yeah. Okay, so with these things in mind, the argument's pretty easy, so let me take J to be the embedding of irreducible local systems into all local systems, and let me take I

**[01:01:06–01:02:23]** p18 · §5.2 · `rem:cohnilp` · 构造

to be the complement of reducible local systems. So what I'm going to do is consider AG mapping to this J lower star of AG irreducible. And then this has a kernel just, I don't know, I would write it like this, but this is like local cohomology of AG along this closed. And what we're going to do is just sort of, and this is an exact triangle, and we're just going to stare at this diagram a little bit. So the first thing is that this AG irreducible is a vector bundle with a flat connection with regular singularities.

**[01:02:24–01:02:55]** p18 · §5.2 · `rem:proof` · 定理

Our assumption C plus Riemann-Hilbert implies that AG irreducible is now isomorphic to O on this moduli space of irreducible local systems direct some number of times. Of course, we hope to prove that this integer n is equal to 1. And let's say this is an isomorphism as quasi-coherent sheaves. So I don't really care where the flat connection with regular singularities came from. I'm not including it in the assertion, but that's the...

**[01:02:55–01:04:47]** p18 · §5.2 · 题外

thing I need. Questions there? Yeah, I guess maybe let me make one additional comment about the C, but it's sort of like the, what was it? From C? Oh, okay, so if you have a vector bundle with flat connection and regular singularities, so that on any complex algebraic variety, for example, that That corresponds to a representation of the fundamental group. In this case, the fundamental group I'm saying is trivial. Let's say on any smooth variety or smooth stack. In this case, the fundamental group is trivial. Therefore, this vector bundle with connection had to just be isomorphic to O, direct some number of times with itself, and the connection has to be trivial. Does that answer your question?

**[01:04:48–01:05:56]** p18 · §5.2 · `rem:proof` · 注

I think that there's so there's a perspective on it due to Dario Beraldo I guess and this is also something which isn't necessarily I think when he was Okay, so the statement is that if you, okay, there's this derived geometric Satake isomorphism, and in a suitable sense, this Langlands functor you can prove is compatible with derived geometric Satake, and you can ask kind of like what extra structure does that tell you on this AG, like if you interpret that statement in terms of this AG, and it turns out some combination of

**[01:05:56–01:06:57]** p18 · §5.2 · `rem:proof` · 注

results due to Dario and Nick Rozenblyum. And then probably you need a little bit of extra work that's not in the literature, but that all would tell you that there is a connection on this. That would give you the flat connection. So you can think of that flat connection as encoding the equivariance with respect to this derived Satake. Yeah, and there's this funny situation where the formulation of derived Satake actually sort of took a long time to manifest in the de Rham setting, and so Dario proved this kind of principle in the Bedi setting, but now there is a definition in the de Rham setting, and so someone should do a little bit of work to really make sure that it does the things that we say it does. But, yeah.

**[01:06:58–01:07:31]** p18 · §5.2 · `rem:proof` · 注

Yeah, but from that point of view, it's not obvious, for example, that it has regular singularities. Yeah. Yeah. In fact, it's... I'm not... The proof we have of this result uses the fact that affine spaces are simply connected. Yeah, but that's not true in the de Rham world, but it might... I just, I don't know. It might be the space of local systems is actually simply connected in the de Rham sense also. And then you don't need to worry about the regular singularities.

**[01:07:32–01:08:52]** p18 · §5.2 · `rem:proof` · 注

that's like something I should maybe be more cautious before saying in a talk but it might be false for trivial reasons but I don't I don't see see it okay other questions comments okay so that's the sort of structure of this AG irreducible now we see that it has this very very simple structure and now okay so Now, using this theory of Eisenstein series, this is isomorphic to this. This local cohomology of AG is the same as the local cohomology of O, because these two are isomorphic when you restrict to the locus of reducible local systems, let's say, by the Eisenstein theory.

**[01:08:52–01:09:26]** p18 · §5.2 · `rem:cohnilp` · 构造

We call the following, so on any Cohen-Macaulay variety, say Y, with I from Z into Y closed, if you do the local cohomology of OY, this is in cohomological degrees greater than or equal to the codimension of Z.

**[01:09:33–01:11:22]** p18 · §5.2 · `rem:cohnilp` · 构造

So now, for us, what's happening is the local cohomology of O of LocSys_{G∨} is in degrees greater than or equal to 2, and I guess that's by B, is that right? Well, by A and B. So B gives me the codimension, A says that locus is Cohen-McAuley. That's like the definition of Cohen-McAuley. But I just emphasise that at this point, in some sense, you're really using some honest commutative algebra. So this is something, some kind of general derived algebraic geometry stuff, but the fact that LCI implies Cohen-Macaulay, well, I mean, I would say it's outside the, I mean, I don't know, it depends how you interpret it, but for me it's outside the world of derived algebraic geometry. It's kind of just in classical algebraic geometry.

**[01:11:23–01:12:23]** p18 · §5.2 · `rem:proof` · proof

Okay, so then we're done. So what does that imply? So that implies that this map from AG into this J lower star of AG irreducible is an isomorphism on H0. I guess H0 of this AG is isomorphic to H0 of this J-lower star of AG irreducible. Or just the same, if I take H0 of global sections of AG, now this is isomorphic to H0 of global sections of this AG irreducible. This we computed was K last time, and this now is just H0 of global sections of O direct sum.

**[01:12:23–01:13:30]** p18 · §5.2 · `rem:proof` · proof

n many times. And, well, the only way that this can, how should I say, this contains a copy of K direct sum n, and so that implies that n is equal to 1, first of all. I lost my eraser. What did I do with it? I keep putting it in all these weird places. Okay. So that implies that n is equal to 1. and that implies that this AG irreducible is isomorphic to O irreducible and now what we need to show is that our actual map eta from O irreducible to AG irreducible which is isomorphic sort of abstractly to O

**[01:13:33–01:14:04]** p18 · §5.2 · `rem:proof` · proof

isomorphic as quasi-coherent sheaves we need to show that this map is an isomorphism and for example you can restrict to any sigma in locus this you check irreducible and then we have a map of algebras from K to a one-dimensional algebra this AG sigma and so that implies it's an isomorphism

**[01:14:12–01:14:49]** p18 · §5.2 · `rem:proof` · proof

In other words, kind of clearly, once we were here, we're basically done, but just to say, you could worry about whether your initial, I mean, you should worry about whether your initial map was an isomorphism, but I'm just saying, actually, that was forced on you. Yeah. So, okay, that's the way the argument goes. Any questions? Would there be a way to prove that n is equal to 1 by using information from the reducible?

**[01:14:50–01:16:15]** p18 · §5.2 · `rem:proof` · proof

local systems, or do you really need to compute the global sections? I would say we did just prove it using information on the reducible local systems. Yeah, that's exactly the picture I have in mind for this. Yeah, I mean, like in terms of kind of, I have the following picture in terms of sort of vague. analogies with like spectral theory or something. So what are we trying to do? So we're trying to compute this AG. And I explained last time that that amounts to computing Homs from this Poincaré sheaf to some Hecke functor applied to the Poincaré sheaf. That's like the information that's in here. And then I'm saying the following. So there's this sort of statement that global sections of AG is equal to scalars. So this is kind of the idea that we can compute that.

**[01:16:15–01:16:41]** p18 · §5.2 · `rem:proof` · proof

So maybe you think of that as an inner product between Poincare and Hecke applied to Poincare. Then I'm saying that we can, that's hard to access directly, but if you integrate over all the possible Hecke functors, that's easy to calculate. You just get sort of one as the result. And now, integrate over all the possible Hecke functors, that's sort of integrating over this moduli space of local systems. So then I have this.

**[01:16:41–01:18:21]** p18 · §5.2 · `rem:proof` · proof

That's the sort of vague picture I have. In reality, you need all of this kind of extra stuff about like a connection and blah blah blah in order to make the argument go through. Other questions? I'm using that throughout, so I guess last time, basically in order to say that O being the same as this AG was sufficient for geometric Langlands, that it's really essential that the Poincaré sheaf essentially generates the category under the Hecke action. Okay, my question is how do you show this map is not zero? This map? Yes. So I'm saying it's because it's a map of algebras. Ah, okay.

**[01:18:21–01:19:42]** p18 · §5.2 · 题外

If you have a one-dimensional associative algebra, the unit map was an isomorphism. Do you plan to talk about Kac–Moody localisation? I am going to do office hours at 3.30 today about it. Yeah, so what I do want to say is just, I don't know, I think that this calculation of B is sort of fun. It's very similar to the calculation for C, and so I just sort of want to explain B, so that we'll...

**[01:19:42–01:21:12]** p18 · §5.2 · `rem:concrete` · 注

Maybe get a feeling for where some of the hypotheses come from. So first I want to give some kind of generalities and some kind of part of commutative algebra. So let me say a derived scheme is quasi-smooth. First of all, derived scheme of finite type over a field. really lots of people know this but if the tangent complex of S is kind of in degrees zero and one and what I really mean is well it has tor amplitude zero one and maybe the the so this is tangent complex another way to say it is that the the

**[01:21:13–01:21:46]** p18 · §5.2 · `rem:concrete` · 注

So, I guess I'll put almost finite type. Another way to say it is that the fibres of this tangent complex are just in degrees 0 and 1. So you said you don't know a direct proof in the Betti setting for this fact that LSG check is classical. Is it? So it's not just a consequence of the k-pi-1 property for the curve? For the curve? Yeah. No. Because wouldn't that say that if you took the...

**[01:21:46–01:23:08]** p18 · §5.2 · `rem:concrete` · 注

Yeah. For example, it's not true for G_m. Like, for the group G_a, this moduli space of local systems is kind of just the cohomology of the variety with a shift. So in particular, there's a contribution in degree one. G_m kind of just looks like an exponentiated version of this. and then SL2 looks like a kind of non-abelian version of this picture but miraculously it's kind of in some sense it's in purely in degrees minus one and zero um so um uh I called it S uh god I regret that okay for S um quasi-smooth um there's two invariants I can attach so I'm going to talk about um uh

**[01:23:11–01:24:33]** p18 · §5.2 · `rem:concrete` · 注

The Krull dimension of S, which is just, it's like Krull dimension as you know it. It's the largest sequence of irreducible, nested sequence of irreducible subschemes that you can find. It doesn't have anything to do with derived algebraic geometry, it's just this like coarse measure of size. And then there's also the virtual dimension of S, and this is by definition the Euler characteristic of the tangent complex. And... Sorry, but is S here a stack or a scheme? It's not going to make a difference. Okay, but maybe I don't know what S red and stuff means for stack. So the Krull dimension of a stack is like you choose a smooth cover of it, and then it's just the difference of the dimension of the fibers and the dimension of stacks. Okay, thanks.

**[01:24:36–01:25:48]** p18 · §5.2 · `rem:concrete` · 注

So all of the properties I'm going to say reduce immediately to the situation of varieties. So that's why I'm not... I would say cohomological. So, yeah. I mean, if you take the fibers of the tangent complex... Okay, so what commutative algebra tells you... is that you can think about that this S is classical if and only if the Krull dimension of S is equal to the virtual dimension of S. So I think of it as, so let's, I mean, first of all, under this hypothesis that S is, okay, so if S is quasi-smooth, then that implies that you have this

**[01:25:48–01:26:17]** p18 · §5.2 · `rem:concrete` · 注

this condition. So I think of this virtual dimension as something which is kind of easy to calculate for moduli spaces, for example. So imagine your s came up as some kind of moduli space, then of course you can compute the virtual dimension. I mean, that's just, it's like, of course it's a joke. I'm sure someone's going to come and tell me that there are many examples where that's not true. But for the kinds of things that come up in this business, this number is usually very easy to calculate. On the other hand, knowing the Krull dimension of a moduli space is like,

**[01:26:17–01:26:52]** p18 · §5.2 · `rem:concrete` · 注

A very, very significant thing. It really tells you something about kind of like how big that moduli space just physically is. It's like about constructing actual objects and not just about the deformation theory of those objects. No? Could you have some derived structure on the boundary on some closed subsec? No. If it's quasi-smooth, then that can't... That's what this is saying.

**[01:26:56–01:27:53]** p18 · §5.2 · `rem:concrete` · 注

So, I mean, if, like, okay, if you think about it, a local model for this quasi-smooth kind of derived algebraic variety, derived algebraic scheme, derived scheme, let's say, is that you take, like, an affine space mapping to an affine space by a polynomial map, and you take the fibre over zero. And I'm saying that, so being classical is essentially that that map is flat near zero. I'm saying that you can check flatness of a map between smooth varieties just using the Krull dimension of the fibre. This can be flat, that map, if only if the Krull dimension of the fibre was the expected dimension. So this is like familiar commutative algebra, I claim. This is just kind of an intrinsic way of expressing that idea. They didn't mention the coordinates themselves.

**[01:27:53–01:29:23]** p18 · §5.2 · `rem:concrete` · 注

So you can think of the virtual dimension as the expected dimension. In general, you also have the estimates that the virtual dimension is going to be less than or equal to the Krull dimension, which is less than or equal to the virtual dimension plus an error term, which is the maximum overall points in S. of the dimension of this H1 of TSS. And maybe just a toy local model for this is to take S to be 0 times 0 over this affine space. So in this case, the Krull dimension is equal to 0. The virtual dimension is actually negative. And the dimension of

**[01:29:23–01:29:35]** p18 · §5.2 · `rem:concrete` · 注

the tangent of, well, say the tangent complex to S at zero is going to equal K to the n, but living purely in cohomological degree one.

**[01:30:00–01:31:08]** p18 · §5.2 · `rem:concrete` · 注

OK, so now let's go back to our problem. So what we're doing is we're taking, well, let me switch from G to G check. G check to G, just for simplicity. And so now I'm taking all parabolics inside of G other than G itself. And what I want to show is that the The, let's say, Krull dimension of this locus P is less than or equal to the Krull dimension of this locus G minus 2, where let me comment that this equals the virtual dimension by this Balanson-Drinfeld result. So again, I have this running assumption that the group is adjoint, well, that part doesn't matter here, and that it should be semi-simple though.

**[01:31:08–01:31:33]** p18 · §5.2 · `rem:proof` · proof

and that the genus is at least two and eventually we'll run into that one funny exception. But is it, so in the Bales and Drinfeld result, the H, sorry, the H1 there, is it zero or not? No, no, it's not, yeah. Okay, so that's why it's very subtle. That's why it's subtle, yeah. So, I mean, for example, you can run this for the dual numbers. The dual numbers are not.

**[01:31:33–01:32:35]** p18 · §5.2 · `rem:proof` · proof

derived, they're classical algebraic variety but you I mean you do have this non-trivial error term and so yeah so it's kind of like I guess what I'm saying is like if you're but if you punctured your surface just once then you would get for kind of so to speak trivial reasons then it's true for trivial reasons exactly so it's kind of yeah you can think of You can think of, I think, that's exactly what Nitu was saying, was that you can think of like LocSys Betti as kind of G to the 2G, well, the group to the 2G many copies, but then with this single relation imposed, and so it's about the flatness of that morphism, at least in year one, but I think it must be flat in general. But again, flatness is kind of subtle. Yeah, so what this is saying is like, being classical is about

**[01:32:35–01:33:02]** p18 · §5.2 · `rem:proof` · proof

This sort of equality, but in general, there's, like, you can say how badly can this fail for a general quasi-smooth thing, and I'm saying there's an inequality in one direction, a priori, and there's, there's kind of, it can't, like, the gap between these two things can't be too, too large. Like, in principle, this is something very computable, and so...

**[01:33:02–01:33:48]** p18 · §5.2 · `rem:proof` · proof

This tells you something about how badly it can fail for a given quasi-smooth variety. Let me just give a piece of notation, which is convenient for me. So I'm going to just write absolute value of H to mean the dimension of H for a group H. And why do I only write this for groups? There's no reason. It's just I think that probably Beilinson and Drinfeld did that in their book at some point, and I just...

**[01:33:48–01:34:59]** p18 · §5.2 · `rem:proof` · proof

stored in my brain as convenient notation. So, okay, so in that case, what the virtual dimension is, is, let me just emphasize, it's 2G minus 2 times the dimension of the group. That's what the deformation theory tells you. Okay, so my job is kind of to estimate this Krull dimension of locus P and make sure it's not too big. So, so first, if H is reductive, then that implies, Well, I guess let me give some examples. So if H is semi-simple, then let me just emphasize again, Beilinson and Drinfeld say that the dimension of this noxus H in either sense is equal to the order of H, so to speak, the dimension of H times 2G minus 2. If H is equal to G_m,

**[01:35:00–01:35:31]** p18 · §5.2 · `rem:proof` · proof

Then you can see the following. So this LocSys_{G_m} is going to map down to the moduli space of line bundles, which is smooth. It's essentially the Jacobian. Yeah, maybe I should have emphasised that being smooth is about the vanishing of this space. So in particular, this is telling you that if you're smooth, then your virtual dimension equals your full dimension, which of course is very standard.

**[01:35:31–01:36:38]** p18 · §5.2 · `rem:proof` · proof

So this is smooth, so easy to estimate. And then the fiber over the trivial bundle is, so to say, the derived scheme R-gamma of omega-1. And so this is something which is isomorphic to H0 of omega-1 times the derived scheme, which is 0 times 0 over H1 of omega-1. and this is a copy of, let me just say, 0 times 0 over A1 and so this is telling me that LocSys^{dR}, it's essentially classical up to this one factor that it has, this 0 times 0 over A1 and so what's happening in this case is that I get that the virtual dimension is equal to the Krull dimension exactly minus 1 and if you combine these two

**[01:36:41–01:38:37]** p18 · §5.2 · `rem:proof` · proof

Then I get that for H reductive, which I swear will be important, the virtual dimension is equal to the Krull dimension plus the dimension of the centre of H. And this virtual dimension is the thing which is always 2G minus 2 times H. Minus, you're saying. Yeah, so this... So let me just emphasize again that this is really a non-classical stack, but it's kind of only, it looks like a classical stack times this 0 times 0 over omega 1, which means its virtual dimension is too small, exactly. OK, so now what I'm going to do is take this locus P and map it down to locus M, where M is equal to P mod

**[01:38:37–01:40:05]** p18 · §5.2 · `rem:proof` · proof

NP, so NP is equal to the unipotent radical of P. And so, and this M is the Levi quotient, so that's why I was saying all this stuff about general reductive groups, is that this is some reductive group. Let me just think for one second what I want to say. Yeah. Okay, so now... I'll make a couple claims about this situation. So the first claim is that for every sigma in this locus M, the Krull dimension of the fibre at sigma is less than or equal to 2G minus 1, I think, times the dimension of this NP. Yeah.

**[01:40:06–01:41:29]** p18 · §5.2 · `rem:proof` · proof

and so the reason for this is that this locus this fiber is equal to a twisted version of locus NP itself and then you if you look at the tangent so this Krull dimension of locus NP or its sigma twisted version is going to be less than or equal to the virtual dimension plus this dimension of H1 of the tangent complex and this is equal to the order of this group times 2G minus 2 plus some H2 de Rham, well the dimension of some H2 de Rham of a local system of rank equal to the dimension

**[01:41:29–01:42:03]** p18 · §5.2 · `rem:proof` · proof

of NP. So in other words, I just have some honest local system, vector bundle with connection, of this rank, and I'm just computing its top cohomology on the curve. That's Poincare dual to the zeroth cohomology, and the dimension of zeroth cohomology is bounded by the rank of the local system. And so that's less than or equal to this, plus this.

**[01:42:03–01:43:47]** p18 · §5.2 · `rem:proof` · proof

and so that gives the argument that gives this term and so now the next thing is that the so that was claim one claim two is that this locus P mapping down to locus M is actually generically smooth and here the proof is the following so So for sigma in this locus M, the obstruction to smoothness of the map at this point is again some H2-Durham, I mean by duality essentially H0-Durham, of the Lie algebra, this NP, twisted by sigma.

**[01:43:47–01:44:52]** p18 · §5.2 · `rem:proof` · proof

A cocharacter, 2ρ∨ of G minus 2ρ∨ of M. So 2ρ∨ is the sum of the positive coroots for G. So taking all the coroots for G and then subtracting the ones that come from M. This is a map from G_m into the torus, but actually it factors through the connected component of the centre for M. and so this gives rise to an action of LocSys G_m which is connected on LocSys M and it's easy to see that you can modify sigma by some rank 1 local system in this precise sense of using this character to make the H2 vanish so what I'm saying is if you think about this in the case of

**[01:44:52–01:45:41]** p18 · §5.2 · `rem:proof` · proof

So what I need to ensure is that this local system has no subquotients that are trivial local systems. And this sort of tensoring by some character is going to change all of the, it acts sort of non-trivially on all of the possible subquotients. So it always, there's a filtration on this N sub P. So that on each of the subquotients, this looks like just tensoring by the given local system raised to some positive power. That's the important thing. So you can always force any of the local systems that came up here to be non-trivial after this flowing.

**[01:45:41–01:46:59]** p18 · §5.2 · `rem:proof` · proof

like let me say this more simply in the case of what's happening in the case of the Borel so this has some filtration on it indexed by the positive roots and what I want to say is that you can just you can you can modify this in a way that the alpha root space changes by tensoring by this local system raised to the height of alpha and of course you can force any given subquotients to become non-trivial by doing that operation okay so now What does this give us? So this gives us that the... Let's put these two things together. So what I claim is that this tells us that the virtual dimension of this locus P is going to be... Sorry, the Krull dimension of this locus P is going to be less than or equal to the Krull dimension of this...

**[01:46:59–01:47:45]** p18 · §5.2 · `rem:proof` · proof

locus M, plus, okay, plus what? The contribution coming from these fibres, but actually I only have to worry about these fibres at the points where this map was not smooth. Plus the Krull dimension of these fibres minus one. And so now,

**[01:48:04–01:49:10]** p18 · §5.2 · `rem:proof` · proof

Okay, let me, I'm slightly, I'm saying it a little bit, okay, let me, okay, I'm going to keep it here, but the inequality is coming from the following place, which, like, exactly, I should organize my way of saying this a little bit better. okay so it's coming from the following place of course the Krull dimension of this locus P is less than or equal to the Krull dimension of locus M plus the dimension of the fibers everywhere yeah that's that's what yeah that's what dimension theory and algebraic geometry gives you okay so now what are these what are the dimensions of the fibers possibly look like so okay there's this like locus where the morphism is smooth

**[01:49:10–01:50:31]** p18 · §5.2 · `rem:proof` · proof

And in this case, I know what the dimension of the fibers is. The dimension of the fibers is at most 2G minus 2 times the order of this NP. Sorry, I said 2G minus 2 out loud, and I pointed to 2G minus 1. It's better. Over this open, where it's smooth, Krull dimension of the fibers is less than or equal to 2G minus 2. times the order of this NP, which is less than or equal to 2G minus 1 NP minus 1. And then I have this maybe codimension 1 bad locus. And here I use the estimate 2G minus 1 times the order of this group. But because I'm over a codimension 1 locus, that's telling me that

**[01:50:31–01:51:02]** p18 · §5.2 · `rem:proof` · proof

The dimension here is less than or equal to the estimate I set here. By the way, this LSM has potentially several components? Yeah. But when I was doing this, it does have potentially several components, but when I... It works in every component. It works because, yeah, what I was saying is, so this space is connected. I think I said that out loud. So it really does keep me within a given component when I do this construction.

**[01:51:17–01:52:26]** p18 · §5.2 · `rem:proof` · proof

Sorry, you're claiming rather the equality with the cool dimension of fibers replaced by 2G minus one times? Okay, so yeah, so let me just turn this into like algebra for a second. And then say, yeah, so this is my claim. And the point is sort of like what, well, it's almost, I would say, into algebra. The point is that what claim 1 alone gives you is an estimate without this minus 1, but this claim 2 got me down to minus 1. Because of the co-dimension? Yeah, I mean, because the map's generically smooth, so I can do an estimate away from co-dimension 1 that's a little bit better, and then I only really need to apply that claim 1 in its coarsest form over that co-dimension 1 locus. Okay, so now this is...

**[01:52:26–01:54:05]** p18 · §5.2 · `rem:proof` · proof

We said 2G minus 2 times the dimension of this group M plus the term, which is the dimension of the centre of M plus this term. And let's simplify it, well, better. Without loss of generality, P is a maximal parabolic, which implies that the dimension of the center of M is equal to 1. Well, it's equivalent. It's over here. OK, so now what I want to show is that this expression over here is less than or equal to the dimension of locus G minus 2, which is 2G minus 2 times the order of the group G, or dimension of the group G, which is

**[01:54:05–01:55:34]** p18 · §5.2 · `rem:proof` · proof

2g-2 times the dimension of m, plus 2g-2 times two copies of the dimension of this np, what, minus 2. Okay, so the inequality we want, what was that? Okay, great. So now it's algebra, which, god, it's so much, harder to do at the board than in real life give me one second um when i move the terms around so what i'm looking for is um it's both like harder to do and yeah i'm i want this to be less than or equal to wait i'm off by sorry this was um 2g minus one okay so this was a one this is a minus one so these two terms cancel

**[01:55:34–01:56:33]** p18 · §5.2 · `rem:proof` · proof

Now I'm going to cancel this term from the corresponding term over here, and then I have, so I'm going to take this 2 from over here on the right-hand side, and this is going to be less than or equal to, there's a 4G minus 4 coming from this term, minus 2G minus 1 times the dimension of this NP, and so this is 2G minus 3. times the order of this group Np. And so this group is always, as I mentioned, greater than or equal to 1. And 2g minus 3 is greater than or equal to 2, well, if and only if the genus is not 2. Well, for genus greater than or equal to 2. But if the order of this Np is equal to 1,

**[01:56:33–01:57:06]** p18 · §5.2 · `rem:proof` · proof

that can only happen if she has an SL2 vector. Yeah, basically, this is a maximal parabolic. It corresponds to some node in the Dynkin diagram. So that gives you sort of one vector inside of this NP. But if you take any neighbouring vector inside of the Dynkin diagram, then the sum will give you another vector inside of this NP, which is distinct. So as soon as you have a neighbouring vector in the Dynkin diagram, then you see that this has to be at least two. OK, so that gave the estimate on the dimension.

**[01:57:06–01:58:09]** p18 · §5.2 · `rem:proof` · proof

And let me just make a remark about C from before, the simply connectedness. So there the input is the following. So there's this notion of stable bundles inside of Bun_G. And this has codimension 2 outside the case of interest, outside the SL2 genus equals 2 case. and you prove that estimate using exactly the same sorts of arguments that I said before so you just kind of you think what a stable bundle is it's like you don't admit reductions to parabolics of a certain type you just compute the dimensions of all those moduli spaces do a pretty similar so it's a much simpler manipulation because you don't have to worry about this derived algebraic geometry stuff you can just compute the dimensions of the moduli space and directly and

**[01:58:09–01:59:07]** p18 · §5.2 · `rem:proof` · proof

and you get you get this you get a similar manipulation that tells you that this has co-dimension at least two outside of that one case and then the point is that locus G times so if you take all the G bundles all the G local systems whose underlying bundle is stable first of all this is contained inside of locus irreducible it's going to map down to Bun_G stable and this is a vibration with ANs as fibers. So the point is any stable bundle really does admit a connection. So locus mapping to Bun_G, the fibers are affine spaces, but they're potentially a little bit, they might be empty. So they're always sort of torsers for one forms, but they're like pseudo torsers. They might be empty sets. So this map,

**[01:59:07–01:59:35]** p18 · §5.2 · `rem:proof` · proof

gives an isomorphism on the fundamental groups. The embedding of Bun_G stable into Bun_G gives an isomorphism on fundamental groups because of this co-dimension 2 thing, and it's known that Bun_G is simply connected for G simply connected. And so that tells you that LocSys irreducible is now some smooth Dillon-Mumford stack. It has this open, which is dense and simply connected, and therefore it is itself simply connected. It is some standard.

**[01:59:35–02:00:00]** p18 · §5.2 · `rem:proof` · proof

algebraic geometry. The fundamental group of a dense open for a smooth variety, a normal variety, it always surjects onto the fundamental group of the variety itself. So that's sufficient for C. So again, it's just to say it's a similar sort of manipulation. So anyway, that's the argument. So yeah, thanks for... It's still in Mumford, so it's like... The irreducible local systems and the...

**[02:00:00–02:00:23]** p18 · §5.2 · 题外

yeah in this case there's finite automorphism groups yeah so yeah um yeah nothing to to worry about there um okay yeah thanks for indulging me in the in that so yeah okay see you guys next time we'll start talking about uh arithmetic the arithmetic story um and applications to automorphic functions next time so all right thanks
