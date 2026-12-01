# -*- coding: utf-8 -*-
"""统一术语：把 Todo-Term 变体改成冻结词形，并把新词补进 glossary.tsv。
用法：python sync_terms.py            # 只报告
      python sync_terms.py --apply    # 真改
"""
import io, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SEC = os.path.join(HERE, "..", "..", "源码", "sections")
GLOSS = os.path.join(HERE, "glossary.tsv")

# 变体 -> 冻结词形（按顺序替换，长串在前）
NORMALIZE = [
    ("1-满子范畴", "1-全子范畴"),
    ("1满子范畴", "1-全子范畴"),
    ("拟凝聚层", "拟凝聚层"),   # 占位，避免空表
]

# 新词：(english, zh, level, source)
NEW = [
    ("1-full subcategory", "1-全子范畴", "L1", "本库既有写法（1-全忠实 的类比）"),
    ("1-fully faithful", "1-全忠实", "L1", "本库既有写法"),
    ("co-localization", "余局部化", "L2", "底本 §11.3"),
    ("cofinal", "共尾的", "L1", "底本 §4、§8（cofinal subcategory 共尾子范畴）"),
    ("cofinality", "共尾性", "L2", "底本 §11.5"),
    ("index category", "指标范畴", "L1", "底本 §11.5"),
    ("involutive", "对合的", "L2", "底本 §9"),
    ("rigid", "刚性的", "L2", "底本 §9（rigid dualizing complex）"),
    ("dualization", "对偶化", "L2", "底本 §9"),
    ("duality datum", "对偶数据", "L2", "底本 §9"),
    ("internal Hom", "内 Hom", "L1", "底本 §9、§10"),
    ("compact generator", "紧生成元", "L1", "底本 §9"),
    ("Henselization", "Hensel 化", "L2", "底本 §8.5"),
    ("Henselian", "Hensel 的", "L2", "底本 §8.5（locally Henselian 局部 Hensel 的）"),
    ("monad", "单子", "L1", "底本 §8"),
    ("counit", "余单位", "L1", "底本 §4、§5"),
    ("external tensor product", "外张量积", "L1", "底本 §4.6"),
    ("cosimplicial", "余单纯的", "L1", "底本 §4.5"),
    ("augmented cosimplicial object", "增广余单纯对象", "L2", "底本 §4.5"),
    ("generically smooth", "一般光滑", "L2", "底本 §4（generically smooth morphism）"),
    ("2-category", "2-范畴", "L1", "底本 §0.4"),
    ("(∞,2)-category", "(∞,2)-范畴", "L1", "底本 §0.4"),
    ("cocomplete", "余完备", "L1", "本库既有写法"),
    ("complete Segal space", "完备 Segal 空间", "L2", "底本 §5.5"),
    ("higher Segal space", "高阶 Segal 空间", "L2", "底本 §5.5"),
    ("convergent", "收敛的", "L1", "底本 §4.3（convergence property 收敛性质）"),
    ("geometric point", "几何点", "L1", "底本 §3.4"),
    ("fiber", "纤维", "L0", "底本通篇"),
    ("conical", "锥形的", "L2", "底本 §0.1、§1"),
    ("loop group", "环路群", "L2", "底本 §0.1"),
    ("coherent homotopy", "相干同伦", "L2", "底本 §0.4"),
    ("κ-accessible", "κ-可及", "L2", "底本 §0.4"),
    ("coherent ring", "凝聚环", "L2", "底本 §2"),
    ("finitely presented", "有限表现", "L1", "底本 §2"),
    ("locally eventually coherent", "局部最终凝聚", "L2", "底本 §2"),
    ("graded line bundle", "分次线丛", "L2", "底本 §7"),
    ("relative dualizing line bundle", "相对对偶线丛", "L2", "底本 §7"),
    ("geometric fiber", "几何纤维", "L1", "底本 §7"),
    ("assignment", "指定", "L1", "底本 §6"),
    ("tautological embedding", "平凡嵌入", "L1", "底本 §1、§3"),
    ("Tannakian", "Tannaka 的", "L2", "底本 §10（若出现）"),
    ("fiber product", "纤维积", "L0", "底本通篇"),
    ("push-out", "推出", "L1", "底本 §6"),
    ("simplex-wise", "逐单形", "L2", "底本 §6"),
    ("interlude", "插叙", "L0", "底本 §0.4"),
    ("Grothendieck topology", "Grothendieck 拓扑", "L1", "底本 §6"),
    ("Čech nerve", "Čech 脉", "L1", "底本 §6"),
    ("Artin stack", "Artin 叠", "L1", "底本 §11"),
    ("algebraic space", "代数空间", "L1", "底本 §11"),
    ("smooth cover", "光滑覆盖", "L1", "底本 §11"),
    ("quotient stack", "商叠", "L1", "底本 §11"),
    ("coarse moduli", "粗略模空间", "L2", "底本 §11（若出现）"),
]

def main():
    apply = "--apply" in sys.argv
    changed = []
    for name in sorted(os.listdir(SEC)):
        if not name.endswith(".tex") or name == "s90_glossary.tex":
            continue
        p = os.path.join(SEC, name)
        s = io.open(p, encoding="utf-8").read()
        orig = s
        for a, b in NORMALIZE:
            if a != b:
                s = s.replace(a, b)
        if s != orig:
            changed.append(name)
            if apply:
                io.open(p, "w", encoding="utf-8", newline="\n").write(s)
    print("变体统一：%d 个文件%s" % (len(changed), "（已写回）" if apply else "（试运行）"))
    for c in changed:
        print("  ", c)

    have = set()
    for line in io.open(GLOSS, encoding="utf-8"):
        if line.strip():
            have.add(line.split("\t")[0].strip().lower())
    add = [r for r in NEW if r[0].lower() not in have]
    print("glossary 新词：%d 条%s" % (len(add), "（已追加）" if apply else "（试运行）"))
    for r in add:
        print("   %-38s %s" % (r[0], r[1]))
    if apply and add:
        with io.open(GLOSS, "a", encoding="utf-8", newline="\n") as f:
            for r in add:
                f.write("\t".join(r) + "\n")
    return 0

if __name__ == "__main__":
    sys.exit(main())
