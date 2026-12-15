# Nick Sheridan, IAS 2013, Lectures on Homological Mirror Symmetry · 第 3 讲（3/11）— 英文转写

全讲时长 01:25:26（5126 s）；本文件覆盖 00:00:16–01:25:21。
英文为 faster-whisper large-v3 转写 + `BLK-003_p03_fixes.tsv` 纠错后的结果，
口语未做书面化改写。本课程为黑板讲座，无讲义页，故源码 `page`/`anchor` 留空，
`section` 指向 `notes_map.md` 的课程大纲；逐块元数据见 `alignment.jsonl`。


## §1 开场：闭弦不变量与 operad

**[00:00:16–00:02:08]** §1 开场：闭弦不变量与 operad · 引子

So today I'm going to talk about still these closed string invariants and operads. Okay, so last time we set up Gromov-Witten invariants. So we had one of these symplectic manifolds and given a choice of almost complex structure J, we defined moduli spaces of pseudo-holomorphic curves in homology class beta with K marked points on them, genus G. There was an evaluation map at those K marked points into the Kth product of M and there was also a map S down to M bar GK which remembers

**[00:02:08–00:03:47]** §1 开场：闭弦不变量与 operad · 引子

what the complex structure on our genus G Riemann surface was. Forgets about the map. Given these, so this is a moduli space of maps from a Riemann surface into M. This one here forgets the map. It only remembers, this is M bar GK is complex. So genus G Riemann surfaces, so this is a genus G surface together with a complex structure and K marked points up to equivalence. Sorry, the what? Yes. Yeah, exactly. And we use these spaces of maps into M to define Gromov-Witten invariants.


## §2 Gromov-Witten 不变量的上同调定义

**[00:03:48–00:06:04]** §2 Gromov-Witten 不变量的上同调定义 · 正文

which are maps from cohomology of m bar g k tensor k copies of the cohomology of our manifold with coefficients yes sorry k copies the cohomology of our manifold with coefficients in this Novikov ring which was designed to take into account the energies of our holomorphic curves into this Novikov ring. So these were morally defined by integrating over this moduli space. Pullback of the class psi, coming from here, together with the pullback by the evaluation map of our cohomology classes on M. And we should think about these if...

**[00:06:06–00:08:13]** §2 Gromov-Witten 不变量的上同调定义 · 正文

Psi is Poincaré dual to some class capital S, so this is some cycle in m bar g k, and these alpha i Poincaré dual to cycles c i, then i g k of this Gromov-Witten invariant should be thought of the number of J-holomorphic curves mapping into M, sending the K-marked points onto these cycles C, I, and with domain constrained to line S. Okay? So, right, is it, so is that clear? So this, in words, is

**[00:08:14–00:08:42]** §2 Gromov-Witten 不变量的上同调定义 · 正文

sort of the Poincaré dual picture to this idea of pulling things back to the moduli space and integrating them. If you work with cycles and instead of wedging you have intersection, then you're looking at J-holomorphic curves, I should say with K-marked points, and you restrict each of those K-marked points, Z1 through ZK, to lie on the cycle.

**[00:08:42–00:10:41]** §2 Gromov-Witten 不变量的上同调定义 · 正文

the cycles C1 through CK, and then you have an additional restriction that the domain, the complex structure and arrangement of K-marked points on sigma G, has to lie in this cycle S, which is a cycle in M-bar GK. So these maps, IGK, are compatible with the recursive structure of the Deligne-Mumford compactification of MGK which is to say if you have for example a map like let's give them both genus you have a map MG1 K1 plus 1 MG2 K2 plus 1 into M bar


## §3 模空间的递归结构与粘合映射

**[00:10:41–00:12:26]** §3 模空间的递归结构与粘合映射 · 正文

G1 plus G2, K1 plus K2, just K1 plus K2. So these induce maps between the cohomologies of these spaces and these maps are compatible with that. There's also the map which takes two marked points and identifies them. So this is a map from... M-bar G, K plus 2, to M-bar G plus 1, K, and similarly these maps should be compatible with these. These two marked points got glued together. K1 plus 1, K2 plus 1, and then you lose these two guys. Okay, no problem. Sorry. There are four.

**[00:12:27–00:13:28]** §3 模空间的递归结构与粘合映射 · 正文

