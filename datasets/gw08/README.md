# gw08 —— Gaiotto–Witten 2008 超对称边界条件（系统资料卡）

**底本**：D. Gaiotto, E. Witten, *Supersymmetric Boundary Conditions in N = 4 Super Yang–Mills Theory*, arXiv:0804.2902v2（2008-07-16），89 页；J. Stat. Phys. **135** (2009) 789。
**规模**：51 张概念卡 + 13 张推导卡 = **64 张**，覆盖印刷页 3–87（§1–§4 全部论证；(4.59) 与参考文献起点在 p.87）。
**关系**：本集是**阶段 2 系统卡**；同一篇的旧流水线 13 卡在 [`../ggl21/`](../ggl21/README.md)，两集并存、互不覆盖：ggl21 只做 9 概念 + 4 推导的骨架，本集按节补齐主对象、主定理、关键构造与主要猜想。

## 30 秒入口

1. 想知道「半 BPS 边界条件怎么分类」→ `cards/concepts/boundary-condition-triple.json`（三元组 (ρ,H,B)）与 `cards/concepts/half-bps-boundary-condition.json`。
2. 想知道「为什么 Dirichlet 型会多出真空模空间」→ `cards/concepts/dirichlet-vacuum-moduli.json`，再看 `cards/derivations/complex-orbit-identification.json`。
3. 想知道「Nahm 模空间到底长什么样」→ `cards/concepts/nahm-moduli-space.json` + `cards/concepts/slodowy-slice.json`。
4. 想知道「S-对偶在边界上怎么工作」→ `cards/concepts/s-duality-boundary.json`。
5. 想知道「§4 破坏洛伦兹不变的那套东西」→ `cards/concepts/selfdual-three-form.json` 与 `cards/concepts/symmetric-tensor-q.json`。

## 轨道表

| track | 主题 | 印刷页 | 概念卡 | 推导卡 |
|---|---|---|---|---|
| §1 | 引言：问题、类比、主要结果 | 3–4 | 2 | 0 |
| §2.1 | 半 BPS 边界条件的基本例子（OSp(4\|4)、B 算子、a-族） | 5–11 | 8 | 1 |
| §2.2 | 用规范群对合构造边界条件 | 12–15 | 4 | 1 |
| §2.3 | NS 系统耦合到边界物质（无穷维规范群、矩映射） | 16–22 | 4 | 1 |
| §2.4 | D5 系统与 Nahm 方程、Nahm 极点 | 23–26 | 2 | 1 |
| §2.5 | 组合构造与膜图像 | 26–29 | 2 | 0 |
| §2.6 | 域壁与折叠技巧 | 29–30 | 1 | 0 |
| §3.1 | Nahm 解空间的超凯勒商描述 | 30–32 | 2 | 1 |
| §3.2 | 复流形描述：共轭类、幂零锥、幂零轨道 | 33–39 | 5 | 1 |
| §3.3 | 带极点的解与 Slodowy 切片 | 40–43 | 2 | 1 |
| §3.4 | D3–D5 膜构造、跳跃条件、真空唯一性、展开 | 43–53 | 5 | 2 |
| §3.5 | 一般类型的极点与非增序 | 56–60 | 2 | 1 |
| §3.6 | 一般边界条件的真空模空间 | 62–63 | 1 | 0 |
| §3.7 | 含 $\vec Y_\infty$ 的形变 | 63–66 | 1 | 0 |
| §3.8 | S-对偶第一步 | 66–67 | 1 | 1 |
| §3.9 | Nahm 方程的其他模空间（李群、齐性空间、NS5） | 67–72 | 2 | 0 |
| §4.1 | 破坏洛伦兹不变的超对称与通量形变 D3–D5 | 72–74 | 2 | 0 |
| §4.2 | 旋转的 D3–NS5、自对偶三形式 | 76–80 | 2 | 1 |
| §4.3 | 一个例子：典范余各向同性膜 | 81–83 | 1 | 0 |
| §4.4 | 一般表述：零子空间、对称张量 q | 83–86 | 2 | 1 |

## 口径

- **页码**：`pages` 是**印刷页**（论文页脚号码），`pdf_pages = pages + 1`（底本 PDF 首页是 arXiv 封面），每个 source 都写 `page_note`。页文本在 `C:/Users/admin/Downloads/gw08_work/pages/pNNN.txt`，NNN = 印刷页。
- **quote**：英文逐字 12–200 字符，归一化（合并行尾断词、折叠空白、统一引号）后必须是所声明印刷页文本的子串；由 `tools/check_quotes.py` 机器校验。
- **anchor**：指向中译工程 `08_source_code/SY02-54_超对称边界条件（Gaiotto–Witten）/源码/chunks/ch-aN-MM.tex` 的**行号区间**，落在该页 `\ysrc{N}` 与下一 `\ysrc{N+1}` 之间。
- **theorems**：`kind` 与原文层级一致（theorem / proposition / lemma / claim）；`proof.status` 取 complete / sketch / cited / none，sketch 必带 `gap_note`；`source` 写原文式号或节号。
- **状态**：全部 `rights = rewritten`、`status = dev`（机器可读草稿，待人复核）；待复核项汇总在 [`NOTES.md`](NOTES.md)。
- 本集只做**卡片层**，不重复工程里的叙述体（导读、译者说明、页锚 PDF）；两边的对应关系见工程 `README.md`。

## 文件

```
datasets/gw08/
├── README.md            本文件
├── SCHEMA.md            本集补充口径（相对 04_playbook/23_资料卡制作规范_v1.md）
├── MAP.md               按 track 的卡片地图（tools/gen_map.py 生成）
├── NOTES.md             待复核清单（页码归属、术语、原文笔误、跨集关系）
├── index.jsonl          机器索引（tools/gen_index.py 生成）
├── CARD_BRIEF.md        写作说明（worker 用，保留作过程记录）
├── _plan.tsv            64 卡清单与页码（策划底稿）
├── cards/concepts/      51 张概念卡
├── cards/derivations/   13 张推导卡
└── tools/               check_quotes.py / check_anchors.py / gen_index.py / gen_map.py
```

## 校验

```bash
python tools/card_spec_check.py --set gw08 --strict   # 结构：hard=0 legacy=0 warn=0
python datasets/gw08/tools/check_quotes.py            # 引文：逐字命中
python datasets/gw08/tools/check_anchors.py           # 锚点：行号落在页界内
python datasets/gw08/tools/gen_index.py --check       # 索引与卡片一致
python datasets/gw08/tools/gen_map.py --check         # 地图与卡片一致
```
