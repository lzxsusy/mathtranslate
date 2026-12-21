# SY22-08 交接（HANDOFF）

> 对象：SY22-08《M 理论与 F 理论中的冻结奇点》（Yuji Tachikawa，arXiv:1508.06679v2 [hep-th]，底本 9 页 → 成品 8 页）。
> 状态时间：2026-12-22 凌晨（Asia/Shanghai）。执行者：worker-08（SY22-08 主控，DeepSeek Harness agent）。Lead 负责独立审校、仓级登记与提交推送。
> 本文件所有数字均为 worker-08 交付时的实测值；Lead 已于 2026-12-22 按 review08 R08-01 修复后重编（成品字节/哈希刷新为 332,643 / `fb756c99…7d086b`），终验见文首回填与 `reports/Lead验收记录.md`。

## 一、最终状态

**S1 翻译、S2 校对、S3 资料卡/论证地图/结构图、S4 本地工程文件均完成。** S4 的仓级部分（施工表、RELEASE_REGISTER、根 .gitignore、MANIFEST、stats、inventory、git commit/push）按指示**未做**，由 Lead 负责。`tools/check_delivery.py <工程根>` 实测 `[ok] 交付完整`（exit 0，无 error；无 warning，详见 check_report §7）。`translate_kit gate`/`check`/`contract --check` 均 exit 0；`tools_checkchunks.py` 8/8 PASS、失败 0；`tools_matheq.py` 失败 0。xelatex 三遍 `errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0`。

## 二、实测数字（终稿）

| 项 | 实测 |
| --- | --- |
| 底本 | arXiv:1508.06679v2 [hep-th]，2017-04-21，PDF 9 页（PDF 页序 p1–p9；p1 无页码题名页，p2–p9 页脚 1–8）；`source/main.pdf` 125,512 字节 |
| 源 | `frozenpaper7.tex` 474 行、25,615 字节；`frozenpaper7.bbl` 16 条；`frozen-caslon.eps` 25,771 字节（装饰图不复制） |
| 成品 | `成品/SY22-08_M理论与F理论中的冻结奇点.pdf`，**8 页**，**332,643 字节**，SHA-256 `fb756c992398b297dc156740fb4d1e3d2295f96d7d19e279e36d6d8bf67d086b`（前 16 `fb756c992398b297`） |
| 分块 | **8 块** ch01–ch08（`chunks.json`；源行连续，参考文献由 `refs.tex` 负责） |
| 汉字 | **3,837**（ch01 176、ch02 167、ch03 847、ch04 902、ch05 57、ch06 446、ch07 719、ch08 523；只计 CJK，不含译注） |
| 译注 | **12** 条 `\zhnote`（Z01–Z12；11 条 `[依据]`、1 条 `[译者按]`；ch01 0、ch02 2、ch03 2、ch04 2、ch05 0、ch06 3、ch07 2、ch08 1） |
| 原文脚注 | **7** 条全部用 `\footnote` 照译；成品注号 1–19（原文脚注：1、4、6、7、10、15、16；译注：2、3、5、8、9、11、12、13、14、17、18、19） |
| 术语/定义/疑点 | glossary **71** 条数据（72 行含表头）；definitions **24** 条 d01–d24；疑点 **26** 条 y01–y26＝已解 23、存档 3（y07、y08、y10）、未解 **0** |
| 公式 | 编号 `equation` **1** 条 (1.1)（标签 `r`）；`tools_matheq.py` 行间公式体 **4** 条（1 equation + 3 `\[...\]`）、行内数学 **273** 条；0 失败 |
| 表/图 | 原文表 **3**（Table 1 12 列 2 数据行；Table 2 8 列 8 数据行；Table 3 11 列 11 数据行，含左右共 22 个 2×2 矩阵）；原文内容图 **0**；资料卡结构图 1 页 |
| 文献 | **16** 条 [1]–[16] 照 `frozenpaper7.bbl` 照录（全部被引；`\cite` 16 次调用、21 键）；成品 p7 [1]–[8]、p8 [9]–[16] |
| 资料卡 | `01-概念.tsv` **40** 条；`02-命题.tsv` **26** 条 P01–P26；`02-论证地图.md` **24 节点 N01–N24 / 30 边 E01–E30**（实线 26：E01–E21、E23、E25–E28；虚线 4：E22、E24、E29、E30）；`03-条款索引.md`；`04-术语文献勘误.md`；`00-速览.md` |
| 结构图 | `结构图.tex` 10,823 字节；`结构图.pdf` **1 页**、**91,506 字节**、sha256 `e08f45b605c449a2cf071451d4d628757381f6569b49f5f5449b4902b371c545`；`结构图.png` **7195×3129 px（200 dpi）**、**984,681 字节**、sha256 `898b361df46361c45d77038383a583ec725ad7d61668c69b983480474516cb6c`；xelatex 两遍 exit 0；日志 `!` 0、Overfull h/v 0、Underfull h/v 0、Missing character 0、undefined 0 |
| 审校 | 最终 **严重 0、一般 0（初稿 2 项已闭环）、建议 5（可选，不阻断）**；抽检底本 9 页＋成品 8 页；详见 `reports/审校.md` |
| 交付门 | `check_delivery.py` → `[ok] 交付完整`（exit 0） |

