# Nikita Nekrasov, Pre-Strings 2026, Supersymmetric Gauge Theories, Localization, and Gauge Origami · 第 1 讲（1/5）— 英中对照

英文＝转写纠错稿，中文＝对照本课程 BLK-004 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。
本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。


## §1 为什么学规范理论：禁闭、质量缺口与低能自由度

**[00:00:01–00:00:53]** §1 为什么学规范理论：禁闭、质量缺口与低能自由度 · 引子

> So I'm going to talk about gauge theories and various interesting topics related to them Supersymmetry, localization, integrability, strings, and gauge origami So it's a lot of topics, lots of formulas, so let's get started Why gauge theories?

那么我要讲的是规范理论和与它们相关的各种有趣话题：超对称、局域化、可积性、弦，以及规范折纸。所以话题很多，公式也很多，那我们开始吧。为什么要讲规范理论呢？

**[00:01:01–00:01:59]** §1 为什么学规范理论：禁闭、质量缺口与低能自由度 · 引子

> well in the last 50 or so years it so happened that these are basically the only quantum field theories which make sense and these are the building blocks of our understanding of the fundamental properties of elementary particles so it's a kind of a language that we so far we haven't found a better language for description of the nature so that's why you should learn about them now despite various very successful predictions which were confirmed by experiment and also that way around certain experimental observations which were explained by by gauge theories there's still a lot we don't understand analytically so we have lots of tools for

嗯，在过去大约 50 年里，情况恰好是：它们基本上是唯一说得通的量子场论，也是我们理解基本粒子基本性质的基石。所以这是一种语言，到目前为止我们还没有找到更好的描述自然的语言，所以你们现在就应该了解它们。尽管有各种非常成功的预言得到了实验证实，反过来，也有一些实验观测被规范理论解释了，但仍有很多东西我们无法从解析上理解，所以我们有很多工具来

**[00:01:59–00:02:54]** §1 为什么学规范理论：禁闭、质量缺口与低能自由度 · 引子

> computing things in gauge theories, especially in recent years with the advancement of computational power and also algorithms, I should say, gauge theories defined as the limits of lattice gauge theories have been advance to the point that they make predictions which computations which are really comparable to what nuclear physicists measure in laboratories so in some sense we know they are right building blocks for this description of nature at least in the wide range of energies but we would like to understand certain phenomena in a more systematic way analytically

在规范理论中计算东西，尤其是近年来，随着计算能力、还有算法的进步，我得说，被定义为格点规范理论极限的规范理论已经进步到了这样的程度：它们做出的预言、进行的计算，真的可以与核物理学家在实验室里测量到的东西相媲美。所以在某种意义上，我们知道它们是描述自然的正确基石，至少在一个很宽的能量范围内。但我们希望以更系统的方式、从解析上理解某些现象

**[00:02:54–00:03:23]** §1 为什么学规范理论：禁闭、质量缺口与低能自由度 · 引子

> or scientifically I would say as opposed to just being able to compute things on the computer using some approximation which we don't really understand very well so it's a the situation here is much better than the situation with AI I would say so the the complexity of you know large language models is such that we don't understand how they work or neural networks in general so here

或者从科学上讲，我会说，而不是仅仅能用某种我们其实并不太理解的近似在计算机上计算东西。所以这里的情况比 AI 的情况好得多，我会说。所以你知道，大语言模型的复杂性是这样的：我们不理解它们是如何工作的，或者一般而言神经网络是如何工作的。所以在这里

**[00:03:24–00:04:01]** §1 为什么学规范理论：禁闭、质量缺口与低能自由度 · 引子

> I mean, these models, the lattice approach to gauge theory, you know, it's older, and it was developed in a different way, so there is a hope that that can be understood, but there is also a desire to use maybe other methods available to theoretical physicists to understand certain phenomena, and one of these phenomena is the confinement and the generation of mass, or mass gap.

我是说，这些模型，规范理论的格点方法，你知道，它更早，而且是以不同的方式发展起来的，所以有希望它能被理解，但也有一种愿望，想用理论物理学家可用的其他方法去理解某些现象，而其中一个现象就是禁闭以及质量的产生，或者说质量间隙。

**[00:04:01–00:04:43]** §1 为什么学规范理论：禁闭、质量缺口与低能自由度 · 引子

> The problem which I mentioned here is roughly the following. The way we define gauge theory suggests that in certain viewpoint on nature, fundamentally, the carriers of strong force and weak force are massless vector particles. But at low energies, we don't see those particles. In fact, when Yang and Mills introduced the theory, which is the classical version of the theory which I'm going to talk about in

我在这里提到的问题大致如下。我们定义规范理论的方式表明，在看待自然的某种观点下，从根本上说，强力和弱力的载体是无质量的矢量粒子。但在低能量下，我们看不到这些粒子。事实上，当 Yang 和 Mills 引入这个理论时——它是我将要讲的这个理论的经典版本——那是在

**[00:04:43–00:05:13]** §1 为什么学规范理论：禁闭、质量缺口与低能自由度 · 引子

> In the 50s, the first criticism came from Pauli who said that your theory predicts massless spectra particles and there are no such particles. So how can you reconcile this with the nature? And C. N. Yang who passed away actually recently said that, well, he doesn't know how to solve this problem. It's probably a complicated dynamical question. And then he actually basically stopped working on this theory.

50 年代，第一个批评来自 Pauli，他说你的理论预言了无质量的谱中的粒子，而这样的粒子并不存在。那么你怎么能让这与自然相协调呢？而最近刚去世的 C. N. Yang 说，嗯，他不知道如何解决这个问题。这大概是一个复杂的动力学问题。然后他实际上基本上停止了对这个理论的研究。

**[00:05:13–00:06:01]** §1 为什么学规范理论：禁闭、质量缺口与低能自由度 · 引子

> Later, much later, I would say 20 years later, it was understood that the properties of the theory change with energy. So at high energy, small distances, the theory is described in terms of gauge fields, which I will review what they are in terms of gauge fields, mathematically known as connections.

后来，很久以后，我会说 20 年后，人们才明白理论的性质随能量而改变。所以在高能量、短距离下，理论是用规范场来描述的——我会复习一下规范场是什么——数学上称为联络。

**[00:06:06–00:06:47]** §1 为什么学规范理论：禁闭、质量缺口与低能自由度 · 引子

> At lower energies, so the gauge fields at high energy, they look like massless fields of spin 1. There are also matter fields of spin 1/2, but let me not pay too much attention to them. At lower energies, we don't have massless fields, we have massive fields, mostly, of various spins, and they don't have...

在较低能量下，所以在高能量下规范场看起来像自旋 1 的无质量场。也有自旋 1/2 的物质场，但让我不要太关注它们。在较低能量下，我们没有无质量场，我们有的主要是各种自旋的有质量场，而且它们没有……

**[00:06:48–00:07:26]** §1 为什么学规范理论：禁闭、质量缺口与低能自由度 · 引子

> transformation, they don't have charges under the symmetries, so these are charged under some symmetry group G, and at low energies we see mostly massive fields which are G-neutral. So the fact that there is some non-abelian underlying group we did use indirectly. So the question which is, the general question is what are the degrees of freedom which we should describe the low energy

变换，它们在对称性下没有电荷——所以这些在某个对称群 G 下带电荷，而在低能量下我们看到的主要是 G 中性的有质量场。所以存在某个非阿贝尔底层群这一事实，我们确实是间接用到的。那么问题，一般的问题是：我们应该用哪些自由度来描述低能量

**[00:07:27–00:07:55]** §1 为什么学规范理论：禁闭、质量缺口与低能自由度 · 引子

> Low energy degrees of freedom. So what are the variables in which to describe low energy degrees of freedom? And how to describe this transition from one type of theory at high energies at short distances to a different type of theory at low energies at large distances? So that's a very complicated question. Despite the fact that we have numerical evidence that this is what's going on, to make it really rigorous has not been.

低能自由度。那么，用什么变量来描述低能自由度？以及如何描述从高能量、短距离下的一类理论到低能量、长距离下的另一类理论的这种转变？所以这是一个非常复杂的问题。尽管我们有数值证据表明情况就是如此，但要让它真正严格，还没有做到。


## §2 超对称作为计算工具：局部化原理与 Q 上同调

**[00:07:55–00:08:24]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

> Well, people haven't succeeded yet. There are some prizes promised for making this mathematically rigorous. It's under some conditions. But as usual, so in physics or in mathematics or in life, if somebody gives you a problem and it has a kind of short formulation, like here I basically use just one blackboard.

嗯，人们还没有成功。有一些为让这件事在数学上严格化而承诺的奖金。它要满足某些条件。但像往常一样，所以在物理中、或在数学中、或在生活中，如果有人给你一个问题，而它有一种简短的表述，就像这里我基本上只用了一块黑板。

**[00:08:24–00:08:56]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

> usually it means that the problem will be very complicated to solve but if you spend more time and trying to you know organize the problem and maybe put a bit more effort into defining the problem maybe the solution will be easier and so supersymmetry at this level comes as a way of maybe generalizing the problem making making it look more complicated first because you need to more

通常这意味着这个问题解起来会非常复杂，但如果你花更多时间，试着你知道把问题整理起来，也许再多花一点力气去定义问题，也许解就会更容易。所以在这个层面上，超对称作为一种可能推广问题的方式出现，先让它看起来更复杂，因为你需要更多

**[00:08:56–00:09:56]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

> data to define what supersymmetry is and what are the supersymmetric gauge fields but then the payoff is that you get better control at what you're computing and so today supersymmetry will be just used as a computational tool but of course there is a flip side to that so if you sometimes so there is a little bit of governance here so if you if you can print money your life gets easier but if you print too much money then money become worthless so so here with supersymmetry if you add a little bit of supersymmetry your I mean your problem is still complicated but still rich if you add too much supersymmetry

数据来定义什么是超对称、什么是超对称规范场，但回报是你在计算时能更好地掌控。所以今天超对称只会被当作一种计算工具来用，但当然这有另外一面。所以如果你有时候——这里有一点治理的意味——所以如果你能印钱，你的生活会更容易，但如果你印太多钱，钱就会变得一文不值。所以在这里，对超对称，如果你加一点超对称，我是说你的问题仍然复杂但仍然丰富；如果你加太多超对称

**[00:09:56–00:11:19]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

> you kind of the things which you can compute become almost trivial so it's a so this there is a good balance and so it turns out that in four dimensional in four dimensions the kind of a good middle ground is N equals one or N equals two supersymmetry so this is minimal this is kind of extended but not maximal So this is less than N equals 4, which is maximum supersymmetry. And so the theories which I'm going to discuss in these lectures would be in the middle, in this table. It's still a very rich class of theories. There are certain features of the standard model which cannot be understood within this class. So we are losing something by working here and not here, for example.

你能算的东西就变得几乎平凡了。所以这是一个很好的平衡。所以事实证明，在四维中、在四维中，一种好的中间地带是 N 等于 1 或 N 等于 2 超对称；所以这是最小的，这是某种扩张但不是最大的。所以这比 N 等于 4 小，N 等于 4 是最大超对称。所以我在这些讲座中要讨论的理论会在这张表的中间。这仍然是一个非常丰富的理论类。标准模型有某些特征无法在这个类中被理解。所以例如，在这里工作而不在那里工作，我们正在失去一些东西。

**[00:11:20–00:11:57]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

> In some sense, it's a good starting point. So if you understand everything about N equals 2 supersymmetric theories, if you like, you can break supersymmetry and go to N equals 1 or N equals to 0. So this is the real world. Now, why N equals 2 supersymmetry is nice, there is a mathematical reason for that, and we will review this when we get a bit of formalism. So it has to do with symmetries.