Well, this is not a marked point on our moduli space. This is a node in our nodal Riemann curve. Yes, that's the point where these two guys are connected now. Yes. In both pictures, you have two marked points, and they turn into a node, and they're not marked points anymore.

**[00:13:32–00:14:30]** §3 模空间的递归结构与粘合映射 · 正文

these conditions I called okay the rest of the talk is going to be about restricting to genus zero where things are simpler and then I'm going to write them out explicitly what more explicitly you want me to write up I mean okay so let's call this one okay like this so so there's a map F star


## §4 亏格零限制与 I~ 运算的引入

**[00:15:00–00:18:39]** §4 亏格零限制与 I~ 运算的引入 · 正文

like this, just defined from this map here, pulled back by that map, and we require that, this is going to turn a little bit ugly, sorry, actually, I think it's really going to be more transparent what the formula means if I do it in the genus zero case in the formulation I'm going to do later, so let me do that immediately. This one requires choosing a basis for your space to write it out correctly. So let me instead say, so restricting to G equals zero and using Poincaré duality to turn one of the K marked points into an output, we define, so let's call these I tilde. Yes, sorry.

**[00:19:03–00:20:52]** §4 亏格零限制与 I~ 运算的引入 · 正文

So, in these maps, I, G, K, we're Poincaré dualizing in the cohomology of this space. We're also Poincaré dualizing one of these copies and moving it to the other side. And in this formulation, this compatibility becomes easier to say what it means. So... explicitly yes okay I'm going to write out the relationship between I tilde and IGK so we define the Poincaré pairing of this map I tilde K to be the previous I zero K plus one of Poincaré dual

**[00:20:53–00:22:18]** §4 亏格零限制与 I~ 运算的引入 · 正文

cohomology class to this S and then this one goes back inside as an input okay possibly I should have just introduced these and forgot about higher genus from the start of this talk because these are the main things we're going to be talking about from now on these maps and you're asking this extra condition that your target space is so nice and moduli spaces are so nice that they actually generate all these cycles I. Well, if you had these cycles I or the motives I, you could write down these operations on cohomology anyway. And I guess you're saying that usually you would get these operations in cohomology and you want to have cycles underlying. But that's really just... Right.


## §5 I~ 运算的相容性公式

**[00:22:26–00:23:17]** §5 I~ 运算的相容性公式 · 正文

Yeah, I mean, I guess I am writing it as, I mean, you know, writing this stuff as motivation and, I mean, but perhaps it was more confusing than motivating. Well, okay, so, sorry if this ended up being more confusing than it should have been. Yep, yep, the coarse moduli space. Yes, the underlying, the...

**[00:23:17–00:25:27]** §5 I~ 运算的相容性公式 · 正文

the easiest underlying logical space yes so the compatibility means so because I'm restricting to genus zero I don't have to say about this one just say what this one means so compatibility means I tilde so alright maybe I should write in more things here so you have alright let me finish writing

**[00:25:44–00:27:15]** §5 I~ 运算的相容性公式 · 正文

So we have homology classes S1 and S2. These live in homology of m bar 0, k1 plus 1. S2 in the homology of m bar 0, k2 plus 1. So S2 is what we need to define one of the I tilde k2 operations. S1 is what we need to define an I tilde K1 operation. And now we have K1 plus K2 minus 1 cohomology classes in here. And in here we have the same, but I here, sorry, that should be I plus 1 up to alpha I plus K2. So we have these.

**[00:27:17–00:28:01]** §5 I~ 运算的相容性公式 · 正文

Yes, there's a comma here. So we have k1 plus k2 minus 1, total things here, and starting at some i, the middle k2 have been input inside this i tilde k2. So there's one of these equations for every i, and i tells you where to glue on your, where to make your node.

**[00:28:01–00:29:21]** §5 I~ 运算的相容性公式 · 正文

in that operation that I called F over there. So, say you've got some, so this would be K2, K2 marked points, and then one outgoing marked point, which is the one we Poincaré dualized up there. This is the one with K1 marked points, of which the i-th is the one that we're going to glue on here. Okay, so...

**[00:29:22–00:29:58]** §5 I~ 运算的相容性公式 · 正文

So there is an equation like this for every I, where I tells you at which of these marked points on the guy with K1 marked points, you glue on this sphere with K2 marked points. So we now made this choice of one marked point on each Riemann surface, which is designated as the output for this operation I tilde.

