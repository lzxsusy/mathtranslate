# -*- coding: utf-8 -*-
r"""unify_kw.py —— 把物理配套页 kapustin-witten.md 与综述页统一（2026-11-28）。

做四件事：
1. 物理页 front matter：版本、日期、related、compiled_from 真 hash（原为 pending，
   且 canonical-parameter 误作 concept，实为 deriv）。
2. 物理页正文：补 kw 卡宏（导航到资料卡）、修 Scholze 1252 页码、去掉仓库外绝对路径、
   去掉 Ψ=h 的重复定义、标题去点号、加两页分工与资料卡索引。
3. 综述页 §7.4：把一句占位换成指向物理页的接口段（≤150 字）。
4. hub 页：登记物理页为子页与分支入口。
"""
import hashlib
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[5]          # datasets/encyclopedia/pages/work/survey-v1 → repo
sys.path.insert(0, str(REPO))
PAGES = REPO / "datasets/encyclopedia/pages"
KW = PAGES / "kapustin-witten.md"
SURVEY = PAGES / "geometric-langlands.md"
HUB = PAGES / "langlands-program.md"

CARDS = [
    ("kw/concept/langlands-dual-group", "concepts/langlands-dual-group.json", "对偶群"),
    ("kw/concept/n4-sym-theory", "concepts/n4-sym-theory.json", "N=4 超杨–米尔斯"),
    ("kw/concept/topological-twist", "concepts/topological-twist.json", "拓扑扭化"),
    ("kw/deriv/canonical-parameter", "derivations/canonical-parameter.json", "参数 Ψ"),
    ("kw/concept/hitchin-moduli", "concepts/hitchin-moduli.json", "Hitchin 模空间"),
    ("kw/deriv/sdual-mirror", "derivations/sdual-mirror.json", "S-对偶 = 镜像"),
    ("kw/concept/eigenbrane", "concepts/eigenbrane.json", "特征膜"),
    ("kw/deriv/gno-to-langlands", "derivations/gno-to-langlands.json", "GNO → Langlands"),
    ("kw/concept/canonical-coisotropic-brane", "concepts/canonical-coisotropic-brane.json", "c.c. 膜"),
]


def sha16(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def sub1(s: str, old: str, new: str, tag: str) -> str:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"[FAIL] {tag}: count={n}\n  {old[:80]!r}")
    return s.replace(old, new)


