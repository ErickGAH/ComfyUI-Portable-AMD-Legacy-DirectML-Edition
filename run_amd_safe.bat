@echo off
setlocal

:: CONFIGURACION DE RUTAS
set "PYTHON_DIR=%~dp0python_embeded"
set "PATH=%PYTHON_DIR%;%PYTHON_DIR%\Scripts;%PATH%"

:: 1. VERIFICACION RAPIDA
"%PYTHON_DIR%\python.exe" check_setup.py

:: Si el verificador encuentra un error grave (exit 1), se detiene.
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [!] CORRIGE LOS ERRORES ANTES DE CONTINUAR.
    pause
    exit /b
)

:: 2. ARRANQUE
cls
echo Iniciando ComfyUI...
:: Usamos main.py dentro de la carpeta ComfyUI
"%PYTHON_DIR%\python.exe" -s ComfyUI\main.py --directml --preview-method auto --windows-standalone-build

pause