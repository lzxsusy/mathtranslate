# DRR 裁定书（binding）

日期：2026-11-28 · 裁定者：lead（L0 Warden / L3 Adjudicator）
输入：`ledger.jsonl`（48 RU）、`verdicts/v_survey_src.jsonl`、`v_survey_math.jsonl`、`v_glc_cards.jsonl`、`v_kw_src.jsonl`、`v_kw_state.jsonl`、`v_kw_doc.jsonl`、`v_mech.json`。
规则：只有满足 G2 三类证据之一才判 `uphold`；裁定后进入 L4 的条目必须带**最小 span 改法**。`overturn` 不进入补丁；`uncertain` 进 `disputes.md`，不猜。

> 说明：本文件是 patch author 的唯一指令来源。patch author 不得自行扩大改动范围；遇到与本文冲突的写法，停下来报告，不要“顺手改对”。

---

## A 组：主综述 `datasets/encyclopedia/pages/geometric-langlands.md`

### A1 — L169 / L246「交换性保证同时对角化」— **uphold，P1**

**裁定**：外部意见成立。交换性只给出交换代数/交换函子族；联合对角化需要半单性，GLC 里由谱作用与几何 Satake 提供，不是交换性的形式推论。L246 的三段链「交换 ⇒ 对角化 ⇒ 谱侧是局部系统」作为逻辑推理不成立。

**最小改法**：
- L169：把「交换性保证同时对角化存在」改为「交换性是对角化的前提，但联合对角化不是交换性的形式推论——它需要半单性，在 GLC 里由谱作用定理提供」。
- L246：把「这条链是：Hecke 族交换 ⇒ 同时对角化 ⇒ 谱侧是 Ĝ-局部系统。」改为「这里的关键不是「交换 ⇒ 对角化」的形式推理：几何 Satake 把 $\operatorname{Sph}_G$ 识别为 $\operatorname{Rep}(\hat G)$，谱作用再把联合特征值实现为 $\operatorname{Loc}_{\hat G}$。」（保留后半句「底本说得更重……」）

**证据**：`v_survey_math` A1（反例：恒等 + 非零幂零交换但不可对角化；几何情形还需 Sph_G ≃ Rep(Ĝ) 与谱作用）；`v_survey_src` 待回填。BZ26 p.17 只说 spectral action 给出「automorphic-to-spectral direction」，未把对角化归因于交换性。

**不做**：不删「特征值不是数，而是局部系统」这句；它作为动机是对的。

---

### A2 — L175 方向「谱侧 → 自守侧」— **uphold，P1**

**裁定**：外部意见成立，但需要拆成两个箭头。逐点构造 $E\mapsto \operatorname{Aut}_E$ 确实是谱侧→自守侧；整体定理的函子 $L_G:D(\operatorname{Bun}_G)\to\operatorname{IndCoh}_{\mathcal N}(\operatorname{Loc}_{\hat G})$ 是自守→谱。L175 把逐点构造说成「整体形式升级为函子」，把两个互逆箭头混为一个。

**最小改法**：把 L175 从「方向是「谱侧 → 自守侧」：……整体形式把这个逐点构造升级为函子」改为：
「逐点构造的方向是「谱侧 → 自守侧」：给一个 Ĝ-局部系统 $E$，得到 $\operatorname{Bun}_G$ 上一个以 $E$ 为特征值的 Hecke 特征层 $\operatorname{Aut}_E$。但整体定理的函子方向相反：$L_G$ 把自守侧送到谱侧，谱作用则让 $\operatorname{QCoh}(\operatorname{Loc}_{\hat G})$ 作用在自守范畴上，给出自守→谱的整体结构；不要把逐点构造当成 $L_G$ 的同向升级。」

**证据**：`v_survey_src` / `v_survey_math` A2；BZ26 p.17 原文 "The spectral action provides the automorphic-to-spectral direction"；L426、L489 与本文一致。

---

### A3 — L181 / L250 写成 $G(F)$ 的表示 — **uphold，P1**

**裁定**：外部意见成立。整体自守表示是 $G(\mathbb A_F)$ 的表示（$G(F)$ 是离散子群，不是表示空间）；尖点性由沿 $G$ 的真抛物子群的常数项定义，不是「相对 $G(F)$」这一句话能代替的。

**最小改法**：
- L181：「对象是 $G(F)$ 的表示」→「对象是 $G(\mathbb A_F)$ 的自守表示（$G(F)$ 作为离散子群作用）」。
- L250：「$G(F)$ 的尖点表示」→「$G(\mathbb A_F)$ 的尖点自守表示；尖点性由沿 $G$ 的真抛物子群的常数项定义」。

**证据**：`v_survey_math` A3；标准定义。注意不要改成「相对 $G(F)$ 的尖点表示」——那仍然不准确。

---

### A4 — L324「QCoh 只记得向量丛式对象」— **uphold，P2（外部理由部分不准确）**

**裁定**：当前段落有两处错：(1) 把差异说成「QCoh 不含摩天楼」——摩天楼层仍是拟凝聚层；(2) 把摩天楼说成在「自守侧」——需要奇异支撑的是谱侧。但外部意见的替换理由也不完全对：真正的区别不是「是否含摩天楼」，而是 QCoh 的紧对象是完美复形（向量丛），IndCoh 的紧对象是所有凝聚层；奇异点上的摩天楼不是完美复形、没有有限向量丛分解。BZ26 p.21 原文正是这个意思。

