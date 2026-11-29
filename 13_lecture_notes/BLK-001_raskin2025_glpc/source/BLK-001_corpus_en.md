# Sam Raskin, 2025-07-11, 射影曲线上的几何 Langlands（第 5 讲）— 英文转写

时长 84:08（5048 s）。英文为 faster-whisper large-v3 转写 + `asr/asr_fixes.tsv` 纠错后的结果，
口语未做书面化改写；黑板上写出的公式在文中按纯文本记号出现（`Bun_G`、`coeff_D`、`Rep(G∨)_Ran`…）。
逐块元数据（页码、节、锚点、资料卡）见 `alignment.jsonl`。


## §5.1 Whittaker 系数

**[00:00:01–00:01:28]** p16 · §5.1 · `sec:5.1` · 引子

Let me just say, okay, so the goal I want to, okay, the motto I want to explain right now is that this Rep(G∨)_Ran lets us glue all the Whittaker coefficients of a g-module, not d-module, of a sheaf on Bun_G, an automorphic sheaf. So here's the so the assertion that goes into this is called the Casselman–Shalika formula so okay so first let me just say briefly how Whittaker coefficients work for reductive groups so we explained the case of PGL2 before let me just very briefly say what what you should keep in mind so Whittaker I should say this is sort of the same thing as like Fourier in the setup it's just somehow sometimes we use Whittaker

**[00:01:29–00:02:35]** p16 · §5.1 · `def:whittaker0` · 定义

maybe to emphasize that it's for higher rank groups or but also people use it for GL2. So let me just very briefly say what the setup is. So first let me explain this basic functor. It's just completely imitating what we did before for PGL2. So okay so before we had this Bun^Ω_N so I'm going to do exactly the same kind of thing here so I'll take bundles for the Borel and then I'm going to fiber product over bundles with the torus with a certain point which is a rho-check of omega the one forms on the curve and by definition this is rho-check which is an honest co-character of omega to the one half so this is just a certain point so I just

**[00:02:35–00:03:51]** p16 · §5.1 · `def:whittaker0` · 定义

remark that if I, okay, so here, first of all, rho-check is equal to the sum of the positive co-roots, like usual, and if I take the fiber instead over the trivial bundle, then I get Bun_T by definition, Bun_N by definition in the above formula. So this is, you can think of it as a twisted version of Bun_N, and then for each simple root, or each simple, I don't know, root or co-root, each node of the Dynkin diagram, I have a map from N to G_a, and if you think about how I normalise things here,

**[00:03:51–00:05:04]** p16 · §5.1 · `def:whittaker0` · 定义

this is going to give rise to a map from Bun^Ω_N for n to a Bun^Ω_{G_a} as we defined it before so this is this sort of say like R gamma of omega with a shift by one and now this maps to h1 of omega so let's say each simple root alpha i which we again identify by Serre duality with A1. Let me call this map psi i and then I'm going to define a map psi which is by definition the sum of the maps psi i over the the nodes of the Dynkin diagram. So then I use the same picture as before so this Bun_G mapping to Bun^Ω_N

**[00:05:04–00:06:20]** p16 · §5.1 · `def:whittaker0` · 定义

by a canonical projection and mapping to A1 by this character psi. This gives rise to this functor coeff_0 as in the PGL2 case. And then we have a variant from like before. So if I take D, a divisor on X with values in lambda check plus, these are the dominant co-weights of G, then I can define rho check of omega of minus D and so this is going to be a certain bundle for the torus and then I get this Bun_N

**[00:06:20–00:07:19]** p16 · §5.1 · `ex:pgl2-whittaker` · 例

omega of minus D, and this will have some character, psi D to A1, and a map to Bun_G, and then again, this whole picture, so this whole picture gives rise to a functor that I'm going to call coefficients of D. So let me just give some examples briefly so just to make contact with what we were saying before so in the case of PGL2 D is just a so it's a you're supposed to think of it as a divisor with values and dominant co-weights so let me emphasize what this means it's a maybe a formal sum like this where these are dominant co-weights and these are points on the curve so in this case my D is just a

**[00:07:19–00:08:43]** p16 · §5.1 · `ex:gm-whittaker` · 例

Z greater than or equal to zero value divisor and in other words it's just an effective divisor and we get the same coeff_D as before and as another example even more trivial is that if G is equal to GM then all of a sudden D is an arbitrary divisor and our resulting functor of D-th coefficient from these sheaves on bun-GM to vector spaces takes the fiber at the point O of D. So this is supposed to make contact with that first lecture about class field theory. So in some sense, when I was characterizing my automorphic sheaf for you, I told you what its values were at every O of D.

**[00:08:45–00:09:43]** p16 · §5.1 · 题外

and then we proved the existence. Questions about this before I go on? So this is supposed to be just like, here's the same thing we did before but now generalized to reductive groups. That hasn't happened yet. Yeah. In the long arc, I'm explaining that. Other questions? Okay, so the... Okay, so the...

**[00:09:46–00:11:08]** p16 · §5.1 · `thm:casselman-shalika` · 定理

OK, so now there's a formula, which is called the Casselman–Shalika formula, which is due to Frenkel, Gaitsgory, and Vilonen. And it says the following. OK, all of this is modulo cohomological shifts and signs that I can't get right. So if D is equal to a divisor, where, again, these are all dominant co-weights, and let me emphasize that I write the divisor in sort of reduced form in this formula. Then it gives a formula for the d-th coefficient of a sheaf F and then it says that this is computed as follows. So it says that it's equal to the zeroth coefficient of another sheaf

