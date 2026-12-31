@echo off
title Z0 Miner - jalankan
cd /d "%~dp0"
echo ================================================
echo  Z0 Miner - Laptop (CPU 4 thread)
echo ================================================
echo.
python z2_setup.py
if errorlevel 1 (
  echo.
  echo Z0_ADDRESS belum diisi. Lihat RUN-PC.md langkah 1-2.
  pause
  exit /b 1
)
echo.
echo Jalankan miner sekarang...
cd miner\z0-miner-1.0.0-windows-x86_64-cuda
mine.bat
pause