**[00:30:02–00:31:00]** §5 I~ 运算的相容性公式 · 正文

So that is, this is, it's going to turn into an operad type operation, but it's, well, really it should be the homology of this map between moduli spaces. Very unsymmetrical. Yes, yes, it's not symmetrical between S1 and S2. Yes, that's right. Does anyone need to ask questions? I feel like that's...


## §6 相容性的几何理解与向 operad 过渡

**[00:31:01–00:31:40]** §6 相容性的几何理解与向 operad 过渡 · 正文

I feel like I've confused people. The only thing is that you can formulate compatibility conditions like that in higher genus, but you'll also have to do this one. It'll just get a bit more combinatorially complicated. But there's no reason you have to do genus zero. It's just algebraically simpler to package the structure you get out.

**[00:31:59–00:33:19]** §6 相容性的几何理解与向 operad 过渡 · 正文

okay so this it's supposed to be well I mean as we talked about last time it's you know there are many technical details that go into defining this but if everything works if you can honestly make sense of this picture then it's meant to be obvious and the reason is is basically that If you have some cycle S1 in the space of possible domains on this guy, some cycle S2 on the space of possible domains on this guy, you push forward to get some possible cycle domains on this guy, and counting these guys individually together with this Poincaré duality

**[00:33:19–00:34:05]** §6 相容性的几何理解与向 operad 过渡 · 正文

that kind of means, you know, the Poincaré duality we're doing means, you know, we dualize this one, so it's equivalent to taking the moduli space of these two separately such that these two points coincide, which is the same as this moduli space. All right, well, okay, I guess I... Sorry if this has not been a illuminating way. I was trying to skate over this...

**[00:34:05–00:36:43]** §6 相容性的几何理解与向 operad 过渡 · 正文

closed string stuff to give you an idea of what structures you get before we move on to the open string stuff. Sorry if it's not working very well. So this fits nicely into the algebraic framework of operads. So a non-unital, non-symmetric operad of vector spaces consists of a collection of vector spaces which we'll call P of M, all M greater than or equal to zero, together with composition maps which are maps O, circle I, from Pn, Pn to P,


## §7 非对称非幺 operad 的定义

**[00:36:43–00:41:03]** §7 非对称非幺 operad 的定义 · 定义

M plus N minus 1. Sorry? Yes. So for I equals 1 up to M. Yes. Okay. I'm putting the conditions on these. Yeah. Okay. So you should think about these maps as somehow P of M sort of being a... a space of factories with M inputs and one output and OI as putting the output of the factory with N inputs into the i-th position, the i-th input of P of M and then this compatibility should be saying that this insertion operation is associative so this is

**[00:41:05–00:44:00]** §7 非对称非幺 operad 的定义 · 定义

insertion in which position? i-th position and this must be insertion in the i plus a position so the okay okay okay you should think this one is so you should think of these Okay, so as Ralph said, there's, right, I was originally just going to draw a picture like this, but then since I tried to draw a picture there, I thought I should write this out more, but there's a series of these ones, yes, and this one, there are various cases, yes, but what the various versions of these compatibility conditions say is that

**[00:44:01–00:44:49]** §7 非对称非幺 operad 的定义 · 定义

There's only one operation that looks like this. If you first insert P into N, then into M, then it's the same as if you first insert N into M, and then insert P somewhere in these inputs. Then there are no operations and no compatibility to check. Yeah, so I'm doing the simplest case where we don't have extra conditions about what...

**[00:44:49–00:45:55]** §7 非对称非幺 operad 的定义 · 定义

P of zero is and other compatibilities between these operations. This is the simplest. So you're inserting P of n into the i-th input of P of m. So I guess when we, for me at least, when we try to make the connection with geometry and with these maps that we've defined here.

**[00:45:56–00:47:30]** §7 非对称非幺 operad 的定义 · 定义

Yeah, it's easier to see, okay, you're only doing one gluing at a time. Yes, so the next... Oh, this one up here, yes, that should be a J-1. Yes, sorry. So, what are operads for?

**[00:47:45–00:48:57]** §7 非对称非幺 operad 的定义 · 定义

So an algebra, yeah, I guess it's I plus J, but it's I plus J. Yes, the, okay. So this one, yes, there are three possible diagrams. This one could come to the left, it could come to the right, and all of those three diagrams that you would get like this have to commute.

