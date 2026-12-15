# Nikita Nekrasov, BIMSA 2024, Integrable Many-Body Systems and Gauge Theories · 第 3 讲（3/5）— 英中对照

英文＝转写纠错稿，中文＝对照本课程 BLK-005 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。
本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。


## §1 开场：从 4、5、6 维超对称规范理论到多分拆上的统计模型

**[00:00:00–00:01:07]** §1 开场：从 4、5、6 维超对称规范理论到多分拆上的统计模型 · 引子

> Okay, so it is time to continue. Why so sad? There is a lot of optimism in young eyes, so Professor Nekrasov is going to continue his course, and the rest you know better than me. Actually, this is not what I meant to say. Okay, so today we turn the page and introduce a new cast of characters, which will...

好，那么该继续了。为什么这么难过？年轻人的眼里有很多乐观，所以 Nekrasov 教授要继续他的课程，剩下的你们比我更清楚。其实，这不是我想说的。好，那么今天我们翻过这一页，介绍一批新的角色，它们将……

**[00:01:07–00:01:51]** §1 开场：从 4、5、6 维超对称规范理论到多分拆上的统计模型 · 引子

> which will hopefully turn out to be the cast of all characters. And so eventually we'll reunite the second half of the course with the first half of the course. So to speed things up, I will make a jump. So what I'm going to talk about is supersymmetric gauge theory in 4, 5, 6.

它们有望成为所有角色的阵容。所以最终我们会把课程的后半部分和前半部分重新汇合起来。那么为了加快进度，我要跳一下。所以我要讲的是 4、5、6

**[00:01:54–00:02:35]** §1 开场：从 4、5、6 维超对称规范理论到多分拆上的统计模型 · 引子

> dimensions, but I will spare you the details and translate it to a class of statistical mechanical models, but I will skip the word mechanical. So we will be studying essentially probability measures or complexified probability measures. Actually, I noticed that in this corner something happens.

维的超对称规范理论，但细节我就省了，把它翻译成一类统计力学模型，不过我会把“力学”这个词跳过。所以我们将研究的本质上是概率测度，或者复化了的概率测度。其实，我注意到这个角落里出了点状况。

**[00:02:40–00:03:23]** §1 开场：从 4、5、6 维超对称规范理论到多分拆上的统计模型 · 引子

> measures on the set of multi-partitions. So this way we'll make contact with several lectures at the school, for example, a lecture by Professor Shlosman, who just arrived, and also a lecture by Sasha Veselov, and also, of course, lectures by Professor Kunkov. So these measures...

测度，它们定义在多重分拆的集合上。这样一来，我们就能与学校里的好几场讲座建立联系，比如刚到不久的 Shlosman 教授的讲座，还有 Sasha Veselov 的讲座，当然还有 Kunkov 教授的讲座。所以这些测度……

**[00:03:24–00:03:55]** §1 开场：从 4、5、6 维超对称规范理论到多分拆上的统计模型 · 引子

> will depend on many parameters. And so it will take some time to introduce all the details. So I apologize. If you've never seen them, I'm sorry for you. But if you've seen them and you kind of get used to them, you learn to love them. So these are very interesting natural measures. Also related to the lecture by Grisha Olshanski yesterday, of course.

将依赖很多参数。所以要把所有细节介绍清楚得花些时间。所以我道歉。如果你从没见过它们，那我替你遗憾。但如果你见过它们，而且有点习惯了，你就会爱上它们。所以这些是非常有趣的自然测度。当然，这也与昨天 Grisha Olshanski 的讲座有关。


## §2 分拆、杨图、杨图边界与特征标 χ_λ(q1,q2)

**[00:03:55–00:04:42]** §2 分拆、杨图、杨图边界与特征标 χ_λ(q1,q2) · `ChN §6.2 p.22` · 定义

> Okay, so let me first, so what are the multi-partitions? So let's first, let me remind you what are the partitions. So partitions are denoted by letter lambda, and they are, there are many, many ways to think about them. So one is to say that this is a collection of non-negative integers, and so it is a partition, so in this way this is a partition of an integer number,

好，那么我先……什么是多重分拆？那么我们先，我提醒你们一下什么是分拆。分拆用字母 lambda 表示，而且……有很多很多种方式来看待它们。一种是说，它是一组非负整数，那么这是一个分拆，这样它就是某个整数的分拆，

**[00:04:42–00:05:33]** §2 分拆、杨图、杨图边界与特征标 χ_λ(q1,q2) · `ChN §6.2 p.22` · 定义

> which is denoted usually as absolute value of lambda, it's called the size, which is just the sum. And then the number of integers in the sequence is called the length. Now they can, geometrically, we can visualize them by drawing a diagram. It's called the Young diagram. So this is what you saw many times already. So it's a picture.

通常记作 lambda 的绝对值，称为大小，就是求和。然后序列中整数的个数叫做长度。现在它们可以，几何上，我们可以画一个图来把它们可视化。这叫做杨图。这是你们已经看过很多次的东西。所以它是一幅图。

**[00:05:33–00:06:36]** §2 分拆、杨图、杨图边界与特征标 χ_λ(q1,q2) · `ChN §6.2 p.22` · 定义

> where now we introduce a collection of boxes so the total number is equal to the size and the number of boxes in the first row is lambda 1 the number of boxes in the second row is lambda 2 and so on and we can coordinateize so introduce labels to keep track of individual boxes so my notations are flip compared to Sasha's notation. So index i goes vertically, so i labels rows and j labels columns. And so this is the box with coordinates i, j. And so sometimes we'll write that the box belongs to lambda, meaning a box is really just a pair of non-negative integers. And so saying that the box i, j

在这里我们引入一组方格，使得总数等于大小，第一行的方格数是 lambda 1，第二行的方格数是 lambda 2，依此类推；我们可以给它们赋予坐标，也就是引入标号来追踪各个方格；我的记号与 Sasha 的记号是反的。所以指标 i 沿竖直方向走，i 标行，j 标列。这就是坐标为 i, j 的方格。有时我们会写这个方格属于 lambda，意思是方格其实就是一对非负整数。那么说方格 i, j

**[00:06:36–00:07:11]** §2 分拆、杨图、杨图边界与特征标 χ_λ(q1,q2) · `ChN §6.2 p.22` · 定义

> belongs to lambda is the same thing as to say that the integer J is between 1 and lambda I. And you can also flip, so do the reflection along the diagonal and get a Young diagram of a different partition, which is called lambda transposed, and this is defined by this relation.

属于 lambda，等同于说整数 J 在 1 和 lambda I 之间。你还可以翻转，也就是沿对角线作反射，得到另一个分拆的杨图，它叫做 lambda 的转置，由这个关系式定义。

**[00:07:12–00:07:42]** §2 分拆、杨图、杨图边界与特征标 χ_λ(q1,q2) · `ChN §6.2 p.22` · 定义

> So the boxes of lambda and lambda transpose have coordinates which are just exchanged. So there is a finite number of partitions of given size, but of course, we don't restrict the size. It's an infinite set. And it's a set which can be organized in the graph. So this is called Young diagram.

所以 lambda 与 lambda 转置的方格坐标恰好互换。给定大小的分拆有有限多个，但当然，我们不限制大小。它是一个无限集合。而且它是一个可以组织成图的集合。所以这叫做杨图。

**[00:07:50–00:08:21]** §2 分拆、杨图、杨图边界与特征标 χ_λ(q1,q2) · `ChN §6.2 p.22` · 定义

> And just by looking at this picture, you can see that you can define some kind of a growth process where given the partition, given the Young diagram, you can attach a box to this diagram and produce another diagram, or you can remove a box. And so there is a procedure, so you start with nothing, and to nothing you can attach just one box.

只看这幅图就能看出，你可以定义某种增长过程：给定一个分拆、给定一个杨图，你可以往这个图上添一个方格，得到另一个图，或者移走一个方格。于是有一个程序：你从什么都没有开始，而往空无一物上你只能添一个方格。

**[00:08:21–00:08:58]** §2 分拆、杨图、杨图边界与特征标 χ_λ(q1,q2) · `ChN §6.2 p.22` · 定义

> so the first two vertices of this graph and then to one box you can attach a box to the right or you can attach it from below and then from here you can either continue this way or you can go up here and if you like we can orient it and so it continues indefinitely so this is

于是这个图的前两个顶点，然后在一个方格上，你可以往右添一个方格，或者从下面添一个方格；从这里你可以沿这个方向继续，或者从这里向上走；如果你愿意，我们可以给它定个方向，这样它就一直无限延续下去，这就是……

**[00:09:06–00:09:42]** §2 分拆、杨图、杨图边界与特征标 χ_λ(q1,q2) · `ChN §6.2 p.22` · 定义

> Young graph. So it's an infinite graph whose vertices are partitions and two partitions are connected by an edge if there is a way to obtain one from another by adding or removing a box. And if you want to know your options given the partition, so this is partition lambda, so if I'm already sitting somewhere in Young graph and I want to know where can I go from here,

Young 图。所以它是一个无限图，顶点是分拆，两个分拆之间连一条边，如果可以通过添加或移走一个方格从其中一个得到另一个。如果你想知道在给定分拆下有哪些选择，那么这是分拆 lambda，假设我已经坐在 Young 图的某个位置，想知道从这里能往哪里走，

**[00:09:43–00:10:23]** §2 分拆、杨图、杨图边界与特征标 χ_λ(q1,q2) · `ChN §6.2 p.22` · 定义

> So by looking at the diagram, I see that there is a certain number of corners where I can attach the box. So the collection of these boxes, I will call the positive boundary of lambda. And there is a certain number of boxes which can be removed. So this will be called the negative boundary of lambda. And we can compute the number.

所以看图就知道，有一定数量的角落可以让我添方格。这些方格的集合，我称为 lambda 的正边界。还有一定数量的方格可以移走。这称为 lambda 的负边界。而且我们可以计算这个数目。

**[00:10:23–00:10:58]** §2 分拆、杨图、杨图边界与特征标 χ_λ(q1,q2) · `ChN §6.2 p.22` · 定义

> I mean, the number, the cardinalities of these two sets can be pretty random, but there is an index, there is a topological invariant, which says that the number of positive boundary minus negative boundary boxes differ exactly by one. So if you just start from here, these two match, these two match, these two match, and then this one is not matched.

