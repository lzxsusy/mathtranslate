# VLN-016 · 英中对照语料（三层：raw / en / zh）

> 讲者：Binyong Sun；题名：Low degree cohomologies of congruence groups。质量等级 B（可用待校）：`en_raw` 是未改的 Whisper large-v3 输出；`en` 是据上下文与公开材料的透明轻校，不是逐句回听稿；`zh` 是逐块中译。

> 机器可读唯一底稿：`VLN-016_en_zh.jsonl`。

## b001 · [t=00:00:01]–[t=00:01:07]

**ASR 原始（未校）**  Thank you. It's always a great pleasure to come to NUS to see so many of the friends and new friends. Today I will talk something about low-degree homologies of congruence groups. This is a joint work with my supervisor, Jesu Lee. She's his supervisor. The talk has seven parts. First, I will... Say something about cohomologies of arithmetic manifolds and state the main result. Then in the second part, in the third part, I will recall the basic theory of continuous cohomologies and the smooth cohomologies of representational Lie group. Then I will state a key local result. Then I will recall some important results of Franke.

**English（轻校）**  Thank you. It's always a great pleasure to come to NUS to see so many of the friends and new friends. Today I will talk something about low-degree cohomologies of congruence groups. This is a joint work with my supervisor, Jian-Shu Li. He's my supervisor. The talk has seven parts. First, I will... say something about cohomologies of arithmetic manifolds and state the main result. Then in the second part, in the third part, I will recall the basic theory of continuous cohomologies and the smooth cohomologies of representations of a Lie group. Then I will state a key local result. Then I will recall some important results of Franke.

**中文**  谢谢。能来 NUS（新加坡国立大学）见到这么多老朋友和新朋友，总是非常高兴。今天我要讲一些关于同余群低次上同调的内容。这是与我的导师 Jian-Shu Li 的合作工作。他是我的导师。报告分为七个部分。首先，我会讲一些关于算术流形上同调的内容，并陈述主要结果。然后在第二部分、第三部分，我会回顾李群表示的连续上同调与光滑上同调的基本理论。接着我会陈述一个关键的局部结果。然后我会回顾 Franke 的一些重要结果。

## b002 · [t=00:01:07]–[t=00:02:06]

**ASR 原始（未校）**  about filtrations on automorphic forms. Finally, I will say a few words on the proof of the main theorem, which will reduce to the local theorem, the local result. So this is your setting, G is a real reductive group, K is a maximal compact subgroup, and fix the lattice. So lattice means gamma is a... A discursive group of G and G mod gamma invent a measure of finite total volume. Then we are interested in the group cohomology of the trivial repetition, for example, of gamma. This is a topological interpolation.

**English（轻校）**  about filtrations on automorphic forms. Finally, I will say a few words on the proof of the main theorem, which will reduce to the local theorem, the local result. So this is your setting: G is a real reductive group, K is a maximal compact subgroup, and Γ is a lattice. So lattice means Γ is a discrete subgroup of G and G mod Γ has a measure of finite total volume. Then we are interested in the group cohomology of the trivial representation, for example, of Γ. This is a topological interpretation.

**中文**  接着是自守形式上的滤过。最后，我会用几句话谈谈主要定理的证明，它将归约到局部定理、局部结果。那么，这就是设定：G 是实约化群，K 是极大紧子群，Γ 是一个格。格的意思是，Γ 是 G 的离散子群，并且 G 模 Γ 具有有限总测度的测度。然后我们关心 Γ 的平凡表示——举例来说——的群上同调。这是一个拓扑解释。

## b003 · [t=00:02:06]–[t=00:02:58]

**ASR 原始（未校）**  So we can consider this topological space, K model gamma, and consider this shift, this shift C, underlying C, this shift on this topological space, which is defined by this. So they are just some locally constant functions. When gamma is torsion-free, this is just The constant shift. When Gadman is torsion-free, this manifold, this is just the usual cohomology of the topological manifold. So we are interested in calculating this cohomology space. In general, this is too hard.

**English（轻校）**  So we can consider this topological space, Γ∖G/K, and consider this sheaf, this sheaf C, underlying C, this sheaf on this topological space, which is defined by this. So they are just some locally constant functions. When Γ is torsion-free, this is just the constant sheaf. When [?Γ∖G] is torsion-free, this manifold, this is just the usual cohomology of the topological manifold. So we are interested in calculating this cohomology space. In general, this is too hard.

**中文**  所以我们可以考虑这个拓扑空间 Γ∖G/K，并考虑这个层——这个层 C，底层的 C——这个拓扑空间上的层，它的定义正是这样。它们只是一些局部常值函数。当 Γ 无挠时，这就是常值层。当〔?Γ∖G〕无挠时，这个流形，这就是该拓扑流形的通常上同调。所以我们关心的是计算这个上同调空间。一般说来，这太难了。

## b004 · [t=00:03:00]–[t=00:03:53]

**ASR 原始（未校）**  More generally, we fix an irreducible finite dimensional representation of G. I'll call it F. We can consider this cohomological space with coefficient system F. Similarly, this guy equals shift cohomological. We want to understand this cohomological space. Such a problem is interesting in topology and has many important applications in arithmetic. This is important for arithmetic. That is canonical linear map from this space. This is fixed point space of gamma in F.

**English（轻校）**  More generally, we fix an irreducible finite-dimensional representation of G. I'll call it F. We can consider this cohomology space with coefficient system F. Similarly, this guy equals sheaf cohomology. We want to understand this cohomology space. Such a problem is interesting in topology and has many important applications in arithmetic. This is important for arithmetic. There is a canonical linear map from this space. This is the fixed-point space of Γ in F.

**中文**  更一般地，我们固定 G 的一个不可约有限维表示，我把它叫作 F。我们可以考虑以 F 为系数系统的这个上同调空间。类似地，这个对象等于层上同调。我们想理解这个上同调空间。这样的问题在拓扑学中有趣，在算术中有许多重要应用。这对算术很重要。存在一个从这个空间出发的典范线性映射。这是 F 中 Γ 的不动点空间。

## b005 · [t=00:03:54]–[t=00:04:50]

**ASR 原始（未校）**  And this is continuous cohomology. I will explain the precise definition of continuous cohomology later. But here, just to remind you, in this case, it's easy to describe. This just equals the dual space of this wedge space. This GC means the complex Lie algebra of this Lie group G. Then, we view this if... Up gamma is a trivial representation of G. Then we can consider this continuous cohomology space. This equals this tensor product, of course. Then we can consider the restriction of cohomology map. We get such a linear map. And then we change the coefficient. We get such a linear map.

**English（轻校）**  And this is continuous cohomology. I will explain the precise definition of continuous cohomology later. But here, just to remind you, in this case, it's easy to describe. This just equals the dual space of this wedge space. This g_C means the complex Lie algebra of this Lie group G. Then, we view F^Γ as a trivial representation of G. Then we can consider this continuous cohomology space. This equals this tensor product, of course. Then we can consider the restriction map in cohomology. We get such a linear map. And then we change the coefficients. We get such a linear map.

**中文**  这就是连续上同调。我稍后会解释连续上同调的准确定义。但这里只提醒一下，在这种情形它很容易描述：它就等于这个楔空间（外幂空间）的对偶空间。这里的 g_C 表示这个李群 G 的复李代数。然后，我们把 F^Γ 看作 G 的平凡表示。于是可以考虑这个连续上同调空间。当然，它等于这个张量积。然后我们可以考虑上同调中的限制映射，得到这样一个线性映射。再然后我们改变系数，得到这样一个线性映射。

## b006 · [t=00:04:50]–[t=00:05:55]

**ASR 原始（未校）**  Taking composition, we get a linear map from this space. This space, it should be, we consider this is understood. This space is understood. And we get a linear map from this guy to this guy. This is an interesting space. Now the problem is, is this an isomorphism? Of course, in general, it's not. But in some cases, this is an isomorphism. So there are some earlier results on this problem. I don't know much about the history. I just listed some names who have worked on this problem. His name is Zheng Yang.

**English（轻校）**  Taking [the] composition, we get a linear map from this space. This space, it should be, we consider this is understood. This space is understood. And we get a linear map from this guy to this guy. This is an interesting space. Now the problem is, is this an isomorphism? Of course, in general, it's not. But in some cases, this is an isomorphism. So there are some earlier results on this problem. I don't know much about the history. I just listed some names who have worked on this problem. His name is [?Zheng] Yang.

**中文**  取复合，我们得到一个从这个空间出发的线性映射。这个空间——应当说，我们认为这是已经弄清楚的；这个空间是已知的。然后我们得到从这个对象到这个对象的一个线性映射。这是一个有趣的空间。现在的问题是：它是一个同构吗？当然，一般说来它不是。但在某些情形下，它是同构。所以关于这个问题有一些较早的结果。我对历史了解不多，只是列了一些在这个问题上工作过的名字。他叫〔?Zheng〕Yang。

