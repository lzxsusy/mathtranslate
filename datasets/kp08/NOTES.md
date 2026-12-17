# kp08 · 待复核清单与口径说明（v1.1，2026-12-17 复校）

本集 30 张卡全部 `status: dev`：内容是对底本的译述与改写，**尚未逐条做外部核验（E1/E2）**。
下面按「选号 / 查重 / 与 ggl19 的口径差异 / 待复核点 / 校验记录」五节写。

2026-12-17 随 SY02-57 译注本 v1.1 复校，已同步修正卡片中由旧译注带出的直接错误：把「极大维数」误说成「支撑流形实维数 = M_H 实维数的一半」、把 *cocharacter lattice* 误译成「上特征格」、`超 Kähler` 与规范译名「超凯勒」混写、把底本 §5 的 $\partial$-闭/$\partial$-联络写成 $\bar\partial$，以及关于 $K^{1/2}$ 修正、oper 题注和 $t=0$ 时「只剩 Wilson 型算子」的过度表述。卡数、schema 与 35 条 sources 的页码/引文均未改变；修订清单与复验结果见文末。

## 一、选号理由（SY02-57）

- `03_translations_meta/` 与 `08_source_code/` 两边同时空闲的号是 **SY02-55 … SY02-60**；`SY02-54` 已被 Gaiotto–Witten《超对称边界条件》占用（只在 `08_source_code/`），`SY02-61/62` 也已占用。
- 取 **SY02-57** 而不是 55/56：任务交办时另一窗口正在推 Gaiotto–Witten 工程，55/56 紧邻 SY02-54，最可能被它顺号占掉；57 留出一格缓冲，rebase 撞号风险最低。若将来 55/56 被占，本工程号不受影响。
- 工程目录：`08_source_code/SY02-57_量子几何朗兰兹对偶（Kapustin）/`；资料集：`datasets/kp08/`（集名取「Kapustin 2008」，与编号解耦，便于引用）。

## 二、查重结论

- **同一篇论文已有旧资料集** `datasets/ggl19/`：12 张卡（8 概念 + 4 推导），旧 GGL 流水线 schema（`track` A–E、`sources[].text` ∈ A–D、`anchor` 形如 `A p.3`、无 proof 分级），`status=dev`，另带 `notes.md`（235 行通读笔记）、`excerpts.md`、`errata.tsv`、`XREF.md`、`trace.md`、`workflow.md`、`train.jsonl`。
- **全仓没有这篇的中文译本**：在 `03_translations_meta/`、`08_source_code/`、`05_seminar_witten/文献库_索引_全量253篇.csv` 中用 arXiv 号 `0811.3264` 与标题全文检索，只命中参考文献与旧资料集；`SY02-37` 是 2006 年 Kapustin–Witten 大文（hep-th/0606241），不是本篇。
- 因此本次是**新译 + 新集**，不覆盖 ggl19。两集 README 互链。

## 三、与 ggl19 的口径差异

| 项 | ggl19 | kp08 |
|---|---|---|
| 卡数 | 12（8+4） | 30（23+7） |
| track | A–E 字母轨 | 原文 `§1`–`§6.3` |
| 页码 | PDF 页，封面记 p1 | 印刷页，封面记 0；`pdf_pages = pages + 1` |
| 引文 | `sources[].text` 为 A–D 型摘录 | 逐字英文 `quote`（12–200 字符）+ `page_note` |
| 锚点 | `A p.3` 式 | 中译 chunk 行号 `L起-L止`，受 `\ysrc` 页界约束 |
| 定理 | 无 proof 分级 | `proof.status` + `steps` + `gap_note` |
| 覆盖 | 8 个概念点、4 条推导 | §1–§6.3 全线：含 §6.1 线算子、§6.2 四元组、§6.3 eq(8) |
| 角色 | 旧流水线产物，保留原样 | 阶段 2 的 v1.0 系统卡，作为后续引用底本 |

旧卡 `notes.md` 的九条主命题 S1–S9 与本集的对应：

