# S3 验收报告（b）· SY02-150 ch10–ch13（§6–§9）

> 验收手：v150b（判断档，最高强度）｜日期：2026-12-13｜范围：`源码/chunks/ch10.tex`–`ch13.tex`（§6–§9）
> 底本：Genestier–Lafforgue, *Chtoucas restreints…*（arXiv:1709.00978，法文）；核对用 `工程文件/work/source_fr.tex`（字符 133370–170263）与 `工程文件/work/pages/p036–p045.txt`
> 依据：`通读笔记.md`、`chunks.json`、`glossary.tsv`、`definitions.tsv`、`疑点清单.tsv`、`updates/ch1[0-3].{di,defs}.tsv`、`contracts/ch1[0-3].{md,after.md}`
> 姊妹件：`工程文件/work/勘误表_b.tsv`（12 条）
> **版本锚**（验收期间 Lead 在并行改稿，结论以此刻为准）：ch10 `7046 B @15:15`、ch11 `9238 B @14:58`、ch12 `6127 B @14:54`、ch13 `11722 B @15:17`；装配稿 `源码/main.pdf` 46 页 `@15:18`。
> 说明：15:17 Lead 刚把 `propre` 全稿统一为「紧合」（ch06–ch09、ch13），15:18 重新装配；本报告已按新态复核。

---

## 一、方法（可复核）

1. **术语**：对 ch10–ch13 逐条 grep 正/误形（`chtouca`/`shtuka`、`邻近闭链`/`邻近链`、`一致化子`/`一致化元`、`划分`/`分划`/`分拆`、`融合`/`合并`、`巡游算子`、`造腿/灭腿`、`γ-因子`、`非分裂群`/`非分歧`、`上同调对应`、`主丛`），并回查 `glossary.tsv` 与 `definitions.tsv` 的定名依据。统计由 `_b_count_terms.py` 去注释后计次。
2. **结构**：① 用脚本把 ch10–ch13 的 `gather*`（含 `xymatrix`）逐个与法文源块做**归一化逐字符比对**（去注释、空白归一、`gather*`↔`gather`）；② 标题/小节与法文 `\section/\subsection` 序列对齐；③ 定理类环境**类型序列**逐条核；④ `\label`/`\eqref`/`\ref` 计数与装配解析；⑤ `\ysrc` 抽 ch11、ch13 各 5 段回查 `pages/pNNN.txt` 首句；⑥ `\zhnote` 来源标记。
3. **抽样对照 6 段**：ch10 §6 标题、(6.1) 段、ch11 `rem-dualite-LZ`、ch12 γ-因子公理、ch13 命题 8.1、ch13 §9 标题；只记「原文—译本—差异」。
4. **编译**：`python 工程文件/work/verify_chunk.py chNN`（改块后重跑）；ch12/ch13 因共享 itemize 另做成对编译 `_b_verify_pair.py`；全稿核对 `源码/main.log`（15:18 版）与 `main.pdf` 文本。

> 复现脚本留在 `工程文件/work/`：`_b_count_terms.py`（去注释计次）、`_b_cmp_blocks.py`（gather*/xymatrix 归一化比对）、`_b_verify_pair.py`（ch12+ch13 成对编译）。

---

## 二、术语 grep 结论（本范围）

