# Nikita Nekrasov, BIMSA 2024, Integrable Many-Body Systems and Gauge Theories · 第 4 讲（4/5）— 英文转写

全讲时长 01:38:29（5909 s）；本文件覆盖 00:00:05–01:38:24。
英文为 faster-whisper large-v3 转写 + `BLK-005_p04_fixes.tsv` 纠错后的结果，
口语未做书面化改写。本课程为黑板讲座，无讲义页，故源码 `page`/`anchor` 留空，
`section` 指向 `notes_map.md` 的课程大纲；逐块元数据见 `alignment.jsonl`。


## §1 开场回顾与两类可观测量的提出

**[00:00:05–00:00:42]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

Okay, Nikita Nekrasov with kitchen systems. Okay, so I would like to start by thanking the previous lecture for explaining that what we discussed yesterday was the equivariant genus, in fact the generating function of the equivariant genus or of equivariant genera.

**[00:00:48–00:02:10]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

of the moduli spaces of rank-N charge-K instantons, which are mathematically torsion-free sheaves, rank-N torsion-free sheaves on P2, trivial over fixed line at infinity, and so this was This is a function, so this values, it takes values in whatever cohomology theory you prefer of a point, equivariant cohomology with respect to the group of change of trivialization of the sheaf at infinity cross GL2, which acts on P2, preserving the line at infinity.

**[00:02:11–00:03:16]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

And so I had parameters Q1 and Q2, which sort of live in the maximal torus of GL2, and K is the, yeah. Now this is somehow a change in notation, so this was Q3, which was e to the epsilon 3 in my lecture yesterday. And so this is a useful point of view except that it sort of treats the parameters Q1, Q2, and Q3 in a very different manner. So Q1 and Q2 are sort of very important because they rotate the space on which the sheaves live, and Q3 is just this strange parameter which you use to weight the exterior.

**[00:03:16–00:04:41]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

exterior powers of the tangent bundle so today we will remedy this and restore the democracy so but of course to go to the next level you have to you have to suffer a little bit and sometimes it means sorry for cultural references you have to hang on the cross so And so this is done by crossed instantons. So this is to be discussed. I want to continue the logic of the presentation. So the logic was the following, that the localization gives you a way to present this genera as sums over fixed points.

**[00:04:41–00:05:22]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

And I, without explanation, I just presented to you the fixed points as collections of partitions. And so this whole thing became just the partition function of some stat mech model. But we are not interested in partition function per se. We want to study correlation functions. And so the main question is, what are the good observables?

**[00:05:22–00:06:05]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

And as you have probably learned from the lecture by Stas Smirnov, there are two types of interesting observables. There are order operators and disorder operators. And so we will study the order and disorder operators for this model. Well, it depends. Order. Yes, yes. Over N Young diagrams.

**[00:06:23–00:07:01]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

I was, I was, of course, of course, of course, yes, because they were talking to each other, they were talking to each other. In fact, somebody asked me, maybe Vanya asked me, so each of, so they had labels, alpha and beta, so alpha was talking to beta. Oh, Senya asked, sorry, sorry, sorry, sorry, that was a very important question. Okay, so border and disorder operators.

**[00:07:02–00:07:28]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

Well, the word operator here doesn't mean much yet because I did not present this as a kind of Hamiltonian problem when you have some operators acting on some space of states, but it is also possible, and if you're interested in details, you can ask Professor Connor, who represents the same thing as a matrix element or maybe as a trace of some product of vertex operators for some.

**[00:07:28–00:08:02]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

multiple toroidal algebra. And so then everything indeed has interpretation in terms of operators, but here I'm talking about operators in kind of physical sense. They should really be called observables in the sense of probability theory, complexified probability theory. Okay, so what's the difference between order and disorder? Well, order is just something, order operators are something which can be defined kind of simply.

**[00:08:02–00:08:30]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

Your original problem is some measure on some measurable set, maybe complexified measure, and the order operator just functions on this measurable set, so something which you can easily define to be, whose expectation value you define simply as an integral against the measure. So, well, it turns out that there are kind of smarter ways of organizing.

**[00:08:30–00:09:42]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

These functions, so we want to have some way of assigning an interesting quality to the collection of Young diagrams using essentially the characters which we presented last time. So let me first start by introducing the Y-observable. So Y-observable, and just anticipating Vanya's question, So the letter Y was invented for its own reasons, but indeed there is some relation to the Y functions of the Y systems. And there will be also Q functions. This is not a question, this is a name. No, the question Y was in Smirnov's talk, so I'm only talking about how.

**[00:09:46–00:10:14]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

Of course, of course, of course, we will be doing exactly that. The smart thing to do is to introduce order operators, disorder operators, stare at them, you have no idea what to do with them, but then you bring them together and then life starts. Just like in the book of creation, of course. Okay, so the observable carries the letter X. X is a part of observable.

**[00:10:14–00:11:17]** §1 开场回顾与两类可观测量的提出 · `ChN §7 p.29` · 引子

It's a parameter, but it is evaluated on my random variable, which is a collection of Young diagrams. And so what's the evaluation? Well, it's a product over this indices alpha from 1 to N. And then you need to remember this picture we had with blue and red boxes. So let me specify.


## §2 Y 可观测量的定义、有理展开、椭圆上同调与极点

**[00:11:37–00:13:00]** §2 Y 可观测量的定义、有理展开、椭圆上同调与极点 · `ChN §7.8 p.36` · 定义

So this is, so the content with index 1, 2 of a box, which is, remember collection i and j, is just epsilon 1 times i minus 1 plus epsilon 2 times j minus 1. And this is written for the cohomological theory and for the elliptic, you just put the theta function. So what is it? So it's a rational function, so this observable takes values in the rational functions of X, so valued in, well, rational or meromorphic, depending on, again, which of X for cohomological theory, or this would be degree N line bundles on elliptic curve in the elliptic theory. And so what it does, so it's...

**[00:13:00–00:13:32]** §2 Y 可观测量的定义、有理展开、椭圆上同调与极点 · `ChN §7.8 p.36` · 定义

It gives you a section of a degree and line bundle whose zeros tell you the positions of the boxes which can be added to the corresponding Young diagrams, and the poles give you the positions of the boxes which can be added. So it's just a useful thing to have, and why is it useful?

**[00:13:33–00:15:13]** §2 Y 可观测量的定义、有理展开、椭圆上同调与极点 · `ChN §7.8 p.36` · 定义

