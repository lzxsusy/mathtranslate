# 2026-12-03 资料卡外部核验 · gB

核验人：gB（子代理）  
范围：5 张卡，n=7/9/17/18/20（records 顺序）  
只读：`datasets/**`；只写：`11_card_audit/daily_verify/2026-12-03/notes/gB.json`、`gB.md`

## 总表

| n | 卡 | verdict | issues | severity | 页码口径 |
|---|---|---|---|---|---|
| 7 | `dmod/concept/good-filtration` | pass | 0 | — | dmod.pdf PDF = 印刷 + 6（PDF p.16=印刷 p.10） |
| 9 | `dmod/concept/flat-connection` | pass | 0 | — | dmod.pdf PDF = 印刷 + 6（PDF p.141=印刷 p.135） |
| 17 | `ggl17/concept/tcdo-sheaf` | issue | 1 | minor | ggl17.pdf PDF = 印刷（p.60 页脚 60） |
| 18 | `fg20/deriv/examples` | issue | 1 | minor | fg20.pdf PDF = 印刷（p.56/64/68/71/75/77/79 页眉即页号） |
| 20 | `ggl27/concept/algebraic-boundary-condition` | issue | 1 | major | ggl27.pdf PDF = 印刷 + 1（PDF p.53 页脚“– 52 –”） |

**issue 合计：3 条（2 minor + 1 major）。** 页码问题均按“误差一页/同根因只计一次”处理；quote 的纯空格差异不单独立 issue，写入 notes。

---

## n=7 `dmod/concept/good-filtration` — pass（high）

- 卡文件：`datasets/dmod/cards/concepts/good-filtration.json`
- 主源：`datasets/_audit/third_party_2026-11-26/tmp/sources/dmod.pdf`
- 中译：`08_source_code/SY07-10_D-模的代数理论讲义（Miličić）/源码/chapters/chap1.tex`
- 页码：PDF p.16 = 印刷 p.10、p.17 = 11、p.18 = 12（页脚 10/11/12，偏移 +6）。卡 `pages [10,11,12]` 与 `pdf_pages [16,17,18]` 一致。
- 核验点：3.1 Lemma（好滤过定义 + GrM 有限生成 ⇔ FM 好）、3.2 Remark（稳定性可弱化为 (iv)'）、3.3/3.4 Lemma、3.6 Lemma（好滤过更细）、3.7 Corollary（Hilbert 多项式次数=维数）均逐字核对；`chap1.tex:347-441` 覆盖 3.1（:360）与 3.6（:428）。
- 未发现 issue；定义、公式、引理编号、Hilbert 多项式用法均一致。

复现（示例）：

```bash
pdftotext -layout -f 16 -l 18 datasets/_audit/third_party_2026-11-26/tmp/sources/dmod.pdf -
grep -n "3.1. Lemma\|3.6. Lemma\|3.7. Corollary" "08_source_code/SY07-10_D-模的代数理论讲义（Miličić）/源码/chapters/chap1.tex"
```

---

## n=9 `dmod/concept/flat-connection` — pass（high）

- 卡文件：`datasets/dmod/cards/concepts/flat-connection.json`
- 主源：`datasets/_audit/third_party_2026-11-26/tmp/sources/dmod.pdf` p.141–142（印刷 135–136）
- 中译：`08_source_code/SY07-10_D-模的代数理论讲义（Miličić）/源码/chapters/chap5.tex:66-110`（定理 5.2.1），`:132-134`（批注）
- 页码：PDF p.141 = 印刷 p.135（页眉“2. CONNECTIONS 135”）、p.142 = 印刷 p.136（页眉“136 V. HOLONOMIC D-MODULES”），偏移 +6；卡 `pages [135,136]` / `pdf_pages [141,142]` 正确。
- 核验点：定理 5.2.1 的四条等价（局部系、平坦联络、局部自由 D-模、局部幂零 ∇）、`Ψ^{-1}∘D_i∘Ψ=D_i+A_i`、由 `[D_i,D_j]=0` 推出的 `D_j(A_i)-D_i(A_j)=[A_i,A_j]`；“平坦/可积”与“局部系”对应均与原文/批注一致。
- 未发现 issue。

复现（示例）：

```bash
pdftotext -layout -f 141 -l 142 datasets/_audit/third_party_2026-11-26/tmp/sources/dmod.pdf -
grep -n "5.2.1\|D_j(A_i)\|integrable" "08_source_code/SY07-10_D-模的代数理论讲义（Miličić）/源码/chapters/chap5.tex"
```

---

## n=17 `ggl17/concept/tcdo-sheaf` — issue：1 minor（high）

