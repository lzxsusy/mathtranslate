# BLK-012 · 英中对照语料（三层：raw / en / zh）

> 讲者：Masao Oi；题名：On depth in the local Langlands correspondence。质量等级 B（可用待校）：`en_raw` 是未改的 Whisper large-v3 输出；`en` 是据上下文与公开材料的透明轻校，不是逐句回听稿；`zh` 是逐块中译。

> 机器可读唯一底稿：`BLK-012_en_zh.jsonl`。

## b001 · [t=00:00:01]–[t=00:01:21]

**ASR 原始（未校）**  Thank you for introduction, and I'd like to thank organizers for giving me a chance to talk here. It's a great honor for me. In my talk, I will explain a result on some property of the local Langlands correspondence, and it is called depth preservation of the local Langlands correspondence. So please let me start from recording the local Langlands correspondence and what the depth-preserving is. Today, we will focus on p-adic groups, so let F be a p-adic field, namely this is a finite extension of QP, and we consider a connected reductive group over F. Then, as explained in the last week, we can consider the local Langlands correspondence for this group G. This conjectural correspondence gives a natural map.

**English（轻校）**  Thank you for the introduction, and I'd like to thank the organizers for giving me a chance to talk here. It's a great honor for me. In my talk, I will explain a result on some property of the local Langlands correspondence, and it is called depth preservation of the local Langlands correspondence. So please let me start from recalling the local Langlands correspondence and what depth preservation is. Today, we will focus on p-adic groups, so let F be a p-adic field, namely this is a finite extension of Q_p, and we consider a connected reductive group over F. Then, as explained last week, we can consider the local Langlands correspondence for this group G. This conjectural correspondence gives a natural map.

**中文**  谢谢您的介绍。我也要感谢组织者给我这次来作报告的机会，这对我来说是莫大的荣幸。在我的报告中，我将解释关于局部 Langlands 对应的一个性质的一项结果，这个性质叫做局部 Langlands 对应的深度保持性。请允许我先从回顾局部 Langlands 对应以及什么是深度保持性讲起。今天我们将聚焦于 p 进群，所以设 F 为一个 p 进域，即 Q_p 的有限扩张，并考虑 F 上的一个连通约化群。那么，正如上周所解释的，我们可以考虑这个群 G 的局部 Langlands 对应。这个猜想性的对应给出一个自然的映射。

## b002 · [t=00:01:27]–[t=00:02:56]

**ASR 原始（未校）**  From the set of irreducible smooth representations of g, I write lg for it, to the set of L-parameters, I write phi g, modulo g hat kondukashi. And please recall that every fiber of this map is finite and called L-packet. So this map is with finite fibers. This is a very rough statement for LLC for G, and of course this is still a conjecture for general G, but thanks to recent developments, for several groups this is already a theorem. In particular, when G is GLN, this correspondence was established by Harris and Taylor, and also when G is quasi-split,

**English（轻校）**  From the set of irreducible smooth representations of G, I write Irr(G) for it, to the set of L-parameters, I write Φ(G), modulo Ĝ-conjugacy. And please recall that every fiber of this map is finite and is called an L-packet. So this map has finite fibers. This is a very rough statement of the LLC for G, and of course this is still a conjecture for general G, but thanks to recent developments, for several groups this is already a theorem. In particular, when G is GL_N, this correspondence was established by Harris and Taylor, and also when G is a quasi-split

**中文**  从 G 的不可约光滑表示的集合——我把它记作 Irr(G)——到 L-参数的集合——我把它记作 Φ(G)——的映射，L-参数模 Ĝ-共轭。请回忆，这个映射的每个纤维都是有限的，称为 L-包。所以这个映射具有有限纤维。这是关于 G 的局部 Langlands 对应（LLC）的一个非常粗略的陈述；当然，对一般的 G 这仍然是一个猜想，但由于最近的发展，对若干群它已经是定理了。特别地，当 G 是 GL_N 时，这个对应由 Harris 和 Taylor 建立；另外，当 G 是拟分裂的……

## b003 · [t=00:02:57]–[t=00:04:28]

**ASR 原始（未校）**  Classical group, it was established by Arthur and Mock. Here, this word, classical, means especially SP and symplectic group and special orthogonal group and unitary group. And today, we want to consider the following question for these groups. The question is, how natural is LLC? Yeah, but here, I put the word quasi-split, so yeah. You mean for tempered? Oh, okay, thank you. So today's question is this one, and here, of course, the naturality of the map of LLC can be formulated strictly in a mathematical sense. For example, in the case of GLN,

**English（轻校）**  classical group, it was established by Arthur and Mok. Here, this word, classical, means especially Sp and symplectic groups, special orthogonal groups and unitary groups. And today, we want to consider the following question for these groups. The question is, how natural is the LLC? Yeah, but here, I put the word quasi-split, so yeah. You mean for tempered? Oh, okay, thank you. So today's question is this one, and here, of course, the naturality of the map of the LLC can be formulated strictly in a mathematical sense. For example, in the case of GL_N,

**中文**  ……经典群时，它由 Arthur 和 Mok 建立。这里，“经典群”这个词尤其指的是辛群、特殊正交群和酉群。今天，我们想对这些群考虑下面的问题。问题是：LLC 有多自然？——对，但这里我加了“拟分裂”这个词，所以是的。——你是指缓增的情形吗？——哦，好的，谢谢。所以今天的问题就是这个；当然，这里 LLC 映射的自然性可以在严格的数学意义下表述。例如，在 GL_N 的情形，

## b004 · [t=00:04:28]–[t=00:05:33]

**ASR 原始（未校）**  I think it was explained by Professor Lei-Zhang in the last week. In this case, the correspondence can be characterized by the theory of epsilon factor and L-factor. And in the case of classical groups, as explained in Professor Witek-Gang, this can be characterized by the theory of endoscopy. But it is known that the map of LLC satisfies a lot of good properties other than such characterizations. And also, there are so many conjectures about such good properties. So here, so naturality here means the naturality beyond such characterizations. Ah, yeah, yeah, yeah. Yeah, ah, yes, exactly, yeah. So in the case of even orthogonal groups, it is modular, modular outer automorphism.

**English（轻校）**  I think it was explained by Professor Lei Zhang last week. In this case, the correspondence can be characterized by the theory of epsilon factors and L-factors. And in the case of classical groups, as explained by Professor Wee Teck Gan [?], this can be characterized by the theory of endoscopy. But it is known that the map of the LLC satisfies a lot of good properties other than such characterizations. And also, there are so many conjectures about such good properties. So here, naturality here means the naturality beyond such characterizations. Ah, yeah, yeah, yeah. Yeah, ah, yes, exactly, yeah. So in the case of even orthogonal groups, it is modular, modular outer automorphism. [?]

**中文**  我想上周张磊（Lei Zhang）教授已经解释过了。在 GL_N 的情形，这个对应可以由 epsilon 因子和 L 因子的理论来刻画。而在经典群的情形，正如 Wee Teck Gan〔?〕教授所解释的，它可以由内视理论来刻画。但众所周知，LLC 的映射还满足许多超出这些刻画之外的好的性质。而且，关于这些好的性质有许多猜想。所以这里，自然性指的是超出这类刻画之外的自然性。啊，对，对，对。是的，啊，是的，正是这样，对。所以在偶正交群的情形，它是模的、模的外自同构〔?〕。

## b005 · [t=00:05:38]–[t=00:06:39]

**ASR 原始（未校）**  Thank you. Ah, yes, yes, yes. There is a work of . So this naturality means beyond the characterization. And the depth-preserving property is one of such expectations for LLC, and next I want to explain it. To understand the depth-preservation of LLC, I think it's good to go back to the case of GL1. So here, let's go back to the case of GL1.

**English（轻校）**  Thank you. Ah, yes, yes, yes. There is a work of . [?] So this naturality means beyond the characterization. And the depth-preserving property is one of such expectations for the LLC, and next I want to explain it. To understand the depth-preservation of the LLC, I think it is good to go back to the case of GL_1. So here, let's go back to the case of GL_1.

**中文**  谢谢。啊，是的，是的，是的。有一项……的工作〔? 听写不清，人名缺失〕。所以这里的自然性指的是超出刻画之外的东西。而深度保持性正是人们对 LLC 的这类期待之一，接下来我想解释它。为了理解 LLC 的深度保持性，我认为最好回到 GL_1 的情形。那么这里，让我们回到 GL_1 的情形。

## b006 · [t=00:06:39]–[t=00:07:53]

**ASR 原始（未校）**  When G is equal to GL1, the local Langlands correspondence is just a smooth dialog of the local class field theory. So in this case, LLC is equivalent to the local class field theory. And this gives an isomorphism between the unit group of F, so this is GL1F, and the Arberian value group of F. But here, the important point is this map preserves much deeper information. So namely, the higher unit group of F-cross can be identified with the ramification filtration of Weil group. So here, IF is the inertia subgroup of WF, and this is the ramification filtration of inertia.

