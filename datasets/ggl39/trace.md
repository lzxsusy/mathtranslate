# 39 加工轨迹

> 四栏：判断点 / 依据 / 结论与理由 / 事后确认。标注【弯路】的是真的走错再折返的步骤，不是事后补记。

| 判断点 | 依据 | 结论与理由 | 事后确认 |
|---|---|---|---|
| 用哪个版本 | arXiv abs 只有 v1（2007-06-03），comment 明写 preliminary | 只用 v1；正因为 preliminary，凡是 "in preparation" 的引用与 "we will explain" 的句子一律不进定理卡 | 页数与 PDF 一致（47 页），`--max-pages 47` 通过 |
| 【弯路】认后续论文 | 凭记忆猜 arXiv:0805.3528 是 Ben-Zvi–Nadler 的后续 | 实取到的是 Silberstein 的编码理论博士论文，与本题无关；改用 arXiv API 按 `au:Ben-Zvi_N` / `ti:"loop space"` 检索，才拿到 1002.3636 与 0904.1247 | 两条摘要均取到，写进 notes 外部来源表 |
| 「BG02」是谁 | 任务提示写 BG02，但本篇摘要与文献表都没有 [BG02] | 按 arXiv 号 math/9912097 解析，是 Braverman–Gaitsgory *Geometric Eisenstein series*，不是 Ben-Zvi–Ginzburg；引用时写明作者 | 题录（v1 1999-12、v2 2000-12）核过 |
| 定理 5.4 是定理还是猜测 | p.27 明写 Theorem 5.4，p.28 给出「仿射→叠」的证明结构 | 定为 complete；但证明里 "Connes 微分 = de Rham 微分" 依赖 [Lo]，第 4 步降为 B 级并写进 gaps | lint 通过，推导卡 gap 有 2 条 |
| 推论 5.7 的「周期」 | p.29 原文只有 periodic 版；1002.3636 摘要明说该文才把 Hodge 滤过补回来 | 不是笔误，是阶段性结果；periodic-de-rham 卡与 s1-localization 卡都写明「只到周期版」 | 两张卡的 key_points 都含此句 |
| 观察 3.1/3.2 的交叉引用 | p.16 说 "By Observation 3.1"，但该段讲的是 $U(1)$-不动点；观察 3.2 才是 $U(1)$-不动点 | 判交叉引用错，记为 E1；但两处证据都在本篇内部，按「high 需两处独立出处」的规则降为 medium | errata.tsv E1 = medium，卡片 vogan-duality-k 加 corrections |
| 【弯路】想加一条「Bun^θ→Bun^{θ,mon}」勘误 | p.16 相邻两句都写 $\mathrm{Bun}^\theta$，疑 OCR 丢了 ",mon" | 无法确认：txt 来自 PDF 文字层，既可能是作者漏字也可能是排版；没有第二处独立证据，撤掉不写，避免编造 | 该条未进 errata.tsv；只在 trace 里留痕 |
| 【弯路】别名撞名 | `_term_index.json` 显示 "Steinberg variety"（satake17）、"Steinberg stack"（glc）、"Koszul duality"（grassmann）、"Vogan 对偶"（sy02-31）都已被占 | 第一版标题直接撞了三个；改为「Steinberg 空间作为圈空间」「Rees 代数与 de Rham 代数的 Koszul 对偶」「仿射 Vogan 对偶作为 $S^1$-等变局部化」，用限定词区分，不删卡 | `term_index.py check` 复核 |
| 与旧卡「圈空间」重不重复 | `term_index.py` 报 `derived loop space` 撞 `sy02-31/concept/loop-space`（该卡已完整定义 $\mathcal L X$、形式圈与幂幺圈） | 若保留定义型卡片就是重复造卡；于是把本包这张卡改写成「命题 4.2 的导出结构判据」（旧卡没有的内容：横截性维数计数、推论 4.4、定理 6.1 的依赖），标题加限定词「圈空间何时没有导出结构」 | 复跑 `term_index.py check`：撞名 0 处 |
| locator 怎么写 | 读 `audit_locators.py` 源码：同一 `；` 段里同时有 `p.N` 与带括号的 `(x.y)` 时才校验公式号；本篇公式全部无编号 | 一律写 `A p.27 §5.4`、`A p.33 Thm 6.5`，不写 eq 号，避免被误判成缺公式 | audit_locators 0 问题 |
| 引文长度与落页 | `verify_pages.py` 把引文归一化（去非字母数字、小写、连字还原）后在单页 txt 内搜 | 每条 A 类 quote 控制在 12–120 字符，且只取单页内的完整句；跨页句一律截断 | 38 条 A 类引文全部命中，问题 0 |
| 卡片 track 归类 | 本篇是导出代数几何 + 几何 Langlands，无物理内容 | 全包 track=A（与 37 包一致），不硬套 B/C 物理分类 | lint 通过 |
| 定理 2.6 是否「直接推论」 | p.12 自己说它不是前述结果的直接推论，因为 $St_{e,e}/G$ 含 unipotent 方向的大圈 | 推导卡专门加第 2 步（引理 6.4）说明为什么需要额外技术，避免把证明读成一句话 | periodic-localization-of-steinberg 卡 result 与 pitfalls 一致 |
| 证成状态怎么标 | 用户要求诚实标 complete/sketch/gap | 只有 5.4、5.7、6.5、6.1、5.5 标 complete；5.5 与 6.1 的部分步骤仍属说明性，故相关推导步标 B；猜想 2.4 与 7.1/7.2 标 gap/sketch | 12 张卡 lint 无 proof 字段报错 |
| 术语译名 | BRIEF 要求以旧卡为准 | 沿用「扭化」「特征层」「Steinberg 簇」「仿射 Hecke 代数」「Rees 代数」；新造「导出圈空间」「小圈空间」「刚性化」并写进 terms.tsv | terms.tsv 25 行 |
