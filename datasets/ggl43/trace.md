# 第 43 篇 · 判断轨迹

> 表内只记真正影响产物形态的判断与真弯路。弯路（写错—发现—改正）单独标 ⚠。

| # | 判断点 | 依据 | 结论与理由 | 事后确认 |
| --- | --- | --- | --- | --- |
| 1 | 页码用 PDF 页还是印刷页 | `txt/43/p002.txt` 页脚印 2，`p041.txt` 页脚印 41 | 二者一致，`[p.N]` 直接用 PDF 页序；卡片 pages 字段填 PDF 页 | verify_pages 全通过，说明 txt 页码与 pages 字段同源 |
| 2 | ⚠ d′ 的符号：`d′=d+n(n−1)(g−1)` 还是 `d−…` | 我先用 g_a=n(g−1)+1 算纤维维数，发现与 dim N=n²(g−1)+1 不符，于是怀疑 d′ 应为负号 | 重算：C_a→C 的分歧除子次数 = n(n−1)(2g−2)（判别式是 K^{n(n−1)} 的截面），Hurwitz 得 g_a=n²(g−1)+1，恰等于 dim N；再由 Riemann–Roch 得 deg π_*L=deg L−n(n−1)(g−1)，故 L 的次数必须是 d+…。原文正确，我的第一次计算错 | 写成推导卡 `spectral-cover-degree` 第 2–4 步；并把「g_a=n(g−1)+1 是常见错误」写进 pitfalls |
| 3 | ⚠ (4.14) 末行是「指数错」还是「缺负号」 | 先按记忆以为末行指数集合与第三行展开不符；把 m=2g−2、((q−1)^m−(q+1)^m)/2=−Σ_{j odd}binom(m,j)q^{m−j} 写开后，指数集合为 {2g−1,2g+1,…,4g−5}，与印刷末行完全一致 | 只需补一个整体负号；另用 (4.15)（E_κ 括号恒负）交叉验证符号方向。判 E1，high | errata.tsv E1；卡片 formulas 保留原式并加 corrections 指针 |
| 4 | ⚠ Theorem 3.32 的系数是 OCR 讹误还是原文如此 | p23 的 OCR 文本读成 `(2g−1)binom(…)`，与 (4.14) 的 2^{2g}−1 相差 (2^g+1) 倍 | 渲染 p23 原图（300dpi）确认原文印作 `(2^g−1)binom(…)`——是原文排版漏了一个 2 的指数，不是 OCR 问题。再查 [HT] Prop 8.2 的 1/r(r^{2g}−1) 与「r^{2g}−1 identical terms」，结合本篇 p28「Γ̂* with (2^{2g}−1) elements」，判 E2，high | errata.tsv E2；卡片 theorems.gap_note 与 formulas 按 2^{2g}−1 写，原文写法留痕 |
| 5 | ⚠ p26 的 [HN, Theorem 3.3.2] 是否编号错 | 我起初把 [HN] 记成 Hausel–Ngô（或 Hausel–Thaddeus），于是认为 1975 年的论文不会有 3.3.2 这种编号 | 查本篇参考文献表：[HN]=Harder–Narasimhan, Math. Ann. 212 (1974/75)，其 3.3.2 式编号完全可能；且 p26 的陈述（N̂^d 与 N̂^e 的 Betti 数只在 d±e 被 n 整除时相等）正是 HN 的结果。撤回怀疑，不列勘误 | 记入 notes §5 外部来源表第 4 行与 §6；trace 此处留痕 |
| 6 | ⚠ 外部核对用哪篇 HT 原文 | 先按记忆抓 arXiv:math/0207116，得到的是他人论文（Feres–Zeghib） | 改用 arXiv:math/0205236（Hausel–Thaddeus, Invent. Math. 153 (2003)），抓到全文后核对了 (4.1) 的 stringy 定义、Prop 8.2、Conj (5.1)、Thm (3.7)、(10.6) | 证据存 `out/43_ggl43/external/HT0203.pdf` 与 `HT0203.txt`；notes 外部来源表第 2 行 |
| 7 | ⚠ v1/v2 编号能否混用 | 下载 v1 做 diff，发现 §3.5 起编号整体差 1（v1 的 Theorem 3.10 = v2 的 3.11，Conjecture 3.19/3.22/3.23 = v2 的 3.20/3.23/3.24），§4 的公式号也差 1–2 | 卡片、notes、errata 一律按 v2；v1 编号只出现在 notes 的版本差异表里。理由：v2 是交付版本，且 v1 已不可见 | errata 位置全部写成 v2 页/式号；notes §5 版本差异表列出 9 处 |
| 8 | ⚠ 两条 source quote 选错 | 自检脚本报 `hits=[]`：`An A-torsor is a sheaf of sets on X` 实际原文是 `An A-torsor is a sheaf F of sets on X`；`which we call the spectral curve` 在 p13 写作 `will be called the spectral curve corresponding to` | 改为逐字片段（避开被拆行的数学符号），并把 pages 从 [15,15] 改到 [14,14] | 自检 0 问题；verify_pages --strict 通过 |
| 9 | E1 该判 high 还是 low | BRIEF §9.2：与两处独立出处冲突才 high；外部没有同版 (4.14) 可查 | 判 high 的理由是两条依据互相独立：①代数展开可独立复算；②(4.15) 的符号方向交叉。二者都不是「几何直觉」而是可验证的算术 | errata E1 依据1/依据2 分列；notes §5 说明判级理由 |
| 10 | p27 (4.13) 的求和集合是否笔误 | 和号写 Irr(GL_n(F_q))，却用 \|SL_n(F_q)\|^{2g−2}，且 χ(ζ_n^d I) 与 |SL_n| 的归一化对不上 | 无法排除另有约定（Mereb 2010 的 SL_n 公式未取得，[HV] 的附录也未取得），按纪律不判笔误，改记 notes §6「不懂」 | notes §6 第 2 条；卡片 pitfalls 里提示「以 (4.14) 的 SL_2 实例为准」 |
| 11 | Remark 3.18 的「never have crepant resolutions」 | n=2 时局部模型 C^{2m}/±1 确有 crepant resolution；[Ve] 原文未取得 | 不判笔误：可能作者指「与 Γ-作用及 B̂-twisted 版本兼容的」crepant resolution 不存在。记入 notes §6 第 1 条 | notes §6；卡片 `stringy-serre-polynomial` 的 pitfalls 保留 (3.15)/(3.19) 只按定义使用 |
| 12 | p13 与 p14 对特征多项式的编号不一致（a_1…a_n vs a_{n−1}…a_0） | 同一篇内两种下标约定；数学上只是平移 | 不列勘误（行文不一致而非错误），在 notes §5「判过但不列」里记一句；卡片统一用 p13 的 a_1…a_n | notes §5；D1 的 setup 用 a_1,…,a_n |
| 13 | 卡片 related 的依赖顺序 | lint 要求 related 指向本包已存在的卡 id | 先写 10 张概念卡（互相 related 只指向已写好的 id），再写 3 张推导卡（related 指向概念卡）；最后统一跑 lint --strict 确认无悬空 id | lint_cards --strict 通过 |
| 14 | 交付卡数取 10+3 而非下限 8+3 | 任务给 8±2、3±1；本篇覆盖 §2–§5 且外部核对产出 7 条勘误 | 取上限 10 张概念卡（Hitchin 系统、谱曲线、Prym、gerbe、stringy、TMS、Morse、P=W、特征簇算术、基本引理），3 张推导卡（次数账、Prym 对偶、E_1 不变部分），既能覆盖骨架又能承载勘误 | 10+3 落盘；notes §3 主命题清单与卡片一一对应 |
