# David Ben-Zvi, INI 2022, The Langlands Program as Electric-Magnetic Duality · 第 2 讲（2/4）— 英文转写

全讲时长 01:03:17（3797 s）；本文件覆盖 00:00:01–01:03:13。
英文为 faster-whisper large-v3 转写 + `BLK-007_p02_fixes.tsv` 纠错后的结果，
口语未做书面化改写。本课程为黑板讲座，无讲义页，故源码 `page`/`anchor` 留空，
`section` 指向 `notes_map.md` 的课程大纲；逐块元数据见 `alignment.jsonl`。


## §1 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism

**[00:00:01–00:00:37]** §1 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism · 正文

Great, thanks again. So we got the time, there's some time reversal issue, but Sol Friedberg's talk, I think, hopefully will resonate very well with some of the things I want to say, and Steve Kudla's talk might resonate with where I want to get to eventually. But now let me continue where I was last time. So what were we talking about?

**[00:00:37–00:01:06]** §1 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism · 正文

We were talking about the notion of this idea of an n-dimensional topological field theory. And I'll just remind you that we are going to use this very soon as a metaphor for the study of the Langlands Program. And I said roughly an n-dimensional topological field theory has all kinds of data assigned to it. The kind of things you have is if you have a closed n-manifold, you attach to it a number.

**[00:01:06–00:01:37]** §1 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism · 正文

To an N-1 manifold, you might attach a complex vector space. And if you're ambitious, you might keep going, try to think for an N-2 manifold, P. You might attach some kind of category. And so there's some kind of direction structure. And then there's relations between all of these given by bordisms or by pictures of manifolds with boundaries. Is that resonating? Should I say a little more?

**[00:01:37–00:02:05]** §1 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism · 正文

Before I... Yes, please. No, please. Fantastic, thank you. Yeah, so bordism is just, what to say, topologies speak for time evolution. So in topological field, yeah, actually that's a great thing to stop at. What do I mean by topological field theory? I've been a little loose in saying that. So first of all...

**[00:02:05–00:02:32]** §1 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism · 正文

I'm thinking about these as being topological manifolds, smooth manifolds, rather than Riemannian manifolds, like in an honest quantum field theory, or maybe honest Euclidean quantum field theory, you have a metric. So here, everything I'm going to measure is going to be independent of metrics. Now, in particular, time evolution, what is time evolution given by? I have a space, so an N-1 manifold, and I can cross with an interval of some length,

**[00:02:33–00:03:03]** §1 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism · 正文

And that picture is now supposed to be defining an operator, which is the time evolution operator for some time. In a topological field theory, the Hamiltonian has been killed. So time evolution, this, in physics you would have to, you know, exponential Hamiltonian. Here, in topological field theory, this picture defines the identity operator on Z of n-1. So that's just saying that time evolution is trivial. There's no dynamics on a cylinder.

**[00:03:04–00:03:33]** §1 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism · 正文

On the other hand, there is interesting dynamics if you allow more interesting evolution operators. So geometrically, I can start with N, and I can, even if I'm going from N to N, I can go through all kinds of topological pictures in the middle. So that's a bordism from N to N, or of course, I don't need to end where I was. So this is a bordism from N1 to N2. So I think of that just as a time evolution in topology.

**[00:03:33–00:04:02]** §1 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism · 正文

And the time evolution operator defines a morphism from the Hilbert space associated to the incoming time, beginning initial time to final time. And that's the main structure in the field theory. And the category of bordisms is just saying that I can compose these. So bordisms form a category, meaning I can glue the incoming, you know, if the boundaries are identified, I can glue these bordisms, and these should correspond to composing morphisms.

**[00:04:03–00:04:32]** §1 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism · 正文

So it's just a way of encoding time evolution where you've made things boring by killing the Hamiltonian, made things interesting by remembering arbitrary topologies. It's actually going to be very important for a point I made at the end last time is when I say I have such a map, you might say, what exactly do you mean? How does this map depend on the input data? Suppose I change the manifold. And the main hypothesis in the word topological is implicit for me.

**[00:04:32–00:05:03]** §1 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism · 正文

That everything I assign is Z is locally constant on all parameters. So it's locally constant, for example, over configuration spaces. So if I have a family of manifolds, a nice family of manifolds, the invariance I get, well, on the level of numbers, the numbers will be constant on any connected component. Morphisms will depend in a locally constant way. Every structure I get will depend in a locally constant way on the input data.

**[00:05:03–00:05:31]** §1 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism · 正文

That's part of what it means to be topological. And that's going to have some powerful consequences. Okay, does that address this? Okay, great. So part of the structure in the topological field theory, the way it's usually formalized in this Atiyah-Segal framework is this kind of functorial aspect. There's another aspect that I was starting to talk about that I think is extremely interesting from the physics point of view.


## §2 缺陷、局部算子的对易性与态—算子对应

**[00:05:31–00:05:59]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

Less commonly discussed in math, which is this notion of defects. And so I was talking about the notion of a defect operator, or a defect, and really I should, it's better for defects to index them by codimension. I like to think about dimension, but it's sort of, things work better if I somehow think about codimension. So what does it mean to have a defect of codimension K in a topological field theory? Is I'm going to extend the field theory.

**[00:05:59–00:06:28]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

Instead of just having pictures like this of topological manifolds, a defect, let's say a defect called red, is that red? Okay, let's call it red. Yes, exactly. This will be defined to be red. Now, a defect here, I guess I'm drawing two-dimensional pictures and this is one-dimensional, so it'll be a co-dimension one defect. Co-dimension one defect is the data of extending my field theory

**[00:06:28–00:06:56]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

From kind of naked manifolds to manifolds with a red submanifold. So I'm going to look at it embedding. I have a submanifold here. It's co-dimension one. And it's going to, I don't know what it's going to do. Like I said, it needs to be embedding, so I don't have a lot of room. But anyway, so the picture of a defect operator. I take a field theory with a defect as an extension of this data that now I'm allowed to assign the same kind of invariance, not just to ordinary manifolds.

**[00:06:56–00:07:22]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

But manifolds with an embedded red submanifold. And what I started to draw last time, and this is kind of a crucial, maybe the crucial picture for relating to number theory, is that defects tend to give you commuting operators. And that's sort of, you know, where the beginning of the Langlands Program is the fact that you have a big family of commuting operators, these Hecke operators.

**[00:07:22–00:07:46]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