## 三、重建命令（PowerShell；在仓库根或任意目录）

```powershell
$env:PYTHONUTF8 = '1'
$py = 'C:\Users\admin\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
$repo = 'D:\数译发布\gitee_shuyi'
$proj = "$repo\08_source_code\SY22-08_M理论与F理论中的冻结奇点"
$env:PATH = 'C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64;' + $env:PATH

# 0) L4 切块（从 chunks.json + arxiv_src/frozenpaper7.tex → work/src_chunks；不入库）
& $py "$proj\工程文件\work\tools_split.py"

# 1) 参考文献照录、主文件拼装、三遍 xelatex、成品拷贝
& $py "$proj\工程文件\work\tools_make_refs.py"
& $py "$proj\工程文件\work\tools_build_main.py"
& $py "$proj\工程文件\work\tools_finalize.py"

# 2) 目检渲染（mutool draw 150 dpi → work/pages_png/p01–p08.png）
& $py "$proj\工程文件\work\tools_render.py"

# 3) 审计
& $py "$proj\工程文件\work\tools_checkchunks.py" -v
& $py "$proj\工程文件\work\tools_matheq.py" -v
& $py "$repo\04_playbook\tools\translate_kit.py" contract $proj --check
& $py "$repo\04_playbook\tools\translate_kit.py" gate $proj
& $py "$repo\04_playbook\tools\translate_kit.py" check $proj
& $py "$repo\tools\check_delivery.py" $proj

# 4) 结构图（在 资料卡\figs 下）
Set-Location "$proj\资料卡\figs"
xelatex -interaction=nonstopmode -halt-on-error 结构图.tex   # 两遍
mutool draw -q -r 200 -o 结构图.png 结构图.pdf
```

- 依赖：本机 DSH bundled Python（3.12，标准库；`tools_render.py` 用本机 `mutool`，无 PyMuPDF 也可）；MiKTeX xelatex（`C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64`）；`mutool`（WinGet Artifex，1.28.5）。`tools_render.py` 已优先 `mutool draw`（poppler 读 ctex/Fandol 中文成品缺 CMap，不可用于目检）。
- 说明：`tools_split.py` 生成 `work/src_chunks/`（L4），`tools_checkchunks.py`/`tools_matheq.py` 依赖它；`tools_checkchunks.py` 为工程自带、只读比对器，本工程**未修改**其比对逻辑。`工程文件/work/tmp/` 里的结构图放大 crop 为临时文件（gitignored），可删。

## 四、成品页／底本页映射（终稿；aux 页码已 +1 为 PDF 页序）