**最小改法**：把 L324 整段改为：
「为什么不是 $\operatorname{QCoh}(\operatorname{Loc}_{\hat G})$？$\operatorname{QCoh}$ 的紧对象是完美复形（向量丛），而谱侧需要允许奇异点上的摩天楼型凝聚层：它们仍是拟凝聚层，但不是完美复形、没有有限向量丛分解，只能作为「广义函数」出现。$\operatorname{IndCoh}$ 把紧对象扩大到所有凝聚层，补的就是这个缺口；再叠加 §2.6 的幂零奇异支撑条件，才得到 $\operatorname{IndCoh}_{\mathcal N}$。」
保留原段末尾的 card 宏与出处〔BZ26 p.21–22 §5.1〕。

**证据**：`v_survey_math` A4；BZ26 p.21 原文 "coherent sheaves on singular varieties – for example, skyscrapers at singular points – don't admit finite resolutions by vector bundles"；L326 已正确写「IndCoh_𝒩 把 QCoh 收作零奇异支撑的那一部分」，不要与此冲突。

---

### A5 — L344「QCoh 版是弱形式」— **partial uphold，降为 P2（copy-edit）**

**裁定**：两位盲验员冲突，按 G1 由我裁定。`v_survey_math` 判事实错误；`v_survey_src` 判 overturn，理由是同一句后半已写「两种写法都会把定理说成假的」、L342/L326 也给了正确形式，文本没有把 QCoh 版呈现为已成立定理。**采纳来源核验**：「弱形式」是措辞不精确（容易被半句读者误读），不是事实错误。仍做 copy-edit，但不按 P1 记，也不声称「外部意见完全成立」。

**最小改法**：把「写成 $\operatorname{QCoh}(\operatorname{Loc}_{\hat G})$ 是弱形式」改为「写成 $\operatorname{QCoh}(\operatorname{Loc}_{\hat G})$ 按字面不成立（底本自注 not quite correct as stated），不是可用的弱化版本」。

**证据**：`v_survey_src` A5（overturn，0.7）；`v_survey_math` A5（uphold，0.75）；BZ26 p.13 §2.5；综述 L342、L326、L344 同句后半。

---

### A6 — L402 $\operatorname{Gr}=LG_+\backslash LG/LG_+$ — **uphold，P1**

**裁定**：外部意见成立。$\operatorname{Gr}=LG/LG_+$；$LG_+\backslash LG/LG_+$ 是双陪集（轨道集合），不是 $\operatorname{Gr}$。同页 L244、L410 已写对，属于统稿漏改。

**最小改法**：把 L402 的「$x$ 处的修改由双陪集 $\operatorname{Gr}=LG_+\backslash LG/LG_+$ 参数化」改为「$x$ 处的修改由仿射 Grassmann 簇 $\operatorname{Gr}=LG/LG_+$ 参数化；其 $LG_+$-轨道（等价于双陪集 $LG_+\backslash LG/LG_+$）由高斯消元的变体给出」。

**证据**：`v_survey_math` A6；L244、L410 内部对照。

---

### A7 — L541 ambidexterity — **uphold，P1**

**裁定**：外部意见成立。ambidexterity 是 $L^{cusp}$ 的左、右伴随存在，并在对偶识别下相差同一个扭转而同构；不是「算子与其伴随可逆」。同段前半句已经写对了，只需删掉错误类比。

**最小改法**：把「ambidexterity 就是这套分析里「算子与其伴随可逆」的性质」改为「ambidexterity 说的是 $L^{cusp}$ 的左、右伴随存在，并在对偶识别下相差同一个扭转而同构；它不是「算子与其伴随可逆」」。

**证据**：`v_survey_src` A7；SCH26 §12 原文 "one shows that $L^{cusp}_G$ has both a left ... and a right adjoint ... and they are isomorphic ... up to the same twist"。

---

### L1 — L426 $H^V(F)\cong F\boxtimes V_E$ — **consistency only，P3**

**裁定**：`v_survey_math` 判 overturn（对称幺半范畴中 $V_E\boxtimes F\cong F\boxtimes V_E$，不是数学错误）；`v_survey_src` 判 uphold，但明确只在「记号分裂」意义上成立（L296/L298/L357 用 $H_V$，L406/L414/L426/L478 用 $H^V$）。**合并裁定**：不是数学错误；作为一致性问题成立。**不单独出补丁**；若 patch author 已在 A 组改动 L426 邻域，可顺手统一为 $H_V$ 与 $V_E\boxtimes F$，否则留给后续统稿。不得把它记成「修错」。

---

### L2 — frontmatter status/reviewed — **partial，P3（只改版本号）**

**裁定**：`status: draft` 与正文「新版综述」不矛盾；`reviewed_on: 2026-11-28` + `reviewed_by: []` 是全站 draft 页的既有约定（`langlands-program.md` 同款），不是本页独有矛盾，**不改**。真实的小问题只有：frontmatter `version: 1.0.1` vs 正文 L161 自称 `v1.0`。**最小改法**：L161「v1.0」→「v1.0.1」。不改 `reviewed_on`，不升 reviewed 状态。

---

