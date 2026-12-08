#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""块级校验：静态检查 + 独立编译（amsart+preamble+本块）。

用法：python 工程文件/tools/verify_chunk.py ch07 [ch08 ...]
      python 工程文件/tools/verify_chunk.py --all
退出码 0 = 全部通过（0 error / 0 missing character / 中文占比达标）。
"""
import os, re, sys, subprocess, shutil
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CH = os.path.join(ROOT, "源码", "chunks")
PRE = os.path.join(ROOT, "源码", "preamble.tex")
BUILD = os.path.join(ROOT, "工程文件", "work", "_chunkbuild")

CJK = re.compile(r"[\u4e00-\u9fff]")


def strip_math(t):
    return re.sub(r"\$[^$]*\$|\\\[.*?\\\]|\\begin\{(equation|align|gather|multline|eqnarray|displaymath)\*?\}.*?\\end\{\1\*?\}", " ", t, flags=re.S)


def static_checks(txt, cid, warns, fails):
    # 去注释行（% 开头，含块头中文说明），避免污染中文占比
    body = "\n".join(l for l in txt.split("\n") if not l.lstrip().startswith("%"))
    if body.count("{") != txt.count("{"):
        pass
    # 环境配对
    envs = re.findall(r"\\(begin|end)\{([^}]+)\}", txt)
    stack = []
    for kind, name in envs:
        if kind == "begin":
            stack.append(name)
        else:
            if not stack or stack[-1] != name:
                fails.append("环境不配对：\\end{%s}（栈顶 %s）" % (name, stack[-1] if stack else "空"))
                break
            stack.pop()
    if stack:
        fails.append("环境未闭合：" + ",".join(stack[-3:]))
    # 花括号平衡（粗略）
    depth = 0
    for ch in re.sub(r"\\[{}]", "", txt):
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth < 0:
                fails.append("花括号多出 }")
                break
    if depth > 0:
        fails.append("花括号少 %d 个 }" % depth)
    # 页锚
    if "\\srcpage{" not in txt:
        fails.append("缺 \\srcpage 页锚")
    pages = [int(x) for x in re.findall(r"\\srcpage\{(\d+)\}", txt)]
    if pages != sorted(pages):
        fails.append("\\srcpage 页码不单调：%s" % pages[:10])
    # 中文占比（正文，去数学）
    prose = strip_math(re.sub(r"\\(index|label|cite|ref|eqref|srcpage)\{[^}]*\}", " ", body))
    prose = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?(\{[^{}]*\})?", " ", prose)
    cjk = len(CJK.findall(prose))
    latin = len(re.findall(r"[A-Za-z]", prose))
    if cjk < 200:
        fails.append("中文字符仅 %d 个——本块似乎还没翻译" % cjk)
    ratio = cjk / max(1, cjk + latin)
    if ratio < 0.55:
        warns.append("中文占比仅 %.0f%%（正文仍夹带大量英文）" % (ratio * 100))
    # 硬性禁忌
    for bad in ("TODO", "zhihu.com", "baidu.com", "csdn.net", "jianshu.com", "翻译如下"):
        if bad in txt:
            fails.append("出现禁忌串：%s" % bad)
    # 译注来源
    for m in re.finditer(r"\\yizhu\{", txt):
        seg = txt[m.end():m.end() + 40]
        if not re.search(r"[ABI]\s*级|\[[ABI]\]|（[ABI]）|\([ABI]\)", seg):
            warns.append("译注疑似缺 A/B/I 来源：%s" % seg[:24].replace("\n", " "))
    return cjk, latin, ratio


def compile_chunk(cid):
    d = os.path.join(BUILD, cid)
    os.makedirs(d, exist_ok=True)
    tex = os.path.join(d, "test.tex")
    with open(tex, "w", encoding="utf-8") as fh:
        fh.write("\\documentclass[11pt]{amsart}\n"
                 "\\input{%s}\n\\begin{document}\n\\input{%s}\n\\end{document}\n"
                 % (PRE.replace("\\", "/"), os.path.join(CH, cid + ".tex").replace("\\", "/")))
    for _ in range(2):
        p = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", "test.tex"],
                           cwd=d, capture_output=True, text=True, errors="replace")
    log = os.path.join(d, "test.log")
    L = open(log, encoding="utf-8", errors="replace").read() if os.path.exists(log) else ""
    errs = [l for l in L.splitlines() if l.startswith("! ")]
    missing = re.findall(r"Missing character: There is no (.+?) in font", L)
    overfull = len(re.findall(r"^Overfull", L, re.M))
    underfull = len(re.findall(r"^Underfull", L, re.M))
    return errs, missing, overfull, underfull, L


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 2
    ids = sorted(f[:-4] for f in os.listdir(CH) if f.endswith(".tex")) if args[0] == "--all" else args
    os.makedirs(BUILD, exist_ok=True)
    bad = 0
    for cid in ids:
        path = os.path.join(CH, cid + ".tex")
        if not os.path.exists(path):
            print("[%s] 缺文件" % cid)
            bad += 1
            continue
        txt = open(path, encoding="utf-8").read()
        warns, fails = [], []
        cjk, latin, ratio = static_checks(txt, cid, warns, fails)
        errs, missing, over, under, _ = compile_chunk(cid)
        if errs:
            fails.append("编译错误 %d 条：%s" % (len(errs), errs[0][:140]))
        if missing:
            fails.append("缺字 %d 个：%s" % (len(missing), ",".join(sorted(set(missing))[:6])))
        if over > 3:
            warns.append("Overfull %d 处" % over)
        status = "OK" if not fails else "FAIL"
        print("[%s] %s 中文 %d 字(%.0f%%) 编译 %s Overfull %d Underfull %d"
              % (cid, status, cjk, ratio * 100, "0 error" if not errs else "ERROR", over, under))
        for f in fails:
            print("   [X] " + f)
        for w in warns:
            print("   [!] " + w)
        if fails:
            bad += 1
    print("-- %d/%d 块通过" % (len(ids) - bad, len(ids)))
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
