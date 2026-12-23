# SY22-10 Lead 终验与处置记录

> 2026-12-23 夜班（Asia/Shanghai）。工程：SY22-10《五维超对称场论、非平凡不动点与弦动力学》，P2022-1066，arXiv:hep-th/9608111v2，13 页。本文件为 Lead 对 S1–S4、独立审校意见、记录修订、入库与双推的最终留痕；最终事实以本文件末尾「终验回填」、施工表与 `work/check_report.md` 为准。

## 一、S1–S4 总状态

- **开工**：2026-12-23 20:00 读取唯一任务书；`git rev-parse` 确认仓库根 `D:/数译发布/gitee_shuyi`、branch master；共享脏树只记录；现场读施工表 115 行：9 已完成、0 进行中、106 待译（6119 页），最早待译 SY22-10；无待补推条目。20:00 将本行置进行中、开始时间 2026-12-23 20:00、备注 `S1 开工`。
- **S1**：克隆底本+L4 隔离；下载 hep-th/9608111 e-print（gzip 单 tex）；完整通读；`tools_split.py` harvmac 规范化（数学零改动）；写通读笔记、glossary 138 条、definitions 17 条、疑点 16 条、9 张契约；gate 通过；以 high 派 tr-ch01–tr-ch09 并行译；Lead 逐块审读、补 2 条蓝注（y14 ch05、y11 ch09）；装配、三遍 xelatex、目检。
- **S2**：`tools_checkchunks.py` 9/9 PASS（汉字 5944、译注 2、失败 0）；`tools_matheq.py` 9/9 PASS（行间 19、行内 303、失败 0）；`translate_kit gate/contract --check/check` 通过；`check_delivery` [ok]；独立只读 review10 最终严重 0、一般 0、可选 5、可签收。
- **S3**：资料卡五件套（00 速览、01 概念 36、02 命题 26、03 条款索引、04 术语文献勘误）+ 自绘论证地图 24 节点/33 边（实线 31、虚线 2）+ TikZ 结构图 PDF 1 页/PNG 1886×1042；Lead 逐项核页/核数/核图；记录页码问题按 review10 修正并复核销项。
- **S4**：`RELEASE_REGISTER.csv` 本行、`03_translations_meta/SY22-10/投稿信息.md`、根 `.gitignore` 本工程成品例外、MANIFEST/`_build_summary.json`（首提交后重建）、显式 SSH fetch/merge/push atomgit main 与 origin master、ls-remote 核对；施工表最终置已完成并回填实测备注。

## 二、最终成品与实测（终验基线）

- `成品/SY22-10_五维超对称场论非平凡不动点与弦动力学.pdf`：**8 页、330,657 字节**，SHA-256 `8bf08d2684a25585bc6bd44c8a03ca60f038722e1dd3c6456417833b3cbbe44c`；`源码/main.pdf` 同哈希。首版 331,030 字节 `72aec493…` 为旧工作版（见 `work/check_report.md` §3），不再作为交付基线。
- xelatex 三遍 exit0：`passes_ok=3 errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0`；唯一警告 `Package amsmath Warning: Foreign command \over;`（底本旧式写法照源，非阻断）。
- `tools_checkchunks.py -v`：PASS 9/9；汉字 **5944**、译注 **2**、失败 0。`tools_matheq.py -v`：PASS 9/9；行间公式体 **19**、行内数学 **303**、失败 0。
- `translate_kit check`：9 chunks，14,017 字符；环境数原文0/译0；译注密度0.3条/千字（正常）；路线注0缺页码0；译注2缺来源0；术语表条目139（含表头）未出现9（字面变体提示）；全部通过。`gate` ✓；`contract --check` 9/9 ✓；`tools/check_delivery.py` `[ok] 交付完整`。
- 成品页目检：p1 首页题名/英文原题/作者单位/邮箱/关键词/摘要；p2 式 (2.1)–(2.6)+黑注1；p3 式 (3.1)–(3.5)（cases「当 U(1)」「当 SU(2)」）；p4 小节+式 (3.6)–(3.8)+黑注2；p5 式 (4.1)–(4.4)+蓝注3；p6 式 (4.5)+§5 起；p7 §5 余+蓝注4+致谢+文献[1]–[8]；p8 文献[9]–[20]（末页留白正常）。无重叠/裁切/出界/缺字。`main.aux` 19 个 `\newlabel` 式号/成品页与底本编号行同号（见 `work/check_report.md` §2、`资料卡/03-条款索引.md` §二）。
- 资料卡：概念 **36**；命题 **26** P01–P26；论证地图 **24 节点 N01–N24 / 33 边 E01–E33**（实线 31、虚线 E24/E25）；结构图 PDF 124,365 字节 SHA-256 `94e0ebae102d7b1a28ca44960a3f8d08e783fa1a5ae8506c2742711b41895b94`、PNG 299,313 字节 1886×1042 SHA-256 `3eec8635cfb6186b88f62df5687447b0b59c7187ca50b03de1145a75160d6244`；Lead 目检图：节点全在画布、无重叠/出框，图例清楚；s3-map 报告 xelatex 两遍 exit0、mutool exit0，仅 FandolHei 提示。
- 计数：术语 138 条数据（6 列）；定义 17 条 d01–d17（5 列）；疑点 16 条 y01–y16（12 列；已解 14、存档 2 y08 y10、未解 0）；契约 9 张已审；handoff 9；reports 9；`\cite` 36 次/54 键次/20 不同键；`\eqref` 12；文献 20；脚注自动号 1–4（黑1–2原文、蓝3–4译注）。

