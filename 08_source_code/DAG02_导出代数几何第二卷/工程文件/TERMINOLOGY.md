# 《Derived Algebraic Geometry》I–II（Gaitsgory–Rozenblyum）— 冻结术语表 v1

> **状态：冻结（FROZEN），2026-11-26 按香蕉空间对齐修订（叠/预叠、紧合态射、算畴、六函子理论、Kan 扩张、Čech 脉、归纳完备化、Abel 簇）。** 施工文件 `BRIEF.md` 引用本表；译手（subagent）**不得自行改动**任何条目。
> 确需新增时，只能在本表末尾「§9 待议区」追加，并在 `PROGRESS.md` 登记，由主控（lead）裁定后转正。
>
> **译名优先级**（自上而下，遇冲突以高者为准）：
> 1. 本表；
> 2. 香蕉空间（bananaspace.org）百科/讲义条目的既有写法；
> 3. nLab 条目的英文定义（用来判断该概念是否有稳定的中文叫法）；
> 4. **都没有 → 保持英文原样**（「没有中文翻译的东西，就不要硬翻」）。
>
> **来源标注**：香 = 香蕉空间用法 · 通 = 中文数学界通行译法 · 英 = 保持英文 · 辨 = 易混/易错，须按本表
>
> **排版约定**：术语首次出现写「中文（English）」，同章后文只写中文；人名、定理名、缩写（DAG / QCoh / IndCoh / ppf）不译；∞ 一律用 U+221E 字符（LaTeX 源中仍写 `\infty`）。

---

## §0 五条硬规则

1. **同一个英文词只有一个中文对应**，不许「层/束」「叠/堆」「态射/映射」混用（映射 = map，态射 = morphism）。
2. **前缀 ind- / inf- / pro- / n- / k- / (−n)- 一律保留英文小写加连字符**：ind-概形、inf-概形、pro-余切复形、n-余连通、k-截断。不写成「归纳概形」「无穷小概形」。
3. **不译的缩写**：QCoh、IndCoh、Ind、Pro、DAG、ppf、D-模的 D、GIT、TQFT。首次出现给全称。
4. **英文括注只给一次**：每章第一次出现时括注，之后不再括注（`\index` 与术语表除外）。
5. **errata（原文错误）不进术语表**：原文错就照译 + 译者注，术语不变。

---

## §1 ∞-范畴与高阶范畴

