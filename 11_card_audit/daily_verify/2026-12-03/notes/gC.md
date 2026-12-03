# 2026-12-03 资料卡外部核验 gC

- 核验员：gc（外部核验）
- 范围：5 张卡（n = 3, 4, 5, 6, 10），按分配顺序
- 只读：`datasets/**`；只写：`11_card_audit/daily_verify/2026-12-03/notes/gC.json` 与 `gC.md`
- 规则：每卡 ≥3 checks 覆盖 A/B/C；issue 的 `card_says` 取卡 JSON 原文（含 JSON 语法）；evidence 逐字可在源文件 grep；找不到不硬凑

## 总览

| n | id | verdict | issues | confidence |
|---|---|---|---|---|
| 3 | `sy38/concept/automorphic-forms-functions-model` | issue | 1 minor | high |
| 4 | `sandvik25/concept/antispherical-quotient` | issue | 1 major | high |
| 5 | `gaiotto21/concept/symplectic-bosons` | pass | 0 | high |
| 6 | `whittaker/concept/global-whittaker-right-adjoint` | pass | 0 | high |
| 10 | `gaiotto16/concept/hitchin-moduli-space` | pass | 0 | high |

合计：2 条 issue（1 major + 1 minor）；3 卡 pass。

## 页码口径

页码口径先行核对，每卡 `notes` 也写入 `gC.json`。

| n | 源文件 | 印刷页 | PDF 页 | 关系与依据 |
|---|---|---|---|---|
| 3 | `datasets/_audit/third_party_2026-11-26/tmp/sources/anschuetz2020.pdf` | 30 | 30 | PDF = 印刷（页眉 `30 JOHANNES ANSCHÜTZ`；§4 自 p.24 起） |
| 4 | `08_source_code/SY02-40_Arkhipov–Bezrukavnikov等价（Sandvik BunG讲义）/工程文件/work/原文/fulltext.txt` | 6 | 6 | 文字抽取的页标记 `===== PDF p.6 =====`；页眉 `6 COLTON SANDVIK`；无 PDF 文件 |
| 5 | `08_source_code/SY02-63_亏格零解析几何Langlands的顶点代数构造（Gaiotto）/工程文件/work/pages/p009.txt` | 8 | 9 | 页脚 `– 8 –`；p001 为无页码题名页（PDF 1），印刷页 1 = PDF 2，故印刷 = PDF − 1 |
| 6 | `arXiv:1811.02468v6` PDF | 37 | 37 | PDF p.37 页眉 `37`；§4.6 起 p.37 |
| 10 | `08_source_code/SY02-61_S对偶边界条件与几何Langlands（Gaiotto）/工程文件/work/pages/p004.txt` | 3 | 6 | 首行 `===== BOOK PAGE 4 (PDF 6) =====`，页脚 `– 3 –`；p001 `BOOK PAGE 1 (PDF 3)` 页脚 `– ii –`、p002 `BOOK PAGE 2 (PDF 4)` 页脚 `– 1 –` ⇒ 印刷 = BOOK PAGE − 1 = PDF − 3 |

## n=3 `sy38/concept/automorphic-forms-functions-model` — issue（1 minor）