## b007 · [t=00:05:57]–[t=00:06:45]

**ASR 原始（未校）**  1990s, maybe 1992, Yang's paper. Borel's paper is very earlier. I think Borel's paper and Matsushima's paper in 1960s. So we were working on more specific settings. So this G, black G, is a connected reductive linear algebraic group defined over Q and gamma. Now we suppose gamma to be a congruence subgroup. And this G is the intersection of all these, a kernel of all these homomorphisms.

**English（轻校）**  [In the] 1990s, maybe 1992, Yang's paper. Borel's paper is much earlier. I think Borel's paper and Matsushima's paper [are from the] 1960s. So we were working on more specific settings. So this G, bold G, is a connected reductive linear algebraic group defined over Q, and Γ. Now we suppose Γ to be a congruence subgroup. And this G is the intersection of all these, a kernel of all these homomorphisms.

**中文**  20 世纪 90 年代，也许是 1992 年，Yang 的论文。Borel 的论文要早得多。我想 Borel 的论文和 Matsushima 的论文是 20 世纪 60 年代的。所以我们是在更具体的设定下工作。那么这个 G，粗体的 G，是定义在 Q 上的连通约化线性代数群，还有 Γ。现在我们假设 Γ 是一个同余子群。而这个 G 是所有这些东西的交，是所有那些同态核的交。

## b008 · [t=00:06:46]–[t=00:07:40]

**ASR 原始（未校）**  If we define G in this way, then gamma is inside G, and gamma is actually a lattice in G. If we just take this GR, gamma might not be a lattice, in a strict sense. Then gamma is a lattice. Our main theorem is the global theorem, that is above the linear map I made from here. This linear map is an isomorphism when i is small. This is Rg. This Rg is... No, not rank. Rg is defined here. Here, this Rg is the smallest integer if it exists such that the continuous cohomological group, this guy is zero. For some...

**English（轻校）**  If we define G in this way, then Γ is inside G, and Γ is actually a lattice in G. If we just take this G(R), Γ might not be a lattice in a strict sense. Then Γ is a lattice. Our main theorem is the global theorem—that is, above, the linear map I made from here. This linear map is an isomorphism when i is small. This is r_G. This r_G is... No, not rank. r_G is defined here. Here, this r_G is the smallest integer, if it exists, such that the continuous cohomology group, this guy, is nonzero. For some...

**中文**  如果我们这样定义 G，那么 Γ 落在 G 里面，而且 Γ 实际上是 G 中的格。如果我们只取这个 G(R)，Γ 严格说来可能不是格。这样一来 Γ 就是格了。我们的主要定理是整体定理，就是上面我从这里作出的那个线性映射。当 i 小时，这个线性映射是同构。这就是 r_G。这个 r_G 是……不，不是秩。r_G 在这里定义：这里的 r_G 是使得连续上同调群——这个对象——非零的最小整数，如果这样的整数存在的话。对某些……

## b009 · [t=00:07:40]–[t=00:08:34]

**ASR 原始（未校）**  Finite dimensional irreducible representation, F, and some infinite dimensional irreducible unitary representation, Pi of G. So this is minimal possible degree of non-vanishing cohomology for unitary representations, for infinite dimensional unitary representations. For example, if G is compact, then no such So we just set that Rg equal to infinity. So for i smaller than Rg, we have an isomorphism.

**English（轻校）**  …a finite-dimensional irreducible representation F, and some infinite-dimensional irreducible unitary representation π of G. So this is the minimal possible degree of non-vanishing cohomology for unitary representations, for infinite-dimensional unitary representations. For example, if G is compact, then no such ... So we just set that r_G equal to infinity. So for i smaller than r_G, we have an isomorphism.

**中文**  ……一个有限维不可约表示 F，以及 G 的某个无限维不可约酉表示 π。所以这是酉表示的、无限维酉表示的非零上同调可能出现的最小次数。例如，如果 G 是紧的，那么没有这样的……于是我们干脆令 r_G 等于无穷大。所以当 i 小于 r_G 时，我们得到同构。

## b010 · [t=00:08:34]–[t=00:09:38]

**ASR 原始（未校）**  This is my own result. And RG, in all cases, this RG is calculated, actually. For example, if G is gel in R, then this guy equals, RG equals A minus one. So, in many cases, this RG is the optimal bone. Means, if we take RG, if I equal the RG, then this map is not an isomorphism. This is optimal bone. And, yeah, I have mentioned that this is calculated by, I think, mainly by Inright, Maresen, Borg and Zachman. Let's look at the two examples. First one, FG is SUMN. Same by Matsushima's result.

**English（轻校）**  This is not my own result. And r_G, in all cases, this r_G is calculated, actually. For example, if G is SL_n(R), then r_G equals n minus one. So, in many cases, this r_G is the optimal bound. Means, if we take r_G, if i equals r_G, then this map is not an isomorphism. This is [the] optimal bound. And, yeah, I have mentioned that this is calculated by, I think, mainly by Enright, Kumaresan, Vogan–Zuckerman and Li–Schwermer. Let's look at the two examples. First one, G is SU(m,n). As in Matsushima's result...

**中文**  这不是我自己的结果。而且 r_G——在所有情形下，这个 r_G 实际上都已被计算出来。例如，如果 G 是 SL_n(R)，那么 r_G 等于 n 减一。所以在许多情形下，这个 r_G 是最优界。意思是，如果我们取 r_G，如果 i 等于 r_G，那么这个映射就不是同构。这是最优界。对，我提到过，我想这主要是由 Enright、Kumaresan、Vogan–Zuckerman 和 Li–Schwermer 计算的。让我们看两个例子。第一个，G 是 SU(m,n)。正如 Matsushima 的结果……

## b011 · [t=00:09:38]–[t=00:10:40]

**ASR 原始（未校）**  Suppose Gmod gamma is compact, and I is less than this half of minimum of Mn, since I is isomorphic. By our theorem, so this Rg, in this case Rg is just the minimum of Mn, so in this case, suppose gamma is a congruence subgroup, and I is smaller than this guy, then we have such an isomorphic. So this boundary is better than... Matsushima's formula. Let's look at the group SL-n, R. Borel proof is the following. Suppose gamma is a congruence subgroup and n larger than or equal to four. I think this is automatic. And I is less than or equal to fourth of n plus two. Then Borel proof is such an isomorphic.

**English（轻校）**  Suppose Γ∖G is compact, and i is less than this half of the minimum of m,n, then it is isomorphic. By our theorem, so this r_G, in this case r_G is just the minimum of m,n. So in this case, suppose Γ is a congruence subgroup, and i is smaller than this guy, then we have such an isomorphism. So this bound is better than... Matsushima's result. Let's look at the group SL_n(R). Borel proved the following. Suppose Γ is a congruence subgroup and n larger than or equal to four. I think this is automatic. And i is less than or equal to [one] fourth of n plus two. Then Borel proved such an isomorphism.

**中文**  假设 Γ∖G 是紧的，并且 i 小于 m、n 最小值的二分之一，那么它有同构。由我们的定理，这个 r_G——在这种情形下 r_G 就是 m、n 的最小值——所以在这种情形下，假设 Γ 是同余子群，并且 i 小于这个数，那么我们有这样的同构。所以这个界比……Matsushima 的结果更好。让我们看群 SL_n(R)。Borel 证明了以下结果。假设 Γ 是同余子群，n 大于或等于四。我想这是自动的。并且 i 小于或等于 n 加二的四分之一。那么 Borel 证明了这样的同构。

## b012 · [t=00:10:40]–[t=00:11:59]

**ASR 原始（未校）**  Using our theorem, we get a better bond. So for our i, less than or equal to n-2, we have such an isomorphism. So the proof, of course, we use... Even in statement, we use continuous cohomology. This is actually GK cohomology. But just let me recall the basic notion of continuous cohomology since we will use continuous cohomology or smooth cohomology as in the pool. Now let G be a locally compact host of topological group. By a representation of G, we mean a quasi-complete host of And the local convex topological vector space V over C, together with a continuous linear action. This is just your definition of representation of topological group. So we always assume the representation space is quasi-complete. Of course, all representations of G form a category. I call it G. We wanted to define this continuous cohomology space.

**English（轻校）**  Using our theorem, we get a better bound. So for our i less than or equal to n minus two, we have such an isomorphism. So the proof, of course, we use... Even in the statement, we use continuous cohomology. This is actually (g,K)-cohomology. But just let me recall the basic notion of continuous cohomology since we will use continuous cohomology or smooth cohomology as in the proof. Now let G be a locally compact Hausdorff topological group. By a representation of G, we mean a quasi-complete Hausdorff locally convex topological vector space V over C, together with a continuous linear action. This is just the usual definition of a representation of a topological group. So we always assume the representation space is quasi-complete. Of course, all representations of G form a category. I call it Rep_G. We wanted to define this continuous cohomology space.

