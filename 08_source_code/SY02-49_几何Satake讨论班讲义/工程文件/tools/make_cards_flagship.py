# -*- coding: utf-8 -*-
"""生成 satake17 的两张旗舰卡（几何 Satake 定理、Mirković–Vilonen 定理）。

用法：python 工程文件/tools/make_cards_flagship.py
输出：datasets/satake17/cards/{concepts,derivations}/*.json
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]          # 工程文件/tools/*.py -> gitee_shuyi
CARDS = REPO / "datasets/satake17/cards"

SAT = {
    "id": "satake17/concept/geometric-satake",
    "type": "concept",
    "title": r"几何 Satake 定理",
    "aliases": ["geometric Satake theorem", "几何 Satake 等价"],
    "track": "O",
    "summary": r"约化群 $G$ 的仿射 Grassmann 簇上 $G(O)$-等变反常层范畴，在卷积下对称幺半，并经纤维函子 $H^\bullet$ 等价于对偶群 $G^\vee$ 的有限维表示范畴。",
    "question": r"几何 Satake 定理为什么是从 $G$ 到 $G^\vee$ 的桥？",
    "definition": {
        "text": r"设 $G$ 是域 $k$ 上的约化群。$G$ 的仿射 Grassmann 簇 $G(K)/G(O)$ 上 $G(O)$-等变反常层构成的范畴，在卷积下是对称幺半范畴，连同纤维函子 $H^\bullet(-)$，作为对称幺半范畴等价于 $(\mathrm{Rep}^{\mathrm{fd}}G^\vee,\otimes)$，其中 $G^\vee$ 是 Langlands 对偶群；并且纤维函子就是到 $\mathrm{Vect}_k$ 的遗忘函子。",
        "notation": r"$\mathrm{Sat}_G:=P_{G(O)}(Gr_G)$，$Gr_G=G(K)/G(O)$，$K$ 是 $\mathbb F_p((t))$ 型完备离散赋值域，$O$ 为其整数环。",
    },
    "key_points": [
        r"两侧都是对称幺半范畴：左侧张量积是卷积 $\star$，单位元为 $IC_{e_0}$；右侧是 $\mathrm{Rep}^{\mathrm{fd}}G^\vee$ 与通常的 $\otimes$。",
        r"纤维函子 $H^\bullet(-)$ 对应遗忘函子——这正是 Tannaka 重构的输入，所以定理顺带给出 $G^\vee$ 的「来源」，而不只是陈述两个范畴同构。",
        r"定理对任意系数环 $R$ 成立；代数几何仍在 $\mathbb C$ 上做，$k$ 只是「表示取在哪个环上」的记号（原文脚注同名，见 04 勘误）。",
        r"$K$ 取 $\mathbb F_p((t))$ 一类局部域，绝不是 $\mathbb Q_p$ 或 $\mathbb Z_p$；$p$ 进版本是另外的结果（原文提到 Scholze）。",
        r"$GL_1$ 情形退化为 $Gr\simeq\mathbb Z$、$\mathrm{Sat}_{GL_1}\simeq\mathrm{GrVect}\simeq\mathrm{Rep}\,G_m$，即 Fourier 变换把 $\mathbb Z$ 上的函数换成 $S^1$ 的表示。",
    ],
    "formulas": [
        r"\mathrm{Sat}_G=P_{G(O)}(G(K)/G(O))\;\simeq\;(\mathrm{Rep}^{\mathrm{fd}}G^\vee,\otimes)",
        r"H^\bullet:\mathrm{Sat}_G\longrightarrow\mathrm{Vect}_k\quad\text{对应遗忘函子}",
        r"Gr_{GL_1}\simeq\mathbb Z,\qquad \mathrm{GrVect}\simeq\mathrm{Rep}\,G_m",
    ],
    "theorems": [
        {
            "name": r"几何 Satake（定理 1.1）",
            "statement": r"约化群 $G$ 的 $G(O)$-等变反常层范畴 $(\mathrm{Sat}_G,\star)$ 与 $(\mathrm{Rep}^{\mathrm{fd}}G^\vee,\otimes)$ 对称幺半等价，且 $H^\bullet$ 对应遗忘函子。",
            "proof": {
                "status": "cited",
                "gap_note": r"本讲只陈述。证明在 §12：先用 Tannaka 重构得到某个 $\widetilde G=\mathrm{Aut}^\otimes(H^\bullet)$，再用 Borel–环面塔与 Mirković–Vilonen 定理把它认成 $G^\vee$。",
            },
            "source": "A p.1",
        }
    ],
    "pitfalls": [
        r"底本定理 1.1 的脚注把底域 $k$ 又用作系数环（\"arbitrary ring $k$\"），正文与脚注同名；译文脚注按原意写作 $R$，读原文时不要以为底域可以随便换。",
        r"$G(K)/G(O)$ 里的 $K$ 不是「任意域扩张」：必须是完备离散赋值域（如 $\mathbb F_p((t))$、$\mathbb C((t))$），否则 $Gr_G$ 的 ind-概形结构不成立（见 §3）。",
        r"原文在例 1.2 前把紧群 $SU_n$ 与复化群 $GL_n,SL_n,PGL_n,Sp_n$ 并列（\"complexifications of compact groups\"），$SU_n$ 本身不是复化；读时按上下文理解。",
    ],
    "related": [
        "satake17/concept/langlands-dual-group",
        "satake17/concept/satake-category",
        "satake17/deriv/tannaka-recover-G",
        "satake17/concept/mirkovic-vilonen",
    ],
    "sources": [
        {
            "text": "A",
            "section": "§1",
            "pages": [1, 2],
            "anchor": "A p.1",
            "quote": "Let G be a reductive group over a ﬁeld k.",
        }
    ],
    "rights": "rewritten",
    "status": "dev",
    "provenance_note": r"据底本 p.1 定理 1.1 与译注本 §1 改写；$k$/$R$ 同名、$SU_n$ 并列两处已登记在 `资料卡/04-术语文献勘误.md`。",
}

MV = {
    "id": "satake17/deriv/mv-homology",
    "type": "derivation",
    "title": r"Mirković–Vilonen：$H^\bullet_c(S_\nu;IC_\mu)$ 的集中与分支计数",
    "track": "F",
    "summary": r"用岩泽分解把 $Gr_G$ 上的上同调拆成半无限轨道上的紧支上同调，得到 Mirković–Vilonen 定理四条的推导骨架。",
    "question": r"为什么 $H^\bullet_c(S_\nu;IC_\mu)$ 只在度 $\langle2\rho,\nu\rangle$ 上非零，且其维数等于分支数？",
    "goal": r"从岩泽分解与反常层的支撑估计出发，把定理 12.12 的四条结论拆成可检查的步骤。",
    "setup": [
        r"$S_\nu:=LU\cdot t^\nu L^+G$ 是半无限轨道，$Gr_{\le\mu}=\coprod_{\nu\le\mu}(S_\nu\cap Gr_{\le\mu})$（岩泽分解，无限维、无限余维）。",
        r"$IC_\mu$ 是 $Gr_\mu$ 的相交复形，支撑在 $Gr_{\le\mu}$ 上；$S_\nu\cap Gr_{\le\mu}$ 是有限维代数簇。",
        r"$b:Gr_B\to Gr_G$、$t:Gr_B\to Gr_T$ 是 Bott–Samelson 消解与投影；$(t_!b^*A)_\nu=H^\bullet_c(S_\nu;A)$。",
    ],
    "steps": [
        {
            "no": 1,
            "text": r"把 $Gr_{\le\mu}$ 按岩泽分解切成 $S_\nu\cap Gr_{\le\mu}$ 的并，并注意 $S_\nu$ 沿 $LU$ 方向是仿射空间丛。",
            "why": r"岩泽分解给出 Schubert 簇的「半无限胞腔」分解，使紧支上同调可以逐块计算；这是全部计算的几何基础。",
            "locator": "A p.34",
            "provenance": "A",
        },
        {
            "no": 2,
            "text": r"说明 $S_\nu\cap Gr_\mu\ne\varnothing$ 当且仅当 $t^\nu\in Gr_{\le\mu}$（即 $\nu\le\mu$），且此时该交是纯维 $\langle2\rho,\nu+\mu\rangle$。",
            "why": r"$G(O)$-轨道与半无限轨道的相对位置由支配余权偏序控制；维数由 $Gr_\mu$ 的切空间计算（命题 4.8）搬到半无限情形。",
            "locator": "A p.34",
            "provenance": "A",
        },
        {
            "no": 3,
            "text": r"对 $A=IC_\mu$ 用支撑估计：$H^k_c(S_\nu;IC_\mu)$ 的支撑维数给出上界，从而除 $k=\langle2\rho,\nu\rangle$ 外全为零。",
            "why": r"$IC_\mu$ 在 $Gr_{\le\mu}$ 之外没有支撑，而 $S_\nu\cap Gr_{\le\mu}$ 的维数恰好是 $\langle2\rho,\nu+\mu\rangle$；反常层的消失估计把「维数上界」翻译成「上同调度集中」。",
            "locator": "A p.34",
            "provenance": "A",
        },
        {
            "no": 4,
            "text": r"最高度那一项 $H^{\langle2\rho,\nu\rangle}_c(S_\nu;IC_\mu)$ 的维数等于 $S_\nu\cap Gr_{\le\mu}$ 的不可约分支数。",
            "why": r"最高度上同调由 $IC_\mu$ 在光滑点的常值层贡献，每个不可约分支贡献一个一维空间；这是「分支数」结论的来源。",
            "locator": "A p.34",
            "provenance": "B",
        },
        {
            "no": 5,
            "text": r"把各 $\nu$ 的贡献拼起来，得 $H^k(Gr_G;A)\cong\bigoplus_{\nu:\langle2\rho,\nu\rangle=k}H^k_c(S_\nu;A)$。",
            "why": r"岩泽分解是集合论上的不交并，紧支上同调对不交并取直和；这一步把「整体上同调」化为「半无限轨道上的可算量」。",
            "locator": "A p.34",
            "provenance": "A",
        },
    ],
    "result": r"MV 定理四条：非空判据、集中度 $\langle2\rho,\nu\rangle$、分支计数、整体上同调的直和分解；这四条合起来给出 $X^*(\widetilde T)\cong X_*(T)^+$，是把 $\widetilde G$ 认成 $G^\vee$ 的定量输入。",
    "gaps": [
        r"第 4 步的「每个分支贡献一维」原文只给一句话，本卡补成「最高度由光滑点常值层给出」的论证；严格写法需用 $IC$ 的局部结构（BBD 关于最高权部分的描述），本卡未展开。",
        r"第 3 步的支撑估计用的是「反常层在 $Gr_{\le\mu}$ 外为零 + 维数上界」，原文写作「标准估计」；本卡把它写全，但未逐项验证 $S_\nu\cap Gr_{\le\mu}$ 的维数公式。",
    ],
    "pitfalls": [
        r"$S_\nu$ 是无限维的（$LU$ 无限维），所以不能直接对它用有限维的维数公式；所有维数都是「沿 $LU$ 方向约化后」的有限维交 $S_\nu\cap Gr_{\le\mu}$ 的维数。",
        r"定理 12.12(2) 的 $(t_!b^*A)_\nu=H^\bullet_c(S_\nu;A)$ 是「按 $\nu$ 分次」，不是「按 $T$-权分次」；原文脚注 37 的群同构 $(Gr_T)_{\mathrm{red}}\cong X_*(T)$ 是这里的隐含前提。",
        r"岩泽分解中的并是无限并，不能与紧支上同调随意交换；原文用的是「每个 $S_\nu$ 上的层已被 $L^+G$ 的紧性控制」这一事实。",
    ],
    "related": [
        "satake17/concept/mirkovic-vilonen",
        "satake17/deriv/tannaka-recover-G",
        "satake17/concept/satake-category",
    ],
    "sources": [
        {
            "text": "A",
            "section": "§12",
            "pages": [34, 34],
            "anchor": "A p.34",
            "quote": "Let Sν := LU · tνL+G. The Iwasawa decomposition is a stratiﬁcation",
        }
    ],
    "rights": "rewritten",
    "status": "dev",
    "provenance_note": r"据底本 p.34 定理 12.12 与译注本 §12 改写；第 4、5 步的补证标为 B/C 级，见 `工程文件/reports/`。",
}


def main() -> None:
    (CARDS / "concepts").mkdir(parents=True, exist_ok=True)
    (CARDS / "derivations").mkdir(parents=True, exist_ok=True)
    for card, sub in ((SAT, "concepts"), (MV, "derivations")):
        slug = card["id"].rsplit("/", 1)[-1]
        p = CARDS / sub / f"{slug}.json"
        p.write_text(json.dumps(card, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
        print("wrote", p)


if __name__ == "__main__":
    main()
