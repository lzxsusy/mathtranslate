# wit09 · 通读与核验笔记

## 0 底本与页码

| 项 | 值 |
|---|---|
| 中文题名 | Nahm 与 Bogomolny 方程及几何 Langlands |
| 英文题名 | Geometric Langlands and the Equations of Nahm and Bogomolny |
| 作者 | Edward Witten（CERN / IAS） |
| 出处 | arXiv:0905.4795v2 [hep-th]，2009-11-06；据 2009 年 4 月爱丁堡「Geometry and Physics: Atiyah 80」会议演讲 |
| 规模 | 37 页，§1–§3，6 幅图，45 条编号公式，26 条参考文献 |
| 分类 | 几何 Langlands / 拓扑场论 / 对偶 |
| 数据集前缀 | `wit09` |
| 交付 | `08_source_code/SY02-93_Nahm与Bogomolny方程及几何Langlands（Witten）/`，成品 38 页 |

印刷页 = PDF 页（本 PDF 无封面偏移，第 1 页就是印刷页 1）。中译注本 PDF 的页序不同：前置 10 页（扉页 1、扉页背面 1、目录 1、导读 3、译者说明 4）+ 正文 28 页，映射表见译注本 `README.md`。

## 1 一句话

Witten 用四维超 Yang-Mills 的扭化解释几何 Langlands：在 $W=S^2\times I$ 上，一边的 Hecke 修正模空间 $H^*(\bar N(\rho))$ 的**次数分级**恰好等于另一侧表示 $R^\vee$ 上**主 $\SL_2$ 的 Cartan 生成元 $t_3$** 的作用，而特征类的**下降程序**把这个对应的每一阶送过去；于是「主 $\SL_2$ 为何出现」这件看起来纯粹是表示论的事，被读成 Nahm 方程在正则 Nahm 极边界条件下的解的对称性。

## 2 与 ggl09 的口径差异

| | ggl09（旧流水线，14 张） | wit09（本集，36 张） |
|---|---|---|
| 卡片数 | 14（10 概念 + 4 推导） | 36（27 概念 + 9 推导） |
| track | A 字母轨 | 原文 `§1`–`§3.5`，19 个 track |
| 页码 | `[p,p]` 两元素数组，无 `pdf_pages` | 印刷页 1–37，`pdf_pages = pages`，逐卡 `page_note` |
| 引文 | `sources[].text`，无逐字校验 | 逐字英文 `quote`（12–200 字符、单行），`check_quotes.py` 机械校验 |
| 锚点 | `anchor` 形如 `A p.6`，不可机械解析 | 中译注本 `源码/chunks/ch-0N.tex:L起-L止`，页界可跨文件 |
| 记号 | $bA$/$bB$、正体 $N(\rho)$ | $\wh A$/$\wh B$、$\mathcal{N}(\rho)$（照底本字形） |
| 定理/证明 | 无 proof 分级 | derivation 卡的 `steps[].why` + `gaps` 必填 |
| 状态 | 部分 `draft` | 全部 `status: dev`、`rights: rewritten` |

**同题重叠卡对照**（旧集 14 张全部可在新集找到对应，全部重写而非改名）：

| ggl09 | wit09 |
|---|---|
| `ggl09/concept/bb-dual-of-xi` | `wit09/concept/dual-classes-formula` + `wit09/deriv/dual-class-formula` |
| `ggl09/concept/bogomolny-singularity` | `wit09/concept/bogomolny-singularity` |
| `ggl09/concept/dual-quadratic-forms` | `wit09/concept/dual-quadratic-forms` |
| `ggl09/concept/nahm-equations-bb` | `wit09/concept/nahm-equations` + `wit09/deriv/bb-equations-to-nahm` |
| `ggl09/concept/nahm-pole-boundary` | `wit09/concept/regular-nahm-pole` + `wit09/deriv/nahm-pole-principal-sl2` |
| `ggl09/concept/physical-states-ba-bb` | 拆成 `physical-states-ba`、`physical-states-bb`、`ghost-number` 三张 |
| `ggl09/concept/principal-sl2-and-degrees` | `wit09/concept/principal-sl2` + `wit09/deriv/degree-grading-to-t3` |
| `ggl09/concept/quadric-z2-theory` | 并入 `wit09/concept/three-dimensional-construction` |
| `ggl09/concept/thooft-operator-hecke` | `wit09/concept/thooft-part-of-state` + `wit09/concept/hecke-modification` |
| `ggl09/concept/universal-characteristic-classes` | `wit09/concept/characteristic-classes` + `wit09/concept/descent-procedure` |
| `ggl09/deriv/bb-equations-to-nahm` | `wit09/deriv/bb-equations-to-nahm`（重写：补 $A=0$ 与只依赖 $y$ 的假设说明） |
| `ggl09/deriv/descent-to-xi` | `wit09/deriv/descent-from-donaldson` |
| `ggl09/deriv/dual-formula-218` | `wit09/deriv/dual-class-formula` |
| `ggl09/deriv/kronheimer-uniqueness-gluing` | `wit09/deriv/half-line-gluing` |