**中文**  用我们的定理，我们得到更好的界。所以对于 i 小于或等于 n 减二，我们有这样的同构。当然，在证明中我们用到……即使在陈述中，我们也用了连续上同调。这实际上是 (g,K)-上同调。但让我回顾一下连续上同调的基本概念，因为我们在证明中会用到连续上同调或光滑上同调。现在设 G 是局部紧的 Hausdorff 拓扑群。所谓 G 的表示，我们指的是 C 上的一个拟完备的 Hausdorff 局部凸拓扑向量空间 V，连同一个连续线性作用。这就是拓扑群表示的通常定义。所以我们总是假设表示空间是拟完备的。当然，G 的所有表示构成一个范畴，我把它叫作 Rep_G。我们想要定义这个连续上同调空间。

## b013 · [t=00:11:59]–[t=00:13:25]

**ASR 原始（未校）**  This is defined by Hofstra and Mostow in 1960s. To define the continuous cohomology, we introduce this strong homomorphism. Given homomorphism phi in this, homomorphism phi of the representation in this category. If the kernel phi Inside the V1 is a direct cement, is a topological workspace, and the image inside the V2 is also a direct cement, is a topological workspace. Then we say this homomorphism is strong. And representation V of G is said to be relatively injective. If for all injective strong homomorphism, V1 to V2, And the ever-homomorphism from V1 to V extends to V2. So if we have V1 embedded to V2, and this is, I assume this is strong. This means in the topological workspace, V1 is a direct smart. So this means this embedding is split.

**English（轻校）**  This is defined by Hochschild and Mostow in [the] 1960s. To define the continuous cohomology, we introduce this strong homomorphism. Given a homomorphism φ in this category of representations: if the kernel of φ inside V1 is a direct summand as a topological vector space, and the image inside V2 is also a direct summand as a topological vector space, then we say this homomorphism is strong. And a representation V of G is said to be relatively injective if, for all injective strong homomorphisms V1→V2, every homomorphism from V1 to V extends to V2. So if we have V1 embedded into V2, and I assume this is strong—this means in the topological vector space, V1 is a direct summand. So this means this embedding is split.

**中文**  这是由 Hochschild 和 Mostow 在 20 世纪 60 年代定义的。为了定义连续上同调，我们引入这种强同态。给定这个表示范畴中的一个同态 φ：如果 φ 的核在 V1 内是拓扑向量空间意义下的直和项，并且像在 V2 内也是拓扑向量空间意义下的直和项，那么我们就说这个同态是强的。而 G 的表示 V 被称为相对内射的，如果对所有的单射强同态 V1→V2，从 V1 到 V 的每个同态都可以延拓到 V2。所以，如果我们有 V1 嵌入 V2，并且假定这是强的，这意味着在拓扑向量空间意义下 V1 是直和项。也就是说，这个嵌入是可裂的。

## b014 · [t=00:13:26]–[t=00:14:15]

**ASR 原始（未校）**  For every homomorphism that exists, it can be extended. So this is just similar to the UL definition of injective object in homological algebra. This is called a relative version. So a strong injective resolution of a representation V of G is just an exact sequence, such an exact sequence in this category, representation of G such that all J i's are relatively injective and all the arrows are strong homomorphisms. We need all the arrows to be strong. Then we define the continuous cohomology just to be the cohomology of this complex.

**English（轻校）**  For every homomorphism that exists, it can be extended. So this is just similar to the usual definition of an injective object in homological algebra. This is called a relative version. So a strong injective resolution of a representation V of G is just an exact sequence—such an exact sequence in this category of representations of G—such that all J_i's are relatively injective and all the arrows are strong homomorphisms. We need all the arrows to be strong. Then we define the continuous cohomology just to be the cohomology of this complex.

**中文**  每一个存在的同态都可以延拓。所以这正好类似于同调代数中内射对象的通常定义。这叫作相对版本。于是 G 的表示 V 的一个强内射分解，就是这个范畴中的这样一个正合列——G 的表示范畴中的正合列——使得所有的 J_i 都是相对内射的，并且所有箭头都是强同态。我们需要所有箭头都是强的。然后我们把连续上同调定义为这个复形的上同调。

## b015 · [t=00:14:16]–[t=00:15:18]

**ASR 原始（未校）**  This locally convex topological vector space, of course. But this locally convex topological vector space might not be hostile. And this space, and this space is independent of this resolution. This is just the same as the usual homological algebra. Similarly, we can define smooth cohomology. So now let G be a Lie group. We have the real notion of smooth representation. A representation is said to be smooth if for every x in the Lie algebra, we define the differential as the action of x. This is just x.v equals exponential tx x on v, then take the differential and evaluate at t equal to zero. We require this map is well defined and continuous. We must assume it is continuous.

**English（轻校）**  This is a locally convex topological vector space, of course. But this locally convex topological vector space might not be Hausdorff. And this space—this space is independent of this resolution. This is just the same as in the usual homological algebra. Similarly, we can define smooth cohomology. So now let G be a Lie group. We have the usual notion of smooth representation. A representation is said to be smooth if for every X in the Lie algebra we define the differential as the action of X. This is just X·v equals exp(tX)·v, then take the differential and evaluate at t equal to zero. We require this map is well-defined and continuous. We must assume it is continuous.

**中文**  当然，这是一个局部凸拓扑向量空间。但这个局部凸拓扑向量空间未必是 Hausdorff 的。而这个空间——这个空间与所取分解无关。这正和通常的同调代数一样。类似地，我们可以定义光滑上同调。现在设 G 是一个李群。我们有光滑表示的通常概念。一个表示被称为光滑的，如果对李代数中的每个 X，我们按 X 的作用定义微分：也就是 X·v 等于 exp(tX)·v，然后求微分并在 t 等于零处取值。我们要求这个映射是良定义的并且连续的。我们必须假设它是连续的。

## b016 · [t=00:15:18]–[t=00:16:26]

**ASR 原始（未校）**  We should not forget this condition. This map should be continued. If this is correct, then we say the representation is smooth. Of course, all smooth representations also form a category. We use representation G infinite. And all smooth representations are a natural representation of the complexified Lie algebra. Similarly, a homomorphism phi in this category is called strong. By the same condition, the kernel is a direct span and also image is a direct span. Then the same, we can use the same definition as I look and tell you, P is relatively injective, definition is just the same. And also we have the same notion of injective resolution in this category. In this category we can define a smooth homology.

**English（轻校）**  We should not forget this condition. This map should be continuous. If this is satisfied, then we say the representation is smooth. Of course, all smooth representations also form a category. We use Rep_G^∞. And all smooth representations are naturally representations of the complexified Lie algebra. Similarly, a homomorphism φ in this category is called strong by the same condition: the kernel is a direct summand and also the image is a direct summand. Then in the same way, we can use the same definition as I [?already] told you: [a representation] is relatively injective, the definition is just the same. And also we have the same notion of injective resolution in this category. In this category we can define a smooth cohomology.

**中文**  我们不应忘记这个条件：这个映射应当是连续的。如果满足这一点，我们就说这个表示是光滑的。当然，所有光滑表示也构成一个范畴，我们用 Rep_G^∞ 表示。而且所有光滑表示自然地是复化李代数的表示。类似地，这个范畴中的一个同态 φ 按同样的条件称为强的：核是直和项，像也是直和项。然后同样地，我们可以使用我〔?已经〕告诉过你的同一定义：表示是相对内射的，定义完全一样。而且在这个范畴中我们也有同样的内射分解概念。在这个范畴中，我们可以定义光滑上同调。

## b017 · [t=00:16:26]–[t=00:18:00]

**ASR 原始（未校）**  Again, this is a locally convex topological workspace. Here are some basic factors on continuous cohomology and the smooth cohomology. So if V is already a smooth representation, of course it is also a representation, then the continuous cohomology actually equals smooth cohomology. Now suppose G has only finite and minimally connected components. Then, for every smooth representation, this smooth representation, a smooth cohomology actually equals the usually relatively algebraic cohomology. Here K is the maximal compact subgroup of G. And the continuous cohomology equals the smooth cohomology of the G infinite. This means that the This is the representation of the smooth vector in V. This equality holds at least when V is stress-based. Franke proved this when V is stress-based. Here, this relative Lie algebra cohomology is calculated by using this cohomology. This is the real definition of relative Lie algebra cohomology.

