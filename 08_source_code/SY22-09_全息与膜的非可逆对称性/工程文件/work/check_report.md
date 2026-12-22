# SY22-09 质量门与实测记录

> 执行人：Lead（夜班）；环境：Windows，MiKTeX xelatex，DSH bundled Python（`C:\Users\admin\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe`）；`PYTHONUTF8=1`。时间 2026-12-22 20:00 起（Asia/Shanghai）。所有值为真实命令输出；最终产物快照 hash 见下。

## 0. 最终产物快照

- 成品：`成品/SY22-09_全息与膜的非可逆对称性.pdf`，**12 页**，**461,133 字节**，SHA-256 `81453a325244529c3aa598cea02f4a453fc05ba31d6ea507a62d33f7bd274ea9`。
- 构建脚本：`工程文件/work/tools_build_main.py` → `源码/main.tex`（18,544 字符），`tools_finalize.py` 三遍 xelatex 并拷成品；屏幕渲染 `tools_render.py`（mutool draw 150 dpi → `work/pages_png/p01–p12.png`）。
- 底本：`source/main.pdf` 10 页 503,021 字节 SHA-256 `48cb2d118ba0553ea57fdb8a9ee9d763ab838b0904148fcffdf19b9c15ab3277`；L4 不入库。arXiv e-print 实际下载 29,685 字节，解包 tex 1,785 行、bbl 475 行 41 条。

## 1. 开工/取题证据

- `git rev-parse --show-toplevel` = `D:/数译发布/gitee_shuyi`；`git worktree list` 识别主工作树 `9c87780a5 [master]` 及多项他人 worktree（均未触碰）；开工 `git status --short` **441** 项他人改动，记录未清理、不 stash/reset/checkout。
- `施工表.tsv`（UTF-8-SIG/TAB/CRLF，115 行 12 列）开工前实测：**已完成 8、进行中 0、待译 107**；待译页数 **6129**。与任务书 12-21 01:45 的旧基线不同；最新完工为 SY22-05/06/07/08，均已在备注记录双推。按工程号顺序首条待译为 **SY22-09 / P2022-0199 / arXiv:2208.07373 / Non-Invertible Symmetries from Holography and Branes / 10 页 / §9.1 / W1**。无备注「已完成但推送失败」的最近条目。
- 开工改表：备份 `施工表.tsv.bak_before_SY22-09_20261222_200019.tsv`；Python csv 写临时文件→校验→`os.replace`；该行 `状态=进行中`、`开始时间=2026-12-22 20:00`、`备注=S1 开工`；其余 114 行及列原样。
- 全程未改其他工程/kb/card_audit/global TERMS；未清理共享脏树。

## 2. 通读、术语、契约（G0）

- `python 04_playbook/tools/translate_kit.py gate <工程>` → `✓ 通过：通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔`（exit 0）。
- `translate_kit.py contract <工程> --check` → 16 块 `✓`，`全部契约已填已审`（exit 0）。
- `work/通读笔记.md` 四节齐（主旨/论证/体裁/阅读顺序 + 给译手提醒）；从头至尾读清理后有效源 985 非空行、原始提取全文、底本页面图 p6/p8/p9等；有效源覆盖检查发现并修复 ch07 漏行1039，ch01–16最终覆盖全部正文。
- `glossary.tsv` 138 行含表头 = **137 条数据**，六列；`definitions.tsv` 23 行含表头 = **22 条** d01–d22，五列，来源填充率100%；`疑点清单.tsv` 29 行含表头 = **28 条** y01–y28，十二列含归因/下一步；状态 Counter：`已解20、存档8`（y14,y15,y16,y20,y25,y26,y27,y28），**未解0**；无空字段。y28 为独立审校 R09-03 后补登记（原书 S⁵ 通量表述疑点，仅记录，不改成品/不增译注，故成品 hash 与审校基线不变）。
- 16 名译手 tr-ch01–ch16 各写本块 chunk + `handoff/chNN.md` + `reports/chNN.md`（16/16存在）；Lead 逐块复核并写回9条译注。

## 3. 逐块保真门（S2 前置）

命令：`python 工程文件/work/tools_checkchunks.py -v`（对照清理规范源 `work/src_chunks/chNN_src.tex`；检查 label/ref/cite 多重集、行内数学、显示环境、section、zhnote 来源、半角标点、TODO、密度）：