- ∞-category — ∞-范畴 ｜香
- (∞,1)-category — (∞,1)-范畴 ｜香
- (∞,2)-category — (∞,2)-范畴 ｜香
- ordinary (∞,2)-category — 普通 (∞,2)-范畴
- stable (∞,1)-category / stable ∞-category — 稳定 (∞,1)-范畴 / 稳定 ∞-范畴 ｜香
- derived ∞-category — 导出 ∞-范畴
- DG category — DG 范畴
- homotopy category — 同伦范畴
- ∞-groupoid — ∞-群胚
- groupoid — 群胚
- Kan complex — Kan 复形 ｜英（人名）
- complete Segal space — 完备 Segal 空间
- Segal object — Segal 对象
- double Segal space — 双 Segal 空间
- double category — 双范畴
- reversible double category — 可逆双范畴
- anti-clockwise reversible — 逆时针可逆
- invertible angle — 可逆角
- category-object — 范畴对象
- monoidal (∞,1)-category — 幺半 (∞,1)-范畴
- symmetric monoidal (∞,1)-category — 对称幺半 (∞,1)-范畴
- symmetric monoidal (∞,2)-category — 对称幺半 (∞,2)-范畴
- rigid monoidal category — 刚性幺半范畴
- dualizable — 可对偶
- left dual / right dual — 左对偶 / 右对偶
- left-dualizable / right-dualizable — 左可对偶 / 右可对偶
- dualization — 对偶化
- compact object — 紧对象
- compact relative to A — 相对 A 紧
- compactly generated — 紧生成
- generating objects — 生成对象
- ind-completion — 归纳完备化 ｜香
- cocomplete — 余完备
- continuous functor — 连续函子
- exact functor — 正合函子
- conservative — 保守
- cofinal — 共尾
- filtered ∞-category — 滤过 ∞-范畴
- sifted ∞-category — 筛 ∞-范畴
- t-structure — t-结构 ｜通
- heart (of a t-structure) — 心 ｜通
- left/right complete t-structure — 左/右完备 t-结构
- truncation functor — 截断函子
- connective / coconnective — 连通 / 余连通 ｜辨
- n-coconnective — n-余连通
- eventually connective — 最终连通
- eventually coconnective — 最终余连通
- bounded above / bounded below — 上有界 / 下有界
- stabilization — 稳定化
- sphere spectrum — 球谱
- totalization — 全化
- geometric realization — 几何实现
- simplicial / cosimplicial — 单纯 / 余单纯
- Čech nerve — Čech 脉 ｜香
- twisted arrow category — 扭箭头范畴 ｜香
- left fibration / right fibration — 左纤维化 / 右纤维化
- Cartesian fibration / coCartesian fibration — 笛卡尔纤维化 / 余笛卡尔纤维化 ｜通
- 1-Cartesian ﬁbration / 2-Cartesian ﬁbration — 1-笛卡尔纤维化 / 2-笛卡尔纤维化
- bi-Cartesian fibration — 双笛卡尔纤维化
- Cartesian morphism / coCartesian morphism — 笛卡尔态射 / 余笛卡尔态射
- locally 2-Cartesian ﬁbration — 局部 2-笛卡尔纤维化
- Cartesian ﬁbration in spaces — 空间中的笛卡尔纤维化
- straightening / unstraightening — 直化 / 反直化
- Grothendieck construction — Grothendieck 构造 ｜英（人名）
- Kan extension — Kan 扩张 ｜香
- Yoneda functor — Yoneda 函子 ｜英
- 2-categorical Yoneda functor — 2-范畴 Yoneda 函子
- adjoint functor — 伴随函子
- left adjoint / right adjoint — 左伴随 / 右伴随
- admits a left adjoint — 有左伴随
- partially deﬁned left/right adjoint — 部分定义的左/右伴随
- left adjoint 1-morphism — 左伴随 1-态射
- passage to adjoint 1-morphisms — 取伴随 1-态射
- passing to left adjoints / right adjoints — 取左伴随 / 取右伴随
- left adjointable functor / right adjointable — 左可伴随函子 / 右可伴随
- monad — 单子 ｜通
- monad acting on S — 作用在 S 上的单子
- monadic — 单子的
- special monad — 特殊单子
- Barr–Beck–Lurie theorem — Barr–Beck–Lurie 定理 ｜英
- Beck–Chevalley condition — Beck–Chevalley 条件 ｜英
- left/right Beck–Chevalley condition — 左/右 Beck–Chevalley 条件
- lax — 松弛 ｜通
- left-lax functor / right-lax functor — 左松弛函子 / 右松弛函子
- left-lax monoidal functor / right-lax — 左松弛幺半函子 / 右松弛幺半函子
- left-lax equivariance / right-lax equivariance — 左松弛等变性 / 右松弛等变性
- right-lax natural transformations — 右松弛自然变换
- right-lax slice category — 右松弛切片范畴
- non-unital left-lax / right-lax functor — 非幺左松弛 / 右松弛函子
- 1-fully faithful / 2-fully faithful — 1-全忠实 / 2-全忠实
- 1-full subcategory / 2-full subcategory — 1-全子范畴 / 2-全子范畴
- 1-replete / 2-replete — replete（保留英文）｜英
- 2 out of 3 property — 三选二性质
- localization — 局部化
- localization on 1-morphisms — 1-态射上的局部化
- quasi-invertible 1-morphism — 拟可逆 1-态射
- relative inner Hom — 相对内 Hom
- horizontal extension — 水平延拓
- composition monoidal structure — 复合幺半结构
- Cartesian symmetric monoidal structure — 笛卡尔对称幺半结构
- coCartesian symmetric monoidal structure — 余笛卡尔对称幺半结构
- tensor product of modules — 模的张量积
- Lurie tensor product — Lurie 张量积 ｜英
- co-tensor product — 余张量积
- convolution — 卷积
- symmetric sequence — 对称序列