**English（轻校）**  Again, this is a locally convex topological vector space. Here are some basic facts on continuous cohomology and smooth cohomology. So if V is already a smooth representation—of course it is also a representation—then the continuous cohomology actually equals smooth cohomology. Now suppose G has only finitely many connected components. Then, for every smooth representation—this smooth representation—the smooth cohomology actually equals the usual relative Lie algebra cohomology. Here K is the maximal compact subgroup of G. And the continuous cohomology equals the smooth cohomology of V^∞. This means that... this is the representation of the smooth vectors in V. This equality holds at least when V is Fréchet. Blanc proved this when V is Fréchet. Here, this relative Lie algebra cohomology is calculated by using this cochain complex. This is the usual definition of relative Lie algebra cohomology.

**中文**  同样，这是一个局部凸拓扑向量空间。下面是一些关于连续上同调与光滑上同调的基本事实。如果 V 本身已经是光滑表示——当然它也是一个表示——那么连续上同调实际上等于光滑上同调。现在假设 G 只有有限多个连通分支。那么，对每个光滑表示——这个光滑表示——其光滑上同调实际上等于通常的相对 Lie 代数上同调。这里 K 是 G 的极大紧子群。而连续上同调等于 V^∞ 的光滑上同调。这意味着……这是 V 中光滑向量构成的表示。这个等式至少在 V 是 Fréchet 空间时成立。Blanc 在 V 是 Fréchet 时证明了这一点。这里，这个相对 Lie 代数上同调是用这个上链复形计算的。这就是相对 Lie 代数上同调的定义。

## b018 · [t=00:18:00]–[t=00:19:09]

**ASR 原始（未校）**  And this smoothing, this is called the smoothing of V, V-infinite, is defined by just this fiber product of representation. V is embedded to, this means continuous function on G with values in V. Then we use this, this is called the orbit map. And this guy is a representation of G and the right translations. Then this guy is a homomorphism representation. Of course, this is also a homomorphism representation. We take a fiber product, and this is a smooth representation. This is called the smoothing of V. Start from an arbitrary representation, we get a smooth representation. So this is a quick review of the series of continuous cohomology.

**English（轻校）**  And this smoothing—this is called the smoothing of V, V^∞—is defined by just this fiber product of representations. V is embedded into C(G;V), this means continuous functions on G with values in V. Then we use this, this is called the orbit map. And this guy is a representation of G by right translations. Then this guy is a homomorphism of representations. Of course, this is also a homomorphism of representations. We take a fiber product, and this is a smooth representation. This is called the smoothing of V. Starting from an arbitrary representation, we get a smooth representation. So this is a quick review of the theory of continuous cohomology.

**中文**  而这个平滑化——这叫作 V 的平滑化，记作 V^∞——正是由这个表示的纤维积定义的。V 嵌入到 C(G;V) 中，后者表示 G 上取值于 V 的连续函数。然后我们用这个，这叫作轨道映射。而这个对象通过右平移成为 G 的表示。然后这个对象是表示的同态。当然，这也是表示的同态。我们取纤维积，就得到一个光滑表示。这叫作 V 的平滑化。从任意表示出发，我们都得到一个光滑表示。所以这是对连续上同调理论的一个快速回顾。

## b019 · [t=00:19:10]–[t=00:20:00]

**ASR 原始（未校）**  Now we can state a key local result. Let G be a real reductive group, and F be an irreducible finite dimensional representation of G, as before. And P is a proper parabolic subgroup of G, so P cannot equal to G. And N be the unipotent radical of P, and L is the Lie equation. The key local theorem is the following. For every irreducible, unitarizable, Kazuma-Wallach representation, I will explain this notion, Kazuma-Wallach representation, sigma of L, and every dominant positive character nu of L, I will also explain this notion of dominant character.

**English（轻校）**  Now we can state a key local result. Let G be a real reductive group, and F be an irreducible finite-dimensional representation of G, as before. And P is a proper parabolic subgroup of G, so P cannot equal G. And N is the unipotent radical of P, and L := P/N. The key local theorem is the following. For every irreducible, unitarizable, Casselman–Wallach representation—I will explain this notion, Casselman–Wallach representation—σ of L, and every dominant positive character ν of L—I will also explain this notion of dominant character.

**中文**  现在我们可以陈述一个关键的局部结果。设 G 是实约化群，F 是 G 的不可约有限维表示，和前面一样。P 是 G 的真抛物子群，所以 P 不能等于 G。N 是 P 的幂幺根，而 L := P/N。关键的局部定理如下。对 L 的每个不可约、可酉化的 Casselman–Wallach 表示——我稍后会解释 Casselman–Wallach 表示这个概念——σ，以及 L 的每个支配正特征标 ν——我也会解释支配特征标这个概念。

## b020 · [t=00:20:01]–[t=00:21:44]

**ASR 原始（未校）**  This cohomology, this induces, normalizes the induction, normalizes the smooth induction. This induces augmentation, tends to F, then we take a continuous cohomology. This always vanishes when I is less than, is smaller than RG. So this means for dominant parabolic induction, the cohomology vanishes in low degree. This is an important condition, dominant. First I'd like to remind you, this notion of Cosmo-Wallach representation, this definition, you might just consider this canonical smooth representation. For precise notion, it's smooth, moderate growth, and And it's underlying GK module is finitely generated and admissible. This is a Casimir-Wallach representation. Casimir-Wallach proves all zero representations, the category of all zero representations is equivalent to the category of Harychanger modules. Harychanger modules mean finitely generated admissible GK module. Here is real notion of dominant.

**English（轻校）**  This cohomology—this induced—normalizes the induction, normalized smooth induction. This induced representation, tensored with F, then we take continuous cohomology. This always vanishes when i is less than r_G. So this means for dominant parabolic induction, the cohomology vanishes in low degree. This is an important condition: dominant. First I'd like to remind you [of] this notion of Casselman–Wallach representation. This definition—you might just consider this canonical smooth representation. For [the] precise notion, it's smooth, moderate growth, and its underlying (g,K)-module is finitely generated and admissible. This is a Casselman–Wallach representation. Casselman–Wallach proved [that] the category of such representations is equivalent to the category of Harish-Chandra modules. Harish-Chandra modules mean finitely generated admissible (g,K)-modules. Here is the usual notion of dominant.

**中文**  这个上同调——这个诱导——正规化诱导，正规化光滑诱导。把这个诱导表示与 F 作张量积，然后取连续上同调。当 i 小于 r_G 时它总是消失。所以这意味着，对支配抛物诱导，上同调在低次消失。这是一个重要条件：支配。首先我想提醒一下 Casselman–Wallach 表示这个概念。这个定义——你可以就把它看作这类典范的光滑表示。准确地说，它是光滑的、中等增长的，并且其底层的 (g,K)-模是有限生成且容许的。这就是 Casselman–Wallach 表示。Casselman–Wallach 证明了这类表示的范畴等价于 Harish-Chandra 模范畴。Harish-Chandra 模指的是有限生成容许的 (g,K)-模。下面是支配的通常定义。

## b021 · [t=00:21:44]–[t=00:22:41]

**ASR 原始（未校）**  We take a splitting of this portion of the map, then we write P equals Ln. Take a maximal split of the algebra of L, this H of L, then a positive character mu from L to R plus cross is said to be dominant. If this pairing... Negative for all root alpha attached to this Lie algebra of n. Here we use the complex differential action of this new still by, still denote this complex differential of new by new. And you restrict to this Lie algebra in the pairing with this co-root. It's always negative.

**English（轻校）**  We take a splitting of this surjection P→L, then we write P=LN. Take a maximally split Cartan subalgebra h of l. Then a positive character ν from L to R^×_+ is said to be dominant if this pairing is nonnegative for all roots α attached to this Lie algebra of n. Here we use the complexified differential; we still denote this complexified differential of ν by ν. And you restrict to this Lie algebra in the pairing with this coroot. It's always nonnegative.

**中文**  我们取这个满射 P→L 的一个分裂，然后写成 P=LN。取 l 的一个极大分裂 Cartan 子代数 h。那么从 L 到 R^×_+ 的一个正特征标 ν 被称为支配的，如果这个配对对所有与 n 的这个李代数相关的根 α 都是非负的。这里我们用复化微分；我们仍然把 ν 的这个复化微分记作 ν。你把它限制到这个李代数上，与这个余根作配对。它总是非负的。

## b022 · [t=00:22:41]–[t=00:23:44]

**ASR 原始（未校）**  Of course, this pair is always real, since this new is a real character, and we assume this dominant condition. This definition is independent of this splitting and independent of the choice of edge. It's easy to trade. So we have a notion of dominant character of this levy. For example, in the Langlands classification, we always use strict dominant positive character. So for example, if this sigma is temperate, this is strictly dominant, then this is Langlands-inducive mutation. So this proof of this main local theorem is basically we use...

