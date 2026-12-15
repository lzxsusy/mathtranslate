# Nikita Nekrasov, BIMSA 2024, Integrable Many-Body Systems and Gauge Theories · 第 3 讲（3/5）— 英文转写

全讲时长 01:30:55（5455 s）；本文件覆盖 00:00:00–01:30:54。
英文为 faster-whisper large-v3 转写 + `BLK-005_p03_fixes.tsv` 纠错后的结果，
口语未做书面化改写。本课程为黑板讲座，无讲义页，故源码 `page`/`anchor` 留空，
`section` 指向 `notes_map.md` 的课程大纲；逐块元数据见 `alignment.jsonl`。


## §1 开场：从 4、5、6 维超对称规范理论到多分拆上的统计模型

**[00:00:00–00:01:07]** §1 开场：从 4、5、6 维超对称规范理论到多分拆上的统计模型 · 引子

Okay, so it is time to continue. Why so sad? There is a lot of optimism in young eyes, so Professor Nekrasov is going to continue his course, and the rest you know better than me. Actually, this is not what I meant to say. Okay, so today we turn the page and introduce a new cast of characters, which will...

**[00:01:07–00:01:51]** §1 开场：从 4、5、6 维超对称规范理论到多分拆上的统计模型 · 引子

which will hopefully turn out to be the cast of all characters. And so eventually we'll reunite the second half of the course with the first half of the course. So to speed things up, I will make a jump. So what I'm going to talk about is supersymmetric gauge theory in 4, 5, 6.

**[00:01:54–00:02:35]** §1 开场：从 4、5、6 维超对称规范理论到多分拆上的统计模型 · 引子

dimensions, but I will spare you the details and translate it to a class of statistical mechanical models, but I will skip the word mechanical. So we will be studying essentially probability measures or complexified probability measures. Actually, I noticed that in this corner something happens.

**[00:02:40–00:03:23]** §1 开场：从 4、5、6 维超对称规范理论到多分拆上的统计模型 · 引子

measures on the set of multi-partitions. So this way we'll make contact with several lectures at the school, for example, a lecture by Professor Shlosman, who just arrived, and also a lecture by Sasha Veselov, and also, of course, lectures by Professor Kunkov. So these measures...

**[00:03:24–00:03:55]** §1 开场：从 4、5、6 维超对称规范理论到多分拆上的统计模型 · 引子

will depend on many parameters. And so it will take some time to introduce all the details. So I apologize. If you've never seen them, I'm sorry for you. But if you've seen them and you kind of get used to them, you learn to love them. So these are very interesting natural measures. Also related to the lecture by Grisha Olshanski yesterday, of course.


## §2 分拆、杨图、杨图边界与特征标 χ_λ(q1,q2)

**[00:03:55–00:04:42]** §2 分拆、杨图、杨图边界与特征标 χ_λ(q1,q2) · `ChN §6.2 p.22` · 定义

Okay, so let me first, so what are the multi-partitions? So let's first, let me remind you what are the partitions. So partitions are denoted by letter lambda, and they are, there are many, many ways to think about them. So one is to say that this is a collection of non-negative integers, and so it is a partition, so in this way this is a partition of an integer number,

**[00:04:42–00:05:33]** §2 分拆、杨图、杨图边界与特征标 χ_λ(q1,q2) · `ChN §6.2 p.22` · 定义

which is denoted usually as absolute value of lambda, it's called the size, which is just the sum. And then the number of integers in the sequence is called the length. Now they can, geometrically, we can visualize them by drawing a diagram. It's called the Young diagram. So this is what you saw many times already. So it's a picture.

**[00:05:33–00:06:36]** §2 分拆、杨图、杨图边界与特征标 χ_λ(q1,q2) · `ChN §6.2 p.22` · 定义

where now we introduce a collection of boxes so the total number is equal to the size and the number of boxes in the first row is lambda 1 the number of boxes in the second row is lambda 2 and so on and we can coordinateize so introduce labels to keep track of individual boxes so my notations are flip compared to Sasha's notation. So index i goes vertically, so i labels rows and j labels columns. And so this is the box with coordinates i, j. And so sometimes we'll write that the box belongs to lambda, meaning a box is really just a pair of non-negative integers. And so saying that the box i, j

**[00:06:36–00:07:11]** §2 分拆、杨图、杨图边界与特征标 χ_λ(q1,q2) · `ChN §6.2 p.22` · 定义

belongs to lambda is the same thing as to say that the integer J is between 1 and lambda I. And you can also flip, so do the reflection along the diagonal and get a Young diagram of a different partition, which is called lambda transposed, and this is defined by this relation.

**[00:07:12–00:07:42]** §2 分拆、杨图、杨图边界与特征标 χ_λ(q1,q2) · `ChN §6.2 p.22` · 定义

So the boxes of lambda and lambda transpose have coordinates which are just exchanged. So there is a finite number of partitions of given size, but of course, we don't restrict the size. It's an infinite set. And it's a set which can be organized in the graph. So this is called Young diagram.

**[00:07:50–00:08:21]** §2 分拆、杨图、杨图边界与特征标 χ_λ(q1,q2) · `ChN §6.2 p.22` · 定义

And just by looking at this picture, you can see that you can define some kind of a growth process where given the partition, given the Young diagram, you can attach a box to this diagram and produce another diagram, or you can remove a box. And so there is a procedure, so you start with nothing, and to nothing you can attach just one box.

**[00:08:21–00:08:58]** §2 分拆、杨图、杨图边界与特征标 χ_λ(q1,q2) · `ChN §6.2 p.22` · 定义