In the rational case, if you expand it at infinity, it gives you the Chern characters of universal sheaf evaluated at the point. Why is what? Oh, okay. Not quite. No, no. It's an accidental fact for... for A1 type theories. Yeah, for A1. It's more complicated for other theories. No, no. Y, of course, is very important in describing Seiberg–Witten curve, but it's a complicated object, actually. So we'll... I hope we'll get to the Seiberg–Witten curve. So for the N equals to 2 star theory, the...

**[00:15:13–00:15:48]** §2 Y 可观测量的定义、有理展开、椭圆上同调与极点 · `ChN §7.8 p.36` · 定义

W, which you mentioned, which would be a point on elliptic curve, would be the ratio of Y over Y of X plus the mass. So Y itself is a very complicated object, actually. Trigonometric, well, but it's okay. So once you have this, it's kind of easy. Yeah. No, it's, okay, so both rational and trigonometric cases are special in the sense that there is a special point where you can expand things.

**[00:15:48–00:16:22]** §2 Y 可观测量的定义、有理展开、椭圆上同调与极点 · `ChN §7.8 p.36` · 定义

And on elliptic curve, you lose this property. So you have to think slightly differently globally. You just have to think about the object of elliptic cohomology this thing represents. And I just said what it is. This is the universal sheaf localized to the point.

**[00:16:23–00:16:52]** §2 Y 可观测量的定义、有理展开、椭圆上同调与极点 · `ChN §7.8 p.36` · 定义

0 inside C2, which is P2 minus P1 infinity. So it's a point which is fixed by the action of the torus. And this rank N sheaf, which, so we have rank N sheaves, which are parameterized by the moduli space. And you take the universal sheaf over the product of the moduli space at P2. And then you homologically, you know, take the homological fiber over the point at 0. And so that gives you an object.

**[00:16:52–00:17:23]** §2 Y 可观测量的定义、有理展开、椭圆上同调与极点 · `ChN §7.8 p.36` · 定义

elliptic cohomology of the moduli space, which is represented by this y-function. So of course, there is just, Andrew would have said the whole thing just in one word, without any formulas, but I mean, I'm trying to present it as a stat-mech problem, so I have to write lots of formulas. Yes, Kono. No, no, no, no, just minus one. I think so, yeah, yeah, because it's, so what this thing is, it's like the determinant

**[00:17:24–00:17:56]** §2 Y 可观测量的定义、有理展开、椭圆上同调与极点 · `ChN §7.8 p.36` · 定义

of X minus matrix phi if this were a finite matrix. So when you expand log of something minus, you get just a single minus 1. If you had plus, then it would be minus 1 to the alternating. Unfortunately, Sasha Veselov has left, and this is the matrix phi from his lecture. Matrix M from his lecture.

**[00:17:57–00:18:30]** §2 Y 可观测量的定义、有理展开、椭圆上同调与极点 · `ChN §7.8 p.36` · 定义

Right, right. That's why it's in quote marks. Well, this theory is not that pathological, actually. But it's just, I mean, we can discuss that. It's just that the fact that once you go to six dimensions, the parameter x becomes the choice of flat connection on torus.

**[00:18:30–00:19:08]** §2 Y 可观测量的定义、有理展开、椭圆上同调与极点 · `ChN §7.8 p.36` · 定义

and there is no well there are special points maybe when it's trivial but there is no analog of infinity so well there are several well the perturbative regime is when Q goes to zero so this is where the whole thing just disappears okay so this is so it's this is the observable and it's kind of defined locally in terms of my random variables so I give you lambdas and we just compute this

**[00:19:08–00:19:39]** §2 Y 可观测量的定义、有理展开、椭圆上同调与极点 · `ChN §7.8 p.36` · 定义

nothing terrible happens. The only thing which is kind of unpleasant is that it is a meromorphic function, so it has poles. And as I hinted here, this expression is meant to represent something like the Chern polynomial. So if E were a vector bundle, not a sheaf, this actually would have summed up to indeed a polynomial in X.

**[00:19:39–00:20:08]** §2 Y 可观测量的定义、有理展开、椭圆上同调与极点 · `ChN §7.8 p.36` · 定义

And even in elliptic cohomology, it would have meant that you would have just a holomorphic section of some line bundle over E, not a meromorphic one. So it means that this, which kind of reflects the fact that it's not a good thing to restrict the sheaf at a point. It's not a very good object.


## §3 消极点与 qq-character 级数的诞生

**[00:20:09–00:20:53]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

It turns out that there is a way to fix that problem. E to the epsilon 1, e to the epsilon 2, yeah. I'm just, so, in Andrew's lecture, he was always using multiplicative notations, and I'm kind of used to additive notations, so I'm, so epsilon is for additive, Q is for multiplicative, and the generating parameters, they have a slash, so they will not get...

**[00:21:00–00:21:39]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

Okay, so what do I mean by remedying this problem? So let's suppose that I'm evaluating the expectation value of Y. And for convenience, let me shift the argument of Y by epsilon 1 and epsilon 2. So by definition, this means that I'm taking 1 over Z, and then take the sum over all lambdas, the measure which we had yesterday.

**[00:21:40–00:22:29]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

and then just evaluate y of x, sorry, y of, evaluate it at lambda 1. So, okay, so it will be some function, depends on epsilon here. By the way, I'm not sure we know what does it mean to study one over equivariant genus. Maybe, anyway, it might have some meaning. No, no, maybe it has a meaning.

**[00:22:30–00:23:04]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

Okay, thank you. We should be careful in algebraic geometry, normalization means something completely different. So, okay, but let's just look at it. So this is my definition of expectation value, and let's just see where are the poles, so there are poles. So this expression has poles in X. So where are they? Well, let's...

**[00:23:10–00:23:49]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

Yeah, because it cancels out. So the perturbative part is here and there, so it just cancels. For this purpose, check your notes from yesterday. Okay, so by this definition, the poles come from... So the poles happen at points of the form A alpha plus...

**[00:23:50–00:25:22]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

some linear combination for some i, j so poles and they come from the sum of all Young diagrams all collections of Young diagrams for which from configurations where the inner boundary of lambda alpha contains the box i, j so So in the ensemble of all Young diagrams, the ones in which the diagram associated to the color alpha has the box ij in here, they will contribute to the poles of this expectation value. Okay, but now let's do the following. Let's remove ij from lambda alpha.

**[00:25:22–00:26:12]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

Great if we could just copy and paste. So that way, so this is where it was, this is where it was, this is where it was. So I performed a little bit of surgery. So I removed the red box. Sorry, it's not, okay. Enjoy it a little bit more carefully. And now, now it became the blue box. And two red boxes appeared. So let me call this lambda.

