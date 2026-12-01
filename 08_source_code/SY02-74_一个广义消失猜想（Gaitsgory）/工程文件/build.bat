@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0..\源码"
if not exist "..\deliverable" mkdir "..\deliverable"
xelatex -interaction=nonstopmode -halt-on-error main.tex
if errorlevel 1 goto fail
xelatex -interaction=nonstopmode -halt-on-error main.tex
if errorlevel 1 goto fail
xelatex -interaction=nonstopmode -halt-on-error main.tex
if errorlevel 1 goto fail
copy /Y main.pdf "..\deliverable\SY02-74_一个广义消失猜想_译注本.pdf" >nul
echo BUILD OK
goto :eof
:fail
echo BUILD FAILED