- 成品 p1：中文题名/报告号/作者单位/摘要/译者拟关键词/原题题注（底本 p1）。
- 成品 p2：§1 起、式 (1.1)、Table 1、标准奇点段、脚注 1–4（原文注 1、译注 2、3、原文注 2）；= 底本 p2 至 Table 2 前。
- 成品 p3：Table 2、$I_4^*$ 两实现、主目标与路线、脚注 5–8（含译注 5、8）；= 底本 p3（及底本 p2 末段的部分文本）。
- 成品 p4：§2 起、对易三元组/Langlands 对偶、$I_k^*$、shift-orientifold、$y^2=x^2+z^{2k}$ 小结，脚注 9–12；= 底本 p4–p5 顶。
- 成品 p5（及 p6 顶端）：Table 3 整表（页顶）、开角/外自同构/IV 检验、双 T 对偶，脚注 13–16；§2 末句续到成品 p6 顶端；= 底本 p5–p6。
- 成品 p6：§2 尾句之后为 §3 全节、§4 起（itemize 第一条），脚注 17、18；= 底本 p6–p7。
- 成品 p7：§4 余、致谢、参考文献 [1]–[8]，脚注 19；= 底本 p7–p8。
- 成品 p8：参考文献 [9]–[16]；= 底本 p9。
- `main.aux` 标签：`r`→(1.1) 印刷页 1（PDF p2）；`M`→Table 1 印刷页 1（PDF p2）；`F`→Table 2 印刷页 2（PDF p3）；`B`→Table 3 印刷页 4（PDF p5）；§1→印刷页 1（PDF p2）；§2→印刷页 3（PDF p4）；§3→印刷页 5（PDF p6）；§4→印刷页 5（PDF p6）。完整条款对照见 `资料卡/03-条款索引.md`。

## 五、已知偏差、原文照排与遗留

1. **页码口径**：底本 p1 无页码，PDF p2–p9 页脚印 1–8；全工程「底本页码」取 PDF 页序 p1–p9（Lead 已更正），「成品页」取成品 PDF 页序 p1–p8。不要与印刷页码混用。
2. **页数差**：底本 9 页 → 成品 8 页（A4 11pt 中文紧凑排版；非内容增删；题名页各占 1 页）。
3. **原文脚注显示号**：因插入 12 条译注，原文 7 条脚注在成品显示为 1、4、6、7、10、15、16；原文脚注 3/4 的调用在底本 p2，但成品因 Table 2 重排显示在 p3（显示 6/7）。均在 `03-条款索引.md` 4.1 对照；内容完整。原文脚注 2 成品注 4（p2）；脚注 5 成品注 10（p4）；脚注 6 成品注 15、脚注 7 成品注 16（p5）。
4. **Table 3 版式**：成品 p5 顶部整表，`\footnotesize`+`\tabcolsep=3pt`；11 行 11 列完整、150 dpi 可读、无溢出/重叠；不得删行删列或改矩阵。Table 1/2 为 `{\small \[...\]}`。表位置 `[tbp]`；曾因 `[p]` 漂到参考文献后，已修正（R08-01）。
5. **脚注位置调整（R08-02）**：Table 3 的 `*` 译注 Z08 附在紧随表 3 之后的 ch06 正文同页（成品 p5 底、成品注 13），不在浮动体内（浮动体内 `\footnote` 会丢注文）。
6. **参考文献**：`tools_make_refs.py` 从 bbl 照录 16 条；仅 `thebibliography` `{10}`→`{99}`、保留 `\begingroup\raggedright` 并加 `\small`（R08-01，修复 [16] 独占一页）；文献文字未改；[3] 是会议报告，[13] 题名嵌套引号；全部被引、未外核。
7. **原文记号/约定/写法（照源不改，存档 3 条）**：
   - y07：$\fsp(2)=\fsu(2)$ 作者约定；原文脚注 1 照译（成品注 1），Z01（注 2）说明读表；不改 $\fsp(2)$。
   - y08：O$^-$ 给正交、O$^+$ 给辛对称性（原文脚注 4 成品注 7），Z04（注 8）提示；不改名。
   - y10：$I_{2k}$ 奇点写作 $y^2=x^2+z^{2k}$（源行 271；不是通常 Weierstrass $x^3$ 形式），照源排印，Z06（成品注 11）提示；不改。
   - 其他：y11 源行 378 注释「typo pointed out by S. Cherkis.」→Z07（注 12）；y12 源行 423 被注释脚注不入正文；y13/y20 $\widetilde{\mathrm{O7}}^+$、stuck $\frac12$ D7→Z11（注 18）；y24 摘要「唯一完全冻结」vs §3「O7$^+$ 可带整数张 D7」不矛盾（作者结论，照原文）；y23 致谢 version 1 错误照译；y22 FROZEN eps 不复制。