def main() -> int:
    s = KW.read_text(encoding="utf-8")

    # ---- 1. front matter -------------------------------------------------
    s = sub1(s, "version: 0.1", "version: 1.0.0", "kw version")
    s = sub1(s, "updated: 2026-11-27", "updated: 2026-11-28", "kw updated")
    s = sub1(
        s,
        "readers: 研究生（懂层与叠、知道 Hitchin 模空间的定义；不要求量子场论背景）",
        "related:\n  - page/geometric-langlands\nreaders: 研究生（懂层与叠、知道 Hitchin 模空间的定义；不要求量子场论背景）",
        "kw related",
    )
    old_cf = re.search(r"compiled_from:\n(?:  - id: .*\n    hash: .*\n)+", s)
    if not old_cf:
        raise SystemExit("[FAIL] compiled_from block not found")
    rows = []
    for cid, rel, _ in CARDS:
        f = REPO / "datasets/kw06/cards" / rel
        if not f.exists():
            raise SystemExit(f"[FAIL] missing card file {f}")
        rows.append(f"  - id: {cid}\n    hash: {sha16(f)}\n")
    s = s[: old_cf.start()] + "compiled_from:\n" + "".join(rows) + s[old_cf.end():]

    # ---- 2. 标题统一（去 "0. " 的点号）---------------------------------
    s = re.sub(r"^## (\d+)\. ", r"## \1 ", s, flags=re.M)

    # ---- 3. 顶部互链 ----------------------------------------------------
    s = sub1(
        s,
        "> 本页是 page/geometric-langlands 的物理侧配套稿。",
        "> 本页是[几何 Langlands 综述](geometric-langlands.md)的物理侧配套稿（两页统稿版，2026-11-28）。",
        "kw top link",
    )

    # ---- 4. 正文 card 宏（每个概念导航到资料卡）------------------------
    ins = [
        ("有 16 个超荷。", "有 16 个超荷 {{card:kw/concept/n4-sym-theory}}。"),
        ("两笔账是同一笔。", "两笔账是同一笔 {{card:kw/concept/langlands-dual-group}}{{card:kw/deriv/gno-to-langlands}}。"),
        ("细节见 {{entry:qft/instanton}} 与扭化卡。", "细节见 {{entry:qft/instanton}} 与 {{card:kw/concept/topological-twist}}。"),
        ("其中 $g$ 是 $C$ 的亏格。", "其中 $g$ 是 $C$ 的亏格 {{card:kw/concept/hitchin-moduli}}。"),
        ("两个值特别重要（§3.2, 印刷 p.25；§5.3, 印刷 p.70）：",
         "两个值特别重要{{card:kw/deriv/canonical-parameter}}（§3.2, 印刷 p.25；§5.3, 印刷 p.70）："),
        ("把“对偶群”与“Hecke 特征层”接上。", "把“对偶群”与“Hecke 特征层”接上 {{card:kw/deriv/sdual-mirror}}。"),
        ("所以它是一族平坦丛的纤维。", "所以它是一族平坦丛的纤维 {{card:kw/concept/eigenbrane}}。"),
        ("简称 c.c. 膜）：", "简称 c.c. 膜）{{card:kw/concept/canonical-coisotropic-brane}}："),
    ]
    for a, b in ins:
        s = sub1(s, a, b, f"kw insert {a[:18]}")

    # ---- 5. 事实修正 ----------------------------------------------------
    s = sub1(
        s,
        "（2026，§2 定理 2.11、2.12，p.18）",
        "（2026，§2 定理 2.11、2.12；中译 p.14，原版 p.19–20）",
        "kw scholze page 1",
    )
    s = sub1(
        s,
        "（定理 2.11、2.12，p.18）",
        "（定理 2.11、2.12；中译 p.14，原版 p.19–20）",
        "kw scholze page 2",
    )
    s = sub1(
        s,
        "逐页文本已抽到 `C:\\Users\\admin\\Downloads\\_kw_audit\\pages\\pNNN.txt`（`p{印刷页+1}.txt`），引文可逐字复核。",
        "逐页文本抽取与逐条核对记录见 `datasets/kw06/AUDIT-2026-11-27.md`（本页引文均已对原文逐字复核）。",
        "kw abs path",
    )
    s = sub1(
        s,
        "这也说明 $\\Psi$ 不只管二维模型，还管 D-模的扭化：$\\Psi=h$（$h$ 为 $G$ 的对偶 Coxeter 数）时扭化消失，得到的是无扭的普通 D-模。",
        "这也说明 $\\Psi$ 不只管二维模型，还管 D-模的扭化：$\\Psi=h$ 时扭化消失，得到的是无扭的普通 D-模。",
        "kw psi dup",
    )

    # ---- 6. 两页分工 ----------------------------------------------------
    s = sub1(
        s,
        "读法建议：§1–§4 先建立“对偶群—扭化—紧化—$\\Psi$”四件事，再读 §5 的镜像；§6–§8 是物理侧的主体，配数学页 §2–§3 一起看；§9 是全景；§10 决定你引用时该说“物理图像”还是“定理”。",
        "读法建议：§1–§4 先建立“对偶群—扭化—紧化—$\\Psi$”四件事，再读 §5 的镜像；§6–§8 是物理侧的主体，配[综述页](geometric-langlands.md) §2–§3 一起看；§9 是全景；§10 决定你引用时该说“物理图像”还是“定理”。\n\n"
        "两页分工：本页 §1–§5 对应综述页 §1/§3（谱定理、Hecke、谱作用）的物理读法；本页 §6–§8 对应综述页 §2（陈述）与 §6（Whittaker/Eisenstein/Kac–Moody）的物理对应物；本页 §10 的两个 gap 与综述页 §7 的“未知”合起来才是完整图景。综述页给**定理**，本页只给**机制**，两页不互相替代。",
        "kw division",
    )

    # ---- 7. 资料卡索引 --------------------------------------------------
    rows = []
    for cid, rel, label in CARDS:
        sec = {
            "kw/concept/langlands-dual-group": "§1",
            "kw/deriv/gno-to-langlands": "§1",
            "kw/concept/n4-sym-theory": "§1",
            "kw/concept/topological-twist": "§2",
            "kw/concept/hitchin-moduli": "§3",
            "kw/deriv/canonical-parameter": "§4",
            "kw/deriv/sdual-mirror": "§5",
            "kw/concept/eigenbrane": "§6",
            "kw/concept/canonical-coisotropic-brane": "§8",
        }[cid]
        rows.append(f"| `{cid}` | {label} | {sec} | [{Path(rel).name}](../../kw06/cards/{rel}) |")
    s = s.rstrip() + (
        "\n\n## 15 资料卡索引\n\n"
        "本页正文的 card 宏与下列资料卡一一对应（路径相对本页；`compiled_from` 记录同一批卡的 sha256 前 16 位）：\n\n"
        "| 卡 id | 概念 | 出现 | 文件 |\n|---|---|---|---|\n" + "\n".join(rows) + "\n"
    )

    KW.write_text(s, encoding="utf-8", newline="\n")

    # ---- 8. 综述页 §7.4 -------------------------------------------------
    t = SURVEY.read_text(encoding="utf-8")
    t = sub1(
        t,
        "S-对偶读法属《超对称场论》卷（Kapustin–Witten），本页只留接口，不解释任何物理{{card:bzg/concept/physics-s-duality}}。",
        "S-对偶读法属物理侧，完整叙述见配套页 [Kapustin–Witten 理论：电磁对偶如何导出几何 Langlands](kapustin-witten.md)："
        "N=4 超杨–米尔斯 → GL 扭化 → 沿 C 紧化 → Hitchin 模空间的镜像 → 't Hooft 算子 = Hecke 算子 → c.c. 膜给 D-模。"
        "它给的是物理机制与一致性论证，不是证明；数学侧的证明见 §5–§6。本页只留这一句接口{{card:bzg/concept/physics-s-duality}}。",
        "survey 7.4",
    )
    SURVEY.write_text(t, encoding="utf-8", newline="\n")

    # ---- 9. hub 页 ------------------------------------------------------
    h = HUB.read_text(encoding="utf-8")
    h = sub1(h, "children:\n  - page/geometric-langlands", "children:\n  - page/geometric-langlands\n  - page/kapustin-witten", "hub children")
    h = sub1(
        h,
        "| 几何 Langlands（函数域、曲线） | $\\operatorname{Bun}_G(X)$ 上的反常层 | $X$ 上的 $\\hat G$-局部系统 | [几何 Langlands 对应：从谱定理到五部曲](geometric-langlands.md) |",
        "| 几何 Langlands（函数域、曲线） | $\\operatorname{Bun}_G(X)$ 上的反常层 | $X$ 上的 $\\hat G$-局部系统 | [几何 Langlands 对应：从谱定理到五部曲](geometric-langlands.md) |\n"
        "| 几何 Langlands（物理侧） | 四维 $\\mathcal N=4$ 超杨–米尔斯沿曲线紧化 | Hitchin 模空间上的镜像与 't Hooft 算子 | [Kapustin–Witten 理论](kapustin-witten.md) |",
        "hub branch",
    )
    h = sub1(
        h,
        "- 与 `page/geometric-langlands` 的互链验收。",
        "- 物理页与数学页的术语对照（已建立：两页互链，物理页 §11 与资料卡索引）。",
        "hub todo",
    )
    HUB.write_text(h, encoding="utf-8", newline="\n")

    for f in (KW, SURVEY, HUB):
        print(f"[ok] {f.relative_to(REPO)} {f.stat().st_size}B")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
