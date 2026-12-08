# 第 46 篇 · 判断轨迹（trace）

> 四栏：判断点 / 依据 / 结论与理由 / 事后确认。只记真实做过的判断；⚠ 为真实弯路（写错—发现—改正）。
> 页码一律 PDF 页序（= 印刷页 + 9）。

| # | 判断点 | 依据 | 结论与理由 | 事后确认 |
|---|---|---|---|---|
| 1 | 页码口径到底怎么算 | `txt/46/p010.txt` 页脚为 1、`p013.txt` 页脚为 4，两者都给出 PDF = 印刷 + 9 | 全包统一用 PDF 页；卡片 `pages`、errata、notes 一律 PDF 序，避免与 v1/v2 印刷页混淆 | `verify_pages` 61 条 0 问题；audit 无页码错位 |
| 2 | 第 7、8 章标题我一开始记成“Fourier expansions of Eisenstein series / Langlands constant term” | 扫 `txt/46/p006.txt`–`p008.txt` 目录页 | 实际是 **Ch.7 Fourier expansions**、**Ch.8 Langlands constant term**；照目录定名，不凭印象 | notes 骨架表按目录逐章落位，14 章齐全 |
| 3 | ⚠ Thm 1.2、Thm 1.3 的页码 | 初读 §1.4 时以为两条定理都在 p.13（Motivation 开头），但引文抽取标签 `T12_p020`、`T13_p021` 指向 20/21 | 以正文实际出现页为准：Thm 1.2 在 p.20、Thm 1.3 在 p.21；改掉初稿里的 p.13 | `notes.md` 主定理清单与卡片 `theorems` 页码一致；audit 通过 |
| 4 | 全书主线取舍（375 页，只做 20+8） | 目录 + 各章首页主定理（Thm 9.1、10.1、11.1、12.1） | 取“Eisenstein 级数→常数项→C&S→Hecke/L-函数”一条主线；§13 弦论振幅只留一张 `small-representation` + 一张推导卡，枝节（Arnoldi、表 2.1 细节）进 notes 不建卡 | 卡数 20/8 在 ±2 内，章节覆盖 1–13+附录 |
| 5 | ⚠ (10.22) 的引文在 p.188 抽出来只有 10 个字符 `(10.21) 179` | 首版 `A1022_p188` 长度 10（<12 下限，lint 会拒） | 换页重抽 `A1022b`（p.189），得到真正的公式行；拿到 (10.23) 全文 | 卡片 quote 改为 p.189 版本；E1 候选由此而起，但后来复核撤回 |
| 6 | E1 候选复核 | 两卡 quote 与 errata 自相矛盾；回 v2 p.189 逐字读 (10.23) | 原文两版都带 $w_i$、$\alpha_i$，$w_i\alpha_i=-\alpha_i$，公式自洽 → 判**撤回**，不改卡、不加 corrections | errata E1 删除；两卡 corrections 删除 |
| 7 | E2/E3 候选复核 | 回 p.175 查 (9.29)、p.260 查 (12.87)，并核 notes 的 E7「133」 | (9.29) 实为 archimedean Gindikin–Karpelevich 引理；(12.87) 在印刷 251 页；「133」只在目录出现 → 三条全部撤回 | errata 清空；notes §4.3 留复核记录 |
| 8 | ⚠ `automorphic-representation-sl2` 引 T105（p.196）却把 pages 写成 [211,211] | 写卡时先把 pages 定在 §12 的叙述页，后发现 anchor 用的是 p.196 | 改引 `T1212_p261`（p.261）＋`A1287_p259`（p.260），pages 同步；理由：本卡主题是自守表示，§12.2 的 T1212 才是定义处 | lint 的 quote-page 一致性与 verify 均通过 |
| 9 | ⚠ errata「影响卡片」列分隔符 | 首版用全角「；」写两张卡，lint 报“影响卡片 … 不存在”；读 `tools/lint_cards.py:243-250` 发现按 ASCII `,` split | 改用半角逗号；同时补 notes 的 `### 勘误` 小节（lint 用 `seg.split("### 勘误")` 判定） | lint 包级检查 `[ok] 核对节 + errata 3 条` |
| 10 | ⚠ 撞名 12 处的处理方式 | `term_index.py check` 初报 9 处，改名后又余 3 处（langlands-dual、satake、whittaker model） | 原则：译名以旧卡为准、不重复造卡、不删旧卡；做法是给本卡标题/别名加**尺度限定**（GL(n)、adelic、(Thm 10.1) 等），使一名一卡可区分 | 复检 `撞名 0 处`；12 处逐条写在 notes §3.1 |
| 11 | ⚠ 首版 write 里的 LaTeX 单反斜杠 | `"$\\SL(2,\\Z)$"` 这类写法在 write 内容里成了非法 JSON 转义，脚本读卡时报 `Invalid \escape` | 用 repair 脚本统一把非法转义补成双反斜杠，之后写卡一律双反斜杠 | `json.load` 28 张全过；lint 0 错 |
| 12 | ⚠ (5.112) 在 p.99 还是 p.100 | audit 报 `eq(5.112) not on p.99-99; found on [100]` | 把该卡 3 处 `p.99` 改 `p.100`（含公式标注与 anchor）；理由：式号以 PDF 页实际出现为准，audit 的 eq 定位是硬证据 | audit 复跑 `OK: all locators with eq numbers match their pages` |
| 13 | satake/hecke 是否并卡 | 本书 §12.1 的 Satake 与 §12.3 的 Hecke 算子（12.2)(12.7）是两件事，但共用双陪集语言 | 分开：`spherical-hecke-algebra` 记结构与同构，`hecke-correspondence` 推导卡记双陪集作用的具体计算；不合并以免一个卡讲两套论证 | 两张卡 related 互指，lint 通过 |
| 14 | §13 弦论部分做到什么程度 | 本书 §13 与 23 篇的物理背景重合度高，且本篇主线是自守表示 | 只建 `small-representation`（概念）与 `small-rep-four-point`（推导）两张，$D^4R^4$ 与 U-对偶表细节进 notes，不单独建卡 | notes §1 骨架里注明“§13 只取四点振幅主线” |
| 15 | ⚠ 初稿 errata 与 notes 不一致 | 交叉对照发现 errata.tsv 的 E2/E3 与 notes §4.4 完全不同 | 逐条回原文核：E1 自相矛盾、E2/E3 页号错位；决定全部撤回并留复核记录 | 四项复跑通过；errata 仅表头 |

## 弯路小结（写错—发现—改正）

1. **Thm 1.2/1.3 页码**（第 3 行）：凭阅读印象记成 p.13，被引文标签纠正为 p.20/21。
2. **(10.22) 引文为空**（第 5 行）：`A1022_p188` 抽出 10 字符，换页重抽才拿到真公式，由此拿到 (10.23) 全文；后来复核表明两版此式一致，E1 撤回。
3. **T105 页码错配**（第 8 行）：anchor 与 pages 分属两处，改为同页引用。
4. **errata 分隔符 + notes 缺小节**（第 9 行）：读 lint 源码后才改对。
5. **撞名处理**（第 10 行）：从“想删卡”改为“加限定”，不碰旧库。
6. **LaTeX 单反斜杠**（第 11 行）：JSON 非法转义，脚本修复。
7. **(5.112) 页码**（第 12 行）：audit 抓到，改 3 处。