我是说，这两个集合的基数可以相当随意，但有一个指标，有一个拓扑不变量，它说正边界的方格数减去负边界的方格数，恰好相差一。所以如果你从这里开始，这两个配对，这两个配对，这两个配对，然后这一个配不上。

**[00:10:58–00:12:03]** §2 分拆、杨图、杨图边界与特征标 χ_λ(q1,q2) · `ChN §6.2 p.22` · 定义

> There's a further way of kind of capturing the information about the shape of the diagram, and that's a character of the diagram, which I will also denote sometimes as chi lambda of 2 in determinants q1 and q2, and this is just the sum over the boxes in the diagram, q1 to the power I-1, Q2 to the power of J-1. So if you know, if you give it this function, you can reconstruct the partition and vice versa. It's a definition, yes. Well, it is also a theory. Yes, very, very good. To formulate the theorem, I need to give you yet another definition of what partitions are.

还有一种捕捉图形形状信息的方式，那就是图形的特征标，我有时也把它记作 chi lambda of 2 in determinants q1 and q2〔?〕，而这只是对图中所有方格求和，q1 的 I-1 次幂，Q2 的 J-1 次幂。所以如果你知道，如果你给出这个函数，你就能重构出分拆，反之亦然。这是一个定义，对。嗯，它也是一个理论。对，非常非常好。为了表述这个定理，我还需要给你们另一个关于什么是分拆的定义。


## §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应

**[00:12:03–00:12:38]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

> And so this becomes, so this definition becomes kind of meaningful because if we identify lambdas, partitions with the set of monomial ideals in the ring of polynomials into variables of finite codimension, so of codimension absolute value of lambda. So from the lectures of Andrei, you know everything.

那么这就变得，这个定义就有点意义了，因为如果我们把 lambda、把分拆，等同于多项式环中关于变量〔?〕的有限余维单项式理想组成的集合，也就是余维为 lambda 的绝对值。那么从 Andrei 的讲座里，你们什么都知道

**[00:12:38–00:13:36]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

> there is to know about this ring and so today he was explaining to you what does it mean to sit at the origin what's the resolution of the skyscraper shift at the origin and it was actually perfectly illustrated by the attempt of the chairman to stop the talk so if you want to fix the moment in space and time In algebraic geometry, you cannot just say that I'm going to sit here. You have to say that I'm sitting here, but if I make a step, I will be multiplied by the function which vanishes in this direction. And if I make that step, and so this is dense of the resolution. And that's what we're going to do now to understand these boundaries.

关于这个环该知道的一切，今天他还给你们解释了坐在原点是什么意思，原点的摩天大楼层〔?〕的分解是什么，而主席试图打断报告这件事恰好完美地说明了这一点。所以如果你想在空间和时间中固定某一时刻，在代数几何里，你不能只说“我要坐在这里”。你得说“我坐在这里，但如果我迈一步，我就会乘以在这个方向上消失的函数”。而如果我迈出那一步，所以这就是分解的〔?〕。而这就是我们现在要做的，来理解这些边界。

**[00:13:36–00:14:17]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

> So, okay, so what's the monomial idea? Monomial idea is the ideal which is generated by monomials, so it means that for some integers A and B, and the requirement that it is of finite co-dimension, so it has several generators, so there are several generators, so I goes from 1 to, I don't know, there is some number of generators.

好，那么什么是单项式理想？单项式理想就是由单项式生成的理想，也就是说，对于某些整数 A 和 B，并且要求它有限余维，所以它有几个生成元，有若干个生成元，i 从 1 到……我不知道，有某个数目的生成元。

**[00:14:18–00:14:49]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

> And so to understand what it takes to make the ideal of finite co-dimension, we need to... Okay, now I need to borrow the picture from Andrei's talk. So I'll draw it again, except that I will change the notation from X to Z. And we will achieve X to Z by doing this, of course. So this is the monomial 1, and this is the monomial Z1.

所以要理解让理想有限余维需要什么条件，我们需要……好，现在我得借用 Andrei 报告里的图。我再画一遍，只是把记号从 X 改成 Z。当然，我们通过这样做来实现 X 到 Z 的转换。所以这是单项式 1，这是单项式 Z1，

**[00:14:49–00:15:56]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

> and this is monomial Z2, Z1 squared, and this is Z2 and so on, and so I apologize, I lack the patience to draw a more realistic ideal, but whatever, so if you have an ideal which is, if you have a monomial which is in this ideal, so somewhere here, Z1 to the power A, Z2 to the power B, then everything which is to the right and above of it will be an ideal by definition of ideal is what is invariant under the multiplication by polynomials so if this is an ideal then any monomial multiplying it will be also an ideal so if you have some set of generators they will cut out certain portion of this positive quadrant and now if I want the complement to the shaded region to be

这是单项式 Z2、Z1 的平方，这是 Z2，等等。我道个歉，我没耐心画一个更真实的理想，不过无所谓。所以如果你有一个理想，如果有一个单项式在这个理想里，比如在这里某处，Z1 的 A 次幂，Z2 的 B 次幂，那么它右边和上方的一切都将属于这个理想，因为理想的定义就是在乘以多项式下不变的东西。所以如果这是一个理想，那么任何单项式乘它之后也都还在这个理想里。所以如果你有一组生成元，它们会在这个正象限中切出某块区域。而现在如果我希望着色区域的补集是

**[00:15:57–00:16:34]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

> finite, then it means that it has to come up here somewhere, it has to come up here somewhere, and so if you draw this boundary, you will see something which looks like a Young diagram, except that it is flipped upside down. So that means that among those A, I, B, I's, there must be one where B is 0, and there must be one where A is 0.

有限的，那就意味着它必须在某处升到这里，必须在某处升到这里；所以如果你画出这条边界，你会看到某种看起来像杨图的东西，只不过上下颠倒了。那意味着在这些 A, I, B, I 当中，必须有一个 B 为 0，也必须有一个 A 为 0。

**[00:16:34–00:17:24]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

> But now, more importantly, if you look at this picture, you see now what is the meaning of the blue boxes. So the blue boxes are these guys. So this is... Okay, so the monomial ideal is actually generated by... Okay, if I'm... So it is generated by monomials of this form, when I goes from 1 to the...

但现在更重要的是，如果你看这幅图，你现在就明白蓝色方格是什么意思了。所以蓝色方格就是这些家伙。所以这是……好，那么单项式理想实际上由……生成……好，如果我……它由这种形式的单项式生成，其中 I 从 1 到……

**[00:17:24–00:18:09]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

> The length of the partition. And so the boxes in the outer boundary are precisely the generators of I lambda. So Young diagram itself represents the quotient. So the Young diagram, so the expressions, the monomials of the form Z1 to the power I minus 1, Z2 to the power I, J minus 1, when I and J belong to the partition.

分拆的长度。那么外边界上的方格正是 I lambda 的生成元。所以杨图本身表示商。所以杨图，这些表达式，形如 Z1 的 I 减 1 次幂、Z2 的 I, J 减 1 次幂的单项式，其中 I 和 J 属于这个分拆。

**[00:18:09–00:18:49]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

> They, if you like, they can be chosen as a basis of the quotient space, and that's the space, let's call it K sub lambda, and this finite dimensional by the requirement of the dimension being the size of lambda. So the maximal value, given I, J can achieve is lambda I.

它们，如果你愿意，可以选作这个商空间的基，这个空间我们叫它 K sub lambda，而且它是有限维的，因为要求维数等于 lambda 的大小。所以给定 I，J 能达到的最大值是 lambda I。

**[00:18:49–00:19:19]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

> And so if I make this one, so the exponent make one higher, then I'm already inside the ideal, and that's in fact the generator. And so these are the generators. Now, the actual number of blue boxes is smaller than, could be smaller than the list here, because this is a...

所以如果我把这个，把指数加一，那么我就已经在理想里面了，那实际上就是生成元。所以这些就是生成元。现在，蓝色方格的实际数目比……可能比这里列出的要少，因为这是一个……

**[00:19:19–00:19:50]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

> It's an exhaustive list, but it's not minimal. So the blue boxes are a minimal set of generators. What I mean by what I just said was that in this list, there is a box in this, there is this box, which is not needed as far as the ideal is concerned, because this is already generated by this blue guy. Now, what about the red guys? Well, usually...

这是一份穷尽的列表，但不是极小的。所以蓝色方格是一组极小生成元。我刚才那句话的意思是，在这个列表里，这里有一个方格，就是这个方格，它对理想来说并不需要，因为这个已经由这个蓝色的家伙生成了。那么红色的家伙们呢？嗯，通常……

**[00:19:50–00:20:29]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

> So these are generators. So there are generators, but there are also relations. So if you look at this box here, it can be obtained by multiplying this blue box by some power of Z1, and it can also be obtained by multiplying this polynomial by some power of Z2.

所以这些是生成元。有生成元，但也有关系。所以如果你看这里这个方格，它可以通过把这个蓝色方格乘以 Z1 的某个幂得到，也可以通过把这个多项式乘以 Z2 的某个幂得到。

**[00:20:29–00:21:03]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

> So there's a relation in this ideal which connects things which are generated by different generators. And so these corner boxes which I denote there in the red are in one-to-one correspondence with these relations. And so bottom line is that ∂+ corresponds to generators of the monomial ideal associated with lambda.

所以在这个理想里有一个关系，它连接由不同生成元生成的东西。而我用红色标出的那些角落方格，与这些关系一一对应。所以结论是，∂+ 对应于与 lambda 关联的单项式理想的生成元，

**[00:21:03–00:21:45]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

> and ∂− associated with the relations. So now, to make this, well, not exactly that, sorry. Yes, yes, so that's what I said, one-to-one correspondence. So there's one-to-one correspondence with this box and that box. I just thought, I like to, historically, it just happened historically, is that...

而 ∂− 与这些关系关联。那么现在，要让它，嗯，不完全是那个，抱歉。对，对，这就是我说的，一一对应。所以有一一对应，这个方格和那个方格对应。我刚才想，我喜欢，从历史上看，这只是历史上恰好如此，就是……

**[00:21:45–00:22:16]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