### L3 — L244/246 轨道与交换链 — **partial uphold，P3**

**裁定**：L244 的「轨道（等价于双陪集）」措辞可接受，只需说「轨道集合」；L246 的实质问题已由 A1 覆盖。**不单独出补丁**；若 A1 改 L246，L244 可顺手把「轨道」改为「轨道集合」，但不得扩大。

---

## B 组：旧词条 `datasets/encyclopedia/entries/geometry/geometric-langlands.json`

### B1 — summary 仍写「一般约化群仍是猜想」— **uphold，P1**

**裁定**：成立。主综述 §7.1（md:633）明写 char 0 一般约化群 GLC 已证；词条 summary 与 `status: draft` 的旧口径直接矛盾。`HANDOFF.md` L62 已把它列为遗留债务，本次必须清掉。

**最小改法**：summary 改为：「曲线 $X$ 上秩 $n$ 局部系统与 $\operatorname{Bun}_n$ 上 Hecke 特征反常层之间的对应；$\GL_n$ 与 char 0 的一般约化群均已证（五部曲），正特征一般 $p$ 及 $\operatorname{LocSys}'=\operatorname{LocSys}$ 仍开。」

---

### B2 — A 型仍把主定理写成 QCoh 等价 — **uphold，P1**

**裁定**：成立。词条 `definition.text` 与 `theorems[2].statement` 把 A 型写成与 $\mathrm{LocSys}_n$ 上拟凝聚层的范畴等价，没有弱形式限定；主综述 §2.6 的精确形式是 $\operatorname{IndCoh}_{\mathcal N}$。保留「讲义此处用 QCoh」的出处说明，但必须标明它不是精确形式。

**最小改法**：
- `definition.text` 中「与局部系统模叠 $\mathrm{LocSys}_n$ 上拟凝聚层的范畴等价」→「与 $\mathrm{LocSys}_n$ 上幂零奇异支撑的 ind-凝聚层范畴 $\operatorname{IndCoh}_{\mathcal N}(\mathrm{LocSys}_n)$ 等价（讲义此处写 $\operatorname{QCoh}$，是底本自注 *not quite correct as stated* 的弱形式）」。
- `theorems[2].statement` 同步改写同一句；`theorems[2].gap_note` 补一句「QCoh 版的字面陈述不成立，精确形式见主综述 §2.6」。

---

### B3 — 椭圆曲线秩 2 例子缺底域/基本群、秩 1 推理 — **uphold，P3**

**裁定**：成立，但只补条件、不删例子。setup 未交代 $X$ 的底域与系数（$\C$-系数 de Rham vs $\F_q$ 上 $\overline\Q_\ell$-étale），且「不可约反常层 ⇒ 平移后的秩 1 局部系统」把秩误判为 1；1 维光滑叠上不可约反常层只是某不可约局部系统的平移，秩可大于 1。

**最小改法**：
- setup 改为「$X=E$ 为 $\C$ 上椭圆曲线（$g=1$；$\F_q$ 上 $\ell$-进情形平行，但系数与基本群不同），$n=2$，$E_\sigma$ 为不可约秩 2 局部系统。」
- computation 第 3 步与 result 中「平移后的秩 1 局部系统」→「平移后的不可约局部系统（秩未必为 1）」；删去「即平移后的秩 1 局部系统」的断言，不改维数计算。

---

## C 组：GLC 资料卡

### C1 — categorical 卡 pitfall 仍写「猜想而非定理」— **uphold，P1**

**裁定**：成立，且是卡内自相矛盾：同卡 `verification.checks[0]` 记录 nLab 称 2025 年已由 Gaitsgory 等证明并判 match，`global-langlands-functor` 卡与 taxonomy 也按定理写；pitfall 与 theorem 的 `gap_note` 仍停在「猜想」。char 0 的 de Rham 情形已是定理；char p/一般系数仍开。

**最小改法**：
- `pitfalls[2]` 改为「它在 char 0 已是定理（五部曲，GR24a 等），不是猜想；但讲义本身只给相容性检验、未给证明，引用时区分「讲义未证」与「命题未证」。char p 的一般情形仍开。」
- `theorems[0].name`「范畴猜想」→「范畴等价（char 0 已证；§10 开头，未编号）」（与原标题后缀合并，避免双括号）；`gap_note` 改为「char 0 已由五部曲证明（GR24a 等），讲义未给证明；§10.1–§10.6 是相容性检验，不是证明。正特征/一般系数仍开。」
- `summary`「预期等价」→「等价（char 0 已证）」；`key_points[4]`「支持这一猜想」→「支持这一等价」。

---

### C2 — vanishing-theorem「放宽为 rank(E)>k」— **uphold，P2**

**裁定**：成立。$n=\operatorname{rank}(E)$ 时 $k<n$ 与 $\operatorname{rank}(E)>k$ 逐字等价，界也相同；「放宽」是卡片自加的更强断言，且与同段「同一增长率的不同写法」自相矛盾。

**最小改法**：`key_points[1]` 把「更一般的界把假设放宽为 $\operatorname{rank}(E)>k$」改为「更一般地，假设可等价地写成 $\operatorname{rank}(E)>k$」；其余不动。

---

### C3 — restricted-local-systems 把左完备化释成 Ind-完备化 — **uphold，P2**