so the first two vertices of this graph and then to one box you can attach a box to the right or you can attach it from below and then from here you can either continue this way or you can go up here and if you like we can orient it and so it continues indefinitely so this is

**[00:09:06–00:09:42]** §2 分拆、杨图、杨图边界与特征标 χ_λ(q1,q2) · `ChN §6.2 p.22` · 定义

Young graph. So it's an infinite graph whose vertices are partitions and two partitions are connected by an edge if there is a way to obtain one from another by adding or removing a box. And if you want to know your options given the partition, so this is partition lambda, so if I'm already sitting somewhere in Young graph and I want to know where can I go from here,

**[00:09:43–00:10:23]** §2 分拆、杨图、杨图边界与特征标 χ_λ(q1,q2) · `ChN §6.2 p.22` · 定义

So by looking at the diagram, I see that there is a certain number of corners where I can attach the box. So the collection of these boxes, I will call the positive boundary of lambda. And there is a certain number of boxes which can be removed. So this will be called the negative boundary of lambda. And we can compute the number.

**[00:10:23–00:10:58]** §2 分拆、杨图、杨图边界与特征标 χ_λ(q1,q2) · `ChN §6.2 p.22` · 定义

I mean, the number, the cardinalities of these two sets can be pretty random, but there is an index, there is a topological invariant, which says that the number of positive boundary minus negative boundary boxes differ exactly by one. So if you just start from here, these two match, these two match, these two match, and then this one is not matched.

**[00:10:58–00:12:03]** §2 分拆、杨图、杨图边界与特征标 χ_λ(q1,q2) · `ChN §6.2 p.22` · 定义

There's a further way of kind of capturing the information about the shape of the diagram, and that's a character of the diagram, which I will also denote sometimes as chi lambda of 2 in determinants q1 and q2, and this is just the sum over the boxes in the diagram, q1 to the power I-1, Q2 to the power of J-1. So if you know, if you give it this function, you can reconstruct the partition and vice versa. It's a definition, yes. Well, it is also a theory. Yes, very, very good. To formulate the theorem, I need to give you yet another definition of what partitions are.


## §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应

**[00:12:03–00:12:38]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

And so this becomes, so this definition becomes kind of meaningful because if we identify lambdas, partitions with the set of monomial ideals in the ring of polynomials into variables of finite codimension, so of codimension absolute value of lambda. So from the lectures of Andrei, you know everything.

**[00:12:38–00:13:36]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

there is to know about this ring and so today he was explaining to you what does it mean to sit at the origin what's the resolution of the skyscraper shift at the origin and it was actually perfectly illustrated by the attempt of the chairman to stop the talk so if you want to fix the moment in space and time In algebraic geometry, you cannot just say that I'm going to sit here. You have to say that I'm sitting here, but if I make a step, I will be multiplied by the function which vanishes in this direction. And if I make that step, and so this is dense of the resolution. And that's what we're going to do now to understand these boundaries.

**[00:13:36–00:14:17]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

So, okay, so what's the monomial idea? Monomial idea is the ideal which is generated by monomials, so it means that for some integers A and B, and the requirement that it is of finite co-dimension, so it has several generators, so there are several generators, so I goes from 1 to, I don't know, there is some number of generators.

**[00:14:18–00:14:49]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

And so to understand what it takes to make the ideal of finite co-dimension, we need to... Okay, now I need to borrow the picture from Andrei's talk. So I'll draw it again, except that I will change the notation from X to Z. And we will achieve X to Z by doing this, of course. So this is the monomial 1, and this is the monomial Z1.

**[00:14:49–00:15:56]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

and this is monomial Z2, Z1 squared, and this is Z2 and so on, and so I apologize, I lack the patience to draw a more realistic ideal, but whatever, so if you have an ideal which is, if you have a monomial which is in this ideal, so somewhere here, Z1 to the power A, Z2 to the power B, then everything which is to the right and above of it will be an ideal by definition of ideal is what is invariant under the multiplication by polynomials so if this is an ideal then any monomial multiplying it will be also an ideal so if you have some set of generators they will cut out certain portion of this positive quadrant and now if I want the complement to the shaded region to be

**[00:15:57–00:16:34]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

finite, then it means that it has to come up here somewhere, it has to come up here somewhere, and so if you draw this boundary, you will see something which looks like a Young diagram, except that it is flipped upside down. So that means that among those A, I, B, I's, there must be one where B is 0, and there must be one where A is 0.

**[00:16:34–00:17:24]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

But now, more importantly, if you look at this picture, you see now what is the meaning of the blue boxes. So the blue boxes are these guys. So this is... Okay, so the monomial ideal is actually generated by... Okay, if I'm... So it is generated by monomials of this form, when I goes from 1 to the...

**[00:17:24–00:18:09]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

The length of the partition. And so the boxes in the outer boundary are precisely the generators of I lambda. So Young diagram itself represents the quotient. So the Young diagram, so the expressions, the monomials of the form Z1 to the power I minus 1, Z2 to the power I, J minus 1, when I and J belong to the partition.

**[00:18:09–00:18:49]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

They, if you like, they can be chosen as a basis of the quotient space, and that's the space, let's call it K sub lambda, and this finite dimensional by the requirement of the dimension being the size of lambda. So the maximal value, given I, J can achieve is lambda I.

**[00:18:49–00:19:19]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

And so if I make this one, so the exponent make one higher, then I'm already inside the ideal, and that's in fact the generator. And so these are the generators. Now, the actual number of blue boxes is smaller than, could be smaller than the list here, because this is a...

**[00:19:19–00:19:50]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

It's an exhaustive list, but it's not minimal. So the blue boxes are a minimal set of generators. What I mean by what I just said was that in this list, there is a box in this, there is this box, which is not needed as far as the ideal is concerned, because this is already generated by this blue guy. Now, what about the red guys? Well, usually...