**[00:11:08–00:13:04]** p16 · §5.1 · `thm:casselman-shalika` · 定理

okay let me think if I have better notation maybe not so so what this means is the following so the sort of so in other words what you do is the following so you take these representations so I so for each one of these dominant cohates I can form an irreducible representation now given the point xi I can sort of form the following object. So this is some kind of object of this representation's tensor with just a sheaf on x, where the sheaf on x is just the skyscraper sheaf at the point. Then I can tensor these over all indices i, and that's going to give rise to an object of

**[00:13:04–00:13:53]** p16 · §5.1 · `thm:casselman-shalika` · 定理

you know uh uh rep g check I mean like it's an i-tuple of representations tensor she-fun x to the i or I can even uh send these to this Rep(G∨)_Ran um so I act by the corresponding Hecke functor and then I extracted zeroth Whittaker coefficient and then uh uh and and then I um I get coeff_D

**[00:13:58–00:14:35]** p16 · §5.1 · `thm:casselman-shalika` · 注

and let me say this really this really has some some content to it so what you should picture is like this isn't like In some sense, it's a kind of natural theorem to imagine, because, at least at this point in the discussion, because we have these two kinds of objects. We have these Whittaker coefficients, which are kind of indexed by points and by dominant co-weights. We also have these Hecke functors, which are indexed by the same sort of data. And so the question is, like, what's the relationship between the two of them? And that's what this is expressing. Let me just, I'm worried that looks too much like a D. It's really a zero.

**[00:14:36–00:15:50]** p16 · §5.1 · `thm:casselman-shalika` · 注

And yeah, maybe I should say this was the composition of the Hecke functors. Arbitrary sheaf, yeah. Yeah, no assumptions. Yeah, so somehow. What was that? I didn't technically say divisor. I never wrote that word divisor when we talked about it. Overrun space, yeah, exactly. We did some Hecke action like that, and it's just exactly that object. So yeah, that's what I'm trying to express here, is like, if you kind of draw this picture, I was trying to say like, this is sort of how I think about

**[00:15:50–00:17:10]** p16 · §5.1 · `thm:casselman-shalika` · 注

let me do it x1 and x2 this is the sort of thing I think of as like defining an object of this Rep(G∨)_Ran and I take this particular object and then I do that particular Hecke functor and then I extract the zeroth Fourier coefficient that's the same as the Fourier coefficient defined by this divisor that's the assertion right, Casselman–Shalika didn't work in geometric language yeah so this is this is something which is absolutely true in in the classical world and yeah let me just make a remark so just to make connections with what we were saying before so imagine that f-sigma is our normalized eigenschief so so just let me just imagine this for a second so

**[00:17:10–00:17:47]** p17 · §5.1 · `def:normalized` · 定义

So this coefficient, so normalized here means that I've fixed an isomorphism with this one-dimensional vector space. Then we know the following. So this H, if you check x, maybe it's tuple of representations and tuple of points. Let me maybe put it this way. I don't know.

**[00:17:47–00:18:51]** p17 · §5.1 · `def:normalized` · 定义

of F-sigma, so then this is supposed to be isomorphic to the, to F-sigma, and then by the Hecke property, this is tensoring with these representations, so, okay, tensor, but then tensor product over I, with a, I take my local system sigma, I take my representations, I twist the representation V lambda check by sigma, and then I take its fibre at the point XI, So this is what the Hecke property says. And so now, what the Casselman–Shalika formula then implies is that the coefficient for this D, so let me take D here, let's be in the same regime, this coeff_D of F sigma is equal to this coeff_0,

**[00:18:52–00:19:55]** p17 · §5.1 · `def:normalized` · 定义

of F-sigma tensor with this same tensor product. But of course, by the normalisation, this is just the same thing as this V lambda check i sigma i. And so this is the sort of formula we wrote on Wednesday. It was supposed to be... characterizing this automorphic sheaf for PGL2. And yeah, we extracted this sort of formula, I said, from the theory of modular forms. So I said, in the theory of modular forms, they tell you this is the formula for the Hecke eigenfunction that Langlands theory predicts. And that, well, at that moment, we hadn't talked about Hecke functions yet. And I just said, this is a formula. It's a formula you can understand. It's very concrete.

**[00:19:55–00:20:14]** p17 · §5.1 · `rem:q-expansion` · 注

for what the q-expansion of the modular form is. And, but there was no, there was no Hecke operators yet. And so if you actually want to, like, where does that formula come from? So it comes from basically the Casselman–Shalika formula in the simplest setting of modular forms for GL2. So already there, it has some...

**[00:20:14–00:20:43]** p17 · §5.1 · `rem:q-expansion` · 注

some content. Yeah, I'm just trying to make contact with Roman's comment. So this, in some sense, not only is the formula a categorification of something that's, you know, classical, I don't know, 1981 or something like this for general reductive groups, but that even just this whole discussion is completely parallel to the discussion that I sort of blackboxed about modular forms. It's completely imitating some story about where you get the Q series for the...

**[00:20:43–00:21:21]** p17 · §5.1 · `rem:q-expansion` · 注

automorphic form from, right, which, yeah, Andre made a comment earlier also that That for GLN, this sort of formula is due to Shalika and Piotetsky-Shapiro, and that's absolutely true. In fact, the discussion goes through for any reductive group, but the point of GLN is that they could show that you can recover automorphic forms from their Fourier expansions, which isn't true for automorphic forms for SP4. Okay, so...

**[00:21:22–00:23:11]** p17 · §5.1 · `eq:5.1` · 构造

