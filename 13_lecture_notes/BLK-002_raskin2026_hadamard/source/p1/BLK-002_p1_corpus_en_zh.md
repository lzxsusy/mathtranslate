# Sam Raskin, 2025-07-11, 射影曲线上的几何 Langlands（第 5 讲）— 英中对照

英文＝转写纠错稿，中文＝对照讲义术语表（`glossary.tsv`，185 条冻结）译出，每块一行元数据。
听不清处以 `〔?〕` 标出。


## 1.1

**[00:00:00–00:01:36]** p3 · §1.1 · `sec:1.1` · 引子

> Thank you so much for the invitation it's a big subject and it's not possible to say everything and so I guess the overall thing is I would kind of like to go from I would like to describe generally what's been happening in the area over the last five-ish years and I also would like to kind of get to more recent topics of interest and but I don't have a I would say I'm not super committed to any agenda. There's different possible choices to make about which way to go. And so getting feedback from people is great. If you want to ask questions, questions are wonderful. And if there are things people want to hear, then tell me after the lecture and I'll try to do them this week. Well, these weeks. Okay, so I guess today I want to start with a kind of general,

非常感谢邀请。这是一个很大的题目，不可能什么都讲到，所以我想，总的来讲，我大概想从——我想大致描述一下过去五年左右这个领域里发生的事情；同时我也想讲到一些更近期的、大家感兴趣的话题。不过我并没有一个——我会说，我并不特别执着于某个既定议程。往哪个方向走，有几种可能的选择。所以能得到大家的反馈是很好的。如果想提问，问题非常欢迎。如果有大家想听的内容，讲座之后告诉我，我会尽量在这周做。嗯，这几周。好，那么我想今天先从一个比较一般的、

**[00:01:36–00:02:41]** p3 · §1.1 · `sec:1.1` · 引子

> So the setup is the following. So, yeah, and I guess also, you know, people... If I say things, and again, questions are great, so if I say things that don't make sense, just ask. So the setup is X, a smooth projective curve over some kind of field K, and G, a reductive group. So let's say for me, reductive always means split and connected.

那么设定是这样的。那么，对，另外我想，大家……如果我说了什么——还是那句话，提问很好——所以如果我说了讲不通的东西，直接问就行。设定是：X 是某个域 K 上的光滑射影曲线，G 是约化群。对我来说，就说约化总是指分裂且连通的。

**[00:02:41–00:03:52]** p3 · §1.1 · `ex:dr` · 例

> and then I'm going to take G∨ to be the Langlands dual group I guess I'll say more about this in just a second and the other thing I fix is a theory of sheaves so I can write sheaves on let's say sheaves for for varieties and schemes and stacks over this field K. And these are always going to take values with coefficients in some kind of field that I'm always going to call E, and this is going to be a field of characteristic zero. So just to have examples in mind for what I mean by sheaves, so concretely, so the

然后我取 G∨ 为 Langlands 对偶群，我想我马上就会多讲一点。另一件我固定下来的东西是一套层论，这样我就可以写——就说——这个域 K 上的簇、概形和叠上的层。而这些层总是取值于某个域，我一律把它叫作 E，而 E 将是特征零的域。为了对「层」指的是什么心里有个例子，具体地说，那么

**[00:03:52–00:04:50]** p3 · §1.1 · `ex:betti` · 例

> So there's the sort of de Rham setting. So here, my K is a field of characteristic zero. My E is equal to K. And by sheaves on some space Y, I mean the category of D modules on Y. So essentially, in the case when Y is, let's say, smooth affine variety, this is just... smooth variety, this is just a quasi-coherent sheaf on Y with a connection, algebraic flat connection. Another example is when K is equal to C and E is any field containing Q, for example Q, then I can take sheaves on Y to be for example

那么有所谓的 de Rham 情形。这里我的 K 是特征零的域，我的 E 等于 K。而所谓某个空间 Y 上的层，我指的是 Y 上 D-模的范畴。所以本质上，当 Y 是——比如说光滑仿射簇时，这就只是……光滑簇，这就只是 Y 上一个带联络的拟凝聚层，代数平坦联络。另一个例子是当 K 等于 C、E 是任何包含 Q 的域，比如 Q，那么我可以取 Y 上的层为，例如

**[00:04:50–00:06:02]** p3 · §1.1 · `ex:etale` · 例

> constructible sort of Betti sheaves. So I take the complex points of Y, I give it the kind of analytic topology, like the I'm just writing that because it's some transcendental thing, but just like the usual topology, and I consider constructible sheaves on the space. And sometimes it's convenient to say that this is contained inside of sheaves all of Y, which is all Betti sheaves, not necessarily constructible. And let's say, yeah, okay, by constructible, I really mean weakly constructible, and I also allow colimits of these things, so. Okay, that was more technical than I wanted to be, just some words for specialists.

可构造的、Betti 型的层。我取 Y 的复点，给它那种解析拓扑——我这么写只是因为它是个超越的东西——但就是通常的拓扑，然后考虑这个空间上的可构造层。有时候方便的说法是，它包含在 Y 上所有层之内，也就是所有 Betti 层，不一定可构造。就说，对，好，所谓可构造，我其实指的是弱可构造，而且我也允许这些东西的余极限，所以。好，这比我本来想要的更技术了一点，只是给专家们的几句话。

**[00:06:02–00:06:34]** p3 · §1.1 · `sec:1.1` · 定义

> And then the last example that I will want to care about is K is arbitrary, E is going to be Qℓ-bar for L, invertible in K, prime, well, L is prime, and I co-prime to the characteristic. And then I take sheaves to be étale sheaves.

那么最后一个我要关心的例子是 K 任意，E 取为 Qℓ-bar，其中 L 是素数、在 K 中可逆，嗯，L 是素数，且与特征互素。然后我取层为 étale 层。

**[00:06:41–00:07:12]** p3 · §1.1 · `sec:1.1` · 定义

> Okay, so these are the kind of three sheaf theoretic settings that I have in mind generally. And geometric Langlands sort of plays out in different ways depending on which one you take. And the relationships between the different versions of geometric Langlands is one of the sort of, I think, really... Yeah, I would say the relationships between these different forms of geometric Langlands is sort of a big, important, recent theme.

好，那么这些就是我一般心里有的三种层论设定。而几何 Langlands 会依你取哪一种而以不同方式展开。不同版本的几何 Langlands 之间的关系，是那种我觉得真的很……对，我会说，这些不同形式的几何 Langlands 之间的关系，是一个重大的、重要的、近来的主题。

**[00:07:12–00:08:28]** p3 · §1.1 · 题外

> So then in this case, so what we form is bun G. So this is the stack of G bundles on X. And then the main object of study is sheaves on bun G, maybe certain sheaves on bun G in practice, but let's say at first approximation it's sheaves on bun G. and then inside of and then so I don't just want to study this category I want to study well let me just I get want to say what the basic kind of objects of study in this category are and what kinds of things we're looking at here and and that will be discussed more over the series of lectures so the first thing is that this has what are called Hecke symmetries and

那么在现在这种情况下，我们构造的是 Bun_G。这是 X 上 G-丛的叠。然后主要的研究对象是 Bun_G 上的层，实际上也许是 Bun_G 上的某些层，但粗略地说就是 Bun_G 上的层。然后在这之内——然后，我不只是想研究这个范畴，我想研究——好吧，让我先说一下这个范畴里基本的研究对象是什么、我们在这里看的是些什么东西，这些在后续系列讲座里还会多讲。第一件事是，它具有所谓的 Hecke 对称性，并且

**[00:08:28–00:09:37]** p4 · §1.1 · 引子

> and then the next thing is that there are sort of various classes of objects and it's not as weird as I thought and okay the objects have different names so so they're sort of Whitaker kind of style objects there are Eisenstein style objects and then the third is Kac-Moody sort of localisation, localised objects, and this is special to the DRAM setting. And so generally speaking, what geometric language is about is about kind of understanding this category of sheaves with its Hecke symmetries and the relationships between these Whitaker, Eisenstein, and Katz-Moody localized objects. And the relationships between each of these three classes with the Hecke symmetries. So this is kind of

然后接下来是，有各种各样的对象类，它没有我原先以为的那么奇怪。好，这些对象有不同的名字：有 Whittaker 型式的对象，有 Eisenstein 型式的对象，第三个是 Kac–Moody 型的局部化、局部化对象，而这是 de Rham 情形特有的。所以一般来说，几何 Langlands 讲的就是理解这个带 Hecke 对称性的层范畴，以及这些 Whittaker、Eisenstein 和 Kac–Moody 局部化对象之间的关系，还有这三类对象各自与 Hecke 对称性之间的关系。所以这是某种

**[00:09:38–00:11:05]** p4 · §1.1 · 引子

> The package, and what I want to do is be unwinding this package. Okay, any questions at this point? I don't, so yeah, I don't, I don't. Other questions? I mean, yeah. There are certain extra structures you could consider, like Hodge module structures and so on, but kind of... It's usually difficult to find interesting phenomena somehow when you do that. Hard for me. Okay, so, other questions? Okay, so now I guess I just want to get the various versions of the geometric Langlands conjecture on the board. So the first is the sort of most classical one, which is due to Galenson and Drinfeld.

一整套东西。我想做的是把这套东西一层层拆开。好，到这儿有什么问题吗？我不——那么，对，我不，我不。别的问题？我是说，对。你可以考虑某些额外的结构，比如 Hodge 模结构等等，但多少……那样做的时候，通常很难找到有趣的现象。对我来说很难。好，那么，别的问题？好，那么现在我想我就先把几何 Langlands 猜想的各种版本写到黑板上。第一个是最经典的那个，由 Galenson〔?〕和 Drinfeld 提出。

**[00:11:05–00:12:14]** p4 · §1.1 · 引子

> This sort of correction by, this refinement by, well, maybe let me say, first a little, just let me say some slight words about motivation. So what the Langlands philosophy says, it says that there's a connection between some kind of automorphic forms and some kind of And this is automorphic forms, so this sort of depends on G. And automorphic forms, let me say, they also depend on, for example, a choice of global field, and the global field is encoded by the curve X here. And then these are supposed to be corresponding to some kind of representations of something like a Galois group of your global field into this group G∨.

这种由……作出的修正，这种由……作出的加细，嗯，也许让我先说几句动机，就一点点。Langlands 哲学说的是，在某种自守形式与某种——而这是自守形式，所以这多少依赖于 G。而自守形式，让我说，它们也依赖于，比如说，整体域的选择，而整体域由这里的曲线 X 编码。然后这些应该对应于某种东西的表示，像是你的整体域的 Galois 群到这个群 G∨ 的表示。

**[00:12:15–00:13:20]** p4 · §1.1 · 引子

> There are many challenges in turning this into something more precise. So for me, there are various mysteries here. So one of them is, what kind of Galois group? what sort of correspondence exactly do you expect and then there are also sort of maybe some kind of technical points which is that there's sort of if you try to think too naively about a correspondence here in different formulations then you run into things like kind of there's this Arthur multiplicity formula

要把它变成更精确的东西，有很多挑战。对我来说，这里有好些谜。其中之一是：什么样的 Galois 群？你究竟期待什么样的对应？然后也许还有一些技术上的点，就是——如果你在不同表述下过于天真地设想这里的对应，就会撞上类似这种东西：有这个 Arthur 多重性公式

**[00:13:20–00:14:34]** p4 · §1.1 · 引子

> that sort of corrects maybe some kind of naive expectations that you might have. And yeah, so I just sort of want to have that as kind of a general framework. And then I want to advertise that sort of one nice feature of the geometric Langlands theory is that you have sort of, we sort of really have kind of best hope conjectures, well, theorems, in the global setting. And there are many, many deficiencies also, and it's a technical subject in a lot of ways, but I sort of want to just maybe highlight this as sort of one piece of motivation. So the idea here is that, which probably many people have seen, so

它多少会修正你可能有的某些天真预期。对，所以我只想把它作为一个大致的框架。然后我想宣传一点：几何 Langlands 理论的一个好性质是，我们多少真的有了那种——最有希望的猜想，嗯，定理，在整体情形下。也有很多很多不足，而且它在很多方面是个技术性的学科，但我只想也许强调这一点，作为一条动机。这里的想法是——可能很多人都见过——那么


## §5.2 范畴化的几何 Langlands 等价

**[00:14:35–00:16:11]** p18 · §5.2 · `thm:LG` · 定理

> well, let me just say it very briefly and then I can say more if you want so the idea is that this category of sheaves on Bun_G plays the role of unramified automorphic functions and this is some kind of via some standard analogies in geometric representation theory and so the goal and then this sort of The role of this Galois group is going to be played by some kind of suitable fundamental group. And let me put Galois a little bit in quotes because there's this approximately symbol and there's sort of a long story about what kind of expectations you should have for this sort of object that goes here. Yeah, so now let me just get on the board various forms of

嗯，我就非常简短地说一下，然后如果你愿意我可以多讲。想法是，Bun_G 上这个层范畴扮演的是非分歧自守函数的角色，这是通过几何表示论里一些标准的类比而来的某种东西。然后目标是——而这个 Galois 群的角色将由某种合适的基本群来扮演。让我给 Galois 稍微加上引号，因为这里有个「近似」符号，而且关于该对这个位置上的这类对象抱什么样的期待，有一长串故事。对，那么现在我就把各种形式的

**[00:16:11–00:17:21]** p18 · §5.2 · `thm:LG` · 定理

> of the geometric Langlands correspondence. So the first is due to, like I was saying before, Beilinson and Drinfeld, with this correction due to Arinkin and Gaitsgory. And it says that the category of D modules on, so this is the de Rham version, category of D modules on Van G is equivalent to some kind of and coherent sheaves with nilpotent singular support. So it's a whole mouthful. I'll say what these words mean in a little bit. On Loxus-G-Check-Durham, so here, Loxus-G-Check-Durham is equal to the moduli of G∨ bundles with connection on X. I don't know, for people who like a lot of formalism, this is

几何 Langlands 对应写到黑板上。第一个，就像我刚才说的，归功于 Beilinson 和 Drinfeld，带有 Arinkin 和 Gaitsgory 的修正。它说的是，Bun_G 上 D-模的范畴——所以这是 de Rham 版本——Bun_G 上 D-模的范畴等价于某种具有幂零奇异支撑的归纳凝聚层。真是一大串拗口的词。这些词是什么意思，我过一会儿会讲。在 LocSys_{G∨} 上——这里 LocSys_{G∨} 等于 X 上带联络的 G∨-丛的模空间。我不知道，对于喜欢大量形式化的人，这是

**[00:17:21–00:18:31]** p18 · §5.2 · `thm:LG` · 定理

