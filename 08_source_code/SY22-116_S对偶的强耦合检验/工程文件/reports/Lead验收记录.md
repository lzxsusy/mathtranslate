# SY22-116 Lead 验收记录

日期：2026-12-26（Asia/Shanghai）。Lead = 主控/总验；未参与翻译的三组独立审校 A/B/C；六个 S3 起草员（concepts/props/map/index/errata/figure）。本文件记录 S1–S4 的实际动作与证据位置，不是把子代理自述当证据：所有硬门由 Lead 在本机重跑。

## 一、取题与开工（S1 前）

- 现场：`D:\数译发布\全景物理数学2022_参考文献\施工表.tsv` 116 数据行，开工前 12 已完成、0 进行中、104 待译；置 SY22-116 进行中后为 12 已完成、1 进行中、103 待译。按 12-25 主人加排指示与任务书顶部注，SY22-116 是优先篇；目录不存在、无别班在建。
- Lead 02:05 把 SY22-116 置「进行中」、开始时间、备注 S1 开工；备份 `施工表.bak_before_SY22-116_start_20261226_0210.tsv`（原表逐字节保留）。
- 建工程目录、复制 L4 PDF、e-print、渲染 100 页 PNG（150dpi）与页文本；写 `tools_split.py`、`tools_build_main.py`、`tools_finalize.py`、`tools_checkchunks.py`、`tools_matheq.py`。

## 二、规范化、通读、契约（G0）

- `tools_split.py` 只做显示/引用层等价转换；`work/normalized_full.tex` + `work/src_chunks/ch01–ch23_src.tex` + `源码/refs.tex`（62条）。原 `arxiv_src/Vafa-Witten_9408074.tex` 只读。重定义键按位置解析（switten→switten2 等；见疑点 y02/y03）。
- `通读笔记.md`、`glossary.tsv`（236条）、`definitions.tsv`（25条）、`疑点清单.tsv`（8条）、`chunks.json`（23块，src_lines 与 PDF 页域）；试编译英文全源两遍：0 errors，undefined 0，overfull 0，missing 0（`work/tmp/probe_en.log`）——仅为工具链自检。
- 23 张 `contracts/chNN.md` 已审；修正 translate_kit 所要求的字段（`状态: 已审`（末字段）、`审阅:` 签字、`本块断言清单`），`contract --check` **23/23**；`gate` 通过（通读早于落笔、未解0、术语定义齐）。

## 三、S1 翻译与 Lead 逐块复核