在某种意义上，这是一个很好的出发点。所以如果你理解了关于 N 等于 2 超对称理论的一切，如果你愿意，你可以破缺超对称，走到 N 等于 1 或 N 等于 0。那么这就是真实世界。现在，为什么 N 等于 2 超对称好，这有一个数学上的原因，我们等讲到一点形式体系时会复习这个。所以它与对称性有关。

**[00:11:57–00:13:06]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

> of the four-dimensional spacetime, so the fact that we have four translational symmetries, so that, yes, I should have said that. So the minimal supersymmetry has four supercharges, four odd generators, this has eight odd generators, so this has 16. So this eight split as four plus one plus three, in certain way of counting things. So four have to do with four translations. And three have to do with the fact that the rotation group of our four splits in Euclidean signature as a product of two SU groups. And so both of them are three-dimensional. And so in the way which I will explain, so these three is

四维时空的对称性，所以我们有四个平移对称性这一事实——是的，我本应该说过这一点。所以最小超对称有四个超荷、四个奇生成元，这个有八个奇生成元，而那个有 16 个。所以这八个在某种计数方式下分成四加一加三。所以四个与四个平移有关。而三个与如下事实有关：我们的四维在欧氏符号下的旋转群分解为两个 SU 群的乘积。而它们两个都是三维的。所以按照我将要解释的方式，这三个是

**[00:13:06–00:13:37]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

> is a three-dimensional representation of one of those groups. It doesn't matter which one. So if you change the orientation of R^4, this splitting will change. And this one is the kind of distinguished in certain viewpoint, distinguished odd generator, which you can use as a differential in a certain computational scheme, which we will be employing. So this one is like de Rham differential.

是其中一个群的三维表示。是哪一个并不重要。所以如果你改变 R^4 的定向，这个分解就会改变。而这一个是某种观点下特别受青睐的、特别的奇生成元，你可以在我们将采用的一种计算方案中把它当作微分来用。所以这一个就像 de Rham 微分。

**[00:13:42–00:14:59]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

> so the advantage of supersymmetric approach in this way becomes the advantage so working with supersymmetry versus non-supersymmetry is like studying integration of differential forms versus integration of measures so with differential forms we have de Rham differential, we can integrate by parts. And so there are many nice things which are available if we are living in the world of differential forms. If we just have kind of maybe a metric or a measure on some space, it's much more difficult. But of course, if you have developed this formalism, a subset of observables from that formalism,

所以超对称方法的好处以这种方式就体现为：用超对称工作相对于不用超对称，就像研究微分形式的积分相对于研究测度的积分。有了微分形式，我们有 de Rham 微分，我们可以分部积分。所以如果我们生活在微分形式的世界里，有很多好东西可用。如果我们只是有某种度量，或者某个空间上的测度，那就困难得多。但当然，如果你发展出了这套形式体系，来自那套形式体系的一部分可观测量

**[00:14:59–00:16:29]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

> will be the usual observables of the conventional probability theory or quantum field theory. So, okay, so that's one introductory remark. So the second thing which we gain by working supersymmetrically, so as I mentioned there is this integration by parts business and there are more sophisticated versions of this argument which lead to, so this, the sum generalization leads to the localization program, so if you're, so in, so this differential D, this operator D in the field theory language is usually called by the letter Q, so if you, if you have in your theory an odd, odd means fermionic, charge Q such that Q squares to zero,

将要是常规概率论或量子场论的通常可观测量。所以，好，这是一点引子。那么第二件我们通过超对称地工作获得的东西，正如我提到的，有这套分部积分的做法，而这个论证有更精细的版本，它们导向——这种、这种推广导向局域化纲领，所以如果你、所以在，所以这个微分 D，这个算子在场论语言中通常用字母 Q 来称呼，所以如果你在你的理论中有一个奇的——奇意味着费米性的——荷 Q，使得 Q 的平方为零，

**[00:16:29–00:17:10]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

> modulo symmetries, let's say. So here by symmetries, I mean both gauge symmetries and global symmetries. And so it means that if you work in the sector of your theory, which is where you only look at this symmetric observables, then so this Q acts as a differential. And so the natural thing to do is to study the cohomology. And you can study cohomology at the level of states.

模去对称性，这么说吧。所以这里的对称性，我指规范对称性和整体对称性两者。所以这意味着，如果你在你的理论的一个扇区中工作——也就是你只看这些对称的可观测量——那么这个 Q 就充当一个微分。所以自然要做的事情是研究上同调。你可以在态的层面上研究上同调。

**[00:17:11–00:18:30]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

> and at the level of observables, operators. And so for this to be a symmetry, so this charge being a symmetry means that the Lagrangian of your theory itself is the, well, it doesn't have to be Q annihilated, but it has to be annihilated up to a total derivative. So this is the, so let's say that we work on space time X. So here X was R^4, but you can imagine working on more general space times. So imagine that we have a quantum field theory, so some integral over some fields, bosonic and fermionic, and we have the measure involves the, so this is the kind of Euclidean path integral.

以及在可观测量、算子的层面上。所以要使这是一个对称性，也就是这个荷是一个对称性，意味着你理论的拉格朗日量本身是——嗯，它不必被 Q 湮灭，但它必须被湮灭到一个全导数为止。所以这是，那么假设我们在时空 X 上工作。这里 X 曾是 R^4，但你可以想象在更一般的时空上工作。所以设想我们有一个量子场论，即对某些场、玻色场和费米场做某个积分，而测度涉及，所以这是那种欧氏路径积分。

**[00:18:31–00:19:02]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

> with the measure having the exponential negative action, the action being the integral of sub-Lagrangian over spacetime. And so I view the Lagrangian as a full form here. So this is slightly unconventional. In textbooks, you would read that the Lagrangian is a density. The issue is the transformation property under the parity reversal, under the change of orientation. So let me fix.

测度带有指数上的负作用量，作用量是拉格朗日量在时空上的积分。所以这里我把拉格朗日量看作一个全形式。所以这稍微有点不合常规。在教科书里，你会读到拉格朗日量是一个密度。问题在于宇称反演下、在定向改变下的变换性质。所以让我固定

**[00:19:02–00:19:41]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

> The orientation of spacetime. So I assume it's orientable and I fix the orientation. So then the distinction between densities and four forms disappears. And so I want this Lagrangian to be Q invariant, maybe up to total derivative. Let me assume that spacetime has no boundary. So then what we can study are the correlation functions of observables, which are

时空的定向。所以我假设它是可定向的，并且我固定定向。那么密度和 4-形式之间的区别就消失了。所以我希望这个拉格朗日量是 Q 不变的，也许差一个全导数。让我假设时空没有边界。那么我们可以研究的是可观测量的关联函数，它们是

**[00:19:44–00:20:21]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

> So here I'm looking at a normalized correlation function. And so I want these observables to be invariant under the action of Q. So let's say we start with local observables, so something which can be inserted at points in spacetime. And so the fact that these are Q-closed, so they commute with Q, commute or intercommute depending on whether they are bosonic or fermionic.

这里我看的是一个归一化的关联函数。所以我希望这些可观测量在 Q 的作用下是不变的。那么假设我们从局域可观测量开始，也就是可以插入到时空中的点上的东西。所以这些是 Q-闭的这一事实——它们与 Q 对易，或者根据它们是玻色性的还是费米性的而反对易。

**[00:20:23–00:21:15]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

> and the fact that the action itself is Q-closed actually gives you a tool for simplifying the path integral enormously, namely you can add to the action something which is Q-exact, in fact maybe I have a family of operators I could use, so I can modify my action and formally the correlation function of my observables will not change.

而作用量本身是 Q-闭的这一事实，实际上给了你一个极大简化路径积分的工具：你可以向作用量添加某个 Q-恰当的东西；事实上也许我有一族可以用的算子，所以我可以修改我的作用量，而在形式上我的可观测量的关联函数不会改变

**[00:21:15–00:22:03]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

> under this modification because of the analog of the infinite dimensional analog of Stokes formula. So if I assume that the space of fields has no boundaries, so here in this example, think of the integral being the space of fields. And so if I assume that the space of fields has no boundary, then this is the infinite dimensional version of Stokes formula.

在这个修改下，因为斯托克斯公式的类比——无穷维的类比。所以如果我假设场空间没有边界——在这个例子中，把积分所在的空间想成场空间。所以如果我假设场空间没有边界，那么这就是斯托克斯公式的无穷维版本。

**[00:22:04–00:22:42]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

> So, taking the derivative of the expectation value defined in the theory with the modified action with respect to those couplings will bring down something Q-exact, and because these all themselves are Q-closed, the variation can be written as Q of something, and by this rule, it will just vanish. Now, of course, there are some exceptions to every nice rule, so sometimes

那么，对用修改后作用量定义的理论中的期望值关于这些耦合求导，会带下来某个 Q-恰当的东西，而因为这些本身都是 Q-闭的，这个变分可以写成 Q(某个东西)，而按这条规则，它就只会消失。当然，每条好规则都有一些例外，所以有时候

**[00:22:43–00:23:47]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

> This is too naive. Sometimes there is effectively there is a boundary in the field space. And so there are some corrections then coming from the boundary terms. So these lead to the interesting anomalies. But let's assume that we're in a simple situation. So then if you can find psi, so now since you have a freedom in the choice of the action, You might try to tune the parameters in the action so as to make the measure concentrated at special fields. So now let's say, roughly speaking, I'm sending T to some infinite value, and so the measure gets concentrated. And so instead of the infinite dimensional integral I start with, I may end up with integration of something over some finite dimensional.

这就太天真了。有时候实际上场空间中有边界。所以会有一些来自边界项的修正。这些导致有趣的反常。但让我们假设处在一种简单情形中。那么如果你能找到 psi，——那么既然你在作用量的选择上有自由，你可能会尝试调节作用量中的参数，使测度集中在特殊的场上。那么现在这么说，粗略地说，我把 T 送到某个无穷大的值，于是测度就集中了。所以不再是我一开始的那个无穷维积分，我可能最终得到某个东西在某个有限维的

**[00:23:49–00:26:03]** §2 超对称作为计算工具：局部化原理与 Q 上同调 · 构造

> subset of fields, or maybe a quotient of the subset of fields by the residual gauge symmetry. So this is actually exactly what will happen in the rich class of N equals 2 supersymmetric theories, which will allow us to define computable partition functions and expectation values. So in these lectures, so I will talk about the class of N equals 2 gauge theories called quiver. In fact, they're called asymptotically superconformal quiver gauge theories. The interesting thing is that, so we will be able to do computations in these theories, sort of starting from nonabelian gauge theory formulation. And among other things, we will arrive

场子集上的积分，或者也许是场子集模去剩余规范对称性的商。所以这实际上正是将要在那一大类 N 等于 2 超对称理论中发生的事，它将让我们能够定义可计算的配分函数和期望值。那么在这些讲座中，我将谈论叫作箭图的这一类 N 等于 2 规范理论。事实上，它们被称为渐近超共形箭图规范理论。有趣的是，我们将能够在这些理论中做计算，有点从非阿贝尔规范理论表述出发。而且除其他以外，我们将到达


## §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程

**[00:26:04–00:26:51]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

> at the effective low energy description, which will be generically abelian. So it partially will fulfill the goal of this grant program. Namely, we will be able to see how the non-abelian microscopic description gets translated into something effective, which is very low energies.

有效的低能描述，它将一般是阿贝尔的。所以这将部分实现这个资助项目的目标。也就是说，我们将能够看到非阿贝尔微观描述如何被转换成某种有效的东西，也就是非常低能量的东西。

**[00:26:51–00:27:22]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

