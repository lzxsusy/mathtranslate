# C-GEO-HITCHIN · Hitchin 纤维化
> 状态：**candidate（source-checked；B2 30/30 pass，r7）**。第三条概念 thread；不是发布稿，PDF/KaTeX/人工复读仍未做。
> 机器可读：`thread.json`；任务：`tasks.jsonl`；候选：`candidates.jsonl`。

## 1. 概念卡
| 项 | 内容 |
|---|---|
| 规范名 | Hitchin 纤维化 / Hitchin fibration |
| 一句话 | $T^*\mathrm{Bun}_G=\mathrm{Higgs}_G$ 到 Hitchin 底空间 $\mathrm{Hitch}_G(X)=\Gamma(X,\mathcal C_{g,\omega_X})$ 的映射；开集 $U$ 上纤维是阿贝尔簇（$\times BZ$），一般纤维的连通分支是阿贝尔簇，零纤维是全局幂零锥。 |
| 底域/群 | $X$ 光滑射影曲线，$g>1$；底本 $G$ 半单（ch02.tex:10）；E1 的 $\mathrm{GL}_n$ 是约化群情形，E8 的半单定理不能直接套到 $\mathrm{GL}_n$ |
| 几何侧 | $T^*\mathrm{Bun}_G=\mathrm{Higgs}_G=\{(P,\varphi)\}$ |
| 目标 | $\mathrm{Hitch}_G(X)=\Gamma(X,\mathcal C_{g,\omega_X})\cong\prod_i\Gamma(X,\omega_X^{\otimes d_i})$（非典范） |
| 纤维 | 按 $\gamma\in\pi_1(G)$ 分别看 $p^\gamma$：开集 $U$ 上纤维是阿贝尔簇 $A_u\times BZ$（整体纤维可能不连通）；零纤维：$\mathrm{Nilp}$；奇异纤维：紧化 Jacobian/无挠层/CP1 并 |
| 可信度 | 0.86；11 条源文已核；PDF 未逐页核 |

## 2. 证据链（11 条）
| ID | 来源 | 证据类型 | 作用 | 已知缺口 |
|---|---|---|---|---|
| E1 | `08_source_code/SY02-10_几何朗兰兹对偶是什么？/源码/chunks/ch4.tex:9-19` | **definition** | 定义：Higgs 丛、Hitchin 映射、Lagrangian 纤维化；一般纤维的每个连通分支为阿贝尔簇。 | 只写 GL_n；未给 BDH 定理的平坦性/开集/中心分类叠。 |
| E2 | `08_source_code/SY02-10_几何朗兰兹对偶是什么？/源码/chunks/ch4.tex:23-23` | **weaker** | 定义全局幂零锥为 Hitchin 零纤维，并说明 Bun 是其中一个不可约分支。 | “可约簇/一个分支”是概述；E2 原文的“one irreducible branch”是 π_1(G)=0 的简化，一般情形应按 Bun_G^γ 分别看。未给分支标记定理。 |
| E3 | `08_source_code/SY02-14_Hitchin可积系统的量子化与Hecke特征层/源码/chapters/ch02.tex:26-42` | **definition** | BDH 的规范构造：Hitch(X)=Γ(X,C_{g,ω})，p 为 Hitchin 纤维化。 | quote 只到 p 的定义；逐项扭转在同一个 26-42 段的 2.2.2（ch02.tex:28-32），不是段外信息。 |
| E4 | `08_source_code/SY02-02_规范场论中的进阶专题：Higgs 丛的数学与物理/源码/chunks/tr03b.tex:12-16` | **weaker** | 应用侧：把 0 纤维称为幂零锥/最奇异纤维，并给出矩映射与拓扑作用。 | 针对 G_C-Higgs 丛；不是对一般 G 的定理。 |
| E5 | `08_source_code/SY02-02_规范场论中的进阶专题：Higgs 丛的数学与物理/源码/chunks/tr03b.tex:21-21` | **application** | GL_n 的谱曲线刻画：一般纤维 Jac(S)，整奇异纤维紧化 Jacobian。 | 只对 GL_n；不覆盖 SO/Sp 的 Prym 情形。 |
| E6 | `08_source_code/SY01-07_几何内窥与镜像对称/源码/sections/s05a-spectral.tex:19-77` | **special_case** | 具体例子：g=1、SL2、判别式点 a=e_i 的奇异纤维不是阿贝尔簇，而是两条 CP1 之并。 | 只在 g=1、SL2、判别式点；不能外推为一般奇异纤维。 |
| E7 | `08_source_code/SY01-07_几何内窥与镜像对称/源码/sections/s05a-spectral.tex:152-158` | **boundary** | 边界：开稠子集是线丛/Prym，完整纤维还含无挠层；不能把“一般纤维”当“所有纤维”。 | SL2 情形；一般 G 的紧化需要其它模空间。 |
| E8 | `08_source_code/SY02-14_Hitchin可积系统的量子化与Hecke特征层/源码/chapters/ch02.tex:48-72` | **refinement** | BDH 定理：把 E3 的 p 细化为非空开集 U 上固有光滑、纤维连通、阿贝尔簇 × BZ；不是“比 E1 强”，E1 是 GL_n、E8 是半单 G。 | 译文/所据底本在 2.2.4(iii)(v) 与 2.2.5（ch02.tex:52,55,72）把 π_1(G) 印成 π_1(X)；按上下文应为 π_1(G)，但 pdf_checked=false，暂标“待页核”，不当作已证底本错误。 |
| E9 | `08_source_code/SY02-10_几何朗兰兹对偶是什么？/源码/chunks/ch4.tex:27-31` | **analogue** | 把 Loc 与 Higgs 分清：在 Hitchin 基的一般点处，Loc 在单参数族中退化到 Higgs；Fourier–Mukai 是 Dolbeault 侧 Higgs_G↔Higgs_Ĝ 的等价，不是 Loc↔Higgs 的等价。 | 已核 ch4.tex:27-31；[DP12] 只在 Hitchin 基的一般点处给等价；适用范围见 [Ari13, MRV19a, MRV19b]。 |
| E10 | `08_source_code/SY02-02_规范场论中的进阶专题：Higgs 丛的数学与物理/源码/chunks/tr03b.tex:56-61` | **application** | SL_n 的 Λ^nE≅O 等价于谱线丛属于 Prym；SO(2n) 的光滑 Hitchin 纤维是 Prym，不是整个 Jacobian。 | 只给 SL_n/SO(2n) 的光滑/正则情形；奇异谱曲线与一般 G 未覆盖。 |
| E11 | `08_source_code/SY02-14_Hitchin可积系统的量子化与Hecke特征层/源码/chapters/ch02.tex:12-12` | **definition** | Bun_G 按 π1(G) 分连通分支；π1(G)≠0 时不能把整个 Bun_G 当作单个分支。 | 只给连通分支；未给每个分支的不可约性。 |

