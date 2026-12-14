# 每日核验 2026-12-13

- 采样：20 张（首次 20，无补样；`sample.json` 确定性抽样，pool=3328，ledger 既有 278 条）
- 集分布：glc 2、whittaker 2、raskin_lcft / sy0363 / sy02-32 / sy02-29 / sy02131 / sy0255 / bdh / kp08 / hit06 / gw06 / glc1 / glc2 / gaiotto16 / siebert / lawrge24 / leanstmt 各 1
- 结果：**pass 8 / issue 12（critical 1、major 5、minor 11，合计 17 条 issue）/ unverifiable 0**
- 页码口径：本批全部用页脚/页眉实核偏移，见下表；无一张需要靠目录或 `\srcpage` 推断

| 源 | 偏移 | 本批用到的核对点 |
|---|---|---|
| Raskin, Lectures on CCFT (MIT 18.786) | PDF = 印刷 + 4 | PDF 28→印 24，PDF 33→印 29，PDF 67→印 63 |
| 陈麟, Introduction to Geometric Langlands Theory | 0 | PDF 13/60 页眉即印页 |
| Gaitsgory, Whittaker category (1811.02468v6) | 0 | PDF 65/79 页脚印页 |
| Heckman–Morrison–Vafa (1312.5746v3) | PDF = 印刷 + 1 | PDF 3→印 2，PDF 31→印 30 |
| Frenkel–Langlands–Ngô (1003.4578v2, 法文) | 0 | PDF 8 页脚印 8 |
| Fargues, Geometrization…overview (1602.00999v1) | 0 | PDF 20 页脚印 20 |
| Li–Nadler (1510.08762v4) | 0 | PDF 28/29/34 页脚印同值 |
| Gaitsgory, Outline GL(2) (1302.2506v3) | 0 | PDF 4 页脚印 4 |
| Beilinson–Drinfeld（386 页） | 0 | PDF 62 页眉 62 |
| Kapustin (0811.3264v1) | PDF = 印刷 + 1 | PDF 7 页眉 6，PDF 8 页眉 7 |
| Hitchin, G2 spectral curves (math/0611524) | 0 | PDF 4 页脚 4 |
| Gukov–Witten (hep-th/0612073v2) | PDF = 印刷 + 1 | PDF 117 页眉 116 |
| GLC I (2405.03599v3) / GLC II (2405.03648v3) | 0 | 页眉即印页 |
| Gaiotto (1609.09030v2) | PDF = 印刷 + 3 | PDF 5 页脚「– 2 –」、PDF 8「– 5 –」 |
| Siebert, Mirror Symmetry (2019) | 0 | PDF 79/80 页眉印 79/80 |
| LAWRGE 2024 Notes | 0 | PDF 4/6/7 页眉印同值 |
| Witten (0802.0999v1) | 0 | 印 1/7/8/9 分别在 PDF 1/7/8/9 |

## ⛔ 立即处理

- **`siebert/concept/divisor-class-group`（critical，formula）**：`formulas[2]` 把折角写成 `K_ρ(φ)=φ|σ1(ď_ρ)−φ|σ2(ď_ρ)`，与原文 (4.123) 的 `m2−m1=K_ρ(φ)·ď_ρ` 不符——符号（σ1−σ2 应为 σ2−σ1）与归一化（应与满足 `⟨ď_ρ,n⟩=1` 的 `n∈N` 配对，而非把 `ď_ρ∈M` 当自变量）都错。配合同卡「∀ρ: K_ρ>0 ⟺ 丰」，照卡的形式化会把**丰性判据整体反过来**。P² 标准扇 + `D=D1+D2+D3` 的例子上，原文 `K_ρ=3`，卡式给 `−6`。建议今天暂停该卡的形式化。

## issue 清单

