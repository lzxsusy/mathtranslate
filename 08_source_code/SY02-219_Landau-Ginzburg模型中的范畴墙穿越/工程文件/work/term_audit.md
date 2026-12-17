# SY02-219 术语独立审校报告

- 审校：sy0219-terms（只审不改；除本文件外未改任何文件，未做 git）
- 日期：2026-12-16
- 方法：`glossary.tsv` 198 条逐条比对 TERMS.tsv（精确+宽松匹配）与 GMN 总表；检索 SY02-214/215/216、SY01-27/28/34/38、SY03-24/25、SY02-102/109/125 的 glossary/术语表；用源 tex（去注释）统计频次，以 `pages/pNNN.txt` 核页码；抽查 `通读笔记.md`、`definitions.tsv`、`术语裁定建议.md`、`BRIEF.md`。
- 证据简写：TERMS=`01_corpus_zh/数语规范/TERMS.tsv`；GMN=`10_gmn_series/术语/glossary_master.tsv`；SY03-25 术语总表=`08_source_code/SY03-25_红外代数/工程文件/术语总表.tsv`；SY02-216 glossary=`08_source_code/SY02-216_来自Dirac零模的墙穿越/工程文件/work/glossary.tsv`；SY02-125 glossary=`08_source_code/SY02-125_Chern-Simons理论的解析延拓/工程文件/work/glossary.tsv`；源文页=`工程文件/work/pages/pNNN.txt`。
- 证据等级：frozen > GMN 定 > 候选 > 自拟；近期工程只作旁证，不当作中文社区标准。

## 结论摘要

逐条核 198 条。硬冲突 2（需改 1）：puncture 穿孔→穿刺点（GMN 定）；Remark 注记 vs T1660 frozen「笔记」（建议豁免）。建议改 5 条（含该硬错）：穿刺点、缠绕数、接合点、三角 A∞-范畴、Euler 依据订正。漏收 17 条；definitions 2 处 A∞ 缺连字符。14 项冻结裁定全部同意（fan 与 SY03-25「扇」差异已知）。

## 表 A：硬冲突 / 建议改

本表 6 行：硬冲突 2（A1 需改，A2 建议豁免）；A1、A3–A6 合计需改/订正 5 条。

| # | glossary 行/ en | 现译 | 建议 | 依据（等级） | 影响面 |
|---|---|---|---|---|---|
| A1 | L132 `puncture` | 穿孔 | **穿刺点**；`punctured` 作「带穿刺点的/去心的」 | **硬冲突**：GMN 总表「puncture=穿刺点」（定；统计 穿刺点588 / 穿刺172 / puncture88）；`08_source_code/SY01-34_BPS态与谱网络讲义/工程文件/work/glossary.tsv` 同；TERMS T1543「穿孔」为 D 候选，低于 GMN 定 | 源文 p54「punctured complex plane」、p64「puncture at X=0」（2 处，另 punctured 1 处）；术语卡 1 条 |
| A2 | L136 `Remark` | 注记 | **保留注记**，Lead 登记对 T1660 的豁免；若机械执行 frozen 才改「笔记」 | **硬冲突**：TERMS T1660「Remark=笔记」（I 级 frozen；依据仅本库术语表，出处 SY02-09 第2讲）。但中文数学通行「注记」（知乎专栏 https://zhuanlan.zhihu.com/p/355540293）；本库 SY03-24/25 亦用注记；「笔记」义为 notes | 正文 6 处 Remark：p10、p28、p35、p38、p46、p70；术语卡 |
| A3 | L185 `winding number` | 绕数 | **缠绕数**；如保留「绕数」，请删去 basis 中「近期数学物理工程多用此」并书面登记对 T2186/SY03-25 的偏离 | **候选/近工程冲突**：TERMS T2186（D）作「缠绕数」；SY03-25 术语总表「winding number 缠绕数」定（原文29处）；SY01-49 亦用缠绕数；SY01-17/SY01-03 用绕数 | 正文 8 处：p52–53、p64、p66（§7.2、§8.3） |
| A4 | L24/61/166 `brane junction` / `domain wall junction` / `thimble junction` | 膜结 / 畴壁结 / thimble 结 | **接合点**（膜接合点 / 畴壁接合点 / thimble 接合点）；如从 GMN 候选则「汇点」，请 Lead 拍板；不建议继续无说明地用自拟「结」 | **候选/近工程冲突**：GMN 总表「junction=汇点」（GMW1 自拟，候选）；SY03-25「domain wall junction=畴壁接合点」定、「junction=接合点」（binding point=结合点 定）；「结」易与 knot 混 | 正文 junction 7 处：p9、p10、p24、p39、p40、p58、p67（另参考文献 p78 2 处）；definitions L35「thimble 结」1 处（非术语条目） |
| A5 | L169 `triangulated A∞ category` | 三角 A∞ 范畴 | **三角 A∞-范畴** | **内部不一致（冻结约定）**：Lead 冻结 + TERMS T0022/T0019（frozen）均带连字符；同表 L3/L4/L5/L6 已用 A∞-；本条与 note 列 L58/89/199、definitions L27/28 的旧写法不一致 | 源文脚注6（p9）1 处；术语卡 1 条 |
| A6 | L64 `Euler characteristic` | Euler 示性数 | 译名可保留；把 basis 改为「T0610 作欧拉示性数；本表从人名风格」或 zh 改「欧拉示性数」 | **依据订正**：TERMS T0610（D 候选）作「欧拉示性数」，与本条 basis 所引不一致；SY02-102 用 Euler 示性数，SY02-125 用 Euler 数；GMN 无条 | 源文 p5 (7) 1 处；术语卡 1 条 |

