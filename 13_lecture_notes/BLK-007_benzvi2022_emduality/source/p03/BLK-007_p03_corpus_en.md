# David Ben-Zvi, INI 2022, The Langlands Program as Electric-Magnetic Duality · 第 3 讲（3/4）— 英文转写

全讲时长 01:10:08（4208 s）；本文件覆盖 00:00:08–01:10:07。
英文为 faster-whisper large-v3 转写 + `BLK-007_p03_fixes.tsv` 纠错后的结果，
口语未做书面化改写。本课程为黑板讲座，无讲义页，故源码 `page`/`anchor` 留空，
`section` 指向 `notes_map.md` 的课程大纲；逐块元数据见 `alignment.jsonl`。


## §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场

**[00:00:08–00:00:59]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

Right, so the last lecture of this morning session is the third lecture of David, and there will be a fourth one, all right, on the Langlands Program, and more specifically, the electromagnetic duality. So thank you. Thank you very much. So I went on a walking tour of Cambridge yesterday in the afternoon. And so we're very well aware of Newton looking down at us here. But I forgot the fact that Maxwell was here too. And so this story that I'm telling you starts, I guess, in Cambridge. It starts with Maxwell writing down Maxwell's equations, which have this beautiful symmetry between electricity and magnetism.

**[00:00:59–00:01:27]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

A few decades later, in a totally unrelated set of developments, in number theory, there's development of class field theory, which is a kind of this grand version of Fourier theory that describes kind of abelian versions, abelian quotients of Galois groups. And in this kind of analogy, I want to draw that kind of class field theory and Maxwell's theory are somehow playing the same role. They're kind of, both are coming at some point from the Fourier transform. They're both kind of

**[00:01:27–00:01:52]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

Generalizations of the Fourier transform or applications of the Fourier transform, that became clear in Tate's thesis that Sol talked about. But they kind of lived very independent lives. And then, you know, the Langlands Program gets developed in the 60s and 70s. Basic ideas are formulated and it has this very deep connection that Sol beautifully told us about.

**[00:01:52–00:02:15]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

But also in the 70s, and I think probably also partly in Cambridge, something happened in physics, which is this Montonen–Olive S-duality. So Montonen–Olive and Goddard developed this non-abelian version of Maxwell's, of the duality for Maxwell's equations. So Maxwell's equations have a non-abelian generalization, which is the gauge theories that describe our universe.

**[00:02:15–00:02:43]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

But they show that in some supersymmetric setting, there is a version of the symmetry of electricity and magnetism lives on into these non-abelian theories. And that's what I've been referring to as electromagnetic duality is kind of some non-abelian analog. So you can think of their work as some kind of non-abelian version of the Fourier transform, which is also what the Langlands Program was. But again, these have two separate lives, and I think the history of this goes back to the

**[00:02:43–00:03:11]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

chart Sol said that we're supposed to always that every talk about automorphic forms has this chart where you write down GL_n and GL_n, SL_n and PGL_n and I don't know that's maybe the first place you see that something funky is going on is where you write these groups and you write a bunch more and what happened is that I think Atiyah went to a talk about this Montonen–Olive S-duality and they had this exact chart appeared on the board

**[00:03:11–00:03:39]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

And he was saying, well, you guys should talk, you know, maybe it was, maybe it was talking to Witten, he said, you guys should talk to Langlands. So this exact chart appears in the physics, and I think they tried to talk to Langlands, they tried to talk to people in the Langlands Program, and I think Witten describes, you know, from the late 70s, when he first heard this observation, he was always sort of obsessed about seeing, you know, to what extent there's any relation between this Montonen–Olive S-duality and the Langlands Program, the same list of groups. If you didn't see this row, maybe you would think, okay, you know.

**[00:03:39–00:04:07]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

Some stuff about the center that I'm not... But you're seeing something really weird here, but in different groups. And the same thing appeared. And I think it wasn't until, at least from my understanding, until 2008, when Kapustin and Witten wrote their beautiful paper, that there really was a beginning of an understanding that these are part of the same story. That the Langlands correspondence, in that setting with the geometric Langlands correspondence, and S-duality are really part of the same story.

**[00:04:07–00:04:34]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

So that's kind of the theme of my talk. I'm trying to convince you that this analogy is not just the same set of groups that are appearing, but really the same structure. And I'm trying to convince you it's the same theory, just being evaluated in different domains. So I'm going to push this up there. I know I'm not supposed to use this board, but I had this kind of chart I had last time about manifolds of different dimensions.

**[00:04:34–00:04:57]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

I had kind of dimension three and I had what you might say are honest three-manifolds and honest two-manifolds. And I guess I missed the obvious thing to call the rest of these. The rest of these are going to be mock three-manifolds and two-manifolds. So kind of a mock three-manifold is a number field, a finite extension.

**[00:04:57–00:05:55]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

Now, another example was if I have algebraic curve, so C is a smooth projective curve over a finite field. That's another example of a kind of a mock three-manifold. And now when you go to the world of two-manifolds, there's a couple more things. There's honest two-manifolds, which for me, I'm going to think about them with a complex structure. I'm going to think about Riemann surfaces. That's going to be my two-manifolds. And one analog of this might be to take a curve, but now not over the finite field over its algebraic closure. That's one kind of example.

**[00:05:55–00:06:18]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

But another, sorry, maybe I'll put this over here, curve over the algebraic closure of a finite field behaves like a two-manifold, but now we have other kind of two-manifolds, which are very important, and again appeared in Sol's talks, which are local fields. So if I have something like a finite extension of Q_p, so the completion, maybe I should call it F_v, I don't know.

**[00:06:18–00:06:40]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

It's not the same F. A finite extension of Q_p, a p-adic field, plays the role of a two-manifold, or something like the kind of positive characteristic version of that is a local field of positive characteristic, like Laurent series over F_q. So these now give us more two-manifolds.

**[00:06:40–00:07:10]** §1 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场 · 引子

And so what we're going to try to understand is to understand, on one hand, we have this honest setting of topology where Kapustin-Witten are going to relate us to physics. On the other hand, we have this kind of setting, this mock setting, and we're going to try to evaluate our theories here and relate directly to the Langlands Program, but try to think of this as one big happy package. So I want to leave that up there just so we know where we are. So I'm going to try to tell you about...


## §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴

**[00:07:11–00:07:40]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

So again, let me remind you what we had last time. We had our groups, like before, we had a group G and its Langlands dual group. And what I was proposing, some version of this electric-magnetic duality, is an equivalence of two beasts that I kind of just called A_G and B_{G^∨}, which I said were arithmetic 3 plus 1 dimensional TQFTs.

**[00:07:41–00:08:12]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

And one of them comes from the group G and one comes from the dual group. And this one roughly has to do with topology. This one has to do with topology of either these kind of arithmetic locally symmetric spaces or of moduli spaces of bundles when these words make sense. That's the kind of questions you see on this side that have to do with topology. On this side, this is going to have to do with algebraic geometry of

