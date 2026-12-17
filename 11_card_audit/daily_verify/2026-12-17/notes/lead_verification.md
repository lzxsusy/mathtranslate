# 2026-12-17 每日核验 · lead 复核笔记

## 1. 作业方式与硬约束

- 仓库实际根：`D:/数译发布/gitee_shuyi`（`git rev-parse --show-toplevel` 确认；提醒中的 `C:/Users/admin/Desktop/数译发布/gitee_shuyi` 在本机不存在）。所有相对路径以该仓库根为准。
- 先完整读 `11_card_audit/DAILY_VERIFICATION_PLAYBOOK.md`，再运行 `python 11_card_audit/daily_verify/tools/sample_daily.py --n 20`，生成 `11_card_audit/daily_verify/2026-12-17/sample.json`（确定性，seed=2026-12-17；未手换卡）。
- 4 个 worker（verify-a/b/c/d）各初核 5 张，只写 `C:/Users/admin/Downloads/dv_scratch/` 下的草稿与笔记；`datasets/**`、仓库 ledger、git 均未被 worker 修改。最终 `records.jsonl` 由 lead 汇总、改写并逐条复核。
- **lead 亲自核对**：最终 20 行的每一条 `issue.card_says`（去空白后是否原卡 JSON 文本的逐字子串，共 36 条 issue）与每一条 `evidence[].quote`（连字/空白归一后是否命中一手来源，共 75 条 evidence，其中 1 条为 lafforgue02 页面图手工转写，lead 已自行渲染/目视印刷 p.22 核对公式与 `partout non nuls`）。脚本与完整逐条输出见同目录 `lead_verify_evidence.py`、`lead_verify_evidence_output.txt`（0 failures）。
- 复核命令：`python C:/Users/admin/Downloads/dv_scratch/verify_evidence.py`（整理后的副本为 `notes/lead_verify_evidence.py`；输出 `ALL card_says + evidence quotes verified ... 0 failures`）。
- 未使用 Wikipedia／博客／模型记忆／其他审计轮结论作为证据；卡自带 `verification` 只作线索，其中陈旧/自相矛盾者本身按 C4 记为 issue（n3）。E2 佐证本批未用于任何 issue。

## 2. 一手来源、页码口径（本批实际使用）