**[00:26:12–00:27:32]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

alpha tilde so this is just saying it's when I say that I'm removing I'm just saying that to the collection of this type I can associate another collection where at the place alpha I replaced lambda alpha by lambda alpha tilde and so of course the contribution of that diagram So this expectation values is something finite, it has no pole at this point, but now we want to, I want to point out that the evaluation of Y, of Y of X now, without a shift, at this guy, and when X is equal to what we had before, is equal to zero. So precisely because now this box became the blue box.

**[00:27:32–00:28:39]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

and the blue boxes are in the numerator and if there is no shift then that's exactly where the zero will be. So it means that there is a chance that if I add to this observable something proportional to inverse of Y then maybe the pole will cancel if we adjust the numerator properly.

**[00:28:46–00:29:17]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

The first thing which we should do is to introduce the instanton counting parameter Q here because the weight of that diagram, the size of that diagram is one less than the size of that diagram. So since we weight diagrams with the weight Q to their size, we need to account for that. So there will be a Q in front of it, so we can think of this as a small correction because Q is small.

**[00:29:18–00:30:00]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

and then the question is what should we put in the numerator and a little bit of computation shows that according to the rules of Krich-Virginus more or less everything which is downstairs should be accompanied by the same thing upstairs shifted by x, by epsilon 3 and then there is some symmetry here which I guess it should be epsilon, maybe it should be minus epsilon

**[00:30:00–00:31:01]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

Okay, I will write a general formula now. Sorry, I apologize. I don't remember details of that type. And so if you're not careful, you think that's the end of it. But it turns out there is a... Yeah. So now... So we've cancelled the poles of this expression using the zeros of that expression, but the price we paid was that we had a numerator, and this has now new sets of poles, and those poles have positions which are shifted by epsilon-3 and epsilon-4. And that's the voice of the oppressed, so the epsilon-3 and epsilon-4 which we didn't use before, we didn't take them seriously, now they want to be taken seriously.

**[00:31:01–00:31:46]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

And so we need to add more terms to cancel poles at A alpha plus epsilon 3 plus and also epsilon 4. And so begins the story where you kind of see proliferation of poles. You keep adding terms. They are multiplied by smaller and smaller coefficients. And then you cross your fingers and then you end up writing the whole formula for the whole series.

**[00:31:46–00:32:37]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

which happens to be convergent. And that's actually a fortunate thing which was not guaranteed. And we will maybe mention some generalizations of this model where this series only makes sense as a formal power series. All right, so now I want to write the formula. So, okay, let's do it slowly. So there is a limit in the rational and trigonometric case.

**[00:32:37–00:33:07]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

where you can send epsilon 3 or epsilon 4 to infinity and Q to 0 simultaneously. And that would kill some of this term, some of those terms, and make it simpler, make it look simpler. But I want to, first I want to present this formula and then we'll do certain manipulation to the whole model and we'll get to the models you want to discuss by other routes, so by the orbital procedure.

**[00:33:07–00:33:41]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

But it's true that, okay, maybe I should say that if in the original measure, mu, instead of the numerator being exactly the denominator with arguments shifted by epsilon 3, my numerator was something else, like the content polynomial, then this procedure would have stopped at the...

**[00:33:41–00:34:53]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

second step numerator would be some polynomials or fixed holomorphic sections of a line bundle of appropriate degree and so they would not we would not have generated extra poles by adding this term so there are simpler models which are limits of what we discussed so the whole thing is now called the X-observable actually it's chi so this is and this observable is called the qq-character and by I think it actually has a term already at this order so this tiny correction which you would not have observed if epsilon 1 or epsilon 2 was equal to 0

**[00:34:53–00:35:23]** §3 消极点与 qq-character 级数的诞生 · `ChN §7.9 p.37` · 构造

This is what makes this, it just, it opens the window into the whole new world, actually. So this is a very important, easily overlooked factor. So this qq-character is a generalization of Q characters introduced by Frenkel and Reshetikhin. And the reason it's called QQ is not because of the one flew over the QQ nest.


## §4 基本 qq-character 公式：全纯性和 A 参数

**[00:35:23–00:36:01]** §4 基本 qq-character 公式：全纯性和 A 参数 · `ChN §7.9 p.37` · 定理

But because of the Q1 and Q2 parameters in this equivariant K-theory. So these are for equivariant parameters. Maybe we should call Q1, Q2. All right, so let me write the formula. Again, I apologize. So the formula is the following. So chi of x is a sum over a single Young diagram. So this actually should be called the fundamental.

**[00:36:09–00:37:18]** §4 基本 qq-character 公式：全纯性和 A 参数 · `ChN §7.9 p.37` · 定理

So there is Q to the power, the size of Young diagram. So you should think of these terms. So this corresponds to the empty diagram, and this corresponds to the single box Young diagram. And then we, yes, yes, yes. No, no, but you cannot remove a point because the rest of the ideal is there. If you remove the point, you, right.

**[00:37:31–00:38:19]** §4 基本 qq-character 公式：全纯性和 A 参数 · `ChN §7.9 p.37` · 定理

Very good. Very, very good question. Oh, I erased. I already wrote it. It was a partition function of crossed instanton. No, okay. I'm joking. No, I wrote it, but I didn't explain what it is. No, we're guessing there. We're guessing there by meditating on the formula. So first we need the formula, and then we'll understand where it comes from. No, no, no, no. I did not. I did not. Okay. Times. So the ingredients are familiar to you by now.

**[00:38:20–00:39:36]** §4 基本 qq-character 公式：全纯性和 A 参数 · `ChN §7.9 p.37` · 定理

but the coefficients are now different so now what are we doing with them so this is x plus epsilon plus epsilon 2 plus the 3, 4 content this is x plus so I should again use the column chalk to make it more accessible so now I'm using the another version of the content where The content of the box is measured using epsilon 3 and epsilon 4. So what do you see here? So, okay, so this is some expression build out of the Y functions. It is built according to the shape of the Young diagram we are summing over. So we just, so we use the contents of the boxes of that Young diagram to shift the arguments of the Y-absorbable, which was the observable on the ensemble of N Young diagrams.

**[00:39:36–00:40:11]** §4 基本 qq-character 公式：全纯性和 A 参数 · `ChN §7.9 p.37` · 定理

Those guys. And then there is a prefactor which is precisely the prefactor of Krisch-Varginas of the Hilbert scheme of points of k points where k is the size of this diagram on C2, but now the z parameter is e to the epsilon 1, so it's q1. And it is equivariant with respect to the torus which acts on this guy

