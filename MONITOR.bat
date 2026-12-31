@echo off
title Z0 Monitor - cek saldo
cd /d "%~dp0"
:loop
cls
echo ================================================
echo  Z0 Monitor - %date% %time%
echo ================================================
echo.
python z1_monitor.py --once
echo.
echo --- refresh 60 detik (Ctrl+C untuk berhenti) ---
timeout /t 60 /nobreak >nul
goto loop
