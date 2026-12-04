# ngo08 C 批资料卡报告（§5–§8 计数/内窥收口）

作者：ngo-card-c　日期：2026-12-03　范围：C 批 10 张，`datasets/ngo08/cards/concepts/`

## 1. 清单

| # | slug | 标题 | track | 原书印刷页 | 文件大小 | sources |
|---|---|---|---|---|---|---|
| 1 | `point-counting` | 点数计数 | §8.1 | 155, 157, 161 | 7273 B | 3 |
| 2 | `kappa-weighted-count` | κ-加权计数 | §8.2 | 164, 167, 170 | 7612 B | 3 |
| 3 | `stable-orbital-integral` | 稳定轨道积分 | §1.7, §1.11 | 17, 18, 23 | 7154 B | 3 |
| 4 | `anisotropic-open` | 各向异性开集 | §6.1 | 111, 112, 113 | 7492 B | 3 |
| 5 | `anisotropic-counting` | 各向异性 Hitchin 计数 | §8.4 | 175, 176, 177 | 6936 B | 3 |
| 6 | `sl2-counting` | SL(2) 局部计算 | §8.3 | 171, 171, 173 | 7030 B | 3 |
| 7 | `pairing-group` | 配对群 | §4.16, §1.12 | 90, 90, 25 | 6451 B | 3 |
| 8 | `waldspurger-conjecture` | Waldspurger 猜想 | §8.8, §1.12 | 27, 27, 186, 187 | 8377 B | 4 |
| 9 | `component-group` | 连通分支群 | §3.9, §5.7 | 54, 55, 107 | 7537 B | 3 |
| 10 | `regular-semisimple` | 正则半单 | §1.4 | 13, 13, 14 | 6496 B | 3 |

自检：10 个文件 `python -m json.tool` 全部通过；单卡 6.4–8.4 KB（十进制，上限 12 KB）；
`related` 全为 `[]`（按 lead 要求留空，等统一补链）；`type=concept`、`status=dev`、
`rights=rewritten`、`verification.status=source-only`、`checked_on=2026-12-03`。
未改译文，未动 index/README/md，未 git，未碰同目录他人卡片。

## 2. 页码：SCHEMA §3 C 表与底本不一致（需要 lead 知悉）

C 表页码系统性偏早，且越往后偏得越多（p.11→13 偏 2 页，p.43→54 偏 11 页，
p.88→111 偏 23 页，p.120→155 偏 35 页，p.137→175 偏 38 页）。实测以
`工程文件/work/pages/pNNN.txt` 首行 `===== BOOK PAGE N =====` 为准，并与各节标题
（§8.1 p.155、§8.2 p.163、§8.3 p.171、§8.4 p.175、§8.8 p.186、§6.1 p.111、
§3.9 p.54、§5.7 p.107、§1.4 p.13、§4.16 p.90、§1.12 p.24）逐一核对：

| slug | C 表页码 | 实际印刷页 | 关键依据 |
|---|---|---|---|
| point-counting | 120–127 | 155–161 | 8.1.6 p.155；8.1.13 p.160；8.1.14 p.161 |
| kappa-weighted-count | 127–133 | 163–171 | 8.2 起 p.163；8.2.5 p.164；8.2 末 p.170–171 |
| stable-orbital-integral | 121–127 | 17–18, 23 | 1.7 定义 p.17–18；1.11.1 p.23 |
| anisotropic-open | 88–91 | 111–113 | 6.1 起 p.111；6.1.1 p.112；6.1.5 p.113 |
| anisotropic-counting | 137–139 | 175–177 | 8.4 起 p.175；8.4.3 p.176；8.4 末公式 p.177 |
| sl2-counting | 134–137 | 171–175 | 8.3 起 p.171；8.3.4–8.3.5 p.172；8.3.7 p.173 |
| pairing-group | 72–73 | 90, 25 | 1.12.5 p.25；4.16 起 p.90 |
| waldspurger-conjecture | 155 | 27, 186–187 | 1.12.7 p.27；8.8 起 p.186 |
| component-group | 43–47, 85–88 | 54–56, 107–109 | 3.9 起 p.54；3.9.2 p.55；5.7 起 p.107 |
| regular-semisimple | 11–12 | 13–14 | 1.4 p.13；1.4.2 p.14；1.4.3 p.14 |

处理：卡片一律采用真实印刷页（`pages` 为整数列表）。若 lead 要以 C 表为准，只能改
表，不能改卡——按 C 表会把 8.1 的公式挂到 p.120（那里是定理 6.4.3 的陈述区）。

## 3. 逐卡内容与关键编号

1. **point-counting（§8.1）**：局部有限型栈 `X=[M/P]` 的 κ-加权点数定理 8.1.6
   （`♯[M/P](k)_κ=Σ_n(−1)^n tr(σ,H^n_c(M)_κ)`，作者引 [52, A.3.1]）；命题 8.1.13
   （把 `P` 换成 `P/Λ`、`Λ` 无挠离散，公式不变，且 `Λ′⊂Λ` 最大秩时
   `H^n_c(M/Λ′)_{κ̃}≅H^n_c(M/Λ)_{κ̃}`）；推论 8.1.14（在充分大的扩域上逐点相等 ⇒
   基域相等）。卡内 proofs：8.1.6 cited、8.1.13 complete（p.160 有 Démonstration）、
   8.1.14 cited。