**English（轻校）**  When G is equal to GL_1, the local Langlands correspondence is just a smooth [?] of the local class field theory. So in this case, the LLC is equivalent to the local class field theory. And this gives an isomorphism between the unit group of F, so this is GL_1(F), and the abelianized Weil group of F [?]. But here, the important point is that this map preserves much deeper information. So namely, the higher unit groups of F^× can be identified with the ramification filtration of the Weil group. So here, I_F is the inertia subgroup of W_F, and this is the ramification filtration of the inertia.

**中文**  当 G 等于 GL_1 时，局部 Langlands 对应只是局部类域论的一个〔? 听写不清：smooth dialog〕。所以在这个情形，LLC 等价于局部类域论。它给出 F 的单位群，也就是 GL_1(F)，与 F 的阿贝尔化 Weil 群〔?〕之间的同构。但这里重要的一点是，这个映射保留了深刻得多的信息。也就是说，F^× 的高次单位群可以与 Weil 群的分歧滤过相认同。这里 I_F 是 W_F 的惯性子群，而这是惯性群的分歧滤过。

## b007 · [t=00:08:02]–[t=00:09:18]

**ASR 原始（未校）**  And actually this is depth preservation for LLC for GL1. And in this case, the depth is just a natural number up here. So today we want to consider the generalization of this property for LLC for classical groups. Today we want to generalize this. And to do it, we first have to consider a generalization of This depth for each side of LLC, namely, we have to consider its generalization to irreducible smooth representations and L-parameters. So let's first consider the depth of representations. Let pi be an irreducible smooth representation of G. Then we can define its depth as follows. Let's write d pi.

**English（轻校）**  And actually this is depth preservation for the LLC for GL_1. And in this case, the depth is just a natural number up here. So today we want to consider the generalization of this property for the LLC for classical groups. Today we want to generalize this. And to do it, we first have to consider a generalization of this depth for each side of the LLC, namely, we have to consider its generalization to irreducible smooth representations and L-parameters. So let's first consider the depth of representations. Let π be an irreducible smooth representation of G. Then we can define its depth as follows. Let's write d(π).

**中文**  而实际上，这就是 GL_1 的 LLC 的深度保持性。在这个情形，深度只是一个自然数〔? 可能指非负整数或取离散值〕。所以今天我们要考虑把这个性质推广到经典群的 LLC。今天我们要做这样的推广。为此，我们首先必须对 LLC 的两边分别考虑深度的推广，也就是把它推广到不可约光滑表示和 L-参数。那么我们先考虑表示的深度。设 π 是 G 的一个不可约光滑表示。那么我们可以如下定义它的深度。记作 d(π)。

## b008 · [t=00:09:18]–[t=00:10:33]

**ASR 原始（未校）**  The depth of phi is defined to be the infimum of non-negative real numbers satisfying the following condition. The space of gx r plus fixed vectors is not zero for some point x of BG. So let me explain these notations. First, BG is the Brouillatis building. That is building of G. In this talk, I don't explain the definition of the building of G, but anyway, this is a set. And if we take a point of this set, we can get an open compact subgroup of GF. So here, maybe today, I will often use the same symbol G for the set of F-valued points of G.

**English（轻校）**  The depth of π is defined to be the infimum of non-negative real numbers satisfying the following condition: the space of G_{x,r^+}-fixed vectors of π is not zero for some point x of B(G). So let me explain these notations. First, B(G) is the Bruhat–Tits building. That is, the building of G. In this talk, I don't explain the definition of the building of G, but anyway, this is a set. And if we take a point of this set, we can get an open compact subgroup of G(F). So here, maybe today, I will often use the same symbol G for the set of F-valued points of G.

**中文**  表示 π 的深度定义为满足下述条件的非负实数的下确界：存在 B(G) 中的某个点 x，使得 π 中由 G_{x,r^+} 固定的向量空间不为零。让我解释这些记号。首先，B(G) 是 Bruhat–Tits 建筑，也就是 G 的建筑。在本次报告中我不解释 G 的建筑的定義，但不管怎样，它是一个集合。而如果我们取这个集合中的一个点，就能得到 G(F) 的一个开紧子群。所以这里，也许今天我会经常用同一个符号 G 来表示 G 的 F-值点集。

## b009 · [t=00:10:33]–[t=00:11:33]

**ASR 原始（未校）**  If we take a point of BG, then we can get an open compact subgroup, so-called parahoric subgroup attached to the point X. And moreover, this parahoric subgroup has a filtration indexed by non-negative real numbers, and it is called the Moy-Prasad filtration of parahoric subgroups. So for every R, we can define. It's filtration, GXR+. And here, RR plus means R plus, sufficiently small positive number epsilon. So because this filtration for parahoric subgroups decreases discretely, so we can say GXR plus is the next step to GXR. Okay, this is a definition of depth for representation. And next, we generalize the notion of depth.

**English（轻校）**  If we take a point x of B(G), then we can get an open compact subgroup, the so-called parahoric subgroup attached to the point x. And moreover, this parahoric subgroup has a filtration indexed by non-negative real numbers, and it is called the Moy–Prasad filtration of parahoric subgroups. So for every r, we can define its filtration, G_{x,r^+}. And here, r^+ means r plus a sufficiently small positive number ε. So because this filtration for parahoric subgroups decreases discretely, we can say G_{x,r^+} is the next step after G_{x,r}. Okay, this is the definition of depth for representations. And next, we generalize the notion of depth

**中文**  如果我们取 B(G) 中的一个点 x，就可以得到一个开紧子群，即附属于点 x 的所谓 parahoric 子群。而且，这个 parahoric 子群有一个以非负实数为指标集的滤过，它称为 parahoric 子群的 Moy–Prasad 滤过。所以对每个 r，我们可以定义它的滤过 G_{x,r^+}。这里的 r^+ 表示 r 加上一个充分小的正数 ε。由于 parahoric 子群的这个滤过是离散地递减的，因此我们可以说 G_{x,r^+} 是 G_{x,r} 之后的下一层。好，这就是表示的深度的定义。接下来，我们推广深度的概念，

## b010 · [t=00:11:34]–[t=00:13:08]

**ASR 原始（未校）**  For L-parameters. Okay, the definition of the depth for L-parameters is the following. This is, also this is an infimum of non-negative real numbers, such that the restriction of phi to IFR plus is trivial. Here, please recall that L-parameter is a homomorphism from Weil group times SL2C, Weil-Deligne group to the L group of G, which is a semi-direct product of dual of G and the Weil group. So here, trivial means for every sigma in IFR plus, five maps, sigma one to one right time sigma. This is the meaning of trivial. Okay.

**English（轻校）**  for L-parameters. Okay, the definition of the depth for L-parameters is the following. This is also an infimum of non-negative real numbers, such that the restriction of φ to I_F^{r^+} is trivial. Here, please recall that an L-parameter is a homomorphism from the Weil group times SL_2(C), the Weil–Deligne group, to the L-group of G, which is a semidirect product of the dual of G and the Weil group. So here, trivial means that for every σ in I_F^{r^+}, φ maps σ to 1 ⋊ σ. This is the meaning of trivial. Okay.

**中文**  也就是 L-参数的深度。好，L-参数的深度定义如下。它同样是满足下述条件的非负实数的下确界：φ 在 I_F^{r^+} 上的限制是平凡的。这里请回忆，L-参数是从 Weil 群乘以 SL_2(C)，即 Weil–Deligne 群，到 G 的 L-群的同态，而 L-群是 G 的对偶群与 Weil 群的半直积。这里，“平凡”的意思是：对每个 σ ∈ I_F^{r^+}，φ 把 σ 映到 1 ⋊ σ。这就是“平凡”的含义。好。

## b011 · [t=00:13:08]–[t=00:14:34]

**ASR 原始（未校）**  Then we can formulate our program. First, we support that we have an L-packet and its corresponding L-parameter. So here, pi phi g is the L-packet corresponding to phi. And the question is to compare the depth of phi to the depth of pi. Here, pi is a member of Our L-packet. Here, please note that, a priori, the depth of representations may not be constant in each L-packet. So of course, it is possible to expect it, but we don't know it a priori. So this problem contains such a problem of constancy of depth in each L-packet. And for this problem, there are two important preceding results.

**English（轻校）**  Then we can formulate our program. First, we suppose that we have an L-packet and its corresponding L-parameter. So here, Π_φ(G) is the L-packet corresponding to φ. And the question is to compare the depth of φ to the depth of π. Here, π is a member of our L-packet. Here, please note that, a priori, the depth of representations may not be constant in each L-packet. So of course, it is possible to expect it, but we don't know it a priori. So this problem contains such a problem of constancy of depth in each L-packet. And for this problem, there are two important preceding results.