> If you like young diagrams and you think about how they change, so these are the boxes you care about because this is what you remove, this is what you add. But in the formulas which we will be dealing with, we actually deal with those boxes which are always outside. But these ones are related by just shift by Q1, Q2. So now, another...

如果你喜欢杨图并考虑它们如何变化，那么这些就是你关心的方格，因为这是你要移走的，这是你要添加的。但我们将要处理的公式里，我们实际上处理的是那些总是在外面的方格。而这些只需平移 Q1, Q2 就相关了。那么现在，另一个……

**[00:22:16–00:23:37]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

> way of saying what does it mean to be a monomial ideal it means that it is invariant under the C-star cross C-star action which rotates Z1 and Z2 and therefore this quotient space becomes a representation of this two-dimensional torus and this character is it is the character of C star cross C star action on K lambda. So this is a theory now. The theory which is proven by just direct observation of this picture. So the monomial which sits here is the eigenfunction of this torus with the eigenvalue T1 to the power of I minus 1, T2 to the power of J minus 1. And I chose

另一种说法是，什么是单项式理想？它意味着它在旋转 Z1 和 Z2 的 C-star cross C-star 作用下不变，因此这个商空间成为这个二维环面的一个表示，这个特征标就是 C star cross C star 作用在 K lambda 上的特征标。所以现在这是一个理论。这个理论只需直接观察这幅图就能证明。所以坐在这里的单项式是这个环面的本征函数，本征值为 T1 的 I 减 1 次幂，T2 的 J 减 1 次幂。而我选择

**[00:23:38–00:24:18]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

> Letters Q1 and Q2 instead of T1 and T2 to confuse Vanya, so that's fine. All right, but what about these generators and relations, and what's, is there a way of measuring, somehow enumerating, you know, keeping track of these blue and red boxes? It turns out, yes, there is a way to, so could you say it louder? So this vector space, K sub lambda, it's a vector space.

字母 Q1 和 Q2 而不是 T1 和 T2，是为了把 Vanya 搞糊涂，所以没关系。好了，但这些生成元和关系呢，那是什么，有没有办法测量、以某种方式枚举、也就是追踪这些蓝色和红色方格？事实证明，是的，有办法，所以你能大声点说吗？这个向量空间，K sub lambda，它是一个向量空间。

**[00:24:18–00:24:56]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

> which is a representation of this two-dimensional torus. Not every space is a representation of it. No, I mean, okay, so if, yes, yes, as a billion group, a representation splits into some of one-dimensional representation. But not every ideal in the realm of polynomials will lead to a representation of torus. Because if you take the ideal generated by, let's say, Z1,

它是这个二维环面的表示。不是每个空间都是它的表示。不，我是说，好吧，如果，对，对，作为阿贝尔群，一个表示分解成若干一维表示。但多项式环里不是每个理想都会给出环面的表示。因为如果你取由比如 Z1

**[00:24:56–00:25:29]** §3 单项式理想 J_λ、商空间 K_λ 与生成元/关系的边界对应 · `ChN §6.2 p.22` · 构造

> to 5 plus Z2 and Z2 cubed, for example, it will not be an invariant on the direction of the torus. So in fact, so the torus will move it to another ideal. So if you think about the space of all ideals, the torus acts on the space of all ideals, but some of them are invariant. And so these are, and these are precisely I-lambdas. This is not monomial, which is the same thing, it's synonymous to not being torus invariant.

的 5 次方加 Z2，以及 Z2 的三次方生成的理想，举例来说，它就不会在环面的方向上不变。所以事实上，环面会把它移到另一个理想。所以如果你考虑所有理想构成的空间，环面作用在所有理想的空间上，但其中有些是不变的。而这些就是，而这些恰好就是 I-lambdas。这不是单项式，这是一回事，等同于不是环面不变的。


## §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调

**[00:25:31–00:27:10]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

> Okay, so now I need to introduce another quantity which is related to chi, which is 1 minus, which I claim it is precisely the sum of, so this virtual character keeps track of the, sorry, I should have used the colors. This is from the colorblind days, where I use the notation for the content. So this is the refined version of the content used by Sasha Veselov. So the content of the box ij is a linear function of i and j with slopes log q1, log q2. And so I claim that knowing the character of the partition by doing this algebraic manipulation, you'll extract

好，那么现在我需要引入另一个与 chi 有关的东西，它是 1 减去……我断言它恰好是……的和，所以这个虚拟特征标记录了，抱歉，我本该用颜色的。这是色盲时期的做法，我用这个记号表示内容。这是 Sasha Veselov 所用的内容的精化版本。方格 ij 的内容是 i 和 j 的线性函数，斜率为 log q1、log q2。所以我断言，知道分拆的特征标，通过做这个代数操作，你就能提取出

**[00:27:10–00:28:35]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

> 2 characters, so one with the plus sign, one with the minus sign, and those will give you precisely those blue and red boxes. And that's essentially just repeating what I said about the generators and relations. So you already know this, actually. You have seen this an hour ago. So this is essentially the calculation of causal resolution but with the level of characters so so there is one so suppose lambda was empty for example nothing so then s lambda is equal to one and that's just the fact that for for empty partition there is one box which you can add and that's that's one which is here so

2 个特征标，一个有正号，一个有负号，它们给出的恰好就是那些蓝色和红色方格。这本质上只是重复我关于生成元和关系说过的话。所以其实你们已经知道了。你们一小时前就见过这个。所以这本质上是 Koszul 分解的计算，不过是在特征标的层面上……所以有一个……假设 lambda 是空的，比如什么都没有，那么 s lambda 等于一，而这只是说，对于空分拆，有一个方格可以添加，就是这里的这一个。

**[00:28:35–00:29:58]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

> It's easy to understand what is the ratio of s lambda divided by 1-q1, 1-q2. Well, this is just the sum of all ij such that z1 to the i-1, z2 to the j-1 belongs to the ideal of q1-1, q2 to the j-1. Why is that? Well, what did I do? I just computed, so I took This quantity, which is just the sum of overall positive monomials. And then I subtracted chi lambda, which is the sum of all monomials which are inside my Young diagram. So the remaining monomials here are precisely the ones which were in ideal. Now let me try to represent this ideal in terms of generators and relations. So every generator

很容易理解 s lambda 除以 1-q1, 1-q2 的比值是什么。嗯，这只是对所有满足 z1 的 i-1 次幂、z2 的 j-1 次幂属于该理想的 ij 求和，求和项为 q1 的 i-1 次幂、q2 的 j-1 次幂。为什么是这样？我做了什么？我只是计算了，我取了这个量，它就是对所有正单项式的和。然后我减去了 chi lambda，也就是对我的杨图内部所有单项式求和。所以这里剩下的单项式恰好就是那些在理想里的单项式。现在让我尝试用生成元和关系来表示这个理想。所以每个生成元

**[00:30:00–00:30:50]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

> spans a cone. I think it's a cone in your sense, right? You had cones, right? Yes. So there is a cone. So for every blue box, I draw, so let me draw it like this. So this is the sum over blue boxes. So every blue box, you know, spawns children. So these children are the monomials which are divisible by this box. And so this is the...

张成一个锥。我想这是你所说的锥，对吧？你之前讲过锥，对吧？对。所以有一个锥。所以对每个蓝色方格，我画，让我这样画。所以这是对蓝色方格的求和。每个蓝色方格，你知道，会产生子代。这些子代就是能被这个方格整除的单项式。所以这是……

**[00:30:50–00:31:22]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

> The sum is the character of all monomials which are spawned by the generators. But in the actual ideal, I've counted certain monomials more than once. So there are children which I shared, joint custody. So everything which is here is already counted by the descendants of this monomial and descendants of this monomial. So I'm subtracting them.

这个和是由生成元产生的所有单项式的特征标。但在实际的理想里，某些单项式被我数了不止一次。所以有孩子是共享的，共同抚养权。所以这里的所有东西都已经被这个单项式的后代和这个单项式的后代数过了。所以我把它们减去。

**[00:31:23–00:32:42]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

> Say it again? Yeah, so, well, no, there are, of course, custody battles because some can be claimed by many parents, but if I do kind of start from here and subtract one by one, then it comes to a peaceful resolution. And so there is a factor of Q1 and Q2 precisely because of what Ksenia observed, that I'm I'm looking at the internal corners and they are related by a shift to the ones outside. Okay, so this is clear. So now there is a little bit of homological algebra. So this is some identity of characters, but there is also what's now called categorification.

再说一遍？对，那么，嗯，不，当然有抚养权争夺，因为有些孩子可以被很多父母认领，但如果我大致从这里开始，一个一个地减，那么就会达成和平解决。而这里有一个 Q1 和 Q2 的因子，正是因为 Ksenia 观察到的，我看的是内部角落，它们通过平移与外面的角落相关联。好，那么这清楚了。那么现在有一点同调代数。所以这是某种特征标的恒等式，但也有现在所谓的范畴化。

**[00:32:42–00:34:10]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

> there is a complex, actually maybe a tautological complex associated to the partition lambda and that's a complex I should rather, actually I should put here space Q and here space lambda of Q where Q is C2 and I always make this mistake. It is probably the dual space to the space on which my polynomials are functions. Maybe not. So what is this? So this is sigma and tau, or like differential G1 and G2. And so G1 takes a representative of this quotient space.

有一个复形，实际上也许是一个与分拆 lambda 关联的重言复形；那是一个复形，我应该，其实我应该在这里放空间 Q，在这里放 lambda of Q 的空间，其中 Q 是 C2，我总是犯这个错误。它可能是我的多项式作为函数所在空间的对偶空间。也许不是。那么这是什么？这是 sigma 和 tau，或者说微分 G1 和 G2。所以 G1 取这个商空间的一个代表元，

**[00:34:16–00:35:49]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

> and multiplies it by the coordinates, so Z1, K, Z2, K and projects down to the quotient and puts 0 in here and G2 takes the triple K1, K2 and the number U and sends it to, I guess, U plus Z2, K1 minus Z1, K2. Right. So it is easy to check that the composition is equal to zero. And I mean, if you were careful, if you watched Andrei carefully, this part is part of the Koszul complex. Essentially, it's a multiplication by a vector, then external multiplication. Follow the definitions. Let's not worry about it.