2. **kappa-weighted-count（§8.2）**：κ-轨道积分的定义与局部化；命题 8.2.5
   `♯[M_v(a)/P_v(J_a)](k)_κ=vol(J_a(O_v),dt_v)O^κ_{a_v}(1_{g_v},dt_v)`；命题 8.2.7
   （κ 来自 `H^1(k,P_v(J_a))` 时体积取 `J^0_a`；不来自时 `O^κ_a(1_{g_v},dt_v)=0`）；
   命题 8.2.10 的上同调版（用 Néron 模型单位分支 `J^{♭,0}_a`）。均已标 complete。
3. **stable-orbital-integral（§1.7 + §1.11）**：稳定轨道积分 `SO_a` 是 κ=1 的
   `O^κ_a`（1.7.1 的加权和，`γ` 跑稳定类中的共轭类，`γ_0=ε(a)` 为 Kostant 截面）；
   主定理 1.11.1 `O^κ_a(1_g,dt_v)=q^{r^G_{H,v}(a_H)}SO_{a_H}(1_h,dt_v)`。卡内注明
   1.11.1 是本文主定理（证明经 6.4.3、§8.5–8.6），1.7.1 complete、1.11.1 cited。
4. **anisotropic-open（§6.1）**：`Ψ^ani={ψ: X_* 的 W_ψ-余不变量有限}`，
   `A^ani=⊔_{ψ∈Ψ^ani}A_ψ` 是 `A` 的开集；6.1.1 `A^ani(k̄)={a∈A^♥(k̄): π_0(P_a) 有限}`；
   6.1.2 Aut(E,φ) 有限既约；6.1.4 稳定约化；6.1.5 `P^ani、M^ani` 为分离光滑有限型
   DM 叠、`f^ani` 固有。非空性：中心无分裂环面且 `deg D>2g` 时 `A^ani⊃A^♦≠∅`。
5. **anisotropic-counting（§8.4）**：8.4.2 `[M_a/P′_a]≃∏_{v∈|X−U|}[M_v(a)/P_v(J′_a)]`
   （σ-等变）；8.4.3 加权点数乘开；8.4.4 上同调迹的乘积式；8.4.5 用 `D` 平凡化与
   `dt_v` 把局部因子化为 `vol·O^κ`，合并得 p.177 的（**原文未编号**）公式。
6. **sl2-counting（§8.3）**：`d_v(a)=2、c_v(a)=0` 时 `dim M_v(a)=1`（Bezrukavnikov
   3.7.5）；8.3.2 `T^•=I_{γ_0}` 不分歧、唯一 `±α` 使 `r_{±α}=1`；8.3.4 `J_a→T` 的像为
   `T(Ō_v)→T(k̄)` 与根 `α` 复合的核；8.3.5 正合列；8.3.6–8.3.7 `M_{v̄}(a)` 为
   `A_{±α}`-链（`P^1` 链）；8.3.8 在 `κ(α^∨)≠1` 时 `♯[M_v(a)/P_v(J_a)](k)_κ=♯A_{±α}(k_v)^{-1}q^{deg v}`。
7. **pairing-group（§4.16 + §1.12）**：1.12.5 配对（appariés）定义（同一根数据、经
   Out₁₂-主丛扭转）；1.12.6 `c_{G1}≅c_{G2}`；4.16.1 存在 `A`-叠同态 `P_1→P_2` 诱导
   单位分支同源（证明用 `J^0_{G1}≅J^0_{G2}` 与可除性延拓）。
8. **waldspurger-conjecture（§8.8 + §1.12）**：**Waldspurger 猜想**（原文编号
   Théorème 1.12.7，正文 p.27 明确写 "conjecturée par Waldspurger … lemme fondamental
   non standard"）：`SO_{a_1}(1_{G_1},dt_v)=SO_{a_2}(1_{G_2},dt_v)`；§8.8 在
   `A^ani` 上给出 `K_1、K_2` 简化同构（定理 8.8.2），沿 8.8.3–8.8.8 推出非标准引理
   （8.8.7）。卡内一律称「猜想」，proof.status=sketch 并在 gap_note 说明推导路径与
   条件，不写作定理。
9. **component-group（§3.9 + §5.7）**：`π_0(P_{v̄}(a))` 的描述；3.9.2
   `π_0(P_{v̄}(J^0_a))^*=T̂^{π_a^•(I_v)}`、`π_0(P_{v̄}(J_a))^*=T̂^{(π_a^•(I_v))}`；
   4.10.2 `π_0(P′_a)^*=T̂^{W_a}`；5.7.1 典范满射 `X_*→π_0(P′)|_{Ã}`（依赖 `∞_ρ` 的选择，
   Remarque 5.7.2）。
