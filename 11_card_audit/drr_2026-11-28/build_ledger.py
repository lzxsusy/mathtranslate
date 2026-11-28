# -*- coding: utf-8 -*-
"""Build the DRR ledger from the external feedback text + lead findings."""
import json, re, os

FEEDBACK = r"C:\Users\admin\Downloads\_feedback.txt"
OUT = r"C:\Users\admin\Desktop\数译发布\gitee_shuyi\11_card_audit\drr_2026-11-28\ledger.jsonl"

KW = r"08_source_code/SY02-14_Hitchin可积系统的量子化与Hecke特征层/工程文件/work/en"
BZ = r"08_source_code/SY02-10_几何朗兰兹对偶是什么？/工程文件/full.txt"
SURVEY = r"datasets/encyclopedia/pages/geometric-langlands.md"
OLD = r"datasets/encyclopedia/entries/geometry/geometric-langlands.json"
GUIDE = r"datasets/encyclopedia/pages/kapustin-witten.md"
MAP = r"datasets/kw06/MAP.md"
ONE = r"05_seminar_witten/seminars/SEM-0604151/deliverables/一页纸.md"
TEX = r"05_seminar_witten/seminars/SEM-0604151/lecture_notes/sections"

# id -> (file, line_start, line_end, context_window, source_refs)
ANCHORS = {
 "A1": (SURVEY, 169, 169, "L160-180; L240-252", [{"file": BZ, "page": "p.4 §1.3", "note": "diagonalization prototype"}, {"file": BZ, "page": "p.13 §2.5", "note": "eigensheaf decomposition"}]),
 "A2": (SURVEY, 175, 175, "L171-178; L485-492", [{"file": BZ, "page": "p.13 §2.5"}, {"file": BZ, "page": "p.17 §3.5", "quote": "The spectral action provides the automorphic-to-spectral direction"}]),
 "A3": (SURVEY, 181, 181, "L179-183; L248-252", [{"file": BZ, "page": "p.6-7 §1.4"}]),
 "A4": (SURVEY, 324, 324, "L316-326", [{"file": BZ, "page": "p.21-22 §5.1"}]),
 "A5": (SURVEY, 344, 344, "L340-348", [{"file": BZ, "page": "p.13 §2.5", "quote": "the theorem is not quite correct as stated"}]),
 "A6": (SURVEY, 402, 402, "L396-406; L240-248; L408-414", [{"file": BZ, "page": "p.14 §3.1"}]),
 "A7": (SURVEY, 541, 541, "L483-498; L539-546", [{"file": "08_source_code/SY02-45_Scholze布尔巴基1252几何Langlands的证明/成品/SY02-45_Scholze布尔巴基1252几何Langlands的证明_中译注本.pdf", "page": "p.41 §12"}]),
 "B1": (OLD, 0, 0, "summary / status 字段", [{"file": SURVEY, "page": "§7.1 L631-636"}]),
 "B2": (OLD, 0, 0, "summary / definition 的 A 型表述", [{"file": SURVEY, "page": "§2.6 L342-346"}]),
 "B3": (OLD, 0, 0, "examples / 椭圆曲线例子", [{"file": BZ, "page": "p.10-12 §2.2-2.4"}]),
 "C1": (r"datasets/glc/cards/concepts/categorical-langlands-conjecture.json", 0, 0, "pitfalls", [{"file": r"datasets/glc/cards/concepts/global-langlands-functor.json", "page": "theorem/status"}]),
 "C2": (r"datasets/glc/cards/concepts/vanishing-theorem.json", 0, 0, "summary/statement", []),
 "C3": (r"datasets/glc/cards/concepts/restricted-local-systems.json", 0, 0, "summary/definition", []),
 "C4": (r"datasets/glc/verification.jsonl", 0, 0, "两卡的 checks 记录", [{"file": r"datasets/glc/cards/concepts/local-whittaker-eigenfunction.json", "page": "checks"}, {"file": r"datasets/glc/cards/concepts/restricted-local-systems.json", "page": "checks"}]),
 "C5": (r"datasets/glc/taxonomy.md", 0, 0, "8 张卡的分类字段", [{"file": r"datasets/glc/cards/concepts/aut-sigma-module.json", "page": "frontmatter"}, {"file": r"datasets/glc/cards/concepts/global-langlands-functor.json", "page": "frontmatter"}]),
 "C6": (r"datasets/glc/cards/concepts/perverse-quotient-lemma.json", 0, 0, "summary", []),
 "C7": (r"datasets/glc/cards/concepts/restricted-local-systems.json", 0, 0, "external-confirmed 标签 + SCHEMA", [{"file": r"datasets/glc/SCHEMA.md", "page": "external-confirmed"}]),
 "D1": (r"datasets/kw06/cards/concepts/canonical-coisotropic-brane.json", 0, 0, "theorem/proof + derivations/a-to-dmod.json", [{"file": KW, "page": "p.187 = print 186"}]),
 "D2": (r"datasets/kw06/cards/concepts/geometric-langlands.json", 0, 0, "summary/definition", [{"file": KW, "page": "p.123 = print 122"}]),
 "D3": (r"datasets/kw06/cards/concepts/hecke-eigensheaf.json", 0, 0, "summary/definition + derivations/eigenbranes.json", [{"file": KW, "page": "p.123 = print 122"}]),
 "D4": (r"datasets/kw06/cards/concepts/hecke-eigensheaf.json", 0, 0, "key_points", [{"file": KW, "page": "p.123 = print 122"}]),
 "D5": (r"datasets/kw06/cards/concepts/d-module.json", 0, 0, "key_points/pitfalls", [{"file": KW, "page": "p.71 = print 70"}]),
 "D6": (r"datasets/kw06/cards/concepts/d-module.json", 0, 0, "definition/notation", [{"file": KW, "page": "print 184-186"}]),
 "D7": (r"datasets/kw06/cards/concepts/d-module.json", 0, 0, "definition", []),
 "D8": (r"datasets/kw06/cards/derivations/sdual-mirror.json", 0, 0, "setup", [{"file": KW, "page": "p.72 = print 71"}]),
 "D9": (r"datasets/kw06/cards/derivations/eigenbranes.json", 0, 0, "steps L39-40", [{"file": KW, "page": "p.123 = print 122"}]),
 "D10": (r"datasets/kw06/cards/derivations/eigenbranes.json", 0, 0, "result + electric-eigenbranes.json", [{"file": KW, "page": "p.119-120 = print 118-119"}]),
 "D11": (r"datasets/kw06/cards/derivations/electric-eigenbranes.json", 0, 0, "setup[0]", [{"file": KW, "page": "p.119-120 = print 118-119"}]),
 "D12": (r"datasets/kw06/cards/concepts/hecke-operator.json", 0, 0, "theorem/status/gap_note", [{"file": KW, "page": "p.131-132 = print 130-131"}]),
 "D13": (r"datasets/kw06/AUDIT-2026-11-27.md", 0, 0, "审计记录 vs 当前卡", []),
 "E1": (GUIDE, 115, 115, "L105-125", [{"file": KW, "page": "p.36-37 = print 35-36"}]),
 "E2": (GUIDE, 264, 264, "L255-270", [{"file": KW, "page": "print 118-122"}]),
 "E3": (GUIDE, 0, 0, "frontmatter compiled_from", []),
 "E4": (TEX + r"/07_dmod.tex", 17, 17, "L1-55", [{"file": KW, "page": "p.123-124 = print 122-123"}]),
 "E5": (TEX + r"/07_dmod.tex", 46, 46, "L35-55", [{"file": KW, "page": "p.197 = print 196"}]),
 "E6": (TEX + r"/07_dmod.tex", 27, 36, "L20-40", [{"file": KW, "page": "p.187 = print 186"}]),
 "E7": (TEX + r"/07_dmod.tex", 96, 96, "L85-105", [{"file": KW, "page": "p.71 = print 70"}]),
 "E8": (TEX + r"/06_hecke.tex", 104, 110, "L95-115", [{"file": KW, "page": "p.123 = print 122"}]),
 "E9": (TEX + r"/03_twist.tex", 152, 211, "L145-215", [{"file": KW, "page": "p.36-37 = print 35-36"}]),
 "E10": (ONE, 0, 0, "本征膜/Hecke 特征层段落", [{"file": KW, "page": "p.123 = print 122"}]),
 "E11": (ONE, 0, 0, "S4 镜像段落", [{"file": KW, "page": "p.71 = print 70"}]),
 "E12": (ONE, 0, 0, "M5 翻译器闭合段落", [{"file": MAP, "page": "全文"}]),
 "F1": (MAP, 16, 16, "L10-22", [{"file": KW, "page": "p.36-37 = print 35-36"}]),
 "F2": (MAP, 28, 28, "L24-32", [{"file": KW, "page": "p.71 = print 70"}]),
 "F3": (MAP, 36, 36, "L32-40", [{"file": KW, "page": "p.123 = print 122"}]),
}

