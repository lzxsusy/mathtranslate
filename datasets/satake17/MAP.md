# satake17 · 骨架图（MAP）

一图看完全部 38 张卡的位置、依赖与读法。页码 = 底本印刷页（= PDF 页）。

```
                        ┌─────────────────────────── O 总览与主定理 ───────────────────────────┐
                        │ geometric-satake (p1–2) ── langlands-dual-group (p1–2)               │
                        │        │                        │                                    │
                        │        └──> satake-category (p28–29) <── convolution (p28–30)         │
                        │ correction: su-n-complexification (p1)                               │
                        └──────────────────────────────────────────────────────────────────────┘
                                              │  主定理说：Sat_G ≃ Rep(G∨)
        ┌─────────────────────────────────────┴──────────────────────────────────────┐
        │                                                                             │
   ┌──── A 经典 Satake / Bruhat–Tits 树 ────┐            ┌──── B 仿射 Grassmann 簇 ────┐
   │ bruhat-tits-tree (p2–4)                │            │ affine-grassmannian (p5–7)   │
   │   └── lattice-in-k2 (p3–4)             │            │   ├── uniformization (p5–6)  │
   │   └── hecke-operator (p4–5) [经典版]   │            │   ├── ind-projective (p6–7)  │
   │ correction: uniformizer-p (p3)         │            │   └── schubert-cell (p8–12)  │
   └────────────────────────────────────────┘            │   └── bd-grassmannian(p29–30)
                                                         │ correction: x2 / gr-mu      │
                                                         └──────────────────────────────┘
                                                                     │ 几何输入
        ┌────────────────────────────────────────────────────────────┴────────────┐
        │                                                                          │
   ┌──── C 反常层 / 导出范畴 / 分解定理 ────┐          ┌──── D Tannakian 重构 ────┐
   │ perverse-sheaf (p13–19)                │          │ tannakian-category (p20–21)│
   │   ├── intersection-cohomology (p14–19) │          │   ├── algebraic-envelope(p26)
   │   └── t-structure (p17–19)             │          │   └── reductive-iff-      │
   │ decomposition-theorem (p23–24)         │          │        semisimple (p27)   │
   │   ├── semismall (p24)                  │          │ deriv: tannaka-recover-g  │
   │   └── springer-resolution (p25)        │          │        (p32–34)           │
   │ correction: intersection-homology-     │          └───────────────────────────┘
   │        indices (p15)                   │                     │ 认出 G∨ 的引擎
   └────────────────────────────────────────┘                     │
                        │ 张量结构                                  │
        ┌───────────────┴───────────────┐                          │
   ┌──── E 卷积与对称幺半 ────┐    ┌──── F 证明与 Mirković–Vilonen ────┐
   │ convolution (p28–30)      │    │ satake-semisimple (p32–33) deriv  │
   │   ├── factorization-space │    │ mirkovic-vilonen (p34)            │
   │   │        (p30–31)       │    │   ├── iwasawa-stratification(p34) │
   │   ├── ula (p31)           │    │   └── mv-homology (p34) deriv     │
   │   └── fusion-product(p31–32)│   └───────────────────────────────────┘
   └───────────────────────────┘                    │
                                                    │ 几何 Langlands / 物理
                                          ┌─────────┴───────── G 物理与导出 Satake ─┐
                                          │ hecke-correspondence (p35)              │
                                          │ wilson-line (p35)                       │
                                          │ equivariant-cohomology (p37)            │
                                          │ derived-satake (p37–38)                 │
                                          └─────────────────────────────────────────┘
```

## 逐三角色表

| 轨道 | 卡数 | 在论证里干什么 | 对应底本 |
|---|---|---|---|
| O 总览与主定理 | 4 | 给出定理的陈述、对偶群是什么、Satake 范畴是什么；一张勘误卡纠正开篇例子 | §1、§10–§12 入口 |
| A 经典 Satake 与 Bruhat–Tits 树 | 4 | 用 $K^2$ 的格、树、Hecke 算子讲清「交换性」的经典原型 | §2 |
| B 仿射 Grassmann 簇 | 7 | 把 $G(K)/G(\mathcal O_K)$ 的几何（胞腔、维数、闭包、投影）备齐 | §3–§4、§10 |
| C 反常层与分解定理 | 7 | 提供几何 Satake 的全部层论工具：反常层、$t$-结构、IC、分解、半小、Springer | §5–§6、§8 |
| D Tannakian 重构 | 4 | 从张量范畴 + 纤维函子把 $G^\vee$ 变出来；含「约化 ⇔ 半单」的收尾 | §7、§9、§12 |
| E 卷积与对称幺半 | 4 | 定义 $\star$，再用分解空间 + 融合积证明它对称 | §10–§11 |
| F 证明与 Mirković–Vilonen | 4 | 半单性、岩泽分层、$H^\bullet_c(S_\nu;IC_\mu)$ 的集中与分支计数 | §12 |
| G 物理与导出 Satake | 4 | Hecke 对应、Wilson 线、等变上同调与库仑分支、Bezrukavnikov–Finkelberg | §13 |

## 四条承重墙（读完应能自己复述）

1. **半单性**：$\mathrm{Sat}_G$ 的每个对象都是 $IC_\mu$ 的直和 —— 靠 $Gr_\mu$ 单连通（引理 12.2）与 $\mathrm{Ext}^1$ 消没。
2. **张量性**：$\omega=H^\bullet(Gr_G;-)$ 可加、正合、忠实 —— 忠实性靠分解定理（$IC(\mathbb P^n)$ 是 $f_*IC(X)$ 的直和项）。
3. **对称性**：$\star$ 结合但不同构交换；用分解空间上的融合积（定理 11.6）把它做成对称幺半。
4. **认出对偶群**：$\widetilde G=\mathrm{Aut}^\otimes(\omega)$ 代数、连通、约化；Borel–环面塔给出 $\widetilde T\cong T^\vee$；MV 定理定最高权，于是 $\widetilde G\cong G^\vee$。

## 三条读法

- **10 分钟版**：`geometric-satake` → `langlands-dual-group` → `satake-category` → `perverse-sheaf` → `convolution`。
- **证明线**：`affine-grassmannian` → `schubert-cell` → `perverse-sheaf` → `intersection-cohomology` → `decomposition-theorem` → `satake-semisimple` → `tannakian-category` → `tannaka-recover-g` → `mirkovic-vilonen` → `iwasawa-stratification` → `mv-homology`。
- **交换性专线**：`convolution` → `factorization-space` → `ula` → `fusion-product` → `hecke-correspondence` → `derived-satake`。

## 与同系列其它包的关系

- `datasets/glc/`（Ben-Zvi M390C《几何 Langlands》）讲的是「几何 Langlands 整体图景」，本包是它的**局部几何引擎**：glc 的第 26–31 讲只给了 Satake 的轮廓，细节与证明在这里。
- `08_source_code/SY02-17_...`（朱歆文，95 页）是同一主题的**严谨版**，默认读者熟悉反常层；本包（38 页）是它前面的**坡度**。
- 勘误卡 5 张对应底本 5 处会真的误导读者的排印问题；其余 68 处只登记在 `资料卡/04-术语文献勘误.md`，不单独成卡。
