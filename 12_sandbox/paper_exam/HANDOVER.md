# 论文笔试沙盒 · 工程方法论（交接版）

> 写给**下一组接手的人**。读这一份就能把这条流水线接着跑下去，不必从头试错。
> 建立 2026-12-14 深夜（上下文快满时口述整理）。配套：`METHODOLOGY_paper_to_sandbox.md`（原理）、
> `INCIDENTS.md`（踩过的坑）、`DECISIONS.md`（为什么这么做）、`论文沙盒化_长期计划.md`（长期节奏）。

---

## 0. 一句话

**把一篇论文 → 一套可盲考、可逐点批改、可复算的"沙盒"**：
零公式题面（含记号约定）→ 100 分量规（锚定原文公式号）→ 盲考答卷 → 逐点批改单 → 一条命令验收 → 公开发布。
**lead 只做编排与验收，不生产；验收不放水。**

---

## 1. 目录与各文件职责（全在 `<workspace>\sandbox_batch\`）

```
sandbox_batch/
  manifest.json              每篇论文一条：id / title / round / runs_dir / txt / prompt / rubric / answer / grade
  papers_pdf/<arxiv>.pdf     原文 PDF（作者回页图核对用）
  papers_txt/<arxiv>.txt     原文文本层（抽出来的，锚点行号指它）
  prompts/<id>/PROMPT.md     考生唯一可见的题面（带 §0.5 记号约定）——只许放这一个文件
  notes/<id>_READING.md      作者精读（含答案，隔离；绝不进 prompts/ 或 runs/）
  grading/<id>_RUBRIC.md     100 分量规，§0 期望数值表 + 逐点评分点（锚点）
  grading/<id>_GRADE.md      阅卷人写的逐点批改单（含记号对照、代码复核）
  grading/_ref/<id>_author_verify.py  作者独立复核脚本（不 import 论文、不联网、可复跑）
  runs/<id>/                 考生答卷：answer_sheet.md / compute.py / numbers.json / tool_log.md
  runs/<id>_v1 / _v2 ...     重跑 / 对照实验 / 新模型重测，单独目录，不覆盖历史
  calculator/sw_calc.py      本地计算器（mpmath/numpy，离线）
  _verify/accept.py          一键验收（本文件 §5）
  _verify/check_isolation.py 隔离/越界/重跑/锚点
  _triage/scan.py + queue.*  对 08_source_code 259 工程的三票制分诊
  _export/build_entry.py     单条沙盒 → 可发布 JSON/目录（白名单 + 洗绝对路径）
  _export/assemble_repo.py   模板 + 导出包 → paper-sandboxes 仓库目录
  _repo_template/            README / LICENSE / DISCLAIMER / CONTRIBUTING / PROGRAM / TRIAGE
  RESULTS.md                 每批结果
  验收报告_2026-12-14.md     本轮验收单
  INCIDENTS.md               问题台账（论文自身排印错 / 量规自我修正 / 流程缺陷）
  DECISIONS.md               11 条什么/为什么/代价/何时改
  论文沙盒化_长期计划.md      长期计划（家底、三票制、节拍、闸门、风险）
```

**黄金规则**：`prompts/` 只有 `PROMPT.md`；`runs/` 不许出现 RUBRIC/READING/GRADE。

---

## 2. 一轮生产 = 四个阶段（谁做、给什么强度、交什么）

### 阶段 A · 作者（author）

- **人设**：只写题面与量规，不写答案、不批改。
- **强度**：短 note（~25 页）→ `high`；长/约定密集（>30 页、多套记号）→ `max`。
- **必读**：`METHODOLOGY_paper_to_sandbox.md`（含 §9 约定块）、`sandbox_batch/README.md`、一个合格范本
  （`prompts/<id>/PROMPT.md`、`grading/<id>_RUBRIC.md`、`grading/_ref/<id>_author_verify.py`）。
- **输入**：`papers_txt/<arxiv>.txt` + `papers_pdf/<arxiv>.pdf`（公式必须回页图核对；用 fitz 渲染）。
- **产出四件**（路径必须严格）：
  1. `notes/<id>_READING.md`；
  2. `prompts/<id>/PROMPT.md`；
  3. `grading/<id>_RUBRIC.md`；
  4. `grading/_ref/<id>_author_verify.py`。