> So there are additional steps one could make which are less rigorous at this stage in my life, let's say, which will actually also allow you to break supersymmetry further and see how the mass gap develops, so how the massless fields which we'll see in this description disappear and get replaced by massive fields which we expect to see in more realistic gauge theories.

所以还可以走一些额外的步骤，在我人生的这个阶段，可以说它们不那么严格，这些步骤实际上也会让你能够进一步破缺超对称，并看到质量间隙如何发展，也就是我们在这个描述中看到的无质量场如何消失，并被我们预期在更现实的规范理论中看到的有质量场所取代。

**[00:27:22–00:27:50]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

> I will not be talking about that because this is not, as I said, it's not yet the level of rigor which I would be happy with. But nevertheless, it's just a justification for why this is interesting. On the other hand, there are interesting conjectures in string theory community which relate the same class of gauge theories to certain constructions of string theory, which I will review.

我不会谈这个，因为这不是，正如我所说的，它还没有达到我会满意的严格程度。但不管怎样，这只是说明为什么这有趣的一个理由。另一方面，弦理论界有一些有趣的猜想，它们把同一类规范理论联系到弦理论的某些构造，我会复习这些。

**[00:27:50–00:28:41]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

> The computations which I will present will serve as a way to test those conjectures and to learn more about string theory and M-theory. In fact, there are actually three sources of our gauge theories. And so one source starts directly with the definition with Lagrangian, so Quiver-Lagrangian. So this is the route we will be mostly taking.

我将呈现的计算将作为检验这些猜想、并更多地了解弦理论和 M 理论的一种方式。事实上，我们的规范理论实际上有三个来源。其中一个来源直接从带拉格朗日量的定义出发，也就是箭图-拉格朗日量。所以这是我们将主要走的路线。

**[00:28:42–00:29:12]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

> Another source is from string theory from local Calabi-Yau 3. So this is related to the following program, also originating from roughly 50 years ago. So in this program, the main assumption is that the fundamental degrees of freedom are not elementary particles, not point-like degrees of freedom, but are actually strings.

另一个来源来自弦理论，来自局部的 Calabi–Yau 三维流形。所以这与以下纲领有关，它也大致起源于 50 年前。在这个纲领中，主要假设是基本自由度不是基本粒子，不是点状自由度，而实际上是弦。

**[00:29:12–00:29:54]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

> and so the so one-dimensional kind of objects so those strings live in 10 space-time dimensions they can interact by splitting and joining so this is a pre-string school as you know so there is a coupling constant which measures the strength of those interactions the probability or the amplitude of for strings splitting and joining and so this coupling constants sometimes can be interpreted

所以这些一维的物体——所以那些弦生活在 10 个时空维度中，它们可以通过分裂和合并来相互作用。所以这是一个前弦学派，如你所知。所以有一个耦合常数，它衡量这些相互作用的强度，也就是弦分裂和合并的概率或振幅。所以这些耦合常数有时可以被解释为

**[00:30:02–00:30:35]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

> as the size of compact dimension. And so some of those string theories actually, non-perturbatively, live in 11 dimensions. And so they become M-theory, which is fundamentally is not a theory of strings, but of something else. But we live in four dimensions, so the gauge theory we want to engineer lives in four dimensions. And so the mismatch is the six dimensions.

紧致维度的尺寸。所以那些弦理论中的一些，实际上非微扰地生活在 11 维中。于是它们变成 M 理论，它从根本上不是弦的理论，而是别的东西的理论。但我们生活在四维中，所以我们要工程化的规范理论生活在四维中。所以不匹配的是六维。

**[00:30:35–00:31:09]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

> if you start in string theory and seven dimensions if you start in M-theory and so this six-dimensional mismatch is in some approximation is a solution to Einstein equations in six equilibrium dimensions and if you want to preserve N equals to supersymmetry in four dimensions that means that the six-dimensional manifold has to be not just Einstein but has to have special holonomy

如果你从弦理论出发，而如果你从 M 理论出发则是七维。所以这个六维的不匹配，在某种近似下，是六个平衡维中爱因斯坦方程的一个解；而如果你想在四维中保持 N 等于 2 超对称，那就意味着这个六维流形不仅必须是爱因斯坦的，还必须有特殊和乐。

**[00:31:09–00:31:41]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

> and that makes it the Calabi-Yau threefold. Now, if you do the, if you just take 10-dimensional superstring theory, so these are actually superstrings, and specifically the theory which I need for my purposes would be the so-called type IIA string theory. There's a classification of superstrings which you can get in 10 dimensions, in 10 flat space 10 dimensions.

这就使它成为 Calabi–Yau 三维流形。现在，如果你做，如果你只取 10 维超弦理论——所以这些实际上是超弦，具体来说我需要的理论将是所谓的 IIA 型弦理论。在 10 维中、在 10 维平坦空间的 10 维中，可以得到超弦的一种分类。

**[00:31:43–00:32:45]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

> They all have kind of different descriptions, but ultimately they're all dual descriptions of one entity, including the M-theory in 11 dimensions. So if you take this type IIA string and compactify it, so study the, as a background, take the product of Minkowski space times something compact, six-dimensional, which is actually Calabi-Yau manifold. So it's a complex Kähler manifold with a Ricci-flat metric. You have stature to Calabi-Yau manifold outside, inside and outside actually on every floor basically, almost every floor. So you know what Calabi-Yau 3 is. But so if you take this Calabi-Yau literally as Yau studied it in the complex setting, then

它们都有某种不同的描述，但归根结底它们都是一个实体的对偶描述，包括 11 维的 M 理论。所以如果你取这个 IIA 型弦并把它紧化——作为背景来研究，取 Minkowski 空间乘以某个紧致的、六维的东西，它实际上是 Calabi–Yau 流形。所以它是一个带有 Ricci 平坦度量的复 Kähler 流形。你们有〔?〕到 Calabi–Yau 流形，外面、里面和外面，实际上基本上每一层，几乎每一层。所以你们知道 Calabi–Yau 三维流形是什么。但如果你把这个 Calabi–Yau 逐字地当作 Yau 在复情形下研究的那样，那么

**[00:32:45–00:33:07]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

> The four-dimensional theory which you will get by compactification will be not just N equals 2 gauge theory or theory of N equals 2 gauge and matter fields. It will be a supergravity theory. So it will be a theory which contains dynamical gravity because that's the most interesting part about strings, closed strings. So these are closed strings.

你通过紧化得到的四维理论将不只是 N 等于 2 规范理论，或 N 等于 2 规范场与物质场的理论。它将是一个超引力理论。所以它将是一个包含动力学引力的理论，因为那才是关于弦、闭弦的最有趣的部分。所以这些是闭弦。

**[00:33:07–00:33:39]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

> that they contain gravity. And so gravity is messy and complicated. And we don't want to deal with gravity. In my lectures, I don't want to deal with dynamical gravity. But then it was observed by, I think, Klemm, Mayr, and Vafa, maybe Lerche, Klemm and Vafa, that if, formally speaking, if you take a limit, if you scale the size of this Calabi-Yau and send it to infinity, then

即它们包含引力。而引力是混乱又复杂的。我们不想处理引力。在我的讲座中，我不想处理动力学引力。但后来有人观察到——我想是 Klemm、Mayr 和 Vafa，也许是 Lerche、Klemm 和 Vafa——如果在形式上，如果你取一个极限，如果你把这个 Calabi–Yau 的尺寸缩放并送到无穷大，那么

**[00:33:39–00:34:52]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

> you get a kind of separation of scales and you can sort of decouple gravity while keeping the vector fields and the matter fields interacting so take the volume from 6 to infinity keep gauge fields interacting while gravity is frozen so gravity well actually in reality it is not so simple If you take the volume to infinity, it just means that you decompactify back to 10 dimensions. So, of course, you still have dynamical gravity, supergravity. It is just a 10-dimensional supergravity. But these gauge fields, which you will get from the local geometry of this Calabi-Yau 3-fold, will be sort of confined to propagate in 4 space-time dimensions.

你就得到一种尺度分离，你可以某种程度上把引力退耦，同时保持矢量场和物质场相互作用——所以把体积从 6 送到无穷大，保持规范场相互作用而引力冻结。所以引力——嗯，实际上现实中并没有那么简单。如果你把体积送到无穷大，它只是意味着你解紧致化回到 10 维。所以当然，你仍然有动力学引力、超引力。它只是一个 10 维的超引力。但这些规范场——你将从 Calabi–Yau 三维流形的局部几何得到它们——将某种程度上被限制在 4 个时空维度中传播。

**[00:34:52–00:35:24]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

> So at the time when this was introduced, this was not formulated in this way. People only started thinking about localized degrees of freedom. But nowadays, we have other better ways of localizing degrees of freedom coming from string theory. And this is achieved using D-branes. So here, we use closed strings.

所以在这个刚被引入的时候，它并不是这样表述的。人们才刚刚开始考虑局域化的自由度。但如今，我们有其他更好的方式来局域化来自弦理论的自由度。这是通过使用 D-膜实现的。所以这里，我们用的是闭弦。

**[00:35:32–00:36:50]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

> The cartoon is the folding. So this is my spacetime. This is my R^{1,3}. And here, there is this Calabi-Yau manifold, which in particular has some non-contractible two cycles. So this Calabi-Yau 3, its geometry typically has, so there are non-trivial H^2 and H^3. Let me talk about cohomology. So H^2 and H^3. So typically this Calabi-Yau manifold have non-trivial topology, okay? And so the way this supersymmetry works and the way the fields of type IIA superstring theory and its lower energy limit type IIA supergravity are organized is that you get, so vector fields

这张图就是折纸。所以这是我的时空。这是我的 R^{1,3}。而这里有一个 Calabi–Yau 流形，它特别有一些不可收缩的 2-圈。所以这个 Calabi–Yau 三维流形，它的几何通常有——所以有非平凡的 H^2 和 H^3。让我谈谈上同调。所以 H^2 和 H^3。所以通常这个 Calabi–Yau 流形具有非平凡拓扑，好吗？所以这个超对称起作用的方式，以及 IIA 型超弦理论及其低能极限 IIA 型超引力的场被组织的方式，是你会得到——所以矢量场

**[00:36:54–00:37:37]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

> on R3 come from two cycles on Calabi-Yau. Yes. No, no, you start with M6. So Calabi-Yau, this is M6. This is M6. And so this is, first it's a compact manifold. So in the conventional paradigm explaining why we live in four dimensions but string theory lives in ten dimensions is that there are six compact dimensions which are very small.

在 R3 上，来自 Calabi–Yau 上的 2-圈。是的。不，不，你从 M6 开始。所以 Calabi–Yau，这是 M6。这是 M6。所以这，首先它是一个紧致流形。所以在解释为什么我们生活在四维而弦理论生活在十维的常规范式中，是有六个非常小的紧致维度。

**[00:37:37–00:38:05]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

> So this is the conventional point of view. So this should be very small, this should be of 10 to the minus 33 centimeter size. But now let's forget about real life, let's just do mathematics of that, and then let's make it, let's blow it up. So then this becomes very large, but keep those cycles small, so keep those.

所以这是常规观点。所以这应该非常小，这应该是 10 的负 33 次方厘米的尺寸。但现在让我们忘掉现实生活，我们就做那方面的数学，然后让我们把它、把它吹大。那么这就变得非常大，但让那些圈保持小，所以保持那些

**[00:38:11–00:38:42]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

> I mean, whether you can do that or not, you have to go to Professor Yau and ask him because these are, I mean, these are not, I mean, these are toys, of course, but these are, I mean, there are some rules. You have to solve certain PDE to show that given your assumptions, there is a metric which solves the Einstein equation and so on and so forth. And, well, Yau, Yau's theorem is,