That's kind of a crucial feature. So how do you encode that in topology? And this is a picture that I think was said first by Kapustin and Witten, this interpretation. I want to try to convince you that, say, local operators define commuting operators. So this is the same thing I said at the end of last time. Suppose I have my topological field theory, and suppose my topological field theory has two

**[00:07:46–00:08:15]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

Local operators. So local operators means it's a point, oh, is this visible at all? No. Okay. So, okay. So here, suppose I have two defects, red and green. So two zero-dimensional defects, local operators. Now, first of all, you might say, why are they called local operators? What do they operate on? And so here's my manifold N. I'm drawing again, this is a picture for N times an interval.

**[00:08:15–00:08:43]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

And what I just said is that time evolution, if I don't do anything, this is given by the identity operator. This picture corresponds to the identity operator. But now I have extended my theory. It has two different kinds of defects, point defects. So I can draw the picture where I do a green dot. Now let's say at time 1 half. Now the great thing is I didn't actually need to tell you it was time 1 half because I said everything is locally constant.

**[00:08:43–00:09:09]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

Being in topological field theory means as I move this point around, the operator I get is locally constant. So since this is connected, there's only one operator I get. So this picture is unambiguous. It doesn't matter where you think of this dot being. So now this defines a new operator, which you could call Z of green dot. That's a new operator. Another operator I could do is I could do Z of red dot.

**[00:09:09–00:09:34]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

So I have two different operators, Z of green dot, Z of red dot. These are both operators on the same Hilbert space. These are the red local operator and the green local operator. And the claim is these operators commute. Because why do they commute? The composition of green and red. You can think of it this way. I do green and then do red. That's the composition of green and red. On the other hand,

**[00:09:35–00:10:07]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

I have a configuration space now of two points in this cylinder. I can just move continuously where these points draw a path. Let's just, I only need to move one of them, say. Just move the red to what happened before the green. So this is one parameter path of this configuration. And everything is locally constant over that path. That's what needs to be topological here. So that tells me that the composition of these two operators, let's call this A and B, I get that AB equals BA.

**[00:10:07–00:10:38]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

So this is a fundamental picture that local operators in topological field theory commute. Unlike local operators in quantum mechanics, if I'm doing one-dimensional field theory, then order of green and red really matters. I can't move from this configuration to the other configuration. But once I have enough dimensions, I have room enough to move. Now, it's not very special to point operators. I just need to have enough room to move my defects. So if I draw sort of a higher dimensional picture, here's my N.

**[00:10:38–00:11:06]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

Here's my n cross an interval and I can imagine higher dimensional defects. So here's, I don't know, suppose you have two defects like this. Here I'm doing three-dimensional field theory and I'm doing co-dimension two defects or line operators in 3D. Does the picture make sense what I'm trying to draw? Trying to draw a box with two lines on it. So these again define two operators from Z of n to Z of n and again you have enough room for them to commute.

**[00:11:06–00:11:42]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

So that's a wonderful feature of topological field theory is that operator products tend to be commutative once you have enough room. And that's going to be crucial to the Langlands program. Okay. Any questions about this? Yeah. I'm sorry? It's extra structure. Right. So the question was, did I define how do your dots give operators? And the answer is, no, I didn't define it. I defined the notion. The notion of a local operator or notion of a zero-dimensional defect is an extension of my theory.

**[00:11:42–00:12:13]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

To allow a green dot. So I'm saying, suppose I have two such things. I have a green operator and a red operator. I can then compose them. And it claims they commute. Now, I didn't tell you what the collection of all possible operators is. And that's, I think, what you're asking. Where did I get these operators from? Who told me that I can extend this theory? And the point is, there's actually a very simple, very nice connection between this defect story and that extended field theory story. They're not unrelated things. Namely,

**[00:12:13–00:12:44]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

This is some version of what's called the state operator correspondence. And so the state operator correspondence tells me that I can label defects as states of the theory. This is something that's true in topological field theory. It's also true in conformal field theory. It's not something you have in a random quantum field theory so cleanly. And that's to say, suppose I wanted to think of what, here's my manifold N, and again, I'm supposed to, I'm trying to define

**[00:12:44–00:13:12]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

A local operator that's going to live at this point. So you say, what are all the possible things I can put at this point? And there's a nice picture as well. All you need to do, so here's n times an interval. All I need to do is I can excise a little disc, a little ball around this point. If I excise a small enough ball, and again, that's a nice thing of topology. The size of the ball doesn't matter. I just pick ball. This is a well-defined thing. Topologically, these are all the same. If I remove this ball, now I have a bordism.

**[00:13:12–00:13:43]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

From N union some sphere, here was an N-1 sphere, to N. So that's a map from, if I'd like, maybe I should write them in the other order, Z of S N-1, tensor Z of N to Z of N. So, in other words, elements of this vector space give me operators. If I take an element of this, the Hilbert space, to a small sphere, it gives me an operator. And so you could think of the possible labels, what does it mean to be green or red or whatever,

**[00:13:43–00:14:12]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

Those are just labels for states in this small ball. And in fact, you can prove a theorem. In the fanciest generality of extended field theory, this is known as Lurie's cobordism hypothesis with singularities. I mean, again, it's a very fancy version of just state operator correspondence. And what that theorem will tell you in the case of local operators is the data of a local operator is equivalent to giving a state

**[00:14:12–00:14:41]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

In this vector space attached to a small sphere. So the set of all of these possible operators I could do is Z labels local operators. Local operators by which, you know, synonymous for me with zero-dimensional defects. Okay, does that picture make sense? I cut out a ball and then put a label in there and then I get new operators.

**[00:14:42–00:15:13]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

And again, this picture is not spent, I'm focusing on local operators because they're easy to draw. But the same picture holds in for higher dimensions. Suppose I wanted to think about a line defect. So I wanted to think about a line, so here I'm drawing a line defect in 3D. So co-dimension two operator. Again, it's better often to index by the co-dimension. So I want to do something that would be like a red line. Oh, that's green.

**[00:15:13–00:16:20]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

So he said, what can I do around the green line? You excise a little tubular neighborhood. And I look at the link. So here's the link, the link of the defect. So now that's here. It's an S3 minus 2. I guess it's a circle. That circle is the link of the defect. And I need to give you a state in this circle. So the claim is that co-dimension Two defects correspond to what I attach to the link of a co-dimension 2, which is a circle. In general, co-dimension k defects will be labeled by what I attach to, I always get confused, what is this, n minus k, is it plus 1? Is that the right, is it plus or minus 1? So co-dimension n should give me 0.

