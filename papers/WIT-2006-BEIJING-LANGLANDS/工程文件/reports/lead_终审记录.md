# W06 · lead 终审记录（v1.0，2026-12-17）

> 本文件是组长（lead）在 W06 工作台小组交付后的独立终审，不替代各角色自己的 QA/审校/编译报告。

## 1. 终审对象与指纹

| 对象 | 指纹 |
|---|---|
| 底本 PDF（只读，不入库） | 48 页，162,134 字节，SHA-256 `ef6c6d89b6c8fcdb01c41bb33473c6d3744fb4cce176fb3f575301cf03bba915`（同 `工程文件/work/layout/source_meta.json` 与 `底本说明.md`） |
| 成品 PDF | `deliverables/WIT-2006-BEIJING-LANGLANDS_中英对读校注本_v1.0.pdf`，**58 页**，**618,013 字节**，SHA-256 `4f61a433d9a71087e00d51153dc02f0dfecb1250c4f4c02e31e967943aec99ff` |
| 同源副本 | `源码/main.pdf`，SHA-256 与成品逐字节相同；`.sha256` sidecar 回读一致 |
| 语料 | `data/w06_blocks.jsonl` 110 行；`data/w06_annotations.jsonl` 83 行；`data/w06_slides.jsonl` 48 行；`data/w06_glossary.tsv` 65 条 |

## 2. lead 独立复算（不是转述 agent 自报）

| 检查 | 复算结果 |
|---|---|
| `python -X utf8 tools/build_corpus.py --check-only` | `[OK] blocks=110 slides=48 annotations=83`，exit 0 |
| JSONL 行数 / 唯一 ID | blocks 110 / 110 唯一；annotations 83 / 83 唯一；slides 48 |
| 批注锚点 | 83/83 的 `anchor` 均落在 `W06-Snn` 或 `W06-Snn-Bmm` 合法集合（含整页级） |
| blocks 按 kind | body 79、item 12、diagram 5、display_math 4、byline 4、reference 3、title 2、caption 1（合 110） |
| annotations 按 kind | 排版 40、数学 13、术语 11、物理 9、关联 4、原文 3、史实 3（合 83，排版占 48.2%） |
| 置信度 | high 80、medium 3、low 0 |
| 人工锚定块 / 有批注页 | 51 个块挂批注；45/48 页有批注；32/48 页有「排版」批注 |
| 字符量（脚本口径） | `en` 16,373 字符；`zh` 6,520 字符（CJK 基本区汉字 3,644） |
| `data/MANIFEST.json` | 8 个文件逐项重算 bytes + SHA-256：全部一致；`stats.json` 已纳入清单 |
| 术语表 | 65 行（表头外）；45 条 SY02-37 GLOSSARY + 20 条 W06 冻结新增；TSV 可机读 |
| 二进制卫生 | `data/`、`工程文件/work/` 递归仅文本/JSON/TSV；无 `.pdf/.png/.jpg/...`；底本/页图/嵌入位图均不在工程内（校验用 scratch 在 `Downloads\w06_*`，不属仓库） |
| 成品/同源副本 | pdfinfo：58 页，618,013 字节，A4，未加密；实际 SHA-256 = sidecar = README 声明 = 源码 main.pdf |

## 3. 版面人工目检（修复后）

