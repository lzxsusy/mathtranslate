# -*- coding: utf-8 -*-
"""检查 leanstmt 的 Lean 侧：声明存在、import 可解析、sorry 计数，并可选真跑 Lean。

用法：
  python tools/check_lean.py                          # 静态检查（不需要 Lean）
  python tools/check_lean.py --project ..\\formal      # 真跑 lake env lean（需要 elan/lake）
  python tools/check_lean.py --project <路径> --run --write-verification
  python tools/check_lean.py --project <路径> --run --compare-verification
                                                      # CI 模式：实测行与仓内
                                                      # verification.jsonl 比对，
                                                      # 忽略 checked_at；不一致 exit 1
  python tools/check_lean.py --run --lean-path <olean 目录> [--lean-path ...]
                                                      # 绕过 lake，lean 直跑 + LEAN_PATH
                                                      # （依赖检出冲突的旧工程用这条）
  python tools/check_lean.py --run --lean-path ... --require-pinned-mathlib
                                                      # 额外要求 LEAN_PATH 里的 mathlib
                                                      # rev 等于 lake-manifest 钉死值；
                                                      # 不等就 exit 1（版本漂移闸门）

产物：verification.jsonl（一行一卡：id / file / exit / sorry_count / status / checked_at）。
"""
from __future__ import annotations

import argparse
import datetime
import glob
import io
import json
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SORRY_RE = re.compile(r"\bsorry\b")
COMMENT_RE = re.compile(r"/-.*?-/|--[^\n]*", re.S)


def strip_comments(text: str) -> str:
    """粗略剥掉 Lean 注释（块注释按最短配对，够用）。"""
    return COMMENT_RE.sub(" ", text)


def cards() -> list[dict]:
    out = []
    for p in sorted(glob.glob(os.path.join(ROOT, "cards", "**", "*.json"), recursive=True)):
        out.append(json.load(io.open(p, encoding="utf-8")))
    return out


def lean_files() -> list[str]:
    base = os.path.join(ROOT, "lean")
    # lakefile.lean 是 Lake 的构建脚本，不是 ShuyiFormal 模块，别当库文件跑
    return sorted(p for p in glob.glob(os.path.join(base, "**", "*.lean"), recursive=True)
                  if os.path.basename(p) != "lakefile.lean")


DECL_RE = re.compile(r"^[ \t]*(?:noncomputable[ \t]+)?(?:axiom|opaque)[ \t]+([A-Za-z_][\w.']*)", re.M)
PUNIT_RE = re.compile(r":=[ \t]*PUnit\b")


def ledger_rows() -> list[dict]:
    p = os.path.join(ROOT, "gaps", "ledger.jsonl")
    if not os.path.isfile(p):
        return []
    return [json.loads(l) for l in io.open(p, encoding="utf-8") if l.strip()]


def check_gaps(files: dict[str, str]) -> int:
    """axiom/opaque 必须全部在 gaps/ledger.jsonl 登记；顺手报 `:= PUnit` 的历史债处数。"""
    rows = ledger_rows()
    registered = {(r.get("file"), r.get("name", "").rsplit(".", 1)[-1]) for r in rows}
    bad = 0
    for rel, text in sorted(files.items()):
        body = strip_comments(text)
        for m in DECL_RE.finditer(body):
            short = m.group(1)
            if (rel, short) not in registered:
                print(f"ERROR 缺口未登记：{rel} 的 {short}（axiom/opaque 须在 gaps/ledger.jsonl 登记）")
                bad += 1
        n_punit = len(PUNIT_RE.findall(body))
        if n_punit:
            print(f"NOTE {rel}: `:= PUnit` 占位 {n_punit} 处（历史债，只报数不拦）")
    print(f"gaps: {len(rows)} 条已登记 / {len(files)} 个 lean 文件")
    return bad


