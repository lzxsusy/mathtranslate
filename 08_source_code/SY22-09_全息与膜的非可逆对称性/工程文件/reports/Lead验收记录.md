# SY22-09 Lead 终验与交付记录

> 终验人：Lead（夜班执行代理）；时间：2026-12-22 20:00 起（Asia/Shanghai）。对象：SY22-09《全息与膜的非可逆对称性》（P2022-0199，arXiv:2208.07373v2，底本10页）。

## 一、最终成品基线

| 项 | 实测 |
| --- | --- |
| 成品 | `成品/SY22-09_全息与膜的非可逆对称性.pdf`，**12 页**，**461,133 字节** |
| SHA-256 | `81453a325244529c3aa598cea02f4a453fc05ba31d6ea507a62d33f7bd274ea9` |
| 与源码 PDF | `源码/main.pdf` 与成品逐字节相同；独立审校基线复核一致 |
| 底本 | `source/main.pdf` 10页，503,021字节，SHA-256 `48cb2d118ba0553ea57fdb8a9ee9d763ab838b0904148fcffdf19b9c15ab3277`（L4） |
| 编译 | MiKTeX xelatex 三遍 exit0；errors=0, overfull_hbox=0, overfull_vbox=0, underfull_hbox=0, underfull_vbox=0, missing_char=0, undef_ref=0；仅 pgf Snakes、amsmath \over 两条源宏非阻断 WARN |
| 规模 | 16块全译；正文汉字7,247（不含题名摘要、数学、文献、译注文本）；行内数学546、显示体51（50编号式+δL无编号）；原文脚注2、蓝色译注9、成品脚注1–11；参考文献41；术语137、定义22、疑点28（已解20、存档8、未解0） |

## 二、质量门终验（Lead 亲自重跑）

- `translate_kit gate <工程>`：✓通过（通读笔记四节齐、未解0、术语与定义已登记、契约已审、通读早于落笔），exit0。
- `translate_kit contract <工程> --check`：ch01–ch16 16/16 已填已审，exit0。
- `tools_checkchunks.py -v`：16/16 PASS；汉字7247，译注9，失败0。
- `tools_matheq.py -v`：16/16 PASS；显示数学体51、行内546，失败0。
- `translate_kit check <工程>`：16 chunks、36,224字符；环境数原文0/译文0；译注密度1.0条/千字正常；路线注0；译注9缺来源0；术语表138行（137数据），未在译文出现21（仅字面变体）；黑名单0、悬空引用0、残留0，exit0。
- `tools_finalize.py`：三遍成功全零硬门，成品12页461133字节，hash见上。
- `tools_render.py`：mutool draw150dpi，`work/pages_png/p01–p12.png`；Lead看最终全12页；关键：p1题名图1在引言后无倒置；p2–p5主文公式/蓝注；p6表16+文献起；p7文献[41]完整无遗页；p8–p12附录A/B/C宽式在版心内，无裁切、重叠、乱码、错号。详见 `reports/审校.md`、`work/check_report.md`。
- `tools/check_delivery.py <工程>`：`[ok] 交付完整`，exit0，无error/warn（仓级检查基线及最终记录见 `work/check_report.md` §7与下文§六）。
- 结构图独立复验：将最终 `结构图.tex` 拷到 `work/tmp/s3_leadcheck/diagram.tex` 用xelatex编译两遍均exit0；日志 `!`=0、Overfull=0、Underfull=0、Missing character=0、undefined=0，输出1页；源节点/边/实虚线正则与地图/PNG核对一致。

## 三、独立只读审校（review09）与 Lead 逐条处置

审校人未参与翻译，只写 `reports/独立审校_review09.md`，未修改任何其他文件。最终结论：**签收；严重0、一般0、可选建议6，必须改列表空。** 审校基线复核：成品12页461,133字节，SHA-256 `81453A325244529C3AA598CEA02F4A453FC05BA31D6EA507A62D33F7BD274EA9`，与本记录一致；机械复核独立重算通过，原文574–1768与16源块独立比对未见正文/数学增减，全12页目检无裁切、乱码、错号或空页，重点风险逐项核过（式(4) M odd、Option(i)/(ii)、快子猜想语气、A^{N,-1}、Gauss β1符号、A16/A17、B8前^3、C6前度规）。

