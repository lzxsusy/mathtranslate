# chunk_09–chunk_16 审校报告（verify_v2）

审校员：fk-v2　　日期：2026-12-09　　性质：只读抽检 + 重跑对照（未改动任何 tex/png/pdf）

## 范围与做法

chunk_09–chunk_16 共 8 块（PDF p54–p99，印刷 p.53–p98），逐块用 PyMuPDF 抽取原文文本层、按段对照译文，公式一律回原文页面渲染图（150–200 dpi）逐符号核对；另对 chunk_15、chunk_12 各取 2–3 个含公式的实质段落做独立重译对照。

## 逐块结论

| 块号 | 页范围 | 结论 | 硬伤数 | 备注 |
|---|---|---|---|---|
| chunk_09 | p54–p60 | OK | 0 | 仅轻微：`chunk_09.tex:34` 原文 "three simple examples" 实列 4 例，译文照译"三个"而未加注；`chunk_09.tex:48` 处原文 "$\lambda=R^2$ is the radius of a circle" 的笔误已有批注指出（$R^2$ 是半径平方），处理正确。公式 (5.18)–(5.49) 与原文一致。 |
| chunk_10 | p61–p66 | OK | 0 | (5.50)–(5.73) 逐式核对无误；页边注处理得当。 |
| chunk_11 | p67–p73 | OK | 0 | (5.74)–(5.108) 逐式核对无误；原文残句 "by" 照录并加注。 |
| chunk_12 | p74–p78 | 有问题 | 2 | **硬伤 H1/H2**：`simply-laced` 误译为"单连通"（:114、:163），批注 :165 同错；其余 (5.109)–(5.111)、(6.1)–(6.7) 无误，批注质量高（指出原文多写的 "we"、注记 2 语句重复等）。 |
| chunk_13 | p79–p82 | OK | 0 | (6.8)–(6.12) 与公理列表无误；轻微：`:15` 用 $X^6\times TN$ 与全书 $X_6$ 不一致，`:80` 把原文 $R$ 排成 $\mathcal R$，`:126` 标题"公理 1：定义的定义域与余定义域"拗口。 |
| chunk_14 | p83–p88 | 有问题 | 1 | **硬伤 H3**：`chunk_14.tex:21` 作者页边注被嵌进正文句中，断句破碎；另有 `:102`、`:197` 两处边注仍以普通正文出现（体例不统一，重要）。图 5 (`figures/fig05.png`) 存在且引用正确；`chunk_14.tex:233` 图注写 "4(5)D SYM"。 |
| chunk_15 | p89–p93 | 有问题 | 1 | **硬伤 H4**：`chunk_15.tex:98` 把原文 $(k/N)^2$ 静默改成 $(k/R)^2$（改正了原文笔误但未加注，违反 BRIEF）。其余 (6.28)–(6.44)、(7.1)–(7.7) 全部逐符号核对无误，脚注 28 与原文逐字相符，(6.10) 页边注体例正确。轻微：`:267` 原文 (7.2) 作 $\times$，译文作 $\ltimes$。 |
| chunk_16 | p94–p99 | 有问题 | 0 | (7.8)–(7.10)、(8.1)–(8.12) 全部无误（已用 p097/p098 渲染图核对 $\overline{\underline\Omega}$ 记号与 (8.5) 式号位置）；**重要缺陷**：`:326` 正文照录原文笔误 $\varphi$，但 `:333` 批注却声称"译文按上下文给出正确的 $\vartheta$"，批注与正文自相矛盾。 |

合计：硬伤 4 处（H1–H4，分布在 chunk_12/14/15）、重要 2 处（chunk_14 边注体例、chunk_16 批注失实 = H5）、轻微 8 处。

## 硬伤清单

（H1–H4 为硬伤；H5 为"重要"，列于此表仅为便于定位。）