**[00:48:59–00:53:31]** §7 非对称非幺 operad 的定义 · 定义

So you would also get a diagram that would look like this, like this. And this one also should be well-defined. No, you're not permuting the factors at all. They always stay in the same order. Yes, yes, you are. I mean, for... Right. The second diagram. So I was going to say what an algebra is and what an algebra over an operad is and give the example of associative algebras because I think that shows you what they're for. So what operads are for is therefore defining...


## §8 operad 上的代数：结合与 Lie 例子

**[00:53:31–00:54:44]** §8 operad 上的代数：结合与 Lie 例子 · 正文

In the same way that you can define a module over a ring, you can define an algebra over an operad. So examples, so one example of an operad is the associative operad, which just has a one-dimensional vector space for every m, and these composition by i guys are all just identity maps.

**[00:54:46–00:56:50]** §8 operad 上的代数：结合与 Lie 例子 · 正文

Sorry? No. Okay, but with the definition that I've given for non-unital, non-symmetric, exactly, it's non-symmetric, so it's, okay, this is correct. Yes, this is, this is what associative algebras are. So, so what this, so, you know, okay, all right, maybe, so maybe, Yeah, non-unital, non-sigma version, non-symmetric version, the associative operad. So what this is, I mean, what operads are for, I mean, what you should think of an operad as is as an algebraic structure. So there's also a version of the, you know, there's also an operad which does now really have to be symmetric.

**[00:56:50–00:57:32]** §8 operad 上的代数：结合与 Lie 例子 · 正文

which is the Lie operad, and algebras over the Lie operad are the same thing as Lie algebras. So, all these... That's right, but if you want to define an algebraic structure, I mean, you know, for the, you know, what's a Lie algebra? It has this bracket, satisfies one relation, which is the Jacobi relation, and then there's...

**[00:57:32–00:59:00]** §8 operad 上的代数：结合与 Lie 例子 · 正文

You know, one could imagine, you know, because we're, I don't know what the definition is, sorry, I don't know, I mean, exactly what it, you know, I don't know if there's a notion of no theory in operad, but for example with, I mean, we're going to see, we're going to be seeing that the algebraic structures we get out of things like Gromov-Witten invariants, naturally have the structure of operads over algebras over you know various operads but I guess in all cases that we'll look at there'll be a few low order operations that you need to worry about for this one there are there are going to be higher order infinitely many higher order things


## §9 为何需要 operad：高阶运算与自由代数

**[00:59:00–00:59:31]** §9 为何需要 operad：高阶运算与自由代数 · 正文

still satisfying some compatibility, we'll be able to condense that down into a manageable amount of structure as well. But, I mean, when we get on to open string homological mirror symmetry, then the operad we'll be looking at, very crucially, you have to keep track of all the higher order operations, all these spaces, P of M, and their compatibilities. So it's not that you can just condense it down into something.

**[00:59:31–00:59:56]** §9 为何需要 operad：高阶运算与自由代数 · 正文

finite. Sorry, you had a question? Okay, so, well, one has to...

**[01:00:04–01:00:31]** §9 为何需要 operad：高阶运算与自由代数 · 正文

that can't be what operates before because I mean this is one thing that you don't want to frame it like this but if you have this operad so say you have a type of algebra like the associative algebra you ask what's the structure but you say you have a multiplication and it satisfies one equation right and so this is that's all there is to it and he's basically saying that you have one multiplication that's the thing in P2 and it satisfies one equation you get that in P3 by taking P2 times P2 and one in two variables

**[01:00:31–01:00:57]** §9 为何需要 operad：高阶运算与自由代数 · 正文

Now, it could happen in any algebra that's sort of similar, you also only have one operation. These are the simple ones you were asking about, where basically you have just finitely many operations and finitely many equations. And here, it gets very complicated because you have infinitely many operations. They're parametrized by G and N from the M-G-N bar. Actually, they're parametrized by the whole homology or cohomology of these moduli. So each cohomology class will get one operation. So this is a lot of operations.

**[01:00:57–01:01:20]** §9 为何需要 operad：高阶运算与自由代数 · 正文

and how they fit together in all these operations and all the relations they satisfy. This is encoded in this operadic gadget. Okay, and then you can ask, well, do I have something, like, before I said you have a multiplication, so what's associated with algebra is something that has this multiplication, that has this operation. And here an algebra or an operad is saying, well, I have all these operations and I want to implement them on some object.

