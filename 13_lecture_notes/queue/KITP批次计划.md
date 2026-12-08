# KITP 夜间批次计划（2026-12 起，元旦前）

目录：`13_lecture_notes/`（测试项目栏）。语料索引：`queue/KITP讲座索引.tsv`（85 讲）。
口径：P0 16 讲做**完整中文要点笔记**（`notes/main.tex` + PDF + 时间轴 + 术语 + 卡）；
P1/P2 共 69 讲做**骨架**（时间轴 + 术语 + 每页要点表，`notes/main.tex` 只到 section 级）。

## 1. 一晚怎么跑

| 档 | 单晚上限 | 墙钟 | 说明 |
|---|---:|---:|---|
| 深做（P0） | 2 讲 | 3–4 h | 逐页视觉读 → LaTeX；ASR 只用来定位 `[t=]` |
| 骨架（P1/P2） | 6 讲 | 2–3 h | 每页 5–8 条要点 + 术语 + 页↔时间轴，不写衔接语 |

流程（每讲，脚本已就绪，见 `KIT-001_.../tools/`）：

1. `fetch.py <slug>`（+`--video` 只有需要画中板书时才加；KITP 单连接被限速到 ~20 KB/s，
   脚本走 16 路 range 并发，实测 210 KB/s）。
2. `pages.py 200` → `_local/pages/pNN.png`，`source/pageinfo.json`。
3. `frames.py 10 6` → 换板峰值（供 `[t=]` 定位）；`asr.py`（HF 镜像）→ 英文转写，仅内部用。
4. 逐页 `read_image` 读原图 → 写 `notes/main.tex`（中文重述，公式 LaTeX 重排）。
5. 生成 `source/timeline.jsonl`、`source/terms.tsv`、`source/cards.jsonl`。
6. 闸门：`xelatex` 两遍 0 error → `make_stats.py --check` → `tools/check_numbers.py`
   → `build_manifest.py` + `tools/check_manifest.py`（先 commit 再重建再 amend）。
7. `git add` 只加本讲目录 + 队列行；commit `13_lecture_notes: KIT-00N <讲者> <短题>（<时长>）`；
   推 atomgit（`master:main`），gitee 镜像见文末已知问题。

## 2. P0 深做顺序（16 讲，8 晚跑完）

| 晚 | 讲 | slug | 为什么这个顺序 |
|---:|---|---|---|
| 1 | Frenkel 引论 I | `frenkel1` | 三栏表 + 对应本身，全局地图（本讲已完成，KIT-001） |
| 2 | Frenkel 引论 II | `frenkel2` | 从 $\GL_1$ 到 $\GL_n$ 的对应细化 |
| 3 | Frenkel 引论 III、IV | `frenkel3` `frenkel4` | 几何方向的接口 |
| 4 | Kapustin 规范场 I、II | `kapustin1` `kapustin2` | 物理侧最小模型：4D $\mathcal{N}=4$ SYM |
| 5 | Kapustin III + Morrison I | `kapustin3` `morrison1` | 镜对称的几何表述 |
| 6 | Morrison II + Aspinwall I | `morrison2` `aspinwall1` | D-膜与导出范畴 |
| 7 | Aspinwall II + Ben-Zvi I | `aspinwall2` `benzvi1` | 拓扑场论登场 |
| 8 | Ben-Zvi II、III + 2010 Frenkel 综述 | `benzvi2` `benzvi3` `frenkel` | 收束到 2010 研究会的综述讲 |

2010 的 `frenkel2`（几何 Langlands 与二维共形场论、可积系统）留到第 9 晚，
或按用户当周判定插队。

## 3. P1/P2 骨架顺序（69 讲）

按日期顺序扫（`KITP讲座索引.tsv` 里已按 program+date 排好）：先 2008 剩余 23 讲，
再 2010 剩余 29 讲，最后 2009 的 15 讲（P2 只做摘要级骨架：时间轴 + 术语，不写要点表）。

## 4. 每讲写回队列

`queue/KITP讲座索引.tsv` 的 `status`/`note` 两列：

| status | 含义 |
|---|---|
| `待发` | 还没动 |
| `排队` | 已排进某晚批次 |
| `进行中` | 当晚没跑完，次日续 |
| `已完成` | 闸门全过、已推送 |
| `阻塞` | 下不了/读不清，`note` 写原因 |

## 5. 已知问题

- **gitee 镜像推不上去**（2026-12-08）：`git@gitee.com: Permission denied (publickey)`，
  本机只有 `id_ed25519_shuyi` 一把私钥，atomgit 认、gitee 不认；仓库页面 https 仍 200。
  需要用户在 gitee 账号里重新添加该公钥，或给一个可用的 access token。
  在修好之前只推 atomgit，`note` 里记「gitee 待补」。
- KITP 录像只有 640×480（`lower bandwidth movie`），黑板小字不可靠——数学内容以讲义页为准。
- 2010 的讲者页目录名是 `duallang-m10`（连字符），2008 是 `langlands_m08`（下划线）；
  索引里已写死直链，不要凭规律拼。