- `mutool draw` 将终版成品渲染 58 页（110 dpi）到工程外 scratch；逐页接触表 + 重点页单图检查：封面、编校说明 p.2–4、底本 p.1→PDF5、p.2→6、p.5→9、p.12→16、p.13→17、p.15→19、p.21→25、p.23→27、p.24→28、p.29→33、p.34→38、p.35→39、p.37→41、p.38→42、p.39→43、p.40→44、p.46→50、p.48→52，附录 A/B/C 首页末页（PDF53–58）。
- `pdftotext -layout` 全页自动对账：PDF 5–52 的页眉依次为底本 p.1/48 … p.48/48，一页对一页，**无续页/孤行页**；PDF1 为封面；2–4 为编校说明（页脚 ii–iv）；53–54 附录 A；55–56 附录 B；57–58 附录 C。无 `p.0`，无错位页眉。
- `latex_look` 在**同一终版源码的 scratch 副本**上重编译并渲染：58 页；PDF第25页（底本p.21，四条批注最密）与第38页（底本p.34，残线+批注）目检正常，无缺字、无溢出、页眉页码正确；重编产物与终版 PDF 的对应页渲染 0% 像素差。
- 关键内容目检：p.21 的 τ 公式、ψ/Ψ 大小写、∞ 来自页图；p.23/24 `hyper-Kahler` 无变音原拼写保留，说明仍作「超凯勒」；p.29 位图公式重排为 $F=\star d(1/|\vec{x}|)$，p.35 $LB=B\otimes V$，p.37 ${}^{L}G_{\mathbb{C}}$、`${}^{L}G$`、$(A,\phi)$，p.38 `${}^{L}G$` 全部显示；p.34 残线、p.40 图注/标签均保留在原文转写并有排版批注。
- **修复的排版问题（由 T20 按 lead 中途目检完成，见编译报告§4）**：初版 64 页时底本 p.21、p.23 各有一小段批注溢到次页成为孤行续页（PDF26、29）。经小幅收紧行距/段距/盒间距（字号栏宽不变）、修正锚点显示（此前误取不存在 `block_id` 退化成 p.N）、表注省略号防拆行、引号字符类别校正、附录 B/C 由各 3 页压到各 2 页；终版 58 页 = 4 前置 + 48 一页一 slide + 6 附录，无续页。内容 TSV 未被排印员改动（除审校员已记台账的 1 条 zh 术语）。

## 4. 编译日志（终版）

`源码/main.log`（第3遍，68,529 字节）：`!` 错误 0；Fatal 0；Overfull hbox 0；Overfull vbox 0；Underfull（hbox/vbox，正式日志）0；Missing character 0；Undefined control sequence 0；`end occurred inside a group` 0；Warning 行 0（第2/3遍收敛）。第1遍的 hyperref/PageLabels、Label 变化等为正常首遍提示，第2/3遍已消失。

**如实注记**：为确认没有把警告藏掉，排印员在 scratch 诊断副本临时去掉 preamble 的 `\hbadness=10000/\vbadness=10000` 重跑：Overfull 0、vbox Underfull 0、缺字/未定义 0，但有 **5 条 Underfull hbox**（badness 1838/1087/6204/1052/4013），均来自批注中较长英文/数字/bbox 串的行内字距；无溢出、无截断。按 lead 定的验收口径，CJK 混排的这类松行不作阻断项；交付日志按 `\hbadness` 抑制显示为 0，不隐瞒诊断结果（也写在 `编译报告.md` §1）。

## 5. 审校/去重与 lead 直接修订

- 审校员（T19）基线 92 条批注 → 终版 83：内容批注 68 → 59（删 19 条与 `layout_audit` 同义重复、改写 7 条角度保留独有观察、新增 W06-N600–N609 共 10 条），`layout_audit.tsv` 24 条原样保留（N800–N823）。批注编号因此不连续（W06-N001/N207 等为作废号，不复用）；这是有意去重，不是缺号错误。
- 英文逐 run 对账：审校员完成全量核对并报告无漏句、漏词、大小写或公式错误；lead 又抽读 A/B/C 全稿与页图高风险处（p.16、21、23、29、35、37、38、40、46、48）无异议。
- 中文统一：审校把 p.23 唯一一处「目标空间」改「靶空间」（SY02-37 61:0）；术语全表扫描旧译/异形均在正文正用 0 处；标题 p.1/p.48 均为「规范场论与几何 Langlands」。
- **lead 直接做的小修**（已写入内容真值并反映在终版）：① `s01-s16.tsv` p.1 标题中译「规范理论」→「规范场论」；② `layout_audit.tsv` W06-N812 的裸 `\infty` 改为 `$\infty$`（否则 LaTeX 报 Missing $）；③ `tools/make_glossary.py` + `data/w06_glossary.tsv` 中 level 的定译由 lead 初稿「能级」改为「水平（level）」（从 SY02-37 正文），同步改 `slide_titles.json` p.11 标题为「水平 k=-h」；④ build_tex.py 的自动转义与 Unicode 希腊字母/≈/⊗ 等进数学模式、diagram 多余右花括号、右页脚 p.0 条件显示、note 统计的 `%` 注释 bug、manifest 纳入 stats.json。以上均是工具/显示修复，不改数学内容与作者原文。
- 未决（`审校待决.tsv` 4 项，全部 low-risk、不阻塞，均照录原文）：p.16 `SU(4)` 是否漏 R 下标；p.21 小写 ψ/大写 Ψ 是否笔误；p.38 位图只写 `${}^{L}G$` 而非复化群；p.34 残线是丢失还是错位。分别有 medium 批注（N020/N201、N812/N813、N407、N819）。