**[00:19:50–00:20:29]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

So these are generators. So there are generators, but there are also relations. So if you look at this box here, it can be obtained by multiplying this blue box by some power of Z1, and it can also be obtained by multiplying this polynomial by some power of Z2.

**[00:20:29–00:21:03]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

So there's a relation in this ideal which connects things which are generated by different generators. And so these corner boxes which I denote there in the red are in one-to-one correspondence with these relations. And so bottom line is that ∂+ corresponds to generators of the monomial ideal associated with lambda.

**[00:21:03–00:21:45]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

and ∂− associated with the relations. So now, to make this, well, not exactly that, sorry. Yes, yes, so that's what I said, one-to-one correspondence. So there's one-to-one correspondence with this box and that box. I just thought, I like to, historically, it just happened historically, is that...

**[00:21:45–00:22:16]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

If you like young diagrams and you think about how they change, so these are the boxes you care about because this is what you remove, this is what you add. But in the formulas which we will be dealing with, we actually deal with those boxes which are always outside. But these ones are related by just shift by Q1, Q2. So now, another...

**[00:22:16–00:23:37]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

way of saying what does it mean to be a monomial ideal it means that it is invariant under the C-star cross C-star action which rotates Z1 and Z2 and therefore this quotient space becomes a representation of this two-dimensional torus and this character is it is the character of C star cross C star action on K lambda. So this is a theory now. The theory which is proven by just direct observation of this picture. So the monomial which sits here is the eigenfunction of this torus with the eigenvalue T1 to the power of I minus 1, T2 to the power of J minus 1. And I chose

**[00:23:38–00:24:18]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

Letters Q1 and Q2 instead of T1 and T2 to confuse Vanya, so that's fine. All right, but what about these generators and relations, and what's, is there a way of measuring, somehow enumerating, you know, keeping track of these blue and red boxes? It turns out, yes, there is a way to, so could you say it louder? So this vector space, K sub lambda, it's a vector space.

**[00:24:18–00:24:56]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

which is a representation of this two-dimensional torus. Not every space is a representation of it. No, I mean, okay, so if, yes, yes, as a billion group, a representation splits into some of one-dimensional representation. But not every ideal in the realm of polynomials will lead to a representation of torus. Because if you take the ideal generated by, let's say, Z1,

**[00:24:56–00:25:29]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

to 5 plus Z2 and Z2 cubed, for example, it will not be an invariant on the direction of the torus. So in fact, so the torus will move it to another ideal. So if you think about the space of all ideals, the torus acts on the space of all ideals, but some of them are invariant. And so these are, and these are precisely I-lambdas. This is not monomial, which is the same thing, it's synonymous to not being torus invariant.


## §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调

**[00:25:31–00:27:10]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

Okay, so now I need to introduce another quantity which is related to chi, which is 1 minus, which I claim it is precisely the sum of, so this virtual character keeps track of the, sorry, I should have used the colors. This is from the colorblind days, where I use the notation for the content. So this is the refined version of the content used by Sasha Veselov. So the content of the box ij is a linear function of i and j with slopes log q1, log q2. And so I claim that knowing the character of the partition by doing this algebraic manipulation, you'll extract

**[00:27:10–00:28:35]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

2 characters, so one with the plus sign, one with the minus sign, and those will give you precisely those blue and red boxes. And that's essentially just repeating what I said about the generators and relations. So you already know this, actually. You have seen this an hour ago. So this is essentially the calculation of causal resolution but with the level of characters so so there is one so suppose lambda was empty for example nothing so then s lambda is equal to one and that's just the fact that for for empty partition there is one box which you can add and that's that's one which is here so

**[00:28:35–00:29:58]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

It's easy to understand what is the ratio of s lambda divided by 1-q1, 1-q2. Well, this is just the sum of all ij such that z1 to the i-1, z2 to the j-1 belongs to the ideal of q1-1, q2 to the j-1. Why is that? Well, what did I do? I just computed, so I took This quantity, which is just the sum of overall positive monomials. And then I subtracted chi lambda, which is the sum of all monomials which are inside my Young diagram. So the remaining monomials here are precisely the ones which were in ideal. Now let me try to represent this ideal in terms of generators and relations. So every generator

**[00:30:00–00:30:50]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

spans a cone. I think it's a cone in your sense, right? You had cones, right? Yes. So there is a cone. So for every blue box, I draw, so let me draw it like this. So this is the sum over blue boxes. So every blue box, you know, spawns children. So these children are the monomials which are divisible by this box. And so this is the...

**[00:30:50–00:31:22]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

The sum is the character of all monomials which are spawned by the generators. But in the actual ideal, I've counted certain monomials more than once. So there are children which I shared, joint custody. So everything which is here is already counted by the descendants of this monomial and descendants of this monomial. So I'm subtracting them.

**[00:31:23–00:32:42]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

Say it again? Yeah, so, well, no, there are, of course, custody battles because some can be claimed by many parents, but if I do kind of start from here and subtract one by one, then it comes to a peaceful resolution. And so there is a factor of Q1 and Q2 precisely because of what Ksenia observed, that I'm I'm looking at the internal corners and they are related by a shift to the ones outside. Okay, so this is clear. So now there is a little bit of homological algebra. So this is some identity of characters, but there is also what's now called categorification.

**[00:32:42–00:34:10]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

there is a complex, actually maybe a tautological complex associated to the partition lambda and that's a complex I should rather, actually I should put here space Q and here space lambda of Q where Q is C2 and I always make this mistake. It is probably the dual space to the space on which my polynomials are functions. Maybe not. So what is this? So this is sigma and tau, or like differential G1 and G2. And so G1 takes a representative of this quotient space.

