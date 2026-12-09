#!/bin/bash
# 逐块应用 TODO 替换并单遍编译验证；出错回退该块并停止。
set -u
PROJ="/c/Users/admin/Desktop/GMN系列/01_翻译/GMN3_1006.0146"
SRC="$PROJ/源码"
XELATEX="/c/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64/xelatex.exe"
cd "$PROJ" || exit 1
for n in 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16; do
  f="chunks/ch$n.tex"
  [ -f "$SRC/$f" ] || { echo "ch$n MISSING"; continue; }
  [ -f "$SRC/$f.bak" ] || cp "$SRC/$f" "$SRC/$f.bak"
  out=$(PYTHONIOENCODING=utf-8 python 工程文件/work/fix_todo.py --apply --only "ch$n.tex" 2>&1)
  cd "$SRC" || exit 1
  "$XELATEX" -interaction=nonstopmode -halt-on-error main.tex > /dev/null 2>&1
  rc=$?
  err=$(grep -m3 -E '^! ' main.log 2>/dev/null | tr '\n' '|')
  if [ $rc -ne 0 ] || [ -n "$err" ]; then
    cp "$SRC/$f.bak" "$SRC/$f"
    echo "ch$n FAIL rc=$rc err=$err -> restored"
    exit 2
  fi
  echo "ch$n OK $out"
  cd "$PROJ" || exit 1
done
echo ALL_DONE
