# SY02-79（GLC V《重数一定理》）W4 语义审校报告

- 审校人：w4-glc5（五窗口校队 W4）
- 日期：2026-12-02
- 工程：`08_source_code/SY02-79_几何Langlands猜想V_重数一定理`
- 范围：源文 `工程文件/work/source_sections/ch01–ch10.tex` 对译文 `源码/chunks/ch01–ch10.tex`，全 10 节逐段
- 产出：`analysis/audit_windows/SY02-79_W4.tsv`（10 行问题记录）
- 未改动任何 `.tex`，未提交 git

## 1. 总览

| 指标 | 数值 |
|---|---|
| 覆盖节 | 10 / 10 |
| 对照段数（段落块对齐） | 1497 |
| A（数学/逻辑错） | 0 |
| B（术语/指代/句法致歧义） | 5 |
| C（文字/标点/可读性） | 5 |
| status = open | 7 |
| status = hold（原文笔误，需上游裁决） | 3 |
| 未完成节 | 0 |

结论：译文总体质量高，未发现数学命题被译反或公式被改写的 A 类错误。问题集中在两处主定理表述的句法（ch01，2 条 B）、一处技术术语（ch06 homology，B）、一处术语误译（ch09 spherical，B），其余为标点/赘语与原文笔误照录。

## 2. 每节段数与问题分布

| 节 | 内容 | 对照段数 | A | B | C | 备注 |
|---|---|---|---|---|---|---|
| ch01 | 引言 | 211 | 0 | 2 | 1 | 主定理表述 2 条 B |
| ch02 | 前述结果小结 | 61 | 0 | 0 | 0 | 按正式标准重审，无问题 |
| ch03 | 归约到殆单且单连通 | 194 | 0 | 0 | 1 | 1 条 hold（原文公式笔误） |
| ch04 | 低亏格情形 | 36 | 0 | 0 | 1 | 介词「对」致句无谓语 |
| ch05 | 基本群的计算 | 96 | 0 | 0 | 0 | — |
| ch06 | 证明的核心 | 135 | 0 | 1 | 0 | homology→「上同调」 |
| ch07 | 真空 Poincaré 对象 | 82 | 0 | 0 | 0 | — |
| ch08 | Bun_G 的几何 | 138 | 0 | 0 | 1 | Jacobson–Morosov 人名 |
| ch09 | 自守范畴的 2-Fourier-Mukai 变换 | 469 | 0 | 2 | 1 | 术语「（球）」；2 条 hold（原文笔误） |
| ch10 | （半）稳定性回顾 + 参考文献 | 75 | 0 | 0 | 0 | 书目按原文照录，正确 |
| **合计** | | **1497** | **0** | **5** | **5** | hold 3 |

## 3. 全书最严重 3 条

1. **ch01.tex:155-158（B）** 主定理的「存在唯一」被弱化为「唯一」。
   原文 *there is a unique (up to tensoring with a vector space) Hecke eigensheaf for each such σ*；译文「对每个这样的 σ，Hecke 特征层**唯一**（至多差与一个向量空间作张量）」，漏掉 there is，且中文句无谓语，命题从「存在唯一」降为「唯一」。这是 GLC 主定理在引言的表述，影响最大。
2. **ch01.tex:355-357（B）** 限定从句错位。
   原文 *sends the direct summand … on which the action of Z_G … is given by α to the direct summand … supported on LS^{irred}_{cG,α}*；译文把 on which 从句拆到句末冒号后，先出现的「这样一个直和项」无先行词，读者会把「作用为 α」误挂到靶直和项。
3. **ch06.tex:458-459（B）** homology 译作「上同调」。
   原文 *the fiber of CA_G at σ is isomorphic to the homology of the space of generic oper structures on σ*（GLC4, Thm 3.1.5）；译文作「…的上同调」。同一构造在 ch01.tex:545-546 译作「…的同调」，前后不一致且改变所指。

（第 4 严重：ch09.tex:1595 spherical 译作「（球）」，见 §5。）

## 4. 分节要点

### ch01 引言（211 段，2B+1C）
- B 两条见 §3。C 一条：:369-371「完全在几何侧陈述，即用…谱作用来陈述」同句两「陈述」，改「表述」。
- 已核：重数一问题的三种说法（「重数一定理」:165、「重数一问题」:211、「重数一陈述」:648）用法一致；Ramanujan 猜想、Eisenstein 级数、Whittaker 系数、tempered 处均与 GLC II/III 口径一致（Whittaker/Eisenstein 保留拉丁，Ramanujan 仅见书目题名）；`\sssec{}` 空标题后的段落均有译文；「轨迹」(locus)、「紧合」(proper) 属本库约定，未报。
- 原文笔误（译文处理正确）：source_sections/ch01.tex:331-332 *needs to me modified*（应为 be）、:401 *In turns out*（应为 It）、:746-748 *during which which*（衍字）。