| # | 卡 | 字段 | severity | 一句话 | 证据 |
|---|---|---|---|---|---|
| 1 | sy02131/correction/prop-6-10-ref-5-40-is-theorem | corrected | major | 引用类型笔误的对象是 **Theorem 5.41**，卡写成 Theorem 5.40（5.40 是另一条定理） | linadler.pdf p.34「In Proposition 5.41 (1)」＋p.29「Theorem 5.41」；TeX e-print 的 `\label{sesheaves}` 挂在 `\begin{thm}` 上 |
| 2 | sy02131/correction/prop-6-10-ref-5-40-is-theorem | sources[0].pages | minor | pages [28] 与被勘误句（p.34）无关；p.28 上那条 Remark 5.39 讲的是 Sh_N 不依赖 τ；location 又写「p33 附近」，三处不一致 | linadler.pdf p.28 / p.34 |
| 3 | raskin_lcft/concept/tate-cohomology | theorems[0].statement | major | 把「对一切 i 的 Tate 长正合列」归给断言 6.16，但 6.16 只断言 6 项序列 (6.5)（只含 Ĥ⁰/Ĥ¹）正合 | raskin.pdf p.32「Claim 6.16. The sequence (6.5) extends to be exact.」 |
| 4 | raskin_lcft/concept/tate-cohomology | sources[0].pages | minor | definition 的 Ĥ^i=H^i(i≥1) 与 Ĥ^{-1}=ker N/IM 出自印 p.63 的 Prop 14.1，不在 [24,28]∪[29,31] | raskin.pdf p.67（印 63）Prop 14.1 |
| 5 | raskin_lcft/concept/tate-cohomology | aliases[2] | minor | 同一对象 Ê 与 Ĥ 两种写法；summary 的度数范围与 definition 不自洽 | 卡 aliases[2]/summary/pitfalls vs definition |
| 6 | hit06/concept/norm-map | definition.text | major | Prym 簇被写成「ker Nm 中次数零的部分」，丢掉原文的「连通成分」；因定义域已是 Pic⁰，「次数零」是空条件 | hitchin.pdf p.4「connected component of the kernel of Nm」＋译稿 ch-2.tex:43 |
| 7 | glc1/concept/langlands-functor | theorems[0].proof.steps[0].text | major | 命题 2.1.1 被说成给出「像下方有界」（那正是定理 1.6.2 的结论）；且「Cousin 滤过」属 §2.3 不属 2.1.1 | glci.pdf p.17 Prop 2.1.1 / Thm 2.1.2 |
| 8 | glc2/concept/monodromy-free-opers | theorems[0].statement | major | 推论 3.1.11 原文无条件，卡加了「当 fr 是 Lagrange 的（注 3.1.12）时」；底本无 §3.1.12，Lagrange 只在脚注 18 | glcii.pdf p.32 Cor 3.1.11 / 脚注 18；紧接即 §3.2 |
| 9 | glc2/concept/monodromy-free-opers | sources[0].anchor | minor | 「纤维积定义」记在 §3.1.3，实为 §3.1.6 | glcii.pdf p.30 §3.1.3（Op 记号）/ p.31 §3.1.6（纤维积） |
| 10 | glc2/concept/monodromy-free-opers | pitfalls[3] | minor | 「交换非笛卡尔方块」记在 §3.1.6，实为 §3.1.5 | glcii.pdf p.31 |
| 11 | sy0363/concept/decoration-tuning | formulas[0] | minor | 式 (6.1) 的 C_tuned 原文是两行数组（上排 su(m)⋯su(m)、下排 2⋯2），卡只留上排 | hmv.pdf p.31 渲染图 + 文本层「su(m) ... su(m) 2 ... 2」 |
| 12 | kp08/concept/hyperkahler-structures | theorems[0].source | minor | Ω_J 的 display 在 §4 印 p.7（PDF 8）且无编号；卡的「印 6；公式 (5)」指的是 ω_I 的上同调式 | kapustin.pdf PDF 8（印 7）/ PDF 7（印 6）公式 (5) |
| 13 | gw06/concept/a-model-fukaya | pitfalls[2] | minor | 「Φ0 按权重 1 标度」用在 (5.6)⇒(5.7)，不是 (5.7)⇒(5.8)（后者是「Obviously, the two equations combine」）；与 key_points[3] 冲突 | gw06 PDF 121（印 120）/ PDF 120（印 119） |
| 14 | whittaker/concept/appD-lax-strict | sources[0].anchor | minor | anchor 指 11_appD.tex:351（空行），引理 D.4.4 在 376–378 | 11_appD.tex:375–378 |
| 15 | gaiotto16/concept/eigenbrane | sources[3].section | minor | 该引文仍在 §1.1.3 BAA branes，§1.1.4 标题在其后才起 | gaiotto16.pdf PDF 8（印 5） |
| 16 | lawrge24/concept/lagrangian-tqft | sources[*].pages | minor | definition 末两句在印 p.6（Vect[X]）与 p.7（Example 1.8 的 C[G/G]、迹除 \|G\|），超出 sources 的 p.4–5 | lawrge.pdf p.6 / p.7 |
| 17 | siebert/concept/divisor-class-group | formulas[2] | **critical** | 折角 K_ρ 的符号与归一化都错，使丰性判据反向（详见「⛔ 立即处理」） | siebert.pdf p.80 (4.123) + Fact 7 |

