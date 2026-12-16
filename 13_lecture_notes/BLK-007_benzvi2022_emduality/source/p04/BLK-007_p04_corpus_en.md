# David Ben-Zvi, INI 2022, The Langlands Program as Electric-Magnetic Duality · 第 4 讲（4/4）— 英文转写

全讲时长 01:15:40（4540 s）；本文件覆盖 00:00:00–01:15:40。
英文为 faster-whisper large-v3 转写 + `BLK-007_p04_fixes.tsv` 纠错后的结果，
口语未做书面化改写。本课程为黑板讲座，无讲义页，故源码 `page`/`anchor` 留空，
`section` 指向 `notes_map.md` 的课程大纲；逐块元数据见 `alignment.jsonl`。


## §1 开场：从各维缺陷到余维一缺陷

**[00:00:00–00:01:06]** §1 开场：从各维缺陷到余维一缺陷 · 引子

Thank you very much. I guess maybe my job is the last speaker, but I wanted to thank the organizers for, I think, what's been a really inspiring workshop. I've seen a lot of connections, a lot of beautiful ideas, so thank you very much. Let me remind you last time we started talking about, we had this kind of picture, we have these two different theories. There's a kind of an automorphic theory and a Galois or spectral theory. This was kind of automorphic and this was maybe the spectral side or the Galois side in the Langlands program.

**[00:01:06–00:01:35]** §1 开场：从各维缺陷到余维一缺陷 · 引子

This had to do with algebraic geometry. This had to do with topology. This, in physics, this kind of picked out magnetic phenomena, and this kind of picked out sort of electric phenomena. And what we started talking about last time was going through defects of different dimensions and seeing what their effect was. There wasn't a whole lot in dimension zero. Gauge theories don't tend to have a lot of local operators, so these were kind of a little hard to

**[00:01:35–00:02:01]** §1 开场：从各维缺陷到余维一缺陷 · 引子

To find the manifestations that are there. But dimension one, these are these line operators, and these had to do with, this is kind of the most important part of this subject, and this had to do with creating a magnetic monopole, or measuring the holonomy of a connection. These are the basic operators that appeared, and these corresponded to the most important things here, which are the Hecke operators and the kind of trace functions.

**[00:02:01–00:02:17]** §1 开场：从各维缺陷到余维一缺陷 · 引子

So this is somehow the core that keeps this going. I talked a little bit in dimension two, these surface defects, and I said these surface operators, and these had to do with ramification in the Langlands Program. This had to do with putting level structures.

**[00:02:17–00:02:44]** §1 开场：从各维缺陷到余维一缺陷 · 引子

I forgot to give the physics example, you know, what Faraday would say, which is the picture of a solenoid. So a natural example of a surface defect in electric magnetism is a solenoid. That's something that has extended, one-dimensional extension, you wrap an electric wire, I actually don't know my physics, my electromagnetism, but you wrap a coil of wire, and this extends one-dimensional in space and one-dimensional in time. So that's a typical two-dimensional defect.

**[00:02:45–00:03:41]** §1 开场：从各维缺陷到余维一缺陷 · 引子

In electromagnetism. But what I wanted to talk about today was co-dimension one or dimension three defects in this theory and what do they mean for the Langlands Program. And so let me just start a little bit in the point of view of field theory. You can think about when we're talking about co-dimension one, The natural, you know, so here's a kind of a picture of a co-dimension one defect, so in spacetime. So you can imagine you have a quantum field theory going on in spacetime, and then there's something happening in some co-dimension one submanifold. So that's a kind of very extreme kind of defect. What you really naturally want to do is start to think about


## §2 场的界面、边界条件与 Langlands 函子性

**[00:03:41–00:04:06]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

It's easier to start thinking actually about interfaces where you have two different quantum field theories on the two different sides. So something in co-dimension one can separate. You can have a case where it separates a manifold into two parts. And you can imagine studying in quantum field theory interfaces between two different field theories of the same dimension. So here I have a green theory and I have a yellow theory.

**[00:04:06–00:04:36]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

And I have the green theory makes sense on any manifold. Yellow theory makes sense on any manifold. But then I can try to talk about a notion of an interface between the theories, which is evaluating the theory on kind of bipartite manifolds. I have the green parts and the yellow parts, and they might talk to each other. So that's a notion of an interface in topological field theory. And this is, so interfaces are the natural, kind of the natural class of morphisms, natural idea of morphisms.

**[00:04:36–00:05:05]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

Morphisms between quantum field theories. Here, specifically, I'm talking about topological field theories. So an interface will be, so in particular, an interface will be something that I can define on, you know, arbitrary geometry of this. That's why I said a defect. It's something I can put on an arbitrary dimension, could mention one thing, but in particular, if I have my favorite, say, for example, three-manifold, I can imagine putting the,

**[00:05:05–00:05:33]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

Having my three-manifold cross an interval, then putting some interesting interface, and then putting my yellow theory on this three-manifold. So in other words, studying the geometry of just an interval. Manifold, so I take an M, cross an interval, at halftime I put in a defect. And so this kind of picture means that this theory gives me a map from kind of the...

**[00:05:33–00:06:01]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

So the green theory on M, this defines a morphism from the green theory on M to the yellow theory on M. So that's kind of the data you get for what you might think, what is the morphism of field theories? The kind of thing you'd want a morphism of field theories to do in particular would be for any manifold, you know, any one, two, three manifold, whatever I attach to the green theory on M should give a map to the yellow theory on M and vice versa.

**[00:06:01–00:06:30]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

I'm not being careful about orientations. So that's the data of an interface. It's the natural notion of morphism in field theories. So in the Langlands program, you can imagine that, so suppose I have this theory. This A_G is supposed to be equivalent to B_{G^∨}.

**[00:06:30–00:06:57]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

Whatever kind of interfaces I can talk about here should correspond to interfaces also known as domain walls. These quote-unmentioned defects should correspond on the two sides. If you have an equivalent of field theories, anything I can do here should correspond to something I can do here. And so this electric-magnetic duality for interfaces, a special case of it in some sense, includes the case of things like Langlands functoriality.

**[00:06:57–00:07:28]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

So the idea of Langlands functoriality, as Sol explained, comes from a special case here. Again, when I say this, of course, I'm not claiming I understand Langlands functoriality, right? Like this proves, you know, this is just a way of putting it in a box, right? But what is Langlands functoriality about? I had a map. I had a homomorphism of dual groups. Oh, I'm not supposed to be writing here. Well, okay. Suppose I had a homomorphism of algebraic groups.

**[00:07:28–00:07:56]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