**裁定**：成立。`IndLisse(X)` 是 ind-完备化（允许无穷直和）；`QLisse(X)` 是它的左完备化（另加 $t$-结构条件）。原文用「即允许无穷直和的拟光滑对象」把两者等同，术语槽本身已经写对，是解释句错。

**最小改法**：`definition.notation` 改为「$\operatorname{QLisse}(X)$ 是 quasi-lisse 局部系统范畴：$\operatorname{IndLisse}(X)$（Lisse 局部系统的 ind-完备化，允许无穷直和）的左完备化（另加 $t$-结构条件，使对象沿 $\tau_{\le n}$ 收敛）；不是「拟凝聚的局部系统」。」

---

### C4 — verification.jsonl 与两卡 checks 不同步 — **uphold，P1（机械）**

**裁定**：成立，范围恰为两张：`local-whittaker-eigenfunction`（jsonl 仍是 contradicts，卡内已改 supports）、`restricted-local-systems`（jsonl 仍是 contradicted，卡内已 confirmed）。原因是卡修订后没有回写 jsonl。

**最小改法**：用脚本把这两张卡的 `verification.checks` 原样写回 `datasets/glc/verification.jsonl` 对应行，`status` 同步（RLS 同时因 C7 降为 `source-only`），删除过时的 `alignment` 字段与旧 note，note 改为「2026-11-28 与卡内 verification 同步」。不要全量重写其余 152 行。

---

### C5 — taxonomy 与卡片分类冲突 8 张 — **overturn**

**裁定**：不成立。154 张卡的 `track` 与 `taxonomy.md` 分节 154/154 一致（O4 A4 B9 C20 D19 E18 F30 G20 H30），点名的 8 张在当前树与建卡快照中都一致。外部意见未给字段/行号，无法复现。**不进入补丁**；在 `disputes.md` 记「外部意见 C5 不可复现，建议其提供具体字段与版本」。

---

### C6 — perverse-quotient-lemma summary 130 字 — **uphold，P2**

**裁定**：成立（按全库执行的总字符口径，130 > 120；SCHEMA 文字「120 汉字」有歧义，另记）。**最小改法**：summary 改为「$\mathbb G_m$-等变反常层 $\mathcal K$，若 $\pi_!\mathcal K$、$\pi_*\mathcal K$ 反常，则下降后沿 $\bar\pi$ 的 $!$ 推前仍反常。」（102 字符）

---

### C7 — external-confirmed 语义过强 — **uphold，P2**

**裁定**：成立。`restricted-local-systems` 的 3 条外证只覆盖 QLisse 定义与 Beraldo 背景，未覆盖 `key_points[4]`（一般 $G$ 的门槛）与 `key_points[5]`（$\ell$-进猜想性输入）。按 SCHEMA「全部数学断言」的字面要求，不能标 `external-confirmed`。

**最小改法**：把卡内 `verification.status` 与 jsonl 的 `status` 都降为 `source-only`；`verification` 加一条 note：「外证覆盖 QLisse 定义与 Beraldo 背景，未覆盖 KP4/KP5；按全断言口径降为 source-only。」卡本身 `status` 由 `published` 降为 `reviewed`——SCHEMA 明确「published 的卡不得是 source-only」，所以不能保持 `published`；这不是内容降级，而是核验等级降级。

## D 组：KW 资料卡

**总览**：`v_kw_src.jsonl` 对 13 条逐条对照 KW 原文与 `git show 896c7075:` / 工作树。结论：**D3/D4/D6/D7/D9 成立，D10 部分成立**；**D1/D2/D5/D8/D11/D12 对提交版 `896c7075` 成立、工作树已修**（已失效，不是误报）；**D13 的事实成立**（审计称已修，但 commit 里没有），只是「回归」这个机制说错了，真实机制是修复从未提交。外部读提交版是对的；我们如果不固定 commit、拿工作树去反驳，才会误判。

### D1 — c.c. 膜曲率「唯一解」— **overturn（工作树已修）**

**裁定**：不成立（对当前工作树）。`cards/derivations/canonical-coisotropic-brane.json` 现已写一般解 $F=(\Im\tau)(a\omega_J+b\omega_I)$、$a^2+b^2=1$，说明 $b\neq0$ 不恰当、只剩 $b=0$ 与整体变号，并写明 $G$ 非单连通时可扭平坦线丛；`proof` 也已降为 sketch。外部所引 p.186 的「第二解（$F$ 与 $\hat N$ 同时反号）」已被 $a=\pm1$ 覆盖。**不进入本轮补丁**，但必须随本轮一起提交，否则外部下一轮仍会看到旧版。

### D2 — geometric-langlands 卡「局部系统（等价地 Bun 上的 D-模）」— **overturn（工作树已修）**

**裁定**：不成立（对当前工作树）。「等价地」三字已删，卡面不再把局部系统与 $\mathrm{Bun}_G$ 上的 D-模说成同一侧的对象。**不补丁，随本轮提交。**

### D3 — hecke-eigensheaf 写成 $H_x^V(\mathcal F)\cong V\otimes\mathcal F$ — **uphold，P1**