然后把它乘以坐标，也就是 Z1, K, Z2, K，再投影到商上，并在这里放 0；而 G2 取三元组 K1, K2 和数 U，把它送到，我猜是 U 加 Z2, K1 减 Z1, K2。对。所以很容易验证复合等于零。我是说，如果你足够仔细，如果你仔细听了 Andrei，这部分是 Koszul 复形的一部分。本质上，这是先乘以一个向量，然后作外乘。按照定义来。我们不必纠结这个。

**[00:35:49–00:36:28]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

> Well, see, so this is, what do you mean? It appears here, so it's part of this map. Well, now the question is, what is the cohomology? So this complex has interesting cohomology, and this cohomology is trivial in degree 2, and it's non-trivial in degrees 1 and 0. And so the claim is that this is precisely the character of...

嗯，你看，这是，你是什么意思？它出现在这里，所以它是这个映射的一部分。那么现在的问题是，上同调是什么？这个复形有有趣的上同调，而这个上同调在 2 阶是平凡的，在 1 阶和 0 阶是非平凡的。所以断言是，这恰好是……的特征标

**[00:36:28–00:37:07]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

> The first cohomology of this complex, and this is the character of the zero cohomology of this complex. No, character. So a character is a representation of the torus. This complex is, the important thing is that this is C star cross C star equivariant. So every term in this complex is a representation of the torus. Here I take the trivial representation.

这个复形的一阶上同调，而这是这个复形零阶上同调的特征标。不，是特征标。所以特征标是环面的一个表示。这个复形，重要的是它是 C star cross C star 等变的。所以这个复形里的每一项都是环面的表示。这里我取平凡表示。

**[00:37:09–00:37:48]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

> The map is equivariant. So Q is taken to be a defining representation of this torus. Yes, what's the question? Because it's a covariant, the cohomology will also be representations of the torus. So that's the... Sorry, not this. This is what I meant. This is actually the cohomology.

这个映射是等变的。所以 Q 被取作这个环面的定义表示。对，什么问题？因为它是协变的，上同调也会是环面的表示。所以这就是……抱歉，不是这个。我是这个意思。这实际上是上同调。

**[00:37:48–00:38:56]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

> The character of the character of H1, and this is the character of H0. Well, think about it. Let's do it on this picture. So what is the cohomology in degree 0? So this is just the kernel of D1. It's just the kernel of D1. So what is the kernel of D1? Well, these are the elements of the space of my quotient space, that is to say, some linear combinations of the boxes which vanish when you multiply them by Z1 and vanish when you multiply them by Z2. Vanish in the quotient space. So how does Z1 and Z2 act? Well, multiplication by Z1 simply shifts you one position down and multiplication by Z2 shifts you one position to the right.

H1 的特征标的特征标，而这是 H0 的特征标。嗯，想一想。我们在这幅图上做。那么 0 阶上同调是什么？这只是 D1 的核。就是 D1 的核。那么 D1 的核是什么？这些是我的商空间中的元素，也就是说，方格的一些线性组合，它们在乘以 Z1 时消失，在乘以 Z2 时也消失。在商空间里消失。那么 Z1 和 Z2 如何作用？乘以 Z1 只是把你向下平移一个位置，乘以 Z2 把你向右平移一个位置。

**[00:38:57–00:39:42]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

> So this box here, for example, vanishes when you multiply it by Z2, but it still doesn't vanish when you multiply it by Z1. But these red ones, they have nowhere to go. Sorry, what do you mean? You mean you need to move the picture or you want... Okay. So I've just shown that the kernel of the differential Z1 is precisely spanned by the vectors corresponding to the red boxes.

所以比如这里这个方格，当你把它乘以 Z2 时它消失，但当你把它乘以 Z1 时它还不消失。但那些红色的，它们无处可去。抱歉，你是什么意思？你是说需要移动图，还是你想……好。所以我刚刚展示了，微分 Z1 的核恰好由对应于红色方格的向量张成。

**[00:39:43–00:40:15]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

> And so that's... And so this is the character of H0. I'm not sure about my shift by Q1, Q2, but... And it is a little bit less obvious, but I invite you to check that this character... See, when I computed this quantity for you, I called it a virtual character. It's not a character of vector space because...

所以那是……所以这是 H0 的特征标。我不确定我这里的 Q1, Q2 平移，但是……这有点不那么明显，但我邀请你们去验证这个特征标……你看，当我给你们计算这个量时，我称它为虚拟特征标。它不是向量空间的特征标，因为……

**[00:40:15–00:40:45]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

> Some exponents come with plus sign, some exponents come with minus sign. But it's a virtual representation of the torus, and it is a difference of two actual representations of the torus. And now I've presented to you what are these representations. This is H1 and this is H0. And the fact that there is no cohomology in degree 2 is a cute exercise in Lagrange interpolation formula.

有些指数带正号，有些指数带负号。但它是环面的虚拟表示，而且是环面的两个实际表示之差。现在我已经向你们展示了这些表示是什么。这是 H1，这是 H0。而 2 阶没有上同调这个事实，是 Lagrange 插值公式里的一个可爱练习。

**[00:40:49–00:41:34]** §4 虚拟特征标 s_λ、重言复形与 H^0/H^1 的分次上同调 · `ChN §6.3 p.24` · 定理

> also known as discrete differences. Yes. I apologize. Okay. So now that we've somewhat familiarized ourselves with partitions, I can hit you with multi-partitions. You know, we are told that we should live on multiple planes of reality, and so the good object to study is not one... I mean, you can have a lot of fun just working...

也就是所谓的离散差分。对。我道歉。好。既然我们已经对分拆有点熟悉了，我就可以用多重分拆来冲击你们了。你知道，我们被告知应该生活在多个现实平面上，所以适合研究的对象不是一个……我是说，仅仅在……上工作也可以很有乐趣


## §5 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子

**[00:41:34–00:42:26]** §5 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子 · `ChN §6.4 p.26` · 定义

> on the set of just partitions. But for, we will need multi-sets. So now I have to, sorry, multi-partition is just a collection of partitions. Alpha will belong to some finite set, which we will specify later. Okay, now the measures. So what are the measures?

只在分拆的集合上。但是为了，我们将需要多重集。所以现在我必须，抱歉，多重分拆就是一组分拆。Alpha 将属于某个有限集合，我们稍后会具体说明。好，那么现在说测度。这些测度是什么？

**[00:42:30–00:43:25]** §5 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子 · `ChN §6.4 p.26` · 定义

> So ultimately what we want to do, we want to compute some kind of partition function, which will be the sum over the multi-set of partitions. And so there will be a measure which depends on the shape of these partitions and will depend on some parameters. Typically there will be some set A. So now there are three theories. So cohomological, k-theoretic.

所以最终我们想做的，是计算某种配分函数，它将是对分拆多重集的求和。于是会有一个测度，它依赖这些分拆的形状，也会依赖一些参数。通常会有某个集合 A。那么现在有三种理论。上同调的、K-理论的、

**[00:43:25–00:43:54]** §5 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子 · `ChN §6.4 p.26` · 定义

> and elliptic. And the only difference is that in cohomological theory, you use rational functions. In k-theory, you use trigonometric functions. In elliptic theory, you use elliptic functions. And there are limits reducing elliptic theory to anything below. And so I can write formulas maybe in the elliptic category.

以及椭圆的。唯一的区别是，在上同调理论里，你用有理函数。在 K-理论里，你用三角函数。在椭圆理论里，你用椭圆函数。而且存在把椭圆理论约化到下面任何一种理论的极限。所以我也许可以在椭圆范畴里写公式。

**[00:43:55–00:44:49]** §5 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子 · `ChN §6.4 p.26` · 定义

> To begin with, so in physics language, this would correspond to the four-dimensional, five-dimensional compactified in a circle, and six-dimensional theory compactified on an elliptic curve. So to motivate, well, the origin of these measures is from localization in elliptic

首先，用物理的语言说，这将对应于四维的、五维紧化在圆上的，以及六维理论紧化在椭圆曲线上的情形。那么作为动机，嗯，这些测度的来源是椭圆……的局域化

**[00:44:54–00:45:35]** §5 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子 · `ChN §6.4 p.26` · 定义

> homology of some moduli spaces and these are moduli spaces of solutions some partial differential equations the equations are defined on R4 and so this R4 plus the two dimensions of the elliptic of the elliptic curve they make this 6 and if you do K-theory there is a hidden circle there and that gives you 5

某些模空间的同调，而这些是某些偏微分方程解的模空间，这些方程定义在 R4 上，所以这个 R4 加上椭圆曲线的两个维度，它们合起来是 6 维；如果你做 K-理论，那里有一个隐藏的圆，那就给你 5 维。

**[00:45:47–00:47:05]** §5 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子 · `ChN §6.4 p.26` · 定义

> Right. Well, you see, the cohomology theories are associated with groups. And so you need group law. And if you classify possible group laws, the elliptic curve is where the buck stops. Which doesn't mean that we cannot have six-dimensional theory compactified on the higher genus surface. It's just that the genus of the Riemann surface, will be encoded in the set A. So, okay, so I promised you a bag of tricks. I have many tricks. It's just that I'm giving you, I'm just, you know, I'm taking some, you know, only one pile of them. But indeed, there are measures associated with higher genus.

对。嗯，你知道，上同调理论是与群相联系的。所以你需要群运算律。如果你对所有可能的群运算律进行分类，椭圆曲线就是终点。但这并不意味着我们不能有紧化在更高亏格曲面上的六维理论。只是黎曼曲面的亏格会编码在集合 A 里。所以，好吧，我答应过给你们一袋技巧。我有很多技巧。只是我给你们，我只是，你知道，我只取了其中一堆。但确实，存在着与更高亏格相联系的测度。

**[00:47:05–00:47:44]** §5 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子 · `ChN §6.4 p.26` · 定义

> surfaces, but they are, they only, they express in terms of the rational functions, so they only admit homological treatment, so there is no even K-theoretic version of it, as far as I know. Okay, so, I did not explain this, no, I did not explain this. Yeah, yeah.

曲面，但它们，它们只是，它们用有理函数来表达，所以它们只允许同调的处理，据我所知，甚至没有它的 K-理论版本。好，所以，我没有解释这个，不，我没有解释这个。对，对。