Then I can imagine that if you have a homomorphism of algebraic groups, then if I have, say, a Galois representation into H^∨, I can compose it to get a Galois representation into G^∨. And so as a result, if I get the space of Galois representations, which I'm calling this local systems, gets a map to go, there's a natural map on spaces of Galois representations, and you can push forward.

**[00:07:56–00:08:25]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

This gives you an operation between everything we do in the algebraic geometry on one side to the algebraic geometry on the other side. So the idea is that a map of dual groups gives a very special kind of interface. It gives them a way of taking anything I do on this Galois theory for H^∨ to get it mapped to G^∨. So this is an example of an interface.

**[00:08:25–00:08:50]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

It's just a very simple one. It's just coming from a map of groups. Under this duality, this is what's all explained with this idea of functorial lifting. All of a sudden, on the other side of the Langlands correspondence, let's go all the way here, this means that you have the automorphic theory for H. And H, again, H means the dual, I don't know, the dual of this H^∨ I started with.

**[00:08:51–00:09:19]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

And you're supposed to have an operation that goes from the automorphic theory for H to the automorphic theory for G. There's some interface given here. And one way to tell that this can't ever be something super easy is that, you know, these groups, for example, don't need to talk to each other at all. There needn't be any maps between H and G. So this is definitely not something that's given in any obvious way in general, but it includes things like the theory of Eisenstein series. There are cases where you can write it down, but most of the time you can't in any obvious way.

**[00:09:19–00:09:48]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

So this is where Langlands Functoriality might be described here. I'm not giving any insight at all about Langlands Functoriality. I'm just saying where would I put it here. But what I'd like to talk about is a little simpler, maybe, or a little different, which is, let me make my life a little easier. Rather than talking about arbitrary interfaces, the simplest kind of interface

**[00:09:48–00:10:46]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

So this is what a boundary condition is. So I think of a boundary condition. What is a boundary condition? It means that I can take my green theory and I evaluate it now. I extend it to evaluating with manifolds with marked boundary. I have a specific boundary, and I have cool stuff that can happen on the boundary, and I can think of that as a special case that maybe there's secretly something trivial going on here. So what does that mean in terms of morphism? What do I mean by the trivial theory? So this trivial theory is the thing that, for example, to any form, let's say to any

**[00:10:46–00:11:16]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

Three-manifold, it's supposed to attach a vector space. That vector space will just be the vector space C. It's the unit. The trivial theory on a four-manifold, if this made sense, would be one. The trivial theory on a two-manifold would be just the collection of all complex vector spaces. So what does it mean to have a morphism from the trivial theory? So a morphism, and again, I'm not going to be careful about directions. Morphism is to versus from.

**[00:11:16–00:11:45]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

And this will have to do, well, okay. So a morphism to, say, or from, let's say, from a trivial theory, well, what does that mean? That means that I take my field theory, and on every M, I'm supposed to get a map, say, from the trivial theory of M, which on a three-manifold is just the complex numbers. So a C-linear map like this is just an element of this vector space.

**[00:11:47–00:12:15]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

A map from C to a vector space is the same as just giving a vector. I just look at the image of one. Likewise, a map from vect to a category is just giving an object. So when I think of a boundary condition, I'm going to use this kind of, I've used the notation. If I have a field theory, let's say A is my field theory, say AG, I'm going to use notation. I'll call a boundary condition, I'll call an element of that. That's going to be my notation for a boundary condition.

**[00:12:16–00:12:41]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

And the idea is, what a boundary condition does is, in particular, gives you an element of whatever this field theory attaches to any manifold. That's a special case of amorphism. So that's kind of the schematics of what a boundary condition is going to be. Let me point out that this is actually not, in a sense, this is actually not any more special.

**[00:12:42–00:13:12]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

So you can think of the whole theory of interfaces in terms of boundary conditions. Because, I don't know, for example, here's an example in algebra. If I have two associative algebras, A and B, A and B are associative algebras, then you can think about a bimodule, something on which the two algebras act.

**[00:13:12–00:13:42]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

So the bimodule for these algebras, you could think about, okay, this maybe sounds a little silly, but I can look at module for A tensor B up, or I could think about a functor from A modules to B modules with suitable adjectives put in there. Why am I saying this? This is a natural TQFT picture.

**[00:13:42–00:14:14]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

So the TQF2 analog of this is for if I have, you know, Z and W TQFTs, I can think about, you know, so an interface, an interface for Z and W or a boundary condition, boundary conditions for a theory, which I'll call Z if you like tensor, W maybe with an opposite.

**[00:14:14–00:15:12]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

Or amorphisms between Z of anything and W of anything. Maybe I'm saying this in a very complicated way. All I'm trying to do is the following picture. I'm just saying that if you're interested in an interface between green and red, you could just fold that over and think about that as a boundary condition for a kind of a theory, which is Green tensor red. Does the picture make sense? I'm saying I have a plane with something in the middle, just fold it around, and now you have something which has green, a disjoint union red in the interior, and you have a boundary for it. Which is just, again, I'm trying to say in an elaborate way, the theory of Langlands functoriality can be thought of in the language of a special case of a theory of periods, maybe with some extra structure.

**[00:15:12–00:15:45]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

Okay, so that was a long-winded way to kind of say, I'm not going to talk about the general case of neutrality, but in some sense it's sort of encoded in the theory of periods and boundary conditions, which is what I want to explain. Okay, so now, all right, so an example of this, I guess, already appeared in Steve Kudla's talks, where you can think about the theta correspondence.

**[00:15:45–00:16:13]** §2 场的界面、边界条件与 Langlands 函子性 · 定义

You can think about the theta correspondence in a couple of different ways. You can think about it as an operation going between automorphic forms from one group to another in either direction. Or you can think about it given by a single automorphic distribution for the product. You get to choose which way to parse it. And that's the kind of dictionary I'm doing here.


## §3 边界条件的结构；BZSV 纲领与自动量子化

**[00:16:13–00:16:39]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

Let's talk about boundary conditions. So the rest of the talk is going to be about these boundary conditions and what to interpret them in number theory. So again, let me, before I get to the number theory, let's just draw a couple more pictures. So suppose Z is a topological field theory, and let me call it, say, P is a boundary condition.

**[00:16:40–00:17:07]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

What kind of structures does this give you? What does this mean, if you like, structurally? It has, there's kind of, the first thing, I guess I'm kind of repeating myself, the main thing I could do is think about cylinders, evaluate this theory on a cylinder with a boundary, and so this really means that I get an element P of M in Z of M for every manifold M. So for every three-manifold,