我是说，你是否能那样做，你得去找 Yau 教授问他，因为这些都是——我是说，这些不是——我是说，这些当然是玩具，但这些——我是说，有一些规则。你必须解某些 PDE，来证明在你的假设下存在一个解爱因斯坦方程的度量，如此等等。而且，嗯，Yau，Yau 的定理是

**[00:38:43–00:39:10]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

> What's called? It's indirect. It doesn't give you the metric. It just proves the existence of the metric. But actually, the way this geometric analysis works, it's easier to solve and prove theorems for non-compact geometries than for compact geometries. They have more freedom. So it's actually, it turns out, it's actually easier to construct, sometimes even explicitly to construct metrics on non-compact.

它叫什么？它是间接的。它不给你度量。它只证明度量的存在。但事实上，这种几何分析的工作方式是，对非紧几何求解和证明定理比对紧几何更容易。它们有更多自由度。所以实际上，事实证明，实际上更容易构造——有时甚至能显式地构造——非紧的

**[00:39:10–00:39:40]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

> 6-dimensional manifolds, which have all the properties of a Calabi-Yau metric except that they don't correspond to compact manifold. So they will not be good for the model building, so they will not explain the standard model, but they're good for engineering gauge theories we can play with. And so what will happen was that certain degrees of freedom which care about these cycles, so they will...

六维流形上的度量，这些流形具有 Calabi–Yau 度量的所有性质，只是它们不对应紧流形。所以它们不适合做模型构造，它们不会解释标准模型，但它们适合用来工程化我们可以玩的规范理论。那么将会发生的是，某些关心这些圈的自由度，所以它们将……

**[00:39:40–00:40:17]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

> The center of mass of the particles which represent those cycles will only propagate on R^4. Whereas the gravitons, for example, gravitons, which are kind of small strings, they will propagate in 10 dimensions, in all of the space 10 dimensions. So you can say, okay, statistically, if I have some life confined to a 4-dimensional plane inside a 10-dimensional space,

代表那些圈的粒子的质心将只在 R^4 上传播。而比如引力子——引力子，它们是某种小弦——它们将在 10 维中传播，在整个 10 维空间中传播。所以你可以说，好，从统计上讲，如果我有一个被限制在 10 维空间中某个四维平面内的某种生命，

**[00:40:17–00:40:46]** §3 N=2 箭图理论与三种来源（一）：拉氏量与几何工程 · 正文

> I mean, if I don't do anything too exciting, if I don't start, you know, maybe scattering things with the trans-Planckian energy, then those 10-dimensional gravitons, they basically don't notice what I'm doing here. And so the gauge theory can sort of live by on its own with gravity as being a background, not a dynamical participant. So that's the idea.

我是说，如果我不做任何太刺激的事，如果我不开始，你知道，也许用超普朗克能量散射东西，那么那些 10 维引力子基本上不会注意到我在这里做什么。所以规范理论可以某种程度上靠自己生活，引力作为背景，而不是动力学的参与者。这就是想法。


## §4 三种来源（二）：D-膜、轨道折叠与奇点上的几何工程

**[00:40:46–00:41:27]** §4 三种来源（二）：D-膜、轨道折叠与奇点上的几何工程 · 构造

> So another way to engineer localized degrees of freedom is to use open strings. So Polchinski, approximately at the same time when, so this idea is called geometric engineering. And so what it actually, ultimately it also uses D-branes, but in different capacities. So maybe I should explain this.

所以工程化局域自由度的另一种方式是使用开弦。所以 Polchinski，大约在同一时间当——这个想法叫作几何工程。而它实际上，归根结底它也使用 D-膜，但以不同的角色。所以也许我应该解释一下这个。

**[00:41:27–00:42:02]** §4 三种来源（二）：D-膜、轨道折叠与奇点上的几何工程 · 构造

> Okay, I'll explain this a little bit later. So here, in this approach, Polchinski said that, for example, in type IIA string theory or in type IIB string theory, so let's do this in type IIB. So we'll do this in type IIB. So this we'll do in type IIA, and this we'll do in type IIB, although things can be moved around by various string dualities. So in type IIB string theory, there are D-branes, so-called D3-branes.

好，我稍后会解释一下这个。所以这里，在这种方法中，Polchinski 说，例如在 IIA 型弦理论中或在 IIB 型弦理论中——那我们就在 IIB 型中做这个。所以我们在 IIB 型中做这个。所以这个我们在 IIA 型中做，这个我们在 IIB 型中做，尽管各种弦对偶可以把东西搬来搬去。所以在 IIB 型弦理论中，有 D-膜，所谓的 D3-膜。

**[00:42:04–00:43:20]** §4 三种来源（二）：D-膜、轨道折叠与奇点上的几何工程 · 构造

> So these are the backgrounds in this theory which are described by allowing open strings whose ends belong to a submanifold of spacetime, specifically a four-dimensional submanifold. So this thing could be sitting inside the flat 10-dimensional Minkowski space, and you can have a stack of those brains, for example, and such brains. So at low energies, The dynamics of those open strings, so since they can have Ns on different members of the stack, they will organize themselves into N-by-N matrices. And so at low energies, this will give N=4 U(N) gauge theory. So it's overshoot. In my nomenclature, this is too much money, so 16 supercharges.

所以这些是这个理论中的背景，它们由允许端点属于时空子流形的开弦来描述，具体来说是一个四维子流形。所以这个东西可以坐在平坦的 10 维 Minkowski 空间内部，你可以有一叠那样的膜，例如这样的膜。所以在低能量下，这些开弦的动力学——因为它们的端点可以落在这一叠的不同成员上——它们会把自己组织成 N 乘 N 的矩阵。所以在低能量下，这会给出 N=4 U(N) 规范理论。所以这是过头了。用我的说法，这是钱太多了，所以有 16 个超荷。

**[00:43:21–00:44:04]** §4 三种来源（二）：D-膜、轨道折叠与奇点上的几何工程 · 构造

> But you can do the following trick, which is quite often done in string theory. And this trick is to do the orbifolding. So let me rewrite this cartoon. This is R^{1,3}. And then the transfer space is R^6, which I will write as R2 cross R^4. So there will be a blue R2.

但你可以用下面这个技巧，这在弦理论里相当常见。这个技巧就是做轨形化。所以让我重画一下这个示意图。这是 R^{1,3}。然后横向空间是 R^6，我要把它写成 R2 cross R^4。所以会有一个蓝色的 R2。

**[00:44:08–00:45:29]** §4 三种来源（二）：D-膜、轨道折叠与奇点上的几何工程 · 构造

> Orange R^4. And the beauty of string theory is that it allows you to study the geometries which look singular to a particle observer, but they're actually non-singular as string backgrounds. So what you can do, you can replace the flat R^4 by a conical space by taking the quotient of Euclidean space R^4 by by, let's say, finite group. And if this finite group is a subgroup of the group SU(2), which is in turn the subgroup of Spin(4), so the spin cover, the double cover of the group of Euclidean rotations of R^4 is Spin(4). So this Spin(4) is a product of SU(2)_L cross SU(2)_R, left and right.

橙色的 R^4。弦理论的美妙之处在于，它让你可以研究那些在粒子观察者看来是奇异的、但作为弦背景实际上并不奇异的几何。所以你可以做的是，把平坦的 R^4 替换成一个锥形空间，办法是取欧氏空间 R^4 对……对，比如说有限群的商。如果这个有限群是 SU(2) 群的子群，而 SU(2) 又是 Spin(4) 的子群——也就是说，R^4 的欧氏旋转群的自旋覆盖、二重覆盖是 Spin(4)。所以这个 Spin(4) 是 SU(2)_L cross SU(2)_R 的乘积，左和右。

**[00:45:29–00:46:34]** §4 三种来源（二）：D-膜、轨道折叠与奇点上的几何工程 · 构造

> for the moment just labels so let's say that my group gamma is a subgroup of SU(2)_R then this quotient is formally speaking it's a singular Calabi-Yau twofold so it's so this group so this the demuncture is that the left SU rotates complex structures on R^4 The right SU preserves each complex structure. And so I'm using the subgroup of this right SU(2), so it preserves all the complex structures, and the complex structures preserves the so-called hyperkähler structure. So the symmetry of this space is less than that of flat space, and so the resulting supersymmetry of the theory on the stack of D-branes will be reduced, and so the lower energy

目前它们只是标记，那么假设我的群 gamma 是 SU(2)_R 的子群，那么这个商在形式上是奇异的 Calabi–Yau 二维流形，所以这个群……所以这里的要点是，左边的 SU 旋转 R^4 上的复结构，右边的 SU 保持每个复结构。所以我使用的是这个右边 SU(2) 的子群，因此它保持所有复结构，而保持这些复结构也就是保持所谓的超凯勒结构。所以这个空间的对称性小于平坦空间的对称性，因此 D-膜堆叠上理论的超对称性会减少，于是低能

**[00:46:39–00:47:41]** §4 三种来源（二）：D-膜、轨道折叠与奇点上的几何工程 · 构造

> theory is now N equals 2. So this orbifolding, roughly speaking, so orbifolding killed half of the supersymmetry. If I used general subgroup of the rotation group, just something which involves both left and right SU(2), I would have killed all supersymmetry. And so this is also possible to study, but then The theory which we'll get will be too complicated for us to study using these methods because those methods will not be available. But if I use this restricted subset of groups, then the theory which I will get will be of the class for which I can hope to use these tricks. And so this is the third construction. So the theory which we'll study will be kind of...

理论现在是 N 等于 2。所以这个轨形化，大致说来，轨形化杀掉了超对称的一半。如果我使用旋转群的一般子群，也就是同时涉及左边和右边 SU(2) 的东西，我就会杀掉所有超对称。这当然也可以研究，但那样我们得到的理论对我们来说会太复杂，无法用这些方法来研究，因为那些方法将不可用。但如果我使用这个受限的群子集，那么我得到的理论就会属于我能指望使用这些技巧的那一类。所以这是第三种构造。那么我们将要研究的理论在某种意义上……

**[00:47:44–00:48:14]** §4 三种来源（二）：D-膜、轨道折叠与奇点上的几何工程 · 构造

> So they have all these three descriptions. I drew this as Venn diagram because there are certain domains where these descriptions can be related one to another. They're not always dual to each other, not obviously dual to each other, but sometimes there are dualities which can help us, which can establish why. So the claim is that I'm talking about the same theory, just presented in different ways.

所以它有这全部三种描述。我把它画成维恩图，因为存在某些区域，在这些区域里这些描述可以彼此联系起来。它们并不总是互为对偶，并不显然互为对偶，但有时候存在一些对偶性可以帮助我们，可以确立为什么。所以这里的说法是，我谈的是同一个理论，只是以不同的方式呈现。


## §5 N=2 超代数、欧氏转动与拓扑扭曲

**[00:48:19–00:49:58]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

> Okay, so this is for the general introduction. Right, and now to the observables. Maybe I want to discuss the observables and that will later motivate the origami. Okay, so let me say a few words about this 8 equals 4 plus 3 plus 1 business. So the conventional supersymmetry algebra is presented as the extension of the of the Poincaré algebra, of the algebra of translations and Lorentz transformations by all generators which transform in the spinor representation of the Poincaré group. So for example, N equals 1 will have spinors. So here, maybe it's better to use, okay, so there's a few painful topics like

好，那么这是一般性介绍。对，现在来讲观测量。也许我想讨论观测量，这之后会引出规范折纸。好，那让我就这个 8 等于 4 加 3 加 1 的事情说几句。通常的超对称代数被表述为 Poincaré 代数的扩张，也就是平移和 Lorentz 变换的代数的扩张，扩张由所有按 Poincaré 群的旋量表示变换的生成元来完成。所以举例来说，N 等于 1 会有旋量。所以这里，也许最好用，好，所以有一些痛苦的话题，比如