**[00:08:12–00:08:43]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

Spaces of Galois, of spaces, which I was calling kind of LocSys_{G^∨}, which I can think of them as moduli, so spaces of Galois representations, or you can think about them as character varieties for Galois groups, or of flat connections, flat connections, local systems. And again, this is kind of supposed to be the same way you're supposed to think of these as being the same idea, just realized in different settings.

**[00:08:44–00:09:17]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

So that's the kind of general setup. And what I started to say last time is that when we put in a number field, this is what I said at the end of last time, for a number in the setting of these kind of mock 3-manifold, so we have a four-dimensional field theory. So the idea of four-dimensional field theory is supposed to spit out numbers.

**[00:09:17–00:09:48]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

For four-manifolds, supposed to spit out vector spaces for three-manifolds and maybe categories for two-manifolds. That's what I promised, that's what I said a four-dimensional field theory is supposed to do. So I started last time over here with what we're supposed to say. This is supposed to be some version of the space of automorphic forms, more precisely these kind of cohomological automorphic forms. And on this side, so this is automorphic forms, and on this side, this

**[00:09:48–00:10:17]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

This B_{G^∨} is trying to be in the same setting. It's supposed to be algebraic functions or really distributions on something like holomorphic functions on the spaces of Galois representations. Why do I keep saying distributions? For example, you can think of a delta function that's labeled just by a single Galois representation. And under that dictionary, that's supposed to go to the corresponding automorphic form.

**[00:10:17–00:10:52]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

So the basic relation between automorphic forms and Galois representation is supposed to be realized inside of this kind of linearized version. Okay, so that's the kind of the crash review of last time. And I have a question before I go on. Okay, so what I would like to do today is kind of maybe try to, you know, see if I can like, to what extent we can line up kind of the greatest hits of the Langlands Program with this picture.

**[00:10:52–00:11:15]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

So we have this structure of four-dimensional field theory that I talked a little about axiomatically, what kind of thing a field theory does. And what I, maybe somewhat facetiously, but I would like to try to sort of say all the main players in the Langlands Program and a lot of the structures up here in Sol's talk and Steve Kudla's talk, and how we just want to see where they appear in this picture. In particular, the main thing I'd like to talk about

**[00:11:15–00:11:45]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

Tomorrow will be how the relative Langlands program and the series of periods and L-functions, how that fits into this picture. So that'll be tomorrow, but I'm going to start today just basically trying to go through the chart. So what do I mean by going through the chart? I gave you two ways of getting structure out of a topological field theory. One was this kind of hierarchical thing. You're supposed to get numbers, vector spaces, maybe categories.

**[00:11:45–00:12:22]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

And then I wanted to emphasize this kind of richer world of thinking about defects of various kinds. So let me go through these two kind of main lists and try to line them up with things in the Langlands Program. Okay, so the first complaint you might... Yes, great. Yes, please. What's the importance for this? So you're asking why am I making... Why do I want to make a topological version? Yeah, that's a great question. So...

**[00:12:23–00:12:53]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

Now, why do you make a quantum field theory topological? Why do you, what is doing, making a field theory, it's passing through some cohomology. That table is valid for all, yeah, that's right. There's something that's, there's this glorious rich thing, which is this N=4 supersymmetric Yang-Mills, this duality of honest quantum field theories. What we're doing out of it is kind of extracting a very, very small part, this topological field theory part. And why are we doing that? Partly because mathematicians,

**[00:12:53–00:13:20]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

Have much more confidence with topological field theories. It's a much more finite amount of structure that we can understand, instead of the full glory of the quantum field theory. It's a small piece that we can understand. It's a piece that we have enough structure that we can relate to things that we've seen in algebraic geometry. So this is very similar, I think, to development of mirror symmetry. Two of the founders are sitting here.

**[00:13:20–00:13:49]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

Mirror symmetry starts as a statement about superconformal field theories, but a lot of the math that's come out of it has come by not thinking of that in its full glory, but extracting this A-side version and the B-side version, these two topological field theories, and getting their equivalents. So, where it's simplifying and it's, you know, not to avoid. Now, that's one answer. That's an answer I can give on this axis. Here, I could have tried to think about the full and probably should think about the full theory.

**[00:13:49–00:14:22]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

In this setting, I have absolutely no reason to think, I mean, it would be cool if there's something that's analog of the non-topological. I'm making analogy for this topologically twisted theory in the setting. I have no idea if, say, like the L2 theory of automorphic forms, for example, should have something to do with the physical theory. I mean, that's no evidence at all to that. So I have just no idea how to think about the full quantum field theory in this setting. Thank you. Okay, so...

**[00:14:22–00:14:52]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

So an obvious complaint you might make, or maybe you're already thinking, like, I jumped to vector spaces, and I keep saying four, and I have this blank row here. So, you know, I should probably have started with a number. Like, you know, we like numbers. It would be nice to have a number. And now, here in the arithmetic setting, what kind of arithmetic version of four-manifolds? Well, this is what I kept saying. I'm thinking about three plus one. I'm thinking of time as being an ordinary one-manifold.

**[00:14:52–00:15:24]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

So, but I could imagine taking one of these guys and, you know, crossing it with a circle. That's an example of what I should imagine there. So I can imagine trying to get a number associated to a four-manifold. Well, here I might have honest four-manifolds. Here I can have this mock four-manifold crossing with a circle. But we already said what it means to cross with a circle. Crossing with a circle means you take this vector space and take its dimension. Okay, great. So you should just take the dimensions of spaces of automorphic forms.

**[00:15:24–00:15:54]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

Unfortunately, they're infinite dimensional. But as Sol said, that's not, you know, it doesn't mean you stop, that's just the beginning. So that means you have to start studying what would you actually do there. You have to, you know, regularize things. And I think this regularization, like in this whole thing, is very similar to regularization that happens in physics. The partition function of a quantum field theory, these four-manifold, in general, is not something, this number that comes to you in an easy way. You have to think about it in a hard way. The vector spaces are much easier. You have to do analysis to get here.

**[00:15:54–00:16:24]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

And this analysis as a perfect analog in the Langlands program, this is the theory of the Arthur trace formula. So what happens here at the top is the theory of the Arthur trace formula. And you can really line up a lot of the bells and whistles in the trace formula with studying this duality on the level of four-manifold. In some sense, you want to say, you know, the dimension of this, and instead of saying dimension, you say trace of some natural operators, which again will fit in in terms of defects. This is roughly the statement you'd get on a four-manifold.

**[00:16:24–00:16:54]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

But you have to interpret this in some deep way. And this is a major part of the Langlands Program. So that's what happens on the top. So we talked about this here. So I guess what I could do next is talk about this here. So what we want to do is think about categories. Now, you might say, why do I want to think about categories if I'm a physicist?