**[00:47:44–00:48:19]** §5 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子 · `ChN §6.4 p.26` · 定义

> No, it's just that this curve is not the curve which encodes the type of the measure. It's the curve encodes the type of the set A. I did not explain. I mean, I didn't write a single formula yet. So mu, so what, I mean, there is a lot of, a lot of details in the set of indices here and what kind of measure is there.

不，只是这条曲线不是编码测度类型的那条曲线。是这条曲线编码集合 A 的类型。我没有解释。我是说，我还没写过一个公式。所以 μ，所以什么，我是说，这里指标集里有很多、很多细节，还有那里是什么样的测度。

**[00:48:21–00:48:56]** §5 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子 · `ChN §6.4 p.26` · 定义

> Okay, the question, so the formulas tend to be pretty, pretty, pretty long, so maybe it's easier to start with a simple example and then go up in complexity. So let me start with an example where my set A will be just a set of integers from 1 to N, and they will be treated on equal footing, so I call them colors.

好，问题在于，这些公式往往相当、相当、相当长，所以也许从一个简单的例子开始，再逐步增加复杂度会更容易。那么让我从一个例子开始，其中我的集合 A 就是一组从 1 到 N 的整数，它们会被平等对待，所以我称它们为颜色。

**[00:49:00–00:49:38]** §5 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子 · `ChN §6.4 p.26` · 定义

> And so my measure in this case will, so the parameters, so this example is called A_0-hat example. So the parameters are the collection of complex numbers, so this N is this, and three additional complex numbers, which I will actually make into four, but require that they sum to zero.

所以在我的这种情况下，测度将是，那么参数，这个例子叫做 A_0-hat 例子。所以参数是一组复数，这个 N 是这个，还有三个额外的复数，实际上我会把它们变成四个，但要求它们之和为零。

**[00:49:41–00:50:18]** §5 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子 · `ChN §6.4 p.26` · 定义

> And the last parameter, Q, which I will denote by q, so as not to confuse it with Q1 and Q2. And it's going to be the elliptic curve parameter, although it is not obvious from the outside that there is any relation to the elliptic curve here. So this is denoted by e^{2πiτ}. So these are my parameters.

最后一个参数 Q，我会把它记作 q，以免与 Q1 和 Q2 混淆。它将是椭圆曲线参数，尽管从外表看并不明显这里与椭圆曲线有任何关系。所以它记作 e^{2πiτ}。这些就是我的参数。


## §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和

**[00:50:21–00:51:17]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

> And on the measure, in this case, okay, so there will be, first of all, just a sum of all sizes. So once again, the random variables are just a collection of N partitions. Now I need to look at my notes. All right, so we have the product over ij.

至于测度，在这种情况下，好，首先，只是一个所有大小之和。再说一遍，随机变量就是 N 个分拆的集合。现在我得看看我的笔记。好，所以我们有对 ij 的乘积。

**[00:51:19–00:52:28]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

> in lambda, beta. So my product is over pairs of indices alpha and beta, but here I'm taking the product over boxes in only one of the two diagrams, which I can associate to this thing. But the contribution of this box knows about the other diagram. And I can put here a theta function. And theta function will... So when I write theta of x, Depending on whether I'm in cohomological k-theoretic or elliptic theory, this could be x, it could be 1 minus e to the minus x, or it could be the product, 1 to infinity, 1 minus p to the n minus 1 e to the minus x, 1 minus p to the n.

在 lambda、beta 中。所以我的乘积是对指标 alpha 和 beta 的所有对取的，但这里我只对两个图中的其中一个图的方格取乘积，这个图我可以与这个东西联系起来。但这个方格的贡献知道另一个图。而且我可以在这里放一个 theta 函数。而 theta 函数会……所以当我写 theta(x) 时，取决于我是在上同调理论、K-理论还是椭圆理论中，这可以是 x，可以是 1 减 e 的负 x 次方，或者可以是那个乘积，从 1 到无穷，1 减 p 的 n 减 1 次方 e 的负 x 次方，1 减 p 的 n 次方。

**[00:52:28–00:53:17]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

> e to the x. So the elliptic theory depends on its own, on another parameter, p, which is the, so this is another elliptic curve which has nothing to do with this elliptic curve. So I don't even count it in my parameters because it's just part of the ground field. All right, and okay, now, so I should have written this in this form.

e^x。所以椭圆理论依赖于它自己的，另一个参数 p，它是，这是一个另一条椭圆曲线，与这条椭圆曲线毫无关系。所以我甚至不把它算作我的参数，因为它只是基域的一部分。好，那么现在，我本应该把它写成这种形式。

**[00:53:17–00:54:52]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

> In a smarter way, this is the product ij epsilon 3 plus the same thing times, unfortunately I have to go to this board, product over ij of the diagram alpha, and there is something like a conjugation going on here, so it's lambda j alpha. Sorry, this is lambda transposed. So one thing which you can always remember, so lambdas have index i and lambda transposed have index j. So that's my bookkeeping. Right. So transposed 1 minus i plus epsilon 2 j minus lambda beta i. And here's plus the same thing. Okay.

用一种更聪明的方式，这是 ij 的乘积，epsilon 3 加上同样的东西乘以，不幸的是我得走到这块黑板前，对图 alpha 的 ij 取乘积，这里正在进行某种类似共轭的操作，所以它是 lambda j alpha。抱歉，这是 lambda 转置。所以一件你总能记住的事是，lambda 带有指标 i，而 lambda 转置带有指标 j。这就是我的记账方式。对。所以转置 1 减 i 加 epsilon 2 j 减 lambda beta i。这里再加上同样的东西。好。

**[00:54:52–00:56:10]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

> So it looks pretty terrible, but it is actually not that bad. There is a way to understand this. So let's first, so in this product, there are terms when alpha is equal to beta. So in this case, so if alpha is equal to beta, then the quantities which appear here have a name. So if I'm sitting at the box i, j, then, so lambda i is the number of boxes in this row, so the quantity lambda i minus j is the number of boxes to the right of that box. It's called the arm. And similarly,

所以它看起来相当可怕，但实际上没那么糟。有一种理解它的方法。那么让我们先，在这个乘积中，有一些项是当 alpha 等于 beta 时的项。所以在这种情况下，如果 alpha 等于 beta，那么这里出现的量就有名字了。所以如果我坐在方格 i, j 处，那么 lambda i 是这一行里的方格数，所以量 lambda i 减 j 就是那个方格右边的方格数。这叫做臂。类似地，

**[00:56:12–00:57:22]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

> there is the number of boxes in this column is lambda J transposed and so this quantity lambda J transposed minus I is called the leg of the box IJ so what we have here are the generalized arms and legs so this is arm plus one and this is minus leg except that For general, so if I have a pair of diagrams, I can actually define, I can define the arm and leg of the box of one diagram relative to another diagram. So sometimes this quantity can be negative. Now, there's a special case of these measures. So this is what happens when alpha is not equal to beta, right? So for example, this is alpha, this is lambda alpha, and this is lambda beta.

这一列中的方格数是 lambda J 转置，所以量 lambda J 转置减 I 叫做方格 IJ 的腿。所以我们这里有的是广义的臂和腿，所以这是臂加一，这是负的腿，只不过对于一般的，如果我有两个图，我实际上可以定义，我可以定义一个图的方格相对于另一个图的臂和腿。所以有时候这个量可以是负的。现在，这些测度有一个特殊情况。这就是当 alpha 不等于 beta 时发生的情况，对吧？比如，这是 alpha，这是 lambda alpha，这是 lambda beta。

**[00:57:22–00:58:04]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

> So then typically you will have both positive and negative expressions. You may also get zero, but when alpha is equal to beta, you never get zero. Oh, I'm sorry. Oh, I'm sorry. I'm sorry. Most important thing. My parameter is A. So everywhere I should add A alpha minus A beta. A alpha. Otherwise you might get zero in denominator. And here the claim is that for, so claim.

所以通常你会同时得到正的和负的表达式。你也可能得到零，但当 alpha 等于 beta 时，你永远不会得到零。哦，抱歉。哦，抱歉。抱歉。最重要的事情。我的参数是 A。所以在所有地方我都应该加上 A alpha 减 A beta。A alpha。否则分母里可能会出现零。而这里的断言是，对于，所以说断言。

**[00:58:06–00:58:55]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

> theorem, if you like. Is there interaction between what? Yes, yes, you see it. So I have lambda beta, lambda alpha. A alpha minus A beta. So no, of course they interact. So one way which Young diagrams have not been presented here, I think, yet. Did you have this picture? Not yet. So, okay. So, okay.

如果你愿意，也可以叫定理。它们之间有什么相互作用吗？是的，是的，你看得出来。所以我有 lambda beta、lambda alpha。A alpha 减 A beta。所以不，它们当然会相互作用。那么，杨图在这里还没有以某种方式展示过，我想，还没有。你们之前见过这张图吗？还没有。那么，好吧。那么，好吧。

**[00:58:55–00:59:28]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

> So one way to think about this ensemble is that you have diagrams. So Young diagram, if I rotate it by 135 degrees, it will look like a, well, I call it a bag of, a pile of bricks thrown into the cart, the gardening cart, which grow over points A1, A, N.

所以思考这个系综的一种方式是，你有图。杨图，如果我把它旋转 135 度，它会看起来像一个，嗯，我称之为一袋，一堆砖头被扔进小车，园艺小车，它们生长在点 A1、A、N 上方。

**[00:59:28–00:59:59]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

> And these points are actually complex, so think of this complex line. Say it again. Well, my drawing is bad. Yeah, so, I mean, these are rectangular bricks, sorry. And in some sense, the sizes of the sides are epsilon-1 and epsilon-2. Okay.

而这些点实际上是复数，所以想想这条复直线。再说一遍。嗯，我的画很糟。对，所以，我是说，这些是矩形砖块，抱歉。并且在某种意义上，边的长度是 epsilon-1 和 epsilon-2。好。

**[01:00:00–01:00:48]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

> It should be epsilon 1, epsilon 2, but sometimes it looks like it's epsilon 1 minus epsilon 2. It's actually complex. So actually what happens is that on complex plane, you have a growth process which starts with seeds at the points a1, an, and the growth is with steps epsilon 1 and epsilon 2. So these are points.

