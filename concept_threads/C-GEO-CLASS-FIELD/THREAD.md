# 非分歧类域论（特征标形式）：从 $\theta_K$ 到 $\Pic(X)$ 与秩一局部系统

## 0. 一句话
整体互反映射 $\theta_K$ 由局部 Frobenius 刻画；非分歧类域论断言非分歧 $\xi$ 与非分歧 $\rho$ 几乎双射，由 $\xi(\pi_v)=\rho(\Fr_v)$ 联系。函数域情形把它化为 $\Pic(X)$ 的特征标与 $X$ 上秩一局部系统的几乎双射。

## 1. 源与范围
- 源：`08_source_code/SY02-33_几何Langlands理论导论（陈麟）_中文译注校订版/源码/chapters/ch01.tex:9-79`。
- 9 条证据逐字 quote；覆盖 §1.1 非分歧特征标形式。
- **源文内部有错**：译注 E2 把数域/函数域的互反映射方向写反；本 thread 以正文 E9 与标准互反律为准，E2 仅作冲突记录。

## 2. 定义
- $K$ 整体域，$\A_K$ 阿代尔环，$C_K=K^\times\backslash\A_K^\times$，$\theta_K:C_K\to\Gal_{\overline K/K}^{\mathrm{ab}}$ 为整体互反映射。
- 对有限素位 $v$，$\pi_v$ 是 $K_v$ 的素元类（模 $\cO_v^\times$ 良定义）；$\Fr_v$ 是几何 Frobenius 的提升（模惯性群 $I_v$ 良定义）。$\theta_K(\pi_v)=\Fr_v$。
- $\xi:C_K\to\Qell^\times$ 非分歧：对所有有限 $v$，$\xi$ 在 $\cO_v^\times$ 上平凡。$\rho:\Gal_{\overline K/K}\to\Qell^\times$ 非分歧：对所有有限 $v$，$\rho$ 在 $I_v$ 上平凡。
- $\Pic(X)$ 是光滑完备曲线 $X/\mathbb F_q$ 的 Picard 群；$f_\sigma(v)=\Tr(\Fr_v,\sigma_{\bar v})$ 是局部系统 $\sigma$ 的迹函数。

## 3. 主定理与「几乎」的正确方向
**定理 1.1.1（E3）**：设 $\ell\ne\operatorname{char}(K)$。存在几乎双射
$$\{\text{非分歧 }\xi:C_K\to\Qell^\times\}\longleftrightarrow\{\text{非分歧 }\rho:\Gal_{\overline K/K}\to\Qell^\times\},$$
由 $\xi(\pi_v)=\rho(\Fr_v)$ 刻画；两侧非分歧分别指 $\xi|_{\cO_v^\times}=1$、$\rho|_{I_v}=1$。

**数域**：$\theta_K$ 是**满射**，$\ker\theta_K=D_K$（$C_K$ 的单位连通分支），故 $C_K/D_K\cong\Gal^{\mathrm{ab}}$。$\Qell^\times$ 完全不连通，取值于它的特征标在 $D_K$ 上平凡，检测不到 $D_K$，所以定理只能是「几乎」。

**函数域**：$\theta_K$ 是**单射、像稠密不满**；把 $\Gal^{\mathrm{ab}}$ 换成 Weil 群 $W_K^{\mathrm{ab}}$ 后，$C_K\cong W_K^{\mathrm{ab}}$ 才是同构。

> E2 的错误：译注写「数域只是单射、像稠密不满」，又说「取 $\pi_0$ 后核是单位分支」；有连通核就不可能是单射。以 E9 正文与标准互反律为准。

## 4. 函数域化约定理
- 自守侧（E4）：$C_K/\cO_K^\times\simeq\Pic(X)$，$\pi_v\mapsto\cO_X(v)$；非分歧 $\xi$ 对应 $\Pic(X)$ 的特征标。
- Galois 侧（E5）：$\pi_1(\Spec K)\to\pi_1(X)$，非分歧 $\rho$ 经此满射分解。
- 秩一表示（E6）：$\pi_1(X)$ 的秩一 $\Qell$ 表示 $\simeq$ $X$ 上秩一 $\ell$-进局部系统 $\sigma$。
- 几何形式（E7/E8，推论 1.1.2）：$\xi(\cO_X(v))=f_\sigma(v)=\Tr(\Fr_v,\sigma_{\bar v})$；这是重述，不是新定理。
- 注意 $\Pic(X)\cong\mathbb Z\oplus\Pic^0(X)(\mathbb F_q)$（有 $\mathbb F_q$-点时取次数 1 的截面）；非分歧特征标可带 Jacobian 部分，不能只按次数分类。

## 5. 常见误读
1. 把「几乎双射」当同构——错；数域有 $D_K$，函数域要 Weil 群。
2. 把 $\theta_K$ 在数域说成单射——错；数域是满射、$\ker=D_K$。
3. 把 $\Pic(X)$ 当 $\mathbb Z$——错；还有 $\Pic^0(X)(\mathbb F_q)$。
4. 把 $\Fr_v$ 当固定元素——错；只在模 $I_v$ 后良定义；$\rho$ 非分歧保证与提升无关。
5. 把几何形式当新定理——错；只是把 $\rho$ 换成局部系统后的重述。