**[00:34:16–00:35:49]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

and multiplies it by the coordinates, so Z1, K, Z2, K and projects down to the quotient and puts 0 in here and G2 takes the triple K1, K2 and the number U and sends it to, I guess, U plus Z2, K1 minus Z1, K2. Right. So it is easy to check that the composition is equal to zero. And I mean, if you were careful, if you watched Andrei carefully, this part is part of the Koszul complex. Essentially, it's a multiplication by a vector, then external multiplication. Follow the definitions. Let's not worry about it.

**[00:35:49–00:36:28]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

Well, see, so this is, what do you mean? It appears here, so it's part of this map. Well, now the question is, what is the cohomology? So this complex has interesting cohomology, and this cohomology is trivial in degree 2, and it's non-trivial in degrees 1 and 0. And so the claim is that this is precisely the character of...

**[00:36:28–00:37:07]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

The first cohomology of this complex, and this is the character of the zero cohomology of this complex. No, character. So a character is a representation of the torus. This complex is, the important thing is that this is C star cross C star equivariant. So every term in this complex is a representation of the torus. Here I take the trivial representation.

**[00:37:09–00:37:48]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

The map is equivariant. So Q is taken to be a defining representation of this torus. Yes, what's the question? Because it's a covariant, the cohomology will also be representations of the torus. So that's the... Sorry, not this. This is what I meant. This is actually the cohomology.

**[00:37:48–00:38:56]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

The character of the character of H1, and this is the character of H0. Well, think about it. Let's do it on this picture. So what is the cohomology in degree 0? So this is just the kernel of D1. It's just the kernel of D1. So what is the kernel of D1? Well, these are the elements of the space of my quotient space, that is to say, some linear combinations of the boxes which vanish when you multiply them by Z1 and vanish when you multiply them by Z2. Vanish in the quotient space. So how does Z1 and Z2 act? Well, multiplication by Z1 simply shifts you one position down and multiplication by Z2 shifts you one position to the right.

**[00:38:57–00:39:42]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

So this box here, for example, vanishes when you multiply it by Z2, but it still doesn't vanish when you multiply it by Z1. But these red ones, they have nowhere to go. Sorry, what do you mean? You mean you need to move the picture or you want... Okay. So I've just shown that the kernel of the differential Z1 is precisely spanned by the vectors corresponding to the red boxes.

**[00:39:43–00:40:15]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

And so that's... And so this is the character of H0. I'm not sure about my shift by Q1, Q2, but... And it is a little bit less obvious, but I invite you to check that this character... See, when I computed this quantity for you, I called it a virtual character. It's not a character of vector space because...

**[00:40:15–00:40:45]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

Some exponents come with plus sign, some exponents come with minus sign. But it's a virtual representation of the torus, and it is a difference of two actual representations of the torus. And now I've presented to you what are these representations. This is H1 and this is H0. And the fact that there is no cohomology in degree 2 is a cute exercise in Lagrange interpolation formula.

**[00:40:49–00:41:34]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

also known as discrete differences. Yes. I apologize. Okay. So now that we've somewhat familiarized ourselves with partitions, I can hit you with multi-partitions. You know, we are told that we should live on multiple planes of reality, and so the good object to study is not one... I mean, you can have a lot of fun just working...


## §5 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子

**[00:41:34–00:42:26]** §5 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子 · `ChN §6.4 p.26` · 定义

on the set of just partitions. But for, we will need multi-sets. So now I have to, sorry, multi-partition is just a collection of partitions. Alpha will belong to some finite set, which we will specify later. Okay, now the measures. So what are the measures?

**[00:42:30–00:43:25]** §5 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子 · `ChN §6.4 p.26` · 定义

So ultimately what we want to do, we want to compute some kind of partition function, which will be the sum over the multi-set of partitions. And so there will be a measure which depends on the shape of these partitions and will depend on some parameters. Typically there will be some set A. So now there are three theories. So cohomological, k-theoretic.

**[00:43:25–00:43:54]** §5 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子 · `ChN §6.4 p.26` · 定义

and elliptic. And the only difference is that in cohomological theory, you use rational functions. In k-theory, you use trigonometric functions. In elliptic theory, you use elliptic functions. And there are limits reducing elliptic theory to anything below. And so I can write formulas maybe in the elliptic category.

**[00:43:55–00:44:49]** §5 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子 · `ChN §6.4 p.26` · 定义

To begin with, so in physics language, this would correspond to the four-dimensional, five-dimensional compactified in a circle, and six-dimensional theory compactified on an elliptic curve. So to motivate, well, the origin of these measures is from localization in elliptic

**[00:44:54–00:45:35]** §5 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子 · `ChN §6.4 p.26` · 定义

homology of some moduli spaces and these are moduli spaces of solutions some partial differential equations the equations are defined on R4 and so this R4 plus the two dimensions of the elliptic of the elliptic curve they make this 6 and if you do K-theory there is a hidden circle there and that gives you 5

**[00:45:47–00:47:05]** §5 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子 · `ChN §6.4 p.26` · 定义

Right. Well, you see, the cohomology theories are associated with groups. And so you need group law. And if you classify possible group laws, the elliptic curve is where the buck stops. Which doesn't mean that we cannot have six-dimensional theory compactified on the higher genus surface. It's just that the genus of the Riemann surface, will be encoded in the set A. So, okay, so I promised you a bag of tricks. I have many tricks. It's just that I'm giving you, I'm just, you know, I'm taking some, you know, only one pile of them. But indeed, there are measures associated with higher genus.