DOMAIN = {"A": "survey", "B": "glc-card", "C": "glc-card", "D": "kw-card", "E": "kw-doc", "F": "map"}

# Lead findings (not in external feedback), added after the full read.
LEAD = [
 dict(id="L1", origin="lead", domain="survey", severity="P2",
      anchor={"file": SURVEY, "line_start": 426, "line_end": 426,
              "quote": "对特征层即 H^V(F)≅ F⊠V_E，特征值不是数，是 E 处的一个向量空间"},
      question="L426 的 H^V(F)≅F⊠V_E 与 L298 的 H_V(F)≅V_E⊠F 是否应统一张量因子顺序与记号？两处是否都指同一命题？",
      claim_type="consistency", source_refs=[{"file": SURVEY, "page": "L298, L426"}],
      context_window="L294-300; L420-428", cross_refs=["L298", "L426"]),
 dict(id="L2", origin="lead", domain="survey", severity="P2",
      anchor={"file": SURVEY, "line_start": 10, "line_end": 13,
              "quote": "status: draft / version: 1.0.1 / reviewed_by: [] / reviewed_on: 2026-11-28"},
      question="frontmatter 写 status:draft、reviewed_by 为空，正文却自称「新版综述（v1.0）」并有「已复核」语气；页面状态与自我描述是否一致？",
      claim_type="status", source_refs=[{"file": SURVEY, "page": "L1-14, L161"}],
      context_window="L1-14; L159-163", cross_refs=[]),
 dict(id="L3", origin="lead", domain="survey", severity="P3",
      anchor={"file": SURVEY, "line_start": 244, "line_end": 246,
              "quote": "其 LG₊-轨道（等价于双陪集 LG₊\\LG/LG₊）对应 Ĝ 的不可约表示……这条链是：Hecke 族交换 ⇒ 同时对角化 ⇒ 谱侧是 Ĝ-局部系统"},
      question="「LG₊-轨道等价于双陪集空间」与「Hecke 族交换 ⇒ 同时对角化 ⇒ 谱侧是 Ĝ-局部系统」两句，是否分别把「轨道集合」与「轨道空间」、以及「交换性」与「谱参数化」混为一谈？",
      claim_type="math", source_refs=[{"file": BZ, "page": "p.14 §3.1"}, {"file": BZ, "page": "p.16 §3.3"}],
      context_window="L240-250", cross_refs=["L169", "L402"]),
]

def parse_feedback():
    rows = []
    with open(FEEDBACK, encoding="utf-8") as f:
        for line in f:
            m = re.match(r"^([A-F]\d+)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(P\d)\s*$", line.strip())
            if m:
                rows.append(m.groups())
    return rows

def main():
    rows = parse_feedback()
    print("parsed", len(rows), "rows")
    out = []
    for rid, loc, problem, suggestion, level in rows:
        f, a, b, ctx, refs = ANCHORS[rid]
        out.append({
            "id": rid,
            "origin": "external",
            "domain": DOMAIN[rid[0]],
            "severity": level,
            "anchor": {"file": f.replace("\\", "/"), "line_start": a, "line_end": b, "quote": loc},
            "question": "外部意见称：" + problem + " 请独立判断该说法是否成立，并给出证据。",
            "claim_type": "math" if rid[0] in "AD" else ("source" if rid[0] in "EF" else "consistency"),
            "source_refs": refs,
            "context_window": ctx,
            "cross_refs": [],
            "proposed_fix_hidden": suggestion,
            "status": "open",
        })
    out.extend(LEAD)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("wrote", len(out), "to", OUT)

if __name__ == "__main__":
    main()