**[00:16:55–00:17:26]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

There's many ways to answer that, but I think I indicated, for me, I think the clearest answer is if I take a four-dimensional theory, here I'm thinking of topological field theory, and then I compactify on a two-manifold, I get a two-dimensional field theory. Two-dimensional topological field theories have been studied in depth since early days of string theory, I guess, and to such a thing, you attach a category,

**[00:17:26–00:17:53]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

of D-branes or boundary conditions. So these come from D-branes in string theory, but here I'm just doing topological field theory. These are boundary conditions, and boundary conditions in theory have a structure of a category because they can interface. Or in physics, you would draw two D-branes and you could have strings stretching from one to another. And the quantization of those strings, that's the Hom spaces in a category. So that's why categories are appearing from a physics point of view.

**[00:17:53–00:18:21]** §2 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴 · 正文

But anyway, so what are you supposed to do? Okay, that's somehow trying to motivate why categories, you don't think categories, think I'm just trying to describe a 2D TFT. If you don't like the word category, just replace category means two-dimensional topological field theory. These notions are really equivalent. Okay, so what am I supposed to do in geometry, in the geometric Langlands correspondence?


## §3 几何 Langlands 即镜像对称：Hitchin 模空间上的 A 模型与 B 模型

**[00:18:22–00:18:46]** §3 几何 Langlands 即镜像对称：Hitchin 模空间上的 A 模型与 B 模型 · 构造

So what is geometric Langlands correspondence from the point of view of this table? Geometric Langlands correspondence is just the same story I'm telling in this slot. Geometric Langlands is this duality I'm talking about in the setting of two manifolds. And in that setting, this is what Kapustin and Witten did, is they explained how geometric Langlands came out of this study.

**[00:18:46–00:19:16]** §3 几何 Langlands 即镜像对称：Hitchin 模空间上的 A 模型与 B 模型 · 构造

And they said, while we're supposed to study, you get a version of mirror symmetry. You're supposed to get some A model. These 2D field theories, there's an A model and a B model that are supposed to be identified. So it's a case of mirror symmetry. A model and B model were on these Hitchin moduli spaces. So maybe I'm not going to spend a lot of time with that. Let me just kind of give the highlight of what this looks like. I have a Riemann surface. If C is a Riemann surface, then I'm going to look at this automorphic theory on C.

**[00:19:17–00:19:46]** §3 几何 Langlands 即镜像对称：Hitchin 模空间上的 A 模型与 B 模型 · 构造

This is going to be, let me write some letters and then we can try to parse them. I look at some space of holomorphic G bundles on my Riemann surface. That's the moduli space. And I'm supposed to study roughly the A model on its cotangent bundle. But what that means to mathematicians is I'm going to looking at some version of sheaves. So sheaves here means something like I'm studying. So I said I'm supposed to do topology on the A side.

**[00:19:47–00:20:15]** §3 几何 Langlands 即镜像对称：Hitchin 模空间上的 A 模型与 B 模型 · 构造

So the thing you should have in mind for a sheaf is like a local system of coefficients, a locally constant coefficient system or a flat connection. So I'm doing some kind of topological coefficient system here. And there's lots of ways of parsing this word in different settings. In fact, there's three different versions. There's something called the de Rham version and the Betti version. And now there's something called the restricted version. There's three versions of them, but roughly you should think of these as constructible sheaves or D-modules.

**[00:20:15–00:20:42]** §3 几何 Langlands 即镜像对称：Hitchin 模空间上的 A 模型与 B 模型 · 构造

Okay, and maybe those words don't mean much for people, but this is some version of what the A model on this cotangent bundle is. Okay, so that's some category, and the geometric Langlands correspondence tells you that that category is supposed to be identified by a kind of a mirror symmetry with some B model. And what is the B model? I'm supposed to look at this, now it's somehow, that B side here tends to be much easier to think about.

**[00:20:42–00:21:11]** §3 几何 Langlands 即镜像对称：Hitchin 模空间上的 A 模型与 B 模型 · 构造

And the B-side just means I look at the space of flat connections. I look at local systems, G^∨, local systems, C, which at least in one model you can think of as just representations of π_1 of the Riemann surface into G^∨ up to conjugation. It's a very nice concrete algebraic variety, model group. You could just write it down. And what am I supposed to do with it? I'm supposed to look at coherent sheaves on this space.

**[00:21:12–00:21:50]** §3 几何 Langlands 即镜像对称：Hitchin 模空间上的 A 模型与 B 模型 · 构造

So what does coherent sheaves mean? It means families of vector spaces varying holomorphically. Yeah, maybe I should have just said what sheaves mean here. This is locally constant, in some sense, families of vector spaces, of vector spaces, and this is holomorphic families of vector spaces. All right, so this is what the geometric Langlands conjecture says. And I'm not, it's this kind of mirror symmetry statement relating these two spaces.


## §4 局部 Langlands 的范畴形式与阿代尔语言

**[00:21:50–00:22:21]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

I don't want to spend a lot of time with that. What I want to do is try to relate that to something that number theorists would relate to. And for a long time, that was, again, kind of obscure. Why does this kind of statement, which might resonate, it took some time also to resonate with physics, but eventually resonated with Kapustin-Witten, why should this resonate with what number theorists would say in this setting? You can kind of convince yourself, okay, if I'm doing a curve over a finite field, I can try to say the same words. But what about these two manifolds? These are the two manifolds I care about most in number theory.

**[00:22:22–00:22:54]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

So why is that the same? And, okay, so now, okay, maybe I should go over here. So you might say, like, in number theory, who is even talking about categories and equivalents? And the short answer is, I think, until the last five years, very few people in number theory thought there were any categories and equivalences around. So it was, again, didn't look at all like this. But in the last five years, things have changed very radically. So let me tell you what happens in this local arithmetic setting.

**[00:22:54–00:23:18]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

So here I have F, say, let's say I have a number field, finite extension of Q_p. So what are we supposed to do here? And you could ask, where did the categories come from? So there is a category that's been there all around, all along in the Langlands Program. I took, I take this, find this p-adic field and I take my group G.

**[00:23:18–00:23:49]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

And again, this appeared in Sol's talks. I take G and I look at the p-adic points of G. So look at G of my field F. By the way, I guess I'm being unfair to the Archimedean fields. So really, I should also have a slot here for somewhere. There's yet another two manifolds, which is something like R. Archimedean local fields sit in here too. But let me just continue to be unfair to them. So what the local Langlands correspondence is about is about representation theory of

**[00:23:49–00:24:19]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

P-adic groups. And, okay, what representations? There's an adjective I could look at, smooth representations. This is basically a notion of continuity, even though it's called smoothness. So kind of the relevant notion of continuity. So there's a category of representations. These are typically infinite-dimensional representations, and these are the things that appear locally. Now, in the way the Langlands Program is usually phrased, it's about irreducible representations there. But if I have a group, and I set a representation, I can form a category.

