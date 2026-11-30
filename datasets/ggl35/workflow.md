# workflow（ggl35 首轮卡片包执行记录）

## 0 环境与底本

- 仓库：`ggl_文献库`；本篇目录 `out/35_ggl35/`。
- 底本：arXiv:math/0508382v3（155 页 PDF，`pdf/35_I_math_0508382.pdf`），抽文 `txt/35/p001..p155.txt`。PDF 页 = 印刷页。
- Python：本机 DSH 运行时 python（不用系统 python）。
- 临时脚本放在仓库外的 `_tmp_g35/`（生成器、引文核对、计数），不进入发布目录。

## 1 读规格与底本

1. 读 `TASK.md`、`XREF.md`、`BRIEF.md` §9/§10、`cards/SCHEMA.md`、`tools/lint_cards.py`、`tools/verify_pages.py`、`tools/term_index.py` 与外部 `audit_locators.py` 的源码，确认字段约束与三项自动化检查的判定细节。
2. 按「摘要 + 引言 + 逐节定理陈述」读底本：Introduction（p2–13）全读；§1–§4（opers、奇异点、Miura、groupoid）逐节读；§5–§9（范畴、主猜想、generalities、regular opers、Thm 8.11.1 证明）逐节读；§10–§13（自由场、Wakimoto）读构造与结论；§14–§18（Π、Π_reg、证明、半无限上同调）读定理与证明骨架；§19–§23 只扫小标题。
3. 主线公式逐一回原文核：式 (1.7)、(2.4)–(2.9)、(3.1)–(3.3)、(4.7)、(5.1)、(6.1)、(8.4)–(8.5)、(13.1)、(15.1)、(17.1)。

## 2 外部校正（BRIEF §9）

- 下载 arXiv 源码两版：`https://arxiv.org/src/math/0508382v1`、`.../v3`，解包到 `external/v1/paper.tex`、`external/v3/paper.tex`；这两个源码与 diff 只留在 `external/`，不入发布仓。
- 段落级 diff（按空行切段、压缩空白）：v1 2427 段 / v3 2495 段，235 个 hunk（行级 387 个，多为换行重排）。其中含数字变化的 29 个 hunk 逐一人工核，得 5 处内容修补（都是 v1 有误、v3 已订正）；因底本即 v3，这 5 处只记入 `notes.md` 的「作者修版」，不记 errata。
- 外部独立出处四条 + 库内旧卡：Beilinson–Drinfeld（opers/延拓/Γ(Gr,F_V)）、Frenkel 的 Langlands 讲义 hep-th/0512172（中心/free field/局部猜想）、Frenkel 的 Wakimoto 论文（Prop 6.3/Remark 6.4/Prop 10.4）、Bezrukavnikov（Thm 6.2.3/6.3.1 的黑箱），以及 ggl17/ggl18 旧卡。表见 `notes.md` §4.2。

## 3 建卡

- 14 张概念卡：local-langlands-category、oper、nilpotent-oper、regular-oper、miura-oper、critical-level-center、iwahori-monodromic、partially-integrable、main-conjecture、thickened-steinberg、hecke-eigensheaf-category、wakimoto-module、projective-pi、semi-infinite-cohomology。
- 5 张推导卡：ds-normal-form（Prop 1.3.1）、nilpotent-to-regular-singular（Thm 2.6.1）、miura-to-h-connection（Prop 3.3.1）、wakimoto-verma（Prop 13.2.1）、ext-vacuum-sym（Thm 8.9.1 → 8.11.1）。
- 全部 `rights=rewritten`、`id` 前缀 `ggl35/`；建卡时 `status=draft`，四项自检通过后统一提升为 `dev`（与库内 12/17/26 号包一致）。
- A 类 quote 先用自写脚本按 `verify_pages.py` 的同一归一化逐页预检（38 条），全部命中后再跑正式检查。

## 4 自检（原始输出）

### 4.1 lint