> the stack of maps from X to ROM into BG check. It's like one way to write it for people who like those kinds of formulas. Just put it in parentheses. So let me just say one word about this, about the geometry of the stack for a moment. So this moduli space of local systems, so this maps down to this the spun G, and then there are various fibres here, just to give a feeling. So if you have a G bundle, then the fibre is going to be the space of connections on PG, which is equal to either an empty set or a torsor for global sections of the corresponding adjoint bundle, tensor with one forms.

从 X 到〔?〕再到 BG^∨ 的映射叠。对于喜欢这类公式的人来说，这算是写法之一。就把它放在括号里吧。那么关于这个，我关于这个叠的几何就先说一句话。那么这个局部系统的模空间，它映到下面这个 Bun_G，然后这里还有各种各样的纤维，只是给大家一个感觉。所以如果你有一个 G-丛，那么纤维就会是 P_G 上联络的空间，它等于空集，或者等于相应伴随丛的整体截面张上一次形式所构成的挠子。


## 1.1

**[00:18:31–00:19:27]** p3 · §1.1 · 题外

> And as a technical comment, this stack, so it's just to give a little bit of a feeling, like this is some kind of very nicely behaved moduli stack. And in fact, it's even more nicely behaved than Bun_G in the sense that it's quasi-compact. the spongy is somehow a very large object it has this sort of big it's a union of many many opens this sort of Harder–Narasimhan stratification and for sort of most terms in that Harder–Narasimhan stratification they don't admit any connections and so this doesn't talk to somehow many of the bad things about this space

作为一个技术性评论：这个叠——只是给大家一点感觉——它是某种行为非常好的模叠。而事实上，它甚至比 Bun_G 行为还要好，意思是它是拟紧的。Bun_G 在某种意义上是个非常大的对象，它有这种大的……它是很多很多开集的并，就是所谓的 Harder–Narasimhan 分层；而在那个 Harder–Narasimhan 分层里，大部分项都不容许任何联络，所以这在某种意义上跟这个空间的许多坏东西并不打交道。

**[00:19:30–00:20:30]** p3 · §1.1 · 题外

> And then there's this mouthful of IndCoh and Nilp, and let me just kind of hold off on that for just a moment. Maybe let me... I meant to say one other thing about it. Okay, I'll put it up here. So this has a quotient functor onto LocSysGCheck, and this quotient functor, it's not an equivalence, but it's sort of... Let me say it's not super far from an equivalence. And the kind of general idea here is that if you took the Langlands philosophy a little bit naively, then you would say that these two categories are supposed to be equivalent to each other, and this is supposed to be kind of like an Arthur multiplicity formula style correction. And I guess I would like to ideally say more about that by the end of these lectures. Okay, questions at this stage?

然后就有这个绕口的 IndCoh 和 Nilp，这个我先暂时搁一搁。也许让我……我本来还想说另外一件事。好，我把它写在这上面。所以这个有一个到 LocSys_{G∨} 的商函子，而这个商函子不是等价，但它算是……让我说，它离等价并不太远。而这里的大致想法是：如果你稍微天真地看待 Langlands 哲学，那你会说这两个范畴应该是彼此等价的，而这个东西应该算是某种 Arthur 重数公式式的修正。我想理想情况下，我希望在这些讲座结束之前能多讲一点这个。好，到这一步有问题吗？

**[00:20:32–00:21:51]** p3 · §1.1 · 题外

> I think this example is kind of seamless. Very big categories of equivalents. You don't think about all of them. Right. Yeah. Yeah. So that's right. And that motivates the next thing I'm going to say. OK. So there are sort of these other variants. The next one is due to Ben-Zvi and Nadler, and this is what we call Betti geometric Langlands. And it says the following, so what we'll do is we'll take Luxus, G∨, Betti to be just sort of the character stack. So this is, if you like, it's like a stack of Betti local systems on X.

我觉得这个例子算是无缝的。非常大的等价范畴。你不会把它们全都想一遍。对吧。对。对。所以就是这样。而这激发了我接下来要说的东西。好。所以有这些其他的变体。下一个归功于 Ben-Zvi 和 Nadler，这就是我们所说的 Betti 几何 Langlands。它说的是下面这个：我们要做的是把 LocSys_{G∨,Betti} 就取成特征叠。所以这个，如果你愿意，它就是 X 上 Betti 局部系统的叠。

**[00:21:51–00:23:11]** p3 · §1.1 · 题外

> X of C analytic, maybe. And so, suitably understood, this is the stack of maps from the just sort of usual fundamental group of X into G∨, modular, the conjugation action of G∨. And let me just say, you need more care in the case when X is equal to P1, just somehow there's like a lot of derived structures that go on here and let me just kind of comment that all other curves are K(π,1)s so the fundamental group is a good object and yeah there's still a derived structure for any genus that's right but for me that's sort of built into the definitions always and I guess I just sort of want to say like when I so like

也许是 X(C) 解析的。那么，在适当理解之下，这是从 X 的通常基本群到 G∨ 的映射叠，模掉 G∨ 的共轭作用。而我要说，当 X 等于 $P^1$ 的时候你需要更小心，就是这里会牵扯到很多导出结构；而我只想评论一句：所有其他曲线都是 $K(\pi,1)$，所以基本群是个好的对象；而且是的，对任何亏格都仍然有导出结构，没错，但对我来说这总是已经包含在定义里了；我想我就是想说，像是当我……所以像

**[00:23:11–00:23:44]** p3 · §1.1 · 题外

> If you want, you could say, like, X-BETI equals, like, the homotopy type of X of C with the analytic topology, and then this loxys G∨ BETI, it's given just like over here, it's sort of the space of maps from this, like, this homotopy type into BG-check. It's given by the same sort of formula, and I'm just sort of saying, if you kind of...

如果你愿意，你可以说 X_BETI 就等于 X(C) 带解析拓扑的同伦型，然后这个 LocSys_{G∨,BETI}，它就由这边这个给出，它是从这个……这个同伦型到 BG^∨ 的映射空间。它由同一类公式给出，而我只是在说，如果你有点……

**[00:23:44–00:24:18]** p3 · §1.1 · 题外

> If you treat this like the classifying space of a group, which it is outside of the case when x is equal to p1, then you would interpret the formula in this way. And otherwise, you sort of need to account for π₂. So the derived structure is always there, but if you interpret these things in the derived way, well, first of all, the derived structure is not always there, so if the group is semi-simple and the genus is at least 2, you don't have to worry about the derived structures.

如果你把它当成群的分类空间——在 X 不等于 $P^1$ 的情形之外它确实就是——那么你就会这样来解读这个公式。而否则的话，你就得把 $\pi_2$ 考虑进去。所以导出结构总是在那里，但如果你用导出的方式来解读这些东西——首先，导出结构并不总是在那里，所以如果群是半单的、亏格至少为 2，你就不必担心导出结构。

**[00:24:19–00:25:38]** p3 · §1.1 · 题外

> and um uh well in theory you don't have to worry about them and um uh but that's that's not that's not the issue I'm worried about it's more like if you interpret this in the language of derived algebraic geometry you'll get a slightly wrong answer um so you should sort of replace this more by like a fundamental groupoid in the case of p1 specifically okay so so that's that's kind of the um uh the spectral side of the equivalence in this case and what they say is that um uh you take the category of um you take some category of sheaves um and well i guess i i normalized my notation before a little bit and then they say that this is going to be equivalent to the same sort of uh formula um uh so what is this category so

而且呃，理论上你不必担心它们；呃，但那不是……那不是我所担心的问题，更像是：如果你用导出代数几何的语言来解读这个，你会得到一个稍微错误的答案。呃，所以特别是在 $P^1$ 的情形，你应该把这个更多地换成像是基本群胚的东西。好，那么这就是这个情形下等价的呃，谱那一侧。而他们说，呃，你取……范畴，呃，你取某个层的范畴，呃，而且我猜我之前把记号稍微规范化了一下；然后他们说这将等价于同一类的呃，公式，呃。那么这个范畴是什么呢，那么

**[00:25:38–00:26:59]** p3 · §1.1 · 题外

> I'll say more about this category later in sort of simple terms later but the official definition is that these are these are again sort of weakly constructible sheaves with Kashiwara–Schapira singular support contained inside of what's called the global nilpotent cone inside of the cotangent space to Bun_G so there's sort of this Nilp and this Nilp and this is kind of some sort of Nilp in a Higgs bundle sense and this is some sort of Nilp in a kind of local system sense and they're a little bit different flavours but this conjecture has the sort of at the level of symbols it's sort of there's something very pleasant about it and so these objects are all at least like weakly constructible objects and

这个范畴我以后再以某种简单的说法多讲一些，但官方定义是：这些又是某种弱可构造层，其 Kashiwara–Schapira 奇异支撑包含在所谓整体幂零锥里面，而这个整体幂零锥在 Bun_G 的余切空间里。所以有这么一个 Nilp 和这么一个 Nilp，这个在某种意义上是在 Higgs 丛意义下的某种 Nilp，而这个在某种意义上是在局部系统意义下的某种 Nilp，它们风味略有不同，但在这个猜想里，在符号的层面上，它有种让人很舒服的东西。而这些对象至少都是弱可构造对象，而且

**[00:26:59–00:27:29]** p3 · §1.1 · `rem:rh` · 注

> you run into kind of like you could I think different people have very different mindsets about these things so when I talk about weakly constructible things like like maybe this Bun_G is something like the Jacobian and I can sort of push forward the constant sheaf from the universal cover of the Jacobian down to the Jacobian so that's like that's an infinite rank local system and I think some algebraic geometers find that kind of object to be kind of pathological because it doesn't have

你会碰到……我觉得不同的人对这些东西的心态非常不同。所以当我谈弱可构造的东西时，比如也许这个 Bun_G 有点像雅可比簇，而我可以把常数层从雅可比簇的通用覆盖推到雅可比簇上，那么那就是一个无限秩的局部系统；我想有些代数几何学家会觉得那种对象有点病态，因为它没有

**[00:27:29–00:27:57]** p3 · §1.1 · `rem:rh` · 注

> a corresponding object inside of these D modules on Bun_G. So Riemann-Hilbert compares vector bundles with connection to finite rank local systems. And infinite rank local systems are kind of out of reach for algebraic geometry. And so this category allows those kinds, those are the sort of corresponding pathological objects, so to say, if non-holonomic things are the pathological objects here.

在 Bun_G 上这些 D-模里对应的对象。所以 Riemann–Hilbert 是把带联络的向量丛与有限秩局部系统作比较。而无限秩局部系统对代数几何来说有点够不着。所以这个范畴容许那些东西，那些就是相应的病态对象，可以说，如果非 holonomic 的东西才是这里的病态对象的话。

**[00:27:57–00:29:05]** p3 · §1.1 · 题外

> This is kind of like mirror symmetry statement. Yeah, I mean, I think the sort of picture that people are supposed to have is that there's sort of like two four-dimensional theories here, and there's sort of an A model, which is sort of equivalent to some B model in the four-dimensional theories. and that when you compactify this along along like this Riemann surface then you get two two-dimensional theories and the the equivalence between the two-dimensional theories is sort of mirror symmetry for cotangent spaces of Bun_G and Bun_G chuck and and so yeah it's kind of like the the just bare equivalence of categories in this form or this form you can think of as mirror symmetry but you can like

这有点像镜像对称的陈述。对，我的意思是，我想大家应该有的图景是：这里有某种两个四维理论，其中有某种 A 模型，它在四维理论里等价于某个 B 模型。而当你沿着……沿着这个 Riemann 曲面紧化它的时候，你就得到两个二维理论，而这两个二维理论之间的等价就是 Bun_G 和 Bun_{G∨} 的余切空间之间的镜像对称。所以是的，它有点像：这种形式或那种形式下的范畴的裸等价，你可以看作镜像对称，但你可以像

**[00:29:05–00:29:33]** p3 · §1.1 · 题外

> Let me just say that that sort of misses some amount of structure that's not present in general, I would say, in the general mirror symmetry formalism, which is that both of these categories really talk to the curve X, and that's related to this theory of Hecke symmetries. So this general theory of Hecke symmetries would be sort of invisible, and that's sort of remembering that it came from 4D in some sense.

我只想说，那样会漏掉一些结构，而这些结构在一般的镜像对称形式化里，我会说一般是不出现的，那就是：这两个范畴都真正跟曲线 X 挂钩，而这跟 Hecke 对称的理论有关。所以这个一般的 Hecke 对称理论会是某种看不见的东西，而那在某种意义上就是记得它来自 4D。

**[00:29:34–00:30:29]** p3 · §1.1 · 题外

> other questions comments could you talk later about how considering the different shifts theory you learn something more geometric lines because it seems like you guys are always working in the de Rham setting and like what is interesting by considering also Betti or edal what is what you say in the beginning that considering all the different shifts theory So could you talk more about this? Yes, I would very much like to do this. Yep, absolutely. Thank you.

还有其他问题、评论吗？你以后能不能讲讲，考虑不同的层论会怎样让你学到更几何的东西，因为看起来你们总是工作在 de Rham 的设定里，那么也考虑 Betti 或者 étale 有什么意思？就是你一开始说的，考虑所有这些不同的层论——所以你能不能多讲讲这个？是的，我非常想讲这个。对，绝对可以。谢谢。

**[00:30:29–00:31:36]** p3 · §1.1 · 题外

> Not as, no, yeah, yeah, exactly. You're asking about the Higgs moduli space. I would not, not, not say that that's, you know, I'm not even sure what, exactly what kind of object it should be because, yeah. Other questions, comments? Also, you said that If it's not stable enough, related to Harder–Narasimhan, you have a characterization of when your G-bundle has a flat connection. What is it precisely? Like when does a G-bundle have a connection? Let me say it for GLN, just because it's... Okay, I can probably say it for G also. So the statement for GLN is that if you have a vector bundle and you write it as a direct sum of

不是，不，对，对，正是。你问的是 Higgs 模空间。我不会、不会、不会说那个是，你知道，我甚至不确定它到底应该是什么样的一种对象，因为，对。还有其他问题、评论吗？还有，你说过，如果不够稳定，跟 Harder–Narasimhan 有关，你对 G-丛什么时候有平坦联络有一个刻画。那具体是什么？就是 G-丛什么时候有联络？我拿 $GL_N$ 来说吧，只是因为这样……好，我大概也能对 G 说。所以 $GL_N$ 的陈述是：如果你有一个向量丛，把它写成……的直和

**[00:31:36–00:32:37]** p3 · §1.1 · 题外

> of other vector bundles, then you want each of the sum, or maybe you write it as a direct sum of indecomposable bundles, you want each of those indecomposable bundles to have degree zero. I think the general statement is that whenever you have a, if you have this G bundle and you have a reduction down to a Levi, then, like, What do I want to say? So you can take the degree of that sort of reduced bundle, that's going to be an element inside of pi1 of the Levi, which is some abelian group, and I want that class to be torsion. So in other words, if you go to pi1 of the Levi, tensor Q, you have to be a little bit careful about that, then it's zero.