| 要求 | 实测 | 判定 |
|---|---|---|
| `chtouca` 保留 | 16 处（ch10 8、ch11 3、ch12 1、ch13 4）；`shtuka` **0**（仅 `front/引言` 译注引术语表条目名时出现） | ✅ |
| `邻近闭链`（禁「邻近链」） | 改前 ch10 1 处「邻近链层」+ ch13 1 处「邻近闭链层」；**已改**，现「邻近链」**0**、全稿亦 0 | ✅（B-01 已改） |
| `一致化子`（禁「一致化元」） | 本范围 `uniformisante` **0** 次；`一致化元` 全稿 0 | ✅ 不适用 |
| `划分`（禁「分划」） | 改前 ch10「分划」1 处；**已改**，现「划分」3 处（ch10 1、ch11 2），`分划/分拆` 全稿 0 | ✅（B-02 已改） |
| `合并`(coalescence)／`融合`(fusion) 分工 | 法文 `coalescence` 本范围 **0**；`fusion` 仅 ch11 L47「isomorphismes de fusion」→「融合同构」，`合并` 0 | ✅ 分工正确 |
| `巡游算子` | 4 处（各块 1）；无「游走算子」 | ✅ |
| `造腿/灭腿` | 造腿 5、灭腿 5（ch10 3/3、ch11 1/1、ch13 1/1）；原文 `morphisme` 处作「态射」并加译注（ch10 L40），无「创生/湮灭」 | ✅ |
| `γ-因子` | 15 处（ch11 5、ch12 8、ch13 2）；无裸 Unicode `γ`、无「gamma/伽马」变体；ch11 L82 标题与正文统一 `$\gamma$` | ✅ |
| `非分裂群` | 1 处（ch13 §9 标题）+ 正文 2 处「非分裂」；`非分歧` 2 处（ch12 (vii)、§7.2）语义另属，未混 | ✅ |
| `上同调对应` | 11 处（ch10 9、ch11 2）；与「对应」（correspondance）区分使用 | ✅ |
| `主丛`（禁直留 torseur） | 本范围 `torseur` 仅见 ch10 源文件注释块（未译），正文 0 次 | ✅ 不适用 |
| 人名原样 | Cong Xue、Lomelí（重音与底本 p.42 一致）、Henniart、Gan、Ganapathy、Godement–Jacquet、Laumon–Rapoport–Stuhler、Artin、Dwork、Langlands、Deligne、Tate、Mirkovic–Vilonen、Demazure、Beilinson–Drinfeld、Dynkin、Borel、Hensel 均未音译 | ✅ |

**附带发现**
1. `level/niveau`：ch10 L34/L36 裸用「level」，ch11 L70 作「级（level）」，同一范围两种写法（B-06，待裁）。
2. `propre`：Lead 15:17 已全稿统一为「紧合」（ch13 由「正常性/正常基变换」改为「紧合性/紧合基变换」，ch11 原即「紧合前推」），本范围内已无冲突（B-05 已解）。

---

## 三、结构结论

1. **标题/小节 7/7 对应**：§6→「prop-mfz 的证明完成」、§7→「γ-因子」、7.1→「γ-因子系统的公理」、7.2→「唯一性」、7.3→「存在性」、§8→「带作用于上同调的结果加强」、§9→「非分裂群情形」。其中 7.1–7.3 法文即 `\subsection`，译本亦为 `\subsection`；节号 6/7/8/9 与底本一致（装配 TOC 实核）。
2. **非逐字标题 2 处**（既定体例，非误译）：§6 以 label 名代替底本的「命题 1.3」（Q58 施工指示，导读 L7 同用语）；§8 语序略拗但与导读 L7 一致（B-11、B-12，建议保持）。
3. **定理类环境类型不升不降**：本范围 8 个环境，类型序列 rem→lem→rem→rem→rem→rem→prop→thm；去掉 B-03 多出的那一条后为 rem→lem→rem→rem→rem→prop→thm，与底本 7 个环境（Remarque 6.1、Lemme 6.2、Remarque 6.3、Remarque 6.4、Remarque 7.1、Proposition 8.1、Théorème 9.1）的类型序列**完全一致**；无 thm/lem 互升、无定义类误用。
4. **编号**（`[section]` 共享，`\numberwithin{equation}{section}`）：装配后 §6 p36、§7 p39（7.1 p39、7.2 p40、7.3 p40）、§8 p41、§9 p41；注 6.1、引理 6.2、注 7.1、命题 8.1、定理 9.1 与底本逐一对上。**唯一偏差**：§6 的注因 B-03 整体 +1（底本 6.3/6.4 → 译本 6.4/6.5）。
5. **xymatrix/CD 数 4/4**：ch10 0、ch11 3、ch12 0、ch13 1，与 `chunks.json`（0/3/0/1）及法文源一致；`CD` 两侧均 0。ch11 三个 `gather*` 图与 ch13 的 (9.3) 三角图，归一化后与法文源**逐字符一致**（ch11 三图全同；ch13 图全同），未改行列、箭头与标签位移。
6. **`\ysrc` 抽查 10/10 命中**：ch11 取 p38（L3）、p39（L18）、p39（L49）、p39（L66）、p40（L70）——底本 p.38 末「La correspondance donnant l'action…」、p.39 首「Les correspondances donnant l'oubli de la partition」、p.39「Comme N^v est arbitraire」、p.39「Remarque 6.3. On voit que」、p.40 第 3 项，逐段对上。ch13 取 p42（命题 8.1）、p43（§9 标题）、p43（框架段）、p44（定理条目）、p45（证明），逐段对上。**抽样外另见 2 处**：ch11 L56 的锚 p.39 在底本并无对应文字（见 B-03）；ch10 L49 锚 38 而该段起于 p.37 末（B-04，提示未改）。
7. **`\zhnote` 13 条全部带来源**：ch10 2、ch11 4、ch12 4、ch13 3（每块 ≤4），格式均为「[来源：原文 §X，pN。…]」，无缺来源、无越界页号。
8. **`\eqref` 无 `??`**：本范围 `\eqref` 25 处、`\ref` 4 处；15:18 装配稿全 46 页**无一处 `??`**，跨块引用解析正确（命题 1.3、引理 1.4、命题 3.2、注 3.10、注 3.11、引理 4.1、(2.8)(2.9)(2.16)(2.20)(2.27)(2.28)、(3.20)）。原 Q04 的 `thm-intro` 已在 15:04 由 `front/引言.tex` 补标签而解决（现印「定理 0.1」）。
9. **编译**：ch10、ch11 `verify_chunk` → **PASS**（error=0 / overfull=0 / underfull=0 / missing=0）。ch12、ch13 单块 `verify_chunk` **必 FAIL**（error≥1），因两块共享一个 itemize、块界落在其内——成对编译 `ch12+ch13` → **PASS**（error=0 / overfull=0 / missing=0），装配稿 §8 该列表为 4 项，与底本 p.42 一致。全稿 15:18：error=0、Overfull=0、Missing=0、Underfull=2（均在 ch04，属 S3-a 范围 A-11，非判据项），仅 1 条 multiply-defined（ch03 原文自带的 `formule-rem-grassm-intro-loc`，属 S3-a 范围）。