**[00:16:21–00:16:50]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

Okay, I'll leave you to an exercise to line up these two examples to write the formula. Okay, so I just need the link, the sphere, that's a link of an embedded submanifold of that dimension. So this tells you all the kind of local line operators I can put along a Green defect. So now you might say, where did this, I was claiming before that Z of S1 in a three-dimensional topological field theory

**[00:16:51–00:17:24]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

What's supposed to be a category? Now it's quarter-dimensional. What does category have anything to do with these defects? And this is, again, something that's very common in physics, is that that happens once you look at higher-dimensional defects. If I have a green defect and a red defect, I could talk about interfaces between them. Let's draw yellow for convenience. We could talk about pictures like this. I could try to extend my field theory to pictures like this. This is an interface between a green defect and a red defect.

**[00:17:25–00:17:54]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

And that means that defects form a category. These line defects form a category, you can talk about maps between them. So this is going to correspond to a morphism, Hom between two objects, between the green object, going to correspond to elements of Hom between green and red. Okay, so the picture is that defects of higher dimension, the more and more complicated your defects are, there's more kind of geometry of how they can interact together.

**[00:17:54–00:18:24]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

And you get higher categories. And this is, I think, a more physical way of saying why higher categories come up in field theory, from the structure of defects. Okay, so this is a lot of structure when you first see it. It's a lot of structure later, too. So what I'd like to do is try to convince you that I'm not just throwing this all out there, that this structure is going to line up kind of beautifully with the structures in the Langlands Program.

**[00:18:24–00:19:01]** §2 缺陷、局部算子的对易性与态—算子对应 · 构造

Before I transition, any questions before I kind of leave these pictures? Hopefully, believe me, there's a well-defined mathematical formula. It's what I mean by field theory with defects of different kinds. And I have all kinds of beasts that live in a quantum field theory, beasts of different dimensions. And they give me a lot of the kind of the structure. It's another way to probe the structure without this bordism stuff. The bordism stuff is not so natural in some sense, a lot of times in the physics, but the defects really are. Okay? All right. So, yes, please.


## §3 分类问题、有限性条件与转向 Langlands 纲领

**[00:19:04–00:19:34]** §3 分类问题、有限性条件与转向 Langlands 纲领 · 注

Is there any idea of how large the space of topological field theories is? I mean, how many non-trivial, non-equivalent objects of this type exist? How many such extended field theories? Yeah, so the cobordism hypothesis of Lurie gives a kind of classification theorem. It's a precise kind of, if you like, generators and relations descriptions of the bordism category, which gives a classification of all possible field theories. Now, the honest answer is the answer is pretty small.

**[00:19:34–00:19:58]** §3 分类问题、有限性条件与转向 Langlands 纲领 · 注

So to get a field theory that makes it all the way up to define numbers for n-manifolds, has this full amount of structure, requires an incredible amount of finiteness conditions. So Lurie says basically you take whatever target you want your field theory to be valued in, you take an object there, and then the more of the field theory you want, he actually starts from a point, the more higher dimensional things you want to be able to evaluate this on, you need more and more and more finiteness conditions.

**[00:19:58–00:20:27]** §3 分类问题、有限性条件与转向 Langlands 纲领 · 注

So in particular, I explained last time that in this formalism for field theory, the Hilbert space on an N-1 manifold has to be finite dimensional. Because you cross with a circle, you get its dimension. That essentially never happens in the examples of actual physical interest. So you can say, Lucid, okay, then I don't want to get all the way to the top. I don't need numbers. Then it's much, much easier. And there are lots, I mean, I don't, I mean, maybe I'm talking a lot since I don't have an answer to your question. I don't have a sense. There's a classification. You're looking for sufficiently finite objects of some category.

**[00:20:27–00:20:58]** §3 分类问题、有限性条件与转向 Langlands 纲领 · 注

And in various examples, we know how to construct them. In 3D, there's lots and lots of 3D field theories that are fully extended this way. In 4D, the things of interest that they can essentially never make it all the way up to numbers. That's just sort of the 0, 1, 2, 3 part. There's lots of those. In higher dimensions, I think there's almost none, which matches the physics, because physics doesn't really predict interesting topological field theories in higher dimensions. OK.

**[00:20:58–00:21:29]** §3 分类问题、有限性条件与转向 Langlands 纲领 · 注

So now I'm going to transition back, a little whiplash, back to the Langlands program. So what does all of this story have to do with the Langlands program? And the kind of paradigm that I wanted to, that I guess I already stated last time, I want to think about the Langlands correspondence as an equivalent of field theories. But, you know, the basic problem here is that, you know, there's manifolds here, and the Langlands correspondence, there's no manifolds around. So we have to deal with that before we can get any further.


## §4 算术拓扑字典：数域、函数域与结—素数类比

**[00:21:29–00:21:59]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

Luckily, there's a beautiful analogy that goes by the name of arithmetic topology. Arithmetic topology is kind of a dictionary. It's not a definition. It's a dictionary. It's a way of thinking. But it has some big names associated to it. So it really starts with Mazur and Mumford in the 60s. And then I think there's a bunch of other names that we're supposed to write down. Morishita, Kapranov.

**[00:21:59–00:23:00]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

Now, what is this analogy? People also refer to this in popular literature as the knots and primes analogy. It's another name for the same picture. And this is an analogy that the basic dictionary says that when you study a number field, So we had a finite extension of Q. And really, I'm thinking not really about the number field itself, but maybe about its ring of integers. And maybe not by the ring of integers, but its spectrum. So a Spec of a ring of integers of a number field, but just think of this as labeled by number field. Number field, I'm supposed to think of as analogous to a three-manifold. So that's the basic. So let me just call it N sub F.

**[00:23:01–00:23:27]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

Now, M sub F does not actually, this is a confusing thing here, I'm not claiming, one shouldn't try to think about this as a map that defines a number field in honest three-manifold. We should just think that a number field, maybe I should write M sub F here. There's not an honest three-manifold here. I think of the number field as defining a beast that behaves like a three-manifold in many ways. So Mumford and Mazur were interpreting this

**[00:23:27–00:23:57]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