| # | 位置 | 原文页 | 原文摘句 | 错在哪 | 建议改法 |
|---|---|---|---|---|---|
| H1 | `源码/sections/chunk_12.tex:114` | p76（印刷 p75） | "If Γ ⊂ SU(2) is a discrete subgroup there is a well-known 1-1 correspondence with the **simply laced** simple Lie algebras of ADE type" | 译作"它与 ADE 型的**单连通**的单李代数之间有众所周知的一一对应"。`simply-laced`（单边／根长全等的 ADE 型）≠ `simply-connected`（单连通）。几何上确实对应 ADE 型的单连通紧致*群*，但此处修饰的是李代数，而 ADE 型单李代数本身没有"单连通"这一属性。 | 改为"与 ADE 型（单边）的单李代数一一对应"；若想保留紧致群的说法须改写为"与 ADE 型单李代数对应，其对应的单连通紧致李群……"。 |
| H2 | `源码/sections/chunk_12.tex:163` | p77（印刷 p76） | "we expect the existence of six-dimensional theories S[g] labeled by **simple and simply-laced** algebras" | 译作"以**单连通**单李代数为标号的六维理论 $S[\fg]$"。"simple and simply-laced"= 单的且单边的（即 ADE 型两头兼顾），不是"单连通"。同页批注 `:165` 也把该短语解释成"应理解为 ADE 型单李代数""单且单连通的"，错误扩散到批注。 | 正文改"以单的、单边（ADE 型）李代数为标号"；批注 `:165` 同步改写（"simple and simply-laced"→"单且单边"）。 |
| H3 | `源码/sections/chunk_14.tex:21` | p83（印刷 p82） | "They are annihilated by supersymmetries ♣SAY MORE PRECISELY WHICH SUSY's♣" | 页边注被直接嵌进句子里，成为"它们被超对称 **更精确地说，是哪些超对称？** 所湮灭。"——句子被批注劈成两半，读者无法判断后半句是原文还是注解。同块另有三处（:39、:102、:197）也是边注未加标记。 | 恢复为"它们被超对称所湮灭。\footnote{【作者边注】更精确地说，是哪些超对称？}"，并把 :39/:102/:197 统一改为 `\footnote{【作者边注】…}`（与 chunk_15/16 的既有做法一致）。 |
| H4 | `源码/sections/chunk_15.tex:98` | p90（印刷 p89） | "For k ≪ N the masses are approximately µ² + (**k/N**)², which resembles a Kaluza-Klein tower…" | 原文印作 $(k/N)^2$（经 p90 渲染图确认，系原文笔误，正确应为 $(k/R)^2$）。译文正文直接写成 $\mu^2+(\frac{k}{R})^2$，**未加任何批注说明这与原文不同**；`:100` 的批注只推导出 $(k/R)^2$，未提原文写法。BRIEF 要求"原文笔误照录并加注"，此处属静默改动。 | 二选一：①正文照录 $(k/N)^2$，加注"原文如此；按 (6.36) 应为 $(k/R)^2$，恐系笔误"；②保留改正，但批注须明写"原文作 $(k/N)^2$，已按 (6.36) 改正"。 |
| H5 | `源码/sections/chunk_16.tex:326` + `:333` | p99（印刷 p98） | "…a half-plane in the complex plane (with phases between ϑ and **ϕ** + π." | 正文忠实照录了原文的 $\varphi$（并保留了缺右括号），但 `:333` 批注写"译文按上下文给出正确的 $\vartheta$"——与正文矛盾，等于告诉读者一个不存在的处理。属批注失实（重要，非正文硬伤）。 | 二选一：正文改用 $\vartheta$ 并在批注注明"原文误作 $\varphi$"；或保留 $\varphi$，把批注改成"译文照录 $\varphi$，按上下文应为 $\vartheta$"。 |

### 重要 / 轻微清单（非硬伤）

- 重要｜`chunk_14.tex:102`、`:197`：作者页边注以普通正文出现（"我们这里有个记号问题……"、"核对一下！当 $m\to0$ 时会发生什么？次领头奇异性？"），未加脚注标记，读者无法辨识为作者原注。与 `chunk_14.tex:21` 同属一体例问题（chunk_15/16 已统一用 `\footnote{【作者边注】…}`）。
- 轻微｜`chunk_15.tex:267`：原文 (7.2) 作 $\mathrm{METRIC}(C)/\mathrm{WEYL}(C)\times\mathrm{DIFF}^+(C)$，译文作 $\ltimes$ 并在批注中称"半直积"。数学上更精确，但属符号改动，宜加一句"原文作 $\times$"。
- 轻微｜`chunk_09.tex:34`：原文"three simple examples"实列 4 例，宜加注。
- 轻微｜`chunk_13.tex:15`：$X^6\times TN$ 与全书 $X_6$ 记号不一致。
- 轻微｜`chunk_13.tex:80`：原文 $R$ 被排成 $\mathcal R$（重言表示）。
- 轻微｜`chunk_13.tex:126`：标题"公理 1：定义的定义域与余定义域"逐字直译，拗口。
- 轻微｜`chunk_14.tex:233`：图注写 "4(5)D SYM"，宜作"4(5) 维 SYM"。
- 轻微｜`chunk_16.tex:189`："按 $\Gamma$ 的 torsor 分级"——torsor 未译（可作"$\Gamma$ 的主齐性空间"）。
- 轻微｜`chunk_16.tex:317`："$\SU(2)$、$N_f=0$ 的谱"用顿号，易读成两个并列对象；原文 "SU(2) Nf=0" 是一个对象。