## 表 B：漏收关键术语（按概念重要性+源文频次）

| # | en | 建议译名 | 依据 | 文中位置（频次） |
|---|---|---|---|---|
| B1 | `categorified` / `categorify` | 范畴化的 / 范畴化（`categorified wall-crossing`=范畴化的穿墙；与 `categorical`=范畴（的）区分） | TERMS T0246（frozen，范畴化）、T0242–T0245（categorical=范畴）；SY03-25 术语总表「categorified=范畴化的」；源文两词并用 | §1.1 p4–5；§1.3 p9；§1.4 p11；§3.2 p24；§5 p37；§9 p66–67；categorified 7 次、categorify 8 次 |
| B2 | `mapping cylinder` | 映射柱 | definitions.tsv:32 已有「映射柱」；glossary L52 `Cyl`=映射柱（Cyl）；源 App A (378) p69、§6.3 p46 (238) | p46、p69–70；6 次 |
| B3 | `trigonometric LG model` | 三角 LG 模型 | 源 §8.2 标题 p59；§7.3 p54–56；与 glossary 四次/椭圆 LG 模型并列 | p54–56、p59；trigonometric 5 次 |
| B4 | `translation`（时空） | 平动（时空平移） | 源 p5（translational mode）、p20（translational invariance）、p23、p25（modulo translations）、p64；definitions.tsv:15「模平动」；与 glossary `shift`=平移 区分 | p5、p20、p23、p25、p64；5 次 |
| B5 | `twisted mass` | 扭转质量 | SY03-25 工程文件/术语总表.tsv:6「twisted mass 扭转质量 定，不用扭曲质量」；源 §1 p4、§9 p66 | p4、p66（另 refs p77）；3 次 |
| B6 | `graded trace` | 分次迹 | definitions.tsv:36 已有；源 §1.1 p5 (7)、p6 | p5–6；2 次 |
| B7 | `cyclic tensor product` | 循环张量积 | 源 §3.2 p25 (104)、p28 (114)；cyclic=循环（见 cyclic fan） | p25、p28；2 次 |
| B8 | `graded vector space` | 分次向量空间 | 源 App B p71 (394)、p74 (412)；TERMS T0834「graded=分次的」（D 候选） | p71、p74；2 次 |
| B9 | `broken flow` | 断裂流（线） | 源 §3.2 p26、p27；`通读笔记.md`:74 作「断裂流线」 | p26–27；2 次 |
| B10 | `BPS ray` | BPS 射线 | GMN 总表「BPS ray=BPS 射线」（定，GMN2 §1）；SY03-25 术语总表 定；源 §1.3 p9 | p9；1 次 |
| B11 | `BPS spectrum` | BPS 谱 | 源 §1.1 p15；glossary 有 BPS index/state，未收 spectrum | p15；1 次 |
| B12 | `dg algebra` / `differential graded algebra` | 微分分次代数（dg 代数） | TERMS T0507（D 候选，微分分次代数）；源 §5.1 p38 Remark；glossary L58 dg-category=微分分次范畴 | p38；1 次 |
| B13 | `Morse complex` | Morse 复形 | 源 §3.1 p21 (78)；glossary 有 Morse theory/function/index，未收 complex | p21；1 次 |
| B14 | `half-BPS interface` | 半 BPS 界面 | 源 §1.3 p10；glossary half-BPS=半 BPS | p10；1 次 |
| B15 | `Z_N grading` | Z_N 分次 | definitions.tsv:11 已有；源 §3.1 p23「grade R_ij by Z_N」；glossary 有 Z_N-symmetric | p23；1 处 |
| B16 | `minimal model` | 极小模型 | TERMS T1243（D 候选）；源 §8.3 p63「deformed A_{N-1}-minimal models」 | p63；1 次 |
| B17 | `Morse polynomial` | Morse 多项式 | 源 App C p76；glossary 有 Morse function，未收 polynomial | p76；1 次 |

