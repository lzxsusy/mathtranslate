# ch06 术语提案（第 6 章「QCoh 与 IndCoh 的相互作用」）

TERMINOLOGY.md 冻结表未收、本章实际用到的词。表内已有的一律照用（(∞,2)-范畴、1-全忠实/2-全忠实、dualizable→可对偶、dualization→对偶化、co-unit→余单位、bimodule→双模、prestack→预栈、Kan extension→Kan 延拓、Serre 对偶、Beck–Chevalley 条件、对应范畴、对称幺半、幺半 (∞,1)-范畴、紧对象、收敛（预栈）、!-拉回、*-拉回等）；以下只列新词。

naive duality | 朴素对偶 | 导言 0.1.3；§4.2、§4.3 | 与 Serre 对偶对举：指 QCoh(X) 上由 $\underline{\Hom}_{\cO_X}(-,\cO_X)$ 给出的「通常的」向量空间式对偶，原文强调 naive（不取 $\omega_X$ 扭）。「朴素」与表内「通常的」（usual）区分：凡原文写 naive 处译「朴素」，写 usual 处译「通常的」
Serre auto-duality / Serre duality functor | Serre 自对偶 / Serre 对偶函子 | 导言 0.1.3；§4.2（$\bD^{\mathrm{Serre}}_X$） | 指 IndCoh(X) 经由 $\omega_X$ 与自身对偶范畴的等同；与表内「Serre 对偶」同族，这里补的是「自对偶」「对偶函子」两个搭配
rev-mult（reversal of multiplication） | 乘法反序 | §4.1.2（$\bO^{\mathrm{rev}\text{-}\mathrm{mult}}$） | 原文上标 $\mathrm{rev\text{-}mult}$ 指把幺半范畴 $\bO$ 的乘法次序反转所得的幺半范畴；作为上标保留英文 `rev-mult`，正文首次出现给中文「乘法反序」
monoidal unit | 幺半单位 | §2.4.2、§3.3.5、§4.1.2 | 指幺半范畴的单位对象（如 $\IndCoh(X)$ 中的 $\omega_X$、$\QCoh(X)$ 中的 $\cO_X$）；表内只有「单位对象」以外的用法，此词补「幺半单位」以便与伴随的单位（unit of adjunction→单位）区分
evaluation map | 赋值映射 | §4.1.2（单位 $(\Vect,\Vect)\to(\bO,\bC)\otimes(\bO^{\mathrm{rev}\text{-}\mathrm{mult}},\bC^{\vee})$ 里的配对） | 指对偶数据中的配对 $\bC\otimes\bC^{\vee}\to\Vect$；「赋值」与「求值」均可，取「赋值」以免与「求值函子」混淆
free module on one generator | 一个生成元上的自由模 | §4.4.4 证明 | 原文说 $(\QCoh^{*},\QCoh^{*})_{\Sch_{\mathrm{aft}}}$ 对应于「free module on one generator」，即函子范畴中的自由对象；直译「一个生成元上的自由模」保留「one generator」的单数信息
adjtble（adjoinable） | 保留英文上标 `adjtble` | §2.2.1（$(\DGMM)^{\mathrm{adjtble}}$） | 原文用缩写上标表示「1-态射的第二个分量承认左/右伴随」的子范畴；中文正文以「承认右（相应地，左）伴随」解释，上标保留英文以免与表内「伴随」「可伴随 1-态射」混淆
