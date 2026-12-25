# SY22-12 HANDOFF（定稿）

## 一、当前状态

**S1 翻译、S2 校对、S3 资料卡/论证地图/结构图、S4 登记/质量门/本地提交均完成；远端推送与回填实测见文末「S4 实测回填」。** 本篇《将 S-对偶约化为 T-对偶》（P2022-0705，arXiv:hep-th/9501022v2，底本14页）已完整交付；施工表本行状态、最终 commit、合流/双推哈希或失败原文见文末、`工程文件/reports/Lead验收记录.md`、`work/check_report.md` 与参考目录施工表。下一班从队列下一顺位（SY22-13）接续，不重做本篇。

## 二、最终实测资产

- 底本 `source/main.pdf`（L4）173,489 字节，SHA-256 `d5d89820c2e893ff7d2d9c6e891cd6d19d160bc2d2827718ca23226b94f50322`；e-print `arxiv_src/src.tar.gz` 13,076 字节，SHA-256 `c63aaf3e9185796ce3432c87830ffaffd55c44d2b2ff4d7a1255e4e63c3f4520`；原始 tex 919行/33,360字节。
- 成品 `成品/SY22-12_将S对偶约化为T对偶.pdf`：**9 页、369,662 字节、SHA-256 `14b422de7e9f706e2bca496c99dc8cb457e08bc1bdf9f53bfc31692b0c43e98e`**；`源码/main.pdf` 由 Lead 以该验证成品同步，同字节同哈希。xelatex三遍 exit0，`passes_ok=3 errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0`；唯一非阻断 `Package amsmath Warning: Foreign command \over;`。
- 源：`源码/main.tex`（`tools_build_main.py` 生成，article+ctex/Fandol 11pt A4单栏）、`frontmatter.tex`、`refs.tex`（14条英文照录按p14印刷序）、`chunks/ch01–ch13.tex`（13块全译）。
- 正文汉字 **4482**（逐块 608/337/186/651/313/305/182/304/602/250/275/278/191）；蓝 `\zhnote` **3**（ch03 y05→注3、ch04 y09→注4、ch06 y13→注8）；原脚注 **11** 条黑字照译（成品号1,2,5,6,7,9,10,11,12,13,14）；总注号1–14。36编号式：(1)–(30) 全局、(A.1)–(A.6) 附录；另有1个ch05原脚注5内无编号 `$$`；`tools_matheq` 行间体37、行内数学332、失败0。`\cite`21次/25键次/14键、`\eqref`26、`\emph`12。
- 术语表156数据行（6列无空格）；定义26条（5列）；疑点20条 y01–y20（12列；已解16、存档4 y07/y08/y12/y15、未解0）；契约13张已审；handoff/report各13份。
- S3：`资料卡/00-速览.md`、`01-概念.tsv`44行、`02-命题.tsv`34行 P01–P34、`02-论证地图.md`27节点 N01–N27/40边 E01–E40（实32虚8）、`03-条款索引.md`、`04-术语文献勘误.md`；`figs/结构图.tex`14,359字节 SHA-256 `697ce5efecf2e4d77a7cd74708bc16dd61d22194a67ece55366228d879341067` → `结构图.pdf` 1页147,149字节 SHA-256 `4c13ef79c37f6e2de83af630a6b954cff82c73dff8b172fc9fa400c9ad6dde77` → `结构图.png` 2170×1461px RGB 442,006字节 SHA-256 `67454b3731c4ab3abf8711170e9f6aba32c49d066a4b43ac0a6c3b76d24755db`（200dpi，mutool）。
- 文案：`03_translations_meta/SY22-12/投稿信息.md`、根 `RELEASE_REGISTER.csv` 本行、根 `.gitignore` 本工程成品例外、`MANIFEST.json`（以本次提交tree重建）。

## 三、重建/复验命令（工程根 = `D:\数译发布\gitee_shuyi\08_source_code\SY22-12_将S对偶约化为T对偶`；Python=`C:\Users\admin\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe`，UTF-8 env）

```powershell
& $py 工程文件\work\tools_checkchunks.py -v       # 13/13 PASS；汉字4482，蓝注3，失败0
& $py 工程文件\work\tools_matheq.py -v             # 13/13 PASS；行间37，行内332，失败0
& $py 工程文件\work\tools_build_main.py            # 从frontmatter/chunks/refs生成源码/main.tex
& $py 工程文件\work\tools_finalize.py              # 三遍xelatex、统计、拷成品（整分秒会改PDF时间戳哈希）
& $py 工程文件\work\tools_render.py                # mutool 150dpi → work/pages_png/p01–p09.png
& $py ..\..\..\04_playbook\tools\translate_kit.py gate  .    # G0：通读/疑点0/术语定义/契约/先后 mtime
& $py ..\..\..\04_playbook\tools\translate_kit.py check .    # 静态：黑名单/来源/引用/标点/残留，全部通过
& $py ..\..\..\04_playbook\tools\translate_kit.py contract . --check # 13/13已审
& $py ..\..\..\tools\check_delivery.py .           # [ok] 交付完整
```