**English（轻校）**  Of course, this pairing is always real, since this ν is a real character, and we assume this dominant condition. This definition is independent of this splitting and independent of the choice of h. It's easy to check. So we have a notion of dominant character of this Levi. For example, in the Langlands classification, we always use strictly dominant positive characters. So for example, if this σ is tempered, this is strictly dominant, then this is Langlands induction. So the proof of this main local theorem is basically we use...

**中文**  当然，这个配对总是实的，因为这个 ν 是实特征标，并且我们假设这个支配条件。这个定义与这个分裂无关，也与 h 的选取无关。这很容易验证。所以我们有了这个 Levi 的支配特征标的概念。例如，在 Langlands 分类中，我们总是使用严格支配的正特征标。所以举例来说，如果这个 σ 是缓增的，这个是严格支配的，那么这就是 Langlands 诱导。于是这个主要局部定理的证明，基本上我们是用……

## b023 · [t=00:23:44]–[t=00:24:53]

**ASR 原始（未校）**  Constant theorem on Lie algebra cohomology of neoplaton and Lie algebra. This is one major part of the proof. Then we use case-by-case analysis on the root system. This is some kind of tedious. For this, if you... F is not that important. So when F is a trivial representation, we get the smallest degree of vanishing, of non-vanishing. So proof like constant, yeah, I should, let me say a few words about the proof. This guy equals G.

**English（轻校）**  [Kostant's] theorem on Lie algebra cohomology of nilpotent Lie algebras. This is one major part of the proof. Then we use case-by-case analysis on the root system. This is some kind of tedious. For this, if you... F is not that important. So when F is a trivial representation, we get the smallest degree of vanishing, of non-vanishing. So [the] proof uses Kostant—yeah, I should—let me say a few words about the proof. This guy equals G.

**中文**  〔Kostant〕关于幂零李代数的李代数上同调定理。这是证明的一个主要部分。然后我们对根系做逐情形分析。这有点繁琐。对此，如果你……F 并不是那么重要。所以当 F 是平凡表示时，我们得到消失、非消失的最小次数。所以证明用到 Kostant——对，我应该——让我说几句证明。这个对象等于 G。

## b024 · [t=00:24:53]–[t=00:26:29]

**ASR 原始（未校）**  If tensor this induced representation, by Shapiro's lemma, lemma, this equals the continuous cohomology of this parabolic, if P, if tensor, mu tensor, sigma, tensor some, certain low shift, since we use normalizing induction, certain low shift, then, yeah, then this, then you use, A, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, Then, to determine non-vanishing of this cohomology, you use a constant theorem. So this is, you can put nx on this, this is part of tri-variant. So this is just the nth cohomology of this f.

**English（轻校）**  If [we] tensor this induced representation, by Shapiro's lemma—lemma—this equals the continuous cohomology of this parabolic P, [of] F tensor ν tensor σ, tensor some, certain [?rho] shift, since we use normalizing induction, [a] certain [?rho] shift, then, yeah, then this, then you use, [ASR emits a long string of 'a'; unintelligible]. Then, to determine [the] non-vanishing of this cohomology, you use [?Kostant's] theorem. So this is, you can put [?nx] on this, this is part of [?tri-variant]. So this is just the n-th cohomology of this F.

**中文**  如果我们把这个诱导表示与……作张量积，由 Shapiro 引理——引理——它等于这个抛物子群 P 的连续上同调，〔即〕F 张量 ν 张量 σ，张量某个、某个〔?rho〕移位，因为我们用的是正规化诱导，〔有〕某个〔?rho〕移位，然后，对，然后这个，然后你用，〔听写不清：ASR 此处连续输出约二十余个 "a"，无法还原〕。然后，为了判定这个上同调的非零性，你用〔?Kostant〕定理。所以这是，你可以把〔?n-上同调〕放在这上面，这是〔?tri-variant〕的一部分。所以这只是这个 F 的 n 次上同调。

## b025 · [t=00:26:29]–[t=00:27:45]

**ASR 原始（未校）**  Since this is dominant, so you have some bound on the non-vanishing. There's a bound on this I for the non-vanishing of this cohomology space. This is a result of constant. Anyway, this is some kind of elemental, but it's tedious to prove. Now, I want to explain how to reduce the global theorem to this local result, to this local result. For this, we need some results of Franke. Now, still let G be a real reductive group, K a maximal compact, and the gamma are lattice. If an irreducible finite dimensional implementation of G, then using Shapiro's lemma, this cohomology space equals the smooth cohomology of this induced implementation, induced from gamma to G. This is just the smooth induction.

**English（轻校）**  Since this is dominant, so you have some bound on the non-vanishing. There's a bound on this i for the non-vanishing of this cohomology space. This is a result of Kostant. Anyway, this is some kind of elementary, but it's tedious to prove. Now, I want to explain how to reduce the global theorem to this local result, to this local result. For this, we need some results of Franke. Now, still let G be a real reductive group, K a maximal compact [subgroup], and Γ a lattice, [and] F an irreducible finite-dimensional representation of G. Then using Shapiro's lemma, this cohomology space equals the smooth cohomology of this induced representation, induced from Γ to G. This is just the smooth induction.

**中文**  由于这是支配的，所以对非消失性你得到某种界。对于这个上同调空间的非消失性，对这个 i 有一个界。这是 Kostant 的结果。无论如何，这有点初等，但证明起来很繁琐。现在，我想解释如何把整体定理归约到这个局部结果、这个局部结果。为此，我们需要 Franke 的一些结果。现在，仍然设 G 是实约化群，K 是极大紧子群，Γ 是格，F 是 G 的不可约有限维表示。那么用 Shapiro 引理，这个上同调空间等于这个诱导表示的光滑上同调，是从 Γ 诱导到 G 的表示。这就是光滑诱导。

## b026 · [t=00:27:45]–[t=00:29:17]

**ASR 原始（未校）**  And smooth induction. And this induced representation equals the tensor product of F with this space of smooth functions. This holds in general. Now we return to this more specific test. G is algebraic group, gamma is congruence group. This G is the same. This A, G mod gamma. You note the space of smooth automorphic forms. By definition, smooth automorphic form is a direct limit of these spaces. Here, I is a finite co-dimension idea of ZGC. ZGC means the center of the universal enveloping algebra. This guy, by definition, is all smooth automorphic forms which are annihilated by I. This space is This space has a natural topology, natural Fourier topology. And the right translation of G, this is a cosmogonocular representation of G, this guy. I think this is, this is, I should attribute this to Harychandra. Harychandra proved this is admissible in the representation of G, okay? So...

**English（轻校）**  And smooth induction. And this induced representation equals the tensor product of F with this space of smooth functions. This holds in general. Now we return to this more specific setting. G is [an] algebraic group, Γ is a congruence [sub]group. This G is the same. A(Γ∖G) denotes the space of smooth automorphic forms. By definition, [the space of] smooth automorphic forms is a direct limit of these spaces. Here, I is a finite-codimensional ideal of Z(g_C). Z(g_C) means the center of the universal enveloping algebra. This guy, by definition, is all smooth automorphic forms which are annihilated by I. This space has a natural topology, [a] natural Fréchet topology. And [under] the right translation of G, this is a Casselman–Wallach representation of G, this guy. I think—I should attribute this to Harish-Chandra. Harish-Chandra proved this is admissible [as a] representation of G, okay? So...

**中文**  以及光滑诱导。而这个诱导表示等于 F 与这个光滑函数空间的张量积。这在一般情形下成立。现在我们回到这个更具体的设定。G 是代数群，Γ 是同余群。这个 G 和前面一样。A(Γ∖G) 表示光滑自守形式的空间。按定义，光滑自守形式〔空间〕是这些空间的直极限。这里，I 是 Z(g_C) 的一个有限余维理想。Z(g_C) 表示泛包络代数的中心。这个对象按定义是所有被 I 零化的光滑自守形式。这个空间有自然的拓扑、自然的 Fréchet 拓扑。并且在 G 的右平移下，这是 G 的 Casselman–Wallach 表示，这个对象。我想——我应当把这个归功于 Harish-Chandra。Harish-Chandra 证明了它是 G 的容许表示，好吗？所以……

## b027 · [t=00:29:17]–[t=00:30:17]

**ASR 原始（未校）**  Using Harchange's result, we can show, of course we also need the Cosmo-Wallach's globalization theorem. Using both, we can show this canonical Cosmo-Wallach representation. Then we take a direct limit in the category of locally convex topological spaces. Then this is a smooth representation of G. So we get a... Space of smooth automorphic forms, which is a smooth segmentation of the Lie group G. Then, of course, we can also consider this smooth cohomological space. And this guy is a subspace of smooth function. Then there is a natural map from right-hand side to left. The Franke theorem says that this map is isomorphic.

