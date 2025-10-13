@echo off
REM Lance la calculatrice en utilisant des chemins complets avec guillemets
python "d:\Cours2\Qauliter&test\tp1\calculatrice_launcher.py"
if errorlevel 1 (
    echo Erreur lors du lancement de la calculatrice
    pause
    exit /b 1
)