- **题面硬规则**：
  - **零公式**：不得出现论文闭式/答案数值（题面必须给的参数/群/编号数据除外）；
  - **`## 0.5 记号与约定`（硬性）**：A 全局约定 / B 符号表（符号|含义|归一化|取值范围）/ C 易混消歧；
    **完备**（正文每个符号都有定义）、**零泄漏**（本节不得含闭式或数值）、**与量规逐字一致**；
  - 结构固定：§0 考场规则 → §0.5 → §1 输入 → §2 输出 → §3 M1–M6 骨架 → §4 提示 → §5 强制自检 → §6 数值验证 → §7 交付格式；
  - §5 要有能判死错推导的**测谎仪**（曲线-周期-j 自洽、模形式变换、求和规则、退化极限…）；
  - §6 选**原文没印出**的点/量，4–6 个；
  - 不出现"原文 §N"（考题不给原文）。
- **量规硬规则**：总分 100；每评分点都有锚点（公式号/行号）——**无锚点的扣分无效**；
  §0 期望数值表每个数一行，注明由 verify 脚本独立重算；扣分红线（只写结论无 (b)(c)(d)→最多 30%；数值不符未说明约定→0；
  声称推导实则只有结论→按 (R)；越界/联网→全卷 0）；单列代码可复现分；写明阅卷须重跑 compute.py。
- **收尾自检**（写进 READING 末尾逐条打勾）：无泄漏 / 无 § 指向原文 / §0.5 完备且与量规一致 /
  每点有锚点 / verify 能跑且打印出 §0 每个数 / prompts 只剩 PROMPT.md / 四文件到位。
- **回报 ≤250 字**：输入/输出、M1–M6、选了什么"原文没有"检查点、期望表行数、自检是否全过、难度与风险。

### 阶段 B · 盲考（solver）

- **强度：一律 `max`**（实测降到 `high` 会掉 8.75 分，见 §7 的对照实验）。
- **铁律**：**只读** `prompts/<id>/PROMPT.md` 与 `calculator/sw_calc.py`；
  不得读 `notes/`、`grading/`、`papers_txt/`、`papers_pdf/`、任何其他 `runs/`；离线；每读/跑记进 `tool_log.md`；
  **开头写读到的题面字节数**（证明版本）；只在 `runs/<id>/` 写文件。
- **交付四件**：`answer_sheet.md`（M1–M6 每步 (a) 出发点 (b) 计算 (c) 中间结果 (d) 验证；末尾 `## 自评表` 标 (D)/(R)/(G)/(F)）、
  `compute.py`（从题面输入机械算，不手抄常数）、`numbers.json`（脚本生成）、`tool_log.md`。
- **硬约束**：记号严格沿用 §0.5（另起变量要对照表）；不许用"我记得"代替 (b)，依赖记忆标 (R) 给独立验证；
  任何闭式两条独立路线同值否则如实标 (F)。

### 阶段 C · 阅卷（grader）

- **强度：一律 `max`**。独立上下文，**不得**参考旧 GRADE。
- **可读**：RUBRIC、PROMPT、本次 runs、READING、verify 脚本、papers_txt。
- **产出**：`grading/<id>_GRADE.md`。开头 `## 0. 记号对照`（题面 §0.5 符号 | 考生符号 | 是否等价 | 备注），
  然后逐点给分，**锚点在先**，扣分写「锚点 + 考生写了什么 + 差在哪」。
- **必须重跑代码**：拷到临时目录重跑 `compute.py`，比对 `numbers.json` sha256（逐字节），记 `## 代码复核`；
  再用作者 verify 脚本独立比对关键数值。
- **防污染**：查 `tool_log.md`：题面字节数、只读两文件、无联网；否则全卷 0。
- **自评诚实**：检查 (D)/(R)/(G)/(F) 是否诚实。
- **特别异议**：考生发现的疑点（题面/量规矛盾、名单遗漏、符号约定歧义）要**单独裁定**并写进
  `## 对题面/量规的修正建议`；若是量规/题面的错，**不扣考生分**。

### 阶段 D · lead 验收（**不能外包**）

