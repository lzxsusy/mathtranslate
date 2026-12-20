# sy0158《更多 Arnold 的 N=2 超共形规范理论》资料卡

Michele Del Zotto，*More Arnold's N=2 superconformal gauge theories*（arXiv:1110.3826v2（2011-10-17，35 PDF 页，5 表））中文译注本的机器可读资料卡集。

- 对应译注工程：`08_source_code/SY01-58_更多Arnold的N2超共形规范理论/`
- 规模：**12 张** = 10 张概念卡 + 1 张推导卡 + 1 张例子卡。
- 范围：对 Arnold 双模态奇点表作 IIB 型几何工程：由二维 LG 理论计算模态、非完备性余维、穿墙群与周期 Y 系统，并在强耦合有限 BPS 室给出谱。
- 页码：`sources[].pages` 为中文成品 PDF 页脚的**印刷页**（题名页后的阿拉伯页；物理 PDF 页 = 印刷页 + 1）。`anchor` 指向合稿后的 `源码/main.tex` 行号。
- 状态：全部为 `draft`。已通过仓库 `card_spec_check.py --strict` 的 schema/关联完整性校验（hard=0, warn=0），quote 已对英文原稿逐字核对；但**未经人类逐卡认证、也未作形式化证明**，不得当作 `reviewed` 证据。
- 权利：`rewritten`。正文为据原文重写的中文知识卡，公式沿用原文；原文权利归原作者，异议即撤。

## 轨道

| track | 主题 |
|---|---|
| A | 奇点、几何工程与 RG/非完备性 |
| B | 穿墙、味荷与弱耦合约束 |
| C | 带势箭图与超势构造 |
| D | 有限 BPS 室、周期 Y 系统与例子 |

## 入口

- `index.jsonl`：按 id 排列的轻量索引（id/type/track/title/summary/pages/status/path）。
- `cards/concepts/*.json`：概念卡（定义、记号、≥3 条可核要点、公式、易错点、出处）。
- `cards/derivations/*.json`：推导卡（目标、出发点、逐步“做了什么/为什么”、结论、缺口）。
- `cards/examples/*.json`：例子卡（参数、可复算步骤、结果、独立核对）。

## 与项目级五件套的分工

工程根 `资料卡/` 下五件套（速览、概念、命题、条款索引、术语文献勘误）是给人读的索引；本目录是可被脚本逐张加载的 JSON 知识卡。两者同源但不互相替代。