def static_check() -> int:
    bad = 0
    files = {os.path.relpath(p, ROOT).replace("\\", "/"): io.open(p, encoding="utf-8").read()
             for p in lean_files()}
    for c in cards():
        f = c["lean"]["file"]
        if f not in files:
            print(f"ERROR {c['id']}: 缺 Lean 文件 {f}")
            bad += 1
            continue
        text = files[f]
        short = c["lean"]["name"].rsplit(".", 1)[-1]
        if not re.search(r"(?:theorem|lemma|def)\s+" + re.escape(short) + r"\b", text):
            print(f"ERROR {c['id']}: {f} 里找不到声明 {short}")
            bad += 1
        for imp in c["lean"]["imports"]:
            if not imp.startswith("Mathlib.") and not imp.startswith("ShuyiFormal"):
                print(f"ERROR {c['id']}: import 看着不像 mathlib/本项目模块：{imp}")
                bad += 1
    bad += check_gaps(files)
    print(f"static: {len(cards())} cards / {len(files)} lean files, {bad} problem(s)")
    return bad


def find_exe(*names: str) -> str | None:
    """在 PATH 与 elan shim 目录里找可执行文件（`x` 与 `x.exe` 都试）。"""
    for n in names:
        for cand in (os.path.expanduser(f"~/.elan/bin/{n}"), shutil.which(n)):
            if cand and os.path.isfile(cand):
                return cand
    return None


def expand_lean_path(spec: list[str], project: str) -> list[str]:
    """展开 --lean-path：显式目录原样收；`auto` = 工程自己 .lake 下的 olean 目录。"""
    out: list[str] = []
    for s in spec:
        if s.strip().lower() == "auto":
            out.append(os.path.join(project, ".lake", "build", "lib", "lean"))
            out += sorted(glob.glob(os.path.join(project, ".lake", "packages", "*",
                                                 ".lake", "build", "lib", "lean")))
        else:
            out.append(os.path.abspath(s))
    return [p for p in out if os.path.isdir(p)]


VERIFY_KEYS = ("lean", "file", "exit", "file_sorry", "card_status",
               "lean_version", "mathlib_rev")


def compare_verification(rows: list[dict]) -> int:
    """实测行 vs 仓内 verification.jsonl；只比内容字段，checked_at 不算差异。"""
    path = os.path.join(ROOT, "verification.jsonl")
    if not os.path.isfile(path):
        print("ERROR 比对：找不到 verification.jsonl")
        return 1
    old = {r["id"]: r for r in
           (json.loads(l) for l in io.open(path, encoding="utf-8") if l.strip())}
    new = {r["id"]: r for r in rows}
    bad = 0
    for cid in sorted(new):
        if cid not in old:
            print(f"ERROR 比对：verification.jsonl 缺 {cid} 这一行")
            bad += 1
            continue
        for k in VERIFY_KEYS:
            if new[cid].get(k) != old[cid].get(k):
                print(f"ERROR 比对：{cid} 的 {k} 提交={old[cid].get(k)!r} "
                      f"实测={new[cid].get(k)!r}")
                bad += 1
    for cid in sorted(set(old) - set(new)):
        print(f"ERROR 比对：verification.jsonl 多出 {cid}（卡片里没有）")
        bad += 1
    print(f"compare: {len(new)} 行 / 差异 {bad} 处（忽略 checked_at）")
    return bad


MATHLIB_LEAN_SUFFIX = ["mathlib", ".lake", "build", "lib", "lean"]


def detect_mathlib_rev(paths: list[str]) -> tuple[str | None, str | None]:
    """从 --lean-path 目录里认出 mathlib 包根，读它检出点的 git rev。

    只认 `<mathlib>/.lake/build/lib/lean` 这一种形状；认不出返回 (None, None)。
    这样版本漂移会打印出来，而不是被 `verification.jsonl` 里卡片自报的 rev 掩盖。
    """
    for p in paths:
        parts = os.path.normpath(p).replace("\\", "/").split("/")
        if parts[-5:] == MATHLIB_LEAN_SUFFIX:
            root = "/".join(parts[:-4])
            try:
                r = subprocess.run(["git", "-C", root, "rev-parse", "HEAD"],
                                   capture_output=True, text=True, timeout=20)
            except (OSError, subprocess.SubprocessError):
                continue
            if r.returncode == 0 and r.stdout.strip():
                return r.stdout.strip(), root
    return None, None


