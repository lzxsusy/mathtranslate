# agent4 核验证据摘录与定位（2026-12-22，n=16–20）

结果文件：`11_card_audit/daily_verify/2026-12-22/notes/agent4.json`（UTF-8，JSON 数组，n=16..20）。

本文件列出每条 issue 的**源文逐字摘录**与复现命令。凡 quote 中的空白（换行/多空格）在比对时用 `re.sub(r"\s+","",s)` 归一；除空白外未改动任何字符。所有非 `card` 类 evidence.quote 已用脚本对源文件归一化命中（bad quotes: 0）。

## 源文件与临时工作副本

- 仓库根：`D:\数译发布\gitee_shuyi`
- 临时目录（均仓库外）：`C:\Users\admin\AppData\Local\Temp\dv_20261222_4\`
- arXiv 下载：`whittaker_1811.02468v6.pdf`（82 pp.）、`bp_2509.18062.pdf`（134 pp.）；EMS PDF：`ems_18293.pdf`(Preface)、`ems_18295.pdf`(Introduction pp.1–6)、`ems_18294.pdf`(Contents)、`ems_18292.pdf`(Frontmatter)。
- 提取文本：`whittaker_p32.txt`/`whittaker_p33.txt`（pdftotext -layout）；`witten_pypdf_p19_20.txt`（pypdf 保留 ﬁ 连字）、`witten_raw.txt`（pdftotext -raw）；`laf_raw_13_14.txt`（pdftotext -raw）；`bp_full.txt`（pdftotext -layout）、`bp_pypdf_7_12.txt`（pypdf）。

## 复现命令（PowerShell / python，只读）

```powershell
# Lafforgue v4：印刷 p.14 = PDF p.14
pdftotext -f 13 -l 14 -raw "D:\数译发布\gitee_shuyi\08_source_code\SY02-148_约化群的chtoucas与整体Langlands参数化导引\工程文件\work\底本.pdf" -
# Whittaker v6：p.32/p.33
pdftotext -f 32 -l 33 -layout "$env:TEMP\dv_20261222_4\whittaker_1811.02468v6.pdf" -
# Witten v2：p.19-20（pypdf 保留 ﬁ；pdftotext 展开连字）
python -c "from pypdf import PdfReader; r=PdfReader(r'D:\数译发布\gitee_shuyi\08_source_code\SY02-93_Nahm与Bogomolny方程及几何Langlands（Witten）\工程文件\work\底本.pdf'); print(r.pages[18].extract_text()); print(r.pages[19].extract_text())"
# Beuzart-Plessis arXiv:2509.18062v1（PSPM 印刷页 = arXiv 页 + 2；原书 PDF 页 = 印刷 + 13）
pdftotext -layout "$env:TEMP\dv_20261222_4\bp_2509.18062.pdf" - | Select-String "Lemma 2.1|flag variety|One reason"
# Seidel：本地只有项目完整中译；原书 PDF 页 = SourcePage，印刷页 = SourcePage-8
Select-String -Path "D:\数译发布\gitee_shuyi\08_source_code\SY01-31_Fukaya范畴与Picard–Lefschetz理论（Seidel）\源码\chapters\chapter-i.tex","...\section-1.tex" -Pattern "操作子|余纤维性|分拆|稳定树"
```

## 逐卡 issue 与逐字摘录

### n=16  seidel/concept/operad  —  issue / medium

path: `datasets/seidel/cards/concepts/operad.json`；读过的页/行与页码口径见 agent4.json 的 `notes`。

#### issue 1：major — `theorems[0].source`

- **card_says**（卡 JSON 原文，归一化后为子串）：`"source": "原书 p.17 式 (1.18)、p.19 注 1.15"`
- **problem**：所引原书 p.17 式 (1.18) 是命题 1.12（同伦扰动引理）的递归定义，p.19 注 1.15 只在文献注记里提到『控制 A∞ 结构的操作子的“余纤维性”』；原书 p.7 明说不使用操作子语言。两处都没有陈述或证明『A∞ 操作子的代数满足 A∞ 关系』这条操作子理论定理，故 source 为误归因。
- **should_be**：删除该 source 归因，改为『标准 operad 理论（需另引一手文献，如 Stasheff 的 A∞ 操作子/Boardman–Vogt 的 resolution）』；若只保留 Seidel，只能作为 p.7『不用 operad』与 p.19『余纤维性』的旁证。
- **evidence**：
  - [tex] SY01-31.../源码/chapters/chapter-i.tex:4（\SourcePage{15}=印刷 p.7） : `这意味着我们不使用操作子（operad）或非交换几何`
  - [tex] SY01-31.../源码/chapters/section-1.tex:371-372（\SourcePage{25}=印刷 p.17，命题 1.12） : `还得到 $\F\circ\G$ 与 $\Id_{\B}$ 之间的同伦 $T$，其起始项是给定的 $T^1$。`
  - [tex] SY01-31.../源码/chapters/section-1.tex:383（印刷 p.17，式 (1.18) 之后） : `其中两个和式都对 $r\ge2$ 的分拆 $s_1+\cdots+s_r=d$ 求和。`
  - [tex] SY01-31.../源码/chapters/section-1.tex:406-407（\SourcePage{27}=印刷 p.19，注 1.15） : `可以由控制 $\Ai$ 结构的操作子的“余纤维性”推出抽象扰动引理的存在`
  - [pdf] EMS Press, Fukaya Categories and Picard–Lefschetz Theory – Contents（免费原件，2026-12-22 取） : `I   A1 -categories . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      7`

#### issue 2：major — `theorems[0].proof.steps[0].text`

- **card_says**（卡 JSON 原文，归一化后为子串）：`令 $\\mu^d:=\\Phi([K_d])$。$[K_d]$ 是 $\\mathcal A_\\infty(d)$ 的最高维胞腔，$\\deg[K_d]=d-2$，而 $\\Phi$ 是保次数的操作子态射，故 $\\deg\\mu^d=-(d-2)=2-d$。`
- **problem**：同一步里 $\deg[K_d]=d-2$ 与『$\Phi$ 是保次数的操作子态射』按定义给出 $\deg\mu^d=d-2$，不能等于 $2-d$；$\deg\mu^d=2-d$ 是 A∞ 代数的标准次数（Seidel (1.1) 的 [2-d] 平移），但未悬挂的胞腔链模型 $C_*(K_d)$ 顶胞腔次数是 $d-2$。模型与次数约定必须二选一修改，否则定理证明第一步无效，按卡自身约定甚至定理的『$\deg\mu^d=2-d$』无法由该 Φ 得到。
- **should_be**：把 $\mathcal A_\infty(d)$ 明确为 Stasheff 操作子的操作子悬挂（顶胞腔位于次数 $2-d$，例如 $s^{2-d}C_*(K_d)$ 或等价的重分次），或统一改用上同调分次（此时 $\deg\mu^d=d-2$ 而关系符号相应改写）；不能写『保次数 ⇒ $\deg\mu^d=-(d-2)$』。
- **evidence**：
  - [card] datasets/seidel/cards/concepts/operad.json theorems[0].proof.steps[0].text : `而 $\Phi$ 是保次数的操作子态射，故 $\deg\mu^d=-(d-2)=2-d$。`
  - [tex] SY01-31.../源码/chapters/section-1.tex:6-8（印刷 p.8，式 (1.1)） : `\mu^d_{\A}:\hom_{\A}(X_{d-1},X_d)\otimes\cdots\otimes\hom_{\A}(X_0,X_1)\longrightarrow\hom_{\A}(X_0,X_d)[2-d].`
  - [card] datasets/seidel/cards/concepts/operad.json theorems[0].proof.steps[0].text : `$[K_d]$ 是 $\mathcal A_\infty(d)$ 的最高维胞腔，$\deg[K_d]=d-2$`

#### issue 3：minor — `key_points[5]`

- **card_says**（卡 JSON 原文，归一化后为子串）：`原书刻意不用这套语言（p.7）：它把操作子的树形求和展开成分拆求和（式 (1.18)），以便逐项核对符号。`
- **problem**：原书 p.7 自述不用 operad 的理由是『有意使形式体系保持具体』（中译：『我们有意使形式体系保持具体。这意味着我们不使用操作子（operad）或非交换几何』）；式 (1.18) 本身是按分拆求和的递归定义。中译 L385（\SourcePage{26}=印刷 p.18）说的是相反方向：『可以把递归定义“展开”，写成涉及树的求和的直接表达式』。卡的『把操作子的树形求和展开成分拆求和（式 (1.18)）』以及『以便逐项核对符号』的动机均与原文不符/无据。
- **should_be**：改为：原书 p.7 为保持形式体系具体而不用 operad；p.17 式 (1.18) 给出命题 1.12 的分拆求和递归公式，p.18 才说可把该递归定义展开为（稳定）树的求和。
- **evidence**：
  - [tex] SY01-31.../源码/chapters/chapter-i.tex:4（印刷 p.7） : `此外，我们有意使形式体系保持具体。这意味着我们不使用操作子（operad）或非交换几何`
  - [tex] SY01-31.../源码/chapters/section-1.tex:385（\SourcePage{26}=印刷 p.18） : `为了使计算更具几何意味，可以把递归定义“展开”，写成涉及树的求和的直接表达式`
  - [tex] SY01-31.../源码/chapters/section-1.tex:383（印刷 p.17） : `其中两个和式都对 $r\ge2$ 的分拆 $s_1+\cdots+s_r=d$ 求和。`

未直接核到的方面：
- Seidel 英文原书 p.7/17/19 正文未能直接访问：本地只有项目完整中译；EMS Press 免费只放 Frontmatter/Preface/Contents/Introduction（印刷 pp.i–vi,1–6），Chapter I 不开放。因此三条来源的英文逐字原句未直接核，本卡结论据出版社目录+项目完整中译（Lead 已独立复核同一中译行）+卡内自相矛盾。


### n=17  sy02148/concept/chtoucas-stack  —  issue / high

path: `datasets/sy02148/cards/concept/chtoucas-stack.json`；读过的页/行与页码口径见 agent4.json 的 `notes`。

#### issue 1：minor — `key_points[2]`

- **card_says**（卡 JSON 原文，归一化后为子串）：`再在 §3 中细化为对 $W$ 函子的构造（定义 3.14）`
- **problem**：底本 arXiv:1404.6416v4 PDF p.14 与 source_en.tex L742 的交叉引用指向 definition 3.12（'The following definition will be made more canonical (and in particular functorial in $W$) in \defiref{defi-HNIW-can}'），不是 3.14。
- **should_be**：把『定义 3.14』改为『定义 3.12』（arXiv:1404.6416v4 编号）。
- **evidence**：
  - [pdf] 底本.pdf p.14（arXiv:1404.6416v4，pdftotext -raw） : `canonical (and in particular functorial in W) in definition 3.12.`
  - [tex] 工程文件/work/source_en.tex:742 : `The following definition will be made more canonical (and in particular functorial in $W$) in \defiref{defi-HNIW-can}.`

#### issue 2：minor — `provenance_note`

- **card_says**（卡 JSON 原文，归一化后为子串）：`据底本 §3（p14）定义 3.3 重写`
- **problem**：本卡的中心对象 Cht^{(I)}_{N,I,W} 是底本 §3 的 Definition 3.1（p.13-14，reduced DM stack），Definition 3.3（p.14）定义的是层 H^{≤μ}_{N,I,W}。provenance_note 写『定义 3.3』与本卡 title/definition 的主体不符，也与卡自身 aliases 的『定义 3.1』矛盾；应指定义 3.1（H 的定义 3.3 只对应卡中 formulas[0]/定义末句）。
- **should_be**：改为『据底本 §3（p.14）定义 3.1 重写』（保留『截断与取商才有限型』口径）。
- **evidence**：
  - [pdf] 底本.pdf p.13（arXiv:1404.6416v4，pdftotext -raw） : `Definition 3.1. We define Cht`
  - [pdf] 底本.pdf p.14（arXiv:1404.6416v4，pdftotext -raw） : `Definition 3.3. We set`
  - [tex] 工程文件/work/source_en.tex:705-714 : `\begin{defi} We define  $\Cht_{N,I,W}^{(I)}$ as the {\it reduced}  Deligne-Mumford  stack  over $(X\sm N)^{I}$ whose  points   over a scheme  $S$ over $\Fq$ classify`


### n=18  whittaker/concept/bun-nbx-strata  —  issue / high

path: `datasets/whittaker/cards/concepts/bun-nbx-strata.json`；读过的页/行与页码口径见 agent4.json 的 `notes`。

#### issue 1：major — `key_points[0]`

- **card_says**（卡 JSON 原文，归一化后为子串）：`把上界映射再要求在某邻域内可逆（是丛映射）`
- **problem**：原文 §4.2.1 只要求映射 (4.2) 在 x 的某个邻域上是 bundle map（向量丛态射）：(4.2) 是 (ω^{1/2})^{<λ∨,2ρ>}（线丛）→ V^{λ∨}_{P_G}(<μ,λ∨>·x)（Weyl 模向量丛，秩 dim V^{λ∨}≥1），一般秩 >1，丛映射不必可逆。把条件加强为『可逆』会错误缩小 (=μ·x) 开子叠（一般 λ∨ 时只有零截面可逆），是定义等价条件的实质走强；definition.text 与 summary 没有『可逆』，是对的。
- **should_be**：删去『可逆』：『把上界映射再要求它在 $x$ 的某个邻域上是丛映射（即 (4.2) 是到向量丛的正则态射）』，不要要求可逆/同构。
- **evidence**：
  - [pdf] arXiv:1811.02468v6 p.32 §4.2.1（pdftotext -layout；PDF=印刷 32） : `I.e., the map (4.2) is a bundle map on a neighborhood of x.`
  - [tex] 工程文件/work/原文/paper.tex:3038-3040（(4.2) 的源与靶） : `(\omega^{\frac{1}{2}})^{\langle \clambda,2\rho\rangle}\to \CV^{\clambda}_{\CP_G}(\langle \mu,\clambda \rangle\cdot x).`
  - [pdf] arXiv:1811.02468v6 p.32 §4.1.1（(4.1)：κ 是到 V^{λ∨}_{P_G}(∞·x) 的映射，V^{λ∨} 为 Weyl 模） : `(4.1)                                κλ̌ : (ω 2 )hλ̌,2ρi → Vλ̌PG (∞ · x),   λ̌ ∈ Λ̌+`

#### issue 2：minor — `sources[1].pages`

- **card_says**（卡 JSON 原文，归一化后为子串）：`"pages": [32]`
- **problem**：第二条 quote『Note that (BunN)_{=μ·x} is not quasi-compact.』在 arXiv:1811.02468v6 的 p.33 §4.2.4，不在 p.32；p.32 的 §4.2.1 只到 bundle map 一句/随后 4.2.2 开头，该句在页 32 文本中不存在（pdftotext p32 无 'quasi-compact'，p33 有）。
- **should_be**：sources[1].pages 改为 [33]。
- **evidence**：
  - [pdf] arXiv:1811.02468v6 p.33 §4.2.4（pdftotext -layout） : `4.2.4.   Note that (BunN )=µ·x is not quasi-compact.`
  - [tex] 工程文件/work/原文/paper.tex:3128-3130 : `Note that $(\BunNb)_{=\mu\cdot x}$ is \emph{not} quasi-compact.`

#### issue 3：minor — `sources[1].anchor`

- **card_says**（卡 JSON 原文，归一化后为子串）：`"anchor": "源码/chapters/04a_global.tex:71"`
- **problem**：anchor 写 源码/chapters/04a_global.tex:71，但 L71 是 \sssec{}（bun-nbx-strata 卡标注块 L70-76 的小节标题行，块内正文是 =μ·x 的定义 L73-75）；第二条 quote 的中译『注意 (BunNb)=μ·x 不是拟紧的』在 L129（位于 separate \sssec{} 之后、good-at-y 卡标注 L142 之前），L71 切不出该句。
- **should_be**：sources[1].anchor 改为『源码/chapters/04a_global.tex:129』（或 L127-L129）。
- **evidence**：
  - [tex] 源码/chapters/04a_global.tex:71 : `\sssec{}`
  - [tex] 源码/chapters/04a_global.tex:127-129 : `注意 $(\BunNb)_{=\mu\cdot x}$ \emph{不}是拟紧的。`
  - [tex] 工程文件/work/原文/paper.tex:3130 : `Note that $(\BunNb)_{=\mu\cdot x}$ is \emph{not} quasi-compact.`


### n=19  ggl09/deriv/dual-formula-218  —  issue / high

path: `datasets/ggl09/cards/derivations/dual-formula-218.json`；读过的页/行与页码口径见 agent4.json 的 `notes`。

#### issue 1：minor — `sources[1].anchor`

- **card_says**（卡 JSON 原文，归一化后为子串）：`"anchor": "A p.20 eq (2.17)"`
- **problem**：sources[1].quote『∂P ∨/∂σ∨is a Lie algebra element that is linear in σ∨』是 p20 式(2.18) 之后 d_i=2 特例段的首句（'An illuminating special case ... we pick Pi to be of degree 2 ... In this case, ∂P∨/∂σ∨ is a Lie algebra element that is linear in σ∨'），不是 eq (2.17) 处；式(2.17) 本身的陈述是 ∫_S P_i^{∨(2)}=(γ∨)^{-1}∂P_i∨/∂σ∨，前后没有这句。该 quote 是 steps[3]（d_i=2）的依据，而 steps[3].locator 已正确写 'A p.20 eq (2.18)'，可见 anchor 张冠李戴。
- **should_be**：sources[1].anchor 改为『A p.20 §2.11，(2.18) 后 d_i=2 特例段』（或『A p.20 after eq (2.18)』）。
- **evidence**：
  - [pdf] arXiv:0905.4795v2 p.20，(2.18) 后 d_i=2 段（pypdf 文本层） : `In this case, ∂P ∨/∂σ ∨ is a Lie algebra element that is linear in σ∨, and is in fact simply a multiple of σ∨.`
  - [pdf] arXiv:0905.4795v2 p.20，式(2.18) 后 d_i=2 特例段开头（工程文件/work/底本_full.txt） : `An illuminating special case of this result is the case that we pick Pi to be of de-`
  - [tex] 底本_full.txt 同段（p20） : `An illuminating special case of this result is the case that we pick Pi to be of de-`

#### issue 2：minor — `provenance_note`

- **card_says**（卡 JSON 原文，归一化后为子串）：`第 2–3 步的代入与齐次性检查是我补的（provenance B）`
- **problem**：provenance_note 的步骤归属与卡内实际不一致：卡中齐次性/γ∨ 重标度论证在 steps[3]，其 provenance 为 'A'，而且 Witten p20 末段原文确有该论证（'As the right hand side of eqn. (2.18) is homogeneous in σ∨ of degree d_i−1, a change in γ∨ can be absorbed in a rescaling of σ∨; the same rescaling works for all i.'），故注里说齐次性检查是作者补的（B）并把步号写成 2–3 是陈旧/错误；另外『在第 1 步注明订正读法』不实，steps[0].text 没有 ∨ 的订正说明，订正只在 gaps[1]。
- **should_be**：注明：steps[1]（代入后的指数代数）为作者补充（B），steps[2] d_i=2 特例与 steps[3] 齐次性为原文 p20 所有（A）；∨ 记号订正读法记在 gaps[1]，不是 steps[0]。
- **evidence**：
  - [card] datasets/ggl09/cards/derivations/dual-formula-218.json steps[3].provenance : `"provenance": "A"`
  - [pdf] arXiv:0905.4795v2 p.20 末段（pypdf 文本层，空白归一） : `As the right hand side of eqn. (2.18) is homogeneous in σ∨ of degree di − 1, a change in γ∨ can be absorbed in a rescaling of σ∨; the same rescaling works for all i.`
  - [card] datasets/ggl09/cards/derivations/dual-formula-218.json steps[0].text : `把 (2.17) $\int_SP_i^{\vee(2)}=(\gamma^\vee)^{-1}\partial P_i^\vee/\partial\sigma^\vee$ 代入 (2.16)。`


### n=20  sy02-158/concept/a1-spherical-variety  —  issue / medium

path: `datasets/sy02-158/cards/concepts/a1-spherical-variety.json`；读过的页/行与页码口径见 agent4.json 的 `notes`。

#### issue 1：minor — `sources[0].section`

- **card_says**（卡 JSON 原文，归一化后为子串）：`"section": "§2.1"`
- **problem**：该 source 的 pages 10-14 与 theorems[1] 的 Lemma 2.1 及证明并非全在 §2.1：Lemma 2.1 在原文 §2.2.3（arXiv p.12-13=PSPM p.14-15；本地 a1_notes.md 结构表亦记 '2.2.3 Lemma 2.1'）。section 只写 §2.1 会误导读者的定位（§2.1 只到定义/例子/2.1.4）。
- **should_be**：section 改为『§2.1；Lemma 2.1 见 §2.2.3』（保留 pages 对 §2.1 与 Lemma 的覆盖）。
- **evidence**：
  - [pdf] arXiv:2509.18062v1 p.12（PDF 文本抽取，PSPM 印刷 p.14） : `2.2.3. Lemma2.1.LetXbe aG-spherical variety (not necessarily quasi-affine or unimodular). Then:`
  - [pdf] arXiv:2509.18062v1 p.8 §2.1 标题/范围（pdftotext -layout） : `2.1. Definition and examples. In this subsection, we review the definition and basic properties of spherical varieties.`

#### issue 2：minor — `sources[0].pages`

- **card_says**（卡 JSON 原文，归一化后为子串）：`"pages": [10, 11, 12, 13, 14]`
- **problem**：卡 theorems[1] 的 proof.status='complete'，source 字段自述『证明见 p.14–15』，proof steps 概述的证明在 PSPM p.15（arXiv p.13）继续并结束（step (ii) 的 f 构造 'Let g, h and b be the Lie algebras...' 在 arXiv p.13=PSPM p.15；之后 determinant 论证到 □）。sources[0].pages 只到 14，未覆盖该证明所在 p.15。
- **should_be**：pages 改为 [10,11,12,13,14,15]（并相应把 pdf_pages 改为 [23,24,25,26,27,28]，印刷页+13）。
- **evidence**：
  - [pdf] arXiv:2509.18062v1 p.13（PSPM 印刷 p.15）proof 续 : `Let g, h and b be the Lie algebras of G, H and B respectively. Without loss`
  - [pdf] arXiv:2509.18062v1 p.12-13（PSPM p.14-15）Lemma 2.1 开始与证明 : `Proof. We may assume that k “ k is algebraically closed.`

#### issue 3：minor — `definition.text`

- **card_says**（卡 JSON 原文，归一化后为子串）：`等价地，对角作用在 $X\\times B$ 上有开 $G$-轨道`
- **problem**：原文 §2.1.1 的等价条件用 X×B，但原文紧接着定义 'where B stands for the flag variety of G'（旗簇 G/B，G 作用）；卡 notation 却把 B 定义为 'Borel 子群'，definition.text（及 theorems[0].statement）的 'X×B 的对角 G-作用' 没有说明此处 B 是旗簇。若按卡的 notation 把 B 当 Borel 子群，等价条件不是原文的（X×G/B 才正确）；形式化时对象类型会错。
- **should_be**：在该等价条件处补『此处 $B$ 指旗簇 $G/B$』，或改写为『$X\times(G/B)$ 在对角 $G$-作用下有开轨道』；notation 中同时区分 Borel 子群 B 与旗簇 G/B。theorems[0].statement 同句同步修改。
- **evidence**：
  - [pdf] arXiv:2509.18062v1 p.8 §2.1.1（pdftotext -layout 抽取；PSPM 印刷 p.10） : `G-orbit in X ˆ B for the diagonal action, where B stands for the flag variety of`
  - [pdf] arXiv:2509.18062v1 p.8 §2.1.1 定义首句 : `A G-variety X over k is said to be spherical if it is normal and any Borel`

未直接核到的方面：
- PSPM 112.3 出版的整本 PDF 本地不可得、出版社原页未直接核对：页码 10-14、pdf_pages 23-27 依赖工程 page_index.json/article_map.json 的 pdf_page=printed+13（其 page_note 称已逐页核页眉）；内容与 quote 用作者 arXiv:2509.18062v1 核（arXiv 页=PSPM 印刷页−2，由 arXiv p.8↔印刷10、p.12↔印刷14 的对应与 a1_notes 印刷页编号交叉确认）。故 confidence=medium。


## 自检摘要

- 5 条记录，n=16..20，date=2026-12-22；每条 checks ≥ 4 且覆盖 A/B/C；verdict=issue ⇔ issues 非空（5 卡均 issue：0 critical、3 major、10 minor）。
- card_says 去空白后均为对应卡 raw 的逐字子串（脚本逐条验证 True）。
- 非 card 类 evidence.quote 归一去空白后均命中对应源文件（脚本验证 bad quotes: 0）；`card` 类为卡内自证。
- 未修改 datasets/** 或任何现有文件；仅新建 notes/agent4.json 与 notes/agent4_evidence.md；未运行 git 写操作或 --append-ledger。