## 表 C：确认通过的关键裁定（Lead 冻结项）

| # | 冻结项 | 结论 | 证据 |
|---|---|---|---|
| C1 | `wall crossing`=穿墙；题名/文件名「墙穿越」仅限题名 | 同意 | GMN 总表「wall-crossing 穿墙（定；不用墙穿越）」；TERMS T2148（D 候选）；SY02-216 glossary 同；SY02-216 题名先例；BRIEF §二 |
| C2 | `wall of marginal stability`=边缘稳定墙 | 同意 | GMN 总表（定；不用「边际稳定」）；SY02-216；TERMS T2149「边际稳定性墙」为 D 候选，按 GMN 定弃用 |
| C3 | `thimble` 保留英文、首现 thimble（顶针）、不用厚片 | 同意 | TERMS T2009（frozen，保留 thimble，依据仅本库术语表）；playbook 01「保留英文的术语」及例「Lefschetz thimble（顶针）」；SY03-25 术语总表「Lefschetz 顶针 定，禁厚片」、`SY01-04 源码/appendix_glossary.tex:108`「thimble（顶针，首次括注）」；SY02-125 用厚片属近期工程差异，低于 frozen |
| C4 | `fan` 保留英文 | 同意（附注） | GMN 未收；TERMS T1351「normal fan=法扇」为另一概念；GMN 对 web 亦保留英文。但 SY03-25 用「扇/半平面扇/循环扇」（定；半平面扇 55 处、循环扇 46 处），与此案系列内不一致；保留 fan 的代价是不与 GMW2 同形，好处是避免与环簇法扇/扇区混。建议导读/术语卡说明；Lead 冻结可从 |
| C5 | `A∞-范畴` / `A∞-代数` 带连字符 | 同意 | TERMS T0019（A∞-代数，frozen）、T0022（A∞-范畴，frozen）；T0014/T0015 候选无连字符；SY03-25 对 category 用 A∞-范畴、对 algebra 用 A∞ 代数，本身混用；Lead 取 frozen 为准 |
| C6 | `cone (Cone)`=映射锥（Cone） | 同意 | TERMS T1215「mapping cone=映射锥」（D 候选）；源 App A (371) Cone(f)=B⊕A[−1]；不泛称「锥」可避免与 nilpotent cone 等混 |
| C7 | `categorical`=范畴（的） | 同意 | TERMS T0242「categorical equivalence=范畴等价」、T0243「categorical obstruction=范畴障碍」（frozen）、T0244「categorical symplectic geometry=范畴辛几何」（frozen）、T0245「categorical trace=范畴迹」；T0246「categorification=范畴化」（frozen）；SY03-25 有「范畴化传输」异例，但 TERMS 优先 |
| C8 | `categorical wall-crossing`=范畴穿墙 | 同意 | 上条 + wall crossing=穿墙；源文标题、§4；题名仅「墙穿越」属登记例外 |
| C9 | `interior amplitude`=内部振幅 | 同意 | 源文 §3.2 (119) p28 及 [GMW]；SY03-25 术语总表「interior amplitude 内部振幅」定（译文93处）；glossary I 级自拟可从 |
| C10 | `ζ-instanton`=ζ-瞬子 | 同意 | GMN「instanton=瞬子」（定）；TERMS T1015；源文 §3；ζ 保留、全篇连字符一致 |
| C11 | `fermion degree`=费米子次数 | 同意 | 源文 §7 标题 p50；TERMS T0659「fermion number=费米子数」；与算子 F 的「费米子数」区分 |
| C12 | `contraction pairing`=收缩配对 | 同意 | 源文 (98) CPT pairing、(122) contraction maps；K_ij；「收缩」通行；本文以 CPT pairing 为主名，contraction pairing 为别名（I 级），建议首现括注 CPT 配对 |
| C13 | `gradient polygon`=梯度多边形 | 同意 | 源文 p24 (103)「BPS or gradient polygon」；glossary BPS polygon 同义 |
| C14 | `canonical representatives`=典范代表 | 同意 | 源文 §4「Canonical Representatives」段 p34 (161)–(165)；TERMS T0228「canonical bundle=典范丛」支持「典范」 |

**结论：14 项冻结裁定全部同意。** 附注见 C4（fan 与 SY03-25 的系列差异）、C3（thimble 与 SY02-125 的近期工程差异）。

## 表 D：definitions.tsv / 术语卡不一致项

