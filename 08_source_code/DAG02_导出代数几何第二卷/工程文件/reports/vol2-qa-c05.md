# 第 5 章（p232–251）独立审计报告

- 审计对象：`src/vol2/ch05/sec-05-intro.tex`、`sec-05-01.tex`、`sec-05-02.tex`（只读，未改动）
- 源文：vol2 p.232–251（3 单元：INTRO 232–234、S01 235–241、S02 242–251）
- 抽取：`build/tmp/ch05.txt`（20 页，995 行）
- 编译验证：`tools/check_chapter2.py ch05 --tag qa05 --units INTRO,01,02 --offset 0` → pass1/pass2 exit=0，**0 error 0 warning 0 缺字**，输出 `build/checks2/qa05/_check2_qa05.pdf`（17 页）
- 编号比对脚本：`build/tmp/qa_c05_numbers.py`
- 结论：**A 级 3 条、B 级 3 条、C 级 4 条**；编译层面干净，问题集中在「漏译两段」「`<∞Sch` 系列记号缺前缀」「一处公式把两个不同投影写成同一个」。

---

## 1. 覆盖率与编号一致性

| 项目 | 源文 | 译文 | 判定 |
|---|---|---|---|
| 段落号 `\pnum` | 48 个唯一值 | 46 个 | **缺 0.3.3、0.3.4** |
| 小节号 `\subrun` | 0.1–0.3、1.1–1.6、2.1–2.5（14） | 14 | 一致 |
| theorem | 0.2.2、1.6.4、2.3.2（3） | 3 | 一致 |
| proposition | 1.2.2、1.4.2、2.2.6（3） | 3 | 一致 |
| lemma | 1.1.4、1.1.6、1.6.2、2.1.3、2.1.5、2.1.7（6） | 6 | 一致 |
| corollary | 1.2.4、1.4.4、1.5.2、1.5.5、1.6.6、2.2.4、2.3.6、2.3.7（8） | 8 | 一致 |
| remark | 1.5.3、1.6.7（2） | 2 | 一致 |
| 编号公式 | (1.1)(1.2)(2.1)–(2.8) | 全在 | 一致 |

注：源文本章**没有 §2.8**（§2 只到 2.5.4，p250 结束，p251 为空白页），委派单里列的「§2.8」在本章不存在，已改为抽样 §2.4。

---

## 2. A 级（必须修）

### A1　漏译 §0.3.3、§0.3.4 两段（源 p235 顶部）
- 位置：`src/vol2/ch05/sec-05-intro.tex:123-126`（文件在 0.3.2 的第二个自然段后直接结束）
- 证据：源文 `build/tmp/ch05.txt:147-164`：
  - 0.3.3「Suppose now that X ∈ ^{<∞}Sch^{aff}_{ft}. In this case, we study the notion of formal moduli problem **under** X. By definition, this is an inf-scheme Y, equipped with a nil-isomorphism X → Y. We show that the data of such Y … is recovered from its values on … (^{<∞}Sch^{aff}_{ft})_{nil-isom from X} ⊂ (^{<∞}Sch^{aff}_{ft})_{X/} …」
  - 0.3.4「Note that when X = pt, for an object Y ∈ PreStklaft to be a formal moduli problem under X simply means that Y is an inf-scheme with red Y = pt. I.e., formal moduli problems under pt are the same as formal moduli problems over pt.」
- 交叉验证：`qa05` 输出 PDF 前 6 页均不含「0.3.3」「0.3.4」；`sec-05-01.tex:8` 却已写「引入给定预叠 $X$ 上以及 $X$ 下的形式模问题的概念」，说明「under X」的定义被整段丢掉，读者无从对照。
- 建议：在 intro 末尾补两段 `\pnum{0.3.3}`、`\pnum{0.3.4}`，约 9 行正文。

