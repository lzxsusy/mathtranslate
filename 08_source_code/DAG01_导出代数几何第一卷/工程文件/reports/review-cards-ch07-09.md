# ch07-09 组新增 nLab 卡片（3 张）

目录：`C:/Users/admin/Downloads/无穷范畴参考资料/cards/`；工具：`tools/nlab_card.py`（`new` 预填 + 手写字段，`check --strict` 校验）。**未运行 `index`**。三张卡均 `status: "reviewed"`，`definition_zh` 自写、≥20 汉字，`key_points` ≥3 条，`references` 保留 nLab 条目 References 的英文原文，卡内无本机绝对路径。

| slug | 对应术语 | 用在本译本 | nLab 链接 |
|---|---|---|---|
| `segal-space` | Segal 空间（Segal space）；双 Segal 空间 = double Segal space | ch7 §2.8（双 Segal 空间、$Q^{=m_1}/Q^{\ge m_1}$ 分解）；ch9 §4.1（一般 $(\infty,2)$-范畴中的 Segal 对象/范畴对象） | https://ncatlab.org/nlab/show/Segal%20space |
| `day-convolution` | Day 卷积（Day convolution）；卷积幺半结构 / 卷积代数 | ch9 §4.1（$\mathrm{IndCoh}(X^1)$ 上的卷积幺半结构）；ch9 §4.4–4.6（卷积代数） | https://ncatlab.org/nlab/show/Day%20convolution |
| `correspondence` | 对应（correspondence）；对应范畴的底层 span 概念 | ch7 §1（对应的 2-范畴）、§2（网格/双单纯空间严格化）、§5（分解构造） | https://ncatlab.org/nlab/show/correspondence |

## 说明

- **不与已有 slug 重复**：`cards/` 原有 62 张，已包含 `category-of-correspondences`、`straightening-functor`、`twisted-arrow-category`、`complete-segal-space`、`segal-condition`、`kan-extension`、`monomorphism` 等；本次三张均为新增 slug。`correspondence` 讲 span 本身，`category-of-correspondences` 讲由 span 构成的 $(\infty,2)$-范畴，两卡 `related` 互相挂接。
- **nLab 页面标题与 slug 的出入**：`correspondence` 在 nLab 重定向到 `span` 页（卡片 `title` 保留 nLab 原标题 "span"，`title_zh` 写「对应（对应关系）」）；`segal-space`、`day-convolution` 均为独立页。
- **弃用的两个脚手架**：先试过 `segal object` 与 `convolution algebra` 两个 slug；前者在 nLab 重定向到 "algebraic pattern"（与 Segal 对象不是同一概念），后者页面无 Definition/References，均已删除脚手架，改用 `segal-space` 与 `day-convolution` 覆盖同一批术语。
- **校验结果**：`python tools/nlab_card.py check --strict` → 卡片 65 张，error 0；剩余 8 条 TODO 属于其它组的 `de-rham-space`、`ind-object`，与本组无关。
- 三张卡的 `our_term` 均对齐 `TERMINOLOGY.md`：Segal 空间/Segal 对象、双 Segal 空间、Day 卷积/卷积幺半结构、对应/对应范畴；`used_in` 用「vol1 chMM §X.Y」格式。
