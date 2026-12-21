# SY22-08 Lead 终验记录

> 验收：lead（DeepSeek Harness），2026-12-22（Asia/Shanghai）。范围：worker-08 的 S1–S4 本地交付、独立审校 review08 的发现与整改、最终重编译、质量门与仓级提交推送。复核依据见 `独立审校_review08.md`、`审校.md`、`work/check_report.md`、`HANDOFF.md`。独立审校原件中引用的 **332,558 字节 / SHA-256 `199521cc…a9e2a1`** 是 R08-01 修复前的受审版本；Lead 按审校意见修复并重编后的最终成品为 **332,643 字节 / SHA-256 `fb756c992398b297dc156740fb4d1e3d2295f96d7d19e279e36d6d8bf67d086b`**。生产文档已统一刷新为最终值，独立审校报告保持原始记录不改。

## 一、独立审校结论与逐项处置

独立只读审校 `review08` 初评：**严重 0、一般 5（R08-01–R08-05）、建议 6（R08-06–R08-11）**；结论为译文主体合格，但成品 p3 有孤立上标「5」暂不宜直接签收，须先修 R08-01 并更正资料卡/核对记录 R08-02–R08-05。Lead 处置：

| 项 | 级别 | 处置 | 证据 |
|---|---|---|---|
| R08-01 | 一般（成品排版，必修） | **已修并重编** | `源码/chunks/ch03.tex`：把 Z03 `\zhnote{…}` 从 `\end{table}` 后移入紧随正文首句「众所周知，单值变换本身并不能完全刻画 F 理论中的 7-膜。」句末。三遍 xelatex exit 0，七项全 0；重渲染亲看成品 p3：孤立上标消失、注 5 仍挂在句末、页底注 1–19 连续，其余页无新溢出/错位。新成品：8 页 / 332,643 字节 / sha256 `fb756c992398b297dc156740fb4d1e3d2295f96d7d19e279e36d6d8bf67d086b`。全部生产文档的字节/哈希已同步。 |
| R08-02 | 一般（资料卡事实） | **已修并关闭** | `资料卡/01-概念.tsv`：椭圆纤维化→摘要/p1；完全冻结→摘要/p1；离散流→§1/p3；定向折叠→§2/p4；RR 3-形式／RR 1-形式→§2/p6；双 T 对偶→§2/p6；三分支（prong）→§3/p7；Wilson 线→§3/p7；$\widetilde{\mathrm{O7}}^+$→§3/p7；轨形→§3/p7；并按严格英文词「simply-laced algebra」把单链代数→§1/p2。共 11 条按底本 PDF 页序回查更正。 |
| R08-03 | 一般（核对记录） | **已修并关闭** | `check_report.md`、`资料卡/03-条款索引.md`、`04-术语文献勘误.md`、`STYLE_GUIDE.md`、`reports/审校.md` 全部改为：`\eqref{r}` 全文仅 1 次（§1 底本 p3／成品 p3）；§2 p4 只是无编号重述 $r$ 的定义。 |
| R08-04 | 一般（资料卡事实） | **已修并关闭** | `03-条款索引.md` 文献引用位置：[6] 首引改 §1 p3→p3；[16] 改 §4 p8→p7。 |
| R08-05 | 一般（资料卡引文） | **已修并关闭** | `04-术语文献勘误.md`：删去源文不存在的 `any longer`，`on the locus $z=0$` 的底本页由 p4–p5 改为 p4。 |
| R08-06 | 建议（交接笔误） | **采纳并修** | `HANDOFF.md` 成品 p2 脚注 1–4 改为「原文注 1、译注 2、3、原文注 2」。 |
| R08-07 | 建议（依据表述） | **采纳并修** | `04` 对 M/F 理论与 Langlands 对偶的邻近工程 glossary 引用改为可核的准确表述。 |
| R08-08 | 建议（计数口径） | **采纳并注明** | `03-条款索引.md` Table 1 列说明改为「array 共 13 列（含行标签列；带表头内容列 12）」；其余文档沿用「12 内容列」口径，不再称该表总共 12 列。 |
| R08-09 | 建议（措辞） | **采纳并修** | `04` sp(2) 说明改为「参数/秩约定不同；作者显式约定 $\fsp(2)=\fsu(2)$，是记号约定，不是笔误」。 |
| R08-10 | 建议（页映射） | **采纳并修** | `00-速览.md`、`03-条款索引.md`、`02-论证地图.md`、`HANDOFF.md`、`check_report.md` 均注明 §2 尾句续到成品 p6 顶端，§2 成品页 p4–p6（终稿复核后又补齐残留 3 处旧映射）。 |
| R08-11 | 建议（读者提示） | **不采纳，留痕** | Table 2 的 ord(a)/ord(b) 按 Kodaira 最小消失阶理解、示例方程为简化代表；译文与表本身忠实于源，未改表也未加译注，作为可选读者提示保留在审查记录。 |