**[00:17:07–00:17:40]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

For every three-manifold, if you'd like, I'll get an element in this vector space or a functional on this vector space. I'm not going to be very careful about duality. You get an element in the vector space for any three-manifold. For every two-manifold, I'll get an object P of this two-manifold in some category attached to this two-manifold. But there's a couple more cool pictures you could draw.

**[00:17:41–00:18:13]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

Let me maybe try to spell this out. In the case where Z is my automorphic theory, where do these things, what do these things mean? This means, so here, if I take, so if I take M to correspond to a number field F, that means a boundary condition evaluated in a number field should give a particular element of the space of automorphic forms. Automorphic forms, so there's a particular state in this Hilbert space. I'm getting a particular state in this Hilbert space.

**[00:18:13–00:18:39]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

Or if you'd like to take an inner product with it, it's a functional on-automorphic forms. So a boundary condition is going to be something that gives me a state, a functional on-automorphic forms. It also is going to give me something local. So if I have, again, now I have a local field, let's say like, for example, a finite extension of Q_p, what I'm going to get is

**[00:18:39–00:19:08]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

An object of this category, so in other words that means a representation of the group over this local field. That was in my dictionary, this category is a little bigger than that, but in particular I get a representation this way. So a boundary condition will be a machine, it produces a huge amount of structure, but in particular it will give you a functional on automorphic forms, and it will give you a representation of all these local groups, but there's also a huge amount of compatibilities and structures between them.

**[00:19:09–00:19:38]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

There's a full structure of the field theory relating them. So here's an example of the kind of picture you can draw. If I take a manifold and I excise a bunch of, so here I guess I'm drawing a two-manifold, but maybe you want to think of a three-manifold where I've removed a bunch of knots. So I'm not drawing one direction. So here's my picture like this. So for each, so I think of this as a collection of primes. So I have S is some collection of places.

**[00:19:39–00:20:07]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

Collection of primes, which again is my collection of knots. So this is my S. It's this collection. Finally, my five dots here is S. So what is the operation you'll get from the field theory? I'll get an operation from the tensor product of these local objects, this P of FVs over V and S. Just so you just have to think about what this bordism picture means in the field theory, you'll get a map from this.

**[00:20:07–00:21:04]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

To what my automorphic theory attaches on this, if you like, the field ramified at S. So this is a kind of a bordism picture. It really comes from taking this picture, crossing it with an interval, and coloring the other side. If my boundary condition is red, I just color this picture red. So it's this, anyway. All right, so this is, There's a particular border that you get. It gives you an operator like this. And I'm putting this on the board here. The reason I'm putting this on the board is this should remind you of the theta series. This is exactly what appeared in Steve Kudla's talk. Maybe he didn't fix a finite set of primes. He did them all at once. You get an adelic version. You can imagine doing this for any finite set of points. But this is going to be a version of a theta series operator. So this is just to say that there's

**[00:21:04–00:21:31]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

Giving a boundary condition gives a whole lot of different structures, and they're related in ways, and these ways resonate with things that you already see in the theory of automorphic forms. All right, so, okay, so the idea is that if I could find boundary conditions in theory, I get a whole lot of global and local objects. I also get things in the geometric setting and all these different tiers, if you like, of the Langlands Program, and a whole lot of relations between them.

**[00:21:32–00:22:04]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

And moreover, I should be able to find an electric-magnetic duality. I should be able to find a version of this on the spectral side, on the Galois side, that should match up. So this is the picture. So maybe let me give an executive summary for the rest of the talk. And this is the content of our joint work with Sakellaridis and Venkatesh. So here's an executive summary.

**[00:22:04–00:22:36]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

The work with, this is, I should write their names, and Venkatesh, I'll just call it BZSV for, so that's the executive summary. What I want to propose, what we propose in our paper is that to interpret the relative Langlands Program, as was beautifully introduced in Sol's talk, I want to think of the relative Langlands Program as equal to, or maybe it's contained in,

**[00:22:37–00:23:07]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

The study of this Langlands program in the picture I've described in the presence of boundary conditions. So thinking about the Langlands program in the presence of a boundary condition is a good way of thinking of what the relative Langlands program is doing. And more specifically, I have this automorphic theory, A_G, this spectral Galois theory, B_{G^∨}. I'm going to study boundary conditions, or let me call P_M.

**[00:23:08–00:23:39]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

Here M is nothing to do with my, it's unfortunate I've been using M for three-manifolds. M is going to be something else that I'll talk about. There's something that M is going to label. And boundary conditions for the automorphic theory are going to correspond to boundary conditions for the spectral theory, where these P's is somehow going to encode the theory of periods of automorphic forms. So P is for periods, and this is going to encode the theory of L-functions, by which I really mean special values.

**[00:23:39–00:24:04]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

of L-functions for Galois representations. So what we are proposing is that the way to organize the theory of periods is as the structure, this kind of schematic structure of a boundary condition. The theory of L-functions for Galois representations is secretly also could be encoded in the same way as a boundary condition for the spectral side and the relation between

**[00:24:04–00:24:33]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

When periods are given by equal special values of L-functions, they are organized by electromagnetic duality. So electromagnetic duality will tell you which period should correspond to which L-function. So that's kind of the idea. And the idea is a little more specific. I should tell you what these M and M checks are going to be. I'll spell out. That'll be the rest of the talk.

**[00:24:33–00:25:02]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

Now, this idea comes from thinking about electric-magnetic duality for boundary conditions in the physics. So in the physics, this was studied about a decade ago in a very important paper of Gaiotto and Witten. And Gaiotto and Witten studied electric-magnetic duality for boundary conditions in N=4 supersymmetric Yang-Mills. And they said, well, they studied all kinds of exotic boundary conditions, but in particular, there's a class of boundary conditions that came

**[00:25:02–00:25:32]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

From, in their story, in their story they had a hyperkähler manifold with an action of G. But they were doing physical supersymmetric field theory. I'm only going to do topological field theory. This is going to be a holomorphic symplectic variety. M is not going to be hyperkähler. I'm just going to use holomorphic symplectic space. You have a holomorphic symplectic space with an action of G.

**[00:25:32–00:26:05]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

And that this gives a class of boundary conditions. And this process is some fancy, higher version of geometric quantization. So I could call this, let me call this, automorphic quantization. This automorphic quantization, which in a special case will be the theory of the Weil representation, this is a way of attaching a boundary condition to this kind of classical data. And it's very analogous to classical geometric quantization, where I study a symplectic manifold, I'm supposed to attach a vector space,

**[00:26:05–00:26:30]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

