# Nick Sheridan, IAS 2013, Lectures on Homological Mirror Symmetry · 第 4 讲（4/11）— 英文转写

全讲时长 01:26:22（5182 s）；本文件覆盖 00:00:17–01:26:20。
英文为 faster-whisper large-v3 转写 + `BLK-003_p04_fixes.tsv` 纠错后的结果，
口语未做书面化改写。本课程为黑板讲座，无讲义页，故源码 `page`/`anchor` 留空，
`section` 指向 `notes_map.md` 的课程大纲；逐块元数据见 `alignment.jsonl`。


## §1 运算子回顾与小量子上同调

**[00:00:17–00:01:58]** §1 运算子回顾与小量子上同调 · 正文

So I'm going to continue talking about closed strings and operads. So last time we saw operads, for example, and so we had these qualifiers, non-unital, non-symmetric. For example, the associative operad, and the one we were particularly interested in, which was the homology of our Deligne-Mumford compactifications of moduli spaces of genus zero Riemann surfaces. So in fact this latter is symmetric, or it makes sense to regard it as a symmetric operad.

**[00:02:03–00:04:35]** §1 运算子回顾与小量子上同调 · 正文

which means there's an action of the symmetric group on this space which is permuting the n marked points which are not regarded as the output and algebras over this operad respect this symmetry so you saw this genus zero gromov with an invariance equip what they respect yes is it it should be a definition that an algebra over a if we're working with symmetric operads okay okay are required to okay so we're introducing this qualifier symmetric which changes what we mean by an operad and by an algebra over the operad um the genus zero

**[00:04:37–00:06:33]** §1 运算子回顾与小量子上同调 · 正文

Gromov-Witten invariants equip the cohomology of our manifold coefficients in this Novikov ring that we defined previously with the structure of an algebra over this operad. So we recall that this meant we have maps from these spaces into Hom from cohomology n times to itself. And this, we recall that the way you get this map is by taking a homology class in here, counting J-holomorphic curves with constraints prescribed by classes in cohomology, and with the domain constrained by the homology class that one takes here.

**[00:06:34–00:08:07]** §1 运算子回顾与小量子上同调 · 正文

the fact that this does give rise to the structure of an algebra over this operad was merely an expression of the fact that counting nodal curves like this is with some constraints on the homology class in the two components is the same thing as counting guys like this together with guys like this together with a point constraint that these The marked points here coincide at that node. So that's all this was really saying. We then saw, oh, and, sorry, there was this symmetry requirement which basically says if you permute the marked points in here, then these maps are equivariant with respect to that action and permuting the inputs.

**[00:08:08–00:09:04]** §1 运算子回顾与小量子上同调 · 正文

over this side. So there's morphism of operads. The associative operad is the same thing, the degree zero part of homology of these spaces. It's the point classes, which of course sits inside this whole space of this whole operad, including higher degree homology groups. So in the same way that...

**[00:09:04–00:10:01]** §1 运算子回顾与小量子上同调 · 正文

homomorphism of algebras from R to S means you can regard any S module as an R module via that map homomorphism of operads means an algebra over this operad can be regarded as an algebra over this operad via this map so this equips cohomology of a manifold with the structure of an associative algebra and this was called the small quantum cohomology okay


## §2 大数量子杯积与收敛性

**[00:10:05–00:12:48]** §2 大数量子杯积与收敛性 · 正文

which we denoted like that but somehow this is not seeing all the higher or all of the structure of an algebra over this operad so we want to see more of the algebraic structure that we get out of this so we denote just using round bracket sub k the map I'm going to stop writing lambda naught coefficients we're going to denote This bracket symbol, the map, corresponding to the fundamental class. So that's the top degree class, the fundamental class of this guy. So now for any V in the cohomology of M, define, and in classes alpha and beta, we're going to define a new product. This is going to be called the big quantum cup product, and it's parametrized by this V.