**[00:47:05–00:47:44]** §5 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子 · `ChN §6.4 p.26` · 定义

surfaces, but they are, they only, they express in terms of the rational functions, so they only admit homological treatment, so there is no even K-theoretic version of it, as far as I know. Okay, so, I did not explain this, no, I did not explain this. Yeah, yeah.

**[00:47:44–00:48:19]** §5 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子 · `ChN §6.4 p.26` · 定义

No, it's just that this curve is not the curve which encodes the type of the measure. It's the curve encodes the type of the set A. I did not explain. I mean, I didn't write a single formula yet. So mu, so what, I mean, there is a lot of, a lot of details in the set of indices here and what kind of measure is there.

**[00:48:21–00:48:56]** §5 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子 · `ChN §6.4 p.26` · 定义

Okay, the question, so the formulas tend to be pretty, pretty, pretty long, so maybe it's easier to start with a simple example and then go up in complexity. So let me start with an example where my set A will be just a set of integers from 1 to N, and they will be treated on equal footing, so I call them colors.

**[00:49:00–00:49:38]** §5 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子 · `ChN §6.4 p.26` · 定义

And so my measure in this case will, so the parameters, so this example is called A_0-hat example. So the parameters are the collection of complex numbers, so this N is this, and three additional complex numbers, which I will actually make into four, but require that they sum to zero.

**[00:49:41–00:50:18]** §5 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子 · `ChN §6.4 p.26` · 定义

And the last parameter, Q, which I will denote by q, so as not to confuse it with Q1 and Q2. And it's going to be the elliptic curve parameter, although it is not obvious from the outside that there is any relation to the elliptic curve here. So this is denoted by e^{2πiτ}. So these are my parameters.


## §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和

**[00:50:21–00:51:17]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

And on the measure, in this case, okay, so there will be, first of all, just a sum of all sizes. So once again, the random variables are just a collection of N partitions. Now I need to look at my notes. All right, so we have the product over ij.

**[00:51:19–00:52:28]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

in lambda, beta. So my product is over pairs of indices alpha and beta, but here I'm taking the product over boxes in only one of the two diagrams, which I can associate to this thing. But the contribution of this box knows about the other diagram. And I can put here a theta function. And theta function will... So when I write theta of x, Depending on whether I'm in cohomological k-theoretic or elliptic theory, this could be x, it could be 1 minus e to the minus x, or it could be the product, 1 to infinity, 1 minus p to the n minus 1 e to the minus x, 1 minus p to the n.

**[00:52:28–00:53:17]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

e to the x. So the elliptic theory depends on its own, on another parameter, p, which is the, so this is another elliptic curve which has nothing to do with this elliptic curve. So I don't even count it in my parameters because it's just part of the ground field. All right, and okay, now, so I should have written this in this form.

**[00:53:17–00:54:52]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

In a smarter way, this is the product ij epsilon 3 plus the same thing times, unfortunately I have to go to this board, product over ij of the diagram alpha, and there is something like a conjugation going on here, so it's lambda j alpha. Sorry, this is lambda transposed. So one thing which you can always remember, so lambdas have index i and lambda transposed have index j. So that's my bookkeeping. Right. So transposed 1 minus i plus epsilon 2 j minus lambda beta i. And here's plus the same thing. Okay.

**[00:54:52–00:56:10]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

So it looks pretty terrible, but it is actually not that bad. There is a way to understand this. So let's first, so in this product, there are terms when alpha is equal to beta. So in this case, so if alpha is equal to beta, then the quantities which appear here have a name. So if I'm sitting at the box i, j, then, so lambda i is the number of boxes in this row, so the quantity lambda i minus j is the number of boxes to the right of that box. It's called the arm. And similarly,

**[00:56:12–00:57:22]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

there is the number of boxes in this column is lambda J transposed and so this quantity lambda J transposed minus I is called the leg of the box IJ so what we have here are the generalized arms and legs so this is arm plus one and this is minus leg except that For general, so if I have a pair of diagrams, I can actually define, I can define the arm and leg of the box of one diagram relative to another diagram. So sometimes this quantity can be negative. Now, there's a special case of these measures. So this is what happens when alpha is not equal to beta, right? So for example, this is alpha, this is lambda alpha, and this is lambda beta.

**[00:57:22–00:58:04]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

So then typically you will have both positive and negative expressions. You may also get zero, but when alpha is equal to beta, you never get zero. Oh, I'm sorry. Oh, I'm sorry. I'm sorry. Most important thing. My parameter is A. So everywhere I should add A alpha minus A beta. A alpha. Otherwise you might get zero in denominator. And here the claim is that for, so claim.

**[00:58:06–00:58:55]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

theorem, if you like. Is there interaction between what? Yes, yes, you see it. So I have lambda beta, lambda alpha. A alpha minus A beta. So no, of course they interact. So one way which Young diagrams have not been presented here, I think, yet. Did you have this picture? Not yet. So, okay. So, okay.

**[00:58:55–00:59:28]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

So one way to think about this ensemble is that you have diagrams. So Young diagram, if I rotate it by 135 degrees, it will look like a, well, I call it a bag of, a pile of bricks thrown into the cart, the gardening cart, which grow over points A1, A, N.

**[00:59:28–00:59:59]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

And these points are actually complex, so think of this complex line. Say it again. Well, my drawing is bad. Yeah, so, I mean, these are rectangular bricks, sorry. And in some sense, the sizes of the sides are epsilon-1 and epsilon-2. Okay.

**[01:00:00–01:00:48]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