If that symplectic manifold has an action of a group, I'm supposed to attach a representation. So as we heard about, for example, in the orbit method. The orbit method is something of this flavor. You have a symplectic manifold, which is maybe a coadjoint orbit you attach to a representation. This is kind of a higher version, which will relate to that, where I'm attaching this special kind of symplectic manifold with a G-action, and I'll attach to it this much richer beast, which is this boundary condition.

**[00:26:31–00:27:00]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

But in Gaiotto–Witten's story, in the physics, as I keep saying, the physics is completely symmetric on the two sides. The two sides in this electromagnetic duality look completely symmetric before you start breaking, doing this topological twist. So for them, it's completely natural. Well, you can do the same thing for the dual group. You can talk about a holomorphic symplectic manifold with a G^∨ action, and that will also give a boundary condition for the physical theory.

**[00:27:00–00:27:29]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

Let me call this spectral quantization just because I'm working on this side. But from the physics, it's the same process. And these don't give all boundary conditions. But in our paper, we propose a particular class which really should correspond. So the expectation is the duality. Certain class of, which I'll hopefully say exactly which class, of G varieties should be dual to a certain class of G^∨ varieties.

**[00:27:29–00:28:02]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

And that duality, this geometric duality, will encode the relation of periods and L-functions. And in particular, one thing that's cool about this physics symmetry is that this really is a duality. Into this condition, the dual, I haven't told you exactly what these guys are, but there's a symmetry between the two sides. The double dual should be there. And so that will reflect various phenomena in the number theory.

**[00:28:02–00:28:41]** §3 边界条件的结构；BZSV 纲领与自动量子化 · 构造

So that's the kind of crash, that's what I'd like to spend the rest of the talk describing. Okay, any questions before I dive into it? So I wrote down this abstract field theory structure to hopefully it resonated with things we've heard this week. Some of the structures appear, for example, in the theory of the theta correspondence, but let me just start from


## §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群

**[00:28:41–00:29:05]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

The other thing, so what index is a period? Let me repeat some things that were beautifully laid out in Sol's talk. So what are periods of automorphic forms? And this has come up a couple of times that, you know, the use of the word period here is really very different from its use in, I don't know, algebraic geometry, periods associated to cohomology.

**[00:29:05–00:29:36]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

They agree in various cases, but that's kind of for magic reasons. A priori, this is about a very different notion of period. It really has to do with, there's no algebraic geometry around. It's about taking some automorphic form and integrating it on some special space, which might not have any algebraic structure around. So, okay, so we saw, we saw in Sol's talk several examples of periods. And so let's see, what are the data that you need to label a period? And once one,

**[00:29:36–00:30:00]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

The place where these originally came up was I start with a reductive subgroup. I start with, initially I start with a subgroup H of G. So, and I'm going to take an automorphic form and I can integrate automorphic forms on these kind of locally symmetric space for H sitting inside of a locally symmetric space for G. That's the basic example.

**[00:30:00–00:30:31]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

So just to draw the picture for modular forms, there's a couple of natural periods. One period is I can integrate along this horizontal line, and this is the constant term in the Fourier expansion. This is the constant term of a modular form, comes as this integral. So that's an example of a period, and that corresponds to the case where H is upper triangular matrices.

**[00:30:31–00:31:00]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

Okay, so that's the local, if you'd like, the space for N. N is not a reductive group, but I can think about this horse cycle as an N orbit, and that's the inclusion of this N space into the G space. So the constant term of a modular form comes this way, but another very different kind of period is I can integrate around a vertical axis. So the vertical one, so this is

**[00:31:00–00:31:30]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

This is maybe let's call it the T period, where T is diagonal matrices. Diagonal matrices sitting inside of my SL(2). That's an orbit of diagonal matrices. And this T period, maybe a better name for it is the Hecke period. And the Hecke period, Hecke says that if you do this Hecke period, so really this is a version of the Mellin transform. I can integrate against the character of R plus.

**[00:31:30–00:32:05]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

Hecke says that this gives the Dirichlet series up to some gamma factor. This gives the Dirichlet series, the L-function, associated to a cusp form. So phi better be a cusp form. So in other words, this vanishes. And then I get the sum of a_n over n^{-s}, where An are my Fourier coefficients. Am I off? No? N to the S.

**[00:32:05–00:32:32]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

Right, so I can put the whole, get the whole L-series as a function of s, then I'm going to be interested in the special value. But yeah, but I think this is more, yeah, so then I'm eventually going to want to get the special value, but this description is how Hecke gets the analytic continuation functional equation for the L-series. So that's an important example of a period. Now we saw also in Sol's talk a bunch of other

**[00:32:32–00:33:11]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

Really interesting periods. For example, maybe the most interesting ones were like this Gan–Gross–Prasad period. Yeah. No, I'm going to be, no, I'm just going to be taking this period for this subgroup. No, I mean, yeah, it's a particular class. So yeah, so that's maybe I think what's, I think maybe the magic of the subject from what I understand it is.

**[00:33:11–00:33:40]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

You know, in the case of SL(2), maybe there's not so many things I could do, but in higher rank, the things that really will come from the theory of periods is a very, very small special class of measurements. So there are many measurements you could do. The measurements that are going to come from these subgroups is a very specific class of measurements of forms. And those are the ones that tend to correspond to special values of L-functions. So there's a great literature of

**[00:33:40–00:34:06]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

Many constructions where we can realize L-functions of an L-function of an automorphic form being realized by an integral representation. And that integral tends to be around in many of the examples given in this form. So that's a special, so I'm not doing anything more general than that. So the Gan–Gross–Prasad, and this has to do with kind of restriction problems.

**[00:34:06–00:34:37]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

Kind of branching problems. If you'd like to, you can think about branching from GL(N) to GL(N) plus 1. So how do representations of GL(N) plus 1 restrict under GL(N)? Or for the orthogonal groups, we can look at, say, SO(2N) sitting in SO(2N) cross SO(2N) plus 1. And this gives the interesting H's that I should, and that has to do with, as Sol explained, the Gan–Gross–Prasad theory, trying to describe these periods.

**[00:34:38–00:35:08]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

And the kind of corresponding local representation theoretic problem and describe when are things appearing? How do you solve this restriction problems? Which things in SO come from SO ? Okay, so, and there's many other cases. There's also, I could take K inside of G, any symmetric subgroup, fixed points of an involution. So this is the case where G mod K is a symmetric space.

**[00:35:09–00:36:10]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

