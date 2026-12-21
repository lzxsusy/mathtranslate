# sy02-158 · 待复核清单

本集 109 张卡全部 `status: dev`：内容是对底本的译述与改写，**尚未逐条做外部核验（E1/E2）**。
下面按轨汇总各写卡小组自报的疑点；详细版见工程目录
`08_source_code/SY02-158_朗兰兹纲领III_周期L函数与相对迹公式/工程文件/work/articles/aN_notes.md`。
每条都已在对应卡的 `gap_note`、`pitfalls` 或 `provenance_note` 留痕。

## §1 Beuzart-Plessis（a1，20 卡）

1. PDF 文本层有系统性字符替换（如 `[G]`→`rGs`、`∈`→`P`、括号/上下标断行）；卡内 `quote` 均取纯散文片段并过机械校验，公式按数学含义重排。
2. Conjecture 4.6 中的有理常数 $q_\varphi$ 原文未显式确定；固定点数猜想只作期望提及。
3. Theorem 3.36 需 wavefront、pSG 与面单射假设；Theorem 3.46 的三重积分绝对收敛原文未证（derivation 的 `gaps` 已保留）。
4. 非分裂群的球簇 $L$-群定义采用 Knop 的强区分态射，原文自称是否好定义“有待观察”；Conjecture 3.1 的测度类与参数空间拓扑以 Levi 分解/无分歧参数说明。
5. 未覆盖：§2.3.5–2.3.10 的法丛/环面紧化细节、§3.5.5–3.5.9 的 Galois 扭转与 $z$-扩张、§3.9 Radon 变换、§3.10 的加权轨道积分细节、Notation Index 与 References。
6. 底本疑误（仅记）：p.11 “condtion”、p.12 “horopherical”、p.24 “a families”、p.39 “Hermitan”、p.86 “asuume”、p.94 “Let us us discuss”、p.97 “stringly cuspidal”、p.99 “sontained”。

## §2 Gan（a2，15 卡）

1. p.149 “conjecure”、p.162 “Adam's conjecuture”、p.161 Theorem 8.1(a) 缺右括号；p.157 Proposition 7.2 与 Theorem 7.3(ii) 中 $\pi/\sigma$ 与下标 $r/r_0$ 混用；p.184 §13.3 复合映射疑将 $p$ 误排为 $q$。
2. §7.4–§7.6 原文自称 informal，Theorem 7.4 的正则化细节需以 [GQT14] 为准；§11–§12 为 heuristic/philosophical，卡片按 remark/conjecture 记录。
3. 各引用结果的原始证明（[H89,Wald90,GT16,GSu17,SZ15,GS21,GRS11,JZ20,CFGK19,GiSo21] 等）不在本文中，卡片以 `cited` 或 `sketch` 标注。
4. 未覆盖：§8.9–8.10 取等条件、§9.5 周期乒乓全部计算、§11 量子化严格化、§13.6 其他相对函子性实例、§14.5–14.6 扭曲 Rankin–Selberg 与非缓增 GGP 细节、References。

## §3 Prasad（a3，11 卡）

1. **Kunneth 勘误**：§3 明确 G. Savin 指出 [Pr3] 的 Kunneth 定理在原文普遍性下不成立；原书只给修正版 Theorem 3.5 与证明，**未给反例**，也未说明原版具体失败在哪些表示。卡片按原文记录，不补反例。
2. Theorem 3.5 的证明中约化性只用于光滑表示范畴的诺特性（[BZ1] Theorem 4.19），作者自问是否必要；Corollary 3.6 依赖 Theorem 3.5 且需两个单群 EP 有定义。
3. Conjecture 11.1 仍按猜想记录；Remark 11.2 与 Theorem 11.6 前文称 Chen 预印本已证明高次 Ext 消失，使 Theorem 11.6 无条件。
4. 底本疑误：p.204 “on open orbit” 应为 “an open orbit”；p.216 Proposition 6.3 证明中 “Theorem 5.1” 全篇无此编号（疑指 Theorem 2.1）；p.230 Serre 对偶中 $\omega_x$ 疑为 $\omega_X$。
5. 未覆盖：§5 Proposition 5.1/5.2 证明细节、§6 Remark 6.2/6.5、§13 部分 Remark、§14 六条模板（已作 `a3-homological-branching` 要点）、各定理完整证明见原文或所引文献。

