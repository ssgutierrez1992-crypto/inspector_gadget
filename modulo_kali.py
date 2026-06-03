

# modulo_kali.py
import os
import subprocess
import time

# ⚙️ CONFIGURACIÓN DE TU ENTORNO (Ajustada según tu captura)
RUTA_VBOXMANAGE = r"C:\Program Files\Oracle\VirtualBox\VBoxManage.exe"
NOMBRE_VM = "kali-linux-2026.1-virtualbox-amd64"  # 👈 Copiado idéntico a tu VirtualBox
USER_KALI = "kali"                                # 👈 Usuario por defecto
PASS_KALI = "kali"                                # 👈 Contraseña por defecto

def ejecutar_en_vbox(comando_bash, como_sudo=True):
    """Envía un comando directamente al Bash de Kali a través de VBoxManage."""
    if como_sudo:
        comando_final = f"echo '{PASS_KALI}' | sudo -S {comando_bash}"
    else:
        comando_final = comando_bash

    # Estructura del comando de VirtualBox para ejecutar en la máquina invitada
    cmd = [
        RUTA_VBOXMANAGE, "guestcontrol", NOMBRE_VM, "run",
        "--username", USER_KALI, "--password", PASS_KALI,
        "--putenv", "PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin",
        "--", "/bin/bash", "-c", comando_final
    ]
    
    try:
        # Ejecutamos a través de PowerShell de forma transparente
        resultado = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=30)
        if resultado.returncode == 0:
            return resultado.stdout
        else:
            return f"❌ Error en Kali (Código {resultado.returncode}):\n{resultado.stderr}\n{resultado.stdout}"
    except subprocess.TimeoutExpired:
        return "⚠️ El comando tardó demasiado en responder (Timeout)."
    except Exception as e:
        return f"❌ Fallo de conexión con la VM: {str(e)}"

def verificar_y_encender_vm():
    """Revisa si Kali está encendida. Si no, la levanta de forma automática."""
    print("🔍 Comprobando estado de la máquina virtual...")
    check_cmd = [RUTA_VBOXMANAGE, "list", "runningvms"]
    res = subprocess.run(check_cmd, stdout=subprocess.PIPE, text=True)
    
    if NOMBRE_VM in res.stdout:
        print("🟢 Kali Linux ya se encuentra encendida y lista.")
        return True
    
    print("⚠️ Kali está apagada. Iniciando en segundo plano (Headless)...")
    # Nota: Si prefieres ver la pantalla de VirtualBox, quita la palabra "headless" y pon "gui"
    start_cmd = [RUTA_VBOXMANAGE, "startvm", NOMBRE_VM, "--type", "headless"]
    subprocess.run(start_cmd, stdout=subprocess.DEVNULL)
    
    # Damos un tiempo de cortesía para que cargue el sistema operativo
    for i in range(15):
        print(f"⏳ Esperando arranque de sistemas ({15-i}s)...")
        time.sleep(1)
    return True

def consola_interactiva_kali():
    """Menú interactivo manual para que Samuel use el Bash de Kali desde aquí."""
    verificar_y_encender_vm()
    print("\n=====================================================================")
    print(" 🛠️ CONSOLA DIRECTA BASH - KALI LINUX ACTIVADA")
    print(" Escribe tus comandos (ej: nmap -sV 192.168.1.1 o airmon-ng)")
    print(" Escribe 'volver' para regresar al Panel de Control.")
    print("=====================================================================\n")
    
    while True:
        comando = input("🐉 [Kali-Bash] # ")
        if comando.lower() == "volver":
            break
        if comando.strip() == "":
            continue
        
        print("⚙️ Ejecutando en entorno virtual...")
        salida = ejecutar_en_vbox(comando, como_sudo=True)
        print("\n---------------- SALIDA DE KALI ----------------")
        print(salida)
        print("------------------------------------------------\n")