Artin–Verdier duality for étale cohomology, and realize that it has, so there's a kind of duality for étale cohomology, for cohomology of number rings, which looks a lot like Poincaré duality. It behaves like Poincaré duality for three-manifolds in dimension three. So there's a relation between, you know, H^1 and H^2 of a number field.

**[00:23:57–00:24:27]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

Or H0 and H3. That looks like you're doing Poincaré duality for a three-manifold. It's a little confusing in a couple of ways because the three-manifolds you get, first of all, are unoriented. So the Poincaré duality twists by a version of the orientation sheaf, which is a cyclotomic character. So it's unoriented and it's non-compact. Because whenever you think about a number field, even if you say Spec of the ring of integers, I'm missing the prime at infinity.

**[00:24:27–00:25:22]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

So I always have to remember that there's stuff I need to complete at infinity that I've kind of been ignoring. And so this is really some analog of a manifold with boundary. So this is a picture. So the claim is this picture is very robust, and it lets you see a lot of patterns. So this is going to be the dictionary I want to take. So how does this picture Sorry, maybe I should just jump to the point. My idea is I'm going to think about topological field theories like a 3D topological field theory and try to extend it to be defined on these new kinds of 3-manifolds. You can think of this picture as you're enlarging the world of 3-manifolds by, there's new beasts in the world of 3-manifolds given by number fields. Now, there's actually more beasts there, so if you'd like this, I'd like to say there's somehow three kinds of 3-manifolds that I'm going to appear.

**[00:25:22–00:25:48]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

So maybe I want to maybe just like a little chart here. We have three manifolds, and then we have two manifolds, maybe one manifold. I don't know if I'll get, so mostly I'll talk in three and two. So what kinds of three manifolds are there? There's, I don't know, honest three manifolds. Those are still allowed. There's number fields.

**[00:25:49–00:26:46]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

Number fields I should think of as defining three-manifolds, and then there's function fields. So if I have a curve, if C is a smooth projective curve over a finite field, then this is also a three-manifold. So this again has the same cohomological properties. And you might say, wait a second, I thought projective curves are supposed to look like Riemann surfaces. But the crucial thing here is that the finite field is something you should take seriously. In étale cohomology, a finite field doesn't behave like a point. So Spec of a finite field is the analog of a circle. So this thing has fundamental group of integers.

**[00:26:46–00:27:17]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

This thing has as its Galois group the integers. Its modified version of the Galois group is the integers. So roughly this thing has some version of pi 1 is Z, and it kind of looks like a K(π,1), so it behaves as the circle. So when I tell you a curve over a finite field, the picture you're supposed to have is not of a Riemann surface, I'm going to draw it vertically, it's something like, here's my circle, that's playing the role of Spec F_q,

**[00:27:17–00:27:46]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

But I have a surface bundle over the circle. So here it's a three-manifold that's fibered over the circle. The fiber, that's the curve over the algebraic closure. Algebraic closure of a finite field is a good point. That I can think of as a point. But here it's, if you like, it's a mapping cylinder of the diffeomorphism. You have a Riemann surface with a diffeomorphism, you can take its mapping cylinder, you get a three-manifold fibered over the circle.

**[00:27:46–00:28:21]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

And that's how you should think. These three-manifolds are fibered over the circle. These ones aren't. So that's this part of this analogy. Now, the analogy keeps going. So I just tried to convince you that a finite field you should think of as an analog of a circle. Great. But now we have lots of finite fields. Like, you know, if I look at if P, say, and Z is a prime number,

**[00:28:21–00:28:58]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

That means I have a map from Z onto Z mod p. And so geometrically, I think of this as giving me a map from Spec of Z mod p to Spec Z. This is my three-manifold. This is a circle. So I should think of this as a knot. So prime number, you should think of as a knot in this particular three-manifold Spec Z. Some people, when you first learn this, you're tempted to say, oh, is Spec Z supposed to be like a three-sphere

**[00:28:58–00:29:29]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

Maybe, sort of, but it's wrong, I think, to try to make this too literal. It's not an honest three-manifold, it's a three-manifold. But the idea is that every time I give you a prime number, you should think of it as a knot. So if I give you, here's my picture for stack of a, for a number of ring, and every time I give you a prime for this, a prime for this ring, I should picture it as some kind of knot in here. So if I have a bunch of primes, this gives me a bunch of different knots.

**[00:29:30–00:30:00]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

Kind of disjoint knots, if you like, in this three-manifold. So that's what's called the knots and primes dictionary. You can look it up online. There's kind of a lot of beautiful expository talks about why it's cool to think about knots and primes as being analogous. So far, so good. Okay, let's take this a little further. So if I have a knot, one thing I could do with a knot,

**[00:30:00–00:30:30]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

is I can look at its tubular neighborhood and excise it. So if you like, boundary of the tubular neighborhood of my knot, so that's a two-torus. So here's my, again, I apologize to, you know, you're supposed to really draw knots like knots, and my knots are always unknots, but sorry. Right, so this picture is supposed to be like, this picture is supposed to be standing in for F_q,

**[00:30:30–00:31:02]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

Sitting in, say, in Spec Z or some other numbering. Now, what else could you take the tubular neighborhood and take its boundary? So here, the boundary of the tubular neighborhood, in this dictionary, the boundary of the tubular neighborhood corresponds to Q_p, corresponds to the local field. Or if you'd like the tubular neighborhood, the tubular neighborhood corresponds to the ring, the complete local ring, Z_p. So I take Z_p and I remove from it F_p.

**[00:31:02–00:31:34]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

Let's take this tubal neighborhood and remove the, just take its boundary. So in other words, in this dictionary, local fields give you two manifolds. And again, this is something that comes from Galois cohomology. The Galois group of a local field has this behavior that looks a lot like a fundamental group of a two manifold. In fact, it looks a lot like a torus. In this case, you know,

**[00:31:34–00:32:06]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

Longitude is the Frobenius element, and the kind of meridian is called the generator of T-monodromy. They don't commute, but they commute up to some power, and indeed the local Galois group of a local field surjects onto a group generated by these two elements, Frobenius and monodromy, satisfying some nice relation that, what is it, sigma U, sigma inverse is U to the q.

**[00:32:06–00:32:38]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

So they don't commute, but they have a simple relation. So that's a way of saying that a local field really looks like a two-torus, or at least has a quotient. This group is much more complicated, but it has at least a quotient that looks a lot like that. If you like, a Klein bottle would be this if q is minus one. That's the kind of thing, picture. Okay, so again in this dictionary, we have a bunch of two-manifolds. There's honest, if you like, Riemann surfaces. Define two-manifolds.