- 23 块按顺序派 `subagent`（high，deepseek-flash，deepseek-account；每次≤8并发；逐波 ch01–08→09–10→11–12→13→14→15→16→17→18→19→20→21→22→23）。每译手只许写：`源码/chunks/chNN.tex`、`work/handoff/chNN.md`、`work/reports/chNN.md`；只读规范源、契约、STYLE、glossary。全部交齐。
- 首轮整稿汇编后 xelatex 报 1 个未定义控制序列（`\eqref{plsk}\，` 等 3 处：把原稿 `\ ` 空格换成中文标点留了反斜杠）；Lead 全稿扫描并修正 `\`+全角标点 3 处。随后全稿 55 页、三遍 exit0：0 error/0 Overfull hbox/0 Underfull/0 Missing/0 undefined，但 1 个 Overfull vbox 0.81pt（p19）。Lead 在 ch09 开头加 `\enlargethispage{1pt}`（只调该页垂直余量），重编后 **全零**。`latex_look` 实际渲染 p19；`read_image` 目检若干成品页与结构图。
- Lead 逐块跑 `tools_checkchunks.py`、`tools_matheq.py` 均 PASS；抽读各块译文与原文核对（Lead 自己读源/译文）；并由独立审校 A/B/C 做三组全块语义对读（见下）。所有 translator handoff 只作线索，未当验收证据。
- 独立审校首轮：A（ch01–08）严重0/一般0/建议7；B（ch09–16）严重0/一般2（B-02 ch10 三处「局部算符」不合 glossary；B-05 ch11 漏译「我们可以消去大部分相位」）；C（ch17–23）严重0/一般4（C-01 ch17 五处「Euler 示性数」不合冻结「欧拉示性数」；C-02/03/04 ch23 三处多余空行把源同段拆成两段）。
- Lead 修订：B-02→「局部算子」3 处；B-05 在 dff 式后补「我们可以消去大部分相位。」；C-01→「欧拉示性数」7 处（含 ch04 同词2处）；C-02–04 删 ch23 多余空行（ch23 段 14/14）；采纳 B-03 的 ch09 两处整体→全局；C-05 ch20 两处真空简并度；低风险建议 A-01/A-02/A-04/A-05/A-06/A-07 等已改。审校 B、C 各自复测：B **严重0/一般0**、C **严重0/一般0**。C 复测另发现 R-01：Lead 替换「Euler 示性数→欧拉示性数」留下 7 处前导空格（ch17、ch04）；Lead 随即以正则删净，重编并重跑全部门禁（汉字变 38205）。C-06 等可选建议留痕不改。详见三份原报告及其中「复测」。
- 终验：`tools_checkchunks.py` 23/23 PASS（汉字 38205、译注0、失败0）；`tools_matheq.py` PASS（行间245、行内3011、失败0）；`translate_kit gate` 通过、`contract --check` 23/23、`check` 通过；`check_delivery` `[ok] 交付完整`；xelatex 三遍 `passes_ok=3 errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0`。最终成品 **55 页、809,400 B、SHA-256 d8ab7e339d7f77b4f11d8660fed00443c0ad67400c06c778ef58fa95c86da9b3**。

## 四、S3 资料卡 / 论证地图 / 结构图

- 事实基线 `work/S3_事实基线.md` 由 Lead 脚本按实际 aux/log/chunks 生成，定稿哈希 d8ab…；`work/check_report.md` 汇总。
- 六个起草员并行，Lead 逐件复核/回填最新哈希（中途两次重编 808968/2d8a→809398/e37a→809400/d8ab，S3 文档全改为最终 d8ab 及 809,400，旧哈希无残留）：
  - `01-概念.tsv` 44 条、`02-命题.tsv` 45 条 P01–P45（条数、5 列、页码 p1–p100 全部用 csv 复核，无空字段；无重复术语/连续编号）；
  - `02-论证地图.md` 33 节点 N01–N33/49 边 E01–E49，实39虚10（E03、E12、E13、E18、E25、E45–E49），Kahn 拓扑排序 33/33，根仅 N01，无重边/自环/有向环；每节点/边带底本页与式号；
  - `03-条款索引.md` 24 标题、207 式逐号+压缩表、40 脚注、62 文献记账；Lead 认可其 aux↔成品文本 207/207 互证与 24 标题核对；
  - `04-术语文献勘误.md` 45 条术语、33 条 E01–E33（含 s3-props 新发现、经 s3-errata 回核的 p63 s=-2 与 c=24s+w 张力 E33）；照源未改、未外部核文献；
  - `figs/结构图.tex/.pdf/.png`：33 节点/49 边逐一与地图相符（pair→Eid 49/49）、线型计数同地图；xelatex 两遍 exit0、log error/Missing/Overfull/Underfull/Warning 0；PDF 1 页 57.38×39.08 cm、PNG 4519×3078（200dpi，Microsoft YaHei）；Lead 读 PNG 目检：节点、色块、虚线、图例可辨，无节点重叠/箭线穿非端点节点框；布线交叉仍较多已写入 s3-figure 报告。图为二次文献示意，非底本原图。
- 资料卡报告 `reports/s3-*.md`、`s3-figure.md` 与 `资料卡/` 五件套+地图+图齐全；`check_delivery` 通过。

## 五、S4 登记、提交、推送

（在干净 worktree `D:\数译发布\wt_sy22116_final` 上基于 `atomgit/main`（fetch tip `48bcf29a4…`）执行；共享树他人未提交改动不动。补记实际结果于下：）