| 文件:行 | en | definitions 中文 | glossary 中文 | 处理 |
|---|---|---|---|---|
| definitions.tsv:27 | A∞ algebra | A∞ 代数 | A∞-代数（glossary L3） | 改 definitions 为「A∞-代数」 |
| definitions.tsv:28 | A∞ morphism | A∞ 态射 | A∞-态射（glossary L5） | 改 definitions 为「A∞-态射」 |

- 其余术语中文与 glossary 一致：`half-plane fan`=半平面 fan（def L7）、`cyclic fan`=循环 fan（def L14）、`bare thimble category`=裸 thimble 范畴（def L21）、`physical brane category`=物理膜范畴（def L22）、定义文 L23 的「边缘稳定墙」、各 thimble/fan 复合词均同。
- `definitions.tsv` 有而 glossary 无的条目：`mapping cylinder`、`graded trace`、`Z_N grading`（已入表 B）；`ζ_{ji}（soliton phase）`（源文未见该短语）、`main categorical wall-crossing theorem`、`N_{ij}∈{0,1} theorem`（定义/定理标签，非源文术语）。
- 资料卡目录 `资料卡/` 为空（本次核对时无文件），尚无可比对的 04 术语文献勘误卡。

## 不确定项、证据等级与需同步事项

### 保留不改的候选级差异（非硬冲突）

- **Hilbert space**：T0927（D）作「Hilbert 空间」；glossary 作「希尔伯特空间」。GMN 正文说明用「希尔伯特空间」、SY02-125 用「Hilbert 空间」，中文两式均通行，保留（I）。
- **local operator**：T1172（D）作「局部算符」；GMN `operator` 系列作「算子」、SY03-25 定「局部算子」；保留「局部算子」。
- **non-renormalization theorem**：T1339（D）作「不重整化定理」；近期工程（SY01-26/27 等）多作「非重整化定理」；保留。
- **web-based formalism**：GMN 候选作「网络形式（web 形式）」、SY03-25 定「web 形式化」；glossary 作「web 形式体系」，源文仅 1 处；可保留，若求系列统一可改「web 形式化」。
- **taut web**：SY03-25 定「紧绷 web」（taut=紧绷）；glossary 作「taut web（绷紧 web）」（源文 7 处）；两词同义，可保留，若求统一可改。
- **Kähler**：GMN 定「凯勒」；TERMS T1091（frozen）作「Kähler form=Kähler 形式」；本文源文只用 Kähler manifold/metric，无 Kähler form，故不冲突；日后若出现 Kähler form 需 Lead 另裁。
- **Morse theory**：SY03-25 术语表列为两案待终审（「莫尔斯理论（Morse theory）」/「Morse 理论」）；本表取「Morse 理论」，与 TERMS T1295/T2056 等一致。

### 其他需 Lead 同步的旧文本

- `通读笔记.md`:355 与 `术语裁定建议.md`:5/24 仍写「A∞ 范畴/A∞ 代数不加连字符」，已被 Lead 当前冻结推翻；建议同步修改或通知译手，否则旧文与 glossary/definitions 冲突。
- glossary note 列 L58、L89、L199 仍作「A∞ 范畴」，宜随冻结改为「A∞-范畴」（note 列，不影响 zh 列）。
- `definitions.tsv` L27/L28 见上表 D。
- `通读笔记.md`:355 的旧「A∞ 不加连字符」若保留，会与 A5 建议的「三角 A∞-范畴」及 Lead 冻结持续冲突；建议 Lead 明确以冻结为准。

### 证据等级说明

- **frozen**：TERMS T2009（thimble）、T0019/T0022（A∞）、T0508（dg-category）、T1569（拟同构）、T2048（三角范畴）、T1230（MC 元）、T1660（Remark）等。
- **GMN 定**：puncture、wall-crossing、wall of marginal stability、BPS ray、BPS index/state/bound、instanton、soliton、superpotential、marginal stability、domain wall、Kähler、web 等；是本次判定的最高外部等级。
- **候选**：T2148、T2149、T2186、T0610、T0507、T1243、T0927、T1172、T1339 等 D 级；不能当作已定稿，只在无更高等级时可用。
- **自拟/近期工程**：本表对 fan、categorical、interior amplitude、contraction pairing、canonical representatives、gradient polygon 等的裁定主要来自 Lead/原文/近期工程，已分别标明；`fan` 与 SY03-25 的「扇」、`categorical` 与 SY03-25 的「范畴化」是已知系列差异，但前者是 Lead 明冻结、后者有 TERMS T0242–T0245 支持。
- 补充核查：源文无「Kähler form」「B-brane」用法，故不列；`Morse complex` 已入 B13；`soliton phase` 源文未见，未强列。