**中文**  这样我们就可以陈述我们的纲领了。首先，我们假设有一个 L-包及其对应的 L-参数。这里 Π_φ(G) 是对应于 φ 的 L-包。问题是要比较 φ 的深度与 π 的深度。这里 π 是我们这个 L-包中的一个成员。请注意，先验地，表示的深度在每个 L-包中未必是常数。当然，可以期待它是常数，但我们先验地并不知道。所以这个问题包含了每个 L-包中深度是否为常数这样的问题。关于这个问题，有两项重要的先前结果。

## b012 · [t=00:14:35]–[t=00:15:20]

**ASR 原始（未校）**  So let me introduce them. First one is a result of Zhukan Yu. He proved that when G is a general linear group GLN, the depth is always preserved by LLC. And the next result is due to Ganapathy and Burma. They considered quasi-split SP or SO.

**English（轻校）**  So let me introduce them. The first one is a result of Jiu-Kang Yu. He proved that when G is a general linear group GL_N, the depth is always preserved by the LLC. And the next result is due to Ganapathy and Varma. They considered quasi-split Sp or SO.

**中文**  让我来介绍它们。第一个是余九刚（Jiu-Kang Yu）的结果。他证明了当 G 是一般线性群 GL_N 时，深度总是被 LLC 保持。下一个结果属于 Ganapathy 和 Varma。他们考虑了拟分裂的 Sp 或 SO。

## b013 · [t=00:15:22]–[t=00:16:50]

**ASR 原始（未校）**  And they proved for these groups, under the assumption that the residual characteristic p is large enough, the depth of representation can be bounded by its corresponding L-parameter. So they gave a partial answer to that depth-preserving problem. And today's my result is a slight enhancement of their result. Okay, I explain my main result. In this result, we consider quasi-split classical groups and assume the residual characteristic p is greater than two times size of G. Here, the size of G means the size as matrices, so for example, in the case of SO plus one,

**English（轻校）**  And they proved that for these groups, under the assumption that the residual characteristic p is large enough, the depth of a representation can be bounded by that of its corresponding L-parameter. So they gave a partial answer to this depth-preserving problem. And today's result of mine is a slight enhancement of their result. Okay, let me explain my main result. In this result, we consider quasi-split classical groups and assume the residual characteristic p is greater than two times the size of G. Here, the size of G means the size as matrices, so for example, in the case of SO_{2n+1},

**中文**  他们证明了，对这些群，在剩余特征 p 足够大的假设下，表示的深度可以被其对应 L-参数的深度所界住。所以他们给了这个深度保持问题一个部分回答。而我今天的结果是对他们结果的一个轻微加强。好，我来解释我的主要结果。在这个结果中，我们考虑拟分裂经典群，并假设剩余特征 p 大于 G 的大小的两倍。这里 G 的大小指的是它作为矩阵的大小，例如在 SO_{2n+1} 的情形，

## b014 · [t=00:16:50]–[t=00:17:59]

**ASR 原始（未校）**  So then, this condition is that p is greater than two times two n plus one. Actually, this is the same condition as that of Ganapathy and Verma, and in fact, in their paper, this condition was not explicated, so I completed it explicitly, but this is an assumption for my result, and the consequence is the following. Then, the max of depth In our L-packet is equal to the depth of corresponding L-parameter. In other words, at least one member of L-packet attains the equality of Ganapathy and Verma. And moreover, when J is a unitary group, we can show the constancy of depth in L-packets. So in this case, we can show that d-pi is equal to d-phi.

**English（轻校）**  So then, this condition is that p is greater than two times two n plus one. Actually, this is the same condition as that of Ganapathy and Varma, and in fact, in their paper, this condition was not made explicit, so I made it explicit; but this is an assumption for my result, and the consequence is the following. Then, the maximum of the depth in our L-packet is equal to the depth of the corresponding L-parameter. In other words, at least one member of the L-packet attains the equality of Ganapathy and Varma. And moreover, when G is a unitary group, we can show the constancy of depth in L-packets. So in this case, we can show that d(π) is equal to d(φ)

**中文**  那么这个条件就是 p 大于二乘以二 n 加一。实际上，这与 Ganapathy 和 Varma 的条件相同；事实上，在他们的论文中这个条件没有被明确写出，所以我把它明确化了；但这是我结果的一个假设，其结论如下。那么，我们的 L-包中深度的最大值等于对应 L-参数的深度。换句话说，L-包中至少有一个成员达到 Ganapathy 和 Varma 的不等式取等的程度。而且，当 G 是酉群时，我们可以证明 L-包中深度的常值性。所以在这个情形，我们可以证明 d(π) 等于 d(φ)

## b015 · [t=00:17:59]–[t=00:19:16]

**ASR 原始（未校）**  For every member of L-packet. So the depth preservation of LLC for unitary groups is completely true under this assumption. And in the rest of my talk, I want to explain the outline of the proof of this result. But before it, I want to reformulate our problem and this result by using the theory of endoscopy. Namely, by using the theory of endoscopy, we can reduce this to a problem of endoscopic lifting. So, we consider a reformulation by endoscopy. Here, please recall again that L-parameter is a homomorphism from Weil-Deligne group to G-hat right-times Weil group.

**English（轻校）**  for every member of the L-packet. So the depth preservation of the LLC for unitary groups is completely true under this assumption. And in the rest of my talk, I want to explain the outline of the proof of this result. But before that, I want to reformulate our problem and this result by using the theory of endoscopy. Namely, by using the theory of endoscopy, we can reduce this to a problem of endoscopic lifting. So let us consider a reformulation by endoscopy. Here, please recall again that an L-parameter is a homomorphism from the Weil–Deligne group to Ĝ ⋊ W_F, G-hat rtimes the Weil group.

**中文**  对该 L-包的每个成员都成立。所以在酉群的情形，在这个假设下，LLC 的深度保持性完全成立。在报告余下的时间里，我想解释这个结果证明的梗概。但在此之前，我想利用内视理论重新表述我们的问题和这个结果。也就是说，利用内视理论，我们可以把它归约为一个内视提升的问题。那么，我们来考虑用内视的重新表述。这里请再次回忆，L-参数是从 Weil–Deligne 群到 G-hat 右乘 Weil 群，也就是 Ĝ ⋊ W_F 的同态。

## b016 · [t=00:19:17]–[t=00:20:34]

**ASR 原始（未校）**  And in the setting of our program, we are considering such an L-parameter and corresponding L-packet. And the key observation here is that because G is a classical group, we have a natural representation of G-hat into some GLN. So by considering a standard representation, We can regard this L group of G as a subgroup of As a subgroup of the L-group for some GLN. For example, in the case of SO2N plus one, then G hat is given by SP2N, 2NC. So in this case, the size of GLN is given by 2N. So in particular, by composing this embedding to our original L-parameter,

**English（轻校）**  And in the setting of our program, we are considering such an L-parameter and the corresponding L-packet. And the key observation here is that because G is a classical group, we have a natural representation of Ĝ into some GL_N. So by considering a standard representation, we can regard this L-group of G as a subgroup of the L-group for some GL_N. For example, in the case of SO_{2n+1}, Ĝ is given by Sp_{2n}(C). So in this case, the size of GL_N is given by 2n. So in particular, by composing this embedding with our original L-parameter,

**中文**  而在我们的纲领的框架下，我们考虑这样的一个 L-参数以及相应的 L-包。这里的关键观察是：由于 G 是经典群，我们有一个从 Ĝ 到某个 GL_N 的自然表示。所以通过考虑标准表示，我们可以把 G 的这个 L-群看作某个 GL_N 的 L-群的子群。例如，在 SO_{2n+1} 的情形，Ĝ 由 Sp_{2n}(C) 给出。那么在这个情形，GL_N 的大小为 2n。所以特别地，通过把这个嵌入与我们的原 L-参数作复合，

## b017 · [t=00:20:34]–[t=00:21:38]

**ASR 原始（未校）**  We can get L-parameter for GLN. And moreover, by considering LLC for GLN, we can get representation of GLN. And this representation is called the endoscopic lift of this L-packet. Okay. And there are two very important observations in this picture. The first one is by the definition of depth for L-parameters, this operation composing the L-embedding doesn't change the depth of L-parameters. And the second observation is by a result of Yu, the depth preservation for GLN, this depth of this endoscopic lift is equal to the depth of phi.