注意：重跑 `latex_look`/xelatex/finalize 会改变 PDF 创建时间/哈希；已签收定稿是上列 SHA-256，除非必要不要重编。若重编，必须重跑机器门、目检并把新哈希回填 BRIEF/check_report/资料卡/登记。

## 四、独立审校与已知偏差/遗留

- 独立只读 review12：未参与翻译，只读；逐块13/13、目视原页p1–p14与成品p1–p9，核对36式、11原脚注+3蓝、14文献/引用号；机器复核与Lead一致。最终 **严重0、一般0、可选2，可签收**。原报告 `工程文件/reports/独立审校_review12.md`；Lead处置 `reports/审校.md`、`reports/Lead验收记录.md`。
- 可选 R12-01：ch06、ch09 两处原脚注码留在中文句号「。」之后，与体例「句末标点前」略不一致；无漏注/错号。Lead留痕不改。
- 可选 R12-02：ch09 致谢「GM 感谢 E. Verlinde 初期在这些问题上的部分合作」略拗口但语义正确。Lead留痕不改。
- 两项均不阻断，为保持已签收成品哈希未做纯风格重编；最终无严重/一般问题/未解阻塞。
- 原文：式(17) `\vec X_j` 疑似笔误（唯一疑似数学笔误），照源保留并蓝注；式(16)箭头不对称、式(4)plain Tr、式(29)(30)v,w混用存档；`\upsilon`保留；英文小疵自然译出未改数学。全文不是严格证明：式(9)红外共形作用量与p10强耦合点增强对称性是猜想/展望，地图以N07虚框、E07/E09/E15/E30–E34虚线和文字标明条件性。
- 未逐条外核14条文献外部元数据；未独立证明/重算原论文物理结论；L4 源/PDF/页图/清理源/探针在 `.gitignore`，不入库。
- 全仓共享脏树：只暂存本工程、SY22-12元数据、RELEASE_REGISTER本行、根.gitignore本工程例外与MANIFEST；他人未提交改动全保留。`check_compliance` 仅他人存量R5（SY02-145）等仓级/历史欠账，详见 check_report，不代改。

## 五、S4 实测回填（2026-12-25 夜班）