### 2.1 证据之间的成对关系
| 从 | 到 | 关系 | 说明 |
|---|---|---|---|
| E1 | E3 | **analogue** | E1 是 GL_n 的概览（自述“为简单起见聚焦 GL_n”）；E3 是半单 G 的 BDH 构造。GL_n 不是半单，E1 不是 E3 的特例，只能作平行表述。 |
| E1 | E8 | **analogue** | E8 的 BDH 定理设 G 半单；E1 是 GL_n（约化）。二者是类比/不同群假设，不能直接说 E8 比 E1 强。 |
| E2 | E4 | **analogue** | E2 在一般框架命名 Nilp；E4 在 G_C-Higgs 的模空间用“幂零锥/最奇异纤维”命名同一对象。E4 不是 E2 的特例。 |
| E2 | E5 | **analogue** | E2 讲零纤维，E5 讲 GL_n 的一般纤维 Jac(S)；互补而非弱化。 |
| E5 | E6 | **analogue** | E6 是 g=1、SL2 的奇异纤维例子，不是 E5 的 GL_n 一般纤维 Jac(S) 的特例；既不能替代一般定理，也不是它的弱化。 |
| E6 | E7 | **boundary** | E6 的 CP1 并是完整纤维；E7 说明开稠部分只是线丛/Prym，完整纤维还含无挠层。 |
| E3 | E8 | **refinement** | E3 定义 p；E8 给 p 的纤维定理（G 半单）。 |
| E1 | E9 | **analogue** | E9 在 Hitchin 基的一般点处给 Loc 到 Higgs 的 Dolbeault 退化，并在纤维上由 Fourier–Mukai 给出 Higgs_G↔Higgs_Ĝ 的等价；不是 Loc↔Higgs 的等价。 |
| E5 | E10 | **analogue** | E5 是 GL_n 的 Jac(S)；E10 是 SL_n 的 Prym 条件与 SO(2n) 的 Prym，群不同，不能互相替代。 |