It should be epsilon 1, epsilon 2, but sometimes it looks like it's epsilon 1 minus epsilon 2. It's actually complex. So actually what happens is that on complex plane, you have a growth process which starts with seeds at the points a1, an, and the growth is with steps epsilon 1 and epsilon 2. So these are points.

**[01:00:48–01:01:29]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

So this is A1 plus epsilon 1, A1 plus 2 epsilon 1, A1 plus epsilon 2, A1 plus epsilon 1 plus epsilon 2, and the diagram, Young diagram is just the boundary of this process, maybe actually, sorry, the boundary is somewhat outside. And so this, and these boundaries somehow interact, so there is some kind of potential.

**[01:01:34–01:02:17]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

So there's some sort of potential between, which sort of attracts or repels the corner boxes which we discussed earlier, the blue ones and the red ones. So this is some kind of dipoles, some kind of dipole interaction. So it's a discrete process, so my charges are allowed to occupy only certain positions.

**[01:02:17–01:03:00]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

But if you, you know, decipher these points, you get something like Coulomb gas, actually, but Coulomb gas of dipoles. Now, there is, of course, a simplest case. So this formula makes sense, makes perfect sense for N equals to 1. So if N equals to 1, we can simplify. So there is no, there are no A's in this case. So then we'll have just the sum over a single Young diagram, Q to the power of lambda, and then the product.

**[01:03:00–01:04:43]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

of the boxes in a single box. So then we'll just have theta of epsilon 1 minus lag of the box plus epsilon 2 arm plus 1, epsilon 1 lag plus 1 minus epsilon 2 arm. Now, yes, epsilon 3 is called adjoint mass for the initiated. And so is epsilon 4, which is negative epsilon opposite 3 plus epsilon 3. So there is a symmetry. It's not obvious, but there is a symmetry which exchanges. So there are interesting symmetries of this expression. You can exchange epsilon 1, epsilon 2. You can exchange epsilon 3 with epsilon 4. Epsilon 4 is defined through this relation. Now, remarkably, this can be summed up. I will not bother you with the formula for the elliptic case.

**[01:04:43–01:05:51]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

So in the rational case when theta is just this argument, this is summed up to the remarkably simple formula. So this is the denominator which you saw in Senya's talk. So this is 1 over the... So if epsilon 3 were equal to 0, This is the conspiracy of this formula. If epsilon 3 is equal to zero, then there is a complete cancellation. So it becomes just a uniform measure, and then you're just counting partitions with a weight by their size. So this is what you would have gotten, and that's the famous Euler computation reproduced by Professor Shlosman a couple days ago.

**[01:05:51–01:06:43]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

But if epsilon 1, epsilon 2, epsilon 3 are non-zero, then it turns out it's not very much different. So it's just a complex power. What do you mean? Only an exponent, yes. Only an exponent. And so there is a, what's my time constraint? Okay. So there is an interesting story about this formula. So there is a special case.


## §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调

**[01:06:45–01:07:32]** §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调 · `ChN §6.8 p.29` · 例

This is the full formula. This is N equals 1, so it's not the most interesting case. Okay, maybe I should not spend too much time on it. So there is a special case which is related to the representation theory of a symmetric group. In this case, this measure, let's say epsilon 3 goes to infinity.

**[01:07:32–01:08:46]** §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调 · `ChN §6.8 p.29` · 例

and Q goes to 0 such so that epsilon 3 squared Q is fixed. So, limits, limits, interesting limits. So, then this measure simplifies and it becomes the Plancherel measure studied by Vershik and Kerov. So this is the famous hook formula. So this is the product over the boxes of 1 over the hook length squared. So what is the hook? The hook is the arm plus the leg plus 1. And so if you don't take the limit epsilon 3. So they started, yeah, I mean, they were interested in what's called the microcanonical ensemble where they fixed the size of Young diagram.

**[01:08:46–01:09:18]** §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调 · `ChN §6.8 p.29` · 例

and send it to infinity, right. So we work, so in physics, there are two sometimes equivalent approaches. You can work in the canonical ensemble, in the grand canonical ensemble, where you don't fix the size, but you fix the fugacity. And then sending the size to infinity corresponds to taking the limit when the fugacity goes to infinity. And so it's equivalent. So you can get the limit shape.

**[01:09:18–01:09:48]** §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调 · `ChN §6.8 p.29` · 例

from that. Yes, so one of the stories of this whole, I don't know, tale or ballad is the study of the asymptotics of these measures when the parameters epsilon 1 and epsilon 2 or epsilon 2 go to zero. So that's the story of limit shapes. So limit shape in this language would be

**[01:09:55–01:10:49]** §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调 · `ChN §6.8 p.29` · 例

When you send epsilon 1 to 0, keeping lambda fixed. So more generally... Sorry. Yes. No, no. Yes, please. Of the symmetric product. Right. Yeah, so this is something like the elliptic genus of C2. Not elliptic genus, but this is like homological expression.

**[01:10:50–01:11:29]** §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调 · `ChN §6.8 p.29` · 例

So if you do it in elliptic homology, what is trivial doesn't look trivial on the blackboard. It's something like a plethystic exponent, which is what symmetric product does. Yeah, it's... Okay, for the experts, let me explain. So this is... We're not alone. So we think that we live in R4, which is C2, but it's not just C2. It's a C2 which sits inside C4.

**[01:11:29–01:11:56]** §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调 · `ChN §6.8 p.29` · 例

And so, you see, I have four parameters, epsilon 1, epsilon 2, epsilon 3, epsilon 4. So there is a four-dimensional space hiding in this story. And our C2 is just a sliver of the reality, just a two-dimensional plane inside a four-dimensional space on which acts a three-dimensional torus. Three-dimensional because I have a constraint. And so this is the...

