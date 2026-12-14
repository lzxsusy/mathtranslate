# Fourier–Deligne 变换与 Fourier 塔

> thread: `C-GEO-FOURIER-DELIGNE` · 状态: candidate · 源: 陈麟 GLC 讲义 ch05

## 1. 一句话
Fourier–Deligne 变换 $\mathsf F_{V/S}$ 把秩 $r$ 向量丛 $V\to S$ 上的构造层送到对偶丛 $V^\vee$ 上，核为配对拉回的 Artin–Schreier 层；取归一化 $[r](r/2)$ 后 $\mathsf F$ 自对偶，并对反常 $t$-结构 $t$-正合（$t$-正合为 KL85 定理、依赖核消没，不是归一化的形式推论）。GLC 用它把 $\Aut_E^{\prime}$ 写成洁净延拓的 Fourier 变换，并用 Fourier 塔逐层处理 $\GL_n$。

## 2. 核心陈述
$\mathsf F_{V/S}(\cK)=p^\vee_!(p^*\cK\otimes\langle-,-\rangle^*\cL_\psi)[r](r/2)$ 对反常 $t$-结构 $t$-正合（KL85 定理）；在 GLC 的 $\Coh_1$ 开子叠上 $\Aut_E'\simeq\mathsf F(j_!q^*\cL_E)$，一般 $\GL_n$ 需用 Fourier 塔 $F_{k+1}=\mathsf F(j_{k,!}F_k)|_{\Coh_{k+1}'}$ 逐层构造。

## 3. 定义与对象
- $V\to S$：秩 $r$ 向量丛；$V^\vee$ 对偶；配对 $\langle-,-\rangle:V\times_S V^\vee\to\A^1$。
- 核：$\langle-,-\rangle^*\cL_\psi$，其中 $\cL_\psi$ 是 $\Ga$ 上的 Artin–Schreier 层。
- 变换：$\cK\in D_c^b(V)$，
  $$\mathsf F_{V/S}(\cK):=p^\vee_!(p^*\cK\otimes\langle-,-\rangle^*\cL_\psi)[r](r/2).$$
- $[r]$：移位；$(r/2)$：Tate 扭转。$r/2$ 可为半整数，系数域须含 $\sqrt q$；取 $\Qell$（它是 $\overline{\Q}_\ell$ 的宏，含 $\sqrt q$）。
- $D_c^b(V)$：$V$ 上有界构造层的导出范畴；$p,p^\vee$ 是 $V\times_S V^\vee$ 的两个投影。
- 系数：$\overline{\Q}_\ell$ 含 $\sqrt q$；反常 $t$-结构取 BBD 的 perverse heart；$[r]$ 是 cohomological shift，$(r/2)$ 是 Tate twist。
- GLC 侧：$E$ 是 $X$ 上秩 $n$ 的局部系统；$\cL_E\in\Perv(\Tor)$（源文 ch05:4），不是线丛。$\Aut_E^{\prime,d}$ 由相对归一化 $[\dim_{\mathrm{rel}}](\dim_{\mathrm{rel}}/2)$ 定义（源文 ch05:13-15），$\Aut_E^{\prime}$ 是 Whittaker 归一化的自守层。$q:\Coh_1'\to\Tor$ 是商映射；$j:\Coh_1'\hookrightarrow\Coh_1^+$ 是开浸入。$\Bun_k\subset\Coh_k^+$ 是 $s=0$ 的截面，$C_k$ 是比 $\Bun_k$ 大的开子叠；$j_k:\Coh_k'\hookrightarrow\Coh_k^+$ 的紧支撑延拓保留挠余核缺陷层。
- 归一化次数：按源文定义 $\operatorname{ndeg}(M_k^{\mathrm{tf}}):=\deg(M_k^{\mathrm{tf}})-\deg(\cO_X\oplus\Omega_X\oplus\cdots\oplus\Omega_X^{k-1})$，不是 $\deg/\operatorname{rk}$；$M_k^{\mathrm{tf}}$ 是 $M_k$ 的无挠商。$n=\operatorname{rk}E$、$k$ 为层级、$g=g(X)$。
- 开子叠：$j:\Coh_1'\hookrightarrow\Coh_1^+$，$q:\Coh_1'\to\Tor$ 为商映射；$\Coh_k^+$ 参数化 $(M_k,s:\Omega_X^{k-1}\to M_k)$，$\Coh_k'$ 是 $s$ 在一般点单射的开轨迹。