### ch02 前述结果小结（61 段，0 条）
按正式标准重审（此前仅有非正式试译审校）：\conjref{c:GLC} 与单位映射等价、QCoh-线性单子 BL∘BL^L 与结合代数 CA_G、满子范畴 QCoh(LS_cG)_red=ker(ȷ*)、右伴随 ǐ^!≃Fib(Id→ȷ_*ȷ*)、GLC3 主定理同构、(e:AG initial)⇔(e:AG irred)、CA_{G,irred} 为向量丛/典范形如 oblv^l(CF)——逐段与原文一致，无 A/B/C。8 个空 `\sssec{}` 后的段落全部已译。

### ch03 归约到殆单且单连通（194 段，1C-hold）
- hold：:142-148 原文公式 (e:phi! Bun) 的靶写作 Bun_{G_2}，同段 φ:Bun_{G_1}→Bun_{G_2}，故应为 Bun_{G_1}；译文忠实照录，读者对照上下文会困惑。已记 source_errata，等上游勘误。
- 已核：Paschke 式论证、coInd（余诱导）、朴素几何 Satake、eventual coconnectivity、外圈/左侧交换方块均无误；空 `\sssec{}` 全译。
- 原文另有两处小笔误（译文正确）：source_sections/ch03.tex:95 *sufficient show*（缺 to）、:427 *this is particular case*（缺 a）。

### ch04 低亏格情形（36 段，1C）
- C：:85-86「因此，**对** $(g_1,g_2)$ 含于…紧形式 K 中」多介词「对」，句无谓语中心。
- 已核：PGL_n 情形与 [BKS] 脚注、亏格 1 无不可约局部系统、Aut_σ 的 Lie 代数为零⇒Z 有限、含于紧形式⇒G≃PGL_n。

### ch05 基本群的计算（96 段，0 条）
- 已核：π_0/π_1 与 Ge_Γ 2-叠、Verdier 对偶与 (e:gerbe pairing)、沿第一因子 looping 得 (e:truncated pairing)、L_P 的三种化身、τ_{≤1} 截断同构、Bun^stbl/LS^stbl 稠密性与余维、DM 光滑性、π_1 映射复合为同构。
- 原文笔误（译者已加 zhnote）：*the same character* 应为 symbol；deg(σ_P) 下标与 σ_P̄ 不一致；另 *denoted*（应为 denotes）、缺 *to denote*，译文按正确语义处理。

### ch06 证明的核心（135 段，1B）
- B 见 §3。已核：中心作用与按 (Z_G)^∨ 分解、t:Hecke Z 0/1、真空 Poincaré 对象 t:end Poincar vac a/a'/b/b'、t:LS CM/p:compl 2、CA_{G,irred} 结构、GLC 证明 Step 0–4（n_{P,α}∈{0,1}、ǐ^!(O) 次数≥2）。
- 原文笔误（译文正确）：*lines bundles*、*cohomological degres*（两处）；t:end Poincar vac b 中 P∈Dmod_{1/2}(Bun_G) 应为 Bun_{Z_G}（译者已加 zhnote）。

### ch07 真空 Poincaré 对象（82 段，0 条）
已核：沿 p 的 !-直像与 (e:factor p)、Bun_{N,ρ(ω_X)} 的闭浸入与 B(Z_G) 作用、χ^{glob,i}/χ^{glob,I} 区分、笛卡儿方图 (e:res diag)、torsor 塔、*-扩张与收缩原理、Kummer 层与 Gauss 和、Fourier 变换的不可约反常层论证、Bun_T 与 B(T) 中两点不相交。空 `\sssec{}` 全译。

