# leanstmt —— 自然语言陈述 ↔ Lean 陈述对照语料

研究级论文里的**陈述**（定义/命题/定理）与其 Lean 4 转写之间的逐条对照语料。
不做证明层：目标是把「这句数学话在 Lean 里到底写成什么」固定下来，并让每一条都
可被机器重放检查。

## 30 秒入口

| 想看什么 | 看哪里 |
| --- | --- |
| 47 张卡的总览 | `MAP.md` |
| 字段规范 | `SCHEMA.md` |
| 一条卡长什么样 | `cards/statements/witten2008-s01.json`（及其 `md/` 渲染） |
| Lean 源码 | `lean/ShuyiFormal/Witten2015/{Statements,Gaps}.lean`、`lean/ShuyiFormal/Witten2008/{Statements,Gaps}.lean` |
| 验证怎么做 | `tools/check_lean.py`、`tools/lint_cards.py` |
| 这批是怎么做出来的 | `workflow/PRODUCTION.md` |
| 下一步找哪些文献、做哪些陈述 | `ROADMAP.md` |

## 批次范围（47 卡 = 21 certified + 26 gap；原有四批 40 卡，另新增 7 张跨工程卡，批次说明待补）

**A 批：Witten 2015**（12 卡，10 certified + 2 gap）
底本 *More On Gauge Theory And Geometric Langlands*，arXiv:1506.04293v3（79 页；印刷页 = PDF 页 − 1）。
只取能落在现有 mathlib 上的离散/代数陈述。

**B 批：Witten 2008**（14 卡，5 certified + 9 gap）
底本 *Mirror Symmetry, Hitchin's Equations, and Langlands Duality*，arXiv:0802.0999v1（15 页；印刷页 = PDF 页）。
本文的主定理（Hitchin 纤维化上的镜像对称）恰好落在 mathlib 缺口最深的一层，
因此 B 批的 certified 卡只是若干离散/代数影子（中心 μ_N、有限 Pontryagin 对偶、
非正则奇点系数的伸缩律、函数空间 currying）。

**C 批：Goddard–Nuyts–Olive 1977**（13 卡，6 certified + 7 gap）
底本 *Gauge Theories and Magnetic Charge*，Nucl. Phys. B125 (1977) 1–28（CERN-TH-2255 影印本；无文字层，经 OCR）。
certified 卡是量子化条件与对偶群的离散影子（整数权、狄拉克量子化、中心元 N 次幂、对偶群同阶、
双对偶、Weyl 反射不变性）；磁权的根格/权格构造、GNO 主定理与附录 D 的具体表见 G01–G07。

**D 批：Frenkel–Witten 2008**（1 卡，0 certified + 1 gap）
底本 *Geometric Endoscopy and Mirror Symmetry*，arXiv:0710.5939v3（130 页）。只登记定理 7.1
的奇偶判据骨架：自守表示、adele 群与局部 L-包都不在 mathlib 中，故为 gap 卡，不冒充已形式化。

- 轨道：`W15`（Witten 2015）、`W08`（Witten 2008）、`GNO77`（Goddard–Nuyts–Olive 1977）、
  `FW08`（Frenkel–Witten 2008）。
- scope 四值：`discrete-core`（有限群/单位根）、`algebraic-core`（对偶空间/维数/群中心）、
  `arithmetic-core`（维数账与 RH 推论）、`gap`（mathlib 缺口，`sorry` 占位）。
- certified 判据：`lake env lean` 对该文件 **0 error**、`sorry` 计数为 0、声明的 mathlib
  依赖用 `#check`/`lake env lean` 实证存在。
- gap 卡同样发布：缺口清单本身是交付物（`verification.jsonl` 与卡片 `gaps` 字段）。

## 验证环境（钉死）

| 项 | 值 |
| --- | --- |
| Lean | `leanprover/lean4:v4.36.0`（4.36.0, commit 611c117b） |
| mathlib | `d33c49ca43873d3746194325da62640cc893c9d9`（`master`） |
| 工作工程 | `C:\\Users\\admin\\Desktop\\数译发布\\shuyi\\formal`（`lakefile.lean` 里 `require mathlib ... @ "master"`） |
| 检查方式 | 逐文件 `lake env lean <file>`（**不在 LSP 里 import 全量 Mathlib**，见 `workflow/PRODUCTION.md` 事故记录） |

## 已知限制

1. 47 条仍是试点，不是全量。A 批原文 §2.4–§5 的主体（Hitchin 模空间、谱曲线、本征膜）
   几乎全部落在 gap 卡里；B 批的主定理见 G06；D 批只有定理 7.1 的语句骨架。
2. `arithmetic-core`/`algebraic-core` 的卡只固化代数恒等式或群论骨架，几何前提没有形式化，
   引用时须连带 gap 卡一起看，不能当成「Hitchin 系统已形式化」。
3. 盲验回译目前是单一 reviewer（subagent），不是双盲；`verification.status` 只到
   `certified`，还没有 `reviewed`/`expert-checked` 档。
4. 本语料**不进 mathlib**，只发布原文已有陈述的重述（`rights: rewritten`）。

## 质检

```bash
python tools/lint_cards.py cards --strict      # 字段/枚举/lean 名存在性/sorry 一致性
python tools/build_index.py                     # 生成 index.jsonl
python tools/render_md.py                       # 生成 md/
python tools/check_lean.py --project <formal 工程路径> --run   # 真跑 Lean（需要 elan）
python tools/check_lean.py --project lean --run --compare-verification
                                                # CI 同款：真跑后与 verification.jsonl
                                                # 比对（忽略 checked_at），不一致 exit 1
```

CI：`.github/workflows/leanstmt.yml` 在 push 到 `main`/`master` 且改动 `datasets/leanstmt/`
时跑 `lake build` + 上面最后一条命令；闸门红了就是「卡改了但 verification 没重算」。

复现步骤与常见错误见 [`12_sandbox/docs/复现指南.md`](../../12_sandbox/docs/复现指南.md)
（2026-12-05；含 Windows `LEAN_PATH` 路线、`--require-pinned-mathlib` 版本漂移闸门）。
本机 `LEAN_PATH` 路线的 mathlib 检出若与钉死 rev 不同，`--compare-verification` 只报 `WARN`；
要断言「在钉死 rev 上验证」须加 `--require-pinned-mathlib`（不等 exit 1），或走 CI 的 `lake build`。

## 版本

- v0.1（2026-11-19）：试点 12 卡（10 certified + 2 gap）、Lean 快照入库、工具与规范落地。
- v0.2（2026-11-19）：加入 Witten 2008 批 14 卡（5 certified + 9 gap）；轨道改为 `W15`/`W08`。
- v0.3（2026-11-19）：加入 GNO 1977 批 13 卡（6 certified + 7 gap），新增轨道 `GNO77`；
  原文为 CERN 扫描件（无文字层），经 OCR 重排后按节/式号抽取；合计 39 卡（21 certified + 18 gap）。
- v0.4（2026-11-23）：加入 Frenkel–Witten 2008 批 1 张 gap 卡（定理 7.1 的奇偶判据骨架），
  新增轨道 `FW08`；合计 40 卡（21 certified + 19 gap）。