**[00:40:16–00:41:17]** §4 基本 qq-character 公式：全纯性和 A 参数 · `ChN §7.9 p.37` · 定理

with weights Q3 and Q4. So this whole thing is really just a push forward in the K-theory, in the elliptic cohomology of K-theory of the Hilbert scheme of points on C2, but this is not the C2 on which our original instantons were living. And so it's a C2 on which the torus, some torus, acts with weights Q3 and Q4. So while you were gone, I changed the argument of crucial arguments. And so now we're kind of trying to make lines slip with lamps because so they're all soft. So the guys who were just kind of silent observers for the original problem, this epsilon 3.

**[00:41:17–00:42:26]** §4 基本 qq-character 公式：全纯性和 A 参数 · `ChN §7.9 p.37` · 定理

which was just sitting in a numerator, didn't do much, wasn't doing much, now became quite important because now they're all over the denominator of this localization formula. But, okay, you can ask why bother, why all this trouble? Well, it's worth doing that because the main theorem says that, the theorem which is elementary in this case, says that The expectation value of this observable is holomorphic in X. So all poles have been cancelled. So, in fact, it means that you can write it as a product over alpha from 1 to N of theta function X minus capital A alpha, where capital A alpha are some line bundles on the elliptic curve, which

**[00:42:26–00:43:34]** §4 基本 qq-character 公式：全纯性和 A 参数 · `ChN §7.9 p.37` · 定理

encompass all the information, well, not all information, but they encompass the information about the, so they depend on Q, so capital A alpha depend on Q. We know that has exactly N zeros because, and I should have stressed that more, so the Y observable was degree N line bundle on X, because there is always one blue box more than red boxes, and I had N factors. So Y is... And you can check that my definition that these are good line bundles. And so this is degree N line bundle. So this is degree N squared, 2N minus N. So it's degree N and so on and so forth. And so again, because there are also one number of blue boxes here is also one higher than the number of red boxes.

**[00:43:34–00:44:58]** §4 基本 qq-character 公式：全纯性和 A 参数 · `ChN §7.9 p.37` · 定理

The degree of the line bundle is always, all terms contribute to the same degree. Yes, yes, sorry, it's not what I'm, yeah. Ah, okay, so you want to, okay, so are you talking about packaging N partitions into one big partition? Yes, yes, okay, so it's like, then there's something like, something like, sorry, my drawing is this, okay. I mean, we could, okay.

**[00:44:59–00:45:48]** §4 基本 qq-character 公式：全纯性和 A 参数 · `ChN §7.9 p.37` · 定理

Are you asking whether there are relations where you add and remove not just boxes but partitions? Yes. No, but you see, we're getting the pole constellation in the sum over N-tuples by a single sum over a single Young diagram here. It's one diagram takes care of all. All right.

**[00:45:50–00:46:20]** §4 基本 qq-character 公式：全纯性和 A 参数 · `ChN §7.9 p.37` · 定理

As Artan was asking, what the hell is this formula? What is this formula for? So if the original partition function was just a, this normalization constant was just a push forward of one in the appropriate, in equivariant genus, it's, okay, not one, it's a push forward of the exterior tangent bundle, exterior algebra of a tangent bundle over the moduli space of torsion-free sheaves.


## §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数

**[00:46:20–00:47:17]** §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数 · `ChN §7.10 p.38` · 注

What is this formula? So to understand what this formula is, it's actually better to reformulate the definition of equivariant genus as a push-forward of one, not as a push-forward of the exterior algebra of the contagion bundle, as a push-forward of one for the abstracted manifold. So if you take the moduli space of torsion-free sheaves, but view it as accidentally sitting as a zero section in its quotient bundle. And in reality, you want to have a kind of a generic section of this quotient bundle, so you just want to have some points. So there is some, if we were in the conference on symplectic geometry, when everything is flexible and complex structures are not integrable, we would have deformed everything and just be recounting points.

**[00:47:17–00:47:47]** §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数 · `ChN §7.10 p.38` · 注

But luckily here we are in a compact rigid situation, and so we're not allowed to count points as points, we should compute the equivariant integrals. But the message here is that there is a zero-dimensional space, zero-dimensional virtual cycle, which is represented by an integral of 1 over the cycle is represented by Kirchhoff-Virginius. So now we're going to generalize. We just generalize this problem.

**[00:47:47–00:48:55]** §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数 · `ChN §7.10 p.38` · 注

and make it look like a problem which now describes something like sheaves which live now on the cross, the promised cross, but it's a cross in the, like in quaternionic sense, so it's a cross of two complex planes which are transfers and so there is one plane where we study rank N sheaves and then somehow We bring a tunnel microscope. We bring just one. I mean, we have transverse plane, transverse inside the ambient four-dimensional space. And somehow, there is a problem of simultaneous counting of rank N sheaves on the horizontal plane and rank one sheaves on the vertical plane. And these sheaves talk to each other.

**[00:48:57–00:50:00]** §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数 · `ChN §7.10 p.38` · 注

So what I'm drawing here is a picture from string theory with strings, open strings connected to stacks of brains. But somehow the, so this factor is precisely the new measure. It's a usual new measure for a single Young diagram except that now the parameters are epsilon 3 and epsilon 4. So this is just the factor responsible for the ordinary integration of a Hilbert scheme of points on C2, and this is C2 with coordinates 3 and 4, which explains why we have current weights 3 and 4. And that measure, that measure here, is the measure for integration over the modulus place of rank N sheaves over the horizontal C2. And then there are some cross factors, somehow having to do with sheaves talking to each other.

**[00:50:00–00:51:18]** §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数 · `ChN §7.10 p.38` · 注

and these cross factors are these ratios of y-functions and if you, you know, go back to the definition of y-function we can make it look much more symmetric and so partially restore the democracy so the vertical guy is Yuan, vertical guy is the Yuan gauge theory and it's a Yuan gauge theory which interacts with Yuan gauge theory And so if you integrate out the degrees of freedom of this yuan gauge theory, you get an observable in yuan gauge theory. And that's this observable chi. So the eigenvalues of transformations are Q-characters. These are Q-Q-characters. These are quantum objects. If one of the Q-parameters goes to 1,

**[00:51:18–00:51:55]** §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数 · `ChN §7.10 p.38` · 注

They become Q-characters, and they become eigenvalues of transfer matrix. Ask Professor Kono. So these are, I'm told by different people, including Professor Kono, that you can describe them using toroidal algebras. So Q-characters is what you get for quantum affine, quantum loop, right? And you need to go to toroidal. Well, they actually, so actually these guys...