So there's this family of examples. Or I might do a theory of Eisenstein series. I might take something like a Borel or parabolic inside of G, or maybe it's unipotent radical. So these are all examples of this general notion of a spherical subgroup. So in these cases, this family of theories, and I think Yiannis Sakellaridis was one of the people who first started to really emphasize the importance of this condition, if I understand correctly. That really, in all these cases, H inside of G is not a random subgroup, but this is a spherical subgroup. Spherical subgroup, and that's a subgroup for which the, if you like, the algebraic functions on G are multiplicity one as representations of H. So H is pretty big. Okay. So,

**[00:36:10–00:36:34]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

Now, and in all of these examples, we have this kind of global problem, this problem of understanding periods of automorphic forms, and it's also the distinction problem. When is this non-zero? How do you tell if this period should be non-zero? And there's also a corresponding local problem. There's a kind of, for any of these cases, there's kind of a local problem you could do. And what is the local problem?

**[00:36:34–00:37:00]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

Now I'm not thinking about automorphic forms, I'm thinking about representations of groups over local fields, and each of these spaces has an actual representation. Say, let's do the L2 functions on G mod H. That's an interesting representation of G, and you can ask the local problem is which representations of G appear here, or how do you decompose this big representation of G, which things appear with, you know...

**[00:37:01–00:37:32]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

If you like, you could describe the Plancherel theory for this, or there are many, many kinds of ways of putting that. But the local problem is, a subgroup H defines a representation, and you might try to describe that representation. Okay, so these are a lot of examples of period problems, and I guess, again, I want to think, I'm going to try to think about all of these as defining boundary conditions for this automorphic theory.

**[00:37:32–00:38:03]** §4 自守形式的周期：常项、Hecke 周期、GGP 与球子群 · 例

But these are not the full class that I want. And I think somehow expanding the class of periods, you start to see the kind of symmetry I want to propose. It's hard to see just thinking about these subgroups. You don't see where there should be a dual side. In particular, I had a space M, and M is not evident yet. To get to M, let's do one more step. So in fact, the first period, I don't know if this is the first period, but maybe one of the first.


## §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难

**[00:38:03–00:38:32]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

The first example of a period is Riemann. One of the first examples. Riemann described the zeta function. He said that the zeta function up to some gamma factor and some power of pi, so this completed version of the zeta function, is given by some integral of some theta series. Riemann said that the Mellin transform of theta is the zeta function up to these factors.

**[00:38:32–00:38:58]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

This is, again, how you access analytic continuation functional equations for the Riemann zeta function. And so, and it's an example of the same flavor. We're getting an integral representation of the zeta function. It's given as some integral. But it doesn't come from a subgroup. So the group G here, this is the, you like classical electric-magnetic duality, G is the multiplicative group. And GL1 are the multiplicative group.

**[00:38:59–00:39:29]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

But Riemann's, the zeta function, as seen in the kind of Tate's thesis and work of Iwasawa, the interpretation we want to give of this is the zeta function comes from harmonic analysis of the multiplicative group acting on the affine line. So if you study functions on the affine line and do the kind of Fourier theory for them with respect to the multiplicative group, this is where the Riemann zeta function comes in. So this is going to be an example of a space that's not a homogeneous space.

**[00:39:30–00:39:56]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

So let me call this X. Before I had space X, like the same notation as in Sol's talk, we had the spherical variety. So before we had these spherical varieties, which was a homogeneous space, G mod H, and that spherical variety, if you like, was responsible for those periods, but it was easy to just write it down in terms of the subgroup. To get the Riemann or the Tate thesis,

**[00:39:56–00:40:20]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

Tate's thesis gives us here any abelian L-functions like the Dedekind-Zeta functions or Dirichlet L-functions. They all have this kind of period description. To get them, you can't restrict to homogeneous spaces. You need A^1. A^1 is a very nice space with a G_m action. It's just not homogeneous. So if you like, it's an example of a toric variety. It has an open orbit of the multiplicative group.

**[00:40:21–00:40:50]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

And that's kind of an analog of the sphericity condition. The bigness of H is captured here in the fact that this has an open orbit. So toric varieties are a nice abelian setting, which you can imagine extending this to. So the point is, it's not important that X had a transitive action of G, but it had to be small in some sense with the G action. And you can write down the period.

**[00:40:50–00:41:20]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

You know, before I just integrated over H sitting inside of G, I can't write the same thing down, but if you, you can write down something. So let me just to write, have a formula, you know, you can take the, say for example, the adelic points of A, and again, you don't need the adelic points if you want, just take some finite collection of primes, and you can write down some integral, and now it's not integrating on a subset, it's an integral transform. You can take the rational points of G, you take G of A times rational points of X,

**[00:41:20–00:41:51]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

And you can integrate to the automorphic space. The details here are maybe not crucial. What I'm trying to say is, given a G-space, you could still figure out a mechanism to relate harmonic analysis on the automorphic space. Or if you like, you could mod out by putting some congruence subgroup everywhere, put a level everywhere. But there's a natural integral transform that relates functions on your favorite space X with automorphic forms.

**[00:41:52–00:42:18]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

Okay, so that's what's appearing in this Riemann. This is the theta series that appears in the Riemann. And this again should remind you of what appeared in Steve Kudla's talk for the theta correspondence. Okay, so anyway, my point is you didn't need X to be, you didn't need a homogeneous space, you just needed a space with a G action, but it had to have some strong finiteness conditions.

**[00:42:18–00:42:50]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

Great. So we've expanded our range of periods. We shouldn't just take spherical subgroups, but we might take spherical varieties. X should be a spherical variety. And again, spherical variety, so I'll explain it. You can describe it geometrically in terms of having an open Borel orbit. You can describe it in terms of algebraic functions. But that's a natural condition rather than the subgroup. But that's not it. There are more examples.

**[00:42:50–00:43:19]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

And in fact, again, thankfully, more examples we've seen this week. There's more natural periods that you might want to allow that are still not captured by this. Maybe the first one, I think Akshay asked the question, I mean, a natural thing you could ask for a modular form, rather than taking a constant term, you could take its first, you know, first term. Take a Fourier coefficient, so you could take just the Q, the linear term in Q. So this is called the Whittaker period.

**[00:43:20–00:43:46]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

So the Whittaker period for a modular form is, you know, just take the, this is kind of the first Fourier coefficient. Fourier coefficient, and this, from the point of view of the integral, we're still integrating around this N orbit, but now we're integrating against some character, some non-degenerate character of N. And that's not captured directly in the definition of period, as I said.

**[00:43:48–00:44:17]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

