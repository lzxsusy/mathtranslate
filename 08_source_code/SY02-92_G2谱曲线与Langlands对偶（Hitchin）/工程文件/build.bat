@echo off
chcp 65001 >nul
rem SY02-92 一键编译：三遍 xelatex，成品复制到 deliverable
cd /d "%~dp0..\源码"
for /L %%i in (1,1,3) do (
  echo === xelatex pass %%i ===
  xelatex -interaction=nonstopmode -halt-on-error main.tex
  if errorlevel 1 goto :err
)
if not exist "..\deliverable" mkdir "..\deliverable"
copy /Y main.pdf "..\deliverable\SY02-92_G2谱曲线与Langlands对偶_译注本.pdf" >nul
echo OK: deliverable\SY02-92_G2谱曲线与Langlands对偶_译注本.pdf
exit /b 0
:err
echo FAILED on pass %%i -- see main.log
exit /b 1
