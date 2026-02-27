@echo off
REM Build a standalone Windows executable using PyInstaller
REM Usage: double-click this file or run from a Developer PowerShell

echo Installing/ensuring PyInstaller is available...
py -m pip install --user pyinstaller

echo Building executable (one-file, windowed)...
py -m PyInstaller --noconfirm --onefile --windowed --name "FX991ES_Calc" "%~dp0calculator_fx991es.py"

if exist "%~dp0dist\FX991ES_Calc.exe" (
    echo Build succeeded. Executable created at: "%~dp0dist\FX991ES_Calc.exe"
    echo You can now create an installer (see README).
) else (
    echo Build failed. See PyInstaller output above for errors.
)

pause