**[01:11:58–01:12:26]** §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调 · `ChN §6.8 p.29` · 例

So it's a three-dimensional torus. It's a torus of SL_4. So it's something which preserves the volume form. And so it's C2, which is kind of abstracted. It's C2 with a bundle, a precisely bundle over it, two-dimensional bundle, and epsilon 3, epsilon 4 are the weights of this bundle. Okay, so the way contact with stars should work.

**[01:12:29–01:13:38]** §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调 · `ChN §6.8 p.29` · 例

Okay, I did, yeah, I did not explain much, so this is, what Andrei said was that this is actually an integral sum over N, 0 to infinity, Q to the N, and then this is, there is an integral, integral in the sense of elliptic homology, integral, elliptic, over the Hilbert scheme of N points on C2 of the equivariant Equivalent Euler class, or Chern, so what would it be? It would be like, okay, in the language that Andrei was using, it's the integral of the wedge of exterior algebra of the cotangent bundle. And so this is, of course, minus 1 to the i, and, yeah, yeah, let me just, so if you didn't put here anything, and if you remember his lecture, that would be, that means that you are,

**[01:13:38–01:15:02]** §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调 · `ChN §6.8 p.29` · 例

and so on and so forth. And so on and so forth. And so on and so forth. And so on and so forth. And now you can ask, how come I've broken the symmetry between 3 and 4, but because of the symplectic nature of, because it's a symplectic manifold, well, you can check from this formula that actually you can exchange it for 3 epsilon 4. Yes, yes, it's because of T star. Yeah, because of T star. Well, okay, this is, okay, T star is actually an effective description for something more profound, but it's...

**[01:15:02–01:15:42]** §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调 · `ChN §6.8 p.29` · 例

For the purposes of this calculation, it's because of this stuff. So the way I wrote it here, this works already in elliptic homology. So think of this as a class in elliptic homology. So this is the denominator. So denominator comes from the tangent space to the Hilbert scheme itself.

**[01:15:42–01:16:30]** §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调 · `ChN §6.8 p.29` · 例

and then the numerator comes from whatever class you want to integrate. It was an original formula. Okay, so to make, okay, so for general N, life is not so simple. In fact, already for N equals to 2 and, right, for N equals to 2, this partition function already describes conformal blocks.


## §8 N=2 配分函数、椭圆曲线上的共形块与极点抵消

**[01:16:34–01:17:44]** §8 N=2 配分函数、椭圆曲线上的共形块与极点抵消 · `ChN §6.7 p.28` · 注

of 2d CFT on the elliptic curve with the parameter Q with one puncture. So if Stas were to do what he was doing yesterday on the two-dimensional torus as opposed to a domain, and he had a specific defect inserted there, and he took a continuous limit, and then he managed to factorize it into the product of holomorphic and antiholomorphic objects, the holomorphic object would turn out to be, I'm sorry, I erased half of it, okay. How to what? Yeah, you have pairs of Young diagrams, pairs of Young diagrams. N equals 2 means pairs. Okay, since I have only like one minutes left, right, so as yesterday was explained, everything is related to everything, so pairs of Young diagrams are related to representation theory of GL_2-hat.

**[01:17:44–01:18:18]** §8 N=2 配分函数、椭圆曲线上的共形块与极点抵消 · `ChN §6.7 p.28` · 注

And inside the GL_2-hat, there is SL_2-hat, and there is Drinfeld–Sokolov, which gives you Virasoro out of SL_2-hat, which is the symmetry of the Liouville theory. So this is, I mean, it's roughly the explanation. Okay? So there is a part which, so one Young diagram is almost trivial because it corresponds to just a free boson, free boson. And so that's why this is Liouville, Liouville.

**[01:18:18–01:18:51]** §8 N=2 配分函数、椭圆曲线上的共形块与极点抵消 · `ChN §6.7 p.28` · 注

Liouville plus free boson, actually. So we need to decouple these factors. Okay, so tomorrow we'll introduce a new tool for studying these partition functions and studying expectation values there, which this new tool is called the QQ character. So there will be, no, what? No, this is too simple. No, no, no, forget about it. Forget about it. So what do you want?

**[01:18:56–01:19:28]** §8 N=2 配分函数、椭圆曲线上的共形块与极点抵消 · `ChN §6.7 p.28` · 注

No, it's a new special function. It's a conformal block of Liouville theory. It's a special function. I mean, when Q goes to zero, it reduces to hypergeometric functions, and then you can expand the hypergeometric functions. Okay, sometimes, since I have parameters, I can play with parameters. Sometimes, if there are some rational relations between epsilons or A's,

**[01:19:28–01:20:39]** §8 N=2 配分函数、椭圆曲线上的共形块与极点抵消 · `ChN §6.7 p.28` · 注

Things can simplify. So sometimes you get hypergeometric functions just without taking limits. I want to finish by saying that you may worry that I have things in denominator, and things in denominator sometimes vanish, and sometimes you get poles. So the poles are when A alpha minus A beta plus epsilon 1 times, so poles at when I and J are both greater than 1. So, but sometimes these poles are not so bad. So they are, sorry, what do you mean? You mean that some of them actually cancel. Sometimes they cancel, right. So, for example, if epsilon 1 over, so if the ratio,

**[01:20:40–01:21:17]** §8 N=2 配分函数、椭圆曲线上的共形块与极点抵消 · `ChN §6.7 p.28` · 注

of epsilon 1 to epsilon 2 is a positive rational number, then the individual contributions will have poles, there will be poles, but they cancel. And that has to do with the fact that the fixed point set in the moduli space, for example, in the Hilbert scheme of points, is not isolated. No, this is not the way I put it.