## §4 Chaudouard（a4，17 卡）

1. PDF 文本层丢失复共轭上划线（(1.3.1)、(1.4.1.3) 等）；`a4-automorphic-kernel`、`a4-distinguished-cuspidal-spectrum` 按 $L^2$ 内积约定补出并在 pitfalls 说明。
2. §2.5 在数域上，§2.6.5 明确切换到数域，而 §3.1–§3.6 沿用 §2.1–§2.3 的函数域设定；`a4-lattices-adelic-semi-stability` 的 pitfalls 已记按节切换。
3. 引理 A.2.1.2 文本层丢失 $\dim\mathfrak a_P^Q$ 的上标 $Q$，卡片由互逆恒等式反推补上，建议对照纸本复核。
4. 底本 §2.2.10 存在性证明的不稳定性次数写法、§2.6.1 命题 2.6.1.1 证明的 “By abuse of notations…” 按原文保留。
5. 未覆盖：§1.3 Eisenstein/剩余谱细节、§2.1.6–2.1.9 群胚质量与 Siegel 公式完整质量计算、§2.2.10–2.2.12 Ramanathan 定理完整证明、§2.3.6 质量积分收敛估计、§3.2.5 全部证明细节、§3.3–§3.8 的显式计算与引用证明、附录 A.3/B 细节。

## §5 Ngô（a5，10 卡）

1. p.314 称 “three sections” 但正文含 §1–§4（可理解为三个实质章节）；p.315 “rational functional functions” 重复；p.327 正文以 [9] 引 de Cataldo–Fringelli–Herrero–Mauri，但参考文献 [9] 是 Xiao Wang 的博士论文，编号或条目疑错位。
2. 参考文献 [35] 作者 “Vivek Shende” 重复；p.331 同一句 $M\wedge_G E$ 与 $M\wedge_E G$ 记号不一致（卡统一为 $M\wedge_G E$）；p.331 “Hameister and Morrisey” 拼写不一。
3. p.318 的 $\pi_0(\operatorname{Bun}_G)=(\Lambda/Z\Phi^\vee)^{\rho_G^{\mathrm{Out}}(\Gamma_F)}$ 按原文录入，建议与 [23] 核对上标约定。
4. 未覆盖：§2.2 Bruhat–Tits 群概形完整分类、§2.3 仿射 Grassmannian 表示性与 Pappas–Rapoport 细节、§3.3/J 根数据描述、§3.9 $p$-adic 积分/Fubini/惯性叠细节、§4.1 Luna–Richardson 证明、§4.2 交换矩阵概形与 Hilbert–Chow 小解消、§4.4 Chi 例子、§4.5–§4.7 adelic 描述/cameral 覆盖等。

## §6 Sakellaridis（a6，13 卡）

1. p.361 正规化 Epstein/Eisenstein 级数函数方程 “$E^*(z,s)=E^*(1-z.s)$” 疑为排印/抽取错误；卡只用 $E^*(z,s)=Z(2s)E(z,s)$。p.368 “roughtly”、p.354 “heighest”、p.358 “Deligne–Luztig” 拼写有误；p.370 “holomorphic continuation” 疑应为 “meromorphic continuation”。
2. p.368 图 (6.1)、p.373 的 (6.5)/(6.6) 文本层严重错位，卡片按正文文字描述、不伪造公式。
3. Theorem 2.3 的证明描述只提非 Archimedean 依赖 Sally–Shalika，但陈述覆盖 Arch 与非 Arch；Theorem 2.4 与基本引理 (2.9) 的测度/常数归一化从略；卡 4 的 $\varphi(\zeta)$ 矩阵积分由 p.359 文本层重排，最终发布前建议对照 PDF 原图核一次符号。
4. 编号 (3.3) 的转移公式来自作者与 Chen Wan 的 upcoming work；PTB 猜想保持 conjecture；Ngô 猜测按原文名称保留但 `proof.status=cited`（[BNS16] 已证）。
5. 未覆盖：§2.6 Johnstone 与 Johnstone–Luo、§5.4.2 Getz–Liu 三元二次空间细节、§6.3 Herman Voronoi 型公式、§1.4/致谢/References；外部文献完整证明未复述。