**English（轻校）**  we can get an L-parameter for GL_N. And moreover, by considering the LLC for GL_N, we can get a representation of GL_N. And this representation is called the endoscopic lift of this L-packet. Okay. And there are two very important observations in this picture. The first one is: by the definition of depth for L-parameters, this operation of composing with the L-embedding doesn't change the depth of L-parameters. And the second observation is: by a result of Yu, the depth preservation for GL_N, the depth of this endoscopic lift is equal to the depth of φ.

**中文**  我们就能得到 GL_N 的一个 L-参数。而且，通过考虑 GL_N 的 LLC，我们可以得到一个 GL_N 的表示。这个表示称为这个 L-包的内视提升。好。在这幅图景中有两个非常重要的观察。第一个是：由 L-参数深度的定义，与 L-嵌入复合这个操作不改变 L-参数的深度。第二个观察是：由 Yu 的结果，即 GL_N 的深度保持性，这个内视提升的深度等于 φ 的深度。

## b018 · [t=00:21:38]–[t=00:22:24]

**ASR 原始（未校）**  So our original purpose is to compare the depth of this L-packet to the depth of this L-parameter, but now it's reduced to comparing the depth of this L-packet and the depth of its endoscopic lift. So now our problem is, thanks to the theorem of Yu, reduced to a comparison of d-pi to its endoscopic lift.

**English（轻校）**  So our original purpose is to compare the depth of this L-packet to the depth of this L-parameter, but now it's reduced to comparing the depth of this L-packet and the depth of its endoscopic lift. So now our problem is, thanks to the theorem of Yu, reduced to a comparison of d(π) to that of its endoscopic lift.

**中文**  所以我们最初的目标是比较这个 L-包的深度与这个 L-参数的深度，但现在它归结为比较这个 L-包的深度与其内视提升的深度。所以现在，多亏了 Yu 的定理，我们的问题归结为把 d(π) 与其内视提升的深度作比较。

## b019 · [t=00:22:30]–[t=00:24:03]

**ASR 原始（未校）**  So then, let's consider how to compare them. So I think, as explained in the talk of Professor Witek Gan, this operation, endoscopic lift, can be characterized by so-called endoscopic character identity. So we investigate the character identity. So the endoscopic lift is characterized By the endoscopic character identity. So next, let's recall it. About here, for the character identity, we have to assume that our L-parameter is tempered. Actually, so this is a harmless assumption for our problem because the LLC is compatible with taking Langlands quotient and also the invariant depth is.

**English（轻校）**  So then, let's consider how to compare them. So I think, as explained in the talk of Professor Wee Teck Gan, this operation, endoscopic lift, can be characterized by the so-called endoscopic character relation. So we investigate the character relation. So the endoscopic lift is characterized by the endoscopic character relation. So next, let's recall it. Here, for the character relation, we have to assume that our L-parameter is tempered. Actually, so this is a harmless assumption for our problem because the LLC is compatible with taking the Langlands quotient and also the invariant depth is

**中文**  那么，让我们考虑如何比较它们。我想，正如 Wee Teck Gan 教授在报告中解释的，内视提升这个操作可以由所谓的内视特征关系来刻画。所以我们来研究这个特征关系。也就是说，内视提升由内视特征关系所刻画。接下来让我们回顾它。这里，对于特征关系，我们必须假设我们的 L-参数是缓增的。实际上，这对我们的问题是一个无害的假设，因为 LLC 与取 Langlands 商是相容的，而且不变量深度也在

## b020 · [t=00:24:03]–[t=00:25:15]

**ASR 原始（未校）**  Preserved by taking Langlands quotient and parahoric induction. So this is a harmless assumption. And anyway, so for, under this assumption, the character identity is given by the following. First, we consider a test function on GLN and its transfer, transfer to G. I think the notion of transfer was well explained in Tony's talk, and it's characterized by the notion of matching orbital integrals. But anyway, so for such pair of functions, the one side of character identity is given by the twisted character of the endoscopic lift. So here, tilde means a twist at F, and the other side is the sum over

**English（轻校）**  preserved by taking the Langlands quotient and parabolic induction. So this is a harmless assumption. And anyway, under this assumption, the character relation is given by the following. First, we consider a test function on GL_N and its transfer, transfer to G. I think the notion of transfer was well explained in Tony's talk, and it's characterized by the notion of matching orbital integrals. But anyway, so for such a pair of functions, one side of the character relation is given by the twisted character of the endoscopic lift. So here, the tilde means a twist at F, and the other side is the sum over

**中文**  取 Langlands 商与抛物诱导下保持。所以这是一个无害的假设。不管怎样，在这个假设下，特征关系如下给出。首先，我们考虑 GL_N 上的一个测试函数及其到 G 的转移（transfer）。我想转移的概念在 Tony 的报告中已经得到很好的解释，它由匹配轨道积分的概念所刻画。但不管怎样，对于这样一对函数，特征关系的一边由内视提升的扭曲特征给出。这里，波浪号（tilde）表示在 F 处的扭曲〔?〕，而另一边是求和，

## b021 · [t=00:25:16]–[t=00:27:08]

**ASR 原始（未校）**  Our L-packet of the character at the transferred function. This is a character identity. And I think here I should note that in this endoscopic side, this is given by just a sum without any sign because we are considering tempered L-packet. So I think this is a specialty of L-packet among packets. And the important point is The operation of endoscopic lift can be characterized by this equality because every representation can be determined uniquely by its character. So the slogan here is characters tell all. So our basic strategy is First, to rephrase the notion of depth as a property of character, and second, compare them by using this equality. It's a basic strategy. Okay, now, I want to explain the outline of proof. The proof consists of two parts. In the first part, we will show the converse inequality of Ganapathy-Varman's result. So, in the first part, we show

**English（轻校）**  our L-packet of the character at the transferred function. This is a character relation. And I think here I should note that on this endoscopic side, this is given by just a sum without any sign because we are considering a tempered L-packet. So I think this is a specialty of L-packets among packets. And the important point is that the operation of endoscopic lift can be characterized by this equality because every representation can be determined uniquely by its character. So the slogan here is: characters tell all. So our basic strategy is, first, to rephrase the notion of depth as a property of characters, and second, compare them by using this equality. That's the basic strategy. Okay, now I want to explain the outline of the proof. The proof consists of two parts. In the first part, we will show the converse inequality of Ganapathy–Varma's result. So, in the first part, we show

**中文**  遍历我们的 L-包、在被转移函数处的特征之和。这就是特征关系。这里我想指出，在内视这一侧，它只是一个不带任何符号的和，因为我们考虑的是缓增 L-包。我认为这是 L-包在所有包中的特殊之处。重要的一点是，内视提升这个操作可以由这个等式来刻画，因为每个表示都可由其特征唯一决定。所以这里的口号是：特征道尽一切（characters tell all）。因此我们的基本策略是：第一，把深度的概念重新表述为特征的一个性质；第二，利用这个等式来比较它们。这是基本策略。好，现在我想解释证明的梗概。证明分两部分。在第一部分，我们将证明 Ganapathy–Varma 结果的逆不等式。所以在第一部分，我们证明

## b022 · [t=00:27:08]–[t=00:29:01]

**ASR 原始（未校）**  That's the max of depth of representations in our L-packet can be bounded below by the depth of its endoscopic lift. And so by combining it with the result of Ganapathy and Burma, of course we can make this inequality to be the equality. And in the second part, we consider the case of unitary group. For unitary groups, in the second part we will show the depth, minimum of the depth in our packet can be, also this can be bounded below by the depth of endoscopic lift. If we can show this, because we know the equality of these invariants in the step one, so, So then the max of depth can be bounded above by the minimum of depth, so the constancy immediately falls from this equality. Okay, so let's first consider the proof of first step. The idea of the first step is to transfer the radius of character expansions.

**English（轻校）**  that the maximum of the depths of representations in our L-packet can be bounded below by the depth of its endoscopic lift. And so by combining it with the result of Ganapathy and Varma, of course we can turn this inequality into an equality. And in the second part, we consider the case of a unitary group. For unitary groups, in the second part we will show that the minimum of the depths in our packet can also be bounded below by the depth of the endoscopic lift. If we can show this, because we know the equality of these invariants from step one, so then the maximum of depth can be bounded above by the minimum of depth, so the constancy immediately follows from this equality. Okay, so let's first consider the proof of the first step. The idea of the first step is to transfer the radius of character expansions.

**中文**  我们的 L-包中表示深度的最大值可以被其内视提升的深度从下方界住。再结合 Ganapathy 和 Varma 的结果，我们当然就可以把这个不等式变成等式。而在第二部分，我们考虑酉群的情形。对酉群，在第二部分我们将证明，我们包中深度的最小值也可以被内视提升的深度从下方界住。如果我们能证明这一点，因为由第一步我们已经知道这些不变量相等，那么深度的最大值就被最小值从上方界住，于是常值性立即由这个等式推出。好，那么我们先考虑第一步的证明。第一步的想法是转移特征展开的半径。

