# ComfyUI Portable: AMD Legacy & DirectML Edition

![Platform](https://img.shields.io/badge/platform-Windows_10%2F11-blue) ![Backend](https://img.shields.io/badge/backend-DirectML-red) ![License](https://img.shields.io/badge/license-GPL3.0-green)

**Languages:** [ 🇬🇧 English ](#english) | [ 🇪🇸 Español ](#spanish)

---

<a name="english"></a>
## 🇬🇧 English Documentation

This is a modified distribution of **ComfyUI** engineered for Windows environments that lack native CUDA or ROCm support. It leverages the **DirectML** backend to enable generative AI workflows on legacy AMD Radeon GPUs and Ryzen APUs.

### Overview

The primary objective of this distribution is stability on unsupported hardware. It includes a custom wrapper system that prevents common configuration errors, specifically targeting issues related to `torch-directml`, `numpy` versions, and conflicting NVIDIA-specific libraries.

### Key Features

**AMD Safe Mode**
Custom startup scripts enforce the `--directml` flag and specific preview methods to ensure compatibility with non-CUDA hardware.

**Environment Auditing**
The system includes a pre-flight check script (`check_setup.py`) that scans the Python environment before execution. It automatically detects:
* Incompatible `numpy` versions (v2.0+).
* Conflicting libraries such as `xformers`, `bitsandbytes`, or `cupy`.
* Missing DirectML dependencies.

**Protected Update Mechanism**
The custom update utility (`update_safe.py`) synchronizes the core ComfyUI repository without automatically modifying the embedded python environment. If an update introduces new dependencies in `requirements.txt`, the script halts installation and generates a report, preventing the corruption of the DirectML configuration.

### Installation

1.  **Download** the release archive.
2.  **Extract** `ComfyUI_windows_portable` to a root directory (e.g., `C:\AI\ComfyUI`) to avoid path length issues.
3.  **Ensure** no system-wide Python installation interferes with the embedded environment.

### Usage

Locate the batch scripts in the root directory to operate the software.

#### Standard Execution
**`run_amd_safe.bat`**
This is the standard launcher for AMD hardware. It performs the environment audit and initializes ComfyUI with DirectML optimization. Recommended for Ryzen APUs and Radeon RX series (RX 500, Vega, RX 5000/6000/7000).

#### Debug Mode
**`run_cpu_safe.bat`**
Forces execution on the CPU. Use this mode for debugging workflow errors or if Video RAM (VRAM) is insufficient. Note that generation times will be significantly higher.

#### System Update
**`update/run_safe_update.bat`**
Updates the ComfyUI core files. This script safeguards the local environment by blocking automatic dependency installation. If new requirements are detected, check the generated log file `NUEVOS_REQUISITOS_DETECTADOS.txt`.

### Troubleshooting

If the application closes immediately upon launch, run the `.bat` file via Command Prompt (cmd) to view the audit logs. Common error codes include:

* **[CORE] FALTA 'torch-directml':** Indicates the Python environment is corrupt or incorrect.
* **[PELIGRO] Se detectó 'xformers':** An NVIDIA-exclusive library is installed. This must be removed to restore DirectML functionality.
* **[CRITICO] NumPy v2.x detectado:** The installed version of NumPy is incompatible. Downgrade to a version lower than 2.0.

---

<a name="spanish"></a>
## 🇪🇸 Documentación en Español

Esta es una distribución modificada de **ComfyUI** diseñada para entornos Windows que carecen de soporte nativo para CUDA o ROCm. Utiliza el backend **DirectML** para habilitar flujos de trabajo de IA generativa en GPUs AMD Radeon antiguas y APUs Ryzen.

### Resumen

El objetivo principal de esta distribución es la estabilidad en hardware no soportado oficialmente. Incluye un sistema de scripts personalizados ("wrappers") que previene errores comunes de configuración, abordando específicamente problemas relacionados con `torch-directml`, versiones de `numpy` y bibliotecas conflictivas exclusivas de NVIDIA.

### Características Principales

**Modo Seguro AMD**
Scripts de inicio personalizados que fuerzan el uso de `--directml` y métodos de previsualización específicos para garantizar la compatibilidad con hardware no-CUDA.

**Auditoría de Entorno**
El sistema incluye un script de verificación previa (`check_setup.py`) que escanea el entorno Python antes de la ejecución. Detecta automáticamente:
* Versiones incompatibles de `numpy` (v2.0+).
* Bibliotecas conflictivas como `xformers`, `bitsandbytes` o `cupy`.
* Dependencias de DirectML faltantes.

**Mecanismo de Actualización Protegido**
La utilidad de actualización personalizada (`update_safe.py`) sincroniza el repositorio central de ComfyUI sin modificar automáticamente el entorno Python embebido. Si una actualización introduce nuevas dependencias en `requirements.txt`, el script detiene la instalación y genera un reporte, evitando la corrupción de la configuración DirectML.

### Instalación

1.  **Descargue** el archivo desde la sección de lanzamientos (Releases).
2.  **Extraiga** `ComfyUI_windows_portable` en un directorio raíz (ej. `C:\IA\ComfyUI`) para evitar problemas de longitud de rutas en Windows.
3.  **Asegúrese** de que ninguna instalación de Python del sistema interfiera con el entorno embebido.

### Uso

Localice los scripts por lotes (`.bat`) en el directorio raíz para operar el software.

#### Ejecución Estándar
**`run_amd_safe.bat`**
Es el lanzador estándar para hardware AMD. Realiza la auditoría del entorno e inicializa ComfyUI con optimización DirectML. Recomendado para APUs Ryzen y series Radeon RX (RX 500, Vega, RX 5000/6000/7000).

#### Modo Depuración (Debug)
**`run_cpu_safe.bat`**
Fuerza la ejecución en la CPU. Utilice este modo para depurar errores de flujo de trabajo o si la memoria de video (VRAM) es insuficiente. Tenga en cuenta que los tiempos de generación serán significativamente mayores.

#### Actualización del Sistema
**`update/run_safe_update.bat`**
Actualiza los archivos centrales de ComfyUI. Este script protege el entorno local bloqueando la instalación automática de dependencias. Si se detectan nuevos requisitos, revise el archivo de registro generado `NUEVOS_REQUISITOS_DETECTADOS.txt`.

### Solución de Problemas

Si la aplicación se cierra inmediatamente al iniciarse, ejecute el archivo `.bat` a través del Símbolo del sistema (cmd) para ver los registros de auditoría. Los códigos de error comunes incluyen:

* **[CORE] FALTA 'torch-directml':** Indica que el entorno Python está corrupto o es incorrecto.
* **[PELIGRO] Se detectó 'xformers':** Hay instalada una biblioteca exclusiva de NVIDIA. Debe eliminarse para restaurar la funcionalidad de DirectML.
* **[CRITICO] NumPy v2.x detectado:** La versión instalada de NumPy es incompatible. Realice un "downgrade" a una versión inferior a 2.0.

---

### Credits & License / Créditos y Licencia

* **ComfyUI Core:** Developed by [Comfyanonymous](https://github.com/comfyanonymous/ComfyUI).
* **DirectML Integration:** Optimized for legacy hardware compatibility.

Licensed under GPL-3.0.