```
$ python tools/lint_cards.py out/35_ggl35 --max-pages 155 --strict
[ok] 包级检查：核对节 + errata 0 条
[done] 卡 19 张（概念 14 / 推导 5），错误 0
[exit 0]
```

### 4.2 页码与引文

```
$ python tools/verify_pages.py out/35_ggl35 --strict
[done] 核对 38 条（跳过非 A 来源 18 条），问题 0 条
[exit 0]
```

### 4.3 术语索引

```
$ python tools/term_index.py check out/35_ggl35/cards
[撞名] ggl35/concept/critical-level-center  «Feigin-Frenkel center»  ↔  glc:glc/concept/feigin-frenkel-center（Feigin-Frenkel center）
[撞名] ggl35/concept/oper  «oper»  ↔  bdh:bdh/concept/g-oper-definition（oper）
[撞名] ggl35/concept/semi-infinite-cohomology  «semi-infinite cohomology»  ↔  glc:glc/concept/drinfeld-sokolov-reduction（semi-infinite cohomology）
[撞名] ggl35/concept/thickened-steinberg  «Steinberg variety»  ↔  satake17:satake17/concept/springer-resolution（Steinberg variety）
[done] 检查 19 张卡，与既有语料撞名 4 处
[exit 0]
```

撞名只报告、不失败（未加 `--strict`）；处理方式见 `notes.md` §3.1（保留并区分语境，另删去一个过泛别名「Hecke category」）。

### 4.4 定位器与式号

```
$ python audit_locators.py out/35_ggl35 35 155
OK: all locators with eq numbers match their pages
[exit 0]
```

## 5 返工记录

| 问题 | 表现 | 处理 |
| --- | --- | --- |
| C 类来源的 anchor 写法 | lint 报 anchor 不匹配 `^[A-D] p\.\d+`（原写 `C hep-th/0512172 §8.2`） | 统一改成 `C p.N 书目缩写 §x`，批量改 18 个文件 |
| sketch/gap 的 gap_note | lint 报空 gap_note | 补写「原文给出证明骨架，本卡未逐步核对全部技术细节」等 |
| 6 条 A quote 页码不符 | 预检脚本报实际页（如 `the given reductions of` 实在 p28） | 逐条改 `pages` 与 anchor |
| Lemma 5.2.1 的证明位置 | 原记 §7.8 | 回原文 p49「Sect. 7.7」，改卡 |
| notes.md 的节标题 | lint 要求 `##` 后有编号须带「.」或「、」 | `## 4 核对与勘误` 改为 `## 4. 核对与勘误` |
| 一个别名字符串乱码 | `local-langlands-category` 的某别名是 GBK 乱码 | 改为「C_σ 范畴（局部几何 Langlands）」，并全卡扫描 U+FFFD：0 处 |
| 摘译长度 | 首版三段汉字数 129/108/58，不足 150 | 换/扩原文段落：p2 扩到「范畴代替表示」、p24 换成 p52、p106 换成 p89，终稿 244/220/191 |

## 6 产物

| 产物 | 内容 |
| --- | --- |
| `notes.md` | 五节：骨架表（22 行）、主定理清单（16 条）、与已译文献接口（撞名 4 处处理 + 已译篇对照表 7 行）、核对与勘误（XREF 五项回填 + 外部来源 5 行 + 勘误说明）、不懂/遗留 7 条 |
| `cards/concepts/*.json` | 14 张 |
| `cards/derivations/*.json` | 5 张 |
| `terms.tsv` | 29 条术语（英文 / 中文定名 / 首见页 / 备注） |
| `excerpts.md` | 3 段摘译（p2 / p52 / p89），汉字数 244 / 220 / 191 |
| `errata.tsv` | 仅 9 列表头，0 条数据行（两条候选均排除，见 notes §4.3） |
| `trace.md` | 14 条四栏，其中 3 条真实弯路（v1→v3 diff 落空、p52 §22 误判、`\m` 转义虚惊） |
| `external/` | v1/v3 源码、两版 diff（不入发布仓） |
