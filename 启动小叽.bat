@echo off
chcp 65001 >nul
cd /d "%~dp0app"
where pythonw >nul 2>nul
if %errorlevel%==0 (
  start "" pythonw chi_pet_standalone.py
  exit /b
)
where pyw >nul 2>nul
if %errorlevel%==0 (
  start "" pyw chi_pet_standalone.py
  exit /b
)
where python >nul 2>nul
if %errorlevel%==0 (
  start "" python chi_pet_standalone.py
  exit /b
)
echo.
echo [Chi] Python not found. Please install Python 3.10+ from python.org
echo and tick "Add python.exe to PATH", then run this file again.
echo.
pause
