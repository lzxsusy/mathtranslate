# -*- coding: utf-8 -*-
"""填写 18 张译前契约卡（在 translate_kit.py contract 生成的模板基础上重写为已审版本）。

用法：python tools_contracts.py
"""
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(ROOT, "工程文件", "work")
CDIR = os.path.join(WORK, "contracts")

# 每块：(一句话主题, [断言], [关键定义], [记号], [前提], [公式], [不做], [下游])
C = {
"ch01": ("全文目标与球面情形的主定理",
 ["计算 BD Grassmann 簇上等变层范畴的 Langlands 对偶形式，主结果是因子化导出几何 Satake 定理（Theorem 6.6.1）",
  "把 Gaitsgory–Lurie 的启发解释为手征化/中心扩张机制，而非谱序列计算",
  "给出球面情形与抛物情形两条主线的路线图"],
 ["BD Grassmann 簇", "因子化范畴", "球面 Hecke 范畴"],
 ["$G$ 与对偶群 $\\check G$", "$X$ 为光滑射影曲线", "$D(X)$-模"],
 ["无（开篇）"],
 ["本块公式为定义式与交换图，全部照抄，不改编号"],
 ["不展开 §2 的重整化技术"],
 ["为 §2 提供问题与记号"]),
"ch02": ("手征设定、抛物启发、全文记号与致谢",
 ["手征设定把 §1.1–1.4 的球面论证搬到 Ran 空间上",
  "抛物情形的主定理用 Whittaker 不变量表述（Theorem 6.12.3）",
  "§1.7 固定 $k$、$X$、$G$、$D$-模、$\\mathrm{Ran}$ 等全部约定；§1.8 致谢"],
 ["手征代数", "Whittaker 层", "标准扭（首次提及）"],
 ["$k$ 为代数闭域", "$X$ 光滑射影", "$\\mathrm{Ran}$"],
 ["ch01 的球面主定理陈述"],
 ["无编号公式；致谢中的基金号照抄"],
 ["不证明任何断言"],
 ["为 §2 的 $S$ 上晶体理论提供记号"]),
"ch03": ("诱导晶体、张量 t-结构与相容 t-结构",
 ["遗忘函子 $\\mathrm{oblv}_S$ 对称幺半，其左伴随 $\\mathrm{ind}_S$ 给出伴随 (2.1.1)，且既单子又余单子（Prop 2.1.1）",
  "张量积 t-结构的存在性与正性",
  "Verdier 自对偶给出 t-结构相容性的判据"],
 ["诱导晶体", "张量积 t-结构", "相容 t-结构"],
 ["$\\mathrm{oblv}_S$", "$\\mathrm{ind}_S$", "$\\mathsf{IndCoh}(S)$", "$D(S)$"],
 ["ch02 的 $S$、$D(S)$ 记号"],
 ["(2.1.1) 及其交换图照抄"],
 ["不涉及范畴晶体（§2.6）"],
 ["为 §2.4 几乎紧生成做准备"]),
"ch04": ("几乎紧生成与函子性重整化",
 ["几乎紧生成的定义及其在开/闭基变换下的稳定性",
  "重整化 $C\\mapsto C^{\\mathrm{ren}}$ 的函子性",
  "与 t-结构、紧对象的相容性"],
 ["几乎紧生成", "重整化"],
 ["$C^{\\mathrm{ren}}$", "$C^{\\mathrm{ren},\\pm}$"],
 ["ch03 的相容 t-结构"],
 ["无编号公式；若干交换图照抄"],
 ["不做 §2.8–2.9 的开闭基变换"],
 ["为 §2.6 范畴晶体提供重整化工具"]),
"ch05": ("范畴晶体、几乎 ULA 生成与开闭基变换",
 ["Prop 2.6.1：带相容 t-结构的 $D(S)$-模范畴在几乎 ULA 条件下有自然晶体结构",
  "Def 2.7.1 定义几乎 ULA 生成；Prop 2.7.2 断言其重整化仍 ULA 生成",
  "Prop 2.9.3：闭嵌入基变换与重整化交换"],
 ["范畴晶体", "几乎 ULA", "ULA"],
 ["$\\mathrm{ULA}$", "$i_!$", "$j^*$", "$(C_T)^{\\mathrm{ren}}$"],
 ["ch04 的重整化"],
 ["无编号公式；基变换方块照抄"],
 ["不进入 §3 的因子化语言"],
 ["向 §3.5 提供可重整化判据"]),
"ch06": ("Ran 空间、因子化范畴、组合表示与重整化",
 ["Ran 空间的定义与 $X^I_{\\mathrm{dR}}\\to\\mathrm{Ran}$ 的万有性质",
  "因子化范畴的组合描述（§3.3–3.4）",
  "Prop 3.5.2：因子化范畴可重整化的充分条件"],
 ["Ran 空间", "因子化范畴", "组合表示"],
 ["$\\mathrm{Ran}$", "$\\mathrm{Ran}_{\\mathrm{disj}}$", "$X^I_{\\mathrm{dR}}$", "$\\mathsf{FactCat}$"],
 ["ch05 的重整化与几乎 ULA"],
 ["本块公式为定义式；组合描述的交换图照抄"],
 ["不展开 §3.6 的对偶性"],
 ["为 §3.6–3.18 的代数结构搭台"]),
"ch07": ("对偶、交换因子化代数、因子化模与手征包络",
 ["可对偶因子化范畴与交换因子化代数的接口",
  "因子化模的函子性与传递原理（含 (3.10.1)）",
  "手征包络 $U^{\\star\\to\\mathrm{ch}}$ 与手征模"],
 ["交换因子化代数", "因子化模", "手征包络"],
 ["$\\mathsf{FactAlg}$", "$A\\text{-}\\mathsf{mod}^{\\mathrm{fact}}$", "$U^{\\star\\to\\mathrm{ch}}$"],
 ["ch06 的因子化范畴"],
 ["(3.10.1) 等编号公式照抄"],
 ["不进入 §4 的局部无环"],
 ["向 §4.1 与 §5.1 提供 $\\mathrm{Rep}(H)$、$\\Upsilon(n_P)$ 的代数接口"]),
"ch08": ("表示作为因子化范畴、t-结构与交换模",
 ["Prop 4.1.1：$\\mathrm{oblv}_H:\\mathrm{Rep}(H)_{X^I_{\\mathrm{dR}}}\\to D(X^I)$ 保守，且唯一决定 t-结构",
  "Prop 4.1.2：$\\mathrm{Rep}(H)$ 满足 Prop 3.5.2 的条件，且 $\\mathrm{Rep}(H)^{\\mathrm{ren}}\\to\\mathrm{Rep}(H)$ 为同构",
  "交换模的 t-结构与心"],
 ["$\\mathrm{Rep}(H)$", "$\\mathrm{coind}_H$"],
 ["$\\mathrm{Rep}(H)_{X^I_{\\mathrm{dR}}}$", "$\\mathrm{oblv}_H$"],
 ["ch07 的因子化代数与模"],
 ["无编号公式；t-结构截断式照抄"],
 ["不证 §4.5 的局部无环判据"],
 ["为 §4.4 的心计算做准备"]),
"ch09": ("心、局部无环判据与真空模定理",
 ["心上的等价（§4.4）",
  "局部无环性的判据（§4.5）",
  "Theorem 4.6.1：连合交换代数几乎有限型时，其真空因子化模几乎 ULA"],
 ["局部无环", "真空因子化模"],
 ["$\\mathrm{Vac}_{A,X^I}$", "$\\tau^{\\ge -m}$"],
 ["ch08 的 $\\mathrm{Rep}(H)$ 与 t-结构"],
 ["无编号公式；截断与滤过记号照抄"],
 ["不做 §4.7 的对称代数滤过"],
 ["推出 Cor 4.6.1.1"]),
"ch10": ("对称代数、滤过、有限表示与定理收尾",
 ["对称代数的因子化模几乎 ULA（§4.7–4.8）",
  "滤过与有限表示的若干技术引理（§4.9）",
  "完成 Theorem 4.6.1 与 Cor 4.6.1.1（§4.10）"],
 ["对称代数", "滤过"],
 ["$\\mathrm{Sym}$", "$\\mathrm{fil}$", "$\\mathrm{Vac}_{A,X^I}$"],
 ["ch09 的局部无环判据"],
 ["无编号公式；滤过谱序列照抄"],
 ["不进入 §5 的谱侧构造"],
 ["使 §5 能对谱侧范畴引用 §3.5.2"]),
"ch11": ("谱 Hecke 范畴与因子化代数 $\\Upsilon(n_P)$",
 ["Prop 5.1.1：$(n_P\\otimes k_X)\\text{-}\\mathsf{mod}^\\star(\\mathrm{Rep}(M))\\cong n_P\\text{-}\\mathsf{mod}(\\mathrm{Rep}(M))$",
  "$\\Upsilon(n_P)$ 的定义、因子化代数结构与伴随 (5.1.1)–(5.1.2)",
  "谱侧范畴满足 §3.5 的重整化条件"],
 ["$\\Upsilon(n_P)$", "谱 Hecke 范畴"],
 ["$n_P$", "$\\Upsilon$", "$\\mathsf{FactCat}^{\\mathrm{lax-fact}}$"],
 ["ch07 的手征包络、ch10 的重整化结论"],
 ["(5.1.1)、(5.1.2) 及编号公式照抄"],
 ["不构造自守侧（§6）"],
 ["为 §6 的 Satake 函子提供谱侧目标"]),
"ch12": ("标准扭、球面 Hecke 叠、Whittaker 与导出 Satake 主定理",
 ["标准扭 $G\\mapsto G_{T\\times\\rho(\\Omega^1_X)}$ 的定义与纯内形式性质",
  "球面 Hecke 叠 $H_G$、$D(H_G)$ 的幺半结构与 $\\mathsf{Gr}_{G,X^I}$ 的 t-结构",
  "na¨ıve Satake 与导出 Satake 函子；Theorem 6.6.1、Theorem 6.12.3 的陈述"],
 ["标准扭", "球面 Hecke 叠", "Whittaker 范畴", "导出 Satake 变换"],
 ["$H_G$", "$\\mathsf{Gr}_{G,X^I}$", "$\\mathsf{Whit}$", "$\\mathrm{Sat}_G$"],
 ["ch11 的 $\\Upsilon(n_P)$"],
 ["本块编号公式（含 (6.5.1)）与交换图照抄"],
 ["不证明主定理（§7–§10）"],
 ["向 §6.7–6.12 提出半无限与可及性条件"]),
"ch13": ("半无限 Whittaker、可及性、t-结构与抛物 Satake",
 ["半无限 Whittaker 范畴及其可及子范畴的定义",
  "Theorem 6.12.3 的精确表述；$P=B$ 时化为因子化 ABG",
  "球面 Hecke 范畴的 t-结构与心"],
 ["半无限 Whittaker", "可及性"],
 ["$\\mathsf{Whit}^{\\mathrm{acc}}$", "$LN^-$", "$\\psi$"],
 ["ch12 的主定理陈述"],
 ["无编号公式；可及性条件照抄"],
 ["不证明 6.12.3"],
 ["为 §7 环面情形提供待证命题"]),
"ch14": ("环面情形：de Rham 局部几何类域论的因子化版本",
 ["规范形式空间 $\\mathrm{LS}_H(D)$ 与 $\\mathrm{LS}_H(D)^{x\\text{-ram}}$ 的定义",
  "$\\mathrm{QCoh}(\\mathrm{LS}_H(D))\\cong\\mathrm{Rep}(H)$ 的因子化等价",
  "Theorem 7.3.2 及其推论：$G=T$ 时 Theorem 6.6.1 成立"],
 ["规范形式", "$\\mathrm{LS}_H(D)$"],
 ["$h\\otimes\\Omega^1_D$", "$L^+H$", "$\\mathrm{LS}$"],
 ["ch13 的待证命题"],
 ["无编号公式；规范作用与对应照抄"],
 ["不处理非环面 $G$"],
 ["为 §8 定点描述与 §9 提供锚点"]),
"ch15": ("Lie-! 余代数、余模、Koszul 对偶与 Hopf 结构",
 ["Prop 8.1.1：$(\\Delta_!)^{\\mathrm{enh}}$ 在主对角支撑上为等价",
  "Prop 8.1.2：$\\mathrm{Fact}^\\star$ 为全忠实左伴随",
  "Koszul 对偶、Hopf 结构与形变理论（§8.5–8.6）"],
 ["Lie-! 余代数", "$\\mathrm{Fact}^\\star$"],
 ["$\\Delta_!$", "$\\star$", "$!$"],
 ["ch07 的手征代数、ch14 的规范形式"],
 ["无编号公式；Koszul 对偶式照抄"],
 ["不进入 §8.7 的局部系统形变"],
 ["为 §8.7–8.10 的定点描述提供代数工具"]),
"ch16": ("局部系统形变、$\\mathrm{Rep}(P)$-模与定点处 $\\Upsilon$-模",
 ["局部系统的形变描述（§8.7）",
  "$\\mathrm{Rep}(P)$-模与 Whittaker 范畴的关系（§8.8–8.9）",
  "Theorem 8.10.1：定点 $x$ 处 $\\Upsilon(n_P,O_G)$-因子化模的显式等价"],
 ["局部系统形变"],
 ["$\\mathrm{Rep}(P)$", "$\\mathsf{Sph}^{\\mathrm{spec}}$", "$x\\in X(k)$"],
 ["ch15 的 Lie-! 余代数与 Koszul 对偶"],
 ["无编号公式；定点处的叠商照抄"],
 ["不证 §9"],
 ["向 §9 提供 Theorem 8.10.1"]),
"ch17": ("$P=G$ 的等价证明",
 ["用 Theorem 8.10.1 把球面 Hecke 范畴化到 $\\mathrm{End}$ 代数",
  "比较环面情形（§7）已证的 $\\phi_T$，推出 $\\phi_G$ 为同构",
  "完成 Theorem 6.6.1（$P=G$）"],
 ["无新定义（复用 §7–§8）"],
 ["$\\mathrm{End}_{D(LG)\\text{-}\\mathsf{mod}}$", "$\\phi_G$", "$\\phi_T$"],
 ["ch14 的环面定理、ch16 的定点定理"],
 ["无编号公式；交换方块照抄"],
 ["不处理 proper $P$"],
 ["为 §10 提供 Theorem 6.6.1"]),
"ch18": ("真抛物子群情形：由 6.6.1 与 [Ras16] 推出 6.12.3",
 ["Prop 10.1.1：(10.1.1) 的像落在可及 Whittaker 范畴，且把单位送到正则双模",
  "用 Jacquet 函子与 $L^+G$-不变量比较，把 6.6.1 提升为 6.12.3",
  "完成全文主定理；指出 proper $P$ 对 [Ras16] 与在研工作的依赖"],
 ["真抛物子群"],
 ["$D(L^+G\\backslash LG)$", "$O_{\\check G}$", "$\\mathrm{Av}_{LN^-,\\psi}$"],
 ["ch17 的 Theorem 6.6.1"],
 ["(10.1.1) 及编号公式照抄"],
 ["不重证 6.6.1"],
 ["全文完成"]),
}


