# 02-07 块报告

## 基本信息

| 项 | 值 |
|---|---|
| 块号 | 02-07 |
| 源文件 | `C:\Users\admin\Downloads\bd_src\chunks_v2\02-07.txt`（494 行，24557 字节，正文 22773 字符） |
| 交付文件 | `C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-81_手征代数\源码\chapters\02-07.tex`（174 行，34393 字节） |
| 原书页范围 | 印刷页 p.99–p.106（PDF p.101–p.108），共 8 页 |
| 块首 | `2.5.7.`（编号段，非节首，直接 `\srcnum`，未写 `\section`） |
| 块尾 | “…which fulfills the promise made in (c) above.” |
| 内容 | 2.5.7 Lie$^!$ 余代数与 Lie$^*$ 代数；2.5.8 $\omega$-扩张；2.5.9 Kac-Moody 扩张；2.5.10 Virasoro 扩张（(a)(b)(c)(d) 全部） |

页码标记映射：`% [p.99]`→PDF 101，p.100→102，p.101→103，p.102→104，p.103→105，p.104→106，p.105→107，p.106→108。

## 自检结果

- `grep -c '\srcnum'` = **4**
- `grep -c '% \[p\.'` = **8**
- `\begin` 5 处 / `\end` 5 处（全为 `equation*`），花括号平衡 0，无反斜杠重复（`\\` 计数 0）
- 带号公式 5 条：(2.5.7.1)、(2.5.7.2)、(2.5.9.1)、(2.5.9.2)、(2.5.9.3)，编号与源文一致
- 脚注 13 条，对应原书 58–70：58(p.99)、59/60/61(p.100)、62/63/64(p.101)、65(p.104)、66/67/68(p.105)、69/70(p.106)
- 中文 3976 字（U+4E00–9FFF，不含全角标点）
- 无 `\documentclass`/`\usepackage`/`\newcommand`/`\label`/`\ref`/`\cite`，无 Markdown 围栏
- 编译：在其目录内 `xelatex main.tex`（输出到临时目录）**exit 0，日志无任何 `!` 错误**；全文档 121 页，本块 0 处 Overfull/Underfull；02-07 参与排版正常
- 覆盖率核验：源文全部交叉引用（2.1.7、2.1.8、2.1.9、2.1.11、2.2.4、2.2.18、2.3.2、2.3.19、2.5.3、2.5.3.1、2.5.4、2.5.6、2.5.8、2.5.10、2.7.3、3.1.6、3.1.7 及 5 个公式号）逐条对应，无缺；逐页中文字数/源文字数比稳定在 0.168–0.189，无某页骤降（即无整段漏译）

## 编号段落数：为什么是 4 而不是任务书的 5（请审读时以此为准）

任务书写作“编号段落 5 个”，与源文不符，**源文真实编号段落只有 4 个**：

```
2.5.7.  Lie! coalgebras versus Lie*algebras.      (p.99)
2.5.8.  ω-extensions.                             (p.101)
2.5.9.  The Kac-Moody extension.                  (p.102)
2.5.10. The Virasoro extension.                   (p.104)
```

分块脚本用 `^\d+\.\d+\.\d+\.` 逐行统计，把 p.100 因行宽折行而出现在行首的**交叉引用**误计为一段：原文 “…from (b)(i) in / 2.5.6. The corresponding section…” 折行后 “2.5.6.” 独占行首，被正则命中，于是得 5。首项 2.5.7.、末项 2.5.10. 也因此仍与任务书吻合。

因此交付 `\srcnum` = 4。这与硬规则“编号必须与源文完全一致”一致；下一块 02-08 以 `2.5.11.` 开头，可反证本块止于 2.5.10。若审读脚本仍按 5 卡，请把该脚本的行首正则改为排除折行产生的伪编号（例如只在 `\n\n` 分段后匹配段首，或排除 “in 2.5.6.” 这类前行为连字符/介词的情形）。

## 公式与页面图核验

全部 8 页图像（`bd_src\pages\p101–p108.png`）逐页比对；下述易错公式均按图重建：