**[01:01:20–01:01:48]** §9 为何需要 operad：高阶运算与自由代数 · 正文

So that's why it's called an algebra of an operad. So you have all of these correlations, all these higher Gromov-Witten invariants, they give you one for each homology class, you'll get one of these operations, and they have to fit together according to the equations you wrote down there, the pullback equations. And it's really hard to keep track of all of these things, and then it becomes natural actually to have the operad around. The associative algebra, of course, you just write down the definition, you don't want to say...

**[01:01:48–01:02:16]** §9 为何需要 operad：高阶运算与自由代数 · 正文

It's a... Actually, you sometimes want to do that. If you want to say what the associates of the algebra have to do with the algebra, for instance, that's hard to say unless you use operads. But, in general, you can just write down the definition. But here you can write down the definition as well, but it's much more natural, actually, to go one step back and separate out what type of operations they have and what kind of equations these operations satisfy. Because that's independent of the target space then, right?

**[01:02:16–01:02:45]** §9 为何需要 operad：高阶运算与自由代数 · 正文

That's the joke. This is independent of that. So these operations depend on the structure of moduli spaces. They don't depend on the n yet. And so if this algebra comes in when you put in n, then you get all these realizations. And so they'll have to satisfy all these equations to make this actually easier if you put in the specific n, but to know all the equations you just put in moduli spaces. I don't know if that helps. Okay, not after that. Maybe just a little time. Sorry. If you take the free algebra on n elements, that's pn for the algebra.

**[01:02:45–01:03:47]** §9 为何需要 operad：高阶运算与自由代数 · 正文

right so I guess I wanted to you know do explain why algebra is over this operad associative algebras I mean Ralph just explained it in words but so so so why is this

**[01:03:53–01:06:10]** §9 为何需要 operad：高阶运算与自由代数 · 正文

we have this Phi 2 from P2 which is just K to Hom from V tensor 2 into V Phi 2 of the identity is the algebra product and we have Phi 2 of 1 so this is the same thing as this by our rule about this compatibility of these circle I operations with insertion of things inside operations and then this is the same as insertion in the second place just because you know we we defined the P of three to be one dimensional so the two

**[01:06:10–01:07:29]** §9 为何需要 operad：高阶运算与自由代数 · 正文

with all identity maps. So, insertion in the first place is the same as insertion in the second place is the same as just one. And then, of course, this is the same as, the same as, okay? So, that's what it means, you know, that's how you see that the structure of the operad tells you how all the higher, all the ways of composing your algebra operations are compatible.

**[01:07:29–01:08:05]** §9 为何需要 operad：高阶运算与自由代数 · 正文

I mean, yes, what it's really saying, since it's one-dimensional in all variables, what it's saying is if you start with a string of M elements of your algebra and multiply them in whatever order you like, you always end up with the same answer. So, this is familiar for me. There's only one way of composing M things in an associative algebra.

**[01:08:05–01:08:47]** §9 为何需要 operad：高阶运算与自由代数 · 正文

given their order. So you also have the Lie operad, which is less trivial, but maybe I should make sure I get to saying what relation this has to Gromov-Witten invariants. Sorry? No, well, I was saying I was going to do it. No, I'm not, because I'm worried I won't finish the...

**[01:08:47–01:10:31]** §9 为何需要 operad：高阶运算与自由代数 · 正文

The interesting Ralph's left. But, I mean, well, there's certainly a kind of Peter May is a big exponent of them. I don't know if he invented them. Yes? Lambda zero coefficient? Yeah, we should work with lambda zero coefficients. Yeah. I mean, but it's, I mean, it's...

**[01:10:31–01:12:31]** §9 为何需要 operad：高阶运算与自由代数 · 正文

It doesn't change drastically what it means to be. One can also define this operad over Q or whatever coefficient ring or field you want to define homology over. It would still have a definition like this. So we're going to do exactly what we had in the second definition of the, algebraic packaging of genus zero Gromov-Witten invariants, where we have this map taking two possibly nodal genus zero curves with K plus one marked points and L plus one marked points, one of which is distinguished as an output, together with a choice of I, and then we glue this guy on at that point I.


## §10 亏格零 GW 不变量构成 operad 代数

**[01:12:31–01:15:32]** §10 亏格零 GW 不变量构成 operad 代数 · 定理

