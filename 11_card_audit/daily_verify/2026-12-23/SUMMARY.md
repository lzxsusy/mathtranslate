# 每日核验 2026-12-23

- 采样：20 张（首次 20 + 补样 0；确定性 seed=2026-12-23；抽样前 365 天内台账有效 id 438、库内合格卡 3842）。集分布：glc3 1、vl18 1、functoriality 1、sy0156 1、gtgl15 3、ggl30 1、whittaker 3、sy0255 1、sy02-31 1、hms_lnp757 1、hit06 1、ngo08 2、ggl45 1、pathintegral 1、be19 1。
- 结果：**pass 6 / issue 14 / unverifiable 0**；共 **49 条 issue**（critical 0、major 30、minor 19）。行级置信度：high 17、medium 3。
- ⛔ 立即处理：**无 critical 卡**。major 共涉及 12 张卡，见下方「major 速览」。
- 说明：本任务只记录、不修改 `datasets/**` 的卡或说明文字；所有处置留给人工按最小修复流程确认。

## 页码口径（本批实测）

- **glc3**：arXiv:2409.07051v1 实际 PDF 共 330 页，印刷页=PDF 页，本批 p.121–122；项目内 `origcheck.pdf` 是 324 页重排本，不能用于绝对 PDF 页码。
- **vl18**：`VL_ICM2018_beamer.pdf` 幻灯片页=PDF 页（p.17–18 本批；p.16 为叠/群胚铺垫）。
- **functoriality**：原 PDF=印刷页（p.49–50；本批无偏移问题）。
- **sy0156**：卡的 `sources.pages` 沿用中译成品印刷页脚口径（物理=印刷+3，本批讨论印刷 59–95 等）；核验主证据回到英文原 arXiv:2003.08909v3（其物理=印刷+3，但页序与中译不同，例如模式展开在原印刷 69/PDF 72）。卡 `book` 写英文原著而页/锚混用中译口径，是系统备注，未单独计 issue。
- **gtgl15**：实测原 arXiv v3 PDF=印刷+2（如物理 57 页脚 –55–），README/SCHEMA 所写 +1 少一页；卡内 pages/anchor 均用正确的印刷页码，无 `pdf_pages` 字段。
- **ggl30**：卡 pages 按 GGL/Brandeis 汇编 PDF 页序（含封面，PDF=印刷+1；[3]/[4] 对应原刊文印刷 p.2/3）；核验用 arXiv:math/9911050v1 原刊，公式 (2.2)–(2.3) 在 p.2、三重复合在 p.3、单位/对偶在 p.8。
- **whittaker**：arXiv:1811.02468v6 PDF=印刷页（偏移 0；本批 pp.10, 68, 75）。
- **sy0255**：arXiv:1302.2506v3 PDF=印刷页（pp.37–38；另查 p.28 §2.8.5）。
- **sy02-31**：卡写 AMS 论文集印刷页，约定印刷=PDF−13；未能取得 AMS 原书 PDF，改用作者 arXiv:2008.02998v3 最终排版 PDF/TeX 直接核对数学内容与引文。该 arXiv 版文章页不等于书页；书页 111/113 的定位线索未计为确认 issue（见下）。
- **hms_lnp757**：卡引 Springer LNP 757 印刷页 186/188/191（出版社 PDF 索引）；全文付费，只取得官方前两页预览。内容用作者 arXiv:math/0606241v3（metadata 明载 LNP 757）核验，arXiv 页与出版社页码不可混同。
- **hit06**：底本 PDF 页=印刷页（偏移 0；p.3、p.4）。
- **ngo08**：原 arXiv:0801.0446v3 PDF=印刷页（偏移 0；本批 pp.104–105、111–113、122–125、152–153）。
- **ggl45**：Frenkel–Ngô arXiv:1004.5323v2 PDF=印刷页（偏移 0；本批 pp.29–30、32–33、35）。
- **pathintegral**：李思作者主页 2025-12 初稿 PDF=印刷+1；卡 pages=[85,87] 与 pdf_pages=[86,88] 相符。
- **be19**：书页印刷=PDF−13（卡 pages=411、pdf_pages=424；中译锚 `ch07_03.tex:L312`）。底本只设 p-进 F；未把阿基米德域紧支性计入 issue。

