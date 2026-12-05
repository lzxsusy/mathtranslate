@echo off
chcp 65001 >nul
rem SY02-91 编译脚本（XeLaTeX，三遍）
setlocal
cd /d "%~dp0..\源码"
if not exist "..\deliverable" mkdir "..\deliverable"
for /L %%i in (1,1,3) do (
  echo === pass %%i ===
  xelatex -interaction=nonstopmode -halt-on-error main.tex || goto :err
)
if exist main.pdf (
  copy /y main.pdf "..\deliverable\SY02-91_拓扑场论高阶范畴及其应用_译注本.pdf" >nul
  echo OK: deliverable\SY02-91_拓扑场论高阶范畴及其应用_译注本.pdf
) else (
  echo FAIL: main.pdf not produced
  exit /b 1
)
exit /b 0
:err
echo FAIL: xelatex error, see main.log
exit /b 1