**English（轻校）**  Using Harish-Chandra's result, we can show—of course we also need Casselman–Wallach's globalization theorem. Using both, we can show this canonical Casselman–Wallach representation. Then we take a direct limit in the category of locally convex topological spaces. Then this is a smooth representation of G. So we get a... space of smooth automorphic forms, which is a smooth representation of the Lie group G. Then, of course, we can also consider this smooth cohomology space. And this guy is a subspace of smooth functions. Then there is a natural map from [the] right-hand side to [the] left. The Franke theorem says that this map is an isomorphism.

**中文**  利用 Harish-Chandra 的结果，我们可以证明——当然我们还需要 Casselman–Wallach 的全局化定理。把两者结合起来，我们可以证明这个典范的 Casselman–Wallach 表示。然后在局部凸拓扑空间的范畴中取直极限。那么这是 G 的光滑表示。于是我们得到光滑自守形式的空间，它是李群 G 的光滑表示。然后，当然，我们也可以考虑这个光滑上同调空间。而这个对象是光滑函数的一个子空间。于是存在一个从右边到左边的自然映射。Franke 定理说这个映射是同构。

## b028 · [t=00:30:17]–[t=00:31:21]

**ASR 原始（未校）**  So we have equality of, we have an equality of, I think, this equality of topological workspace. So this is, this is a deep theorem, not so obvious. Some deep harmonic analysis. This remark is some kind of trivial. We extend the F to a representation of GR. This GR is... I think the difference of GR and G is just a vector group, something like GR, I call it black GR, equals this G times some vector group, we are denoted by AG. So there is no big difference between this GR and G. And we arbitrarily extend F to a representation of this guy, so it means we fix an arbitrary character of AG.

**English（轻校）**  So we have equality of, we have an equality of, I think, this equality of topological vector spaces. So this is, this is a deep theorem, not so obvious. Some deep harmonic analysis. This remark is some kind of triviality. We extend F to a representation of G(R). This G(R) is... I think the difference of G(R) and G is just a vector group, something like G(R), I call it bold G(R), equals this G times some vector group, we denote by A_G. So there is no big difference between this G(R) and G. And we arbitrarily extend F to a representation of this guy, so it means we fix an arbitrary character of A_G.

**中文**  所以我们有……的一个相等，我认为这是拓扑向量空间的相等。所以这是一个深刻的定理，并不那么显然。是一些深刻的调和分析。这个注记则有点平凡。我们把 F 延拓为 G(R) 的表示。这个 G(R) 是……我想 G(R) 与 G 的差别只是一个向量群，大致是 G(R)，我把它叫作粗体的 G(R)，等于这个 G 乘以某个向量群，我们记作 A_G。所以这个 G(R) 与 G 之间没有大的差别。而我们把 F 任意延拓为这个对象的表示，意思是我们固定 A_G 的一个任意特征标。

## b029 · [t=00:31:21]–[t=00:32:29]

**ASR 原始（未校）**  Then this smooth cohomological space and this smooth cohomological space are the same. So we can just consider this cohomological space. So this guy equals the, this guy equals the cohomological group of this gamma. This is a real notation in the cellular automorphic form. Pzr is a minimal split. Sorry, this is a minimal parabolic in G, P0. This is a minimal parabolic in G, and A0 is the maximal spread tolerance in P0, and P is the standard parabolic. This means P contains P0, and LP contains A0, and NP is the unipotent radical. Then let AP be the largest spread central tolerance in L.

**English（轻校）**  Then this smooth cohomology space and this smooth cohomology space are the same. So we can just consider this cohomology space. So this guy equals the, this guy equals the cohomology group of this Γ. This is a [?standard] notation in [?the theory of] automorphic forms. P_0 is a minimal split... Sorry, this is a minimal parabolic in G, P_0. This is a minimal parabolic in G, and A_0 is the maximal split torus in P_0, and P is the standard parabolic. This means P contains P_0, and L_P contains A_0, and N_P is the unipotent radical. Then let A_P be the largest split central torus in L.

**中文**  那么这个光滑上同调空间与这个光滑上同调空间是相同的。所以我们可以只考虑这个上同调空间。于是这个对象等于——这个对象等于这个 Γ 的上同调群。这是自守形式〔?理论〕中的〔?标准〕记号。P_0 是一个极小分裂……抱歉，这是 G 中的一个极小抛物子群 P_0。这是 G 中的极小抛物子群，而 A_0 是 P_0 中的极大分裂环面，P 是标准抛物子群。这意味着 P 包含 P_0，L_P 包含 A_0，N_P 是幂幺根。然后令 A_P 是 L 中最大的分裂中心环面。

## b030 · [t=00:32:29]–[t=00:33:32]

**ASR 原始（未校）**  This AP is the Lie algebra of the group of R points. We add one C to indicate the complexification. This check to indicate the dual space. APG means the space of smooth automorphic forms on this quotient space. This is a representation of GA. And it is smooth in the representation of GR. Of course, it's also a smooth representation of the group of the points of finite data. For abbreviation, AG is just AGG. So this is real space of smooth automorphic forms. For this space, we have a representation of APR on this space by this formula. This is real one.

**English（轻校）**  This a_P is the Lie algebra of the group of R-points. We add a C to indicate the complexification. This check indicates the dual space. A_P(G) means the space of smooth automorphic forms on this quotient space. This is a representation of G(A). And it is smooth as a representation of G(R). Of course, it's also a smooth representation of the group of finite adelic points. For abbreviation, A(G) is just A_G(G). So this is the usual space of smooth automorphic forms. For this space, we have a representation of A_P(R) on this space by this formula. This is the usual one.

**中文**  这个 a_P 是 R-点所成群群的李代数。我们加一个 C 来表示复化。这个符号（check）表示对偶空间。A_P(G) 表示这个商空间上的光滑自守形式空间。这是 G(A) 的表示。而且作为 G(R) 的表示它是光滑的。当然，它也是有限阿代尔点群的光滑表示。为简写，A(G) 就是 A_G(G)。所以这是通常的光滑自守形式空间。对这个空间，我们通过这个公式有 A_P(R) 在这个空间上的表示。这是通常的那个。

## b031 · [t=00:33:33]–[t=00:34:38]

**ASR 原始（未校）**  Here low peak notes the half-sum of the whites. So this representation differentiates to a representation of this guy. It's complexed by the Lie algebra. And this actually is a localized light. So we can have a generalized eigen space decomposition. And this actually also commutes with The action of G, of G are there, of the group G on this space. Therefore, this is a composition of representations. We need a result to define, we want to define Franke's filtration. For this, we need a result of Langlands for the composition of this Lie algebra.

**English（轻校）**  Here ρ_P denotes the half-sum of the weights. So this representation differentiates to a representation of this guy. It's the complexified Lie algebra. And this actually is a [?locally finite action]. So we can have a generalized eigenspace decomposition. And this actually also commutes with the action of G—of G(R), of the group G—on this space. Therefore, this is a decomposition of representations. We need a result to define, we want to define Franke's filtration. For this, we need a result of Langlands for the decomposition of this Lie algebra.

**中文**  这里 ρ_P 表示权的半和。所以这个表示微分后给出这个对象的表示，也就是复化李代数。而这个作用实际上是〔?局部有限的〕。因此我们可以得到广义特征空间分解。而且这实际上也与群 G——G(R)——在这个空间上的作用交换。因此，这是表示的分解。我们需要一个结果来定义——我们想定义 Franke 滤过。为此，我们需要 Langlands 的一个关于这个李代数分解的结果。

## b032 · [t=00:34:39]–[t=00:35:35]

**ASR 原始（未校）**  It's a disjoint union of all standard parabolic of these. So here, this is a dominant cone. This is a dominant cone. This is some kind of cone spanned by positive roots. Something like this. Using this decomposition, we can define a map from this vector space to this dominant cone. I call this map The map of taking the dominant part in the root system. This map is important to study the growth of automorphic forms. Here is Franke's filtration. This is just, basically this is a filtration in terms of growth of automorphic forms.

