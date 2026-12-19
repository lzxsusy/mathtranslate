# SY02-220 BRIEF — SQM 中的 't Hooft 缺陷与墙穿越（Brennan–Dey–Moore）

> 任务来源：`_meta/Moore文献翻译队列_2026-12.tsv` 第 08 项（2026-12-19 认领；此前定时任务自称改为 Moore，实际持久化仍是 Witten，本次修复）。
> Lead：本会话（主智能体）。分工原则：Lead 负责认领、取源、术语冻结、切块、主文件与装配验收；正文由子智能体按块翻译。

## 一、底本

| 项 | 内容 |
|---|---|
| 作者 | T. Daniel Brennan, Anindya Dey, Gregory W. Moore（Rutgers NHETC） |
| 标题 | *'t Hooft Defects and Wall Crossing in SQM* |
| 出处 | arXiv:1810.07191v1 [hep-th]，2018-10-16，104 页，JHEP 投稿格式 |
| 底本 | `工程文件/work/底本.pdf`（L4，不入仓） |
| 作者 LaTeX 源 | `工程文件/work/arxiv_src/WCinSQM_Submission.tex`（5636 行，367 KB）+ 6 个图 PDF；L4 不入仓 |
| 页文本 | `工程文件/work/pages/pNNN.txt`、`fulltext.txt`（translate_kit prep 生成，L4） |

## 二、目标与译法

- 读者：高能理论／数学物理研究生与研究者；保留源文公式、编号与图，逐段移译，不压缩、不删段。
- 原文用 jheppub 文档类（本机无该包）。主文件改为 ctex `article` + 原源文件的全部数学宏（只替换导言区的文档类/页面设置、去掉 jheppub 元数据命令），已用未译原文试编通过（108 页，0 error）。正文块直接沿用源文 LaTeX，可逐式保真。
- 术语：`工程文件/work/术语冻结.md`、`glossary.tsv`（48 条）为准。**正文 wall crossing=穿墙；题名沿用队列登记「墙穿越」**（与 SY02-216/219 一致）。localization 按 TERMS T1188/T1189 与 SY02-216 作「局部化」（不取旧 QFTG 的「定域化」）；'t Hooft、人名保留拉丁。
- 译注 `\zhnote{... [来源：…]}` 在 main 中定义为脚注；非必需，不编造出处。原疑笔误照录并记 `疑点清单.tsv`，不擅改。

## 三、工程结构

```
工程文件/work/  通读笔记.md 疑点清单.tsv glossary.tsv definitions.tsv 术语冻结.md
                chunks.json contracts/ excerpts/ handoff/ pages/ fulltext.txt 底本.pdf arxiv_src/（L4）
源码/           main.tex refs.tex front/{摘要,导读}.tex chunks/ch01–ch11.tex figures/（原件 PDF）
成品/           SY02-220_SQM中的tHooft缺陷与墙穿越.pdf
资料卡/         五件套
```

## 四、分工与进度

| 块 | 内容 | 源 tex 行 | 译手 |
|---|---|---|---|
| ch01 | §1 Introduction | 542–724 | tr220-ch01 |
| ch02 | §2 't Hooft Defects in 4D N=2 | 725–1172 | tr220-ch02 |
| ch03 | §3 局部化前半 | 1173–1626 | tr220-ch03 |
| ch04 | §3 局部化后半 | 1627–2202 | tr220-ch04 |
| ch05 | §4 前半 | 2203–2680 | tr220-ch05 |
| ch06 | §4 后半 + §5 + 致谢 | 2681–3170 | tr220-ch06 |
| ch07 | 附录 A 前半 | 3173–3664 | tr220-ch07 |
| ch08 | 附录 A 后半 | 3665–4055 | tr220-ch08 |
| ch09 | 附录 B 前半 | 4056–4484 | tr220-ch09 |
| ch10 | 附录 B 后半 + 附录 C | 4485–4780 | tr220-ch10 |
| ch11 | 附录 D + 附录 E | 4781–5024 | tr220-ch11 |

- 截至 2026-12-19 晚：8 名译手先并行（ch01–ch08），完成或释放槽位后启动 ch09–ch11。最终状态见 `STATUS.md`、`HANDOFF.md` 与 `work/handoff/`。


## 六、初稿对账（2026-12-19，仍进行中）

| 项 | 结果 |
|---|---|
| 全译 | 11/11 块；正文约 29,022 汉字（去注释 U+4E00–U+9FFF，含标题/脚注） |
| 成品初稿 | 99 页、974,574 字节、sha256 `acb17d947236bbdd492a613b1be72a411777df11c7acffc16c96da77731c1f70` |
| 编译 | xelatex 三遍 0 error / 0 Missing character / 0 undefined refs；残留 12 Overfull hbox + 1 Overfull vbox，待终校（未达 0-0-0 终稿门） |
| 公式保真 | 11 块自动对账一致（ch02 多一注释分段、ch04 修图宽新增排版参数）；QA 前八块 339 显示式+1572 行内式全量一致，人工未发现译文改错数学 |
| 独立 QA | 前八块 `work/qa/qa_report.md`：S1/S2（ch03 漏译）已修复并由 QA 复审关闭；G1–G4、A1–A2 已修；A3 非阻塞。末三块 `work/qa/qa_report_ch09_11.md` |
| 资料卡 | 五件套齐：40 概念、29 命题、条款索引覆盖正文+附录、04 含术语/文献抽核/原文疑点 E01–E21；check_delivery ✓ |
| 术语 | glossary 52 条、definitions 16 条；QA 后 sweep：Fermi 多重态、世界体、单链、超对称量子力学、留数规定 |
| 门禁 | gate ✓、contract --check ✓、check_delivery ✓；translate_kit check 1 条环境数启发式告警（非漏译） |
| 未做 | 排版终校清零、末三块 QA 收口、RELEASE_REGISTER 登记、stats/inventory、发布推送；队列保持进行中 |