应该是 epsilon 1、epsilon 2，但有时候它看起来像是 epsilon 1 减 epsilon 2。它实际上是复数。所以实际上发生的是，在复平面上，你有一个生长过程，它从点 a1、an 处的种子开始，生长以 epsilon 1 和 epsilon 2 为步长。所以这些是点。

**[01:00:48–01:01:29]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

> So this is A1 plus epsilon 1, A1 plus 2 epsilon 1, A1 plus epsilon 2, A1 plus epsilon 1 plus epsilon 2, and the diagram, Young diagram is just the boundary of this process, maybe actually, sorry, the boundary is somewhat outside. And so this, and these boundaries somehow interact, so there is some kind of potential.

所以这是 A1 加 epsilon 1、A1 加 2 epsilon 1、A1 加 epsilon 2、A1 加 epsilon 1 加 epsilon 2，而这个图，杨图只是这个过程的边界，也许实际上，抱歉，边界有点在外面。然后这个，这些边界以某种方式相互作用，所以存在某种势。

**[01:01:34–01:02:17]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

> So there's some sort of potential between, which sort of attracts or repels the corner boxes which we discussed earlier, the blue ones and the red ones. So this is some kind of dipoles, some kind of dipole interaction. So it's a discrete process, so my charges are allowed to occupy only certain positions.

所以它们之间存在某种势，它有点像吸引或排斥我们前面讨论过的角上的方格，那些蓝色的和红色的方格。所以这是某种偶极子，某种偶极相互作用。所以这是一个离散过程，所以我的电荷只允许占据某些位置。

**[01:02:17–01:03:00]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

> But if you, you know, decipher these points, you get something like Coulomb gas, actually, but Coulomb gas of dipoles. Now, there is, of course, a simplest case. So this formula makes sense, makes perfect sense for N equals to 1. So if N equals to 1, we can simplify. So there is no, there are no A's in this case. So then we'll have just the sum over a single Young diagram, Q to the power of lambda, and then the product.

但如果你，你知道，解读这些点，你实际上会得到类似库仑气体的东西，不过是由偶极子组成的库仑气体。当然，有一个最简单的情形。这个公式是有意义的，对 N 等于 1 完全说得通。所以如果 N 等于 1，我们可以化简。所以没有，这种情况下没有 A。于是我们就只有对单个杨图的求和，Q 的 lambda 次方，然后是乘积。

**[01:03:00–01:04:43]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

> of the boxes in a single box. So then we'll just have theta of epsilon 1 minus lag of the box plus epsilon 2 arm plus 1, epsilon 1 lag plus 1 minus epsilon 2 arm. Now, yes, epsilon 3 is called adjoint mass for the initiated. And so is epsilon 4, which is negative epsilon opposite 3 plus epsilon 3. So there is a symmetry. It's not obvious, but there is a symmetry which exchanges. So there are interesting symmetries of this expression. You can exchange epsilon 1, epsilon 2. You can exchange epsilon 3 with epsilon 4. Epsilon 4 is defined through this relation. Now, remarkably, this can be summed up. I will not bother you with the formula for the elliptic case.

对单个图中的方格取乘积。于是我们就有 theta（epsilon 1 减方格的腿 加 epsilon 2 的臂 加 1，epsilon 1 的腿 加 1 减 epsilon 2 的臂）。现在，是的，epsilon 3 被内行人称为伴随质量。epsilon 4 也是如此，它是负的 epsilon〔?〕加 epsilon 3。所以存在一种对称性。它并不显然，但存在一种交换的对称性。这个表达式有一些有趣的对称性。你可以交换 epsilon 1、epsilon 2。你可以交换 epsilon 3 与 epsilon 4。epsilon 4 是通过这个关系定义的。现在，值得注意的是，这可以被求和。我不会拿椭圆情形下的公式来烦你们。

**[01:04:43–01:05:51]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

> So in the rational case when theta is just this argument, this is summed up to the remarkably simple formula. So this is the denominator which you saw in Senya's talk. So this is 1 over the... So if epsilon 3 were equal to 0, This is the conspiracy of this formula. If epsilon 3 is equal to zero, then there is a complete cancellation. So it becomes just a uniform measure, and then you're just counting partitions with a weight by their size. So this is what you would have gotten, and that's the famous Euler computation reproduced by Professor Shlosman a couple days ago.

所以在有理情形下，当 theta 就是它的自变量时，这可以求和成一个惊人简单的公式。这就是你们在 Senya 的报告里看到的那个分母。所以这是 1 除以……所以如果 epsilon 3 等于 0，这就是这个公式的合谋。如果 epsilon 3 等于零，那么就有完全的对消。于是它变成一个均匀测度，然后你只是在按大小给分拆加权计数。所以这就是你会得到的东西，那就是几天前 Shlosman 教授重现的著名 Euler 计算。

**[01:05:51–01:06:43]** §6 A_0-hat 测度公式、theta 函数、臂/腿与 N=1 求和 · `ChN §6.7 p.28` · 构造

> But if epsilon 1, epsilon 2, epsilon 3 are non-zero, then it turns out it's not very much different. So it's just a complex power. What do you mean? Only an exponent, yes. Only an exponent. And so there is a, what's my time constraint? Okay. So there is an interesting story about this formula. So there is a special case.

但如果 epsilon 1、epsilon 2、epsilon 3 非零，那么结果并没有太大不同。所以它只是一个复幂。你是什么意思？只是一个指数，对。只是一个指数。所以有一个，我的时间限制是什么？好。所以关于这个公式有一个有趣的故事。有一个特殊情形。


## §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调

**[01:06:45–01:07:32]** §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调 · `ChN §6.8 p.29` · 例

> This is the full formula. This is N equals 1, so it's not the most interesting case. Okay, maybe I should not spend too much time on it. So there is a special case which is related to the representation theory of a symmetric group. In this case, this measure, let's say epsilon 3 goes to infinity.

这是完整的公式。这是 N 等于 1，所以不是最有趣的情形。好，也许我不该在这上面花太多时间。有一个特殊情形与对称群的表示论有关。在这种情况下，这个测度，假设 epsilon 3 趋于无穷。

**[01:07:32–01:08:46]** §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调 · `ChN §6.8 p.29` · 例

> and Q goes to 0 such so that epsilon 3 squared Q is fixed. So, limits, limits, interesting limits. So, then this measure simplifies and it becomes the Plancherel measure studied by Vershik and Kerov. So this is the famous hook formula. So this is the product over the boxes of 1 over the hook length squared. So what is the hook? The hook is the arm plus the leg plus 1. And so if you don't take the limit epsilon 3. So they started, yeah, I mean, they were interested in what's called the microcanonical ensemble where they fixed the size of Young diagram.

并且 Q 趋于 0，使得 epsilon 3 的平方乘以 Q 保持不变。所以，极限，极限，有趣的极限。于是这个测度化简，变成 Vershik 和 Kerov 研究过的 Plancherel 测度。这就是著名的钩子公式。所以这是对方格取乘积，每个方格贡献 1 除以钩长的平方。那么什么是钩子？钩子就是臂加腿加 1。所以如果你不取 epsilon 3 的极限。所以他们开始，对，我是说，他们感兴趣的是所谓的微正则系综，其中固定杨图的大小。

**[01:08:46–01:09:18]** §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调 · `ChN §6.8 p.29` · 例

> and send it to infinity, right. So we work, so in physics, there are two sometimes equivalent approaches. You can work in the canonical ensemble, in the grand canonical ensemble, where you don't fix the size, but you fix the fugacity. And then sending the size to infinity corresponds to taking the limit when the fugacity goes to infinity. And so it's equivalent. So you can get the limit shape.

然后把它送到无穷，对吧。所以我们工作，在物理中，有两种有时等价的方法。你可以在正则系综中工作，在巨正则系综中，其中你不固定大小，而是固定逸度。然后让大小趋于无穷对应于取逸度趋于无穷的极限。所以它们是等价的。于是你可以得到极限形状。

**[01:09:18–01:09:48]** §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调 · `ChN §6.8 p.29` · 例

> from that. Yes, so one of the stories of this whole, I don't know, tale or ballad is the study of the asymptotics of these measures when the parameters epsilon 1 and epsilon 2 or epsilon 2 go to zero. So that's the story of limit shapes. So limit shape in this language would be

从中得到。对，所以这整个，我不知道，故事或歌谣的其中一条线索，是研究当参数 epsilon 1 和 epsilon 2 或 epsilon 2 趋于零时这些测度的渐近性质。这就是极限形状的故事。所以用这种语言，极限形状会是

**[01:09:55–01:10:49]** §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调 · `ChN §6.8 p.29` · 例

> When you send epsilon 1 to 0, keeping lambda fixed. So more generally... Sorry. Yes. No, no. Yes, please. Of the symmetric product. Right. Yeah, so this is something like the elliptic genus of C2. Not elliptic genus, but this is like homological expression.

当你把 epsilon 1 送到 0，同时保持 lambda 固定。所以更一般地……抱歉。对。不，不。对，请讲。对称积的。对。对，所以这有点像 C2 的椭圆亏格。不是椭圆亏格，而是这像同调表达式。

**[01:10:50–01:11:29]** §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调 · `ChN §6.8 p.29` · 例

> So if you do it in elliptic homology, what is trivial doesn't look trivial on the blackboard. It's something like a plethystic exponent, which is what symmetric product does. Yeah, it's... Okay, for the experts, let me explain. So this is... We're not alone. So we think that we live in R4, which is C2, but it's not just C2. It's a C2 which sits inside C4.

所以如果你在椭圆同调中做它，在黑板上，平凡的东西看起来并不平凡。它有点像 plethystic 指数，而对称积做的就是这种事。对，它是……好，对专家们，我来解释一下。所以这是……我们并不孤单。所以我们以为我们生活在 R4 中，也就是 C2，但它不只是 C2。它是位于 C4 内部的一个 C2。

**[01:11:29–01:11:56]** §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调 · `ChN §6.8 p.29` · 例

> And so, you see, I have four parameters, epsilon 1, epsilon 2, epsilon 3, epsilon 4. So there is a four-dimensional space hiding in this story. And our C2 is just a sliver of the reality, just a two-dimensional plane inside a four-dimensional space on which acts a three-dimensional torus. Three-dimensional because I have a constraint. And so this is the...