**[00:49:58–00:51:23]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

> going between Minkowski and Euclidean signature today I will kind of do it in a cavalier manner hopefully I will give more substance to this transformation later but so here just remind you so this pin cover of the group of Lorentz transformations or the connected part of the identity of the group of Lorentz assumptions is the group SL(2,C). So you see SL(2,C) by writing a four vector as a two by two matrix, call it X. So the way I presented, so this matrix is, as you can see, is Hermitian, right? And the norm, the Lorentz norm of the vector is essentially the determinant.

今天在 Minkowski 和欧氏号差之间切换，我会以一种漫不经心的方式来处理，希望之后我能给这个变换更多实质内容，但这里只是提醒你们，Lorentz 变换群的这个旋量覆盖，或者说 Lorentz 变换群的单位连通分支，是群 SL(2,C)。你看 SL(2,C)，把四维矢量写成二乘二矩阵，叫它 X。所以按我呈现的方式，这个矩阵，如你所见，是厄米特的，对吧？而范数，也就是矢量的 Lorentz 范数，本质上就是行列式。

**[00:51:25–00:52:37]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

> of this matrix X. So if I multiply X on the left by an SL(2,C) matrix, so it means it's a complex matrix of determinant 1, and multiply on the right by its Hermitian conjugate, then I preserve both the fact that X is Hermitian, and I preserve its norm. And so that's the way SL(2,C) acts on Minkowski space by Lorentz estimations, but as you can see, if I multiply, if I use instead of G, I use negative G, this estimation will not change, and so the group of, the Lorentz group is not SL(2,C), it's

这个矩阵 X 的行列式。所以如果我在左边用 SL(2,C) 矩阵乘 X——也就是说它是一个行列式为 1 的复矩阵——再在右边用它的厄米特共轭去乘，那么我既保持 X 是厄米特的这件事，也保持它的范数。这就是 SL(2,C) 通过 Lorentz 变换作用在 Minkowski 空间上的方式，但如你所见，如果我把 G 换成负 G 来乘，这个变换不会改变，所以……Lorentz 群不是 SL(2,C)，它是

**[00:52:37–00:53:03]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

> It's roughly P, PSL(2,C). And so this is the two-to-one cover. When you go to, so now this left, so this group, SL(2,C), of course, has other representations. So this is some particular four-dimensional real representation, which is the Minkowski space itself, but it has other representations. And so there is a representation where G acts.

它大致是 P，PSL(2,C)。所以这是二对一的覆盖。当你转到……那么现在这个左边，这个群 SL(2,C)，当然还有别的表示。所以这是某个特定的四维实表示，也就是 Minkowski 空间本身，但它还有别的表示。于是有一个表示，其中 G 作用

**[00:53:04–00:53:41]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

> by G, and so this is called, let's say, left spinor representation, and so this is where my spinor Q alpha belongs. As a space, it is two-dimensional complex space, and so it has a basis which will be labeled by letter alpha, which takes two indices, two values, 1 and 2. But there is another representation where G acts by G dagger, I guess, inverse, and so this will be

通过 G 作用，所以这个叫做，比方说，左手旋量表示，我的旋量 Q alpha 就属于这里。作为空间，它是二维复空间，所以它有一个基，用字母 alpha 标记，alpha 取两个指标，两个值，1 和 2。但还有另一个表示，其中 G 通过 G dagger 作用，我猜是逆，所以这将是

**[00:53:41–00:54:17]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

> called the right representation so to distinguish left from right we use the dotted index and so in the minimal supersymmetry you have generators which are which transform in the left representation and its conjugate the right representation so the algebra deform is this where where alpha alpha dot is precisely so this is the the way to well here I was talking about the vectors you can do the same thing for covectors so this is

称为右手表示，所以为了区分左和右，我们用带点的指标，于是在最小超对称中，你有生成元，它们……它们按左手表示及其共轭即右手表示变换，所以代数形式是……这里 alpha alpha dot 正是……所以这是……这个方式……好，这里我讲的是矢量，对余矢量也可以做同样的事情，所以这是

**[00:54:17–00:54:59]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

> What alpha-alpha dot means really? So P is momentum. So this is the conventional supersymmetry, okay? In N equals 2 case, you take two copies of that, so there is another index which will be traditionally put below for left spinors and up for right spinors, and the algebra will be just that. So roughly just take two copies of the same thing, but then this index I

alpha-alpha dot 到底是什么意思？所以 P 是动量。这就是通常的超对称，好吗？在 N 等于 2 的情形，你取它的两份，所以还有另一个指标 I，传统上对左手旋量放在下面、对右手旋量放在上面，而代数就是那样。所以大致上就是取同一个东西的两份，但接着这个指标 I

**[00:55:00–00:55:37]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

> transforms under another SU symmetry. So there is an additional symmetry, which is called R symmetry, but I will not call it R, I'll call it internal. So the index I transforms under that symmetry. So in Lorentz signature, things are kind of asymmetric. So there is a group SL(2,C) acting on spinors, and there is a group SU .

在另一个 SU 对称性下变换。所以有一个额外的对称性，叫做 R 对称性，但我不会叫它 R，我会叫它内部对称性。所以指标 I 在那个对称性下变换。所以在 Lorentz 号差下，事情有些不对称。所以有一个群 SL(2,C) 作用在旋量上，还有一个群 SU。

**[00:55:37–00:56:31]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

> which acts on the copies of your supersymmetric algebra. But now let's do this in Minkowski, in Euclidean space without explaining why we allow to do that. We just do it formally. So on R^4 the same exercise works a little bit differently. So now let's call this X Minkowski. Now let's call this X Euclidean. So there is an extra I here. So now this guy, ah.

它作用在你的超对称代数的各份复制上。但现在让我们在 Minkowski、在欧氏空间里做这件事，而不解释为什么我们可以这么做。我们只是形式上这么做。所以在 R^4 上，同样的练习运作方式稍有不同。现在让我们把这个叫做 X Minkowski。现在让我们把这个叫做 X 欧氏。所以这里多了一个 I。那么现在这个家伙，啊。

**[00:56:33–00:57:22]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

> So now this guy is not Hermitian, right, because of these guys on the diagonal. Instead, it has a very interesting property that it is normal. So it's called normal matrix. In fact, if you multiply x by its conjugate, you get the same thing as if you multiply conjugate by x, the same thing as you get by computing the Euclidean norm.

所以现在这个家伙不是厄米特的，对吧，因为对角线上这些家伙。相反，它有一个非常有趣的性质：它是正规的。所以它叫做正规矩阵。事实上，如果你用它的共轭乘 x，你得到的东西和用 x 乘它的共轭一样，也和计算欧氏范数得到的结果一样。

**[00:57:24–00:58:55]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

> times unit matrix. So the symmetry which preserves these relations is now the symmetry of multiplication by independent SU matrices on the left and on the right. So in other words, U left dagger U left is equal to 1, U right dagger U right is equal to 1. And so we get the map from SU(2)_L cross SU(2)_R to the group of rotations and this map is 2 to 1 again there is a minus 1 issue I can multiply both U left and U right by minus 1 it will not change this transformation but so now the if I want to mimic what I did here on Euclidean spacetime

乘以单位矩阵。所以保持这些关系的对称性现在是左边和右边分别用独立的 SU 矩阵相乘的对称性。换句话说，U left dagger U left 等于 1，U right dagger U right 等于 1。于是我们得到从 SU(2)_L cross SU(2)_R 到旋转群的映射，而这个映射又是二对一的，同样有一个负 1 的问题：我可以把 U left 和 U right 都乘以负 1，这不会改变这个变换，但那么现在，如果我想模仿我在这里欧氏时空上所做的

**[00:58:55–00:59:34]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

> Now my left and right spinors, they belong to two-dimensional representations of different groups. So they're just independent SU2s for independent groups. But the advantage is that now things start looking more symmetric. So the symmetry is really SU2 left cross SU2 right cross SU2 internal.

现在我的左手和右手旋量，它们属于不同群的二维表示。所以它们只是独立群的独立 SU2。但好处是现在事情开始看起来更对称了。所以对称性实际上是 SU2 left cross SU2 right cross SU2 internal。

**[00:59:35–00:59:54]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

> and so Q alpha i transforms in the two-dimensional representation of SU(2)_L, one-dimensional representation of SU(2)_R, two-dimensional representation of SU(2)_I and this guy transforms in this way

于是 Q alpha i 按 SU(2)_L 的二维表示、SU(2)_R 的一维表示、SU(2)_I 的二维表示变换，而这个家伙按这种方式变换

**[01:00:00–01:00:36]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

> So now one can do the procedure which is called twisting. So I should say that I'm interested in the engaged theory on flat spacetime on R^4. So I'm not changing the theory, but I'm going to label things in a way which makes my analysis kind of easier. The price I pay is that I will not see the full symmetry, I will see only a subgroup of it.

所以现在可以做所谓扭曲的程序。我应该说，我感兴趣的是平直时空 R^4 上的规范理论。所以我不是在改变理论，而是要用一种让我分析更容易的方式来标记东西。我付出的代价是我将看不到完整的对称性，我只会看到它的一个子群。

**[01:00:40–01:02:02]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

> so let me introduce the new group which will be let's say the product of SU(2)_diag which is a subgroup of SU(2)_L and SU(2)_I and SU(2)_R I will keep as it is so I just want to say that I will call this new Lorentz group and let me just see how things will transform under that group Well, so what does it mean? So it means that now, previously I had the two-dimensional representation of one SU in two-dimensional representation of another SU(2), but now I'm looking at the diagonal subgroup. So it means that I just take a tensor product of two two-dimensional representations and decompose them. Now, so if you remember, 2 times 2, so this is spin 1/2 plus spin 1/2, is 3 plus 1. So it's 1 plus 0 in terms of spins.

那么让我引入新的群，它将可以说是 SU(2)_diag 和 SU(2)_R 的乘积，其中 SU(2)_diag 是 SU(2)_L 和 SU(2)_I 的子群，而 SU(2)_R 我保持原样，所以我想说，我要把这个叫做新的 Lorentz 群，让我看看在那个群下东西会如何变换。好，那么这意味着什么？这意味着，之前我有一个 SU 的二维表示和另一个 SU(2) 的二维表示，但现在我看的是对角子群。所以这意味着我只要取两个二维表示的张量积并把它们分解。那么，如果你记得，2 乘 2，也就是自旋 1/2 加自旋 1/2，等于 3 加 1。所以用自旋来说就是 1 加 0。

**[01:02:03–01:02:52]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

> Now, what is 3 and what is 1? So, three-dimensional representation of SU(2)_diag, this is the space of self-dual two-forms. So, this is something we could work out, maybe, but let's not waste too much time. So, let's just take my word for it. So, this is an object which satisfies the self-duality condition. So, mu nu take four values.

现在，3 是什么，1 是什么？那么 SU(2)_diag 的三维表示，这是自对偶二形式的空间。所以这是一件我们也许可以推导出来的事情，但别浪费太多时间。所以就相信我的话吧。所以这是一个满足自对偶条件的对象。mu nu 取四个值。

**[01:02:56–01:04:41]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

> Actually in my notation, 0, I should probably maybe call it 4. Sorry. So x0 is like ix4. Maybe this is a sign change. Okay, let's not change too many signs here. So, okay, so out of 2 x 2, which is 4-component object, the 3 components will be the self-dual 2-form and 1 is just a scalar, will be just a scalar, which I will call Q. So this is the famous Q which I started the lecture with. Now, on this side, the object which we get now transforms in a tensor product of two-dimensional representation of left SU2 and two-dimensional representation of the right SU2. And this is the same object as this X. So X transforms in a 2-2 representation.