def pinned_mathlib_rev(project: str) -> str | None:
    """读工程 lake-manifest.json 里 mathlib 的钉死 rev。"""
    p = os.path.join(project, "lake-manifest.json")
    if not os.path.isfile(p):
        return None
    try:
        man = json.load(io.open(p, encoding="utf-8"))
    except (OSError, ValueError):
        return None
    for pkg in man.get("packages", []):
        if pkg.get("name") == "mathlib":
            return pkg.get("rev")
    return None


def run_lean(project: str, write: bool, lean_path: list[str] | None = None,
             compare: bool = False, require_pinned: bool = False) -> int:
    # 两条路径：默认 lake env lean；给了 --lean-path 就 lean 直跑 + LEAN_PATH
    paths = expand_lean_path(lean_path, project) if lean_path else []
    if lean_path and not paths:
        print("ERROR --lean-path 展开后没有目录（路径写错，或 auto 时工程还没 lake build）")
        return 1
    lean = lake = None
    env = None
    if paths:
        lean = find_exe("lean.exe", "lean")
        if lean is None:
            print("ERROR 找不到 lean（需要 elan）；跳过 --run")
            return 1
        env = dict(os.environ)
        old = env.get("LEAN_PATH", "")
        env["LEAN_PATH"] = os.pathsep.join(paths + ([old] if old else []))
        print(f"lean={lean}  LEAN_PATH={len(paths)} dirs（分隔符 {os.pathsep!r}）")
        detected, mroot = detect_mathlib_rev(paths)
        pinned = pinned_mathlib_rev(project)
        if detected:
            print(f"mathlib（实测）= {detected}（{mroot}）")
        else:
            print("mathlib（实测）= 未识别（LEAN_PATH 里没有 mathlib 包根）")
        if pinned:
            print(f"mathlib（钉死）= {pinned}")
        if require_pinned:
            if not detected:
                print("ERROR --require-pinned-mathlib：认不出 LEAN_PATH 里的 mathlib 包根，无法核对版本")
                return 1
            if not pinned:
                print("ERROR --require-pinned-mathlib：lake-manifest.json 里没有 mathlib rev")
                return 1
            if detected != pinned:
                print(f"ERROR mathlib 版本不一致：实测 {detected} ≠ 钉死 {pinned}"
                      "（--require-pinned-mathlib）")
                return 1
        elif detected and pinned and detected != pinned:
            print(f"WARN mathlib 版本不一致：实测 {detected} ≠ 钉死 {pinned}；"
                  "本机 LEAN_PATH 路线不能替代钉死 rev 的验证（CI 走 lake 才用钉死 rev）")
    else:
        # 找 lake：优先 elan 的 shim
        lake = find_exe("lake.exe", "lake")
        if lake is None:
            print("ERROR 找不到 lake（需要 elan）；跳过 --run")
            return 1
    # 跑全部 .lean：卡引用的 + 没有被卡引用的（如定义层 GeomLanglands/Basic.lean）
    rel_files = sorted({c["lean"]["file"] for c in cards()} |
                       {os.path.relpath(p, ROOT).replace(os.sep, "/") for p in lean_files()})
    results = {}
    for rel in rel_files:
        # lean 文件相对包根是 lean/xxx，相对工程根要去掉 lean/ 前缀
        proj_rel = rel.split("lean/", 1)[-1]
        path = os.path.join(project, proj_rel.replace("/", os.sep))
        if not os.path.isfile(path):
            print(f"ERROR 工程里没有 {proj_rel}（先同步 lean/ 快照到工程）")
            return 1
        if paths:
            cmd = [lean, proj_rel.replace("/", os.sep)]
        else:
            cmd = [lake, "env", "lean", proj_rel.replace("/", os.sep)]
        print(f"$ {' '.join(cmd)}")
        r = subprocess.run(cmd, cwd=project, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", env=env)
        out = (r.stdout or "") + (r.stderr or "")
        n_sorry = len(SORRY_RE.findall(strip_comments(io.open(path, encoding="utf-8").read())))
        results[proj_rel] = dict(exit=r.returncode, sorry=n_sorry,
                                 errors=[l for l in out.splitlines() if "error" in l][:5])
        print(f"  exit={r.returncode} file_sorry={n_sorry}")
    # 没有被卡片引用的文件（如定义层 GeomLanglands/Basic.lean）失败也要拦
    card_rel = {c["lean"]["file"].split("lean/", 1)[-1] for c in cards()}
    bad = 0
    for rel, res in sorted(results.items()):
        if rel not in card_rel and res["exit"] != 0:
            print(f"ERROR {rel}: 编译失败（未被卡片引用）：{res['errors']}")
            bad += 1
    # 逐卡写 verification
    today = datetime.date.today().isoformat()
    rows = []
    for c in cards():
        proj_rel = c["lean"]["file"].split("lean/", 1)[-1]
        res = results.get(proj_rel, dict(exit=99, sorry=0, errors=["not run"]))
        if res["exit"] != 0:
            print(f"ERROR {c['id']}: 编译失败：{res['errors']}")
            bad += 1
        elif res["sorry"] > 0 and c["verification"]["status"] != "gap":
            print(f"ERROR {c['id']}: 文件含 sorry 但卡是 certified")
            bad += 1
        rows.append(dict(id=c["id"], lean=c["lean"]["name"], file=c["lean"]["file"],
                         exit=res["exit"], file_sorry=res["sorry"],
                         card_status=c["verification"]["status"],
                         lean_version=c["verification"]["lean_version"],
                         mathlib_rev=c["verification"]["mathlib_rev"],
                         checked_at=today))
    cmp_bad = compare_verification(rows) if compare else 0
    if write:
        if bad:
            print("ERROR 编译有错，不写 verification.jsonl")
        else:
            out = os.path.join(ROOT, "verification.jsonl")
            with io.open(out, "w", encoding="utf-8", newline="\n") as f:
                for r in rows:
                    f.write(json.dumps(r, ensure_ascii=False) + "\n")
            print(f"wrote {out} rows={len(rows)}")
    bad += cmp_bad
    print("OK" if not bad else "FAIL")
    return bad


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default=None, help="lake 工程根（含 lakefile.lean）；--run 时默认 lean/")
    ap.add_argument("--run", action="store_true", help="真的调用 lake env lean（或 --lean-path 时 lean 直跑）")
    ap.add_argument("--lean-path", action="append", default=None, metavar="DIR",
                    help="用 lean 直跑并把 DIR 收进 LEAN_PATH（可重复；auto = 工程自己的 .lake）")
    ap.add_argument("--write-verification", action="store_true")
    ap.add_argument("--compare-verification", action="store_true",
                    help="把本次实测与 verification.jsonl 比对（忽略 checked_at），不一致 exit 1")
    ap.add_argument("--require-pinned-mathlib", action="store_true",
                    help="LEAN_PATH 里的 mathlib rev 必须等于 lake-manifest 钉死值，否则 exit 1")
    args = ap.parse_args()
    bad = static_check()
    if args.run:
        if not args.project:
            args.project = os.path.join(ROOT, "lean")
            if not os.path.isdir(args.project):
                print("ERROR --run 需要 --project（默认的 lean/ 不存在）")
                return 1
        bad += run_lean(args.project, args.write_verification, args.lean_path,
                        args.compare_verification, args.require_pinned_mathlib)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