Maybe, but it's close enough. You're just putting a character, so you can ignore it if you like. But a more interesting one is the theta correspondence. And in the case of the theta correspondence, we had this, you know, symplectic vector space W. We had the symplectic vector space that appeared in Steve Kudla's talk. Maybe later we decomposed it as a tensor product of some symplectic and orthogonal.

**[00:44:17–00:44:46]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

Vector space, but you can start just here before decomposing. And what you want to attach to this is the Weil representation. And the Weil representation is not something, what is the Weil representation? It looks like L2 on half the variables. I take a symplectic vector space, I'm supposed to take a polarization of it. I take half the variables and I take functions on half the variables. Now that is not a space with an action of a symplectic group.

**[00:44:47–00:45:18]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

If you wanted to fit the theta correspondence into this dictionary, the x you would want to choose would be half the variables. You take function and half the variables, and then you can get a theory of periods, and if you believed in that, you would get exactly, this diagram would exactly give you the theta operator as appeared in Steve Kudla's talk, some adelic version of the Weil representation mapping to a space of automorphic forms. Except that there's no x there, or more precisely, that x is not enacted by the symplectic group. The symplectic group doesn't preserve

**[00:45:18–00:45:48]** §5 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难 · 例

This Lagrangian, that's why the whole issue of the metaplectic representation, it's not obvious that you have this symplectic action. So, we want an example that covers these two as well, a setting that covers these two as well, and it turns out there's a natural thing to do, and this is suggested, I think, for lots of different considerations in the theory of automorphic forms. So, you know, we started with an H, we replaced it with an X, which maybe started its life as G mod H,


## §6 从球簇到 Hamilton G-空间 M；超球簇猜想

**[00:45:48–00:46:20]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

But then we said it didn't need to be homogeneous. Now I'm going to replace it with an M. Now what is M going to be? M, if I start with an X, I'm just going to take its cotangent bundle. That could be my process. M is going to be, so here H was a subgroup. X was a G space, not necessarily homogeneous. And this will be a Hamiltonian G space. Hamiltonian G space. So that's the setting I want to work in.

**[00:46:20–00:46:41]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

I'm going to replace, if I have a G space, I could just take its cotangent bundle. That has a symplectic form. That symplectic form is invariant under the group. But moreover, I have a moment map. This has a map to the dual of the Lie algebra, which is encoding the infinitesimal action of the group via Poisson brackets.

**[00:46:42–00:47:11]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

So, given a G-space, its cotangent has a natural moment map to the dual, which encodes the infinitesimal action, and you can just forget about the fact that it came as a cotangent bundle. A Hamiltonian G-space is a symplectic G-space, together with a map to the dual g^*, with some compatibility between the infinitesimal action and the symplectic form. Examples we've seen are, for example, coadjoint orbits.

**[00:47:12–00:47:40]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

Where the moment map is just inclusion. The role of coadjoint orbit now is being replaced. So you can think of M as playing the role of coadjoint orbit, except it's bigger in general. But it's a space with a Hamiltonian G-action. And these are going to be the data we want to label, period. So the claim is that all of these examples are naturally fitting. In the case of a theta correspondence, this is my M. I already have a symplectic vector space.

**[00:47:40–00:48:09]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

With a G action, being a symplectic representation of a group means it's Hamiltonian. So in the case of the Theta Correspondence, I already gave you the M. It is this W. The Whittaker case is a little maybe weird when you first see it. There's a space where I take the cotangent bundle of G, but I do a Hamiltonian reduction under upper triangular matrices with a non-degenerate character. This is not supposed to make you happy if you're not seeing Whittaker things. It's just to say there's a natural M here for which the Whittaker one sits.

**[00:48:09–00:48:37]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

So you get a bigger class of examples by thinking about M's. And so the first picture I want to propose is that given M a Hamiltonian G-space, so again here M is going to be an algebraic variety. G was an algebraic group. M is going to be an algebraic variety. All this is happening in the world of algebraic geometry. There's a process of automorphic quantization.

**[00:48:39–00:49:09]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

And like with other quantization processes, it's very easy if you're already polarized, if you're a cotangent bundle. If you're not, you know, in the case, in this case, it's a theory of the Weil representation. So there's definitely something to do there. There's a process of automorphic quantization, and that defines a boundary condition, which I'm going to call P_M, for the automorphic theory. So in particular, such a space M will index a period. It will index local representations at every place.

**[00:49:10–00:50:03]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

And it'll index all kinds of relations between these. There's also a version in the geometrical angle setting. You can do this in the setting of Riemann surfaces. You can do this in all the settings. So a single space M gives you this whole web of structures that are all very tightly related. Okay, so that's one side. Any questions? Yeah. Yeah. Yeah. Right. I mean, I guess, you know, if I'm working kind of split cases, I'm going to be able to ignore the appearance.

**[00:50:03–00:50:32]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

Yeah, so we haven't, to be honest, we haven't thought very deeply about, I mean, there's places where you can see where it should be, but, you know, so there's a very broad kind of proposal that we are making in the actual paper, the things that we try to make to focus on places where we can make sort of falsifiable assertions. So those assertions tend to be in a much simpler setting. They tend to be over function fields. So the actual things we work out in detail are over function fields. They're unramified at this point.

**[00:50:33–00:51:03]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

Everyone ramified. So a lot of assumptions that from the point of view of number theory are maybe not very satisfying, but the picture we believe should hold in kind of full generality. Yes? Yes and no. Morally, definitely yes. Technically, the class of M's we're going to look at, maybe I should put some adjectives, the class of M's we look at in detail is a very special class.

**[00:51:04–00:51:31]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

I include some of them, but not all of them. So the class of M's that we, so we focus on, so in this work, we focus on a class, on a class with various adjectives which shouldn't be necessary. The physics will tell you you shouldn't have to have all these adjectives. We know spherical condition is important in number theory, so we want some version of the spherical condition, but we have to put even more.

**[00:51:31–00:51:57]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

So in order to make a precise prediction. So we make a precise prediction on a smaller class, which we call hyperspherical varieties. That's supposed to be kind of a nonabelian analog of hypertoric varieties, which are like roughly cotangents to toric varieties. But so this word we want to leave a little loose depending on, but in our paper, what we actually use is we need N to be affine and smooth. So that already,

**[00:51:58–00:52:25]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

So that kills, for example, G mod U, even though that morally fits in perfectly well. It kills all kinds of examples, G mod U bar. But this is an important example. So it's an affine smooth variety. It has to have an action of the multiplicative group on M that's kind of rescaling the symplectic form. That's something that you have in all the examples. For example, just rescaling on the cotangent bundle.

**[00:52:25–00:53:04]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