实际上在我的记号里，0，我大概也许应该叫它 4。抱歉。所以 x0 像是 i x4。也许这是一个符号变化。好，我们不要在这里改太多符号。那么，好，在那个 2 x 2 的、也就是四分量对象中，3 个分量将是自对偶 2-形式，而 1 只是一个标量，会只是一个标量，我把它叫做 Q。这就是我在讲座开头讲的那个著名的 Q。现在，在这一边，我们现在得到的对象按左边 SU2 的二维表示与右边 SU2 的二维表示张量积变换。这和这个 X 是同一个对象。所以 X 按 2-2 表示变换。

**[01:04:42–01:05:16]** §5 N=2 超代数、欧氏转动与拓扑扭曲 · 定义

> And so this guy will be called Q̄_\mu. So it's a vector. And so this is 4 and this is 3 plus 1. So these are the eight supercharges of the N equals 2 supersymmetry rewritten in a spinor-free way. So I don't have to worry about spinors anymore. I can only deal with differential forms.

于是这个家伙将被称为 Q̄_\mu。所以它是一个矢量。所以这是 4，而这是 3 加 1。这些就是 N 等于 2 超对称的八个超荷以无旋量方式重写后的样子。所以我不必再担心旋量。我只需要处理微分形式。


## §6 扭曲后的场表、BRST 与辅助场

**[01:05:17–01:06:58]** §6 扭曲后的场表、BRST 与辅助场 · 定义

> and the advantage of that is that now the gauge theory and the N equals 2 multiplet the gauge fields belong to becomes pretty transparent so let me review that part of N equals 2 supersymmetry for you so gauge fields in twisted notation so there is a gauge field which for the purposes of this local discussion it's a one form valued in the Lie algebra there is some group G it's Lie algebra and this field transforms under the action of my scalar supercharged Q into a fermionic field Psi which is also one form valued in the Lie algebra but the difference is that this is a gauge field so gauge field transforms as a gauge field under gauge transformations while

这样做的好处是，现在规范理论以及规范场所属的 N 等于 2 多重态变得相当透明。所以让我为你们回顾 N 等于 2 超对称的那部分。那么扭曲记号下的规范场：有一个规范场，就这次局域讨论的目的而言，它是一个取值于 Lie 代数的一形式，有某个群 G，是它的 Lie 代数，而这个场在标量超荷 Q 的作用下变换为一个费米场 Psi，Psi 也是取值于 Lie 代数的一形式，但区别在于这是一个规范场，所以规范场在规范变换下按规范场的方式变换，而

**[01:06:58–01:08:35]** §6 扭曲后的场表、BRST 与辅助场 · 定义

> Psi is the adjoint-valued one-form, so it transforms in adjoint under the gauge transformations. So this is boson, and this is fermion. Okay, so we can now continue, we can apply Q to this fermion Psi, and the result is the covariant derivative of a new object, the scalar. So this scalar also transforms in the adjoint representation, let me write the table, so there is A, there is sigma, there will be sigma bar, so there is psi, now remember I said that Q square should be equal to zero up to a symmetry, so let's check that this is still true, so if I apply Q square to A mu, I get D mu sigma, but this D mu sigma is really, it is the

Psi 是伴随值的一形式，所以它在规范变换下按伴随表示变换。所以这是玻色子，而这是费米子。好，现在我们可以继续，我们可以把 Q 作用在这个费米子 Psi 上，结果是一个新对象即标量的协变导数。所以这个标量也按伴随表示变换。让我写下表格，所以有 A，有 sigma，还会有 sigma bar，所以有 psi，现在记得我说过 Q 的平方应该等于零，直到一个对称性，所以让我们检查这是否仍然成立。如果我把 Q 平方作用在 A mu 上，我得到 D mu sigma，但这个 D mu sigma 实际上是，它正是

**[01:08:35–01:09:18]** §6 扭曲后的场表、BRST 与辅助场 · 定义

> transformation of the gauge field A mu under the gauge transformation generated by sigma. So this is infinitesimal gauge transformation. So what I said is true up to the gauge symmetry Q squares to zero. Okay, so this is already interesting because already this allows you, oh sorry, and then Q applied to sigma is zero.

规范场 A mu 在由 sigma 生成的规范变换下的变换。所以这是无穷小规范变换。所以我所说的是真的，模规范对称性 Q 的平方为零。好，这已经很有趣了，因为这已经让你，哦抱歉，然后 Q 作用在 sigma 上是零。

**[01:09:18–01:10:45]** §6 扭曲后的场表、BRST 与辅助场 · 定义

> So that already allows us to construct some observables, which will be annihilated by Q, and we can start building the action, but not full action, so we need more fields to provide for kinetic terms for fields, and so one of these fields is the field sigma bar, which has a superpartner eta, so I will write the Lorentz indices, that way you'll know what fields they are. So this is, so these are one forms. These are scalars valued in the complexified Lie algebra, scalars valued in complexified Lie algebra. So in the conventional path integral, in conventional path integral contour, sigma is complex conjugate to sigma bar. But this is a conventional path integral contour for the theory formulated in Lorentz and spacetime.

所以这已经让我们能构造一些观测量，它们会被 Q 湮灭，我们也可以开始构建作用量，但不是完整的作用量，所以我们需要更多场来为场提供动能项，而其中一个场是场 sigma bar，它有一个超伙伴 eta，所以我会写下 Lorentz 指标，这样你就知道它们是什么场。所以这是，所以这些是一形式。这些是取值于复化 Lie 代数的标量，取值于复化 Lie 代数的标量。所以在通常的路径积分中，在通常的路径积分围道中，sigma 与 sigma bar 互为复共轭。但这是为在 Lorentz 时空中表述的理论所用的通常路径积分围道。

**[01:10:46–01:11:21]** §6 扭曲后的场表、BRST 与辅助场 · 定义

> In Minkowski, in Euclidean space-time, one should really think of sigma and sigma bar as being independent real fields. This is unfortunately not as simple as it sounds, so we'll have to be a bit more careful about this, but this is at the time we'll face this when we'll write Lagrangian. So this guy, again, eta is now, it's a fermion, also varied in the forms, in the scalar fields.

在 Minkowski，在欧氏时空中，人们实际上应该把 sigma 和 sigma bar 看作独立的实场。不幸的是这并不像听起来那么简单，所以我们必须对此更小心一些，但这是我们写 Lagrangian 时会面对的事情。那么这个家伙，同样，eta 现在是，它是费米子，也取值于形式，取值于标量场。

**[01:11:23–01:12:40]** §6 扭曲后的场表、BRST 与辅助场 · 定义

> So this is, and there is an auxiliary field, H_{\mu\nu}, so this is in self-dual two forms varied in the algebra, auxiliary boson, and there is a fermion. So all in all, so among the fermions, we have eight components, four here, one... and three and this exactly mimics the structure of the supercharges after in Twisse's formulation so these are fields but they're also supercharges and there's a reason for why there is such a match one silly reason is that you can act on on one of the scalar fields with all of your supercharges and produce the corresponding fermions so let me finish writing the action of the Q part of the superalgebra

所以这是，并且有一个辅助场，H_{\mu\nu}，所以它取值于自对偶二形式，取值于代数，是辅助玻色子，还有一个费米子。总而言之，在费米子中我们有八个分量，这里四个，一个……和三个，这恰好模仿了扭曲表述中超荷的结构，所以这些是场，但它们也是超荷，存在这种匹配是有原因的，一个傻气的理由是你可以用你所有的超荷作用在其中一个标量场上，产生相应的费米子。那么让我写完超代数 Q 部分的作用。

**[01:12:43–01:14:21]** §6 扭曲后的场表、BRST 与辅助场 · 定义

> So here again, so Q, if I apply Q squared to sigma bar, I will get not zero, but the commutator of sigma with sigma bar. But the commutator of sigma with sigma bar is the infinitesimal gauge transformation of sigma bar generated by sigma. And so similarly, so the supercharge, so the way the supercharge acts is, so Q maps The boson sigma bar to eta, and it maps the fermion chi plus to H, and then H is the commutator of this, and this guy. So I will not write the reverse arrow. So let's see how many components we have. So for the fermions, as I said, we have eight components valued in the Lie algebra. For bosons, I have...

所以这里又是，如果我把 Q 平方作用在 sigma bar 上，我不会得到零，而是 sigma 与 sigma bar 的对易子。但 sigma 与 sigma bar 的对易子是由 sigma 生成的 sigma bar 的无穷小规范变换。所以类似地，超荷，超荷作用的方式是，Q 把玻色子 sigma bar 映到 eta，把费米子 chi plus 映到 H，然后 H 是这个与这个家伙的对易子。所以我不写反向箭头。那么让我们看看我们有多少分量。对于费米子，如我所说，我们有取值于 Lie 代数的八个分量。对于玻色子，我有……

**[01:14:21–01:14:58]** §6 扭曲后的场表、BRST 与辅助场 · 定义

> four components for the gauge field. I have two components coming from the scalar sigma and sigma bar, and I have three components coming from the auxiliary field H. So there is a little bit of mismatch, like 9 versus 8, but we should think of this mismatch as having to do with the fact that there is a bosonic gauge symmetry, and so that effectively subtracts 1.

四个分量来自规范场。我有两个分量来自标量 sigma 和 sigma bar，还有三个分量来自辅助场 H。所以有一点不匹配，像是 9 对 8，但我们应该把这个不匹配想成与存在玻色规范对称性这一事实有关，所以那有效地减去 1。

**[01:15:01–01:15:31]** §6 扭曲后的场表、BRST 与辅助场 · 定义

> Another way to restore the symmetry is to do the proper gauge fixing, introduce BRST ghosts, so that would add the C ghost here, will be a scalar fermion, and then another pair of fields, c̄ and λ, so they will come in pair, will not spoil the matching. So in that way, you will have nine boson.

另一种恢复对称性的方式是做适当的规范固定，引入 BRST 鬼场，那么这里会加上 C 鬼场，它将是一个标量费米子，然后还有另一对场 c̄ 和 λ，所以它们会成对出现，不会破坏匹配。那么用这种方式，你会有九个玻色子。

**[01:15:31–01:16:10]** §6 扭曲后的场表、BRST 与辅助场 · 定义

> In total we have 10 bosons, 10 fermions. So with BRST, 10 bosons, 10 fermions. And so the path integral, the space of fields, has a kind of a precise match between the number of bosons and fermions, which is what you expect in supersymmetry. Supersymmetry means that there is a symmetry between bosons and fermions. But more importantly, the path integral measure can be interpreted

总共我们有 10 个玻色子，10 个费米子。所以带上 BRST，就是 10 个玻色子，10 个费米子。于是路径积分，场空间，在玻色子和费米子的数目之间有某种精确的匹配，这正是你在超对称中所期望的。超对称意味着玻色子和费米子之间存在一种对称性。但更重要的是，路径积分测度可以被解释为

**[01:16:11–01:16:51]** §6 扭曲后的场表、BRST 与辅助场 · 定义

> in the language of differential geometry. And so this is what I want to explain briefly. Yes, yes. So Q acts on, sorry, my mistake. Thank you. Thank you. Sure. Good, good, good point. So the short answer is that the Lagrangian, which we are yet to write, so this field will enter the Lagrangian without derivatives.

用微分几何的语言。这就是我想简要解释的。是，是。所以 Q 作用在，抱歉，我的错。谢谢。谢谢。当然。好，好，说得好。所以简短的回答是，我们还没写下的 Lagrangian，这个场会不带导数地进入 Lagrangian。