**[00:24:19–00:24:51]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

I don't look just at the irreducibles. I look at all representations, all continuous representations. And they have interesting maps between them. There's interesting extensions between them. There's interesting families of them. I can try to do harmonic analysis. Again, like Sol was saying, you can look at some G-space and look at some big representations coming from functions under G-space. Those are very far from irreducible. So you want to think of harmonic analysis. Big families of representations. That all sits inside of here. So in the Langlands correspondence, you really want to understand not just irreducibles, but this whole category.

**[00:24:52–00:25:24]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

So what I'm trying to convince you is this category is essentially what this A_G is supposed to be. So this A_G of my mock 2-manifold is going to contain this as a full subcategory. So I can tell you some words, this again also appears at the end of Sol's talk, that the kind of things that appear here are like these pure inner forms and pure inner forms of Levi subgroups. It's kind of a bigger, the thing you need to put here turns out to be bigger. It's still a representation theory category, but it involves a whole family of groups at once.

**[00:25:24–00:25:55]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

But I think we can ignore that for this purpose. So basically, the category you're studying in local language is this category, and that's essentially what you should think of A_G. Okay? Great. So now, suppose you're doing representation theory. Someone tells you that irreducible representations corresponds to points of some space. So maybe we should think of graduate school. I never learned this in grad school, but, you know, just think of the spectral theorem. You have just the representation of the group R of an operator.

**[00:25:55–00:26:19]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

Representations of R, maybe self-adjoined operator, you know, spectrally decompose over a dual R. You can write down, okay, I'm trying to state the spectral theorem without success, but you can take big representations of an R, big self-adjoined operators, and you can decompose them into some kind of generalized eigenspaces. So what is a generalized eigenspaces? It's a family of vector spaces labeled by the characters of your group.

**[00:26:20–00:26:52]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

That's kind of what harmonical analysis does. You take big representations and you decompose them into families of vector spaces labeled by irreducibles. So now I just want you to change the terminology. When someone tells you family of vector spaces parametrized by space, use the word sheaf. It's the same thing that appears in the spectral theorem, but now I'm doing sheaves in the setting of algebraic geometry. We're told that these guys are supposed to correspond to Galois representation. Irreducibles in here correspond to points in some space.

**[00:26:52–00:27:17]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

Big things in here should correspond to big things in here. So what are big things here? So here, I said I'm supposed to look at the space of Galois representations. So LocSys_{G^∨} here is just my, this is just a stand-in for the space of representations of the local Galois group. That's where the Langlands parameters live.

**[00:27:19–00:27:51]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

And now, rather than thinking of them point by point, I want you to think about multiplicity spaces, families of vector spaces over this space. But I'm on the algebraic geometry side. I'm on the B side. So I'm looking at coherent sheaves on this space, which is the same thing I have over here. So it's kind of amazing. This has only appeared, I think, in the last maybe three, five years. But if you went to the IHES workshop on the Langlands that's kind of Corvallis 2 or 3,

**[00:27:51–00:28:23]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

Then, all of a sudden, all the local Langlands correspondents in all the settings, the p-adic one, the l-adic one, the geometric one, they're all basically said as of this form. They're an equivalence of categories, or maybe a full embedding of categories. So this is kind of how local Langlands stands as of, you know, this summer. It's supposed to be this thing, and, you know, think of it as a victory for this picture, because that topological field theory picture was trying to say that all along. It just took a while for the number theory to come to that language.

**[00:28:23–00:28:56]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

The most famous thing, let me just say, is there's an amazing paper, I should just give one reference, which is this amazing paper of Fargues and Scholze. And they really formulate the local Langlands conjecture in this way. Okay, so now I've given you something about four-manifolds, something about three-manifolds, something about two-manifolds. And so the claim is that the local global Langlands correspondences can all be phrased as the two sides of this table.

**[00:28:56–00:29:31]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

Yeah, yeah, I'll explain the adelic part. The adelic part is not a different part of the table. It's the same table. Yeah, maybe I'll say a little later. It's just the adelic, yeah, I think there's a fundamental difficulty for people like me who didn't grow up with adells when you first hear this. When number theory says adells, you shouldn't really hear it too loudly. You should hear, I pick a finite collection of primes and I do something cool there, but then I allow that finite collection to vary.

**[00:29:33–00:30:00]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

I don't fix which primes I'm doing something interesting yet, I'm allowing them to vary. And that's something that's extremely, maybe I should, I was going to say this later, Witten noticed in 1988, if not before, he has this beautiful paper on quantum field theory, Grassmannians and algebraic curves, and he points out that the structure that people do in conformal field theory is adelic, and it's very parallel to things you do in class field theory. You have a Riemann surface, you have, you study correlation functions, you put a bunch of operators at some finite collection of points,

**[00:30:01–00:30:25]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

Secretly, you could think at all other points I'm putting the vacuum, putting the identity operator. So you might think I'm doing something at every single point, but at only finitely many points am I doing something interesting. And that's what correlation functions are about. So the basic things one does in quantum field theory already have an adelic flavor if you choose to say them that way. The adelic just means I'm not going to tell you which finitely many points, can basically take the union over all of them.

**[00:30:26–00:31:11]** §4 局部 Langlands 的范畴形式与阿代尔语言 · 定理

So that's kind of fundamentally where adelic things live. It's not a different story. It's the same story, but I haven't given you local operators yet. That's why it's not appearing yet because I haven't given you, and that's going to be the next thing. I'm going to give you defects. Once you put a bunch of defects, you will see that adelic things come up. Other questions? All right. So let me now change gears. And instead of trying to go, you know, you could, if you're very ambitious, you can try to go down to one manifold and


## §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构

**[00:31:11–00:31:40]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

That's one direction. This chart is mostly empty in that case. There's something called the local geometric Langlands correspondence, which happens down here. But that's sort of off the beaten path, so to speak. What I'd like to do instead is not add to more, ignore the categories, go back in the level of vector spaces, but I'm going to make life interesting by introducing defects. So that's the main structure in the quantum field theory from some point of view.

**[00:31:40–00:32:10]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

In fact, I can study defects. So I'm going to add defects or study defects in this theory. And what options do I have? I have a four-dimensional theory. I could talk about dimensions 0, 1, 2, and 3. So these would be called local operators or point defects. And these would be called line operators, surface operators. And these are things that are called boundary conditions or domain walls, depending on the setup. So this will be tomorrow.

**[00:32:11–00:32:42]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

I want to focus on this one. And which are the most interesting in a structural sense? You can actually recover. There's a nice way of going up this ladder. If you understand defects of one dimension, you can recover the previous one. But let me start here and try to work my way up. So what are the structure, what kind of things appear as defects in this theory, and what do they have to do with things that appear in the Langlands Program? When am I supposed to stop?

