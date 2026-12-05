# -*- coding: utf-8 -*-
"""生成 SY02-98 工程文件：glossary / definitions / 疑点清单 / chunks.json / contracts。"""
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(ROOT, "工程文件", "work")
CH = os.path.join(ROOT, "源码", "chunks")

CHUNKS = [
    ("c01", 1, 3, "§1 引言前半：奇异 Soergel 双模的动机、Schur 代数胚、主定理 1/1.2/1.4 的陈述与 Soergel 猜想"),
    ("c02", 4, 8, "§1.2 分类概览 + §1.3 全文结构 + §2.1 Coxeter 群（双陪集、Bruhat 序、Kilmoyer/Howlett、Poincaré 多项式）"),
    ("c03", 9, 16, "§2.2 Hecke 代数（标准基/KL 基、对合） + §2.3 Schur 代数胚（标准基、*-乘法、生成元）"),
    ("c04", 17, 21, "§3 双模与同态（分次自由、张量、限制/扩张） + §4.1 反射忠实表示 + §4.2 奇异标准模定义"),
    ("c05", 22, 28, "§4.3 扩大正则函数 R(X) + §4.4 标准模与标量扩张（Theorem 4.4.1 及同态计算）"),
    ("c06", 29, 35, "§4.5 支撑（支撑引理、标准模支撑） + §5 等变 Schubert 演算（双陪集函数 φ_x、R(p) 滤过）"),
    ("c07", 36, 41, "§6.1 nabla 旗范畴、Soergel「hin-und-her」引理、平移函子与平移定理"),
    ("c08", 42, 45, "§6.2 消没与分裂（Ext 消没、标准模分裂、Proposition 6.2.6）"),
    ("c09", 45, 48, "§6.3 delta 旗、delta 版 hin-und-her、对偶 D 的等价性与交换图"),
    ("c10", 49, 53, "§7.1 Bott–Samelson 与奇异 Soergel 双模定义 + §7.2 同态（伴随、Theorem 7.6）+ §7.3 局部结果开端"),
    ("c11", 53, 58, "§7.3 局部结果（Rloc 局部化、special stalk、Theorem 7.9）+ §7.4 一般同态公式（Theorem 7.10）"),
    ("c12", 58, 66, "§7.4 分类定理 7.12 + Proposition 7.13 + §7.5 特征标与 Soergel 猜想 + 致谢 + 第一份参考文献"),
    ("c13", 67, 71, "勘误：原文 Theorem 1.2 的反例、quick fix、Brundan 的综合修法、两种修法下的不可分解对象、评论与致谢 + 第二份参考文献"),
]


def rd(p):
    return open(p, encoding="utf-8").read()


