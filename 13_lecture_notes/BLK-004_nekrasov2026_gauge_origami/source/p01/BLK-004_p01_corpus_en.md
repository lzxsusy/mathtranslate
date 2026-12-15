# Nikita Nekrasov, Pre-Strings 2026, Supersymmetric Gauge Theories, Localization, and Gauge Origami · 第 1 讲（1/5）— 英文转写

全讲时长 01:41:27（6087 s）；本文件覆盖 00:00:01–01:41:26。
英文为 faster-whisper large-v3 转写 + `BLK-004_p01_fixes.tsv` 纠错后的结果，
口语未做书面化改写。本课程为黑板讲座，无讲义页，故源码 `page`/`anchor` 留空，
`section` 指向 `notes_map.md` 的课程大纲；逐块元数据见 `alignment.jsonl`。


## §1 为什么学规范理论：禁闭、质量缺口与低能自由度

**[00:00:01–00:00:53]** §1 为什么学规范理论：禁闭、质量缺口与低能自由度 · 引子

So I'm going to talk about gauge theories and various interesting topics related to them Supersymmetry, localization, integrability, strings, and gauge origami So it's a lot of topics, lots of formulas, so let's get started Why gauge theories?

**[00:01:01–00:01:59]** §1 为什么学规范理论：禁闭、质量缺口与低能自由度 · 引子

well in the last 50 or so years it so happened that these are basically the only quantum field theories which make sense and these are the building blocks of our understanding of the fundamental properties of elementary particles so it's a kind of a language that we so far we haven't found a better language for description of the nature so that's why you should learn about them now despite various very successful predictions which were confirmed by experiment and also that way around certain experimental observations which were explained by by gauge theories there's still a lot we don't understand analytically so we have lots of tools for

**[00:01:59–00:02:54]** §1 为什么学规范理论：禁闭、质量缺口与低能自由度 · 引子

computing things in gauge theories, especially in recent years with the advancement of computational power and also algorithms, I should say, gauge theories defined as the limits of lattice gauge theories have been advance to the point that they make predictions which computations which are really comparable to what nuclear physicists measure in laboratories so in some sense we know they are right building blocks for this description of nature at least in the wide range of energies but we would like to understand certain phenomena in a more systematic way analytically

**[00:02:54–00:03:23]** §1 为什么学规范理论：禁闭、质量缺口与低能自由度 · 引子

or scientifically I would say as opposed to just being able to compute things on the computer using some approximation which we don't really understand very well so it's a the situation here is much better than the situation with AI I would say so the the complexity of you know large language models is such that we don't understand how they work or neural networks in general so here

**[00:03:24–00:04:01]** §1 为什么学规范理论：禁闭、质量缺口与低能自由度 · 引子

I mean, these models, the lattice approach to gauge theory, you know, it's older, and it was developed in a different way, so there is a hope that that can be understood, but there is also a desire to use maybe other methods available to theoretical physicists to understand certain phenomena, and one of these phenomena is the confinement and the generation of mass, or mass gap.

**[00:04:01–00:04:43]** §1 为什么学规范理论：禁闭、质量缺口与低能自由度 · 引子

The problem which I mentioned here is roughly the following. The way we define gauge theory suggests that in certain viewpoint on nature, fundamentally, the carriers of strong force and weak force are massless vector particles. But at low energies, we don't see those particles. In fact, when Yang and Mills introduced the theory, which is the classical version of the theory which I'm going to talk about in

**[00:04:43–00:05:13]** §1 为什么学规范理论：禁闭、质量缺口与低能自由度 · 引子

In the 50s, the first criticism came from Pauli who said that your theory predicts massless spectra particles and there are no such particles. So how can you reconcile this with the nature? And C. N. Yang who passed away actually recently said that, well, he doesn't know how to solve this problem. It's probably a complicated dynamical question. And then he actually basically stopped working on this theory.

**[00:05:13–00:06:01]** §1 为什么学规范理论：禁闭、质量缺口与低能自由度 · 引子

Later, much later, I would say 20 years later, it was understood that the properties of the theory change with energy. So at high energy, small distances, the theory is described in terms of gauge fields, which I will review what they are in terms of gauge fields, mathematically known as connections.

**[00:06:06–00:06:47]** §1 为什么学规范理论：禁闭、质量缺口与低能自由度 · 引子

At lower energies, so the gauge fields at high energy, they look like massless fields of spin 1. There are also matter fields of spin 1/2, but let me not pay too much attention to them. At lower energies, we don't have massless fields, we have massive fields, mostly, of various spins, and they don't have...

**[00:06:48–00:07:26]** §1 为什么学规范理论：禁闭、质量缺口与低能自由度 · 引子

transformation, they don't have charges under the symmetries, so these are charged under some symmetry group G, and at low energies we see mostly massive fields which are G-neutral. So the fact that there is some non-abelian underlying group we did use indirectly. So the question which is, the general question is what are the degrees of freedom which we should describe the low energy

**[00:07:27–00:07:55]** §1 为什么学规范理论：禁闭、质量缺口与低能自由度 · 引子

Low energy degrees of freedom. So what are the variables in which to describe low energy degrees of freedom? And how to describe this transition from one type of theory at high energies at short distances to a different type of theory at low energies at large distances? So that's a very complicated question. Despite the fact that we have numerical evidence that this is what's going on, to make it really rigorous has not been.


## §2 超对称作为计算工具：局部化原理与 Q 上同调

**[00:07:55–00:08:24]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

Well, people haven't succeeded yet. There are some prizes promised for making this mathematically rigorous. It's under some conditions. But as usual, so in physics or in mathematics or in life, if somebody gives you a problem and it has a kind of short formulation, like here I basically use just one blackboard.

**[00:08:24–00:08:56]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

usually it means that the problem will be very complicated to solve but if you spend more time and trying to you know organize the problem and maybe put a bit more effort into defining the problem maybe the solution will be easier and so supersymmetry at this level comes as a way of maybe generalizing the problem making making it look more complicated first because you need to more

**[00:08:56–00:09:56]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