## b023 · [t=00:29:07]–[t=00:30:25]

**ASR 原始（未校）**  Okay, so let me explain what the character expansion is. So, in general, it's very difficult to compute the characters of representations. However, if we focus on some small neighborhood of the origin of our p-adic group, then the behavior of the character can be very described. It is a character expansion established by Harish-Chandra and DeBacker. And to be more precise, For non-negative real number R, we define GR plus to be the union of every R plus filtration of parahoric subgroups. Then the last statement of the character expansion is as follows. We consider the restriction of distribution character to the set of functions

**English（轻校）**  Okay, so let me explain what the character expansion is. So, in general, it's very difficult to compute the characters of representations. However, if we focus on some small neighborhood of the origin of our p-adic group, then the behavior of the character can be very well described. It is a character expansion established by Harish-Chandra and DeBacker. And to be more precise: for a non-negative real number r, we define G_{r^+} to be the union of every r^+-filtration of parahoric subgroups. Then the last statement of the character expansion is as follows. We consider the restriction of the distribution character to the set of functions

**中文**  好，让我解释什么是特征展开。一般来说，表示的特征是非常难以计算的。然而，如果我们聚焦于 p 进群的单位元附近的某个小邻域，那么特征的行为可以被很好地描述。这就是由 Harish-Chandra 和 DeBacker 建立的特征展开。更精确地说：对非负实数 r，我们定义 G_{r^+} 为所有 parahoric 子群的 r^+-滤过的并。那么特征展开的最后一条陈述如下。我们考虑分布特征到如下函数集合上的限制：

## b024 · [t=00:30:26]–[t=00:31:49]

**ASR 原始（未校）**  Supported on G depth pi plus. Then, this can be written as C linear combination of Fourier transforms of new potent orbital integrals on the real algebra of G. I think Harish-Chandra showed that we have such an expansion on sufficiently small neighborhood of the region. And then DeBacker determined the size of, DeBacker related the size of such small neighborhood to the depth of representation. And this is a result of Harish-Chandra and DeBacker. And as another

**English（轻校）**  supported on G_{d(π)^+}. Then this can be written as a C-linear combination of Fourier transforms of nilpotent orbital integrals on the Lie algebra of G. I think Harish-Chandra showed that we have such an expansion on a sufficiently small neighborhood of the origin. And then DeBacker determined the size of — DeBacker related the size of such a small neighborhood to the depth of the representation. And this is a result of Harish-Chandra and DeBacker. And as another

**中文**  支集落在 G_{d(π)^+} 上的函数。那么它可以写成 G 的李代数上幂零轨道积分的 Fourier 变换的 C-线性组合。我想 Harish-Chandra 证明了在原点的一个充分小的邻域上我们有这样的展开。然后 DeBacker 确定了——DeBacker 把这种小邻域的大小与表示的深度联系了起来。这是 Harish-Chandra 和 DeBacker 的结果。而作为另一个

## b025 · [t=00:31:49]–[t=00:33:01]

**ASR 原始（未校）**  Very important in nature. Actually, we have the converse of this statement. The converse means if this distribution character has such an expansion on cc infinity gr plus for some r, if this has such an expansion, then we can show that the depth of pi is not greater than r. So in other words, the depth of representation is optimal, gives the optimal radius for this character expansion. I think this is a result of Ganapathy and Burma. And this property played a very important role in their proof of their inequality. You mean this property?

**English（轻校）**  very important result. Actually, we have the converse of this statement. The converse means: if this distribution character has such an expansion on C_c^∞(G_{r^+}) for some r — if it has such an expansion — then we can show that the depth of π is not greater than r. So in other words, the depth of the representation is optimal; it gives the optimal radius for this character expansion. I think this is a result of Ganapathy and Varma. And this property played a very important role in their proof of their inequality. You mean this property?

**中文**  非常重要的结果。事实上，我们有这个陈述的逆命题。逆命题的意思是：如果这个分布特征对某个 r 在 C_c^∞(G_{r^+}) 上有这样的展开——如果它有这样一个展开——那么我们可以证明 π 的深度不大于 r。换句话说，表示的深度是最优的，它给出了这个特征展开的最优半径。我认为这是 Ganapathy 和 Varma 的结果。这个性质在他们证明其不等式中起了非常重要的作用。你是指这个性质吗？

## b026 · [t=00:33:05]–[t=00:34:00]

**ASR 原始（未校）**  Actually, I don't know because in the proof of DeBacker, he used the assumption of residual characteristic very crucially because he used the Jacobson-Morosov theorem for Re-algebras over finite fields. And I think Jakobson-Morzov theorem has an counter example for small residual characteristic. But I don't know whether the Jakobson-Morzov theorem for such finite re-algebras is needed for the proof of this theorem, so I don't know actually. And our aim is to combine this theory with the character identity.

**English（轻校）**  Actually, I don't know, because in the proof of DeBacker, he used the assumption on the residual characteristic very crucially, because he used the Jacobson–Morozov theorem for Lie algebras over finite fields. And I think the Jacobson–Morozov theorem has a counterexample for small residual characteristic. But I don't know whether the Jacobson–Morozov theorem for such finite Lie algebras is needed for the proof of this theorem, so I don't know actually. And our aim is to combine this theory with the character relation.

**中文**  实际上，我不知道，因为在 DeBacker 的证明中，他非常关键地使用了剩余特征的假设，因为他使用了有限域上 Lie 代数的 Jacobson–Morozov 定理。而且我认为 Jacobson–Morozov 定理在剩余特征较小时有反例。但我不知道对于这类有限 Lie 代数，Jacobson–Morozov 定理是否是证明这个定理所必需的，所以我实际上并不知道。而我们的目标是把这一理论与特征关系结合起来。

## b027 · [t=00:34:00]–[t=00:35:26]

**ASR 原始（未校）**  So, I think it's very natural to ask whether a twisted version of this theory exists or not. Actually, a twisted version of this theory exists. Precisely, we can expand the twisted character on cc-infinity, g, depth, pi, pi-plus. This is our result of Adler and Coleman. And also we can show the optimality of D pi phi plus as a radius of this character expansion. We can show the optimality D pi phi plus. We can show this by just imitating the argument of Ganapathy and Verma. So we can show this by twisting Ganapathy-Verma's argument.

**English（轻校）**  So, I think it's very natural to ask whether a twisted version of this theory exists or not. Actually, a twisted version of this theory exists. Precisely, we can expand the twisted character on C_c^∞(G_{d(π)^+}) [?]. This is a result of Adler and Coleman [?]. And also we can show the optimality of d(π_φ)^+ as a radius of this character expansion. We can show the optimality of d(π_φ)^+. We can show this by just imitating the argument of Ganapathy and Varma. So we can show this by twisting Ganapathy–Varma's argument.

**中文**  所以，我认为很自然地要问：这个理论是否有扭曲（twisted）的版本？事实上，这个理论确实有扭曲版本。确切地说，我们可以在 C_c^∞(G_{d(π)^+})〔?〕上展开扭曲特征。这是 Adler 和 Coleman〔?〕的结果。而且我们还能证明 d(π_φ)^+ 作为这个特征展开半径的最优性。我们可以证明 d(π_φ)^+ 的最优性。我们可以通过模仿 Ganapathy 和 Varma 的论证来证明这一点。所以我们可以通过“扭曲”Ganapathy–Varma 的论证来证明它。

## b028 · [t=00:35:31]–[t=00:36:19]

**ASR 原始（未校）**  So by putting all of these together, we can complete the first step as follows. So first, let R be the maximum of depth of representations in our packet. Then, by the theorem of Harish-Chandra and DeBacker, we have an expansion of this distribution character, I'm sorry, we can expand the sum of distribution characters.

**English（轻校）**  So by putting all of these together, we can complete the first step as follows. So first, let R be the maximum of the depths of representations in our packet. Then, by the theorem of Harish-Chandra and DeBacker, we have an expansion of this distribution character — I'm sorry, we can expand the sum of distribution characters.

**中文**  那么把所有这些放在一起，我们可以如下完成第一步。首先，令 R 为我们包中表示深度的最大值。那么由 Harish-Chandra 和 DeBacker 的定理，我们有这个分布特征的一个展开——抱歉，我们可以展开分布特征之和。

## b029 · [t=00:36:31]–[t=00:37:36]

**ASR 原始（未校）**  So here, in order to combine it with the character identity, we have to consider an expansion of the sum. So to expand the sum, we have to choose the smallest neighborhood of the origin. So it is why the maximum depth appears here. And another point is that Actually, we can prove that every test function supported on GLNR plus is transferred to a test function supported on this set. So, by noting it, we can say that the twisted character of the endoscopic rift also has an expansion on CC infinity.