**[00:32:39–00:33:42]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

If I have a curve, so here maybe instead of function fields, I should have said like, you know, curve over F_q, a curve over F_q bar, curve of an algebraically closed field, I should think of as a two-manifold, but then I have local fields, I can have local fields of any characteristic, of characteristic P, and local fields of characteristic zero, field of, Characteristic zero, like Q_p. So this is the example Q_p, and this is like F_p, Laurent series T. So these are a bunch of two-manifolds. And you can keep going if you want, just to say, you know, finite fields give me one-manifold, and so do, so does the circle. Okay. So this is the picture. Now, if people have heard lectures on geometric langlands, or on this vase Rosetta stone, there's an analogy that's usually made.

**[00:33:42–00:34:07]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

And I guess I want to say that the Rosetta Stone was sort of like, you know, distorted when it was uncovered or something. Something was mistranslated in that the analogy somehow is supposed to tell us that number fields and curves over finite fields are supposed to be analogous to Riemann surfaces. But you see they're kind of, it's off. It's off in that a Riemann surface somehow really is a two-manifold. Well, these guys are really trying to be three-manifolds.

**[00:34:07–00:34:40]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

And that, off by one, is why people say that Geometric Langlands is like a categorified or whatever version of the Langlands Program. Geometric Langlands takes place here, or here. It's in the two-manifold world, not where the usual Langlands Program takes place here. I want to present the point of view that they're all part of the same story, and if you just keep track of what dimension you're in, you won't get confused. The structures are the same, you're just evaluating on manifolds of different dimensions. Okay, questions about this story?

**[00:34:40–00:35:14]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

Yeah. So in what sense is Q_p a boundary of Z_p? Well, I mean, if I remove, if I take Spec of Q_p and I remove Spec of F_p, I get, sorry, I'm saying it the wrong way, right? I'm saying if I take Spec of Z_p and I invert P, I get Spec of Q_p. So it's really, if you like, it's not a boundary, it's an analog of a punctured disk, right? We usually think of Spec of Q_p as some version of a punctured disk.

**[00:35:14–00:35:44]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

So here, in the Geometric Langlands Program, for example, rather than a topological circle, you might think of some kind of punctured disc. A punctured disc is playing the role of a one-manifold. So I don't really take the boundary in any precise sense, but when I study things over a punctured disc over an algebraically close field, that's living in the world of one-manifolds. If I have a punctured disc over a finite field, that's a two-manifold. Spec Q_p is something like some version of a punctured disc in mixed characteristics.

**[00:35:45–00:36:20]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

Then why Spec Z_p is a tubular neighborhood? Because it comes by completing, right? A tubular neighborhood is a thickened version of a completion, right? I take Spec Z and I complete it at p. So again, by tubular neighborhood, I mean very small one, formal completion. So that's what Spec Z_p is. Thank you very much. Okay. Yeah. So, David, so according to your table there, right, so for the local field, for Q_p,

**[00:36:21–00:36:51]** §4 算术拓扑字典：数域、函数域与结—素数类比 · 构造

Since Q_p is in the two-manifold row, so you expect a categorical version of, say, local Langlands, which is, I guess, we've seen a lot of last three weeks. So you're suggesting that they should not expect any categorical global Langlands, right? That's right. Thank you. Yeah, so that will be addressed now in my next topic. So the picture that I'm trying to present


## §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广

**[00:36:51–00:37:22]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

is the idea that I want to think about the Langlands correspondence, Langlands correspondence as an equivalence, an equivalence of two, so an equivalence of, let me call them three plus one dimensional arithmetic field theories, so arithmetic topological field theories.

**[00:37:22–00:37:51]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

So what does this mean? So first of all, rather than saying four, I'm saying three plus one. Just to say, because you might complain, wait, there are no four-manifolds in this story. For me, time is still going to be an R. Time is still going to play the role of an ordinary manifold. So I'm going to think about these kind of three-manifolds and cross them with a time. Time is still going to play the role of just this topological. So time is going to be the same as we had in the topological field theory point of view. So they're not going to be like...

**[00:37:51–00:38:20]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

Funky new four-manifolds. I'm not proposing to extend this dictionary to honest four-manifolds. And the idea of arithmetic topological field theory is I'm going to think about an ordinary topological field theory that's a functor on this right-hand column, and I'm thinking of extending it to this entire picture. So what I want to say is that there's kind of features of the Langlands Program are captured by thinking that there's a four-dimensional field theory that's defined on any of these kind of manifolds.

**[00:38:20–00:38:49]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

That when you restrict to honest manifolds, restrict to the honest manifolds, manifolds, this recovers the Kapustin and Witten interpretation of the Geometric Langlands Program, which I'm not assuming that you've seen. I'll try to say something about it. But this is an extension of the Kapustin-Witten picture of Geometric Langlands to this arithmetic setting. And what are the two sides? The two sides are called A and B for a reason.

**[00:38:49–00:39:17]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

As Dennis, I think, has said, it's supposed to be the arithmetic side and the Galois side. This is A and B are coming from mirror symmetry. So it's supposed to match with the A and B sides of mirror symmetry, except that A also happens to stand for automorphic, so that works out nicely. The B side will be the kind of spectral side or the Galois side, depending on how you call it in the Langlands correspondence. And roughly speaking,

**[00:39:17–00:39:43]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

What the B-side is going to study, it's going to study algebraic geometry of spaces of Langlands parameters, which I'm just going to call local systems. I have a complex group G^∨, I have a reductive group G^∨, and I'm looking at local systems, which are something like representations of fundamental group of whatever I'm studying into G^∨ up to conjugation.

**[00:39:44–00:40:13]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

So the spectral side is going to study these spaces, or if you like, character varieties of three-manifolds, representation varieties of these groups, study them and do algebraic geometry on them. The automorphic side is going to study, roughly speaking, topology, instead of algebraic geometry, it's going to call topology of spaces, of moduli spaces, of bundles. Think of moduli spaces as something like holomorphic bundles or algebraic bundles for the group G.

**[00:40:13–00:40:43]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

I already kind of cheated by saying that I'm thinking about this for a number field. These arithmetic locally symmetric spaces I'm thinking about as Bun_G of the number field. But in any case, I'm studying the topology of these spaces of bundles, and the electric-magnetic duality of the Langlands correspondence is supposed to be the equivalence between these two pictures. Okay. Questions? Yes.