also by Piatetski-Shapiro so the so yeah so okay so now now how do we glue so I'm going to give a construction so okay so let me give this sort of a name so I have some kind of fundamental pairing which is I take this Rep(G∨)_Ran I tensor with these sheaves on Bun_G, I do the Hecke action, and then I map to vector spaces using this coeff_0. And so what Casselman–Shalika is saying is that this fundamental pairing, in some sense, it exactly has the knowledge, well, this fundamental pairing has the knowledge of all Fourier coefficients in it, or all Whittaker coefficients in it.

**[00:23:12–00:23:50]** p17 · §5.1 · `eq:5.1` · 构造

I'm using those two terms synonymously. And in some sense, exactly this information. At least if you think at kind of a pointwise level, it's sort of exactly this information. Sort of at a pointwise level, it has exactly this information. But categorically, this is a better assertion. So yeah. So I'll say more about this in just a moment.

**[00:23:50–00:24:45]** p17 · §5.1 · `eq:5.1` · 构造

I'm going to say that it broke this problem of gluing. OK, so there's a sort of a couple of general constructions, I want to say. OK, so first, there's a functor from this Rep(G∨)_Ran to vector spaces, which I'm going to call gamma. And it's just like gamma is equal to hom out of the trivial object.

**[00:24:45–00:25:12]** p17 · §5.1 · `eq:5.1` · 构造

So I haven't completely emphasized this, but maybe, okay, I was saying, like, pictures kind of like this with representations and points are kind of what objects, maybe sheaves, are what objects of Rep(G∨)_Ran are. And let me make an assertion that you get the same picture if you stick the trivial representation at another point. That's the idea that the trivial representation acts by the identity. It gives you the identity Hecke-Funkter, so this was absorbed into the kind of relations. And so this...

**[00:25:12–00:26:02]** p17 · §5.1 · `eq:5.1` · 构造

this unit object it's sort of like the trivial representation sitting at some point or any point or maybe no points and it's a little bit of a of a funny thing but but this this is triv so this is like the the unit object in our symmetric monoidal structure and then there's some general construction which goes under the name of like categorical duality and it's confusing the first time you see it which says that if you're given some C

**[00:26:03–00:27:08]** p17 · §5.1 · `eq:5.1` · 构造

a category, then, and you're given a pairing between this Rep(G∨)_Ran with C into vector spaces, or actually any category D, that this is the same thing, so let me call this pairing B, for sort of bilinear pairing, that this is equivalent to a functor from C into Rep(G∨)_Ran. And so if you like squint and think think about vector spaces and like duality and vector spaces you might think I'm missing a dual here and there's an implicit claim that this thing is self-dual but so here's going to be the the dictionary so if I want to take my functor f and okay so

**[00:27:12–00:27:34]** p17 · §5.1 · `eq:5.1` · 构造

OK, so here's what I'll do. So I'm trying to tell you what my functor f is. And the functor f associated with this b. And I can't exactly, I can write a formula that characterizes what this object is. And I'll do that by taking the inner product against any object. Maybe I called it convolution yesterday with the star.

**[00:27:35–00:28:03]** p17 · §5.1 · `eq:5.1` · 构造

with inner product against them, G is, and so this is going to be this pairing applied to F box times G, no, G box times F, and this formula is true for every F in C and for every G in a Rep(G∨)_Ran, and this is, so to say, like on the left board. It's, I'm out of the unit object.

**[00:28:05–00:28:53]** p17 · §5.1 · `eq:5.1` · 构造

And the assertion here, which again, it's not a deep assertion by any means, states that, at least once you have the categorical machinery set up, but it's not the kind of categorical machinery that you learn from Saunders-McLean's book or something. but the assertion is that once you have a pairing like this there's an exact there's a unique functor f characterized by this formula and moreover if you have this functor f then you get a bilinear pairing well according to this formula but that's a that's a bijection or it's an equivalence of categories if you like so

**[00:28:57–00:29:20]** p17 · §5.1 · `eq:5.1` · 构造

Yeah, that's exactly right. So what I'm really implicitly saying is that this category, Rep(G∨)_Ran, is self-dual. And what does it mean to show a vector space is self-dual? You have to construct an inner product. And this is what my inner product is, is you take two objects of this Rep(G∨)_Ran, you tensor them, and then you take com from the unit. So this shouldn't be such a huge shock, because if you think about, well, OK.

**[00:29:20–00:29:58]** p17 · §5.1 · `eq:5.1` · 构造

This kind of thing works for RepG, for instance. If you want to know a representation, it's enough to know how to tensor it against any other representation and then take invariance. You can figure out what your representation is based off of that arbitrary group. Other questions? Okay, so what we'll do is we'll reinterpret our pairing. Now, as a functor...

**[00:30:03–00:31:41]** p17 · §5.1 · `thm:coeff-ff` · 定理

from the sheaves on Bun_G to this Rep(G∨)_Ran using this formal procedure. And let me call this coefficient ultimate or something. So this is the sort of best version of q-expansion for reductive groups. And so now the, okay, so first let me just state a theorem, which is like, the, yeah, how should I say this? So this theorem, okay, you can find it in some mix of papers by like Dario Beraldo, but then it's sort of following ideas from this Frenkel-Gaitsgory-Volonin states that this functor of ultimate Whittaker coefficients, that this is fully faithful on the cuspidal category.

**[00:31:48–00:32:25]** p17 · §5.1 · `thm:coeff-ff` · 注

in the case of GLN. And let me just say, somehow for PGL2 at least, you actually can just imitate the proof of Fourier inversion. You need a little bit more ingredients than I've said so far, but you can do this. And in the case of GLN, then you imitate the work that came up before by Piatetski-Shapiro.