- 页码：ans PDF p.30 = 印刷 p.30（偏移 0）。
- 核过：p.30 Upshot 三条 bullet（z^{-k}、中等增长、Y\*φ=0）；k≥1 的 D'_{k−1} 存在唯一性；`M_k ≅ Hom(D'_{k−1}, C∞_mg)`；尖点全纯 ⟺ 中等增长（p.30 句 "is holomorphic at the cusps if and only of the function φf ... is of moderate growth"）。`definition`、`theorems`、`formulas`、三条 sources 均与源一致；卡把原文 typo 的 RHS `ϕ(g, g∞ z)` 改为 `ϕ(g, g∞)`，属等价修正。
- issue（minor，aspect internal，field `key_points[0]`）：
  - 卡：`模性 ↔ 左 GL2(Q)-不变、在尖点全纯 ↔ 中等增长、全纯 ↔ Y*φ=0（原文 p.30 的 Upshot 明列）`。
  - 源：三条 bullet 是 `ϕ(g, g∞ z) = z −k ϕ(g, g∞ z)`、中等增长、`Y ∗ ϕ(g, −) = 0`；原文随后按顺序说这三条 match `modularity, holomorphic at cusps, holomorphic`。左 GL2(Q)-不变由函数空间 `C∞(GL2(Q)\GL2(A))` 的定义自带，不是 Upshot 列出的条件；对应 modularity 的是 z^{-k} 变换。
  - 同卡 `theorems[0].statement` 的 (i) 与 `formulas[1]` 已正确写 z^{-k}，所以这是 key_points 单点的摘要错误，definition/theorem 不受影响。
  - 证据：p.30 `ϕ(g, g∞ z) = z −k ϕ(g, g∞ z) for (g, g∞ ) ∈ GL2 (A), z ∈ C× .`；p.30 `Note that by our discussion these conditions match the conditions ”mod-`（截断，逐字）。
  - 判定：minor；把握 high（源文本明确，且同卡正文可对照）。
- 备注：source quote 的 `diﬃcult` 为 U+FB03 连字，PDF 文本层为 ASCII `difficult`，属排版连字；第二条 quote 去掉了 `∈ C ∞ (` 的空格，逐字等价。

## n=4 `sandvik25/concept/antispherical-quotient` — issue（1 major）

- 页码：fulltext.txt 页标记 PDF p.6，页眉 `6 COLTON SANDVIK`；PDF p.6 = 印刷 p.6（无 PDF，只有 13 页文字抽取）。
- 核过：§2.6 的 `P_I = Perv(I\Fl_G)`、Serre 商掉由 `{IC_w | w ∉ W̃_ext}` 生成的子范畴、商函子 `P_I → P_I^asph`；反球模 `Z ⊗_{Z[W]} Z[W_ext]`（fulltext.txt:16–21 式 (1)）；定理 4.4.1(2)（fulltext.txt:668–671）。
- issue（major，aspect definition，field `definition.text`）：
  - 卡：`W̃_ext ⊆ W_ext 为在双边陪集 Ww 中取极小的元素集`；notation 写 `每个双边胞腔的最小长度代表元`；pitfalls[0] 写 `每个双边胞腔取一个`。
  - 源：§2.6（fulltext.txt:301）`Let fWext ⊆Wext be the subset of elements w which are minimal in Ww.`，`Ww` 是左陪集；工程译注 `源码/body1.tex:462` 明说 `$\Wf$ 是 $\Wex$ 中在每个左 $W$-陪集里取长度最小者`。
  - 影响：双边胞腔的极小代表元集与左陪集的不同，会改变被商掉的 `IC_w` 集合，定义范围随之改变。商构造本身（Serre 商）正确，反球模公式也正确，错的只是 `W̃_ext` 的陪集类型。
  - 证据：fulltext.txt:301 上述句；body1.tex:462 上述译注。
  - 判定：major；把握 high（英文原文 + 项目译注明说「左」）。
- 备注：`key_points[2]` 的 4.4.1(2) 句「穿过 `P_I^asph` 并成为全忠实函子」若读作 restriction 本身全忠实则不准确（全忠实的是分解出的 `P_I^asph → P_I^W`），措辞略含糊；因正式定理无误，未单列 issue，仅在 check detail 记录。

## n=5 `gaiotto21/concept/symplectic-bosons` — pass

- 页码：p009.txt 页脚 `– 8 –` = 印刷 p.8；p001 题名页（PDF 1）⇒ 印刷 = PDF − 1，p009 = PDF 9。
- 核过：L4 `Chiral symplectic bosons are the Grassmann-even analogue of 2d free chiral fermions:`；L5–11 βγ 两场维度 `1/2`、SL(2)/Sp(2n)；作用量 (2.1)；OPE (2.2) `Z^a(z)Z^b(w) ∼ ω^{ab}/(z−w)`；J (2.3) 给 `sp(2n)_{−1/2}` Kac-Moody；T (2.4) 与 Sugawara 一致。pitfall 的 `sl(2)_{−2}` 由 fulltext.txt:190 支持；「非手征才是真 CFT / 关联函数多值」由 fulltext.txt:503–505 支持。
- 判定：pass；confidence high。

## n=6 `whittaker/concept/global-whittaker-right-adjoint` — pass

- 页码：arXiv:1811.02468v6 PDF p.37 = 印刷 p.37（页眉 `37`）；§4.6 起 p.37。
- 核过：Corollary 4.6.5 的三含入（均带 `good at y`）、`all admit continuous right adjoints`、与 `!`-pullback/`*`-pushforward 交换；编号 4.6.5、§4.6、p.37 均对。记号 `Av^{Whit}_{*,glob}` 在 §4.7（英文本地源 `04_global.tex:687`，在 Corollary 4.7.6 之后；PDF §4.7 p.38）；§4.8 p.40 的 Proposition 4.8.3（`w.txt:2464`）与 e:Av duality 相符。
- 备注：quote② 的对应句在 p.38 proof 内（`w.txt:2283`），按 playbook §4.5.5「定义/记号/定理正文出现在 pages 之外才算错；续证句在别页不算」不构成页码 issue；`\on{Av}`/`\underline{y}` 与本地 `\Av`/`\ul{y}` 是宏/排版差，不是符号改变。
- 判定：pass；confidence high。

## n=10 `gaiotto16/concept/hitchin-moduli-space` — pass

- 页码：p004.txt 首行 `===== BOOK PAGE 4 (PDF 6) =====`，页脚 `– 3 –` = 印刷 p.3；p001/p002 页脚 `– ii –`/`– 1 –` 确认印刷 = BOOK PAGE − 1 = PDF − 3。
- 核过：p004.txt L18 `The moduli space MH(C, G) is an hyper-Kähler manifold.`；L24–31 扭量球 P1、ζ=0 复结构 I 等同 Higgs 丛、ζ=∞ 的 `\bar I` 共轭；L31–37 其他复结构等同 `Loc(C,G)`，Lax `Dζ = ∂A + ζ−1Φ, ¯Dζ = ¯∂A + ζ ¯Φ (1.3)`；L38–41 S-对偶↔SYZ，p005 续「same base / dual Abelian varieties」。卡 definition/theorem/key_points 均与源一致。
- 备注：原文 `an hyper-Kähler` 是笔误，卡在 pitfalls 里注明，非卡自身错误；`J,K` 是超凯勒标准记号，p.3 只明写 `I,\bar I`，由超凯勒定义隐含。
- 判定：pass；confidence high。

## 自检

- `json.load` 通过：顶层数组 5 条，n = 3,4,5,6,10，顺序与分配一致；`set` 分别为 sy0238/sandvik25/gaiotto21/whittaker/gaiotto16。
- 每卡 checks ≥3 且覆盖 A/B/C：n=3 5 条、n=4 5 条、n=5 4 条、n=6 4 条、n=10 4 条。
- `verdict=issue` ⇔ `issues` 非空：n=3/n=4 各 1 条，其余 0 条。
- `card_says` 去空白后是卡 JSON 原文子串：n=3 取第 19 行整行、n=4 取第 16 行整行；校验通过。
- 4 条 issue evidence 的 quote 全部在源文件命中：ans p.30 两条、fulltext.txt:301 一条、body1.tex:462 一条；`grep`/Python 子串均返回 True。

## 源文件与命令

```bash
# n=3
pdftotext -f 30 -l 30 -layout datasets/_audit/third_party_2026-11-26/tmp/sources/anschuetz2020.pdf -

# n=4
grep -n "minimal in Ww" "08_source_code/SY02-40_Arkhipov–Bezrukavnikov等价（Sandvik BunG讲义）/工程文件/work/原文/fulltext.txt"
sed -n '455,465p' "08_source_code/SY02-40_Arkhipov–Bezrukavnikov等价（Sandvik BunG讲义）/源码/body1.tex"

# n=5
sed -n '1,47p' "08_source_code/SY02-63_亏格零解析几何Langlands的顶点代数构造（Gaiotto）/工程文件/work/pages/p009.txt"
grep -an "sl(2)−2\|non-chiral\|relative CFT" "08_source_code/SY02-63_亏格零解析几何Langlands的顶点代数构造（Gaiotto）/工程文件/work/fulltext.txt"

# n=6
curl -L https://arxiv.org/pdf/1811.02468v6 -o /tmp/w.pdf
pdftotext -f 37 -l 38 -layout /tmp/w.pdf -
pdftotext /tmp/w.pdf /tmp/w.txt

# n=10
sed -n '1,41p' "08_source_code/SY02-61_S对偶边界条件与几何Langlands（Gaiotto）/工程文件/work/pages/p004.txt"
sed -n '1,20p' "08_source_code/SY02-61_S对偶边界条件与几何Langlands（Gaiotto）/工程文件/work/pages/p005.txt"
```

## 限制与未核

- n=4：本地无 PDF，只有 13 页文字抽取；页码按 fulltext 的 `===== PDF p.6 =====` 标记与页眉 `6 COLTON SANDVIK` 认定。`body1.tex` 是项目译文（非独立第二来源），只用来确认英文 `Ww` 的「左陪集」读法；英文原文本身已足够。
- n=6：英文 PDF 已下载核验；quote② 在 p.38 proof 续句，按 playbook §4.5.5 不算页码错。e-print 是单 gzip tex，`\Av_*` 在 /tmp/whit.tex:3534。
- n=3：`diﬃcult` 连字、原文 `if and only of` 与 RHS `z` 的 typo 均为源侧排版/笔误；卡已等价修正或保留，未按 B3 报。
- n=5：fulltext.txt 含二进制，用 `grep -a` 读取；页码以 p009 页脚为准。
- n=10：S-对偶↔SYZ 的完整陈述跨 p.3–p.4，卡 theorem 的 source 已写 `§1.1.1 / p.3–4`，sources.pages `[3]` 只覆盖两条 quote（均在 p.3），不构成 B1 覆盖错误。