**裁定**：成立。数学上 Hecke 特征层的本征方程是
$$H^V(\mathcal F)\cong V_E\boxtimes\mathcal F\quad(C\times\mathrm{Bun}_G\text{ 上}),\qquad
H_x^V(\mathcal F)\cong V_E|_x\otimes\mathcal F,$$
其中 $E$ 是 $^L G$-局部系统、$V_E=E\times_{^L G}V$ 是 $C$ 上关联的局部系统、$V_E|_x$ 是它在 $x$ 的纤维；$V$ 只是 Hecke 算子的标签（$^L G$ 的表示），**不是**本征值本身。当前卡 summary/definition/formulas 三处都写成 $V\otimes\mathcal F$，把「表示 $V$」与「局部系统 $V_E$ 的纤维」混为一谈。物理侧 $XB\cong B\otimes V$ 里的 $V$ 是点状情形的一个向量空间，不能直接搬到 $C\times\mathrm{Bun}_G$ 的族形式。

**最小改法**：summary、definition.text、formulas 全改为 $V_E|_x\otimes\mathcal F$（族形式写 $V_E\boxtimes\mathcal F$）；definition.notation 增 $V_E$ 与 $V_E|_x$ 两条；`key_points[2]` 与 `pitfalls[1]` 同 D4 一并改。

### D4 — 「本征值是表示 $V$」— **uphold，P1（与 D3 同卡）**

**裁定**：成立。本征值是由 $E$ 决定的局部系统 $V_E$（在 $x$ 处的纤维 $V_E|_x$）；$V$ 是 $^L G$ 的表示，是「用哪个 Hecke 算子去测」的标签。当前 `key_points[2]`「本征值是表示 $V$ 而不是数」与 `pitfalls[1]`「把本征值当成标量；它是 $G$ 的表示 $V$」都把标签当成了本征值。

**最小改法**：`key_points[2]` 改为「本征值不是标量，也不是抽象表示 $V$；它是由 $E$ 决定的局部系统 $V_E$ 在 $x$ 处的纤维。」；`pitfalls[1]` 改为「把本征值当成标量或抽象表示 $V$；它是局部系统 $V_E$ 在 $x$ 处的纤维，$V$ 只是 Hecke 标签。」

### D5 — 「$\Psi=\ii$ 是另一特殊值」— **overturn（工作树已修）**

**裁定**：不成立（对当前工作树）。`cards/derivations/psi-special-points.json` 已把特殊值改为 $\Psi=\infty$（$t=\pm\ii$），并写明 $B_J(G)\cong A_K({}^LG)$ 是 $S$-对偶、镜像还要再复合 $\phi\mapsto\ii\phi$。**不补丁，随本轮提交。**

### D6 — $K_M^{1/2}$ 说成「复结构 $K$ 的全纯线丛平方根」— **uphold，P2**

**裁定**：成立。$K_M$ 是 $M_H$ 的**典范线丛**（canonical bundle），$K_M^{1/2}$ 是它的平方根；这里的 $K$ 不是三个复结构 $I,J,K$ 中的 $K$。当前 `concepts/d-module.json` 的 notation 写「$M_H$ 上 $K$ 的全纯线丛的平方根」，字面会被读成复结构 $K$ 的线丛。

**最小改法**：notation 改为「$K_M$：$M_H$ 的典范线丛；$K_M^{1/2}$：它的平方根（与复结构 $K$ 无关）。」

### D7 — 「光滑情形等价于带平坦联络的层」— **uphold，P2**

**裁定**：成立，但外部表述也不精确。准确说法是：$X$ 光滑时，作为 $\mathcal O_X$-模**凝聚且局部自由**的 D-模等价于带平坦联络的向量丛；一般 D-模（不可积、非凝聚、无穷秩）没有这个描述。当前 `concepts/d-module.json` 的 definition 把「D-模」整体说成「在光滑情形等价于带平坦联络的层」，范围过宽。

**最小改法**：definition.text 改为「D-模是微分算子层 $\mathcal D_X$ 上的模。$X$ 光滑时，作为 $\mathcal O_X$-模拟凝聚且局部自由的 D-模等价于带平坦联络的向量丛；一般 D-模没有这个描述。」

### D8 — sdual-mirror setup 把 (5.37) 说成 Hitchin 纤维化 — **overturn（工作树已修）**

**裁定**：不成立（对当前工作树）。该卡已把 (5.37) 改标为哈密顿量，不再说成 Hitchin 纤维化。**不补丁，随本轮提交。**

### D9 — eigenbranes「交换性保证同时对角化/特征膜必须存在」— **uphold，P1（同 A1 错误）**

**裁定**：成立。KW p.96 的原意是不同点的线算子交换，因此**可以**同时对角化、特征膜**可能**存在；交换性只是必要条件，不是存在性定理。当前 `derivations/eigenbranes.json` 的 summary、steps[3]、result 三处都写成「交换性保证存在同时对角化的基」「特征膜必须存在」。

**最小改法**：summary 的「故可同时对角化」改为「这使同时对角化成为可能」；steps[3].text 改为「……因此它们天然交换；但交换性只是同时对角化的必要条件，不保证特征膜存在——原文只说特征膜「可以」存在。」；steps[3].why 与 result 同步降为「使……成为可能，不保证存在」。

### D10 — $V_p$、$E_q(R)|_x$ 写成「$C$ 上的平坦丛」— **partial uphold，P1（一处残留）**

