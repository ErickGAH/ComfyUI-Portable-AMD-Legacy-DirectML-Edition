import sys
import importlib.metadata
import os

# --- CONFIGURACIÓN DE COLORES ---
class Colors:
    HEADER = '\033[95m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'

def get_version(package_name):
    try:
        return importlib.metadata.version(package_name)
    except importlib.metadata.PackageNotFoundError:
        return None

def check_setup():
    print(f"{Colors.HEADER}\n🛡️  AUDITORIA DE SISTEMA COMFYUI (AMD/DirectML) 🛡️{Colors.ENDC}")
    print("   Analizando bibliotecas instaladas...\n")
    
    fatal_error = False

    # --- 1. VERIFICACIÓN DE MOTOR GRÁFICO (CORE) ---
    dml_ver = get_version("torch-directml")
    if dml_ver:
        print(f"{Colors.OKGREEN}✅ [CORE] torch-directml instalado (v{dml_ver}){Colors.ENDC}")
    else:
        print(f"{Colors.FAIL}❌ [CORE] FALTA 'torch-directml'. El sistema no usará tu GPU.{Colors.ENDC}")
        fatal_error = True

    # --- 2. VERIFICACIÓN DE NUMPY (EL ASESINO DE PYTHON 3.12) ---
    np_ver = get_version("numpy")
    if np_ver:
        if np_ver.startswith("2"):
            print(f"{Colors.FAIL}❌ [CRITICO] NumPy v{np_ver} detectado.{Colors.ENDC}")
            print(f"   {Colors.WARNING}>> ComfyUI requiere NumPy < 2.0 para no crashear.{Colors.ENDC}")
            print(f"   >> Solución: pip install \"numpy<2.0\"")
            fatal_error = True
        else:
            print(f"{Colors.OKGREEN}✅ [CORE] NumPy v{np_ver} (Compatible){Colors.ENDC}")

    # --- 3. LISTA NEGRA: BIBLIOTECAS DE NVIDIA/LINUX (ROMPEN AMD) ---
    # Estas librerias suelen instalarse por nodos optimizados para NVIDIA
    toxic_libs = {
        "xformers": "Exclusivo NVIDIA. Causa errores de memoria en AMD.",
        "bitsandbytes": "Requiere CUDA. Crashea al iniciar en Windows AMD.",
        "cupy": "Exclusivo CUDA (NVIDIA).",
        "triton": "Solo funciona bien en Linux/NVIDIA. En Windows rompe dependencias.",
        "auto-gptq": "Suele requerir compilación CUDA.",
        "exllamav2": "Exclusivo NVIDIA (generalmente)."
    }

    print(f"\n{Colors.HEADER}--- Buscando bibliotecas incompatibles ---{Colors.ENDC}")
    found_toxic = False
    for lib, reason in toxic_libs.items():
        ver = get_version(lib)
        if ver:
            print(f"{Colors.WARNING}⚠️  [PELIGRO] Se detectó '{lib}' (v{ver}){Colors.ENDC}")
            print(f"   ↳ Razón: {reason}")
            found_toxic = True
    
    if not found_toxic:
        print(f"{Colors.OKGREEN}✅ Limpio. No hay basura de NVIDIA detectada.{Colors.ENDC}")

    # --- 4. CONFLICTO ONNX (IMPORTANTE PARA REMOVE BG / FACE DETAILER) ---
    print(f"\n{Colors.HEADER}--- Verificando ONNX ---{Colors.ENDC}")
    ort_dml = get_version("onnxruntime-directml")
    ort_cpu = get_version("onnxruntime")
    ort_gpu = get_version("onnxruntime-gpu")

    if ort_dml:
        print(f"{Colors.OKGREEN}✅ ONNX Runtime DirectML: Instalado.{Colors.ENDC}")
        if ort_cpu or ort_gpu:
            print(f"{Colors.WARNING}⚠️  [CONFLICTO] Tienes múltiples versiones de ONNX instaladas.{Colors.ENDC}")
            print("   Si tienes errores 'DLL load failed', desinstala 'onnxruntime' y 'onnxruntime-gpu'.")
    else:
        print(f"{Colors.FAIL}❌ Falta 'onnxruntime-directml'. Tus nodos de visión irán lentos (CPU).{Colors.ENDC}")

    # --- 5. VERIFICACION DE VERSIÓN TORCH (CONSISTENCIA) ---
    # Acabamos de arreglarlo a 2.4.1, verifiquemos que siga así
    torch_ver = get_version("torch")
    if torch_ver and "2.4.1" not in torch_ver:
        print(f"\n{Colors.WARNING}⚠️  [ADVERTENCIA] Versión de Torch: {torch_ver}{Colors.ENDC}")
        print("   Tu configuración ideal es 2.4.1. Si algo falla, considera hacer downgrade.")

    print("\n" + "="*50)
    if fatal_error:
        print(f"{Colors.FAIL}⛔  SE DETECTARON ERRORES CRÍTICOS. NO INICIES COMFYUI AÚN.{Colors.ENDC}")
        print(f"{Colors.FAIL}    Revisa los mensajes marcados con ❌ arriba.{Colors.ENDC}")
        sys.exit(1) # Esto detiene el BAT
    else:
        print(f"{Colors.OKGREEN}🚀  Sistema verificado. Iniciando...{Colors.ENDC}")
        sys.exit(0)

if __name__ == "__main__":
    check_setup()