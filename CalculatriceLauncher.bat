@echo off
REM Escape special characters in path
setlocal EnableDelayedExpansion

REM Change to script directory
pushd "%~dp0"

REM Get full path to Python and script
set "SCRIPT=%~dp0calculatrice_launcher.py"

REM Try venv Python first
if exist "venv\Scripts\python.exe" (
    "venv\Scripts\python.exe" "%SCRIPT%"
    exit /b
)

REM Try PYTHON environment variable
if defined PYTHON (
    "%PYTHON%" "%SCRIPT%"
    exit /b
)

REM Fallback to system Python
python "%SCRIPT%"

if errorlevel 1 (
    echo Erreur lors du lancement de la calculatrice
    pause
    exit /b 1
)

python "%SCRIPT%"

PAUSE