### A2　`\SchaFT` 宏缺 `<∞` 前缀（约 47 处）
- 位置：`sec-05-01.tex:2`（定义 `\providecommand{\SchaFT}{{}^{\infty}\Sch^{\mathrm{aff}}_{\mathrm{aft}}}`）、`sec-05-02.tex:2`（同）；intro 另有 5 处直接写 `{}^{\infty}\Sch^{\mathrm{aff}}_{\mathrm{aft}}`（`sec-05-intro.tex:107,113,119,124` 等）
- 证据：源文一律作 `^{<∞}Sch`。渲源图核对：
  - p235（`build/png/c05-p235crop.png`）：`(^{<∞}Sch^{aff}_{ft})_{nil-isom from X} ⊂ (^{<∞}Sch^{aff}_{ft})_{X/}`
  - p238（`build/png/c05-p238crop.png`）：`𝒳 = X ∈ ^{<∞}Sch^{aff}_{ft}`、`(^{<∞}Sch^{aff}_{ft})^{op} → Spc`
  - p240（`build/png/c05-p240crop.png`）：`(Ptd((^{<∞}Sch^{aff})_{nil-isom to X}))^{op}`（此处源文无 `ft` 下标）
- 现状渲染为 `∞Sch^{aff}_{aft}`（`qa05-p12.png`、`qa05-p14.png`、`qa05-p15.png` 可见），**丢了 `<`**，且源文在 `ft`/`aft`、有无下标之间本身不统一，译文一律取 `aff/aft`。
- 建议：改为 `{}^{<\infty}\Sch^{\mathrm{aff}}_{\mathrm{ft}}`（与 `src/vol2/part2-intro.tex:71,91,97` 的项目既有写法一致）；`ft`/`aft` 逐处照源文。

### A3　推论 2.2.4 把两个不同投影写成同一个（公式错）
- 位置：`sec-05-02.tex:189`
- 译文：`(\cX\xrightarrow{\mathrm{unit}}\cR),\qquad (\cX\underset{p_s}{\overset{p_t}{\rightleftarrows}}\cR),\qquad (\cX\underset{p_s}{\overset{p_t}{\rightleftarrows}}\cR)` ——第 2、3 项完全相同。
- 证据：源文 `build/tmp/ch05.txt:702-713`：「(X \xrightarrow{unit} R), (X \xrightarrow[ps]{unit}⇄ R), (X \xrightarrow[pt]{unit}⇄ R), and T(X/R)」——第 2 项只经 `p_s`，第 3 项只经 `p_t`。输出 PDF `qa05-p12.png` 亦显示两式相同。
- 建议：第 2 项写 `(\cX\rightleftarrows_{p_s}\cR)`、第 3 项写 `(\cX\rightleftarrows_{p_t}\cR)`（或 `\xrightarrow{p_s}` / `\xrightarrow{p_t}`），保留两投影之别。

---

## 3. B 级（应修）

### B1　段落被截断：「映射 (2.7) 是 ‖ 同构。」
- 位置：`sec-05-02.tex:371-373`
- 证据：源文 p247-248 为一句「Hence, by Chapter 1, Proposition 8.3.2, the map (2.7) is an isomorphism.」；译文 `…映射 (2.7) 是` 后空行另起一段 `同构。于是，构造 (2.6) 也是函子 (2.4) 的左逆。`。输出 PDF `qa05-p15.png` 第 5–7 行可见断行。
- 建议：合并为一个自然段。

### B2　译者注 4 的前提错误（原文两处 Z 记号并不同）
- 位置：`sec-05-02.tex:385` 脚注：「原文两处 $Z$ 记号相同；据文意…」
- 证据：源文 p248（`build/png/c05-p248crop.png`）明确写「the groupoid of maps **𝒵** → B_𝒳(ℛ) admits the same description as in Sect. 2.4.1 with **Z** replaced by **𝒵**」——原文正是用 Z（仿射测试概形）与 𝒵（PreStk_laft-def 中一般对象）两种字体区分的。
- 建议：删注，或改为「原文以 Z / 𝒵 两种字体区分 §2.4.1 的仿射测试概形与一般对象」。

