# sy02-133 · Zhu《参数叠上的凝聚层》资料卡集

底本：Xinwen Zhu, *Coherent sheaves on the stack of Langlands parameters*, arXiv:2008.02998（2020），83 页；中译注本 `08_source_code/SY02-133_参数叠上的凝聚层（Xinwen Zhu）/`（85 页）。

本集共 **14 张 `concept` 卡**，覆盖 §2 表示空间（5）、§3 参数叠（4）、§4 凝聚层与猜想（5）的论证主线。每张卡对应该节一个编号结果（定义/命题/定理/猜想/例），不升格、不降格。

## 30 秒入口

1. 「参数空间是怎么造出来的」→ `concept/derived-representation-space`、`free-monoid-approximation`。
2. 「连续表示为什么难处理」→ `continuous-representation-space`、`bad-moduli-example`。
3. 「局部参数叠长什么样」→ `tame-parameter-stack`、`vanishing-cohomology-conjecture`。
4. 「核心猜想是什么」→ `coherent-sheaf-conjecture`、`categorical-llc-conjecture`。
5. 「已经证到哪一步」→ `generalized-lz-theorem`、`local-global-compatibility`。

## 轨道表

| track | 卡片 |
|---|---|
| `§2.1` 幺半群的导出范畴 | `derived-representation-space`、`free-monoid-approximation` |
| `§2.2` 导出表示空间 | `cotangent-complex` |
| `§2.4` 连续表示 | `continuous-representation-space`、`bad-moduli-example` |
| `§3.1` 局部参数叠 | `tame-parameter-stack` |
| `§3.2` 环面对偶 | `langlands-duality-tori` |
| `§3.3` 谱抛物诱导 | `vanishing-cohomology-conjecture` |
| `§3.4` 整体参数叠 | `global-parameter-stack` |
| `§4.3` 导出 Satake | `derived-satake-conjecture` |
| `§4.5` 猜想中的凝聚层 | `coherent-sheaf-conjecture` |
| `§4.6` 范畴化 LLC | `categorical-llc-conjecture` |
| `§4.7` 模簇上同调与局部-整体 | `generalized-lz-theorem`、`local-global-compatibility` |

## 口径

- **页码**：`pages` 取 arXiv 版 PDF 页序（第 1 页为标题页）；底本编号与 PDF 有 1 处偏移（底本例 2.50 = 译稿例 2.51），已在对应卡注明。
- **引文**：`quote` 为英文底本逐字文本，取自 arXiv LaTeX 源 `Xinwen_Zhu.tex`；由 `tools/make_cards.py` 在英文分片上机械校验存在性后写入。
- **锚点**：`anchor` 指向中译注本 `源码/sec/chunk-NN.tex` 的行号区间（`L起-L止`），可机械解析。
- **层级**：`theorems[].name/kind` 与底本编号一一对应；`proof.status` 为 `none`（定义/猜想/例）或 `cited`（证明在底本正文，本卡不复述）。
- **状态**：全部 `dev` + `rewritten`——译述改写，未做逐条外部核验。

## 文件

```
sy02-133/
  README.md            本文件
  SCHEMA.md            字段与本集补充口径
  cards/concepts/*.json
  index.jsonl          由 tools/make_cards.py 生成
  tools/make_cards.py  卡片源数据（唯一真源）
```

## 校验

```bash
python tools/card_spec_check.py --set sy02-133 --strict   # 要求 hard=0、warn=0
python datasets/sy02-133/tools/make_cards.py              # 重新生成卡片与 index.jsonl
```