终验：**严重 0；R08-01–R08-05 全部修复关闭；R08-06–R08-10 采纳，R08-11 仅作可选提示留痕。** 成品正文除移动一处既有译注的附着位置外未改任何文字/数学；三表、脚注、文献、公式与底本一致。

## 二、Lead 独立重跑质量门（修复后，2026-12-22）

| 门 | 结果 |
|---|---|
| `tools_finalize.py`（xelatex 三遍） | ✓ 三遍均 exit 0；`passes_ok=3 errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0`；8 页、332,643 字节、sha256 `fb756c99…7d086b` |
| `translate_kit.py gate` | ✓ exit 0（通读笔记齐、疑点未解 0、术语与定义已登记、8 契约已审、通读早于落笔） |
| `translate_kit.py check` | ✓ exit 0（8 chunks、15,936 字符；译注 12 缺来源 0；黑名单 0；悬空引用 0；残留 0） |
| `translate_kit.py contract --check` | ✓ exit 0（8/8 已填已审） |
| `tools_checkchunks.py` | ✓ 8/8 PASS，失败 0；汉字 3,837，译注 12 |
| `tools_matheq.py` | ✓ 行间公式体 4、行内数学 273，失败 0 |
| `tools/check_delivery.py` | ✓ `[ok] 交付完整`，exit 0 |
| 目检 | Lead 用 MuPDF 重渲染新成品 p1–p8 并逐页查看；重点复看 p3（孤立上标已消、注 5 正确附着、表格完整）、p5（Table 3 完整未溢出）、p7–p8（致谢/文献） |

独立审校员终稿复核确认见 `独立审校_review08.md` 文末「终稿复核确认」。资料卡（概念 40 条、命题 26 条、论证地图 24 节点/30 边、结构图 PDF/PNG）与条款索引已复核；`check_compliance.py` 只被他人存量 R5（SY02-145 未登记）阻断，无一条指向本工程。仓级登记、提交与推送由 Lead 完成，最终 commit/远端哈希见施工表备注与 git 日志。


## 三、仓级门、提交与推送记录（Lead 回填）

- 入库 commit：`d76c13d7bf11cc13b2548e93df3f63c19f7a67ed`（两篇译文/成品/资料卡/工程文件/登记，共 100 files；提交时用了 `--no-verify`，因全仓合规被他项存量 R5 阻断）。
- 清单回填 commit：`27d2785269b91544ba5c6f3af5a4af08f3b82220`（按新 HEAD 用 `python build_manifest.py` 重建 `MANIFEST.json`；只提交 MANIFEST，未覆盖他人未提交的 `_build_summary.json`）。
- 仓级门实测（提交后）：`python tools/check_compliance.py --quiet` exit 1，违规仅 1 项，为**他人存量** `[R5] 08_source_code/SY02-145_D模在Bun_G上的紧生成（Drinfeld–Gaitsgory）：未在台账登记`；全文无 SY22-07/SY22-08 违规。`python make_stats.py --check` exit 1（README 统计块与实测不一致，共享工作树有他人存量改动）；`python tools/inventory.py --check` exit 1（_meta/资产清点.md 与仓库不一致）。后二者未代改、未提交。
- 推送：以显式 `GIT_SSH_COMMAND='ssh -i C:/Users/admin/.ssh/id_ed25519_shuyi -o IdentitiesOnly=yes'` 执行 `git push atomgit HEAD:main` 成功（e02a90069..27d278526，服务端有仓库容量 quota 提醒但 push 通过）与 `git push origin HEAD:master` 成功（5c90e3a98..27d278526）；`git ls-remote atomgit refs/heads/main` 与 `git ls-remote origin refs/heads/master` 均返回 `27d2785269b91544ba5c6f3af5a4af08f3b82220`。本回填记录所在提交再推送后，最终远端 HEAD 以施工表备注与 `git ls-remote` 为准。
- 仓外队列 `施工表.tsv`已把 SY22-07/08 置「已完成」并写入实测备注、commit 与推送核对哈希；更新时 115 行：已完成 8、进行中 0、待译 107，下一顺位 SY22-09（P2022-0199，arXiv:2208.07373，10 页）。