data to define what supersymmetry is and what are the supersymmetric gauge fields but then the payoff is that you get better control at what you're computing and so today supersymmetry will be just used as a computational tool but of course there is a flip side to that so if you sometimes so there is a little bit of governance here so if you if you can print money your life gets easier but if you print too much money then money become worthless so so here with supersymmetry if you add a little bit of supersymmetry your I mean your problem is still complicated but still rich if you add too much supersymmetry

**[00:09:56–00:11:19]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

you kind of the things which you can compute become almost trivial so it's a so this there is a good balance and so it turns out that in four dimensional in four dimensions the kind of a good middle ground is N equals one or N equals two supersymmetry so this is minimal this is kind of extended but not maximal So this is less than N equals 4, which is maximum supersymmetry. And so the theories which I'm going to discuss in these lectures would be in the middle, in this table. It's still a very rich class of theories. There are certain features of the standard model which cannot be understood within this class. So we are losing something by working here and not here, for example.

**[00:11:20–00:11:57]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

In some sense, it's a good starting point. So if you understand everything about N equals 2 supersymmetric theories, if you like, you can break supersymmetry and go to N equals 1 or N equals to 0. So this is the real world. Now, why N equals 2 supersymmetry is nice, there is a mathematical reason for that, and we will review this when we get a bit of formalism. So it has to do with symmetries.

**[00:11:57–00:13:06]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

of the four-dimensional spacetime, so the fact that we have four translational symmetries, so that, yes, I should have said that. So the minimal supersymmetry has four supercharges, four odd generators, this has eight odd generators, so this has 16. So this eight split as four plus one plus three, in certain way of counting things. So four have to do with four translations. And three have to do with the fact that the rotation group of our four splits in Euclidean signature as a product of two SU groups. And so both of them are three-dimensional. And so in the way which I will explain, so these three is

**[00:13:06–00:13:37]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

is a three-dimensional representation of one of those groups. It doesn't matter which one. So if you change the orientation of R^4, this splitting will change. And this one is the kind of distinguished in certain viewpoint, distinguished odd generator, which you can use as a differential in a certain computational scheme, which we will be employing. So this one is like de Rham differential.

**[00:13:42–00:14:59]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

so the advantage of supersymmetric approach in this way becomes the advantage so working with supersymmetry versus non-supersymmetry is like studying integration of differential forms versus integration of measures so with differential forms we have de Rham differential, we can integrate by parts. And so there are many nice things which are available if we are living in the world of differential forms. If we just have kind of maybe a metric or a measure on some space, it's much more difficult. But of course, if you have developed this formalism, a subset of observables from that formalism,

**[00:14:59–00:16:29]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

will be the usual observables of the conventional probability theory or quantum field theory. So, okay, so that's one introductory remark. So the second thing which we gain by working supersymmetrically, so as I mentioned there is this integration by parts business and there are more sophisticated versions of this argument which lead to, so this, the sum generalization leads to the localization program, so if you're, so in, so this differential D, this operator D in the field theory language is usually called by the letter Q, so if you, if you have in your theory an odd, odd means fermionic, charge Q such that Q squares to zero,

**[00:16:29–00:17:10]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

modulo symmetries, let's say. So here by symmetries, I mean both gauge symmetries and global symmetries. And so it means that if you work in the sector of your theory, which is where you only look at this symmetric observables, then so this Q acts as a differential. And so the natural thing to do is to study the cohomology. And you can study cohomology at the level of states.

**[00:17:11–00:18:30]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

and at the level of observables, operators. And so for this to be a symmetry, so this charge being a symmetry means that the Lagrangian of your theory itself is the, well, it doesn't have to be Q annihilated, but it has to be annihilated up to a total derivative. So this is the, so let's say that we work on space time X. So here X was R^4, but you can imagine working on more general space times. So imagine that we have a quantum field theory, so some integral over some fields, bosonic and fermionic, and we have the measure involves the, so this is the kind of Euclidean path integral.

**[00:18:31–00:19:02]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

with the measure having the exponential negative action, the action being the integral of sub-Lagrangian over spacetime. And so I view the Lagrangian as a full form here. So this is slightly unconventional. In textbooks, you would read that the Lagrangian is a density. The issue is the transformation property under the parity reversal, under the change of orientation. So let me fix.

**[00:19:02–00:19:41]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

The orientation of spacetime. So I assume it's orientable and I fix the orientation. So then the distinction between densities and four forms disappears. And so I want this Lagrangian to be Q invariant, maybe up to total derivative. Let me assume that spacetime has no boundary. So then what we can study are the correlation functions of observables, which are

**[00:19:44–00:20:21]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

So here I'm looking at a normalized correlation function. And so I want these observables to be invariant under the action of Q. So let's say we start with local observables, so something which can be inserted at points in spacetime. And so the fact that these are Q-closed, so they commute with Q, commute or intercommute depending on whether they are bosonic or fermionic.

**[00:20:23–00:21:15]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

and the fact that the action itself is Q-closed actually gives you a tool for simplifying the path integral enormously, namely you can add to the action something which is Q-exact, in fact maybe I have a family of operators I could use, so I can modify my action and formally the correlation function of my observables will not change.

**[00:21:15–00:22:03]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

under this modification because of the analog of the infinite dimensional analog of Stokes formula. So if I assume that the space of fields has no boundaries, so here in this example, think of the integral being the space of fields. And so if I assume that the space of fields has no boundary, then this is the infinite dimensional version of Stokes formula.

**[00:22:04–00:22:42]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

So, taking the derivative of the expectation value defined in the theory with the modified action with respect to those couplings will bring down something Q-exact, and because these all themselves are Q-closed, the variation can be written as Q of something, and by this rule, it will just vanish. Now, of course, there are some exceptions to every nice rule, so sometimes

**[00:22:43–00:23:47]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

This is too naive. Sometimes there is effectively there is a boundary in the field space. And so there are some corrections then coming from the boundary terms. So these lead to the interesting anomalies. But let's assume that we're in a simple situation. So then if you can find psi, so now since you have a freedom in the choice of the action, You might try to tune the parameters in the action so as to make the measure concentrated at special fields. So now let's say, roughly speaking, I'm sending T to some infinite value, and so the measure gets concentrated. And so instead of the infinite dimensional integral I start with, I may end up with integration of something over some finite dimensional.

**[00:23:49–00:26:03]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