## major 速览（12 张卡）

- **glc3/concept/g4-enhanced-duality**：定理把“带单位局部到整体”错误赋给 CT^{-,enh_co}_{co,?}；原文赋给 CT^{-,enh}_{co,?}。
- **vl18/concept/automorphic-space-hecke**：把 Aut 强制解释为截断/上同调版本，并误称它同时是 GL_n(R)/G(A) 表示空间；原页只是 Q_l 值尖点函数及 Hecke 作用。
- **sy0156/concept/toric-examples-affine-yangian**：ψ 的负指标归一化写错（漏 ψ_{-1}=1）；另有非逐字“引文”和缺页、二聚体措辞等 3 个 minor。
- **sy0255/concept/derived-satake-local**：命题 4.6.4 漏交换图结论；又把余局部化函子错认成 §2.8.5 的 Ψ 并说反伴随方向。
- **sy02-31/concept/cohomology-shtuka-moduli**：全卡 JSON 双重转义损毁 29 个字段；定理又误改 Λ 为 bar{Q}_l、漏 V 有限维及猜想 4.49 的自由 Λ-模条件，twist 边界反例错误。
- **hit06/concept/jacobian-self-duality**：θ 线丛次数误写 g−1 并给错 Pic⁰ 理由；主极化实为 χ=1/次数 1（g−1 是维数）。
- **ngo08/concept/anisotropic-open**：ψ-余不变量商式写错、Wψ 错认成 Iψ 的 Weyl 群；6.1.2/6.1.4 的归因、页码、证明状态等另有 5 个 minor。
- **gtgl15/concept/dual-torus-fibration**：把 Ω_I、τ 与纤维度规/Kähler 大小作无据关联且 τ↦1/τ 与 −1/τ 自相矛盾；定理漏偶数 N 的 K^{1/2} 限定，distinguished point 两点误并为一点。
- **ggl45/concept/g-pairs-moduli-stack**：漏 G 半单单连通前提，并把 μ 的支配余权所属对偶群写反；另有页码与 !/* 两个 minor。
- **pi/concept/time-slicing**：坑称 V 取左端/右端/中点必须统一否则不收敛；首阶 Trotter 混用仍收敛，这是约定而非必要性（置信 medium）。
- **ngo08/concept/support-theorem**：支撑定理两处漏掉 K 必须出现在 f_*Q_l 中；δ-正则不等式方向写反、A^ani 的 δ-正则性在正特征只是猜想、反向不等式并非平凡。
- **be19/concept/schwartz-bruhat**：把 Fourier 核 Φ_{ρ,ψ} 错称为定义 S_ρ 的“特征标/权”；实为 G(F)-不变分布（置信 medium，出版英文原章未直取）。

## 20 张判定总览

| # | 集 | id | verdict | confidence | checks | issues（critical/major/minor） |
|---:|---|---|---|---|---:|---|
| 1 | glc3 | `glc3/concept/g4-enhanced-duality` | issue | high | 7 | 1（0/1/0） |
| 2 | vl18 | `vl18/concept/automorphic-space-hecke` | issue | high | 8 | 2（0/2/0） |
| 3 | functoriality | `functoriality/concept/singularity-removal` | pass | high | 9 | 0（0/0/0） |
| 4 | sy0156 | `sy0156/concept/toric-examples-affine-yangian` | issue | high | 8 | 4（0/1/3） |
| 5 | gtgl15 | `gtgl15/concept/type-f-brane` | issue | high | 7 | 1（0/0/1） |
| 6 | ggl30 | `ggl30/concept/convolution-product` | pass | high | 7 | 0（0/0/0） |
| 7 | whittaker | `whittaker/derivation/coinv-h0-limits` | pass | high | 8 | 0（0/0/0） |
| 8 | sy0255 | `sy0255/concept/derived-satake-local` | issue | high | 8 | 2（0/2/0） |
| 9 | sy02-31 | `sy02-31/concept/cohomology-shtuka-moduli` | issue | high | 7 | 9（0/7/2） |
| 10 | gtgl15 | `gtgl15/concept/electric-eigenbranes` | pass | high | 7 | 0（0/0/0） |
| 11 | whittaker | `whittaker/concept/conventions-prestk` | pass | high | 6 | 0（0/0/0） |
| 12 | hms_lnp757 | `hms/concept/hochschild-cochain-complex` | pass | medium | 6 | 0（0/0/0） |
| 13 | whittaker | `whittaker/concept/appD-coinv-thm` | issue | high | 6 | 1（0/0/1） |
| 14 | hit06 | `hit06/concept/jacobian-self-duality` | issue | high | 6 | 2（0/1/1） |
| 15 | ngo08 | `ngo08/concept/anisotropic-open` | issue | high | 8 | 7（0/2/5） |
| 16 | gtgl15 | `gtgl15/concept/dual-torus-fibration` | issue | high | 8 | 6（0/5/1） |
| 17 | ggl45 | `ggl45/concept/g-pairs-moduli-stack` | issue | high | 8 | 4（0/2/2） |
| 18 | pathintegral | `pi/concept/time-slicing` | issue | medium | 7 | 1（0/1/0） |
| 19 | ngo08 | `ngo08/concept/support-theorem` | issue | high | 8 | 7（0/5/2） |
| 20 | be19 | `be19/concept/schwartz-bruhat` | issue | medium | 8 | 2（0/1/1） |

## issue 清单（49 条）

| # | 卡 | 字段 | severity | 一句话（问题与应作） | 证据定位 |
|---:|---|---|---|---|---|
| 1 | `glc3/concept/g4-enhanced-duality` | `theorems[0].statement` | major | 把伴随对第二个函子 CT^{-,enh_co}_{co,?} 也说成带单位局部到整体；原文 §8.6.4 说的是 Eis^{-,enh_co}_{co,*} 与 **不带 co 上标的** CT^{-,enh}_{co,?}。 | arXiv:2409.07051v1 p.122 §8.6.4；original.tex L10983–10984 |
| 2 | `vl18/concept/automorphic-space-hecke` | `key_points[0]` | major | 称尖点函数空间必须取截断/上同调版本；原幻灯片明确取 F_q 点集上的 Q_l 值尖点函数。 | VL18 beamer PDF p.17（considered as a set） |
| 3 | `vl18/concept/automorphic-space-hecke` | `definition.notation` | major | 称此 Aut 同时是 GL_n(R) 或 G(A) 的表示空间；所引定义只给出函数域上的 Q_l 函数空间及其 H_v 作用。 | beamer p.17–18 |
| 4 | `sy0156/concept/toric-examples-affine-yangian` | `definition.text` | major | 称无紧致 4-闭链时所有负指标 ψ 消失；实际 ψ^{(a)}_{-1}=1，只有 ψ^{(a)}_{n<-1}=0。 | arXiv:2003.08909v3 PDF p.72=印刷69，eq.(8.3)–(8.4)；TeX L3082–3089, L3121 |
| 5 | `sy0156/concept/toric-examples-affine-yangian` | `sources[0].quote` | minor | sources[0].quote 标成逐字英文引文，但原 TeX/PDF 中查无此句，是改写拼接；最近原句在 §10 总结，措辞与 gl_n／gl_{m\|n} 写法均不同。 | 原 TeX L6371；原 PDF p.131 |
| 6 | `sy0156/concept/toric-examples-affine-yangian` | `sources[0].pages` | minor | pages 覆盖有缺漏：遗漏模式展开/初条件 pp.60–61 与 C^3 整节 pp.63–65，因而两个展示公式和首例的页均未列，且 p.59 与本卡无关。 | 中译成品页脚核读；原 PDF p.72 等 |
| 7 | `sy0156/concept/toric-examples-affine-yangian` | `key_points[2]` | minor | 称广义 conifold 的周期箭图是 m+n 边形二聚体；原文说 brane tiling 由 m+n 摞六边形或正方形基本块组成，周期箭图是其对偶。 | 原 TeX L4541–4542（§8.3.2） |
| 8 | `gtgl15/concept/type-f-brane` | `theorems[0].source` | minor | 定理及其证明实际依据原书 §5.2 p.56（PDF p.58），却把 source 写成 A p.55；p.55 只给定义和对偶预期，且不在已列 pages [54,55] 内。 | arXiv:1506.04293v3 glalareal.tex L3107–3116；PDF p.58 页脚 –56– |
| 9 | `sy0255/concept/derived-satake-local` | `theorems[0].statement` | major | 命题 4.6.4 只保留“存在幺半函子”，漏掉原文同句的结论“使与 Sat(G)^naive_x 的图交换”。 | arXiv:1302.2506v3 p.37 Prop.4.6.4；TeX L3201–3213 |
| 10 | `sy0255/concept/derived-satake-local` | `definition.text` | major | 把 (4.5) 第一箭头认作 §2.8.5 的 Ψ 且称其为 Ξ 的左伴；原文第一箭头是对嵌入的左伴随余局部化，而 Ψ 是 Ξ 的右伴随且 IndCoh_N→QCoh。 | 同上 p.38；p.28 §2.8.5；TeX L2527–2529, L3240–3242 |
| 11 | `sy02-31/concept/cohomology-shtuka-moduli` | `definition.text` | major | 整个 JSON 的 LaTeX 系统性双重转义：29 个字符串字段、221 处解析后双反斜杠（213 个控制词+8 个花括号），全部相关数学文本在 MathJax/机器提取中损坏。 | 卡原文件 L11、L14、L24–26、L29–37 等；解析统计 29 字段 |
| 12 | `sy02-31/concept/cohomology-shtuka-moduli` | `theorems[0].statement` | major | 定理 4.45 把系数域写成 Λ=bar{Q}_l；原文明确 Λ=Q_l 并把参数叠视为 Q_l 上代数叠。 | arXiv:2008.02998v3 p.72，Xinwen_Zhu.tex L3245；中译 ch-a2-06 L253 |
| 13 | `sy02-31/concept/cohomology-shtuka-moduli` | `theorems[0].statement` | major | 定理 4.45 写“对每个 V∈Rep”，漏掉原文对 V 的有限维假设。 | 同定理 TeX L3246（for every finite dimensional representation） |
| 14 | `sy02-31/concept/cohomology-shtuka-moduli` | `theorems[0].proof.steps[0].text` | major | 定理 4.45 的证明骨架把构造的群代数写成 bar{Q}_l[cl R]；原文映射定义在 Q_l[cl R] 上。 | 同证明 TeX L3256 |
| 15 | `sy02-31/concept/cohomology-shtuka-moduli` | `key_points[0]` | major | 要点复述证明时同样把 Q_l[cl R] 改成 bar{Q}_l[cl R]，与原文系数域不符。 | 同证明 TeX L3256 |
| 16 | `sy02-31/concept/cohomology-shtuka-moduli` | `theorems[1].proof.steps[0].text` | minor | 证明注记称猜想 4.11 在 bar{Q}_l 时已知；原文该处是 Λ=Q_l，bar{Q}_l 属例 4.52 的 Iwahori 特殊情形。 | TeX L3346（另见 L3360） |
| 17 | `sy02-31/concept/cohomology-shtuka-moduli` | `theorems[1].statement` | major | 猜想 4.49 只剩公式，漏掉“V 是自由 Λ-模上的表示”及结论的典范 (H_K×W^I_{F,S})-等变同构。 | TeX L3306–3312，Conjecture 4.49 |
| 18 | `sy02-31/concept/cohomology-shtuka-moduli` | `definition.text` | minor | 定义段把全文设定写成 G 分裂；原文只设 G 为 F 上连通约化群，分裂只是部分例子中的简化假设。 | TeX L3219（§4.7 开篇） |
| 19 | `sy02-31/concept/cohomology-shtuka-moduli` | `pitfalls[2]` | major | 以“漏掉 twist 会使 b=1,μ=0 时也不成立”警示 Tate twist；原文恰在此情形断言公式成立，且 μ=0 时 twist 平凡、ν_b=0。 | TeX L3552、L3556；arXiv PDF p.79 |
| 20 | `whittaker/concept/appD-coinv-thm` | `sources[0].anchor` | minor | source.anchor :63 只指向“我们有如下结果：”这句引导语；所引同构及定理环境在 L67–86，确切引文在 L78。 | 11_appD.tex L63 对 L67–86/L78 |
| 21 | `hit06/concept/jacobian-self-duality` | `key_points[3]` | major | 称 θ 除子线丛次数为 g−1，并以此解释平移差落在 Pic⁰；主极化线丛 χ=1、极化次数 1（g−1 是 Θ 的维数），平移对 NS 平凡故对任意 L 均落 Pic⁰。 | Hitchin arXiv:math/0611524v1 p.3；自卡 key_points[0] χ=1 |
| 22 | `hit06/concept/jacobian-self-duality` | `key_points[2]` | minor | 称一般群 G 的 Hitchin 纤维是 Prym 簇；原文只说 many groups 与 Prym 相关，G2 纤维是两个 Prym 之交而非一个 Prym。 | Hitchin main.tex L77, L125；PDF p.2, p.4 |
| 23 | `ngo08/concept/anisotropic-open` | `key_points[0]` | major | 把 Wψ-余不变量写成 X_*/(X_*)^{Wψ} 有限；余不变量应为 X_*/((w−1)X_*) 型商，不是除以不变子群，按卡写法与“不变量为零”自相矛盾。 | arXiv:0801.0446v3 p.111；LF.tex L5856–5858 |
| 24 | `ngo08/concept/anisotropic-open` | `definition.text` | major | 把 Wψ 释为 Iψ 的 Weyl 群；原文 Wψ 是固定 cameral 覆盖分量的 W⋊Θρ 子群，Iψ 是其中由有不动点元素生成的正规子群。 | 原 PDF pp.104–105；LF.tex L5502–5510, L5532–5535 |
| 25 | `ngo08/concept/anisotropic-open` | `key_points[2]` | minor | 把引理 6.1.2 归因于 Faltings 半稳定约化；原证明用 4.11.2 的有限自同构群及 p∤\|W\| 的不动点子群约化性，Faltings 在随后 6.1.3 才引入。 | 原 PDF p.112；LF.tex L5882–5892 |
| 26 | `ngo08/concept/anisotropic-open` | `key_points[4]` | minor | 称 6.1.4 为“命题（Faltings）”；原文是 Lemme 6.1.4，位于 p.112。 | 原 PDF p.112；LF.tex L5894–5896 |
| 27 | `ngo08/concept/anisotropic-open` | `theorems[2].source` | minor | theorems[2].source 写原书 p.113；引理 6.1.4 实际在 p.112（p.113 是命题 6.1.5）。 | 原 PDF p.112；LF.tex L5894–5899 |
| 28 | `ngo08/concept/anisotropic-open` | `theorems[2].proof.gap_note` | minor | gap_note 称作者只述结论、未给证明；原文 p.112 在引理后立刻给出单行 Démonstration。 | 原 PDF p.112；LF.tex L5898 |
| 29 | `ngo08/concept/anisotropic-open` | `theorems[2].proof.status` | minor | proof.status 标为 cited，然而原文有可直接引用的单行证明，应作为已给证明记录而非仅引述结论。 | 原 PDF p.112；LF.tex L5898–5899 |
| 30 | `gtgl15/concept/dual-torus-fibration` | `key_points[3]` | major | 称 §3.4 用 Ω_I 与 τ 决定对偶环面度规、Im τ 控制 Kähler 大小；§3.4 的标题与内容只是全纯辛形式 Ω_I，不含 τ，τ 仅在印刷 p.70 脚注 24 出现为 Higgs 场伸缩倍数且被 scaled out。 | arXiv:1506.04293v3 PDF p.31=印刷29；PDF p.72=印刷70 脚注24 |
| 31 | `gtgl15/concept/dual-torus-fibration` | `pitfalls[0]` | major | 称对偶环面复结构由 Ω_I 与 τ 共同决定；原文只以 Poincaré 线丛对偶给出复代数环面，τ 仅作 Higgs 场伸缩且非本质，辛形式也不等于复结构。 | 同上 PDF p.31=印刷29；p.72=印刷70 脚注24 |
| 32 | `gtgl15/concept/dual-torus-fibration` | `definition.text` | major | 定义段写 S-对偶 τ↦1/τ，同卡 formulas[1] 写 τ↔−1/τ，缺负号且内部不一致；Witten 该节未给这条变换式。 | 同卡 definition.text 对 formulas[1]；PDF p.72=印刷70 的 τ 约定 |
| 33 | `gtgl15/concept/dual-torus-fibration` | `theorems[0].statement` | major | 定理无条件断言 SU(N) 与 PSU(N) 的对偶；原文明确说偶数 N 的朴素说法不能完全正确，须先选旋量结构 K^{1/2}，或按 [5] 带 B-field 修正。 | 原 PDF p.27=印刷25，eq.(3.10) 后 |
| 34 | `gtgl15/concept/dual-torus-fibration` | `summary` | minor | summary 称每个 Hitchin 纤维都是复环面；原文说 generically a complex torus，奇异纤维并未被断言为环面。 | 原 PDF p.24=印刷22 §3 开篇 |
| 35 | `gtgl15/concept/dual-torus-fibration` | `key_points[1]` | major | 把两个 distinguished point（唯一 f∈F 使 T\|_{f×F'} 平凡、唯一 f'∈F' 使 T\|_{F×f'} 平凡）误并成 F×F' 中唯一一个点。 | 原 PDF p.25=印刷23 dual tori 定义后 |
| 36 | `ggl45/concept/g-pairs-moduli-stack` | `theorems[0].statement` | major | 把 (4.3)⇔(4.5) 写成无条件等价；原文紧接 (4.3) 后显式假设 G 半单且单连通，再写各基本权截面的延拓等价。 | Frenkel–Ngô arXiv:1004.5323v2 p.30；PDF 与印刷页一致 |
| 37 | `ggl45/concept/g-pairs-moduli-stack` | `pitfalls[1]` | major | 称 μ 是 ^LG 的支配余权；原文 μ 是 G 的支配余权（等价于 ^LG/Ĝ 的支配最高权），ρ_μ 是 Ĝ 最高权 μ 的表示；类型/对偶弄反。 | 原 PDF p.30, p.32, p.35 §4.4 SL2 例 |
| 38 | `ggl45/concept/g-pairs-moduli-stack` | `formulas[2]` | minor | formulas[2] 把 (4.1)(4.2) 标成 p.30；两式实际在原 PDF/印刷 p.29 §4 开篇。 | 原 PDF p.29 的 (4.1)(4.2) 与 p.30 §4.1 起界 |
| 39 | `ggl45/concept/g-pairs-moduli-stack` | `key_points[3]` | minor | 要点称 Conjecture 4.1 断言 Δ_H^!(K) 纯 perverse；原 Conj.4.1 字面是对角线 *-拉回 Δ_H^*，!-版本在 p.20 另述（Verdier 对偶相关），不可混用 !/*。 | 原 PDF p.33 Conj.4.1；卡自身 sources[2].quote 也是 Δ_H^* |
| 40 | `pi/concept/time-slicing` | `pitfalls[1]` | major | 警示 V 取左端/右端/中点“必须全篇统一，否则中间项误差不收敛”；原文只固定用 V(x') 并声明一阶近似。各端点都是首阶近似，单步 O(δt²)，混用 N 步误差 O(Nδt²)=O(δt)→0，Trotter 极限相同；这是约定非收敛必要条件。 | Si Li 原稿 PDF p.86=印刷85（一阶近似）及 p.87–88；Lie–Trotter 估计 |
| 41 | `ngo08/concept/support-theorem` | `summary` | major | summary 对任意几何单反常层断言结论，漏掉原定理的核心前提：K 是出现在 f_*Q_l 中的几何单 perverse 层，支集 Z 是 S⊗_k kbar 的闭不可约子概形。 | Ngô arXiv:0801.0446v3 PDF p.125 Théorème 7.1.5 |
| 42 | `ngo08/concept/support-theorem` | `definition.text` | minor | 定义把 S,M 写成 kbar 上有限型光滑概形；原文是 k 上，f 为 k-态射，只有层片分解/支集在基变 S⊗_k kbar 上讨论。 | 原 PDF p.122, p.124–125 |
| 43 | `ngo08/concept/support-theorem` | `theorems[0].statement` | major | 定理 7.1.5 陈述只写 K 是支集为 Z 的几何单反常层，漏掉“出现在 f_*Q_l 中”及支集为闭不可约子概形；这会把命题扩大到任意几何单层。 | 原 PDF p.125 Théorème 7.1.5 |
| 44 | `ngo08/concept/support-theorem` | `theorems[1].proof.gap_note` | major | 推论 7.1.6 的 gap_note 把 δ-正则推出的不等式方向写反：应为 codim Z≥δ_Z，不是 δ_Z≥codim Z；与定理假设合并才是等号。 | 原 PDF p.124：Si P est δ-régulier … codim(Z) ≥ δ_Z；等价刻画 |
| 45 | `ngo08/concept/support-theorem` | `key_points[3]` | major | 要点称每个几何单层都如此且 Hitchin 的 A^ani “正是”δ-正则；推论只针对 f_*Q_l 中出现的几何半单层，而 P^ani 的 δ-正则性特征 0 已知、特征 p 只是猜想（仅有较弱 5.4.2）。 | 原 PDF p.125 Cor.7.1.6；p.152 §7.6.3 |
| 46 | `ngo08/concept/support-theorem` | `pitfalls[0]` | major | 坑称反向不等式对任意子概形都平凡；原文明确 codim Z≥δ_Z 对所有闭不可约 Z 成立当且仅当 P 为 δ-正则，是实质且对 Hitchin 正特征仍为猜想的内容。 | 原 PDF p.124 等价刻画；p.152 §7.6.3 |
| 47 | `ngo08/concept/support-theorem` | `theorems[2].proof.gap_note` | minor | 7.6.6 的 gap_note 称直接由 7.1.5 应用于 S=A^ani、Z=Ã_H；原文明确应用的是带 κ 分解的 Corollaire 7.1.18。 | 原 PDF p.152 §7.6.3；p.153 定理 7.6.6 前 |
| 48 | `be19/concept/schwartz-bruhat` | `definition.text` | major | 把 Φ_{ρ,ψ} 说成定义 S_ρ 的“特征标”；底本译文与作者讲座均说它是 G(F) 上不变分布／核，用于 Fourier 卷积 F_{ρ,ψ}(f)=\|σ\|^{−l−1}(Φ_{ρ,ψ}∗f^∨)，S_ρ 由 zeta／谱刻画，GJ 公式本身也非乘性特征标。 | ch07_04.tex L187–191；作者官方讲座笔记 §3.3 p.17；E1 出版原章未直取 |
| 49 | `be19/concept/schwartz-bruhat` | `key_points[2]` | minor | 要点称 Φ_{ρ,ψ} 是空间的“权”；同一对象是 Fourier 变换的 G(F)-不变分布核，不是权或特征标。 | ch07_04.tex L191；作者讲座笔记 §3.3 p.17 |

## unverifiable

- 整卡 `unverifiable`：**0 张**。
- **部分来源无法直取（不改变上述整卡判定，但须保留限制）**：
  - `sy02-31/concept/cohomology-shtuka-moduli`：AMS 原书 PDF 未取得；数学内容、引文和行号以作者 arXiv:2008.02998v3 最终排版 PDF/TeX 核对。译文页标及 arXiv 页眉提示书印刷页可能较卡 `sources[0].pages/pdf_pages` 后移一页；因无出版原书，未把该定位提示计为 issue。
  - `hms/concept/hochschild-cochain-complex`：Springer LNP 757 全章付费；官方预览仅到印刷 pp.153–154。定义、两条模型、定理、移位与循环同调条件由作者 arXiv:math/0606241v3 主稿核对通过，判 pass 但置信度 medium；出版社最终页码与可能的定理重编号未直接核。
  - `be19/concept/schwartz-bruhat`：World Scientific 英文原章 HTTP 403/付费，未直接逐字读取 E1。`Φ_{ρ,ψ}` 类型错误由工程中译底本（L187–191 等明称不变分布/卷积核）及作者官方 Berkeley 讲座笔记 §3.3 p.17（stable distribution）独立支持；判 issue、置信度 medium。出版英文措辞与阿基米德域紧支性未直接核。

## 本批可形式化提示

- **优先修复的阻断项**：`sy02-31` 先修 JSON 转义，再统一 Λ=Q_l、V 有限维/自由 Λ-模假设；`sy0255` 把 Sat(G)_x 与 Sat(G)^naive_x 的交换图及正确余局部化/伴随写入目标；`ngo08/support-theorem` 把 K∈f_*Q_l、支集闭不可约及正确的 δ 不等式写入命题，并区分特征 0/正特征的 δ-正则性。
- **通过卡**：`glc3` 的 g4 卡问题是定理范围；同卡定义、公式与 shift 仍可作路线图。`functoriality` 需三个映射域与 L01,L12 的类型，唯一分析假设是复合 L01∘L12 干净浸入。`ggl30` 的卷积应按 q 上下降定义，闭包依赖 m 的分层半小性；`whittaker/derivation` 的对偶化步骤要区分既是对偶又自对偶给出的左右伴随同构。`gtgl15/electric` 注意 eq(4.7) 的更强条件与零维膜例；`whittaker/conventions` 区分局部有限型函子条件与 Kan 扩张表述。`hms` 可作为几何形式化路线，但先补 Maps/形式流形的类型并保留出版社页码复核。
- **易误形式化**：`glc3` 不要把 CT^{-,enh_co} 与 CT^{-,enh} 合写；`vl18` 的 Aut 是普通 Q_l 尖点函数空间，不是可随意换取的某个上同调群；`sy0156` 必须保留 ψ_{-1}=1；`gtgl15/dual-torus` 保留 generic 纤维、两个 distinguished point 与偶数 N 的 K^{1/2} 条件；`ggl45` 固定 G 半单单连通且把 μ 正确类型化为 G 的余权/对偶最高权；`ngo08/anisotropic-open` 以 Wψ⊂W⋊Θρ 与余不变量商为准；`be19` 把 Φ 作为分布核而非特征标。

## major 清单（按严重度，供立即排修）

共 30 条 major，分布在 `glc3/concept/g4-enhanced-duality`（1）、`vl18/concept/automorphic-space-hecke`（2）、`sy0156/concept/toric-examples-affine-yangian`（1）、`sy0255/concept/derived-satake-local`（2）、`sy02-31/concept/cohomology-shtuka-moduli`（7）、`hit06/concept/jacobian-self-duality`（1）、`ngo08/concept/anisotropic-open`（2）、`gtgl15/concept/dual-torus-fibration`（5）、`ggl45/concept/g-pairs-moduli-stack`（2）、`pi/concept/time-slicing`（1）、`ngo08/concept/support-theorem`（5）、`be19/concept/schwartz-bruhat`（1）。无 critical，故不触发 ⛔ 立即处理升级；上述均建议下一轮人工确认后按最小修复流程处理。

## 质量闸门、复核与复现

- 运行命令（仓库根）：`python 11_card_audit/daily_verify/tools/check_daily.py --file 11_card_audit/daily_verify/2026-12-23/records.jsonl --sample 11_card_audit/daily_verify/2026-12-23/sample.json --append-ledger`。
- 实测结果：`checked 20 row(s): 0 error(s), 0 warning(s)`；`ledger appended: 20 row(s)`。无 warning 需解释。
- 独立复核：20 行齐全且 n=1..20；共 147 条 checks（每卡 6–9 条），A/B/C 三类覆盖；verdict=pass 的 6 卡 issues 必为空，issue 的 14 卡均至少 1 条；无整卡 unverifiable。
- 引文复核：所有 49 条最终 issue 的 `card_says` 去空白后均为对应卡 raw JSON 的逐字子串；所有 `evidence[].quote` 均按空白归一后在所声明的一手 PDF 文本层或原始 TeX 中命中（原始 TeX 以 arXiv e-print；PDF 用 pdftotext 文本层）。复现脚本与下载的原稿/解包源置于 scratch `dv_20261223_work/`，见同目录 `notes/evidence_recheck.md`。
- 证据分级：数学/出处的确认用 E1 原作者论文/原稿（arXiv 最终稿或作者公开 PDF）；卡自带 verification 只作线索；未使用 Wikipedia、博客、模型记忆或其他审计轮结论作证据。card20 的出版 E1 不可达限制已单独披露。
- 提交边界：只新增/修改 `11_card_audit/daily_verify/2026-12-23/**` 与追加 `11_card_audit/daily_verify/ledger.jsonl`；不触碰 `datasets/**`。工作树开工时已有大量无关改动，未纳入本次暂存/提交。
- 推送：本地 commit 后按用户指定 Windows 密钥命令推 `atomgit master:main` 与 `origin master`；如任一失败不 force，并在本文件追加失败原因、保留本地 commit。最终状态见任务回报。