……其他向量丛的，那么你要求每个直和项——或者也许你把它写成不可分解丛的直和——你要求那些不可分解丛每一个的次数都是零。我想一般性的陈述是：每当你有一个——如果你有这个 $G$-丛，并且有到 Levi 的一个约化，那么，呃，我想说什么来着？所以你可以取那个约化丛的次数，它会落在 Levi 的 $\pi_1$ 里面，是个元素，而 $\pi_1$ 是某个阿贝尔群，我要求那个类是小挠元。换句话说，如果你去到 Levi 的 $\pi_1$ 再张量 $\mathbb{Q}$——这地方你得稍微小心——那么它就是零。

**[00:32:45–00:33:45]** p3 · §1.1 · 题外

> Actually, this example again, very big categories, not maybe like what you will see afterwards, but it's kind of like half of, functional half of what we've got in the first example. It's a pretty huge category, this is. Before you get, in a sense, the Fourier–Mukai variety of dimension, you get, in that case, representation, sort of. three abelian book-centre generations, the same as models of choral renannals, stuff like this, and we have a very big model set, and I think about actual construction. Correct. And once again, you've given me... And in practice, the rest will be much smaller categories. Yep, that's exactly right. So the third example is much smaller categories.

其实，这个例子又是——非常大的范畴，也许不像你们之后会看到的那样，但它有点像第一个例子里所得东西的一半，函数的那一半。这是个相当大的范畴，这个。在你得到，在某种意义上，维数为 Fourier–Mukai〔?〕的簇之前，你得到，在那个情形下是表示，有点像。三个阿贝尔〔?〕，跟〔?〕的模型一样，诸如此类，而且我们有一个非常大的模型集，以及我考虑的实际构造。对。还有，你又给了我……而在实践中，剩下的都会是小得多的范畴。对，完全正确。所以第三个例子是小得多的范畴。


## §5.2 范畴化的几何 Langlands 等价

**[00:33:48–00:35:05]** p18 · §5.2 · `thm:LG` · 注

> Yeah, and again, I'm blackboxing what this IndCoh_Nilp is, but it's exactly the same sort of structure here, where this quotient has this quotient, which is quasi-coherent sheaves, and this functor is not an equivalence, but not too far from an equivalence. And I'll, like I said, I promised I would say more about that later. And then the third example, so it's due to to us, I guess, which is this. So this is the étale geometric Langlands correspondence. And this is due to me, which, okay, henceforth is AGK-RRV. So it's a series of works with Arinkin, Gaitsgory, Kazhdan, Rozenblyum, and Varshavsky. And, and,

对，再说一次，我把这个 IndCoh_Nilp 当黑箱，但这里的结构是完全一样的：这个商有这个商，就是拟凝聚层，而这个函子不是等价，但离等价不太远。而我，就像我说的，我保证过后面会多讲一点。然后是第三个例子，这算是我们自己的工作，我猜，就是这个。所以这是 étale 几何 Langlands 对应。这是我的工作，好，从此以后就叫 AGK-RRV。它是一系列与 Arinkin、Gaitsgory、Kazhdan、Rozenblyum 和 Varshavsky 合作的工作。而且，而且，


## 1.1

**[00:35:05–00:36:19]** p3 · §1.1 · 题外

> I'm going to say more about what these works do as I go along. Somehow the ideas from this project I think are something I want to talk about a lot. But let me just give the flavour. So here I work with étale sheaves. I can also work with holonomic demodules or constructible so this is sort of like not weakly constructible Betti Sheaves so the point is I work with some kind of like small objects some sort of honestly constructible objects let me just make a technical comment for people who haven't like spent a lot of time in the Betti world that weakly constructible

这些工作做了什么，我会边讲边多说一些。不知怎么的，我觉得这个项目里的想法是我很想多讲的东西。但先让我给个味道。所以在这里我用 étale 层。我也可以用 holonomic D-模，或者可构造的，所以这有点像不是弱可构造的 Betti 层。所以关键是：我用的是某种小对象，某种诚实的可构造对象。让我给那些没在 Betti 世界里待很久的人做一点技术性说明：弱可构造

**[00:36:19–00:37:21]** p3 · §1.1 · 题外

> like sheaves they include these infinite rank local systems so if you think about a local system as like as a representation of the fundamental group or as a maybe a module over the group algebra of the fundamental group it's the question of do you allow finite dimensional modules only or do you allow infinite dimensional modules for example does the group algebra itself count as a local system so that So weakly constructible allows the group algebra. Constructible means finite dimensional fibers. And always here, I really mean end. I allow end in all of my categories, but these are like the sort of generating objects. So in this case, we defined a space

……这样的层，它们包含这些无限秩的局部系统。所以如果你把局部系统想成基本群的表示，或者想成基本群群代数上的模，那问题就是：你只允许有限维模，还是也允许无限维模？比如群代数本身算不算一个局部系统？那么所以，弱可构造允许群代数。可构造意味着有限维纤维。而在这里我始终真的指 Ind。我的所有范畴里都允许 Ind，但这些是那种生成对象。所以在这个情形下，我们定义了一个空间

**[00:37:22–00:38:37]** p3 · §1.1 · 题外

> I mean, it makes sense for any group H. A space that we call locus restricted. And this is the moduli space of... So it has a simple description, actually. This is the moduli space of... Okay, there's sort of this right t-exactness, just... this is something that normal people would ignore but it's just because I really work with derived categories my brain's a little rotten but I want to say this so the moduli space of right t-exact symmetric monoidal functors from this rep H into these sheaves on X and let me just make some kind of comment here so if you take so

我是说，它对任何群 $H$ 都有意义。一个我们称作 LS-restricted 的空间。而这是……的模空间。其实它有个简单的描述。这是……的模空间。好，这里有某种右 t-正合性，只是……这是普通人会忽略的东西，但那只是因为我真的在导出范畴里工作，我的脑子有点坏掉了，不过我想把这一点说出来：所以这是从 rep $H$ 到 $X$ 上这些层的右 t-正合对称幺半函子的模空间。让我在这里做点评论，那么如果你取，那么

**[00:38:42–00:39:51]** p3 · §1.1 · 题外

> more precisely so you're just sort of filling in some of those details so when I write these sheaves on X this is going to be the subcategory of sheaves of X consisting of all objects usually I'll call it sigma with the property that each of the cohomology let's say each of the perverse or constructible cohomology sheaves of sigma is a colimit of necessarily finite rank these sheaves. These sheaves, meaning these are also known as local systems. I use the words local system and lisse sheaf more or less interchangeably. I don't really use them interchangeably, but I can't really explain how I use them differently. It's a thing about context. The words mean the same thing.

更精确地说，你只是把其中一些细节补上。所以当我写 $X$ 上这些层的时候，这指的是 $X$ 上层的子范畴，由所有这样的对象组成——通常我把它叫做 $\sigma$——满足：它的每个上同调，就说 $\sigma$ 的每个反常上同调层或可构造上同调层，都是必然有限秩的这些层的余极限。这些层，意思是，它们也被称为局部系统。我用「局部系统」和「lisse 层」这两个词多多少少可以互换。其实我并不真的互换着用它们，但我没法真正解释我用法上的区别。这是语境的问题。这两个词意思是一样的。

**[00:39:51–00:41:09]** p3 · §1.1 · 题外

> Okay, so this is the category of lisse sheaves, and then, by definition, a map from S into this category, this space of H local systems, so this S is spec A, then a map from S into this moduli space is by definition a map a symmetric monoidal functor, okay, I guess I'm going over here, F from rep H into this category of lisse sheaves on X, and then tensor this category of A modules, okay, quasi-coherent sheaves on S, and this is just the category of A modules inside of these lisse sheaves on X. I should say, right, t-exact. So what do these things look like?

好，所以这是 lisse 层的范畴。然后按定义，从 $S$ 到这个范畴的一个映射——这个 $H$ 局部系统的空间，这里 $S=\mathrm{Spec}\,A$——那么从 $S$ 到这个模空间的一个映射，按定义就是一个映射、一个对称幺半函子，好，我猜我讲到这边来了，$F$ 从 rep $H$ 到 $X$ 上这个 lisse 层范畴，然后与 $A$-模范畴张量，好，就是 $S$ 上的拟凝聚层，而这正是 $X$ 上这些 lisse 层里的 $A$-模范畴。我应该说，对，t-正合。那么这些东西长什么样？

**[00:41:09–00:41:56]** p3 · §1.1 · 题外

> I have some kind of big category here because I allow, for example, a direct sum of infinitely many copies of the constant chief. That does count as an object here, but it's not the kind of bad objects I was talking about over there. So I can't see something like in the case of X being GM or something like that. I don't allow, like, the sort of, the group algebra of Z doesn't correspond to an object here. So what's the assumption on the base field K and the coefficient field B? Okay, so what I really have in mind here is the world of Etal-Shivs. And so in the case of Etal-Shivs, the field K should be algebraically closed. Maybe I didn't write that.

我这里有一个某种意义上的大范畴，因为我允许，比如说，常层的直和取无穷多个拷贝。那确实算这里的对象，但它不是我刚才在那边说的那种坏对象。所以我没法看到像 $X$ 是 $\mathbb{G}_m$ 之类的情形。我不允许那种，$\mathbb{Z}$ 的群代数在这里不对应任何对象。那么底域 $K$ 和系数域 $B$ 的假设是什么？好，所以我心里真正想的其实是 étale 层的世界。而在 étale 层的情形，域 $K$ 应该是代数闭的。也许我没写下来。

**[00:41:56–00:42:37]** p3 · §1.1 · 题外

> before, and then the coefficient field is Qℓ-bar, L's invariable in K. Does that answer your question? Yeah. But I also allow this world of D modules where K doesn't have to be algebraically closed, or I allow this Betti world, but sort of constructible in both cases. In the L case, K is any characteristic. K is any characteristic, so I allow positive characteristic in particular.

……之前。然后系数域是 $\overline{\mathbb{Q}}_\ell$，$\ell$ 在 $K$ 中可逆。这回答了你的问题吗？对。但我也允许 D-模这个世界，那里 $K$ 不必代数闭；或者我允许 Betti 世界，但两种情形下都是某种可构造的。在 ℓ 的情形，$K$ 可以是任意特征。$K$ 是任意特征，所以特别地我允许正特征。

**[00:42:37–00:43:25]** p3 · §1.1 · 题外

> yeah so okay so i i just sort of want to say i allow i allow certain sorts of big objects so there are some kind of tautological objects in here for example if you just take like a usual least sheaf like Qℓ-bar like the constant sheaf then you're allowed to just tensor that with a that's a direct sum of infinitely many copies of of that constant sheaf and it counts as an object inside of here so like I sort of have these objects which are free in the A direction, but I don't have objects which are like free in the fundamental group direction. I only have things which are kind of, well, finite dimensional representations in the fundamental group direction. But kind of here, this is some nice symmetric monoidal category. Basically, it mixes tensoring A modules and tensoring lisse sheaves in the sense you know both of them. So it's really not like...

对，好，所以我只是想说我允许某种大对象。所以这里面有一些近乎平凡的对象，比如你取一个通常的 lisse 层，像 $\overline{\mathbb{Q}}_\ell$，像常层，那么你允许把它与——那是一个直和，无穷多个那个常层的拷贝——它算作这里面的一个对象。所以可以说我有这些在 $A$ 方向自由的对象，但我没有在基本群方向自由的对象。我只有那种，嗯，在基本群方向上是有限维表示的东西。但在这里，这是一个不错的对称幺半范畴。基本上，它混合了张量 $A$-模和张量 lisse 层，在你对两者都熟悉的意义上。所以它真的不像是……

**[00:43:26–00:44:30]** p3 · §1.1 · 题外

> I guess in the papers we always write these formulas with tensor products and I just sort of want to emphasise that this tensor product of categories is really essential for working with this stuff but just to make sense of this definition you really don't there's nothing like really that sophisticated that's going into it and what do I want to say so I guess I sort of want to just say very brief comments about the geometry. So this LS H restricted is a disjoint union of some components, infinitely many components. And here this sigma is going to be, so I'm going to write the words a little bit, like for general groups you should spell out what you mean by this, but this is,

我猜在论文里我们总是用张量积写这些公式，我只是想强调，这个范畴的张量积对于做这些东西真的是本质的；但要理解这个定义，你真的不需要——里面没有什么特别高深的东西。那我想说什么呢？我猜我只是想对几何做几句很简短的评论。所以这个 $LS_H$-restricted 是一些连通分支的不交并，无穷多个分支。而这里这个 $\sigma$ 将会是——我要把话说得稍微完整一点，因为对一般群你得说清楚你指的是什么，但这是，

**[00:44:30–00:45:43]** p3 · §1.1 · 题外

> an equivalence class under conjugacy of semi-simple H local systems so for example every irreducible local system sits in its own connected component the connected component is like this connected component is essentially a formal moduli problem that's not that's not exactly right but it's basically a formal moduli problem and the only sort of physical directions are are nilpotent but there are some sort of stacky directions as well well in principle and and so it's basically just this is sort of the

……半单 $H$ 局部系统在共轭下的一个等价类。所以比如每个不可约局部系统都待在它自己的连通分支里。那个连通分支就像——这个连通分支本质上是一个形式模问题，那不完全对，但它基本上就是一个形式模问题，而唯一的物理方向都是幂零的，不过原则上也有一些叠的方向，而且，而且，所以基本上这只是那种

**[00:45:45–00:46:14]** p3 · §1.1 · 题外

> This is basically a stacky version of the deformation space of the irreducible local system. And so it's something pretty familiar to some people. And the other components, I'm allowed to just sort of do very simple operations. Like if you give me a non-semi-simple local system, maybe it's an extension of one local system by another, then I can sort of bare scale it down to the semi-simple local system. And that's a sort of genuine physical direction inside of this.

这基本上是不可约局部系统的形变空间的叠版本。所以这是某些人相当熟悉的东西。而其他的分支，我允许做一些很简单的操作。比如你给我一个非半单的局部系统，也许它是一个局部系统被另一个扩张得到的，那么我可以就那么〔?〕把它缩放回半单局部系统。而那是这里面的一种真正的物理方向。

**[00:46:14–00:47:18]** p3 · §1.1 · 题外

> the stack, or I could move within the space of extensions. And those are some genuinely physical directions, but that's the only sort of physical directions that I have here. So this is somehow like sort of for what Maxime was saying, this is like I'm sort of making the well, let me write the oh, no, okay, I guess I can erase this. So in this case, what the conjecture says is that the category of sheaves with nilpotent singular support on bound G is going to be equivalent to, again, this IndCoh, nilpotent, LS, G∨ restricted in a way that, of course, satisfies many compatibilities. And here, this is...

