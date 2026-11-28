# front 组 nLab 新卡清单

范围：卷首/卷末导言（原书 p8–23、24–25、26–37、40–43、206–213、310–323、458–463）。
本次新增 **2 张**卡，均放在 `C:/Users/admin/Downloads/无穷范畴参考资料/cards/`，用 `tools/nlab_card.py new` 预填后人工补写中文；已跑 `tools/nlab_card.py check --strict`，**本组两张卡 error 0 / todo 0**（剩余 TODO 属 descent、groupoid-object、perfect-complex，非本组任务）。**未跑 `index`，未 push**。

| slug | 术语（冻结表） | 用在哪一节 | nLab 链接 |
|---|---|---|---|
| `ind-object` | ind-完备化（TERMINOLOGY.md:61） | 第 1 章 §7.2「ind-完备化这一操作」；第二部导言 §2.1（IndCoh(X)=Coh(X) 的 ind-完备化）；前言 §2.3（$\IndCoh(Z)$ 的定义括注「其含义见第 1 章第 7.2 节」） | https://ncatlab.org/nlab/show/ind-object |
| `de-rham-space` | de Rham 预栈（TERMINOLOGY.md:164） | 前言 §1.4（inf-概形段落脚注：概形的 de Rham 预栈是 inf-概形，其上 Ind-凝聚层＝晶体/D-模）；第二部导言 §1.5(b)（$\Upsilon_{X_{\mathrm{dR}}}$ 总为等价）；第二部导言 §1.4（inf-概形包含概形的 de Rham 预栈） | https://ncatlab.org/nlab/show/de+Rham+space |

## 卡片要点（摘要）

### 1. `ind-object.json`

- id `nlab/concept/ind-object`；title_zh「ind-对象」；status `reviewed`；rights `rewritten`。
- definition_zh：形式滤过余极限 + 自由余完备化中的闭包（≥20 汉字，自写）。
- key_points 4 条：ind = inductive system 与 pro- 对偶；对象链余极限被收进来（有限对象获得无限版本）；与幂等/普通完备化的区别、C→Ind(C) 全忠实；易错点＝IndCoh(X) 是 Coh(X) 的 ind-完备化而非全部 QCoh。
- related：`nlab/concept/ind-coherent-sheaves`、`nlab/concept/compactly-generated-infinity-1-category`。
- references 5 条，全部照 nLab 页英文原文（SGA4 Exp. 1；Bourbaki 195；Johnstone–Joyal JPAA 25；Adámek–Borceux–Lack–Rosický JPAA 175；Lurie HTT）。
- 说明：`idea_original` 里工具抓取时残留的 `𝒞\\mathcal{C}` 转义噪声已改写为可读英文摘要，不改原意。

### 2. `de-rham-space.json`

- id `nlab/concept/de-rham-space`；title_zh「de Rham 预栈」；status `reviewed`；rights `rewritten`。
- definition_zh：无穷接近点取商 + 仿射刻画 `dR(X)(U)=X(U_red)` + 余既约化反射（≥20 汉字）。
- key_points 4 条：直觉与仿射刻画；反射泛性质 `Hom(dR(X),Y)≃Hom(X,Y)`（Y 余既约）；本书用途 `Υ_{X_dR}` 为等价；易错点＝不是普通商概形、勿与 ind-完备化混淆。
- related：`nlab/concept/prestack`、`nlab/concept/quasicoherent-sheaves`。
- references 1 条，照 nLab 页英文原文：Dennis Gaitsgory, Nick Rozenblyum, section 1 of Crystals and D-modules (pdf)。
- 说明：工具把 `nlab_url` 写成 `.../de%20Rham%20space`，已规范为 nLab 惯用的 `.../de+Rham+space`（两者同页）；`nlab_slug` 保留原空格写法。

## 与主控的约定

- 两张卡均未触碰既有同名卡（`ind-object`、`de-rham-space` 原先不存在；已有 53 张卡中无此二名）。
- 卡内无 `C:/Users` 绝对路径、无 subagent 名、无自夸语（TERMINOLOGY §8）。
- 若主控要合并卡库，只需拷贝这两个 JSON；`INDEX.md` 由主控统一跑 `index` 生成，本组未跑。
