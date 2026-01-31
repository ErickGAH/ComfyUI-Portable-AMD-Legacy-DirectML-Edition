@echo off
setlocal

:: TITULO
title ComfyUI - MODO CPU (SAFE MODE)

:: CONFIGURACION DE RUTAS
set "PYTHON_DIR=%~dp0python_embeded"
set "PATH=%PYTHON_DIR%;%PYTHON_DIR%\Scripts;%PATH%"

:: LIMPIEZA VISUAL
cls
echo ======================================================
echo   INICIANDO COMFYUI EN MODO CPU (LENTO PERO SEGURO)
echo ======================================================
echo   [!] La generacion sera MUY lenta comparada con GPU.
echo   [!] Este modo es ideal para depurar errores.
echo   [!] Se ignorara DirectML y cualquier tarjeta grafica.
echo ======================================================
echo.

:: EJECUCION
:: --cpu: Fuerza a Torch a no buscar ninguna GPU
:: --windows-standalone-build: Asegura compatibilidad de rutas
"%PYTHON_DIR%\python.exe" -s ComfyUI\main.py --cpu --windows-standalone-build

pause