## unverifiable

- 无。20 张卡全部找到可访问的一手源（E1）。其中 `leanstmt/witten2008-s04` 没有 `sources[]` 数组（抽样脚本因此记 `n_sources=0`），但它有 `source`（单数）字段带 arXiv:0802.0999v1 + section + pages + anchor，出处完整可核，故按一手源核验、**未**判 unverifiable。

## 本批可形式化提示

- `glc/concept/global-hecke-stack`、`glc/concept/betti-spectral-stack`：陈述可直接写成函子/叠的定义，不需补假设。
- `whittaker/concept/character-nontrivial`：量词结构干净（∃ 足够大的 N^α；∀ z∈Z∩(𝒵−𝒵⁰)），是最容易先落地的一条。
- `bdh/concept/oper-structure-uniqueness`：「oper 结构是 subsingleton」＋「Aut=Z」两条都能直接写；需先形式化 Harder–Narasimhan 约化。
- `leanstmt/witten2008-s04`：`lean.statement` 与仓内 `Statements.lean:63-66` 逐字一致，可直接重放；注意原文并无 λ 重标度公式，伸缩律是卡的算术提炼（已验算正确）。
- `siebert/concept/divisor-class-group`：**暂缓**。先把 K_ρ 定义改成 `m2−m1` 与 `ď_ρ` 配对的形式（`K_ρ(φ)=φ|σ2(n)−φ|σ1(n)`，`⟨ď_ρ,n⟩=1`），否则 Lean 里会证出相反的丰性判据。
- `glc1/concept/langlands-functor`：定理 1.6.2 的陈述可写，但证明骨架要按 Prop 2.1.1（源范畴有界）＋ Thm 2.1.2（左振幅）两步走，别照卡现在的 step 1。

## 推送

两条 remote 都**没有推成功**，本地 commit（`daily-verify: 2026-12-13（20 张，17 issue）`）已保留（未 force、未改写远端）。

| remote | 命令 | 结果 |
|---|---|---|
| atomgit | `GIT_SSH_COMMAND='ssh -i C:/Users/admin/.ssh/id_ed25519_shuyi -o IdentitiesOnly=yes' git push atomgit master:main` | `! [rejected] master -> main (non-fast-forward)` |
| origin (gitee) | 同上 key，`git push origin master` | 先用默认 key 报 `Permission denied (publickey)`；换成 `id_ed25519_shuyi` 可认证，但 `! [rejected] master -> master (non-fast-forward)` |

原因（fetch 后实测 `git rev-list --left-right --count`，两个 remote 都是 `2 2`）：远端在 `bee0cbd73` 之后各多出一个 merge commit `d93295a60`（并入 SY02-146 工程预置，含 `e3a48e23d`），本地 master 则在同一点之后多了 `94451f6b0`（SY02-147）与本条 daily-verify。两支在 `bee0cbd73` 分叉，必须先把远端合进来（`git pull/merge` 或 rebase）才可能快进。

**本次没有做合并**：工作树里还有其它会话在途的 60+ 项未提交改动（`01_corpus_zh/**`、`03_translations_meta/**` 等），此时合并会与这些改动抢文件、有破坏他人工作区的风险。留给人工或下一轮在干净工作树下处理：先 `git merge atomgit/main`（或 `git pull --rebase`），确认无冲突后再按上面的两条命令推送。

## 过程与断点

- 一手源以本地为主：`datasets/_audit/third_party_2026-11-26/tmp/sources/`、`D:/数译发布/langlands_src/`、`08_source_code/SY02-92`/`SY03-63` 的底本。仓库里没有的三篇（1811.02468v6、1003.4578v2、2405.03599v3）与 Fargues 综述（1602.00999v1）从 arXiv 取；Li–Nadler 另取 e-print（`1510.08762v4`）以确认 `\label{sesheaves}` 的环境类型。**没有用 Wikipedia/博客/模型记忆，也没有把卡自带的 `verification` 当证据。**
- 逐页文本层抽到 `_dv_work/2026-12-13/txt/<key>.txt`（含 `=== PAGE n ===` 标记），所有 quote 都在这套 txt 上逐字回查；`siebert` 的折角与 `hmv` 的 (6.1) 两处另用 PDF 页面渲染目视确认（文本层会把上下标与两行数组压平）。
- 未改动 `datasets/**` 任何文件（本任务只记录）。`git status` 只多出 `11_card_audit/daily_verify/2026-12-13/` 与 `ledger.jsonl`（其余既有改动来自本任务之外的会话，未纳入本次 commit）。