### ch08 Bun_G 的几何（138 段，1C）
- C：:356「Jacobson–Morosov 理论」——人名标准作 Morozov（Морозов），本库 SY05-11 已作「Morozov–Jacobson 定理」；系原文拼写，译文照录，已记 source_errata。
- 已核：z-扩张（Kottwitz）、π_1(G)≃ker(T_0→T_1)、Bun_{G'}→Bun_{T_1} 纤维连通单连通、p:compl 1/2、l:LS P estim 及证明、Verdier 对偶障碍、p:conn on stable bundles（Serre 对偶、Jacobi–Morozov 幂零论证、Atiyah 类）。

### ch09 自守范畴的 2-Fourier-Mukai 变换（469 段，2B+1C）
- B-1（:1595）：spherical 译作「（球）」。原文 *(spherical) automorphic category* 指球面自守范畴；「（球）」只能读作「球体」，既非术语也不可解；本库 glossary（第 52 行）spherical→球面。同句 :1618「\emph{metaplectic}（球）自守范畴」及该句译者注重复同一译法，应一并改为「（球面）」。
- B-2（:208-209，hold）：定义式 $\ul\bC_2:=\on{2-FM}(\bC_2)$ 自指，应为 $\ul\bC_1$；由 (e:fiber FM gen) 可反推。原文笔误，译文照录。
- C（:234-237，hold）：公式用 $\CA_2$ 而定义 $\CA$，记号不一致；公式末多「.,」会印出。原文笔误，译文照录。
- 已核：2-FM 定义与 gerbe 扭、有限群例与 l:invol/l:FM adj、Verdier 配对 (t:Verdier FM) 及其分裂、e:fib glob sect 1/2 与 l:sgrp、e:insert 1、Fourier–Mukai 例；主要定理 t:FM L、c:FM L、p:key local 及其 (a)(b) 证明、非纯内形式 GLC（c:twisted BunG/c:twisted GLC 1/2）与算术变体。空 `\sssec{}`（本节最多）全译。
- 其他原文笔误（译文正确或已加注，不单列行）：*ambidexterous*、*wity*、*we an consider*、*to be denote*、*and and be considered*；PAIR 434 原文 *we can associate a / gives rise to* 残句，译文合并为通顺句。

### ch10 （半）稳定性回顾 + 参考文献（75 段，0 条）
- 已核：根数据记号、2ρ_P 定义与 ⟨2ρ_P,α_i⟩=0、定义 (半)稳定、GL_n 还原、p:semistab (a)(b)(c) 及证明（eq:rho_p）。
- 书目 34 条与原文逐字一致（题名不译，正确）；原文书目排印问题（*Almos commuting*、*J. Faegerman*、*A. V. Smigla*）按「不改原文」保留，此处仅记录。

## 5. 引用语义专项（抽查 6 条 ≥ 5）

| 位置 | 原文 | 译文 | 结论 |
|---|---|---|---|
| ch02.tex:21 | see [Theorem 16.1.2]{GLC3} | 见 [Theorem 16.1.2]{GLC3} | 一致 |
| ch06.tex:458 | according to [Theorem 3.1.5]{GLC4} | 回忆按 [Theorem 3.1.5]{GLC4} | 一致 |
| ch09.tex:885 | See [Prop. C.1.7]{GLC4} for a general result… | 涵盖这些陈述的一般结果见 [Prop. C.1.7]{GLC4} | 一致 |
| ch09.tex:1315 | going back to [BD] and proved in [Sects. 15-16]{GLC2} | 可追溯到 [BD]，并在 [Sects. 15-16]{GLC2} 中证明 | 一致 |
| ch10.tex:33 | (cf. [Ra]) | （参看 [Ra]） | 一致 |
| ch10.tex:110 | (see loc. cit. Lemma 7.3.2) | （见 loc. cit. 引理 7.3.2） | 一致 |

未发现把 see/参看 改写成「文献[N]证明了…」的情形；`\cite` 一律保留键名。译者 `\zhnote` 内新增的 `\eqref`/`\cite` 均在注释内，不影响正文引用图。

## 6. 术语与专项核查

- **multiplicity one = 重数一定理**：ch01 统一（「重数一定理」:165；「重数一问题」:211、:290；「重数一陈述」:648），与 GLC II/III 口径一致，无「重数性」「重数为一」等异文。
- **谱球面 / 球面范畴**：全文无「谱球面」字样；`\Sph`、`\Sph_G`、`\Sph_\cG^{\on{spec}}` 一律保留记号，未与「球面范畴」混译。唯一相关缺陷是 ch09「（球）」（已报 B）。
- **Ramanujan / Eisenstein / Whittaker / tempered / square-integrable**：Ramanujan 仅见于书目题名（保留原文）；Eisenstein、Whittaker 保留拉丁；tempered 仅出现在 ch10 一行被注释掉的源码内（无译文）；square-integrable 全书未出现。均与 GLC II/III 处理一致。
- **空 `\sssec{}`**：逐节核对（ch02 8 处、ch03 多处、ch05 多处、ch07 多处、ch09 最多），空标题后的段落全部有译文，未发现跳过。
- **locus→「轨迹」、proper→「紧合/真」**：本库约定（SY02-77 同），未报。

## 7. 方法与边界

- L0 机器预检：`tools/gl_audit.py --pid SY02-79` 报 label 多重集各节全等、无未定义引用、无漏引；cite/ref「译文多出」全部落在译者 `\zhnote` 内（ch02、ch05、ch06、ch07、ch10 及 ch03 的 `\cite{Ga3}`），非缺陷；ch03 的 env_mismatch 是源码注释内含 `\begin` 造成的计数假象，去注释后 begin/end 名集与原文全等。
- 逐段对照：自写 DP 对齐（按空行切块、去纯注释块，数学式/英文词/数字相似度 + 跳跃罚）生成 1497 对，再人工逐块读原文与译文；ch09 分三段、ch06 分两段读完。
- 未编译 PDF；未对公式做机器符号比对（公式均逐字目视核对）。原文笔误一律照录并记 `source_errata`，未改 `.tex`。

## 8. 建议

1. ch01 两条 B 与 ch06、ch09 的 B 建议在下一轮统稿直接采纳（fix 列已给可替换句）。
2. 3 条 hold 待上游对 ch03 (e:phi! Bun)、ch09 :208、:234-237 的勘误确认；确认后按 fix 列改写。
3. ch09「（球）」属术语性错误，建议同步检查 GLC 系列其他卷是否也有「（球）自守范畴」写法。
4. ch04 与 ch08 的 C 类可随统稿顺带修。
