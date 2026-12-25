# SY22-12 Lead 验收记录（2026-12-25 夜班）

> 工程：SY22-12《将 S-对偶约化为 T-对偶》（P2022-0705，arXiv:hep-th/9501022v2，14 页，§6.3，W1）。本记录由 Lead 在完成 S1–S4 后填写；独立只读审校原件见 `独立审校_review12.md`，逐门原始输出见 `../work/check_report.md` 与 `../work/tmp/qa/`（L4/临时，不入库；关键原文摘录在 check_report/HANDOFF）。

## 一、接班与范围

- 2026-12-25 20:00（Asia/Shanghai）现场读施工表：115 数据行，**已完成11、进行中0、待译104（6092页）**；无「已完成但推送失败」备注；最早待译按工程号数值为 **SY22-12**（不是任务书旧基线 SY22-05）。施工表行改为「进行中／2026-12-25 20:00／S1 开工」，原表备份于参考目录。
- 只做这一篇；底本 `source/main.pdf` 14页（v2 1995-03-02）与 arXiv e-print `9501022.tex` 一致；不扩题、不碰别的工程、不清理共享脏树。

## 二、S1 与机器门（Lead 亲自实测）

| 检查 | 结果 |
| --- | --- |
| 规范化 | 13源块；36 eq；13 aligned、7 pmatrix、1 matrix；14 bibitems 按 p14印刷序；数学 token 不改；原源只读 |
| checkchunks | 13/13 PASS；汉字 **4482**；原黑脚注 11、蓝 zhnote 3；失败0 |
| matheq | 13/13 PASS；行间体 **37**（36编号＋1脚注显示式）、行内 **332**；失败0 |
| xelatex三遍 | 每遍 exit0；`passes_ok=3 errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0`；仅 `amsmath Foreign command \over` 非阻断 |
| 成品 | **9页、369,662字节、SHA-256 `14b422de7e9f706e2bca496c99dc8cb457e08bc1bdf9f53bfc31692b0c43e98e`**；`源码/main.pdf` 同哈希 |
| aux编号 | 36 `\newlabel`：tgt→(1)/p1、stu→(2)/p1、ii→(3)/p2、metlie→(4)/p2、llml→(5)/p2、flds→(6)/p2、vi→(7)/p3、metric→(8)/p3、xiii→(9)/p3、gts→(10)/p4、crooti→(11)/p4、dfcroot→(12)/p4、xxix→(13)/p4、xxixb→(14)/p4、xiv→(15)/p4、lieeuc→(16)/p4、cfti→(17)/p4、cftii→(18)/p5、dualgpii→(19)/p5、cftiii→(20)/p5、cftiiv→(21)/p5、compare→(22)/p5、xxiii→(23)/p5、qdfrm→(24)/p5、qdfrmi→(25)/p6、rotation→(26)/p6、estt→(27)/p6、mstt→(28)/p6、wndg→(29)/p6、wndgi→(30)/p6、genmet→(A.1)/p7、crtiii→(A.2)/p7、csas→(A.3)/p8、dulgpiii→(A.4)/p8、abgss→(A.5)/p8、finalstp→(A.6)/p8 |
| 交付/闸门 | `translate_kit contract --check` 13/13 exit0；`gate` exit0；`check` exit0（3译注缺来源0、黑名单0、引用闭合、无残留）；`tools/check_delivery.py` `[ok] 交付完整` |

- Lead 目视原 PDF p2–p4、p6–p9、p11–p13（公式/脚注密集页）及成品渲染 p01–p09；逐块全读中文与源对照。四轮文字性小修不改数学：ch02「似然论证」→「合理性论证」；ch03「延拓超对称」→「扩展超对称」（入 glossary）；ch03 蓝注从紧跟数学上标移到「如下」后冒号前；ch08 末句绕数消歧。试改 ch04 `$Z's$` token 被门禁拦后恢复。
- 自审记录 `reports/审校.md`；原页与页图 L4 未入库。

## 三、S2 独立只读审校与销项