**[00:12:48–00:15:11]** §2 大数量子杯积与收敛性 · 正文

and it's this sum, all k greater than or equal to zero, of this bracket operation where we start with alpha and beta and then put as many v's in as we need and we divide by k factorial. Now, of course, we need a reason why this sum should converge. In general, it won't, so, well, reformulate things slightly, but leaving that for the next board, Let me say a theorem modulo convergence that this star V is an associative product as well. And the proof goes in exactly the same way that the proof that this small quantum cohomology algebra product was associative. Associativity. Sorry, what's the difference?

**[00:15:11–00:16:16]** §2 大数量子杯积与收敛性 · 正文

What do you mean? I'm saying that this is not yet defined. In a sec I'll give the proper definition and that will make this a theorem. I mean there are various assumptions you can make on your manifold, for example making it monotone, which means this actually converges honestly and then you don't need to worry about it. But we want to do a general proof and I don't want to get into those technicalities. So we saw that associativity,


## §3 结合律的几何图像与忘记映射

**[00:16:16–00:17:00]** §3 结合律的几何图像与忘记映射 · 正文

The small quantum cup product was really saying that these two points in degree zero chains on m bar zero four are homologous. So this was sort of like alpha, this was alpha and beta, the first two inputs, and then this was gamma and the last output, and then this one over here was alpha cup.

**[00:17:00–00:18:27]** §3 结合律的几何图像与忘记映射 · 正文

Sorry, alpha quantum cup product, beta cup gamma, the second and third inputs came in here. So this is what we saw was the geometric way of understanding associativity of the small quantum cup product. So we want to pull this relation back to via the forgetful map, which just forgets all of the, sorry, m bar zero four, via the forgetful map, which forgets all of the marked points but four.

**[00:18:27–00:19:28]** §3 结合律的几何图像与忘记映射 · 正文

then we have, okay, morally the fibers over these two points are then also homologous and we get a relation in this homology space. So you need to Poincaré-dualize and then pull back and then Poincaré-dualize again. Does that make sense? You take whatever cycle you have, whatever chain.

**[00:19:28–00:20:14]** §3 结合律的几何图像与忘记映射 · 正文

chain you have, Poincaré dualize it, pull it back to cohomology of this space via the forgetful map, then you get some relation between two cohomology classes to then Poincaré dualize. Yes, but I mean you can still get a relation in this way. I mean up to homotopy is okay because we're, what we finally want to get is a relation in homology of this moduli space. I mean,

**[00:20:19–00:21:19]** §3 结合律的几何图像与忘记映射 · 正文

okay yeah oh all right yeah sorry sorry okay yeah I had no need to to say anything about chains I should have just said homology the whole way through sorry about that or draw exactly the same pictures now just put arbitrarily many marked points labeled by v in here and look at the same moduli space of curves but where now you're inserting a whole bunch of these in here


## §4 形式邻域与完备化

**[00:21:27–00:23:00]** §4 形式邻域与完备化 · 正文

and it's the same as this argument here except you're just putting these in wherever you wherever you can so to deal with to deal with non-convergence we have to work in a formal neighborhood of the origin okay so rather than saying you can actually choose some v and get an honest product like this you say instead star v equips this space

**[00:23:08–00:24:04]** §4 形式邻域与完备化 · 正文

cohomology of M, coefficients of lambda naught, formal power series in cohomology of M, equips this, yes, yes. So we could also write lambda naught here, and this would be tensor over lambda naught. So this product equips cohomology of M with coefficients in this formal power series ring over lambda naught.

**[00:24:04–00:26:58]** §4 形式邻域与完备化 · 正文

with the structure of an associative, yep, still lambda naught, yes, I mean we're just, everything is working over lambda naught. So now we find a formulation in which since we're working with formal power series, this sum here actually makes sense and that theorem modulo convergence becomes an actual theorem that this space becomes and associative algebra over this coefficient ring. Yes, exactly, a completed group ring where, I mean, if... This would be the same thing as adjoining one formal variable, which is this one here. Yes, yes, with lambda zero. Well, I mean...

