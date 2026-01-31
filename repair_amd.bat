@echo off
setlocal

:: =========================================================
::  BOTÓN DE PÁNICO V2 - AMD DIRECTML (PYTHON 3.12)
:: =========================================================
::  ACCIONES:
::  1. Elimina onnxruntime-gpu (NVIDIA) y onnxruntime (CPU).
::  2. Elimina versiones de Torch corruptas.
::  3. Reinstala TODO el stack compatible con AMD desde cero.
:: =========================================================

set "PYTHON_DIR=%~dp0python_embeded"
set "PATH=%PYTHON_DIR%;%PYTHON_DIR%\Scripts;%PATH%"

echo.
echo [FASE 1/3] EXTERMINANDO CONFLICTOS...
echo Borrando librerias de NVIDIA y versiones incorrectas...
:: El flag -y confirma automaticamente para que no te pregunte
"%PYTHON_DIR%\python.exe" -m pip uninstall -y onnxruntime onnxruntime-gpu torch torchvision torchaudio torch-directml comfyui-frontend-package

echo.
echo [FASE 2/3] INSTALANDO BASE CPU (ESTABILIDAD)...
echo Instalando Torch 2.4.1 (Version CPU limpia)...
:: Instalamos la base CPU para que el audio no busque drivers NVIDIA
"%PYTHON_DIR%\python.exe" -m pip install torch==2.4.1 torchvision==0.19.1 torchaudio==2.4.1 --index-url https://download.pytorch.org/whl/cpu

echo.
echo [FASE 3/3] ACTIVANDO ACELERACION AMD (DIRECTML)...
echo Instalando onnxruntime-directml y torch-directml...
:: Aqui instalamos onnxruntime-directml que es el critico para tus nodos de vision
"%PYTHON_DIR%\python.exe" -m pip install torch-directml onnxruntime-directml comfyui-frontend-package comfyui-workflow-templates "numpy<2.0"

echo.
echo =========================================================
echo  SISTEMA RESTAURADO.
echo  - Motor Grafico: DirectML (AMD)
echo  - Aceleracion ONNX: Activada (AMD)
echo  - Audio: Modo Seguro (CPU)
echo =========================================================
pause