subset of fields, or maybe a quotient of the subset of fields by the residual gauge symmetry. So this is actually exactly what will happen in the rich class of N equals 2 supersymmetric theories, which will allow us to define computable partition functions and expectation values. So in these lectures, so I will talk about the class of N equals 2 gauge theories called quiver. In fact, they're called asymptotically superconformal quiver gauge theories. The interesting thing is that, so we will be able to do computations in these theories, sort of starting from nonabelian gauge theory formulation. And among other things, we will arrive


## §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程

**[00:26:04–00:26:51]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

at the effective low energy description, which will be generically abelian. So it partially will fulfill the goal of this grant program. Namely, we will be able to see how the non-abelian microscopic description gets translated into something effective, which is very low energies.

**[00:26:51–00:27:22]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

So there are additional steps one could make which are less rigorous at this stage in my life, let's say, which will actually also allow you to break supersymmetry further and see how the mass gap develops, so how the massless fields which we'll see in this description disappear and get replaced by massive fields which we expect to see in more realistic gauge theories.

**[00:27:22–00:27:50]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

I will not be talking about that because this is not, as I said, it's not yet the level of rigor which I would be happy with. But nevertheless, it's just a justification for why this is interesting. On the other hand, there are interesting conjectures in string theory community which relate the same class of gauge theories to certain constructions of string theory, which I will review.

**[00:27:50–00:28:41]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

The computations which I will present will serve as a way to test those conjectures and to learn more about string theory and M-theory. In fact, there are actually three sources of our gauge theories. And so one source starts directly with the definition with Lagrangian, so Quiver-Lagrangian. So this is the route we will be mostly taking.

**[00:28:42–00:29:12]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

Another source is from string theory from local Calabi-Yau 3. So this is related to the following program, also originating from roughly 50 years ago. So in this program, the main assumption is that the fundamental degrees of freedom are not elementary particles, not point-like degrees of freedom, but are actually strings.

**[00:29:12–00:29:54]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

and so the so one-dimensional kind of objects so those strings live in 10 space-time dimensions they can interact by splitting and joining so this is a pre-string school as you know so there is a coupling constant which measures the strength of those interactions the probability or the amplitude of for strings splitting and joining and so this coupling constants sometimes can be interpreted

**[00:30:02–00:30:35]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

as the size of compact dimension. And so some of those string theories actually, non-perturbatively, live in 11 dimensions. And so they become M-theory, which is fundamentally is not a theory of strings, but of something else. But we live in four dimensions, so the gauge theory we want to engineer lives in four dimensions. And so the mismatch is the six dimensions.

**[00:30:35–00:31:09]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

if you start in string theory and seven dimensions if you start in M-theory and so this six-dimensional mismatch is in some approximation is a solution to Einstein equations in six equilibrium dimensions and if you want to preserve N equals to supersymmetry in four dimensions that means that the six-dimensional manifold has to be not just Einstein but has to have special holonomy

**[00:31:09–00:31:41]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

and that makes it the Calabi-Yau threefold. Now, if you do the, if you just take 10-dimensional superstring theory, so these are actually superstrings, and specifically the theory which I need for my purposes would be the so-called type IIA string theory. There's a classification of superstrings which you can get in 10 dimensions, in 10 flat space 10 dimensions.

**[00:31:43–00:32:45]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

They all have kind of different descriptions, but ultimately they're all dual descriptions of one entity, including the M-theory in 11 dimensions. So if you take this type IIA string and compactify it, so study the, as a background, take the product of Minkowski space times something compact, six-dimensional, which is actually Calabi-Yau manifold. So it's a complex Kähler manifold with a Ricci-flat metric. You have stature to Calabi-Yau manifold outside, inside and outside actually on every floor basically, almost every floor. So you know what Calabi-Yau 3 is. But so if you take this Calabi-Yau literally as Yau studied it in the complex setting, then

**[00:32:45–00:33:07]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

The four-dimensional theory which you will get by compactification will be not just N equals 2 gauge theory or theory of N equals 2 gauge and matter fields. It will be a supergravity theory. So it will be a theory which contains dynamical gravity because that's the most interesting part about strings, closed strings. So these are closed strings.

**[00:33:07–00:33:39]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

that they contain gravity. And so gravity is messy and complicated. And we don't want to deal with gravity. In my lectures, I don't want to deal with dynamical gravity. But then it was observed by, I think, Klemm, Mayr, and Vafa, maybe Lerche, Klemm and Vafa, that if, formally speaking, if you take a limit, if you scale the size of this Calabi-Yau and send it to infinity, then

**[00:33:39–00:34:52]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

you get a kind of separation of scales and you can sort of decouple gravity while keeping the vector fields and the matter fields interacting so take the volume from 6 to infinity keep gauge fields interacting while gravity is frozen so gravity well actually in reality it is not so simple If you take the volume to infinity, it just means that you decompactify back to 10 dimensions. So, of course, you still have dynamical gravity, supergravity. It is just a 10-dimensional supergravity. But these gauge fields, which you will get from the local geometry of this Calabi-Yau 3-fold, will be sort of confined to propagate in 4 space-time dimensions.

**[00:34:52–00:35:24]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

So at the time when this was introduced, this was not formulated in this way. People only started thinking about localized degrees of freedom. But nowadays, we have other better ways of localizing degrees of freedom coming from string theory. And this is achieved using D-branes. So here, we use closed strings.

**[00:35:32–00:36:50]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

The cartoon is the folding. So this is my spacetime. This is my R^{1,3}. And here, there is this Calabi-Yau manifold, which in particular has some non-contractible two cycles. So this Calabi-Yau 3, its geometry typically has, so there are non-trivial H^2 and H^3. Let me talk about cohomology. So H^2 and H^3. So typically this Calabi-Yau manifold have non-trivial topology, okay? And so the way this supersymmetry works and the way the fields of type IIA superstring theory and its lower energy limit type IIA supergravity are organized is that you get, so vector fields

**[00:36:54–00:37:37]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

on R3 come from two cycles on Calabi-Yau. Yes. No, no, you start with M6. So Calabi-Yau, this is M6. This is M6. And so this is, first it's a compact manifold. So in the conventional paradigm explaining why we live in four dimensions but string theory lives in ten dimensions is that there are six compact dimensions which are very small.