**[00:51:56–00:52:26]** §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数 · `ChN §7.10 p.38` · 注

In the K-theoretic case, for K-theoretic case, Pestun and Kimura showed that these guys just generate what you call the qqW-algebra. It's W-algebra, so they are not quite commuting, so you don't want to view them as eigenvalues, but they are as close to commuting operators or eigenvalues as they could. From W-algebra.

**[00:52:26–00:53:05]** §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数 · `ChN §7.10 p.38` · 注

What do you call it? Now they should be called qqW-algebra, because Q1 and Q2 are unequal footing. Historically, people had Q parameter and then T parameter, and they were kind of awkward, the relation was kind of awkward. It should be just Q1 and Q2, and they're completely symmetric. qqW. So these guys, the numerator and denominator, the meaning is the following, that you can try to deform

**[00:53:05–00:53:32]** §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数 · `ChN §7.10 p.38` · 注

A shift in here by removing a box, I mean, removing a box means going to the ideal of lower core dimension or high dimension and moving it all down over here. So they want to shift, they deform by each other. So this guy deforms to here and this guy deforms to here. So when you open up the definition, you will have four types of terms.

**[00:53:32–00:54:19]** §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数 · `ChN §7.10 p.38` · 注

1 plus interacts with plus, minus with minus, plus minus... Right. Yes. So, in fact, the way this formula can be understood is by... Well, the way I understand this formula is using one community of geometry, but it probably is equivalent. So, indeed, I reformulate the whole thing as a story living on C4.

**[00:54:19–00:55:13]** §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数 · `ChN §7.10 p.38` · 注

and so you just you have a huge so the sheaves which are supported on C2 they are when you present them as cohomology of some of essentially causal complex in the transverse direction and so you have one guy from here, one guy from here and then you just compute the homes or X so that's all there is I don't know whether this can be understood in two-dimensional terms because it's a singular surface. But that's basically it. And there is a kind of finite dimensional model for this moduli space of crossed instantons from which this can be derived by usual integration.

**[00:55:19–00:55:46]** §5 交叉瞬子与 C⁴ 解释：从 qq-character 到 qqW 代数 · `ChN §7.10 p.38` · 注

So that's all I want to say for the moment about the order operator. And now I want to introduce disorder operator. Why is it? Because it's just a function of lambdas. Complicated, but it's an explicit function of lambdas. I'm not modifying lambdas. So disorder operator is when you give an instruction to the path integral.


## §6 无序算符与两正交栈：X 作为 framing 等变参数

**[00:55:46–00:56:27]** §6 无序算符与两正交栈：X 作为 framing 等变参数 · `ChN §7.11 p.38` · 定义

so that it's being computed over some kind of single configurations or it's configurations which are modified maybe in some non-local way. Yes, that's the democracy. Okay, that's full, of course, of course, of course. So there is a formula for, so there is rank N here, rank M here. Here we had the parameters A1, AN.

**[00:56:28–00:57:05]** §6 无序算符与两正交栈：X 作为 framing 等变参数 · `ChN §7.11 p.38` · 定义

Here we'll have the parameters B1, BM, and an axis kind of relative, it's a distance between the centers of mass, of A's and B's. And so these, you think of them as evaluation parameters for the fundamental representations of the Yang-Yen, some kind of Yang-Yen. So I could write the formula, but maybe...

**[00:57:06–00:57:56]** §6 无序算符与两正交栈：X 作为 framing 等变参数 · `ChN §7.11 p.38` · 定义

I mean, we don't, we will not learn much more from, it's just the generalization of this form. Yes, yes. Where, where the, what K? Where do you, where do you see it appearing? Sorry. Why, why do you need to see the instanton number K? Well, because I gave you the formula for K. No, the message here is that the instanton number is shared between blue and red. So Democrats and Republicans have the same...

**[00:57:57–00:58:47]** §6 无序算符与两正交栈：X 作为 framing 等变参数 · `ChN §7.11 p.38` · 定义

pot of money to deal with. And we just go from one to another. That's the whole story. From canceling poles to other poles. So, okay, if you like, so the, there is a slightly redundant, there is a redundancy which changes the, so we can normalize, for example, I can normalize A's.

**[00:58:47–00:59:20]** §6 无序算符与两正交栈：X 作为 framing 等变参数 · `ChN §7.11 p.38` · 定义

So the center of mass is equal to zero, B is the center of mass is zero, and then you have one degree of freedom left, which is, so UM cross UN over U1, which is diagonal. This still has a center. The center of that is U1, which is where X belongs.

**[00:59:21–01:00:00]** §6 无序算符与两正交栈：X 作为 framing 等变参数 · `ChN §7.11 p.38` · 定义

So the meaning of the parameter X, the spectral parameter of the transform matrix or the Q operator or also the qq-character is that it is also kind of a framing equivariant parameter, but it's a framing which you will not see unless you have two orthogonal stacks of brains. You see, when we study sheaves on P2, And we say that the framing group is GLN. It's actually, it's not quite true. The framing group is PGLN. It's GLN modular.

**[01:00:00–01:01:27]** §6 无序算符与两正交栈：X 作为 framing 等变参数 · `ChN §7.11 p.38` · 定义

in the center. Now if I do two stacks, so then the kind of framing group will be GLM cross GLN, modular C-star, and now one C-star appears, and that's why X becomes, that's how X comes to life. Okay, so disorder operators are also known as surface defects, and there are many of them, and these are, obtained by a procedure which which also comes in several flavors so maybe I will I will explain but let me explain first of all what what I'm trying what is it that I'm trying to do in maybe geometrically so geometrically we were studying we were studying sheaves on P2


## §7 从 Wilson loop 到余维二曲面缺陷：抛物 sheaf 与旗

**[01:01:28–01:02:01]** §7 从 Wilson loop 到余维二曲面缺陷：抛物 sheaf 与旗 · `ChN §7.7 p.36; §7.11 p.38` · 构造

which were trivialized, which were trivial on line of infinity. And so that was related to doing gauge theory, UN gauge theory on R4, which is C2, which is P2 minus this line. Now in gauge theory, gauge theory means there is some kind of path integral over gauge fields, some Yang-Mills section.

**[01:02:08–01:02:36]** §7 从 Wilson loop 到余维二曲面缺陷：抛物 sheaf 与旗 · `ChN §7.7 p.36; §7.11 p.38` · 构造

