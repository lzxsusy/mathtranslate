# ch11 术语提案

以下为本章首次出现、`TERMINOLOGY.md` 尚未收录或需补注的术语。已冻结条目（直化/反直化、1-/2-笛卡尔纤维化、局部 2-笛卡尔纤维化、右松弛切片范畴、1-全子范畴、1-态射上的局部化、拟可逆 1-态射、非幺右松弛函子、Gray 积、inert/active/replete 保留英文等）不重复列出。

| 原文 | 本译 | 位置 | 说明 |
|---|---|---|---|
| bi-simplicial space | 双单纯空间 | 4.1.5、(4.3) | bisimplicial space；与已有的「单纯空间」配套，指 $\Delta^{\op}\times\Delta^{\op}\to\Spc$ |
| bi-cosimplicial object | 双余单纯对象 | 4.1.6 证明 | bi-cosimplicial object of 2-Cat；指 $\Delta\times\Delta\to\mathbf{2}\text{-}\mathbf{Cat}$ |
| Theorem-Construction | 定理-构造 | 1.1.8、2.0.1、3.2.2 | 原书环境名；仿 ch09 先例用直立标题 `\thmconstr`，不进入定理计数器 |
| 2-Cartesian morphism | 2-笛卡尔态射 | 1.1.1、定义 1.1.2 | 与已冻结的「2-笛卡尔纤维化」配套；1-态射 $\alpha$ 在 $\sS$ 上 2-笛卡尔 |
| reversal involution | 反转对合 | 2.2.5、A.2.1 | $\rev$，$\Delta^{\op}$ 上的 $[m]\mapsto[m]$ 反序对合 |
| sub-segment | 子区段 | A.2.1 | 指 $[m_1]\to[n_1]$ 是 $[n_2]$ 中从 $\gamma_2\circ\beta(0)$ 到 $\gamma_2\circ\beta(m_1)$ 的子区段嵌入 |
| universal non-unital right-lax functor | 万有的非幺右松弛函子 | 0.2.2、A 标题 | $\sS\rightsquigarrow\RLax_{\text{non-untl}}(\sS)$；「万有」对应 universal |
| right-lax slice construction | 右松弛切片构造 | 5.1 标题 | 已冻结「右松弛切片范畴」，此处补「构造」；对象为 $\sS_{//s}$ |

## 备注

- **`2-Cat` / `2-Cart` 的粗体与 roman**：本章严格区分 $(\infty,2)$-范畴（粗体 $\mathbf{2}\text{-}\mathbf{Cat}$、$\mathbf{2}\text{-}\mathbf{Cart}_{/\mathbb{S}}$）与其底层 $(\infty,1)$-范畴（roman $\text{2-Cat}$、$\text{2-Cart}_{/\mathbb{S}}$）。这不是术语差异而是排版层级，建议在 TERMINOLOGY 的「排版约定」中补一句，避免后续章节混用。
- **`\oint`**：原书上标 ∮ 用 `\oint` 字形即可，不是新符号；建议在排版约定中注明，避免被误认作自定义记号。
- **`Seq_\bullet` / `Seq^{ext}_\bullet`**：`\Seq` 与 `\Seqext` 是两个不同函子（严格串 vs 右松弛串），本章按原文逐处区分，不宜统一。
