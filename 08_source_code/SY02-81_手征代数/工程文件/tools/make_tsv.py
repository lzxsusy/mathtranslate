import json, glob, os, csv

BASE = r"C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-81_手征代数\资料卡"
cards = [json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob(os.path.join(BASE, "cards", "**", "*.json"), recursive=True))]

def clean(x):
    return str(x if x is not None else "").replace("\r", " ").replace("\n", " ").replace("\t", " ")

def join(x):
    if isinstance(x, list):
        return " → ".join(clean(i).strip() for i in x)
    return clean(x)

con = sorted([c for c in cards if c.get("type") == "concept"], key=lambda c: ((c.get("source", {}).get("pages") or [999])[0], c["id"]))
stm = sorted([c for c in cards if c.get("type") == "statement"], key=lambda c: ([int(x) for x in c.get("number", "0").split(".") if x.isdigit()] or [0]))

def write(path, header, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", quoting=csv.QUOTE_MINIMAL)
        w.writerow(header)
        for r in rows:
            w.writerow([clean(x) for x in r])

write(os.path.join(BASE, "01-概念.tsv"),
      ["id", "英文", "中文", "原书页", "PDF页", "一句话直觉", "精确陈述", "依赖", "quote", "状态"],
      [[c["id"], (c.get("aliases") or [""])[0], c.get("title", ""),
        (c.get("source", {}).get("pages") or [""])[0], (c.get("source", {}).get("pdf_pages") or [""])[0],
        c.get("summary", ""), c.get("definition", ""), join(c.get("depends_on")),
        c.get("source", {}).get("quote", ""), c.get("status", "")] for c in con])

write(os.path.join(BASE, "02-命题.tsv"),
      ["id", "编号", "块", "原书页", "PDF页", "类型", "假设", "结论", "证明骨架", "label", "依赖", "quote", "状态"],
      [[c["id"], c.get("number", ""), c.get("block", ""),
        (c.get("source", {}).get("pages") or [""])[0], (c.get("source", {}).get("pdf_pages") or [""])[0],
        c.get("kind", ""), join(c.get("hypotheses")), c.get("conclusion", ""),
        join(c.get("proof_skeleton")), c.get("tex_label", "-"), join(c.get("depends_on")),
        c.get("source", {}).get("quote", ""), c.get("status", "")] for c in stm])

print("concepts", len(con), "statements", len(stm))