Now, in gauge theory, you can study observables also. So this is also meant to be a limit of stat-mechanical problem. And typical observables which people study in gauge theory are the holonomies of Wilson lines, Wilson loops. So you take a contour. So this is the real contour. You take a holonomy.

**[01:02:36–01:03:09]** §7 从 Wilson loop 到余维二曲面缺陷：抛物 sheaf 与旗 · `ChN §7.7 p.36; §7.11 p.38` · 构造

You take its trace and some representation, and then you study the averages. These are quite respectable things to do, and people in the largest QCD study them on supercomputers. Unfortunately, in our world, when everything is formulated in terms of holomorphic bundles or sheaves, we don't have access to those observables. Now, fortunately, if you do knot invariants using Chern–Simons theory,

**[01:03:09–01:04:19]** §7 从 Wilson loop 到余维二曲面缺陷：抛物 sheaf 与旗 · `ChN §7.7 p.36; §7.11 p.38` · 构造

You know that in three-dimensional, so in three dimensions, such observable can also be understood as a disorder operator because in Chern–Simons theory, having a knot or a link, we need to ask Vanya to draw us a picture of a knot. So if I have an observable like that associated with some contour, the gauge field on which we perform the path integral has a singularity, and the singularity is such that the curvature of the gauge field now has a delta function source support on this curve, and the actual magnitude of the curvature singularity is related to the representation which evaluates the Wilson line. So we can generalize that aspect of the Wilson line

**[01:04:19–01:05:09]** §7 从 Wilson loop 到余维二曲面缺陷：抛物 sheaf 与旗 · `ChN §7.7 p.36; §7.11 p.38` · 构造

to four dimensions and define the observables which will be a co-dimension two defects. Now, in the language, so this co-dimension two defects can be defined in many, many ways. One of them, so in the language of algebraic geometry, if you have a complex surface and now C is complex curve, and I was interested in studying sheaves over S, I can now impose the condition that

**[01:05:09–01:06:20]** §7 从 Wilson loop 到余维二曲面缺陷：抛物 sheaf 与旗 · `ChN §7.7 p.36; §7.11 p.38` · 构造

The restriction of my sheaf on the curve comes with the flag of subsheaves. And I could define a new moduli space which parameterizes not just the sheaves on the whole surface, but the flags of subsheaves of the restriction of the sheaf on the curve. And we can also do it in a more logical sense that If your curve, for example, is defined by some equation locally, so suppose the curve is defined by the equation Z2 equals to zero, equation of C, then we can study the flag of subsheaves of my sheaf defined globally, requiring that they fit into the sequence where the last term is the sheaf multiplied by the equation.

**[01:06:20–01:06:47]** §7 从 Wilson loop 到余维二曲面缺陷：抛物 sheaf 与旗 · `ChN §7.7 p.36; §7.11 p.38` · 构造

The sections of that sheaf are the ones which are divisible by Z2, so they have to vanish on this curve. And so that's morally the story which we are going to follow. So this is analogous to the well-studied problem in the world of holomorphic bundles of curves, where you fix a parabolic structure at points.

**[01:06:47–01:07:27]** §7 从 Wilson loop 到余维二曲面缺陷：抛物 sheaf 与旗 · `ChN §7.7 p.36; §7.11 p.38` · 构造

So just think of curves as divisors, so you now fix parabolic structure divisors. So that can be defined in any dimension. E is torsion-free on S. Okay, so now, there's no Hilbert, I did not talk about Hilbert, I didn't say word Hilbert scheme, where did you get it? Okay, it was... No, no, we have the modulus place of ships. Okay, if the ships were of rank 1,

**[01:07:27–01:08:04]** §7 从 Wilson loop 到余维二曲面缺陷：抛物 sheaf 与旗 · `ChN §7.7 p.36; §7.11 p.38` · 构造

And S were P2, there could be Hilbert scheme of points on C2, and then we would be studying, I forgot what it's called. This condition tells you what type of singularity the curvature has. So it's the eigenvalues of this matrix J which multiplies. So now it's a two-dimensional delta function which is supported on this curve C. And the eigenvalues of J tell you that there is a flag.

**[01:08:04–01:08:40]** §7 从 Wilson loop 到余维二曲面缺陷：抛物 sheaf 与旗 · `ChN §7.7 p.36; §7.11 p.38` · 构造

of subspaces. So this is a non-Abelian gauge field. It's a non-Abelian curvature, but close to the... So this is a transverse picture. This is my curve C. So this is some... So locally, I'm kind of embedding a bunch of Abelian vortices into the non-Abelian gauge group.

**[01:08:40–01:09:24]** §7 从 Wilson loop 到余维二曲面缺陷：抛物 sheaf 与旗 · `ChN §7.7 p.36; §7.11 p.38` · 构造

And so how I embed is determined by this matrix J. But now you can order your vertices by the strength, and so that tells you what is the flag of subspaces. So this is the delta function of Z2, Z2 bar. So this is Z2 plane. It doesn't have to be Z2, it's just that, again, traditionally we place the surface defect along Z1. Okay, so it turns out there is a very convenient construction which...


## §8 orbifold 构造、Z_N 染色与投影到普通 sheaf

**[01:09:24–01:10:42]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

realizes this parabolic structure via kind of an orbifold story. And so imagine that we were doing gauge theory not on Z1-Z2 plane, but on Z1-Z2 tilde plane, where Z2 tilde to the N is equal to Z2. This N happens to coincide with the rank of gauge group. It doesn't have to, but for my applications, it will be. So imagine that I'm doing something simple on the covering space, Z1, Z2 tilde, but then I try to project. I project on Z1, Z2 planes. Now, as a complex manifold, the quotient of C, so what I'm doing,

**[01:10:42–01:11:21]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

quotient of C cross C by ZN. There is no land space yet, and there will not be in this part of the talk, because I'm not, I'm quotienting C by ZN, not C cross C by ZN, just C. And I'm using the fact that unlike C cross C, C mod ZN is just C. And that's the proof. But there is something, something happens at the origin, so...

**[01:11:21–01:12:07]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

So, of course, if you just think about what I did, I did some kind of cone. I took the space, I cut out the cone, and then I identified the point. So, there is something happens, something happens at the origin, some kind of defect. So, let me now give you the definition, which is rigorous, and then we can see whether it is illustrated by those pictures. So, the definition is the following.

**[01:12:13–01:13:47]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

