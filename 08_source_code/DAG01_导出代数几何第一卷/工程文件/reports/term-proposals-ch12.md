# ch12 术语提案（第 12 章：(∞,2)-范畴中的伴随）

TERMINOLOGY.md 冻结表未收、本章实际用到的词。表内已有的一律照用（(∞,2)-范畴、普通 (∞,2)-范畴、松弛/左松弛/右松弛函子、伴随函子、左/右伴随、有左伴随、部分定义的、取伴随 1-态射、取左/右伴随、左/右可伴随、单子、直化/反直化、笛卡尔/余笛卡尔纤维化、1-/2-笛卡尔、双笛卡尔、局部 2-笛卡尔、1-全/2-全、1-全忠实、三选二、Gray〔§7 保留英文〕、Yoneda 函子、Kan 延拓、本质像、群胚）。

swapping procedure | 换位手续 | §2.1、§2.3、§2.4（"the swapping procedure"） | DAG 本章特有说法：把「I 上笛卡尔 + J 上余笛卡尔」的数据换成「J 上笛卡尔 + I 上余笛卡尔」的同一份数据（命题 2.1.3、推论 2.1.4）。直译「换位手续」以保留「互换两个方向」的直观；nLab 无对应条目
adjunction with parameters | 带参数的伴随 | §3 标题及 §3.1（"adjunction with parameters"） | 指参数族 X 上一致给出的伴随结构，即 §1.1.8 的 right-lax/left-lax 函子意义下的伴随；与单个伴随（adjunction）区分，译「带参数的伴随」
adjointable | 可伴随的 | 0.1.2、1.1.7（"left adjointable"、"right-adjointable"） | 「admits a left/right adjoint」的简称；已有「有左伴随」用于单态射，此处修饰函子族，统一作「可伴随的」，左/右作前缀
left-adjointable / right-adjointable | 左可伴随的 / 右可伴随的 | 1.1.7、1.1.8、1.4.1 | 同上；按 TERMINOLOGY「left adjointable—左可伴随」照用
universal adjointable functor | 万有可伴随函子 | 定理 1.2.4、3.1 引言、§4 | 定理 1.2.4 的结论：F 使「沿任意 C→S 取伴随」的手续给出 (∞,2)-范畴的等价；universal 取「万有」以别于逐对象可伴随。nLab 无此条目（已登记缺口 G-017）
bi-Cartesian fibration | 双笛卡尔纤维化 | §2.1（biCart_{/I} := Cart_{/I} ∩ coCart_{/I}）、§2.2.3、§2.3 | 既是笛卡尔又是余笛卡尔的纤维化；TERMINOLOGY 已有「bi-Cartesian—双笛卡尔」，此处补名词用法
1-biCartesian fibration | 1-双笛卡尔纤维化 | §4.1.1（1-biCart_{/S}） | 1-Cart_{/S} 中在等价 2-Cat_{/S} ≃ (2-Cat_{/S^{1-op}})^{2-op} 下对应 1-Cart_{/S^{1-op}} 的全子范畴；1- 前缀沿用「1-笛卡尔」
essentially surjective | 本质满的 | 2.5.2（"essentially surjective"） | 与全忠实并列的判据；沿用「本质像」的词根，作「本质满的」
pull-back square | 拉回方块 | 引理 2.5.3（"is a pull-back square"） | 与「笛卡尔方块」同义（同书 §1.4 用 Cartesian）；因原文此处用 pull-back，照译「拉回方块」并在正文注明与笛卡尔方块同义
bi-simplicial space | 双单纯空间 | 2.2.1、2.2.5、3.1.3（"bi-simplicial space"） | Δ^op×Δ^op 上的单纯对象；ch07a 已提案「双单纯」，此处补名词用法（对应「双单纯 (∞,2)-范畴」）
right-lax natural transformation | 右松弛自然变换 | 0.1.4（"right-lax (resp., left-lax) natural transformations"） | TERMINOLOGY 收「right-lax—右松弛函子」；此处修饰自然变换，作「右松弛自然变换」，左松弛同理
ordinary 2-category | 普通 2-范畴 | 0.1.1、3.1.5、3.2.1（1-Cat^{ordn}） | 与 (∞,2)-范畴相对；TERMINOLOGY 已有「普通 (∞,2)-范畴」，此为其 2-范畴版本；1-Cat^{ordn} 译「1-Cat^{ordn}」并注「其 1-态射构成普通 2-范畴」