**[00:27:00–00:28:01]** §4 形式邻域与完备化 · 正文

I mean, if we were... If we're just working over... No, I mean, cohomology with coefficients in lambda zero is... I mean, this is not so horrible. I mean, this is... I hope I'm not... Since this is a finite dimensional vector space, and then we're just tensoring over C with this ring to get... Right, yes.

**[00:28:01–00:29:57]** §4 形式邻域与完备化 · 正文

So it's a free module over this thing. Yes, I am saying that. Okay, sorry. That's true, but I would rather keep it like that. Okay, I mean... Is that the confusion? I mean, what Ralph is saying is that somehow the formal variable in lambda naught in some sense corresponded to the symplectic form, which also appears in here, so we're seeing it twice. And this is true, but that's how I want it to be. So, double brackets, a free lambda naught module. Okay.

**[00:30:05–00:31:56]** §4 形式邻域与完备化 · 正文

I mean, okay, well, the definition I would like is if you choose alpha, beta as a lambda-naught basis for, say, this. No, this is not a good definition, sorry. All it's saying is we're adjoining as many variables as there are lambda-naught generators of this guy. All, all, you know.

**[00:31:58–00:37:07]** §4 形式邻域与完备化 · 正文

everything is being done over lambda naught that sounds right but I mean yes that would have been a better way of saying the formal neighborhood of the origin in cohomology of M where this is really of course not a scheme over a field but over this ring lambda naught and we're taking the ideal in here, corresponding to, yeah, I mean, corresponding to the origin, completing about that. Has this made things better, or? Yes, it's corrupted out. It was, yeah, yeah, I'm writing it again. Ah, did I write that? There's some statement about these elements. What statement is it? In other words, how do I see this as being lambda zero double bracket? That's what I'm supposed to say. So, you should,


## §5 对偶表述与收敛性处理

**[00:37:08–00:39:20]** §5 对偶表述与收敛性处理 · 正文

regard this as, given alpha and beta, I think what I've done here may be dual, sorry, but given alpha and beta, okay, so we're changing from this star V to some new product that's going to be associative, okay, and this, where, okay, so we,

**[00:39:48–00:40:31]** §5 对偶表述与收敛性处理 · 正文

So this should be the product S, all S greater than or equal to zero, this lambda naught, free lambda naught module, cohomology then with coefficients in this guy, S, symmetric power, on from that into lambda naught. So where I wrote up here, really, these should have been dual. I'm sorry about that.

**[00:40:33–00:43:18]** §5 对偶表述与收敛性处理 · 正文

This should have been alpha, alpha dual, beta dual. This is the dual basis of the dual module to n. Hom from n, hom over lambda naught from n into lambda naught. So this is, by definition, what this guy is here. And we're defining this by its action on a v. Okay, so how should I write this? Sorry. I'm sorry.

**[00:43:19–00:44:50]** §5 对偶表述与收敛性处理 · 正文

How do we want to identify these? So this guy here is some infinite sum fixing alpha and beta. This is isomorphic to that because this is a finite lambda naught module. So that commutes with this infinite direct product. So it doesn't interfere with the completion we're taking.

**[00:45:00–00:46:06]** §5 对偶表述与收敛性处理 · 正文

This is defined by its value on, for example, V1 tensor through tensor VS is equal to this S plus 2 Gromov-Witten invariant, which is symmetric in the inputs by the property I talked about at the start, that these Gromov-Witten invariants are symmetric in the inputs in that way. So what I'm really using is...

**[00:46:15–00:48:46]** §5 对偶表述与收敛性处理 · 正文