旧集 `notes.md` 里登记过的勘误（$bA$/$bB$ 丢了帽子、正体 $N(\rho)$ 应为花体、式 (2.15) 左端漏 $\vee$）在本集重建时逐条复核，处理方式见下一节。**`datasets/ggl09/` 本身保持原样，未做任何改动**；本集 `README.md` 指向 ggl09，旧集文件一个字节未动。

## 3 底本笔误与可疑之处

| 位置 | 原文 | 处理 |
|---|---|---|
| 印 3，脚注 2 | `phenonomenon` | 按 phenomenon 理解，不另注（Q-04） |
| 印 4 | 说 $P_i(F)$ 取值于 $H^{2i}(\MM)$、属 $H^{2i}(\MM\times C)$，紧接着又写 $v_i\in H^{2d_i}(\MM)$、$x_i\in H^{2d_i-2}(\MM)$ | 照录字形，加译者注指出按次数应为 $2d_i$（Q-03） |
| 印 5 | 把 rank $N$ 的 $\CP^{N-1}$ 写作 $\bar\NN(\rho)$（此处 $R^\vee$ 为 minuscule，二者相同） | 照录；`schubert-cell` 卡的 pitfalls 里说明（Q-02） |
| 印 20 | 「a nonzero integral can arises only if」 | 按 can arise 翻译（Q-19） |
| 印 21 | 式 (2.15) 左端印作 $P_i^{(2)}$，漏 $\vee$；它显式是 (2.9) 的对偶（$F\to\star F$） | 译文写 $P^{\vee(2)}_i$，加译者注（Q-18） |
| 印 23，脚注 7 | 把 Wilson 拼作 `Wlson` | 按 Wilson 理解（Q-22） |
| 印 24 | 「this is no $\Spin'(4)$ invariant on the right hand side」应为 there is no | 按正确语法理解（Q-24） |
| 印 25 | 「has a obvious $SO(4)\times SO(2)$ subgroup」应为 an obvious | 按正确语法翻译（Q-23） |
| 印 28 | 「$\mathcal{N}=4$ super-Yang Mills theory」缺连字符 | 按正确拼法理解（Q-27） |
| 印 36 | 参考文献 [2] 的 arXiv 号写作 `arXiv:0802:0999`（冒号应为斜杠） | 照录英文原题，不改正（Q-34） |

记号层面的不一致（非笔误，一律照录并在术语表登记）：$\NN(\rho)$ 与 $\bar\NN(\rho)$ 混用（Q-02）；$\mathcal{S}$ 与 $S$ 字形不同而 2.12 起混用（Q-21）；十维联络 $\wh A$ 与 $\wh A$-模型同名（Q-26）；$n_{\mathfrak g}$ 的下标是 fraktur g，抽文作 `ng` 易误读为整数 $n$（Q-17）。

## 4 待人类复核

以下两处已给译者注，但解释的**正确性**仍需人核：

1. **Q-12（印 14）**：$\sigma^\vee$ 的鬼数为 2，$\Spin(2)$ 生成元又写成 $2(X_1\partial/\partial X_2-X_2\partial/\partial X_1)$。译者注把两个「2」分别归因于荷的归一与 $\SO(2)\to\Spin(2)$ 的二重覆盖。这是常见约定（$\sigma$ 荷 2 使 $\sigma$ 的鬼数为 2），但原文未说明，若作者本意是同一个 2，注文需改。
2. **Q-20（印 20）**：原文用「Coulomb 定律」说明外荷电场按 $1/r^2$ 衰减。译者注判定为三维（$w\in W=S^2\times I$，$\mathcal S$ 为绕它的二维球面），理由是式 (2.17) 的系数只有按三维才配平。若读者认为该处应按四维理解，此注需重写。

另有两条不属笔误但值得留意：§1.3 的 $h=\mathrm{diag}(N-1,N-3,\dots,-(N-1))$（Q-01，矩阵写法未说明作用在哪个表示上）；§3.3 的 $\CP^1$ 族「只带 $\Z_2$ 分级」的论证（原文把稳定子 $\{\pm1\}$ 与 $\Z_2$ 分级的关系放在两处，`q2-torsion-normalization` 卡把两处串起来叙述，串法是否妥当请人核）。

## 5 复现

```bash
cd C:/Users/admin/Desktop/数译发布/gitee_shuyi
python datasets/wit09/tools/_gen_concepts_a.py
python datasets/wit09/tools/_gen_concepts_b.py
python datasets/wit09/tools/_gen_concepts_c.py
python datasets/wit09/tools/_gen_derivs.py
python datasets/wit09/tools/gen_index.py
python datasets/wit09/tools/gen_map.py
python tools/card_spec_check.py --set wit09 --strict
python datasets/wit09/tools/check_quotes.py --pdf-text "08_source_code/SY02-93_Nahm与Bogomolny方程及几何Langlands（Witten）/工程文件/work/底本_full.txt"
```

当前结果：`cards=36 hard_cards=0 warn_cards=0 strict=True`；`check_quotes.py` 报 `checked 38 sources, failures=0`；`gen_index.py --check` 通过。
