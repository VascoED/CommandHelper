@echo off
REM Instalador online do Command Helper (wrapper para install.ps1).
REM Duplo clique ou: install.bat [-Force] [-Source] [-NoPath] [-Uninstall] [-KeepData]
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0install.ps1" %*
pause