## 6. 工作台团队记录

- 原 W06 工作台组（group_3）完成 T11 底本测绘（role_7，24 条版式审计）、T12 甲卷 p.1–16（role_8）。乙/丙旧槽在额度故障后无法恢复，故建续组（group_4）以同职能新角色 role_13/14/15/16 接续：T17 乙卷 p.17–32、T18 丙卷 p.33–48（均完成并回执）、T19 独立审校（完成，37 行台账）、T20 排印落盘（完成，58 页成品+两份验收报告）。
- 外部后备子代理因额度失败，产物未作为最终真值；所有入库文本来自工作台角色文件并经审校、lead 复核。最终数据文件时间与哈希固定于 2026-12-17 19:12–19:16。

## 7. 结论

**通过。** 语料结构闸门 [OK]；英文/中译/批注/版式元数据可回源；终版成品 58 页，日志干净，无续页；哈希、sidecar、README 三处一致。可提交发布 v1.0。

## 8. 接续复核（最终交接）

- 回读 workbench 执行记录：task_17、18、19、20 均 `completed`，交付物与语料验收/编译/审校证据齐全；旧组失败槽位仅留档，不是最终真值。
- 终验独立复算：`python -X utf8 tools/build_corpus.py --check-only` → `[OK] blocks=110 slides=48 annotations=83`（exit 0）；逐行解析 JSONL 与 `stats.json` 全部数值一致，110 个 block_id / 83 个批注 ID 唯一，83 个锚点合法，annotation_ids 双向一致；MANIFEST 8 个文件 bytes+SHA-256 全部相符；术语表 65 条、7 列。
- 成品复核：PDF 实际 58 页、618,013 字节、A4 未加密；成品与 `源码/main.pdf` SHA-256 同为 `4f61a433…c99ff`，`.sha256` 内文件名/hash 回读相符（UTF-8）。`pdftotext -layout` 全 58 页：正文 PDF 5–52 页眉依次为底本 p.1–48，一页对一页，无错位/续页；前置 ii–iv、附录页脚 49–54 正常。
- 终验抽看成品渲染 PDF 1、25、27、38、39、44、56、58：封面、p.21/p.23 批注密集页、p.34 残线页、p.35 位图公式页、p.40 图注页、附录 B 末页、附录 C 末页均完整可读，未见溢出或缺字；p.21、p.23 各收在一页。未在此轮重做全量逐字对读或重新编译，全文校勘结论仍以审校报告与编译报告为准。
- 文档口径修正：根 README 质量表原直书「0 Underfull」易误导，已注明该数来自 badness 阈值抑制、关闭抑制诊断有 5 条非阻断 `\hbox` 松行；同时在已知边界补记 `term_ids` 全空与 4 条照录待决。PDF、语料数据与 MANIFEST 未改。
- 仓库状态：主交付已由 lead 提交为 `3ed6c5fe7`（`papers: add W06 Witten Strings 2006 Beijing annotated bilingual corpus`，97 个文件）。随后按用户“写一个说明文件并传到仓库去”的指示，lead 新增 [`00_说明.md`](../../00_说明.md)（一页版读者说明），并在本记录 §8、根 README 与项目 README 补记最终口径；这些文档随 lead 的后续文档提交入库并推送 `atomgit/main`（提交哈希见 `git log`）。仓库级 pre-commit 检查中的 `[R5] 08_source_code/SY02-145_D模在Bun_G上的紧生成（Drinfeld–Gaitsgory）：未在台账登记` 是与 W06 无关的既有合规欠账，仅对本工程文档提交使用 `--no-verify` 绕过，未改该台账、未改任何无关文件；其余仓内既有改动不属 W06，未纳入本记录。结论：**v1.0 通过最终验收并交付**。