- `review12` 未参与翻译，只读通读全部冻结件、13组源块/译稿，目视原页 orig_p1–p14 与成品 p1–p9，重跑 checkchunks/matheq/gate/check，核对 PDF 元数据/页数、公式顺序、脚注号、bibcite、21次 cite 的印制号；唯一写入自己报告 `reports/独立审校_review12.md`（最终 15,410 字节）。
- **结论：可签收；严重0、一般0、可选2。**
  - R12-01（可选）：ch06、ch09 两处原脚注码在中文句号后；与体例略异但不漏注、不错号。Lead 留痕不改，保持已签收候选。
  - R12-02（可选）：ch09 致谢句略拗口但正确；Lead 留痕不改，不为纯润色重编。
- 审校对象即定稿候选；签收后 Lead 未改任何译文/数学/版式，仅将验证成品同步回 `源码/main.pdf` 使哈希一致。最终无严重/一般/未解阻塞。

## 四、S3 Lead 逐项复核

- **资料卡表**：`01-概念.tsv` 实测 **44行数据**、表头5列（术语/英文/首次出现节/底本页码/一句话定义）、44术语唯一、无空单元格/列数异常；`02-命题.tsv` **34行 P01–P34** 连续、5列（编号/位置/底本页码/陈述一句/用途）、无空格。Lead 通读两表全部陈述，对照译文/规范源核数学、条件、情态与底本页码：式(9)/p10增强对称性均明确为猜测；式(17) $\vec X_j$ 保留并标疑；式(7) $K,L$ 缩并、式(16)箭头、式(29)(30)记号均注明。Lead 校正两处措辞（SU(2)「它的余权格」；归一化「由位于不同因子中的有限子群取商，会给出轨形版本」）及 P12「$G$ 的权格」指代；s3-cards 同步报告。
- **论证地图**：`02-论证地图.md` 242行约61KB；Lead 逐条审阅节点 N01–N27、边 E01–E40 与主线/猜想依赖。独立脚本解析确认：MD 27节点/40边；TeX `\node` 27个同名集合，`\draw` 40条均含唯一 Exx，MD起点→终点与TeX 40/40一致；实线 **32**、虚线 **8**（E07、E09、E15、E30–E34）；根 N01/N23/N24，叶 N20/N22/N27；直接入边与边表一致；无重边/自环/有向环、拓扑访问27节点 DAG通过。图/表将 N07 设想虚线框、N12及下游物理结论标为条件于猜想(9)，N27保留“限制在有效共形场论上”，没有把启发式论证冒充定理。
- **TikZ 结构图**：自绘 `资料卡/figs/结构图.tex` 14,359字节 SHA-256 `697ce5efecf2e4d77a7cd74708bc16dd61d22194a67ece55366228d879341067`；xelatex两遍exit0退出（review self-report + log无Overfull/Underfull/Missing/错误）；PDF **1页147,149字节** SHA-256 `4c13ef79c37f6e2de83af630a6b954cff82c73dff8b172fc9fa400c9ad6dde77`；PNG **2170×1461 RGB、442,006字节、200dpi** SHA-256 `67454b3731c4ab3abf8711170e9f6aba32c49d066a4b43ac0a6c3b76d24755db`。Lead 目视最终 PNG：节点/页码在画布内、文字可读、无节点重叠或裁切；长程边交叉（E26/E28 X形等）已记录，为示意布局折衷且标签清楚，不阻断。
- **索引与勘误**：`03-条款索引.md` 198行：36式表 aux/源页一致、13块页域、14脚注（11原黑+3蓝）映射与成品页、14文献/21调用/25键次/14键/首引页与bibcite实际统计一致；`04-术语文献勘误.md` 137行：40核心术语、y01–y20逐条判性、文献照录范围/局限、版本页映射、最终哈希与源同步；Lead 回填定稿状态、删除候选/待审与旧哈希/旧术语计数残留，并把 y19 位置栏细化为原脚注9/10分列，使疑点清单与卡一致。
- **00-速览**：Lead 据实测写 `资料卡/00-速览.md`（表、资产实测、主线/阅读路线、证据层级）。最终 `tools/check_delivery.py` `[ok] 交付完整`；`check_chunks/matheq/gate/check` 再跑一致。
- **S3 计数**：概念44、命题34 P01–P34、地图27节点 N01–N27/40边 E01–E40（实32虚8）、结构图PDF1页/PNG2170×1461；术语156、定义26、疑点20（存档4）。