So we should forget alpha star theta over V? A new product parameterized by V by this formula, but we have this problem that it might not converge. Some manifolds it does, but I don't want to restrict to only those manifolds. So rather than being parameterized by V in all of cohomology of M, we instead look at a product parameterized by V in a formal neighborhood of the origin.


## §6 运算子生成定理

**[00:48:46–00:51:18]** §6 运算子生成定理 · 定理

in cohomology of M. And the proper way to formulate that is as an algebra over this ring. So if we had polynomial brackets here, then an algebra over this ring would just be the same as an algebra structure parameterized by points in here. Because we don't have convergence, we have to take this completion which corresponds to only allowing ourselves to work with v in a formal neighborhood of the origin. Other questions? So theorem, these operations generate the operad homology of m bar zero k plus one and associativity of this product star v is the only relation between them. In other words, yes.


## §7 系数环的模空间解释

**[00:51:19–00:52:27]** §7 系数环的模空间解释 · 引子

which I really only introduced for the purpose of explaining that. Okay? So, this is due to Kiel and Kinsevich-Manin. Okay? So... Exactly. star V contains all the information of all these operations parameterized by all the homology classes on these spaces here.

**[00:52:34–00:54:22]** §7 系数环的模空间解释 · 引子

Were you asking about this theorem or about that formulation there? Yes. Yes. Yes, that's correct. Okay. Maybe I should put an aside. You should think about this coefficient ring for our algebra where the product is star v. You should think about elements of this as parameters.

**[00:54:24–00:56:05]** §7 系数环的模空间解释 · 引子

on this extended symplectic moduli space that I spoke about in the first lecture. So recall tangent space to this moduli space was supposed to be cohomology of M containing H2 of M, which was the tangent space to the classical moduli space. which was by Moser's theorem, the tangent space to the moduli space of symplectic forms is identified with second cohomology of our manifold. But it's not quite that nice. We need to work over this lambda naught everywhere. If here we could put C, then this would really be, and if here we could put, if we didn't have to worry about convergence, we could just put C here, polynomials in here.


## §8 CP² 的大数量子上同调与乘法表

**[00:56:05–00:56:37]** §8 CP² 的大数量子上同调与乘法表 · 正文

and spec of this thing would just be cohomology of M and that would be what's parameterizing our product star V. So this would be, this moral story would really make sense. But we do need to worry about convergence and therefore we need to work over this Novikov ring and with this formal completion, this formal power series. So...

**[00:56:37–00:57:22]** §8 CP² 的大数量子上同调与乘法表 · 正文

this moral story gets a bit obscured by that but that's the idea okay so now I want to do show you something which maybe doesn't have applications later on for what we're going to talk about but it's at least an explicit computation which is very nice using this idea and that is the Kontsevich recursion formula

**[00:57:36–00:58:37]** §8 CP² 的大数量子上同调与乘法表 · 正文

for genus zero Gromov-Witten invariants in CP2. So, cohomology of M just has three generators, the identity, hyperplane class, and the Poincaré dual to the point class, and in particular this coefficient ring for our quantum product star V. I should have said the...

**[00:58:37–01:00:00]** §8 CP² 的大数量子上同调与乘法表 · 正文

So this is called the big quantum cohomology. Contrast to the small quantum cohomology that we talked about previously. So here's our coefficient ring for our big quantum cohomology. So this one is dual to P, dual to U, dual to 1. And we suppose that the multiplication in our algebra.

**[01:00:00–01:01:43]** §8 CP² 的大数量子上同调与乘法表 · 正文

So there's our coefficient ring. There are our generators of the cohomology of M. Suppose our multiplication table, partial multiplication table, looks like this. I'm going to mess this up if I don't follow my notes, but I should. So I'm going to explain why this coefficient is 1 in a second. So I'm just going to use these three.

**[01:01:43–01:02:46]** §8 CP² 的大数量子上同调与乘法表 · 正文