## 6. 证据表
| 证据 | 源 | 页 | 关系 | 作用 |
|---|---|---|---|---|
| E1 | `ch01.tex:9-16` | [5] | definition | 整体互反映射 theta_K 与局部 Frobenius 的定义；pi_v 模 O_v^×、Fr_v 模 I_v 后良定义。 |
| E2 | `ch01.tex:18-21` | [5] | conflict | 源文译注把数域/函数域方向写反：它称数域‘单射、稠密不满’，又说取 pi_0 后核是单位分支，二者矛盾。此条只作为源文内部冲突记录，不作为任何任务的判定依据。 |
| E3 | `ch01.tex:23-33` | [5] | mechanism | 非分歧类域论的特征标形式（定理 1.1.1）：非分歧 xi 与非分歧 rho 几乎双射，由 xi(pi_v)=rho(Fr_v) 刻画；xi 在 O_v^× 平凡、rho 在 I_v 平凡，ell≠char(K)。 |
| E4 | `ch01.tex:37-46` | [5] | mechanism | 函数域情形：K^×\A_K^×/O_K^× ≅ Pic(X)，pi_v↦O_X(v)；非分歧自守特征标 = Pic(X) 的特征标。 |
| E5 | `ch01.tex:49-50` | [5] | mechanism | 非分歧 rho 经 pi_1(Spec K)→pi_1(X) 分解；这是非分歧条件在 Galois 一侧的几何化。 |
| E6 | `ch01.tex:52-64` | [6] | mechanism | 非分歧 rho 等价于 pi_1(X) 的秩一 Qell 表示，等价于 X 上秩一 l-进局部系统 sigma。 |
| E7 | `ch01.tex:66-70` | [6] | definition | 层–函数对应：f_F(y)=Tr(Fr_y,F_{bar y})；rho(Fr_v)=f_sigma(v)，把 xi(pi_v)=rho(Fr_v) 变为 xi(O_X(v))=f_sigma(v)。 |
| E8 | `ch01.tex:72-79` | [6] | application | 推论 1.1.2（几何形式）：{xi: Pic(X)→Qell^×} 与 {X 上秩一 l-进局部系统 sigma} 几乎双射，由 xi(O_X(v))=f_sigma(v) 刻画。 |
| E9 | `ch01.tex:34-35` | [5] | boundary | 源文正文确认‘对数域…互反映射的连通核’；这与 E2 的‘单射’矛盾。标准互反律：数域 theta_K 满射、ker=D_K=单位连通分支；函数域 theta_K 单射稠密不满，换 Weil 群后同构。 |

## 7. 任务
| 任务 | 类型 | 证据 | 要求 |
|---|---|---|---|
| T01 | state_theorem | E1 | 写出整体互反映射 theta_K 的定义域/值域、局部 Frobenius 元 Fr_v 的定义，并说明 theta_K(pi_v)=Fr_v 中两边分别模什么才良定义。 |
| T02 | explain_mechanism | E1,E9 | 解释为什么整体类域论称「几乎」同构：数域上 theta_K 的核/像是什么？为什么 Qell^× 值特征标检测不到连通核？ |
| T03 | state_theorem | E3 | 陈述定理 1.1.1，并分别写出 xi 与 rho「非分歧」的平凡性条件。 |
| T04 | proof_completion | E1,E3,E4,E5,E6 | 在函数域 K=F_q(X) 情形，把定理 1.1.1 的两侧分别化为 Pic(X) 的特征标与 pi_1(X) 的秩一表示，并写出中间的商映射。 |
| T05 | boundary | E3,E9 | 说明「几乎双射」在数域与函数域两种情形分别精确到什么程度；为什么不能把定理 1.1.1 直接写成同构。 |
| T06 | cross_source_synthesis | E3,E4,E5,E6,E7 | 把定理 1.1.1 在函数域情形写成一条链：非分歧 xi ↔ Pic(X) 的特征标 ↔ pi_1(X) 的秩一表示 ↔ X 上秩一局部系统 ↔ 迹函数，并指出每步用什么。 |
| T07 | explain_mechanism | E5,E6,E7 | 解释为什么「非分歧 rho」等价于「X 上秩一 l-进局部系统」，以及迹函数 f_sigma 如何把 Galois 侧局部 Frobenius 变成几何侧取值。 |
| T08 | error_detection | E3,E4,E9 | 下面三种说法错在哪里：(a)「定理 1.1.1 说 theta_K 是同构」；(b)「Pic(X) 就是 Z」；(c)「非分歧 rho 可以任意选 Fr_v 的提升，所以 xi(pi_v)=rho(Fr_v) 不 well-defined」。 |
| T09 | cross_source_synthesis | E4,E6,E7,E8 | 写出定理 1.1.1 的几何形式（推论 1.1.2），并说明它与原定理的差别只是把 rho 换成局部系统 sigma。 |

## 8. 质量与缺口
- 源文：`ch01.tex:9-79`；9 条证据逐行 quote；未做 PDF 逐页人工核。
- 公式：KaTeX 61 formulas 0 errors；`pdf_checked=false`、`human_reviewed=false`。
- B0 首读 12/30（THREAD.md 过简、定理/非分歧条件/推论未在正文展开）；本版已补全定义、定理、数域/函数域方向与推论。
- B2 首评 21/30、1 HF（数域方向写反）；本版已改为「数域满射、ker=D_K；函数域单射稠密」，并加 E8/E9。复评 pending。
- 发布门槛：B2≥28/30、0 HF；11 条已发布 thread 的 gate 仍全绿。