**[00:32:25–00:33:32]** p17 · §5.1 · `thm:coeff-ff` · 注

and Shalika. And so in this sense, this is me giving an answer by way of theorem to Roman's question. So in what sense does this Rep(G∨)_Ran solve the problem of gluing? So what it does is it gives us this sort of home. It's not as elementary an object as sheaves on a configuration space of points by any means, but it does solve the job of of gluing together all the Whittaker coefficients, kind of giving nothing more, nothing less, and at least at the sort of point-wise level. And it has the property that it doesn't break up as a product over infinitely many factors anymore. So in particular, the functor can be fully faithful. And so this kind of answers this question from earlier in the week of like, how do you,

**[00:33:32–00:34:10]** p17 · §5.1 · `thm:coeff-ff` · 注

How do you, in the geometric setting, get this sort of assertion, totally naive in the world of modular forms, that you can recover a, let's say, cuspidal modular form from its q-expansion? And the answer that scientists come up with, and, okay, there's different versions of this answer at different times, but they kind of all eventually lead to this road. Yeah. I would say it's this one on this board.

**[00:34:19–00:34:50]** p17 · §5.1 · `thm:coeff-ff` · 注

Yeah. I'm just being a little bit cautious, I should say. But yeah, we'll get there for other groups. But yeah, I mean, maybe a more precise assertion, but no one's really worked this out. But it should be that if you do this for the group SL2, let's say, suppose G is PGL2, G-check is SL2, then this Rep(G∨)_Ran has some sort of stratification where all of its subquotients are exactly sheaves on these symmetric powers of the curve.

**[00:34:50–00:35:31]** p17 · §5.1 · 题外

so that's it I'm sure that's a correct statement no one's really like done the work to sort of formally prove that but so so that would be my that would be the for me the that's the picture I have about how it how it glues together all of these these data that means ultimate yeah it's like okay so now I want to start talking about this categorical geometric Langlands equivalence


## §5.2 范畴化的几何 Langlands 等价

**[00:35:31–00:36:42]** p17 · §5.2 · `sec:5.2` · 引子

with these sort of preliminaries out of the way okay so so there's a new okay so I'm gonna now switch to the de Rham setting just to make my life easier okay so so we're kind of okay in the okay you can say other things in in other other settings but they take extra words and so I'm just going to to work in the setting of d-modules for definiteness. And so now there's going to be a new player, which is the space loxis-gcheck, also called loxis-gcheck with a de Rham sometimes to emphasize this. And so if gcheck is equal to gln, then this is the moduli space of rank n vector bundles on x

**[00:36:43–00:38:09]** p17 · §5.2 · `sec:5.2` · 构造

with a connection and okay all my connections are flat but especially all connections on curves are flat and so okay so let me just make a remark so so in other words this is some like one of the really nice things about the de Rham setting is that you have this really lovely moduli space so it maps down to so there's sort of a forgetful map which is going to play no role down to bun G-check and modulo space of G-check bundles. And the fibers are just sort of affine. They're either empty or they're affine spaces. They're kind of all the connections on a given bundle. So there exists a canonical functor, which is called localisation from this G-check run to

**[00:38:09–00:39:22]** p17 · §5.2 · `ex:ev-loc` · 练习

quasi-coh on this, LS_{G∨}, g-check, duram. And so let me just tell you how this works. So first, suppose I take a representation v in rep g-check, and I take a point in my curve. So this is going to give rise to this object inside of Rep(G∨)_Ran. Now, this point x, And my curve also gives rise to a map from local systems for a G-check de Rham to a, so this is sort of of x, so to say, to local systems on the, maybe the formal neighbourhood of this point, but of course this formal neighbourhood of the point is contractible, and so this is just, like all bundles are trivial but non-canonically, so this is a copy of the classifying stack.

**[00:39:22–00:39:59]** p17 · §5.2 · `ex:ev-loc` · 练习

Now I can interpret my representation as a quasi-coherent sheaf on this classifying stack. And I pull back to get a vector bundle. It's kind of called a valuation vector bundle sometimes for this V. So this is a vector bundle on locSys. I should drop it. And this is the image of this loc.

**[00:39:59–00:40:40]** p17 · §5.2 · `ex:ev-loc` · 练习

V tensor delta x. And the general construction is similar, but it's the same idea. So you should just think what this Rep(G∨)_Ran actually was. It was some kind of colimit of some stuff. And then you stare at the terms in the colimit, and you just run a version of this construction, remembering it to be symmetric monoidal. So to say, it's uniquely characterised by the formula I just wrote and a little bit of common sense.

**[00:40:47–00:42:13]** p17 · §5.2 · `thm:loc-adjoint` · 定理

and then there's a theorem that I don't don't totally know how to how to attribute it's definitely due to Gaitsgory and maybe it's due to other people too like like Nick Rozenblyum and but exactly like which papers it occurs in it's a little bit complicated to track but but the assertion is the following so this this functor lobe has a fully faithful right adjoint. So this is another sense in which this Rep(G∨)_Ran is a good object. So in other words, so this right adjoint, okay, well, in other words, we get a fully faithful embedding of quasi-coherent sheaves on the space of local systems into this category Rep(G∨)_Ran.

**[00:42:13–00:43:29]** p17 · §5.2 · 题外

So now there's a theorem so yeah so like what am I trying to say so so um uh well you're okay you should have the following picture for these things so this Rep(G∨)_Ran it's something of kind of purely local nature like it I drew these pictures, and when I draw these pictures, I don't need to draw a genus-2 surface or something to emphasise what's happening. In other words, you can construct this Rep(G∨)_Ran sort of purely for any curve. It wasn't really important that it was a projective curve. Maybe take that with a slight grain of salt, but basically it doesn't really matter that it's a projective curve. And so it's something of, you should think of purely local nature. And so this is...

