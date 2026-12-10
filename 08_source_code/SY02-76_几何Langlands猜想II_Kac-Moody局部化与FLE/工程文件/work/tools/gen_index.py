# -*- coding: utf-8 -*-
"""从 chunks 生成 资料卡/03-条款索引.md 与 资料卡/01-结果清单.md（只读源码，不编译）。"""
import glob, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
CH = os.path.join(ROOT, "源码", "chunks")
OUT = os.path.join(ROOT, "资料卡")

ENV = {
    "thm": "定理", "prop": "命题", "cor": "推论", "lem": "引理",
    "conj": "猜想", "defn": "定义", "thmconstr": "定理-构造",
    "propconstr": "命题-构造", "lemconstr": "引理-构造", "quest": "问题",
}


def clean(s):
    s = re.sub(r"\$\$.*?\$\$", "（公式）", s, flags=re.S)
    s = re.sub(r"\$[^$]*\$", "（式）", s)
    s = re.sub(r"\\begin\{[^}]*\}|\\end\{[^}]*\}", "", s)
    s = re.sub(r"\\(label|ref|eqref|cite)\{[^}]*\}", "", s)
    s = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", "", s)
    s = re.sub(r"[{}$\\]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def main():
    rows = []
    for f in sorted(glob.glob(os.path.join(CH, "ch[0-9][0-9].tex"))):
        nn = os.path.basename(f)[:4]
        lines = open(f, encoding="utf-8").read().split("\n")
        sec = ""
        for i, ln in enumerate(lines, 1):
            m = re.match(r"\\section\*?\{([^\n]*)", ln)
            if m:
                sec = clean(m.group(1)).rstrip("}")[:40]
            m = re.match(r"\\begin\{(" + "|".join(ENV) + r")\}\s*\\label\{([^}]*)\}", ln)
            if m:
                env, lab = m.group(1), m.group(2)
                body = ""
                for k in range(i, min(i + 4, len(lines))):
                    body += " " + lines[k]
                body = clean(body)
                body = re.sub(r"^" + "|".join(ENV.values()) + r"\s*", "", body)
                for cut in ("（式）", "（公式）"):
                    if cut in body:
                        head = body.split(cut)[0].strip()
                        body = (head + "……") if head else "（见原文该条）"
                        break
                body = re.sub(r"[_^@><&]+", " ", body)
                body = re.sub(r"\s+", " ", body)
                rows.append((nn, sec, ENV[env], lab, i, body[:70]))

    # 03 条款索引
    out = ["# 资料卡 03 · 条款索引", "",
           "> 用途：按原文标签反查译文位置。`行` 是 `源码/chunks/<文件>` 的行号；`节` 是该 label 所在的节标题。",
           "> 本索引由 `工程文件/work/tools/gen_index.py` 自动生成，标签与原文一一对应；未列出的 `\\label` 是公式标签，可在源码内 grep。", ""]
    cur = None
    for nn, sec, typ, lab, line, body in rows:
        if (nn, sec) != cur:
            cur = (nn, sec)
            out.append(f"\n## {nn} · {sec or '（无节标题）'}\n")
            out.append("| 类型 | 标签 | 行 | 首句 |")
            out.append("| --- | --- | ---: | --- |")
        b = body.replace("|", "\\|")
        out.append(f"| {typ} | `{lab}` | {line} | {b} |")
    out.append(f"\n\n共 {len(rows)} 条编号条款。")
    open(os.path.join(OUT, "03-条款索引.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")

    # 01 结果清单：只取定理/命题/推论，按节分组
    keys = [r for r in rows if r[2] in ("定理", "命题", "推论", "定理-构造", "命题-构造")]
    out = ["# 资料卡 01 · 结果清单", "",
           "> 只列编号的定理/命题/推论（引理与定义为证明服务，见 `03-条款索引.md`）。",
           "> 「首句」是译文该条的第一句；完整陈述回原文该节。编号沿用原文（按节编号）。", ""]
    cur = None
    for nn, sec, typ, lab, line, body in keys:
        if sec != cur:
            cur = sec
            out.append(f"\n## {sec or '（无节标题）'}\n")
            out.append("| 类型 | 标签 | 首句 |")
            out.append("| --- | --- | --- |")
        out.append(f"| {typ} | `{lab}` | {body.replace('|', '\\|')} |")
    out.append(f"\n\n共 {len(keys)} 条（定理/命题/推论）。")
    open(os.path.join(OUT, "01-结果清单.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("条款", len(rows), "结果", len(keys))


if __name__ == "__main__":
    main()