---

## 四、抽样对照（6 段；只记「原文—译本—差异」）

1. **ch10 §6 标题**（底本 p.36）—「Fin de la démonstration de la proposition 1.3」（源为 `\propref{prop-mfz}`）→「prop-mfz 的证明完成」。**差异 1**：未展开为「命题 1.3」；与 Q58 施工指示及 `front/导读.tex` L7 一致，非误译（B-11）。
2. **ch10 (6.1) 段**（底本 p.36）—「On va construire, après certains choix, un élément [z_{m,s,I,f,(γ_i)}∈C_c(U_m\G(K)/U_m,Λ)] et on montrera à l'aide d'arguments globaux que le résultat ne dépend pas de ces choix.」→「在作某些选择之后，我们将构造一个元素 (6.1) 并借助整体论证说明结果不依赖于这些选择。」**差异 0**：(6.1) 公式体与其前「soit f une fonction…définie sur Λ」均逐字对应；同段第 2 项「partition」见 B-02（已改「划分」）。
3. **ch11 注 rem-dualite-LZ**（底本 p.38–39）—法文**整段以 `%` 注释**（source_fr.tex 146190–147554），底本不排印 → 译本排为正文「注 6.3」，含公式 (6.4) 与 [LZ19] 译注。**差异 1（重大）**：多出底本没有的整段；并致 §6 注编号 6.3/6.4→6.4/6.5、§1「由注 6.4」与底本 p.8「remarque 6.3」不符（B-03，高，待裁）。译文本身对该注释段忠实。
4. **ch12 §7.1 γ-因子公理**（底本 p.40–41）—(i) Naturalité/Somme directe/(iii) corps de classe/(iv) induction parabolique/(v) dépendance en ψ/(vi) Stabilité/(vii) Équation fonctionnelle；「c'est le facteur γ abélien de Tate」；(iv)「Soit M un sous-groupe de Levi de M」；(v) `|a|_F^{N(s-1/2)}` →「（自然性与同构）…（与类域论的相容性）…若 G 是环面且 ρ 是特征标，则它就是 Tate 的交换 γ-因子」；(iv) 照原文+译注；(v) 照抄 `|a|_F`。**差异 3（均底本疑点，非误译）**：①(iii)「它就是」指代略松（法文 c'est 指该因子）；②(iv) 的 M/M（Q70，B-08）；③(v) 的 `|a|_F`（Q74，B-07）。七条齐全、次序一致、公式逐 token 相同。
5. **ch13 命题 8.1**（底本 p.42–43）—「Proposition 8.1. Pour F_q,X,Ξ comme précédemment… l'opérateur d'excursion S_{I,f,(γ_i)} (construit grâce à [Xue20c]…et [Xue20d]…) agit sur lim H^{0,≤μ,O_E}_{N,J,V}|_{Δ(η)} par convolution à droite par z_{m,I,f,(γ_i)}.」→「命题 8.1. 对如前所述的 F_q,X,Ξ…巡游算子…通过右卷积以 z 作用在…上。」**差异 0**：此处原文无 `global`，译本也未加「整体」（与 §6 的「整体巡游算子」区分正确）；`prop` 类型、编号 8.1 正确。
6. **ch13 §9 标题**（底本 p.43）—「Cas des groupes non déployés」→「非分裂群情形」。**差异 0**（`non déployé`＝非分裂，glossary L100；`\label{cas-non-deploye}` 保留，ch01/front 的 `\ref` 正常解析，装配印「第 9 节」）。