**[00:43:29–00:43:55]** p17 · §5.2 · 题外

kind of like the possible home for Fourier expansions of these automorphic sheaves. Now, in the Langlands philosophy, like, again, thinking about the case of modular forms, what's supposed to happen is that the q-expansions of modular forms are not supposed to be just like arbitrary q-expansions. They're supposed to have important arithmetic meaning. So if you have, for example, an eigenform, they're supposed to...

**[00:43:55–00:44:24]** p17 · §5.2 · 题外

connect to these kind of Galois representations, like the Fourier expansions should come from some kind of Galois representations. And maybe in general, if you have something that's not an eigenform, its q-expansion is still constrained by the q-expansions of eigenforms. And so this is kind of, you should think of these as kind of the possible q-series that are of this kind of, you know, global arithmetic flavour.

**[00:44:31–00:45:05]** p17 · §5.2 · 题外

on a surface. Well, there's, yeah, there's no connection between G and G check. Oh, this kind of statement? Okay, I would think it absolutely works in higher dimensions. Yeah, there's nothing, yeah, I would want to be a little bit careful because there are certain things that behave more nicely for curves than for other things, but morally this is a correct statement in higher dimensions as well.

**[00:45:06–00:45:37]** p17 · §5.2 · 题外

like I know very well these sorts of statements also in topology where they're kind of easier to prove and there yeah absolutely the dimension of the manifold doesn't enter in at all so yeah it's not something about geometry of curves and if it happens to be curves it's for weird reasons but yeah I think it should be true yes let me just go ahead and say it is true in higher dimensions okay so so then there's a theorem which is due to

**[00:45:39–00:46:41]** p18 · §5.2 · `cor:coeff-factors` · 推论

Drinfeld and Gaitsgory and it says the following so so you can think of it as as follows so well okay let me first write the corollary so the corollary is that if I take this this functor then this factors according to the following commutative diagram so we had these well sheaves which are now D modules on Bun_G. I had this mapping via this q-expansion principle to this Rep(G∨)_Ran. Inside of here is this quasi-coh of LS_{G∨} g-check and what they say is that the functor factors like this and we call this

**[00:46:41–00:47:45]** p18 · §5.2 · `thm:action-factors` · 定理

this functor, the coarse version of the Langlands functor. So I'll comment more on this in just a second. But the actual theorem of Drinfeld-Gaitsgory that implies this says that the action of Rep(G∨)_Ran on D of Bun_G factors over this localisation functor. In other words, what that means is there's this sort of quotient functor of symmetric monoidal, and the statement is that there exists a unique action of this quasi-co of LS_{G∨} G-check on D modules on Bun_G, inducing the Hecke action. And so a formal corollary of that statement is that you get that, so to say, the Q expansions, the Fourier expansions of automorphic sheaves automatically satisfy this sort of global

**[00:47:45–00:49:24]** p18 · §5.2 · `thm:categorical-1` · 注

restriction. Like, you're saying that's a good name? If I write it like this? Yeah, I agree. Yeah. Wasn't thinking at that level of sophistication. Yeah, so the... So now the... The idea of categorical geometric Langlands is that LG course is almost an equivalence. So there is this sort of obstruction, Lin explained, which is that if G is non-abelian, just put this for...

**[00:49:25–00:50:16]** p18 · §5.2 · `thm:categorical-1` · 注

to be careful. Then if I take the constant sheaf, E on Bun_G, so this is the constant sheaf, then this LG course of E is equal to zero, even though this object is not equal to zero. So this is like, this is something just extremely elementary. So like in the theory of modular forms, I'm saying if you take like this, this, this functor we're taking it remembers exactly the the again the sort of the Fourier coefficients of our modular form but only a1 a2 a3 a4 and it forgets a0 and so in the case of the constant function 1 which is a modular form perfectly good good one it's

**[00:50:16–00:51:39]** p18 · §5.2 · `thm:categorical-1` · 注

That part of the q-expansion is zero. This positive part of the q-expansion is zero. And so this is the analog of that in geometry is that if you take this constant sheaf and for kind of trivial reasons all its Fourier coefficients are zero and so in particular this object is zero. Okay, but so let me say the theorem kind of maybe a little bit version one is going to say the following so it's getting at what Roman was saying so if you take this functor lg course then this induces an equivalence between the category of D modules on Bun_G that are cuspidal and the category of quasi-coherent sheaves on the space of g-check local systems that are irreducible.

**[00:51:43–00:52:16]** p18 · §5.2 · `cor:coeff-ff-cusp` · 推论

So it'll happen that whenever you apply this coarse Langlands functor to something cuspidal, you'll get something which is extended from the irreducible locus. So star extended. I mean, it's quasi-coherent. And so in particular, let me just say, a corollary is that this, you know, if you want to say it this way, then this functor of Whittaker coefficients is fully faithful.

**[00:52:17–00:53:33]** p18 · §5.2 · `thm:categorical-1` · 定理

on the cuspidal category. And let me emphasize that this is in the setting of d-modules. So we know many things at this point, and this sort of assertion, actually we only really know for d-modules. We know variance in other shape theories, but they kind of take extra hypotheses, I'd say. And yeah, this is, of course, for general reductive groups. This is a, like, maybe number theorists will say that this is like too naive to possibly work but it's it's true and and it's a reflection of a general principle which is that kind of like sometimes things that that are false for subtle reasons in number theory turn out to be to be true in the setting of of geometry and then it takes kind of like but it's that the then you have to do work to pass from the geometric statements to the arithmetic statements