---

## §2 层、叠、预叠、QCoh / IndCoh

- sheaf — 层
- sheaﬁﬁcation — 层化
- descent — 下降
- covering — 覆盖
- h-topology — h-拓扑
- prestack — 预叠 ｜香
- stack — 叠 ｜香
- classical prestack / classical stack — 经典预叠 / 经典叠
- Artin stack — Artin 叠 ｜英（人名）
- k-Artin stack — k-Artin 叠
- 0-Artin stack — 0-Artin 叠
- Deligne–Mumford stack — Deligne–Mumford 叠 ｜英
- scheme — 概形 ｜香
- aﬃne scheme — 仿射概形
- classical aﬃne scheme — 经典仿射概形
- quasi-coherent — 拟凝聚 ｜香
- QCoh — QCoh（不译）
- IndCoh — IndCoh（不译）
- ind-coherent — Ind-凝聚
- coherent — 凝聚
- perfect — 完美
- perfect prestack — 完美预叠
- convergent prestack — 收敛预叠
- de Rham prestack — de Rham 预叠
- de Rham resolution — de Rham 解消
- nil-isomorphism — 幂零同构 ｜英（括注一次）
- nil-closed — 幂零闭
- nil-closed-embedding — 幂零闭浸入
- nil-schematic — 幂零概形的
- (ind)-nil-schematic — (ind)-幂零概形的
- nil-separated — 幂零分离
- nil base change — 幂零基变换
- nilpotent embedding — 幂零浸入
- pseudo-nilpotent embedding — 伪幂零浸入
- square-zero extension — 平方零扩张
- split square-zero extension — 分裂平方零扩张
- map of square-zero extensions — 平方零扩张的态射
- closed embedding — 闭浸入 ｜通
- open embedding — 开浸入 ｜通
- regular embedding of relative codimension — 相对余维数的正则浸入
- ind-closed embedding — ind-闭浸入
- schematic — 概形的
- aﬃne schematic — 仿射概形的
- ind-schematic morphism — ind-概形态射
- ind-aﬃne / ind-aﬃne morphism — ind-仿射 / ind-仿射态射
- ind-scheme — ind-概形
- ind-aﬃne ind-scheme — ind-仿射 ind-概形
- reduced ind-scheme — 约化 ind-概形
- classical ind-scheme — 经典 ind-概形
- inf-scheme — inf-概形
- ind-inf-scheme — ind-inf-概形
- inf-aﬃne — inf-仿射
- inf-spectrum — inf-谱
- n-coconnective ind-scheme — n-余连通 ind-概形
- n-coconnective prestack / scheme / stack — n-余连通预叠 / 概形 / 叠
- ind-finite morphism — ind-有限态射
- ind-proper morphism — ind-紧合态射 ｜香
- passable stack — passable（保留英文）｜英
- ppf / ppf morphism — ppf / ppf 态射（保留）｜英
- quasi-compact — 拟紧
- quasi-separated — 拟分离
- 0-quasi-separated / k′-quasi-separated — 0-拟分离 / k′-拟分离
- quasi-aﬃne — 拟仿射
- locally of ﬁnite type — 局部有限型
- almost of ﬁnite type — 几乎有限型
- locally almost of ﬁnite type — 局部几乎有限型
- k-Artin stacks locally almost of ﬁnite type — 局部几乎有限型的 k-Artin 叠
- k-representable — k-可表
- k-truncated — k-截断
- ´etale — 平展 ｜通
- ´etale morphism — 平展态射
- ´etale equivalence — 平展等价
- smooth / smooth morphism — 光滑 / 光滑态射
- smooth of relative dimension n — 相对维数 n 光滑
- formally smooth — 形式光滑
- ﬂat / ﬂat morphism — 平坦 / 平坦态射
- proper morphism — 紧合态射 ｜香
- surjective map of schemes — 概形的满射
- eﬀective epimorphism — 有效满态射
- monomorphism — 单态射
- closed — 闭
- closure — 闭包
- n-th inﬁnitesimal neighborhood of X in Y — X 在 Y 中的第 n 无穷小邻域
- formal completion — 形式完备化
- deformation to the normal bundle — 形变到法丛（normal bundle 统一作「法丛」，与「正规锥」配对；2026-11-27 采纳 ch09 提案，见 §9.1）
- exponential map — 指数映射
- inertia group — 惯性群
- inertia monad — 惯性单子
- inﬁnitesimal inertial group — 无穷小惯性群
- base change morphism — 基变换态射
- projection formula — 投影公式
- smooth atlas — 光滑图册

