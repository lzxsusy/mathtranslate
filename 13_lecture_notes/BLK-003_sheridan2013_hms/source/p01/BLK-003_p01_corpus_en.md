# Nick Sheridan, IAS 2013, Lectures on Homological Mirror Symmetry · 第 1 讲（1/11）— 英文转写

全讲时长 00:57:42（3462 s）；本文件覆盖 00:00:15–00:57:39。
英文为 faster-whisper large-v3 转写 + `BLK-003_p01_fixes.tsv` 纠错后的结果，
口语未做书面化改写。本课程为黑板讲座，无讲义页，故源码 `page`/`anchor` 留空，
`section` 指向 `notes_map.md` 的课程大纲；逐块元数据见 `alignment.jsonl`。


## §1 开场：B 模型、A 模型与 Gromov–Witten 不变量

**[00:00:15–00:01:45]** §1 开场：B 模型、A 模型与 Gromov–Witten 不变量 · 引子

All right, so thanks very much for the invitation. It's going to be really fun. So I'm going to put, so I do notes on my computer so I can easily put them online so you can go look at them on that website if you want. Okay, so in this first talk, so since the plan is to have a few lectures and really like, You know, actually cover quite a bit of material about homological mirror symmetry. This first talk is going to be quite vague. I'm going to try and explain what homological mirror symmetry is about and give a summary of what kind of stuff we'll talk about. But it will be much more vague and less technical than the subsequent talks. Sorry if that feels like a waste of time. Okay, so we're going to be studying...

**[00:01:45–00:02:44]** §1 开场：B 模型、A 模型与 Gromov–Witten 不变量 · 引子

invariance of complex manifolds. So, okay, to a first approximation, M is going to be a smooth manifold. J is going to be an integrable complex structure. It's just an endomorphism of square minus one of the tangent bundle, which is integrable in the sense you know. And, of course...

**[00:02:44–00:04:23]** §1 开场：B 模型、A 模型与 Gromov–Witten 不变量 · 引子

later on they won't have to be smooth manifolds of course we can have other algebra geometric objects not even necessarily schemes there'll be other kinds of things coming up all right some running terminology invariants of a complex manifold we'll be studying various different kinds of invariants of these and these are called the B model So this terminology goes back to a paper by Witten, I think, but certainly won't be talking about that. So one example is the closed string B model, something like a Hodge structure or periods of holomorphic differential forms. Okay, so there are some...

**[00:04:24–00:05:11]** §1 开场：B 模型、A 模型与 Gromov–Witten 不变量 · 引子

invariance of a complex manifold, and those are the ones we'll mostly be studying in mirror symmetry. Then there's also what we're going to call the open string B model. This will be a category of coherent sheaves on M. So a coherent sheaf, safe for the, you know, if you're not...

**[00:05:12–00:06:28]** §1 开场：B 模型、A 模型与 Gromov–Witten 不变量 · 引子

super happy with algebraic geometry to start off by thinking of complex submanifold equipped with a holomorphic vector bundle so this we will see later on in symplectic geometry in what sense that basically the the in string theory the closed string B model looks at deals with things that kind of Riemann surfaces with some kind of cylindrical ends, and you think of these ends as the strings, so they're kind of closed strings. And the open string B model looks at surfaces which have some kind of boundary conditions, and, well, maybe I should more accurately should draw it like this, and then your strings are kind of like going between the boundary conditions like that.

**[00:06:28–00:07:25]** §1 开场：B 模型、A 模型与 Gromov–Witten 不变量 · 引子

So, I mean, you know, I've got no idea what this actually means, but that's, you know, we'll see when we do symplectic geometry, the invariants will actually at least look like this. Yeah. Okay. Alright, so these are the kinds of invariants of complex manifolds and complex geometry that we'll be looking at. Sorry, let me give myself a bit of room here. Get rid of that. Okay. So, a symplectic manifold, we have a...

**[00:07:25–00:08:20]** §1 开场：B 模型、A 模型与 Gromov–Witten 不变量 · 引子

Again, a smooth manifold, and rather than a complex structure, it's equipped with a symplectic form, which is a two-form on the manifold, which is required to be non-degenerate, meaning its top wedge power is a volume form, i.e. doesn't vanish anywhere, and closed.