```
PASS ch01  (915 汉字, 1 译注)      PASS ch09  (354 汉字, 1 译注)
PASS ch02  (397 汉字, 0 译注)      PASS ch10  (387 汉字, 0 译注)
PASS ch03  (347 汉字, 1 译注)      PASS ch11  (634 汉字, 1 译注)
PASS ch04  (478 汉字, 1 译注)      PASS ch12  (343 汉字, 0 译注)
PASS ch05  (372 汉字, 1 译注)      PASS ch13  (261 汉字, 0 译注)
PASS ch06  (402 汉字, 1 译注)      PASS ch14  (705 汉字, 1 译注)
PASS ch07  (436 汉字, 0 译注)      PASS ch15  (294 汉字, 1 译注)
PASS ch08  (321 汉字, 0 译注)      PASS ch16  (601 汉字, 0 译注)

合计：汉字 7247，译注 9，失败项 0
```

`tools_matheq.py -v`（独立二次抽取并按多重集比）：`PASS` 16/16；合计 **显示公式体 51 条、行内数学 546 条；失败 0**。显示51 = 50个编号式 + δL一条 `\nonumber` 无编号 align。行内546含原文脚注与正文所有 `$...$`（不计 zhnote 内解释性数学、caption作用域等按工具口径）。先前发现 ch11 多1个 `$T^{1,1}$` 已修复；ch07 D-Dbar 保持纯文本未新增数学。

## 4. 独立静态检查

`python 04_playbook/tools/translate_kit.py check <工程>`（exit 0）：

```
检查文件: 16 个 chunk，36,224 字符
环境数: 原文 0 个定理/定义类标记，译文 0 个
  [提示] 译注密度 1.0 条/千字（正常）
路线注: 0 条，缺页码 0 条
译注: 9 条，其中缺来源标记 0 条
术语表条目: 138，未在译文中出现的: 21
全部通过：黑名单 0、译注来源 0 缺失、引用闭合、无残留标记。
```

未出现21条为字面变体/长短语/作说明用的术语（如 WZ 作用量与 WZ 项、各类大小写/中文括注变体），非漏译；核心术语均在正文出现。译注9条全部有 `[依据：原书…]` 或 `[译者按…]`。

## 5. xelatex 三遍硬门与日志

`python 工程文件/work/tools_finalize.py`：

```
pass 1 exit 0
pass 2 exit 0
pass 3 exit 0
passes_ok=3 errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0
sha256_16: 81453a325244529c
sha256: 81453a325244529c3aa598cea02f4a453fc05ba31d6ea507a62d33f7bd274ea9
pdf: ...\成品\SY22-09_全息与膜的非可逆对称性.pdf
bytes: 461133
pages: 12
```

日志剩余 WARN 仅两条非阻断源宏警告：`Package pgf Warning: Snakes have been superseded by decorations`（源 TikZ 样式 `snakes` 仍工作）；`Package amsmath Warning: Foreign command \over`（源式(1) `{1 \over M}` 原样照排，不擅改数学）。hyperref 的3条标题数学警告已用 `\texorpdfstring` 消除。三遍均从首遍至末遍 exit0；最终 aux 交叉引用/文献全部解析（undef_ref=0，无 undefined citation）。

版式迭代均由 Lead 真实发现、修复并重编：初稿6处Overfull（δL 87.7182pt、momenta 4.71806pt、A9 8.98624pt、A10 11.98804pt、B1 16.98076pt、C7 44.91658pt）；逐处局部 `\scriptsize/\small/\footnotesize` 后最终 Overfull hbox=0且目检无裁切；改显示字号不动任何数学字符（复跑checkchunks/matheq仍0失败）。参考文献由 `\small` 改 `\footnotesize\linespread{0.98}` 后13页→12页，[41]完整落在p7，无孤立空页。

## 6. 页面目检与审校

- 原底本整页 PNG：`work/orig_pages/page01–page10.png`（mutool draw 150dpi；初用pypdf抽取内嵌图的 `orig_p*.png` 非整页，弃作目检证据）。原页图实看 p6（圆度规疑漏平方/附录A式）、p8（A16/A17系数与正文张力）、p9（$I_9^{D7}$ 末项幂次原文确为3）；其余原页依据清理源、提取文本与独立审校页图抽检。
- 成品最终渲染：`work/pages_png/p01–p12.png`（mutool draw150 dpi），Lead 看全12页关键版面；重点确认：p1题名在顶、图1在引言后无倒置；p2/3公式(1)–(9)与蓝注1–3；p4公式(10)–(12)及注4–6；p5式(13)–(15)、原文脚注7、猜想语气；p6膜表11列与注8、参考文献起；p7文献[5]–[41]满页不溢出；p8附录A起与注9；p9–p10附录宽式A1–A17均在版心内可读、注10/11正常；p11附录B (B1)–(B8)及注11（按最终页脚）；p12附录C全式完整。未发现最终版裁切、乱码、重叠、错列、错号。
- Lead 自审报告：`reports/审校.md`（严重0、一般0：L09-03–06版式问题均已关闭；7类原文笔误/张力照源记录）。
- **独立只读审校 review09**：报告 `reports/独立审校_review09.md`；未参与翻译，仅写报告，未改其他文件。基线与最终成品一致：**12页、461,133字节、SHA-256 `81453A325244529C3AA598CEA02F4A453FC05BA31D6EA507A62D33F7BD274EA9`**。审校独立重跑 checkchunks16/16、matheq 51+546失败0、gate/check/contract全过；独立核对 main.log硬门全零仅2源警告、原文574–1768与src_chunks仅差正文外`\appendix`、全12页PNG目检、41文献、50编号式、9蓝注+2原注连续。**结论：签收；严重0、一般0、可选建议6（R09-01–R09-06，均不阻断），必须改列表空。**
- Lead逐条处置（详见 `reports/Lead验收记录.md` §三）：R09-03采纳记录侧，新增疑点**y28**并在04补S^5通量疑点行（不改成品/不加蓝注）；R09-01/02/04/05/06为可选措辞/记录/排版/呈现取舍，保留独立审校签名基线，不改最终PDF，逐项留痕。R09-06两条原文`\footnote`在RevTeX原排为文献[36]/[38]、成品中文页脚注#6/#7与refs[36]/[38]并存的差异已在BRIEF/HANDOFF/03/04/投稿信息说明，属有意并存且审校判不阻断。**Lead终验：无严重/一般必须改项，独立审校签收有效，成品hash仍与审校基线一致。**