所以，你看，我有四个参数，epsilon 1、epsilon 2、epsilon 3、epsilon 4。所以这个故事里隐藏着一个四维空间。而我们的 C2 只是现实的一小条，只是四维空间里的一个二维平面，其上作用着一个三维环面。三维是因为我有一个约束。所以这是……

**[01:11:58–01:12:26]** §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调 · `ChN §6.8 p.29` · 例

> So it's a three-dimensional torus. It's a torus of SL_4. So it's something which preserves the volume form. And so it's C2, which is kind of abstracted. It's C2 with a bundle, a precisely bundle over it, two-dimensional bundle, and epsilon 3, epsilon 4 are the weights of this bundle. Okay, so the way contact with stars should work.

所以它是一个三维环面。它是 SL_4 的环面。所以它是保持体积形式的东西。而它是 C2，有点抽象化了。它是 C2 上带一个丛，一个它上面的〔?〕丛，二维丛，而 epsilon 3、epsilon 4 是这个丛的权。好，那么与〔?〕接触的方式应该行得通。

**[01:12:29–01:13:38]** §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调 · `ChN §6.8 p.29` · 例

> Okay, I did, yeah, I did not explain much, so this is, what Andrei said was that this is actually an integral sum over N, 0 to infinity, Q to the N, and then this is, there is an integral, integral in the sense of elliptic homology, integral, elliptic, over the Hilbert scheme of N points on C2 of the equivariant Equivalent Euler class, or Chern, so what would it be? It would be like, okay, in the language that Andrei was using, it's the integral of the wedge of exterior algebra of the cotangent bundle. And so this is, of course, minus 1 to the i, and, yeah, yeah, let me just, so if you didn't put here anything, and if you remember his lecture, that would be, that means that you are,

好，我做了，对，我没解释太多，所以这是，Andrei 说的是，这实际上是一个积分求和，对 N 从 0 到无穷，Q 的 N 次方，然后这是一个积分，椭圆同调意义下的积分，积分，椭圆，在 C2 上 N 个点的希尔伯特概形上，取等变的〔?〕欧拉类，或者陈类，那会是什么？它会像是，好，用 Andrei 用的语言，它是余切丛外代数的楔积的积分。当然这是负 1 的 i 次方，还有，对，对，让我只是，所以如果你在这里什么都不放，并且如果你记得他的讲座，那会，那意味着你是，

**[01:13:38–01:15:02]** §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调 · `ChN §6.8 p.29` · 例

> and so on and so forth. And so on and so forth. And so on and so forth. And so on and so forth. And now you can ask, how come I've broken the symmetry between 3 and 4, but because of the symplectic nature of, because it's a symplectic manifold, well, you can check from this formula that actually you can exchange it for 3 epsilon 4. Yes, yes, it's because of T star. Yeah, because of T star. Well, okay, this is, okay, T star is actually an effective description for something more profound, but it's...

如此等等。如此等等。如此等等。如此等等。现在你可以问，我怎么破坏了 3 和 4 之间的对称性，但因为它的辛性质，因为它是一个辛流形，嗯，你可以从这个公式检验出，实际上你可以把 epsilon 3 和 epsilon 4 交换。对，对，这是因为 T star。对，因为 T star。嗯，好，这是，好，T star 实际上是对某种更深刻东西的有效描述，但它是……

**[01:15:02–01:15:42]** §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调 · `ChN §6.8 p.29` · 例

> For the purposes of this calculation, it's because of this stuff. So the way I wrote it here, this works already in elliptic homology. So think of this as a class in elliptic homology. So this is the denominator. So denominator comes from the tangent space to the Hilbert scheme itself.

就这个计算而言，这是因为这些东西。所以我在这里写的方式，这已经在椭圆同调中成立。所以把它看作椭圆同调中的一个类。这是分母。分母来自希尔伯特概形本身的切空间。

**[01:15:42–01:16:30]** §7 特殊极限：Plancherel 测度、极限形状与 Hilbert 概形上的椭圆上同调 · `ChN §6.8 p.29` · 例

> and then the numerator comes from whatever class you want to integrate. It was an original formula. Okay, so to make, okay, so for general N, life is not so simple. In fact, already for N equals to 2 and, right, for N equals to 2, this partition function already describes conformal blocks.

然后分子来自你想积分的任意类。这是原本的公式。好，所以为了让，好，对于一般的 N，事情就没那么简单了。事实上，已经对 N 等于 2 并且，对，对 N 等于 2，这个配分函数已经在描述共形块。


## §8 N=2 配分函数、椭圆曲线上的共形块与极点抵消

**[01:16:34–01:17:44]** §8 N=2 配分函数、椭圆曲线上的共形块与极点抵消 · `ChN §6.7 p.28` · 注

> of 2d CFT on the elliptic curve with the parameter Q with one puncture. So if Stas were to do what he was doing yesterday on the two-dimensional torus as opposed to a domain, and he had a specific defect inserted there, and he took a continuous limit, and then he managed to factorize it into the product of holomorphic and antiholomorphic objects, the holomorphic object would turn out to be, I'm sorry, I erased half of it, okay. How to what? Yeah, you have pairs of Young diagrams, pairs of Young diagrams. N equals 2 means pairs. Okay, since I have only like one minutes left, right, so as yesterday was explained, everything is related to everything, so pairs of Young diagrams are related to representation theory of GL_2-hat.

二维 CFT 在带参数 Q 的椭圆曲线上、带一个穿孔的共形块。所以如果 Stas 要把他昨天在二维环面上做的事，而不是在区域上做，并且他在那里插入一个特定的缺陷，然后取连续极限，接着设法把它分解成全纯对象和反全纯对象的乘积，那么全纯对象会变成，抱歉，我把它擦掉了一半，好。怎么——什么？对，你有杨图对，杨图对。N 等于 2 意味着成对。好，因为我只剩大概一分钟了，对吧，所以正如昨天解释的，一切与一切相关联，所以杨图对与 GL_2-hat 的表示论相关。

**[01:17:44–01:18:18]** §8 N=2 配分函数、椭圆曲线上的共形块与极点抵消 · `ChN §6.7 p.28` · 注

> And inside the GL_2-hat, there is SL_2-hat, and there is Drinfeld–Sokolov, which gives you Virasoro out of SL_2-hat, which is the symmetry of the Liouville theory. So this is, I mean, it's roughly the explanation. Okay? So there is a part which, so one Young diagram is almost trivial because it corresponds to just a free boson, free boson. And so that's why this is Liouville, Liouville.

而在 GL_2-hat 里面，有 SL_2-hat，还有 Drinfeld–Sokolov，它从 SL_2-hat 给出 Virasoro，也就是 Liouville 理论的对称性。所以这是，我是说，这大致就是解释。好吧？所以有一部分，一个杨图几乎是平凡的，因为它只对应于一个自由玻色子，自由玻色子。所以这就是为什么这是 Liouville，Liouville。

**[01:18:18–01:18:51]** §8 N=2 配分函数、椭圆曲线上的共形块与极点抵消 · `ChN §6.7 p.28` · 注

> Liouville plus free boson, actually. So we need to decouple these factors. Okay, so tomorrow we'll introduce a new tool for studying these partition functions and studying expectation values there, which this new tool is called the QQ character. So there will be, no, what? No, this is too simple. No, no, no, forget about it. Forget about it. So what do you want?

实际上是 Liouville 加上自由玻色子。所以我们需要解耦这些因子。好，所以明天我们会引入一个新工具来研究这些配分函数以及研究那里的期望值，这个新工具叫做 QQ 特征标。所以会有，不，什么？不，这太简单了。不，不，不，忘了吧。忘了吧。那么你想要什么？

**[01:18:56–01:19:28]** §8 N=2 配分函数、椭圆曲线上的共形块与极点抵消 · `ChN §6.7 p.28` · 注

> No, it's a new special function. It's a conformal block of Liouville theory. It's a special function. I mean, when Q goes to zero, it reduces to hypergeometric functions, and then you can expand the hypergeometric functions. Okay, sometimes, since I have parameters, I can play with parameters. Sometimes, if there are some rational relations between epsilons or A's,

不，它是一个新的特殊函数。它是 Liouville 理论的共形块。它是一个特殊函数。我是说，当 Q 趋于零时，它退化为超几何函数，然后你可以展开这些超几何函数。好，有时候，因为我有参数，我可以摆弄参数。有时候，如果 epsilon 或 A 之间存在某些有理关系，

**[01:19:28–01:20:39]** §8 N=2 配分函数、椭圆曲线上的共形块与极点抵消 · `ChN §6.7 p.28` · 注

> Things can simplify. So sometimes you get hypergeometric functions just without taking limits. I want to finish by saying that you may worry that I have things in denominator, and things in denominator sometimes vanish, and sometimes you get poles. So the poles are when A alpha minus A beta plus epsilon 1 times, so poles at when I and J are both greater than 1. So, but sometimes these poles are not so bad. So they are, sorry, what do you mean? You mean that some of them actually cancel. Sometimes they cancel, right. So, for example, if epsilon 1 over, so if the ratio,

事情可以化简。所以有时候你不需要取极限就能得到超几何函数。我想最后说的是，你可能会担心我的分母里有东西，而分母里的东西有时候会为零，有时候你会得到极点。极点出现在 A alpha 减 A beta 加 epsilon 1 乘以……的时候，所以当 I 和 J 都大于 1 时出现极点。但是有时候这些极点并不可怕。所以它们是，抱歉，你是什么意思？你是说其中有一些实际上会抵消。有时候它们会抵消，对吧。所以，比如，如果 epsilon 1 除以，所以如果比值，

**[01:20:40–01:21:17]** §8 N=2 配分函数、椭圆曲线上的共形块与极点抵消 · `ChN §6.7 p.28` · 注

> of epsilon 1 to epsilon 2 is a positive rational number, then the individual contributions will have poles, there will be poles, but they cancel. And that has to do with the fact that the fixed point set in the moduli space, for example, in the Hilbert scheme of points, is not isolated. No, this is not the way I put it.