and we get a new nodal genus zero curve in this guy here. Yeah, I think it's K plus L minus one. So we've lost this marked point. No, wait. Yes. Yeah, K plus L. Does that make sense? We've lost two marked points, which were the input I and the output marked point here, which got glued together to make a node. Okay. So, here we are so people can see. Okay. So finally, that original statement we had about genus zero, Gromov-Witten invariants giving us various algebraic maps on the cohomology of our manifold M can be said concisely as

**[01:15:32–01:16:13]** §10 亏格零 GW 不变量构成 operad 代数 · 定理

giving the structure of an algebra over the operad, which is the homology of the Deligne-Mumford compactification of genus zero Riemann surfaces with K plus one marked points, where these composition maps are defined like this, that go into the definition of the operad. So here's one corollary.

**[01:16:17–01:17:32]** §10 亏格零 GW 不变量构成 operad 代数 · 定理

Note, there's a morphism of operads like this, from the associative operad that we defined above, which is just the ground field or ground ring in each degree, greater than or equal to two, and we just take this to send each of those guys into the point class in the homology of m bar zero k plus one.

**[01:17:32–01:18:40]** §10 亏格零 GW 不变量构成 operad 代数 · 定理

so of course this is just one-dimensional vector space so there's an obvious map like this so corollary from this structure of an algebra over this operad homology of m bar zero k plus one cohomology of m is equipped with the structure of an associative algebra and this is

**[01:18:47–01:20:04]** §10 亏格零 GW 不变量构成 operad 代数 · 定理

quantum cohomology algebra that we saw right at the end last time so you know this looks like it's a sort of some sort of easy consequence but this this statement that you know the statement that this quantum cohomology algebra is actually associative but the I mean we didn't prove that last time and it has geometric content so so the proof of associativity so this


## §11 量子上同调结合性的几何证明

**[01:20:14–01:21:35]** §11 量子上同调结合性的几何证明 · 正文

So using this description of the quantum cohomology algebra that I gave last time as quantum cup product of alpha and beta is the cycle swept out by the third marked point on a holomorphic sphere when two of them are constrained to lie on cycles, Poincaré dual to alpha and beta. That means quantum cup product of alpha with beta, quantum cup product with gamma is The cycle swept out by this point down here, where these three points are constrained to lie on cycles, Poincaré dual to alpha, beta, and gamma. Whereas the other order we could do the quantum cup product, we're trying to prove associativity, would look like this. And, you know, these are different configurations to count.

**[01:21:35–01:22:31]** §11 量子上同调结合性的几何证明 · 正文

So it's non-trivial that they end up being the same. And the reason is because M bar zero four is isomorphic to just CP1. And these two configurations correspond to two of the nodal curves in this CP1. So it's CP1 with three divisors on it. And what we're saying is...

**[01:22:31–01:23:01]** §11 量子上同调结合性的几何证明 · 正文

This part of the, this side of the equation corresponds to the Gromov-Witten invariant you get by looking at this nodal curve in m bar zero four, that point class. Whereas this one here corresponds to that point class. And they're homologous, so they define the same operation on quantum cohomology. Or even more explicitly,

**[01:23:13–01:23:52]** §11 量子上同调结合性的几何证明 · 正文

you can define a moduli space which interpolates between them by choosing a path between these two points in m bar zero four and then looking at the moduli space of genus zero j-holomorphic curves that look like that where beta moves on this path connecting this marked point with this marked point so this is a this sweeps out some cycle

**[01:23:59–01:24:44]** §11 量子上同调结合性的几何证明 · 正文

whose boundary is the difference between the two terms in the associativity equation. Okay? So, saying that genus zero Gromov-Witten invariants equip the cohomology with the structure of an algebra over this operad, you know, really has geometric content. It's expressing a bunch of things that are not obvious about moduli spaces.


## §12 补充结构定理与致谢

**[01:24:45–01:25:14]** §12 补充结构定理与致谢 · 题外

We also have various theorems about exactly how much structure is contained in the statement that something is an algebra over this operad. It's actually equivalent to giving all the operations corresponding to fundamental classes of these guys. So that's some theorem about what the homology of Deligne-Mumford compactifications of genus zero Riemann surfaces look like.

**[01:25:14–01:25:21]** §12 补充结构定理与致谢 · 题外

but I guess I'm out of time and I should let people go to Ralph's after-hours conversation, so thank you.