## 4. 机制
1. **Verdier 对偶**：$p^\vee_!$ 与 $p^\vee_*$ 经 Verdier 对偶只差一个移位和 Tate 扭转；$[r](r/2)$ 恰好抵消该差，使 $\mathsf F$ 自对偶；**但 $t$-正合不是由归一化自动推出**，它依赖核的消没定理（见 §4.1）。源文把两件事压成一句，这里拆开。
2. **为什么能用于 GLC**：在 $\Coh_1$ 的开子叠上，Whittaker 配对把 $\Aut_E'$ 识别为 $\mathsf F(j_!q^*\cL_E)$；难点从“紧支撑推前是否保反常性”转成“$j_!q^*\cL_E$ 是否洁净”。
3. **Fourier 塔**：$F_1=q_1^*\cL_E$，$F_{k+1}=\mathsf F(j_{k,!}F_k)|_{\Coh_{k+1}'}$；最终 $F_n|_{\Bun_n'}=\Aut_E'$ 的 Fourier 描述。源文称此为“朴素地置”（§5.5“$\GL_n$ 的朴素迭代”），其成立依赖后文洁净性。
4. **$C_k$ 条件**：源文只给两个条件：$\Ext^1(\Omega_X^{k-1},M_k)=0$ 与 $\operatorname{ndeg}(M_k^{\mathrm{tf}})>nk(2g-2)$。讲义没有解释“为什么恰是这两个条件”；本 thread 不替它补机制。可直接核的是：第一条件使 $\Coh_k^+\to\Coh_k$ 的纤维为向量丛（源文 ch05:90-95），第二条件是后文消失定理的输入；更深机制待核 KL85/DF19（外部文献，本仓未核）。

### 4.1 归一化与 $t$-正合：哪些是定理，哪些是归一化
**定理（Laumon/KL85，本 thread 引用）**：对 $K\in D_c^b(V)$，$\mathsf F_{V/S}(K)\in D_c^b(V^\vee)$；若 $K$ 在反常 $t$-结构的心内，则 $\mathsf F_{V/S}(K)$ 也在心内。等价地，$\mathsf F_{V/S}$ 对反常 $t$-结构 $t$-正合。

Verdier 对偶的准确形式是 $D(p^\vee_!K)\simeq p^\vee_*D(K)[2r](r)$；归一化 $[r](r/2)$ 是它的平方根，取后 $\mathsf F$ 自对偶，左、右 $t$-正合可互转。**但 $t$-正合不是由这个归一化自动推出**：它是 KL85 的定理，证明依赖核 $\langle-,-\rangle^*\cL_\psi$ 的消没（Laumon），不是“移位把振幅区间压成一点”。本 thread 不复述该证明，只把它标为外部依赖。

可复核的骨架只有三步：
1. 基例 $V=\A^1$：直接算 $\mathsf F(\delta_0)$（§4.2）；
2. 乘性：$\mathsf F_{V\oplus W}\cong\mathsf F_V\boxtimes\mathsf F_W$，把向量丛约到线丛；
3. 线丛情形用 Laumon 消没定理得 $t$-正合，再用自对偶合并左/右。

第 3 步是定理引用，不是本文能自证的计算；把它写成“移位压振幅”会算错，故删去。
### 4.2 局部模型
取 $V=\A^1$、$r=1$、$S=\operatorname{Spec}k$，核为 $\cL_\psi$ 在 $\A^1\times\A^1$ 上的拉回。$\mathsf F(\delta_0)$ 可直接算：$p^*\delta_0=i'_*\overline{\Q}_\ell$，其中 $i':\{0\}\times V^\vee\hookrightarrow V\times V^\vee$；核拉回到该支撑上为 $\cL_\psi(\langle0,-\rangle)=\overline{\Q}_\ell$，故
$$\mathsf F(\delta_0)=p^\vee_!i'_*\overline{\Q}_\ell[r](r/2)=\overline{\Q}_\ell[r](r/2)=\mathrm{IC}(V^\vee).$$
这是常数反常层（$r=1$ 时为 $\overline{\Q}_\ell[1](1/2)$），不是 $\overline{\Q}_\ell(1/2)$（后者丢了 $[1]$ 移位）。$r>1$ 时同理得到 $\overline{\Q}_\ell[r](r/2)$：核在 $x=0$ 处平凡，$p^\vee_!$ 不产生额外上同调。这个模型只验证归一化的 shift/twist，不验证 $t$-正合性；$t$-正合仍靠 §4.1 的定理。
## 5. 差异与边界
- $\mathsf F_{V/S}$ 是单个向量丛上的变换；Fourier 塔 $F_k$ 是沿 $\Coh_k$ 的逐层迭代。
- $t$-正合不等于保单对象；保单对象还需 $\mathsf F$ 是范畴等价（KL85/Juteau）并排除平移。
- $[r](r/2)$ 的 $[r]$ 是移位、$(r/2)$ 是 Tate 扭转；它是 Verdier 差 $[2r](r)$ 的平方根，使 $\mathsf F$ 自对偶；$t$-正合另由核消没定理给出。