## §7 Wei Zhang（a7，11 卡）

1. p.391 “Shimira varieties” 应为 “Shimura varieties”；p.401 “both simutanously” 应为 “simultaneously”；p.405 引文 “in the AGGP Setting” 首字母大写底本如此。
2. 公式 (2.6) 文本层丢失复共轭线（写作 $f(z)f(z)$ 等），卡按 Petersson 内积补出；公式 (4.1) 第二个 $a$ 缺共轭横线，卡写作 $\bar a$ 并据 Rosati 条件说明；p.385 后 $#X_{E/K}$ 公式无编号，卡未当编号公式使用。
3. Conjecture 3.4 及变体、Theorems 4.1/4.4 的证明按原文标 none 或 cited。
4. 未覆盖：§1 Waldspurger 公式精确写法、§3.4 PEL 模空间/整模型、§3.5 parahoric 层与 admissible Green current、§3.8 $p$-adic 高度/Bloch–Kato 细节与 $p$-adic AGGP 精确公式、§4.1–4.2 RZ framing/其它 AFL/FL 猜想、§5.1–5.3 的若干细节。

## §8 Chao Li（a8，12 卡）

1. p.415 “an skew-hermitian”、p.417 “homomorphic”（应为 holomorphic）、p.425 “Cherm form”（Chern）、p.426 “Kudla s”（Kudla's）疑为拼写/抽取问题；卡内引文均避开这些句子。
2. 文本层把 $F/F_0$、$(V,W)$、$\bigoplus$ 等抽成乱码（`F{F0`、`pV, Wq` 等）；公式按数学含义重排，未逐字复制乱码。
3. Theorem 2.3.1、2.4.1、3.4.1、3.6.1、4.3.1、4.5.2、4.5.4 的证明引外部文献；Theorem 3.7.1、4.4.1 仅给证明路线；卡以 `cited`/`sketch` 记录。
4. 未覆盖：§4.2–§4.3 整模型完整构造（PEL 型辅助 Shimura 簇、Kottwitz/Krämer 条件、边界除子与 Green 函数）、§4.4 局部算术 Siegel–Weil 证明细节、正交群情形、函数域类比（Remark 4.4.4）、References/致谢。

## 已做的机械校验（lead 验收时重跑）

- `python datasets/sy02-158/tools/validate.py` → 109 卡 0 error（quote_check=on）
- `python tools/card_spec_check.py --set sy02-158 --strict` → cards=109 hard=0 warn=0
- `python datasets/sy02-158/tools/gen_index.py --check`、`gen_map.py --check` → 与卡片一致

## 2026-12-21 交付前独立复核返修

- 逐项回原 PDF、中文译文与 JSON 核对后修复：`a8-arithmetic-inner-product` 的 Remark 4.5.3 显式公式分子漏括号（$q_v+1$ 应在分子），以及该卡 Theorem 4.5.2 的局部因子应为 $Z_v^\natural$；`a1-sv-local-conjecture` 补回 Conjecture 3.4 的「$G$ 拟分裂」前提；`a2-adams-conjecture` 区分 Proposition 8.6（取等条件）与 Theorem 8.7（结论范围）；`a6-hankel` 的 $\mathrm{Std}\oplus\mathrm{Std}\otimes\eta$ 情形归约到第一种 $r=\mathrm{Std}$ 情形；`a3-kunneth-proof` 的结论补回两个单群 EP 有定义的先决条件。
- 同步处理日审台账所列两项：`a4-jacquet-rallis` 的 `definition.text` 补回 $V_n,V_1$ 非退化及 $T$ 充分正（此时 $J^T(f)$ 积分绝对收敛）的假设；`a2-relative-functoriality` 的 Lemma 13.3 由「对偶格」改正为「自对偶格」。
- 叙述体 `资料卡/01-概念.tsv`、`02-命题.tsv`、`03-论证链.md` 已与修订卡同步；`index.jsonl` 已重新生成。上述修订不改变本集 `dev`/`rewritten` 定位或既有待核清单。