---

## §3 对应、六函子与对偶

- correspondence — 对应 ｜香
- category of correspondences — 对应范畴
- category of morphisms — 态射范畴
- six-functor formalism — 六函子理论 ｜香
- bivariant extension — 双变延拓
- Verdier duality — Verdier 对偶 ｜英
- Serre duality — Serre 对偶 ｜英
- Poincaré duality — Poincaré 对偶 ｜英
- Chevalley functor — Chevalley 函子 ｜英
- left/right Beck–Chevalley condition — 左/右 Beck–Chevalley 条件
- 2 out of 3 property — 三选二性质
- quasi-invertible 1-morphism — 拟可逆 1-态射
- Hodge ﬁltration — Hodge 滤过 ｜英
- Koszul duality — Koszul 对偶 ｜英
- Weil restriction — Weil 限制 ｜英
- Dold–Kan — Dold–Kan（对应）｜英

---

## §4 形变理论、形式几何、inf-概形（第 II 卷）

- deformation theory — 形变理论 ｜通
- X admits deformation theory — X 容许形变理论
- corepresentable deformation theory — 可余表形变理论
- X admits corepresentable deformation — X 容许可余表形变
- formal moduli problem — 形式模问题 ｜通
- formal moduli problem over X / under X — X 上 / X 下的形式模问题
- formal vector prestack — 形式向量预叠
- cotangent complex — 余切复形 ｜通
- cotangent space — 余切空间
- tangent space — 切空间
- pro-cotangent complex — pro-余切复形
- pro-cotangent space — pro-余切空间
- relative pro-cotangent space — 相对 pro-余切空间
- (−n)-connective cotangent complex — (−n)-连通余切复形
- (−n)-connective pro-cotangent complex — (−n)-连通 pro-余切复形
- connective cotangent spaces — 连通余切空间
- eventually connective cotangent space — 最终连通余切空间
- uniformly eventually connective — 一致最终连通
- locally eventually connective — 局部最终连通
- (−n)-connective deformation theory — (−n)-连通形变理论
- ﬁltered object — 滤过对象
- non-negatively ﬁltered / non-positively ﬁltered — 非负滤过 / 非正滤过
- graded object — 分次对象
- crystal — 晶体 ｜通
- D-module — D-模 ｜通
- left D-modules / right D-modules — 左 D-模 / 右 D-模
- co-diﬀerential map — 余微分映射
- codiﬀerential of x — x 的余微分
- diﬀerential of x — x 的微分
- symmetric sequence — 对称序列
- P-algebras in O — O 中的 P-代数
- co-algebra over a co-operad — 余算畴上的余代数
- ind-nilpotent co-algebra — ind-幂零余代数
- inﬁnitesimally cohesive — 无穷小内聚
- inﬁnitesimally linearizable — 无穷小可线性化
- given by a surjective system — 由满射系统给出
- converged (prestack) — 收敛的（预叠）

---

## §5 李代数、李代数胚、算畴（第 II 卷）