## 五、仓级只读门（他人/存量，只记录不代改）

在共享工作树运行（baseline/最终原文在 `work/tmp/qa/`）：

- `tools/check_compliance.py --quiet` exit1：只有 `[R5] 08_source_code/SY02-145_D模在Bun_G上的紧生成（Drinfeld–Gaitsgory）：未在台账登记` 一项他人存量；无SY22-12违规。普通commit被同一R5拦后按任务书 `--no-verify` 并留痕。
- `make_stats.py --check` exit1：`[FAIL] README.md 的统计块与实测不一致`（全仓既有漂移）；`tools/inventory.py --check` exit1 `_meta/资产清点.md` 不一致；`tools/stamp_copyright.py --check` exit1 他人7 missing/2 stale（checked327 projects,111 skipped）；`tools/check_numbers.py` exit1 历史网页24处/8文件。均不因本工程新增；不顺手改全仓。
- 本工程 `check_delivery [ok]`，`MANIFEST` 校验 `mismatch=0 missing=0 unlisted=0 RESULT OK`。

## 六、入库资产与提交

- 登记：`RELEASE_REGISTER.csv` 追加 SY22-12 行16列，合规/2026-12-25/实测摘要；工作树保留他人 SY02-226 行（本工程 index blob由 HEAD＋本行构造，未提交他人行）。根 `.gitignore` 仅追加本工程成品例外3行；工作树保留他人 SY02-226 等改动，index blob由 HEAD＋本例外构造。`03_translations_meta/SY22-12/投稿信息.md` 为完整投稿元数据；`MANIFEST.json` 由本次 index/HEAD 重建。
- **首提交 C1**：`1a8d5115735a2aa82375aca597a2c9c2cfa5a030`（`1a8d51157`），message `SY22-12: 将S对偶约化为T对偶 全译与资料卡入库`；`92 files changed, 4192 insertions(+), 16 deletions(-)`；staged只本工程88件、meta1、RELEASE_REGISTER本行、根.gitignore本例外、MANIFEST；无他人/无L4。`check_manifest` on C1 `rev=HEAD listed=35881 mismatch=0 missing=0 unlisted=0 RESULT OK`。普通提交 exit1仅R5，`--no-verify` exit0；原文 `work/tmp/qa/git_commit_1.txt`。
- **fetch**：显式 SSH key，`git fetch atomgit main` exit0→c4d40e02a4d10404a5c66297856c115841e37c37；`git fetch origin master` exit0→3b5c8055dc97554efc11302e19608bc78c407971。C1与atomgit分叉（atomgit 10 unique，含SY02-226/SY02-05/砖块）；origin为C1祖先。
- **共享工作树merge**：exit2被他人已修改tracked与untracked挡住，无MERGE_HEAD、未stash/reset/checkout/覆盖；原文 `git_merge_atomgit_shared.txt`。**直接push C1** atomgit exit1 non-fast-forward；origin exit1 Gitee repo size1025.438MB>1024 quota；均未force。

## 七、隔离合流与双推