10. **regular-semisimple（§1.4）**：`g^rs=χ^{-1}(c^rs)`；`a∈c^rs(k̄)` 时 `χ^{-1}(a)` 为
    单个伴随轨道；`γ∈g^rs(k̄)` 时 `I_γ` 为极大环面；1.4.1 环面只依赖 `a`；1.4.2
    `J_a=π_a∧^W T`；1.4.3 对 `S`-点有 `J_a≅I_x` 典范同构。

## 4. 引文：逐字法文，程序化核对

- 做法：脚本读 `工程文件/work/pages/pNNN.txt`，NFC 归一（抽取文本的重音为分解式），
  按「行末 `-` + 下行首小写」把断词拼回，再与卡片 `quote` 做**去空白后逐字符比对**；
  `anchor` 的行号由同一字符流映射回原始行号，因此与 quote 严格对应。
- 结果：31 条 quote 全部命中所在页（`locate-fails: []`）。
  - 28 条与抽取文本仅差空白（PDF 栏对齐造成的 `g(Fv )`、`crs D` 之类多余空格）。
  - 3 条额外依赖行末**自身连字符**的拼接，quote 按渲染后写法拼回：
    `p175 L31-L32`（semi-/simple）、`p171 L25-L27`（semi-/simple）、
    `p090 L38-L40`（X-/schémas）。
- 长度：最长 37 词（sl2-counting, p.171），最短 5 词（anisotropic-counting 的
  "On obtient alors la formule"），其余 12–29 词，全部 ≤120 词；每条都配 `quote_zh`
  （对读译文）。
- 两处原拟引句因上标 `×` 被文本层抽到独立行而无法作为连续字符串引用，已改引同页
  完整句：point-counting 原拟引 p.157 的 "Pour tout κ : π_0(P) → Q_ℓ^× …"，
  改用 "Alors la catégorie X(k) a un nombre fini de classes d'isomorphisme d'objets
  et chaque objet a un nombre fini d'automorphismes."；kappa-weighted-count 原拟引
  p.167 的 "… ne provient pas d'un caractère …"，改用同页 "Le comptage direct du
  nombre de k-points du quotient [M_v(a)/P_v(J_a)] s'avère très pénible. Il est plus
  économique de passer par la comparaison avec le cas connexe."。
- 保留的抽取伪影（逐字，不回改）：`a−1`（a^{-1}）、`crs D`（c^{rs}_D）、`Aani`（A^ani）、
  `π0 (P)`、`X∗`、`6=`（p.174 的 ≠，未用作 quote）。

## 5. 未解决疑点

1. **SCHEMA C 表页码整体不可用**（见 §2）。已按底本重定并在卡里落实；是否回改
   SCHEMA 由 lead 决定（本批未改）。
2. **1.12.7 的定性**：原文编号写作 "Théorème 1.12.7"，但紧接一句明确说这是
   Waldspurger 的猜想、名为非标准基本引理；§8.8 才给出（在 6.4.3/7.6.6 框架下的）
   推导。卡内按「猜想」处理，`proof.status=sketch`。若 lead 要求更严格的「未证明」
   语义，可把该条改为 `none` 并在 gap_note 保留推导路径。
3. **8.8.2 的证明强度**：8.8.3–8.8.8 只述要点（"En procédant comme dans 8.6"），
   支撑定理 7.6.6 的延拓（8.8.6）未展开，故标 sketch；若要求「逐条可核」需回
   第 7 章核 7.6.6 与 6.4.3 的对应。
4. **point-counting 的证明归属**：8.1.6 引 [52, A.3.1]（本文未重证）；8.1.14 无显式
   证明（statement 后直接转入 8.1.15 的例子），故标 cited；8.1.13 在 p.160 有
   Démonstration，已由 cited 改为 complete。
5. **术语**：「配对群（appariés）」为 glossary 暂定译名，需术语负责人定稿；
   「各向异性（anisotrope）」与「各向同性（isotrope）」在卡内严格区分，未混用。
6. **component-group 3.9.2 第二个同构的刻画**（κ 使 `π_0(P_{v̄}(J^0_a))` 落入 `Ĥ`
   的单位分支 Weyl 群）在 p.55 跨行且上标掉行，卡内按原文概括而非逐字引用。
7. **sl2-counting 8.3.4 措辞**：已按 p.172 原文改为「其在 Ō_v-点上的像等于复合同态
   `T(Ō_v)→T(k̄)` 与根 `α` 复合的核」，避免把「核」与「α 取 1 的部分」混说。
8. **8.8.5 的 `tr=♯P_i^0(k)`**：已在 p.187 顶部核实，依赖 8.1.6/8.1.7 的不动点公式与
   `P_{i,a}` 的 `[P_i/A_i]` 结构（`A_i` 有限、`P_i` 为有限群扩张阿贝尔簇）。
9. 卡内 `related` 全空是刻意为之（等统一补链），不是漏填；`verification.checks` 为空、
   `status=source-only`，未做外部复核。