## 三、显示层/Lead 终校改动（不改数学）

1. 主前导区加 `\usepackage{newunicodechar}` 与 `\newunicodechar{′}{\ensuremath{\prime}}`（仅 U+2032 字形映射；首版 7 个 Missing character 清零；不改 math 源/字符）。
2. ch03 式 (3.1) 两行 cases：`for ~ $U(1)$`／`for ~ $SU(2)$` → `\text{当 } U(1)`／`\text{当 } SU(2)`；同步 `tools_split.py` 正则使规范源一致；`tools_checkchunks` 屏蔽 `\text{}` 人话，数学多重集仍一致；与式 (4.2) 的「当」统一；重跑双门、重编、目检 p3。
3. ch09：译者/Lead 终校将原超长句按中文行文拆为四句（「在高于三维……尚不知道。然而……。这一紫外自由场论流向非平凡不动点。它的存在证明……由此也强化了……」），仅断句，语义未改；重跑双门、重编、目检 p7。
4. 以上 3 项后 hash 8bf08d26…；任何后续文档修订不改成品/译文（记录层），除 review10 复核确认外不再重编。

## 四、独立只读审校 review10 的结论与逐条处置

被审最终基线：8 页/330,657 字节/`8bf08d2684a25585bc6bd44c8a03ca60f038722e1dd3c6456417833b3cbbe44c`。报告 `独立审校_review10.md`（含末尾「Lead 销项复核」）。

- **初判**：严重 0、一般 1（R10-01，仅记录页码/契约笔误，不涉成品）、可选 5（R10-02–06）。
- **R10-01（已销项）**：Lead 按 `work/pages/pNNN.txt` 实际词位修正记录并复核：
  - `glossary.tsv`：modulus p8→p7；gauge superfield p7→p6；vector superfield 首见 p2→p3（另见 p6）；background field p7→p6；conserved p7→p6；one loop 首见 p4→p2（另见 p4–p5）；D4-brane p8→p9；heterotic string p7→p9；supergravity p4→p3；self dual radius p11→p10；short distance physics p7→p6；**续报 3 处**：enhanced symmetry p10→p8（另见 p10）、instanton charge §4 p11→p10、dimensionless p9→p8。
  - `definitions.tsv`：d08 来源改「§3 PDF p4–p5，式 (3.1)」；d14 改「§3 PDF p6–p7（脚注在 p6）」。
  - `疑点清单.tsv`：y08 位置「§3 PDF p6 脚注（印刷 p5）」、依据 p6；y15「§4 PDF p7」与依据 p7。
  - `STYLE_GUIDE.md`：§3 瞬子零模脚注 PDF p7→p6。
  - `contracts/ch03.md`：库仑分支 `R^+/Z2` → `R/Z2=R+`。
  - 资料卡同步：`04` instanton charge §4→p10、gauge superfield→p6、y08→p6、y15→p7、heterotic→p9；`03` 脚注表 ch04 底本 PDF 页→p6；`01-概念.tsv` `$U(1)_I$ 对称性` 页 p6–p7、p9 → **p6–p8、p10**（pages 实见 p6,7,8,10）。
  - review10 在 20:19–20:20 只读复核所有修订、TSV 列数/行数与最终成品 hash 后确认：**R10-01 销项，无仍存项；严重 0、一般 0、可选 5 维持，可签收**。以上均记录层修订，未动译文/公式/PDF。