| 卡 n / 集 | 一手来源（实际打开的文件/URL） | 页码口径与核对点 |
|---|---|---|
| n1 grassmann | 官方 Clay Mathematics Proceedings Vol.14 全文 PDF：https://www.claymath.org/library/proceedings/cmip014c.pdf → scratch `grassmann_clay.pdf`（190 pp，2011，Teixidor i Bigas 章） | PDF 页 = 原书印刷页 + 9；PDF p.178=印刷169（章首），p.179=170（§2 定义），p.180=171（Prop 2.1），p.181=172（Prop 2.2）。卡 `pages_en=179` 正确。中译源 `chapters/ch09.tex` 不在仓（项目只留产出），`pages_zh=161` 未独立核对，属内部译稿，不影响英文一手源已核实的 pass。 |
| n2 sy02-158 | **未取得** Chaudouard, Introduction to the (relative) trace formula, PSPM 112.3 (2025), pp.235–311 的全文/相关页 | 卡自述 PDF 页=印刷页+13（印284→PDF297、印285→PDF298）；一手未核，仅中文译注页标记旁证，不升格。verdict=unverifiable。 |
| n3 glc | `langlands_src/chen-lin-glc-2023-notes.pdf`（与 `datasets/_audit/third_party_2026-11-26/tmp/sources/glc.pdf` 同一 85 pp 讲义）；中文译源 `08_source_code/SY02-33_…/源码/chapters/ch03.tex` L68–82；另下载 FGKV98 arXiv:alg-geom/9703022v2 `src_b/fgkv98.pdf`（35 pp）核 verification 断言 | glc PDF 页=印刷页（p.21 页眉 21，§3.4）。主公式与讲义 p.21 逐句一致（渲染页图确认指数为 −Σ_i(i−1)λ_i）；FGKV98 p.6 eq(2.3) 印 q^{+n(λ)}，p.21 Thm5.3 eq(5.6) 印 q^{−(μ,ρ)}，与卡/讲义的负指数书写并非「逐字一致」。 |
| n4 sy0255 | arXiv:1302.2506v3 PDF 下载 `src_b/gaitsgory-outline-gl2-v3.pdf`（96 pp，arXiv abs 确认 v3=2014-11-12 修订）；本地 `langlands_src/gaitsgory-outline-gl2-2014.pdf`（95 pp）同文互证；中文译源 `08_source_code/SY02-55_…/源码/chunks/s06.tex` | PDF 页=印刷页；§5.9.3 在 p.51，§5.9.4–5.9.6 与 Remark 5.9.7 在 p.52。sources quotes p.52 逐字；anchor L798–835（§5.9.6）、L837–853（Remark）准确。 |
| n5 sy0363 | HMV arXiv:1312.5746v3 底本 `08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/底本/SY03-63_底本_1312.5746.pdf`（47 pp） | PDF 页=印刷页+1；PDF p.9=印8（§3 (3.1) 引文），p.38=印37（(B.1) Mumford 引文），p.39=印38（α_i>5/6 ⇒ f,g 阶≥4,6；排除有理曲线/多点/闭环），p.40=印39（结论：为支撑非奇异 F-理论模型才必须有理、正规交叉、成树）。 |
| n6 ggl05 | Witten, Gauge Theory and Wild Ramification, arXiv:0710.0631v1（63 pp）；本地 `C:/Users/admin/Desktop/03_文献资料/文献库/06_文献合集/平板导入_2026-11-05/11_Notein 笔记与分区/习舞/witten文章如霜雪/GAUGE THEORY AND WILD RAMIFICATION 0710.0631v1_093925.pdf` | PDF 页=印刷页（p.40 页眉 40，p.41 页眉 41）；§5.1 p.40–41：式 (5.3)(5.4)(5.7) 在 p.40，twice/as much structure 与 increase 句在 p.41。 |
| n7 lafforgue02 | Laurent Lafforgue, Cours à l'Institut Tata…, IHES/M/02/45（2002），`datasets/_audit/third_party_2026-11-26/tmp/sources/lafforgue02.pdf`（57 PDF pp = 封面 + 56 印刷页） | **印刷页 = PDF 页 − 1**。PDF p.23=印22：Ω^r 定义、Proposition、完整同态定义（v_s partout non nuls、关系 Λ^s v_1=(∏_{t<s}ℓ_t^{(s−t)})v_s，均在印刷 p.22）。PDF p.24=印23：型 τ、ℓ_s=0 或 inversible、pré-chtouca itéré。文字层为 Type3 旧字体，lead 渲染 `lead_lafforgue_printed21/22/23.png` 目视核对。 |
| n8 sy0258 | Gaitsgory, Notes on Geometric Langlands: Categories over the Ran Space, 2010-12-02（19 pp），`langlands_src/gaitsgory-ran-space-categories-notes.pdf`；另下载作者主页公开同版 `src_b/Ran_mpim.pdf`（同 216352 bytes）互证；中文译源 `08_source_code/SY02-58_…/源码/chunks/s01.tex` L69–71/L73–77 | PDF 页=印刷页；p.2 §1.1.2 逐点张量积、§1.2.3 卷积；p.3 §1.3 H 与 Thm1.3.1；p.16 §5.2 说明 C_RanX 仍是 monoidal、并非 unital（技术词）。 |
| n9 whittaker | arXiv:1811.02468v6 PDF（82 pp，`daily_verify_src/1811.02468v6.pdf`；另解包 e-print 到 `src_c/whittaker_arxiv.tex`）；中文译源 `08_source_code/SY02-52_…/源码/chapters/00a_intro.tex` | PDF 页=印刷页，§0.1 p.3；TeX 行 684–688 对应引文/式(0.1)；中文 anchor 文件真实存在，L51 起该句（整句跨至 L54 属正常）。 |
| n10 benzvi_glc | David Ben-Zvi, What is the Geometric Langlands Correspondence about?, arXiv:2605.23167v1（2026-05-22，34 pp），`langlands_src/benzvi-what-is-glc-2605.23167.pdf` | PDF 页=印刷页；§5.2 标题/开头在 p.22，**全部 Θ-级数/局部-整体/factorization 句子在 p.23**（§5.3 也在 p.23 开始）。p.22 只有 relative Langlands、periods 的引入与 average 例，不含 Θ 定义句。 |
| n11 lawrge24 | LAWRGE 2024 Notes, Relative Langlands Duality, 2024-12-03, 73 pp；作者工作坊公开 PDF https://www.hwilliams.net/lawrge2024.pdf → `src_c/lawrge2024.pdf`（4,472,221 bytes，SHA256 8c4e546f…） | PDF 页=印刷页。p.1 §1.1：闭 n-维流形 Σ^n 给数、闭 (n−1)-维流形 Σ^{n−1} 给向量空间；p.2 空 n-维流形给单位，空 1-维 φ^1→1∈C、φ^0→C∈Vect；p.3 Example1.3：V,V∨、maps C→V⊗V∨→C、Z(S1)=dimV、trace mapping torus。与 `_dv_work` 旧文本抽取对照一致。 |
| n12 satake17 | Arun Debray, Fall 2017 Geometric Satake Seminar notes（38 pp，2017-12-16），作者主页 https://adebray.github.io/lecture_notes/f17_geometric_Satake.pdf → `src_c/f17_geometric_Satake.pdf`（658110 bytes，SHA256 3692fed1…） | PDF 页=印刷页。Thm8.1/8.3、Ex8.2、Remark 在 p.23；Thm8.4（原文错印 Harder Lefschetz）、Example8.5、Def8.6/8.11、TODO Lα 与结尾感言在 p.24；§10 非典范同构在 p.28、几何 Satake 用法 p.33。与项目原始页文本互证。 |
| n13 sy02146 | Gaitsgory, Recent progress in geometric Langlands theory, arXiv:1606.09462v2（22 pp），PDF `daily_verify_src/1606.09462.pdf`；另下载解包 e-print `src_c/sy02146_arxiv.tex`；中文源 `08_source_code/SY02-146_…/源码/chunks/c02.tex` L143–145 | PDF 页=印刷页；§2.2.3 L955 明言 I non-empty finite；§2.2.5 L983–987 定义 H_{V_I,M_I}；§2.2.7 p.8/TeX L1006–1013 粘三元组 (I,V_I,M_I) 且 M_I=(diag_φ)_!(M_J)。 |
| n14 seidel concept | Seidel, Fukaya categories and Picard–Lefschetz theory（EMS 2008），本地全书 PDF `C:/Users/admin/Desktop/03_文献资料/文献库/06_文献合集/平板导入_2026-11-05/11_Notein 笔记与分区/Seidel, Fukaya categories and Picard-Lefschetz theory.pdf`（334 pp） | PDF 页=印刷页+8。PDF157=印149（§11a 起），158=150（(11.1)(11.2)、Koszul、dualizing cokernel redundant 句），159=151，160=152（§11b Lemma11.2）；§11c=印154、§11d=印155。注意 `Downloads/daily_verify_src/seidel.pdf` 是另一篇 arXiv:math/0512597v1 论文，未使用。 |
| n15 yao17 | Zijian Yao, Notes on Local Langlands for GLn（Harvard fall 2017，36 pp），作者官方 https://people.math.harvard.edu/~zyao/notes/notes/LLC.pdf → `src_d/yao.pdf`（508736 bytes） | PDF 页=印刷页。p.23 §3.1.1–§3.1.2（π(s)、Asc_n、段、linked/precedes、(∗)、Example、π(Δ)）；p.24 Thm3.1(1) 长度页面图为 2^{m−1}（文本层误压成 2m−1），(3)(4) 唯一不可约商/(∗)-置换。 |
| n16/n17 hausel22 | Hausel, Enhanced mirror symmetry for Langlands dual Hitchin systems, Proc. ICM 2022 Vol.3 pp.2228–2249；本地 `08_source_code/SY05-29_…/源码/original/11-Hausel_Enhanced_mirror_symmetry_Langlands_dual_Hitchin_systems_ICM2022.pdf`（22 pp）；另 arXiv:2112.09455v2 PDF+TeX `src_d/hausel_arxiv.tex` 逐行互证 | 印刷页=PDF 页+2227。PDF p.9=印2236（到核心 C、3.1.1开头，末尾 We then have following），p.10=印2237（very stable 定义、Thm3.2、§3.1.2、Thm3.3、Def3.4），p.11=印2238（Thm3.5、Thm3.6=[29,Thm4.16,(5.18)]、§3.2 开头），p.12=印2239（Def3.7、Thm3.9、Thm3.10 开头），p.13=印2240（Thm3.10 公式与后面 (3.1)(3.2)）。 |
| n18 sy02147 | Vincent Lafforgue, arXiv:1803.03791v1（31 pp），`08_source_code/SY02-147_…/工程文件/work/底本.pdf`（443531 bytes）与同目录作者源 `source_en.tex`（121263 bytes）；中文 chunks | PDF 页=印刷页。§6 p.11；§7 p.13 source_en.tex L642–644 定义 H_{I,W}：middle-degree compact-support ℓ-adic intersection cohomology **of the fiber over a generic geometric point of X^I** 中的 **Hecke-finite subspace**；§8 p.18–19。 |
| n19 seidel correction | 同 n14 Seidel 全书 PDF p.191=印183（§12g 段末），以及当前译文源 `08_source_code/SY01-31_…/源码/chapters/section-12-gh.tex:8` | PDF 页=印+8；印183 页图为 `(z_3,…,z_d) ⊂ (∂D)^{d-2}`（实印 subset；文字层该字形为控制符），改为 `\in` 是类型修正；项目修订总表/报告只作 before/after 定位，不作外部证据。 |
| n20 raskin_lcft | Sam Raskin (notes Oron Propp), Lectures on Cohomological Class Field Theory, MIT 18.786 Spring 2016, `langlands_src/raskin-mit-18786-cohomological-cft-2016.pdf`（118 PDF pp） | **印刷页=PDF 页−4**：PDF100=印96 Lecture22 起，PDF104=印100，PDF105=印101 Lecture23 起（主情形 cyclic order p 且 ζ_p∈F），PDF107=印103（重新定义 Γ、Claim23.5、23.6 纯代数无 Chebotarev），PDF108=印104（选 w_i/T、Claim23.8、Claim23.9 仅 v∈S；Step3 另起不同 Γ），PDF109=印105（该 Γ⊆N(A_{F(√[p]x)}^×)），PDF110=印106（23.11 Sylow、正规 H≅Z/pZ），PDF111=印107。PDF103=印99 Theorem22.3 all extensions of global fields。 |