**[00:08:20–00:09:07]** §1 开场：B 模型、A 模型与 Gromov–Witten 不变量 · 引子

So you can think about this closed condition as being kind of like the integrability condition for the complex structure. Invariants of symplectic manifolds we call the A-model. Again, as far as mathematicians are concerned, historical reasons, because this is what Witten called them in a paper a while ago. So examples of the A-model.

**[00:09:23–00:10:30]** §1 开场：B 模型、A 模型与 Gromov–Witten 不变量 · 引子

are the Gromov-Witten invariants, okay, so maybe Gromov-Witten invariants are not as familiar as Hodge structures and periods of differential forms, so these are counts of holomorphic curves in M and the way the symplectic form enters is these have to be weighted by E to the negative symplectic area, okay.

**[00:10:31–00:11:00]** §1 开场：B 模型、A 模型与 Gromov–Witten 不变量 · 引子

So you might think this looks more like a complex invariant since we're looking at holomorphic curves. In fact, it turns out that these Gromov-Witten invariants only depend on a choice of almost complex structure, meaning an endomorphism of the tangent bundle with square minus one and no integrability condition. So the complex structure enters in a very flexible way.

**[00:11:01–00:11:49]** §1 开场：B 模型、A 模型与 Gromov–Witten 不变量 · 引子

The really important thing is the symplectic structure which tells you how to weight these counts of curves. That's a theorem you can prove. Any symplectic manifold has an almost complex structure like this. Is it easy to say how? I'll be able to say how in just a sec actually, or sketch how.


## §2 开弦 B/A 模型、Kähler 结构与镜像对称的元陈述

**[00:11:50–00:12:52]** §2 开弦 B/A 模型、Kähler 结构与镜像对称的元陈述 · 正文

So I know, well, maybe Tudor knows the exact title to you or... No, okay, so they're called topological twists of a more complicated object called a conformal field theory. So there's something like this which, as I understand it, is one of these things that's kind of difficult to really define mathematically.

**[00:12:52–00:13:24]** §2 开弦 B/A 模型、Kähler 结构与镜像对称的元陈述 · 正文

and we're kind of not there to actually look at this thing itself but there are two kind of simpler things you can cook up out of it the A and the B models the A model turns out to have to do with symplectic geometry the B model turns out to have to do with complex geometry I can I'll after the talk I'll put it up on the website whatever the that paper is okay so these are the Gromov-Witten invariants so

**[00:13:28–00:15:09]** §2 开弦 B/A 模型、Kähler 结构与镜像对称的元陈述 · 正文

some examples of Gromov-Witten invariants number of lines through two points in CPN so these are two generic points and of course I mean a complex line CP1 and of course this number is equal to one you also have number of lines on a cubic surface CP3 this is another famous Gromov-Witten invariant, 27 lines on a generic cubic surface. And then we have one that we're particularly interested in because it shows mirror symmetry in a very favorable light, which is ND, the number of degree D curves on quintic three-fold M in CP4. So this is a smooth degree 5 hypersurface in CP4. So we have...

**[00:15:15–00:15:51]** §2 开弦 B/A 模型、Kähler 结构与镜像对称的元陈述 · 正文

The first two numbers were computed at least before the... I think this was maybe computed in the 60s or something, and this is the 70s or 80s. Anyway, I mean, these had been known for some time at least. N3 is also some number that I haven't memorized. And then before mirror symmetry, the rest of these counts weren't known. And mirror symmetry fixed this in a very cool way. Sorry?

**[00:15:52–00:17:26]** §2 开弦 B/A 模型、Kähler 结构与镜像对称的元陈述 · 正文

Yes, yes. So the degree is the cohomology class, which in a hypersurface in CP4, the cohomology class of your symplectic form is Poincaré dual to a hyperplane section, say. So N1 has symplectic area 1, N2 has symplectic area 2, and so on. The sort of, the generating function, as Tom said, would really look like, so I guess to be consistent with that I should really write E to the, but in practice we really do write a generating function. The symplectic area appears in these exponents in the generating function there. We can substitute T, whatever, to get that formula, E to the minus one.

**[00:17:33–00:18:11]** §2 开弦 B/A 模型、Kähler 结构与镜像对称的元陈述 · 正文

