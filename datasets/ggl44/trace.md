# 判断轨迹（trace）

每条四栏：判断点 / 依据 / 结论与理由 / 事后确认。标「弯路」的是真实走过的错路：先做错、发现、再改。

| 判断点 | 依据 | 结论与理由 | 事后确认 |
|---|---|---|---|
| 弯路①：引文注入方式 | 先把 `_build/quotes_raw.json` 的键写成卡片里的 `"quote": "@c1a"` 占位，再用脚本替换 | 初版脚本直接把 `raw[key]` 序列化成 JSON 字符串塞进去，而 `quotes_raw.json` 的值是 `{page, quote}` 字典 | lint 立刻崩：`AttributeError: 'dict' object has no attribute 'strip'`（lint_cards.py:83、verify_pages.py:75）。修复：`repair_quotes.py` 解包字典、顺带校验 `page` 落在 `sources.pages` 区间，重写 12 个文件；再跑，36 条引文 0 问题 |
| 弯路②：(4.5) 的方向 | 初读 `q_v^{-\dim T}\lvert T(\kappa_v)\rvert=L(1,\sigma_T)^{-1}`，凭「有限域上点数 ≈ q^{\dim}·L(1)」的直觉怀疑右边应为乘法 | 若写成乘 $L(1,\sigma_T)$，则 $\Pi_{S'}$ 与 (3.12) 的 $\prod 1/L_v(1,\sigma_T)$ 反号，且 (5.5) 的显式计算不自洽 | 用三处独立核对：①(3.5)+(3.6) 的几何/归一化测度比；②(5.5) 里 $\lvert G(\kappa_v)\rvert/\lvert T(\kappa_v)\rvert$ 的比值；③$G_m/\mathbb Q_p$ 的 $\lvert\mathbb Q_p^\times\rvert=q^{\dim T}/L(1,\sigma_T)$ | 确认本文写法正确，**撤回笔误判断**，errata 不列，改为在卡 produit-eulerien-tronque 的 pitfalls 里写「常见误读」 |
| 弯路③：引文截断 | 收割器第一版用「首句 + …」再补尾巴定位 | verify_pages 的 norm 只保留 `[a-z0-9]`，省略号与截断位置都会改变子串 | 两处失败后改为「从定位词开始、取到固定长度或句末」，不再插省略号；36 条全部命中 | 见 `_build/harvest.py` 的 `span` 函数注释；最终 36/36 通过 |
| 弯路④：连字与换行连字符 | 引文 c6b、c8b 反复失配 | txt 抽取把 `ﬁ/ﬀ/ﬃ` 当整字（norm 后整个消失），换行连字符 `dif- ﬁcult´e` 变成 `difculte` | c6b 前两次猜尾巴 `uneseuledifficult`、`uneseuldifficult` 都错，第三次按 `difculte` 才对；c8b 首句 + 第二句用「…」拼接后仍必须逐字 | 最终 c6b = `Nous avons introduit la troncation de Getz pour ´eviter une seule dif- ﬁcult´e : nous ne savons pas`，见 quotes_raw.json |
| 手稿编号→页 | 记忆里 Prop. 5.6 在 p.48（因为 (5.7) 在 p.48） | 用脚本按页扫 `Lemme/Proposition/Théorème` 编号 | 实测：Lemme 5.4 与 **Proposition 5.6 在 p.47**，(5.7) 在 p.48；Lemme 3.26 在 p.34、Prop. 3.29 在 p.35、Lemme 4.1 在 p.39、Lemme 5.10 在 p.51 | 改了 D4 第 2 步的 locator 与 notes.md 主定理清单；audit_locators 通过 |
| 卡片是否与 sy02-32 重复 | 库内 `datasets/sy02-32` 已有同篇 24 概念 + 3 推导的卡包（base-steinberg-hitchin、troncature-de-getz 等） | 按「同概念不重复造卡」原则，本包不重写这 24 张 | 只取它没覆盖的「整体论证骨架」：算子化（L_v）、算术和、极点判据、c/Δ/θ_v 的纤维积分、椭圆正则项、截断欧拉积、三条假设、函数域层论化；术语全部沿用它的译名 | 8 张概念 + 4 张推导中，与它同主题但不重复的最小交集是 C4/C6（它只有 θ_v 与截断的局部卡，没有把 (3.30)–(3.32) 与 (4.7)–(4.8) 串成一条链） |
| E1 的置信度定级 | 任务规则：≥2 处独立冲突且内部不自洽 = high | p.32 同段两个引用（(3.3)、(3.1)）都与全文对这两个编号的定义冲突：(3.1)=p.17 正合列、(3.3)=p.21 加法特征；且同段上一句已正确自引 (3.19) | 两处独立冲突 + 同段自相矛盾 ⇒ high；因本包没有卡片按错号引用，errata「影响卡片」留空、卡片不加 corrections | lint 接受（high 有依据1+依据2）；notes.md 的 ### 勘误 与 errata.tsv 同步 |
| 不列勘误的候选 | p.45 脚注 10 先说审稿人「有理由不安」、又说「极限顺序无关」；p.7 叠词；p.38 `syt´ematique` | 前两条分别是修辞与（已收的）叠词，第三条是拼写 | 前者只记入 notes 的「未列为勘误的疑点」与 D3 的 gaps；后两者记为 E2/E3（medium/low） | notes 与 errata 交叉一致，无第三条重复 |
| errata.tsv 的字段数 | lint 要求每行 ≥9 个 tab 字段，`p[6]`=置信度、`p[8]`=状态、`p[7]`=影响卡片 | 手写时把「影响卡片」留空写成了连续两个 tab，行尾又少一个，字段错位到 10 个 | 改用脚本按 9 元素列表 `join('\t')` 生成，逐行自检 `len(p)==9` | 重跑 lint：`[ok] 包级检查：核对节 + errata 3 条` |
| audit_locators 的括号规则 | 该脚本只校验「同段内既出现 `p.N` 又出现 `(x.y)`」的 locator | Lemme/Prop 编号常不带括号（`Lemme 3.26`、`Proposition 3.29`） | 凡不带括号的编号，locator 只写 `A p.N`（或改引真正带括号的式子），避免被误判 mismatch | `audit_locators.py out/44_ggl44 44 54` → `OK: all locators with eq numbers match their pages` |
| 推导卡也需 summary/question | SCHEMA 只写概念卡必填，lint_cards.py 的 `check_card` 对所有类型都查 | 初版 4 张推导卡只写了 goal/setup/steps | 补 summary（≤120 汉字）与问句形式的 question | 补后 lint 0 error；summary 长度 45/67/58/73 汉字 |
| 版本信息冲突 | XREF.md 写「2011/35」，arXiv comment 只写 to appear | 三处独立来源（AMS review 转贴、Google Scholar、Ngô 简历）都是 *Ann. Sci. Math. Québec* 34 (2010), no. 2, 199–243 | notes.md 按「2010/34/199–243」写，并说明 v2 的 54 页与发表版 45 页排版不同、式号不可搬 | notes §4「版本与页码」已有交代；对外引用用发表信息，对内定位用 v2 页码 |
| 撞名四处的处理 | term_index 报 θ_v / Bun_G / z-扩张 / Poisson 求和 四处撞名 | 规则：译名以旧卡为准，同概念不重复造卡，只改标题/别名 | 逐条改别名：θ_v→「θ_v 的纤维积分定义」、Bun_G→「函数域上的 Euler 积展开」、z-扩张→「归约到半单单连通」、Poisson 求和→「Poisson 求和（自对偶 A^{S'}）」，并在 provenance_note 指向旧卡 | 重跑 term_index：`与既有语料撞名 0 处` |

## 判断轨迹的读法

- 弯路①③④是工具链问题（注入、截断、连字），教训是**引文一律交给脚本按 norm 定位收割**，不要手抄。
- 弯路②是数学判断问题，教训是**在把「看似反了」写成笔误之前，先用本文别处的显式公式反推一次**；这次反推直接救下一条假勘误。
- 手稿编号→页那一条是「记忆不可靠」的证据：4 处编号里错 1 处（Prop. 5.6），必须逐页扫。