- p.100 标准 Lie$^*$ 结构截面 `Σ_{i,j} ∂_i⊗((1⊗dx_j)∧(∂_j⊗dx_i))`
- p.101 `Stab_ν = Ker(Θ_D →^{α_D} Ω²_D) = Ker(Ω¹_D →^{d_D} Ω²_D) = Im a`；`H^{-1}_{DR}(M)=Tor_1(M,O_X)`
- p.102 `φ̃(a,b)=κ(da,b)`、`φ̃([a,b],c)=φ̃(a,[b,c])−φ̃(b,[a,c])`、`φ̃(a,b)+φ̃(b,a)=dκ(a,b)`
- p.102 (2.5.9.1) `g(a+ν)=Ad_g(a)+κ((g^{-1}dg,a)+ν)`
- p.103 `Conn(F)=Spec A^ℓ`、`gr A^ℓ = Sym(g*(F)^ℓ_D)`
- p.104 `d^κ_{∇^v}s_{∇^h}(a) = s_{∇^h}d_{∇^v}(a) − (∇^v_Conn(∇^h),a)`
- p.104 `s(f)(x,y)=f(x)+½f′(x)(y−x)+¼(f″(x)−f′(x)²/f(x))(y−x)²+⋯`、`s(f²)=f⊠f|_{X^{(n)}}`
- p.105 `λ^{⊗m}=(ω^{⊗m/2}⊠ω^{⊗m/2})(mΔ)/((m−3)Δ)`、`Res¹,Res²: ω⊠ω(∞Δ)→ω`
- p.106 `(f(t)∂_t)(ρ_t)=1/12 f‴(t)dt²`、Virasoro 2-余循环 `1/12 f‴(t)g(t)dt`

## 原书讹误与译者处理（逐条登记）

1. **p.99 第 2 段**：原书 `V(N^ℓ)(R^ℓ) = Hom(L^ℓ,R^ℓ)`。`L^ℓ` 在此处无定义，同句后半已给出 `Hom(Sym N^ℓ, R^ℓ)`；译文作 `Hom(N^ℓ,R^ℓ)`。
2. **p.105 (b)(ii)**：原书 “so P(λ) is the torsor of O_X-linear splittings of P(λ)” 两处同一符号，实际指两个不同对象（前者为 O_X-模扩张，后者为 ω^{⊗2}-torsor）。译文按语义区分为 `\mathcal{P}(\lambda)`（O_X-模扩张）与 `\mathfrak{P}(\lambda)`（主齐性空间），括注保留原句结构。同页 “the preimage 𝔓(λ) of 1 ∈ O_X” 亦按此区分。
3. **p.106 末二句**：原书印作 `Θ^♮_X(λ)`、`Θ^♭_X(λ)`（下标 X），按上下文（前文定义 `Θ^♮_D(λ):=𝒫(λ)_D`、`Θ^♭_D` 为 D-模扩张）应为 `_D`。**照录原书，未擅改**，特此存照。
4. **p.103 注 (i)**：原书 `Ω¹_{Y/X}⊗g(F)ω` 中 ω 与 g(F) 并列、无 ⊗；按同一 Remark 前文 `g(F)⊗ω⊗R^ℓ` 的写法补为 `⊗ω`（属排印省略，非改义）。
5. p.100 首行折行断出的 “in 2.5.6.” 交叉引用按原义译作“2.5.6 中 (b)(i)”，不当作段落编号。

## 术语执行

严格按 `术语表.tsv`（只读未改）：torsor→主齐性空间（首现 p.103 括注 torsor）、Lie$^!$ coalgebra→Lie$^!$ 余代数（首现括注）、comodule→余模、coaction→余作用、cobracket→余括号、symplectic variety→辛簇、projective connection→射影联络、central charge→中心荷、Baer sum→Baer 和、Picard groupoid→Picard 群胚、chiral algebra→手征代数（首现括注）、Heisenberg→海森堡、jet group→jet 群、perfect Lie$^*$ algebra→完美 Lie$^*$ 代数、rigid→刚性、operadic/opers、Kac-Moody、Virasoro、étale、sl₂-opers 等固定不译。

沿用 02-06 的排印体例：编号段标题 `\srcnum{2.5.8.}\textbf{$\omega$-扩张。}`；`\bdhead{引理./证明./注./例./定义./推论.}`；证明末 `\hfill$\square$`；段内 (i)(ii) 照录；`\Hom`/`\Sym`/`\Ker`/`\gr`/`\Res`/`\Spec`/`\Aut`/`\Lie` 用导言区已定义宏，`\underline{\Hom}` 表示层 Hom。