**裁定**：部分成立。`eigenbranes` 的 steps[5] 已写「$V_p$ 是纤维」，但 `electric-eigenbranes` 的 steps[4] 仍写「$E_q(R)|_x$ 是 $C$ 上的平坦丛」——$E_q(R)$ 才是 $C$ 上的平坦丛，$E_q(R)|_x$ 是它在 $x$ 处的纤维（向量空间）。summary 与 result 已正确写成「纤维」。

**最小改法**：steps[4].text 改为「$E_q(R)$ 是 $C$ 上的平坦 ${}^LG_{\mathbb C}$ 丛；$E_q(R)|_x$ 是它在 $x$ 处的纤维（一个向量空间），不是 $C$ 上的丛。」；why 改为「平坦性给 $E_q(R)$ 沿 $C$ 的平行移动；特征值是纤维 $E_q(R)|_x$，它随 $x$ 平行移动。」

### D11 — $A+\ii\varphi=\Phi_p^*(\hat A)$ 标成 p.119 eq (8.7) — **overturn（工作树已修）**

**裁定**：不成立（对当前工作树）。编号已改为 p.118（该式无编号），(8.7) 另指 $U\to U\otimes E_p(R)$。**不补丁，随本轮提交。**

### D12 — hecke-operator 定理标题覆盖一般群但只证 $U(1)$，却标 complete — **overturn（工作树已修）**

**裁定**：不成立（对当前工作树）。该卡已把 proof 降为 sketch，并在范围里写明只对 $U(1)$/阿贝尔情形验证。**不补丁，随本轮提交。**

### D13 — AUDIT 声称已修的项在当前卡回归 — **部分成立（事实对，机制说错）**

**裁定**：外部的事实判断成立，机制判断不成立。`AUDIT-2026-11-27.md` 在 `896c7075` 里已存在并声称修了 106 条；但 `git show 896c7075:datasets/kw06/cards/...` 仍是旧写法，`git log -- datasets/kw06` 也只有导入提交 `69abfd99`，从未有含这些修复的 commit。所以「审计说已修、仓库里却没有」是真的；但这不是「修好又被覆盖」的回归，而是**修复从未提交**。这正是本轮把「审计产物」与「提交状态」分开记账、并在 G4 强制提交的原因。

## E/F 组：KW 导读、讲义、一页纸、MAP

**总览**：`v_kw_doc.jsonl` 15 条，按**被审 commit `896c7075`** 计 **uphold 10（E3/E4/E5/E7/E8/E10/E11/E12/F2/F3）、部分成立 1（E1）、overturn 3（E6/E9/F1）、uncertain 1（E2）**；其中 E3 在本轮修复提交中已修，按当前树归入「已失效」，故 `REPORT.md` 统计表记 E/F 为 9/1/4/1。外部在这一组多数成立；E6/E9/F1 不成立，E1 是范围限定问题，E2 未决。

### E1 — 导读 L115「不同 $t/\tau$ 只要同一 $\Psi$ 物理相同」— **部分成立（范围限定）**

**裁定**：外部指出的适用范围是合理补充，不是原文误读。KW p.36 的原话是 "any observable $O(\tau,\bar\tau,t)$ really depends only on $\Psi$"，说的是无插入的闭流形上的可观测量的参数依赖；一旦插入 Wilson/'t~Hooft 线，电/磁通量标签确实会进入。导读原句在「理论本身」意义上忠于 KW，但对带插入的关联函数过宽。**最小改法**：在 L115 句末补「（无插入的闭流形上；若插入 Wilson/'t~Hooft 线，还依赖电/磁通量标签）」。已改。

### E2 — 导读 L264「$J/K$ 是局部系统」— **uncertain（留争议）**

**裁定**：不判对错。nLab 原句确实同时写 $J$ 与 $K$ 是局部系统，导读是忠实压缩；但 KW 全文 0 处 "local system"，只在复结构 $J$ 下证 $\MH\cong\{\pi_1(C)\to G_{\mathbb C}\text{ 的同态}\}$（p.51），$K$ 侧未言明；$(\MH,K)\cong M_{\mathrm{dR}}$ 属非交换 Hodge 理论文献问题，本轮未独立核。**不改**，进 `disputes.md`，请专家确认 $K$ 侧口径。

### E3 — 导读 compiled_from 9 张卡哈希 7 张不一致 — **成立（对 896c7075；工作树已修）**

**裁定**：外部说得对。按被审 commit `896c7075` 重算，9 条 `compiled_from` 中 **7 条 mismatch**（只有 `canonical-parameter`、`eigenbrane` 两条 match）；工作树里的 `UNIFY-2026-11-28.md` 把 9 条对齐了，但没有 commit。我们最初用工作树复算得到 9/9 match，是把「当前树」当成了「被审版本」，基线错了。**本轮修复提交已包含对齐后的 9 条哈希**；这是 D13 同型的落地缺陷，不是外部误报。

### E4 — 07_dmod.tex L17「局部系统是 magnetic eigenbrane」— **uphold，P1**

**裁定**：成立。局部系统（$\pi_1(C)\to{}^LG_{\mathbb C}$ 的同态）对应 $\MH({}^LG,C)$ 上的零膜，是**电**特征膜；它的 $S$-对偶才是 $\MH(G,C)$ 中 Hitchin 纤维上的 type F 膜，即**磁**特征膜。当前句把电/磁对调，且与同仓 `06_hecke.tex:112` 自相矛盾。