The most interesting condition, the spherical condition, is that if you look at algebraic functions on M, so M is symplectic. So functions on M have a non-degenerate Poisson bracket. They look symplectic. But if I look at invariant functions, this should be Poisson commutative. And this is an analog of the spherical condition. This kind of cuts out like cotangents of spherical varieties satisfy this. It can be, like for example, in the, you know, the Godement–Jacquet case, like, you know, n by n matrices. Yeah, right.

**[00:53:04–00:53:34]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

Right, yeah, so this is why I think it doesn't really have some small intersection, or A^1. Yeah, so eventually smooth should, the reason we propose this class, and there's two more technical, there's a connectivity on centralizers condition. But what we conjecture is that this class is self-dual. So I haven't told you what the dual side is, but our conjecture is that the dual of one of these is another one of these.

**[00:53:35–00:54:01]** §6 从球簇到 Hamilton G-空间 M；超球簇猜想 · 定义

And that won't be true when you weaken these hypotheses. The dual will be something a little more interesting. So it's interesting to find what are the next big classes that are closed under duality, like what are the duals to these monoids in general. OK, so I'm kind of running out of time. Let me get to the Galois side. So maybe the more interesting part is the claim that


## §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换

**[00:54:01–00:54:33]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

This theory of periods has a perfect shadow on the B side. And that the theory of L-functions is organized by the same kind of data, by the same kind of M's, which is not the way it's usually presented. So maybe just to connect with Sol's stuff, Sol explained that in this Sakellaridis and Venkatesh work on periods, they started with, maybe it wasn't an M, it was an X, spherical variety,

**[00:54:33–00:54:59]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

And you attach here a bunch of data like this Nadler–Gaitsgory subgroup of the dual group. Maybe there's also a commuting SL(2), an Arthur SL(2) appearing. And you also attach some data which is, you can expect there's some symplectic representation of this group around. So this is kind of defining a somewhat combinatorial way from the theory of local L-factors. But there's some

**[00:54:59–00:55:29]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

Some kind of data like this. And, you know, so I'll explain how this data in Sakellaridis and Venkatesh is used to try to understand the relative Langlands program, try to understand these distinction problems. What we are proposing is to repackage this. Rather than thinking about a subgroup and a representation, really there's going to be a space M^∨ here, which is going to be a Hamiltonian G^∨ space that secretly in this picture is hiding a Hamiltonian action for the dual group.

**[00:55:29–00:55:58]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

Which, if there's no SL(2), is going to be, well, let me just write it, it's some kind of Hamiltonian induction, let me not spell it out, it's an induction from this subgroup to the whole group of this symplectic representation. So you can write, you can assemble the data, and you can do a twisted, a Whittaker twisted version when there's an SL(2). But the claim is that you can repackage this data

**[00:55:58–00:56:26]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

And I think this is something that is really suggested by the physics. The physics says that the dual side should have the same kind of structure. So you look for the same construction, and you look around and you realize that there is a Hamiltonian G^∨ space around. And that's another way of encoding the dual data. And now you can ask, what does this have anything to do with the theory of L-functions? So the proposal is, and we work this out in various settings,

**[00:56:26–00:56:59]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

But again, given such an M^∨, you can define a version of an L-function, or really again, L-function, I only mean special value, for Galois representations. And that's going to be a special case of more generally a whole boundary condition. L-M-check is going to be a boundary condition for the spectral theory. The L-function will be its value on a number field.

**[00:57:00–00:57:23]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

So let me just kind of schematically say what's going on. How do you classically think of L-functions? In the classical theory of L-functions, you're not thinking of any Hamiltonian space. What are you thinking about? You have a Galois group, and you have some Galois representation into some complex group.

**[00:57:23–00:57:50]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

And then maybe this maps into GL of some vector space. You pick a representation of your group. And to this data, you attach an L-function. This appeared at something like 1 over the determinant of identity, minus p to the minus s, rho v of a Frobenius in the unramified. And you'd make a product of these.

**[00:57:50–00:58:20]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

Okay, now I'm trying to unpack this in short time to something that might relate to this picture. Let me just point out the first thing, right, that this, and I think this also appeared in Sol's talk, you can write one over determinant by geometric series is just a trace, maybe it's a kind of a graded trace, of the symmetric algebra of V. So in other words, you take this one over determinant of one minus something, the geometric series formula,

**[00:58:20–00:58:51]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

So that this is a sum of traces on where I weight the, so I take trace of this Frobenius element on this representation and I weight by the grading with powers of p to the minus s. Okay, so now this interpretation, this is certainly classical. So what I want to think about here is that really symmetric algebra V, this is a commutative algebra, right? And this I think of as functions on some variety.

**[00:58:51–00:59:21]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

Some variety, let's call it V^∨. So there's secretly a variety here. This variety is going to be my, if you'd like, my X^∨. So there's secretly a variety in the theory of L-functions. And so what you want to do is you can extend the definition of this L-function in two directions. You can extend it in two directions, where you take this classical notion of L-function. The first thing you extend it is you replace, here you have this b.

**[00:59:22–00:59:55]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

You replace V by a variety. G^∨ acting on some variety. That's one direction you can do. And I can write down a formula if there's time. Another thing you can do is you can realize, just as in the theory of the Weil representation, like the functional equation of the L-function is encoding some extra symmetry, that this is really a function of V plus V-dual.

**[00:59:56–01:00:24]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

You can think of the L-functions, the symmetry between V and V dual, which is related to the functional equation. It's really saying that L-function, you don't need to think about it as a function of V, it's really a function of V plus V dual, invariant under kind of symplectic symmetries. And so now you take the fiber product of these two directions, you can take an M^∨, which could have appeared as, say, the cotangent bundle of my X^∨, and you can attach that kind of an L-function to a Hamiltonian G^∨ space.

**[01:00:25–01:00:56]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

In practice, generically what this means is just a sum of standard L-functions associated to tangent spaces at some fixed points. It's not a very exotic object from the point of view of L-functions, but it's a different way of organizing. And so maybe I guess I'm out of time. So let me, so maybe I, okay, I don't know. Just to try to summarize, the proposal is that you have

**[01:00:56–01:01:21]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

To each of these hyperspherical varieties, you can attach a dual. You can attach it kind of by reassembling the kind of data that was already known. And you can make this conjecture that this period, the boundary condition given by M corresponds to the boundary condition given by the M^∨ for B, G^∨. And this gives a huge collection of compatibilities.

**[01:01:21–01:01:51]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