## 3. lead 对 worker 结论的采纳、纠正与严重度校准

1. **n1**：worker A 与 lead 独立核对官方 Clay PDF 均为 pass；采用 lead 版本记录（caveat 写在 notes）。
2. **n2**：worker B 穷尽可得渠道仍无英文一手全文/相关页，判 `unverifiable/low`，记录其尝试与仅二手中文译注旁证；0 issue。
3. **n3**：worker B 指出主陈述与讲义 p.21 一致但卡内 `verification` 自相矛盾/时间倒置。lead 下载版 FGKV98 p.6、p.21 复核正/负指数与 q^{−(μ,ρ)}，采纳 3 条 minor（均为 C4 verification 层；不是主定义/公式错误）。lead 把主要 evidence 中的卡内公式引文改为 formulas[0] 的精确解码值（原 worker 版本把 `\operatorname{Tr}` 写成 `\Tr`，不逐字）。
4. **n4**：采纳 2 条 minor（§5.9.5→§5.9.3；summary「注末」→§5.9.3）。正文主定理与两处逐字引文/anchors 正确，不升严重度。
5. **n5**：worker A 判 pass；**lead 改判 issue/high，加立 1 条 major（key_points[2]）**。原因：原文附录 B 的树/有理/正规交叉结论明确冠以「in order to support a nonsingular F-theory model」并来自 −K_B Zariski 负部 α_i>5/6 的排除；A 正定（Mumford–Grauert）本身只给解析可收缩，不排除闭环/非有理（反例：三条 −3 有理曲线的三角，A 特征值 1,4,4 正定但含闭环）。这是缺失关键前提/错误归因，影响全卡核心物理-数学判据，非风格问题。lead 自行核验 3 条 HMV 证据引文命中 PDF pp.39,39,40。
6. **n6**：采纳 worker A 的 1 条 major（steps[2].text 将 dim M^{[n]} 说成目标 (5.4) 的两倍，实际只 n-增量翻倍，差 (g−1)dimG；终式 result 正确）。summary「M_H 需要…」/pitfalls[0]「给出两倍维数」若按总维数读亦不准确，但与已报 steps[2] 同一压缩措辞根因，worker 列为 non-blocking；lead 不再重复立项，仅在此记明。
7. **n7**：采纳 worker B 的 1 major（definition.text 缺 v_s partout non nuls 与定义关系 Λ^s v_1=(∏_{t<s}ℓ_t^{s−t})v_s；仅「若干相容条件」定义过弱/不可形式化）+1 minor（provenance_note 把 Ω^r 爆炸页 PDF p.23 当作印刷 p.23；实为印刷 p.22）。lead 亲自渲染/读取印刷 p.21–23 页图确认公式；证据含 1 条手工页面图转写，已在脚本中标注 manual_image。
8. **n8**：worker B 曾拟立 2 条 major；**lead 复核后不采纳，改回 pass/high，0 issue**。理由：(a) 原书 p.3 的 H(RanX,−) 对称幺半结构是紧接 §1.2.3 的卷积结构（以 H 为结构函子把 Vect 视作 D(RanX)-模），逐点张量积仅是 p.2 §1.1.2 的另一个结构且通常整体上同调对同分量 ⊗^! 不幺半；卡 key_points[0]「关于卷积幺半」正确。(b) p.3 Remark 的「not unital」是 §1.2/§5.2 的技术术语（带 unit 伴随数据），§5.2 p.16 仍称其为 monoidal category；pitfall[2]「ω 是逐点单位不是卷积单位、卷积没有这样的现成单位」把技术词说得口语化，但并非断言不存在任何单位对象，核心警示正确，不构成实质数学错误。详见 `lead_n8.json` 记录 checks/notes（已写入 records 第8行）。
9. **n9**：worker C 判 pass/high，lead 读原 PDF pp.2–4 核对 §0.1.2 三 statement（Ps‑Id 方向、有限维/投射有限维自动一致、Raskin 结果另证）均一致；采纳。
10. **n10**：采纳 worker C 的 critical（formulas[1] 把离散平均 Θ(f)(g)=Σ f(γg) 等成标量 Haar 积分 ∫_{G(F)\G(A)} f(g)dg；raw local-data tensor f 非左 G(F)-不变、积分不定义，若写周期应积分 Θ(f) 而非 f；survey p.23 只说 averages of local data，无此式）+3 minor pages/pdf_pages/anchor 皆 22 应 23。critical 因这是卡的核心公式错误且会直接误导形式化。
11. **n11**：采纳 worker C 的 3 条 major：setup[2] 闭0-流形给数/闭1给自配边错（闭0给向量空间、闭1给数、空0给 C；原文 p.1–2）；steps[2].text 声称 cup–cap 复合为恒等错（实为乘以 dimV=Z(S1)，一般≠id；与自身 steps[3] 矛盾）；pitfalls[2] 声称无限维时求值不在 V⊗V* 错（eval 对任意维数存在；有限维性用于 coevaluation/dual-basis trace）。lead 读 LAWRGE p.1–3 原文及标准线性代数确认。这是 TQFT 基础定义的实质错误，均 major。
12. **n12**：worker C 找到作者官方 PDF 并核 p.23–24、p.28、p.33；lead 也用本地项目原始页文本与官方 PDF 对照 Thm8.1/8.3/Ex8.2/Harder Lefschetz/TODO 均一致；pass/high 采纳。
13. **n13**：采纳 definition.text 缺 M_I 数据与 M_I=(diagφ)_! M_J 粘合关系为 major（原文 §2.2.5–2.2.7 粘三元组；卡 key_points[2] 只提 M_I 仍没给 M 关系，定义不完整）。**lead 校准第二条「I 须非空有限」由 worker 的 major 降为 minor**：原文明确 non-empty，卡写 finite 确实过宽，但只是边界 I=∅ 的精度/范围小瑕，非「明显扩大」；仍保留为独立字段问题，verdict 仍 issue。
14. **n14**：采纳 pass/high（原书 PDF 334pp 偏移+8 已核 (11.1)(11.2)、Koszul、dualizing cokernel redundant、§11a–d；注意误下载的 seidel.pdf 未用）。
15. **n15**：采纳 pass/high；lead 自读官方 Yao PDF p.23–24，全部定义/例子/Thm3.1(1) 2^{m−1}（页图指数）与卡一致。定理 3.1 引页 p.24 与 sources 的 p.23 不矛盾（sources 只引定义节 §3.1.1–3.1.2）。0 issue。
16. **n16**：采纳 6 minor（四个 locator 错页 + sources[1].pages 不含2237 + pitfalls[3] 把 h^{-1}(0) 说成 C 的原像；实际 C=h^{-1}(0)_red，是同一0纤维取既约，不是原像）。主定理链内容正确，均为页码/措辞精度 minor。
17. **n17**：采纳 2 major（Def3.7 与 Thm3.9 均漏 E very stable 关键假设；不非常稳定时有限性/Gorenstein/Poincaré 对偶不成立）+1 minor（Thm3.10 的 gap_note 把 [HH,Thm4.16/(5.18)] 当出处；那是前一条 Thm3.6 引 [29]/HH，Thm3.10 引 [30]/HH1）。官方 PDF pp.2238–2239 与 arXiv TeX 逐条核对。
18. **n18**：采纳 1 minor（key_points[2] 把 H_{I,W} 说成整个 shtukas 叠中间次数紧支相交上同调；source_en.tex L642–644 明确是 generic geometric point 的 fiber 上、Hecke-finite 子空间；省略改变对象说明精度）。主定义/定理/两处 quote/anchors 正确。
19. **n19**：采纳 pass/high。lead 信任并复核 worker A 的页图辨读记录：原书实印 ⊂、改 ∈ 正确、当前译文源 :8 已为 ∈、修订报告称原书∈为误。属校订卡内部一致性，无 issue。
20. **n20**：采纳 worker D 的 1 critical +4 major +3 minor，共8条。lead 亲自通读 Raskin 官方 PDF pp.99–107（PDF103–111）原文与页脚映射，逐条复算/对读：
    - critical steps[1].text：23.5 的 Γ=∏_{v∈S}(F_v^×)^p ×∏_{v∈T}F_v^× ×∏_{v∉S∪T}O_{F_v}^×（印p.103）；卡写的是 23.9 Step3 另起的 Γ（印p.104），且后者只证 ⊆N(A_{F(√[p]x)}^×)（印p.105），不是 N(A_E^×)。core construction wrong → critical。
    - major steps[2].text：T 的 #S−1 个位只生成 Gal(F′/E) 秩#S−1；生成 Gal(F′/F) 秩#S 的是所有 v∉S 的 Frobenius。卡把两者混同。
    - major steps[3].text：23.9 判据仅对所有 v∈S（不是各位），且是用于 condition(4)/不同 Γ；Γ⊆N(A_E^×) 是 23.5 对修正后 Γ 的结论。
    - major goal：Thm22.3 对整体域任意扩张 E/F（PDF103=印99）；卡缩成数域 n 次循环。
    - major setup[0]：主情形 p.101 还假设 ζ_p∈F；摘要虽提 μ_p，正式 setup 缺。
    - minor steps[2].locator p.103→pp.103–104（T 构造与23.8在印104）；minor gaps[1] 错称需 Dirichlet/Chebotarev，原文明言 purely algebraically without Chebotarev；minor steps[5].text「唯一 p 子群」错，原文 every p-group contains a normal subgroup H≅Z/pZ。
    以上均有逐字 PDF 证据（见 records n20 及 notes/lead_verify_evidence_output.txt）。

## 4. 质量闸门

- `python 11_card_audit/daily_verify/tools/check_daily.py --file 11_card_audit/daily_verify/2026-12-17/records.jsonl --sample 11_card_audit/daily_verify/2026-12-17/sample.json --append-ledger`：**checked 20 row(s): 0 error(s), 0 warning(s)**；ledger 追加 20 行（见 ledger.jsonl 2026-12-17 行）。
- 统计：pass 7 / issue 12 卡（36 条：critical 2、major 13、minor 21）/ unverifiable 1；与 SUMMARY 一致。
- `datasets/**` 未修改、未暂存；只提交 `11_card_audit/daily_verify/2026-12-17/**` 与 `11_card_audit/daily_verify/ledger.jsonl`。