- Lie algebra — 李代数
- Lie algebroid — 李代数胚 ｜通
- classical Lie algebroid — 经典李代数胚
- tangent Lie algebroid — 切李代数胚
- zero Lie algebroid — 零李代数胚
- Atiyah algebroid — Atiyah 代数胚 ｜英
- anchor map — 锚映射
- shifted anchor map — 平移锚映射
- splitting of a Lie algebroid — 李代数胚的分裂
- universal enveloping algebra of a Lie algebra — 李代数的泛包络（亦作「泛包络代数」，2026-11-27 起两式并存，名词用全名）
- operad — 算畴 ｜香
- Lie operad — 李算畴
- co-operad — 余算畴
- bimodule — 双模
- cocommutative bialgebra — 余交换双代数
- cocommutative Hopf algebra — 余交换 Hopf 代数 ｜英（人名）
- augmented associative algebra — 增广结合代数
- augmented commutative algebra — 增广交换代数
- associative algebra — 结合代数
- commutative algebra — 交换代数
- commutative monoid — 交换幺半群
- co-unit — 余单位
- unit — 单位
- reversed multiplication — 反向乘法
- right A-modules — 右 A-模
- inducing the module structure — 诱导模结构
- restricting the module structure — 限制模结构
- formal group — 形式群
- exponential map — 指数映射

---

## §6 一般代数几何（与既有中译本对齐，沿用《Grassmannians》术语表）

- variety — 簇 ｜通
- algebraic variety — 代数簇
- curve — 曲线
- abelian variety — Abel 簇 ｜香
- divisor — 除子
- line bundle — 线丛
- vector bundle — 向量丛
- moduli space — 模空间
- moduli stack — 模叠
- geometric point — 几何点
- residue ﬁeld — 剩余域
- ﬁeld — 域
- ring — 环
- ideal — 理想
- localization (of rings) — 局部化
- completion — 完备化
- derived category — 导出范畴
- triangulated category — 三角范畴
- morphism — 态射 ｜辨（map = 映射）
- isomorphism — 同构
- equivalence — 等价
- full subcategory — 全子范畴
- full subspace — 全子空间
- mapping space — 映射空间
- contractible — 可缩
- contractible functor — 可缩函子
- idle / inert — idle / inert（保留英文）｜英
- active — active（保留英文）｜英
- cluster — cluster（保留英文）｜英
- theory — 理论
- prestack of spaces — 空间的预叠
- space / spaces — 空间

---

## §7 明确保持英文（不要硬翻）

以下条目**一律保留英文**，首次出现括注中文解释一句即可（写在脚注或行内），不进入正文译名：

1. **passable**（stack）——DAG 专有性质，无通行中文名。
2. **ppf**（pseudo-proper finitely presented? 按原文语境）——缩写，全称首次给出。
3. **idle / inert / active / cluster**——第 I 卷对应范畴里的图形/态射分类词，中文无稳定译法。
4. **replete**（1-replete, 2-replete）——子范畴性质，保留。
5. **invertible angle**——(∞,2)-范畴专有，保留英文并给图注。
6. **Gray product / Gray tensor product**——保留 Gray。
7. 全部**人名定理**：Barr–Beck–Lurie、Beck–Chevalley、Grothendieck、Yoneda、Kan、Segal、Verdier、Serre、Chevalley、Weil、Atiyah、Dold–Kan、Koszul、Hodge、Hopf、Lie、Lurie。
8. 全部**缩写**：DAG、QCoh、IndCoh、Ind、Pro、ppf、GIT、D-模的 D。
9. **不确定时的兜底**：任何本表未列、香蕉空间与 nLab 都查不到稳定中文名的词，**保留英文**，并在 `PROGRESS.md` 登记「待议」。

> 反例（必须译，不许偷懒留英文）：sheaf、stack、scheme、prestack、cotangent complex、deformation theory、correspondence、operad、monad、adjoint、limit、colimit、compact、dualizable、nilpotent、formal、flat、smooth、proper、étale。

---

## §8 排版与引用规则

- **∞**：正文用字符 ∞；`\infty` 在 LaTeX 源里照旧。
- **编号引用**：正文写「定理 1.2.3」「命题 4.5.6」「§2.3」「(1.2.3)」；不写「定理 1.2.3 节」。
- **括号**：中文用全角（）；英文括注用半角 ()；公式内一律半角。
- **破折号**：——（两个 em dash）。
- **引号**：中文「」，英文 “”。
- **译者注**：独立成段，以「**译者注**：」开头，脚注用 `\footnote{译者注：…}`。
- **不写本机路径、不写 subagent 名、不写「本译本」自夸语**。
- **参考文献**：条目全部保留英文原样，不译标题、不译作者。
- **索引**：`\index{中文术语（English）}`，English 保留原拼写。

