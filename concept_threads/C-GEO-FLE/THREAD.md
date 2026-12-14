# C-GEO-FLE · 临界 FLE：点态定理、因子化版本、相对局部化预期与量子猜想

> 状态：**release_candidate（source_checked 7/7；7/7 quote 已逐字核对；KaTeX 100 公式 0 错；page_pdf 7/7 文本定位，未人工逐页核；B2 三评 28/30，0 HF）**。第六条概念 thread；已进 release_v0.1 第六席。
> 机器可读：`thread.json`；任务：`tasks.jsonl`；候选：`candidates.jsonl`。

## 1. 概念卡

| 项 | 内容 |
|---|---|
| 概念 | 临界基本局部等价（FLE） |
| 一句话 | FLE 把临界 Kac–Moody 表示论翻译成非分歧 oper 上的 IndCoh；点态形式（15.2.1）已是定理，因子化形式是 Ran 版本；ch14.6 把基本局部等价作为预期，未证的只是相对局部化/整体提升；量子局部 GL 是另一条猜想。 |
| 不是 | 不是一个无层次的“等价”；不能说整个基本局部等价都未证（点态已证）；不能把预期/猜想当定理；IndCoh 不是 QCoh。 |

## 2. 证据表

| ID | 源 | 角色 | 主张 | 缺口 |
|---|---|---|---|---|
| E1 | `源码/chapters/ch15.tex:35-44` | definition | 定理 15.2.1：KL_{G,crit}（定义见 ch15.tex:17）≃ IndCoh(Op^unr_{\check G})，对 FG t-结构 t-正合，与几何 Satake 相容。 | 只给点态/圆盘版本；IndCoh 的 * 型/! 型约定省略；不覆盖整体曲线。 |
| E2 | `源码/chapters/ch15.tex:95-106` | application | 因子化 FLE：KL_{G,crit,Ran} ≃ IndCoh(Op^unr_{\check G})_Ran，与局部化/整体谱函子相容。 | 依赖 ABC24a；本 thread 只引陈述，不展开 Poincaré 构造。 |
| E3 | `源码/chapters/ch14.tex:149-164` | boundary | ch14.6 的前瞻：用整个临界范畴替换真空生成子范畴，并提出相对局部化；ch15.2.1 已证其点态版本（见 E1）。 | 未证的只是相对局部化/整体提升；不能把“基本局部等价”整体说成未证。 |
| E4 | `源码/chapters/ch14.tex:66-95` | mechanism | Feigin–Frenkel 中心：Spf Z_crit,x≃Op_{\check G}(D_x^×)、Spec z_crit(D_x)≃Op_{\check G}(D_x)、全局 Spec z_crit≃Op^D_{\check G}；PBW 分次给 W(c_{\check G,Ω})。 | 只给中心识别；不证明 FLE 等价本身；FF 只到 Op(D^×)/Op(D)，不是 Op^unr。 |
| E5 | `源码/chapters/ch01.tex:295-308` | conjecture | 量子局部 GL（猜想 1.5.1）：LG-Mod_κ ≃ L\check G-Mod_{\check κ}，含五组对应。 | 是猜想；一般水平 κ；c→0 边界见 E6。 |
| E6 | `源码/chapters/ch15.tex:66-79` | boundary | 水平族：κ=κ_{G,crit}+cκ_{Kil,G}、\check κ=κ_{\check G,crit}+c^{-1}κ_{Kil,\check G}；c→0 时 FLE 是量子局部 Langlands 的边界值。 | 只给水平关系与边界陈述；不证明 c≠0 的预期局部等价。 |
| E7 | `源码/chapters/ch14.tex:20-24` | mechanism | Op_{\check G}(X) 是 Hitchin_{\check G}(X)=⊕_i H^0(X,Ω_X^{d_i+1}) 的 torsor（14.1.1）；oper 空间与 Hitchin 底空间不同。 | 只给 torsor 陈述；不展开 Hitchin 系统/量子化。 |

### 2.1 成对关系

