# 结构自查：页锚数 = 源文页数；标签唯一；环境配对
import re, os, sys, glob

SRC = r"C:/Users/admin/Desktop/Gaitsgory_未译/src77"
HERE = os.path.dirname(os.path.abspath(__file__))
CHUNKS = os.path.join(HERE, "..", "..", "源码", "chunks")

pairs = [("gen", ["ch-01", "ch-02", "ch-03", "ch-04", "ch-05", "ch-06"])]

ok = True
for tag, files in pairs:
    for name in files:
        src = os.path.join(SRC, "%s_%s.txt" % (tag, name.split("-")[1].lstrip("0")))
        tex = os.path.join(CHUNKS, name + ".tex")
        if not os.path.exists(tex):
            print("[缺失]", name); ok = False; continue
        s = open(src, encoding="utf-8").read() if os.path.exists(src) else ""
        t = open(tex, encoding="utf-8").read()
        npage = len(re.findall(r"==== PAGE", s))
        nysrc = len(re.findall(r"\\ysrc\{", t))
        tags = re.findall(r"\\tag\{([^}]*)\}", t)
        nb = len(re.findall(r"\\begin\{", t)); ne = len(re.findall(r"\\end\{", t))
        dupt = [x for x in set(tags) if tags.count(x) > 1]
        flag = "OK" if (npage == nysrc and nb == ne and not dupt) else "!!"
        if flag != "OK": ok = False
        print("%s %-10s 页=%2d 页锚=%2d begin/end=%d/%d tag=%d %s" % (
            flag, name, npage, nysrc, nb, ne, len(tags), ("重复:" + ",".join(dupt)) if dupt else ""))
print("RESULT:", "OK" if ok else "FAIL")