| 旧命题 | 本集卡片 |
|---|---|
| S1 MO ⇒ 两个 Hitchin 模空间 A-膜等价，改写为平坦联络模空间 B-膜 | `quantum-geometric-langlands`、`montonen-olive-duality`、`distinguished-coisotropic-brane` |
| S2 `^Lq = -1/(n_g q)` | `lacing-number-ng` + `quantum-geometric-langlands` |
| S3 GL 扭化 `Q_t`、`t ↦ t|τ|/τ`、经典 GL 为 `θ=0,t=i` | `gl-twisted-theory`、`twist-parameter-tau`、`kp08/deriv/mo-parameter-map` |
| S4 eq(6) `^Lτ = -1/(n_g τ)` | `kp08/deriv/mo-parameter-map`、`kp08/deriv/reduction-to-hitchin` |
| S5 d.c. 膜 `F = Im τ ω_K`、`Im τ = 1/ħ` | `distinguished-coisotropic-brane`、`boundary-observables-quantization`、`kp08/deriv/dc-brane-boundary-algebra` |
| S6 极大维数余各向同性膜 ⇒ 非交换 B-膜、导出 Morita | `azumaya-algebra`、`derived-morita-equivalence` |
| S7 扭化余切丛量子化 ⇒ `q = -i Im τ` | `twisted-cotangent-bundle`、`prequantum-k-half`、`kp08/deriv/quantize-twisted-cotangent` |
| S8 `t=0` 无 't Hooft 线算子 | `line-operators-t-zero`、`kp08/deriv/no-t-hooft-line-operator` |
| S9 分歧 QGL、eq(8)、`Im ^Lτ = 1/(n_g Im τ)` | `surface-operators`、`parabolic-higgs-moduli`、`ramified-qgl`、`kp08/deriv/ramified-surface-operator-map` |

## 四、待复核点

编号沿用旧 `ggl19/notes.md` §6 的「不懂的地方」，并把这次写卡时新冒出的问题排在后面。每一条都已在相应卡的 `gap_note` / `pitfalls` / `provenance_note` 里留痕，这里只做索引。

1. **仿射丛 ↔ $H^1(\Omega^1)$ 的 Čech 翻译**：底本 §5 用粘接 1-形式 $\alpha_{U,\tilde U}$ 定义仿射丛，与层上同调的等价未逐项验。见 `twisted-cotangent-bundle` 的 `pitfalls`。
2. **$K^{1/2}$ 修正的必然性**：原文说取 $K^{1/2}$ 是为保证扭化微分算子代数同构于其反代数（平凡 $L$ 时离散对称 $p\mapsto -p$ 的要求），并假定无更高阶修正；未独立证明其必然性。见 `prequantum-k-half`、`kp08/deriv/quantize-twisted-cotangent`。
3. **$K^{1/2} = L_0^{-h^\vee}$ 未从典范丛直接算**：这是引用的标准事实，译者未复算。见上两卡。
4. **d.c. 膜确是 A-膜**：只依赖标准事实，未逐项验证 $(\omega_I^{-1}F)^2=-1$。见 `distinguished-coisotropic-brane`。
5. **极大维数条件的含义**：[10] 的定理本身只引用、未重证。本文的 d.c. 膜线丛取在整个 $\MH(G,C)$ 上，故支撑流形就是全流形，实维数达到余各向同性支撑流形可能的最大值（不是实维数取半；取半的是 Lagrange 子流形）。见 `azumaya-algebra`、`distinguished-coisotropic-brane`。
6. **$\mathrm{Re}\,\tau = n \in \mathbb{Z}$ 时的同构理由**：§6.3 只给结论，未说明 $\omega_I$ 与 $B$ 的周期如何对齐。见 `parabolic-higgs-moduli`、`kp08/deriv/ramified-surface-operator-map`。
7. **高秩 $U(r)$ d.c. 膜的可解性只有必要条件**：原文说「预期存在」，未构造。见 `azumaya-algebra`。
8. **§6.1「无 Wilson 型」只有一句话**：本文对该断言的论证极简，卡片按原文口径表述为「只剩从四维下降得到的算子」。见 `line-operators-t-zero`。
9. **$t \mapsto t|\tau|/\tau$ 未回查 Kapustin–Witten 2006**：本文只援引 [12]，未重新推导；$|\tau|$ 使映射非全纯。见 `kp08/deriv/mo-parameter-map`。
10. **分歧情形 $c_1(L_\hbar)$ 的全纯性是解读**：§6.3 由 $c_1$ 的分解反读 $q$，这一步是译者的解读而非原文推导。见 `ramified-qgl`、`kp08/deriv/quantize-twisted-cotangent`。
11. **「导出 Morita 等价」的精确含义未究**：本文用这个词，但未说明是 dg-范畴等价还是双模给出的等价；「预期由乘积空间上的对象给出」是猜测。见 `derived-morita-equivalence`。
12. **$n_g$ 的取值与互反律**：取值由 Dynkin 图分类直接得出（单边型 $A,D,E$ 为 $1$，含二重边的 $B,C,F_4$ 为 $2$，含三重边的 $G_2$ 为 $3$）。本文只按最大边重数定义，未给互反律在两个方向一致的证明；卡片只作说明，不冒充本文的证明。见 `lacing-number-ng`。
13. **Fock–Goncharov 关系作者自承不懂**：§1 说与 [5] 的精确关系 "we do not understand the precise relationship"，译文与卡片都原样保留这一保留态度。见 `quantum-geometric-langlands` 的 `pitfalls`。
14. **两处页码边界靠「就近」放置**：§1 末的扭化 D-模定义段原在印刷页 1 末尾、跨到页 2，中译为整段放在 `\ysrc{1}` 内，`\ysrc{2}` 移到「按照 QGL」段前；因此该卡 anchor 取 `ch-a1-01.tex:L23-L23`。若将来重排该段，需同步 anchor。