big quantum multiplications. And so I should explain right away why this point class doesn't appear in these two multiplications and only appears with a one in this quantum multiplication. Sure, I can write. Oh, yes, it is, so this is always true. One can prove that by looking at, by an explicit geometric argument using holomorphic curves.

**[01:03:16–01:03:58]** §8 CP² 的大数量子上同调与乘法表 · 正文

So for P to be an output of a quantum multiplication, we would have to have alpha and beta, then a bunch of these, and then this remaining point would have to sweep out the point class. However, this point can move around all over this sphere, and in particular, whenever the sphere is non-constant, it is always going to sweep out something of dimension at least two.


## §9 结合律关系与 CP² 计数不变量

**[01:04:13–01:05:30]** §9 结合律关系与 CP² 计数不变量 · 正文

This can only happen if the sphere is constant. But now we know what constant spheres give rise to. They just give rise to the classical product, or intersection product, in which, of course, U cup U is P, U cup P is zero, P cup P is zero. Okay, so that explains this first column in the multiplication table.

**[01:05:49–01:08:23]** §9 结合律关系与 CP² 计数不变量 · 正文

associativity says if we cup u cup u then with p it's the same as u quantum cup product u quantum cup product p which means p plus a u plus b quantum cup product p it's the same as c u plus d which gives us e u plus f for p cup p a times u cup e and then b it's a multiple of the identity that just gives us B times P and on this side we get that so extracting the identity coefficients we get this relation F equals BC minus AD okay so what does this tell us about Gromov-Witten invariants so we're going to extract the well sorry first let me say

**[01:08:36–01:10:27]** §9 结合律关系与 CP² 计数不变量 · 正文

Which Gromov-Witten invariants are we actually interested in on CP2? So the dimension of the moduli space is degree D genus 0 curves. One can compute it to be 6D minus 2. So if we're going to get a moduli space of curves which we can actually count, we need to put some point constraints, and we need 3D minus one point constraints to get a dimension zero moduli space which we can actually count. So we let ND be the number of genus zero curves with 3D minus one.


## §10 系数提取与多项式展开

**[01:10:27–01:12:29]** §10 系数提取与多项式展开 · 正文

marked points, constrained to lie on the point class, P, in degree D. Just to remind you of the notation, that's what these three things mean. So we're going to extract the T to the D, P to the 3D minus 1, minus 1, of this F equals BC minus AD. so recall this is this T is a Novikov parameter that keeps track of the symplectic area of our curves and this P corresponds to the point class P in our sort of extended coefficient ring here so F was the coefficient of the identity in quantum cup product of P with P so

**[01:12:30–01:13:26]** §10 系数提取与多项式展开 · 正文

On the left-hand side, we get P, P. These are the inputs. These are little p's. This is a big P. This one here. I'll try and make them more different. I'll revert to Australian. That's how we write them. Maybe that'll help for this. So this is coefficient, and it should be zero.

**[01:13:26–01:15:16]** §10 系数提取与多项式展开 · 正文

3D-1D. And the bars I'm putting to help you keep track of which ones in... Alright, we've lost the formula, so I'm putting the bars to remind you which ones are inputs and which are coming from the sort of Vs as parameters in this big quantum cup product. and now there's a difference between the angle brackets and these round bracket ones which is that this one was a Gromov-Witten invariant which lands in the coefficient field so maybe I should write that as a reminder so these angle brackets were the ones we originally defined as our Gromov-Witten invariants

**[01:15:16–01:15:56]** §10 系数提取与多项式展开 · 正文

The output is just a weighted count of curves. These were the ones where we dualized one of the guys in here and made it an output. And these gave us our operations which had this nice operadic structure to them. So this corresponds to the coefficient of t to the d, p to the that, 3d minus 1 plus 1.

**[01:15:57–01:16:43]** §10 系数提取与多项式展开 · 正文