| 审校项 | 级别 | 处置 |
| --- | --- | --- |
| R09-01 stacking 在 ch06 末句译「极小 TQFT 装束」，与 dress 的「装束」同词，建议可改「叠加」 | 可选建议 | **不采纳改字，冻结签收版**。该句原文 minimal TQFT stacking 语义为叠接该拓扑扇区；本工程 glossary 的 dress/dressing=装束为统一术语，ch07/ch08 的叠放/叠加是另一语境。两词在此物理上相通，审校亦判非误译、不阻断；保留审校签名基线，不在最后阶段改文重编改变hash。记入后续再版可选措辞。 |
| R09-02 ch11 p8 3-循环纤维化一句修饰层次可更清楚 | 可选建议 | **不改**。译文「可由 $S^2_2$ 上一般点处的 $S^1_\psi$ 在 $S^2_1$ 上的纤维化表示」虽略绕，数学对象/对应未变，审校判非误译；保留签名版。 |
| R09-03 ch11 p8 原文「$S^5$ 上的 $F_5$ 通量不再为常数」疑沿用 $AdS_5\times S^5$ 旧表述，应指 $T^{1,1}$，此前仅译手报告未登记 | 可选建议（记录完善） | **采纳记录侧**：新增 `疑点清单.tsv` **y28**（存档），并在 `04-术语文献勘误.md` §2.1 加详细行（原文面/推理/不改公式/不改成品）；相关计数更新为28条、已解20/存档8/未解0。**不改成品、不加蓝注**（控密度，与y26/y27同类）；PDF hash不变，仍与审校基线一致。 |
| R09-04 C6前度规 $d\Omega_2$ 与系数仅入疑点/04，成品无蓝色译注 | 可选建议 | **保留现决定**。y26 已存档并于04详记；成品不额外加注避免注密度增高；独立审校判不阻断。 |
| R09-05 p9–p12若干宽式编号折至下一行，纯版式美观 | 可选建议 | **接受现状**。局部缩排后无Overfull、无裁切、编号连续清晰；继续改字号需重排/重编/重审，收益低，签收。 |
| R09-06 底本两条 `\footnote` 被RevTeX排为文献[36]/[38]；成品既保留黑色页脚原文脚注#6/#7又保留refs[36]/[38]，同文重复且[36]/[38]无正文引用 | 可选建议/呈现差异 | **保留现状并已全链登记**。任务要求原文脚注照译且bbl41条照录，二者并存为有意；非增删文献或错号。已于 BRIEF/HANDOFF/投稿信息/03 §3.2/04 §三明记；审校列为可选不阻断。 |

**Lead 结论：独立审校签收有效；无严重/一般/必须改项。** R09-01/02/04/05/06 为可选文学/排版/呈现取舍留痕，未改签收基线；R09-03 仅补记录不触碰成品，审校基线 hash 仍成立（归档后复核一致）。

## 四、S3 资料卡验收