def main():
    plan = json.load(open(os.path.join(WORK, "chunks.json"), encoding="utf-8"))
    os.makedirs(CDIR, exist_ok=True)
    for ch in plan:
        cid = ch["id"]
        theme, asserts, defs, notation, deps, formulas, excl, down = C[cid]
        lines = []
        lines.append(f"# 译前契约 {cid}（p{ch['from']:03d}–p{ch['to']:03d}）\n")
        lines.append("> 用途：开工之前把这一块的接口定死，只审这张卡，不审全文。")
        lines.append("> 规则：不允许「见原文」；留空字段 gate 不认；`状态: 已审` 才准动笔。")
        lines.append("> 依据：11_资源受限路线_v1.md §2（冻结接口 + 审阅前移的零预算版）。\n")
        lines.append(f"- 块范围: p{ch['from']:03d}–p{ch['to']:03d}（TeX 行 {ch['lines'][0]}–{ch['lines'][1]}，约 {ch['tokens']:,} tok）")
        lines.append(f"- 章节: {ch['section']}")
        lines.append(f"- 一句话主题: {theme}")
        lines.append("- 本块断言清单（可独立检查的结论，一条一行）:")
        for a in asserts:
            lines.append(f"  - {a}")
        lines.append("- 关键定义（本块首次出现的概念；必须同步进 work/definitions.tsv）:")
        for d in defs:
            lines.append(f"  - {d}")
        lines.append("- 记号约定（易混、易漏，尤其是原文默认省略的）:")
        for n in notation:
            lines.append(f"  - {n}")
        lines.append("- 前提与依赖（上一块给了什么、本块必须接受的假设）:")
        for d in deps:
            lines.append(f"  - {d}")
        lines.append("- 公式与图清单（编号 → 处理方式：重排/照抄/裁图）:")
        lines.append(f"  - {formulas}：全部照抄，不改写、不重编号；交换图保持原环境")
        lines.append("- 明确不做的（本块不展开、不引入的概念——防路线漂移）:")
        lines.append(f"  - {excl}")
        lines.append("- 下游接口（下一块需要本块产出什么）:")
        lines.append(f"  - {down}")
        lines.append("- 状态: 已审")
        lines.append("- 审阅: lead 2026-12-05")
        lines.append("")
        open(os.path.join(CDIR, cid + ".md"), "w", encoding="utf-8", newline="\n").write("\n".join(lines))
    print("已写", len(plan), "张契约卡")


if __name__ == "__main__":
    main()