……这个叠里，或者我可以在扩张的空间里移动。那些是一些真正的物理方向，但这是我这里仅有的那类物理方向。所以这多多少少像——就像 Maxime 刚才说的，这像是我在把那个——好吧，让我写——哦不，好，我猜我可以把这个擦掉。所以在这个情形下，猜想说的是：$\mathrm{Bun}_G$ 上具有幂零奇异支撑的层的范畴，将等价于——又是这个 IndCoh、幂零、$LS_{G^\vee}$ restricted——以一种当然满足许多相容性的方式。而这里，这是……


## §5.2 范畴化的几何 Langlands 等价

**[00:47:18–00:48:27]** p18 · §5.2 · `thm:LG` · 定理

> singular support as defined by Beilinson and let me say again I'll give a different notion well for a tall sheaves I'll give a different description of this category like I said later on and just sort of want the symbols on the board for now so here sort of to get to Maxine's point so here the objects are kind of much simpler I don't really have non-pathological objects in this category anymore, in the sense that there's nothing which is sort of genuinely infinite rank, there's nothing that's genuinely non-holonomic. In fact, in the world of D-modules, everything that's here is regular singular. So it's kind of a very conventional kind of sheaves. These are like the most conventional sorts of sheaves you can consider, but it comes at the expense, the confusing thing about it, and the reason maybe it happened third, is that

由 Beilinson 定义的奇异支撑——我再重复一遍，稍后我会给出一个不同的概念；嗯，对 étale 层，稍后我会给出这个范畴的另一种描述，就像我说过的；现在只是先把黑板上这些符号摆出来。那么这里，为了回应 Maxine 的问题：这里的对象要简单得多，这个范畴里我已经没有真正病态的对象了，意思是说，没有什么东西是真正无限秩的，也没有什么真正非全纯的（non-holonomic）。事实上，在 D-模的世界里，这里的一切都是正则奇异的。所以这是相当常规的一类层。这些可以说是你能考虑的最常规的层，但代价是——令人困惑的地方，也是它也许被放到第三个讲的原因——是

**[00:48:27–00:49:22]** p18 · §5.2 · `thm:LG` · 定理

> This moduli space is more pathological, and so, you know, there's always sort of this problem that if you have an étale local system, well, that there's kind of clearly no, no, like, less, like, you can, you can sort of dream of a moduli space of étale local systems, and it just, it doesn't, you run into issues if you try to, like, run it at all unless like if you wanted to be for example connected or not so far from connected and so kind of the job of this space is just like the idea of this space the thing that was psychologically difficult is just to say it's fine if all these local systems are in different components it doesn't you actually just can kind of proceed so you don't need to be able to deform one irreducible local system into another irreducible local system in order to get the theory off the ground

这个模空间更加病态。所以，你知道，总会有这么个问题：如果你有一个 étale 局部系统，那么很清楚地并没有，没有，嗯，没那——你可以，你可以说是在梦想一个 étale 局部系统的模空间，可它就是，它并不——如果你真想去跑它，就会撞上麻烦，除非你要求比如说它是连通的，或者离连通不太远。所以这个空间的作用，这个空间的想法，心理上困难的地方，就只是说：这些局部系统全都落在不同的连通分支里也没关系；它并不——你其实就可以这样往下做。所以你不需要能把一个不可约局部系统形变到另一个不可约局部系统，才能让这套理论起步。


## 1.1

**[00:49:22–00:50:22]** p3 · §1.1 · 题外

> So for instance, if G is GLM, is it possible to describe each of these connected components using some quivers, the X quivers? These connected components? I wouldn't say quivers, I would just say you take the fundamental, like the étale fundamental group of your curve, again, this is over algebraically closed fields, so it's basically a surface group, maybe some kind of pro-finite completion of it's a quotient of a pro-finite completion of a surface group and then you look at representations into GLN and then I just I take all of those and then I I impose an equivalence relation where first of all for every representation I identify it under this equivalence relation with its semi-simplification and yeah and I just I mean I and I also work up to conjugacy of course and and that's that's what the components are indexed by so yeah it's not it's

那么举例来说，如果 G 是 GLM，能不能用某些箭图，那些 X 箭图，来描述这些连通分支中的每一个？这些连通分支？我不会说是箭图；我会说，你取基本——你曲线的 étale 基本群，再说一遍，这是在代数闭域上，所以它基本上是一个曲面群，也许是它的某种投射有限完备化——它是曲面群的一个投射有限完备化的商——然后你看它到 GLN 的表示，然后我就把所有这些拿过来，再施加一个等价关系：首先，对每个表示，我在这个等价关系下把它和它的半单化等同起来；对，然后我就——我是说，我当然还要模掉共轭；而这些就是那些分支编号所依据的东西。所以对，它不是——它是

**[00:50:22–00:51:17]** p3 · §1.1 · 题外

> it's not like there's no like combinatorics or something so when you once you fix each simple factor then you're looking at all the possible extensions within these yeah exactly yep and yeah and so kind of like the i would say that like the general idea here is that like if you have sort of sigma one and sigma two which are like irreducible then then it's just it's not really you might kind of want to draw a path from sigma 1 to sigma 2 and this is like a bad idea don't try and do this but the sorts of things that you might do are that like you might have various extensions like this and so this is sort of some x1 of like this which is some kind of h1 of sorry x1 of sigma 2 into sigma 1 which is h1 of

并不是说这里没有组合之类的东西。所以一旦你固定了每个单因子，你就是在看这些里面所有可能的扩张——对，正是这样，对。所以，嗯，我会说这里的一般想法是：如果你有 $\sigma_1$ 和 $\sigma_2$，它们是不可约的，那么它就并不——你可能会想从 $\sigma_1$ 到 $\sigma_2$ 画一条路径，这是个坏主意，别试着这么做；但你可能会做的事情是，你可能有这样各种扩张，所以这是某种 $Ext^1$，像这样的，也就是某种 $H^1$——抱歉，是 $\sigma_2$ 到 $\sigma_1$ 的 $Ext^1$，也就是 $H^1$

**[00:51:17–00:51:48]** p3 · §1.1 · 题外

> sigma two dual, tensor sigma one, and maybe this is like some kind of étale cohomology, and so this is like a perfectly good vector space over Qℓ-bar, and so that really does have some kind of physical directions, and that's the sort of, those are the only sorts of physical directions that we see in a sort of precise sense. So that's all that's going on. So it's something which is like, it seems like it should be really complicated, and it's not, it's just, yeah.

$\sigma_2^\vee \otimes \sigma_1$，也许这是某种 étale 上同调，所以这是 $\overline{\mathbb{Q}}_\ell$ 上一个完全正常的向量空间，所以它确实有某种“物理方向”；而这就是那种——在某种精确的意义上，这些就是我们能看到的唯一的“物理方向”。所以情况就这么多。所以这个东西看起来像是应该非常复杂，其实并不复杂，它只是，对。

**[00:51:49–00:53:39]** p3 · §1.1 · 题外

> Yeah, and maybe I should say that all of these components are sort of end-affine, they're formal schemes, mod, mod A group. So, I'm going to say this better. Each component is a formal scheme, modulo H. So, that's the sort of course geometry of this space. So, formal scheme, basically it looks like the formal completion inside of like the true moduli space of local systems is kind of what you should think but there's no true moduli space in the étale world that's a precise statement in the de Rham world so other questions okay so those are sort of the those are the statements and now I sort of want to I guess start digging in on them a little bit more well I okay so I want to fill in some of the gaps of what I said so so one question is

对。也许我应该说，所有这些分支都是归纳仿射（ind-affine）的，它们是形式概形，模——模 A 群。嗯，我把这个说得更好一点。每个分支是一个形式概形，模 H。所以这就是这个空间的那种粗几何。所以是形式概形；基本上你应该把它想成真正的局部系统模空间内部的形式完备化，但在 étale 世界里没有真正的模空间——那个精确的陈述是在 de Rham 世界里。好，其他问题。好，那么这些就是那些——这些就是那些陈述；现在我想我开始稍微深入一点讲它们。嗯，好，所以我想把我刚才说的某些空缺填上，那么，一个问题是


## §5.2 范畴化的几何 Langlands 等价

**[00:53:40–00:54:39]** p18 · §5.2 · `rem:cohnilp` · 定义

> What is this IndCoh_Nilp? And let me just, I want to give a working description of it. Okay, so here, I want to keep this discussion pretty brief, and so I'll try to say everything as efficiently as possible, and it's going to make the notation seem weird, but it's a definition. So, okay, so, how should I say it? So classically, if you take, Like, say like A is a Noetherian ring, for example. If I take the Abelian category of A modules, then this is Ind of Co of, let me just say A, so this is finitely generated A modules.

这个 $IndCoh_{Nilp}$ 是什么？我只想，我想给它一个可用的描述。好，那么这里，我想把这段讨论保持得相当简短，所以我会尽量高效地把一切说完，这会让记号看起来有点怪，但这就是一个定义。那么，好，该怎么说呢？经典地，如果你取——比如说 A 是一个 Noetherian 环。如果我取 A-模的阿贝尔范畴，那么这是 $Ind(Coh(A))$，我就只说 A 吧，所以这是有限生成 A-模。

**[00:54:40–00:55:43]** p18 · §5.2 · `rem:cohnilp` · 定义

> So this Ind means the Ind category. So there's some general construction that kind of takes a small category and produces a big category. And sort of, you think of objects here as kind of formal co-limits of objects in the small category. And I'm saying every A module, just like, so this, sorry, this heart means the abelian category of A modules. So the abelian, every like, Like, just when you take commutative algebra, every module over a Noetherian ring is a union of, well, over any ring is the union of the finite dimensional, the finitely generated sub-modules inside of it. But here, this is sort of a nice abelian category. And then, derivately, there's a sort of slightly different statement, which is that the derived category of A modules

这个 $Ind$ 指的是 Ind 范畴。所以有某种一般构造，它把一个小的范畴变成一个大范畴。大致上，你把这里的对象想成小范畴中对象的形式余极限。然后我是说，每个 A-模，就像——所以这个，抱歉，这个心指的是 A-模的阿贝尔范畴。所以阿贝尔——每个，就像，你在交换代数里看到的，Noetherian 环上的每个模都是它内部有限维的、有限生成的子模的并——嗯，任何环上都是如此。但在这里，这是一个比较好的阿贝尔范畴。然后在导出意义下，有一个略有不同的陈述，就是 A-模的导出范畴

**[00:55:43–00:57:07]** p18 · §5.2 · `rem:cohnilp` · 定义

> is end of perfect A modules. So these are perfect complexes of A modules. So basically you take the ring A itself, you just do all the finitary operations you know inside of the derived category, and then you get this class of perfect modules. And this category of A modules is the end completion of that category. So this is sort of, it's like a very parallel statement. These coherent modules are kind of, it's again the same thing where you take like finitely generated you take A as a module and you start doing things like taking direct sums or maybe taking co-kernels and that gives you the class of finitely generated A modules so these are sort of very parallel statements but there's a different thing you can consider there's somehow this confusing point which is that this isn't really the derived analogue of this statement

是 $Ind(Perf(A))$，也就是完美 A-模。所以这些是 A-模的完美复形。基本上你取环 A 本身，在导出范畴里做你熟悉的那些有限运算，就得到完美模这个类。而 A-模这个范畴是那个范畴的归纳完备化。所以这是——这是一个非常平行的陈述。这些凝聚模大致上——又是同一回事：你取有限生成的，你取 A 作为一个模，然后开始做取直和、或者取余核之类的事，就得到有限生成 A-模这个类。所以这些是非常平行的陈述；但还有另一个东西你可以考虑，这里不知怎么有个令人困惑的点，就是这其实并不是这个陈述的导出类比

**[00:57:07–00:58:24]** p18 · §5.2 · `rem:cohnilp` · 定义

> so you can also consider co of A and so this is going to be the set of complexes let's say bounded complexes with finitely generated cohomologies and you can also consider Ind of co of A and usually we just abbreviate this to Ind co of A and if you stare at this category or usually A is commutative and we say spec A instead and so this is kind of what should be on the derived side of this statement I hope that's kind of clear and there's kind of a subtle difference between these two things so this this co of A always contains perf of A and so well

所以你还可以考虑 $Coh(A)$，那么这将是复形的集合——比如说，具有有限生成上同调的有界复形；你还可以考虑 $Ind(Coh(A))$，通常我们就把它简写成 $IndCoh(A)$；如果你盯着这个范畴看——或者通常 A 是交换的，我们就说 $Spec\,A$ 代替它。所以这大致上就是这个陈述在导出那一侧该有的东西。我希望这还算清楚。而这两者之间有一个微妙的差别。所以这个 $Coh(A)$ 总是包含 $Perf(A)$，那么

**[00:58:26–00:59:43]** p18 · §5.2 · `rem:cohnilp` · 定义

> if you work with DG rings you have to be slightly it's not exactly true necessarily but let me for the discussion we're having I don't need to do that so this perf of A is contained inside of co of A and so this implies that sort of A mod is always going to be contained inside of this end of co of A and then also co of A is contained inside of A mod. So that implies that I get a functor. Yeah, I should say this is contained inside of here, and Serre says that this is an equivalence if and only if A is regular. In other words, spec A is sort of smooth. I guess now I'm maybe assuming A is commutative. And so

如果你用 DG 环，你得稍微——这不一定完全成立，但就我们现在的讨论而言，我不需要那么做。所以这个 $Perf(A)$ 包含在 $Coh(A)$ 里面，于是这就推出 $A\text{-}Mod$ 总是包含在 $Ind(Coh(A))$ 里面；然后 $Coh(A)$ 也包含在 $A\text{-}Mod$ 里面。所以这就推出我得到一个函子。对，我应该说这个包含在这里面，而 Serre 说，这是一个等价当且仅当 A 是正则的。换句话说，$Spec\,A$ 大致是光滑的。我想我现在也许假设了 A 是交换的。于是

**[00:59:44–01:00:32]** p18 · §5.2 · `rem:cohnilp` · 定义

> Okay, so now I have this end of co of A, well I guess I'm going to write this, and I obtain an induced function from here to here that I might think was an equivalence based on what's happening over there, especially because this is contained inside of this, and so what's really the difference? And so the fact, which is sort of just proved by almost staring at this equivalence of a billion categories, is that what's happening here is the following. So I'll call this functor C and this functor C. So what's happening is that this end of co of A,

好，那么现在我有这个 $Ind(Coh(A))$——嗯，我想我就这么写——我从这里到这里得到一个诱导的函子，我可能会以为它是等价，因为那边发生的情况，尤其是因为这个包含在这个里面。那么真正的差别是什么？而事实上——这几乎只要盯着这一大堆范畴的等价就能证明——这里发生的是下面这样。我把这个函子叫做 C，这个函子也叫 C。那么发生的情况是，这个 $Ind(Coh(A))$，

