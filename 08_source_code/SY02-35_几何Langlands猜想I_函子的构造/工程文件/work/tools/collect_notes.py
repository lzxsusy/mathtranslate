# -*- coding: utf-8 -*-
"""汇总各分块里的 yizhu 译注，生成 成品/译注汇总.md。

用法（工程根目录下）：
  python 工程文件/work/tools/collect_notes.py
"""
import io, os, re, glob

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
CHUNKS = os.path.join(ROOT, "源码", "chunks")
OUT = os.path.join(ROOT, "成品", "译注汇总.md")

# 分块 → 原文页范围（与 BRIEF 的分块表一致）
PAGES = {
    "ch01": "p.1–5", "ch02": "p.6–10", "ch03": "p.11–15",
    "ch04": "p.16–20", "ch05": "p.21–25", "ch06": "p.26–30",
    "ch07": "p.31–35", "ch08": "p.36–40", "ch09": "p.41–43",
}

YIZHU = re.compile(r"\\begin\{yizhu\}(.*?)\\end\{yizhu\}", re.S)
SOURCE = re.compile(r"\[(来源|译者按|依据)[：:](.*)\]\s*$", re.S)

MACROS = {
    "Dmodh": "D-mod^{1/2}", "Dmod": "D-mod", "Bun": "Bun", "LSBr": "LS^{Betti,restr}",
    "LSB": "LS^{Betti}", "LSr": "LS^{restr}", "LS": "LS", "LG": "^L G", "LT": "^L T",
    "Lg": "^L g", "QCoh": "QCoh", "IndCoh": "IndCoh", "Nilp": "Nilp", "Coh": "Coh",
    "coeff": "coeff", "Vect": "Vect", "Rep": "Rep", "Ran": "Ran", "Whit": "Whit",
    "Eis": "Eis", "Mir": "Mir", "Sat": "Sat", "CC": "CC", "oblv": "oblv",
    "Poinc": "Poinc", "Spec": "Spec", "Gm": "G_m", "Ga": "G_a", "pt": "pt",
    "det": "det", "Gamma": "Γ", "Psi": "Ψ", "xi": "ξ", "mu": "μ", "otimes": "⊗",
    "simeq": "≃", "to": "→", "mapsto": "↦", "omega": "ω", "oplus": "⊕",
}


def strip_tex(s: str) -> str:
    s = s.replace("\\\\", "\n")
    for k, v in MACROS.items():
        s = re.sub(r"\\" + k + r"(?![A-Za-z])", v, s)
    s = re.sub(r"\\[a-zA-Z]+\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\[a-zA-Z]+", "", s)
    s = s.replace("{", "").replace("}", "").replace("$", "")
    return re.sub(r"[ \t]+", " ", s).strip()


def main():
    lines = ["# 译注汇总", "",
             "本文件由 `工程文件/work/tools/collect_notes.py` 从 `源码/chunks/*.tex` 自动汇总，",
             "按分块顺序编号；每条译注保留原始出处标记（`[来源：…]` 或 `[译者按（无外部依据）：…]`）。", "",
             "编号形如 `N-k`，其中 `N` 为分块序号、`k` 为该块内序号。", ""]
    total = 0
    for path in sorted(glob.glob(os.path.join(CHUNKS, "*.tex"))):
        cid = os.path.splitext(os.path.basename(path))[0]
        text = io.open(path, encoding="utf-8").read()
        notes = YIZHU.findall(text)
        n = int(re.sub(r"\D", "", cid) or 0)
        lines.append(f"## {cid}（原文 {PAGES.get(cid, '—')}）")
        lines.append("")
        if not notes:
            lines.append("（本块无译注）")
            lines.append("")
            continue
        for k, note in enumerate(notes, 1):
            body = strip_tex(note)
            m = SOURCE.search(body)
            head = f"**{n}-{k}**"
            if m:
                body = body[: m.start()].strip() + f"（{m.group(2).strip()}）"
            lines.append(f"- {head} {body}")
            total += 1
        lines.append("")
    lines.append(f"---")
    lines.append("")
    lines.append(f"合计 {total} 条译注。")
    io.open(OUT, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
    print(f"wrote {OUT}: {total} notes")


if __name__ == "__main__":
    main()