8. **术语差异**：orientifold 本工程取「定向折叠（orientifold）」（任务允许；本库 SY03 等中文段落既有），与 `TERMS.tsv` T1403 candidate「定向轨形」不同，已在 `04-术语文献勘误.md` 登记；axiodilaton 工程拟「轴子-伸缩子（axiodilaton）」（dilaton=伸缩子 T0511；复合词本库无直接条）；monodromy 按语境「单值性／单值变换」。未改全局表。
9. **审校/遗留**：R08-01/R08-02 一般项已闭环；R08-03–R08-07 建议项为可选（未改）；原文约定/写法 3 条存档待作者勘误或外部考订；无未解翻译阻塞；参考文献未外核；未独立证明物理结论。
10. **未做（按指示，Lead 负责）**：git/commit/push；`施工表.tsv`、`RELEASE_REGISTER.csv`、根 `.gitignore`、`MANIFEST.json`、stats、inventory、仓级合规/独立审校/发布登记。本工程仅写了自己的工程根与 `03_translations_meta/SY22-08/投稿信息.md`。

## 六、分工

- **worker-08（本 agent，SY22-08 主控）**：通读、术语/定义/疑点冻结、8 块切分、8 张契约、全译 ch01–ch08、组稿 `main.tex`/`refs.tex`、三遍 xelatex、目检、修版、机器门、S2 自审报告、S3 资料卡 00–04 + 论证地图 + 结构图、S4 BRIEF/HANDOFF/STYLE_GUIDE/check_report/版权与署名/投稿信息、`check_delivery`。
- **Lead**：独立审校（仓级流程）、仓级登记（施工表/RELEASE_REGISTER/清单/统计）、git commit/push、最终发布与 site 条目；如发现译误，改 `源码/chunks`/`refs` 后按第三节命令重建并重跑全部门。

## 七、快速核对清单（Lead 验收用）

- [x] `通读笔记.md` 四节齐（主旨/论证/体裁/阅读顺序），mtime 早于最早 chunk（00:11 < 落笔）。
- [x] `glossary.tsv` 71 条数据、6 列；`definitions.tsv` 24 条、5 列；`疑点清单.tsv` 26 条、12 列含归因/下一步，状态仅已解/存档，未解 0。
- [x] `chunks.json` 8 块，源行 74–121、123–143、145–221、223–271、274–375、377–395、399–441、443–466（参考文献由 refs.tex）；`src_chunks/ch01–ch08_src.tex` 已切。
- [x] `contracts/ch01–ch08.md` 均含「本块断言清单」、状态: 已审、审阅签字；`contract --check` exit 0。
- [x] `源码/chunks/ch01–ch08.tex` 8 个；`源码/main.tex`、`源码/refs.tex`；无多余 `源码/figures`（空目录，无图）。
- [x] 成品 PDF 8 页 332,643 字节；`tools_render.py` 出 p01–p08；目检记录见 `reports/审校.md`。
- [x] `资料卡/00-速览.md`、`01-概念.tsv` 40、`02-命题.tsv` 26、`02-论证地图.md` 24/30、`03-条款索引.md`、`04-术语文献勘误.md`、`figs/结构图.{tex,pdf,png}`。
- [x] `版权与署名.md`、`投稿信息.md`、`check_report.md` 最终数字一致。
- [x] `check_delivery.py` exit 0 `[ok] 交付完整`。
- [ ] 仓级登记/独立审校/commit/push（Lead）。

## Lead 终验回填（2026-12-22）

S1–S4 已全部完成。独立审校 `review08` 初评严重 0、一般 5、建议 6；Lead 已修复 R08-01（将 Z03 `\zhnote` 移入紧随正文首句句末，重编三遍并目检 p3 孤立上标消失）及资料卡/核对记录 R08-02–R08-05，采纳 R08-06–R08-10；R08-11 作为可选读者提示留痕不改表。**最终成品（已重编）：8 页 / 332,643 字节 / SHA-256 `fb756c992398b297dc156740fb4d1e3d2295f96d7d19e279e36d6d8bf67d086b`**。独立审校原件所引 332,558 字节/`199521cc…a9e2a1` 为修复前受审版本，保留为历史记录；生产文档已刷新为最终值。Lead 独立重跑 gate/check/contract/checkDelivery/checkchunks/matheq 全通过，xelatex 三遍全 0；逐项处置见 `reports/Lead验收记录.md` 与 `reports/独立审校_review08.md`。仓级登记、commit 与推送由 Lead 完成，最终哈希见施工表备注与 git 日志。