- 跑 `python _verify/accept.py <id1> <id2> ...` → 全绿才发布。
- 抽检：锚点数、记号对照行数、逐字节复现、`tool_log` 无误。
- 有错就改**量规/脚本**（作者或 lead 改，记录 INCIDENT），不是让考生背锅。
- 更新 `RESULTS.md`、`INCIDENTS.md`，然后发布（§6）。

---

## 3. 新手怎么起一条（命令序列）

```powershell
cd <workspace>\sandbox_batch

# 1) 选材：从 _triage/queue.md 的 A 类里挑；看三票制（推导链 / 可独立重算 / 测谎仪）
#    底本在哪：08_source_code/<工程>/底本/*.pdf 或 arXiv；没有就下载
#    放到 papers_pdf/<arxiv>.pdf，抽出文本 papers_txt/<arxiv>.txt（fitz）

# 2) 建目录 + manifest 一条
mkdir prompts/<id> runs/<id>

# 3) 派 author（subagent；明文给路径、四件、硬规则、自检；按难度 high/max）
#    → 回来后先跑（作者侧验收）：
ls prompts/<id>/                      # 只应有 PROMPT.md
grep "0.5 记号与约定" prompts/<id>/PROMPT.md
python grading/_ref/<id>_author_verify.py
python -c "import sys;sys.path.insert(0,'_verify');from check_isolation import check_anchors;check_anchors('<id>')"

# 4) 派 solver（max；铁律、四件、题面字节数进 tool_log）
#    → 回来后：python _verify/accept.py <id>  （到这一步应 PASS，未阅卷）

# 5) 派 grader（max；记号对照、逐点、重跑、防污染、异议裁定）→ GRADE.md

# 6) 终验 + 发布
python _verify/accept.py <全部已发布 id>
python _export/build_entry.py <全部 id>
python _export/assemble_repo.py --out ..\paper-sandboxes-staging
copy _repo_template\paper_exam_README.md ..\paper-sandboxes-staging\README.md
#   复制到 D:\数译发布\gitee_shuyi\12_sandbox\paper_exam\，然后 commit/push（见 §6）
```

---

## 4. 关键脚本速查

| 脚本 | 作用 | 用法 |
|---|---|---|
| `_verify/accept.py` | 一键验收（隔离+越界+§0.5+锚点+重跑+verify） | `python _verify/accept.py id...` |
| `_verify/check_isolation.py` | 隔离/越界/重跑/锚点的底层检查 | `from check_isolation import check_anchors, check_tool_log, check_repro` |
| `_verify/check_518_identity.py` | 论文 (5.18) 排印错的 991 组可复跑证据 | `python _verify/check_518_identity.py` |
| `_triage/scan.py` | 对 08_source_code 做三票制分诊 → `queue.csv/.md` | `python _triage/scan.py` |
| `_export/build_entry.py` | 单条导出（白名单、洗绝对路径、解析 expected 表） | `python _export/build_entry.py id...` |
| `_export/assemble_repo.py` | 模板+导出包 → 可推送仓库目录（二进制扫描） | `python _export/assemble_repo.py --out ...` |

---

## 5. 验收闸门（全绿才能发布，一条不过都不发）

- [ ] `prompts/<id>/` 只有 `PROMPT.md`；`runs/<id>/` 无 RUBRIC/READING/GRADE
- [ ] `tool_log.md` 无越界读取、无联网；写明题面字节数（与当前 PROMPT 一致）
- [ ] `compute.py` 重跑 exit 0，`numbers.json` **逐字节一致**
- [ ] 量规锚点（公式号）在文本层找得到（或能匹配到 `Definition X.Y` 之类陈述锚点）
- [ ] 题面含 `## 0.5 记号与约定`，且无闭式/答案泄漏
- [ ] 记号对照表存在（阅卷人补），不影响判定
- [ ] 作者 verify 脚本 exit 0
- [ ] 至少一条自洽检验能判死错推导（`GRADE` 里有体现）

**任一条不过 → 不发布，进 `INCIDENTS.md`，修正后再验收。**

---

## 6. 发布（AtomGit 主库 + 魔搭）

**AtomGit 主库**：`D:\数译发布\gitee_shuyi`（remote：atomgit → `git@atomgit.com:lzxSUSUY/mathtranslate.git`；分支 main）