**[00:32:48–00:33:21]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

Oh, brilliant. Thank you. Okay, so let's start at the bottom, dimension zero, or local operators. And you can ask, what are the local operators in this field here? What are the defects I can think about adding at points of spacetime? So there's names to put here in physics language. This has to do with things like Coulomb branch operators.

**[00:33:21–00:33:51]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

Let me just give you some indication. Last time when we talked about the Maxwell theory, in quantum Maxwell theory, I talked about it on a three-manifold, and I had some space of connections, U(1) connections on a three-manifold, which looked like some space of connections, some honest space of connections, some honest space, modulo, or maybe I could think of it as cross, the classifying space of U(1).

**[00:33:51–00:34:19]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

The space, this is just an annoying way of saying that a U(1) connection always has automorphisms, just U(1) symmetry, because U(1) is abelian, every connection always has some automorphisms of a U(1). So when I pass the cohomology of this space, it has a factor, it has some cohomology of the honest, this part, but it also has the cohomology of U(1), which is also known as CP∞,

**[00:34:19–00:34:50]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

And this part looks like polynomials in one variable of degree two. So this is the ring of local operators in this topological Maxwell theory. There's a polynomials in one variable that appear. For a general group, for G non-abelian, you see the cohomology of the classifying space of the group, which looks like functions, instead of polynomials in one variable, it looks like functions on the Cartan mod of the Weyl group invariant.

**[00:34:50–00:35:16]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

So functions in rank many variables. So there's a polynomial ring that appears in this thing. That's the ring of the physicists who are engaged here and know these as the Coulomb branch operators. This space appears as the Coulomb branch of this 4D theory. Now, so there are some operators in this theory that act in this way. They're kind of subtler to see on the spectral side, on the B side.

**[00:35:17–00:35:45]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

They require some derived thinking in order to see them. Let me not try to say them. Let me just, in fact, I want to pass out of local operators pretty quickly. Let me just say some places in the literature where these guys play a role in the Langlands Program. I think the most, the first place where these kind of operators played a role in the Langlands Program is in work of Arinkin and Gaitsgory.

**[00:35:45–00:36:13]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

They looked exactly at the study of these polynomial rings, and maybe their main observation, maybe it sounds kind of disappointing, is that this ring acts by zero on the kind of spaces you study in Geometric Langlands on a Riemann surface. It turns out to be a deep observation, that these operators all act by zero.

**[00:36:13–00:36:38]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

Because if you think about what is H mod W, that's where the characteristic polynomial of an element lies. So secretly there's an endomorphism lying around, and you're saying its characteristic polynomial is zero. So that means that there's some nilpotent symmetries, some nilpotent endomorphism, some nilpotent operator around. I can explain it out of this talk if people want.

**[00:36:38–00:37:09]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

And this is exactly related to what's known as the Arthur nilpotent. This is part of the Arthur SL_2, which is kind of one of the deeper things in the Langlands Program, the appearance of this Arthur SL_2 as something detecting having to do with more refined structures in the Langlands Correspondence. So this was somehow, the fact that there's nilpotent was the fact that the operator acted by zero. In the arithmetic Langlands Program, this has appeared in an even more subtle way. There's something known as the Venkatesh conjectures.

**[00:37:09–00:37:37]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

Venkatesh conjectures having to do with kind of derived structure, derived structures in the Langlands correspondence, and he found some exterior algebra that acted on these cohomology of locally symmetric spaces. He found some interesting exterior algebra, and that exterior algebra is part of this ring of local operators.

**[00:37:37–00:38:02]** §5 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构 · 构造

You know, this is just kind of supposed to be a roadmap, I don't have time to explain what these are, but just to say that even this ring of local operators is something that's played a role, it's a very subtle role, that's only again been discovered in the last decade, where DC is. But these are things that are known in the arithmetic situation, both the Arthur SL_2 and this Venkatesh exterior algebra, and they come from, in some sense, from these local operators. Okay.


## §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈

**[00:38:02–00:38:28]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

So let me try to get to things that are more recognizable without having to be all derived and crazy. The main source of wisdom in this whole subject, the way the whole subject started from, has to do with line operators. That's the key structure both in the physics and in the number theory. So what are the line operators?

**[00:38:29–00:38:58]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

So what I want to say is that in the A_G, so we have these two sides, in this A theory and the B theory, and what corresponds to the line defects, so these one-dimensional defects, in the A theory these will exactly be the Hecke operators, un-ramified Hecke operators, that Sol is explaining, so the main mechanism you relate the two sides.

**[00:38:58–00:39:31]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

And on the spectral side, there will be something. So the Hecke operators in the physics go by the name of 't Hooft loops. And these guys correspond to what are known in physics as Wilson loops. And this electromagnetic duality exchanges Wilson loop and 't Hooft loops. And these are trace functions, trace functions of representations. So let me try to say a little bit what these words are.

**[00:39:32–00:40:00]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

So what is an 't Hooft operator in physics? And again, physics, let me just talk about abelian, the Maxwell theory. In the U(1) theory, you have something you can do, which is one of the first examples of a defect. It's the 't Hooft loop. In that case, it should really be called the Dirac loop. You can change your physics by creating an electric magnetic monopole.

**[00:40:01–00:40:31]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

So you can imagine that you're studying physics on some space-time, so I have, say, here's my space cross time, and I'll write some loop, study some loop in here, and I imagine that this is, maybe this is not, so imagine that this is like the world line of a magnetic monopole. Maybe I should just draw a straight line so it looks less confusing.

**[00:40:32–00:41:00]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

So you can imagine this is an example of a defect is having a magnetic monopole. Now, what does that mean that magnetic monopole? It means in particular that this description, you know, we don't see them in nature and these are exactly places where this description via the electromagnetic potential breaks down. So it means that you have a U(1) bundle with connection on the complement of this. You don't, it's, you have a singularity along this loop. It's really a defect in the sense that

**[00:41:00–00:41:29]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

Along the world line of a monopole, my U(1) connection kind of becomes singular. So my U(1) bundle is only defined on the complement of this loop, and the way I can detect that there's something going on there is by Gauss's law. I can kind of take this magnetic monopole and take a little two-sphere around it, and I'm in four dimensions, so the link of a line is a two-sphere, and you integrate your F on this two-sphere, and that tells you how many monopoles are inside of there.

**[00:41:30–00:42:00]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

That's a magnetic flux through there. So, you, um, the, the, the, a 't Hooft loop is the non-abelian version of creating a monopole. And, um, so, how are you, how does this look like an operator? Okay, no, sorry, maybe I should, before I go too often. So, so the idea is that I'm going to introduce singularities in my fields, that's this defect, I'm going to measure them by some integral, like a Chern class thing, by an unlinking sphere.