## 7. 交付/仓级检查（实测）

- `python tools/check_delivery.py 08_source_code/SY22-09_全息与膜的非可逆对称性`（全部文档/S3/元数据齐备后实跑）：`== 08_source_code\SY22-09_全息与膜的非可逆对称性`、`[ok] 交付完整`，exit 0；无 error/warn。
- `python tools/check_compliance.py`（开工后基线、暂存并登记后复跑）：均 exit1；唯一违规 **1** 项，系他人存量 `[R5] 08_source_code/SY02-145_D模在Bun_G上的紧生成（Drinfeld–Gaitsgory）：未在台账登记`；输出无本工程 SY22-09 违规。输出尾部另有大量既有 WARN（Release外链无直链等）。未替他人修、未清理他人；依任务书首提交用 `--no-verify` 并据实记录。
- `python make_stats.py --check`（开工后登记前基线）：exit1 `[FAIL] README.md 的统计块与实测不一致，请跑 python make_stats.py --write`；共享树有他人大量未提交改动/既有漂移，本次未改写全仓统计或 README 数字，也不把他人统计改动纳入提交。
- `python build_manifest.py`（首提交fe8d后的仓级清单回填，沿用上一SY22交付样板）：exit0，`rev=HEAD files=35080 total=1150.7 MB`；MANIFEST 34919→35080条（新增161=本次100+此前已在HEAD、旧清单未收录的他人已提交61），无删除；同次生成`_build_summary.json`。仅暂存这两个自动清单文件随回填提交，不改他人源文件；详见 `Lead验收记录.md` §六。
- **入库提交**：`fe8d844555784a23131284072de7152069c1e34f`（`fe8d84455`），102 files changed, 6281 insertions(+)，仅本工程+SY22-09元数据+根`.gitignore`例外+`RELEASE_REGISTER.csv`本行；提交信息 `SY22-09: 全息与膜的非可逆对称性 全译与资料卡入库`。
- **合流双推**：显式 `GIT_SSH_COMMAND='ssh -i C:/Users/admin/.ssh/id_ed25519_shuyi -o IdentitiesOnly=yes'`；`git fetch atomgit main` exit0（远端main `9c87780a5...`）；`git merge --no-edit atomgit/main` exit0 `Already up to date.`；`git push atomgit HEAD:main` exit0 `9c87780a5..fe8d84455 HEAD -> main`、远端Hooks `[PASSED]`；`git push origin HEAD:master` exit0 `9c87780a5..fe8d84455 HEAD -> master`；`git ls-remote` 两远端点名均为 `fe8d844555784a23131284072de7152069c1e34f`，与本地HEAD一致。Gitee仅提示仓库体积超过配额建议（1005.496MB exceeds819MB），推送已成功。无force/无重写。随后回填记录提交并将再次同步，最终HEAD见施工表/`Lead验收记录` §六。
- `translate_kit gate/check/contract`：均在最终编译版本复跑 exit0（见 §2–4）。

## 8. 其他留痕

- 最终 stage 仅本工程、`03_translations_meta/SY22-09/投稿信息.md`、`RELEASE_REGISTER.csv` 本行、根 `.gitignore` 本工程 PDF 例外与（如更新的）`MANIFEST.json`；详见 Lead验收记录与 `git diff --cached --stat` 归档摘要。
- 未外核参考文献41条；未独立证明物理结论；原文笔误/记号张力照源未改；已如实记述于 04 与 HANDOFF。