**[00:40:46–00:41:13]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

So as far as I remember in this Kapustin-Witten story, there's this hyper-Kähler structure that is important when you go from one side to the other, right? How does that appear in this story here? That's a fantastic question. And I think that's one from my point of view and the work that I'm going to try to ground this with some recent work that I'm talking about in the last day or two. And for that picture, one of the crucial lessons from thinking about the physics

**[00:41:13–00:41:42]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

Or the geometric lagons for response for that matter, is that the two sides are much more symmetric than you think. When you start in number theory, you're studying about automorphic forms, there's no duality. The two sides have completely different flavors. The theory of automorphic forms, the theory of Galois representation has very different flavors. You, of course, have extremely deep connections between them, but they don't seem unequal footing. In the physical setting, you have a symmetry, and as you said, you have extra parameters, like coming from rotating this hyper-Kähler structure and so on, you have extra parameters,

**[00:41:42–00:42:11]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

That really let you make this into a symmetric statement. This is one particular, maybe I'll say more, this is one particular member of a family of theories, and those families are symmetric on the two sides. To make this particular choice of twist, I've made a choice. This is the same thing that happens in classical mirror symmetry. In physics, there's a purely symmetric statement. 2,2 superconformal field theories are equivalent. You make this A twist on one side, it corresponds to a B twist on the other.

**[00:42:11–00:42:45]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

They're very different flavors. So all of a sudden you're doing symplectic topology on one side, you're doing algebraic geometry on the other. But it started from something symmetric. And the same kind of lesson I'd like, so the short answer to you is no, there's no, I mean, there isn't as far as I know, or as far as I know, there isn't like a hyper-Kähler kind of more symmetric version of this. But that's kind of part of the point. We're going to try to use this to make, to think about the symmetry of the two sides and try to see patterns that we didn't see before. Okay, thank you. Questions? Okay, so,

**[00:42:45–00:43:13]** §5 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广 · 定义

Alright, so what I want to do now is just try to fill this in. So I want to tell you what this field theory does, and I guess I have two axes for filling it in. I want to tell you the values on various manifolds, and how they should fit, so I'm going to try to keep that up there. Try to fill it in, and then I'm going to try to tell you about defects. And that's going to be my main theme, is somehow the story of defects really lets, you can see a lot of the phenomena in the Langlands Program by thinking about this field theory with defects. And maybe I should just say ahead of time,


## §6 整体算术两侧：自守形式、Galois 表示与函数域情形

**[00:43:13–00:43:43]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

In the arithmetic setting, I have no idea of what bordisms are. That's a very natural question. Like, there aren't a lot of bordisms here. I can talk about this kind of picture of the boundary of a tubular neighborhood of a knot. I can talk about boundaries. But I don't know of, like, cool bordisms between these arithmetic manifolds. So that's one reason I'm going to emphasize the defect point of view, because that's where I'll see most of the structure. Okay, so let's start. So let's start, for example, in this global arithmetic setting.

**[00:43:43–00:44:12]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

Okay, maybe I should just give these guys names. You know, so I think of this, so this direction, this is kind of the global, so this is global, and I think of this, so this, okay, there's kind of a two-by-two grid here. I don't know exactly how to make this, I guess. It's supposed to be roughly a two-by-two grid. There's kind of global versus local, and there's geometric versus arithmetic.

**[00:44:13–00:44:41]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

Maybe I'll draw that as we come along. So global arithmetic setup. So I start with a number field. F is a number field or a function field over a finite field. Then what am I supposed to attach to it? This A theory, this A side. And again, this is just my label for the number field. There's no honest manifold there.

**[00:44:41–00:45:06]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

But I think about that as being roughly this space of cohomological automorphic forms. So there, it really had this cohomology of this arithmetic locally symmetric space. This is where, this is placed as a character of what this automorphic side is. The theory of cohomological automorphic forms. And again, this is, in the number field situation, I really can think about

**[00:45:07–00:45:36]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

Co-homology of spaces of bundles. So I can talk about co-homology of spaces of bundles over my curve. I look at this. I feel like I have to execute points of this. That's what this vector space is. This is a long-winded way of saying this A-side is standing for automorphic forms, except we're not going to see all automorphic forms. We're only going to see co-homological or maybe algebraic automorphic forms. These are the ones that are playing a role in this story.

**[00:45:36–00:46:05]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

What is the B side? The B side, I need to attach a vector space. So again, I kind of said this last time. On the B side, I want to attach a vector space, which is studying the algebraic geometry of Galois representations. So you can look at the space of Galois representations. So this is going to be my space of Langlands parameters, or space of Galois.

**[00:46:06–00:46:35]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

These are all representations over my global field. The sense in which this is a space is something that's still under active investigation. You have to think carefully what exactly kind of space it is. But you can think of this, in particular, as the deformation theory of Galois representations. And in particular, it contains this theory of deformations of Galois representations. And what you could take is you can think about taking holomorphic functions on this space, algebraic functions on this space.

**[00:46:35–00:47:07]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

A maybe slightly better thing is to think about algebraic distributions. So the dual of those, so maybe sections of the dualizing bundle over this space. So this is something like algebraic distributions. Distributions on this space, the dual functions, and that's what I'm going to take as this B side for my manifold. And so the Langlands correspondence, in particular, will make a statement that is identifying these vector spaces.

**[00:47:07–00:47:36]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

Such a strong statement hasn't been formulated precisely in the number field situation. In the function field situation, this is exactly a conjecture recently made in this series of works, amazing works by Arinkin, Gaitsgory, Kazhdan, Raskin, Rozenblyum, and Varshavsky. So there's a series of beautiful work where they exactly formulate the Langlands correspondence for function fields as an isomorphism of these vector spaces.

**[00:47:36–00:48:05]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

That's how this is supposed to relate to what I said last time, but the title of my talk was electric-magnetic duality. And at this point, there's been no electricity and no magnetism. So let me take an example of this that we can write down explicitly, which really will be about electric-magnetic duality. So what I want to do, let me tell you an honest three-manifold.

**[00:48:05–00:48:32]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

Rather than one of these would be three-manifolds. What is this theory supposed to do on the two sides? And I'm going to take, to get to electric-magnetic duality, let's just do Maxwell theory. So in other words, I'm going to take my group G, instead of some crazy G, take group G to be, well, I guess a physicist would say U(1). I'm kind of labeling things by the complex group. So I'm thinking about C^×. Yes, yeah.