**English（轻校）**  So here, in order to combine it with the character relation, we have to consider an expansion of the sum. So to expand the sum, we have to choose the smallest neighborhood of the origin. So it is why the maximum depth appears here. And another point is that actually, we can prove that every test function supported on (GL_N)_{R^+} is transferred to a test function supported on this set. So, by noting it, we can say that the twisted character of the endoscopic lift also has an expansion on C_c^∞.

**中文**  因此这里，为了把它与特征关系结合起来，我们必须考虑这个和的展开。而为了展开这个和，我们必须选取原点处最小的邻域。这就是为什么最大深度会出现在这里。另一点是，事实上，我们可以证明支集落在 (GL_N)_{R^+} 上的每个测试函数都被转移为支集落在这个集合上的测试函数。所以注意到这一点，我们可以说内视提升的扭曲特征也在 C_c^∞ 上具有展开。

## b030 · [t=00:37:38]–[t=00:39:16]

**ASR 原始（未校）**  Then, by using the optimality of the radius, we can conclude that the depth of pi phi is bounded above pi r. And this completes the proof of the first step. And next, I want to explain the outline of the proof of the second step. And the idea of this Next step is to establish a variant of the fundamental lemma for positive depth direction. So this variant of the fundamental lemma means the following statement. The statement is for every point of the building of G and every depth R, there exists a point of

**English（轻校）**  Then, by using the optimality of the radius, we can conclude that the depth of π_φ is bounded above by R. And this completes the proof of the first step. And next, I want to explain the outline of the proof of the second step. And the idea of this next step is to establish a variant of the fundamental lemma for the positive-depth direction. So this variant of the fundamental lemma means the following statement. The statement is: for every point of the building of G and every depth R, there exists a point of

**中文**  然后，利用半径的最优性，我们可以断定 π_φ 的深度被 R 从上方界住。这就完成了第一步的证明。接下来，我想解释第二步证明的梗概。这下一步的想法，是建立一个关于正深度方向的基本引理变体。这个基本引理的变体指的是下面的陈述：对 G 的建筑的每个点和每个深度 R，存在……

## b031 · [t=00:39:17]–[t=00:40:42]

**ASR 原始（未校）**  The building of GLN such that the characteristic function of GXR plus is a transfer of the characteristic function of GLNYR plus. So let's consider what happens if we admit this statement. So if we can show this, then we consider the character identity for these test functions. So by using the endoscopic character identity, we get the following equality. The twisted character of pi-phi at the characteristic function of g-l-n-y-r-plus is equal to the sum of the characters at

**English（轻校）**  a point of the building of GL_N such that the characteristic function of G_{x,R^+} is a transfer of the characteristic function of (GL_N)_{y,R^+}. So let's consider what happens if we admit this statement. So if we can show this, then we consider the character relation for these test functions. So by using the endoscopic character relation, we get the following equality. The twisted character of π_φ at the characteristic function of (GL_N)_{y,R^+} is equal to the sum of the characters at

**中文**  GL_N 的建筑中的一个点，使得 G_{x,R^+} 的特征函数是 (GL_N)_{y,R^+} 的特征函数的转移。那么让我们考虑，如果我们承认这个陈述，会发生什么。所以如果我们能证明这一点，那么我们对这些测试函数考虑特征关系。于是利用内视特征关系，我们得到如下等式：π_φ 的扭曲特征在 (GL_N)_{y,R^+} 的特征函数处的值，等于诸特征在

## b032 · [t=00:40:42]–[t=00:42:00]

**ASR 原始（未校）**  This function. And here, the key point is we can compute this character very explicitly. In fact, this is equal to the dimension of GXR plus fixed vectors in pi. Maybe we have to multiply the volume of GXR plus, but basically, this is written by this dimension. We can check this equality easily because this test function acts on pi as a projector to this space, so by considering the definition of distribution characters, we can show this easily. So by noting this, we can prove the second step. Let's take R to be the minimum of depth of representations in our packet.

**English（轻校）**  this function. And here, the key point is that we can compute this character very explicitly. In fact, this is equal to the dimension of the G_{x,R^+}-fixed vectors in π. Maybe we have to multiply by the volume of G_{x,R^+}, but basically, this is written by this dimension. We can check this equality easily because this test function acts on π as a projector to this space, so by considering the definition of distribution characters, we can show this easily. So by noting this, we can prove the second step. Let's take R to be the minimum of the depths of representations in our packet.

**中文**  这个函数处的值。这里的关键点是，我们可以非常明确地计算这个特征。事实上，它等于 π 中被 G_{x,R^+} 固定的向量的维数。也许我们还得乘以 G_{x,R^+} 的体积，但基本上，它就是由这个维数写出的。我们可以很容易地验证这个等式，因为这个测试函数作用在 π 上正是到这个空间的投影算子，所以由分布特征的定义，我们可以容易地证明它。因此注意到这一点，我们就能证明第二步。让我们取 R 为我们包中表示深度的最小值。

## b033 · [t=00:42:01]–[t=00:43:54]

**ASR 原始（未校）**  Then, by the definition of depth and this observation, we can immediately say that the right-hand side of that equality is not zero for some point x. Then, of course, left-hand side is not zero for some point y corresponding to x in that statement. Then, by a similar argument to showing this equality, we can show that the non-vanishing of the twisted character implies that the non-vanishing of this space of fixed vectors. Then, again, by the definition of depth, we can show the depth of pi-phi can be bounded by R. So, If we can show this statement, then we can get that equality by very formal argument. So the most essential part of our proof is this statement. So finally I want to comment on the proof of this step. So let's write star for this statement. And to get that statement, we compute the semisimple descent of test functions.

**English（轻校）**  Then, by the definition of depth and this observation, we can immediately say that the right-hand side of that equality is not zero for some point x. Then, of course, the left-hand side is not zero for some point y corresponding to x in that statement. Then, by a similar argument to that showing this equality, we can show that the non-vanishing of the twisted character implies the non-vanishing of this space of fixed vectors. Then, again, by the definition of depth, we can show that the depth of π_φ can be bounded by R. So, if we can show this statement, then we can get that equality by a very formal argument. So the most essential part of our proof is this statement. So finally I want to comment on the proof of this step. So let's write (∗) for this statement. And to get that statement, we compute the semisimple descent of test functions.

**中文**  那么，由深度的定义和这个观察，我们可以立即说，那个等式的右端对某个点 x 不为零。于是，当然左端对上述陈述中与 x 对应的某个点 y 也不为零。接着，通过与证明这个等式类似的论证，我们可以证明扭曲特征的非零性蕴含这个固定向量空间的非零性。然后再由深度的定义，我们可以证明 π_φ 的深度被 R 界住。所以，如果我们能证明这个陈述，那么通过非常形式化的论证就能得到那个等式。因此我们证明中最本质的部分就是这个陈述。最后，我想评论一下这一步的证明。让我们把这个陈述记作 (∗)。为了得到那个陈述，我们计算测试函数的半单下降。

## b034 · [t=00:43:55]–[t=00:44:49]

**ASR 原始（未校）**  So what is semisimple descent? Please recall that our classical group G is a twisted endoscopic group for the pair of GLN and theta. I think the meaning of theta is explained in Witek's talk, and this is some involution on GLN. So this is a twist of...

**English（轻校）**  So what is semisimple descent? Please recall that our classical group G is a twisted endoscopic group for the pair of GL_N and θ. I think the meaning of θ is explained in Wee Teck Gan's talk [?], and this is some involution on GL_N. So this is a twist of...

**中文**  那么什么是半单下降（semisimple descent）？请回忆，我们的经典群 G 是对于 GL_N 与 θ 这一对的扭曲内视群。我想 θ 的含义在 Wee Teck Gan〔?〕的报告中已经解释过，它是 GL_N 上的某个对合。所以这是……的扭曲

## b035 · [t=00:44:49]–[t=00:46:32]

**ASR 原始（未校）**  The theory of endoscopy. And particularly in our situation, this is given by, explicitly by the composition of transpose inverse and some conjugation by an anti-diagonal matrix. But anyway, G is a twisted endoscopy for these pairs. And please recall that the transfer of test functions gives a correspondence between The test functions on GLN and those of G. And actually, and please also recall that this is characterized by the notion of matching orbital integrals. And in fact, in a similar way to defining the transfer for twisted endoscopy, we can consider a correspondence between GLN and GLN theta. So here, GLN theta means The fixed points of GLN under the involution theta. And this is called the semisimple descent. And the key point here is in contrast to the transfer for twisted endoscopy, it is not so difficult to compute the semisimple descent for test functions. So by a very elementary group theoretical argument, we can compute