**[00:37:37–00:38:05]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

So this is the conventional point of view. So this should be very small, this should be of 10 to the minus 33 centimeter size. But now let's forget about real life, let's just do mathematics of that, and then let's make it, let's blow it up. So then this becomes very large, but keep those cycles small, so keep those.

**[00:38:11–00:38:42]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

I mean, whether you can do that or not, you have to go to Professor Yau and ask him because these are, I mean, these are not, I mean, these are toys, of course, but these are, I mean, there are some rules. You have to solve certain PDE to show that given your assumptions, there is a metric which solves the Einstein equation and so on and so forth. And, well, Yau, Yau's theorem is,

**[00:38:43–00:39:10]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

What's called? It's indirect. It doesn't give you the metric. It just proves the existence of the metric. But actually, the way this geometric analysis works, it's easier to solve and prove theorems for non-compact geometries than for compact geometries. They have more freedom. So it's actually, it turns out, it's actually easier to construct, sometimes even explicitly to construct metrics on non-compact.

**[00:39:10–00:39:40]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

6-dimensional manifolds, which have all the properties of a Calabi-Yau metric except that they don't correspond to compact manifold. So they will not be good for the model building, so they will not explain the standard model, but they're good for engineering gauge theories we can play with. And so what will happen was that certain degrees of freedom which care about these cycles, so they will...

**[00:39:40–00:40:17]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

The center of mass of the particles which represent those cycles will only propagate on R^4. Whereas the gravitons, for example, gravitons, which are kind of small strings, they will propagate in 10 dimensions, in all of the space 10 dimensions. So you can say, okay, statistically, if I have some life confined to a 4-dimensional plane inside a 10-dimensional space,

**[00:40:17–00:40:46]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

I mean, if I don't do anything too exciting, if I don't start, you know, maybe scattering things with the trans-Planckian energy, then those 10-dimensional gravitons, they basically don't notice what I'm doing here. And so the gauge theory can sort of live by on its own with gravity as being a background, not a dynamical participant. So that's the idea.


## §4 三种来源（二）：D-膜、轨道折叠与奇点上的几何工程

**[00:40:46–00:41:27]** §4 三种来源（二）：D-膜、轨道折叠与奇点上的几何工程 · 构造

So another way to engineer localized degrees of freedom is to use open strings. So Polchinski, approximately at the same time when, so this idea is called geometric engineering. And so what it actually, ultimately it also uses D-branes, but in different capacities. So maybe I should explain this.

**[00:41:27–00:42:02]** §4 三种来源（二）：D-膜、轨道折叠与奇点上的几何工程 · 构造

Okay, I'll explain this a little bit later. So here, in this approach, Polchinski said that, for example, in type IIA string theory or in type IIB string theory, so let's do this in type IIB. So we'll do this in type IIB. So this we'll do in type IIA, and this we'll do in type IIB, although things can be moved around by various string dualities. So in type IIB string theory, there are D-branes, so-called D3-branes.

**[00:42:04–00:43:20]** §4 三种来源（二）：D-膜、轨道折叠与奇点上的几何工程 · 构造

So these are the backgrounds in this theory which are described by allowing open strings whose ends belong to a submanifold of spacetime, specifically a four-dimensional submanifold. So this thing could be sitting inside the flat 10-dimensional Minkowski space, and you can have a stack of those brains, for example, and such brains. So at low energies, The dynamics of those open strings, so since they can have Ns on different members of the stack, they will organize themselves into N-by-N matrices. And so at low energies, this will give N=4 U(N) gauge theory. So it's overshoot. In my nomenclature, this is too much money, so 16 supercharges.

**[00:43:21–00:44:04]** §4 三种来源（二）：D-膜、轨道折叠与奇点上的几何工程 · 构造

But you can do the following trick, which is quite often done in string theory. And this trick is to do the orbifolding. So let me rewrite this cartoon. This is R^{1,3}. And then the transfer space is R^6, which I will write as R2 cross R^4. So there will be a blue R2.

**[00:44:08–00:45:29]** §4 三种来源（二）：D-膜、轨道折叠与奇点上的几何工程 · 构造

Orange R^4. And the beauty of string theory is that it allows you to study the geometries which look singular to a particle observer, but they're actually non-singular as string backgrounds. So what you can do, you can replace the flat R^4 by a conical space by taking the quotient of Euclidean space R^4 by by, let's say, finite group. And if this finite group is a subgroup of the group SU(2), which is in turn the subgroup of Spin(4), so the spin cover, the double cover of the group of Euclidean rotations of R^4 is Spin(4). So this Spin(4) is a product of SU(2)_L cross SU(2)_R, left and right.

**[00:45:29–00:46:34]** §4 三种来源（二）：D-膜、轨道折叠与奇点上的几何工程 · 构造

for the moment just labels so let's say that my group gamma is a subgroup of SU(2)_R then this quotient is formally speaking it's a singular Calabi-Yau twofold so it's so this group so this the demuncture is that the left SU rotates complex structures on R^4 The right SU preserves each complex structure. And so I'm using the subgroup of this right SU(2), so it preserves all the complex structures, and the complex structures preserves the so-called hyperkähler structure. So the symmetry of this space is less than that of flat space, and so the resulting supersymmetry of the theory on the stack of D-branes will be reduced, and so the lower energy

**[00:46:39–00:47:41]** §4 三种来源（二）：D-膜、轨道折叠与奇点上的几何工程 · 构造

theory is now N equals 2. So this orbifolding, roughly speaking, so orbifolding killed half of the supersymmetry. If I used general subgroup of the rotation group, just something which involves both left and right SU(2), I would have killed all supersymmetry. And so this is also possible to study, but then The theory which we'll get will be too complicated for us to study using these methods because those methods will not be available. But if I use this restricted subset of groups, then the theory which I will get will be of the class for which I can hope to use these tricks. And so this is the third construction. So the theory which we'll study will be kind of...

**[00:47:44–00:48:14]** §4 三种来源（二）：D-膜、轨道折叠与奇点上的几何工程 · 构造

So they have all these three descriptions. I drew this as Venn diagram because there are certain domains where these descriptions can be related one to another. They're not always dual to each other, not obviously dual to each other, but sometimes there are dualities which can help us, which can establish why. So the claim is that I'm talking about the same theory, just presented in different ways.