## 重跑对照

做法：先只读原文文本层（`p15.txt`、`p12.txt` 及两次页面渲染图），不看 chunk_15/chunk_12 的译文，自行译出下列段落；随后逐句比对。因同一会话内已通读过译文，第二个动作无法完全"失明"，故以"从原文独立重写"为准。

### 对照一：chunk_15 §6.11.1（PDF p89–p90，式 (6.33)–(6.38)）

**段 1（原文）**："An extremely elementary but instructive prototype of the arguments used here is given by a theory of N complex scalar fields φj … in D dimensions with a common mass µ … We extend j to a periodic variable so φj+N := φj and take the action to be (we take Lorentz-signature (−, +D−1)."

| | 内容 |
|---|---|
| 我的重译 | 这里所用论证的一个极其初等而有启发性的原型，是 $D$ 维中 $N$ 个复标量场 $\varphi_j$（$j=1,\dots,N$）的理论：它们有共同质量 $\mu$，但带有某种二次相互作用。我们把 $j$ 延拓成周期变量 $\varphi_{j+N}:=\varphi_j$，并取作用量（取洛伦兹号差 $(-,+^{D-1})$）为 (6.33)。这里 $R$ 是带长度量纲的参数。 |
| 现有译文 | `chunk_15.tex:76`：几乎逐字相同（"极其初等但有启发性""延拓为周期变量""取作用量为（洛伦兹号差 $(-,+^{D-1})$）"）。 |
| 判定 | **一致**（措辞不同但等价）；(6.33) 的 $(N/2\pi R)^2$、$|\varphi_{j+1}-\varphi_j|^2$、$\tfrac12\mu^2|\varphi_j|^2$ 逐符号相符。 |

**段 2（原文）**："What is the spectrum of this theory? … with a finite Fourier transform: … Making this change of variables the action becomes … From this we can easily deduce that there is a set of N particles of masses (6.36) … For k ≪ N the masses are approximately µ² + (k/N)², which resembles a Kaluza-Klein tower …"

| | 内容 |
|---|---|
| 我的重译 | 这个理论的谱是什么？"二次相互作用"可用有限傅里叶变换 $\hat\varphi_j:=\frac{1}{\sqrt N}\sum_{k=0}^{N-1}\ee^{2\pi\ii jk/N}\varphi_k$ 容易地对角化；作此替换后作用量变为 $\cdots\frac12\bigl(\mu^2+(\frac{N}{\pi R})^2\sin^2\frac{\pi k}{N}\bigr)|\hat\varphi_j|^2$。由此易知存在 $N$ 个质量为 $\mu_k^2=\mu^2+(\frac{N}{\pi R})^2\sin^2\frac{\pi k}{N}$（$k=0,\dots,N-1$）的粒子。当 $k\ll N$ 时质量近似为 $\mu^2+(k/N)^2$——这像是把质量为 $\mu$ 的标量场在圆上紧致化得到的 KK 粒子塔，至少在对 $k$ 的某段取值、且 $N$ 很大时如此。 |
| 现有译文 | `chunk_15.tex:83–98`：公式 (6.34)(6.35)(6.36) 与我的重译完全一致（含 $4\sin^2$ 导致的 $(N/2\pi R)^2\to(N/\pi R)^2$ 因子 4）；文字等价。**唯一差别**：末句写作"对 $k\ll N$，质量近似为 $\mu^2+(\frac{k}{R})^2$"。 |
| 判定 | **实质差异（1 处）**：原文 $(k/N)^2$，译文 $(k/R)^2$。**译文在物理上是对的**（由 (6.36) 取 $k\ll N$ 即得 $(k/R)^2$，与"圆上紧致化的 KK 塔"这一比喻自洽；原文的 $(k/N)^2$ 与自己的 (6.36)、与紧随其后的 KK 比喻都矛盾，必是笔误），但**处理程序错**：BRIEF 要求笔误照录加注，此处无注（见 H4）。 |