**[01:00:32–01:01:44]** p18 · §5.2 · `rem:cohnilp` · 定义

> mapping via C, and it goes down to this category of A modules. It has this fully faithful left adjoint, which then forces the right adjoint to be a quotient functor. And there exists a unique t-structure, so C is t-exact, and an equivalence on plus categories. kind of the claim is that that explains all of the features that we were seeing so these two have the same underlying abelian category in fact they have the same underlying bounded below derived category this one is a little bit bigger than this one but it's bigger in a way that's sort of only happening at the level of unbounded derived categories and so that's like the sort of brief summary of mind bending

通过 C 映射，落到 A-模这个范畴里。它有一个完全忠实的左伴随，这又迫使右伴随是一个商函子。并且存在唯一的 t-结构，使得 C 是 t-正合的，且在 $D^+$ 范畴上是等价。大致上，断言是：这就解释了我们看到的所有这些特征。所以这两个有相同的底层阿贝尔范畴；事实上它们有相同的底层下有界导出范畴；这个比这个稍微大一点，但它大的方式只发生在无界导出范畴的层面。所以这就是对令人脑洞大开的

**[01:01:44–01:02:41]** p18 · §5.2 · `rem:cohnilp` · 定义

> commutative algebra. But I just sort of want to say that the passing from one of these to another, it's sort of like, it's a serious point. They're different categories. And also, it's not, like, there's sort of this choice about working with big categories and with small categories. And so there's sort of this world where, like, if I think about about, like, A-Mod and IndCoh, then I'm thinking about perf versus co, but so I mean so this is something that feels more concrete to many people but also this co is contained back inside of a mod so I sort of could have reconstructed the entire story from this category of a modules just maybe thinking about the t-structure a little bit and so there's sort of this circle where like I guess I'm trying to say that that

交换代数的一个简短总结。但我只是想说明，从其中一个过渡到另一个——这是一个严肃的点。它们是不同的范畴。而且，并不是说——这里存在一个选择：用大范畴还是用小范畴。所以有这么一个世界，比如说，如果我想到 $A\text{-}Mod$ 和 $IndCoh$，那我就是在想 $Perf$ 对 $Coh$；但，我是说，这个对很多人来说感觉更具体，可是这个 $Coh$ 又包含回 $A\text{-}Mod$ 里面。所以我其实可以从 A-模这个范畴重建整个故事，也许只要稍微想一想 t-结构。所以有这么一个循环，就像——我想说的是，那个

**[01:02:41–01:03:47]** p18 · §5.2 · `rem:cohnilp` · 定义

> like IndCoh is bigger than A-Mod and Co is bigger than Perf but actually also A-Mod is bigger than Co and that's then sufficient to sort of reconstruct this IndCoh and so there's these sorts of homological algebra games that we'll also get into at some point. Questions about that in a moment? And I guess I want to say for people who think about like like um you know like automorphic forms and things for me this is this this kind of like particular like sort of functional analysis um like the these this brand of subtlety in homological algebra it's like it's something which is uh unique to the categorical world it doesn't really have an analog and just pure function theory and it's something which i think is very like powerful in the geometric theory i hope to explain

就像 $IndCoh$ 比 $A\text{-}Mod$ 大，$Coh$ 比 $Perf$ 大，但实际上 $A\text{-}Mod$ 又比 $Coh$ 大，而这就足以重建这个 $IndCoh$。所以这类同调代数游戏我们以后某个时候也会玩。关于这个，稍后有问题吗？然后我想说，对于思考自守形式之类东西的人——对我来说这是一种特别的、有点像泛函分析的——嗯，同调代数里这一种微妙之处，它是范畴世界独有的东西，它在纯函数论里其实没有类比；而我认为它在几何理论里非常有力，我希望等下能解释。

**[01:03:51–01:05:00]** p18 · §5.2 · `rem:cohnilp` · 构造

> It's one of the real advantages of, so to say, geometrization. Okay, so now, so this IndCoh_Nilp, well, I guess I should say IndCoh on some kind of space of local systems, so this kind of can have any superscript you want here. So this is going to be contained inside of this IndCoh on Lokesys-G-Check. now cheating slightly but it just all of the words made sense in the non-affine situation as well and it's something which is sort of wedged between quasi-coherent sheaves and incoherent sheaves and so let me just say what the description is so I'm going to define so for every parabolic with a Levi quotient and check

这是所谓几何化的真正好处之一。好，那么现在，这个 IndCoh_Nilp，唔，我想我该说成某种局部系统空间上的 IndCoh，所以这里你大可以给它加任何你想要的上标。所以它会包含在 LS_{G∨} 上的这个 IndCoh 里面。现在我稍微偷了点懒，不过这些话在非仿射的情形下也都说得通，而且它是那种夹在拟凝聚层和归纳凝聚层之间的东西。那么我就直接说这个描述是什么吧。我要这样定义：对每个带 Levi 商的抛物子群，以及 P∨……

**[01:05:04–01:05:34]** p18 · §5.2 · `rem:cohnilp` · 构造

> So what I do is form the following sort of basic diagram. So I take this locus P check, and it maps to locus G check, and it maps to locus M check, and this I'll call P, and this I'll call Q. And so what is this diagram expressing? This is saying, like, you might consider sort of reducible local systems, say for GLN. So those are sort of representations that go into some parabolic.

那么我做的就是构造下面这个基本图表。我取这个 LS_{P∨}，它映到 LS_{G∨}，又映到 LS_{M∨}；这个我记作 P，这个记作 Q。那么这个图表在表达什么？它说的是，你可能会考虑可约的局部系统，比如说对 GL_N 而言。那些就是落进某个抛物子群里的表示。

**[01:05:34–01:06:03]** p18 · §5.2 · `rem:cohnilp` · 构造

> So, yeah, it's sort of some block matrices with some stuff up in the upper right. And that's what a local system for the parabolic is. And then I can take the induced, you know, maybe semi-simple M∨ local system, or I can take the induced G∨ local system. And so that's like the kind of construction we were talking about before, about sort of thinking about reducible local systems. So reducible local systems are just ones that lift to locus for some parabolic.

所以，对，它就是某种分块矩阵，右上角还带着点东西。这就是抛物子群的局部系统的样子。然后我可以取诱导的，你知道，也许是半单的 M∨ 局部系统，也可以取诱导的 G∨ 局部系统。所以这就像我们之前谈过的构造，关于怎么看待可约的局部系统。可约局部系统就是那些能提升到某个抛物子群对应的 LS 上的局部系统。

**[01:06:04–01:07:08]** p18 · §5.2 · `rem:cohnilp` · 构造

> And so then we, and maybe I should say, this map is proper. So all of the fibers you can see will be contained inside of the corresponding flag variety, or at least twisted forms of the flag variety G∨, mod P∨. And this map, let me say, has finite tor amplitude. are careful about those things. So then what we do is we define the functor of spectral Eisenstein series. Well, I could write other descriptions, but well, okay, there are various choices here that don't really make a difference, but let's say for now as

那么接着我们——也许我该说一句，这个映射是紧合的。所以你能看到的所有纤维都会落在相应的旗簇里面，或者至少是旗簇 G∨/P∨ 的扭形式里面。这个映射，我得说，具有有限的 Tor 振幅。这些东西要小心对待。那么接下来我们做的就是定义谱 Eisenstein 级数这个函子。其实我也可以写别的描述，不过，好，这里有好几种选择，区别不大，但现在我们先把它写成……

**[01:07:08–01:08:24]** p18 · §5.2 · `rem:cohnilp` · 构造

> the functor Q upper star, P lower star, from a quasi-coh of locus M check to a quasi-coh of locus G check. And so now if you have a perfect complex on this locus M check, and I apply this, this operation, so Q star of F is an element of this perf of LS P∨. And that's by this finite tor amplitude. So sometimes you do pullbacks and you get things which are unbounded from below, but not in this case. And then I can form this p lower star of q upper star of f. And just what algebraic geometry tells you is that this is a coherent sheaf on LS G∨, but

函子 Q^* P_*，从 LS_{M∨} 上的拟凝聚层到 LS_{G∨} 上的拟凝聚层。那么现在，如果你在 LS_{M∨} 上有一个完美复形，我对它施加这个操作，那么 Q^* F 是 LS_{P∨} 的 perf 里的一个元素。这靠的就是有限 Tor 振幅。所以有时候你做拉回，会得到从下方无界的东西，但这里不是这样。然后我可以构造 p_* q^* F。代数几何告诉你的是，这是 LS_{G∨} 上的一个凝聚层，但是

**[01:08:24–01:09:07]** p18 · §5.2 · `rem:cohnilp` · 构造

> It's not necessarily here in general. And so then I'm going to take Coh_Nilp of this locus G∨ to equal the subcategory generated by the sort of spectral Eisenstein series of perf of locus M∨ for every, well, P∨.

一般来说它不一定在这里面。那么接下来我把这个 LS_{G∨} 的 Coh_Nilp 定义为这样的子范畴，它由 LS_{M∨} 的 perf 的谱 Eisenstein 级数生成，对每个，唔，P∨ 都是如此。

**[01:09:13–01:09:40]** p18 · §5.2 · `rem:cohnilp` · 构造

> Can I just say... Even though this pushforward is just coherent shape, coherent complex, this Q-resulting, I think, step-to-step, from the lines into the cat, quasi-coherent categories? Yeah, so this Coh_Nilp, I'm saying, so this is the subcategory, let's say, of Co on Lokesis G∨, which is generated by these objects.

我能不能说一句……尽管这个推前只是凝聚层、凝聚复形，这个 Q 得到的结果，我想，是一步步从〔?〕进到拟凝聚范畴的？对，那么这个 Coh_Nilp，我是说，这就是 LS_{G∨} 上 Coh 的子范畴，由这些对象生成。

**[01:09:45–01:10:50]** p18 · §5.2 · `rem:cohnilp` · 构造

> It lands into QCoh, but I'm saying the following. So if you have a pushforward along a proper map, it sends coherent sheaves to coherent complexes, right? So it sends coherent complexes to coherent complexes. And so what happens here is I take this F, I pull it back to here, I get a perfect complex, so basically O, and then I do this pushforward down here, and yeah, a priori I get a quasi-coherent sheaf, but just what algebra, like again, it's because this P is proper. So it sends, so like, this is contained inside of coherent sheafs on LS P-chuck. Does it answer your question?

它落到 QCoh 里，但我要说的是下面这点。如果你沿紧合映射推前，它把凝聚层送到凝聚复形，对吧？所以它把凝聚复形送到凝聚复形。那么这里发生的是：我取这个 F，把它拉回到这儿，得到一个完美复形，基本上就是 O，然后我在这里做这个推前，对，先验地我得到的是一个拟凝聚层，但就像代数几何说的那样，还是因为这个 P 是紧合的。所以它把……所以这个东西包含在 LS_{P∨} 上的凝聚层里面。这回答了你的问题吗？

**[01:10:51–01:11:46]** p18 · §5.2 · `rem:cohnilp` · 构造

> No, no, no, it's good. I appreciate it. It's confusing stuff. So let me just say, when G∨ is equal to P∨, this is just saying that, by design, perf of locus of G∨ is contained inside of this Coh_Nilp locus of G∨, which now is some subcategory here. And so, yeah, so again, the statement is, There's this IndCoh_Nilp, which is a mouthful, but what it really means is I take perfect complexes on Lokesis-G-Check, and I also take perfect complexes on every Levi, and then I parabolically induce those perfect complexes, and the sad fact of life is that I get things which are not necessarily...

不，不，不，这很好。谢谢你。这东西确实让人糊涂。那么我就说一下，当 G∨ 等于 P∨ 时，这只是说，按设计，LS_{G∨} 的 perf 包含在这个 Coh_Nilp(LS_{G∨}) 里面，而它现在是这里的一个子范畴。那么，对，再说一遍，陈述是：有这个 IndCoh_Nilp，名字很长，但它真正的意思是，我取 LS_{G∨} 上的完美复形，也取每个 Levi 上的完美复形，然后把这些完美复形抛物诱导，而生活的悲惨事实是，我得到的东西不一定……

**[01:11:46–01:12:11]** p18 · §5.2 · `rem:cohnilp` · 构造

> They weren't exactly perfect complexes. They were something marginally worse in the way that coherent sheaves are marginally worse than perfect complexes. And I don't get all coherent sheaves in that way. That's why I need the mouthful. I just get those that have what's called nilpotent singular support. And why is this called nilpotent singular support? There's a long paper by Arinkin and Gaitsgory about it that I would point you to, but I don't want to get into that.

它们并不正好是完美复形。它们是稍微差一点的东西，就像凝聚层比完美复形稍微差一点那样。而且这样我得不到所有的凝聚层。这就是为什么我需要那个长名字。我只得到那些具有所谓幂零奇异支撑的东西。为什么这叫幂零奇异支撑？Arinkin 和 Gaitsgory 有一篇很长的论文讲这个，我本来可以指给你看，但我不想深入进去。

**[01:12:11–01:12:51]** p18 · §5.2 · 题外

> So, basically, there's a more geometric description of this construction that's not particular to local systems, and I don't need it. Yeah. Okay. Other questions? So, okay, now I've stated most of the versions of geometric lens.

所以基本上，这个构造有一个更几何的描述，它并不只对局部系统成立，不过我不需要它。对。好。还有别的问题吗？那么，好，现在我已经陈述了几何 Langlands 的大多数版本。

**[01:12:56–01:14:13]** p18 · §5.2 · `thm:LG` · 注

> Let me just make a sort of remark on the status. So, de Rham, Betti are both known. This étale version for when the ground field has characteristic zero and is sort of almost known for characteristic of K equals P or maybe you could say it's 50% known or it depends how you want to say it but what we can prove is that if you replace this locus G∨ restricted by a disjoint union of some of its components so there's this more technical statement in this last case and I just sort of don't want anybody to have come away from this discussion thinking that

我就对现状作一点评论。de Rham 和 Betti 两种都是已知的。这个 étale 版本，在基域特征为零的时候〔?〕，而在特征等于 p 的时候算是差不多已知，或者你也可以说它已知了 50%，这取决于你想怎么说；但我们能证明的是，如果你把这个 LS_{G∨} 换成一个无交并——它的一些分支的无交并，所以最后这种情形里有一个更技术性的陈述。我就是不希望有谁听完这段讨论之后以为


## §4.3 几何 Langlands 对应（本讲中以回顾形式出现）

**[01:14:13–01:15:16]** p15 · §4.3 · `thm:gl-general` · 注