And I guess because there are people here who are interested in this invariant, I'll just say that for an open symplectic manifold, the closed string A model is symplectic cohomology, which is also a really interesting invariant, somewhat different from the Gromov-Witten invariants. But we even have a co-inventor. Okay, so that's the closed string A model. The open string A model...

**[00:18:21–00:19:29]** §2 开弦 B/A 模型、Kähler 结构与镜像对称的元陈述 · 正文

is the Fukaya category, which maybe I should just say it's the subject of the next lecture rather than get into its technical details. But it's a very interesting symplectic invariant of a manifold. Okay. So for us, the symplectic and complex structures will come together in a Kähler structure.

**[00:19:29–00:20:42]** §2 开弦 B/A 模型、Kähler 结构与镜像对称的元陈述 · 正文

on a manifold. So a manifold will have a symplectic form and a complex structure satisfying a compatibility condition that when you substitute, when you put J in, apply J to the first entry of the symplectic form omega, then you get a two-form, well, a two-tensor field, and this should be a Riemannian metric. So that's, so there are certainly, you know vast quantities of symplectic manifolds that don't admit any such structure and complex manifolds that don't admit any such structure but you know we're kind of in a you know for mirror symmetry at least these seem to be the ones that are most natural to study the ones where they come together and this is also how you you cook up and

**[00:20:42–00:21:45]** §2 开弦 B/A 模型、Kähler 结构与镜像对称的元陈述 · 正文

complex structure compatible in the right sense with your symplectic form. Once you're given a symplectic form, you know that any manifold admits a Riemannian metric. Once you've cooked up a Riemannian metric, you can cook up an almost complex structure like this. Actually, maybe a more convincing thing for me to have said earlier on is that this This condition about the existence of a two-form whose top power is a volume form means the structure group of the tangent bundle of the manifold gets reduced to sp2n and that is homotopy equivalent to un. It's also homotopy equivalent to gl.

**[00:21:45–00:23:54]** §2 开弦 B/A 模型、Kähler 结构与镜像对称的元陈述 · 正文

in C, I guess, whatever you need to reduce the structure group to to get an almost complex structure on there. Okay, so we've said the kinds of, so we're looking at complex manifolds and their invariants, closed string and open string B model, symplectic manifolds and their invariants, closed string and open string. So now we can state what sort of a meta mirror symmetry statement that there exist pairs of spaces so these won't always be smooth manifolds but that's a good case to think of to start with and then equivalences in whatever sense of the word is appropriate so the A model the symplectic invariance on M which only depend on the symplectic form omega

**[00:23:54–00:24:40]** §2 开弦 B/A 模型、Kähler 结构与镜像对称的元陈述 · 正文

they don't depend on the complex structure, is equivalent to the B model on the mirror manifold. So we call these manifolds mirror to each other, and so mirror symmetry basically says that the symplectic and complex invariants get swapped between these two kinds of manifolds. Okay, so let's make sure I've got...


## §3 模空间、复化辛结构与镜像映射

**[00:24:46–00:25:55]** §3 模空间、复化辛结构与镜像映射 · 正文

Okay, so of course, symplectic and complex structures come in families. So we'll call script M for moduli space, M-symp of M, to be the space of symplectic structures on M up to equivalence, which of course means a diffeomorphism respecting the symplectic form in the obvious way. And similarly,

**[00:26:07–00:26:56]** §3 模空间、复化辛结构与镜像映射 · 正文

I'll denote by M subcomplex the manifold, the space of complex structures up to equivalence. And now I want to make the statement that this equivalence of A and B models should hold in families. Yes, yes, so in fact we'll see they locally, in the cases we're interested in, they have the structure of a manifold of a certain dimension.

**[00:26:56–00:29:21]** §3 模空间、复化辛结构与镜像映射 · 正文

which I'll tell you what it is. Yeah, okay, so I probably should, you're right. So in fact, we really want to look at sort of complexified symplectic structures on M. So what does that mean? That means we need a symplectic form together with another two-form B, and we want to weight, we actually want to weight our counts of curves by the symplectic area of U, that's the homology class of that term, together with a complex term E to the IB of U. I guess very quickly I'm going to stop caring about the B field until much later on.

