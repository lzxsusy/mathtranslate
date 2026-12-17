# SY02-219 BRIEF — Landau–Ginzburg 模型中的范畴墙穿越（Khan–Moore）

> 任务来源：`_meta/Moore文献翻译队列_2026-12.tsv` 第 09 项（2026-12-16 晚认领）。
> Lead：本会话。分工原则：**Lead 负责认领、术语冻结、分块派活、装配与验收；正文与资料卡由子智能体完成。**

## 一、底本

| 项 | 内容 |
|---|---|
| 作者 | Ahsan Z. Khan, Gregory W. Moore（Rutgers NHETC） |
| 标题 | *Categorical Wall-Crossing in Landau–Ginzburg Models* |
| 出处 | arXiv:2010.11837v1 [hep-th]，2020-10-22，80 页 |
| 底本 | `工程文件/work/底本.pdf`（L4，不入仓；已在 .gitignore 规划） |
| 作者 LaTeX 源 | `工程文件/work/arxiv_src/Aspects_of_Categorical_Wall-Crossing.tex`（873 行，145,875 字符）+ 18 个图件；L4 不入仓 |
| 页文本 | `工程文件/work/pages/pNNN.txt`、`fulltext.txt`（由 translate_kit prep 生成，L4） |

初判结构（待 architect 以源码核对后写入通读笔记）：§1 p1–10；§2 p11–19；§3 p20–29；§4 p30–36；
§5 p37–39；§6 p40–49；§7 p50–56；§8 p57–65；§9 p66–67；附录 A p68–70、B p71–？、C p？–75；文献 p76–80。

## 二、目标与译法

- 读者：懂二维 N=(2,2) 场论、BPS 态与 A∞ 范畴的研究生和青年学者。
- 逐段移译，不压缩、不删段；公式以 arXiv LaTeX 源逐式照录，编号保留；图件用源文件重插图。
- 术语：先冻结 `工程文件/work/glossary.tsv` 再开译；**正文 wall crossing 按全库与 GMN 总表作「穿墙」**；题名沿用队列登记「墙穿越」，先例同 SY02-216，导读说明。首次出现给「中文（English）」，此后统一。
- 术语依据优先级：`01_corpus_zh/数语规范/TERMS.tsv`（冻结/候选） > `10_gmn_series/术语/glossary_master.tsv` > 本库近期同主题工程（SY02-214/215/216、SY03-24/25 等）> 中文社区通行译名（须写依据）；不决者保留英文并登入 04 资料卡。
- Lead 初裁（2026-12-16，终裁以 `work/术语冻结.md` 为准）：正文 wall crossing=穿墙；A∞-范畴/A∞-代数（TERMS T0022/T0019 frozen，带连字符）；thimble 保留英文、首现 thimble（顶针）；fan 保留英文；wall of marginal stability=边缘稳定墙；cone=Cone 冻结为「映射锥（Cone）」。
- 译注：用 `\zhnote{... [来源：…]}`，每条必带来源/依据；A=原始文献/作者自证，B=权威综述/教材/nLab，I=译者推断。
- 原文疑似笔误：照录并在译注/疑点清单标注，不擅改；不得编造文献或页码。

## 三、工程结构与门槛

```
工程文件/work/
  通读笔记.md / 疑点清单.tsv / glossary.tsv / definitions.tsv
  chunks.json / contracts/chNN.md / handoff/chNN.md
  pages/ fulltext.txt 底本.pdf arxiv_src/（L4，不入仓）
源码/
  main.tex  refs.tex  front/导读.tex  chunks/chNN.tex  figures/
成品/SY02-219_Landau-Ginzburg模型中的范畴墙穿越.pdf
资料卡/00-速览.md 01-概念.tsv 02-命题.tsv 03-条款索引.md 04-术语文献勘误.md
```

