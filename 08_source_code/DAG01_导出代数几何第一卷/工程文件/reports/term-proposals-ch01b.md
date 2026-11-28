# ch01b 术语建议（第 1 章 §4–§7）

格式：`term_en | 建议译名 | 出现位置 | 依据`。仅列 TERMINOLOGY.md 未收、但本单元实际用到并已统一采用的词；TERMINOLOGY 已有的条目（可对偶/左可对偶、紧对象、紧生成、ind-完备化、稳定化、球谱、Lurie 张量积、1-全子范畴、笛卡尔纤维化/余笛卡尔纤维化、t-结构、截断函子、单子、幺半 (∞,1)-范畴、拓扑化/稳定 (∞,1)-范畴……）不再重复。

tautological functor | 同义反复函子 | 6.1.6（p.95，$\prod_{i\in I}\bC_i\to\otimes_{i\in I}\bC_i$）、5.4.x、7.3.2 证明 | 原书 tautological 指「按定义就该有的」那个函子；译「同义反复」而非「平凡/显然」，与 ch01a 已用的「同义反复遗忘函子（tautological forgetful functor）」一致，且能把 tautological 与 trivial 区分开
group-like (commutative monoid) | 群状（交换幺半群） | Lemma 5.1.9 脚注（p.89） | 原书脚注「(commutative) monoid … is said to be group-like, if it is such in the corresponding ordinary category」；「群状」在中文代数文献中有先例，且不引入「类群」这种与 groupoid 易混的写法
insertion functor | 插入函子 | 6.3.6（p.99，$\mathrm{ins}_j:\bC_j\to\underset{i\in I}{\colim}\,\bC_i$） | 原书 insertion functor；指把某一项插入余极限的典范函子。「插入」比「包含」准确（它不是子范畴的包含）
evaluation functor | 求值函子 | 6.3.5（p.98，$\mathrm{ev}_i:\underset{j\in I^{\op}}{\lim}\,\bC_j^{\vee}\to\bC_i^{\vee}$） | 原书 evaluation functor；中文文献「求值函子」通用（与「赋值」区分），且与 ev 记号对应
connective / coconnective | 联络 / 余联络 | 6.2.8（p.96，严格余联络 strictly coconnective）、6.2.9（connective spectra，联络谱） | 原书 connective/coconnective 是 t-结构的标准词；中文沿用「$n$-联络」「余联络」这一对（与「连通」区分开，避免与拓扑的 connected 混淆）
essential image | 本质像 | 5.4.7（p.93）、6.4.2–6.4.3（p.99–100）、7.1–7.4 共 14 处 | 原书 essential image；「本质像」是范畴论通行译法，与「像（image）」区分
shift functor | 平移函子 | 5.4.1（p.92，$[-i]$ 记平移函子，即 $i$ 重环路函子 $\Omega^i$） | 原书 shift functor；三角/稳定范畴中文文献通作「平移函子」，也与 TERMINOLOGY 已有的「平移锚映射（shifted anchor map）」用字一致；t-结构的 truncation 用「截断」，不与之冲突
left and right complete (t-structure) | 左、右完备（t-结构） | 6.2.8（p.96，$\mathcal S\to\lim_n\tau^{\geq -n}\mathcal S$、$\colim_n\tau^{\leq n}\mathcal S\to\mathcal S$ 为同构） | 原书 the t-structure … is both left and right complete；「左完备/右完备」照字面译，与 §6.2.8 的两条典范映射一一对应