**[00:29:21–00:29:53]** §3 模空间、复化辛结构与镜像映射 · 正文

I guess I, you know, of course you need it to make sense of what I'm about to say, but maybe you can, without too much harm, you know, not worry about the B field for a while yet. No, no, it's independent. Yes. Yeah. Okay. So if M and M check mirror.

**[00:30:23–00:32:40]** §3 模空间、复化辛结构与镜像映射 · 正文

then we expect that there are diffeomorphisms between the moduli space of symplectic structures and the moduli space of complex structures on the mirror and with this identification the equivalence of A and B models holds in families okay so these diffeomorphisms are called mirror maps okay so it's the This is also going to be important terminology later. The mirror map is how we identify the space of symplectic structures with the space of complex structures. No. Yes, it could be. So this B doesn't have restrictions on being non-degenerate or... Oh, well, I guess it has to be a cohomology class. But...

**[00:32:41–00:33:22]** §3 模空间、复化辛结构与镜像映射 · 正文

It's certainly much more flexible than the choice of a symplectic form. Okay. Yes, that's right. Yes, you don't. I guess the point is that the moduli space of complex structures is already naturally a complex manifold, whereas the moduli space of symplectic structures...

**[00:33:22–00:34:12]** §3 模空间、复化辛结构与镜像映射 · 正文

has the structure of a real manifold locally, and we need to add in the complex part to make it match up with the moduli space of complex structures. They're all symplectomorphic, yes, so they're all diffeomorphic in a way, preserving. Well, I'm not sure I know what the... I mean, everything on this side is diffeomorphic.

**[00:34:13–00:35:20]** §3 模空间、复化辛结构与镜像映射 · 正文

It's just a different choice of this two-form with certain properties, omega, that we're making. And then we're additionally making another choice of this B. We're just, I'm not sure what the, sorry, what's the question? I mean, so everything on the symplectic side is diffeomorphic? Yes, that's right. Yes. Did that make sense? Okay.

**[00:35:20–00:36:13]** §3 模空间、复化辛结构与镜像映射 · 正文

Okay, so the tangent space, a little bit worried I'm not going to get to finish this. Yes, what we're saying is points in here, this moduli space, are parameterized by a choice of omega and B. Each such choice gives us a J, a complex structure here.

**[00:36:19–00:38:04]** §3 模空间、复化辛结构与镜像映射 · 正文

No. J, the complex structure on the underlying C-infinity manifold knows about B. Yes. Okay, sorry for the confusion. Okay, now, the, so I think I should maybe skip some stuff. Let me say very briefly that you have extended versions of these moduli spaces which contain these as sub-manifolds and the tangent spaces to these extended versions look like this so I just feel I should say this because it's the answer to Tom's question I promised and the non-extended version here is so this is

**[00:38:07–00:39:45]** §3 模空间、复化辛结构与镜像映射 · 正文

of course the Hodge cohomology which gives us the cohomology of M and so the tangent space to the usual space of symplectic structures is just the second cohomology sitting inside all of the cohomology and this is what we know is the tangent space to the set of symplectic structures on a manifold by Moser's theorem for symplectic geometry people and similarly tangent space to the extended moduli space of complex structures is the direct sum of all cohomology groups of exterior powers of the tangent bundle of M manifold and this contains the tangent space to the usual moduli space of complex structures which is H1 of M, first sheaf cohomology of the tangent bundle of M.

**[00:39:45–00:41:08]** §3 模空间、复化辛结构与镜像映射 · 正文

and so these mirror maps, these diffeomorphisms give us identifications between the Hodge cohomology and the tangent vector cohomology and this gives rise, in a way I won't say exactly how, to if M and the mirror are Calabi-Yau varieties Then we get this thing where the Hodge diamonds are reflections of each other, which is where the name mirror in mirror symmetry comes from the fact that we kind of have this reflection about this 45 degree line. So the answer to the question about the dimensions of the moduli spaces is these dimensions of these cohomology groups. Yes, there certainly are.

**[00:41:08–00:41:39]** §3 模空间、复化辛结构与镜像映射 · 正文

And in fact, as far as we're concerned, we will only ever be looking at some formal neighborhood of some singular point in these moduli spaces. That's all mathematicians know how to prove the A and B models are defined, where we take these to be basically formal schemes, formal neighborhoods of a point.