- **可选建议处置（均不阻断；保留已签收成品，以下为 Lead 判断留痕）**：
  - **R10-02（旋量主语）** ch04 脚注 2 现译「费米子零模经量子化后成为 $Spin(2N_f)$ 的旋量」；审校建议明确「是这些粒子/瞬子成为旋量」。Lead 认为原文 `makes them spinors` 的 `them` 指代在底本省略；现译主语偏向零模，物理上不够明确（非严重/非漏译）。为保持与独立签收基线一致，**本版不改**，列为下一版优先润色项（可改「费米子零模的量子化使这些粒子成为 $Spin(2N_f)$ 的旋量」并重跑门/更新 hash）。
  - **R10-03（弦扇区指代）** ch05 现译「前者对应矢量多重态，后者对应超多重态」；审校建议显化为「探针—定向折叠间弦→矢量多重态；探针—D-膜间弦→超多重态」。Lead 认为上下文与括号可明，非误译；**本版不改**，留待下一版措辞润色。
  - **R10-04（gauging 用词）** ch04「规范化」为本库既有术语（SY22-09 glossary gauging=规范化）；审校提示可能被读作 normalization/gauge fixing。Lead 保留冻结用词；**本版不改**，04/本记录留歧义提示。
  - **R10-05（记号表述）** ch02「矢量 $A_5^i$ 的第五分量」照源表述；审校建议「规范场第五分量」；非错/不改公式；**保留**。
  - **R10-06（比较省略）** ch08「它们的 Higgs 分支相同」承源省略；审校建议显化「与相应 E_n 理论」；非误译；**保留**。
- **结论**：R10-01 销项后 **严重 0、一般 0、可选 5（不阻断），可签收**。本记录为准；可选建议不改变签名成品，只留痕。

## 五、记录层其它核对

- Lead 复核 `01-概念.tsv` 36 行/5 列、`02-命题.tsv` 26 行/5 列、`glossary` 138 行数据/6 列、`definitions` 17/5、`疑点` 16/12；无字段内换行/多余 TAB；命题 P01–P26 覆盖 19 式；每条页码对照 `work/pages/p001–p013.txt` 与 `main.aux`；错页记录已修正（见 §四）。
- `02-论证地图.md`（s3-map 起草，50,848 字节）：节点表 24 行、边表 33 行，起点/终点、节点直接父节点、页标（en dash/-- 归一）与 `结构图.tex` 逐项一致；虚线 E24、E25 为原文 expected/will argue 的预期步骤；N08 的 g=∞ 只是预告，不画成 N08→N17 推导边。Lead 目检 PNG 实图与 tex 一致（24 节点入框、33 边标签连续、E14/E18/E20 沿行间通道布线、图例完整）。
- `03-条款索引.md`：5 节、19 式表（底本 PDF 页/成品页/标签/chunk）、其他非编号条款、脚注 1–4（ch02 p2 黑1、ch04 p4 黑2、ch05 p5 蓝3、ch09 p7 蓝4）、文献 [1]–[20]（底本 p13→成品 p7–[1]–[8]/p8–[9]–[20]）、机械核对方法。`04`：30 条核心术语、y01–y16、仅 [18] 外核、局限。
- 外部核对：[18] arXiv:hep-th/9608047（Minahan & Nemeschansky，1996-08-08，Nucl. Phys. B482 (1996) 142–152）vs arXiv:hep-th/9808047（Jifeng Yang，1998）；只此一条外核，其余 19 条未逐条外核，照录底本。

## 六、仓级门（提交前实测/基线）

- `python tools/check_compliance.py` → 违规 **1 项**：`[R5] 08_source_code/SY02-145_D模在Bun_G上的紧生成（Drinfeld–Gaitsgory）：未在台账登记`（他人存量；本工程无违规；不改他人）。`--no-verify` 若仅此存量可如实记录后用于本工程提交，见终验。
- `python make_stats.py --check` → `[FAIL] README.md 的统计块与实测不一致，请跑 python make_stats.py --write`（既有漂移；未改全仓统计）。
- `git status --short` 开工 452 项脏；本工程路径此前未跟踪；只 add 明确自有路径。`03_translations_meta/SY22-10` 新建；`RELEASE_REGISTER.csv` 追加本行 1 行；根 `.gitignore` 追加 2 行。
- `build_manifest.py` 首提交前运行输出 `rev=HEAD files=35518 total=1162.9 MB`（未暂存本工程，属既有 HEAD 清单重建；最终在首提交后再重建，含本工程）。

