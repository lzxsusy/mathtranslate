import json, re, sys, os
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
items = json.load(open(os.path.join(base,'work','items.json'),encoding='utf-8'))
aux = open(os.path.join(os.path.dirname(base),'源码','main.aux'),encoding='utf-8',errors='replace').read()
nums = {}
for m in re.finditer(r'\\newlabel\{([^}]*)\}\{\{([^}]*)\}', aux):
    nums[m.group(1)] = m.group(2)
bad = []; missing = []
EQ_ONLY = {'conjugatefunctor'}  # 源文件里是公式标签，items.json 误归到相邻条目
for sec in items['sections']:
    for it in sec['items']:
        for lb in it['labels']:
            if lb in EQ_ONLY: continue
            if lb not in nums: missing.append((it['num'], lb))
            elif nums[lb] != it['num']: bad.append((lb, nums[lb], it['num']))
print("checked", sum(len(i['labels']) for s in items['sections'] for i in s['items']), "labels")
print("MISSING:", missing[:20], "count", len(missing))
print("WRONG:", bad[:20], "count", len(bad))