**段 3（原文）**："Indeed, we claim that the quadratic interactions suppress various fluctuations … so much so that if we define (6.37) … then, for j → ∞, and N → ∞ holding j/N fixed the field Φ has a smooth limit … and moreover (6.38) … the series of field theories labeled by N has as a limit the field theory of a free (D+1)-dimensional scalar field Φ of mass µ."

| | 内容 |
|---|---|
| 我的重译 | 我们断言：二次相互作用把 $N$ 个独立标量场的涨落压制得很厉害，以致若定义 $\Phi(x^\mu,2\pi R\frac jN):=\sqrt{\frac{N}{2\pi R}}\varphi_j(x^\mu)$，则当 $j,N\to\infty$ 且 $j/N$ 固定时 $\Phi$ 作为 $X_D\times S^1$ 上的函数有光滑极限，且 $\partial_{D+1}\Phi=\lim\frac{\Phi(\dots,2\pi R\frac{j+1}{N})-\Phi(\dots,2\pi R\frac jN)}{2\pi R/N}$。于是以 $N$ 标号的这族场论的极限，是质量为 $\mu$ 的自由 $(D+1)$ 维标量场 $\Phi$ 的场论。 |
| 现有译文 | `chunk_15.tex:102–112`：逐句等价，且额外补了一条关于归一因子 $\sqrt{N/(2\pi R)}$ 使量纲正确的批注（`chunk_15.tex:114`），该批注在原文中没有、但正确且有价值。 |
| 判定 | **一致**；译文优于我的重译（批注补齐了原文未写的量纲理由）。 |

### 对照二：chunk_12 §5.14 海森堡群（PDF p74，式 (5.109)–(5.111)）

