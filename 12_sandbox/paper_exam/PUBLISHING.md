# 沙盒专栏：全量发布（魔搭 ModelScope + Gitee/AtomGit 仓库）

> 建立 2026-12-14，2026-12-14 修订为**全量发布**　｜　状态：设计定稿，待本轮跑通后执行
> 相关：`METHODOLOGY_paper_to_sandbox.md`、`sandbox_batch/README.md`、`排期_Moore16.md`、`DECISIONS.md`

---

## 0. 一句话

**制作方式、规划理由、题面、量规、精读报告、答卷、批改单、验收单、连翻车记录——全部公开。**

我们卖的不是"成品"，是**一套可被检验的做法**。全量发布的代价是这些沙盒今后不能再用作"没被污染"的盲考，
这个代价我们认；盲考改用下一批新选的文章。

---

## 1. 专栏定位

**名字（暂定）**：`论文沙盒 / Paper Sandboxes`（副标题：把物理论文改造成可量化批改的考试）

- 一个**评测集**：给定题面，让模型盲考，按量规逐点打分；分数能区分「背下来的」和「推出来的」。
- 一个**方法论示范**：每个沙盒都能看出"输入 → 检查点 → 输出"是怎么切分的。
- 一个**公开的施工日志**：包括我们怎么选材、怎么定思考强度、怎么发现论文自身的矛盾。

不是：论文导读、译注、文献综述。这几样在数译主库，另有入口。

---

## 2. 全量发布清单（公开什么）

| 类别 | 内容 | 公开 |
|---|---|---|
| **方法** | `METHODOLOGY.md`（方法论全文）、`README.md`（流水线） | ✅ |
| **规划** | `排期_Moore16.md`（16 篇分档、四批、暂缓理由）、`DECISIONS.md`（为什么这么规划） | ✅ |
| **题面** | 每条的 `PROMPT.md` | ✅ |
| **量规** | 每条的 `RUBRIC.md`（含 §0 期望数值表） | ✅ |
| **作者精读** | `notes/<id>_READING.md`（含答案） | ✅ **全量发布后公开** |
| **答卷** | `runs/<id>/answer_sheet.md` + `compute.py` + `numbers.json` + `tool_log.md` | ✅ |
| **批改单** | `grading/<id>_GRADE.md` | ✅ |
| **复核脚本** | `grading/_ref/<id>_author_verify.py` | ✅ |
| **验收单** | `验收报告_<批次>.md`（含隔离检查、重跑结果、抽检锚点） | ✅ |
| **翻车记录** | 论文自身矛盾、量规自我修正、被驳回的方案 | ✅ |
| **译文** | 两篇中译（在主库 `01_译注工程/`，专栏只放链接） | ✅ 链接 |
| **原文 PDF** | — | ⚠️ 见 §5 |

### 仍然提供 blind 子集（不是保密，是便利）

导出的 `blind/` 目录只含 `PROMPT.md` + 计算器，纯粹是给"想自己跑一次干净盲考"的人省事。
**它不构成保密** —— 全量发布意味着所有线索都在仓库里，真要作弊随时可以。
诚实说明这一点，比假装它是 held-out 更专业。

---

## 3. 一条沙盒 = 一个目录 + 一条索引

`sandboxes/<id>/`：

```
meta.json              # 书目 + 元数据 + 难度 + 分片声明
PROMPT.md              # 题面
RUBRIC.md              # 100 分量规
expected_numbers.json  # 从量规 §0 自动抽出的机器可读期望值
READING.md             # 作者精读报告（全量发布后公开）
answer_sheet.md        # 盲考答卷
compute.py             # 答卷的代码
numbers.json           # 代码输出
tool_log.md            # 考生读取记录（防污染自证）
GRADE.md               # 阅卷批改单
verify.py              # 作者独立复核脚本
```

根目录另放：`index.json`（全量索引）、`METHODOLOGY.md`、`DECISIONS.md`、`SCHEDULE.md`（= 排期）、
`ACCEPTANCE_<批次>.md`（验收单）、`INCIDENTS.md`（论文/量规问题台账）、`LICENSE`、`DISCLAIMER.md`、
`CONTRIBUTING.md`、`_tools/`（导出与校验脚本）。

---

## 4. 仓库与魔搭的结构

### 4.1 仓库（git）

新建独立仓库 `paper-sandboxes`，不塞进数译主库（主库 396MB、以译本为主体，混在一起会把口径搞乱）。

- 主库：Gitee `supersymmetry-dream-home` + AtomGit `lzxSUSUY`（沿用现有两处同步的习惯）
- 目录结构见 §3。

### 4.2 魔搭（ModelScope）

建 **Dataset**（不是 Model），栏目名 `paper-sandboxes`：

- 版本按批次打 tag：`v0.1.0` = 本轮 2 个沙盒（bm1610、mn1711）。
- 魔搭 Git 后端直连仓库，**仓库是唯一真相源，魔搭是发布镜像**，避免双维护。
- 同步：`python _tools/export.py --out ../modelscope-export`，白名单导出，脚本里硬编码拒绝二进制。

---

## 5. 版权（全量发布不等于无边界）

**已确认的既有事实**：数译主库 `07_originals/` 已经公开 48 部原文 PDF（53.5MB），
带 "仅学术研读、禁止商业用途、权利人异议即下架" 声明。全量发布沿用这个先例，但把规则写死：