**[00:48:40–00:49:09]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

Okay, David, just going back to that board. So is that just supposed to be an isomorphism of vector space and no more? I mean, what I mean is on the left side, I guess you have, it's a Hecke module, right? How is this structure reflected on the other side? So that's sort of, of course, that's a great, great question. No, the point about this picture is it's supposed to capture most of the salient structures you see. And the Hecke operators will come from the action of line defects. So I'm clearly not going to get to that today.

**[00:49:09–00:49:39]** §6 整体算术两侧：自守形式、Galois 表示与函数域情形 · 定理

But the claim is once you put in all the structure of defects, you can recognize a lot of the things you see in the Langlands program here. It's not just kind of a naked isomorphism. But for now, let's just start there. I've only evaluated my theory. I've not looked at any of the rest of the structure of theory. I've just evaluated my theory on this three-manifold. But now let me kind of tie this to something more concrete. Let's think about the U(1) case, which we'll think of Maxwell theory.


## §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化

**[00:49:40–00:50:13]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

And this is where electric-magnetic duality will appear. So what is in Maxwell theory? We have in classical Maxwell theory, we have this electron in this field F. That's a combination of the electric and magnetic fields. And the classical Maxwell equations in a vacuum says that, you know, what? Okay. All right. Something like that. Am I stuck? Sorry, what?

**[00:50:13–00:50:43]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

Yeah, okay, sorry, the brain not working. Okay, so classical Maxwell equations in a vacuum have this very nice symmetry under F goes to *F. I guess I should have, next sentence would pin that down. There's a natural symmetry of this when you exchange F with *F, which when you write down what F means, corresponds to changing the electric and magnetic fields. So this is what we mean very classically by electromagnetic duality. Maxwell equations have this cool symmetry.

**[00:50:43–00:51:10]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

That symmetry breaks once you leave the vacuum, because you have kind of sources for one and not for the other. And it also breaks down when you go, at least naively, when you go to the quantum theory. To quantize Maxwell equations, you have to add this electromagnetic potential. You write F as dA, and this again breaks the symmetry. So the electromagnetic potential breaks the symmetry of F and *F.

**[00:51:10–00:51:41]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

So, namely, quantum Maxwell theory, when you formulate it in terms of A, doesn't have the symmetry, but it does. So what is quantum, what is the electromagnetic duality for quantum Maxwell theory? Well, okay, let's evaluate this on M3. M3 is now an honest three-manifold. I have to just remind you that we're not doing something crazy. I have a three-manifold, and I'll say, what do you do, well, think of that as space.

**[00:51:41–00:52:10]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

Fixed space slice. So quantum Maxwell theory is supposed to attach a Hilbert space to this fixed space slice, which is going to be something like L^2 functions on the space of, how did I want to call them? Let me call this space, let me call it connections U(1) of M. So look at the space of all connections. So these are things of the form Nabla is locally looks like D plus A.

**[00:52:10–00:52:42]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

So it's all connection. You want bundles on M with a connection. That's the space of fields on a fixed M, and my quantization is roughly supposed to be L^2 functions on this. I have to define exactly what that means. But, all right, so let's unpack that. What is the space of connections on M look like? Space of connections on M, there's two pieces that I can, well, it has a natural decomposition into three pieces. By the way, what I'm saying now is explained much more nicely in this article of

**[00:52:42–00:53:11]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

Freed, Moore, and Segal called The uncertainty of fluxes, where they say this very nicely. So what do they say? So the space of connections kind of has three parts. The space of connections, or maybe even four parts. There's one thing, which is H^2 of M with integer coefficients. This is where, if you'd like, the first Chern class lives, of your bundle. Or if you'd like, physically, this is the magnetic flux.

**[00:53:11–00:53:39]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

Given such a connection, you get a characteristic class here. So there's a lattice. So part of this space is a lattice. There's some infinite dimensional vector space given by some space of differential forms that I'm going to essentially ignore. And then there's another part, which is a space which you can write as H^1 of M with U(1) coefficients. But I'm thinking of U(1) kind of as locally constant version of U(1). This is the space of flat connections.

**[00:53:41–00:54:07]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

So among the connections, I have the supply of connections, I have the magnetic flux, and I have this space V. So I also have some gauge symmetry, so there's really an extra factor in some sense of V of the classifying space of U(1), if I keep track of the gauge symmetry. Okay, so this is the space I'm supposed to do L^2 of it, and the observation to make here is that this space is symmetric

**[00:54:07–00:54:35]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

Under exchanging E and B, or exchanging F and *F, really what that symmetry does, this space has a natural symmetry, which is given by the theory of just Fourier series. This, there's a duality exchanging, this is a product of circles, this is just a bunch of circles, a finite dimensional torus, this is the lattice. And classical Fourier series tells you that, you know, L^2 on this is identified with L^2 on that.

**[00:54:36–00:55:05]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

That exactly exchanges magnetic flux with electric flux, which are winding modes around this torus. There's also some self-symmetry, some Fourier transform part of this, but let me ignore that. So what I'm trying to convey very briefly is that when you study Maxwell theory, classical Maxwellian theory, you have a symmetry. When you quantize Maxwell theory, you still have a symmetry. Quantum Maxwell theory valued on a three-manifold has this very nice symmetry exchanging electricity and magnetism.

**[00:55:05–00:55:33]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

Now, what does that have anything to do with the kind of stuff I'm saying? Because now we're going to go to topological Maxwell theory. So what am I going to do? I'm going to take this Maxwell theory and I'm going to replace it by what's called N equals 4 supersymmetric Maxwell theory. That effectively means exactly the thing I was writing before. It basically means I'm replacing U(1) connections with C^× connections.

**[00:55:33–00:56:03]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

Kind of complexifies your space. You really study a serious C^× connection. It also has some fermionic fields. So there's some supersymmetric version, which we then are going to do this mechanism. We're going to pass it some cohomology. When we pass the cohomology, that's when the symmetry breaks. This story is completely symmetric between electricity and magnetism. But once we pass through this topological version, the two sides will all of a sudden look very different. And what is the two sides? So now, on one side,

**[00:56:03–00:56:35]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