def main():
    os.makedirs(os.path.join(WORK, "contracts"), exist_ok=True)

    # ---------- glossary ----------
    gl = [
        ("singular Soergel bimodule", "奇异 Soergel 双模", "核心对象；2-范畴 B 的 1-态射"),
        ("Soergel bimodule", "Soergel 双模", "I=J=∅ 时的特例"),
        ("Schur algebroid", "Schur 代数胚", "对象为诱导模 ^IH 的 Z[v,v^{-1}]-线性范畴"),
        ("Coxeter group", "Coxeter 群", "(W,S) 的 W"),
        ("Coxeter system", "Coxeter 系", "(W,S)"),
        ("simple reflection", "单反射", "S 中元素"),
        ("reflection", "反射", "T = ∪ wSw^{-1}"),
        ("parabolic subgroup", "抛物子群", "W_I，I ⊂ S"),
        ("finitary subset", "有限型子集", "W_I 有限的 I ⊂ S"),
        ("double coset", "双陪集", "W_I\\W/W_J 的元素 p"),
        ("Bruhat order", "Bruhat 序", "双陪集上的诱导序"),
        ("length function", "长度函数", "ℓ(w)"),
        ("Hecke algebra", "Hecke 代数", "H，Z[v,v^{-1}] 上带标准基 H_w"),
        ("Kazhdan–Lusztig basis", "Kazhdan–Lusztig 基", "\\underline{H}_w 与 ^I\\underline{H}^J_p"),
        ("standard basis", "标准基", "^IH^J_p"),
        ("standard module", "标准模", "R^I_p^J，记 ^IR^J_p"),
        ("nabla module", "nabla 模", "^I∇^J_p"),
        ("delta module", "delta 模", "^IΔ^J_p"),
        ("Bott–Samelson bimodule", "Bott–Samelson 双模", "B_BS 的对象"),
        ("categorification", "范畴化", "2-范畴 ≅ 代数胚"),
        ("split Grothendieck group", "split Grothendieck 群", "K_0^⊕"),
        ("character", "特征标", "ch，取值于 Schur 代数胚"),
        ("support", "支撑", "supp M ⊂ V/W_I × V/W_J"),
        ("stalk", "茎", "Γ^p M"),
        ("translation functor", "平移函子", "θ，在墙上/出墙"),
        ("wall", "墙", "抛物子群对应的固定点集"),
        ("reflection faithful representation", "反射忠实表示", "V"),
        ("regular functions", "正则函数", "R = O(V)"),
        ("invariants", "不变量", "R^I"),
        ("idempotent completion", "幂等完备化", "Karoubi 完备化"),
        ("direct summand", "直和项", "add 闭包"),
        ("graded free", "分次自由", "分次模性质"),
        ("grading shift", "分次平移", "[n]"),
        ("quasi-coherent sheaf", "拟凝聚层", "双模视为层"),
        ("codimension", "余维", "codim"),
        ("generic point", "一般点", "局部化 Rloc"),
        ("localisation", "局部化", "Rloc 或分式化"),
        ("duality", "对偶", "D"),
        ("flag", "旗", "nabla/delta 旗"),
        ("subquotient", "子商", "Γ_{≤p}/Γ_{<p}"),
        ("Poincaré polynomial", "Poincaré 多项式", "π(I)、π(p)"),
        ("Soergel's conjecture", "Soergel 猜想", "ch(B_x)=h_x"),
        ("erratum", "勘误", "v3 追加"),
        ("self-dual basis", "自对偶基", "ch(B_p) 构成"),
        ("character map", "特征标映射", "ch: B → H"),
    ]
    with open(os.path.join(WORK, "glossary.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("英文\t中文\t备注\n")
        for a, b, c in gl:
            f.write(f"{a}\t{b}\t{c}\n")

    # ---------- definitions ----------
    defs = [
        ("奇异 Soergel 双模", "singular Soergel bimodule", "由 R^K（I⊃K⊂J 有限型）生成的 R^I-Mod-R^J 全幂等完备子 2-范畴的 1-态射", "§1 p2；Def 7.1.2 p49"),
        ("Schur 代数胚", "Schur algebroid", "对象为 ^IH（I 有限型），态射为右 H-模同态的 Z[v,v^{-1}]-线性范畴", "§2.3 p12"),
        ("Hecke 代数", "Hecke algebra", "生成元 H_s、关系 H_s^2=(v+v^{-1})H_s、辫关系", "§2.2 p11"),
        ("KL 基", "Kazhdan–Lusztig basis", "对合 \u0304 下的自对偶基 \\underline{H}_w", "§2.2 p12"),
        ("标准基", "standard basis", "^IH^J_p，p∈W_I\\W/W_J，由诱导模的 KL 基给出", "§2.3 p13"),
        ("双陪集函数", "double coset function", "φ_x ∈ R(p)，支撑在 Gr_x 上、在 p 的极小元处取 1", "Thm 5.3 p32"),
        ("标准模", "standard module", "^IR^J_p = R^K，K=I∩p_-Jp_-^{-1}，作用经 p 扭曲", "Def 4.2.1 p24"),
        ("扩大正则函数", "enlarged regular functions", "R(X) = {(f_x) ∈ ∏ R_x : 沿 Gr_{≤x} 相容}", "Prop 4.3.2 p23"),
        ("nabla 旗", "nabla flag", "^IF_∇^J：所有子商 Γ_{≤p}M/Γ_{<p}M 为 ∇ 模的 M", "Def 6.1.1 p36"),
        ("delta 旗", "delta flag", "^IF_Δ^J：所有子商为 Δ 模的 M", "Def 6.3.1 p45"),
        ("对偶 D", "duality", "D(M)=Hom_{R^I}(M,R^I) 的右 R^J-模结构（带分次与扭转）", "§6.3 p46"),
        ("Bott–Samelson 双模", "Bott–Samelson bimodule", "由 R^I⊗_{R^J}R^K（含平移）经 add 生成的最小范畴", "Def 7.1.1 p49"),
        ("特征标 ch", "character", "ch(M)=Σ_p h_p ^IH^J_p，h_p 为 Γ_{≤p}/Γ_{<p} 中标准模的分次重数", "§1 p3；§7.5 p62"),
        ("反射忠实表示", "reflection faithful representation", "忠实且反射恰为固定余维 1 子空间之元素的表示", "§1 p1"),
    ]
    with open(os.path.join(WORK, "definitions.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("术语\t英文\t定义\t来源\n")
        for r in defs:
            f.write("\t".join(r) + "\n")

    # ---------- doubts ----------
    doubts = [
        ("D01", "v3 封面", "arXiv v3 标题页只署 Geordie Williamson，源文件 \\author 亦只一人（Ben Elias 被注释）", "已决", "版本差异", "按原论文（IMRN 2013）署名两位作者，并在版权页说明 v3 勘误为 Williamson 单署"),
        ("D02", "ssbim.tex 263/275/519/839/930/1362/1696/2309/2679/2695/3253", "\\excise{...} 共 11 处，宏定义为空、不排版（含记号表与备选定理陈述）", "已决", "工程", "切块时按花括号配对整体删除，不影响成品；删除处不影响 label/ref"),
        ("D03", "ssbim.tex 3424", "勘误节内第二个 \\maketitle 会重复排标题页", "已决", "工程", "删除该 \\maketitle，勘误作为第 8 节接排"),
        ("D04", "Theorem 1.2 与勘误", "正文称 ch 为范畴化同构，勘误指出按原定义 ch(R^I)=v^{-ℓ(w_I)}^IH^I≠^IH^I，原定理为假", "已决", "数学", "正文照译并加译注指向勘误；勘误全译，两处不合并改写"),
        ("D05", "定理编号", "\\newtheorem{theorem}[subsubsection] 与 subsubsection 共享计数器，编号形如 2.1.1；introtheorem 独立编号为 1、2、4", "已决", "版式", "保留原编号机制，仅改显示名"),
        ("D06", "\\S3、\\S 7.5", "勘误用 \\S 作节引用", "已决", "版式", "保留 \\S 字符，不改写为 \\ref"),
        ("D07", "第一份参考文献", "\\begin{thebibliography}{00} 条目为英文文献数据", "已决", "体裁", "文献条目原样保留，不译；仅标题处「References」由 ctex 显示为「参考文献」"),
        ("D08", "Theorem 1.4 的 p_+", "p_+ 为双陪集中唯一最长元，只在 I,J 有限型时存在（Prop 2.1.1）", "已解", "数学", "译作「p 的唯一最长元」，首次出现加注"),
        ("D09", "Brundan 修法", "more comprehensive fix 改动 nabla/delta 的平移与 D 的 shift，左右不对称", "已解", "数学", "照译，术语 shift/平移统一为「平移」并保留 [n] 记号"),
        ("D10", "术语 singular", "singular 在本文指「抛物子群不变量之间的」，非「奇点」", "已决", "术语", "统一译「奇异」，首现加译注说明"),
        ("D11", "R^I 作为双模", "R^I 既是 (R^I,R^J)-双模又是标准模的特例，符号重叠", "已解", "数学", "严格照原文符号，不改写"),
        ("D12", "两处 thebibliography", "正文末与勘误末各有一份参考文献，第二份用 \\bibitem[BBE23] 可选标签", "已决", "工程", "两份都保留，编译验证引用闭合"),
    ]
    with open(os.path.join(WORK, "疑点清单.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("编号\t位置\t原文/问题\t状态\t归因\t下一步\n")
        for r in doubts:
            f.write("\t".join(r) + "\n")

    # ---------- chunks.json ----------
    plan = [{"id": cid, "from": a, "to": b, "topic": t} for cid, a, b, t in CHUNKS]
    json.dump(plan, open(os.path.join(WORK, "chunks.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)

    # ---------- contracts ----------
    for cid, a, b, topic in CHUNKS:
        txt = rd(os.path.join(CH, cid + ".tex"))
        lines = [l for l in txt.split("\n") if l.strip()]
        labels = re.findall(r"\\label\{([^}]+)\}", txt)
        envs = re.findall(r"\\begin\{([A-Za-z*]+)\}", txt)
        body = f"""# 译前契约 {cid}（p{a:03d}–p{b:03d}）

## 范围

- 原文：`source/tex/ssbim.tex` 对应行段；PDF p{a}–p{b}。
- 内容：{topic}
- 首行：`{lines[0][:120]}`
- 末行：`{lines[-1][:120]}`
- 环境：{', '.join(sorted(set(envs))) or '（无定理环境）'}；label {len(labels)} 个。

## 术语与接口

- 统一术语见 `工程文件/work/glossary.tsv`；本块新概念先查表，再补 definitions.tsv。
- 人名保留原文；首现附英文。
- 数学、label/ref/cite、xy 图内部一字不动；只译散文与标题。
- `\\zhnote{{}}` 2–3 条，须带 `[来源：原文 §x p y]` 或 `[译者按：…]`。

## 本块断言清单

1. `\\begin`/`\\end` 配对与块首一致；环境序列与 `源码/源文/{cid}.tex` 相同。
2. `\\label`、`\\ref`、`\\eqref`、`\\cite` 的键与顺序与源文完全相同。
3. 数学片段多重集一致（仅 `\\text{{}}`/`\\mbox{{}}`/`\\emph{{}}` 内人话英文可改）。
4. 无整段英文残留、无 TODO/待补；汉字间无半角 `,;:!?`。
5. 译注 2–3 条且带来源标记。
6. 定理/定义环境名与可选参数保留，显示名由前导区统一中文化。

## 风险

- 长句拆分时不得把公式挪出数学环境；xy 矩阵行内的中文只能出现在 `\\text{{}}`/`\\mbox{{}}` 中。
- 原文分式下标（如 `p_-`）在中文行内易被误读，保持原样。

状态: 已审
审阅: lead（通读后按 §1.3 阅读路线审定）
"""
        open(os.path.join(WORK, "contracts", cid + ".md"), "w", encoding="utf-8", newline="\n").write(body)

    print("meta ok", len(gl), "terms,", len(defs), "defs,", len(doubts), "doubts,", len(plan), "chunks")


if __name__ == "__main__":
    main()