## §5 N=2 超代数、欧氏转动与拓扑扭曲

**[00:48:19–00:49:58]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

Okay, so this is for the general introduction. Right, and now to the observables. Maybe I want to discuss the observables and that will later motivate the origami. Okay, so let me say a few words about this 8 equals 4 plus 3 plus 1 business. So the conventional supersymmetry algebra is presented as the extension of the of the Poincaré algebra, of the algebra of translations and Lorentz transformations by all generators which transform in the spinor representation of the Poincaré group. So for example, N equals 1 will have spinors. So here, maybe it's better to use, okay, so there's a few painful topics like

**[00:49:58–00:51:23]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

going between Minkowski and Euclidean signature today I will kind of do it in a cavalier manner hopefully I will give more substance to this transformation later but so here just remind you so this pin cover of the group of Lorentz transformations or the connected part of the identity of the group of Lorentz assumptions is the group SL(2,C). So you see SL(2,C) by writing a four vector as a two by two matrix, call it X. So the way I presented, so this matrix is, as you can see, is Hermitian, right? And the norm, the Lorentz norm of the vector is essentially the determinant.

**[00:51:25–00:52:37]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

of this matrix X. So if I multiply X on the left by an SL(2,C) matrix, so it means it's a complex matrix of determinant 1, and multiply on the right by its Hermitian conjugate, then I preserve both the fact that X is Hermitian, and I preserve its norm. And so that's the way SL(2,C) acts on Minkowski space by Lorentz estimations, but as you can see, if I multiply, if I use instead of G, I use negative G, this estimation will not change, and so the group of, the Lorentz group is not SL(2,C), it's

**[00:52:37–00:53:03]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

It's roughly P, PSL(2,C). And so this is the two-to-one cover. When you go to, so now this left, so this group, SL(2,C), of course, has other representations. So this is some particular four-dimensional real representation, which is the Minkowski space itself, but it has other representations. And so there is a representation where G acts.

**[00:53:04–00:53:41]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

by G, and so this is called, let's say, left spinor representation, and so this is where my spinor Q alpha belongs. As a space, it is two-dimensional complex space, and so it has a basis which will be labeled by letter alpha, which takes two indices, two values, 1 and 2. But there is another representation where G acts by G dagger, I guess, inverse, and so this will be

**[00:53:41–00:54:17]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

called the right representation so to distinguish left from right we use the dotted index and so in the minimal supersymmetry you have generators which are which transform in the left representation and its conjugate the right representation so the algebra deform is this where where alpha alpha dot is precisely so this is the the way to well here I was talking about the vectors you can do the same thing for covectors so this is

**[00:54:17–00:54:59]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

What alpha-alpha dot means really? So P is momentum. So this is the conventional supersymmetry, okay? In N equals 2 case, you take two copies of that, so there is another index which will be traditionally put below for left spinors and up for right spinors, and the algebra will be just that. So roughly just take two copies of the same thing, but then this index I

**[00:55:00–00:55:37]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

transforms under another SU symmetry. So there is an additional symmetry, which is called R symmetry, but I will not call it R, I'll call it internal. So the index I transforms under that symmetry. So in Lorentz signature, things are kind of asymmetric. So there is a group SL(2,C) acting on spinors, and there is a group SU .

**[00:55:37–00:56:31]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

which acts on the copies of your supersymmetric algebra. But now let's do this in Minkowski, in Euclidean space without explaining why we allow to do that. We just do it formally. So on R^4 the same exercise works a little bit differently. So now let's call this X Minkowski. Now let's call this X Euclidean. So there is an extra I here. So now this guy, ah.

**[00:56:33–00:57:22]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

So now this guy is not Hermitian, right, because of these guys on the diagonal. Instead, it has a very interesting property that it is normal. So it's called normal matrix. In fact, if you multiply x by its conjugate, you get the same thing as if you multiply conjugate by x, the same thing as you get by computing the Euclidean norm.

**[00:57:24–00:58:55]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

times unit matrix. So the symmetry which preserves these relations is now the symmetry of multiplication by independent SU matrices on the left and on the right. So in other words, U left dagger U left is equal to 1, U right dagger U right is equal to 1. And so we get the map from SU(2)_L cross SU(2)_R to the group of rotations and this map is 2 to 1 again there is a minus 1 issue I can multiply both U left and U right by minus 1 it will not change this transformation but so now the if I want to mimic what I did here on Euclidean spacetime

**[00:58:55–00:59:34]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

Now my left and right spinors, they belong to two-dimensional representations of different groups. So they're just independent SU2s for independent groups. But the advantage is that now things start looking more symmetric. So the symmetry is really SU2 left cross SU2 right cross SU2 internal.

**[00:59:35–00:59:54]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

and so Q alpha i transforms in the two-dimensional representation of SU(2)_L, one-dimensional representation of SU(2)_R, two-dimensional representation of SU(2)_I and this guy transforms in this way

**[01:00:00–01:00:36]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

So now one can do the procedure which is called twisting. So I should say that I'm interested in the engaged theory on flat spacetime on R^4. So I'm not changing the theory, but I'm going to label things in a way which makes my analysis kind of easier. The price I pay is that I will not see the full symmetry, I will see only a subgroup of it.

**[01:00:40–01:02:02]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

so let me introduce the new group which will be let's say the product of SU(2)_diag which is a subgroup of SU(2)_L and SU(2)_I and SU(2)_R I will keep as it is so I just want to say that I will call this new Lorentz group and let me just see how things will transform under that group Well, so what does it mean? So it means that now, previously I had the two-dimensional representation of one SU in two-dimensional representation of another SU(2), but now I'm looking at the diagonal subgroup. So it means that I just take a tensor product of two two-dimensional representations and decompose them. Now, so if you remember, 2 times 2, so this is spin 1/2 plus spin 1/2, is 3 plus 1. So it's 1 plus 0 in terms of spins.

**[01:02:03–01:02:52]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

Now, what is 3 and what is 1? So, three-dimensional representation of SU(2)_diag, this is the space of self-dual two-forms. So, this is something we could work out, maybe, but let's not waste too much time. So, let's just take my word for it. So, this is an object which satisfies the self-duality condition. So, mu nu take four values.