**[01:21:17–01:22:12]** §8 N=2 配分函数、椭圆曲线上的共形块与极点抵消 · `ChN §6.7 p.28` · 注

but compact. And if you have a pole when A's are involved, then this fixed point set is non-compact and you have an actual singularity, actual pole. Okay, so let's stop. So you just... I'm finished. I have said, oh, okay. There is five minutes, but so, at least you can make... Sorry, I misunderstood your... No, no, no, I said less than ten minutes, but it's still... Okay, I see. You should at least make some, maybe conclusion, some maybe fix, yeah, what you said, because... Okay, okay, so... Some people, I believe, are lost. All right, so what are we trying to achieve here? So we are...


## §9 收尾：可观测量的方程、自旋链、预势与极限形状

**[01:22:12–01:22:53]** §9 收尾：可观测量的方程、自旋链、预势与极限形状 · 正文

So I defined some, I defined, I didn't explain where I got it from, but I defined some measure, which I can normalize on the set of multi-partitions. And we want to study expectation values of some observables by definition, so all evaluated on a lambda. So, and the claim is that there are observables

**[01:22:59–01:23:40]** §9 收尾：可观测量的方程、自旋链、预势与极限形状 · 正文

So observables are just functions on this set of multi-partitions, some functions of set of multi-partitions, for which expectation values solve interesting equations. Interesting equations. And so equations are Knizhnik–Zamolodchikov equation.

**[01:23:50–01:24:31]** §9 收尾：可观测量的方程、自旋链、预势与极限形状 · 正文

For which current algebra? Belavin, Polyakov, and Zamolodchikov. It all depends on the choice of observables, so it's a clever, I mean, it's a game. So I give you an observable, then you prove that it solves this equation. So BPZ for Virasoro, and now people pushed it to W3, maybe WN.

**[01:24:33–01:26:11]** §9 收尾：可观测量的方程、自旋链、预势与极限形状 · 正文

spin chains, so they could be wave functions of spin chains, of ADE spin chains, and also ADE hat, and the partition function itself, so Z as a function of epsilon 1, epsilon 2, if you take the limit when both epsilon 1 and epsilon 2 go to 0, has the proper normalization, has the asymptotics, so this leading singularity, depends on epsilon 3, Q, whatever parameters are left. And this is the prepotential of some special Kähler geometry. Special Kähler is one word. I mean, it's not a geometry also known as Seiberg–Witten geometry. And so, quite often, there is a family of curves with creature-aware data which

**[01:26:13–01:27:34]** §9 收尾：可观测量的方程、自旋链、预势与极限形状 · 正文

which capture these asymptotics. And the asymptotics at the level of these Young diagrams corresponds to the limit shape problem. So it's a generalization, kind of vast generalization of the Vershik–Kerov problem. And also, there are other interesting limits when epsilon 2 goes to 0 and epsilon 1 is fixed. So this partition function still keeps surprising, so there is an interesting asymptotics with less singularity, so it has an additional parameter. So that describes, well, in a sense, it describes a deformation of special geometry, and you can call it quantization, and sometimes it is quantization, and sometimes it's a classical geometry, but in a rotated complex structure.

**[01:27:35–01:28:02]** §9 收尾：可观测量的方程、自旋链、预势与极限形状 · 正文

So let's discuss it in more detail. This is a famous Cherenik mistake. It's a twist of a potential. Okay. Okay, so that was an announcement for two other lectures, one of which is kind of a half a year course. No, no, we will not go through all of that.

**[01:28:02–01:28:39]** §9 收尾：可观测量的方程、自旋链、预势与极限形状 · 正文

I believe, I believe, yes. Our goal is to connect to specifically elliptic Calogero–Moser system. I see. Or maybe, number of particles. For N, for capital N, the measure which I described with this ace, with N ace, describes the quantization and the deformation of elliptic Calogero–Moser system with N particles. N is N. No, no, there is. Yes.

**[01:28:39–01:29:15]** §9 收尾：可观测量的方程、自旋链、预势与极限形状 · 正文

There is elliptic because there is an elliptic curve. On the blackboard there is nothing, just nothing. Because these measures, they are small different measures of uniform measure. So the series is kind of dominated by the uniform measure, which is just the nth power of the Wittgen function. Oh my god, yes.

**[01:29:15–01:29:43]** §9 收尾：可观测量的方程、自旋链、预势与极限形状 · 正文

It turns out that elliptic Calogero–Moser is actually related to the A_0-hat spin chain. And it's for theta not being elliptic, yeah? Yeah, it's a rational case. It's for rational theta. So, in this famous exchange of letters with you, you wrote a formula for general beta and zaz for general Cartan matrix, but...

**[01:29:44–01:30:29]** §9 收尾：可观测量的方程、自旋链、预势与极限形状 · 正文

I don't think that at the time you knew that you could also put a fine Cartan matrix there. Because it actually requires an extra parameter. Epsilon 3 is a parameter which only appears once you have Once the Dynkin diagram of the corresponding algebra has non-trivial π_1 as a loop. So it's the additional key. Loop, π_1, has a fundamental group. The Dynkin diagram is not simply connected. H1. H1, okay. No, but it could be, yeah, okay. It corresponds to H1. It's H1, of course, of course.

**[01:30:29–01:30:54]** §9 收尾：可观测量的方程、自旋链、预势与极限形状 · 正文

Maybe Vanya will generalize it to non-abelian parameters. Maybe there is a non-abelian epsilon parameter. So then, for the monster algebras, maybe it will be a non-abelian extension. What do you call the algebras which correspond to multiple loops? Hyper-hyperbolic. Ultra-hyperbolic. Okay.