**[00:41:39–00:43:31]** §3 模空间、复化辛结构与镜像映射 · 正文

you know the philosophy is that it should kind of extend to be much more general than that okay yeah right because right because of course this uh right yeah you get right so so they were looking at Calabi-Yau three folds which basically have 1 0 0 1 0 0 1 0 0 and then you have H1 1 here and then this is the same by serguality and this is H1 2 This is the same by complex conjugation. So if you enumerate all these things and look at the values of H1 and H12, you see this symmetry because this reflection exchanges them. Or are you saying... That's what you mean. So let me tell you very quickly about closed string mirror symmetry. This was still meta mirror symmetry. This was about the modulized...


## §4 闭弦镜像对称：Gromov–Witten 不变量与周期

**[00:43:31–00:44:09]** §4 闭弦镜像对称：Gromov–Witten 不变量与周期 · 正文

The spaces that parameterize the A and B models. Yeah, yeah, okay, so here, what I'm going to do now is plug in what we, you know, one version of what the A model is. So when we're looking at closed string kind of invariants, the closed string A model is the Gromov-Witten invariants of a manifold. The closed string B model, oh.

**[00:44:09–00:44:57]** §4 闭弦镜像对称：Gromov–Witten 不变量与周期 · 正文

periods or Hodge structure of the underlying complex manifold. So this is what closed string mirror symmetry should say. If we want to compute Gromov-Witten invariants of a manifold M, we should be able to express them in terms of periods of different polymorphic differential forms on this mirror M check.

**[00:44:57–00:45:38]** §4 闭弦镜像对称：Gromov–Witten 不变量与周期 · 正文

So this was used to a spectacular effect by Candelas, de la Ossa, Green and Parkes to predict these numbers N-D that I wrote up here for all D. And so that, you know, they cooked up some M check that ought to be the mirror to the quintic threefold and they basically computed these periods, okay, very roughly.

**[00:45:38–00:46:24]** §4 闭弦镜像对称：Gromov–Witten 不变量与周期 · 正文

and this gave them predictions for what these counts of curves should be and these predictions were finally verified and verified in much more generality for all Calabi-Yau and Fano complete intersections and toric varieties by Givental and Lian–Liu–Yau by about 96. Okay, so now...

**[00:46:24–00:46:56]** §4 闭弦镜像对称：Gromov–Witten 不变量与周期 · 正文

No, so when... So it was verified for Calabi-Yau complete intersections in toric varieties. It was also realized that mirror symmetry holds also when M is not Calabi-Yau but rather Fano. But then it's one of these cases where you don't put a complex manifold here. You put what's called a Landau-Ginzburg model, which is...

**[00:46:56–00:47:52]** §4 闭弦镜像对称：Gromov–Witten 不变量与周期 · 正文

homological mirror symmetry. So,


## §5 同调镜像对称：Fukaya 范畴 ↔ 凝聚层

**[00:48:12–00:49:02]** §5 同调镜像对称：Fukaya 范畴 ↔ 凝聚层 · 正文

So we recall that the open string A model was this Fukaya category that I'll start telling you what it is next time. The open string B model is this category of coherent sheaves of our complex manifold. And mirror symmetry should exchange the two. So we should get an equivalence of categories like this. So why is this good?

**[00:49:06–00:50:16]** §5 同调镜像对称：Fukaya 范畴 ↔ 凝聚层 · 正文

This is expected to imply closed string mirror symmetry. This will be one of the subjects that I'll be talking about later on after I've introduced all the various players in this picture. Oh, and then, so I promised a joke, so here it comes. So one can say that this means the homological mirror symmetry categorifies mirror symmetry, closed string mirror symmetry. So when I used this word in front of Rahul Pandharipande, who's really into doing Gromov-Witten invariance and closed string mirror symmetry, he said the word categorification always reminds him of this song, or this word, Californication, that is this slang word that kind of refers to the phenomenon of

**[00:50:16–00:50:55]** §5 同调镜像对称：Fukaya 范畴 ↔ 凝聚层 · 正文

Californians going somewhere else in the U.S. and, you know, effing everything up. So categorification is kind of the same sort of idea. Okay, so this is nice that this categorical version kind of should imply this closed string mirror symmetry. It's also kind of expected, although still...