**小结**：6 段中 **3 段有差异**（样本 1 体例、样本 3 重大、样本 4 三处底本疑点），**3 段零差异**；**样本 1/4 无语义错误**，样本 3 是「多出非底本内容」而非误译。

---

## 五、疑点逐条判定（本范围「待查/待裁/待装配」）

| 原 id | 位置 | 原状态 | S3-b 判定 | 依据 |
|---|---|---|---|---|
| Q04 | ch12 L40 引用 `thm-intro` | 待查 | **已解** | `front/引言.tex` 15:04 起含 `\label{thm-intro}`；15:18 装配印「定理 0.1」，全稿无 `??` |
| Q21 | cycles proches（本范围 ch10/ch13） | 待裁 | **已解** | 统一「邻近闭链」：glossary L59/L97 一致；ch10 1 处已改（B-01）；`definitions.tsv` L49 与 `通读笔记` §4 的旧称「邻近链」属文档层，建议 Lead 清理 |
| Q28 | uniformisante | 待裁 | **已解** | glossary L93 已定「一致化子／不写一致化元」；本范围 0 次 |
| Q35 | partition | 待裁 | **已解** | ch10 1 处已改「划分」；本范围现有 3 处全为「划分」，全稿「分划/分拆」已清零 |
| Q58 | §6 标题 | 已定 | **复核通过** | 节号=6；ch01/ch13 的「第 6 节」解析正确 |
| Q70 | (iv) M/M | 待裁 | **判定：保持原文** | 底本 p.41 与 src 同作 M；同句下文 `M̂→Ĝ`、`P` 以 M 为 Levi，疑为 G；改为 G 将与底本不符，译注已说明（B-08） |
| Q74 | (v) `|a|_F` | 待裁 | **判定：保持原文** | 底本 p.41 同；若加译注须重跑本块（B-07） |
| Q71 | γ 标题字形 | 已定 | **复核通过** | 全稿 `Missing character`=0；标题渲染「7. γ-因子」 |
| Q72 | 小节编号 | 已定 | **复核通过** | 装配 TOC：7.1/7.2/7.3、§8、§9 与底本一致 |
| Q73 | ch12/ch13 块界 | 待装配 | **已解（含新证据）** | 现 ch12 末为开口 itemize、ch13 首续「$I$，」；成对编译 PASS、装配 4 项；**单块 verify 必 FAIL 属设计所致**（B-09） |
| Q68 | 跨块 `\eqref` | 待装配 | **已解** | 15:18 全稿 0 处 `??` |
| Q59/Q60/Q61/Q62/Q63/Q64/Q65/Q66/Q67/Q69/Q75/Q76/Q77 | §6–§7 各条 | 已定 | **复核通过** | `\rappelref` 手写「回顾」；l''image 笔误按「它在 Z^I 中的像」；无腿/造腿·灭腿态射+译注；cohomique 笔误按上同调；level（级）；闭分层；注释段未译；引理 6.2 证明跨块续证且只在 ch11 收 `\cqfd`；ch10 无 xymatrix；`thm-intro` 已解析；`|a|_F` 之外的编号与引用逐条对上 |
| — | ch11 `rem-dualite-LZ` | **清单未收** | **新增：高，待裁** | 见 B-03：源文件整段注释、底本不排印，却进了正文并改变编号 |

---

## 六、勘误统计（详见 `勘误表_b.tsv`）

- 共 **12 条**：severity **高 1**（B-03）、**低 11**；无「中」。
- 状态：**已改 2**（B-01 邻近链层→邻近闭链层、B-02 分划→划分，均已重跑 `verify_chunk ch10` → PASS）；**已解 2**（B-05 propre 由 Lead 统一、B-09 块界）；**已判 1**（B-08）；**提示 2**（B-04 页锚、B-10 重复「整」）；**待裁 5**（B-03、B-06、B-07、B-11、B-12）。
- 本范围**未做**：重译整块、改 `main.tex`/`prefix.tex`/`refs.tex`、动 ch01–ch09 与 front。
- 改动留痕：原 ch10 备份在 `工程文件/work/_b_backup/ch10.tex.bak`；改后 `verify_chunk ch10` PASS。

