# -*- coding: utf-8 -*-
"""Apply audit list-B fixes to survey sources (v2.0.6)."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]

EDITS = []


def E(path, old, new):
    EDITS.append((path, old, new))


# ---------------- s1-rosetta.md ----------------
E("s1-rosetta.md",
  r"其中 $\mathrm{Jac}(X)$ 是 $2g$ 维复环面，实同构于 $(S^1)^{2g}$〔BZ26 §2.2.1 p.9〕。",
  r"其中 $\mathrm{Jac}(X)$ 是复维 $g$ 的阿贝尔簇（作为实拓扑群是 $2g$ 维环面 $(S^1)^{2g}$）〔BZ26 §2.2.1 p.9〕。严格说，作为叠 $\mathrm{Bun}_{\mathbb{G}_m}$ 还带有 $\mathbb{G}_m$ 的自同构；$\mathbb{Z}\times\mathrm{Jac}(X)$ 是其忽略自同构后的粗化/刚性化层面，BZ26 指出在 Jacobian 情形忽略这同一个 $\mathbb{C}^\times$ 是无害的〔BZ26 §2.2.2 p.9–10〕。")

E("s1-rosetta.md",
  r"其中 $\sigma_x$ 是 $\sigma$ 在 $x$ 处的局部单值。这个「特征性 + 相容性」",
  r"其中 $\sigma_x$ 是 $\sigma$ 在点 $x$ 处的**纤维（求值）**：谱作用把表示 $V$ 送到 $\mathrm{Loc}_{\hat G}$ 上的局部常值族，其在局部系统 $E$ 处的纤维为 $(V)_E|_x$〔BZ26 §3.2 p.15–16 脚注 7；SCH26 定理 2.7 p.16〕。这个「特征性 + 相容性」")

E("s1-rosetta.md",
  r"可以看见「特征值 = 局部单值」是怎么落地的",
  r"可以看见「特征值 = 纤维求值」是怎么落地的")

E("s1-rosetta.md",
  r"乘以 $\sigma$ 在 $x$ 处的局部单值。一个范畴等价的整个内容",
  r"乘以 $\sigma$ 在 $x$ 处的纤维求值。一个范畴等价的整个内容")

# ---------------- s2-statement.md ----------------
E("s2-statement.md",
  r"最后交代两个函子的名字，避免读文献时混淆：$L_G$ 是 Langlands 函子（自守 → 谱），它的右伴随通常记作 $L_G^R$，在文献中也叫粗 Langlands 函子的导出版本；",
  r"最后交代几个函子的名字，避免读文献时混淆：$L_G$ 是 Langlands 函子（自守 → 谱），de Rham 情形其定义域是完整的 $D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)$、靶是 $\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$〔GLC I §0.1.2–0.1.4〕。粗 Langlands 函子 $L_G^{\mathrm{coarse}}$ **不是**「$L_G$ 的右伴随」：它一方面由 $\Psi_{\mathrm{Nilp},\{0\}}\circ L_G\simeq L_G^{\mathrm{coarse}}$ 给出（$\Psi$ 是忘记幂零支撑的粗化函子），另一方面是谱作用温度化函子 $L^L_{G,\mathrm{temp}}:\mathrm{QCoh}(\mathrm{LocSys}_{\hat G})\to D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)_{\mathrm{temp}}$ 的右伴随〔GLC I §1.4.5〕。$L_G$ 自己的右伴随是另一个函子 $L_G^R$，在 ambidexterity（GLC IV）里出现；")

E("s2-statement.md",
  r"$G=\mathrm{GL}_n$ 时 $\mathrm{Bun}_{G}$ 按度数分解为 $\mathbb{Z}$ 个连通分支，每个分支是有限型叠；",
  r"$G=\mathrm{GL}_n$ 时 $\mathrm{Bun}_{G}$ 按度数分解为 $\mathbb{Z}$ 个连通分支，每个分支局部有限型但**不**拟紧（存在由逐次扩张形成的无穷「尾巴」，Harder–Narasimhan 分层让丛逃向无穷）〔BZ26 §2.2.2 p.9–10〕；")

E("s2-statement.md",
  r"谱侧要用的锥 $\mathrm{Nilp}\subset T^*\mathrm{LocSys}_{\hat G}$ 是「整体幂零锥」：把 Hitchin 纤维化写在 $\mathrm{LocSys}_{\hat G}$ 上，取 Hitchin 映射的零纤维；它的一个分量就是 $\mathrm{Bun}_{\hat G}$ 的零截面，而整个 $\mathrm{LocSys}_{\hat G}$ 在 Hitchin 底上退化到它〔BZ26 §4.1 p.18–19〕。",
  r"谱侧要用的锥 $\mathrm{Nilp}\subset T^*\mathrm{LocSys}_{\hat G}$ 是「整体幂零锥」，它的自然栖息地其实是 Higgs 侧：Hitchin 纤维化定义在 $\mathrm{Higgs}_{\hat G}=T^*\mathrm{Bun}_{\hat G}$ 上，$\mathrm{Nilp}=\mathrm{Hitch}^{-1}(0)$ 是其中的整体幂零锥（零截面 $\mathrm{Bun}_{\hat G}$ 是它的一个不可约分量）；$\mathrm{LocSys}^{\mathrm{dR}}_{\hat G}$ 通过 $\mathbb{C}^\times$-退化极限落入 $\mathrm{Higgs}_{\hat G}$，锥沿此退化被搬到 $T^*\mathrm{LocSys}_{\hat G}$〔BZ26 §4.1 p.18–19〕。")

E("s2-statement.md",
  r"更关键的是，主定理覆盖所有对象，不只是不可约对象：可约局部系统对应的是谱侧的非摩天层，它们的纤维维数大于一。把主定理读成「不可约 ↔ 不可约」会丢掉 Eisenstein 现象",
  r"更关键的是，主定理覆盖所有对象，不只是不可约对象：可约局部系统仍是 $\mathrm{LocSys}_{\hat G}$ 中的一个参数点，对应的 Hecke 特征层在谱侧是更一般的对象，不必是摩天层；可约性与「尖点/非尖点」的关系需要更细的局部–整体分析，本页不展开。把主定理读成「不可约 ↔ 不可约」会丢掉 Eisenstein 现象")

E("s2-statement.md",
  r"把它算一遍，可以看到「谱参数 = 局部单值」这句话的精确含义。",
  r"把它算一遍，可以看到「谱参数 = 点 $x$ 处的纤维求值」这句话的精确含义。")

E("s2-statement.md",
  r"Hecke 特征性在这里就是：对每个 $x$，Hecke 函子作用在 $\mathrm{Aut}_\sigma$ 上等于乘以 $\sigma$ 在 $x$ 处的单值。",
  r"Hecke 特征性在这里就是：对每个 $x$，Hecke 函子作用在 $\mathrm{Aut}_\sigma$ 上等于乘以 $\sigma$ 在 $x$ 处的纤维求值。")

E("s2-statement.md",
  r"再往下一步：$\mathrm{QCoh}((\mathbb{C}^\times)^{2g})$ 是 $\mathbb{Z}^{2g}$-分次的向量空间范畴，Fourier–Mukai 把度数方向的平移变成与一个坐标的特征相乘",
  r"再往下一步：$\mathrm{Rep}(\mathbb{Z}^{2g})$（即 $\mathbb{Z}^{2g}$-分次的向量空间范畴）经 Fourier–Mukai 与 $\mathrm{QCoh}((\mathbb{C}^\times)^{2g})$ 等价，Fourier–Mukai 把度数方向的平移变成与一个坐标的特征相乘")

E("s2-statement.md",
  '    I -- "L_G^R（粗函子）" --> D',
  '    I -- "L_G^R（右伴随）" --> D')

# ---------------- s3-proof.md ----------------
E("s3-proof.md",
  r"**第 4 步 · 选对子范畴（§3，p.19–23）**。全 $D(\mathrm{Bun}_G)$ 太大，几何 Langlands 对全范畴并不成立〔SCH26 §3 p.21〕。",
  r"**第 4 步 · 选对子范畴（§3，p.19–23）**。先说要选什么：de Rham 情形自守侧取的是**完整**的 $D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)$——SCH26 明说这里「不取 (ind-)holonomic 子范畴」〔SCH26 §3 p.23〕；需要取子范畴的是 Betti/étale 情形，那里正确的自守范畴是 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)\subset D(\mathrm{Bun}_G)$〔SCH26 §2 p.17；§3 p.22〕。")

E("s3-proof.md",
  r"结论先行：主定理只在 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$ 上成立，而这个子范畴有三种等价刻画；",
  r"结论先行：主定理在 de Rham 情形定义在完整的 $D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)$ 上；在 Betti/étale 情形，正确的自守范畴取 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$，这个子范畴有三种等价刻画；")

E("s3-proof.md",
  r"为什么全范畴不行，可以给一个直观理由（严格地说，这不构成证明）：",
  r"为什么 Betti/étale 情形缩小范畴不会漏掉对象，可以给一个直观理由（严格地说，这不构成证明）：")

E("s3-proof.md",
  r"Betti 情形整个 $D(\mathrm{Bun}_G)$ 本身就是 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$〔SCH26 注 2.9 p.17〕，于是 Hecke-lisse 条件对全范畴成立、不再有筛选作用；而 prim 是更强的有限性条件——$S^1$ 的例子说明，一个对象可以在每点都有无穷维茎却不违反 Hecke-lisse。",
  r"Betti 情形下 BZN 隔离出的正确范畴正是 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$，它是 $D(\mathrm{Bun}_G)$ 的真全子范畴〔SCH26 §2 p.17；§3 p.22〕；在该子范畴上幂零奇异支撑与 Hecke-lisse 等价，故 Hecke-lisse 不再额外筛选，而 prim 是更强的有限性条件——$S^1$ 的例子说明，一个对象可以在每点都有无穷维茎却不违反 Hecke-lisse。")

# ---------------- s4-physics.md ----------------
E("s4-physics.md",
  r"于是 $g^{2}=4\pi$ 是自对偶点：$W$ 玻色子的质量 $m_W=gv$ 与磁单极子的质量 $m_{\text{mon}}=(4\pi/g)v$ 在此相等，都等于 $\sqrt{4\pi}\,v$〔KW06 §2, p.6–15〕。",
  r"于是 $g^{2}=4\pi$ 是自偶点：$W$ 玻色子的质量 $m_W=gv$ 与磁单极子的质量 $m_{\text{mon}}=(4\pi/g)v$ 在此相等，都等于 $\sqrt{4\pi}\,v$〔KW06 §2, p.6–15〕。（这里 $SU(2)$ 的 Langlands 对偶群是 $SO(3)=PSU(2)$，所以 $G$ 与 $\hat G$ 在 Lie 代数层面相同、整体形式不同〔KW06 §1, p.2–5；§2, p.6–15〕。）")

# ---------------- apply ----------------
def apply():
    mode = sys.argv[1] if len(sys.argv) > 1 else "apply"
    misses = []
    for fname, old, new in EDITS:
        p = HERE / fname
        t = p.read_text(encoding="utf-8")
        n = t.count(old)
        if n != 1:
            misses.append((fname, n, old[:60]))
            continue
        if mode == "apply":
            p.write_text(t.replace(old, new), encoding="utf-8")
        print(f"{fname}: {'OK' if n == 1 else 'MISS(%d)' % n} :: {old[:40]}")
    if misses:
        print("MISSES:", len(misses))
        for m in misses:
            print("  ", m)
    else:
        print("MISSES: 0")

    if mode != "apply":
        return

    # card fix
    cp = REPO / "datasets/benzvi_glc/cards/concepts/picard-jacobian.json"
    card = json.loads(cp.read_text(encoding="utf-8"))
    card["summary"] = "Pic(C) ≅ Z × Jac(C)；Jac(C) 是复维 g 的阿贝尔簇（作为实拓扑群是环面 (S^1)^{2g}）。作为叠 Bun_{G_m} 还带 G_m 自同构，Z×Jac 是粗化层面的写法。"
    card["question"] = "为什么 \\(\\operatorname{Pic}(C)\\) 会分裂成度数 \\(\\mathbb Z\\) 与 Jacobian 两部分，\\(\\operatorname{Jac}(C)\\) 的复维 \\(g\\)（实维 \\(2g\\)）从哪里来？"
    cp.write_text(json.dumps(card, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("card: picard-jacobian updated")


if __name__ == "__main__":
    apply()