times the identity in the big quantum cup product of P with P. We wanted the part that gave us the identity, so because we need to Poincare dualize to turn one of these guys in, this final guy into an output, we make it the point class, because that's dual to the identity, which we want to be our output here. So that's the coefficient of T to the D, P to the 3, D minus 1 plus 1.

**[01:16:43–01:17:41]** §10 系数提取与多项式展开 · 正文

times the identity in this guy. That's this F. And that's equal to these two guys here, which are... So we're going to have to expand these two guys in powers of T and P and then do the formula for multiplying polynomials together. So we need to add up over D1 plus D2 equal to D. And what it's going to give us is zero...

**[01:17:41–01:19:48]** §10 系数提取与多项式展开 · 正文

3d1 plus 1d1, and then this is going to be, I'll have to leave the thing with d2, over 3d2 minus 2 factorial. So that's bc, those coefficients there, and then minus, now we want a, which is the coefficient of u in u cup u. So we put u cup u as the input, and we want the p to the whatever power, so we put all these little p's in here, and then the output, Poincare dual to u is itself, so we put another u here, d1, and this guy corresponding to d over 3d2 minus 3 factorial. So that's what it means to extract this coefficient.


## §11 除子公理与递归关系

**[01:19:48–01:21:53]** §11 除子公理与递归关系 · 正文

from this equation okay so this is an equation in this coefficient ring of our big quantum cup product and equation equality of two elements and we're extracting this coefficient from that equation and now now we observe that if we put well maybe i can just draw a picture if we count some number of spheres with some number of marked points constrained to lie on a point class, and one of them constrained to lie on a divisor, it's the same as the degree times if you forgot this point U. So why is that? Because if you've got some holomorphic curve, it's always going to intersect your divisor in D points, where D is its degree.

**[01:21:53–01:22:24]** §11 除子公理与递归关系 · 正文

So it's the same as counting these guys together with a choice of whatever marked point lies on the divisor. And there are D choices where D is the degree. So the reason that's useful is because it means that these guys in here can be turned into things of this form with only P's as inputs. We just have to multiply by the degree every time we take a U outside.

**[01:22:25–01:23:39]** §11 除子公理与递归关系 · 正文

This is called the divisor axiom, Gromov-Witten theory. So extracting what it means, the number of degree D curves through 3D minus 1 points is equal to the sum of these guys. So where did this come from? This was because over here, these two guys have two U's in them that we need to bring out the front. And each time we bring a U out the front here, we pick up the degree D1.


## §12 Kontsevich 递推与总结

**[01:23:39–01:24:21]** §12 Kontsevich 递推与总结 · 正文

Here we've got two u's to bring out the front, so we get these two copies of d2. And then we have the second term there, which is minus 3d minus 4, 3d1 minus 1, d1 cubed, d2, nd1, nd2. So this is really nice because now we've got a recursion for nd in terms of lower degree curve counts.

**[01:24:25–01:25:42]** §12 Kontsevich 递推与总结 · 正文

n1 equals one because that's the number of degree one curves through three times one minus one is two points that's exactly one line through any two points in the plane so this allows us to compute n2 equals one so that's number of degree two curves through five points in the plane there's one conic through any five generic points n3 equals 12, N4 equals 620, and so on. So this was due to Kontsevich, the Kontsevich recursion formula, and these numbers also, as I understand it, weren't known to arbitrarily high degree before he came up with this recursion. So the moral is that in these kinds of...

**[01:25:43–01:26:13]** §12 Kontsevich 递推与总结 · 正文

algebraic structures that come up in Gromov-Witten theory and in other places in mirror symmetry. Very often you have this big complicated algebraic structure but a lot of it can be reconstructed from a small part. So this is kind of the extreme case where just knowing one curve count in one degree gave you them in all degrees and it's also a theme of the rest of mirror symmetry.

**[01:26:13–01:26:20]** §12 Kontsevich 递推与总结 · 正文

we'll talk about later on. Okay, that's the end of my time so I'll stop there. Sure.