**[00:42:00–00:42:32]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

So that's the monopole number. In the non-abelian case, the analog of monopole number, this analog of the monopole number ends up being given, labeled by an irreducible representation of the Langlands dual group. I mean, you can really think about it as really given by some conjugacy class in your, in your, okay, maybe let me not spell this out, but you just see what the label, this has to do with solving Yang-Mills equations on this sphere.

**[00:42:32–00:43:00]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

And you see there's representations of a dual group appearing. So that's a label. So here in the case of U(1), the dual group is again U(1), and I'm seeing an integer. My monopole number is just an integer. So why is this an operator? Why am I thinking about this as an operator? Again, I'm thinking about here, here's my kind of picture. I'm doing topological field here, so I'm not being careful at which direction of time, you know, Lorentzian versus, you know.

**[00:43:00–00:43:32]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

I'm thinking of this manifold going here. Maybe here's some kind of funky loop it's on. Here, if I have a three-manifold cross time, and I can imagine taking a loop inside of the three-manifold cross time, I have a cool bordism now. On the two ends, I have just my plain old three-manifold. So this gives me some operator from the Hilbert space associated to the three-manifold to itself, considering the quantum field theory on this picture. That's just a 't Hooft loop operator.

**[00:43:32–00:44:00]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

So that's kind of formally where we're getting operators from. Now, what does this have anything to do with a Hecke operator? And this, again, was a beautiful observation of Kapustin-Witten, that 't Hooft loops exactly correspond to Hecke operators. So in order to draw that, let me just drop a dimension. Well, I guess I keep drawing it the same way. So what Kapustin-Witten essentially says, not quite say it this way, but

**[00:44:00–00:44:30]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

I imagine taking my M across time, and if I'm doing the topological theory, you can imagine, here I'm drawing a sphere, I'm kind of working, my picture is now, if you like, I'm dropping a dimension, the line is coming out of the board. Now, in a topological field theory, we said time evolution is trivial. So instead of writing this big old cylinder, imagine just shrinking it, collapsing it. Because nothing is happening, nothing is happening, nothing is happening, nothing is happening.

**[00:44:30–00:45:01]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

Something happened, nothing's happening, nothing's happening. So let's just collapse time. So if you collapse time, you get something a little funny. You get this kind of funny thing called the UFO, or the ravioli, or it has different names. I basically take this M, and I have a point where something happened. This is M glued to M on the complement of this point. I've just collapsed, I've taken, shrunk all the air out of this picture. Does that make any sense to you?

**[00:45:02–00:45:28]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

Where I get this space? Just take this picture of m cross an interval minus a sphere, and now just shrink time until these two collapse, and then I still have a little bubble that I've cut out here. And so what does it mean to study theory on this? You're studying a bundle on this, or connection on this, is a pair of connections on m that are the same away from one point.

**[00:45:30–00:46:02]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

So the fundamental geometry is pairs of bundles that are identified away from one point, and that's exactly where Hecke correspondents come from. This is analog of an isogeny of an elliptic curve, p-isogeny. You're identifying two things away from one point. So Kapustin-Witten explained that this is, that Hecke operators really have this interpretation, if you like, there's a dynamic version. Physics adds time, kind of inflates this into a nicer picture, where you think of there's something dynamic opening on, as opposed to Hecke operators, which are classically kind of static things you just do in number theory.

**[00:46:02–00:46:30]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

So, okay, that's very schematic, but that's the idea of where Hecke operators are going to correspond from. And now what do they correspond to on the dual side? Wilson loops are much simpler things. What are Wilson loops in physics? If I have a loop and I have some gauge field, so if I have some G dual gauge field, so I have a connection on some G dual bundle,

**[00:46:30–00:46:58]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

And I pick V, a representation of this dual group. Then I can take the associated bundle. This gives me just a V bundle, a connection with just an ordinary vector bundle with connection. So maybe you were already thinking already vector bundles, so ignore the group if you want. If I have a vector bundle with connection and I have a loop, I can do something very nice. I could take trace of the holonomy.

**[00:46:59–00:47:29]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

Trace of the holonomy of the connection on this vector bundle. So I could just integrate as I go around my connection. I go all the way around, I get an operator, an endomorphism of a single fiber that could take its trace. That's a measurement of a loop in space. And these are Wilson loop operators. So they're very simple and exactly correspond to natural things you could do on the Galois side. Given a Galois representation, you could take a trace of an operator in a given representation.

**[00:47:30–00:48:00]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

And what Kapustin-Witten said is that this exactly, if you like, explains, in the geometric Langlands setting at least, where the Langlands correspondence is coming from. Because the whole way we detect, as Sol explained, the way we see the dual side appearing is through these trace functions, through these Galois representations. That's how you see that there's Galois representations coming on. So you can really build a lot of the duality just by thinking about the action of these loop operators.

**[00:48:02–00:48:58]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

Okay. Any questions about this? Maybe this question doesn't make any sense. I'm sorry, but I'm a physicist. I will ask it as best I can. So there's a beautiful paper by Bachas from a long time ago where he decided that the instantons in string theory are constructed by Hecke operators.

**[00:48:58–00:49:16]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

And there's a connection between instantons and these 't Hooft loops, but is that something that you ever came across? No, that sounds very interesting. I'm not aware of that. We can talk about it a little bit and see if it actually makes any sense in this context at all.

**[00:49:16–00:49:46]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

Yeah, I mean, you know, one of the things that's confusing here in this is that, you know, the kind of what to say, the difference between how I'm treating the relation of automorphic forms in physics and this workshop that's mostly treating is somehow very, my relation is, that I'm using here is very indirect, right? So Hecke operators and automorphic forms are appearing through this dictionary on this, from this kind of mock geometry, while the kind of more direct appearances where you might see an automorphic form appearing for something, yeah, so the appearance of Hecke operators here,

**[00:49:47–00:50:14]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

Well, okay, I'm not sure, I don't know if I have a great answer, but somehow the reason you see Hecke operators here is I think it was only in this mock setting, in this interpretation. So it would be really interesting to see other ways where they appear more directly. But here it's really just as kind of analogs of the 't Hooft loops. Yeah, sorry. Okay.

**[00:50:16–00:50:46]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

Maybe I should just spell this out in one example, because I wrote something concrete last time, relatively concrete, in quantum Maxwell theory. I said that if you had the Hilbert space associated to three-manifold, it was supposed to be some cohomology of some space of connections, and whatever that is, I said one factor of it at least, what looks like the group algebra of a lattice, you have this H2 of your manifold with integer coefficients, and you take kind of

**[00:50:46–00:51:17]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

The C-span of these. So that's the group algebra of some lattice. And what I said is that this lattice is the lattice of magnetic fluxes. So on this lattice, there's a natural, if you take your three-manifold cross at interval and create a monopole, those operators really just correspond to translation on this lattice. So these 't Hooft operators I'm talking about are just really acting by translating on this lattice, just shifting your magnetic flux. That's what happens by introducing this monopole.