**[01:02:56–01:04:41]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

Actually in my notation, 0, I should probably maybe call it 4. Sorry. So x0 is like ix4. Maybe this is a sign change. Okay, let's not change too many signs here. So, okay, so out of 2 x 2, which is 4-component object, the 3 components will be the self-dual 2-form and 1 is just a scalar, will be just a scalar, which I will call Q. So this is the famous Q which I started the lecture with. Now, on this side, the object which we get now transforms in a tensor product of two-dimensional representation of left SU2 and two-dimensional representation of the right SU2. And this is the same object as this X. So X transforms in a 2-2 representation.

**[01:04:42–01:05:16]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

And so this guy will be called Q̄_\mu. So it's a vector. And so this is 4 and this is 3 plus 1. So these are the eight supercharges of the N equals 2 supersymmetry rewritten in a spinor-free way. So I don't have to worry about spinors anymore. I can only deal with differential forms.


## §6 扭曲后的场表、BRST 与辅助场

**[01:05:17–01:06:58]** §6 扭曲后的场表、BRST 与辅助场 · 定义

and the advantage of that is that now the gauge theory and the N equals 2 multiplet the gauge fields belong to becomes pretty transparent so let me review that part of N equals 2 supersymmetry for you so gauge fields in twisted notation so there is a gauge field which for the purposes of this local discussion it's a one form valued in the Lie algebra there is some group G it's Lie algebra and this field transforms under the action of my scalar supercharged Q into a fermionic field Psi which is also one form valued in the Lie algebra but the difference is that this is a gauge field so gauge field transforms as a gauge field under gauge transformations while

**[01:06:58–01:08:35]** §6 扭曲后的场表、BRST 与辅助场 · 定义

Psi is the adjoint-valued one-form, so it transforms in adjoint under the gauge transformations. So this is boson, and this is fermion. Okay, so we can now continue, we can apply Q to this fermion Psi, and the result is the covariant derivative of a new object, the scalar. So this scalar also transforms in the adjoint representation, let me write the table, so there is A, there is sigma, there will be sigma bar, so there is psi, now remember I said that Q square should be equal to zero up to a symmetry, so let's check that this is still true, so if I apply Q square to A mu, I get D mu sigma, but this D mu sigma is really, it is the

**[01:08:35–01:09:18]** §6 扭曲后的场表、BRST 与辅助场 · 定义

transformation of the gauge field A mu under the gauge transformation generated by sigma. So this is infinitesimal gauge transformation. So what I said is true up to the gauge symmetry Q squares to zero. Okay, so this is already interesting because already this allows you, oh sorry, and then Q applied to sigma is zero.

**[01:09:18–01:10:45]** §6 扭曲后的场表、BRST 与辅助场 · 定义

So that already allows us to construct some observables, which will be annihilated by Q, and we can start building the action, but not full action, so we need more fields to provide for kinetic terms for fields, and so one of these fields is the field sigma bar, which has a superpartner eta, so I will write the Lorentz indices, that way you'll know what fields they are. So this is, so these are one forms. These are scalars valued in the complexified Lie algebra, scalars valued in complexified Lie algebra. So in the conventional path integral, in conventional path integral contour, sigma is complex conjugate to sigma bar. But this is a conventional path integral contour for the theory formulated in Lorentz and spacetime.

**[01:10:46–01:11:21]** §6 扭曲后的场表、BRST 与辅助场 · 定义

In Minkowski, in Euclidean space-time, one should really think of sigma and sigma bar as being independent real fields. This is unfortunately not as simple as it sounds, so we'll have to be a bit more careful about this, but this is at the time we'll face this when we'll write Lagrangian. So this guy, again, eta is now, it's a fermion, also varied in the forms, in the scalar fields.

**[01:11:23–01:12:40]** §6 扭曲后的场表、BRST 与辅助场 · 定义

So this is, and there is an auxiliary field, H_{\mu\nu}, so this is in self-dual two forms varied in the algebra, auxiliary boson, and there is a fermion. So all in all, so among the fermions, we have eight components, four here, one... and three and this exactly mimics the structure of the supercharges after in Twisse's formulation so these are fields but they're also supercharges and there's a reason for why there is such a match one silly reason is that you can act on on one of the scalar fields with all of your supercharges and produce the corresponding fermions so let me finish writing the action of the Q part of the superalgebra

**[01:12:43–01:14:21]** §6 扭曲后的场表、BRST 与辅助场 · 定义

So here again, so Q, if I apply Q squared to sigma bar, I will get not zero, but the commutator of sigma with sigma bar. But the commutator of sigma with sigma bar is the infinitesimal gauge transformation of sigma bar generated by sigma. And so similarly, so the supercharge, so the way the supercharge acts is, so Q maps The boson sigma bar to eta, and it maps the fermion chi plus to H, and then H is the commutator of this, and this guy. So I will not write the reverse arrow. So let's see how many components we have. So for the fermions, as I said, we have eight components valued in the Lie algebra. For bosons, I have...

**[01:14:21–01:14:58]** §6 扭曲后的场表、BRST 与辅助场 · 定义

four components for the gauge field. I have two components coming from the scalar sigma and sigma bar, and I have three components coming from the auxiliary field H. So there is a little bit of mismatch, like 9 versus 8, but we should think of this mismatch as having to do with the fact that there is a bosonic gauge symmetry, and so that effectively subtracts 1.

**[01:15:01–01:15:31]** §6 扭曲后的场表、BRST 与辅助场 · 定义

Another way to restore the symmetry is to do the proper gauge fixing, introduce BRST ghosts, so that would add the C ghost here, will be a scalar fermion, and then another pair of fields, c̄ and λ, so they will come in pair, will not spoil the matching. So in that way, you will have nine boson.

**[01:15:31–01:16:10]** §6 扭曲后的场表、BRST 与辅助场 · 定义

In total we have 10 bosons, 10 fermions. So with BRST, 10 bosons, 10 fermions. And so the path integral, the space of fields, has a kind of a precise match between the number of bosons and fermions, which is what you expect in supersymmetry. Supersymmetry means that there is a symmetry between bosons and fermions. But more importantly, the path integral measure can be interpreted

