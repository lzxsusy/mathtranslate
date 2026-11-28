# -*- coding: utf-8 -*-
"""整卷编译：xelatex 多遍 → build/vol2.pdf，并汇总错误/警告。

用法： python tools/build_vol2.py [--passes 3] [--fresh]
"""
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
XELATEX = Path(r"C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64/xelatex.exe")


def run_pass(n, fresh=False):
    cmd = [str(XELATEX), "-interaction=nonstopmode", "-halt-on-error",
           f"-output-directory={BUILD}", "main-vol2.tex"]
    t0 = time.time()
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
    log = BUILD / "main-vol2.log"
    text = log.read_text(encoding="utf-8", errors="replace") if log.exists() else p.stdout
    errs = [ln for ln in text.splitlines() if ln.startswith("!")]
    miss = [ln for ln in text.splitlines() if "Missing character" in ln]
    over = [ln for ln in text.splitlines() if "Overfull \\hbox" in ln]
    pages = ""
    m = re.search(r"Output written on .*?\((\d+) pages?", text)
    if m:
        pages = m.group(1)
    print(f"pass {n}: exit={p.returncode} pages={pages or '?'} errors={len(errs)} "
          f"missing={len(miss)} overfull={len(over)} ({time.time()-t0:.0f}s)")
    for e in errs[:8]:
        print("   ", e[:160])
    return p.returncode, text


def main():
    passes = 3
    if "--passes" in sys.argv:
        passes = int(sys.argv[sys.argv.index("--passes") + 1])
    rc = 0
    for i in range(1, passes + 1):
        rc, _ = run_pass(i, "--fresh" in sys.argv and i == 1)
        if rc != 0:
            print("编译失败，停在 build/main-vol2.log 的 ! 处。")
            return rc
    src = BUILD / "main-vol2.pdf"
    dst = BUILD / "vol2.pdf"
    if src.exists():
        shutil.copy2(src, dst)
        print(f"输出：{dst.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