For example, if you evaluate this for a geometric local field, you can really get a formula for what M^∨ is. You can reconstruct M^∨ out of here by kind of reinterpreting the theory of the Plancherel decomposition for spherical functions. So you can read off what M^∨ is. That's part of the compatibility from this. But if you evaluate it on a global field, this gives you a bunch of equations that tell you L-functions are, so here, L values correspond to periods. And this has some really nice

**[01:01:51–01:02:10]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

Okay, so let me just read with one cool feature of this. I think the first place where Akshay got excited was the idea that if you study the data that corresponds to the Gan–Gross–Prasad setup, I'll get my groups wrong, but let's, you know, say SO(2N) cross SO(2N) plus 1.

**[01:02:12–01:02:42]** §7 Galois 侧的 L 函数与对偶空间 M^∨；GGP 与 theta 的交换 · 注

Let's see if I get my groups. I'll probably mess up my groups. Let me just write letters instead of groups. Under this duality, the data that indexes the Gan–Gross–Prasad theory and the data that indexes the theta correspondence are exchanged. So if you look at the theta correspondence for Sp(2n) cross SO(2N), and you Langlands dualize this, you get these groups. And so you can interpret both the theory and the theta correspondence like the Rallis inner product formula.


## §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形

**[01:02:42–01:04:06]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

Thank you very much for your series of talks. Are there any questions? Yeah, that's a great question. It depends what you put there. So in fact, there is one 1-manifold which is playing a very crucial role in our story. The only kind of 1-manifold I really understand in this story is if I just take a speck of, so a punctured disk. So punctured disk over the complex numbers. So that's playing the role of a 1-manifold. That's some version of the circle in this story.

**[01:04:07–01:04:32]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

Okay, I know you were going to go there. Let me just say, in the case of this, in this setting you have what's called the Local Geometric Langlands Correspondence. And if you think about what the Local Geometric Langlands Correspondence does with a boundary condition, you get a conjecture which is a generalization of the Geometric Satake Correspondence. So you get an equivalence of two categories associated to dual hyperspherical varieties, which in the group case is Geometric Satake.

**[01:04:32–01:05:01]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

And that's somehow at the core of all our work because that's where you can really extract M^∨ from M using that kind of story. So that's a very important part. Now, of course, you're right that for finite fields also play the role of one manifold. And this should correspond to some kind of duality in the case, you know, you can study. So here, in the case of one, again, we're doing one manifold. So we should be doing two categories. So given a finite group, what's the two category?

**[01:05:01–01:05:29]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

You can look at all categorical representations of that finite group. So this is related to Lusztig's theory of character sheaves. You can study the actions of that group on categories. And so you can make some predictions. We haven't thought them through or even written them down. But you can make predictions about certain categorical representations of Langlands dual finite groups. And this should relate to things in Lusztig's theory of character sheaves. But that's not a study.

**[01:05:29–01:06:01]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

Another setting we haven't really spelled out very carefully is the real setting, our comedian setting. This also makes some predictions there, that there's some kind of orbit method-ish kind of prediction, but we haven't spelled them out very carefully. So again, in our paper, the parts that we're trying to do carefully are global unramified and local unramified, geometric. More questions?

**[01:06:01–01:06:34]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

Yeah, so we have a paper, maybe a book, I don't know. We have a long manuscript that's... No. We've been saying it's almost done for some time now, I guess. It's almost done. So I don't know. We had some plans of starting to distribute it this summer. That's not... Summer's almost done, so... But it's... There is a manuscript, but it's not available yet. And hopefully... Absolutely. Any more questions?

**[01:06:37–01:08:28]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

Hello, can you hear me? I have a quick comment I was asked by the organizer. Thank you again for the beautiful talk. This is not directly related to David's talk, but it could be. So the question is, how many of you know that you have received This is a non-public discussion Set of threads. Now, many of you senior people like me might say, why do we need this? I'm very informal. People can send me email, question, no problem. And my experience is, ask younger people. I have. I did this week. There's an obstacle to doing that. People, it is not informal to them. So this is an informal communication channel equivalent to just asking a question informally.

**[01:08:28–01:08:55]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

And I'm saying this because a lot of people are leaving now, right? And we have these beautiful talks and a lot of questions remaining. I have a bunch of questions and some people are leaving. So what you could do is you could just go in here and ask a question, but then if you don't even know, if the speakers here this week don't even know they're in Slack, then they will never be able to answer, right? So I propose when you receive the Slack link today,

**[01:08:55–01:09:27]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

Any speakers this week who are interested in considering this even, click on the link and type. You just enter into this program and you type any questions for me. If you type questions, then people can come in and ask you questions, and you receive a message, an email, when you have questions in your Slack space. So there's nothing fancy, you know, pretty simple. This has been used successfully in some physics conferences I've been to.

**[01:09:27–01:09:55]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

And other conferences apparently use it. Some people here do not. How many people here are familiar with Slack from other places? Please raise your hand. Yeah, so about half. All right, so it's nothing fancy. It's a non-public set of discussion threads. And it would be great if more people than me would. I will get in there. If I'm the only one, fine. Yes?

**[01:09:58–01:10:29]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

There was some concern that not everybody has in fact received it. That's why I said that the organizers, meaning actually Dong, I kind of promised that the other organizers would make sure by asking, I guess here, that people would receive another email just to make sure that you have received it. That was my understanding. So if you have not received it, it may be that you actually not received it. But you might also want to check your spam folder. But yeah. Yes.

**[01:10:40–01:11:09]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

Yeah, I think the safest is to go in and look periodically. So I think there's a setting in it whether you receive notifications or not. But yeah, I encourage people to try. Of course, I guess it's up to everybody if they want to make this work or not. For those of you who care about pedagogics, I like the word asynchronous teaching. So here we're doing synchronous. And in a hybrid format, asynchronous is very useful. Now we've been very busy.

**[01:11:09–01:11:26]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

But next week, maybe you have a moment, you know, you can go in and check if there's a question that popped up, and so on. So this is a way to continue the conversation at low speed for maybe a couple weeks at least, or maybe two months, who knows. All right, that was all. Yes.

**[01:11:28–01:11:58]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

So as one of the members of the organizational team, I'd like to thank everybody very much for being here, for being part of this event. Here we're making the bridge and three weeks from now we'll be doing crossing the bridge at another workshop. We hope you'll be able to be a part of that and if you aren't able to be here in person to watch it online or stream it or watch the Zoom talks, the talks that are on YouTube. So thank you very much and safe travels.

**[01:12:53–01:15:40]** §8 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形 · qa

Thank you. Thank you. Thank you. Thank you. I hope the PCR is negative. Thank you. Thank you.