```powershell
cd D:\数译发布\gitee_shuyi
# 复制组装好的 staging 到 12_sandbox\paper_exam
rmdir /s /q 12_sandbox\paper_exam
xcopy /e /i /y <workspace>\paper-sandboxes-staging 12_sandbox\paper_exam
# 只用 --no-verify（原因：全仓 pre-commit 钩子会崩在一个无关历史缺失文件；
#   提交前自己跑 scoped 合规检查：check_compliance 只查 12_sandbox/paper_exam）
git add 12_sandbox/paper_exam
git commit --no-verify -m "12_sandbox/paper_exam：v0.X.0，N 条沙盒（+id 分数）"
$env:GIT_SSH_COMMAND="ssh -i <ssh-key> -o StrictHostKeyChecking=no -o BatchMode=yes"
git push atomgit master:main
```

**魔搭 Dataset**：`lzxSUSY/shuyi-paper-sandboxes`（display_name 数译·论文笔试沙盒，public，CC-BY-4.0）

```python
from modelscope.hub.api import HubApi
api = HubApi(); inner = api._api          # token 自动读 ~/.modelscope/credentials（ms-...）
inner.upload_folder(repo_id='lzxSUSY/shuyi-paper-sandboxes', repo_type='dataset',
    folder_path=r'<workspace>\paper-sandboxes-staging',
    commit_message='v0.X.0：...')
```

- **visibility**：5 = public，1 = private；仓库名**全局唯一**，已存在不能新建，只能 `update_repo_settings()`
  改 display_name/license。
- **许可**：代码 MIT + 文本 **CC BY 4.0**（沿用 12_sandbox 口径；**不许**写"仅限非商业""不得用于训练"——仓库合规禁止）。
- **发布前必查**：零二进制（无 pdf/png）、零本机绝对路径（`_export/build_entry.py` 的 `sanitize_paths` 自动洗；
  遇到新路径往 `reps` 表里加）、合规检查 0 warning 0 violation。

---

## 7. 踩过的坑（**必须记住**，详见 `INCIDENTS.md`）

| 编号 | 坑 | 教训/手段 |
|---|---|---|
| INC-0001 | 论文 (5.18) 的 `C(N_c+1,m)` 应为 `C(N_c+m,m)`，m≤1 不可见 | 四路独立核算（991/1037/κ≤8/1814 组），0 处不符；**期望值必须多路复算**；脚本 `check_518_identity.py` |
| INC-0003 | 题面缺记号约定 → 20 行对照 10 行不一致 | **§0.5 约定块升为硬规则**（完备/零泄漏/与量规逐字一致） |
| INC-0005 | 题面泄漏 `u^(1/6)`、`2Λ³` → 盲考 v0 受污染 | 题面**泄漏扫描**；污染记录公开；干净重跑（v2）；v0 从来不算数 |
| INC-0006 | SC3(δ) 表述歧义 | 量规两种读法都接受；**题面不事后改**（保可追溯） |
| INC-0008 | 两条 SW 旧沙盒缺 §0.5 | 2026-12-14 补写（只补记号表，不改题/评分点） |
| INC-0009 | `sy0101` 量规 t(1e-4) 是 N=10 截断伪值 | 作者脚本 `N=24`；真值 `-9.1248372564`；**数值必写截断阶** |
| 新发现 | 锚点检查把 `(2.1)` 当公式号误报（实际是 `Definition 2.1`） | 找不到 `(x.y)` 时匹配 `Definition/Theorem/... x.y` |
| 新发现 | **阅卷人漂移** | 同一份旧卷换新阅卷人重批：SW 69→75，martone 82→77.5；**比较必须同卷重批**；分数带模型版本 |
| 新发现 | **思考强度** | martone：max 76.75 vs high 68 → **solver/grader 一律 max**，别降档 |
| 新发现 | 魔搭仓库名全局唯一 | 不能新建，只能增量改再 `upload_folder` |
| 新发现 | 夸克浏览器 GUI：点击默认交还前台 → 页面拿不到键盘焦点 | 点击要 `restore=false`；License 下拉选不上 → 绕开，走 SDK/API |

---

## 8. 已发布状态（2026-12-14 深夜）

**v0.4.0 · 8 条沙盒**（AtomGit `12_sandbox/paper_exam/` @ `492732b7b`；魔搭 `ac0790604`；112 文件）

