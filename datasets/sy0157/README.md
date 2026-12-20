# sy0157《BPS 态遇见广义上同调》资料卡

Dmitry Galakhov，*BPS States Meet Generalized Cohomology*（arXiv:2303.05538v3（2023-03-09，31 PDF 页，2 幅编号图））中文译注本的机器可读资料卡集。

- 对应译注工程：`08_source_code/SY01-57_BPS态遇见广义上同调/`
- 规模：**12 张** = 9 张概念卡 + 2 张推导卡 + 1 张例子卡。
- 范围：用等变广义上同调统一描述有效超对称箭图理论的 BPS 希尔伯特空间；由 BPS 瞬子/Berry 联络导出 CoHA、Hecke 升降算符与 BPS 代数关系。
- 页码：`sources[].pages` 为中文成品 PDF 页脚的**印刷页**（题名页后的阿拉伯页；物理 PDF 页 = 印刷页 + 1）。`anchor` 指向合稿后的 `源码/main.tex` 行号。
- 状态：全部为 `draft`。已通过仓库 `card_spec_check.py --strict` 的 schema/关联完整性校验（hard=0, warn=0），quote 已对英文原稿逐字核对；但**未经人类逐卡认证、也未作形式化证明**，不得当作 `reviewed` 证据。
- 权利：`rewritten`。正文为据原文重写的中文知识卡，公式沿用原文；原文权利归原作者，异议即撤。

## 轨道

| track | 主题 |
|---|---|
| A | 物理构造与 BPS 态计数 |
| B | 广义上同调、形式群与等变局部化 |
| C | CoHA、Hecke 修改与升降生成元 |

## 入口

- `index.jsonl`：按 id 排列的轻量索引（id/type/track/title/summary/pages/status/path）。
- `cards/concepts/*.json`：概念卡（定义、记号、≥3 条可核要点、公式、易错点、出处）。
- `cards/derivations/*.json`：推导卡（目标、出发点、逐步“做了什么/为什么”、结论、缺口）。
- `cards/examples/*.json`：例子卡（参数、可复算步骤、结果、独立核对）。

## 与项目级五件套的分工

工程根 `资料卡/` 下五件套（速览、概念、命题、条款索引、术语文献勘误）是给人读的索引；本目录是可被脚本逐张加载的 JSON 知识卡。两者同源但不互相替代。
