#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SY02-81《手征代数》机械审计（适配 plan_v2：段落对齐分块）。

用法：
  python audit.py            # 全部块
  python audit.py 03-04      # 单块
"""
import json, os, re, sys

ROOT = r"C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-81_手征代数"
SRC = r"C:\Users\admin\Downloads\bd_src"
PLAN = json.load(open(os.path.join(ROOT, "工程文件", "chunks_plan.json"), encoding="utf-8"))
BY_ID = {r["id"]: r for r in PLAN}

FORBIDDEN = [r"\label{", r"\ref{", r"\pageref{", r"\newcommand", "\\def\\"]
ENV_RE = re.compile(r"\\(begin|end)\{([^}]+)\}")
SRCNUM_RE = re.compile(r"\\srcnum\{([^}]*)\}")
PAGEMARK_RE = re.compile(r"%\s*\[p\.\s*(\d+)\]")
DOUBLE_RE = re.compile(r"(?<!\\)\\\\[A-Za-z@]")
ONE_RE = re.compile(r"(?<!\\)\\[A-Za-z@]")


def strip_comments(text):
    return "\n".join(re.sub(r"(?<!\\)%.*", "", ln) for ln in text.splitlines())


def brace_balance(text):
    depth = 0
    i = 0
    while i < len(text):
        c = text[i]
        if c == "\\":
            i += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth < 0:
                return -1
        i += 1
    return depth


def english_runs(text):
    t = strip_comments(text)
    t = re.sub(r"\$[^$]*\$", " ", t)
    t = re.sub(r"\\\[.*?\\\]", " ", t, flags=re.S)
    t = re.sub(r"\\begin\{(equation\*?|align\*?|gather\*?|multline\*?|eqnarray\*?|tikzcd)\}.*?\\end\{\1\}",
               " ", t, flags=re.S)
    t = re.sub(r"\\[A-Za-z]+\*?(\[[^\]]*\])?(\{[^{}]*\})?", " ", t)
    runs = []
    for m in re.finditer(r"(?:[A-Za-z][A-Za-z'\-]*[ ,;]+){5,}[A-Za-z][A-Za-z'\-]*", t):
        s = " ".join(m.group(0).split())
        if len(s) > 25:
            runs.append(s[:110])
    return runs


def audit(cid):
    rec = BY_ID[cid]
    out = os.path.join(ROOT, "源码", "chapters", rec["out"])
    src = rec["src"]
    r = {"id": cid, "ok": True, "issues": []}
    if not os.path.exists(out) or os.path.getsize(out) == 0:
        r["ok"] = False
        r["issues"].append("MISSING-OR-EMPTY")
        return r
    tex = open(out, encoding="utf-8").read()
    body = strip_comments(tex)
    r["bytes"] = os.path.getsize(out)

    if "```" in tex:
        r["issues"].append("MARKDOWN-FENCE")
    if "\\documentclass" in tex or "\\begin{document}" in tex:
        r["issues"].append("HAS-PREAMBLE")
    if DOUBLE_RE.search(tex) and len(DOUBLE_RE.findall(tex)) > 5:
        r["issues"].append("DOUBLE-BACKSLASH")

    src_tex = open(src, encoding="utf-8").read() if os.path.exists(src) else ""
    got = [s.strip().rstrip(".") for s in SRCNUM_RE.findall(tex)]
    r["srcnum"] = len(got)
    if rec["id"].startswith("00"):
        exp = len(re.findall(r"(?m)^\s*0\.\d+\.", src_tex))
        got = re.findall(r"(?m)^\\bdhead\{(0\.\d+)\.", tex)
        r["srcnum"] = len(got)
    else:
        exp = len(re.findall(r"(?m)^\s*\d+\.\d+\.\d+\.", src_tex))
    r["paras"] = exp
    if len(got) != exp:
        r["issues"].append(f"SRCNUM {len(got)}!={exp}")
    src_nums = re.findall(r"(?m)^\s*(\d+\.\d+\.\d+)\.", src_tex)
    if rec["chapter"] == 0:
        src_nums = re.findall(r"(?m)^\s*(0\.\d+)\.", src_tex)
    missing = [n for n in src_nums if n not in got]
    extra = [n for n in got if n not in src_nums]
    if missing:
        r["issues"].append("MISSING-NUM " + ",".join(missing[:6]))
    if extra:
        r["issues"].append("EXTRA-NUM " + ",".join(extra[:6]))

    pages = [int(x) for x in PAGEMARK_RE.findall(tex)]
    r["pages"] = len(pages)
    r["pages_expected"] = rec["printed"][1] - rec["printed"][0] + 1
    expect = set(range(rec["printed"][0], rec["printed"][1] + 1))
    if set(pages) != expect:
        r["issues"].append(f"PAGEMARK-MISS {sorted(expect - set(pages))[:6]} EXTRA {sorted(set(pages)-expect)[:6]}")
    if len(pages) != len(set(pages)):
        r["issues"].append("PAGEMARK-DUP")

    envs = {}
    for kind, name in ENV_RE.findall(tex):
        envs.setdefault(name, [0, 0])[0 if kind == "begin" else 1] += 1
    bad_env = [f"{k}:{v[0]}/{v[1]}" for k, v in envs.items() if v[0] != v[1]]
    if bad_env:
        r["issues"].append("ENV-UNBALANCED " + ";".join(bad_env))
    bb = brace_balance(body)
    r["brace"] = bb
    if bb != 0:
        r["issues"].append(f"BRACE-DEPTH {bb}")

    for f in FORBIDDEN:
        if f in body:
            r["issues"].append("FORBIDDEN " + f)
    runs = english_runs(tex)
    r["english_runs"] = len(runs)
    if runs:
        r["issues"].append(f"ENGLISH-RUNS {len(runs)}: " + " | ".join(runs[:2]))

    r["ok"] = not r["issues"]
    return r


def main():
    ids = sys.argv[1:] or [x["id"] for x in PLAN]
    rows = [audit(i) for i in ids]
    bad = [x for x in rows if not x["ok"]]
    print(f"{'块':<8}{'bytes':>7}{'src':>5}{'paras':>6}{'pgs':>5}{'exp':>4}{'brace':>6}{'EN':>4}  状态")
    for x in rows:
        print(f"{x['id']:<8}{x.get('bytes',0):>7}{x.get('srcnum',0):>5}{x.get('paras',0):>6}"
              f"{x.get('pages',0):>5}{x.get('pages_expected',0):>4}{x.get('brace',0):>6}"
              f"{x.get('english_runs',0):>4}  " + ("OK" if x["ok"] else "; ".join(x["issues"])))
    print(f"\n{len(rows)-len(bad)}/{len(rows)} 通过")
    json.dump(rows, open(os.path.join(ROOT, "工程文件", "audit.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
