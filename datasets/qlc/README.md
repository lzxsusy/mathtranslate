# qlc · 量子朗兰兹对应 资料卡

D. Gaitsgory《Quantum Langlands Correspondence》（未刊笔记，2007-11-13，11 页）的结构化资料卡。
底本与译本同批：中译注本 `08_source_code/SY02-71_量子朗兰兹对应（Gaitsgory）/`（19 页，含内容提要、译者说明与 6 条校勘）。
本集共 **10 张卡**（5 概念 + 4 猜想 + 1 校勘），按 A/B/C/D 四轨组织。

- 规范：[`SCHEMA.md`](SCHEMA.md)　索引：[`index.jsonl`](index.jsonl)
- 底本：11 页未刊笔记，印刷页 = PDF 页（1–11），无 arXiv 编号、无 DOI
- 引文核对台账：[`verification_quotes.txt`](verification_quotes.txt)（23 条引文，逐条机器命中并核对页码）

## 为什么这批卡值得做

这篇 11 页的笔记是「经典几何 Langlands → 量子几何 Langlands」的纲领性文献：它给出局部 2-等价
$\Psi^{c,-1/c}_{G\to\check G}$ 的公理刻画（两条刻画性质），把它沿曲线整体化得到猜想 4.2/4.5，
再特化到 $c=0/\infty$ 收回经典结果与 opers。它同时也是**猜想清单**，不是定理集——
所以卡片的正确用法是「知道哪些是猜想、猜想的精确形状、以及它在什么情形下已知」。

## 质量闸门（本集比通用规范多一道）

1. **逐字核对**：每条 `sources[].quote` 都去空白后在底本 PDF 文本层里逐字命中（连字 ﬁ/ﬂ 已展开），
   并反查命中位置所在页，必须与 `pages` 一致。23 条引文，23 条通过（脚本可复跑，见下）。
2. **不补底本没有的东西**：arXiv 编号、出版状态、卷期一律不写；底本没给的证明不补。
   这条是本集与同仓早期批次的重要差别——参考文献一节就曾因「替作者补 arXiv 号」而整节重写。
3. **猜想不冒充定理**：`conjecture` 卡的 `key_points` 必须写明它是猜想，以及原文给出的已知情形
   （例如猜想 3.2 在 $c$ 为无理数时已由 [Ga] 经 [BFS] 成立）。

复跑核对：

```bash
python - <<'PY'   # 需要 pymupdf 抽出的底本全文
# 见 08_source_code/SY02-71…/工程文件/work/ 下的抽取说明；逐条匹配 sources[].quote
PY
```

## 卡片一览

| 轨道 | id | 一句话 |
| --- | --- | --- |
| A | `concept/level-and-dual-level` | 水平 $c$ 与对偶水平 $1/c$：$c=0$ 是临界水平，全篇的「量子参数」就是它 |
| A | `concept/categories-acted-on-by-loop-group` | 研究对象是「被 $G((t))$ 在水平 $c$ 上作用的范畴」，及其沿 $G((t))$ 的张量积 |
| A | `concept/whittaker-category` | $\mathrm{Whit}(\mathcal{C})$：$(N((t)),\chi)$-等变对象，量子 GL 里「取 Whittaker」的那一半 |
| B | `concept/chiral-category` | 手性范畴：$E_2$-范畴的 D-模版本，局部 2-等价住在这里 |
| B | `concept/kazhdan-lusztig-category` | $\mathrm{KL}^c_G=(\widehat{\mathfrak{g}}_c\text{-mod})^{G[[t]]}$：取代 $\mathrm{Rep}(H)$ 的「圈对称性」 |
| B | `conjecture/local-whittaker-kl` | 猜想 3.2：$\mathrm{Whit}^c(\mathrm{Gr}_G)\simeq\mathrm{KL}^{1/c}_{\check G}$，无理 $c$ 已知 |
| B | `conjecture/quantum-langlands-2-functor` | 猜想 3.4：$\Psi^{c,-1/c}_{G\to\check G}$ 的两条刻画性质，及它实现的 $M^{c,-1/c}_{G\to\check G}$ |
| C | `conjecture/global-quantum-langlands` | 猜想 4.2/4.5 与分歧版 4.7–4.8：整体化的量子 Langlands |
| C | `conjecture/critical-level-global` | 猜想 6.2/6.4：$c=0$ 处收回几何 Langlands，分歧版看 $X-x$ 上的局部系统 |
| D | `correction/conjecture-4-7-missing-mod` | 校勘：猜想 4.7 末尾脱落的 `-mod`，依据是 (12)(13) 的用法 |

## 目录

```
SCHEMA.md                 本集规范（字段、sources、verification、四轨）
index.jsonl               轻量索引：id / type / track / title / summary / path
cards/concepts/           5 张概念卡
cards/conjectures/        4 张猜想卡
cards/corrections/        1 张校勘卡
verification_quotes.txt   23 条引文的命中记录（id / 节 / 页码 / 结论）
tools/build_index.py      重建 index.jsonl
```

## 核验状态

10 张卡全部 `status=draft`、`verification.status=source-only`：
即「与底本逐字一致、引文可机器命中页码」，但**不声称外部已核**——这是一篇未刊笔记，
它给出的多是猜想，公开权威渠道没有对应的逐字陈述可引。

版本：`v0.1`（2026-12-01，首建，10 卡）。