**English（轻校）**  the theory of endoscopy. And particularly in our situation, this is given explicitly by the composition of the transpose-inverse and some conjugation by an anti-diagonal matrix. But anyway, G is a twisted endoscopic group for these pairs. And please recall that the transfer of test functions gives a correspondence between the test functions on GL_N and those on G. And actually, please also recall that this is characterized by the notion of matching orbital integrals. And in fact, in a similar way to defining the transfer for twisted endoscopy, we can consider a correspondence between GL_N and GL_N^θ. So here, GL_N^θ means the fixed points of GL_N under the involution θ. And this is called semisimple descent. And the key point here is that, in contrast to the transfer for twisted endoscopy, it is not so difficult to compute semisimple descent for test functions. So by a very elementary group-theoretic argument, we can compute

**中文**  内视理论。特别是在我们的情形，它由转置求逆与某个反对角矩阵的共轭之复合显式给出。但不管怎样，G 是这些对的扭曲内视群。请回忆，测试函数的转移给出 GL_N 上的测试函数与 G 上的测试函数之间的一个对应。而且，还请回忆，这个转移由匹配轨道积分的概念所刻画。事实上，类似于定义扭曲内视的转移，我们可以考虑 GL_N 与 GL_N^θ 之间的一个对应。这里 GL_N^θ 指的是 GL_N 在对合 θ 下的不动点。这称为半单下降。这里的关键点是：与扭曲内视的转移不同，计算测试函数的半单下降并不那么困难。所以通过一个非常初等的群论论证，我们可以计算

## b036 · [t=00:46:32]–[t=00:47:30]

**ASR 原始（未校）**  Semisimple distance of test functions. And in particular, for the characteristic functions of positive depth open compact subgroups, we can describe their distance very explicitly. So, by using such a computation for semisimple distance, our problem A variant of the fundamental lemma can be reduced to a comparison of test functions on G and GLN theta. And here, the speciality of the unitary groups plays a big role. Actually, when G is a unitary group, GLN theta is equal to G itself. And moreover, in this case, semisimple descent is nothing but transfer.

**English（轻校）**  the semisimple descent of test functions. And in particular, for the characteristic functions of positive-depth open compact subgroups, we can describe their descent very explicitly. So, by using such a computation of semisimple descent, our problem — a variant of the fundamental lemma — can be reduced to a comparison of test functions on G and GL_N^θ. And here, the specialty of unitary groups plays a big role. Actually, when G is a unitary group, GL_N^θ is equal to G itself. And moreover, in this case, semisimple descent is nothing but transfer.

**中文**  测试函数的半单下降。特别地，对于正深度的开紧子群的特征函数，我们可以非常显式地描述它们的下降。因此，利用这种半单下降的计算，我们的问题——基本引理的一个变体——可以归约为 G 上的测试函数与 GL_N^θ 上的测试函数的比较。而这里，酉群的特殊性起了很大作用。事实上，当 G 是酉群时，GL_N^θ 等于 G 本身。而且在这个情形，半单下降不是别的，正是转移。

## b037 · [t=00:47:33]–[t=00:48:33]

**ASR 原始（未校）**  So just by doing group theoretic computation of twisted groups, we can get a transfer for characteristic functions of positive depth open compact subgroups. And this completes the proof of second step. So here I should emphasize that we use the great specialty of unitary groups. So for example, in the case of G, The case where G is equal to SO2N plus one, in this case, G hat is given by SP2N. So large N is given by 2N. And in this case, GLN theta is equal to SP2N. So this is different from endoscopic group G.

**English（轻校）**  So just by doing a group-theoretic computation of twisted groups, we can get a transfer for characteristic functions of positive-depth open compact subgroups. And this completes the proof of the second step. So here I should emphasize that we use the great specialty of unitary groups. So for example, in the case where G is equal to SO_{2n+1}, in this case Ĝ is given by Sp_{2n}. So N is given by 2n [?]. And in this case, GL_N^θ is equal to Sp_{2n}. So this is different from the endoscopic group G.

**中文**  所以仅仅通过对扭曲群作群论计算，我们就能得到正深度的开紧子群的特征函数的转移。这就完成了第二步的证明。这里我应该强调，我们使用了酉群的极大的特殊性。例如，在 G 等于 SO_{2n+1} 的情形，此时 Ĝ 由 Sp_{2n} 给出。所以 N 等于 2n〔?〕。而在这个情形，GL_N^θ 等于 Sp_{2n}。所以这与内视群 G 不同。

## b038 · [t=00:48:33]–[t=00:49:28]

**ASR 原始（未校）**  But still, also in this situation, we can compute the semisimple descent for characteristic functions from GLN to SP2N. But it doesn't imply the transfer for characteristic functions so immediately. And I think, so, in this situation, the operation corresponding Operation relating these test functions to these test functions is called the non-standard endoscopic transfer. So in this case, the relation between these two sets is called the non-standard endoscopic transfer.

**English（轻校）**  But still, also in this situation, we can compute the semisimple descent for characteristic functions from GL_N to Sp_{2n}. But it doesn't imply the transfer for characteristic functions so immediately. And I think, so, in this situation, the operation — the operation relating these test functions to these test functions — is called the non-standard endoscopic transfer. So in this case, the relation between these two sets is called the non-standard endoscopic transfer.

**中文**  但仍然，在这种情形下，我们也可以计算从 GL_N 到 Sp_{2n} 的特征函数的半单下降。不过它并不会如此直接地推出特征函数的转移。而且我想，所以在这种情形下，联系这两类测试函数的操作称为非标准内视转移。所以在这个情形，这两个集合之间的关系称为非标准内视转移。

## b039 · [t=00:49:30]–[t=00:50:34]

**ASR 原始（未校）**  And I think the difficulty of describing the non-standard endoscopic transfer is not so different from that for transfer. So in the case of other classical groups, the essential difficulty still remains. But anyway, for unitary groups, we can prove in this way. So the case where G is SO2n, I think we usually take Theta to be the composition of the transpose inverse and the conjugation by anti-diagonal matrices of one minus one, one minus one. So I think in this case, GLM theta is given by sp2n. So in this case, this is not non-standard endoscopy and just a standard endoscopy, but I think it's still difficult to do.

**English（轻校）**  And I think the difficulty of describing the non-standard endoscopic transfer is not so different from that for the transfer. So in the case of other classical groups, the essential difficulty still remains. But anyway, for unitary groups, we can prove in this way. So in the case where G is SO_{2n}, I think we usually take θ to be the composition of the transpose-inverse and the conjugation by anti-diagonal matrices of 1, -1, 1, -1 [?]. So I think in this case, GL_N^θ is given by sp_{2n} [?]. So in this case, this is not non-standard endoscopy and just a standard endoscopy, but I think it's still difficult to do.

**中文**  而且我认为，描述非标准内视转移的困难，与描述转移的困难并没有太大不同。所以在其他经典群的情形，本质的困难仍然存在。但不管怎样，对酉群我们可以用这种方式证明。至于 G 为 SO_{2n} 的情形，我想我们通常取 θ 为转置求逆与由 1、−1、1、−1 构成的反对角矩阵的共轭〔?〕的复合。所以我想在这个情形，GL_N^θ 由 sp_{2n}〔?〕给出。那么在这个情形，这不是非标准内视，而只是标准内视，但我认为做起来仍然很困难。

## b040 · [t=00:50:34]–[t=00:52:00]

**ASR 原始（未校）**  Describe the transfer. And finally, I want to comment on the non-quasi-split cases. Actually, we can show the same result for non-quasi-split classical groups. I want to comment on it. So let's consider the case where G is a non-quasi-split unitary group. And in this case, the local Langlands correspondence This was established by Kaletha, Wingate, Shin, and White. So we can consider the same problem for this group. And actually, we can reduce the problem for non-quasi-split cases up to the quasi-split cases by using the local zeta correspondence. So more precisely, let's consider the following group. So G star, this is a quasi-split.

**English（轻校）**  describing the transfer. And finally, I want to comment on the non-quasi-split cases. Actually, we can show the same result for non-quasi-split classical groups. I want to comment on it. So let's consider the case where G is a non-quasi-split unitary group. And in this case, the local Langlands correspondence was established by Kaletha, Mínguez, Shin, and White [?]. So we can consider the same problem for this group. And actually, we can reduce the problem for non-quasi-split cases to the quasi-split cases by using the local theta correspondence. So more precisely, let's consider the following group. So G^*, this is a quasi-split

**中文**  描述转移。最后，我想谈谈非拟分裂的情形。事实上，对非拟分裂经典群我们也能证明相同的结果。我想就此评论一下。让我们考虑 G 是非拟分裂酉群的情形。在这个情形，局部 Langlands 对应由 Kaletha、Mínguez、Shin 和 White〔?〕建立。所以我们也可以对这个群考虑同样的问题。而事实上，我们可以利用局部 theta 对应，把非拟分裂情形的问题归约到拟分裂情形。更精确地说，让我们考虑下面的群。G^*，它是一个拟分裂的……