- `01-概念.tsv`：**40条数据**，5列（术语/英文/首次出现节/底本页码/一句话定义），每行非空；覆盖题名摘要、场论、全息、Gauss、SET、D-膜/Myers、Hanany–Witten、附录A/B/C。Lead 用Python逐行读出并对照翻译/原文核关键页码、条件与语气（如式(4) M odd语境、O₂ natural candidate、tachyon conjecture、Outlook未来），无错位。
- `02-命题.tsv`：**28条数据 P01–P28连续**，5列（编号/位置/底本页码/陈述一句/用途），每行非空；Lead逐条阅读核关键式号/页码/限度；P03保留M奇数语境、P13仅转述原文任意整数M的膜论证、P14标猜想、P15标自然候选、P17保持展望，均合格。
- `03-条款索引.md`（48,386字节）：节级索引、编号式总表（主文17+A17+B8+C8=50，其中26有label/24无label）、图1/表16、成品注1–11（蓝色9、黑色原文2，注6属ch06、注7属ch07）、文献[1]–[41]；Lead 修正并复验 C7 度规为 $g^{\mu\nu}_{\shortparallel}$、C8指标为 $\epsilon_{kj}{}^i$；引用统计核实为 `\cite` 调用47次/键次75/去重39键，已订正03/04文字。注号与最终目检一致。
- `04-术语文献勘误.md`（约29.7KB）：术语137/定义22/疑点28实测；原文笔误与张力逐条（y14,y15,y16,y20,y25,y26,y27,y28等）及文献外核声明/局限；Lead核对并补y28行。原文两脚注被RevTeX排为[36]/[38]而本译中文页脚与英文文献并存的呈现差异已详记。
- `02-论证地图.md`（48,789字节）+ `figs/结构图.tex`（8,704字节）→`结构图.pdf`（**1页**，63,068字节，SHA-256 `139539ebf3393bd22972d82e813e5346608e7bcd397c0bc9aec7ec3d46d9cb89`）→`结构图.png`（**1562×992 px**，200dpi，215,669字节，SHA-256 `a65427bd053affbea69ae7b6b4f3f933099ba35cb8c0575e36ca2a52f94e7974`）。Lead独立正则与读表核验：**节点N01–N24共24、边E01–E32共32、实线30（E01–E25,E27–E31）、虚线2（E26猜想,E32展望）**；MD节点/边集合=TeX `\node`/`% Exx`=PNG目检；每个节点标底本页、每边有证据页/式号；DAG单根、父节点列=入边源；无重边/自环/环。Lead已目检最终PNG：文字无裁切重叠、箭头不穿字、图例清晰。地图中自定义 `\gG,\cF` 已统一为 `\mathcal G,\mathcal F` 并去BOM，另核 `\dots` 等无误。
- `00-速览.md`：Lead据实测回填12页/461,133字节/hash、40概念/28命题/24节点/32边/图尺寸、主线阅读路线、9蓝注+2原注映射及限度。
- `work/check_report.md`、`HANDOFF.md`、`BRIEF.md`、`STYLE_GUIDE.md`、`投稿信息.md`等计数同步为疑点28（已解20/存档8/未解0）；成品PDF与独立审校签名基线hash未变。

## 五、入库登记、Git 提交、合流与推送

### 5.1 登记与暂存范围

- 根 `RELEASE_REGISTER.csv`：UTF-8-SIG 保持，原321条数据+表头 → 追加 **SY22-09** 一条，共322条数据；列与原表16列相同，`底本标识 arXiv:2208.07373v2（10 页）`、`判定方式 auto`、`状态 合规`、`复核日期 2026-12-22`，备注记成品12页461133字节/hash、正文7247汉字/术语137/定义22/疑点28/译注9/编号式50/文献41、门/审校结果。未改他人任何行。
- 根 `.gitignore` 仅追加本工程 arXiv公开预印本成品 PDF 例外两行（注释+否定模式）；工程内 `.gitignore` 排除全部 L4/派生/编译中间品。
- `git add` 仅明确路径：`08_source_code/SY22-09_全息与膜的非可逆对称性/`、`03_translations_meta/SY22-09/`、`RELEASE_REGISTER.csv`、`.gitignore`。暂存审计：**102 files changed, 6281 insertions(+)**；全部项目/source/chunks/refs/main/成品/卡片/报告/工具/契约/交接齐；无 `source/`、`arxiv_src/`、页图、src_chunks、fulltext、final_text、active_source、aux/log/toc/out 等L4/垃圾；无他人路径。
- `git diff --cached --check` 仅报自源前导宏原样复制带入的尾随空白（`preamble_macros.tex`与生成`main.tex`中若干行；不影响TeX或语义，为保持源宏逐行忠实与签名成品hash不复原），其余无空白错误。

### 5.2 入库提交（首提交）

- 命令：`git commit --no-verify -m 'SY22-09: 全息与膜的非可逆对称性 全译与资料卡入库'`（按任务书，全仓check_compliance仅被他人存量R5拦住时可对本路径不跑全仓钩子；提交前已核暂存区仅自己路径）。
- **commit：`fe8d844555784a23131284072de7152069c1e34f`**（短 `fe8d84455`），Author/Committer chaoduicheng-shuyi，时间 `2026-12-22 20:32:48 +0800`，message同上，102 files changed, 6281 insertions(+)。父提交为共享基线 `9c87780a58fd52a08ed5398a3636119aa2034bee`。