| | 内容 |
|---|---|
| 原文 | "As we have seen, compactifying along Σ gives a self-dual abelian gauge theory where the gauge group has rank ½b1(Σ)=g. On the other hand, from the results of [80], we the Hilbert space of the theory is given by the unique irreducible representation of Heis(Ȟ²_Π(X3)) (5.109) where Π = H²(Σ;Z) can be thought of as the lattice of harmonic one-forms with integral periods. The commutator function is given by combining the canonical pairing on Ȟ²(X3) (which is symmetric) with the intersection pairing on Π (which is antisymmetric). As in the discussion in [80] the groundstates will then be in an irreducible representation of the Heisenberg group Heis(Tors(H²(X3;Π))) (5.110) where the group commutator is determined by s(α1⊗λ1,α2⊗λ2)=(α1,α2)_T⟨λ1,λ2⟩ (5.111) On the other hand, now from the viewpoint of (F//X)//Σ, comparing with equations (4.7) and (4.8) of [27] we see that the finite group of the abelian Chern-Simons theory should indeed be D." |
| 我的重译 | 如我们所见，沿 $\Sigma$ 紧致化给出自对偶阿贝尔规范理论，规范群秩为 $\frac12b_1(\Sigma)=g$。另一方面，由 [80] 的结果，理论的希尔伯特空间由 $\mathrm{Heis}(\check H^2_\Pi(X_3))$ 的唯一不可约表示给出；其中 $\Pi=H^2(\Sigma;\Z)$ 可看作整周期调和 1-形式构成的格。对易函数由 $\check H^2(X_3)$ 上的典范配对（对称）与 $\Pi$ 上的相交配对（反对称）合成。如 [80] 所述，基态将处于海森堡群 $\mathrm{Heis}(\mathrm{Tors}(H^2(X_3;\Pi)))$ 的不可约表示中，其群交换子由 $s(\alpha_1\otimes\lambda_1,\alpha_2\otimes\lambda_2)=(\alpha_1,\alpha_2)_T\langle\lambda_1,\lambda_2\rangle$ 决定。另一方面，从 $(F//X)//\Sigma$ 的观点看，与 [27] 的 (4.7)(4.8) 比较可知，该阿贝尔 Chern–Simons 理论的有限群确实应为 $D$。 |
| 现有译文 | `chunk_12.tex:6–25`：与我的重译**逐句一致**（"交换子函数"= 我的"对易函数"；$\check H^2_\Pi$、$\mathrm{Tors}(H^2(X_3;\Pi))$、下标 $T$、$\langle\lambda_1,\lambda_2\rangle$ 全部相同）；`chunk_12.tex:22` 的批注指出原文多写的 "we"，`chunk_12.tex:23` 的批注解释了 (5.111)"对称×反对称=反对称"的结构，两处均属增值。附带的"注记 1./2."（Cecotti–Cordova–Vafa、$H(T^2)$ 模群表示定 $\sigma\bmod24$）也与原文一致，且正确指出原文注记 2 语句重复。 |
| 判定 | **一致**（措辞不同但等价），公式零差异。唯一瑕疵不在本段而在同块他处（H1/H2 的 simply-laced）。 |

## 范围判定

**需返工**（轻量级，返工后即可入库）。

按严重度排序：

1. **H1+H2（术语硬伤，`chunk_12.tex:114`、`:163`，及批注 `:165`）**——`simply-laced`→"单连通"。约 3 行改动。这是本批唯一会改变数学内容的错误，出现在 §6.1 的理论标号处，影响读者对 $S[\fg]$ 定义域的理解（正确应为 ADE 型单边单代数）。
2. **H3（断句硬伤，`chunk_14.tex:21`）+ 同块 `:102`/`:197` 两处边注体例**——约 8–10 行改动（改为 `\footnote{【作者边注】…}`）。
3. **H4（静默改公式，`chunk_15.tex:98`/`:100`）**——1–2 行（补一句批注即可，正文可保留现有正确写法）。
4. **H5（批注失实，`chunk_16.tex:326`/`:333`）**——1–2 行（正文或批注改一处，使两者一致）。
5. 轻微项 8 处（符号统一、torsor 未译、顿号歧义、"three examples" 未注等），可批量一次处理，约 10 行。

估计改动量：**约 25–30 行、4 个文件（chunk_12/14/15/16），单人半天以内**；不涉及重译、不涉及重新插图、不涉及编号调整。

其余证据（供复核）：

- 编号完整性：8 块覆盖的 `\tag` 集合为 5.18–5.111、6.1–6.44、7.1–7.10、8.1–8.12，与原文编号序列一一对应，无缺号、无重号、无错位；正文内引用式号（如 (6.36)、(6.15)、(4.7)(4.8)、(15.11)）均能在本工程中找到对应 `\tag`（(15.11) 在 `chunk_22.tex`）。
- 已用页面渲染图逐符号核对的公式：(6.21)(6.22)(6.23)（p086.png）、(6.28)–(6.31)（p057 区）、(6.36)(6.37)（p090_crop.png）、(7.2)(7.4)–(7.7)+脚注 28（p093_crop.png）、(8.2)(8.4)(8.5)（p097_crop.png、p098_crop.png）、$\overline{\underline\Omega}$ 记号（p097_crop.png，原文确实同时有上划线与下划线，译文的 `\overline{\underline\Omega}` 正确）。
- 未发现整段/整句漏译：p94–p99 的提纲式条目（含全大写备忘 "INCORPORATE PICTURES FROM CALTECH TALK"、"EXPLAIN WHY IT IS <0"、"SHOW MORE STEPS!"、"Be more precise [universal Laurent phenomena of FG??]"）逐条对应，一条不缺。

## 结论（一段话）

这 8 块译文在**内容层面**是可信的：没有漏译，没有公式丢符号或上下标错，没有式号与正文引用对不上，物理含义没有被译反，批注在绝大多数地方（尤其是 chunk_10/11/12/15/16 的"核对要点"类批注）不仅准确、而且补出了原文没写的推导链，质量高于一般机翻+人工润色的水平。它**不能原样入库**的原因不是翻译水平，而是四处"程序性"缺陷：一处术语（simply-laced→单连通，两处正文+一处批注，唯一实质改变数学内容的错误）、一处页边注劈断正文句子并连带三处边注未按既有体例转脚注、一处把原文笔误静默改正而不加注、一处批注宣称的改法与正文不符。四处都是局部可修的，总计不到 30 行、半天工作量，修完即可作为成品收进仓库；在此之前建议标注为"待小修"。
