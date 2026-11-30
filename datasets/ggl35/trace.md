# trace

| 判断点 | 依据 | 结论与理由 | 事后确认 |
| --- | --- | --- | --- |
| 底本取 v1 还是 v3 | arXiv 两版源码都可下载；v3 是 2006-07-11 定稿，页数与 `txt/35` 的 155 页对齐 | 取 v3；v1 仅用于版本 diff | 卡片页号与式号全部与 v3 的 txt 对得上 |
| v1→v3 的差异能否直接充作 errata | 段落级 235 个 hunk、行级 387 个；按「含数字」筛出 29 个 hunk 逐一核，5 处是 v1 有误、v3 已改 | 不能：底本即 v3，作者已订正，记成 errata 会与底本自相矛盾 | 5 处写进 notes 4.3 的「作者修版」，`errata.tsv` 保持 0 行（真实弯路一） |
| p52「see Sect. 22, where the latter notion is introduced」是否错引 §20 | p110 原文：§20 引入 group-scheme 在 abelian 范畴上的作用，§22 把它推广到 group ind-schemes；p48 引 §20.4 是因为那里的群是 I（group-scheme） | 引用正确：p52 的对象是 G((t))（ind-scheme），正属 §22，撤销 errata 候选 | 从候选表删除，notes 4.3 记为「已排除」（真实弯路二） |
| p95 的 Gr_G^{ρ̌}−Gr_G^{ρ̌} 上下同标是否笔误 | 查 v3 源码该处为 `$\ol\Gr_G{}^{\check\rho}-\Gr_G^{\check\rho}$`，即闭包减轨道 | 不是笔误，是 txt 抽取丢了 `\ol` 的上划线 | 不改卡片，notes 4.3 记一条排除理由 |
| Thm 2.6.1 的映射方向与目标子函子 | p24–25 证明：C-点先当 G-局部系统 → Deligne 延拓唯一性 → B-丛唯一延拓 → 用 t^{ρ̌} 规范化 → (2.8) 逐阶唯一解 | Op^nilp_g→Op_g(D×) 是闭嵌入，且同构到 Op^{RS,̟(−ρ̌)}_g | 推导卡 `nilpotent-to-regular-singular` 的三步按此写 |
| Lemma 5.2.1 的证明到底在 §7.7 还是 §7.8 | p49 原文「The following will be established in Sect. 7.7」 | §7.7；此前按 §7.8 记是错的 | 已改 `iwahori-monodromic` 卡的 gap_note |
| Prop 13.1.2 与 Prop 13.2.1 的页码 | 逐页 grep 正文而不是凭印象 | 分别在 p84 与 p85（原以为 p85/p86） | 卡内 pages 与 anchor 同步 |
| C 类来源的 anchor 怎么写 | lint 的 anchor 正则对 A/B/C/D 一视同仁：`^[A-D] p\.\d+` | 统一写成「C p.N 书目缩写 §x」，书目细节移到 section 字段 | 18 个卡片文件批量改写后 lint 通过 |
| 6 条 A 类 quote 的页码不符 | 自写 qcheck（复刻 verify_pages 的归一化：去 ligature、小写、只留 a-z0-9，逐页搜子串）报出实际页 | 逐条改 pages/anchor（如 `the given reductions of` 在 p28、`the left derived functor of` 在 p64） | qcheck 复跑 bad 0 |
| gen1.py 报 `invalid escape sequence '\m'` | Python 把 `\mathbb` 的单反斜杠当转义；另扫全卡 \t\n\r\b\f\a\v 控制字符 | 只是告警：控制字符扫描 bad 0，说明没有 `\t`/`\n` 被误转义，JSON 内容无损 | 保留原样，不再改源码（真实弯路三） |
| 卡数定 14 概念 + 5 推导 | 主线是 opers/Miura → critical level 中心 → 主猜想 → regular opers/Hecke → Wakimoto → Π/Π_reg → 半无限；155 页不可能全逐行 | 取 14+5，落在规格 13±2 / 5±1 内 | lint 通过，related 全部指向本包已存在卡 |
| ext-vacuum-sym 该拆两张还是合一张 | Thm 8.9.1 与 8.11.1 共用 (8.4)(8.5) 与同一个 Ext^•(V_crit,V_crit) 计算，拆开会重复 | 合成一条 4 步链（[ABG]→(8.4)→[FT]→(8.5)→8.11.1） | 推导卡 4 步，provenance 全 A，gaps 为空 |
| anchor 里写 (6.3.2) 还是 thm 6.3.2 | audit_locators 只匹配两段式 `\((\d+\.\d+)\)`，并要求该页真有这个字面串 | 主定理编号一律用三段式「thm 6.3.2」「thm 2.6.1」，避免把三段号误当式号去查 | audit 0 mismatch |
| `errata.tsv` 是否允许只有表头 | BRIEF §9.2 只在「与 ≥2 处独立出处冲突且本篇内部不自洽」时才要求 high 勘误；本轮两条候选都排除 | 只留 9 列表头，并在 notes 4.3 写明排除依据 | lint 未报 errata 相关错误 |