So I take this story, and on one side I do this A-twist, and on one side I'm going to do a B-twist. What does the A-twist mean? I'm going to replace L^2 of the space of flat connections with just the cohomology, maybe I'd be careful, maybe it should be homology, but let me, cohomology of this space of connections. So I'm keeping the space the same, or if you'd like you can think of C^× connections, that won't change the topology. I look at the space of U(1) connections on M, and now I take its cohomology.

**[00:56:36–00:57:11]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

So first of all, that kills off this vector. This vector space goes away. And what do I have? I have cohomology of a torus. That's some little exterior algebra. Then I have cohomology of this lattice. Lattice is discrete, so it's just functions on the lattice. Looks like Fourier series. What does the B-twist do? The B-twist does, I look at now, holomorphic functions, or if you call it Dolbeault cohomology, it's holomorphic functions.

**[00:57:11–00:57:41]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

On the space of flat C^× connections. So I've replaced my U(1) by C^×, and now I'm only looking at flat connections, but instead of looking at L^2, I'm looking at holomorphic functions on it, or Dolbeault cohomology. Now you say, how does that possibly lie up here? The main, let's not worry about all the details, the main contribution was functions on a lattice. I had like a group algebra of this lattice. This guy, flat C^× connections,

**[00:57:41–00:58:11]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

That's, you know, H^1 of M C^×. That looks like C^× to, what is it, the first Betti number. So it's a torus. It's a complex torus. And holomorphic functions on a complex torus are given by the Laurent polynomial. This is a bunch of copies. This looks like C of ZZ inverse to some power, the first Betti number. And so does this thing.

**[00:58:13–00:58:42]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

Again, I have Poincaré duality, b_2 equals b_1. So functions on a lattice look like polynomial functions on a torus. So that's my A side, that's my A theory, that's my B theory. So, you know, the topology of space of connections matches the algebraic geometry of space of flat connections. So that's why this is called electric-magnetic duality. In the Abelian case, in ordinary manifolds, this really is the symmetry of Maxwell theory.

**[00:58:42–00:59:13]** §7 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化 · 例

But it's kind of been twisted in a way where it's less recognizable. So on one side, you're only going to see magnetic phenomena. This is the magnetic flux. On one side, you're only going to see electric phenomena. So it's like a piece of the full puzzle. So that's the thing we're trying to generalize. So first of all, there's a generalization of these two non-abelian groups. That's the Kapustin-Witten S duality. And then we're studying it for other what would be three-manifolds.


## §8 收尾与提问：一般群、超凯勒对称性与后续课程

**[00:59:14–00:59:44]** §8 收尾与提问：一般群、超凯勒对称性与后续课程 · qa

I'm not sure when, I'm supposed to stop soon, right? Two minutes, yeah. So, okay, so what I want to do next, I obviously don't have time to start a new topic, so I've just basically been focusing on what the vector spaces attached to three-manifolds are. What I want to do next is talk about the categories attached to two-manifolds. This is going to be the local Langlands correspondence, and I'll explain the structure of the defects of every dimension, and they'll line up with things like Hecke operators and ramification.

**[00:59:44–00:59:56]** §8 收尾与提问：一般群、超凯勒对称性与后续课程 · qa

And all kinds of other things. And then the final lecture on Friday is going to be about boundary conditions in this four-dimensional field theory, which is going to relate to the relative Langlands programs. So I'll stop there.

**[01:00:04–01:00:37]** §8 收尾与提问：一般群、超凯勒对称性与后续课程 · qa

Are there more questions? Sorry, David. So just to reconcile this U(1) picture with the case of general G. So I guess the question was whether in the general case you expect some universal objects sitting above those A and B side for which they are like obtained by some symmetry breaking or something like that. Okay, so there definitely is in the Geometric Langlands, what to say, in the setting of Honest Manifolds, or if you like, forget about that, in the Geometric Langlands Program,

**[01:00:37–01:01:06]** §8 收尾与提问：一般群、超凯勒对称性与后续课程 · qa

The Geometric Langlands Program is originally formulated as non-symmetric, but it has an extra parameter that you can add, as Daniel was asking about. It has a version which is completely symmetric. So there you have a completely symmetric story, and both of them study, so to speak, the same hyper-Kähler manifold, which is roughly the cotangent bundle of the space of G bundles, and roughly the cotangent bundle of the space of G dual bundles, and it relates sort of the same questions in a symmetric way.

**[01:01:06–01:01:37]** §8 收尾与提问：一般群、超凯勒对称性与后续课程 · qa

So the Kapustin-Witten picture, one of the great things about it is it's completely symmetric on the two sides, except that I've done one measurement on one side and another measurement on the other side, but I can flip them around or I can add some parameters where it becomes completely the same. In the arithmetic situation, I don't have any reason to think that there's any symmetric version.

**[01:01:37–01:02:05]** §8 收尾与提问：一般群、超凯勒对称性与后续课程 · qa

You know, they have some common origin at the top, right? So you're saying in the Kapustin-Witten theory that there is also a guy sitting on top. Kapustin-Witten studied a single quantum field theory, which is four-dimensional N equals four super Yang-Mills field theory. So the particular four-dimensional quantum field theory, and I guess I want to think, again, this is very, very loose, but the full quantum field theory is like studying all of L^2. I mean, well, in this case, it literally is.

**[01:02:05–01:02:30]** §8 收尾与提问：一般群、超凯勒对称性与后续课程 · qa

So then they, and there's a very famous conjecture in physics, which is electric-magnetic S-duality. It's really a conjecture in the non-abelian setting. In the abelian setting, you could just write it down. Non-abelian setting, you can deduce it from M-theory or, you know, there's, you can bring, deduce it from other things, but it's not something you can really directly verify. But there's this S-duality conjecture on the level of the full physical theory. But now being supersymmetric means there's a whole lot of differentials floating around.

**[01:02:30–01:03:09]** §8 收尾与提问：一般群、超凯勒对称性与后续课程 · qa

There's some super algebra acting, has some odd elements squaring to zero. So you can turn one of them on, pass the cohomology of one of them. That corresponds to turning on another one on the other side. But the one that corresponds to this A, this topological measurement, corresponds to one that's a kind of double, like a de Rham-type differential and a Dolbeault-type differential get exchanged. So you've broken the symmetry by doing this topological twist. So in that story, everything is completely symmetric. Yeah, I mean, in arithmetic, all, you know, absolutely no reason to think that, but. Zoom audience.

**[01:03:09–01:03:13]** §8 收尾与提问：一般群、超凯勒对称性与后续课程 · qa

No questions from you. So let's thank David again.