**[01:16:11–01:16:51]** §6 扭曲后的场表、BRST 与辅助场 · 定义

in the language of differential geometry. And so this is what I want to explain briefly. Yes, yes. So Q acts on, sorry, my mistake. Thank you. Thank you. Sure. Good, good, good point. So the short answer is that the Lagrangian, which we are yet to write, so this field will enter the Lagrangian without derivatives.

**[01:16:51–01:17:27]** §6 扭曲后的场表、BRST 与辅助场 · 定义

So it means that there is no propagation for this field. Equations of motion will allow to eliminate this field and write Lagrangian in terms of the fewer fields, but the algebra then will be closing only on shell. Say it again? Yeah, we still integrate over it. It's just that its propagator is ultra-local. It's a delta function.

**[01:17:28–01:18:20]** §6 扭曲后的场表、BRST 与辅助场 · 定义

so the field which the degree of freedom which this field represents cannot go from one point to another okay so let's discuss Lagrangian then so I will do it for this for the theory so this is the theory which I described I mean the fields which or the theory which I described I call this is a kind of minimal set of fields given the gauge symmetry so sometimes such a theory is called pure N equals 2 super Yang-Mills


## §7 N=2 拉氏量：Q 恰当项、应力张量与降算子

**[01:18:28–01:19:03]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

with gauge group G. So it's a kind of a minimal building block. The theories which we will be studying, quiver theories, will have additional fields called hypermultiplets. We'll get to them later. So let me just first study the pure theory. And so I want to write the Lagrangian. My Lagrangian will have two parts. It will have the part which will be annihilated by Q, up to total derivative, and the part which will be

**[01:19:03–01:19:54]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

manifestly Q-exact. So this is Q-closed, but not exact. So I want to discuss something before I present this in detail. I want to discuss the procedure which you often find in theories with such structure, with scalar supercharge, and that's called the cohomological descent. So suppose you found an observable.

**[01:19:54–01:20:50]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

I will call it O0, which is annihilated by Q. So an example of such an observable in our story would be, take a polynomial, so P, in other words, P is a Casimir, it's a joint invariant on the Lie algebra, and just substitute into this polynomial the value of the field sigma at the point X. So that's a local observable.

**[01:20:50–01:21:31]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

And because I chose this polynomial to be a Casimir to be invariant at the gauge transformations, this is a gauge invariant observable. So it's a good observable. Good observable. Now, in conventional quantum field theory, if you have a scalar field which is, which enter, so there is a kinetic term for the scalar field, typically a polynomial built out of the scalar field might not be good observable because of the singularities of the short distance.

**[01:21:32–01:22:05]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

operator-product expansion. But in our story, we will see that sigma itself has no singularities. Sigma with itself has no singularities. So a posteriori, this will be justified. But for the moment, let's just treat formally. Now, because sigma field is annihilated by Q, my observable O sub P is a good observable. It is annihilated by Q. So it's an example. So for every polynomial, I have an observable like this.

**[01:22:05–01:23:33]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

Now let me act on this observable by the de Rham differential in spacetime. So I'm differentiating with respect to the position of the point X. Well, in general, you might get a new observable, but in theories where, so the main, okay, yeah, maybe I should stay here. So if L0 is not just Q-closed, and not Q-exact, but it is also topological. It means that it is independent of the spacetime metric. Then if your Lagrangian has this structure, then the stress tensor of your theory, which is the variational derivative of your Lagrangian with respect to the metric, is Q-exact, where G_{\mu\nu} is a variation of the fermion.

**[01:23:37–01:24:08]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

So I'm using the fact that my scalar, my supercharged Q was defined in a way which did not use the metric. And you might worry that the space of fields which I have, well, it has some potential dependence on the metric because there are self-dual forms. But the point is that the self-dual forms themselves might depend on the metric. So if I vary the metric, the notion of self-duality might change. But the fact how the fermionics

**[01:24:08–01:24:40]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

So the rule to form transforms in the bosonic, so the rule to form doesn't change. And so this way Q remains independent of the metric. So the key feature is that if all the metric dependence is hidden in the Q exact term, then changing the position of a point of a Q closed observable cannot change its Q cohomology class. So this is maybe a...

**[01:24:40–01:25:06]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

A bit philosophical, but in practice you can do this pretty straightforwardly. You can find an observable, let me call it psi 1, such that its Q variation gives you the derivative of the zero observable. And this is one form, this is Q form, zero form, so it means that now if you have a cycle, closed cycle,

**[01:25:10–01:26:05]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

Then the integral, the period of this Psi-1 form along the cycle will be Q-closed. So that way, out of zero observable, we produced another observable, which is now associated to one cycles. But we can continue. So I can now compute the derivative of Psi and get commutator of Psi-2. I can compute the derivative of Psi-2.

**[01:26:08–01:26:42]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

so this will give me candidate action and so this there is a way to construct those closed but not exact terms by starting with local observables and producing the building blocks for the actions so the standard N equals to Lagrangian is constructed in this way by starting with the polynomial P which has this following form so you take a quadratic Casimir

**[01:26:47–01:27:26]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

For the simple algebra, it is unique up to normalization. So this normalization is called τ. τ is a complex number. And for the theory, so defined to be well-defined, ultimately, the imaginary part of τ should be positive. So if you do this computation, I'll leave it for today. I will leave it as an exercise. Tomorrow, I will tell you what this is. So let me now tell you what psi is, the remaining part.

**[01:27:39–01:28:50]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

So I'll just write the formula and I will unpack it tomorrow. So psi, so it's trace. So there are three, basically three terms. So this is written in components in, I mean, more invariantly, this is equal to trace chi wedge IF psi star.

**[01:29:03–01:29:34]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

So the spacetime metric enters in this formula, so explicitly in the form of the density for the eta sigma sigma bar term. For the kinetic term, connecting psi and sigma bar. And here, the conformal class of the metric is used. So E0 squared is just a real parameter.

**[01:29:42–01:30:38]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

So tomorrow we will unpack what it is and what we'll get when we eliminate the auxiliary field and how to play with the parameters of this part of Lagrangian to make the path integral computable. Okay, yes, sure. So we have some time for questions. My question is that for the auxiliary field, the two-form field, do I have a gauge symmetry for that? The two-form field, H, nu, nu+, do I have a... Two-form? Yeah, self-dual two-form, yes. Do I have a gauge symmetry for that? Like, equal to... So this guy is...