**[01:16:51–01:17:27]** §6 扭曲后的场表、BRST 与辅助场 · 定义

> So it means that there is no propagation for this field. Equations of motion will allow to eliminate this field and write Lagrangian in terms of the fewer fields, but the algebra then will be closing only on shell. Say it again? Yeah, we still integrate over it. It's just that its propagator is ultra-local. It's a delta function.

这意味着这个场没有传播。运动方程会允许消去这个场，并用更少的场来写 Lagrangian，但那样代数将只在壳上闭合。再说一遍？对，我们仍然要对它积分。只是它的传播子是超局域的。它是一个 delta 函数。

**[01:17:28–01:18:20]** §6 扭曲后的场表、BRST 与辅助场 · 定义

> so the field which the degree of freedom which this field represents cannot go from one point to another okay so let's discuss Lagrangian then so I will do it for this for the theory so this is the theory which I described I mean the fields which or the theory which I described I call this is a kind of minimal set of fields given the gauge symmetry so sometimes such a theory is called pure N equals 2 super Yang-Mills

所以这个场，这个场所代表的自由度不能从一点走到另一点，好吧，那么让我们讨论 Lagrangian。那么我将针对这个，针对这个理论来做，所以这就是我描述的理论，我是说这些场，或者是我描述的理论，我称这是给定规范对称性下的一种最小场集，所以这样的理论有时被称为纯 N 等于 2 超 Yang–Mills 理论。


## §7 N=2 拉氏量：Q 恰当项、应力张量与降算子

**[01:18:28–01:19:03]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

> with gauge group G. So it's a kind of a minimal building block. The theories which we will be studying, quiver theories, will have additional fields called hypermultiplets. We'll get to them later. So let me just first study the pure theory. And so I want to write the Lagrangian. My Lagrangian will have two parts. It will have the part which will be annihilated by Q, up to total derivative, and the part which will be

规范群为 G。所以这是一种最小的构建块。我们将要研究的理论，箭图理论，会有额外的场，叫做超多重态。我们稍后会讲到它们。所以让我先研究纯理论。然后我想写下 Lagrangian。我的 Lagrangian 将有两部分。它会有被 Q 湮灭的部分，模全导数，以及将是

**[01:19:03–01:19:54]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

> manifestly Q-exact. So this is Q-closed, but not exact. So I want to discuss something before I present this in detail. I want to discuss the procedure which you often find in theories with such structure, with scalar supercharge, and that's called the cohomological descent. So suppose you found an observable.

明显 Q-恰当的部分。所以这是 Q-闭的，但不是恰当的。所以在详细呈现这个之前我想讨论一些事情。我想讨论你在这类具有这种结构、具有标量超荷的理论中经常找到的程序，它叫做上同调下降。所以假设你找到了一个观测量。

**[01:19:54–01:20:50]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

> I will call it O0, which is annihilated by Q. So an example of such an observable in our story would be, take a polynomial, so P, in other words, P is a Casimir, it's a joint invariant on the Lie algebra, and just substitute into this polynomial the value of the field sigma at the point X. So that's a local observable.

我把它叫做 O0，它被 Q 湮灭。那么在我们的故事里这种观测量的一个例子会是，取一个多项式，P，换句话说，P 是一个 Casimir，它是 Lie 代数上的联合不变量，然后只要把这个多项式里的变量换成场 sigma 在点 X 处的值。所以这是一个局域观测量。

**[01:20:50–01:21:31]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

> And because I chose this polynomial to be a Casimir to be invariant at the gauge transformations, this is a gauge invariant observable. So it's a good observable. Good observable. Now, in conventional quantum field theory, if you have a scalar field which is, which enter, so there is a kinetic term for the scalar field, typically a polynomial built out of the scalar field might not be good observable because of the singularities of the short distance.

而且因为我选择这个多项式是 Casimir，在规范变换下不变，这是一个规范不变观测量。所以它是一个好的观测量。好的观测量。现在，在通常的量子场论中，如果你有一个标量场，它是，它进入，所以标量场有动能项，通常由标量场构造的多项式可能不是好观测量，因为短距离的奇性。

**[01:21:32–01:22:05]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

> operator-product expansion. But in our story, we will see that sigma itself has no singularities. Sigma with itself has no singularities. So a posteriori, this will be justified. But for the moment, let's just treat formally. Now, because sigma field is annihilated by Q, my observable O sub P is a good observable. It is annihilated by Q. So it's an example. So for every polynomial, I have an observable like this.

算子乘积展开。但在我们的故事里，我们会看到 sigma 本身没有奇性。sigma 与 sigma 自身没有奇性。所以事后看来，这会被证明是合理的。但眼下，我们只形式上这样处理。现在，因为 sigma 场被 Q 湮灭，我的观测量 O sub P 是一个好的观测量。它被 Q 湮灭。所以这是一个例子。所以对每个多项式，我都有这样一个观测量。

**[01:22:05–01:23:33]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

> Now let me act on this observable by the de Rham differential in spacetime. So I'm differentiating with respect to the position of the point X. Well, in general, you might get a new observable, but in theories where, so the main, okay, yeah, maybe I should stay here. So if L0 is not just Q-closed, and not Q-exact, but it is also topological. It means that it is independent of the spacetime metric. Then if your Lagrangian has this structure, then the stress tensor of your theory, which is the variational derivative of your Lagrangian with respect to the metric, is Q-exact, where G_{\mu\nu} is a variation of the fermion.

现在让我用时空中的 de Rham 微分作用在这个观测量上。所以我是在对点 X 的位置求导。嗯，一般来说，你可能会得到一个新的观测量，但在那些理论中，所以主要，好，对，也许我应该待在这里。那么如果 L0 是 Q-闭的、不是 Q-恰当的，而且还是拓扑的。这意味着它独立于时空度量。那么如果你的 Lagrangian 具有这种结构，那么你理论的应力张量，也就是你的 Lagrangian 对度量的变分导数，是 Q-恰当的，其中 G_{\mu\nu} 是费米子的一个变分。

**[01:23:37–01:24:08]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

> So I'm using the fact that my scalar, my supercharged Q was defined in a way which did not use the metric. And you might worry that the space of fields which I have, well, it has some potential dependence on the metric because there are self-dual forms. But the point is that the self-dual forms themselves might depend on the metric. So if I vary the metric, the notion of self-duality might change. But the fact how the fermionics

所以我在利用这个事实：我的标量超荷 Q 的定义方式没有用到度量。你可能会担心我有的场空间，嗯，它可能对度量有一些依赖，因为有自对偶形式。但要点是，自对偶形式本身可能依赖度量。所以如果我变分度量，自对偶的概念可能改变。但事实是费米子的

**[01:24:08–01:24:40]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

> So the rule to form transforms in the bosonic, so the rule to form doesn't change. And so this way Q remains independent of the metric. So the key feature is that if all the metric dependence is hidden in the Q exact term, then changing the position of a point of a Q closed observable cannot change its Q cohomology class. So this is maybe a...

所以二形式在玻色子中变换，所以二形式不变。这样一来 Q 保持独立于度量。所以关键特征是，如果所有的度量依赖都隐藏在 Q 恰当项中，那么改变一个 Q-闭观测量的点的位置不能改变它的 Q 上同调类。所以这也许是……

**[01:24:40–01:25:06]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

> A bit philosophical, but in practice you can do this pretty straightforwardly. You can find an observable, let me call it psi 1, such that its Q variation gives you the derivative of the zero observable. And this is one form, this is Q form, zero form, so it means that now if you have a cycle, closed cycle,

有点哲学味，但实际上你可以做得相当直接。你可以找到一个观测量，让我把它叫做 psi 1，使得它的 Q 变分给出零观测量的导数。而这个是一形式，这是零形式，零形式，所以这意味着现在如果你有一个闭圈，闭圈，

**[01:25:10–01:26:05]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

> Then the integral, the period of this Psi-1 form along the cycle will be Q-closed. So that way, out of zero observable, we produced another observable, which is now associated to one cycles. But we can continue. So I can now compute the derivative of Psi and get commutator of Psi-2. I can compute the derivative of Psi-2.

那么积分，即这个 Psi-1 形式沿闭圈的周期，将是 Q-闭的。这样一来，从零观测量出发，我们产生了另一个观测量，它现在与一维闭圈相关联。但我们可以继续。所以现在我可以计算 Psi 的导数，得到 Psi-2 的对易子。我可以计算 Psi-2 的导数。

**[01:26:08–01:26:42]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

> so this will give me candidate action and so this there is a way to construct those closed but not exact terms by starting with local observables and producing the building blocks for the actions so the standard N equals to Lagrangian is constructed in this way by starting with the polynomial P which has this following form so you take a quadratic Casimir

所以这会给我候选作用量，所以这里有一种构造那些闭但不恰当的项的方法：从局域观测量出发，并产生作用量的构建块，所以标准的 N 等于 2 的 Lagrangian 就是这样构造的：从具有以下形式的多项式 P 出发，你取一个二次 Casimir

**[01:26:47–01:27:26]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

> For the simple algebra, it is unique up to normalization. So this normalization is called τ. τ is a complex number. And for the theory, so defined to be well-defined, ultimately, the imaginary part of τ should be positive. So if you do this computation, I'll leave it for today. I will leave it as an exercise. Tomorrow, I will tell you what this is. So let me now tell you what psi is, the remaining part.

对于单代数，它在归一化下是唯一的。所以这个归一化叫做 τ。τ 是一个复数。而对于这个理论，要定义良好，最终，τ 的虚部应当为正。所以如果你做这个计算，我今天先把它放下。我把它留作练习。明天我会告诉你们这是什么。那么现在让我告诉你们 psi 是什么，剩下的部分。

**[01:27:39–01:28:50]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

> So I'll just write the formula and I will unpack it tomorrow. So psi, so it's trace. So there are three, basically three terms. So this is written in components in, I mean, more invariantly, this is equal to trace chi wedge IF psi star.

所以我只写下公式，明天再来展开它。那么 psi，它是迹。所以有三个，基本上三项。所以这是用分量写的，我是说，更不变量地，这等于 trace chi wedge IF psi star。

**[01:29:03–01:29:34]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

> So the spacetime metric enters in this formula, so explicitly in the form of the density for the eta sigma sigma bar term. For the kinetic term, connecting psi and sigma bar. And here, the conformal class of the metric is used. So E0 squared is just a real parameter.

所以时空度规进入这个公式，具体以 η σ σ̄ 项的密度的形式。对于动能项，它连接 ψ 与 σ̄。而这里使用的是度规的共形类。所以 E₀² 只是一个实参数。

**[01:29:42–01:30:38]** §7 N=2 拉氏量：Q 恰当项、应力张量与降算子 · 构造

> So tomorrow we will unpack what it is and what we'll get when we eliminate the auxiliary field and how to play with the parameters of this part of Lagrangian to make the path integral computable. Okay, yes, sure. So we have some time for questions. My question is that for the auxiliary field, the two-form field, do I have a gauge symmetry for that? The two-form field, H, nu, nu+, do I have a... Two-form? Yeah, self-dual two-form, yes. Do I have a gauge symmetry for that? Like, equal to... So this guy is...

所以明天我们会展开它是什么，以及当我们消去辅助场时会得到什么，还有如何摆弄这部分 Lagrangian 的参数来使路径积分可计算。好，对，当然。所以我们有一些时间提问。我的问题是，对于辅助场，那个二形式场，我对它有规范对称性吗？二形式场，H，nu，nu+，我有……二形式？对，自对偶二形式，对。我对它有规范对称性吗？比如，等于……所以这个家伙是……


## §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜

**[01:30:39–01:31:21]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

