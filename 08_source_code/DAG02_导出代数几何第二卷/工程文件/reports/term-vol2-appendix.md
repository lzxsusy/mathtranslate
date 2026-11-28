# 第二卷术语提案合并稿（可直接粘进 §9 待议区）

来源：`reports/term-proposals-front.md`、`-c01`、`-c02`、`-c03`（含第 3、5 章）、`-c04`、`-c06`、`-c07`（第 7 章，后补）、`-c08`、`-c09`，共 9 个文件。第一卷各章（`-ch01a`…`-ch12`、`-front-a/-b`）与 `TERMINOLOGY.md` §1–§8 已冻结词不重复列入；与冻结表写法不一致者另见文末「偏离待议」。第 7 章提案（`-c07`）含 12 行：5 条新增（action data、localization functor、pointed、relative tangent complex、split square-zero realization），4 条与既有行合并出处或并入（formal groupoid、enhanced、augmentation ideal、Bar construction），3 条为记号或已冻结词（Chev、<\infty Sch、monad）未收。

## §9.x 第二卷新词（2026-11-27，待议）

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
| `term-proposals-front.md:10` | deformation to the normal bundle — 到法丛的形变 | 形变到正规丛（:225） | 语序与「正规丛」均与冻结表不符 |
| `term-proposals-c09.md:8` | deformation to the normal bundle — 形变到法丛 | 形变到正规丛（:225） | 译手主张 bundle→法丛、cone→正规锥，需 lead 裁定是否改冻结表 |
| `term-proposals-front.md:18` | nil-closed embedding — 幂零闭嵌入 | 幂零闭浸入（:168） | 「嵌入」与 §7 全库「embedding→浸入」的裁定冲突 |
| `term-proposals-c08.md:16` | universal enveloping algebra — 泛包络代数 | 李代数的泛包络（:310） | 建议把全名「泛包络代数」补入 §5，勿另立新词条 |
| `term-proposals-c02.md:23` | contractible — 可缩的 | 可缩（:359） | 仅多一「的」，建议统一为「可缩」 |

## 统计

共 58 条新词（含 3 条冲突待裁）、3 条冲突、5 条偏离。