- 标准：`04_playbook/00_学术翻译总纲.md`、`01_数学文献翻译纪律.md`、`06_流程提效_v1.md`、`23_资料卡制作规范_v1.md`、`48_流水线三段式_施工装配验收_v1.md`、`51_思考强度与子代理分工_v1.md`；样板工程 `08_source_code/SY02-216_来自Dirac零模的墙穿越/`。
- G0 门槛：`translate_kit.py gate` 通过（通读笔记 ≥300 字且四节齐、疑点未解=0 且含归因/下一步、glossary、definitions ≥5 条且来源列、每块契约 `状态: 已审`、通读笔记 mtime 早于 chunks/*.tex）。
- G3：`cd 源码 && xelatex main.tex` 三遍，0 error / 0 Overfull / 0 Underfull / 0 Missing character。
- G4：`translate_kit.py check` 0 问题；`check_delivery.py` 通过。
- 资料卡五件套必须按 23 规范，带原文页码，能支撑抽查。

## 四、团队与思考强度（Lead 派活）

| 角色 | 智能体 | 思考强度 | 职责 |
|---|---|---|---|
| 架构/通读 | sy0219-arch | max | 全文通读、结构图、chunks.json、glossary/definitions/疑点/契约草案、主 tex 骨架与宏策略 |
| 术语审校 | sy0219-terms | high | 独立对照 TERMS.tsv/GMN 总表/近期工程，复核术语与中文社区对齐；给出裁定建议 |
| 译手 1 | sy0219-tr1 | high | §1–§2（易/中） |
| 译手 2 | sy0219-tr2 | max | §3–§4（范畴化核心，难） |
| 译手 3 | sy0219-tr3 | max | §5–§6（核心定理与同伦等价，最难） |
| 译手 4 | sy0219-tr4 | high | §7–§8（Maslov 次数与三个例子，中难） |
| 译手 5 | sy0219-tr5 | high | §9、附录 A/B/C；refs 可配 low |
| 资料卡 | sy0219-card | max | 五件套 |
| 验收复核 | sy0219-qa | max | 对抗性复核：公式/编号/引文/术语/页码/编译；只报不改或按授权改 |

- 难易初判：难 = §3–§6、附录 B（A∞ 理论）、附录 A；中 = §7、§8、附录 C；易 = §1、§2、§9、参考文献。
- 子代理红线：禁止任何 git 操作；不写 `RELEASE_REGISTER.csv`、`MANIFEST.json`、`.gitignore`、`_meta/`、`01_corpus_zh/`、site 等共享文件；只写自己任务书指定路径；不得修改冻结后的 glossary（发现缺项写进 `handoff`/报告，由 Lead 裁定）。
- 同一文件只许一个智能体写；译手只写自己的 `源码/chunks/chNN.tex` 与 `work/handoff/chNN.md`。

## 五、交付与验收（Lead 终审）

- Lead 终审签字，不外包验收；编号、页码、公式方向、术语 sweep 亲自抽查；成品牌面用 `latex_look` 目检。
- 最终更新：队列状态、`_meta/并行翻译批次_2026-12-16_Moore_SY02-219.md`、README、STATUS、投稿信息、RELEASE_REGISTER、.gitignore、成品入库、提交推送。

## 六、完稿对账（2026-12-17）

| 项 | 结果 |
|---|---|
| 成品 | `成品/SY02-219_Landau-Ginzburg模型中的范畴墙穿越.pdf`，**61 页**，2,019,440 字节，sha256 前 16 位 `012101e5ec7bfd11` |
| 底本 → 成品 | 80 页 → 61 页；正文 17,956 汉字（14 块，不含题名/摘要/导读/文献） |
| 公式 | (1)–(424) 共 424 个编号公式，逐式照源；337 个 `\bea…\eea` 显示体全部保留 |
| 结构 | 9 节 + 致谢 + 附录 A/B/C；19 个 subsection、2 个 subsubsection；13 个无编号定理类环境；24 条作者脚注；36 条 `\zhnote`；40 条参考文献、18 图 |
| 术语/定义/疑点 | glossary 238 条、definitions 36 条、疑点 31 条（22 已解/9 已登记，未解 0）；Lead 终裁见 `work/术语冻结.md` |
| 门禁 | xelatex 三遍 **0 error / 0 Overfull / 0 Underfull / 0 Missing character**（仅 FandolSong sc 字体形状警告）；`translate_kit gate`、`contract --check`、`check`、`check_delivery` 全通过；独立复核 `work/qa_report.md` 无阻塞（TOC 之外的重要/次要项已处置） |
| 变更 | 原书目录含 §7.3.1/§7.3.2（用 `tocdepth=3` 显示，并把 `\paragraph` 从目录剔除）；图 17 宽度 1.1→1.0；ch05 的 p31 页锚前移；导读 L∞ 连字符/重复括注修正 |
| 资料卡 | `00-速览.md`、`01-概念.tsv`（54 条）、`02-命题.tsv`（34 条）、`03-条款索引.md`（424 式/18 图/24 脚注/36 译注）、`04-术语文献勘误.md`；`work/card_report.md`、`work/card_page_map.tsv` |
| 独立复核 | `work/qa_report.md` + `work/qa_check.tsv`：424 式全量数学串一致、18 图、40 文献、引用闭合；无阻塞 |
| 遗留 | 仅原文本身疑误（照录加注，见 04 卡与疑点清单）；无待办 |
