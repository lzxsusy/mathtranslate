# -*- coding: utf-8 -*-
"""解析 Li-Nadler 底本 tex：剥离 comment 环境，抽出节/小节/编号条目/标签编号/页码区间。

输出 工程文件/work/items.json
"""
import json
import re
from pathlib import Path

B = chr(92)          # 单个反斜杠字符


def E(s):
    return re.escape(s)


SRC = Path("C:/Users/admin/Downloads/_tasks/sy02129_src/uniformization_elliptic.tex")
PDF = Path("C:/Users/admin/Desktop/数译发布/langlands_src/li-nadler-uniformization-2021.pdf")
ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "工程文件" / "work" / "items.json"

ENVS = ["thm", "prop", "lem", "cor", "defn", "defnprop", "eg", "no",
        "rmk", "head", "cons", "conj", "claim"]
KIND_ZH = {"thm": "定理", "prop": "命题", "lem": "引理", "cor": "推论", "defn": "定义",
           "defnprop": "定义-命题", "eg": "例", "no": "记号", "rmk": "注", "head": "小标题",
           "cons": "构造", "conj": "猜想", "claim": "断言"}


def strip_comment_env(t):
    beg, end = B + "begin{comment}", B + "end{comment}"
    out, pos = [], 0
    while True:
        i = t.find(beg, pos)
        if i < 0:
            out.append(t[pos:])
            break
        out.append(t[pos:i])
        j = t.find(end, i)
        if j < 0:
            pos = len(t)
            break
        pos = j + len(end)
    return "".join(out)


def strip_pct(t):
    clean = []
    for ln in t.splitlines():
        out, i = [], 0
        while i < len(ln):
            if ln[i] == "%" and (i == 0 or ln[i - 1] != B):
                break
            out.append(ln[i])
            i += 1
        clean.append("".join(out))
    return "\n".join(clean)


def brace_arg(s, i):
    depth, j = 0, i
    while j < len(s):
        if s[j] == "{":
            depth += 1
        elif s[j] == "}":
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
    return s[i + 1:], len(s)


def pdf_pages():
    import fitz
    doc = fitz.open(str(PDF))
    texts = [p.get_text("text") for p in doc]
    doc.close()
    return texts


def main():
    raw = SRC.read_text(encoding="utf-8", errors="replace")
    t = strip_pct(strip_comment_env(raw))
    i0 = t.find(B + "begin{document}")
    body = t[i0:]
    off = i0

    toks = []
    sec_re = re.compile(E(B) + r"(section|subsection|subsubsection)\*?" + E("{"))
    for m in sec_re.finditer(body):
        toks.append((m.start(), m.group(1), m.end()))
    env_re = re.compile(E(B + "begin{") + "(" + "|".join(ENVS) + ")" + E("}"))
    for m in env_re.finditer(body):
        toks.append((m.start(), "ENV:" + m.group(1), m.end()))
    for m in re.finditer(E(B + "appendix"), body):
        toks.append((m.start(), "APPENDIX", m.end()))
    lab_re = re.compile(E(B + "label{") + "([^}]*)" + E("}"))
    for m in lab_re.finditer(body):
        toks.append((m.start(), "LABEL", m.end()))
    toks.sort()

    sections, labels = [], {}
    cur = None
    app = False
    sec_no = 0
    sub = eq = 0
    pending = None

    for pos, kind, end in toks:
        if kind == "APPENDIX":
            app, sec_no = True, 0
            continue
        if kind == "section":
            title, _ = brace_arg(body, end - 1)
            sec_no += 1
            num = chr(ord("A") + sec_no - 1) if app else str(sec_no)
            cur = {"num": num, "title": title.strip(), "ssec": 0, "sssec": 0,
                   "seq": [], "items": [], "line": pos + off}
            sections.append(cur)
            sub = eq = 0
            pending = ("section", num)
            continue
        if kind == "subsection":
            if cur is None:
                continue
            sub += 1
            cur["ssec"] += 1
            pending = ("subsection", "%s.%d" % (cur["num"], sub))
            continue
        if kind == "subsubsection":
            if cur is None:
                continue
            cur["sssec"] += 1
            pending = None
            continue
        if kind.startswith("ENV:"):
            if cur is None:
                continue
            env = kind[4:]
            eq += 1
            num = "%s.%d" % (cur["num"], eq)
            cur["seq"].append(env)
            cur["items"].append({"env": env, "num": num, "labels": []})
            pending = ("item", num, env)
            continue
        if kind == "LABEL":
            lab = lab_re.match(body, pos).group(1)
            if pending is None:
                labels[lab] = {"kind": "misc", "num": ""}
            elif pending[0] == "item":
                labels[lab] = {"kind": pending[2], "num": pending[1]}
                cur["items"][-1]["labels"].append(lab)
            elif pending[0] == "section":
                labels[lab] = {"kind": "section", "num": pending[1]}
            else:
                labels[lab] = {"kind": "subsection", "num": pending[1]}
            pending = None
            continue

    # 底本 PDF 把末尾两节排为附录 A、B（tex 源码漏写 \appendix，这里按 PDF 归位）
    for s_ in sections:
        if s_["num"] == "9":
            s_["num"] = "A"
        elif s_["num"] == "10":
            s_["num"] = "B"
        for it in s_["items"]:
            it["num"] = s_["num"] + it["num"][1:]
    for lab, v in labels.items():
        if v["num"][:2] == "9.":
            v["num"] = "A" + v["num"][1:]
        elif v["num"][:3] == "10.":
            v["num"] = "B" + v["num"][2:]
    START = {"1": 2, "2": 9, "3": 13, "4": 16, "5": 20, "6": 31,
             "7": 35, "8": 37, "A": 39, "B": 41}
    npages = 44
    order = [s["num"] for s in sections]
    for k, s in enumerate(sections):
        pg = START.get(s["num"])
        s["page"] = pg
        if pg is None:
            s["pages"] = []
            continue
        later = [START[order[j]] for j in range(k + 1, len(order))
                 if START.get(order[j])]
        nxt = min(later) if later else npages + 1
        s["pages"] = list(range(pg, nxt))

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"sections": sections, "labels": labels,
                               "kind_zh": KIND_ZH, "npages": npages},
                              ensure_ascii=False, indent=1), encoding="utf-8")
    tot = 0
    for s in sections:
        tot += len(s["items"])
        print("[S%s] p%-8s %-44s items=%-3d ssec=%d sssec=%d" % (
            s["num"], str(s.get("pages", [])[:1]), s["title"][:42], len(s["items"]),
            s["ssec"], s["sssec"]))
    print("total items", tot, "labels", len(labels), "pdf pages", npages)


if __name__ == "__main__":
    main()
