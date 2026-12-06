# -*- coding: utf-8 -*-
"""编译 + 质检 + 拷成品：三遍 xelatex，统计 error / Overfull / Missing character / 未定义引用。"""
import hashlib, re, shutil, subprocess, sys, os

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "源码")
NAME = "SY02-96_从局部类域论到曲线"
OUTDIR = os.path.join(ROOT, "成品")
MIKTEX = r"C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64"

env = dict(os.environ)
env["PATH"] = MIKTEX + os.pathsep + env.get("PATH", "")


def run_xelatex(i):
    print(f"=== xelatex 第 {i} 遍 ===", flush=True)
    p = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                       cwd=SRC, env=env, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    out = p.stdout or ""
    bad = [ln for ln in out.splitlines()
           if ln.startswith("!") or "Overfull" in ln or "Missing character" in ln
           or "Undefined control" in ln]
    if p.returncode:
        print("\n".join(bad[-30:]))
        print("---- 末尾 1500 字 ----")
        print(out[-1500:])
        print(p.stderr[-1000:])
        sys.exit(2)
    print("exit 0" + (f", 警告行 {len(bad)} 条" if bad else ""))


for i in (1, 2, 3):
    run_xelatex(i)

log = open(os.path.join(SRC, "main.log"), encoding="utf-8", errors="replace").read()
errors = len(re.findall(r"^!", log, re.M))
overfull = len(re.findall(r"Overfull \\hbox", log))
vbox = len(re.findall(r"Overfull \\vbox", log))
missing = len(re.findall(r"Missing character", log))
undef = len(re.findall(r"Reference .* undefined", log)) + len(re.findall(r"Citation .* undefined", log))
print(f"errors={errors} overfull_hbox={overfull} overfull_vbox={vbox} "
      f"missing_char={missing} undefined={undef}")

pdf = os.path.join(SRC, "main.pdf")
data = open(pdf, "rb").read()
m = re.search(r"Output written on .*?\((\d+) pages?", log)
pages = int(m.group(1)) if m else 0
os.makedirs(OUTDIR, exist_ok=True)
dst = os.path.join(OUTDIR, NAME + ".pdf")
shutil.copyfile(pdf, dst)
print(f"pages={pages} bytes={os.path.getsize(dst)} "
      f"sha256={hashlib.sha256(open(dst, 'rb').read()).hexdigest()[:16]}")
print(f"output={dst}")
sys.exit(1 if (errors or overfull or vbox or missing) else 0)
