@echo off
cd /d "%~dp0"
set "PY=.venv\Scripts\python.exe"
if exist "%PY%" goto siap
py -3.12 -m venv .venv
if errorlevel 1 goto gagal
:siap
"%PY%" -m pip install -r requirements.txt
if errorlevel 1 goto gagal
"%PY%" -m streamlit run app.py
if errorlevel 1 goto gagal
exit /b 0
:gagal
echo Pastikan Python 3.12 terpasang dan internet tersedia untuk instalasi.
pause
exit /b 1