> thinking otherwise. Does it include what? For GLN, it's okay for everyone. What I said was that these components are indexed by semi-simple local systems. In particular, there's some Levi around. That semi-simple local system, you can think of it as an irreducible local system into the Levi. And then it's a yes or no question. Basically, does there exist a Hecke eigensheaf for that irreducible local system? And the ones where it's yes, those are the components you see. So in particular, the trivial local system or anything where the semi-simplification is, where it's reduced to the Borel, you're okay. Or if the corresponding Levi is GLN, you're also okay. You're a product of GLNs, type A.

以为不是这样。它包含什么〔?〕？对 GL_N 来说，对所有人都没问题。我说的是，这些分支由半单局部系统来标号。特别地，附近有某个 Levi。那个半单局部系统，你可以把它看成进入该 Levi 的一个不可约局部系统。然后这就是个是或否的问题。基本上就是：对这个不可约局部系统，存在 Hecke 特征层吗？答案是「是」的那些，就是你看到的分支。所以特别地，平凡局部系统，或者任何半单化之后、归约到 Borel 的东西，都没问题。或者如果相应的 Levi 是 GL_N，你也没问题。你是若干 GL_N 的乘积，A 型。

**[01:15:16–01:16:21]** p15 · §4.3 · `thm:gl-general` · 注

> Some of its components. No, no. So we have full control over like the sort of automorphic Tamagawa direction. So, yeah. So what it means is like this she's nilp. and Bun_G is equivalent to this IndCoh_Nilp, this loxus-restricted G∨ prime is sort of the name. And conjecturally, this is the whole LS. Conjecturally, this is the whole LS. Yep, exactly. Yeah. But that's not known at the moment. And what's not known, the specific thing we don't know is if you give me an irreducible G∨ local system, I don't know that there exists a Hecke eigensheaf in general. I'm characteristic of you.

它的某些分支。不，不。所以我们对所谓的自守到 Galois〔?〕这个方向有完全的控制。所以，对。它的意思是，这个 Shv_Nilp……而 Bun_G 等价于这个 IndCoh_Nilp，这个「限制在 LS_{G∨} 上的版本」差不多就是它的名字。猜想上，这就是整个 LS。猜想上，这就是整个 LS。对，正是。对。但这目前还不知道。而不知道的、具体不清楚的事情是：如果你给我一个不可约的 G∨ 局部系统，一般来说我不知道是否存在 Hecke 特征层。〔?〕

**[01:16:27–01:17:03]** p15 · §4.3 · `thm:gl-general` · 注

> There are like many explicit constructions of what it should be, and it's hard to show for any of those explicit constructions that what you get is non-zero. At least, I don't know how to do it. Okay, so that's the sort of big picture version of what these various versions of geometric Langlands say. For the most part. I haven't told you what Sheev's Nilp is. I just sort of wrote it on the board, and I will tell you what it means, but I'll tell you later.

关于它应该是什么，有很多显式的构造，而对其中任何一个显式构造，都很难证明你得到的东西非零。至少我不知道怎么做。好，那么这些就是几何 Langlands 各个版本所说的东西的大图景。大体上如此。我还没告诉你们 Shv_Nilp 是什么。我只是把它写在了黑板上，我会告诉你们它是什么意思，但以后再说。


## §5.2 范畴化的几何 Langlands 等价

**[01:17:03–01:18:14]** p18 · §5.2 · 题外

> Okay, so then what I want to do is start kind of getting more into the actual structures of these automorphic sheaves. I guess I want to comment one thing, which is that maybe a piece of conventional wisdom in the subject is that kind of understanding the space of local systems is usually sort of easy. I mean, like, take that with a grain of salt, there are various things you can, like, that's not always 100% true, but mostly it's kind of true, and that conventionally what we think is that this category of sheaves on Bun_G is the most difficult part and so what I again what I explained is sort of how do we start probing it okay questions before I go on yeah and well maybe I should have also said the words that one reason I really care about this version for characteristic p of course is that this is where we can really talk about relationships to honest automorphic forms and the sort of actual Langlands program

好，那么接下来我想做的，是开始更多地进入这些自守层实际的结构。我想先评论一点：这个领域里也许有一条约定俗成的智慧，就是理解局部系统的空间通常算是容易的。我的意思是，这话你得打个折扣听，有各种东西你可以——这不总是百分之百对，但大体上算是对的；而按惯例我们认为，Bun_G 上的这个层范畴才是最困难的部分。所以我——我刚才解释的，就是我们要怎么开始探查它。好，我往下讲之前有问题吗？对——嗯，也许我还该把这句话说出来：我之所以真的在意特征 p 的这个版本，一个原因当然是，正是在这里我们才能真正谈得上与真正的自守形式、以及那套实际的 Langlands 纲领之间的关系。

**[01:18:14–01:18:51]** p18 · §5.2 · 题外

> Actually, your K is algebraically closed. My K is algebraically closed in the étale setting. But you cannot get Frobenius in characteristic P. Right. You can get statements for... Yeah, we can get statements with the Frobenius also. Yep, and so that's one of the things that will happen over the course of the six lectures, for sure. It's that process of decategorification, so to say, which involves adding the Frobenius on the spectral side. Other statements? Other questions?

其实，你的 K 是代数闭的。我的 K 在 étale 设定下是代数闭的。但在特征 p 里你拿不到 Frobenius。对吧。你可以得到关于……的陈述——对，我们也可以得到带 Frobenius 的陈述。对，所以这肯定是这六讲过程中会出现的事情之一。就是那个去范畴化的过程，可以这么说，它涉及在谱侧加上 Frobenius。别的陈述？别的问题？


## 4.1

**[01:18:52–01:20:20]** p12 · §4.1 · `def:hecke-functor` · 引子

> also statements are great okay so now I want to start talking about the Hecke symmetries okay so so okay so I guess well many people will have seen this before so the the there may be two things to know offhand so what is this about so the most basic a version of these Hecke symmetries states that whenever you have a point in the curve, which for number theorists is the analogue of a prime number, and you have a representation of this Langlands dual group, then there's a corresponding Hecke functor from Shv(Bun_G) to Shv(Bun_G), and this involves

陈述也很好。好，那么现在我想开始讲 Hecke 对称性。好，那么——好，我想，很多人以前见过这个，所以可能有两件事是要随手知道的。那么这是关于什么的呢？这些 Hecke 对称性最最基本的一个版本说的是：只要你在曲线上有一个点——对数论学家来说，它相当于一个素数——并且你有这个 Langlands 对偶群的一个表示，那么就有一个相应的 Hecke 函子，从 Shv(Bun_G) 到 Shv(Bun_G)，而这涉及

**[01:20:20–01:21:15]** p12 · §4.1 · `def:hecke-functor` · 引子

> modifying G bundles at a point. So in the case of, not just at a point, but at x. So this is supposed to be the kind of basic geometric picture you're supposed to have in mind. And so let me just comment that very, very, very classically, when you think about line bundles on curves, you always want to write them as O of a divisor and then kind of maybe prove the independence of that choice for some given problem and writing it as O of a divisor you can sort of think of that as doing some like iterated simple modifications of O at different points and so this idea of sort of Hecke symmetries in general it's just it's in some sense

在一个点处修改 G-丛。所以在这个情形里——不只是在一个点，而是在 x 处。所以这应该是你该在脑子里有的那种基本几何图像。那么我就评论一句：非常、非常、非常经典地，当你考虑曲线上的线丛时，你总想把它们写成 O(一个除子)，然后也许对某个给定问题去证明这个选择无关；而把它写成 O(除子)，你可以差不多把这理解为在 O 上不同的点处做一些类似迭代的简单修改。所以一般来说，这个 Hecke 对称性的想法，它其实只是——在某种意义上

**[01:21:15–01:22:27]** p12 · §4.1 · `def:hecke-functor` · 例

> it's just a more sophisticated version of that most elementary thing that you do when studying line bundles in the theory of Riemann surfaces and so let me first give an example so when G is GLN and V is equal to the standard representation so then what you do is you form the following moduli space so there's bun GLN or spongial N. And what you do is you take the set of embeddings, the set of pairs of bundles of rank N, I take E embedded into E prime, and then I ask that that also be embedded inside of, well, let me just even say this, E prime mod E is a length one torsion sheaf supported at X.

它只是你在 Riemann 曲面理论研究线丛时做的那件最基本的事情的一个更精致的版本。那么我先给一个例子。当 G 是 GL_N、V 等于标准表示时，那么你要做的是构造下面这个模空间。有 Bun_{GL_N}，或者说 〔?〕 N。你要做的是取嵌入的集合、取秩为 N 的丛的对：我取 E 嵌入到 E' 里，然后我要求它也被嵌入到——嗯，我干脆就把这个说出来：E'/E 是一个长度为一的挠层，支撑在 X 上。

**[01:22:30–01:23:18]** p12 · §4.1 · `def:hecke-functor` · 例

> so in other words it's isomorphic to the skyscraper sheaf at x and so here so let me just just to give a little bit of a feeling so people who haven't thought about these things before so like that's going to force that e prime is contained inside of e of x and the data of of e prime is then equivalent to the data of a line inside of the projective space for E of X mod E, where this line is going to be E prime mod E. So this quotient is...

换句话说，它同构于 x 处的摩天楼层。那么这里——我就说一下，给一点感觉，给那些以前没想过这些事情的人：那会迫使 E' 包含在 E(X) 里面，而 E' 的数据于是就等价于 E(X)/E 的射影空间里的一条线的数据，这条线将是 E'/E。所以这个商是……

**[01:23:18–01:23:49]** p12 · §4.1 · `def:hecke-functor` · 例

> So the fibers of this map look like projective spaces, and the fibers of this map also look like projective spaces. And projective spaces of dimension n-1. So in the case of GL1, both these maps are isomorphisms, but in the case of higher GLn, then there's sort of this space of possible lines that you can choose. So EX is a portion by OX? EX is a portion of E by OX?

所以这个映射的纤维看起来像射影空间，这个映射的纤维也看起来像射影空间。而且是 n-1 维的射影空间。所以在 GL_1 的情形，这两个映射都是同构；但在更高的 GL_n 情形，就有这么个你可以选的可能直线的空间。所以 E_X 是被 O_X〔?〕的？E_X 是 E 被 O_X〔?〕的？

**[01:23:49–01:24:21]** p12 · §4.1 · `def:hecke-functor` · 例

> Wait, say it again? E-x, E-bomber. Yeah, E-x is, yeah, E, sorry. E of x is E tensor with O of x. Yeah. And so the point is like, okay, think of like O plus O, then this is O of x plus O of x, and when you do the quotient, you get a two-dimensional space. That's all I'm, this one-dimensional space of possible modifications. This P1 of possible modifications. Other questions?

等等，你再说一遍？E-x，E-〔?〕。对，E-x 就是——对，E，抱歉。E(X) 是 E 张量 O(X)。对。所以要点是，好，想想 O 加 O，那么这就是 O(X) 加 O(X)，而你做商的时候，得到一个二维空间。这就是我想说的全部——这个一维的可能修改空间。这个可能修改的 P^1。别的问题？

**[01:24:24–01:25:36]** p12 · §4.1 · `def:hecke-functor` · 例

> So then the corresponding Hecke functor is just given by doing, oh, so, okay, there are these two projections corresponding to E and E prime, and wait, I did this wrong, left and right, so this is somehow the notation, and the corresponding Hecke functor is that I do the pullback along the left projection, and I write upper shriek, but it doesn't make a difference because of, um, uh, uh, it's basically a vibration, so, um, so I just, um, so this is the standard representation, so my point X, I have a sheaf F, so here F is some kind of sheaf unbungee, um, and I just, I, I have the habit of liking upper shriek and lower star functors, and so I'm going to write it in those terms, but

那么相应的 Hecke 函子就是这样做：哦，好，那么，好，这里有对应于 E 和 E' 的两个投影，而且——等等，我这个左右弄错了，所以这算是记号吧——相应的 Hecke 函子就是：我沿左投影做拉回，然后我写上上叹号，但这没有区别，因为——嗯——它基本上是个纤维化。所以，嗯，我就，嗯，那么这是标准表示，所以我的点 X，我有一个层 F，这里 F 是 Bun_G 上的某个层，嗯，而我就——我有个习惯，喜欢上叹号和下星号函子，所以我打算用那套记号来写，但是

**[01:25:36–01:26:32]** p12 · §4.1 · `def:hecke-functor` · 例

> and there's a shift that goes here that I'm going to ignore but just what this is saying is you just kind of well if you imagine this automorphic sheaf so this is something it's sort of like an automorphic function so an automorphic function would assign numbers to vector bundles what I do instead is I assign vector spaces to vector bundles and now what I would want to say in automorphic form language is I just create a new automorphic function by sending sort of E prime to the sum of my automorphic function over all possible modifications like this that's what the Hecke functor is doing but instead I say I consider instead of saying sum I do cohomology so that's what this lower star is doing so I consider kind of the fiber of my

而且这里有一个移位，我打算忽略它。但这只是说，你差不多——嗯，如果你想象这个自守层，它是某种类似自守函数的东西。自守函数会把数分配给向量丛，而我改做的是把向量空间分配给向量丛。那么现在，用自守形式的语言我本来想说的是：我干脆造一个新的自守函数，把 E' 送到我的自守函数在所有这样的可能修改上的求和——这就是 Hecke 函子在做的。但我说的是，我不说求和，我做上同调，这就是这个下星号在做的。所以我考虑的是我的

**[01:26:32–01:27:51]** p12 · §4.1 · `def:hecke-functor` · 例

> My Hecke modified F is the cohomology over the space of all such modifications taking the fiber at this point instead. Questions about that? So in general, here's what I do. So I'm going to take what I call the global Hecke stack, and it's going to be a little bit more pathological. Okay, what's... What's the problem? So the problem is that here I said like take an embedding of vector bundles, but I don't know what an embedding of G bundles is. And so I'm going to say just kind of the thing I can say. So I'll take two G bundles plus an isomorphism when I puncture at this point.

我的 Hecke 修改后的 F 是所有这类修改构成的空间上的上同调，改为在这个点取纤维。关于这个有问题吗？那么一般来说，我是这么做的。我要取我所谓的整体 Hecke 叠，它会稍微更病态一点。好，什么是……问题是什么？问题是，这里我说的是取向量丛的嵌入，但我不知道 G-丛的嵌入是什么。所以我打算只说我能说的那件事。那么我取两个 G-丛，加上一个在这一点做去心时的同构。

**[01:27:53–01:28:22]** p12 · §4.1 · `def:hecke-functor` · 定义

> So I just look at all the possible ways of modifying my bundle at this point. So I don't say that it has to be a simple modification. I just say that there are some more. So I could, like in this world of vector bundles, I allow things where E is contained inside of E prime is contained inside of E of like maybe 100 times X. I allow pulls of order 100. Or maybe the inclusion goes the other way. I just ask that they're isomorphic.