---

## 七、未解项（需 Lead 或他人动作）

1. **B-03（唯一阻塞级）**：ch11 的 `rem-dualite-LZ` 是作者以 `%` 注释、底本不排印的整段，现行译本却排入正文（注 6.3），并连带导致 ①§6 注编号整体 +1（底本 6.3/6.4）；②§1 注 1.5 的「由注 6.4」与底本 p.8「remarque 6.3」不符；③与 `ch11.di.tsv` ch11-03「不译、有效 label 2 个」自相矛盾；④`refs.tex` L276 的 `luzheng` 仍注释，故只能文内写 [LZ19]。**二选一，须 Lead 定**：(A) 按 ch07/ch10/ch13 惯例整段 `%` 注释留档、正文删去（可恢复编号与回指）；(B) 确要收录则改标「编者注」、恢复 `\bibitem[LZ19]{luzheng}` 并同步 DI/编号说明。
2. **文档同步（建议 Lead 一次性处理）**：`contracts/ch12.after.md`、`ch13.after.md` 与 `updates/ch1[23].di.tsv` 仍写「ch12 末有临时 `\end{itemize}`、ch13 首有 `\begin{itemize}`、单块 verify PASS」，与现行「开口 itemize」方案不符；若不更新，后续任何人跑 `verify_chunk ch12/ch13` 都会误判为回归（B-09）。
3. **B-06 `level/级` 写法**：ch10 与 ch11 不一致，需 Lead 一票（Q24、S3-a A-09 同源）。
4. **B-11/B-12 两个标题**：建议保持现状（与 Q58 指示、导读一致）；若要求逐字对应再统一改。
5. **B-07/B-08 两处底本疑点**：建议保持照译；若 Lead 决定改正文，须同时删/改译注并重跑 ch12。
6. **术语表维护（文档层，不影响 PDF）**：`glossary.tsv` L90「coalescence 合并——底本 p.19 定义」与底本不符（全底本 `coalescence` 0 次，本范围只有 ch11 的 `fusion`）；`definitions.tsv` L49 与 `通读笔记` §4 仍作「邻近链」。

---

## 八、总评

**结论：有条件通过（B 档）——§6–§9 正文质量达标，但须先处置 B-03 方能定稿。**

- **术语**：12 项检查 **11 项通过**，1 项（`邻近链→邻近闭链`、`分划→划分`）经就地修正后通过；修正后全稿「邻近链」「分划」「一致化元」「shtuka（正文）」均为 0。唯一遗留是 `level/级` 的写法统一（非清单项，已列待裁）。
- **结构**：**9 个子项中 7 项完全通过，2 项各含 1 处偏差**（编号项受 B-03 牵连；`\ysrc` 项受 B-03/B-04 牵连）。标题 7/7 对应（2 个为既定体例的非逐字标题）；定理类环境类型序列与底本一致；xymatrix 4/4 且逐字符保真；`\ysrc` 抽查 10/10 命中；`\zhnote` 13/13 带来源；`\eqref` 全稿 0 处 `??`；ch12/ch13 跨块 itemize 经成对编译证实正确；全稿 error=0 / Overfull=0 / Missing=0 / Underfull=2（ch04）。
- **抽样**：6 段 **0 处语义/数学错误**；3 段有差异（1 段体例、1 段多出非底本内容、1 段属底本自身疑点）。
- **疑点**：与本范围相关的 24 条疑点中 **22 条判为已解/复核通过**（Q04、Q21、Q28、Q35、Q68、Q73 已解；Q58、Q71、Q72 与 Q59–Q67、Q69、Q75–Q77 复核通过），**2 条判为「保持原文」**（Q70、Q74），另新报 1 条（B-03，原清单未收）。
- **遗留**：1 条高（B-03，内容保真+编号回指）、2 条文档同步、1 条术语统一、2 条提示体例、2 条底本疑点，均不影响 §6–§9 的数学内容与可读性。

**建议**：先按 (A) 或 (B) 处置 B-03 并重跑 `verify_chunk ch11`，同时更新 ch12/ch13 交接卡，其余可随装配一并处理；处置后 ch10–ch13 即可放行进入终装。