| 从 | 到 | 关系 | 说明 |
|---|---|---|---|
| E1 | E2 | **analogue** | 点态 FLE 的 Ran 空间版本；额外带因子化相容性。 |
| E1 | E3 | **boundary** | ch14.6 把点态图景提升到整个临界范畴；其点态版本已由 15.2.1 证明，相对局部化仍是预期。 |
| E4 | E1 | **mechanism** | 中心给谱侧坐标；FLE 是表示范畴与 IndCoh 的等价。 |
| E5 | E6 | **boundary** | E6 给水平族与 c→0 边界；E5 是 c≠0 的量子猜想。 |
| E5 | E1 | **boundary** | 量子猜想是一般 κ；临界 FLE 是 c=0 的定理/边界值。 |

## 3. 真正值得教给模型的差异

1. **点态 FLE 已证，ch14.6 的相对局部化仍是预期**：ch15.tex:3,13 明说 FLE 就是“用整个球面临界范畴替换真空生成陈述”，15.2.1 是定理；14.6 明说“下一步/预期”，不能把整个基本局部等价说成未证，也不能把它与定理并列成“两个未证等价”。
2. **点态 ≠ 因子化**：后者是 Ran 空间版本，额外与局部化、整体谱函子相容；不是同一个函子。
3. **Feigin–Frenkel 中心 ≠ FLE**：中心识别 Z_crit/真空自同态与 oper 上的函数，给谱侧坐标；FLE 是范畴等价。FF 只到 Op(D^×)/Op(D)，不是 Op^unr。
4. **量子局部 GL ≠ 临界 FLE**：前者是一般水平 κ 的几乎等价猜想，含五组对应；后者是 c→0 的边界值/定理（E6）。
5. **IndCoh ≠ QCoh**：源文省略 * 型/! 型 IndCoh 约定；引用时必须补明。IndCoh 与 QCoh 是不同框架，不能直接把 IndCoh 写成 QCoh。
6. **FLE 与几何 Satake 相容 ≠ 等同**：Satake 是球面范畴/Hecke 作用；FLE 是临界 KL 范畴的整体等价。
7. **Op_{\check G}(X) 是 Hitchin_{\check G}(X)-torsor，不是 Hitchin 底空间本身**：把 FLE 右端写成 QCoh(Hitchin) 会把 torsor 和底空间混为一谈。

## 4. 任务

- T01 陈述点态 FLE（E1）
- T02 说明 IndCoh 约定与边界（E1）
- T03 比较点态/因子化 FLE（E2）
- T04 ch14.6 与 15.2.1 的关系：哪部分已证、哪部分仍预期（E3）
- T05 解释 Feigin–Frenkel 中心（E4）
- T06 说明谱侧为什么是 Op^unr 而非 Hitchin；op 空间是 Hitchin 的 torsor（E1,E4,E7）
- T07 比较量子猜想与临界 FLE（E5,E6）
- T08 把点态/因子化/量子排成层次链（E1,E2,E5,E6）
- T09 三个部件（中心、Op^unr、IndCoh）各提供什么（E1,E3,E4）
- T10 解释“FLE”不是无层次单词（E1,E2,E3,E5,E6）

## 5. 卡级候选

| 卡 | anchor | 证据 |
|---|---|---|
| `GL.C.glc.pointwise-fle` | `ch15.tex:35-44` | E1 |
| `GL.C.glc.factorization-fle` | `ch15.tex:95-106` | E2 |
| `GL.C.glc.fundamental-local-equivalence` | `ch14.tex:149-164` | E3 |
| `GL.C.glc.feigin-frenkel-center` | `ch14.tex:66-95` | E4 |
| `GL.C.glc.quantum-local-gl` | `ch01.tex:295-308` | E5 |

## 6. 验收状态

- [x] 7 条源文行号已对；E6 quote 已从源文重建；7/7 逐字已核。
- [x] 任务均绑定 evidence_id；expected 不超出证据范围；T07/T08/T10 已补 E6，T06 已补 E7。
- [x] KaTeX 渲染 100 个公式，0 错（`KATEX_REPORT.json`）。
- [~] PDF 页码：7/7 `pdftotext -layout` 文本定位；未人工逐页核。
- [x] E3 标 ch14 预期 + ch15.2.1 已证点态；E5 标 conjecture；E6 标边界。
- [x] B2 三评已跑：28/30，0 HF。