## §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜

**[01:30:39–01:31:21]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

So it, yes, so it lives in the adjoint representation, also H. Oh, no, I mean. So they all transform in the adjoint representation of the gauge group. I mean, does it have a, like, U1, like, H mu nu equal to, like, D1 form, something like that, because it's two form. No, no, no, it's a, no, this is just, this is the only gauge symmetry it has. You see, it carries non-Abelian gauge index.

**[01:31:21–01:32:14]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

So it's very hard to make it transform on anything else. Some more questions? If you like, I can write it with more components. So chi mu nu is chi A mu nu. So plus is just a feature that, so as dependence of mu nu goes, it obeys this algebraic constraint, but it carries the Lie algebra index. Any other questions?

**[01:32:20–01:32:57]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

So is this part of discussion works only on like flat spacetime or... So this discussion works on any spacetime, so any x, it doesn't have to be flat. It's just that when x is not flat, the theory defined in this way and the theory defined using spinors in the original formulation are different theories. Oh, okay. So more questions? Yes.

**[01:33:06–01:33:41]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

Yeah, so earlier when you talked about taking the volume of the Calabi-Yau manifold to infinity, when you tried to increase that, you said that the gravitational degrees of freedom, they just act as background for the gauge fields in R^4. Why is that the case? Is there additional restrictions that one has to impose so that these are not dynamical in R^4? So, one principle you can try to solve them

**[01:33:42–01:34:10]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

I mean, it's really a feature of the approximation. So I'm studying gauge theory in the range of energies which are smaller than the Planck energy. So I'm just, you can try to estimate the amount of gravitational radiation that the localized source of co-dimension 6 emits in 10-dimensional space time.

**[01:34:10–01:34:44]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

So it should scale as some power of the energy of the source with the Planck mass being a denominator. So if my energies are smaller compared to the Planck mass, then I'm fine. And this is why in the, you know, in everyday world, we don't observe the violations of energy conservation, even though most likely we live on the submanifold of a high-dimensional spacetime. Just that we don't have enough energy to excite something and to emit into the bulk.

**[01:34:45–01:35:46]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

It's a fifth dimension or something. So by the very beginning of the lecture, you mentioned we do the compatifying to a M6 space, and then the two cycles on the M6 could be seen as the gauge, right? It leads, so the two cycles... inside M6, they're responsible for the non-trivial gauge symmetry remaining in four dimensions. Yes. Okay. So can I say I take the Minkowski spacetime as the base space and the M6 as the fiber and I... So it could be much more... Yeah, it's a... Okay. Maybe it's a good... I mean, it's a good part of the... There's some historic history there. So how people thought...

**[01:35:46–01:36:29]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

Where do the gauge fields come from? So mathematically, gauge field, let's say G gauge field, so G gauge field, it's a one form valued in G, but it's one form not on spacetime, but on the principal bundle. So there is a hidden space with the fiber being the group itself.

**[01:36:29–01:37:02]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

standard construction. And so what I'm describing here, in a sense, can be phrased in this language. But it's very different from the construction where the gauge group is engineered from the Calabi-Yau. Because, first of all, this P, the fiber, is G, right? So G could be of dimension 248, for example. So G is E8. So the principal bundle here has a huge dimension.

**[01:37:02–01:37:35]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

248 plus 4, much larger than 10, right? So somehow, having the Calabi-Yau is a different way of engineering the symmetry, and it uses, in a sophisticated way, string theory. So I did not explain how it goes, but roughly speaking, this Calabi-Yau encodes the Dynkin diagram of the group G.

**[01:37:35–01:38:04]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

Unfortunately, unfortunately, I mean, you cannot see the symmetry itself emerging in a simple way. It's a very non-trivial duality, which actually was discovered mathematically. We will discuss that. So part of that is the so-called McKay duality. It's duality between the simple Lie groups and Kleinian singularities. So they're precisely those sort of faults of the type I was mentioning earlier.

**[01:38:05–01:38:33]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

So string theory gives a kind of a physical realization of this duality by saying that if you have strings propagating on such singularity, then the low energy modes will correspond to the gauge bosons of symmetry G. But it's a very tricky statement. So if you just make the Calabi-Yau fiber over R^4, it will not reproduce all of the structures.

**[01:38:33–01:38:58]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

So Calabi-Yau fibering over R^4, it's part of the gravity business. That's part of the gravitational dynamics. But this dynamics, it's a gauge dynamics which is additional to gravity dynamics. And so it's a slightly different story. But we will be fibering Calabi-Yau over R^4 in our lectures because we will use...

**[01:38:58–01:39:34]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

This little gravity has to show to simplify the analysis of gauge theory. So we will use that trick, but differently. Maybe time for coffee? Yes, yes. Right, right. So that's what I was saying, that if I was to do this in field theory, that would be a singular thing to do. Field theory is ill-defined on such spaces, but string theory is well-defined.

**[01:39:34–01:40:02]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

And what happens is that not only closed strings are well defined, but also these D-branes, which are open strings with some boundary conditions, can be placed exactly at the singularity. And when they're placed exactly at the singularity, the type of gauge theory you get on those D-branes will be of the quiver type, which we will discuss. So that's exactly what we will be doing.

**[01:40:03–01:40:33]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

Let's take one more, because I promised here. We have the action on the content field by the scalar supercharge. What if we act on the one form, two form, and what's the further meaning of it? Right, so these other supercharges, so Q-bar and Q-plus, they also act on those fields. I mean, if I were to write the whole...

**[01:40:33–01:41:03]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

table of transformations, it will have taken all the blackboard. It's just that I will not use that in my lecture, so that's why I don't try it. But you can, I mean, you can reconstruct them. The main thing is that in these twisted notations, the superalgebra is very simple. The anticommutator was Q with Q̄_\mu is translation in the mu direction, and the anticommutator of Q^+_{\mu\nu} with Q̄_\lambda is

**[01:41:03–01:41:26]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

epsilon, mu, nu, sorry, mu, nu, lambda, rho, B sub rho. Further questions can be postponed to coffee time, I think. Let's thank Nikita again. And then we meet again at...
