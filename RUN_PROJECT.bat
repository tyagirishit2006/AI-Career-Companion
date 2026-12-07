@echo off
title AI Career Companion
cd /d "%~dp0"
echo.
echo ==========================================
echo       AI CAREER COMPANION
echo ==========================================
if not exist ".venv\Scripts\python.exe" (
  echo Creating private Python environment...
  python -m venv .venv
  if errorlevel 1 (echo Python environment creation failed. Check Python installation and PATH.& pause & exit /b 1)
)
echo Preparing pip...
".venv\Scripts\python.exe" -m ensurepip --upgrade
echo Installing requirements...
".venv\Scripts\python.exe" -m pip install --upgrade pip
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (echo Installation failed. Check internet access or device application-control restrictions.& pause & exit /b 1)
echo Launching Career Companion...
".venv\Scripts\python.exe" -m streamlit run app.py
pause