- 译注（transnote）E2 末句“t-正合函子把单对象送到单对象”是错的：t-正合不保简单性；F 保单反常层依赖它是范畴等价（KL85/Juteau）并排除平移。
- $[r](r/2)$ 中 $r/2$ 可半整数，系数域需含 $\sqrt q$；取 $\overline{\Q}_\ell$。
- “洁净延拓”$j_!=j_{!*}=j_*$ 是本章主线的关键假设；未证前不能把 $j_!q^*\cL_E$ 当单层。
- Fourier 塔的中间开子叠 $C_k$ 必须比 $\Bun_k$ 大；只限制到 $\Bun_k$ 会漏掉挠余核缺陷层。$F_1=q_1^*\cL_E$ 只是基例；$F_{k+1}$ 的 $j_{k,!}$ 依赖 $C_k$ 的选取。
- 本 thread 没有覆盖所有中间层 $C_k$ 的最终定义（源文 ch05:88-98 只给条件）；$F_n|_{\Bun_n'}=\Aut_E'$ 的完整拼接仍需源文后续章节。

## 6. 证据表
| 证据 | 源 | 页 | 关系 | 作用 |
|---|---|---|---|---|
| E1 | `ch05.tex:27-30` | 33 | definition | 定义 F_{V/S}、归一化 [r](r/2) 与 t-正合性；全 thread 的对象。 |
| E2 | `ch05.tex:31-33` | 33 | conflict | 源文对归一化的解释；前半句把 t-正合归因于归一化、末句由 t-正合误推保单，是本 thread 的待纠错点。 |
| E3 | `ch05.tex:50-52` | 34 | application | 把 Aut'_E 识别为洁净延拓的 Fourier 变换；这是 Fourier 工具用于 GLC 的入口。 |
| E4 | `ch05.tex:76-82` | 34 | route | Fourier 塔的递归构造；说明为什么单个 F 不够、要逐层迭代，并给 $F_n\|_{\Bun'_n}$。 |
| E6 | `ch05.tex:37-39` | 33 | definition | $\Coh_1^+,\Coh'_1$ 与 $q:\Coh'_1\to\Tor$（$s$ 的挠余核商映射）的定义。 |
| E7 | `ch05.tex:47-48` | 33 | mechanism | Whittaker 映射即配对，是 $\Aut'_E$ 的 Fourier 识别来源。 |
| E8 | `ch05.tex:84-84` | 34 | boundary | 全部限制到 $\Bun_k$ 只能看到中间商为向量丛的部分。 |
| E5 | `ch05.tex:88-98` | 35 | boundary | C_k 的两个条件与归一化次数；说明 Fourier 塔在什么开子叠上成立。 |
| E9 | `ch05.tex:86-86` | 35 | boundary | 漏掉具挠余核的缺陷层；$C_k$ 必须比 $\Bun_k$ 大。 |
| E10 | `ch05.tex:43-45` | 33 | refinement | 开子叠（$\Ext^1(\cO_X,L)=0$）上 $\Coh_1^+\to\Coh_1$ 为向量丛；必须用 $\Coh_1^+$ 而非 $\Coh'_1$。 |
| E11 | `ch05.tex:13-15` | 32 | definition | $\cL_\psi$ 为 $\Ga$ 上 Artin–Schreier 层；方括号/圆括号表示相对移位与 Tate 扭转。 |

## 7. 任务
| 任务 | 类型 | 证据 | 要求 |
|---|---|---|---|
| T01 | state_theorem | E1,E2,E11 | 写出 Fourier–Deligne 变换 F_{V/S} 的定义、核与归一化，并说明 [r](r/2) 中两项各自的作用。 |
| T02 | explain_mechanism | E1,E2 | 归一化 [r](r/2) 与 t-正合各自依赖什么？为什么不能把 t-正合简单归因于归一化？ |
| T03 | evaluate_argument | E2 | 源文 transnote 说“t-正合函子把单对象送到单对象（可能带平移）”。这句话对吗？若不对，F 保持单反常层还需要什么？ |
| T04 | explain_mechanism | E3,E6,E7,E10 | 为什么 $\Aut'_E$ 可以写成 $\mathsf F(j_!q^*\cL_E)$？$j$、$q$ 各是什么？该等式在哪个开子叠上成立？ |
| T05 | compare_statements | E1,E4 | 单个 F_{V/S} 与 Fourier 塔 F_k 是什么关系？为什么不能只做一次 Fourier 变换？ |
| T06 | explain_mechanism | E5 | C_k 的两个条件与 ndeg 的源文定义是什么？源文对下界 nk(2g-2) 解释到什么程度？ |
| T07 | cross_source_synthesis | E3 | Fourier 描述与洁净延拓假设 $j_!=j_{!*}=j_*$ 如何配合？在洁净性成立时为什么 $\Aut'_E$ 不可约？ |
| T08 | boundary | E8,E9 | 为什么不能把所有中间 C_k 都限制到 Bun_k？只限制到 Bun_k 会漏掉哪类层？ |

## 8. 质量与缺口
- 状态：candidate；B2 第三轮待评（未做 B0，本 thread 放行依据是 full-thread B2）。
- `pdf_checked=false`、`human_reviewed=false`；11/11 quote 为源文连续逐字并用脚本回放（E1 27-30、E2 31-33、E3 50-52、E4 76-82、E5 88-98、E6 37-39、E7 47-48、E8 84、E9 86、E10 43-45、E11 13-15），页号按 `\srcpage` 标记（首行注释含第 32 页）重算。
- B2 第一轮（3 独立读者）FAIL：R1 23.25/30 1HF、R2 25.25/30 1HF、R3 0/30 1HF；根因是 thread.json 旧任务块与 EP 超 refs。已修。
- B2 第二轮（R1B/R2B）：R1B 26.5/30、0 HF（9 M）；R2B 25.5/30、0 HF（M1–M11）。阻断项（T04 EP 超 refs、THREAD §7 不同步、E6/E7 role 转义、theorem 缺限制、T01 记号证据）已修，待第三轮复评。
- 待核：$[r](r/2)$ 的 t-正合性证明在 KL85 §2（本讲义只述）；Fourier 塔的 $C_k$ 最终定义在 ch05:88-98，尚未覆盖所有中间层。
- **译注错误**：E2 末句“t-正合函子把单对象送到单对象”过强；t-正合不保简单性。正确说法是：$\mathsf F$ 是范畴等价（KL85；Juteau Cor. 5.2.4，外部文献，本仓未核）且 t-正合，才保单反常层并排除平移。

## 9. 变更记录
- 初版：5 证据（E1-E5）/ 8 任务；E2 标为 warning；E3 应用、E4 塔、E5 条件。
- 2026-12-10 B2 r1（3 独立读者）：FAIL（R1 23.25/30 1HF、R2 25.25/30 1HF、R3 0/30 1HF；根因 thread.json 旧任务块 + EP 超 refs）。
- 2026-12-10 r2：E2/E3/E4/E5 改为源文连续逐字（E2 31-33、E3 50-52、E4 76-82、E5 88-98）；任务 `question`→`prompt` 并补 `concept_id`/`difficulty`/`ai_reader_required`；T02 期望点纠正为「t-正合不是归一化的自动推论」。
- 2026-12-10 r2 复评（R2B）：25.5/30、0 HF，M1/M2 发布阻断。
- 2026-12-10 r2 修复：thread.json/tasks.jsonl/THREAD 任务同步；E4 扩到 76-82，新增 E6–E9；重写 8 题 EP 落在 refs 内；§1/definition_zh 改为“t-正合是 KL85 定理、非归一化推论”；§3 行号 ch05:4 / ch05:13-15 并补相对归一化；补概念卡 distinctions 与开子叠前提。
- 2026-12-11 r3：新增 E10（ch05:43-45 开子叠与 $\Coh_1^+$ 选择）；T04 refs/EP 同步；THREAD §7 的 T04/T07 与 §9 同步；§3 改回“局部系统”；E2.role/§6 E2 行改为两处问题；§4.2 记号、DF19/Juteau 外部标注、“朴素地置”限定、§4.4→§4 第 4 点、概念卡行号 13-15 一并修正。
- 2026-12-11 r4：新增 E11（ch05:13-15，Artin–Schreier 层与移位/扭转记号）；修复 E6/E7 role 的 TAB 转义事故；theorem 字段补开子叠限制；T01 refs 补 E11；T03/T07 外部依赖标注；§7 T01 同步。