**[00:51:17–00:51:47]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

And on the Galois side, I said this matched with algebraic functions on a product, on a torus, C^*. So this is the torus of flat C^* connections, C^* connections on your three-manifold. And polynomial functions, here you have Fourier modes, you have these polynomial functions, and they exactly arise as these trace functions that correspond to representations of C^*. So you can see this dictionary, this relation between

**[00:51:47–00:52:18]** §6 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈 · 构造

These shifting operators, these shifting magnetic flux and just much simpler operators, these trace functions, just multiplication. So here it's multiplication. So again, it's a Fourier transform. Translation here corresponds to multiplication operators here. These are multiplication operators. These are translation operators. And this is also a very fancy Fourier transform based on kind of diagonalizing these translation operators. Okay, so that's everything I want to say about


## §7 二维缺陷：水平结构、链接与局部–整体相容性

**[00:52:20–00:53:28]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

Line operators, and so maybe let me just say a few words about surface operators, about two-dimensional defects, and then quit, and so next time we're going to talk about boundary conditions. So what is the, how should I think about two-dimensional surface defects, and this is now, So you could ask, where do I get, what kind of surfaces am I going to study? Well, here, the kind of surfaces I want to think about is, here's my three-manifold, either an honest three-manifold or a mock three-manifold. I can imagine taking a surface, for example, think of the three-manifold cross time, and there's natural surfaces to consider here, namely, I can take a knot cross time. So here's my,

**[00:53:29–00:54:00]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

Okay, maybe it's invisible, but my picture of a knot is not very good anyway, so maybe that's okay. So you can imagine taking a knot cross time, that's a two-dimensional sub-manifold of your three-manifold cross time. Or instead of a knot, you can do a link. So you can take a bunch of knots, and maybe disjoint knots, and I can cross them with time, and this gives me a two-dimensional sub-manifold of my space-time.

**[00:54:00–00:54:32]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

Really, when I say dimension, it's more important to think about co-dimension too. Rather than dimension, it's better to count by co-dimension. If I'm just studying a fixed three-manifold, co-dimension too would be just a link. So the kind of defect would be I take a link in my three-manifold and I want to do something cool along that link, introduce some colors. What does that mean in number theory? This three-manifold is supposed to be my number field.

**[00:54:32–00:55:04]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

And a link, what is a link? Well, it's a union of knots. Knots are primes. A union of knots is a product of primes. So this just means I have a positive integer N. So I have an integer N, which is some product of some primes with some multiplicities. And what I'm going to do is I'm going to insert, I'm going to do something with respect to N. And this N is exactly the N that's usually called N. It's the level structure or the congruence subgroup.

**[00:55:04–00:55:34]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

So the point is that what surface defects, what these co-dimension two operators are in this dictionary, they exactly mean that I should allow level structure. So before I was kind of pretending that I'm studying automorphic forms for the whole G of Q, but really I should be studying some congruence subgroups. Even in the case of SL_2, I really want to add some level

**[00:55:34–00:56:36]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

Study like things like Γ_0(N) for some N. And this is how one inserts this, is exactly by studying, allowing some defects in the theory. OK. So on the Galois side, I might study. So on the automorphic side, I study automorphic forms for some congruence subgroup, I put some level condition. On the Galois side, this corresponds to looking at, you look at local systems, local systems on the complement of your link. Or you look at Galois representations, representations that are allowed to be ramified, allowed to have singularities at some collection of primes.

**[00:56:38–00:57:06]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

And so you just modify your theory by adding, you're now allowed to add all these different cool colors, these cool singularities. Now you might say, well, where did they all come from? I mean, I say, okay, you can track colors. How do I know what I'm allowed to do? What labels the things I'm allowed to do? And this is what Sol was explaining as local global compatibility. So what we said last time is that you can understand what labels defects by looking at their link.

**[00:57:08–00:57:38]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

So I can understand what, if I want to know what I'm allowed to put along a submanifold, I can think of what are the kind of states on the kind of link of that submanifold. So let me just, let's draw a picture here. Let me just drop a dimension so it's easier to draw. So if I want to understand, so here I'm drawing my three manifold, but now maybe I'm drawing it as if it's a two manifold. Here's my

**[00:57:38–00:58:03]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

Two-manifolds, and instead of drawing knots, I'll just draw some points. So I suppose I want to understand what it means to introduce some level structure at a bunch of points. So I have a bunch of, maybe I have a red point, and I have, okay, I won't spend time getting all my colors to line up. But anyway, you have a bunch of points, and you want to introduce some level structure at all these points. So what does the topological field theory picture tell you?

**[00:58:03–00:58:32]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

This is related to what I was talking with Daniel about, this kind of adelic picture. So this is going to be an idea of putting a bunch of insertions of local operations. Well, it's not local now because there's some dimensions I'm not drawing, but it's local from this point of view. So I'm going to do some insertions and basically do correlation functions. So what field theory tells you is I should cut out little disks around these, and I should think that what's going on is I have the data that's labeling, so now I can just cut out a little disk.

**[00:58:32–00:58:59]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

And what's happening at this disk is the red dot defines, just by thinking about the field theory on this circle, this disk with the singularity, defines an object in what the field theory attaches to this bounding circle, so this boundary of this disk, which is this circle.

**[00:59:00–00:59:30]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

So the data that label defects is given by a state. That's a state operator correspondence. It's given by a state on this little circle. And the thing you attach to the whole surface is given by gluing together. There's the picture of the punctured surface. This is a manifold with boundary. The field theory on this gives you an element in Z of its boundary, which is just now the tensor product of Z of all of these little circles.

**[00:59:32–01:00:00]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

And what you attach to the closed surface is given by pairing these local data with the global data. So I guess I'm out of time. What I want to explain is that this is exactly the local global compatibility. The link of the circle here, this is now my local field. That's what I explained in this analogy. If you have a prime, you think of it as a knot. The boundary of the tubular neighborhood of the knot, that's exactly the local field.

**[01:00:01–01:00:30]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

If I have a prime p, I have Q_p here. I'm looking at this, so this is exactly the category given by a local Langlands. It's the category of representations of the p-adic group. And this is telling you that what you're going to attach to a surface with decorations is given by taking the fully ramified story, you just totally cut out all those points, and pairing it with some local data. In other words, I tell you which representations to put at which points.

**[01:00:30–01:01:07]** §7 二维缺陷：水平结构、链接与局部–整体相容性 · 构造

And that becomes the local global formulation, the adelic formulation of what the Langlands Program does with ramification. So I'm out of time. I'm happy to discuss that more in person, but tomorrow I'm going to do a change of gears and kind of forget all of this. And I'll start with kind of a seemingly unrelated story about periods and L-functions, which I'll try to explain in terms of the boundary conditions part. Thank you. Thank you.