所以我只看在这一点修改我的丛的所有可能方式。我并不说它必须是简单修改。我只说还有更多一些。所以我可以——就像在向量丛这个世界里，我允许这样的东西：E 包含在 E' 里，E' 又包含在比如 E(100X) 里。我允许 100 阶的极点。或者也许包含方向反过来。我只要求它们同构。

**[01:28:23–01:28:59]** p12 · §4.1 · `def:hecke-functor` · 定义

> Basically, E' should be contained inside of some sufficiently large twist of E, and E should be contained inside of some sufficiently large twist of E'. And so this is something which is like an end algebraic stack, it's a little bit worse. And now this has a map down to what we call the local Hecke stack, and so that's just sort of looking at the type of the modification. So here, I produce something which is much too big in order to recover this earlier construction, so I have to be able to recover this earlier construction.

基本上，E' 应该包含在 E 的某个足够大的扭转里面，而 E 应该包含在 E' 的某个足够大的扭转里面。所以这东西是个〔?〕代数叠，稍微更糟一些。而现在它有一个映射向下到我们所谓的局部 Hecke 叠，那只是看修改的类型。那么这里，我造出的东西为了恢复先前的构造来说太大了，所以我必须能够恢复这个先前的构造。

**[01:28:59–01:29:52]** p12 · §4.1 · `def:hecke-functor` · 定义

> and sort of note that what I did here was I sort of picked out some family of modifications in some way and that sort of the sorts of modifications I was saying only involved what was happening near the point and so I want to be able to express like what are the types of possible modifications so what I'll do is I'll look at the local Hecke stack and these are going to be G bundles on the formal disk well, spec of I take another G-bundle on the disk and then plus an isomorphism on a puncture disk which is this spec of K-Laurent series T-x so T-x is a uniformizer at the point

并且注意，我在这里做的是以某种方式挑出了一族修改，而我说到的那些修改只涉及点附近发生的事情。所以我想要能够表达出可能的修改有哪些类型。那么我要做的是看局部 Hecke 叠，而这些将是形式圆盘上的 G-丛——嗯，是 spec——我在圆盘上取另一个 G-丛，再加上去心圆盘上的一个同构，这个去心圆盘就是 K((t_x)) 的 spec，其中 t_x 是这一点处的单值化元。

**[01:30:01–01:31:11]** p12 · §4.1 · `thm:satake` · 定理

> And now this geometric Satake equivalence, it gives rise to a very nice functor from representations of this dual group onto these sheaves on this local Hecke stack. Maybe I should put the point. Namely, an irreducible representation of highest weight lambda check. Well, maybe let me just say that the points of this Hecke stack The K points of this local Hecke stack correspond to dominant co-weights. And under this equivalence, or under this functor, this V lambda check is going to map to the IC sheaf of the closure of the corresponding point. So because this is a stack, points are not closed.

而现在这个几何 Satake 等价，它给出一个非常好的函子，从这个对偶群的表示，到局部 Hecke 叠上的这些层。也许我该把那个点写出来。也就是，最高权重为 λ^∨ 的不可约表示。嗯，也许我就直接说：这个 Hecke 叠的点——这个局部 Hecke 叠的 K-点——对应于支配余权。而在这个等价下，或者说在这个函子下，这个 V_{λ^∨} 会映到对应点闭包的 IC 层。因为这是个叠，点不是闭的。

**[01:31:14–01:31:44]** p12 · §4.1 · `thm:satake` · 定理

> But basically, maybe I should say, the closed points correspond to what are called minuscule co-weights, and so the standard representation for GLN is a minuscule co-weight, and so that tells you that this, you didn't really run into anything serious about IC sheaves, it was just, it was a closed point already, so you didn't, the difficulties of the IC sheave have to do with the boundary of the point. And so then, the corresponding Hecke functor,

但基本上，也许我该说明一下，闭点对应的是所谓的极小余权（minuscule co-weights），所以 GLN 的标准表示就是一个极小余权，所以这就告诉你，这个，你其实并没有真的撞上关于 IC 层的什么严肃问题，它只是，它本来就已经是个闭点了，所以你没有，IC 层的困难跟这个点的边界有关。那么接着，相应的 Hecke 函子，

**[01:31:49–01:32:50]** p12 · §4.1 · `def:hecke-functor` · 构造

> and yeah I should give this some kind of name so I'll say V maps to SV so S for Satake yeah the corresponding Hecke functor is okay it'll be this TVX of F again and it's given by the same sort of formula so I push forward okay first I pull back my F along the left leg Then I tensor with some kind of weight. So I didn't have to write this formula, I didn't have to write this term before because I sort of had already pinned down a smaller space. So here I'm going to call this R, sort of restriction to the disk. And so what I do is I take this Satake sheaf, so it's probably supported on some finite dimensional piece inside of this local Hecke stack.

对，我应该给它起个名字，所以我就说 V 映到 SV，S 是 Satake，对，相应的 Hecke 函子，好，它又是这个 TVX(F)，它由同一类公式给出，所以我把前推，好，首先我沿左腿把 F 拉回，然后与某种权作张量积。之前我不必写这个公式，之前我不必写这一项，因为我差不多已经把空间钉到一个更小的空间上了。所以这里我把它叫作 R，算是到圆盘的限制。那么我要做的就是取这个 Satake 层，它大概支撑在这个局部 Hecke 叠里某个有限维的片上。

**[01:32:50–01:33:49]** p12 · §4.1 · `def:hecke-functor` · 构造

> and then I just pull it back onto this global Hecke stack to pick out some piece inside of here and the piece I pick out has some weights on it or it has some stratification it's like the stratification of the closure of the point and each of those strata have their different weights and that's encoded by the fibers of the IC sheaf at those points, but whatever, all I do is just pullback, tensor by that, basically IC sheaf, and then pushforward. So. How does this work in the Betti setting, since you have IC? Like, which sheaf theory are you using here? Well, let's first find the sheaf theory. But for Satake and... But...

然后我把它拉回到这个整体 Hecke 叠上，从中挑出里面某一片，而我挑出的这一片带有一些权，或者说它带有某种分层，就像那个点闭包的分层，其中每个层都有各自不同的权，而这些由 IC 层在这些点处的纤维编码，不过无所谓，我做的就只是拉回、与那个东西作张量积——基本上就是 IC 层——然后再前推。那么。这在 Betti 情形下怎么运作，既然你有 IC？比如，你这里用的是什么层论？嗯，我们先找到层论吧。但对 Satake 和……但……

**[01:33:50–01:34:23]** p12 · §4.1 · 题外

> Well, but, I mean, Satake, okay, so this space, all of your sheaf theories produce the same answer for it. Because... But can you take IC sheafs in the Betti setting? Okay, are you worried about, like, real constructible versus complex constructible? Okay, so on, like, a real manifold, you can't generally say what the IC sheaf is, but that's not my situation here. Like, I'm just saying, like, this...

嗯，但是，我是说，Satake，好，那么这个空间，你所有的层论对它给出的答案都一样。因为……但在 Betti 情形下你能取 IC 层吗？好，你是担心实可构造与复可构造的区别吗？好，那么在一个实流形上，你一般没法说清 IC 层是什么，但这不是我这里的情形。我只是说，这个……

**[01:34:24–01:35:25]** p12 · §4.1 · 题外

> I'm also worried, like, from what I've seen, like, you use derived Satake, in general, like, the infinity version of a basically canonical thing as well, but is this defined for all your achieve votes? Okay, so I didn't say anything about derived Satake right now, this is specifically underived Satake, but let me just say, like, this category, like, if you work in the Betti setting, You might have like big sheaves or something. You could consider sheaves all on this Hecke stack. It's some formally defined thing. It's the same as the constructible category, which is also the same as the demodule category, which is also the same as... So it's a little bit hard to screw up that part of it. Is it okay?

我还担心，从我看到的情况来说，你一般会用导出 Satake，也就是一个基本上典范的东西的无穷版本，但这对你所有的〔?〕都有定义吗？好，我现在没有说任何关于导出 Satake 的话，这里明确是非导出的 Satake，不过我就说，这个范畴，如果你在 Betti 情形下工作，你可能会遇到大的层之类的东西。你可以考虑这个 Hecke 叠上的所有层。它是某种形式地定义出来的东西。它和可构造范畴是一样的，也和 D-模范畴是一样的，也和……一样。所以那部分不太容易弄错。可以吗？

**[01:35:25–01:36:13]** p12 · §4.1 · 题外

> Yeah, so at the level of abelian categories, this functor is an equivalence, but at the level of derived categories, it's not an equivalence, and that's the subject of this derived Satake, is sort of refining this side in order to make this an equivalence, but yeah, I don't need that at this stage. Alright, good so far? Other questions? I do want to, amazing, great transition, yep. But you have factorizable Satake for other cheaper...

对，那么在阿贝尔范畴的层面，这个函子是等价，但在导出范畴的层面它不是等价，而这正是这个导出 Satake 的主题，算是把这一边细化，好让它成为等价，不过对，在这个阶段我不需要它。好，到现在为止还行？还有别的问题吗？我确实想，太好了，很棒的过渡，对。但对其他更〔?〕的，你也有可分解 Satake……

**[01:36:13–01:37:40]** p12 · §4.1 · 题外

> For what? For all the shift theories? Yes. Like étale, factorizable, Satake, derived, well, okay, no, not derived, but just, it doesn't change anything? No, no. Okay. Yeah. Yeah, I mean, in some sense it simplifies things. There's fewer pathologies you might worry about. Okay, yeah, so now what I want to do is, as everyone's saying, okay, so, well, maybe the first, so, okay, so geometric Satake is a rich theory, and I want to tell you what it produces. Okay, so the first thing is that, after you check, it really acts on this category of sheaves and Bun_G when I chose the point. So this is a monoidal category.

对什么？对所有那些「移位」理论？对。比如 étale、可分解、Satake、导出的，嗯，好，不，不是导出的，但就是，它什么都不改变？不，不。好。对。对，我是说，某种意义上它简化了事情。你可能担心的病态情形更少。好，对，那么现在我想做的是，正如大家说的，好，那么，也许首先是，好，那么几何 Satake 是一个丰富的理论，我想告诉你们它产出什么。好，那么第一件事是，你验证之后，它确实作用在 Bun_G 上的这个层范畴上，在我选定了这个点之后。所以这是一个幺半范畴。

**[01:37:41–01:39:35]** p13 · §4.1 · `ex:hecke-compose` · 构造

> and here this is the Hecke action of X. So the next thing is that I can move points. So this point X is something of geometric nature and it makes sense to vary it. And so what's the output in this case? So if I have this representation, in this case I'm going to get a Hecke functor, maybe I'll TV, let me emphasise the capital X, and what this is going to do is go from sheaves on bun G to sheaves on bun G times X and it's going to have the property that if I take the identity times the inclusion of this point and then pull back to this sheaves on bun G that this is given by this Hecke functor just for the fixed point and the construction is just repeat everything with a moving point is it okay?

而这里这是 X 的 Hecke 作用。那么接下来是我可以移动点。这个点 X 是某种几何性的东西，把它变动是有意义的。那么这种情况下输出是什么？所以如果我有这个表示，这种情况下我会得到一个 Hecke 函子，也许我写成 TV，让我强调一下大写 X，它要做的是从 Bun_G 上的层到 Bun_G × X 上的层，并且它具有这样的性质：如果我取恒等乘以这个点的嵌入，然后拉回到 Bun_G 上的层，这就由这个固定点处的 Hecke 函子给出；构造就是把所有东西重复一遍、把点改成动的，可以吗？

**[01:39:36–01:40:52]** p13 · §4.1 · `ex:hecke-compose` · 构造

> no is an acceptable answer but okay so the correspondences I wrote down before all made sense and geometric Satake thing it didn't really depend on the choice of point in any essential way and so okay so kind of now I can try to combine one and two a little bit and and so what happened here so what I told you here really was that like If you take this Tvx and you compose it with Twx, that this is equal to T of v tensor w at this point x. And so let me try to consider, well, in particular that I should highlight that the Hecke functors for different representations commute. So now what happens if you...

「不」也是可以接受的说法，不过好，那么我之前写下的那些对应都说得通，几何 Satake 那件事其实并不以任何本质的方式依赖于点的选取，所以好，那么现在我可以试着把一和二稍微结合起来，那么这里发生了什么，我在这里真正告诉你们的是，如果你取这个 Tvx 并与 Twx 复合，它等于点 x 处 v 张量 w 对应的 T。那么让我试着考虑，嗯，特别是我要强调，不同表示对应的 Hecke 函子是交换的。那么现在如果你……

**[01:40:52–01:43:34]** p13 · §4.1 · `ex:hecke-compose` · 例

> So the composition... Now of Tv and Tw, now it really maps to sheaves on Bun_G times x times x. Is it clear? So basically I apply this Tv, really I would say this is apply Tw and then kind of do this Tv but times the identity along x. So I'll sort of first go from sheaves on bun G to sheaves on bun G times X and then I apply the Hecke function for W just along this bun G to get to X times X. So what features are there here? So the features are, first, If I understand this in these terms, this is isomorphic to TW composed with TV, I guess composed with swapping the two factors on the x squared. So up to this mild isomorphism between the two things, these two functors are isomorphic. The next feature of the Satake functors

那么这个复合……现在是 Tv 和 Tw 的复合，它现在真的映到 Bun_G × X × X 上的层。清楚吗？所以基本上我应用这个 Tv，其实我会说，这是先应用 Tw，然后做这个 Tv，但沿 X 乘上恒等。所以我先大致从 Bun_G 上的层到 Bun_G × X 上的层，然后我沿这个 Bun_G 应用 W 的 Hecke 函子，到达 X × X。那么这里有哪些特征？特征是，第一，如果我按这些说法来理解，它同构于 TW 与 TV 的复合，我猜还要复合上 X² 上两个因子的交换。所以相差这个温和的同构，这两个函子是同构的。Satake 函子的下一个特征

**[01:43:34–01:45:23]** p13 · §4.1 · `ex:hecke-compose` · 例

> is that, how should I say, if I take this, no, that's really, well, this is true, and what's happening is that if you restrict to the diagonal copy of x inside of x squared, this gives rise to the usual commutativity constraint, and if you restrict away from the diagonal, this is the obvious isomorphism. Okay. so those are some constructions and let me also just say briefly that there's a more general version of this where you allow n-tuples also and there's sort of various coherences that you can sort of start to play with and I'm going to encode them all in sort of the following summary so there's something which is convenient to do here which is to only discuss actual endofunctors

是，怎么说呢，如果我取这个，不，那其实，嗯，这是对的，实际发生的是，如果你限制到 X² 里 X 的对角副本，这就给出通常的交换性约束；如果你限制到离开对角的地方，这就是那个显然的同构。好。那么这些是一些构造，我还要简单说一句，有一个更一般的版本，允许 n 元组，还有各种连贯性你可以开始摆弄，我打算把它们全部编码进下面这个总结里，这里有一个方便的做法，就是只讨论真正的自函子


