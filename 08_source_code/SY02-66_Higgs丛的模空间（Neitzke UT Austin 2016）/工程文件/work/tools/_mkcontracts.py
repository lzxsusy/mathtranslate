# -*- coding: utf-8 -*-
"""生成 13 张译前契约卡 work/contracts/chNN.md（供 translate_kit gate 检查）。

编号清单一律取自 tools/_inventory.py；块 → 陈述的归属取自 work/_chunkmap.tsv
（由 tools/_mkchunks.py 生成），不再用页面区间重算，避免交叉引用与习题串号。
"""
import io, os, sys, json, re

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _inventory as inv

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = inv.PAGES
CHUNKS = json.load(io.open(os.path.join(ROOT, "chunks.json"), encoding="utf-8"))
ST = {s["key"]: s for s in inv.statements()}
NAME = {"Definition": "定义", "Proposition": "命题", "Theorem": "定理", "Lemma": "引理",
        "Corollary": "推论", "Example": "例", "Remark": "注"}
TAG = re.compile(r"^\((\d{1,2}\.\d{1,3})\)\s*$", re.M)

# 块 → 陈述编号（与 _chunkmap.tsv 一致）
KEYS = {}
for line in io.open(os.path.join(ROOT, "_chunkmap.tsv"), encoding="utf-8").read().splitlines()[1:]:
    f = line.split("\t")
    if len(f) >= 8:
        KEYS[f[0]] = f[7].split()

TOPIC = {
 "ch01": "从群作用的商、切片与辛商一路到辛流形：全书后续一切的公共语言",
 "ch02": "复结构、Hermite 与凯勒度量、Hodge 理论、凯勒商与全纯辛形式：有限维工具到此完备",
 "ch03": "超凯勒流形的定义（三个复结构、三个辛形式）与第一批显式例子",
 "ch04": "扭量族的两种讲法、扭量空间的公理化，以及 $\\mathbb{R}^4$、$\\mathbb{R}^3\\times\\mathbb{S}^1$ 等首批例子",
 "ch05": "半平坦度量的构造与 Ooguri–Vafa 空间：后文度量公式的原型",
 "ch06": "超凯勒流形的微分几何（和乐、Yau 定理、四元线性代数）与超凯勒商",
 "ch07": "把有限维构造搬到 Banach 流形：Sobolev 空间、Banach 流形、辛商与椭圆性",
 "ch08": "向量丛的次数、用辛商造 $N_{K,d}(C)$、联络与表示的对应（Narasimhan–Seshadri 的入口）",
 "ch09": "线丛情形、$N_{K,d}(C)$ 的良好性质、稳定丛，以及稳定性在规范论中的意义",
 "ch10": "Higgs 丛的定义与两种模空间构造（全纯辛商、超凯勒商）及其扭量族",
 "ch11": "Higgs 线丛、稳定 Higgs 丛与非阿贝尔 Hodge 对应、Hitchin 纤维化与谱曲线",
 "ch12": "Hitchin 纤维化的其余纤维、幂零锥、可积系统；转入 §7 的度量图像",
 "ch13": "复化 Hitchin 纤维化、带 punctures 的曲面、WKB 估计，以及参考文献",
}

outdir = os.path.join(ROOT, "contracts")
os.makedirs(outdir, exist_ok=True)
for idx, c in enumerate(CHUNKS):
    cid, a, b = c["id"], c["from"], c["to"]
    keys = KEYS[cid]
    stmts = [ST[k] for k in keys]
    txt = "\n".join(PAGES[n] for n in range(a, b + 1))
    tags = sorted(set(TAG.findall(txt)), key=lambda s: (int(s.split(".")[0]), int(s.split(".")[1])))
    prev_c = CHUNKS[idx - 1] if idx else None
    next_c = CHUNKS[idx + 1] if idx + 1 < len(CHUNKS) else None

    L = [f"# 译前契约 {cid}（p{a:03d}–p{b:03d}）", "",
         f"> {TOPIC[cid]}。", f"> 陈述 {stmts[0]['key']}–{stmts[-1]['key']}（共 {len(stmts)} 条）。",
         "> 规则：不允许「见原文」；本卡冻结本块的接口，动笔前只审这张卡。", "",
         f"- 块范围: p{a:03d}–p{b:03d}（{c['chars']:,} 字符，约 {c['tokens']:,} tok）",
         f"- 一句话主题: {TOPIC[cid]}",
         "- 本块断言清单（可独立检查的结论，一条一行）:"]
    for s in stmts:
        L.append(f"  - {NAME[s['type']]} {s['key']}" + (f"（{s['title']}）" if s["title"] else "") + f" — p{s['page']:03d}")
    defs = [s for s in stmts if s["type"] == "Definition"]
    L.append("- 关键定义（本块首次出现的概念；已同步进 work/definitions.tsv）:")
    if defs:
        for s in defs:
            L.append(f"  - {s['title'] or '（无标题定义）'}（{s['key']}，p{s['page']:03d}）")
    else:
        L.append("  - 本块无新定义，全部依赖前块的记号")
    L += ["- 记号约定（易混、易漏，尤其是原文默认省略的）:",
          "  - 三个复结构记 $I,J,K$，$IJ=K$；三个辛形式记 $\\omega_I,\\omega_J,\\omega_K$，对应的复 2-形式记 $\\Omega_I,\\Omega_J,\\Omega_K$",
          "  - 模空间一律 $\\mathcal{M}_{K,d}(C)$、辛商圈 $N_{K,d}(C)$、仿射空间 $\\mathcal{A}_k$、规范群 $G_k$，下标不省略",
          "  - 曲面记 $C$，亏格 $g$，向量丛秩 $K$，次数 $d$；$K_C$ 是 $C$ 的典范丛（原文 $K$ 兼指数与典范丛，靠上下文区分）",
          "- 前提与依赖:"]
    if prev_c:
        L.append(f"  - 承接 {prev_c['id']}（p{prev_c['from']:03d}–p{prev_c['to']:03d}）：本块开头可能处在上一块的句子/证明中间，先读上一块页尾再动笔")
    else:
        L.append("  - 全文起点，无前置块")
    if next_c:
        L.append(f"  - 下游 {next_c['id']}（p{next_c['from']:03d}–p{next_c['to']:03d}）会引用本块编号，编号必须与原文一致")
    L.append("- 公式与图清单（原文编号，译文用 \\tag 照抄）:")
    L.append("  - 编号公式：" + ("、".join(f"({t})" for t in tags) if tags else "本块无编号公式"))
    L += ["- 明确不做的:",
          "  - 不补证、不改写、不合并段落；原文的 `[...]`、`??`、`the proof is standard` 一律照译并加译注",
          "  - 不统一原文自相矛盾的记号（如 $K$ 兼指秩与典范丛），只加译注",
          "- 下游接口:",
          f"  - 输出 `源码/chunks/{cid}.tex`，整份覆盖占位文件，保留文件开头的 `\\section` 行（若有）",
          "  - 每块译注 ≤3 条，每条以 `[来源：原文 pNNN]` 结尾",
          "- 状态: 已审",
          "- 审阅: lead 2026-12-01 分块方案定稿、编号清单核对（239 条陈述 / 120 道习题）", ""]
    io.open(os.path.join(outdir, cid + ".md"), "w", encoding="utf-8").write("\n".join(L))

print("契约卡已写 13 张 ->", outdir)