## §8 问答：相对 Langlands、Fargues–Scholze 与学科难度

**[01:01:07–01:01:44]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

Any questions before? Absolutely. How do I parse the question? Am I going to tell you about new results coming out of this picture? That's what tomorrow is about. So the work with Sakellaridis and Venkatesh on the Relative Langlands Program, we make some progress in understanding what the Relative Langlands Program is about by identifying it as just what this field theory does for boundary conditions. And when you interpret that,

**[01:01:44–01:02:09]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

Understand what that tells you? It predicts some structures that you didn't know were there or, you know, in the Relative Langlands Program. So the Relative Langlands Program will be the study of this theory with boundary conditions and that's somehow, that's if you like my justification for being here and telling you all these crazy things. That's a place where you can use this. Now I think there's many other places you can use this kind of intuition to get to make progress. For example, just the idea that local Langlands

**[01:02:10–01:02:34]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

Should look like a geometric Langlands conjecture, which is, you know, what this Fargues–Scholze work and so on does. That's, you know, that's not how Fargues was maybe thinking about it, but it's extremely natural from this point of view. And you can see a lot of structures here that you might not have thought. And in fact, some of Scholze's main contributions there, the structure of, I mean, out of many, many, many, but the structure, there's an idea coming out of this kind of picture.

**[01:02:34–01:02:59]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

This factorization structure, which is an idea that's really coming directly out of OPE in physics. So in the Fargues–Scholze, even though there's no mention of physics, this idea of OPE in two-dimensional conformal field theory is really there. So these ideas really do propagate, and it filters through the work of Beilinson and Drinfeld, and the physics gets removed, and by the time Scholze's doing it, it's not mentioned anymore.

**[01:02:59–01:03:29]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

But these ideas, there are many places, I think, this way of thinking about it, and it's kind of remarkably robust. A lot of the very subtle things, like, you know, Arthur parameters or whatever, a lot of subtle things that you think the number theory is very hard, which it is, but a lot of the phenomenology, you can line up here, and it gives you a kind of a caricature way of thinking about it, which might be helpful. So in Sol's lectures, he was emphasizing that it's extremely difficult to go from local

**[01:03:29–01:04:22]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

Thank you very much for your time. You know, you have this local, you know, so what was Sol saying, you have these local Langlands correspondences. Suppose you understand, we understand totally well at unramified places, if you like, where we put the vacuum. Unramified here means I have no insertions, right? So I understand completely what to do there. And he said maybe we don't even need to understand, don't worry too much about all the, but suppose you even understand all the ramified places. So, but I still need to understand.

**[01:04:22–01:04:51]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

This very, very specific global state, there's this particular, if you like, correlator coming from the global surface. So I understand what happens at each point at a time, but if you like, in this tensor product of these vector spaces or whatever it is attached to each of the prime, there's a very particular state, the one coming from the surface with boundary. So this is what I was saying about this gluing. There's this, this is the automorphic part. There's a purely local stuff, you put whatever labels you want, but inside of there, if you like, this is the partition function.

**[01:04:51–01:05:22]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

On the closed manifold. You might, you can decide what local operators, so if you like, the issue, so I was saying is, suppose I know what local operators I want to insert at a bunch of points, do you know the partition function? Well, you know, certainly not. So there's something very deep about, you know, when all these local data come from, relate to the global thing. There's a particular global thing you want, and that's what he was saying, something is automorphic, and it's very hard to know, when is something automorphic? That's extremely deep. This is just putting it in a different, in kind of a, now you can draw pictures for it,

**[01:05:22–01:06:05]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

I like drawing pictures, but thanks. That you've been describing is really interesting, and it seems like you're really trying to build a bridge, so I think that's really cool. I have a question maybe in relation to what Daniel just asked. Maybe I'm getting ahead of tomorrow's lecture. So when you say that you can encode objects in field theory in primes and just a natural number, it seems like field theory is really complicated, but just encoding it in a natural number is great, because natural numbers are not that complicated. But then again, number theory is hard.

**[01:06:05–01:06:34]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

Relation, is there a preferred way which we can go to take a hard problem and rewrite it in a different way and then study it? Or is it just, is it hard on both sides? I guess I would say the, you know, certainly the way the history of the subjects always seems to work is that the geometric setting, the function field setting or the Riemann surface setting is just significantly easier. So if you like, the physics setting here is the honest gauge theory.

**[01:06:35–01:06:59]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

It's still very hard. This electric-magnetic duality for N=4 supersymmetric Yang-Mills is not a theorem in a physics sense. It's a physical conjecture. You can deduce it from M-theory, but there isn't like a quantum field theory proof of it. So it's hard. It's very hard and deep already there. But the questions that tend to happen, like the Geometric Langlands Program, for example, that's happening on this side, is, I think, much easier.

**[01:07:00–01:07:30]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

It was confusing for, it's happening on this level, not on this level. So, you know, there's complexities because you're doing it on the level of categories rather than the level of vector spaces. But I think that's a lot easier because, for example, you know, when I draw this picture, maybe the worst thing about this caricature, right, is that all my points look the same. I mean, you know, I decide to put different defects, but all these circles are all circles. They're all disks. Everywhere it's disks. Well, in number theory, every prime, you know, or every zp is a whole different, has its own life.

**[01:07:30–01:07:54]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

Not to mention the Archimedean ones that I'm not even drawing. So that's, you know, it's a much, much harder geometric, you can think about it geometrically this way, but the geometry is very, very weird, like, you know, so it's much, much harder. So I think, I don't think this, it's very clear, I think, where the hardest and deepest things are, but the idea is that you try to draw inspiration, and that's been, you know.

**[01:07:55–01:08:35]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

One of the motivations to try to draw inspirations from the geometry and give you ways of thinking. And hopefully tomorrow I'll give you an example of that kind of where that gets you, something that gets you. Thanks. Question at this stage? Right. Okay. So this concludes the morning session and thank again to David. The lunch break is a bit shrunk, I suppose, because we have been running late.

**[01:08:35–01:09:01]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

So do we have to stick to half past one? It's an online lecture, isn't it? Okay, all right. So lunch break is shorter than usual. We are back here at half past one for the first lecture of the afternoon.

**[01:09:39–01:10:07]** §8 问答：相对 Langlands、Fargues–Scholze 与学科难度 · qa

Very interesting. I wanted to ask you about this Grassmannian, quantum field theory and Grassmannian. I was a little wondering where that fits into the scheme of things. Yeah, I mean, you know, he's talked about this in interviews that he really, for a long time, he really wanted to understand what the Langlands, like what does physics, ever since he saw that chart, and that paper is a beautiful one where he really sees this kind of adelic structure of, and then he has a companion one about just free fermions.