We define new measure on the same set, on the set of n-tuples. So I'm taking the same set, but I'm now defining new measure which is more refined. It is refined in the following sense. In addition to the characters with respect to the torus with parameters q1, q2, q3, we will now keep track of the representations, representation content of the secret group Zn. And so this group gamma, we should think of this group gamma as acting in a four-dimensional space C4 by rotating Z2 and Z4 coordinates in opposite directions. So it's actually part of the Calabi-Yau 4 structure.

**[01:13:48–01:15:14]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

So there is Z4 tilde, and so the action is Z1, Z2 tilde, Z3, Z4 tilde goes to omega roots of unity. So this is the gamma action. In addition, and that's the tricky thing, which is, so in addition this group gamma acts in the framing space. So what that means, it means that The n-dimensional vector space C to the n, which is the fiber of my torsion-free sheaves at infinity, the space n becomes, so I'm taking it to be the regular representation of gamma. So that way, this has to do with the fact that I'm taking the maximal flag of subsheaves. If you choose other representations, and if gamma is not of this

**[01:15:14–01:15:50]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

Then it would correspond to more general flux, which I don't want to start here. So, different eigenvalues and, right, precisely, precisely. No, no, because by description I don't see this matrix. My description is not in terms of solving, I'm not solving equations, instanton equations with a singularity. I'm doing something else. I'm just saying that I'm doing an algebraic geometric construction which

**[01:15:50–01:16:33]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

which is meant to correspond to differential geometric construction involving those delta functions. That's the thing. You see, we are doing gauge theory here. So for us, this doesn't seem to, I mean, we don't see those directions. But we will see them when we will write the formulas for qq-characters. So that's something to keep in mind. Okay, so now the rule is the following. So we now assign

**[01:16:36–01:17:10]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

I mean, I want to assign some quantity, some quality, actually, to the parameters A alpha, epsilon 1, epsilon 2, epsilon 3, epsilon 4. And I don't want to call it color because I already said that we have N colors. I don't want to call it N-ality because it's kind of an ugly word. So I just call it...

**[01:17:10–01:17:40]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

brackets of the legend. And so let's call this, so we call it C of alpha. So these guys, these things are valued in, they're valued in the N, which is not the group, but it's a group of representations, of irreducible representations of my group gamma, which happens to coincide with the N, but it's kind of an accident.

**[01:17:42–01:18:16]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

So C, so for the regular representation, the function C should be a one-to-one, kind of one-to-one correspondence between the sets of, between set 1 to N and the sets of irreps of gamma. So let me label irreps of gamma by integers from 0 to N-1.

**[01:18:16–01:18:48]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

r index gamma, it's a representation in which the generator omega acts by multiplication by e to the 2 pi square root of minus 1 omega over n. So this is the definition of r omega. And so C is some way of coloring by assigning to all my colors, which were originally numbers for 1 to n, an additional label.

**[01:18:48–01:19:44]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

And if you like, we can just take C alpha to be alpha minus 1, with one possible column. Now, 0 means trivial representation, so R0 is a trivial representation. So epsilon 2 is assigned 1, and that's meant to represent this fact. Epsilon 3 is 0, and epsilon 4 is minus 1. And now the definition of the measure is simply, so new measure of lambda 1.

**[01:19:45–01:20:59]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

lambda N is the product over the same, I don't know, alpha, beta, boxes, the same set we had before, but now we only keep those terms for which the combined quality of the expression, so if I write it generically as a linear combination N alpha A alpha plus K1 epsilon 1 plus K2 epsilon 2 plus K3 epsilon 3. So we only keep those factors in this product for which the sum N alpha times C alpha plus K2 is equal to 0 modulo N. So I'm doing less work. I had a complicated formula which was a product

**[01:20:59–01:21:36]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

There was a bunch of factors, factors being theta functions, numerator and denominator, and just crossing those terms which don't obey this selection rule. And the same set of Young diagrams. Young diagrams, the same. The measure is new. And one more addition, which makes it more interesting, is that now I have more instanton weights.

**[01:21:36–01:22:06]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

So these instanton weights have to do with the fact that my parabolic sheaves had topology along the curve. And so to keep track of all the first Chern classes of the quotient sheaves, I have new numbers. And so I have new fugacities. So what are these k omegas? So k omega is the number, it's the sum, over alpha from 1 to N.

**[01:22:06–01:23:02]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

It's the number of boxes in the Young diagram lambda alpha such that C alpha plus J minus 1 is equal to omega modulo N. So literally what I'm doing, I'm coloring my Young diagrams in N colors. I'm coloring them vertically. So for example, so this is alpha equals to 1.

**[01:23:03–01:23:37]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

alpha equals to 5, let's say, and alpha equals to N. So the color of the first column of the first diagram, this is color 0. And so the next, so this is 1. And then if I have a column number N plus 1, in the first diagram it will also have color 1, 2N plus 1, and so on.

**[01:23:37–01:24:25]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

On diagram number 5, the color 0 will start at the column number 5. And then, yes. Yes, yes, yes, yes, we'll get there. I did not explain to you how to reconstruct the original sheaf from this collection of Young diagrams. I mean, these Young diagrams enumerate the fixed points on the new moduli space. So you just...

**[01:24:26–01:24:59]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

But as I promised, I mean, this should be disorder operator. It should be an observable. So there should be a way of saying that this whole thing is associated to a configuration we start with. And so now I will apologize to Vanya and explain that this N-tuple of Young diagrams is not the N-tuple of Young diagrams over which we are sitting on the moduli space of torsion of the sheaves.

**[01:25:02–01:25:40]** §8 orbifold 构造、Z_N 染色与投影到普通 sheaf · `ChN §7.11 p.38–39` · 构造

So there's a map, and this is, I mean, combinatorist. So there's a map from the collection, from the set of n-tuples of Young diagrams to the set of n-tuples of Young diagrams. So this is kind of a projection. It's a projection which corresponds to the projection from the moduli space of parabolic sheaves to the moduli space of sheaves. So forgetting about the parabolic structure.


## §9 纤维的 quasi-map 结构与 KZB 方程

**[01:25:40–01:26:16]** §9 纤维的 quasi-map 结构与 KZB 方程 · `ChN §7.11 p.39–40` · 定理

And so what is this map? This map, I don't want to make a silly mistake, I want to make a smart mistake. The map is the following, that the dual, so the part, the jth part of the dual partition to the partition capital lambda alpha is equal to the alpha plus n times j minus 1 part of the partition lambda alpha.

**[01:26:17–01:27:21]** §9 纤维的 quasi-map 结构与 KZB 方程 · `ChN §7.11 p.39–40` · 定理