### B3　2.2.5 一处 `\pnum` 后接标题的写法不统一（可并入版式规范）
- 位置：`sec-05-02.tex:214`（`\pnum{2.2.5}（关于群胚等变的 ind-凝聚层）`）、同类 `sec-05-02.tex:172`（2.2.2 例子）、`sec-05-02.tex:251`（2.3.3 一个例子）
- 证据：源文这些是 run-in 粗体小标题（`2.2.5. Ind-coherent sheaves equivariant with respect to a groupoid.`），译文改成紧随段号的全角括号标题，与本章其余 `\pnum` 段落风格不一致（其余段号后直接正文）。
- 建议：统一为「`\pnum{2.2.5}\emph{关于群胚等变的 ind-凝聚层}」式 run-in 标题，或统一不加标题。

---

## 4. C 级（建议）

| 编号 | 位置 | 问题 | 证据 |
|---|---|---|---|
| C1 | `sec-05-02.tex:445` | 「无穷小凝聚」与冻结表冲突 | `TERMINOLOGY.md:292`：infinitesimally cohesive — **无穷小内聚** |
| C2 | `sec-05-02.tex:132` | `G\mapsto B_X(G)` 用正体 `G`、`B_X`，原书作 `𝒢 ↦ B_𝒳(𝒢)`；同段 `\Omega_X`、`\Ptd(\Spc_{/X})` 亦为正体 | 源 p243-244「G ↦ B_X(G)」用花体；与本章其余 `\cX/\cR` 记法不一致 |
| C3 | `sec-05-02.tex:387` | `\widetilde{B_{\cX}(\cR_1)}` 波浪号覆盖整个 `B_𝒳(ℛ₁)` | 源 p248 为 `\widetilde{B}_𝒳(ℛ₁)`（只覆盖 B） |
| C4 | `ch05.tex:2` | 章标题「形式模」略生硬 | 原书 Chapter 5「Formal moduli」；建议「形式模问题」或保留英文，与 ch06「李代数与余交换余代数」的题名风格一致 |

补充（非缺陷，供 lead 裁定）：`sec-05-02.tex:286` 的译者注指出原书 `Grp(FormMod_𝒳) = FormGrpoid(𝒳)/diag_𝒳` 与 `§2.2.1` 的 `Grp(FormMod_{/𝒳})` 记号不一致——经渲图 p246（`build/png/c05-p246crop.png`）核实，**原书确实如此**，该注成立，可保留。

---

## 5. 抽样对照记录（6 段，逐句核）

1. **§0.1（0.1.1–0.1.2，p232–233）**：群胚定义、`R●∈Spc^{Δop}`、Segal 条件、`R = X×_Y X`、Čech 脉、「全忠实左伴随 + 像 = π₀ 满射」——与 `sec-05-intro.tex:9-36` 逐句吻合；`R●`/`ℛ●` 的正体→花体切换也与源文 p233（`build/png/c05-p233crop.png`）一致。
2. **§1.2（Prop 1.2.2 及 (1.1)，p236–237）**：三项 (a)(b)(c)、左 Kan 扩张、平方零扩张的推出图条件——与 `sec-05-01.tex:75-109` 吻合；`(1.1)` 的上下标正确。
3. **§1.6.4（环路函子等价，p241）**：`Ω_X: Ptd(FormMod/X) → Grp(FormMod/X), Y ↦ X×_Y X`、`B_X` 为逆、Cor 1.6.6、Remark 1.6.7（遗忘函子不保持筛余极限）——与 `sec-05-01.tex:395-430` 吻合；Lemma 1.6.2 证明的方块图与源文一致。
4. **§2.1（2.1.1–2.1.7，p242–244）**：Segal 两条件、(2.1) 图、(2.2) 收缩图、(2.3) `Grp(Spc/X)→Ptd(Spc/X)`、Lemma 2.1.7——与 `sec-05-02.tex:27-149` 吻合；仅 C2 的字体问题。
5. **§2.4（2.4.1–2.4.5，p247–248）**：(2.5)(2.6)(2.7)(2.8) 全部核对，(2.8) 的 `Maps_{FormMod_{𝒳/}}(𝒴₁,𝒴₂) → Maps_{FormGrpoid(𝒳)}(ℛ₁,ℛ₂)` 与 `\widetilde{B}_𝒳(ℛ₁) := B_{ℛ₂}(ℛ₁×_𝒳ℛ₂)` 语义正确；问题见 A3/B1/B2/C3。
6. **§2.3.4（定理 2.3.2 ⇒ 定理 1.6.4，p246）**：`Grp(FormMod_𝒳) = FormGrpoid(𝒳)/diag_𝒳`、`Ptd(FormMod_{/𝒳}) = (FormMod_{𝒳/})_{/𝒳}` 逐字核对（`c05-p246crop.png`），译文忠实，含原书自身的记号不一致。

## 6. 公式抽查（渲原图核对 6 个）

| 公式 | 源页/渲图 | 结论 |
|---|---|---|
| `(^{<∞}Sch^{aff}_{ft})_{nil-isom to X} ⊂ (^{<∞}Sch^{aff}_{ft})_{X/}`（(1.1) 邻域） | p235 / `c05-p235crop.png`、`c05-p235zoom.png` | 译文缺 `<`（A2） |
| `𝒳 = X ∈ ^{<∞}Sch^{aff}_{ft}`、`(^{<∞}Sch^{aff}_{ft})^{op} → Spc` | p238 / `c05-p238crop.png` | 同上（A2） |
| `(Ptd((^{<∞}Sch^{aff})_{nil-isom to X}))^{op} → ((^{<∞}Sch^{aff}_{ft})_{/X})^{op}`（Cor 1.5.2(b)） | p240 / `c05-p240crop.png` | 源文第一处无 `ft`，译文统一加了下标（并入 A2） |
| `Ω_X : Ptd(FormMod_{/X}) → Grp(FormMod_{/X})`（(1.2)） | p241 | 正确 |
| `Grp(FormMod_𝒳) = FormGrpoid(𝒳)/diag_𝒳`、`Ptd(FormMod_{/𝒳}) = (FormMod_{𝒳/})_{/𝒳}` | p246 / `c05-p246crop.png` | 正确（含原书不一致，已加注） |
| `Maps_{FormMod_{𝒳/}}(𝒴₁,𝒴₂) → Maps_{FormGrpoid(𝒳)}(ℛ₁,ℛ₂)`（(2.8)）、`T^*(Z̃●/ℛ●) ∈ Tot(Pro(QCoh(Z̃●)^−)^{fake}_{laft})` | p248、p249 | 正确 |

## 7. 与第 6 章接口核对

| 记号 | ch05 写法 | ch06 写法 | 判定 |
|---|---|---|---|
| `\Grp` | 15 处，如 `\Grp(\FormMod_{/\cX})`、`\Grp(\Spc_{/X})` | `\Grp(\Chevenh)`、`\Grp(\CocomCoalg^{\mathrm{aug}}(\bO))` | 同用 preamble `\providecommand{\Grp}{\mathrm{Grp}}`（`src/vol2/preamble.tex:297`），**无冲突** |
| `\Ptd` | 36 处 | 0 处 | preamble:307 定义，ch06 未用，**无冲突** |
| `\FormMod` | 多处 | 0 处 | preamble:305，**无冲突** |
| `\Omega_{\cX}` / `B_{\cX}` | 直接写 `\Omega_{\cX}`、`B_{\cX}` | ch06 写 `\Omega_{\Lie}`、`B_{\Lie}`（不同下标） | 字面宏不同但语义不冲突；建议两章统一「`\Omega_{X}`/`B_{X}` 即 X 上的环路/分类函子」的读法 |
| `\CocomCoalg` / `\CocomHopf` | **未出现** | 由 ch06 各文件 `\providecommand` 定义（`sec-06-04.tex:8`、`:10`） | ch05 不引用，**无冲突** |
| `\Monoid` | 5 处（`sec-05-01.tex:5` 自补） | 同名 `\mathrm{Monoid}`（`sec-06-01.tex:8` 等） | 展开相同，**一致** |
| `\IndCoh` | 21 处 | 多处 | preamble 定义，**一致** |

结论：两章共用宏无「同名不同展开」问题；唯一需要 lead 统一的是 `\Omega_X/B_X` 的下标风格（ch05 用花体下标 `\cX`，ch06 用 `\Lie`），属体例而非错误。

## 8. 术语/禁词/占位符扫描

- `操作子`、`方案`、`归纳概形`：**0 处**。
- 占位符（`??`、`？？`、`〔`、`【`、`TODO`、`FIXME`）：**0 处**。
- `\index`、`\usepackage`、`\chapter`、`\label`：正文三文件 **0 处**（仅 wrapper `ch05.tex:2` 含 `\chapter{形式模}\label{ch:5}`，属工程结构）。
- 首行 `% source:`：三文件分别为 `p.232-234`、`p.235-241`、`p.242-251`，与单元页范围一致。
- 冻结表术语抽查：幂零同构、inf-概形、形变理论、形式模问题、pro-余切复形、平方零扩张、筛余极限、Segal 空间/对象、群胚——均与 `TERMINOLOGY.md` 一致；唯一例外见 C1。

## 9. 修复优先级建议

1. A1（补 0.3.3/0.3.4）——影响完整性，必须先补。
2. A2（`<∞` 前缀，约 47 处）——一条 `sed` 即可，改完须重编译并抽查 p12/p14/p15 三页。
3. A3（Cor 2.2.4 两投影）——单点改。
4. B1（断段）、B2（注 4）——单点改。
5. B3、C1–C4——随下一次通读统一。

（本报告只做审计：未修改 `src/vol2/ch05/` 任何文件；`build/checks2/qa05/` 与 `build/png/c05-*.png`、`build/png/qa05-*.png` 为审计产物。）

---

## 10. 修复记录（2026-11-27 23:10–23:32，lead 授权后执行）

只改 `src/vol2/ch05/*.tex`；未动 `PROGRESS.md`、`preamble.tex`、其它章目录。

| # | 条目 | 改动 | 位置（修后） |
|---|---|---|---|
| 1 | A1 | 补译 §0.3.3、§0.3.4 两段（`under X` 的形式模问题定义；`X=pt` 时 under=over） | `sec-05-intro.tex:128-144`（`\pnum{0.3.3}` 在 128 行、`\pnum{0.3.4}` 在 139 行） |
| 2 | A2 | 全章 `{}^{\infty}\Sch` → `{}^{<\infty}\Sch`（裸写 12 处 + 宏定义 2 处 = 14 处前缀）；`\SchaFT` 定义与 8 处 `aft` 下标改 `ft`（源图 p235/238/240 均作 `ft`） | `sec-05-intro.tex:107,113,119,124`；`sec-05-01.tex:2` 及各使用处；`sec-05-02.tex:2` |
| 3 | A2 附带 | `{}^{\mathrm{red}}\Sch^{\mathrm{aff}}_{\mathrm{aft}}` → `..._{\mathrm{ft}}`（源 p238 作 `^{red}Sch^{aff}_{ft}`） | `sec-05-01.tex:253,259` |
| 4 | A2 反例 | §2.3.4 证明的 `\cX\in\SchaFT` 按源 p246（`Sch^{aff}_{aft}`，无 `<∞`）改成 `\Sch^{\mathrm{aff}}_{\mathrm{aft}}` | `sec-05-02.tex:278` |
| 5 | A3 | 推论 2.2.4 三项按源 p245 校正：`(𝒳\xrightarrow{unit}ℛ)`、`(𝒳\underset{p_s}{\overset{unit}{\rightleftarrows}}ℛ)`、`(𝒳\underset{p_t}{\overset{unit}{\rightleftarrows}}ℛ)` | `sec-05-02.tex:189` |
| 6 | B1 | 「映射 (2.7) 是」+「同构。」合并为一句 | `sec-05-02.tex:371-373` → 现 371 行内 |
| 7 | B2 | 注 4 改写为「原文以 $Z$（正体，仿射测试概形）与 $\mathcal{Z}$（花体，一般对象）两种字体区分」，第二处 `Z` 改 `\mathcal{Z}` | `sec-05-02.tex:385` |
| 8 | C1 | 「无穷小凝聚」→「无穷小内聚」（TERMINOLOGY.md:292） | `sec-05-02.tex:445` |
| 9 | C（撤回） | 原 C2「`G\mapsto B_X(G)` 应为花体」**经渲图 p244（`c05-p244crop.png`）核实原书即为正体斜体 G、B_X，译文无误**，撤回该条，未改 | — |

- 未改项：B3（`\pnum` 后接 run-in 标题的版式）与 C3（`\widetilde` 范围）、C4（章题「形式模」）属跨章体例，留给 lead 统一处理。
- 验证：`tools/check_chapter2.py ch05 --tag c05fix --units INTRO,01,02 --offset 0` → pass1 exit=0、pass2 exit=0，**0 error 0 warning 0 缺字**（日志 `build/checks2/c05fix/_check2_c05fix.log` 中唯一含 "error" 的行是 `Package: infwarerr ...` 的包信息行），PDF 17 页 `build/checks2/c05fix/_check2_c05fix.pdf`。
- 目检：`build/png/c05fix-p3.png`（0.3.3/0.3.4 与 `<∞Sch^{aff}_{ft}` 渲染）、`c05fix-p12.png`（推论 2.2.4 三项已区分 p_s/p_t）。
- errata：本轮 8 条追加到 `reports/errata-c05fix.tsv`（表头同 `errata-c04.tsv`）。