**[00:53:33–00:54:22]** p18 · §5.2 · 题外

even for function fields. What was that? Yeah, yeah, exactly, right. That's only over Q, but here I mean over function. Well, first of all, they do correspond to something. It's just like they correspond to represent, you mean if the eigenvalue is not a quarter? Is that what you have in mind? Yeah, but they're really supposed to be representations of this Langlands group that hasn't really been defined. Well...

**[00:54:22–00:55:08]** p18 · §5.2 · 题外

It's not even defined. It's not defined in terms of mass forms. So let's discuss afterwards. I mean, yeah, it's sort of just, yeah. Yeah. I mean, yeah, the thing with the Langlands group is, like, if you define it in terms of mass forms, then there's no content to the thing. So that's kind of a bad, it's like the best picture people have, but maybe it's... Anyway, okay, different discussion, but yeah, just imagine you're working over function fields. The sort of statement is still false. Like, you can have cuspidal automorphic forms whose Langlands parameters are reducible.


## §4.3 几何 Langlands 对应（本讲中以回顾形式出现）

**[00:55:08–00:55:40]** p16 · §4.3 · `thm:gl-general` · 注

So that's just sort of a fact of life. Okay, and so to go further, so then there's a correction to the geometric Langlands correspondence, which is due to, or geometric Langlands conjecture, which is due to Arinkin and Gaitsgory. Oh, and maybe let me just make one comment, which is that kind of like...

**[00:55:42–00:56:37]** p16 · §4.3 · `thm:gl-general` · 注

Well, in the development of the theory, this is the sort of very, very last assertion that gets proved. So you can kind of think of this as like the hardest assertion in the business. And in general, I think of them somehow, I mean... There's many things that go into the proof of geometric Langlands but one of the the things you can think of as like a big big theme or a big obstacle that you keep running into is exactly the fact that like you're trying to do some kind of Fourier theory for general reductive groups and there's not really so much of a Roadmap for how that's supposed to happen and there's not so many Yeah, okay, so There's a correction to this geometric Langlands due to Arinkin and Gaitsgory and so it works as follows. So, okay, unfortunately it takes


## §5.2 范畴化的几何 Langlands 等价

**[00:56:37–00:57:39]** p18 · §5.2 · `rem:cohnilp` · 注

take some uh okay it's a very beautiful story but it also takes some kind of technical homological algebra so um uh okay so how should I say so so if you okay if you're in the setting of of um rings like a modules just like a billion category of a modules over some reasonable sort of ring no any ring then every every module is the union of its finitely generated sub-modules but you have to be more careful in the setting of algebraic geometry so if you have some kind of reasonable space Y like spec A or something then the derived category of quasi-coherent sheaths if you want to build it formally from small objects what you're supposed to do is you're supposed to take perfect complexes so these are complexes that are locally bounded

**[00:57:39–00:58:53]** p18 · §5.2 · `rem:cohnilp` · 注

complexes of a vector of like projective modules, finite rank projective modules. So you take these these perfect complexes and these are sort of the right small objects for this category. So the assertion is that this is what's called the end category of these perfect complexes which means you start with this sort of category of small objects and then you formally adjoin infinite direct sums by some procedure or infinite or direct limits in general and and then it turns out that you recover all quasi-coherent chiefs in this way and this is a sort of subtle point which is due to Thomason–Trobaugh I mean I'm not exactly saying all the hypotheses here will be satisfied for us in examples but let me just say it like this now

**[00:58:53–00:59:50]** p18 · §5.2 · `rem:cohnilp` · 定义

there's another category you can work with and this is so there's another okay I already started writing it so there's another sort of small category you can work with which is you take the coherent complexes so these are locally bounded complexes of finitely generated modules and so perfect complexes are contained inside of coherent complexes but they're they're not generally equal so this is a strict inequality if or strict inclusion if y has singularities so that's this

**[01:00:00–01:00:35]** p18 · §5.2 · `rem:cohnilp` · 注

How is it a limit of vector bundles? It's not exactly a limit. So you take a free resolution and, yeah, right. But also, yes, it's not just sub-objects, but also, yeah, when I allow direct limits, I'm also allowed to kind of like quotient along the way. So, yeah. But you're correct. So, yeah, so if you work in the abelian category, when you take end of vector bundles, you get flat modules.

**[01:00:35–01:01:48]** p18 · §5.2 · `rem:cohnilp` · 注

Yeah, but when you do this with complexes, then, yeah. Why are they locally bounded complexes? Because, okay, they're bounded, yeah. Yeah, I don't know. It's a fair question. You're complaining I'm writing this definition kind of very correctly for a large class of things and I'm writing this definition kind of only correctly for a small class of things is the kind of objection and why not just be consistent and okay it's a technical point so I'm trying to imitate what's written above so I want to say on every spec A it's just a bounded complex of finitely generated modules so

**[01:01:48–01:02:36]** p18 · §5.2 · `rem:cohnilp` · 注

okay so yeah so there's the slight slight difference here so let me say these are the objects with finite tor amplitude so So, like, if you remember your commutative algebra super well, and, like, Serre's theorem, and, I don't know, it's going to say that if you have a regular local ring, then every finitely generated module has finite tor amplitude, but also conversely, if every finitely generated module has finite tor amplitude, then your ring is regular, under Noetherian hypotheses. So this difference between these two things is a measurement of...

**[01:02:36–01:04:12]** p18 · §5.2 · `rem:cohnilp` · 定义