**最小改法**：L17 改为「前几讲已经把左边翻译成了物理对象：局部系统（$\pi_1(C)\to\LdualC$ 的同态）是电特征膜（$\MH(\Ldual,C)$ 上的零膜），它的 $S$-对偶是磁特征膜；Hecke 算子是 't~Hooft 线算子」。

### E5 — 07_dmod.tex L46 type F 写成 $(A,B,A)$ — **uphold（KW 原文自相矛盾）**

**裁定**：外部的内容判断成立。KW p.207 明确定义 Hitchin 纤维：它在 $I$ 全纯、在 $J,K$ 拉格朗日，"Thus it is a (B, A, A)-brane"；type F 正是卷在 Hitchin 纤维上带平坦 Chan--Paton 线丛的膜，所以按定义应为 $(B,A,A)$。但 KW p.184/p.198 又两处写 type F/磁特征膜是 $(A,B,A)$——同一篇文章内部标签冲突。外部说「$(A,B,A)$ 是 c.c. 膜」也有 p.207 支持（c.c. 是 $(A,B,A)$），但 $(A,B,A)$ 并非 c.c. 专属。**处置**：讲义已改为 $(B,A,A)$ 并注明 p.198/p.207 的冲突；卡面原本取 $(B,A,A)$，与几何定义一致。这一条不再算外部误报，列入 `disputes.md` 第二节。

### E6 — 07_dmod.tex L27/L36「曲率唯一决定」— **overturn（当前文本已含第二解）**

**裁定**：不成立。当前句已写「可用的只剩 $b=0$ 与整体变号」，$b=0$ 即 $a=\pm1$，$\pm$ 正是 KW 的 second solution（$F$ 与 $\hat N$ 同时反号）；非单连通可扭平坦线丛也在同句给出。句中的「唯一」对应 KW 自己的 "the c.c. brane is unique"（原文同一段也先说 second solution 再说 unique）。**不改**；若求稳可把「唯一决定」写成「在 $\pm$ 与平坦扭的意义下唯一（原文用词 unique）」。

### E7 — 07_dmod.tex L96「$\Psi=\ii$ 是 §5 镜像特殊值」— **uphold，P1**

**裁定**：成立。全 232 页无「$\Psi=\ii$」；§5.3 的特殊值只有 $\Psi=0$ 与 $\Psi=\infty$。$t=\pm\ii$ 对应 $\Psi=\infty$：此处 $S$-对偶给 $B_J(G)\cong A_K({}^LG)$；要得到镜像（同复结构 $J$）还要再复合 $\phi\mapsto\ii\phi$，得 $B_J(G)\cong A_J({}^LG)$。当前句把 $t=\ii$ 写成 $\Psi=\ii$，并把 $\Psi=\infty$ 的 $S$-对偶挂到「$\Psi=\ii$ 的镜像对称」上，两处都错。

**最小改法**：L96 改为「最后纠一个常见的记混。$\Psi=\infty$（即 $t=\pm\ii$）才是 §5 的特殊值：在 $\Psi=\infty$ 上，对 $J$ 的 B-模型经 $S$-对偶等价于对 $K$ 的 A-模型（$G\leftrightarrow{}^LG$）；再复合 $\phi\mapsto\ii\phi$ 才得到镜像对称 $B_J(G)\cong A_J({}^LG)$（\src{B p.70}）。它管的是「哪个模型描述同一个物理」，与 D-模的「通常／扭化」不是一回事。」

### E8 — 06_hecke.tex L104–110 特征方程漏 $E$ 与 $\boxtimes$ — **uphold，P2**

**裁定**：成立（公式层面）。数学标准版是族形式 $H^V(\mathcal F)\cong E_V\boxtimes\mathcal F$（$C\times\mathrm{Bun}_G$ 上），限制到 $\{x\}\times\mathrm{Bun}_G$ 得 $H_x^V(\mathcal F)\cong E_{V,x}\otimes\mathcal F$。当前公式左边是点态 $H_x^V$，却被注成「在 $C\times\mathrm{Bun}_G$ 上」，且全式没有 $E$、没有 $\boxtimes$；「特征值」只在下一句以「局部系统的纤维」提了一笔、无符号。

**最小改法**：公式改为
$$H^V(\mathcal F)\cong E_V\boxtimes\mathcal F\quad(C\times\mathrm{Bun}_G\text{ 上}),$$
下一句补「限制到 $\{x\}\times\mathrm{Bun}_G$ 得 $H_x^V(\mathcal F)\cong E_{V,x}\otimes\mathcal F$」；并把「特征值从向量空间变成局部系统的纤维」改为「从抽象表示 $V$ 变成局部系统 $E_V$ 的纤维」。

### E9 — 03_twist.tex L152–157/L211「物理只依赖 $\Psi$」过宽 — **overturn**

**裁定**：不成立。讲义逐条复述 KW §3.5 的两步论证：作用量只让拓扑项系数带 $(\tau,t)$（即 $\Psi$），再用 $\delta'_t=\delta_t/\sqrt{1+t^2}$、$t\neq\pm\ii$ 的场重定义吸收剩余 $t$ 依赖——连 $t=\pm\ii$ 的例外都写了。这不是「把物理只依赖 $\Psi$ 写成宽泛理论等价」，而是原文自己的主张（原文用词 We claim）。**不改**；可补原文限定从句「在 $\delta_tV$ 可忽略的意义下」。