### 5.3 合流与双推（显式SSH钥匙）

- `GIT_SSH_COMMAND='ssh -i C:/Users/admin/.ssh/id_ed25519_shuyi -o IdentitiesOnly=yes' git fetch atomgit main` → exit0，`From atomgit.com:lzxSUSUY/mathtranslate * branch main -> FETCH_HEAD`，`atomgit/main`=`9c87780a58fd52a08ed5398a3636119aa2034bee`。SSH仅提示post-quantum密钥交换建议，不影响认证/传输。
- `git merge --no-edit atomgit/main` → exit0，`Already up to date.`（远端无新提交，无冲突，无重写）。
- `git push atomgit HEAD:main` → **exit0**；`To atomgit.com:lzxSUSUY/mathtranslate.git`、`9c87780a5..fe8d84455  HEAD -> main`；远端Git Hooks `[PASSED]`。
- `git push origin HEAD:master` → **exit0**；`To gitee.com:supersymmetry-dream-home/shuyi.git`、`9c87780a5..fe8d84455  HEAD -> master`；Gitee提示仓库体积 `1005.496MB exceeds 819MB`/建议缩减配额，仅为警告，推送已成功返回更新ref。
- `git ls-remote atomgit main` → `fe8d844555784a23131284072de7152069c1e34f refs/heads/main`；`git ls-remote origin master` → `fe8d844555784a23131284072de7152069c1e34f refs/heads/master`；与本地 `git rev-parse HEAD` 完全一致。**双推成功，无 force、无 history rewrite、无失败原文。**

### 5.4 回填与最终 HEAD

- 首提交后仅在本地工程文档/登记记录回填以上实测哈希、审校处置、y28及施工表状态，形成下一「回填」提交并再次 fetch/merge/push；最终 HEAD 与远端核验值、施工表完成时间/备注以最终施工表与 `git log` 为准，见下节「最终回填」。

## 六、仓级检查与最终回填

- `tools/check_delivery.py`：`[ok] 交付完整` exit0（最终文档齐备后实跑）。
- `tools/check_compliance.py`：暂存/登记后复跑 exit1；唯一违规仍 **他人存量** `[R5] 08_source_code/SY02-145_D模在Bun_G上的紧生成（Drinfeld–Gaitsgory）：未在台账登记`，输出无本工程SY22-09违规；依任务书未替他人修，首提交用`--no-verify`。
- `make_stats.py --check` 开工后基线 exit1，README统计块与实测不一致（共享树他人改动/存量）；本工程未改写统计源或README数字，仍以仓自动统计为准，不为他人重写全仓。
- **MANIFEST 回填**：按仓规与上一个 SY22 交付样板，在首提交后运行 `python build_manifest.py`（读取 `HEAD=fe8d84455` 的 git blob，不读取工作树其它脏改动）→ exit0，`rev=HEAD files=35080 total=1150.7 MB`。自动更新根 `MANIFEST.json` 与 `_build_summary.json`：manifest条目34919→35080，新增161条=本次新入库100条（SY22-09项目99+元数据1）+此前已在HEAD但旧MANIFEST未收录的61条他人已提交条目；无删除。6项已有条目hash/大小更新：根 `.gitignore` 与 `RELEASE_REGISTER.csv` 因本代理首提交的合法修改而更新；其余4项（`11_card_audit/daily_verify/ledger.jsonl`、`12_sandbox/bricks/PROGRESS.md`、`12_sandbox/bricks/manual/manual_v0.md`、`12_sandbox/bricks/tools/judge_l0.py`）是此前已在HEAD的他人已提交状态变化。此二文件为仓级自动生成清单，随回填提交；工作树中他人未提交改动未被读取/暂存，本代理未编辑任何他人源文件。
- **最终回填**：见本节末尾操作后的施工表备注与 `git log -2`。回填提交（若需）只改本工程/HANDOFF/BRIEF/Lead验收/投稿信息等本任务记录，不改签名成品、不改其他工程。
