import re,sys
sys.stdout.reconfigure(encoding="utf-8")
for cid in ["ch%02d"%i for i in range(1,50)]:
    try: s=open(f"源码/chunks/{cid}.tex",encoding="utf-8").read()
    except: continue
    lines=s.split("\n")
    cj=sum(1 for l in lines if re.search("[\u4e00-\u9fff]",l))
    # mask dollar math, then mask math env spans by identifying begin/end lines
    t=re.sub(r"(?<!\\)\$[^$]*\$"," ",s)
    envs=r"equation|equation\*|align|align\*|aligned|gather|gather\*|multline|multline\*|eqnarray|eqnarray\*|displaymath|math|array|tabular|tikzpicture|picture|matrix|pmatrix|bmatrix|cases|split"
    pat=r"\\begin\{("+envs+r")\}.*?\\end\{\1\}"
    for _ in range(3): t=re.sub(pat," ",t,flags=re.S)
    # remove \be...\ee etc (possibly nested? non-greedy)
    for _ in range(3): t=re.sub(r"\\be(?![A-Za-z]).*?\\ee(?![A-Za-z])"," ",t,flags=re.S)
    t=re.sub(r"\\bea(?![A-Za-z]).*?\\eea(?![A-Za-z])"," ",t,flags=re.S)
    t=re.sub(r"\\\[.*?\\\]"," ",t,flags=re.S)
    # remove command args that are identifiers/keys
    t=re.sub(r"\\(?:label|ref|eqref|cite|includegraphics|bibitem|url|footnote)(?:\[[^\]]*\])?\{[^{}]*\}"," ",t)
    # remove remaining control words, braces, ~, punctuation digits
    t=re.sub(r"\\[A-Za-z@]+\*?"," ",t)
    t=re.sub(r"\\."," ",t)
    words=re.findall(r"[A-Za-z]{2,}(?:[-'][A-Za-z]+)*",t)
    print(cid,"lines",len(lines),"CJK-lines",cj,"words_outside_math",len(words),"sample:",words[:40])