1. **我们自写的一切**（题面、量规、精读、答卷、批改、方法、规划、验收）——无条件公开。
2. **原文 PDF / 页图**——按 `07_originals/` 的先例处理：单独目录、单独 README、声明"仅学术研读、
   禁止商业用途、权利人异议 48 小时内下架"。**不与自写内容混放**，避免一个目录两种权利状态。
3. **译文**——留在主库，专栏只放链接，避免同一份译文在两处版本漂移。
4. 书目信息（arXiv 号、标题、作者）属事实性标识，无条件可用。
5. `DISCLAIMER.md` 明确：沙盒是独立创作的教学/评测物料，与原作者无关，不代表原作者观点。
6. 导出脚本以**白名单**为准——新文件默认不导出，避免误发。

> 宪章第七条写的是"公开层不放原文 PDF"。这里的处理与它不一致，属于**用户明确决定的全量发布**，
> 记在 `INCIDENTS.md` 里，不改宪章、不装作没这回事。

---

## 6. 让别人提建议的机制

- `CONTRIBUTING.md` 给三类最小成本入口：
  1. **量规异议**：分值不合理 / 锚点指错 → issue 带"沙盒 id + 评分点编号 + 反主张 + 可复核依据"。
  2. **测谎仪失效**：指出某条自洽检验能被绕开 → 附反例。
  3. **新论文投喂**：给论文 + 一句"为什么适合做沙盒"。
- 每条裁decision进 `_decisions/`，公开留痕（对应宪章第十二条"改进必须留痕"）。
- **不做排行榜**：做可复现的分数，不做名次；不同沙盒的分不可加总。
- 每季度一份 `CHANGELOG`：新增沙盒、被驳回的量规改动、分数漂移。

---

## 7. 执行顺序

| 步 | 动作 | 依赖 |
|---|---|---|
| 1 | 本轮 2 个沙盒跑通并验收 | 🏃 进行中 |
| 2 | `_export/build_entry.py`（单条组装） | ✅ 已写并跑通 |
| 3 | `_export/export_modelscope.py`（白名单导出 + 二进制拒绝） | 2 |
| 4 | 写 `DECISIONS.md` / `INCIDENTS.md` / `ACCEPTANCE_*.md` | 1 |
| 5 | 建空仓库 `paper-sandboxes`，放 README/METHODOLOGY/LICENSE/DISCLAIMER/schema/CONTRIBUTING | 2 |
| 6 | 全量导出 + 本地校验（目录树、无遗漏、无多余） | 3、4 |
| 7 | 魔搭建 Dataset，接 Git 镜像，发 v0.1.0 | 6 |
| 8 | 开反馈口（issue 模板） | 7 |

---

## 8. 待拍板（只剩两件）

1. ~~仓库放哪儿~~ → **已定：AtomGit 主库，`12_sandbox/paper_exam/` 子专栏。**
2. ~~许可证~~ → **已定：沿用 `12_sandbox/README.md` §许可 —— 代码 MIT + 文本 CC BY 4.0**（自产层统一 CC BY 4.0）。

（"量规是否公开"已由全量发布决定：公开。）

---

## 9. 执行状态（2026-12-14 晚）

| 步 | 状态 | 证据 |
|---|---|---|
| 沙盒跑通并验收 | ✅ | `ACCEPTANCE.md`：bm1610 79.5、mn1711 51.5 |
| `_export/build_entry.py` | ✅ | 四步白名单 + 洗绝对路径 + expected 表解析 |
| `_export/assemble_repo.py` | ✅ | 组装 + 二进制扫描 |
| 进主库 | ✅ | AtomGit `main` 的 `12_sandbox/paper_exam/`，61 文件 |
| 魔搭 Dataset | ✅ | `lzxSUSY/shuyi-paper-sandboxes`，public，CC-BY-4.0，61 文件 / 949 KB（commit `8829c31`） |
| 反馈入口 | ✅ | `CONTRIBUTING.md` 三类入口 |

**v0.2.0 收录 4 条**（2026-12-14 晚增收两条 Seiberg–Witten）：

| id | 论文 | 分数 |
|---|---|---:|
| `bm1610_framed_bps` | Brennan–Moore 1610.00697 | 79.5 |
| `mn1711_ad4` | Moore–Nidaiev 1711.09257 | 51.5 |
| `06_martone_sw` | Martone 2006.14038 | 82 |
| `sw_9407087` | Seiberg–Witten hep-th/9407087 | 69 |

**踩到的坑（已解决，留痕）**：
1. 魔搭仓库名**全局唯一**——`shuyi-paper-sandboxes` 早已被注册（今早 09:37 建过一次空仓库），
   不能"新建"，只能**增量修正**：改 display_name / license 再上传。
2. 夸克浏览器里 GUI 填表：点击默认会把前台交还 DSH 窗口，页面拿不到键盘焦点
   （Tab 会跳到浏览器刷新按钮）→ 点击要带 `restore=false`。
3. License 下拉框滚动后再点必先关闭 → GUI 选不中；**改用本机 token + SDK**（`modelscope` 1.40.3）
   直接调 `HubApi`，比点 GUI 稳，且可复跑。

**v0.3.0（2026-12-14 晚）**：6 条。增收 `sy0363_scft_orbifold`（87.25）与 `sy0516_moduli_rs`（76.0），
两条从仓库 `08_source_code` 存量按分诊队列选出（非 Moore zip）；并补齐两条 SW 旧沙盒的 §0.5 记号约定
（INC-0008）。六条 `accept.py` 全 PASS。
