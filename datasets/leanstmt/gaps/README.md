# 缺口台账（gap ledger）

形式化立项（`12_sandbox/docs/04_形式化立项_2026-11-27.md` §3）的硬约束：
**`axiom` / `opaque` 只允许出现在接口卡，且必须在本目录登记**。
本目录就是那条约束的落地物——没有登记的不透明声明，`tools/check_lean.py` 静态阶段直接报错。

## 文件

- `ledger.jsonl`：一行一条声明（UTF-8，字段见下）。
- 本说明。

## 一行一条的字段

| 字段 | 必填 | 说明 |
|---|---|---|
| `name` | 是 | 声明的**全名**（含 namespace），如 `Laumon906.Gaps.PicZero`；核对时按「文件 + 短名」匹配 |
| `kind` | 是 | `opaque` 或 `axiom` |
| `file` | 是 | 相对 `datasets/leanstmt/` 的路径，如 `lean/ShuyiFormal/Laumon906/Gaps.lean` |
| `card` | 是 | 引用它的卡片 id（`leanstmt/...`）；没有卡片引用就写 `null`，说明为什么允许它存在 |
| `why` | 是 | **为何缺**：Mathlib 里缺的是哪一层（不是「太难了」这类空话） |
| `suggested` | 是 | **建议签名**：将来换成真定义时，声明应该长什么样（Lean 伪代码即可） |
| `upstream` | 是 | **上游页码**：原文出处（论文 + 页 + 定理号） |

## 规矩

1. 新加 `axiom` / `opaque` → 同一提交里加一行；删掉声明就删行，台账不留幽灵。
2. 台账只记录**为什么现在写不出来**，不是「永久豁免」。它是车道 B 的待办清单：
   每换掉一条（`opaque` → 真 `def` / `structure`），就把对应行删掉并在工作日志记一笔。
3. `def X := PUnit` 这类占位**不进本台账**——它不是 `opaque`/`axiom`，而是明令禁止的新占位；
   `check_lean.py` 会打印它的处数（当前是历史债，只报数不拦）。