So this is the map. So the claim is that this crazy measure, which is obtained by crossing out lots of terms, when you sum over, so you sum over, call this map pi, pi inverse of lambda 1 lambda n of mu nu is equal to the old measure evaluated on this capital lambdas.

**[01:27:21–01:28:51]** §9 纤维的 quasi-map 结构与 KZB 方程 · `ChN §7.11 p.39–40` · 定理

times an observable. An observable can be understood as the sum or integral over the space of parabolic sheaves, parabolic structures on the given shift. On the given shift associated with these things, it's essentially, again, the integral of 1, but now it's weighted with these weights where case are related to the first Chern classes of the quotient sheaves. So the Q, the old Q is the product. So here we, very good, so there is of course capital Q to the size of this big partitions and then there is a, so it is better to reorganize the sum in terms of the

**[01:28:52–01:30:00]** §9 纤维的 quasi-map 结构与 KZB 方程 · `ChN §7.11 p.39–40` · 定理

Variables Q-Omega defined in this way, where Z-1, where Z-Omega plus N is equal to Q-Z-Omega. And that's the beginning of the elliptic curve. So you see that you have a collection of particles, which you have an infinite collection of particles, but If you translate the label of a particle by N, you just get another copy of the particle on the symplectic curve, if you mod out by multiplication by capital Q. And so this thing becomes actually precisely the omega times the first Chern class of the associated quotient. But this is, anyway, this is explicit, despite the appearances, it's an explicit formula, explicit combinatorial formula.

**[01:30:00–01:31:10]** §9 纤维的 quasi-map 结构与 KZB 方程 · `ChN §7.11 p.39–40` · 定理

and and now we can so we just need to understand maybe how how big how big how large are the fibers of this map so this map it's actually infinity to one the pre-image of each collection of partitions is an infinite set but this set has an interesting structure which Again, should remind you the, well, it has to do with maps, with quasi-maps to flag variety. So let me just explain maybe a few simple things. So if I look at the formula for lambda 1, so if alpha equals to 1, well, when J equals to 1, then by this formula this is equal to lambda 1.

**[01:31:10–01:32:32]** §9 纤维的 quasi-map 结构与 KZB 方程 · `ChN §7.11 p.39–40` · 定理

1 transposed. Okay, so if I know capital lambda, I know the first column of my little lambda partition. Now if I look at lambda 1, 2, this is, so by this formula, 2, 2, sorry. So it gives me the second row, second column. And so lambda 1, 2 transposed, could be any integer number greater than or equal than this one. So that gives me one integer, freedom. If I go to lambda 1, 3, so that will give me lambda 3. And so I have now two integers which are ordered. And so if I go all the way to lambda N,

**[01:32:33–01:33:12]** §9 纤维的 quasi-map 结构与 KZB 方程 · `ChN §7.11 p.39–40` · 定理

I'm transposed, so that's lambda N, and so I have now N-1 integers. So there is some triangular structure, which is the beginning of Gelfand-Zeitlin table of numbers, which are actually degrees of quasi-maps of P1, P1 being the line with coordinate Z1.

**[01:33:12–01:34:22]** §9 纤维的 quasi-map 结构与 KZB 方程 · `ChN §7.11 p.39–40` · 定理

which are mapped, so quasi-maps to the cotangent to the complete flag variety. So in order to understand why you have this triangle of numbers, you might want to use, one way to see that is to use the quiver variety representation of the cotangent to flag variety. So it's a quotient of a vector space with respect to the product of Unitary groups of raising rungs, growing rungs. So that takes care of most of the fiber, but not all. There are also finite pieces having to do with the possibility of inserting columns between N successive steps. I'm out of time. Okay. All right. So I think at the exercise session we might...

**[01:34:22–01:35:07]** §9 纤维的 quasi-map 结构与 KZB 方程 · `ChN §7.11 p.39–40` · 定理

We'll discuss the relation, so the relation to parabolic sheaves. And the main claim, but the main claim is that the partition function of that object, so the expectation value of this surface defect, this disorder operator, is a solution to Knizhnik–Zamolodchikov–Bernard equation, which is the non-stationary version of quantum elliptical geomotor.


## §10 收尾问答：基本 qq-character 的乘积、OPE 与融合

**[01:35:07–01:36:15]** §10 收尾问答：基本 qq-character 的乘积、OPE 与融合 · `ChN §8.1 p.40` · 正文

equation. And so in here, all the eigenfunctions of elliptical algebra model are contained. Okay. Any quick questions? Yes. Fundamental qq-character, yes. Yes, so when I said that I could have M of them, so there is a... There is a formula for the product of M fundamental, for the representation, which is a product of M fundamental representations. And unlike Q characters, which would be just a product of those expressions, these guys have non-trivial OPE. So the prefactors will now involve the same measure for the moduli space of

**[01:36:15–01:37:01]** §10 收尾问答：基本 qq-character 的乘积、OPE 与融合 · `ChN §8.1 p.40` · 正文

rank-M torsion-free sheaves on C2. And so what Pestun and Kimura did, they interpreted those prefactors through OPE of vertex operators. So you can compute them not by doing geometry, but by doing algebra, which is the fusion procedure. Yes. So the Y operator, I'm sorry, Y operator is a vertex operator. It's like exponential of a free field. That's in that language. And then, yes. So you see,

**[01:37:01–01:37:31]** §10 收尾问答：基本 qq-character 的乘积、OPE 与融合 · `ChN §8.1 p.40` · 正文

I explained what happens when I, so the curve in question is the Z1 curve. It is defined by the equation Z2 equals to 0. So I said that when I approach Z2 equals to 0 at one point on this curve, I see the delta function, the curvature has a delta function singularity with some J. But this J varies along the curve. So what does, this J belongs to the orbit.

**[01:37:31–01:38:02]** §10 收尾问答：基本 qq-character 的乘积、OPE 与融合 · `ChN §8.1 p.40` · 正文

to the coadjoint orbit. And so there is a, the part of the data is a holomorphic map of Z1 curve into this coadjoint orbit, which is a flag variety, which is actually a quotient to the flag variety. And so that's what we're counting. But we're not starting from that problem, which is hard. Why is the curve, so P1 is just a Z1 compactified by point of view. Oh, absolutely, absolutely.

**[01:38:04–01:38:24]** §10 收尾问答：基本 qq-character 的乘积、OPE 与融合 · `ChN §8.1 p.40` · 正文

Absolutely, just that, of course, we are bound here by the sacred equivalence, because we only deal with things which are invariant on the torus section. Okay, I think remaining questions can be delegated towards exercises and discussions. Lunch.
