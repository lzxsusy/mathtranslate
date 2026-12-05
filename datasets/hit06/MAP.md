# hit06 页→卡对照（MAP）

本表由 `python datasets/hit06/tools/gen_map.py` 从 `index.jsonl` 生成，**不要手改**。
印刷页 = 底本页脚号 = PDF 页号（偏移 0），与正文 `\ysrc{}` 一致。

## 按印刷页

| 印刷页 | 卡片 | 类型 | 标题 |
| --- | --- | --- | --- |
| 2 | `concept/higgs-bundle` | concept | Higgs 丛与 Hitchin 模空间 |
| 3 | `concept/degree-of-u` | concept | 线丛 U 的度数公式 |
| 3 | `concept/dual-abelian-variety` | concept | 对偶阿贝尔簇 A∨ |
| 3 | `concept/jacobian-self-duality` | concept | Jacobian 自对偶 |
| 3 | `concept/spectral-curve` | concept | 谱曲线 S⊂K |
| 3 | `concept/spectral-line-bundle` | concept | 谱曲线上的线丛 U 与 E=p_*U |
| 3 | `deriv/spectral-curve-exact-sequence` | derivation | 谱曲线正合列 (1) 的推导 |
| 4 | `concept/hitchin-fibration` | concept | Hitchin 纤维化与可积系统 |
| 4 | `concept/norm-map` | concept | 范数映射 Nm |
| 4 | `concept/prym-variety` | concept | Prym 簇 P(Y,X) |
| 4 | `deriv/prym-norm-map` | derivation | Norm 映射与 Prym 簇的构造 |
| 5 | `concept/sln-pgl-duality` | concept | SL(n) 与 PGL(n) 的对偶（Prym 版本） |
| 5 | `concept/symplectic-spectral-curve` | concept | Sp(2m) 的谱曲线与 Prym 描述 |
| 6 | `concept/so-spectral-curve` | concept | SO(2m+1) 的谱曲线 |
| 9 | `concept/so-duality-theorem` | concept | 定理 1：从辛丛重构正交丛 |
| 12 | `concept/thaddeus-correction` | concept | Thaddeus 指出的疏漏与「对偶而非相等」 |
| 13 | `deriv/sp-so-spectral-correspondence` | derivation | Sp(2m) 与 SO(2m+1) 谱对应的重建 |
| 14 | `concept/g2-three-form` | concept | G₂ 作为三形式稳定子 |
| 16 | `concept/g2-spectral-curve` | concept | G₂ 的谱曲线 |
| 17 | `concept/intermediate-curve` | concept | 中间曲线 C 与 W± |
| 18 | `concept/intersection-of-pryms` | concept | 两个 Prym 簇之交 P(S,C)− |
| 18 | `deriv/g2-two-coverings` | derivation | G₂ 的两条覆盖与 (19) 的推导 |
| 20 | `concept/g2-higgs-bundle-theorem` | concept | 定理 2：G₂ Higgs 丛的构造 |
| 24 | `concept/d6-action` | concept | D₆ 在 W 上的作用 |
| 25 | `concept/cameral-curve` | concept | Cameral 曲线 W |
| 25 | `deriv/cameral-quotient` | derivation | 由 cameral 曲线 W 的商得到 S 与 S∨ |
| 27 | `concept/special-kahler` | concept | 特殊 Kähler 结构与对偶等距猜想 |
| 28 | `concept/cubic-form` | concept | 自然三次形式与它的不变性 |
| 28 | `concept/fq-involution` | concept | 对合 (f,q)↦(f, f³/54−q) |
| 30 | `deriv/cubic-invariance` | derivation | 三次形式在对合下的不变性 |

## 按节

### §2

- `concept/degree-of-u`（concept，页 3）—— 线丛 U 的度数公式
- `concept/dual-abelian-variety`（concept，页 3）—— 对偶阿贝尔簇 A∨
- `concept/higgs-bundle`（concept，页 2）—— Higgs 丛与 Hitchin 模空间
- `concept/hitchin-fibration`（concept，页 4）—— Hitchin 纤维化与可积系统
- `concept/jacobian-self-duality`（concept，页 3）—— Jacobian 自对偶
- `concept/spectral-curve`（concept，页 3）—— 谱曲线 S⊂K
- `concept/spectral-line-bundle`（concept，页 3）—— 谱曲线上的线丛 U 与 E=p_*U

### §2.1

- `deriv/spectral-curve-exact-sequence`（derivation，页 3）—— 谱曲线正合列 (1) 的推导

### §2.2

- `concept/norm-map`（concept，页 4）—— 范数映射 Nm
- `concept/prym-variety`（concept，页 4）—— Prym 簇 P(Y,X)
- `concept/sln-pgl-duality`（concept，页 5）—— SL(n) 与 PGL(n) 的对偶（Prym 版本）
- `deriv/prym-norm-map`（derivation，页 4）—— Norm 映射与 Prym 簇的构造

### §3

- `concept/symplectic-spectral-curve`（concept，页 5）—— Sp(2m) 的谱曲线与 Prym 描述

### §4.1

- `concept/so-spectral-curve`（concept，页 6）—— SO(2m+1) 的谱曲线

### §4.2

- `concept/so-duality-theorem`（concept，页 9）—— 定理 1：从辛丛重构正交丛

### §4.3

- `concept/thaddeus-correction`（concept，页 12）—— Thaddeus 指出的疏漏与「对偶而非相等」
- `deriv/sp-so-spectral-correspondence`（derivation，页 13）—— Sp(2m) 与 SO(2m+1) 谱对应的重建

### §5.1

- `concept/g2-three-form`（concept，页 14）—— G₂ 作为三形式稳定子

### §5.3

- `concept/g2-spectral-curve`（concept，页 16）—— G₂ 的谱曲线

### §5.4

- `concept/intermediate-curve`（concept，页 17）—— 中间曲线 C 与 W±
- `deriv/g2-two-coverings`（derivation，页 18）—— G₂ 的两条覆盖与 (19) 的推导

### §5.5

- `concept/g2-higgs-bundle-theorem`（concept，页 20）—— 定理 2：G₂ Higgs 丛的构造

### §5.6

- `concept/intersection-of-pryms`（concept，页 18）—— 两个 Prym 簇之交 P(S,C)−

### §6.2–6.3

- `deriv/cameral-quotient`（derivation，页 25）—— 由 cameral 曲线 W 的商得到 S 与 S∨

### §6.2

- `concept/cameral-curve`（concept，页 25）—— Cameral 曲线 W

### §6.4

- `concept/d6-action`（concept，页 24）—— D₆ 在 W 上的作用

### §6.5

- `concept/cubic-form`（concept，页 28）—— 自然三次形式与它的不变性
- `concept/fq-involution`（concept，页 28）—— 对合 (f,q)↦(f, f³/54−q)
- `concept/special-kahler`（concept，页 27）—— 特殊 Kähler 结构与对偶等距猜想
- `deriv/cubic-invariance`（derivation，页 30）—— 三次形式在对合下的不变性