- **首提交 C1**：`1a8d5115735a2aa82375aca597a2c9c2cfa5a030`（短 `1a8d51157`），message `SY22-12: 将S对偶约化为T对偶 全译与资料卡入库`，**92 files changed, 4192 insertions(+), 16 deletions(-)**。仅本工程88件、`03_translations_meta/SY22-12/投稿信息.md`、`RELEASE_REGISTER.csv` 本行、根 `.gitignore` 本工程例外、`MANIFEST.json`；无他人路径、无 L4。普通 `git commit` 被 `.githooks/pre-commit` 拦，输出仅他人存量 `[R5] 08_source_code/SY02-145_D模在Bun_G上的紧生成（Drinfeld–Gaitsgory）：未在台账登记`；按任务书记录后 `git commit --no-verify` 成功（原文 `work/tmp/qa/git_commit_normal_1.txt`、`git_commit_1.txt`）。
- **显式 SSH fetch**：`GIT_SSH_COMMAND='ssh -i C:/Users/admin/.ssh/id_ed25519_shuyi -o IdentitiesOnly=yes'`；`git fetch atomgit main` exit0（tip `c4d40e02a4d10404a5c66297856c115841e37c37`），`git fetch origin master` exit0（tip `3b5c8055dc97554efc11302e19608bc78c407971`）。本地 C1 与 atomgit 分叉（HEAD 独有 C1+前2提交，atomgit 独有10提交）；origin 为 C1 祖先。
- **共享树合流失败（如实）**：`git merge --no-edit atomgit/main` exit2，原文 `error: Your local changes to the following files would be overwritten by merge: .gitignore README.md RELEASE_REGISTER.csv _build_summary.json ...` 及 `Please commit your changes or stash them before you merge. Aborting`；无 `MERGE_HEAD`，未 stash/reset/checkout/覆盖别人（原文 `git_merge_atomgit_shared.txt`）。
- **直接推送 C1（如实）**：`git push atomgit HEAD:main` exit1 `! [rejected] HEAD -> main (non-fast-forward)`；`git push origin HEAD:master` exit1 `remote: Repo size: 1025.438MB exceeds quota 1024MB / Push rejected for repository [size exceeds limit] / [remote rejected] HEAD -> master (pre-receive hook declined)`（原文 `git_push_atomgit_C1.txt`、`git_push_origin_C1.txt`）。
- **隔离合流**：Clean detached worktree `D:\数译发布\wt_sy2212_final` 起点 C1（不改共享脏树）。`git merge --no-edit atomgit/main` 自动合并主体，仅 `.gitignore`、`RELEASE_REGISTER.csv`、`MANIFEST.json` 冲突；前两者取远端并集＋本方 SY22-12 行／例外（保留 SY02-05/SY02-226 全部远端改动；登记328行含表头、16列、唯一），MANIFEST按合并后 index 重建。合并提交 **M1 `dfaa957947d9e275948690ddc021b997be8211cd`**（parents C1 `1a8d51157…` + atomgit `c4d40e02a…`）；`tools/check_manifest.py` on M1：`rev=HEAD listed=36200 mismatch=0 missing=0 unlisted=0 RESULT: OK`。记录 `git_merge_clean.txt`、`git_commit_merge_M1.txt`、`manifest_check_M1.txt`。
- **合流后推送实测**：`git push atomgit HEAD:main` **exit0**，`c4d40e02a..dfaa95794 HEAD -> main`（远端提示配额 839 MiB/1.0 GiB 将满、hooks PASSED）；`git push origin HEAD:master` **exit1**：`remote: Repo size: 1034.363MB, exceeds quota 1024MB / Push rejected for repository [size exceeds limit] / [remote rejected] HEAD -> master (pre-receive hook declined)`。**未 force、未改写历史、未 stash/reset 他人**（原文 `git_push_atomgit_M1.txt`、`git_push_origin_M1.txt`）。
- **回填提交 C2 `173973e5ba7e684c2bfbaf459a0eab25702799f7`**（`173973e5b`）：message `SY22-12: 回填终验、双推实测与 MANIFEST`，5 files changed, 119 insertions(+), 15 deletions(-)；按C2 index重建MANIFEST，`check_manifest` on C2：`rev=HEAD listed=36201 mismatch=0 missing=0 unlisted=0 RESULT OK`。`git push atomgit HEAD:main` exit0 `dfaa95794..173973e5b HEAD -> main`（hooks PASSED，配额840MiB/1.0GiB将满）；`git push origin HEAD:master` 重试exit1：`Repo size: 1034.383MB, exceeds quota 1024MB / Push rejected for repository [size exceeds limit] / [remote rejected] HEAD -> master (pre-receive hook declined)`。`git ls-remote` atomgit main=`173973e5ba7e684c2bfbaf459a0eab25702799f7`，origin master=`3b5c8055dc97554efc11302e19608bc78c407971`（原文 `tmp/qa/git_push_atomgit_C2.txt`、`git_push_origin_C2.txt`、`final_remote_*.txt`）。
- **记录校正 C3**：C2首次写入`Lead验收记录`时Lead误预填占位hash，未改写已推历史，另做仅文档校正的C3：只改`reports/Lead验收记录.md`为实际C2=`173973e5…799f7`、补记双推/ls-remote实测与本注，重编MANIFEST并再推atomgit；C3及最终HEAD hash、origin重试原文与最终`ls-remote`以`reports/Lead验收记录.md` §七–§八、`work/tmp/qa/final_remote_*.txt`、`git log -1`与施工表备注为准。**atomgit最终成功；origin被Gitee仓库配额拒绝，本地交付完成并如实记失败。译文/数学/版式/PDF/资料卡内容均未因C3改变。**
- **施工表终态**：已完成 **12**、进行中 **0**、待译 **103**；剩余待译页数 **6078**；下一班从最早待译 **SY22-13**（P2022-0700，arXiv:hep-th/9311132，17 页，§6.3）S1 开工（详见 Lead验收记录）。
- **仓级只读门**：`check_compliance` 仅他人存量 R5 SY02-145；`make_stats --check` README既有漂移；`inventory --check` 资产清点不一致；`stamp_copyright --check` 他人7 missing/2 stale；`check_numbers` 历史页24处。均他人/全仓存量，不代改；本工程 `check_delivery` `[ok] 交付完整`、`manifest check M1 OK`。