---

## §9 待议区（只增不改，由 lead 转正）

（第一卷已全部转正；第二卷新词见 §9.1，待下一轮裁定）

## §9.1 第二卷新词（2026-11-27，待议）

| 英文 | 拟译 | 出处与说明 |
| --- | --- | --- |
| action data / action data groupoid | 作用数据 / 作用数据群胚 | vol2 ch07 §6.1–§6.3；H 在 Y 上的作用数据构成群胚，DAG 固定说法 |
| AddFil | 保持英文 `AddFil` | vol2 ch09 §3.1–§4.1；沿 A¹ 加滤过的构造名，与 ass-gr 对称，不译 |
| anti-involution | 反对合 | vol2 ch04 §4.2.1；反变自同构且平方为恒等（σ） |
| ass-gr (associated graded) | ⚠冲突：相伴分次（c06 §1.5）/ 保持英文 `ass-gr`（c09 §1.4） | c06 主张译名、记号 `\assgr` 保留；c09 主张原书作函子名 `ass\text{-}gr`，中译破坏记号对称 |
| augmented (co)algebra | 增广（余）代数 | vol2 front §2.1、§2.4；增广结合/交换代数已冻结，此处补余代数情形 |
| Bar construction (with module) | Bar 构造 / 带模 Bar 构造 | vol2 ch06 §7.2.7（带模，`\BarC^{\bullet}_{\text{with module}}`）、ch07 §3.2、§5.1–§5.2（`\Bar^{\bullet}(\cH)`）；保留 Bar 英文 |
| Bifurc^•_scaled | 分歧群胚（记号 Bifurc 保留） | vol2 ch09 §2.1–§4.3、附录 A.1；bifurcation 取「分歧」，不用「分岔」 |
| bra | 胸罩（括注 bra） | vol2 ch08 §5.6.4；DAG 对 broid 对偶的戏称，正文留引号与英文 |
| broid | 胚（首次括注 broid） | vol2 ch08 §5.6；由 Lie algebroid 截取的自造词 |
| Chevenh / coChevenh | 保持英文 | vol2 ch09 §5.5；Chevalley–Eilenberg 与其对偶的缩合记号 |
| classifying prestack | 分类预叠 | vol2 front §3.2；`B_X(G)`，与「分类空间」同族 |
| co-free co-algebra | 余自由余代数 | vol2 ch06 §2.4、front §2.1；`cofree_Q`，对偶于自由代数 |
| cofree^fake | 伪余自由余代数 | vol2 ch06 §2.4–§2.9；`cofree^{fake}_Q := res^{⋆→*}∘cofree^{ind-nilp}_Q`（缺口 G-033） |
| coinvariants | 余不变量 | vol2 ch06 §7.3–§7.4；`\coinv(h,−)` |
| co-localization | 余局部化 | vol2 ch04 §4.4.7；与 Bousfield 局部化对偶 |
| co-primitive (coPrim) | 余本原 | vol2 ch06 §1.8、附录 A；`\coPrim_P` 为 `\Prim_Q` 的对偶 |
| co-semi-simplicial object | 余半单纯对象 | vol2 ch06 §7.2；区别于「余单纯」（cosimplicial，已冻结） |
| deformation to the normal cone | 形变到正规锥 | vol2 ch09 §0.1；经典情形，与「法丛」版配对（后者见偏离表） |
| de Rham direct image | de Rham 直像 | vol2 ch04 §1.4 节标题；书中亦称 pushforward，统一作「直像」 |
| de Rham sections | de Rham 截面 | vol2 ch04 §3；`Γ_dR(Z,−)`，不用「整体截面」 |
| dualizing sheaf | 对偶化层 | vol2 ch04 §4.3.7 后评注；`ω_X` |
| enhanced (B^enh / Chev^enh) | 加强版（保留上标 enh） | vol2 ch06 §2.1–§2.3、ch07 §3.1–§3.3（统一写 `^{\mathrm{enh}}`）；`B^{enh}`、`\Chev^{enh}`（缺口 G-034） |
| fiber / cofiber | 纤维 / 余纤维 | vol2 ch01 §1.4、§5.1、§8.3；`Fib`、`coFib`，与「纤维积」区分 |
| formal groupoid | 形式群胚 | vol2 ch03/ch05 §0.1、ch07 §6.3.2–6.3.4、front §1.1；`FormGrpoid`，群胚对象带形式结构 |
| ind-nilpotent | ind-幂零 | vol2 front Part II §3.1；形容词用法，冻结表只有 ind-nilpotent co-algebra |
| ind-nil-proper | ind-幂零紧合 | vol2 ch04 引理 1.3.8 假设；ind-proper 已冻结为「ind-紧合」 |
| ind-nil-schematic | ind-幂零概形的 | vol2 ch04 定义 1.3.5(a)；约化预叠的态射为 (ind)-概形的 |
| ind-nil-scheme | ind-幂零概形 | vol2 ch04 §1.3；`indnilSch_laft = PreStk_laft ×_{redPreStk_laft} red indSch` |
| ind-object presentation | 表示 | vol2 ch02 定义 1.1.5 的 (1.1)(1.2)；译「表示」以别于「预层表示」 |
| inertia Lie algebra (inert_X) | 惯性李代数 | vol2 ch08 §1.3；`\inert_X` 为 `Inert^inf_X` 的李代数，别于惯性群/单子 |
| infinitesimal differential geometry | 无穷小微分几何 | vol2 front Part II §5 标题；与「无穷小邻域」一致 |
| inf-schematic morphism | inf-概形态射 | vol2 front §1.4、Part II 导言 §2.2；类型词 + 态射 |
| left crystal / right crystal | 左晶体 / 右晶体 | vol2 ch04 §4.1–4.2；与左/右 D-模平行 |
| localization functor (Loc) | 局部化函子 | vol2 ch07 §6.3.3；`Loc_{h,Y/X}:=g^{\IndCoh}_*∘(f/h)^{!}` |
| loop functor (Ω) | 环路函子 | vol2 ch06 §1.6–§1.7；`Ω_P`、`Ω_{Lie}` |
| naive (dual / cotangent space) | 朴素（对偶 / 切空间） | vol2 ch01 §0.2；指忽略 pro- 结构、逐点取对偶的版本 |
| nil-immersion | 幂零浸入 | vol2 front Part II §4.3；与冻结的 nilpotent embedding 同译名（英文异形） |
| nil-open embedding | 幂零开浸入 | vol2 ch04 §2.1.3；与幂零闭浸入对偶 |
| nilpotent extension | 幂零扩张 | vol2 ch01 §0.2、§5.5；与「幂零浸入」区别在于是扩张而非浸入 |
| nil-scheme | 幂零概形 | vol2 ch04 §1.3；去掉 ind- 的基点情形 |
| normal bundle | 法丛 | vol2 ch09 §2 标题；`N(X/Y):=T(X/Y)[1]`，与「正规锥」分列 |
| null-homotopy | 零伦 | vol2 ch03 §3.3；中文拓扑文献通行，较「零同伦」简洁 |
| P-Alg | P-Alg（`\cP\text{-}\Alg`） | vol2 ch09 附录 A.3 的 (A.5)(A.6)；文件内 `\providecommand` |
| pointed (prestack / object) | 带点（预叠 / 对象） | vol2 ch07 全章；`\Ptd(FormMod_{/X})`，不译「有点的」 |
| primitive elements | 本原元 | vol2 ch06 §2.8–§2.11、front §2.4；`\Prim`，不译「原始元」 |
| quasi-coherent sheaves of modules | 拟凝聚模层 | vol2 ch04 §3.3.6；QCoh 已冻结，此处为完整名词 |
| relative crystals | 相对晶体 | vol2 ch04 §3.3；`{}_{/Y}Crys` |
| relative tangent complex | 相对切复形 | vol2 ch07 全章；`T(Y/X)`，与相对余切复形对偶 |
| right-lax symmetric monoidal | 右松弛对称幺半 | vol2 ch04 §2.2.8；保留 lax 的方向含义 |
| scaled | ⚠冲突：缩放的 / 缩放概形（front §5.1）/ 保持英文 `scaled`（c09 全章） | front 主张译「缩放概形 Y_scaled」；c09 主张保留英文，以免与 scaling（缩放映射 γ）混淆，约 60 处 |
| self-duality data | 自对偶数据 | vol2 ch03 §6.2.6–6.2.8；`ε_X`、`μ_X` 等使 X 自对偶的额外结构 |
| split square-zero realization | 分裂平方零扩张实现 | vol2 ch07 §3.7；`\RealSplitSqZ` 为实现函子，别于「分裂平方零扩张」（对象） |
| symmetric co-algebra | 对称余代数 | vol2 ch06 §4.2；`\Sym := \cofree^{fake}_{Cocom^{aug}}` |
| tangent complex | 切复形 | vol2 ch01 全章（63 处）；与已冻结「余切复形」严格对偶，`T(X)`/`T^*(X)` 成对 |
| tautological map / tautologically | ⚠冲突：万有映射（c04 §0.2.4）/ 平凡函子、平凡地（c06 全章） | c04 取「万有」以别于任意映射；c06 主张「按定义即得」，不译「同义反复」 |
| top forms | 最高次形式 | vol2 ch04 §4.3.7 后；「shifted line bundle of top forms」 |
| universal enveloping algebra | 泛包络代数 | vol2 ch08 §4.2 全节；冻结表作「李代数的泛包络」，本章用全名 |
| vertical differential operators | 垂直微分算子 | vol2 ch04 §3.3.6、§0.3.4；`Diff_{X/Y}` 为与 O_Y 交换的子代数 |