- 卡文件：`datasets/ggl17/cards/concepts/tcdo-sheaf.json`
- 主源：`datasets/_audit/third_party_2026-11-26/tmp/sources/ggl17.pdf`（Meng-Chwan Tan, arXiv:1111.0691）
- 页码：PDF p.60 页脚 60、p.61 页脚 61，故 **PDF = 印刷页**；卡 `sources[1] pages [60]`、`sources[0] pages [61]` 正确。
- 已核：p.60–61 §5.1 在规范群取 Cartan 子群、X=G_C/B 时，胶合关系 (5.1)–(5.4) 与 [23] Lemma 4.4 逐字一致；p.61 “the underlying model describes, purely physically, the sheaf of TCDO’s on X” 逐字；A 条两条 quote 均逐字（卡 “Aa z” 与源 “Aaz” 仅下标空格差异）。

### Issue 1（minor，definition）

- `field`：`definition.text`
- `card_says`（去空白子串）：整段 `"text": "TCDO 层 Ω̂^{ch,tw}_X 是扭化手征微分算子层：局部是 βγ 系统，胶合时除坐标变换外还允许沿 h*（Cartan 方向）的扭曲，所以得到的是扭化手征微分算子层。当规范群取 T=T_C、X=G_C/B 时，模型的 A^a_z 正是 Ω̂^{1,cl}_X 的元素（[23] (4.20)），胶合关系 (5.1)-(5.4) 与 [23] Lemma 4.4 一致。"`
- 问题：末句把 A^a_z 直接说成 Ω̂^{1,cl}_X 的元素。源文 p.60 说 A^a_z 是 h* 复化的元素；p.61 说 A^a_z’s 与 H¹(X,Ω^{1,cl}_X) 的元素同构（Ω 无 hat；带 hat 的是 TCDO 层 Ω̂^{ch,tw}）。卡自身 `key_points` 第 2 条又写 “A^a_z∈h* 与 H¹(X,Ω^{1,cl}_X) 的元素一一对应”，前后不一致。
- 应改为：A^a_z 作为 h* 的元素，与 H¹(X,Ω^{1,cl}_X) 的元素一一对应（[23] (4.20)）。
- 证据（逐字）：
  - `ggl17.pdf` p.60 L23-25：`one can regard Aaz (where a = 1, 2, . . . , r) as an element of (a complexification of) h∗`
  - `ggl17.pdf` p.61 L1-3：`the Aaz ’s will be isomorphic to`
- 把握程度：高。TCDO 层定义、胶合公式本身没有问题，问题只在最后一句的层/上同调层级；给 minor。

---

## n=18 `fg20/deriv/examples` — issue：1 minor（high）

- 卡文件：`datasets/fg20/cards/derivations/examples.json`
- 主源：`C:/Users/admin/AppData/Local/Temp/dv1203/fg20_1805.00203v2.pdf`（arXiv:1805.00203v2，87 页）及同名 `.txt`（`pdftotext -layout`）
- 页码：PDF = 印刷页（p.56 页眉 56、p.64 64、p.68 68、p.71 71、p.75 75、p.77 77、p.79 79）。
- 已核：steps 1–6 与 §7–§10 对应；§7.1 (7.1) 的 Δ 公式在 p.57；§7.2 (7.2)–(7.4)、自由费米子与 K^{1/2} 自旋结构在 p.57–58；§8.1 四步 (i)–(iv) 在 p.68；GKO 恒等式 (8.8) 在 p.71；§10 的 Y_κ(G) 单链/非单链求和重数在 p.79。
- 8 条 `sources` quote 逐条归一化核对：s0–s4、s7 在标称页逐字；s5 的 “T k - images” 与源文 “T k -images” 仅多一空格（未计 issue）；s6 的实际页为 p.77（见 Issue 2）。

### Issue 2（minor，sources）

- `field`：`sources[6].pages`
- `card_says`（去空白子串）：`"pages": [76]`
- 问题：sources[6] 的 quote “An important open question is to describe explicitly the action of the duality groupoid on pairs (G, ω).” 实际在 **p.77**（页眉 77），不在 p.76；anchor `原文/pages/p076.txt` 也随之错一页。`gaps[0]` 同一句也写 “p76”，属同一根因，未重复计 issue。
- 应改为：`"pages": [77]`（anchor 改为 `原文/pages/p077.txt`）。
- 证据（逐字）：
  - `fg20_1805.00203v2.pdf` p.77：`An important open question is to describe explicitly the action of the duality groupoid on pairs (G, ω).`
  - `fg20_1805.00203v2.pdf` p.77：`This has not yet been done, as far as we know.`
- 备注：`gaps[0]` 还说该句“在文中被截断”，但 p.77 句子完整且后接上句；这属于同一处的表述问题，未单独立 issue（避免同根因重复计数），已写入 `gB.json` 的 checks/notes。
- anchor 可核查性提示：8 条 anchor 都写 `原文/pages/pNNN.txt`，仓库 `datasets/fg20` 与 `08_source_code/SY02-67...` 下均无该目录；本次用 PDF 对应页逐条复核，anchor 路径本身不能直接解析，未另计 issue。
- 把握程度：高。页眉 77 与上下文（§9.1 末、open question 完整句）都确认；给 minor。