**English（轻校）**  [It's] a disjoint union of all standard parabolic [parts] of these. So here, this is a dominant cone. This is a dominant cone. This is some kind of cone spanned by positive roots. Something like this. Using this decomposition, we can define a map from this vector space to this dominant cone. I call this map the map of taking the dominant part in the root system. This map is important to study the growth of automorphic forms. Here is Franke's filtration. This is just, basically this is a filtration in terms of growth of automorphic forms.

**中文**  它是所有标准抛物〔?部分〕的不交并。所以这里，这是一个支配锥。这是一个支配锥。这是由正根张成的某种锥。大致如此。利用这个分解，我们可以定义一个从这个向量空间到这个支配锥的映射。我把这个映射叫作在根系中取支配部分的映射。这个映射对于研究自守形式的增长很重要。下面是 Franke 滤过。这基本上就是按自守形式的增长给出的一种滤过。

## b033 · [t=00:35:38]–[t=00:36:38]

**ASR 原始（未校）**  So AG, less than or equal to T, is the space of all automorphic forms, so that phi P, this phi P means the constant term of phi. So this is in this space, phi P is in this space. We require this phi P to be in this direct sum. So here, lambda, the exponent lambda must certify this condition. This is the real part of lambda, we take the dominant part, and pairing with the low zero check, the less than or equal to t. Here, low zero check is just a vector here, is the sum of the fundamental co-whites. It's also the sum of, half sum of positive roots, but if you say in this way, you should not count the multiplicity.

**English（轻校）**  So A(G)[≤t] is the space of all automorphic forms such that φ_P—this φ_P means the constant term of φ. So this is in this space, φ_P is in this space. We require this φ_P to be in this direct sum. So here, λ, the exponent λ must satisfy this condition. This is the real part of λ, we take the dominant part, and [its] pairing with ρ_0^∨ [is] less than or equal to t. Here, ρ_0^∨ is just a vector here, is the sum of the fundamental coweights. It's also the half-sum of positive roots, but if you say [it] in this way, you should not count the multiplicity.

**中文**  那么 A(G)[≤t] 是所有这样的自守形式构成的空间：φ_P——这个 φ_P 表示 φ 的常数项。它在这个空间里，φ_P 在这个空间里。我们要求这个 φ_P 属于这个直和。这里，λ，指数 λ 必须满足这个条件。这是 λ 的实部，我们取支配部分，然后与 ρ_0^∨ 作配对，〔结果〕小于或等于 t。这里，ρ_0^∨ 只是这里的一个向量，是基本余权之和。它也是正根的半和，但如果你这样说，就不应该计重数。

## b034 · [t=00:36:38]–[t=00:37:41]

**ASR 原始（未校）**  So I think it's better to say in this way. Zero check is some of the fundamental co-ways. For example, if we take t equal to zero, then this space is just a space of almost square integrable automorphic forms. This means it's restricted to this space, and this space is... L2 plus epsilon. G1A is just intersection of all kernel of this epsilon value of K. This is GA goes to R plus cross. K is algebraic character. She goes to GL1.

**English（轻校）**  So I think it's better to say [it] in this way. ρ_0^∨ is [the] sum of the fundamental coweights. For example, if we take t equal to zero, then this space is just [the] space of almost square-integrable automorphic forms. This means it's restricted to this space, and this space is ... L^{2+ε}. G^1(A) is just [the] intersection of all kernels of |χ|. This is G(A)→R^×_+; χ is [an] algebraic character, χ:G→GL_1.

**中文**  所以我认为这样说更好。ρ_0^∨ 是基本余权之和。举例来说，如果取 t 等于零，那么这个空间就是几乎平方可积自守形式的空间。这意味着它被限制在这个空间中，而这个空间是……L^{2+ε}。G^1(A) 就是所有 |χ| 的核的交。这是 G(A)→R^×_+；χ 是代数特征标，χ:G→GL_1。

## b035 · [t=00:37:42]–[t=00:39:34]

**ASR 原始（未校）**  This is similar to the previously defined group G. Here we use a translation by G. If this group G is semisimple, we don't need this translation. This is almost a square integrable automorphic form. Similarly, we can define a, g less than t. By the same definition except here we require the parent to strictly less than t. For example, if t equal to zero, then this space is just zero space. Yeah, it's only zero space. Since this number This is dominant. This is also dominant. This pairing is larger than or equal to zero. Then we define this quotient. It's the gradient. Here is Franke's result. So this gradient, he calculated this gradient. This is the sum of all p.

**English（轻校）**  This is similar to the previously defined group G. Here we use a translation by G. If this group G is semisimple, we don't need this translation. This is almost a square-integrable automorphic form. Similarly, we can define A(G)[<t]. By the same definition except here we require the pairing to [be] strictly less than t. For example, if t equals zero, then this space is just zero space. Yeah, it's only zero space. Since this number... This is dominant. This is also dominant. This pairing is larger than or equal to zero. Then we define this quotient. It's the graded [piece]. Here is Franke's result. So this graded [piece], he calculated this graded [piece]. This is the sum of all P.

**中文**  这与前面定义的群 G 类似。这里我们用了由 G 给出的平移。如果这个群 G 是半单的，我们就不需要这个平移。这是几乎平方可积的自守形式。类似地，我们可以定义 A(G)[<t]。定义相同，只是这里要求配对严格小于 t。举例来说，如果 t 等于零，那么这个空间就是零空间。对，它只是零空间。因为这个数……这是支配的。这也是支配的。这个配对大于或等于零。然后我们定义这个商。它就是分级〔部分〕。下面是 Franke 的结果。所以这个分级〔部分〕，他计算了这个分级〔部分〕。这是对所有 P 求和。

## b036 · [t=00:39:35]–[t=00:40:29]

**ASR 原始（未校）**  The definition is similar to the, here this space is similar to the one in definition of the filtration, except here we take this equality. The pairing must equal to T. And this real part is already dominant. We also need this real part. This real part of lambda is already dominant. Here, this AP2 bar means the almost square integrable automorphic form in this APG. So this is for automorphic forms such that after translation by arbitrary element, its restriction to this space is L2 plus epsilon.

**English（轻校）**  The definition is similar to the—here this space is similar to the one in [the] definition of the filtration, except here we take this equality. The pairing must equal t. And this real part is already dominant. We also need this real part. This real part of λ is already dominant. Here this A_P^2-bar means the almost square-integrable automorphic forms in this A_P(G). So this is for automorphic forms such that after translation by an arbitrary element, its restriction to this space is L^{2+ε}.

**中文**  定义与——这里这个空间与滤过定义中的那个空间类似，只是这里取等号。配对必须等于 t。而这个实部已经是支配的。我们也需要这个实部。λ 的这个实部已经是支配的。这里这个带上划线的 A_P^2 表示这个 A_P(G) 中几乎平方可积的自守形式。所以它是这样的自守形式：经过任意元素的平移后，它在空间 L^{2+ε} 中的限制属于 L^{2+ε}。

## b037 · [t=00:40:29]–[t=00:42:11]

**ASR 原始（未校）**  So this is an induced segmentation of this guy. You see this lambda is dominant. So this induced segmentation is always dominant induced in the local theorem. So this is dominant induced segmentation. So the cohomology of this representation vanishes at low degree. This is the point. Now we can the idea of the pool. So use Franke's filtration and the local theorem. This implies the smooth cohomology of this automorphic form, cancer F. We know this guy. This smooth cohomology equals the smooth cohomology of Only this, almost square integral automorphic forms, this part. Things using the filtration, we know, or other parts, when T is positive, all these spaces, the cohomology of all these representations vanish. This is a dominant induced representation. So we get such an inequality.

**English（轻校）**  So this is an induced representation of this guy. You see this λ is dominant. So this induced representation is always dominantly induced in the local theorem. So this is a dominant induced representation. So the cohomology of this representation vanishes at low degree. This is the point. Now we can [give] the idea of the proof. So [we] use Franke's filtration and the local theorem. This implies the smooth cohomology of this automorphic form[s space], tensored with F. We know this guy. This smooth cohomology equals the smooth cohomology of only this—almost square-integrable automorphic forms, this part. Then using the filtration, we know, [for] other parts, when t is positive, all these spaces, the cohomology of all these representations vanishes. This is a dominant induced representation. So we get such an equality.

**中文**  所以这是这个对象的诱导表示。你看这个 λ 是支配的。所以这个诱导表示在局部定理中总是支配诱导的。因此这是一个支配诱导表示。于是这个表示的上同调在低次消失。这就是要点。现在我们可以讲证明的思路。我们使用 Franke 滤过和局部定理。这推出这个自守形式〔空间〕与 F 作张量积后的光滑上同调——我们知道这个对象——这个光滑上同调等于仅仅这个——几乎平方可积的自守形式，这一部分的光滑上同调。然后利用滤过，我们知道，对其余部分，当 t 为正时，所有这些空间、所有这些表示的上同调都消失。这是支配诱导表示。于是我们得到这样的等式。

## b038 · [t=00:42:12]–[t=00:43:50]

**ASR 原始（未校）**  And then, this guy, what is this space of almost square integrable representations, this guy, A to bar G of this. This is, of course, this is direct, square integrable automorphic forms are inside this, this space is inside this, and plus some kind of, some inducer representation, G. Something like this. And then take some finite group invariants. Finite group invariants. This is by, just by Eisenstein series, we know the space of almost square integral of automorphic forms is a direct sum of square integral automorphic form plus some Some kind of induced representation and take some finite group action. So the finite group action comes from the intertwining operators. Then, again, we use the local result. We know the cohomology of this representation vanishes at a low degree. Therefore, the cohomology of this guy equals the cohomology of this guy at a low degree.

**English（轻校）**  And then, this guy, what is this space of almost square-integrable representations, this guy, A-bar-two of G? This is, of course, this is a direct [sum?], square-integrable automorphic forms are inside this, this space is inside this, and plus some kind of, some induced representation, G. Something like this. And then take some finite group invariants. Finite group invariants. This is by, just by Eisenstein series, we know the space of almost square-integrable automorphic forms is a direct sum of square-integrable automorphic forms plus some kind of induced representation and take some finite group action. So the finite group action comes from the intertwining operators. Then, again, we use the local result. We know the cohomology of this representation vanishes at a low degree. Therefore, the cohomology of this guy equals the cohomology of this guy at a low degree.

**中文**  然后，这个对象，这个几乎平方可积表示的空间是什么，这个对象，G 的 A-bar-two？当然，这是直〔和〕——平方可积自守形式在这个里面，这个空间在这个里面，再加上某种、某种诱导表示，G。大致如此。然后取某个有限群的不变量。有限群的不变量。这是由，正是由艾森斯坦级数，我们知道几乎平方可积自守形式的空间是平方可积自守形式与某种诱导表示的直和，并取某个有限群作用。所以这个有限群作用来自缠绕算子。然后，我们再次使用局部结果。我们知道这个表示的上同调在低次消失。因此，这个对象的上同调在低次等于这个对象的上同调。

## b039 · [t=00:43:51]–[t=00:45:28]

**ASR 原始（未校）**  Therefore, we get this equality for I less than RG. So for low degree, we only need to consider the square integrable automorphic forms. Here we're working in the adelic setting. Using these results in adelic setting, we can get the result in the classical language. So this G is a real reductive group. And then smooth cohomology of this guy equals smooth cohomology of this square integrable automorphic form. The space of square integrable automorphic form cancel with F. So this guy, at least at low degree, we can use just the square integrable automorphic forms to calculate this cohomology. And finally, At low degree, we only need to consider finite dimensional representation here. This is obvious. We only need to consider finite dimensional representation apparent here. Then it's easier to see this is equal to this space. Just if common vector tends to this, smooth cohomology of this trivial representation. This is...

**English（轻校）**  Therefore, we get this equality for i<r_G. So for low degree, we only need to consider the square-integrable automorphic forms. Here we're working in the adelic setting. Using these results in [the] adelic setting, we can get the result in the classical language. So this G is a real reductive group. And then the smooth cohomology of this guy equals [the] smooth cohomology of this square-integrable automorphic form[s space], the space of square-integrable automorphic forms tensored with F. So this guy, at least at low degree, we can use just the square-integrable automorphic forms to calculate this cohomology. And finally, at low degree, we only need to consider finite-dimensional representation[s] here. This is obvious. We only need to consider finite-dimensional representations [?acting] here. Then it's easier to see this is equal to this space. Just [?take Γ-invariant] vectors, tensored with [the] smooth cohomology of this trivial representation. This is...

**中文**  因此，当 i<r_G 时我们得到这个等式。所以对低次，我们只需要考虑平方可积自守形式。这里我们是在阿代尔设定下工作。把这些阿代尔设定下的结果用起来，我们就可以得到经典语言下的结果。那么 G 是实约化群。于是这个对象的光滑上同调等于这个平方可积自守形式〔空间〕的光滑上同调，即平方可积自守形式的空间与 F 的张量积。所以这个对象，至少在低次，我们可以只用平方可积自守形式来计算这个上同调。最后，在低次，我们这里只需要考虑有限维表示。这是显然的。我们只需要考虑在这里〔?作用〕的有限维表示。然后更容易看出它等于这个空间。只是〔?取 Γ-不变〕向量，与这个平凡表示的光滑上同调作张量积。这只是……

## b040 · [t=00:45:29]–[t=00:47:13]

**ASR 原始（未校）**  Rough idea of the proof. Thank you. So not congruence. Why we assume gamma is congruence? Let me see some. Yeah, this Franke theorem, this is proved in the setting of, adelic setting, yeah. So we have to assume this. This is the main reason. And also, also, Maybe that's not important. In the Eisenstein series, we are developing the adelic setting also. So maybe at this step, we also need to use congruence. I'm not sure, but it's earlier. Yeah, it's earlier, I think. I write down some...

**English（轻校）**  Rough idea of the proof. Thank you. So, not congruence—why [do] we assume Γ is congruence? Let me see, [hmm]. Yeah, this Franke theorem, this is proved in the setting of—adelic setting, yeah. So we have to assume this. This is the main reason. And also, also, maybe that's not important. In the Eisenstein series, we are developing the adelic setting also. So maybe at this step, we also need to use congruence. I'm not sure, but it's earlier. Yeah, it's earlier, I think. I [will] write down some...

**中文**  证明的大意。谢谢。那么，不是同余——我们为什么假设 Γ 是同余子群？让我想想。对，这个 Franke 定理是在——阿代尔设定下证明的。所以我们必须假设这一点。这是主要原因。还有，还有，也许那不重要。在艾森斯坦级数里，我们也是在阿代尔设定下展开的。所以也许在这一步，我们也需要用到同余性。我不确定，但那是更早的。对，我想是更早的。我〔会〕写一点……

## b041 · [t=00:47:16]–[t=00:48:05]

**ASR 原始（未校）**  I looked on some names. Englert, this is Englert. From my research, they study punitive repetition with non-zero cohomology. So consider the minimal possible degree of cohomology. Yeah, yes, yes, yes, yes, yes, yes. My technical...

**English（轻校）**  I looked on some names. Enright—this is Enright. [?From my research], they study unitary representations with non-zero cohomology. So [they] consider the minimal possible degree of cohomology. Yeah, yes, yes, yes, yes, yes, yes. My [?technical]...

**中文**  我在看一些名字。Enright——这是 Enright。〔?据我所知〕，他们研究具有非零上同调的酉表示。所以他们考虑上同调的最小可能次数。对，对，对，对，对，对。我的〔?技术……〕

## b042 · [t=00:48:05]–[t=00:49:21]

**ASR 原始（未校）**  For example, in the paper of Yier, in the paper of Yier, he used differential geometry. He proved by differential geometry. And for this, since the G-monogamma is compact, so it's just rely on unit segmentation with non-zero cohomology. But at early years, This cell is not developed well, so they get a weak result. In the co-compact case, we don't need Franke's filtration. In this case, compact case, in compact case, we don't need something that gamma is congruous. We only need, it's arbitrary lattice is okay, yeah.

**English（轻校）**  For example, in the paper of [?Yier], in the paper of [?Yier], he used differential geometry. He proved [it] by differential geometry. And for this, since G mod Γ is compact, so it just relies on unitary representations with non-zero cohomology. But in early years, this theory is not developed well, so they get a weak result. In the co-compact case, we don't need Franke's filtration. In this case, compact case, in [the] compact case, we don't need [to assume] that Γ is congruence. We only need—it's arbitrary lattice is okay, yeah.

**中文**  举例来说，在〔?Yier〕的论文中，在〔?Yier〕的论文中，他用的是微分几何。他用微分几何证明了它。而对此，由于 G 模 Γ 是紧的，所以它只依赖于具有非零上同调的酉表示。但在早年，这个理论发展得不够好，所以他们得到较弱的结果。在余紧情形，我们不需要 Franke 滤过。在这种情形，紧的情形，在紧的情形，我们不需要假设 Γ 是同余的。我们只需要——任意格都可以，对。

## b043 · [t=00:49:21]–[t=00:50:13]

**ASR 原始（未校）**  So in this case, I think we don't need the argument here. You only need to know the minimal, you just need to estimate the RG. But in early years, this RG is not calculated yet. So in this case, co-compact case is, don't use all the arguments. Pardon? This is not a good presentation. Okay. Thank you.

**English（轻校）**  So in this case, I think we don't need the argument here. You only need to know the minimal—you just need to estimate the r_G. But in early years, this r_G is not calculated yet. So in this case, [the] co-compact case, [we] don't use all the arguments. Pardon? This is not a good presentation. Okay. Thank you.

**中文**  所以在这种情形，我想我们不需要这里的论证。你只需要知道最小的——你只需要估计 r_G。但在早年，这个 r_G 还没有被计算出来。所以在这种情形，余紧情形，不需要用到所有这些论证。请再说一遍？这不是一个好的报告展示。好吧。谢谢。