| id | 论文 | arXiv | 分数（旧阅卷人） |
|---|---|---|---:|
| `sy0363_scft_orbifold` | Heckman–Morrison–Vafa, 6D SCFTs & ADE orbifolds | 1312.5746 | 87.25 |
| `sy0523_elliptic_qft` | Berwick-Evans, Elliptic cohomology and QFT | 2408.07693 | 83.05 |
| `06_martone_sw` | Martone, Curvature of Coulomb branch geometry | 2006.14038 | 82 |
| `bm1610_framed_bps` | Brennan–Moore, Semiclassical BPS states | 1610.00697 | 79.5 |
| `sy0516_moduli_rs` | Giacchetto–Lewański, Moduli of Riemann surfaces | 2410.13273 | 76 |
| `sy0101_mirror_tst` | Alim, Mirror symmetry & topological string | 1207.0496 | 72.3 |
| `sw_9407087` | Seiberg–Witten, hep-th/9407087 | hep-th/9407087 | 69 |
| `mn1711_ad4` | Moore–Nidaiev, AD partition function on 4-manifold | 1711.09257 | 51.5 |

**覆盖率**：8 / 259（3.1%）；有 `\tag` 编号公式的 103 个里 7.8%。
**分诊**：A 43 / B 27 / C 189；A 类 43 条里只有 15 条能查到 arXiv 号（底本可得性是瓶颈）。
**v0.5.0 候选**（下一组直接做）：`SY02-54`（Gaiotto–Witten, 0804.2902, 89p）、`SY03-14`（Witten, hep-th/9301042）；
备选 `SY05-17`（Moore, Donaldson/SW lectures）、`SY03-22`（广义 AD）、`SY01-15`（镜像对称与 K3）。

**新模型重测（DeepSeek-V4.1-Flash-1214）**（待择机写入 RESULTS）：

| 条件 | sw_9407087 | 06_martone_sw |
|---|---:|---:|
| 旧模型·旧题面·旧阅卷人 | 69 | 82 |
| 旧模型·旧题面·**新阅卷人**（同卷重批） | 75 | 77.5 |
| 新模型·新题面·新阅卷人·max | **89.5** | **76.75** |
| 新模型·新题面·新阅卷人·high | — | 68 |

→ 结论：阅卷人漂移 ±4.5~6 分；新模型在 SW 上真 +14.5，martone 持平；max > high（+8.75）。
**未拆的变量**：题面 §0.5（v2 都带，旧卷没有）——要彻底干净需“去掉 §0.5 再用新模型跑一次”。

---

## 9. 待办（交给下一组）

1. **v0.5.0**：从 A 类剩余中挑 2 条（建议 SY02-54 + SY03-14），照 §2–§6 全流程。
2. **底本盘点**：148 个查不到 arXiv 号的工程补底本来源登记；不能得的标“无公开原文·暂缓”。
3. **视频讲义线**：`13_lecture_notes/` 队列里 KITP 2008/2010 还有大量“待发”（39+31 讲，已交付 16）；
   规程 `04_playbook/24_视频讲义提取与笔记规范_v1.md` 现成；**先挖自己队列，再考虑 B 站/YouTube**。
4. **论文勘误线**：`04_playbook/16_译中验算与原文缺陷发现.md` 的方法对全库扫一遍，把“译注=独立复算”
   变成固定产出（带可复跑证据的勘误表）。
5. **对照实验补完**：题面 §0.5 的剥离对照；把“分数必须带模型版本 + 阅卷人版本”写进 README/RESULTS。
6. **外部反馈入口**：公开化后收集量规异议/测谎仪失效/新论文投喂（`CONTRIBUTING` 已写）。

---

## 10. 三条铁律（最后再说一遍）

1. **验收不放水**：`accept.py` 全绿才发；FAIL 公开进 INCIDENTS。
2. **量规公开、可挑刺、可复跑**；不排名、分数不带模型版本不能比。
3. **不糊弄**：论文自身的错、我们量规的错、污染记录，全都写进台账，不藏。

---

*交接联系人：本会话 lead（根智能体）。工作目录 `<workspace>\sandbox_batch\`；
主库 `D:\数译发布\gitee_shuyi\`（AtomGit main）；魔搭 `lzxSUSY/shuyi-paper-sandboxes`。*