## 五、校验记录

### 2026-11-30（v1.0）

- `python tools/card_spec_check.py --set kp08 --strict` → **cards=30, hard=0, warn=0, legacy=0**。
- `python datasets/kp08/tools/check_quotes.py --pdf-text <底本 full.txt>` → **checked 35 sources, failures=0**（quote 全部命中所声明印刷页；anchor 全部落在对应 `\ysrc` 页界内）。
- `gen_index.py --check` / `gen_map.py --check` → 与卡片一致（30 张）。
- 中译本 `xelatex` 三遍：20 页，0 Overfull，无 LaTeX Warning；`deliverable/SY02-57_量子几何朗兰兹对偶_译注本.pdf` 已入库。

### 2026-12-17（v1.1 复校）

- 底本重新核对：arXiv:0811.3264v1 e-print 为 gzip 单文件，解包得 `mflat.tex`（1021 行，SHA-256 `cbdad098b14ce77bab4aa52f454b44c34c89af1a04f16a49fdf3d791bbb84af8`）；arXiv PDF 18 页（SHA-256 `16bbf3696533758d4d3d3c59a80e958ddcd173e8491e26cc54dc60d2490a1d10`）。源文件与 PDF 只在本地对校，不入仓。
- `python tools/card_spec_check.py --set kp08 --strict` → **cards=30, hard=0, warn=0, strict=True**。
- `python datasets/kp08/tools/check_quotes.py --pdf-text <底本 full.txt> --verbose` → **checked 35 sources, failures=0**（quote 与 anchor 双校验；chunk 行号在复校中保持不变）。
- `gen_index.py --check` / `gen_map.py --check` → 与卡片一致（30 张）；修正后重新生成 `index.jsonl`、`MAP.md`。
- 同步修订 13 张卡与生成物、本说明：统一「超凯勒」「余特征标格」「特征标格」「$\partial$-闭/$\partial$-联络」；改正 d.c. 膜「极大维数」与 $\Re\tau=n$ 情形的表述，改正 $K^{1/2}$ 的原文理据，改正 $t=0$ 时把下降程序线算子误称为 Wilson 型算子的表述，并明确 Wilson 线算子的联络只要求在差一个规范变换意义下 BRST 不变。
- 中译本 v1.1 用 XeLaTeX 编译三遍：**20 页；0 error、0 Overfull hbox/vbox、0 Missing character、0 undefined**（详见工程 `工程文件/校对记录_v1.1.md` 与 `reports/编译报告.md`）。

## 六、留给人类拍板的点

1. ggl19 的 12 张旧卡是否要在将来某次任务里整体升级到 v1.0（本集**未动**它们，只在 `ggl19/README.md` 末尾加了一行指向 kp08）。
2. 站点索引（`site/`）的卡片计数由 daily 任务重建；本集是否需要在下一轮 daily 里单独登记，按仓库惯例由站点脚本自动扫描，未手改。
