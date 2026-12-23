import json,re,sys,os
sys.stdout.reconfigure(encoding="utf-8")
ws=json.load(open("../工程文件/work/qa/layout_warnings_p0.json",encoding="utf-8"))
seen=set()
for w in ws:
    l=w["line"]
    if " in alignment " in l: continue
    if w["type"]=="missing": continue
    m=re.search(r"\((.*?)pt too (?:wide|high)\)",l)
    amt=float(m.group(1)) if m else -1
    mm=re.search(r"(?:detected at|at) lines? (\d+)(?:--(\d+))?",l)
    a=int(mm.group(1)) if mm else 0; b=int(mm.group(2) or a) if mm else 0
    key=(w["file"],a,b,w["type"])
    if key in seen: continue
    seen.add(key)
    desc="?"
    if w["file"].endswith(".tex") and os.path.exists(w["file"]):
        L=open(w["file"],encoding="utf-8").read().split("\n")
        # find env closing at line b or within b..b+1
        endtype=None
        for t in range(b, min(b+1,len(L))+1):
            s=L[t-1].strip()
            if s.startswith("\\end{"):
                endtype=s[len("\\end{"):].split("}")[0]; break
            if s.startswith("\\eea"): endtype="bea"; break
            if s.startswith("\\ee"): endtype="be"; break
        if endtype:
            if endtype in ("be","bea"):
                starttok="\\bea" if endtype=="bea" else "\\be"
                st=None
                for t in range(b-1,0,-1):
                    if L[t-1].lstrip().startswith(starttok) and not L[t-1].lstrip().startswith(starttok+"a"):
                        st=t; break
                desc="%s@%s-%s"%(endtype,st,b)
            else:
                st=None
                for t in range(b-1,0,-1):
                    if ("\\begin{%s}"%endtype) in L[t-1]: st=t; break
                desc="%s@%s-%s"%(endtype,st,b)
        else:
            # enclosing env naive stack
            stack=[]
            for i in range(1,b+1):
                for ev in re.finditer(r"\\(begin|end)\{([^}]+)\}",L[i-1]):
                    if ev.group(1)=="begin": stack.append((ev.group(2),i))
                    elif stack: stack.pop()
            desc=("inside "+stack[-1][0]+"@"+str(stack[-1][1])) if stack else "paragraph/other"
    print("%-14s %-14s L%-8s amt=%6.1f %s"%(w["file"],w["type"],("%d"%a if a==b else "%d--%d"%(a,b)),amt,desc))