## 偏离待议

| 文件:行 | 提案译法 | 冻结表（行） | 说明 |
| --- | --- | --- | --- |
| `term-proposals-front.md:10` | deformation to the normal bundle — 到法丛的形变 | 形变到法丛（:225，已改表） | 语序已按「形变到法丛」统一（lead 2026-11-27 裁定） |
| `term-proposals-c09.md:8` | deformation to the normal bundle — 形变到法丛 | 形变到法丛（:225 已改） | **lead 裁定采纳**：bundle→法丛、cone→正规锥；冻结表 :225 已同步 |
| `term-proposals-front.md:18` | nil-closed embedding — 幂零闭嵌入 | 幂零闭浸入（:168） | 「嵌入」与 §7 全库「embedding→浸入」的裁定冲突 |
| `term-proposals-c08.md:16` | universal enveloping algebra — 泛包络代数 | 李代数的泛包络（:310） | 建议把全名「泛包络代数」补入 §5，勿另立新词条 |
| `term-proposals-c02.md:23` | contractible — 可缩的 | 可缩（:359） | 仅多一「的」，建议统一为「可缩」 |

## 统计

共 64 条新词条目（含 3 条冲突待裁：ass-gr、scaled、tautological），另 5 条偏离已在上表逐条裁定；冻结表 :225 已按裁定改为「形变到法丛」。

- 2026-11-26 香蕉空间对齐（lead 裁定，已全库替换并重编 477 页 0 error）：stack→叠、prestack→预叠、proper morphism→紧合态射、operad→算畴、six-functor formalism→六函子理论、Kan extension→Kan 扩张、twisted arrow category→扭箭头范畴、Čech nerve→Čech 脉、ind-completion→归纳完备化、abelian variety→Abel 簇；open/closed embedding 统一为开/闭浸入。依据：`banana-space/banana` 仓库 `content/wiki/*/index.md` 的 `terms.en` 块。
- 同期保留不改：Lie algebra→李代数（香蕉空间作「Lie 代数」，但中文数学界「李代数」更通行，且与「李代数胚」成体系）、variety→簇（沿用《Grassmannians》术语表）、t-structure→t-结构（与香蕉空间仅空格差异）。