## 4.2

**[01:45:26–01:46:35]** p15 · §4.2 · `ques:ran` · 构造

> of sheaves on Bun_G, like I sort of did initially, right? So I had those Hecke functors that went from Bun_G to Bun_G, now I have these functors which go from Bun_G to somewhere else, but I want to remember that these more sophisticated objects exist, and so let me say the construction. So if I'm given I, a finite set, and I'm given the following two data so I'm going to take an I-tuple of representations and I'm going to take let's say G a sheaf on X to the I so this is, you should think of this as sort of like a measure on this power on these powers of the curve so it's going to tell me sort of how I weight the Hecke functor that I'm going to perform so I sort of want to do so

——Bun_G 上层的自函子，就像我一开始做的那样，对吧？我之前有那些从 Bun_G 到 Bun_G 的 Hecke 函子，现在我有这些从 Bun_G 到别处的函子，但我想记住这些更精细的对象是存在的，所以让我说说这个构造。那么如果给我一个有限集 I，并且给我下面两份数据，那么我要取一个表示的 I 元组，我还要取，比如说，X^I 上的一个层 G，所以这，你应该把它想成曲线这些幂上的某种测度，所以它会告诉我，我要执行的 Hecke 函子大致该怎么加权，所以我大致想做的是

**[01:46:35–01:47:10]** p15 · §4.2 · `ques:ran` · 构造

> Yeah, what I'm going to do is form a Hecke functor like this, from sheaves on bun G to sheaves on bun G. The idea being that I'm going to sort of do Hecke functors at all of these points, indexed by these representations, weighted by this G, and then I integrate over that data. And formally, what I'll do is the following. So this V is going to give rise first to the sort of universal TV.

对，我要做的是这样构成一个 Hecke 函子，从 Bun_G 上的层到 Bun_G 上的层。想法是我要在所有这些点处做 Hecke 函子，这些点由这些表示来标号，用这个 G 加权，然后我对这些数据积分。形式上，我要做的是下面这样。那么这个 V 首先会给出所谓的通用 TV。

**[01:47:10–01:48:32]** p15 · §4.2 · `ques:ran` · 构造

> which goes from sheaves on bun G to sheaves on bun G times X to the I and this basically makes sense for this finite set of representations because of a souped up version of what I was saying about the commutativity there and so then I pull back G to this TVG of a sheaf F is going to be by definition the following, so take the projection onto the first factor of the pullback, no, this TV of F, tensor with the pullback along the second factor, this G. So for example, if G is like a, okay, so if I is like a set one up to N, and G is equal to the skyscraper sheaf at some point,

它从 Bun_G 上的层到 Bun_G × X^I 上的层，而这对这个有限的表示集基本上说得通，因为我刚才讲的交换性有一个加强版本。然后我把 G 拉回，这个 TVG 作用在层 F 上，按定义就是下面这样：取到拉回的第一个因子的投影，不，是这个 TV(F)，与沿第二个因子的拉回作张量积，也就是这个 G。比如说，如果 G 是某种，好，如果 I 是 1 到 N 的集合，而 G 等于某个点处的摩天楼层，

**[01:48:33–01:49:55]** p15 · §4.2 · `ques:ran` · 构造

> then this T-V-G so this V in this case is sort of a tuple of representations V1 up to Vn and this is the composition in any order of T-V1-X1 composed with T-Vn-Xn so in general it's an integral quote unquote of such operators. Operators just meaning endofunctors. That's kind of what I'm... Basically, when I just say it only depends on the finite set, I've essentially quotiented by... You could do that, and it's not the thing I'm... Okay, you want to... It's different, and it's not what I'm... It's a slightly inconvenient way to do things. It's done in some literature on the subject, but it's...

那么这个 TVG，所以这里这个 V 大致是表示 V1 到 Vn 的元组，而这是 T-V1-X1 与 T-Vn-Xn 按任意顺序的复合，所以一般说来它是这类算子的加引号的「积分」。算子只是指自函子。这差不多就是我所……基本上，当我说它只依赖于这个有限集时，我本质上已经模掉了……你可以那么做，但那不是我所……好，你想……那是不同的，不是我所……那是一种稍微不方便的做法。这个题材的一些文献里是那么做的，但那……

**[01:49:55–01:51:13]** p15 · §4.2 · `ques:ran` · 构造

> No, it's just literally, yeah, x to the i for me is just like the, it's just the product indexed by points of i. Yep. It's like, yeah. Okay, so what relations are there between these Hecke functors? So I was kind of pointing to some relations before, like, for example, well, this is This sort of tautology is kind of clear, and let me state this a little bit more in terms of commutative diagrams. So suppose I have a map from i to j, just a map of finite sats. So basically the following diagram will commute.

不，就是字面意义上的，对，$x^i$ 对我来说就是那个，就是按 $i$ 的点作指标取乘积。对。就是这样，对。好，那么这些 Hecke 函子之间有哪些关系呢？我之前有点在指向一些关系，比如说，嗯，这种同义反复算是清楚的，让我用交换图把它说得更清楚一点。那么假设我有一个从 $i$ 到 $j$ 的映射，就是一个有限集的映射。那么基本上下面这个图会交换。

**[01:51:20–01:53:00]** p15 · §4.2 · `ques:ran` · 构造

> It's not really following. I'm going to go back to the start of the typewriter. OK, so see, I'm saying it more formally than I said it here in my notes. OK, so if I take, so suppose, like, OK, what should you picture here? So what you should picture is the set 1, 2 mapping to 1, mapping to, like, a single plane, for example. so what you can do is you can take two representations and then sort of a sheaf just like on a single copy of X which I'm going to think of as diagonally embedded and so I can do two things out of this kind of construction so one is I can form a sheaf on X to the I and so here this is some kind of diagonal pushforward so

这不太算跟得下来。我要回到打字机的开头。好，那么你看，我在这里说得比我笔记里写的更形式化一些。好，那么如果我取，那么假设，好，这里你该想象什么？你该想象的是集合 $\{1,2\}$ 映到 $1$，映到，比如说，单个点〔?〕。那么你能做的是，你可以取两个表示，然后取一个层，就像在 $X$ 的单个副本上，我会把它想成是对角嵌入的，于是从这种构造里我可以做两件事：一件是我可以在 $X^I$ 上造一个层，所以这里这是某种对角前推，那么

**[01:53:00–01:54:03]** p15 · §4.2 · `ques:ran` · 构造

> So here this f was a map from i to j, and that gives rise to a map from x to the j to x to the i. Yeah, like x to the j is all the maps from j into x. Maybe I should call it delta f. So in the case over there, this is just like literally the diagonal copy of x sitting inside of x squared. so I can sort of take these two representations and maybe this sheaf at the diagonal and then I can create a sheaf on this x to the i by a diagonal pushforward so it's sort of like taking multiplicities of the points here or the other thing I can do is I can do so this is like identity tensor like this and the other thing I can do is I can apply the tensor structure along these factors

所以这里这个 $f$ 是一个从 $i$ 到 $j$ 的映射，它给出一个从 $X^j$ 到 $X^i$ 的映射。对，$X^j$ 就是从 $j$ 到 $X$ 的所有映射。也许我该把它叫作 $\delta_f$。那么在那边的情形里，这其实就是字面意义上 $X$ 的对角副本落在 $X^2$ 里面。于是我可以取这两个表示，也许还有对角处的这个层，然后我可以用对角前推在 $X^i$ 上造出一个层，所以这有点像是在取这里这些点的重数；或者另一件我能做的事是，我可以这样做，这就像是恒等张量，像这样；另一件我能做的是沿着这些因子应用张量结构

**[01:54:10–01:55:39]** p15 · §4.2 · `ques:ran` · 构造

> and now both of these map to endofunctors on um sheaves on Bun_G and so this this diagram commutes and this sort of expresses the idea that that i was saying before that like if like if you do uh maybe i didn't express it before if you do the Hecke functor for v and then for w and then you restrict to the diagonal then you get the Hecke functor for v tensor w so this expresses the idea that if you do this Tv composed with Tw, put the x's here, and then you restrict along the diagonal, and this is going to equal T of the tensor W is x. So now a definition is that, say, Rep(G∨)_Ran is the following category. So basically what I want to do is say, like,

而现在这两者都映到 Bun_G 上的层上的自函子，所以这个图交换，而这大致表达了我之前说的那个想法，就是，如果你，嗯，也许我之前没表达过：如果你先对 $v$ 做 Hecke 函子、再对 $w$ 做，然后限制到对角，你就得到对 $v\otimes w$ 的 Hecke 函子。所以这表达的是：如果你做这个 $T_v$ 与 $T_w$ 的复合，把 $x$ 放在这里，然后沿对角限制，这将会等于 $T_{v\otimes w}$，即 $x$ 处。那么现在一个定义是，比如说，Rep(G∨)_Ran 是下面这个范畴。基本上我想做的是说，就像，

**[01:55:39–01:56:58]** p15 · §4.2 · `ques:ran` · 定义

> take a category which is kind of generated by these sorts of terms over various finite sets with these sorts of relations and so the way we say that is with a colimit of sheaves on the other way around representations so there's some very formal thing you're supposed to say here I take colimits like this where the data runs over maps of this sort and this is, so formally, how am I on time? Ooh, three minutes, okay. Formally, the index set, index category is what's called the twisted arrow category of finite sets and so here, this means that objects are just maps of finite sets and morphisms, okay,

取一个由各种有限集上的这类项、带着这类关系生成的范畴，而我们把这话说出来的方式是取一个余极限，层的余极限，反过来说是表示的余极限，所以这里你应该说一些非常形式化的话：我取这样的余极限，其中数据跑遍这种映射；而这，那么形式化地说，我时间还剩多少？哦，三分钟，好。形式化地说，指标集，指标范畴，就是所谓的扭曲箭头范畴（twisted arrow category）。那么在这里，这意味着对象就是有限集的映射，而态射，好，

**[01:56:58–01:57:58]** p15 · §4.2 · `ques:ran` · 定义

> I can never get the direction of the morphisms right, so I wrote it down. So morphisms, so if you have a map F1 to a J1, and you want to map this to a set from I2 to J2, these are the same things as commutative diagrams go from I1 to I2, J1, J2. where the map goes covariantly in the i's and it goes contravariantly in the j's which is the sort of behaviour we were sort of seeing here so there was some kind of like well this sort of felt contravariant because the direction changed that's the so you can imagine that as the j's and this is sort of covariant in the i's maybe I've just expressed to myself how to remember the direction okay so so that's

我永远搞不对态射的方向，所以我把它写下来了。那么态射，如果你有一个映射 $I_1 \to J_1$，而你想把它映到一个从 $I_2$ 到 $J_2$ 的集合，这些就等同于交换图，从 $I_1$ 到 $I_2$、$J_1$、$J_2$。其中映射在 $i$ 那边是协变的，在 $j$ 那边是反变的，这正是我们在这里隐约看到的那种行为。所以有某种，嗯，这里感觉是反变的，因为方向变了，就是那个，所以你可以把它想象成 $j$ 那边，而这里在 $i$ 那边大致是协变的。也许我刚刚只是在跟自己讲怎么记住方向。好，那么，就是这样

**[01:58:00–01:59:13]** p15 · §4.2 · `ques:ran` · 定义

> So that's what we have. And so basically that's a category. So I guess, yeah, like, OK, this is some sort of monoidal category. And let me just briefly, I'll leave that diagram up. Yes, exactly. So this Rep(G∨)_Ran is symmetric monoidal in some naive sense. or by some naive construction and the sort of true Hecke symmetries state that this Rep(G∨)_Ran acts on this Sheaves-on-Bungie. So this is what I really have in mind by the Hecke action. This is the thing which recovers every other possible construction you could possibly give me. And it encodes sort of

这就是我们所拥有的。那么基本上这就是一个范畴。所以我想，对，就像，好，这是某种幺半范畴。让我简短地说一下，我把那个图留着。对，正是这样。所以这个 Rep(G∨)_Ran 在某种朴素意义下是对称幺半的，或者说由某种朴素的构造得到，而那种真正的 Hecke 对称性说的是，这个 Rep(G∨)_Ran 作用在 Bun_G 上的层上。所以这才是我想象中的 Hecke 作用。这个东西能恢复你能给我的任何其他可能的构造。而且它编码了某种

**[01:59:13–01:59:49]** p15 · §4.2 · `ques:ran` · 定义

> things like the way the commutativity constraint was constructed encodes many, many things. So if you ask me, if you give me something that might be a Hecke symmetry, it's encoded here, I claim. And this object, the way it's more refined than my more naive notions is really important for the discussion that will follow. Okay, let me leave it there. Thanks.

像交换约束被构造出来的方式，编码了非常非常多的东西。所以如果你问我，如果你给我某个可能是 Hecke 对称性的东西，我断言，它被编码在这里。而这个对象比我那些更朴素的概念更精细，这一点对接下来的讨论真的很重要。好，我就讲到这里。谢谢。

**[01:59:49–02:00:30]** p15 · §4.2 · 题外

> I mean, it looks like too much. There are a lot of things which have trivial functions. Because you actually just desaturate it in a number of places. You put the boundary and then... energy. Say that? No, you don't need these very big powers, of course. You get essentially all functors component, all the height. Yes. Yeah, yeah, yeah. So, any, let me say it this way. There are very interesting Hecke functors that don't come from finite I's. There are, so, like, the great example is what's called the Beilinson spectral projector.

我是说，这看起来太多了。有很多东西，它们的函数是平凡的。因为你其实只是在若干个地方把它去饱和了。你把边界放进去，然后……能量〔?〕。你说什么？不，当然，你不需要这些非常大的幂。你基本上得到所有函子、分量、所有的高度。对。对对对。那么，嗯，让我这么说吧。有一些非常有趣的 Hecke 函子并不来自有限的 $I$。有，所以，好比，最大的例子就是所谓的 Beilinson 谱投影子（spectral projector）。

**[02:00:31–02:01:35]** p15 · §4.2 · 题外

> This is sort of something which, like, anyway, we can talk about it after. There are interesting Hecke functors that don't come from any finite I and come from this whole category, but yeah, everything's built out of finite dimensional things. There exist such objects, but they have very global nature. I think this will be addressed by the very next thing I'll say, but we'll do it tomorrow, I guess. So it's again a very nice transition, but unfortunately my time's out.

这是某种，嗯，总之，我们可以之后再谈。有一些有趣的 Hecke 函子不来自任何有限的 $I$，而是来自整个这个范畴，但是对，一切都是用有限维的东西搭起来的。这样的对象是存在的，但它们有非常整体的本性。我想这会被我接下来要讲的东西处理到，不过我们大概明天再讲。所以这又是一个很好的过渡，但不幸的是我时间到了。
