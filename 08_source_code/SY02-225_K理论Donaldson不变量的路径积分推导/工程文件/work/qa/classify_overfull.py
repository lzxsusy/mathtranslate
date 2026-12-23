import json,re,sys,os
sys.stdout.reconfigure(encoding="utf-8")
ws=json.load(open("../工程文件/work/qa/layout_warnings_p0.json",encoding="utf-8"))
seen=set()
for w in ws:
    l=w["line"]
    if " in alignment " in l: continue
    if w["type"]=="missing": print("MISSING",w["file"]); continue
    m=re.search(r"\((.*?)pt too (?:wide|high)\)",l)
    amt=float(m.group(1)) if m else -1
    mm=re.search(r"(?:detected at|at) lines? (\d+)(?:--(\d+))?",l)
    a=int(mm.group(1)) if mm else 0; b=int(mm.group(2) or a) if mm else 0
    key=(w["file"],a,b,w["type"])
    if key in seen: continue
    seen.add(key)
    kind="unknown"
    if w["file"].endswith(".tex") and os.path.exists(w["file"]):
        lines=open(w["file"],encoding="utf-8").read().split("\n")
        # find enclosing environment around b (or a)
        stack=[]
        env_re=re.compile(r"\\(begin|end)\{([^}]+)\}")
        for i,ln in enumerate(lines[:b],1):
            for ev in env_re.finditer(ln):
                if ev.group(1)=="begin": stack.append((ev.group(2),i))
                else:
                    if stack: stack.pop()
        env=stack[-1] if stack else None
        kind=(env[0]+"@"+str(env[1])) if env else "noenv"
    print("%-7s %-5s %-18s L%s%s amt=%.1f env=%s"%(w["level"],w["type"],w["file"],a,("--%d"%b if b!=a else ""),amt,kind))