复现（示例）：

```bash
pdftotext -layout C:/Users/admin/AppData/Local/Temp/dv1203/fg20_1805.00203v2.pdf /tmp/fg20.txt
grep -n "An important open question is to describe explicitly" /tmp/fg20.txt   # 附近页眉 77
grep -n "T k -images\|T k - images" /tmp/fg20.txt
```

---

## n=20 `ggl27/concept/algebraic-boundary-condition` — issue：1 major（high）

- 卡文件：`datasets/ggl27/cards/concepts/algebraic-boundary-condition.json`
- 主源：`C:/Users/admin/AppData/Local/Temp/dv1203/ggl27_1311.3167.pdf`（Mazzeo–Witten, arXiv:1311.3167v2，61 页）及 `.txt`
- 页码：PDF p.53 页脚 “– 52 –”，故 **PDF = 印刷 + 1**；按 `datasets/ggl27/notes.md` §0，本包 sources 用 PDF 页序，故 A 条 `pages [53]` 正确（= 印刷 p.52）。
- 已核：PDF p.51–53 §5.4 的 λ0∈(−1/2,0)、N̂(L) 满射/核非零、Ψ̂=s⁰Ψ̂₀+O(s^{λ0+3/2})、B_h 公式 (5.21)、Definition 5.5、rank 计算 (5.25) 均逐字；`rk V=½rk c⁸=4 dim c=dim W` 与 `dim W=3 dim h⊥+dim h⊥+dim h+3 dim h=4 dim c` 一致；命题 5.6/5.7/5.8 编号与陈述一致；“jσ=0 时无椭圆权”等见 p.51。
- A 三条 quote 均在 PDF p.53（=印刷 p.52）：
  - `allows us to call this an algebraic boundary condition`
  - `the rank of V is half the rank of c8`
  - `Then B is said to be an elliptic boundary condition for`

### Issue 3（major，sources）

- `field`：`sources[3].section`
- `card_says`（去空白子串）：`"section": "CAG 28 (2020) §4（代数边界条件的复述）"`
- 问题：CAG 28 (2020) 871–942（Mazzeo–Witten, “The KW equations and the Nahm pole boundary condition with knots”，arXiv:1712.00835）的 §4 是 **“Indicial operator”**，§4.1 是 **“Perturbations of Type I”**（PDF p.10 = 印刷 p.880；PDF p.14 = 印刷 p.884），不是“代数边界条件的复述”；全文 grep `algebraic boundary condition` **0 命中**。且 sources[3] 没有 quote（SCHEMA 要求 12–120 字符），不能按 anchor 回查。该 C 条无法支撑卡的定义/秩论证。
- 应改为：删除该 C 条；或改引 CAG 28 (2020) 中真正复述 algebraic boundary condition 的节（若存在），并补 12–120 字符逐字 quote。
- 证据（逐字）：
  - `cag2020.pdf` p.10（PDF 页；页脚 880）§4 标题：`4. Indicial operator`
  - `cag2020.pdf` p.14（PDF 页；页脚 884）§4.1：`4.1. Perturbations of Type I`
- 补充：CAG p.14 的正文是 indicial equation 的扰动分析（`Consider a solution (a, φ) to the indicial equation...`），与 ggl27 §5 的 algebraic/elliptic 边界条件不是同一主题；卡把该文当成“代数边界条件的复述”是来源层面的错误。
- 把握程度：高。CAG 原文标题与全文 grep 都确认；给 major（来源错误，不是数学结论错误）。

复现（示例）：

```bash
pdftotext -layout C:/Users/admin/AppData/Local/Temp/dv1203/cag2020.pdf /tmp/cag2020.txt
grep -n "Indicial operator\|Perturbations of Type I" /tmp/cag2020.txt
grep -in "algebraic boundary condition" /tmp/cag2020.txt   # 0 hits
pdftotext -layout -f 53 -l 53 C:/Users/admin/AppData/Local/Temp/dv1203/ggl27_1311.3167.pdf -
```

---

## 自检记录

- `gB.json`：5 条记录，n 顺序 `[7,9,17,18,20]`；每卡 checks=3；aspect 覆盖 sources/internal + definition 或 example；issues 非空 ⇔ verdict=issue。
- `card_says` 去空白后均为对应卡 JSON 原文子串（3/3 True）：n=17 整段 definition.text；n=18 `"pages": [76]`；n=20 `"section": "CAG 28 (2020) §4（代数边界条件的复述）"`。
- `evidence.quote` 均已用对应 PDF/text 归一化空白后 grep 命中；n=18 的 p.77 两条、n=20 的 CAG 两条、n=17 的 p.60/61 两条。
- 页码核验均以页脚/页眉为准，不按“卡说 PDF p.X”倒推。