of Serre's theorem. So now, in the case when y is equal to the space of local systems, what Arinkin and Gaitsgory did is they defined a certain subcategory, which they call Coh_Nilp. All of this looks as g-check. And they do this as follows. So Coh_Nilp is the subcategory of Co obtained by taking a perfect complex P inside of a Levy subgroup. So you take a perfect complex for a Levy, and then you take a parabolic inducing that Levy. So like always, this will be Q.

**[01:04:12–01:04:56]** p18 · §5.2 · `rem:cohnilp` · 定义

and this will be p and then you you're going to take q upper star of this perfect complex and then p lower star and there's a claim which is that this is always a coherent object and let me just say this because this map it's essentially flat and this map is proper so so you might have lost that boundedness when you did a pullback but I'm saying that doesn't really happen in this example and then when you do a proper push forward if you pay attention to again these sorts of homological algebra subtleties

**[01:04:56–01:05:25]** p18 · §5.2 · `rem:cohnilp` · 注

So if you just take O on some variety and you push it forward along a proper map, you typically will get something which is coherent but doesn't have finite tor amplitude. For example, a skyscraper sheaf at a singular point has this flavour. So you push this complex forward, it's not perfect anymore, it's coherent, and that's what I do. So in other words, I do this and I form complexes of these.

**[01:05:25–01:06:00]** p18 · §5.2 · `rem:cohnilp` · 定义

let me not emphasis but I I do this for all for all parabolics including a g-check so I so what that means is I take perfect complexes on on this local systems and then I take a few more complexes too namely those sort of obtained by parabolic induction from sorry I take a few more coherent complexes those obtained by sort of parabolic induction from levies

**[01:06:12–01:06:50]** p18 · §5.2 · 题外

Okay, questions about that? Yeah. What are the assumptions? It's a very subtle question. So, okay, it's true for any quasi-compact, quasi-separated stack. It's true, or not stack, quasi-compact, quasi-separated scheme. It's also true for what are called, like, perfect algebraic stacks. So, for example, like, if you have, like, some X mod G, and X has, like, a G-invariant ample line bundle, then you're okay.

**[01:06:50–01:07:29]** p18 · §5.2 · 题外

This is another favorite example. It's true for locus. Not exactly, I don't know. If you asked me to prove it, I would give a different proof than general things, but it's also true there. Do you have a comment here? No, yeah. M-check. So here, this is a parabolic of G-check, and M-check is the Levy subgroup, Levy quotient.

**[01:07:29–01:09:28]** p18 · §5.2 · `thm:LG` · 定理

So this is a levy and this is parabolic. So now there's a kind of small theorem which says the following. So if you take this category of D modules on Bun_G, so we had this coarse functor to quasi-coherent sheaves and this locus G check and the statement is that there exists a unique lift oh and yeah sorry I should I should add one more um phrase here yeah okay forget I said anything we'll come back to it in a second no you know what I can do it on this board okay and then this this uh exists unique is subject to some small conditions

**[01:09:31–01:10:30]** p18 · §5.2 · `thm:LG` · 定理

that are a little bit technical to state, but let's just, but they're technical for category theory reasons, not for any major reasons. So, yeah, so what I want you to be picturing is the following. So the statement is, first of all, that there exists a unique way to recover this Langlands functor from the functor, from the sort of q-expansion thing. And it's kind of, well, okay, let me just say the technical words. So just to give a feeling. So LG is supposed to send compact objects

**[01:10:30–01:11:08]** p18 · §5.2 · `thm:LG` · 定理

So to say small objects, something like coherent sheaves or perfect complexes to objects bounded from below in the t-structure, or just bounded in the t-structure on the right-hand side. So in other words, I just want to say that it's supposed to send small objects here to objects that only kind of have finitely many cohomology groups. So not a very, very mild assumption. But then there's this kind of

**[01:11:08–01:11:53]** p18 · §5.2 · `thm:LG` · 注

Miracle, it's repeated many times. For me, the origin of it is like Roman's work on the equivalence for the Affenhecke category. But there's this sort of amazing principle, which is like, you might think that like... like this sort of thing of taking Whittaker coefficients it just it loses information it kills the constant chief but then there's this this miracle which is that just by doing kind of like categorical games that are about paying close attention to the difference to these sort of like homological algebra subtleties and then really just like category theory magic okay well I'm going to say it in a second that this function is an equivalence you get something which no longer kills the constant chief it no longer loses information

**[01:11:55–01:12:46]** p18 · §5.2 · `thm:LG` · 构造

and yeah okay so what what is this picture again it was sort of complicated I wrote on the board here that there's some functor from this IndCoh_Nilp to this Quasi-Coh and let me just say formally what it is so these objects are formally direct limits of coherent complexes but but what what this is is like or of certain coherent complexes and what this is is you just sort of form the co-limit in quasi-co so if you think of this as a formal diagram of coherent sheaves I can just take its co-limit and I get some quasi-coherent sheaves the funny thing that again is about these subtleties in homological algebra is that you might get zero even if you start with something which is non-zero as an object in this category and if people are super interested I can give examples after the talk

**[01:12:50–01:14:02]** p18 · §5.2 · `thm:categorical-ultimate` · 定理

but it's it might sound exotic but it's like actually just like a another way of saying very familiar phenomena from homological algebra yeah so actually maybe let me just take this board I'll just say the theorem in version 2 says that once you do this correction that this induces an equivalence between all D modules on Bun_G and and oops and this category of ind-coherent sheaves with this correction or this corrected version of quasi-coherent sheaves on this space of local systems and yeah and that's that's pretty much the theorem and let me just maybe add a few remarks so I'm not going to fill 13 minutes but so the proof uses