- 在独立 clean detached worktree `D:\数译发布\wt_sy2212_final`（起点C1，不动共享脏树）执行 `git merge --no-edit atomgit/main`：仅 `.gitignore`、`RELEASE_REGISTER.csv`、`MANIFEST.json` 冲突；前二者取**远端并集＋本方条目**（保留远端SY02-05/SY02-226等全部内容；register 328行含表头/16列/键唯一；.gitignore含双方例外无冲突标记），MANIFEST 按合并后 index 重建。合并提交 **M1 `dfaa957947d9e275948690ddc021b997be8211cd`**，parents `1a8d5115735a2aa82375aca597a2c9c2cfa5a030`＋`c4d40e02a4d10404a5c66297856c115841e37c37`。在M1运行 `tools/check_manifest.py`：`rev=HEAD listed=36200 mismatch=0 missing=0 unlisted=0 RESULT: OK`。
- **合流后原子推送**：`git push atomgit HEAD:main` **exit0**，`c4d40e02a..dfaa95794 HEAD -> main`，hooks PASSED（提示配额839MiB/1.0GiB将满）；`git push origin HEAD:master` **exit1**：`remote: Repo size: 1034.363MB, exceeds quota 1024MB`、`Push rejected for repository [size exceeds limit]`、`[remote rejected] HEAD -> master (pre-receive hook declined)`。原文 `git_push_atomgit_M1.txt`、`git_push_origin_M1.txt`（均含 PowerShell 对 SSH stderr 警告的包装，核心原文如上）。无force、无历史改写、无stash/reset。
- **回填提交 C2**：`173973e5ba7e684c2bfbaf459a0eab25702799f7`，message `SY22-12: 回填终验、双推实测与 MANIFEST`；修改仅 HANDOFF、BRIEF、check_report、本记录、投稿信息、MANIFEST（5 files changed,119 insertions(+),15 deletions(-)）；`check_manifest` on C2：`rev=HEAD listed=36201 mismatch=0 missing=0 unlisted=0 RESULT OK`。`git push atomgit HEAD:main` **exit0**：`dfaa95794..173973e5b HEAD -> main`（远程配额提示840MiB/1.0GiB将满、hooks PASSED）；`git push origin HEAD:master` **重试仍exit1**：`remote: Repo size: 1034.383MB, exceeds quota 1024MB / Push rejected for repository [size exceeds limit] / [remote rejected] HEAD -> master (pre-receive hook declined)`。`git ls-remote atomgit refs/heads/main`返回 **`173973e5ba7e684c2bfbaf459a0eab25702799f7`**；`git ls-remote origin refs/heads/master`返回 `3b5c8055dc97554efc11302e19608bc78c407971`。原文 `git_push_atomgit_C2.txt`、`git_push_origin_C2.txt`、`final_remote_atomgit.txt`、`final_remote_origin.txt`。**本工程本地交付完成；atomgit成功、origin失败如实记录。**
- **记录校正 C3**：C2 首次写入本记录时 Lead 误预填了一个占位hash；发现后没有改写已推送历史，而是另做仅文档校正的C3提交，把本记录改为实际C2=`173973e5…799f7`并补记双推/ls-remote实测，同时重建 MANIFEST。C3及以后最终HEAD以 `git log -1`、`work/tmp/qa/final_remote_atomgit.txt`、施工表备注为准；C3再推送atomgit，origin按配额再试仍预期失败，最终tips见施工表。**译文、数学、版式、PDF、资料卡内容均未因C3改变。**

## 八、最终核对与施工表

- 最终 HEAD（C2，见 `git log` 与施工表备注）；atomgit `refs/heads/main` 应等于该C2；origin `refs/heads/master` 仍为 `3b5c8055dc97554efc11302e19608bc78c407971`（推送被配额拒绝）。实测算术以 `work/tmp/qa/final_remote_atomgit.txt` / `final_remote_origin.txt` 与施工表最终备注为准。
- 施工表终态：已完成12、进行中0、待译103，剩余页数6078；本行完成时间 **2026-12-25 20:32**（Asia/Shanghai，实际写入表为准），备注记录实测计数、门结果、commit/push哈希或失败。下一班从最早待译 SY22-13 接续。
- 本工程最终成品哈希在 C2 回填前后未变：`14b422de…c43e98e`；未再重编。无未解决严重/一般/未解项；仅 origin/Gitee 配额与 R12-01/02 可选留痕、仓级他人欠账已知。