## b041 · [t=00:52:01]–[t=00:53:38]

**ASR 原始（未校）**  Unitary group, such that the size of G star is given by the size of G plus one, and attached to the same quadratic extension as for G. Then, the local theta correspondence gives a correspondence between representations for G and G star. So basically, ThetaLift gives a correspondence between these two sets. And the important point here is this ThetaLift has the following two properties. The first one is that the ThetaLift preserves the depth of representations. This is a result of Pan. And the second, the ThetaLift of representations can be

**English（轻校）**  unitary group such that the size of G^* is given by the size of G plus one, and attached to the same quadratic extension as G. Then, the local theta correspondence gives a correspondence between representations of G and those of G^*. So basically, theta lift gives a correspondence between these two sets. And the important point here is that this theta lift has the following two properties. The first one is that the theta lift preserves the depth of representations. This is a result of Pan. And the second: the theta lift of representations can be

**中文**  酉群，使得 G^* 的大小等于 G 的大小加一，并且与 G 附着于同一个二次扩张。那么，局部 theta 对应给出 G 的表示与 G^* 的表示之间的一个对应。所以基本上，theta 提升给出了这两个集合之间的一个对应。这里重要的一点是，这个 theta 提升具有下面的两个性质。第一个是 theta 提升保持表示的深度。这是 Pan 的结果。第二个是，表示的 theta 提升可以

## b042 · [t=00:53:38]–[t=00:55:13]

**ASR 原始（未校）**  Described by using LLC. I think this is a result of Gan and Ichino for this special case, and maybe Atobe-Gan for more general case. So this is a result of Gan-Ichino or Atobe-Gan. So by combining these properties, we can show the depth-preservation form, non-cursive split cases in the following way. So let's consider irreducible smooth representation of G and take its corresponding L-parameter. And let's consider the theta lift of this representation. And moreover, taking its corresponding L-parameter and write theta pi for it. Then, the depth of pi

**English（轻校）**  described by using the LLC. I think this is a result of Gan and Ichino for this special case, and maybe Atobe–Gan for the more general case. So this is a result of Gan–Ichino or Atobe–Gan. So by combining these properties, we can show the depth preservation for non-quasi-split cases in the following way. So let's consider an irreducible smooth representation π of G and take its corresponding L-parameter. And let's consider the theta lift of this representation. And moreover, take its corresponding L-parameter and write θ_π for it [?]. Then, the depth of π

**中文**  利用 LLC 来描述。我想在这个特殊情形这是 Gan 和 Ichino 的结果，而在更一般的情形也许是 Atobe–Gan 的结果。所以这是 Gan–Ichino 或 Atobe–Gan 的结果。那么结合这些性质，我们可以如下证明非拟分裂情形的深度保持性。让我们考虑 G 的一个不可约光滑表示 π，并取它对应的 L-参数。然后考虑这个表示的 theta 提升。而且，取它对应的 L-参数，并把它记作 θ_π〔?〕。那么，π 的深度……

## b043 · [t=00:55:13]–[t=00:56:36]

**ASR 原始（未校）**  This representation is equal to the depth of each theta lift. This is a result of Pan. And the depth of this representation is equal to the depth of theta pi. This is by our result of quasi-split cases. And finally, by using a description of theta lift by LLC, we can show that the depth of theta pi is equal to the depth of phi. So more precisely, I think in this case, the L-parameter of this theta lift can be written as some twist, quadratic twist of this L-parameter and quadratic character. So in particular, we can say that the depth of this parameter is equal to zeta of phi. And this completes the proof. Okay, that's all. I stop here. Thank you very much.

**English（轻校）**  this representation is equal to the depth of its theta lift. This is a result of Pan. And the depth of this representation is equal to the depth of θ_π. This is by our result on the quasi-split cases. And finally, by using a description of the theta lift by the LLC, we can show that the depth of θ_π is equal to the depth of φ. So more precisely, I think in this case, the L-parameter of this theta lift can be written as some twist — a quadratic twist of this L-parameter by a quadratic character. So in particular, we can say that the depth of this parameter is equal to the depth of φ [?]. And this completes the proof. Okay, that's all. I stop here. Thank you very much.

**中文**  这个表示的深度等于其 theta 提升的深度。这是 Pan 的结果。而这个表示的深度等于 θ_π 的深度。这是由我们关于拟分裂情形的结果。最后，利用 LLC 对 theta 提升的描述，我们可以证明 θ_π 的深度等于 φ 的深度。更精确地说，我想在这个情形，这个 theta 提升的 L-参数可以写成某个扭曲，即这个 L-参数被一个二次特征标作二次扭曲。所以特别地，我们可以说这个参数的深度等于 φ 的深度〔?〕。这就完成了证明。好，就讲到这里。我在这里停下。非常感谢大家。

## b044 · [t=00:56:37]–[t=00:57:24]

**ASR 原始（未校）**  Yes, yes, yes. Yes, exactly, but I haven't computed yet. I'm sorry? I have no idea because I haven't considered it. Ah, yes, yes.

**English（轻校）**  Yes, yes, yes. Yes, exactly, but I haven't computed yet. I'm sorry? I have no idea because I haven't considered it. Ah, yes, yes.

**中文**  是的，是的，是的。对，正是这样，但我还没有算过。抱歉，您说什么？我不知道，因为我还没有考虑过这个问题。啊，是的，是的。

## b045 · [t=00:57:24]–[t=00:58:16]

**ASR 原始（未校）**  It is used in the DeBacker's result. And, yes. So, I explicate it. Yeah, yeah, yeah. And in the computation of semisimple descent, that assumption is not needed. I think just the oddness of p is enough for that computation. Yes? Yes? Yes. I think...

**English（轻校）**  It is used in DeBacker's result. And, yes. So I made it explicit. Yeah, yeah, yeah. And in the computation of semisimple descent, that assumption is not needed. I think just the oddness of p is enough for that computation. Yes? Yes? Yes. I think...

**中文**  它在 DeBacker 的结果中用到了。嗯，是的。所以我把它明确写了出来。对，对，对。而在半单下降的计算中，那个假设是不需要的。我想，仅 p 为奇数就足以进行那个计算。是吧？是的？是的。我想……

## b046 · [t=00:58:22]–[t=00:59:14]

**ASR 原始（未校）**  I think the semisimple descent gives equality of usual orbital integrals, so I think it's finer than stable orbital integrals. But I think maybe another point is we focus on the test functions supported on positive depth part. Yeah, so, yeah, yeah, yeah. Yes?

**English（轻校）**  I think the semisimple descent gives equality of usual orbital integrals, so I think it's finer than stable orbital integrals. But I think maybe another point is we focus on the test functions supported on positive depth part. Yeah, so, yeah, yeah, yeah. Yes?

**中文**  我认为半单下降给出的是通常轨道积分的相等性，所以我认为它比稳定轨道积分更精细。但我想也许另一点是，我们聚焦于支集落在正深度部分的测试函数。对，嗯，对，对，对。是吧？

## b047 · [t=00:59:14]–[t=01:00:32]

**ASR 原始（未校）**  I'm sorry. Yes. So the depth of representation can be understood as a size of radius of character expansions. Yes, yes, yeah, yeah, yes, yes. Yeah, yeah, yeah. Yes, so, in fact, in the paper of Reeder and Yu, there is a counterexample for depth preservation. I think it is, the group of the counterexample is SUPQP, and they constructed a counterexample by using a simple supercuspidal representation. So I think this problem is,

**English（轻校）**  I'm sorry. Yes. So the depth of a representation can be understood as a size of the radius of character expansions. Yes, yes, yeah, yeah, yes, yes. Yeah, yeah, yeah. Yes, so, in fact, in the paper of Reeder and Yu, there is a counterexample for depth preservation. I think it is, the group of the counterexample is SUPQP [?], and they constructed a counterexample by using a simple supercuspidal representation. So I think this problem is,

**中文**  抱歉。是的。所以表示的深度可以理解为特征展开半径的大小。对，对，是，是，对，对。对，对，对。是的，所以事实上，在 Reeder 和 Yu 的论文中，有一个关于深度保持性的反例。我想，反例所在的群是 SUPQP〔? 听写不清〕，他们用一个简单超尖点表示构造了反例。所以我认为这个问题……

## b048 · [t=01:00:32]–[t=01:00:40]

**ASR 原始（未校）**  Depends on P, but also heavily depends on the type of groups. So, yes.

**English（轻校）**  depends on p, but also heavily depends on the type of groups. So, yes.

**中文**  取决于 p，但也严重依赖于群的类型。所以，是的。