epsilon 1 与 epsilon 2 的比值是一个正有理数，那么各个单独的贡献会有极点，会有极点，但它们会抵消。这与以下事实有关：模空间中的不动点集，例如在点的希尔伯特概形中，不是孤立的。不，这不是我表述的方式。

**[01:21:17–01:22:12]** §8 N=2 配分函数、椭圆曲线上的共形块与极点抵消 · `ChN §6.7 p.28` · 注

> but compact. And if you have a pole when A's are involved, then this fixed point set is non-compact and you have an actual singularity, actual pole. Okay, so let's stop. So you just... I'm finished. I have said, oh, okay. There is five minutes, but so, at least you can make... Sorry, I misunderstood your... No, no, no, I said less than ten minutes, but it's still... Okay, I see. You should at least make some, maybe conclusion, some maybe fix, yeah, what you said, because... Okay, okay, so... Some people, I believe, are lost. All right, so what are we trying to achieve here? So we are...

而是紧的。如果在涉及 A 的时候出现极点，那么这个不动点集是非紧的，你就有一个真正的奇点，真正的极点。好，那我们停下来吧。所以你只是……我讲完了。我说了，哦，好。还有五分钟，但所以，至少你可以做一个……抱歉，我误解了你的……不，不，不，我说的是不到十分钟，但它还是……好，我明白了。你至少应该做一些，也许结论，也许修正，对，你所说的，因为……好，好，所以……我相信有些人已经跟不上了。好吧，那么我们在这里想达到什么？我们是在……


## §9 收尾：可观测量的方程、自旋链、预势与极限形状

**[01:22:12–01:22:53]** §9 收尾：可观测量的方程、自旋链、预势与极限形状 · 正文

> So I defined some, I defined, I didn't explain where I got it from, but I defined some measure, which I can normalize on the set of multi-partitions. And we want to study expectation values of some observables by definition, so all evaluated on a lambda. So, and the claim is that there are observables

所以我定义了一些，我定义了，我没有解释它是从哪来的，但我定义了某个测度，我可以在多分拆集合上归一化它。我们想研究一些可观测量的期望值，按定义，所以都在一个 lambda 上取值。所以，断言是存在一些可观测量

**[01:22:59–01:23:40]** §9 收尾：可观测量的方程、自旋链、预势与极限形状 · 正文

> So observables are just functions on this set of multi-partitions, some functions of set of multi-partitions, for which expectation values solve interesting equations. Interesting equations. And so equations are Knizhnik–Zamolodchikov equation.

所以可观测量就是在这个多分拆集合上的函数，多分拆集合的某些函数，它们的期望值满足有趣的方程。有趣的方程。这些方程是 Knizhnik–Zamolodchikov 方程。

**[01:23:50–01:24:31]** §9 收尾：可观测量的方程、自旋链、预势与极限形状 · 正文

> For which current algebra? Belavin, Polyakov, and Zamolodchikov. It all depends on the choice of observables, so it's a clever, I mean, it's a game. So I give you an observable, then you prove that it solves this equation. So BPZ for Virasoro, and now people pushed it to W3, maybe WN.

对哪个流代数？Belavin、Polyakov 和 Zamolodchikov。这全都取决于可观测量的选取，所以这是一个巧妙的，我是说，这是一个游戏。所以我给你一个可观测量，然后你证明它满足这个方程。所以对 Virasoro 是 BPZ，现在人们把它推到了 W3，也许 WN。

**[01:24:33–01:26:11]** §9 收尾：可观测量的方程、自旋链、预势与极限形状 · 正文

> spin chains, so they could be wave functions of spin chains, of ADE spin chains, and also ADE hat, and the partition function itself, so Z as a function of epsilon 1, epsilon 2, if you take the limit when both epsilon 1 and epsilon 2 go to 0, has the proper normalization, has the asymptotics, so this leading singularity, depends on epsilon 3, Q, whatever parameters are left. And this is the prepotential of some special Kähler geometry. Special Kähler is one word. I mean, it's not a geometry also known as Seiberg–Witten geometry. And so, quite often, there is a family of curves with creature-aware data which

自旋链，所以它们可以是自旋链的波函数，ADE 自旋链的，以及还有 ADE hat 的，还有就是配分函数本身，所以 Z 作为 epsilon 1、epsilon 2 的函数，如果你取 epsilon 1 和 epsilon 2 都趋于 0 的极限，它具有恰当的归一化，具有渐近性，所以这个领头奇点依赖于 epsilon 3、Q，以及剩下的任何参数。这是某个特殊 Kähler 几何的预势。“Special Kähler”是一个词。我是说，它也不是一种也叫 Seiberg–Witten 几何的几何。所以，相当经常地，存在一族曲线，带有〔?〕数据，它们

**[01:26:13–01:27:34]** §9 收尾：可观测量的方程、自旋链、预势与极限形状 · 正文

> which capture these asymptotics. And the asymptotics at the level of these Young diagrams corresponds to the limit shape problem. So it's a generalization, kind of vast generalization of the Vershik–Kerov problem. And also, there are other interesting limits when epsilon 2 goes to 0 and epsilon 1 is fixed. So this partition function still keeps surprising, so there is an interesting asymptotics with less singularity, so it has an additional parameter. So that describes, well, in a sense, it describes a deformation of special geometry, and you can call it quantization, and sometimes it is quantization, and sometimes it's a classical geometry, but in a rotated complex structure.

它们刻画这些渐近性质。而这些杨图层面的渐近性质对应于极限形状问题。所以它是 Vershik–Kerov 问题的一个推广，一种相当大的推广。另外，当 epsilon 2 趋于 0 而 epsilon 1 固定时，还有其他有趣的极限。所以这个配分函数继续令人惊讶，所以存在一种奇性更少的有趣渐近，所以它有一个额外的参数。所以这描述，嗯，在某种意义上，它描述了特殊几何的形变，你可以称之为量子化，有时候它确实是量子化，有时候它是一种经典几何，但处于旋转过的复结构中。

**[01:27:35–01:28:02]** §9 收尾：可观测量的方程、自旋链、预势与极限形状 · 正文

> So let's discuss it in more detail. This is a famous Cherenik mistake. It's a twist of a potential. Okay. Okay, so that was an announcement for two other lectures, one of which is kind of a half a year course. No, no, we will not go through all of that.

让我们更详细地讨论它。这是一个著名的 Cherenik 错误。它是势的一个扭曲。好。好，那是对另外两场讲座的预告，其中一场差不多是半年的课程。不，不，我们不会把那些全都过一遍。

**[01:28:02–01:28:39]** §9 收尾：可观测量的方程、自旋链、预势与极限形状 · 正文

> I believe, I believe, yes. Our goal is to connect to specifically elliptic Calogero–Moser system. I see. Or maybe, number of particles. For N, for capital N, the measure which I described with this ace, with N ace, describes the quantization and the deformation of elliptic Calogero–Moser system with N particles. N is N. No, no, there is. Yes.

我相信，我相信，对。我们的目标是特别联系到椭圆 Calogero–Moser 系统。我明白了。或者也许，粒子数。对于 N，对于大写 N，我在上面用这个 A、用 N 个 A 描述过的测度，描述了具有 N 个粒子的椭圆 Calogero–Moser 系统的量子化和形变。N 就是 N。不，不，有的。对。

**[01:28:39–01:29:15]** §9 收尾：可观测量的方程、自旋链、预势与极限形状 · 正文

> There is elliptic because there is an elliptic curve. On the blackboard there is nothing, just nothing. Because these measures, they are small different measures of uniform measure. So the series is kind of dominated by the uniform measure, which is just the nth power of the Wittgen function. Oh my god, yes.

之所以是椭圆，因为有一条椭圆曲线。黑板上什么都没有，就是什么都没有。因为这些测度与均匀测度差别很小。所以这个级数在某种程度上由均匀测度主导，而均匀测度就是 Wittgen 函数的 n 次方。哦我的天，对。

**[01:29:15–01:29:43]** §9 收尾：可观测量的方程、自旋链、预势与极限形状 · 正文

> It turns out that elliptic Calogero–Moser is actually related to the A_0-hat spin chain. And it's for theta not being elliptic, yeah? Yeah, it's a rational case. It's for rational theta. So, in this famous exchange of letters with you, you wrote a formula for general beta and zaz for general Cartan matrix, but...

结果表明，椭圆 Calogero–Moser 实际上与 A_0-hat 自旋链相关。而且它是针对 theta 不是椭圆的情形，对吧？对，这是有理情形。是对于有理 theta 的。所以，在这次与你的著名通信中，你写了一个关于一般 beta 和〔?〕、关于一般 Cartan 矩阵的公式，但……

**[01:29:44–01:30:29]** §9 收尾：可观测量的方程、自旋链、预势与极限形状 · 正文

> I don't think that at the time you knew that you could also put a fine Cartan matrix there. Because it actually requires an extra parameter. Epsilon 3 is a parameter which only appears once you have Once the Dynkin diagram of the corresponding algebra has non-trivial π_1 as a loop. So it's the additional key. Loop, π_1, has a fundamental group. The Dynkin diagram is not simply connected. H1. H1, okay. No, but it could be, yeah, okay. It corresponds to H1. It's H1, of course, of course.

我不认为当时你知道你也可以在那里放一个仿射 Cartan 矩阵。因为它实际上需要一个额外的参数。epsilon 3 是一个只有在你拥有——一旦相应代数的 Dynkin 图具有非平凡的 π_1，也就是一个环路时才出现的参数。所以它是额外的钥匙。环路，π_1，有基本群。Dynkin 图不是单连通的。H1。H1，好。不，但它可能是，对，好。它对应于 H1。它是 H1，当然，当然。

**[01:30:29–01:30:54]** §9 收尾：可观测量的方程、自旋链、预势与极限形状 · 正文

> Maybe Vanya will generalize it to non-abelian parameters. Maybe there is a non-abelian epsilon parameter. So then, for the monster algebras, maybe it will be a non-abelian extension. What do you call the algebras which correspond to multiple loops? Hyper-hyperbolic. Ultra-hyperbolic. Okay.

也许 Vanya 会把它推广到非阿贝尔参数。也许存在一个非阿贝尔 epsilon 参数。那么，对于怪物代数，也许它会是一个非阿贝尔扩张。对应于多个环路的代数你叫它什么？超双曲的。超超双曲的。好。