## 七、终验回填

（首提交/双推/MANIFEST/施工表最终数值在本节文末回填；见下方实际结果。）

### 7.1 入库提交、合流、双推实测

- **首提交**：`88ced6321d2950cacd0986d78fab4fca3fe8a939`（`88ced6321`），message `SY22-10: 五维超对称场论非平凡不动点与弦动力学 全译与资料卡入库`，**72 files changed, 3247 insertions(+)**（仅本工程、`03_translations_meta/SY22-10/`、`RELEASE_REGISTER.csv` 本行、根 `.gitignore` 本工程例外；无 L4/无他人路径）。
- **提交钩子**：普通 `git commit` 退出1，pre-commit 合规钩子输出仅 `违规 1 项：[R5] 08_source_code/SY02-145_D模在Bun_G上的紧生成（Drinfeld–Gaitsgory）：未在台账登记`（他人存量；无本工程违规）。按任务书「全仓合规门若只被他人存量 R5 拦，记明后可 --no-verify 提交自己的路径」，以 `git commit --no-verify` 首提交成功 exit0；原文保存于 `work/tmp/git_commit_1.out`。
- **fetch**：显式 `GIT_SSH_COMMAND='ssh -i C:/Users/admin/.ssh/id_ed25519_shuyi -o IdentitiesOnly=yes'`；`git fetch atomgit main` exit0、`git fetch origin master` exit0；两远端当时 tip 均 `e8e6ec2dc073e2de4cc878403405c408b80763ab`（比本地基线 a9597d46e 多 2 个正式日志提交 `a53f5dec4`、`e8e6ec2dc`）。
- **主工作树合流被脏树挡住**：`git merge --no-edit atomgit/main` 退出2、`Merge with strategy ort failed.` / `Please commit your changes or stash them before you merge. Aborting`；被远端已改而本地又有他人未提交修改的文件（README.md、MANIFEST、_meta/stats、DATASHEET 等）。按任务书**未 stash/reset/checkout/覆盖别人**，保留本地首提交；输出见 `work/tmp/git_merge_atomgit_1.out`。
- **直接推送（未 force）**：`git push atomgit HEAD:main` exit1：`! [rejected] HEAD -> main (non-fast-forward)` / `error: failed to push some refs`；`git push origin HEAD:master` exit1：`! [rejected] HEAD -> master (non-fast-forward)`。原因是远端 tip e8e6ec2dc 不在本地首提交祖先链（远端领先 2 个提交）；**未使用 force、未改写历史**。原文存 `work/tmp/git_push_atomgit_1.out`、`git_push_origin_1.out`。
- **干净临时工作树合流（不触碰共享脏树）**：按任务书精神不清理/不覆盖他人，Lead 另建**独立 detached 临时 worktree**（`C:\Users\admin\Downloads\sy22-10_integrate`，起点 e8e6ec2dc，与共享工作树隔离）合入本地提交/回填提交；在该干净树里无冲突 `git merge --no-edit`，再以显式同一 SSH 钥匙 push `HEAD:main` 与 `HEAD:master`，最后 `git ls-remote` 核对。最终远端合流 commit、回填提交 hash、ls-remote 结果与清理状态见本节末尾「终验回填」与施工表备注；共享主工作树未被 stash/reset/checkout，也未改其 HEAD。

### 7.2 MANIFEST 与仓级门终验

- `build_manifest.py` 首提交后重建：`MANIFEST.json`/`_build_summary.json` 以 H1 `88ced6321` 树为准（含本工程全部 70 个已跟踪文件；回填提交只改记录文档/清单，不再重算 bin 清单，属仓规常规回填）。
- `tools/check_delivery.py <工程>`：`[ok] 交付完整`；最终 `translate_kit gate/contract --check/check` 全部 exit0（见 §二）。
- `tools/check_compliance.py`：全仓仅他人存量 R5（SY02-145），本工程无违规；`make_stats.py --check`：README 既有漂移（未重写全仓统计）；未替他人改、未清理共享树。上述为提交前/后最终实测，worker 临时树未触碰他人工作树。

### 7.3 终验回填（最终远端 hash 等）

（见施工表 2026-12-23 夜班最终备注；远端合流提交与双推 ls-remote 结果在完成推送后由 Lead 追加到本行。）
