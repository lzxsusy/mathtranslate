# sy02-31 · 待复核清单

本集 67 张卡全部 `status: dev`：内容是对底本的译述与改写，**尚未逐条做外部核验（E1/E2）**。
下面按轨汇总各写卡小组自报的待核点；每一条都已在相应卡片的 `gap_note`、`pitfalls` 或
`provenance_note` 里留痕，这里只做索引，不重复陈述。

## §1 Dat

1. `connected-components-of-z1` 定理 3.13 的前提可能偏弱：原文 p.17 还牵涉 $G$ 的驯顺分歧、
   [DHKM20] 的 z-extension 归约与 [DM94] 的 quasi-central 元素；$\hat G$ 是否须连通/单连通未核。
2. `framed-deformation-ring` 的核心命题是重组的：p.9 原文只把「形式邻域 = 加框架形变空间」
   作为 $Z^1$ 满足 LLIF 的检验 (1)，没有单列编号定理；卡按 `sketch` 处理。
3. `coarse-moduli-quotient`：§5.1 事实 (5) 对 $X$ 既约、$Y$ 含全部闭轨道、$H$ 约化的要求未逐字核；
   定理 5.15 的 $\Psi$ 只有结构化描述；一条 quote 依赖 `[a-z0-9]` 归一化才命中
   （原文 $X\sslash H$ 在抽文中丢符号），可换成 p.27 的 `it is the spectrum of invariant functions`。

## §2 Zhu

4. 页码与任务书有偏差，卡按实际页写：谱抛物诱导 §3.3 pp.79–81、连续表示 §2.4 pp.57–68、
   定理 3.29 p.84、猜想 3.20 p.78、定义 2.56 p.67。
5. 定理 4.21、4.44 依赖与 Hemo 的合作（原文 “in a forthcoming work with Hemo”），`proof.status = cited`；
   猜想 4.15 在特征 0、$G$ 非分歧时已由 [88] 证明（注 4.18），卡中区分猜想/已知。
6. 有三张卡接近 12 KB 上限（`categorical-local-langlands`、`cohomology-shtuka-moduli`、
   `coherent-sheaf-parameter-stack`，12.0–12.3 KB），为压线删了少量重复要点，定理条数未删。

## §3 Fargues–Scholze

7. `hn-stratification` 只立 4 条定理（2.6 / 2.14 / 2.17 / 2.19）；2.7、2.10、2.16、2.20 只以散文
   见于 `key_points`——逐条立目会超 12 KB。
8. 4 张卡因同页合并 source（p.147、149、152、163），source 与「一页一主题」不再一一对应。
9. 底本疑误两处（未擅改，见 `gap_note`）：p.160 $\Q_\ell[\sqrt p]$ 疑为 $\sqrt q$；
   p.146 $Rf^*_{b,K}$ 疑为 $Rf_{b,K*}$。

## §4 Emerton–Gee–Hellmann

10. 定理 5.3.37(ii) 的正则性假设边界：底本只给「$x_M$ 形式光滑 + $\mathrm{Ext}^0=\mathrm{Ext}^2=0$」，
    是否还须显式要求晶体性与权正则，需与 [BHS19] 及定理 5.3.30 的 $\varphi_i/\varphi_j\notin\{1,q\}$ 对照。
11. 对偶位移常数 $[F:\Q_p]d(d+1)/2+1$（p.248）与注 4.1.6 的 $1+[F:\Q_p]d(d+1)/2$ 同源，
    分落在 `drinfeld-compactification` 与 `banach-phi-gamma-stack` 两卡；若 §7.3 注 7.3.11 调整需同步。
12. 底本交叉引用冲突：注 9.6.37(i) 把「局部解析 Breuil–Mézard 的证明」称为定理 6.2.37，
    但 §6.2.37（`ch-a4-09.tex`）是猜想 6.2.36 的闭链弱版本；`eigenvariety` 按 §6.2.37 原文处理。
13. 猜想 9.6.9 第一式缺右括号（译者注 `ch-a4-16.tex:L149-L158`，p.351）；卡按补全后的表述。
14. 「已知情形」卡实覆盖 §6.2 + §7.1–7.3；全书无 §6.3（该标题属于 §7）。
15. 术语统一：trianguline 作「三角化（trianguline）」；companion point / paraboline 留在 §9 卡；
    `categorical-p-adic-langlands` 与 §2 Zhu 型猜想的比较是定位性概括，待与 `parameter-stack` 交叉复核。

## §5 Ben-Zvi–Chen–Helm–Nadler

16. 任务书页码错位：§5 实际落在 pp.439–441、427、442、458 一带，不是 445–456；卡按实际页。
17. §A.2.1 的重正规化与 §A.2.3 的中心平移两处 gap 未逐式复核。
18. p.451 一条 quote 的 tex 行号映射差一段（anchor 已按该句实际所在行写）。

## §6 Feng–Harris

19. 术语：原文 Hermitian bundle / Hermitian shtuka，分册作「Hermite」；quasismooth 作「拟光滑」；
    animated commutative ring 作「动态交换环」（§2.2.3 起原文改称）。
20. 余切复形 $H^0$/$H^{-1}$/$H^1$ 对应切空间/自同构/障碍，是据 §3.2.3「前一个/后一个上同调群」的
    表述推断，原文未给编号陈述。
21. 猜想 4.5.1 ↔ [FYZ21, Conjecture 4.16] 的对应属转述，建议对照 [FYZ21] 原文与 §9.4 再核。
22. §9 实际是「开放问题选」pp.534–538（§9.4 即 Hitchin 迹猜想 pp.537–538），其后直接接附录 A，
    不存在 §10；`hitchin-trace-conjecture` 按实际结构取材。
23. `venkatesh-conjecture` 在原书是一族猜想（7.2.8 / 8.1.3 / 8.3.2），卡以 8.1.3 + 8.3.2 为主体；
    定理 8.4.1 的编号沿用任务书，源码 `ch-a6-06.tex:L18` 是 `\begin{thm}`，需对 p.531 复核编号。
24. `coherent-cohomology-shimura` 为守 12 KB 未把定理 8.4.1、定义 8.4.3、定理 8.4.9 单列为 `theorems`，
    只压进 `key_points`/`provenance_note`；若要求「一条一卡」，可把 §8.4 的 Hida/Urban 族另拆一卡。

## 已做的机械校验

- `python tools/card_spec_check.py --set sy02-31 --strict` → `cards=67 hard_cards=0 warn_cards=0`
- `python tool.py quotecheck`（写卡工具）→ 67 卡 0 problems
- `python check_anchors.py` → 67 卡 0 problems（路径存在、行号在文件内、pages 落在 `\ysrc` 页界内）
- 定理号对照 `inventory.json`：138 条 `theorems[].name` 引用，仅 1 条页码偏移，且是合法的跨页引用
  （推论 5.5 在 p.154，被 p.162 正文引用）。