### E10 — 一页纸 L13「本征膜就是 Hecke 特征层」— **uphold，P2**

**裁定**：成立。KW 只在**磁**特征膜这一支上说它对应 Hecke 特征层（p.122–123、p.184）；电特征膜对应 $\pi_1(C)\to{}^LG$ 的局部系统（零膜）。一页纸 L13 用「本征膜」统称，把电特征膜也并进 Hecke 特征层，且与本页 L24 自相矛盾。

**最小改法**：L13 改为「……作用在二维理论的膜上；其中的磁特征膜（magnetic eigenbrane）就是几何 Langlands 要的 Hecke 特征层，电特征膜则对应 $\pi_1(C)\to\Ldual$ 的局部系统。」

### E11 — 一页纸 S4「镜像对称（$I\leftrightarrow J$）」— **uphold，P2**

**裁定**：成立。KW 的镜像陈述是「同一个复结构 $J$ 下、在 $G$ 与 ${}^LG$ 两个模空间之间」：$S$-对偶给 $B_J(G)\cong A_K({}^LG)$，再复合 $\phi\mapsto\ii\phi$ 才得 $B_J(G)\cong A_J({}^LG)$。写成「$I\leftrightarrow J$」像是同一模空间上两个复结构互换，既不是原文陈述，也丢掉了 $G\leftrightarrow{}^LG$。

**最小改法**：S4 改为「$S$-对偶在二维 $=$ 镜像对称：$B_J(G)\cong A_J({}^LG)$（同复结构 $J$；先由 $S$ 得 $B_J(G)\cong A_K({}^LG)$，再复合 $\phi\mapsto\ii\phi$）」。

### E12 — 一页纸 M5「翻译器闭合」— **uphold，P2**

**裁定**：成立。KW 的承诺是单向构造（will show + roughly speaking：每个 $K$ 中的 A-膜「自动给出」一个 D-模），范畴等价只是转引更早文献 [41] 对某类全纯辛流形的结论；讲义 `07_dmod.tex:25` 也明确写「我们讲的是单向构造，不是函子性定理」。一页纸 M5 把单向构造升格成范畴层面的翻译并宣称闭合，与本仓 MAP 末尾自认的边界冲突。

**最小改法**：M5 改为「c.c. A-膜把每个 $K$ 中的 A-膜单向送成一个 $\mathcal{D}$-模（原文 will show + roughly speaking）；范畴等价只是转引 [41] 的一般结论——翻译器在物理上闭合，数学上不是定理。」

### F2 — MAP「$\Psi=\infty$ 时：$S$-对偶 $=$ 镜像」— **uphold，P2**

**裁定**：成立。原文分两步：$S$ 只给 $B_J(G)\cong A_K({}^LG)$（复结构不同、群互换），要得到镜像必须再复合 $\phi\mapsto\ii\phi$ 的旋转 $I$；原文还紧接着说这个 $I$ "not quite natural"、会把理论移出 $\mathbb{CP}^1g$ 那一族。MAP 节点把「$S$-对偶 $=$ 镜像」直接等号化，丢掉了 $I$ 这一步与 $I$ 的不自然性。

**最小改法**：MIR 节点改为「$\Psi=\infty$ 时：$S$ 给 $B_J(G)\cong A_K({}^LG)$；再复合 $\phi\mapsto\ii\phi$ 才得镜像（同复结构 $J$，B p.70）」。

### F3 — MAP 把 't Hooft 接到电特征膜/局部系统 — **uphold，P1**

**裁定**：成立。KW 的两条边是：Wilson 线 $\leftrightarrow$ 电特征膜（零膜，p.121 明写 eigenvalue of the Wilson loop operator），'t Hooft 线 $\leftrightarrow$ 磁特征膜（p.122 明写 't Hooft 改 $m_0$、磁特征膜是 $m_0$ 不同的分支之和；p.184 再说磁特征膜 = type F）。MAP 当前 `THT --> ELE` 把 't Hooft 接到「电特征膜 = 局部系统」，方向接错；`WIL --> EIG` 也不精确（Wilson 应直接接电特征膜）。

**最小改法**：改为 `WIL --> ELE`（Wilson $\to$ 电特征膜 = 局部系统）；新增 `MAG["磁特征膜 = type F 膜<br/>Hitchin 纤维 + 平坦 CP 丛<br/>B p.122/p.184"]`，`THT --> MAG`；`MAG --> EIGS`（Hecke 特征层）；删除 `THT --> ELE` 与 `ELE --> HECKE`（电特征膜不是 Hecke 特征层）。

### F1 — MAP「理论与 $t$ 无关，只依赖 $\Psi$」— **overturn**

**裁定**：不成立为事实错误。KW p.35/36 原话是 "really only depends on a certain combination $\Psi$ of $t$ and $\tau$"，节点标签与原文口径一致；「与 $t$ 无关」读起来像 $t$ 完全不进入，而 $\Psi$ 本身是 $(t,\tau)$ 的函数，属措辞松，不属事实错误。**不改**；如求稳可写「理论与 $t,\tau$ 只通过 $\Psi$ 相关」。