> So it, yes, so it lives in the adjoint representation, also H. Oh, no, I mean. So they all transform in the adjoint representation of the gauge group. I mean, does it have a, like, U1, like, H mu nu equal to, like, D1 form, something like that, because it's two form. No, no, no, it's a, no, this is just, this is the only gauge symmetry it has. You see, it carries non-Abelian gauge index.

所以它，对，所以它生活在伴随表示中，H 也是。哦，不，我是说。所以它们都按规范群的伴随表示变换。我是说，它有没有一个，比如，U1，比如 H mu nu 等于，比如 D1 形式，诸如此类的，因为它是二形式。不，不，不，它是一个，不，这只是，这是它唯一的规范对称性。你看，它携带非阿贝尔规范指标。

**[01:31:21–01:32:14]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

> So it's very hard to make it transform on anything else. Some more questions? If you like, I can write it with more components. So chi mu nu is chi A mu nu. So plus is just a feature that, so as dependence of mu nu goes, it obeys this algebraic constraint, but it carries the Lie algebra index. Any other questions?

所以很难让它按其他任何方式变换。还有问题吗？如果你们愿意，我可以把它用更多分量写出来。所以 chi mu nu 是 chi A mu nu。所以 plus 只是一个特征，就 mu nu 的依赖而言，它服从这个代数约束，但它携带李代数指标。还有其他问题吗？

**[01:32:20–01:32:57]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

> So is this part of discussion works only on like flat spacetime or... So this discussion works on any spacetime, so any x, it doesn't have to be flat. It's just that when x is not flat, the theory defined in this way and the theory defined using spinors in the original formulation are different theories. Oh, okay. So more questions? Yes.

那么这部分讨论只在诸如平坦时空上有效，还是……所以这个讨论在任何时空上都有效，所以任何 X，它不必是平坦的。只是当 X 不是平坦的时候，用这种方式定义的理论与原始表述中用旋量定义的理论是不同的理论。哦，好。还有问题吗？对。

**[01:33:06–01:33:41]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

> Yeah, so earlier when you talked about taking the volume of the Calabi-Yau manifold to infinity, when you tried to increase that, you said that the gravitational degrees of freedom, they just act as background for the gauge fields in R^4. Why is that the case? Is there additional restrictions that one has to impose so that these are not dynamical in R^4? So, one principle you can try to solve them

对，所以之前你谈到把 Calabi–Yau 流形的体积取到无穷大，当你试着把它增大时，你说引力自由度只是作为 R^4 中规范场的背景。为什么是这样？是否必须施加额外的限制，使它们在 R^4 中不是动力学的？那么，一个你可以尝试解出它们的原则

**[01:33:42–01:34:10]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

> I mean, it's really a feature of the approximation. So I'm studying gauge theory in the range of energies which are smaller than the Planck energy. So I'm just, you can try to estimate the amount of gravitational radiation that the localized source of co-dimension 6 emits in 10-dimensional space time.

我是说，这真的是近似的一个特征。所以我在研究能量范围小于普朗克能量的规范理论。所以我只是，你可以试着估计余维数为 6 的局域源在 10 维时空中发射的引力辐射量。

**[01:34:10–01:34:44]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

> So it should scale as some power of the energy of the source with the Planck mass being a denominator. So if my energies are smaller compared to the Planck mass, then I'm fine. And this is why in the, you know, in everyday world, we don't observe the violations of energy conservation, even though most likely we live on the submanifold of a high-dimensional spacetime. Just that we don't have enough energy to excite something and to emit into the bulk.

所以它应该按源能量的某个幂次标度，普朗克质量作为分母。所以如果我的能量相比普朗克质量更小，那么我就没问题。这就是为什么，你知道，在日常世界里，我们观察不到能量守恒的破坏，尽管我们很可能生活在一个高维时空的子流形上。只是我们没有足够的能量去激发什么东西并发射到体空间里。

**[01:34:45–01:35:46]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

> It's a fifth dimension or something. So by the very beginning of the lecture, you mentioned we do the compatifying to a M6 space, and then the two cycles on the M6 could be seen as the gauge, right? It leads, so the two cycles... inside M6, they're responsible for the non-trivial gauge symmetry remaining in four dimensions. Yes. Okay. So can I say I take the Minkowski spacetime as the base space and the M6 as the fiber and I... So it could be much more... Yeah, it's a... Okay. Maybe it's a good... I mean, it's a good part of the... There's some historic history there. So how people thought...

是第五维之类的。所以在讲座最开始，你提到我们紧化到一个 M6 空间，然后 M6 上的两个闭圈可以看作规范，对吧？它导致，所以那两个闭圈……在 M6 内部，它们负责四维中残留的非平凡规范对称性。对。好。那么我可以说我把 Minkowski 时空作为底空间、把 M6 作为纤维，然后我……所以它可以更……对，这是一个……好。也许这是一个好的……我是说，这是……的一个好的部分。那里有一些历史。所以人们当时是怎么想的……

**[01:35:46–01:36:29]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

> Where do the gauge fields come from? So mathematically, gauge field, let's say G gauge field, so G gauge field, it's a one form valued in G, but it's one form not on spacetime, but on the principal bundle. So there is a hidden space with the fiber being the group itself.

规范场从哪里来？所以从数学上说，规范场，比如说 G 规范场，所以 G 规范场，它是一个取值在 G 中的一形式，但它不是时空上的一形式，而是主丛上的一形式。所以有一个隐藏的空间，其纤维就是群本身。

**[01:36:29–01:37:02]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

> standard construction. And so what I'm describing here, in a sense, can be phrased in this language. But it's very different from the construction where the gauge group is engineered from the Calabi-Yau. Because, first of all, this P, the fiber, is G, right? So G could be of dimension 248, for example. So G is E8. So the principal bundle here has a huge dimension.

标准构造。所以我在这里描述的东西，在某种意义上可以用这种语言表述。但它与从 Calabi–Yau 工程出规范群的构造非常不同。因为首先，这个 P，纤维，是 G，对吧？所以 G 的维数可以是 248，比如说。所以 G 是 E8。所以这里的主丛有巨大的维数。

**[01:37:02–01:37:35]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

> 248 plus 4, much larger than 10, right? So somehow, having the Calabi-Yau is a different way of engineering the symmetry, and it uses, in a sophisticated way, string theory. So I did not explain how it goes, but roughly speaking, this Calabi-Yau encodes the Dynkin diagram of the group G.

248 加 4，比 10 大得多，对吧？所以不知怎么地，拥有 Calabi–Yau 是一种不同的工程出对称性的方式，而且它以某种精细的方式使用了弦理论。所以我没有解释它是怎么进行的，但粗略地说，这个 Calabi–Yau 编码了群 G 的 Dynkin 图。

**[01:37:35–01:38:04]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

> Unfortunately, unfortunately, I mean, you cannot see the symmetry itself emerging in a simple way. It's a very non-trivial duality, which actually was discovered mathematically. We will discuss that. So part of that is the so-called McKay duality. It's duality between the simple Lie groups and Kleinian singularities. So they're precisely those sort of faults of the type I was mentioning earlier.

不幸的是，不幸的是，我是说，你无法简单地看到对称性本身浮现出来。这是一个非常非平凡的对偶，它实际上是数学上被发现的。我们会讨论它。其中一部分就是所谓的 McKay 对偶。它是单李群与 Kleinian 奇点之间的对偶。所以它们正是我之前提到的那种〔?〕。

**[01:38:05–01:38:33]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

> So string theory gives a kind of a physical realization of this duality by saying that if you have strings propagating on such singularity, then the low energy modes will correspond to the gauge bosons of symmetry G. But it's a very tricky statement. So if you just make the Calabi-Yau fiber over R^4, it will not reproduce all of the structures.

所以弦理论给出了这种对偶的一种物理实现：它说如果你有这样的奇点上的弦传播，那么低能模式将对应于对称性 G 的规范玻色子。但这是一个非常微妙的陈述。所以如果你只是把 Calabi–Yau 纤维化到 R^4 上，它不会重现所有结构。

**[01:38:33–01:38:58]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

> So Calabi-Yau fibering over R^4, it's part of the gravity business. That's part of the gravitational dynamics. But this dynamics, it's a gauge dynamics which is additional to gravity dynamics. And so it's a slightly different story. But we will be fibering Calabi-Yau over R^4 in our lectures because we will use...

所以把 Calabi–Yau 纤维化到 R^4 上，那是引力事务的一部分。那是引力动力学的一部分。但这个动力学，它是附加在引力动力学之外的规范动力学。所以这是稍微不同的一件事。但在我们的讲座中我们会把 Calabi–Yau 纤维化到 R^4 上，因为我们将使用……

**[01:38:58–01:39:34]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

> This little gravity has to show to simplify the analysis of gauge theory. So we will use that trick, but differently. Maybe time for coffee? Yes, yes. Right, right. So that's what I was saying, that if I was to do this in field theory, that would be a singular thing to do. Field theory is ill-defined on such spaces, but string theory is well-defined.

这个小小的引力必须〔?〕来简化规范理论的分析。所以我们会用那个技巧，但用法不同。也许到咖啡时间了？对，对。对，对。所以这就是我刚才说的，如果我要在场论里做这件事，那会是一件奇异的事情。场论在这样的空间上是定义不良的，但弦理论是定义良好的。

**[01:39:34–01:40:02]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

> And what happens is that not only closed strings are well defined, but also these D-branes, which are open strings with some boundary conditions, can be placed exactly at the singularity. And when they're placed exactly at the singularity, the type of gauge theory you get on those D-branes will be of the quiver type, which we will discuss. So that's exactly what we will be doing.

发生的事情是，不仅闭弦是定义良好的，而且这些 D-膜——它们是带某些边界条件的开弦——可以恰好放在奇点上。当它们恰好放在奇点上时，你在这些 D-膜上得到的规范理论将是箭图类型的，我们会讨论这个。所以这正是我们将要做的。

**[01:40:03–01:40:33]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

> Let's take one more, because I promised here. We have the action on the content field by the scalar supercharge. What if we act on the one form, two form, and what's the further meaning of it? Right, so these other supercharges, so Q-bar and Q-plus, they also act on those fields. I mean, if I were to write the whole...

让我们再取一个，因为我在这里答应过。我们有标量超荷对内容场的作用。如果我们作用在一形式、二形式上会怎样，它进一步的意义是什么？对，所以这些其他超荷，即 Q-bar 和 Q-plus，它们也作用在这些场上。我是说，如果我要写出整个……

**[01:40:33–01:41:03]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

> table of transformations, it will have taken all the blackboard. It's just that I will not use that in my lecture, so that's why I don't try it. But you can, I mean, you can reconstruct them. The main thing is that in these twisted notations, the superalgebra is very simple. The anticommutator was Q with Q̄_\mu is translation in the mu direction, and the anticommutator of Q^+_{\mu\nu} with Q̄_\lambda is

变换表，那会占满整个黑板。只是我在讲座中不会用到它，所以我才不尝试写。但你可以，我是说，你可以重构它们。要点是在这些扭曲记号中，超代数非常简单。反对易子是 Q 与 Q̄_\mu 是 mu 方向的平移，而 Q^+_{\mu\nu} 与 Q̄_\lambda 的反对易子是

**[01:41:03–01:41:26]** §8 提问与讨论：辅助场、引力退耦与奇点上的 D-膜 · 注

> epsilon, mu, nu, sorry, mu, nu, lambda, rho, B sub rho. Further questions can be postponed to coffee time, I think. Let's thank Nikita again. And then we meet again at...

epsilon，mu，nu，抱歉，mu，nu，lambda，rho，B sub rho。我想，进一步的问题可以推迟到咖啡时间。让我们再次感谢 Nikita。然后我们下次再见是在……