**[01:14:02–01:15:21]** p18 · §5.2 · `rem:proof` · 注

many ingredients. So it uses some particularities of the de Rham setting. So for example, we kind of abuse Kac–Moody localisation a little bit to prove some geometric statements about d-modules on Bun_G. sometimes people think that we're using Kac–Moody localisation to construct eigensheaves because that's what Beilinson and Drinfeld did and that's not an incorrect assertion exactly but it's not really a correct assertion either that construction like we like absolutely use everything that goes into their theory and

**[01:15:21–01:16:30]** p18 · §5.2 · `rem:proof` · 注

many points we're generalising things that they set up but for us the emphasis actually isn't on constructing eigensheaves by Kac-Moody localisation. Yeah and maybe let me emphasise just this is a critical level. So sort of I would say a little bit more seriously we use like funny properties like that the space of local systems in the de Rham setting, has very few global functions. So essentially the only global functions on the... Okay, if you consider Betti local systems on a surface, that's basically representation variety, it's essentially affine. So there's many functions on there, like you can take a loop and then you can take, I don't know, the trace of the monodromy around that loop, but that doesn't work for vector bundles with connection if you want, you know, let me emphasise, algebraic functions.

**[01:16:32–01:17:50]** p18 · §5.2 · `rem:proof` · 注

and so this kind of thing it's like like there are various tricks that we use at different points and and this trick kind of plays a central role in the in the development and it's something a little very idiosyncratic we still get get sort of Betty versions and and maybe ellatic over characteristic zero base let me put that in parentheses because No one really cares about analytic sheaves and characteristic zero. So to say, like, by Riemann-Hilbert, in some sense. Why is it important that there are no global functions? So there's kind of like a... Why are there no global functions?

**[01:17:52–01:18:55]** p18 · §5.2 · `rem:proof` · 注

essentially none so like if the genus is sufficiently large and the group is semi the dual group is simply connected then then there are no global functions no cohomology besides besides scalars scalar multiples of the identity and you can sort of say it as follows so like let me answer it yeah later basically at some point you have to compare two things and it happens that in this setup both things are like one-dimensional vector spaces and in fact they have algebra structures so any map you wrote down was an isomorphism just like very very trivial thing but but they're hugely infinite dimensional objects if you were thinking in the betty context for example or the ellatic context that's essentially what happens and one of the sides of those things will be global functions on local systems so

**[01:18:55–01:20:28]** p18 · §5.2 · `rem:concrete` · 注

so it's just it gives you lots of rigidity um uh so the um uh okay so so that's um uh what happens um and then I yeah actually I wanted to make um uh another remark too which is that um uh another funny remark which is that um the uh the concrete theorems I explained yesterday really use all this categorical machinery so I mean maybe it like I could imagine some simplifications in some parts of the development but basically like you really kind of need these these you really sort of need to work at the level of these big categories in order to prove those theorems just at the level of objects so I really

**[01:20:28–01:21:07]** p18 · §5.2 · `rem:concrete` · 注

I have no idea at all how to prove those theorems without going through an assertion exactly like this. Sure. So the concrete things I said yesterday is that if you have an irreducible local system and a curve over a characteristic zero field, then there exists a unique F sigma, which is a sheaf on Bun_G, which is an eigensheaf for sigma.

**[01:21:08–01:22:02]** p18 · §5.2 · `rem:concrete` · 注

with the extra sort of normalisation of you fix this isomorphism between its Whittaker coefficients and this field. And then the statement, okay, first of all, it exists, but then the statements were that this F sigma is perverse, its characteristic cycle is equal to the cycle of the global nilpotent cone and this F-sigma is actually semi-simple and it breaks up in this kind of form so this is this you would say endoscopic phenomenon so this F-sigma is the automorphism group of this F-sigma and all these guys are

**[01:22:02–01:22:34]** p18 · §5.2 · `rem:concrete` · 注

or simple perverse sheaves. And so these are statements, there's no, so I would say a lot of times, you know, like, okay, like, when I was first learning geometric representation theory, everything I learned was about studying certain particular perverse sheaves, and then my advisor told me that I shouldn't just study certain perverse sheaves, but I should also kind of study, like,

**[01:22:34–01:23:11]** p18 · §5.2 · `rem:concrete` · 注

categorical phenomena, like equivalences of categories in geometric representation theory. And that's been sort of a big, big trend since then. And oftentimes what happens is you kind of understand the perverse things first, and then you kind of pass to kind of what look like more complicated statements about categories. I'm trying to just say that this at least you know in current understanding the here the the thing goes the opposite direction so you kind of first have to understand the statement about big categories which has like lots of extra structure that you can that you can use and at the end of the day by using you know

**[01:23:11–01:23:38]** p18 · §5.2 · `rem:concrete` · 注

tricks, and yeah, clearly a big gap between this kind of statement and like this kind of statement, but you can still, or this kind of statement, but you can still get these kinds of assertions using, you know, using all the stuff that we kind of, the many tricks that have been developed over the years. So, that answer your question? Yeah, and I wrote down a formula for what the generic rank of this.

**[01:23:38–01:23:50]** p18 · §5.2 · `rem:concrete` · 注

perverse G-phys also. I mean, it's embedded in this formula, but it's quite explicit. So yeah, that's what I've got. So, yeah.

**[01:23:50–01:24:02]** p18 · §5.2 · 题外

Thanks so much, everyone. And by the way, maybe we can also take the moment to thank the organisers for a wonderful two-week conference.