## 3. 真正值得教给模型的差异
1. Hitchin 映射的目标不是朴素的 H^0(X,(g*//G)⊗Ω_X)，而是 Hitch_G(X)=Γ(X,C_{g,ω_X})；非典范地 ∏_i Γ(X,ω_X^{⊗d_i})，按每个不变多项式的次数逐项扭转。
2. T^*Bun_G 是余切叠，Higgs_G 是它的模空间解释；不要把 Higgs 与 Loc 当成同一个对象。E9 说 Loc^dR_Ĝ 在单参数族中退化到 Higgs_Ĝ=T^*Bun_Ĝ，这是 Dolbeault 退化，不是相等。
3. Nilp=p^{-1}(0) 包含零截面；当 π_1(G)=0 时 Bun_G 是 Nilp 的一个不可约分支；当 π_1(G)≠0 时 Bun_G 按 Bun_G^γ 分成多个连通分支，零截面仍同构于整个 Bun_G（只是分成多个分支）；但 Bun_G≠Nilp，不能把 Bun_G 等同于整个 Nilp。E11 只给连通分支，未给每个分支的不可约性。
4. 存在非空开集 U，U 上的纤维才是阿贝尔簇（还可能是阿贝尔簇 × BZ）；奇异纤维可以是紧化 Jacobian、无挠层模空间，甚至两条 CP1 之并。
5. E1 的原话是“一般纤维的连通分支是复环面”，不能改写成“一般纤维整体是阿贝尔簇”；Pic(C_η) 可能不连通，Pic^0 才是阿贝尔簇。E8 的“纤维连通”是在非空开集 U 上、并允许 ×BZ 的附加定理。
6. E1 的目标写成 ⊕_{i=1}^n Γ(C,Ω^{⊗i})；对 GL_n，不变多项式次数是 d_i=i（i=1..n），i=1 对应 tr φ∈H^0(X,ω_X)，一般非零。不要写成 2..n（那是 SL_n/PGL_n 的次数），也不要把 i=1 项删掉。对一般 G 用 d_i 而不是 i。
7. 译文/所据底本在 2.2.4(iii)(v) 与 2.2.5 把 π_1(G) 印成 π_1(X)（ch02.tex:52,55,72）；按上下文应为 π_1(G)。因 pdf_checked=false，只能标“译文如此、待页核”，不能当作已证底本错误，也不能把 π_1(X) 教成正确陈述。
8. glc 卡共 154 张、156 个显式 `chXX.tex` 范围，分布在 16 个 chapter 文件；全部能在 SY02-33（陈麟 85 页讲义）中解析，文件与行号范围都存在（134 个主范围带 `源码/chapters/` 前缀，20 个嵌在说明文字里；2 张卡各多一个范围）。上一版把根错挂到 SY02-10，才得到 134 张 `exists=no` 的假缺陷；三张关键卡与源文内容对应，但卡文本是改写、`sources[0].quote` 全空，不能称“逐字”。真正缺口是补逐字 quote 后才能进 SFT。

## 4. 记号冲突
| 冲突 | 说明 |
|---|---|
| `$Hitch_G(X) / Hitch(X)` | Hitchin 底空间 Γ(X,C_{g,ω_X})，非典范 ≅ ∏ Γ(X,ω_X^{⊗d_i})。 |
| `$p / h / Hitch` | Hitchin 映射 p:T^*Bun_G→Hitch(X)；有的作者写 h。本文统一用 p，引用原文时保留 h。 |
| `$A_G / cA_G` | 不同作者对 Hitchin 底的记号；不要与阿贝尔簇 A_u 混淆。 |
| `$C_{g,ω_X}` | Chevalley 商 C_g=Spec(Sym g)^G 的 ω_X-扭；不是 g*//G 整体张量 Ω_X。 |
| `$Nilp` | 全局幂零锥 p^{-1}(0)；不是李代数幂零锥 N_{g*}，也不是 Bun_G。 |
| `$Loc / Loc^dR` | 局部系统/平坦联络的模空间；在单参数族中退化到 Higgs，不是 Higgs 本身。 |
| `$Prym$` | 谱曲线上范数平凡的线丛群；SL_n 用 `Prym(S,Σ)`，SO(2n) 的光滑纤维用 `Prym(\hat S,\hat S/\hat\sigma)`，不等于 Jac(S)。 |

## 5. 任务样本（10 条，均为 candidate）
| ID | 类型 | 任务 | 难度 |
|---|---|---|---|
| T01 | state_theorem | 仅据 E1/E3 写出 Hitchin 映射的完整定义：定义域、目标、映射公式、纤维的几何意义。不要引用 E8/E2；E8 的开集细化和 E2 的零纤维留给后面的题。 | medium |
| T02 | compare_statements | 比较 E1 的概览陈述与 E8 的 BDH 定理：E8 多说了什么？哪些条件在 E1 中被省略？ | hard |
| T03 | explain_mechanism | 为什么 Nilp=p^{-1}(0) 包含 Bun_G 作为零截面，但 Nilp≠Bun_G？请用 Higgs 场 φ 的取值和分支数解释。 | medium |
| T04 | boundary | 判断：“Hitchin 纤维化的所有纤维都是阿贝尔簇。”给出反例与精确定理。 | hard |
| T05 | explain_mechanism | 用 E6 的 SL2、g=1 例子解释：为什么 Hitchin 纤维会退化成两条 CP1 之并？谱曲线 D 与正规化 D' 各是什么？ | hard |
| T06 | explain_mechanism | 对 SL_n/SO(2n) 的 Hitchin 纤维，为什么出现 Prym 而不是 Jac？用 E5/E10 的谱曲线与行列式条件解释。 | hard |
| T07 | notation_repair | 修正这句话：“Hitchin 底空间是 H^0(X,(g*//G)⊗Ω_X)。”给出正确写法并解释为什么不能整体张量 Ω_X。 | medium |
| T08 | error_detection | 找出并修正下列三句中的错误：(a) “Nilp=Bun_G” (b) “所有 Hitchin 纤维都是阿贝尔簇” (c) “Hitchin 底空间就是 H^0(g*//G⊗Ω_X)”。 | hard |
| T09 | cross_source_synthesis | 把 E3 的一般 G 定义、E1 的 GL_n 概览、E5 的 GL_n 谱曲线、E6 的 SL2 奇异纤维放在一起：哪些是定理，哪些是例子，哪些不能外推？ | hard |
| T11 | boundary | 判断：“Higgs_G 就是 Loc_G。”用 E9 和 E1/E3 说明二者的关系；如果只说“退化”而不说方向，会错在哪里？ | hard |

## 6. 验收状态
- [x] 11 条源文逐条对到实际文件/行号；E1-E11 的 anchor 无 `chapters/ch11-14` 这种不存在的文件。glc 卡另做 SY02-33 审计（见 §7），154/154 可解析。
- [x] 任务均绑定 evidence_id；关键 claim 均有 source_refs；标准推论（如 Pic^0 是阿贝尔簇、d_i=i）另行标注为解释，不冒充 quote。
- [ ] PDF 页码逐页核（E1-E11 均未做；π_1 误印只标“待页核”）。
- [ ] KaTeX 渲染全部公式。
- [x] AI 读者：B0 28/30（受限 E1/E3）；B2 第七评 30/30（全文）；见 `B2_FINAL.md`。
- [ ] Owner/人工复读。

## 7. 卡级 provenance（修正：按 SY02-33）

- 154 张 glc 卡共 156 个显式 `chXX.tex` 范围，分布在 16 个 chapter 文件；全部能在 `SY02-33_几何Langlands理论导论（陈麟）_中文译注校订版/源码/chapters/` 解析，156 个文件/行号范围都存在（134 个主范围带 `源码/chapters/` 前缀，20 个嵌在说明文字里；2 张卡各多一个范围）。
- 三张关键卡与源文**内容对应**，但不是逐字：
  - `GL.C.glc.hitchin-fibration` → `ch11.tex:101-113`（101-106 给 `A_G`/`h`/`Nilp=h^{-1}(0)`；110-112 的 transnote 讲逐项扭转）；
  - `GL.C.glc.hitchin-base` → `ch14.tex:3-8`（`c_{\check G}`、`c_{\check G,\Omega}≅⊕Ω^{d_i+1}`、`Hitch_{\check G}=Γ(X,c_{\check G,\Omega})`）；
  - `GL.C.glc.global-nilpotent-cone` → `ch13.tex:88-104`（`Nilp=h^{-1}(0)`、`Nilp_irreg`、微局部定理）。
  卡 `definition.text` 是改写（如把“若……”改成“设……”，把独立 display 合并为“置……与……”），且 `sources[0].quote` 全空，不能称“逐字吻合”。
- 上一版把 glc 卡误挂到 SY02-10（Ben-Zvi，只有 `chunks/ch0-6.tex`），才得出“134 张全死”的结论；该结论已撤回。`CARD_ANCHOR_AUDIT.tsv` 已按 SY02-33 重跑，`exists`/`range_ok` 全 yes。
- 真正缺口：154 张卡的 `sources[0].quote` 全为空。anchor 有效只证明位置存在，不证明逐字 quote；补 quote 前标 `anchor_valid_quote_missing`，不进 SFT/评测 gold。
- 20 张说明性 anchor 需规范化为 `源码/chapters/chXX.tex:start-end`；重导后 `exists=no` 必须为 0。