**[00:50:55–00:52:08]** §5 同调镜像对称：Fukaya 范畴 ↔ 凝聚层 · 正文

you know, not so well understood that this should include higher genus invariants so you're meant to be able to do higher genus Gromov-Witten invariants in terms of the algebraic geometry of the mirror family and for the quintic threefold at least I think, well, the results I told you about before are all for genus zero curves mapping into your manifold there's also a result for genus 1 curves due to Alexey Zinger and then I think things aren't really known but if it kind of all just popped out automatically from proving this equivalence that would be certainly something pretty cool I should say certainly some of Kevin Costello's results are in this direction but I don't understand them yet he's certainly thought very deeply about how to

**[00:52:08–00:52:45]** §5 同调镜像对称：Fukaya 范畴 ↔ 凝聚层 · 正文

what this procedure of getting higher genus Gromov-Witten invariants are. So another thing that we'll see is that homological mirror symmetry extends to many more cases than this version with the Gromov-Witten invariants that I've been telling you about, the closed string version.

**[00:52:45–00:53:30]** §5 同调镜像对称：Fukaya 范畴 ↔ 凝聚层 · 正文

I shouldn't say that, I mean, there's always a closed string version but sometimes you need homological mirror symmetry to help tell you what the closed string version of mirror symmetry should be. So we'll be seeing, you know, lots of cases where homological mirror symmetry is really, you know, really conceptually simple and, you know, sometimes it really is simpler to understand than closed string mirror symmetry.

**[00:53:30–00:54:01]** §5 同调镜像对称：Fukaya 范畴 ↔ 凝聚层 · 正文

To my mind at least, I guess I study it, so maybe that's an illusion. But we'll see that there are very meaningful statements of homological mirror symmetry you can make for a cylinder, for CP1, for a pair of pants, for a torus, for all sorts of simpler cases where you can get a lot of intuition for what this mirror symmetry is really about. I guess I could finally say, you know, it's, of course...

**[00:54:01–00:54:33]** §5 同调镜像对称：Fukaya 范畴 ↔ 凝聚层 · 正文

well, it's probably well known that the Fukaya category and category of coherent sheaves are really super interesting invariants that really, you know, the Fukaya category has to do with all sorts of gauge theory kind of invariants like, you know, Heegaard Floer theory and stuff like that and the category of coherent sheaves has to do with algebraic geometry and representation theory so there's been lots of very fruitful kind of


## §6 课程路线：Floer 理论、生成元、SYZ 与热带几何

**[00:54:33–00:56:12]** §6 课程路线：Floer 理论、生成元、SYZ 与热带几何 · 正文

transport of ideas between the two sides of homological mirror symmetry. So it's a really useful philosophy to learn. So the plan, so the next few lectures will be taken up with an introduction to Lagrangian Floer theory, then the Fukaya category, then we'll get on to what categories of coherent sheaves are. We'll also see there are lots of variants on these, You know, two basic things. There's wrapped Fukaya categories, Fakaya-Seidel category. Instead of coherent sheaves, you've got matrix factorizations. So once I've introduced those basic kinds of invariants that homological mirror symmetry has to do with, I'll start looking at...

**[00:56:12–00:57:00]** §6 课程路线：Floer 理论、生成元、SYZ 与热带几何 · 正文

examples of homological mirror symmetries starting from you know the really simple things where you can really see everything that's going on up to more complicated things I'll get on to the relationship between closed and open string invariants and this has a lot to do with deformation theory of our of our categories and also also has a lot to do with finding how you go about finding generators for your

**[00:57:01–00:57:32]** §6 课程路线：Floer 理论、生成元、SYZ 与热带几何 · 正文

for Kaya category, category of coherent sheaves. And finally, I'll talk about the SYZ conjecture and tropical geometry, which is, so we'll talk about the program by Mark Gross and Ben Siebert to really come up with a very general construction of mirror varieties and...

**[00:57:32–00:57:39]** §6 课程路线：Floer 理论、生成元、SYZ 与热带几何 · 正文

sort of outline of how to actually prove homological mirror symmetry for these guys. So I should probably stop now. Okay, thank you.
